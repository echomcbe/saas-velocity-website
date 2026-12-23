// The one animated human used by the player and all townsfolk. Give it a motion (speed, state) and actions; it finds the pose, plants the feet and looks around by itself.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { clone } from 'three/addons/utils/SkeletonUtils.js';
import { Pose, Body, Carry, Hanging, JOINTS, HIPS, SPINE, CHEST, NECK, HEAD, JAW, ARM, LEG, SIDE, REF, D, qEuler, qMul, qMulInv, qSlerp, qRot } from './rig.js';
import { track, CLIPS, ALIAS, keyPose, REST, READY_KEY } from './clips.js';
import { WORK_GRIP } from './clips_work.js';
import { FOLK_GRIP } from './clips_folk.js';
import { figure } from './figure.js';
import { clamp, lerp, smooth, damp, dampAng, angDiff, noise, TAU } from '../util.js';

// ---------- walking and running, described by speed ----------
const G = { v: [0.5, 1.5, 3.4, 5.6, 9], duty: [0.68, 0.61, 0.42, 0.29, 0.225], S: [0.5, 0.8, 0.84, 0.92, 1.02], front: [0.5, 0.47, 0.4, 0.37, 0.34], hip: [-0.008, -0.016, -0.05, -0.068, -0.09], bob: [0.008, 0.02, 0.034, 0.045, 0.042], lean: [1, 3, 9, 15, 26], out: [0.1, 0.085, 0.066, 0.052, 0.042], toe: [9, 7, 5, 3, 2], pelv: [3, 6, 7, 9, 11], twist: [3, 7, 12, 17, 22], list: [1.5, 3.5, 3.5, 4, 4], sway: [0.022, 0.02, 0.011, 0.007, 0.004], armMid: [3, 3, -4, -7, -2], armAmp: [9, 22, 32, 44, 62], elb: [16, 24, 70, 92, 98], elbAmp: [3, 9, 14, 17, 24], armOut: [9, 8, 11, 13, 13] };
const mixT = (T, i, f) => T[i] + (T[i + 1] - T[i]) * f, GP = {}; function gaitAt(v) { let i = 0; const V = G.v; while (i < V.length - 2 && v > V[i + 1]) i++; const f = clamp((v - V[i]) / (V[i + 1] - V[i]), 0, 1.15); for (const k in G) if (k !== 'v') GP[k] = mixT(G[k], i, f); return GP; }
// foot path while in the air: [progress, forward, height, toes down]; blended between walking, running and sprinting
const SW = [[[0.2, -0.36, 0.1, 52], [0.5, 0.02, 0.095, 14], [0.78, 0.33, 0.06, -14]], [[0.24, -0.5, 0.36, 82], [0.5, -0.06, 0.4, 52], [0.76, 0.42, 0.24, 2]], [[0.23, -0.58, 0.5, 98], [0.48, -0.06, 0.52, 62], [0.76, 0.54, 0.34, 6]]];
const KP = [0, 1, 2, 3, 4].map(() => [0, 0, 0, 0]), hermite = (a, b, ma, mb, u, h) => { const u2 = u * u, u3 = u2 * u; return a * (2 * u3 - 3 * u2 + 1) + ma * h * (u3 - 2 * u2 + u) + b * (3 * u2 - 2 * u3) + mb * h * (u3 - u2); };
function swing(run, u, back, front, slope, lift, out) { // out = [forward, height, pitch]
  const w = clamp(run) * (run <= 1 ? 1 : 0) + (run > 1 ? 1 : 0), s = clamp(run - 1), K = KP; K[0][0] = 0; K[0][1] = -back; K[0][2] = 0; K[0][3] = lerp(38, 46, w); K[4][0] = 1; K[4][1] = front; K[4][2] = 0; K[4][3] = lerp(-17, -4, w);
  for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) { const a = SW[0][i][j], b = SW[1][i][j], c = SW[2][i][j]; K[i + 1][j] = lerp(lerp(a, b, w), c, s); if (j === 2) K[i + 1][j] *= lift; }
  let i = 0; while (i < 3 && u > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], h = b[0] - a[0], x = (u - a[0]) / h; for (let j = 1; j < 4; j++) { const sl = (k) => k === 0 ? (j === 1 ? slope : j === 2 ? 0.55 * lift : 160) : k === 4 ? (j === 1 ? slope : j === 2 ? -0.12 : 20) : (K[k + 1][j] - K[k - 1][j]) / (K[k + 1][0] - K[k - 1][0]); out[j - 1] = hermite(a[j], b[j], sl(i), sl(i + 1), x, h); } if (out[1] < 0) out[1] = 0; return out;
}
const SO = [0, 0, 0];

const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder), MODELS = new Map();
export function loadPerson(name) { // assets/people/<name>.glb, or null
  if (!MODELS.has(name)) MODELS.set(name, fetch(`assets/people/${name}.glb`).then((r) => (r.ok ? r.arrayBuffer() : null)).then((b) => (b ? loader.parseAsync(b, 'assets/people/') : null)).then((g) => { if (!g) return null; g.scene.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; o.frustumCulled = false; if (o.material) o.material.envMapIntensity ??= 0.6; } }); return g.scene; }).catch((e) => { console.warn('person model ' + name, String(e).slice(0, 120)); return null; }));
  return MODELS.get(name);
}

const v3 = () => new THREE.Vector3(), _a = v3(), _b = v3(), _c = v3(), _n = v3(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _m = new THREE.Matrix4(), HOLD = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3(1, 0, 0), new THREE.Vector3(0, 0, 1), new THREE.Vector3(0, -1, 0))), LOGQ = new THREE.Quaternion().setFromEuler(new THREE.Euler(1.45, 0, 0.06)), BACK = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, 0.6)), f3 = new Float32Array(3), g3 = new Float32Array(3), q4 = new Float32Array(4);
const relaxed = keyPose(REST), ready = keyPose(READY_KEY);

const T8 = new Float32Array(8);
export class Humanoid {
  constructor(g, o = {}) {
    this.g = g; this.look = o.look || {}; this.root = new THREE.Group(); this.root.name = 'human'; this.tilt = new THREE.Group(); this.inner = new THREE.Group(); this.root.add(this.tilt); this.tilt.add(this.inner); this.scale = (this.look.height || 1.75) / 1.75;
    this.m = { state: 'ground', vel: v3(), yaw: 0, grounded: true, ready: 0, crouch: 0, pitch: 0, roll: 0, climbUp: 0, climbSide: 0, dive: 0, auto: true, hurt: 0, seat: 0, aim: 0, aimPitch: 0, weary: 0, strain: 0 }; // what the owner tells the body
    this.phase = Math.random(); this.t = Math.random() * 50; this.pose = new Pose(); this.act = new Pose(); this.tmp = new Pose(); this.carry = new Carry(); this.run = 0; this.speed = 0; this.dirX = 0; this.dirZ = 1; this.strafe = 0; this.acts = []; this.spin = new Float32Array(3); this.tiltP = 0; this.tiltR = 0; this.lean = { p: 0, r: 0, vp: 0, vr: 0 }; this.land = { y: 0, v: 0 }; this.flinch = { p: 0, r: 0, vp: 0, vr: 0 };
    this.gaze = { on: 0, yaw: 0, pitch: 0, point: v3(), want: false }; this.blink = 2; this.lid = 0; this.talkT = 0; this.talking = false; this.foot = [0, 1].map(() => ({ x: 0, z: 0, yaw: 0, t: 1, fx: 0, fz: 0, fyaw: 0, dy: 0, lift: 0, pitch: 0, roll: 0 })); this.planted = false; this.hipDy = 0; this.mode = ''; this.prev = v3(); this.prevYaw = 0; this.lastVel = v3(); this.wind = v3(); this.shift = 0; this.lod = 0; this.skip = 0; this.air = { lead: 0, t: 0, vy: 0 }; this.swimP = 0; this.climbP = 0; this.onStep = null; this.side = [0, 0];
    this.wide = this.look.lid ?? 0.12; this.wear(figure(this.look)); if (this.look.model) this.ready = loadPerson(this.look.model).then((s) => { if (s && !this.dead) { const c = clone(s); const bones = {}; c.traverse((b) => { if (b.name && !bones[b.name]) bones[b.name] = b; }); if (JOINTS.filter((n) => n !== 'jaw').every((n) => bones[n])) { this.wear({ root: c, bones, height: 1.75, model: true }); this.model = true; } else console.warn('person model without the shared bones: ' + this.look.model); } return this; }); else this.ready = Promise.resolve(this);
  }
  wear(f) { // put on a body (code-built or loaded)
    if (this.fig) { this.inner.remove(this.fig.root); if (!this.fig.model) this.fig.mesh?.skeleton?.dispose(); } this.fig = f; f.root.position.set(0, 0, 0); f.root.rotation.set(0, 0, 0); this.inner.scale.setScalar(1); const keep = [this.root.position.clone(), this.root.quaternion.clone(), this.root.parent]; this.root.parent?.remove(this.root); this.root.position.set(0, 0, 0); this.root.quaternion.identity(); this.inner.add(f.root); this.body = new Body(f.bones, f.root); this.inner.scale.setScalar(this.scale); this.pivot(0.95); this.root.updateMatrixWorld(true); this.hang = new Hanging(f.root); this.root.position.copy(keep[0]); this.root.quaternion.copy(keep[1]); keep[2]?.add(this.root); this.carry.first = true;
  }
  pivot(y) { this.pv = y * this.scale; this.tilt.position.y = this.pv; this.inner.position.y = -this.pv; }
  get height() { return 1.75 * this.scale; }
  bone(n) { const a = { hand: 'fcL', handR: 'fcL', handL: 'fcR', gauntlet: 'fbL', footR: 'bcL', footL: 'bcR', root: 'hips' }[n] || n; return this.fig.bones[a] || this.fig.bones.chest; }
  bonePos(n, out) { const b = this.bone(n); b.getWorldPosition(out); if (/^hand|^fc/.test(n)) { _c.set(0, -0.08, 0); const s = n === 'handL' || n === 'fcR' ? 1 : 0; qRot(this.body.W, (ARM[s] + 2) * 4, [0, -0.09, 0.01], f3); out.add(_c.set(f3[0], f3[1], f3[2]).applyQuaternion(this.inner.getWorldQuaternion(_q)).multiplyScalar(this.scale)); } return out; }
  lookAt(p, w = 1) { this.gaze.want = p ? w : 0; if (p) this.gaze.point.copy(p); }
  has(name) { return !!CLIPS[ALIAS[name] || name]; }

