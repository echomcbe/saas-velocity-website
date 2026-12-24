// More ordinary trees (see trees_forest.js): Mirefen, Sunscar, Lanternport, Skyshards, the Coral coast.
// Every land here has its own way of growing: stilts and moss curtains, bottles and umbrellas, round paper leaves, one-sided wings, fans and coral forks.
import { def, foot, taper, roots, fronds, hang, mixC, add, sub, norm, polar, grow, spline, at, lerp, clamp, TAU } from './kinds.js';
import { SURF } from './cells.js';
import { limb, hollow, deadLimb, saplingTwigs } from './trees_forest.js';

// ---- Mirefen: stilts over the water, curtains of moss, lamps that grew there ----------------------------------------------
const DROWN = { a: '#4c4a40', a1: '#a8a690', b: '#5c7c38', cover: 0.4, surf: 'grain', uv: 1.3 };
/** A root that leaves the trunk high up, bows out like a knee and goes down into the water. */
function stilt(b, h, a, R, r0, top, o) { const d = polar(a), P = (q, y) => [d[0] * q, y, d[2] * q]; b.tube(spline([P(0.05, h + r0 * 3), P(R * 0.34, top), P(R * 0.68, h * 0.95), P(R * 0.93, h * 0.45), P(R, -0.2), P(R * 1.03, -1.5)], 12), [r0, r0 * 0.55], { ...o, sides: 7, sway: () => 0, ground: 0.9 }); }
/** A long curtain of moss under a branch, from t0 to t1. */
function curtain(b, L, t0, t1, n, len, w) { const r = b.R(), N = b.lod ? Math.ceil(n * 0.5) : n; for (let i = 0; i < N; i++) { const t = lerp(t0, t1, (i + 0.5) / N), p = add(at(L, t), [0, -0.04, 0]), d = norm(sub(at(L, Math.min(1, t + 0.1)), at(L, Math.max(0, t - 0.1)))), l = len * (0.55 + 0.75 * r()) * Math.sin(Math.PI * (0.15 + 0.7 * (i + 0.5) / N)); b.strip([p, add(p, [0.03, -l * 0.34, 0]), add(p, [0.06, -l * 0.68, 0.02]), add(p, [0.05, -l, 0.03])], w * (b.lod ? 1.8 : 1), { cell: 'moss', hang: true, a: '#56683e', a1: '#b0bc88', b: '#d8e0b0', up: norm([-d[2], 0, d[0]]), sway: b.sway(p[1]), swing: 0.1 * l, flut: 0.3, ph: r(), ao0: 0.7, nUp: 0.4 }); } }
/** A glowing pod on its thread. */
function pod(b, p, drop, s, col = ['#d8ff70', '#58a830']) { const y = p[1] - drop; if (!b.lod) b.tube([p, [p[0], y + s, p[2]]], [0.014, 0.01], { a: '#4c5c30', surf: 'skin', sides: 3 }); b.lathe([p[0], y, p[2]], [[0.02, s * 1.1], [s * 0.55, s * 0.65], [s * 0.72, -s * 0.1], [s * 0.45, -s * 0.75], [0.02, -s]], { flip: true, a: col[0], a1: col[1], em: 0.55, sides: 8, surf: 'skin', uv: 0.5, sway: () => b.sway(p[1]) }); }
def('mire_drowned', { h: 10, size: [0.7, 1.3], seed: 9001, sway: 0.1, water: true, glow: true, build(b) { // drowned long ago, standing high on its own roots: bare bleached arms, moss to the water, pale lamps
  for (let i = 0; i < 8; i++) { const a = i * TAU / 8 + 0.3 * Math.sin(i * 7), R = 2.0 + 0.9 * ((i * 5) % 3) / 2, h = 1.9 + 0.7 * ((i * 3) % 4) / 3; stilt(b, h, a, R, 0.2, h + 0.55, DROWN); b.col(Math.sin(a) * R, Math.cos(a) * R, 0.22, 1.4); }
  const T = spline([[0, 2.0, 0], [0.1, 3.0, 0], [-0.4, 4.6, 0.2], [0.3, 6.2, 0], [0.5, 7.6, -0.3]], 14), R = taper(0.55, 0.22); b.tube(T, R, { ...DROWN, sides: 14, lobe: (a, t) => 1 + 0.3 * Math.exp(-t * 6) * Math.cos(a * 8) + 0.14 * Math.sin(a * 4 + t * 12) }); b.col(0, 0, 0.55, 6);
  const top = T[14]; for (const [a, o, h] of [[0.3, 0.16, 2.3], [2.7, 0.12, 1.1], [4.4, 0.17, 1.7]]) { const d = polar(a); b.tube(spline([add(top, d, o * 0.5), add(add(top, d, o), [0, h * 0.55, 0]), add(add(top, d, o * 2.4), [0, h, 0])], 5), [0.14, 0.006], { ...DROWN, sides: 5 }); }
  hollow(b, add(at(T, 0.4), polar(3.4), R(0.4) * 1.12), 3.4, 0.17, 0.45, DROWN);
  let k = 0; for (const [t, a, el, len, r] of [[0.35, 0.6, 0.15, 3.8, 0.22], [0.52, 3.7, 0.3, 3.4, 0.2], [0.72, 2.0, 0.4, 2.8, 0.16], [0.88, 5.2, 0.3, 2.4, 0.12]]) { const L = deadLimb(b, at(T, t), a, el, len, r, DROWN); curtain(b, L, 0.3, 1, 7, 2.9 - k * 0.3, 0.62); pod(b, at(L, 0.62), 1.4 + 0.3 * k, 0.24); if (k < 3) pod(b, at(L, 0.95), 0.7, 0.17); k++; }
  if (!b.lod) for (let i = 0; i < 7; i++) { const a = i * 2.4, q = 1.3 + 1.6 * b.r(); b.flat([Math.sin(a) * q, 0.04, Math.cos(a) * q], [0, 1, 0], polar(i), 0.7, 0.7, 'pad', '#4c7c34', '#a8cc60', {}); }
} });
const FTRUNK = { a: '#2e2018', a1: '#5c4028', b: '#5c8a34', cover: 0.3, surf: 'palm', uv: 0.7 };
/** A scaly stem on a cone of stilts, with fronds, a brown skirt and glowing pods under the head. */
function fernStem(b, P, r0, len, k, pods) {
  const T = spline(P, 10), top = T[10]; b.tube(T, taper(r0 * 1.15, r0 * 0.75), { ...FTRUNK, sides: 10, lobe: (a, t) => 1 + 0.09 * Math.sin(a * 9) * Math.sin(t * 40) + 0.1 * Math.cos(a * 7) });
  fronds(b, top, 13, len, len * 0.33, { cell: 'fern', a: '#1c5648', a2: '#2c7a50', a1: '#8cc468', high: 1.05, low: 0.0, sag: 0.27, fold: 0.3 });
  fronds(b, add(top, [0, 0.15, 0]), 5, len * 0.55, len * 0.18, { cell: 'fern', a: '#8c2c3c', a2: '#b0483c', a1: '#f09058', high: 1.4, low: 0.8, sag: 0.08, fold: 0.4 });
  fronds(b, add(top, [0, -0.25, 0]), 6, len * 0.7, len * 0.2, { cell: 'fern', a: '#6c4c26', a2: '#8c6a34', a1: '#c09c58', high: -0.6, low: -1.2, sag: 0.16, fold: 0.2 });
  b.blob(add(top, [0, -0.05, 0]), [r0 * 1.3, r0 * 1.6, r0 * 1.3], 1, { a: '#4a2c18', a1: '#9c6030', surf: 'palm', rough: 0.3 });
  for (let i = 0; i < pods; i++) { const a = k + i * 2.3, d = polar(a), p = add(add(top, d, r0 * 2.6 + 0.2), [0, -0.15, 0]); pod(b, p, 0.45 + 0.25 * (i % 3), 0.22); }
}
def('mire_fern', { h: 7.4, size: [0.75, 1.25], seed: 9011, sway: 0.3, water: true, glow: true, build(b) { // stilted swamp fern: two scaly stems out of one knot high above the water, lamps under the fans
  for (let i = 0; i < 9; i++) { const a = i * TAU / 9 + 0.25 * Math.sin(i * 4), R = 1.5 + 0.6 * ((i * 5) % 3) / 2; stilt(b, 1.2 + 0.4 * (i % 3) / 2, a, R, 0.11, 2.1, FTRUNK); b.col(Math.sin(a) * R, Math.cos(a) * R, 0.14, 1); }
  b.blob([0, 1.95, 0], [0.55, 0.5, 0.55], 1, { a: '#2e2018', a1: '#5c4028', surf: 'palm', rough: 0.3 });
  fernStem(b, [[0, 1.9, 0], [0.35, 3.1, 0.1], [0.95, 4.4, 0.1], [1.1, 5.7, 0]], 0.28, 3.3, 0.5, 4); fernStem(b, [[0, 1.9, 0], [-0.7, 2.5, 0.35], [-1.55, 3.0, 0.6], [-1.8, 3.9, 0.7]], 0.21, 2.4, 2.4, 2); b.col(0, 0, 0.5, 3);
} });
def('mire_fern_y', { h: 2.4, size: [0.7, 1.35], seed: 9012, sway: 0.2, water: true, glow: true, build(b) { // young swamp fern: a rosette on five thin legs, three tall closed buds that glow
  for (let i = 0; i < 5; i++) { const a = i * TAU / 5 + 0.4; stilt(b, 0.45, a, 0.55, 0.04, 0.85, FTRUNK); }
  const T = [[0, 0.6, 0], [0.04, 0.95, 0], [0.08, 1.3, 0]]; b.tube(T, [0.13, 0.1], { ...FTRUNK, sides: 7 }); b.col(0, 0, 0.3, 1);
  fronds(b, T[2], 9, 1.5, 0.52, { cell: 'fern', a: '#1c5648', a2: '#368a50', a1: '#a8d870', high: 1.15, low: 0.1, sag: 0.24, fold: 0.3 });
  for (const [a, out, h, z] of [[0.4, 0.12, 2.35, 0.17], [2.6, 0.3, 2.0, 0.14], [4.7, 0.34, 1.75, 0.11]]) { const d = polar(a), e = [d[0] * out, h, d[2] * out]; b.tube(spline([[0, 1.3, 0], [d[0] * out * 0.35, lerp(1.3, h, 0.55), d[2] * out * 0.35], e], 5), [0.05, 0.032], { a: '#2c6c3c', a1: '#88b050', surf: 'skin', sides: 5 });
    b.lathe([e[0], h + z * 1.5, e[2]], [[0.02, z * 2.1], [z * 0.55, z * 1.1], [z, -z * 0.2], [z * 0.75, -z * 1.1], [z * 0.25, -z * 1.6]], { flip: true, a: '#f4ff90', a1: '#48a060', em: 0.5, sides: 9, surf: 'skin', uv: 0.5, sway: () => b.sway(h) });
    for (let i = 0; i < 3; i++) { const q = polar(a + i * TAU / 3); b.strip([add(e, q, z * 0.25), add(add(e, q, z * 1.05), [0, z * 1.1, 0]), add(add(e, q, z * 0.6), [0, z * 2.6, 0])], (t) => z * 1.1 * (1 - 0.85 * t), { a: '#2c6c3c', a1: '#c87848', fold: 0.3, up: q, sway: b.sway(h), flut: 0.1 }); } }
  pod(b, [0.3, 1.25, 0.25], 0.3, 0.13);
} });

