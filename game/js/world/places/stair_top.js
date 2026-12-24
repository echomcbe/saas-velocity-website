// The great stone at the end of the stair: nearly black, worn into a shallow hollow, broken at the rim. The pieces that broke off still hang over their gaps: this was once one stone.
import { S, mix } from './kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, hypot, atan2, lerp, clamp, sstep, noise } from './kit/mesh.js';
import { skin, rgb } from './stair_shapes.js';
import { opening } from './stair_far.js';

// bites out of the rim: [direction from the middle (0 = away from the stair), half width, depth], then how its piece hangs: [up, out, tilt outwards edge up, roll]
const BITE = [[.43, .37, 8.2, 17, 7, 1.0, .13], [1.2, .1, 4, 1.6, 4, .3, -.14], [1.85, .13, 5, 4.6, 5.5, .5, .2], [-.42, .1, 4.2, 3, 3.4, .42, -.2], [-1.12, .19, 7, 6.5, 6, .72, -.16], [-1.8, .08, 3.4, -1, 2.6, -.2, .12], [-2.42, .11, 4.4, 1.2, 5, .26, .2]];
const dir = (a, b) => { let d = (a - b) % TAU; if (d > PI) d -= TAU; if (d < -PI) d += TAU; return d; }, H = 3.4, LOWEST = 2.3;
const STEP = TAU / 72, jag = (a, s) => { const g = ((a % TAU) + TAU) % TAU / STEP, i = Math.floor(g), f = g - i, k = (n) => { const q = sin((n % 72) * 78.233 + s * 12.9898) * 43758.5; return (q - Math.floor(q)) * 2 - 1; }; return lerp(k(i), k(i + 1), f); }; // broken edges are straight pieces with corners
const whole = (a) => 45.6 + 1.3 * noise(cos(a) * 1.6 + 3, sin(a) * 1.6) + .9 * noise(cos(a) * 5, sin(a) * 5 + 9) + .35 * noise(cos(a) * 17, sin(a) * 17) + .9 * jag(a, 1);
const bitten = (a) => { let r = whole(a); for (const [b, w, d] of BITE) { const q = abs(dir(a, b)) / w; if (q < 1) r -= d * Math.pow(1 - q * q, .45) + 1.1 * jag(a, 5) * min(1, 3 * (1 - q)); } return r - sstep(.16, .02, abs(dir(a, PI))) * (whole(a) - 43); }; // the stair arrives at PI
/** The ground: a hollow, 2.3 m lower in the middle than at the rim. */
export const ground = (r) => -LOWEST * (1 - sstep(9, 41, r));
const wave = (x, z) => .55 * sin(x * .19 + 1.6 * noise(x * .03, z * .03 + 2) + z * .07) + .45 * sin(z * .16 - x * .05 + 2 * noise(x * .025 + 7, z * .025)); // long shallow waves, -1..1
const SKIN = S('plaster', '#ffffff', { scale: 5, jit: 0 }), BREAK = S('rock', '#ffffff', { scale: .9, jit: 0 }), COLD = S('plaster', '#a9bbe6', { glow: 'lamp', power: .26, jit: 0, raw: true });
const NIGHT = '#161228', ASH = '#272138', RIMC = '#8b93b8';
function worn(x, z, e) { const w = wave(x, z), k = noise(x * .06 + 4, z * .06) * .5 + .5, bed = sstep(9, 0, abs(hypot(x - 1.5, z - 13) - 9)) * sstep(-1.2, .5, sin(atan2(x - 1.5, z - 13) - .6)) * (.5 + .5 * noise(x * .14, z * .14)); return mix(mix(mix(NIGHT, ASH, k * .25 + .9 * sstep(-.5, 1, w)), '#403b4c', max(0, bed) * .6), RIMC, sstep(.7, .1, e) * .6); }
/** The rim stands up a little, where the break lifted it; not where one arrives. */
const crest = (a, r, R) => (.3 + .5 * sstep(2.2, 1.2, abs(dir(a, 0)))) * sstep(R - 1.5, R - .25, r) * (.75 + .5 * jag(a, 9)) * sstep(.16, .3, abs(dir(a, PI)));
/** Point on the unbroken stone: a, r -> x, y, z */
const top = (a, r) => { const x = sin(a) * r, z = cos(a) * r; return [x, ground(r) + .05 * wave(x, z) * sstep(43, 38, r), z]; };
const nor = (x, z) => { const e = .4, g = (p, q) => ground(hypot(p, q)) + .17 * wave(p, q), a = (g(x - e, z) - g(x + e, z)) / (2 * e), b = (g(x, z - e) - g(x, z + e)) / (2 * e), l = hypot(a, 1, b); return [a / l, 1 / l, b / l]; };
const line = (B, s, a0, a1, R, y, h, n) => B.surf(s, n, 1, (u, v) => { const a = lerp(a0, a1, u), r = R(a) + .02; return [sin(a) * r, y + h * v, cos(a) * r]; }, { both: true });

