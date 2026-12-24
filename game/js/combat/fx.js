// All visual effects of battles, rings and transformations. One class, `FX`, used by everybody through game.fx (see ARCHITECTURE.md).
// Everything moves on the graphics card from its birth values; the processor only starts things and moves what follows an actor.
import * as THREE from 'three';
import { CLASSES, IDX, PAL, pal, tint } from './fx/palette.js';
import { makeAtlases, T } from './fx/atlas.js';
import { U, Ground, paceOf, footOf, tallOf } from './fx/gpu.js';
import { Sprites } from './fx/sprites.js';
import { Debris } from './fx/debris.js';
import { Strands, Trails } from './fx/strands.js';
import { Decals, Telegraphs, Walls } from './fx/ground.js';
import { Hoops, Domes } from './fx/shells.js';
import { Numbers, Lights, Flash, Dim, Ghosts, Shake } from './fx/screen.js';
import { buildKits } from './fx/kits.js';
import { extras } from './fx/extras.js';
import { Shades } from './fx/shades.js';
import { ownPal } from './fx/palette.js';
import { stampDust, weakspot } from './fx/giant.js';
import { KINDS, jaws } from './fx/cast.js';
import { OWN } from './fx/own.js';
import { fall } from './fx/extras.js';
import { Wonders } from './fx/wonder.js';
import { fly, shed } from './fx/flight.js';
import { Ascend } from './fx/ascend.js';
import { Surf } from './fx/surf.js';
import { Tend } from './fx/tend.js';
import { Drops } from './fx/drops.js';
import { Halo, haloData } from './fx/halo.js';
import { Gods } from './fx/gods.js';
import { Living } from './fx/living.js';
import { Late } from './fx/time.js';
import { Far } from './fx/gate.js';
import { windup, tagIn, reaction, REACTIONS, SIMPLE, fishline, status } from './fx/moments.js';

const UP = new THREE.Vector3(0, 1, 0), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), v4 = new THREE.Vector3(), q1 = new THREE.Quaternion();
const num = (a, b) => (Number.isFinite(a) ? a : b);

/** how white the floor is in daylight, by kind */
const PALE = { snow: 1, ice: 0.85, sand: 0.6, stone: 0.65, rock: 0.25, shallow: 0.2, wood: 0.1 };

export class FX {
  constructor(game) { this.g = game; this.time = 1; this.jobs = []; this.drivers = []; this.slow = []; this.density = 1; this.day = 1; this.pale = this.paleTo = 0; this.look = 0; this.tier = game.quality?.name || 'medium'; this.pace = 1; }

  async init() {
    const g = this.g, parts = g.quality?.parts || 2400, calm = g.settings?.v?.reducedMotion; this.density = Math.min(1.35, Math.max(0.5, parts / 2400)) * (calm ? 0.6 : 1); const k = this.tier === 'low' ? 0.7 : 1;
    this.tex = g.fxTex || makeAtlases(g.renderer, this.tier); U.uNoise.value = this.tex.noise.texture; U.uSpr.value = this.tex.sprites.texture; U.uSig.value = this.tex.sigils.texture;
    this.root = new THREE.Group(); this.root.name = 'fx'; this.root.matrixAutoUpdate = false; g.scene.add(this.root); const R = this.root;
    this.ground = new Ground(g); this.kits = extras(buildKits());
    this.decals = new Decals(this, R, Math.round(44 * k)); this.warn = new Telegraphs(this, R, 22); this.walls = new Walls(this, R, 34); this.domes = new Domes(this, R, 72); this.hoops = new Hoops(this, R, 150); this.strands = new Strands(this, R, Math.round(210 * k)); this.trails = new Trails(this, R, 22);
    this.sprites = new Sprites(this, R, parts); this.debris = new Debris(this, R, k); this.numbers = new Numbers(this, R); this.lights = new Lights(this, R, this.tier === 'low' ? 1 : this.tier === 'high' ? 4 : 3); this.screen = new Flash(R); this.night = new Dim(R); this.shades = new Shades(this, R, this.tier === 'low' ? 26 : 40); this.tone = {}; this.owns = {}; this.ghosts = new Ghosts(this, R, this.tier === 'low' ? 3 : 7); this.shaker = new Shake(g); this.wonders = new Wonders(this, R, this.tier === 'low'); this.tend = g.fxTex ? null : new Tend(this);
    this.surf = new Surf(this, R); this.drops = new Drops(this); this.pools = [this.surf, this.decals, this.warn, this.walls, this.domes, this.hoops, this.strands, this.sprites, this.numbers, this.wonders, this.wonders.powers, this.shades].map((q) => q.pool).concat(this.warn.lines, Object.values(this.debris.pools));
    const wrap = () => { const draw = g.draw; if (!draw || draw.fx) return; g.draw = () => { this.flush(); const s = this.shaker.apply(g.camera); try { draw(); } finally { if (s) this.shaker.undo(g.camera); } }; g.draw.fx = true; }; this.off = g.bus?.on('ready', () => setTimeout(() => { wrap(); this.numbers.letters(); }, 0)); if (g.ready) wrap();
  }
  /** the 168 rings of the world as one great circle (halo.js) */
  halo(o) { return new Halo(this, o); }
  /** Aeonyx, the Living Ring: signs, spirits, weather, threads, stones and the 168 rings inside him (living.js) */
  living(who, o) { return new Living(this, who, o); }
  haloReady() { return haloData().then(() => true, () => false); }
  /** what the First Ring can do (gods.js) */
  get gods() { return (this.gods_ ||= new Gods(this)); }
  spiritReady(ids) { return this.gods.spirits.ready([].concat(ids)); }
  spirit(id, o) { return this.gods.spirits.call(id, o); }
  eyes(actor, on) { return on || this.gods_ ? this.gods.eyes.set(actor, on) : false; }
  thread(from, to, o) { return this.gods.threads.add(from, to, o); }
  /** Kairoth: the shadow acts now, the body some seconds later (time.js) */
  late(actor, secs, o) { const L = new Late(this, actor, secs, o); (this.lates ||= []).push(L); return L; }
  /** Vastaryn: openings in the air, a body in two places, the point that pulls light in (gate.js) */
  get far() { return (this.far_ ||= new Far(this)); }
  opening(pos, normal, radius, o) { return this.far.opening(pos, normal, radius, o); }
  through(actor) { return this.far.through(actor); }
  sink(pos, o) { return this.far.sink(pos, o); }
  outside(on, o) { if (on || this.gods_) this.gods.sky.set(on, o, this.g); }
  dispose() { for (const l of [...(this.livings || [])]) l.dispose(); for (const h of [...(this.halos || [])]) h.dispose(); this.gods_?.dispose(); for (const l of [...(this.lates || [])]) l.stop(); this.far_?.dispose(); this.off?.(); this.tend?.dispose(); for (const o of [this.decals, this.warn, this.walls, this.domes, this.hoops, this.strands, this.trails, this.sprites.pool, this.debris, this.numbers, this.lights, this.screen, this.night, this.shades, this.ghosts, this.ground, this.surf, this.wonders]) o.dispose(); if (!this.g.fxTex) for (const t of Object.values(this.tex)) t.dispose(); this.root.removeFromParent(); this.jobs.length = this.drivers.length = 0; }

