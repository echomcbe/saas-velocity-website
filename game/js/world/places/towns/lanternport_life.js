// The quarters of Lanternport: what must stand where the game looks for it, and the life around it.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as N from '../kit/nature.js';
import * as D from '../kit/deco_a.js';
import * as E2 from '../kit/deco_b.js';
import * as W from '../kit/village.js';
import * as L from './lanternport_parts.js';
import * as T from './lanternport_site.js';
import * as G from './lanternport_big.js';
import { slice } from './lanternport_row.js';
import { work } from './lanternport_work.js';
import * as U from './lanternport_quarters.js';
import { room } from './lanternport_rooms.js';
const { K, hang, string } = L, { SQ, MK, BAS } = T;
export const LOOK = .62, MOUTH = [[227, 17, '#d8604a', '#ff8a4a'], [227, 46.5, '#2f7f84', '#7ae0d0']];
const BIG = { sand: .1, frost: .5, crag: .3 }, WC = { apricot: '#d99a5c', teal: '#4d8c8a', crimson: '#a84c40', indigo: '#56689a', cream: '#d99a5c', gold: '#e2b04a', plum: '#8a4f78', rose: '#e09a92', sea: '#93bd98' }, RC = { teal: '#2f7078', indigo: '#3f4f80', crimson: '#a4443a', sea: '#5f9a86', gold: '#c08a3a', plum: '#6f4468', slate: '#5a6470', copper: '#6fa892' };
export function farHouse(B, h) { B.at(h.x, h.y || 0, h.z, h.yaw, () => { const y = h.f * 2.8 + .35, w = L.pl(WC[h.c[0]]), r = (h.man || h.form) === 'frost' ? L.pl('#e4ecec') : (h.man || h.form) === 'marsh' ? L.pl('#b89a58') : (h.man || h.form) === 'sand' ? w : L.ti(RC[h.c[2]]), g = h.w * (BIG[h.man || h.form] || .7), a = h.w / 2 + .3, d = h.d / 2; B.box(w, 0, -1, 0, h.w, y + 1, h.d); if (h.form === 'pleat') B.lathe(L.paper('#ffb458', 1.25), 0, 2.8, 0, [[2, 0], [2.7, 2], [2, 4.2], [0, 6]], 7); else { B.quad(r, [a, y - .2, d + .4], [a, y - .2, -d - .3], [0, y + g * .7, -d - .3], [0, y + g, d + 1.2]); B.quad(r, [-a, y - .2, -d - .3], [-a, y - .2, d + .4], [0, y + g, d + 1.2], [0, y + g * .7, -d - .3]); L.tri3(B, w, [-a + .3, y, d], [a - .3, y, d], [0, y + g * .9, d]); L.tri3(B, w, [-a + .3, y, -d], [a - .3, y, -d], [0, y + g * .65, -d]); } if (h.form === 'loft' || h.n % 6 === 0) B.box(L.glass('#ffc878', 1.6), 0, y + g * .4, 0, 1.4, 2, 1.4); }); }

