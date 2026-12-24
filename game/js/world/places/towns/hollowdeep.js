// Candlemine, the town under the Hollow Range. The miners found wax before they found silver: a whole hill of it, from bees nobody has ever seen. So houses are candles here,
// streets are lit by the houses, and once a year the oldest one is allowed to burn down to the ground.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import * as D from '../kit/deco_b.js';
import { CLASSES } from '../kit/palette.js';
import { gem } from './skyshards.js';
import { ringPart } from '../war.js';
import { K0, dripped, stump, family, mould, rolled, tealight, fallen, lantern, kOf, TOP, PLANT, COPPER, IRON } from './hollowdeep_homes.js';
import { oldLady, comb, chamberstick, tapers, terraces, outcrop, dippingPool, ROCK } from './hollowdeep_big.js';
import { candle, lit, WX, run, profile } from './hollowdeep_wax.js';
import { ROADS, nearRoad, face } from './hollowdeep_site.js';
import { ground, overhead } from './hollowdeep_ways.js';
import { groves } from './hollowdeep_grove.js';
import { gardens, front as face2 } from './hollowdeep_garden.js';
import { scene, rails, moths, lampAt } from './hollowdeep_life.js';

export const K = K0;
const rm = (owner, name, seed, o = {}) => ({ owner, name, seed, inside: 'hollowdeep_rooms', ...o });
const PEAR = profile([[0, 1.3], [.18, 1.22], [.45, .92], [.8, .86], [1, .98]]), WAIST = profile([[0, 1.25], [.15, 1], [.45, .8], [.75, 1.02], [1, 1.1]]), TAPER = profile([[0, 1.3], [.1, 1.1], [.5, .95], [1, .72]]), FLARE = profile([[0, 1.05], [.3, .92], [.7, .96], [.9, 1.14], [1, 1.2]]);
const star = (n, k) => (a) => 1 + k * abs(sin(a * n / 2)) ** .6 - k * .6, twist = (n, k) => (a, t) => 1 + k * sin(a * n + t * 9);