  // ---------- acted clips. Returns how long it takes. opts: speed, fade, loop, hold, time, onHit, onEnd, weight
  play(name, o = {}) {
    const n = CLIPS[name] ? name : ALIAS[name]; if (name === 'idle' || name === 'walk' || name === 'run' || name === 'stop') { this.stop(); return 0; } const c = n && CLIPS[n]; if (!c) return 0.5;
    const warp = o.wind && c.hit ? [c.hit, c.hit / Math.max(0.03, o.wind), (c.dur - c.hit) / Math.max(0.08, (o.time || c.dur) - o.wind)] : null, freeze = o.charge ? (c.hit || c.dur * 0.4) * 0.72 : 0, sp = o.time ? c.dur / o.time : o.speed || 1, tr = track(n), cur = this.acts[this.acts.length - 1]; if (cur && cur.name === n && (c.hold || c.loop) && !cur.out) return c.dur;
    const full = !c.upper && !c.headOnly; if (full || c.upper) for (const a of this.acts) { if (!a.c.headOnly || full) { if (!full && a.c.upper && !a.out) a.under = true; a.out = true; } } if (full) this.carry.start(o.fade ?? (c.full ? 0.055 : 0.05));
    this.acts.push({ name: n, c, tr, t: 0, sp, w: full ? 1 : 0, full, hold: o.hold ?? c.hold, loop: c.hold ? false : o.loop ?? c.loop, out: false, fade: o.fade ?? c.fade ?? (c.upper ? 0.16 : 0.1), warp, freeze, hit: c.hit, onHit: o.onHit, onEnd: o.onEnd, legs: full ? 1 : 0 }); if (full) this.acts = this.acts.filter((a) => a.t === 0 || a.c.headOnly); return o.wind ? o.time || c.dur : c.dur / sp;
  }
  stop(name) { const n = name && (ALIAS[name] || name); for (const a of this.acts) if (!n || a.name === n) { if (a.full && !a.out) this.carry.start(0.09); a.out = true; } if (!n || this.acts.some((a) => a.full && a.out)) this.acts = this.acts.filter((a) => !(a.full && a.out)); }
  get action() { const a = this.acts.find((q) => !q.out && !q.c.headOnly); return a ? a.name : null; }
  /** A hand goes to a real place in the world, like the head of a friend. at: Vector3 or f(out), side 0 = right hand, 1 = left. */
  touch(at, time = 2, side = 0) { this.touchAt = at; this.touchT = time; this.touchS = side; this.touchW ??= 0; }
  touching(P, dt) {
    this.touchT -= dt; const on = this.touchT > 0, B = this.body, s = this.touchS, a = ARM[s] * 4, sd = SIDE[s]; this.touchW = damp(this.touchW, on ? 1 : 0, on ? 6 : 9, dt); if (!on && this.touchW < 0.01) { this.touchAt = null; this.touchW = 0; return; }
    if (typeof this.touchAt === 'function') this.touchAt(_c); else _c.copy(this.touchAt); this.inner.worldToLocal(_c); const i = ARM[s] * 3, X = B.X, dx = _c.x - X[i], dy = _c.y - X[i + 1], dz = _c.z - X[i + 2], d = Math.hypot(dx, dy, dz) || 1, k = Math.max(0.2, d - 0.1) / d; if (dz < 0) return;
    T8.set(P.q.subarray(a, a + 8)); B.reach(P, ARM[s], X[i] + dx * k, X[i + 1] + dy * k, X[i + 2] + dz * k, sd * 0.8, -0.35, -0.1, -1, B.A1, B.A2); qSlerp(P.q, a, T8, 0, P.q, a, this.touchW); qSlerp(P.q, a + 4, T8, 4, P.q, a + 4, this.touchW); B.forward(P);
  }
  bump(p, r = 0) { this.flinch.vp += p; this.flinch.vr += r; }                     // small knock without a whole clip
  landed(speed) { this.land.v -= clamp(speed, 0, 16) * 0.16; if (this.acts.length === 0) this.carry.start(0.05); }

