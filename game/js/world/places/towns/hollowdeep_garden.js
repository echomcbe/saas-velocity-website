// Candlemine: what lies between the doors and the streets (run-together pools of wax, little front gardens, stepping stones, low wax hedges) and what hangs on the plain sides of the tall candles.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, floor } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import { candle, lit, run, win, WX, DIM } from './hollowdeep_wax.js';
import { K0, kOf } from './hollowdeep_homes.js';
import { nearRoad, face } from './hollowdeep_site.js';

const K = K0, pl = (c, s = .4) => S('plaster', c, { scale: s, jit: .06 }), G = (c, p) => S('plaster', c, { glow: 'neon', power: p, ph: 10, jit: .05 });
const SPILT = [S('plaster', '#b8641c', { scale: .25, glow: 'neon', power: .3, ph: 10 }), S('plaster', '#a8761e', { scale: .25, glow: 'neon', power: .26, ph: 10 }), S('plaster', '#9c3c2c', { scale: .25, glow: 'neon', power: .28, ph: 10 })], RIM = pl('#b88a58', .3), STONE = S('paving', '#8a7680', { scale: .5, jit: .14 }), CARPET = [S('snow', '#7a9c6e', { scale: .35, jit: .2 }), S('snow', '#b89a60', { scale: .35, jit: .2 }), S('snow', '#a87478', { scale: .35, jit: .18 }), S('snow', '#648e8c', { scale: .35, jit: .2 })], BED = S('moss', '#5f7a62', { scale: .7, jit: .12 }), SOIL = S('dirt', '#4e3a38', { scale: .6, jit: .1 });
const HEDGE = [S('snow', '#c99660', { scale: .4, jit: .08 }), S('snow', '#b87868', { scale: .4, jit: .08 }), S('snow', '#d8c490', { scale: .4, jit: .08 }), S('snow', '#7f9a8c', { scale: .4, jit: .08 })];
const rnd = (i, k) => (((i + 1) * k) % 1 + 1) % 1;
/** A flat blot with a wavy edge */
const blot = (B, s, x, z, r, y, n, i, k = .24) => B.surf(s, n, 1, (u, v) => { const a = u * TAU, q = r * v * (1 + k * sin(a * 2 + i) + k * .6 * sin(a * 3 + i * 2.7)); return [x + sin(a) * q, y, z + cos(a) * q]; }, { flip: true, nrm: () => [0, 1, 0], su: r * 2, sv: r });
const ROUND = {
  /** spilt wax, two or three puddles run into one */
  pool(B, x, z, r, i) { for (let k = 0; k < 2 + (i % 2); k++) { const a = i + k * 2.2, X = x + sin(a) * r * .55 * (k > 0), Z = z + cos(a) * r * .55 * (k > 0), q = r * (k ? .55 : .85); if (k === 0) blot(B, RIM, X, Z, q, .13, 14, i + k); blot(B, SPILT[(i + k) % 3], X, Z, q * .84, .137 + k * .002, 14, i + k); } if (i % 4 === 1) candle(B, x + r * .3, 0, z, .09, .2 + .1 * (i % 3), 'honey', { lamp: 0, drips: 0 }); },
  /** a bed with a kerb of drops, leaves and pale flowers */
  bed(B, x, z, r, i) { blot(B, i % 2 ? BED : SOIL, x, z, r, .125, 14, i, .14); const n = round(r * 9); for (let k = 0; k < n; k++) { const a = k * 2.39996 + i, q = r * .85 * Math.sqrt((k + .5) / n), s = (.28 + .26 * rnd(k + i, .618)) * (k % 5 ? 1 : 1.6), flower = (k + i) % 4 === 0; B.card(K.leaf, [x + sin(a) * q, .12 + s * .45, z + cos(a) * q], s * 1.3, s, [sin(a * 3), .35, cos(a * 3)]); if (flower) B.lathe(i % 2 ? K.bud : K.bud2, x + sin(a) * q, .12 + s * .85, z + cos(a) * q, [[.02, 0], [.11, .07], [0, .09]], 5); } for (let k = 0; k < round(r * 5); k++) { const a = k * TAU / round(r * 5) + i; B.lathe(RIM, x + sin(a) * r * 1.02, .06, z + cos(a) * r * 1.02, [[.1, 0], [.07, .1], [0, .13]], 5); } },
  /** flat stones to step on */
  steps(B, x, z, r, i) { const a = i * 1.7; for (let k = -2; k <= 2; k++) blot(B, STONE, x + sin(a) * k * .62 + cos(a) * .18 * sin(k * 2), z + cos(a) * k * .62 - sin(a) * .18 * sin(k * 2), .26 + .05 * ((k + i) % 2), .14, 8, k + i, .1); },
  /** a low hedge poured in one wavy line, with beads of light on it */
  hedge(B, x, z, r, i) { const a = i * 2.1, c = .5 + .3 * rnd(i, .41), Q = Array.from({ length: 7 }, (_, k) => { const t = k / 6 * 2 - 1; return [x + sin(a) * t * r + cos(a) * c * (t * t - .5), .26 + .09 * sin(k * 2 + i), z + cos(a) * t * r - sin(a) * c * (t * t - .5)]; }); B.tube(HEDGE[i % 4], Q, (t) => .24 + .08 * sin(t * 19 + i), 5); for (let k = 1; k < 6; k += 2) B.lathe(G('#ffc870', .7), Q[k][0], Q[k][1] + .15, Q[k][2], [[0, 0], [.06, .05], [0, .15]], 5); },
  /** wick grass and leaves in a clump */
  tuft(B, x, z, r, i) { for (let k = 0; k < 7; k++) { const a = k * 2.4 + i, q = r * .6 * Math.sqrt(k / 7), h = .3 + .3 * rnd(k + i, .618); B.card(k % 3 ? K.leaf : K.moss, [x + sin(a) * q, h * .45, z + cos(a) * q], h * .8, h, [sin(a * 2), .1, cos(a * 2)]); } if (i % 3 === 0) B.lathe(G('#fff0c0', .8), x, .42, z, [[0, 0], [.05, .05], [0, .12]], 5); },
};
const KINDS = ['bed', 'pool', 'hedge', 'tuft', 'bed', 'steps', 'hedge', 'bed'];
/** taken: [[x, z, r]] of everything that stands. Fills the bare ground between */
export function gardens(B, taken) {
  const put = []; const room = (x, z, r, road = .15) => { const q = nearRoad(x, z); if (q.road && q.d < q.road.w / 2 + road + r) return false; if (hypot(x, z) < 25 + r) return false; if (taken.some((c) => hypot(x - c[0], z - c[1]) < c[2] * .72 + r * .5)) return false; return !put.some((c) => hypot(x - c[0], z - c[1]) < (c[2] + r) * .86); };
  // first the ground itself: wide soft patches of moss and tinted clay between everything (a few triangles each, on low too)
  B.detail(1, () => { for (let k = 0, n = 0; k < 900 && n < 140; k++) { const a = k * 2.39996 + .7, q = 26 + 44 * rnd(k, .7548), x = sin(a) * q, z = cos(a) * q, r = 1.5 + 2.2 * rnd(k, .5698), road = nearRoad(x, z); if (road.road && road.d < road.road.w / 2 + r * .7 || hypot(x, z) < 24 + r) continue; blot(B, CARPET[n % 4], x, z, r, .13 + (n % 4) * .001, 13, k, .34); n++; } });
  B.detail(2, () => { let i = 0; for (let k = 0; k < 2600 && i < 330; k++) { const a = k * 2.39996, q = 26 + 42 * rnd(k, .7548), x = sin(a) * q, z = cos(a) * q, r = .7 + 1.1 * rnd(k, .5698); if (!room(x, z, r)) continue; const near = nearRoad(x, z).d < 5.5, kind = KINDS[(i * 3 + (near ? 0 : 3)) % KINDS.length]; put.push([x, z, r]); ROUND[kind](B, x, z, r, i++); }
    // round the foot of every house: something on either side of the door
    let n = 0; for (const c of taken) { if (c[2] < 3.6 || c[2] > 6 || hypot(c[0], c[1]) < 25) continue; const yaw = face(c[0], c[1]); for (const q of [-1.35, 1.5, 2.6, -2.5]) { const x = c[0] + sin(yaw + q) * (c[2] - .9), z = c[1] + cos(yaw + q) * (c[2] - .9), road = nearRoad(x, z); if (road.road && road.d < road.road.w / 2 + .7) continue; ROUND[['bed', 'pool', 'hedge', 'tuft'][n % 4]](B, x, z, .75, n++); } } });
}
const DYE = ['#8a4a5a', '#3f6a70', '#b4682c', '#6a5a8a', '#5a7a4a', '#a8483a'].map((c) => pl(c)), CREAM = pl('#f4e2b8');
/** The side of a tall candle that looks to the street: windows, and then each gets something else. r: radius, h: height, yaw: where the street is. windows: false when it has its own */
export function front(B, x, z, r, h, fam, i, o = {}) {
  const yaw = o.yaw ?? face(x, z), kind = i % 6, on = (a, y, fn, out = .96) => B.at(x + sin(yaw + a) * r * out, y, z + cos(yaw + a) * r * out, yaw + a, fn), Kf = kOf(fam);
  if (o.windows !== false) { const shapes = ['arch', 'round', 'slit', 'hex', 'drop', 'box']; for (let k = 0; k < 2; k++) { const y = k ? h * .62 : .9; if (y > h - 1.3) continue; on((k ? -.35 : .3) * (i % 2 ? 1 : -1), y, () => win(B, Kf, shapes[(i + k * 2) % 6], k ? .55 : .7, k ? .75 : 1, { bars: (i + k) % 3, deco: ['pot', 'cat', 'curtain', 'jars'][(i + k) % 4], sill: k ? 0 : 1 }), 1.0); } }
  B.detail(1, () => {
    if (kind === 0 && h > 4) on(0, h * .46, () => { P.balcony(B, K, r * 1.25, .7, i % 2 ? 'wood' : 'iron'); candle(B, -r * .4, 0, .45, .09, .35, 'rose', { lamp: 0, drips: 0 }); for (let k = 0; k < 6; k++) B.card(K.leaf, [r * .18 + k * .09, .22 + .07 * (k % 3), .45], .24, .2, [sin(k), .5, 1]); }, .94);
    else if (kind === 1) { const y = h * .42, s = DYE[i % 6]; B.lathe(s, x, y, z, [[r * 1.015, 0], [r * 1.02, .42]], 22); for (let k = 0; k < 9; k++) on((k - 4) * .26, y + .21, () => B.slab(CREAM, k % 2 ? [[-.12, 0], [0, .14], [.12, 0], [0, -.14]] : [[-.05, -.05], [.05, -.05], [.05, .05], [-.05, .05]], .02), 1.05); }
    else if (kind === 2) on(0, min(2.3, h * .5), () => { B.box(K.wood, 0, 0, .12, r * 1.3, .07, .3, { bev: .01 }); for (const q of [-.55, .55]) B.beam(K.beam, [r * q, -.3, -.02], [r * q, .02, .22], .05); for (let k = 0; k < 5; k++) candle(B, -r * .5 + k * r * .25, .07, .14, .06, .18 + .1 * ((k * 3 + i) % 3), ['cream', 'honey', 'rose', 'amber', 'bay'][(k + i) % 5], { lamp: 0, drips: 0 }); }, 1.0);
    else if (kind === 3) { for (let k = 0; k < 9; k++) { const t = k / 8, a = -.7 + t * 1.1 + .15 * sin(k * 2), y = .2 + t * h * .72; on(a, y, () => { for (let j = 0; j < 4; j++) B.card(K.leaf, [(j - 1.5) * .17, sin(j * 2 + k) * .18, .08], .28, .24, [sin(j), .2, 1]); if (k % 3 === 1) B.card(K.flower, [.05, .06, .14], .2, .18, [0, .1, 1]); }, 1.02); } }
    else if (kind === 4) on(0, h - .9, () => { B.tube(K.rope, [[-r * .7, 0, -.1], [0, -.5, .25], [r * .7, 0, -.1]], .025, 4, { cap: false }); for (let k = 0; k < 5; k++) { const t = (k + .5) / 5; B.box(DYE[(i + k) % 6], lerp(-r * .62, r * .62, t), -.5 * sin(t * PI) - .55 - .1 * (k % 2), .24 * sin(t * PI) - .05, r * .24, .5 + .1 * (k % 2), .03, { bev: 0 }); } }, 1.05);
    else { lit(B, fam, [], () => { for (let k = 0; k < 7; k++) { const a = -.8 + k * .27, l = h * (.28 + .4 * rnd(k + i, .618)); run(B, WX, (t) => [x + sin(yaw + a) * r * 1.03, h - .1 - l * t, z + cos(yaw + a) * r * 1.03], .12 + .04 * (k % 2), 5, 4); } }, { base: .45, foot: 0 }); on(0, 1.2, () => { B.box(Kf.wall, 0, 0, -.1, .9, .9, .3, { bev: .1 }); B.box(K.dark, 0, .12, .06, .6, .6, .02); candle(B, 0, .14, .14, .09, .28, fam, { lamp: 0, drips: 2 }); }, 1.0); }
  });
}
