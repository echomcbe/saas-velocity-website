// The ship herself: sixty-four metres of round red belly that has not moved since the last wave of the war, with a garden on her back and a light amidships that never once went out.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, atan2 } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import * as D from '../kit/deco_a.js';
import * as X from './deep_parts.js';
import { skin } from './deep_rooms.js';
const { K, RED, WHITE, BOOT, RUST, RAIL, DECK, NAVY, TEAL, BRASS, IRON, MUST, ROPE, TAR, OAK, ln, ring, gl, pl, pk, cl, me } = X;
export const MD = 6.6, UD = 9.4, FZ = -28, PZ = 8, TZ = -19, GY = 28.2;
const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const prof = (e) => (e < 0 ? max(0, 1 - (-e) ** 2.4) ** .62 : max(0, 1 - e ** 3.2) ** .5);
/** Half the width of the deck at z, height of its edge, and the skin between keel and edge. */
export const half = (z) => 9.3 * prof(z < -10 ? (z + 10) / 35 : (z + 10) / 29.5);
export const sheer = (z) => 6.65 + 2.78 * ss(-22.5, -28.6, z) + 2.78 * ss(3.2, 8.6, z) + .9 * clamp((-z - 31) / 14) ** 2;
const wide = (v) => .42 + .66 * sin(min(1, v * 1.25) * PI / 2) ** .8 - .08 * v ** 4, foot = (e) => -.9 + 1.5 * clamp((-e - .62) / .38) ** 2 + 1.1 * clamp((e - .7) / .3) ** 2;
export function hullAt(e, v) { const z = e < 0 ? -10 + e * (35 - 8.5 * (1 - v) ** 1.5) : -10 + e * (29.5 - 7 * (1 - v) ** 1.4), zt = e < 0 ? -10 + e * 35 : -10 + e * 29.5, y0 = foot(e); return [9.3 * prof(e) * wide(v), lerp(y0, sheer(zt), v), z]; }
/** Where the skin is at a given z and height: how far out, and how it is turned. */
export function skinAt(z, y) { let e = z < -10 ? (z + 10) / 35 : (z + 10) / 29.5, v = .5; for (let i = 0; i < 5; i++) { v = clamp((y - foot(e)) / (sheer(z) - foot(e))); e = z < -10 ? (z + 10) / (35 - 8.5 * (1 - v) ** 1.5) : (z + 10) / (29.5 - 7 * (1 - v) ** 1.4); } e = clamp(e, -1, 1); return hullAt(e, v); }
const sideAt = (q, z, y, off = 0) => { const p = skinAt(z, y), a = skinAt(z + .4, y), b = skinAt(z, y + .4), n = V.norm(V.cross(V.sub(b, p), V.sub(a, p))), s = n[0] < 0 ? -1 : 1; return [q * (p[0] + n[0] * s * off), p[1] + n[1] * s * off, p[2] + n[2] * s * off]; };
const E = (u) => { const t = u * 2 - 1; return Math.sign(t) * (1 - (1 - abs(t)) ** 1.5) * 1; };