  // ---------- every frame
  update(dt) {
    if (dt <= 0) return; const m = this.m, R = this.root;
    if (m.auto) { m.vel.set((R.position.x - this.prev.x) / dt, 0, (R.position.z - this.prev.z) / dt); if (m.vel.lengthSq() > 200) m.vel.set(0, 0, 0); m.yaw = R.rotation.y; }
    this.prev.copy(R.position); this.t += dt; const yr = clamp(angDiff(this.prevYaw, m.yaw) / dt, -9, 9); this.prevYaw = m.yaw; this.yawRate = damp(this.yawRate || 0, yr, 14, dt);
    const s = Math.sin(m.yaw), c = Math.cos(m.yaw), lx = m.vel.x * c - m.vel.z * s, lz = m.vel.x * s + m.vel.z * c, sp = Math.hypot(lx, lz); this.speed = damp(this.speed, sp, sp > this.speed ? 16 : 13, dt); if (sp > 0.25) { const k = 1 - Math.exp(-14 * dt); this.dirX += (lx / sp - this.dirX) * k; this.dirZ += (lz / sp - this.dirZ) * k; const l = Math.hypot(this.dirX, this.dirZ) || 1; if (l < 0.2) { this.dirX = lx / sp; this.dirZ = lz / sp; } else { this.dirX /= l; this.dirZ /= l; } }
    // leaning into speed changes and turns, as a soft spring
    const ax = clamp((lx - (this.lvx || 0)) / dt, -40, 40), az = clamp((lz - (this.lvz || 0)) / dt, -40, 40); this.lvx = lx; this.lvz = lz; const L = this.lean, tp = clamp(az * 0.0085, -0.24, 0.2), tr = clamp(-ax * 0.005 - this.yawRate * Math.min(sp, 9) * 0.0085, -0.3, 0.3); for (let left = Math.min(dt, 0.25); left > 1e-5;) { const q = Math.min(left, 0.017); left -= q; spring(L, 'p', tp, 11, q); spring(L, 'r', tr, 10, q); spring(this.flinch, 'p', 0, 16, q); spring(this.flinch, 'r', 0, 16, q); const l = this.land, w = 15; l.v += (-w * w * l.y - 1.35 * w * l.v) * q; l.y += l.v * q; l.y = Math.max(-0.42, l.y); } // short steps, so a slow frame never shakes the body
    // base pose
    const st = m.state, P = this.pose; let mode = st; if (st === 'ground') mode = this.speed > (this.mode === 'stand' ? 0.35 : 0.22) ? 'move' : 'stand'; if (mode !== this.mode) { this.carry.start(MODEFADE[mode] || 0.085); this.enter(mode, this.mode); this.mode = mode; }
    P.reset(); this.spin.fill(0); let pv = 0.95, tiltP = 0, tiltR = 0; this[FN[mode] || 'stand'](P, dt, m); if (this.tiltWant) { tiltP = this.tiltWant[0]; tiltR = this.tiltWant[1]; } this.tiltWant = null;
    // acted clips on top
    for (let i = 0; i < this.acts.length; i++) {
      const a = this.acts[i]; if (a.warp) a.sp = a.t < a.warp[0] ? a.warp[1] : a.warp[2]; a.t += dt * a.sp; if (a.freeze && !a.out && a.t > a.freeze) a.t = a.freeze + Math.sin(this.t * 41) * 0.004; const before = a.t - dt * a.sp; if (a.onHit && a.hit !== undefined && before < a.hit && a.t >= a.hit) { const f = a.onHit; a.onHit = null; f(this); }
      if (a.loop) a.t %= a.c.dur; const end = !a.loop && a.t >= a.c.dur; if (end && !a.hold && !a.out) { a.out = true; if (a.full) { this.carry.start(0.1); a.w = 0; } a.onEnd?.(this); } if (a.under) { let top = null; for (let k = i + 1; k < this.acts.length; k++) if (this.acts[k].c.upper) top = this.acts[k]; if (!top || top.out || top.w > 0.97) { a.under = false; if (top && !top.out) a.w = 0; } } if (a.under) { /* waits below the new clip until that covers it */ } else if (a.out) a.w -= dt / a.fade; else a.w = Math.min(1, a.w + dt / a.fade); if (a.w <= 0 && a.out) { this.acts.splice(i--, 1); continue; }
      const A = a.tr.at(Math.min(a.t, a.c.dur), this.act, a.full ? f3 : null), w = a.w * a.w * (3 - 2 * a.w); if (a.c.headOnly) { for (const j of [NECK, HEAD]) { qMul(q4, 0, P.q, j * 4, A.q, j * 4); qSlerp(P.q, j * 4, P.q, j * 4, q4, 0, w); } continue; }
      const free = a.c.full ? 1 : a.c.upper ? 0 : 1 - smooth(0.9, 2.4, this.speed); a.legs = damp(a.legs, st === 'ground' || a.c.full ? free : 0, 16, dt); if (a.full) { this.spin.set(f3); pv = a.c.pivot ?? pv; } if (a.c.upper) { this.act.hip.set(P.hip); } if (a.full && st === 'ground' && this.wasLegs !== free > 0.5) this.wasLegs = free > 0.5; P.mix(A, w, 1, a.full ? a.legs : 0); if (a.c.upper && A.q[JAW * 4] > 0.01) qSlerp(P.q, JAW * 4, P.q, JAW * 4, A.q, JAW * 4, w);
    }
    if (m.aim > 0.01) { const a = -m.aimPitch * m.aim; P.pre(SPINE, a * 0.45); P.pre(CHEST, a * 0.45); P.add(HEAD, a * 0.1); }
    if (st === 'ground') { this.breathe(P, dt); if (m.weary > 0.01) { const w = m.weary * (1 - smooth(4, 7, this.speed) * 0.6); P.add(SPINE, 0.1 * w); P.add(CHEST, 0.12 * w); P.add(NECK, 0.12 * w); P.add(HEAD, -0.03 * w, 0, Math.sin(this.t * 0.8) * 0.04 * w); P.hip[1] -= 0.012 * w; for (let q = 0; q < 2; q++) P.add(ARM[q], 0.06 * w); } }
    // solve legs, let gaps die out, add springs and gaze
    P.hip[1] += this.land.y; if (this.land.y < -0.01) { P.pre(HIPS, -this.land.y * 0.9); P.pre(SPINE, -this.land.y * 0.6); P.pre(NECK, this.land.y * 0.9); }
    P.pre(HIPS, L.p * 0.6 + this.flinch.p * 0.4, 0, L.r * 0.7 + this.flinch.r * 0.4); P.pre(CHEST, L.p * 0.3 + this.flinch.p, 0, L.r * 0.25 + this.flinch.r); P.pre(NECK, -L.p * 0.5 - this.flinch.p * 0.3, 0, -L.r * 0.6);
    this.body.forward(P); this.body.solveLegs(P); this.carry.run(P, dt); this.face(P, dt); this.body.forward(P); if (this.touchAt) this.touching(P, dt);
    if (st === 'ground' && !this.lod) this.ground(P, dt, m); else { this.hipDy = damp(this.hipDy, 0, 12, dt); }
    this.body.apply(P);
    // whole-body turns: slopes, rolls, diving
    this.tiltP = damp(this.tiltP, tiltP, 9, dt); this.tiltR = damp(this.tiltR, tiltR, 9, dt); if (pv * this.scale !== this.pv) this.pivot(pv); this.tilt.rotation.set(this.tiltP + this.spin[0], this.spin[1], this.tiltR + this.spin[2], 'YXZ');
    if (Math.abs(this.spin[0]) > 0.35 && m.state === 'ground' && m.grounded) { const X = this.body.X, c = Math.cos(this.spin[0]), q = Math.sin(this.spin[0]); let lo = 9; for (let j = 0; j < JOINTS.length; j++) { const y = X[j * 3 + 1] - this.pv / this.scale, z = X[j * 3 + 2], r = j === HEAD ? 0.06 : j <= CHEST ? 0.1 : j === (LEG[0] + 2) || j === (LEG[1] + 2) ? 0.07 : 0.05; const h = c * y - q * z + this.pv / this.scale - r; if (h < lo) lo = h; } this.tilt.position.y = this.pv - lo * this.scale * smooth(0.35, 0.8, Math.abs(this.spin[0])) * smooth(6.283 - 0.15, 6.283 - 0.7, Math.abs(this.spin[0])); this.rolled = true; } else if (this.rolled) { this.rolled = false; this.tilt.position.y = this.pv; } // a roll keeps touching the ground
    this.eyes(dt); if (!this.lod) { this.root.updateWorldMatrix(true, false); const w = this.g.world?.wind; _a.set(-m.vel.x * 2.6, 0, -m.vel.z * 2.6); if (w) _a.addScaledVector(w, 2); else { _a.x += Math.sin(this.t * 0.7) * 1.6; _a.z += 1.2; } this.hang.run(dt, _a, this.t); }
    if (this.held?.length) this.carryHeld(dt); if (mode !== 'stand') this.planted = false;
  }

  enter(mode, from) { if (mode === 'air') { this.air.t = 0; } if (mode === 'move' && from === 'stand') { this.phase = this.foot[0].t < 1 ? 0.93 : 0.43; } if (mode === 'climb') this.climbP = 0; }

