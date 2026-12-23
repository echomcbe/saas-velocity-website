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
    if (o.core !== 0) this.blob(p, [rx * (o.core ?? 0.7), ry * (o.core ?? 0.7), rz * (o.core ?? 0.7)], this.lod ? 0 : 1, { a: deepC(bot, 0.66 * (o.dark ?? 0.72)), a1: mulC(mixC(bot, top, 0.45), 0.78), b: deepC(bot, 0.6), surf: 'skin', ao: 0.8, rough: 0.12, sway: () => sw, ph, flut: 0.03 });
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

  /** A chiselled boulder: flat cuts with worn, lighter edges. size [x, y, z], cuts = how many planes, soft = how round the edges are. */
  rock(p, size, o = {}) {
    const r = this.R(), n = o.cuts ?? 13, soft = o.soft ?? 0.07, planes = []; for (let i = 0; i < n; i++) { const y = 1 - (i + 0.5) / n * 2, d = polar(i * 2.39996 + r() * 1.2, clamp(y + (r() - 0.5) * 0.4, -1, 1)); planes.push([d, 0.72 + 0.28 * r()]); } if (o.top) planes.push([norm([(r() - 0.5) * 0.3, 1, (r() - 0.5) * 0.3]), o.top]);
    const yaw = o.yaw ?? r() * TAU, cy = Math.cos(yaw), sy = Math.sin(yaw), tilt = o.tilt ?? 0, sd = r() * 60, det = Math.max(1, (o.detail ?? 4) - (this.lod ? 1 : 0)), E = new Map(), lay = o.layers ?? 0;
    this.shell(det, (d) => { let m = 1e9, m2 = 1e9; for (const [q, h] of planes) { const c = dot(q, d); if (c > 0.05) { const v = h / c; if (v < m) { m2 = m; m = v; } else if (v < m2) m2 = v; } } const g = m2 - m, k = m - Math.max(0, soft - g) * 0.5, chip = n3(d[0] * 3.1 + sd, d[1] * 3.1, d[2] * 3.1); let R = Math.min(k, 1.5) * (1 + chip * (o.chip ?? 0.035)); let y = d[1] * R; if (lay) { const s = y * lay, fr = s - Math.floor(s); R *= 1 + (o.ledge ?? 0.07) * (noise(Math.floor(s) * 3.7 + sd, 2.2) - 0.8 * smooth(0.72, 1, fr)); } E.set(d, smooth(soft * 1.15, 0, g)); let x = d[0] * R * size[0], z = d[2] * R * size[2]; y = d[1] * R * size[1]; x += tilt * y; return [p[0] + x * cy + z * sy, p[1] + y, p[2] - x * sy + z * cy]; },
      { surf: 'stone', a: '#8b8579', b: '#6f8a45', ...o, edge: (d) => (E.get(d) || 0) * (o.worn ?? 0.3), light: o.light ?? '#e8e2d2', aoFn: (q, nn, t) => lerp(0.62, 1, smooth(0, 0.42, t)) * lerp(0.8, 1, clamp(nn[1] * 0.5 + 0.6)) });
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
      const T = sum / tot, j = i * 4; A[j + 3] *= leaf ? lerp(0.36, 1.1, Math.pow(T, 0.85)) : lerp(0.48, 1, T); const u = (1 - T) * (leaf ? 0.55 : 0.3), d = deepC([A[j], A[j + 1], A[j + 2]], 0.86); A[j] += (d[0] - A[j]) * u; A[j + 1] += (d[1] - A[j + 1]) * u; A[j + 2] += (d[2] - A[j + 2]) * u;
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
