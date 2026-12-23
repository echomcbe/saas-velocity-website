// Shapes the 8 km world and writes the plain land: tools/land/base.bin (heights and ground maps, compressed) and base.json (river levels, spot heights).
// Then run `node tools/sculpt.mjs`: it gives the land its character and writes assets/world/world.bin and world.json, which the game loads.
// node tools/worldbake.mjs [2048|1024] [preview.png]     Positions come from js/world/layout.js. Run it again after changing the layout.
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url';
import { noise, fbm, eroded, clamp, lerp, smooth, rng } from '../js/util.js';
import * as Y from '../js/world/layout.js';
import { lakeR } from '../js/world/shape.js';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), N = +(process.argv[2] || 2048), PREVIEW = process.argv[3];
const W = Y.WORLD, cell = W / N, U = W / 80, NN = N * N, t0 = Date.now(), log = (m) => console.log(((Date.now() - t0) / 1000).toFixed(1) + 's', m);
const X = (i) => (i + 0.5) * cell - W / 2, P = (px, py) => [(px - 40) * U, (py - 40) * U], hyp = Math.hypot, R = Y.REGIONS;
const smax = (a, b, k) => { const h = clamp(0.5 + 0.5 * (a - b) / k); return lerp(b, a, h) + k * h * (1 - h); }, smin = (a, b, k) => -smax(-a, -b, k);
const ridged = (x, y, o = 4, g = 0.5) => { let a = 1, s = 0, n = 0, w = 1; for (let i = 0; i < o; i++) { let v = 1 - Math.abs(noise(x, y)) * 1.5; v = Math.max(v, 0); v *= v * w; w = clamp(v * 1.8); s += v * a; n += a; a *= g; const t = x * 1.6 + y * 1.2; y = y * 1.6 - x * 1.2; x = t + 7.7; } return s / n; };

