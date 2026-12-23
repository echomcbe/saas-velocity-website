// The second cut. When a legendary rises (rings.rise), its ring is cut anew: the old ring stays whole, and a great wreath in the matter of its class grows up on both sides of it.
// The three relics that melted into it are not gone: each has its own seal in the wreath, one at the foot and one on each side. The first legendary of a class wears one row, the second a deeper, fuller one.
// Also here: the soft light of a normal ring whose circle is full (readyGlow).
import { S, M, at, arc, curve, mix, PI, TAU, sin, cos, lerp } from './kit.js';
import { star, crescentPts } from './parts.js';
import { RELICS } from './relics.js';

const HUE = { fire: ['#ff6a2b', '#ffd27a'], water: ['#2fb6d8', '#d8fbff'], ice: ['#9adcff', '#ffffff'], earth: ['#d99a55', '#ffe0a8'], leaf: ['#7fc84a', '#eaffb0'], magic: ['#9a5cff', '#e8d0ff'], sky: ['#8fc4ff', '#ffffff'], electric: ['#ffd21f', '#fff8c0'], fairy: ['#ff8fc0', '#fff0fa'], dark: ['#7a5ce0', '#d8c8ff'], light: ['#ffd65a', '#ffffff'], poison: ['#a6f02f', '#f0ffc0'] };
const METAL = { fire: S.gold, water: S.nacre, ice: S.silver, earth: S.bronze, leaf: S.wood, magic: S.silver, sky: S.paleGold, electric: S.steel, fairy: S.roseGold, dark: S.blackMetal, light: S.gold, poison: S.oldGold };
const R = 1.16, Z = -0.1, FOOT = -PI / 2;
/** n pieces up each side. In the piece +y points out of the ring, +x towards the crest. lean: how far it bows up, a: from, to (from the foot, in radians), L: length from, to. */
const row = (j, n, { a = [0.3, 2.0], L = [0.25, 0.6], lean = [0.5, 0.95], r = R, z = Z, pow = 1 }, fn) => { for (const s of [-1, 1]) for (let i = 0; i < n; i++) { const k = n > 1 ? i / (n - 1) : 1, q = Math.pow(k, pow); j.in(at(FOOT + s * lerp(a[0], a[1], k), r, z).rz(s * lerp(lean[0], lean[1], k)).s(-s, 1, 1), () => fn(lerp(L[0], L[1], q), k, i, s)); } };
/** The bow that carries the wreath: thick at the foot, thin at the ends. */
const bow = (j, w, o = {}) => j.tube(arc(o.r || R, FOOT - (o.a || 2.05), FOOT + (o.a || 2.05), o.z ?? Z), { r: (t) => w * (0.22 + 0.78 * Math.pow(sin(PI * lerp(0.02, 0.98, t)), 0.9)), n: 72, k: 8, ...o, a: undefined, z: undefined });

