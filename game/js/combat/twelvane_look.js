// What the fight with Twelvane looks like: its twelve feathers as things of their own, first standing in the ground around it and waiting to be chosen, then flying, then lit on your side; and the wheel of the twelve classes under it.
// Only looks and movement live here; who hits whom is in twelvane.js. The feathers are cut out of the real model (twelvane_feathers.js); until that is done, or for a model without them, twelve pieces made here stand in.
import * as THREE from 'three';
import { clamp, angDiff, smooth, damp, lerp } from '../util.js';
import { Stage, MAIN, HOT, DEEP, mat } from './stage.js';
import { ORDER } from './signs.js';
import { Forms } from './forms.js';
import { feathers } from './twelvane_feathers.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const HOOP = new THREE.Vector3(0, Math.sin(Math.PI / 20), Math.cos(Math.PI / 20)), HOOPS = [0.21, -0.13, 0.08], TAU = Math.PI * 2, V = new THREE.Vector3(), W = new THREE.Vector3(), Q = new THREE.Quaternion(), C2 = new THREE.Color();
const table = (u, x, y) => { let i = 0; while (i < x.length - 2 && u > x[i + 1]) i++; const t = clamp((u - x[i]) / (x[i + 1] - x[i] || 1)); return y[i] + (y[i + 1] - y[i]) * t * t * (3 - 2 * t); }, saw = (u, f, s) => (u * f + s) % 1, bell = (u, m, w) => Math.exp(-(((u - m) / w) ** 2));
// how the torn outer edge of each piece grew on: flames, a wave, ice needles, steps of rock, leaves, one spire, feathers, a bolt, petals, bubbles, rays, a bite taken out
const CREST = { fire: (u) => 1.25 * saw(u, 3.2, 0.1) ** 1.6 * (0.5 + u), water: (u) => 1.15 * bell(u, 0.62, 0.16) + 0.5 * bell(u, 0.27, 0.11), ice: (u) => 1.2 * table(u, [0, 0.18, 0.24, 0.52, 0.58, 0.82, 0.86, 1], [0, 0.55, 0.2, 1, 0.3, 0.72, 0.1, 0]), earth: (u) => 0.85 * table(u, [0, 0.12, 0.16, 0.36, 0.39, 0.62, 0.65, 0.84, 0.88, 1], [0, 0.1, 0.55, 0.6, 1, 1, 0.6, 0.5, 0.1, 0]), leaf: (u) => 0.55 + 0.55 * saw(u, 6.5, 0) ** 1.3, magic: (u) => 1.35 * bell(u, 0.72, 0.11) + 0.25, sky: (u) => 0.95 * saw(u, 3, 0.35) ** 0.6, electric: (u) => 1.25 * table(u, [0, 0.3, 0.33, 0.6, 0.63, 0.92, 1], [0, 1, 0.15, 1.1, 0.2, 0.9, 0]), fairy: (u) => Math.abs(Math.sin(u * Math.PI * 3)) ** 0.55, poison: (u) => 1.1 * Math.abs(Math.sin(u * Math.PI * 4)) ** 3 + 0.1, light: (u) => 1.3 * (1 - Math.abs(saw(u, 4, 0) * 2 - 1)) ** 1.8, dark: (u) => -0.42 * bell(u, 0.5, 0.22) };

