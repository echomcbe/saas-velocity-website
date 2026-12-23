// A place for one shot of the ending: the real place in the world, with real light, grass and weather, or (when the world is only a flat test field) the same picture on a small painted stage.
// new Site(S, 'barley_road', {hour, weather, yaw}); await L.open(cast) where cast(L) puts the actors down and gives back run(t, dt). x = right, z = towards the viewer, metres from the place.
import * as THREE from 'three';
import { Place, alive } from './world.js';
import { Beast, Person, Ring, hasModel } from './actors.js';
import { Flare, Motes } from './motes.js';
import { sky, ridge, floor, grass } from './build.js';
import { noise } from '../../util.js';
import { prop } from '../../people/props.js';

const A = new THREE.Vector3(), B = new THREE.Vector3();
const SKY = { day: ['#7fb4dc', '#c4dce8', '#dfe8ea'], dawn: ['#3a5078', '#c98a6a', '#e0b08a'], gold: ['#c98a4e', '#ecc890', '#eccb96'], night: ['#141e36', '#2a3654', '#18223a'] };

export class Site {
  constructor(S, name, o = {}) {
    this.S = S; this.film = S.film; this.g = S.film.g; this.o = o; this.name = name; this.real = alive(this.g) && !!this.g.story.places.at(name); this.loose = []; S.travel = true;
    if (this.real) { this.P = new Place(S, this.film, name, o); S.world = true; const W = this.g.world, y = () => this.P.at.y; this.set = { rest: () => S.rest(), scene: this.g.scene, actors: S.actors, film: this.film, g: this.g, ground: (x, z) => W.groundAt(x, y() + (o.reach || 3), z), mesh: (geo, mat, q = {}) => { const m = new THREE.Mesh(geo, mat); m.castShadow = q.cast !== false; m.receiveShadow = true; m.userData.film = 1; (q.in || this.g.scene).add(m); this.loose.push(m); S.junk.push(geo, mat); return m; } }; }
    else { this.set = S; this.yaw = 0; }
    const over = S.over; S.over = () => { over?.(); for (const m of this.loose) m.removeFromParent(); this.lampBack?.(); };
  }
  async open(cast) {
    const S = this.S, g = this.g, o = this.o; if (this.real) { const W = g.world, P = this.P; if (o.move) { P.at.x += o.move[0]; P.at.z += o.move[1]; } S.dim = o.dim; Place.keep(this.film).far = true; if (g.player?.pos) g.player.pos.copy(P.at); W.hour = o.hour ?? 9; if (o.weather) W.setWeather(o.weather, true); g.camera.position.copy(P.at).y += 2; g.camera.updateMatrixWorld(); await W.teleport(P.at); P.at.y = W.groundAt(P.at.x, P.at.y + 6, P.at.z); P.enter(); } else this.stage();
    const run = await cast(this); S.run = (t, dt) => { if (this.real) this.P.live(dt); run(t, dt); }; for (const a of S.actors) for (const r of [a.root, a.holder, a.obj]) if (r) r.userData.film = 1;
    if (this.real) { S.update(1 / 60); S.t = 0; const r = g.renderer; try { await Promise.race([r.compileAsync(g.scene, g.camera), new Promise((k) => setTimeout(k, 3000))]); S.own(this.film.post.raw); r.setRenderTarget(null); } catch (e) { console.warn('film: ' + e.message); } S.spoke = undefined; }
  }
  stage() {
    const S = this.S, h = this.o.hour ?? 9, k = h < 5.5 || h > 20 ? 'night' : h < 7.6 ? 'dawn' : h > 16.5 ? 'gold' : 'day', c = SKY[k], low = this.film.low; S.groundFn = (x, z) => 0.16 * noise(x * 0.22, z * 0.22) + 0.05 * noise(x * 0.9, z * 0.9); const q = sky(S, { at: [6, 6], z: -80, w: 320, h: 130, y0: -40, step: 3.4, depth: 0.2, a: c[0], b: c[1], gold: k === 'night' ? 0.4 : 0.15, scale: 0.18 }); q.material.fog = false; ridge(S, { z: -46, y: -2, h: 9, f: 0.04, seed: 8, w: 220, a: '#5a6b52', b: '#93a07a', gold: 0 }); ridge(S, { z: -28, y: -2, h: 4, f: 0.07, seed: 3, w: 160, a: '#5c7040', b: '#9aa860', gold: 0 }); floor(S, { w: 90, d: 60, at: [0, -10], a: '#6f7d42', b: '#a7ac66', nx: 120, nz: 90, step: 1.2 }); grass(S, { n: low ? 4000 : 11000, w: 44, d: 30, at: [0, -3], h: 0.4, a: '#66763a', b: '#b2b566', free: this.o.path });
    const P = { day: [2.9, '#fff0d0', [-9, 13, 7], '#a9c4e0', 0.9], dawn: [2.4, '#ffc890', [-14, 5, 3], '#7f8fc0', 0.7], gold: [2.7, '#ffc27a', [13, 6, 5], '#b09a90', 0.7], night: [0.8, '#8fa8dc', [-8, 12, 5], '#2c3a60', 0.6] }[k]; S.light({ key: { from: P[2], at: [0, 0, 0], color: P[1], k: P[0], box: 16 }, rim: { from: [9, 6, -12], color: P[1], k: 0.7 }, hemi: [P[3], '#5c5a3c', P[4]], fog: [c[2], 0.009], back: c[2] }); S.look({ bloom: 0.15, vig: 0.55, con: 0.25, sat: 1.05, ex: 1 });
  }
  // ---- places ----
  /** Point of the place in the world: x right, z towards the viewer, y above the floor. */
  spot(x, z, y = 0, out = new THREE.Vector3()) { if (!this.real) return out.set(x, this.S.ground(x, z) + y, z); this.P.foot(x, z, out); out.y += y; return out; }
  /** The same without looking for the floor: y above the middle of the place. */
  pt(x, y, z, out = new THREE.Vector3()) { return this.real ? this.P.pt(x, y, z, out) : out.set(x, y, z); }
  face(yaw) { return yaw + (this.real ? this.P.out : 0); }
  shoot(from, look, lens = 42, y0 = 0.45) { if (this.real) this.P.shoot(from, look, lens, y0); else this.S.shoot(from, look, lens); }
  // ---- actors ----
  person(look, x, z, yaw = 0, o = {}) { if (typeof look === 'string') look = this.g.data?.npcs?.[look]?.look || { build: 'medium' }; const p = new Person(this.set, { ...look, model: undefined }, { ...o, real: this.real, life: 1, yaw: this.face(yaw) }); this.spot(x, z, 0, p.pos); if (o.clip) p.play(o.clip, { loop: true, hold: true, ...(o.how || {}) }); if (o.up !== undefined) p.fixY = p.pos.y + o.up; return p; }
  async beast(ids, x, z, yaw = 0, o = {}) { const id = await pick(ids), b = await Beast.load(this.set, id, { ...o, real: this.real, life: 1, paint: 1.05, yaw: this.face(yaw) }); this.spot(x, z, 0, b.pos); b.last.copy(b.pos); if (o.clip) b.play(o.clip, { loop: true, hold: true }); if (o.up !== undefined) b.air = o.air ?? 0; if (o.up !== undefined) b.pos.y += o.up; return b; }
  flare(x, y, z, o = {}) { const f = new Flare(this.set, o); f.obj.userData.film = 1; this.spot(x, z, y, f.pos); return f; }
  /** Rain that a camera can see. */
  rain(o = {}) { const at = this.pt(0, 4, 2), m = new Motes(this.set, { n: this.film.low ? 900 : 2400, box: [18, 10, 18], at: [at.x, at.y, at.z], size: 0.42, shape: 'streak', color: '#c4d4ec', solid: true, drift: [-1.2, -13, 0], sway: 0.02, twinkle: 0, glow: 0.9, ...o }); m.obj.userData.film = 1; return m; }
  mat(color, o = {}) { const m = new THREE.MeshStandardMaterial({ color, roughness: 0.85, ...o }); return m; }
  /** Something small to hold. */
  give(p, name, hand = 'right') { const q = typeof name === 'string' ? prop(name) : name; if (q) p.h.hold(q, hand); return q; }
  bun(k = 1) { const g = new THREE.SphereGeometry(0.075, 16, 10); g.scale(1, 0.62, k); const m = this.mat('#d9964a', { roughness: 0.6 }), q = new THREE.Mesh(g, m); q.castShadow = true; q.userData.film = 1; this.S.junk.push(g, m); return q; }
  put(o, x, y, z) { this.spot(x, z, y, o.position); this.set.scene.add(o); o.userData.film = 1; this.loose.push(o); return o; }
  /** One warm lamp. In the world it borrows a lamp that is not needed, so nothing has to be built again. */
  lamp(x, y, z, o = {}) { if (!this.real) { const p = this.S.point(0, { at: [x, y, z], ...o }); return { k: (k) => { p.intensity = k; } }; } let L = null; this.g.scene.traverse((q) => { if (q.isPointLight && !L && q.intensity === 0 && !q.castShadow && seen(q)) L = q; }); if (!L) return { k() {} }; const was = { p: L.position.clone(), c: L.color.clone(), d: L.distance, e: L.decay }; this.spot(x, z, y, L.position); if (L.parent !== this.g.scene) L.parent.worldToLocal(L.position); L.color.set(o.color || '#ffb566'); L.distance = o.dist || 12; L.decay = o.decay || 1.5; this.lampBack = () => { L.intensity = 0; L.position.copy(was.p); L.color.copy(was.c); L.distance = was.d; L.decay = was.e; }; return { k: (k) => { L.intensity = k; } }; }
}
const seen = (o) => { while (o) { if (!o.visible) return false; o = o.parent; } return true; };
/** The first of these creatures that already has a body. */
export async function pick(ids) { const L = [].concat(ids); for (const id of L) if (await hasModel(id)) return id; return L[0]; }
export const have = async (id) => !!(await hasModel(id));

