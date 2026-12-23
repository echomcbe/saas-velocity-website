// The small dust of one footstep: low, short, in the colour of the ground, only where and when a foot comes down. For your own worn body and for giants close to the camera; far giants raise the big cloud (fx.stamp).
//   stepDust(game, at, size in metres, how hard 0..1.3)
import { T } from '../combat/fx/atlas.js';
/** colours in the shade and in the light, how much of it flies up */
const SOIL = {
  grass: [[0.30, 0.29, 0.15], [0.66, 0.62, 0.38], 0.4], sand: [[0.60, 0.47, 0.29], [1.00, 0.86, 0.62], 1], snow: [[0.66, 0.74, 0.86], [1.05, 1.10, 1.18], 0.95], ash: [[0.20, 0.19, 0.20], [0.52, 0.49, 0.48], 1], ice: [[0.60, 0.72, 0.86], [1.00, 1.08, 1.16], 0.35],
  stone: [[0.38, 0.37, 0.36], [0.80, 0.78, 0.74], 0.45], rock: [[0.32, 0.29, 0.26], [0.72, 0.66, 0.59], 0.6], mud: [[0.20, 0.15, 0.10], [0.42, 0.34, 0.24], 0.25], wood: [[0.45, 0.38, 0.28], [0.80, 0.70, 0.55], 0.2],
}, PUFF = { tile: [T.dust, T.puff, 5], shape: 'ring', life: [0.35, 0.65], size: [0.32, 0.5], grow: [1.4, 1.9], speed: [0.7, 1.3], up: [0.04, 0.16], drag: 3.2, erode: 0.6, soft: true, alpha: 0.6, spin: [0.1, 0.4], fade: 0.1 }, made = {};
export function stepDust(g, at, size, hard = 1) {
  const f = g.fx, w = g.world; if (!f?.sprites?.spray) return; const wet = (w?.waterAt?.(at.x, at.z) ?? -1e9) >= at.y - 0.03, kind = wet ? 'wet' : w?.floorKind?.(at.x, at.z, at.y) || 'grass';
  if (wet || kind === 'shallow') { const k = f.kits?.water; if (k?.sparkUp) f.sprites.spray(k.sparkUp, at.x, at.y + 0.1, at.z, 4, 0.5 + Math.min(0.7, size * 0.04), null, size * 0.05); return; }
  const s = SOIL[kind] || SOIL.grass, P = (made[kind] ||= { ...PUFF, a: s[0], b: s[1], alpha: PUFF.alpha * (0.55 + 0.45 * s[2]) }); f.sprites.spray(P, at.x, at.y + 0.08, at.z, 2 + 4 * s[2] * Math.min(1, hard), 0.45 + Math.min(0.75, size * 0.045), null, Math.min(0.9, size * 0.05));
}