/** One slice of the first ring, 1 long: moonstone outside, and inside, where it was cut, what it is made of. x along the ring, y outwards, z to the front. */
function sliceGeo(cls) {
  const n = 44, len = 1, RC = 1.09, wide = 0.2, tilt = 0.95, F = { p: [], c: [] }, B = { p: [], c: [] }, main = new THREE.Color(MAIN[cls]), hot = new THREE.Color(HOT[cls]), deep = new THREE.Color(DEEP[cls]), pearl = new THREE.Color('#e9edf6'), dusk = new THREE.Color('#8f9cc4'), col = new THREE.Color();
  const ny = -Math.cos(tilt), nz = Math.sin(tilt), by = Math.sin(tilt), bz = Math.cos(tilt), at = (u) => { const t = (u - 0.5) * len / RC; return [Math.sin(t) * RC, Math.cos(t) * RC - RC + 0.88 * clamp(u - 0.6) ** 2]; }, half = (u) => wide * table(u, [0, 0.07, 0.22, 0.44, 0.68, 0.88, 1], [0.03, 0.46, 0.9, 1.05, 0.78, 0.34, 0.02]), crest = (u) => CREST[cls](u) * Math.sin(Math.PI * clamp(u)) ** 0.6;
  const grid = (O, m, fn) => { const P = [], K = []; for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const q = fn(i / n, j / m); P.push(q); K.push(col.clone()); } for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * (m + 1) + j, b = a + 1, c = a + m + 1, d = c + 1; for (const k of O.flip ? [a, b, c, b, d, c] : [a, c, b, b, c, d]) { O.p.push(...P[k]); O.c.push(K[k].r, K[k].g, K[k].b); } } };
  grid(F, 8, (u, v) => { const [x, y] = at(u), w = half(u), s = v * 2 - 1, g = -w * 0.2 * (1 - s * s), e = Math.abs(s); col.copy(hot).lerp(main, smooth(0.1, 0.55, e + 0.12 * Math.sin(u * 31))).lerp(deep, smooth(0.62, 1, e)); return [x, y + by * w * s + ny * g, bz * w * s + nz * g]; });
  B.flip = true; grid(B, 12, (u, v) => { const [x, y] = at(u), w = half(u), q = v * Math.PI, r = Math.sin(q), k = crest(u), out = w * (r ** 0.8 * 0.95 + k * r ** 5), s = -Math.cos(q); col.copy(pearl).lerp(dusk, 0.55 * smooth(0.7, 0, r)).lerp(main, 0.62 * smooth(0.5, 1.6, k * r ** 5 + 0.25)); return [x + w * 0.5 * k * r ** 5, y + by * w * s - ny * out, bz * w * s - nz * out]; });
  const make = (O) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(O.p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(O.c, 3)); g.computeVertexNormals(); return g; }; return [make(F), make(B)];
}

