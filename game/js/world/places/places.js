// All built places of the world: towns, arenas, the Halo, shrines, bridges, small finds. Builds them in a worker when you come near and lets them go when you leave.
//   floorAt(x, y, z)   highest built floor not above y + 1.2, or -Infinity          push(pos, radius, height)   keeps pos out of walls
//   block(from, dir, max) -> metres to the first wall                               ready(pos) -> Promise   everything around pos is built
//   gate(cls, 0..1)    light in the seams of a gate and its cut in the Halo         spots(kind, id) -> live spots {x, y, z, yaw}   at(id) -> its entry in data.places
//   loadAround(pos)    same as ready, used by world.teleport
// Floors and walls are given to the world with addSolid, so groundAt, collide and inside of the world already know them.
import * as THREE from 'three';
import { PLACES } from './registry.js';
import { makeMaterials } from './kit/materials.js';
import { CLASSES } from './kit/palette.js';
import { View } from './view.js';
import { Solids } from './solids.js';
import { Finds } from './finds.js';
import { Puffs } from './puffs.js';
import { build } from './build.js';
import { BAKED } from './far/index.js';
import { Indoor } from './indoor.js';
import { ground as isleGround, isleTop } from './isles.js';
import { ISLES } from '../layout.js';
import { report } from '../../core/core.js';
import { G as WG } from '../gfx.js';

