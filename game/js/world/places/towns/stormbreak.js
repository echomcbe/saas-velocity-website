// Hangnest, village of the sky class on the Stormbreak Cliffs. The wind took the first village. The second one was built to go with it:
// woven straw, white felt, roofs of feathers from blue to white, and red ribbons that tell everybody what the weather is about to do.
//
// EDGE turns the whole cliff quarter (great needle, nests, bridges, nets, pier) round the middle of the village.
//   0 = the drop lies north (-z), PI / 2 = west (-x), -PI / 2 = east (+x), PI = south (+z). The core with its fixed spots never turns.
// RIM is how far from the middle the land breaks off. Everything beyond it reads the ground and reaches down as far as it has to.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import * as D from '../kit/deco_a.js';
import * as Q from './stormbreak_parts.js';
import * as X from './stormbreak_scenes.js';
import { K, plume, harp, kite, CC, RED, WHITE, BLUE, SKYB, PALE, T } from './stormbreak_parts.js';
export { K, plume, harp, kite };

const EDGE = 0, RIM = 84;
const outward = [-sin(EDGE), -cos(EDGE)], away = (x, z) => x * outward[0] + z * outward[1], across = (x, z) => abs(x * outward[1] - z * outward[0]);
/** Does this point belong to the cliff quarter? Then the countryside stays out of it. */
const inQuarter = (x, z, m = 0) => { const a = away(x, z), c = across(x, z); return (a > 50 - m && c < 34 + m) || (a > 70 - m && c < 54 + m); };
const turf = S('moss', '#8f9c70', { scale: .8 }), gravel = S('dirt', '#a5a399', { scale: .6 }), earth = S('dirt', '#96886f'), mat = S('thatch', '#cdb27e', { scale: .8 });

