// The class finds: twelve small wonders that grow, fall or roll about in the homeland of their class and help a ring of that class to grow.
// Size of a trinket: round the origin, the ground is at y -0.2, front to +z. The game shows them about twice as big as a hand.
import { S, M, PI, TAU, sin, cos, lerp, clamp, arc, curve, spiral, mix } from './kit.js';
import { star, drop, hoop, line } from './parts.js';

const lamp = (c, g = 0.9) => ({ s: S.lamp, c, g: g * 0.5 }), G0 = -0.2;
/** n things in a circle round the upright axis, each leaning outwards by `tilt` */
const round = (j, n, r, tilt, fn, ph = 0) => { for (let i = 0; i < n; i++) j.in(M().ry((i + ph) / n * TAU).t(0, 0, r).rx(tilt), () => fn(i)); };
const glow = (j, c, size, y = 0, z = 0) => { j.flare([0, y, z], size, { c, g: 0.2 }); };

export const FINDS = {
  // Coal petals that opened because the stone was warm. The fire sits in the heart and runs along every edge.
  g_fire: (j) => {
    j.in(M().t(0, G0 + 0.005, 0), () => j.boulder([0.17, 0.06, 0.15], { s: S.basalt, c: '#2a2022', lod: 2, cuts: 9 }));
    const petal = (L, W, k) => { j.blade({ L, W, T: 0.022, prof: 'petal', bend: -0.55 * k, curl: 0.5, s: S.basalt, c: ['#3a2326', '#241a1e'], g: 0.35, n: 9, k: 8 }); j.tube(curve([[-W * 0.55, L * 0.3, 0.02], [-W * 0.62, L * 0.66, 0.012 - 0.05 * k], [0, L * 0.985, -0.09 * k], [W * 0.62, L * 0.66, 0.012 - 0.05 * k], [W * 0.55, L * 0.3, 0.02]]), { r: 0.0052, n: 18, k: 5, ...lamp('#ff8a2a', 1) }); };
    j.in(M().t(0, G0 + 0.05, 0), () => { round(j, 7, 0.035, 1.02, () => petal(0.2, 0.062, 1)); round(j, 6, 0.028, 0.62, () => petal(0.19, 0.052, 0.7), 0.5); round(j, 4, 0.016, 0.26, () => petal(0.15, 0.04, 0.4), 0.2);
      j.ball([0.045, 0.06, 0.045], { s: S.lava, c: '#ff7a1e', g: 1, n: 8, k: 12 }); for (let i = 0; i < 7; i++) j.tube(curve([[0, 0.04, 0], [0.03 * cos(i * 0.9), 0.1, 0.03 * sin(i * 0.9)], [0.05 * cos(i * 0.9), 0.15 + 0.02 * (i % 3), 0.05 * sin(i * 0.9)]]), { r: 0.0035, n: 6, k: 4, ...lamp('#ffb04a', 1) }).bead([0.05 * cos(i * 0.9), 0.155 + 0.02 * (i % 3), 0.05 * sin(i * 0.9)], 0.011, lamp('#ffe08a', 1)); });
    j.in(M().t(0, -0.08, 0), () => j.flame(0.2, 0.045, { c: '#ff9a3a' })); glow(j, '#ff7a2a', 0.34, -0.04);
  },
  // One small wave that ran ashore, curled up and stayed. A drop sleeps in the curl.
  g_water: (j) => {
    const f = (t) => { const a = lerp(-1.15, 4.0, t), r = lerp(0.215, 0.06, Math.pow(t, 0.8)); return [-0.02 + r * cos(a) * 1.05, -0.03 + r * sin(a), 0]; };
    j.sheet(34, 10, (u, v) => { const p = f(u), w = lerp(0.115, 0.05, u) * (1 - 0.3 * Math.pow(Math.abs(2 * v - 1), 3)), z = (v - 0.5) * 2 * w; return [p[0] + 0.02 * sin(v * PI) * (1 - u), p[1] + 0.012 * sin(u * 16 + v * 4) * (1 - u), z]; }, { s: S.water, c: (u, v) => mix(mix('#0f6f9a', '#36c6df', clamp(u * 1.5)), '#e9fdff', clamp((u - 0.62) * 2.6) + 0.25 * Math.pow(Math.abs(2 * v - 1), 4)), g: 0.16 });
    j.lathe([[0.0001, G0], [0.2, G0], [0.215, G0 + 0.012], [0.13, G0 + 0.03], [0.05, G0 + 0.034], [0.0001, G0 + 0.034]], { s: S.water, c: '#1f9cc0', n: 26 });
    for (let i = 0; i < 22; i++) { const t = 0.72 + (i / 21) * 0.28, p = f(t); j.bead([p[0] + j.rnd(-0.014, 0.014), p[1] + j.rnd(-0.012, 0.016), j.rnd(-0.065, 0.065)], j.rnd(0.008, 0.02), { s: i % 3 ? S.porcelain : S.glass, c: '#f4feff', n: 5, k: 7 }); }
    for (let i = 0; i < 14; i++) { const a = i / 14 * TAU; j.bead([0.2 * cos(a), G0 + 0.012, 0.2 * sin(a)], j.rnd(0.008, 0.018), { s: S.porcelain, c: '#f0fdff', n: 4, k: 6 }); }
    j.in(M().t(0.02, -0.045, 0.0), () => { drop(j, 0.034, { s: S.pearl, c: '#8fe4f6', g: 0.3, crease: 0, n: 14 }); }); glow(j, '#7fe6ff', 0.26, -0.02);
  },
  // Six branches of frost on a stem as thin as breath.
  g_ice: (j) => {
    j.tube(curve([[0.0, G0, 0], [-0.03, -0.12, 0.0], [0.0, 0.03, 0]]), { r: (t) => 0.011 - 0.004 * t, n: 10, k: 6, s: S.ice, c: '#c8f0ff' }); for (const [y, s, a] of [[-0.15, 1, 0.9], [-0.1, -1, 0.75]]) j.in(M().t(-0.015, y, 0).rz(-s * a).ry(0.4), () => { j.blade({ L: 0.13, W: 0.028, T: 0.008, prof: 'leaf', bend: 0.3, sweep: s * 0.4, s: S.frost, c: ['#ffffff', '#9fdcff'], n: 7, k: 6 }); });
    for (let i = 0; i < 5; i++) { const a = i * 1.35; j.in(M().t(0.05 * cos(a), G0, 0.05 * sin(a)).rz(-cos(a) * 0.5).rx(sin(a) * 0.5), () => j.shard(0.05 + 0.02 * (i % 2), 0.014, { s: S.ice, c: '#d8f6ff' })); }
    j.in(M().t(0, 0.055, 0.0).rx(-0.12), () => { const twig = (L, k) => { j.blade({ L, W: 0.014 * k + 0.004, T: 0.013 * k, prof: 'spear', ridge: 1.2, s: S.ice, c: ['#b4e2ff', '#5aaeea'], n: 5, k: 6 }); };
      for (let i = 0; i < 6; i++) j.in(M().rz(i / 6 * TAU), () => { twig(0.175, 1); for (const [y, l] of [[0.055, 0.055], [0.09, 0.06], [0.125, 0.036]]) for (const s of [-1, 1]) j.in(M().t(0, y, 0).rz(-s * 1.0), () => twig(l, 0.62)); });
      for (let i = 0; i < 6; i++) j.in(M().rz((i + 0.5) / 6 * TAU), () => j.blade({ L: 0.085, W: 0.03, T: 0.008, prof: 'petal', bend: 0.5, s: S.frost, c: ['#d4efff', '#6fbcf2'], n: 6, k: 6 }));
      j.in(M().t(0, 0, 0.018), () => j.gem(0.024, { cut: 'hex', c: '#9fdcff', g: 0.3 })); });
    j.flare([0, 0.06, -0.03], 0.24, { c: '#5fb4f4', g: 0.14 });
  },
  // An ordinary pebble, cracked open. Inside it is warm.
  g_earth: (j) => {
    const half = (a0, a1, tilt, px) => j.in(M().t(px, -0.17, 0).rz(tilt).t(-px, 0.17, 0), () => { const R = (p, q) => 1 + 0.05 * sin(q * 3 + p * 2) + 0.03 * sin(q * 7), jag = (p) => 0.05 * sin(p * 9) + 0.03 * sin(p * 23), pt = (p, q, k) => { const r = R(p, q) * k; return [r * 0.185 * sin(p) * cos(q), -0.035 - r * 0.16 * cos(p), r * 0.155 * sin(p) * sin(q)]; }, seam = (v, p) => lerp(a0 + jag(p), a1 - jag(p + 1), v);
      j.sheet(16, 14, (u, v) => { const p = 0.02 + u * (PI - 0.04); return pt(p, seam(v, p), 1); }, { s: S.granite, c: (u) => mix('#8f8478', '#b8aa98', u) }); j.sheet(14, 10, (u, v) => { const p = 0.02 + u * (PI - 0.04); return pt(p, seam(v, p), 0.78); }, { s: S.stone, c: '#a84a2c', g: 0.1 });
      for (const v of [0, 1]) j.sheet(14, 2, (u, w) => { const p = 0.02 + u * (PI - 0.04); return pt(p, seam(v, p), lerp(0.78, 1, w)); }, { s: S.stone, c: (u, w) => mix('#e0653a', '#7a5a48', w) }); });
    half(PI / 2 + 0.05, PI * 1.5 - 0.05, 0.34, -0.05); half(-PI / 2 + 0.05, PI / 2 - 0.05, -0.3, 0.05);
    const H = Array.from({ length: 34 }, (_, i) => { const t = i / 34 * TAU; return [0.0062 * 16 * sin(t) ** 3, 0.0062 * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))]; }); j.in(M().t(0, -0.015, 0.0), () => j.plate(H, { depth: 0.075, bevel: 0.034, ...lamp('#ff4a2e', 0.95) }));
    for (let i = 0; i < 6; i++) { const a = i * 1.1 + 0.3; j.in(M().t(0.21 * cos(a), G0 + 0.01, 0.17 * sin(a)), () => j.boulder(0.014 + 0.012 * (i % 3), { s: S.granite, c: '#a59a8c', lod: 1, cuts: 5 })); }
    glow(j, '#ff6a3a', 0.24, -0.02);
  },
  // A bud that has already started without the spring.
  g_leaf: (j) => {
    j.tube(curve([[0.05, G0, 0], [0.02, -0.14, 0.02], [0, -0.07, 0]]), { r: (t) => 0.014 + 0.006 * t, n: 9, k: 7, s: S.leaf, c: '#5a9a35' });
    for (const [a, l] of [[0.5, 0.2], [2.5, 0.17], [4.4, 0.19]]) j.in(M().t(0.03, -0.165, 0.01).ry(a).rx(1.0), () => j.blade({ L: l, W: 0.045, T: 0.01, prof: 'leaf', bend: -0.8, curl: 0.45, s: S.leaf, c: ['#3f8a30', '#9fd84a'], n: 9, k: 8 }));
    j.in(M().t(0, -0.07, 0), () => { j.lathe([[0, 0], [0.05, 0.015], [0.066, 0.07], [0.055, 0.14], [0.026, 0.2], [0.0001, 0.235]], { ...lamp('#a8ff4a', 1), n: 16 }); round(j, 5, 0.03, 0.42, () => j.blade({ L: 0.235, W: 0.052, T: 0.012, prof: 'leaf', bend: -0.78, curl: 0.7, s: S.leaf, c: ['#3f8a30', '#b8ec5a'], n: 10, k: 8 })); round(j, 5, 0.052, 0.72, () => j.blade({ L: 0.11, W: 0.03, T: 0.01, prof: 'leaf', bend: 0.7, curl: 0.4, s: S.leaf, c: ['#356f2c', '#7fc84a'], n: 7, k: 7 }), 0.5); });
    j.tube(spiral(0.085, 0.13, 0.055, 0.01, PI * 1.15, 1.5, (t) => 0.03 * t), { r: (t) => 0.0065 * (1 - 0.6 * t), n: 26, k: 5, s: S.leaf, c: '#9fe04a' }); for (const [x, y, z, r] of [[-0.09, 0.16, 0.03, 0.008], [0.03, 0.225, -0.02, 0.011], [-0.05, 0.24, 0.04, 0.007], [0.1, 0.05, 0.08, 0.008]]) j.bead([x, y, z], r, lamp('#d8ff7a', 1));
    glow(j, '#a8ff5a', 0.28, 0.05);
  },
  // A star with a thought in its head, and the thought going round it.
  g_magic: (j) => {
    j.in(M().t(0, -0.02, 0).rz(0.16).rx(-0.1), () => { const P = []; for (let i = 0; i < 60; i++) { const a = PI / 2 + i / 60 * TAU, k = 0.5 + 0.5 * cos((a - PI / 2) * 5), r = lerp(0.082, 0.168, Math.pow(k, 1.25)); P.push([r * cos(a), r * sin(a)]); } j.plate(P, { depth: 0.07, bevel: 0.032, s: S.gem, c: '#9450f0', g: 0.2 }); j.in(M().t(0, 0, 0.026), () => star(j, 0.125, { n: 5, h: 0.42, inner: 0.52, s: S.pearl, c: '#c79bff', g: 0.12 }));
      j.mirror(() => j.tube((t) => [0.04 + lerp(-0.02, 0.02, t), -0.004 - 0.012 * sin(t * PI), 0.082], { r: 0.0048, n: 8, k: 5, s: S.ink, c: '#3a1f6a' })); });
    j.spin([0.25, 1, 0.1], 0.5, [0, -0.02, 0], () => { j.in(M().t(0, -0.02, 0).rx(PI / 2 - 0.32).ry(0.12), () => { hoop(j, 0.205, 0.0045, { s: S.gold, n: 46, k: 5 }); j.halo(0.205, 0.022, { c: '#b88aff' }); for (const [a, r, c] of [[0.3, 0.021, '#ffd98a'], [2.6, 0.015, '#8fe0ff'], [4.4, 0.018, '#ff9ad0']]) j.in(M().t(0.205 * cos(a), 0.205 * sin(a), 0), () => j.ball(r, { s: S.gem, c, g: 0.4, n: 6, k: 9 })); }); });
    for (const [x, y, r] of [[0.105, 0.155, 0.012], [0.14, 0.195, 0.018], [0.19, 0.245, 0.027]]) j.bead([x, y, 0.02], r, { s: S.glass, c: '#f0e4ff', g: 0.3, n: 7, k: 10 });
    glow(j, '#a87aff', 0.32, -0.02, 0.05);
  },
  // Somebody tied a breeze into a bow. The two ends are still blowing.
  g_sky: (j) => {
    const rib = (f, w, c, n = 26) => j.sheet(n, 5, (u, v) => { const p = f(u), k = (v - 0.5) * 2 * w * (0.55 + 0.45 * sin(clamp(u * 1.1) * PI)); return [p[0], p[1] + k * 0.35, (p[2] || 0) + k]; }, { s: S.silk, c, f: 22, v: 10 }), C = (u, v) => mix(mix('#ffffff', '#a8d4ff', u), '#5f9cf0', 0.35 * Math.pow(Math.abs(2 * v - 1), 2));
    for (const s of [-1, 1]) { rib(curve([[0, 0.02, 0], [s * 0.09, 0.11, 0.02], [s * 0.2, 0.1, 0.0], [s * 0.21, 0.02, -0.02], [s * 0.1, -0.015, -0.01], [0, 0.0, 0]]), 0.045, C); rib(curve([[0, 0, 0], [s * 0.06, -0.07, 0.02], [s * 0.05, -0.13, -0.02], [s * 0.12, -0.17, 0.01], [s * 0.2, -0.155, 0.03]]), 0.036, C); j.tube(curve([[s * 0.12, -0.13, 0.05], [s * 0.2, -0.11, 0.04], [s * 0.26, -0.13, 0], [s * 0.245, -0.165, -0.02], [s * 0.21, -0.15, 0]]), { r: (t) => 0.005 * (1 - t * 0.6), n: 20, k: 5, s: S.porcelain, c: '#eaf6ff' }); }
    j.in(M().t(0, 0.008, 0.0), () => { j.ball([0.04, 0.046, 0.052], { s: S.silk, c: '#d8ecff', n: 9, k: 14 }); for (const y of [-0.016, 0, 0.016]) j.in(M().t(0, y, 0).rx(PI / 2).rz(y * 8), () => hoop(j, 0.045 - Math.abs(y) * 0.5, 0.006, { s: S.porcelain, c: '#ffffff', n: 18, k: 5 })); });
    j.spin([0, 1, 0], 1.3, [0, 0, 0], () => { for (const [r, y, a] of [[0.25, 0.06, 0], [0.28, -0.07, 2.4]]) j.tube((t) => { const q = a + t * 3.4; return [r * cos(q), y + 0.03 * sin(q * 2), r * sin(q)]; }, { r: (t) => 0.0055 * sin(t * PI) + 0.0005, n: 24, k: 5, s: S.porcelain, c: '#f4fbff' }); });
    glow(j, '#a8d8ff', 0.25, 0.01, 0.04);
  },
  // Lightning went into the sand and left its fist behind, with the storm still in it.
  g_electric: (j) => {
    j.lathe([[0.0001, G0], [0.16, G0], [0.12, G0 + 0.018], [0.06, G0 + 0.045], [0.0001, G0 + 0.05]], { s: S.stone, c: (u) => mix('#d9b67a', '#6a4a2a', u), n: 18 });
    for (let i = 0; i < 5; i++) { const a = i / 5 * TAU + 0.3, c = cos(a), s = sin(a), b = 0.02 * sin(i * 5); j.tube(curve([[0.05 * c, G0 + 0.02, 0.05 * s], [0.13 * c + b, -0.12, 0.13 * s - b], [0.145 * c - b, -0.03, 0.145 * s + b], [0.105 * c, 0.055, 0.105 * s], [0.08 * c + b, 0.075 + 0.02 * (i % 2), 0.08 * s]]), { r: (t) => 0.019 * (1 - 0.62 * t) * (1 + 0.16 * sin(t * 37 + i)), n: 26, k: 7, s: S.granite, c: ['#8a6a3c', '#d8b878'] }); j.in(M().t(0.142 * c, -0.05, 0.142 * s).ry(-a).rz(-0.9), () => j.tube(line([0, 0, 0], [0.004, 0.055, 0]), { r: (t) => 0.01 * (1 - t) + 0.001, n: 4, k: 5, s: S.granite, c: '#c8a868' })); }
    j.in(M().t(0, -0.03, 0), () => { j.ball(0.102, { s: S.glass, c: '#ffd85a', g: 0.06, n: 16, k: 24 }); j.ball(0.03, { ...lamp('#fff6c0', 1), n: 7, k: 10 }); for (let i = 0; i < 9; i++) { const y = 1 - (i + 0.5) / 9 * 2, q = Math.sqrt(1 - y * y), a = i * 2.4, d = [q * cos(a), y, q * sin(a)]; j.bolt(line([d[0] * 0.02, d[1] * 0.02, d[2] * 0.02], [d[0] * 0.097, d[1] * 0.097, d[2] * 0.097]), { n: 5, amp: 0.016, r: 0.0042, c: '#fff0a0' }); } });
    glow(j, '#ffe04a', 0.32, -0.03, 0.06);
  },
  // Three bells of dew on one bent stem. The clappers are drops.
  g_fairy: (j) => {
    const st = curve([[-0.07, G0, 0], [-0.085, -0.04, 0.0], [-0.03, 0.14, 0.0], [0.07, 0.17, 0.01], [0.13, 0.12, 0.02]]); j.tube(st, { r: (t) => 0.012 * (1 - 0.5 * t), n: 20, k: 6, s: S.leaf, c: ['#4f9a4a', '#a8dc8a'] }); for (const [a, l, w] of [[0.9, 0.24, 0.05], [-0.5, 0.18, 0.042]]) j.in(M().t(-0.07, G0 + 0.01, 0).rz(-a * 0.55).ry(a), () => j.blade({ L: l, W: w, T: 0.01, prof: 'leaf', bend: 0.55, curl: 0.6, s: S.leaf, c: ['#3f8a48', '#9fdc84'], n: 9, k: 8 }));
    const bell = (t, k, z, c) => { const p = st(t); j.tube(curve([p, [p[0] + 0.02 * k, p[1] - 0.004, p[2] + z * 0.5], [p[0] + 0.022 * k, p[1] - 0.035 * k, p[2] + z]]), { r: 0.004, n: 7, k: 5, s: S.leaf, c: '#a8dc8a' }); j.in(M().t(p[0] + 0.022 * k, p[1] - 0.03 * k, p[2] + z).rz(0.12).s(k), () => { j.lathe([[0.002, 0.0], [0.032, -0.012], [0.05, -0.05], [0.054, -0.09], [0.076, -0.125], [0.072, -0.127], [0.046, -0.092], [0.04, -0.05], [0.0001, -0.02]], { s: S.petal, c: (u) => mix('#fff4fa', c, clamp(u * 1.5)), n: 22 }); for (let i = 0; i < 6; i++) j.in(M().ry(i / 6 * TAU).t(0, -0.118, 0.066).rx(PI * 0.72), () => j.blade({ L: 0.034, W: 0.024, T: 0.005, prof: 'round', bend: -0.6, s: S.petal, c: ['#ffd0e6', c], n: 5, k: 6 })); j.tube(line([0, -0.03, 0], [0, -0.115, 0]), { r: 0.003, n: 2, k: 4, s: S.gold }); j.in(M().t(0, -0.14, 0), () => drop(j, 0.021, { s: S.water, c: '#f0ffff', g: 0.75, crease: 0, n: 12 })); }); };
    bell(1, 1.1, 0.02, '#ff8fc4'); bell(0.72, 0.86, 0.055, '#ffa8d4'); bell(0.5, 0.68, -0.03, '#ffc0e0'); for (const [x, y, z] of [[0.02, 0.235, 0.04], [0.17, 0.2, 0.0], [-0.1, 0.12, 0.05], [0.2, 0.03, 0.05]]) j.in(M().t(x, y, z), () => star(j, 0.014, { n: 4, ...lamp('#fff0f8', 1) }));
    glow(j, '#ffb0dc', 0.27, 0.0, 0.05);
  },
  // A bit of evening that stayed behind, folded up like a cat.
  g_dark: (j) => {
    j.in(M().t(0, -0.075, 0), () => { j.grid(26, 26, (u, v) => { const p = u * PI, q = v * TAU, up = -cos(p), tip = Math.pow(clamp((up - 0.25) / 0.75), 1.5), r = 0.135 * Math.pow(sin(p), 0.9) * (1 - 0.42 * tip); return [r * cos(q) + 0.085 * tip * tip, 0.118 * up + 0.125 * tip - 0.05 * tip * tip * tip, r * sin(q)]; }, { s: S.night, c: (u) => mix('#3a2f86', '#141034', clamp(u * 1.4)), g: 1, wrapV: true, flip: true });
      j.tube(arc(0.137, -2.5, -0.65, 0.0), { r: (t) => 0.0075 * sin(t * PI) + 0.001, n: 20, k: 6, ...lamp('#8f86ff', 0.7) }); j.mirror(() => j.tube((t) => [0.045 + lerp(-0.021, 0.021, t), 0.012 - 0.013 * sin(t * PI), 0.127 - 0.01 * t], { r: 0.0046, n: 8, k: 5, ...lamp('#cfc8ff', 0.9) })); });
    j.in(M().t(0.112, 0.085, 0.02).rz(-0.5), () => j.plate(Array.from({ length: 30 }, (_, i) => { if (i < 16) { const a = lerp(0.9, TAU - 0.9, i / 15); return [0.034 * cos(a), 0.034 * sin(a)]; } const a = lerp(TAU - 1.35, 1.35, (i - 16) / 13); return [0.0145 + 0.027 * cos(a), 0.027 * sin(a)]; }), { depth: 0.011, bevel: 0.003, s: S.silver, c: '#f0f2ff' }));
    j.lathe([[0.0001, G0], [0.2, G0], [0.14, G0 + 0.012], [0.0001, G0 + 0.02]], { s: S.night, c: '#1a1540', g: 0.7, n: 24 }); j.spin([0, 1, 0], 0.35, [0, 0, 0], () => { for (let i = 0; i < 7; i++) { const a = i * 0.9 + 0.2, r = 0.17 + 0.03 * (i % 3); j.in(M().t(r * cos(a), -0.12 + 0.05 * i * 0.8, r * sin(a)).ry(-a + PI / 2), () => star(j, 0.012 + 0.006 * (i % 2), { n: 4, ...lamp('#d8d4ff', 1) })); } });
    glow(j, '#7a6cff', 0.3, -0.05, 0.03);
  },
  // The first light of a good day, caught in the moment when it lands.
  g_light: (j) => {
    j.lathe([[0.0001, G0], [0.2, G0], [0.205, G0 + 0.012], [0.15, G0 + 0.02], [0.13, G0 + 0.034], [0.1, G0 + 0.03], [0.0001, G0 + 0.03]], { s: S.gem, c: '#f59a1a', g: 0.2, n: 28 });
    for (let i = 0; i < 9; i++) j.in(M().ry(i / 9 * TAU).t(0, G0 + 0.02, 0.105).rx(0.42), () => { j.blade({ L: 0.095 + 0.03 * (i % 2), W: 0.036, T: 0.02, prof: (u) => Math.pow(1 - u, 0.8) * (0.7 + 0.3 * u), bend: -0.2, s: S.gem, c: ['#f59a1a', '#ffd97a'], g: 0.2, n: 7, k: 8 }); j.bead([0, 0.115 + 0.034 * (i % 2), 0.0], 0.0105 + 0.004 * (i % 2), { s: S.gem, c: '#fff0b0', g: 0.6, n: 6, k: 8 }); });
    j.in(M().t(0, 0.015, 0), () => { drop(j, 0.084, { s: S.gem, c: '#ffb020', g: 0.26, crease: 0, n: 22 }); j.ball(0.04, { ...lamp('#fff6d0', 1), n: 8, k: 12 }); j.spin([0, 0, 1], 0.12, [0, 0, 0], () => { for (let i = 0; i < 10; i++) j.in(M().rz(i / 10 * TAU).t(0, 0.09, -0.01), () => j.ray(i % 2 ? 0.12 : 0.18, 0.02, { c: '#ffd060', g: 0.45 })); }); });
    glow(j, '#ffd86a', 0.36, 0.02, 0.05);
  },
  // Green, bright and humming, and nobody will say what it ate.
  g_poison: (j) => {
    j.lathe([[0.0001, G0], [0.19, G0], [0.2, G0 + 0.014], [0.15, G0 + 0.03], [0.06, G0 + 0.05], [0.0001, G0 + 0.05]], { s: S.jelly, c: '#4a2f78', n: 24 }); for (const [x, z, r] of [[0.13, 0.08, 0.026], [-0.14, 0.05, 0.02], [0.02, 0.15, 0.031], [-0.09, -0.11, 0.024], [0.16, -0.05, 0.015]]) j.bead([x, G0 + 0.03, z], [r, r * 0.8, r], { s: S.jelly, c: '#8a4fd0', g: 0.15, n: 7, k: 10 });
    const cr = (x, z, h, r, lx, lz) => j.in(M().t(x, G0 + 0.03, z).rz(lx).rx(lz), () => j.shard(h, r, { sides: 6, s: S.gem, c: '#7fdc1a', g: 0.2, tip: 0.36 })); cr(0, 0, 0.33, 0.06, 0.06, 0.02); cr(0.07, 0.03, 0.22, 0.042, -0.42, 0.1); cr(-0.075, 0.02, 0.2, 0.04, 0.46, 0.12); cr(0.01, 0.075, 0.14, 0.034, 0.02, 0.5); cr(-0.02, -0.07, 0.19, 0.036, 0.1, -0.45);
    j.tube(curve([[0.06, G0 + 0.03, 0.09], [0.11, -0.1, 0.12], [0.05, -0.02, 0.09], [-0.04, 0.02, 0.055], [-0.05, 0.08, 0.02]]), { r: (t) => 0.0075 * (1 - 0.65 * t), n: 24, k: 6, s: S.leaf, c: '#6a3f9a' }); for (const [t, a] of [[0.35, 0.8], [0.6, -0.7]]) { const p = [lerp(0.1, 0.0, t), lerp(-0.12, 0.03, t), 0.1 - 0.05 * t]; j.in(M().t(...p).rz(a), () => j.blade({ L: 0.045, W: 0.018, T: 0.006, prof: 'heart', bend: 0.6, s: S.leaf, c: '#9a5fd8', n: 5, k: 6 })); }
    for (const [x, y, z, r] of [[0.06, 0.16, 0.05, 0.013], [-0.07, 0.11, 0.06, 0.009], [0.1, 0.05, 0.07, 0.01], [-0.02, 0.23, 0.02, 0.008]]) j.bead([x, y, z], r, { s: S.glass, c: '#d8ff8a', g: 0.4, n: 6, k: 8 });
    glow(j, '#a6ff3a', 0.3, -0.03, 0.05);
  },
};
