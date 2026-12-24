// Feet. Every foot is either planted at a real spot in the world or on its way to the next one, so nothing slides,
// whatever the speed, turn or slope. The legs are then bent to reach (two-bone solution, plus hock and foot).
import { Quaternion, Vector3 } from 'three';
import { TAU, PI, clamp, lerp, smooth, damp, frac, wrap, ease, euler, frame, between, rotY } from './math.js';

const V = () => new Vector3(), Q = () => new Quaternion();
const a1 = V(), a2 = V(), a3 = V(), a4 = V(), a5 = V(), a6 = V(), a7 = V(), n1 = V(), q1 = Q(), q2 = Q(), q3 = Q(), UP = new Vector3(0, 1, 0);

/** When each foot lands inside one stride (0..1), and how long it stays down. */
const GAITS = {
  walk: { off: (l) => (l.back ? (l.side < 0 ? 0 : 0.5) : l.side < 0 ? 0.25 : 0.75), duty: 0.64 },
  amble: { off: (l) => (l.back ? (l.side < 0 ? 0 : 0.5) : l.side < 0 ? 0.17 : 0.67), duty: 0.56 },
  trot: { off: (l) => (l.back === l.side < 0 ? 0 : 0.5) + (l.back ? 0.03 : 0), duty: 0.46 },
  gallop: { off: (l) => (l.back ? (l.side < 0 ? 0 : 0.11) : l.side < 0 ? 0.45 : 0.58), duty: 0.3 },
  bound: { off: (l) => (l.back ? (l.side < 0 ? 0 : 0.04) : l.side < 0 ? 0.46 : 0.51), duty: 0.27 },
  two: { off: (l) => (l.side < 0 ? 0 : 0.5), duty: 0.6 },
  run2: { off: (l) => (l.side < 0 ? 0 : 0.5), duty: 0.36 },
  hop: { off: (l) => (l.back || l.rows === 1 ? (l.side < 0 ? 0 : 0.03) : l.side < 0 ? 0.52 : 0.58), duty: 0.36 },
  tripod: { off: (l) => frac((l.side < 0 ? 0 : 0.5) + (l.row % 2) * 0.5 + (l.rows > 3 ? l.row * 0.06 : l.row * 0.03)), duty: 0.58 },
  wave: { off: (l) => frac((l.side < 0 ? 0 : 0.5) - l.row * 0.13), duty: 0.62 },
};

