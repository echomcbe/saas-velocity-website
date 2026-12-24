// The bones of the rock: ledges, heads, stacks and the arch, the cleft with its bridge, the path down the west side and the pools that the tide forgets.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, atan2, noise } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as E2 from '../kit/deco_b.js';
import * as X from './deep_parts.js';
import { SEA } from './deep_rock.js';
const { K, WHITE, ROPE, OAK, SHELL, ln, pl, pk, cl } = X;
const ST = [S('rock', '#777a80', { scale: .5 }), S('rock', '#6a6f79', { scale: .5 }), S('rock', '#868482', { scale: .5 })], WET = S('rock', '#4f5a5e', { scale: .5 }), TURF = S('moss', '#7c8a48', { scale: .7 }), DRYT = S('moss', '#9a9458', { scale: .7 }), STEP = S('rock', '#9a968c', { scale: .7 });
const D2R = PI / 180;
/** How far from the middle the land has sunk to h, looking along a (degrees, 0 = +z, 90 = +x). */
export const rim = (G, a, h) => { const s = sin(a * D2R), c = cos(a * D2R); let r = 40; while (r < 120 && G(s * r, c * r) > h) r += .5; return r; };
const fr = (v) => v - Math.floor(v), rnd = (n) => fr(sin(n * 127.1) * 43758.5);

/** A piece of layered rock with corners: every layer a little smaller than the one below and shifted, turf on what lies flat. y0 = foot, y1 = top. */
export function crag(B, x, z, rx, rz, y0, y1, yaw = 0, o = {}) {
  const sd = o.sd ?? x * 1.7 + z * .9, n = o.layers || clamp(round((y1 - y0) / 2.6), 2, 6), seg = o.seg || 18, pl0 = [...Array(6)].map((_, i) => [TAU * (i + .7 * rnd(sd + i)) / 6, .8 + .25 * rnd(sd + i * 3.3)]);
  const R = (a, k) => { let m = 1.25; for (const [t, d] of pl0) { const c = cos(a - t); if (c > .2) m = min(m, (d + .1 * (rnd(sd + k * 7 + t) - .5)) / c); } return m * (1 + .05 * sin(a * 7 + sd + k)); };
  const T = (o.taper ?? .42) * (o.flat ? 1 : .8 + .5 * rnd(sd + 4)), H = y1 - y0, tl = o.flat ? 0 : .16, tx = tl * (rnd(sd + 2) - .5) * 2, tz = tl * (rnd(sd + 6) - .5) * 2, rough = o.flat ? .1 : .3 + .06 * min(rx, rz), lift = (px, pz, a, k) => (k ? tx * px + tz * pz + rough * (noise(sin(a) * 1.7 + sd, cos(a) * 1.7, k * 2.1) + .5 * noise(sin(a) * 5 + sd, cos(a) * 5, k)) : 0);
  B.at(x, 0, z, yaw, () => { let y = y0, dx = 0, dz = 0; const h = [...Array(n)].map((_, k) => .6 + .8 * rnd(sd + k * 5.1)), sum = h.reduce((a, b) => a + b, 0), mv = o.flat ? .07 : .26;
    const L = h.map((q, k) => { const f = 1 - T * (k / n) ** 1.1; if (k) { dx += rx * mv * (rnd(sd + k) - .5); dz += rz * mv * (rnd(sd + k * 2) - .5); } const l = { f, y, h: H * q / sum, dx, dz, k }; y += l.h; return l; });
    const at = (l, a, f) => { const q = R(a, l.k) * f; return [l.dx + sin(a) * rx * q, l.dz + cos(a) * rz * q]; };
    L.forEach((l, i) => { const nx = L[i + 1], st = o.wet && l.y + l.h * .5 < SEA + 1.4 ? WET : ST[(i + round(abs(sd))) % 3], side = (a, v) => { const p = at(l, a, l.f * (1 + .07 * (1 - v) - .1 * v * v * v + .03 * sin(a * 11 + i) + .05 * noise(sin(a) * 6 + sd, cos(a) * 6, v * 2 + i))); return [p[0], l.y + v * l.h + lift(p[0], p[1], a, v < .01 ? i : (i + v)), p[1]]; }, edge = (a) => side(a, 1);
      B.surf(st, seg, 3, (u, v) => side(u * TAU, v), { wrap: true, su: (rx + rz) * 3, sv: l.h });
      const g = o.dry ? DRYT : TURF, bare = o.bare || (i + round(abs(sd) * 3)) % 3 === 1 && nx, k0 = bare || nx ? 1 : .84, mid = [l.dx, l.y + l.h + lift(l.dx, l.dz, 0, i + 1), l.dz], inn = (a) => { if (!nx) return mid; const p = at(nx, a, nx.f * .9); return [p[0], l.y + l.h + lift(p[0], p[1], a, i + 1) - .05, p[1]]; };
      if (k0 < 1) B.surf(st, seg, 1, (u, v) => { const a = u * TAU, p = edge(a), q = inn(a), t = v * .2; return [lerp(p[0], q[0], t), lerp(p[1], q[1], t) + .04 * v, lerp(p[2], q[2], t)]; }, { wrap: true, su: rx * 5, sv: .6 });
      B.surf(bare ? st : g, seg, nx ? 1 : 2, (u, v) => { const a = u * TAU, p = edge(a), q = inn(a), t = lerp(1 - k0, 1, v); return [lerp(p[0], q[0], t), lerp(p[1], q[1], t) + (nx ? 0 : .12 * sin(v * PI * .5)), lerp(p[2], q[2], t)]; }, { wrap: true, su: rx * 3, sv: rx * .5 });
      if (o.solid !== false) { B.block(l.dx, l.dz, rx * l.f * 1.55, rz * l.f * 1.55, l.h - .02, l.y); if (!nx || o.steps) B.floor(l.dx, l.dz, rx * l.f * 1.6, rz * l.f * 1.6, l.y + l.h + .04); } }); });
}
const birds = (B, x, y, z, n, r, k = 0) => { for (let i = 0; i < n; i++) { const a = i * 2.4 + k; X.gull(B, x + sin(a) * r, y, z + cos(a) * r, a * 1.7, 1.5, i % 3 === 2 ? 'sit' : 'stand'); } };