// ---- Sunscar: bottles, umbrellas and one low tree that lies down to give shade ---------------------------------------------
const BAO = { a: '#9c7262', a1: '#d0aa90', b: '#8a5c50', surf: 'skin', uv: 2 };
const BLF = { top: '#c2c860', bot: '#4c6c30', b: '#f0d878', cell: ['round', 'spray', 'round2'], size: 0.95, grad: 0.95, core: 0.55 };
/** A short fat arm that twists like a root and ends in small tufts. */
function baoArm(b, p, a, el, len, r0, s, k) { const L = limb(b, p, a, el, len, r0, r0 * 0.3, { ...BAO, sides: 9, n: 5, wob: 0.34, up: 0.1 }); for (const [t, da] of [[0.55, 1.2], [0.8, -1.1], [0.97, 0.2]]) { const M = limb(b, at(L, t), a + da, 0.5, len * 0.34, r0 * 0.3, r0 * 0.06, { ...BAO, sides: 5, n: 3, wob: 0.4 }); b.crown(add(M[3], [0, s * 0.3, 0]), [s, s * 0.46, s], { ...BLF, n: 12, ph: k + t }); }
  if (!b.lod) for (let i = 0; i < 2; i++) { const q = add(at(L, 0.5 + 0.3 * i), [0, -s * (1.1 + 0.3 * i), 0]); b.tube([at(L, 0.5 + 0.3 * i), q], [0.018, 0.012], { ...BAO, sides: 3 }); b.blob(add(q, [0, -0.18, 0]), [0.13, 0.27, 0.13], 0, { a: '#8c7c38', a1: '#d0bc68', surf: 'skin' }); } }
