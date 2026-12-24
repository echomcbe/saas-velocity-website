// The round openings in which another place of the world can be seen: a rim of dark violet horn that grew, not built, and behind it a lit picture in several layers, so that it has real depth when you walk past.
import { S, mix } from './kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, sqrt, lerp, clamp, sstep, noise } from './kit/mesh.js';
import { skin, rgb } from './stair_shapes.js';

const DEEP = 1.6, NARROW = .08; // how far the picture goes back
const LIT = (p) => ({ ...S('cloth', '#ffffff', { kind: 'leaf', glow: 'neon', power: p, raw: true, jit: 0, ph: 3 }) }); // shines by itself: over there it is another hour
/** One layer: everything below the line h(x), cut to the circle. col(x, y, top) -> colour. */
function layer(B, s, r, z, h, col, nx = 40, ny = 5) { r *= 1 + NARROW * z; z *= DEEP; skin(B, s, nx, ny, (u, v) => { const x = lerp(-r, r, u), c = sqrt(max(0, r * r - x * x)), y1 = clamp(h ? h(x / r) * r : 9, -c, c); return [x, lerp(-c, y1, v), z]; }, { one: 1, nrm: () => [0, 0, 1], col: (u, v, p) => col(p[0] / r, p[1] / r, v) }); }
const G = (...st) => (t) => { t = clamp(t); for (let i = 1; i < st.length; i++) if (t <= st[i][0]) return mix(st[i - 1][1], st[i][1], (t - st[i - 1][0]) / (st[i][0] - st[i - 1][0])); return rgb(st[st.length - 1][1]); };
const shade = (c, k) => [c[0] * k, c[1] * k, c[2] * k];
/** Flat shape in the picture, points in units of the radius. */
const cut = (B, s, r, z, P, c) => { r *= 1 + NARROW * z; B.at(0, 0, z * DEEP, 0, () => B.slab({ ...s, c: rgb(c) }, P.map(([x, y]) => [x * r, y * r]), 0)); };
const disc = (B, s, r, z, x, y, q, c, n = 20) => cut(B, s, r, z, Array.from({ length: n }, (_, i) => [x + sin(TAU * i / n) * q, y + cos(TAU * i / n) * q]), c);

