// The wave itself: its shape as a function of (u along the shore, v round the profile), its water, its foam, and what of it can be walked on.
import { S } from './kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, clamp, lerp, sstep, noise, atan2 } from './kit/mesh.js';

export const SEA = -1.9; // the place's zero is the ground at the foot of the cliff
/** 1: the wave uses the "still water" mode of the water shader (layer 6), 0: only what the kit has. */
export const STILL = 0;
const POWER = .95;
// Profiles: [out to sea, height] from the foot of the back over the crest and the lip, back under the lip into the hollow and down to the trough. z = 0 is the foot of the face.
const SWELL = [[50, -3.2], [41, -1.2], [33, .6], [26, 2.8], [20, 5.8], [15, 9.4], [10.8, 13.2], [7.2, 16.8], [4, 19.4], [1.4, 20.6], [-.6, 20.1], [-1.8, 18.6], [-2.4, 17.2], [-2.1, 16.2], [-1.7, 14.8], [-1.6, 13], [-1.8, 11], [-2.4, 8.8], [-3.6, 6.4], [-5.4, 4.2], [-8, 2.2], [-11.5, .8], [-16, -.2], [-21, -.9]];
const HOLLOW = [[49, -3.2], [40, -1.2], [31.5, .9], [24, 4], [18, 8.4], [13.4, 13.8], [9.6, 19.4], [5.4, 24.4], [.2, 28.4], [-6, 30.6], [-12.6, 30.2], [-18.6, 26.8], [-23.4, 20.6], [-22.4, 21.2], [-18.4, 24.8], [-13, 26.8], [-6.6, 26.6], [-.6, 23.6], [3.8, 18.6], [6, 12.8], [5.8, 7.6], [3.2, 3.4], [-2.6, .7], [-11, -.8]];
const FALL = [[45, -3.2], [36.5, -1.2], [28, 1], [21, 3.8], [15.6, 7.6], [11.4, 12.2], [7.4, 16.8], [2.8, 20.6], [-2.6, 22.8], [-8.6, 22.8], [-14.6, 19.8], [-19.4, 13], [-22.6, .8], [-21.4, 1], [-18.6, 9.4], [-14.6, 15.2], [-9.4, 18], [-4, 17.6], [.6, 15], [3.4, 11], [3.8, 6.6], [1.8, 3], [-3, .6], [-11, -.8]];
const TAIL = SWELL.map((_, i) => { const z = lerp(92, -34, i / 23); return [z, -3.2 + 23.8 * Math.exp(-(((z - 14) / (z > 14 ? 30 : 17)) ** 2))]; }); // a plain round swell: what is left of it at both ends
for (const A of [SWELL, HOLLOW, FALL]) for (let i = 0; i < 9; i++) if (A[i][0] > 4) A[i][0] = 4 + (A[i][0] - 4) * 1.85; // the back is one long slope
const N = SWELL.length - 1;
export const TIP = 12 / N, LEN = 136, R = 108, HALF = LEN / 2, FOOT = 65, U0 = -.26, U1 = 1.22; // U0, U1: where its ends have sunk back into the sea as swell
const cr = (A, k, c) => { const i = min(N - 1, Math.floor(k)), f = k - i, a = A[max(0, i - 1)][c], b = A[i][c], d = A[i + 1][c], e = A[min(N, i + 2)][c]; return .5 * (2 * b + (d - a) * f + (2 * a - 5 * b + 4 * d - e) * f * f + (3 * b - a - 3 * d + e) * f * f * f); };
/** 0 = swell, 1 = hollow, 2 = falling, and swell again beyond */
export const stage = (u) => sstep(.08, .38, u) + sstep(.72, .97, u) - 2 * sstep(.99, 1.08, u);
export const size = (u) => { const a = clamp((u - U0) / (.66 - U0)), b = clamp((U1 - u) / (U1 - .86)); return .1 + .9 * Math.pow(sin(a * PI / 2), 1.75) * Math.pow(sin(b * PI / 2), 2.4) * (1 + .045 * noise(u * 8, 3) + .02 * noise(u * 27, 8)); };
/** Point of the foot line and the direction out to sea there: an arc that straightens at both ends. */
const LINE = (() => { const n = 400, L = []; let x = 0, z = FOOT; const h = (s) => { const q = min(abs(s), 50) / R, k = sstep(50, 84, abs(s)); return Math.sign(s) * lerp(q, .12, k); }; for (const d of [1, -1]) { x = 0; z = FOOT; for (let i = 0; i <= n; i++) { const s = i * .3 * d, a = h(s); L[n + i * d] = [x, z, sin(a), cos(a)]; x += cos(a) * .3 * d; z -= sin(a) * .3 * d; } } return L; })();
export const foot = (u) => { const q = clamp((u * LEN - HALF) / .3 + 400, 0, 799.99), i = Math.floor(q), f = q - i, a = LINE[i], b = LINE[i + 1]; return [0, 1, 2, 3].map((k) => lerp(a[k], b[k], f)); };
export const profile = (u, v) => { const k = clamp(v) * N, s = stage(u), g = size(u), A = s < 1 ? SWELL : HOLLOW, D = s < 1 ? HOLLOW : FALL, t = s < 1 ? s : s - 1, e = max(sstep(.16, -.08, u), sstep(1, 1.12, u)); let z = lerp(cr(A, k, 0), cr(D, k, 0), t) * lerp(.42, 1, g), y = lerp(cr(A, k, 1), cr(D, k, 1), t); if (e > 0) { z = lerp(z, cr(TAIL, k, 0) * .8, e); y = lerp(y, cr(TAIL, k, 1), e); } return [z, (y + 3.2) * g - 3.2]; };
/** Place from the profile's own two numbers. */
export const put = (u, z, y) => { const f = foot(u); return [f[0] + f[2] * z, SEA + y, f[1] + f[3] * z]; };
/** Everything about one point of the water. rough 0: the large form only. */
export function at(u, v, rough = 1) {
  const [z, y] = profile(u, v); if (!rough) return put(u, z, y);
  const e = 2e-3, q = profile(u, min(1, v + e)), p = profile(u, max(0, v - e)), l = hypot(q[0] - p[0], q[1] - p[1]) || 1, nz = (q[1] - p[1]) / l, ny = -(q[0] - p[0]) / l, x = u * LEN, back = v < TIP, run = v * 120, sk = x + (back ? -.32 : .42) * run; // the water was drawn up slantwise
  const calm = sstep(-1.4, 3, y), rib = 1 - abs(noise(sk * (back ? .46 : .19), run * .012 + 7)) * 2, fine = noise(sk * (back ? 1.15 : .62) + 40, run * .03), big = noise(x * .06, run * .03 + 20), k = back ? .3 : .62, d = (rib * .55 * k + fine * .24 * k + big * (back ? .8 : 1.5)) * calm * lerp(1, .4, sstep(.1, 0, abs(v - TIP)));
  let Z = z + nz * d, Y = y + ny * d; const t = sstep(.055, 0, abs(v - TIP)) * sstep(.1, .4, stage(u)); if (t > 0) { const w = 1.9 * noise(x * .3, 11) + 1.5 * noise(x * .83, 12) + .25 * noise(x * 2.1, 13); Z -= w * t * 1.3; Y -= w * t * 1.5; }
  return put(u, Z, Y); }
