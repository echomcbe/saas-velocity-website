// More ordinary trees, so that no two woods look alike: Elderwood, Goldgrass Plains, Bloomvale.
// Every kind: the grown tree, its young one (_y) and where it says so an old giant (_o). All have fixed seeds.
import { def, foot, taper, roots, hang, add, sub, norm, cross, polar, grow, spline, at, dirAt, lerp, clamp, TAU } from './kinds.js';

// ---- shared by the new trees ------------------------------------------------------------------------------------------
/** A branch from p: a = way round, el = how steeply up (-1..1). Returns its path. */
export function limb(b, p, a, el, len, r0, r1, o = {}) { const L = grow(p, polar(a, el), len, { n: o.n ?? 6, up: o.up ?? 0.05, wob: o.wob ?? 0.2, sag: o.sag ?? 0, r: b.r }); b.tube(L, [r0, r1], { ...o, sides: o.sides ?? 7 }); return L; }
/** One mass of leaves with a smaller one beside and above it, so that no crown is a ball. */
export function mass(b, p, s, leaf, n, flat = 0.55) { const r = b.r, a = r() * TAU; b.crown(p, [s, s * flat, s], { ...leaf, n }); b.crown([p[0] + Math.sin(a) * s * 0.72, p[1] + s * flat * (0.15 + 0.5 * r()), p[2] + Math.cos(a) * s * 0.72], [s * 0.56, s * flat * 0.66, s * 0.56], { ...leaf, n: Math.round(n * 0.34) }); }
/** A hollow in a trunk: a dark mouth with a thick lip, at p, looking the way a. */
export function hollow(b, p, a, w, h, bark, o = {}) {
  const d = polar(a), s = [d[2], 0, -d[0]], P = (q, out, k) => add(add(add(p, s, Math.sin(q) * w * k), [0, 1, 0], Math.cos(q) * h * k), d, out);
  const n = b.lod ? 6 : 12; for (let i = 0; i < n; i++) { const q = i / n * TAU, q1 = (i + 1) / n * TAU; const m = add(p, d, -0.02); const c = [P(q, 0.04, 0.92), P(q1, 0.04, 0.92)]; const v = (x) => b.vert(x, d, 0.5, 0.5, [22, 15, 12], 0.5, [22, 15, 12], o.em ?? 0, 3, {}); const i0 = v(m), i1 = v(c[0]), i2 = v(c[1]); b.tri(i0, i2, i1); }
  const lip = []; for (let i = 0; i <= 12; i++) { const q = i / 12 * TAU + 0.3; lip.push(P(q, 0.04 + 0.05 * Math.sin(q * 3), 1 + 0.1 * Math.sin(q * 5 + a))); } b.tube(lip, () => Math.min(w, h) * 0.17, { ...bark, sides: 6, sway: () => 0 });
}
/** A dead arm: bare, pale, forked and broken at the end. */
export function deadLimb(b, p, a, el, len, r0, c) { const L = limb(b, p, a, el, len, r0, r0 * 0.3, { ...c, wob: 0.34, cap: true, capH: 2.5 }); for (const [t, s] of [[0.45, 1], [0.72, -1]]) limb(b, at(L, t), a + s * (0.8 + 0.5 * b.r()), el + 0.2, len * 0.34, r0 * 0.3, r0 * 0.06, { ...c, n: 4, wob: 0.4, sides: 5 }); return L; }

/** A young tree: side twigs from a third of the height up, leaves at their ends and along the stem itself. */
export function saplingTwigs(b, T, n, len, bark, leaf, s, o = {}) {
  for (let i = 0; i < n; i++) { const q = i / (n - 1), t = 0.27 + 0.61 * q, a = i * 2.39996 + (o.ph ?? 0.5), L = limb(b, at(T, t), a, (o.el ?? 0.3) + 0.3 * q, len * (1.1 - 0.55 * q) * (0.8 + 0.4 * b.r()), len * 0.022, 0.005, { ...bark, sides: 4, n: 3, wob: 0.26, sag: o.sag ?? 0 }); b.crown(L[3], [s, s * (o.flat ?? 0.55), s], { ...leaf, n: 8 }); b.crown(at(L, 0.55), [s * 0.6, s * 0.36, s * 0.6], { ...leaf, n: 4 }); }
  for (const t of [0.5, 0.68, 0.84, 0.94]) b.crown(add(at(T, t), polar(t * 17, 0.2), s * 0.5), [s * 0.62, s * 0.45, s * 0.62], { ...leaf, n: 5 }); b.crown(T[T.length - 1], [s * 0.85, s * 0.7, s * 0.85], { ...leaf, n: 11 });
}

