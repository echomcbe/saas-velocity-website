// Maths for the human rig: quaternions in flat arrays, poses, two-bone reach, binding to any skeleton with the shared bone names.
// Side A is the person's right hand (x < 0, bones ending in L), side B the left hand (x > 0, bones ending in R): the models face +z.
import * as THREE from 'three';

export const JOINTS = ['hips', 'spine', 'chest', 'neck', 'head', 'jaw', 'faL', 'fbL', 'fcL', 'faR', 'fbR', 'fcR', 'baL', 'bbL', 'bcL', 'baR', 'bbR', 'bcR'];
export const PARENT = [-1, 0, 1, 2, 3, 4, 2, 6, 7, 2, 9, 10, 0, 12, 13, 0, 15, 16];
export const HIPS = 0, SPINE = 1, CHEST = 2, NECK = 3, HEAD = 4, JAW = 5, ARM = [6, 9], LEG = [12, 15], N = JOINTS.length, SIDE = [-1, 1], D = Math.PI / 180;
// Reference body the poses are written for (metres, 1.75 m tall)
export const REF = { hip: 0.905, leg: 0.83, ankle: 0.085, heel: 0.07, ball: 0.135, shoulder: 1.405, arm: [0.27, 0.25] };

// ---------- quaternions stored at o[i..i+3] ----------
export function qEuler(o, i, p, y, r) { // turn by pitch, then yaw, then roll (nose down, towards +x, towards -x)
  const sx = Math.sin(p / 2), cx = Math.cos(p / 2), sy = Math.sin(y / 2), cy = Math.cos(y / 2), sz = Math.sin(r / 2), cz = Math.cos(r / 2), a = cy * sx, b = sy * cx, c = -sy * sx, d = cy * cx;
  o[i] = cz * a - sz * b; o[i + 1] = cz * b + sz * a; o[i + 2] = cz * c + sz * d; o[i + 3] = cz * d - sz * c;
}
export function qMul(o, i, a, ai, b, bi) {
  const ax = a[ai], ay = a[ai + 1], az = a[ai + 2], aw = a[ai + 3], bx = b[bi], by = b[bi + 1], bz = b[bi + 2], bw = b[bi + 3];
  o[i] = aw * bx + ax * bw + ay * bz - az * by; o[i + 1] = aw * by - ax * bz + ay * bw + az * bx; o[i + 2] = aw * bz + ax * by - ay * bx + az * bw; o[i + 3] = aw * bw - ax * bx - ay * by - az * bz;
}
export function qMulInv(o, i, a, ai, b, bi) { // inverse(a) * b
  const ax = -a[ai], ay = -a[ai + 1], az = -a[ai + 2], aw = a[ai + 3], bx = b[bi], by = b[bi + 1], bz = b[bi + 2], bw = b[bi + 3];
  o[i] = aw * bx + ax * bw + ay * bz - az * by; o[i + 1] = aw * by - ax * bz + ay * bw + az * bx; o[i + 2] = aw * bz + ax * by - ay * bx + az * bw; o[i + 3] = aw * bw - ax * bx - ay * by - az * bz;
}
export function qRot(q, i, v, o) { // o = q * v
  const x = q[i], y = q[i + 1], z = q[i + 2], w = q[i + 3], vx = v[0], vy = v[1], vz = v[2], tx = 2 * (y * vz - z * vy), ty = 2 * (z * vx - x * vz), tz = 2 * (x * vy - y * vx);
  o[0] = vx + w * tx + y * tz - z * ty; o[1] = vy + w * ty + z * tx - x * tz; o[2] = vz + w * tz + x * ty - y * tx; return o;
}
export function qSlerp(o, i, a, ai, b, bi, t) { // short way, good enough blend with normalise
  let d = a[ai] * b[bi] + a[ai + 1] * b[bi + 1] + a[ai + 2] * b[bi + 2] + a[ai + 3] * b[bi + 3], s = 1; if (d < 0) { d = -d; s = -1; }
  let k0 = 1 - t, k1 = t; if (d < 0.985) { const th = Math.acos(d), n = 1 / Math.sin(th); k0 = Math.sin((1 - t) * th) * n; k1 = Math.sin(t * th) * n; } k1 *= s;
  const x = a[ai] * k0 + b[bi] * k1, y = a[ai + 1] * k0 + b[bi + 1] * k1, z = a[ai + 2] * k0 + b[bi + 2] * k1, w = a[ai + 3] * k0 + b[bi + 3] * k1, l = 1 / (Math.hypot(x, y, z, w) || 1);
  o[i] = x * l; o[i + 1] = y * l; o[i + 2] = z * l; o[i + 3] = w * l;
}
export function qLog(q, i, o, k) { // turn as an arrow (axis times angle)
  let s = q[i + 3] < 0 ? -1 : 1; const x = q[i] * s, y = q[i + 1] * s, z = q[i + 2] * s, w = q[i + 3] * s, l = Math.hypot(x, y, z), a = l < 1e-6 ? 2 : 2 * Math.atan2(l, w) / l; o[k] = x * a; o[k + 1] = y * a; o[k + 2] = z * a;
}
export function qExp(v, k, o, i) { const a = Math.hypot(v[k], v[k + 1], v[k + 2]), s = a < 1e-6 ? 0.5 : Math.sin(a / 2) / a; o[i] = v[k] * s; o[i + 1] = v[k + 1] * s; o[i + 2] = v[k + 2] * s; o[i + 3] = Math.cos(a / 2); }
export function qBasis(o, i, xx, xy, xz, yx, yy, yz, zx, zy, zz) { // from three axes
  const t = xx + yy + zz; let s; if (t > 0) { s = 0.5 / Math.sqrt(t + 1); o[i + 3] = 0.25 / s; o[i] = (yz - zy) * s; o[i + 1] = (zx - xz) * s; o[i + 2] = (xy - yx) * s; }
  else if (xx > yy && xx > zz) { s = 2 * Math.sqrt(1 + xx - yy - zz); o[i + 3] = (yz - zy) / s; o[i] = 0.25 * s; o[i + 1] = (yx + xy) / s; o[i + 2] = (zx + xz) / s; }
  else if (yy > zz) { s = 2 * Math.sqrt(1 + yy - xx - zz); o[i + 3] = (zx - xz) / s; o[i] = (yx + xy) / s; o[i + 1] = 0.25 * s; o[i + 2] = (zy + yz) / s; }
  else { s = 2 * Math.sqrt(1 + zz - xx - yy); o[i + 3] = (xy - yx) / s; o[i] = (zx + xz) / s; o[i + 1] = (zy + yz) / s; o[i + 2] = 0.25 * s; }
}