// ---- the cliff quarter, in a frame of its own: -z looks out over the drop --------------------------------
function cliff(B) {
  const R = -RIM, g = (x, z) => Q.land(B, x, z), low = (x, z, r) => min(g(x, z), g(x + r, z), g(x - r, z), g(x, z + r), g(x, z - r)), G = [0, -66];
  const nd = (x, z, r, h, o = {}) => { Q.needle(B, x, z, r, h, { y0: low(x, z, r), ...o }); return { x, z, r, h }; };
  const rimPt = (n, x, z, k = .92) => { const a = Math.atan2(x - n.x, z - n.z); return [n.x + sin(a) * n.r * k, n.h, n.z + cos(a) * n.r * k]; }, post = (b, x, y, z) => { b.ball(K.gold, x, y - .02, z, .1, 6); };
  const span = (a, b, w = 1.7, o = {}) => { D.ropeBridge(B, K, a, b, w, { sag: o.sag ?? .7, top: post }); const l = hypot(b[0] - a[0], b[2] - a[2]), n = round(l / 2.6); for (let i = 1; i < n; i++) { const t = i / n, y = lerp(a[1], b[1], t) - (o.sag ?? .7) * 4 * t * (1 - t), nx = (b[2] - a[2]) / l * w / 2, nz = -(b[0] - a[0]) / l * w / 2, q = i % 2 ? 1 : -1; if (i % 3 !== 1) B.surf(i % 2 ? RED : WHITE, 1, 4, (u, v) => [lerp(a[0], b[0], t) + nx * q + (u - .5) * .3 + v * .5, y + 1 - v * 1.1, lerp(a[2], b[2], t) + nz * q], { both: true, swayf: (u, v) => v * .6 }); } };
  // the great needle with its stair in three flights and two platforms
  const g0 = g(...G), GN = nd(...G, 7, 22 + g0, { taper: .16, keep: [[-8, -61, 3], [9, -58, 3]] }), top = 22.15 + g0, d2 = PI / 180, at = (deg, r) => [G[0] + sin(deg * d2) * r, G[1] + cos(deg * d2) * r];
  Q.winding(B, ...G, 8.6, 10.7, -60 * d2, -205 * d2, g0, 7.5 + g0); Q.winding(B, ...G, 8.6, 10.7, -225 * d2, -400 * d2, 7.5 + g0, 15 + g0); Q.winding(B, ...G, 8.6, 10.7, -420 * d2, -585 * d2, 15 + g0, top);
  const P1 = at(-215, 12.2), P2 = at(-410, 12.2), y1 = 7.5 + g0, y2 = 15 + g0, dir = (a, b) => Math.atan2(b[0] - a[0], b[1] - a[1]);
  const E1 = nd(19, R - 13, 6.3, 9), E2 = nd(43, R - 6, 7, 12), E3 = nd(-20, R - 14, 6.6, 8.5), E4 = nd(-43, R - 4, 7.6, 9.4), W1 = nd(-28, -70, 8, 5.6 + g(-28, -70), { taper: .1, keep: [[-25.6, -59, 3], [-18, -65, 3], [-19, -76, 3]] });
  const T1 = [P1[0] + 7.1, P1[1] + 1.2], T2 = [P2[0] - 5.6, P2[1] + 4.4];
  Q.deck(B, P1[0], y1, P1[1], 3.2, { gaps: [[dir(P1, G), .85], [dir(P1, [E1.x, E1.z]), .34], [dir(P1, [E3.x, E3.z]), .34], [dir(P1, T1), .5]], to: [(G[0] - P1[0]) * .5, -3.2, (G[1] - P1[1]) * .5] });
  Q.deck(B, P2[0], y2, P2[1], 3.2, { flag: 1, gaps: [[dir(P2, G), .85], [dir(P2, T2), .5]], to: [(G[0] - P2[0]) * .5, -3.2, (G[1] - P2[1]) * .5] });
  // two nests hang from arms that grow out of the rock
  for (const [t, p, y, o] of [[T1, P1, y1, { owner: 'twins', i: 0, tail: 4 }], [T2, P2, y2, { owner: 'seamstress', i: 1, tail: 5, wall: Q.straw2, under: WHITE, cols: ['#d6302a', '#f7f4ec', '#d3e6f1', '#8fbfe2', '#4c8ac6', '#2a62a6'], tip: '#f7f4ec' }]]) { const u = 8.4, yaw = dir(t, p); B.at(t[0], y, t[1], yaw, () => Q.tear(B, { up: u, ...o })); const a = dir(G, t); Q.arm(B, [G[0] + sin(a) * 6.2, y + 5.6, G[1] + cos(a) * 6.2], [t[0], y + u, t[1]]); }
  // the top: mast, wheel, long pennants
  Q.deck(B, G[0], top, G[1], 8.55, { flag: 1, gaps: [[-585 * d2 + TAU * 2, .2]] }); X.mast(B, G[0], top, G[1]); for (const [x, z] of [[-4, 3.4], [4.4, 2.6], [0, -5.6]]) Q.wallNet(B, G[0] + x, top + 2, G[1] + z, 2);
  for (const [a, y, r, l, k] of [[40, 19, 3.4, 5.5, 0], [75, 13, 3, 3.6, 1], [100, 20, 3.6, 7, 2], [-20, 20.5, 3.8, 8.5, 1], [-95, 20, 3.2, 4.6, 0], [15, 11.5, 2.8, 2.6, 2], [-130, 13, 3.6, 4, 1]]) { const p = at(a, 7), q = at(a, 7 + r + 4.4); Q.arm(B, [p[0], y + g0 - 1, p[1]], [q[0], y + g0, q[1]], .17); X.pod(B, q[0], y + g0, q[1], l * .5, 1 + (k % 3) * .18, k); }
  // needles out over the drop, bridges, nets
  span([P1[0] + sin(dir(P1, [E1.x, E1.z])) * 3, y1, P1[1] + cos(dir(P1, [E1.x, E1.z])) * 3], rimPt(E1, ...P1)); span([P1[0] + sin(dir(P1, [E3.x, E3.z])) * 3, y1, P1[1] + cos(dir(P1, [E3.x, E3.z])) * 3], rimPt(E3, ...P1), 1.7, { sag: 1.2 }); span(rimPt(E1, E2.x, E2.z), rimPt(E2, E1.x, E1.z)); span(rimPt(E3, E4.x, E4.z), rimPt(E4, E3.x, E3.z)); span(rimPt(W1, E4.x, E4.z), rimPt(E4, W1.x, W1.z));
  const net = (x, z, r) => { const G1 = g(x, z), y = G1 < -7 ? -4.5 : 3.1, zz = z + r + .2, run = max(4.4, abs(g(x, zz + 5) - y) * 1.45); Q.safetyNet(B, x, z, r, y, { posts: G1 < -7 ? 0 : 5, a: .63 }); Q.flight(B, [x, g(x, zz + run), zz + run], [x, y, zz - .3], 1.5); }; net(31.5, R - 11, 4.8); net(-31.5, R - 10, 4.6);
  // houses on the needles and in the rock
  const face = (n, tx, tz, fn, dx = 0, dz = 0) => { const a = Math.atan2(tx - n.x, tz - n.z); B.at(n.x + dx, n.h + .02, n.z + dz, a, fn); };
  face(E1, P1[0], P1[1], () => Q.loft(B, { y: 1, owner: 'stargazer', w: 4.8, cols: [RED, WHITE, BLUE, WHITE] })); face(E2, E1.x, E1.z, () => { Q.baskets(B, { owner: 'hens', levels: [[2.9, 2.7, Q.straw2], [2.5, 2.4, Q.straw]], cols: ['#2a62a6', '#4c8ac6', '#8fbfe2', '#d3e6f1', '#f7f4ec'], handle: 2.8 }); X.perches(B, -4.6, -1.5); }); face(E3, P1[0], P1[1], () => { B.at(0, 1.5, -.7, 0, () => Q.egg(B, { owner: 'eggwarden', h: 1.5 })); Q.flight(B, [0, 0, 5.4], [0, 1.5, 3.9 - .7], 1.6); }); B.at(E4.x - .6, E4.h + .02, E4.z - .6, .9, () => Q.glider(B, { owner: 'gambler', L: 8.8, d: 4.6, wl: 6, bays: 'd.w.w.w.w.' }));
  for (const [a, o] of [[14, { owner: 'bells', i: 0 }], [80, { owner: 'skyfear', i: 2, k: 2, front: ['wd.', '...'], door: S('plank', '#2f6cb0'), wall: S('cobble', '#aab0b4') }]]) { const q = a * d2; B.at(W1.x + sin(q) * 10.2, g(W1.x + sin(q) * 11, W1.z + cos(q) * 11), W1.z + cos(q) * 10.2, q, () => Q.cliffHouse(B, { w: 4.9, ...o })); }
  Q.winding(B, W1.x, W1.z, 7.9, 9.9, 122 * d2, 198 * d2, g(W1.x + 8, W1.z - 5), W1.h); B.at(W1.x - 1, W1.h + .02, W1.z + 1.6, 2.6, () => Q.tent(B, { owner: 'musician', r: 3.1, rays: 7, c: SKYB, H: 2.1 })); harp(B, W1.x + 5, W1.z + 5, .6, 7);
  // the pier: red rings for those who come from above
  const pz = R + 1, py = max(g(0, pz), g(0, R - 4)) + 1.1; X.pier(B, 0, pz, py, 9.5, 4); Q.deck(B, 0, py, pz - 14.6, 6.2, { flag: 1, gaps: [[0, .36]], legs: min(8, py - g(0, pz - 14)), nl: 7, spread: 1.02 }); X.landing(B, 0, py + .02, pz - 14.6, 5.4);
  // work on the near side: loads that ride a rising wind; washed clouds
  Q.on(B, 27, -69, -.5, () => X.lift(B)); D.track(B, gravel, D.smooth([[9, -56], [18, -62], [24, -65]]), 1.8); D.track(B, gravel, D.smooth([[-8, -56], [-16, -60], [-22, -58.6], [-27, -58]]), 1.9); D.track(B, gravel, D.smooth([[-12, -59], [-16, -66], [-16.5, -77], [-20, -78]]), 1.7); D.track(B, gravel, D.smooth([[9, -56], [13.5, -64], [13, -74], [6, -80], [0, R + 3]]), 2);
  for (const [x, z, h] of [[17, -80, 7.5], [-10, -80, 5], [36, -76, 6], [-40, -62, 6.6], [38, -62, 4.6]]) Q.windPine(B, x, g(x, z), z, h); for (const [n, k] of [[E1, 6], [E2, 9], [E3, 8], [E4, 9], [W1, 9]]) Q.meadow(B, n.x, n.z, n.r, n.h, k, [[n.x, n.z, n.r * .62]]); for (const n of [E1, E2, E3, E4]) { const a = n.x * .7; Q.sockLamp(B, n.x + sin(a) * n.r * .84, n.z + cos(a) * n.r * .84, { y: n.h, h: 3.2 }); }
  for (const [n, a, L, c] of [[E2, 2.2, 8, RED], [E4, 3.6, 7, BLUE], [E1, 2.6, 6, WHITE]]) { const x = n.x + sin(a) * n.r * .8, z = n.z + cos(a) * n.r * .8; B.lathe(K.beam, x, n.h - .3, z, [[.17, 0], [.09, 7.6]], 7); Q.pennant(B, x, n.h + 7.2, z, L, 1, c, WHITE); }
}