export const normal = (u, v) => { const e = 3e-3, a = at(u - e, v, 0), b = at(u + e, v, 0), c = at(u, max(0, v - e), 0), d = at(u, min(1, v + e), 0); return V.norm(V.cross(V.sub(b, a), V.sub(d, c))); };

// colour by height and by how much water light has to cross: thick teal below, clear green, then almost nothing
const C = [[16, 58, 70], [16, 72, 82], [20, 94, 98], [36, 122, 116], [72, 152, 134], [118, 180, 156]];
export const ramp = (k) => { const q = clamp(k) * (C.length - 1), i = min(C.length - 2, Math.floor(q)), f = q - i; return [0, 1, 2].map((j) => lerp(C[i][j], C[i + 1][j], f)); };
/** 0 thin .. 1 thick */
export const thick = (u, v) => { const [, y] = profile(u, v), h = y / (30 * max(.2, size(u))); return clamp(1.08 - h * .98 - .25 * sstep(.16, 0, abs(v - TIP))); };
const pin = (l, o = {}) => ({ ...S(l, '#ffffff', { ...o, raw: true, jit: 0 }), us: 1 });
const VS = (j, n) => { const t = j / n; return t < .5 ? TIP * (1 - Math.pow(1 - t * 2, 1.2)) : TIP + (1 - TIP) * Math.pow(t * 2 - 1, 1.2); };
/** Ropes of foam drawn up the wave, and the milk along its crest: 0..1 */
export const milk = (u, v) => { const inside = v > TIP, x = u * LEN, run = v * 120, sk = x + (inside ? .42 : -.32) * run + 1.6 * noise(run * .11, x * .07);
  const rope = Math.pow(1 - abs(noise(sk * .17 + 50, run * .035)), 15) * sstep(-.2, .3, noise(sk * .06, run * .06 + 5)) * (.62 + .7 * noise(sk * 1.6, run * .5)), thread = Math.pow(1 - abs(noise(sk * .42 + 7, run * .06)), 18) * .5 * sstep(-.1, .4, noise(sk * .09, run * .09 + 40));
  const crest = 0; return clamp(max(rope * (inside ? .7 : .22), thread * (inside ? 1 : .5), crest * sstep(.1, .3, u))); };
