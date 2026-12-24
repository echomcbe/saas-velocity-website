// The game's own display typeface, drawn by a virtual broad-nib pen and packed into a real font file in memory.
// Capitals follow Roman carving proportions (round letters are perfect rings), small letters are small capitals.
import { HAND, NEAR } from './hand.js';

const UPM = 1000, CAP = 700, SMALL = 540;

// Skeletons on a 0..1 height grid (y up); x is in heights too. Strokes: arrays of segments, each stroke is one pull of the pen.
// L = line x1 y1 x2 y2, A = arc cx cy rx ry from to (degrees, counter-clockwise when to > from). o = closed ring.
const N = ['f', 0, 0], E0 = ['f', 1, 0], E1 = ['f', 0, 1]; // which ends of a stroke are flared
const G = {
  A: [0.88, [['L', 0.02, 0, 0.43, 1]], [['L', 0.45, 1, 0.86, 0]], [N, ['L', 0.17, 0.33, 0.71, 0.33]]],
  B: [0.62, [['L', 0.12, 0, 0.12, 1]], [N, ['L', 0.12, 0.965, 0.30, 0.965], ['A', 0.30, 0.75, 0.215, 0.215, 90, -90], ['L', 0.30, 0.535, 0.12, 0.535]], [N, ['L', 0.12, 0.535, 0.32, 0.535], ['A', 0.32, 0.285, 0.25, 0.25, 90, -90], ['L', 0.32, 0.035, 0.12, 0.035]]],
  C: [0.86, [['A', 0.53, 0.5, 0.47, 0.485, 48, 312]]],
  D: [0.90, [['L', 0.12, 0, 0.12, 1]], [N, ['L', 0.12, 0.965, 0.34, 0.965], ['A', 0.34, 0.5, 0.485, 0.465, 90, -90], ['L', 0.34, 0.035, 0.12, 0.035]]],
  E: [0.58, [['L', 0.12, 0, 0.12, 1]], [E1, ['L', 0.12, 0.965, 0.52, 0.965]], [E1, ['L', 0.12, 0.515, 0.46, 0.515]], [E1, ['L', 0.12, 0.035, 0.54, 0.035]]],
  F: [0.55, [['L', 0.12, 0, 0.12, 1]], [E1, ['L', 0.12, 0.965, 0.52, 0.965]], [E1, ['L', 0.12, 0.505, 0.45, 0.505]]],
  G: [0.92, [E0, ['A', 0.53, 0.5, 0.47, 0.485, 50, 312]], [E1, ['L', 0.835, 0.12, 0.835, 0.44]], [['L', 0.60, 0.42, 0.90, 0.42]]],
  H: [0.86, [['L', 0.12, 0, 0.12, 1]], [['L', 0.74, 0, 0.74, 1]], [N, ['L', 0.12, 0.52, 0.74, 0.52]]],
  I: [0.24, [['L', 0.12, 0, 0.12, 1]]],
  J: [0.40, [['L', 0.27, 1, 0.27, 0.16], ['A', 0.07, 0.16, 0.20, 0.23, 0, -80]]],
  K: [0.74, [['L', 0.12, 0, 0.12, 1]], [E1, ['L', 0.14, 0.44, 0.64, 1]], [E1, ['L', 0.30, 0.60, 0.72, 0]]],
  L: [0.54, [['L', 0.12, 0, 0.12, 1]], [E1, ['L', 0.12, 0.035, 0.52, 0.035]]],
  M: [1.04, [['L', 0.06, 0, 0.17, 1]], [['L', 0.17, 1, 0.52, 0.10]], [['L', 0.52, 0.10, 0.87, 1]], [['L', 0.87, 1, 0.98, 0]]],
  N: [0.90, [['L', 0.12, 0, 0.12, 1]], [['L', 0.12, 1, 0.78, 0]], [['L', 0.78, 0, 0.78, 1]]],
  O: [1.04, [['o', 0.52, 0.5, 0.485, 0.485]]],
  P: [0.60, [['L', 0.12, 0, 0.12, 1]], [N, ['L', 0.12, 0.965, 0.29, 0.965], ['A', 0.29, 0.70, 0.265, 0.265, 90, -90], ['L', 0.29, 0.435, 0.12, 0.435]]],
  Q: [1.04, [['o', 0.52, 0.5, 0.485, 0.485]], [['L', 0.56, 0.20, 0.98, -0.16]]],
  R: [0.70, [['L', 0.12, 0, 0.12, 1]], [N, ['L', 0.12, 0.965, 0.29, 0.965], ['A', 0.29, 0.715, 0.25, 0.25, 90, -90], ['L', 0.29, 0.465, 0.12, 0.465]], [E1, ['L', 0.32, 0.465, 0.69, 0]]],
  S: [0.58, [['A', 0.295, 0.745, 0.205, 0.235, 38, 250], ['A', 0.285, 0.265, 0.225, 0.245, 70, -142]]],
  T: [0.66, [['L', 0.33, 0, 0.33, 1]], [['L', 0.02, 0.965, 0.64, 0.965]]],
  U: [0.84, [['L', 0.11, 1, 0.11, 0.33], ['A', 0.42, 0.33, 0.31, 0.315, 180, 360], ['L', 0.73, 0.33, 0.73, 1]]],
  V: [0.84, [['L', 0.02, 1, 0.42, 0]], [['L', 0.42, 0, 0.82, 1]]],
  W: [1.18, [['L', 0.02, 1, 0.33, 0]], [['L', 0.33, 0, 0.59, 0.94]], [['L', 0.59, 0.94, 0.85, 0]], [['L', 0.85, 0, 1.16, 1]]],
  X: [0.78, [['L', 0.04, 1, 0.74, 0]], [['L', 0.05, 0, 0.72, 1]]],
  Y: [0.76, [E0, ['L', 0.02, 1, 0.38, 0.47]], [E1, ['L', 0.38, 0.47, 0.74, 1]], [E1, ['L', 0.38, 0.50, 0.38, 0]]],
  Z: [0.72, [['L', 0.06, 0.965, 0.67, 0.965]], [['L', 0.66, 0.97, 0.05, 0.03]], [['L', 0.05, 0.035, 0.68, 0.035]]],
  0: [0.68, [['o', 0.34, 0.5, 0.275, 0.485]]],
  1: [0.42, [['L', 0.25, 0, 0.25, 1]], [['L', 0.25, 0.98, 0.06, 0.82]]],
  2: [0.62, [['A', 0.29, 0.715, 0.225, 0.265, 158, -32], ['L', 0.481, 0.575, 0.06, 0.035]], [['L', 0.05, 0.035, 0.57, 0.035]]],
  3: [0.60, [['A', 0.27, 0.75, 0.205, 0.23, 140, -90]], [['A', 0.27, 0.27, 0.245, 0.25, 90, -140]]],
  4: [0.68, [['L', 0.47, 0, 0.47, 1]], [['L', 0.47, 0.98, 0.05, 0.27]], [['L', 0.04, 0.27, 0.65, 0.27]]],
  5: [0.60, [['L', 0.14, 0.965, 0.50, 0.965]], [['L', 0.15, 0.965, 0.115, 0.56]], [['A', 0.27, 0.30, 0.25, 0.285, 128, -140]]],
  6: [0.66, [['o', 0.33, 0.29, 0.25, 0.275]], [E0, ['A', 0.62, 0.30, 0.54, 0.70, 112, 176]]],
  7: [0.60, [['L', 0.04, 0.965, 0.56, 0.965]], [['L', 0.555, 0.97, 0.20, 0]]],
  8: [0.64, [['o', 0.32, 0.755, 0.195, 0.215]], [['o', 0.32, 0.275, 0.245, 0.262]]],
  9: [0.66, [['o', 0.33, 0.71, 0.25, 0.275]], [E0, ['A', 0.04, 0.70, 0.54, 0.70, -68, -4]]],
  '.': [0.26, [['d', 0.13, 0.055]]], ',': [0.26, [['d', 0.13, 0.055]], [['L', 0.15, 0.05, 0.08, -0.14]]], ':': [0.26, [['d', 0.13, 0.10]], [['d', 0.13, 0.56]]], ';': [0.26, [['d', 0.13, 0.56]], [['d', 0.13, 0.055]], [['L', 0.15, 0.05, 0.08, -0.14]]],
  "'": [0.22, [['L', 0.12, 1, 0.09, 0.74]]], '"': [0.36, [['L', 0.12, 1, 0.09, 0.74]], [['L', 0.27, 1, 0.24, 0.74]]],
  '-': [0.42, [['L', 0.06, 0.45, 0.36, 0.45]]], '\u2013': [0.58, [['L', 0.05, 0.45, 0.53, 0.45]]], '!': [0.28, [['L', 0.14, 1, 0.14, 0.28]], [['d', 0.14, 0.055]]],
  '?': [0.54, [['A', 0.26, 0.755, 0.205, 0.225, 160, -62], ['L', 0.356, 0.556, 0.26, 0.28]], [['d', 0.26, 0.055]]],
  '/': [0.50, [['L', 0.03, -0.1, 0.47, 1.06]]], '+': [0.62, [['L', 0.06, 0.45, 0.56, 0.45]], [['L', 0.31, 0.20, 0.31, 0.70]]], '%': [0.92, [['o', 0.22, 0.76, 0.15, 0.20]], [['o', 0.70, 0.24, 0.15, 0.20]], [['L', 0.18, 0, 0.74, 1]]],
  '&': [0.86, [['L', 0.80, 0, 0.22, 0.66], ['A', 0.355, 0.79, 0.165, 0.185, 222, -45], ['L', 0.47, 0.66, 0.20, 0.46], ['A', 0.32, 0.265, 0.245, 0.25, 122, 330], ['L', 0.53, 0.14, 0.78, 0.48]]],
  '(': [0.36, [['A', 0.62, 0.45, 0.52, 0.68, 132, 228]]], ')': [0.36, [['A', -0.26, 0.45, 0.52, 0.68, 48, -48]]], '\u00d7': [0.58, [['L', 0.10, 0.66, 0.48, 0.22]], [['L', 0.10, 0.22, 0.48, 0.66]]], '\u00b7': [0.26, [['d', 0.13, 0.45]]],
};
G['\u2019'] = G["'"]; G['\u2018'] = G["'"];
const KERN = { AV: -90, VA: -90, AW: -70, WA: -70, AT: -70, TA: -70, AY: -90, YA: -90, LT: -80, LY: -80, LV: -80, LO: -20, OA: -30, AO: -34, AC: -30, AG: -30, TO: -24, FA: -60, PA: -70, RT: -14, RV: -24, RY: -24, YO: -40, OY: -40, VO: -34, OV: -34, WO: -24, OW: -24, KO: -30, DA: -34, DY: -34, LL: 4, TT: 6 };

