// Who lives in Lanternport and in what: the lists of houses for each quarter, and what stands before their doors.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise } from '../kit/mesh.js';
import { rng } from '../../../util.js';
import * as P from '../kit/parts.js';
import * as N from '../kit/nature.js';
import * as D from '../kit/deco_a.js';
import * as E2 from '../kit/deco_b.js';
import * as W from '../kit/village.js';
import * as L from './lanternport_parts.js';
import './lanternport_lands.js';
import { slice, over as above } from './lanternport_row.js';
import { room } from './lanternport_rooms.js';
const { K, skin, FORM } = L;

// form, width, depth, floors, [wall, upper wall, roof, more], who lives there (key of lanternport_rooms.js), extras. A door in the front: d; w window, s shop window, b balcony, . wall
const h = (form, w, d, f, c, who, o = {}) => ({ form, w, d, f, c, who, ...o });
export const LIST = {
  // the lantern makers: between the square and the Lantern canal
  lanes: [
    h('fin', 6.4, 7.6, 2, ['apricot', 'cream', 'teal'], 'paper', { front: ['sd', 'ww'], stuff: 'racks', sign: 'book' }),
    h('bell', 7.2, 7.2, 1, ['cream', '', 'teal'], 'glass', { stuff: 'glassyard', glow: '#8fd8cc' }),
    h('stack', 5.6, 6.6, 3, ['teal', 'cream', 'indigo'], 'fold', { front: ['wd', 'ww', 'w'], stuff: 'birds' }),
    h('sand', 6.6, 7, 2, ['apricot', 'cream', 'crimson'], 'potter', { front: ['dw', 'ww'], stuff: 'pots' }),
    h('fold', 6.8, 7, 2, ['crimson', 'cream', 'copper'], 'dye', { front: ['dw', 'wbw'], stuff: 'dyepots' }),
    h('marsh', 6.6, 7, 1, ['indigo', '', 'teal'], 'reed', { front: ['wdw'], stuff: 'reeds' }),
    h('pleat', 5.8, 5.8, 2, ['indigo', '', 'crimson'], 'wick', { front: ['wd'], stuff: 'wax' }),
    h('fin', 5.6, 7.2, 3, ['crimson', 'scale', 'indigo', { scale: 'crimson' }], 'moth', { front: ['wd', 'bw', 'ww'], stuff: 'plants' }),
    h('gate', 4.6, 6.6, 2, ['teal', 'apricot', 'teal'], 'twinA', { who2: 'twinB', wide: 12.4, k2: ['crimson', 'cream', 'indigo'], stuff: 'none' }),
    h('buoy', 6.6, 6.6, 2, ['teal', 'cream', 'indigo'], 'floats', { stuff: 'floats' }),
  ],
  // east of the square: inns, cookshops, people who measure and trade
  inns: [
    h('fin', 7.6, 8, 3, ['crimson', 'apricot', 'indigo'], 'innmoon', { front: ['wdw', 'wbw', 'ww'], stuff: 'tables', sign: 'cup' }),
    h('store', 8.4, 7.6, 3, ['cream', 'plank', 'teal', { plank: 'indigo' }], 'smith', { front: ['.d.', '...', '...'], stuff: 'forge', sign: 'hammer' }),
    h('sand', 6.8, 7.2, 2, ['apricot', 'crimson', 'teal'], 'baker', { front: ['ds', 'ww'], stuff: 'sacks', sign: 'cane' }),
    h('loaf', 10, 6.4, 2, ['teal', 'cream', 'crimson'], 'innboat', { stuff: 'tables' }),
    h('crag', 5.8, 7, 4, ['indigo', 'cream', 'slate'], 'chart', { front: ['wd', 'ww', 'w.', 'ww'], stuff: 'plants', sign: 'star' }),
    h('frost', 7, 7.4, 2, ['teal', 'cream', 'teal'], 'tailor', { front: ['ds', 'wbw'], stuff: 'cloth', sign: 'scissors' }),
    h('fold', 7, 7.2, 2, ['indigo', 'apricot', 'teal'], 'spice', { front: ['sd', 'www'], stuff: 'sacks' }),
    h('bell', 6.8, 6.8, 1, ['apricot', '', 'crimson'], 'clock', { glow: '#ffc890', lc: '#ffb878', stuff: 'plants' }),
    h('hull', 6.4, 7, 1, ['crimson', '', 'crimson'], 'cook', { front: ['wdw'], stuff: 'tables' }),
  ],
  // the market side, south of the Grand canal: awake at night
  market: [
    h('stack', 6.6, 7, 3, ['crimson', 'teal', 'copper'], 'noodle', { front: ['sd', 'ww', 'w'], stuff: 'tables', sign: 'bowl' }),
    h('fin', 7.4, 8, 3, ['indigo', 'cream', 'crimson'], 'innnight', { front: ['wdw', 'wbw', 'ww'], stuff: 'tables', sign: 'crescent' }),
    h('grove', 6.4, 7.2, 2, ['crimson', 'plank', 'teal', { plank: 'apricot' }], 'perfume', { front: ['ds', 'ww'], stuff: 'plants', sign: 'flask' }),
    h('pleat', 6.2, 6.2, 2, ['apricot', '', 'teal'], 'mask', { front: ['dw'], glow: '#ff9a6a', stuff: 'masks' }),
    h('marsh', 6.4, 7, 2, ['teal', 'cream', 'teal'], 'eel', { front: ['wd', 'ww'], stuff: 'tubs' }),
    h('buoy', 7, 7, 2, ['crimson', 'cream', 'copper'], 'pearl', { glow: '#ffd0c0', stuff: 'floats' }),
    h('loaf', 9.6, 6.2, 1, ['teal', '', 'copper'], 'bath', { stuff: 'tubs' }),
    h('fold', 6.6, 7, 2, ['apricot', 'crimson', 'indigo'], 'games', { front: ['dw', 'wbw'], stuff: 'toys' }),
    h('hull', 6.8, 7.6, 1, ['apricot', '', 'indigo'], 'shipwright', { front: ['wdw'], stuff: 'oars' }),
  ],
  // gardens west of the Lantern canal
  garden: [
    h('hull', 7, 8, 1, ['cream', '', 'teal'], 'gardener', { front: ['wdw'], stuff: 'garden' }),
    h('grove', 6.2, 7, 2, ['teal', 'plank', 'teal', { plank: 'teal' }], 'seeds', { front: ['wd', 'ww'], stuff: 'garden' }),
    h('loaf', 9, 6, 1, ['apricot', '', 'crimson'], 'bees', { stuff: 'garden' }),
    h('bell', 6.8, 6.8, 1, ['teal', '', 'copper'], 'orchid', { glow: '#b8e8a8', lc: '#b8f0a0', stuff: 'garden' }),
    h('crag', 5.8, 6.8, 3, ['crimson', 'cream', 'slate'], 'pilot', { front: ['wd', 'ww', 'w.'], stuff: 'oars' }),
  ],
  // the hill, stair over stair
  hill: [
    h('frost', 6.4, 6.8, 2, ['indigo', 'teal', 'teal'], 'cold', { front: ['wd', 'wb'], stuff: 'pots' }),
    h('stack', 5.8, 6.4, 3, ['teal', 'apricot', 'crimson'], 'bird', { front: ['dw', 'ww', 'w'], stuff: 'birds' }),
    h('loft', 5.8, 6.4, 2, ['cream', 'scale', 'indigo', { scale: 'teal' }], 'lamplighter', { front: ['wd', 'ww'], stuff: 'ladders' }),
    h('sand', 6.2, 6.6, 2, ['crimson', 'apricot', 'copper'], 'cats', { front: ['wd', 'ww'], stuff: 'pots' }),
    h('fold', 6.4, 6.6, 2, ['indigo', 'cream', 'crimson'], 'letters', { front: ['ds', 'ww'], stuff: 'pots', sign: 'quills' }),
    h('pleat', 5.6, 5.6, 2, ['teal', '', 'indigo'], 'dreams', { front: ['dw'], glow: '#ffc070', stuff: 'plants' }),
    h('loft', 5.6, 6.2, 2, ['apricot', 'cream', 'teal'], 'star', { front: ['wd', 'ww'], stuff: 'plants', sign: 'star' }),
    h('buoy', 6, 6, 2, ['indigo', 'cream', 'teal'], 'echo', { glow: '#ffc078', stuff: 'none' }),
  ],
};
const WAL = ['apricot', 'teal', 'crimson', 'indigo'], ROF = ['teal', 'crimson', 'indigo', 'slate', 'teal', 'copper'], LEAD = { lanes: 0, inns: 2, market: 1, hill: 3, harbour: 2, garden: 1, stage: 3, square: 0 };
/** Where people from one country settled next to each other: x, z, r. */
export const REG = [['sand', 82, 84, 27], ['frost', 124, -8, 34], ['grove', -90, -40, 44], ['marsh', -84, 78, 34], ['grove', -38, -92, 15], ['marsh', -40, 88, 19], ['crag', 28, -160, 44], ['sand', 66, -58, 13], ['frost', -22, -6, 12], ['crag', 128, -110, 26], ['crag', 24, 130, 20]];
const land = (x, z, n) => { for (const [m, a, b, r] of REG) if (hypot(x - a, z - b) < r && n % 5 !== 3) return m; return n % 11 === 6 ? ['sand', 'frost', 'grove', 'marsh', 'crag'][n % 5] : 'town'; };
/** The hand-out for site.lots(). */
export function dealer() {
  const ix = {}, last = {}; return {
    open(zn, peek) { const z = LIST[zn] ? zn : { square: ['inns', 'lanes', 'market'], stage: ['inns', 'market'], harbour: ['market', 'inns'] }[zn]?.find((q) => (ix[q] || 0) < LIST[q].length), l = LIST[z] || [], i = ix[z] || 0; if (i >= l.length) return null; if (!peek) ix[z] = i + 1; const q = l[i]; return { ...q, w0: q.w, w: q.wide || q.w, open: true, seed: i * 7 + z.length }; },
    left: () => Object.entries(LIST).flatMap(([z, l]) => l.slice(ix[z] || 0).map((q) => q.who)),
    shut(zn, x, z, n, o) { const lead = LEAD[zn] ?? 0, a = n % 2 ? lead : (lead + 1 + (n >> 1) % 3) % 4, man = land(x, z, n), tall = o.tier ? [2, 3, 2][n % 3] : hypot(x, z) > 132 ? 2 + n % 2 : o.water ? [4, 3, 4, 5, 3][n % 5] : [3, 4, 3, 5, 4, 3, 4][n % 7]; void last; return { form: 'row', man, f: man === 'crag' ? tall + (o.tier ? 0 : 1) : man === 'marsh' ? min(3, tall) : tall, c: [WAL[a], n % 3 ? 'scale' : 'plank', ROF[(n * 5 + (n / 6 | 0)) % 6], { scale: WAL[a], plank: WAL[a] }], seed: n * 5 + zn.length * 3, open: false, stuff: ['pots', 'plants', 'crates', 'none', 'none', 'cloth', 'none'][n % 7] }; } };
}
const WINS = [{ ww: .95, wh: 1.65, arch: 1 }, { ww: .8, wh: 1.85, sill: .7 }, { ww: 1.15, wh: 1.3, arch: 1, rise: .25 }, { ww: 1.05, wh: 1.1, arch: 1, rise: .5, sill: 1.05 }, { ww: .62, wh: 1.9, arch: 1, rise: .45, sill: .6 }];
const DOORS = [{ arch: 1, dw: 1.35 }, { dw: 1.4, dh: 2.3 }, { arch: 1, dw: 1.4, rise: .7 }, { dw: 1.35, canopy: 'tile' }, { arch: 1, dw: 1.35, key: 1 }];

