// More ordinary trees (see trees_forest.js): Stormbreak Cliffs, Duskmoor, Cogspire.
import { def, foot, taper, roots, hang, mixC, add, sub, norm, polar, grow, spline, at, lerp, clamp, TAU } from './kinds.js';
import { limb, mass, hollow, deadLimb, saplingTwigs } from './trees_forest.js';

// ---- Stormbreak Cliffs (the sea wind pushes everything towards +x) -------------------------------------------------------
const ROWAN = { a: '#6c5a56', a1: '#a8968c', b: '#8a9460', cover: 0.18, surf: 'birch', uv: 1.2 };
const ROLEAF = { top: '#b6c45a', bot: '#27503a', b: '#e6b04a', cell: ['lance', 'lance2', 'spray'], size: 0.95, grad: 1 };
/** A flat bunch of red berries. */
function berries(b, p, s) { if (b.lod) { b.blob(p, [s * 1.7, s, s * 1.7], 0, { a: '#c41c18', a1: '#ff4a2a', surf: 'skin', gloss: 0.4 }); return; } for (let i = 0; i < 4; i++) { const a = i * 2.4, q = i ? s * 1.3 : 0; b.blob([p[0] + Math.sin(a) * q, p[1] - (i % 3) * s * 0.4, p[2] + Math.cos(a) * q], s, 0, { a: '#b81414', a1: '#ff5030', surf: 'skin', gloss: 0.45, rough: 0.04, em: 0.05 }); } }
/** A cushion of leaves that the wind has drawn out, with berries on its lee side. */
function rowanHead(b, p, s, k, n) { b.crown(p, [s * 1.3, s * 0.56, s], { ...ROLEAF, n: 21, ph: k }); b.crown([p[0] + s * 0.9, p[1] + s * 0.12, p[2] + s * 0.2 * Math.sin(k * 9)], [s * 0.9, s * 0.34, s * 0.6], { ...ROLEAF, n: 9 }); for (let i = 0; i < n; i++) { const a = k * 11 + i * 2.1, d = polar(a); berries(b, [p[0] + d[0] * s * 1.1 + 0.2, p[1] - s * (0.42 - 0.3 * Math.max(0, Math.sin(a * 3))), p[2] + d[2] * s * 1.05], 0.17); } }
def('storm_rowan', { h: 6.4, size: [0.75, 1.3], yaw: 0.25, seed: 8701, sway: 0.3, build(b) { // wind-bent rowan: two grey stems that lean away from the sea, red berry plates
  const A = spline([[0, -0.3, 0], [0.25, 1.3, 0.1], [0.9, 2.6, 0.2], [1.9, 3.6, 0.15], [3.0, 4.2, 0.3]], 12), B = spline([[-0.1, -0.3, -0.1], [-0.05, 1.5, -0.45], [0.35, 3.0, -0.8], [1.1, 4.3, -0.9], [2.1, 5.1, -1.0]], 12);
  b.tube(A, taper(0.34, 0.09), { ...ROWAN, sides: 10, lobe: foot(4, 0.9, 10, 2), ground: 0.8 }); b.tube(B, taper(0.27, 0.07), { ...ROWAN, sides: 9, lobe: foot(4, 0.7, 10), ground: 0.8 }); roots(b, 6, 0.36, 1.7, { ...ROWAN, ph: 0.2 }); b.col(0.1, 0, 0.5, 3);
  let k = 0; for (const [T, t, a, el, len, s] of [[A, 0.5, 0.5, 0.3, 1.6, 0.9], [A, 0.68, 2.6, 0.45, 1.5, 0.95], [A, 0.98, 1.6, 0.2, 1.3, 1.15], [B, 0.55, 3.7, 0.35, 1.4, 0.85], [B, 0.75, 0.9, 0.6, 1.2, 0.9], [B, 0.98, 1.5, 0.45, 1.2, 1.1]]) { const L = limb(b, at(T, t), a, el, len, 0.09, 0.02, { ...ROWAN, sides: 6, n: 5, up: 0.04 }); rowanHead(b, add(L[5], [0.3, 0.2, 0]), s, (k += 0.13), 2); }
  for (const [t, a] of [[0.3, 4.4], [0.45, 5.1]]) limb(b, at(B, t), a, 0.1, 0.9, 0.05, 0.008, { ...ROWAN, sides: 4, n: 4, wob: 0.5 });
} });
def('storm_rowan_y', { h: 2.2, size: [0.7, 1.3], yaw: 0.25, seed: 8702, sway: 0.25, build(b) { // young rowan: leaning already, leaves in fans all along
  const T = spline([[0, -0.2, 0], [0.1, 0.7, 0], [0.4, 1.35, 0.05], [0.85, 1.85, 0.05], [1.4, 2.05, 0.1]], 10); b.tube(T, taper(0.07, 0.012), { ...ROWAN, sides: 6 }); b.col(0, 0, 0.1, 1.5);
  saplingTwigs(b, T, 8, 0.65, ROWAN, { ...ROLEAF, size: 0.34, core: 0 }, 0.2, { el: 0.4, flat: 0.4 }); berries(b, [1.45, 1.92, 0.2], 0.05);
} });
const RIVEN = { a: '#4c3830', a1: '#8c6a54', b: '#6c7458', cover: 0.12, uv: 1.5 }, RAW = { a: '#c88c50', a1: '#f0cc90', b: '#c88c50', surf: 'grain', uv: 0.9 };
const SEA = { top: '#8cae6c', bot: '#163a38', b: '#ccd490', cell: ['needle', 'bough', 'needle'], size: 1.3, under: -0.2, grad: 1, core: 0.72 };
def('storm_riven', { h: 10, size: [0.8, 1.2], yaw: 0.2, seed: 8711, sway: 0.2, glow: true, build(b) { // pine that lightning cleft to the knees: one half broken and raw, the other still green
  const S = [[0, -0.4, 0], [0.05, 0.9, 0], [0.1, 2.0, 0]]; b.tube(S, [0.78, 0.6], { ...RIVEN, sides: 14, lobe: foot(5, 0.8, 7, 0.4, 0.1), ground: 1.1 }); roots(b, 7, 0.72, 2.2, RIVEN); b.col(0, 0, 0.85, 4);
  const A = spline([[0.25, 1.6, 0], [1.1, 3.4, 0.1], [1.7, 5.6, 0], [2.6, 7.4, 0.2], [4.0, 8.6, 0]], 14), B = spline([[-0.2, 1.6, 0], [-1.0, 3.0, -0.1], [-1.55, 4.6, -0.2], [-1.7, 6.0, -0.3]], 10);
  b.tube(A, taper(0.46, 0.1), { ...RIVEN, sides: 12, lobe: (a, t) => 1 + 0.08 * Math.sin(a * 5 + t * 8) }); b.tube(B, taper(0.44, 0.24), { ...RIVEN, sides: 12, lobe: (a, t) => 1 + 0.1 * Math.sin(a * 6 + t * 9) });
  for (const [o, h, r] of [[[0.1, 0, 0.1], 1.9, 0.18], [[-0.12, -0.2, -0.08], 1.0, 0.15], [[0.02, -0.1, -0.18], 1.4, 0.12]]) { const p = add(B[10], o); b.tube([p, add(p, [o[0] * 0.5 - 0.1, h * 0.55, o[2]]), add(p, [o[0] - 0.28, h, o[2] * 1.5])], [r, 0.004], { ...RAW, sides: 4 }); }
  // the raw inner faces and the burnt track of the bolt
  b.strip(spline([[0.12, 0.7, 0.62], [-0.3, 1.8, 0.46], [-0.75, 2.9, 0.42], [-1.3, 4.3, 0.2], [-1.62, 5.9, 0.02]], 10), 0.34, { surf: 'grain', a: '#d89c5c', a1: '#f4d29a', up: [0, 0, 1], sway: 0, flut: 0 });
  b.strip(spline([[0.14, 0.9, 0.66], [0.55, 2.2, 0.55], [1.05, 3.4, 0.55], [1.45, 4.8, 0.4], [1.75, 5.9, 0.34]], 10), 0.2, { surf: 'grain', a: '#1c1412', a1: '#3a2a24', up: [0, 0, 1], sway: 0, flut: 0 });
  b.tube([[0.1, 1.0, 0.7], [0.0, 1.6, 0.66], [0.2, 2.0, 0.66], [0.05, 2.5, 0.56]], [0.05, 0.012], { a: '#ffd070', a1: '#ff8820', surf: 'skin', sides: 4, em: 0.7 });
  let k = 0; for (const [t, a, el, len, s] of [[0.55, 1.2, 0.2, 2.2, 1.2], [0.66, 2.5, 0.25, 2.0, 1.1], [0.78, 0.5, 0.3, 2.1, 1.3], [0.88, 1.9, 0.35, 1.7, 1.15], [0.99, 1.45, 0.25, 1.4, 1.4]]) { const L = limb(b, at(A, t), a, el, len, 0.13, 0.035, { ...RIVEN, sides: 6, up: 0.02 }); b.crown(add(L[6], [0.45, 0.2, 0]), [s * 1.4, s * 0.36, s * 0.95], { ...SEA, n: 34, ph: (k += 0.13) }); b.crown(add(at(L, 0.55), [0.3, 0.3, 0]), [s * 0.8, s * 0.26, s * 0.65], { ...SEA, n: 13 }); }
  const L = limb(b, at(B, 0.6), 4.2, 0.2, 1.8, 0.13, 0.03, { ...RIVEN, sides: 6 }); b.crown(add(L[6], [0.2, 0.15, 0]), [0.9, 0.3, 0.6], { ...SEA, n: 18 });
  deadLimb(b, at(B, 0.85), 4.9, 0.4, 2.2, 0.16, { ...RIVEN, a: '#7a6a60', a1: '#b8aa9c' }); limb(b, at(A, 0.3), 4.5, 0.1, 1.0, 0.11, 0.04, { ...RIVEN, sides: 5, n: 4, cap: true });
} });