// ---- one of the twelve: a fighter while it is loose, a light when it has come home ----
class Piece {
  constructor(rig, cls, i) {
    this.rig = rig; this.B = rig.B; this.i = i; this.id = 'twelvane_' + cls; this.cls = cls; const n = rig.B.name(cls); this.name = 'The ' + n; this.data = { id: this.id, name: this.name, cls, stages: [{ name: this.name }], moves: [] }; this.level = rig.B.c.level || 60; this.team = 'wild'; this.radius = 1.05; this.height = 2.3; this.pos = new THREE.Vector3(); this.mid = new THREE.Vector3(); this.vel = new THREE.Vector3(); this.yaw = 0; this.status = {}; this.energy = this.maxEnergy = 100; this.hp = this.maxHp = 100; this.alive = true; this.loose = this.lit = false; this.last = 0; this.state = 'home'; this.t = 0; this.lift = 1.2; this.roll = 0; this.size = 1; this.glow = 0.4; this.flash = 0; this.drop = 0; this.spot = new THREE.Vector3(); this.ang = i / 12 * TAU; this.seed = i * 1.7; this.nature = null; this.state3 = 0;
    const [f, b] = sliceGeo(cls); this.root = new THREE.Group(); this.root.name = this.id; this.face = new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false, side: THREE.DoubleSide }); this.hot = new THREE.Color(HOT[cls]); this.main = new THREE.Color(MAIN[cls]); this.edge = new THREE.MeshBasicMaterial({ color: HOT[cls], side: THREE.BackSide, toneMapped: false }); this.meshes = [new THREE.Mesh(f, this.face), new THREE.Mesh(b, rig.pearl), new THREE.Mesh(b, this.edge)]; this.meshes[2].scale.setScalar(1.09); this.meshes[2].position.y = 0.012; for (const m of this.meshes) { m.frustumCulled = false; this.root.add(m); } this.meshes[1].castShadow = true; rig.root.add(this.root); this.root.visible = false;
    this.place = rig.placeOf(cls, undefined, rig.B.arena.radius - 1.6); this.struck = null;
  }
  /** The real feather of this class takes the place of the piece made here. */
  wear(q) { for (const m of this.meshes) { m.removeFromParent(); m.geometry.dispose(); } const m = new THREE.Mesh(q.geo, q.mat); m.castShadow = true; m.frustumCulled = false; this.root.add(m); this.meshes = [m]; this.quill = q; this.from = new THREE.Quaternion(); this.loosen = 0; }
  play(name) { if (name === 'hit' || name === 'stagger') { this.flash = Math.max(this.flash, 0.7); this.jolt = 1; } return 0.3; }
  stop() {} lookAt() {} calm() {}
  get free() { return this.state === 'drift' && !(this.fight?.stagT > 0) && !this.status.freeze; }
  get ready() { return this.state === 'act' && (!this.loose || (this.alive && !(this.fight?.stagT > 0))); }
  go(s, t = 0) { this.state = s; this.t = t; }
  /** Leaves the ring to fight. y = where to, seen from the boss. */
  out(y, life) { const c = this.B.c; this.start(); this.loose = true; this.lit = false; this.alive = true; this.hp = this.maxHp = Math.round(life); this.ang = y; this.side = this.i % 2 ? 1 : -1; this.last = this.i * 0.01; this.spot.set(c.pos.x + Math.sin(y) * (this.B.act.radius + 7), 0, c.pos.z + Math.cos(y) * (this.B.act.radius + 7)); this.go('fly'); this.then = null; this.onFaint = () => { this.loose = false; this.B.freed(this); }; }
  /** Flies to its place in the circle round the creature, stands on its root there and waits until somebody chooses it. */
  plant(spot, life) { this.start(); this.loose = true; this.lit = false; this.alive = true; this.hp = this.maxHp = Math.round(life); this.home = spot; this.spot.copy(spot); this.side = this.i % 2 ? 1 : -1; this.last = 0; this.then = null; this.go('plant'); this.struck = (from) => { if (from?.team === 'player' && this.state === 'stand') this.B.chosen(this, from); }; this.onFaint = (by) => { this.loose = false; this.B.freed(this, by); }; }
  /** The fight asks before the blow that would end it. true: not from this ring. */
  lasts(from) { return this.loose && from?.team === 'player' && this.B.spare(this); }
  /** Chosen: its trial begins. */
  rouse() { const c = this.B.c; this.struck = null; this.ang = Math.atan2(this.pos.x - c.pos.x, this.pos.z - c.pos.z); this.flash = 1; this.go('drift'); }
  /** Leaves for one deed and comes back by itself; nobody can hit it then. */
  sortie(y, act) { const c = this.B.c; this.start(); this.loose = false; this.spot.set(c.pos.x + Math.sin(y) * (this.B.tip * 0.7 + 4), 0, c.pos.z + Math.cos(y) * (this.B.tip * 0.7 + 4)); this.then = act; this.go('fly'); }
  start() { this.rig.seat(this, this.mid); this.px = this.pos.x = this.mid.x; this.pz = this.pos.z = this.mid.z; this.root.visible = true; this.size = 0.55; if (this.quill && this.rig.bones) { this.size = this.rig.quillLong(this); this.loosen = 1; } this.up = 0; }
  perform() { this.last = this.B.C.time; this.go('wind'); this.B.C.sound('windup', this, 0.7); const S = this.B.constructor.SIGN[this.cls]; this.B.C.number(this, S[0], 'word'); this.B.tell('s_' + this.cls, S[1], this.cls); this.B.g.fx?.windup?.(this, { cls: this.cls, kind: 'burst', time: 0.75, power: 26 }); }
  to(p, h) { this.spot.copy(p); this.lift = h; this.moving = true; }
  zip(p) { this.spot.copy(p); this.moving = true; this.fast = 0.22; this.B.g.fx?.trail?.(this.root, { cls: this.cls, width: 0.5, time: 0.35 }); }
  goHome() { this.loose = false; this.lit = true; this.alive = true; this.go('lit'); }
  back() { if (!this.root.visible && this.state === 'home') return; this.loose = this.lit = false; this.go('back'); this.B.g.bus.emit('boss:part', { cls: this.cls, state: 'back' }); }
  lantern(p, t) { this.spot.copy(p); this.go('lamp'); this.lampT = t; }

  update(dt) {
    const B = this.B, R = this.rig, m = B.aim, st = this.state, stun = this.loose && this.fight?.stagT > 0; this.t += dt; if (this.loose) { const x = this.pos.x - this.px, z = this.pos.z - this.pz; if (Math.abs(x) + Math.abs(z) < 3) { this.mid.x += x; this.mid.z += z; } } // pushes of the fight
    let x = this.mid.x, z = this.mid.z, y, k = 3, lift = 1.25, tilt = 0, glow = 1, size = 3.1, face = Math.atan2(m.pos.x - x, m.pos.z - z);
    if (st === 'home') { R.seat(this, this.mid); this.root.visible = !R.bones; this.size = R.seatSize; this.place3(R.seatYaw, R.seatRoll(this), dt, this.on ? 2.3 : 0.75 + 0.3 * R.awake); return; }
    if (st === 'fly') { x = this.spot.x; z = this.spot.z; k = 3.2; lift = 1.6; if (hyp(x - this.mid.x, z - this.mid.z) < 1.2 || this.t > 1.6) { if (this.then) { this.then0 = this.then; this.then = null; this.go('act'); this.dur = this.then0() || 2; } else this.go('drift'); } }
    else if (st === 'plant' || st === 'stand') { x = this.spot.x; z = this.spot.z; k = 2.4; lift = this.quill ? 0.1 : 0.4; glow = st === 'stand' ? (B.active ? 0.35 : 0.95 + (R.still ? 0 : Math.sin(this.t * 2 + this.seed) * 0.2)) : 1.2; face = Math.atan2(x - B.c.pos.x, z - B.c.pos.z); if (st === 'plant' && (hyp(x - this.mid.x, z - this.mid.z) < 0.4 || this.t > 2)) { this.go('stand'); B.g.fx?.shockwave?.(this.pos, { cls: this.cls, radius: 1.8, wall: false }); B.C.sound('ring_select', this, 0.5); } }
    else if (st === 'drift') { this.ang += this.side * dt * 0.32; const r = 7.6 + Math.sin(this.t * 0.7 + this.seed) * 1.6; x = m.pos.x + Math.sin(this.ang) * r; z = m.pos.z + Math.cos(this.ang) * r; k = 1.1; glow = 0.75; }
    else if (st === 'wind') { lift = 1.9; tilt = -0.5 * smooth(0, 0.6, this.t); glow = 1 + 1.6 * smooth(0, 0.75, this.t); if (this.t > 0.8 && !stun) { this.go('act'); this.moving = false; this.lift = 1.7; this.dur = B.on ? B['s_' + this.cls](this) : 1; } }
    else if (st === 'act') { lift = this.lift; glow = 1.7; if (this.moving) { x = this.spot.x; z = this.spot.z; k = this.fast > 0 ? 16 : 4; } if (this.fast > 0) this.fast -= dt; if (this.drop > 0) { this.drop -= dt * 2.9; lift *= 1 - Math.sin(clamp(this.drop) * Math.PI); } if (this.t > this.dur) { this.moving = false; this.lift = 1.7; if (this.loose) this.go('rest'); else this.back(); } }
    else if (st === 'rest') { lift = this.quill ? 0.3 : 0.05; tilt = this.quill ? 1.05 : 0.55; glow = 0.5; if (this.t > 2.8) this.go('drift'); }
    else if (st === 'lit') { x = this.place.x; z = this.place.z; k = 1.7; lift = 2.6 + (R.still ? 0 : Math.sin(this.t * 1.1 + this.seed) * 0.25); glow = 1.5; size = 4.2; face = Math.atan2(B.arena.pos.x - x, B.arena.pos.z - z); }
    else if (st === 'lamp') { x = this.spot.x; z = this.spot.z; k = 3.4; lift = 3.1; glow = 2.4; if (this.t > this.lampT) this.go('lit'); }
    else if (st === 'back') { R.seat(this, V); x = V.x; z = V.z; k = 3.6; if (this.t > 1.5 || this.mid.distanceTo(V) < 1) { this.go('home'); this.root.visible = !R.bones; R.pop(this); return; } }
    if (stun) { lift = 0; tilt = 1.1 + Math.sin(this.t * 14) * 0.06; glow = 0.35; x = this.mid.x; z = this.mid.z; if (st === 'wind' || st === 'act') this.go('rest'); }
    const L = B.arena, d = hyp(x - L.pos.x, z - L.pos.z); if (d > L.radius - 1.5 && this.loose) { x = L.pos.x + (x - L.pos.x) * (L.radius - 1.5) / d; z = L.pos.z + (z - L.pos.z) * (L.radius - 1.5) / d; } if (this.status.freeze || this.status.root) { x = this.mid.x; z = this.mid.z; }
    const roll = Math.PI / 2 + tilt * (this.quill ? 1.15 : 0.6) + (this.jolt || 0) * 0.35 + (st === 'drift' && !R.still ? Math.sin(this.t * 0.9 + this.seed) * 0.3 : 0), up = (this.up = this.quill && st !== 'back' ? damp(this.up || 0, Math.max(0, this.size * 0.5 * Math.abs(Math.sin(roll)) - this.height * 0.5), 5, dt) : 0); /* a long feather stands on its root, not in the ground */ if (this.quill) { if (st === 'back') size = R.quillLong(this); else size *= 1.45; }
    const e = 1 - Math.exp(-k * dt), top = (this.fast > 0 ? 90 : 17) * dt; let dx = (x - this.mid.x) * e, dz = (z - this.mid.z) * e; const l = hyp(dx, dz); if (l > top) { dx *= top / l; dz *= top / l; } this.mid.x += dx; this.mid.z += dz; this.vel.set(dx / Math.max(dt, 1e-3), 0, dz / Math.max(dt, 1e-3)); const g = st === 'back' ? V.y - this.height * 0.5 : R.floor(this.mid) + lift + (R.still || st === 'rest' ? 0 : Math.sin(this.t * 2.1 + this.seed) * 0.12); this.mid.y = damp(this.mid.y, g + this.height * 0.5 + up, st === 'act' ? 9 : 4.5, dt); this.pos.set(this.mid.x, Math.max(R.floor(this.mid), this.mid.y - this.height * 0.5 - 0.6 - up), this.mid.z); this.px = this.pos.x; this.pz = this.pos.z;
    this.size = damp(this.size, size, 3, dt); this.jolt = damp(this.jolt || 0, 0, 7, dt); this.yaw += angDiff(this.yaw, face) * (1 - Math.exp(-7 * dt)); this.place3(this.yaw, roll, dt, glow, tilt); if (this.quill && R.bones) this.settle(dt, st === 'back');
  }
  place3(yaw, roll, dt, glow, tilt = 0) { this.flash = Math.max(0, this.flash - dt * 2.4); this.glow = damp(this.glow, glow, 7, dt); const r = this.root; r.position.copy(this.mid); r.rotation.set(tilt * 0.35, yaw, roll, 'YXZ'); r.scale.setScalar(Math.max(0.01, this.size)); if (this.quill) { const m = this.quill.mat; m.emissiveIntensity = 0.35 + this.glow * 0.75 + this.flash * 2.4; m.color.copy(WHITE).lerp(this.hot, Math.min(0.5, this.flash * 0.6)); const c = this.B.g.camera?.position; this.meshes[0].visible = !c || hyp(c.x - this.mid.x, c.y - this.mid.y, c.z - this.mid.z) > this.size * 0.5 + 1; /* never right before the lens */ return; } this.face.color.setScalar(this.glow * 0.8 + this.flash * 2.2); this.edge.color.copy(this.hot).multiplyScalar(0.12 + this.glow * 0.75 + this.flash * 1.5); }
  /** It leaves the wing and comes back to it without a jump: for a moment it still lies the way it lay there. */
  settle(dt, home) { this.loosen = home ? clamp(this.loosen + dt * 1.6) : Math.max(0, this.loosen - dt * 1.3); if (this.loosen <= 0) return; this.rig.bones[this.i].getWorldQuaternion(this.from).multiply(this.quill.turn); const k = this.loosen; this.root.quaternion.slerp(this.from, k * k * (3 - 2 * k)); }
  dispose() { for (const m of this.meshes) m.geometry.dispose(); this.face.dispose(); this.edge.dispose(); this.quill?.mat.dispose(); }
}

