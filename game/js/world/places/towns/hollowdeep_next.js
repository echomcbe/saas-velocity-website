// Candlemine, the town under the Hollow Range. The miners found wax before they found silver: a whole hill of it, from bees nobody has ever seen. So houses are candles here,
// streets are lit by the houses, and once a year the oldest one is allowed to burn down to the ground.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, hypot, round, lerp } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import { K0, dripped, stump, family, mould, rolled, tealight, fallen, lantern } from './hollowdeep_homes.js';
import { oldLady, comb, chamberstick, tapers, terraces, fall, outcrop, dippingPool } from './hollowdeep_big.js';
import { candle } from './hollowdeep_wax.js';

export const K = K0;
const rm = (trade, name, seed, o = {}) => ({ trade, name, seed, ...o }), at = (B, x, z, yaw, fn, o, y = 0) => B.at(x, y, z, yaw, () => fn(B, o)), to = (x, z, X = 0, Z = 0) => Math.atan2(X - x, Z - z);
export default { id: 'hollowdeep', seed: 91, finish: { cell: 1.2 }, build(B) {
  B.indoor = 1; P.plaza(B, K.pave, 0, 0, 25, .08, { rings: 10, seg: 44, wob: .1 }); oldLady(B);
  at(B, -25, 25, to(-25, 25), dripped, { r: 3, h: 9.5, fam: 'cream', seed: 1, top: 'burn' }); at(B, -28, 2, to(-28, 2), rolled, { r: 3, h: 6, fam: 'honey', seed: 2 }); at(B, -2, -28, 0, mould, { r: 3.2, h: 8, fam: 'rose', seed: 3 }); at(B, 27, -9, to(27, -9), dripped, { r: 3, h: 10, fam: 'amber', seed: 4, top: 'snuff' }); at(B, 9, -27, to(9, -27), family, { r: 2.8, h: 11, fam: 'cream', seed: 5, top: 'slump', more: [[2.8, -1.6, 1.9, 7.5, 'honey'], [-2.6, -1.8, 1.5, 4.8, 'amber'], [.5, -3.6, 1.2, 13, 'cream', 'tip']] });
  at(B, 25, 18, to(25, 18), lantern, { r: 3.2, fam: 'honey', seed: 6 }); at(B, -4, 32, to(-4, 32), tealight, { r: 3.5, fam: 'cream', seed: 7 }); at(B, 22, 30, to(22, 30), fallen, { r: 2.4, l: 9, fam: 'honey', seed: 8 }); at(B, -27, -27, to(-27, -27), chamberstick, { fam: 'cream', seed: 9 }); at(B, -44, 8, 1.8, stump, { r: 3, h: 4.4, fam: 'bay', seed: 10 }); at(B, 42, 21, -2.4, dripped, { r: 2.6, h: 8, fam: 'honey', seed: 11, top: 'tin' }); at(B, -46, 25, .9, dripped, { r: 2.5, h: 7, fam: 'bay', seed: 12, top: 'scales' });
  B.at(51, 0, -16, -PI / 2, () => comb(B, 'honey', ['gdcdgc', 'cwgow.', '.gcwoc', '.cg.c.'], { seed: 1 })); B.at(39, 0, -2.6, PI, () => comb(B, 'amber', ['cdgdc', 'owcg.', '.gwc.'], { seed: 2, dep: 4.6 }));
  terraces(B, { x: -14, z: -92, a0: -.95, a1: .95, tiers: [[34, 44, 2.8, { a: .05, w: 4 }, 'amber'], [24, 34, 5.8, { a: .32, w: 3.4 }, 'honey'], [0, 24, 9, { a: -.3, w: 3.2 }, 'cream']] });
  B.at(70, 0, 52, -2.2, () => tapers(B, { y: 3.4, fam: 'honey', rooms: [{}, {}] })); outcrop(B, 78, -16, 14, 15, 17, { seed: 3, seams: [[3.6, 5.6, .2, .5, 2.4], [4.2, 6, .62, .5, 1.6, 'honey'], [2.8, 4, .5, .3, 1.4, 'rose']] }); dippingPool(B, 63, 36, 7);
  W.kitchen(B, { ...K, wall: S('cobble', '#8a7f88') }, -14, 12, 2.2, {}); W.shop(B, K, 16.5, -8, -1, {}); B.at(-20, 0, -37, .5, () => W.guestHouse(B, K, 0, 0, 0, {}));
  void hypot; void round; void lerp; void sin; void cos; void TAU; void fall; void rm; void candle;
} };