  update(dt) {
    this.time += dt; U.uT.value = this.time; const s = this.g.world?.sun; if (s?.isLight) { v1.copy(s.position).sub(s.target.position); if (v1.lengthSq() > 0) U.uSunD.value.copy(v1.normalize()); const i = Math.min(1.25, s.intensity / 3); U.uSunC.value.copy(s.color).multiplyScalar(0.85 * i); const a = 0.3 + 0.24 * i; U.uAmbC.value.setRGB(a * 0.96, a, a * 1.06); const E = s.intensity * (s.color.r * 0.3 + s.color.g * 0.59 + s.color.b * 0.11); this.day = Math.min(1, Math.max(0, (E - 0.9) / 1.9)); /* the light itself, not its number: the moon has intensity 1 too, but a dark colour */ }
    if ((this.look -= dt) < 0) { this.look = 0.7; const W = this.g.world, p = this.g.player?.pos; if (p && W?.floorKind) this.paleTo = PALE[W.floorKind(p.x, p.z, p.y)] ?? 0; } this.pale += (this.paleTo - this.pale) * Math.min(1, dt * 3); U.uPaint.value.set(this.pale * this.day, 1 - (0.12 + 0.7 * this.pale) * this.day);
    for (let i = this.jobs.length - 1; i >= 0; i--) if (this.jobs[i].t <= this.time) { const j = this.jobs[i]; this.jobs[i] = this.jobs[this.jobs.length - 1]; this.jobs.pop(); if (!j.off) j.fn(); }
    for (let i = this.drivers.length - 1; i >= 0; i--) { const d = this.drivers[i]; if (d.off || this.time >= d.end) { this.drivers[i] = this.drivers[this.drivers.length - 1]; this.drivers.pop(); d.done?.(!!d.off); continue; } const age = this.time - d.t0; if (age >= 0 && d.fn(age / d.T, dt, age) === false) d.off = true; }
    this.sprites.face(this.frame() ? this.duel : null, this.g.camera); this.trails.update(dt); this.lights.update(); this.ghosts.update(); this.wonders.update(dt); this.tend?.update(dt); if (this.livings) for (const l of this.livings) l.update(dt); if (this.halos) for (const h of this.halos) h.update(dt); this.gods_?.update(dt); if (this.lates) for (const l of [...this.lates]) l.update(dt); this.far_?.update(dt); const real = this.g.dt || dt; this.screen.update(real); this.night.update(real); this.shaker.update(real);
    if (this.slow.length) { let m = 1; for (const q of this.slow) { q.t -= real; if (q.t > 0) m = Math.min(m, q.s); } this.slow = this.slow.filter((q) => q.t > 0); this.g.timeScale = this.slow.length ? m : this.baseScale; }
    this.flush();
  }
  /** who fights right now and how big they are: stones and dust follow it, and nothing thick stands between them and the camera */
  meet(a, b) { const big = (q) => (q?.pos ? Math.max(q.height || 1.8, 0.45 * (q.size || 0)) : 0), d = this.duel, H = Math.max(big(a), 0.8 * big(b)); if (H) this.duel = { a, b: b?.pos ? b : d?.a === a ? d.b : null, t: this.time, H: d && this.time - d.t < 1.5 ? Math.max(H, d.H) : H }; }
  /** size of the bodies in metres, 0 when nobody fights */
  frame() { const d = this.duel; return d && this.time - d.t < 4 ? d.H : 0; }
  /** how high something of width w may stand at x, z: 1, or less when it would stand in front of a fighter */
  clear(x, z, w) { const d = this.duel, C = this.g.camera?.position; if (!C || !this.frame()) return 1; for (let i = 0; i < 2; i++) { const q = i ? d.b : d.a; if (!q?.pos) continue; const cx = C.x - q.pos.x, cz = C.z - q.pos.z, L = Math.hypot(cx, cz) || 1, rx = x - q.pos.x, rz = z - q.pos.z, on = (rx * cx + rz * cz) / L; if (on > 0.2 && on < L && Math.abs(rx * cz - rz * cx) / L < (q.radius || 0.5) * 1.3 + w * 0.5 + 0.25) return 0.45; } return 1; }
  flush() { for (const p of this.pools) if (p.hi >= 0 || p.high) p.flush(this.time); this.wonders.bring.flush(this.time); }

