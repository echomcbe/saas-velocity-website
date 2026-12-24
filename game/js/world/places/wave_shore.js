// The strip of shore under the cliff: four seasons side by side, the trees that belong to them, the broken ledges to the top, and the small things for people who come close.
import { S, mix } from './kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, sqrt, clamp, lerp, sstep, noise, atan2, floor } from './kit/mesh.js';
import { SEA } from './wave_water.js';

const leaf = (l, c, o = {}) => S(l, c, { kind: 'leaf', jit: .12, ...o }), ROCK = '#a3939e', ROCK2 = '#bfb0b6';
/** The level ground: hard wet sand, 72 x 40 m, centre and half sizes. */
export const ARENA = [0, 24, 36, 20];
/** Which year it is here: below -26 spring, to 4 summer, to 34 autumn, above winter. */
export const year = (x, z) => x + 6 * noise(x / 8 + 3, z / 8) + 2.6 * noise(x / 2.4, z / 2.4 + 9);
const AT = [-26, 4, 34], WIDE = 8;
/** 0 spring .. 3 winter with everything between: how far the year has got here. */
export const age = (x, z) => { const q = year(x, z); return AT.reduce((a, b) => a + sstep(b - WIDE, b + WIDE, q), 0); };
/** One season for one plant; k 0..1 is its own luck, so that neighbours mix where two seasons meet. */
export const season = (x, z, k = .5) => min(3, floor(age(x, z) + 1 - clamp(k, .02, .98)));
const G = (B, x, z) => B.ground(x, z) - SEA; // metres above the sea
const flat = (B, x, z) => { const e = 1.6; return 1 / sqrt(1 + ((G(B, x + e, z) - G(B, x - e, z)) / (2 * e)) ** 2 + ((G(B, x, z + e) - G(B, x, z - e)) / (2 * e)) ** 2); };
/** 0..1: how much of the ground here is turf */
export const turf = (B, x, z, wide = 0) => { const y = G(B, x, z) + wide * .09, n = .32 * noise(x / 3.1, z / 3.1) + .26 * noise(x / 1.1, z / 1.1) + .3 * noise(x * 1.7, z * 1.7), far = hypot(max(0, abs(x) - ARENA[2] + 8), max(0, abs(z - ARENA[1]) - ARENA[3] + 8)) - 8 + wide; return sstep(1.2, 1.75, y + n) * sstep(4.6, 3.2, y) * sstep(.52, .74, flat(B, x, z) + n * .25) * sstep(-1.5, 2.2, far + 3 * n) * sstep(76, 66, abs(x)); };

// ---- the shadow of the giant tree that the sapling will be
const SAP = [-60, 20], SD = V.norm([.66, 0, -.75]);
const BLOBS = [[19, 0, 5.2], [15.6, 3.6, 3.4], [15.4, -3.9, 3.2], [22.6, 3.6, 3.6], [22.8, -3.2, 3.8], [19, 6.4, 2.8], [18.6, -6.8, 2.7], [26, .4, 2.7]], ARMS = [[7, 0, 14.5, 4.2], [8, 0, 14.6, -4.4], [9.5, 0, 20, 5], [10, 0, 20, -5.6]];
export function giant(x, z) {
  const dx = x - SAP[0], dz = z - SAP[1], s = dx * SD[0] + dz * SD[2], t = -dx * SD[2] + dz * SD[0]; if (s < -.6 || s > 30 || abs(t) > 11) return 0; let k = sstep(.18, -.12, abs(t + .35 * sin(s * .4)) - (.95 * (1 - s / 26) + 1.1 * Math.exp(-s * 1.1))) * sstep(-.4, .1, s) * sstep(20, 16, s);
  for (const [a, b, c, d] of ARMS) { const ux = c - a, uy = d - b, q = clamp(((s - a) * ux + (t - b) * uy) / (ux * ux + uy * uy)), e = hypot(s - a - ux * q, t - b - uy * q); k = max(k, sstep(.16, -.1, e - .42 * (1.1 - q))); }
  let c = 0; for (const [a, b, r] of BLOBS) c = max(c, sstep(.5, -.4, hypot(s - a, t - b) - r - 1.1 * noise(s * .9 + a, t * .9) - .5 * noise(s * 2.2, t * 2.2))); const hole = noise(s * .75 + 3, t * .75 + 8) + .5 * noise(s * 1.9, t * 1.9); return max(k, c * sstep(.52, .34, hole)); }