def('sun_baobab', { h: 13, size: [0.8, 1.2], seed: 9021, sway: 0.15, build(b) { // baobab: a fluted bottle of a trunk, a narrow shoulder, a small crown of root-like arms, hanging pods
  const T = spline([[0, -0.4, 0], [0.05, 2.4, 0], [-0.05, 5.4, 0.1], [0.05, 8.2, 0]], 16), R = (t) => lerp(1.75, 0.85, clamp((t - 0.45) * 2.2)) + 0.65 * Math.exp(-Math.pow((t - 0.3) * 3.6, 2));
  b.tube(T, R, { ...BAO, sides: 24, lobe: (a, t) => 1 + 0.45 * Math.exp(-t * 11) * Math.pow(0.5 + 0.5 * Math.cos(a * 7), 1.4) + 0.08 * Math.sin(a * 7 + 0.6 * Math.sin(t * 5)) + 0.04 * Math.sin(a * 13 + t * 4), ground: 2, cap: true, capH: 0.4 }); b.col(0, 0, 2.3, 9);
  hollow(b, [Math.sin(3.5) * 2.2, 1.6, Math.cos(3.5) * 2.2], 3.5, 0.55, 1.35, BAO);
  let k = 0; for (const [a, el, len, r] of [[0.4, 0.25, 4.0, 0.46], [1.6, 0.75, 3.2, 0.42], [2.7, 0.15, 4.4, 0.42], [3.8, 0.6, 3.4, 0.4], [4.8, 0.3, 4.0, 0.42], [5.7, 0.8, 2.9, 0.36]]) { const d = polar(a); baoArm(b, [d[0] * 0.5, 8.0, d[2] * 0.5], a, el, len, r, 0.95, (k += 0.13)); }
  baoArm(b, [0, 8.2, 0], 1.0, 0.98, 3.0, 0.45, 1.0, 0.9);
} });
def('sun_baobab_y', { h: 3.6, size: [0.7, 1.3], seed: 9022, sway: 0.25, build(b) { // young baobab: a little green bottle, a thin neck, hands of leaves
  const T = spline([[0, -0.2, 0], [0.03, 0.8, 0], [-0.04, 1.9, 0.03], [0.12, 2.7, 0], [0.36, 3.15, 0]], 10); b.tube(T, (t) => 0.09 + 0.36 * Math.exp(-Math.pow((t - 0.14) * 4.5, 2)) - 0.07 * t, { ...BAO, sides: 11, ground: 0.6, lobe: (a) => 1 + 0.06 * Math.sin(a * 5) }); b.col(0, 0, 0.45, 2);
  saplingTwigs(b, T, 8, 0.85, BAO, { ...BLF, size: 0.42, core: 0 }, 0.24, { el: 0.35 });
} });
def('sun_baobab_o', { h: 24, size: [0.85, 1.15], seed: 9023, sway: 0.25, build(b) { // the grandmother baobab: two bottles grown into one, a door-high hollow, a ring of root arms
  const bark = { ...BAO, a: '#8c6456', uv: 3 }, one = (x, z, h, r0, r1, sd) => { const T = spline([[x, -0.6, z], [x * 1.02, h * 0.3, z], [x * 0.9, h * 0.65, z * 1.1], [x, h, z]], 16), R = (t) => lerp(r0, r1, clamp((t - 0.42) * 2.1)) + 0.9 * Math.exp(-Math.pow((t - 0.28) * 3.8, 2)); b.tube(T, R, { ...bark, sides: 24, lobe: (a, t) => 1 + 0.5 * Math.exp(-t * 10) * Math.pow(0.5 + 0.5 * Math.cos(a * 6 + sd), 1.4) + 0.09 * Math.sin(a * 7 + 0.7 * Math.sin(t * 6) + sd) + 0.04 * Math.sin(a * 13 + t * 5) + 0.02 * Math.sin(t * 60), ground: 3, cap: true, capH: 0.3 }); b.col(x, z, r0 * 1.15, h); };
  one(-0.6, 0, 15, 3.2, 1.5, 0); one(2.9, 0.9, 11.5, 1.9, 0.9, 2); roots(b, 9, 3.0, 4.4, { ...bark, up: 0.5, thick: 0.26 });
  hollow(b, [Math.sin(3.4) * 3.85 - 0.6, 2.2, Math.cos(3.4) * 3.85], 3.4, 1.1, 2.3, bark); hollow(b, [-0.6 + Math.sin(2.7) * 2.6, 9.4, Math.cos(2.7) * 2.6], 2.7, 0.4, 0.6, bark);
  let k = 0; for (const [x, y, a, el, len, r] of [[-0.6, 14.4, 0.4, 0.25, 8, 0.82], [-0.6, 14.6, 1.8, 0.8, 7, 0.76], [-0.6, 14.2, 3.2, 0.15, 9, 0.76], [-0.6, 14.4, 4.5, 0.55, 7.6, 0.74], [-0.6, 15, 5.6, 0.95, 6.6, 0.74], [2.9, 11, 1.3, 0.35, 5.6, 0.55], [2.9, 11.2, 0.2, 0.75, 4.6, 0.46]]) { const d = polar(a); baoArm(b, [x + d[0] * 0.9, y, d[2] * 0.9], a, el, len, r, 1.85, (k += 0.13)); }
  deadLimb(b, [-2.2, 10.5, -1.0], 4.1, 0.35, 5, 0.42, { a: '#8c786c', a1: '#c8b8a8', surf: 'grain', uv: 1.4 });
} });
const ACA = { a: '#6c4228', a1: '#b87c48', b: '#c89c60', uv: 1.1 };
const ALF = { top: '#b0cc8c', bot: '#285848', b: '#d8e8b0', cell: ['fan', 'tiny', 'spray'], size: 0.85, under: -0.1, grad: 1, core: 0.55 };
/** Yellow puffs on top of a plate and white thorns below it. */
function puffs(b, p, s, k) { const r = b.R(); for (let i = 0; i < (b.lod ? 2 : 6); i++) { const a = r() * TAU, q = Math.sqrt(r()) * s * 0.92; b.card([p[0] + Math.sin(a) * q, p[1] + s * 0.18 + 0.1 * r(), p[2] + Math.cos(a) * q], [0, 1, 0], 0.28, 0.28, 'puff', '#f4b818', '#ffe860', { sway: b.sway(p[1]), flut: 0.4, ph: r() }); }
  if (!b.lod) for (let i = 0; i < 3; i++) { const a = i * 2.4 + k * 7, q = add(p, polar(a), s * 0.75); b.tube([add(q, [0, -s * 0.08, 0]), add(add(q, polar(a), 0.1), [0, -s * 0.08 - 0.3, 0])], [0.022, 0.002], { a: '#e8dcc0', a1: '#fff8e8', surf: 'skin', sides: 3 }); } }
