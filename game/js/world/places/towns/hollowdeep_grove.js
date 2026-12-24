// What grows round Candlemine without a sun: lantern caps, wick willows, drip pines, wax orchards, stone trees with crystal fruit, puff stalks, and at the dark edge the dead wicks.
// Every grove is placed for a reason: an orchard by the west street, the cap wood behind the sleepers, avenues along the roads in, willows round the warm pool.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise, floor } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import { candle, fire } from './hollowdeep_wax.js';
import { K0, PLANT, IRON } from './hollowdeep_homes.js';
import { ROADS, KEEP, nearRoad } from './hollowdeep_site.js';

const K = K0, G = (c, p) => S('plaster', c, { glow: 'neon', power: p, ph: 10, jit: .07 }), M = (l, c, s = .5, j = .08) => S(l, c, { scale: s, jit: j });
const BARK = M('bark', '#8a7270', .5), PALE = M('snow', '#d6c4b4', .5), DARK = M('bark', '#463a42', .4), STONE = M('rock', '#7d6f80', .7);
const CAPS = [[M('plaster', '#4f9a90'), G('#8ee8d0', .55)], [M('plaster', '#b0586a'), G('#ffb0a8', .5)], [M('plaster', '#c88a48'), G('#ffd48a', .55)], [M('plaster', '#6a62a0'), G('#c0b0ff', .5)]];
const LEAVES = ['#7aa68a', '#5f8c86', '#9ab07a', '#8a86a8'].map((c) => S('leaves', c, { kind: 'leaf', jit: .14 })), STRAND = ['#b9d8a8', '#e8c890', '#a8d0d0'].map((c) => S('plaster', c, { jit: .12 })), FRUIT = [G('#ffc060', .9), G('#ff9880', .8), G('#fff0b0', .8)];
const PINE = ['#6f9a86', '#567a78', '#8aa078', '#a08a9a'].map((c) => M('snow', c, .6, .1)), GEM = [G('#8fd8e8', .5), G('#c8a0ff', .5), G('#ffd890', .55)];
const rnd = (i, k) => (((i + 1) * k) % 1 + 1) % 1;