/** A sheet over the land. f(x, z) -> [r, g, b, cover 0..1] or null */
function sheet(B, s, x0, x1, z0, z1, d, lift, f, tilt) {
  const nx = Math.ceil((x1 - x0) / d), nz = Math.ceil((z1 - z0) / d), id = new Int32Array((nx + 1) * (nz + 1)).fill(-1), k = B.use(s), D = []; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) D.push(f(x0 + i * d, z0 + j * d)); const W = nx + 1;
  const vert = (i, j) => { const q = j * W + i; if (id[q] >= 0) return id[q]; const x = x0 + i * d, z = z0 + j * d, c = D[q] || [120, 120, 120, 0], e = 1.2, n = V.norm([B.ground(x - e, z) - B.ground(x + e, z), 2 * e, B.ground(x, z - e) - B.ground(x, z + e)]), N = tilt ? tilt(x, z, n) : n; B.cr = min(255, c[0]); B.cg = min(255, c[1]); B.cb = min(255, c[2]); B.ca = 255 * clamp(c[3]); return (id[q] = B.v(x + n[0] * lift, B.ground(x, z) + n[1] * lift, z + n[2] * lift, N[0], N[1], N[2], x, z)); };
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const q = j * W + i; if (![q, q + 1, q + W, q + W + 1].some((p) => D[p] && D[p][3] > .3)) continue; const a = vert(i, j), b = vert(i + 1, j), c = vert(i, j + 1), e = vert(i + 1, j + 1); B.tri(a, c, b); B.tri(b, c, e); }
}
const RGB = [[126, 146, 82], [74, 104, 54], [156, 106, 62], [150, 156, 160]]; // spring, summer, autumn, what is left of the grass in winter
export function ground(B) {
  // sand: pale and dry at the edge of the turf, dark and shining below; the place he has worn smooth is a shade darker
  const sand = leaf('dirt', '#ffffff', { raw: true, scale: .3 }); sheet(B, sand, -72, 70, -24, 60, 1.4, .11, (x, z) => { const y = G(B, x, z); if (y < -.9 || y > 3.4) return null; const n = noise(x / 5, z / 5), wet = sstep(1.35, .35, y + .3 * n), far = hypot(x, z - 36), worn = sstep(17, 12, far + 2 * n), k = lerp(1, .5, wet) * (1 + .1 * n) * (1 - .16 * worn); return [214 * k, 190 * k * lerp(1, 1.03, wet), 156 * k * lerp(1, 1.14, wet), sstep(-.9, -.2, y) * sstep(3.4, 2.4, y) * sstep(.5, .72, flat(B, x, z)) + .02]; });
  // wet sand: it mirrors the sky in long tongues before the still water, and keeps the ripples of the last tide
  const film = { ...leaf('shell', '#ffffff', { raw: true, jit: 0 }), us: 1e-4 }, wave = (x, z) => z * 4.6 + 5 * noise(x * .13, z * .16) + 1.6 * noise(x * .4, z * .35) + .5 * noise(x * .9, z * .9); sheet(B, film, -42, 44, 25, 49, .4, .15, (x, z) => { const y = G(B, x, z); if (y < .2 || y > 1.5) return null; const near = sstep(29, 44, z + 4.5 * noise(x * .09, z * .07) + 1.5 * noise(x * .4, z * .3)), a = near * sstep(41, 31, abs(x - 1) + 4 * noise(x * .2, z * .2)) * clamp(.72 + .6 * noise(x * .1, z * .16) + .3 * noise(x * .5, z * .9) + .3 * noise(x * 1.7, z * 2)), k = 1 + .1 * sin(wave(x, z)); return [168 * k, 150 * k, 130 * k, a]; }, (x, z, n) => { const q = .15 * Math.cos(wave(x, z)); return V.norm([n[0], n[1], n[2] - q]); });
  // nearest to the water it is a mirror, with an edge like a tongue
  const mir = { ...leaf('window', '#ffffff', { raw: true, jit: 0 }), us: 1e-4 }; sheet(B, mir, -42, 44, 33, 53, .55, .19, (x, z) => { const y = G(B, x, z); if (y < -.2 || y > 1.3) return null; const a = sstep(39, 48, z + 3.4 * noise(x * .1, 7) + 1.6 * noise(x * .33, z * .12)) * sstep(43, 33, abs(x - 1)) * clamp(.9 + .3 * noise(x * .5, z * .5)); return [...mix([150, 138, 124], [92, 104, 108], sstep(.35, 1, a)), a]; });
  const t = leaf('moss', '#ffffff', { raw: true, scale: .8 }), T = (x, z) => { const a = turf(B, x, z); if (a < .02) return null; const g = age(x, z), i = min(2, floor(g)), c = mix(RGB[i], RGB[i + 1], g - i), k = (.86 + .3 * noise(x / 4, z / 4) + .14 * noise(x / 1.3, z / 1.3)) * (1 - .4 * giant(x, z)); return [c[0] * k, c[1] * k, c[2] * k, a]; }; sheet(B, t, -74, 72, -32, 26, .52, .16, T);
  const sn = leaf('snow', '#ffffff', { raw: true }); sheet(B, sn, 18, 72, -32, 26, .55, .21, (x, z) => { const q = age(x, z) - 2, a0 = turf(B, x, z); if (q < .06) return null; const y = G(B, x, z), far = max(0, z - 2 + .25 * max(0, 46 - x)), fern = 1 - abs(noise(x * .5 + 1.2 * noise(x * .3, z * .3), z * .5)) * 2.6, a = max(a0, y > .75 && y < 3.4 && x < 66 ? sstep(20, 0, far) * clamp(.42 + .5 * fern + .5 * noise(x * 1.6, z * 1.6)) * .95 : 0); if (a < .02) return null; const k = 1 + .06 * noise(x / 3, z / 3); return [196 * k, 208 * k, 222 * k, a * sstep(.05, .85, q + .3 * noise(x / 1.7, z / 1.7)) * (.72 + .5 * noise(x / 2.6 + 40, z / 2.6))]; });
  // the giant's shadow, drawn finely
  sheet(B, leaf('moss', '#ffffff', { raw: true, scale: .8 }), -66, -34, -6, 24, .34, .2, (x, z) => { const a = giant(x, z); if (a < .05) return null; const y = turf(B, x, z), c = y > .4 ? [42, 62, 42] : [70, 64, 62]; return [...c, a]; });
}