// ---- Elderwood: the silver beech -----------------------------------------------------------------------------------------
const BEECH = { a: '#8d918c', a1: '#c3c4b8', b: '#5f8a3a', surf: 'skin', uv: 1.6 };
const BLEAF = { top: '#b4d654', bot: '#2c5f4c', b: '#e6e47a', cell: ['round2', 'round', 'tiny'], size: 1.6, grad: 1.15 };
def('elder_beech', { h: 20, size: [0.8, 1.2], seed: 8101, sway: 0.45, build(b) { // tall smooth silver beech: a fluted foot, a clean grey stem, steep arms, flat tiers of light leaves
  const T = spline([[0, -0.4, 0], [0.25, 3.5, 0.1], [-0.1, 7.5, 0.3], [0.35, 11, 0], [-0.1, 14.5, -0.2], [0.2, 17.5, 0]], 18), R = (t) => lerp(0.82, 0.14, Math.pow(t, 0.85));
  b.tube(T, R, { ...BEECH, cover: 0.16, sides: 14, lobe: foot(6, 0.85, 12, 0.4, 0.07), ground: 1.6 }); roots(b, 6, 0.78, 2.6, { ...BEECH, cover: 0.3, ph: 0.2 }); b.col(0, 0, 0.95, 9);
  if (!b.lod) for (const [y, a] of [[2.6, 0.6], [4.9, 3.8], [6.4, 2.0]]) { const t = (y + 0.4) / 17.9, p = at(T, t), d = polar(a); b.blob(add(p, d, R(t) * 0.82), [0.16, 0.11, 0.16], 1, { a: '#5c5b52', a1: '#8b8a7e', surf: 'skin' }); }
  let k = 0; for (const [t, a, el, len, s] of [[0.4, 0.5, 0.45, 6.2, 2.4], [0.46, 3.2, 0.6, 6.4, 2.6], [0.55, 1.9, 0.55, 5.6, 2.3], [0.62, 4.8, 0.5, 5.8, 2.5], [0.7, 0.2, 0.6, 4.6, 2.2], [0.77, 2.7, 0.7, 4.4, 2.1], [0.86, 5.4, 0.75, 3.6, 2.0]]) { const L = limb(b, at(T, t), a, el, len, R(t) * 0.55, 0.05, { ...BEECH, up: 0.07, wob: 0.14, n: 7 }); mass(b, add(L[7], [0, 0.3, 0]), s * 1.06, { ...BLEAF, ph: (k += 0.13) }, 26, 0.46); if (t < 0.5 || t > 0.75) continue;
    const M = limb(b, at(L, 0.55), a + (k % 0.26 < 0.13 ? 1.1 : -1.1), 0.12, len * 0.38, 0.09, 0.03, { ...BEECH, sides: 5, n: 4 }); b.crown(add(M[4], [0, 0.15, 0]), [s * 0.66, s * 0.26, s * 0.66], { ...BLEAF, n: 12 }); }
  mass(b, [0.2, 18.4, 0], 2.5, BLEAF, 30, 0.62); b.crown([-0.9, 16.4, 0.9], [1.8, 0.8, 1.8], { ...BLEAF, n: 20 });
  for (const [a, y] of [[1.0, 8.6], [4.0, 9.4]]) { const d = polar(a), p = at(T, (y + 0.4) / 17.9), L = limb(b, p, a, -0.05, 2.2, 0.08, 0.015, { ...BEECH, sag: 0.3, sides: 5, n: 5 }); hang(b, L[5], 0.5, 4, 1.4, { cell: 'strand', w: 0.45, a: '#5f8a3c', a1: '#c4dc66' }); }
  if (!b.lod) { const d = polar(2.4); b.strip(spline([add([0, 0.1, 0], d, 1.05), add([0, 2.4, 0], d, 0.82), add([0.1, 4.6, 0], polar(3.0), 0.66), add([0.2, 6.6, 0.1], polar(3.6), 0.56)], 8), 0.95, { cell: 'ivy', hang: true, a: '#2f5a38', a1: '#6f9a46', b: '#cfe0a0', up: d, sway: 0, flut: 0.25 }); }
} });
def('elder_beech_y', { h: 6, size: [0.75, 1.25], seed: 8102, build(b) { // young beech: a slim whip with a nodding tip, twigs in light layers from low down
  const T = spline([[0, -0.2, 0], [0.18, 1.5, 0.05], [0.02, 3.1, 0.12], [0.2, 4.4, 0.05], [0.75, 5.4, 0], [1.3, 5.7, -0.05]], 14); b.tube(T, taper(0.13, 0.016), { ...BEECH, sides: 7, lobe: foot(4, 0.6, 14), ground: 0.5 }); b.col(0, 0, 0.18, 4);
  saplingTwigs(b, T, 10, 1.6, BEECH, { ...BLEAF, size: 0.6, core: 0 }, 0.48, { el: 0.1, flat: 0.34 });
} });
def('elder_beech_o', { h: 33, size: [0.85, 1.15], seed: 8103, sway: 0.55, build(b) { // the old beech: a hollow fluted foot as wide as a house door and more, three leaders, one broken, bare arms
  const bark = { ...BEECH, a: '#80847e', a1: '#b9bab0', cover: 0.3, uv: 2.4 };
  const T = spline([[0, -0.6, 0], [0.3, 4, 0.2], [-0.2, 8.5, 0.3], [0.3, 12, 0]], 12), R = taper(2.0, 1.25, 0.05);
  const W = foot(7, 0.9, 6, 0.9, 0.13); b.tube(T, R, { ...bark, sides: 22, lobe: W, ground: 2.6, ru: 0.8 }); roots(b, 8, 1.9, 5.4, { ...bark, ph: 0.35, up: 0.95 }); b.col(0, 0, 2.3, 12);
  hollow(b, [Math.sin(3.6) * 2.22, 2.3, Math.cos(3.6) * 2.22], 3.6, 0.8, 1.9, bark); hollow(b, [Math.sin(2.8) * 1.62 + 0.1, 8.2, Math.cos(2.8) * 1.62 + 0.3], 2.8, 0.34, 0.55, bark);
  const lead = [[[0.2, 11, 0], [2.2, 16, 0.8], [3.0, 21, 1.6], [4.4, 27, 2.0]], [[0, 11, 0], [-2.4, 15.5, -0.4], [-3.4, 20.5, -0.2], [-3.6, 26, -1.2]], [[0.2, 11.4, -0.1], [0.4, 17, -2.2], [-0.2, 22, -2.4]]].map((p) => spline(p, 10));
  lead.forEach((L, i) => b.tube(L, [1.1 - 0.12 * i, i === 2 ? 0.45 : 0.2], { ...bark, sides: 12, cap: i === 2, capH: 2.2, lobe: (a, t) => 1 + 0.1 * Math.sin(a * 5 + t * 4) }));
  let k = 0; for (const [i, t, a, el, len, s] of [[0, 0.3, 0.3, 0.2, 8, 3.6], [0, 0.55, 2.2, 0.3, 7, 3.3], [0, 0.75, 0.0, 0.45, 5.5, 3.1], [1, 0.28, 4.2, 0.18, 8.6, 3.7], [1, 0.55, 5.9, 0.35, 6.5, 3.2], [1, 0.78, 3.6, 0.5, 5, 3.0], [2, 0.6, 3.3, 0.4, 5.5, 2.9]]) { const L = limb(b, at(lead[i], t), a, el, len, 0.45, 0.07, { ...bark, up: 0.05, wob: 0.18, n: 7 }); mass(b, add(L[7], [0, 0.5, 0]), s * 1.18, { ...BLEAF, size: 2.7, ph: (k += 0.13) }, 40, 0.46); const M = limb(b, at(L, 0.5), a + 1.2, 0.15, len * 0.4, 0.18, 0.04, { ...bark, sides: 5, n: 4 }); b.crown(add(M[4], [0, 0.2, 0]), [s * 0.62, s * 0.26, s * 0.62], { ...BLEAF, size: 2.2, n: 18 }); }
  mass(b, [4.6, 28.4, 2], 3.6, { ...BLEAF, size: 2.6 }, 46, 0.6); mass(b, [-3.7, 27.4, -1.3], 3.2, { ...BLEAF, size: 2.6 }, 40, 0.6);
  const pale = { a: '#9d9a8e', a1: '#d2cec0', b: '#6a7a50', surf: 'grain', uv: 1.4, cover: 0.05 }; deadLimb(b, [-0.9, 10.6, 0.9], 5.4, 0.3, 7.5, 0.6, pale); deadLimb(b, at(lead[2], 0.9), 1.6, 0.6, 4, 0.28, pale);
  hang(b, [3.4, 14.6, 4.4], 1.6, 7, 3.2, { cell: 'moss', w: 1.2, a: '#5c7a45', a1: '#a9b878' }); hang(b, [-5.4, 14.4, -2.6], 1.5, 6, 2.8, { cell: 'moss', w: 1.2, a: '#5c7a45', a1: '#a9b878' });
  if (!b.lod) for (const [x, y, z, s] of [[1.9, 3.4, 0.7, 0.5], [-1.5, 6.2, -1.0, 0.4], [1.2, 10.6, -1.2, 0.55]]) b.lathe([x, y, z], [[0.02, s * 0.3], [s * 0.8, s * 0.2], [s, -s * 0.05], [s * 0.3, -s * 0.18]], { a: '#c98a4a', a1: '#f0d29a', surf: 'skin', sides: 9 });
} });

