// The living ring: what the body of Aeonyx means for the fight. His body and his horns ARE the circle; twelve parts of it carry the nature and the sign of the twelve classes, in the order RAINBOW.
//   shape(name)   circle: he lies asleep, a closed ring on the floor with one way in, between the tip of his horns and the tip of his tail (that is where his nose points)     twelve: he stands, and one can run through between his legs     whole: the ring has opened to its full length, with gaps between body and floor
//   part(cls)     where that class sits in the circle      weak(cls)  the place on the ground where one reaches it: its light runs down the nearest leg (or lies inside the sleeping ring)
//   Whoever stands in that light, or strikes the sign itself, hits him harder. The same light is where the power of that class comes out: reward and danger in one place.
//   mark          the sign as something to aim at: a fighter without a life of its own, every blow on it lands on him (`part` in rules.js)
// Numbers from his model win over the ones here: data/models.json, aeonyx: hull {circle|twelve|whole: [[forward, side, radius], ...]} and halo {r, ring}, metres at the size in the dex. Bones: halo, part_<class>, foot_FL.. (see WANT at the end).
import * as THREE from 'three';
import { clamp, damp } from '../util.js';
import { RAINBOW, HOT, MAIN, mat } from './stage.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const TAU = Math.PI * 2, V = new THREE.Vector3(), W = new THREE.Vector3(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), SIZE = 45, RING = 14, LIE = 19.5, MOUTH = 0.31; // the standing ring, and the sleeping one: 19.5 m to the middle of his back (22.5 outside, 16.5 inside, as the land has its mould), with a way in of six metres
const lying = () => { const L = [], n = 20; for (let i = 0; i < n; i++) { const a = MOUTH + i / (n - 1) * (TAU - 2 * MOUTH); L.push([Math.cos(a) * LIE, Math.sin(a) * LIE, i === 0 ? 2.2 : 3]); } return L; }; // first the tip of the tail, last the head
const HULL = { circle: lying(), twelve: [[-8, -3.6, 1.7], [-8, 3.6, 1.7], [11, -5, 2.1], [11, 5, 2.1]], whole: [[-23, 0, 1.4], [-19.5, 1.2, 1.6], [-16, 0, 1.8], [-6, -4, 1.8], [-6, 4, 1.8], [10, -5.2, 2.2], [10, 5.2, 2.2]] };
export const POOL = 5.4, MORE = 1.4; // how wide the light on the ground is, and how much more a blow counts there

/** The sign of the class that is awake, there to be aimed at. */
class Mark {
  constructor(B) { const c = B.c; this.B = B; this.part = c; this.id = 'aeonyx_sign'; this.name = B.info.name; this.cls = c.cls; this.data = { id: this.id, name: this.name, cls: c.cls, stages: [{ name: this.name }], moves: [] }; this.level = c.level || 60; this.team = 'wild'; this.wild = false; this.stage = 3; this.radius = 2; this.height = 14; this.size = 4; this.tall = this.long = 1; this.pos = c.pos.clone(); this.vel = new THREE.Vector3(); this.yaw = 0; this.status = {}; this.energy = this.maxEnergy = 100; this.hp = this.maxHp = 1e6; this.alive = true; this.nature = null; this.root = null; }
  play() { return 0.3; } stop() {} calm() {} lookAt() {}
}

const FALL = { vertexShader: 'varying float h; varying float s; void main(){ h = position.y; vec4 p = modelViewMatrix * vec4(position, 1.); vec3 n = normalize(normalMatrix * vec3(position.x, 0., position.z)); s = abs(dot(normalize(-p.xyz), n)); gl_Position = projectionMatrix * p; }', // the light of a sign, on its way down to the ground
  fragmentShader: 'varying float h; varying float s; uniform vec3 c; uniform float k, t; void main(){ float w = .82 + .18 * sin(h * 26. + t * 5.); gl_FragColor = vec4(c * s * s * w * (.18 + .55 * pow(1. - h, 2.) + .35 * smoothstep(.75, 1., h)) * k, 1.); }' };
