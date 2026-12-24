// The stair above Starisle: how far a place lies above the world. The only truth about it: the black sky (sky.js) and the thin air (player) both read it here.
/** Middle of the stair, metres. Full strength within `full`, nothing beyond `gone`; it begins at height `from` and is complete at `to`. Starisle itself (402 m) lies below. */
export const STAIR = { x: 3730, z: -3160, full: 160, gone: 320, from: 410, to: 640 };
const ease = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
/** 0 = the normal world .. 1 = black at noon. p = {x, y, z} */
export const deepAt = (p) => ease(STAIR.from, STAIR.to, p.y) * (1 - ease(STAIR.full, STAIR.gone, Math.hypot(p.x - STAIR.x, p.z - STAIR.z)));