// ---- Duskmoor: the black alder -------------------------------------------------------------------------------------------
const ALDER = { a: '#19151c', a1: '#3a3240', b: '#4e6a4a', cover: 0.22, uv: 1.3 };
const ALEAF = { top: '#6e9a78', bot: '#1c2440', b: '#a882d8', cell: ['round2', 'round', 'bush'], size: 1.15, grad: 1.1 };
const CATKIN = { cell: 'raceme', a: '#6c3c9c', a1: '#c090f0', b: '#d4aaff' };
/** One black stem with its narrow stacked head. */
function alderStem(b, P, r0, s, k) { const T = spline(P, 12); b.tube(T, taper(r0, 0.04, 0, 0.9), { ...ALDER, sides: 10, lobe: foot(5, 0.7, 12, k), ground: 0.9 });
  for (let i = 0; i < 5; i++) { const t = 0.38 + i * 0.132, a = k * 5 + i * 2.4, w = s * (1.1 - i * 0.11), L = limb(b, at(T, t), a, 0.12 + 0.07 * i, w * 1.15, r0 * 0.28 * (1.2 - t), 0.014, { ...ALDER, sides: 5, n: 4, wob: 0.24 }); b.crown(add(L[4], [0, 0.1, 0]), [w * 0.8, w * 0.52, w * 0.8], { ...ALEAF, n: 15, size: 1.2, ph: k + i * 0.17 }); hang(b, add(L[3], [0, -w * 0.25, 0]), w * 0.8, 4, 1.2 + 0.35 * s, { ...CATKIN, w: 0.5 }); }
  b.crown(T[12], [s * 0.5, s * 0.85, s * 0.5], { ...ALEAF, n: 16 }); }
