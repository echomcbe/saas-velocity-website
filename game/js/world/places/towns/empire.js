// Tumbledown: small bright tents and houses inside the sandstone hall of the giants. People as small as mice, in a house whose masters were kind.
import { S, W, P, K as KT, ST, CL, CRM, pl } from './empire_parts.js';
import * as G from './empire_big.js';
import * as T from './empire_site.js';
import * as L from './empire_ground.js';
import * as R from './empire_streets.js';
import * as I from './empire_life.js';
import { carved, library, K } from './empire_library.js';
export { K, carved, library };
const BIGS = [G.hand, G.throne, G.table, G.stairway, G.bath, G.door];
/** The spots others rely on: same kinds, same order, same places. Do not move them. */
function fixed(B) { for (let i = 0; i < 6; i++) { const a = -1.5 + i * .6; P.stall(B, KT, Math.sin(a) * 14, Math.cos(a) * 14, a, { a: CL[i], b: i % 2 ? CRM : CL[(i + 3) % 7] }); } B.spot('market', 0, 0, 18, {}); W.kitchen(B, KT, -24, 15, 2.1); W.shop(B, KT, 23, 15, -2.2); W.guestHouse(B, KT, -31, -9, 1.3); W.memorial(B, KT, 12, -26, -.4, 'light', { stone: ST.smooth }); W.shrine(B, KT, 28, -13, -1.2, 'light', { stone: ST.smooth }); W.practiceRing(B, KT, 62, 66, 'light', { r: 8, stone: ST.smooth });
  for (const [x, y, z, yaw] of [[-37.46, 4.85, 93.59, 1.14], [-109.08, 7.35, 15.38, .4], [-6.91, 4.85, -108.77, -1.29], [96.53, 7.35, 49.35, 2.79], [-45.54, 4.85, 28.19, 2.2], [-45.95, 4.85, -29.21, .9], [-65.79, 4.85, 37.85, 2.2], [-50.79, 7.35, 89.94, 2.6], [101.15, 4.85, 16.3, -1.7]]) B.spot('smoke', x, y, z, { yaw }); B.spot('palace', -88, .1, -62, { yaw: .5 }); B.spot('steam', 75.54, .8, -59.98, { yaw: -1, s: 1.2 }); B.spot('steam', 81.3, .8, -56.56, { yaw: -1, s: 1 }); B.spot('bath', 67.06, .3, -50.98, { yaw: -1 }); B.spot('look', -2.74, 0, 125.51, { yaw: -.35 }); B.spot('steam', 84, 1, -67, { s: .8 }); B.spot('tower', -65.53, 0, 70, { yaw: 2.3 }); }
export default { id: 'empire', seed: 81, finish: { cell: 1.6 }, farFinish: { ao: 0, cell: 8 },
  far(B) { L.floorOfHall(B); L.picture(B); L.walls(B); L.columns(B); for (const f of BIGS) f(B); R.skirting(B, 0); },
  build(B) { T.PLOTS.length = 0; fixed(B); L.floorOfHall(B); L.picture(B); L.walls(B); L.columns(B); L.fallen(B); for (const f of BIGS) f(B); for (const f of [T.square, T.dinner, T.terraces, T.camp, T.bathers, T.sewing, T.study, T.nursery, T.gatehouse, R.skirting, R.rows, R.trade, L.streets, R.lanterns, I.sleeper, I.secret, I.rug, I.lost, I.neighbours, I.games, I.green, I.closed, I.laid, I.yards, I.verge, I.high, R.climbers, R.lines]) f(B); void S; void pl; } };