// ---- Elderwood: the hazel ------------------------------------------------------------------------------------------------
const HAZEL = { a: '#6e523c', a1: '#a58260', b: '#728c3c', surf: 'birch', uv: 0.9 };
def('elder_hazel', { h: 6.2, size: [0.75, 1.3], seed: 8111, build(b) { // twisted hazel: many stems out of one mossy stool, yellow catkins
  b.blob([0, 0.05, 0], [1.05, 0.5, 1.0], 2, { a: '#4f4332', a1: '#6d8a38', surf: 'skin', rough: 0.3 }); b.col(0, 0, 0.8, 3);
  const leaf = { top: '#d2e066', bot: '#3f6a34', b: '#f4e28a', cell: ['round', 'lobed', 'round2'], size: 1.1 }; let k = 0;
  for (const [a, out, h, tw] of [[0.2, 2.6, 5.4, 1], [1.2, 1.7, 4.2, -1], [2.3, 3.0, 4.6, 1], [3.3, 1.5, 6.0, -1], [4.3, 2.7, 4.0, 1], [5.3, 2.2, 5.0, -1], [2.9, 0.5, 5.6, 1]]) { const P = []; for (let i = 0; i <= 10; i++) { const t = i / 10, q = a + tw * 0.55 * Math.sin(t * 4.2), R = 0.3 + out * Math.pow(t, 1.35); P.push([Math.sin(q) * R, -0.1 + h * t * (1.12 - 0.16 * t), Math.cos(q) * R]); } b.tube(P, [0.17, 0.035], { ...HAZEL, sides: 7, ground: 0.8, lobe: (x, t) => 1 + 0.16 * Math.sin(x * 2 + t * 14 * tw) });
    const e = P[10]; b.crown(add(e, [0, 0.15, 0]), [1.15, 0.62, 1.15], { ...leaf, n: 24, ph: (k += 0.14) }); const M = limb(b, at(P, 0.62), a + tw * 1.3, 0.35, 1.3, 0.05, 0.015, { ...HAZEL, sides: 5, n: 4, wob: 0.34 }); b.crown(M[4], [0.72, 0.42, 0.72], { ...leaf, n: 12 }); hang(b, add(e, [0, -0.35, 0]), 0.75, 4, 0.75, { cell: 'raceme', w: 0.34, a: '#c9a83c', a1: '#f7de7a', b: '#fff2b0' }); }
  if (!b.lod) for (let i = 0; i < 5; i++) { const a = i * 1.35 + 0.6; limb(b, [Math.sin(a) * 0.6, 0.2, Math.cos(a) * 0.6], a, 0.75, 1.5 + b.r(), 0.035, 0.008, { ...HAZEL, sides: 4, n: 4 }); }
} });
def('elder_hazel_y', { h: 1.9, size: [0.7, 1.35], seed: 8112, sway: 0.25, build(b) { // young hazel: a fan of switches with a few broad leaves
  b.blob([0, 0, 0], [0.3, 0.14, 0.3], 1, { a: '#4f4332', a1: '#6d8a38', surf: 'skin', rough: 0.3 }); const leaf = { top: '#dcea72', bot: '#4c7a34', b: '#f4e28a', cell: ['round', 'round2'], size: 0.52, core: 0 };
  for (let i = 0; i < 7; i++) { const a = i * 2.4, L = limb(b, [Math.sin(a) * 0.12, -0.05, Math.cos(a) * 0.12], a, 0.86 - 0.03 * i, 1.25 + 0.6 * b.r(), 0.035, 0.008, { ...HAZEL, sides: 5, n: 5, wob: 0.22, up: 0.04 }); b.crown(L[5], [0.3, 0.24, 0.3], { ...leaf, n: 7 }); b.crown(at(L, 0.65), [0.26, 0.18, 0.26], { ...leaf, n: 4 }); }
} });

