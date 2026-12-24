// What lies and hangs round the floor of the Halo: broken arcs of old horn, half sunk, and great stones that never came down. Few, very large, no two alike.
import { S, mix, V, TAU, PI, sin, cos, abs, max, round, floor, lerp, clamp, sstep, noise, skin } from './halo_shapes.js';
import { FLOOR } from './halo_bed.js';
import { HORN, hash, swell } from './halo_horn.js';

/** A piece of an arc, standing in the plane x-y of the caller: circle R round (0, cy), from angle a0 to a1 (0 = +x, PI / 2 = up), thickness T at the start, thinner towards the end. Returns the middle line. */
function arc(B, { R, cy, a0, a1, T, q, low }) {
  const L = abs(a1 - a0) * R, n = round((low ? .9 : 2.6) * L), m = low ? 10 : 18, th = (v) => T * (1 - .74 * v ** 1.15), mid = (v) => { const a = lerp(a0, a1, v); return [cos(a) * R, cy + sin(a) * R, .8 * sin(v * 3 + q)]; };
  const at = (b, v) => { const cb = cos(b), sb = sin(b), e = max(0, 1 - v * L / (T * 1.6)), f = max(0, 1 - (1 - v) * L / (T * 1.3)), rag = (k) => 1.1 * T * abs(noise(cb * 2.2 + k + q, sb * 2.2)) + .5 * T * hash(round(b * 4) + k + q), v2 = v + (e * e * rag(3) - f * f * rag(9)) / L, a = lerp(a0, a1, v2);
    const p = L / (T * 1.05) * (v2 + .55 * v2 * v2) + 1.3 * noise(v2 * 4 + q, 2) + .8 * cb + .2 * noise(cb * 2, sb * 2 + q), i = floor(p), s = swell(p - i), r = th(v) * (1 + .1 * noise(v * 6 + q, 8) + (s - .55) * (.05 + .13 * hash(i + q)) - .1 * max(0, cos(b - 2.2)) ** 9), w = [cos(a) * (R + cb * r), cy + sin(a) * (R + cb * r), .8 * sin(v * 3 + q) + sb * r * 1.08]; return { p: w, s, i, b }; };
  const get = (u, v) => at(u * TAU, v), flip = a1 > a0;
  skin(B, HORN(), m, n, (u, v) => get(u, v).p, { wu: 1, flip, col: (u, v, p) => { const g = get(u, v); let c = mix('#fffaec', '#efdcb6', noise(v * 9 + q, u * 3) * .5 + .5); c = mix(mix(hash(g.i + q) > .5 ? '#a27d4c' : '#cdb084', '#e8d2a6', clamp(g.s * 3)), c, sstep(.02, .5, g.s)); c = mix(c, '#8f9a66', .55 * sstep(3.2, .2, p[1] + 1.2 * noise(u * 5 + q, v * 14))); return mix(c, '#a98455', .5 * (sstep(.06, 0, v) + sstep(.95, 1, v))); }, ao: (u, v, p) => (.62 + .38 * get(u, v).s) * (.55 + .45 * sstep(-.2, 1.6, p[1])), su: 5 * T, sv: L * .05 });
  for (const v of [0, 1]) { const c = mid(v), d = V.norm(V.sub(mid(v ? 1 : .02), mid(v ? .98 : 0))).map((x) => x * (v ? 1 : -1)); skin(B, HORN(), m, 5, (u, w) => { const p = get(u, v).p, k = floor(w * 5 + .01) / 5; return V.add(V.mix(p, c, w), d, -T * .9 * k * (.7 + .5 * noise(u * 9 + q, w * 3))); }, { wu: 1, flip: v ? flip : !flip, col: (u, w) => mix(mix('#fbeccb', '#8a6440', round(w * 5) % 2 * .7), '#4e3424', w * .8), ao: (u, w) => 1 - .6 * w, su: 8, sv: 3 }); }
  for (let k = 0; k <= 26; k++) { const v = k / 26, c = mid(v), r = th(v); if (c[1] < 3 + r && c[1] > -r) B.post(c[0], c[2], r * .95, max(.6, c[1] + r * .7 + .6), -.6); }
}
/** Five arcs, half in the ground, between the gates and never in front of one. [angle in twelfths of the circle, distance, turn, arc] */
export function arcs(B, low) {
  for (const [k, d, yaw, o] of [[1.03, 70, .75, { R: 19, cy: -8, a0: 2.72, a1: .3, T: 4.4, q: 1 }], [4.02, 68, -.5, { R: 27, cy: -17, a0: 2.45, a1: .55, T: 5.2, q: 5 }], [5.98, 74, .3, { R: 11, cy: 1.5, a0: -.4, a1: 1.75, T: 2.9, q: 9 }], [8.05, 70, 1.05, { R: 36, cy: -29.5, a0: 2.2, a1: .75, T: 4, q: 13 }], [9.97, 73, -.8, { R: 15, cy: -2.5, a0: 3.3, a1: 1.05, T: 3.6, q: 17 }]]) {
    const a = TAU * k / 12; B.at(sin(a) * d, FLOOR, cos(a) * d, a + yaw, () => arc(B, { ...o, low }));
  }
}
/** Stones that let go of the ground and forgot to fall. Each turns by itself, slower than you can see at first. Torn off below, a little grass on top. */
export function hanging(B, low) {
  const s = S('rock', '#ffffff', { scale: .8, jit: 0 }); [[.55, 101, 17, 5.2], [2.4, 108, 26, 7.6], [4.55, 99, 13, 3.4], [7.3, 106, 21, 6.2], [9.4, 102, 31, 8.4], [10.6, 112, 15, 3]].forEach(([k, d, y, r], i) => { const a = TAU * k / 12;
    B.mover(sin(a) * d, y, cos(a) * d, { type: 'spin', name: 'hanging', axis: [0, 1, 0], speed: (i % 2 ? -1 : 1) * (.05 - .003 * r), far: 900 }, () => skin(B, s, low ? 16 : 28, low ? 10 : 18, (u, v) => { const b = u * TAU, t = v * PI, x = sin(t) * sin(b), h = -cos(t), z = sin(t) * cos(b), n = 1 + .26 * noise(x * 1.5 + i * 7, z * 1.5 + h) + .12 * noise(x * 4 + i, z * 4 + h * 3); return h > 0 ? [x * r * n, h * r * .3 * n, z * r * .8 * n] : [x * r * n * (1 + .55 * h), h * r * (1.15 + .5 * noise(x * 3 + i, z * 3)) , z * r * .8 * n * (1 + .55 * h)]; }, { wu: 1, col: (u, v, p) => mix(mix('#6d6474', '#c9b9a4', sstep(-r, r * .1, p[1])), '#93a565', sstep(.68, .8, v + .06 * noise(u * 9 + i, v * 4))), ao: (u, v) => lerp(.55, 1, v), su: r * 5, sv: r * 3 })); });
}
