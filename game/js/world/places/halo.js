// The Halo. A ring 480 metres across stands upright in the middle of the world. Nobody built it (halo_horn.js). In twelve places something is missing, and a whole piece at the upper right;
// that one fell on Cinderhorn, and somebody built a forge inside it. What it is stands in MYTHICALS.md and nowhere in the game.
//   ring   the great ring itself, the stones round the plain, the avenues (has a far version that is seen from everywhere)
//   arena  the place under it (halo_floor.js, halo_gates.js; halo_bed.js: where the 168 rings lie). Every gate you light sends its own beam up to its own cut.
//   gate   the steps and the gate of light in the south
//   foot   Ringfoot, where the pilgrims camp
import { S } from './kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, floor, lerp, clamp, noise } from './kit/mesh.js';
import * as P from './kit/parts.js';
import * as N from './kit/nature.js';
import * as W from './kit/village.js';
import { CLASSES, PAL } from './kit/palette.js';
import { gy } from './arenas/stage.js';
import { great, flake, fallen, hoopOf } from './halo_horn.js';
import * as F from './halo_floor.js';
import { RAINBOW } from './halo_bed.js';
import { signs } from './halo_signs.js';
import { arcs, hanging } from './halo_wild.js';
import { gate as classGate } from './halo_gates.js';

export const HR = { z: -150, y: 188, r: 230, t: 34, d: 28 }; // middle of the ring (from the centre of the plain), its radius, how thick, how deep
const A0 = .42, A1 = 1.02, DEG = PI / 180; // the missing piece lies between these angles, measured from the top towards the east
/** Angle of the cut of class i. The foot is under the ground, so the cuts share what you can see. */
export const cutAt = (i) => [-133, -112, -91, -70, -49, -28, -7, 10, 70, 89, 108, 127][i] * DEG;
const pt = (a, r, z = 0) => [sin(a) * r, HR.y + cos(a) * r, HR.z + z];
/** Where the beam of class i arrives. */
export const cutPoint = (i) => pt(cutAt(i), HR.r + HR.t / 2 - 5);
const SAND = '#d8ccb0'; export const bodyS = S('ashlar', SAND, { scale: 5 }), band = S('relief', '#c4b490', { scale: 6 }), bandD = S('relief', '#b0a07c', { scale: 5 }), torn = S('rock', '#a89a80', { scale: 2.4 }), gold = S('gold', '#e8c068', { scale: 5 }), glowIn = S('relief', '#e8dcb0', { scale: 4, glow: 'pulse', power: 1.1 });
export const K = W.palette({ wall: S('cloth', '#e8dcc0'), trim: S('marble', '#e8e0cc'), stone: S('ashlar', '#b8ae98'), foot: S('ashlar', '#a49a84'), step: S('ashlar', '#d0c4a8'), beam: S('wood', '#8a6a48'), wood: S('plank', '#9a7850'), roof: S('cloth', '#e4d4ac'), ridge: S('wood', '#8a6a48'), door: S('plank', '#8a6a48'), metal: S('metal', '#8a8478'), cloth: S('cloth', '#e8dcc0'), cloth2: S('cloth', '#d0a04c'), leaf: S('leaves', '#8aa04c', { kind: 'leaf', jit: .14 }), flower: S('blossom', '#fff0d0', { kind: 'leaf', jit: .08 }), light: '#ffd890', lampGlass: W.LAMP('#fff0c0', 1.7), gold: S('gold', '#e8c068') });
const gy2 = (B, x, z) => (B.ground ? clamp(B.ground(x, z), -30, 30) : 0);