// ---- the houses: form, x, z, how it looks, who lives there, what lies in front of the door (scene). Each turns its door to the nearest street unless yaw says otherwise ----------
const HOUSES = [
  // round the square
  [dripped, -24, 27, { r: 3, h: 9.5, fam: 'cream', seed: 1, top: 'burn', leaf: 'slab', room: rm('candlemaker', 'Ansa the dipper', 21, { traits: ['cats'] }) }, 'dips'],
  [rolled, -28, -5, { r: 3, h: 6.4, fam: 'honey', seed: 2, room: rm('beekeeper', 'Old Bartle of the comb', 22) }, 'skep'],
  [mould, 2, -31, { r: 3.2, h: 8, fam: 'rose', seed: 3, leaf: 'ends', room: rm('potter', 'the mould maker Ysolt', 23, { traits: ['muddy'] }) }, 'moulds', 0],
  [dripped, 28, -12, { r: 3, h: 10, fam: 'amber', seed: 4, top: 'snuff', prof: FLARE, room: rm('clockmender', 'Tock who times the wicks', 24) }, 'poles'],
  [family, 10, -28, { r: 2.8, h: 11, fam: 'cream', seed: 5, top: 'slump', more: [[2.8, -1.6, 1.9, 7.5, 'honey'], [-2.6, -1.8, 1.5, 4.8, 'amber'], [.5, -3.6, 1.2, 13, 'cream', 'tip']], room: rm('bigfamily', 'the seven Wickers', 25) }, 'wash'],
  [lantern, 27, 24, { r: 3.2, fam: 'honey', seed: 6, room: rm('gambler', 'the card lantern', 26) }, 'game'],
  [tealight, -2, 34, { r: 3.5, fam: 'cream', seed: 7, room: rm('baker', 'Berrin, who bakes on the flame', 27) }, 'casks'],
  [fallen, 24, 33, { r: 2.4, l: 9, fam: 'honey', seed: 8, room: rm('toymaker', 'Nobby and the wax horses', 28) }, 'toys'],
  // west street and the orchard
  [dripped, -54, 42, { r: 2.6, h: 7.2, fam: 'amber', seed: 11, top: 'tip', prof: PEAR, room: rm('healer', 'Mother Salve', 29, { traits: ['plants'] }) }, 'jars'],
  [family, -37, 36, { r: 2.5, h: 7.5, fam: 'honey', seed: 12, top: 'burn', more: [[2.6, -1.2, 1.5, 5, 'cream'], [-2.4, -1.4, 1.2, 8.5, 'rose', 'tip']], room: rm('seamstress', 'Pim, who sews felt doors', 30) }, 'wash'],
  [tealight, -26, 39, { r: 3, h: 2.9, fam: 'rose', seed: 13, room: rm('washer', 'the two tubs of Orla', 31) }, 'pump'],
  [dripped, -43, 4, { r: 2.6, h: 6, fam: 'cream', seed: 14, top: 'scales', dl: .6, room: rm('cheesemaker', 'Holl of the cool cellar', 32) }, 'seals'],
  [mould, -44, 49, { r: 2.7, h: 6.4, fam: 'honey', seed: 15, ribs: 7, tiers: [[1, .66], [.66, .34]], leaf: 'comb', room: rm('gardener', 'the orchard keeper Fen', 33, { traits: ['plants'] }) }, 'caps'],
  // south
  [rolled, -28, 54, { r: 2.8, h: 5.2, fam: 'amber', seed: 16, room: rm('sweep', 'the last lamplighter', 34) }, 'poles'],
  [dripped, 1, 49, { r: 2.4, h: 8.6, fam: 'cream', seed: 17, top: 'deep', prof: WAIST, room: rm('widow', 'Edda, who lights one for each', 35) }, 'sculptor'],
  [stump, 46, 41, { r: 3, h: 4.2, fam: 'amber', seed: 18, room: rm('smith', 'Harl, smith of wick shears', 36) }, 'kettle'],
  [dripped, 40, 26, { r: 2.5, h: 7.4, fam: 'honey', seed: 19, top: 'tin', porch: false }, 'scraps'],
  [dripped, 60, 24, { r: 2.2, h: 5.6, fam: 'rose', seed: 20, top: 'burn', porch: false, flute: star(6, .16), leaf: 'felt' }, 'cart'],
  // the mine end and the old wall
  [dripped, 33, -48, { r: 2.6, h: 9, fam: 'honey', seed: 21, top: 'scales', flute: twist(4, .07), room: rm('mapmaker', 'Sefa, who draws the seams', 38) }, 'soot'],
  [stump, 20, -44, { r: 2.6, h: 4.6, fam: 'cream', seed: 22, room: rm('carter', 'the two ore carters', 39, { traits: ['muddy'] }) }, 'orecart'],
  [dripped, 46, -29, { r: 2.3, h: 6.2, fam: 'amber', seed: 23, top: 'glass', leaf: 'panes', room: rm('glassblower', 'Lisbet, lens grinder', 40) }, 'lenses'],
  [dripped, 70, 6, { r: 2.3, h: 5, fam: 'cream', seed: 24, top: 'snuff', porch: false, prof: PEAR, leaf: 'tin' }, 'orecart'],
  // the sleepers' quarter: low, cool, the light turned down
  [stump, -52, -6, { r: 2.6, h: 3.8, fam: 'bay', seed: 25, base: .1, room: rm('quiet', 'the one who never wakes early', 41, { traits: ['cats'] }) }, 'cats'],
  [fallen, -58, 12, { r: 2.3, l: 7, fam: 'bay', seed: 26, leaf: 'felt', room: rm('skyfear', 'Dunna, who likes a roof', 42) }, 'rest'],
  [dripped, -66, -2, { r: 2.3, h: 5, fam: 'bay', seed: 27, top: 'slump', base: .1, leaf: 'felt', room: rm('bookworm', 'the night reader', 43) }, 'rest'],
  [rolled, -40, -13, { r: 2.6, h: 5.4, fam: 'bay', seed: 28, porch: false }, 'jars'],
  [dripped, -68, 38, { r: 2.2, h: 4.4, fam: 'bay', seed: 29, top: 'deep', porch: false, prof: FLARE, leaf: 'slab' }, 'moths'],
  // the north street
  [dripped, 7, -45, { r: 2.4, h: 7.6, fam: 'rose', seed: 30, top: 'glass', prof: TAPER, room: rm('musician', 'Calla of the wax flutes', 45) }, 'gong'],
  [mould, -34, -62, { r: 2.5, h: 6, fam: 'amber', seed: 31, ribs: 14, porch: false, leaf: 'ends' }, 'honey'],
  // the street sides: tall candles with lit windows and no door, so that the ways are walled
  [dripped, -58, 30, { r: 2, h: 5.6, fam: 'honey', seed: 60, top: 'burn', porch: false }, null],
  [dripped, -47, 35.5, { r: 1.8, h: 7.4, fam: 'rose', seed: 61, top: 'tip', porch: false }, null],
  [dripped, -35, 24.5, { r: 1.9, h: 4.6, fam: 'cream', seed: 62, top: 'scales', porch: false }, null],
  [dripped, -23, 17.5, { r: 1.6, h: 6.6, fam: 'amber', seed: 63, top: 'snuff', prof: PEAR, porch: false }, null],
  [dripped, -31, 8, { r: 1.7, h: 5, fam: 'honey', seed: 64, top: 'deep', porch: false }, null],
  [mould, -42, 31.5, { r: 1.8, h: 5.8, fam: 'rose', seed: 65, ribs: 8, porch: false }, null],
  [dripped, 34, 19.5, { r: 1.9, h: 6, fam: 'cream', seed: 66, top: 'burn', flute: star(8, .12), porch: false }, null],
  [dripped, 50, 20, { r: 1.7, h: 7.8, fam: 'amber', seed: 67, top: 'tip', prof: WAIST, porch: false }, null],
  [dripped, 26, 1.5, { r: 1.5, h: 4.4, fam: 'rose', seed: 68, top: 'snuff', porch: false }, null],
  [mould, 30, -24, { r: 1.8, h: 6.4, fam: 'cream', seed: 69, ribs: 12, porch: false }, null],
  [dripped, -22, -31.5, { r: 1.5, h: 7, fam: 'honey', seed: 70, top: 'tip', porch: false }, null],
  [dripped, 17, 30, { r: 1.7, h: 5.4, fam: 'honey', seed: 71, top: 'deep', prof: TAPER, porch: false }, null],
  // little ones without a door: candles that are only lived beside
  [dripped, 4, 42, { r: 1.5, h: 4.2, fam: 'cream', seed: 32, top: 'tip', porch: false }, null],
];
/** A candle without a door: a store, a chimney, a neighbour's lamp */
const POSTS = [[-18, 31, 1.2, 5.4, 'honey', 'burn'], [-31, 17, 1.4, 6.8, 'rose', 'tip'], [21, -23, 1.1, 4.4, 'amber', 'burn'], [34, -20, 1.6, 7.2, 'cream', 'deep'], [-18, -21, 1.3, 5.8, 'amber', 'snuff'], [3, 27, .9, 3.2, 'honey', 'burn'], [18, 27, 1.2, 5, 'rose', 'deep'], [-33, 56, 1.3, 6, 'honey', 'tip'], [39, 54, .9, 3.6, 'amber', 'burn'], [62, 14, 1.0, 4.6, 'cream', 'snuff'], [-57, -20, 1.1, 3.2, 'bay', 'burn'], [-24, -56, 1.2, 6.4, 'cream', 'tip'], [22, -30, .8, 2.8, 'honey', 'burn']];
/** Terrace homes: [a, r, y, house options]; on the tallow steps of the north */
const TER = [[-.55, 39, 2.8, { r: 2.3, h: 4.6, fam: 'amber', seed: 41, top: 'burn', room: rm('mushroom', 'Gil, who farms the caps', 46) }, 'caps'], [.55, 39, 2.8, { r: 2.2, h: 5.6, fam: 'honey', seed: 42, top: 'tin', leaf: 'comb', room: rm('letters', 'the letter carrier', 47) }, 'seals'], [-.2, 29, 5.8, { r: 2.3, h: 4.2, fam: 'rose', seed: 43, top: 'garden', room: rm('teacher', 'Wenna of the slates', 48) }, 'toys'], [.72, 29, 5.8, { r: 2.1, h: 5, fam: 'cream', seed: 44, top: 'deep', porch: false, prof: WAIST }, 'wash'], [.3, 15, 9, { r: 2.6, h: 6.4, fam: 'cream', seed: 45, top: 'glass', room: rm('stargazer', 'who watches the hole in the roof', 49) }, 'lenses']];
const TC = [-14, -92];