  // ---------- small services
  /** what a class is made of. actor: a creature with a light of its own (palette.js OWN) gets it, and the hits that follow its move keep it for a few seconds */
  kit(cls, actor = null) { if (actor) { const id = actor.view?.info?.id || actor.data?.id || actor.id, K = this.kitOf(id, cls); if (K) this.tone[cls] = { k: K, end: this.time + 6 }; else if (typeof id === 'string' && id.startsWith(cls + '_')) this.tone[cls] = null; } const t = this.tone[cls]; return (t && this.time < t.end && t.k) || this.kits[cls] || this.kits.light; }
  kitOf(id, cls) { const P = ownPal(id); return P && id.startsWith(cls + '_') ? (this.owns[id] ||= extras(buildKits(cls, P))[cls]) : null; }
  color(cls, name = 'main', m = 1) { return tint(cls, name, m); }
  floorAt(x, y, z) { const h = this.ground.at(x, num(y, 0) + 0.4, z), w = this.g.world.waterAt?.(x, z); return w > h && w < h + 60 ? w : h; }
  after(t, fn) { if (t <= 0) { fn(); return { off: true }; } const j = { t: this.time + t, fn, off: false }; this.jobs.push(j); return j; }
  /** runs fn(u 0..1, dt, age) every frame for T seconds; return false to end. done(cut) at the end */
  drive(T, fn, done) { const d = { t0: this.time, T, end: this.time + T, fn, done, off: false }; this.drivers.push(d); return d; }

  // ---------- public effects
  /** a hit stays visible far away: at least `share` of the height of the picture, but never more than `most` times its own size */
  seen(pos, size, share = 0.06, most = 3) { const c = this.g.camera; if (!c?.fov) return size; const d = v4.setFromMatrixPosition(c.matrixWorld).distanceTo(pos), need = d * 2 * Math.tan((c.fov * Math.PI) / 360) * share / 1.9; return need > size ? Math.min(need, size * most) : size; }
  jaws(cls, p, dir, s, T = 0.14, n = 4, near = 0.4) { v3.set(dir.z, 0, -dir.x).normalize(); jaws(this, this.kit(cls), p, dir, v3.clone(), s, T, n, near); }
  /** the hit of a class: sparks, its ring, its pieces */
  burst(pos, o = {}) { const s0 = o.size ?? 1, s = s0 < 0.4 || o.blink ? s0 : this.seen(pos, s0); return this.paced(paceOf(s0), () => { if (s0 >= 0.4 && !o.blink) this.sprites.spray({ tile: T.glow, life: [0.13, 0.13], size: [1.25, 1.25], grow: 1.25, a: this.kit(o.cls || 'light').c('hot', 0.9), b: [1.5, 1.5, 1.5], add: 1, alpha: 0.85, fade: 0.01, over: 0 }, pos.x, pos.y, pos.z, 1, s); return this.burst_(pos, s === s0 ? o : { ...o, size: s }); }); }
  burst_(pos, { cls = 'light', size = 1, power = 1, dir = null, ground = true, blink = false } = {}) { const k = this.kit(cls), s = size, x = pos.x, y = pos.y, z = pos.z, p = 0.6 + 0.4 * power;
    if (blink) { this.hoops.add({ ...k.hoopLit, fade: 0.7 }, x, y, z, null, 1.5 * s, 0.15 * s, 0.28); this.sprites.spray(k.gather, x, y, z, 14, 1, null, 1.3 * s); this.sprites.spray(k.bits, x, y, z, 6, s * 0.8); this.sprites.spray(k.puffSoft, x, y, z, 4, s); this.strands.helix(k.line, v1.set(x, y - s, z), v2.set(x, y + s, z), 0.2 * s, 0.9 * s, 1.3, 0.32, 0, 1, 6, 0.24 * s); this.lights.add(pos, k.light, 0.5 * s, 0.25); return; }
    this.hoops.add(k.hoop, x, y, z, null, 0.22 * s, 1.15 * s, 0.42); if (!k.sign.hit) this.domes.add(k.dome, x, y, z, 0.12 * s, 0.62 * s, 0.3); else k.sign.hit(this, k, x, y, z, s, power); this.sprites.spray(k.spark, x, y, z, 14 * p, s * 0.9); this.sprites.spray(k.bits, x, y, z, 6 * p, s * 0.85); this.sprites.spray(k.puff, x, y, z, 3 * p, s * 0.7, null, 0, 0.05); this.debris.spray(k.chunk, x, y, z, 5 * p, s * 0.8);
    k.burst?.(this, x, y, z, s, p, dir); this.lights.add(pos, k.light, 0.55 * s, 0.32); if (ground && k.mark && y - this.floorAt(x, y, z) < 1.1 * s) this.mark(k, x, y, z, 0.9 * s, 2.2); }
  mark(k, x, y, z, r, life, delay = 0, o = k.mark) { return this.decals.add(o.code, x, y, z, r * 0.7, r, life, { ...o, grow: 0.08, fadeIn: 0.02, fadeOut: 0.55, inner: o.inner ?? 1 }, delay); }

  shockwave(pos, { cls = 'light', radius = 6, height = 0, time = 0, wall = true, mark = true, power = 1, soft = false } = {}) { if (soft) { const k = this.kit(cls), R = radius; this.decals.add(k.hoop.tile, pos.x, pos.y, pos.z, R * 0.25, R, 0.6 + R * 0.05, { ...k.hoop, grow: 1, fadeIn: 0.05, fadeOut: 0.35, inner: 0 }); this.sprites.spray(k.puffRing, pos.x, pos.y + 0.2, pos.z, 5, 0.5 + R * 0.06, null, R * 0.2); this.sprites.spray(k.sparkRing, pos.x, pos.y + 0.2, pos.z, 6, 0.5 + R * 0.06, null, R * 0.2); return; } const k = this.kit(cls), x = pos.x, y = pos.y, z = pos.z, R = radius, T = time || 0.45 + R * 0.055, h = height || 0.55 + R * 0.16;
    if (wall) this.walls.add(k.wall, x, y, z, R * 0.12, R, h, T); if (mark) this.decals.add(k.hoop.tile, x, y, z, R * 0.15, R * 1.04, T * 1.35, { ...k.hoop, alpha: 0.9, grow: 0.8, fadeIn: 0.03, fadeOut: 0.4, inner: 0, spin: (k.hoop.spin || 0) * 0.5 }); const m = R < 10 ? 0.6 + R * 0.1 : Math.min(4, 1.6 + (R - 10) * 0.13), P = k.puffRing;
    this.sprites.spray(P, x, y + 0.3, z, Math.min(30, 8 + R * 1.6) * power, m, null, R * 0.2); this.sprites.spray(k.sparkRing, x, y + 0.3, z, Math.min(30, 10 + R * 1.5) * power, m, null, R * 0.25); this.debris.spray(k.chunkRing, x, y + 0.25, z, Math.min(16, 4 + R) * power, m * 0.85, null, R * 0.25); k.shock?.(this, x, y, z, R, T, m); this.lights.add(v1.set(x, y + 1.2, z), k.light, 0.5 + R * 0.12, T); }