export class Feet {
  constructor(an) {
    this.an = an; const R = an.rig; this.phase = Math.random(); this.f = 0; this.duty = 0.6; this.gait = 'walk'; this.sag = 0; this.air = 0; this.moving = false; this.impact = 0; this.slip = 0; this.grip = 1;
    this.legs = R.legs.map((d) => { const n = d.b.length, s = { d, mode: 'plant', w: V(), yaw: 0, from: V(), fromYaw: 0, s: 0, s0: 0, dur: 0.3, off: 0, home: V(), pos: V(), foot: Q(), pitch: 0, bendy: Math.min(n, 4), over: 0, side: d.side, press: 0, ready: false }; const e = d.pt.concat([d.F]); s.lie = 0; s.shank = 0; s.flatP = 0; if (n >= 4) { a1.subVectors(R.p[d.b[n - 1]], R.p[d.b[2]]); s.shank = a1.length(); s.flatP = -(Math.atan2(-a1.y, a1.z) - 0.12); } s.Fi = []; for (let i = 0; i < n; i++) s.Fi.push(frame(Q(), a1.subVectors(e[i + 1], e[i]).normalize(), d.nrm).invert()); return s; });
    this.h = new Float32Array(this.legs.length); this.reset = true;
  }
  /** Chooses gait, stride rate and how long feet stay down. v: speed in the creature's own size units. */
  choose(dt, v) {
    const an = this.an, R = an.rig, S = an.style, L = R.stand, Lw = L * an.wScale, fr = v * an.wScale / Math.sqrt(9.8 * Lw); let g = this.gait; const on = (a, b, cur) => fr > (cur ? a : b);
    if (R.plan === 'bug') g = this.legs.length > 8 ? 'wave' : 'tripod';
    else if (this.legs.length <= 2) g = S.hop ? 'hop' : on(0.62, 0.72, g === 'run2') ? 'run2' : 'two';
    else if (S.hop) g = fr < 0.35 && S.hop < 1 ? 'walk' : 'hop';
    else if (R.sprawl) g = on(0.75, 0.9, g === 'trot') ? 'trot' : 'walk';
    else { const heavy = S.weight > 0.8; if (on(S.gallopAt * 0.88, S.gallopAt, g === 'gallop' || g === 'bound') && !S.noGallop) g = S.bound ? 'bound' : 'gallop'; else if (on(0.6, 0.72, g !== 'walk')) g = heavy || S.noGallop ? 'amble' : 'trot'; else g = 'walk'; }
    if (S.slide) g = 'two'; // a penguin waddles at any speed, and slides when that is not enough
    if (an.force?.gait) g = an.force.gait; this.gait = g; const G = GAITS[g], long = g === 'gallop' ? 1.25 : g === 'bound' || g === 'hop' ? 1.3 : 1;
    let stride = (R.plan === 'bug' ? 1.15 : 2.35) * L * Math.pow(Math.max(0.02, fr * fr), 0.3) * S.stride * long; stride = Math.max(stride, 0.55 * L); let f = v / stride; const fmax = S.maxStep / Math.sqrt(Math.max(0.12, Lw)) * (R.plan === 'bug' ? 1.5 : 1); f = Math.min(f, fmax * (R.plan === 'bird' ? lerp(1, 0.62, smooth(2.4, 3, fr)) : 1)); /* too fast for such short legs: the feet only touch now and then */ this.f = damp(this.f, f, 12, dt); let duty = lerp(G.duty, G.duty * 0.88, smooth(0.5, 2, fr)); const sweep = (R.plan === 'bug' ? 0.75 : R.sprawl ? 0.95 : 1.02) * L; this.grip = fr > 2.6 && R.plan !== 'bug' ? (2.6 + 1.1 * (1 - Math.exp((2.6 - fr) / 1.1))) / fr : 1; /* a leg cannot sweep faster than this: in a mad dash of short legs the paws give way a little instead of flicking through in two frames */ duty = Math.min(duty, sweep * Math.max(this.f, 0.2) / Math.max(v * this.grip, 0.05)); this.duty = damp(this.duty, clamp(duty, 0.14, 0.8), 10, dt); this.fr = fr;
    if (this.moving) this.phase = this.phase + this.f * dt; for (const l of this.legs) { l.off += (frac(G.off(l.d) - l.off + 0.5) - 0.5) * (this.moving ? 1 - Math.exp(-7 * dt) : 1); }
  }
  ground(x, z, y) { const an = this.an; if (!an.ground) return an.wp.y + (an.perchW ? an.perchW * (an.rig.propTop || 0) * an.wScale : 0); const h = an.ground(x, y, z), up = an.perchW ? an.perchW * (an.rig.propTop || 0) * an.wScale : 0; return (Number.isFinite(h) ? h : an.wp.y) + up; }