const WREATH = {
  // flames that lick up both sides, dark red behind, gold in front, each with a white-hot vein
  fire: (j, two) => {
    bow(j, 0.05, { s: S.gold });
    row(j, 7, { L: [0.34, 0.95], lean: [0.55, 1.12], z: Z - 0.05 }, (L, k) => j.blade({ L, W: L * 0.17, T: 0.04, prof: 'flame', sweep: -0.95, sweepP: 1.7, bend: 0.12, s: S.glass, c: ['#7a0f14', '#e8401a', '#ff8a2a'], g: 0.35, n: 12, k: 7 }));
    row(j, 7, { a: [0.38, 1.9], L: [0.26, 0.62], lean: [0.4, 0.95], z: Z + 0.02 }, (L, k) => { j.blade({ L, W: L * 0.17, T: 0.035, prof: 'flame', sweep: -0.8, sweepP: 1.6, bend: 0.2, s: S.glass, c: ['#ff5a1a', '#ffb03a', '#ffe48a'], g: 0.4, n: 11, k: 7 }); j.in(M().t(0.004, L * 0.08, 0.03), () => j.blade({ L: L * 0.62, W: L * 0.045, T: 0.014, prof: 'flame', sweep: -0.6, sweepP: 1.6, bend: 0.2, s: S.lamp, c: '#fff0b8', g: 0.7, n: 7, k: 5 })); });
    if (two) row(j, 6, { a: [0.5, 1.95], L: [0.3, 0.8], lean: [0.75, 1.3], z: Z - 0.1 }, (L) => j.blade({ L, W: L * 0.12, T: 0.03, prof: 'flame', sweep: -1.2, sweepP: 1.8, bend: -0.1, s: S.obsidian, c: ['#2a0c10', '#a01a12'], n: 10, k: 6 }));
  },
  // breaking waves: a broad back, a lip that falls towards the crest, foam on the edge
  water: (j, two) => {
    bow(j, 0.05, { s: S.nacre }); const back = curve([[-0.5, -0.02, 0], [-0.5, 0.34, 0], [-0.33, 0.72, 0], [0.02, 0.97, 0], [0.4, 0.93, 0], [0.6, 0.66, 0]]), hollow = curve([[0.6, 0.66, 0], [0.42, 0.7, 0], [0.2, 0.6, 0], [0.12, 0.38, 0], [0.24, 0.14, 0], [0.5, -0.02, 0]]), N = 15, out = Array.from({ length: N }, (_, n) => back(n / (N - 1))), inn = Array.from({ length: N }, (_, n) => hollow(n / (N - 1)));
    const wave = (L, W, c, foam) => { // from the inside of the hollow over the lip to the back, thick in the middle
      j.grid(13, 10, (u, v) => { const n = u * (N - 1), a = Math.min(N - 2, Math.floor(n)), f = n - a, p = (t) => [lerp(out[a][0], out[a + 1][0], f) * (1 - t) + lerp(inn[N - 1 - a][0], inn[N - 2 - a][0], f) * t, lerp(out[a][1], out[a + 1][1], f) * (1 - t) + lerp(inn[N - 1 - a][1], inn[N - 2 - a][1], f) * t], q = v * TAU, t = 0.5 - 0.5 * cos(q), [x, y] = p(t); return [x * W, y * L, sin(q) * 0.13 * L * (1 - 0.75 * u) + 0.05 * L * u]; }, { flip: true, wrapV: true, s: S.water, c: (u, v) => { const t = 0.5 - 0.5 * cos(v * TAU), k = u * 0.55 + (1 - t) * 0.45 * u + 0.15 * sin(t * 18) * u; return mix(mix(c[0], c[1], Math.min(1, k * 1.8)), c[2], Math.max(0, k * 1.7 - 0.8)); } });
      if (foam) for (let n = 0; n < 7; n++) { const p = back(lerp(0.52, 1, n / 6)), r = L * (0.03 + 0.03 * sin(n * 2.1 + 1) ** 2 + 0.012 * n / 6); j.bead([p[0] * W, p[1] * L + r * 0.3, 0.05 * L], r, { s: S.cloud, n: 5, k: 7 }); } };
    row(j, 5, { a: [0.36, 1.95], L: [0.32, 0.74], lean: [0.12, 0.3], z: Z }, (L) => wave(L, L * 0.82, ['#0c4f8a', '#26a6d2', '#c8f6ff'], true));
    if (two) row(j, 5, { a: [0.56, 2.12], L: [0.42, 0.92], lean: [0.2, 0.42], z: Z - 0.12 }, (L) => wave(L, L * 0.7, ['#072e4c', '#0f6a86', '#5fd0d0'], false));
  },
  // needles of ice in bundles, tallest beside the crest
  ice: (j, two) => {
    bow(j, 0.045, { s: S.silver }); row(j, 7, { L: [0.28, 0.82], lean: [0.3, 0.78], pow: 1.3 }, (L, k, i) => { for (const [a, l, w] of [[0, 1, 0.105], [0.42, 0.62, 0.085], [-0.4, 0.55, 0.08], ...(two ? [[0.18, 0.8, 0.06]] : [])]) j.in(M().rz(a).t(0, 0, a ? -0.02 : 0.02), () => j.shard(L * l, L * w, { s: a < 0 ? S.frost : S.ice, c: a ? '#d8f2ff' : '#8fd4ff', g: 0.18, tip: 0.4 })); });
    if (two) row(j, 6, { a: [0.42, 1.88], L: [0.34, 0.7], lean: [0.05, 0.4], z: Z - 0.09 }, (L) => j.shard(L, L * 0.07, { s: S.frost, c: '#5aa8e0', tip: 0.5 }));
  },
  // standing stones, broken from the mountain and healed with gold
  earth: (j, two) => {
    bow(j, 0.06, { s: S.bronze }); const stone = (L, W, c, seam) => { j.in(M().t(0, L * 0.46, 0), () => j.boulder([W, L * 0.56, W * 0.72], { s: S.rock, c, lod: 2, cuts: 11 })); if (seam) j.tube(curve([[-0.3 * W, 0.12 * L, W * 0.6], [0.12 * W, 0.36 * L, W * 0.69], [-0.16 * W, 0.55 * L, W * 0.67], [0.14 * W, 0.86 * L, W * 0.4]]), { r: (t) => 0.016 * (1 - 0.55 * t), n: 10, k: 5, s: S.gold }); };
    row(j, 6, { a: [0.34, 1.98], L: [0.26, 0.74], lean: [0.2, 0.42], z: Z - 0.02, pow: 1.2 }, (L, k, i) => stone(L, 0.05 + L * 0.2, ['#8a7a6a', '#a08c74', '#6f665e'][i % 3], true));
    row(j, 5, { a: [0.48, 1.84], L: [0.07, 0.1], lean: [0.2, 0.4], z: Z + 0.1, r: R + 0.03 }, (L) => { for (const [a, l] of [[0, 1.9], [0.6, 1.3], [-0.6, 1.2]]) j.in(M().rz(a), () => j.shard(L * l, L * 0.34, { s: S.gem, c: '#ffae42', g: 0.3, tip: 0.45 })); });
    if (two) row(j, 6, { a: [0.44, 2.1], L: [0.4, 0.98], lean: [0.34, 0.6], z: Z - 0.15 }, (L, k, i) => stone(L, 0.05 + L * 0.15, i % 2 ? '#4a4038' : '#5a4c40', false));
  },
  // a laurel in full leaf, with buds
  leaf: (j, two) => {
    bow(j, 0.045, { s: S.wood, woodish: 1 }); const lf = (L, c, bend) => { j.blade({ L, W: L * 0.23, T: 0.018, prof: 'leaf', bend, curl: 0.35, sweep: -0.3, s: S.leaf, c, n: 11, k: 8 }); };
    row(j, 9, { a: [0.28, 2.05], L: [0.28, 0.6], lean: [0.95, 1.35], z: Z }, (L, k) => lf(L, ['#2c6a2c', '#6fb83e', '#d6f58a'], 0.35)); row(j, 9, { a: [0.34, 2.0], L: [0.26, 0.5], lean: [0.15, 0.5], z: Z - 0.03 }, (L) => lf(L, ['#1f5230', '#4f9a3a', '#a8dc5a'], -0.15));
    row(j, 4, { a: [0.62, 1.86], L: [0.05, 0.085], lean: [0, 0], z: Z + 0.08 }, (L) => { j.ball(L * 0.72, { s: S.gem, c: '#ffc24a', g: 0.3, n: 7, k: 10 }); for (let i = 0; i < 4; i++) j.in(M().rz(i * PI / 2 + 0.7).t(0, L * 0.45, -0.01), () => j.blade({ L: L * 1.1, W: L * 0.42, T: 0.01, prof: 'round', bend: 0.5, s: S.petal, c: ['#fff4d0', '#ffffff'], n: 6, k: 6 })); });
    if (two) row(j, 8, { a: [0.4, 2.12], L: [0.34, 0.78], lean: [0.55, 1.0], z: Z - 0.09 }, (L) => lf(L, ['#174028', '#2f7a48', '#6fc080'], 0.05));
  },
  // the ring lies in the arms of a great moon; stars stand on its edge
  magic: (j, two) => {
    const moon = (r, bite, off, c, z, d, o = {}) => j.in(M().t(0, 0, z).rz(PI / 2), () => j.plate(crescentPts(r, bite, off, 34), { depth: d, bevel: 0.024, ...c, ...o })); moon(1.52, 0.8, 0.36, { s: S.silver }, Z - 0.1, 0.05); moon(1.44, 0.835, 0.31, { s: S.night, c: '#3a2a8a', g: 0.55 }, Z - 0.045, 0.03);
    row(j, 5, { a: [0.45, 1.85], L: [0.17, 0.075], lean: [0, 0], z: Z + 0.02, r: 1.3 }, (L, k, i) => j.in(M().rz(i * 0.5), () => star(j, L * (i % 2 ? 0.62 : 0.85), { n: i % 2 ? 4 : 5, inner: 0.42, s: i % 2 ? S.silver : S.gem, c: '#b98aff', g: 0.4 })));
    row(j, 4, { a: [0.6, 1.95], L: [0.16, 0.34], lean: [0.1, 0.5], z: Z - 0.04, r: 1.5 }, (L, k, i) => { j.tube((t) => [0, t * L, 0], { r: (t) => 0.014 * (1 - 0.5 * t), n: 4, k: 6, s: S.silver }); j.in(M().t(0, L + 0.04, 0), () => star(j, 0.075 + 0.05 * k, { n: 4, inner: 0.34, s: S.lamp, c: '#e8d0ff', g: 0.6 })); });
    if (two) { moon(1.72, 0.86, 0.26, { s: S.silver }, Z - 0.18, 0.03); row(j, 9, { a: [0.3, 1.9], L: [0.1, 0.1], lean: [0.3, 0.3], z: Z - 0.12, r: 1.6 }, (L) => j.bead([0, 0, 0], 0.022, { s: S.lamp, c: '#c8a0ff', g: 0.6, n: 5, k: 7 })); }
  },
  // wings that lift the ring
  sky: (j, two) => {
    bow(j, 0.045, { s: S.paleGold }); const f = (L, W, c, sw, b) => { j.blade({ L, W, T: 0.016, prof: 'feather', sweep: sw, sweepP: 1.4, bend: b, curl: 0.25, s: S.feather, c, n: 12, k: 7 }); };
    row(j, 9, { a: [0.35, 2.0], L: [0.36, 1.05], lean: [0.8, 1.02], z: Z - 0.08, pow: 1.2 }, (L) => f(L, 0.05 + L * 0.075, ['#ffffff', '#a8d4ff', '#3f86d8'], -0.5, 0.05)); row(j, 9, { a: [0.32, 1.9], L: [0.24, 0.62], lean: [0.7, 0.95], z: Z - 0.03 }, (L) => f(L, 0.045 + L * 0.09, ['#ffffff', '#ffffff', '#b8dcff'], -0.4, 0.15)); row(j, 8, { a: [0.34, 1.8], L: [0.15, 0.34], lean: [0.6, 0.9], z: Z + 0.02 }, (L) => f(L, 0.04 + L * 0.12, ['#fff2d0', '#ffffff'], -0.3, 0.25));
    if (two) row(j, 8, { a: [0.5, 2.12], L: [0.5, 1.2], lean: [1.0, 1.2], z: Z - 0.13, pow: 1.1 }, (L) => f(L, 0.05 + L * 0.06, ['#6f9ad8', '#3a5fb0', '#1f3a80'], -0.75, -0.08));
  },
  // forked lightning round a coil
  electric: (j, two) => {
    bow(j, 0.05, { s: S.steel }); j.tube((t) => { const a = FOOT + lerp(-1.75, 1.75, t), q = t * TAU * 44, r = 0.052 * (0.45 + 0.55 * sin(PI * t)) + 0.016; return [(R + r * cos(q)) * cos(a), (R + r * cos(q)) * sin(a), Z + r * sin(q)]; }, { r: 0.0135, n: 420, k: 5, s: S.copper || S.bronze });
    const bolt = (L, w, m) => j.plate([[-0.1, 0], [0.12, 0], [0.02, 0.33], [0.21, 0.38], [-0.02, 0.68], [0.12, 0.72], [-0.13, 1.25], [-0.05, 0.82], [-0.19, 0.77], [-0.01, 0.47], [-0.2, 0.42]].map(([x, y]) => [x * L * w, y * L]), { depth: 0.04, bevel: 0.013, ...m });
    row(j, 6, { a: [0.36, 1.98], L: [0.26, 0.86], lean: [0.32, 0.55], z: Z - 0.03, pow: 1.25 }, (L) => { bolt(L, 1, { s: S.gold, c: '#e8a41e' }); j.in(M().t(0.012 * L, L * 0.1, 0.052).s(0.34, 0.8, 1), () => bolt(L, 1, { s: S.lamp, c: '#ffe98a', g: 0.5, depth: 0.012, bevel: 0.004 })); }); row(j, 5, { a: [0.5, 1.86], L: [0.3, 0.66], lean: [0.62, 0.9], z: Z - 0.1 }, (L) => bolt(L, 0.85, { s: S.steel, c: '#7f90c8' }));
    row(j, 3, { a: [0.8, 1.9], L: [0.4, 0.75], lean: [0.2, 0.4], z: Z + 0.03 }, (L) => j.bolt((t) => [0.05 * sin(t * 5), L * t, 0.03], { n: 7, amp: 0.05, r: 0.008, c: '#bfe6ff' }));
    if (two) row(j, 5, { a: [0.5, 2.08], L: [0.4, 0.92], lean: [0.62, 0.95], z: Z - 0.14 }, (L) => bolt(L, 0.7, { s: S.blackMetal, c: '#26305a' }));
  },
  // four great petals a side, like the wings of a butterfly
  fairy: (j, two) => {
    bow(j, 0.04, { s: S.roseGold }); const petal = (L, W, c, b) => { j.blade({ L, W, T: 0.014, prof: 'round', bend: b, curl: 0.3, sweep: -0.25, edge: (u, x) => 0.1 * sin(u * 16) * x * x * u, s: S.petal, c, n: 13, k: 10 }); };
    row(j, 5, { a: [0.4, 1.98], L: [0.36, 0.92], lean: [0.42, 0.7], z: Z - 0.06 }, (L, k) => { petal(L, L * 0.4, ['#d85a9a', '#ff9ccc', '#ffe6f4'], 0.25); for (const x of [-0.3, 0, 0.3]) j.tube(curve([[0, 0.05 * L, 0.03], [x * L * 0.3, L * 0.45, 0.05], [x * L * 0.62 - 0.03, L * 0.8, 0.12 * L + 0.03]]), { r: (t) => 0.007 * (1 - 0.6 * t), n: 8, k: 4, s: S.roseGold }); j.bead([-0.12 * L, L * 0.93, L * 0.2], 0.018 + 0.012 * k, { s: S.pearl, n: 6, k: 8 }); });
    row(j, 5, { a: [0.36, 1.8], L: [0.2, 0.42], lean: [0.6, 0.95], z: Z + 0.02 }, (L) => petal(L, L * 0.3, ['#b06ae0', '#e2b0ff', '#fff2ff'], 0.45));
    if (two) row(j, 4, { a: [0.62, 2.1], L: [0.5, 1.0], lean: [0.72, 1.0], z: Z - 0.12 }, (L) => petal(L, L * 0.25, ['#7a3ac0', '#a86ae8', '#ffc0ec'], 0.05));
  },
  // sickles of night, a violet edge on black
  dark: (j, two) => {
    bow(j, 0.055, { s: S.blackMetal }); const sickle = (L, W, m, sw) => j.blade({ L, W, T: 0.03, prof: 'thorn', sweep: sw, sweepP: 1.15, ridge: 1.3, n: 13, k: 7, ...m });
    row(j, 5, { a: [0.36, 1.95], L: [0.42, 1.05], lean: [-0.05, 0.12], z: Z - 0.02 }, (L) => { sickle(L, L * 0.13, { s: S.blackMetal, c: ['#1a1430', '#3a2c66'] }, 1.55); j.in(M().t(-L * 0.045, 0.0, 0.024), () => sickle(L * 0.96, L * 0.028, { s: S.lamp, c: ['#6a3ae0', '#d8b8ff'], g: 0.55 }, 1.52)); });
    row(j, 5, { a: [0.55, 1.8], L: [0.2, 0.4], lean: [0.5, 0.8], z: Z + 0.04 }, (L) => j.shard(L, L * 0.12, { s: S.gem, c: '#7a4af0', g: 0.3, tip: 0.5 }));
    if (two) row(j, 5, { a: [0.52, 2.1], L: [0.5, 1.2], lean: [-0.3, -0.1], z: Z - 0.1 }, (L) => sickle(L, L * 0.1, { s: S.night, c: ['#0e0a20', '#4a2f9a'], g: 0.4 }, 1.6));
  },
  // the sun stands behind the ring: long and short rays all round it
  light: (j, two) => {
    const n = two ? 36 : 28; j.tube(arc(R, 0, TAU, Z - 0.06), { closed: true, r: 0.026, n: 80, k: 7, s: S.gold }); j.tube(arc(R + 0.075, 0, TAU, Z - 0.05), { closed: true, r: 0.01, n: 80, k: 5, s: S.lamp, c: '#fff0b8', g: 0.6 });
    for (let i = 0; i < n; i++) { const a = FOOT + (i + 0.5) / n * TAU, w = i % 2, up = 0.5 - 0.5 * sin(a), L = (w ? 0.3 : 0.62) * lerp(0.72, 1.12, up) * (two && i % 4 === 0 ? 1.18 : 1); j.in(at(a, R + 0.05, Z - 0.06), () => { j.blade({ L, W: w ? 0.03 : 0.05, T: 0.03, prof: 'spear', ridge: 1.4, s: w ? S.paleGold : S.gold, n: 7, k: 7 }); if (!w) j.in(M().t(0, L * 0.12, 0.035), () => j.blade({ L: L * 0.6, W: 0.013, T: 0.01, prof: 'spear', s: S.lamp, c: '#fffbe0', g: 0.65, n: 5, k: 5 })); }); }
    if (two) j.tube(arc(R + 0.3, 0, TAU, Z - 0.07), { closed: true, r: 0.012, n: 90, k: 6, s: S.gold });
  },
  // two thorned runners wind round each other, the poison hangs in drops
  poison: (j, two) => {
    const m = two ? 3 : 2, vine = (p, t) => { const a = FOOT + lerp(-2.12, 2.12, t), q = t * TAU * 5 + p, w = 0.085 * (0.5 + 0.5 * sin(PI * t)); return [(R + w * cos(q)) * cos(a), (R + w * cos(q)) * sin(a), Z + w * sin(q)]; }; for (let i = 0; i < m; i++) j.tube((t) => vine(i / m * TAU, t), { r: (t) => 0.036 * (0.3 + 0.7 * Math.pow(sin(PI * lerp(0.03, 0.97, t)), 0.6)), n: 84, k: 7, s: i ? S.horn : S.enamel, c: i ? '#4a2f52' : '#3f7a24' });
    row(j, 6, { a: [0.36, 2.02], L: [0.3, 0.74], lean: [0.1, 0.3], z: Z }, (L) => j.blade({ L, W: L * 0.12, T: L * 0.09, prof: 'thorn', sweep: 1.35, sweepP: 1.3, s: S.enamel, c: ['#2a1a34', '#6a3a7a', '#c8ff4a'], n: 11, k: 7 })); row(j, 6, { a: [0.5, 1.9], L: [0.18, 0.36], lean: [0.9, 1.2], z: Z - 0.05 }, (L) => j.blade({ L, W: L * 0.15, T: L * 0.1, prof: 'thorn', sweep: -1.1, s: S.horn, c: ['#3a2440', '#b89ac0'], n: 8, k: 6 }));
    row(j, 4, { a: [0.62, 1.86], L: [0.075, 0.11], lean: [0, 0], z: Z + 0.05, r: R + 0.13 }, (L, k, i, s) => { j.ball([L * 0.7, L, L * 0.7], { s: S.gem, c: '#b8ff3a', g: 0.5, n: 8, k: 11 }); j.bead([L * 0.2, L * 0.4, L * 0.6], L * 0.16, { s: S.lamp, c: '#ffffff', g: 0.6, n: 4, k: 6 }); });
    if (two) row(j, 5, { a: [0.55, 2.1], L: [0.42, 0.95], lean: [-0.12, 0.05], z: Z - 0.1 }, (L) => j.blade({ L, W: L * 0.085, T: L * 0.07, prof: 'thorn', sweep: 1.5, sweepP: 1.3, s: S.horn, c: ['#1f1426', '#5a3a66'], n: 10, k: 6 }));
  },
};
/** Puts the second cut round a finished stage 3 design. */
export function secondCut(j, id, cls) {
  const key = WREATH[cls] ? cls : 'light', [c, d] = HUE[key], two = /L2$/.test(id), H = METAL[key], Q = j.q; WREATH[key](j, two);
  // the seals: a dark disc in a rim of the class metal, the relic lies in it as large as it can
  for (const [n, a, q] of [[0, 0, 0.19], [1, -1.08, 0.158], [2, 1.08, 0.158]]) j.in(at(FOOT + a, R + (n ? 0.05 : 0.06), Z + 0.2).rz(PI - a), () => {
    j.in(M().rx(PI / 2), () => { j.lathe([[0.0001, -0.035], [q * 1.02, -0.035], [q * 1.12, -0.01], [q * 1.12, 0.028], [q * 0.98, 0.036], [q * 0.94, 0.012]], { s: H, n: 26 }); j.lathe([[q * 0.95, 0.01], [0.0001, 0.004]], { s: S.onyx, c: mix(c, '#0c0a14', 0.86), n: 20 }); }); j.tube(arc(q * 1.05, 0, TAU, 0.036), { closed: true, r: 0.007, n: 30, k: 5, s: S.lamp, c: d, g: 0.45 });
    j.q = Q * 0.5; try { j.in(M().t(0, 0, 0.055).rx(0.25).s(q * 3.0), () => RELICS[`${id}_r${n + 1}`]?.(j)); } finally { j.q = Q; } j.flare([0, 0, 0.08], q * 1.9, { c, g: 0.2 });
  });
  // three sparks, one for each relic, wander round the wreath for ever
  j.spin([0, 0, 1], 0.24, [0, 0, 0], () => { for (let i = 0; i < 3; i++) { const a = i / 3 * TAU; j.flare([1.34 * cos(a), 1.34 * sin(a), 0.06], 0.17, { c: d, g: 0.85 }); for (let q = 1; q < 6; q++) j.flare([1.34 * cos(a - q * 0.075), 1.34 * sin(a - q * 0.075), 0.05], 0.11 - q * 0.015, { c, g: 0.5 - q * 0.07 }); } });
  j.flare([0, -0.1, -0.35], 1.9, { c, g: 0.14 });
}
/** The light round a ring that is ready to change: it breathes, and small sparks circle it. */
export function readyGlow(j, c) {
  const d = mix(c, '#fff4d0', 0.55); j.halo(1.02, 0.36, { c, g: 0.4, z: -0.12, n: 72 }); j.halo(1.02, 0.12, { c: d, g: 0.75, z: -0.1, n: 72 }); j.flare([0, 0, -0.3], 1.55, { c, g: 0.2 });
  j.spin([0, 0, 1], 0.7, [0, 0, 0], () => { for (let i = 0; i < 7; i++) { const a = i / 7 * TAU, r = 1.16 + 0.07 * (i % 2); j.flare([r * cos(a), r * sin(a), 0.05], 0.12 + 0.05 * (i % 3), { c: d, g: 0.9 }); } });
}
