// More ordinary trees (see trees_forest.js): The Old Empire, Frostmantle, Cinderhorn.
import { def, foot, taper, roots, hang, inside, mixC, add, sub, norm, polar, grow, spline, at, lerp, clamp, smooth, TAU } from './kinds.js';
import { limb, mass, hollow, deadLimb } from './trees_forest.js';

// ---- The Old Empire: the umbrella pine -----------------------------------------------------------------------------------
const PINE = { a: '#6a4434', a1: '#b0704a', b: '#4c3428', uv: 1.5 };
const NEEDLE = { top: '#a9c35a', bot: '#21463a', b: '#d8d878', cell: ['needle', 'bough', 'needle'], size: 1.5, under: -0.15, grad: 1.1, core: 0.7 };
/** Loose plates of bark that stand a little off a trunk. */
function plates(b, T, R, t0, t1, n, a, a1, lift = 1.02) { if (b.lod) return; const r = b.R(); for (let i = 0; i < n; i++) { const t = lerp(t0, t1, (i + r()) / n), q = i * 2.39996, w = 0.28 + 0.3 * r(), h = 0.3 + 0.6 * r(), p = at(T, t), rad = R(t) * lift, c = mixC(a, a1, r());
    const v = (dq, dy, out) => { const d = polar(q + dq); return b.vert([p[0] + d[0] * rad * out, p[1] + dy, p[2] + d[2] * rad * out], d, 0.5 + dq, 0.5 + dy, c, 0.96, c, 0, 3, {}); };
    const m = v(0, 0, 1.035), ring = [v(-w, -h * 0.2, 0.99), v(-w * 0.35, -h, 1.0), v(w * 0.6, -h * 0.6, 1.0), v(w, h * 0.15, 0.99), v(w * 0.2, h, 1.0), v(-w * 0.7, h * 0.55, 1.0)]; for (let k = 0; k < 6; k++) b.tri(m, ring[k], ring[(k + 1) % 6]); } }
/** A pine arm that rises and carries a flat cushion of needles. */
function pineArm(b, p, a, out, rise, s, r0, k) { const d = polar(a), e = [p[0] + d[0] * out, p[1] + rise, p[2] + d[2] * out], L = spline([p, [p[0] + d[0] * out * 0.35 - d[2] * 0.25, p[1] + rise * 0.3, p[2] + d[2] * out * 0.35 + d[0] * 0.25], [p[0] + d[0] * out * 0.75, p[1] + rise * 0.72, p[2] + d[2] * out * 0.75], e], 8); b.tube(L, [r0, r0 * 0.25], { ...PINE, sides: 7 });
  b.crown(add(e, [0, s * 0.18, 0]), [s, s * 0.36, s], { ...NEEDLE, n: 34, ph: k }); b.crown(add(at(L, 0.66), [-d[2] * s * 0.6, s * 0.36, d[0] * s * 0.6]), [s * 0.66, s * 0.26, s * 0.66], { ...NEEDLE, n: 15 }); return L; }