  /** Decides where each foot goes this frame. */
  step(dt) {
    const an = this.an, R = an.rig, S = an.style, v = an.vm, sp = Math.hypot(v.x, v.z), k = an.wScale, inAir = this.air > 0.5; const mw = an.move; this.moving = !inAir && sp * k > 0.14 * Math.sqrt(R.stand * k); this.choose(dt, sp); let busy = 0; this.slip = 0; for (const l of this.legs) if (l.mode === 'swing') busy++;
    const T = 1 / Math.max(0.2, this.f), Ts = T * this.duty, Tw = T - Ts, liftK = S.lift * lerp(0.13, 0.27, smooth(0.3, 1.8, this.fr)), narrow = lerp(1, 0.72, smooth(0.6, 2, this.fr)) * (R.sprawl || R.plan === 'bug' ? 1.38 : 1);
    this.legs.forEach((l, i) => {
      const d = l.d; l.home.lerpVectors(d.rF, d.nF, mw); if (this.moving) l.home.x *= lerp(1, Math.min(1, narrow), mw); l.home.x += an.bx * 0.0; const free = d.raised && mw < 0.5; l.free = damp(l.free ?? (d.raised ? 1 : 0), d.raised ? 1 - smooth(0.05, 0.5, mw) : 0, 14, dt);
      if (this.reset || !l.ready) { an.toWorld(a1.copy(l.home).setY(0), l.w); l.w.y = this.ground(l.w.x, l.w.z, an.wp.y); l.yaw = an.wYaw; l.mode = 'plant'; l.ready = true; }
      if (an.tread) { a1.set(v.x, 0, v.z).applyQuaternion(an.wq).multiplyScalar(-k * dt); l.w.add(a1); l.from.add(a1); }
      if (inAir) { l.mode = 'air'; an.toWorld(a1.copy(l.home).setY(0), l.w); l.yaw = an.wYaw; l.press = 0; l.pitch = damp(l.pitch, 0, 8, dt); return; }
      if (l.mode === 'air') { l.mode = 'plant'; an.toWorld(a1.copy(l.home).setY(0), l.w); l.w.y = this.ground(l.w.x, l.w.z, an.wp.y); this._land(l, i, 1); }
      if (this.moving && this.grip < 1 && l.mode === 'plant') { a1.set(v.x, 0, v.z).applyQuaternion(an.wq).multiplyScalar(k * (1 - this.grip) * dt); l.w.add(a1); l.w.y = this.ground(l.w.x, l.w.z, an.wp.y); }
      const ph = frac(this.phase - l.off); an.toModel(l.w, a2); const reach = Math.hypot(a2.x - l.home.x, a2.z - l.home.z);
      if (this.moving) {
        if (l.mode === 'plant') { const s = (ph - this.duty) / (1 - this.duty); if ((ph >= this.duty && s < 0.8) || (reach > 0.95 * R.stand && s < 0.5 && busy < this.legs.length - 1)) { l.mode = 'swing'; l.s0 = Math.max(0, s); l.from.copy(l.w); l.off0x = a2.x - l.home.x; l.off0z = a2.z - l.home.z; l.fromYaw = l.yaw; l.s = 0; l.idle = false; busy++; } } else { if (l.idle) { l.idle = false; l.s0 = clamp((ph - this.duty) / (1 - this.duty) - l.s, -1, 0.7); } const s = ph >= this.duty ? (ph - this.duty) / (1 - this.duty) : 1; const p = ph >= this.duty || l.s > 0.6 ? clamp((s - l.s0) / (1 - l.s0)) : l.s + dt / Tw; if (p < l.s) l.s = Math.min(1, l.s + dt / Tw); else l.s = p; }
      } else {
        const thr = (S.weight > 0.6 ? 0.2 : 0.16) * R.stand * (an.stepNow ? 0.35 : 1), turned = Math.abs(wrap(an.wYaw - l.yaw)) > 0.55; const most = this.legs.length > 4 ? 3 : this.legs.length > 2 ? 2 : 1; const partner = this.legs.some((o) => o !== l && o.mode === 'swing' && (this.legs.length <= 4 ? (o.side === l.side || o.d.row === d.row) : o.d.row === d.row || (o.side === l.side && Math.abs(o.d.row - d.row) < 2)));
        if (l.mode === 'plant' && !l.free && (reach > thr || turned) && ((busy < most && !partner) || reach > 0.8 * R.stand)) { l.mode = 'swing'; l.from.copy(l.w); l.fromYaw = l.yaw; l.s = 0; l.s0 = 0; l.idle = true; l.dur = lerp(0.24, 0.42, S.weight) / S.tempo * (reach > 0.5 * R.stand ? 0.8 : 1); busy++; } else if (l.mode === 'swing') l.s = Math.min(1, l.s + dt / (l.idle ? l.dur : Math.max(0.16, Tw)));
      }
      if (l.mode === 'swing') { // travel in the world between two fixed spots: no slide at either end
        const left = (1 - l.s) * (l.idle || !this.moving ? l.dur || 0.3 : Tw * (1 - l.s0)) + (this.moving ? Ts * 0.5 * this.grip : 0); a1.copy(l.home).setY(0); a3.set(v.x, 0, v.z).multiplyScalar(this.moving || l.idle ? left : 0); const lim = 1.6 * R.stand; if (a3.length() > lim) a3.setLength(lim); rotY(a3, an.turn * left * 0.5); rotY(a1, an.turn * left); a1.add(a3); /* the body follows an arc: its path turns by half, the hip by the whole angle */ an.toWorld(a1, a3); a3.y = this.ground(a3.x, a3.z, an.wp.y); const e = l.s < 1 ? ease(clamp(l.s * 1.04)) : 1; l.w.lerpVectors(l.from, a3, e);
        l.yaw = l.fromYaw + wrap(an.wYaw + an.turn * left - l.fromYaw) * e; if (l.s >= 1) { l.mode = 'plant'; l.w.copy(a3); this._land(l, i, this.moving ? 1 : 0.35); }
      }
      if (l.mode === 'plant') l.press = damp(l.press, 1, 16, dt); else l.press = damp(l.press, 0, 22, dt);
    });
    this.reset = false;
    // the lines the legs are bent to: model space
    const run = smooth(0.4, 1.6, this.fr), fast = R.plan === 'bug' ? 0 : smooth(1.1, 2, this.fr);
    this.legs.forEach((l) => {
      const d = l.d; an.toModel(l.w, l.pos); const st = R.stand; let up = 0, pitch = 0;
      if (l.mode === 'swing' && this.moving && !l.idle && fast > 0 && l.off0z !== undefined) { // in a fast run the body overtakes a foot that travels over the ground: the leg would stand still at full stretch and whip through the middle in two frames. In the air the foot goes with the body, from where it left to where it lands, and reaches only a little beyond
        const s = l.s, e = ease(clamp(s * 1.04)), far = Tw * (1 - l.s0), k = Math.min(1, 1.5 * st / Math.max(1e-3, sp * far)) * (e - s) * far, h = Ts * 0.5 * this.grip; l.pos.x = lerp(l.pos.x, l.home.x + lerp(l.off0x, v.x * h, e) + v.x * k, fast); l.pos.z = lerp(l.pos.z, l.home.z + lerp(l.off0z, v.z * h, e) + v.z * k, fast);
      }
      if (l.mode === 'swing') { const s = l.s, big = this.moving && !l.idle; up = (big ? liftK * (d.back ? 1 : 1.12) : 0.1 * S.lift + 0.05) * st * Math.pow(Math.sin(PI * Math.pow(s, 0.82)), 1.15); pitch = big ? (d.back ? 0.95 : 1.15) * (0.55 + 0.6 * run) * smooth(0, 0.22, s) * (1 - smooth(0.42, 0.9, s)) - 0.2 * run * smooth(0.6, 0.86, s) * (1 - smooth(0.88, 1, s)) : 0.35 * Math.sin(PI * Math.min(1, s * 1.4)) * (s < 0.72 ? 1 : 0); if (big) pitch += 0.32 * (0.5 + run) * (1 - smooth(0, 0.3, s)); } else if (l.mode === 'plant' && this.moving) { const u = frac(this.phase - l.off) / this.duty; pitch = u < 1.2 ? 0.32 * (0.5 + run) * smooth(0.62, 1, u) : 0; }
      if (R.plan === 'bug' || d.b.length === 2) pitch *= 0.15; else if (l.mode === 'swing') { l.room ??= this._room(d); const r = R.plan === 'quad' ? l.room * l.room : l.room; pitch *= r; up *= r; } if (l.mode === 'swing' && l.pos.y > 0) { const k = 1 - 0.85 * clamp(l.pos.y / (0.3 * st)); up *= k; pitch *= 0.35 + 0.65 * k; } /* downhill the foot already comes from above */ l.pitch = damp(l.pitch, pitch, 40, dt); l.pos.y += up;
    });
  }
  /** Very short legs (penguin, potoo) have little room between ankle and hip: 1 = enough for a full step, less = a flat shuffle. */
  _room(d) { const R = this.an.rig, e = d.b[d.b.length - 1], hip = R.nP[d.b[0]].y, ankle = R.nP[e].y, foot = Math.hypot(d.tip.x - R.p[e].x, d.tip.z - R.p[e].z); return clamp((lerp(0.5, 0.8, R.plan === 'bird' ? smooth(0.2, 0.4, hip / R.H) : 1) * hip - ankle) / Math.max(1e-3, 0.7 * foot + 0.2 * R.stand * this.an.style.lift), 0.12, 1); }
  _land(l, i, power) { const an = this.an; if (an.onFoot && an.time > 0.1 && an.slideW < 0.5) { try { an.onFoot(i, l.w, power * an.style.weight * (0.4 + 0.6 * smooth(0.3, 2, this.fr)), this.gait); } catch (e) { if (!Feet.told) { Feet.told = true; console.warn('footstep: ' + (e?.stack || e)); } } } if (this.moving) an.jolt.kick(-0.5 * an.style.weight * an.style.weight * (l.d.row === 0 ? 1 : 0.6)); }

