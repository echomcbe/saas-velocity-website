// Follow-through. Loose parts (tails, ears, trains, manes, long necks, fin tips) hang on little springs in the world,
// so they drag, swing past and settle by themselves whenever the body moves.
import { Quaternion, Vector3 } from 'three';
import { clamp, between } from './math.js';

const a = new Vector3(), b = new Vector3(), c = new Vector3(), q = new Quaternion();
export class Springs {
  constructor(an) { this.an = an; this.n = an.rig.n; this.by = new Array(this.n).fill(null); this.reset = true; }
  /** Makes bone i springy. tip: point (built space) at the far end; hz: how stiff; ratio: 1 = no swing; max: largest bend in radians; drag 0..1: how much it trails behind when moving. */
  add(i, tip, { hz = 2.2, ratio = 0.45, max = 0.5, drag = 0.1, fall = 0 } = {}) { hz /= this.an.style?.slack || 1; /* long ones swing slowly */ const r = tip.clone().sub(this.an.rig.p[i]); if (r.length() < 0.01) r.set(0, 0, -0.05); this.by[i] = { r, len: r.length(), p: new Vector3(), v: new Vector3(), last: new Vector3(), k: (hz * 6.283) ** 2, c: 2 * ratio * hz * 6.283, max, drag, fall, dir: new Vector3() }; }
  /** Adjusts D[i] (body space). */
  apply(i, dt) {
    const s = this.by[i], an = this.an, D = an.D[i], k = an.wScale; a.copy(s.r).applyQuaternion(D).add(an.P[i]); an.bodyToWorld(a); // where the far end wants to be
    if (this.shift && !this.reset) { s.p.add(this.shift); s.last.add(this.shift); }
    if (this.reset || a.distanceToSquared(s.p) > (s.len * k * 4 + 1) ** 2) { s.p.copy(a); s.v.set(0, 0, 0); s.last.copy(a); return; }
    const h0 = Math.min(dt, 0.05), n = Math.ceil(h0 / 0.0125), h = h0 / n, ix = ((a.x - s.last.x) / dt) * (1 - s.drag), iy = ((a.y - s.last.y) / dt) * (1 - s.drag), iz = ((a.z - s.last.z) / dt) * (1 - s.drag);
    for (let j = 1; j <= n; j++) { const f = j / n; c.lerpVectors(s.last, a, f); s.v.x += (s.k * (c.x - s.p.x) - s.c * (s.v.x - ix)) * h; s.v.y += (s.k * (c.y - s.p.y) - s.c * (s.v.y - iy) - s.fall * 9.8) * h; s.v.z += (s.k * (c.z - s.p.z) - s.c * (s.v.z - iz)) * h; s.p.addScaledVector(s.v, h); }
    s.last.copy(a); b.copy(an.P[i]); an.bodyToWorld(b); c.subVectors(s.p, b); const l = c.length(); if (l < 1e-5) return; c.multiplyScalar(1 / l); a.sub(b).normalize(); const ang = Math.acos(clamp(a.dot(c), -1, 1)); if (ang < 1e-4) return; if (ang > s.max) { const soft = s.max * (2 - s.max / ang); c.lerpVectors(a, c, clamp(Math.min(soft, s.max * 1.25) / ang)).normalize(); s.v.multiplyScalar(0.9); }
    s.p.copy(b).addScaledVector(c, s.len * k); s.v.addScaledVector(c, -s.v.dot(c) * 0.5); q.copy(an.Wq).invert(); a.applyQuaternion(q); c.applyQuaternion(q); between(q, a, c); D.premultiply(q);
  }
}
