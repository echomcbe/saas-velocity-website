// The small unrest of the ground, on top of the baked heights: turf mounds, stones half sunk in the earth, slabs, wind ripples, wheel ruts,
// ditches and verges beside the roads. relief() on the CPU and RELIEF_GLSL on the GPU read the same numbers, so feet stand on what is drawn.
import { clamp, lerp, smooth, rng, tileNoise } from '../util.js';
import * as Y from './layout.js';

const W = Y.WORLD, M = 1024, CELL = W / M, S = 512, IDS = Y.REGION_LIST.map((r) => r.id);
export const TILE = 64, TILE_N = S, TILE_LAYER = 16; // metres one tile covers, its texels, its place among the ground textures
/** Highest relief in metres that the map of strengths can hold: mounds, stones, slabs, ripples. */
export const TOP = [0.6, 0.8, 0.45, 0.4];
/** Strength in each region, metres. */
const FORCE = { goldgrass: [0.38, 0.58, 0, 0.05], cinderhorn: [0.20, 0.78, 0.30, 0], frostmantle: [0.32, 0.67, 0, 0.24], stormbreak: [0.40, 0.78, 0.05, 0], empire: [0.20, 0.67, 0.10, 0], elderwood: [0.46, 0.78, 0, 0], duskmoor: [0.50, 0.58, 0, 0], cogspire: [0.26, 0.78, 0.15, 0], bloomvale: [0.32, 0.51, 0, 0], mirefen: [0.50, 0.13, 0, 0], sunscar: [0.12, 0.67, 0.15, 0.26], lanternport: [0.26, 0.64, 0, 0], coral: [0.12, 0.19, 0, 0.20], hollowdeep: [0.26, 0.78, 0.10, 0], halo: [0.20, 0.61, 0.16, 0], deep: [0.2, 0.78, 0, 0], skyshards: [0, 0.00, 0, 0] };

/** Half the width that is walked bare. The old widths in layout.js stay the room that trees and houses keep free. */
export const roadHalf = (r) => (r.kind === 'paved' ? Math.min(r.w / 2, 2.7) : r.kind === 'board' ? r.w / 2 : Math.min(r.w / 2, 1.85));