export default { id: 'stormbreak', seed: 83, finish: { cell: .9 }, build(B, env) {
  const on = (x, z, yaw, fn) => Q.on(B, x, z, yaw, fn), C = W.curve;
  const R1 = C([-12, 16], [-40, 40], [-70, 81]), R2 = C([13, -4], [40, -36], [87, -83]), R3 = C([-16, 8], [-46, 20], [-84, 68]), E = C([16, 9], [40, 13], [60, 6]), So = C([8, 21], [14, 40], [31, 58]), Ha = C([1, -10], [1, -16], [1, -27], 6), Nw = C([-7, -10], [-13, -32], [-38, -37]), Mp = C([4, -19], [14, -26], [22, -33], 8), Bk = C([-26, 30], [-10, 42], [13, 42]);
  // way from the square to the gate of the cliff quarter: straight, or round the hall when the hall stands in it
  const gate = [outward[0] * 55, outward[1] * 55], Wy = outward[1] < -.8 ? C([10, -24], [13, -46], [6, -56], 10) : C([outward[0] * 18, 6 + outward[1] * 18], [outward[0] * 38, outward[1] * 38], gate, 10), RD = [R1, R3, R2], ST = [R1, R2, R3, E, So, Ha, Nw, Mp, Bk, Wy];
  // --- ground: turf, gravel, trodden earth, slabs, straw mats
  for (const [x, z, a, b] of [[0, 2, 46, 44], [-34, -30, 26, 24], [36, -26, 26, 22], [28, 40, 26, 26], [-26, 40, 26, 22]]) D.patch(B, turf, x, z, a, b, { y: .03, soft: 1.6, seg: 40, rings: 8 }); for (const [x, z, a, b] of [[-19, -9, 9, 10], [22, 2, 10, 9], [2, 27, 13, 9], [24, 40, 9, 12], [-20, 20, 8, 7], [4, -24, 9, 6]]) D.patch(B, gravel, x, z, a, b, { y: .038 });
  P.plaza(B, K.pave, 0, 6, 17.5, .06, { rings: 10, seg: 44 }); const edge = { kerb: K.foot, grass: S('tuft', '#b9c6a4', { kind: 'leaf' }), flower: [S('blossom', '#f3a6c0', { kind: 'leaf' }), S('blossom', '#ffffff', { kind: 'leaf' })], fl: .22, clear: (x, z) => hypot(x, z - 6) < 17 }; for (const [r, w] of [[R1, 4.6], [R2, 4.6], [R3, 4.4], [E, 3.8], [So, 4]]) D.lane(B, K, K.pave2, r, w, edge); D.lane(B, K, K.pave2, Ha, 5, { ...edge, flower: 0 }); for (const r of [Nw, Mp, Bk]) D.track(B, gravel, r, 2.6, { y: .05 }); D.lane(B, K, K.pave2, Wy, 3.4, edge);
  X.square(B);
  // --- the core: nothing here may turn
  Q.hall && on(0, -36.6, 0, () => Q.hall(B, { owner: 'keeper' })); B.spot('keeper', 4, .6, -27.5, {}); X.keeperStep(B);
  on(31, 0, 0, () => Q.mill(B, { owner: 'smith', sails: -PI / 2 })); W.smith(B, K, 20, -3, -1.15, 'sky', { glow: '#bfe0ff' });
  on(-24.5, -1, 1.25, () => Q.baskets(B, { owner: 'shop' })); W.shop(B, K, -15.5, 0, 1.2, { a: BLUE });
  on(-24, -20, .8, () => X.post(B)); W.memorial(B, K, -15, -6, .94, 'sky', { stone: K.trim });
  W.kitchen(B, { ...K, wall: K.wood }, 17.5, 20.5, -2.3, { roofFn: X.wingRoof }); W.guestHouse(B, { ...K, wall: K.wall2 }, -5, 27, 2.9, { c1: BLUE, c2: RED, roofFn: X.wingRoof });
  on(-18.5, 35, -2.03, () => Q.glider(B, { owner: 'inn', L: 10.4, d: 5.2, wall: S('plank', '#dfe6e8') }));
  on(-19, 52, 2.75, () => Q.turf(B, { owner: 'quiet', w: 10.5, d: 5.6, bays: 'd..w..........w..w' })); on(-45, -15, 1.1, () => Q.turf(B, { owner: 'healer', w: 7.4 }));
  on(27, 32, -1.35, () => Q.tent(B, { owner: 'weaver', r: 4.2 })); on(35, 47, -1.6, () => Q.tent(B, { owner: 'washer', r: 3.7, c: RED, wall: Q.feltB, rays: 8 })); on(-22, -47, .35, () => Q.tent(B, { owner: 'clouds', r: 3.9, c: SKYB }));
  on(7, 35.5, 1.45, () => Q.boxes(B, { owner: 'bigfamily' })); on(12, 53, 1.35, () => Q.baskets(B, { owner: 'hatter', levels: [[2.9, 2.7, Q.straw2], [2.6, 2.5, Q.straw], [2.3, 2.3, Q.greyWeave]], off: [0, -.4, .2], tw: [0, -.6, .5], cols: ['#d6302a', '#f7f4ec', '#d3e6f1', '#79b2de', '#2f6cb0'], tip: '#f7f4ec' }));
  on(48, 23, PI, () => Q.balloon(B, { owner: 'traveller' })); on(47, -17, -1.1, () => Q.loft(B, { owner: 'carter', w: 5.4, wall: S('plank', '#b9c6cf'), cols: [WHITE, BLUE, WHITE, SKYB] })); on(24, -41, -.2, () => Q.wings(B, { owner: 'mapmaker' }));
  // --- fixed places further out
  W.practiceRing(B, K, 40, 62, 'sky', { yaw: -2.4, floor: S('paving', '#c3c9cc', { scale: .6 }), rim: K.trim, post: (b, i) => { b.cyl(K.beam, 0, -.3, 0, .15, .11, 1.9, 7); b.at(0, 1.6, 0, PI / 2 + i, () => plume(b, 1.1, .26, CC[i % 5], CC[(i + 1) % 5])); b.post(0, 0, .2, 1.4); } }); W.shrine(B, K, -38, 32, 2.2, 'sky', { stone: K.step, glow: '#bfe0ff' });
  W.offering(B, K, 52, -40, -.8, 'sky', { stone: K.step, things: () => { for (let i = 0; i < 3; i++) W.feather(B, -.9 + i * .7, 1.2, .1, i * 1.1, .4, 1.3, .2, '#fdf8ee', '#3f86d0'); } });
  const YD = [-52, -47, -2.3]; D.yard(B, K, ...YD, { floor: S('dirt', '#a8a294'), rail: K.rope, line: K.cloth2, post: (b, i, h) => { b.box(K.beam, 0, -.2, 0, .16, h + .3, .16, { bev: .02 }); if (i % 2) b.surf(i % 4 === 1 ? RED : BLUE, 2, 1, (u, v) => [u * .8, h + .1 - v * .4 * (1 - u * .8), 0], { both: true, swayf: (u) => u * .6 }); }, arch: X.yardArch, shed: X.drill });
  // --- the cliff quarter
  B.at(0, 0, 0, EDGE, () => cliff(B));
  X.life(B, { on, ST, K });
  // --- lamps along the ways, trodden paths, countryside
  let n = 0; const keep = [[0, 6, 17], [4, -27, 3], [-14, -10, 3], [10, -14, 3], [40, 62, 10], [52, -40, 5], [-38, 32, 5], [YD[0], YD[1], 17]]; for (const [r, w, st, t0] of [[R1, 4.6, 13, 6], [R2, 4.6, 13, 7], [R3, 4.4, 13, 9], [E, 3.8, 12, 8], [So, 4, 11, 5], [Wy, 3.4, 11, 4], [Nw, 2.6, 14, 10], [Bk, 2.6, 13, 8]]) { const p = D.walk(r, 1); for (let i = t0; i < p.length; i += st) { const a = p[max(0, i - 1)], b = p[min(p.length - 1, i + 1)], l = hypot(b[0] - a[0], b[1] - a[1]) || 1, q = n++ % 2 ? 1 : -1, x = p[i][0] - (b[1] - a[1]) / l * q * (w / 2 + .7), z = p[i][1] + (b[0] - a[0]) / l * q * (w / 2 + .7); if (!D.isFree(B, x, z, .6) || hypot(x, z) > 96) continue; const y = Q.land(B, x, z); n % 3 ? Q.kiteLamp(B, x, z, { y, k: n % 6 === 1 ? 2 : n % 2 }) : Q.sockLamp(B, x, z, { y }); } }
  D.doorPaths(B, gravel, ST, { w: 1.6, max: 22, y: .042 });
  const S2 = ST.map((r) => [r, 3]), wild = [[1.6, (b, x, z) => Q.windPine(b, x, Q.land(b, x, z), z, b.rr(5, 9)), 2.2], [1, (b, x, z) => Q.windPine(b, x, Q.land(b, x, z), z, b.rr(1.8, 3.4), { n: 4 }), 2], [1, (b, x, z) => Q.seedClock(b, x, Q.land(b, x, z), z, b.rr(2, 4.4), b.rr(.6, 1)), 2], [1.4, (b, x, z) => { const y = Q.land(b, x, z); P.boulder(b, T.rock, x, y, z, b.rr(.6, 1.5)); Q.creeper(b, x + .9, y, z, 1); }, 2.2], [1.2, (b, x, z) => { const y = Q.land(b, x, z); for (let i = 0; i < 4; i++) Q.cushion(b, x + sin(i * 2.4) * .5 * i, y, z + cos(i * 2.4) * .5 * i, .5 - i * .06, i + round(x)); Q.stars(b, x, y, z + .9, .7, 7); }, 2.4], [1, (b, x, z) => { const y = Q.land(b, x, z); Q.silver(b, x, y, z, 1.1, 9, 1.4); Q.stars(b, x + .6, y, z, .6, 4); }, 3]];
  const near = { streets: S2, keep }; D.scatter(B, 60, 0, 4, 19, 52, wild, near); const K2 = [...keep]; D.scatter(B, 95, 0, 0, 50, 112, wild.map(([r, f, w]) => [r, (b, x, z, a) => { if (!inQuarter(x, z, 3)) f(b, x, z, a); }, w]), { streets: S2, keep: K2 });
  // the ring posts of the class stand round everything except where the land ends
  const c0 = B.colliders.length; for (const r of [60, 80, 95, 110]) B.colliders.push([outward[0] * r, outward[1] * r, 46, 0, 0, -50, -49]); const fake = B.colliders.slice(c0); W.border(B, K, 'sky', RD, { x: 0, z: 6, r: 90, n: 22, stone: K.trim }); B.colliders = B.colliders.filter((c) => !fake.includes(c));
} };
