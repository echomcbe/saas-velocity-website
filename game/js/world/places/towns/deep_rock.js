// The rock she sits on, and the little bay that dug itself under her bow: stair, landing, jetty, beach, and the cave where the bottles arrive.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, atan2, noise } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import * as D from '../kit/deco_a.js';
import * as X from './deep_parts.js';
import { skin } from './deep_rooms.js';
const { K, RED, WHITE, RUST, RAIL, DECK, TEAL, BRASS, IRON, MUST, ROPE, TAR, OAK, ROCK, DROCK, SHELL, ln, ring, gl, pl, pk, cl, me } = X;
export const SEA = -13, PY = -12.05;
const PIER = pk('#a89a84'), PK = { ...K, step: PIER, wood: PIER };
const sandy = S('dirt', '#b9a988', { scale: .8 }), pebble = S('cobble', '#b8b0a4', { scale: .5 });

/** Planks between points, as wide as w, on posts that go down to the bed. */
export function boards(B, G, pts, w, y, o = {}) { for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], l = hypot(b[0] - a[0], b[1] - a[1]), yaw = atan2(b[0] - a[0], b[1] - a[1]); B.at(a[0], y, a[1], yaw, () => { const n = round(l / .34); for (let k = 0; k < n; k++) B.box(k % 7 === 3 ? DECK : PIER, .03 * sin(k * 5), -.09, (k + .5) * l / n, w * (.97 + .03 * sin(k * 3)), .09, l / n * .88, {}); for (const q of [-1, 1]) B.beam(OAK, [q * w * .4, -.22, -.1], [q * w * .4, -.22, l + .1], .18, .22); B.floor(0, l / 2, w, l + w * .3, 0); }); const m = max(1, round(l / 4)); for (let k = 0; k <= m; k++) { if (i && !k) continue; const t = k / m; for (const q of [-1, 1]) { const x = lerp(a[0], b[0], t) + cos(yaw) * q * w * .47, z = lerp(a[1], b[1], t) - sin(yaw) * q * w * .47, g = min(G(x, z), y - .5); B.cyl(OAK, x, g - .5, z, .17, .15, y - g + (o.high && k % 2 === 0 ? 1.35 : .72), 8); B.lathe(X.WEED, x, SEA - .7, z, [[.2, 0], [.21, .5], [.17, .85]], 8); if (o.high && k % 2 === 0) B.lathe(WHITE, x, y + .75, z, [[.17, 0], [.17, .12], [0, .16]], 8); } } } }
/** Steps that go on under the water, so that a swimmer can walk out. */
export const waterStair = (B, x, z, yaw, w = 1.8, y = PY) => B.at(x, y, z, yaw, () => { P.stairs(B, PK, w, 3.4, 0, -2.5); for (const q of [-1, 1]) B.tube(RAIL, [[q * w * .5, .9, -.1], [q * w * .5, .75, .9], [q * w * .5, -.9, 3.2]], .05, 6); for (const q of [-1, 1]) B.beam(OAK, [q * w * .5, -.3, -.1], [q * w * .5, .95, -.1], .11); });