def('dusk_alder', { h: 11, size: [0.75, 1.25], seed: 8801, sway: 0.35, build(b) { // black alder: a clump of dark poles on root knees, violet catkins
  alderStem(b, [[0.15, -0.3, 0], [0.5, 2.8, 0.1], [0.4, 5.8, 0.25], [0.8, 8.2, 0.2], [0.9, 10.2, 0.1]], 0.34, 1.6, 0.3); alderStem(b, [[-0.25, -0.3, 0.1], [-0.9, 2.4, 0.2], [-1.3, 4.6, 0.3], [-1.6, 6.4, 0.2], [-2.0, 8.0, 0.4]], 0.24, 1.3, 1.9); alderStem(b, [[0, -0.3, -0.3], [0, 1.8, -0.8], [0.3, 3.6, -1.3], [0.4, 5.0, -1.8], [0.3, 6.4, -2.0]], 0.19, 1.05, 3.5);
  roots(b, 6, 0.5, 1.8, { ...ALDER, up: 0.9, ph: 0.4 }); b.col(0, 0, 0.75, 5);
  if (!b.lod) for (let i = 0; i < 6; i++) { const a = i * 2.4, q = 1.1 + 1.2 * b.r(), h = 0.2 + 0.4 * b.r(), x = Math.sin(a) * q, z = Math.cos(a) * q; b.tube([[x, -0.3, z], [x + 0.03, h * 0.6, z], [x, h, z]], [0.13, 0.05], { ...ALDER, sides: 6, cap: true, sway: () => 0 }); }
} });
def('dusk_alder_y', { h: 3.3, size: [0.7, 1.3], seed: 8802, sway: 0.25, build(b) { // young alder: a black rod with a leaning tip and tiers of twigs
  const T = spline([[0, -0.2, 0], [0.04, 1.1, 0], [-0.03, 2.2, 0.04], [0.14, 2.9, 0.02], [0.4, 3.25, 0]], 10); b.tube(T, taper(0.09, 0.014), { ...ALDER, sides: 6 }); b.col(0, 0, 0.12, 2);
  saplingTwigs(b, T, 10, 0.85, ALDER, { ...ALEAF, top: '#86b48a', size: 0.38, core: 0 }, 0.24, { el: 0.15 }); for (const t of [0.6, 0.8, 0.96]) hang(b, at(T, t), 0.22, 2, 0.34, { ...CATKIN, w: 0.16 });
} });