export function hull(B, far) {
  const n = far ? 16 : 46, band = (s, a, b, m, off = 0) => { for (const q of [-1, 1]) B.surf(s, n, far ? 1 : m, (u, v) => { const e = E(u), p = hullAt(e, lerp(a, b, v)); return [q * (p[0] + off), p[1], p[2] + (abs(e) > .98 ? e * off : 0)]; }, { flip: q > 0, su: 70, sv: 10 * (b - a) * .9 }); };
  B.surf(BOOT, n, 2, (u, v) => { const p = hullAt(E(u), 0); return [p[0] * (v * 2 - 1), p[1] - .02, p[2]]; }, { both: true, su: 70, sv: 6 }); band(BOOT, 0, .2, 2); band(WHITE, .2, .225, 1); band(RED, .225, .9, 7); band(WHITE, .9, .94, 1); band(RED, .94, 1, 1);
  if (far) { for (const q of [-1, 1]) B.surf(WHITE, n, 1, (u, v) => { const p = hullAt(E(u), 1); return [q * p[0], p[1] + v, p[2]]; }, { both: true, su: 70, sv: 1 }); for (const [a, b, y] of [[-44.6, FZ, UD], [FZ, PZ, MD], [PZ, 19.3, UD]]) B.surf(DECK, 2, 6, (u, v) => { const z = lerp(a, b, v), w = half(z); return [lerp(w, -w, u), y, z]; }, { su: 18, sv: 30 }); for (const [z, y, q] of [[FZ, MD, 1], [PZ, MD, -1]]) B.surf(WHITE, 1, 1, (u, v) => { const w = half(z); return [lerp(-w, w, u) * q, y + v * 2.8, z]; }, { su: 16, sv: 3 }); }
}
/** Her name, as tall as a person and a half, painted by somebody on a rope with plenty of time. */
export function name(B, q, z0, y0, H = 2.5, far) {
  const G = { P: [[[0, 0], [0, 1]], [[0, .95], [.42, .97], [.62, .75], [.42, .5], [0, .48]]], A: [[[0, 0], [.34, 1]], [[.34, 1], [.68, 0]], [[.13, .33], [.55, .33]]], T: [[[.33, 0], [.33, 1]], [[0, .94], [.66, .94]]], I: [[[.12, 0], [.12, 1]]], E: [[[0, 0], [0, 1]], [[0, .94], [.55, .94]], [[0, .5], [.45, .5]], [[0, .06], [.55, .06]]], N: [[[0, 0], [0, 1]], [[0, 1], [.6, 0]], [[.6, 0], [.6, 1]]], C: [[[.62, .84], [.42, .97], [.14, .86], [.02, .5], [.14, .14], [.42, .03], [.62, .16]]] };
  const wd = { P: .62, A: .68, T: .66, I: .24, E: .55, N: .6, C: .62 }; let x = 0; for (const c of 'PATIENCE') { for (const st of G[c]) for (let i = 0; i < st.length - 1; i++) { const a = st[i], b = st[i + 1], l = hypot(b[0] - a[0], b[1] - a[1]) || 1, t = .075, nx = -(b[1] - a[1]) / l * t, ny = (b[0] - a[0]) / l * t, ex = (b[0] - a[0]) / l * .05, ey = (b[1] - a[1]) / l * .05; B.surf(pl('#f8efdc'), far ? 1 : 3, 1, (u, v) => { const px = lerp(a[0] - ex, b[0] + ex, u) + nx * (v * 2 - 1), py = lerp(a[1] - ey, b[1] + ey, u) + ny * (v * 2 - 1); return sideAt(q, z0 - q * (x + px) * H, y0 + py * H, far ? .12 : .035); }, { both: true, su: l * H, sv: .35 }); } x += wd[c] + .3; }
}
export const NAMELEN = (() => (.62 + .68 + .66 + .24 + .55 + .6 + .62 + .55 + 7 * .3))();

const quad = (z0, z1, y, s, B) => { const n = max(1, round((z1 - z0) / 1.6)); B.surf(s, 4, n, (u, v) => { const z = lerp(z0, z1, v), w = half(z); return [lerp(-w, w, u), y, z]; }, { su: 18, sv: z1 - z0, flip: true }); for (let i = 0; i < n; i++) { const a = lerp(z0, z1, i / n), b = lerp(z0, z1, (i + 1) / n), w = min(half(a), half(b)); if (w > .6) B.floor(0, (a + b) / 2, w * 2, b - a + .06, y); } };
/** White bulwark with a rail of old wood; gates: [side, z0, z1]. */
const GATES = [[1, -3.3, -1], [-1, 1.2, 3.5]];
export function rails(B) {
  for (const q of [-1, 1]) { const cut = GATES.filter((g) => g[0] === q)[0], runs = [[-45, cut[1]], [cut[2], 19.5]]; for (const [a, b] of runs) { const n = max(3, round((b - a) / 1.4)), zz = (u) => (a < -44 ? lerp(a, b, u ** 1.5) : b > 19 ? lerp(b, a, (1 - u) ** 1.4) : lerp(a, b, u)); const pt = (u, h, o = 0) => { const z = zz(u); return [q * max(0, half(z) - o), sheer(z) + h, z]; };
      B.surf(WHITE, n, 1, (u, v) => pt(u, v * 1), { flip: q > 0, su: b - a, sv: 1 }); B.surf(S('plate', '#e6dcc8', { scale: 1 }), n, 1, (u, v) => pt(u, v * 1 - .1, .1), { flip: q < 0, su: b - a, sv: 1 }); B.tube(RAIL, ln(n, (u) => pt(u, 1.03, .05)), .1, 6); B.detail(1, () => { for (let i = 1; i < n; i += 2) { const p = pt(i / n, 0, .13); B.box(WHITE, p[0] - q * .05, p[1] - .05, p[2], .12, .98, .1, { top: .5 }); } });
      for (let i = 0; i < n; i++) { const A = pt(i / n, 0, .1), C = pt((i + 1) / n, 0, .1), y = A[2] < FZ - 1 || C[2] > PZ + .6 ? UD : MD, l = hypot(C[0] - A[0], C[2] - A[2]); if (l > .03) B.block((A[0] + C[0]) / 2, (A[2] + C[2]) / 2, l + .1, .22, (sheer((A[2] + C[2]) / 2) - y) + 1.25, y - .3, atan2(-(C[2] - A[2]), C[0] - A[0])); } } }
  for (const [q, a, b] of GATES) for (const z of [a, b]) { B.box(WHITE, q * (half(z) - .05), MD - .2, z, .3, 1.45, .3, { bev: .04 }); B.ball(BRASS, q * (half(z) - .05), MD + 1.22, z, .17, 9); }
}
/** Nobody walks through her: solid slices from keel to deck. */
export function solid(B) { for (let i = 0; i < 24; i++) { const z = -36 + i * 2.3 + .4, w0 = skinAt(z, .9)[0], w1 = skinAt(z, 4)[0]; if (z < 13.2 && w0 > .5) B.block(0, z, w0 * 2, 2.35, 2.6, -1); if (w1 > .6 && z < 17) B.block(0, z, w1 * 2 - .1, 2.35, 4.3, 1.6); } }

