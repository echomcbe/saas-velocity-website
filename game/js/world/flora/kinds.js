// The list of every plant and rock. Each file (trees_*.js, plants.js, rocks.js) adds its own.
// h = usual height in metres, size = [smallest, largest] scale, type = 'tree' | 'plant' | 'rock', bend = how much it moves aside for walkers,
// yaw = fixed direction (wind-bent trees all lean the same way), far = false when it needs no distant picture, glow = lights up at night.
import { Builder, C, mixC, mulC, add, sub, dot, cross, norm, polar, mix3, grow, spline, at, dirAt, clamp, lerp, smooth, noise, TAU, n3 } from './build.js';
export const KINDS = {}; let count = 0;
export const def = (id, o) => { KINDS[id] = { id, type: 'tree', size: [0.8, 1.2], seed: o.seed ?? 11 + 37 * count++, ...o }; };
/** Builds the mesh of one kind as plain lists. lod 0 = near, 1 = simpler. 'name~' is the picked state of a plant. */
export function buildData(id, lod = 0) { const bare = id.endsWith('~'), k = KINDS[id] || KINDS[bare ? id.slice(0, -1) : id], b = new Builder(k.seed, lod); b.bare = bare; b.H = k.h; b.swayAmp = k.sway ?? (k.type === 'tree' ? 0.02 * k.h + 0.1 : k.type === 'rock' ? 0 : 0.12 * k.h); if (k.type === 'rock') b.swayAmp = 0; k.build(b); return b.data(); }