// ---- Duskmoor: the night thorn -------------------------------------------------------------------------------------------
const NTHORN = { a: '#241c26', a1: '#4e3e4c', b: '#687a6c', cover: 0.14, uv: 1.1 };
const NLEAF = { top: '#58786e', bot: '#1c1c34', b: '#8c78a8', cell: ['tiny', 'tiny2'], size: 0.62, core: 0, grad: 1 };
/** An arm that goes in sharp turns; flower places are put into spots. */
function crooked(b, p, a, len, el, r0, spots, k, o = {}) { const P = [p]; let q = p; const n = 4; for (let i = 0; i < n; i++) { const d = polar(a + (i % 2 ? 0.75 : -0.6) + 0.3 * (b.r() - 0.5), clamp(el + (i % 2 ? -0.3 : 0.35), -0.6, 0.9)); q = add(q, d, len / n); P.push(q); }
  b.tube(P, [r0, r0 * 0.2], { ...NTHORN, ...o, sides: r0 > 0.2 ? 9 : 6 });
  for (let i = 1; i <= n; i++) { const e = add(P[i], polar(a + i * 2.2, 0.5), len * 0.17); b.tube([P[i], e], [r0 * 0.22, 0.006], { ...NTHORN, sides: 3 }); b.crown(add(e, [0, 0.05, 0]), [len * 0.1, len * 0.06, len * 0.1], { ...NLEAF, size: NLEAF.size * (o.leaf ?? 1), n: 6, ph: k + i * 0.2 }); if (i > 1) spots.push([e, len * 0.13]); spots.push([P[i], len * 0.11]); } return P; }