  // ---------- walking, running, strafing, backing up
  move(P, dt, m) {
    const v = Math.max(0.3, this.speed / this.scale), g = gaitAt(v), rel = Math.atan2(this.dirX, this.dirZ), back = Math.abs(rel) > 1.75, side = Math.abs(this.dirX), S = g.S * (1 - side * 0.22) * (back ? 0.8 : 1), duty = g.duty + (back ? 0.06 : 0), f = (v * duty) / S, run = v < 1.5 ? 0 : v < 4.6 ? (v - 1.5) / 3.1 : 1 + clamp((v - 5.4) / 3.4); const r1 = clamp(run);
    const p0 = this.phase; this.phase = (this.phase + f * dt) % 1; const ph = this.phase, cr = clamp(m.crouch), rd = clamp(m.ready); this.rate = f;
    // hips turn part of the way towards a sideways path; the chest turns back
    const hy = clamp(back ? angDiff(Math.PI, rel) : rel, -1.1, 1.1) * 0.62, k = 0; this.hy = damp(this.hy || 0, hy, 10, dt);
    for (let s = 0; s < 2; s++) {
      const p = (ph + s * 0.5) % 1, F = P.foot[s], front = g.front * S, bk = S - front, sd = SIDE[s]; let z, y = 0, pi;
      if (p < duty) { const u = p / duty; z = front - S * u; const strike = lerp(-17, -4, r1) * (back ? -0.6 : 1), off = lerp(38, 46, r1) * (back ? 0.4 : 1); pi = u < 0.16 ? strike * (1 - u / 0.16) : u > 0.5 ? off * smooth(0.5, 1.02, u) : 0; F[5] = 1; if (p0 > p || (p0 + s * 0.5) % 1 > p) this.step(s, v); }
      else { const u = (p - duty) / (1 - duty); swing(run, u, bk, front, -(v / f) * (1 - duty) * 0.8, (1 - side * 0.35) * (back ? 0.55 : 1) * (1 - cr * 0.2), SO); z = SO[0]; y = SO[1]; pi = SO[2] * (back ? 0.5 : 1); F[5] = 0; }
      const w = g.out + side * 0.05 + rd * 0.03, dz = this.dirZ, dx = this.dirX; F[0] = sd * (sd * w + dx * z); F[1] = dz * z; F[2] = y; F[3] = pi * D; F[4] = g.toe * D + sd * this.hy * 0.9;
    }
    const mid = Math.cos(TAU * 2 * (ph - duty / 2)), bob = lerp(mid, -mid, smooth(0.05, 0.35, r1)), A = Math.cos(TAU * (ph - 0.02)), stance = Math.cos(TAU * (ph - duty / 2)); // A = 1 when the right foot is in front; stance = 1 when standing on the right
    P.hip[0] = -g.sway * stance; P.hip[1] = g.hip + g.bob * bob * 0.5 * (1 + r1 * 0.35) - cr * 0.16 - rd * 0.04; P.hip[2] = -0.015 * r1 + Math.sin(TAU * 2 * (ph - duty / 2)) * 0.012;
    const lean = g.lean * (back ? -0.25 : 0.45 + 0.55 * this.dirZ) * D, yw = g.pelv * A * D * (back ? -1 : 1) * (1 - side * 0.6), tw = -g.twist * A * D * (back ? -1 : 1) * (1 - side * 0.7), up = Math.sin(TAU * 2 * (ph - duty * 0.55));
    P.set(HIPS, lean * 0.55 + cr * 0.12 + rd * 0.05, yw + this.hy, g.list * stance * D * 0.8); P.set(SPINE, lean * 0.25 + cr * 0.16 + up * 0.012, (tw - yw) * 0.45 - this.hy * 0.4, -g.list * stance * D * 0.7); P.set(CHEST, lean * 0.2 + cr * 0.12 - up * 0.02 * r1, (tw - yw) * 0.55 - this.hy * 0.45, -g.list * stance * D * 0.35);
    P.set(NECK, -lean * 0.42 - cr * 0.2 + up * 0.012, -tw * 0.5 - this.hy * 0.08, 0.0); P.set(HEAD, -lean * 0.42 - cr * 0.15 + up * 0.014, -tw * 0.45 - this.hy * 0.06, 0);
    for (let s = 0; s < 2; s++) { // arms swing against the legs; the lower arm follows a moment later
      const q = ph + s * 0.5, a = -Math.cos(TAU * (q - 0.02)), l = -Math.cos(TAU * (q - 0.09)), h = -Math.cos(TAU * (q - 0.14)), am = g.armAmp * (back ? 0.5 : 1) * (1 - side * 0.35), el = g.elb + g.elbAmp * l + (a < 0 ? -a * r1 * 14 : 0); P.arm(s, (g.armMid + am * a + r1 * 6) * D, (g.armOut + r1 * (a < 0 ? -a * 7 : 0)) * D, (10 + r1 * (14 + 12 * Math.max(0, a))) * D, el * D, (14 + r1 * 16) * D, (8 + 5 * h) * D, h * -4 * D);
    }
    if (rd > 0.01) { this.tmp.copy(ready); this.tmp.hip.set(P.hip); P.mix(this.tmp, rd * 0.8, 1, 0); P.pre(CHEST, 0, 0.32 * rd + tw * 0.3); }
    if (m.pitch) { P.pre(HIPS, clamp(m.pitch, -0.5, 0.5) * -0.22); }
  }
  step(s, v) { const n = (this.stepN = (this.stepN || 0) + 1); if (this.lastStep === s) return; this.lastStep = s; this.onStep?.(s, v, n); }

  // ---------- standing: breathing, weight on one leg, feet that stay where they are and step when the body turns
  stand(P, dt, m) {
    const rd = clamp(m.ready), cr = clamp(m.crouch); P.copy(relaxed); const f = this.foot, t = this.t; this.shiftT = (this.shiftT ?? 3) - dt; if (this.shiftT < 0) { this.shiftT = 4 + Math.random() * 6; this.shiftTo = this.shiftTo > 0 ? -1 : 1; } this.shift = damp(this.shift, (this.shiftTo ?? 1) * (1 - rd), 1.7, dt); const sh = this.shift;
    // relaxed weight shift: hip out over the standing leg, shoulders the other way
    P.hip[0] += -sh * 0.026; P.hip[1] -= 0.012 * Math.abs(sh) + cr * 0.2; P.add(HIPS, 0, sh * 0.05, sh * 0.045); P.add(SPINE, 0.02, -sh * 0.02, -sh * 0.05); P.add(CHEST, -0.02, -sh * 0.03, -sh * 0.03); P.add(NECK, 0, 0, sh * 0.02); P.add(HEAD, noise(t * 0.21, 3) * 0.05, noise(t * 0.17, 9) * 0.12, sh * 0.03 + noise(t * 0.13, 5) * 0.03);
    P.add(ARM[0], noise(t * 0.3, 1) * 0.04, 0, noise(t * 0.25, 7) * 0.03); P.add(ARM[1], noise(t * 0.28, 2) * 0.04, 0, noise(t * 0.23, 8) * 0.03);
    if (rd > 0.01) { this.tmp.copy(ready); P.mix(this.tmp, rd, 1, 1); P.hip[1] += Math.sin(t * 5.2) * 0.011 * rd; }
    if (cr > 0.01) { P.add(HIPS, 0.25 * cr); P.add(SPINE, 0.3 * cr); P.add(NECK, -0.35 * cr); }
    // feet in world space
    const s = Math.sin(m.yaw), c = Math.cos(m.yaw), k = this.body.k * this.scale, R = this.root.position; const first = !this.planted; this.planted = true;
    for (let i = 0; i < 2; i++) {
      const F = P.foot[i], sd = SIDE[i], o = f[i], lx = sd * F[0] * k, lz = F[1] * k, wx = R.x + lx * c + lz * s, wz = R.z - lx * s + lz * c, wy = m.yaw + sd * F[4]; if (first) { const j = (LEG[i] + 2) * 3, X = this.body.X; if (this.carry.first || !this.frames) { o.x = wx; o.z = wz; o.yaw = wy; } else { const ax = X[j] * this.scale, az = X[j + 2] * this.scale; o.x = R.x + ax * c + az * s; o.z = R.z - ax * s + az * c; o.yaw = wy; } o.t = 1; }
      const dx = wx - o.x, dz = wz - o.z, d = Math.hypot(dx, dz), da = Math.abs(angDiff(o.yaw, wy)), other = f[1 - i]; if (d > 1.2) { o.x = wx; o.z = wz; o.yaw = wy; o.t = 1; }
      if (o.t >= 1 && other.t > 0.55 && (d > 0.09 * k || da > 0.5 || (this.settle > 0 && d > 0.03))) { const od = other.t >= 1 ? this.err?.[1 - i] || 0 : 0; if (od <= d + da * 0.2 + 0.001 || d > 0.35) { o.t = 0; o.fx = o.x; o.fz = o.z; o.fyaw = o.yaw; o.big = clamp(d * 0.3 + da * 0.04, 0.025, 0.11); this.settle = 0.6; } } (this.err ||= [0, 0])[i] = d + da * 0.2;
      let lift = 0, pit = 0; if (o.t < 1) { o.t = Math.min(1, o.t + dt / 0.25); const u = o.t, e = u * u * (3 - 2 * u); o.x = lerp(o.fx, wx, e); o.z = lerp(o.fz, wz, e); o.yaw = o.fyaw + angDiff(o.fyaw, wy) * e; lift = Math.sin(u * Math.PI) * o.big; pit = Math.sin(u * Math.PI * 1.3) * 0.35 * (1 - u); P.hip[0] += (i ? -1 : 1) * 0.02 * Math.sin(u * Math.PI); }
      const rx = o.x - R.x, rz = o.z - R.z; F[0] = sd * (rx * c - rz * s) / k; F[1] = (rx * s + rz * c) / k; F[2] = F[2] + lift; F[3] += pit; F[4] = sd * angDiff(m.yaw, o.yaw); F[5] = lift > 0.01 ? 0 : 1;
    } this.settle = Math.max(0, (this.settle || 0) - dt); this.frames = 1;
    if (m.pitch) P.pre(HIPS, clamp(m.pitch, -0.4, 0.4) * -0.15);
  }
  breathe(P, dt) { const b = Math.sin(this.t * (1.5 + this.tired() * 2.4)), k = 0.6 + this.tired() * 2.2 * (1 - smooth(1, 4, this.speed)); P.add(CHEST, -0.012 * b * k); P.add(SPINE, 0.006 * b * k + 0.13 * this.tired() * (1 - smooth(0.4, 2, this.speed))); P.add(HEAD, 0.008 * b * k); for (let s = 0; s < 2; s++) P.pre(ARM[s], 0, 0, SIDE[s] * (0.012 + 0.012 * b) * k); }
  tired() { return clamp(this.m.hurt); }

