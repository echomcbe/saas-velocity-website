// Where the snow lies on the island, and the frozen lake where it comes further down than anywhere else.
import { U } from './air.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, hyp = Math.hypot;
// The same sums as on the graphics card, so what looks white is white.
const hash = (x, y) => { const f = v => v - Math.floor(v); let a = f(x * .1031), b = f(y * .1031), c = a; const d = a * (b + 33.33) + b * (c + 33.33) + c * (a + 33.33); a += d; b += d; c += d; return f((a + b) * c); };
const vn = (x, y) => { const i = Math.floor(x), j = Math.floor(y); let u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return lerp(lerp(hash(i, j), hash(i + 1, j), u), lerp(hash(i, j + 1), hash(i + 1, j + 1), u), v); };
export const GLASS = { x: -342, z: 126, r: 22, white: 72 }; // the frozen lake; round it the snow comes further down
export const FROST = `float frost(vec2 p) { return 120. * smoothstep(${(GLASS.white + 56).toFixed(1)}, ${GLASS.white.toFixed(1)}, length(p - vec2(${GLASS.x.toFixed(1)}, ${GLASS.z.toFixed(1)}))); }`;
export const frost = (x, z) => 120 * (1 - sm(GLASS.white, GLASS.white + 56, hyp(x - GLASS.x, z - GLASS.z)));
export const snowAt = (x, z, y) => { const line = U.uSnow.value - frost(x, z) + (vn(x * .021, z * .021) - .5) * 90 + (vn(x * .13, z * .13) - .5) * 26; return sm(line - 14, line + 22, y); };

// All the snow you can get to from the two highest trails is open country, as long as it is not a cliff.
export function openSnow(w, land) { if (!land.places.some(p => p.name === 'hut')) return;
  const n = w.zn, c = w.zc, m = w.zone, B = 8 | 16, at = (i, j) => [(i + .5 - n / 2) * c, (j + .5 - n / 2) * c], good = new Uint8Array(n * n), q = [];
  const i0 = Math.floor(-420 / c + n / 2), i1 = Math.ceil(170 / c + n / 2), j0 = Math.floor(-330 / c + n / 2), j1 = Math.ceil(215 / c + n / 2); const v = { set(x, y, z) { const l = hyp(x, y, z); this.y = y / l; return this; }, normalize() { return this; } };
  for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const [x, z] = at(i, j), y = land.at(x, z); if (y + frost(x, z) > 338 && land.normal(x, z, v, 3).y > .7) good[j * n + i] = 1; if (m[j * n + i] & B && good[j * n + i]) { good[j * n + i] = 2; q.push(i, j); } }
  for (let k = 0; k < q.length; k += 2) { const i = q[k], j = q[k + 1]; m[j * n + i] |= B; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const o = (j + b) * n + i + a; if (good[o] === 1) { good[o] = 2; q.push(i + a, j + b); } } }
  return q.length / 2;
}
