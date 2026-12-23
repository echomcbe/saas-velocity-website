// The second cut. When a legendary rises (rings.rise), its ring is cut anew: the old ring stays whole, and round it grows a crown in the matter of its class.
// The three relics that melted into it are not gone. They circle it for ever, like small moons, and the seam that they left still glows.
// Also here: the soft light of a normal ring whose circle is full (readyGlow).
import { S, M, at, arc, curve, spiral, mix, PI, TAU, sin, cos, lerp } from './kit.js';
import { star, crescent } from './parts.js';
import { RELICS } from './relics.js';

const HUE = { fire: ['#ff6a2b', '#ffd27a'], water: ['#2fb6d8', '#d8fbff'], ice: ['#9adcff', '#ffffff'], earth: ['#d99a55', '#ffe0a8'], leaf: ['#7fc84a', '#eaffb0'], magic: ['#9a5cff', '#e8d0ff'], sky: ['#8fc4ff', '#ffffff'], electric: ['#ffd21f', '#fff8c0'], fairy: ['#ff8fc0', '#fff0fa'], dark: ['#7a5ce0', '#d8c8ff'], light: ['#ffd65a', '#ffffff'], poison: ['#a6f02f', '#f0ffc0'] };
const HOOP = { fire: S.gold, water: S.nacre, ice: S.silver, earth: S.bronze, leaf: S.wood, magic: S.silver, sky: S.paleGold, electric: S.steel, fairy: S.roseGold, dark: S.blackMetal, light: S.gold, poison: S.oldGold };
/** one piece of the crown, growing along +y, about L long. k 0..1 how far up the side it stands, i its number, w 0 the front row, 1 the back row */
const GROW = {
  fire: (j, L, k, i, w) => { j.blade({ L, W: L * 0.2, T: 0.035, prof: 'petal', sweep: -0.55, bend: 0.12, s: S.glass, c: w ? ['#8a1c12', '#ff7a2a'] : ['#ff4a1a', '#ffe08a'], g: 0.65, n: 12, k: 8 }); if (!w) j.in(M().t(0, 0, 0.022), () => j.blade({ L: L * 0.55, W: L * 0.08, T: 0.02, prof: 'petal', sweep: -0.5, s: S.lamp, c: '#fff0b0', g: 0.8, n: 8, k: 6 })); },
  water: (j, L, k, i, w) => { const q = L * 0.3; j.tube((t) => { const a = lerp(-0.2, 5.4, t), r = q * (1 - 0.72 * t); return t < 0.0 ? [0, 0, 0] : [q * 0.9 - (q + r * 0.0) * 0 - r * cos(a) * 1, L * 0.62 + r * sin(a) * 1, 0.02 * t]; }, { r: (t) => 0.034 * (1 - 0.75 * t) * (L / 0.3), n: 30, k: 8, s: S.water, c: ['#1f8fc0', '#d8fbff'] }); j.tube(curve([[0.02, 0, 0], [-0.03, L * 0.3, 0], [-0.01, L * 0.6, 0]]), { r: (t) => (0.04 - 0.006 * t) * (L / 0.3), n: 10, k: 8, s: S.water, c: '#1f8fc0' }); if (!w) j.bead([q * 0.75, L * 1.05, 0.01], 0.018, { s: S.pearl }); },
  ice: (j, L, k, i, w) => { j.shard(L * 1.05, L * 0.13, { s: w ? S.frost : S.ice, c: w ? '#e8f8ff' : '#a8e0ff', g: 0.25 }); for (const s of [-1, 1]) j.in(M().rz(s * 0.55), () => j.shard(L * 0.5, L * 0.08, { s: S.ice, c: '#d0f0ff' })); },
  earth: (j, L, k, i, w) => { j.in(M().t(0, L * 0.45, 0).ry(i), () => j.boulder([L * 0.24, L * 0.36, L * 0.2], { s: S.stone, c: w ? '#8a6a48' : '#c89a68', lod: 2, cuts: 9 })); if (!w) j.in(M().t(0, L * 0.42, L * 0.16), () => j.set(L * 0.13, { c: '#ffb04a', g: 0.5 })); j.bead([0, L * 0.98, 0], L * 0.07, { s: S.gold }); },
  leaf: (j, L, k, i, w) => { j.blade({ L, W: L * 0.23, T: 0.02, prof: 'leaf', bend: 0.35, sweep: -0.35, s: S.leaf, c: w ? ['#2f6a35', '#6fae4a'] : ['#4f9a3a', '#d8ff9a'], n: 12, k: 8 }); if (!w) j.bead([0.02, L * 0.1, 0.035], L * 0.1, { s: S.gem, c: '#ffd27a', g: 0.35 }); },
  magic: (j, L, k, i, w) => { j.tube(curve([[0, 0, 0], [0.02, L * 0.5, 0], [0, L * 0.72, 0]]), { r: 0.009, n: 8, k: 5, s: S.silver }); j.in(M().t(0, L * 0.86, 0).rz(i * 0.6), () => (i % 2 ? crescent(j, L * 0.2, { s: S.silver }) : star(j, L * (w ? 0.17 : 0.27), { n: w ? 4 : 5, inner: 0.42, s: w ? S.silver : S.gem, c: w ? '#d8d0ff' : '#a86aff', g: 0.45 }))); },
  sky: (j, L, k, i, w) => { j.blade({ L: L * 1.15, W: L * 0.17, T: 0.018, prof: 'feather', sweep: -0.35, bend: 0.2, s: S.feather, c: w ? ['#8fb8e8', '#ffffff'] : ['#ffffff', '#ffe0a0'], n: 12, k: 7 }); },
  electric: (j, L, k, i, w) => { const z = [[0, 0], [-0.22, 0.42], [0.1, 0.5], [-0.12, 1.05]].map(([x, y]) => [x * L, y * L, 0]); j.plate([[-0.13, 0], [0.13, 0], [0.02, 0.36], [0.26, 0.42], [-0.12, 1.08], [-0.03, 0.56], [-0.26, 0.5]].map(([x, y]) => [x * L, y * L]), { depth: 0.035, bevel: 0.008, s: w ? S.steel : S.lamp, c: w ? '#8fa8d8' : '#ffdf4a', g: 0.55 }); if (!w && i > 3) j.bolt((t) => [z[2][0] + 0.12 * L * t, L * (0.9 + 0.5 * t), 0.02], { n: 5, amp: 0.03, r: 0.007, c: '#bfe0ff' }); },
  fairy: (j, L, k, i, w) => { for (const s of w ? [0] : [-0.42, 0, 0.42]) j.in(M().rz(s), () => j.blade({ L: L * (s ? 0.7 : 1), W: L * 0.24, T: 0.014, prof: 'round', bend: 0.45, curl: 0.2, s: S.petal, c: w ? ['#c88af0', '#ffe0ff'] : ['#ff8fc0', '#fff4fb'], n: 9, k: 8 })); if (!w) j.bead([0, L * 0.16, 0.04], L * 0.1, { s: S.pearl }); },
  dark: (j, L, k, i, w) => { j.blade({ L: L * 1.15, W: L * 0.15, T: 0.045, prof: 'spear', sweep: -0.95, bend: 0.1, s: w ? S.blackMetal : S.night, c: w ? '#2a2238' : ['#2a1c5a', '#a88aff'], g: 0.6, n: 12, k: 7 }); if (!w) j.bead([L * 0.02, L * 0.12, 0.03], L * 0.075, { s: S.lamp, c: '#c8b0ff', g: 0.8 }); },
  light: (j, L, k, i, w) => { j.blade({ L: L * (i % 2 ? 0.8 : 1.2), W: L * 0.085, T: 0.03, prof: 'spear', ridge: 1.2, s: w ? S.paleGold : S.gold, n: 8, k: 7 }); if (!w) j.in(M().t(0, L * 0.34, 0.03), () => j.ball([L * 0.05, L * 0.13, L * 0.035], { s: S.lamp, c: '#fff4c8', g: 0.9, n: 6, k: 9 })); },
  poison: (j, L, k, i, w) => { j.blade({ L: L * 1.05, W: L * 0.12, T: 0.06, prof: 'thorn', sweep: -0.6, bend: 0.15, s: w ? S.horn : S.enamel, c: w ? '#4a3a50' : ['#3a7a2a', '#d0ff5a'], n: 10, k: 7 }); if (!w && i % 2) { j.in(M().t(L * 0.27, L * 0.52, 0.02), () => j.ball([L * 0.07, L * 0.1, L * 0.07], { s: S.gem, c: '#b8ff3a', g: 0.6, n: 7, k: 10 })); } },
};
/** Puts the second cut round a finished stage 3 design. */
export function secondCut(j, id, cls) {
  const [c, d] = HUE[cls] || HUE.light, two = /L2$/.test(id), H = HOOP[cls] || S.gold, R = 1.17, z = -0.09, g = GROW[cls] || GROW.light, a0 = -PI / 2 - 1.95, a1 = -PI / 2 + 1.95;
  // the crown: a thin bow that stands free of the old ring, held by five small claws
  j.tube(arc(R, a0, a1, z), { r: (t) => 0.021 * (0.35 + 0.65 * Math.pow(sin(PI * Math.min(0.999, Math.max(0.001, t))), 0.4)), n: 90, k: 8, s: H }); j.tube(arc(R - 0.036, a0 + 0.12, a1 - 0.12, z + 0.012), { r: 0.007, n: 80, k: 5, s: S.lamp, c: mix(c, d, 0.4), g: 0.7 });
  for (let i = -2; i <= 2; i++) j.in(at(-PI / 2 + i * 0.78, 1.0, z * 0.6), () => { j.tube(curve([[0, 0, 0.02], [0, 0.09, 0], [0, R - 1.0, -0.036]]), { r: 0.015, n: 6, k: 6, s: H }); j.bead([0, R - 0.99, 0.0], 0.027, { s: S.gold }); });
  for (const s of [-1, 1]) {
    const N = 7; for (let i = 0; i < N; i++) { const k = i / (N - 1), a = -PI / 2 + s * (0.2 + i * 0.275), L = 0.15 + 0.23 * Math.pow(k, 0.9) - (i === N - 1 ? 0.06 : 0); j.in(at(a, R, z).rz(s * (0.25 + 0.55 * k)).s(-s, 1, 1), () => g(j, L, k, i, 0)); }
    if (two) for (let i = 0; i < N - 1; i++) { const k = i / (N - 2), a = -PI / 2 + s * (0.34 + i * 0.275), L = 0.13 + 0.2 * k; j.in(at(a, R - 0.01, z - 0.05).rz(s * (0.2 + 0.5 * k)).s(-s, 1, 1), () => g(j, L * 1.15, k, i, 1)); }
    j.in(at(-PI / 2 + s * 1.95, R, z).rz(s * 1.1), () => { j.set(0.045, { c: mix(c, d, 0.35), g: 0.6 }); j.flare([0, 0, 0.05], 0.13, { c, g: 0.5 }); });
  }
  // the three relics on their way round it, one path for the first legendary of a class, two crossing paths for the second
  const Q = j.q, T = id.length, paths = two ? [[0.42, 0.34, 1.5, [0, 1]], [-0.5, -0.3, 1.62, [2]]] : [[0.3, -0.36, 1.52, [0, 1, 2]]]; void T;
  for (const [rx, rz, r, L] of paths) j.in(M().t(0, -0.02, 0).rz(rz).rx(rx - PI / 2 + PI), () => {
    j.halo(r, 0.02, { c: mix(c, d, 0.5), g: 0.32, n: 96 }); j.tube(arc(r, 0, TAU), { closed: true, r: 0.0045, n: 90, k: 4, s: S.lamp, c: d, g: 0.45 });
    j.spin([0, 0, 1], (two && L.length === 1 ? -0.32 : 0.26), [0, 0, 0], () => L.forEach((n, i) => { const a = i / L.length * TAU + n; j.in(at(a, r, 0).rx(PI / 2), () => { j.q = Q * 0.42; try { j.in(M().s(0.46), () => RELICS[`${id}_r${n + 1}`]?.(j)); } finally { j.q = Q; } j.flare([0, 0, 0], 0.3, { c, g: 0.38 }); }); }));
  });
  j.flare([0, 0.1, -0.35], 1.7, { c, g: 0.16 }); for (let i = 0; i < 10; i++) { const a = i * 2.4 + T, r = 1.25 + 0.35 * ((i * 7) % 5) / 4; j.flare([r * cos(a), r * sin(a) + 0.1, 0.1 * sin(i)], 0.06 + 0.03 * (i % 3), { c: d, g: 0.8 }); }
}
/** The light round a ring that is ready to change: it breathes, and small sparks circle it. */
export function readyGlow(j, c) {
  const d = mix(c, '#fff4d0', 0.55); j.halo(1.02, 0.36, { c, g: 0.4, z: -0.12, n: 72 }); j.halo(1.02, 0.12, { c: d, g: 0.75, z: -0.1, n: 72 }); j.flare([0, 0, -0.3], 1.55, { c, g: 0.2 });
  j.spin([0, 0, 1], 0.7, [0, 0, 0], () => { for (let i = 0; i < 7; i++) { const a = i / 7 * TAU, r = 1.16 + 0.07 * (i % 2); j.flare([r * cos(a), r * sin(a), 0.05], 0.12 + 0.05 * (i % 3), { c: d, g: 0.9 }); } }); void spiral;
}
