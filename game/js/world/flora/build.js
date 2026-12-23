// Builds plant and rock shapes out of a few hand tools: tubes, crowns, ribbons, blobs, turned shapes, chiselled rocks and crystals.
// Every shape goes into one mesh with one material. Colours are painted per vertex; see material.js for what each attribute means.
import { rng, clamp, lerp, smooth, noise, TAU } from '../../util.js';
import { cellUV, SURF } from './cells.js';

const HEX = new Map();
export const C = (h) => { if (typeof h !== 'string') return h; let v = HEX.get(h); if (!v) { const n = parseInt(h.slice(1), 16); HEX.set(h, (v = [(n >> 16) & 255, (n >> 8) & 255, n & 255])); } return v; };
export const mixC = (a, b, t) => { a = C(a); b = C(b); t = clamp(t); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; };
export const mulC = (a, k) => { a = C(a); return [a[0] * k, a[1] * k, a[2] * k]; };
/** The same colour in the shade: darker, and drawn towards the blue of the sky. */
export const deepC = (a, k = 0.62) => { a = C(a); return [a[0] * k * 0.74 + 15, a[1] * k * 0.8 + 14, a[2] * k * 0.8 + 32]; };
/** The same colour where young leaves catch the sun. */
export const tipC = (a, t = 0.3) => mixC(a, [255, 242, 178], t);
// small vector tools on plain arrays
export const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k];
export const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
export const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
export const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
export const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
export const polar = (a, y = 0) => { const k = Math.sqrt(Math.max(0, 1 - y * y)); return [Math.sin(a) * k, y, Math.cos(a) * k]; };
export const mix3 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
const n3 = (x, y, z) => (noise(x + z * 0.7, y - z * 0.4) + noise(y + 31.7 + x * 0.3, z + 11.3) + noise(z + 71.1 - y * 0.5, x + 53.9)) / 1.9;

const ICO = [];
function ico(d) { // round ball with shared corners
  if (ICO[d]) return ICO[d];
  if (d === 0) { const t = (1 + Math.sqrt(5)) / 2, v = [[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]].map(norm); return (ICO[0] = { v, f: [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]] }); }
  const p = ico(d - 1), v = p.v.slice(), f = [], m = new Map(), mid = (a, b) => { const k = a < b ? a * 1e5 + b : b * 1e5 + a; let i = m.get(k); if (i === undefined) { i = v.length; v.push(norm(add(v[a], v[b]))); m.set(k, i); } return i; };
  for (const [a, b, c] of p.f) { const x = mid(a, b), y = mid(b, c), z = mid(c, a); f.push([a, x, z], [b, y, x], [c, z, y], [x, y, z]); } return (ICO[d] = { v, f });
}

/** A path that grows from `from` along `dir`; it wanders a little and turns towards `up`. */
export function grow(from, dir, len, o = {}) {
  const { n = 7, up = 0.0, wob = 0.12, r = Math.random, to = [0, 1, 0], curl = 0, sag = 0 } = o; let p = from.slice(), d = norm(dir); const out = [p.slice()], s = len / n;
  for (let i = 1; i <= n; i++) { const c = Math.cos(curl), q = Math.sin(curl); d = norm([d[0] * c + d[2] * q + (r() - 0.5) * wob * 2 + to[0] * up, d[1] + (r() - 0.5) * wob * 1.4 + to[1] * up - sag * i / n, d[2] * c - d[0] * q + (r() - 0.5) * wob * 2 + to[2] * up]); p = add(p, d, s); out.push(p.slice()); }
  return out;
}
/** A smooth path through hand-placed points. */
export function spline(pts, n) {
  const out = [], L = pts.length - 1; for (let i = 0; i <= n; i++) { const t = i / n * L, k = Math.min(L - 1, Math.floor(t)), f = t - k, a = pts[Math.max(0, k - 1)], b = pts[k], c = pts[k + 1], d = pts[Math.min(L, k + 2)]; out.push([0, 1, 2].map((q) => 0.5 * (2 * b[q] + (c[q] - a[q]) * f + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * f * f + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * f * f * f))); }
  return out;
}
export const at = (path, t) => { const k = clamp(t) * (path.length - 1), i = Math.min(path.length - 2, Math.floor(k)); return mix3(path[i], path[i + 1], k - i); };
export const dirAt = (path, t) => { const i = Math.min(path.length - 2, Math.floor(clamp(t) * (path.length - 1))); return norm(sub(path[i + 1], path[i])); };

const MOVES = ['still', 'float', 'orbit', 'rise', 'drip', 'opens', 'face', 'spin', 'arc', 'wheel', 'burst'], GLOWS = ['steady', 'pulse', 'near', 'gust', 'flicker', 'wave'];
export class Builder {
  constructor(seed = 1, lod = 0) {
    this.seed = seed; this.r = rng(seed); this.lod = lod; this.k = 0; this.P = []; this.N = []; this.T = []; this.A = []; this.B = []; this.K = []; this.X = []; this.I = [];
    this.H = 10; this.swayAmp = 0.35; this.swayPow = 1.7; this.ph = 0; // how much the wind moves it: metres at the top
    this.cols = []; this.vol = []; // vol = the round bodies of leaves; they shade each other, see form()
  }
  get n() { return this.P.length / 3; }
  R() { return rng(this.seed * 131 + 977 * ++this.k); } // own random stream, so the simpler version keeps the same skeleton
  sway(y) { return this.swayAmp * Math.pow(clamp(y / this.H, 0, 1.3), this.swayPow); }
  vert(p, n, u, v, a, ao, b, em, mode, o = {}) { this.P.push(p[0], p[1], p[2]); this.N.push(n[0], n[1], n[2]); this.T.push(u, v); this.A.push(a[0], a[1], a[2], ao * 255); this.B.push(b[0], b[1], b[2], em * 255); this.K.push(mode, (o.sway ?? this.sway(p[1])) * 100, (o.flut ?? 0) * 255, ((o.ph ?? this.ph) % 1) * 255); this.X.push(o.x ?? 0, o.y ?? 0, o.z ?? 0); return this.n - 1; }
  tri(a, b, c) { this.I.push(a, b, c); }
  // ---- plants with power: pieces that move by themselves (see material.js) ----
  need() { if (!this.D) { this.D = []; this.W = []; } while (this.W.length < this.n * 4) { this.D.push(0, 0, 0, 0); this.W.push(0, 0, 0, 0); } }
  /** Everything built inside fn moves as one piece. do: 'float' | 'orbit' | 'rise' | 'drip' | 'face' | 'spin' | 'arc' | 'wheel' | 'burst'; amp = metres, way or share of time; speed; ph = 0..1; glow: 'pulse' | 'near' | 'gust' | 'flicker' | 'wave'; c = centre. */
  live(o, fn) {
    this.need(); const s = this.n; fn(); this.need(); const e = this.n; if (e === s) return; let c = o.c; if (!c) { const a = [1e9, 1e9, 1e9], z = [-1e9, -1e9, -1e9]; for (let i = s; i < e; i++) for (let k = 0; k < 3; k++) { const v = this.P[i * 3 + k]; if (v < a[k]) a[k] = v; if (v > z[k]) z[k] = v; } c = [0, 1, 2].map((k) => (a[k] + z[k]) / 2); }
    const ty = MOVES.indexOf(o.do ?? 'still'), g = GLOWS.indexOf(o.glow ?? 'steady'), ph = o.ph ?? this.r(); for (let i = s; i < e; i++) { if (this.W[i * 4]) { if (o.glow) this.D[i * 4 + 3] = g; continue; } for (let k = 0; k < 3; k++) this.D[i * 4 + k] = this.P[i * 3 + k] - c[k]; this.D[i * 4 + 3] = g; this.W[i * 4] = ty; this.W[i * 4 + 1] = o.amp ?? 0.2; this.W[i * 4 + 2] = o.speed ?? 1; this.W[i * 4 + 3] = ph; }
  }
  /** Opens and closes: fn(k) builds the shape for k = 0 closed and k = 1 open, both times with the same number of points. when: 'near' | 'night' | 'both' | 'away' | 'breath'; late = how long this piece waits, 0..1.5. */
  opens(o, fn) {
    this.need(); const s = this.n, i0 = this.I.length, k0 = this.k, lod = this.cols.length; fn(1); const e = this.n, open = this.P.slice(s * 3), k1 = this.k, ox = this.X.slice(s * 3); this.k = k0; const cut = () => { for (const [a, w] of [['P', 3], ['N', 3], ['T', 2], ['A', 4], ['B', 4], ['K', 4], ['X', 3]]) this[a].length = e * w; }, i1 = this.I.length; fn(0); const shut = this.P.slice(e * 3); cut(); this.I.length = i1; this.k = k1; this.cols.length = lod; if (shut.length !== open.length) throw new Error('opens: the two shapes differ'); void i0; void ox;
    this.need(); const m = ['near', 'night', 'both', 'away', 'breath'].indexOf(o.when ?? 'near'), g = GLOWS.indexOf(o.glow ?? 'near'); for (let i = s; i < e; i++) { for (let k = 0; k < 3; k++) this.D[i * 4 + k] = open[(i - s) * 3 + k] - shut[(i - s) * 3 + k]; this.D[i * 4 + 3] = g; this.W[i * 4] = 5; this.W[i * 4 + 1] = m; this.W[i * 4 + 2] = o.speed ?? 1; this.W[i * 4 + 3] = o.late ?? 0; }
  }
  col(x, z, r, h) { if (!this.lod) this.cols.push({ x, z, r, h }); } // solid cylinder for walking into