// cross-section of the piece at Cinderhorn (forge.js), walking round it: [radial -1..1, depth -1..1], and one surface for each side
export const X = [[-1, .72], [-.86, 1], [-.52, 1], [-.44, .86], [.2, .86], [.28, 1], [.8, 1], [1, .8], [1, .2], [1, -.2], [1, -.8], [.8, -1], [.28, -1], [.2, -.86], [-.44, -.86], [-.52, -1], [-.86, -1], [-1, -.72], [-1, -.25], [-1, .25], [-1, .72]], SF = [bodyS, bodyS, bodyS, band, bodyS, bodyS, bodyS, bandD, bandD, bandD, bodyS, bodyS, bodyS, band, bodyS, bodyS, bodyS, bandD, glowIn, bandD];
/** Splinters that never fell all the way. */
function splinters(B, far) { const n = far ? 5 : 9; for (let i = 0; i < n; i++) { const a = lerp(A0 + .06, A1 - .05, (i + .5) / n), k = 3.4 + (i * 7 % 5) * 1.7, p = pt(a, HR.r + ((i * 5) % 7 - 3) * 4.4, ((i * 3) % 5 - 2) * 4); B.mover(p[0], p[1], p[2], { type: 'float', speed: .16 + (i % 3) * .03, amp: 2.2, far: 20000 }, () => B.at(0, 0, 0, i, () => flake(B, k * 1.3, { q: i, w: k * .7, c: .95, n: far ? 8 : 22, m: far ? 5 : 10 }), 1, i * .7, i * .4)); } }
/** One thin sheet of light from every small gate up to its cut. Dark until the gate is lit. */
function beams(B) { for (let i = 0; i < 12; i++) { const a = TAU * (RAINBOW.indexOf(CLASSES[i]) + .5) / 12, p0 = [sin(a) * 84, 12, cos(a) * 84], p1 = cutPoint(i), d = V.sub(p1, p0), s = V.norm(V.cross(d, [0, 0, 1])), q = V.norm(V.cross(d, s)); for (const ax of [s, q]) { B.use(W.FX(6, PAL[i], 1.1)); const w = 3.4, w2 = 7, uv = [[0, 0], [1, 0], [1, 1], [0, 1]], pts = [V.add(p0, ax, -w), V.add(p0, ax, w), V.add(p1, ax, w2), V.add(p1, ax, -w2)], c = pts.map((p, k) => B.v(p[0], p[1], p[2], 0, 0, 1, uv[k][0], uv[k][1])); for (const j of c) B.k.T[j * 4 + 2] = i; B.tri(c[0], c[1], c[2]); B.tri(c[0], c[2], c[3]); } } }
/** Paving that lies on the hills as they are. */
export function slab(B, Q, w, s = S('paving', '#cfc4aa', { scale: 1.3 })) { const n = Q.length - 1; B.surf(s, 4, n * 2, (u, v) => { const k = v * n, i = min(n - 1, floor(k)), f = k - i, x = lerp(Q[i][0], Q[i + 1][0], f), z = lerp(Q[i][1], Q[i + 1][1], f), dx = Q[i + 1][0] - Q[i][0], dz = Q[i + 1][1] - Q[i][1], l = hypot(dx, dz), o = (u - .5) * w * (1 + .05 * noise(v * 60, u)), X = x - dz / l * o, Z = z + dx / l * o; return [X, gy2(B, X, Z) + .1, Z]; }, { both: true, su: w, sv: n * 9, nrm: () => [0, 1, 0] }); }