// ---- grass, flowers, frost: every tuft belongs to the season it stands in
export function meadow(B, path) {
  const tuft = [['#8aa65c', '#a0b56e'], ['#4f8436', '#6c9a3e'], ['#b87a36', '#8c5a30'], ['#d3dce2', '#b4c2cc']].map((c) => c.map((q) => leaf('tuft', q))), pink = [leaf('blossom', '#f0a8c4'), leaf('blossom', '#f7d3de')], white = leaf('blossom', '#e8e6cc'), rust = [leaf('leaves', '#b4552a'), leaf('leaves', '#d08a36')], near = (x, z) => path.some((p) => hypot(p[0] - x, p[2] - z) < 1.4);
  const cross = (s, x, y, z, w, h, a) => { for (const q of [0, 1.57]) B.card(s, [x, y + h * .94, z], w, h, [sin(a + q), 0, cos(a + q)], 0, [.1, 1, .1]); };
  B.detail(1, () => { for (let i = 0; i < 10500; i++) { const x = B.rr(-73, 71), z = B.rr(-31, 27); let a = turf(B, x, z); if (near(x, z)) continue; const out = a < .55; if (out) { const o = turf(B, x, z, 2.4); if (o < .5) { if (turf(B, x, z, 6) > .4 && B.chance(.5)) { const q = season(x, z, B.r()), c = q === 0 ? B.pick(pink) : q === 2 ? B.pick(rust) : null; if (c) B.card(c, [x, B.ground(x, z) + .15, z], .08, .08, [B.rr(-.3, .3), 1, B.rr(-.3, .3)], B.rr(0, 6), [0, 1, 0]); } continue; } if (B.chance(.62)) continue; } const q = season(x, z, B.r()), y = B.ground(x, z) + (out ? .1 : .04), d = giant(x, z), clump = noise(x / 5 + 60, z / 5); B.shade = (1 - .55 * d) * B.rr(.86, 1.12); const an = B.rr(0, 6);
    if (q === 1) { const h = B.rr(.4, .72) * (1 + .5 * clump); cross(B.pick(tuft[1]), x, y, z, h * .8, h, an); } else if (q === 3) { if (B.chance(.55)) continue; const h = B.rr(.12, .24); cross(B.pick(tuft[3]), x, y, z, h * 1.2, h, an); } else { const h = B.rr(.13, .3) * (1 + .3 * clump); cross(B.pick(tuft[q]), x, y, z, h * 1.3, h, an); }
    if (q === 0 && B.chance(.5)) B.card(B.pick(pink), [x + .2, y + B.rr(.12, .4), z], .07, .07, [B.rr(-.4, .4), 1, B.rr(-.4, .4)], an, [0, 1, 0]); if (q === 1 && B.chance(.07)) B.card(white, [x, y + B.rr(1, 1.5), z], .09, .09, [B.rr(-.4, .4), 1, B.rr(-.4, .4)], an, [0, 1, 0]); if (q === 2 && B.chance(.5)) B.card(B.pick(rust), [x + .3, y + .05, z], .13, .13, [B.rr(-.3, .3), 1, B.rr(-.3, .3)], an, [0, 1, 0]); } B.shade = 1; });
}

