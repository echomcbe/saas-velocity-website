// Tools for rooms that are the inside of something (a petal, a teapot, a sheaf of straw, a hull). For towns/<id>_rooms.js, called from inside.after(L, K, B, R).
// Everything here follows the walls as they are, leaves door and windows free and looks only into the room (one side), so it costs little.
import { TAU, PI, sin, cos, abs, max, round, lerp, clamp } from './mesh.js';
import { ceilAt, span } from './rooms.js';
import { flat } from './murals.js';
import { P as F, cushion, tint } from './furniture.js';

/** Once round the foot of the walls. len = metres, at(t) = [x, z] at t metres, E[i].t0 = where wall i begins. */
export function round1(L) { if (L.ring1) return L.ring1; let t = 0; for (const e of L.E) { e.t0 = t; t += e.L; } const len = t, E = L.E; return (L.ring1 = { len, at(q) { q = ((q % len) + len) % len; for (const e of E) { if (q <= e.t0 + e.L + 1e-6) { const k = (q - e.t0) / e.L; return [lerp(e.a[0], e.b[0], k), lerp(e.a[1], e.b[1], k)]; } } return E[0].a; } }); }
/** A sheet that turns its face to a point (as a rule the middle of the room). */
export function facing(B, s, nu, nv, f, o, P) { const a = f(.5, .5), b = f(.5 + .5 / nu, .5), c = f(.5, .5 + .5 / nv), u = b.map((v, i) => v - a[i]), w = c.map((v, i) => v - a[i]), n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; B.surf(s, nu, nv, f, { ...o, flip: n[0] * (P[0] - a[0]) + n[1] * (P[1] - a[1]) + n[2] * (P[2] - a[2]) < 0 }); }
/** The height of the built ceiling itself (it has flat pieces, ceilAt is the smooth curve behind it): t 0..1 once round, w 0 at the wall, 1 in the middle. */
function built(L, R) { const q = round1(L), V = R.vol, rings = max(3, round(max(V.hx, V.hz) / .78)); if (R.ceil !== 'dome') return null;
  const rad = (px, pz, v) => { const j = Math.min(rings - 1, Math.floor(v * rings)), h = (k) => ceilAt(R, lerp(V.cx, px, k / rings), lerp(V.cz, pz, k / rings)); return lerp(h(j), h(j + 1), v * rings - j); };
  return (t, w) => { const d = clamp(t) * q.len, e = L.E.find((e2) => d <= e2.t0 + e2.L + 1e-6) || L.E[0], n = max(1, round(e.L / .5)), k = clamp((d - e.t0) / e.L) * n, i = Math.min(n - 1, Math.floor(k)), at = (g) => rad(lerp(e.a[0], e.b[0], g / n), lerp(e.a[1], e.b[1], g / n), 1 - w); return lerp(at(i), at(i + 1), k - i); }; }
