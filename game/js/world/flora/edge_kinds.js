// For steep rock and dry land: roots and moss that fall over an edge, silver dead trees, thorn thickets in blossom.
// The hanging kinds have their origin ON the lip and hang down from it (below y = 0), out towards +z. All seeds are fixed.
import { def, add, norm, polar, spline, at, grow, TAU } from './kinds.js';
const H = (id, seed, len, moss) => def(id, { type: 'plant', h: len, bend: 0, sway: 0.08, size: [0.75, 1.35], seed, span: 1.6, build(b) { const r = b.R(), n = b.lod ? 8 : moss ? 18 : 13;
  for (let i = 0; i < n; i++) { const x = -2 + 4 * (i + 0.2 + 0.6 * r()) / n, L = len * (0.45 + 0.6 * r()) * (1 - 0.1 * Math.abs(x)), p = spline([[x * 0.9, 0.1, -0.5], [x, 0.05, 0.25], [x + (r() - 0.5) * 0.5, -L * 0.4, 0.5 + 0.2 * r()], [x + (r() - 0.5) * 0.9, -L, 0.25 + 0.3 * r()]], b.lod ? 4 : 8);
    if (moss) { b.strip(p, (b.lod ? 1.25 : 0.85) * (0.6 + 0.7 * r()), { cell: 'moss', hang: true, a: '#4c6c34', a1: '#a8c064', up: [0, 0, 1], sway: 0.05, swing: 0.22, flut: 0.3 }); if (i % 3 === 0) b.tube(p, [0.05, 0.015], { a: '#5a4434', a1: '#8a6c50', sides: 3 }); }
    else { b.tube(p, [0.11 * (0.6 + r()), 0.02], { a: '#6a4c3a', a1: '#c8a47c', surf: 'grain', sides: b.lod ? 3 : 5 }); if (!b.lod) for (let k = 0; k < 2; k++) { const q = at(p, 0.35 + 0.28 * k); b.tube(spline([q, add(q, [(r() - 0.5) * 0.9, -0.5 - 0.5 * r(), 0.12])], 4), [0.035, 0.008], { a: '#6a4c3a', a1: '#c8a47c', sides: 3 }); } if (i % 4 === 1) b.strip(p, 0.34, { cell: 'moss', hang: true, a: '#5d7a3c', a1: '#a8b85c', up: [0, 0, 1], sway: 0.04, swing: 0.16, flut: 0.3 }); } }
  for (let i = 0; i < (b.lod ? 5 : 11); i++) { const x = -2 + 4 * r(); b.crown([x, 0.12, 0.1 * r()], [0.45, 0.22, 0.4], { n: 6, size: 0.55, cell: 'tuft', top: '#b4cc6c', bot: '#486030', core: 0, shade: 0, stand: true }); }
} });
H('hang_moss', 9101, 4.4, true); H('hang_roots', 9102, 5.2, false);
const bone = { a: '#8c8a86', a1: '#ece8dc', b: '#ffffff', surf: 'grain', uv: 0.9 };
const snag = (id, seed, h, lean, arms) => def(id, { type: 'rock', sway: 0, h, far: true, span: 1.3, size: [0.7, 1.25], seed, build(b) { const r = b.R(), sides = b.lod ? 5 : 9;
  const P = []; for (let i = 0; i <= 8; i++) { const t = i / 8; P.push([Math.sin(t * 4.2) * 0.42 * h / 6 + lean * t * t * h * 0.35, -0.3 + t * h * 0.82, Math.sin(t * 3.1 + 1) * 0.34 * h / 6]); }
  const T = spline(P, b.lod ? 9 : 20); b.tube(T, (t) => h * 0.085 * (1 - 0.72 * t) + 0.32 * Math.max(0, 0.12 - t) * 6 * h / 30, { ...bone, sides, lobe: (a, t) => 1 + 0.22 * Math.sin(a * 3 + t * 16) + 0.08 * Math.sin(a * 7 + t * 9) });
  for (let k = 0; k < arms; k++) { const a = k * 2.4 + r(), q = at(T, 0.4 + 0.55 * k / arms), d = norm([Math.sin(a), 0.5 + 0.5 * r(), Math.cos(a)]), A = grow(q, d, h * (0.42 - 0.04 * k), { n: 5, wob: 0.55, up: 0.14, r }); b.tube(A, [h * 0.036, 0.015], { ...bone, sides: b.lod ? 3 : 6 }); if (!b.lod || k < 2) for (let j = 0; j < 2; j++) { const s = at(A, 0.4 + 0.3 * j); b.tube(grow(s, norm([Math.sin(a + 1.6 + j * 3), 0.6, Math.cos(a + 1.6 + j * 3)]), h * 0.17, { n: 3, wob: 0.6, up: 0.1, r }), [h * 0.014, 0.008], { ...bone, sides: 3 }); } }
  for (let i = 0; i < (b.lod ? 3 : 5); i++) { const a = i * 1.35 + r(); b.tube(spline([[0, 0.5 * h / 6, 0], [Math.sin(a) * 0.6, 0.12, Math.cos(a) * 0.6], [Math.sin(a) * 1.3, -0.2, Math.cos(a) * 1.3]], 5), [h * 0.035, 0.02], { ...bone, sides: 4 }); }
  b.col(0, 0, h * 0.09, h * 0.7); } });
snag('snag_silver', 9103, 6.2, 0.15, 5); snag('snag_bent', 9104, 4.6, 0.95, 4);
def('thorn_bloom', { type: 'plant', h: 1.5, bend: 0.3, size: [0.7, 1.35], seed: 9105, span: 1.5, build(b) { const r = b.R(), n = b.lod ? 9 : 24, C = ['#ff8ab0', '#fff0f4', '#ffb45c'];
  for (let i = 0; i < n; i++) { const a = i * 2.39996 + r(), R = 0.5 + 1.1 * r(), top = 0.7 + 0.9 * r(), d = polar(a), p = spline([[d[0] * 0.2, -0.1, d[2] * 0.2], [d[0] * R * 0.55, top, d[2] * R * 0.55], [d[0] * R * 1.15, top * (0.45 + 0.4 * r()), d[2] * R * 1.15]], b.lod ? 4 : 8); b.tube(p, [0.05, 0.012], { a: '#4a3830', a1: '#9c7c60', sides: 3 });
    if (!b.lod) for (let k = 1; k < 4; k++) { const q = at(p, 0.22 * k + 0.1 * r()), s = polar(a + k * 2.2); b.tube([q, add(q, [s[0] * 0.17, 0.11, s[2] * 0.17])], [0.022, 0.002], { a: '#c8b098', a1: '#fff0dc', sides: 3 }); }
    if (i % 2 === 0) { const q = at(p, 0.55 + 0.4 * r()); b.crown(q, [0.24, 0.17, 0.24], { n: b.lod ? 3 : 6, size: b.lod ? 0.36 : 0.26, cell: 'blossom', top: '#7c9450', bot: '#48603a', b: C[i % 6 < 4 ? 0 : (i % 6) - 3], core: 0, shade: 0 }); } }
  for (let i = 0; i < (b.lod ? 4 : 10); i++) { const a = i * 2.4, q = 0.7 * Math.sqrt((i + 0.5) / 10); b.crown([Math.sin(a) * q, 0.32 + 0.3 * r(), Math.cos(a) * q], [0.5, 0.34, 0.5], { n: 7, size: 0.4, cell: 'round', top: '#8ca060', bot: '#3c5030', core: 0.4 }); }
} });