def('sun_acacia', { h: 8, size: [0.75, 1.3], seed: 9031, sway: 0.25, build(b) { // umbrella acacia: red ribs that spread from one foot and carry one wide, shallow umbrella
  b.tube([[0, -0.3, 0], [0.05, 0.5, 0], [0, 1.0, 0]], [0.46, 0.36], { ...ACA, sides: 11, lobe: foot(5, 0.8, 5), ground: 0.7 }); roots(b, 5, 0.38, 1.6, { ...ACA, up: 0.6 }); b.col(0, 0, 0.55, 3);
  let k = 0; const rim = 5.0; for (let i = 0; i < 9; i++) { const a = i * TAU / 9 + 0.3 * Math.sin(i * 3), out = rim * (i % 3 === 2 ? 0.55 : 0.86), d = polar(a), y = 7.5 - out * out * 0.052, L = spline([[d[0] * 0.15, 0.7, d[2] * 0.15], [d[0] * out * 0.18 - d[2] * 0.25, y * 0.45, d[2] * out * 0.18 + d[0] * 0.25], [d[0] * out * 0.45, y * 0.82, d[2] * out * 0.45], [d[0] * out, y, d[2] * out]], 9); b.tube(L, [i % 3 === 2 ? 0.12 : 0.17, 0.035], { ...ACA, sides: 6 }); const e = add(L[9], [0, 0.2, 0]); b.crown(e, [1.9, 0.34, 1.9], { ...ALF, n: 26, ph: (k += 0.11) }); puffs(b, e, 1.8, k);
    const M = limb(b, at(L, 0.72), a + 0.75, 0.4, out * 0.34, 0.05, 0.012, { ...ACA, sides: 4, n: 3 }); b.crown([M[3][0], y - 0.1, M[3][2]], [1.25, 0.26, 1.25], { ...ALF, n: 13 }); }
  b.crown([0, 7.75, 0], [2.6, 0.42, 2.6], { ...ALF, n: 34 }); puffs(b, [0, 7.8, 0], 2.4, 0.5);
} });
def('sun_acacia_y', { h: 2.3, size: [0.7, 1.35], seed: 9032, sway: 0.2, build(b) { // young acacia: a thorny whip with little umbrellas
  const T = spline([[0, -0.2, 0], [0.06, 0.6, 0], [-0.05, 1.3, 0.03], [0.1, 1.9, 0], [0.34, 2.2, 0]], 10); b.tube(T, taper(0.07, 0.012), { ...ACA, sides: 6 }); b.col(0, 0, 0.1, 1.6);
  const leaf = { ...ALF, size: 0.34, core: 0 }; for (const [t, a, len, s] of [[0.32, 0.8, 0.8, 0.34], [0.46, 3.9, 0.9, 0.4], [0.6, 2.0, 0.7, 0.34], [0.72, 5.3, 0.65, 0.34], [0.86, 1.0, 0.45, 0.26]]) { const L = limb(b, at(T, t), a, 0.3, len, 0.026, 0.006, { ...ACA, sides: 4, n: 3 }); b.crown(L[3], [s, s * 0.22, s], { ...leaf, n: 10 }); b.tube([L[2], add(L[2], polar(a + 1.5, -0.3), 0.18)], [0.012, 0.001], { a: '#f0e4c8', surf: 'skin', sides: 3 }); }
  b.crown(T[10], [0.46, 0.14, 0.46], { ...leaf, n: 14 });
} });
const SHB = { a: '#54382c', a1: '#a8805c', b: '#c89c68', surf: 'grain', uv: 1.2 };
const SHL = { top: '#d8d488', bot: '#4c5c2c', b: '#f8ecb0', cell: ['lance', 'lance2'], size: 0.95, core: 0, grad: 1 };
/** A trailing tress of narrow leaves that falls from a branch. */
function tress(b, p, len, w) { hang(b, p, w, 3, len, { cell: 'strand', w: 0.62, a: '#7c8438', a1: '#d8d480', b: '#f8f0b8' }); b.crown(add(p, [0, -0.05, 0]), [w * 1.5, w * 0.7, w * 1.5], { ...SHL, n: 12 }); }
def('sun_shade', { h: 4.6, size: [0.8, 1.25], yaw: 2.2, seed: 9035, sway: 0.25, build(b) { // the shade tree: lies almost flat over the sand on a crutch of its own, a long back of hanging leaves to sit under
  const T = spline([[0, -0.4, 0], [0.5, 0.9, 0.1], [1.6, 2.0, 0.4], [3.4, 2.7, 0.2], [5.4, 3.3, -0.3], [7.2, 3.0, 0]], 18), R = taper(0.62, 0.08, 0, 0.8); b.tube(T, R, { ...SHB, sides: 14, lobe: (a, t) => foot(5, 0.9, 8, 0.3)(a, t) + 0.14 * Math.sin(a * 3 + t * 15), ground: 0.9 }); roots(b, 7, 0.6, 2.4, { ...SHB, up: 0.8 }); b.col(0.2, 0, 0.75, 2); b.col(1.2, 0.3, 0.45, 1.6);
  b.tube(spline([[3.3, 2.5, 0.2], [3.5, 1.4, 0.9], [3.3, 0.6, 1.2], [3.5, -0.4, 1.3]], 8), [0.17, 0.24], { ...SHB, sides: 8, sway: () => 0, ground: 0.8 }); b.col(3.4, 1.2, 0.26, 2);
  for (const [t, z, len, y] of [[0.3, -1, 2.6, 4.0], [0.42, 1, 2.8, 4.2], [0.55, -1, 3.0, 4.4], [0.68, 1, 2.6, 4.4], [0.8, -1, 2.2, 4.2], [0.9, 1, 1.8, 3.9]]) { const p = at(T, t), e = [p[0] + 0.9, y, p[2] + z * len], L = spline([p, [p[0] + 0.3, y + 0.35, p[2] + z * len * 0.45], [p[0] + 0.6, y + 0.25, p[2] + z * len * 0.78], e], 7); b.tube(L, [R(t) * 0.55, 0.02], { ...SHB, sides: 6 }); for (const u of [0.45, 0.72, 0.97]) tress(b, at(L, u), 1.5 + u * 0.5, 0.45); }
  tress(b, T[18], 1.7, 0.6); tress(b, add(T[16], [0, 0.1, 0]), 1.3, 0.6);
} });