  /** follows from and to as long as they live: pass vectors you keep updating. Returns { set(from,to), stop() } */
  beam(from, to, { cls = 'light', width = 0.6, time = 0.8, hold = 0, impact = true } = {}) {
    const k = this.kit(cls), S = this.strands, a = from.clone(), b = to.clone(), id = [], w = width, T = (hold || time) + 0.16; let live = true, F = from, G = to; const add = (P, m, extra) => { const i = S.line({ ...P, taper: 5, grow: 0.12 / T, tail: 1, ...extra }, a, b, T, 0, 1, w * m); id.push([i, S.pool.gen[i], 0]); return i; };
    const hx = (P, r, turns, spin, m) => { const i = S.helix({ ...P, taper: 5, grow: 0.16 / T, tail: 1 }, a, b, r * 0.5, r, turns, T, 0, 1, spin, w * m); id.push([i, S.pool.gen[i], 1]); }; const L = a.distanceTo(b);
    if (k.beam) k.beam(this, add, hx, w, L); else { add(k.line, 1, { amp: 0 }); hx(k.line2, w * 1.25, L * 0.22, -5, 0.35); }
    let em = 0, rg = 0; const dir = b.clone().sub(a).normalize(); this.hoops.add(k.hoop, a.x, a.y, a.z, dir, w * 0.7, w * 2.1, 0.45); const stopL = this.lights.add(b, k.light, 1, T, true);
    const d = this.drive(T, (u, dt) => { a.copy(F); b.copy(G); for (const q of id) q[2] ? S.setHelix(q[0], q[1], a, b) : S.setEnds(q[0], q[1], a, b); if (u > 1 - 0.18 / T) return; em += dt * 34 * this.density; rg += dt; dir.copy(b).sub(a).normalize();
      if (rg > 0.13) { rg = 0; this.hoops.add(k.hoop, a.x + dir.x * 0.4, a.y + dir.y * 0.4, a.z + dir.z * 0.4, dir, w * 0.8, w * 1.7, 0.5, 0, v2.copy(dir).multiplyScalar(L / 0.5 * 0.9)); if (impact) this.hoops.add(k.hoop, b.x - dir.x * 0.25, b.y - dir.y * 0.25, b.z - dir.z * 0.25, dir, w * 0.6, w * 2.6, 0.34); }
      while (em > 1) { em--; if (impact) { v2.copy(dir).negate(); this.sprites.spray(k.sparkCone, b.x, b.y, b.z, 1, 0.75 + w * 0.3, v2); if (Math.random() < 0.4) this.sprites.spray(k.bits, b.x, b.y, b.z, 1, 0.6 + w * 0.5); } if (Math.random() < 0.35) this.sprites.spray(k.wake, a.x, a.y, a.z, 1, 0.4 + w * 0.3, null, 0); } });
    if (impact) this.after(0.1, () => { if (live) this.burst(b, { cls, size: 0.7 + w * 0.8, ground: false }); });
    return { set(f, t) { if (f) F = f; if (t) G = t; }, stop: () => { if (!live) return; live = false; for (const q of id) S.finish(q[0], q[1], 0.18); d.off = true; stopL(); } };
  }

  /** o.onUpdate(p, dt) may move or steer it; return true to make it hit now. p = {pos, dir, speed, size, cls, age, alive, hit(target), kill()} . target: homing, gravity: falls, range: metres */
  projectile({ from, dir, speed = 22, cls = 'light', size = 1, look = null, target = null, turn = 3, gravity = 0, range = 45, onUpdate = null, onHit = null, burst = true, delay = 0, driven = false, body = null, light = false }) {
    if (driven) return this.follower({ from, dir, cls, size, look, body });
    look = look || (light ? 'shard' : null); size = this.seen(from, size, 0.045, 2.2); const k = this.kit(cls), fx = this, s = size, p = { pos: from.clone(), dir: dir.clone().normalize(), speed, size, cls, age: 0, dist: 0, alive: true, target, vy: 0 }; const parts = []; const q = new THREE.Quaternion(), stops = [];
    const start = () => { if (!p.alive) return; fly(fx, k, p, s, look, parts, stops); fx.hoops.add(k.hoop, p.pos.x, p.pos.y, p.pos.z, p.dir, 0.2 * s, 0.95 * s, 0.38); fx.sprites.spray(k.sparkCone, p.pos.x, p.pos.y, p.pos.z, 7, 0.7 * s, p.dir); };
    const end = (t, hit) => { if (!p.alive) return; p.alive = false; for (const a of parts) a.kill(); for (const f of stops) f(); if (hit) { k.sign.strike?.(fx, k, p, s); if (burst) fx.burst(p.pos, { cls, size: 1.05 * s, dir: p.dir }); onHit?.(p.pos, t, p); } else { fx.sprites.spray(k.bits, p.pos.x, p.pos.y, p.pos.z, 5, 0.6 * s); } };
    p.hit = (t = null) => end(t, true); p.kill = () => end(null, false);
    const run = (u, dt) => { if (!p.alive) return false; p.age += dt; if (p.target && p.target.alive !== false) { const T = p.target; if (T.bonePos) T.bonePos('chest', v1); else v1.copy(T.pos || T); v1.sub(p.pos); const l = v1.length(); v1.multiplyScalar(1 / (l || 1)); p.dir.lerp(v1, Math.min(1, turn * dt * (1 + p.age * 1.5))).normalize(); if (l < (T.radius || 0.4) + p.speed * dt + 0.1) { p.pos.addScaledVector(p.dir, Math.max(0, l - (T.radius || 0.4) * 0.8)); p.hit(T); return false; } }
      if (gravity) { v1.copy(p.dir).multiplyScalar(p.speed); v1.y -= gravity * dt; p.speed = v1.length(); p.dir.copy(v1).multiplyScalar(1 / p.speed); } p.pos.addScaledVector(p.dir, p.speed * dt); p.dist += p.speed * dt; q.setFromUnitVectors(UP, p.dir); for (const a of parts) a.move(p.pos, p.dir, q, p.age); shed(fx, k, p, s, dt, p.speed * dt);
      if (onUpdate && onUpdate(p, dt) === true) { p.hit(p.target); return false; } if (!p.alive) return false; if (p.pos.y < fx.floorAt(p.pos.x, p.pos.y, p.pos.z) + 0.12) { p.pos.y += 0.1; p.hit(null); return false; } if (p.dist > range) { p.kill(); return false; } };
    if (delay > 0) this.after(delay, () => { if (!p.alive) return; start(); this.drive(12, run); }); else { start(); this.drive(12, run); } return p;
  }