// ---- Coast -------------------------------------------------------------------------------
const LAND = [[19, 20.5, 11], [13, 16, 5], [24.5, 16.4, 4.6], [13.4, 25.6, 5.4], [29.4, 24.4, 6.6], [28, 31, 5], [39, 11, 8.4], [39.5, 6, 5.2], [34.4, 9.4, 4.8], [45, 12.4, 4.8], [41, 18.6, 6], [43, 25, 7.8], [36, 26, 5], [63, 21, 7.6], [67.4, 17, 4], [60, 17.4, 4.4], [69.8, 21.8, 4], [57.4, 26, 5], [54, 36, 9], [50, 31, 6], [58, 30, 5.4], [68, 41.4, 8], [73, 42.4, 5], [69, 34.4, 5.6], [64, 34, 5], [40, 39, 9.4], [24, 37, 9], [31, 36, 5], [11.5, 45, 7], [6.4, 44.4, 4], [15, 47.4, 4.4], [22.4, 55.4, 7.4], [26.6, 59.6, 3.6], [38.6, 53, 9], [31, 51, 5.4], [60, 56, 9.6], [66, 60.4, 5.6], [55.4, 60.4, 5], [49, 57, 5], [28, 46.4, 4.8], [56.4, 46.6, 4.6], [62.4, 47, 5], [67.6, 29.4, 4.6], [66, 33, 4.6], [42, 64, 5.6], [40.4, 68.4, 3.2], [43.8, 70.3, 1.9], [51.6, 62.6, 3.2]];
const SEAS = [[30.2, 10, 30.8, 17.4, 2.0], [54, 14.6, 54, 15, 7.2], [52, 21.6, 53, 23, 2.2], [9, 34.6, 13, 34, 4.6], [16.4, 33, 16.8, 33, 1.8], [12, 54, 13.4, 53.6, 3.8], [33.6, 65, 34, 63, 4.4], [74.6, 52, 74.8, 52, 5], [77, 29.4, 75, 29.4, 3.4], [48.6, 66.8, 51.4, 74, 3.2], [51.4, 47.8, 52.2, 47.4, 1.8], [21.6, 7, 22.4, 11, 1.6], [66.4, 11.6, 66, 13.6, 0.9], [59, 66.6, 58, 68, 2.4], [38.4, 72, 38, 70, 1.6]];
const ISLANDS = [[52.6, 12.8, 1.8], [28.4, 7, 1.6], [5.6, 34, 1.9], [73.6, 61, 1.9], [33, 71.4, 1.5], [54.8, 73, 1.8], [9.6, 57.8, 1.7], [76.6, 34.8, 1.2], [47.6, 6, 1.1]];
function shore(x, z) { // metres, above 0 on land; before the exact distances are measured
  const u = x / U + 40, v = z / U + 40, wx = u + 1.9 * fbm(x * 0.0011 + 3, z * 0.0011, 3), wy = v + 1.9 * fbm(x * 0.0011, z * 0.0011 + 17, 3); let f = -99, s = -99;
  for (const [a, b, r] of LAND) f = smax(f, r - hyp(wx - a, wy - b), 1.1);
  for (const [a, b, c, d, r] of SEAS) { const dx = c - a, dz = d - b, t = clamp(((wx - a) * dx + (wy - b) * dz) / (dx * dx + dz * dz || 1)); s = smax(s, r - hyp(wx - a - dx * t, wy - b - dz * t), 0.8); }
  f = smin(f, -s, 0.9); for (const [a, b, r] of ISLANDS) f = smax(f, r - hyp(wx - a, wy - b), 0.3); f += 0.95 * fbm(x * 0.0024 + 9, z * 0.0024, 6, 0.56) * smooth(-3, 1.5, f) ; f = Math.min(f, (3960 - Math.max(Math.abs(x), Math.abs(z))) / U);
  for (const id of ['lanternport']) { const q = R[id].site; f = Math.max(f, 1.2 - Math.max(0, hyp(x - q.x, z - q.z) - q.r) / 90 - Math.max(0, x - q.x - 215) / 14); }
  return f * U;
}
// ---- Regions -----------------------------------------------------------------------------
const IDS = Y.REGION_LIST.map((r) => r.id), ID = Object.fromEntries(IDS.map((k, i) => [k, i])), LANDS = Y.REGION_LIST.filter((r) => r.kind === 'land' || r.kind === 'under');
const bias = { halo: -40, cinderhorn: 330, frostmantle: 260, stormbreak: 230, empire: 60, elderwood: 130, duskmoor: 140, goldgrass: 190, cogspire: 130, bloomvale: 170, mirefen: 110, sunscar: 260, lanternport: 20, hollowdeep: 60, coral: 260, deep: 350, skyshards: 300 };
const PXY = Object.fromEntries(Y.REGION_LIST.map((r) => [r.id, [r.x, r.z]]));
const wt = new Float64Array(17), OWN = Y.SITES.filter((q) => ['land'].includes(R[q.region].kind));
function weights(x, z, sea) { // soft membership in every region, with wandering borders
  const wx = x + 190 * fbm(x * 0.0013 + 40, z * 0.0013, 4), wz = z + 190 * fbm(x * 0.0013, z * 0.0013 + 80, 4); let m = 1e9, best = 0;
  for (let i = 0; i < 17; i++) { const r = Y.REGION_LIST[i]; if ((r.kind === 'sea' || r.kind === 'sky') && !sea) { wt[i] = 1e9; continue; } wt[i] = hyp(wx - r.x, wz - r.z) - bias[r.id]; if (wt[i] < m) { m = wt[i]; best = i; } }
  for (const q of OWN) { const d = hyp(x - q.x, z - q.z) - q.r; if (d > 105) continue; wt[ID[q.region]] = Math.min(wt[ID[q.region]], lerp(wt[ID[q.region]], m - 260, smooth(105, 25, d))); } // a village and its fields belong to one region
  m = 1e9; for (let i = 0; i < 17; i++) if (wt[i] < m) { m = wt[i]; best = i; }
  let s = 0; for (let i = 0; i < 17; i++) { const v = Math.exp(-(wt[i] - m) / 85); wt[i] = v < 0.004 ? 0 : v; s += wt[i]; } for (let i = 0; i < 17; i++) wt[i] /= s; return best;
}
// ---- Shapes of the land ------------------------------------------------------------------
const segs = (list) => list.map((l) => l.map(([px, py, h]) => [...P(px, py), h]));
function chain(x, z, list, L, base) { // mountains that fall away from hand-drawn crest lines
  let m = base; for (const l of list) for (let i = 0; i < l.length - 1; i++) { const [ax, az, ah] = l[i], [bx, bz, bh] = l[i + 1], dx = bx - ax, dz = bz - az, t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)), d = hyp(x - ax - dx * t, z - az - dz * t), h = lerp(ah, bh, t); m = smax(m, base + (h - base) * Math.exp(-d / L), 24); } return m;
}
const FROST = segs([[[32.6, 11.4, 380], [34.2, 8.2, 520], [36.8, 6.8, 610], [39.4, 7.6, 690], [41, 6.6, 640], [43.8, 6.9, 760], [45.4, 9, 650], [46.4, 11.2, 470]], [[39.4, 7.6, 690], [38.8, 9.8, 560], [40.2, 11, 430]], [[45.4, 9, 650], [44, 11, 480], [44.4, 14, 400], [45, 16.6, 280]], [[34.2, 8.2, 520], [34.6, 11.6, 430], [34.4, 14.6, 350], [33.4, 17.6, 260]], [[42.6, 15.4, 330], [43.6, 18.2, 250]]]);
const STORM = segs([[[56.6, 22.6, 240], [58.4, 21.4, 320], [60, 20.6, 385], [61.2, 19.4, 300]], [[65.2, 20.8, 330], [67, 19.6, 430], [68.8, 19.4, 330], [70.6, 20.2, 250]], [[60, 20.6, 385], [59.4, 18.6, 270]], [[64.4, 24.4, 260], [66.6, 26.6, 220], [68.4, 29, 170]]]);
const COG = segs([[[64.4, 32.8, 150], [65.8, 35, 168], [66.8, 37.2, 146], [68.3, 38.35, 122]], [[73.6, 33.4, 150], [73.2, 35.4, 156], [72.9, 37.4, 118], [71.5, 38.5, 116]], [[66, 32.6, 130], [69, 31.8, 120], [72, 32.4, 135]]]);
const SALT = P(55.2, 58.6), HILL = Y.ARENAS.light;
const shape = {
  halo: (x, z) => { const r = hyp(x - Y.HALO.x, z - Y.HALO.z), a = Math.atan2(z - Y.HALO.z, x - Y.HALO.x); const out = 58 + 8 * fbm(x * 0.003, z * 0.003, 4); const n = 70 * fbm(x * 0.0042, z * 0.0042 + 2, 4); if (r < 400) return 90; const crest = 90 + (11 + 9 * noise(x * 0.012, z * 0.012)) * smooth(400, 462, r); const sl = smooth(500, 760, r + n); return lerp(crest, out, sl) + 7 * Math.sin(sl * 9.42) * sl * (1 - sl); },
  cinderhorn: (x, z) => {
    const dx = x - Y.CRATER.x, dz = z - Y.CRATER.z, r0 = hyp(dx, dz), a = Math.atan2(dz, dx), r = r0 + 34 * fbm(x * 0.006, z * 0.006, 3), da = Math.abs(((a - Y.CRATER.open + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
    const gap = smooth(0.95, 0.3, da), lobes = noise(a * 1.6 + 5, 0.3), rib = ridged(a * 3.1, r * 0.0016, 3) - 0.42; let top = 585 + 46 * lobes + 26 * noise(a * 5, 9);
    let cone = 82 + (top - 82) * Math.exp(-Math.max(0, r - 330) / 470) + rib * 74 * smooth(330, 620, r) * smooth(1500, 700, r); cone = lerp(cone, lerp(336, 92, smooth(190, 900, r)) + 16 * fbm(x * 0.009, z * 0.009, 4), gap);
    if (r < 332) cone = Math.min(cone, lerp(322, top, Math.pow(smooth(236, 330, r), 1.25)) * (1 - gap) + gap * Math.min(cone, 338));
    let h = cone; for (const [px, py, s, k] of [[12.6, 22.2, 150, 90], [24.4, 14.6, 170, 84], [15.4, 13.4, 130, 74], [22.8, 19, 100, 60]]) { const [cx, cz] = P(px, py), q = hyp(x - cx, z - cz) + 14 * fbm(x * 0.012, z * 0.012, 2); h = Math.max(h, h * 0.4 + (h * 0.6 + k) * Math.exp(-Math.max(0, q - 30) / s) - smooth(34, 8, q) * 26); }
    return h + 7 * fbm(x * 0.011, z * 0.011 + 5, 4); },
  frostmantle: (x, z) => { const wx = x + 110 * fbm(x * 0.0024, z * 0.0024 + 6, 4), wz = z + 110 * fbm(x * 0.0024 + 8, z * 0.0024, 4); return chain(wx, wz, FROST, 300, 195 + 45 * fbm(x * 0.0028, z * 0.0028, 3)) + 26 * (ridged(x * 0.0052, z * 0.0052, 4) - 0.4); },
  stormbreak: (x, z) => { const wx = x + 80 * fbm(x * 0.003, z * 0.003 + 6, 4), wz = z + 80 * fbm(x * 0.003 + 8, z * 0.003, 4); return chain(wx, wz, STORM, 200, 150 + 40 * fbm(x * 0.0022 + 2, z * 0.0022, 3) + 14 * fbm(x * 0.008, z * 0.008, 3) + smooth(1200, 2900, x) * 14); },
  empire: (x, z) => 60 + 15 * fbm(x * 0.0021, z * 0.0021 + 4, 4) + 46 * Math.exp(-((hyp(x - P(38.4, 21)[0], z - P(38.4, 21)[1]) / 300) ** 2)) + 34 * Math.exp(-((hyp(x - P(47.4, 24)[0], z - P(47.4, 24)[1]) / 170) ** 2)),
  elderwood: (x, z) => { const m = ridged(x * 0.0021 + 3, z * 0.0021, 4); return 58 + 62 * m + 20 * fbm(x * 0.0034, z * 0.0034 + 2, 4) + 62 * smooth(-500, -1000, z) * smooth(-1300, -2100, x); },
  duskmoor: (x, z) => { const u = x * 0.8 + z * 0.6, v = -x * 0.6 + z * 0.8, w = noise(u * 0.0016, v * 0.0036) + 0.45 * noise(u * 0.004 + 9, v * 0.0084); const tor = smooth(0.5, 0.62, noise(x * 0.0062 + 30, z * 0.0062)); return 50 + 36 * w + 7 * fbm(x * 0.007, z * 0.007, 4) + tor * (14 + 8 * noise(x * 0.04, z * 0.04)); },
  goldgrass: (x, z) => { const q = hyp(x - HILL.x, z - HILL.z) + 30 * fbm(x * 0.005, z * 0.005, 2); let k = 0; for (const [px, py, r, h] of [[50.2, 36, 40, 22], [57.8, 39.6, 34, 18], [52.4, 41, 46, 20], [49.4, 33.2, 30, 16], [60.4, 35.4, 44, 26]]) { const [cx, cz] = P(px, py); k = Math.max(k, h * smooth(r * 1.5, r * 0.5, hyp(x - cx, z - cz) + 16 * noise(x * 0.03, z * 0.03))); } return 45 + 13 * fbm(x * 0.0016 + 7, z * 0.0016, 3) + 3.5 * fbm(x * 0.006, z * 0.006, 3) + 84 * Math.exp(-Math.pow(q / 250, 2)) + k; },
  cogspire: (x, z) => chain(x + 50 * fbm(x * 0.004, z * 0.004, 3), z + 50 * fbm(x * 0.004 + 4, z * 0.004, 3), COG, 150, 36 + 12 * fbm(x * 0.0025, z * 0.0025, 3) + 40 * smooth(60, -500, z)),
  bloomvale: (x, z) => { const a = 46 + 24 * fbm(x * 0.0023, z * 0.0023 + 8, 3), st = 4.2, q = a / st, f = q - Math.floor(q), ter = (Math.floor(q) + smooth(0.55, 1, f)) * st; return lerp(a, ter, 0.65 * smooth(-0.1, 0.25, noise(x * 0.0018, z * 0.0018 + 3))) + 2.5 * fbm(x * 0.009, z * 0.009, 2) + 24 * Math.exp(-((hyp(x - Y.ARENAS.fairy.x, z - Y.ARENAS.fairy.z) / 190) ** 2)); },
  mirefen: (x, z) => { const wx = x + 60 * fbm(x * 0.004, z * 0.004, 3), wz = z + 60 * fbm(x * 0.004 + 5, z * 0.004, 3); const c1 = Math.abs(noise(wx * 0.0034, wz * 0.0034)), c2 = Math.abs(noise(wx * 0.0078 + 4, wz * 0.0078)); return 2.2 + 1.6 * fbm(x * 0.006, z * 0.006, 3) - 5.4 * smooth(0.14, 0.03, c1) - 3.2 * smooth(0.15, 0.03, c2); },
  sunscar: (x, z) => {
    const wx = x + 90 * fbm(x * 0.0018, z * 0.0018, 3), wz = z + 90 * fbm(x * 0.0018 + 6, z * 0.0018, 3), ph = (wx * 0.86 + wz * 0.5) / 210 + 0.5 * noise(x * 0.002, z * 0.002), f = ph - Math.floor(ph), prof = f < 0.72 ? Math.pow(f / 0.72, 1.35) : Math.pow(1 - (f - 0.72) / 0.28, 1.2);
    const amp = 24 * smooth(-0.35, 0.45, fbm(x * 0.0014 + 11, z * 0.0014, 3)), p2 = (wx * 0.6 - wz * 0.8) / 74, f2 = p2 - Math.floor(p2), prof2 = f2 < 0.7 ? f2 / 0.7 : (1 - f2) / 0.3; let h = 26 + 8 * fbm(x * 0.0015, z * 0.0015 + 4, 3) + amp * prof * smooth(2720, 2350, x + 80 * noise(z * 0.004, 2)) + 3.2 * prof2 * (0.3 + amp / 24);
    const salt = smooth(330, 190, hyp((x - SALT[0]) * 0.8, z - SALT[1]) + 46 * fbm(x * 0.006, z * 0.006, 3)); h = lerp(h, 14, salt);
    let m = 0; { const e = smooth(2230, 2520, x + 120 * noise(z * 0.003, 8)) * smooth(700, 950, z) * smooth(2760, 2600, z), v = fbm(x * 0.0031 + 21, z * 0.0031, 5, 0.46) + 0.12, w = 1 - Math.abs(noise(x * 0.0042 + 60, z * 0.0042)) * 1.4, q = v * 0.8 + w * 0.22 - 0.2; const lo = smooth(-0.1, -0.06, q), mi = smooth(0.06, 0.09, q), hi = smooth(0.24, 0.27, q), ta = smooth(-0.3, 0.3, q); m = e * (lo * 26 + mi * 40 + hi * 38 + ta * 16 + 5 * fbm(x * 0.01, z * 0.01, 3) * lo); }
    { const [cx, cz] = P(57.4, 58.9), d = hyp(x - cx, z - cz) + 40 * fbm(x * 0.007, z * 0.007, 4); m = Math.max(m, 62 * smooth(118, 92, d) + 14 * smooth(240, 110, d)); const [bx, bz] = P(63, 60.4), d2 = hyp(x - bx, (z - bz) * 1.5) + 50 * fbm(x * 0.007 + 4, z * 0.007, 4); m = Math.max(m, 78 * smooth(140, 116, d2) + 16 * smooth(280, 130, d2)); } return h + m; },
  lanternport: (x, z) => 9 + 7 * fbm(x * 0.004, z * 0.004, 3) + 66 * smooth(560, 60, hyp(x - P(39.2, 63)[0], (z - P(39.2, 63)[1]) * 1.2) + 60 * fbm(x * 0.005, z * 0.005, 3)) + 34 * smooth(300, 40, hyp(x - P(46.4, 61.4)[0], z - P(46.4, 61.4)[1])),
  hollowdeep: (x, z) => { const d = hyp(x - R.hollowdeep.x, (z - R.hollowdeep.z) * 1.05) + 95 * fbm(x * 0.0036, z * 0.0036 + 3, 4); const pits = smooth(0.34, 0.62, noise(x * 0.0075, z * 0.0075 + 5)); return lerp(74, 206 + 26 * fbm(x * 0.004, z * 0.004, 4) + 34 * (ridged(x * 0.0062, z * 0.0062, 3) - 0.4) - 34 * pits, smooth(640, 545, d)); },
};
const COASTAL = { cinderhorn: [70, 0.5], frostmantle: [110, 0.55], stormbreak: [34, 0.92], empire: [150, 0.2], elderwood: [120, 0.35], duskmoor: [44, 0.62], goldgrass: [240, 0.12], cogspire: [70, 0.45], bloomvale: [220, 0.12], mirefen: [120, 0.3], sunscar: [260, 0.1], lanternport: [90, 0.12], hollowdeep: [90, 0.5], halo: [200, 0.1] }; // width of the rise from the sea, how sharp it is

function edt(mask) { // exact distance in metres to the nearest set cell
  const INF = 1e12, f = new Float64Array(NN), v = new Int32Array(N), z = new Float64Array(N + 1), d = new Float64Array(N), g = new Float64Array(N); for (let k = 0; k < NN; k++) f[k] = mask[k] ? 0 : INF;
  const pass = (o, st) => { for (let q = 0; q < N; q++) g[q] = f[o + q * st]; let k = 0; v[0] = 0; z[0] = -INF; z[1] = INF; for (let q = 1; q < N; q++) { let s; do { const r = v[k]; s = (g[q] + q * q - g[r] - r * r) / (2 * q - 2 * r); } while (s <= z[k] && --k >= 0); if (k < 0) { k = 0; v[0] = q; z[0] = -INF; z[1] = INF; } else { k++; v[k] = q; z[k] = s; z[k + 1] = INF; } } k = 0; for (let q = 0; q < N; q++) { while (z[k + 1] < q) k++; d[q] = (q - v[k]) ** 2 + g[v[k]]; } for (let q = 0; q < N; q++) f[o + q * st] = d[q]; };
  for (let i = 0; i < N; i++) pass(i, N); for (let j = 0; j < N; j++) pass(j * N, 1); const o = new Float32Array(NN); for (let k = 0; k < NN; k++) o[k] = Math.sqrt(Math.min(f[k], 1e9)) * cell; return o;
}
const H = new Float32Array(NN), RID = new Uint8Array(NN), RID2 = new Uint8Array(NN), RBL = new Uint8Array(NN), land = new Uint8Array(NN), Kmap = new Float32Array(NN);
const KR = { halo: 0.02, cinderhorn: 0.55, frostmantle: 1, stormbreak: 0.3, empire: 0.12, elderwood: 0.4, duskmoor: 0.1, goldgrass: 0.05, cogspire: 0.3, bloomvale: 0.05, mirefen: 0, sunscar: 0.07, lanternport: 0.12, hollowdeep: 0.3 };
{
  const F = new Float32Array(NN); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const f = shore(X(i), X(j)); F[j * N + i] = f; land[j * N + i] = f > 0 ? 1 : 0; }
  // Drop tiny islands and ponds the noise makes on its own; islands are placed by hand
  const seen = new Uint8Array(NN), st = new Int32Array(NN); for (let k0 = 0; k0 < NN; k0++) if (!seen[k0]) { let n = 0, top = 0; const v = land[k0], list = []; st[top++] = k0; seen[k0] = 1; while (top) { const k = st[--top]; list.push(k); n++; const i = k % N; if (i > 0 && !seen[k - 1] && land[k - 1] === v) { seen[k - 1] = 1; st[top++] = k - 1; } if (i < N - 1 && !seen[k + 1] && land[k + 1] === v) { seen[k + 1] = 1; st[top++] = k + 1; } if (k >= N && !seen[k - N] && land[k - N] === v) { seen[k - N] = 1; st[top++] = k - N; } if (k < NN - N && !seen[k + N] && land[k + N] === v) { seen[k + N] = 1; st[top++] = k + N; } } if (n * cell * cell < (v ? 9000 : 90000)) for (const k of list) land[k] = 1 - v; }
}
log('coast');
const inner = edt(land.map((v) => 1 - v)), outer = edt(land);
const TRENCH = [P(58, 77), P(66, 73.4), P(75, 71)], segd = (x, z, l) => { let b = 1e9; for (let i = 0; i < l.length - 1; i++) { const [ax, az] = l[i], [bx, bz] = l[i + 1], dx = bx - ax, dz = bz - az, t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz || 1)); b = Math.min(b, hyp(x - ax - dx * t, z - az - dz * t)); } return b; };
const CORAL = R.coral, bars = [P(23.4, 61), P(22.8, 64.4), P(21.8, 67.6), P(21, 70.4), P(18.8, 71.9), P(16.4, 72.6)], bars2 = [P(21, 70.4), P(23.2, 72.4), P(25.2, 73.4)];
const islets = []; { const r = rng(77); for (let i = 0; i < 90 && islets.length < 17; i++) { const [a, b] = P(11 + r() * 19, 63.6 + r() * 13); if (Math.min(segd(a, b, bars), segd(a, b, bars2)) < 170 || islets.some((q) => hyp(q[0] - a, q[1] - b) < 260)) continue; islets.push([a, b, 20 + r() * 42, 1.6 + r() * 3.4]); } }
const stacks = []; // sea stacks and skerries: [x, z, r, h]
for (const [a, b, r, h] of [[64.6, 12.6, 26, 92], [65.6, 13.4, 18, 58], [60, 12.9, 22, 66], [58.6, 14.4, 16, 40], [73.6, 20.6, 24, 78], [74.8, 22, 17, 52], [74.4, 18.6, 14, 36], [71.6, 16.6, 28, 84], [70.2, 14.9, 17, 46], [6.6, 24, 34, 26], [5, 21.6, 26, 34], [8.2, 12.8, 36, 30], [36, 2.6, 40, 32], [43.6, 2.4, 30, 26], [30.4, 6.6, 26, 22], [2.6, 40, 26, 24], [3.4, 49.6, 22, 20], [64.4, 69.6, 20, 7], [68, 71.6, 17, 9], [67.4, 69.4, 12, 4], [56, 70.6, 36, 5], [59.4, 71.6, 44, 4], [51, 77, 24, 8]]) stacks.push([...P(a, b), r, h]);
for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
  const x = X(i), z = X(j), k = j * N + i; let h;
  if (land[k]) {
    const id = weights(x, z, false); let cw = 0, cs = 0, Kk = 0; h = 0; for (let q = 0; q < 17; q++) if (wt[q] > 0) { const n = IDS[q]; h += wt[q] * shape[n](x, z); cw += wt[q] * COASTAL[n][0]; cs += wt[q] * COASTAL[n][1]; Kk += wt[q] * KR[n]; }
    let b1 = 0, b2 = -1; for (let q = 0; q < 17; q++) { if (wt[q] > wt[b1]) { b2 = b1; b1 = q; } else if (q !== b1 && (b2 < 0 || wt[q] > wt[b2])) b2 = q; } RID[k] = b1; RID2[k] = b2 < 0 ? b1 : b2; RBL[k] = Math.round(255 * wt[Math.max(b2, 0)] / (wt[b1] + wt[Math.max(b2, 0)] || 1)); Kmap[k] = Kk * lerp(0.22, 1, smooth(30, 420, inner[k])); void id;
    const d = inner[k], n = Math.exp(1.5 * fbm(x * 0.0026, z * 0.0026 + 44, 4)), beach = Math.min(d * 0.05, 3.2), t = clamp(d / (cw * n)), rise = lerp(t * t * (3 - 2 * t), 1 - Math.pow(1 - t, 3), cs), hh = beach + Math.max(0, h - 3) * rise * (cs > 0.5 ? lerp(1, smooth(0, 16, d), 0.4) : 1); h = h < 3.4 ? Math.min(h, lerp(beach, h, smooth(0, 90, d))) : hh;
  } else {
    const b0 = weights(x, z, true); let b2 = -1; for (let q = 0; q < 17; q++) if (q !== b0 && (b2 < 0 || wt[q] > wt[b2])) b2 = q; RID[k] = b0; RID2[k] = b2; RBL[k] = Math.round(255 * wt[b2] / (wt[b0] + wt[b2])); Kmap[k] = 0; const co = wt[ID.coral], dp = wt[ID.deep];
    const d = outer[k], sl = lerp(0.062, 0.03, co); h = -Math.min(d * sl + 0.3, 6 + (d > 90 ? (d - 90) * 0.05 : 0)); h = Math.max(h, -62 - 14 * fbm(x * 0.002, z * 0.002, 3)); h += 2.2 * fbm(x * 0.008, z * 0.008, 3) * smooth(20, 120, d);
    const tr = segd(x + 160 * fbm(x * 0.0015, z * 0.0015, 3), z + 160 * fbm(x * 0.0015 + 3, z * 0.0015, 3), TRENCH); h = lerp(h, -205, smooth(520, 90, tr) * smooth(150, 600, d));
    const cr = smooth(1500, 1000, hyp(x - CORAL.x, (z - CORAL.z) * 1.1)); if (cr > 0) { const reef = ridged(x * 0.0058 + 2, z * 0.0058, 3), bed = -10.5 + 8.2 * smooth(0.35, 0.75, reef) + 3 * fbm(x * 0.004, z * 0.004, 3) + 1.2 * fbm(x * 0.02, z * 0.02, 2); h = lerp(h, Math.max(h, Math.min(bed, -1)), cr); const b = Math.min(segd(x + 26 * noise(x * 0.008, z * 0.008), z + 26 * noise(x * 0.008 + 5, z * 0.008), bars), segd(x, z + 20 * noise(x * 0.01, 3), bars2)); h = Math.max(h, lerp(h, -0.55, smooth(70, 14, b))); }
  }
  for (const [a, b, r, t] of islets) { const q = hyp(x - a, z - b); if (q < 200) { const e = q + 14 * noise(x * 0.02, z * 0.02) + 6 * noise(x * 0.06, z * 0.06); h = Math.max(h, lerp(h, -5, smooth(200, 90, e)), lerp(-9, t, smooth(r + 70, r * 0.55, e))); } }
  for (const [a, b, r, t] of stacks) { const q = hyp(x - a, z - b); if (q < 170) { const e = q + r * 0.55 * noise(x * 0.024 + a, z * 0.024) + 4 * noise(x * 0.08, z * 0.08); if (t > 12) h = Math.max(h, lerp(h, t * (0.86 + 0.2 * noise(x * 0.03, z * 0.03)), smooth(r + 9, r - 6, e)), lerp(h, -1.2, smooth(r + 60, r, e))); else h = Math.max(h, lerp(h, t, smooth(r + 40, r * 0.6, e))); } }
  for (const s of ['coral', 'deep']) { const q = R[s].site, d = hyp(x - q.x, z - q.z); const e = d + 26 * noise(x * 0.013, z * 0.013); if (d < 420) h = Math.max(h, lerp(h, -7, smooth(380, 120, e)), lerp(-14, q.h, smooth(q.r + (s === 'deep' ? 34 : 96), q.r + 6, e))); }
  { const q = Y.ARENAS.water, d = hyp(x - q.x, z - q.z), a = Math.atan2(z - q.z, x - q.x); if (d < 460) { h = lerp(h, -5.5, smooth(230, 190, d)); h = Math.max(h, lerp(-6, q.h, smooth(q.r + 60, q.r + 6, d + 10 * noise(x * 0.02, z * 0.02)))); const ring = Math.abs(d - 235 - 18 * noise(a * 2, 1)); h = Math.max(h, lerp(-5, 2.6 + 1.6 * noise(a * 5, 3), smooth(46, 10, ring + 26 * smooth(-0.1, 0.6, noise(a * 1.7, 8))))); } }
  for (const id of ['turtlebeach', 'wreck']) { const q = Y.SPOTS.find((s) => s.id === id), d = hyp(x - q.x, z - q.z); if (d < 200) h = Math.max(h, lerp(-9, 2.4, smooth(q.r + 76, q.r + 4, d + 16 * noise(x * 0.02, z * 0.02)))); }
  H[k] = h;
}
log('shapes');
const get = (x, z) => { const px = clamp(x / W + 0.5, 0, 0.99999) * N - 0.5, pz = clamp(z / W + 0.5, 0, 0.99999) * N - 0.5, i = Math.max(0, Math.floor(px)), j = Math.max(0, Math.floor(pz)), fx = clamp(px - i), fz = clamp(pz - j), i1 = Math.min(i + 1, N - 1), j1 = Math.min(j + 1, N - 1); return (H[j * N + i] * (1 - fx) + H[j * N + i1] * fx) * (1 - fz) + (H[j1 * N + i] * (1 - fx) + H[j1 * N + i1] * fx) * fz; };