/** One broken off piece: exactly what is missing in its gap, with the same top. Hung up a little, tilted so that one sees it. */
function piece(B, [b, w, d, up, out, tilt, roll], i) {
  const big = i === 0, m = whole(b) - d * .5, nu = big ? 48 : 20, nv = big ? 8 : 5, A = (u) => b - w + 2 * w * u, In = (u) => bitten(A(u)) + .05, Out = (u) => whole(A(u)) + (big ? 13 : 2.4) * Math.pow(max(0, sin(u * PI)), .5) + (big ? 3 : 1.2) * jag(A(u) * (big ? 1.6 : 3), 3 + i) * min(1, 5 * min(u, 1 - u)), th = (u, v) => (big ? 3.6 : 2.3) * (.75 + .3 * noise(u * 5, v * 4 + i)) * Math.pow(max(.02, sin(clamp(u * .96 + .02) * PI)), .35);
  const loc = (a, r, y) => { const x = sin(a) * r, z = cos(a) * r, X = x * cos(b) - z * sin(b), Z = x * sin(b) + z * cos(b) - m; return [X, y, Z]; };
  B.at(sin(b) * (m + out), up, cos(b) * (m + out), b, () => { const T = (u, v) => loc(A(u), lerp(In(u), Out(u), v), 0), U = (u, v) => { const p = T(lerp(.03, .97, u), lerp(.06, .92, v)); return [p[0], -th(u, v) - .4 * sin(v * PI), p[2]]; };
    skin(B, SKIN, nu, nv, T, { flip: true, pl: 1, nrm: () => [0, 1, 0], col: (u, v, p) => { const e = min(v, 1 - v, u * 2, 2 - u * 2) * (big ? 14 : 6); return worn(p[0] + i * 9, p[2] + m, e); } });
    skin(B, BREAK, nu, nv, U, { su: big ? 32 : 9, sv: big ? 18 : 6, col: (u, v, p) => { const q = .8 + .3 * noise(p[0], p[2]); return rgb('#3a3546').map((n) => n * q); } });
    for (const [s, F, fl] of [[0, (u, v) => [T(u, 0), U(u, 0), v], 0], [1, (u, v) => [T(u, 1), U(u, 1), v], 1]]) { skin(B, BREAK, nu, 2, (u, v) => { const [p, q] = F(u, v); return [lerp(p[0], q[0], v), lerp(p[1], q[1], v), lerp(p[2], q[2], v)]; }, { flip: !!fl, both: 1, su: big ? 21 : 9, sv: 3, col: (u, v, p) => { const q = .85 + .35 * noise(p[0] * 1.3, p[1] * 2 + s); return mix('#5f5a72', '#2e2a3a', v).map((n) => n * q); } }); B.surf(COLD, nu, 1, (u, v) => { const p = F(u, 0)[0]; return [p[0], -.12 + .1 * v, p[2] + (s ? .03 : -.03)]; }, { both: true }); }
  }, 1, -tilt, roll);
}
export function great(B) {
  const nu = 144, n = 30; { B.use(SKIN); const b = B.k.n, sv = [B.cr, B.cg, B.cb]; for (let i = 0; i <= n; i++) for (let k = 0; k < nu; k++) { const a = k / nu * TAU, q = i / n, R = bitten(a), r = R * Math.pow(q, .8), p = top(a, r), c = worn(p[0], p[2], R - r), m = nor(p[0], p[2]); p[1] += crest(a, r, R); [B.cr, B.cg, B.cb] = c; B.v(p[0], p[1], p[2], m[0], m[1], m[2], p[0], p[2]); if (i) { const j = b + i * nu, d = (k + 1) % nu; B.tri(j - nu + k, j + k, j - nu + d); B.tri(j - nu + d, j + k, j + d); } } [B.cr, B.cg, B.cb] = sv; }
  // cold light along the broken edge
  line(B, COLD, 0, TAU, bitten, -.13, .11, 288); B.surf(COLD, 288, 1, (u, v) => { const a = u * TAU, R = bitten(a), r = R - .3 + .02 * v; return [sin(a) * r, crest(a, r, R) - .02 + .075 * v, cos(a) * r]; }, { both: true });
  // the break, sharp and paler; below it the stone is smooth again and hangs down like the belly of something asleep
  const hh = (a) => H + .9 * noise(cos(a) * 3, sin(a) * 3 + 2), bk = (a, v) => { const r = bitten(a) * (1 - .03 * v + .012 * noise(a * 30, v * 6) * sin(v * PI)); return [sin(a) * r, -v * hh(a), cos(a) * r]; };
  skin(B, BREAK, 200, 4, (u, v) => bk(u * TAU, v), { wu: 1, flip: true, su: 90, sv: 3, col: (u, v) => { const k = .9 + .3 * noise(u * 90, v * 5); return mix('#6a6580', '#332e42', v * .9).map((c) => c * k); } });
  skin(B, SKIN, nu, 14, (u, v) => { const a = u * TAU, e = bk(a, 1), q = 1 - Math.pow(v, 1.15), s = Math.pow(max(0, 1 - q * q), .62), r = hypot(e[0], e[2]) * q; return [sin(a) * r + 3 * v * v, lerp(e[1], -H, sstep(0, .2, v)) - 15.5 * s, cos(a) * r - 4 * v * v]; }, { wu: 1, flip: true, su: 60, sv: 30, col: (u, v, p) => mix('#2a2534', '#15111f', sstep(.05, .9, v)).map((c) => c * (1 + .12 * noise(p[0] * .09, p[2] * .09))) });
  for (const [i, q] of BITE.entries()) piece(B, q, i);
  // crumbs between a gap and its piece
  for (let i = 0; i < 30; i++) { const [b, w, d, up, out] = BITE[[0, 0, 4, 2, 0, 6, 4, 1][i % 8]], a = b + w * 1.05 * sin(i * 4.7), t = .1 + .8 * ((i * 5) % 7) / 7, r = whole(a) - d * .5 + out * t, s = .12 + .6 * Math.pow(((i * 11) % 9) / 9, 2); skin(B, BREAK, 7, 4, (u, v) => { const e = u * TAU, p = v * PI, k = s * (1 + .3 * noise(i + sin(e) * 2, v * 3 + cos(e))); return [sin(a) * r + sin(p) * sin(e) * k, up * t * .8 - .3 + 1.1 * sin(i * 2.9) - cos(p) * k * .7, cos(a) * r + sin(p) * cos(e) * k * 1.3]; }, { wu: 1, col: () => rgb('#4d485e') }); }
  // the floor: rings of short slopes that follow the hollow, up to the broken edge
  const M = 72, Z = [0, 9, 17, 25, 33, 41]; B.disc(0, 0, 9.6, -LOWEST); for (let i = 0; i < M; i++) { const a = TAU * i / M, R = min(bitten(a - .02), bitten(a), bitten(a + .02)); for (let k = 1; k < 5; k++) { const r0 = Z[k], r1 = Z[k + 1]; for (const h of [0, 1]) { const s0 = lerp(r0, r1, h / 2), s1 = min(R, lerp(r0, r1, (h + 1) / 2)); if (s1 <= s0) continue; const m = (s0 + s1) / 2; B.floor(sin(a) * m, cos(a) * m, TAU * s1 / M * 1.12, s1 - s0 + .06, ground(s0), { y1: ground(s1), yaw: a }); } } }
  for (let i = 0; i < 180; i++) { const a = TAU * i / 180, R = bitten(a); if (R > 41) { const m = (41 + R) / 2; B.floor(sin(a) * m, cos(a) * m, TAU * R / 180 * 1.15, R - 41 + .1, 0, { yaw: a }); } B.floor(sin(a) * (R - .75), cos(a) * (R - .75), TAU * R / 180 * 1.15, 1.5, ground(R - 1.5), { y1: ground(R) + crest(a, R, R) * .92, yaw: a }); }
  B.post(0, 0, 36.6, 3, -5.2); for (let i = -4; i <= 4; i++) { const a = PI + i * .05; B.block(sin(a) * 41, cos(a) * 41, 2.3, 3.4, 2.4, -2.5, a); }
}
function ball(B, x, y, z, r, sd, c) { const n = r > 3 ? 40 : 30; skin(B, SKIN, n, n >> 1, (u, v) => { const a = u * TAU, p = v * PI, d = [sin(p) * sin(a), -cos(p), sin(p) * cos(a)], k = r * (1 + .012 * noise(d[0] * 2 + sd, d[1] * 2 + d[2])); return [x + d[0] * k, y + d[1] * k, z + d[2] * k]; }, { wu: 1, su: 3, sv: 2, col: (u, v, p) => { const d = [(p[0] - x) / r, (p[1] - y) / r, (p[2] - z) / r]; let q = .86 + .2 * noise(d[0] * 2.2 + sd, d[1] * 2.2 + d[2] * 2); for (let i = 0; i < 9; i++) { const a = i * 2.4 + sd, h = .86 * sin(i * 3.1 + sd), s = Math.sqrt(1 - h * h), e = Math.acos(clamp((d[0] * s * sin(a) + d[1] * h + d[2] * s * cos(a)) / 1.02, -1, 1)), w = .12 + .1 * (i % 4); q *= 1 - .24 * sstep(w, w * .75, e); q *= 1 + .2 * sstep(w * .22, 0, abs(e - w)); } return rgb(c).map((k) => k * q); } }); }
/** Three round moons of stone, its toys: two go their slow way over the rim, one hangs so low that a hand reaches it. */
export function moons(B) {
  B.mover(0, 13, 0, { type: 'spin', axis: [.05, 1, .03], speed: .03, far: 1200 }, () => ball(B, 50, 0, 20, 5.6, 1, '#8d8a99')); B.mover(0, 22, 0, { type: 'spin', axis: [-.05, 1, .07], speed: -.02, far: 1200 }, () => ball(B, -44, 0, 26, 3.5, 5, '#77728a')); ball(B, -25.5, 3.05, 29.5, 2.35, 9, '#9a96a4'); B.post(-25.5, 29.5, 2.1, 4, 1);
}
/** An opening stands low over the rim behind the resting place. Over there it is winter, and the steps go on. */
export function behind(B) { B.at(-3.5, 3.5, 41.6, PI + .1, () => opening(B, 2.6, 'trail', { a0: 2.2 })); B.block(-3.5, 42.4, 4.6, 1.2, 6, 0, .1); }