/** Everything the rest of the game knows by its place, in its old order. */
export function fixed(B) {
  const [x, z] = SQ; W.kitchen(B, K, x - 22, z - 13, 1.05, {}); W.shop(B, K, x + 21, z - 14, -1.0, {}); W.guestHouse(B, K, x + 26, z + 10, -1.75, {}); W.memorial(B, K, x - 25, z + 7, 1.9, 'light'); W.shrine(B, K, x - 12, z + 23, PI - .4, 'water', { stone: K.trim });
  B.at(-108, 0, -52, 1.35, () => { G.soupHouse(B); B.at(0, 0, 13.6, 0, () => { B.lathe(K.metal, 0, .5, 0, [[.5, 0], [1.05, .4], [1.1, .95], [1.18, 1.05], [1.18, 1.05], [1, 1], [0, .8]], 22); for (let i = 0; i < 3; i++) B.beam(K.metal, [sin(i * 2.1) * .8, 0, cos(i * 2.1) * .8], [sin(i * 2.1) * .7, .7, cos(i * 2.1) * .7], .1); W.fire(B, 0, .05, 0, .5); B.post(0, 0, 1.2, 1.5); B.spot('steam', 0, 1.6, 0, { s: .9 }); B.lamp(0, 1, 1, '#ffb868', 11, 1); }); B.spot('soup', 0, 0, 6.6, {}); B.spot('npc', 3, 0, 12, {}); });
  B.at(142, 0, -66, -2, () => { G.theatre(B); B.spot('stage', 0, 1.26, -7, {}); B.spot('npc', -2, 0, 16, {}); });
  market(B); B.at(196, 0, 62, .1, () => B.spot('harbour', 0, 0, -8, {})); W.practiceRing(B, K, 58, 4, 'water', { r: 7.4, spot: true });
}
/** Two rings of stalls under a roof of nets and lights, in the places where the traders have always stood. */
function market(B) {
  const [mx, mz] = MK, C = ['#d8483a', '#2f7f84', '#e8a83a', '#8a4f8a', '#4f8a5a']; P.plaza(B, K.pave, mx, mz, 24, .09, { hard: 1, wob: .03, seg: 44 });
  for (let i = 0; i < 14; i++) { const a = TAU * (i + .5) / 14; if ([0, 6, 13].includes(i)) continue; P.stall(B, { ...K, cloth: L.cl(C[i % 5]) }, mx + sin(a) * 18.5, mz + cos(a) * 18.5, a + PI, { w: 3.6, a: L.cl(C[i % 5]), hang: 0 }); }
  for (let i = 0; i < 6; i++) { const a = TAU * i / 6; P.stall(B, { ...K, cloth: L.cl(C[(i + 2) % 5]) }, mx + sin(a) * 7.4, mz + cos(a) * 7.4, a, { w: 3, a: L.cl(C[(i + 2) % 5]), hang: 0 }); }
  B.at(mx, 0, mz, 0, () => { B.lathe(K.beam, 0, 0, 0, [[.5, 0], [.3, .6], [.22, 10.4], [.1, 10.8]], 10); B.post(0, 0, .5, 9); for (let i = 0; i < 12; i++) { const a = TAU * i / 12, e = [sin(a) * 21.5, 5, cos(a) * 21.5]; B.tube(K.beam, [[e[0], 0, e[2]], [e[0] * 1.02, 2.8, e[2] * 1.02], e], .12, 6); B.post(e[0], e[2], .16, 4.6); string(B, [0, 10.2, 0], e, [0, 3, 2, 5, 4, 1], { gap: 2.7, every: 4, c: i, s: 1.25 }); } B.spot('market', 0, 0, 12, {}); });
}
/** Small houses along the wide bridge, shoulder to shoulder, with their backs over the water. */
export function onBridge(B) { let i = 0; for (const q of [-1, 1]) for (const z of [-6.3, 0, 6.3]) { i++; B.at(q * 5.7, .11, z, -q * PI / 2, () => { const c = ['crimson', 'teal', 'apricot', 'indigo', 'apricot', 'teal'][i - 1], k = L.skin(c, i % 2 ? 'plank' : 'scale', ['teal', 'crimson', 'slate', 'copper', 'teal', 'indigo'][i - 1], i, { plank: c, scale: c }), n = i * 3 + (i > 3 ? 1 : 0); slice(B, k, { w: 6.3, d: 5, f: 3 + i % 2, i: n, front: i > 3 ? '...' : i % 2 ? 'sd' : 'dw', back: 'water', sl: i % 3 === 1, sr: i % 3 === 0, top: ['fin', 'loft', 'fold', 'hull', 'terrace', 'fin'][i - 1], room: i < 4 ? room(['bridgeA', 'bridgeB', 'bridgeC'][i - 1], i) : false, win: { ww: .9, wh: 1.5, arch: i % 2 } }); }); } }