// ---- shared shapes ---------------------------------------------------------------------------------------------------
/** Cross-section of a trunk with root ridges at the foot. */
export const foot = (k = 5, amt = 0.7, sharp = 9, ph = 0, ridge = 0.06) => (a, t) => 1 + amt * Math.exp(-t * sharp) * Math.pow(0.5 + 0.5 * Math.cos(a * k + ph), 1.4) + ridge * Math.sin(a * (k + 2) + t * 5 + ph);
export const taper = (r0, r1, belly = 0, p = 1) => (t) => lerp(r0, r1, Math.pow(t, p)) * (1 + belly * Math.sin(Math.PI * t));
/** Roots that begin high inside the trunk, swell out of it like folds of cloth, bend outwards and dive into the ground. */
export function roots(b, n, r0, len, o = {}) { // the ends dive, so that they also stay in the ground on a slope
  const U = (o.up ?? 1.1) / 1.1, th = (o.thick ?? 0.42) / 0.42; for (let i = 0; i < n; i++) { const big = i % 2 ? 0.8 : 1.12, a = (o.ph ?? 0) + i / n * TAU + (b.r() - 0.5) * 0.6, l = len * (0.7 + 0.5 * b.r()) * big, d = polar(a), s = polar(a + 0.7 * (b.r() - 0.5)), at3 = (q, y) => [d[0] * r0 * q, y * r0, d[2] * r0 * q], out = (q, y) => [d[0] * r0 + s[0] * l * q, y * r0, d[2] * r0 + s[2] * l * q];
    b.tube(spline([at3(0.12, 2.0 * U), at3(0.78, 1.3 * U), [d[0] * (r0 + l * 0.17), r0 * 0.55 * U, d[2] * (r0 + l * 0.17)], out(0.56, 0.06), out(1, -0.45 - 0.4 * l / r0)], b.lod ? 5 : 8), (t) => r0 * th * big * (0.1 + 0.44 * Math.pow(1 - t, 1.25)) * smooth(-0.12, 0.26, t), { ground: r0 * 0.9, sides: 7, ...o, sway: () => 0 }); }
}
/** The heart of a snow pine: short skirts of needles under the arms, n of them from t0 to t1, R(t) wide, so that nobody looks through the tree. */
export function inside(b, T, t0, t1, R, n) { for (let i = 0; i < n; i++) { const t = t0 + (t1 - t0) * i / (n - 1), p = at(T, t), w = R(t), f = i * 1.7; b.lathe([p[0], p[1] + w * 0.12, p[2]], [[0.06, w * 0.34], [w * 0.5, w * 0.04], [w, -w * 0.5]], { flip: true, sides: b.lod ? 9 : 14, a: '#6a9cb4', a1: '#5b8ca9', b: '#e6f2fb', cover: 0.22, surf: 'grain', uv: 0.8, ru: 9, ao: 0.9, lobe: (a, q) => 1 + (0.16 * Math.sin(a * 5 + f) + 0.08 * Math.sin(a * 9 - f)) * q, lift: (a, q) => w * 0.12 * Math.sin(a * 7 + f) * q }); } }
/** Palm or fern head: arching ribbons all round. */
export function fronds(b, p, n, len, w, o = {}) {
  const r = b.R(), N = b.lod ? Math.max(5, Math.round(n * 0.6)) : n; for (let i = 0; i < N; i++) { const q = (i + 0.5) / N, a = i * 2.39996 + r() * 0.4, el = lerp(o.high ?? 1.15, o.low ?? -0.25, Math.pow(q, o.spread ?? 0.9)), d = polar(a, Math.sin(el)), L = len * (0.82 + 0.3 * r()), pts = [p.slice()]; let dir = d, pos = p; const S = o.n ?? 7; for (let k = 1; k <= S; k++) { dir = norm(add(dir, [0, -1, 0], (o.sag ?? 0.2) * (0.5 + k / S))); pos = add(pos, dir, L / S); pts.push(pos); }
    const old = o.old && q > 1 - o.old; b.strip(pts, (o.taper ? (t) => w * o.taper(t) : w), { cell: o.cell ?? 'frond', a: old ? '#7d6238' : mixC(o.a ?? '#3f7a34', o.a2 ?? o.a ?? '#6fa043', r()), a1: old ? '#b08d4f' : o.a1 ?? '#8fbe4e', b: o.b ?? '#d9c98a', fold: o.fold ?? 0.45, sway: o.sway ?? b.sway(p[1]), swing: (o.swing ?? 0.06) * len, flut: o.flut ?? 0.5, ph: r(), up: o.upv, ao0: 0.45, em: o.em }); }
}
/** Cross-section for thick flat leaves and petals: wide sideways, thin front to back. */
export const flatLobe = (k = 0.3) => (a) => 1 / Math.sqrt(Math.cos(a) ** 2 + (Math.sin(a) / k) ** 2);
/** A thick fleshy leaf along a path, widest at `mid`. */
export function fleshy(b, path, w, o = {}) { const mid = o.mid ?? 0.45, f = (t) => (t < mid ? lerp(o.base ?? 0.5, 1, smooth(0, mid, t)) : Math.pow(Math.max(0, 1 - Math.pow((t - mid) / (1 - mid), o.tip ?? 1.7)), 0.8)); b.tube(path, (t) => w * f(t) + 0.004, { sides: 8, surf: 'skin', uv: 0.8, pow: 1, ...o, lobe: flatLobe(o.k ?? 0.3) }); }
/** Hanging strands under a crown. */
export function hang(b, c, rad, n, len, o = {}) { const r = b.R(), N = b.lod ? Math.max(3, Math.round(n * 0.45)) : n, k = b.lod ? 1.6 : 1; for (let i = 0; i < N; i++) { const a = r() * TAU, q = Math.sqrt(0.25 + 0.75 * r()), x = c[0] + Math.sin(a) * rad * q, z = c[2] + Math.cos(a) * rad * q, y = c[1] - (o.dome ?? 0) * q * q, L = len * (0.55 + 0.6 * r()), sw = b.sway(y), out = polar(a); b.strip([[x, y, z], [x + out[0] * L * 0.05, y - L * 0.34, z + out[2] * L * 0.05], [x + out[0] * L * 0.07, y - L * 0.68, z + out[2] * L * 0.07], [x + out[0] * L * 0.06, y - L, z + out[2] * L * 0.06]], (o.w ?? 0.7) * k, { cell: o.cell ?? 'strand', hang: true, a: o.a ?? '#4c7a3a', a1: o.a1 ?? '#a3c260', b: o.b ?? '#ffffff', up: polar(a), sway: sw, swing: 0.1 * L, flut: 0.35, ph: r(), ao0: 0.6, em: o.em, nUp: 0.4 }); } }
export { Builder, C, mixC, mulC, add, sub, dot, cross, norm, polar, mix3, grow, spline, at, dirAt, clamp, lerp, smooth, noise, TAU, n3 };