  // ---------- in the air: push off with one knee up, open out at the top, reach for the ground
  airPose(P, vy, lead, sp, t) {
    const up = smooth(1.5, 6.5, vy), dn = smooth(-1, -8, vy), fall = smooth(-13, -20, vy), top = 1 - up - dn, r = clamp(sp / 6), a = lead, b = 1 - lead; P.ik = 0; const F = Math.sin(t * 9) * fall, W = Math.cos(t * 9) * fall;
    P.leg(a, (up * (58 + r * 14) + top * (50 + r * 8) + dn * 30) * D, 6 * D, 0, (up * 82 + top * 74 + dn * 42) * D, (up * 24 + top * 18 + dn * 4) * D); P.leg(b, (up * (-14 - r * 18) + top * (4 - r * 22) + dn * (8 - r * 10)) * D, 7 * D, 0, (up * (18 + r * 24) + top * 52 + dn * 34) * D, (up * 42 + top * 34 + dn * 14) * D); if (fall > 0) { P.add(LEG[a], F * 0.4); P.add(LEG[b], -F * 0.4); }
    P.set(HIPS, (up * (4 + r * 8) + top * (8 + r * 6) + dn * 6) * D, 0, 0); P.set(SPINE, (up * -4 + top * 6 + dn * 8) * D); P.set(CHEST, (up * -7 + top * 2 + dn * 6) * D, SIDE[a] * up * r * 8 * D); P.set(NECK, (up * -2 - top * 2 + dn * 6) * D); P.set(HEAD, (up * -4 + dn * 10) * D);
    P.arm(b, (up * (62 + r * 10) + top * 48 + dn * 36) * D + F * 0.5, (up * 20 + top * 42 + dn * 62) * D + W * 0.3, (up * 16 + top * 10) * D, (up * 74 + top * 48 + dn * 34) * D, 16 * D, 0); P.arm(a, (up * (-28 - r * 14) + top * 6 + dn * 14) * D - F * 0.5, (up * 24 + top * 50 + dn * 70) * D - W * 0.3, (up * 6 + top * 6) * D, (up * 48 + top * 40 + dn * 30) * D, 16 * D, 0);
  }
  air_(P, dt, m) { this.air.t += dt; this.airPose(P, m.vel.y, this.air.lead, this.speed, this.t); }

