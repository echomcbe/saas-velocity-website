// Brushes for the painter: noise, colour mixing and a few patterns.
import { rng } from '../../util.js';
const T = new Uint8Array(512), V = new Float32Array(256); { const r = rng(4711), p = [...Array(256).keys()]; for (let i = 255; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; } for (let i = 0; i < 512; i++) T[i] = p[i & 255]; for (let i = 0; i < 256; i++) V[i] = r(); }
/** Smooth noise 0..1 */
export function n3(x, y, z) { const a = Math.floor(x), b = Math.floor(y), c = Math.floor(z); let u = x - a, v = y - b, w = z - c; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); w = w * w * (3 - 2 * w); const X = a & 255, Y = b & 255, Z = c & 255, A = T[X] + Y, B = T[(X + 1) & 255] + Y, q = (i) => V[T[T[i & 511] + Z & 511]], r = (i) => V[T[T[i & 511] + ((Z + 1) & 255) & 511]]; const l = (p, s, t) => p + (s - p) * t; return l(l(l(q(A), q(B), u), l(q(A + 1), q(B + 1), u), v), l(l(r(A), r(B), u), l(r(A + 1), r(B + 1), u), v), w); }
export const fb = (x, y, z, o = 3) => { let a = 0.5, s = 0, t = 0; for (let i = 0; i < o; i++) { s += a * n3(x, y, z); t += a; a *= 0.5; x = x * 2.03 + 7.1; y = y * 2.03 + 3.7; z = z * 2.03 + 1.9; } return s / t; };
export const hash = (a, b = 0) => V[T[(T[a & 255] + b) & 511] & 255];
export const cl = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const sm = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const hex = (h) => { const n = parseInt(h.slice(1), 16); return [(n >> 16) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255]; };
/** o.mix(colour, amount) lays paint over what is there. */
export const set = (o, c) => { o.r = c[0]; o.g = c[1]; o.b = c[2]; };
export const mix = (o, c, k) => { if (k <= 0) return; if (k > 1) k = 1; o.r += (c[0] - o.r) * k; o.g += (c[1] - o.g) * k; o.b += (c[2] - o.b) * k; };
export const mul = (o, k, warm = 0) => { o.r *= k + warm * (1 - k) * 0.35; o.g *= k; o.b *= k - warm * (1 - k) * 0.12; };
/** Soft strokes that follow a direction; about -1..1. d must be a unit vector, f = strokes per metre, long = how long they are. */
export const stroke = (x, y, z, dx, dy, dz, f, long = 6) => { const t = (x * dx + y * dy + z * dz) * (1 - 1 / long); return n3((x - dx * t) * f, (y - dy * t) * f, (z - dz * t) * f) + 0.5 * n3((x - dx * t) * f * 2.1 + 9, (y - dy * t) * f * 2.1, (z - dz * t) * f * 2.1) - 0.75; };
/** Overlapping scales or feathers. u runs from root to tip, v across. Returns {e: 1 at the rim of a scale, t: 0 root .. 1 tip, id}. */
const S = { e: 0, t: 0, id: 0, x: 0 };
export const scales = (u, v, round = 0.55) => { // the scale in front hides the root of the next
  const base = Math.floor(u); let best = null; for (let i = base + 1; i >= base - 1; i--) { const off = (i & 1) * 0.5, c = Math.floor(v + off), x = v + off - c - 0.5, tip = i + 1.0 - round * (4 * x * x), root = i - 0.2; if (u <= tip && u >= root - 0.6) { S.t = cl((u - i + 0.2) / 1.2); S.e = sm(0.26, 0.0, tip - u); S.id = hash(i + 300, c + 300); S.x = x * 2; best = S; } }
  if (!best) { S.t = 0; S.e = 0; S.id = 0.5; S.x = 0; } return S; };
/** Distance based line: 1 on the line, fades over w. */
export const line = (d, w, soft = w * 0.6) => 1 - sm(w, w + soft, Math.abs(d));
/** Folds get darker and a little warmer, like in a painting. */
export const shade = (o, deep = 0.5) => { const k = 1 - deep * (1 - o.ao); o.r *= k + (1 - k) * 0.28; o.g *= k + (1 - k) * 0.08; o.b *= k + (1 - k) * 0.12; };
/** Plain dark friendly eye with one glint. ring = colour of a thin ring around the pupil, or null. */
export const eyePaint = (o, dark = [0.09, 0.07, 0.07], ring = null) => { const d = Math.hypot(o.s, o.v); set(o, dark); if (ring) mix(o, ring, sm(0.62, 0.7, d) * (1 - sm(0.86, 0.95, d))); else mix(o, [0.3, 0.2, 0.15], sm(0.2, 0.9, -o.v) * 0.5); const s = o.q ? -1 : 1, h = Math.hypot(o.s - 0.3 * s * 0, o.v - 0.42); mix(o, [1, 1, 1], 1 - sm(0.17, 0.25, h)); mix(o, [0.75, 0.8, 0.9], (1 - sm(0.07, 0.13, Math.hypot(o.s + 0.3, o.v + 0.34))) * 0.6); o.a = 0.9; };
