// Small maths, random and noise helpers shared by every module.
export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const damp = (a, b, rate, dt) => lerp(a, b, 1 - Math.exp(-rate * dt));
export const angDiff = (a, b) => { let d = (b - a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
export const dampAng = (a, b, rate, dt) => a + angDiff(a, b) * (1 - Math.exp(-rate * dt));
export const dist2 = (ax, az, bx, bz) => Math.hypot(ax - bx, az - bz);
export const pick = (arr, r = Math.random) => arr[Math.floor(r() * arr.length)];
export const rand = (a, b, r = Math.random) => a + (b - a) * r();

export function rng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const P = new Uint8Array(512), GX = new Float32Array(256), GY = new Float32Array(256), V = new Float32Array(256);
{
  const r = rng(90210), p = [...Array(256).keys()];
  for (let i = 255; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; }
  for (let i = 0; i < 512; i++) P[i] = p[i & 255];
  for (let i = 0; i < 256; i++) { const a = r() * TAU; GX[i] = Math.cos(a); GY[i] = Math.sin(a); V[i] = r(); }
}

// Gradient noise, roughly -1..1
export function noise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi;
  const X = xi & 255, Y = yi & 255;
  const u = fx * fx * fx * (fx * (fx * 6 - 15) + 10), v = fy * fy * fy * (fy * (fy * 6 - 15) + 10);
  const a = P[P[X] + Y], b = P[P[X + 1] + Y], c = P[P[X] + Y + 1], d = P[P[X + 1] + Y + 1];
  const n00 = GX[a] * fx + GY[a] * fy, n10 = GX[b] * (fx - 1) + GY[b] * fy;
  const n01 = GX[c] * fx + GY[c] * (fy - 1), n11 = GX[d] * (fx - 1) + GY[d] * (fy - 1);
  return 1.5 * (n00 + (n10 - n00) * u + (n01 + (n11 - n01) * u - n00 - (n10 - n00) * u) * v);
}
export function fbm(x, y, oct = 5, gain = 0.5) {
  let a = 1, s = 0, n = 0;
  for (let i = 0; i < oct; i++) { s += a * noise(x, y); n += a; a *= gain; const t = x * 1.6 + y * 1.2; y = y * 1.6 - x * 1.2; x = t + 11.3; }
  return s / n;
}
// Value noise that also returns its slope; used for the eroded mountain shapes.
const D = [0, 0, 0];
function noiseD(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, X = xi & 255, Y = yi & 255;
  const u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy), du = 6 * fx * (1 - fx), dv = 6 * fy * (1 - fy);
  const a = V[P[P[X] + Y]], b = V[P[P[X + 1] + Y]], c = V[P[P[X] + Y + 1]], d = V[P[P[X + 1] + Y + 1]];
  const k1 = b - a, k2 = c - a, k4 = a - b - c + d;
  D[0] = a + k1 * u + k2 * v + k4 * u * v; D[1] = du * (k1 + k4 * v); D[2] = dv * (k2 + k4 * u);
  return D;
}
export function eroded(x, y, oct = 8) {
  let a = 0, b = 1, dx = 0, dy = 0;
  for (let i = 0; i < oct; i++) {
    const n = noiseD(x, y); dx += n[1]; dy += n[2];
    a += b * n[0] / (1 + dx * dx + dy * dy); b *= 0.5;
    const t = 1.6 * x - 1.2 * y; y = 1.2 * x + 1.6 * y; x = t;
  }
  return a; // about 0..1.3
}
// Tileable noise for textures
export function tileNoise(x, y, per) {
  const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi;
  const m = (n) => ((n % per) + per) % per, X = m(xi), Y = m(yi), X1 = m(xi + 1), Y1 = m(yi + 1);
  const u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
  return lerp(lerp(V[P[P[X] + Y]], V[P[P[X1] + Y]], u), lerp(V[P[P[X] + Y1]], V[P[P[X1] + Y1]], u), v);
}
export const nextFrame = () => new Promise((r) => setTimeout(r, 0));
export function hexRgb(h) { const n = parseInt(h.slice(1), 16); return [(n >> 16) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255]; }