// ---- Elderwood: the fallen giant that still lives ------------------------------------------------------------------------
def('elder_fallen', { h: 12, size: [0.85, 1.15], seed: 8121, sway: 0.2, build(b) { // it fell long ago onto its own broken arms, so you walk under it; new trees grow out of its back
  const bark = { a: '#56412f', a1: '#8a6b4e', b: '#557832', cover: 0.44, uv: 2.6 }, T = spline([[-9, 2.2, 0], [-6.4, 4.1, 0.5], [-3.0, 4.6, -0.3], [0.6, 5.3, -0.7], [3.6, 4.7, 0.3], [6.6, 4.0, 0.7], [8.8, 2.1, 0.2], [11.4, 0.8, 1.4], [13.6, 0.3, 3.0]], 24);
  const R = (t) => lerp(2.0, 0.45, Math.pow(t, 0.85)) * (1 + 0.18 * Math.exp(-Math.pow((t - 0.42) * 9, 2)) + 0.1 * Math.exp(-Math.pow((t - 0.72) * 11, 2)));
  b.tube(T, R, { ...bark, sides: 16, cap: true, capH: 2, lobe: (a, t) => 1 + 0.14 * Math.sin(a * 5 + t * 9) + 0.11 * Math.sin(a * 9 - t * 17) + 0.06 * Math.sin(a * 2 + t * 31), sway: () => 0, ru: 0.8 });
  // the root plate: torn out of the ground, roots as thick as a man, earth hanging in them
  for (const [y, z, rx, ry, rz] of [[1.9, 0, 0.7, 1.7, 1.7], [0.6, 1.2, 0.8, 0.9, 1.2], [2.7, -1.1, 0.5, 0.9, 1.0], [0.4, -1.3, 1.1, 0.7, 1.0]]) b.blob([-9.5, y, z], [rx, ry, rz], 2, { a: '#2e221a', a1: '#5c4430', surf: 'stone', rough: 0.55, freq: 2.6, cover: 0.12, b: '#6a8a38' });
  for (const [q, l, k] of [[0.1, 3.6, 1], [0.95, 2.3, -1], [1.5, 3.9, 1], [2.5, 2.6, 1], [3.4, 2.0, -1], [4.3, 3.8, -1], [5.0, 2.4, 1], [5.75, 3.2, -1]]) { const y = Math.cos(q), z = Math.sin(q), P = (u, x, w) => [x, Math.max(-0.7, 1.9 + y * u - 0.28 * w), z * u + y * k * w]; const Q = spline([P(0.4, -8.7, 0), P(l * 0.55, -9.8, 0.2), P(l * 0.8, -10.6, 0.9), P(l, -10.2, 1.5), P(l * 1.22, -10.9, 1.7)], 10); b.tube(Q, [0.6, 0.05], { ...bark, cover: 0.3, sides: 8, sway: () => 0, lobe: (a, t) => 1 + 0.2 * Math.sin(a * 3 + t * 9) }); if (!b.lod) limb(b, at(Q, 0.45), q + 4, -0.2, l * 0.45, 0.14, 0.02, { ...bark, sides: 5, n: 4, wob: 0.6 }); } b.col(-9.6, 0, 1.9, 4);
  // the broken arms it rests on, thick and crooked
  for (const [t, x, z, r] of [[0.17, -6.6, 3.0, 0.85], [0.24, -4.6, -2.8, 0.66], [0.73, 6.0, -3.0, 0.8], [0.79, 8.2, 2.8, 0.5]]) { const p = at(T, t), m = [(p[0] + x) / 2 + 0.5, p[1] * 0.66, (p[2] + z) * 0.66]; b.tube(spline([p, m, [x - 0.3, p[1] * 0.28, z * 0.92], [x, 0.3, z], [x + 0.5, -0.8, z * 1.16]], 11), (u) => r * (1.15 - 0.5 * u + 0.7 * Math.pow(u, 5)), { ...bark, sides: 10, sway: () => 0, ground: 1.5, lobe: (q, u) => 1 + 0.16 * Math.sin(q * 3 + u * 10) + 0.6 * Math.pow(u, 4) * Math.max(0, Math.cos(q * 3)) }); b.col(x, z, r * 0.95, 2.2); }
  b.col(11.6, 1.6, 1.0, 2.4);
  hollow(b, add(at(T, 0.56), [0, -0.15, 1], R(0.56) * 1.02), 0, 1.15, 0.55, { ...bark, cover: 0.3 });
  // splintered stubs of arms that broke off
  for (const [t, a, el, l, r] of [[0.3, 0.3, 0.2, 2.0, 0.55], [0.47, 3.4, 0.45, 2.6, 0.5], [0.66, 0.1, 0.35, 1.7, 0.4], [0.86, 2.6, 0.6, 2.2, 0.3]]) limb(b, at(T, t), a, el, l, r, r * 0.45, { ...bark, sides: 7, n: 4, wob: 0.3, cap: true, capH: 3, sway: () => 0 });
  // the new trees on its back
  const leaf = { top: '#bcd650', bot: '#2e6036', b: '#eede70', cell: ['lobed', 'round', 'bush'], size: 1.6 };
  let k = 0; for (const [t, dx, dz, h, s] of [[0.27, -1.2, 1.0, 4.4, 1.8], [0.5, 0.7, -0.9, 6.6, 2.5], [0.68, 1.5, 0.8, 4.2, 1.8]]) { const p = add(at(T, t), [0, R(t) * 0.6, 0]), S = spline([p, add(p, [dx * 0.55, h * 0.22, dz * 0.6]), add(p, [dx * 0.5, h * 0.62, dz * 0.3]), add(p, [dx, h, dz])], 8); b.tube(S, [0.52 - k * 0.3, 0.09], { ...bark, cover: 0.2, sides: 9, lobe: foot(5, 1.3, 9) }); k += 0.13; mass(b, add(S[8], [0, 0.3, 0]), s, { ...leaf, ph: k }, 30, 0.6); for (const [u, a] of [[0.5, 1.4], [0.72, 4.4]]) { const L = limb(b, at(S, u), a + k * 9, 0.22, s * 1.05, 0.13, 0.03, { ...bark, sides: 5, n: 4, cover: 0.1 }); b.crown(L[4], [s * 0.62, s * 0.36, s * 0.62], { ...leaf, n: 14 }); } }
  // what is left of the old crown still has leaves
  for (const [a, el, len, s] of [[1.2, 0.5, 3.0, 1.4], [2.3, 0.25, 2.6, 1.2], [0.3, 0.6, 2.4, 1.25]]) { const L = limb(b, T[22], a, el, len, 0.3, 0.04, { ...bark, cover: 0.2, sides: 6, n: 5 }); mass(b, L[5], s, leaf, 20, 0.66); }
  deadLimb(b, at(T, 0.6), 3.0, 0.6, 3.8, 0.34, { a: '#8f8474', a1: '#c6bca8', surf: 'grain', uv: 1.2 });
  for (const [t, s] of [[0.2, 1], [0.3, -1], [0.38, 1], [0.48, -1], [0.55, 1], [0.64, -1], [0.7, 1]]) { const p = at(T, t); hang(b, [p[0], p[1] - R(t) * 0.7, p[2] + s * R(t) * 0.68], 0.65, 3, 1.5, { cell: 'moss', w: 0.95, a: '#5c7a45', a1: '#b4c088' }); }
  if (!b.lod) { for (let i = 0; i < 7; i++) { const t = 0.12 + i * 0.11, p = at(T, t), s = i % 2 ? 1 : -1; b.crown([p[0], p[1] + R(t) * 0.88, p[2] + s * R(t) * 0.35], [0.6, 0.34, 0.6], { n: 6, size: 0.8, cell: ['fern', 'tiny'], top: '#a8d258', bot: '#3c6a30', core: 0 }); }
    for (const [x, z, s] of [[-8.2, 2.6, 1.1], [-10.9, -2.2, 0.9], [6.4, -4.0, 0.8]]) for (let i = 0; i < 7; i++) { const a = i / 7 * TAU, d = polar(a); b.strip([[x, 0, z], [x + d[0] * 0.5 * s, 0.9 * s, z + d[2] * 0.5 * s], [x + d[0] * 1.2 * s, 0.75 * s, z + d[2] * 1.2 * s]], 0.6 * s, { cell: 'fern', a: '#3a7236', a1: '#9ac84e', fold: 0.3, sway: 0.03, flut: 0.3 }); } }
} });