def('emp_pine', { h: 15, size: [0.8, 1.2], seed: 8401, sway: 0.3, build(b) { // umbrella pine: a long bare red stem and, high up, one broad flat roof
  const T = spline([[0, -0.4, 0], [0.5, 3, 0.1], [0.4, 6.4, 0.3], [-0.2, 9.4, 0.1], [0.1, 11.4, 0]], 14), R = taper(0.55, 0.3); b.tube(T, R, { ...PINE, sides: 12, lobe: foot(5, 0.7, 10, 0.3, 0.1), ground: 1.2 }); plates(b, T, R, 0.08, 0.9, 30, '#8a4c36', '#d08a58'); roots(b, 5, 0.52, 1.7, PINE); b.col(0.1, 0, 0.65, 7);
  let k = 0; for (const [t, a, out, rise, s] of [[0.86, 0.4, 4.4, 2.4, 2.1], [0.9, 1.7, 3.6, 2.8, 1.9], [0.84, 2.8, 4.8, 2.2, 2.2], [0.93, 3.9, 3.4, 2.9, 1.8], [0.88, 4.9, 4.2, 2.6, 2.0], [0.96, 5.8, 2.8, 2.8, 1.8]]) pineArm(b, at(T, t), a, out, rise, s, 0.22, (k += 0.13));
  limb(b, T[14], 1.0, 0.95, 2.6, 0.24, 0.07, { ...PINE, sides: 8 }); b.crown([0.4, 14.5, 0.2], [2.7, 0.95, 2.7], { ...NEEDLE, n: 40 });
  for (const [t, a, l] of [[0.56, 2.2, 1.5], [0.68, 5.1, 1.1], [0.74, 0.6, 0.8]]) limb(b, at(T, t), a, 0.1, l, 0.12, 0.04, { ...PINE, a1: '#7a6456', sides: 6, n: 4, wob: 0.4, cap: true });
} });
def('emp_pine_y', { h: 4.4, size: [0.75, 1.25], seed: 8402, build(b) { // young umbrella pine: still round and shaggy, on a short crooked leg
  const T = spline([[0, -0.2, 0], [0.18, 0.8, 0], [0.05, 1.7, 0.08], [0.1, 2.6, 0]], 7); b.tube(T, taper(0.17, 0.09), { ...PINE, sides: 8, lobe: foot(4, 0.6, 12), ground: 0.5 }); b.col(0, 0, 0.3, 2.5);
  const leaf = { ...NEEDLE, size: 0.74, core: 0.66, top: '#b8d06a' }; for (const [a, out, y, s] of [[0.3, 1.0, 2.5, 0.8], [1.9, 0.9, 2.9, 0.75], [3.3, 1.1, 2.3, 0.85], [4.8, 0.85, 3.0, 0.7], [0, 0.1, 3.6, 0.95], [2.6, 0.5, 1.8, 0.55]]) { const d = polar(a), e = [d[0] * out + 0.1, y, d[2] * out]; b.tube([at(T, clamp((y - 0.8) / 2.6)), [e[0] * 0.6, y - 0.25, e[2] * 0.6], e], [0.055, 0.02], { ...PINE, sides: 5 }); b.crown(e, [s, s * 0.72, s], { ...leaf, n: 20 }); }
} });
def('emp_pine_o', { h: 26, size: [0.85, 1.15], seed: 8403, sway: 0.4, build(b) { // old umbrella pine: a great plated stem that forks, two roofs one above the other, a hollow and bare spars
  const T = spline([[0, -0.6, 0], [0.7, 4, 0.2], [0.3, 8, 0.4], [0.2, 11, 0]], 10), R = taper(1.45, 0.95); b.tube(T, R, { ...PINE, a: '#5c3c30', sides: 20, lobe: foot(6, 0.85, 7, 0.5, 0.13), ground: 2 }); plates(b, T, R, 0.1, 1, 46, '#804632', '#cc8656', 1.04); roots(b, 7, 1.35, 4.2, PINE); b.col(0.3, 0, 1.7, 9); hollow(b, [Math.sin(3.5) * 1.42 + 0.45, 2.4, Math.cos(3.5) * 1.42 + 0.1], 3.5, 0.42, 1.25, PINE);
  const A = spline([T[10], [2.4, 14.5, 0.6], [3.2, 18, 1.0], [4.4, 20.6, 1.0]], 8), B = spline([T[10], [-1.6, 15, -0.5], [-1.4, 19.5, -1.2], [-2.4, 23, -1.4]], 8); b.tube(A, [0.8, 0.4], { ...PINE, sides: 12 }); b.tube(B, [0.75, 0.36], { ...PINE, sides: 12 });
  let k = 0; for (const [P, a, out, rise, s] of [[A, 0.6, 6.0, 2.8, 3.9], [A, 2.0, 5.2, 3.4, 3.4], [A, 5.6, 4.4, 2.6, 3.1], [B, 3.2, 6.6, 2.6, 4.1], [B, 4.5, 5.4, 3.2, 3.6], [B, 1.4, 3.6, 3.6, 3.4]]) pineArm(b, P[8], a, out, rise, s, 0.34, (k += 0.13));
  b.crown([-2.4, 25.4, -1.4], [4.6, 1.5, 4.6], { ...NEEDLE, size: 2.3, n: 52 }); b.crown([4.4, 23, 1], [3.8, 1.35, 3.8], { ...NEEDLE, size: 2.3, n: 42 });
  const pale = { a: '#8a7c70', a1: '#c6baa8', b: '#5a5048', surf: 'grain', uv: 1.3 }; deadLimb(b, at(T, 0.85), 4.6, 0.25, 6, 0.42, pale); deadLimb(b, at(A, 0.35), 1.2, 0.2, 3.6, 0.24, pale);
} });