/** What stands in the sea; the picture from far away has it too. */
export function giants(B) {
  for (const [x, z, rx, rz, t, y] of [[74, -70, 6, 5, 7, .4], [85, -60, 4, 4.4, -1, 1], [66, -84, 3, 3.4, -5, 2], [97, 14, 5, 6, 3, .2], [102, 24, 3, 3, -4, 1.4], [-24, 106, 4.5, 4, 1, .7], [-15, 112, 3, 2.6, -6, .1], [46, 108, 4.4, 3.6, -3, 2]]) crag(B, x, z, rx, rz, -22, t, y, { wet: 1, taper: .5, seg: B.o.far ? 9 : 18, solid: !B.o.far });
  // the arch: big enough to row through, if you had somewhere to go
  const A = [[-80, -15, -9], [-84, -5, -14], [-89, 1.6, -17.5], [-96, 2.8, -21.5], [-102, -.5, -25], [-106, -8, -27.5], [-107.5, -22, -28]], at = (t) => { const q = clamp(t) * 5.999, i = Math.floor(q), f = q - i, g = (j) => A[clamp(j, 0, 6)], cr = (k) => { const a = g(i - 1)[k], b = g(i)[k], c = g(i + 1)[k], d = g(i + 2)[k]; return b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a))); }; return [cr(0), cr(1), cr(2)]; }, U = B.o.far ? 12 : 34, Q = B.o.far ? 8 : 18;
  const f = (u, v, k = 1) => { const p = at(u), a = v * TAU, r = (3.1 + 2.6 * abs(u * 2 - 1) ** 2.2) * k * (1 + .4 * noise(u * 11, sin(a) * 1.6 + 3, cos(a) * 1.6) + .1 * sin(p[1] * 2.1 + a)), t = V.norm(V.sub(at(min(1, u + .02)), at(max(0, u - .02)))), s = V.norm(V.cross([0, 1, .01], t)), n = V.cross(t, s); return [0, 1, 2].map((j) => p[j] + (s[j] * sin(a) + n[j] * cos(a)) * r); };
  B.surf(S('rock', '#6f747c', { scale: .3 }), U, Q, f, { both: true, su: 44, sv: 22 }); B.surf(TURF, 12, 4, (u, v) => { const p = f(.34 + u * .34, v * .16 - .08, 1.02); return [p[0], p[1] + .1 * sin(u * PI) * sin(v * PI), p[2]]; }, { both: true, su: 14, sv: 4 }); if (!B.o.far) { B.post(-83, -12, 4, 9, -18); B.post(-106.5, -28, 4, 12, -20); birds(B, -93, 6.2, -20, 4, 1.4); }
}