// ---- trees. Branches grow by halves; leaf(p) says which leaves hang at a point (or none)
function tree(B, x, z, o) {
  const y = B.ground(x, z) - .2, bark = o.bark, ends = [], grow = (p, d, l, r, k) => { const Q = [p]; let q = p, e = d; for (let i = 0; i < 4; i++) { e = V.norm([e[0] + B.rr(-.22, .22) + (o.wind?.[0] || 0) * .16, e[1] + B.rr(-.05, .14), e[2] + B.rr(-.22, .22) + (o.wind?.[1] || 0) * .16]); q = V.add(q, e, l / 4); Q.push(q); } const flare = k === 0; B.tube(bark, Q, (t) => r * (1 - .48 * t) * (flare ? 1 + .9 * Math.exp(-t * 9) : 1), k ? 5 : 9, { cap: false }); if (k >= (o.deep || 3)) return ends.push([q, e]); if (k > 1) ends.push([Q[2], e]); const n = k === 0 ? 4 : 3; for (let i = 0; i < n; i++) { const a = i * TAU / n + B.rr(-.4, .4) + k, up = k === 0 ? .75 : .45; grow(i ? Q[k === 0 ? 3 + (i % 2) : 2 + (i % 3)] : q, V.norm([e[0] * .6 + cos(a) * .85, up, e[2] * .6 + sin(a) * .85]), l * B.rr(.55, .72), r * .52, k + 1); } };
  grow([x, y, z], V.norm([(o.lean?.[0] || 0), 1, (o.lean?.[1] || 0)]), o.h * .42, o.r || o.h * .045, 0); B.post(x, z, (o.r || .4) * 1.3, o.h * .6, y); const C = ends.reduce((a, q) => V.add(a, q[0], 1 / ends.length), [0, 0, 0]);
  for (const [p, e] of ends) for (let i = 0; i < (o.cards || 7); i++) { const q = [p[0] + B.rr(-1, 1) * o.puff, p[1] + B.rr(-.6, .8) * o.puff, p[2] + B.rr(-1, 1) * o.puff], s = o.leaf(q); if (!s) continue; const nn = V.norm([q[0] - C[0], (q[1] - C[1]) * 1.2 + o.puff, q[2] - C[2]]); B.shade = .66 + .42 * clamp((q[1] - C[1]) / (o.h * .3) * .5 + .5); const w = o.size * B.rr(.7, 1.15); B.card(s, q, w, w, V.norm([nn[0] + B.rr(-.7, .7), nn[1] + B.rr(-.4, .4), nn[2] + B.rr(-.7, .7)]), B.rr(0, TAU), nn); } B.shade = 1; return { C, ends };
}
/** What was falling and stopped: a drift of small cards from one place to another. */
const drift = (B, s, a, b, n, size, wide) => B.detail(1, () => { for (let i = 0; i < n; i++) { const t = B.r(), w = wide * (.35 + t); B.card(B.pick(s), [lerp(a[0], b[0], t) + B.rr(-w, w), lerp(a[1], b[1], t) + B.rr(-w, w) * .6 + sin(t * 9) * .4, lerp(a[2], b[2], t) + B.rr(-w, w)], size * B.rr(.6, 1.2), size * B.rr(.6, 1.2), V.norm([B.rr(-1, 1), B.rr(-1, 1), B.rr(-1, 1)]), B.rr(0, 6)); } });
export function trees(B) {
  const pk = [leaf('blossom', '#efa3c0'), leaf('blossom', '#f6cbd8'), leaf('blossom', '#fbe6ea')], gr = [leaf('leaves', '#567f34'), leaf('leaves', '#7a9c42'), leaf('leaves', '#436b30')], cu = [leaf('leaves', '#b5512a'), leaf('leaves', '#cf7a30'), leaf('leaves', '#dba046')], br = S('bark', '#5d4a4a'), brw = S('bark', '#8f8a92'), snow = S('snow', '#c6d2dc'), P = (a) => B.pick(a), top = (x, z, h) => B.ground(x, z) + h;
  tree(B, -50, -5, { h: 11, bark: br, wind: [.5, -.8], lean: [.1, -.12], puff: 1.25, size: .72, cards: 9, leaf: () => P(pk) }); drift(B, pk, [-49, top(-50, -5, 8.5), -4], [-30, top(-36, 3, 1.2), 10], 260, .1, 2.6);
  tree(B, -29, -6, { h: 9.5, bark: br, wind: [.4, -.7], puff: 1.15, size: .68, cards: 9, leaf: (p) => (p[0] + .5 * noise(p[1], p[2]) < -29 ? P(pk) : P(gr)) }); // half in spring, half in summer
  tree(B, -11, -12, { h: 13, r: .62, bark: br, wind: [.3, -.6], puff: 1.55, size: .85, cards: 9, leaf: () => P(gr) });
  tree(B, 6.5, -9, { h: 8.5, bark: br, wind: [.5, -.5], puff: 1.05, size: .66, cards: 8, leaf: (p) => (p[0] < 6.8 + .5 * noise(p[1], p[2]) ? P(gr) : P(cu)) });
  tree(B, 24, -15, { h: 11.5, r: .56, bark: br, wind: [.5, -.6], puff: 1.35, size: .76, cards: 9, leaf: () => P(cu) }); drift(B, cu, [25, top(24, -15, 8), -14], [38, top(34, -6, 1), -1], 220, .13, 2.8);
  const w = tree(B, 38, -21, { h: 10, bark: brw, wind: [.5, -.5], puff: 1, size: .6, cards: 7, deep: 4, leaf: (p) => (p[0] < 37 ? (B.chance(.5) ? P(cu) : null) : null) }); for (const [p] of w.ends) if (p[0] > 37 && B.chance(.8)) B.ball(snow, p[0], p[1] - .02, p[2], B.rr(.12, .3), 6, { sy: .55 });
  const f = leaf('snow', '#cfdbe6'); B.detail(1, () => { for (let i = 0; i < 420; i++) { const x = B.rr(34, 70), z = B.rr(-26, 14), y = B.ground(x, z) + B.rr(.4, 13), s = B.rr(.025, .06); if (y > SEA + 18) continue; B.ball(snow, x, y, z, s, 4); } }); void f;
}
/** The sapling. Two hands high, five leaves. */
export function sapling(B) { const [x, z] = SAP, y = B.ground(x, z) + .08, g = leaf('leaves', '#8fc452'); B.tube(S('bark', '#7a6a4a'), [[x, y - .1, z], [x + .03, y + .35, z + .02], [x - .02, y + .72, z], [x + .05, y + 1.02, z + .02]], (t) => .032 * (1.2 - t), 6); for (const [a, h, s] of [[0, .55, .13], [2.2, .68, .15], [4.3, .8, .14], [1, .93, .13], [3.4, 1.04, .12]]) B.card(g, [x + sin(a) * .13, y + h, z + cos(a) * .13], s, s, [sin(a) * .5, .8, cos(a) * .5], a, [0, 1, 0]); B.spot('sapling', x, y, z + 1.2, { yaw: PI }); }