// ---- Running water carves the hills ------------------------------------------------------
const FLOW = new Float32Array(NN);
{
  const E = 1024, e = W / E, s = N / E, h = new Float32Array(E * E), K = new Float32Array(E * E), base = new Float32Array(E * E), EE = E * E;
  for (let j = 0; j < E; j++) for (let i = 0; i < E; i++) { let a = 0, b = 0; for (let v = 0; v < s; v++) for (let u = 0; u < s; u++) { const k = (j * s + v) * N + i * s + u; a += H[k]; b += Kmap[k]; } h[j * E + i] = a / (s * s); K[j * E + i] = b / (s * s); }
  const h0 = h.slice(); for (let k = 0; k < EE; k++) base[k] = h0[k] > 0 ? h0[k] - Math.min(h0[k] * 0.62, 150) * K[k] ** 0.5 : h0[k];
  const rec = new Int32Array(EE), order = new Int32Array(EE), A = new Float32Array(EE), done = new Uint8Array(EE), DI = [-1, 1, -E, E, -E - 1, -E + 1, E - 1, E + 1], DL = [1, 1, 1, 1, 1.414, 1.414, 1.414, 1.414];
  const hk = new Float32Array(EE + 1), hv = new Int32Array(EE + 1); let hn = 0;
  const push = (v, key) => { let i = ++hn; while (i > 1) { const p = i >> 1; if (hk[p] <= key) break; hk[i] = hk[p]; hv[i] = hv[p]; i = p; } hk[i] = key; hv[i] = v; }, pop = () => { const r = hv[1], key = hk[hn], v = hv[hn--]; let i = 1; for (;;) { let c = i * 2; if (c > hn) break; if (c < hn && hk[c + 1] < hk[c]) c++; if (hk[c] >= key) break; hk[i] = hk[c]; hv[i] = hv[c]; i = c; } hk[i] = key; hv[i] = v; return r; };
  const ITER = 26;
  for (let it = 0; it < ITER; it++) {
    done.fill(0); hn = 0; let n = 0; for (let k = 0; k < EE; k++) if (h[k] <= 0) { done[k] = 1; rec[k] = k; const i = k % E, j = (k / E) | 0; if (i > 0 && i < E - 1 && j > 0 && j < E - 1 && (h[k - 1] > 0 || h[k + 1] > 0 || h[k - E] > 0 || h[k + E] > 0)) push(k, 0); }
    while (hn) { const kk = hk[1], k = pop(); if (h[k] > 0) order[n++] = k; const i = k % E, j = (k / E) | 0; for (let q = 0; q < 8; q++) { const o = k + DI[q]; if (i + (q === 0 || q === 4 || q === 6 ? -1 : 0) < 0 || i + (q === 1 || q === 5 || q === 7 ? 1 : 0) >= E || o < 0 || o >= EE || done[o]) continue; done[o] = 1; rec[o] = k; push(o, Math.max(h[o], kk + 1e-4) + (it < ITER - 1 ? 0 : 0)); } }
    // steepest way down where there is one, otherwise the flood path out of the hollow
    for (let q = 0; q < n; q++) { const k = order[q]; let b = 0; for (let d = 0; d < 8; d++) { const o = k + DI[d]; if (o < 0 || o >= EE) continue; const g = (h[k] - h[o]) / DL[d]; if (g > b) { b = g; rec[k] = o; } } }
    A.fill(1); const ord = order.subarray(0, n); ord.sort((a, b) => h[a] - h[b]); for (let q = n - 1; q >= 0; q--) { const k = ord[q]; if (rec[k] !== k && h[rec[k]] <= h[k]) A[rec[k]] += A[k]; }
    if (it === ITER - 1) break;
    for (let q = 0; q < n; q++) { const k = ord[q], r = rec[k]; if (r === k || h[r] > h[k]) continue; const dg = Math.abs(k - r) === 1 || Math.abs(k - r) === E ? 1 : 1.414, F = 0.0135 * K[k] * Math.sqrt(Math.min(A[k], 9000)) / dg; let v = (h[k] + F * Math.max(h[r], 0)) / (1 + F); const lim = h[r] + e * dg * (1.05 + 0.25 * K[k]); if (K[k] > 0.2 && v > lim) v = lerp(v, lim, 0.5); h[k] = Math.max(v, Math.min(h[k], base[k])); }
  }
  // bring the change back to the fine grid
  const up = (a, x, y) => { const px = clamp(x / s - 0.5 + 0.5 / s, 0, E - 1.001), py = clamp(y / s - 0.5 + 0.5 / s, 0, E - 1.001), i = px | 0, j = py | 0, u = px - i, v = py - j; return (a[j * E + i] * (1 - u) + a[j * E + i + 1] * u) * (1 - v) + (a[(j + 1) * E + i] * (1 - u) + a[(j + 1) * E + i + 1] * u) * v; };
  const dh = new Float32Array(EE); for (let k = 0; k < EE; k++) { dh[k] = h[k] - h0[k]; A[k] = Math.log2(A[k]); }
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const k = j * N + i; if (H[k] > 0) H[k] = Math.max(0.15, H[k] + up(dh, i, j)); FLOW[k] = up(A, i, j); }
}
log('valleys');
const SED = new Float32Array(NN);
{ // rain drops: gullies, scree and soft valley floors
  const r = rng(5), M = N === 2048 ? 1500000 : 380000, br = [], RD = 3; let bs = 0; for (let y = -RD; y <= RD; y++) for (let x = -RD; x <= RD; x++) { const d = hyp(x, y); if (d <= RD) { br.push([x, y, RD - d + 0.2]); bs += RD - d + 0.2; } }
  for (let q = 0; q < M; q++) {
    let x = 4 + r() * (N - 9), y = 4 + r() * (N - 9); const k0 = (y | 0) * N + (x | 0); if (H[k0] < 1 || r() > Kmap[k0] * 1.6) continue; let dx = 0, dy = 0, sp = 1, wa = 1, se = 0;
    for (let s = 0; s < 44; s++) {
      const i = x | 0, j = y | 0, u = x - i, v = y - j, k = j * N + i, a = H[k], b = H[k + 1], c = H[k + N], d = H[k + N + 1]; const gx = ((b - a) * (1 - v) + (d - c) * v) / cell, gy = ((c - a) * (1 - u) + (d - b) * u) / cell, h = (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v;
      dx = dx * 0.12 - gx * 0.88; dy = dy * 0.12 - gy * 0.88; const l = hyp(dx, dy); if (l < 1e-5) break; dx /= l; dy /= l; x += dx; y += dy; if (x < 4 || y < 4 || x > N - 5 || y > N - 5) break;
      const i2 = x | 0, j2 = y | 0, u2 = x - i2, v2 = y - j2, k2 = j2 * N + i2, h2 = (H[k2] * (1 - u2) + H[k2 + 1] * u2) * (1 - v2) + (H[k2 + N] * (1 - u2) + H[k2 + N + 1] * u2) * v2, dh = (h2 - h) / cell; if (h2 < 0.3) break;
      const cap = Math.max(-dh, 0.02) * sp * wa * 3.2; if (se > cap || dh > 0) { const dep = dh > 0 ? Math.min(dh, se) : (se - cap) * 0.28; se -= dep; const m = dep * cell; H[k] += m * (1 - u) * (1 - v); H[k + 1] += m * u * (1 - v); H[k + N] += m * (1 - u) * v; H[k + N + 1] += m * u * v; SED[k] += m; } else { const er = Math.min((cap - se) * 0.3, -dh) * Math.min(1, Kmap[k] * 1.5); for (const [a1, b1, w] of br) { const kk = k + b1 * N + a1; H[kk] -= er * cell * w / bs; } se += er; SED[k] -= er * cell; }
      sp = Math.sqrt(Math.max(0.01, sp * sp - dh * 4)); wa *= 0.975;
    }
  }
}
log('rain');

// ---- Rivers and lakes --------------------------------------------------------------------
const WD = new Float32Array(NN).fill(1e4), WL = new Float32Array(NN); // distance to the water edge (negative inside) and its level
const stamp = (x0, x1, z0, z1, f) => { for (let j = Math.max(0, Math.floor((z0 + W / 2) / cell)); j <= Math.min(N - 1, (z1 + W / 2) / cell); j++) for (let i = Math.max(0, Math.floor((x0 + W / 2) / cell)); i <= Math.min(N - 1, (x1 + W / 2) / cell); i++) f(j * N + i, X(i), X(j)); };
const meta = { rivers: {}, lakes: {}, spots: {}, roads: {}, bridges: {} };
const fixedLake = { reservoir: 1, crater: 1, mirrorice: 1, blacktarn: 1, mirrormere: 1, stormtarn: 1, frostpool: 1, rosewater: 1, sunmere: 1 };
for (const l of Y.LAKES) { if (l.id === 'skylight') continue; let s = 0, n = 0; for (let a = 0; a < 6.28; a += 0.2) { s += Math.min(get(l.x + Math.cos(a) * l.rx, l.z + Math.sin(a) * l.rz), get(l.x + Math.cos(a) * l.rx * 1.3, l.z + Math.sin(a) * l.rz * 1.3)); n++; } l.lv = fixedLake[l.id] ? l.level : Math.max(1, s / n - 2.5); }
const steep = { silverrun: 0.42, longwater: 0.24, thunder: 0.9, tailrace: 0.4, northfall: 1.3, eastfall: 1.3, mossbrook: 0.5, blackbeck: 0.25, redwater: 1.0, firebreach: 0.35, firewest: 0.5 };
const RP = {}; for (const v of Y.RIVERS) {
  const n = v.pts.length, L = Float64Array.from(v.levels), t = v.pts.map(([x, z]) => get(x, z)); let up = 0, cut = 0, ui = 0, ci = 0;
  for (let i = 0; i < n; i++) { const [x, z] = v.pts[i], l = Y.LAKES.find((q) => q.lv !== undefined && lakeR(q, x, z) < 1.04 && (q.kind === 'lava') === (v.kind === 'lava')); if (l) { if (!fixedLake[l.id]) l.lv = Math.min(i ? L[i - 1] : 1e9, v.levels[i]); L[i] = l.lv; } if (i) L[i] = Math.min(L[i], L[i - 1]); if (L[i] - t[i] > up) { up = L[i] - t[i]; ui = i; } if (t[i] - L[i] > cut) { cut = t[i] - L[i]; ci = i; } }
  const w = (i) => v.pts[i].map((q) => (q / U + 40).toFixed(1)).join(','); console.log('  river', v.id, 'raised', up.toFixed(0), '@', w(ui), 'cut', cut.toFixed(0), '@', w(ci)); RP[v.id] = L; meta.rivers[v.id] = [...L].map((q) => +q.toFixed(2));
}
const lakesDo = () => { for (const l of Y.LAKES) { if (l.lv === undefined) continue; const M = Math.max(l.rx, l.rz) * 1.75, dep = l.id === 'reservoir' ? 26 : l.kind === 'ice' ? 0 : l.kind === 'salt' ? 1.3 : 8; stamp(l.x - M, l.x + M, l.z - M, l.z + M, (k, x, z) => { const q = lakeR(l, x, z), d = (q - 1) * Math.min(l.rx, l.rz); if (l.id === 'reservoir' && ((x - Y.DAM.x) * Math.sin(Y.DAM.yaw) + (z - Y.DAM.z) * Math.cos(Y.DAM.yaw)) > -4) return; if (d < 0 && l.kind === 'ice') { H[k] = l.lv; } else if (d < 0) { H[k] = Math.min(l.lv - dep * (1 - q * q) ** 0.8 - 0.25, H[k]); if (H[k] > l.lv - 0.1) H[k] = l.lv - 0.2; if (l.kind !== 'lava') H[k] = Math.max(H[k], l.lv - dep - 3); } else if (l.id !== 'crater') { const cap = l.lv + 0.5 + d * 0.22 + (d * d) * 0.004; H[k] = Math.max(Math.min(H[k], lerp(cap, H[k], smooth(30, 130, d))), lerp(l.lv + 0.7, H[k], smooth(8, 60, d))); } if (d < WD[k] && l.kind !== 'ice') { WD[k] = d; WL[k] = l.lv; } }); } };
lakesDo();
const RIVD = new Float32Array(NN).fill(1e4), RIVL = new Float32Array(NN), RIVS = new Float32Array(NN);
for (const v of Y.RIVERS) { const L = RP[v.id], M = 190; for (let i = 0; i < v.pts.length - 1; i++) { const [ax, az] = v.pts[i], [bx, bz] = v.pts[i + 1], dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz; stamp(Math.min(ax, bx) - M, Math.max(ax, bx) + M, Math.min(az, bz) - M, Math.max(az, bz) + M, (k, x, z) => { const t = clamp(((x - ax) * dx + (z - az) * dz) / l2), d = hyp(x - ax - dx * t, z - az - dz * t) + 3 * noise(x * 0.03, z * 0.03) - lerp(v.widths[i], v.widths[i + 1], t) / 2; if (d < RIVD[k]) { RIVD[k] = d; RIVL[k] = lerp(L[i], L[i + 1], t); RIVS[k] = steep[v.id] * (v.id === 'silverrun' && RIVL[k] > 90 ? 1.6 : 1) + (v.kind === 'lava' ? 0 : 0); } }); } }
for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const k = j * N + i, d = RIVD[k]; if (d > 185) continue; const L = RIVL[k], n = 0.75 + 0.6 * fbm(X(i) * 0.012, X(j) * 0.012, 2); if (WD[k] < 0 && WL[k] > L - 0.6) continue; if (d < 0) { const dep = Math.min(3.2, 0.7 - d * 0.32); H[k] = L <= 0.05 ? Math.min(H[k], -dep) : Math.min(H[k], L - dep); if (H[k] < L - dep - 3) H[k] = L - dep; } else { const cap = L + 0.4 + d * RIVS[k] * n * 0.55 + (d > 14 ? (d - 14) * RIVS[k] * n * 0.75 : 0); H[k] = Math.min(H[k], lerp(cap, H[k], smooth(90, 185, d))); if (L > 0.3 && H[k] < L + 0.5) H[k] = lerp(L + 0.5, H[k], smooth(4, clamp((L - H[k]) * 5, 30, 170), d)); } if (d < WD[k]) { WD[k] = d; WL[k] = L; } }
for (const l of Y.LAKES) { if (l.lv === undefined || l.kind === 'lava' || l.kind === 'ice') continue; const M = Math.max(l.rx, l.rz) * 1.5; stamp(l.x - M, l.x + M, l.z - M, l.z + M, (k, x, z) => { const d = (lakeR(l, x, z) - 1) * Math.min(l.rx, l.rz); if (d >= 0 && d < 22 && RIVD[k] > 5) H[k] = Math.max(H[k], lerp(l.lv + 0.65, H[k], smooth(12, 22, d))); }); }
log('rivers');