const TIER = { low: { k: .7, reach: [700, 110, 25], lights: 0, feed: 2, puffs: 8 }, medium: { k: 1, reach: [900, 170, 75], lights: 2, feed: 3, puffs: 20 }, high: { k: 1.25, reach: [1200, 260, 120], lights: 3, feed: 4, puffs: 32 } };
const clear = (d) => Math.min(4, Math.max(2.1, d)); // metres in front of the camera that are kept free
export class Places {
  constructor(game, world) { this.g = game; this.world = world; this.tier = TIER[game.quality?.name] || TIER.medium; this.on = new Map(); this.far = new Map(); this.jobs = new Map(); this.n = 0; this.t = 0; this.gates = {}; this.gateGoal = {}; this.all = PLACES.map((p) => ({ ...p, far: p.far || (BAKED.has(p.id) ? 1 : 0) })); this.root = new THREE.Group(); this.root.name = 'places'; this.lamps = []; this.night = 0; this.pick = 0; }
  async init() {
    const g = this.g; g.scene.add(this.root); this.M = await makeMaterials(g.renderer, g.quality); this.U = this.M.U; this.U.uGate.value.fill(0); this.indoor = new Indoor(this); this.indoor.init(); this.puffs = new Puffs(this.M, this.tier.puffs); this.root.add(this.puffs.mesh);
    try { this.worker = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' }); this.worker.onmessage = (e) => { const { n, r, err } = e.data; const j = this.jobs.get(n); if (!j) return; this.jobs.delete(n); if (err) { report(err, 'place ' + (j.job.file || 'room ' + j.job.room?.place)); j.done(null); } else j.done(r); }; this.worker.onerror = (e) => { e.preventDefault?.(); this.alone(); }; } catch (e) { this.worker = null; }
    for (let i = 0; i < this.tier.lights; i++) { const l = new THREE.PointLight(0xffb060, 0, 18, 1.6); l.castShadow = false; this.root.add(l); this.lamps.push({ l, goal: null, k: 0 }); }
    for (const p of this.all) { if (p.y == null) p.y = this.world.heightAt(p.x, p.z); p.reach = (p.reach || p.r + 520) * this.tier.k; /* lod: how far small things of this place reach, 1 = as usual */ }
    this.hook(); if (this.world.addSolid) for (const q of isleGround) this.world.addSolid(q); this.finds = new Finds(this); await this.finds.init();
    g.bus.on('gate:lit', (e) => { if (e?.cls) this.gateGoal[e.cls] = 1; }); for (const p of this.all) for (const [i, q] of (p.dig || []).entries()) this.world.land?.setPatch?.(p.id + ':dig' + (i || ''), { x: p.x + q[0], z: p.z + q[1], r: q[2], y: p.y - q[3], blend: q[4] });
    for (const p of this.all) if (p.far) this.ask(p, true).then((r) => { if (r) { const v = new View(r, new THREE.Vector3(p.x, p.y, p.z), this.M, [1e5, 1e5, 1e5]); v.far = true; while (!v.feed(50)); v.root.traverse((o) => { o.castShadow = false; }); this.root.add(v.root); this.far.set(p.id, v); } });
  }
  /** The worker did not start: finish its work here. */
  alone() { this.worker = null; for (const [n, j] of this.jobs) { this.jobs.delete(n); build(j.job).then(j.done, (e) => { report(e, 'place'); j.done(null); }); } }
  ask(p, far = false) {
    const job = { file: p.file, key: p.key, far, yaw: p.yaw || 0, env: { ...p.env, y: p.y, id: p.id, cls: p.cls, r: p.r, quality: this.g.quality?.name } }; if (p.grid && !far) { const n = p.gridN || 49, r = p.r * 1.15, h = new Float32Array(n * n), I = p.isle && ISLES.find((q) => q.id === p.isle), at = (x, z) => (I ? isleTop(I, x, z) ?? p.y : this.world.heightAt(x, z)); for (let j = 0, k = 0; j < n; j++) for (let i = 0; i < n; i++, k++) h[k] = at(p.x - r + 2 * r * i / (n - 1), p.z - r + 2 * r * j / (n - 1)) - p.y; job.grid = { r, n, h }; }
    return this.job(job);
  }
  /** Hands one piece of building work to the worker. */
  job(job) { return new Promise((done) => { if (!this.worker) { build(job).then(done, (e) => { report(e, 'place ' + (job.file || 'room ' + job.room?.place)); done(null); }); return; } const n = ++this.n; this.jobs.set(n, { job, done }); this.worker.postMessage({ n, job }); }); }
  load(p) { let s = this.on.get(p.id); if (s) return s.wait; s = { p, state: 'asked' }; this.on.set(p.id, s); s.wait = this.ask(p).then((r) => { if (this.on.get(p.id) !== s) return; if (!r) { s.state = 'broken'; return; } s.solid = new Solids(r, p); s.view = new View(r, new THREE.Vector3(p.x, p.y, p.z), this.M, [p.far ? 1e4 : this.tier.reach[0], this.tier.reach[1] * (p.lod || 1), this.tier.reach[2] * (p.lod || 1)]); s.spots = r.spots; this.indoor.attach(s, r); this.solid(s); this.root.add(s.view.root); s.state = 'feeding'; }); return s.wait; }
  drop(s) { this.on.delete(s.p.id); this.indoor.detach(s); s.off?.(); s.view?.dispose(); const f = this.far.get(s.p.id); if (f) f.root.visible = true; }
  /** Loads what is around pos completely. Used at the start and for fast travel. */
  async ready(pos, r = 260) { const near = this.all.filter((p) => !p.only && Math.hypot(p.x - pos.x, p.z - pos.z) < p.r + r); await Promise.all(near.map((p) => this.load(p))); for (const p of near) { const s = this.on.get(p.id); if (s?.view) { while (!s.view.feed(20)); s.state = 'on'; } } await this.indoor.ready(pos); }
  /** Walls and floors of one place answer to the world while the place is there. */
  solid(s) { const w = this.world, q = s.solid; if (w.addSolid) s.off = w.addSolid({ x: s.p.x, z: s.p.z, r: q.r, floorAt: (x, top, z) => (this.indoor.cur && this.indoor.covers(x, top, z) ? -Infinity : q.floorAt(x, top, z)), push: (pos, r, h) => (this.indoor.cur && this.indoor.mine(pos) ? false : q.push(pos, r, h)), inside: (x, y, z) => q.inside(x, y, z) }); }
  /** For a world without addSolid (test scenes). */
  loadAround(pos) { return this.ready(pos); }
  hook() { const w = this.world; if (w.addSolid || w.__places) return; w.__places = this; const ga = w.groundAt.bind(w), co = w.collide?.bind(w); w.groundAt = (x, y, z) => Math.max(ga(x, y, z), this.floorAt(x, y, z)); if (co) w.collide = (pos, r, h) => { const q = co(pos, r, h); this.push(pos, r, h); return q ?? pos; }; }
  floorAt(x, y, z) { let b = -Infinity; for (const s of this.on.values()) if (s.solid) { const h = s.solid.floorAt(x, y + 1.2, z); if (h > b) b = h; } return b; }
  push(pos, r, h) { for (const s of this.on.values()) if (s.solid) s.solid.push(pos, r, h); return pos; }
  block(o, d, max = 12) { let any = false; for (const s of this.on.values()) if (s.solid && Math.hypot(o.x - s.p.x, o.z - s.p.z) < s.solid.r + max) { any = true; break; } if (!any) return null; const st = .3; for (let t = st; t <= max; t += st) { const x = o.x + d.x * t, y = o.y + d.y * t, z = o.z + d.z * t; for (const s of this.on.values()) if (s.solid?.inside(x, y, z)) return Math.max(0, t - st); } return null; }
  at(id) { return this.finds?.byId.get(id) || null; }
  spots(kind, id) { const out = []; for (const s of this.on.values()) if (s.spots && (!id || s.p.id === id)) for (const q of s.spots) if (!kind || q.kind === kind) out.push({ ...q, x: q.x + s.p.x, y: q.y + s.p.y, z: q.z + s.p.z, place: s.p.id }); for (const q of this.indoor?.home?.spots(kind) || []) if (!id || q.place === id) out.push(q); return out; }
  gate(cls, k = 1) { this.gateGoal[cls] = k; }
  update(dt) {
    const g = this.g, U = this.U, w = this.world; if (!U) return; const cam = g.camera.position, still = !!g.settings?.v?.reducedMotion; this.t += dt; U.uPT.value = this.t; if (U.uClear.value) { const p = g.player, scene = p?.cam?.scene || g.rings?.anim?.playing; U.uClear.value = scene && p?.pos ? clear(cam.distanceTo(p.pos) * 0.5) : 2.1; } this.light(dt);
    if ((this.pick -= dt) <= 0) { this.pick = .3; this.stream(g.player?.pos || cam); }
    let k = this.tier.feed; for (const s of this.on.values()) { if (s.state === 'feeding' && k > 0) { if (s.view.feed(k)) s.state = 'on'; k = 0; } if (s.view) s.view.update(dt, cam, this.night, still); }
    for (const [id, v] of this.far) { const s = this.on.get(id), full = s && s.state === 'on'; v.root.visible = !full; if (!full) v.update(dt, cam, this.night, still); }
    this.indoor.update(dt); this.finds?.update(dt);
  }
  stream(pos) {
    let best = null, bd = 1e9; for (const p of this.all) { if (p.only) continue; const d = Math.hypot(p.x - pos.x, p.z - pos.z), s = this.on.get(p.id); if (s) { if (d > p.reach + 180 && s.state !== 'asked') this.drop(s); } else if (d < p.reach && d - p.r < bd) { bd = d - p.r; best = p; } } if (best) this.load(best);
    this.puffs?.pick(this.on.values(), pos); const F = this.g.story?.flags; if (F) for (const c of CLASSES) if (this.gateGoal[c] === undefined || this.gateGoal[c] === 0) { const v = F instanceof Map ? F.get('gate:' + c) : F['gate:' + c] ?? F['gate_' + c]; if (v) this.gateGoal[c] = 1; }
    if (this.lamps.length) { const L = []; const Q = this.indoor.cur; if (Q?.lamps) { for (const l of Q.lamps) L.push([Math.hypot(l[0] - pos.x, l[1] - pos.y - 1.5, l[2] - pos.z) / l[6], l[0], l[1], l[2], l]); } else if (this.night > .05) for (const s of this.on.values()) if (s.view && Math.hypot(s.p.x - pos.x, s.p.z - pos.z) < s.p.r + 40) for (const l of s.view.lamps) { const x = l[0] + s.p.x, y = l[1] + s.p.y, z = l[2] + s.p.z, d = Math.hypot(x - pos.x, y - pos.y - 1.5, z - pos.z); if (d < 26) L.push([d / l[6], x, y, z, l]); } L.sort((a, b) => a[0] - b[0]); this.lamps.forEach((q, i) => { const n = L[i]; if (!n) q.goal = null; else if (!q.goal || q.goal[4] !== n[4]) { if (!this.lamps.some((o) => o !== q && o.goal && o.goal[4] === n[4])) q.next = n; } }); }
  }
  light(dt) { // everything the materials need to know about the hour and the weather
    const w = this.world, U = this.U, sun = w.sun, G = WG.uSunDir ? WG : null; const h = w.hour ?? 12; let e = Math.sin((h - 6) / 24 * Math.PI * 2);
    if (G?.uSunDir) { U.uPSun.value.copy(G.uSunDir.value); if (G.uSunCol) U.uPSunC.value.copy(G.uSunCol.value); if (G.uZen) U.uPZen.value.copy(G.uZen.value); if (G.uHor) U.uPHor.value.copy(G.uHor.value); this.night = G.uNight ? G.uNight.value : e < .05 ? 1 : 0; if (G.uWet) U.uPWet.value = G.uWet.value; if (G.uWind && U.uPWind) { const v = G.uWind.value; U.uPWind.value = .35 + (typeof v === 'number' ? v : v.length?.() || .6) * .7; } }
    else { this.night = Math.min(1, Math.max(0, (.16 - e) / .24)); if (sun?.position) { U.uPSun.value.copy(sun.position).sub(sun.target.position).normalize(); U.uPSunC.value.copy(sun.color).multiplyScalar(sun.intensity); } }
    U.uPNight.value = this.night; if (G?.uSnowfall) { const t = Math.min(1, G.uSnowfall.value * 1.4) * .85; U.uPSnow.value += (t - U.uPSnow.value) * Math.min(1, dt * (t > U.uPSnow.value ? .06 : .02)); } for (let i = 0; i < 12; i++) { const c = CLASSES[i], a = U.uGate.value, t = this.gateGoal[c] || 0; a[i] += (t - a[i]) * Math.min(1, dt * .8); }
    for (const q of this.lamps) { if (q.next && q.k < .03) { q.goal = q.next; q.next = null; const [, x, y, z, l] = q.goal; q.l.position.set(x, y, z); q.l.color.setRGB(l[3] * l[3], l[4] * l[4], l[5] * l[5]); q.l.distance = l[6] * 1.7; } const t = q.goal && !q.next ? Math.max(this.night, (q.goal[4][8] || 0) * .8) : 0; q.k += (t - q.k) * Math.min(1, dt * 4); q.l.intensity = q.k * (this.indoor.cur ? 9 : 26) * (q.goal ? q.goal[4][7] : 0); if (!q.goal) q.l.intensity = 0; }
  }
  dispose() { for (const s of [...this.on.values()]) this.drop(s); this.indoor?.dispose(); for (const v of this.far.values()) v.dispose(); this.far.clear(); this.worker?.terminate(); this.puffs?.dispose(); this.M?.dispose(); this.finds?.dispose(); this.root.parent?.remove(this.root); }
}
