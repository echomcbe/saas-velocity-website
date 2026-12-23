// Decides where every plant, tree and rock stands. The same place always gets the same plants, so nothing has to be stored except what was picked, felled or cleared.
import { rng, clamp, lerp, smooth, noise, TAU } from '../../util.js';
import { KINDS } from './kinds.js';
import { newSpot, Y } from './site.js';
import { T, COAST, SCENES, GIANT_AT, TINT, FAMILY, OLD } from './tables.js';
import { WONDERS, SUNK } from './wonders.js';
import { OPEN } from './giants.js';

export const BIG = 128, SMALL = 32;
const h32 = (a, b, c) => { let h = Math.imul(a ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(b + 0x7f4a7c15, 0xc2b2ae35) ^ Math.imul(c + 0x165667b1, 0x27d4eb2f); h = Math.imul(h ^ (h >>> 15), 0x2c1b3c6d); return (h ^ (h >>> 13)) >>> 0; };
const S = newSpot(), Q = newSpot();
const pack = (r, g, b) => Math.round(clamp(r, 0, 1.99) * 128) * 65536 + Math.round(clamp(g, 0, 1.99) * 128) * 256 + Math.round(clamp(b, 0, 1.99) * 128);
/** Tint of one plant as one number (see material.js). Neighbours are related, the next grove is another colour, and here and there one tree has turned. */
function tint(K, k, reg, x, z) {
  if (K.wonder || K.gather) return 0; const u = ((x * 1.7 + z * 2.3) % 1 + 1) % 1, v = ((x * 5.3 + z * 4.1) % 1 + 1) % 1, F = TINT[k.slice(0, k.indexOf('_'))] || TINT[FAMILY[reg]] || TINT.empire, w = K.type === 'tree' ? 1 : 0.6; if (K.type === 'rock') return pack(1 + (u - 0.5) * 0.5, 1 + (v - 0.5) * 0.2, 1 - (u - 0.5) * 0.5);
  if (K.type === 'tree' && (v < 0.045 || (v < 0.4 && noise(x / 23 + 40, z / 23) > 0.44))) { const c = F[4], m = 0.75 + 0.25 * u; return pack(lerp(1, c[0], m), lerp(1, c[1], m), lerp(1, c[2], m)); }
  const q = clamp(0.5 + 1.15 * noise(x / 44 + 7, z / 44 + 31) + 0.42 * (u - 0.5), 0, 0.999) * 4, i = Math.floor(q), a = F[i], b = F[(i + 1) % 4], t = smooth(0.25, 0.75, q - i), d = 1 + (v - 0.5) * 0.12; return pack(lerp(1, lerp(a[0], b[0], t), w) * d, lerp(1, lerp(a[1], b[1], t), w), lerp(1, lerp(a[2], b[2], t), w) / d);
}
/** Inside the ring of a stage where giants live (layout.js): nothing tall. grow = metres added to its radius. */
export const onStage = (x, z, grow = 0) => { for (const s of Y.STAGES || []) { const d = s.r + grow; if (Math.abs(x - s.x) < d && Math.abs(z - s.z) < d && Math.hypot(x - s.x, z - s.z) < d) return s; } return null; };
/** Rough crown or body radius of a kind. */
export const span = (k) => k.span ?? (k.type === 'tree' ? Math.min(6, 0.2 * k.h + 0.8) : k.type === 'rock' ? 0.45 * k.h + 0.4 : 0.4 * k.h + 0.2);

/** One square of land with everything that stands on it. */
export class Cell {
  constructor(layer, cx, cz, size) { this.layer = layer; this.cx = cx; this.cz = cz; this.size = size; this.x = (cx + 0.5) * size; this.z = (cz + 0.5) * size; this.y = 0; this.lo = 1e9; this.hi = -1e9; this.n = 0; this.list = []; }
  seal(P) {
    const n = (this.n = this.list.length); this.M = new Float32Array(n * 16); this.V = new Float32Array(n * 4); this.L = new Float32Array(n * 3); this.K = new Uint16Array(n); this.ID = new Int32Array(n); this.S = new Float32Array(n); this.hide = new Uint8Array(n); this.bare = new Uint8Array(n);
    this.list.forEach((q, i) => { const k = P.meta(q.k), M = this.M, o = i * 16, s = q.s, t = q.tilt, ux = q.nx * t, uz = q.nz * t, uy = lerp(1, q.ny, t), ul = 1 / Math.hypot(ux, uy, uz), a = ux * ul, b = uy * ul, c = uz * ul, fx = Math.sin(q.yaw), fz = Math.cos(q.yaw); let xx = b * fz, xy = c * fx - a * fz, xz = -b * fx; const l = 1 / Math.hypot(xx, xy, xz); xx *= l; xy *= l; xz *= l; const zx = xy * c - xz * b, zy = xz * a - xx * c, zz = xx * b - xy * a;
      M[o] = xx * s; M[o + 1] = xy * s; M[o + 2] = xz * s; M[o + 4] = a * s; M[o + 5] = b * s; M[o + 6] = c * s; M[o + 8] = zx * s; M[o + 9] = zy * s; M[o + 10] = zz * s; M[o + 12] = q.x; M[o + 13] = q.y; M[o + 14] = q.z; M[o + 15] = 1;
      this.V[i * 4] = q.warm; this.V[i * 4 + 1] = q.bright; this.V[i * 4 + 2] = (q.x * 0.137 + q.z * 0.211) % 1; this.V[i * 4 + 3] = k.k.bend ?? 0; P.reach(k, s, this.L, i * 3); this.K[i] = k.n; this.ID[i] = q.id; this.S[i] = s; if (q.y < this.lo) this.lo = q.y; if (q.y + k.k.h * s > this.hi) this.hi = q.y + k.k.h * s; });
    if (!n) this.lo = this.hi = 0; this.y = (this.lo + this.hi) / 2; this.rad = Math.hypot(this.size * 0.72, (this.hi - this.lo) / 2); this.near = 0; for (let i = 0; i < n; i++) if (this.L[i * 3 + 1] > this.near) this.near = this.L[i * 3 + 1]; this.list = null; return this;
  }
  key(i) { return `${this.layer}${this.size === BIG ? 'b' : 's'}${this.cx}.${this.cz}.${this.ID[i]}`; }
}

export class Placer {
  constructor(site, quality) {
    this.site = site; this.q = quality; this.metas = []; this.byId = new Map(); this.keep = quality.trees ?? 0.8; this.small = quality.name === 'low' ? 0.5 : quality.name === 'high' ? 1 : 0.8; this.qn = quality.name === 'low' ? 0.68 : quality.name === 'high' ? 1.25 : 1;
    this.plantR = quality.name === 'low' ? 58 : quality.name === 'high' ? 140 : 95; this.rows = this.avenues();
  }
  meta(id) { let m = this.byId.get(id); if (!m) { const k = KINDS[id]; if (!k) throw new Error('unknown plant ' + id); m = { id, k, n: this.metas.length, slot: -1, used: 0, want: 0, R: span(k) }; this.metas.push(m); this.byId.set(id, m); } return m; }
  /** Distances where the near mesh, the simple mesh and the picture end. */
  reach(m, s, L, i) {
    const k = m.k, h = k.h * s, far = k.far ?? (k.type === 'tree' || (k.type === 'rock' && k.h > 3)), q = this.qn, D = this.q.treeDist || 620;
    if (k.wonder) { L[i] = clamp(16 + h * 7, 24, 48) * q; L[i + 1] = L[i + 2] = 165 * Math.min(1, q); } // seen from far, because they are few
    else if (far) { L[i] = clamp(7 + h * 2.3, 14, 70) * q; L[i + 1] = clamp(h * 7.5, 45, 230) * q; L[i + 2] = Math.max(L[i + 1] * 1.3, D * clamp(0.5 + h / 26, 0.6, 1.7)); }
    else { L[i] = clamp(5 + h * 7, 9, 34) * q; L[i + 1] = L[i + 2] = k.near ? 30 * q : k.type === 'rock' ? clamp(h * 70, 60, 260) * q : Math.min(this.plantR, clamp(26 + h * 34, 30, 150) * q); }
  }
  /** The only way into a square. Keeps everything off what people have built and off the roads; `kept` counts what was turned away. */
  put(c, k, x, y, z, s, yaw, id, o = {}) { const K = KINDS[k], n = o.n || S; if (!this.site.fits(c.layer === 'g' ? 0 : c.layer === 'i' ? 1 : 2, K.type, x, z, span(K) * s, K.h * s)) { this.kept?.(c, K, x, z, s); return false; } c.list.push({ k, x, y: y - (o.sink ?? 0), z, s, yaw: K.yaw !== undefined ? K.yaw + Math.sin(x * 7.1 + z * 3.3) * 0.16 : yaw, id, nx: n.nx, ny: n.ny, nz: n.nz, tilt: o.tilt ?? 0, warm: tint(K, k, S.reg, x, z), bright: 0.86 + 0.26 * (((x * 3.1 + z * 0.7) % 1 + 1) % 1) }); return true; }

  // Trees that line the roads, worked out once.
  avenues() {
    const g = new Map(); if (!this.site.land) return g; const o = newSpot(); let n = 0;
    for (const r of Y.ROADS) { let d = 0, next = 14; const end = r.cave > 0 ? r.cave : r.pts.length - 1; for (let i = 0; i < end; i++) { const [ax, az] = r.pts[i], [bx, bz] = r.pts[i + 1], l = Math.hypot(bx - ax, bz - az) || 1, tx = (bx - ax) / l, tz = (bz - az) / l;
      while (next < d + l) { const f = (next - d) / l, x = ax + (bx - ax) * f, z = az + (bz - az) * f; const id = this.site.land.regionId(x, z), A = T[id]?.avenue; if (!A) { next += 20; continue; } if (noise(next / 150, r.id.length * 3.7) > -0.12) for (const s of [-1, 1]) { const off = r.w / 2 + A[2] - 1.5, px = x + tz * s * off, pz = z - tx * s * off; if (this.site.freeAt(px, pz) > 9) { const k = Math.floor(px / BIG) * 4096 + Math.floor(pz / BIG); let q = g.get(k); if (!q) g.set(k, (q = [])); q.push([A[0], px, pz, Math.atan2(tx, tz) + (s > 0 ? 0 : Math.PI), 60000 + n++]); } } next += A[1]; } d += l; } }
    void o; return g;
  }
  /** The groups of plants with power that touch this square. They like open, level ground beside a road, and keep well apart. */
  wonders(layer, x0, z0) {
    const G = layer === 'g' ? 300 : layer === 'i' ? 120 : 110, M = this.wo || (this.wo = new Map()), out = []; if (M.size > 900) M.clear(); for (let j = Math.floor((z0 - 12) / G); j <= Math.floor((z0 + BIG + 12) / G); j++) for (let i = Math.floor((x0 - 12) / G); i <= Math.floor((x0 + BIG + 12) / G); i++) { const k = layer + i + ',' + j; let w = M.get(k); if (w === undefined) M.set(k, (w = this.wonder(layer, i, j, G))); if (w && w.x > x0 - 12 && w.x < x0 + BIG + 12 && w.z > z0 - 12 && w.z < z0 + BIG + 12) out.push(w); } return out;
  }
  wonder(layer, i, j, G) {
    const r = rng(h32(i, j, layer === 'g' ? 91 : layer === 'c' ? 92 : 93)), st = this.site, o = this.wq || (this.wq = newSpot()), n = layer === 'g' ? 0 : layer === 'i' ? 1 : 2; let b = null, bv = 0; const isle = layer === 'i' ? Y.ISLES.filter((I) => Math.abs(I.x - (i + 0.5) * G) < G / 2 + I.r && Math.abs(I.z - (j + 0.5) * G) < G / 2 + I.r) : null; if (isle && !isle.length) return null;
    for (let t = 0; t < 26; t++) { const x = (i + 0.08 + 0.84 * r()) * G, z = (j + 0.08 + 0.84 * r()) * G, e = r(); if (layer === 'g') { st.at(x, z, o); o.free = st.freeAt(x, z); } else if (layer === 'c') { if (!st.under(x, z, o)) continue; } else { let ok = false; for (const I of isle) if (st.isle(I, x, z, o)) { ok = true; break; } if (!ok) continue; }
      const sunk = o.depth > 3.5 && o.depth < 22 && SUNK[o.reg]; if (o.st > 0.09 || o.heat > 0.75 || o.free < 9 || o.road < 7 || (!sunk && (o.depth > -0.5 || (layer === 'g' && o.y < 1.8))) || (layer === 'c' && o.top - o.y < 6)) continue; const L = sunk || WONDERS[layer === 'c' ? 'hollow_floor' : o.reg]; if (!L) continue; if (st.hits(n, x, z, 7, 9)) continue; let by = layer === 'g' && !!onStage(x, z, -12); for (const [a, c] of Object.values(GIANT_AT)) if (Math.hypot(a - x, c - z) < 45) by = true; if (by) continue;
      const v = 0.25 + e * 0.5 + 1.1 * smooth(27.5, 15, o.road) + 0.7 * smooth(0.08, 0.01, o.st) + 0.5 * smooth(0.7, 0.3, o.forest) - (sunk ? 0.8 : 0) - 0.4 * o.bare; if (v > bv) { bv = v; b = { x, z, R: 8, L, sunk: !!sunk, n: (i + 512) * 1024 + j + 512 }; } }
    if (!b) return null; b.set = b.L[Math.floor(r() * b.L.length)]; b.yaw = r() * TAU; b.R = 3 + Math.max(...b.set.map((q) => q[1])); return b;
  }
  /** The very tall tree of one 176 m square, or null. */
  oldOne(i, j) {
    const M = this.olds || (this.olds = new Map()), key = i * 4096 + j; let b = M.get(key); if (b !== undefined) return b; b = null; if (M.size > 1500) M.clear(); const r = rng(h32(i, j, 88)), st = this.site, o = this.oq || (this.oq = newSpot()); let bv = 0; if (r() < 0.82) for (let t = 0; t < 12; t++) { const x = (i + 0.06 + 0.88 * r()) * 176, z = (j + 0.06 + 0.88 * r()) * 176, e = r(); st.at(x, z, o); const L = OLD[o.reg]; if (!L || o.st > 0.13 || o.forest < L[1] || o.heat > 0.4 || o.snow > 0.6 && L[0] !== 'old_pine' || o.depth > (L[2] ?? -0.8) || o.y < 2.4) continue; const v = 0.3 + e + 0.7 * smooth(0.12, 0.02, o.st) + 0.5 * o.forest + 0.4 * smooth(40, 14, o.road); if (v > bv && st.freeAt(x, z) > 15 && o.road > 9 && !onStage(x, z, 6)) { bv = v; b = { k: L[0], x, z }; } }
    if (b) { const K = KINDS[b.k]; b.s = lerp(K.size[0], K.size[1], r()); b.yaw = r() * TAU; } M.set(key, b); return b;
  }
  /** Which of the kinds in a list fits this place best. */
  choose(list, s, r, x, z) {
    let sum = 0; const w = this._w || (this._w = []); for (let i = 0; i < list.length; i++) { const [, share, at] = list[i], f = s.forest; let v = share * (0.12 + 1.9 * Math.max(0, 0.22 + noise(x / 88 + i * 17.3, z / 88 + i * 9.1)));
      if (at === 'c') v *= 0.1 + 1.5 * smooth(0.45, 0.8, f); else if (at === 'e') v *= 1.4 - 1.25 * smooth(0.4, 0.75, f); else if (at === 'w') v *= Math.max(smooth(0.18, 0.5, s.wet), smooth(-3, -0.6, s.depth)); else if (at === 'x') v *= smooth(0.3, 0.5, s.heat); else if (at === 'h') v *= smooth(0.16, 0.28, s.st); if (at !== 'h' && s.st > 0.24) v = 0; if (at !== 'x' && s.heat > 0.55) v = 0; w[i] = v; sum += v; }
    if (sum <= 0) return null; r *= sum; for (let i = 0; i < list.length; i++) { r -= w[i]; if (r <= 0) return list[i][0]; } return null;
  }

  /** Trees, giant plants, rocks, landmarks and small scenes of one 128 m square. */
  big(layer, cx, cz) {
    const c = new Cell(layer, cx, cz, BIG), st = this.site, r = rng(h32(cx, cz, layer === 'g' ? 1 : layer === 'c' ? 2 : 3)), x0 = cx * BIG, z0 = cz * BIG, taken = [], isle = layer === 'i' ? Y.ISLES.filter((I) => Math.abs(I.x - c.x) < BIG / 2 + I.r && Math.abs(I.z - c.z) < BIG / 2 + I.r) : null;
    const look = (x, z, o) => { if (layer === 'g') { st.at(x, z, o); o.free = st.freeAt(x, z); return true; } if (layer === 'c') return st.under(x, z, o); for (const I of isle) if (st.isle(I, x, z, o)) return true; return false; };
    const tab = (s, q) => T[layer === 'c' ? 'hollow_floor' : q < s.mix ? s.reg2 : s.reg] || T.goldgrass, clash = (x, z, R) => { for (const t of taken) { const m = (R + t[2]) * 0.6, dx = x - t[0], dz = z - t[1]; if (dx * dx + dz * dz < m * m) return true; } return false; };
    for (const [x, z] of Object.values(GIANT_AT)) if (Math.abs(x - c.x) < 100 && Math.abs(z - c.z) < 100) taken.push([x, z, OPEN / 0.6]); if (layer === 'g') for (const q of Y.STAGES || []) if (Math.abs(q.x - c.x) < BIG / 2 + q.r + 9 && Math.abs(q.z - c.z) < BIG / 2 + q.r + 9) taken.push([q.x, q.z, (q.r - 5) / 0.6]);
    // plants with power: one group on every wide square of its own, at the best of many places
    for (const w of this.wonders(layer, x0, z0)) { taken.push([w.x, w.z, w.R]); if (w.x < x0 || w.x >= x0 + BIG || w.z < z0 || w.z >= z0 + BIG) continue; let id = 56000; w.set.forEach(([k, d, an, s, n], e) => { for (let i = 0; i < n; i++, id++) { const q = rng(h32(id, w.n, 5)), v = w.yaw + an + (n > 1 ? i / n * TAU + (q() - 0.5) * 0.4 : 0), D = d * (n > 1 ? 0.85 + 0.35 * q() : 1), K = KINDS[k], S0 = s * lerp(K.size[0], K.size[1], q()); let px = w.x + Math.sin(v) * D, pz = w.z + Math.cos(v) * D, y0 = 0; if (!look(px, pz, Q) || Q.st > 0.2 || (w.sunk ? Q.depth < 1.2 : Q.depth > -0.2) || (layer !== 'c' && Q.road < 0.6 + 0.3 * K.h * 0.3)) continue; y0 = Q.y; const sz = w.sunk ? Math.min(S0, (Q.depth - 0.2) / K.h) : layer === 'c' ? Math.min(S0, (Q.top - Q.y) * 0.8 / K.h) : S0; if (sz < 0.45) continue; this.put(c, k, px, y0, pz, sz, e ? Math.atan2(w.x - px, w.z - pz) + Math.PI + (q() - 0.5) * 1.6 : w.yaw, id, { n: Q, tilt: 0.55, sink: 0.03 + Q.st * 0.5 }); } }); }
    // avenue trees first, everything else keeps away from them
    if (layer === 'g') for (const [k, x, z, yaw, id] of this.rows.get(cx * 4096 + cz) || []) { look(x, z, S); if (S.st > 0.16 || S.depth > -0.3 || S.snow > 0.8 && k !== 'frost_pine') continue; const s = 0.88 + 0.24 * r(); this.put(c, k, x, S.y, z, s, yaw, id, { sink: S.st * 0.8 + 0.05 }); taken.push([x, z, span(KINDS[k])]); }
    // giants stand on their own wide grid
    const G = T.elderwood.giant; if (layer === 'g') for (let j = Math.floor((z0 - 16) / G[1]); j <= Math.floor((z0 + BIG + 16) / G[1]); j++) for (let i = Math.floor((x0 - 16) / G[1]); i <= Math.floor((x0 + BIG + 16) / G[1]); i++) {
      const q = rng(h32(i, j, 77)), x = (i + 0.2 + 0.6 * q()) * G[1], z = (j + 0.2 + 0.6 * q()) * G[1]; if (x < x0 - 16 || x > x0 + BIG + 16 || z < z0 - 16 || z > z0 + BIG + 16) continue; const g1 = q(), g2 = q(), g3 = q(); if (g1 > G[2]) continue; look(x, z, S); if (S.reg !== 'elderwood' || S.forest < 0.5 || onStage(x, z, 6) || S.free < 16 || S.road < 8 || S.st > 0.13 || S.depth > -1) continue; taken.push([x, z, 9]); if (x >= x0 && x < x0 + BIG && z >= z0 && z < z0 + BIG) this.put(c, G[0], x, S.y, z, 0.8 + 0.42 * g2, g3 * TAU, 50000 + (i & 63) * 64 + (j & 63), { sink: 0.3 + S.st * 5 });
    }
    // the old ones: every wood has a few trees that are three times as tall as the others, on a wide grid of their own
    if (layer === 'g') for (let j = Math.floor((z0 - 16) / 176); j <= Math.floor((z0 + BIG + 16) / 176); j++) for (let i = Math.floor((x0 - 16) / 176); i <= Math.floor((x0 + BIG + 16) / 176); i++) {
      const w = this.oldOne(i, j); if (!w || w.x < x0 - 16 || w.x > x0 + BIG + 16 || w.z < z0 - 16 || w.z > z0 + BIG + 16 || clash(w.x, w.z, 8)) continue; taken.push([w.x, w.z, 11]); if (w.x < x0 || w.x >= x0 + BIG || w.z < z0 || w.z >= z0 + BIG) continue; look(w.x, w.z, S); this.put(c, w.k, w.x, S.y, w.z, w.s, w.yaw, 51000 + (i & 31) * 32 + (j & 31), { sink: 0.3 + S.st * 4 });
    }
    // one great rock every few hundred metres, a shape of its own family, on a height or where the wood opens
    const r9 = rng(h32(cx, cz, layer === 'g' ? 37 : layer === 'c' ? 38 : 39)); for (let t = 0, go = r9() < 0.34; t < 7; t++) { const x = x0 + (0.1 + 0.8 * r9()) * BIG, z = z0 + (0.1 + 0.8 * r9()) * BIG, a = r9(), yaw = r9() * TAU; if (!go || !look(x, z, S) || S.st > 0.2 || S.free < 14 || S.road < 11 || S.forest > 0.55 || clash(x, z, 9)) continue; const E = tab(S, 0.5), wet = S.depth > 0.4, base = wet && E.sea ? E.sea.rocks : S.snow > 0.5 && layer === 'g' ? 'snow' : E.rocks, k = 'tor_' + base, K = KINDS[k]; if (!K || (wet && (S.water > 1 || S.depth > 9)) || (S.depth > -1 && S.depth < 0.6) || (layer === 'c' && K.h * 1.4 > S.top - S.y)) continue; go = false; const s = lerp(K.size[0], K.size[1], a) * (layer === 'i' ? 0.6 : 1); this.put(c, k, x, S.y, z, s, yaw, 55000, { tilt: 0.25, sink: 0.5 * s + S.st * 3.4 * s }); taken.push([x, z, 6 * s]);
      for (let q = 0; q < 5; q++) { const w = yaw + q * 1.3 + r9(), d = (4.6 + 3.4 * r9()) * s, px = x + Math.sin(w) * d, pz = z + Math.cos(w) * d, m = 0.45 + 0.5 * r9(), v = r9() * TAU; if (!look(px, pz, Q) || Q.st > 0.4 || Q.road < 3 || (layer === 'g' && onStage(px, pz, -2))) continue; this.put(c, 'rock_' + base, px, Q.y, pz, m, v, 55001 + q, { n: Q, tilt: 0.7, sink: 0.42 * m + Q.st }); taken.push([px, pz, 1.2 * m]); } }
    // small scenes
    let made = 0; for (let t = 0, tries = r() < 0.72 ? 9 : 0; t < 9; t++) { const x = x0 + (0.12 + 0.76 * r()) * BIG, z = z0 + (0.12 + 0.76 * r()) * BIG, a = r(), b = r(), yaw = r() * TAU; if (t >= tries || made) continue; if (!look(x, z, S) || S.free < 12 || S.road < 9 || S.st > 0.07 || S.depth > -0.6 || S.y < 1.8 || S.heat > 0.5 || clash(x, z, 6)) continue; if (layer !== 'c' && S.forest > (S.reg === 'elderwood' ? 0.9 : 0.55)) continue;
      const L = SCENES[layer === 'c' ? 'hollow_floor' : S.reg]; if (!L) continue; made = 1; const sc = L[Math.floor(a * L.length)], sz = 0.9 + 0.25 * b; let id = 52000;
      for (const [k, d, an, s, n = 1] of sc) for (let i = 0; i < n; i++) { const w = yaw + an + (n > 1 ? i / n * TAU + (r() - 0.5) * 0.25 : 0), dd = d * sz * (n > 1 ? 0.92 + 0.16 * r() : 1), px = x + Math.sin(w) * dd, pz = z + Math.cos(w) * dd; id++; const ok = look(px, pz, Q), face = r(); if (!ok || Q.st > 0.2 || Q.depth > -0.1 || Q.road < 1.5) continue; const K = KINDS[k], big = K.type !== 'plant'; this.put(c, k, px, Q.y, pz, s * sz * (n > 1 ? 0.85 + 0.3 * r() : 1), KINDS[k].id === 'menhir' ? w : w + Math.PI * (0.8 + 0.4 * face), id, { n: Q, tilt: K.type === 'plant' ? 0.8 : 0.35, sink: K.type === 'plant' ? 0 : Q.st * span(K) + 0.06 }); if (big) taken.push([px, pz, span(K) * s + (d === 0 ? 1.5 : 0)]); } taken.push([x, z, 4]); }
    // landmarks on their own
    for (let t = 0; t < 4; t++) { const x = x0 + r() * BIG, z = z0 + r() * BIG, a = r(), b = r(), yaw = r() * TAU, go = r(); if (go > 0.55 || !look(x, z, S)) continue; const E = tab(S, 0.5), L = E.lone; if (!L) continue; let sum = 0; for (const q of L) sum += q[1]; let v = a * Math.max(sum, 1.8), k = null; for (const q of L) { v -= q[1]; if (v <= 0) { k = q[0]; break; } } if (!k) continue; const K = KINDS[k], R = span(K); if (S.free < R + 4 || S.road < R + 3 || S.st > 0.14 || S.depth > (k === 'driftwood' ? 0.1 : -0.5) || S.heat > 0.7 || clash(x, z, R)) continue; if (k === 'driftwood' && S.y > 3.2) continue; const s = lerp(K.size[0], K.size[1], b); this.put(c, k, x, S.y, z, s, yaw, 53000 + t, { tilt: 0.6, sink: 0.1 + S.st * R }); taken.push([x, z, R * s]); }
    // trees
    const g = 8, N = BIG / g; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const x = x0 + (i + 0.06 + 0.88 * r()) * g, z = z0 + (j + 0.06 + 0.88 * r()) * g, a = r(), b = r(), d = r(), yaw = r() * TAU, e = r(); if (!look(x, z, S)) continue; const E = tab(S, d), sea = E.sea, id = j * N + i;
      if (S.depth > 1.4) { // under water
        if (E.wade && S.depth < 2) continue; const cl = smooth(-0.25, 0.35, noise(x / 34 + 9, z / 34)); let k = null; if (sea) { if (a > sea.n * (0.25 + 1.2 * cl)) continue; const L = sea.big, off = Math.floor((noise(x / 60, z / 60 + 3) * 0.5 + 0.5) * L.length * 1.5 + e); for (let q = 0; q < L.length; q++) { const l = L[(q + off) % L.length]; if (S.depth >= l[2] && S.depth <= l[3]) { k = l[0]; break; } } } else if (S.depth > 11 && S.depth < 32 && S.water < 0.5 && a < 0.26 * smooth(0.1, 0.4, noise(x / 70, z / 70 + 8))) k = 'deep_kelp';
        if (!k || S.st > 0.3 || S.free < 2) continue; const K = KINDS[k]; let s = lerp(K.size[0], K.size[1], b); s = Math.min(s, (S.depth - 0.4) / K.h); if (s < K.size[0] * 0.42 || clash(x, z, span(K) * s)) continue; this.put(c, k, x, S.y, z, s, yaw, id, { sink: 0.1 + S.st * 0.8 }); taken.push([x, z, span(K) * s]); continue;
      }
      const f = S.forest, gap = smooth(-0.62, -0.3, noise(x / 46 + 60, z / 46)), lone = E.base * (0.2 + 3.2 * smooth(0.1, 0.4, noise(x / 36 + 5, z / 36))) * (0.7 + 0.6 * smooth(-0.3, 0.3, noise(x / 150, z / 150 + 9))); let p = lone + E.dens * smooth(0.28, 0.72, f) * gap; if (E.trees.some((q) => q[2] === 'w')) p += 0.34 * smooth(0.25, 0.6, S.wet) * smooth(-4, -0.8, S.depth); if (S.heat > 0.3 && E.hot) p += 0.05;
      if (a > p) continue; if (layer === 'g' && e > this.keep * (f < 0.3 ? 1.35 : 1)) continue; if (S.free < 2.5 || S.road < 2.6 || S.st > 0.42) continue; if (S.depth > (E.wade || -0.35) || (S.y < (E.beach ? 1.1 : 2.2) && layer === 'g' && !E.wade)) continue;
      const k = this.choose(E.trees, S, b, x, z); if (!k) continue; const K = KINDS[k]; if (S.depth > -0.35 && !/^mire_[mc]/.test(k)) continue; let s = lerp(K.size[0], K.size[1], clamp(0.62 * smooth(0.3, 0.9, f) + 0.5 * d)); if (layer === 'c') { const room = S.top - S.y; if (k === 'hollow_root') { s = (room + 1.5) / K.h; if (s < 0.7 || s > 1.6) continue; } else if (K.h * s > room * 0.8) continue; }
      const R = span(K) * s; if (S.free < R * 0.8 || S.road < R * 0.3 + 1.6 || clash(x, z, R)) continue; this.put(c, k, x, S.y, z, s, yaw, id, { tilt: 0.12, sink: 0.08 + S.st * (0.05 * K.h * s + 0.5) }); taken.push([x, z, R]);
    }
    // rocks
    const g2 = 10.67, N2 = 12; for (let j = 0; j < N2; j++) for (let i = 0; i < N2; i++) {
      const x = x0 + (i + r()) * g2, z = z0 + (j + r()) * g2, a = r(), b = r(), d = r(), yaw = r() * TAU; if (!look(x, z, S)) continue; const E = tab(S, d), cl = smooth(0.02, 0.4, noise(x / 52 + 21, z / 52)), wet = S.depth > 0.4; let p = E.rock * (0.25 + 3.4 * smooth(0.08, 0.26, S.st) + 1.5 * S.bare + 3 * cl); if (wet) p *= 1.6; if (S.y < 3 && S.y > -1.5 && S.st > 0.08) p *= 2; if (a > p || S.st > 0.55 || S.free < 3 || S.road < 2.2) continue; const base = wet && E.sea ? E.sea.rocks : S.snow > 0.5 && layer === 'g' ? 'snow' : E.rocks, crag = (S.st > 0.15 && b < 0.5) || b < 0.13; if (crag && (S.road < 5 || S.free < 6)) continue; if (wet && S.depth < 2 && S.water > 1) continue;
      const k = (crag ? 'crag_' : 'rock_') + base, K = KINDS[k]; let s = lerp(K.size[0], K.size[1], d * d); if (!crag && b > 0.8) s *= 0.55; if (S.depth > -1 && S.depth < 1.2 && crag) s *= 0.7; const R = span(K) * s; if (S.road < R * 0.7 + 1 || clash(x, z, R * 0.8)) continue; if (layer === 'c' && K.h * s > (S.top - S.y) * 0.8) continue; this.put(c, k, x, S.y, z, s, yaw, 400 + j * N2 + i, { tilt: 0.6, sink: (0.1 + 0.2 * d) * Math.min(3, K.h) * s + S.st * R * 0.75 }); taken.push([x, z, R]);
    }
    // stones to mine, by preference at the foot of a slope
    for (let t = 0; t < 2; t++) { const go = r(), pick = r(); let bx = 0, bz = 0, bs = -1, by = null; for (let q = 0; q < 9; q++) { const x = x0 + r() * BIG, z = z0 + r() * BIG; if (go > 0.7 || !look(x, z, S)) continue; if (S.free < 5 || S.road < 4 || S.st > 0.3 || S.depth > -0.3 || S.heat > 0.6 || clash(x, z, 1.4)) continue; if (S.st > bs) { bs = S.st; bx = x; bz = z; by = 1; } } if (!by) continue; look(bx, bz, S); const M = tab(S, 0.5).mine, s = 0.9 + 0.3 * r(); this.put(c, M[Math.floor(pick * M.length)], bx, S.y, bz, s, r() * TAU, 54000 + t, { tilt: 0.6, sink: 0.15 + S.st }); }
    return c.seal(this);
  }

  /** Where the things to pick grow in one 32 m square, or null. The grass asks too and stays short there, so that they are easy to see. */
  patch(layer, cx, cz) {
    const M = this.patches || (this.patches = new Map()), key = layer + cx + ',' + cz; let out = M.get(key); if (out !== undefined) return out; out = null; if (M.size > 3000) M.clear();
    const r = rng(h32(cx, cz, layer === 'g' ? 21 : layer === 'c' ? 22 : 23)), st = this.site, x0 = cx * SMALL, z0 = cz * SMALL, go = r(), pick = r(), cnt = r(); if (go > 0.42) { M.set(key, null); return null; } const isle = layer === 'i' ? Y.ISLES.filter((I) => Math.abs(I.x - x0 - SMALL / 2) < SMALL / 2 + I.r && Math.abs(I.z - z0 - SMALL / 2) < SMALL / 2 + I.r) : null;
    const look = (x, z, o) => { if (layer === 'g') { st.at(x, z, o); o.free = st.freeAt(x, z, true); return true; } if (layer === 'c') return st.under(x, z, o); for (const I of isle) if (st.isle(I, x, z, o)) return true; return false; }, tab = (s, q) => T[layer === 'c' ? 'hollow_floor' : q < s.mix ? s.reg2 : s.reg] || T.goldgrass;
    for (let t = 0; t < 7; t++) { const x = x0 + (0.14 + 0.72 * r()) * SMALL, z = z0 + (0.14 + 0.72 * r()) * SMALL; if (!look(x, z, S) || S.heat > 0.5) continue; const E = tab(S, 0.5), fresh = S.water > 0.5 || (E.wade && S.depth > -1), wet = S.depth > 0.35; let L = fresh && S.depth > -0.95 ? COAST.fresh : wet || (S.y < 1.7 && layer === 'g' && !E.wade) ? COAST.gather : E.gather, k = L[Math.floor(pick * L.length)], K = KINDS[k]; if (L === COAST.fresh && (S.snow > 0.4 || E.hot)) continue;
      if (K.under ? S.depth < 1 || S.depth > 9 : K.water === 'float' ? S.depth < 0.5 || S.depth > 2.4 : K.water ? Math.abs(S.depth + 0.25) > 0.75 : S.depth > -0.35) continue; if (S.free < 1.5 || S.road < 1.4 || S.st > 0.16 || (K.h > 2.4 && (S.forest > 0.6 || S.free < 4 || S.road < 3.5)) || (S.y < 2.2 && layer === 'g' && !K.water && !E.wade && k !== 'g_coconut')) continue; const n = K.h > 2.4 ? 1 + Math.floor(cnt * 2.4) : K.h > 0.95 ? 2 + Math.floor(cnt * 3) : 3 + Math.floor(cnt * 3), sp = K.h > 2.4 ? 4.6 : K.h > 0.95 ? 1.9 : 1.05; out = { k, x, z, n, sp, pick, R: K.water || K.h > 1.3 ? 0 : sp * Math.sqrt(n - 1) + 0.75 }; break; }
    M.set(key, out); return out;
  }

  /** Flowers, ferns, bushes, reeds, pebbles and things to pick, one 32 m square. */
  little(layer, cx, cz) {
    const c = new Cell(layer, cx, cz, SMALL), st = this.site, r = rng(h32(cx, cz, layer === 'g' ? 11 : layer === 'c' ? 12 : 13)), x0 = cx * SMALL, z0 = cz * SMALL, isle = layer === 'i' ? Y.ISLES.filter((I) => Math.abs(I.x - c.x) < SMALL / 2 + I.r && Math.abs(I.z - c.z) < SMALL / 2 + I.r) : null;
    const look = (x, z, o) => { if (layer === 'g') { st.at(x, z, o); o.free = st.freeAt(x, z, true); return true; } if (layer === 'c') return st.under(x, z, o); for (const I of isle) if (st.isle(I, x, z, o)) return true; return false; }, tab = (s, q) => T[layer === 'c' ? 'hollow_floor' : q < s.mix ? s.reg2 : s.reg] || T.goldgrass;
    const N = 18, g = SMALL / N, of = (L, x, z, q, n) => L[Math.floor(((noise(x / n + 13, z / n + 57) * 0.62 + 0.5) * L.length + q * 0.8 + L.length * 4)) % L.length];
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const x = x0 + (i + r()) * g, z = z0 + (j + r()) * g, a = r(), b = r(), d = r(), yaw = r() * TAU, e = r(); if (e > this.small || !look(x, z, S) || S.free < 0.4 || S.road < 0.35 || S.st > 0.34 || S.heat > 0.6) continue; const E = tab(S, d), id = j * N + i; let k = null, tilt = 0.75, y = S.y, scale = 1; const n1 = smooth(-0.02, 0.42, noise(x / 15 + 3, z / 15 + 8));
      if (S.depth > 0.55) { const fresh = S.water > 0.5 || E.wade; if (fresh) { if (S.depth < 2.6 && a < 0.2 * smooth(0.02, 0.35, noise(x / 11 + 80, z / 11)) && S.snow < 0.3 && !E.hot) { k = E.float ? E.float[b < 0.72 ? 0 : 1] : 'lilypads'; if (i % 2 || j % 2) k = null; y = S.water; tilt = 0; } } else if (S.depth < (E.sea === T.deep.sea ? 90 : 30)) { const L = E.sea ? E.sea.small : COAST.small; if (a < (E.sea ? 0.3 : 0.16) * (0.15 + n1)) { k = of(L, x, z, b, 16); if (k === 'starfish' && S.depth > 6) k = 'seagrass'; if (KINDS[k].h > S.depth + 0.2) k = 'starfish'; } } }
      else if (S.depth > -0.3) { if (S.snow < 0.4 && !E.hot && S.water > (E.wade ? -1 : 0.4) && a < 0.62 * smooth(-0.12, 0.25, noise(x / 13 + 44, z / 13))) { const L = E.shore || ['reeds', 'cattails', 'grass_tuft']; k = of(L, x, z, b, 10); tilt = 0.2; } }
      else if (layer === 'g' && S.y < 2.4 && !E.wade) { if (a < 0.05) k = S.y < 1.2 && b < 0.5 ? 'starfish' : 'pebbles_' + E.rocks; }
      else if (a < 0.022 + 0.09 * S.bare + 0.12 * smooth(0.1, 0.3, S.st)) k = 'pebbles_' + (S.snow > 0.5 && layer === 'g' ? 'snow' : E.rocks);
      else { const f = S.forest, m = E.small ?? 1, u = noise(x / 9 + 71, z / 9), q = (a - 0.03) / m; if (S.snow > 0.55 && E !== T.frostmantle) { if (q < 0.05) k = b < 0.7 ? 'snow_tuft' : 'snowdrops'; } else if (f > 0.5) { if (q < 0.07 + 0.42 * smooth(0, 0.4, u) + 0.06 * n1) k = of(E.under, x, z, b, 14); } else if (f > 0.2 && q < 0.26 * smooth(-0.05, 0.3, u)) k = of(E.edge, x, z, b, 12); else if (q < 0.045 + (0.2 + 0.36 * S.flower) * n1 + (S.road < 5 ? 0.12 * smooth(-0.1, 0.3, u) : 0)) { k = of(E.meadow, x, z, b * 0.6, 30); scale = 0.85 + 0.3 * n1; } }
      const by = S.road < 2.6 ? smooth(0.12, 0.34, noise(x / 7 + 17, z / 7 + 5)) : S.depth > -1.4 && S.depth < 0.5 && S.water > 0.4 && !isle ? 0.85 * smooth(0, 0.3, noise(x / 6 + 27, z / 6 + 15)) : 0; if (by && e < 0.34 * by && S.st < 0.3) { const base = S.snow > 0.5 && layer === 'g' ? 'snow' : E.rocks; k = b < 0.3 && S.road > 1.3 ? 'rock_' + base : 'pebbles_' + base; if (k[0] === 'r') scale = (0.2 + 0.22 * b) / lerp(0.7, 1.35, d) * (1 + d); tilt = 0.6; y = S.y; }
      if (!k) continue; const K = KINDS[k]; if (K.h > 1.2 && K.type === 'plant' && !K.water && S.road < 1.6) continue; if (layer === 'c' && K.h > S.top - S.y - 0.3) continue; this.put(c, k, x, y, z, lerp(K.size[0], K.size[1], d) * scale, yaw, id, { tilt, sink: K.type === 'rock' ? 0.04 + (K.h > 1 ? 0.14 : 0) : S.st * (K.water ? 0.9 : 0.3) });
    }
    // one patch of something to pick in every second or third square
    const W = this.patch(layer, cx, cz); if (W) { const { k, pick, sp, n } = W, K = KINDS[k];
      for (let i = 0; i < n; i++) { const an = i * 2.4 + pick * 9, q = sp * Math.sqrt(i) * (0.9 + 0.25 * r()), px = W.x + Math.sin(an) * q, pz = W.z + Math.cos(an) * q, s = lerp(K.size[0], K.size[1], r()), yaw = r() * TAU; if (!look(px, pz, Q) || Q.st > 0.22 || Q.road < 1 || Q.free < 1 || (K.under ? Q.depth < 0.8 : K.water === 'float' ? Q.depth < 0.4 : K.water ? Q.depth > 0.5 : Q.depth > -0.25)) continue; const fl = K.water === 'float'; const R = span(K) * 0.8 * s; c.list = c.list.filter((w) => (w.x - px) ** 2 + (w.z - pz) ** 2 > R * R); this.put(c, k, px, fl ? Q.water : Q.y, pz, s, yaw, 1000 + i, { n: Q, tilt: fl ? 0 : K.h > 2 ? 0.15 : 0.7, sink: fl ? 0 : 0.03 + Q.st * 0.4 }); } }
    return c.seal(this);
  }
}
