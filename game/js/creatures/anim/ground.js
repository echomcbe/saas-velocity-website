// The ground is solid. Whatever the acting asks for, nothing may sink into the floor: a body that lies down is held up by what touches,
// necks, tails, wings and skirts are laid along the ground joint by joint, and a raised paw never passes through it.
import { Quaternion, Vector3 } from 'three';
import { clamp, lerp } from './math.js';

const V = () => new Vector3(), a = V(), b = V(), c = V(), h = V(), pv = V(), q = new Quaternion();
const DIRS = []; for (let x = -1; x < 2; x++) for (let y = -1; y < 2; y++) for (let z = -1; z < 2; z++) if (x || y || z) DIRS.push(new Vector3(x, y, z).normalize());

export class Ground {
  constructor(an) {
    this.an = an; const R = an.rig, n = R.n; this.up = 0; this.g0 = 0; this.gk = 0; this.eps = 0.004 * R.H;
    // the outermost skin points of every bone, seen from its joint
    this.ext = R.p.map((p, i) => { const l = R.of[i]; if (l.length < 3) return []; const out = new Set(); for (const d of DIRS) { let best = -1e9, k = -1; for (const o of l) { const v = R.pts[o * 3] * d.x + R.pts[o * 3 + 1] * d.y + R.pts[o * 3 + 2] * d.z; if (v > best) { best = v; k = o; } } out.add(k); } return [...out].map((o) => new Vector3(R.pts[o * 3], R.pts[o * 3 + 1], R.pts[o * 3 + 2]).sub(p)); });
    this.rad = this.ext.map((l) => l.reduce((m, e) => Math.max(m, e.length()), 0)); this.sub = R.p.map((_, i) => { const l = [i]; for (let k = 0; k < l.length; k++) l.push(...R.kids[l[k]]); return l; });
    const neck = R.snake.length > 6 ? R.snake.slice(an.snake ? an.snake.anchor + 1 : 0) : R.neck, skip = new Set([...R.tail, ...R.neck, R.head, R.jaw, ...(R.snake.length > 6 ? R.snake : [])]);
    this.core = []; for (let i = 0; i < n; i++) if (R.role[i] === 'core' && !skip.has(i) && this.ext[i].length) this.core.push(i);
    this.chains = []; const add = (l, face) => { const J = l.filter((i) => i >= 0); if (J.length) this.chains.push({ J, face, dir: J.map((i, k) => this._dir(i, J[k + 1])), out: J.map((i) => { const o = V().subVectors(R.p[i], R.p[R.hips >= 0 ? R.hips : 0]); o.y = 0; return o.lengthSq() > 1e-6 ? o.normalize().multiplyScalar(0.12) : o; }) }); };
    if (R.head >= 0) add(neck.concat([R.head]), [R.head, R.jaw].filter((i) => i >= 0)); add(R.tail); if (R.tail.length) this.chains[this.chains.length - 1].fan = true; for (const k of R.chains) if (!/leg|flipper|tentacle/.test(k.kind)) add(k.b);
    if (R.head >= 0) { const m = V().copy(R.mouth).sub(R.p[R.head]), l = m.lengthSq(); for (const e of this.ext[R.head]) if (e.dot(m) <= 0.2 * l) e.multiplyScalar(0.62); this.rad[R.head] = this.ext[R.head].reduce((x, e) => Math.max(x, e.length()), 0); } // the muzzle counts in full; a mane or a crest may sink into the grass a little
    this.slides = []; for (const k of this.chains) if (k.J.length === 1 && !k.face) { const i = k.J[0], mid = V(); for (const e of this.ext[i]) mid.add(e); if (this.ext[i].length && mid.length() / this.ext[i].length < 0.35 * this.rad[i]) k.slide = { i, off: V(), on: false }; if (k.slide) this.slides.push(k.slide); } // hoops and discs turn about their middle: they are pushed up, not tilted
    for (const d of R.legs) { const e = d.b[d.b.length - 1]; d.paw = this.ext[e].map((x) => x.clone().add(R.p[e]).sub(d.F)); }
  }
  _dir(i, next) { const R = this.an.rig, o = V(); if (next !== undefined) return o.copy(R.p[next]).sub(R.p[i]); if (i === R.head) return o.copy(R.mouth).sub(R.p[i]); for (const e of this.ext[i]) o.add(e); return o; }
  /** Height of the floor under a point of the body (model space), from one look ahead and one behind. Measured from the body's own plane, so an owner that already tilts it is not doubled. */
  at(z) { return this.g0 + this.gk * z; }
  look() {
    const an = this.an, R = an.rig, z1 = Math.max(0.1, R.hi.z * 0.8), z0 = Math.min(-0.1, R.lo.z * 0.8), y = (z) => { an.toWorld(a.set(0, 0, z)); return clamp((an.ground ? an.feet.ground(a.x, a.z, an.wp.y) - a.y : 0) / an.wScale, -0.4 * R.H, 0.4 * R.H); }, y1 = y(z1), y0 = y(z0); this.gk = (y1 - y0) / (z1 - z0); this.g0 = y1 - this.gk * z1;
  }
  /** Lifts a carried foot (T: place of the sole, foot: its turn, body space) until its lowest claw is clear. k 0..1 */
  paw(T, foot, d, k) {
    const an = this.an; let low = 0; for (const e of d.paw) { a.copy(e).applyQuaternion(foot).applyQuaternion(an.Gq); if (a.y < low) low = a.y; } a.copy(T); an.gMul(a); const need = this.at(a.z) - a.y - low; if (need > 0) T.add(a.set(0, need * k, 0).applyQuaternion(an.GqI));
  }
  run() {
    const an = this.an, P = an.P, D = an.D; this.on = !(an.lite || an.floats || an.flying || an.feet.air > 0.25 || an.swim > 0.3); if (!this.on) { this.up *= 0.8; for (const s of this.slides) s.off.multiplyScalar(0.8); return; }
    let low = 1e9; for (const i of this.core) for (const e of this.ext[i]) { a.copy(e).applyQuaternion(D[i]).add(P[i]); an.gMul(a); const y = a.y - this.at(a.z); if (y < low) low = y; } if (low < 1e8) this.up = clamp(this.up - low - 2 * this.eps, 0, 0.7 * an.rig.H);
    for (const k of this.chains) { const m = k.J.length; if (k.slide) { this._slide(k.slide); continue; } for (let j = 0; j < m; j++) { const i = k.J[j]; pv.copy(P[i]); an.gMul(pv); let reach = this.rad[i]; if (k.face && j < m - 1) reach = Math.max(reach, a.subVectors(P[k.J[m - 1]], P[i]).length() + this.rad[k.J[m - 1]]); if (pv.y - reach > this.at(pv.z) + Math.abs(this.gk) * reach) continue; this._joint(k, j, i, m); } }
  }
  _slide(s) { const an = this.an; let need = 0; for (const e of this.ext[s.i]) { a.copy(e).applyQuaternion(an.D[s.i]).add(an.P[s.i]); an.gMul(a); need = Math.max(need, this.at(a.z) + this.eps - a.y); } s.off.set(0, need, 0).applyQuaternion(an.GqI); }
  /** Pushed-up hoops: their place is written straight to the bone. */
  write(B) { const an = this.an, R = an.rig; for (const s of this.slides) { const on = s.off.lengthSq() > 1e-8; if (!on && !s.on) continue; s.on = on; const p = R.parent[s.i], k = B[p].scale.x || 1; B[s.i].position.copy(R.off[s.i]).add(a.copy(s.off).applyQuaternion(q.copy(an.D[p]).invert())).multiplyScalar(1 / k); } }
  _joint(k, j, i, m) {
    const an = this.an, P = an.P, D = an.D; h.copy(k.dir[j]).applyQuaternion(D[i]).applyQuaternion(an.Gq); const l = h.length() || 1; h.addScaledVector(c.copy(k.out[j]).applyQuaternion(an.Gq), l); h.y = 0; if (h.lengthSq() < 1e-8) return; h.normalize();
    let th = this._need(i); if (k.face && j < m - 1 && m < 9) { let t = 0; for (const f of k.face) t = Math.max(t, this._need(f)); th = Math.max(th, t / (m - 1 - j)); } else { if (k.face && j === m - 1) for (const f of k.face) if (f !== i) th = Math.max(th, this._need(f)); if (m > 2 && j < m - 1) th = Math.max(th, this._need(k.J[j + 1])); }
    if (th > 2e-3) this._turn(i, Math.min(th, k.face ? 0.7 : 1.2));
    if (j === 0 && k.fan && this.rad[i] > 0.25 * an.rig.H) { let lo = -0.03 * this.rad[i], side = 0; b.set(h.z, 0, -h.x); for (const e of this.ext[i]) { a.copy(e).applyQuaternion(D[i]).add(P[i]); an.gMul(a); const y = a.y - this.at(a.z); if (y < lo) { lo = y; side = (a.x - pv.x) * b.x + (a.z - pv.z) * b.z; } } if (side) { h.copy(b).multiplyScalar(Math.sign(side)); th = this._need(i); if (th > 2e-3) this._turn(i, Math.min(th, 1.4)); } } // a wide fan on its edge rolls flat
  }
  /** Turns joint i and all that hangs on it upwards along h. */
  _turn(i, th) { const an = this.an, P = an.P, D = an.D; a.set(-h.z, 0, h.x).applyQuaternion(an.GqI); q.setFromAxisAngle(a, th); c.copy(P[i]); for (const s of this.sub[i]) { D[s].premultiply(q); if (s !== i) P[s].sub(c).applyQuaternion(q).add(c); } }
  /** How far the joint at pv has to turn upwards so that bone i clears the floor. */
  _need(i) {
    const an = this.an; let th = 0; for (const e of this.ext[i]) { a.copy(e).applyQuaternion(an.D[i]).add(an.P[i]); an.gMul(a); const want = this.at(a.z) + this.eps - pv.y, y = a.y - pv.y; if (y >= want) continue; const f = (a.x - pv.x) * h.x + (a.z - pv.z) * h.z; if (f <= 0.12 * this.rad[i]) continue; const r = Math.hypot(f, y), t = Math.asin(clamp(want / r, -1, 1)) - Math.atan2(y, f); if (t > th) th = t; } return th;
  }
}
