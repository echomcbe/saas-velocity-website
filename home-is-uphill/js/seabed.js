// The bottom of the bay: a flat place on the edge of the deep where Dad's boat lies.
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, hyp = Math.hypot;
export const WRECK = { x: -517, z: 798, y: -6.6, yaw: .72 };
// A flat place on the edge of the deep for the boat to lie on.
export function lay(L) { const n = L.n, c = L.cell, S = WRECK; for (let j = Math.floor((S.z - 20) / c + n / 2); j <= (S.z + 20) / c + n / 2; j++) for (let i = Math.floor((S.x - 20) / c + n / 2); i <= (S.x + 20) / c + n / 2; i++) { const x = (i - n / 2) * c, z = (j - n / 2) * c, d = hyp(x - S.x, z - S.z), k = j * n + i; L.h[k] = lerp(S.y + (x - S.x) * .05, L.h[k], sm(7, 16, d)); } }