export const ring = { id: 'halo', seed: 301, finish: { cell: 6, ao: .6, chunk: 160 }, far(B) { great(B, true); splinters(B, true); beams(B); for (const x of [-1, 1]) B.lamp(x * 150, 120, HR.z + 30, '#ffe0a0', 140, .5); B.lamp(0, 400, HR.z + 24, '#ffe0a0', 140, .4); },
  build(B) {
    great(B, false); splinters(B, false); beams(B);
    // it stands in its own dent: rubble, moss, fallen flakes as big as houses. Some can be climbed.
    for (const q of [-1, 1]) { for (let i = 0; i < 16; i++) { const x = q * (92 + i * 6.4 + B.rr(-3, 3)), z = HR.z + (i % 2 ? 1 : -1) * B.rr(15, 30), s = B.rr(2, 6.5) * (i % 5 === 0 ? 1.5 : 1); if (i % 3) { const y = gy(B, x, z), h = B.rr(0, 99); B.at(x, y - s * .25, z, h, () => fallen(B, s * 1.1, { q: i + 20, w: s * .62, c: 1.25, th: s * .1, n: 16, m: 8 }), 1, .35 * sin(h * 3), .3 * sin(h * 5)); B.post(x, z, s * .92, s * .63, y + s * .1); } else B.at(x, gy(B, x, z) - s * .4, z, B.rr(0, 6), () => { fallen(B, s * 1.25, { q: i, w: s * .8, c: 1.15, th: s * .12 }); B.block(0, 0, s * 2, s * 1.3, s * .95); B.floor(0, 0, s * 1.7, s * .9, s * .95); }, 1, B.rr(-.1, .1), B.rr(-.12, .12)); } for (const [dx, dz, s, a, t] of [[-22, 27, 11, .5, .95], [30, -24, 14, 2.2, 1.1], [44, 20, 8.5, 1.2, .75]]) { const x = q * (128 + dx), z = HR.z + dz; B.at(x, gy(B, x, z) + s * .32, z, a + q, () => { fallen(B, s, { q: dx + q, w: s * .5, c: 1.1, th: s * .06 }); }, 1, 0, t); B.post(x, z, s * .34, s); }
      for (let k = q > 0 ? -3 : -2; k <= 2; k++) for (const z of [-7, 7]) B.post(q * (128 + k * 12), HR.z + z, 9, 60); B.detail(1, () => { for (let k = 0; k < 40; k++) { const x = q * B.rr(88, 176), z = HR.z + B.rr(-32, 32); N.tufts(B, K.leaf, x, z, 1.4, 1, .9, gy(B, x, z)); } }); }
    // forty-eight watchers on the hills, and doors for the roads
    for (let i = 0; i < 48; i++) { const a = TAU * i / 48, x = sin(a) * 470, z = cos(a) * 470, y = gy2(B, x, z), cls = CLASSES[floor(i / 4)]; if (i % 12 === 0) continue; const h = 11 + 5 * abs(sin(i * 2.7)), fall = i % 11 === 4; B.at(x, y, z, a + PI, () => B.at(0, fall ? 1 : 0, 0, 0, () => { B.box(bodyS, 0, -2, 0, 5.4, h + 2, 2.8, { bev: .4, top: .78 }); B.at(0, h * .6, 1.24, 0, () => P.emblem(B, W.SEAM(cls, '#a89c7c', { layer: 'plaster', gate: true, power: 2.4 }), 1.4, cls, .05), 1, -.1); if (!fall) B.block(0, 0, 5.4, 2.8, h); }, 1, fall ? -1.25 : B.rr(-.05, .05), B.rr(-.05, .05))); }
    for (const [x, z, yaw] of [[470, 0, -PI / 2], [-470, 0, PI / 2], [0, -470, 0]]) B.at(x, gy2(B, x, z), z, yaw, () => { for (const q of [-1, 1]) { B.box(bodyS, q * 9, -2, 0, 5.6, 19, 5, { bev: .5, top: .86 }); B.block(q * 9, 0, 5.6, 5, 17); for (const s of [-1, 1]) { P.lantern(B, K, q * 5.9, 4, s * 1.4, 2.2); B.lamp(q * 5.6, 4.7, s * 1.6, '#ffd890', 18, 1.1); } } B.box(bodyS, 0, 16.6, 0, 26, 4.4, 6, { bev: .5, top: .94 }); B.box(band, 0, 18, 0, 24, 1.8, 6.3); for (const s of [-1, 1]) B.at(0, 18.9, s * 3.2, s > 0 ? 0 : PI, () => P.emblem(B, gold, 1.9, 'ring', .1)); });
    for (const [a, l] of [[PI / 2, 440], [-PI / 2, 440], [0, 348]]) { const Q = []; for (let i = 0; i <= 30; i++) { const d = lerp(98, l, i / 30); Q.push([sin(a) * d, cos(a) * d]); } slab(B, Q, 9); for (let i = 0; i < 9; i++) for (const q of [-1, 1]) { const d = 118 + i * 30; if (d > l - 20) continue; const x = sin(a) * d + cos(a) * q * 7.6, z = cos(a) * d - sin(a) * q * 7.6; B.at(x, gy2(B, x, z), z, a + PI, () => { B.box(K.stone, 0, -.6, 0, 1.6, 1.4, 1.6, { bev: .12 }); if ((i * 3 + q) % 7 === 3) B.at(.9, .5, 1.6, 0, () => P.column(B, K.trim, 0, 0, 0, .5, 3.4, { cap: 0 }), 1, PI / 2 - .1, .4); else { P.column(B, K.trim, 0, .8, 0, .5, 4.4, { fluted: 1 }); B.ball(W.LAMP('#fff0c0', 1.7), 0, 6.1, 0, .46, 12); B.lamp(0, 6.6, 0, '#ffe0a0', 20, 1.1); } B.post(0, 0, .9, 5); }); } }
    B.spot('halo', 0, HR.y, HR.z, { r: HR.r });
  } };

