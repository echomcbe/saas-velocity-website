// Candlemine: wax that lets light through. Every body of wax is painted from the flames inside it: pale and hot beside them, honey further off, dark amber where the wall is thick.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise, floor } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import * as D from '../kit/deco_b.js';

const hex = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }, f3 = (l, m, h) => [hex(l), hex(m), hex(h)];
/** The family of waxes: thick, middle, beside the flame. Four warm ones, one cool one, and the wax of candles that went out. */
export const FAM = { cream: f3('#683824', '#c48e52', '#e6c27e'), honey: f3('#66300f', '#d9902c', '#fcc862'), amber: f3('#46190a', '#b6541c', '#f29c48'), rose: f3('#522028', '#b25a50', '#dc9880'), bay: f3('#213c44', '#5f8a80', '#e6dca4'), dead: f3('#4e4650', '#8a7f86', '#b9aca8') };
export const wax = (o = {}) => S('snow', '#e9e9e9', { scale: .55, jit: 0, glow: 'neon', power: o.power ?? .4, ph: 10, ...o });
export const WX = wax(), DIM = wax({ power: .22 }), COLD = S('snow', '#e9e9e9', { scale: .55, jit: .03 }), WET = S('shell', '#efefef', { scale: 1.4, jit: 0, glow: 'neon', power: .8, ph: 10 });
const lum = (t) => { t = clamp(t); return t; };
/** Everything drawn in fn (only wax!) takes its colour from the family and from the lights [[x, y, z, reach, strength], ...] of this frame. o.base: light everywhere, o.foot: how dark the lowest metre gets */
export function lit(B, fam, lights, fn, o = {}) {
  const F = typeof fam === 'string' ? FAM[fam] : fam, sc = B.mv ? 1 : B.scale(), L = lights.map((l) => { const p = B.world(l[0], l[1], l[2]); return [p[0], p[1], p[2], l[3] * sc, l[4] ?? 1]; }), y0 = B.world(0, o.y0 || 0, 0)[1], base = o.base ?? .16, ft = o.foot ?? .3;
  return D.paint(B, (c, x, y, z) => { const q = c[0] / 233; let t = base; for (const l of L) { const d = hypot(x - l[0], (y - l[1]) * (o.ys || .8), z - l[2]) / l[3]; if (d < 1) t += l[4] * (1 - d) * (1 - d); } t *= 1 + .22 * noise(x * .7 + z * .5, y * .55 + z * .3) + .16 * noise(x * 2.3 + z * 2.1, y * .22); if (ft) t *= 1 - ft * clamp(1 - (y - y0) / 1.2); t = lum(t); const a = t < .5 ? 0 : 1, k = t < .5 ? t * 2 : t * 2 - 1; for (let i = 0; i < 3; i++) c[i] = lerp(F[a][i], F[a + 1][i], k) * q; }, fn);
}
/** A run of wax down a wall: thin, with a heavy drop at its end. at(t) -> [x, y, z] on the wall, t 0 top 1 end */
export const run = (B, s, at, r = .12, n = 6, seg = 5) => {  const Q = []; for (let i = 0; i <= n; i++) Q.push(at(i / n)); B.tube(s, Q, (t) => r * (t < .1 ? .75 : t > .97 ? .35 : .62 + .5 * Math.pow(t, 5) + .1 * sin(t * 9 + r * 50)), seg); };
/** Radius of a turned body with bumps: outline(a, t) of o.prof ([[t, k], ...]) times r. */
export const profile = (p) => (t) => { let i = 1; while (i < p.length - 1 && t > p[i][0]) i++; const a = p[i - 1], b = p[i], k = clamp((t - a[0]) / ((b[0] - a[0]) || 1)); return lerp(a[1], b[1], k * k * (3 - 2 * k)); };
const STRAIGHT = profile([[0, 1.2], [.06, 1.07], [.2, 1], [.86, .97], [.95, 1.04], [1, .98]]);
/** The body of a candle, door towards +z. o: seed, prof, rim (how ragged the top is), drips (how many), dl (how long, 0..1), nu, nv, flute(a, t), oval, sink. Returns { R(a, y), top(a) } */
export function shaft(B, r, h, o = {}) {
  const sd = o.seed || 0, pf = o.prof || STRAIGHT, rim = o.rim ?? .05, s = o.s || WX, big = r > 1.2, nu = o.nu || (big ? 28 : 11), nv = o.nv || (big ? max(8, min(18, round(h * 1.05))) : 4), ox = o.oval || 1;
  const off = o.lean ? (y) => { const t = clamp(y / h); return [o.lean[0] * t * t, o.lean[1] * t * t]; } : () => [0, 0], wob = (a, t) => 1 + .035 * noise(sin(a) * 1.7 + sd, cos(a) * 1.7 + t * 2.4), top = (a) => h * (1 + rim * noise(sin(a) * 1.6 + sd * 3, cos(a) * 1.6 + 5)), R = (a, y) => { const t = clamp(y / h); return r * pf(t) * wob(a, t) * (o.flute ? o.flute(a, t) : 1); };
  B.surf(s, nu, nv, (u, v) => { const a = u * TAU, y = top(a) * v - (o.sink ?? .3) * (1 - v), q = R(a, y), e = off(y); return [sin(a) * q * ox + e[0], y, cos(a) * q + e[1]]; }, { wrap: true, su: r * 6.3, sv: h, tint: (u, v) => .93 + .09 * v });
  const n = o.drips ?? round(5 + r * 2.4); B.detail(big ? 0 : 1, () => { for (let i = 0; i < n; i++) { const a = (i + .5 * noise(i * 1.7, sd)) / n * TAU + sd; const da = Math.atan2(sin(a), cos(a)); let l = (o.dl ?? .42) * h * (.35 + .95 * ((i * .618 + sd * .37) % 1)); if (o.door !== 0 && abs(da) * r < 1.4) l = min(l, h - 3.7); if (l < .25) continue; const w = min(.24, .05 + r * .045) * (.7 + .6 * ((i * .381 + sd) % 1)); run(B, s, (t) => { const y = top(a) - .02 - l * t, b = a + .035 * sin(t * 5 + i) / max(1, r * .4), q = R(b, y) + w * .35, e = off(y); return [sin(b) * q * ox + e[0], y, cos(b) * q + e[1]]; }, w, big ? 6 : 4, big ? 6 : 5); } });
  return { R, top, h, r, off, ox };
}
/** The hollow at the top: a lake of molten wax with a wick and a flame. */
export const HOT = S('plaster', '#f7b24a', { scale: .2, jit: 0, glow: 'pulse', power: .62 }), WICK = S('bark', '#2c211e', { scale: .3 });
export function pool(B, b, o = {}) {
  const { r, h } = b, k = o.k ?? .84, dp = o.deep ?? min(.7, r * .22), n = r > 1.2 ? 30 : 12, s = o.s || WX; B.surf(s, n, 3, (u, v) => { const a = u * TAU, y = b.top(a), q = lerp(b.R(a, h), b.r * k * .9, v); return [sin(a) * q, y - dp * v * v + .05 * sin(v * PI), cos(a) * q]; }, { wrap: true, su: r * 6, sv: 1 }); return { y: h - dp, r: r * k };
}
/** Molten wax: its own light, brighter towards the wick. */
export const lake = (B, r, y, o = {}) => B.surf(o.s || HOT, 24, 3, (u, v) => { const a = u * TAU, q = r * v * 1.02; return [sin(a) * q, y + .02 * sin(a * 3) * v, cos(a) * q]; }, { wrap: true, flip: true, nrm: () => [0, 1, 0], tint: (u, v) => 1.02 - .34 * v * v });
/** Crossed flames, day and night, without firewood. */
export function fire(B, x, y, z, s, c = '#ffb24e') { const f = W.FX(4, c, 1); for (let i = 0; i < 2; i++) { B.use({ ...f, ph: 60 * i + 20 }); const k = B.k, h = s * 2.3 * (1 - i * .3); for (const [a, j] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { const n = B.v(x, y, z, 0, 0, 1, a * .5 + .5, j); k.N[n * 4] = a * 127; k.N[n * 4 + 1] = j * 127; k.N[n * 4 + 2] = 0; k.T[n * 4 + 3] = max(1, min(255, 8 * h)); k.U[n * 2] = a * .5 + .5; k.U[n * 2 + 1] = j; } const n = k.n - 4; k.tri(n, n + 1, n + 2); k.tri(n, n + 2, n + 3); } B.ball(CORE, x, y - s * .05, z, s * .2, 7, { sy: 2.6 }); }
const CORE = S('plaster', '#ffe9b0', { glow: 'neon', power: 2.6, jit: 0, ph: 10 });
export function flame(B, x, y, z, s, o = {}) { B.tube(WICK, [[x, y - s * 1.1, z], [x + .02 * s, y - s * .4, z], [x + .22 * s, y + .12 * s, z + .1 * s]], .1 * s + .008, 5); fire(B, x + .16 * s, y - .02 * s, z + .06 * s, s * .8, o.c); if (o.lamp !== 0) B.lamp(x, y + s * 1.2, z, o.l || '#ffb45a', o.r || 5 + s * 9, o.p || 1.15, 1); }
/** A small candle to stand anywhere. */
export function candle(B, x, y, z, r, h, fam = 'cream', o = {}) { B.detail(r < .5 ? 1 : 0, () => B.at(x, y, z, o.yaw || 0, () => { let b; lit(B, fam, [[0, h, 0, max(h * .9, .5), 1.1]], () => { b = shaft(B, r, h, { door: 0, seed: o.seed ?? x * 3.1 + z, drips: o.drips ?? 5, sink: .02, ...o }); pool(B, b, { deep: r * .3 }); }, { base: .2, foot: .1 }); if (o.fire !== 0) flame(B, 0, h - r * .1, 0, o.f || .1 + r * .5, { lamp: o.lamp, r: o.reach, p: o.p }); if (o.solid) B.post(0, 0, r * 1.1, h); })); return h; }

// ---- windows: a collar of wax standing out of the wall, light behind it, somebody's things in front of the light ------------
const GLOW = S('snow', '#f6c46a', { scale: .4, jit: .02, glow: 'neon', power: .72, ph: 10 }), SHADE = S('plaster', '#5a2c18', { jit: 0, glow: 'neon', power: .3, ph: 10 });
const ring = (n, f) => Array.from({ length: n }, (_, i) => f(TAU * i / n)), OUT = {
  round: (w, h) => ring(14, (a) => [sin(a) * w / 2, h / 2 - cos(a) * h / 2]), hex: (w, h) => ring(6, (a) => [sin(a) * w / 2 * 1.08, h / 2 - cos(a) * h / 2]), slit: (w, h) => ring(12, (a) => [sin(a) * w / 2, clamp(h / 2 - cos(a) * w / 2 - Math.sign(cos(a)) * (h - w) / 2, 0, h)]),
  arch: (w, h) => [[-w / 2, 0], [w / 2, 0], ...Array.from({ length: 8 }, (_, i) => { const a = PI * i / 7; return [cos(a) * w / 2, h - w / 2 + sin(a) * w / 2]; })], drop: (w, h) => ring(14, (a) => [sin(a) * w / 2 * (1 - .55 * Math.pow((1 - cos(a)) / 2, 2.2)), h / 2 - cos(a) * h / 2]), box: (w, h) => [[-w / 2, 0], [w / 2, 0], [w / 2, h], [-w / 2, h]] };
/** Window at the origin, wall at z 0 facing +z, sill at y 0. kind: round hex slit arch drop box. o: lip (surface; else drawn inside lit()), bars, deco, g */
export function win(B, K, kind, w, h, o = {}) { B.detail(1, () => winNear(B, K, kind, w, h, o)); }
function winNear(B, K, kind, w, h, o) {
  const Q = (OUT[kind] || OUT.arch)(w, h), n = Q.length, dp = o.dp ?? .2, cx = 0, cy = h * .46, s = o.lip; const pane = (sc, z, c0, c1) => { B.use(o.g || GLOW); const k = B.k, C = [B.cr, B.cg, B.cb], set = (t) => { B.cr = min(255, C[0] * t); B.cg = min(255, C[1] * lerp(.72, 1, t)* t); B.cb = min(255, C[2] * lerp(.45, 1, t) * t); }; set(c0); const m = B.v(cx, cy, z, 0, 0, 1, 0, 0); set(c1); const e = Q.map((p) => B.v(p[0] * sc, cy + (p[1] - cy) * sc, z, 0, 0, 1, p[0], p[1])); for (let i = 0; i < n; i++) B.tri(m, e[i], e[(i + 1) % n]); void k; }; pane(1, .03, 1.1, .74);
  const lip = o.frame || .12, S0 = s || K.trim; B.tube(S0, Q.map((p) => [p[0] * (1 + lip / w), cy + (p[1] - cy) * (1 + lip / h), dp * .55]), lip, 5, { closed: true, flat: 1.5 });
  B.detail(1, () => { const bars = o.bars ?? 1, d = o.bar || SHADE; if (bars === 1) { B.box(d, 0, .02, .07, .045, h - .04, .04); B.box(d, 0, h * .55, .07, w * .94, .045, .04); } else if (bars === 2) for (const x of [-.22, .22]) B.box(d, x * w, .06 * h, .07, .04, h * .86, .04); else if (bars === 3) for (let i = 0; i < 3; i++) B.beam(d, [0, h / 2, .07], [sin(i * TAU / 3 + .5) * w * .47, h / 2 - cos(i * TAU / 3 + .5) * h * .47, .07], .04);
    const t = o.deco; if (t === 'pot') { B.lathe(d, w * .16, 0, .1, [[.05, 0], [.09, .02], [.1, .12], [.07, .15]], 7); for (let i = 0; i < 4; i++) B.beam(d, [w * .16, .13, .1], [w * .16 + sin(i * 1.9) * .11, .3 + .03 * i, .1], .018); } else if (t === 'cat') { B.ball(d, -w * .15, 0, .1, .1, 8, { sy: 1.3 }); B.ball(d, -w * .15, .2, .11, .065, 7); for (const q of [-1, 1]) B.slab(d, [[-w * .15 + q * .055 - .03, .29], [-w * .15 + q * .055 + .03, .29], [-w * .15 + q * .06, .37]], .02); } else if (t === 'jars') for (let i = 0; i < 3; i++) B.cyl(d, (i - 1) * w * .24, 0, .1, .05, .05, .12 + .05 * (i % 2), 7); else if (t === 'curtain') for (const q of [-1, 1]) B.surf(K.cloth, 4, 3, (u, v) => [q * w * (.5 - .26 * u * (1 - .6 * sin(v * PI * .9))), h * (.96 - .9 * v), .085 + .02 * sin(u * 9)], { both: true, su: .4, sv: 1 }); else if (t === 'head') { B.ball(d, w * .12, h * .2, .06, .13, 9); B.surf(d, 6, 2, (u, v) => { const a = PI * u; return [w * .12 + cos(a) * .24 * (1 - v * .4), sin(a) * .2 * (1 - v) + .02, .08]; }, { both: true }); }
    if (o.sill) B.box(o.sill === 1 ? K.wood : o.sill, 0, -.12, dp * .6 + .08, w + .34, .08, .34, { bev: .02 });
    if (o.shut) for (const q of [-1, 1]) B.at(q * (w / 2 + .1), 0, .1, q * -.35, () => { B.box(o.shut, q * w * .26, 0, 0, w * .5, h * .94, .05, { bev: .02 }); for (const y of [.2, .7]) B.box(K.metal, q * w * .26, h * y, .03, w * .44, .05, .02); });
    if (o.box) { B.box(K.wood, 0, -.34, .3, w + .1, .2, .24, { top: 1.1, bev: .02 }); B.detail(2, () => { for (let i = 0; i < 6; i++) { const x = lerp(-w / 2, w / 2, (i + .5) / 6); B.beam(K.moss, [x, -.16, .3], [x + .03, .02 + .05 * (i % 3), .33], .02); B.ball(i % 2 ? K.bud : K.bud2, x + .03, .02 + .05 * (i % 3), .33, .05, 6, { sy: .7 }); } }); } });
}
/** Porch of wax with a real door: call at the middle of a body whose front is at z = r. Makes the house enterable. */
export function porch(B, K, r, h, o = {}) {
  const z = r + (o.out ?? .3), w = o.w || 1.25, H = o.h || 3.2, dd = o.deep || max(1.1, r * .35), s = o.s || WX, a0 = Math.asin(min(.9, .98 / r)) + .1, fam = o.fam || 'cream', K2 = { ...K, wall: o.inner || K.inner, reveal: K.inner, trim: o.trim || K.trim };
  const line = (u, W2, H2, p) => { const a = PI * u; const c = cos(a), q = sin(a); return [W2 * Math.sign(c) * Math.pow(abs(c), .45), -.15 + (H2 + .15) * Math.pow(max(0, q), p)]; };
  P.behind(B, K2, () => B.at(0, 0, z, 0, () => P.doorBay(B, K2, 1.66, 2.76, { arch: 1, rise: .5, dh: 1.75, frame: .1, depth: .2, lamp: false, key: 0, leaf: o.leaf, ...o.door })), { poly: o.poly || Array.from({ length: 14 }, (_, i) => { const a = lerp(a0, TAU - a0, i / 13); return [sin(a) * r, cos(a) * r]; }), tall: h, round: o.poly ? 0 : 1, room: o.room });
  lit(B, fam, [[0, 2.1, z + .5, 2.6, .75], ...(o.lights || [])], () => { B.surf(s, 16, 2, (u, v) => { const p = line(u, w * (1.06 - .06 * v), H, .5); return [p[0], p[1], lerp(z - dd, z + .02, v)]; }, { su: 7, sv: dd, flip: true }); B.surf(s, 16, 4, (u, v) => { const k = v, a = line(u, lerp(w, .76, k), lerp(H, 2.58, k), lerp(.5, .36, k)); return [a[0], a[1], z + .02 + .17 * sin(PI * min(1, k * 1.15))]; }, { su: 6, sv: .6, flip: true });
    const n = o.drips ?? 5; for (let i = 0; i < n; i++) { const u = .2 + .6 * (i + .4) / n, p = line(u, w * .82, H * .96, .5), l = .25 + .35 * ((i * .618 + r) % 1), out = abs(p[0]) > .72 ? 1.6 : .55; run(B, s, (t) => [p[0], p[1] - l * out * t, z + .16 - .03 * t], .075, 4, 5); } }, { base: .2 });
  if (o.lamp !== 0) lampOf(B, K, o.lamp || 'jar', -w - .02, 2.05, z + .12);
}
/** Lamps for walls. */
export function lampOf(B, K, kind, x, y, z, o = {}) {
  B.at(x, y, z, o.yaw || 0, () => { const g = K.lampGlass; B.detail(1, () => { if (kind === 'jar') { B.tube(K.metal, [[0, .25, -.15], [0, .34, .1], [0, .28, .24]], .02, 5); B.lathe(g, 0, -.06, .24, [[.07, 0], [.11, .05], [.11, .2], [.06, .26]], 9); B.lathe(K.metal, 0, .2, .24, [[.07, 0], [.08, .03], [.03, .09]], 8); } else if (kind === 'tin') { B.box(K.metal, 0, -.1, .16, .24, .04, .24); B.lathe(K.metal, 0, .24, .16, [[.17, 0], [.05, .14], [.03, .2]], 8); B.box(K.metal, 0, -.1, .02, .2, .42, .03); B.cyl(g, 0, -.06, .16, .06, .055, .2, 8); } else if (kind === 'comb') { for (const [a, b] of [[0, 0], [-.13, .22], [.13, .22]]) B.at(a, b - .1, .1, 0, () => B.lathe(g, 0, -.08, 0, [[0, 0], [.12, 0], [.12, .1], [0, .12]], 6), 1, PI / 2); } else if (kind === 'horn') { B.tube(K.trim, [[0, -.2, -.05], [0, -.1, .15], [0, .1, .22]], (t) => .03 + .05 * t, 7); B.ball(g, 0, .08, .22, .085, 8, { sy: 1.4 }); } else { for (let i = 0; i < 3; i++) B.cyl(g, (i - 1) * .1, -.1, .12, .035, .03, .14 + .07 * (i % 2), 6); B.box(K.metal, 0, -.13, .1, .36, .03, .2, { bev: .01 }); } }); B.lamp(0, .1, .5, '#ffb45a', o.r || 5.5, .8, 1); });
}
