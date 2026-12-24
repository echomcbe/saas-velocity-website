// The body of the great ring over the Halo. It was grown and not built (MYTHICALS.md): one piece from the broken thick end at the upper right all the way round to the broken thin end,
// with growth ridges, long grain, no joint anywhere. Its outer edge follows the same circle as ever (HR in halo.js), so every beam still finds its cut; it gets thinner from the inside.
import { S, mix, V, TAU, PI, sin, cos, abs, min, max, round, floor, lerp, clamp, sstep, noise, skin, pipe } from './halo_shapes.js';
import * as W from './kit/village.js';
import { CLASSES, PAL } from './kit/palette.js';
import { HR, cutAt } from './halo.js';

export const START = 1.02, END = .42 + TAU; // from the top towards the east: where the horn begins and where it breaks off
export const HORN = (o = {}) => S('snow', '#ffffff', { scale: .8, jit: 0, ...o }), hash = (i) => { const k = sin(i * 127.1) * 43758.5; return k - floor(k); };
const cutsOf = () => CLASSES.map((c, i) => { let a = cutAt(i); while (a < START) a += TAU; return a; });
/** One ridge: f 0..1 along it. It swells slowly and falls off short, like the edge of a shell that grew one more year. */
export const swell = (f) => (f < .78 ? sin(f / .78 * PI / 2) ** 1.5 : cos((f - .78) / .22 * PI / 2) ** 1.2);

