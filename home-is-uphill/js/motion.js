// How four-legged animals move: walk, trot and gallop worked out from their own bones, so that every foot stays where it lands.
// The legs are solved from the feet up. Each clip carries `speed`: how far the ground passes in a second, in the model's own size.
import * as T from '../vendor/three.module.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), Q = () => new T.Quaternion(), TAU = Math.PI * 2, D2 = Math.PI / 180, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1), fr = v => v - Math.floor(v), dn = (y, z) => Math.atan2(z, -y); // dn: the angle of a bone that hangs down, forward is positive
const dog = { root: 'Root', spine: ['Loin', 'Chest'], neck: ['Neck1', 'Neck2'], head: 'Head', tail: ['Tail0', 'Tail1', 'Tail2'], fore: s => ({ s: 'Scap' + s, a: 'Arm' + s, b: 'Fore' + s, c: 'Hand' + s, d: 'Toe' + s }), hind: s => ({ a: 'Thigh' + s, b: 'Shin' + s, c: 'Foot' + s, d: 'FToe' + s }) };
const deer = { root: 'Hip', spine: ['Backbone', 'Backbone001'], neck: ['Backbone002'], head: 'Head', tail: [], fore: s => ({ a: 'Frontleg_' + s, b: `Frontleg_${s}001`, c: `Frontleg_${s}002`, slide: 1 }), hind: s => ({ a: 'Backleg_' + s, b: `Backleg_${s}001`, c: `Backleg_${s}002` }) };
// land: when each foot comes down, as a part of the stride: left hind, left fore, right hind, right fore. duty: how much of the stride it stays down.
// T: seconds. reach: how far a foot travels while it is down, in leg lengths. lift, fold: the swing. bob, pitch, tuck, roll, yaw: the body. nod: the head.
const WALK = { land: [0, .23, .5, .73], duty: .64, T: 1.02, reach: .8, lift: .1, fold: [46, 26], bob: [.012, 2, .14], pitch: 0, tuck: 0, roll: 2.6, yaw: 3, nod: 4, low: .015, tail: 6 };
const TROT = { land: [0, .5, .5, 0], duty: .43, T: .6, reach: .82, lift: .17, fold: [66, 40], bob: [.032, 2, .47], pitch: 0, tuck: 0, roll: 1.4, yaw: 1.6, nod: 1.5, low: .03, tail: 22 };
const RUN = { land: [0, .5, .1, .61], duty: .27, T: .42, reach: .98, lift: .26, fold: [88, 58], bob: [.045, 1, .97], pitch: 7, tuck: 15, roll: 0, yaw: 1.2, nod: 5, low: .05, tail: 48, ahead: .1 };
export const GAITS = {
  stag: { rig: deer, walk: { ...WALK, T: 1.28, reach: .72, nod: 5 }, trot: { ...TROT, T: .72, reach: .74, lift: .24, nod: 1 }, run: { ...RUN, T: .5, duty: .19, reach: .94, tuck: 11, pitch: 8, lift: .34, bob: [.1, 1, .97] } },
  doe: { rig: deer, walk: { ...WALK, T: 1.14, reach: .72, nod: 6 }, trot: { ...TROT, T: .66, reach: .74, lift: .26, nod: 1 }, run: { ...RUN, T: .45, duty: .19, reach: .94, tuck: 13, pitch: 9, lift: .36, bob: [.12, 1, .97] } },
  wolf: { rig: dog, walk: { ...WALK, T: .98, nod: 3 }, trot: { ...TROT, T: .54 }, run: { ...RUN, T: .4, duty: .22, reach: 1.08, tuck: 17 } },
  fox: { rig: dog, walk: { ...WALK, T: .74, tail: 10 }, trot: { ...TROT, T: .42, tail: 26 }, run: { ...RUN, T: .34, reach: 1.1, tuck: 19 } },
  bear: { rig: dog, walk: { ...WALK, T: 1.35, duty: .68, reach: .78, roll: 4.5, yaw: 4.5, nod: 5, lift: .09, fold: [40, 24], tail: 0 }, trot: { ...TROT, T: .78, duty: .5, bob: [.02, 2, .47], lift: .13, roll: 3, tail: 0 }, run: { ...RUN, T: .56, duty: .34, reach: 1.02, pitch: 9, tuck: 14, bob: [.05, 1, .95], fold: [70, 48], tail: 0 } },
  goat: { rig: dog, walk: { ...WALK, T: .84, reach: .74, nod: 5, tail: 0 }, trot: { ...TROT, T: .5, reach: .74, tail: 10 }, run: { ...RUN, T: .4, reach: .9, bob: [.08, 1, .97], tail: 20 } } };