// ---- Lanternport: round leaves as thin as paper, that hang and glow like little lamps --------------------------------------
const LMAP = { a: '#1e1618', a1: '#4a3436', b: '#6c8a40', cover: 0.2, uv: 1.1 };
/** One round leaf of thin paper with a wavy edge: gold at the stalk, red at the rim, three fine veins. s = stalk end, d = which way it looks, R = radius. */
function paper(b, s, d, R, roll, hot, sway, ph) {
  const n = norm([d[0], 0.35, d[2]]), u0 = norm([d[2], 0, -d[0]]), v0 = [-d[0] * 0.3, 0.95, -d[2] * 0.3], u = norm(add(u0, v0, roll)), v = norm(add(v0, u0, -roll)), K = b.lod ? 6 : 10, base = b.n, em = 0.16 + 0.22 * hot;
  const vert = (p, c, q, e = em) => b.vert(p, n, 0.5, 0.5, c, 1, c, e, SURF.skin, { flut: 0.75 * q, ph, sway, x: 0, y: 0 }), gold = mixC('#ffb428', '#ffd450', hot), red = mixC('#a40c22', '#e8301c', hot);
  const at2 = (x, y, lift = 0) => add(add(add(s, u, x * R), v, y * R), n, lift);
  vert(at2(0, -0.45), mixC(gold, '#ff7a1c', 0.3), 0.35); vert(s, gold, 0, em + 0.08);
  for (let i = 0; i < K; i++) { const t = (i + 0.5) / K * TAU, w = 1 + 0.07 * Math.sin(t * 3 + ph * 6); vert(at2(Math.sin(t) * w, -1 + Math.cos(t) * w, 0.07 * Math.sin(t * 2 + ph * 9) * R), red, 1); }
  for (let i = 0; i < K - 1; i++) b.tri(base, base + 2 + i, base + 3 + i); b.tri(base, base + 1, base + 2); b.tri(base, base + 1 + K, base + 1);
  if (!b.lod) for (const [x, y] of [[0, -1.75], [-0.68, -1.25], [0.68, -1.25]]) { const k = b.n, c = mixC('#d85014', '#d85014', 0); vert(at2(-0.05, -0.05, 0.012), c, 0); vert(at2(0.05, -0.05, 0.012), c, 0); vert(at2(x, y, 0.012), c, 0.9); b.tri(k, k + 1, k + 2); }
}
/** Round paper leaves hung under and along a twig, small ones between large ones. */
function discs(b, p, rad, n, w) { const r = b.R(), N = b.lod ? Math.ceil(n * 0.45) : n; for (let i = 0; i < N; i++) { const a = i * 2.39996 + r() * 0.5, q = Math.sqrt((i + 0.5) / N) * rad, high = 1 - q / rad, c = [p[0] + Math.sin(a) * q, p[1] + rad * 0.55 * (high - 0.35) - r() * r() * rad * 0.9, p[2] + Math.cos(a) * q], k = r(), R = w * (0.22 + 0.62 * k * k + 0.12 * r()) * (b.lod ? 1.45 : 1); paper(b, c, norm([Math.sin(a + (r() - 0.5)), 0, Math.cos(a + (r() - 0.5))]), R, (r() - 0.5) * 0.9, r(), b.sway(c[1]) + 0.06, r()); } }
def('lan_maple', { h: 6, size: [0.8, 1.25], seed: 9041, sway: 0.3, glow: true, build(b) { // paper maple: black bowing stems, open twigs, round scarlet leaves like a street of little lamps
  const A = spline([[0, -0.3, 0], [0.45, 1.2, 0.1], [0.3, 2.6, 0.3], [-0.5, 3.7, 0.2], [-0.8, 4.9, 0]], 12), B = spline([[0.1, -0.3, -0.1], [-0.55, 0.9, -0.3], [-1.4, 1.8, -0.4], [-2.4, 2.4, -0.2]], 8);
  b.tube(A, taper(0.36, 0.05), { ...LMAP, sides: 11, lobe: (a, t) => foot(5, 0.9, 9)(a, t) + 0.1 * Math.sin(a * 3 + t * 10), ground: 0.8 }); b.tube(B, taper(0.24, 0.04), { ...LMAP, sides: 8 }); roots(b, 6, 0.32, 1.3, { ...LMAP, up: 0.7 }); b.col(0.1, 0, 0.45, 3);
  for (const [T, t, a, len, s] of [[A, 0.42, 1.3, 2.8, 1.25], [A, 0.55, 3.6, 2.2, 1.15], [A, 0.68, 0.4, 2.5, 1.2], [A, 0.82, 4.7, 1.9, 1.05], [A, 0.92, 2.2, 1.6, 1.0]]) { const L = limb(b, at(T, t), a, 0.35, len, 0.08, 0.012, { ...LMAP, sides: 6, up: 0.0, sag: 0.3 }); discs(b, L[6], s, 25, 0.39); const M = limb(b, at(L, 0.5), a + 1.1, 0.45, len * 0.45, 0.035, 0.008, { ...LMAP, sides: 4, n: 3 }); discs(b, M[3], s * 0.6, 9, 0.34); }
  discs(b, add(A[12], [0, 0.2, 0]), 1.3, 32, 0.39); discs(b, add(B[8], [-0.2, 0.1, 0]), 1.15, 24, 0.39);
  if (!b.lod) for (let i = 0; i < 14; i++) { const a = i * 2.4, q = 0.6 + 2.2 * b.r(); b.flat([Math.sin(a) * q, 0.03 + 0.002 * i, Math.cos(a) * q], [0, 1, 0], polar(i), 0.3, 0.3, 'dot', '#b81824', '#c82818', {}); }
} });
def('lan_maple_y', { h: 1.9, size: [0.7, 1.35], seed: 9042, sway: 0.25, glow: true, build(b) { // young paper maple: a small bowed stem with a few lamps
  const T = spline([[0, -0.2, 0], [0.12, 0.5, 0], [0.02, 1.1, 0.04], [0.2, 1.55, 0], [0.55, 1.75, 0]], 10); b.tube(T, taper(0.05, 0.01), { ...LMAP, sides: 6 }); b.col(0, 0, 0.1, 1.2);
  for (const [t, a] of [[0.34, 0.6], [0.48, 3.5], [0.62, 1.9], [0.74, 5.1], [0.86, 1.0]]) { const L = limb(b, at(T, t), a, 0.3, 0.55, 0.018, 0.005, { ...LMAP, sides: 4, n: 3, sag: 0.3 }); discs(b, L[3], 0.26, 7, 0.18); } discs(b, T[10], 0.34, 11, 0.18);
} });
const FPB = { a: '#4c3430', a1: '#8c6656', b: '#6c8c58', cover: 0.12, uv: 1.6 };
/** A tall stem with sweeping arms that carry hanging blue-green feathers. */
function feathers(b, T, R, o) {
  const r = b.R(), K = b.lod ? Math.ceil(o.rows * 0.65) : o.rows; for (let k = 0; k < K; k++) { const q = k / (K - 1), t = lerp(o.t0, 0.95, q), p = at(T, t), n = b.lod ? 3 : o.n, len = o.len * (1.05 - 0.72 * q);
    for (let i = 0; i < n; i++) { const a = i / n * TAU + k * 2.39996 + r() * 0.5, L = len * (0.7 + 0.55 * r()), d = polar(a), m = add(p, d, L * 0.55), e = add(p, d, L); m[1] += L * 0.1; e[1] += L * (0.02 + 0.14 * q); b.tube(spline([p, m, e], 4), [R(t) * 0.3 + 0.02, 0.012], { ...FPB, sides: 4 });
      for (let f = 0; f < 3; f++) { const u = 0.36 + 0.3 * f, c = f === 2 ? e : add(p, sub(m, p), u * 1.6), side = f === 1 ? 1 : -1, s = [d[2] * side, 0, -d[0] * side], fl = L * (0.6 - 0.07 * f); b.strip([c, add(add(add(c, d, fl * 0.3), s, fl * 0.22), [0, fl * 0.04, 0]), add(add(add(c, d, fl * 0.58), s, fl * 0.4), [0, -fl * 0.2, 0]), add(add(add(c, d, fl * 0.76), s, fl * 0.5), [0, -fl * 0.6, 0])], fl * (b.lod ? 0.8 : 0.6), { cell: 'feather', a: '#1c4c4a', a1: f === 2 ? '#a0d0a0' : '#5c9c80', b: '#d0ecc0', fold: -0.3, sway: b.sway(c[1]), swing: 0.12 * fl, flut: 0.35, ph: r(), ao0: 0.6, nUp: 0.55 }); } } }
  const e = at(T, 1); for (let i = 0; i < (b.lod ? 7 : 16); i++) { const q = i / (b.lod ? 6 : 15), a = i * 2.39996, d = polar(a), p = add(at(T, lerp(0.9, 1, q)), [0, 0.02, 0]), L = o.len * (0.27 - 0.2 * q); b.strip([p, add(p, [d[0] * L * 0.55, L * 0.2, d[2] * L * 0.55]), add(p, [d[0] * L, -L * 0.25, d[2] * L])], L * 0.6, { cell: 'feather', a: '#1c4c4a', a1: '#a0d0a0', b: '#d0ecc0', fold: -0.3, sway: b.sway(p[1]), swing: 0.1 * L, flut: 0.35, ph: q, ao0: 0.7, nUp: 0.5 }); }
  b.strip([add(e, [0, -o.len * 0.06, 0]), add(e, [0.02, o.len * 0.08, 0]), add(e, [0.05, o.len * 0.2, 0])], (t) => o.len * 0.09 * (1 - 0.8 * t), { cell: 'feather', a: '#2c6456', a1: '#b8e0b0', b: '#d0ecc0', fold: 0.5, sway: b.sway(e[1]), flut: 0.3 });
}
def('lan_pine', { h: 16.5, size: [0.8, 1.2], seed: 9051, sway: 0.5, build(b) { // feather pine: tall and see-through, long arms that lift at the tips, needles like plumes
  const T = spline([[0, -0.4, 0], [0.3, 4, 0.1], [0, 8, 0.2], [0.35, 12, 0], [0.2, 16, 0]], 16), R = taper(0.48, 0.035, 0, 0.85); b.tube(T, R, { ...FPB, sides: 11, lobe: foot(5, 0.8, 12, 0.4), ground: 1.2 }); roots(b, 6, 0.46, 1.8, FPB); b.col(0, 0, 0.6, 7);
  feathers(b, T, R, { rows: 9, n: 4, len: 4.0, t0: 0.3 }); for (const [t, a] of [[0.16, 1.0], [0.23, 4.1]]) limb(b, at(T, t), a, -0.1, 1.0, 0.08, 0.02, { ...FPB, sides: 5, n: 4, wob: 0.4 });
} });
def('lan_pine_y', { h: 4.4, size: [0.7, 1.3], seed: 9052, sway: 0.35, build(b) { // young feather pine: a soft narrow plume down to the knees
  const T = spline([[0, -0.2, 0], [0.04, 1.3, 0], [-0.03, 2.8, 0], [0.18, 4.2, 0]], 9), R = taper(0.1, 0.012); b.tube(T, R, { ...FPB, sides: 6 }); b.col(0, 0, 0.15, 3); feathers(b, T, R, { rows: 5, n: 3, len: 1.25, t0: 0.2 });
} });
def('lan_pine_o', { h: 29, size: [0.85, 1.15], seed: 9053, sway: 0.7, build(b) { // old feather pine: a mighty red-brown stem, a second top, a hollow and grey spars
  const T = spline([[0, -0.6, 0], [0.5, 6, 0.2], [0.1, 13, 0.4], [0.6, 21, 0], [0.4, 28, 0]], 18), R = taper(1.35, 0.06, 0, 0.9); b.tube(T, R, { ...FPB, sides: 20, lobe: foot(7, 0.9, 9, 0.4, 0.1), ground: 2, uv: 2.6 }); roots(b, 8, 1.3, 4.0, FPB); b.col(0, 0, 1.6, 10); hollow(b, [Math.sin(3.4) * 1.45, 2.2, Math.cos(3.4) * 1.45], 3.4, 0.4, 1.25, FPB);
  feathers(b, T, R, { rows: 11, n: 4, len: 7.4, t0: 0.36 });
  const S = spline([at(T, 0.38), [-2.6, 14, 1.2], [-3.4, 18, 1.4], [-3.3, 22, 1.5]], 10), Q = taper(0.5, 0.05); b.tube(S, Q, { ...FPB, sides: 10 }); feathers(b, S, Q, { rows: 5, n: 3, len: 3.6, t0: 0.4 });
  const pale = { a: '#8a807a', a1: '#c4bcb0', b: '#6c8c58', surf: 'grain', uv: 1.3 }; deadLimb(b, at(T, 0.24), 0.8, 0.2, 5, 0.36, pale); deadLimb(b, at(T, 0.31), 4.6, 0.3, 4, 0.28, pale);
} });

