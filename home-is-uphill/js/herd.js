// What the deer and the hares do all day: graze, wander, listen for each other, and run when they must.
import * as T from '../vendor/three.module.js';
import { clone } from '../vendor/SkeletonUtils.js';
import { Poise, stride } from './motion.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), hyp = Math.hypot, turnTo = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a)), R = Math.random, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const HOP = { len: 1, far: .95 }, BOUND = 7.8; // a hare's hop, and how fast a deer goes while it bounds
// One animal in the world, from its place in the list.
export function wakeUp(W, i, KIND) {
  const s = W.list[i], L = W.lib[s.kind]; if (!L) return null; const K = KIND[s.kind], g = new T.Group(), body = clone(L.g.scene);
  if (!L.k) { L.g.scene.updateMatrixWorld(true); const b = new T.Box3(), v = V(); L.g.scene.traverse(o => { if (o.isSkinnedMesh) { o.skeleton.update(); const P = o.geometry.attributes.position; for (let j = 0; j < P.count; j += 3) { v.fromBufferAttribute(P, j); o.applyBoneTransform(j, v); b.expandByPoint(v.applyMatrix4(o.matrixWorld)); } } }); const z = b.getSize(V()); L.k = K.tall / z.y; L.y = b.min.y; L.c = b.getCenter(V()); L.z = z; }
  body.scale.multiplyScalar(L.k); body.position.set(-L.c.x * L.k, -L.y * L.k, -L.c.z * L.k); g.add(body); const m = new T.AnimationMixer(body), A = {}; for (const k in L.clips) A[k] = m.clipAction(L.clips[k]);
  const sp = {}; for (const k of ['walk', 'trot', 'run']) sp[k] = A[k] && L.clips[k].speed ? L.clips[k].speed * L.k : 0;
  const a = { i, s, K, g, body, mix: m, A, sp, x: s.x, z: s.z, hx: s.x, hz: s.z, yaw: s.yaw, aim: s.yaw, mood: 'eat', w: 0, t: s.seed % 5, till: 4 + s.seed % 7, v: 0, go: 0, yr: 0, up: 1, dl: 0, think: 0, hop: -1, poise: new Poise(s.kind, body), hare: s.kind === 'hare' };
  A.eat.play(); A.eat.time = s.seed % 3; a.now = 'eat'; g.position.set(a.x, W.land.at(a.x, a.z), a.z); g.rotation.order = 'YXZ'; g.rotation.y = a.yaw; W.scene.add(g); W.live.set(i, a); return a;
}
export function play(a, k, f = .35, once) { if (a.now === k || !a.A[k]) return; const n = a.A[k], o = a.A[a.now]; n.reset(); n.timeScale = 1; n.setLoop(once ? T.LoopOnce : T.LoopRepeat); n.clampWhenFinished = !!once; stride(o, n); n.fadeIn(f).play(); if (o) o.fadeOut(f); a.now = k; }
// The best way to go from here: away from danger, round trees, not into water or up a cliff, and not along the trail.
function way(W, a, d, wide, from) {
  let b = d, bs = -1e9; const L = W.land, y0 = L.at(a.x, a.z); for (const o of [0, .35, -.35, .7, -.7, 1.1, -1.1, 1.6, -1.6, 2.2, -2.2]) { if (Math.abs(o) > wide) continue; let s = -Math.abs(o) * 1.6 - Math.abs(turnTo(a.yaw, d + o)) * .5, h = y0; for (const r of [2.5, 5, 9, 14, 20, 27]) { const x = a.x + Math.sin(d + o) * r, z = a.z + Math.cos(d + o) * r, y = L.at(x, z), k = r < 10 ? 1 : .5; if (y < 1.5) s -= 9 * k; s -= Math.abs(y - h) / 3.5 * 2.2 * k; h = y; if (r < 15 && tree(W, x, z, r < 6 ? 1.15 : 1.6)) s -= 3.2 * k; if (L.path(x, z) < 4) s -= .8; if (from && hyp(x - from.x, z - from.z) < 7) s -= 5; } if (s > bs) { bs = s; b = d + o; } }
  return b;
}
function tree(W, x, z, m) { if (!W.trees) return null; const c = Math.floor(x / 32), d = Math.floor(z / 32); for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const l = W.trees.get((c + i) + ',' + (d + j)); if (l) for (const o of l) if (Math.abs(o.x - x) < m && Math.abs(o.z - z) < m) return o; } return null; }
const mood = (a, m) => { a.mood = m; a.t = 0; };
// Off it goes. The others in the herd follow, one after another.
export function bolt(W, a, from, dl = 0) { if (a.mood === 'run' || a.mood === 'fall') return; mood(a, 'run'); a.dl = dl; a.from = { x: from.x, z: from.z }; a.aim = way(W, a, Math.atan2(a.x - from.x, a.z - from.z), 1.7, from); a.think = .5; a.zig = R() < .5 ? 1 : -1; a.hop = -1; a.w = 1.2; a.leaps = a.hare ? 0 : 1.1 + R() * 1.2; }
export const alarm = (W, a, at) => { bolt(W, a, at, 0); for (const b of W.live.values()) if (b !== a && hyp(b.x - a.x, b.z - a.z) < 26) bolt(W, b, at, .12 + R() * .4); };
// Somebody is looking at it along an arrow or a barrel: a few slow steps, then it stands and listens, then a few more.
function listen(a, dt, long) { const q = a.ears || (a.ears = { on: 0, t: .35 + R() * .6 }); if ((q.t -= dt) <= 0) { q.on ^= 1; q.t = q.on ? (2.2 + R() * 1.6) * long : 1 + R() * 1.1; } return q.on; }
// at: the player. v: how fast they move. d: how far away. worry: how much more it minds each second.
export function step(W, a, dt, at, v, d, worry, out) {
  a.t += dt; const L = W.land, face = Math.atan2(at.x - a.x, at.z - a.z), rel = turnTo(a.yaw, face); let dip = 0, look = 0, pit = 0, ear = 0, turn = 0; a.eye = Math.max(0, (a.eye || 0) - dt); const eyed = a.eye > 0, stop = eyed && a.mood !== 'fall' ? listen(a, dt, W.long || 1) : 0; if (!eyed) a.ears = null;
  if (a.mood !== 'run' && a.mood !== 'fall') {
    const was = a.w; a.w = clamp(a.w + (worry || -.16) * dt, 0, 1.2); if (a.w > 1) { out('bolt', a); alarm(W, a, at); }
    // when one lifts its head, the others do too, a moment later
    if (was <= .34 && a.w > .34) { if (!a.hare && R() < .7) out('bark', a); for (const b of W.live.values()) if (b !== a && b.s.kind !== 'hare' === !a.hare && hyp(b.x - a.x, b.z - a.z) < 20 && b.w < .3) b.heard = .25 + R() * .8; } if (a.heard && (a.heard -= dt) <= 0) { a.heard = 0; a.w = Math.max(a.w, .42); }
  }
  if (a.mood === 'eat') { a.go = 0; if (a.w > .34) mood(a, 'alert'); else if (a.t > a.till) { a.t = 0; const k = R(); if (k < .3) { a.till = 3 + R() * 3; play(a, a.A.look ? 'look' : 'idle', .7); } else if (k < .42) { a.till = 3 + R() * 4; play(a, 'idle', .7); } else { a.till = 5 + R() * 8; wander(W, a); } } else if (a.v < .06 && a.hop < 0 && a.now !== 'eat' && (a.now === 'walk' || a.now === 'trot' || a.now === 'hop' || a.now === 'run')) play(a, 'eat', .6); }
  if (a.mood === 'wander') { dip = a.hare ? 0 : .42; if (a.w > .34) mood(a, 'alert'); else { const q = hyp(a.tx - a.x, a.tz - a.z); a.aim = Math.atan2(a.tx - a.x, a.tz - a.z); a.go = a.hare || stop ? 0 : clamp(q * .9, .25, a.sp.walk * (eyed ? .55 : .8)); if (stop) { a.t -= dt; look = clamp(rel, -1.4, 1.4); dip = 0; if (a.v < .06 && a.hop < 0) play(a, a.hare || !a.A.look ? 'idle' : 'look', .35); } else if (a.hare && a.hop < 0 && (a.rest = (a.rest || 0) - dt) < 0) leap(a); if (q < (a.hare ? .7 : .35) || a.t > 14) { mood(a, 'eat'); a.till = 5 + R() * 8; play(a, 'eat', .7); } } }
  else if (a.mood === 'alert') {
    ear = 1; a.go = 0; look = rel; pit = .1; if (a.hare) { if (a.hop < 0) play(a, d > 13 ? 'idle' : 'hop', .25); if (a.now === 'hop' && a.hop < 0) { a.A.hop.time = .02; a.A.hop.timeScale = 0; } } else { play(a, 'idle', .3); if (Math.abs(rel) > 1.35 && a.w < .9) { a.aim = face; a.go = .16; turn = .9; } }
    if (a.fled) { a.w = Math.max(a.w, .3); if (a.t > a.fled) { a.fled = 0; if (!a.hare) a.t = 99; } } if (a.w < .15) { mood(a, 'eat'); a.till = 5 + R() * 6; play(a, 'eat', .8); } else if (a.t > 6 + a.s.seed % 4 && a.w < .8 && d < 34 && !a.hare) { mood(a, 'leave'); const b = way(W, a, face + Math.PI, 1.2, at), r = 11 + R() * 8; a.tx = a.x + Math.sin(b) * r; a.tz = a.z + Math.cos(b) * r; } }
  else if (a.mood === 'leave') { ear = 1; const q = hyp(a.tx - a.x, a.tz - a.z); a.aim = Math.atan2(a.tx - a.x, a.tz - a.z); a.go = stop ? 0 : a.sp.walk * (eyed ? .7 : a.w > .6 ? 1.5 : 1.05); if (stop) { a.t -= dt; if (a.v < .06) play(a, 'idle', .35); } if (stop || Math.sin(a.t * .9) > .35) look = clamp(rel, -1.4, 1.4); if (q < 1 || a.t > 15) { a.hx = a.x; a.hz = a.z; mood(a, 'alert'); } }
  else if (a.mood === 'run') {
    if (a.t > a.dl) {
      a.think -= dt; a.gone = 1; const f = a.from, away = Math.atan2(a.x - at.x, a.z - at.z), K = a.K, dash = a.t - a.dl; if (a.think < 0 && !(a.hold > 0)) { if (a.hare) { a.zig *= -1; a.think = .45 + R() * .55; a.aim = way(W, a, away + a.zig * (d < 22 ? .75 : .3), 1.1, at); } else { a.think = .42; const pal = W.lead(a); a.aim = way(W, a, pal ? pal.aim : away + turnTo(away, a.aim) * .6, 1.6, at); } } a.hold = Math.max(0, (a.hold || 0) - dt); void f;
      const slack = eyed && dash > (a.loud ? 2.3 : 1.1) && d > (a.hare ? 8 : 13); a.tire = slack ? (a.tire || 0) + dt : 0; const far = d > (a.hare ? 34 : 62) || dash > 12 || a.tire > .8; a.go = far ? 0 : K.run * (slack ? .45 : a.hare ? 1 : dash < a.leaps ? .82 : 1); a.ease = far; if (far && a.v < .4) { a.hx = a.x; a.hz = a.z; a.s.x = a.x; a.s.z = a.z; a.w = .5; a.fled = a.tire > 0 ? (2.8 + R() * 1.8) * (W.long || 1) : 0; a.tire = a.loud = 0; mood(a, 'alert'); } }
    else { ear = 1; look = rel; } }
  else if (a.mood === 'fall') a.go = 0;
  // ---- moving
  const up = a.mood === 'run' ? 17 : 2.6, down = a.mood === 'fall' ? 9 : a.ease ? 4.2 : 3.2; a.v += clamp(a.go - a.v, -dt * down, dt * up); if (a.mood !== 'run') a.ease = 0; if (a.v < .03 && a.go < .01) a.v = 0;
  let v1 = a.v; if (a.hop >= 0) { const f0 = a.hop, f1 = a.hop = Math.min(1, a.hop + dt * 1.25), E = q => sm(.14, .72, q); v1 = (E(f1) - E(f0)) * a.far / Math.max(dt, 1e-4); if (a.hop >= 1) { a.hop = -1; a.rest = R() < .5 ? .12 : .5 + R() * 1.6; } }
  if ((v1 > .1 || turn) && a.mood !== 'fall') { const w = turnTo(a.yaw, a.aim), r = turn || (a.hare ? 7 : a.v > 4 ? 2.7 : a.v > 1.6 ? 2.2 : 1.5); a.yaw += clamp(w * 5, -r, r) * dt; }
  if (v1 > .02) { const x = a.x + Math.sin(a.yaw) * v1 * dt, z = a.z + Math.cos(a.yaw) * v1 * dt, y = L.at(x, z), o = tree(W, x, z, .75); if (y < 1 || Math.abs(y - L.at(a.x, a.z)) > v1 * dt * 1.9 + .004) { a.aim += dt * 5 * (a.zig || 1); a.v *= 1 - dt * 2; if (a.mood === 'wander' || a.mood === 'leave') a.t = 99; } else { a.x = x; a.z = z; } if (o) { const q = hyp(a.x - o.x, a.z - o.z) || 1, k = .5 + .1 * o.s; if (q < k + .25) { a.x = o.x + (a.x - o.x) / q * (k + .25); a.z = o.z + (a.z - o.z) / q * (k + .25); } } }
  // ---- which gait
  if (a.hare) { if (a.mood === 'run' && a.v > .8) { play(a, 'run', .1); a.A.run.timeScale = clamp(a.v * .667 / 2.3, .8, 2.5); } else if (a.mood === 'run' && a.now === 'run') play(a, 'idle', .25); }
  else if (a.mood !== 'fall' && (a.v > .1)) { const S = a.sp, bound = a.mood === 'run' && a.t - a.dl < a.leaps && a.go > 1; let n = bound ? 'bound' : a.v < S.walk * (a.now === 'walk' ? 1.7 : 1.4) ? 'walk' : a.v < S.trot * (a.now === 'run' ? 1.25 : 1.5) ? 'trot' : 'run'; if (!a.A[n]) n = 'run'; play(a, n, n === 'bound' || a.now === 'bound' ? .12 : .18); a.A[n].timeScale = n === 'bound' ? clamp(a.v / BOUND, .7, 1.25) : clamp(a.v / S[n], .3, 2); }
  else if (a.mood === 'run' && a.go < .1 && a.v < .1) play(a, 'idle', .3);
  a.mix.update(dt); const y0 = a.old === undefined ? 0 : turnTo(a.old, a.yaw) / Math.max(dt, 1e-3); a.old = a.yaw; a.yr += (clamp(y0, -5, 5) - a.yr) * Math.min(1, dt * 7); if (Math.abs(look) > 2) look = Math.sign(look) * 1.5; a.poise.set(dt, look, pit, a.yr * .2, dip, ear);
  // ---- lying on the slope of the ground, leaning into the turn
  const g = a.g, y = L.at(a.x, a.z), e = a.K.tall * .4, sl = Math.atan2(L.at(a.x + Math.sin(a.yaw) * e, a.z + Math.cos(a.yaw) * e) - L.at(a.x - Math.sin(a.yaw) * e, a.z - Math.cos(a.yaw) * e), 2 * e); g.position.set(a.x, g.position.y + (y - g.position.y) * Math.min(1, dt * 16), a.z); a.sl = a.sl === undefined ? sl : a.sl + (sl - a.sl) * Math.min(1, dt * 8); g.rotation.set(-a.sl, a.yaw, clamp(-a.yr * v1 * .014, -.28, .28));
}
function leap(a) { a.hop = 0; a.far = HOP.far * (.6 + R() * .5); a.now = ''; for (const k in a.A) if (k !== 'hop') a.A[k].fadeOut(.12); const n = a.A.hop; n.reset(); n.setLoop(T.LoopOnce); n.clampWhenFinished = true; n.timeScale = 1.25; n.fadeIn(.1).play(); a.now = 'hop'; }
// A few steps to the next good tuft, never far from where it lives, or from the others.
function wander(W, a) { const L = W.land; for (let q = 0; q < 8; q++) { const p = W.lead(a), hx = p ? p.x : a.hx, hz = p ? p.z : a.hz, b = a.yaw + (R() - .5) * 2.4, r = a.hare ? 1.4 + R() * 2.4 : 1.6 + R() * 3.6, x = a.x + Math.sin(b) * r, z = a.z + Math.cos(b) * r, y = L.at(x, z); if (y < 2 || Math.abs(y - L.at(a.x, a.z)) > r * .5 || L.path(x, z) < 4 || tree(W, x, z, 1.4) || hyp(x - hx, z - hz) > (a.hare ? 8 : 11)) continue; a.tx = x; a.tz = z; a.rest = 0; mood(a, 'wander'); return; } play(a, a.now === 'eat' ? 'idle' : 'eat', .6); }
