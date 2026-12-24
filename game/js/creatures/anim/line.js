// Animals that are one long line: snakes that follow their own track, and arms without bones (octopus arms, trunks).
import { Quaternion, Vector3 } from 'three';
import { TAU, clamp, lerp, smooth, damp, between, frame, wrap } from './math.js';

const V = () => new Vector3(), a = V(), b = V(), c = V(), d = V(), u = V(), q = new Quaternion(), q2 = new Quaternion(), up = new Vector3(0, 1, 0), F = V();
/** Keeps the path the front of the body has taken and lays the rest of the body along it. */
export class Snake {
  constructor(an) {
    this.an = an; const R = an.rig, S = R.snake; this.b = S; const n = S.length; this.len = S.map((i, k) => (k < n - 1 ? R.p[S[k + 1]] : R.p[R.head]).distanceTo(R.p[i])); this.total = this.len.reduce((x, y) => x + y, 0); this.u0 = S.map((i, k) => (k < n - 1 ? R.p[S[k + 1]] : R.p[R.head]).clone().sub(R.p[i]).normalize());
    // the first bone, counted from the tail, that rises off the ground for good
    this.floor = an.rig.lift > 0.3 * this.total / 10 ? null : 0; let k = n - 1; const y0 = Math.min(...S.map((i) => R.rP[i].y)), near = Math.max(0.12, 0.1 * R.top); this.y0 = y0; for (k = n - 1; k > 0; k--) if (R.rP[S[k]].y < y0 + near * 1.6) break; this.wet = !!an.afloat && R.lift <= 0.25; this.neck0 = clamp(k, 2, n - 2); this.anchor = R.lift > 0.25 || this.wet ? n - 2 : this.neck0; this.ground = R.lift <= 0.25 && !this.wet; this.neckN = n - 1 - this.anchor; this.ahead = 0; if (this.wet) for (let j = this.neck0 + 1; j <= this.anchor; j++) this.ahead += this.len[j] * 0.85; /* in the water nobody coils up on a floor: it hangs there at full length, and the wave runs from the head to the tail */
    this.trail = []; this.gap = this.total / 60; this.run = 0; this.w = this.ground ? 0 : 1; this.D = S.map(() => new Quaternion()); this.pt = V(); this.pq = V(); this.at = R.rP[S[this.anchor]].clone(); this.wave = this.total * 0.3; this.F0 = this.u0.map((x) => frame(new Quaternion(), x, up).invert()); this.neutral = S.map((i) => R.rD[i].clone());
    this.rel = S.map((i, j) => (j < n - 1 ? R.rD[S[j + 1]].clone().invert().multiply(R.rD[i]) : new Quaternion())); this.slope = S.map((i, j) => Math.asin(clamp(this.u0[j].clone().applyQuaternion(R.rD[i]).y, -1, 1))); this.going = 0; let m = 0; this.col = S.map((i, j) => (j <= this.anchor ? 0 : (m = Math.max(m, smooth(0.25, 0.8, Math.sin(this.slope[j])))))); // how much each piece belongs to the raised neck
    // for lying down: where every raised piece faces (belly side), counted on from the coil without jumps, and how tightly the coil winds
    this.face = S.map((i) => { a.set(1, 0, 0).applyQuaternion(R.rD[i]); return Math.atan2(-a.z, a.x); }); for (let j = 1; j < n; j++) this.face[j] = this.face[j - 1] + wrap(this.face[j] - this.face[j - 1]); const f0 = this.face[this.anchor], back = Math.max(0, this.anchor - 6); let l6 = 0, l = 0; for (let j = back; j < this.anchor; j++) l6 += this.len[j]; this.arc = S.map((i, j) => { if (j <= this.anchor) return 0; l += this.len[j - 1]; return l; });
    const kap = l6 > 0 ? (f0 - this.face[back]) / l6 : 0, neckL = Math.max(1e-3, l); this.spin = (Math.sign(kap) || 1) * Math.min(Math.abs(kap) * 1.1, 5.2 / neckL); this.sink = Math.asin(clamp((R.rP[S[this.anchor]].y - 0.4 * this.y0) / (neckL * 0.6), 0, 0.6));
    // raised neck when moving: lifted part leans forward, smoothly from the ground to the head
    const e = new Vector3(0, 0, 1); for (let j = 0; j < n; j++) { const t = clamp((j - this.anchor) / Math.max(1, this.neckN)); const pitch = this.ground ? lerp(0.12, 1.15, smooth(0, 0.45, t)) - 0.75 * smooth(0.6, 1, t) : 0; e.set(0, Math.sin(pitch), Math.cos(pitch)); this.neutral[j] = frame(new Quaternion(), e, up).multiply(this.F0[j]); }
  }
  /** Heading of the neck when it lies down: ahead of the body, or on round the coil (curl 0..1). */
  heading(j, t, C) { const K = this.anchor, f0 = this.face[K], end = this.face[this.b.length - 1], curl = smooth(0.35, 0.65, Math.abs(C.ny)); return lerp(lerp(f0, end, smooth(0, 0.5, t)) + C.ny * smooth(0, 0.85, t), f0 + this.spin * this.arc[j], curl); }
  /** Lays neck piece j down by C.nd: first turned to its heading, then tipped, so the belly always stays below. */
  lay(j, t, o, C) {
    const h = this.heading(j, t, C), f = this.face[j], turn = (h - f) * C.nd, y = f + turn, curl = smooth(0.35, 0.65, Math.abs(C.ny)); o.premultiply(q.setFromAxisAngle(up, turn)); u.copy(this.u0[j]).applyQuaternion(o); const sx = Math.sin(y), cz = Math.cos(y), el = Math.atan2(u.y, u.x * sx + u.z * cz), want = lerp(-this.sink * Math.sin(Math.PI * clamp(t / 0.9)), 0.1 * (1 - t), curl); b.set(cz, 0, -sx); o.premultiply(q.setFromAxisAngle(b, (el - want) * C.nd));
  }
  /** World point s metres behind the front, on the track. */
  back(s, out) { const T = this.trail, n = T.length; let left = s; for (let i = n - 1; i > 0; i--) { const g = T[i].distanceTo(T[i - 1]); if (left <= g || i === 1) return out.lerpVectors(T[i], T[i - 1], g > 1e-6 ? left / g : 0); left -= g; } return out.copy(T[0] || this.pt); }
  solve(dt) {
    const an = this.an, R = an.rig, S = this.b, n = S.length, k = an.wScale, K = this.anchor, sp = an.speedW; const front = a.set(lerp(this.at.x, 0, this.w), 0, lerp(this.at.z, R.hi.z * 0.2 + this.ahead, this.w)); an.toWorld(front); if (!this.ground) front.y = an.wp.y + this.at.y * k; else front.y = an.feet.ground(front.x, front.z, an.wp.y);
    const T = this.trail; if (an.tread) for (const p of T) { b.set(an.vm.x, 0, an.vm.z).applyQuaternion(an.wq).multiplyScalar(-k * dt); p.add(b); }
    if (!T.length || T[T.length - 1].distanceTo(front) > this.total * k * 0.8) { T.length = 0; for (let i = 70; i >= 0; i--) { b.set(0, 0, -i * this.gap).applyQuaternion(an.wq).multiplyScalar(k); T.push(front.clone().add(b)); } }
    const last = T[T.length - 1], pre = T[T.length - 2], moved = last.distanceTo(front); this.run += (pre ? front.distanceTo(this._f || front) : 0) / k; (this._f ||= V()).copy(front); if (pre && pre.distanceTo(front) < this.gap * k) last.copy(front); else { if (T.length > 90) { const o = T.shift(); o.copy(front); T.push(o); } else T.push(front.clone()); }
    if (!this.ground) { // it drifts back a little: the way gets shorter in front and longer at the tail, it does not fold
      while (T.length > 12) { const q1 = T[T.length - 2], q0 = T[T.length - 3]; if ((front.x - q1.x) * (q1.x - q0.x) + (front.y - q1.y) * (q1.y - q0.y) + (front.z - q1.z) * (q1.z - q0.z) >= 0) break; T.splice(T.length - 2, 1); } while (T.length < 72) T.unshift(T[0].clone().multiplyScalar(2).sub(T[1]));
      // in water and air the way behind the head goes slack like a rope: it sinks to one height and straightens, so nobody hangs from a kink after rising or sinking on the spot
      const r = 1 - Math.exp(-(this.wet ? 1.7 : 0.6) * (1 - 0.75 * smooth(0.1, 1, sp)) * dt), was = (this.ol ||= V()).copy(T[T.length - 2]), old = (this.o2 ||= V()), L = this.gap * k, g = (this.sg ||= V()), e = (this.dr ||= V()).set(0, 0, -1).applyQuaternion(an.wq); e.y = 0; if (e.lengthSq() > 1e-6) e.normalize(); const back = (this.bk ||= V()).copy(e);
      for (let i = T.length - 2; i >= 0; i--) { if (i < T.length - 2) { old.copy(T[i]); g.subVectors(old, was); was.copy(old); g.multiplyScalar(1 - r).addScaledVector(e, L * r); T[i].copy(T[i + 1]).add(g); } else g.subVectors(T[i], T[i + 1]); g.y = 0; if (g.lengthSq() > (0.3 * L) ** 2) e.copy(g).normalize().addScaledVector(back, 0.25).normalize(); }
    }
    const wet = this.wet, free = !this.ground; const goal = free || sp > (this.going ? 0.12 : 0.3) ? 1 : 0; this.going = goal; /* acting on the spot it stays coiled */ this.w = damp(this.w, goal, goal ? 3.2 : 1.1, dt); const w = this.w, amp = (free ? 0.1 : 0.115) * this.wave * (wet ? Math.max(0.9, an.style.sway) : an.style.sway) * (free ? (wet ? 1.5 - 0.3 * smooth(0.1, 1.2, sp) : 1) : smooth(0.05, 1, sp) * 0.5 + 0.5), kn = TAU / this.wave, idle = !free ? 0 : an.time * an.style.tempo * 1.5;
    // from the front backwards: every bone reaches for its place on the waving track
    const pos = c.copy(front), lat = V2, D = this.D; let s = 0; if (w > 0.001) {
      for (let j = K; j >= 0; j--) { s += this.len[j] * 0.97; this.back(s * k, b); this.back(Math.max(0, s - this.gap) * k, d); lat.subVectors(d, b); lat.y = 0; if (lat.lengthSq() < 1e-8) lat.set(0, 0, 1).applyQuaternion(an.wq); lat.normalize(); const near = smooth(0, this.total * 0.22, s), wv = Math.sin((this.run - s) * kn + idle) * amp * near * k * (1 + 0.35 * smooth(0.5, 1, s / this.total)); b.x += lat.z * wv; b.z -= lat.x * wv; if (free) b.y += Math.sin((this.run - s) * kn * 0.7 + idle * 0.8 + 1) * amp * near * k * 0.7; else b.y = lerp(b.y, an.feet.ground(b.x, b.z, b.y), 0.6);
        u.subVectors(pos, b); if (u.lengthSq() < 1e-8) u.copy(lat); u.normalize(); pos.addScaledVector(u, -this.len[j] * k); q.copy(an.Wq).invert(); u.applyQuaternion(q); frame(D[j], u, up).multiply(this.F0[j]); }
    }
    const DD = an.D, C = an.C, i0 = S[0], breath = Math.sin(an.time * an.style.breath * TAU);
    // Coil to crawl and back is blended joint by joint from the front, so the coil really unrolls; the slope of every piece is kept, so it stays on the ground.
    if (w <= 0.001) for (let j = 0; j <= K; j++) DD[S[j]].copy(R.rD[S[j]]); else if (w >= 0.999) for (let j = 0; j <= K; j++) DD[S[j]].copy(D[j]); else for (let j = K; j >= 0; j--) {
      const o = DD[S[j]]; if (j === K) o.copy(R.rD[S[j]]).slerp(D[j], w); else { q.copy(D[j + 1]).invert().multiply(D[j]); q2.copy(this.rel[j]).slerp(q, w); o.copy(DD[S[j + 1]]).multiply(q2).normalize(); }
      u.copy(this.u0[j]).applyQuaternion(D[j]); const e1 = Math.asin(clamp(u.y, -1, 1)); u.copy(this.u0[j]).applyQuaternion(o); const e = Math.asin(clamp(u.y, -1, 1)), want = lerp(this.slope[j], e1, w); b.set(-u.z, 0, u.x); if (b.lengthSq() > 1e-6) o.premultiply(q.setFromAxisAngle(b.normalize(), want - e));
    }
    for (let j = K + 1; j < n; j++) { const i = S[j]; DD[i].copy(R.rD[i]).slerp(this.neutral[j], w); if (!wet) an.lineAdd(i, (j - K) / this.neckN, j, breath); }
    if (wet) { const N = this.neck0, m = n - 1 - N; this.hold ||= V(); b.set(0, 0, 0); for (let j = N; j < K; j++) b.sub(d.copy(R.off[S[j + 1]]).applyQuaternion(DD[S[j]])); this.hold.copy(b); for (let j = N + 1; j < n; j++) an.lineAdd(S[j], (j - N) / m, j, breath); } // the neck acts, the body behind it stays on its way
    // hold the front of the coil where it belongs
    const P = an.P; P[0].copy(R.off[0]); DD[0].identity(); P[i0].copy(R.off[i0]).add(P[0]); for (let j = 1; j < n; j++) { const i = S[j], p = S[j - 1]; P[i].copy(R.off[i]).applyQuaternion(DD[p]).add(P[p]); }
    const y = lerp(R.rP[S[K]].y, this.ground ? this.y0 : this.at.y, w); an.toModel(front, a); a.y = this.ground ? lerp(y, y + a.y, w) : y + C.y * 0.3; an.gInv(a); if (wet) b.copy(a).add(this.hold).sub(P[S[this.neck0]]); else b.copy(a).sub(P[S[K]]); P[0].add(b); for (let j = 0; j < n; j++) P[S[j]].add(b);
  }
}
const V2 = V();

