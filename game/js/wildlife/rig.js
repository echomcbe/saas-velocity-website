// A tiny skeleton: each bone has a turn (pitch rx, yaw ry, roll rz), a shift and a scale. solve() writes one 3x4 matrix per bone, ready for the GPU.
export class Rig {
  constructor(bones) {
    const n = (this.n = bones.length); this.names = {}; bones.forEach((b, i) => (this.names[b.name] = i)); this.parent = Int16Array.from(bones, (b) => b.parent); this.rest = new Float32Array(n * 3); bones.forEach((b, i) => this.rest.set(b.at, i * 3));
    this.off = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) this.off[i * 3 + k] = this.rest[i * 3 + k] - (this.parent[i] >= 0 ? this.rest[this.parent[i] * 3 + k] : 0);
  }
}
/** Pose of one animal. rx ry rz tx ty tz s sy per bone; `world` holds bone frames in the animal's own space, `skin` what the GPU needs. */
export class Pose {
  constructor(rig) { this.rig = rig; const n = rig.n; this.rx = new Float32Array(n); this.ry = new Float32Array(n); this.rz = new Float32Array(n); this.tx = new Float32Array(n); this.ty = new Float32Array(n); this.tz = new Float32Array(n); this.s = new Float32Array(n).fill(1); this.sy = new Float32Array(n).fill(1); this.world = new Float32Array(n * 12); this.skin = new Float32Array(n * 12); }
  reset() { this.rx.fill(0); this.ry.fill(0); this.rz.fill(0); this.tx.fill(0); this.ty.fill(0); this.tz.fill(0); this.s.fill(1); this.sy.fill(1); }
  solve(from = 0) { for (let i = from; i < this.rig.n; i++) this.one(i); const { rig, world: w, skin: k } = this, R = rig.rest; for (let i = 0, o = 0, r = 0; i < rig.n; i++, o += 12, r += 3) for (let a = 0; a < 12; a += 4) { const b = o + a; k[b] = w[b]; k[b + 1] = w[b + 1]; k[b + 2] = w[b + 2]; k[b + 3] = w[b + 3] - w[b] * R[r] - w[b + 1] * R[r + 1] - w[b + 2] * R[r + 2]; } }
  one(i) { // frame of one bone from its parent's
    const w = this.world, O = this.rig.off, p = this.rig.parent[i], o = i * 12, a = Math.cos(this.rx[i]), b = Math.sin(this.rx[i]), c = Math.cos(this.ry[i]), d = Math.sin(this.ry[i]), e = Math.cos(this.rz[i]), f = Math.sin(this.rz[i]), s = this.s[i], t = s * this.sy[i];
    const m0 = (c * e + d * b * f) * s, m1 = (-c * f + d * b * e) * t, m2 = d * a * s, m4 = a * f * s, m5 = a * e * t, m6 = -b * s, m8 = (-d * e + c * b * f) * s, m9 = (d * f + c * b * e) * t, m10 = c * a * s, x = O[i * 3] + this.tx[i], y = O[i * 3 + 1] + this.ty[i], z = O[i * 3 + 2] + this.tz[i];
    if (p < 0) { w[o] = m0; w[o + 1] = m1; w[o + 2] = m2; w[o + 3] = x; w[o + 4] = m4; w[o + 5] = m5; w[o + 6] = m6; w[o + 7] = y; w[o + 8] = m8; w[o + 9] = m9; w[o + 10] = m10; w[o + 11] = z; return; }
    const q = p * 12; for (let r = 0; r < 12; r += 4) { const A = w[q + r], B = w[q + r + 1], C = w[q + r + 2]; w[o + r] = A * m0 + B * m4 + C * m8; w[o + r + 1] = A * m1 + B * m5 + C * m9; w[o + r + 2] = A * m2 + B * m6 + C * m10; w[o + r + 3] = A * x + B * y + C * z + w[q + r + 3]; }
  }
  /** Three-part leg (or two when c < 0) reaching for a point (x, y, z in the animal's space). bend = +1 knee forward, -1 knee back; foot = turn of the last part. */
  leg(a, b, c, x, y, z, bend, foot) {
    const w = this.world, rig = this.rig, O = rig.off, p = rig.parent[a], q = p * 12; this.rx[a] = this.ry[a] = this.rz[a] = 0;
    // target in the frame of the parent, relative to the hip
    let X = x - w[q + 3], Y = y - w[q + 7], Z = z - w[q + 11]; const u = 1 / (w[q] * w[q] + w[q + 4] * w[q + 4] + w[q + 8] * w[q + 8]); let lx = (w[q] * X + w[q + 4] * Y + w[q + 8] * Z) * u - O[a * 3] - this.tx[a], ly = (w[q + 1] * X + w[q + 5] * Y + w[q + 9] * Z) * u - O[a * 3 + 1] - this.ty[a], lz = (w[q + 2] * X + w[q + 6] * Y + w[q + 10] * Z) * u - O[a * 3 + 2] - this.tz[a];
    foot -= Math.atan2(-w[q + 6], Math.hypot(w[q + 2], w[q + 10])); const side = O[b * 3] + (c >= 0 ? O[c * 3] : 0); const fy = c >= 0 ? this.toe[a * 2] : 0, fz = c >= 0 ? this.toe[a * 2 + 1] : 0; if (c >= 0) { const cf = Math.cos(foot), sf = Math.sin(foot); ly -= fy * cf - fz * sf; lz -= fy * sf + fz * cf; }
    const ay = O[b * 3 + 1], az = O[b * 3 + 2], ey = c >= 0 ? O[c * 3 + 1] : this.toe[a * 2], ez = c >= 0 ? O[c * 3 + 2] : this.toe[a * 2 + 1], L1 = Math.hypot(ay, az), L2 = Math.hypot(ey, ez), h = -ly; let D = Math.hypot(h, lz), tilt = (lx - side) / Math.max(D, (L1 + L2) * 0.4); tilt = tilt > 0.7 ? 0.7 : tilt < -0.7 ? -0.7 : tilt; const M = (L1 + L2) * 0.999, m = Math.abs(L1 - L2) * 1.02 + 1e-4; D = D > M ? M : D < m ? m : D;
    const dir = Math.atan2(lz, h), c1 = (L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), A1 = Math.acos(c1 > 1 ? 1 : c1 < -1 ? -1 : c1), t1 = dir + bend * A1, kz = Math.sin(t1) * L1, ky = Math.cos(t1) * L1, t2 = Math.atan2(Math.sin(dir) * D - kz, Math.cos(dir) * D - ky); // angles from straight down, forward is positive
    const r1 = Math.atan2(az, -ay), r2 = Math.atan2(ez, -ey), A = -(t1 - r1), B = -(t2 - r2) - A; this.rx[a] = A; this.rz[a] = 0; this.rx[b] = B; if (c >= 0) this.rx[c] = foot - A - B; this.rz[a] = tilt * 0.9; this.one(a); this.one(b); if (c >= 0) this.one(c);
  }
  /** Tells the solver where the toes are, seen from the last joint: {boneA: [y, z]} */
  set toes(t) { this.toe = new Float32Array(this.rig.n * 2); for (const k in t) this.toe.set(t[k], this.rig.names[k] * 2); }
  at(i, out, dx = 0, dy = 0, dz = 0) { const w = this.world, o = i * 12; out[0] = w[o + 3] + w[o] * dx + w[o + 1] * dy + w[o + 2] * dz; out[1] = w[o + 7] + w[o + 4] * dx + w[o + 5] * dy + w[o + 6] * dz; out[2] = w[o + 11] + w[o + 8] * dx + w[o + 9] * dy + w[o + 10] * dz; return out; }
}