export class Rig extends Stage {
  constructor(B) {
    super(B, 'twelvane stage'); this.pearl = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.05, side: THREE.DoubleSide, emissive: 0x2a3050, emissiveIntensity: 0.35 }); this.awake = 0; this.awakeTo = 0; this.turnA = 0; this.turnTo = 0; this.spin = 0; this.soon = 0; this.now = [0, 6]; this.seatYaw = 0; this.seatSize = 1; this.fastT = 0;
    this.forms = new Forms((i) => this.unfolded(i)); this.anim = B.c.view?.anim || null; this.bones = this.find(); this.parts = ORDER.map((c, i) => new Piece(this, c, i)); this.wheel = this.makeWheel(); this.posts = this.makePosts(this.parts);
  }
  of(cls) { return this.parts[ORDER.indexOf(cls)]; }
  /** The twelve bones of the real model, or null while a simple shape stands in for it. */
  find() { const v = this.B.c.view, L = []; this.forms.bind(v); for (let i = 0; i < 12; i++) { const b = v?.bone?.('part' + i); if (!b) return null; L.push(b); } this.hoops = ['ring0', 'ring1', 'ring2'].map((n) => v.bone(n)).map((b) => b && { b, rest: b.quaternion.clone() }); this.heart = v.bone('ring') || v.bone('chest') || null; if (!this.cut) this.job = feathers(v.info); return L; }
  /** Cuts the twelve feathers out of the model, a small slice in every frame, while the fight begins. */
  cutOut() {
    let q = null; try { q = this.job.next(); } catch (e) { console.error('feathers of Twelvane: ' + (e?.stack || e)); q = { done: true, value: null }; } if (!q.done) return; this.job = null; if (!q.value || this.cut) return; this.cut = true; for (const p of this.parts) if (p.state === 'home') p.wear(q.value[p.i]); else { q.value[p.i].geo.dispose(); q.value[p.i].mat.dispose(); }
    this.bones[0].getWorldScale(V); this.unit = V.x || 1; try { this.g.renderer?.compile?.(this.parts[0].root, this.g.camera, this.g.scene); } catch (e) { /* it will be made when it is first seen */ }
  }
  quillLong(p) { return p.quill.long * (this.unit || 1); }
  /** Where a part sits when it is at home, in the world. */
  seat(p, out) {
    if (this.bones) { const b = this.bones[p.i]; b.getWorldPosition(out); if (p.quill) { W.copy(p.quill.mid).multiplyScalar(this.unit).applyQuaternion(b.getWorldQuaternion(Q)); out.add(W); } return out; } const c = this.B.c, h = c.height || 6, r = Math.max(1.2, h * 0.2), a = this.angleOf(p); this.B.C.chest(c, out); out.x += Math.sin(c.yaw) * this.B.act.radius * 0.72 + Math.cos(c.yaw) * Math.cos(a) * r; out.z += Math.cos(c.yaw) * this.B.act.radius * 0.72 - Math.sin(c.yaw) * Math.cos(a) * r; out.y += Math.sin(a) * r * (1 + 0.12 * this.awake) + 0.1; this.seatSize = r * 0.58 * (1 + 0.1 * this.awake); this.seatYaw = c.yaw; return out;
  }
  angleOf(p) { return Math.PI / 2 - (p.i / 12) * TAU + this.turnA; }
  seatRoll(p) { return this.angleOf(p) - Math.PI / 2; }

  // ---- the wheel under it: twelve colours turn below two fixed marks ----
  makeWheel() {
    const n = 7, P = [], K = [], S = []; for (let i = 0; i < 12; i++) { const a0 = (i - 0.44) / 12 * TAU, a1 = (i + 0.44) / 12 * TAU, col = new THREE.Color(MAIN[ORDER[i]]), hot = new THREE.Color(HOT[ORDER[i]]); for (let j = 0; j < n; j++) { const u = lerp(a0, a1, j / n), v = lerp(a0, a1, (j + 1) / n), q = (a, r) => [Math.sin(a) * r, 0, Math.cos(a) * r], A = q(u, 1), B = q(v, 1), C = q(u, 1.17), D = q(v, 1.17); for (const [k, h] of [[A, 0], [C, 1], [B, 0], [B, 0], [C, 1], [D, 1]]) { P.push(...k); const c = h ? hot : col; K.push(c.r, c.g, c.b); S.push(i); } } }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); geo.setAttribute('seg', new THREE.Float32BufferAttribute(S, 1)); const u = { lit: { value: [0, 0] }, amt: { value: 0 }, soon: { value: 0 }, t: { value: 0 } }; u.lit.value = new THREE.Vector4(0, 6, 1, 7);
    const m = mat({ vertexShader: 'attribute float seg; varying vec3 c; varying float s; void main(){ c = color; s = seg; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'varying vec3 c; varying float s; uniform vec4 lit; uniform float amt, soon, t; float is(float a){ return step(abs(s - a), .1); } void main(){ float on = max(is(lit.x), is(lit.y)), nx = max(is(lit.z), is(lit.w)) * soon * (.5 + .5 * sin(t * 14.)); gl_FragColor = vec4(c * (.26 + on * 1.7 + nx * .9), (.5 + on * .5) * amt); }' }, u, { vertexColors: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), ring = new THREE.Mesh(geo, m); ring.renderOrder = 2; ring.frustumCulled = false;
    const tri = new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 1.2, -0.075, 0, 1.34, 0.075, 0, 1.34, 0, 0, -1.2, 0.075, 0, -1.34, -0.075, 0, -1.34], 3)), mk = new THREE.MeshBasicMaterial({ color: 0xfff6e2, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), marks = new THREE.Mesh(tri, mk); marks.renderOrder = 2; marks.frustumCulled = false; const G = new THREE.Group(); G.add(ring, marks); this.root.add(G); return { G, ring, marks, u };
  }
  light(a, b) { const i = ORDER.indexOf(a), j = ORDER.indexOf(b); if (i !== this.now[0]) this.turnTo += TAU / 12; this.now = [i, j]; if (!this.parts) return; for (const p of this.parts) p.on = p.i === i || p.i === j; if (this.wheel) this.wheel.u.lit.value.set(i, j, (i + 1) % 12, (j + 1) % 12); }
  /** One feather of the closed circle opens: light at its tip, the sound of its class. */
  unfolded(i) { const p = this.parts?.[i]; if (!p) return; const tip = this.B.c.view?.bone?.('tip' + i); if (tip) tip.getWorldPosition(W); else W.copy(p.mid); p.flash = 1; this.g.fx?.burst?.(W, { cls: p.cls, size: p.cls === 'water' || p.cls === 'ice' ? 1.4 : 2.2, power: 0.9, ground: false }); this.g.fx?.light?.(W.clone(), p.cls, 1, 0.7); this.B.C.sound('ring_select', p, 0.7); this.B.C.sound('impact_' + p.cls, p, 0.45); }
  wake(k) { this.awakeTo = k; }
  gather(t) { this.fastT = t; }
  pop(p) { p.flash = 1; this.g.fx?.burst?.(p.mid, { cls: p.cls, size: 1.2, power: 0.7, ground: false }); this.B.C.sound('ring_select', p, 0.6); }
  /** The empty middle of its chest, open after a crack: the place to strike. */
  core(out) { if (this.heart && this.bones) return this.heart.getWorldPosition(out); const c = this.B.c; this.B.C.chest(c, out); out.x += Math.sin(c.yaw) * this.B.act.radius * 0.8; out.z += Math.cos(c.yaw) * this.B.act.radius * 0.8; return out; }

  update(dt) {
    this.step(dt); if (this.job && this.bones) this.cutOut(); const B = this.B, c = B.c, q = B.quiet > 0; const an = c.view?.anim || null; if (an !== this.anim) { this.anim = an; this.bones = this.find(); for (const p of this.parts) p.shrunk = false; } /* every step of detail is a new model */ this.forms.update(dt);
    this.awake = damp(this.awake, this.awakeTo, 1.6, dt); if (this.soon > 0) this.soon -= dt; if (this.fastT > 0) this.fastT -= dt; this.spin = damp(this.spin, q || this.still ? 0 : this.fastT > 0 ? -1.4 : 0, 6, dt); this.turnTo += this.spin * dt; this.turnA += (this.turnTo - this.turnA) * (1 - Math.exp(-(this.still ? 30 : 7) * dt));
    for (const p of this.parts) { p.update(dt); if (this.bones) { const away = p.state !== 'home', b = this.bones[p.i]; if (away || p.shrunk) { b.scale.setScalar(away ? 0.001 : 1); p.shrunk = away; } } }
    if (!q) this.hoopT = (this.hoopT || 0) + dt * (this.still ? 0.3 : 1); if (this.bones) for (let i = 0; i < 3; i++) { const o = this.hoops[i]; if (o) o.b.quaternion.setFromAxisAngle(HOOP, (this.hoopT || 0) * HOOPS[i]).multiply(o.rest); } // the three star rings in its open chest turn slowly against each other, and stop with the parts
    this.beat(B.openT > 0 && B.on, (p) => this.core(p));
    const w = this.wheel, R = Math.max(B.act.radius + 2.7, B.tip * 0.75) * (0.6 + 0.4 * this.grown), away = B.info.phase === 0; w.G.position.set(c.pos.x, this.floor(c.pos) + 0.06, c.pos.z); w.G.scale.setScalar(R); w.ring.rotation.y = -this.turnA; w.u.amt.value = this.grown * (away ? 0.25 : 1); w.u.soon.value = this.soon > 0 ? 1 : 0; w.u.t.value = this.t; w.marks.material.opacity = this.grown * (away ? 0 : 0.9); w.G.visible = this.grown > 0.02;
    this.posting(this.parts, dt);
  }
  dispose() {
    if (this.gone) return; this.gone = true; this.forms.dispose(); for (const p of this.parts) { if (this.bones && p.shrunk) this.bones[p.i].scale.setScalar(1); p.dispose(); } this.pearl.dispose(); this.wheel.ring.geometry.dispose(); this.wheel.ring.material.dispose(); this.wheel.marks.geometry.dispose(); this.wheel.marks.material.dispose(); this.clearStage(); this.B.c.partsStill = false;
  }
}
const WHITE = new THREE.Color(0xffffff);