  // ---------- gliding under the ring: arms up on the grip, body trailing, legs swing with the turns
  glide(P, dt, m) {
    const f = clamp(this.speed / 9), t = this.t, sw = Math.sin(t * 1.9) * 0.05; P.ik = 0; this.swayV = (this.swayV || 0) + ((-this.yawRate * 0.35 - (this.sway || 0)) * 26 - (this.swayV || 0) * 5) * dt; this.sway = (this.sway || 0) + this.swayV * dt; const w = clamp(this.sway, -0.6, 0.6);
    P.set(HIPS, (10 + f * 26) * D + sw, 0, w * 0.55); P.set(SPINE, (-2 - f * 4) * D, 0, w * 0.25); P.set(CHEST, (-6 - f * 8) * D, 0, w * 0.15); P.set(NECK, -(6 + f * 12) * D); P.set(HEAD, -(4 + f * 8) * D); this.body.forward(P); const k = this.body.k; for (let s = 0; s < 2; s++) { const el = this.body.solveArm(P, s, 0.2 * k, 1.93 * k, 0.1 * k, 0.8, -0.1, -0.4); P.fore(s, el, 60 * D, 10 * D); }
    P.leg(0, (6 - f * 12) * D + sw, 4 * D, 0, (26 + f * 10) * D + sw, 38 * D); P.leg(1, (-10 - f * 12) * D - sw, 5 * D, 0, (38 + f * 18) * D - sw * 1.4, 42 * D); P.hip[2] = -0.05 - f * 0.1; this.tiltWant = [0, w * 0.35];
  }
  // ---------- sliding down a slope: sat back on one hip, a hand behind for balance
  slide(P, dt, m) { const t = this.t, j = Math.sin(t * 23) * 0.006; P.copy(keyPose(SLIDE, this.tmp)); P.hip[1] += j; P.add(CHEST, j * 2, -m.climbSide * 0.2, m.climbSide * 0.15); this.tiltWant = [clamp(m.pitch, -0.9, 0.9) * 0.55, 0]; P.foot[0][5] = P.foot[1][5] = 0; }
  // ---------- climbing: one hand and the opposite foot move together, the body pulls after them
  climb(P, dt, m) {
    const sp = Math.hypot(m.climbUp, m.climbSide), up = m.climbUp, sd = m.climbSide; this.climbP = (this.climbP + (sp > 0.1 ? dt * (0.55 + sp * 0.35) * (up < -0.1 ? -1 : 1) : 0) + 1) % 1; const ph = this.climbP; P.ik = 1; const k = this.body.k; const pull = Math.sin(TAU * 2 * ph) * (sp > 0.1 ? 1 : 0);
    P.hip[1] = -0.1 + pull * 0.03; P.hip[2] = -0.13; P.hip[0] = Math.sin(TAU * ph) * 0.05 * (sp > 0.1 ? 1 : 0); P.set(HIPS, 10 * D, Math.sin(TAU * ph) * 0.1, Math.sin(TAU * ph) * -0.09); P.set(SPINE, 4 * D, 0, Math.sin(TAU * ph) * 0.07); P.set(CHEST, 2 * D, 0, Math.sin(TAU * ph) * 0.07); P.set(NECK, -14 * D, sd * -0.2); P.set(HEAD, -14 * D, sd * -0.35); this.body.forward(P);
    for (let s = 0; s < 2; s++) { const q = (ph + s * 0.5) % 1, cyc = q < 0.38 ? smooth(0, 0.38, q) : 1 - (q - 0.38) / 0.62, lift = q < 0.38 ? Math.sin(q / 0.38 * Math.PI) : 0, h = lerp(1.36, 1.86, cyc), x = SIDE[s] * sd * -0.12 * (cyc - 0.5) * 2; const el = this.body.solveArm(P, s, (0.21 + x) * k, h * k, (0.3 - lift * 0.12) * k, 0.75, -0.75, -0.25); P.fore(s, el, 70 * D, -35 * D + lift * 0.4);
      const q2 = (ph + (1 - s) * 0.5) % 1, c2 = q2 < 0.38 ? smooth(0, 0.38, q2) : 1 - (q2 - 0.38) / 0.62, l2 = q2 < 0.38 ? Math.sin(q2 / 0.38 * Math.PI) : 0, F = P.foot[s]; F[0] = 0.17 + x * 0.6; F[1] = 0.2 - l2 * 0.12; F[2] = lerp(0.04, 0.44, c2); F[3] = 0.15 + l2 * 0.4; F[4] = 0.5; F[5] = 0; }
    this.tiltWant = [clamp(m.pitch, -1.2, 1.2), 0];
  }
  // ---------- hanging from an edge
  hang_(P, dt, m) { const w = Math.sin(this.t * 2.4) * 0.05; P.ik = 0; P.hip[2] = -0.12; P.set(HIPS, -4 * D + w); P.set(CHEST, -4 * D); P.set(NECK, -16 * D); P.set(HEAD, -14 * D); this.body.forward(P); const k = this.body.k; for (let s = 0; s < 2; s++) { const el = this.body.solveArm(P, s, 0.19 * k, 1.9 * k, 0.26 * k, 0.6, -0.8, -0.1); P.fore(s, el, 80 * D, -50 * D); } P.leg(0, 26 * D + w, 4 * D, 0, 40 * D, 30 * D); P.leg(1, 8 * D - w, 4 * D, 0, 24 * D, 36 * D); }
  // ---------- swimming: treading water, front crawl, and gliding strokes under water
  swim(P, dt, m) {
    const v = this.speed, sp3 = Math.hypot(v, m.vel.y), go = smooth(0.4, 1.8, m.dive > 0.5 ? sp3 : v), fast = smooth(3.4, 5.2, sp3), under = clamp(m.dive), t = this.t; P.ik = 0; this.under = damp(this.under || 0, under, 6, dt); const un = this.under; this.swimP = (this.swimP + dt * lerp(0.55, lerp(0.82, 1.25, fast), go) * lerp(1, 0.78, un)) % 1; const ph = this.swimP, W = TAU * ph;
    const A = this.tmp.reset(), B = this.act.reset(); A.ik = B.ik = 0;
    // treading: arms scull, legs circle
    A.set(HIPS, 10 * D); A.set(SPINE, 4 * D); A.set(NECK, -8 * D); A.set(HEAD, -4 * D + Math.sin(W) * 0.02, Math.sin(t * 0.6) * 0.15); for (let s = 0; s < 2; s++) { const q = Math.sin(W * 2 + s * 0.4), q2 = Math.cos(W * 2 + s * 0.4), l = W * 2 + s * Math.PI; A.arm(s, (42 + q2 * 6) * D, (38 + q * 17) * D, 20 * D, 48 * D, (30 + q * 26) * D, q * 12 * D); A.leg(s, (30 + Math.sin(l) * 16) * D, (14 + Math.cos(l) * 9) * D, 0, (52 + Math.cos(l) * 26) * D, 26 * D); } A.hip[1] = Math.sin(W * 2) * 0.018;
    if (un < 0.99) { // crawl: roll from side to side, long reach, bent pull, breath to the left
      const roll = Math.sin(W) * 0.52; B.set(HIPS, 78 * D, 0, 0); B.pre(HIPS, 0, 0, 0); B.add(HIPS, 0, roll * 0.55); B.set(SPINE, -4 * D, roll * 0.3); B.set(CHEST, -6 * D, roll * 0.35); const br = smooth(0.55, 1, Math.sin(W - 0.35)); B.set(NECK, -20 * D, -roll * 0.5 + br * 0.5); B.set(HEAD, -22 * D, -roll * 0.35 + br * 0.65);
      for (let s = 0; s < 2; s++) { const q = (ph + 0.25 + s * 0.5) % 1; let fw, ou, el; if (q < 0.32) { const u = smooth(0, 1, q / 0.32); fw = lerp(172, 158, u); ou = 6; el = lerp(8, 24, u); } else if (q < 0.62) { const u = smooth(0, 1, (q - 0.32) / 0.3); fw = lerp(158, 8, u); ou = lerp(6, 14, Math.sin(u * 3.1)); el = 24 + Math.sin(u * Math.PI) * 62; } else { const u = (q - 0.62) / 0.38; fw = lerp(8, -188, smooth(0, 1, u)); ou = Math.sin(u * Math.PI) * 48 + 8 * (1 - u); el = 20 + Math.sin(Math.min(1, u * 1.15) * Math.PI) * 78 - 12 * u; } B.arm(s, fw * D, ou * D, 10 * D, el * D, 20 * D, 4 * D); const k = Math.sin(W * 3 + s * Math.PI); B.leg(s, (4 + k * 17) * D, 4 * D, 0, (14 - k * 13) * D, 48 * D); }
    }
    if (un > 0.01) { const C = this.under2 || (this.under2 = new Pose()); C.reset(); C.ik = 0; const pull = ph < 0.42 ? smooth(0, 0.42, ph) : 1 - smooth(0.5, 0.86, ph), kick = ph > 0.45 && ph < 0.95 ? Math.sin((ph - 0.45) / 0.5 * Math.PI) : 0, wv = Math.sin(W) * 0.13; C.set(HIPS, 80 * D + wv * 0.8 + pull * 0.1); C.set(SPINE, -wv); C.set(CHEST, -8 * D - wv * 0.8 - pull * 0.16); C.set(NECK, -24 * D - pull * 0.14); C.set(HEAD, -22 * D - pull * 0.1); for (let s = 0; s < 2; s++) { C.arm(s, (174 - pull * 104) * D, (5 + Math.sin(pull * Math.PI * 0.9) * 58) * D, 14 * D, (8 + pull * 84) * D, (50 - pull * 30) * D, 0); const l = Math.sin(W * 2 + s * 0.7); C.leg(s, lerp(6 + l * 9, 52 * kick, 0.75) * D, (5 + kick * 24) * D, 0, lerp(16 - l * 10, 96 * kick, 0.75) * D, 44 * D); } if (un > 0.99) B.copy(C); else B.mix(C, un, 1, 1); }
    P.copy(A).mix(B, go, 1, 1); qSlerp(P.q, 0, A.q, 0, B.q, 0, go); for (let i = 0; i < 3; i++) P.hip[i] = lerp(A.hip[i], 0, go); P.hip[1] += go * lerp(0.2, 0.05, un); P.hip[2] = -0.1 * go; P.ik = 0; this.tiltWant = [go * un * clamp(Math.atan2(-m.vel.y, Math.max(0.5, v)), -1.1, 1.1) * 0.95, go * clamp(-this.yawRate * 0.12, -0.4, 0.4)]; this.go = go;
  }
  ride(P) { P.ik = 0; P.hip[1] = -0.12; P.set(HIPS, 8 * D); P.set(SPINE, 6 * D); P.set(CHEST, 2 * D); for (let s = 0; s < 2; s++) { P.leg(s, 66 * D, 30 * D, 0, 78 * D, 0); P.arm(s, 46 * D, 10 * D, 14 * D, 40 * D, 60 * D); } }