function house(B, form, x, z, o, y = 0, yaw) { const a = yaw ?? face(x, z); B.at(x, y, z, a, () => form(B, o)); return a; }
/** The scene that goes with a house: beside the door, never in it */
function yardOf(B, x, z, a, r, name, i, y = 0, side) { if (!name) return; const q = side ?? (i % 2 ? 1 : -1); for (const k of [1, -1]) { const X = x + cos(a) * q * k * (r + 1.3) + sin(a) * r * .7, Z = z - sin(a) * q * k * (r + 1.3) + cos(a) * r * .7, road = nearRoad(X, Z); if (y === 0 && road.road && road.d < road.road.w / 2 + .9) continue; scene(B, name, X, Z, a + q * k * .35, i, y); return [X, Z]; } }

/** The Echo Hall: a half round of standing pipes of stone */
function echoHall(B) { B.at(-64, 0, -30, 1.15, () => { P.plaza(B, K.pave, 0, 0, 11, .11, { hard: 1, wob: 0 }); for (let i = 0; i < 15; i++) { const a = PI + (i - 7) * .19, h = 13 - abs(i - 7) * .95; B.at(sin(a) * 10.4, 0, cos(a) * 10.4, a + PI, () => { B.lathe(S('marble', i % 2 ? '#a894a8' : '#bca8bc', { scale: .6 }), 0, -.5, 0, [[.96, 0], [.9, 1.6], [.8, h], [.96, h + .5], [.96, h + .5], [.7, h + .4], [.6, h - 1]], 14); B.surf(K.dark, 6, 2, (u, v) => { const q = PI * u; return [-cos(q) * .34, 1.5 + (v ? .5 * sin(q) : -.1), .87]; }, { both: true }); B.post(0, 0, .95, h); }); } for (const q of [-1, 1]) candle(B, q * 5, 0, 4, .5, 1.7, 'rose', { solid: 1 }); B.lamp(0, 4, -4, '#c8a0ff', 18, .9, 1); B.spot('echo', 0, 0, 0, {}); }); }
/** The old wall with three pictures that somebody painted long before the wax was found */
function oldWall(B) { B.at(60, 0, -47, 0, () => { B.box(S('ashlar', '#8f8494', { scale: 1.6 }), 0, -1, -4.8, 28, 9, 2, { bev: .3, top: .98 }); B.block(0, -4.8, 28, 2, 8); B.detail(1, () => { for (let i = 0; i < 26; i++) P.boulder(B, ROCK, -14 + i * 1.1, -.1 + (i % 3) * .1, -3.7 + .5 * sin(i * 2.3), .35 + .25 * ((i * .618) % 1), { n: 7, m: 5, solid: false }); }); [[-8, 0], [0, 1], [8, 2]].forEach(([x, k]) => B.at(x, 1.2, -3.7, 0, () => { B.box(S('ashlar', '#c8b8a0'), 0, 0, 0, 6.2, 4.8, .1, { bev: .04 }); B.at(0, 2.4, .08, 0, () => { const o = S('plaster', '#a8543c'), d = S('plaster', '#4a3f4a'), g = S('gold', '#e0ae58'); if (k === 0) { W.hoop(B, o, 0, 0, 0, 1.6, .09, 36); for (let i = 0; i < 12; i++) { const a = TAU * i / 12; B.at(cos(a) * 1.6, sin(a) * 1.6, .06, 0, () => P.emblem(B, d, .26, CLASSES[i], .02)); } } else if (k === 1) { ringPart(B, 1.5, .3, .1, -2.9, .5, { s: o, rim: o, inner: o, gold: g }); for (let i = 0; i < 6; i++) B.beam(d, [1.2 + i * .1, .6 - i * .2, .04], [1.9 + i * .12, 1.2 - i * .34, .04], .05, .05); for (let i = 0; i < 7; i++) B.box(d, -2.3 + i * .22, -1.9, .02, .1, .4 + (i % 2) * .1, .05); } else { for (let i = 0; i < 5; i++) W.hoop(B, i ? d : g, -2 + i, -.4 + .3 * sin(i * 1.7), 0, .34, .05, 18); B.box(d, -.06, -1.9, .02, .12, .5, .05); B.ball(d, 0, -1.4, .02, .09, 8); W.hoop(B, o, 0, 1.2, 0, .6, .06, 24); for (let i = 0; i < 9; i++) { const a = PI + PI * (i + .5) / 9; B.beam(o, [cos(a) * .75, 1.2 + sin(a) * .75, .02], [cos(a) * 1.1, 1.2 + sin(a) * 1.1, .02], .04, .04); } } }); candle(B, 0, 0, 1.2, .32, .9, 'cream'); })); B.spot('pictures', 0, 0, 2, {}); }); }
/** The hollow rock: a shell of stone with one crystal inside */
function hollowRock(B) { B.at(30, 0, 58, PI, () => { B.surf(S('rock', '#7a6f80', { scale: 1 }), 26, 9, (u, v) => { const a = lerp(.42, TAU - .42, u), e = v * PI / 2, r = 5.4 * (1 + .1 * noise(a * 2, v * 3)); return [sin(a) * r * cos(e), 5 * sin(e) - .2, cos(a) * r * cos(e)]; }, { both: true, su: 28, sv: 8 }); for (let i = 0; i < 8; i++) { const a = .9 + i * .62; B.block(sin(a) * 5, cos(a) * 5, 2.6, 1, 3, 0, a); } gem(B, 0, -.2, -1.6, .55, 2.6, '#7ad8ff'); B.lamp(0, 2.4, 0, '#7ad8ff', 13, 1.2, 1); P.bench(B, K, -2.4, 0, 1.2, 1.6); B.spot('hollow', 0, 0, 1, {}); }); }
/** The mine: rails into the seam, a hoist, carts */
function mine(B) {
  outcrop(B, 78, -16, 13, 14, 17, { seed: 3, seams: [[3.6, 5.6, .2, .5, 2.4], [4.2, 6, .62, .5, 1.6, 'honey'], [2.8, 4, .5, .3, 1.4, 'rose']] });
  rails(B, W.curve([22, 3], [46, 9], [66, -8], 18));
  const cart = (x, z, yaw) => scene(B, 'orecart', x, z, yaw, 1); cart(52, 2.4, 1.3);
  B.at(60, 0, -2, -.4, () => { for (const x of [-2, 2]) for (const z of [-2, 2]) B.beam(K.beam, [x * 1.3, 0, z * 1.3], [x * .5, 11, z * .5], .34); for (const y of [3.6, 7.2]) for (const q of [-1, 1]) { const k = 1.3 - .8 * y / 11; B.beam(K.beam, [-2 * k, y, q * 2 * k], [2 * k, y, q * 2 * k], .2); B.beam(K.beam, [q * 2 * k, y, -2 * k], [q * 2 * k, y, 2 * k], .2); } B.mover(0, 11.4, 0, { type: 'spin', axis: [0, 0, 1], speed: .5, far: 200 }, () => { W.hoop(B, IRON, 0, 0, 0, 1.3, .1, 24); for (let i = 0; i < 4; i++) { const a = PI / 4 * i; B.beam(IRON, [cos(a) * 1.3, sin(a) * 1.3, 0], [-cos(a) * 1.3, -sin(a) * 1.3, 0], .08); } }); B.tube(K.rope, [[1.3, 11.4, 0], [1.3, 1.6, 0]], .04, 4); B.box(K.wood, 1.3, .6, 0, 1.5, 1, 1.5, { bev: .05 }); B.block(0, 0, 4, 4, 9); });
}
export default { id: 'hollowdeep', seed: 91, finish: { cell: 1.2, chunk: 66 }, build(B, env) {
  // low quality leaves out the finest layer altogether: fewer triangles and fewer pieces to draw
  if (env?.quality === 'low') { const full = B.detail.bind(B); B.detail = (l, fn) => { if (l < 2) full(l, fn); };
    const move = B.mover.bind(B); B.mover = (x, y, z, m, fn) => (m.far <= 100 && !B.mv ? B.at(x, y, z, 0, fn) : move(x, y, z, m, fn)); }
  B.indoor = 1; const taken = [[0, 0, 26]], doors = []; let nf = 0;
  oldLady(B);
  HOUSES.forEach(([form, x, z, o, sc, yaw], i) => { const a = house(B, form, x, z, o, 0, yaw), r = o.r || 3, front = [x + sin(a) * (r + 1), z + cos(a) * (r + 1)]; taken.push([x, z, r + 2.2]); if (o.porch === false) face2(B, x, z, r * (form === mould ? 1.04 : 1), o.h * (form === mould ? (o.tiers?.[0][1] ?? .58) : 1), o.fam, nf++, { windows: false }); if (form === fallen) taken.push([x - sin(a) * o.l * .6, z - cos(a) * o.l * .6, r + 1.5]); if (o.porch !== false) doors.push(front); const s = yardOf(B, x, z, a, r, sc, i); if (s) taken.push([s[0], s[1], 2]); });
  POSTS.forEach(([x, z, r, h, fam], i) => { candle(B, x, 0, z, r, h, fam, { solid: 1, drips: 9, seed: i * 3 + 1, f: .25 + r * .25, reach: 6 + h }); taken.push([x, z, r + 1]); if (h > 3) face2(B, x, z, r, h, fam, nf++); if (h > 4.5) face2(B, x, z, r, h, fam, nf + 2, { yaw: face(x, z) + 2.4 }); B.detail(1, () => { for (let k = 0; k < 3; k++) PLANT[(i + k * 4) % 9](B, K, x + sin(k * 2.3 + i) * (r + .5), 0, z + cos(k * 2.3 + i) * (r + .5), .9 + .15 * k); }); });
  // the tallow terraces with their homes
  terraces(B, { x: TC[0], z: TC[1], a0: -.95, a1: .95, tiers: [[34, 44, 2.8, { a: .05, w: 4 }, 'amber'], [24, 34, 5.8, { a: .32, w: 3.4 }, 'honey'], [0, 24, 9, { a: -.3, w: 3.2 }, 'cream']] });
  TER.forEach(([a, r, y, o, sc], i) => { const x = TC[0] + sin(a) * r, z = TC[1] + cos(a) * r; house(B, dripped, x, z, o, y, a); yardOf(B, x, z, a, o.r, sc, i, y, a > 0 ? -1 : 1); });
  for (const [a, r, y, s] of [[-.75, 33, 5.8, 3], [-.62, 20, 9, 1], [.66, 19, 9, 2], [.05, 22, 9, 0], [-.3, 37, 2.8, 4]]) { const x = TC[0] + sin(a) * r, z = TC[1] + cos(a) * r; candle(B, x, y, z, .55, 1.6 + s * .5, ['cream', 'honey', 'amber', 'rose', 'bay'][s], { solid: 1, reach: 9 }); B.detail(1, () => { for (let k = 0; k < 7; k++) PLANT[(s + k) % 9](B, K, x + sin(k * 2.4) * (1 + k * .16), y, z + cos(k * 2.4) * (1 + k * .16), 1); }); }
  B.spot('nook', TC[0] - sin(.75) * 15, 9, TC[1] + cos(.75) * 15, {});
  // the keeper's chamberstick, the hung houses, the comb court, the pool
  const hall = face(-33, -43); B.at(-33, 0, -43, hall, () => chamberstick(B, { fam: 'cream', seed: 9, room: rm('keeper', 'Ilse, who keeps the wax book', 50) })); taken.push([-33, -43, 9]); doors.push([-33 + sin(hall) * 9, -43 + cos(hall) * 9]);
  B.at(70, 0, 52, -2.2, () => { tapers(B, { y: 3.4, fam: 'honey', rooms: [rm('twins', 'the two who hung there', 51), rm('weaver', 'Ama of the long wicks', 52)] });
    B.box(K.wood, 0, 3.22, 2.4, 13.6, .18, 4.4, { bev: .03 }); B.floor(0, 2.4, 13.6, 4.4, 3.4); for (const x of [-6.6, -2.2, 2.2, 6.6]) for (const z of [.6, 4.4]) { B.beam(K.beam, [x, -.3, z], [x, 3.25, z], .24); B.post(x, z, .2, 3.1); }
    for (const q of [-1, 1]) P.railing(B, K, [[q * 6.8, 3.4, .3], [q * 6.8, 3.4, 4.6], [q * 1.3, 3.4, 4.6]], 'wood'); B.at(0, 0, 10.8, PI, () => { for (let k = 0; k < 18; k++) B.box(K.wood, 0, -.15, 6.2 * (k + .5) / 18, 2.3, .15 + 3.4 * (k + 1) / 18, 6.2 / 18 + .05, { bev: .02, skip: 'b' }); B.floor(0, 3.1, 2.3, 6.2, 0, { y1: 3.4 }); for (const q of [-1, 1]) { P.railing(B, K, [[q * 1.2, 0, .1], [q * 1.2, 3.4, 6.2]], 'rope'); for (let k = 0; k < 4; k++) B.block(q * 1.3, 6.2 * (k + .5) / 4, .2, 6.2 / 4, 3.4 * (k + .7) / 4); } });
    for (const q of [-1, 1]) candle(B, q * 6.2, 3.4, 4.1, .16, .7, 'honey', { reach: 7 }); }); taken.push([70, 52, 11]); doors.push([70 + sin(-2.2) * 11.5, 52 + cos(-2.2) * 11.5]);
  B.at(51, 0, -16, -PI / 2, () => comb(B, 'honey', ['gdcdgc', 'cwgowc', '.gcwoc', '.cgoc.'], { seed: 1, rooms: [rm('herbalist', 'Oma Quill of the comb', 53), rm('spoons', 'the wax spoon cutter', 54)] }));
  B.at(39, 0, -2.6, PI, () => comb(B, 'amber', ['cdgdc', 'owcg.', '.gwc.'], { seed: 2, dep: 4.6, rooms: [rm('doors', 'Rikke, who paints doors', 55), rm('bells', 'the snuffer bell man', 56)] }));
  taken.push([54, -16, 11], [39, -.5, 9.5]); dippingPool(B, 63, 36, 7); taken.push([63, 36, 10.5]);
  // the four that every village has
  W.kitchen(B, { ...K, wall: S('cobble', '#8a707a') }, -14, 12, 2.2, { roofFn: (w, d) => { const cap = (s, r, y, h) => B.surf(s, 28, 5, (u, v) => { const a = u * TAU, q = (1 - v ** 2.2) * (1 + .05 * sin(a * 7) * (1 - v)); return [sin(a) * q * w * r, y + h * sin(v * PI / 2) - .22 * max(0, sin(a * 9)) * (v < .05 ? 1 : 0), cos(a) * q * d * r]; }, { wrap: true, su: w * 3, sv: 3 }); lit(B, 'amber', [[0, -.4, d * .5, 3.5, .6]], () => cap(WX, .72, -.1, 1.5), { base: .25, foot: 0 }); candle(B, .9, 1.3, -.4, .28, .9, 'cream', { reach: 8 }); } });
  W.shop(B, { ...K, cloth2: S('cloth', '#c9a070') }, 16.5, -8, -1, {}); B.at(-20, 0, -37, .5, () => W.guestHouse(B, { ...K, inner: kOf('honey').inner, wall: S('snow', '#c69a6c', { scale: .55, jit: .04 }), roof: S('snow', '#b4643a', { scale: .5 }) }, 0, 0, 0, {}));
  taken.push([-14, 12, 5], [16.5, -8, 4], [-20, -37, 6]); doors.push([16, -7.5]);
  W.memorial(B, K, 5, 19, PI - .2, 'dark'); W.shrine(B, K, -16, 21, 2.5, 'dark', { stone: K.trim }); W.practiceRing(B, K, 46, 56, 'earth', { r: 7.6, floor: S('dirt', '#8a7468') });
  D.drillYard(B, K, -33, 66, 2.6, { w: 14, d: 10, floor: S('dirt', '#8a6a60', { scale: .7 }), edge: kOf('amber').trim, light: '#ffb45a', lamps: 2.6, post: (b, i, h) => { b.lathe(K.foot, 0, -.2, 0, [[.34, 0], [.3, .34], [.12, .4]], 8); b.cyl(kOf(['cream', 'honey', 'amber', 'rose', 'bay'][i % 5]).trim, 0, .2, 0, .17, .14, h - .3, 9); if (h > 1.5 && i % 3 === 1) W.fire(b, 0, h, 0, .18); }, rail: (b, p, q, low) => { for (const y of low ? [.7] : [.8, 1.4]) b.tube(K.rope, [[p[0], y, p[1]], [(p[0] + q[0]) / 2, y - .2, (p[1] + q[1]) / 2], [q[0], y, q[1]]], .035, 4); } }); taken.push([5, 19, 2.5], [-16, 21, 4], [-33, 66, 11]);
  echoHall(B); oldWall(B); hollowRock(B); mine(B); B.detail(1, () => {
  // where the children play snuffers and sparks
  B.at(12, 0, 59, 0, () => { P.inlay(B, S('plaster', '#d9c4a8'), 0, 0, 3.6, 3.75, .11, 40); for (let i = 0; i < 9; i++) { const a = i * TAU / 9; candle(B, sin(a) * 2.6, 0, cos(a) * 2.6, .1, .22 + .08 * (i % 3), ['cream', 'honey', 'amber', 'rose', 'bay'][i % 5], { fire: i % 3 ? 1 : 0, lamp: 0, drips: 3 }); } for (const [x, z, k] of [[-3.6, 1.2, .25], [3.4, -1.8, -.3]]) { B.beam(K.wood, [x, .05, z], [x + k * 3, 1.9, z], .05); B.lathe(COPPER, x + k * 3, 1.8, z, [[.2, 0], [.22, .03], [.09, .28], [0, .42]], 9); } scene(B, 'toys', -4.4, -2.4, .9, 2); }); taken.push([12, 59, 6]);
  // street lamps: five kinds, each street its own
  const LK = { tallow: ['crook', 'stub'], mine: ['hat', 'crook'], echo: ['caps'], wall: ['stub', 'hat'], terrace: ['tree'], ring: ['stub', 'tree'], dark: ['hat'], sleep: ['caps'], moth: ['caps', 'stub'], west: ['tree', 'caps'], south: ['crook'], melt: ['crook', 'stub'] };
  let n = 0; for (const R of ROADS) D.along(R.p, R.id === 'dark' ? 18 : 15, (x, z, yaw, i) => { const q = i % 2 ? 1 : -1, w = R.w / 2 + .75, X = x + cos(yaw) * w * q, Z = z - sin(yaw) * w * q; if (hypot(X, Z) < 17 || taken.some((c) => hypot(X - c[0], Z - c[1]) < c[2] * .8) || nearRoad(X, Z).d < R.w / 2 + .2) return; const kind = LK[R.id][i % LK[R.id].length]; lampAt(B, kind, X, Z, yaw - q * PI / 2, n++); taken.push([X, Z, .9]); if (n % 4 === 0) moths(B, X, 2.7, Z, .8, 2); });
  for (const [x, z, sc] of [[-12, 20, 'honey'], [20, 13, 'cats'], [-10, -20, 'kettle'], [13, -18, 'casks'], [-21, -15, 'rest'], [20, -22, 'jars'], [-27, 15, 'wicks']]) { scene(B, sc, x, z, face(x, z), n++); taken.push([x, z, 2]); }
  ground(B, doors); overhead(B); }); gardens(B, taken); groves(B, taken, env?.quality === 'low');
} };