/** The storyteller: Aeonyx when it has a body, before that the great ring itself, which leans and looks like somebody. */
export class Elder {
  static async make(L, x, z, yaw, o = {}) { const e = new Elder(); e.L = L; e.size = o.size || 9; e.base = L.spot(x, z, o.up || 0).clone(); e.t = 0; e.want = e.yaw = L.face(yaw); e.tilt = 0; e.wantTilt = 0; e.joy = 0; if (await have('aeonyx')) { e.b = await Beast.load(L.set, 'aeonyx', { real: L.real, life: 1, size: e.size, yaw: e.yaw }); e.b.pos.copy(e.base); if (o.up) e.b.air = o.air ? 1 : 0; if (o.clip) e.b.play(o.clip, { loop: true, hold: true }); } else { e.r = await Ring.load(L.set, 'first', { size: e.size * 0.42, shadow: true }); e.r.pos.copy(e.base).y += e.size * 0.36; } e.f = new Flare(L.set, { size: e.size * 1.1, color: '#ffe2a8', k: 0 }); e.f.obj.userData.film = 1; e.mid = new THREE.Vector3(); L.S.actors.push(e); return e; }
  play(n, o) { this.b?.play(n, o); if (n === 'happy' || n === 'land') this.joy = 1; }
  look(p) { this.b?.anim.lookAt(p || null); }
  /** Light while it speaks. */
  say(k) { this.voice = k; }
  update(dt) {
    this.t += dt; let e = (this.want - this.yaw) % 6.2832; if (e > Math.PI) e -= 6.2832; if (e < -Math.PI) e += 6.2832; this.yaw += e * Math.min(1, dt * 1.6); this.tilt += (this.wantTilt - this.tilt) * Math.min(1, dt * 1.4); this.joy = Math.max(0, this.joy - dt * 0.6); const s = this.size;
    if (this.b) { this.b.yaw = this.yaw; this.b.anim.bone('chest')?.getWorldPosition(this.mid); if (!this.mid.lengthSq()) this.mid.copy(this.b.pos).y += s * 0.4; } else { const r = this.r.root, j = this.joy, hop = Math.abs(Math.sin(j * 9)) * j * s * 0.05; r.rotation.set(this.tilt + 0.03 * Math.sin(this.t * 0.9), this.yaw, 0.66 + j * 0.5 * Math.sin(this.t * 7) * 0.3, 'YXZ'); r.position.copy(this.base).y += s * 0.4 + hop + Math.sin(this.t * 0.8) * s * 0.008; this.mid.copy(r.position); }
    this.f.pos.copy(this.mid); this.v = (this.v || 0) + ((this.voice || 0) - (this.v || 0)) * Math.min(1, dt * 14); this.f.k(0.1 + 0.42 * this.v);
  }
  dispose() {}
}
/** How loud the storyteller is right now, 0..1, from the words on the screen. */
export function voice(S, t) { let u = -1, n = 0; for (const L of S.shot?.say || []) if (t >= L.at) { u = t - L.at; n = L.text.length; } const D = 0.5 + n * 0.062; if (u < 0 || u > D) return 0; return Math.min(1, u * 5) * Math.min(1, (D - u) * 3) * (0.45 + 0.55 * Math.abs(Math.sin(u * 6.1) * Math.cos(u * 3.7 + 1))); }
void A; void B;