  /** Trunk, branch, root, stem. path = points, rad = number, [r0, r1] or fn(t). lobe(angle, t) shapes the cross-section. */
  tube(path, rad, o = {}) {
    const L = path.length, full = o.sides ?? 9, sides = this.lod ? Math.max(3, Math.round(full * 0.5)) : full, layer = SURF[o.surf ?? 'bark'], R = typeof rad === 'function' ? rad : (t) => lerp(Array.isArray(rad) ? rad[0] : rad, Array.isArray(rad) ? rad[1] : rad * 0.4, Math.pow(t, o.pow ?? 0.85));
    const a0 = C(o.a ?? '#7a5a41'), a1 = C(o.a1 ?? o.a ?? '#7a5a41'), b = C(o.b ?? '#5f7a3a'), step = this.lod && L > 6 ? 2 : 1, rows = []; for (let i = 0; i < L; i += step) rows.push(i); if (rows[rows.length - 1] !== L - 1) rows.push(L - 1);
    let t = norm(sub(path[1], path[0])), u = norm(Math.abs(t[1]) < 0.9 ? cross([0, 1, 0], t) : cross([1, 0, 0], t)), len = 0; const base = this.n, W = sides + 1, pts = [], uv = o.uv ?? 1.6, ru = Math.max(1, Math.round((o.ru ?? 1) * TAU * R(0) / uv)), pos = [];
    rows.forEach((i, j) => { const q = i / (L - 1), t1 = norm(sub(path[Math.min(L - 1, i + 1)], path[Math.max(0, i - 1)])); u = norm(sub(u, [t1[0] * dot(u, t1), t1[1] * dot(u, t1), t1[2] * dot(u, t1)])); t = t1; const w = cross(t, u); if (j) len += Math.hypot(...sub(path[i], path[rows[j - 1]])); const rr = R(q);
      for (let s = 0; s < W; s++) { const a = s / sides * TAU, k = rr * (o.lobe ? o.lobe(a, q) : 1), c = Math.cos(a) * k, d = Math.sin(a) * k, p = [path[i][0] + u[0] * c + w[0] * d, path[i][1] + u[1] * c + w[1] * d, path[i][2] + u[2] * c + w[2] * d]; pos.push(p); pts.push([q, s / sides * ru, len / uv, a]); } });
    const M = rows.length; for (let j = 0; j < M; j++) for (let s = 0; s < W; s++) { const k = j * W + s, l = j * W + (s ? s - 1 : sides - 1), r = j * W + (s < sides ? s + 1 : 1), d = Math.max(0, j - 1) * W + s, e = Math.min(M - 1, j + 1) * W + s; const nn = norm(cross(sub(pos[r], pos[l]), sub(pos[e], pos[d]))), [q, uu, vv, a] = pts[k]; let ao = (o.ao ?? 1) * (o.aoFn ? o.aoFn(q, a) : 1); if (o.ground) ao *= lerp(0.55, 1, smooth(-0.2, o.ground, pos[k][1])); this.vert(pos[k], nn, uu, vv, mixC(a0, a1, q), ao, b, (o.em ?? 0) * (o.emFn ? o.emFn(q, a) : 1), layer, { x: o.cover ?? 0, y: o.gloss ?? 0, ph: o.ph, sway: o.sway?.(pos[k], q) }); }
    for (let j = 0; j < M - 1; j++) for (let s = 0; s < sides; s++) { const p = base + j * W + s; this.tri(p, p + 1, p + W); this.tri(p + 1, p + W + 1, p + W); }
    if (o.cap) { const e = path[L - 1], c = this.vert(add(e, t, R(1) * (o.capH ?? 0.3)), t, 0.5, 0, mixC(a0, a1, 1), o.ao ?? 1, b, o.em ?? 0, layer, { x: o.cover ?? 0, y: o.gloss ?? 0 }); for (let s = 0; s < sides; s++) this.tri(base + (M - 1) * W + s, base + (M - 1) * W + s + 1, c); }
    return path;
  }