const ROUND = ['bell', 'buoy', 'loaf', 'gate', 'pleat'], MANY = { fin: 'town', stack: 'town', fold: 'town', loft: 'town', store: 'town', hull: 'town', row: 'town' }, TOPS = { fin: 'fin', fold: 'fold', loft: 'loft', store: 'vault', hull: 'hull', stack: 'terrace' };
/** Draws one house with all that belongs to it. */
export function house(B, q) {
  const i = q.seed, R = rng(i * 131 + 7), [a, b, r, so] = q.c; B.at(q.x, q.y || 0, q.z, q.yaw, () => {
    if (ROUND.includes(q.form)) { const k = skin(a === 'cream' ? 'apricot' : a, b === 'cream' ? a : b, r, i, so || {}), fr = q.front || ['w.w']; const o = { w: q.w0, d: q.d, f: q.f, i, front: fr, side: ['.', '.', '.'], win: WINS[i % 5], door: { ...DOORS[(i * 3 + 1) % 5], leaf: leaves[(i + (i / 3 | 0)) % leaves.length] }, lc: q.lc, room: room(q.who, i), room2: q.who2 ? room(q.who2, i + 1) : false }; if (q.glow) o.c = q.glow; if (q.form === 'gate' && q.k2) o.k2 = skin(...q.k2, i + 1); front(B, k, q, o, FORM[q.form](B, k, o), R); return; }
    const a1 = a === 'cream' ? ['apricot', 'teal', 'crimson', 'indigo'][i % 4] : a, k = skin(a1, q.open ? (i % 2 ? 'scale' : 'plank') : b, r, i, { scale: a1, plank: a1 }), man = q.man || MANY[q.form] || q.form, fr = q.open ? q.front[0] : ['w.w', '...', '.w.'][i % 3];
    const f = q.open && !q.tier ? max(3, q.f) : q.f, o = { w: q.w, d: q.d, f, i, man, front: fr, top: q.open ? TOPS[q.form] : undefined, win: WINS[i % 5], door: { ...DOORS[(i * 3 + 1) % 5], leaf: leaves[(i + (i / 3 | 0)) % leaves.length] }, room: q.open ? room(q.who, i) : false, back: q.water ? 'water' : '', g: q.n, sl: q.sl, sr: q.sr, lamp: q.open || i % 3 === 0 };
    const res = E2.age(B, { bands: [[0, '#5f5848', .42], [.8, '#8a7f68', .16], [3, '#b8a888', .03], [f * 2.8, '#f4e6c8', .2], [f * 2.8 + 6, '#c8c0a0', .16]], patch: .15, hue: .07, under: .3, seed: i * 1.37, lee: { dir: 2.6, c: '#8a8a70', a: .14 } }, () => slice(B, k, o)); q.top = res.top; q.eave = res.y; q.zf = res.zf;
    const fz = q.d / 2, n = fr.length, dx = q.open ? -q.w / 2 + q.w / n * (fr.indexOf('d') + .5) : 0, sx = dx > 0 ? -1 : dx < 0 ? 1 : i % 2 ? 1 : -1; if (q.sign) E2.sign(B, k, sx * q.w * .42, 2.55, fz + .1, q.sign, { s: .9 }); if (i % 3 === 2) B.detail(1, () => N.ivy(B, k, sx > 0 ? q.w * .25 : -q.w / 2, sx > 0 ? q.w / 2 : -q.w * .25, 2.8, 2.4, 14, fz + .06)); if (q.water) portal(B, k, q, i);
    B.detail(q.open ? 1 : 2, () => STUFF[q.stuff || 'pots']?.(B, k, { w: q.w, z: fz + .12, sx, i, R, dx }));
  });
}
/** Somebody's bedroom over a lane. */
export function across(B, o) { const c = ['apricot', 'teal', 'crimson', 'indigo'][(o.n * 3 + 1) % 4]; B.at(o.x, 0, o.z, o.yaw, () => above(B, skin(c, 'plank', ROF[o.n % 6], o.n, { plank: c }), o.w, o.n)); }
/** The gate a house of the water has for its boat: dark arch in the quay wall, a grate half up, a lantern and what floats there. */
function portal(B, k, q, i) { B.at(0, 0, -(q.d / 2 + .3), PI, () => { const z = .5, r = min(1.45, q.w * .27); B.slab(L.TAR, [[-r, -4.6], [r, -4.6], ...Array.from({ length: 9 }, (_, j) => [cos(PI * j / 8) * r, -2.4 + sin(PI * j / 8) * r * .8])], z, { back: false }); B.detail(1, () => { for (let j = 0; j < 8; j++) { const a = PI * j / 8, b = PI * (j + 1) / 8; B.beam(k.trim, [cos(a) * r * 1.08, -2.4 + sin(a) * r * .88, z + .04], [cos(b) * r * 1.08, -2.4 + sin(b) * r * .88, z + .04], .2); } for (const e of [-1, 1]) B.box(k.trim, e * r * 1.08, -4.6, z + .04, .2, 2.2, .16); if (i % 3) for (let j = 0; j < 5; j++) B.box(k.metal, lerp(-r * .8, r * .8, j / 4), -3.1 - (i % 2) * .7, z + .1, .06, 1.6, .05); }); if (i % 2) L.arm(B, k, r + .5, -1.3, z - .1, [5, 1, 4, 0][i % 4], i, { l: .7, light: i % 4 === 1 ? 1 : 0 }); }); }
/** The leaves of the doors: boards, a round light in the middle, a fish carved into it, a grid of paper, two colours. */
const leaves = [undefined, (B, K0, w, h0, ar) => { slabDoor(B, K0, w, h0, ar); B.lathe2 = 0; B.at(w / 2, h0 * .66, .035, 0, () => { W.hoop(B, K0.metal, 0, 0, 0, .24, .035, 14); B.surf(L.glass('#ffc878', 1.2), 10, 1, (u, v) => [cos(u * TAU) * .22 * v, sin(u * TAU) * .22 * v, .005], { nrm: () => [0, 0, 1], su: 1, sv: 1 }); }); }, (B, K0, w, h0, ar) => { slabDoor(B, K0, w, h0, ar); B.at(w / 2, h0 * .5, .04, 0, () => { B.slab(K0.gold, [[.0, .5], [.2, .2], [.16, -.12], [.24, -.42], [0, -.28], [-.24, -.42], [-.16, -.12], [-.2, .2]], .02, { back: false }); }); }, (B, K0, w, h0, ar) => { slabDoor(B, K0, w, h0, ar); for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) B.box(L.paper('#ffe6b0', .9), w * (.3 + .4 * c), h0 * (.3 + .2 * r), .035, w * .3, h0 * .15, .012); }, (B, K0, w, h0, ar) => { slabDoor(B, K0, w, h0, ar); for (let r = 0; r < 4; r++) B.box(K0.trim, w / 2, .3 + r * h0 * .23, .04, w * .82, .1, .03, { roll: r % 2 ? .22 : -.22 }); }];
function slabDoor(B, K0, w, h0, ar) { const n = ar ? 8 : 1, P1 = [[0, .02], [w, .02]]; for (let i = 0; i <= n; i++) { const x = w * (1 - i / n), hw = w / 2; P1.push([x, h0 + (ar ? Math.sqrt(max(0, 1 - ((x - hw) / hw) ** 2)) * ar : 0) - .012]); } B.slab(K0.door, P1, .06, { edge: K0.beam }); B.ball(K0.metal, w - .16, 1, .05, .05, 6); B.ball(K0.metal, w - .16, 1, -.11, .05, 6); for (const y of [.4, h0 - .35]) B.box(K0.metal, w * .32, y, .015, w * .55, .07, .025); }