/** One 64 m tile that repeats without a seam: r = turf mounds, g = stones, b = slabs with gaps, a = ripples. 0..255 */
let made = null;
export function reliefTile() {
  if (made) return made; const D = new Uint8Array(S * S * 4), r = rng(77);
  // noise on the whole tile at once: the lattice and the weights are made once for each octave
  const grid = (per, oct, g = 0.5) => { const out = new Float32Array(S * S); let a = 1, m = 0; for (let q = 0; q < oct; q++) { const L = new Float32Array(per * per), I0 = new Int32Array(S), I1 = new Int32Array(S), U = new Float32Array(S); for (let i = 0; i < L.length; i++) L[i] = r(); for (let i = 0; i < S; i++) { const x = (i * per) / S, k = x | 0, f = x - k; I0[i] = k; I1[i] = (k + 1) % per; U[i] = f * f * (3 - 2 * f); }
    for (let j = 0; j < S; j++) { const a0 = I0[j] * per, a1 = I1[j] * per, v = U[j], row = j * S; for (let i = 0; i < S; i++) { const x0 = I0[i], x1 = I1[i], u = U[i], p = L[a0 + x0] + (L[a0 + x1] - L[a0 + x0]) * u, b = L[a1 + x0] + (L[a1 + x1] - L[a1 + x0]) * u; out[row + i] += a * (p + (b - p) * v); } } m += a; a *= g; per *= 2; } for (let i = 0; i < out.length; i++) out[i] /= m; return out; };
  const st = new Float32Array(S * S); // stones: rounded, sunk to different depths, a few big ones with small ones close by
  const stone = (cx, cz, R, h, e, a) => { const ca = Math.cos(a), sa = Math.sin(a), q = Math.ceil(R * 1.5); for (let j = -q; j <= q; j++) for (let i = -q; i <= q; i++) { const u = (i * ca + j * sa) / R, v = (j * ca - i * sa) / (R * e), d = Math.sqrt(u * u + v * v) + 0.16 * Math.sin(Math.atan2(v, u) * 3 + a * 5) * 0.8; if (d >= 1.25) continue; const y = h * (d < 1 ? Math.pow(1 - d * d, 0.48) : 0) + h * 0.16 * smooth(1.25, 0.85, d), k = ((cz + j + S * 4) % S) * S + ((cx + i + S * 4) % S); if (y > st[k]) st[k] = y; } };
  for (let q = 0; q < 13; q++) { const x = (r() * S) | 0, z = (r() * S) | 0, n = 2 + ((r() * 3) | 0), t = r() * 6.28; let far = 0; for (let i = 0; i < n; i++) { const R = (i ? 4 : 7.5) + 4.5 * r(), a = t + i * 1.9 + r() * 0.6; if (i) far = 9 + R * (0.7 + 0.5 * r()); const X = x + Math.cos(a) * far, Z = z + Math.sin(a) * far; stone(X | 0, Z | 0, R, i ? 0.4 + 0.35 * r() : 0.8 + 0.2 * r(), 0.6 + 0.3 * r(), r() * 3); for (let m = 0; m < 3; m++) { const b = r() * 6.28, d = R * (1.15 + 0.5 * r()), s = 2.4 + 2.4 * r(); stone((X + Math.cos(b) * d) | 0, (Z + Math.sin(b) * d) | 0, s, 0.10 + 0.03 * s, 0.7 + 0.3 * r(), r() * 3); } } } // groups: one big stone, others leaning to it, crumbs at the foot
  const gM = grid(21, 3, 0.45), gB = grid(9, 2), gX = grid(9, 2), gY = grid(9, 2), gS = grid(40, 2), gR = grid(5, 3), gW = grid(7, 2);
  const C = 26, cp = []; for (let q = 0; q < C * C; q++) cp.push([0.15 + 0.7 * r(), 0.15 + 0.7 * r(), r()]);
  for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) {
    const x = i / S, y = j / S, k = (j * S + i) * 4, n0 = j * S + i, wx = x + 0.012 * (gX[n0] - 0.5), wy = y + 0.012 * (gY[n0] - 0.5);
    const m = gM[n0], b = gB[n0]; D[k] = 255 * clamp(0.5 + (m - 0.5) * 1.35 + (b - 0.5) * 0.7);
    D[k + 1] = 255 * clamp(st[j * S + i]);
    let d1 = 9, d2 = 9, id = 0; const gx = wx * C, gy = wy * C, cx = Math.floor(gx), cy = Math.floor(gy); for (let v = -1; v < 2; v++) for (let u = -1; u < 2; u++) { const n = (((cy + v) % C + C) % C) * C + (((cx + u) % C + C) % C), c = cp[n], ex = cx + u + c[0] - gx, ey = cy + v + c[1] - gy, d = Math.sqrt(ex * ex + ey * ey); if (d < d1) { d2 = d1; d1 = d; id = c[2]; } else if (d < d2) d2 = d; }
    D[k + 2] = 255 * clamp(smooth(0.02, 0.24, d2 - d1) * (0.42 + 0.5 * id) + (gS[n0] - 0.5) * 0.16);
    const t = (y * 26 + x * 5 + (gR[n0] - 0.5) * 3.6), g = t - Math.floor(t), s = g < 0.64 ? smooth(0, 0.64, g) : smooth(1, 0.64, g); D[k + 3] = 255 * clamp(s * (0.45 + 0.75 * gW[n0]));
  }
  return (made = D);
}

