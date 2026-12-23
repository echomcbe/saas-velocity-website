// Numbers that come out the same on every computer. Browsers may round Math.sin and friends differently in the last digit, and one digit is enough
// to send two copies of an online match apart. Only + - * / and Math.sqrt are exact everywhere, so everything a match needs is built from those.
export const PI = Math.PI, TAU = PI * 2;

/** Angle brought into -PI..PI. */
export const wrap = (a) => { a %= TAU; return a > PI ? a - TAU : a < -PI ? a + TAU : a; };
export const turnTo = (from, to) => wrap(to - from);

export function sin(a) {
  a = wrap(a); if (a > PI / 2) a = PI - a; else if (a < -PI / 2) a = -PI - a; const q = a * a;
  return a * (1 + q * (-1 / 6 + q * (1 / 120 + q * (-1 / 5040 + q * (1 / 362880 - q / 39916800)))));
}
export const cos = (a) => sin(a + PI / 2);
/** Direction of (x, z) as a yaw: 0 looks along +z, like every body in the game. */
export function yawOf(x, z) {
  const ax = x < 0 ? -x : x, az = z < 0 ? -z : z, hi = ax > az ? ax : az; if (hi < 1e-12) return 0;
  const t = (ax > az ? az : ax) / hi, q = t * t; let r = t * (0.99997726 + q * (-0.33262347 + q * (0.19354346 + q * (-0.11643287 + q * (0.05265332 - q * 0.0117212)))));
  if (ax > az) r = PI / 2 - r; if (z < 0) r = PI - r; return x < 0 ? -r : r;
}
export const len = (x, z) => Math.sqrt(x * x + z * z);
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
/** Cuts off the digits in which computers may disagree (used on values that come from Math.pow in the shared combat numbers). */
export const settle = (x) => Math.round(x * 1e5) / 1e5;

/** Seeded dice with a state that can be read, compared and put back. */
export class Dice {
  constructor(seed) { this.s = seed >>> 0; }
  next() { let t = (this.s = (this.s + 0x6d2b79f5) >>> 0); t = Math.imul(t ^ (t >>> 15), 1 | t); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }
  in(a, b) { return a + (b - a) * this.next(); }
}

/** Running fingerprint of a list of numbers: two matches that agree here agree everywhere that matters. */
const F = new Float64Array(1), I = new Uint32Array(F.buffer);
export const mixIn = (h, x) => { F[0] = x; h = Math.imul(h ^ I[0], 0x01000193) >>> 0; return Math.imul(h ^ I[1], 0x01000193) >>> 0; };

/** Short check number for team codes. */
export function crc16(bytes) { let c = 0xffff; for (const b of bytes) { c ^= b << 8; for (let i = 0; i < 8; i++) c = (c & 0x8000 ? (c << 1) ^ 0x1021 : c << 1) & 0xffff; } return c; }