// ---- Flat places -------------------------------------------------------------------------
const flats = [];
for (const s of Y.SITES) if (!['hollowdeep', 'skyshards', 'halo'].includes(s.id)) flats.push({ ...s, b: s.r > 200 ? 170 : 120 });
for (const [k, a] of Object.entries(Y.ARENAS)) if (!a.isle && k !== 'halo') flats.push({ ...a, id: k, b: k === 'fire' ? 22 : k === 'ice' ? 60 : k === 'dark' ? 26 : k === 'earth' ? 34 : 80 });
for (const s of Y.SPOTS.map((q) => (q.bed ? { ...q, ...q.bed } : q))) { let m = 0, n = 0; for (let a = 0; a < 6.28; a += 0.4) for (const q of [0.3, 0.8, 1.2]) { m += get(s.x + Math.cos(a) * s.r * q, s.z + Math.sin(a) * s.r * q); n++; } const h = s.h ?? Math.max(1.5, m / n); s.h = h; meta.spots[s.id] = +h.toFixed(2); flats.push({ ...s, h, b: s.r * 1.6 + 14 }); }
for (const a of Object.entries(Y.ARENAS)) void a;
const flatten = (soft) => { for (const f of flats) { const M = f.r + f.b * 1.4; stamp(f.x - M, f.x + M, f.z - M, f.z + M, (k, x, z) => { const d = hyp(x - f.x, z - f.z), dd = d <= f.r ? 0 : Math.max(0, d - f.r + (d - f.r > 4 ? f.b * 0.32 * noise(x * 0.011, z * 0.011) * smooth(4, 30, d - f.r) : 0)); if (RIVD[k] < 3 || (WD[k] < 2 && dd > 0)) return; const w = Math.max(f.b * 0.5, Math.min(f.b, Math.abs(H[k] - f.h) * 1.7 + 10)); if (dd < w) H[k] = lerp(f.h, H[k], soft && d > f.r ? smooth(0, w, dd) : d <= f.r ? 0 : smooth(0, w, dd)); }); } };
flatten(true);
// ---- Hollowdeep: roads that go under the range become tunnels -------------------------------
const CV = Y.CAVE, CN = 360, cc = CV.half * 2 / CN, cx0 = CV.x - CV.half, cz0 = CV.z - CV.half, HOL = R.hollowdeep.site, under = (x, z) => hyp(x - R.hollowdeep.x, z - R.hollowdeep.z) < 700;
const mouthOf = {}; for (const r of Y.ROADS) if (r.id.startsWith('hollow')) { const ends = r.pts.length; let from = ends, i0 = 0; { const m = Y.CAVE_MOUTHS[r.id === 'hollowwest' ? 0 : 1]; let b = 1e9; r.pts.forEach(([x, z], i) => { const d = hyp(x - m.x, z - m.z); if (d < b) { b = d; i0 = Math.max(0, i - 2); } }); } for (let i = i0; i < ends; i++) { const [x, z] = r.pts[i]; if (under(x, z) && get(x, z) > (r.id === 'hollowwest' ? 116 : 98)) { from = i; break; } } mouthOf[r.id] = from; }
// ---- Roads -------------------------------------------------------------------------------
const RD = new Float32Array(NN).fill(1e4), RH = new Float32Array(NN), RX = new Uint8Array(NN); const roadH = {};
for (const r of Y.ROADS) {
  let pts = r.pts; const cut = mouthOf[r.id]; const n = pts.length - 1, ph = pts.map(([x, z]) => Math.max(1.4, get(x, z))), fix = pts.map(([x, z]) => { const f = flats.find((q) => hyp(x - q.x, z - q.z) < q.r + 2); if (f) return f.h; const q = hyp(x - Y.HALO.x, z - Y.HALO.z); if (q < 400) return 90; const c = hyp(x - Y.CRATER.x, z - Y.CRATER.z); return c < 256 ? 333 : null; }); if (r.id === 'stones') pts.forEach(([x, z], i) => { const l = Y.LAKES.find((q) => q.id === 'blacktarn'); if (fix[i] === null && lakeR(l, x, z) < 0.98) fix[i] = l.lv + 1.1; });
  if (cut !== undefined) for (let i = cut; i <= n; i++) { const t = (i - cut) / (n - cut); ph[i] = lerp(ph[Math.max(0, cut - 1)], HOL.h, smooth(0, 0.85, t)); if (hyp(pts[i][0] - HOL.x, pts[i][1] - HOL.z) < HOL.r) fix[i] = HOL.h; }
  const low = pts.map(([x, z]) => { const k = clamp(((z + W / 2) / cell) | 0, 0, N - 1) * N + clamp(((x + W / 2) / cell) | 0, 0, N - 1); return RIVD[k] < 14 && !(RIVL[k] > 3 && hyp(x - Y.CRATER.x, z - Y.CRATER.z) < 1150) ? RIVL[k] + 4.2 : WD[k] < 4 ? WL[k] + 1.4 : 1.4; });
  for (let i = 0; i <= n; i++) if (fix[i] !== null) ph[i] = fix[i]; const sm = 0.155 * 12;
  for (let q = 0; q < 26; q++) for (let i = 1; i < n; i++) if (fix[i] === null) ph[i] = Math.max(low[i], (ph[i - 1] + ph[i] + ph[i + 1]) / 3);
  const lenA = n; let need = 0; { let li = -1; for (let i = 0; i <= n; i++) if (fix[i] !== null) { if (li >= 0 && i - li > 1) need = Math.max(need, Math.abs(fix[i] - fix[li]) / (i - li)); li = i; } } void lenA; const S = Math.max(sm, need * 1.12);
  for (let q = 0; q < 8; q++) { for (let i = 1; i <= n; i++) if (fix[i] === null) ph[i] = clamp(ph[i], ph[i - 1] - S, ph[i - 1] + S); for (let i = n - 1; i >= 0; i--) if (fix[i] === null) ph[i] = clamp(ph[i], ph[i + 1] - S, ph[i + 1] + S); for (let i = 1; i < n; i++) if (fix[i] === null) ph[i] = Math.max(low[i], (ph[i - 1] + 2 * ph[i] + ph[i + 1]) / 4); }
  roadH[r.id] = ph; meta.roads[r.id] = { h: ph.map((q) => +q.toFixed(2)), cave: cut === undefined ? -1 : cut }; let worst = 0, wi = 0; for (let i = 1; i <= n; i++) if (Math.abs(ph[i] - ph[i - 1]) / 12 > worst) { worst = Math.abs(ph[i] - ph[i - 1]) / 12; wi = i; } if (worst > 0.17) console.log('  steep road', r.id, (worst * 100).toFixed(0) + '%', '@', pts[wi].map((q) => (q / U + 40).toFixed(1)).join(','), 'from', ph[wi - 1].toFixed(0), 'to', ph[wi].toFixed(0));
  const M = 60, last = cut === undefined ? n : Math.min(n, cut + 1); for (let i = 0; i < last; i++) { const [ax, az] = pts[i], [bx, bz] = pts[i + 1], dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz || 1; stamp(Math.min(ax, bx) - M, Math.max(ax, bx) + M, Math.min(az, bz) - M, Math.max(az, bz) + M, (k, x, z) => { const t = clamp(((x - ax) * dx + (z - az) * dz) / l2), d = hyp(x - ax - dx * t, z - az - dz * t) - r.w / 2; if (d < RD[k]) { RD[k] = d; RH[k] = lerp(ph[i], ph[i + 1], t); RX[k] = r.id === 'stones' ? 1 : r.id === 'forge' ? 2 : 0; } }); }
}
for (const b of Y.BRIDGES) { const r = Y.ROADS.find((q) => q.id === b.road); let bi = 0, bd = 1e9; r.pts.forEach(([x, z], i) => { const d = hyp(x - b.x, z - b.z); if (d < bd) { bd = d; bi = i; } }); meta.bridges[b.id] = +roadH[b.road][bi].toFixed(2); }
for (let k = 0; k < NN; k++) if (RD[k] < 58) { const dif = Math.abs(H[k] - RH[k]), w = RX[k] === 1 && WD[k] < 0 ? 3 + dif * 0.7 : clamp(6 + dif * 1.5, 6, 54); let h = lerp(RH[k], H[k], smooth(1.4, 1.4 + w, RD[k])); if ((RIVD[k] < 6 || WD[k] < 1) && !(RX[k] && RIVD[k] > 6)) h = lerp(H[k], h, smooth(-0.5, 6, Math.min(RIVD[k], WD[k] + 5))) ; H[k] = h; }
flatten(true);
{ // canals, dam seat, lava causeway edge
  for (const c of Y.CANALS) for (let i = 0; i < c.pts.length - 1; i++) { const [ax, az] = c.pts[i], [bx, bz] = c.pts[i + 1], dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz; stamp(Math.min(ax, bx) - 20, Math.max(ax, bx) + 20, Math.min(az, bz) - 20, Math.max(az, bz) + 20, (k, x, z) => { const t = clamp(((x - ax) * dx + (z - az) * dz) / l2), d = hyp(x - ax - dx * t, z - az - dz * t) - c.w / 2; if (d < 2) H[k] = Math.min(H[k], lerp(-3.2, H[k], smooth(-2, 2, d))); }); }
}
log('roads');
// ---- Caves -------------------------------------------------------------------------------
const CF = new Float32Array(CN * CN).fill(1), CC = new Float32Array(CN * CN).fill(0);
{
  const rooms = [[29.4, 24.6, 205, 46, 74], [29.8, 22.4, 120, 42, 64], [31.8, 22.2, 110, 40, 44], [27.2, 22.8, 125, 50, 50], [28.6, 27.4, 90, 58, 34], [32, 24.9, 80, 52, 34], [26.6, 25, 70, 58, 30], [30.8, 20.4, 85, 44, 36], [27.6, 20.4, 80, 54, 34]].map(([a, b, r, f, c]) => [...P(a, b), r, f, c]);
  const tun = []; for (const r of Y.ROADS) if (mouthOf[r.id] !== undefined) for (let i = Math.max(0, mouthOf[r.id] - 5); i < r.pts.length - 1; i++) tun.push([...r.pts[i], ...r.pts[i + 1], roadH[r.id][i], roadH[r.id][i + 1], 15, 19]);
  const link = (a, b, w, c) => { const [ax, az, , af] = rooms[a], [bx, bz, , bf] = rooms[b]; const m = [(ax + bx) / 2 + (bz - az) * 0.18, (az + bz) / 2 - (bx - ax) * 0.18]; for (let i = 0; i < 10; i++) { const q = (t) => [lerp(lerp(ax, m[0], t), lerp(m[0], bx, t), t), lerp(lerp(az, m[1], t), lerp(m[1], bz, t), t)]; const u = q(i / 10), v = q((i + 1) / 10); tun.push([...u, ...v, lerp(af, bf, i / 10), lerp(af, bf, (i + 1) / 10), w, c]); } };
  link(0, 1, 34, 34); link(1, 2, 22, 22); link(0, 3, 26, 24); link(1, 7, 18, 20); link(3, 8, 16, 18); link(2, 5, 16, 18); link(3, 6, 15, 18); link(7, 2, 14, 16);
  { const m = Y.CAVE_MOUTHS[2]; const [ax, az, , af] = rooms[4]; const h = get(m.x, m.z + 60); meta.southMouth = +h.toFixed(2); for (let i = 0; i < 14; i++) { const q = (t) => [lerp(m.x, ax, t) + 26 * Math.sin(t * 6.28), lerp(m.z + 70, az, t)]; tun.push([...q(i / 14), ...q((i + 1) / 14), lerp(h, af, smooth(0.2, 1, i / 14)), lerp(h, af, smooth(0.2, 1, (i + 1) / 14)), 14, 18]); } link(4, 0, 24, 26); }
  const sk = Y.LAKES.find((l) => l.id === 'skylight'); sk.lv = 40.2; const pools = [[31.8, 22.2, 74, 38], [27.2, 22.8, 60, 47.4], [30.8, 20.4, 52, 41.5]].map(([a, b, r, l]) => [...P(a, b), r, l]); meta.cavePools = [[sk.x, sk.z, sk.rx, 40.2], ...pools].map((q) => q.map((v) => +v.toFixed(1)));
  for (let j = 0; j < CN; j++) for (let i = 0; i < CN; i++) {
    const x = cx0 + (i + 0.5) * cc, z = cz0 + (j + 0.5) * cc, k = j * CN + i, nx = x + 16 * noise(x * 0.02, z * 0.02), nz = z + 16 * noise(x * 0.02 + 5, z * 0.02); let s = -1e9, fw = 0, ff = 0, cc2 = 0, onp = 1e9;
    const add = (d, f, c, w) => { s = smax(s, d, 14); const g = Math.exp(clamp(d / 16, -30, 6)) * w; fw += g; ff += f * g; cc2 += c * g; };
    for (const [a, b, r, f, c] of rooms) add(r - hyp(nx - a, nz - b) + 26 * fbm(x * 0.011, z * 0.011, 3), f, c, 1);
    for (const [ax, az, bx, bz, fa, fb, w, c] of tun) { const dx = bx - ax, dz = bz - az, t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz || 1)), d0 = hyp(x - ax - dx * t, z - az - dz * t); if (d0 > 160) continue; const d = w + 5 * noise(x * 0.05, z * 0.05) - d0; add(d, lerp(fa, fb, t), c, 2.2); onp = Math.min(onp, d0); }
    if (s < -14) { CF[k] = 1; CC[k] = 0; continue; } const f0 = ff / fw + 3.4 * fbm(x * 0.018, z * 0.018, 3) * smooth(6, 34, onp) * smooth(R.hollowdeep.site.r - 4, R.hollowdeep.site.r + 40, hyp(x - HOL.x, z - HOL.z)), ch = cc2 / fw, sp = Math.max(0, noise(x * 0.055, z * 0.055 + 4)) ** 2 * 0.5 + 0.16 * fbm(x * 0.03, z * 0.03 + 9, 3), W2 = Math.min(26, 10 + ch * 0.3), q = clamp(1 - s / W2, 0, 1.4), mid = f0 + ch * 0.42;
    let f = f0 + (mid - f0) * q ** 3.2, c = f0 + ch * (1 - 0.5 * sp) * (0.82 + 0.26 * smooth(0, 90, s)) ; c = c - (c - mid) * q ** 2; for (const [a, b, r, l] of [[sk.x, sk.z, sk.rx, 40.2], ...pools]) { const d = hyp(x - a, z - b) + 12 * noise(x * 0.03, z * 0.03); f = Math.min(f, lerp(l - 4, f, smooth(r - 26, r + 12, d))); } if (hyp(x - HOL.x, z - HOL.z) < HOL.r) f = HOL.h; CF[k] = f; CC[k] = c;
  }
  const cg = (a, x, z) => { const u = clamp((x - cx0) / cc - 0.5, 0, CN - 1.01), v = clamp((z - cz0) / cc - 0.5, 0, CN - 1.01), i = u | 0, j = v | 0, p = u - i, q = v - j; return (a[j * CN + i] * (1 - p) + a[j * CN + i + 1] * p) * (1 - q) + (a[(j + 1) * CN + i] * (1 - p) + a[(j + 1) * CN + i + 1] * p) * q; };
  // The Skylight: a round shaft from the top of the range down to the pool
  const S = Y.SKYLIGHT; stamp(S.x - 160, S.x + 160, S.z - 160, S.z + 160, (k, x, z) => { const d = hyp(x - S.x, z - S.z) + 9 * noise(x * 0.03, z * 0.03) + 4 * noise(x * 0.09, z * 0.09), f = cg(CF, x, z); H[k] = lerp(f, H[k] - 12 * smooth(150, 70, d), smooth(S.r - 6, S.r + 15, d)); });
}
log('caves');