// ---- Skyshards: it floats, its roots hang free, and the wind has swept the whole crown into one wing (towards +x) ----------
const SKYB = { a: '#8c84a8', a1: '#e0dcf0', b: '#8cb8a8', cover: 0.18, surf: 'birch', uv: 1.1 };
const STONE = { a: '#6c6488', a1: '#a8a0c4', b: '#7cb498', light: '#e8e0ff' };
/** A root that hangs from the floating foot and ends in the air. */
function airRoot(b, from, to, r0, bend) { const m = [lerp(from[0], to[0], 0.55) + bend[0], lerp(from[1], to[1], 0.45) + bend[1], lerp(from[2], to[2], 0.55) + bend[2]]; const L = spline([add(from, [0, 0.35, 0]), from, m, to], 10); b.tube(L, [r0, r0 * 0.1], { ...SKYB, sides: 7, sway: (p) => Math.max(0, from[1] - p[1]) * 0.03 }); return L; }
/** A stone that the roots hold in the air; it bobs very gently. */
function held(b, from, p, s, k) { b.live({ do: 'float', amp: 0.07, speed: 0.6, ph: k }, () => { b.rock(p, [s, s * 0.78, s * 0.92], { form: 'cut', ...STONE, cap: { h: s * 0.14, a: '#5c9c80', a1: '#b0e0b0' } }); for (let i = 0; i < 2; i++) { const P = []; for (let n = 0; n <= 10; n++) { const q = n / 10, a = k * 9 + i * 2.6 + q * 4.4; P.push([p[0] + Math.sin(a) * s * 1.02 * Math.sin(Math.PI * (0.12 + 0.8 * q)), p[1] + s * (0.85 - 1.6 * q), p[2] + Math.cos(a) * s * 0.96 * Math.sin(Math.PI * (0.12 + 0.8 * q))]); } b.tube(P, [s * 0.1, s * 0.035], { ...SKYB, sides: 5, sway: () => 0 }); } }); airRoot(b, from, add(p, [0, s * 0.8, 0]), 0.12, [(p[0] - from[0]) * 0.25, 0.3, (p[2] - from[2]) * 0.25]); }
/** One long flight feather of the crown: a curved arm with blades of leaves along its under side. */
function quill(b, p, out, rise, z, r0, k) {
  const L = spline([p, [p[0] + out * 0.28, p[1] + rise * 0.75, p[2] + z * 0.3], [p[0] + out * 0.66, p[1] + rise * 1.02, p[2] + z * 0.72], [p[0] + out, p[1] + rise * 0.86, p[2] + z]], 9); b.tube(L, [r0, 0.015], { ...SKYB, sides: 6 });
  const r = b.R(), N = b.lod ? 6 : 13; for (let i = 0; i < N; i++) { const q = (i + 0.6) / N, c = at(L, q), l = (0.9 + 0.9 * Math.sin(Math.PI * q * 0.8)) * out * 0.3, side = i % 2 ? 1 : -1, hi = r(); b.strip([c, add(c, [l * 0.45, -l * 0.02, side * l * 0.22]), add(c, [l * 0.9, -l * 0.16, side * l * 0.32]), add(c, [l * 1.3, -l * 0.36, side * l * 0.36])], (t) => l * (b.lod ? 1.0 : 0.78) * Math.sin(Math.PI * Math.min(0.94, 0.22 + t * 0.74)), { cell: 'leaf1', a: mixC('#242c78', '#4c50a8', hi), a1: mixC('#68a8f0', '#c890f0', hi), b: '#f8f0ff', fold: -0.2, up: [0, 1, 0], sway: b.sway(c[1]) + 0.05, swing: 0.1 * l, flut: 0.5, ph: k + q, ao0: 0.75, nUp: 0.6, em: 0.06 }); }
  b.crown(add(at(L, 0.22), [0, 0.05, 0]), [out * 0.1, out * 0.04, out * 0.08], { n: 4, size: 0.55, cell: ['ginkgo', 'tiny2'], top: '#d8ecff', bot: '#4c5cb0', b: '#f4c8ff', core: 0, lit: 0.06 });
}
def('sky_float', { h: 9.5, size: [0.8, 1.2], yaw: 0.6, seed: 9061, sway: 0.3, glow: true, build(b) { // it let go of the ground: trunk in the air, free roots that carry stones, a crown like one great wing
  const T = spline([[0, 2.5, 0], [-0.4, 3.8, 0.1], [-0.2, 5.1, 0.2], [0.6, 6.2, 0], [1.8, 6.9, -0.1]], 14), foot0 = T[0]; b.tube(T, (t) => lerp(0.48, 0.14, t) + 0.22 * Math.exp(-t * 12), { ...SKYB, sides: 12, lobe: (a, t) => 1 + 0.3 * Math.exp(-t * 8) * Math.cos(a * 5) + 0.1 * Math.sin(a * 3 + t * 9) });
  held(b, foot0, [1.8, 1.2, 0.5], 0.55, 0.1); held(b, foot0, [-1.6, 0.8, -0.9], 0.42, 0.45); held(b, foot0, [-0.6, 1.5, 1.7], 0.34, 0.75);
  for (let i = 0; i < 9; i++) { const a = i * 0.75 + 0.2, d = polar(a), q = 0.3 + 0.9 * b.r(); airRoot(b, foot0, [d[0] * q - 0.2, 0.35 + 1.3 * b.r(), d[2] * q], 0.05 + 0.07 * (i % 3 === 0 ? 1 : 0), [d[2] * 0.4 - 0.2, 0, -d[0] * 0.4]); }
  for (const [t, out, rise, z, r, k] of [[1, 5.6, 1.5, 0.1, 0.15, 0.1], [0.86, 5.0, 2.3, -0.8, 0.14, 0.35], [0.74, 3.8, 2.9, 0.9, 0.13, 0.6], [0.92, 4.4, 0.4, 1.3, 0.1, 0.8], [0.66, 4.2, 0.9, -1.5, 0.11, 0.2], [0.55, 2.4, 2.7, -0.2, 0.12, 0.5]]) quill(b, at(T, t), out, rise, z, r, k);
  b.live({ do: 'float', amp: 0.18, speed: 0.5 }, () => { for (const [x, y, z] of [[-2.6, 5.4, 0.6], [-2.0, 7.0, 1.2], [0.6, 3.6, -2.4]]) b.rock([x, y, z], [0.17, 0.22, 0.17], { form: 'fang', ...STONE }); });
} });
def('sky_float_y', { h: 3, size: [0.7, 1.3], yaw: 0.6, seed: 9062, sway: 0.2, glow: true, build(b) { // young floater: a sprig just lifted off, one small wing, one pebble
  const T = spline([[0, 0.9, 0], [-0.1, 1.5, 0], [0, 2.1, 0.03], [0.35, 2.45, 0]], 8); b.tube(T, taper(0.085, 0.02), { ...SKYB, sides: 7 }); held(b, T[0], [0.45, 0.35, 0.15], 0.2, 0.3); airRoot(b, T[0], [-0.3, 0.2, -0.15], 0.035, [-0.2, 0, 0]); airRoot(b, T[0], [-0.05, 0.3, 0.35], 0.025, [0, 0, 0.2]); airRoot(b, T[0], [0.15, 0.45, -0.3], 0.022, [0, 0, -0.15]);
  for (const [t, out, rise, z, k] of [[1, 1.6, 0.4, 0, 0.1], [0.8, 1.3, 0.7, -0.3, 0.4], [0.62, 1.1, 0.45, 0.35, 0.7]]) quill(b, at(T, t), out, rise, z, 0.035, k);
} });