/** Pale flowers that are shut by day and open and shine at night. */
function nightFlowers(b, spots, per, size) {
  const r = b.R(), F = []; for (const [p, s] of spots) for (let i = 0; i < (b.lod ? 1 : per); i++) { const n = norm([r() - 0.5, r() * 0.9 + 0.15, r() - 0.5]); F.push([add(p, [(r() - 0.5) * s * 2, (r() - 0.2) * s * 1.3, (r() - 0.5) * s * 2]), n, norm([r() - 0.5, 0.1, r() - 0.5]), size * (0.75 + 0.5 * r()) * (b.lod ? 1.6 : 1)]); }
  b.opens({ when: 'night', glow: 'pulse' }, (k) => { for (const [p, n, up, w] of F) { const s = w * (0.45 + 0.55 * k); b.card(p, n, s, s, 'blossom2', '#c8bce0', '#f6eeff', { em: 0.32, flut: 0.2, rot: up[0] * 3 }); } });
}
def('dusk_thorn', { h: 5.4, size: [0.75, 1.3], seed: 8811, sway: 0.18, glow: true, build(b) { // night thorn: zigzag arms, dark small leaves, pale flowers that open after sunset
  const T = spline([[0, -0.3, 0], [0.4, 0.8, 0.1], [-0.15, 1.8, 0.2], [0.3, 2.6, 0]], 9); b.tube(T, taper(0.42, 0.26), { ...NTHORN, sides: 11, lobe: (a, t) => foot(5, 0.9, 8, 0.3)(a, t) + 0.15 * Math.sin(a * 3 + t * 9), ground: 0.9 }); roots(b, 6, 0.4, 1.5, { ...NTHORN, up: 0.7 }); b.col(0.1, 0, 0.55, 2.6);
  const spots = []; let k = 0; for (const [t, a, len, el, r] of [[0.9, 0.4, 3.4, 0.4, 0.17], [1, 2.0, 2.8, 0.75, 0.17], [0.85, 3.3, 3.6, 0.3, 0.16], [1, 4.7, 2.9, 0.65, 0.15], [0.66, 5.6, 2.6, 0.15, 0.13], [0.96, 1.2, 3.0, 0.2, 0.13]]) crooked(b, at(T, t), a, len, el, r, spots, (k += 0.13));
  nightFlowers(b, spots, 3, 0.3);
} });
def('dusk_thorn_y', { h: 1.7, size: [0.7, 1.35], seed: 8812, sway: 0.15, glow: true, build(b) { // young night thorn: a few sharp sticks, the first buds
  const spots = []; for (let i = 0; i < 5; i++) { const a = i * 2.4; crooked(b, [Math.sin(a) * 0.07, -0.08, Math.cos(a) * 0.07], a, 1.2 + 0.7 * b.r(), 0.65, 0.05, spots, i * 0.2, { leaf: 0.6 }); } nightFlowers(b, spots.filter((s, i) => i % 3 === 0), 1, 0.17);
} });
def('dusk_thorn_o', { h: 10, size: [0.85, 1.15], seed: 8813, sway: 0.25, glow: true, build(b) { // old night thorn: a split, hollow twist of cords, arms resting on the ground, a sky of pale flowers
  const bark = { ...NTHORN, cover: 0.3, uv: 1.8 }; for (let s = 0; s < 3; s++) { const P = []; for (let i = 0; i <= 12; i++) { const t = i / 12, a = s * TAU / 3 + t * 3.1, R = 0.75 * Math.exp(-t * 2) + 0.2 + 0.2 * t; P.push([Math.sin(a) * R, -0.4 + t * 5.4, Math.cos(a) * R]); } b.tube(P, (t) => lerp(0.7, 0.3, Math.pow(t, 0.6)), { ...bark, sides: 11, lobe: (a, t) => 1 + 0.2 * Math.sin(a * 3 + t * 8 + s), ground: 1.3 }); }
  roots(b, 8, 1.0, 3.2, { ...bark, up: 0.7 }); b.col(0, 0, 1.2, 5); hollow(b, [Math.sin(3.4) * 0.98, 1.3, Math.cos(3.4) * 0.98], 3.4, 0.34, 0.85, bark);
  const spots = []; let k = 0; for (const [y, a, len, el, r] of [[4.6, 0.4, 6.6, 0.35, 0.36], [5, 2.0, 5.2, 0.7, 0.34], [4.2, 3.3, 7.0, 0.22, 0.34], [5, 4.7, 5.4, 0.6, 0.3], [3.4, 5.6, 5.8, 0.05, 0.28], [4.8, 1.2, 6.0, 0.18, 0.28]]) { const P = crooked(b, [Math.sin(a) * 0.35, y, Math.cos(a) * 0.35], a, len, el, r, spots, (k += 0.13), { leaf: 1.5 }); crooked(b, P[2], a + 1.3, len * 0.55, el + 0.2, r * 0.45, spots, k + 0.4, { leaf: 1.4 }); }
  for (const [a, x] of [[2.6, 4.6], [5.9, 4.2]]) { const d = polar(a); b.tube(spline([[d[0] * 0.4, 2.6, d[2] * 0.4], [d[0] * x * 0.5, 1.7, d[2] * x * 0.5], [d[0] * x * 0.8, 0.2, d[2] * x * 0.8], [d[0] * x, 0.9, d[2] * x]], 10), [0.28, 0.05], { ...bark, sides: 8, ground: 0.8 }); b.col(d[0] * x * 0.8, d[2] * x * 0.8, 0.35, 1); spots.push([[d[0] * x, 1.1, d[2] * x], 0.5]); }
  nightFlowers(b, spots, 2, 0.46); deadLimb(b, [0, 4.6, 0], 3.9, 0.55, 3.2, 0.22, { a: '#4c4250', a1: '#8c8090', surf: 'grain', uv: 1 });
} });

