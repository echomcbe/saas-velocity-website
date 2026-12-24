// For people who come close: things that stopped in the middle, and one shadow that goes its own way.
import { S } from './kit/layers.js';
import { V, TAU, PI, sin, cos, max, lerp, sstep, noise, atan2 } from './kit/mesh.js';
import { SEA } from './wave_water.js';
import { stone } from './wave_shore.js';

const leaf = (l, c, o = {}) => S(l, c, { kind: 'leaf', jit: .06, ...o });
/** A soft dark hollow in the sand: long along yaw. */
const dent = (B, x, z, yaw, w, l, c = '#4c443c', a = .8) => { const s = leaf('dirt', c), n = 12, y = (px, pz) => B.ground(px, pz) + .16, b = B.use(s).n; B.ca = 255 * a; B.v(x, y(x, z), z, 0, 1, 0, x, z); for (const [q, k] of [[.7, a], [1.1, .1]]) for (let i = 0; i < n; i++) { const t = i / n * TAU, u = sin(t) * w * q, v = cos(t) * l * q, px = x + cos(yaw) * u + sin(yaw) * v, pz = z - sin(yaw) * u + cos(yaw) * v; B.ca = 255 * k; B.v(px, y(px, pz), pz, 0, 1, 0, px, pz); } for (let i = 0; i < n; i++) { const j = (i + 1) % n; B.tri(b, b + 1 + i, b + 1 + j); B.tri(b + 1 + i, b + 1 + n + i, b + 1 + j); B.tri(b + 1 + j, b + 1 + n + i, b + 1 + n + j); } B.ca = 255; };
/** A line drawn in sand with a stick. */
const groove = (B, pts, w = .035) => { for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]); dent(B, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, atan2(b[0] - a[0], b[1] - a[1]), w, l * .62, '#40382f', .85); } };

export function small(B) {
  const G = (x, z) => B.ground(x, z);
  // 1. somebody walked from the fire towards the water, and is not there any more
  const F = [-33, 6]; for (let i = 0; i < 17; i++) { const t = i / 16, x = lerp(F[0] - 1.4, -45, t) + 1.2 * sin(t * 3), z = lerp(F[1] + 1.2, 25, t), yaw = atan2(-10 + 3.6 * cos(t * 3), 18), s = i % 2 ? 1 : -1; dent(B, x + cos(yaw) * .14 * s, z - sin(yaw) * .14 * s, yaw, .07, .16); }
  // 2. the fire: its flame stands, and so do the sparks over it
  { const [x, z] = F, y = G(x, z), st = S('rock', '#6a6474'), wood = S('bark', '#4a3a34'), fl = [S('plaster', '#ff7a24', { glow: 'window', power: 1, jit: 0 }), S('plaster', '#ffc65a', { glow: 'window', power: 1.3, jit: 0 })]; for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; stone(B, x + sin(a) * .62, y - .06, z + cos(a) * .62, .15 + .05 * noise(i, 2), .24, { n: 7, m: 4, solid: false }); } for (let i = 0; i < 5; i++) { const a = i * 1.26; B.tube(wood, [[x + sin(a) * .48, y + .06, z + cos(a) * .48], [x - sin(a) * .05, y + .36, z - cos(a) * .05]], .05, 5); }
    for (const [k, r, h, ox, oz] of [[0, .2, 1, 0, 0], [0, .13, .7, .16, .06], [0, .11, .56, -.14, .1], [1, .1, .6, .03, .02]]) B.surf(fl[k], 9, 9, (u, v) => { const a = u * TAU, q = r * Math.pow(sin(Math.PI * (.1 + .9 * v)), .8) * (1 - v * .55) * (1 + .25 * sin(a * 2 + v * 4)); return [x + ox + sin(a) * q + .12 * sin(v * 5 + ox * 9) * v, y + .14 + h * v, z + oz + cos(a) * q + .07 * cos(v * 6) * v]; }, { wrap: true });
    for (let i = 0; i < 16; i++) B.ball(fl[1], x + B.rr(-.3, .3), y + .9 + 1.7 * B.r(), z + B.rr(-.3, .3), .014, 4); B.lamp(x, y + .7, z, '#ff9a48', 9, .9); B.beam(wood, [x - 1.5, y + .16, z - 1.1], [x + .3, y + .16, z - 1.6], .32); B.spot('fire', x, y, z + 1.6, { yaw: PI }); }
  // 3. a line somebody began to write in the sand; the stick is still falling
  { const x = -38, z = 17.5, H = (i, a) => a.map(([p, q]) => [x + i * .5 + p * .34, z - q * .5]); for (const [i, a] of [[0, [[0, 0], [0, 1]]], [0, [[0, 1], [.5, .45], [1, 1]]], [0, [[1, 1], [1, 0]]], [1, [[.1, 0], [.5, 1], [.9, 0]]], [1, [[.25, .4], [.75, .4]]], [2, [[.1, 0], [.1, 1], [.8, .75], [.15, .5], [.85, 0]]], [3, [[.1, 0], [.12, 1]]]]) groove(B, H(i, a)); const p = H(3, [[.12, 1.02]])[0]; B.tube(S('bark', '#7a6a5a'), [[p[0], G(p[0], p[1]) + .22, p[1]], [p[0] + .5, G(p[0], p[1]) + .95, p[1] - .22]], .018, 5); B.spot('line', x + .9, G(x, z), z + 1.6, { yaw: PI }); }
  // 4. a shell: one half alive with colour, one half stone
  { const x = 38, z = 20, y = G(x, z) + .12, a0 = S('shell', '#e0a48e', { scale: .4 }), a1 = S('rock', '#77727c', { scale: .4 }), W = (o, n) => (u, v) => { const t = lerp(o, n, v) * TAU, q = .52 * Math.exp(-.2 * t), a = u * TAU, r = q * .52 * (1 + .06 * sin(t * 9)); return [x + cos(t) * (q * .62 + r * cos(a)), y + .24 + sin(t) * (q * .62 + r * cos(a)), z + r * sin(a) + .02 * t]; }; B.surf(a0, 12, 34, W(0, 1.25), { wrap: true, both: true, tint: (u, v) => .86 + .3 * (sin(v * 70) > .3 ? 1 : 0) }); B.surf(a1, 12, 40, W(1.25, 3), { wrap: true, both: true }); stone(B, x - .3, y - .22, z - .1, .55, .36, { n: 9, m: 5, solid: false, c: '#77727c' }); B.spot('shell', x, y, z + 1.6, { yaw: PI }); }
  // 5. the needle, and its shadow: the only thing here that moves, and it does not ask the sun
  { const x = -47, z = 33, y = G(x, z); stone(B, x, y - .5, z, .82, 5.6, { sd: 31, p: 3.2, wide: 1, sz: .42, n: 14, m: 16, lx: .13, lz: -.05, c: '#978a96' }); let top = y; for (let i = 0; i < 24; i++) for (const r of [2, 5, 8]) top = max(top, G(x + sin(i / 24 * TAU) * r, z + cos(i / 24 * TAU) * r)); const sh = leaf('dirt', '#4d463f', { jit: 0 }); B.mover(x, top + .22, z, { type: 'spin', axis: [0, 1, 0], speed: -.012 }, () => B.surf(sh, 4, 22, (u, v) => { const l = v * 8.6, w = lerp(.78, .1, Math.pow(v, .8)) * (1 + .12 * noise(v * 6, 3)); return [(u - .5) * 2 * w, 0, l]; }, { both: true, fade: (u, v) => .82 * sstep(0, .22, .5 - Math.abs(u - .5)) * sstep(1, .9, v) })); }
}