// ---- Ground maps -------------------------------------------------------------------------
const M = 1024, ms = N / M, c1 = new Uint8Array(M * M * 4), c2 = new Uint8Array(M * M * 4), b255 = (v) => Math.round(clamp(v) * 255);
const FOREST = { halo: 0.02, cinderhorn: 0.05, frostmantle: 0.3, stormbreak: 0.34, empire: 0.26, elderwood: 1, duskmoor: 0.16, goldgrass: 0.1, cogspire: 0.16, bloomvale: 0.34, mirefen: 0.82, sunscar: 0.02, lanternport: 0.3, hollowdeep: 0.45, coral: 0.4, deep: 0, skyshards: 0 };
const clearings = [...flats.map((f) => [f.x, f.z, f.r + 10]), [Y.HALO.x, Y.HALO.z, 560]];
for (let j = 0; j < M; j++) for (let i = 0; i < M; i++) {
  const o = (j * M + i) * 4, k = Math.min(N - 1, Math.floor((j + 0.5) * ms)) * N + Math.min(N - 1, Math.floor((i + 0.5) * ms)), x = (i + 0.5) * W / M - W / 2, z = (j + 0.5) * W / M - W / 2, h = H[k]; const gx = (get(x + 5, z) - get(x - 5, z)) / 10, gz = (get(x, z + 5) - get(x, z - 5)) / 10, sl = hyp(gx, gz), bl = RBL[k] / 255, w = (n) => (RID[k] === ID[n] ? 1 - bl : 0) + (RID2[k] === ID[n] ? bl : 0);
  let snow = 0, heat = 0, wet = 0, patch = 0, flower = 0; const n1 = fbm(x * 0.004, z * 0.004 + 31, 4), n2 = fbm(x * 0.013 + 4, z * 0.013, 3), rd = RD[k], wd = Math.min(WD[k], RIVD[k]);
  let f = FOREST[IDS[RID[k]]] * (1 - bl) + FOREST[IDS[RID2[k]]] * bl; f = clamp((f * 1.55 + n1 * 0.8 + n2 * 0.35 - 0.42) * 2.2) * smooth(0.02, 0.2, f + 0.02 + n1 * 0.05); f *= smooth(0.85, 0.45, sl) * smooth(1.4, 3, h + (RID[k] === ID.mirefen ? 1.6 : 0)) * smooth(2, 9, rd) * smooth(0, 9, wd); for (const [a, b, r] of clearings) { const d = hyp(x - a, z - b); if (d < r + 26) f *= smooth(r, r + 26, d + 10 * n2); }
  const fr = w('frostmantle'); snow = clamp(fr * 1.5 - 0.1 + n2 * 0.25) * smooth(0.0, 5, h - 1.5) * smooth(60, 170, h + 60 * n1 + fr * 60); snow = Math.max(snow, smooth(330, 420, h + 50 * n1) * (1 - w('cinderhorn') * 1.6)); snow = clamp(snow); f *= 1 - 0.9 * smooth(300, 420, h + 40 * n2);
  const lv = Y.LAKES.find((l) => l.id === 'crater'), cd = hyp(x - lv.x, z - lv.z); let ld = Math.max(0, cd - lv.rx); for (const v of Y.RIVERS) if (v.kind === 'lava') { const d = RIVD[k]; if (w('cinderhorn') > 0.3 && d < 200) ld = Math.min(ld, Math.max(0, d)); } heat = w('cinderhorn') > 0.02 ? smooth(160, 0, ld) : 0; f *= 1 - heat;
  wet = clamp(smooth(8.6, 13, FLOW[k]) * 0.6 + smooth(26, 2, wd) + smooth(3.2, 0.5, h) * 0.6 * (h > -1) + w('mirefen') * 0.4);
  patch = smooth(-0.12, 0.3, n1 + 0.5 * n2); flower = clamp((w('bloomvale') * 1.5 + w('goldgrass') * 0.45 + w('empire') * 0.2 + w('halo') * 0.35 + w('elderwood') * 0.25) * smooth(0.02, 0.4, fbm(x * 0.007 + 50, z * 0.007, 3) + 0.12)) * (1 - f) * smooth(0.5, 0.2, sl);
  const bare = clamp(smooth(0.45, 0.95, sl) + clamp(SED[k] * 0.12) * 0.5);
  const sea = land[k] ? 0 : smooth(30, 420, outer[k]) * lerp(1, 0.35, w('coral')) ;
  c1[o] = b255(f); c1[o + 1] = b255(snow); c1[o + 2] = b255(wet); c1[o + 3] = b255(bare); c2[o] = b255(patch); c2[o + 1] = b255(heat); c2[o + 2] = b255(flower); c2[o + 3] = b255(sea);
}
log('ground maps');
let mx = -1e9, mn = 1e9, la = 0; for (let k = 0; k < NN; k++) { if (H[k] > mx) mx = H[k]; if (H[k] < mn) mn = H[k]; if (H[k] > 0) la++; } console.log('height', mn.toFixed(0), 'to', mx.toFixed(0), 'land', (la * cell * cell / 1e6).toFixed(1), 'km2');
for (const l of Y.LAKES) meta.lakes[l.id] = +(l.lv ?? l.level).toFixed(2);