// ---- Cogspire: the copper maple ------------------------------------------------------------------------------------------
const MAPLE = { a: '#4a3430', a1: '#80605a', b: '#7a8448', cover: 0.12, uv: 1.5 };
const CLEAF = { top: '#f09048', bot: '#54182c', b: '#ffc258', cell: ['lobed', 'lobed', 'round'], size: 1.25, grad: 1.15 };
def('cog_maple', { h: 9.5, size: [0.8, 1.25], seed: 8901, sway: 0.35, build(b) { // copper maple: a short sturdy stem that opens like a cup, a deep red-bronze head in layers
  const T = spline([[0, -0.3, 0], [0.15, 1.2, 0.05], [-0.05, 2.4, 0.1]], 6); b.tube(T, taper(0.52, 0.42), { ...MAPLE, sides: 12, lobe: foot(5, 0.85, 9, 0.5), ground: 0.9 }); roots(b, 6, 0.48, 1.6, MAPLE); b.col(0, 0, 0.6, 4);
  let k = 0; for (const [a, out, y, s] of [[0.3, 3.4, 5.2, 1.7], [1.6, 2.4, 7.4, 1.65], [2.7, 3.7, 4.6, 1.65], [3.8, 2.2, 6.9, 1.7], [4.9, 3.5, 5.6, 1.75], [5.8, 1.6, 8.0, 1.5]]) { const d = polar(a), L = spline([T[6], [d[0] * out * 0.34, lerp(2.4, y, 0.55), d[2] * out * 0.34], [d[0] * out * 0.72 - d[2] * 0.3, y - 0.5, d[2] * out * 0.72 + d[0] * 0.3], [d[0] * out, y, d[2] * out]], 8); b.tube(L, [0.24, 0.045], { ...MAPLE, sides: 7 }); mass(b, add(L[8], [0, 0.25, 0]), s, { ...CLEAF, ph: (k += 0.13) }, 30, 0.54); }
  mass(b, [0.1, 8.5, 0.2], 1.55, CLEAF, 30, 0.66); b.crown([0, 5.4, 0], [2.0, 1.0, 2.0], { ...CLEAF, top: '#b85430', n: 26 });
  hang(b, [2.4, 4.6, 0.8], 0.8, 4, 0.8, { cell: 'raceme', w: 0.3, a: '#c87830', a1: '#ffc060' });
} });
def('cog_maple_y', { h: 3, size: [0.75, 1.3], seed: 8902, sway: 0.25, build(b) { // young maple: a red-barked whip, flame-coloured twigs
  const bark = { ...MAPLE, a: '#6a2c28', a1: '#b05040', cover: 0 }, T = spline([[0, -0.2, 0], [0.03, 0.9, 0], [-0.04, 1.8, 0.03], [0.1, 2.5, 0], [0.34, 2.9, 0]], 10); b.tube(T, taper(0.085, 0.015), { ...bark, sides: 6 }); b.col(0, 0, 0.12, 2);
  saplingTwigs(b, T, 9, 0.85, bark, { ...CLEAF, top: '#ffa850', bot: '#8c2430', size: 0.42, core: 0 }, 0.25, { el: 0.3 });
} });
def('cog_maple_o', { h: 17, size: [0.85, 1.15], seed: 8903, sway: 0.45, build(b) { // old maple of the city: hollow foot, a riveted brass brace holding the fork together, a great dome
  const T = spline([[0, -0.4, 0], [0.3, 2.2, 0.1], [-0.15, 4.4, 0.2], [0, 5.6, 0]], 10), R = taper(1.35, 0.95); b.tube(T, R, { ...MAPLE, cover: 0.28, sides: 20, lobe: foot(6, 0.85, 7, 0.5, 0.12), ground: 1.8, uv: 2.2 }); roots(b, 8, 1.28, 3.8, { ...MAPLE, cover: 0.3 }); b.col(0, 0, 1.55, 7); hollow(b, [Math.sin(3.5) * 1.42, 1.7, Math.cos(3.5) * 1.42], 3.5, 0.46, 1.2, MAPLE);
  const brass = { a: '#9a6c24', a1: '#e8b450', b: '#4c8870', cover: 0.25, surf: 'slate', gloss: 0.6, uv: 0.8 }; b.lathe([-0.08, 4.3, 0.18], [[1.14, -0.2], [1.24, -0.14], [1.24, 0.14], [1.14, 0.2]], { ...brass, sides: 20 });
  if (!b.lod) for (let i = 0; i < 10; i++) { const d = polar(i / 10 * TAU); b.blob([-0.08 + d[0] * 1.27, 4.3, 0.18 + d[2] * 1.27], 0.09, 0, { a: '#ffd878', surf: 'skin', gloss: 0.8, rough: 0.02 }); }
  let k = 0; for (const [a, out, y, s] of [[0.3, 6.6, 9.4, 3.0], [1.6, 4.6, 13.4, 3.0], [2.7, 7.0, 8.4, 2.9], [3.8, 4.2, 12.6, 3.0], [4.9, 6.4, 10.0, 3.1], [5.8, 3.0, 14.6, 2.7]]) { const d = polar(a), L = spline([[d[0] * 0.4, 5.0, d[2] * 0.4], [d[0] * out * 0.34, lerp(5, y, 0.6), d[2] * out * 0.34], [d[0] * out * 0.72 - d[2] * 0.6, y - 0.9, d[2] * out * 0.72 + d[0] * 0.6], [d[0] * out, y, d[2] * out]], 10); b.tube(L, [0.6, 0.09], { ...MAPLE, sides: 9 }); mass(b, add(L[10], [0, 0.5, 0]), s, { ...CLEAF, size: 2.1, ph: (k += 0.13) }, 36, 0.54); const M = limb(b, at(L, 0.55), a + 1.2, 0.25, out * 0.45, 0.2, 0.04, { ...MAPLE, sides: 5, n: 4 }); b.crown(M[4], [s * 0.6, s * 0.34, s * 0.6], { ...CLEAF, size: 1.9, n: 18 }); }
  mass(b, [0.2, 15.0, 0.4], 3.0, { ...CLEAF, size: 2.1 }, 36, 0.66); b.crown([0, 10, 0], [3.6, 1.8, 3.6], { ...CLEAF, top: '#b85430', size: 2.1, n: 32 });
  deadLimb(b, [0.2, 5.2, 0.4], 0.9, 0.12, 4.4, 0.34, { a: '#70605a', a1: '#b0a096', surf: 'grain', uv: 1.2 });
} });