/** A second skin under the ceiling, from the wall (v 0) to the middle (v 1). n = pieces once round, m = pieces to the middle. drop(t, v) metres down, t 0..1 once round; tint(t, v) or fade(t, v); from, to = part of the way. */
export function sky(L, B, R, s, o = {}) {
  const q = round1(L), V = R.vol, us = []; for (const e of L.E) { const k = max(1, round(e.L / q.len * (o.n || 24))); for (let i = 0; i < k; i++) us.push((e.t0 + e.L * i / k) / q.len); } us.push(1); const m = us.length - 1, Y = built(L, R), T = (u) => us[clamp(round(u * m), 0, m)], a = o.from || 0, b = o.to ?? 1;
  const f = (u, v) => { const t = T(u), p = q.at(t === 1 ? 0 : t * q.len), w = lerp(a, b, v), x = lerp(p[0], V.cx, w), z = lerp(p[1], V.cz, w); return [x, (Y ? Y(t, w) : ceilAt(R, x, z)) - (o.gap ?? .1) - (o.drop ? o.drop(t, v) : 0), z]; };
  B.surf(s, m, o.m || 5, f, { both: o.both, wrap: true, su: o.su || q.len, sv: o.sv || max(V.hx, V.hz), tint: o.tint && ((u, v) => o.tint(T(u), v)), fade: o.fade && ((u, v) => o.fade(T(u), v)), flip: o.flip ?? turned(f, V, m, o.m || 5) });
}
const turned = (f, V, n, m) => { const a = f(.25, .3), b = f(.25 + 1 / n, .3), c = f(.25, .3 + 1 / m), u = b.map((v, i) => v - a[i]), w = c.map((v, i) => v - a[i]); return u[2] * w[0] - u[0] * w[2] > 0; };
/** Pieces of wall between y0 and y1 where neither door nor window is: fn(e, x0, x1, y0, y1) in the frame of the wall. */
export function pieces(L, y0, y1, fn, pad = .12) { round1(L); for (const e of L.E) { const h = e.hole, X = e.L / 2; if (!h || h.y0 - pad >= y1 || h.y1 + h.ar + pad <= y0) { fn(e, -X, X, y0, y1); continue; } const w = h.w / 2 + pad, a = h.y0 > .05 ? h.y0 - pad : 0, b = h.y1 + h.ar + pad; if (X - w > .04) { fn(e, -X, -w, y0, y1); fn(e, w, X, y0, y1); } if (a - y0 > .05) fn(e, -w, w, y0, a); if (y1 - b > .05) fn(e, -w, w, b, y1); } }
/** A second skin on the walls from y0 to y1. out(t, y) metres into the room, t = metres once round, so patterns run round corners; top(t), bot(t) an upper or lower edge of its own; tint(t, y) or fade(t, y) for colour; dx, dy size of its pieces. */
export function skin(L, B, s, y0, y1, o = {}) { pieces(L, y0, y1, (e, x0, x1, a, b) => { const nx = max(1, round((x1 - x0) / (o.dx || .4))), ny = max(1, round((b - a) / (o.dy || .5))), t = (u) => e.t0 + e.L / 2 - lerp(x0, x1, u), y = (v) => lerp(a, b, v), top = o.top; B.at(e.x, 0, e.z, e.yaw, () => B.surf(s, nx, ny, (u, v) => { const q = t(u), lo = o.bot ? max(a, o.bot(q)) : a, yy = lerp(lo, top ? max(lo, Math.min(top(q), b)) : b, v); return [lerp(x0, x1, u), yy, (o.z ?? .012) + (o.out ? o.out(q, yy) : 0)]; }, { su: x1 - x0, sv: b - a, tint: o.tint && ((u, v) => o.tint(t(u), y(v))), fade: o.fade && ((u, v) => o.fade(t(u), y(v))) })); }, o.pad); }
/** A round bar along the walls at height y; stops at the door and at windows. */
export const hoop = (L, B, s, y, r = .05, z = .03) => pieces(L, y - r, y + r, (e, x0, x1) => B.at(e.x, y, e.z, e.yaw, () => B.beam(s, [x0, 0, z], [x1, 0, z], r * 2, r * 2)));
/** Goes over the walls in fields of w x h between y0 and y1 and calls fn(x, y, i, e) in the frame of the wall. */
export function fields(L, B, w, h, y0, y1, fn, pad = .1) { let i = 0; const m = max(1, Math.floor((y1 - y0) / h + .01)); for (const e of L.E) { const n = Math.floor((e.L - .06) / w), g = e.hole; if (n < 1) continue; B.at(e.x, 0, e.z, e.yaw, () => { for (let j = 0; j < m; j++) for (let k = 0; k < n; k++) { const x = (k - (n - 1) / 2) * e.L / n, y = y0 + (j + .5) * (y1 - y0) / m; i++; if (g && abs(x) < g.w / 2 + w / 2 + pad && y + h / 2 > g.y0 - pad && y - h / 2 < g.y1 + g.ar + pad) continue; fn(x, y, i, e); } }); } }
/** Another matter over the posts in the corners of round rooms. */
export const posts = (B, R, s, r = .12, o = {}) => R.in.forEach((p, i) => { const h = R.bays[i].h, g = R.bays[(i + R.in.length - 1) % R.in.length].h; void h; void g; B.lathe(s, p[0], 0, p[1], [[r * 1.25, 0], [r, .18], [r, R.H - .2], [r * (o.head || 1.25), R.H]], o.n || 7, { flute: o.flute }); });
/** Ribs of a hull or a barrel: up one wall, under the ceiling, down the other. */
export function ribs(B, R, s, n, r = .08, o = {}) { const V = R.vol, X = V.hx >= V.hz, len = X ? V.hx : V.hz, hole = (p) => R.in.some((a, i) => { const h = R.bays[i].h, b = R.in[(i + 1) % R.in.length]; if (!h) return false; const m = X ? (a[0] + b[0]) / 2 : (a[1] + b[1]) / 2, d = X ? abs(b[0] - a[0]) : abs(b[1] - a[1]); return d > .3 && abs(m - p) < h.w / 2 + .18; }); for (let i = 0; i <= n; i++) { const t = lerp(-len + .35, len - .35, i / n), p = X ? V.cx + t : V.cz + t, q = span(R, p, X); if (!q || q[1] - q[0] < .6) continue; const A = []; for (let k = 0; k <= 10; k++) { const w = lerp(q[0] + .06, q[1] - .06, k / 10); A.push([w, ceilAt(R, X ? p : w, X ? w : p) - (o.gap ?? .14) - r]); } const P = hole(p) ? A : [[q[0] + .05, .05], [q[0] + .05, R.H * .6], ...A, [q[1] - .05, R.H * .6], [q[1] - .05, .05]]; B.tube(s, P.map(([w, y]) => (X ? [p, y, w] : [w, y, p])), r, o.seg || 5, { cap: false }); } }
/** Flat ring or disc on the floor. */
export const ringOn = (B, s, x, z, r0, r1, y = .005, n = 28) => B.lathe(s, x, 0, z, [[r1, y - .004], [r1, y], [r0, y + .0005], [r0, y]], n);
/** Rays on the floor (or, with up = 0, on a wall): n pointed leaves from r0 to r1, w wide. */
export const rays = (B, s, x, z, n, r0, r1, w, y = .006, o = {}) => { for (let i = 0; i < n; i++) { const a = TAU * i / n + (o.turn || 0), c = cos(a), d = sin(a), P = [[r0, 0], [lerp(r0, r1, .35), w * .8], [lerp(r0, r1, .6), w], [lerp(r0, r1, .85), w * .6], [r1, 0], [lerp(r0, r1, .85), -w * .6], [lerp(r0, r1, .6), -w], [lerp(r0, r1, .35), -w * .8]]; B.at(x, 0, z, 0, () => flat(B, Array.isArray(s) ? s[i % s.length] : s, P.map(([r, q]) => [c * r - d * q, d * r + c * q]), y, true)); } };
/** Round spot as points, for flat(). */
export const disc = (x, y, r, n = 10, ry = r) => [...Array(n)].map((_, k) => [x + cos(k * TAU / n) * r, y + sin(k * TAU / n) * ry]);
/** A free place at the wall for something tall that belongs to the house, or nothing if the room is full. */
export const stand = (L, w, d, h, fn, o = {}) => L.free(w, d, h, fn, { near: 'corner', front: 0, must: 1, ...o });
/** Things that hang from the ceiling, never where one walks into them. */
export const hang = (L, n, len, fn, o = {}) => L.hang(n, fn, { len, gap: .4, ...o });
/** A quiet lamp under the ceiling in the colour of the house. */
export const glowUp = (B, R, c, p = .6, r = 6, day = .5) => B.lamp(R.vol.cx, R.H + .25, R.vol.cz, c, r, p, day);
/** Mattress, pillow and quilt. pat: 0 checks, 1 stripes across, 2 one colour with a turned-down edge. */
export function bedding(B, K, y, w, l, z0 = 0, pat = 0) { const bx = (s, x, yy, z, a, h, d, b) => B.box(s, x, yy, z, a, h, d, { bev: b }); bx(K.c3, 0, y, z0 + l / 2, w, .1, l, .04); cushion(B, K.c3, 0, y + .1, z0 + .22, w * .7, .32); const a = z0 + .46, q = l - .56; if (pat === 0) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) bx([K.c1, K.c2, K.c3, tint(K.c1, .3)][(i + j * 2) % 4], (i - 1) * w * .335, y + .085, a + (j + .5) * q / 3, w * .34, .05, q / 3, .02); else if (pat === 1) for (let j = 0; j < 6; j++) bx([K.c1, K.c3, K.c2][j % 3], 0, y + .085, a + (j + .5) * q / 6, w * 1.02, .05, q / 6, .02); else { bx(K.c1, 0, y + .085, a + q / 2, w * 1.03, .06, q, .03); bx(K.c3, 0, y + .1, a + .09, w * 1.04, .06, .2, .025); } }
/** Where somebody lies down in a bed w x d: solid block and the place for sleeping. */
export const lie = (B, w, d, y = .54, h = .5) => { B.block(0, d / 2, w, d - .04, h); B.spot('bed', w / 2 + .45, .02, d * .5, { yaw: -PI / 2, lie: [0, y, d * .55] }); };
/** A bed (or another piece) of your own for own.bed / L.put(name): the name ends in 'bed'. draw(B, K, o, w, d, h): back at z 0. */
export const piece = (name, w, d, h, draw) => { F[name] = [w, d, h, draw]; return name; };
export { flat, ceilAt, F, cushion, tint, PI };