/** The wall where a deck steps up: door in the middle or two, portholes, a stair on both sides. */
function step(B, z, f, bays, o) { const w = half(z) * 2 - .1; B.at(0, MD, z, f, () => { const bw = w / bays.length, h = UD - MD; bays.forEach((c, i) => B.at(-w / 2 + bw * (i + .5), 0, 0, 0, () => { if (typeof c === 'function') c(B, bw, h); else { B.panel(WHITE, -bw / 2, 0, bw / 2, h); if (c === 'o') B.at(0, 1.55, .02, 0, () => X.port(B, .34)); if (c === 's') { X.saver(B, 0, 1.6, .1, 0); } } })); B.box(RAIL, 0, h - .16, .06, w + .05, .16, .22, { bev: .03 }); B.box(RED, 0, 0, .03, w, .22, .08); for (const [a, b] of o.solid) B.block((a + b) / 2, -.18, b - a, .3, h); }); }

export function decks(B) {
  quad(-44.6, FZ, UD, DECK, B); quad(FZ, PZ, MD, DECK, B); quad(PZ, 19.3, UD, DECK, B);
  const door = (leaf, o) => (B, w, h) => X.berth(B, { ...K, wall: WHITE, trim: RAIL, glass: K.glass }, () => P.doorBay(B, { ...K, wall: WHITE, trim: RAIL, step: RAIL }, w, h, { dw: 1.4, dh: 1.95, arch: 1, rise: .32, leaf, lamp: false }), { poly: X.boxy(o.w || 6.4, o.d || 5), wins: [1, 0, 1], ...o });
  // the inn, under the garden
  step(B, FZ, 0, ['.', 's', 'o', 'o', door(X.leaf(pk('#2f6a7a'), 0), { w: 9, d: 7.5, room: { ...skin('bunks'), owner: 'Hanneke Roos, who keeps nine beds ready', trade: 'inn', w: 8.4, d: 7 } }), 'o', 'o', 's', '.'], { solid: [[-8, -.75], [.75, 8]] });
  D.home(B, 0, MD, FZ + .4, 0, { owner: 'Hanneke Roos', trade: 'inn' });
  step(B, PZ, PI, ['.', 'o', 's', door(X.leaf(pk('#a8483a'), 2), { w: 7, d: 6, room: { ...skin('galley'), owner: 'Bas Oldewater, ship\'s cook', trade: 'baker', w: 7.6, d: 6.4 } }), 'o', 'o', 'o', '.'], { solid: [[-8, -1.85], [-.4, 8]] });
  { const w = half(PZ) * 2 - .1, x = w / 2 - w / 8 * 3.5; D.home(B, x, MD, PZ - .4, PI, { owner: 'Bas Oldewater', trade: 'baker' }); X.cage(B, x + 1.2, MD + 2.2, PZ - .25, '#ffb060', .9); X.cage(B, x - 1.2, MD + 2.2, PZ - .25, '#ffb060', .9, 0); }
  for (const x of [-1.35, 1.35]) X.storm(B, x, MD + 2.75, FZ + .3, '#ffd080', 1.1, x > 0 ? 9 : 0);
  // stairs up, both ends, both sides
  const st = (x, z, yaw, run) => B.at(x, MD, z, yaw, () => { P.stairs(B, { ...K, step: DECK }, 1.5, run, 0, UD - MD, { solid: 0 }); for (const q of [-1, 1]) { B.beam(WHITE, [q * .8, -.1, 0], [q * .8, UD - MD - .12, run], .09, .34); X.railed(B, [[q * .78, 0, .1], [q * .78, UD - MD, run]], 'iron', { ...K, metal: BRASS }); } });
  for (const q of [-1, 1]) { st(q * 5.6, FZ + 4.6, PI, 4.6); st(q * 5.9, PZ - 4.5, 0, 4.5); }
  const rl = (z, o, W0) => { X.railed(B, [[-W0, UD, z], [-o - .78, UD, z]], 'iron', { ...K, metal: WHITE }); X.railed(B, [[-o + .78, UD, z], [o - .78, UD, z]], 'iron', { ...K, metal: WHITE }); X.railed(B, [[o + .78, UD, z], [W0, UD, z]], 'iron', { ...K, metal: WHITE }); }; rl(FZ - .1, 5.6, half(FZ) - .2); rl(PZ + .1, 5.9, half(PZ) - .2);
}