  // ---------- feet follow the real ground: raise, lower and tilt each foot, and lower the hips for the far one
  ground(P, dt, m) {
    const W = this.g.world, X = this.body.X, sc = this.scale, s = Math.sin(m.yaw), c = Math.cos(m.yaw), R = this.root.position, B = this.body; let low = 0; const want = this.side, spun = Math.abs(this.spin[0]) > 0.3 ? 0 : 1;
    for (let i = 0; i < 2; i++) {
      const o = this.foot[i], j = (LEG[i] + 2) * 3, ax = X[j] * sc, az = X[j + 2] * sc, wx = R.x + ax * c + az * s, wz = R.z - ax * s + az * c, h = W.groundAt(wx, R.y + 0.1, wz), d = h - R.y, g = clamp(d, -0.42 * sc, 0.42 * sc) * (Math.abs(d) > 0.75 * sc ? 0 : 1) * spun; const plant = 1 - smooth(0.02, 0.2, X[j + 1] - B.ankle);
      const fx = Math.sin(m.yaw + SIDE[i] * 0.15), fz = Math.cos(m.yaw + SIDE[i] * 0.15), h1 = W.groundAt(wx + fx * 0.13, R.y + 0.1, wz + fz * 0.13), h2 = W.groundAt(wx - fx * 0.07, R.y + 0.1, wz - fz * 0.07); let tp = Math.atan2(h2 - h1, 0.2); if (Math.abs(tp) > 0.75) tp = 0;
      const k = 1 - Math.exp(-(plant > 0.5 ? 20 : 11) * dt); o.dy += (g / sc - o.dy) * k; o.pitch += (tp * plant * spun - o.pitch) * k; want[i] = o.dy; low = Math.min(low, o.dy);
    }
    const hi = Math.min(want[0], want[1]); this.hipDy = damp(this.hipDy, hi < 0 ? hi * 0.95 : hi * 0.55, 13, dt); P.hip[1] += this.hipDy / B.k; B.forward(P);
    for (let i = 0; i < 2; i++) {
      const a = LEG[i], j = a * 3, o = this.foot[i], X2 = B.X, dy = o.dy - this.hipDy; if (Math.abs(dy) < 0.002 && Math.abs(o.pitch) < 0.01 && X2[j + 7] >= B.ankle - 0.01) continue; // knee keeps pointing where it points
      const kx = X2[j + 3] - (X2[j] + X2[j + 6]) / 2, ky = X2[j + 4] - (X2[j + 1] + X2[j + 7]) / 2, kz = X2[j + 5] - (X2[j + 2] + X2[j + 8]) / 2, kl = Math.hypot(kx, ky, kz); const f = SIDE[i] * 0.15; const px = kl > 0.02 ? kx : Math.sin(f), py = kl > 0.02 ? ky : 0.1, pz = kl > 0.02 ? kz : Math.cos(f); for (let q = 0; q < 4; q++) q4[q] = B.W[(a + 2) * 4 + q];
      const ty = Math.max(X2[j + 7] + dy, B.ankle * 0.95 + o.dy - 0.004), tx = X2[j + 6], tz = X2[j + 8]; B.reach(P, a, tx, ty, tz, px, py, pz, 1, B.L1[i], B.L2[i]); qMul(B.W, a * 4 + 4, B.W, a * 4, P.q, a * 4 + 4); qEuler(TQ, 0, o.pitch, 0, 0); qMul(TQ, 0, TQ, 0, q4, 0); qMulInv(P.q, a * 4 + 8, B.W, a * 4 + 4, TQ, 0);
    }
  }
  // ---------- gaze, blinking, talking
  face(P, dt) {
    const g = this.gaze, W = this.body.W; g.on = damp(g.on, g.want || 0, 6, dt); if (g.on > 0.01) {
      this.bone('head').getWorldPosition(_a); _b.subVectors(g.point, _a); if (_b.lengthSq() > 0.01) { this.inner.getWorldQuaternion(_q).invert(); _b.applyQuaternion(_q).normalize(); this.body.forward(P); f3[0] = -W[CHEST * 4]; f3[1] = -W[CHEST * 4 + 1]; f3[2] = -W[CHEST * 4 + 2]; q4[0] = f3[0]; q4[1] = f3[1]; q4[2] = f3[2]; q4[3] = W[CHEST * 4 + 3]; g3[0] = _b.x; g3[1] = _b.y; g3[2] = _b.z; qRot(q4, 0, g3, f3); let y = Math.atan2(f3[0], f3[2]), p = -Math.atan2(f3[1], Math.hypot(f3[0], f3[2])); if (Math.abs(y) > 2.2) y = 0; g.yaw = damp(g.yaw, clamp(y, -1.25, 1.25), 9, dt); g.pitch = damp(g.pitch, clamp(p, -0.7, 0.75), 9, dt); }
      qEuler(TQ, 0, g.pitch * 0.42, g.yaw * 0.42, 0); qSlerp(P.q, NECK * 4, P.q, NECK * 4, TQ, 0, g.on); qEuler(TQ, 0, g.pitch * 0.5, g.yaw * 0.5, g.yaw * -0.06); qSlerp(P.q, HEAD * 4, P.q, HEAD * 4, TQ, 0, g.on);
    }
    if (this.talking) { this.talkT += dt; const t = this.talkT, a = Math.max(0, noise(t * 6.5, 2) * 0.7 + 0.32) * (noise(t * 0.9, 7) > -0.28 ? 1 : 0.1); this.jaw = damp(this.jaw || 0, a * 0.2, 22, dt); P.add(HEAD, noise(t * 1.5, 4) * 0.06, noise(t * 1.1, 6) * 0.07, noise(t * 0.9, 8) * 0.05); } else this.jaw = damp(this.jaw || 0, 0, 14, dt); if (this.jaw > 0.002) P.add(JAW, this.jaw);
  }
  eyes(dt) {
    const B = this.fig.bones; { const a = this.action, w = this.gripWant ?? (a && GRIP[a] !== undefined ? GRIP[a] : this.m.state === 'climb' ? 0.25 : this.m.state === 'glide' || this.m.state === 'hang' ? 0.9 : Math.max(this.m.ready * 0.95, smooth(3, 5.5, this.speed) * (this.m.state === 'ground' ? 0.7 : 0.1))); this.grip = damp(this.grip || 0, w, 18, dt); const q = -0.25 + this.grip * 2.1; if (B.gripA) { B.gripA.rotation.z = q; B.gripB.rotation.z = -q; } } this.blink -= dt; if (this.blink < 0) { this.blink = Math.random() < 0.18 ? 0.22 : 1.6 + Math.random() * 3.8; this.blinkT = 0; } this.blinkT = (this.blinkT ?? 1) + dt; const shut = this.action === 'sleep' || this.action === 'down' && !this.m.auto, b = shut ? 1 : this.blinkT < 0.15 ? Math.sin((this.blinkT / 0.15) * Math.PI) : 0; this.lid = damp(this.lid, b, 40, dt); if (B.lids) B.lids.rotation.x = this.lid * (1.12 + this.wide) - this.wide + (this.squint || 0) * 0.25;
    this.dart = (this.dart ?? 1) - dt; if (this.dart < 0) { this.dart = 0.7 + Math.random() * 2.4; this.ex = (Math.random() - 0.5) * 0.24; this.ey = (Math.random() - 0.5) * 0.1; } for (const n of ['eyeA', 'eyeB', 'eyeL', 'eyeR']) if (B[n]) { B[n].rotation.y = damp(B[n].rotation.y, (this.ex || 0) * (1 - this.gaze.on * 0.7) + this.gaze.yaw * this.gaze.on * 0.16, 30, dt); B[n].rotation.x = damp(B[n].rotation.x, (this.ey || 0) * (1 - this.gaze.on * 0.7), 30, dt); }
  }
  // ---------- tools in the hands: grip at (0,0,0), shaft along +y, working side +z. hand: right | left | both | back | shoulder (a log along +y, userData.r = its radius)
  hold(obj, hand = 'right') {
    const L = (this.held ||= []); if (!obj) { for (const q of L) if (!q.back) q.obj.removeFromParent(); this.held = L.filter((q) => q.back); return () => {}; } const slot = hand === 'both' ? 'right' : hand; this.held = L.filter((q) => { if (q.slot !== slot) return true; q.obj.removeFromParent(); return false; }); const e = { obj, slot, both: hand === 'both', back: slot === 'back' || slot === 'shoulder' }; this.held.push(e); this.inner.add(obj); this.carryHeld(); return () => { const i = this.held.indexOf(e); if (i >= 0) { this.held.splice(i, 1); obj.removeFromParent(); } };
  }
  get armed() { return !!this.held?.some((q) => !q.back); }
  carryHeld(dt = 0) { // a hand hangs down with the palm to the leg; a shaft goes through the fist from back to front
    const act = this.acts.find((a) => !a.out && !a.c.headOnly); if (act?.c.tool && dt > 0) { const K = act.c.tool; let i = 0; while (i < K.length - 2 && act.t > K[i + 1][0]) i++; this.toolE = lerp(K[i][1], K[i + 1][1], smooth(K[i][0], K[i + 1][0], act.t)); } this.twoW = damp(this.twoW || 0, act?.c.two ? 1 : 0, 20, dt); this.toolW = damp(this.toolW || 0, act?.c.tool ? 1 : 0, 22, dt); const W = this.body.W, X = this.body.X, at = (s, out, q) => { const j = ARM[s] + 2, c = j * 4; q.set(W[c], W[c + 1], W[c + 2], W[c + 3]); out.set(0, -0.082, 0.012).applyQuaternion(q); out.x += X[j * 3]; out.y += X[j * 3 + 1]; out.z += X[j * 3 + 2]; return out; };
    for (const q of this.held) {
      const o = q.obj, U = o.userData; if (q.slot === 'back') { const c = CHEST * 4, j = CHEST * 3; _q.set(W[c], W[c + 1], W[c + 2], W[c + 3]); _a.set(-0.04, 0.12, -0.17).applyQuaternion(_q); o.position.set(X[j] + _a.x, X[j + 1] + _a.y, X[j + 2] + _a.z); o.quaternion.copy(_q).multiply(BACK); continue; }
      if (q.slot === 'shoulder') { const c = CHEST * 4, j = CHEST * 3; _q.set(W[c], W[c + 1], W[c + 2], W[c + 3]); _a.set(-0.17, 0.215 + (U.r || 0.13), 0.02).applyQuaternion(_q); o.position.set(X[j] + _a.x, X[j + 1] + _a.y, X[j + 2] + _a.z); o.quaternion.copy(_q).multiply(LOGQ); const l = this.acts.find((a) => a.name === 'shoulder' && !a.out), k = l ? smooth(1, 0.62, l.t) : 0; if (k > 0) { at(0, _b, _q); at(1, _c, _q2); _b.add(_c).multiplyScalar(0.5); _b.y += (U.r || 0.13) * 0.6; o.position.lerp(_b, k); o.quaternion.slerp(_q2.setFromAxisAngle(_a.set(0, 0, 1), Math.PI / 2), k); } continue; }
      const s = q.slot === 'left' ? 1 : 0; at(s, o.position, _q); if (U.hang) { o.quaternion.setFromAxisAngle(_a.set(0, 1, 0), this.swayT || 0); continue; }
      if (U.between || U.chin || U.along || U.page) { // carried in both hands in front of the chest, a fiddle from the chin to the left hand, a telescope from the eye to the left hand
        const h = HEAD * 3, k = HEAD * 4; _q2.set(W[k], W[k + 1], W[k + 2], W[k + 3]); if (U.between) { at(1 - s, _b, _q2); _a.subVectors(_b, o.position).multiplyScalar(s ? -1 : 1); o.position.add(_b).multiplyScalar(0.5); _c.set(X[h], X[h + 1] + 0.1, X[h + 2]).sub(o.position); _a.normalize(); _c.addScaledVector(_a, -_c.dot(_a)).normalize(); _b.crossVectors(_a, _c); _m.makeBasis(_a, _c, _b); o.quaternion.setFromRotationMatrix(_m); o.position.addScaledVector(_c, 0.02); continue; }
        if (U.page) { _c.set(X[h], X[h + 1] + 0.08, X[h + 2]).sub(o.position).normalize(); _q2.set(W[CHEST * 4], W[CHEST * 4 + 1], W[CHEST * 4 + 2], W[CHEST * 4 + 3]); _a.set(1, 0, 0).applyQuaternion(_q2); _a.addScaledVector(_c, -_a.dot(_c)).normalize(); _b.crossVectors(_a, _c); _m.makeBasis(_a, _c, _b); o.quaternion.setFromRotationMatrix(_m); o.position.addScaledVector(_c, 0.025).addScaledVector(_a, -0.05).addScaledVector(_b, -0.05); continue; }
        at(1, _b, _q); _a.set(U.chin ? 0.055 : -0.036, U.chin ? 0.0 : 0.095, U.chin ? 0.075 : 0.13).applyQuaternion(_q2); o.position.set(X[h] + _a.x, X[h + 1] + _a.y, X[h + 2] + _a.z); _b.sub(o.position).normalize(); _c.set(0, 1, U.chin ? 0.4 : 0); _a.crossVectors(_b, _c).normalize(); _c.crossVectors(_a, _b); _m.makeBasis(_a, _b, _c); o.quaternion.setFromRotationMatrix(_m); continue;
      }
      if (U.tray) { o.quaternion.identity(); o.position.y += 0.045; continue; } if (!s && this.twoW > 0.01) { at(1, _b, _q2); _b.sub(o.position); if (U.flip) _b.negate(); if (act?.c.two < 0) _b.negate(); if (_b.lengthSq() > 1e-4) { _c.set(0, -1, 0).applyQuaternion(_q); _b.normalize(); _a.crossVectors(_b, _c).normalize(); _c.crossVectors(_a, _b); _m.makeBasis(_a, _b, _c); o.quaternion.copy(_q).multiply(HOLD).slerp(_q2.setFromRotationMatrix(_m), this.twoW); continue; } } if (U.level) o.quaternion.identity(); else o.quaternion.copy(_q).multiply(HOLD); if (!s && this.toolW > 0.01 && !U.bow) { const e = this.toolE * D - (this.m.strain || 0) * (0.16 + 0.05 * Math.sin(this.t * 31)); _q2.set(W[CHEST * 4], W[CHEST * 4 + 1], W[CHEST * 4 + 2], W[CHEST * 4 + 3]); _c.set(0, 0, 1).applyQuaternion(_q2).setY(0).normalize(); _b.copy(_c).multiplyScalar(Math.sin(e)); _c.multiplyScalar(Math.cos(e)); _c.y = Math.sin(e); _b.y = -Math.cos(e); _a.crossVectors(_c, _b); _m.makeBasis(_a, _c, _b); o.quaternion.slerp(_q2.setFromRotationMatrix(_m), this.toolW); }
      if (o.userData.bow) { // with the arm out the bow stands upright, a little canted, and points from the string hand through the grip
        _c.set(0, -1, 0).applyQuaternion(_q); const up = smooth(0.62, 0.9, Math.hypot(_c.x, _c.z)); if (up > 0) { at(1 - s, _b, _q2); _b.subVectors(o.position, _b); if (_b.lengthSq() > 0.04 && _b.dot(_c) > 0) _c.lerp(_b.normalize(), 0.75); _c.normalize(); _a.set(s ? -0.14 : 0.14, 1, 0); _a.addScaledVector(_c, -_a.dot(_c)).normalize(); _b.crossVectors(_a, _c); _m.makeBasis(_b, _a, _c); o.quaternion.slerp(_q2.setFromRotationMatrix(_m), up); }
        at(1 - s, _a, _q2).sub(o.position).applyQuaternion(_q2.copy(o.quaternion).invert()); (o.userData.nock ||= v3()).copy(_a); o.userData.pull = act && (act.name === 'bowdraw' || (act.name === 'bowrelease' && act.t < 0.035)) ? clamp((-_a.z - 0.4) / 0.32) : 0; }
    }
  }
  dispose() { this.dead = true; this.root.parent?.remove(this.root); this.fig.mesh?.skeleton?.dispose(); this.fig.free?.(); this.held = []; }
}
const TQ = new Float32Array(4);
const FN = { move: 'move', stand: 'stand', air: 'air_', hang: 'hang_', glide: 'glide', slide: 'slide', climb: 'climb', swim: 'swim', ride: 'ride' };
const GRIP = { combo1: 1, combo2: 1, combo3: 1, guard: 1, guardhit: 1, throw: 0.4, catch: 0.5, wave: -0.15, talk1: 0, talk2: 0, talk3: 0.1, cast: -0.1, special: -0.1, pet: 0, feed: 0.2, clap: 0, cheer: 0.9, point: 0.8, hammer: 1, sweep: 1, dig: 1, stir: 1, fish: 1, crossed: 0.3, akimbo: 0.3, transform: 0.6, wear: 0.4, down: 0.1, stretch: 0.6, dodge: 0.6 };
Object.assign(GRIP, WORK_GRIP, FOLK_GRIP);
const MODEFADE = { move: 0.075, stand: 0.11, air: 0.055, glide: 0.12, swim: 0.16, climb: 0.1, slide: 0.09 };
const SLIDE = { ...REST, hip: [0, -0.52, -0.16], hr: [-24, -14, 0], s: [14, 0, 0], c: [12, 6, 0], n: [4, 6, 0], h: [4, 6, 0], A: { p: [0.42, 0.34, -0.42], e: [0.6, 0.4, -0.6], pro: 70, wr: -50 }, B: { p: [0.4, 0.98, 0.3], e: [0.7, -0.4, -0.4], pro: 40 }, fA: [0.13, 0.22, 0.02, -10, 14], fB: [0.12, 0.62, 0.02, -24, 6] };
function spring(o, k, to, w, dt) { const v = 'v' + k; o[v] += ((to - o[k]) * w * w - 2 * 0.72 * w * o[v]) * dt; o[k] += o[v] * dt; }