// ---------- a pose: turns of all joints, hips offset, and where the feet want to be ----------
// foot: x (sideways, own side positive is out), z, y (sole height), pitch (toes down), yaw (toes out), g (1 = on the ground)
export class Pose {
  constructor() { this.q = new Float32Array(N * 4); this.hip = new Float32Array(3); this.foot = [new Float32Array(6), new Float32Array(6)]; this.ik = 1; this.reset(); }
  reset() { this.q.fill(0); for (let j = 0; j < N; j++) this.q[j * 4 + 3] = 1; this.hip.fill(0); this.foot[0].set([0.105, 0.03, 0, 0, 0.12, 1]); this.foot[1].set([0.115, -0.05, 0, 0, 0.24, 1]); this.ik = 1; return this; }
  copy(p) { this.q.set(p.q); this.hip.set(p.hip); this.foot[0].set(p.foot[0]); this.foot[1].set(p.foot[1]); this.ik = p.ik; return this; }
  set(j, p, y = 0, r = 0) { qEuler(this.q, j * 4, p, y, r); }
  add(j, p, y = 0, r = 0) { qEuler(T, 0, p, y, r); qMul(this.q, j * 4, this.q, j * 4, T, 0); }        // extra turn in the joint's own frame
  pre(j, p, y = 0, r = 0) { qEuler(T, 0, p, y, r); qMul(this.q, j * 4, T, 0, this.q, j * 4); }        // extra turn in the parent's frame
  // arm: s 0/1 side, fwd raise forward, out raise sideways, tw turn the bend inwards, el elbow bend, pro palm down turn, wr wrist bend (towards palm side), wo wrist sideways
  arm(s, fwd, out, tw, el, pro = 0, wr = 0, wo = 0) {
    const a = ARM[s] * 4, k = SIDE[s], q = this.q; qEuler(q, a, 0, -k * tw, 0); qEuler(T, 0, -fwd, 0, 0); qMul(q, a, T, 0, q, a); qEuler(T, 0, 0, 0, k * out); qMul(q, a, T, 0, q, a);
    this.fore(s, el, pro, wr, wo);
  }
  fore(s, el, pro = 0, wr = 0, wo = 0) { const a = ARM[s] * 4 + 4, k = SIDE[s], q = this.q; qEuler(q, a, 0, -k * pro * 0.45, 0); qEuler(T, 0, -el, 0, 0); qMul(q, a, T, 0, q, a); qEuler(q, a + 4, wo, 0, -k * wr); qEuler(T, 0, 0, -k * pro * 0.55, 0); qMul(q, a + 4, T, 0, q, a + 4); }
  // leg without reach: fwd raise forward, out sideways, tw toes in, kn knee bend, ank toes down
  leg(s, fwd, out, tw, kn, ank = 0) { const a = LEG[s] * 4, k = SIDE[s], q = this.q; qEuler(q, a, 0, -k * tw, 0); qEuler(T, 0, -fwd, 0, 0); qMul(q, a, T, 0, q, a); qEuler(T, 0, 0, 0, k * out); qMul(q, a, T, 0, q, a); qEuler(q, a + 4, kn, 0, 0); qEuler(q, a + 8, ank, 0, 0); }
  mix(b, t, upper = 1, lower = 1) { // blend towards b; separate weight for the upper and the lower body
    const u = t * upper, l = t * lower, q = this.q; if (u > 0) for (let j = SPINE; j < LEG[0]; j++) qSlerp(q, j * 4, q, j * 4, b.q, j * 4, u);
    if (l > 0) { for (let j = LEG[0]; j < N; j++) qSlerp(q, j * 4, q, j * 4, b.q, j * 4, l); for (let s = 0; s < 2; s++) for (let i = 0; i < 6; i++) this.foot[s][i] += (b.foot[s][i] - this.foot[s][i]) * l; this.ik += (b.ik - this.ik) * l; }
    qSlerp(q, 0, q, 0, b.q, 0, l + (u - l) * 0.35); for (let i = 0; i < 3; i++) this.hip[i] += (b.hip[i] - this.hip[i]) * l; return this;
  }
}
const T = new Float32Array(4);