/** Bends a soft arm so that its tip reaches a point, keeping its natural curl. pts: joints in body space (first fixed), len: lengths. */
export function reach(pts, len, target, turns = 5) {
  const n = pts.length; a.copy(pts[0]); for (let t = 0; t < turns; t++) { pts[n - 1].copy(target); for (let i = n - 2; i >= 0; i--) { b.subVectors(pts[i], pts[i + 1]).setLength(len[i]); pts[i].copy(pts[i + 1]).add(b); } pts[0].copy(a); for (let i = 1; i < n; i++) { b.subVectors(pts[i], pts[i - 1]).setLength(len[i - 1]); pts[i].copy(pts[i - 1]).add(b); } }
}
/** Octopus arms: each one curls forward, takes hold, pulls and lets go, one after the other; in water they stream behind. */
export class Arms {
  constructor(an) { this.an = an; const R = an.rig; this.list = R.tentacles.map((c, i) => { const e = c.b.map((q) => R.p[q]).concat([c.tip]), l = e.slice(1).map((x, j) => x.distanceTo(e[j])); return { c, l, pts: e.map((x) => x.clone()), ph: (i * 0.382) % 1, tip: V(), w: V(), ready: false, u0: l.map((_, j) => e[j + 1].clone().sub(e[j]).normalize()) }; }); this.phase = 0; }
  update(dt) { const an = this.an; this.phase += dt * (0.12 + 0.55 * clamp(an.speed / 3)) * an.style.tempo; }
  solve(t, dt) {
    const an = this.an, R = an.rig, D = an.D, P = an.P, c = t.c, b0 = c.b, n = b0.length, par = R.parent[b0[0]], s = c.side, swim = Math.max(an.swim, an.air0, an.floatW), sp = clamp(an.speed / 4), C = an.C; P[b0[0]].copy(R.off[b0[0]]).applyQuaternion(D[par]).add(P[par]); const ph = (this.phase + t.ph) % 1;
    for (let j = 0; j < n; j++) { // free wave down the arm
      const i = b0[j], pr = R.parent[i]; if (j) P[i].copy(R.off[i]).applyQuaternion(D[pr]).add(P[pr]); D[i].copy(D[pr]).multiply(an.localBase(i)); const f = (j + 1) / n, w = an.time * an.style.tempo * 1.7 - j * 0.55 + t.ph * TAU; const am = 0.05 + 0.10 * f + 0.05 * sp; an.turnBy(D[i], Math.cos(w) * am + C.tp * 0.12 * f - sp * swim * 0.14, Math.sin(w * 0.8 + 1) * am * 1.1 + s * C.wo * 0.12, Math.sin(w * 0.6) * am * 0.4 + s * (C.wo - 0.4 * C.tc) * 0.16);
    }
    if (swim < 0.5 && c.low < 0.2 * R.H) { // reach, hold, pull
      const pts = t.pts, last = b0[n - 1]; for (let j = 0; j < n; j++) pts[j].copy(P[b0[j]]); pts[n].copy(c.tip).sub(R.p[last]).applyQuaternion(D[last]).add(P[last]); const home = a1.copy(c.tip).sub(R.p[par]).applyQuaternion(an.acc[par]).add(P[par]); an.gMul(home); home.y = 0.02; const mv = an.move;
      if (ph < 0.62) { if (!t.hold) { t.hold = true; an.toWorld(t.w.copy(home).setZ(home.z + 0.3 * c.len * mv)); t.w.y = an.feet.ground(t.w.x, t.w.z, an.wp.y) + 0.02 * R.H; } an.toModel(t.w, t.tip); if (t.tip.distanceTo(home) > 0.8 * c.len) t.hold = false; } else { t.hold = false; const e = (ph - 0.62) / 0.38; b.copy(home); b.z += 0.3 * c.len * mv; b.y += Math.sin(e * Math.PI) * (0.1 + 0.25 * mv) * c.len; t.tip.lerp(b, 1 - Math.exp(-9 * dt)); }
      if (!t.ready) { t.tip.copy(home); t.ready = true; } b1.copy(t.tip); an.gInv(b1); reach(pts, t.l, b1); for (let j = 0; j < n; j++) { const i = b0[j]; F.copy(t.u0[j]).applyQuaternion(D[i]); u.subVectors(pts[j + 1], pts[j]).normalize(); between(q, F, u); D[i].premultiply(q); P[i].copy(pts[j]); }
    } else t.ready = false;
  }
}
const a1 = V(), b1 = V();