// ---- Write -------------------------------------------------------------------------------
if (N === 2048 || !PREVIEW) {
  const q16 = (A, n, lo, hi) => { const hb = new Uint8Array(n * n), lb = new Uint8Array(n * n), v = new Uint16Array(n * n); for (let k = 0; k < n * n; k++) v[k] = Math.round(clamp((A[k] - lo) / (hi - lo)) * 65535); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = j * n + i, a = i ? v[k - 1] : j ? v[k - n] : 0, b = i && j ? v[k - n] : a, c = i && j ? v[k - n - 1] : a, d = (v[k] - (a + b - c)) & 65535, z = d < 32768 ? d * 2 : (65535 - d) * 2 + 1; hb[k] = z >> 8; lb[k] = z & 255; } return [hb, lb]; };
  const delta = (A, ch) => { const n = A.length / ch, o = new Uint8Array(A.length); for (let c = 0; c < ch; c++) { let p = 0; for (let k = 0; k < n; k++) { const v = A[k * ch + c]; o[c * n + k] = (v - p) & 255; p = v; } } return o; };
  const idn = 1024, ida = new Uint8Array(idn * idn * 3); for (let j = 0; j < idn; j++) for (let i = 0; i < idn; i++) { const k = Math.floor((j + 0.5) * N / idn) * N + Math.floor((i + 0.5) * N / idn), o = (j * idn + i) * 3; ida[o] = RID[k]; ida[o + 1] = RID2[k]; ida[o + 2] = RBL[k] >> 1; }
  const parts = { h: q16(H, N, -230, 800), cf: q16(CF, CN, -20, 200), cc: q16(CC, CN, -20, 200), id: [delta(ida, 3)], c1: [delta(c1, 4)], c2: [delta(c2, 4)] }; const list = []; meta.parts = {}; let off = 0; for (const [n, a] of Object.entries(parts)) { meta.parts[n] = off; for (const b of a) { list.push(Buffer.from(b.buffer, b.byteOffset, b.byteLength)); off += b.length; } }
  meta.n = N; meta.cave = { n: CN, x: cx0, z: cz0, cell: cc }; meta.range = [-230, 800]; meta.caveRange = [-20, 200]; meta.ids = IDS; meta.version = Date.now().toString(36);
  const gz = zlib.gzipSync(Buffer.concat(list), { level: 9 }); fs.mkdirSync(path.join(ROOT, 'tools/land'), { recursive: true }); fs.writeFileSync(path.join(ROOT, 'tools/land/base.bin'), gz); fs.writeFileSync(path.join(ROOT, 'tools/land/base.json'), JSON.stringify(meta)); log('now run node tools/sculpt.mjs; wrote ' + (gz.length / 1e6).toFixed(2) + ' MB');
}
if (PREVIEW) {
  const V = 1600, px = Buffer.alloc((V * 3 + 1) * V), tone = { halo: [214, 200, 150], cinderhorn: [74, 58, 56], frostmantle: [225, 234, 242], stormbreak: [96, 122, 96], empire: [180, 170, 112], elderwood: [58, 98, 52], duskmoor: [98, 94, 112], goldgrass: [198, 172, 82], cogspire: [128, 124, 104], bloomvale: [150, 176, 92], mirefen: [92, 112, 66], sunscar: [220, 178, 112], lanternport: [170, 160, 104], hollowdeep: [132, 122, 130], coral: [240, 224, 170], deep: [120, 120, 120], skyshards: [120, 160, 110] };
  for (let j = 0; j < V; j++) { px[j * (V * 3 + 1)] = 0; for (let i = 0; i < V; i++) { const x = (i + 0.5) * W / V - W / 2, z = (j + 0.5) * W / V - W / 2, k = Math.floor((j + 0.5) * N / V) * N + Math.floor((i + 0.5) * N / V), h = H[k], e = 5, gx = (get(x + e, z) - get(x - e, z)) / (2 * e), gz = (get(x, z + e) - get(x, z - e)) / (2 * e), sh = clamp((0.62 + gx * 0.75 + gz * 0.75) / Math.sqrt(1 + gx * gx + gz * gz), 0.08, 1.5); let c; if (h <= 0) { const t = Math.exp(h * 0.09), t2 = Math.exp(h * 0.012); c = [20 + 70 * t, 60 * t2 + 130 * t, 90 * t2 + 105 * t]; } else { const a = tone[IDS[RID[k]]], b = tone[IDS[RID2[k]]], bl = RBL[k] / 255, m = Math.floor((j + 0.5) * M / V) * M + Math.floor((i + 0.5) * M / V); c = a.map((v, q) => lerp(v, b[q], bl)); const sl = hyp(gx, gz); c = c.map((v, q) => lerp(v, [118, 108, 100][q], smooth(0.6, 1.1, sl) * 0.6)); c = c.map((v, q) => lerp(v, [34, 66, 34][q], c1[m * 4] / 255 * 0.6)); c = c.map((v, q) => lerp(v, [244, 248, 252][q], c1[m * 4 + 1] / 255)); c = c.map((v, q) => lerp(v, [214, 120, 150][q], c2[m * 4 + 2] / 255 * 0.3)); if (h < 2.6) c = [232, 214, 164]; c = c.map((v) => v * sh * 1.25); } const wd = Math.min(WD[k], RIVD[k]); if (wd < 0 && h > -1) c = c2[(Math.floor((j + 0.5) * M / V) * M + Math.floor((i + 0.5) * M / V)) * 4 + 1] > 150 ? [255, 120, 30] : [50, 120, 165]; if (RD[k] < 1.5) c = [120, 84, 50]; const o = j * (V * 3 + 1) + 1 + i * 3; for (let q = 0; q < 3; q++) px[o + q] = clamp(c[q], 0, 255); } }
  for (const f of [...flats]) for (let a = 0; a < 6.283; a += 0.02) { const i = Math.round((f.x + Math.cos(a) * f.r + W / 2) / W * V), j = Math.round((f.z + Math.sin(a) * f.r + W / 2) / W * V); if (i >= 0 && j >= 0 && i < V && j < V) { const o = j * (V * 3 + 1) + 1 + i * 3; px[o] = 220; px[o + 1] = 40; px[o + 2] = 40; } }
  writePNG(PREVIEW, V, V, px); log('preview');
}
export function writePNG(file, w, h, raw) { const crcT = new Int32Array(256).map((_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c; }), crc = (b) => { let c = -1; for (const v of b) c = crcT[(c ^ v) & 255] ^ (c >>> 8); return (c ^ -1) >>> 0; }, chunk = (t, d) => { const b = Buffer.alloc(12 + d.length); b.writeUInt32BE(d.length, 0); b.write(t, 4); d.copy(b, 8); b.writeUInt32BE(crc(b.subarray(4, 8 + d.length)), 8 + d.length); return b; }, hd = Buffer.alloc(13); hd.writeUInt32BE(w, 0); hd.writeUInt32BE(h, 4); hd[8] = 8; hd[9] = 2; fs.writeFileSync(file, Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', hd), chunk('IDAT', zlib.deflateSync(raw, { level: 5 })), chunk('IEND', Buffer.alloc(0))])); }