// ---------- one body: lengths, forward and backward solving, writing to bones ----------
const v0 = new Float32Array(3), v1 = new Float32Array(3), IDQ = new Float32Array([0, 0, 0, 1]), tq = new Float32Array(4), tq2 = new Float32Array(4), _v = new THREE.Vector3(), _q = new THREE.Quaternion(), _u = new THREE.Vector3(), _w = new THREE.Vector3();
export class Body {
  // bones: name -> THREE.Bone; root: object the bones hang under (its own frame is the model frame)
  constructor(bones, root) {
    root.updateWorldMatrix(true, true); const inv = root.matrixWorld.clone().invert(), M = new THREE.Matrix4(), P = [], R = [], S = new THREE.Vector3();
    this.bone = JOINTS.map((n) => bones[n] || null);
    for (let j = 0; j < N; j++) { const b = this.bone[j]; P[j] = new THREE.Vector3(); R[j] = new THREE.Quaternion(); if (b) { M.multiplyMatrices(inv, b.matrixWorld).decompose(P[j], R[j], S); } else if (PARENT[j] >= 0) { P[j].copy(P[PARENT[j]]); R[j].copy(R[PARENT[j]]); } }
    // C turns the body as it was modelled into the neutral pose: arms and legs straight down
    const down = new THREE.Vector3(0, -1, 0), C = P.map(() => new THREE.Quaternion());
    for (const l of [ARM[0], ARM[1], LEG[0], LEG[1]]) for (const j of [l, l + 1]) { _v.subVectors(P[j + 1], P[j]); if (_v.lengthSq() > 1e-6) C[j].setFromUnitVectors(_v.normalize(), down); }
    for (const s of [0, 1]) C[ARM[s] + 2].copy(C[ARM[s] + 1]);
    this.off = new Float32Array(N * 3); this.toBone = new Float32Array(N * 4); this.mid = new Float32Array(N * 4); this.rest = P;
    for (let j = 0; j < N; j++) {
      const p = PARENT[j]; if (p >= 0) { _v.subVectors(P[j], P[p]).applyQuaternion(C[p]); this.off.set([_v.x, _v.y, _v.z], j * 3); } else this.off.set([P[j].x, P[j].y, P[j].z], 0);
      _q.copy(C[j]).multiply(R[j]); this.toBone.set([_q.x, _q.y, _q.z, _q.w], j * 4);
      _q.identity(); let b = this.bone[j]?.parent; const stop = p >= 0 ? this.bone[p] : root; while (b && b !== stop && b !== root) { _q.premultiply(b.quaternion); b = b.parent; } this.mid.set([_q.x, _q.y, _q.z, _q.w], j * 4);
    }
    this.hipBone = this.bone[0]; const hb = this.hipBone; this.hipRest = hb.position.clone(); this.hipInv = new THREE.Matrix4(); if (hb.parent) this.hipInv.multiplyMatrices(inv, hb.parent.matrixWorld).invert();
    this.L1 = [0, 1].map((s) => P[LEG[s]].distanceTo(P[LEG[s] + 1])); this.L2 = [0, 1].map((s) => P[LEG[s] + 1].distanceTo(P[LEG[s] + 2])); this.A1 = P[ARM[0]].distanceTo(P[ARM[0] + 1]); this.A2 = P[ARM[0] + 1].distanceTo(P[ARM[0] + 2]);
    this.ankle = (P[LEG[0] + 2].y + P[LEG[1] + 2].y) / 2; this.k = (this.L1[0] + this.L2[0]) / REF.leg; this.hipJoint = P[LEG[0]].y; this.wide = Math.abs(P[LEG[0]].x) / 0.095; this.armK = (this.A1 + this.A2) / (REF.arm[0] + REF.arm[1]);
    this.drop = this.hipJoint - (this.ankle + (this.L1[0] + this.L2[0]) * 0.9885); // so the knees are never locked when standing
    this.W = new Float32Array(N * 4); this.X = new Float32Array(N * 3); // turn and place of every joint in the model frame
  }
  // where everything is, from joint `from` on
  forward(p, only) {
    const W = this.W, X = this.X, o = this.off, k = this.k;
    for (let j = only || 0; j < N; j++) {
      const q = PARENT[j]; if (q < 0) { for (let i = 0; i < 4; i++) W[i] = p.q[i]; X[0] = o[0] + p.hip[0] * k; X[1] = o[1] - this.drop + p.hip[1] * k; X[2] = o[2] + p.hip[2] * k; continue; }
      qMul(W, j * 4, W, q * 4, p.q, j * 4); v0[0] = o[j * 3]; v0[1] = o[j * 3 + 1]; v0[2] = o[j * 3 + 2]; qRot(W, q * 4, v0, v1); X[j * 3] = X[q * 3] + v1[0]; X[j * 3 + 1] = X[q * 3 + 1] + v1[1]; X[j * 3 + 2] = X[q * 3 + 2] + v1[2];
    }
  }
  // two-bone reach: joint a (upper), target t, pole direction, bend +1 knee / -1 elbow. Writes q of a and a+1 (parent must be up to date)
  reach(p, a, tx, ty, tz, px, py, pz, bend, l1, l2) {
    const X = this.X, W = this.W, sx = X[a * 3], sy = X[a * 3 + 1], sz = X[a * 3 + 2]; let dx = tx - sx, dy = ty - sy, dz = tz - sz, d = Math.hypot(dx, dy, dz) || 1e-5; dx /= d; dy /= d; dz /= d; d = Math.min((l1 + l2) * 0.9995, Math.max(Math.abs(l1 - l2) * 1.05 + 0.02, d));
    let e = px * dx + py * dy + pz * dz, nx = px - dx * e, ny = py - dy * e, nz = pz - dz * e, n = Math.hypot(nx, ny, nz); if (n < 1e-4) { nx = 0; ny = -dz; nz = dy; n = Math.hypot(ny, nz) || 1; } nx /= n; ny /= n; nz /= n; // n: where the elbow or knee points
    const ca = Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))), sa = Math.sqrt(1 - ca * ca), ux = dx * ca + nx * sa, uy = dy * ca + ny * sa, uz = dz * ca + nz * sa; // along the upper bone
    // bone frame: y against the bone, z on the side the lower bone folds to (arms) or away (legs)
    const yx = -ux, yy = -uy, yz = -uz; let zx = bend * nx, zy = bend * ny, zz = bend * nz; e = zx * yx + zy * yy + zz * yz; zx -= yx * e; zy -= yy * e; zz -= yz * e; n = Math.hypot(zx, zy, zz) || 1; zx /= n; zy /= n; zz /= n;
    qBasis(W, a * 4, yy * zz - yz * zy, yz * zx - yx * zz, yx * zy - yy * zx, yx, yy, yz, zx, zy, zz); qMulInv(p.q, a * 4, W, PARENT[a] * 4, W, a * 4);
    const fold = Math.PI - Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2)))); qEuler(p.q, a * 4 + 4, bend * fold, 0, 0); return fold;
  }
  // feet targets -> leg turns. Raises the heel when the leg can not reach
  solveLegs(p) {
    if (p.ik <= 0.001) return; const k = this.k;
    for (let s = 0; s < 2; s++) {
      const f = p.foot[s], a = LEG[s], L = this.L1[s] + this.L2[s], sd = SIDE[s], yaw = sd * f[4]; let pitch = f[3]; const gx = sd * f[0] * k * (0.5 + 0.5 * this.wide), gz = f[1] * k, gy = f[2] * k, X = this.X; if (p.ik < 0.999) for (let i = 0; i < 12; i++) sv[i] = p.q[a * 4 + i];
      let ax, ay, az; for (let it = 0; it < 7; it++) { const c = Math.cos(pitch), n = Math.sin(pitch), pv = (pitch > 0 ? REF.ball : -REF.heel) * k, h = this.ankle, lz = pv - pv * c + h * n, ly = pv * n + h * c; ax = gx + Math.sin(yaw) * lz; az = gz + Math.cos(yaw) * lz; ay = gy + ly; if (f[5] < 0.4 || Math.hypot(ax - X[a * 3], ay - X[a * 3 + 1], az - X[a * 3 + 2]) < L * 0.997 || pitch > 1.15) break; pitch += 0.14; }
      const pyaw = yaw * 0.8 + sd * 0.06; this.reach(p, a, ax, ay, az, Math.sin(pyaw), 0.12, Math.cos(pyaw), 1, this.L1[s], this.L2[s]);
      qMul(this.W, a * 4 + 4, this.W, a * 4, p.q, a * 4 + 4); qEuler(tq, 0, pitch, yaw, 0); qMulInv(p.q, a * 4 + 8, this.W, a * 4 + 4, tq, 0);
      if (p.ik < 0.999) for (let j = 0; j < 3; j++) qSlerp(p.q, (a + j) * 4, sv, j * 4, p.q, (a + j) * 4, p.ik);
    }
  }
  // hand target in the model frame (x own side positive) -> arm turns; needs forward() first
  solveArm(p, s, out, up, fwd, po, pu, pf) { const a = ARM[s], sd = SIDE[s]; return this.reach(p, a, sd * out, up, fwd, sd * po, pu, pf, -1, this.A1, this.A2); }
  apply(p) { // write to the real bones
    const W = this.W; this.forward(p); const B = this.bone;
    _v.set(this.X[0], this.X[1], this.X[2]).applyMatrix4(this.hipInv); this.hipBone.position.copy(_v);
    for (let j = 0; j < N; j++) { const b = B[j]; if (!b) continue; const pa = PARENT[j]; qMul(tq, 0, W, j * 4, this.toBone, j * 4); if (pa >= 0) { qMul(tq2, 0, W, pa * 4, this.toBone, pa * 4); qMul(tq2, 0, tq2, 0, this.mid, j * 4); } else { for (let i = 0; i < 4; i++) tq2[i] = this.mid[i]; } qMulInv(tq, 0, tq2, 0, tq, 0); b.quaternion.set(tq[0], tq[1], tq[2], tq[3]).normalize(); }
  }
}
const sv = new Float32Array(12);

