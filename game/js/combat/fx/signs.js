// The one strong shape of a move: what you recognise in half a second. cast.js calls these at the moment of the strike, moments.js calls hang() while a move gathers.
// Every entry is optional. k = kit of the class (colours of the creature included), X = the Show of cast.js, s = scale.
import * as THREE from 'three';
import { T, S } from './atlas.js';
import { SHAPE } from './shades.js';

const V = () => new THREE.Vector3(), a = V(), b = V(), c = V(), v = V(), r = V(), u = V(), UP = new THREE.Vector3(0, 1, 0), TAU = 6.28318, R = (x, y) => x + Math.random() * (y - x);
/** right, up and away of the camera */
function eye(f) { const e = f.g.camera?.matrixWorld?.elements; if (e) { r.set(e[0], e[1], e[2]).normalize(); u.set(e[4], e[5], e[6]).normalize(); } else { r.set(1, 0, 0); u.set(0, 1, 0); } }
/** flat direction from the camera to a point */
function away(f, x, z, out) { const p = f.g.camera?.position; out.set(x - (p?.x ?? x), 0, z - (p?.z ?? z - 1)); return out.lengthSq() > 1e-4 ? out.normalize() : out.set(0, 0, 1); }
/** a tongue of shadow, water or flame: rises and bends */
function lick(f, P, x, y, z, h, w, yaw, lean, life, delay = 0) { const sx = Math.sin(yaw), cz = Math.cos(yaw), q = R(-0.35, 0.35) * h; a.set(x, y - 0.05, z); b.set(x + sx * lean * h * 0.2 + cz * q, y + h * 0.35, z + cz * lean * h * 0.2 - sx * q); c.set(x + sx * lean * h * 0.55 - cz * q, y + h * 0.75, z + cz * lean * h * 0.55 + sx * q); v.set(x + sx * lean * h, y + h, z + cz * lean * h); return f.strands.curve({ ...P, amp: 0 }, a, b, c, v, life, delay, 1, w); }
export { lick, eye };

/** which beast a creature sends out in its finisher */
const BEAST = { dark_02: 'bat', dark_04: 'bat', dark_10: 'eagle' };
const beastOf = (A) => SHAPE[BEAST[A?.view?.info?.id || A?.id] || (A?.medium === 'air' ? 'bat' : 'wolf')];
/** something huge that is held over a spot and falls: the black moon */
const LONG = 30;
function moon(f, k, x, y, z, rad, life = LONG, o = {}) { const D = f.domes, i = D.add(k.core, x, y, z, o.from ?? 0.05, rad, life, { mode: 2 }), g = D.pool.gen[i], q = i * D.pool.F; return { move: (X, Y, Z) => D.move(i, g, X, Y, Z), size: (s) => { if (D.pool.gen[i] === g) { D.pool.data[q + 5] = s; D.pool.mark(i); } }, end: (t = 0.24) => D.finish(i, g, t) }; }
/** the crescent that stays in the air for a moment where a blow went through */
function cut(f, k, x, y, z, s, q = R(-0.9, 0.9), life = 0.42) { eye(f); a.copy(r).multiplyScalar(Math.cos(q)).addScaledVector(u, Math.sin(q)); b.copy(r).multiplyScalar(-Math.sin(q)).addScaledVector(u, Math.cos(q)); c.set(x, y, z).addScaledVector(b, -0.62 * s); f.strands.arc({ ...k.blade, taper: 1, grow: 0.22, tail: 0.6 }, c, a, b, 1.2 * s, 0.46 * s, 0.25, 2.9, life); }