  /** a body somebody else moves (combat). body = {pos, dir}: read live; set(pos, dir) also works. stop(hit) */
  follower({ from, dir, cls = 'light', size = 1, look = null, body = null }) {
    size = this.seen(body?.pos || from, size, 0.045, 2.2);
    const k = this.kit(cls), p = { pos: body?.pos || from.clone(), dir: new THREE.Vector3(0, 0, 1), age: 0 }, parts = [], stops = [], q = new THREE.Quaternion(), last = p.pos.clone(); let on = true; const aim = (d) => { if (d && d.lengthSq() > 1e-6) p.dir.copy(d).normalize(); }; aim(dir); fly(this, k, p, size, look, parts, stops);
    const move = () => { q.setFromUnitVectors(UP, p.dir); for (const a of parts) a.move(p.pos, p.dir, q, p.age); }; move();
    const d = this.drive(30, (u, dt) => { p.age += dt; if (body?.dir) aim(body.dir); move(); shed(this, k, p, size, dt, last.distanceTo(p.pos)); last.copy(p.pos); }, () => out.stop());
    const out = { pos: p.pos, set(v, w) { if (v && v !== p.pos) p.pos.copy(v); aim(w); move(); }, stop: (hit) => { if (!on) return; on = false; d.off = true; for (const a of parts) a.kill(); for (const f of stops) f(); const x = p.pos.x, y = p.pos.y, z = p.pos.z; if (p.ground) { this.sprites.spray(k.puffSoft, x, y + 0.3, z, 3, size * 0.5, null, size * 0.4); this.sprites.spray(k.bitsUp, x, y + 0.3, z, 4, size * 0.5, null, size * 0.3); } else if (hit) { k.sign.strike?.(this, k, p, size); this.sprites.spray(k.spark, x, y, z, 5, 0.6 * size); } else { this.sprites.spray(k.bits, x, y, z, 4, 0.55 * size); this.sprites.spray(k.puffSoft, x, y, z, 2, 0.55 * size); } } }; return out;
  }
  /** something of the class falls out of the sky and lands on pos after `time` seconds. The landing itself is burst + shockwave, or land:true */
  drop(pos, { cls = 'light', time = 0.6, radius = 1.6, land = false } = {}) { const k = this.kit(cls), y = this.floorAt(pos.x, pos.y, pos.z), p = { x: pos.x, y, z: pos.z }; this.decals.add(k.hoop.tile, p.x, y, p.z, radius * 1.05, radius * 0.55, time * 1.1, { ...k.hoop, alpha: 0.7, grow: 1, fadeIn: 0.15, fadeOut: 0.85, inner: 0.6 }); fall(this, k, p, Math.max(0.2, time), (radius < 3.7 ? 0.35 + radius * 0.5 : 2.2 * Math.pow(radius / 3.7, 0.75)), 0, land); }

  trail(object, { cls = 'light', width = 0.35, time = 0.45, second = false, paint = null } = {}) { const k = this.kit(cls), P = paint || (second ? k.line2 : k.line); const A = object?.isObject3D ? this.actorOf(object) : null, up = A ? (A.height || 1.8) * 0.42 : 0; return this.trails.add(A ? (v) => { object.getWorldPosition(v); v.y += up; } : object, P, width, time); }
  /** the body that owns this root: its trail then flies at chest height, not along the floor */
  actorOf(root) { const g = this.g, P = g.player; if (P?.root === root) return P; if (P?.body?.root === root) return P.body; const L = g.creatures?.list; if (Array.isArray(L)) for (const c of L) if (c.root === root) return c; return null; }