// ---- Coral coast: fans, corkscrews and forks like coral ---------------------------------------------------------------------
const SHORE = { a: '#8c5c4c', a1: '#d09c7c', b: '#e8d0a8', uv: 1.3 };
/** A flat fan of silver needle blades at the end of a branch, standing across the wind. */
function needleFan(b, p, dir, s, k) { s *= 1.4; const r = b.R(), N = b.lod ? 7 : 15, d = norm([dir[0], 0, dir[2]]), side = [-d[2], 0, d[0]]; for (let i = 0; i < N; i++) { const q = -1.45 + 2.9 * (i + 0.5) / N, u = add([side[0] * Math.sin(q), Math.cos(q) * 0.85 - 0.1, side[2] * Math.sin(q)], d, 0.35), l = s * (1.15 + 0.25 * r()), m = add(p, norm(u), l * 0.55), e = add(add(p, norm(u), l), [0, -0.12 * l, 0]); b.strip([p, m, e], (t) => s * (b.lod ? 0.85 : 0.46) * (0.35 + Math.sin(Math.PI * Math.min(0.92, 0.2 + t * 0.7))), { cell: 'needle', a: '#3c7880', a1: mixC('#b4dcd4', '#f8fffc', r()), b: '#ffffff', fold: 0.3, up: d, sway: b.sway(p[1]) + 0.04, swing: 0.08 * l, flut: 0.4, ph: k + i * 0.07, ao0: 0.6, nUp: 0.4 }); } }
def('coral_pine', { h: 6.6, size: [0.75, 1.3], yaw: 0.9, seed: 9071, sway: 0.3, build(b) { // shore pine: lies out over the sand and holds up silver fans
  const T = spline([[0, -0.4, 0], [0.7, 1.0, 0.1], [2.0, 1.9, 0.3], [3.1, 3.3, 0], [3.3, 4.8, -0.2], [4.2, 5.6, 0]], 16), R = taper(0.44, 0.08); b.tube(T, R, { ...SHORE, sides: 12, lobe: (a, t) => foot(5, 0.8, 9, 1)(a, t) + 0.08 * Math.sin(a * 4 + t * 14), ground: 0.8 }); roots(b, 7, 0.42, 1.9, { ...SHORE, up: 0.8 }); b.col(0.3, 0, 0.55, 1.6); b.col(1.6, 0, 0.35, 2.2);
  let k = 0; for (const [t, a, el, len, s] of [[0.4, 4.3, 0.5, 2.2, 1.15], [0.55, 0.3, 0.25, 2.5, 1.25], [0.68, 2.7, 0.45, 2.0, 1.1], [0.8, 1.4, 0.15, 2.4, 1.3], [0.9, 4.9, 0.4, 1.7, 1.05]]) { const L = limb(b, at(T, t), a, el, len, 0.12, 0.025, { ...SHORE, sides: 7, sag: 0.1, up: 0.09 }); needleFan(b, L[6], [1, 0, Math.sin(a) * 0.6], s, (k += 0.13)); const M = limb(b, at(L, 0.55), a + 0.9, 0.55, len * 0.4, 0.05, 0.012, { ...SHORE, sides: 5, n: 3 }); needleFan(b, M[3], [0.8, 0, Math.cos(a)], s * 0.7, k + 0.5); }
  needleFan(b, T[16], [1, 0, 0], 1.55, 0.9); needleFan(b, at(T, 0.94), [-0.3, 0, 1], 1.0, 0.4); limb(b, at(T, 0.3), 3.6, 0.3, 1.3, 0.09, 0.015, { ...SHORE, sides: 5, n: 4, wob: 0.4 });
} });
def('coral_pine_y', { h: 2.1, size: [0.7, 1.35], yaw: 0.9, seed: 9072, sway: 0.2, build(b) { // young shore pine: already lying into the wind, little silver fans
  const T = spline([[0, -0.2, 0], [0.3, 0.5, 0], [0.8, 0.95, 0.05], [1.1, 1.5, 0], [1.5, 1.8, 0]], 10); b.tube(T, taper(0.085, 0.014), { ...SHORE, sides: 6 }); b.col(0.1, 0, 0.14, 0.8);
  for (const [t, a] of [[0.3, 4.4], [0.46, 0.5], [0.6, 2.6], [0.76, 1.3], [0.88, 5.0]]) { const L = limb(b, at(T, t), a, 0.45, 0.5, 0.025, 0.006, { ...SHORE, sides: 4, n: 3 }); needleFan(b, L[3], [1, 0, Math.sin(a)], 0.34, t); } needleFan(b, T[10], [1, 0, 0], 0.46, 0.2);
} });
const MLEG = { a: '#8c3c2c', a1: '#c87050', b: '#e0b890', uv: 1.1 };
const CORAL = { a: '#a04434', a1: '#ff9c78', b: '#ffe0c0', surf: 'skin', uv: 1 };
/** A small star of glossy leaves at the tip of a fork. */
function rosette(b, p, s, k) { const n = b.lod ? 3 : 7; for (let i = 0; i < n; i++) { const a = i / n * TAU + k, d = polar(a); b.strip([p, add(p, [d[0] * s * 0.55, s * 0.34, d[2] * s * 0.55]), add(p, [d[0] * s, s * 0.14, d[2] * s])], (t) => s * (b.lod ? 0.9 : 0.55) * Math.sin(Math.PI * Math.min(0.96, 0.16 + t * 0.78)), { cell: 'leaf1', a: '#0c6450', a1: i % 3 ? '#a0e858' : '#f8e858', fold: 0.35, sway: b.sway(p[1]) + 0.03, flut: 0.3, ph: k + i * 0.1, ao0: 0.7 }); } }
/** Forks like coral: every end splits again, and only the last ones carry leaves. */
function fork(b, p, a, el, len, r, depth, k) { const L = grow(p, polar(a, el), len, { n: 4, up: 0.16, wob: 0.14, r: b.r }); b.tube(L, [r, r * 0.68], { ...CORAL, sides: depth > 1 ? 8 : 5 }); const e = L[4]; if (depth <= 0) { rosette(b, e, 0.62, k); return; } for (const s of [-1, 1]) fork(b, e, a + s * (0.75 + 0.3 * b.r()), clamp(el + 0.22 * (b.r() - 0.35), 0.1, 0.9), len * 0.76, r * 0.66, depth - 1, k * 1.7 + s); }
def('coral_mangrove', { h: 9, size: [0.75, 1.2], seed: 9081, sway: 0.2, water: true, build(b) { // coral mangrove: red spider legs you can wade between, a head of forking pink wood with stars of leaves
  for (let i = 0; i < 9; i++) { const a = i * TAU / 9 + 0.3 * Math.sin(i * 5), R = 2.7 + 1.1 * ((i * 7) % 3) / 2, h = 2.4 + 0.5 * ((i * 5) % 4) / 3; stilt(b, h, a, R, 0.2, h + 1.0, MLEG); b.col(Math.sin(a) * R * 0.98, Math.cos(a) * R * 0.98, 0.24, 2); }
  const T = spline([[0, 2.7, 0], [0.2, 3.5, 0], [-0.15, 4.3, 0.2], [0.1, 5.0, 0]], 8); b.tube(T, [0.46, 0.32], { ...MLEG, sides: 11, lobe: (a, t) => 1 + 0.25 * Math.exp(-t * 5) * Math.cos(a * 9) });
  for (const [a, el, len, k] of [[0.4, 0.35, 1.7, 0.2], [2.0, 0.55, 1.6, 1.1], [3.5, 0.3, 1.8, 2.3], [5.1, 0.6, 1.55, 3.1]]) fork(b, T[8], a, el, len, 0.19, 2, k);
  fork(b, T[8], 1.2, 0.92, 1.8, 0.2, 2, 4.2);
  if (!b.lod) for (let i = 0; i < 9; i++) { const a = i * 2.4, q = 0.8 + 1.6 * b.r(), x = Math.sin(a) * q, z = Math.cos(a) * q, y = 5.4 + 0.8 * b.r(), l = 0.7 + 0.5 * b.r(); b.tube([[x, y, z], [x + 0.03, y - l * 0.6, z], [x, y - l, z]], (t) => 0.02 + 0.045 * Math.sin(Math.PI * clamp(t * 0.9)) * t, { a: '#a4c83c', a1: '#6c7c24', surf: 'skin', sides: 4 }); }
} });
def('coral_mangrove_y', { h: 2.3, size: [0.7, 1.35], seed: 9082, sway: 0.2, water: true, build(b) { // young mangrove: a seed spear on four thin legs that has made its first two forks
  for (let i = 0; i < 5; i++) { const a = i * TAU / 5 + 0.4; stilt(b, 0.55, a, 0.6 + 0.12 * (i % 2), 0.045, 0.85, MLEG); }
  const T = spline([[0, 0.7, 0], [0.04, 1.0, 0], [-0.03, 1.25, 0.02], [0.06, 1.45, 0]], 5); b.tube(T, [0.075, 0.05], { ...MLEG, sides: 6 }); b.col(0, 0, 0.3, 1.2);
  for (const [a, el, k] of [[0.6, 0.55, 0.3], [2.8, 0.45, 1.4], [4.6, 0.75, 2.2]]) fork(b, T[5], a, el, 0.42, 0.04, 1, k);
} });
const SCREW = { a: '#7c5c3c', a1: '#d0ac78', b: '#e8d8b0', surf: 'palm', uv: 0.8 };
/** A palm whose stem turns like a corkscrew; turns = how often, R = how far out. */
function screw(b, H, R, turns, r0, len) {
  const P = [], n = 26; for (let i = 0; i <= n; i++) { const q = i / n, a = q * turns * TAU, w = R * Math.sin(Math.PI * clamp(q * 0.9 + 0.04)); P.push([Math.sin(a) * w + q * q * H * 0.08, -0.3 + q * (H + 0.3), Math.cos(a) * w - R * 0.14]); }
  b.tube(P, (t) => lerp(r0, r0 * 0.56, t) + r0 * 0.5 * Math.exp(-t * 14), { ...SCREW, sides: 11, lobe: (a, t) => 1 + 0.07 * Math.sin(t * 90) }); const e = P[n];
  b.blob(e, [r0 * 1.1, r0 * 1.5, r0 * 1.1], 1, { a: '#5c7c30', a1: '#a8c058', surf: 'palm', rough: 0.2 });
  fronds(b, add(e, [0, 0.15, 0]), 14, len, len * 0.26, { cell: 'frond', a: '#146c58', a2: '#38a060', a1: '#c4e870', b: '#f8e090', high: 1.2, low: -0.35, sag: 0.24, fold: 0.4 });
  for (let i = 0; i < 5; i++) { const a = i * 1.3, d = polar(a); b.blob(add(add(e, d, r0 * 1.7), [0, -r0 * 1.2, 0]), r0 * 0.75, 1, { a: '#e8781c', a1: '#ffc040', surf: 'skin', gloss: 0.35, rough: 0.06 }); }
  return P;
}
def('coral_screw', { h: 9, size: [0.75, 1.25], seed: 9085, sway: 0.35, build(b) { // corkscrew palm: a stem that went round twice before it made up its mind to go up
  screw(b, 8, 1.15, 2.1, 0.3, 4.0); roots(b, 7, 0.3, 1.1, { ...SCREW, up: 0.6 }); b.col(0, 0, 0.9, 5);
  const P = [[1.0, -0.3, 0.8], [1.35, 1.3, 1.2], [1.6, 2.4, 1.3]]; b.tube(P, [0.13, 0.09], { ...SCREW, sides: 8 }); fronds(b, P[2], 8, 1.7, 0.5, { cell: 'frond', a: '#146c58', a2: '#38a060', a1: '#c4e870', high: 1.2, low: -0.2, sag: 0.24, fold: 0.4 });
} });
def('coral_screw_y', { h: 2.4, size: [0.7, 1.3], seed: 9086, sway: 0.25, build(b) { // young corkscrew: one tight turn and a fountain of blades
  screw(b, 1.8, 0.28, 1.1, 0.09, 1.25); b.col(0, 0, 0.3, 1.2);
} });