/** Gangway and landing stair. */
export function ways(B, G) {
  const go = (q, z0, z1, gate) => { const x = q * 10.95, g = G(x, z0), dir = z1 < z0 ? PI : 0, run = abs(z1 - z0); B.at(x, 0, z0, dir, () => { P.stairs(B, { ...K, step: K.wood }, 1.7, run, g, MD); for (const e of [-1, 1]) { B.beam(RAIL, [e * .82, g - .3, 0], [e * .82, MD - .25, run], .14, .3); X.railed(B, [[e * .84, g, .15], [e * .84, MD, run]], 'rope', { ...K, wood: WHITE, rope: ROPE }); } for (let i = 1; i < 4; i++) { const z = run * i / 4, y = lerp(g, MD, i / 4); for (const e of [-1, 1]) B.beam(OAK, [e * .74, G(x, z0 + (dir ? -z : z)) - .5, z], [e * .74, y - .3, z], .2);  B.beam(OAK, [-.74, y * .4, z], [.74, y * .85, z], .1); } for (let i = 1; i < 9; i++) { const z = run * i / 18; B.block(0, z + run / 36, 1.5, run / 18, lerp(g, MD, i / 18) - .15 - g, g); } });
    const [, a, b] = gate, m = (a + b) / 2, h = half(m); B.box(K.wood, q * (h + 11.9) / 2 - q * .1, MD - .16, m, 11.9 - h + .5, .16, b - a, { bev: .03 }); B.floor(q * (h + 11.9) / 2 - q * .35, m, 11.9 - h + 1, b - a, MD); for (const z of [a + .2, b - .2]) { B.beam(OAK, [q * 11.6, G(q * 11.6, z) - .5, z], [q * 11.6, MD - .1, z], .24); B.beam(OAK, [q * 11.6, 3.4, z], [q * 9.6, MD - .25, z], .16); B.post(q * 11.6, z, .2, 4); }
    const far = z1 < z0 ? a : b, near = z1 < z0 ? b : a; X.railed(B, [[q * (h - .1), MD, far], [q * 11.8, MD, far], [q * 11.8, MD, near]], 'rope', { ...K, wood: WHITE, rope: ROPE }); X.railed(B, [[q * (h - .1), MD, near], [q * 10.05, MD, near]], 'rope', { ...K, wood: WHITE, rope: ROPE }); };
  go(1, 10.4, -1, GATES[0]); go(-1, -10.2, 1.2, GATES[1]);
}
/** Radius of the tower at height t (0..1). */
const TR = (t) => lerp(4.1, 2.75, t ** .8);
export const A0 = 1.0, TURNS = 2.35, AE = A0 + TAU * TURNS;
export function tower(B, far) { B.at(0, MD, TZ, 0, () => {
  const H = GY - MD, seg = far ? 14 : 30, y0 = far ? 0 : 3.1, band = (a, b, s) => { const n = far ? 1 : 3; B.lathe(s, 0, 0, 0, ln(n, (t) => { const y = lerp(a, b, t); return [TR(y / H), y]; }), seg); };
  const cuts = [y0, 5.6, 9.4, 13.2, 17, H]; for (let i = 0; i < 5; i++) band(cuts[i], cuts[i + 1], i % 2 ? WHITE : RED);
  if (!far) {
    const door = { dw: 1.5, dh: 1.9, arch: 1, rise: .5, leaf: X.leaf(pk('#2c4a63'), 1), lamp: false };
    D.roundWalls(B, { ...K, wall: WHITE, trim: RAIL, glass: K.glass }, circle(TR(0)), 3.1, 'dw.w.ww.w.w', { win: { ww: .9, wh: 1.05, round: 1, rise: .45, sill: 1.05, frame: .1 }, door, post: null, band: [[2.86, .26, BRASS, .1], [0, .2, RAIL, .1]], room: { ...skin('keeper'), owner: 'Wiebke Tamm, keeper of the light', trade: 'keeper' } });
    D.home(B, 0, 0, TR(0) + .1, 0, { owner: 'Wiebke Tamm', trade: 'keeper' }); B.post(0, 0, TR(0) - .35, 4); B.post(0, 0, TR(.3) - .05, 9, 3.1); B.post(0, 0, TR(.6), H - 11, 11);
    X.cage(B, 1.5, 2.4, TR(0) + .12, '#ffd890', 1.2, 9); X.cage(B, -1.5, 2.4, TR(0) + .12, '#ffd890', 1.2, 0);
    // stair round and round, with a plate wall so that the wind has to stay outside
    const n = 118, at = (i) => { const t = i / n; return [A0 + (AE - A0) * t, H * t]; }; for (let i = 0; i < n; i++) { const [a, y] = at(i + .5), t = y / H, r = TR(t); B.at(sin(a) * (r + .78), y + H / n / 2, cos(a) * (r + .78), a, () => { B.box(DECK, 0, -.1, 0, (r + 1.6) * (AE - A0) / n * 1.04, .1, 1.62, { bev: .015 }); }); if (i % 5 === 2) B.tube(IRON, [[sin(a) * r, y - 1.1, cos(a) * r], [sin(a) * (r + .8), y - .5, cos(a) * (r + .8)], [sin(a) * (r + 1.5), y - .06, cos(a) * (r + 1.5)]], .055, 5); }
    const wall = (h0, h1, off, s, fl) => B.surf(s, 110, 1, (u, v) => { const a = lerp(A0, AE, u), y = H * u, r = TR(u) + 1.56 + off; return [sin(a) * r, y + lerp(h0, h1, v), cos(a) * r]; }, { flip: fl, su: 86, sv: h1 - h0 }); wall(-.32, .62, .04, WHITE, false); wall(-.32, .62, 0, WHITE, true); const cap = (h) => ln(130, (u) => { const a = lerp(A0, AE, u), r = TR(u) + 1.58; return [sin(a) * r, H * u + h, cos(a) * r]; }); B.tube(BRASS, cap(1.02), .045, 5); B.tube(BRASS, cap(.64), .05, 5); for (let i = 0; i <= 64; i++) { const u = i / 64, a = lerp(A0, AE, u), r = TR(u) + 1.58; B.beam(WHITE, [sin(a) * r, H * u + .6, cos(a) * r], [sin(a) * r, H * u + 1.02, cos(a) * r], .04); }
    for (let i = 0; i < 24; i++) { const u0 = i / 24, u1 = (i + 1) / 24, r = TR((u0 + u1) / 2); B.spiral(0, 0, r - .1, r + 1.62, lerp(A0, AE, u0), lerp(A0, AE, u1), H * u0, H * u1); } for (let i = 0; i < 96; i++) { const u = (i + .5) / 96, a = lerp(A0, AE, u), r = TR(u) + 1.66; B.block(sin(a) * r, cos(a) * r, r * (AE - A0) / 96 + .06, .14, 1.5, H * u - .25, a); }
    for (const [y, a] of [[7.4, 3.9], [11.4, 5.6], [15, 1.2], [18.6, 3.1], [8, .3], [13, 2.2]]) { const r = TR(y / H); B.at(sin(a) * r, y, cos(a) * r, a, () => X.port(B, .36)); }
    for (const u of [.22, .5, .78]) { const a = lerp(A0, AE, u), r = TR(u) + .1; X.cage(B, sin(a) * r, H * u + 2.2, cos(a) * r, '#ffc880', 1, 9); }
  }
}); }
const circle = (r) => ({ len: TAU * r, at: (t) => [sin(t * TAU) * r, cos(t * TAU) * r] });