  /** the element lives around an actor until stop() or for `time` seconds. shield: a dome of the class. buff: rising rings. rage: a boss boils over. status: 'burn' 'soak' ... on the body */
  aura(actor, { cls = actor.cls || actor.data?.cls || 'light', strength = 1, feet = true, shield = false, buff = false, rage = false, status: name = null, time = 0 } = {}) {
    if (name) return status(this, actor, cls, name, time); if (shield) return this.shield(actor, cls, time);
    const k = this.kit(cls, actor), s = this.scale(actor), c0 = new THREE.Vector3(), c1 = new THREE.Vector3(), c2 = new THREE.Vector3(), foot = { ...k.hoop, alpha: 0.5 * Math.min(1, strength + (rage ? 0.4 : 0)), fadeIn: 0.35, fadeOut: 0.5, inner: 0.7, spin: (k.hoop.spin || 0) * 0.4 }, up = { ...k.hoop, alpha: 0.6, fade: 0.4 }, wind = { ...k.line2, alpha: 0.75 }, vel = new THREE.Vector3(); let em = 0, rg = 1, sw = 0.4, bf = 0.3; const rate = 13 * strength * (rage ? 2.2 : 1);
    const d = this.drive(time || 1e9, (u, dt) => { if (actor.alive === false) return false; const p = c0.set(actor.pos.x, footOf(actor), actor.pos.z), h = tallOf(actor), r = actor.radius || 0.5; em += dt * rate * this.density; rg += dt; sw += dt; bf += dt; while (em > 1) { em--; this.sprites.spray(k.moteCol, p.x, p.y + 0.1, p.z, 1, 0.7 + s * 0.35, null, r * 1.35); if (Math.random() < 0.25 * strength + (rage ? 0.35 : 0)) this.sprites.spray(rage ? k.bits : k.wake, p.x, p.y + h * Math.random() * 0.8, p.z, 1, (rage ? 0.5 : 0.45) + 0.2 * s, null, r); }
      if (feet && rg > 1.05) { rg = 0; this.decals.add(k.hoop.tile, p.x, p.y, p.z, r * 1.5, r * (rage ? 3 : 2.1), 1.5, foot); } if (sw > 1.1 / strength) { sw = Math.random() * 0.4; this.strands.helix(rage ? k.line : wind, c1.set(p.x, p.y + 0.1, p.z), c2.set(p.x, p.y + h * 1.05, p.z), r * 1.5, r * 0.9, 1.1, 0.95, 0, 0.8 + s * 0.2, 2.2); }
      if ((buff || rage) && bf > (rage ? 0.8 : 1.3)) { bf = 0; this.hoops.add(up, p.x, p.y + 0.1, p.z, UP, r * 2, r * 1.5, 0.75, 0, vel.set(0, h * 1.1 / 0.75, 0)); } }); return () => { d.off = true; };
  }
  /** a dome of the class with a ring at the feet and one above the head. Pops when it ends */
  shield(actor, cls, time = 0) {
    const k = this.kit(cls), D = this.domes, H = this.hoops, h = tallOf(actor), R = Math.max(h * 0.68, (actor.radius || 0.5) * 1.75) + 0.15, T = time || 60, p = actor.pos, cy = () => footOf(actor) + h * 0.5, n = new THREE.Vector3(), i = D.add({ ...k.dome, alpha: 0.95 }, p.x, cy(), p.z, 0.1, R, T, { mode: 1, flat: Math.min(1.15, Math.max(0.85, h * 0.6 / R + 0.15)), floor: footOf(actor) }), g = D.pool.gen[i]; let on = true, hit = 0;
    const flat = Math.min(1.15, Math.max(0.85, h * 0.6 / R + 0.15)), rs = [[-0.66, 0.84], [0.84, 0.62]].map(([v, w], j) => { const off = v * R * flat, q = H.add({ ...k.hoop, fade: 0.985, alpha: 0.9 }, p.x, cy() + off, p.z, UP, R * w, R * w, T, 0.1, null, j ? -1.4 : 1.2); return { q, g: H.pool.gen[q], j, off }; }); /* one ring at the feet, one above the head: the body and the face stay free */
    const end = () => { if (!on) return; on = false; d.off = true; D.finish(i, g); for (const r of rs) H.finish(r.q, r.g, 0.12); const y = cy(); this.sprites.spray(k.spark, actor.pos.x, y, actor.pos.z, 14, 0.9, null, R * 0.9); this.sprites.spray(k.bits, actor.pos.x, y, actor.pos.z, 7, 0.8, null, R * 0.9); this.debris.spray(k.chunk, actor.pos.x, y, actor.pos.z, 4, 0.7); this.hoops.add(k.hoop, actor.pos.x, y, actor.pos.z, null, R, R * 1.5, 0.3); };
    const d = this.drive(T, (u, dt, age) => { if (actor.alive === false) return false; const q = actor.pos, y = cy(); D.move(i, g, q.x, y, q.z, footOf(actor)); for (const r of rs) H.move(r.q, r.g, q.x, y + r.off, q.z, n.set(Math.sin(age * 1.1 + r.j * 2.4) * 0.17, 1, Math.cos(age * 1.3 + r.j * 2.4) * 0.17).normalize()); if ((hit += dt) > 0.28) { hit = 0; this.sprites.spray(k.mote, q.x, y, q.z, 1, 1, null, R * 0.95); } }, () => end()); return end;
  }