  /** Bends one leg. D, P are body space; hipIndex already done. Called while walking down the skeleton. */
  solve(l, dt) {
    this.dt = dt;
    const an = this.an, R = an.rig, d = l.d, D = an.D, P = an.P, b = d.b, n = b.length, par = R.parent[b[0]], C = an.C, sd = l.side, st = R.stand, front = d.row === 0 && d.rows > 1 && !(R.plan === 'bug' && R.arms.length), mw = an.move; /* whoever has pincers keeps all walking legs on the ground */
    const A = P[b[0]].copy(R.off[b[0]]).applyQuaternion(D[par]).add(P[par]), end = b[n - 1];
    // where the sole should be (body space) and how the foot is turned
    let at = front ? C.lf : C.lb, tuck = front ? C.tf : C.tb; if (d.rows > 2) { at = Math.max(C.lf, C.lb); tuck = Math.max(C.tf, C.tb); }
    let hold = Math.max(this.air, clamp(at)), loose = Math.max(this.air, clamp(at)); q3.copy(d.rFoot).slerp(ID, mw); const T = a4.copy(l.pos);
    let yaw = clamp(wrap(l.yaw - an.wYaw), -0.7, 0.7); l.yw = l.yw === undefined || an.time - l.seen > 0.1 ? yaw : l.yw + clamp(yaw - l.yw, -15 * dt, 15 * dt); yaw = l.yw; q1.setFromAxisAngle(UP, yaw); const pitch = l.pitch; euler(q2, pitch, 0, 0); q1.multiply(q2).multiply(q3); an.gInv(T); q2.copy(an.Gq).invert(); q1.premultiply(q2); // planted, in body space
    if (l.free > 0.001) { const w = l.free * (1 - hold); if (w > 0) { a5.copy(d.rF); a5.y -= an.baseY; T.lerp(a5, w); q1.slerp(d.rFoot, w); } }
    if (hold > 0.001) { // carried by the body: jumping, flying, rearing, lying
      a5.copy(d.nF); a5.y -= R.neutY; const hip = R.p[b[0]]; tuck = clamp(Math.max(tuck, this.air * an.tuck), -0.3, 1); a5.y = lerp(a5.y, hip.y, tuck * 0.5) + (l.pady || 0) * st; a5.z = lerp(a5.z, hip.z, tuck * 0.2) + ((front ? C.zf : C.zb) + (l.padz || 0)) * st + this.air * an.trail * st * (d.back ? 1 : 0.45); if (an.flyN > 0.001) { a5.y += an.flyN * 0.03 * st; a5.z -= an.flyN * 0.34 * st; } /* long legs trail straight behind */ const over = (l.over = R.plan === 'quad' ? damp(l.over || 0, smooth(0.4, 1, C.dn) * smooth(0.5, 1.1, Math.abs(C.R)), 9, this.dt) : 0); if (over > 0.001 && d.back && d.kneeOut) { a5.y = lerp(a5.y, hip.y - 0.1 * st, over); a5.z = lerp(a5.z, hip.z - 0.86 * d.reach, over); } /* on its side a frog stretches its hind legs back, or a knee would point at the sky */ a5.x = lerp(a5.x, hip.x * 1.1, Math.max(tuck * 0.3, over)) + (d.back && d.kneeOut ? Math.sin(over * Math.PI) * 0.45 * d.reach * Math.sign(hip.x) : 0) + sd * (front ? C.xf : C.xb) * st; a5.sub(R.p[par]).applyQuaternion(an.acc[par]).add(P[par]); T.lerp(a5, hold); euler(q2, 0.75 * tuck + 0.3 * loose * this.air + (d.back ? 0.35 : 0.1) * this.air + (d.back ? an.flyN || 0 : 0) * 1.55 + (an.toes || 0), 0, 0); q2.premultiply(an.acc[par]); q1.slerp(q2, hold);
      const lie = R.plan === 'quad' ? an.lying * hold : 0; l.lie = R.plan === 'bird' ? 0.9 * an.lying : lie; if (lie > 0.001) { // at rest: hind paws flat beside the belly with the hock under the hip, front paws out ahead with the elbows down
        a5.set(hip.x * 1.2 + sd * (front ? C.xf : C.xb) * st * 0.6, hip.y, hip.z + (front ? 0.75 * d.seg[1] + 0.9 * l.shank + (C.zf - 0.45) * 0.45 * st : 0.95 * l.shank + (C.zb - 0.42) * 0.45 * st)).sub(R.p[par]).applyQuaternion(an.acc[par]).add(P[par]); an.gMul(a5); a5.y = 0; an.gInv(a5); T.lerp(a5, lie); q1.slerp(q2.setFromAxisAngle(UP, C.Y).premultiply(an.GqI), lie); }
      else if (this.air < 0.5 && !an.flying && l.d.rows > 1) { an.gMul(T); if (T.y < 0) T.y = 0; an.gInv(T); } } else l.lie = R.plan === 'bird' ? 0.9 * an.lying : 0; // never through the ground something of its own
    if (front || (d.rows === 1 && C.kick)) { const r = sd > 0, w = clamp(r ? C.rw : C.lw); if (w > 0.001) { a5.copy(d.nF); a5.y -= R.neutY; a5.x += (r ? C.rx : -C.lx) * st; a5.y += (r ? C.ry : C.ly) * st; a5.z += (r ? C.rz : C.lz) * st; a5.sub(R.p[par]).applyQuaternion(an.acc[par]).add(P[par]); T.lerp(a5, w); euler(q2, r ? C.rp : C.lp, 0, 0); q2.premultiply(an.acc[par]); q1.slerp(q2, w); if (w > 0.3 && !this.moving) { an.toWorld(a6.copy(l.home).setY(0), a5); a5.y = this.ground(a5.x, a5.z, an.wp.y); l.w.lerp(a5, 1 - Math.exp(-9 * dt)); } } }
    if (d.back && d.rows > 1 && C.kw > 0.001) { const w = clamp(C.kw); a5.copy(d.nF); a5.y -= R.neutY; a5.y += C.ky * st; a5.z += C.kz * st; a5.sub(R.p[par]).applyQuaternion(an.acc[par]).add(P[par]); T.lerp(a5, w); euler(q2, 0.9, 0, 0); q2.premultiply(an.acc[par]); q1.slerp(q2, w); }
    const up = this.air > 0.25 || an.lite ? 0 : Math.max(clamp(at), l.free * (1 - hold), front || (d.rows === 1 && C.kick) ? clamp(sd > 0 ? C.rw : C.lw) : 0, d.back && d.rows > 1 ? clamp(C.kw) : 0); l.carry = this.air > 0.25 ? 1 : up; if (up > 0.01) an.floor.paw(T, q1, d, up);
    n1.copy(d.rNrm).lerp(d.nrm, mw).applyQuaternion(an.acc[par]);
    if (front && R.plan === 'quad' && !R.sprawl) { const w = Math.max(clamp(sd > 0 ? C.rw : C.lw), hold); if (w > 0.01) { // a raised arm: elbow back, and down when the paw comes up to the shoulder
      a6.copy(T).sub(A).normalize(); const u = a7.set(0, 1, 0).applyQuaternion(an.acc[par]), s = smooth(-0.75, 0.15, a6.dot(u)); a5.copy(d.p0 ||= new Vector3().subVectors(d.F, R.p[b[0]]).normalize().cross(d.nrm).negate().normalize()).applyQuaternion(an.acc[par]).addScaledVector(u, -0.7 * s); a5.addScaledVector(a6, -a5.dot(a6)); if (a5.lengthSq() > 0.02) n1.lerp(a7.crossVectors(a6, a5).normalize(), smooth(0, 0.6, w)); } }
    const foot = q1; if (R.plan === 'bug') { a5.copy(d.F).sub(R.p[b[0]]).normalize().applyQuaternion(an.acc[par]); a6.copy(T).sub(A).normalize(); between(q2, a5, a6); q3.identity().slerp(q2, 0.7).multiply(an.acc[par]); foot.copy(q3); }
    let j = n - 1, C1 = a3; // C1: the joint the two upper bones must reach
    if (n === 2) { C1.copy(T); this._two(l, A, C1, n1, d.seg[0], d.seg[1]); }
    else {
      const piv = l.pitch > 0 && l.mode !== 'air' ? d.toe : 0; a5.copy(d.F); a5.z += piv; if (piv && hold < 0.5) { a6.set(0, 0, piv).applyAxisAngle(UP, yaw); a6.applyQuaternion(q2.copy(an.Gq).invert()); T.addScaledVector(a6, 1 - hold); } else a5.z -= piv; C1.copy(T).sub(a5.sub(R.p[end]).applyQuaternion(foot));
      if (n >= 4) { // the long foot bones above the paw fold as the leg is pressed together
        const hock = b[2], full = R.p[b[0]], c0 = a5.subVectors(R.p[end], full).length(), dd = a6.subVectors(C1, A).length(), sq = clamp(1 - dd / c0, -0.2, 0.7); euler(q2, lerp((d.back ? -1.25 : 0.9) * sq + l.pitch * 0.55 - (d.back ? an.flyN || 0 : 0) * 0.65, l.flatP, l.lie), 0, 0); q3.copy(foot).slerp(an.acc[par], 0.4); q2.premultiply(q3); a7.subVectors(R.p[end], R.p[hock]).applyQuaternion(q2); C1.sub(a7); this._two(l, A, C1, n1, d.seg[0], d.seg[1]);
        for (let i = 2; i < n - 1; i++) { D[b[i]].copy(q2); P[b[i]].subVectors(R.p[b[i]], R.p[hock]).applyQuaternion(q2).add(this.endP); } P[end].copy(this.endP).add(a7); D[end].copy(foot); return this._over(l);
      }
      this._two(l, A, C1, n1, d.seg[0], d.seg[1]); P[end].copy(this.endP); D[end].copy(foot);
    }
    this._over(l);
  }
  _over(l) { l.over = l.dist - l.max * 0.972; }
  endP = V();
  /** The classic knee: two bones, one target, bending in the plane with normal n. */
  _two(l, A, T, n, l1, l2) {
    const an = this.an, b = l.d.b, D = an.D, P = an.P, w = a5.subVectors(T, A), m = l1 + l2; if (l.mode === 'swing' && !(l.carry > 0.5) && !l.free) { // a swinging leg folds only so far
      const near = 0.72 * m, q = w.length(); if (q < near) w.addScaledVector(K1.set(0, -1, 0).applyQuaternion(an.GqI), Math.min(near * 0.9 * (1 - smooth(0, near, q)), Math.max(0, (l.pos.y - an.floor.at(l.pos.z)) * 0.75))); } // never into the ground
    let d = Math.max(1e-4, w.length()); const lo = Math.abs(l1 - l2) * 1.05 + 0.002; l.dist = d; l.max = m; w.multiplyScalar(1 / d); const s0 = m * 0.94, sr = m * 0.055; if (d > s0) d = s0 + sr * (1 - Math.exp(-(d - s0) / sr)); if (d < lo) d = lo;
    if (l.dir && d < 0.24 * m) { const k = smooth(0.02 * m, 0.24 * m, d); w.multiplyScalar(k).addScaledVector(l.dir, 1 - k); if (w.lengthSq() < 1e-6) w.copy(l.dir); w.normalize(); } // passing close to the hip the leg keeps its direction
    const known = l.dir && an.time - l.seen < 0.1, soft = known && (l.carry > 0.02 || l.mode === 'swing' || d < 0.36 * m || l.dir.dot(w) < 0.2); /* a foot that comes down before the leg is round finishes its swing */ if (soft && l.dd !== undefined) d = clamp(d, l.dd - 9 * m * this.dt, l.dd + 9 * m * this.dt); l.dd = d; /* and it folds and stretches in steps an eye can follow */ if (soft) toward(l.dir, w, lerp(13, 27, l.room ?? 1) * this.dt); (l.dir ||= V()).copy(w); // a lifted or tightly folded leg swings round, it never jumps
    n.addScaledVector(w, -n.dot(w)); if (n.lengthSq() < 1e-6) n.set(1, 0, 0).addScaledVector(w, -w.x); n.normalize(); if (l.nn && (soft || known && l.nn.dot(n) < 0.2)) { toward(l.nn, n, lerp(12, 24, l.room ?? 1) * this.dt); n.addScaledVector(w, -n.dot(w)).normalize(); } (l.nn ||= V()).copy(n); l.seen = an.time; const ca = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1), sa = Math.sqrt(1 - ca * ca), p = a6.crossVectors(n, w); const K = P[b[1]].copy(A).addScaledVector(w, l1 * ca).addScaledVector(p, l1 * sa);
    if (!an.lite && this.air < 0.25 && !an.floats) { // a knee never dips under the floor: the leg turns about the line hip to foot, outwards when in doubt
      const u = a7.set(0, 1, 0).applyQuaternion(an.GqI), y = K.dot(u) + an.Gt.y, r = 0.035 * an.rig.H, h = l1 * sa; let t = 0;
      if (y < r && h > 1e-5) { const ax = h * p.dot(u), ay = h * n.dot(u), R = Math.max(1e-5, Math.hypot(ax, ay)), top = Math.atan2(ay, ax), o = Math.acos(clamp((r - (y - ax)) / R, -1, 1)), f = wrap(top - o), g = wrap(top + o); l.ks ||= Math.abs(Math.abs(f) - Math.abs(g)) < 0.5 ? (l.side * n.dot(K1.set(1, 0, 0).applyQuaternion(an.acc[an.rig.parent[b[0]]])) >= 0 ? 1 : -1) : Math.abs(f) < Math.abs(g) ? 1 : -1; t = l.ks > 0 ? f : g; } else l.ks = 0;
      const most = 11 * this.dt; l.kt = (l.kt || 0) + clamp(wrap(t - (l.kt || 0)), -most, most); if (Math.abs(l.kt) > 1e-3) { const ct = Math.cos(l.kt), si = Math.sin(l.kt); a7.copy(p); p.multiplyScalar(ct).addScaledVector(n, si); n.multiplyScalar(ct).addScaledVector(a7, -si); K.copy(A).addScaledVector(w, l1 * ca).addScaledVector(p, h); }
    }
     this.endP.copy(A).addScaledVector(w, d);
    frame(D[b[0]], a6.subVectors(K, A), n).multiply(l.Fi[0]); frame(D[b[1]], a6.subVectors(this.endP, K), n).multiply(l.Fi[1]);
  }
  /** Lets the body sink a little when a planted foot would be out of reach. */
  settle(dt) { let m = -1; for (const l of this.legs) if (l.mode === 'plant' && this.air < 0.3 && !(l.free > 0.5)) m = Math.max(m, l.over); const an = this.an; if (m <= -1) { this.sag = damp(this.sag, 0, 8, dt); return; } this.sag = clamp(damp(this.sag, Math.max(0, this.sag + m * 1.1), m > 0 ? 24 : 7, dt), 0, 0.3 * an.rig.stand); }
}
const ID = new Quaternion(), K1 = new Vector3(), K2 = new Vector3();
/** Turns unit vector v so that it lies at most max radians away from unit vector from. */
function toward(from, v, max) { const c = clamp(from.dot(v), -1, 1), an = Math.acos(c); if (an <= max) return v; K1.copy(v).addScaledVector(from, -c); if (K1.lengthSq() < 1e-8) K1.set(from.y, -from.x, 0).lengthSq() < 1e-8 ? K1.set(1, 0, 0) : 0; K1.normalize(); K2.copy(from); return v.copy(K2).multiplyScalar(Math.cos(max)).addScaledVector(K1, Math.sin(max)); }