/** Gallery, watch room, lantern: what everybody out there is looking for. */
export function light(B, far) { B.at(0, GY, TZ, 0, () => {
  const r0 = 2.55, r1 = 4.6, a0 = AE, a1 = AE + TAU - 1.75, seg = far ? 14 : 28;
  if (far) { B.lathe(WHITE, 0, -.4, 0, [[2.8, 0], [r1, .3], [r1, .5], [0, .5]], seg); }
  else {
    const ringSurf = (y, fl, s) => B.surf(s, 26, 1, (u, v) => { const a = lerp(a0, a1, u), r = lerp(r0 - .3, r1, v); return [sin(a) * r, y, cos(a) * r]; }, { flip: fl, su: 26, sv: 2 }); ringSurf(0, false, DECK); ringSurf(-.22, true, RED); B.surf(WHITE, 26, 1, (u, v) => { const a = lerp(a0, a1, u); return [sin(a) * r1, lerp(-.24, .02, v), cos(a) * r1]; }, { su: 26, sv: .26, both: true }); for (let i = 0; i < 6; i++) B.spiral(0, 0, r0 - .3, r1 + .05, lerp(a0, a1, i / 6), lerp(a0, a1, (i + 1) / 6), 0, 0);
    for (let i = 0; i < 12; i++) { const a = lerp(a0 + .1, a1 - .1, i / 11); B.tube(IRON, [[sin(a) * 2.75, -1.9, cos(a) * 2.75], [sin(a) * 3.2, -.9, cos(a) * 3.2], [sin(a) * 4.4, -.26, cos(a) * 4.4]], .08, 5); }
    const rr = (a, r) => [sin(a) * r, 0, cos(a) * r]; X.railed(B, ln(20, (t) => rr(lerp(a0, a1, t), r1 - .12)), 'iron', { ...K, metal: WHITE }); X.railed(B, [rr(a1, r1 - .12), rr(a1, r0 + .15)], 'iron', { ...K, metal: WHITE }); X.railed(B, [rr(a0 + .02, r1 - .12), rr(a0 + .02, 4.28)], 'iron', { ...K, metal: WHITE });
    // watch room
    const ad = a0 + 2.6, sh = circle(2.4), hh = 2.75; B.at(0, 0, 0, ad, () => { D.roundWalls(B, { ...K, wall: RED, trim: WHITE, glass: K.glass }, sh, hh, 'dwww.ww', { win: { ww: .85, wh: .95, round: 1, rise: .42, sill: 1.1, frame: .1 }, door: { dw: 1.35, dh: 1.95, arch: 1, rise: .32, leaf: X.leaf(pk('#f0e2c4'), 0), lamp: false }, post: null, band: [[hh - .2, .22, WHITE, .12]], room: { ...skin('lamp'), owner: 'the Light, who has never missed a night', trade: 'stargazer' } }); D.home(B, 0, 0, 2.5, 0, { owner: 'The Light', trade: 'stargazer' }); }); B.post(0, 0, 2.1, 3); B.block(sin(a1 + .875) * 2.4, cos(a1 + .875) * 2.4, .1, .1, 1);
    X.cage(B, sin(ad + .5) * 2.55, 2.1, cos(ad + .5) * 2.55, '#ffe0a0', 1, 8);
  }
  const y = 2.75; B.lathe(WHITE, 0, y, 0, [[2.75, 0], [2.85, .1], [2.85, .28], [2.2, .34], [2.1, .7]], seg); if (far) B.lathe(W.LAMP('#fff0c0', 2.4), 0, y + .7, 0, [[1.6, 0], [1.6, 3]], 8); else { for (let i = 0; i < 14; i++) { const a = TAU * i / 14, p = (h, r = 2.05) => [sin(a) * r, y + h, cos(a) * r], b = a + TAU / 14; B.beam(WHITE, p(.6), p(3.9), .075); for (const h of [1.7, 2.8]) B.beam(WHITE, p(h), [sin(b) * 2.05, y + h, cos(b) * 2.05], .045); } }
  B.lathe(RED, 0, y + 3.8, 0, [[2.45, 0], [2.5, .16], [2.1, .5], [1.2, 1.15], [.5, 1.7], [.42, 2.1], [.62, 2.2], [.62, 2.5], [.2, 2.75]], seg); if (!far) { for (let i = 0; i < 7; i++) { const a = TAU * i / 7; B.tube(WHITE, [[sin(a) * 2.5, y + 3.98, cos(a) * 2.5], [sin(a) * 2.12, y + 4.33, cos(a) * 2.12], [sin(a) * 1.22, y + 4.98, cos(a) * 1.22], [sin(a) * .5, y + 5.53, cos(a) * .5]], .05, 5); } B.beam(IRON, [0, y + 6.5, 0], [0, y + 8.6, 0], .06); B.mover(0, y + 8, 0, { type: 'spin', axis: [0, 1, 0], speed: .35, far: 260 }, () => { B.beam(BRASS, [0, 0, -.8], [0, 0, .8], .06); B.lathe(BRASS, 0, -.12, .8, [[0, 0], [.14, .12], [0, .26]], 8); for (const q of [-1, 1]) B.box(RED, 0, -.02 - (q > 0 ? 0 : .3), -.8, .03, .32, .6, { top: .6 }); }); gulls(B, y); }
  // the lens turns, and the light with it
  if (!B.o.far) B.mover(0, y + .75, 0, { type: 'spin', axis: [0, 1, 0], speed: .42, far: 3000, sync: true }, () => { B.cyl(BRASS, 0, -.1, 0, .9, .7, .25, 12); B.lathe(W.G('#fff2cc', 2.6), 0, .5, 0, [[0, 0], [.42, .25], [.5, .9], [.42, 1.5], [0, 1.8]], 12); for (const q of [0, PI]) B.at(0, 1.4, 0, q, () => { for (const r of [.5, .85, 1.2]) X.hoop(B, BRASS, 0, 0, 1.32 - r * .22, r, .045, 18); B.surf(W.G('#ffeeb8', 1.6), 14, 2, (u, v) => { const a = u * TAU; return [cos(a) * 1.18 * v, sin(a) * 1.18 * v, 1.3 - v * v * .26]; }, { both: true }); D.ray(B, [0, 0, 1.4], [0, -5.6, 92], '#fff0c0', 2, .34, { w1: 21, end: 0 }); D.ray(B, [0, 0, 1.4], [0, -2.4, 40], '#fff6dc', 1.6, .4, { w1: 5, end: 0 }); }); for (let i = 0; i < 4; i++) { const a = PI / 4 + i * PI / 2; B.beam(BRASS, [sin(a) * 1.2, 0, cos(a) * 1.2], [sin(a) * 1.2, 2.8, cos(a) * 1.2], .05); } });
  B.lamp(0, y + 2.2, 0, '#fff0c0', far ? 130 : 58, 1.7);
}); }
const gulls = (B, y) => { for (const [a, r] of [[.6, 1.2], [2.2, 1.3], [4.6, 1.15]]) X.gull(B, sin(a) * r, y + 5.02, cos(a) * r, a + .6, 1.4); };