// ---- Goldgrass: the white weeping birch ----------------------------------------------------------------------------------
const WHITE = { a: '#e4ded0', a1: '#fbf7ec', b: '#3f332c', surf: 'birch', uv: 1.2 };
const GLEAF = { top: '#ffe268', bot: '#a8641e', b: '#fff6b0', cell: ['tiny', 'tiny2', 'spray'], size: 0.95, grad: 0.9, core: 0.55 };
const GFALL = { cell: 'strand', w: 0.55, a: '#c98a24', a1: '#ffdf5c', b: '#fff2a0' };
/** A few golden strings under a crown: short, narrowing to nothing, with single leaves loose below. */
function veil(b, c, rad, n, len, w) {
  const r = b.R(), N = b.lod ? Math.ceil(n * 0.5) : n; for (let i = 0; i < N; i++) { const a = i * 2.39996 + r() * 0.6, q = 0.55 + 0.45 * r(), x = c[0] + Math.sin(a) * rad * q, z = c[2] + Math.cos(a) * rad * q, y = c[1] - r() * len * 0.25, L = len * (0.6 + 0.6 * r()), sw = b.sway(y);
    b.strip([[x, y, z], [x + Math.sin(a) * L * 0.05, y - L * 0.36, z + Math.cos(a) * L * 0.05], [x + Math.sin(a) * L * 0.07, y - L * 0.7, z + Math.cos(a) * L * 0.07], [x + Math.sin(a) * L * 0.06, y - L, z + Math.cos(a) * L * 0.06]], (t) => w * (1 - 0.86 * t), { cell: 'strand', hang: true, a: '#d09a2a', a1: '#ffe268', b: '#fff6b0', up: polar(a), sway: sw, swing: 0.1 * L, flut: 0.4, ph: r(), ao0: 0.7, nUp: 0.4 });
    if (!b.lod) b.card([x + Math.sin(a) * L * 0.1, y - L * (0.9 + 0.12 * r()), z + Math.cos(a) * L * 0.08], polar(a, 0.2), w * 0.9, w * 1.5, 'lance', '#f4c840', '#fff6b0', { sway: sw + 0.1 * L, flut: 0.9, rot: r() * 6 }); }
}
/** One large mass of gold leaves: a heart and three lobes that run into it. */
function goldHead(b, c, s, k, strings) {
  b.crown(c, [s, s * 0.74, s], { ...GLEAF, n: Math.round(30 + s * 5), size: 0.6 + s * 0.3, ph: k });
  for (let i = 0; i < 3; i++) { const a = k * 9 + i * 2.2, p = [c[0] + Math.sin(a) * s * 0.66, c[1] + s * (i === 1 ? 0.42 : -0.2), c[2] + Math.cos(a) * s * 0.66]; b.crown(p, [s * 0.66, s * 0.48, s * 0.66], { ...GLEAF, n: 14, size: 0.55 + s * 0.27, ph: k + i * 0.1 }); }
  veil(b, add(c, [0, -s * 0.42, 0]), s * 1.0, strings, s * 0.85, 0.2 + s * 0.14);
}
/** One white stem. dark = the black furrowed foot of an old one. Returns its path. */
function birchStem(b, P, r0, k, dark) {
  const T = spline(P, 14); b.tube(T, taper(r0, 0.035, 0, 0.8), { ...WHITE, sides: r0 > 0.4 ? 12 : 9, ground: 0.8, lobe: foot(5, 0.55, 14, k) });
  if (dark) b.tube(T.slice(0, 5), (t) => r0 * (1.1 - 0.34 * t), { a: '#2e2621', a1: '#d8d0c0', b: '#3f332c', surf: 'bark', uv: 0.8, sides: 12, lobe: (a, t) => foot(5, 0.55, 14, k)(a, t * 0.3) * (1 - 0.14 * t * (0.5 + 0.5 * Math.sin(a * 7))), ground: 0.8 });
  return T;
}
/** Arms from a stem up into a head. */
function armsInto(b, T, c, s, r0, k) { for (let i = 0; i < 4; i++) { const a = k + i * 1.7, from = at(T, 0.5 + i * 0.1), to = [c[0] + Math.sin(a) * s * 0.8, c[1] + s * (0.2 * i - 0.35), c[2] + Math.cos(a) * s * 0.8]; b.tube(spline([from, [lerp(from[0], to[0], 0.45), lerp(from[1], to[1], 0.7), lerp(from[2], to[2], 0.45)], to], 5), [r0 * 0.28, 0.012], { ...WHITE, sides: 5 }); } }
def('gold_birch', { h: 11.5, size: [0.8, 1.2], seed: 8201, sway: 0.45, build(b) { // golden weeping birch: three white stems from one foot under three broad heads of gold
  const A = birchStem(b, [[0.1, -0.3, 0], [0.55, 2.6, 0.1], [0.5, 5.6, 0.3], [1.0, 8.2, 0.2], [1.5, 10.2, 0.4]], 0.27, 0.4), B = birchStem(b, [[-0.15, -0.3, 0.05], [-0.8, 2.4, -0.1], [-1.5, 4.8, 0], [-1.7, 6.6, -0.4], [-2.2, 7.9, -0.6]], 0.21, 2.6), C = birchStem(b, [[0, -0.3, -0.15], [-0.05, 2, -0.7], [0.3, 3.8, -1.4], [0.2, 5.2, -1.8], [0.5, 6.4, -2.4]], 0.16, 4.6);
  for (const [T, c, s, k, n, r] of [[A, [1.4, 10.0, 0.3], 2.25, 0.1, 9, 0.27], [B, [-2.3, 7.8, -0.4], 1.85, 0.45, 7, 0.21], [C, [0.6, 6.4, -2.3], 1.45, 0.8, 5, 0.16]]) { armsInto(b, T, c, s, r, k * 7); goldHead(b, c, s, k, n); }
  roots(b, 6, 0.36, 1.3, { ...WHITE, a: '#8c8070', ph: 0.5 }); b.col(0, 0, 0.55, 5);
} });
def('gold_birch_y', { h: 3.6, size: [0.7, 1.3], seed: 8202, sway: 0.35, build(b) { // young birch: a white whip with a bowed tip, gold twigs from low down
  const T = spline([[0, -0.2, 0], [0.05, 1.2, 0], [0.18, 2.3, 0.08], [0.55, 3.15, 0.1], [1.05, 3.35, 0.15]], 12); b.tube(T, taper(0.075, 0.01), { ...WHITE, sides: 6 }); b.col(0, 0, 0.1, 2.5);
  saplingTwigs(b, T, 9, 0.95, WHITE, { ...GLEAF, size: 0.36, core: 0 }, 0.27, { el: 0.35, sag: 0.3 }); veil(b, T[11], 0.2, 4, 0.55, 0.16);
} });
def('gold_birch_o', { h: 19, size: [0.85, 1.15], seed: 8203, sway: 0.55, build(b) { // old birch: black furrowed foot, a hollow, dead white spars between four great heads of gold
  const A = birchStem(b, [[0.2, -0.4, 0], [0.9, 4, 0.2], [0.6, 8.6, 0.6], [1.6, 13, 0.4], [2.4, 16.6, 0.8]], 0.72, 0.4, true), B = birchStem(b, [[-0.4, -0.4, 0.1], [-1.5, 3.8, -0.2], [-3.0, 7.6, 0], [-3.2, 10.6, -0.8], [-4.2, 13.2, -1.0]], 0.56, 2.6, true), C = birchStem(b, [[0, -0.4, -0.4], [0, 3, -1.3], [0.7, 6.4, -2.6], [0.6, 8.8, -3.2], [1.2, 10.6, -4.2]], 0.34, 4.6);
  for (const [T, c, s, k, n, r] of [[A, [2.3, 16.4, 0.7], 3.7, 0.1, 10, 0.72], [B, [-4.3, 13.0, -0.8], 3.0, 0.4, 8, 0.56], [C, [1.3, 10.6, -4.0], 2.3, 0.65, 6, 0.34], [A, [3.6, 11.0, 2.2], 2.1, 0.9, 6, 0.4]]) { armsInto(b, T, c, s, r, k * 7); goldHead(b, c, s, k, n); }
  roots(b, 8, 0.95, 3.0, { a: '#2e2621', a1: '#9a9082', surf: 'bark', uv: 1, ph: 0.5 }); b.col(0, 0, 1.3, 7);
  hollow(b, [1.02, 2.1, -0.02], 1.55, 0.28, 0.75, { a: '#2e2621', a1: '#5a4a3c', uv: 0.6 });
  deadLimb(b, [0.7, 9.4, 0.6], 5.0, 0.3, 5, 0.28, { ...WHITE, a: '#bdb5a6' }); deadLimb(b, [-2.6, 6.8, 0], 4.3, 0.2, 3.6, 0.2, { ...WHITE, a: '#bdb5a6' });
} });