  /** One flat painted card that always turns to the eye. */
  card(p, n, w, h, cell, a, b, o = {}) {
    const [u0, v0, u1, v1] = cellUV(cell), rot = o.rot ?? 0, c = Math.cos(rot), s = Math.sin(rot), oy = o.oy ?? 0, base = this.n, ao = o.ao ?? 1, lo = o.lo ?? 0.8; a = C(a); b = C(b); const up = o.top && C(o.top), dn = o.low && C(o.low);
    for (const [x, y, u, v] of [[-1, -1, u0, v0], [1, -1, u1, v0], [1, 1, u1, v1], [-1, 1, u0, v1]]) { const X = x * w / 2, Y = (y + oy) * h / 2, q = up ? clamp(0.5 + (X * s + Y * c) / (h * 1.1)) : 0; this.vert(p, n, o.flip && x ? (x < 0 ? u1 : u0) : u, v, up ? mixC(dn, up, q) : a, clamp(ao * (up ? lerp(0.74, 1.1, q) : y < 0 ? lo : 1.06)), b, o.em ?? 0, 33, { x: X * c - Y * s, y: X * s + Y * c, z: o.push ?? 0, flut: o.flut ?? 0.5, ph: o.ph, sway: o.sway }); }
    this.tri(base, base + 1, base + 2); this.tri(base, base + 2, base + 3);
  }
  /** A flat card fixed in place: lily pads, flowers seen from above, wings. n = facing, up = direction of the top of the picture. */
  flat(p, n, up, w, h, cell, a, b, o = {}) {
    const [u0, v0, u1, v1] = cellUV(cell); n = norm(n); let x = norm(cross(up, n)); const y = cross(n, x), base = this.n, oy = o.oy ?? 0; a = C(a); b = C(b);
    for (const [i, j, u, v] of [[-1, -1, u0, v0], [1, -1, u1, v0], [1, 1, u1, v1], [-1, 1, u0, v1]]) { const q = add(add(p, x, i * w / 2), y, (j + oy) * h / 2); this.vert(q, o.n ?? n, u, v, a, clamp((o.ao ?? 1) * (j < 0 ? o.lo ?? 1 : 1)), b, o.em ?? 0, 32, { flut: (o.flut ?? 0.2) * (j > 0 ? 1 : 0.2), ph: o.ph, sway: o.sway }); }
    this.tri(base, base + 1, base + 2); this.tri(base, base + 2, base + 3);
  }

  /** A soft cloud of leaves: dark solid heart, painted cards round it, light on top, deep shade below. */
  crown(p, rad, o = {}) {
    const r = this.R(), [rx, ry, rz] = Array.isArray(rad) ? rad : [rad, rad * 0.8, rad], top = C(o.top ?? '#8fbf4a'), bot = C(o.bot ?? '#2f5a2c'), acc = C(o.b ?? '#f2c14e'), cells = [].concat(o.cell ?? 'round'), k = this.lod ? 0.3 : 1, n = Math.max(3, Math.round((o.n ?? 40) * k)), size = (o.size ?? 1.2) * (this.lod ? 1.62 : 1), ph = o.ph ?? r(), lit = o.lit ?? 0, yMin = o.under ?? -0.55, sw = o.sway ?? this.sway(p[1]), dark = deepC(bot), sun = tipC(top, o.tip ?? 0.26); if (o.shade !== 0) this.vol.push([p[0], p[1], p[2], rx, ry, rz, this.n]);
    if (o.core !== 0) this.blob(p, [rx * (o.core ?? 0.7), ry * (o.core ?? 0.7), rz * (o.core ?? 0.7)], this.lod ? 0 : 1, { flatBase: 0.42, a: mulC(bot, 0.62), a1: mulC(mixC(bot, top, 0.45), 0.78), b: deepC(bot, 0.6), surf: 'skin', ao: 0.8, rough: 0.2, sway: () => sw, ph, flut: 0.03 });
    const m = o.core === 0 || rx < 0.7 ? 0 : this.lod ? 3 : Math.max(5, Math.round(n * 0.24)); // leaves that hang below the heart: who stands under the tree sees leaves with light in them, no hole
    for (let i = 0; i < m; i++) { const q = Math.sqrt((i + 0.5) / m) * 0.74, a = i * 2.39996 + ph * 6, u = Math.sin(a), v = Math.cos(a), t = mixC(bot, top, 0.18 + 0.3 * q + 0.14 * r()); this.card([p[0] + u * rx * q, p[1] - ry * (0.44 - 0.2 * q * q + 0.06 * r()), p[2] + v * rz * q], norm([u * 0.4 * q, -1, v * 0.4 * q]), Math.max(size * 1.35, rx * 1.75 / Math.sqrt(m)), Math.max(size * 1.35, rx * 1.75 / Math.sqrt(m)), cells[i % cells.length], t, acc, { rot: r() * 6.28, ao: 0.86 + 0.14 * q, top: mulC(t, 1.12), low: mulC(t, 0.86), em: lit * 0.6, flut: o.flut ?? 0.5, ph, sway: sw, push: 0 }); }
    for (let i = 0; i < n; i++) {
      const y = 1 - (i + 0.5) / n * (1 - yMin), a = i * 2.39996 + r() * 0.9, d = norm(add(polar(a, clamp(y + (r() - 0.5) * 0.16, -1, 1)), [0, 0, 0])), q = 0.74 + 0.3 * r(), c = [p[0] + d[0] * rx * q, p[1] + d[1] * ry * q, p[2] + d[2] * rz * q];
      const h = clamp(0.5 + 0.5 * d[1] + (r() - 0.5) * 0.26), rim = smooth(0.76, 1.02, q), tint = mixC(mixC(bot, top, Math.pow(h, o.grad ?? 1.1)), dark, 0.5 * (1 - rim)), out = norm([d[0] / rx, d[1] / ry + 0.22 / ry, d[2] / rz]), s = size * (0.78 + 0.44 * r());
      this.card(c, out, s * (o.wide ?? 1), s, cells[Math.floor(r() * cells.length)], tint, acc, { rot: (r() - 0.5) * (o.stand ? 0.5 : 1.5), flip: r() < 0.5, ao: lerp(0.74, 1, Math.pow(h, 0.8)) * lerp(0.8, 1, rim), top: mixC(tint, sun, 0.28 + 0.5 * rim * h), low: mixC(tint, dark, 0.34), em: lit, flut: o.flut ?? 0.5, ph, sway: sw, push: 0 });
    }
  }

