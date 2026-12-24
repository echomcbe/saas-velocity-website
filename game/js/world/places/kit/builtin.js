// What is part of the house itself: a berth behind curtains, a locker, a niche in a thick wall. Adds itself to the furniture (P), so L.put('berth') works like L.put('bed').
import { S } from './layers.js';
import { TAU, PI, sin, cos, min, max, floor, round, lerp } from './mesh.js';
import { P, T, cushion, halo, stock } from './furniture.js';
import { sign } from './murals.js';

const box = (B, s, x, y, z, w, h, d, b = 0, o) => B.box(s, x, y, z, w, h, d, { bev: b, ...o });
/** Front of a built-in thing: a board w wide and h high with an arched hole from x0 to x1, y0 to y1 (y1 = top of the arch), and the inside faces of the hole down to depth d. */
function front(B, s, trim, w, h, x0, x1, y0, y1, z, d) {
  const n = 12, r = (x1 - x0) / 2, cx = (x0 + x1) / 2, ar = min(r, (y1 - y0) * .45), ys = y1 - ar, top = Array.from({ length: n + 1 }, (_, i) => { const a = PI * (1 - i / n); return [cx + cos(a) * r, ys + sin(a) * ar]; });
  B.use(s); const q = (a, b, c, e) => { const k = B.k.n; for (const p of [a, b, c, e]) B.v(p[0], p[1], z, 0, 0, 1, p[0], p[1]); B.tri(k, k + 1, k + 2); B.tri(k, k + 2, k + 3); }; if (x0 > -w / 2) q([-w / 2, 0], [x0, 0], [x0, h], [-w / 2, h]); if (x1 < w / 2) q([x1, 0], [w / 2, 0], [w / 2, h], [x1, h]); if (y0 > 0) q([x0, 0], [x1, 0], [x1, y0], [x0, y0]); for (let i = 0; i < n; i++) q(top[i], top[i + 1], [top[i + 1][0], h], [top[i][0], h]);
  const R = [[x0, y0], ...top, [x1, y0]]; for (let i = 0; i < R.length; i++) { const a = R[i], b = R[(i + 1) % R.length]; B._quad([a[0], a[1], z - d], [b[0], b[1], z - d], [b[0], b[1], z], [a[0], a[1], z], undefined, d, [i * .2, 0]); }
  B.use(s); { const k = B.k.n; B.v(cx, (y0 + y1) / 2, z - d, 0, 0, 1, cx, (y0 + y1) / 2); R.forEach((p) => B.v(p[0], p[1], z - d, 0, 0, 1, p[0], p[1])); for (let i = 0; i < R.length; i++) B.tri(k, k + 1 + (i + 1) % R.length, k + 1 + i); }
  B.tube(trim, [...R, R[0]].map((p) => [p[0], p[1], z + .012]), .032, 5, { cap: false }); B.use(s); for (const e of [-1, 1]) B._quad([e * w / 2, 0, e > 0 ? z : 0], [e * w / 2, 0, e > 0 ? 0 : z], [e * w / 2, h, e > 0 ? 0 : z], [e * w / 2, h, e > 0 ? z : 0]); B._quad([-w / 2, h, z], [w / 2, h, z], [w / 2, h, 0], [-w / 2, h, 0]);
}
const curtain = (B, s, x, y0, y1, w, z, dir) => B.surf(s, 8, 4, (u, v) => { const k = 1 - .5 * sin(min(1, v * 1.3) * PI) * .7; return [x + dir * u * w * k, lerp(y1, y0, v), z + .035 * sin(u * 15)]; }, { both: true, su: w * 2, sv: y1 - y0 });
const roomy = (B, h) => min(h, (B.roomH || 3) - .16);
Object.assign(P, {
  berth: [2.2, 1.0, 2.36, (B, K, o, w, d, h0) => {
    const h = o.up ? 1.9 : roomy(B, h0), x = w / 2 - .12, body = o.wall ? K.lining : K.fw; front(B, body, K.trim2, w, h, -x, x, .52, h - .16, d, d - .1); const c = [K.c1, K.c2][floor(B.r() * 2)];
    for (const q of [-1, 1]) { box(B, K.fd, q * w * .23, .1, d + .005, w * .4, .32, .03, .008); B.at(q * w * .23, .26, d + .022, 0, () => sign(B, K, B.env.id, 0, 0, 0, 1.0)); B.ball(K.brass, q * w * .23, .38, d + .03, .018, 5); }
    box(B, K.c3, 0, .5, d / 2 + .02, w - .3, .14, d - .16, .04); cushion(B, K.c3, -w / 2 + .42, .64, d / 2, .34, .56); const n = 5; for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) box(B, [K.c1, K.c2, K.c3, K.c2][(i + j * 2) % 4], lerp(-.32, w / 2 - .3, i / (n - 1)), .625, d / 2 + (j - .5) * (d - .3) * .5 + .02, .34, .055, (d - .22) / 2, .015);
    if (o.shut) curtain(B, c, x, .56, h - .22, x * 1.72, d - .1, -1); else { curtain(B, c, -x, .56, h - .22, .42, d - .1, 1); curtain(B, c, x, .56, h - .22, .42, d - .1, -1); }
    box(B, K.fw, w * .2, 1.34, .2, .8, .03, .16); T.pile(B, K, w * .08, 1.37, .2); T[['doll', 'mug', 'shell', 'candle'][floor(B.r() * 4)]](B, K, w * .32, 1.37, .2); if (!o.shut) { B.ball(K.flame, -w * .28, 1.34, .16, .045, 6); halo(B, -w * .28, 1.34, .22, .26, K.light2); B.lamp(-w * .1, 1.3, .75, K.light2, 2.9, .85, .15); }
    B.block(0, d / 2, w, d, .56); B.block(0, .06, w, .12, h); for (const q of [-1, 1]) B.block(q * (w / 2 - .06), d / 2, .12, d, h); B.block(0, d / 2, w, d, .2, h - .16); if (o.shut !== 1 || o.up) B.spot('bed', .2, .02, d + .42, { yaw: PI, turn: -PI / 2, lie: [-.1, .72, d / 2 + .04] });
  }],
  locker: [1.0, .62, 2.36, (B, K, o, w, d, h0) => {
    const h = roomy(B, h0); front(B, K.fw, K.trim2, w, h, -w / 2 + .1, w / 2 - .1, .98, h - .2, d, d - .1); for (const q of [-1, 1]) { box(B, K.fd, q * w * .23, .1, d + .005, w * .42, .72, .03, .008); B.at(q * w * .23, .52, d + .022, 0, () => sign(B, K, B.env.id, 1, 0, 0, 1)); B.ball(K.brass, q * .05, .5, d + .03, .018, 5); } box(B, K.fw, 0, 1.44, d * .5, w - .2, .03, d - .2); stock(B, K, ['bowl', 'mug', 'jar', 'teapot'], .985, d * .55, w - .3, 3); stock(B, K, ['pile', 'jar', 'candle'], 1.475, d * .5, w - .3, 2); B.block(0, d / 2, w, d, h);
  }],
  niche: [1.35, .58, 2.4, (B, K, o, w, d, h0) => { // o.kind: seat | shelf | shrine
    const h = roomy(B, h0), k = o.kind || 'shelf', y0 = k === 'seat' ? .44 : k === 'shrine' ? .9 : .1, x = w / 2 - .17; front(B, K.lining, K.trim2, w, h, -x, x, y0, h - .28, d, d - .08);
    if (k === 'seat') { cushion(B, K.c1, 0, y0 + .005, d * .55, x * 1.9, d * .8); cushion(B, K.c3, -x * .55, y0 + .1, d * .3, .34, .3); T.pile(B, K, x * .72, y0 + .02, d * .4); B.ball(K.flame, 0, h - .52, .2, .045, 6); halo(B, 0, h - .52, .26, .26, K.light2); B.lamp(0, h - .7, .6, K.light2, 2.8, .9, .15); B.spot('seat', 0, .02, d + .04, { h: .48 }); B.block(0, d / 2, w, d, .5); B.block(0, .05, w, .1, h); for (const q of [-1, 1]) B.block(q * (w / 2 - .08), d / 2, .16, d, h); return; }
    if (k === 'shrine') { B.at(0, y0, d * .45, 0, () => { T.ring(B, K, 0, .02, 0, 1.9); for (const q of [-1, 1]) T.candle(B, K, q * .26, 0, .05, 1.1); T.plant(B, K, q0(B) * .34, 0, -.1, .7); }); B.at(0, .5, d + .004, 0, () => sign(B, K, B.env.id, 0, 0, 0, 2)); B.lamp(0, y0 + .5, d * .7, K.light2, 2.6, .8, .2); } else { const n = 4; for (let i = 1; i < n; i++) box(B, K.fw, 0, lerp(y0, h - .5, i / n), d * .5, x * 2, .03, d - .14); const L = [['basket', 'jar'], ['bowl', 'jar', 'mug'], ['pile', 'teapot', 'jar'], ['candle', 'plant', 'jar']]; L.forEach((l, i) => stock(B, K, l, lerp(y0, h - .5, i / n) + .032, d * .52, x * 1.9, i ? 3 : 2)); }
    B.block(0, d / 2, w, d, h);
  }],
});
const q0 = (B) => (B.chance(.5) ? 1 : -1);
void S; void TAU; void max; void round;