// ---- Goldgrass: the low thorn tree ---------------------------------------------------------------------------------------
const THORN = { a: '#4a3626', a1: '#8a6a46', b: '#a8924e', cover: 0.1, uv: 1.2 };
const TLEAF = { top: '#ecd27a', bot: '#6e6a2c', b: '#fff2c0', cell: ['lance2', 'tiny', 'spray'], size: 0.9, grad: 0.9, core: 0.6, under: -0.2 };
/** A bare crooked twig with thorns. */
function twig(b, p, a, el, len, r) { const L = limb(b, p, a, el, len, r, 0.008, { ...THORN, sides: 4, n: 4, wob: 0.55 }); if (!b.lod) for (let i = 1; i < 4; i++) b.tube([L[i], add(L[i], polar(a + i * 2.2, 0.4), 0.2)], [r * 0.35, 0.003], { ...THORN, a: '#d8c8a0', sides: 3 }); }
def('gold_thorn', { h: 5.6, size: [0.75, 1.3], seed: 8211, sway: 0.2, build(b) { // hay thorn: low and much wider than high, level shelves of straw leaves, thorns all round
  const T = spline([[0, -0.3, 0], [0.3, 0.7, 0.1], [-0.1, 1.5, 0.15], [0.25, 2.1, 0]], 8); b.tube(T, taper(0.52, 0.32), { ...THORN, sides: 11, lobe: (a, t) => foot(5, 0.9, 7, 0.3)(a, t) + 0.14 * Math.sin(a * 3 + t * 8), ground: 0.9 }); roots(b, 6, 0.5, 1.8, { ...THORN, up: 0.6 }); b.col(0.1, 0, 0.6, 2.4);
  let k = 0; for (const [a, len, y, s] of [[0.4, 4.6, 4.2, 1.8], [1.5, 3.4, 5.0, 1.55], [2.7, 4.9, 3.6, 1.75], [3.7, 2.6, 4.8, 1.4], [4.7, 4.4, 4.4, 1.7], [5.8, 3.2, 3.2, 1.25]]) { const d = polar(a), s0 = at(T, 0.86 + 0.14 * (k % 0.3 > 0.14 ? 1 : 0)), e = [d[0] * len, y, d[2] * len], L = spline([s0, [d[0] * len * 0.22 - d[2] * 0.4, lerp(s0[1], y, 0.66), d[2] * len * 0.22 + d[0] * 0.4], [d[0] * len * 0.62 + d[2] * 0.35, y - 0.55, d[2] * len * 0.62 - d[0] * 0.35], e], 9); b.tube(L, [0.24, 0.045], { ...THORN, sides: 7 }); k += 0.13;
    b.crown(add(e, [0, 0.2, 0]), [s, s * 0.24, s * 0.82], { ...TLEAF, n: 34, ph: k }); b.crown(add(at(L, 0.68), [d[2] * 0.7, 0.55, -d[0] * 0.7]), [s * 0.66, s * 0.2, s * 0.66], { ...TLEAF, n: 16 }); twig(b, at(L, 0.45), a + 1.4, -0.1, 1.3, 0.05); twig(b, at(L, 0.8), a - 1.3, 0.25, 1.1, 0.035); twig(b, e, a + 0.2, 0.1, 1.0, 0.03); }
  b.crown([0.1, 5.2, 0], [1.6, 0.42, 1.6], { ...TLEAF, n: 26 }); twig(b, at(T, 0.7), 2.1, 0.05, 1.7, 0.07);
} });
def('gold_thorn_y', { h: 1.7, size: [0.7, 1.35], seed: 8212, sway: 0.12, build(b) { // young thorn: a tangle of thorny sticks with straw tufts
  const leaf = { ...TLEAF, size: 0.45, core: 0 }; for (let i = 0; i < 8; i++) { const a = i * 2.4, L = limb(b, [Math.sin(a) * 0.08, -0.05, Math.cos(a) * 0.08], a, 0.45 + 0.06 * i, 0.8 + 0.7 * b.r(), 0.045, 0.008, { ...THORN, sides: 5, n: 4, wob: 0.5 }); twig(b, at(L, 0.6), a + 1.5, 0.2, 0.45, 0.018); if (i % 4 !== 3) b.crown(add(L[4], [0, 0.04, 0]), [0.34, 0.12, 0.34], { ...leaf, n: 9 }); }
} });

