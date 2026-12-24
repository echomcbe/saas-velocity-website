// Paints the seventeen tileable ground textures (grass, rock, sand, snow, ..) stroke by stroke, so nothing has to be downloaded.
// Each texel: tone, height, normal x, normal y.
import * as THREE from 'three';
import { rng, clamp, smooth, lerp, nextFrame, tileNoise } from '../util.js';
import { reliefTile, TILE_N } from './relief.js';

export async function paintGround(S, progress) {
  const NL = 16, k = S / 512, data = new Uint8Array(S * S * 4 * (NL + 1)), H = new Float32Array(S * S), T = new Float32Array(S * S);
  let r; const wrap = (v) => ((v % S) + S) % S;
  const nz = new Map(), noiseMap = (per, o, oct = 4, g = 0.5) => { const key = per + '|' + o + '|' + oct + '|' + g; if (nz.has(key)) return nz.get(key); const a = new Float32Array(S * S), q = 64; // built coarse to fine from small lattices
    let amp = 1, sum = 0, p = per; for (let c = 0; c < oct; c++) { const L = new Float32Array(p * p); for (let i = 0; i < p * p; i++) L[i] = tileNoise((i % p) + o * 13.1 + 0.5, ((i / p) | 0) + c * 7.7 + 0.5, 251); const st = p / S; for (let j = 0; j < S; j++) { const y = j * st, y0 = y | 0, fy = y - y0, v = fy * fy * (3 - 2 * fy), a0 = (y0 % p) * p, a1 = ((y0 + 1) % p) * p; for (let i = 0; i < S; i++) { const x = i * st, x0 = x | 0, fx = x - x0, u = fx * fx * (3 - 2 * fx), x1 = (x0 + 1) % p; a[j * S + i] += amp * ((L[a0 + x0] * (1 - u) + L[a0 + x1] * u) * (1 - v) + (L[a1 + x0] * (1 - u) + L[a1 + x1] * u) * v); } } sum += amp; amp *= g; p = Math.min(p * 2, S / 2); }
    for (let i = 0; i < S * S; i++) a[i] /= sum; void q; nz.set(key, a); return a; };
  const base = (h, t) => { H.fill(h); T.fill(t); };
  const add = (per, o, oct, ah, at, g) => { const n = noiseMap(per, o, oct, g); for (let i = 0; i < S * S; i++) { H[i] += (n[i] - 0.5) * ah; T[i] += (n[i] - 0.5) * at; } };
  const blade = (x, y, a, len, w, bend, h, t) => { len *= k; w = Math.max(0.7, w * k); const n = Math.ceil(len); for (let s = 0; s < n; s++) { const u = s / n, an = a + bend * u, ww = w * (1 - u * u * 0.85); x += Math.cos(an); y += Math.sin(an); const R = Math.ceil(ww); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const d = Math.abs(-Math.sin(an) * i + Math.cos(an) * j); if (d > ww || Math.hypot(i, j) > ww + 0.5) continue; const q = wrap((y + j) | 0) * S + wrap((x + i) | 0), hh = h * (0.35 + 0.65 * u) + (1 - d / ww) * 0.12; if (hh > H[q]) { H[q] = hh; T[q] = t * (0.72 + 0.42 * u) + (1 - d / ww) * 0.05; } } } };
  const pebble = (x, y, rx, ry, a, h, t, flat = 1) => { rx *= k; ry *= k; const R = Math.ceil(Math.max(rx, ry)), c = Math.cos(a), s = Math.sin(a); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const u = (i * c + j * s) / rx, v = (-i * s + j * c) / ry, d = u * u + v * v; if (d >= 1) continue; const q = wrap((y + j) | 0) * S + wrap((x + i) | 0), hh = h * Math.pow(1 - d, 0.5 / flat); if (hh > H[q]) { H[q] = hh; T[q] = t * (0.8 + 0.25 * Math.sqrt(1 - d)); } } };
  const cells = (n, seed, jit = 0.9) => { const q = rng(seed), p = []; for (let i = 0; i < n * n; i++) p.push([0.5 + (q() - 0.5) * jit, 0.5 + (q() - 0.5) * jit, q(), q() * 2 - 1, q() * 2 - 1]); return (i, j, o) => { const x = i / S * n, y = j / S * n, cx = x | 0, cy = y | 0; let f1 = 9, f2 = 9; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const c = p[((cy + b + n) % n) * n + ((cx + a + n) % n)], dx = cx + a + c[0] - x, dy = cy + b + c[1] - y, d = dx * dx + dy * dy; if (d < f1) { f2 = f1; f1 = d; o.c = c; o.dx = dx; o.dy = dy; } else if (d < f2) f2 = d; } o.f1 = Math.sqrt(f1); o.f2 = Math.sqrt(f2); o.e = o.f2 - o.f1; return o; }; };
  const each = (f) => { for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) f(j * S + i, i, j); }, o = {}, warp = (per, sd, amp) => { const a = noiseMap(per, sd, 3), b = noiseMap(per, sd + 5, 3); return (q, i, j) => [i + (a[q] - 0.5) * amp * S, j + (b[q] - 0.5) * amp * S]; };
  const R = (a, b) => a + (b - a) * r();
  const P = [
    // 0 grass
    [1.5, () => { base(0.1, 0.3); add(6, 1, 4, 0.1, 0.2); for (let i = 0; i < 5200; i++) blade(r() * S, r() * S, r() * 6.283, R(16, 40), R(1.1, 2.3), R(-0.9, 0.9), R(0.3, 0.8), R(0.36, 0.8)); }],
    // 1 straw
    [1.3, () => { base(0.1, 0.34); add(6, 2, 4, 0.1, 0.16); for (let i = 0; i < 4600; i++) blade(r() * S, r() * S, R(-0.7, 0.7) + (r() < 0.5 ? 3.14 : 0), R(24, 64), R(0.9, 1.7), R(-0.5, 0.5), R(0.3, 0.78), R(0.4, 0.82)); }],
    // 2 fallen leaves and twigs
    [1.4, () => { base(0.12, 0.26); add(8, 3, 4, 0.12, 0.2); for (let i = 0; i < 1500; i++) { const x = r() * S, y = r() * S, a = r() * 6.283, l = R(8, 17); pebble(x, y, l, l * R(0.36, 0.55), a, R(0.25, 0.6), R(0.3, 0.86), 3); blade(x - Math.cos(a) * l * 0.8 * k, y - Math.sin(a) * l * 0.8 * k, a, l * 1.7, 0.8, 0, 0.66, 0.42); } for (let i = 0; i < 120; i++) blade(r() * S, r() * S, r() * 6.283, R(30, 80), R(1.6, 2.8), R(-0.5, 0.5), 0.72, R(0.3, 0.5)); }],
    // 3 soil
    [1.3, () => { base(0.34, 0.5); add(5, 4, 6, 0.5, 0.34, 0.6); for (let i = 0; i < 800; i++) { const q = R(1.4, 5); pebble(r() * S, r() * S, q, q * R(0.6, 1), r() * 3, R(0.4, 0.62), R(0.4, 0.8)); } }],
    // 4 gravel
    [1.6, () => { base(0.1, 0.32); add(16, 5, 3, 0.1, 0.12); for (let i = 0; i < 2600; i++) { const q = 3 + 11 * r() ** 2.6; pebble(r() * S, r() * S, q, q * R(0.6, 1), r() * 3.14, R(0.2, 0.4) + q * 0.03, R(0.38, 0.86), 1.6); } }],
    // 5 weathered rock: slanting ribs broken into ledges, open grain, no closed outlines
    [2.0, () => {
      const w = warp(3, 6, 0.30), w2 = warp(8, 26, 0.09), n = noiseMap(6, 7, 7, 0.60), big = noiseMap(3, 27, 5, 0.5), rib = noiseMap(7, 28, 5, 0.52), rib2 = noiseMap(17, 29, 4, 0.55), at = (a, x, y) => { const i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j, i0 = wrap(i), i1 = wrap(i + 1), j0 = wrap(j) * S, j1 = wrap(j + 1) * S; return (a[j0 + i0] * (1 - u) + a[j0 + i1] * u) * (1 - v) + (a[j1 + i0] * (1 - u) + a[j1 + i1] * u) * v; };
      each((q, i, j) => {
        let [x, y] = w(q, i, j); const s1 = at(rib, x + j, y * 2) , r1 = 1 - Math.abs(s1 - 0.5) * 3.4; // ribs lean to one side: x + y stays seamless
        [x, y] = w2(q, x, y); const s2 = at(rib2, x + 2 * j, y * 3), r2 = 1 - Math.abs(s2 - 0.5) * 3.2;
        const v = (y / S * 9 + (i / S) * 2 + big[q] * 5.0), f = v - Math.floor(v), step = f < 0.82 ? f / 0.82 : (1 - f) / 0.18, ledge = smooth(0.42, 0.62, big[q]); // ledges only here and there
        const h = 0.40 + 0.30 * Math.max(0, r1) + 0.13 * Math.max(0, r2) + (big[q] - 0.5) * 0.55 + 0.15 * step * ledge + (n[q] - 0.5) * 0.50; H[q] = h;
        T[q] = 0.45 + (h - 0.62) * 0.42 + (n[q] - 0.5) * 0.50 - smooth(0.2, 0, step) * ledge * 0.10 + (big[q] - 0.5) * 0.14;
      });
    }],
    // 6 layered rock, y is up
    [1.6, () => { const n = noiseMap(3, 8, 5), m = noiseMap(16, 9, 5, 0.6), c = cells(9, 13), rows = 13, q0 = rng(5), tone = [...Array(rows)].map(() => [q0(), q0(), q0()]); each((q, i, j) => { const y = j / S; let v = (y + 0.045 * Math.sin(y * 12.566 + 1) + 0.022 * Math.sin(y * 31.416 + 2)) * rows + (n[q] - 0.5) * 1.8; const b = Math.floor(v), f = v - b, t = tone[((b % rows) + rows) % rows]; c(wrap(i * 1), wrap(j + t[1] * S), o); const lip = smooth(0, 0.16 + t[2] * 0.2, f) * smooth(1.02, 0.86, f), e = smooth(0, 0.05, o.e); H[q] = (0.34 + t[0] * 0.5) * (0.5 + 0.5 * lip) * (0.86 + 0.14 * e) + (m[q] - 0.5) * 0.3; T[q] = 0.36 + t[1] * 0.3 + (m[q] - 0.5) * 0.4 - (1 - lip) * 0.2 - (1 - e) * 0.05; }); }],
    // 7 sand with ripples
    [0.8, () => { const n = noiseMap(3, 10, 4), m = noiseMap(128, 11, 2); each((q, i, j) => { const a = (j / S * 15 + i / S * 2 + (n[q] - 0.5) * 3.4) * 6.283, s = Math.sin(a) * 0.5 + 0.5; H[q] = 0.3 + 0.36 * Math.pow(s, 1.5) * (0.4 + n[q]) + (m[q] - 0.5) * 0.05; T[q] = 0.5 + 0.1 * (s - 0.5) + (n[q] - 0.5) * 0.16 + (m[q] - 0.5) * 0.24; }); }],
    // 8 snow, packed by the wind: low steps with one sharp edge, long in the wind, smooth drifts between them
    [0.75, () => { const n = noiseMap(3, 12, 5, 0.5), m = noiseMap(256, 13, 1), w = noiseMap(4, 36, 4, 0.5), pt = noiseMap(3, 37, 4, 0.55), fi = noiseMap(32, 38, 3, 0.6); each((q, i, j) => { const v = j / S * 6 + i / S + (w[q] - 0.5) * 6.5 + (fi[q] - 0.5) * 0.55, f = v - Math.floor(v), st = f < 0.86 ? f / 0.86 : (1 - f) / 0.14, on = smooth(0.46, 0.60, pt[q]), lip = smooth(0.70, 0.86, f) * smooth(1, 0.9, f) * on; H[q] = 0.30 + 0.34 * n[q] + 0.26 * st * st * on + (fi[q] - 0.5) * 0.10 + (m[q] - 0.5) * 0.05; T[q] = 0.50 + (n[q] - 0.5) * 0.10 + 0.10 * lip - 0.10 * smooth(0.95, 1, f) * on + (m[q] > 0.93 ? 0.36 : 0); }); }],
    // 9 cooled lava
    [2.2, () => { const c = cells(5, 14), n = noiseMap(6, 14, 6, 0.58), fl = noiseMap(3, 31, 4, 0.5), gone = noiseMap(5, 34, 4, 0.5), w = warp(4, 15, 0.24); // cracks open and close, so they never join into a honeycomb
      each((q, i, j) => { const [x, y] = w(q, i, j); c(wrap(x), wrap(y), o); const m = smooth(0.35, 0.62, fl[q]), e = lerp(smooth(0, 0.05 + 0.13 * m, o.e), 1, smooth(0.47, 0.60, gone[q])), v = j / S * 14 + i / S * 3 + fl[q] * 13, f = v - Math.floor(v), rope = Math.pow(Math.sin(f * 3.1416), 0.7) * (1 - m * 0.75); H[q] = 0.24 + e * (0.22 + 0.10 * (o.c[2] - 0.5)) + 0.17 * rope + (n[q] - 0.5) * 0.52; T[q] = 0.42 + (n[q] - 0.5) * 0.56 + 0.10 * (rope - 0.5) - (1 - e) * 0.20; }); }],
    // 10 dry ground: flat plates, the cracks between them go DOWN, dark and thin, wide at the corners, and many of them die away; finer cracks inside some plates
    [1.0, () => { const c = cells(6, 16, 0.92), c2 = cells(17, 39, 0.92), n = noiseMap(12, 16, 5), w = warp(6, 17, 0.10), w2 = warp(24, 40, 0.018), gone = noiseMap(5, 41, 4, 0.5), fine = noiseMap(4, 42, 3, 0.5); each((q, i, j) => { let [x, y] = w(q, i, j); const [u, v] = w2(q, i, j); x += u - i; y += v - j; c(wrap(x), wrap(y), o); const a = smooth(0.62, 0.44, gone[q]), wd = 0.016 + 0.030 * a, d1 = smooth(wd, wd * 0.35, o.e) * smooth(0.02, 0.35, a), tone = o.c[2], curl = smooth(0.34, 0.05, o.e) * a; c2(wrap(x), wrap(y), o); const d2 = smooth(0.034, 0.012, o.e) * smooth(0.52, 0.66, fine[q]) * a * 0.6, d = Math.max(d1, d2); H[q] = 0.62 - 0.06 * curl - 0.55 * d + (n[q] - 0.5) * 0.12; T[q] = 0.55 + (tone - 0.5) * 0.10 * a + (n[q] - 0.5) * 0.26 - 0.50 * d - 0.05 * curl; }); }],
    // 11 cobbles
    [1.35, () => { // set by hand: no two stones alike, rounded, sunk to different depths, sand between them
      const c = cells(12, 18, 0.66), n = noiseMap(16, 18, 5, 0.6), m = noiseMap(4, 32, 4), w = warp(12, 33, 0.03); each((q, i, j) => { const [x, y] = w(q, i, j); c(wrap(x), wrap(y), o); const e = clamp((o.e - 0.03) / 0.52), dome = 1 - (1 - e) * (1 - e), top = 0.27 + 0.13 * o.c[2] + (m[q] - 0.5) * 0.34 + 0.24 * dome + 0.07 * (o.dx * o.c[3] + o.dy * o.c[4]), sand = 0.375 + (n[q] - 0.5) * 0.10, on = smooth(-0.02, 0.06, top - sand); H[q] = Math.max(top, sand) + (n[q] - 0.5) * 0.12; T[q] = (0.44 + (o.c[2] - 0.5) * 0.34 + o.c[3] * 0.08 + dome * 0.08 + (n[q] - 0.5) * 0.36) * on + (0.33 + (n[q] - 0.5) * 0.3) * (1 - on); }); }],
    // 12 ash and cinders
    [2.0, () => { base(0.4, 0.46); add(5, 20, 7, 0.9, 0.34, 0.62); for (let i = 0; i < 900; i++) { const q = 1.5 + 6 * r() ** 3; pebble(r() * S, r() * S, q, q * R(0.6, 1), r() * 3, R(0.42, 0.6), R(0.24, 0.62), 1.3); } }],
    // 13 moss and heather
    [1.6, () => { base(0.12, 0.3); add(6, 21, 4, 0.2, 0.2); for (let i = 0; i < 1500; i++) { const q = R(5, 15); pebble(r() * S, r() * S, q, q * R(0.7, 1), r() * 3, R(0.3, 0.6), R(0.36, 0.66)); } for (let i = 0; i < 3600; i++) blade(r() * S, r() * S, r() * 6.283, R(6, 14), R(0.9, 1.6), R(-1, 1), R(0.45, 0.85), R(0.42, 0.86)); }],
    // 14 big flat stones
    [1.3, () => { const c = cells(6, 22, 0.95), n = noiseMap(8, 23, 6, 0.55), w = warp(5, 24, 0.13); each((q, i, j) => { const [x, y] = w(q, i, j); c(wrap(x), wrap(y), o); const e = smooth(0.02, 0.11, o.e); H[q] = e * (0.52 + 0.16 * (o.c[2] - 0.5) + 0.1 * (o.dx * o.c[3] + o.dy * o.c[4])) + (n[q] - 0.5) * 0.2; T[q] = 0.52 + (o.c[2] - 0.5) * 0.2 + (n[q] - 0.5) * 0.34 - (1 - e) * 0.28; }); }],
    // 15 mud
    [0.9, () => { base(0.4, 0.48); add(4, 25, 5, 0.6, 0.26, 0.5); each((q) => { if (H[q] < 0.34) { H[q] = 0.34 - (0.34 - H[q]) * 0.1; T[q] -= 0.08; } }); for (let i = 0; i < 260; i++) { const q = R(2, 7); pebble(r() * S, r() * S, q, q * 0.7, r() * 3, R(0.4, 0.5), R(0.36, 0.6)); } }],
  ];
  for (let l = 0; l < NL; l++) {
    r = rng(100 + l * 7); const [str, f] = P[l]; f(); let m = 0; for (let i = 0; i < S * S; i++) m += T[i]; m = 0.5 - m / (S * S); const of = l * S * S * 4;
    for (let j = 0; j < S; j++) { const u = ((j + S - 1) % S) * S, d = ((j + 1) % S) * S; for (let i = 0; i < S; i++) { const q = j * S + i, w = j * S + ((i + S - 1) % S), e = j * S + ((i + 1) % S), h = H[q], dx = (H[w] - H[e]) * str * 9 * k, dy = (H[u + i] - H[d + i]) * str * 9 * k, n = 1 / Math.sqrt(dx * dx + dy * dy + 1), cav = clamp(1 - Math.max(0, (H[w] + H[e] + H[u + i] + H[d + i]) / 4 - h) * 5, 0.4, 1), p = of + q * 4; data[p] = clamp((T[q] + m) * cav) * 255; data[p + 1] = clamp(h) * 255; data[p + 2] = (dx * n * 0.5 + 0.5) * 255; data[p + 3] = (dy * n * 0.5 + 0.5) * 255; } }
    if (nz.size > 12) nz.clear(); if (l % 3 === 2) { progress?.(l / NL); await nextFrame(); }
  }
  { // 16 the small unrest of the ground (relief.js): the same numbers the feet use
    const R = reliefTile(), q = TILE_N / S, of = NL * S * S * 4; for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) for (let c = 0; c < 4; c++) { let v = 0; for (let b = 0; b < q; b++) for (let a = 0; a < q; a++) v += R[((j * q + b) * TILE_N + i * q + a) * 4 + c]; data[of + (j * S + i) * 4 + c] = v / (q * q); } }
  const t = new THREE.DataArrayTexture(data, S, S, NL + 1); Object.assign(t, { format: THREE.RGBAFormat, type: THREE.UnsignedByteType, wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping, magFilter: THREE.LinearFilter, minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true, needsUpdate: true }); t.onUpdate = () => { t.source.data.data = null; t.onUpdate = null; };
  return t;
}
/** The all-purpose tiling noise: r soft clouds, g finer clouds, b cells, a fine grain. */
export function paintNoise(T = 256) {
  const nd = new Uint8Array(T * T * 4), tf = (x, y, per, o, oct) => { let s = 0, a = 0.5, m = 0; for (let q = 0; q < oct; q++) { s += a * tileNoise(x * per + o, y * per + o, per); m += a; a *= 0.55; per *= 2; } return s / m; };
  const cells = 12, wp = []; for (let q = 0; q < cells * cells; q++) wp.push([tileNoise(q * 3.7 + 0.5, 1.5, 251), tileNoise(q * 5.3 + 0.5, 7.5, 251)]);
  for (let j = 0; j < T; j++) for (let i = 0; i < T; i++) {
    const x = i / T, y = j / T, k = (j * T + i) * 4, cx = Math.floor(x * cells), cy = Math.floor(y * cells); let w = 9;
    for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const q = wp[((cy + b + cells) % cells) * cells + ((cx + a + cells) % cells)], d = Math.hypot(cx + a + q[0] - x * cells, cy + b + q[1] - y * cells); if (d < w) w = d; }
    nd[k] = tf(x, y, 4, 0, 5) * 255; nd[k + 1] = tf(x, y, 8, 40, 5) * 255; nd[k + 2] = clamp(w) * 255; nd[k + 3] = tf(x, y, 32, 90, 3) * 255;
  }
  const t = new THREE.DataTexture(nd, T, T); Object.assign(t, { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping, magFilter: THREE.LinearFilter, minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true, anisotropy: 4, needsUpdate: true }); return t;
}
