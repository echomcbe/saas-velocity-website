// Outlines shared by the map baker and the game.
import { noise } from '../util.js';
/** 1 on the shore of a lake, smaller inside. */
export const lakeR = (l, x, z) => { const dx = (x - l.x) / l.rx, dz = (z - l.z) / l.rz, d = Math.hypot(dx, dz); return d < 1e-4 ? 0 : d * lakeEdge(l, dx / d, dz / d); };
/** How much the shore is pushed in (above 1) or out in this direction. */
export const lakeEdge = (l, c, s) => (l.kind === 'cloud' ? 1 : 1 + (l.kind === 'lava' ? 0.02 : 0.13) * noise(c * 1.3 + l.x, s * 1.3 + l.z) + (l.kind === 'lava' ? 0 : 0.05) * noise(c * 4 + l.x, s * 4));