const D2R = Math.PI / 180, num = (v) => v || 0;
function segPoint(s, t, out) { // position and direction on a segment
  if (s[0] === 'P') { // a curve through points: x1 y1 x2 y2 ...
    const n = (s.length - 1) / 2, q = Math.min(n - 1.0001, Math.max(0, t * (n - 1))), i = q | 0, u = q - i, P = (k, d) => (k < 0 ? 2 * s[1 + d] - s[3 + d] : k >= n ? 2 * s[2 * n - 1 + d] - s[2 * n - 3 + d] : s[1 + 2 * k + d]), at = (d) => { const a = P(i - 1, d), b = P(i, d), c = P(i + 1, d), e = P(i + 2, d); return [b + 0.5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - e + u * (3 * (b - c) + e - a))), 0.5 * (c - a) + u * (2 * a - 5 * b + 4 * c - e) + 1.5 * u * u * (3 * (b - c) + e - a)]; }, x = at(0), y = at(1);
    out.x = x[0]; out.y = y[0]; out.a = Math.atan2(y[1], x[1]); return out;
  }
  if (s[0] === 'L') { out.x = s[1] + (s[3] - s[1]) * t; out.y = s[2] + (s[4] - s[2]) * t; out.a = Math.atan2(s[4] - s[2], s[3] - s[1]); return out; }
  const a0 = s[0] === 'o' ? 0 : s[5], a1 = s[0] === 'o' ? 360 : s[6], a = (a0 + (a1 - a0) * t) * D2R, d = Math.sign(a1 - a0); out.x = s[1] + Math.cos(a) * s[3]; out.y = s[2] + Math.sin(a) * s[4]; out.a = Math.atan2(Math.cos(a) * s[4] * d, -Math.sin(a) * s[3] * d); return out;
}
function outline(stroke, H, w) { // returns contours: arrays of [x, y, on]
  let f0 = 1, f1 = 1; if (stroke[0][0] === 'f') { f0 = stroke[0][1]; f1 = stroke[0][2]; stroke = stroke.slice(1); }
  const nib = 24 * D2R, thick = w.thick, thin = w.thin, flare = w.flare, pen = (a) => Math.hypot(thick * Math.sin(a - nib), thin * Math.cos(a - nib)) / 2, p = {};
  if (stroke[0][0] === 'd') { const r = thick * 0.66, c = []; for (let i = 0; i < 8; i++) { const a = -i / 8 * Math.PI * 2, b = a - Math.PI / 8; c.push([stroke[0][1] * H + r * Math.cos(a), stroke[0][2] * H + r * Math.sin(a), 1], [stroke[0][1] * H + r / Math.cos(Math.PI / 8) * Math.cos(b), stroke[0][2] * H + r / Math.cos(Math.PI / 8) * Math.sin(b), 0]); } return [c]; }
  const closed = stroke[0][0] === 'o', len = stroke.map((s) => (s[0] === 'P' ? s.slice(3).reduce((q, v, k) => (k % 2 ? q : q + Math.hypot(v - s[1 + k], s[4 + k] - s[2 + k])), 0) * 1.04 : s[0] === 'L' ? Math.hypot(s[3] - s[1], s[4] - s[2]) : (s[3] + s[4]) / 2 * Math.abs(closed ? 360 : s[6] - s[5]) * D2R) * H), total = len.reduce((a, b) => a + b, 0), fl = Math.min(0.42 * total, 0.30 * H);
  const at = (d, side) => { let i = 0; while (i < stroke.length - 1 && d > len[i]) d -= len[i++]; segPoint(stroke[i], Math.min(1, d / len[i]), p); return p; };
  const edge = (d, side) => { at(d); let h = pen(p.a); if (!closed) { const e = Math.min(d, total - d); if (e < fl) { const k = 1 - e / fl; h += flare * k * k * k * (d < total - d ? f0 : f1); } } return [p.x * H - Math.sin(p.a) * h * side, p.y * H + Math.cos(p.a) * h * side]; };
  const cuts = [0]; { let acc = 0; stroke.forEach((s, i) => { const n = s[0] === 'L' ? 0 : s[0] === 'P' ? (s.length - 3) * 2 : Math.max(2, Math.ceil(Math.abs(closed ? 360 : s[6] - s[5]) / 22)); for (let k = 1; k <= n; k++) cuts.push(acc + len[i] * k / n); if (!n) { for (const q of [fl * 0.35, fl * 0.7, fl]) { if (i === 0 && q < len[i] * 0.48) cuts.push(acc + q); } for (const q of [fl, fl * 0.7, fl * 0.35]) { if (i === stroke.length - 1 && q < len[i] * 0.48) cuts.push(acc + len[i] - q); } cuts.push(acc + len[i]); } acc += len[i]; }); }
  const side = (sd, rev) => { const c = [], q = rev ? [...cuts].reverse() : cuts; for (let i = 0; i < q.length - 1; i++) { const A = edge(q[i], sd), B = edge(q[i + 1], sd), M = edge((q[i] + q[i + 1]) / 2, sd); c.push([A[0], A[1], 1]); const cx = 2 * M[0] - (A[0] + B[0]) / 2, cy = 2 * M[1] - (A[1] + B[1]) / 2; if (Math.hypot(cx - (A[0] + B[0]) / 2, cy - (A[1] + B[1]) / 2) > 0.6) c.push([cx, cy, 0]); if (i === q.length - 2 && !closed) c.push([B[0], B[1], 1]); } return c; };
  const area = (c) => { let s = 0; for (let i = 0; i < c.length; i++) { const a = c[i], b = c[(i + 1) % c.length]; s += a[0] * b[1] - b[0] * a[1]; } return s; }, cw = (c, want) => (Math.sign(area(c)) === want ? c : c.reverse());
  if (closed) { const a = side(1), b = side(-1), big = Math.abs(area(a)) > Math.abs(area(b)); return [cw(big ? a : b, -1), cw(big ? b : a, 1)]; }
  return [cw([...side(1), ...side(-1, true)], -1)];
}