  /** A ribbon along a path: fronds, ferns, hanging strands, feathers, blades. `fold` lifts the edges into a V. */
  strip(path, w, o = {}) {
    const [u0, v0, u1, v1] = o.cell ? cellUV(o.cell) : [0, 0, 1, 1], L = path.length, st = this.lod && L > 4 ? 2 : 1, rows = []; for (let i = 0; i < L; i += st) rows.push(i); if (rows[rows.length - 1] !== L - 1) rows.push(L - 1);
    const base = this.n, a0 = C(o.a ?? '#4f8a3a'), a1 = C(o.a1 ?? o.a ?? '#8fc050'), b = C(o.b ?? '#f0d080'), fold = o.fold ?? 0, up = o.up ?? [0, 1, 0], W = typeof w === 'function' ? w : () => w, cols = fold && !(this.lod > 0) ? 3 : 2, solid = !o.cell, layer = SURF[o.surf ?? 'skin'];
    rows.forEach((i) => { const q = i / (L - 1), t = norm(sub(path[Math.min(L - 1, i + 1)], path[Math.max(0, i - 1)])); let x = cross(t, up); if (Math.hypot(...x) < 0.05) x = cross(t, [1, 0, 0.3]); x = norm(x); let n = norm(cross(x, t)); const ww = W(q) / 2, c = mixC(a0, a1, q), ao = lerp(o.ao0 ?? 0.6, 1, Math.pow(q, 0.6)) * (o.ao ?? 1);
      for (let k = 0; k < cols; k++) { const s = k / (cols - 1) * 2 - 1, lift = Math.abs(s) * fold * ww, p = add(add(path[i], x, s * ww), n, lift), nn = norm(add(add(n, x, -s * fold * 0.6), o.nUp ? [0, 1, 0] : [0, 0, 0], o.nUp ?? 0)); this.vert(p, nn, solid ? s * 0.5 + 0.5 : lerp(u0, u1, s * 0.5 + 0.5), solid ? q * 2 : o.hang ? lerp(v1, v0, q) : lerp(v0, v1, q), c, ao, b, (o.em ?? 0) * (o.emTip ? q : 1), solid ? layer : 32, { flut: (o.flut ?? 0.4) * q, ph: o.ph, x: 0, y: solid ? o.gloss ?? 0 : 0, sway: o.sway !== undefined ? o.sway + (o.swing ?? 0) * q * q : this.sway(p[1]) + (o.swing ?? 0) * q * q }); } });
    for (let j = 0; j < rows.length - 1; j++) for (let k = 0; k < cols - 1; k++) { const p = base + j * cols + k; this.tri(p, p + 1, p + cols); this.tri(p + 1, p + cols + 1, p + cols); }
  }

  /** Any closed set of points on a ball; pos(dir) gives the place. */
  shell(detail, pos, o = {}) {
    const g = ico(detail), P = g.v.map(pos), N = P.map(() => [0, 0, 0]); for (const [a, b, c] of g.f) { const n = cross(sub(P[b], P[a]), sub(P[c], P[a])); for (const i of [a, b, c]) N[i] = add(N[i], n); }
    const base = this.n, layer = SURF[o.surf ?? 'stone'], a = C(o.a ?? '#8a8478'), a1 = C(o.a1 ?? o.a ?? '#8a8478'), b = C(o.b ?? '#6f8a45'), uv = o.uv ?? 0.4; let y0 = 1e9, y1 = -1e9; for (const p of P) { y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }
    P.forEach((p, i) => { const n = norm(N[i]), k = Math.abs(n[0]) > Math.abs(n[2]) ? p[2] : p[0], t = (p[1] - y0) / (y1 - y0 || 1), e = o.edge ? o.edge(g.v[i], n, p) : 0; let c = mixC(a, a1, t); if (e) c = mixC(c, o.light ?? '#ffffff', e); const flatTop = Math.abs(n[1]) > 0.75; this.vert(p, n, (flatTop ? p[0] : k) * uv, (flatTop ? p[2] : p[1]) * uv, c, (o.ao ?? 1) * (o.aoFn ? o.aoFn(p, n, t) : 1), b, o.em ?? 0, layer, { x: o.cover ?? 0, y: o.gloss ?? 0, ph: o.ph, flut: o.flut, sway: o.sway ? o.sway(p) : undefined }); });
    for (const [x, y, z] of g.f) this.tri(base + x, base + y, base + z);
  }
  blob(p, rad, detail, o = {}) { const [rx, ry, rz] = Array.isArray(rad) ? rad : [rad, rad, rad], q = o.rough ?? 0.1, f = o.freq ?? 1.7, sd = o.seed ?? this.r() * 50; this.shell(detail, (d) => { const k = 1 + q * n3(d[0] * f + sd, d[1] * f, d[2] * f); return [p[0] + d[0] * rx * k, p[1] + d[1] * ry * k * (o.flatBase && d[1] < 0 ? o.flatBase : 1), p[2] + d[2] * rz * k]; }, { surf: 'skin', ...o }); }