// ---------- the arena: a dark floor with a hollow in the middle and the prints of 168 rings, and twelve gates that nobody built
// What lies in the hollow and in the prints comes from the fight and the effects, not from here. Mover with a name: stones (small ones that hover round the hollow).
export const arena = { id: 'arena_halo', seed: 302, finish: { cell: 1.6, ao: .7, chunk: 130 }, build(B, env = {}) {
  const low = env.quality === 'low'; F.ground(B, low); F.rim(B, low); signs(B, low); arcs(B, low); hanging(B, low);
  RAINBOW.forEach((cls, i) => { const a = TAU * (i + .5) / 12; B.at(sin(a) * 84, 0, cos(a) * 84, a + PI, () => classGate(B, cls)); });
} };

// ---------- the steps and the gate of light. Its own zero is the middle of the landing.
export const gate = { id: 'halo_gate', seed: 303, finish: { cell: 1.2 }, build(B) {
  const st = S('ashlar', '#d8ccb0', { scale: 1.6 }), w = 22, T = 6, y0 = gy2(B, 0, 39), n = max(6, round((T - y0) / .3)), run = 16, m = 20, r2 = 18;
  B.box(st, 0, -4, 0, w, T + 4, 46, { bev: .3 }); B.floor(0, 0, w, 46, T); B.box(S('paving', '#cfc4aa', { scale: 1.4 }), 0, T - .1, 0, w - 2, .13, 45); for (const q of [-1, 1]) { B.box(K.trim, q * (w / 2 - .5), T, 0, 1, 1, 46, { bev: .12 }); B.block(q * (w / 2 - .5), 0, 1, 46, T + 1); for (let i = 0; i < 6; i++) B.box(st, q * (w / 2 + 1), -4, -20 + i * 8, 2, T + 3, 2.6, { bev: .2, top: .8 }); }
  for (let i = 0; i < n; i++) { const y1 = lerp(T, y0, (i + 1) / n); B.box(K.step, 0, y1 - 1.6, 23 + run * (i + .5) / n, w - 2, 1.6, run / n + .06, { bev: .04 }); } B.floor(0, 23 + run / 2, w - 2, run, T, { y1: y0 }); for (let i = 0; i < m; i++) { const y1 = lerp(T, 0, (i + 1) / m); B.box(K.step, 0, y1 - 1.6, -23 - r2 * (i + .5) / m, w - 2, 1.6, r2 / m + .06, { bev: .04 }); } B.floor(0, -23 - r2 / 2, w - 2, r2, 0, { y1: T });
  for (const s of [1, -1]) for (const q of [-1, 1]) { const L = s > 0 ? run : r2, e = s > 0 ? y0 : 0; B.at(q * (w / 2 - .4), 0, s * 23, s > 0 ? 0 : PI, () => { B.surf(st, 1, 6, (u, v) => [(u - .5) * 1.4, lerp(T + 1, e + 1, v), v * L], { su: 1.4, sv: L, flip: true }); for (const x of [-.7, .7]) B.surf(st, 1, 6, (u, v) => [x, lerp(e - 4, lerp(T + 1, e + 1, v), u), v * L], { su: 6, sv: L, flip: x < 0 }); B.box(st, 0, e - 3, L + 1, 2.6, 6.2, 2.6, { bev: .2 }); B.ball(gold, 0, e + 3.1, L + 1, .9, 16); B.block(0, L / 2, 1.4, L, e + T); }); }
  // a hoop standing in the wall of the plain, nothing in it but light
  B.at(0, T, -14, 0, () => { const r = 8.6, cy = 9.4; hoopOf(B, cy, r + 1, 1.5); for (let i = 0; i < 12; i++) { const a = PI / 2 - TAU * (i + .5) / 12; for (const s of [-1, 1]) B.at(cos(a) * (r + 1), cy + sin(a) * (r + 1), s * 1.46, s > 0 ? 0 : PI, () => { B.lathe(gold, 0, 0, 0, [[1.15, 0], [1.1, .18], [0, .2]], 20); P.emblem(B, W.SEAM(CLASSES[i], '#8f8468', { layer: 'plaster', gate: true, power: 3 }), .82, CLASSES[i], .24); }); }
    B.surf(W.FX(5, '#fff0c0', .8), 40, 6, (u, v) => { const a = u * TAU, R = r * v; return [cos(a) * R, cy + sin(a) * R, 0]; }, { su: 1, sv: 1 }); { const k = B.k, m2 = 41 * 7, b0 = k.n - m2; for (let i = 0; i < m2; i++) { const u = (i % 41) / 40, v = floor(i / 41) / 6; k.U[(b0 + i) * 2] = .5 + cos(u * TAU) * v * .5; k.U[(b0 + i) * 2 + 1] = .5 + sin(u * TAU) * v * .5; } } for (const q of [-1, 1]) { B.box(bodyS, q * 7.4, -.4, 0, 4.4, 5.6, 5, { bev: .4, top: .8 }); B.block(q * 8.2, 0, 4.6, 4, 16); B.lathe(K.trim, q * 5.2, 0, 5.2, [[1, 0], [.8, .9], [.5, 1.2], [.45, 2.4], [1.1, 2.9], [1.1, 3.2], [0, 3]], 14); W.fire(B, q * 5.2, 2.9, 5.2, .7); B.lamp(q * 5.2, 4, 5.6, '#ffe0a0', 18, 1.2); B.post(q * 5.2, 5.2, .9, 3); } B.lamp(0, cy, 4, '#fff0c0', 26, 1.4); });
  for (const q of [-1, 1]) for (let i = 0; i < 4; i++) { const x = q * (w / 2 - .5), z = 20 - i * 11; if (z < -12 && z > -18) continue; P.lantern(B, K, x, T + 1, z, 2); B.lamp(x, T + 1.8, z, '#ffd890', 13, 1.1); } B.spot('steps', 0, T, 14, {}); B.spot('halogate', 0, T, -9, { yaw: PI });
} };