// ---- The Old Empire: the plane tree --------------------------------------------------------------------------------------
const PLANE = { a: '#8c8a66', a1: '#b6b08c', b: '#6c7c44', surf: 'skin', uv: 1.6 };
const PLEAF = { top: '#c8d860', bot: '#3e6434', b: '#f0d878', cell: ['lobed', 'lobed', 'round2'], size: 1.7, grad: 1.1 };
def('emp_plane', { h: 13, size: [0.8, 1.2], seed: 8411, sway: 0.3, build(b) { // old plane: a thick patched stem, hollow enough to sit in, thick bent arms, great leaves and seed balls
  const T = spline([[0, -0.4, 0], [0.15, 1.6, 0.1], [-0.2, 3.2, 0], [0.05, 4.4, 0]], 10), R = (t) => lerp(1.25, 0.95, t) + 0.16 * Math.sin(t * 7) ** 2; b.tube(T, R, { ...PLANE, sides: 20, lobe: foot(6, 0.6, 8, 0.8, 0.04), ground: 1.6 }); plates(b, T, R, 0.1, 0.95, 40, '#e6dcb4', '#f8f0d0', 1.035); plates(b, T, R, 0.15, 0.9, 16, '#6e7448', '#8c8a54', 1.04); roots(b, 6, 1.15, 2.8, { ...PLANE, up: 0.7 }); b.col(0, 0, 1.45, 5);
  hollow(b, [Math.sin(3.6) * 1.34, 1.25, Math.cos(3.6) * 1.34], 3.6, 0.55, 1.15, PLANE);
  let k = 0; for (const [a, out, y, s] of [[0.4, 5.4, 8.0, 2.2], [1.8, 4.2, 10.2, 2.1], [3.0, 5.6, 7.4, 2.2], [4.4, 3.6, 10.8, 2.1], [5.4, 5.0, 8.8, 2.1]]) { const d = polar(a), p0 = [d[0] * 0.4, 4.0, d[2] * 0.4], L = spline([p0, [d[0] * out * 0.34, 6.0, d[2] * out * 0.34], [d[0] * out * 0.66 - d[2] * 0.6, lerp(6, y, 0.55), d[2] * out * 0.66 + d[0] * 0.6], [d[0] * out, y, d[2] * out]], 10), r = (t) => lerp(0.56, 0.1, Math.pow(t, 0.8)); b.tube(L, r, { ...PLANE, sides: 8 }); plates(b, L, r, 0.1, 0.55, 8, '#e6dcb4', '#f8f0d0', 1.05); mass(b, add(L[10], [0, 0.4, 0]), s, { ...PLEAF, ph: (k += 0.13) }, 25, 0.62);
    const M = limb(b, at(L, 0.6), a + 1.1, 0.5, 2.2, 0.14, 0.04, { ...PLANE, sides: 6, n: 4 }); b.crown(M[4], [1.3, 0.8, 1.3], { ...PLEAF, n: 16 });
    if (!b.lod) for (let i = 0; i < 2; i++) { const q = add(at(L, 0.82 + 0.1 * i), [0, -0.9 - 0.3 * i, 0]); b.tube([add(q, [0, 0.8 + 0.2 * i, 0]), q], [0.015, 0.012], { ...PLANE, sides: 3 }); b.blob(q, 0.13, 0, { a: '#b8903c', a1: '#e0bc60', surf: 'skin', rough: 0.3 }); } }
  mass(b, [0.2, 11.2, 0.2], 2.5, PLEAF, 36, 0.7); limb(b, T[10], 2.0, 0.9, 5.4, 0.4, 0.08, PLANE);
} });
def('emp_plane_y', { h: 4, size: [0.75, 1.25], seed: 8412, build(b) { // young plane: a leaning patched pole, side twigs low down, big leaves
  const T = spline([[0, -0.2, 0], [0.04, 1.2, 0], [0.1, 2.4, 0.04], [0.42, 3.4, 0]], 10), R = taper(0.12, 0.035); b.tube(T, R, { ...PLANE, sides: 8, lobe: foot(4, 0.5, 14) }); plates(b, T, R, 0.05, 0.6, 12, '#e6dcb4', '#f8f0d0', 1.06); b.col(0, 0, 0.18, 3);
  const leaf = { ...PLEAF, size: 0.56, core: 0 }; for (const [t, a, len] of [[0.29, 0.7, 0.85], [0.42, 3.5, 1.0], [0.58, 2.0, 0.75], [0.67, 5.0, 0.9], [0.76, 1.1, 0.65], [0.86, 4.0, 0.6]]) { const L = limb(b, at(T, t), a, 0.45, len, 0.03, 0.007, { ...PLANE, sides: 4, n: 3 }); b.crown(L[3], [0.34, 0.24, 0.34], { ...leaf, n: 9 }); b.crown(at(L, 0.55), [0.2, 0.16, 0.2], { ...leaf, n: 4 }); } b.crown(T[10], [0.36, 0.4, 0.36], { ...leaf, n: 14 }); b.crown(at(T, 0.93), [0.24, 0.2, 0.24], { ...leaf, n: 6 });
} });