export const TREE = {
  /** a mushroom as tall as a house, its gills alight */
  cap(B, i, h) { const [skin, glow] = CAPS[i % 4], r = h * (.3 + .08 * rnd(i, .618)), lx = .09 * h * sin(i * 2.1), lz = .09 * h * cos(i * 1.7), at = (t) => [lx * t * t, h * t, lz * t * t];
    B.tube(PALE, [0, .2, .45, .7, .9, 1].map((t) => [at(t)[0], t ? at(t)[1] : -.2, at(t)[2]]), (t) => h * (.05 - .022 * t) + (t < .1 ? h * .03 : 0), 8);
    B.at(lx, h - .04 * h, lz, i, () => B.at(0, 0, 0, 0, () => { B.lathe(skin, 0, 0, 0, [[r, -.14 * r], [r * 1.02, -.03 * r], [r * .86, .26 * r], [r * .55, .46 * r], [r * .2, .56 * r], [0, .58 * r]], 16, { flute: (a) => 1 + .045 * sin(a * 5 + i) + .03 * sin(a * 9) }); B.lathe(glow, 0, 0, 0, [[h * .03, .1 * r], [r * .5, .02 * r], [r * .98, -.14 * r]], 16, { flute: (a) => 1 + .045 * sin(a * 5 + i) + .03 * sin(a * 9) });
      B.detail(1, () => { for (let k = 0; k < 11; k++) { const a = k * 2.4, q = r * (.55 + .4 * rnd(k + i, .37)), l = h * (.08 + .13 * rnd(k, .618)); B.tube(STRAND[i % 3], [[sin(a) * q, -.06 * r, cos(a) * q], [sin(a) * q, -l, cos(a) * q]], .016, 3, { cap: false }); B.lathe(glow, sin(a) * q, -l - .16, cos(a) * q, [[0, 0], [.05, .06], [0, .16]], 4); } for (let k = 0; k < 9; k++) { const a = k * 2.4 + 1, v = .18 + .6 * rnd(k, .414), rr = r * (1 - v * .8); B.ball(PALE, sin(a) * rr, r * (.12 + .46 * v) - .06 * r, cos(a) * rr, r * (.035 + .02 * (k % 3)), 6, { sy: .45 }); } }); }));
    B.post(0, 0, h * .06, 3); },
  /** a twisted trunk of old wax, long wicks hanging from the crown with a drop of light at each end */
  willow(B, i, h) { const s = STRAND[i % 3], lf = LEAVES[i % 4], R = h * .42;
    for (const q of [0, PI]) B.tube(BARK, [0, .25, .5, .75, 1].map((t) => [sin(q + t * 2.6 + i) * .22 * (1 - t * .5), t ? h * .72 * t : -.2, cos(q + t * 2.6 + i) * .22 * (1 - t * .5)]), (t) => h * (.045 - .02 * t), 7);
    for (let k = 0; k < 7; k++) { const a = k * TAU / 7 + i, q = R * (.55 + .3 * rnd(k + i, .618)), y = h * (.82 + .16 * rnd(k, .41)); B.tube(BARK, [[0, h * .6, 0], [sin(a) * q * .45, y + .2, cos(a) * q * .45], [sin(a) * q, y, cos(a) * q]], (t) => h * .022 * (1 - .7 * t), 5); }
    B.detail(1, () => { for (let k = 0; k < 19; k++) { const a = k * 2.39996 + i, q = R * (.3 + .72 * Math.sqrt(rnd(k + i, .618))), y = h * (.8 + .2 * (1 - q / R)), l = h * (.25 + .34 * rnd(k, .381 + i * .1)), x = sin(a) * q, z = cos(a) * q; B.tube(s, [[x * .8, y, z * .8], [x * 1.04, y - l * .25, z * 1.04], [x * 1.1, y - l, z * 1.1]], .022, 3, { cap: false }); if (k % 2) B.lathe(FRUIT[(i + k) % 3], x * 1.1, y - l - .2, z * 1.1, [[0, 0], [.055, .08], [0, .2]], 4); B.shade = 1; for (let j = 0; j < 3; j++) B.card(lf, [x * (1.02 + .02 * j), y - l * (.2 + .24 * j), z * (1.02 + .02 * j)], .2, .3, [sin(a + j), .25, cos(a + j)]); } });
    for (let k = 0; k < 14; k++) { const a = k * 2.4, q = R * .7 * Math.sqrt(rnd(k, .618)); B.card(lf, [sin(a) * q, h * (.86 + .12 * rnd(k, .3)), cos(a) * q], h * .17, h * .1, [sin(a) * .5, .8, cos(a) * .5]); }
    B.post(0, 0, h * .06, 3); },
  /** tiers of wax that ran and set, one over the other */
  pine(B, i, h) { const s = PINE[i % 4], n = 4 + (i % 2), R = h * (.2 + .04 * rnd(i, .618));
    B.tube(BARK, [[0, -.2, 0], [0, h * .5, 0]], h * .04, 7);
    for (let k = 0; k < n; k++) { const t = k / n, y = h * (.18 + .72 * t), r = R * (1 - .68 * t), hh = h * .72 / n * 1.5, f = (a) => 1 + .14 * sin(a * (7 + i % 3) + k * 2) + .06 * sin(a * 17); B.lathe(s, .05 * h * sin(k * 2 + i) * t, y, .05 * h * cos(k * 3 + i) * t, [[r * .3, .16 * hh], [r, 0], [r * .6, .42 * hh], [0, hh * 1.04]], 14, { flute: f }); if (k < 3) B.detail(2, () => { for (let j = 0; j < 7; j++) { const a = (j + .3 * k) * TAU / 7 + i; B.ball(j % 3 ? PALE : FRUIT[(i + k) % 3], sin(a) * r * f(a), y - .06 - .1 * (j % 2), cos(a) * r * f(a), .07, 5, { sy: 1.9 }); } }); }
    B.ball(FRUIT[i % 3], .05 * h * sin(n * 2 + i), h * .99, 0, .1, 6, { sy: 2 }); B.post(0, 0, h * .06, 3); },
  /** the orchard: round heads of pale leaves hung with wax fruit */
  orchard(B, i, h) { const lf = LEAVES[i % 4], fr = FRUIT[i % 3], C = [[0, h * .76, 0, h * .3], [h * .2 * sin(i), h * .64, h * .2 * cos(i), h * .22], [-h * .19 * sin(i + 1), h * .68, -h * .19 * cos(i + 1), h * .2]];
    B.tube(BARK, [[0, -.2, 0], [.06 * sin(i), h * .34, .06 * cos(i)], [0, h * .55, 0]], (t) => h * (.055 - .022 * t), 7); for (const [x, y, z] of C) B.tube(BARK, [[0, h * .42, 0], [x * .6, y - h * .14, z * .6], [x, y, z]], h * .018, 5);
    for (const [j, [x, y, z, r]] of C.entries()) { for (let k = 0; k < 16; k++) { const v = 1 - 2 * (k + .5) / 16, q = Math.sqrt(1 - v * v), a = k * 2.39996 + i + j, d = [sin(a) * q, v, cos(a) * q]; B.shade = .8 + .2 * v; B.card(lf, [x + d[0] * r * .72, y + d[1] * r * .62, z + d[2] * r * .72], r * .66, r * .58, d); } B.shade = 1; B.detail(1, () => { for (let k = 0; k < 14; k++) { const a = k * 2.4 + i, v = -.55 + .9 * rnd(k, .618), q = Math.sqrt(1 - v * v); B.card(lf, [x + sin(a) * q * r, y + v * r * .7, z + cos(a) * q * r], r * .4, r * .36, [sin(a), v, cos(a)]); if (k < 4) { B.beam(DARK, [x + sin(a) * r, y - r * .2, z + cos(a) * r], [x + sin(a) * r, y - r * .46, z + cos(a) * r], .02); B.ball(fr, x + sin(a) * r, y - r * .58, z + cos(a) * r, .11, 7, { sy: 1.35 }); } } }); }
    B.post(0, 0, h * .07, 3); },
  /** a stump of stone with branches that fruit crystal */
  crystal(B, i, h) { const gm = GEM[i % 3];
    B.tube(STONE, [[0, -.3, 0], [.1 * sin(i), h * .3, .1], [0, h * .55, 0]], (t) => h * (.1 - .05 * t), 7);
    for (let k = 0; k < 5; k++) { const a = k * TAU / 5 + i, q = h * (.22 + .1 * rnd(k + i, .618)), y = h * (.55 + .32 * rnd(k, .41)); B.tube(STONE, [[0, h * .4, 0], [sin(a) * q * .6, y - h * .1, cos(a) * q * .6], [sin(a) * q, y, cos(a) * q]], (t) => h * .04 * (1 - .6 * t), 6); for (let j = 0; j < 3; j++) B.at(sin(a) * q, y - .1, cos(a) * q, a + j * 2.1, () => B.lathe(gm, 0, 0, 0, [[h * .018, 0], [h * .034, h * (.07 + .02 * j)], [0, h * (.16 + .04 * j)]], 5), 1, .25 + .5 * j); }
    B.post(0, 0, h * .08, 3); },
  /** stalks with soft balls of light */
  puff(B, i, h) { for (let k = 0; k < 6; k++) { const a = k * 2.4 + i, q = k ? .25 + .14 * k : 0, y = h * (1 - .12 * k), e = [sin(a) * q * 1.7, y, cos(a) * q * 1.7]; B.tube(LEAVES[1], [[sin(a) * q * .3, -.1, cos(a) * q * .3], [sin(a) * q, y * .7, cos(a) * q], e], .035, 4, { cap: false }); B.ball(k % 2 ? CAPS[i % 4][1] : PALE, e[0], y - .05, e[2], h * (.09 - .007 * k), 9, { sy: .92 }); } B.post(0, 0, .2, h); },
  /** what stands where the candles went out: bare black wicks */
  dead(B, i, h) { const br = (p, a, l, r, d) => { const e = [p[0] + sin(a) * l * .55, p[1] + l, p[2] + cos(a) * l * .55]; B.tube(DARK, [p, [(p[0] + e[0]) / 2 + .12 * sin(a * 3), (p[1] + e[1]) / 2 + .1, (p[2] + e[2]) / 2], e], (t) => r * (1 - .5 * t), 5, { cap: false }); if (d > 0) for (const q of [-1, 1]) br(e, a + q * (1.1 + .3 * sin(i + d)), l * .62, r * .5, d - 1); }; br([0, -.2, 0], i, h * .5, h * .06, 2); B.post(0, 0, h * .06, 3); },
};
/** Low growth round the foot of a tree or over a bed */
const under = (B, i, x, z, r, n, kinds) => B.detail(2, () => { for (let k = 0; k < n; k++) { const a = k * 2.39996 + i, q = r * Math.sqrt((k + .6) / n); PLANT[kinds[(i + k) % kinds.length]](B, K, x + sin(a) * q, .03, z + cos(a) * q, .75 + .55 * rnd(k + i, .618)); } });