/** Point of the skin. a: how far round, b: round the section, 0 outside, PI inside, PI / 2 to the south. Also gives what the paint needs. */
function shape(far) {
  const { r, t, d } = HR, C = cutsOf(), rim = r + t / 2;
  return (a, b, off = 0) => {
    const u = clamp((a - START) / (END - START)), s = (a - START) * r, cb = cos(b), sb = sin(b), th = 1.2 - .46 * u ** 1.3, left = (END - a) * r;
    // broken ends: the grain splits, long splinters stay
    const spl = (q) => 3 + 7 * abs(noise(cb * 2.3 + q, sb * 2.3)) + 5 * hash(round(b * 4.5) + q), e0 = clamp(1 - s / 26), e1 = clamp(1 - left / 22); a += (-spl(3) * e0 * e0 + spl(8) * e1 * e1) / r;
    // growth: wide ridges where it is old and thick, close ones towards the thin end, never two the same, bent like the edge of a shell
    const P = (far ? .42 : 1) * 160 * Math.log(18 / (18 - 9.6 * u)) + 1.2 * noise(s * .011, 3) + 1.05 * noise(s * .045, 6) + .1 * noise(s * .3, 12) + (far ? .15 : .5) * cb + .16 * noise(cb * 1.4 + s * .02, sb * 1.4), i = floor(P), f = P - i, rise = swell(f), amp = (.7 + 2.1 * hash(i) ** 1.5) * (.8 + .35 * noise(b * 1.3 + i * 3, s * .05)) * (far ? 1.15 : 1) * th * (1 - .2 * u), big = noise(s * .021, 9);
    const keel = max(0, cos(b - lerp(-.7, .8, u))) ** 5, groove = max(0, cos(b - lerp(-.7, .8, u) - 1.25)) ** 14 + max(0, cos(b - lerp(-.7, .8, u) + 1.15)) ** 14;
    const k = 1 + .09 * keel - .06 * groove + .07 * big - .13 * clamp(noise(s * .16, cb * 2.4 + sb * 1.7 + 5) * 2.4 - .9), h = t / 2 * th, rc = rim - h, w = d / 2 * th * 1.12; // round: an egg on its side, never a plank
    let R = rc + cb * (h * k + (rise - .55) * amp + off), Z = sb * (w * k + (rise - .55) * amp * 1.1 + off) + 2.4 * sin(a * 1.7 + 1), bite = 0, near = 9, who = -1, step = 0, deep = 0;
    // the twelve places where something is missing: torn out down to the core, sheath after sheath, each one split a little further back than the one below it
    for (let c = 0; c < 12; c++) {
      const q = (a - C[c]) * r + 1.6 * noise(Z * .16 + c * 5, 2); if (abs(q) > 24) continue; const wd = q > 0 ? 12.5 + 3 * sin(c * 2.1) : 13 - 3 * sin(c * 1.3 + 1), g = 1 - abs(q) / (wd * (1 + .16 * noise(sb * 5 + c * 3, q > 0 ? 1 : 7) + .1 * noise(sb * 13 + c, q > 0 ? 4 : 2))); near = min(near, abs(q) / wd); who = c; if (g <= 0) continue;
      const D = min(17 + 2 * sin(c * 1.7), h * 1.42), n = far ? 3 : 5, k2 = min(1, g * 1.45) * n, st = floor(k2), fr = k2 - st, l = (st + sstep(0, .34, fr)) / n, dd = D * l + (far ? 0 : .5 * noise(q * .9 + c, Z * .5) * l); // steps: a cliff, then the next sheath
      if (R > rim - dd) { bite = clamp(l * 3); deep = l; step = fr; R = rim - dd + off; }
    }
    return { p: [sin(a) * R, HR.y + cos(a) * R, HR.z + Z], u, s, rise, i, f, bite, near, who, e: max(e0, e1), groove, R, step, deep, b, far };
  };
}
/** Old ivory: warm white where wind and sun polish it, brown only where nothing reaches. */
const paint = (q, b) => {
  const n = noise(q.s * .013, b * 1.3) * .5 + .5, y = q.p[1], fib = noise(b * 24 + q.i * .3, q.s * .03) * .5 + .5; let c = mix('#fffdf4', '#fff3d8', n); c = mix(c, '#f2dcb0', .4 * sstep(.75, 1, q.u) * n); c = mix(c, '#f0dcb4', .3 * fib);
  c = mix(c, mix(mix(hash(q.i + 7) > .45 ? '#a27d4c' : '#c8a878', '#ecd6aa', clamp(q.rise * 3)), c, sstep(.08, .42, q.rise)), q.far ? .6 : 1); if (hash(q.i + 40) > .8) c = mix(c, '#ead2a0', .3); c = mix(c, '#b08c5c', .35 * q.groove);
  c = mix(c, '#a0a67a', .5 * sstep(60, 2, y) * sstep(.4, .8, noise(q.s * .06, b * 2 + 4) * .5 + .55)); c = mix(c, '#6f8a45', .85 * sstep(17, 1, y + 7 * noise(q.s * .11, b * 3)) * sstep(.25, .6, noise(q.s * .2, b * 4 + 2) * .5 + .5 + .3 * (1 - q.rise))); if (q.near < 1.35) c = mix(c, '#c8a26a', .45 * sstep(1.35, 1, q.near));
  if (!q.bite) return c; const core = mix(mix('#fbeccb', '#d8b078', clamp(q.deep * 1.5)), '#4e3424', sstep(.45, 1, q.deep)); return mix(core, '#5c3e28', .55 * sstep(.34, 0, q.step) * (q.deep < .98 ? 1 : 0)); // every sheath has a pale edge and a dark foot
};
export function great(B, far) {
  const at = shape(far), { r } = HR, C = cutsOf(), n = far ? 560 : 1240, m = far ? 14 : 30, L = (END - START) * r; let last, key = ''; const get = (u, v) => { const k = u + '|' + v; if (k !== key) { key = k; last = at(lerp(START, END, v), u * TAU); } return last; };
  // vertices sit closer on the outer side, where the bites are. The pieces keep the chunks of the kit small enough to be culled
  const bend = (u) => u - .055 * sin(u * TAU), parts = far ? 1 : 10;
  for (let k = 0; k < parts; k++) skin(B, HORN(), m, round(n / parts), (u, v) => get(bend(u), (k + v) / parts).p, { wu: 1, col: (u, v) => paint(get(bend(u), (k + v) / parts), bend(u) * TAU), ao: (u, v) => { const q = get(bend(u), (k + v) / parts); return q.bite ? clamp(1 - .7 * q.deep, .35, 1) : clamp(.7 + .5 * q.rise - .12 * q.groove, .6, 1); }, su: 92, sv: L * .06 / parts, raw: 1, v0: L * .06 * k / parts }); // drawn out sixteen times: the grain runs along the horn
  // broken ends: sheath in sheath, and a core that was once alive
  for (const [a, f] of [[START, 1], [END, -1]]) { const mid = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => at(a, i * PI / 4).p).reduce((x, p) => V.add(x, p, 1 / 8), [0, 0, 0]), T = [cos(a) * f, -sin(a) * f, 0]; skin(B, HORN(), far ? 14 : 30, far ? 5 : 15, (u, v) => { const p = at(a, bend(u) * TAU).p, q = V.mix(mid, p, v), k = v * 5, st = floor(k) + sstep(.6, 1, k - floor(k)), w = v === 1 ? 0 : (5 - st) * 2.6 + 3.2 * noise(u * 13 + st, v * 6) * sin(v * PI); return V.add(q, T, w); }, { wu: 1, flip: f < 0, col: (u, v) => mix(mix('#6d4f35', '#fbeccb', .5 + .5 * sin(v * 31)), '#7a583a', .6 * (1 - v)), ao: (u, v) => .45 + .55 * v, su: 60, sv: 16 }); }
  // the light that is still in it: along the inner side, where the horn is thin, between the ridges
  { const g = HORN({ glow: 'pulse', power: 1.9 }), k = far ? 300 : 700; skin(B, g, 4, k, (u, v) => { const a = lerp(START + .05, END - .06, v), w = .2 + .16 * (noise(v * 26, 4) * .5 + .5) + .05 * noise(v * 120, 1); return at(a, PI + (u - .5) * 2 * w + .12 * noise(v * 15, 8), far ? .8 : .22).p; }, { col: (u, v) => { const q = at(lerp(START + .05, END - .06, v), PI), e = sin(u * PI); return mix('#5a4326', '#ffe6b0', e * e * (.35 + .65 * (1 - q.rise)) * (.55 + .45 * (noise(v * 40, 2) * .5 + .5)) * sstep(0, .02, v) * sstep(1, .98, v)); }, su: 9, sv: L }); }
  // where something is missing its light still sits, deep in the core and in the cracks that run on from there. A little of it is there before any gate is lit
  C.forEach((c, i) => { const s = W.SEAM(CLASSES[i], '#6a4a30', { layer: 'plaster', gate: true, power: 3.4 }), glow = PAL[i], ember = S('dirt', glow, { glow: 'lamp', power: .65, jit: 0, ph: i });
    skin(B, s, far ? 6 : 16, far ? 5 : 12, (u, v) => { const q = (v - .5) * 2, w = (3.6 + 1.6 * noise(u * 5, i) + .9 * noise(u * 17, i + 3)) * (1 - .25 * abs(u * 2 - 1)); return at(c + q * w / r, (u - .5) * 2.1, .28).p; }, { su: 14, sv: 12, col: (u, v) => mix('#4e3424', '#8a6440', noise(u * 9, v * 5) * .5 + .5) });
    if (!far) skin(B, ember, 12, 5, (u, v) => at(c + (v - .5) * (2.2 + 1.2 * noise(u * 7, i)) / r, (u - .5) * 1.7 + .05 * sin(v * 9), .45).p, { su: 6, sv: 3, col: (u, v) => mix('#4e3424', glow, .75 * sin(u * PI) * sin(v * PI) ** .6 * (.6 + .4 * noise(u * 11, v * 4))) });
    if (!far) for (const z of [-1, 1]) for (const e of [-1, 1]) { const len = 15 + 6 * sin(i * 3 + z + e * 2), b0 = z * (.3 + .22 * hash(i * 7 + z + e * 3)); skin(B, s, 2, 34, (u, v) => { const q = e * (10.5 + len * v), b = b0 + z * (.5 * v + .1 * noise(v * 7 + i, e + z) + .035 * noise(v * 23 + i, z)) + (u - .5) * .075 * (1 - v) ** .7; return at(c + q / r, b, .07).p; }, { flip: e < 0, su: 1, sv: len, col: (u) => mix('#a27c50', '#4a3322', u === .5 ? 1 : 0) }); } }); // cracks: flat in the skin, from the lip of the bite on into the horn
}
/** A curved piece of the sheath. Half as long as `k` along x, half as wide as `w`, `c` how far it is rolled in (radians to each side), ragged at both ends, thick in the middle, ridged across. Lies with its hollow side down. */
export function flake(B, k, o = {}) {
  const q = o.q || 0, w = o.w ?? k * .62, c = o.c ?? 1, th = o.th ?? .07 * k, nx = o.n || 18, nz = o.m || 9, R = w / c, step = o.step ?? clamp(k * .4, .6, 4.5), P = (x, e) => (x * k + .5 * step * cos(e * 1.4) + .5 * step * noise(x * 2 + q, e)) / step + 40;
  const pt = (u, v, o2) => { const e = v * 2 - 1, x0 = u * 2 - 1, end = 1 - .2 * abs(noise(e * 3.1 + q, x0 > 0 ? 3 : 8)) - .24 * e * e - .1 * hash(round(e * 4) + q * 3 + (x0 > 0 ? 9 : 0)), x = x0 * end, wide = 1 - .3 * abs(x) ** 2.4 - .08 * noise(x * 3 + q, e > 0 ? 1 : 5), a = e * c * wide, p = P(x, e), s = swell(p - floor(p)), t = th * max(0, 1 - e ** 6) * max(0, 1 - x0 ** 8), r = R + (o2 ? -t : t * .35 + (s - .5) * step * .16 * (1 - e ** 8)); return { p: [x * k, cos(a) * r - R * cos(c * .8) - .3 * k * x * x, sin(a) * r], s }; };
  for (const i of [0, 1]) skin(B, HORN(), nx, nz, (u, v) => pt(u, v, i).p, { flip: !i, col: (u, v) => (i ? mix('#8a6440', '#d8b078', noise(v * 9 + q, u * 2) * .5 + .5) : mix(mix('#93703f', '#fffaec', sstep(.05, .5, pt(u, v, 0).s)), '#d8b884', .5 * abs(v * 2 - 1) ** 5)), ao: () => (i ? .55 : 1), su: k * 2, sv: w * 2 });
}
/** Broken off and come down: a flake as big as a house, half in the grass. */
export const fallen = (B, k, o = {}) => flake(B, k, { n: 30, m: 14, ...o });
/** The small hoop of the gate of light: it grew once round and its thin end lies against its thick beginning. Radius R, thickness t, middle at height cy, standing in x-y. */
export function hoopOf(B, cy, R, t) {
  const m = 16, n = 330; skin(B, S('snow', '#ffffff', { scale: .5, jit: 0 }), m, n, (u, v) => { const a = -2.7 + v * (TAU + .5), b = u * TAU, P = 58 * v ** 1.12 + .35 * cos(b) + .8 * noise(v * 9, 2), f = P - floor(P), rise = swell(f), th = t * (1.12 - .5 * v ** 1.6) * min(1, .05 + (1 - v) * 14, .6 + v * 30), w = th * (1 + .1 * (rise - .5) * (.5 + hash(floor(P))) + .08 * max(0, cos(b)) ** 5), q = R - .55 * sstep(.86, 1, v) + cos(b) * w; return [sin(a) * q, cy + cos(a) * q, sin(b) * w + .9 * sstep(.8, 1, v)]; }, { wu: 1, col: (u, v) => { const P = 58 * v ** 1.12 + .35 * cos(u * TAU) + .8 * noise(v * 9, 2); return mix(mix('#a07a48', '#fff8e6', sstep(.05, .55, swell(P - floor(P)))), '#e0c08a', .5 * sstep(.6, 1, v)); }, su: 9, sv: 60 });
}
/** The piece that came down on Cinderhorn: a stump of the same horn standing on end, with two of the torn places. path(y) -> [x, z] of its middle, T and D width and depth, from y0 to top, cuts = heights. */
export function stump(B, far, { path, T, D, y0, top, cuts, cls }) {
  const n = far ? 46 : 150, m = far ? 14 : 34, at = (y, b, off = 0) => {
    const v = clamp((y - y0) / (top - y0)), cb = -cos(b), sb = sin(b), e = clamp((y - top + 12) / 12), P = (far ? .6 : 1) * (y / 3.7 + 1.1 * noise(y * .04, 3) + .85 * noise(y * .14, 6) + .8 * cb + .2 * noise(cb * 1.6, sb * 1.6 + y * .03)), i = floor(P), rise = swell(P - i), amp = (.55 + 1.1 * hash(i)) * (1 - .3 * v), th = 1 - .16 * v; let w = T / 2 * th + (rise - .55) * amp + off, dep = D / 2 * th + (rise - .55) * amp + off, deep = 0, step = 0, near = 9;
    for (const c of cuts) { const q = y - c + 1.1 * noise(sb * 3 + c, 2), g = 1 - abs(q) / (6.6 * (1 + .16 * noise(sb * 5 + c, q > 0 ? 1 : 7))); near = min(near, abs(q) / 6.6); if (g <= 0 || cb > -.12) continue; const N = far ? 3 : 5, k = min(1, g * 1.45) * N, st = floor(k), l = (st + sstep(0, .34, k - st)) / N, lim = T / 2 * th - 9.5 * l; if (-cb * w > lim) { deep = l; step = k - st; w = (lim + off) / -cb; } }
    const [bx, bz] = path(y), up = e * e * (5 * abs(noise(cb * 2.3 + 3, sb * 2.3)) + 4 * hash(round(b * 4.5)) - 1); return { p: [bx + cb * w, y + up, bz + sb * dep], rise, i, deep, step, near, bite: deep ? 1 : 0, u: v, s: y * 6, groove: 0 };
  };
  const dy = (y) => 100 + y, H = (v) => lerp(y0, top, v), col = (u, v) => { const q = at(H(v), u * TAU); return paint({ ...q, p: [0, dy(q.p[1]), 0] }, u * TAU); };
  skin(B, HORN(), m, n, (u, v) => at(H(v), u * TAU).p, { wu: 1, col, ao: (u, v) => { const q = at(H(v), u * TAU); return q.deep ? clamp(1 - .7 * q.deep, .35, 1) : .7 + .3 * q.rise; }, su: 60, sv: (top - y0) * .06 });
  { const [cx, cz] = path(top), mid = [cx, top + 1, cz]; skin(B, HORN(), m, far ? 4 : 13, (u, v) => { const p = at(top, u * TAU).p, q = V.mix(p, mid, v), k = (1 - v) * 5, st = floor(k) + sstep(.6, 1, k - floor(k)); return [q[0], q[1] + (v ? (5 - st) * 1.1 + 2 * noise(u * 13 + st, v * 6) * sin(v * PI) : 0), q[2]]; }, { wu: 1, col: (u, v) => mix(mix('#6d4f35', '#fbeccb', .5 + .5 * sin(v * 31)), '#7a583a', .6 * v), ao: (u, v) => 1 - .5 * v, su: 50, sv: 12 }); }
  cuts.forEach((c, i) => { const s = W.SEAM(cls, '#6a4a30', { layer: 'plaster', power: 3 }); skin(B, s, far ? 6 : 14, far ? 3 : 8, (u, v) => at(c + (v - .5) * (4.4 + 1.6 * noise(u * 6, i)), (u - .5) * 2, .2).p, { su: 14, sv: 6 }); });
  return at;
}