export function rocks(B, G) {
  giants(B);
  // rim: steps and heads, in families with gaps between them. [degrees, height at which it sits, size along, size out, how much it rises above that]
  const F = [[39, -.8, 5, 3, 1.6], [43, -1, 6.5, 4.6, 3.6], [47, -.6, 4, 3, 2], [45, -5, 8, 4.4, 3], [50, -8, 6, 4, 2.6], [74, -3, 7, 4.4, 3.2], [78.5, -7.5, 6, 4.4, 2.8], [106, -1, 5, 4, 2.6], [110.5, -5, 7, 5, 3], [119, -.8, 5, 4, 3], [123, -1.4, 7, 5.6, 6.6], [128, -1, 6, 4.6, 4.6], [132, -.8, 4, 3.2, 2.2], [121, -6, 7, 4.6, 4], [127, -7, 8, 5, 5], [133, -5, 6, 4, 3], [150, -.8, 6, 4, 3.8], [154, -4, 8, 4.6, 3.4], [157.5, -.8, 4, 3, 1.8], [171, -1, 5, 3.4, 1.6], [251, -.8, 5, 4, 3], [255, -1.2, 7, 5, 6], [259.5, -.8, 5, 4, 3.6], [263, -1, 3.6, 3, 1.6], [253, -5, 7, 4.4, 4], [260, -6, 8, 5, 4], [328, -4, 5.6, 3.6, 2.4]];
  F.forEach(([a, h, w, d, up], i) => { const r = rim(G, a, h), s = sin(a * D2R), c = cos(a * D2R), x = s * r, z = c * r; crag(B, x, z, w * .72, d * .8, min(G(s * (r + d), c * (r + d)), h) - 1, h + up, a * D2R + .25 * sin(i * 3), { dry: i % 3 === 1, wet: 1, sd: i * 7.7 + 1 }); if (i % 4 === 0) birds(B, x, h + up + .1, z, 2 + i % 3, .9, i); if (i % 2) X.thrift(B, x, z, 1.4, 12, h + up + .1, i % 5); else X.reeds(B, x + s, z + c, 1.2, 7, .7, h + up); });
  // foot: boulders in the surf all round, dark where the water reaches
  for (let i = 0; i < 46; i++) { const a = (i * 7.83 + 5 * sin(i * 4) + 360) % 360; if (a > 186 && a < 260) continue; const r = rim(G, a, -11.5) + 1.5 + 3 * rnd(i), x = sin(a * D2R) * r, z = cos(a * D2R) * r, q = 1.2 + 1.9 * rnd(i + .5); if (a > 270 && a < 320 && q > 2) continue; crag(B, x, z, q * 1.3, q, G(x, z) - 1, SEA + .3 + 1.7 * rnd(i * 2.2), i, { layers: 2, seg: 10, wet: 1, bare: 1, taper: .5 }); }
  // dark heads that look out of the grass; the paths go round them
  for (const [x, z, r, h, y] of [[-33.5, -13, 2.4, 1.9, .4], [-31, -10.4, 1.3, .9, 2], [30.5, 5.6, 2.2, 1.7, 1], [32.8, 7.2, 1.2, .8, .2], [45, 1.6, 2.6, 2.3, .6], [23, 31.4, 2.2, 1.6, 2.4], [25, 29.4, 1.1, .7, 1], [-27.6, 47, 2.6, 2.4, .3], [25, -24, 2.8, 2.6, 1.3], [27.4, -21.6, 1.4, 1, .1], [44, -28, 2.4, 2, 2], [41, -45, 3, 3.2, .2], [26, -46, 2.2, 1.8, .9], [0, -44, 2, 1.5, .5], [-51, 12.6, 2.1, 1.7, 1.2], [-41, 15.6, 1.8, 1.3, .3], [38, -15, 1.7, 1.1, 1.6]]) { crag(B, x, z, r * 1.15, r * .85, G(x, z) - 1, G(x, z) + h, y, { flat: h < 1.1, layers: h > 1.5 ? 3 : 2, seg: 13, taper: .5, dry: r > 2.3 }); X.thrift(B, x + r * 1.1, z + r * .7, .8, 10, G(x, z), round(r * 3) % 5); X.reeds(B, x - r * 1.1, z + .3, .7, 6, .6, G(x, z)); }
}