// name, centre, radius x/z, number, kinds, heights, low plants, lamp colour
const GROVES = [
  { at: [-66, -52], r: [17, 17], n: 38, k: ['cap', 'cap', 'cap', 'puff'], h: [3, 11], low: [0, 5, 6], lamp: '#8ee8d0' },          // the cap wood, north-west
  { at: [-82, -14], r: [10, 18], n: 16, k: ['cap', 'willow', 'cap'], h: [4, 10], low: [0, 3, 7], lamp: '#c0b0ff' },
  { at: [-66, 46], r: [13, 11], n: 16, k: ['orchard'], h: [3.6, 4.8], low: [2, 6, 1], rows: 1, lamp: '#ffc060' },                  // the wax orchard by the west street
  { at: [-44, 62], r: [10, 13], n: 15, k: ['orchard'], h: [3.2, 4.4], low: [2, 8, 1], rows: 1, lamp: '#ff9880' },
  { at: [-16, 79], r: [24, 9], n: 20, k: ['dead'], h: [3.4, 6.5], low: [4] },                                                       // the dark edge
  { at: [18, 72], r: [13, 11], n: 15, k: ['pine', 'pine', 'dead'], h: [4, 9], low: [3, 5], lamp: '#a8d0d0' },
  { at: [72, 52], r: [15, 19], n: 19, k: ['willow', 'willow', 'puff'], h: [4.5, 7.5], low: [1, 3, 8], lamp: '#b9d8a8' },          // willows round the warm pool
  { at: [58, 70], r: [14, 8], n: 11, k: ['willow', 'pine'], h: [4, 8], low: [1, 3], lamp: '#e8c890' },
  { at: [79, -44], r: [10, 17], n: 16, k: ['crystal', 'crystal', 'puff'], h: [3, 7], low: [4, 6], lamp: '#8fd8e8' },                // stone trees beside the old wall
  { at: [42, -66], r: [20, 12], n: 25, k: ['pine', 'crystal', 'pine', 'cap'], h: [4, 10], low: [4, 3, 0], lamp: '#c8a0ff' },
  { at: [-68, -74], r: [16, 8], n: 12, k: ['pine', 'cap'], h: [5, 11], low: [3, 0] },
  { at: [-74, 8], r: [6, 9], n: 9, k: ['cap', 'puff'], h: [2.6, 5], low: [0, 7], lamp: '#ffb0a8' },
  { at: [2, 62], r: [9, 9], n: 11, k: ['willow', 'orchard'], h: [3.5, 6], low: [1, 2, 5], lamp: '#ffd48a' },
  { at: [70, -2], r: [9, 8], n: 8, k: ['crystal', 'pine'], h: [3, 6], low: [4, 6] },
];
/** Avenues: trees in pairs along the ways in from the tunnels */
const AVENUE = [['tallow', 30, 'willow', 'pine'], ['mine', 26, 'pine', 'cap'], ['wall', 22, 'crystal', 'puff'], ['echo', 24, 'cap', 'pine'], ['dark', 24, 'pine', 'dead']];
/** taken: [[x, z, r], ...] of houses, stalls, the pool and the like. Returns how many trees stand */
export function groves(B, taken, sparse) {
  const all = [...KEEP, ...taken], mine = []; let n = 0;
  const free = (x, z, r, road = .6) => { if (hypot(x, z) < 27 || hypot(x, z) > 90) return false; const q = nearRoad(x, z); if (q.road && q.d < q.road.w / 2 + road) return false; for (const c of all) if (hypot(x - c[0], z - c[1]) < c[2] + r) return false; for (const c of mine) if (hypot(x - c[0], z - c[1]) < (c[2] + r) * .85) return false; return true; };
  const put = (kind, x, z, h, i, low) => { const r = kind === 'dead' || kind === 'puff' ? 1.2 : kind === 'cap' ? h * .26 : h * .28; if (!free(x, z, r)) return false; mine.push([x, z, r]); n++; if (!(sparse && n % 4 === 2)) B.detail(1, () => B.at(x, 0, z, i * 2.4, () => TREE[kind](B, i, h))); if (low) under(B, i, x, z, r + .9, 2 + (i % 3), low); return true; };
  let i = 0; for (const [id, step, a, b] of AVENUE) { const R = ROADS.find((q) => q.id === id); let L = 0; for (let k = 1; k < R.p.length; k++) { const p = R.p[k - 1], q = R.p[k], l = hypot(q[0] - p[0], q[1] - p[1]); for (let d = 0; d < l; d += .5) { L += .5; if (L < 5.5) continue; const x = lerp(p[0], q[0], d / l), z = lerp(p[1], q[1], d / l); if (hypot(x, z) < step) continue; L = 0; const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l, w = R.w / 2 + 1.9; for (const s of [-1, 1]) { put((i + s) % 3 ? a : b, x + nx * w * s, z + nz * w * s, 4.4 + 3 * rnd(i, .618), i, [3, 0, 6]); i++; } } } }
  for (const [g, G2] of GROVES.entries()) { let got = 0; for (let k = 0; k < G2.n * 5 && got < G2.n; k++) { let x, z; if (G2.rows) { const cols = 4; x = G2.at[0] - G2.r[0] + (k % cols) * G2.r[0] * 2 / (cols - 1); z = G2.at[1] - G2.r[1] + floor(k / cols) * 5.2; if (z > G2.at[1] + G2.r[1]) break; } else { const a = k * 2.39996 + g, q = Math.sqrt(rnd(k, .7548)); x = G2.at[0] + sin(a) * G2.r[0] * q; z = G2.at[1] + cos(a) * G2.r[1] * q; } const t = rnd(k + g * 7, .5698); if (put(G2.k[(k + g) % G2.k.length], x, z, lerp(G2.h[0], G2.h[1], G2.rows ? t : t * t), k + g * 13, G2.low)) got++; }
    if (G2.lamp) for (const [dx, dz] of [[0, 0], [G2.r[0] * .55, -G2.r[1] * .4]]) B.lamp(G2.at[0] + dx, 3, G2.at[1] + dz, G2.lamp, 14, .55, 1); }
  // tufts of growth between everything, thicker towards the edge
  B.detail(2, () => { for (let k = 0; k < 520; k++) { const a = k * 2.39996, r = 24 + 62 * Math.sqrt(rnd(k, .7548)), x = sin(a) * r, z = cos(a) * r; if (!free(x, z, .4, .4)) continue; PLANT[[1, 0, 6, 1, 5, 0, 8, 6, 3][k % 9]](B, K, x, .03, z, .7 + .8 * rnd(k, .414)); } });
  return n;
}