// Remembers how far the shown pose is from the wanted one when the wanted pose suddenly changes, and lets that gap die out like a spring: no popping, momentum kept.
export class Carry {
  constructor() { const n = N * 3 + 3; this.x = new Float32Array(n); this.v = new Float32Array(n); this.last = new Float32Array(N * 4 + 3); this.lastV = new Float32Array(n); this.prev = new Float32Array(N * 4 + 3); this.tgt = new Float32Array(N * 4 + 3); this.half = 0.09; this.live = false; this.first = true; this.jump = false; }
  start(half = 0.09) { this.jump = true; this.half = half; }
  run(p, dt) {
    const { x, v, last, lastV } = this, n = N * 4, h = N * 3;
    if (this.first) { last.set(p.q); last.set(p.hip, n); lastV.fill(0); this.first = false; this.jump = false; x.fill(0); v.fill(0); }
    if (this.jump) { // gap = shown before - wanted now, speed kept but softened
      for (let j = 0; j < N; j++) { qMulInv(tq, 0, p.q, j * 4, last, j * 4); qLog(tq, 0, x, j * 3); } for (let i = 0; i < 3; i++) x[h + i] = last[n + i] - p.hip[i];
      for (let i = 0; i < h + 3; i++) v[i] = Math.max(-14, Math.min(14, lastV[i])) * 0.55; this.jump = false; this.live = true;
    }
    if (this.live) {
      const y = 0.6931 * 2 / this.half, e = Math.exp(-y * dt); let big = 0; for (let i = 0; i < h + 3; i++) { const j1 = v[i] + x[i] * y; x[i] = e * (x[i] + j1 * dt); v[i] = e * (v[i] - j1 * y * dt); big = Math.max(big, Math.abs(x[i])); }
      for (let j = 0; j < N; j++) { qExp(x, j * 3, tq, 0); qMul(p.q, j * 4, p.q, j * 4, tq, 0); } for (let i = 0; i < 3; i++) p.hip[i] += x[h + i]; if (big < 0.0015) this.live = false;
    }
    if (dt > 0) { for (let j = 0; j < N; j++) { qMulInv(tq, 0, last, j * 4, p.q, j * 4); qLog(tq, 0, tv, 0); for (let i = 0; i < 3; i++) lastV[j * 3 + i] = lastV[j * 3 + i] * 0.4 + (tv[i] / dt) * 0.6; } for (let i = 0; i < 3; i++) lastV[h + i] = lastV[h + i] * 0.4 + ((p.hip[i] - last[n + i]) / dt) * 0.6; }
    last.set(p.q); last.set(p.hip, n);
  }
}
const tv = new Float32Array(3);