/** A low house of planks with a round roof, door at the origin looking along +z, body behind it. */
export function hut(B, o) {
  const { w, d, h = 2.7, wall: wl, trim = WHITE, base = TEAL } = o, K1 = { ...K, wall: wl, trim, glass: K.glass }, bw = o.bay || 2.4, R = o.rise ?? .5, rf = o.roof || WHITE;
  X.berth(B, K1, () => P.doorBay(B, K1, bw, h, { dw: 1.4, dh: 1.95, arch: 1, rise: .3, leaf: o.leaf, lamp: false }), { poly: X.cabin(w, d), wins: [1, 1, 0, 0, 1, 1], room: o.room }); D.home(B, 0, 0, .1, 0, { owner: o.room.owner.split(',')[0], trade: o.room.trade });
  if (bw < w) for (const q of [-1, 1]) B.at(q * (w + bw) / 4, 0, 0, 0, () => { B.panel(wl, -(w - bw) / 4, 0, (w - bw) / 4, h); if (w - bw > 1.6) B.at(0, 1.6, .02, 0, () => X.port(B, .3)); });
  for (const [a, l, x, z] of [[PI / 2, d, w / 2, -d / 2], [-PI / 2, d, -w / 2, -d / 2], [PI, w, 0, -d]]) B.at(x, 0, z, a, () => { B.panel(wl, -l / 2, 0, l / 2, h); for (const q of l > 5 ? [-1.6, 0, 1.6] : [-1.2, 1.2]) B.at(q, 1.6, .02, 0, () => X.port(B, .3)); B.box(base, 0, .02, .03, l, .24, .07); });
  for (const x of [-1, 1]) for (const z of [0, -d]) B.box(trim, x * w / 2, 0, z, .2, h, .2, { bev: .04 });
  const Y = (u) => R * (1 - (2 * u - 1) ** 2); B.surf(rf, 8, 6, (u, v) => [(u - .5) * (w + .7), h + .1 + Y(u), -d / 2 + (.5 - v) * (d + .7)], { both: true, su: w, sv: d }); for (const z of [.35, -d - .35]) B.surf(RAIL, 8, 1, (u, v) => [(u - .5) * (w + .7), h - .08 + v * (.2 + Y(u)), z], { both: true, su: w, sv: .5 }); for (const q of [-1, 1]) B.box(RAIL, q * (w / 2 + .33), h - .06, -d / 2, .08, .18, d + .7); B.surf(RAIL, 1, 1, (u, v) => [(u - .5) * (w + .7), h - .04, -d / 2 + (.5 - v) * (d + .7)], { both: true, su: w, sv: d });
  const e = (w - 1.5) / 2; for (const q of [-1, 1]) B.block(q * (.75 + e / 2), -d / 2, e, d - .1, h + .3); B.block(0, -d / 2 - .3, w, d - .7, h + .5);
}
/** Deckhouse with the engine that has never been needed, and the funnel. */
export function engine(B) { B.at(4.25, MD, -7.4, 0, () => {
  const h = 2.7; hut(B, { w: 4.9, d: 6, h, wall: pk('#d8a24a'), roof: S('moss', '#7f9448', { scale: .7 }), leaf: X.leaf(pk('#4f7a68'), 3), room: { ...skin('engine'), owner: 'Rutger Kolk, engineer of an engine that has never run', trade: 'smith', w: 6, d: 6 } });
  // funnel (its smoke spot lies at 5.23, -8.5) and the little stovepipe
  B.at(.98, h + .3, -1.1, 0, () => { B.lathe(RED, 0, 0, 0, [[.95, 0], [.9, .15], [.8, .3], [.76, 1]], 18, { sz: 1.15 }); B.lathe(WHITE, 0, 1, 0, [[.765, 0], [.75, .6]], 18, { sz: 1.15 }); B.lathe(RED, 0, 1.6, 0, [[.75, 0], [.73, .5]], 18, { sz: 1.15 }); B.lathe(TAR, 0, 2.1, 0, [[.8, 0], [.8, .35], [.66, .35], [.6, 0]], 18, { sz: 1.15 }); B.tube(BRASS, [[.0, .2, .95], [0, 1.5, .93], [0, 1.9, .93]], .07, 6); B.lathe(BRASS, 0, 1.9, .93, [[.07, 0], [.16, .2], [.13, .3]], 8); });
  B.tube(IRON, [[-1.81, h + .2, -5.27], [-1.81, h + 2.6, -5.27]], .13, 8); B.lathe(IRON, -1.81, h + 2.7, -5.27, [[.3, 0], [.18, .16], [0, .26]], 8);
  for (const [x, z, s, r] of [[-1.5, -2.2, 1, .6], [.9, -4.2, .8, 2.6]]) B.at(x, h + .45, z, r, () => { B.tube(TEAL, [[0, 0, 0], [0, .8 * s, 0], [0, 1.15 * s, .12], [0, 1.25 * s, .4]], .2 * s, 9); B.lathe(TEAL, 0, 0, 0, [[.3 * s, 0], [.22 * s, .12]], 9); B.at(0, 1.25 * s, .36, 0, () => B.lathe(MUST, 0, 0, 0, [[.2 * s, 0], [.42 * s, .22 * s], [.36 * s, .2 * s], [.16 * s, 0]], 12), 1, PI / 2); });
  X.cage(B, 1.35, 2.15, .12, '#ffb070', .9, 8); hang(B, -1.6, 1.9);
}); }
/** Brass tools on hooks. */
const hang = (B, x, y) => B.detail(1, () => { B.box(RAIL, x, y, .05, 1, .09, .06); for (let i = 0; i < 4; i++) { const q = x - .36 + i * .24; B.beam(BRASS, [q, y, .12], [q, y - .4 - (i % 2) * .15, .12], .035); X.hoop(B, IRON, q, y - .46 - (i % 2) * .15, .12, .06, .018, 8); } });