/** A traveller's tent. */
export function tent(B, x, y, z, a, c, s = 1, o = {}) { B.at(x, y, z, a, () => { const L = 3.6 * s, w = 2.1 * s, h = 2.5 * s, cl = S('cloth', c); for (const q of [-1, 1]) B.surf(cl, 8, 5, (u, v) => { const x2 = q * w * (1 - v) ** .85, dip = .16 * sin(u * PI) * v; return [x2, v * h - dip - .05, lerp(-L / 2, L / 2, u)]; }, { both: true, su: L, sv: h * 1.3 }); B.surf(cl, 4, 4, (u, v) => [lerp(-1, 1, u) * w * (1 - v) ** .85, v * h - .05, -L / 2 + .02], { both: true }); for (const q of [-1, 1]) B.surf(S('cloth', o.flap || '#c89a50'), 3, 5, (u, v) => [q * w * lerp(.34, 1, u) * (1 - v) ** .85, v * h - .04, L / 2 + .06 + .3 * (1 - u) * (1 - v)], { both: true }); for (const z2 of [-L / 2, L / 2]) { B.cyl(K.wood, 0, 0, z2, .06, .05, h + .4, 7); B.ball(K.gold, 0, h + .4, z2, .09, 8); for (const q of [-1, 1]) B.tube(K.rope, [[0, h - .05, z2], [q * (w + .8), 0, z2 * 1.5]], .02, 4); } B.box(S('cloth', o.bed || '#8f6a9a'), .5, .02, -.3, .9, .16, 2, { bev: .07 }); B.box(S('cloth', '#f0e4cc'), .5, .16, -1.1, .7, .14, .4, { bev: .06 }); P.lantern(B, K, -.8, .02, L / 2 + .5, .9); B.lamp(-.8, .3, L / 2 + .6, K.light, 7, .9); B.block(0, 0, w * 1.7, L * .96, h * .8); }); }
// ---------- Ringfoot: tents, one kettle, and everybody who hopes for something
export const foot = { id: 'ringfoot', seed: 304, finish: { cell: 1 }, build(B) {
  const g = (x, z) => gy2(B, x, z), cs = ['#e8dcc0', '#d8b478', '#c8d0c0', '#e0c8b0', '#d4c0d4']; [[-9, -4, 1.2, 0], [-12.5, 3, 1.7, 1], [-8, 20, 2.4, 2], [9.5, 20.5, -2.6, 3], [14, 13, -1.9, 4], [15.5, 3, -1.5, 0], [-19, 14, 1.9, 3], [21, -5, -1.2, 1], [-17, -12, .8, 4], [22, 22, -2.4, 2]].forEach(([x, z, a, c], i) => tent(B, x, g(x, z), z, a, cs[c], .95 + (i % 3) * .12));
  B.at(1, g(1, 13), 13, 0, () => { W.campfire(B, K, 0, 0, {}); for (const [x, z, a] of [[-2.8, .6, 1.5], [2.7, -.5, -1.6], [.2, 3, 3.1]]) P.bench(B, K, x, z, a, 2); }); B.at(8, g(8, 7), 7, -1.9, () => W.shop(B, K, 0, 0, 0, {})); B.at(-15, g(-15, 22), 22, 2.3, () => W.bed(B, K, 0, 0, 0)); W.shrine(B, K, -7, -10, .5, 'light', { y: g(-7, -10) }); for (const [x, z] of [[-4.6, -14], [4.6, -14], [-4.6, 0], [4.6, -4], [-4.4, 27], [4.4, 27]]) B.at(x, g(x, z), z, 0, () => P.lampPost(B, K, 0, 0, 3));
  // small rings left by people who came with one and went without
  B.at(6.5, g(6.5, -11), -11, -.5, () => { B.cyl(K.wood, 0, -.3, 0, .16, .1, 4.6, 8); for (let i = 0; i < 5; i++) { const y = 1.2 + i * .75, L = 1.9 - i * .25; B.at(0, y, 0, i * 1.1, () => { B.beam(K.wood, [-L, 0, 0], [L, .12, 0], .07); for (let k = -2; k <= 2; k++) { if (!k) continue; const x = k * L * .42; B.tube(K.rope, [[x, .03, 0], [x, -.22, 0]], .008, 3); W.hoop(B, k % 2 ? K.gold : K.metal, x, -.32, 0, .09, .018, 12); } }); } B.post(0, 0, .25, 4); }); P.garland(B, K, [-4.6, 3.6 + g(-4.6, 0), 0], [4.6, 3.6 + g(4.6, -4), -4], { kind: 'ball', s: .6 });
  for (let i = 0; i < 30; i++) { const a = i * 2.4, r = 9 + (i * 5) % 19, x = sin(a) * r, z = cos(a) * r + 5; B.detail(1, () => N.tufts(B, K.leaf, x, g(x, z), z, .6, 3)); } B.spot('camp', 0, g(0, 8), 8, {});
} };