/** East: two heads of rock with nothing between them, and a bridge of rope for whoever wants to be alone twice. */
export function cleft(B, G) {
  const y = 3.2, z0 = -4.4; crag(B, 60.4, z0, 5, 5.4, -3, y, .1, { flat: 1, sd: 3.3, taper: .22, layers: 3 }); crag(B, 76, -6.6, 5.2, 5, -14, y, .5, { flat: 1, sd: 9.1, taper: .25, layers: 5, wet: 1 });
  for (const [x, z, rx, rz, t] of [[66, 5.5, 3, 4, .6], [72.5, 4.6, 3.4, 3, -2.2], [67, -15.4, 3.4, 4, 1.4], [73.6, -16, 3, 3.4, -2]]) crag(B, x, z, rx, rz, G(x, z) - 3, t, x, { wet: 1 });
  B.at(51.2, 0, -4, PI / 2, () => { P.stairs(B, { ...K, step: STEP }, 2, 6, G(51.2, -4), y, { solid: 1, deep: 1 }); B.floor(0, 6.6, 2, 1.4, y); X.railed(B, [[1.1, .1, .3], [1.1, y, 6]], 'rope', { ...K, wood: WHITE, rope: ROPE }); });
  const a = [62.8, z0 - .3], b = [73.6, -6.1], L = hypot(b[0] - a[0], b[1] - a[1]); B.at((a[0] + b[0]) / 2, y + .1, (a[1] + b[1]) / 2, atan2(b[0] - a[0], b[1] - a[1]), () => P.bridge(B, { ...K, wood: pk('#a88a64'), beam: OAK, rope: ROPE }, L, 1.5, { kind: 'rope', rise: -.45 }));
  for (const [x, z] of [[62.6, -3.6], [62.4, -5.9], [73.9, -5], [73.6, -7.3]]) { B.cyl(OAK, x, y - .4, z, .15, .11, 2.1, 8); X.cage(B, x, y + 1.7, z, x > 70 ? '#ffd890' : '#ffc070', .9, x > 70 ? 7 : 0); }
  B.at(77.6, y + .1, -7, PI / 2, () => { P.bench(B, { ...K, stone: OAK, trim: K.wood }, 0, 0, 0, 1.5); }); X.mark(B, 78, -4.6, '#a8e0ff', '#5f9a8c', .9, y); for (let i = 0; i < 7; i++) B.ball(ST[i % 3], 75.4 + .02 * sin(i * 3), y + i * .17 + .18, -9, .26 - i * .026, 7, { sy: .5 }); X.gull(B, 78.6, y + .15, -8.4, 1, 1.6); X.thrift(B, 75.5, -4, 1, 12, y + .1, 0);
}

/** West: steps along the rock down to the water, where one person lives and counts. Gives back where they end and which way that looks. */
export function goat(B, G) {
  const a0 = 319, a1 = 283, y0 = -.25, y1 = -11.7, N = 13, Q = ln(N, (t) => { const a = lerp(a0, a1, t), y = lerp(y0, y1, t), r = rim(G, a, y - .3) + .9; return [sin(a * D2R) * r, y, cos(a * D2R) * r]; }), K1 = { ...K, step: STEP };
  for (let i = 0; i < N; i++) { const a = Q[i], b = Q[i + 1], l = hypot(b[0] - a[0], b[2] - a[2]); B.at(a[0], 0, a[2], atan2(b[0] - a[0], b[2] - a[2]), () => P.stairs(B, K1, 2.3, l, a[1], b[1], { solid: 1, deep: 2.4 })); B.disc(b[0], b[2], 1.15, b[1]); B.lathe(STEP, b[0], b[1] - 2.2, b[2], [[1.35, 0], [1.2, 2.14], [0, 2.18]], 9); }
  const out = Q.map((p) => { const l = hypot(p[0], p[2]); return [p[0] * (1 + 1.15 / l), p[1], p[2] * (1 + 1.15 / l)]; }); X.railed(B, out.slice(0, N), 'rope', { ...K, wood: WHITE, rope: ROPE }); for (const i of [2, 6, 10]) X.cage(B, out[i][0], out[i][1] + 1.15, out[i][2], ['#ffc070', '#a8e0ff', '#ffd890'][i % 3], .9, 8);
  const e = Q[N], l = hypot(e[0], e[2]); return { x: e[0], y: e[1], z: e[2], dx: e[0] / l, dz: e[2] / l };
}