  /** Stone. form: 'block' (broken along straight cracks), 'slab', 'fang' (splits upwards into points), 'cut' (cut all round), 'round' (worn by wind and water).
   *  size [x, y, z] is half the width; split = cracks that go right through; cap = { h, a, a1 } snow or moss that really lies on top; foot = colour of the earth at the bottom. */
  rock(p, size, o = {}) {
    if (o.form === 'round') return this.boulder(p, size, o); const r = this.R(), J = o.jit ?? 0.16, j = () => (r() - 0.5) * 2 * J, pl = [], put = (n, d) => pl.push([norm(n), d]), form = o.form ?? 'cut', tw = r() * TAU;
    if (form === 'block') { put([1, j(), j()], 0.8 + 0.2 * r()); put([-1, j(), j()], 0.8 + 0.2 * r()); put([j(), j(), 1], 0.8 + 0.2 * r()); put([j(), j(), -1], 0.8 + 0.2 * r()); put([j() * 1.5, 1, j() * 1.5], 0.84 + 0.16 * r()); put([0, -1, 0], 1); for (let i = 0; i < 4; i++) { const a = TAU * (i + 0.5) / 4, k = r(); if (k > 0.25) put([Math.sin(a), j(), Math.cos(a)], 0.96 + 0.26 * r()); if (k < 0.8) put([Math.sin(a + 0.8 * (r() - 0.5)), 0.8 + 0.5 * r(), Math.cos(a + 0.8 * (r() - 0.5))], 1.0 + 0.24 * r()); } }
    else if (form === 'slab') { const n = o.sides ?? 8; for (let i = 0; i < n; i++) { const a = tw + (i + 0.45 * (r() - 0.5)) / n * TAU; put([Math.sin(a), j() * 0.9 + 0.04, Math.cos(a)], 0.84 + 0.2 * r()); } put([j() * 0.2, 1, j() * 0.2], 0.97); put([j() * 0.2, -1, j() * 0.2], 0.97); }
    else if (form === 'fang') { const n = o.sides ?? 6; for (let i = 0; i < n; i++) { const a = tw + (i + 0.5 * (r() - 0.5)) / n * TAU, up = 0.2 + 0.2 * r(); put([Math.sin(a), up, Math.cos(a)], 0.44 + up * 0.62 + 0.14 * r()); } const a = r() * TAU; put([Math.sin(a) * 0.9, 0.62, Math.cos(a) * 0.9], 0.66 + 0.12 * r()); put([0, 1, 0], 0.98); put([0, -1, 0], 1); }
    else { const n = o.cuts ?? 12; for (let i = 0; i < n; i++) put(polar(i * 2.39996 + r() * 1.2, clamp(1 - (i + 0.5) / n * 2 + (r() - 0.5) * 0.4, -1, 1)), 0.74 + 0.26 * r()); }
    const yaw = o.yaw ?? r() * TAU; if (o.top) put([j() * 0.6, 1, j() * 0.6], o.top); if (!this.lod) for (let i = 0; i < (o.chips ?? 4); i++) put(polar(r() * TAU, r() * 1.3 - 0.45), form === 'block' ? 1.1 + 0.14 * r() : form === 'fang' ? 0.72 + 0.2 * r() : 0.95 + 0.1 * r());
    const T = { p, size, cy: Math.cos(yaw), sy: Math.sin(yaw), lean: o.lean ?? [o.tilt ?? 0, 0], sd: r() * 60, o, r, H: size[1] }; let parts = [pl];
    for (let i = 0; i < (this.lod ? 0 : o.split ?? 0); i++) { const n = norm([j() * 2 + Math.sin(tw + i * 1.9), j() * 1.4, j() * 2 + Math.cos(tw + i * 1.9)]), d = (r() - 0.5) * 0.5, g = 0.018 + 0.02 * r(), out = []; for (const q of parts) { if (i && r() < 0.35) { out.push(q); continue; } out.push([...q, [n, d - g]], [...q, [n.map((v) => -v), -d - g]]); } parts = out; }
    for (const q of parts) { const s = parts.length > 1 ? 0.05 : 0; this.solid(q, T, parts.length > 1 ? [(r() - 0.5) * s, (r() - 0.7) * s * 2, (r() - 0.5) * s] : null); }
  }
  /** One convex piece out of its cutting planes: true flat faces, a narrow worn edge between them, dark at the foot. */
  solid(pl, T, off) {
    const { p, size, cy, sy, lean, sd, o, r, H } = T, faces = []; for (let i = 0; i < pl.length; i++) {
      const [n, d] = pl[i], u = norm(cross(Math.abs(n[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], n)), w = cross(n, u), c = [n[0] * d, n[1] * d, n[2] * d]; let P = [[-3, -3], [3, -3], [3, 3], [-3, 3]].map(([a, b]) => add(add(c, u, a), w, b));
      for (let k = 0; k < pl.length && P.length; k++) { if (k === i) continue; const [m, e] = pl[k], Q = []; for (let a = 0; a < P.length; a++) { const A = P[a], B = P[(a + 1) % P.length], x = dot(A, m) - e, y = dot(B, m) - e; if (x <= 1e-7) Q.push(A); if ((x < -1e-7 && y > 1e-7) || (x > 1e-7 && y < -1e-7)) Q.push(mix3(A, B, x / (x - y))); } P = Q; }
      const Q = []; for (const q of P) if (!Q.length || Math.hypot(...sub(q, Q[Q.length - 1])) > 0.02) Q.push(q); while (Q.length > 1 && Math.hypot(...sub(Q[0], Q[Q.length - 1])) <= 0.02) Q.pop(); if (Q.length > 2) faces.push(Q);
    }
    const wob = o.wob ?? 0.05, all = [], M = Math.min(size[0], size[1], size[2]), W = M * (o.bevel ?? 0.075), corner = (q) => { for (const k of all) if (Math.abs(k.q[0] - q[0]) + Math.abs(k.q[1] - q[1]) + Math.abs(k.q[2] - q[2]) < 0.035) return k; const a = off ? add(q, off) : q, w = 1 + wob * n3(a[0] * 1.7 + sd, a[1] * 1.7, a[2] * 1.7); let x = a[0] * w * size[0], y = a[1] * w * size[1], z = a[2] * w * size[2]; x += lean[0] * y; z += lean[1] * y; const k = { q, p: [p[0] + x * cy + z * sy, p[1] + y, p[2] - x * sy + z * cy], n: [0, 0, 0] }; all.push(k); return k; };
    const F = faces.map((Q) => { const K = Q.map(corner).filter((k, i, a) => k !== a[(i + 1) % a.length]); if (K.length < 3) return null; let n = [0, 0, 0]; const m = K.reduce((a, k) => add(a, k.p), [0, 0, 0]).map((v) => v / K.length); for (let i = 0; i < K.length; i++) n = add(n, cross(sub(K[i].p, m), sub(K[(i + 1) % K.length].p, m))); n = norm(n); for (const k of K) k.n = add(k.n, n); return { K, n, m }; }).filter(Boolean); for (const k of all) k.n = norm(k.n);
    const a = C(o.a ?? '#8b8579'), a1 = C(o.a1 ?? o.a ?? '#8b8579'), b = C(o.b ?? '#6f8a45'), light = C(o.light ?? '#f0e8d4'), foot = C(o.foot ?? mixC(deepC(a, 0.55), b, 0.25)), layer = SURF[o.surf ?? 'stone'], uv = o.uv ?? 0.4, up = o.up ?? H * 0.75, x = { x: o.cover ?? 0, y: o.gloss ?? 0 }, vein = o.vein;
    for (const { K, n, m } of F) {
      if (n[1] < -0.55 && m[1] < p[1]) continue; const tone = 0.88 + 0.24 * r(), warm = clamp(0.5 + 0.5 * n[1]), pj = Math.abs(n[1]) > 0.72 ? (q) => [q[0], q[2]] : Math.abs(n[0]) > Math.abs(n[2]) ? (q) => [q[2], q[1]] : (q) => [q[0], q[1]], us = r() * 3;
      const paint = (q, nn, e) => { const h = clamp((q[1] + up * 0.3) / (up * 1.3)), t = smooth(0, 0.75, h); let c = mixC(a, a1, clamp(0.12 + 0.42 * h + 0.42 * warm * h)); c = mulC(c, tone); c = mixC(foot, c, 0.35 + 0.65 * t); if (e) c = mixC(c, light, e * (0.35 + 0.65 * t)); const g = pj(q); return this.vert(q, nn, g[0] * uv + us, g[1] * uv, c, lerp(0.42, 1, t) * lerp(0.82, 1, warm), vein && e ? C(vein) : b, vein && e ? 0.5 * (1 - smooth(0.05, 0.8, h)) : 0, layer, vein && e ? { x: -1, y: x.y } : x); };
      const N = K.length, plain = this.lod > 0, I = K.map((k) => { if (plain) return paint(k.p, norm(add(n, k.n, 0.35)), 0); const d = sub(m, k.p), l = Math.hypot(...d); return paint(add(k.p, d, clamp(W * 1.5 / (l || 1), 0, 0.42)), n, 0); }); const mid = N > 4 && !plain ? paint(m, n, 0) : -1; if (mid >= 0) for (let i = 0; i < N; i++) this.tri(mid, I[i], I[(i + 1) % N]); else for (let i = 1; i < N - 1; i++) this.tri(I[0], I[i], I[i + 1]);
      if (!plain) { const E = K.map((k) => paint(add(k.p, k.n, -W * 0.32), k.n, o.worn ?? 0.5)); for (let i = 0; i < N; i++) { const e = (i + 1) % N; this.tri(E[i], E[e], I[e]); this.tri(E[i], I[e], I[i]); } }
      if (o.cap && n[1] > (o.cap.min ?? 0.7) && m[1] > (o.cap.from ?? H * 0.25)) this.cap(K, n, m, o.cap, r);
    }
  }
  /** Snow or moss that lies on one face: a soft cushion with a rounded edge. over > 0 hangs over the edge (snow), ragged = how far bare stone shows at the rim (moss). */
  cap(K, n, m, o, r) {
    const N = K.length, A = C(o.a ?? '#c4d8ec'), A1 = C(o.a1 ?? '#ffffff'), over = o.over ?? 0.03, rag = o.ragged ?? 0, layer = SURF[o.surf ?? 'skin'], opt = { x: 0, y: 0, flut: 0 }, P = [], cut = this.lod ? 1 : 3; if (N < 3) return; let R = 0; for (let i = 0; i < N; i++) { const a = K[i].p, b = K[(i + 1) % N].p; R += Math.hypot(...sub(a, m)) / N; for (let c = 0; c < cut; c++) P.push(mix3(a, b, c / cut)); }
    const h = Math.min(o.h ?? 0.1, R * 0.3), M = P.length, w = P.map(() => r()), pt = (i, k, up) => add(mix3(m, P[i], k), n, up), ring = (f, up, nk, c, ao) => P.map((q, i) => { const d = norm(sub(q, m)), l = Math.hypot(...sub(q, m)) || 1, ww = (w[i] * 2 + w[(i + 1) % M] + w[(i + M - 1) % M]) / 4, k = f(1 - rag * ww + over / l, l), v = pt(i, k, up); return this.vert(v, norm(add(d, n, nk)), v[0] * 0.5, v[2] * 0.5, c, ao, A1, 0, layer, opt); });
    const a = ring((k) => k, -h * 0.5, 0.1, A, 0.7), b = ring((k, l) => k + h * 0.12 / l, h * 0.4, 1.1, mixC(A, A1, 0.4), 0.92), c = ring((k, l) => Math.max(0.2, k - h * 1.2 / l), h, 4, A1, 1), t = this.vert(add(m, n, h * 1.15), n, m[0] * 0.5, m[2] * 0.5, mulC(A1, 0.98), 1, A1, 0, layer, opt);
    for (let i = 0; i < M; i++) { const e = (i + 1) % M; this.tri(a[i], a[e], b[e]); this.tri(a[i], b[e], b[i]); this.tri(b[i], b[e], c[e]); this.tri(b[i], c[e], c[i]); this.tri(c[i], c[e], t); }
  }
  /** Layers of stone, one on the other, each a little different: wide (t) => share of the width, n layers, cant = the whole pile leans. */
  strata(p, size, n, o = {}) {
    const r = this.R(), k = this.lod ? Math.max(2, Math.ceil(n * 0.6)) : n, wide = o.wide ?? (() => 1), H = size[1] * 2, th = []; let s = 0; for (let i = 0; i < k; i++) { const q = 0.55 + 0.9 * r(); th.push(q); s += q; } let y = 0; const lean = o.cant ?? [0, 0], k0 = this.k;
    for (let i = 0; i < k; i++) { const h = th[i] / s * H, t = (y + h / 2) / H, w = wide(t) * (0.93 + 0.14 * r()), band = i % 2 ? 0.9 : 1.08, c = p[1] + y + h / 2; this.rock([p[0] + lean[0] * (y + h / 2) + (r() - 0.5) * size[0] * 0.09, c, p[2] + lean[1] * (y + h / 2) + (r() - 0.5) * size[2] * 0.09], [size[0] * w * (0.94 + 0.12 * r()), h * 0.6, size[2] * w * (0.94 + 0.12 * r())], { form: 'slab', chips: size[0] > 2.4 ? 5 : 2, bevel: 0.16, up: H * 0.8, ...o, split: 0, a: mulC(o.a, band), a1: mulC(o.a1 ?? o.a, band), cap: i === k - 1 ? o.cap && { ...o.cap, from: -1e9 } : null, cover: i > k - 3 ? o.cover : 0, sides: (size[0] > 2.4 && !this.lod ? 10 : 7) + Math.floor(r() * 4), lean }); y += h; } this.k = k0 + 30;
  }
  /** A pillar of soft layered stone, worn round by wind: hard bands stand out as ledges, soft ones are washed back into grooves. p = foot in the middle, size = [half width, height, half depth], n = number of bands. */
  worn(p, size, n, o = {}) {
    const r = this.R(), sides = this.lod ? 9 : (o.sides ?? 20), k = this.lod ? Math.max(3, Math.ceil(n * 0.7)) : n, wide = o.wide ?? (() => 1), hue = (o.bands ?? [o.a, o.a1 ?? o.a]).map(C), foot = C(o.foot ?? deepC(hue[0], 0.6)), b = C(o.b ?? '#f0c88c'), sd = r() * 60, cant = o.cant ?? [0, 0], base = this.n, layer = SURF[o.surf ?? 'stone'], mean = [0, 1, 2].map((q) => hue.reduce((a, c) => a + c[q], 0) / hue.length), R = [], th = []; let sum = 0; for (let i = 0; i < k; i++) { const q = (i % 2 ? 0.5 : 1) * (0.45 + 1.1 * r()); th.push(q); sum += q; }
    let y = 0; for (let i = 0; i < k; i++) { const h = th[i] / sum * size[1], led = o.led ?? 1, hard = 1 + (i % 2 ? 0.02 + 0.05 * r() : -0.05 + 0.04 * r()) * led, c = mixC(mean, hue[Math.floor(r() * 0.999 * hue.length)], 0.3 + 0.32 * led), dx = (r() - 0.5) * size[0] * 0.05; const row = (f, w, ao, lit) => R.push({ y: y + h * f, w: hard * w * wide((y + h * f) / size[1]), ao, c: mulC(c, lit), dx }); row(0.05, 0.945, 0.62, 0.86); if (!this.lod) row(0.28, 0.995, 0.88, 0.96); row(0.74, 1.01, 1, 1.03); row(0.95, 0.965, 0.98, 1.08); y += h; }
    const tp = R[R.length - 1], dome = Math.min(size[0], size[2]) * 0.16; R.push({ y: size[1] + dome * 0.55, w: 0.74 * tp.w, ao: 1, c: tp.c, dx: tp.dx }, { y: size[1] + dome, w: 0.36 * tp.w, ao: 1, c: tp.c, dx: tp.dx }, { y: size[1] + dome * 1.1, w: 0, ao: 1, c: tp.c, dx: tp.dx });
    const at = (q, s) => { const e = R[q], a = s / sides * TAU, u = Math.sin(a), v = Math.cos(a), g = 1 + (o.rough ?? 0.34) * n3(u * 0.9 + sd, e.y / size[1] * 1.3, v * 0.9) + 0.16 * n3(u * 2.2 + sd, e.y / size[1] * 2.6, v * 2.2) + 0.06 * n3(u * 3.4, e.y * 0.8 + sd, v * 3.4) - 0.09 * Math.pow(Math.abs(Math.sin(a * 2.5 + sd + 0.5 * Math.sin(e.y * 0.6))), 6); return [p[0] + cant[0] * e.y + e.dx + u * size[0] * e.w * g, p[1] + e.y + size[0] * 0.09 * n3(u * 1.2 + sd, e.y * 0.12, v * 1.2) * Math.min(1, e.y, e.w * 1.6), p[2] + cant[1] * e.y + v * size[2] * e.w * g]; };
    const W = sides + 1, P = R.map((e, q) => Array.from({ length: W }, (z, s) => at(q, s % sides))); for (let q = 0; q < R.length; q++) for (let s = 0; s < W; s++) { const l = P[q][s ? s - 1 : sides - 1], m = P[q][s < sides ? s + 1 : 1], d = P[Math.max(0, q - 1)][s], u = P[Math.min(R.length - 1, q + 1)][s]; let c = cross(sub(m, l), sub(u, d)); c = Math.hypot(...c) < 1e-6 ? [0, 1, 0] : norm(c); const t = smooth(0, 0.16, R[q].y / size[1]), a = s / sides * TAU; this.vert(P[q][s], c, s / sides * (o.ru ?? 3), R[q].y / (o.uv ?? 2.6), mixC(foot, R[q].c, 0.3 + 0.7 * t), R[q].ao * lerp(0.6, 1, t) * (0.94 + 0.08 * Math.sin(a * 3 + sd)), b, 0, layer, { x: o.cover ?? 0, y: 0 }); }
    for (let q = 0; q < R.length - 1; q++) for (let s = 0; s < sides; s++) { const i = base + q * W + s; this.tri(i, i + 1, i + W); this.tri(i + 1, i + W + 1, i + W); }
  }
  /** A boulder that wind and water have rounded: gentle cuts, no hard edge. */
  boulder(p, size, o = {}) {
    const r = this.R(), n = o.cuts ?? 9, soft = o.soft ?? 0.3, planes = []; for (let i = 0; i < n; i++) planes.push([polar(i * 2.39996 + r() * 1.2, clamp(1 - (i + 0.5) / n * 2 + (r() - 0.5) * 0.4, -1, 1)), 0.8 + 0.2 * r()]); const yaw = o.yaw ?? r() * TAU, cy = Math.cos(yaw), sy = Math.sin(yaw), sd = r() * 60, L = o.lean ?? [o.tilt ?? 0, 0], big = Math.max(size[0], size[1], size[2]), det = Math.max(1, (o.detail ?? (big > 2.05 ? 3 : big > 0.66 ? 2 : 1)) - (this.lod ? 1 : 0)), up = o.up ?? size[1] * 0.9, a = C(o.a), b = C(o.b ?? '#6f8a45'), foot = C(o.foot ?? mixC(deepC(a, 0.55), b, 0.25)), base = this.n, cr = o.crack ?? 0;
    this.shell(det, (d) => { let m = 1e9, m2 = 1e9; for (const [q, h] of planes) { const c = dot(q, d); if (c > 0.05) { const v = h / c; if (v < m) { m2 = m; m = v; } else if (v < m2) m2 = v; } } let R = Math.min(m - Math.max(0, soft - (m2 - m)) * 0.5, 1.35) * (1 + n3(d[0] * 2.1 + sd, d[1] * 2.1, d[2] * 2.1) * (o.chip ?? 0.05)); if (cr) R *= 1 - 0.09 * Math.exp(-(((d[0] * 0.8 + d[1] * 0.5 + 0.12 * Math.sin(d[2] * 5 + sd) - 0.15) / 0.06) ** 2)); let x = d[0] * R * size[0], z = d[2] * R * size[2]; const y = d[1] * R * size[1]; x += L[0] * y; z += L[1] * y; return [p[0] + x * cy + z * sy, p[1] + y, p[2] - x * sy + z * cy]; }, { surf: 'stone', ...o });
    for (let i = base; i < this.n; i++) { const h = clamp((this.P[i * 3 + 1] + up * 0.3) / (up * 1.3)), t = smooth(0, 0.75, h), w = clamp(0.5 + 0.5 * this.N[i * 3 + 1]), c = mixC(foot, mixC(a, o.a1 ?? a, clamp(0.1 + 0.45 * h + 0.45 * w * h)), 0.35 + 0.65 * t); for (let k = 0; k < 3; k++) this.A[i * 4 + k] = c[k]; this.A[i * 4 + 3] = 255 * lerp(0.42, 1, t) * lerp(0.76, 1, w); }
    if (o.cap) { const g = [], q = 7; for (let i = 0; i < q; i++) { const A = i / q * TAU; g.push({ p: [p[0] + Math.sin(A) * size[0] * 0.55, p[1] + size[1] * 0.8, p[2] + Math.cos(A) * size[2] * 0.55] }); } this.cap(g, [0, 1, 0], [p[0], p[1] + size[1] * 0.9, p[2]], o.cap, r); }
  }

  /** Turned shape: profile of [radius, height] pairs round an axis; for caps, cups, pods and pots. */
  lathe(p, prof, o = {}) {
    const full = o.sides ?? 14, sides = this.lod ? Math.max(5, full >> 1) : full, ax = norm(o.dir ?? [0, 1, 0]), u = norm(Math.abs(ax[1]) < 0.9 ? cross([0, 1, 0], ax) : cross([1, 0, 0], ax)), w = cross(ax, u), M = prof.length, W = sides + 1, pos = [], base = this.n, layer = SURF[o.surf ?? 'skin'], a0 = C(o.a ?? '#d8c8a8'), a1 = C(o.a1 ?? o.a ?? '#d8c8a8'), b = C(o.b ?? '#ffffff'); let len = 0;
    for (let j = 0; j < M; j++) { if (j) len += Math.hypot(prof[j][0] - prof[j - 1][0], prof[j][1] - prof[j - 1][1]); for (let s = 0; s < W; s++) { const a = s / sides * TAU, k = prof[j][0] * (o.lobe ? o.lobe(a, j / (M - 1)) : 1), h = prof[j][1] + (o.lift ? o.lift(a, j / (M - 1)) : 0); pos.push([p[0] + u[0] * Math.cos(a) * k + w[0] * Math.sin(a) * k + ax[0] * h, p[1] + u[1] * Math.cos(a) * k + w[1] * Math.sin(a) * k + ax[1] * h, p[2] + u[2] * Math.cos(a) * k + w[2] * Math.sin(a) * k + ax[2] * h, s / sides * (o.ru ?? 3), len / (o.uv ?? 1)]); } }
    for (let j = 0; j < M; j++) for (let s = 0; s < W; s++) { const k = j * W + s, l = pos[j * W + (s ? s - 1 : sides - 1)], r = pos[j * W + (s < sides ? s + 1 : 1)], d = pos[Math.max(0, j - 1) * W + s], e = pos[Math.min(M - 1, j + 1) * W + s]; let c = cross(sub(r, l), sub(e, d)); if (Math.hypot(...c) < 1e-9) c = ax.slice(); else if (o.flip) c = [-c[0], -c[1], -c[2]]; const q = j / (M - 1); this.vert(pos[k], norm(c), pos[k][3], pos[k][4], mixC(a0, a1, o.mixFn ? o.mixFn(q) : q), (o.ao ?? 1) * (o.aoFn ? o.aoFn(q) : 1), b, (o.em ?? 0) * (o.emFn ? o.emFn(q) : 1), layer, { x: o.cover ?? 0, y: o.gloss ?? 0, ph: o.ph, sway: o.sway?.(pos[k], q) }); }
    for (let j = 0; j < M - 1; j++) for (let s = 0; s < sides; s++) { const q = base + j * W + s; this.tri(q, q + 1, q + W); this.tri(q + 1, q + W + 1, q + W); }
  }

  /** Six-sided crystal with flat faces and a pointed end. */
  crystal(p, dir, len, r0, o = {}) {
    const R = this.R(), ax = norm(dir), u = norm(cross(Math.abs(ax[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], ax)), w = cross(ax, u), S = o.sides ?? 6, a = C(o.a ?? '#8fd0e8'), a1 = C(o.a1 ?? '#e8fbff'), b = C(o.b ?? '#ffffff'), tw = R() * TAU, sh = o.point ?? 0.72, r1 = r0 * (o.taper ?? 0.82), layer = SURF[o.surf ?? 'glass'], K = []; for (let i = 0; i < S; i++) K.push(0.82 + 0.32 * R());
    const tip = add(add(add(p, ax, len), u, (R() - 0.5) * r0 * 0.9), w, (R() - 0.5) * r0 * 0.9), ring = (h, r, i) => { const q = tw + i / S * TAU, k = r * K[i % S]; return add(add(add(p, ax, h), u, Math.cos(q) * k), w, Math.sin(q) * k); }, opt = { x: 0, y: o.gloss ?? 0.8, ph: o.ph, sway: o.sway };
    const face = (pts, t, shade) => { const n = norm(cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))), id = pts.map((q, i) => this.vert(q, n, (i & 1) * 0.6 + shade, t[i] * len * 0.35, mulC(mixC(a, a1, t[i]), 0.86 + 0.28 * shade), lerp(0.62, 1, clamp(t[i] * 2.4)), b, (o.em ?? 0) * lerp(1, 0.35, t[i]), layer, opt)); this.tri(id[0], id[1], id[2]); if (id[3] !== undefined) this.tri(id[0], id[2], id[3]); };
    for (let i = 0; i < S; i++) { const h = len * sh * (0.92 + 0.12 * K[i]), h1 = len * sh * (0.92 + 0.12 * K[(i + 1) % S]), s = R(); face([ring(-len * 0.08, r0, i), ring(-len * 0.08, r0, i + 1), ring(h1, r1, i + 1), ring(h, r1, i)], [0, 0, sh, sh], s); face([ring(h, r1, i), ring(h1, r1, i + 1), tip], [sh, sh, 1], R()); }
  }