export function wall(B, nu, nv, rough) {
  const W = nu + 1, P = [], half = nv >> 1, col = (j) => { const v = VS(j, nv); for (let i = 0; i <= nu; i++) P.push(at(lerp(U0, U1, i / nu), v, rough)); }; for (let j = 0; j <= nv; j++) col(j);
  for (const [s, j0, j1] of STILL ? [[{ ...pin('dirt', { kind: 'water' }), l: 6 }, 0, nv]] : [[pin('window', { kind: 'leaf' }), 0, half], [{ ...pin('shell', { kind: 'leaf' }), k: 3, p: 3, ph: 0 }, half, nv]]) {
    const b0 = B.use(s).n; for (let j = j0; j <= j1; j++) for (let i = 0; i <= nu; i++) { const v = VS(j, nv), u = lerp(U0, U1, i / nu), a = P[j * W + max(0, i - 1)], b = P[j * W + min(nu, i + 1)], c = P[max(0, j - 1) * W + i], d = P[min(nv, j + 1) * W + i], m = V.norm(V.cross(V.sub(b, a), V.sub(d, c))), p = P[j * W + i], th = thick(u, v), x = u * LEN, run = v * 120, sk = x + (v < TIP ? -.32 : .42) * run, vein = v < TIP ? .9 + .13 * noise(sk * 1.1, run * .05) + .1 * noise(sk * 2.4, run * .16) : (.8 + .3 * noise(sk * .8, run * .05) + .16 * noise(sk * 2.4, run * .16)) * lerp(.5, 1.15, sstep(.85, .2, th)), f = rough ? milk(u, v) : milk(u, v) * .15 + .75 * sstep(.13, .03, abs(v - TIP * .93)) * sstep(.15, .35, u), tail = max(sstep(.14, -.06, u), sstep(1.02, 1.1, u)), q = ramp((1 - th) * (v > TIP ? 1.12 : 1)).map((c, k) => lerp(c, [34, 112, 122][k] * (v > TIP ? 1.45 : 1) / vein, tail * .8)); B.cr = min(255, lerp(q[0] * vein, 206, f)); B.cg = min(255, lerp(q[1] * vein, 224, f)); B.cb = min(255, lerp(q[2] * vein, 220, f)); B.ca = STILL ? 255 * clamp(th * (.8 + .3 * vein)) : 255; if (STILL) B.v(p[0], p[1], p[2], m[0], m[1], m[2], sk, run); else B.v(p[0], p[1], p[2], m[0], m[1], m[2], .5 + sk * 1e-4, .5 + run * 1e-4); }
    for (let j = 0; j < j1 - j0; j++) for (let i = 0; i < nu; i++) { const a = b0 + j * W + i; B.tri(a, a + 1, a + W); B.tri(a + 1, a + W + 1, a + W); } } B.ca = 255;
}
/** The light that comes through the water: a thin sheet of sunlight on the inside, nearly nothing at the foot, green above, gold where the water is thinnest, and one soft bright patch where the sun itself stands behind. By night it is not there. */
export function light(B, nu, nv) {
  const s = { ...S('dirt', '#ffffff', { kind: 'glow', raw: true, jit: 0 }), l: 8, k: 1, p: Math.round(32 * POWER), us: 1 }, W = nu + 1, b0 = B.use(s).n;
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const v = lerp(TIP, .93, Math.pow(j / nv, 1.1)), u = lerp(.03, 1.02, i / nu), p = V.add(at(u, v), normal(u, v), .14), x = u * LEN, run = v * 120, sk = x + .42 * run, [, y] = profile(u, v), h = clamp(y / (28 * size(u))), e = min(1, i / 12, (nu - i) / 6) * sstep(1, 5, y);
    const web = Math.pow(1 - abs(noise(sk * .34, run * .13)), 5) * .6 + Math.pow(1 - abs(noise(sk * .8 + 9, run * .28)), 6) * .4, up = sstep(.3, .92, h), sun = Math.exp(-(((x - 62) / 15) ** 2 + ((y - 15) / 6.5) ** 2)), a = clamp((.04 * h + .6 * up * up + .4 * sun) * (.42 + .95 * web)), gold = clamp(sstep(.84, 1, h) * .6 + sun * .7);
    B.cr = lerp(96, 255, gold); B.cg = lerp(226, 222, gold); B.cb = lerp(142, 112, gold); B.ca = 255 * a * e; B.v(p[0], p[1], p[2], 0, 1, 0, .25, .25); }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = b0 + j * W + i; B.tri(a, a + 1, a + W); B.tri(a + 1, a + W + 1, a + W); } B.ca = 255;
}
/** Deep in the water an amber light, that breathes very slowly by day and by night. The slow glow of the kit (mode 1). */
export function amber(B) {
  const nu = 64, nv = 26, s = { ...S('dirt', '#ffffff', { kind: 'glow', raw: true, jit: 0, ph: 0 }), l: 1, k: 1, p: 24, us: 1 }, W = nu + 1, b0 = B.use(s).n;
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = lerp(.2, .78, i / nu), v = lerp(.62, .92, j / nv), p = V.add(at(u, v), normal(u, v), .19), x = u * LEN, run = v * 120, sk = x + .42 * run, y = profile(u, v)[1], g = Math.exp(-(((x - 64) / 17) ** 2 + ((y - 12.5) / 4.6) ** 2)), web = .45 + .8 * Math.pow(1 - abs(noise(sk * .34, run * .13)), 4), rim = min(1, i / 8, (nu - i) / 8, j / 4, (nv - j) / 4); B.cr = 255; B.cg = lerp(150, 186, g); B.cb = lerp(40, 84, g); B.ca = 255 * clamp(g * web * .8) * rim; B.v(p[0], p[1], p[2], 0, 1, 0, .2, .1); }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = b0 + j * W + i; B.tri(a, a + 1, a + W); B.tri(a + 1, a + W + 1, a + W); } B.ca = 255;
}
/** Spray standing in the air behind the crest: single fine drops in drifts, no sheet. */
export function veil(B, n) {
  for (let i = 0, k = 0; k < n && i < n * 6; i++) { const u = lerp(.16, 1, B.r()), q = B.r() * B.r(), x = u * LEN; if (noise(x * .13 - q * 2, q * 3 + 3) < .02 + .25 * B.r()) continue; k++; const p = at(u, .37, 0), f = foot(u), g = size(u), d = -2 + 15 * q; bead(B, WHITE, [p[0] + f[2] * d + B.rr(-.6, .6), p[1] + g * (.4 + 4.6 * Math.pow(q, .6) * B.rr(.35, 1.1)), p[2] + f[3] * d + B.rr(-.6, .6)], .018 + .05 * Math.pow(B.r(), 3), 4, V.norm([f[2], .45, f[3]]), 2.2); }
}
/** Foam as it really is: a net with holes. Small on its threads, large in the holes. x, y in cells. */
const net = (x, y) => { let a = 9, b = 9; const X = Math.floor(x), Y = Math.floor(y); for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const p = X + i, q = Y + j, h = sin(p * 127.1 + q * 311.7) * 43758.5453, g = sin(p * 269.5 + q * 183.3) * 43758.5453, d = hypot(p + h - Math.floor(h) - x, q + g - Math.floor(g) - y); if (d < a) { b = a; a = d; } else if (d < b) b = d; } return b - a; };
/** The torn white cap: closed foam at the lip, full of holes of many sizes, that hangs over the edge in rags. */
export function cap(B) {
  const nu = 500, nv = 36, s = BUB, W = nu + 1, b0 = B.use(s).n, A = [];
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = lerp(.1, 1.06, i / nu), t = j / nv, x = u * LEN, f = foot(u), hang = t > .84 ? (t - .84) / .16 : 0, bk = min(1, t / .84), v = lerp(.355, TIP - .004, bk), p = at(u, v), m = normal(u, v), edge = sstep(.12, .3, u) * sstep(1.06, .98, u), run = v * 95, sk = x - .32 * run + .5 * noise(x * .7, run * .6);
    const l = hang * (1.6 + 1.6 * noise(x * .22, 31) + .7 * noise(x * .9, 32)); p[0] += m[0] * .12 - f[2] * l * .55; p[1] += m[1] * .12 - l * hang; p[2] += m[2] * .12 - f[3] * l * .55;
    const F = min(net(sk * .95, run * .6), net(sk * .42 + 9, run * .27) * .8) + .13 * noise(sk * 1.9, run * 1.3) + .07 * noise(sk * 4.1, run * 3.3), w = lerp(.05, .19, Math.pow(bk, 1.3)) * (1 + 1.1 * noise(x * .17, run * .15 + 3)) * (1 - .35 * hang), a = clamp(.46 + 1.9 * (w - F)) * clamp(bk * 5 + .3 + noise(x * .2, run * .2 + 8)) * edge * (1 - .75 * hang); A.push(a); tintW(B, 1 + .1 * noise(x * .9, run * .9), sstep(-.1, .07, w - F)); B.ca = 255 * a; const q = sunny(m, f); B.v(p[0], p[1], p[2], q[0], q[1], q[2], .8 * x + .6 * run + 1.1 * noise(x * .55, run * .5) + .35 * noise(x * 1.5, run * 1.5), .8 * run - .6 * x + 1.1 * noise(x * .5 + 40, run * .6) + .35 * noise(x * 1.4 + 9, run * 1.6)); }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const q = j * W + i, a = b0 + q; if (max(A[q], A[q + 1], A[q + W], A[q + W + 1]) < .2) continue; B.tri(a, a + 1, a + W); B.tri(a + 1, a + W + 1, a + W); } B.ca = 255;
}
/** Foam white with a touch of warmth, against the lilac of the sky; its small slopes look up and to the sun's side. */
const tintW = (B, k, t = 1) => { B.cr = min(255, lerp(150, 255, t) * k); B.cg = min(255, lerp(214, 250, t) * k); B.cb = min(255, lerp(196, 224, t) * k); }, sunny = (m, f) => V.norm([m[0] * .5 + f[2] * .45, m[1] * .5 + .7, m[2] * .5 + f[3] * .45]);
/** Behind the cap the foam is only threads: a net whose meshes run together, thinner and rarer towards the back, and beads where the last threads broke. */
export function lace(B) {
  const DX = .98, DR = 1.15, NX = Math.floor(LEN * .92 / DX), NR = 22, s = BUB, h = (i, j, k) => { const q = sin(i * 127.1 + j * 311.7 + k * 74.7) * 43758.5453; return q - Math.floor(q); };
  const P = (i, j) => [i + .66 * (h(i, j, 1) - .5), j + .66 * (h(i, j, 2) - .5)], where = ([i, j]) => { const run = 42 - j * DR, x = LEN * .11 + i * DX + .32 * (run - 30) + .5 * noise(i * .3, j * .3), u = x / LEN; return [u, run / 95]; };
  const live = (i, j) => { const b = j / NR, [u] = where([i, j]); return u > .15 && u < 1.03 && noise(i * .13, j * .1 + 5) + .5 * noise(i * .37, j * .3) + .62 - 1.42 * b > (h(i, j, 3) - .5) * .5; };
  const edge = (a, b, w0, w1, sd) => { const far = clamp(1.25 - a[1] / NR), M = [0, .33, .67, 1].map((t) => { const g = t % 1 ? .2 : 0, [u, v] = where([lerp(a[0], b[0], t) + g * sin(sd * 40 + t * 2), lerp(a[1], b[1], t) + g * cos(sd * 40 + t * 2)]), m = normal(u, v); return [V.add(at(u, v), m, .1), m, u]; }), b0 = B.use(s).n; for (let i = 0; i < 4; i++) { const d = V.sub(M[min(3, i + 1)][0], M[max(0, i - 1)][0]), c = V.norm(V.cross(d, M[i][1])), w = [w0, (w0 + w1) * .3, (w0 + w1) * .3, w1][i] * 1.5, q = sunny(M[i][1], foot(M[i][2])), thin = clamp(.45 + w * 4); for (const e of [-1, 0, 1]) { const o = V.add(M[i][0], c, e * w); tintW(B, 1, (e ? 0 : thin) * far); B.ca = e ? 40 : 255 * clamp(.62 + w * 3); B.v(o[0], o[1], o[2], q[0], q[1], q[2], o[0], o[2]); } } for (let i = 0; i < 3; i++) for (let k = 0; k < 2; k++) { const q = b0 + i * 3 + k; B.tri(q, q + 1, q + 3); B.tri(q + 1, q + 4, q + 3); } B.ca = 255; };
  for (let j = 0; j < NR; j++) for (let i = 0; i < NX; i++) { if (!live(i, j)) continue; const w = (jj) => lerp(.17, .05, Math.pow(jj / NR, .7)); for (const [di, dj, ok] of [[1, 0, 1], [0, 1, (i + j) % 2 === 0]]) { if (!ok) continue; const sd = h(i, j, 4 + dj), on = live(i + di, j + dj); if (sd < .16 || (!on && j > 9)) continue; edge(P(i, j), P(i + di, j + dj), w(j) * lerp(.7, 1.3, sd), on ? w(j + dj) : .008, sd); if (!on || sd > .93) { const [u, v] = where(P(i + di * 1.15, j + dj * 1.15)), c = V.add(at(u, v), normal(u, v), .09); bead(B, WHITE, c, .04 + .05 * sd, 4); } } }
}
/** Foam of small bubbles: a surface of round cells, very small; where it is thin it falls apart along them. */
const BUB = { ...S('cobble', '#ffffff', { kind: 'leaf', raw: true, jit: 0, scale: .19 }) };
const FOAM = (o = {}) => S('snow', '#c4d2d0', { kind: 'leaf', jit: .05, ...o });
/** Lace of foam lying on the water: a crooked ribbon from (u0,v0) to (u1,v1). */
function ribbon(B, u0, v0, u1, v1, w, n = 34, o = {}) {
  const sd = B.rr(0, 99), s = FOAM(), M = 5, b = B.use(s).n; for (let i = 0; i <= n; i++) { const t = i / n, v = lerp(v0, v1, t), u = lerp(u0, u1, t) + .012 * noise(sd, t * 3), ww = w * (.35 + .65 * sin(t * PI)) * (.7 + .6 * noise(sd + 5, t * 6)); for (let k = 0; k <= M; k++) { const e = k / M * 2 - 1, q = clamp(u + e * ww / LEN, .002, .998), p = at(q, v), m = normal(q, v), a = (1 - e * e * .9) * (o.a ?? .5) * min(1, 5 * t, 5 * (1 - t)) + .34 * noise(sd + q * LEN * 1.9, t * 17 + e * 2) - .06; B.ca = 255 * clamp(a); B.v(p[0] + m[0] * .1, p[1] + m[1] * .1, p[2] + m[2] * .1, m[0], m[1], m[2], q * LEN, v * 120); } }
  for (let i = 0; i < n; i++) for (let k = 0; k < M; k++) { const a = b + i * (M + 1) + k; B.tri(a, a + 1, a + M + 1); B.tri(a + 1, a + M + 2, a + M + 1); }
}
const LINE_ = pin('blossom', { kind: 'leaf' });
const BEAD = pin('blossom', { kind: 'leaf' });
/** Small round piece of water or foam in the air; daylight goes through it. dir: drawn out along its flight, long times. */
export function bead(B, c, p, r, seg = 6, dir, long = 1) {
  const n = max(3, seg >> 1), b = B.use(BEAD).n, z = dir || [0, 1, 0], x = V.norm(V.cross(z, abs(z[1]) > .9 ? [1, 0, 0] : [0, 1, 0])), y = V.cross(z, x); B.cr = c[0]; B.cg = c[1]; B.cb = c[2]; B.ca = 255;
  for (let j = 0; j <= n; j++) for (let i = 0; i <= seg; i++) { const t = j / n * PI, a = i / seg * TAU, h = cos(t), q = sin(t), m = [0, 1, 2].map((k) => (x[k] * cos(a) + y[k] * sin(a)) * q + z[k] * h), o = [0, 1, 2].map((k) => ((x[k] * cos(a) + y[k] * sin(a)) * q + z[k] * h * long) * r + p[k]); B.v(o[0], o[1], o[2], m[0], m[1], m[2], .52, .5); }
  for (let j = 0; j < n; j++) for (let i = 0; i < seg; i++) { const q = b + j * (seg + 1) + i, w = q + seg + 1; if (j) B.tri(q, q + 1, w); if (j < n - 1) B.tri(q + 1, w + 1, w); } }
