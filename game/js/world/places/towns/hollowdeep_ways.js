// Candlemine underfoot and overhead: the floor of the town, the streets, the yards, the spilt wax and the wick ropes with their jars.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise, floor } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as D from '../kit/deco_b.js';
import { WX, DIM, lit, run, candle } from './hollowdeep_wax.js';
import { K0, IRON, COPPER, PLANT, kOf } from './hollowdeep_homes.js';
import { LAMPS, drips } from './hollowdeep_life.js';
import { ROADS, nearRoad } from './hollowdeep_site.js';

const K = K0, pv = (l, c, s) => S(l, c, { scale: s, jit: .09 });
export const GROUND = { earth: pv('dirt', '#806258', .45), deep: pv('dirt', '#54434e', .4), moss: pv('moss', '#56706a', .6), main: pv('paving', '#b59682', .5), kerb: pv('cobble', '#8a6c60', .9), side: pv('cobble', '#a2877a', .7), lane: pv('dirt', '#9c7a62', .8), step: pv('paving', '#c4a48c', .8), tallow: S('plaster', '#c99a64', { scale: .3, jit: .08 }) };
const FAMS = ['cream', 'honey', 'amber', 'rose', 'bay'];
/** Trodden patch with a soft, uneven edge */
export const patch = (B, s, x, z, r, y = .07, o = {}) => P.plaza(B, s, x, z, r, y, { wob: .22, soft: 3, seg: max(14, round(r * 3.4)), rings: max(3, round(r / 3)), ...o });
export function ground(B, doors) {
  // the floor of the town: worn brown near the middle, then violet earth that runs out into the cave
  patch(B, GROUND.deep, 0, 0, 80, .03, { wob: .16, soft: 4.5, seg: 88, rings: 16 }); patch(B, GROUND.earth, 0, 2, 52, .045, { wob: .2, soft: 3, seg: 72, rings: 12 });
  // patches of other ground, so that no stretch is one colour
  for (let i = 0; i < 90; i++) { const a = i * 2.39996, r = 14 + 60 * Math.sqrt((i + .5) / 90), x = sin(a) * r, z = cos(a) * r; if (nearRoad(x, z).d < 3) continue; patch(B, [GROUND.moss, GROUND.lane, GROUND.deep, GROUND.moss][i % 4], x, z, 1.6 + 2.8 * ((i * .618) % 1), .052 + (i % 3) * .002); }
  // streets
  for (const R of ROADS) {
    if (R.k === 'main') { P.street(B, GROUND.kerb, R.p, R.w + 1.1, .085, { ends: 1 }); P.street(B, GROUND.main, R.p, R.w - .6, .1, { ends: 1 }); }
    else if (R.k === 'side') P.street(B, GROUND.side, R.p, R.w, .09, { ends: 1 });
    else if (R.k === 'step') { P.street(B, GROUND.side, R.p, R.w + .6, .085, { ends: 1 }); D.along(R.p, 1.5, (x, z, yaw) => B.at(x, 0, z, yaw, () => B.box(GROUND.step, 0, -.05, 0, R.w - .7, .17, .55, { bev: .05 }))); }
    else P.street(B, GROUND.lane, R.p, R.w + .4, .08, { ends: 1 });
    // edge stones, stubs of light and tufts along the sides
    B.detail(2, () => D.along(R.p, 2.1, (x, z, yaw, i) => { for (const q of [-1, 1]) { const w = R.w / 2 + .15 + .2 * noise(i * 1.3 + q, R.w), X = x + cos(yaw) * w * q, Z = z - sin(yaw) * w * q; if (nearRoad(X, Z).d < R.w / 2 - .25 || hypot(X, Z) < 9) continue; const h = (i * 7 + (q > 0 ? 3 : 0)) % 9; if (h < 4) P.boulder(B, K.foot, X, .02, Z, .14 + .03 * h, { n: 5, m: 3, solid: false }); else if (h === 5) PLANT[(i + (q > 0 ? 4 : 0)) % 9](B, K, X + cos(yaw) * q * .3, .02, Z - sin(yaw) * q * .3, .7 + .1 * (i % 3)); else if (h === 7 && i % 2) candle(B, X, 0, Z, .11, .3 + .12 * (i % 3), FAMS[i % 5], { lamp: 0, drips: 3 }); } }));
  }
  // drips, where the candles are carried every day
  drips(B, ROADS[0].p, 5.2, 7.5, ['amber', 'honey'], 1); drips(B, ROADS[5].p, 4, 9, ['rose', 'honey'], 4);
  // the square: rings of tallow and a ring of pale stone round the Old Lady
  patch(B, GROUND.side, 0, 0, 25, .11, { wob: .09, soft: 6, seg: 56, rings: 8 });
  P.inlay(B, GROUND.step, 0, 0, 8.6, 10.4, .125, 64); P.inlay(B, GROUND.tallow, 0, 0, 10.4, 10.9, .128, 64); P.inlay(B, GROUND.main, 0, 0, 14.8, 16.8, .124, 72);
  for (let i = 0; i < 16; i++) { const a = i * TAU / 16 + .2; patch(B, GROUND.tallow, sin(a) * 12.8, cos(a) * 12.8, .9 + .5 * ((i * .618) % 1), .127); }
  // a trodden way from every door to the nearest street
  for (const [x, z] of doors) { const q = nearRoad(x, z); if (q.d > 14 || q.d < 2) continue; P.street(B, GROUND.lane, [[x, z], [(x + q.at[0]) / 2 + .4, (z + q.at[1]) / 2 - .3], q.at], 1.7, .083); patch(B, GROUND.lane, x, z, 1.7, .082); }
}
/** Wick ropes over the streets, with jars of light; a few carry washing */
export function overhead(B) {
  let n = 0; for (const R of ROADS) { if (!R.hung) continue; D.along(R.p, R.hung, (x, z, yaw, i) => { if (hypot(x, z) < 19) return; n++; B.at(x, 0, z, yaw, () => { if (n % 4 === 2) { const w = R.w + 1.8; for (const q of [-1, 1]) { B.beam(K.beam, [q * w / 2, 0, 0], [q * w / 2 * .97, 4.4, 0], .15); B.post(q * w / 2, 0, .16, 4); } const c = ['#e8d6b0', '#b8604a', '#7f9fa0', '#e0a060', '#f0e4c8']; B.tube(K.rope, [[-w / 2, 4.3, 0], [0, 3.95, 0], [w / 2, 4.3, 0]], .025, 4, { cap: false }); for (let k = 0; k < 6; k++) { const X = -w / 2 + .6 + k * (w - 1.2) / 5, Y = 4.0 + .3 * abs(X) / (w / 2), ww = .5 + .12 * (k % 3), hh = .55 + .2 * ((k + n) % 3); B.surf(S('cloth', c[(k + n) % 5], { scale: .5 }), 3, 4, (u, v) => [X + (u - .5) * ww, Y - v * hh, .05 * sin(v * 5 + u * 3 + k)], { both: true, su: ww, sv: hh }); } } else LAMPS.chain(B, n, R.w + 1.8); }); }); }
}
