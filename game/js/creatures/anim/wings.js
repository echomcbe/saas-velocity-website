// Wings, big fins and flippers. A wing pose is given the way an animal has it: where the arm points and where the skin or feathers trail.
// The same poses therefore work for every wing the artists build, whatever shape it was modelled in.
import { Quaternion, Vector3 } from 'three';
import { TAU, clamp, lerp, smooth, damp, frame, frac } from './math.js';

const V = (x = 0, y = 0, z = 0) => new Vector3(x, y, z), u = V(), t = V(), q = new Quaternion(), qa = new Quaternion(), Z = V(0, 0, 1), up = V(0, 1, 0), SIDE = V(1, 0, 0), m = V();
// [arm x out, y up, z forward], [trailing x, y, z] for upper arm, forearm, hand
const SPREAD = [[[0.90, 0.26, -0.20], [0, -0.1, -1]], [[0.95, 0.10, 0.22], [0, -0.05, -1]], [[0.96, 0.0, -0.22], [0, -0.03, -1]]];
const FOLD = { feather: [[[0.34, -0.16, -0.92], [0.1, -1, 0.1]], [[0.20, 0.30, 0.92], [0.08, -0.95, -0.3]], [[0.10, -0.22, -0.97], [0.06, -0.96, 0.2]]], skin: [[[0.34, 0.80, -0.50], [0.1, -0.6, -0.8]], [[0.16, 0.42, -0.89], [0.12, -0.9, -0.42]], [[0.08, -0.05, -0.99], [0.10, -0.99, 0.05]]], bug: [[[0.16, 0.14, -0.98], [1, -0.12, 0.15]]] };
const HIGH = [[[0.62, 0.74, -0.25], [0, -0.2, -1]], [[0.55, 0.82, 0.12], [0.2, -0.25, -0.95]], [[0.42, 0.90, -0.10], [0.4, -0.1, -0.9]]]; // threat display: wings thrown up and open

// a dive: the whole arm folds along the body, the shape of a falling falcon; skin wings close like an umbrella
const DIVE = { feather: [[[0.42, -0.10, -0.90], [-0.2, -0.95, 0.1]], [[0.26, 0.22, 0.94], [0, -0.97, -0.25]], [[0.16, -0.12, -0.98], [-0.05, -0.98, 0.15]]], skin: [[[0.58, 0.26, -0.77], [-0.25, -0.8, -0.5]], [[0.34, 0.08, -0.94], [-0.15, -0.96, -0.2]], [[0.12, -0.04, -0.99], [0, -0.99, 0.05]]] };