/** Adds the map of strengths and the lines of the roads to the land. `calm`: 0 = level ground that people built on .. 255 = open country. */
export function makeRelief(land, calm) {
  const A = new Uint8Array(M * M * 4), F = FORCE, N = land.N, H = land.H, cell = land.cell, id = land.id; const amp = IDS.map((k) => (F[k] || [0, 0, 0, 0]).map((v, i) => (v / TOP[i]) * 255));
  for (let j = 0; j < M; j++) for (let i = 0; i < M; i++) {
    const o = j * M + i, c = (calm ? calm[o] : 255) / 255; if (c < 0.004) continue; const h2 = (j * 2 + 1) * N + i * 2 + 1, h = H[h2]; if (h < 0.5 && h > -0.8) continue; if (i < 1 || j < 1 || i > M - 2 || j > M - 2) continue;
    const sx = (H[h2 + 1] - H[h2 - 2]) / (3 * cell), sz = (H[h2 + N] - H[h2 - 2 * N]) / (3 * cell), s = Math.sqrt(sx * sx + sz * sz), p = amp[id[o * 3]], q = amp[id[o * 3 + 1]], t = Math.min(1, id[o * 3 + 2] / 127), sh = h > 0 ? smooth(0.6, 2, h) : smooth(-0.8, -2.5, h) * 0.6, snow = land.c1[o * 4 + 1] / 255, heat = land.c2[o * 4 + 1] / 255, bare = land.c1[o * 4 + 3] / 255, wet = land.c1[o * 4 + 2] / 255, e = c * sh;
    A[o * 4] = lerp(p[0], q[0], t) * e * smooth(1.0, 0.45, s) * (1 - 0.8 * smooth(0.8, 1, wet)); A[o * 4 + 1] = lerp(p[1], q[1], t) * e * smooth(1.1, 0.6, s) * (1 - 0.5 * snow) * (1 - 0.8 * smooth(0.6, 1, wet)); A[o * 4 + 2] = lerp(p[2], q[2], t) * e * smooth(0.8, 0.4, s) * clamp(0.25 + 1.2 * Math.max(heat, bare)); A[o * 4 + 3] = lerp(p[3], q[3], t) * e * smooth(0.55, 0.28, s) * (IDS[id[o * 3]] === 'frostmantle' ? snow : 1) * (1 - 0.8 * heat);
  }
  land.relA = A; land.relA0 = null; land.relT = reliefTile();
  // roads: from every cell the way to the nearest line. x = distance * 256, y and z = direction, w = half width * 8 * 256 + strength of ruts and verges
  const R = new Int16Array(M * M * 4), best = new Float32Array(M * M).fill(44); for (const r of Y.ROADS) { const n = r.cave < 0 ? r.pts.length - 1 : r.cave, hw = roadHalf(r); for (let q = 0; q < n; q++) { const [ax, az] = r.pts[q], [bx, bz] = r.pts[q + 1], dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz || 1, L = Math.sqrt(l2), m = 46; for (let j = Math.max(0, ((Math.min(az, bz) - m + W / 2) / CELL) | 0); j <= Math.min(M - 1, (Math.max(az, bz) + m + W / 2) / CELL); j++) for (let i = Math.max(0, ((Math.min(ax, bx) - m + W / 2) / CELL) | 0); i <= Math.min(M - 1, (Math.max(ax, bx) + m + W / 2) / CELL); i++) { const x = (i + 0.5) * CELL - W / 2 - ax, z = (j + 0.5) * CELL - W / 2 - az, t = clamp((x * dx + z * dz) / l2), px = x - dx * t, pz = z - dz * t, d = Math.hypot(px, pz), k = j * M + i; if (d - hw >= best[k]) continue; best[k] = d - hw; const end = (t === 0 && q === 0) || (t === 1 && q === n - 1); let nx = -dz / L, nz = dx / L, s = x * nx + z * nz; if (end && d > 0.5) { nx = px / d; nz = pz / d; s = d; } R[k * 4] = clamp(s, -127, 127) * 256; R[k * 4 + 1] = nx * 32767; R[k * 4 + 2] = nz * 32767; R[k * 4 + 3] = Math.round(hw * 8) * 256 + (calm ? calm[k] : 255); } } }
  land.relR = R;
}
const ro = { d: 99, hw: 0, k: 0 }, HM = W / 2 - CELL / 2;
/** Metres from the edge of the nearest road (negative on it), its half width and how rough it may be. */
export function roadLine(land, x, z, o = ro) {
  const R = land.relR; let u = (x / W + 0.5) * M - 0.5, v = (z / W + 0.5) * M - 0.5; u = u < 0 ? 0 : u > M - 1.01 ? M - 1.01 : u; v = v < 0 ? 0 : v > M - 1.01 ? M - 1.01 : v; const i = u | 0, j = v | 0, p = u - i, q = v - j; let ws = 0, d = 0, h = 0, c = 0;
  for (let n = 0; n < 4; n++) { const a = n & 1, b = n >> 1, k = ((j + b) * M + i + a) * 4, w4 = R[k + 3]; if (w4 === 0) continue; let e = R[k] / 256 + (R[k + 1] * (x - (i + a) * CELL + HM) + R[k + 2] * (z - (j + b) * CELL + HM)) / 32767; if (e < 0) e = -e; const g = (a ? p : 1 - p) * (b ? q : 1 - q) * Math.exp(-0.4 * e) + 1e-7; ws += g; d += g * e; h += g * (w4 >> 8); c += g * (w4 & 255); }
  if (ws === 0) { o.d = 99; o.hw = 0; o.k = 0; return o; } o.hw = h / ws / 8; o.d = d / ws - o.hw; o.k = c / ws / 255; return o;
}
const bump = (x, c, w) => { const t = Math.abs(x - c) / w; return t >= 1 ? 0 : (1 - t * t) * (1 - t * t); };
/** Height of the small unrest here, metres. Called very often, so it is written out without loops. */
export function relief(land, x, z) {
  const A = land.relA, R = land.relR; let u = (x / W + 0.5) * M - 0.5, v = (z / W + 0.5) * M - 0.5; u = u < 0 ? 0 : u > M - 1.01 ? M - 1.01 : u; v = v < 0 ? 0 : v > M - 1.01 ? M - 1.01 : v; const i = u | 0, j = v | 0, p = u - i, q = v - j, k = (j * M + i) * 4, m = k + M * 4, w0 = (1 - p) * (1 - q), w1 = p * (1 - q), w2 = (1 - p) * q, w3 = p * q;
  const o0 = A[k] * w0 + A[k + 4] * w1 + A[m] * w2 + A[m + 4] * w3, o1 = A[k + 1] * w0 + A[k + 5] * w1 + A[m + 1] * w2 + A[m + 5] * w3, o2 = A[k + 2] * w0 + A[k + 6] * w1 + A[m + 2] * w2 + A[m + 6] * w3, o3 = A[k + 3] * w0 + A[k + 7] * w1 + A[m + 3] * w2 + A[m + 7] * w3; const near = (R[k + 3] | R[k + 7] | R[m + 3] | R[m + 7]) !== 0; if (!near && o0 + o1 + o2 + o3 === 0) return 0;
  const T = land.relT; let a = (x / TILE) * S - 0.5, b = (z / TILE) * S - 0.5, I = Math.floor(a), J = Math.floor(b), f = a - I, g = b - J, y0 = (J & (S - 1)) * S, y1 = ((J + 1) & (S - 1)) * S, x0 = I & (S - 1), x1 = (I + 1) & (S - 1); const a0 = (y0 + x0) * 4, a1 = (y0 + x1) * 4, a2 = (y1 + x0) * 4, a3 = (y1 + x1) * 4, g0 = (1 - f) * (1 - g) / 255, g1 = f * (1 - g) / 255, g2 = (1 - f) * g / 255, g3 = f * g / 255, t0 = T[a0] * g0 + T[a1] * g1 + T[a2] * g2 + T[a3] * g3;
  a = ((x * 0.8 + z * 0.6) / 211) * S - 0.5; b = ((z * 0.8 - x * 0.6) / 211) * S - 0.5; I = Math.floor(a); J = Math.floor(b); f = a - I; g = b - J; y0 = (J & (S - 1)) * S; y1 = ((J + 1) & (S - 1)) * S; x0 = I & (S - 1); x1 = (I + 1) & (S - 1); const big = ((T[(y0 + x0) * 4] * (1 - f) + T[(y0 + x1) * 4] * f) * (1 - g) + (T[(y1 + x0) * 4] * (1 - f) + T[(y1 + x1) * 4] * f) * g) / 255;
  let y = o0 * K0 * ((t0 - 0.5) * 0.9 + (big - 0.5) * 1.5); let st = 0; if (o1 > 0) st = o1 * K1 * (T[a0 + 1] * g0 + T[a1 + 1] * g1 + T[a2 + 1] * g2 + T[a3 + 1] * g3) * smooth(0.51, 0.63, big); if (o2 > 0) y += o2 * K2 * (T[a0 + 2] * g0 + T[a1 + 2] * g1 + T[a2 + 2] * g2 + T[a3 + 2] * g3 - 0.4); if (o3 > 0) y += o3 * K3 * (T[a0 + 3] * g0 + T[a1 + 3] * g1 + T[a2 + 3] * g2 + T[a3 + 3] * g3 - 0.4);
  if (near) { const o = roadLine(land, x, z); if (o.d < 9) { y = y * smooth(0.4, 3.2, o.d) + road(o, t0, big); st *= smooth(-0.5, 0.9, o.d + (t0 - 0.5) * 1.3); } } return y + st;
}
/** The large mounds, 0..1: they also say where stones stand in groups. */
function bigAt(land, x, z) { const T = land.relT, a = Math.floor(((x * 0.8 + z * 0.6) / 211) * S) & (S - 1), b = Math.floor(((z * 0.8 - x * 0.6) / 211) * S) & (S - 1); return T[(b * S + a) * 4] / 255; }
/** Grass in the middle strip of a dirt road: 0 = none .. 1 = a green stretch. The ground picture uses the same numbers. */
export function midGrass(land, x, z) { const o = roadLine(land, x, z); if (o.k < 0.5 || o.d + o.hw > 0.6) return 0; const T = land.relT, t = T[((Math.floor((z / TILE) * S) & (S - 1)) * S + (Math.floor((x / TILE) * S) & (S - 1))) * 4] / 255; return smooth(0.35, 0.47, bigAt(land, x, z) + (t - 0.5) * 0.4) * smooth(0.6, 0.2, o.d + o.hw); }
/** How much of a half-sunk stone lies here: 0 = none, 1 = the top of a big one. */
export function stoneAt(land, x, z) {
  const A = land.relA, i = clamp(((x / W + 0.5) * M) | 0, 0, M - 1), j = clamp(((z / W + 0.5) * M) | 0, 0, M - 1), a = A[(j * M + i) * 4 + 1] / 255; if (a < 0.02) return 0;
  const T = land.relT, k = (((Math.floor((z / TILE) * S)) & (S - 1)) * S + (Math.floor((x / TILE) * S) & (S - 1))) * 4 + 1; return T[k] / 255 * smooth(0.02, 0.12, a) * smooth(0.51, 0.63, bigAt(land, x, z)) * smooth(-0.5, 0.9, roadLine(land, x, z).d);
}
const K0 = TOP[0] / 255, K1 = TOP[1] / 255, K2 = TOP[2] / 255, K3 = TOP[3] / 255;
const road = (o, t, big) => { if (o.d > 9 || o.k < 0.01) return 0; const a = o.d + o.hw, d = o.d + (t - 0.5) * 1.3, r = a / Math.max(o.hw, 0.5); return o.k * (0.06 * Math.max(0, 1 - r * r) - 0.05 * bump(a, 0.68 + 0.3 * t, 0.36 + 0.22 * big) * (0.1 + 1.5 * t) + 0.17 * smooth(-0.35, 0.5, d) * smooth(8, 3.5, d) - 0.30 * bump(d, 2.1, 1.25) * smooth(0.36, 0.6, big) + 0.20 * bump(d, 4.0, 1.7) * smooth(0.3, 0.55, big)); };