// ---- Bloomvale: the weeping rose cherry ----------------------------------------------------------------------------------
const WEEP = { a: '#3f2a31', a1: '#7a525a', b: '#8aa050', cover: 0.12, uv: 1.3 };
const RLEAF = { top: '#ffc4d6', bot: '#b0447a', b: '#ff98ba', cell: ['blossom2', 'blossom', 'blossom2'], size: 0.95, grad: 0.8, flut: 0.6, core: 0.42 };
const RFALL = { cell: 'raceme', a: '#b83c74', a1: '#ff9cc0', b: '#f4729e' };
/** An arm that climbs, bends over and lets its flowers fall. p = start, a = way, out = reach, top = height of the bend, drop = how far the end hangs below it. */
function weepArm(b, p, a, out, top, drop, r0, s, fall, bark = WEEP, leaf = RLEAF, str = RFALL) {
  const d = polar(a), P = (q, y, w) => [p[0] + d[0] * out * q + d[2] * w, y, p[2] + d[2] * out * q - d[0] * w], L = spline([p, P(0.18, lerp(p[1], top, 0.75), 0.25), P(0.52, top, -0.2), P(0.86, top - drop * 0.3, 0.15), P(1.04, top - drop, 0)], 12); b.tube(L, [r0, r0 * 0.14], { ...bark, sides: r0 > 0.25 ? 10 : 7 });
  for (const [t, q] of [[0.5, 1], [0.7, 0.9], [0.9, 0.72]]) { const c = add(at(L, t), [0, 0.15, 0]); b.crown(c, [s * q, s * q * 0.5, s * q], { ...leaf, n: Math.round(15 * q) }); hang(b, add(c, [0, -0.1, 0]), s * q * 0.85, 5, fall * (0.6 + 0.5 * t), { ...str, w: 0.7 + s * 0.14 }); }
  return L;
}
def('bloom_weeper', { h: 7.6, size: [0.8, 1.2], seed: 8301, sway: 0.35, build(b) { // weeping rose cherry: a dark twisted stem, arms like a fountain, curtains of blossom you can walk into
  const T = spline([[0, -0.3, 0], [0.4, 1.1, 0.15], [-0.15, 2.3, 0.3], [-0.05, 3.3, -0.1], [0.3, 4.2, 0]], 12); b.tube(T, taper(0.52, 0.3), { ...WEEP, sides: 12, lobe: (a, t) => foot(5, 0.85, 9, 0.4)(a, t) + 0.12 * Math.sin(a * 3 + t * 7), ground: 1 }); roots(b, 6, 0.5, 1.6, WEEP); b.col(0.1, 0, 0.6, 3.6);
  for (const [t, a, out, top, drop, r] of [[0.96, 0.3, 4.2, 6.9, 2.6, 0.22], [1, 1.5, 3.4, 7.6, 2.4, 0.2], [0.9, 2.6, 4.4, 6.2, 2.4, 0.2], [1, 3.7, 3.6, 7.2, 2.8, 0.2], [0.84, 4.8, 4.0, 5.8, 2.0, 0.17], [0.94, 5.7, 2.6, 7.0, 2.2, 0.16]]) weepArm(b, at(T, t), a, out, top, drop, r, 1.25, 2.6);
  b.crown([0.2, 6.3, 0], [1.6, 0.9, 1.6], { ...RLEAF, n: 26 }); limb(b, at(T, 0.5), 2.0, 0.1, 1.2, 0.09, 0.02, { ...WEEP, sides: 5 });
} });
def('bloom_weeper_y', { h: 2.6, size: [0.75, 1.3], seed: 8302, sway: 0.25, build(b) { // young weeper: a slim stem with a bowed tip, drooping twigs of blossom from low down
  const T = spline([[0, -0.2, 0], [0.04, 0.9, 0], [0.14, 1.7, 0.05], [0.42, 2.3, 0.05], [0.85, 2.4, 0.1], [1.1, 2.1, 0.12]], 14); b.tube(T, taper(0.08, 0.012), { ...WEEP, sides: 6 }); b.col(0, 0, 0.12, 2);
  saplingTwigs(b, T, 8, 0.8, WEEP, { ...RLEAF, size: 0.34, core: 0 }, 0.2, { el: 0.4, sag: 0.45 }); for (const t of [0.72, 0.88, 1]) hang(b, at(T, t), 0.16, 2, 0.6, { ...RFALL, w: 0.22 });
} });
def('bloom_weeper_o', { h: 14, size: [0.85, 1.15], seed: 8303, sway: 0.5, build(b) { // the old weeper: split hollow stem, two arms that have sunk to the ground and rest there, a hall of blossom
  const bark = { ...WEEP, cover: 0.34, uv: 2 }, T = spline([[0, -0.4, 0], [0.7, 2, 0.2], [-0.2, 4, 0.5], [0, 5.8, -0.2], [0.5, 7.6, 0]], 14), W = (a, t) => foot(6, 0.9, 6, 0.4)(a, t) + 0.18 * Math.sin(a * 3 + t * 8);
  b.tube(T, taper(1.35, 0.7), { ...bark, sides: 18, lobe: W, ground: 1.8 }); roots(b, 8, 1.3, 3.8, bark); b.col(0.2, 0, 1.5, 7); hollow(b, [Math.sin(3.4) * 1.45 + 0.4, 1.7, Math.cos(3.4) * 1.45 + 0.15], 3.4, 0.52, 1.3, bark);
  for (const [t, a, out, top, drop, r] of [[0.95, 0.3, 8.2, 12.6, 5.0, 0.52], [1, 1.6, 6.2, 14, 4.4, 0.46], [0.85, 2.7, 8.6, 10.8, 4.4, 0.46], [1, 3.9, 6.8, 13.2, 5.4, 0.46], [0.8, 4.9, 7.6, 10.4, 3.8, 0.4], [0.92, 5.8, 5.0, 12.4, 4.0, 0.36]]) weepArm(b, at(T, t), a, out, top, drop, r, 2.3, 5.2, bark, { ...RLEAF, size: 1.6 });
  for (const [a, x] of [[0.95, 7.6], [4.35, 8.2]]) { const d = polar(a), L = spline([at(T, 0.45), [d[0] * x * 0.35, 4.2, d[2] * x * 0.35], [d[0] * x * 0.7, 1.4, d[2] * x * 0.7], [d[0] * x, 0.25, d[2] * x], [d[0] * (x + 1.5), 1.6, d[2] * (x + 1.5)], [d[0] * (x + 2.1), 3.4, d[2] * (x + 2.1)]], 16); b.tube(L, [0.55, 0.1], { ...bark, sides: 10, ground: 1.2 }); b.col(d[0] * x, d[2] * x, 0.6, 1.6); const c = add(L[16], [0, 0.3, 0]); mass(b, c, 1.4, RLEAF, 28, 0.6); hang(b, c, 1.2, 8, 2.2, { ...RFALL, w: 0.7 }); }
  mass(b, [0.3, 12, 0], 2.8, { ...RLEAF, size: 1.6 }, 38, 0.55); deadLimb(b, at(T, 0.7), 2.1, 0.35, 3.6, 0.3, { a: '#54424a', a1: '#a08a8e', surf: 'grain', uv: 1 });
} });