// ---- Cogspire: the coin tree ---------------------------------------------------------------------------------------------
const COIN = { a: '#b8ae96', a1: '#e8e0c8', b: '#7c8a58', cover: 0.15, surf: 'skin', uv: 1.2 };
const KLEAF = { top: '#c8dc9c', bot: '#4c7464', b: '#f2e8a8', cell: ['ginkgo', 'tiny2'], size: 0.75, grad: 1 };
/** Strings of round seed discs that swing under an arm and ring like small change. */
function coins(b, c, rad, strings, per, w) { const r = b.R(), N = b.lod ? Math.ceil(strings * 0.5) : strings, m = b.lod ? Math.ceil(per * 0.5) : per; for (let i = 0; i < N; i++) { const a = i * 2.39996 + r(), q = 0.3 + 0.7 * r(), x = c[0] + Math.sin(a) * rad * q, z = c[2] + Math.cos(a) * rad * q, y = c[1] - r() * w;
    for (let k = 0; k < m; k++) { const yy = y - k * w * (b.lod ? 1.7 : 0.85), s = w * (1 - 0.3 * k / m) * (b.lod ? 1.5 : 1), gold = r(); b.card([x + (r() - 0.5) * w * 0.6, yy, z + (r() - 0.5) * w * 0.6], polar(a, 0.3), s, s, 'dot', mixC('#b07c14', '#f0d050', gold), '#ffd84c', { sway: b.sway(yy) + 0.05 * k, flut: 0.8, ph: r(), em: 0.04 }); } } }