const star = (B, x, y, z, r, c, a = 0) => B.surf(S('shell', c), 20, 2, (u, v) => { const t = u * TAU, q = r * v * (.42 + .58 * abs(cos(t * 2.5)) ** 1.6); return [x + sin(t + a) * q, y + .05 * (1 - v), z + cos(t + a) * q]; }, { wrap: true, both: true });
/** Shelves that lie dry for half the day. Each pool is somebody's whole sea. */
export function pools(B, G) {
  [[293, 5, 3.4, 3.4], [300, 4.4, 3.8, 4.4], [307, 5.4, 3.6, 3.6], [314, 3.6, 3, 4.6]].forEach(([a, w, d, o], i) => { const r = rim(G, a, -12) + o, x = sin(a * D2R) * r, z = cos(a * D2R) * r, y = SEA + .75 + .12 * i; crag(B, x, z, w, d, G(x, z) - 3, y, a * D2R, { flat: 1, layers: 3, wet: 1, bare: 1, taper: .3, sd: i * 5 + 2 }); E2.puddle(B, x, z, 1.7 + .3 * (i % 2), y + .2, ['#4f8f98', '#5f8f88', '#3f7f90', '#5a8a9a'][i]);
    for (let k = 0; k < 11; k++) { const t = k * TAU / 11 + i; P.boulder(B, k % 2 ? WET : ST[2], x + sin(t) * 2.2, y + .02, z + cos(t) * 2.1, .3 + .16 * rnd(k + i), { n: 7, m: 4, solid: false }); }
    B.detail(1, () => { for (let k = 0; k < 5; k++) star(B, x + sin(k * 2.4) * .4 * k, y + .24, z + cos(k * 2.4) * .36 * k, .2 + .05 * (k % 3), ['#e0703c', '#d8486a', '#e8b050', '#8f6ac0'][(k + i) % 4], k); for (let k = 0; k < 6; k++) { const px = x + sin(k * 1.9 + 1) * 1.7, pz = z + cos(k * 1.9 + 1) * 1.6; for (let j = 0; j < 7; j++) B.beam(cl(['#e88aa0', '#8fd0a0', '#f0c070'][(k + i) % 3], .3), [px, y + .15, pz], [px + sin(j * .9) * .14, y + .4, pz + cos(j * .9) * .14], .035); } for (let k = 0; k < 4; k++) B.lathe(SHELL, x + sin(k * 2) * 2.7, y + .05, z + cos(k * 2) * 2.4, [[0, 0], [.11, .03], [.07, .1], [0, .17]], 7); }); X.crab(B, x + 1.9, y + .15, z + .6, i); B.lamp(x, y + .6, z, '#6fd0c8', 6, .4); });
}

