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
    this.an = an; const R = an.rig, S = an.style; this.list = [...R.wings, ...R.flippers].map((d) => { const bug = d.b.length === 1 && d.kind === 'wing', cover = bug && /^(e|c)/.test(d.name); return { d, bug, cover, flip: d.kind === 'flipper', hind: d.kind === 'flipper' && /^b/.test(d.name), blade: !!S.stiff && d.kind === 'wing', shut: !!d.shut, hum: bug && !cover && S.feather, lag: 0, was: 0, row: 0, side: d.side, skin: S.leather, rot: d.b.map(() => new Quaternion()) }; });
    const w = this.list.filter((q) => !q.flip); w.forEach((q) => { q.row = w.filter((o) => o.side === q.side && R.p[o.d.b[0]].z > R.p[q.d.b[0]].z + 1e-4).length; }); this.phase = Math.random(); this.fold = 0; this.fly = 0; this.amp = 0; this.beat = 0; this.need = 0; this.len = Math.max(0.1, ...this.list.map((q) => q.d.len)); this.down = 0;
    this.aloft = R.plan === 'float' && w.length > 0; // no legs and wings: it lives in the air and never stops beating
  }
  update(dt) {
    const an = this.an, S = an.style, C = an.C; if (!this.list.length) return; const bug = this.list[0].bug, hz = S.flapHz * (1 + 0.35 * this.need), up = an.flying || (an.floats && (this.aloft || an.loco.flying) && C.dn < 0.4); this.fly = an.first ? +up : damp(this.fly, up || an.swim > 0.5 ? 1 : 0, 6, dt);
    // how hard to beat: hover and climb need power, a fast level flight is beat, beat, glide
    this.clock = (this.clock || 0) + dt; const fast = smooth(2, 7, an.speed), burst = bug ? 1 : smooth(-0.15, 0.25, Math.sin(this.clock * TAU * 0.16 * S.tempo + 1) + 0.25); let need = up ? clamp(lerp(1, burst, fast * S.glide) + clamp(an.vertical * 0.22, -1, 0.8)) : 0; if ((an.gliding && !(this.aloft && S.glide < 0.2)) || an.dive > 0.3) need = 0; if (an.time - an.tookOff < 1 && an.dive < 0.3) need = 1; if (an.swim > 0.5 && !up) need = 0.35 + 0.5 * smooth(0, 4, an.speed); this.need = damp(this.need || 0, need, bug ? 12 : 3.5, dt); const p0 = this.phase; this.phase += Math.min(0.38, hz * dt * (up || bug ? 1 : an.swim > 0.5 ? 0.42 : 0.3)); /* never so fast that the beat seems to stand still */ this.amp = this.need;
    if (an.flying && !bug && Math.floor(this.phase) !== Math.floor(p0) && this.need > 0.3 && an.onFlap) { try { an.onFlap(this.need); } catch (e) { /* listener's problem */ } }
    const rest = an.move < 0.02 ? 0 : an.move; const wantFold = up || an.swim > 0.5 ? 0 : clamp(Math.max(rest * S.foldMove, an.alert * S.foldMove * 0.55, S.foldIdle * an.settled) + C.wf - C.wo * 1.4 - C.wu); this.fold = damp(this.fold, wantFold, 7, dt);
  }
  /** Turns the three wing bones for chain w (body space). par: turn that the chest adds. */
  solve(w, acc) {
    if (w.blade) return this._blade(w, acc); if (w.hum) return this._hum(w, acc);
    const an = this.an, C = an.C, R = an.rig, D = an.D, d = w.d, s = w.side, S = an.style, n = d.b.length, limp = w.flip && an.playing === 'faint' ? smooth(0.6, 1.2, Math.abs(C.R)) : 0, fly = Math.max(this.fly, w.flip ? an.floatW : 0, limp), P = an.P, open = clamp(C.wo), high = clamp(C.wu), prov = R.parent[d.b[0]];
    const f = this.fold * (w.flip ? 0 : 1), lagBase = w.row * 0.18 + (w.hind ? 0.42 : 0); let ph = this.phase - lagBase; const A = w.bug ? S.flapAmp : S.flapAmp * (w.flip ? 0.75 : 1);
    for (let i = 0; i < n; i++) {
      const b = d.b[i], par = R.parent[b]; P[b].copy(R.off[b]).applyQuaternion(D[par]).add(P[par]); const L = an.localBase(b); qa.copy(i ? w.rot[i - 1] : D[par]).multiply(L); // the approved pose, carried by the chest
      const breathe = Math.sin(an.time * S.breath * TAU - i * 0.6) * 0.018 * (1 - fly); q.setFromAxisAngle(Z, s * (breathe + (C.wr * (i ? 0.35 : 1)) + (i ? 0 : an.wingLift))); qa.premultiply(q);
      const mix = (pose, k, along = 0) => { if (k <= 0.001) return; const e = pose[Math.min(i, pose.length - 1)]; u.set(e[0][0] * s, e[0][1], e[0][2]); t.set(e[1][0] * s, e[1][1], e[1][2]); if (along) { u.applyAxisAngle(SIDE, -along); t.applyAxisAngle(SIDE, -along); } frame(q, u, t).multiply(d.F0[i]).premultiply(acc); qa.slerp(q, k); };
      if (f > 0.001 && !w.shut) mix(w.bug ? (w.cover ? SHUT : FOLD.bug) : w.skin ? FOLD.skin : FOLD.feather, f); if (open > 0.001) mix(w.bug ? BUGOPEN : SPREAD, open); if (high > 0.001) mix(w.bug ? BUGOPEN : HIGH, high);
      if (fly > 0.001) { // the beat: the arm leads, the hand follows; the wing half closes on the way up
        const k = this.need, e = (w.bug ? BUGFLY : SPREAD)[Math.min(i, 2)]; let a, tw, sw = 0;
        if (w.bug) { a = w.cover ? 0.75 : Math.sin(ph * TAU) * A * (0.35 + 0.65 * k); tw = w.cover ? 0 : Math.cos(ph * TAU) * 0.5; } else {
          const x = frac(ph - i * 0.1), dn = 0.46, c = x < dn ? Math.cos((x / dn) * Math.PI) : -Math.cos(((x - dn) / (1 - dn)) * Math.PI), upst = x > dn ? Math.sin(((x - dn) / (1 - dn)) * Math.PI) : 0, dw = x < dn ? Math.sin((x / dn) * Math.PI) : 0; a = c * A * k * (i ? (i > 1 ? 0.95 : 0.72) : 0.62) + (w.flip ? -0.02 : [0.16, 0.06, 0.02][Math.min(i, 2)]) + (1 - k) * ([0.05, 0.03, 0.07][Math.min(i, 2)] + 0.022 * Math.sin(an.time * 2.3 + i * 0.7 + s * 0.8) + 0.012 * Math.sin(an.time * 5.1 + s)); sw = -upst * k * [0.1, 0.42, 0.85][Math.min(i, 2)] * S.flapFold * (w.flip ? 0.5 : 1); if (i === 1) sw = -sw * 0.6; tw = (dw * 0.3 - upst * 0.42) * k * (w.flip ? 1.3 : 1); if (!i) this.down = dw; a += upst * k * S.flapFold * [0, 0.16, -0.25][Math.min(i, 2)]; }
        a += an.bank * s * -0.1 + C.wb * (i ? 0.5 : 1); if (limp > 0) a = lerp(a, (C.R * s > 0 ? -1.75 : -1.2) - 0.12 * i, limp); /* on its side the fins fall towards the belly, none stands up like a mast */ u.set(e[0][0] * s, e[0][1], e[0][2]); t.set(e[1][0] * s, e[1][1], e[1][2]); const back = sw + (w.flip ? (w.hind ? -0.5 : -0.25) : -an.sweep * [0.15, 0.3, 0.55][Math.min(i, 2)]); q.setFromAxisAngle(up, s * -back); u.applyQuaternion(q); t.applyQuaternion(q); q.setFromAxisAngle(Z, s * a); u.applyQuaternion(q); t.applyQuaternion(q); q.setFromAxisAngle(m.copy(u).normalize(), s * tw); t.applyQuaternion(q); if (!w.flip && !w.bug && an.flyP > 0) { u.applyAxisAngle(SIDE, -an.flyP); t.applyAxisAngle(SIDE, -an.flyP); } /* a bird that stands upright and tips forward to fly keeps its wings level */ frame(q, u, t).multiply(d.F0[i]).premultiply(acc); qa.slerp(q, fly);
      }
      if (w.skin && !w.flip && !w.bug && an.playing === 'faint') mix(DIVE.skin, smooth(0.5, 1.1, Math.abs(C.R)) * 0.92, an.axisUp); // a wing of skin falls down along the body
      if (an.dive > 0.001 && w.shut) qa.slerp(q.copy(acc).multiply(an.D0[b]), an.dive * 0.9); else if (an.dive > 0.001 && !w.bug && !w.flip) mix(w.skin ? DIVE.skin : DIVE.feather, an.dive * 0.9, an.axisUp); // laid along the spine, which stands up in a bird
      D[b].copy(qa); w.rot[i].copy(qa);
    }
  }
  /** Blades of a penguin: long and stiff, one piece from the shoulder. They hang beside the body, lift for balance, row under water and slap; they never fold. */
  _blade(w, acc) {
    const an = this.an, C = an.C, R = an.rig, D = an.D, P = an.P, d = w.d, s = w.side, S = an.style, r = s > 0, G = an.ga, T = an.time, sl = an.slideW, sw = clamp(an.swim * 1.4 - 0.2) * (1 - sl), gp = an.gp * (1 - sl), air = an.feet.air * (1 - an.swim), dt = Math.max(1e-3, an.dt);
    let out = 0.05 + 0.02 * Math.sin(T * S.breath * TAU) + 0.05 * an.br, fwd = 0, yaw = 0, tw = 0; // out: sideways and up, fwd: to the front, yaw: along the stroke under water, tw: about its own length
    const tip = clamp(-s * G.R * 3.2, -0.25, 1); out += gp * (0.2 + 0.1 * smooth(0.5, 1.6, an.feet.fr) + 0.45 * tip); fwd += gp * (-0.16 + 0.2 * Math.sin(an.feet.phase * TAU + (r ? 0 : Math.PI))); // lifted for balance on the side it leans to
    out += air * (0.75 + 0.22 * Math.sin(T * TAU * 3.1)); fwd -= air * 0.25; // off its feet: rowing in the air does not help, but it tries
    if (sl > 0.001) { out = lerp(out, 0.42 + 0.16 * Math.sin(T * TAU * 1.5 + (r ? 0 : 0.6)) - s * an.turn * 0.12, sl); fwd = lerp(fwd, -0.12, sl); tw = lerp(tw, 0.5, sl); }
    if (sw > 0.001) { const k = this.need, ph = this.phase * TAU, A = (0.3 + 0.55 * k) * S.flapAmp * 1.5; out = lerp(out, 1.25 - 0.35 * k - 0.12 * Math.cos(ph), sw); fwd = lerp(fwd, 0, sw); yaw = Math.sin(ph) * A * sw - an.bank * s * 0.15 * sw; tw = lerp(tw, 1.4 - 0.45 * Math.cos(ph) * k, sw); this.down = Math.max(0, Math.cos(ph)) * sw; }
    out += 1.2 * clamp(C.wo) * (1 - 0.5 * clamp(C.wu)) + 1.9 * clamp(C.wu, -0.2, 1.2) + C.wr + 0.7 * C.wb + (r ? C.sR : C.sL); fwd += (r ? C.aR : C.aL) + 0.2 * clamp(C.wf); out = clamp(out - 0.1 * clamp(C.wf), -0.12, 2.7); fwd = clamp(fwd, -1.1, 2.6);
    const v = clamp((out - w.was) / dt, -14, 14); w.was = out; w.lag = an.first ? 0 : damp(w.lag, v, 18, dt); // the point arrives a little late
    q.setFromAxisAngle(SIDE, -fwd); w.rot[0].copy(q); q.setFromAxisAngle(Z, s * out); w.rot[0].premultiply(q); u.copy(d.u0[0]).applyQuaternion(w.rot[0]); if (tw) { q.setFromAxisAngle(u, -s * tw); w.rot[0].premultiply(q); } if (yaw) { q.setFromAxisAngle(up, s * yaw); w.rot[0].premultiply(q); }
    for (let i = 0; i < d.b.length; i++) { const b = d.b[i], par = R.parent[b]; P[b].copy(R.off[b]).applyQuaternion(D[par]).add(P[par]); qa.copy(acc).multiply(w.rot[0]); if (i) { q.setFromAxisAngle(Z, -s * clamp(w.lag * 0.012, -0.1, 0.1) * i); qa.multiply(q); } D[b].copy(qa.multiply(an.D0[b])); }
  }
  /** Wings of a hummingbird: too fast to see, front and back in a flat figure of eight, the blade turning over at both ends. The faster it flies, the steeper the stroke. */
  _hum(w, acc) {
    const an = this.an, R = an.rig, D = an.D, P = an.P, d = w.d, s = w.side, b = d.b[0], par = R.parent[b], k = this.fly, low = w.row > 0; P[b].copy(R.off[b]).applyQuaternion(D[par]).add(P[par]); qa.copy(acc).multiply(an.D0[b]); const shut = Math.max(this.fold, smooth(0.4, 0.95, an.C.dn));
    if (shut > 0.001) { const e = FOLD.bug[0]; u.set(e[0][0] * s, e[0][1], e[0][2]); t.set(e[1][0] * s, e[1][1], e[1][2]); frame(q, u, t).multiply(d.F0[0]).premultiply(acc); qa.slerp(q, shut); }
    if (k > 0.001) {
      const ph = (this.phase - w.row * 0.27) * TAU, A = an.style.flapAmp * (low ? 1.15 : 1.5) * (0.75 + 0.25 * this.need), at = Math.sin(ph) * A - (low ? 0.35 : 0.1), vel = Math.cos(ph), rise = (low ? -0.12 : 0.3) + 0.2 * Math.sin(2 * ph), a = 1.2 * vel * (1.6 - 0.6 * vel * vel); u.set(s * Math.cos(at), rise, Math.sin(at)); t.set(0, -Math.cos(a), -Math.sin(a));
      const steep = 1.05 * smooth(1.5, 8, an.speed) + an.hoverP; q.setFromAxisAngle(SIDE, steep); u.applyQuaternion(q); t.applyQuaternion(q); q.setFromAxisAngle(Z, -an.bank * 0.4); u.applyQuaternion(q); frame(q, u, t).multiply(d.F0[0]).premultiply(acc); qa.slerp(q, k);
    }
    D[b].copy(qa); w.rot[0].copy(qa);
  }
}
const BUGFLY = [[[0.95, 0.12, -0.28], [0, -0.05, -1]]], BUGOPEN = [[[0.80, 0.55, -0.25], [0, -0.2, -1]]], SHUT = [[[0.10, 0.10, -0.99], [1, -0.35, 0]]];