class Light {
  constructor(L) { this.L = L; this.cls = null; this.k = 0; this.want = null; this.pos = new THREE.Vector3(); this.from = new THREE.Vector3(); this.eye = null; this.i = -1; }
  update(dt) {
    const L = this.L, S = L.B.rig, on = this.want && this.want === this.cls && !L.dark; this.k = damp(this.k, on ? 1 : 0, on ? 3 : 9, dt); if (this.want !== this.cls && this.k < 0.05) { this.cls = this.want; this.i = -1; this.eye?.stop(); this.eye = this.cls ? S.eye(POOL, HOT[this.cls]) : null; } const cls = this.cls; if (!cls) { if (this.beam) this.beam.visible = false; return; }
    const first = this.i < 0; L.part(cls, this.from); this.i = L.weak(this.from, this.i, V); if (first) this.pos.copy(V); else { this.pos.x = damp(this.pos.x, V.x, 5, dt); this.pos.z = damp(this.pos.z, V.z, 5, dt); this.pos.y = V.y; } this.eye?.set(this.pos.x, this.pos.z, this.k * 0.9, 0, 0.94 + 0.03 * Math.sin(S.t * 3));
    if (!this.beam) { this.u = { c: { value: new THREE.Color() }, k: { value: 0 }, t: { value: 0 } }; this.beam = new THREE.Mesh((L.geo ||= new THREE.CylinderGeometry(0.35, 1.5, 1, 20, 1, true).translate(0, 0.5, 0)), mat(FALL, this.u, { blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); this.beam.frustumCulled = false; S.root.add(this.beam); }
    W.subVectors(this.from, this.pos); const len = W.length(); this.beam.visible = this.k > 0.02 && len > 2; if (this.beam.visible) { this.beam.position.copy(this.pos); this.beam.quaternion.copy(Q.setFromUnitVectors(UP, W.divideScalar(len))); this.beam.scale.set(1, len, 1); this.u.c.value.set(MAIN[cls]); this.u.k.value = this.k; this.u.t.value = S.t; }
  }
  has(p, r = 0) { return this.k > 0.4 && hyp(p.x - this.pos.x, p.z - this.pos.z) < POOL + r; }
  stop() { this.eye?.stop(); if (this.beam) { this.beam.removeFromParent(); this.beam.material.dispose(); } }
}

export class Living {
  constructor(B) { this.B = B; this.C = B.C; this.g = B.g; this.c = B.c; this.name = null; this.lights = [new Light(this), new Light(this)]; this.mark = null; this.dark = true; this.was = this.c.footprint; this.c.glows = (from, o) => this.glows(from, o); }
  get line() { const i = this.c.view?.info; return i && !i.placeholder ? i.rec || null : null; }
  get k() { return (this.c.size || SIZE) / SIZE; }
  /** How far the middle of his back is from the middle of the circle. */
  get ring() { return (this.line?.halo?.r || RING * this.k); }
  /** The same for the sleeping ring: measured on his footprint. */
  get lie() { const H = this.line?.hull?.circle; if (!H?.length) return LIE * this.k; let s = 0; for (const h of H) s += hyp(h[0], h[1]); return s / H.length; }
  shape(name) { this.name = name; const own = this.line?.hull?.[name], k = own ? 1 : this.k; this.c.footprint = (own || HULL[name]).map(([f, s, r]) => ({ f: f * k, s: s * k, r: r * k })); this.B.loom(); for (const l of this.lights) l.i = -1; }
  /** Circle number i of his footprint, as a place in the world. */
  spot(i, out) { const c = this.c, h = c.footprint[i], s = Math.sin(c.yaw), k = Math.cos(c.yaw); return out.set(c.pos.x + s * h.f + k * h.s, c.pos.y, c.pos.z + k * h.f - s * h.s); }
  /** Where a class sits in the circle: from his bones, or worked out from the ring. */
  part(cls, out) {
    const c = this.c, b = c.view?.bone?.('part_' + cls), i = RAINBOW.indexOf(cls), a = (i + 0.5) / 12 * TAU, r = this.ring, s = Math.sin(c.yaw), k = Math.cos(c.yaw); if (b) return b.getWorldPosition(out); if (this.name === 'circle') { const q = this.lie; return out.set(c.pos.x + Math.sin(c.yaw + a) * q, c.pos.y + 3.2, c.pos.z + Math.cos(c.yaw + a) * q); }
    const w = this.name === 'whole' ? 1.7 : 1, f = Math.cos(a) * r * w; return out.set(c.pos.x + s * f, c.pos.y + r * 1.35 + Math.sin(a) * r * (w > 1 ? 0.6 : 1), c.pos.z + k * f);
  }
  /** The place on the ground where that part can be reached: the nearest leg, on your side of him; he sleeps: the inside of his ring. Stays with one leg until another is clearly nearer. Returns its number. */
  weak(from, was, out) {
    const c = this.c, H = c.footprint, m = this.B.aim, s = Math.sin(c.yaw), k = Math.cos(c.yaw), side = (m.pos.x - c.pos.x) * k - (m.pos.z - c.pos.z) * s; let b = 0, bs = 1e9; for (let i = 0; i < H.length; i++) { this.spot(i, W); const d = hyp(W.x - from.x, W.z - from.z) + (this.name !== 'circle' && H[i].s * side < 0 ? 7 : 0) - (i === was ? 5 : 0); if (d < bs) { bs = d; b = i; } }
    this.spot(b, out); if (this.name === 'circle') { const d = hyp(out.x - c.pos.x, out.z - c.pos.z) || 1, q = (d - H[b].r - 1) / d; out.x = c.pos.x + (out.x - c.pos.x) * q; out.z = c.pos.z + (out.z - c.pos.z) * q; } this.B.ground(out); return b;
  }
  /** Which one or two classes glow now. */
  wake(a, b = null) { this.lights[0].want = a; this.lights[1].want = b; const I = this.c.view?.info; if (I?.wake) for (const q of RAINBOW) I.wake(q, q === a || q === b ? 1 : 0); }
  /** From rules.js: how much more this blow counts, 1 = nothing special. */
  glows(from, o) { if (this.dark || !from) return 1; if (o.lit || this.lights[0].has(from.pos, (from.radius || 0.5) * 0.5) || this.lights[1].has(from.pos, (from.radius || 0.5) * 0.5)) { this.B.litHit?.(from); return MORE; } return 1; }
  /** The nearer of the glowing places. */
  near(p) { const [a, b] = this.lights; return b.cls && b.k > 0.4 && hyp(p.x - b.pos.x, p.z - b.pos.z) < hyp(p.x - a.pos.x, p.z - a.pos.z) - (this.at === b ? -3 : 3) ? b : a; }
  update(dt) {
    for (const l of this.lights) l.update(dt); const B = this.B, C = this.C, on = B.on && !this.dark && this.lights[0].k > 0.3; let m = this.mark; if (!on) { if (m) this.drop(); return; } const l = (this.at = this.near(B.aim.pos)), c = this.c;
    if (!m) { m = this.mark = new Mark(B); C.addFighter(m, { team: 'wild', role: 'part' }); } const T = m.fight, F = c.fight; if (T) { T.def = F.def; T.stagMax = 1e9; T.stag = 0; T.tier = F.tier; } m.cls = c.cls; m.cls2 = c.cls2; m.hp = m.maxHp; const h = c.footprint[Math.max(0, l.i)] || c.footprint[0]; this.spot(Math.max(0, l.i), m.pos); m.radius = h.r; m.height = clamp(C.tall(c) * 0.4, 4, 18);
    const P = this.g.player; if (P.lockTarget === c) P.lockTarget = m; // the view and your blows go to a place you can reach
  }
  drop() { const m = this.mark; if (!m) return; this.mark = null; m.alive = false; this.C.removeFighter(m); const P = this.g.player; if (P.lockTarget === m) P.lockTarget = this.B.on && this.B.alive !== false ? this.c : null; }
  /** Is this place under his belly, between his legs? */
  under(p) { if (this.name === 'circle') return false; const c = this.c, H = c.footprint, s = Math.sin(c.yaw), k = Math.cos(c.yaw), dx = p.x - c.pos.x, dz = p.z - c.pos.z, f = dx * s + dz * k, q = dx * k - dz * s; let a = 1e9, b = -1e9, w = 0; for (const h of H) if (h.s) { a = Math.min(a, h.f); b = Math.max(b, h.f); w = Math.max(w, Math.abs(h.s)); } return f > a && f < b && Math.abs(q) < w; }
  dispose() { this.drop(); for (const l of this.lights) l.stop(); this.geo?.dispose(); const c = this.c; delete c.glows; if (this.was) c.footprint = this.was; else delete c.footprint; }
}
