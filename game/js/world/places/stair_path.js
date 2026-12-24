// The Stair to the Stars: where every stone hangs. Plain numbers, no shapes, so that tests can read it too.
// The way starts one step beyond the lip of Starisle, runs out over the sea, turns one and a half times and ends at the rim of the great flat stone.
// Frame of the place: x and z as in the world, zero = the middle of the first stone, y 0 = 399.5 m.
import { rng } from '../../util.js';
const { sin, cos, PI, min, max, hypot, atan2 } = Math;

/** The top of the great stone, above the first one. */
export const TOP = 250.5;
const H0 = atan2(.807, -.59);
// kind, length, width, rise from one end to the other, gap to the stone before, k = how much of the climbing the step before it takes (1 usual), side = metres beside the line
const LOW = [
  ['meadow', 8.6, 9, .5, 0, 0], ['rock', 9, 7.6, 3.2, 1.7, .9, -1.7], ['paving', 9.4, 8.6, 2.2, 1.7, .9, -3.5], ['rock', 8, 6.8, 3.0, 1.8, 1, -4.7],
  ['seabed', 9.8, 8.8, 2.9, 1.7, 1, -4.9], ['rock', 8.6, 7, 3.3, 1.8, 1, -4.2], ['snow', 10.4, 9.4, 3.2, 1.7, 1, -3], ['rock', 8.4, 7.4, 3.1, 1.8, 1, -1.4],
  ['sill', 7, 5.6, 0, 1.6, 1], ['rock', 9.4, 7.2, 3.5, 1.8, 1, .6], ['cinder', 9, 8.4, 2.8, 1.7, 1], ['rock', 6, 6.2, 1.8, 1.6, 1.6, -.8],
  ['hill', 18, 16, 4.6, 1.8, 1, 1], ['rock', 8.4, 6.8, 3.1, 1.2, .9, -.5], ['pier', 9.6, 4.6, 0, 1.5, 1], ['rock', 9, 7, 3.4, 1.7, 1, .7],
  ['tiny', 5.8, 6.6, .3, 1.5, .95, .4], ['rock', 8.6, 7.2, 3.3, 1.8, 1, -.7], ['forest', 9.8, 8.8, 3, 1.7, 1, -.5], ['chip', 3.8, 3.8, .5, 1.5, .8, .6],
  ['chip', 3.6, 3.6, .4, 1.8, .85, -.6], ['giant', 18.5, 17, 5, 2.1, .9], ['rock', 8.6, 6.8, 3.3, 1.8, 1, .8], ['flight', 8.4, 3, 4, 1.5, .95],
  ['rock', 9, 7, 3.4, 1.7, 1, -.7], ['last', 16, 15, 1.8, 1.8, 1],
];
const P = (l = 5, g = 1.6, k = 1, side = 0) => ['calm', l, l, 0, g, k, side], T = (side = 0, l = 10.4, h = 3.7) => ['tongue', l, 5.4, h, 1.7, 1, side], C = (s, l = 47, h = 17.2) => ['rib', l, 5.6, h, 1.9, .8, s];
const HIGH = [
  P(5.4, 1.8), P(5, 1.7, 1, .7), T(-.5), P(4.8, 1.6, 1, .6), P(5.6, 1.7), T(-.4), C(1), P(5.2, 1.7), T(.6), P(5, 1.7, 1.55, -.5), T(-.5, 9.6, 3.4), C(-1, 44, 16.2),
  P(5, 1.6), P(5.6, 1.7, 1, .7), T(-.5), P(5, 1.6), ['wide', 14, 14, 0, 1.8, 1], P(5, 1.7), T(.6), P(5, 1.7, 1.55, .5), C(1, 48, 17.6), P(5, 1.6), T(-.6), P(4.8, 1.6, 1, .5), T(.3, 9.8, 3.5),
  C(-1, 46, 16.8), P(5, 1.6), T(.6), P(5.2, 1.6, 1, -.6), T(0), C(1, 46, 16.8), P(5, 1.7, 1, -.5), P(5.2, 1.6, 1, .5), T(-.4), P(5.4, 1.6),
];
const TURN = 8.6, R1 = 92; // the first metres run almost straight out to sea
function line() {
  const L = [...LOW, ...HIGH], inner = L.reduce((a, q) => a + q[3], 0), ks = L.reduce((a, q) => a + q[5], 0) + .95, step = (TOP + .95 - inner) / ks, r = rng(77); let s = -L[0][1] / 2, y = -.95; const out = [];
  const total = L.reduce((a, q) => a + q[1] + q[4], 0), kap = TURN / (total - R1 * .6), head = (q) => H0 + kap * (q < 0 ? 0 : q < R1 ? .4 * q * q / R1 : .4 * R1 + (q - R1)), pos = [], ds = .25;
  { let x = 0, z = 0; pos.push([0, 0]); for (let q = 0; q < total + 60; q += ds) { const h = head(q); x += sin(h) * ds; z += cos(h) * ds; pos.push([x, z]); } }
  const at = (q) => { if (q < 0) return [sin(H0) * q, cos(H0) * q]; const i = min(pos.length - 2, q / ds | 0), k = q / ds - i; return [pos[i][0] + (pos[i + 1][0] - pos[i][0]) * k, pos[i][1] + (pos[i + 1][1] - pos[i][1]) * k]; };
  for (const [i, [kind, len, w, rise, gap, k, side = 0]] of L.entries()) {
    s += gap; y += step * k; const m = s + len / 2, h = head(m), c = at(m), sd = kind === 'rib' ? 0 : side; out.push({ i, kind, len, w, rise, gap, step: step * k, x: c[0] - cos(h) * sd, z: c[1] + sin(h) * sd, y: y + rise / 2, yaw: h + (kind === 'rock' ? (r() - .5) * .5 : 0), side, s0: s, s1: s + len, seed: 3 + i * 7.31 });
    s += len; y += rise;
  }
  const h = head(s), e = at(s), R = 43, g = 1.2; return { stones: out, at, head, step, total, top: { x: e[0] + sin(h) * (R + g), z: e[1] + cos(h) * (R + g), y: TOP, yaw: h } };
}
export const WAY = line();
/** Middle line of a rib (a long curved stone): t 0..1 -> [x, y, z, half width], place coordinates. */
export function rib(st, t) { const q = st.s0 + st.len * t, p = WAY.at(q), h = WAY.head(q), b = st.side * 5.2 * sin(t * PI), w = st.w / 2 * (.56 + .44 * Math.pow(max(0, sin(t * PI)), .7)) * (1 + .07 * sin(q * .62 + st.seed)); return [p[0] - cos(h) * b, st.y + st.rise * (t - .5), p[1] + sin(h) * b, w]; }
void hypot;