  /** kind: 'mark' (the class's own mark), 'pool' (a living patch of the element), 'crack', 'scorch', 'frost', 'splat', 'ring' (its emblem), 'trap', 'arena', 'safe'. returns stop(fade) */
  decal(pos, { cls = 'earth', radius = 2, time = 4, kind = 'mark', yaw, alpha = 1 } = {}) { if (kind === 'trap' || kind === 'arena' || kind === 'safe') return this.place(pos, cls, radius, time, kind); const k = this.kit(cls), N = { crack: 12, splat: 13, frost: 14, scorch: 15 }; let i; if (kind === 'pool') i = this.decals.add(16 + k.i, pos.x, pos.y, pos.z, radius * 0.25, radius, time, { a: k.wall.a, b: k.wall.b, grow: 0.35 / time, fadeIn: 0.05 / time, fadeOut: 1 - 0.5 / time, yaw, alpha }); else if (kind === 'ring') i = this.decals.add(k.hoop.tile, pos.x, pos.y, pos.z, radius, radius, time, { ...k.hoop, reveal: 0.35 / time, fadeIn: 0.02, fadeOut: 1 - 0.4 / time, inner: 1, yaw, alpha, spin: (k.hoop.spin || 0) * 0.25 }); else i = this.decals.add(N[kind] ?? k.mark.code, pos.x, pos.y, pos.z, radius * 0.8, radius, time, { ...k.mark, grow: 0.1 / time, fadeIn: 0.03 / time, fadeOut: 0.55, yaw, alpha: (k.mark.alpha ?? 1) * alpha }); const g = this.decals.pool.gen[i], stop = (fade = 0.5) => this.decals.finish(i, g, typeof fade === 'number' ? fade : 0.5); let em = 0; if (kind === 'pool') { const q = pos.clone ? pos.clone() : pos, J = this.drive(time - 0.4, (u, dt) => { em += dt * (3 + radius * 2.2) * this.density; while (em > 1) { em--; this.sprites.spray(Math.random() < 0.35 ? k.wake : k.moteCol, q.x, q.y + 0.1, q.z, 1, 0.9, null, radius * 0.85); } }); const fn = (f) => { J.off = true; stop(f); }; fn.stop = fn; return fn; } stop.stop = stop; return stop; }
  place(pos, cls, r, time, kind) {
    const k = this.kit(cls), x = pos.x, z = pos.z, y = this.floorAt(x, pos.y, z), T = Math.max(0.6, time), ids = [], D = this.decals, add = (code, r0, r1, o) => { const i = D.add(code, x, y, z, r0, r1, T, { fadeIn: 0.03, fadeOut: 1 - Math.min(0.5, 0.45 / T), inner: 1, ...o }); ids.push([i, D.pool.gen[i]]); }; let em = 0, wall = 0;
    if (kind === 'trap') { add(16 + k.i, r * 0.2, r * 0.62, { a: k.wall.a, b: k.wall.b, grow: 0.3 / T, alpha: 0.85 }); add(k.hoop.tile, r * 1.05, r * 1.05, { ...k.hoop, reveal: 0.45 / T, fadeOut: 1 - 0.4 / T, inner: 1 }); if (k.grow) this.debris.crown(k.grow, x, y, z, r * 0.92, 6, 0.42, 0.26, -0.35, T, { delay: 0.15, wave: 0.25, jitter: 0.1, rise: 0.3 }); else this.debris.spray({ ...k.chunk, shape: 'circle', omega: [0.8, 1.4], g: 0, up: 0, pull: 0, speed: 0, h: 0.5, life: [T * 0.9, T] }, x, y + 0.3, z, 5, 0.8, null, r * 0.85); }
    else if (kind === 'arena') { add(k.hoop.tile, r * 0.97, r, { ...k.hoop, reveal: 1.1 / T, alpha: 0.75, fadeIn: 0.02, inner: 1, spin: (k.hoop.spin || 0) * 0.1 }); add(k.hoop.tile, r * 0.3, r * 0.42, { ...k.hoop, reveal: 0.6 / T, alpha: 0.5, inner: 1, spin: (k.hoop.spin || 0) * -0.15 }); this.walls.add(k.wall, x, y, z, r * 0.2, r, 1.6, 1.2, { delay: 0.2 }); this.sprites.spray({ ...k.moteCol, over: 1.4 }, x, y, z, 40, 1.5, null, r); }
    else { add(k.hoop.tile, r, r, { ...k.hoop, a: [0.75, 1.3, 0.8], b: [1.2, 1.5, 1.1], add: 0.6, reveal: 0.25 / T, inner: 1 }); wall = 1; const i = this.walls.add({ st: 10, a: [0.55, 1.1, 0.65], b: [1.1, 1.4, 1.05], add: 0.7, alpha: 0.7, rise: Math.min(0.3, 0.3 / T) }, x, y, z, r * 0.98, r, 1.5, T * 1.3), g = this.walls.pool.gen[i]; ids.push([i, g, this.walls]); }
    const J = this.drive(T - 0.3, (u, dt) => { em += dt * (kind === 'trap' ? 7 : kind === 'safe' ? 9 : 12) * this.density; while (em > 1) { em--; this.sprites.spray(k.moteCol, x, y + 0.05, z, 1, kind === 'trap' ? 0.8 : 1, null, r * 0.95); } }); const stop = (f) => { J.off = true; for (const [i, g, W] of ids) (W || D).finish(i, g, typeof f === 'number' ? f : 0.3); }; stop.stop = stop; return stop;
  }


  /** warning on the ground before an attack. circle: radius. cone: radius + angle (radians, whole opening). line: length + width (or radius = half width). inner (circle, cone): closer than this many metres it stays empty and safe. returns cancel() */
  telegraph(shape, { pos, yaw = 0, radius = 3, length = 0, angle = 1.2, width = 0, time = 1, cls = 'fire', color = null, soft = false, hard = false, inner = 0 } = {}) { const c = color ? (Array.isArray(color) ? color : new THREE.Color(color).toArray()) : this.kit(cls).warn; const h = shape === 'line' ? this.warn.add(shape, pos.x, pos.y, pos.z, yaw, length || 8, width || radius * 2, time, c, soft ? 0.65 : 1, hard ? 1 : 0) : this.warn.add(shape, pos.x, pos.y, pos.z, yaw, radius || length, shape === 'cone' ? angle : 6.3, time, c, soft ? 0.65 : 1, hard ? 1 : 0, inner); return () => h.pool.kill(h.i, h.gen); }

