// Draws the map of the world from the real shape of the land: region colours, soft relief, engraved contour lines, and rings of ripples along the coast.
// Lands you have not walked in yet stay an engraving on dark enamel.
import { rosette, rgb } from './art.js';
import * as Y from '../world/layout.js';

const S = 1024, W = Y.WORLD, IDS = Y.REGION_LIST.map((r) => r.id), clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x), smooth = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const breath = (ms = 7) => { let t = performance.now(); return () => (performance.now() - t < ms ? null : new Promise((r) => setTimeout(() => { t = performance.now(); r(); }, 0))); };
const hash = (i, j) => { let h = (i * 374761393 + j * 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };

export class Chart {
  constructor(g) { this.g = g; this.size = S; }
  /** Heights and regions, from the running world or from its file. */
  async land() {
    const w = this.g.world || {}, L = Object.values(w).find((v) => v && v.H instanceof Float32Array && v.id && v.N); if (L) return { H: L.H, N: L.N, id: L.id, M: L.M || 1024, ch: L.id.length / ((L.M || 1024) ** 2) };
    const [m, r] = await Promise.all([fetch('assets/world/world.json').then((q) => q.json()), fetch('assets/world/world.bin')]); if (!r.ok) throw new Error('no world.bin'); const b = new Uint8Array(await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), n = m.n, nn = n * n, v = new Uint16Array(nn), o = new Float32Array(nn), [lo, hi] = m.range, s = (hi - lo) / 65535, off = m.parts.h, rest = breath(12);
    for (let j = 0, k = 0; j < n; j++) { for (let i = 0; i < n; i++, k++) { const z = (b[off + k] << 8) | b[off + nn + k], d = z & 1 ? -((z + 1) >> 1) : z >> 1, p = i ? (j ? v[k - 1] + v[k - n] - v[k - n - 1] : v[k - 1]) : j ? v[k - n] : 0; o[k] = lo + (v[k] = p + d) * s; } if (j % 64 === 0) await rest(); }
    const M = 1024, id = new Uint8Array(M * M); let p = 0; for (let k = 0, q = m.parts.id; k < M * M; k++) id[k] = p = (p + b[q + k]) & 255; return { H: o, N: n, id, M, ch: 1 };
  }
  async prepare() {
    const L = await this.land(), rest = breath(), N = L.N, q = N / S, H = (this.H = new Float32Array(S * S)), id = (this.id = new Uint8Array(S * S)); let LOOK = {}; try { LOOK = (await import('../world/regions.js')).LOOK || {}; } catch (e) { /* plain tones */ }
    for (let j = 0; j < S; j++) { for (let i = 0; i < S; i++) { const a = Math.min(N - 2, (i * q) | 0), b = Math.min(N - 2, (j * q) | 0), k = b * N + a; H[j * S + i] = q >= 2 ? (L.H[k] + L.H[k + 1] + L.H[k + N] + L.H[k + N + 1]) / 4 : L.H[k]; id[j * S + i] = L.id[(((j / S * L.M) | 0) * L.M + ((i / S * L.M) | 0)) * L.ch]; } if (j % 16 === 0) await rest(); }
    // how far every point of the sea is from land, and every point of land from the sea
    const D = (this.D = new Float32Array(S * S)); for (let k = 0; k < S * S; k++) D[k] = H[k] > 0.4 ? 0 : 1e6; const pass = async (f) => { for (let j = 1; j < S - 1; j++) { for (let i = 1; i < S - 1; i++) { const k = f ? j * S + i : (S - 1 - j) * S + S - 1 - i, s = f ? 1 : -1; let d = D[k]; d = Math.min(d, D[k - s] + 1, D[k - s * S] + 1, D[k - s * S - s] + 1.414, D[k - s * S + s] + 1.414); D[k] = d; } if (j % 32 === 0) await rest(); } }; await pass(true); await pass(false);
    const tone = IDS.map((n) => { const l = LOOK[n]; if (!l) { const w = (this.g.data.world?.regions || []).find((r) => Y.REGIONS[n].name === r.name); return [w?.tone || '#8f9a6a', w?.tone || '#8f9a6a', '#6d7a50'].map(rgb); } return [l.a[0], l.b[0], l.canopy].map(rgb); }), wood = { elderwood: 0.85, mirefen: 0.5, bloomvale: 0.22, duskmoor: 0.18, empire: 0.16, goldgrass: 0.08, stormbreak: 0.2, lanternport: 0.14, cogspire: 0.1, frostmantle: 0.1 };
    this.land3 = new Uint8ClampedArray(S * S * 3); this.dim3 = new Uint8ClampedArray(S * S * 3); const A = this.land3, B = this.dim3, step = 46;
    for (let j = 0; j < S; j++) {
      for (let i = 0; i < S; i++) {
        const k = j * S + i, h = H[k], x1 = i < S - 1 ? H[k + 1] : h, x0 = i ? H[k - 1] : h, z1 = j < S - 1 ? H[k + S] : h, z0 = j ? H[k - S] : h, gx = (x1 - x0) / 16, gz = (z1 - z0) / 16, r = id[k], T = tone[r] || tone[0], g1 = hash(i, j); let R, G2, Bl, r2, g2, b2;
        if (h > 0.4) {
          const lit = clamp(0.94 - gx * 0.95 - gz * 0.85, 0.42, 1.5), n = hash(i >> 2, j >> 2) * 0.5 + hash(i >> 4, j >> 4) * 0.5, m = smooth(0.42, 0.62, n); let c = [0, 1, 2].map((q2) => T[0][q2] + (T[1][q2] - T[0][q2]) * m * 0.7); const w = wood[IDS[r]] || 0; if (w && hash((i >> 1) + 77, j >> 1) < w && Math.hypot(gx, gz) < 0.7 && h > 3) { const s = hash(i, j + 5) > 0.45 ? 1 : 0.82; c = T[2].map((v, q2) => v * s * 0.8 + c[q2] * 0.2); }
          const snow = (IDS[r] === 'frostmantle' ? smooth(120, 250, h) : IDS[r] === 'stormbreak' ? smooth(270, 330, h) : 0) * (1 - smooth(0.9, 1.6, Math.hypot(gx, gz)) * 0.5); if (snow) c = c.map((v, q2) => v + ([240, 246, 255][q2] - v) * snow); const beach = 1 - smooth(1.2, 3.4, h); if (beach > 0 && !['mirefen', 'cinderhorn'].includes(IDS[r])) c = c.map((v, q2) => v + ([236, 214, 164][q2] - v) * beach * 0.8);
          const line = Math.floor(h / step) !== Math.floor(x1 / step) || Math.floor(h / step) !== Math.floor(z1 / step) ? 0.86 : 1, k2 = lit * line * 1.03 + g1 * 0.03; R = c[0] * k2 * 1.04 + 8; G2 = c[1] * k2 + 5; Bl = c[2] * k2 * 0.96 + 6; const e = 0.62 + lit * 0.36, cl = line < 1 ? 1.42 : 1; r2 = 52 * e * cl; g2 = 43 * e * cl; b2 = 66 * e * cl;
        } else {
          const d = D[k], deep = smooth(0, 120, -h), reef = IDS[r] === 'coral' ? smooth(-16, -4, h) : 0, ring = d < 46 ? Math.abs(((d + 2.6 * Math.sin(i * 0.021) * Math.cos(j * 0.017)) % 9) - 4.5) < 0.62 ? (1 - d / 46) * 0.34 : 0 : 0; R = 74 - deep * 46 + reef * 40 + ring * 190; G2 = 154 - deep * 92 + reef * 32 + ring * 90; Bl = 172 - deep * 74 + reef * 6 + ring * 66; const near = Math.exp(-d / 5); R += near * 74; G2 += near * 52; Bl += near * 28; r2 = 27 + ring * 120 + near * 14; g2 = 23 + ring * 100 + near * 12; b2 = 39 + ring * 104 + near * 16;
          if (d < 1.6) { R = 240; G2 = 222; Bl = 176; r2 = 196; g2 = 174; b2 = 128; }
        }
        A[k * 3] = R; A[k * 3 + 1] = G2; A[k * 3 + 2] = Bl; B[k * 3] = r2; B[k * 3 + 1] = g2; B[k * 3 + 2] = b2;
      }
      if (j % 6 === 0) await rest();
    }
    this.ready = true;
  }
  /** known: function(region id) -> has the player been there. Paints the finished picture. */
  async paint(known) {
    if (this.job) { this.again = known; await this.job; return this.canvas; } this.job = (async () => { if (!this.ready) await this.prepare(); do { this.again = null; await this.ink(known); if (this.again) known = this.again; } while (this.again); })(); try { await this.job; } finally { this.job = null; } return this.canvas;
  }
  async ink(known) {
    const rest = breath(), c = document.createElement('canvas'); c.width = c.height = S; const x = c.getContext('2d'), im = x.createImageData(S, S), o = im.data, A = this.land3, B = this.dim3, id = this.id, see = IDS.map((n) => (known(n) ? 1 : 0)), all = see.every(Boolean), F = new Float32Array(S * S); for (let k = 0; k < S * S; k++) F[k] = see[id[k]];
    // soft edge between known and unknown land
    if (!all) { const T = new Float32Array(S * S), R = 14, w = R * 2 + 1; for (let j = 0; j < S; j++) { let s = 0; for (let i = -R; i <= R; i++) s += F[j * S + clamp(i, 0, S - 1)]; for (let i = 0; i < S; i++) { T[j * S + i] = s / w; s += F[j * S + Math.min(S - 1, i + R + 1)] - F[j * S + Math.max(0, i - R)]; } if (j % 32 === 0) await rest(); } for (let i = 0; i < S; i++) { let s = 0; for (let j = -R; j <= R; j++) s += T[clamp(j, 0, S - 1) * S + i]; for (let j = 0; j < S; j++) { F[j * S + i] = s / w; s += T[Math.min(S - 1, j + R + 1) * S + i] - T[Math.max(0, j - R) * S + i]; } if (i % 32 === 0) await rest(); } }
    for (let j = 0; j < S; j++) { for (let i = 0; i < S; i++) { const k = j * S + i, f = all ? 1 : smooth(0.34, 0.66, F[k] + (hash(i >> 1, j >> 1) - 0.5) * 0.16); for (let q = 0; q < 3; q++) o[k * 4 + q] = B[k * 3 + q] + (A[k * 3 + q] - B[k * 3 + q]) * f; o[k * 4 + 3] = 255; } if (j % 24 === 0) await rest(); } x.putImageData(im, 0, 0); this.over(x, known); this.canvas = c; return c;
  }
  over(x, known) { // rivers, lakes, roads and floating islands on top
    const P = (a, b) => [(a / W + 0.5) * S, (b / W + 0.5) * S], reg = (a, b) => { const [i, j] = P(a, b); return IDS[this.id[clamp(j | 0, 0, S - 1) * S + clamp(i | 0, 0, S - 1)]]; }; x.lineCap = x.lineJoin = 'round';
    const path = (pts, w, col, dim, dash) => { let on = null; x.lineWidth = w; x.setLineDash(dash || []); const flush = () => { if (on !== null) x.stroke(); }; pts.forEach(([a, b], i) => { const k = known(reg(a, b)); if (k !== on) { if (i) { x.lineTo(...P(a, b)); } flush(); on = k; x.strokeStyle = k ? col : dim; x.beginPath(); x.moveTo(...P(a, b)); } else x.lineTo(...P(a, b)); }); flush(); x.setLineDash([]); };
    for (const l of Y.LAKES) { const [a, b] = P(l.x, l.z), k = known(reg(l.x, l.z)); x.fillStyle = !k ? 'rgba(120,108,150,.32)' : { lava: '#ff7a2c', ice: '#cfeaf8', hot: '#7fd8d8', salt: '#f3c9cf' }[l.kind] || '#4c9cb8'; x.beginPath(); x.ellipse(a, b, Math.max(2.2, l.rx / W * S), Math.max(1.8, l.rz / W * S), 0, 0, 7); x.fill(); if (k) { x.lineWidth = 0.8; x.strokeStyle = 'rgba(255,244,214,.7)'; x.stroke(); } }
    for (const v of Y.RIVERS) path(v.pts, Math.max(1.3, v.w / W * S * 0.55), v.kind === 'lava' ? '#ff7a2c' : '#4c9cb8', 'rgba(120,108,150,.32)'); for (const r of Y.ROADS) { path(r.pts, 2.6, 'rgba(60,40,38,.42)', 'rgba(0,0,0,0)'); path(r.pts, 1.3, '#fbeccb', 'rgba(196,174,128,.20)', [3.4, 2.4]); }
    for (const q of Y.ISLES) { if (q.r < 40) continue; const [a, b] = P(q.x, q.z), r = q.r / W * S, k = known('skyshards'); x.fillStyle = 'rgba(10,12,40,.28)'; x.beginPath(); x.arc(a + 5, b + 9, r, 0, 7); x.fill(); x.beginPath(); for (let t = 0; t <= 40; t++) { const an = t / 40 * 6.283, w = r * (1 + 0.07 * Math.sin(an * 5 + q.x) + 0.05 * Math.sin(an * 9 + q.z)); x.lineTo(a + Math.cos(an) * w, b + Math.sin(an) * w); } x.fillStyle = k ? '#8fbf6c' : '#3a3049'; x.fill(); x.lineWidth = 1.6; x.strokeStyle = k ? '#e9d9b0' : '#8d7c5e'; x.stroke(); }
    { const [a, b] = P(Y.HALO.x, Y.HALO.z), r = Y.HALO.ringR / W * S; x.strokeStyle = 'rgba(70,46,30,.5)'; x.lineWidth = 7; x.beginPath(); x.arc(a + 1.4, b + 2, r, 0, 7); x.stroke(); x.strokeStyle = '#f6e3b4'; x.lineWidth = 5; x.beginPath(); x.arc(a, b, r, 0, 7); x.stroke(); x.save(); x.globalAlpha = 0.6; x.strokeStyle = '#b8955a'; rosette(x, 'light', a, b, r - 5, { lines: 12, width: 0.6 }); x.restore(); }
  }
}
export { IDS };