/** Nothing may stick through a floor the player has levelled. Called for the changed square after land.setPatch. */
export function levelRelief(land, patches, x0, x1, z0, z1) {
  land.relA0 ||= land.relA.slice(); land.relR0 ||= land.relR.slice(); const c = (v) => clamp(Math.floor((v + W / 2) / CELL), 0, M - 1), a = c(x0) & ~1, b = c(x1), e = c(z0), f = c(z1);
  for (let j = e; j <= f; j++) for (let i = a; i <= b; i++) { let m = 1; for (const p of patches) m *= smooth(3, 13, Math.hypot((i + 0.5) * CELL - W / 2 - p.x, (j + 0.5) * CELL - W / 2 - p.z) - p.r - 4); const k = (j * M + i) * 4; for (let q = 0; q < 4; q++) land.relA[k + q] = land.relA0[k + q] * m; const w = land.relR0[k + 3]; land.relR[k + 3] = w ? (w & ~255) + (((w & 255) * m) | 0) : 0; }
  return { i0: a, i1: b, j0: e, j1: f };
}

export const RELIEF_GLSL = /* glsl */`
#ifndef RW_RELIEF
#define RW_RELIEF
uniform mediump sampler2DArray uLand; uniform highp isampler2D uRelR; /* uLand: 0 1 2 colours of ground, second ground and rock, 3 4 the two ground maps, 5 strength of the relief, 6 regions */
ivec4 rR[4]; vec4 rA; vec2 rF; ivec2 rI; bool rNear;
/* reads the strengths and road lines round a point once; reliefAt may then be asked for several points close by */
void reliefOpen(vec2 xz){ rA=textureLod(uLand,vec3(wuv(xz),5.),0.)*vec4(${TOP.map((v) => v.toFixed(3)).join(',')}); vec2 q=clamp(wuv(xz)*1024.-.5,0.,1022.99); rI=ivec2(q); rF=q-vec2(rI); for(int k=0;k<4;k++) rR[k]=texelFetch(uRelR,rI+ivec2(k&1,k>>1),0); rNear=(rR[0].a|rR[1].a|rR[2].a|rR[3].a)!=0; }
/* x = metres from the edge of the road, y = half its width, z = roughness allowed */
vec3 roadLine(vec2 xz){ if(!rNear) return vec3(99.,0.,0.); vec4 s=vec4(0.); for(int k=0;k<4;k++){ ivec4 t=rR[k]; if(t.a==0) continue; vec2 c=(vec2(rI+ivec2(k&1,k>>1))+.5)*${CELL.toFixed(1)}-uWorld*.5; float d=abs(float(t.r)/256.+dot(vec2(t.gb),xz-c)/32767.); vec2 w=mix(1.-rF,rF,vec2(float(k&1),float(k>>1))); float g=w.x*w.y*exp(-.4*d)+1e-7; s+=vec4(d,float(t.a>>8)*.125,float(t.a&255)/255.,1.)*g; } if(s.w<=0.) return vec3(99.,0.,0.); s/=s.w; return vec3(s.x-s.y,s.y,s.z); }
float rBump(float x,float c,float w){ float t=min(abs(x-c)/w,1.); t=1.-t*t; return t*t; }
float roadRise(vec3 r,float t,float big){ if(r.x>9.||r.z<.01) return 0.; float a=r.x+r.y,d=r.x+(t-.5)*1.3,q=a/max(r.y,.5); return r.z*(.06*max(0.,1.-q*q)-.05*rBump(a,.68+.3*t,.36+.22*big)*(.1+1.5*t)+.17*smoothstep(-.35,.5,d)*smoothstep(8.,3.5,d)-.30*rBump(d,2.1,1.25)*smoothstep(.36,.6,big)+.20*rBump(d,4.,1.7)*smoothstep(.3,.55,big)); }
/* stones stand in groups, with open turf between them */
float stoneG(float big){ return smoothstep(.51,.63,big); }
float reliefMix(vec4 t,float big,vec3 r){ float s=rA.y*t.g*stoneG(big),y=rA.x*((t.r-.5)*.9+(big-.5)*1.5)+rA.z*(t.b-.4)+rA.w*(t.a-.4); if(rNear){ y=y*smoothstep(.4,3.2,r.x)+roadRise(r,t.r,big); s*=smoothstep(-.5,.9,r.x+(t.r-.5)*1.3); } return y+s; }
vec2 reliefB(vec2 p){ return vec2(p.x*.8+p.y*.6,p.y*.8-p.x*.6)/211.; }
#endif
`;