// ---- Bloomvale: the lemon blossom tree -----------------------------------------------------------------------------------
const LBARK = { a: '#705c4a', a1: '#ab9274', b: '#98a84c', cover: 0.14, uv: 1.4 };
const LLEAF = { top: '#fbe84a', bot: '#4e6418', b: '#f8e44a', cell: ['blossom', 'blossom2', 'round2', 'blossom'], size: 1.05, grad: 0.85, flut: 0.55 };
def('bloom_lemon', { h: 7, size: [0.8, 1.25], seed: 8311, build(b) { // lemon blossom tree: two stems that part low, a round heaped head in many small clouds, fruit and petals
  const T = spline([[0, -0.3, 0], [0.05, 0.7, 0], [0, 1.3, 0]], 4); b.tube(T, taper(0.46, 0.38), { ...LBARK, sides: 11, lobe: foot(5, 0.8, 9, 1), ground: 0.8 }); roots(b, 5, 0.42, 1.3, LBARK); b.col(0, 0, 0.55, 3);
  const stems = [[[0, 1.1, 0], [-0.7, 2.2, 0.15], [-0.9, 3.3, 0.1], [-1.5, 4.4, 0.2]], [[0, 1.0, 0], [0.6, 2.0, -0.1], [0.65, 3.2, 0.2], [1.1, 4.6, -0.2]]].map((p) => spline(p, 8)); for (const S of stems) b.tube(S, [0.27, 0.11], { ...LBARK, sides: 9, lobe: (a, t) => 1 + 0.1 * Math.sin(a * 3 + t * 8) });
  let k = 0; for (const [i, t, x, y, z, s] of [[0, 1, -2.6, 5.0, 0.4, 1.35], [0, 0.7, -2.2, 3.7, 1.7, 1.05], [0, 0.9, -1.0, 5.9, -0.9, 1.35], [0, 0.8, -1.7, 4.2, -2.0, 1.1], [1, 1, 1.2, 6.1, -0.2, 1.45], [1, 0.75, 2.6, 4.3, -0.9, 1.2], [1, 0.85, 1.6, 4.7, 1.8, 1.25], [1, 0.95, 0.1, 5.3, 1.0, 1.2], [0, 0.6, 0.2, 4.1, -0.2, 0.9]]) { const p = at(stems[i], t); b.tube(spline([p, [lerp(p[0], x, 0.5), lerp(p[1], y, 0.66), lerp(p[2], z, 0.5)], [x, y, z]], 6), [0.11, 0.03], { ...LBARK, sides: 6 }); b.crown([x, y, z], [s, s * 0.68, s], { ...LLEAF, ...(y < 4.8 ? { top: '#d2c434', bot: '#33480f', b: '#c6b222' } : y < 5.2 ? { b: '#ecd430' } : { b: '#fff264' }), n: 32, ph: (k += 0.11) }); }
  const low = { ...LLEAF, top: '#98981e', bot: '#1e3410', b: '#8c8a16', cell: ['round2', 'round', 'blossom'], size: 0.95 }; for (const [x, y, z, s] of [[-2.0, 3.45, 0.6, 1.0], [1.8, 3.6, 0.3, 1.15], [0, 3.9, -1.7, 1.1], [0.3, 3.7, 1.7, 0.95], [-0.4, 4.3, 0, 1.2]]) b.crown([x, y, z], [s, s * 0.52, s], { ...low, n: 18 });
  for (const [x, y, z] of [[-3.6, 5.3, 0.7], [-1.2, 6.8, -0.8], [1.6, 7.0, 0], [3.5, 4.8, -0.9], [2.0, 5.0, 2.9], [-2.6, 4.0, 2.4], [-2.1, 4.7, -3.0], [0.3, 5.9, 1.9]]) b.crown([x, y, z], [0.4, 0.3, 0.4], { n: 6, size: 0.52, cell: ['blossom'], top: '#fffef2', bot: '#e8e6c8', b: '#ffffff', core: 0 });
  for (const [x, y, z] of [[-2.9, 4.5, 0.9], [2.9, 3.9, -0.6], [1.6, 4.1, 2.3], [-0.6, 3.9, 1.9], [0.4, 4.6, -1.9]]) { b.tube([[x * 0.85, y + 0.5, z * 0.85], [x, y + 0.14, z]], [0.02, 0.012], { ...LBARK, sides: 3 }); b.blob([x, y, z], [0.16, 0.2, 0.16], 1, { a: '#f4b820', a1: '#ffe04a', surf: 'skin', rough: 0.05, gloss: 0.3 }); }
  hang(b, [1.5, 4.0, 1.3], 0.9, 4, 1.1, { cell: 'raceme', w: 0.5, a: '#c8a81c', a1: '#ffe83c', b: '#ffd81c' }); hang(b, [-2.0, 3.9, -0.6], 0.9, 4, 1.0, { cell: 'raceme', w: 0.5, a: '#c8a81c', a1: '#ffe83c', b: '#ffd81c' });
} });
def('bloom_lemon_y', { h: 2.4, size: [0.75, 1.3], seed: 8312, sway: 0.2, build(b) { // young lemon: a little stem with a leaning tip, leafy twigs from low down, a first few white flowers
  const T = spline([[0, -0.2, 0], [0.05, 0.7, 0], [-0.04, 1.35, 0.04], [0.12, 1.85, 0], [0.4, 2.15, 0]], 9); b.tube(T, taper(0.075, 0.016), { ...LBARK, sides: 6 }); b.col(0, 0, 0.1, 1.8);
  saplingTwigs(b, T, 8, 0.7, LBARK, { ...LLEAF, size: 0.32, core: 0 }, 0.2, { el: 0.35 }); for (const p of [[0.55, 2.2, 0.2], [-0.4, 1.4, 0.15], [0.15, 1.1, -0.4]]) b.crown(p, [0.12, 0.1, 0.12], { n: 4, size: 0.24, cell: ['blossom'], top: '#fffef2', bot: '#e8e6c8', b: '#ffffff', core: 0 });
} });