class W { // little big-endian byte writer
  constructor() { this.b = []; }
  u8(v) { this.b.push(v & 255); return this; } u16(v) { this.b.push((v >> 8) & 255, v & 255); return this; } u32(v) { this.b.push((v >>> 24) & 255, (v >>> 16) & 255, (v >>> 8) & 255, v & 255); return this; }
  put(...v) { for (const x of v) this.u16(x); return this; } pad() { while (this.b.length % 4) this.b.push(0); return this; }
}

function build(name, weight, w, set = null) { // set = another alphabet with small letters of its own
  const glyphs = [{ adv: 300, c: [] }, { adv: 270, c: [] }], map = new Map([[32, 1], [160, 1]]), names = {};
  const add = (ch, def, H, ww) => { const pad = w.space, c = def.slice(1).flatMap((s) => outline(s, H, ww)).map((k) => k.map(([x, y, on]) => [Math.round(x + pad + y * num(w.lean)), Math.round(y + num(w.jump) * Math.sin(ch.charCodeAt(0) * 2.7)), on])); glyphs.push({ adv: Math.round(def[0] * H + pad * 2), c }); map.set(ch.codePointAt(0), glyphs.length - 1); names[ch] = glyphs.length - 1; };
  for (const [ch, def] of Object.entries(set || G)) add(ch, def, CAP, w);
  const sw = { ...w, thick: w.thick * 0.9, thin: w.thin * 0.94, flare: w.flare * 0.85 }; if (!set) for (const ch of 'ABCDEFGHIJKLMNOPQRSTUVWXYZ') add(ch.toLowerCase(), G[ch], SMALL, sw);
  const base = { '\u00e9': 'e', '\u00e8': 'e', '\u00fc': 'u', '\u00f6': 'o', '\u00e4': 'a' }; for (const [a, b] of Object.entries(base)) map.set(a.codePointAt(0), names[b]);
  // glyf + loca
  const glyf = new W(), loca = []; let xMin = 1e9, yMin = 1e9, xMax = -1e9, yMax = -1e9, maxP = 0, maxC = 0; const lsb = [];
  for (const g of glyphs) {
    loca.push(glyf.b.length); if (!g.c.length) { lsb.push(0); continue; } const pts = g.c.flat(), xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]), bx = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; xMin = Math.min(xMin, bx[0]); yMin = Math.min(yMin, bx[1]); xMax = Math.max(xMax, bx[2]); yMax = Math.max(yMax, bx[3]); maxP = Math.max(maxP, pts.length); maxC = Math.max(maxC, g.c.length); lsb.push(bx[0]);
    glyf.u16(g.c.length); bx.forEach((v) => glyf.u16(v)); let e = -1; for (const c of g.c) glyf.u16((e += c.length)); glyf.u16(0); pts.forEach((p, i) => glyf.u8((p[2] ? 1 : 0) | (i === 0 ? 0x40 : 0))); let l = 0; for (const p of pts) { glyf.u16(p[0] - l); l = p[0]; } l = 0; for (const p of pts) { glyf.u16(p[1] - l); l = p[1]; } glyf.pad();
  }
  loca.push(glyf.b.length); const n = glyphs.length, T = {};
  T.glyf = glyf; T.loca = new W(); loca.forEach((v) => T.loca.u32(v));
  T.head = new W().u32(0x10000).u32(0x10000).u32(0).u32(0x5f0f3cf5).put(3, UPM).u32(0).u32(0).u32(0).u32(0).put(xMin, yMin, xMax, yMax, weight > 500 ? 1 : 0, 8, 2, 1, 0);
  const asc = 860, desc = 240; T.hhea = new W().u32(0x10000).put(asc, -desc, 0, Math.max(...glyphs.map((g) => g.adv)), 0, 0, xMax, 1, 0, 0, 0, 0, 0, 0, 0, n);
  T.maxp = new W().u32(0x10000).put(n, maxP, maxC, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0); T.hmtx = new W(); glyphs.forEach((g, i) => T.hmtx.put(g.adv, lsb[i]));
  const codes = [...map.keys()].sort((a, b) => a - b), segs = []; for (const c of codes) { const s = segs[segs.length - 1]; if (s && c === s.e + 1 && map.get(c) - c === s.d) s.e = c; else segs.push({ s: c, e: c, d: map.get(c) - c }); } segs.push({ s: 0xffff, e: 0xffff, d: 1 });
  const sc = segs.length, p2 = 2 ** Math.floor(Math.log2(sc)); T.cmap = new W().put(0, 1, 3, 1).u32(12).put(4, 16 + sc * 8, 0, sc * 2, p2 * 2, Math.log2(p2), sc * 2 - p2 * 2); segs.forEach((s) => T.cmap.u16(s.e)); T.cmap.u16(0); segs.forEach((s) => T.cmap.u16(s.s)); segs.forEach((s) => T.cmap.u16(s.d)); segs.forEach(() => T.cmap.u16(0));
  T['OS/2'] = new W().put(4, 600, weight, 5, 0, 650, 600, 0, 75, 650, 600, 0, 350, 50, 300, 0); for (let i = 0; i < 10; i++) T['OS/2'].u8(0); T['OS/2'].u32(1).u32(0).u32(0).u32(0).u32(0x52494e47).put(0x40, 32, 0x2019, asc, -desc, 0, asc, desc).u32(1).u32(0).put(SMALL, CAP, 0, 32, 1);
  const nm = [[1, name], [2, weight > 500 ? 'Bold' : 'Regular'], [3, name + weight], [4, name], [6, name + '-' + weight]], str = new W(), rec = []; for (const [id, s] of nm) { const o = str.b.length; for (const ch of s) str.u16(ch.charCodeAt(0)); rec.push([3, 1, 0x409, id, s.length * 2, o]); } T.name = new W().put(0, rec.length, 6 + rec.length * 12); rec.forEach((r) => T.name.put(...r)); T.name.b.push(...str.b);
  T.post = new W().u32(0x30000).u32(0).put(-100, 50).u32(0).u32(0).u32(0).u32(0).u32(0);
  const pairs = set ? NEAR.map(([a, b, v]) => [names[a], names[b], v]) : []; if (!set) for (const [k, v] of Object.entries(KERN)) for (const [a, b, s] of [[k[0], k[1], 1], [k[0], k[1].toLowerCase(), 0.7], [k[0].toLowerCase(), k[1].toLowerCase(), 0.77]]) pairs.push([names[a], names[b], Math.round(v * s * 0.8)]); pairs.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const kp = 2 ** Math.floor(Math.log2(pairs.length)); T.kern = new W().put(0, 1, 0, 14 + pairs.length * 6, 1, pairs.length, kp * 6, Math.log2(kp), (pairs.length - kp) * 6); pairs.forEach((p) => T.kern.put(...p));
  const tags = Object.keys(T).sort(), out = new W(), tp = 2 ** Math.floor(Math.log2(tags.length)); out.u32(0x10000).put(tags.length, tp * 16, Math.log2(tp), (tags.length - tp) * 16); let off = 12 + tags.length * 16;
  const sum = (b) => { let s = 0; for (let i = 0; i < b.length; i += 4) s = (s + (((b[i] << 24) | (b[i + 1] << 16) | (b[i + 2] << 8) | b[i + 3]) >>> 0)) >>> 0; return s; };
  const lens = {}; for (const t of tags) { lens[t] = T[t].b.length; T[t].pad(); } for (const t of tags) { for (const c of t) out.u8(c.charCodeAt(0)); out.u32(sum(T[t].b)).u32(off).u32(lens[t]); off += T[t].b.length; } const buf = new Uint8Array(off); buf.set(out.b, 0); let o = out.b.length; for (const t of tags) { buf.set(T[t].b, o); o += T[t].b.length; } return buf;
}

/** The font of the handwriting, as bytes. */
export const handType = () => build('Ringhand', 400, { thick: 62, thin: 40, flare: -15, space: 8, lean: -0.11, jump: 9 }, HAND);
export async function loadType() { // adds the family "Ringcut" in two weights; the page still works with the fallback if a browser refuses it
  const jobs = [['400', { thick: 74, thin: 38, flare: 17, space: 26 }], ['700', { thick: 104, thin: 58, flare: 17, space: 32 }]];
  await Promise.all(jobs.map(async ([wt, w]) => { try { const f = new FontFace('Ringcut', build('Ringcut', +wt, w).buffer, { weight: wt }); await f.load(); document.fonts.add(f); } catch (e) { console.warn('display type not available', e); } }));
  try { const f = new FontFace('Ringhand', handType().buffer); await f.load(); document.fonts.add(f); } catch (e) { console.warn('handwriting not available', e); }
}