// ---- rock
/** A rough stone: r radius, h height, lean. */
export function stone(B, x, y, z, r, h, o = {}) { const sd = o.sd ?? B.rr(0, 99), c = o.c || ROCK; B.surf(S('rock', c, { scale: .55 }), o.n || 10, o.m || 7, (u, v) => { const a = u * TAU, q = o.wide ? 1 : Math.pow(sin(clamp(v * .86 + .14) * PI * .5), .5), w = v > .999 ? 0 : (o.wide === 1 ? Math.sqrt(1 - Math.pow(v, o.p || 3)) : 1 - Math.pow(v, o.p || 3)) * q * r * (1 + .42 * noise(sd + cos(a) * 1.3, sin(a) * 1.3 + v * 2.2) + .16 * noise(sd + cos(a) * 3, sin(a) * 3 + v * 5)); return [x + sin(a) * w + (o.lx || 0) * v * h, y + h * v, z + cos(a) * w * (o.sz || 1) + (o.lz || 0) * v * h]; }, { wrap: true, tint: (u, v) => (.7 + .4 * v) * (abs(((v * h + y) * .42 + .3 * noise(u * 4, v * 3)) % 1 - .5) < .07 ? 1.3 : 1) }); if (o.solid !== false && r > .4) B.post(x, z, r * .8, h * .8, y); }
/** The way up: a contour that climbs across the cliff from the snow back to the blossom. Points [x, y, z]. */
export function ledges(B) {
  const n = 96, P = []; for (let i = 0; i <= n; i++) { const t = i / n, st = t * 7, k = floor(st), f = st - k, h = 2.1 + 59.5 * (k + sstep(0, .84, f) * .55 + clamp(f / .84) * .45) / 7, x = lerp(60, -46, t); let z = 0; while (z > -86 && G(B, x, z) < h) z -= .4; P.push([x, h, z]); }
  let Z = P.map((p) => p[2]); for (let q = 0; q < 3; q++) Z = Z.map((z, i) => (Z[max(0, i - 1)] + z * 2 + Z[min(n, i + 1)]) / 4); return P.map((p, i) => [p[0], SEA + p[1], Z[i] + .9]);
}
export function way(B, P) {
  const n = P.length - 1, side = P.map((p, i) => { const a = P[max(0, i - 1)], b = P[min(n, i + 1)], d = V.norm([b[0] - a[0], 0, b[2] - a[2]]); return [d[2], 0, -d[0]]; }).map((s) => (s[2] < 0 ? [-s[0], 0, -s[2]] : s)); // points away from the rock
  const K = [[-3.2, 2.2], [-1.9, .5], [-1.35, .03], [-.3, 0], [.95, -.03], [1.5, -.2], [1.75, -.7], [1.45, -1.9], [.5, -4.2], [-1.2, -7.4], [-3.4, -10.5]], m = K.length - 1, wob = (i) => .35 * noise(i * .37, 4) + .22 * noise(i * 1.1, 8);
  B.surf(S('rock', ROCK, { scale: .7 }), n * 2, m, (u, v) => { const q = u * n, i = min(n - 1, floor(q)), f = q - i, p = V.mix(P[i], P[i + 1], f), s = V.mix(side[i], side[i + 1], f), k = K[Math.round(v * m)], out = k[0] + (v > .45 ? wob(q) + .5 * noise(q * .8, v * 6) : 0), dy = k[1] * (v > .6 ? 1 + .35 * noise(q * .5, 20) : 1) + (v > .2 && v < .5 ? .03 * noise(q * 2, v * 9) : 0); return [p[0] + s[0] * out, p[1] + dy, p[2] + s[2] * out]; }, { flip: false, both: false, su: 150, sv: 18, tint: (u, v) => (v < .5 ? 1.12 : .82 + .14 * noise(u * 60, v * 5)) });
  for (let i = 0; i < n; i++) { const a = P[i], b = P[i + 1], d = [b[0] - a[0], b[2] - a[2]], l = hypot(...d), yaw = atan2(d[0], d[1]); B.at((a[0] + b[0]) / 2, 0, (a[2] + b[2]) / 2, yaw, () => B.floor(0, 0, 2.9, l + .5, a[1], { y1: b[1] })); }
  // what grows on the ledges is what the year says there
  const s = [['tuft', '#a4c468'], ['tuft', '#5d8c3a'], ['tuft', '#b87a36'], ['snow', '#c2ced8']], pads = [leaf('moss', '#7fa052'), leaf('moss', '#4a7a34'), leaf('moss', '#a0662e'), leaf('snow', '#c2ced8')], T = s.map(([l, c]) => leaf(l, c)); B.detail(1, () => { for (let i = 2; i < n - 1; i++) { const p = P[i], e = side[i], q = season(p[0], p[2] + 8); B.surf(pads[q], 6, 2, (u, v) => { const o = lerp(.45, 1.5, v) + wob(i) * v, w = lerp(-.75, .75, u), f = clamp(u * .999), a = P[i], b = P[i + 1], r = V.mix(a, b, f); void w; return [r[0] + e[0] * o, r[1] + .05 - .16 * v * v, r[2] + e[2] * o]; }, { fade: (u, v) => .52 + .4 * noise(i * .9 + u, v * 3) + .2 * v, both: true }); if (q < 3) for (let k = 0; k < 6; k++) { if (B.chance(.35)) continue; const o = B.rr(.8, 1.75), x = p[0] + e[0] * o + B.rr(-.9, .9), z = p[2] + e[2] * o, h = q === 1 ? B.rr(.14, .4) : B.rr(.1, .24); B.card(T[q], [x, p[1] + h * .7, z], h, h, [e[0] + B.rr(-.6, .6), 0, e[2] + B.rr(-.6, .6)], 0, [0, 1, .2]); if (q === 0) B.card(leaf('blossom', '#f0a8c4'), [x, p[1] + h * 1.3, z], .07, .07, [0, 1, .2], k, [0, 1, 0]); } } });
  // the crack: a flake of the cliff that stands off the wall, the way goes through behind it, a stone caught above
  const c = floor(n * .5); for (const [k, r, h, lx] of [[-6, 3.1, 10.5, -.1], [-1, 4.3, 17, .06], [5, 3.4, 12.5, .16]]) { const i = c + k, p = P[i], e = side[i], o = 1.5 + r * .72; stone(B, p[0] + e[0] * o, p[1] - 8, p[2] + e[2] * o, r, h, { sd: k * 3, sz: .72, lx, wide: 1, p: 4.5, n: 18, m: 14, solid: false }); for (const q of [-1, 0, 1]) B.post(p[0] + e[0] * (o + .2) + e[2] * q * r * .5, p[2] + e[2] * (o + .2) - e[0] * q * r * .5, r * .52, h * .8, p[1] - 8); }
  { const p = P[c + 1], e = side[c + 1]; stone(B, p[0] + e[0] * .7, p[1] + 4.6, p[2] + e[2] * .7, 1.7, 2.3, { sd: 4, p: 4, solid: false }); }
  for (let i = 0; i < 26; i++) { const k = 3 + floor(B.r() * (n - 6)), p = P[k], e = side[k]; stone(B, p[0] + e[0] * 1.5, p[1] - .35, p[2] + e[2] * 1.5, B.rr(.25, .5), B.rr(.4, .85), { n: 7, m: 4, solid: false }); }
  B.spot('top', P[n][0], P[n][1], P[n][2], {}); B.spot('ledge', P[0][0], P[0][1], P[0][2], {});
}
/** Boulders at the foot of the cliff, so that wall and turf do not meet in a line, and stones between the pools. */
export function rubble(B) {
  for (let i = 0; i < 70; i++) { const x = B.rr(-72, 40); let z = 6; while (z > -40 && G(B, x, z) < 3.6) z -= .7; if (z < -39) continue; const r = B.rr(.4, 1.5) * (B.chance(.12) ? 1.7 : 1); stone(B, x, B.ground(x, z + .8) - r * .5, z + .8, r, r * B.rr(1.1, 1.9), { n: 9, m: 6, solid: r > .9, c: B.chance(.25) ? ROCK2 : ROCK, lx: B.rr(-.2, .2), lz: B.rr(-.1, .2) }); }
}