// ---- Frostmantle: the snow birch -----------------------------------------------------------------------------------------
const SBIRCH = { a: '#bcc2cc', a1: '#eef2f8', b: '#4a3c44', surf: 'birch', uv: 1.1 };
const TWIG = { a: '#5c3040', a1: '#96485a', b: '#f4faff', surf: 'grain', uv: 1 };
/** Snow that lies on a branch. */
function snowOn(b, L, t0, t1, w) { const p = []; for (let i = 0; i <= 5; i++) p.push(add(at(L, lerp(t0, t1, i / 5)), [0, w * 0.62, 0])); b.tube(p, (t) => w * (0.25 + 0.75 * Math.sin(Math.PI * (0.08 + 0.84 * t))) * (1 + 0.22 * Math.sin(t * 17)), { a: '#cfe0f4', a1: '#ffffff', surf: 'skin', sides: 6, ao: 1.05 }); }
/** A fine bare spray: the red-purple haze of a birch in winter, with frost caught in it. */
function spray(b, p, a, el, len, n) { for (let i = 0; i < n; i++) { const L = grow(p, polar(a + (i - (n - 1) / 2) * 0.75, el + 0.25 * (b.r() - 0.5)), len * (0.7 + 0.5 * b.r()), { n: 4, wob: 0.34, sag: 0.3, r: b.r }); if (b.lod && i) continue; b.tube(L, [0.03, 0.006], { ...TWIG, sides: 3 }); b.card(L[3], [0, 1, 0], len * 0.62, len * 0.62, 'twig', '#8a4a62', '#e8f2ff', { sway: b.sway(L[3][1]), rot: b.r() * 6, flut: 0.2 }); } }
def('frost_birch', { h: 10.5, size: [0.8, 1.25], seed: 8501, sway: 0.4, build(b) { // snow birch: two bowed white stems, a wine-red haze of bare twigs, snow laid along every arm
  b.blob([0, 0, 0], [1.2, 0.34, 1.1], 2, { a: '#c4d8f0', a1: '#ffffff', surf: 'skin', rough: 0.25 }); b.col(0, 0, 0.5, 5);
  const stems = [[[0.12, -0.3, 0], [0.6, 2.8, 0], [0.5, 5.6, 0.2], [1.2, 8.2, 0.1], [2.4, 9.8, 0]], [[-0.15, -0.3, 0.1], [-0.7, 2.2, 0.1], [-1.4, 4.4, -0.1], [-1.3, 6.2, -0.4], [-1.9, 7.8, -0.5]]].map((p) => spline(p, 14));
  stems.forEach((T, s) => { b.tube(T, taper(0.3 - 0.07 * s, 0.03, 0, 0.8), { ...SBIRCH, sides: 10, lobe: foot(5, 0.6, 14, s), ground: 0.9 });
    for (let i = 0; i < 7 - s; i++) { const t = 0.34 + i * 0.1, a = s * 3 + i * 2.4, L = limb(b, at(T, t), a, 0.55 - 0.04 * i, 2.5 - i * 0.22 - s * 0.3, 0.085, 0.018, { ...SBIRCH, sides: 5, n: 5, sag: 0.26 }); if (i < 6) snowOn(b, L, 0.15, 0.8, 0.13 - 0.008 * i); spray(b, L[5], a, 0.15, 1.0, 3); spray(b, at(L, 0.55), a + 1.3, 0.4, 0.7, 2); b.crown(add(L[4], [0, 0.18, 0]), [0.55, 0.22, 0.55], { n: 6, size: 0.62, cell: ['snowy'], top: '#ffffff', bot: '#a8c4e4', b: '#ffffff', core: 0 }); }
    spray(b, T[14], s * 3 + 0.5, 0.8, 1.2, 4); });
} });
def('frost_birch_y', { h: 3.2, size: [0.7, 1.3], seed: 8502, sway: 0.3, build(b) { // young birch: bent to the ground by last week's snow
  b.blob([0, 0, 0], [0.45, 0.15, 0.4], 1, { a: '#c4d8f0', a1: '#ffffff', surf: 'skin', rough: 0.25 }); const T = spline([[0, -0.2, 0], [0.1, 1.4, 0], [0.55, 2.55, 0], [1.3, 2.9, 0.05], [2.0, 2.3, 0.1], [2.25, 1.4, 0.1]], 14); b.tube(T, taper(0.085, 0.012), { ...SBIRCH, sides: 7 }); b.col(0, 0, 0.12, 2); snowOn(b, T, 0.4, 0.74, 0.11);
  for (let i = 0; i < 9; i++) spray(b, at(T, 0.3 + 0.07 * i), i * 2.4, 0.35, 0.8 - 0.04 * i, 2);
  for (const t of [0.34, 0.5, 0.78, 0.92]) b.crown(add(at(T, t), [0, 0.1, 0]), [0.2, 0.12, 0.2], { n: 4, size: 0.28, cell: ['snowy'], top: '#ffffff', bot: '#a8c4e4', b: '#ffffff', core: 0 });
} });