export class Wings {
  constructor(an) {
    this.an = an; const R = an.rig, S = an.style; this.list = [...R.wings, ...R.flippers].map((d) => { const bug = d.b.length === 1 && d.kind === 'wing', cover = bug && /^(e|c)/.test(d.name); return { d, bug, cover, flip: d.kind === 'flipper', hind: d.kind === 'flipper' && /^b/.test(d.name), row: 0, side: d.side, skin: !S.feather && R.plan !== 'bird', rot: d.b.map(() => new Quaternion()) }; });
    const w = this.list.filter((q) => !q.flip); w.forEach((q) => { q.row = w.filter((o) => o.side === q.side && R.p[o.d.b[0]].z > R.p[q.d.b[0]].z + 1e-4).length; }); this.phase = Math.random(); this.fold = 0; this.fly = 0; this.amp = 0; this.beat = 0; this.need = 0; this.len = Math.max(0.1, ...this.list.map((q) => q.d.len)); this.down = 0;
  }
  update(dt) {
    const an = this.an, S = an.style, C = an.C; if (!this.list.length) return; const air = an.flyW, bug = this.list[0].bug, hz = S.flapHz * (1 + 0.35 * this.need) * (bug ? 1 : 1); this.fly = damp(this.fly, an.flying || an.swim > 0.5 ? 1 : 0, 6, dt);
    // how hard to beat: hover and climb need power, a fast level flight is beat, beat, glide
    this.clock = (this.clock || 0) + dt; const fast = smooth(2, 7, an.speed), burst = bug ? 1 : smooth(-0.15, 0.25, Math.sin(this.clock * TAU * 0.16 * S.tempo + 1) + 0.25); let need = an.flying ? clamp(lerp(1, burst, fast * S.glide) + clamp(an.vertical * 0.22, -1, 0.8)) : 0; if (an.gliding || an.dive > 0.3) need = 0; if (an.time - an.tookOff < 1 && an.dive < 0.3) need = 1; if (an.swim > 0.5 && !an.flying) need = 0.35 + 0.5 * smooth(0, 4, an.speed); this.need = damp(this.need || 0, need, bug ? 12 : 3.5, dt); const p0 = this.phase; this.phase += hz * dt * (an.flying || bug ? 1 : an.swim > 0.5 ? 0.42 : 0.3); this.amp = this.need;
    if (an.flying && !bug && Math.floor(this.phase) !== Math.floor(p0) && this.need > 0.3 && an.onFlap) { try { an.onFlap(this.need); } catch (e) { /* listener's problem */ } }
    const rest = an.move < 0.02 ? 0 : an.move; const wantFold = an.flying || an.swim > 0.5 ? 0 : clamp(Math.max(rest * S.foldMove, an.alert * S.foldMove * 0.55, S.foldIdle * an.settled) + C.wf - C.wo * 1.4 - C.wu); this.fold = damp(this.fold, wantFold, 7, dt);
  }
  /** Turns the three wing bones for chain w (body space). par: turn that the chest adds. */
  solve(w, acc) {
    const an = this.an, C = an.C, R = an.rig, D = an.D, d = w.d, s = w.side, S = an.style, n = d.b.length, fly = Math.max(this.fly, w.flip ? an.floatW : 0), P = an.P, open = clamp(C.wo), high = clamp(C.wu), prov = R.parent[d.b[0]];
    const f = this.fold * (w.flip ? 0 : 1), lagBase = w.row * 0.18 + (w.hind ? 0.42 : 0); let ph = this.phase - lagBase; const A = w.bug ? S.flapAmp : S.flapAmp * (w.flip ? 0.75 : 1);
    for (let i = 0; i < n; i++) {
      const b = d.b[i], par = R.parent[b]; P[b].copy(R.off[b]).applyQuaternion(D[par]).add(P[par]); const L = an.localBase(b); qa.copy(i ? w.rot[i - 1] : D[par]).multiply(L); // the approved pose, carried by the chest
      const breathe = Math.sin(an.time * S.breath * TAU - i * 0.6) * 0.018 * (1 - fly); q.setFromAxisAngle(Z, s * (breathe + (C.wr * (i ? 0.35 : 1)) + (i ? 0 : an.wingLift))); qa.premultiply(q);
      const mix = (pose, k, along = 0) => { if (k <= 0.001) return; const e = pose[Math.min(i, pose.length - 1)]; u.set(e[0][0] * s, e[0][1], e[0][2]); t.set(e[1][0] * s, e[1][1], e[1][2]); if (along) { u.applyAxisAngle(SIDE, -along); t.applyAxisAngle(SIDE, -along); } frame(q, u, t).multiply(d.F0[i]).premultiply(acc); qa.slerp(q, k); };
      if (f > 0.001) mix(w.bug ? (w.cover ? SHUT : FOLD.bug) : w.skin ? FOLD.skin : FOLD.feather, f); if (open > 0.001) mix(w.bug ? BUGOPEN : SPREAD, open); if (high > 0.001) mix(w.bug ? BUGOPEN : HIGH, high);
      if (fly > 0.001) { // the beat: the arm leads, the hand follows; the wing half closes on the way up
        const k = this.need, e = (w.bug ? BUGFLY : SPREAD)[Math.min(i, 2)]; let a, tw, sw = 0;
        if (w.bug) { a = w.cover ? 0.75 : Math.sin(ph * TAU) * A * (0.35 + 0.65 * k); tw = w.cover ? 0 : Math.cos(ph * TAU) * 0.5; } else {
          const x = frac(ph - i * 0.1), dn = 0.46, c = x < dn ? Math.cos((x / dn) * Math.PI) : -Math.cos(((x - dn) / (1 - dn)) * Math.PI), upst = x > dn ? Math.sin(((x - dn) / (1 - dn)) * Math.PI) : 0, dw = x < dn ? Math.sin((x / dn) * Math.PI) : 0; a = c * A * k * (i ? (i > 1 ? 0.95 : 0.72) : 0.62) + (w.flip ? -0.02 : [0.16, 0.06, 0.02][i]) + (1 - k) * ([0.05, 0.03, 0.07][i] + 0.022 * Math.sin(an.time * 2.3 + i * 0.7 + s * 0.8) + 0.012 * Math.sin(an.time * 5.1 + s)); sw = -upst * k * [0.1, 0.42, 0.85][i] * S.flapFold * (w.flip ? 0.5 : 1); if (i === 1) sw = -sw * 0.6; tw = (dw * 0.3 - upst * 0.42) * k * (w.flip ? 1.3 : 1); if (!i) this.down = dw; a += upst * k * S.flapFold * [0, 0.16, -0.25][i]; }
        a += an.bank * s * -0.1 + C.wb * (i ? 0.5 : 1); u.set(e[0][0] * s, e[0][1], e[0][2]); t.set(e[1][0] * s, e[1][1], e[1][2]); const back = sw + (w.flip ? (w.hind ? -0.5 : -0.25) : -an.sweep * [0.15, 0.3, 0.55][i]); q.setFromAxisAngle(up, s * -back); u.applyQuaternion(q); t.applyQuaternion(q); q.setFromAxisAngle(Z, s * a); u.applyQuaternion(q); t.applyQuaternion(q); q.setFromAxisAngle(m.copy(u).normalize(), s * tw); t.applyQuaternion(q); frame(q, u, t).multiply(d.F0[i]).premultiply(acc); qa.slerp(q, fly);
      }
      if (an.dive > 0.001 && !w.bug && !w.flip) mix(w.skin ? DIVE.skin : DIVE.feather, an.dive * 0.9, an.axisUp); // laid along the spine, which stands up in a bird
      D[b].copy(qa); w.rot[i].copy(qa);
    }
  }
}
const BUGFLY = [[[0.95, 0.12, -0.28], [0, -0.05, -1]]], BUGOPEN = [[[0.80, 0.55, -0.25], [0, -0.2, -1]]], SHUT = [[[0.10, 0.10, -0.99], [1, -0.35, 0]]];