/** A shell beach that runs flat into the water, and a ship that did not mind stopping here. */
export function beach(B, G) {
  const sand = S('snow', '#e6d3b0', { scale: .8 }), wet = S('snow', '#b8a585', { scale: .8 }), a0 = 241, A = (a, r) => [sin(a * D2R) * r, cos(a * D2R) * r], Y = (r) => -11.95 - max(0, min(r, 81) - 74) * .03 - max(0, r - 81) * .2, y = (x, z) => { const r = hypot(x, z), a = (atan2(x, z) / D2R + 360) % 360; return Y(r) - (a > a0 ? 7 * clamp((a - a0) / 13) ** 5 : max(0, 235 - a) * D2R * r * .4); };
  const N = 26, IN = ln(N, (t) => { const a = lerp(228, 254, t); let r = 66; while (r < 90 && G(...A(a, r)) > y(...A(a, r))) r += .25; return r - 1.4; }), P0 = (u, r0, r1, v) => { const a = lerp(228, 254, u), q = min(N - 1, Math.floor(u * N)), k = u * N - q, i0 = lerp(IN[q], IN[q + 1], k); return A(a, lerp(r0 ?? i0, r1, v)); };
  B.surf(sand, N, 14, (u, v) => { const [x, z] = P0(1 - u, null, 97, v); return [x, y(x, z), z]; }, { both: true, su: 34, sv: 24 }); P.ground(B, wet, 24, 4, (u, v) => { const [x, z] = P0(lerp(.94, .06, u), 83.4 + .7 * sin(u * 19), 88, v); return [x, z, sin(v * PI) * clamp(sin(u * PI) * 4)]; }, (x, z) => y(x, z) + .04, { both: true });
  for (const a of [234.5, 241, 247.5]) { const [x, z] = A(a, 0); B.at(x, 0, z, a * D2R, () => { B.floor(0, 75.5, 10, 11, Y(74), { y1: Y(81) }); B.floor(0, 88.5, 10, 15, Y(81), { y1: Y(96) }); }); }
  // the side towards the bay slopes as well, so that a swimmer walks out wherever they come from
  B.at(0, 0, 0, 235 * D2R, () => { for (const [r0, r1] of [[71, 81], ...Array.from({ length: 12 }, (_, i) => [81 + i * 1.25, 82.25 + i * 1.25])]) B.at(-4.5, 0, (r0 + r1) / 2, -PI / 2, () => { const h = Y((r0 + r1) / 2) - .06; B.floor(0, 0, r1 - r0, 9, h, { y1: h - 3.6 }); }); });
  B.detail(1, () => { for (let i = 0; i < 90; i++) { const [x, z] = A(241 + 8 * sin(i * 2.4), 77 + 7 * rnd(i)); B.lathe([SHELL, pl('#e8c0a8'), pl('#c8d0d0')][i % 3], x, y(x, z), z, [[0, 0], [.09, .02], [.06, .06], [0, .09]], 5); } });
  // the wreck: ribs, a keel, some planks, and gulls that call it theirs
  const [wx, wz] = A(244, 81.5); B.at(wx, max(G(wx, wz), y(wx, wz)) - .1, wz, 2.1, () => { const w = pk('#8f8578'), f = X.skin(9, 1.9, 2.1); B.tube(OAK, ln(10, (t) => { const p = f(t, .5); return [p[0], p[1] + .02, p[2]]; }), .16, 6); for (let i = 1; i < 10; i++) for (const q of [-1, 1]) { const m = q < 0 ? 1 : .55 + .4 * rnd(i); B.tube(OAK, ln(6, (v) => f(i / 10, .5 + q * .5 * v * m)), .085, 5); } for (const [a, b, u0, u1] of [[.02, .12, .05, .7], [.14, .24, .05, .95], [.27, .36, .1, .95], [.7, .78, .1, .6]]) B.surf(w, 10, 1, (u, v) => { const p = f(lerp(u0, u1, u), lerp(a, b, v)); return [p[0] * 1.03, p[1], p[2]]; }, { both: true, su: 6, sv: .4 }); B.block(0, 0, 2.4, 6.4, 1.4); X.gull(B, 1.3, 1.7, -2, 1, 1.5); X.gull(B, 0, 2.2, 4.1, 3, 1.5); }, 1, .12, .24);
  const [bx, bz] = A(237.6, 82.6); B.at(bx, max(G(bx, bz), y(bx, bz)) - .12, bz, .9, () => { X.dinghy(B, 4.6, .9, .66, S('plate', '#5f9a8c'), K.wood); X.oars(B, .9, .68); }, 1, .06, .2); const [cx, cz] = A(240.6, 78.6); B.at(cx, max(G(cx, cz), y(cx, cz)), cz, 1.2, () => { for (const [x, c] of [[-.9, '#c8553c'], [.9, '#e0b050']]) B.surf(cl(c, .6), 1, 4, (u, v) => [x + (u - .5) * .8, .05 + .02 * sin(v * 9), lerp(-.9, .9, v)], { both: true }); B.lathe(pl('#e0704a'), 0, 0, .4, [[.1, 0], [.14, .24]], 8); }); const [lx, lz] = A(236.4, 75.4); X.cage(B, lx, y(lx, lz) + .02, lz, '#ffc070', 1.2, 9);
}
