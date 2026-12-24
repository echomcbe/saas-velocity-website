// Candlemine: the plan of the town as plain data. x east, z south, metres from the Old Lady. Streets, what has to stay free, and where nothing may grow.
import { PI, hypot, min, max, clamp } from '../kit/mesh.js';
import * as W from '../kit/village.js';

const line = (...q) => { const o = []; for (let i = 0; i + 2 < q.length; i += 2) o.push(...W.curve(q[i], q[i + 1], q[i + 2], 12).slice(i ? 1 : 0)); return o; };
/** The streets between the quarters. w width, k kind of paving, hung: how far apart the wick ropes with lamps are strung (0 none) */
export const ROADS = [
  { id: 'tallow', w: 5.2, k: 'main', hung: 13, p: line([-78, 55], [-44, 22], [-15, 7]) },
  { id: 'mine', w: 5.2, k: 'main', hung: 0, p: line([88, 21], [46, 14], [16, 4]) },
  { id: 'echo', w: 4, k: 'side', hung: 14, p: line([-12, -12], [-28, -30], [-55, -30]) },
  { id: 'wall', w: 4, k: 'side', hung: 13, p: line([13, -13], [28, -36], [56, -40]) },
  { id: 'terrace', w: 4.2, k: 'step', hung: 9, p: line([-3, -23], [-4, -38], [-12, -47]) },
  { id: 'ring', w: 4, k: 'side', hung: 12, p: line([6, 17], [10, 38], [30, 49]) },
  { id: 'dark', w: 3.6, k: 'lane', hung: 0, p: line([-9, 23], [-22, 44], [-12, 70]) },
  { id: 'sleep', w: 3, k: 'lane', hung: 8, p: line([-36, 18], [-52, 8], [-68, -12]) },
  { id: 'moth', w: 2.8, k: 'lane', hung: 0, p: line([-46, 27], [-62, 22], [-73, 31]) },
  { id: 'west', w: 3, k: 'lane', hung: 9, p: line([-40, -29], [-33, -10], [-37, 14]) },
  { id: 'south', w: 3, k: 'lane', hung: 9, p: line([-17, 49], [-20, 62], [-28, 66]) },
  { id: 'melt', w: 3.2, k: 'side', hung: 11, p: line([45, 14], [52, 30], [32, 49]) },
];
/** Distance from a point to the middle of the nearest street (and that point) */
export function nearRoad(x, z, only) {
  let d = 1e9, at = [0, 0], r = null; for (const R of ROADS) { if (only && R.id !== only) continue; for (let i = 1; i < R.p.length; i++) { const a = R.p[i - 1], b = R.p[i], vx = b[0] - a[0], vz = b[1] - a[1], t = clamp(((x - a[0]) * vx + (z - a[1]) * vz) / (vx * vx + vz * vz || 1)), q = [a[0] + vx * t, a[1] + vz * t], k = hypot(x - q[0], z - q[1]); if (k < d) { d = k; at = q; r = R; } } }
  return { d, at, road: r };
}
/** The yaw that turns a front (+z) from (x, z) to the street, or to (X, Z) */
export const face = (x, z, to) => { const q = to || nearRoad(x, z).at; return Math.atan2(q[0] - x, q[1] - z); };
/** Circles that stay free of houses and trees: secrets, things to find, people, the race, places of the story */
export const KEEP = [[-58.2, 88.7, 6], [130.8, -9, 6], [-104.6, 27.9, 6], [-56, -16, 3], [-56, -44, 3], [-35.6, 50.8, 3], [-35.6, -50.8, 3], [-33.3, 13.6, 2.5], [25.3, 62, 3], [14.9, 3.8, 4], [31.4, 7.7, 4.5], [56.7, 13.6, 4.5], [80.5, 19.1, 4.5], [0, -8, 1.5], [9, 5, 1.5], [60, -45, 15], [30, 57, 13], [-64, -30, 13], [46, 56, 10.5]];
