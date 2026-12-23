// What all arenas share: a safe floor of rings, a stepped rim, big shapes. Entrance in the south (+z), the gate in the north, the guardian's own place behind it.
import { S } from '../kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, sqrt, hypot, round, lerp, clamp, noise } from '../kit/mesh.js';
import * as W from '../kit/village.js';
import * as P from '../kit/parts.js';

export const H0 = .35; // height of the floor above the land
/** Flat ring with enough points for baked light. */
export function annulus(B, s, r0, r1, y = H0, seg = 84, rad = 0, o = {}) { const n = rad || max(1, round((r1 - r0) / 4)); B.surf(s, seg, n, (u, v) => { const a = u * TAU, r = lerp(r0, r1, v), k = o.wave ? 1 + o.wave(a, r) : 1; return [sin(a) * r * k, y, cos(a) * r * k]; }, { wrap: false, su: TAU * (r0 + r1) / 2, sv: r1 - r0, nrm: () => [0, 1, 0], flip: true }); }
/** Floor of rings [[r0, r1, surface, dy], ...], walkable to F, with a rim and one step all round. */
export function stage(B, F, rings, rim, o = {}) { for (const [r0, r1, s, dy] of rings) annulus(B, s, r0, r1, H0 + (dy || 0), r1 < 12 ? 56 : 84); B.disc(0, 0, F + 1.2, H0); B.lathe(rim, 0, -1.2, 0, [[F + 2.2, 0], [F + 2.1, 1.2 + H0 * .5], [F + 1.25, 1.2 + H0 * .55], [F + 1.2, 1.2 + H0 + .02], [F, 1.2 + H0 + .02]], 84); B.disc(0, 0, F + 2.1, H0 * .5); for (let i = 0; i < 4; i++) { const a = TAU * (i + .5) / 4; B.lamp(sin(a) * F * .6, 5, cos(a) * F * .6, o.light || '#ffd8a0', F * .8, o.power ?? .55); } B.spot('arena', 0, H0, 0, { r: F }); B.spot('start', 0, H0, F * .62, { yaw: PI }); }
/** Rays drawn on the floor: n blades from r0 to r1. */
export function rays(B, s, n, r0, r1, w, o = {}) { for (let i = 0; i < n; i++) { const a = TAU * (i + (o.off || 0)) / n, L = r1 * (o.alt && i % 2 ? o.alt : 1); B.at(0, H0 + (o.y || .015) + (i % 2) * .007, 0, a, () => B.surf(s, 2, 6, (u, v) => { const e = (u - .5) * 2, k = o.leaf ? sin(clamp(v * .92 + .06) * PI) ** .7 : o.point === false ? 1 : 1 - v; return [e * w * max(k, .02), 0, lerp(r0, L, v)]; }, { flip: true, su: w * 2, sv: L - r0, nrm: () => [0, 1, 0] })); } }
/** fn(i, angle) at n places on a circle, front to the centre. gap: half-angle kept free in the south (and north when both). */
export function ringOf(B, n, r, fn, o = {}) { for (let i = 0; i < n; i++) { const a = TAU * (i + (o.off ?? .5)) / n, s = abs(((a + PI) % TAU) - PI), g = o.gap ?? .22; if (s < g || (o.north !== false && PI - s < (o.gapN ?? .26))) continue; B.at(sin(a) * r, gy(B, sin(a) * r, cos(a) * r), cos(a) * r, a + PI, () => fn(i, a)); } }
/** Real height of the land here (within reason), so big things outside the floor stand on it. */
export const gy = (B, x, z) => (B.ground ? clamp(B.ground(x, z), -5, 3) : 0);
/** Leaning crystal or rock spike with n sides: base r, height h, bends towards +z by lean. */
export function spike(B, s, r, h, o = {}) { const n = o.n || 6, sd = o.sd ?? B.rr(0, 9); B.surf(s, n, o.m || 6, (u, v) => { const a = TAU * round(u * n) / n + (o.twist || 0) * v, k = (1 - Math.pow(v, o.pow || 1.6)) * (1 + .16 * noise(sd + a, v * 3)) * (v < .02 ? 1.15 : 1) + (o.tip || 0) * v; return [sin(a) * r * k, v * h - (o.sink ?? .8), cos(a) * r * k + (o.lean || 0) * h * v * v]; }, { su: TAU * r, sv: h, flat: true }); if (o.solid !== false) B.post(0, 0, r * .95, h * .8); }
/** Rib or root: a big curved tube from the ground up, over and down again. pts in local metres. */
export function limb(B, s, pts, r0, r1, o = {}) { const n = o.n || 12, Q = []; for (let i = 0; i <= n; i++) { const t = i / n * (pts.length - 1), k = min(pts.length - 2, Math.floor(t)), f = t - k, a = pts[max(0, k - 1)], b = pts[k], c = pts[k + 1], d = pts[min(pts.length - 1, k + 2)]; Q.push([0, 1, 2].map((q) => .5 * (2 * b[q] + (c[q] - a[q]) * f + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * f * f + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * f * f * f))); } B.tube(s, Q, (t) => (o.mid ? lerp(r0, r1, abs(t * 2 - 1)) : lerp(r0, r1, t)) * (1 + (o.knob || 0) * sin(t * 40)), o.seg || 9); return Q; }
/** The way in: two marker stones with lamps, small steps. */
export function entry(B, K, F, cls, o = {}) { for (const q of [-1, 1]) W.ringPost(B, K, q * 4.2, F + 4, 0, cls, { y: gy(B, q * 4.2, F + 4), h: 3.4, r: .75, big: 1, stone: o.stone, foot: o.foot, glow: o.glow }); }
export { S, V, TAU, PI, sin, cos, abs, min, max, sqrt, hypot, round, lerp, clamp, noise, W, P };
