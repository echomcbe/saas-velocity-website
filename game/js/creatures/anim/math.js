// Rotation helpers. Everything uses game axes: x pitch (plus = nose down), y yaw (plus = towards +x), z roll.
import { Quaternion, Vector3, Matrix4, Euler } from 'three';

export const PI = Math.PI, TAU = PI * 2;
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const damp = (a, b, rate, dt) => a + (b - a) * (1 - Math.exp(-rate * dt));
export const frac = (x) => x - Math.floor(x);
export const wrap = (a) => { a = (a + PI) % TAU; if (a < 0) a += TAU; return a - PI; };
export const ease = (t) => t * t * (3 - 2 * t);

const E = new Euler(0, 0, 0, 'ZYX'), M = new Matrix4(), X = new Vector3(), Y = new Vector3(), Z = new Vector3(), Q = new Quaternion();
/** Rotation used by the artists' poses: roll * yaw * pitch. */
export function euler(out, pitch, yaw, roll) { E.set(pitch, yaw, roll, 'ZYX'); return out.setFromEuler(E); }
/** Orientation whose x axis is u and whose y axis is t made square to u. */
export function frame(out, u, t) {
  X.copy(u).normalize(); Y.copy(t).addScaledVector(X, -t.dot(X)); if (Y.lengthSq() < 1e-8) Y.set(-X.y, X.x, 0).lengthSq() < 1e-6 ? Y.set(0, 1, 0) : 0; Y.normalize(); Z.crossVectors(X, Y);
  return out.setFromRotationMatrix(M.makeBasis(X, Y, Z));
}
/** Smallest turn that takes unit vector a to unit vector b. */
export function between(out, a, b) { return out.setFromUnitVectors(a, b); }
export function yawOf(q) { return Math.atan2(2 * (q.w * q.y + q.x * q.z), 1 - 2 * (q.x * q.x + q.y * q.y)); }
/** Splits a rotation into pitch, yaw, roll as used by euler(). */
export function toEuler(q, out) { E.setFromQuaternion(q, 'ZYX'); return out.set(E.x, E.y, E.z); }
export function rotY(v, a) { const c = Math.cos(a), s = Math.sin(a), x = v.x * c + v.z * s; v.z = v.z * c - v.x * s; v.x = x; return v; }
/** Scales a rotation about its own axis. */
export function power(out, q, k) { return out.copy(ID).slerp(q, k); }
export const ID = new Quaternion();

/** A curve through [time, value] points: flat at peaks and ends, so poses hold and never overshoot by accident. */
export class Curve {
  constructor(keys) {
    const n = keys.length; this.n = n; this.t = new Float32Array(n); this.v = new Float32Array(n); this.m = new Float32Array(n);
    keys.forEach(([t, v], i) => { this.t[i] = t; this.v[i] = v; });
    for (let i = 1; i < n - 1; i++) { const a = (this.v[i] - this.v[i - 1]) / Math.max(1e-4, this.t[i] - this.t[i - 1]), b = (this.v[i + 1] - this.v[i]) / Math.max(1e-4, this.t[i + 1] - this.t[i]); this.m[i] = a * b <= 0 ? 0 : (2 * a * b) / (a + b); }
  }
  at(t) {
    const T = this.t, n = this.n; if (t <= T[0]) return this.v[0]; if (t >= T[n - 1]) return this.v[n - 1];
    let i = 0; while (t > T[i + 1]) i++; const h = T[i + 1] - T[i], u = (t - T[i]) / h, u2 = u * u, u3 = u2 * u;
    return (2 * u3 - 3 * u2 + 1) * this.v[i] + (u3 - 2 * u2 + u) * h * this.m[i] + (-2 * u3 + 3 * u2) * this.v[i + 1] + (u3 - u2) * h * this.m[i + 1];
  }
}
/** A number that follows its goal like a weight on a spring. */
export class Spring {
  constructor(freq = 3, ratio = 1, x = 0) { this.f = freq; this.z = ratio; this.x = x; this.v = 0; }
  to(goal, dt) { const w = this.f * TAU; for (let t = dt; t > 1e-5; t -= 0.011) { const h = Math.min(t, 0.011); this.v += (w * w * (goal - this.x) - 2 * this.z * w * this.v) * h; this.x += this.v * h; } return this.x; }
  kick(v) { this.v += v; return this; }
  set(x) { this.x = x; this.v = 0; return this; }
}
export const _q = Q;