  /** Gives the whole plant one body of light: every leaf and all bark gets darker by the leaves that lie over it, inner leaves turn cool, and all crowns together have one light and one dark side. */
  form() {
    const V = this.vol; if (!V.length || this.shaped) return; this.shaped = true; const n = this.n, P = this.P, N = this.N, A = this.A, K = this.K; let cx = 0, cy = 0, cz = 0, w = 0, m = 0; for (const v of V) { const q = v[3] * v[5]; cx += v[0] * q; cy += (v[1] - v[4] * 0.5) * q; cz += v[2] * q; w += q; m += (v[3] + v[4] + v[5]) / 3; } cx /= w; cy /= w; cz /= w; m /= V.length;
    const k = 0.62 / m, D = [[0, 1, 0, 1.6], [0.7, 0.71, 0, 1], [-0.35, 0.71, 0.61, 1], [-0.35, 0.71, -0.61, 1]], many = V.length > 2 ? 0.45 : 0, reach = V.reduce((a, v) => Math.max(a, v[1] + v[4]), 0);
    for (let i = 0; i < n; i++) {
      const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; if (y > reach) continue; let sum = 0, tot = 0; const solid = K[i * 4] < 31.5, leaf = !solid || K[i * 4 + 2] > 0;
      for (const [dx, dy, dz, g] of D) { let L = 0; for (const v of V) { const ax = (x - v[0]) / v[3], ay = (y - v[1]) / v[4], az = (z - v[2]) / v[5], bx = dx / v[3], by = dy / v[4], bz = dz / v[5], a = bx * bx + by * by + bz * bz, b = ax * bx + ay * by + az * bz, c = ax * ax + ay * ay + az * az - 1, q = b * b - a * c; if (q <= 0) continue; const s = Math.sqrt(q), t1 = (-b + s) / a; if (t1 <= 0) continue; const t0 = Math.max(0, (-b - s) / a); L += t1 - t0; } sum += g * Math.exp(-k * L); tot += g; }
      const T = sum / tot, j = i * 4; A[j + 3] *= leaf ? lerp(0.6, 1.14, Math.pow(T, 0.8)) : lerp(0.62, 1, T); const u = (1 - T) * (leaf ? 0.42 : 0.24), d = deepC([A[j], A[j + 1], A[j + 2]], 0.86); A[j] += (d[0] - A[j]) * u; A[j + 1] += (d[1] - A[j + 1]) * u; A[j + 2] += (d[2] - A[j + 2]) * u;
      if (leaf && many) { const o = norm([x - cx, y - cy, z - cz]), a = i * 3, q = norm([N[a] * (1 - many) + o[0] * many, N[a + 1] * (1 - many) + o[1] * many, N[a + 2] * (1 - many) + o[2] * many]); N[a] = q[0]; N[a + 1] = q[1]; N[a + 2] = q[2]; }
    }
  }