/** What holds her up: timbers, wedges, and a lot of stones that people carried one at a time. */
export function cradle(B, G) {
  for (let i = 0; i < 13; i++) { const z = -31 + i * 3.55; for (const q of [-1, 1]) { const x = q * (half(z) + 2.1 + (i % 3) * .35), t = skinAt(z, 4 + (i % 2) * .7), g = G(x, z); if (q > 0 && z > -5 && z < 12.5 || q < 0 && z > -12 && z < 4.6) { const xx = q * (half(z) + .15); B.beam(OAK, [xx * .99, G(xx, z) - .4, z], [q * (t[0] + .05), t[1], z], .3); continue; } if (z > 14) continue; B.beam(OAK, [x, g - .4, z + (i % 2 ? .5 : -.4)], [q * (t[0] + .05), t[1], z], .36); B.box(OAK, x, g - .1, z, .9, .22, .7, { yaw: i }); B.post(x, z, .3, 1.8, g); if (i % 3 === 0) B.box(RAIL, q * (t[0] + .1), t[1] - .3, z, .12, .6, 1); } }
  for (let i = 0; i < 46; i++) { const e = lerp(-.93, .9, (i >> 1) / 22.5), p = hullAt(e, .02), q = i % 2 ? 1 : -1, r = .55 + .5 * abs(sin(i * 2.7)); P.boulder(B, i % 3 ? K.foot : X.ROCK, q * (p[0] + r * .35), G(q * p[0], p[2]) - r * .42, p[2] + .4 * sin(i * 5), r, { n: 9, m: 6 }); }
}
/** Portholes, name, hawse pipes, mended places: the face of her. */
export function face(B) {
  name(B, 1, -3.6, 3.7); name(B, -1, -27, 3.7);
  for (const q of [-1, 1]) { for (const z of [-40, -37.4, -34, -31, -27.2, -22, -17, -12, 1.6, 4.2, 7.2, 10.2, 13]) { const y = z > 6 || z < -29 ? 6.2 : 4.9; if (z < -5 && z > -25 && q > 0) continue; if (q < 0 && (z > -1 && z < 5)) continue; if (q > 0 && z > -1 && z < 9) continue; const p = sideAt(q, z, y, .02), a = sideAt(q, z + .3, y), b = sideAt(q, z - .3, y); B.at(p[0], p[1], p[2], atan2(q * (a[2] - b[2]), -q * (a[0] - b[0])), () => X.port(B, .38, 1)); }
    B.detail(1, () => { for (const [z, y, w, h] of [[-31, 2.6, 1.6, 1.2], [6.5, 3, 1.5, 1.4], [11.5, 4.6, 1.2, .9], [-1.8, 1.7, 1.2, .8]]) { B.surf(pl(z < 0 ? '#d86a58' : '#b04a3c'), 3, 3, (u, v) => sideAt(q, z + (u - .5) * w, y + (v - .5) * h, .025), { both: true }); for (let i = 0; i < 8; i++) { const a = i * TAU / 8, p = sideAt(q, z + cos(a) * w * .46, y + sin(a) * h * .45, .04); B.ball(IRON, p[0], p[1] - .03, p[2], .04, 4); } } });
    // hawse
    const h = sideAt(q, -40.6, 8, .05); B.at(h[0], h[1], h[2], q * 2.2, () => { X.hoop(B, RUST, 0, 0, .05, .5, .16, 14); B.surf(K.dark, 12, 1, (u, v) => [cos(u * TAU) * .45 * v, sin(u * TAU) * .45 * v, .02], { both: true }); }); }
}