const SOIL = S('cobble', '#8a7c68', { scale: .55 });
/** The two metres before a front, the walls beside the windows, the sign. */
function front(B, k, q, o, res, R) {
  const w = q.w, d = q.d, z = d / 2, i = q.seed, fr = o.front[0], n = fr.length, dx = !q.open ? 0 : ['bell', 'buoy', 'loaf'].includes(q.form) ? 0 : q.form === 'gate' ? 99 : -q.w0 / 2 + q.w0 / n * (fr.indexOf('d') + .5), round1 = ['bell', 'buoy', 'loaf'].includes(q.form), sx = dx > 0 ? -1 : dx < 0 ? 1 : i % 2 ? 1 : -1;
  if (!q.open && q.form !== 'gate') { if (round1) L.shut(B, k, 0, z + .1, [2, 2, 1][i % 3]); else L.shutter(B, k, 0, z, i); }
  if (!round1 && q.form !== 'gate') { if (q.f > 1 && (q.open || i % 2)) L.frieze(B, k.trim, q.w0 - .2, 3.02, z + .01, i % 4, .3); if (i % 5 === 2 && q.f > 1 && q.form === 'fin') L.oriel(B, k, sx * q.w0 * .22, 3.6, z, 1.6, 1.7, { s: k.trim }); if (i % 6 === 4 && q.f > 1 && q.form !== 'stack') L.netBalcony(B, k, sx * q.w0 * .2, 3.5, z, 2.3, i); if (q.open || i % 2) L.arm(B, k, clamp(dx + sx * 1.35, -w / 2 + .3, w / 2 - .3), 2.75, z, (i * 3 + 1) % 6, i, { light: q.open || i % 2 ? 1 : 0 }); if (q.sign) E2.sign(B, k, sx * q.w0 * .42, 3.15, z, q.sign, { s: .9 }); if (i % 4 === 2) B.detail(1, () => { const x = -sx * (q.w0 / 2 - .12); B.tube(L.VERD, [[x, res.y - .1, z + .1], [x, .5, z + .1], [x, .2, z + .3]], .06, 6); }); if (i % 3 === 2) B.detail(1, () => N.ivy(B, k, sx > 0 ? q.w0 * .2 : -q.w0 / 2, sx > 0 ? q.w0 / 2 : -q.w0 * .2, 2.9, 2.4, 20, .3)); }
  if (!q.tier && !round1 && q.form !== 'gate' && !['sand', 'crag', 'marsh', 'grove'].includes(q.form) && res.y > 4 && i % 3 !== 1 && q.form !== 'stack' && q.form !== 'pleat') L.flue(B, k, -sx * q.w0 * .27, res.y + (res.H || 2) * .25, -d * .2, i % 4, (res.H || 2) * .55 + .4);
  if (!q.tier && !round1 && q.form !== 'gate' && i % 3 !== 1) for (const e of i % 2 ? [1] : [-1]) B.at(e * (q.w0 / 2 + .015), .9, -.1, e * PI / 2, () => L.mural(B, k, d - 1.2, min(res.y - 1.2, 5), i));
  // foot of the wall: damp, a little moss
  if (!round1 && q.form !== 'gate' && !q.tier) B.detail(q.open ? 1 : 2, () => D.boxFoot(B, q.w0 + .24, d + .24, { s: SOIL, w: 1.1, weeds: K.grass, y: .068, gap: q.open ? .9 : 2.6, n: q.open ? 0 : 18 }));
  B.detail(q.open ? 1 : 2, () => STUFF[q.stuff || 'pots']?.(B, k, { w: q.w0, z: z + .2, sx, i, R, dx }));
}
const spread = (o, a = .3) => o.sx * o.w * a;
export const STUFF = {
  none() {},
  pots(B, k, o) { P.pot(B, k, spread(o, .4), o.z + .45, .95, 0, 'flower'); B.detail(1, () => { P.pot(B, k, spread(o, .28), o.z + .4, .65, 0, 'bush'); if (o.i % 2) E2.cat(B, spread(o, .1), .05, o.z + .7, o.i, ['#d98a4a', '#5a5460', '#efe2cc'][o.i % 3], 'loaf'); }); },
  plants(B, k, o) { B.box(k.wood, spread(o, .32), 0, o.z + .4, 1.5, .42, .55, { bev: .03 }); N.flowerBed(B, k, spread(o, .32), o.z + .4, 1.4, .5, .4, 12); B.block(spread(o, .32), o.z + .4, 1.5, .55, .6); if (o.i % 2) P.bench(B, k, spread(o, .02) + o.sx * .1, o.z + .35, 0, 1.2); },
  crates(B, k, o) { L.crate(B, k, spread(o, .34), o.z + .5, .85, .15); L.crate(B, k, spread(o, .34) - o.sx * .1, o.z + .5, .6, .5, .85); P.barrel(B, k, spread(o, .16), o.z + .45, .95); },
  floats(B, k, o) { B.detail(1, () => { for (let j = 0; j < 5; j++) B.at(spread(o, .22) + (j % 3) * .5 * o.sx, .28 + (j > 2 ? .42 : 0), o.z + .5 + (j % 2) * .25, 0, () => L.float(B, .26, ['#6fd8c0', '#ffc070', '#9ac0ff', '#ff9a7a'][j % 4], { up: 0 })); }); B.post(spread(o, .3), o.z + .5, .5, .8); },
  cloth(B, k, o) { B.detail(1, () => D.laundry(B, k, [-o.w * .45, 3.3, o.z + .5], [o.w * .45, 3.45, o.z + .5], [L.cl('#f0e4c8'), L.cl('#d8705a'), L.cl('#6fa8a8'), L.cl('#e2b04a')], { sag: .2 })); D.basket(B, k, spread(o, .35), 0, o.z + .5, .32); },
  racks(B, k, o) { B.at(spread(o, .36), 0, o.z + .8, .1, () => { for (const q of [-1, 1]) B.beam(k.wood, [q * .9, 0, 0], [q * .9, 2, 0], .07); for (let j = 0; j < 3; j++) B.beam(k.wood, [-.95, .7 + j * .6, 0], [.95, .7 + j * .6, 0], .04); B.detail(1, () => { for (let j = 0; j < 3; j++) for (let m = 0; m < 3; m++) B.surf(L.paper(['#ffe6b8', '#ffb880', '#a8e0d8'][(j + m) % 3], .7), 2, 2, (u, v) => [-.6 + m * .6 + (u - .5) * .5, .68 + j * .6 - v * .46, .03 + .05 * sin(v * 3 + m)], { both: true, su: .5, sv: .5, swayf: (u, v) => v * .3 }); }); B.block(0, 0, 1.9, .2, 1.8); }); },
  birds(B, k, o) { for (let j = 0; j < 7; j++) B.at(-o.w * .42 + j * o.w * .14, 3.3 + .35 * sin(j * 2.1), o.z + .75 + .3 * cos(j * 1.7), j * .9, () => L.bird(B, .55, j)); B.detail(1, () => B.tube(L.CORD, [[-o.w * .48, 3.7, o.z], [0, 3.45, o.z + .75], [o.w * .48, 3.7, o.z]], .015, 3)); P.bench(B, k, spread(o, .28), o.z + .4, 0, 1.3); },
  glassyard(B, k, o) { B.at(spread(o, .52), 0, o.z - .4, 0, () => { E2.rack(B, k, 1.7, 3, 4, (B2, j, r) => L.bell(B2, .13, ['#8fe0d8', '#ffc078', '#c8b0ff', '#ff9a8a'][((j || 0) + (r || 0)) % 4], { up: .02 })); B.block(0, 0, 1.7, .5, 1.8); }); },
  dyepots(B, k, o) { for (let j = 0; j < 3; j++) E2.tub(B, k, spread(o, .4) - o.sx * j * .95, o.z + .55 + (j % 2) * .3, .42, .55, W.LIQ(4, ['#c04438', '#2f7f84', '#e2b04a'][j])); },
  wax(B, k, o) { B.detail(1, () => { for (let j = 0; j < 12; j++) B.cyl(L.pl(['#fbe6b8', '#f0c090', '#e89070'][j % 3]), spread(o, .3) + (j % 4) * .16, 1.0, o.z + .3 + (j / 4 | 0) * .16, .045, .04, .3 + .1 * (j % 3), 6); }); B.box(k.wood, spread(o, .3) + .24, .9, o.z + .46, .9, .09, .7, { bev: .02 }); for (const q of [-1, 1]) B.box(k.beam, spread(o, .3) + .24 + q * .36, 0, o.z + .46, .1, .9, .6); B.block(spread(o, .3) + .24, o.z + .46, .9, .7, 1); },
  reeds(B, k, o) { for (let j = 0; j < 3; j++) B.at(spread(o, .34) - o.sx * j * .5, 0, o.z + .45, j, () => { B.lathe(S('thatch', '#c8a860'), 0, 0, 0, [[.2, 0], [.16, .8], [.24, 1.7], [0, 1.72]], 9); B.cyl(k.rope, 0, .75, 0, .18, .18, .1, 9); }); B.post(spread(o, .28), o.z + .45, .5, 1.6); },
  kites(B, k, o) { D.kite(B, k, 0, res0, 0, 5, ['#d8483a', '#f0b84a'], { dx: 3, dz: 5 }); STUFF.pots(B, k, o); },
  toys(B, k, o) { D.toys(B, k, spread(o, .3), o.z + .8, .4); B.detail(1, () => E2.hop(B, [L.pl('#e8a35c'), L.pl('#3f8f92')], o.dx, o.z + 1.1, 0, 5, .08, .26)); },
  tables(B, k, o) { for (let j = 0; j < 2; j++) { const x = spread(o, .38) - o.sx * j * 1.7, z = o.z + 1; if (abs(x - o.dx) < 1.3) continue; D.table(B, k, x, z, { r: .5 }); for (const q of [-1, 1]) B.cyl(k.wood, x + q * .75, 0, z + .1, .18, .2, .46, 8); B.at(x, .8, z, 0, () => L.pleat(B, .1, .2, L.LAMPS[(o.i + j) % 6], { up: 0 })); } },
  sacks(B, k, o) { for (let j = 0; j < 3; j++) P.sack(B, k, spread(o, .4) - o.sx * j * .6, o.z + .4 + (j % 2) * .25, .9); D.basket(B, k, spread(o, .1), 0, o.z + .6, .3, L.pl(['#d88a3a', '#c04438', '#e2c04a'][o.i % 3])); },
  forge(B, k, o) { W.anvil?.(B, k, spread(o, .38), o.z + .9, .4); D.logs(B, k, spread(o, .42), o.z + .3, 0, 1.4, .7); },
  masks(B, k, o) { B.detail(1, () => { for (let j = 0; j < 5; j++) B.at(-o.w * .4 + j * o.w * .2, 2.7 + .15 * (j % 2), o.z - .12, 0, () => { B.lathe2 = 0; B.surf(L.paper(['#fff0d0', '#ff9a7a', '#8fe0d8', '#ffd06a', '#c8b0ff'][j], .9), 8, 6, (u, v) => { const a = lerp(-1, 1, u), b2 = lerp(-1, 1, v); return [a * .2 * Math.sqrt(max(0, 1 - b2 * b2 * .7)), b2 * .27, .12 * (1 - a * a) * (1 - b2 * b2 * .6)]; }, { both: true, su: 1, sv: 1 }); for (const q of [-1, 1]) B.ball(k.dark || L.IRON, q * .08, .02, .09, .035, 6); }); }); STUFF.pots(B, k, o); },
  tubs(B, k, o) { for (let j = 0; j < 2; j++) E2.tub(B, k, spread(o, .38) - o.sx * j * 1.15, o.z + .6, .5, .6, W.LIQ(0, '#4f8f92')); },
  ropes(B, k, o) { for (let j = 0; j < 3; j++) B.at(spread(o, .36) - o.sx * (j % 2) * .85, j === 2 ? .32 : 0, o.z + .55 + (j % 2) * .2, 0, () => { for (let m = 0; m < 3; m++) W.hoop(B, k.rope, 0, .08 + m * .12, 0, .36 - m * .02, .07, 16, { flat: 1 }); }); },
  oars(B, k, o) { for (let j = 0; j < 4; j++) { const x = spread(o, .28) + j * .22 * o.sx; B.beam(k.wood, [x, 0, o.z + .55], [x + .1, 2.5, o.z + .02], .06); B.box(pk2(j), x + .1, 2.1, o.z + .03, .2, .7, .04, { top: .7 }); } L.crate(B, k, spread(o, .1), o.z + .5, .6, .2); },
  nets(B, k, o) { B.at(spread(o, .5), 0, o.z + 1.1, .2, () => { for (const q of [-1, 1]) B.beam(k.wood, [q * 1.4, 0, 0], [q * 1.4, 2.3, 0], .1); B.beam(k.wood, [-1.5, 2.2, 0], [1.5, 2.2, 0], .08); B.surf(L.NET, 8, 5, (u, v) => [lerp(-1.3, 1.3, u), 2.2 - v * (1.7 + .2 * sin(u * 8)), .12 * sin(u * 9 + v * 3)], { both: true, su: 2.6, sv: 2, swayf: (u, v) => v * .3 }); B.block(0, 0, 2.8, .2, 2); }); },
  ladders(B, k, o) { for (let j = 0; j < 2; j++) D.ladder(B, k, spread(o, .3) + j * .6 * o.sx, 0, o.z + .02, 0, 2.7 + j * .4, .22); for (let j = 0; j < 3; j++) B.at(spread(o, .1) + j * .4, .3, o.z + .5, 0, () => L.pleat(B, .2, .44, L.LAMPS[j], { up: 0 })); },
  garden(B, k, o) { const kk = { ...k, grass: K.grass }; D.garden(B, kk, spread(o, .55), o.z + 1.7, 0, { w: 2.6, d: 2.4 }); STUFF.plants(B, k, o); },
};
const res0 = 7, pk2 = (j) => L.pk(['#c04438', '#e2b04a', '#2f7f84', '#f3e3c0'][j % 4]);