const WHITE = [246, 242, 222], tone = (B) => (B.chance(.5) ? WHITE : ramp(B.rr(.82, 1)));
/** A finger of water that was thrown and never landed, already coming apart into beads. p start, d speed (metres in one second), t seconds of flight. */
function finger(B, p, d, t, r, drops = 3) {
  const n = 4 + drops, c = tone(B), o = (q) => [p[0] + d[0] * q, p[1] + d[1] * q - 4.9 * q * q, p[2] + d[2] * q]; for (let i = 0; i < n; i++) { const e = i / (n - 1), q = t * (e * 1.5 + B.rr(-.05, .05)); bead(B, i % 3 ? c : WHITE, o(q), r * (1.15 - .75 * e) * B.rr(.6, 1.2), 5, V.norm(V.sub(o(q + .02), o(q))), lerp(3.6, 1, e)); } }
/** A heap of foam: many round bubbles, big ones inside, small ones thrown outward. */
function heap(B, c, r, n) { for (let i = 0; i < n; i++) { const a = B.rr(0, TAU), h = Math.pow(B.r(), .7), q = r * (.2 + .9 * B.r()), e = B.rr(.06, .2) * r * (1.25 - .6 * q / r), k = .8 + .22 * h; bead(B, WHITE.map((w) => w * k), [c[0] + cos(a) * q, c[1] + r * .7 * h * (1.2 - q / r), c[2] + sin(a) * q], e, e > .25 ? 7 : 5); } }
export function foam(B, o = {}) {
  // streaks on the back, ropes on the face, a pale lace along the foot of the face
  for (let i = 0; i < 18; i++) { const u = .04 + .92 * (i + B.r()) / 18; ribbon(B, u - .03, B.rr(.9, .97), u + .03, B.rr(.9, .97), B.rr(.8, 1.7), 34, { a: .46 }); }
  // lines of flow on the back: thin, long, each drawn up the way the water went
  for (let i = 0; i < 240; i++) { const x0 = LEN * lerp(-.1, 1.08, (i + B.r()) / 240), v0 = B.rr(.05, .3), l = B.rr(.04, .13), w = B.rr(.035, .1), sd = B.rr(0, 99), n = 12, u = (v) => (x0 + .32 * v * 120 + .7 * noise(sd, v * 16)) / LEN, um = u(v0 + l / 2); if (um < -.12 || um > 1.12 || size(um) < .3) continue; const b = B.use(LINE_).n; for (let k = 0; k <= n; k++) { const t = k / n, v = v0 + l * t, q = u(v), p = at(q, v), m = normal(q, v), ww = w * sin(PI * t) * (.7 + .5 * noise(sd, t * 9)) + .004; { const c = ramp(1 - thick(q, v)), z = sin(PI * t); B.cr = min(255, c[0] * 1.35 + 60 * z); B.cg = min(255, c[1] * 1.3 + 44 * z); B.cb = min(255, c[2] * 1.3 + 42 * z); B.ca = 255; } for (const e of [-1, 1]) { const o = put(q + e * ww / LEN, 0, 0), c = put(q, 0, 0); B.v(p[0] + o[0] - c[0] + m[0] * .07, p[1] + m[1] * .07, p[2] + o[2] - c[2] + m[2] * .07, m[0], m[1], m[2], .52, .5); } } for (let k = 0; k < n; k++) { const q = b + k * 2; B.tri(q, q + 1, q + 2); B.tri(q + 1, q + 3, q + 2); } }
  // threads that hang torn from the lip: each a few long drops one under the other
  for (let i = 0; i < 150; i++) { const u = .17 + .84 * (i + B.r()) / 150, f = foot(u), p = at(u, TIP - .003); if (stage(u) < .5) continue; let y = -.1, z = 0; const r0 = B.rr(.02, .055), d = V.norm([-f[2] * .5 + B.rr(-.15, .15), -1, -f[3] * .5]); for (let k = 0; k < 3; k++) { const long = [16, 7, 1.6][k] * B.rr(.7, 1.3), r = r0 * [1, .8, 1][k], h = long * r; y += h; bead(B, k % 2 ? WHITE : [170, 222, 208], [p[0] + d[0] * y, p[1] + d[1] * y, p[2] + d[2] * y], r, 4, d, long); y += h + B.rr(.05, .3) * (k + .4); } }
  for (let i = 0; i < 90; i++) { const u = .17 + .82 * (i + B.r()) / 90, st = stage(u), p = at(u, TIP - .006), f = foot(u), v = B.rr(3, 6.4) * min(1, st); if (size(u) < .3) continue; finger(B, p, [-f[2] * v + B.rr(-1, 1), B.rr(-1.5, 2.2) - (st > 1 ? 3 * (st - 1) : 0), -f[3] * v], B.rr(.25, .8), B.rr(.025, .08), B.chance(.5) ? 5 : 2); }
}
/** Spray round the lip and over the crest. n pieces. */
export function spray(B, n) {
  for (let i = 0; i < n; i++) { const u = .15 + .82 * B.r(), g = size(u), over = B.r() < .42, p = at(u, over ? .4 : TIP - .01, 0), f = foot(u), q = Math.pow(B.r(), 1.6), l = over ? q * 13 : -q * 9; bead(B, tone(B), [p[0] + f[2] * l + B.rr(-1, 1), p[1] + (over ? q * 4.5 * B.rr(-.2, 1) + .3 : -q * 7 * B.r() + B.rr(-.5, 1.4)) * g, p[2] + f[3] * l + B.rr(-1, 1)], .022 + .12 * Math.pow(B.r(), 3) * (1 - q * .5), 5); }
}
/** The end that is already coming down: a burst that has been in the air for a thousand years. */
export function burst(B) {
  for (let i = 0; i < 90; i++) { const u = .84 + .13 * B.r(), p0 = at(u, TIP, 0), f = foot(u), p = [p0[0] - f[2] * B.rr(-1, 4), SEA + B.rr(-.2, .6), p0[2] - f[3] * B.rr(-1, 4)], a = B.rr(0, TAU), k = B.rr(1, 4.6), up = B.rr(5, 11.5) * B.rr(.6, 1); finger(B, p, [sin(a) * k - f[2] * 2.2, up, cos(a) * k - f[3] * 2.2], B.rr(.45, .95), B.rr(.03, .11), 5); }
  for (let i = 0; i < 16; i++) { const u = .82 + .17 * B.r(), p0 = at(u, TIP, 0), f = foot(u), r = B.rr(.8, 2.2); heap(B, [p0[0] - f[2] * B.rr(-2, 4), SEA + .1, p0[2] - f[3] * B.rr(-2, 4)], r, 24); }
}
/** Large bubbles in the foam of the crest. */
export function lustre(B) {
  for (let i = 0; i < 340; i++) { const u = lerp(.2, 1.02, B.r()), v = TIP - .15 * Math.pow(B.r(), 1.8), x = u * LEN; if (noise(x * .35, v * 40) + .4 * noise(x * 1.1, v * 90) < -.05) continue; const p = at(u, v), k = B.rr(.86, 1.06); bead(B, [Math.min(255, 232 * k), Math.min(255, 238 * k), Math.min(255, 230 * k)], [p[0], p[1] + .06, p[2]], .05 + .22 * Math.pow(B.r(), 2.6), 5); }
}
/** The calm line: where the sea that moves meets the water that does not. */
export function collar(B) { const s = { ...pin('blossom', { kind: 'leaf' }) }, n = 240, b = B.use(s).n, K = [[-2.2, .42], [-1.2, .3], [.2, .2], [1.6, .1], [3.4, -.5]]; for (let i = 0; i <= n; i++) { const u = lerp(U0 + .01, U1 - .01, i / n); let v = .02; while (v < .3 && profile(u, v)[1] < .3) v += .001; const z0 = profile(u, v)[0], dip = v < .3 ? 0 : -3; for (let k = 0; k < 5; k++) { const p = put(u, z0 + K[k][0], K[k][1] + dip), f = foot(u), q = [[30, 84, 84], [78, 122, 114], [122, 148, 138], [60, 108, 104], [20, 62, 66]][k]; [B.cr, B.cg, B.cb] = q; B.ca = 255; B.v(p[0], p[1], p[2], f[2] * k * .2, 1, f[3] * k * .2, .52, .5); } } for (let i = 0; i < n; i++) for (let k = 0; k < 4; k++) { const a = b + i * 5 + k; B.tri(a, a + 1, a + 5); B.tri(a + 1, a + 6, a + 5); } }
/** The back can be walked up to the crest; the inside is shut from both sides, so that nobody gets caught in it. */
export function solid(B) {
  const n = 58; for (let i = 0; i < n; i++) { const u = lerp(U0, U1, (i + .5) / n), f = foot(u), g = size(u), yaw = atan2(f[2], f[3]), w = LEN * (U1 - U0) / n; if (g < .2) continue;
    const row = []; for (let k = 0; k <= 18; k++) row.push(profile(u, .045 + (TIP - .05) * k / 18)); for (let k = 0; k < 18; k++) { const a = row[k + 1], b = row[k], d = b[0] - a[0], m = (a[0] + b[0]) / 2; if (d < .05 || b[1] < -1.6) continue; B.at(f[0] + f[2] * m, SEA, f[1] + f[3] * m, yaw, () => B.floor(0, 0, w * (1 + max(0, m) / R) + .35, d + .25, a[1] + .06, { y1: b[1] + .06 })); }
    const top = (z) => { for (let k = 1; k <= 18; k++) if (row[k][0] < z) { const a = row[k], b = row[k - 1]; return lerp(a[1], b[1], clamp((z - a[0]) / (b[0] - a[0] + 1e-3))); } return 99; }, wallAt = (z0, z1, y0, y1) => { if (y1 - y0 > .3 && z1 - z0 > .3) B.at(f[0] + f[2] * (z0 + z1) / 2, SEA, f[1] + f[3] * (z0 + z1) / 2, yaw, () => B.block(0, 0, w * (1 + z0 / R) + .3, z1 - z0, y1 - y0, y0)); }, q = lerp(.42, 1, g);
    wallAt(2.4 * q, 6.4 * q, -4.5, min(9 * g - 1.6, top(6.4 * q) - .5)); // the face: feet stop where the water begins to rise
    for (const [a, b] of [[6.4, 15], [15, 27], [27, 40], [40, 54]]) wallAt(a * q, b * q, -4.5, min(top(b * q) - .5, 14)); }
}