// The skeleton as it stands: where every joint is, and how it is turned.
function stance(root, clips) {
  const m = new T.AnimationMixer(root), idle = clips.find(a => a.name === 'idle'); if (idle) { m.clipAction(idle).play(); m.update(0); } root.updateMatrixWorld(true); const B = {}, low = {}; let floor = 1e9;
  root.traverse(o => { if (o.isBone) { const e = { o, p: o.getWorldPosition(V()), q: o.getWorldQuaternion(Q()), l: o.quaternion.clone(), t: o.position.clone(), up: o.parent.isBone ? o.parent.name : null, pm: o.parent.matrixWorld.clone(), pq: o.parent.getWorldQuaternion(Q()) }; B[o.name] = e; } });
  const v = V(); root.traverse(o => { if (!o.isSkinnedMesh) return; o.skeleton.update(); const P = o.geometry.attributes.position, J = o.geometry.attributes.skinIndex, W = o.geometry.attributes.skinWeight; for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i); o.applyBoneTransform(i, v); v.applyMatrix4(o.matrixWorld); if (v.y < floor) floor = v.y; let b = 0; for (let k = 1; k < 4; k++) if (W.getComponent(i, k) > W.getComponent(i, b)) b = k; const n = o.skeleton.bones[J.getComponent(i, b)].name; if (!low[n] || v.y < low[n].y) low[n] = v.clone(); } });
  m.stopAllAction(); m.uncacheRoot(root); return { B, low, floor };
}
const jumps = { stag: 1, doe: 1 }, RIG = { hare: { spine: ['Spine', 'Spine001'], neck: ['Neck'], head: 'Head' }, squirrel: dog }, known = {}; for (const k in GAITS) RIG[k] = GAITS[k].rig;
export const learn = (kind, root, clips) => known[kind] || (known[kind] = stance(root, clips));
// Bend two bones from A so that their end reaches C. Everything happens in the plane the leg swings in.
function bend(A, C, l1, l2, side) { const y = C[0] - A[0], z = C[1] - A[1], full = (l1 + l2) * .9985; let d = Math.hypot(y, z); const over = d > full; d = clamp(d, Math.abs(l1 - l2) * 1.02 + 1e-4, full); const e = dn(y, z), a = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * side, u = e + a, E = [A[0] - Math.cos(u) * l1, A[1] + Math.sin(u) * l1], c = [A[0] - Math.cos(e) * d, A[1] + Math.sin(e) * d]; return { u, w: dn(c[0] - E[0], c[1] - E[1]), c, over }; }
export function make(kind, gait, root, clips) {
  const K = GAITS[kind], g = K && K[gait]; if (!g) return null; const R = learn(kind, root, clips), { B, low, floor } = R, rig = K.rig, N = 28, names = [rig.root, ...rig.spine, ...rig.neck, rig.head, ...rig.tail].filter(n => B[n]);
  const legs = [['hind', 'L'], ['fore', 'L'], ['hind', 'R'], ['fore', 'R']].map(([k, s], i) => { const n = rig[k](s), P = q => B[q] && B[q].p, a = P(n.a), b = P(n.b), c = P(n.c), end = n.d ? P(n.d).clone() : low[n.c].clone(); return { k, n, i, a, b, c, end, l1: Math.hypot(b.y - a.y, b.z - a.z), l2: Math.hypot(c.y - b.y, c.z - b.z), l3: Math.hypot(end.y - c.y, end.z - c.z), r1: dn(b.y - a.y, b.z - a.z), r2: dn(c.y - b.y, c.z - b.z), r3: dn(end.y - c.y, end.z - c.z), side: k === 'hind' ? (n.d ? 1 : -1) : (n.d ? -1 : 1), up: k === 'hind' ? rig.root : rig.spine[1], fold: g.fold[k === 'hind' ? 1 : 0] * D2 }; });
  const leg = (legs[0].a.y + legs[1].a.y) / 2 - floor, S = g.reach * leg, vel = S / (g.duty * g.T), mid = V(0, (B[rig.root].p.y + B[rig.spine[1]].p.y) / 2, (legs[0].a.z + legs[1].a.z) / 2);
  const track = {}, put = (n, q) => (track[n] = track[n] || []).push(q.x, q.y, q.z, q.w), slide = {}, hip = [];
  for (let f = 0; f <= N; f++) {
    const t = f / N % 1, c1 = Math.cos(TAU * t), s1 = Math.sin(TAU * t), W = {}, D = {}, bob = (g.bob[0] * Math.cos(TAU * g.bob[1] * (t - g.bob[2])) - g.low) * leg;
    // the body: nose up while the hind legs push, back arched when all four feet are gathered
    const pit = -g.pitch * Math.cos(TAU * (t - .3)) * D2, tuck = g.tuck * Math.cos(TAU * (t - .98)) * D2, roll = g.roll * Math.cos(TAU * (t - .3)) * D2, yaw = g.yaw * Math.cos(TAU * (t + .02)) * D2, turn = (p, y, r) => Q().setFromAxisAngle(Y, y).multiply(Q().setFromAxisAngle(Z, r)).multiply(Q().setFromAxisAngle(X, p));
    D[rig.root] = turn(pit - tuck * .66, yaw, roll); D[rig.spine[0]] = turn(pit - tuck * .1, 0, roll * .3); D[rig.spine[1]] = turn(pit + tuck * .55, -yaw * .8, -roll * .7);
    const nod = g.nod * (g.bob[1] === 2 ? Math.cos(TAU * 2 * (t - .06)) : Math.cos(TAU * (t - .62))) * D2; rig.neck.forEach((n, i) => { const k = (i + 1) / rig.neck.length; D[n] = turn(pit * (.7 - .4 * k) + tuck * .3 * (1 - k) + nod * k + (g.neck || 0) * D2, -yaw * .3 * (1 - k), 0); }); D[rig.head] = turn(pit * .25 - nod * .35, 0, 0);
    rig.tail.forEach((n, i) => { const k = (i + 1) / 3, w = g.tail > 30 ? 1 : 2; D[n] = turn((g.tail * (1 + k * .5) + (4 + g.tail * .16) * Math.cos(TAU * w * (t - .12 - k * .16))) * D2, Math.cos(TAU * (t - .1 - k * .2)) * (g.tail > 30 ? 2 : 5) * D2 * k, 0); });
    // where the joints of the body end up: it turns round its middle, not round the hips
    const off = B[rig.root].p.clone().sub(mid); W[rig.root] = mid.clone().add(V(0, bob, 0)).add(off.applyQuaternion(turn(pit, 0, 0))); if (g.tuck) W[rig.root].y -= Math.cos(TAU * (t - .98)) * .012 * leg;
    for (const n of names.slice(1)) { const u = B[n].up; W[n] = B[n].p.clone().sub(B[u].p).applyQuaternion(D[u]).add(W[u]); }
    for (const L of legs) {
      const s = fr(t - g.land[L.i]), on = s < g.duty, u = on ? s / g.duty : (s - g.duty) / (1 - g.duty), cz = L.a.z + (g.ahead || 0) * leg * (L.k === 'hind' ? 1 : .3) - (L.k === 'hind' ? .06 : .02) * leg; let z, y = 0, fold = 0;
      if (on) z = S * (.5 - u); else { const m = -vel * g.T * (1 - g.duty), h1 = u * u * (3 - 2 * u); z = -S / 2 + S * h1 + m * (u * (1 - u) * (1 - u) - u * u * (1 - u)); const pk = Math.sin(Math.PI * Math.pow(u, .82)); y = g.lift * leg * pk; fold = L.fold * Math.pow(Math.sin(Math.PI * Math.pow(u, L.k === 'hind' ? .62 : .7)), 1.2); }
      // the shoulder blade glides; deer have no bone for it, so the whole leg is moved instead
      const lean = z / leg, up = L.up; let A = L.a.clone(); if (L.n.s) { const th = -lean * 24 * D2; D[L.n.s] = Q().setFromAxisAngle(X, th); W[L.n.s] = B[L.n.s].p.clone().sub(B[up].p).applyQuaternion(D[up]).add(W[up]); A = L.a.clone().sub(B[L.n.s].p).applyQuaternion(D[L.n.s]).add(W[L.n.s]); } else { A.sub(B[up].p).applyQuaternion(D[up]).add(W[up]); if (L.n.slide) A.add(V(0, (on ? 0 : .02) * leg, lean * .17 * leg)); }
      // the last bone of the leg: it leans with the leg, tips over its toes when it pushes off, and folds back in the air
      const push = on ? sm(.62, 1, u) : 1 - sm(0, .35, u), a3 = L.r3 + clamp(lean, -.6, .6) * .75 - push * (L.n.d ? .34 : .5) - fold, ty = (on ? 0 : y + L.l3 * (1 - Math.cos(fold)) * .8), hx = [L.end.y + ty + (L.n.d ? push * .016 * leg : 0), cz + z + (L.end.z - L.a.z) * (L.k === 'hind' ? .25 : .5)]; let C = [hx[0] + Math.cos(a3) * L.l3, hx[1] - Math.sin(a3) * L.l3], r = bend([A.y, A.z], C, L.l1, L.l2, L.side), last = a3; if (r.over) { const q = dn(hx[0] - r.c[0], hx[1] - r.c[1]); last = on ? q : a3; }
      const want = L.end.x * (gait === 'run' ? .72 : .62) - (A.x + (L.end.x - L.a.x)), rho = Math.atan2(want, A.y - floor), rz = Q().setFromAxisAngle(Z, rho), T3 = [r.u - L.r1, r.w - L.r2, last - L.r3]; [L.n.a, L.n.b, L.n.c].forEach((n, i) => { D[n] = rz.clone().multiply(Q().setFromAxisAngle(X, -T3[i])); });
      if (L.n.d) { const tip = on ? -push * .5 : -fold * .7 - (1 - sm(0, .3, u)) * .5 + sm(.6, .95, u) * .22 * (1 - sm(.95, 1, u)); D[L.n.d] = rz.clone().multiply(Q().setFromAxisAngle(X, -tip)); }
      if (L.n.slide) { const M = B[L.n.a] , wq = D[up].clone().multiply(B[up].q).invert(), sc = V().setFromMatrixScale(M.pm); (slide[L.n.a] = slide[L.n.a] || []).push(...A.clone().sub(W[up]).applyQuaternion(wq).divide(sc).toArray()); }
    }
    for (const n in B) { const b = B[n], d = D[n]; if (!d) { put(n, b.l); continue; } const pd = b.up && D[b.up], pw = pd ? pd.clone().multiply(b.pq) : b.pq.clone(); put(n, pw.invert().multiply(d.clone().multiply(b.q))); }
    const r0 = B[rig.root]; hip.push(...W[rig.root].clone().applyMatrix4(r0.pm.clone().invert()).toArray());
  }
  const times = Array.from({ length: N + 1 }, (_, i) => i / N * g.T), tr = Object.entries(track).map(([n, a]) => new T.QuaternionKeyframeTrack(n + '.quaternion', times, a)); tr.push(new T.VectorKeyframeTrack(rig.root + '.position', times, hip)); for (const n in slide) tr.push(new T.VectorKeyframeTrack(n + '.position', times, slide[n])); const clip = new T.AnimationClip(gait, g.T, tr); clip.speed = vel; return clip;
}
// Adds the three gaits to an animal's own clips. The old walk and run make room for them.
export function gaits(kind, root, clips) { if (!GAITS[kind]) return clips; const out = clips.filter(c => c.name !== 'walk' && c.name !== 'run'), old = clips.find(c => c.name === 'run'); for (const n of ['walk', 'trot', 'run']) { const c = make(kind, n, root, clips); if (c) out.push(c); } if (old && jumps[kind]) { old.name = 'bound'; out.push(old); } return out; }
// On top of the clips: the back bends into a turn, the head turns to look at something, the ears flick.
export class Poise {
  constructor(kind, body) {
    const R = RIG[kind], S = known[kind]; this.on = !!(R && S); if (!this.on) return; const bone = {}; body.traverse(o => { if (o.isBone) bone[o.name] = o; }); this.J = []; this.yaw = this.pit = this.bend = this.dip = 0; this.ears = [];
    const add = (n, k) => { const o = bone[n], b = S.B[n]; if (!o || !b) return; const i = b.pq.clone().invert(); this.J.push({ o, k, y: Y.clone().applyQuaternion(i), x: X.clone().applyQuaternion(i), a: o.quaternion.clone(), b: Q().set(0, 0, 0, 0) }); }, n = R.neck.length;
    R.spine.forEach((q, i) => add(q, [i ? .3 : .5, 0, 0])); R.neck.forEach(q => add(q, [.28 / n, .62 / n, 1 / n])); add(R.head, [.1, .38, -.45]); for (const [n, s] of [['Head_L001', 1], ['Head_R001', -1]]) { const o = bone[n], b = S.B[n]; if (o && b) this.ears.push({ o, s, y: Y.clone().applyQuaternion(b.pq.clone().invert()), a: Q(), b: Q().set(0, 0, 0, 0), t: Math.random() * 3, v: 0, w: 0 }); }
  }
  // yaw, pit: where to look, seen from the body (0 is straight ahead). bend: how hard it turns. dip: neck down, as when walking and grazing.
  set(dt, yaw, pit, bend, dip = 0, ear = 0, f = 4.5) {
    if (!this.on) return; const e = 1 - Math.exp(-dt * f), g = 1 - Math.exp(-dt * 6); this.yaw += (clamp(yaw, -1.55, 1.55) - this.yaw) * e; this.pit += (clamp(pit, -.6, .6) - this.pit) * e; this.bend += (clamp(bend, -.75, .75) - this.bend) * g; this.dip += (dip - this.dip) * (1 - Math.exp(-dt * 2.4));
    for (const j of this.J) { const q = j.o.quaternion; if (q.equals(j.b)) q.copy(j.a); else j.a.copy(q); const y = this.bend * j.k[0] + this.yaw * j.k[1], x = this.dip * j.k[2] - this.pit * j.k[1]; if (Math.abs(x) > 1e-4) q.premultiply(q1.setFromAxisAngle(j.x, x)); if (Math.abs(y) > 1e-4) q.premultiply(q1.setFromAxisAngle(j.y, y)); j.b.copy(q); }
    for (const r of this.ears) { r.t -= dt; if (r.t < 0) { r.t = .3 + Math.random() * 3.4; r.w = Math.random() < .5 ? 0 : (Math.random() * 1.5 - .5) * (1 - ear) + ear * .3; } r.v += (r.w - r.v) * (1 - Math.exp(-dt * 16)); const q = r.o.quaternion; if (q.equals(r.b)) q.copy(r.a); else r.a.copy(q); q.premultiply(q1.setFromAxisAngle(r.y, r.v * r.s)); r.b.copy(q); }
  }
}
const q1 = Q();
// Change from one gait to another without a stumble: the new one starts at the same point of the stride.
export function stride(from, to) { if (!from || !to || !from.getClip().speed || !to.getClip().speed) return; to.time = from.time / from.getClip().duration % 1 * to.getClip().duration; }