export function bay(B, G) {
  // from the lawn down the cliff
  const st = (x, z, yaw, w, run, y0, y1, solid) => B.at(x, 0, z, yaw, () => { P.stairs(B, PK, w, run, y0, y1, { solid }); for (const q of [-1, 1]) { B.beam(OAK, [q * w * .5, y0 - .3, 0], [q * w * .5, y1 - .3, run], .12, .32); X.railed(B, [[q * w * .5, y0, 0], [q * w * .5, y1, run]], 'plain', { ...K, wood: WHITE }); } const m = round(run / 2.6); for (let i = 1; i <= m; i++) { const t = (i - .3) / m; for (const q of [-1, 1]) { const gx = x + cos(yaw) * q * w * .45 + sin(yaw) * run * t, gz = z - sin(yaw) * q * w * .45 + cos(yaw) * run * t; B.beam(OAK, [q * w * .45, min(G(gx, gz), lerp(y0, y1, t)) - .6, run * t], [q * w * .45, lerp(y0, y1, t) - .3, run * t], .22); } } });
  B.at(-16, 0, -44.6, 0, () => { B.box(PIER, 0, -.12, 0, 3, .2, 2.4, { bev: .03 }); B.floor(0, 0, 3, 2.4, .08); for (const q of [-1, 1]) X.railed(B, [[q * 1.45, .08, 1.1], [q * 1.45, .08, -1.1]], 'plain', { ...K, wood: WHITE }); X.railed(B, [[-1.45, .08, -1.15], [-.95, .08, -1.15]], 'plain', { ...K, wood: WHITE }); X.railed(B, [[.95, .08, -1.15], [1.45, .08, -1.15]], 'plain', { ...K, wood: WHITE }); for (const q of [-1, 1]) B.beam(OAK, [q * 1.2, -3, -1.1], [q * 1.2, 0, -1.1], .22); });
  st(-16, -45.75, PI, 1.8, 8.8, .06, -6.2);
  B.at(-16.6, -6.2, -56, 0, () => { B.box(PIER, 0, -.16, 0, 3.4, .16, 3.1, { bev: .03 }); B.floor(0, 0, 3.4, 3.1, 0); X.railed(B, [[1.65, 0, 1.4], [1.65, 0, -1.5], [-1.65, 0, -1.5], [-1.65, 0, -.95]], 'plain', { ...K, wood: WHITE }); X.railed(B, [[-1.65, 0, .95], [-1.65, 0, 1.5], [-.4, 0, 1.5]], 'plain', { ...K, wood: WHITE }); for (const [x, z] of [[1.5, -1.4], [-1.5, -1.4], [-1.5, 1.4], [1.5, 1.4]]) B.beam(OAK, [x, G(x - 16.6, z - 56) + 6.2 - .7, z], [x, -.1, z], .24); P.bench(B, { ...K, stone: OAK, trim: PIER }, .9, -.95, 0, 1.3); });
  st(-18.25, -56, -PI / 2, 1.8, 8.4, -6.2, PY);
  // landing and jetty
  boards(B, G, [[-26.5, -56.5], [-32.6, -56.5]], 6.4, PY); boards(B, G, [[-30.8, -59.4], [-33.4, -71], [-34.6, -80]], 2.8, PY, { high: 1 }); boards(B, G, [[-34.6, -80.6], [-34.8, -84.4]], 5.6, PY, { high: 1 });
  boards(B, G, [[-30.2, -53.5], [-33.8, -51.4], [-40.2, -49.9], [-47.5, -46.8], [-55, -43.6], [-61.5, -41.2]], 2.6, PY);
  waterStair(B, -32.7, -54.6, -PI / 2, 2); waterStair(B, -37.4, -82.4, -PI / 2, 1.6); waterStair(B, -50.5, -46.6, PI + .3, 2.2); waterStair(B, -30.7, -66, PI / 2 - .2, 1.5);
  // up from the beach
  { const a = [-62.6, -39.6], b = [-50, -29.6], l = hypot(b[0] - a[0], b[1] - a[1]), yaw = atan2(b[0] - a[0], b[1] - a[1]); B.at(a[0], 0, a[1], yaw, () => { const y1 = G(...b) + .05; const SK = { ...K, step: S('rock', '#a8a49c', { scale: .7 }) }; P.stairs(B, SK, 2.1, l * .8, PY, -2.3, { solid: 1, deep: 1.6 }); B.at(0, 0, l * .8, 0, () => P.stairs(B, SK, 2.1, l * .2, -2.3, y1, { solid: 1, deep: 1.6 })); for (const q of [-1, 1]) for (let i = 0; i < 9; i++) { const t = (i + .3) / 8.6, y = lerp(PY, y1, t); P.boulder(B, i % 2 ? ROCK : DROCK, q * (1.55 + .3 * sin(i * 3)), y - .5, t * l, .7 + .25 * sin(i * 2.3), { n: 9, m: 6 }); } B.tube(ROPE, ln(18, (t) => [-1.2, lerp(PY, y1, t) + .95 - .12 * abs(sin(t * 18)), t * l]), .035, 5); for (let i = 0; i < 7; i++) { const t = i / 6; B.beam(OAK, [-1.2, lerp(PY, y1, t) - .6, t * l], [-1.2, lerp(PY, y1, t) + 1, t * l], .12); } }); }
  cave(B, G);
}
/** Under the keel: a cave with water light, where the current brings every bottle anybody ever threw. */
function cave(B, G) { void G; B.at(-39.2, PY, -47.5, PI + .32, () => {
  const A = (t) => [cos(PI * t) * 3.1, sin(PI * t) ** .8 * 4.4];
  B.surf(DROCK, 26, 9, (u, v) => { const [x, y] = A(u), k = 1 + v * (1.15 + .3 * noise(u * 6, v * 3)), n = .7 * noise(u * 9 + 3, v * 5); return [x * k + n * .5, y * (1 + v * .55) - (v > .1 ? .6 * v : 0) + n * .4 - (u < .05 || u > .95 ? 1.8 : 0), .8 - v * v * 8.6 + n + .5 * sin(v * PI)]; }, { both: true, su: 14, sv: 6 }); B.surf(DROCK, 26, 4, (u, v) => { const [x, y] = A(u); return [x * lerp(1, .96, v), y - (u < .05 || u > .95 ? 1.8 : 0), .8 - v * 2.6]; }, { both: true, su: 12, sv: 2.6 });
  B.surf(PIER, 4, 2, (u, v) => [lerp(-3, 3, u), .015, lerp(1.4, -1.8, v)], { flip: true, su: 6, sv: 3 }); B.floor(0, -.2, 6, 3.2, .015); for (const q of [-1, 1]) B.block(q * 3.7, -.4, 1.6, 2.6, 4, -1);
  B.at(0, .02, -1.55, 0, () => { const wl = pk('#4f6f78'), K1 = { ...K, wall: wl, trim: SHELL, glass: K.glass }; X.berth(B, K1, () => P.doorBay(B, K1, 2.4, 4.2, { dw: 1.5, dh: 1.9, arch: 1, rise: .75, leaf: X.leaf(pk('#7fb0a8'), 0), lamp: false }), { poly: [[3.4, 0], [4, -2], [2.9, -4], [-2.9, -4], [-4, -2], [-3.4, 0]], wins: [0, 1, 0, 1, 0, 0], round: 1, room: { ...skin('bottles'), owner: 'Jory Vantongeren, who answers bottles', trade: 'letters' } }); for (const q of [-1, 1]) { B.panel(wl, q > 0 ? 1.2 : -3.1, 0, q > 0 ? 3.1 : -1.2, 4.2); B.at(q * 2.05, 1.7, .02, 0, () => X.port(B, .42)); } }); D.home(B, 0, .02, -1.4, 0, { owner: 'Jory Vantongeren', trade: 'letters' });
  B.block(0, -1.8, 6, .3, 4.4); X.bottles(B, [-2.8, 3.1, .9], [2.8, 3.2, .9], 9, { sag: .06 }); X.storm(B, 0, 4, -.2, '#8fe8d8', 1.1, 10);
  for (const [x, w, p] of [[-1.7, 2, .3], [1.5, 2.6, .35], [.1, 1.4, .25]]) B.surf(W.FX(3, '#8fe8dc', p), 5, 6, (u, v) => [x + (u - .5) * w, .2 + v * 3.4, -1.2 + .4 * v], { both: true, fade: (u, v) => sin(u * PI) * sin(v * PI) });
  B.lamp(0, 1, 2.6, '#6fd8d0', 10, .7);
}); }
/** The chain that has held for a hundred years: from the hawse of the ship down into the bay, links as big as people. */
export function moorings(B, G, sw) { for (const q of [-1, 1]) { const a = sw(q * 4.1, 8, -41.2), b = q < 0 ? [-52, -17.5, -58] : [-12, -15, -72], m = V.mix(a, b, .5); m[1] -= 5.4; const f = (t) => V.mix(V.mix(a, m, t), V.mix(m, b, t), t); X.chain(B, ln(10, f), RUST, 1.9, .2); if (q > 0) for (const t of [.3, .55]) { const p = f(t); X.gull(B, p[0], p[1] + .3, p[2], t * 9, 1.4, 'sit'); } } }
void RED; void MUST; void TAR; void BRASS; void IRON; void ring; void gl; void cl; void me; void pl;