export function life(B, Hs = []) {
  B.at(SQ[0], 0, SQ[1], 0, () => { P.plaza(B, K.pave, 0, 0, 29, .09, { rings: 12, seg: 56, hard: 1, wob: .02 }); G.bellTree(B); });
  B.at(BAS[0] + 4, 0, BAS[1] + 44, -2.6, () => G.fishHall(B)); for (const [x, z, c, l] of MOUTH) B.at(x, 0, z, 0, () => G.mouthLight(B, c, l));
  L.BOAT.sail(B, 181, 62, .25, T.WY, 0, 1.05); L.BOAT.sail(B, 210, 70, 2.9, T.WY, 1, .9); L.BOAT.lamp(B, 2, 27.5, 1.5, T.WY, 1); U.iceBarge(B, 66, 34, 1.5); L.BOAT.barge(B, -31, 24.4, 1.5, T.WY, 1); L.BOAT.lamp(B, -61, -52, 0, T.WY, 2); L.BOAT.ferry(B, 78, 34, -1.5, T.WY, 1); L.BOAT.net(B, 206, 50, 1, T.WY, 0); L.BOAT.net(B, 106, -60, .05, T.WY, 2); L.BOAT.tub(B, -62.5, 3, 0, T.WY, 1); L.BOAT.barge(B, -66, 74, 3.2, T.WY, 0);
  U.overCanals(B, Hs); U.lock(B); U.workshop(B, -61.6, 23.6, .5); U.harbour(B); U.bridgeNests(B); U.windTower(B, 83.4, 75, .4); U.treeHouse(B, -93, -23.5, 1.2); U.stiltVillage(B, -106, 74, 1.4); trainingYard(B); firstLantern(B); work(B, Hs);
  U.outskirts(B, (x, z, r) => !Hs.some((h) => hypot(h.x - x, h.z - z) < h.w * .6 + 3 + r) && !T.ST.some(([q, w]) => T.near(q, x, z) < w / 2 + r) && !T.KEEP.some(([a, b, q]) => hypot(a - x, b - z) < q + r) && D.isFree(B, x, z, r));
}
/** Where rings are practised: planks, posts with floats, a sail for shade. */
function trainingYard(B) { E2.drillYard(B, K, -95, -4, PI, { w: 22, d: 15, floor: K.pave2, edge: K.trim, post: (B2, i, h) => { B2.cyl(K.beam, 0, 0, 0, .13, .1, h, 7); B2.at(0, h + .18, 0, 0, () => L.float(B2, .2, L.LAMPS[i % 6], { up: 0 })); }, rail: (B2, p, q, low) => { const h = low ? .8 : 1.6; B2.tube(K.rope, [[p[0], h, p[1]], [(p[0] + q[0]) / 2, h - .2, (p[1] + q[1]) / 2], [q[0], h, q[1]]], .05, 5); if (!low) B2.tube(K.rope, [[p[0], .9, p[1]], [(p[0] + q[0]) / 2, .72, (p[1] + q[1]) / 2], [q[0], .9, q[1]]], .05, 5); }, shed: (B2) => { for (const x of [-3, 3]) { B2.cyl(K.beam, x, 0, 1.2, .12, .1, 3, 7); B2.cyl(K.beam, x, 0, -1, .12, .1, 3.6, 7); } B2.surf(L.cl('#c87a64', 1.2), 8, 4, (u, v) => [lerp(-3.4, 3.4, u), 3.6 - .75 * v - .2 * sin(u * PI), lerp(-1.3, 1.6, v)], { both: true, su: 6, sv: 3 }); B2.box(K.wood, 0, .45, -.4, 5, .08, .6); for (const x of [-2.2, 0, 2.2]) B2.box(K.beam, x, 0, -.4, .12, .45, .5); for (let i = 0; i < 4; i++) W.hoop(B2, [K.gold, K.metal][i % 2], -1.8 + i * 1.2, 1.5, -.9, .34, .06, 16); } }); }
/** The secret: behind the last house of the hill, under a stair of ivy, somebody still lights the very first lantern of the town. It is small and not very good. */
function firstLantern(B) { B.at(20, 0, -208, 0, () => { const s = S('ashlar', '#a8a08a', { scale: .7 }); for (let i = 0; i < 7; i++) { const a = lerp(-1.9, 1.9, i / 6) + PI; B.at(sin(a) * 2.4, 0, cos(a) * 2.4, a, () => { B.box(s, 0, -.3, 0, 1.5, 2.3 + .5 * sin(i * 2), .5, { bev: .12 }); B.block(0, 0, 1.5, .5, 2.2); N.ivy(B, K, -.7, .7, 2.1, 1.6, 9, .2); }); } B.lathe(s, 0, 0, -.6, [[.5, 0], [.34, .3], [.3, .8], [.44, .95], [0, .97]], 10); B.post(0, -.6, .5, 1); B.at(0, 1.2, -.6, .4, () => L.pleat(B, .15, .3, '#ffca70', { up: 0 })); B.lamp(0, 1.5, 0, '#ffca70', 7, .9); for (let i = 0; i < 9; i++) B.cyl(L.pl('#f0e2c0'), sin(i * 2.3) * 1.1, .05, -.6 + cos(i * 2.3) * .9, .05, .04, .12 + .05 * (i % 3), 6); P.bench(B, K, 1.1, 1, -.6, 1.2); N.tufts(B, K.grass, 0, 0, 2.6, 24, .4); }); }