def('cog_coin', { h: 8.6, size: [0.8, 1.25], seed: 8911, sway: 0.4, build(b) { // coin tree: pale stems in a vase, round seed discs in strings
  const T = spline([[0, -0.3, 0], [0.1, 0.8, 0], [-0.05, 1.7, 0.05]], 5); b.tube(T, taper(0.34, 0.28), { ...COIN, sides: 11, lobe: foot(5, 0.85, 8, 1), ground: 0.8 }); roots(b, 5, 0.3, 1.1, COIN); b.col(0, 0, 0.42, 4);
  let k = 0; for (const [a, out, y, s] of [[0.5, 2.7, 6.2, 1.25], [1.9, 1.7, 7.8, 1.15], [3.0, 2.9, 5.4, 1.2], [4.3, 1.9, 7.2, 1.25], [5.4, 3.0, 5.8, 1.15]]) { const d = polar(a), L = spline([T[5], [d[0] * out * 0.3, lerp(1.7, y, 0.45), d[2] * out * 0.3], [d[0] * out * 0.6, lerp(1.7, y, 0.85), d[2] * out * 0.6], [d[0] * out, y, d[2] * out], [d[0] * (out + 0.8), y - 0.35, d[2] * (out + 0.8)]], 10); b.tube(L, [0.16, 0.025], { ...COIN, sides: 8 }); mass(b, add(L[9], [0, 0.45, 0]), s, { ...KLEAF, ph: (k += 0.13) }, 22, 0.6); coins(b, add(L[9], [0, -0.1, 0]), s * 0.95, 7, 5, 0.27); coins(b, at(L, 0.7), 0.4, 3, 4, 0.24); }
  b.crown([0, 7.0, 0], [1.3, 0.9, 1.3], { ...KLEAF, n: 20 });
} });
def('cog_coin_y', { h: 2.6, size: [0.75, 1.3], seed: 8912, sway: 0.3, build(b) { // young coin tree: a pale switch with its first pocket money
  const T = spline([[0, -0.2, 0], [0.03, 0.8, 0], [-0.03, 1.6, 0.03], [0.14, 2.2, 0], [0.42, 2.5, 0]], 10); b.tube(T, taper(0.07, 0.012), { ...COIN, sides: 6 }); b.col(0, 0, 0.1, 2);
  saplingTwigs(b, T, 8, 0.7, COIN, { ...KLEAF, size: 0.34, core: 0 }, 0.2, { el: 0.45 }); for (const t of [0.66, 0.84, 1]) coins(b, at(T, t), 0.16, 2, 3, 0.13);
} });