// ---- Frostmantle: the small fir ------------------------------------------------------------------------------------------
/** A fir: tiers of loaded boughs, H high and W wide at the foot, rows of them, n to a row. ox, oz = where it stands. */
function fir(b, H, W, rows, n, o = {}) {
  const ox = o.x ?? 0, oz = o.z ?? 0, T = spline([[0, -0.3, 0], [0.05, H * 0.35, 0], [-0.04, H * 0.7, 0.03], [0.03, H, 0]], 10).map((p) => [p[0] + ox, p[1], p[2] + oz]); b.tube(T, taper(H * 0.04, 0.02), { a: '#4c3a3c', a1: '#6c5858', b: '#e9f2fa', cover: 0.2, uv: 1.4, sides: 8, lobe: foot(5, 0.7, 14), ground: 0.6 });
  const R = (t) => W * Math.pow(1 - t, 0.82) + W * 0.08; inside(b, T, 0.12, 0.82, (t) => R(t) * 0.62, Math.max(3, rows - 2));
  const r = b.R(), N = b.lod ? Math.max(4, Math.round(n * 0.6)) : n, K = b.lod ? Math.ceil(rows * 0.7) : rows; for (let k = 0; k < K; k++) { const t = 0.08 + 0.82 * k / (K - 1), p = at(T, t), len = R(t) * (0.9 + 0.2 * (k % 2)), m = Math.max(4, Math.round(N * (1 - t * 0.45))); for (let i = 0; i < m; i++) { const a = i / m * TAU + k * 1.3 + r() * 0.45, L = len * (0.78 + 0.36 * r()), d = polar(a), P = [add(p, [0, L * 0.18, 0]), add(p, [d[0] * L * 0.42, L * 0.08, d[2] * L * 0.42]), add(p, [d[0] * L * 0.78, -L * 0.16, d[2] * L * 0.78]), add(p, [d[0] * L * 1.04, -L * 0.3, d[2] * L * 1.04])]; b.strip(P, () => L * (b.lod ? 1.2 : 0.92), { cell: r() < 0.72 ? 'snowbough' : 'bough', a: '#35647c', a1: '#5a9a8a', b: '#f8fcff', fold: -0.45, flut: 0.12, swing: 0.06, ph: r(), ao0: 0.7, nUp: 0.6 }); }
    if (o.caps && k % 2 === 1) b.crown(add(p, [0, -len * 0.04, 0]), [len * 0.74, len * 0.2, len * 0.74], { n: 12, size: len * 0.36 + 0.3, cell: ['snowy', 'needle', 'snowy'], top: '#8cc0b4', bot: '#4a7894', b: '#ffffff', core: 0, under: -0.3 }); }
  for (let i = 0; i < 4; i++) { const t = 0.88 + 0.04 * i; b.crown(at(T, t), [W * (0.17 - 0.033 * i), H * 0.05, W * (0.17 - 0.033 * i)], { n: 6, size: W * (0.3 - 0.045 * i), cell: ['snowy', 'needle'], top: '#7ab0a0', bot: '#42708a', b: '#ffffff', core: 0 }); }
  b.blob([ox, 0, oz], [W * 0.62, H * 0.045, W * 0.58], 2, { a: '#c4d8f0', a1: '#ffffff', surf: 'skin', rough: 0.3 });
}
def('frost_fir', { h: 5.4, size: [0.7, 1.3], seed: 8511, sway: 0.18, build(b) { fir(b, 5.4, 2.1, 9, 9, { caps: true }); fir(b, 2.3, 0.85, 5, 6, { x: 1.7, z: 0.8 }); b.col(0, 0, 0.55, 4); } });
def('frost_fir_y', { h: 1.5, size: [0.7, 1.4], seed: 8512, sway: 0.08, build(b) { fir(b, 1.5, 0.78, 5, 7, { caps: true }); } });
def('frost_fir_o', { h: 10.5, size: [0.85, 1.15], seed: 8513, sway: 0.3, build(b) { // old fir: broad and heavy, its low arms lying on the snow, a broken second tip
  fir(b, 10.5, 3.9, 13, 11, { caps: true }); b.col(0, 0, 1.1, 8); roots(b, 6, 0.45, 2.4, { a: '#4c3a3c', a1: '#6c5858', b: '#e9f2fa', cover: 0.5, up: 0.6 });
  const pale = { a: '#8c8c94', a1: '#c8ccd4', b: '#f4faff', surf: 'grain', uv: 1.2, cover: 0.3 }; deadLimb(b, [0, 6.2, 0], 0.9, 0.6, 3.6, 0.2, pale); deadLimb(b, [0, 8.4, 0], 4.0, 0.75, 2.6, 0.13, pale);
  for (const [a, y] of [[0.6, 1.1], [2.7, 1.3], [4.6, 0.95]]) { const d = polar(a), L = spline([[0, y, 0], [d[0] * 2.4, y * 0.8, d[2] * 2.4], [d[0] * 4.0, 0.3, d[2] * 4.0], [d[0] * 4.8, 0.7, d[2] * 4.8]], 8); b.tube(L, [0.2, 0.05], { a: '#4c3a3c', a1: '#6c5858', b: '#e9f2fa', cover: 0.4, sides: 6 }); for (const t of [0.6, 0.82, 1]) b.crown(add(at(L, t), [0, 0.2, 0]), [0.85, 0.4, 0.85], { n: 10, size: 0.85, cell: ['snowy', 'bough'], top: '#8cc0b4', bot: '#42708a', b: '#ffffff', core: 0.4 }); }
} });