/** Clouds as they are far away: only light, no edge. Painted into the sky point by point. k 0..1 */
const soft = (x, y, s, h) => { const f = noise(x * 2.1 + s, y * 4.6) + .5 * noise(x * 5 + s, y * 10 + 3) + .25 * noise(x * 11, y * 21 + s); return sstep(-.05, .75, f) * sstep(h - .1, h + .2, y); };
const VIEWS = {
  /** An evening over ripe fields, a mill, far mountains. */
  evening(B, r) {
    const s = LIT(.95), sky = G([0, '#f6b25e'], [.35, '#f2a06a'], [.62, '#b98aa0'], [1, '#4f6a9c']); layer(B, s, r, -.95, null, (x, y) => { const d = Math.hypot(x - .34, y - .12), k = sstep(.75, .05, d) * .8; return mix(mix(sky((y + .1) / 1.1), '#ffd0a0', .75 * soft(x, y, 3, .1)), '#fff0c0', k * k + .25 * k); }, 54, 44);
    disc(B, LIT(1.7), r, -.93, .34, .12, .07, '#fff6da');
    layer(B, s, r, -.8, (x) => .1 + .16 * noise(x * 2.2 + 4, 1) + .07 * noise(x * 7, 3), (x, y) => mix('#c08e92', '#eeb088', sstep(.12, -.12, y)));
    layer(B, s, r, -.62, (x) => -.06 + .07 * sin(x * 2.4 + 1), (x, y, v) => mix('#a8843e', '#dba94e', v)); layer(B, s, r, -.44, (x) => -.24 + .08 * sin(x * 1.9 - .8), (x, y, v) => shade(mix('#8a5f2a', '#e2a640', v), .9 + .2 * noise(x * 26, y * 9)));
    cut(B, s, r, -.52, [[-.47, -.2], [-.31, -.2], [-.345, .16], [-.39, .21], [-.435, .16]], '#6b4438'); for (let i = 0; i < 4; i++) { const a = i * PI / 2 + .5, c = cos(a), d = sin(a), n = .035; cut(B, s, r, -.49, [[-.39 + c * .03, .14 + d * .03], [-.39 + c * .3 - d * n * .3, .14 + d * .3 + c * n * .3], [-.39 + c * .3 - d * n * 2, .14 + d * .3 + c * n * 2], [-.39 + c * .06 - d * n * 1.6, .14 + d * .06 + c * n * 1.6]], '#7d5648'); }
    layer(B, s, r, -.26, (x) => -.5 + .12 * x * x + .05 * noise(x * 14, 2), (x, y, v) => shade(mix('#4e3520', '#b87a30', v), .85 + .3 * noise(x * 40, y * 4))); for (let i = 0; i < 34; i++) { const x = -.85 + i * .052, y = -.5 + .12 * x * x, h = .12 + .05 * sin(i * 2.7), l = .03 * sin(i * 1.9); cut(B, s, r, -.2, [[x - .006, y - .1], [x + .006, y - .1], [x + l + .014, y + h * .7], [x + l + .004, y + h], [x + l - .012, y + h * .7]], i % 3 ? '#d99a3e' : '#8a5a28'); }
  },
  /** The lip of the island where the climb began, at bright noon, and the first stone with its flower: near enough to touch. */
  lip(B, r) {
    const s = LIT(.95), sky = G([0, '#b8d2ea'], [.4, '#7fb0e2'], [1, '#3f7fd0']); layer(B, s, r, -.95, null, (x, y) => mix(sky((y + .15) / 1.1), '#ffffff', .9 * soft(x, y, 8, -.08)), 54, 44); layer(B, s, r, -.9, () => -.12, (x, y, v) => mix('#2f78a8', '#b4d4e4', v * v * v)); 
    layer(B, s, r, -.6, (x) => (x < -.1 ? -.12 - .1 * x + .02 * sin(x * 9) - .5 * sstep(-.3, -.1, x) * sstep(-.3, -.1, x) : -2), (x, y, v) => (v > .72 ? mix('#7ea45e', '#a8cc7e', v) : mix('#7d6e98', '#b0a2c6', v))); for (const [x, y, q, c] of [[-.66, .1, .13, '#c9a0b0'], [-.54, .16, .15, '#e2c4c0'], [-.44, .08, .11, '#9fb8a8'], [-.6, .24, .1, '#f0d8d0']]) disc(B, s, r, -.55 + q * .2, x, y, q, c, 14); cut(B, s, r, -.57, [[-.57, -.12], [-.53, -.12], [-.54, .08], [-.565, .08]], '#6a5a86');
    const y0 = -.3; cut(B, s, r, -.42, [[-.02, y0], [.06, y0 + .035], [.3, y0 + .05], [.56, y0 + .035], [.64, y0], [.5, y0 - .05], [.1, y0 - .05]], '#9cc06c'); cut(B, s, r, -.43, [[-.02, y0], [.64, y0], [.56, y0 - .1], [.46, y0 - .14], [.42, y0 - .36], [.35, y0 - .16], [.27, y0 - .3], [.2, y0 - .13], [.12, y0 - .22], [.06, y0 - .1]], '#8c7ca4');
    layer(B, s, r, -.18, (x) => -.72 + .1 * x + .03 * noise(x * 9, 1), (x, y, v) => mix('#4f7a3c', '#9ecb70', v)); for (let i = 0; i < 26; i++) { const x = -.7 + i * .054, y = -.74 + .1 * x, h = .08 + .04 * sin(i * 2.7), l = .03 * sin(i * 1.7); cut(B, s, r, -.14, [[x - .008, y - .04], [x + .008, y - .04], [x + l, y + h]], i % 2 ? '#86b45a' : '#5f8f46'); }
  },
  /** A white plain in the last blue light. Somebody walked here, away from us, over the rise. */
  trail(B, r) {
    const s = LIT(.95), sky = G([0, '#f0b8a0'], [.16, '#c99ab4'], [.45, '#6c80b4'], [1, '#2f4a86']); layer(B, s, r, -.95, null, (x, y) => mix(sky((y - .02) / 1), '#ffd8c8', .55 * soft(x, y, 5, .1)), 54, 44);
    layer(B, s, r, -.84, (x) => .12 + .2 * abs(noise(x * 2.3 + 2, 5)) + .05 * noise(x * 9, 1), (x, y, v) => mix('#7f8fbc', '#e2c4cc', sstep(.02, .3, y) * .8)); layer(B, s, r, -.7, (x) => .04 + .05 * sin(x * 2.2 + .6), (x, y, v) => mix('#8ea4cc', '#c4cee6', v * v));
    layer(B, s, r, -.5, (x) => -.08 + .13 * Math.exp(-Math.pow((x - .1) / .42, 2)), (x, y, v) => shade(mix('#7d95c4', '#dfe6f4', v), .97 + .05 * noise(x * 6, y * 14)), 40, 9);
    // the steps: large in front, smaller and closer together until they cross the rise
    for (let i = 0; i < 15; i++) { const d = 1 + i * .62, y = .13 - .86 / d, x = .1 - .3 / d + .1 * sin(i * .55) / Math.sqrt(d) + (i % 2 ? .055 : -.055) / d, q = .062 / d; if (y > .03) break; cut(B, s, r, -.2 - .28 * min(1, i / 12) + .012, Array.from({ length: 10 }, (_, k) => { const a = TAU * k / 10; return [x + sin(a) * q * (.8 + .2 * cos(a)), y + cos(a) * q * 1.1]; }), '#5f78ac'); }
    layer(B, s, r, -.2, (x) => -.62 + .1 * x + .03 * noise(x * 4, 4), (x, y, v) => mix('#5f78ac', '#b4c4e2', v));
  },
};
// what the inside of the tunnel shows between the layers: sky above, land below, so that nothing dark stands between
const NEAR = { evening: '#6e4824', lip: '#5b8a45', trail: '#7189b8' };
const WALL = { evening: ['#c08a38', '#f0a868', '#64769f'], lip: ['#8ab468', '#a9cbe6', '#5a94d8'], trail: ['#b6c4e0', '#cfa2b6', '#4a639c'] };
/** An opening of radius r round the point the caller stands at, looking towards +z. The picture lies deep in it; from behind there is only a dark smooth lens of horn. */
export function opening(B, r, view, o = {}) {
  VIEWS[view](B, r * 1.03); const H = S('plaster', '#ffffff', { scale: .7, jit: 0 }), a0 = o.a0 ?? .7, c0 = rgb('#221c33'), c1 = rgb('#7d7492'), W = WALL[view], L = DEEP * .98;
  skin(B, LIT(1.25), 36, 8, (u, v) => { const a = u * TAU, q = r * 1.045 * (1 - NARROW * .96 * v); return [sin(a) * q, cos(a) * q, .02 - L * v]; }, { wu: 1, one: 1, nrm: () => [0, 0, 1], flip: true, both: 1, col: (u, v, p) => { const y = p[1] / r; return shade(y < 0 ? mix(W[1], mix(NEAR[view], W[0], sstep(.1, .75, v)), sstep(.04 - .3 * (1 - v), -.1 - .3 * (1 - v), y)) : mix(W[1], W[2], sstep(0, .9, y)), .86 + .14 * v); } });
  // two thin horns that grew round, uneven, until their tips passed each other
  for (const k of [0, 1]) { const n = 60, span = PI * 1.14, F = (t) => { const a = a0 + k * PI + t * span, q = r * (1.035 + .05 * sin(t * PI) + .13 * Math.pow(t, 6) + .018 * noise(t * 7, k * 5 + r)); return [sin(a) * q, cos(a) * q, .02 + .22 * Math.pow(t, 4) - .03 + .05 * noise(t * 5, k + 3)]; }, th = (t) => r * (.062 * Math.pow(1 - t, .6) + .012) * (1 + .4 * noise(t * 6 + k * 4, r) + .12 * noise(t * 23, k)) * sstep(-.02, .03, t);
    skin(B, H, 9, n, (u, v) => { const p = F(v), a = a0 + k * PI + v * span, e = u * TAU, R = th(v); return [p[0] + sin(a) * cos(e) * R, p[1] + cos(a) * cos(e) * R, p[2] + sin(e) * R * 1.6]; }, { wu: 1, flip: true, su: 2, sv: 9, col: (u, v) => mix(c0, c1, .55 * v + .35 * abs(noise(v * 26, k * 7))) }); }
  skin(B, H, 32, 8, (u, v) => { const a = u * TAU, w = min(1, v / .7), q = r * (1.09 - NARROW * 1.0 * w) * (v < .7 ? 1 : sqrt(max(0, 1 - Math.pow((v - .7) / .3, 2)))); return [sin(a) * q, cos(a) * q, -.02 - (v < .7 ? L * 1.04 * v / .7 : L * 1.04 + .3 * r * (v - .7) / .3)]; }, { wu: 1, flip: true, both: 1, su: 12, sv: 5, col: (u, v) => mix('#15111f', '#3a3350', .6 * (1 - v)) });
  B.lamp(0, -r * .2, .9, o.light || W[1], 6.5, .7, .45);
}