// ---------- hanging parts: scarf ends, hair, coat tails. Any bone chain called scarf*, hair*, cape*, cloth*, strap* swings by itself ----------
const HANG = /^(scarf|hair|cape|cloth|coat|strap|ribbon|braid|skirt)/i, G = new THREE.Vector3(), PQ = new THREE.Quaternion(), WP = new THREE.Vector3(), TP = new THREE.Vector3(), DQ = new THREE.Quaternion();
export class Hanging {
  constructor(root) {
    this.links = []; root.updateWorldMatrix(true, true);
    root.traverse((b) => { if (!b.isBone || !HANG.test(b.name)) return; const c = b.children.find((q) => q.isBone), tip = c ? c.position.clone() : b.userData.tip ? b.userData.tip.clone() : b.position.clone().multiplyScalar(0.8); if (tip.lengthSq() < 1e-6) tip.set(0, -0.08, 0); this.links.push({ n: this.links.length * 1.3, b, rest: b.quaternion.clone(), tip, len: 1, p: new THREE.Vector3(), o: new THREE.Vector3(), stiff: b.userData.stiff ?? (/hair|coat|skirt/i.test(b.name) ? 0.42 : 0.1), ready: false }); });
  }
  run(dt, wind, t) { // position-based swing in world space, corrected to stay near the modelled shape
    if (!this.links.length || dt <= 0) return; dt = Math.min(dt, 0.034);
    for (const l of this.links) {
      const b = l.b; b.quaternion.copy(l.rest); b.updateWorldMatrix(l === this.links[0] || !HANG.test(b.parent?.name || ''), false); if (b.parent && HANG.test(b.parent.name)) b.matrixWorld.multiplyMatrices(b.parent.matrixWorld, b.matrix.compose(b.position, b.quaternion, b.scale));
      TP.copy(l.tip).applyMatrix4(b.matrixWorld); WP.setFromMatrixPosition(b.matrixWorld); const len = TP.distanceTo(WP); if (!l.ready || l.p.distanceToSquared(TP) > 4) { l.p.copy(TP); l.o.copy(TP); l.ready = true; }
      G.copy(l.p); const dr = Math.pow(0.055, dt * 1.4); l.p.x += (l.p.x - l.o.x) * dr; l.p.y += (l.p.y - l.o.y) * dr; l.p.z += (l.p.z - l.o.z) * dr; l.o.copy(G); l.p.y -= 9 * dt * dt * (1 - l.stiff);
      const fl = Math.sin(t * 3.1 + l.n) * 0.6 + Math.sin(t * 5.3 + l.n * 2) * 0.4; l.p.x += (wind.x + fl * 0.5) * dt * dt; l.p.z += (wind.z + fl * 0.4) * dt * dt; l.p.y += fl * 0.5 * dt * dt;
      const pull = 1 - Math.pow(1 - l.stiff, dt * 60 * 0.35); l.p.lerp(TP, pull); l.p.sub(WP).setLength(len).add(WP);
      b.parent.getWorldQuaternion(PQ); _v.subVectors(TP, WP).normalize(); _u.subVectors(l.p, WP).normalize(); const dot = _v.dot(_u); if (dot < -0.2) { _u.lerp(_v, 0.5).normalize(); }
      DQ.setFromUnitVectors(_v, _u); _q.copy(PQ).multiply(l.rest).premultiply(DQ); b.quaternion.copy(PQ.invert().multiply(_q)); b.matrix.compose(b.position, b.quaternion, b.scale); b.matrixWorld.multiplyMatrices(b.parent.matrixWorld, b.matrix);
    }
  }
}