// ---- Frostmantle: the silver snag ----------------------------------------------------------------------------------------
def('frost_snag', { h: 11.5, size: [0.7, 1.25], seed: 8521, sway: 0.05, build(b) { // dead and silver: the wind has wrung the grain round like a rope, the top is splinters
  const w = { a: '#8890a0', a1: '#dce0ea', b: '#f8fcff', surf: 'grain', uv: 1.1, cover: 0.22 }, T = spline([[0, -0.4, 0], [0.4, 1.8, 0.1], [-0.2, 4.0, 0.4], [0.35, 6.2, 0], [0.1, 8.2, -0.3]], 18), R = taper(0.82, 0.42);
  b.tube(T, R, { ...w, sides: 18, lobe: (a, t) => foot(5, 1.1, 8, 0.4)(a, t) + 0.17 * Math.sin(a * 4 + t * 17) + 0.08 * Math.sin(a * 7 + t * 23), ground: 1.2 }); roots(b, 7, 0.75, 2.6, { ...w, ph: 0.3 }); b.col(0, 0, 0.9, 7);
  b.blob([0, 0, 0], [1.6, 0.3, 1.5], 2, { a: '#c4d8f0', a1: '#ffffff', surf: 'skin', rough: 0.3 });
  const top = T[18]; for (const [a, o, h] of [[0.2, 0.26, 3.2], [1.9, 0.22, 1.6], [3.3, 0.3, 2.4], [4.8, 0.2, 1.1]]) { const d = polar(a); b.tube(spline([add(top, d, o * 0.7), add(add(top, d, o), [0, h * 0.55, 0]), add(add(top, d, o * 1.7), [0, h, 0])], 5), [0.24, 0.008], { ...w, sides: 6, cover: 0.05 }); }
  hollow(b, add(at(T, 0.45), polar(3.5), R(0.45) * 1.08), 3.5, 0.24, 0.62, w);
  for (const [t, a, el, len, r] of [[0.42, 1.0, 0.15, 3.6, 0.28], [0.62, 4.4, 0.35, 3.0, 0.24], [0.78, 2.4, 0.55, 2.4, 0.19], [0.9, 5.6, 0.3, 1.8, 0.14]]) { const L = deadLimb(b, at(T, t), a, el, len, r, w); snowOn(b, L, 0.08, 0.7, r * 0.66); }
  for (const [t, a] of [[0.3, 4.9], [0.55, 0.4]]) limb(b, at(T, t), a, -0.1, 0.8, 0.2, 0.09, { ...w, sides: 6, n: 3, cap: true, capH: 3 });
} });