const dark = {
  cut,
  /** the hit: a white flash, a ring, the cut, ink that splashes away and feathers */
  hit(f, k, x, y, z, s, p) {
    f.sprites.spray({ tile: T.glint, life: [0.15, 0.15], size: [1.25, 1.25], grow: 0.4, a: k.c('hot', 1.8), b: [2, 2, 2.1], add: 1, fade: 0.02, over: 0 }, x, y, z, 1, s); cut(f, k, x, y, z, s * (p > 0.75 ? 1 : 0.7)); if (p < 0.6) return;
    f.hoops.add({ ...k.hoopLit, fade: 0.3 }, x, y, z, null, 0.3 * s, 1.75 * s, 0.34); const n = p > 1 ? 6 : 4, q0 = R(0, TAU); eye(f); const rx = r.clone(), ux = u.clone(); for (let i = 0; i < n; i++) { const q = q0 + i / n * TAU + R(-0.3, 0.3), l = s * R(0.9, 1.5), cx = Math.cos(q), sy = Math.sin(q); a.set(x, y, z); v.copy(a).addScaledVector(rx, cx * l).addScaledVector(ux, sy * l); b.copy(a).lerp(v, 0.35).addScaledVector(rx, -sy * l * 0.18).addScaledVector(ux, cx * l * 0.18); c.copy(a).lerp(v, 0.7).addScaledVector(rx, sy * l * 0.14).addScaledVector(ux, -cx * l * 0.14); f.strands.curve({ ...k.line, taper: 1, grow: 0.3, tail: 0.35, amp: 0 }, a, b, c, v, 0.42, i * 0.012, 1, 0.24 * s); }
    f.debris.spray({ ...k.grow, shape: 'sphere', lift: 1, size: [0.28, 0.5], speed: [2.6, 6], g: -3.4, life: [0.8, 1.5], spin: [2, 7], vary: 0.2 }, x, y, z, p > 1 ? 7 : 4, s * 0.9);
  },
  /** held over the spot while a slam gathers. returns stop() */
  hang(f, k, at, T0, s) { const q = at(V()), m = moon(f, k, q.x, q.y, q.z, 0.12 * s, T0 + 0.4), J = f.drive(T0 + 0.3, (w) => { at(q); m.size((0.2 + 0.75 * Math.min(1, w * 1.2)) * s); m.move(q.x, q.y, q.z); }); return () => { J.off = true; m.end(0.05); }; },
  /** a finisher gathers: the wings open while the light goes */
  gather(f, k, A, s, T0) { wings(f, k, { A, h: A.height || 1.8, r: A.radius || 0.5, now: () => A.pos }, s * 0.9, T0 + 0.25, T0 * 0.12); },
  /** the black moon falls and breaks, the ground turns to night */
  slam(f, k, p, s, rad, X) {
    const M = 0.62 * s + rad * 0.12, y0 = p.y + 2.3 * s + M, m = moon(f, k, p.x, y0, p.z, M, 1, { from: M * 0.95 }); X.drive(0.075, (w) => m.move(p.x, y0 + (p.y + M * 0.3 - y0) * w * w, p.z), () => { m.move(p.x, p.y + M * 0.3, p.z); m.end(0.36); cut(f, k, p.x, p.y + 1.1 * s, p.z, 1.9 * s, 0.25, 0.4); });
    f.decals.add(28, p.x, p.y, p.z, rad * 0.5, rad * 1.4, 1.05, { a: k.c('main', 1), b: k.c('hot', 1), grow: 0.2, fadeIn: 0.05, fadeOut: 0.45 }); for (let i = 0; i < 5; i++) { const q = i / 5 * TAU + 0.6, d = rad * 0.3, x = p.x + Math.sin(q) * d, z = p.z + Math.cos(q) * d; lick(f, k.line, x, f.floorAt(x, p.y + 1, z), z, s * R(1.5, 2.2), 0.46 * s, q, 0.75, 0.6, 0.06 + 0.02 * (i % 3)); }
  },
  /** a night with stars closes round the caster and bursts */
  burst(f, k, p, s, rad, X) {
    const y = p.y + X.h * 0.45; f.domes.add(k.core, p.x, y, p.z, 0.4 * s, rad * 0.86, 0.52, { mode: 1, flat: 0.85, floor: p.y }); f.decals.add(28, p.x, p.y, p.z, rad * 0.5, rad * 1.35, 1.1, { a: k.c('main', 1), b: k.c('hot', 1), grow: 0.2, fadeIn: 0.05, fadeOut: 0.45 });
    f.after(0.3, () => { f.debris.spray({ ...k.grow, shape: 'sphere', lift: 1, size: [0.4, 0.75], speed: [4, 9], g: -4, life: [0.9, 1.6], spin: [2, 7] }, p.x, y, p.z, 14, 1, null, rad * 0.5); f.hoops.add({ ...k.hoopLit, fade: 0.3 }, p.x, y, p.z, null, rad * 0.7, rad * 1.25, 0.4); for (let i = 0; i < 7; i++) { const q = i / 7 * TAU + 0.3, d = rad * 0.62, x = p.x + Math.sin(q) * d, z = p.z + Math.cos(q) * d; lick(f, k.line, x, f.floorAt(x, p.y + 1, z), z, rad * R(0.26, 0.4), 0.42 * s, q, 1, 0.55, 0.02 * (i % 3)); } }); if (X.o.finisher) wings(f, k, X, s * 1.3, 1.1);
  },
  /** big claws of shadow run over the ground side by side, a crescent flies ahead of them */
  wave(f, k, p, X, s, D, ang, T0) { const w = Math.min(D * 0.42, 1.9 * s + 1.6), i = f.strands.arc({ ...k.blade, taper: 1, grow: 0.12, tail: 0.86 }, a.set(p.x, p.y + 0.75 * s, p.z), X.right, X.dir, w, 0.95 * s, 0.35, 2.79, T0 * 1.05, 0, v.copy(X.dir).multiplyScalar(D / T0 * 0.94));
    eye(f); const n = 5, sp = (D - 1) / T0, sv = V(); for (let j = 0; j < n; j++) { const q = X.yaw + ((j + 0.5) / n - 0.5) * ang * 0.92, sx = Math.sin(q), cz = Math.cos(q), h = (j % 2 ? 0.95 : 1.25) * s, dl = Math.abs(j - 2) * 0.03, x = p.x + sx, z = p.z + cz, across = sx * r.x + cz * r.z, side = Math.abs(across) > 0.25 ? Math.sign(across) : j < 2 ? -1 : 1; sv.set(sx * sp, (f.floorAt(p.x + sx * D, p.y + 1.5, p.z + cz * D) - p.y) / T0, cz * sp); f.shades.add(k.shade, SHAPE.claw, x, p.y + h * 0.86, z, h, h, T0 * 1.12, { vel: sv, flip: side, grow: 0.35, delay: dl }); a.set(x, p.y + 0.25 * s, z); b.copy(a).addScaledVector(sv, T0); if (j % 2 === 0) f.strands.line({ ...k.line, taper: 1, grow: 0.85, tail: 0.2, amp: 0.1 }, a, b, T0 * 1.2, dl + 0.06, 1, 0.5 * s); } return i; },
  /** big crescents fall and stay in the ground for a moment */
  fall(f, k, x, y, z, sx, sz, h, T, size, delay) { const w = 1.05 * size, to = y + w * 0.62; v.set((x - sx) / T, -h / T, (z - sz) / T); eye(f); const tilt = Math.max(-0.6, Math.min(0.6, (v.x * r.x + v.z * r.z) * 0.09)); f.shades.add(k.shade, SHAPE.moon, sx, to + h, sz, w, w, T, { vel: v, roll: 1.57 + tilt, grow: 1, delay }); f.shades.add(k.shade, SHAPE.moon, x, to, z, w, w, 0.75, { roll: 1.57 + tilt, grow: 1, delay: delay + T }); a.set(sx, to + h + w, sz); b.set(x, to + w * 0.4, z); f.strands.line({ ...k.line, taper: 1, grow: 1, tail: 0.2, amp: 0.05 }, a, b, T, delay + 0.03, 1, 0.55 * size); },
  /** claws of shadow close round the target */
  grab(f, k, t, hh, rr, s) { eye(f); const side = r.clone().setY(0).normalize(); for (let i = 0; i < 4; i++) { const sd = i % 2 ? 1 : -1, y = t.y + hh * (0.28 + 0.42 * (i >> 1)), d = rr + 1.5 * s; a.copy(side).multiplyScalar(-sd * (d - rr * 0.95) / 0.2); f.shades.add(k.shade, SHAPE.claw, t.x + side.x * sd * d, y, t.z + side.z * sd * d, 0.85 * s, 0.9 * s, 0.22, { vel: a, flip: -sd, roll: (i >> 1) * 0.5 - 0.1, grow: 0.5, delay: 0.02 + 0.03 * i }); f.shades.add(k.shade, SHAPE.claw, t.x + side.x * sd * rr * 0.95, y, t.z + side.z * sd * rr * 0.95, 0.85 * s, 0.9 * s, 0.62, { flip: -sd, roll: (i >> 1) * 0.5 - 0.1, grow: 1, delay: 0.23 + 0.03 * i }); } },
  /** the full black moon rises behind the caster */
  summon(f, k, p, s, rad, X) {
    const n = away(f, p.x, p.z, V()), M = 1.55 * s, x = p.x + n.x * 1.9 * s, z = p.z + n.z * 1.9 * s, y0 = p.y - M * 0.6, y1 = p.y + Math.max(X.combat ? X.h : 1.4, 1.2) + M * 0.7, m = moon(f, k, x, y0, z, M, 2), H = f.hoops, i = H.add({ ...k.hoopLit, fade: 0.8, reveal: 0.25 }, x, y0, z, null, M * 1.3, M * 1.42, 1.5), g = H.pool.gen[i]; X.drive(1.25, (w) => { const y = y0 + (y1 - y0) * (1 - Math.pow(1 - w, 3)); m.move(x, y, z); H.move(i, g, x, y, z); }, () => m.end(0.3));
    for (let j = 0; j < 7; j++) { const q = j / 7 * TAU; lick(f, k.line, p.x + Math.sin(q) * rad * 0.85, p.y, p.z + Math.cos(q) * rad * 0.85, s * R(0.8, 1.5), 0.38 * s, q, 0.5, 0.9, j * 0.03); }
  },
  /** shadow wings open behind the caster */
  buff(f, k, X, s) { wings(f, k, X, s, 0.95, X.w + 0.05); },
  shield(f, k, X, s) { wings(f, k, X, s * 0.9, 0.6); },
  charge(f, k, X, s) { return bowBlade(f, k, X, s); },
  dash(f, k, X, s) { return bowBlade(f, k, X, s * 0.85); },
  /** the finisher: the shadow itself leaps out in the shape of a beast */
  finisher(f, k, X, s) {
    const p = X.mouth(V()), t = X.aim(V(), Math.min(X.o.range || 9, 12)), d = t.clone().sub(p), L = Math.max(2.5, d.length()), T0 = Math.min(0.5, 0.16 + L * 0.03); eye(f); const flip = d.x * r.x + d.y * r.y + d.z * r.z >= 0 ? 1 : -1, sh = beastOf(X.A), w = 1.75 * s; d.multiplyScalar(1 / T0); d.y += 2.4 * T0; const front = sh === SHAPE.bat;
    f.shades.add(k.shade, sh, p.x, p.y, p.z, w, w, T0 + 0.22, { vel: d, flip, g: -4.8, roll: front ? 0 : 0.12, grow: 0.35 }); for (let i = 1; i < 2; i++) f.shades.add({ ...k.shade, st: 2 }, sh, p.x, p.y, p.z, w * (1 - i * 0.1), w * (1 - i * 0.1), T0 + 0.2, { vel: d, flip, g: -4.8, roll: front ? 0 : 0.12, grow: 0.35, delay: 0.05 * i });
    const q = p.clone(); let last = -1; X.drive(T0, (w_, dt, age) => { q.copy(p).addScaledVector(d, age); q.y -= 2.4 * age * age; const n = Math.floor(age / 0.03); if (n !== last) { last = n; a.copy(d).normalize(); for (const j of [0, 1]) { b.set(q.x + R(-0.4, 0.4) * s, q.y + R(-0.4, 0.5) * s, q.z + R(-0.4, 0.4) * s); v.copy(b).addScaledVector(a, -s * R(1.2, 2)); f.strands.line({ ...k.line, taper: 1, grow: 0.3, tail: 0.3, amp: 0.1 }, b, v, 0.45, 0, 1, 0.3 * s); } } }, () => { cut(f, k, t.x, t.y + 0.5 * s, t.z, 1.5 * s, Math.random() < 0.5 ? -0.75 : 0.75, 0.6); f.debris.spray({ ...k.grow, shape: 'sphere', lift: 1, size: [0.4, 0.8], speed: [3, 8], g: -3, life: [1, 1.8], spin: [2, 7] }, t.x, t.y, t.z, 12, s); });
  },
};
/** two wings that open at the shoulders and leave the body free */
function wings(f, k, X, s, life, delay = 0) { const p = X.now(), l = SHAPE[beastOf(X.A) === SHAPE.bat ? 'leather' : 'wing'], w = (0.85 + X.h * 0.36) * Math.max(1, s * 0.8), y = p.y + X.h * 0.72, o = X.r * 0.42; eye(f); const side = r.clone().setY(0).normalize(), n = away(f, p.x, p.z, V()); for (const sd of [1, -1]) f.shades.add(k.shade, l, p.x + side.x * sd * (o + w * 0.92) + n.x * X.r * 0.7, y + w * 0.5, p.z + side.z * sd * (o + w * 0.92) + n.z * X.r * 0.7, w, w, life, { right: side, flip: sd, hinge: -1.25, grow: 0.55, delay }); }
/** a crescent carried like a bow wave */
function bowBlade(f, k, X, s) {
  const Z = f.strands, W = X.r + 1.0 * s, ax = V(), look = (p) => { const c = f.g.camera?.position; if (!c) return ax.copy(X.right); u.set(c.x - p.x, c.y - p.y - X.h * 0.5, c.z - p.z); ax.crossVectors(u, X.dir); if (ax.lengthSq() < 1e-3) ax.copy(X.right); return ax.normalize(); }; look(X.pos); // its flat side always looks at the camera
  const mk = (Q, rad, w, y) => { const i = Z.arc({ ...Q, taper: 1, grow: 0, tail: 1 }, X.pos, ax, X.dir, rad, w, 0.3, 2.84, LONG), g = Z.pool.gen[i]; return { i, g, y }; }, L = [mk(k.line, W * 0.9, 0.95 * s, -0.35), mk(k.blade, W, 0.72 * s, 0)];
  return { set(p) { look(p); for (const q of L) Z.moveArc(q.i, q.g, a.set(p.x + X.dir.x * q.y * s, p.y + Math.max(X.h * 0.5, W * 0.95), p.z + X.dir.z * q.y * s), ax, X.dir); }, end() { for (const q of L) Z.finish(q.i, q.g, 0.2); } }; }

export const SIGNS = { dark };