  /** The finished mesh as plain lists, so that it can be made outside the main thread. geo.js turns it into a geometry. */
  data() {
    this.form(); const n = this.n, N = new Int8Array(n * 4), u8 = (a) => { const o = new Uint8Array(a.length); for (let i = 0; i < o.length; i++) o[i] = a[i] < 0 ? 0 : a[i] > 255 ? 255 : Math.round(a[i]); return o; }; for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) N[i * 4 + k] = Math.round(clamp(this.N[i * 3 + k], -1, 1) * 127);
    let rad = 0, y0 = 1e9, y1 = -1e9; for (let i = 0; i < n; i++) { const e = this.K[i * 4] > 32.5 ? Math.hypot(this.X[i * 3], this.X[i * 3 + 1]) : 0, y = this.P[i * 3 + 1]; if (y - e < y0) y0 = y - e; if (y + e > y1) y1 = y + e; const r = Math.hypot(this.P[i * 3], this.P[i * 3 + 2]) + e; if (r > rad) rad = r; }
    return { position: new Float32Array(this.P), normal: N, uv: new Float32Array(this.T), aA: u8(this.A), aB: u8(this.B), aK: u8(this.K), aX: new Float32Array(this.X), ...(this.D ? (this.need(), { aD: new Float32Array(this.D), aW: new Float32Array(this.W) }) : {}), index: n > 65535 ? new Uint32Array(this.I) : new Uint16Array(this.I), info: { rad, tris: this.I.length / 3, y0, y1, cols: this.cols } };
  }
}
export { clamp, lerp, smooth, noise, TAU, n3 };