// ---- Cinderhorn: the burnt tree and the same one waking ------------------------------------------------------------------
const CHAR = { a: '#1e191b', a1: '#453c3c', b: '#8a7a74', uv: 1.3 };
/** One thread of a crack on the skin of a trunk, from the hot end to where it dies in the bark. S(t, a) = a place on the skin. */
function thread(b, S, t0, a0, t1, a1, w, heat) { const P = []; for (let i = 0; i <= 6; i++) { const q = i / 6, j = i && i < 6 ? (i % 2 ? 1 : -1) * 0.07 : 0; P.push(S(lerp(t0, t1, q), lerp(a0, a1, q) + j)); } b.tube(P, (q) => w * (1 - 0.9 * q), { a: mixC('#3a1a12', '#ff5204', heat), a1: '#2a1412', b: '#ff5204', surf: 'skin', sides: 4, ao: 1.15, em: 0.8 * heat, emFn: (q) => Math.pow(1 - q, 1.6) }); }
/** Cracks in charred wood with the fire still behind them: they follow the turn of the trunk, branch, and glow most in the middle. */
function cracks(b, S, list) { for (const [t0, t1, a0, tw] of list) { const tm = (t0 + t1) / 2, am = a0 + tw / 2; for (const s of [-1, 1]) { const te = s < 0 ? t0 : t1, ae = a0 + (s < 0 ? 0 : tw); thread(b, S, tm, am, te, ae, 0.04, 1); if (b.lod) continue; for (const [q, side] of [[0.3, 1], [0.66, -1]]) { const t = lerp(tm, te, q), a = lerp(am, ae, q); thread(b, S, t, a, t + s * (t1 - t0) * 0.16, a + side * s * 0.55, 0.02 * (1.3 - q), 1 - q * 0.7); } } } }
function burnt(b) {
  const T = spline([[0, -0.4, 0], [0.3, 1.6, 0.1], [-0.25, 3.4, 0.3], [0.2, 5.2, 0], [-0.1, 6.8, -0.2]], 16), R = taper(0.64, 0.26), W = (a, t) => foot(5, 0.9, 9, 0.6)(a, t) + 0.1 * Math.sin(a * 4 - t * 9); b.tube(T, R, { ...CHAR, sides: 16, lobe: W, ground: 0.9 }); roots(b, 6, 0.6, 2.0, { ...CHAR, ph: 0.2 }); b.col(0, 0, 0.7, 6);
  const top = T[16]; for (const [a, o, h] of [[0.6, 0.16, 1.9], [2.6, 0.14, 1.0], [4.5, 0.18, 1.4]]) { const d = polar(a); b.tube(spline([add(top, d, o * 0.6), add(add(top, d, o), [0, h * 0.6, 0]), add(add(top, d, o * 2), [0, h, 0])], 4), [0.15, 0.006], { ...CHAR, sides: 5 }); }
  const arms = [[0.4, 0.5, 0.3, 3.2, 0.25], [0.55, 3.4, 0.45, 3.4, 0.23], [0.72, 1.9, 0.55, 2.4, 0.18], [0.86, 5.0, 0.5, 2.2, 0.15]].map(([t, a, el, len, r]) => ({ a, L: deadLimb(b, at(T, t), a, el, len, r, CHAR) }));
  cracks(b, (t, a) => add(at(T, t), polar(a), R(t) * W(a, t) + 0.012), [[0.07, 0.4, 2.9, 1.3], [0.14, 0.52, 0.5, 1.2], [0.4, 0.74, 4.2, 1.4], [0.56, 0.9, 1.7, 1.2], [0.05, 0.24, 5.1, 0.7]]);
  hollow(b, add(at(T, 0.19), polar(2.9), R(0.19) * 1.1), 2.9, 0.18, 0.55, { ...CHAR, a: '#8c2a08', a1: '#d85010' }, { em: 0.1 });
  if (!b.lod) for (let i = 0; i < 16; i++) { const a = i * 2.4, q = 0.8 + 1.2 * b.r(), d = polar(a); b.blob([d[0] * q, 0.05, d[2] * q], [0.14, 0.07, 0.12], 0, { a: i % 4 ? '#2c2628' : '#ff7020', em: i % 4 ? 0 : 0.6, surf: 'stone' }); }
  return { T, R, arms };
}
def('cinder_burnt', { h: 9, size: [0.7, 1.3], seed: 8601, sway: 0.08, glow: true, build(b) { burnt(b); } });
const RED = { top: '#ff5432', bot: '#80101e', b: '#ff8a40', cell: ['lance', 'spray', 'lance2'], size: 0.74, core: 0, grad: 0.9, lit: 0.06 };
const SHOOT = { a: '#7a1e26', a1: '#e0503a', surf: 'skin' };
/** A flat ragged flame of young leaves that the hot wind draws towards +x. */
function flame(b, p, len, w, k) {
  for (let i = 0; i < 5; i++) { const q = i / 4, s = w * (1 - 0.66 * q) * (i % 2 ? 0.86 : 1.1), c = [p[0] + len * q, p[1] + len * 0.26 * q * q + w * 0.22 * Math.sin(i * 2.3 + k * 9), p[2] + w * 0.34 * Math.sin(i * 1.9 + k * 7)]; b.crown(c, [s * 1.3, s * 0.34, s * 0.8], { ...RED, n: Math.round(16 - 7 * q), size: RED.size * (0.5 + w * 0.6), ph: k + i * 0.13 }); }
  const r = b.R(); for (let i = 0; i < (b.lod ? 3 : 10); i++) { const q = 0.35 + 1.05 * r(), c = [p[0] + len * q, p[1] + len * 0.26 * q * q + w * (r() - 0.45) * 1.1, p[2] + w * (r() - 0.5) * 1.6]; b.card(c, polar(r() * 6, 0.3), w * 0.22, w * 0.42, 'lance', r() < 0.5 ? '#ff5a30' : '#c8202a', '#ff9a48', { rot: 1.1 + r(), sway: b.sway(c[1]) + 0.1, flut: 0.9, ph: r() }); }
}
/** The red twig that carries a flame: from p to where the flame begins. */
function stalk(b, p, to, r0) { b.tube(spline([p, [lerp(p[0], to[0], 0.35), lerp(p[1], to[1], 0.75), lerp(p[2], to[2], 0.4)], to, add(to, [0.6, 0.12, 0])], 7), [r0, 0.012], { ...SHOOT, sides: 5 }); }
def('cinder_sprout', { h: 9, size: [0.7, 1.25], yaw: 0.4, seed: 8602, sway: 0.1, glow: true, build(b) { // it was not dead: three flames of red leaves out of the black wood, one small one at its foot
  const { T, arms } = burnt(b);
  for (const [from, to, len, w, k] of [[T[16], [0.1, 8.3, -0.1], 2.9, 0.98, 0.1], [at(arms[1].L, 0.6), [-2.2, 5.0, -0.7], 2.3, 0.82, 0.45], [at(arms[0].L, 0.7), [1.8, 5.1, 1.0], 2.4, 0.86, 0.8]]) { stalk(b, from, to, 0.09); flame(b, to, len, w, k); }
  stalk(b, [0.5, -0.1, 0.6], [1.0, 0.9, 1.0], 0.05); flame(b, [1.0, 0.9, 1.0], 1.0, 0.4, 0.3);
} });
def('cinder_sprout_y', { h: 2.4, size: [0.7, 1.3], yaw: 0.4, seed: 8603, sway: 0.2, glow: true, build(b) { // three red whips out of a burnt stump, leaning with the wind
  const S = [[0, -0.3, 0], [0.04, 0.35, 0], [0.1, 0.75, 0.03]]; b.tube(S, [0.26, 0.17], { ...CHAR, sides: 9, lobe: foot(5, 0.8, 4), cap: true, capH: 2.2 }); b.col(0, 0, 0.3, 1); const P = spline(S, 8); cracks(b, (t, a) => add(at(P, t), polar(a), lerp(0.26, 0.17, t) * 1.06), [[0.3, 0.95, 2.4, 0.9]]);
  for (const [a, to, len, w, k] of [[0.4, [0.2, 2.0, 0.1], 1.1, 0.36, 0.2], [3.9, [-0.65, 1.35, -0.35], 0.85, 0.3, 0.55], [1.8, [0.35, 1.15, 0.55], 0.8, 0.27, 0.85]]) { stalk(b, [Math.sin(a) * 0.14, 0.45, Math.cos(a) * 0.14], to, 0.035); flame(b, to, len, w, k); }
} });