  /** kinds: hit crit hurt heal miss weak strong block xp text */
  number(pos, text, o = {}) { this.numbers.add(pos, text, typeof o === 'string' ? { kind: o } : o); }
  /** size: of the thing that shakes the ground. A giant shakes deep and slow, a small one short and fine */
  shake(amount = 0.4, time = 0.35, size = 1) { this.shaker.add(amount, time * Math.min(1.8, Math.max(1, paceOf(size))), Math.min(1, Math.max(0, (size - 1.4) / 4))); }
  /** a heavy foot, tail or body comes down. size: of the creature in metres. Dust ring of about 0.3 x size, the ground shakes less the farther away the camera is. cls: the element answers too. power 0.5 a step, 1 a stamp, 1.6 a landing or fall */
  stamp(pos, { size = 6, cls = null, power = 1, shake = true, mark = power >= 1 } = {}) {
    const s = size / 3, R = Math.max(0.6, size * 0.3 * (0.72 + 0.28 * power)), x = pos.x, z = pos.z, y = this.floorAt(x, pos.y, z), wet = (this.g.world?.waterAt?.(x, z) ?? -1e9) >= y - 0.03, cam = this.g.camera?.position, d = cam ? Math.hypot(cam.x - x, cam.y - y, cam.z - z) : 10, m = Math.max(0.2, Math.min(3.4, 0.2 + s * 0.62)); if (d > 40 + size * 5) return;
    this.paced(paceOf(s), () => { stampDust(this, x, y, z, R, m, power, wet, d); if (cls) { const k = this.kit(cls); this.decals.add(k.hoop.tile, x, y, z, R * 0.2, R * 1.1, 0.8, { ...k.hoop, alpha: 0.75, grow: 0.7, fadeIn: 0.04, fadeOut: 0.35, inner: 0 }); this.sprites.spray(k.sparkRing, x, y + 0.2, z, 8 * power, m * 0.8, null, R * 0.4); } if (mark && !wet) this.decals.add(12, x, y, z, R * 1.05, R * 1.2, 3.2, { a: [0.05, 0.035, 0.022], b: [0.012, 0.008, 0.005], alpha: 0.8, add: 0, grow: 0.06, fadeIn: 0.02, fadeOut: 0.5, inner: 1 }); });
    if (shake) { const near = Math.max(0, 1 - d / (14 + size * 3.2)), a = Math.min(1.1, size / 16) * power * near * near; if (a > 0.02) this.shake(a, 0.34, s); }
  }
  /** a weak place on a big body: a slowly turning broken ring of light round a crystal. pos: () => Vector3. returns { set(k 0..1 how far it is broken), hit(), break(), stop() } */
  weakspot(actor, o) { return weakspot(this, actor, o); }
  /** the daylight goes for a moment: a soft veil behind all effects. amount 0..1, time in seconds */
  dim(cls = 'dark', amount = 0.5, time = 0.8) { const calm = this.g.settings?.v?.reducedMotion, c = this.kit(cls).c('deep', 0.4); this.night.add(c, Math.min(0.72, amount) * (calm ? 0.5 : 1) * (0.5 + 0.15 * this.day), time); }
  flash(color = '#ffffff', amount = 0.35, time = 0.2) { const c = Array.isArray(color) ? color : PAL[color] ? pal(color).hot : new THREE.Color(color).toArray(); const calm = this.g.settings?.v?.reducedMotion; this.screen.add(c, Math.min(calm ? 0.14 : 0.8, amount), calm ? Math.max(0.35, time) : time, 0.35); }
  slowmo(scale = 0.25, time = 0.3) { if (!this.slow.length) this.baseScale = this.g.timeScale || 1; const s = Math.max(0.02, scale); this.slow.push({ s, t: time }); this.g.timeScale = Math.min(this.g.timeScale, s); }
  light(pos, color, power = 1, time = 0.4) { const c = Array.isArray(color) ? color : PAL[color] ? this.kit(color).light : new THREE.Color(color).toArray(); return this.lights.add(pos, c, Math.min(2.4, power > 3 ? power / 6 : power), time); }
  /** frozen after-image of an actor (or any Object3D) in the colours of a class */
  ghost(actor, { cls = 'electric', time = 0.4, strength = 1 } = {}) { const k = this.kit(cls, actor); const G = k.ghost || [k.dome.a, k.dome.b]; this.ghosts.add(actor.root || actor, G[0], G[1], time, Math.min(0.6, Math.max(0.2, k.add * 0.7)), strength); }
  /** size of the effects of a body: 1 for a creature of about 3 m, 0.3 for a wren, about 5 for a giant of 26 m */
  scale(actor) { const h = actor?.height || 1.8, L = actor?.size, q = L > 0 ? (h / 2.2 + L / 3) * 0.5 : h / 2.2; return q > 1 ? Math.min(6, Math.pow(q, 0.8)) : Math.max(L > 0 ? 0.3 : 0.65, Math.pow(q, 0.9)); }
  /** everything short that begins inside fn takes `pace` times as long */
  paced(pace, fn, a, b, c) { const q = this.pace; this.pace = pace; try { return fn(a, b, c); } finally { this.pace = q; } }

  /** world place of the creature's power source this frame (mark `power` of its model), or null when it has none */
  /** everything that burns, flows and breaks when a legendary rises (fx/ascend.js) */
  ascend(o) { return new Ascend(this, o); }
  /** a full drop lets go of a bone of this creature and hisses out on the ground: { from: 'spine*' | names | [bone, x, y, z], n, size in metres, color, tip }. See fx/drops.js */
  drip(actor, o = {}) { const I = actor?.view?.info, id = I?.id || actor?.data?.id || ''; return I ? this.drops.drip(I, this.kitOf(id, id.split('_')[0]) || this.kit(o.cls || actor.cls || id.split('_')[0]), { size: Math.min(0.3, 0.022 * (actor.size || 2.5)), ...o }) : 0; }
  source(actor, out) { return this.wonders?.source(actor, out) || null; }
  /** the element is drawn in before a move and the power of the creature swells. o: cls, kind, time (until the strike leaves), lock (until the direction is fixed), power, finisher, tell (a foe: must be seen from far). returns stop() */
  windup(actor, o = {}) { return windup(this, actor, o); }
  /** a ring creature jumps into the fight. returns { land, end } in seconds */
  tagIn(actor, cls) { return tagIn(this, actor, cls); }
  /** two elements meet on a target (actor or point). returns the name of the pair (fx.REACTIONS), or null */
  reaction(clsA, clsB, target, o) { return reaction(this, clsA, clsB, target, o); }
  get REACTIONS() { return REACTIONS; }
  /** everyday effects: arrow splash bite catch campfire steam place build chop mine gather care sleep dust. returns stop() for those that go on */
  simple(name, pos, o = {}) { const r = SIMPLE[name]?.(this, pos, o); return typeof r === 'function' ? r : () => {}; }
  fishline(from, to, o) { return fishline(this, from, to, o); }

  /** complete show for a move. returns { hits:[seconds from now], end, pos, cancel(), trigger() }. extra options: range, radius, time, wind, power, onHit(pos,target), scale */
  cast(kind, cls, o = {}) { return this.paced(o.combat ? paceOf(this.scale(o.actor) * (o.scale || 1)) : 1, () => this.cast_(kind, cls, o)); }
  cast_(kind, cls, o) { if (o.actor) this.meet(o.actor, o.target); const f = KINDS[kind] || KINDS.burst, k = this.kit(cls, o.actor); if (o.actor && (o.finisher || kind === 'slam')) this.wonders.strike(o.actor, { time: o.finisher ? 1.4 : 0.95, big: o.finisher ? 1.6 : 1 }); if (o.finisher) { this.grand = this.time + 1.1; this.dim(cls, cls === 'dark' ? 0.66 : 0.3, 1); } const own = o.actor && OWN[o.actor.id + ':' + kind]; if (own) this.after(own.delay || 0, () => own(this, k, o)); return f(this, k, o); }
}
