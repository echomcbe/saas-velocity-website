// What the land itself does round an arena: one land form for each, and one tall sign that you see from the road. All of it stands outside the floor and leaves the way in (south) and the gate (north) free.
import { S, TAU, PI, sin, cos, abs, min, max, lerp, clamp, noise, W, P, limb } from './stage.js';
import { breath } from '../kit/deco_b.js';

export const ground = (B, x, z) => (B.ground ? B.ground(x, z) : 0);
/** Something at angle a (0 = south, PI = north) and distance R, on the real ground, front to the middle. Left out where the ground falls away more than deep metres. */
export const put = (B, a, R, fn, deep = 6) => { const x = sin(a) * R, z = cos(a) * R, y = ground(B, x, z); if (y < -deep) return; B.at(x, y, z, a + PI, fn); };

/** A weathered pillar of layers. bands: [[to, surface], ...] with to = share of the height; prof(v) = radius factor. The layers share one skin, so there are no gaps; hard ones stand out a little. */
export function stack(B, bands, r, h, o = {}) {
  const sd = o.sd ?? B.rr(0, 50), prof = o.prof || ((v) => 1.12 - .5 * v + .1 * sin(v * 9)), lx = o.lx || 0, lz = o.lz || 0, sink = o.sink ?? 2, seg = o.seg || 18, ro = o.rough ?? 1, tilt = (o.tilt ?? .5) * r * .5;
  // the layers lie slanted and wavy, and the top is not cut off level
  const at = (a, v, out) => { const c = cos(a), s = sin(a), wave = (tilt * cos(a + sd) + .5 * tilt * noise(sd + c * 2, s * 2)) * min(1, v * 4), y = v * h + wave, k = r * prof(v) * (1 + ro * (.24 * noise(sd + c * 1.3, s * 1.3 + v * 2.2) + .15 * noise(sd + c * 3.4, s * 3.4 + v * 6) + .07 * noise(sd + c * 8, s * 8 + v * 3))) * (1 + out); return [s * k + lx * h * v * v, y - sink * (1 - v), c * k + lz * h * v * v]; };
  let v0 = 0; bands.forEach(([v1, s], i) => { const n = max(2, round2((v1 - v0) * h / 1.3)), hard = i % 2 ? .07 : -.03; B.surf(s, seg, n, (u, t) => at(u * TAU, lerp(v0, v1, t), hard * min(1, 4 * min(t, 1 - t) + .15)), { wrap: true, su: TAU * r, sv: (v1 - v0) * h, tint: (u, t) => .8 + .28 * t }); v0 = v1; });
  const top = bands[bands.length - 1][1], dome = o.dome ?? r * .34; B.surf(o.cap || top, seg, 5, (u, t) => { const a = u * TAU, p = at(a, 1, .1 * sin(min(1, t * 4) * PI)), q = 1 - Math.pow(t, 1.4), c = at(0, 1, -1), m = 1 - Math.pow(1 - t, 2); return [c[0] + (p[0] - c[0]) * q, lerp(p[1] - (o.cap && dome > 0 ? .16 * r * (1 - min(1, t * 5)) * (1 + sin(a * 5 + sd)) : 0), h + dome * m, min(1, t * 1.6)) + .12 * r * ro * noise(sd + a, t * 3) * t, c[2] + (p[2] - c[2]) * q]; }, { wrap: true, su: TAU * r * .7, sv: r });
  if (o.solid !== false) B.post(0, 0, r * 1.02, h * .8); return at;
}
export const round2 = (n) => Math.min(9, Math.round(n));
/** A round basin with a lumpy rim, full of water. */
const basin = (B, rim, liq, r, h, sd = 1) => { B.lathe(rim, 0, -.8, 0, [[r * 1.3, 0], [r * 1.16, h * .55 + .8], [r * 1.08, h + .8], [r * .96, h + .82], [r * .9, h * .5 + .8]], 22, { flute: (a) => 1 + .07 * sin(a * 3 + sd) + .04 * sin(a * 7 + sd * 2) }); P.inlay(B, liq, 0, h - .16, 0, r * .97, r * .06, 22); B.post(0, 0, r * 1.05, h + .1); };

// ---------- water: chalk stacks that the sea has cut out of the atoll, one of them an arch you can swim through, and pools on steps where the tide stays behind
export function tideLand(B) {
  const chalk = S('rock', '#f4e6d4', { scale: .7 }), sandy = S('rock', '#e6c8a4', { scale: .7 }), rose = S('rock', '#e0b49c', { scale: .7 }), grey = S('rock', '#cfd0c4', { scale: .7 }), weed = S('moss', '#3f8f86', { scale: 1.3 }), shell = S('shell', '#ffe2d0', { scale: 1.4 }), grass = S('moss', '#8fb85a', { scale: 1.2 });
  const L = [[.07, weed], [.15, grey], [.3, chalk], [.34, sandy], [.47, chalk], [.55, rose], [.58, grey], [.76, chalk], [.81, sandy], [1, chalk]], waist = (v) => (v < .16 ? lerp(1.02, .74, v / .16) : .74 + .42 * Math.pow((v - .16) / .84, .8) - .52 * Math.pow(v, 6)) * (1 + .05 * sin(v * 23));
  // the tall sign: the needle's eye, 34 m
  put(B, PI * .74, 76, () => { stack(B, L, 6.4, 34, { sd: 3, prof: waist, cap: grass, seg: 24, lx: .1 }); B.at(-17, 0, 3, .4, () => stack(B, L, 4.6, 25, { sd: 9, prof: waist, cap: grass, seg: 20 })); limb(B, chalk, [[2, 21, 0], [-4, 26.5, .6], [-11, 25.8, 1.8], [-17, 20, 3]], 3.6, 2.8, { n: 16, seg: 12, knob: .06, mid: 1 }); limb(B, grass, [[1, 24.6, 0], [-4, 28.8, .6], [-11, 28, 1.8], [-16, 23.4, 3]], 1.7, 1.5, { n: 12, seg: 8 }); B.lamp(-8, 18, 6, '#ffe0b8', 26, .8); }, 9);
  for (const [a, R, r, h, sd] of [[-PI * .72, 74, 4.4, 21, 5], [-PI * .8, 82, 3, 13, 7], [PI * .36, 80, 3.4, 15, 11], [-PI * .3, 78, 2.6, 9, 13], [PI * .62, 84, 2.4, 10, 17], [PI * .24, 72, 1.6, 5, 19]]) put(B, a, R, () => stack(B, L, r, h, { sd, prof: waist, cap: grass, lx: .06 * sin(sd) }), 9);
  // three stairs of pools
  for (const [a, n] of [[-PI * .22, 5], [PI * .5, 5], [-PI * .56, 4]]) for (let i = 0; i < n; i++) put(B, a + (i - n / 2) * .085, 60.5 + (i % 3) * 5.4, () => { const r = 3.9 - (i % 3) * .7; basin(B, shell, W.LIQ(0, i % 2 ? '#4fd0c8' : '#6fc4e8'), r, .5 + (i % 3) * .55, i + a * 9); B.detail(1, () => { for (let k = 0; k < 6; k++) { const e = k * 1.05 + i; B.ball(S('shell', ['#ff9a88', '#ffc890', '#c8a0e0'][k % 3], { scale: .5 }), sin(e) * r * 1.02, .42 + (i % 3) * .55, cos(e) * r * 1.02, .22 + .1 * (k % 3), 8, { sy: .6 }); } }); });
}

// ---------- electric: where lightning struck the hill the sand melted. The glass still stands as it ran: a wood of frozen bolts
export function glassWood(B) {
  const glass = S('ice', '#d4ecec', { scale: .5 }), smoke = S('ice', '#8fa4b4', { scale: .5 }), core = W.G('#9ff0ff', 1.5), burnt = S('basalt', '#3a3238', { scale: 1.2 }), fused = S('ice', '#5f6f78', { scale: 1.4 });
  // a bolt grows upwards from where it hit; every branch is thinner and bends out more
  const bolt = (h, r, o = {}) => { const grow = (p, d, l, w, lv) => { const n = lv ? 4 : 7, Q = [p]; let q = p, e = d; for (let i = 0; i < n; i++) { e = [e[0] + B.rr(-.42, .42), max(.25, e[1] + B.rr(-.2, .2)), e[2] + B.rr(-.42, .42)]; const m = Math.hypot(...e); e = e.map((c) => c / m); q = [q[0] + e[0] * l / n, q[1] + e[1] * l / n, q[2] + e[2] * l / n]; Q.push(q); }
    B.tube(lv > 1 ? smoke : glass, Q, (t) => w * (1 - .62 * t) * (1 + .16 * sin(t * 31 + w * 9)), lv > 1 ? 4 : 7); if (lv < 1 || (o.big && lv < 2)) B.tube(core, Q.map((c, i) => [c[0] + w * .62 * sin(i * 2.4), c[1], c[2] + w * .62 * cos(i * 2.4)]), w * .3, 4); if (lv > 2) return;
    for (let i = 2; i < Q.length; i++) { if (lv && i % 2) continue; const a = B.rr(0, TAU), k = 1 - i / (Q.length + 2); grow(Q[i], [sin(a) * .95, .55, cos(a) * .95], l * (.26 + .3 * k), w * (.62 - .26 * i / Q.length), lv + 1 + (lv ? 1 : 0)); } }; grow([0, -.8, 0], [o.lean || 0, 1, .06], h, r, 0); B.post(0, 0, r * 1.5, h * .6); };
  const scar = (r) => { B.lathe(burnt, 0, -.9, 0, [[r * 1.25, .7], [r, 1.12], [r * .72, 1.26], [r * .4, 1.02], [0, .96]], 20, { flute: (a) => 1 + .16 * sin(a * 5) + .1 * sin(a * 11) }); B.lathe(fused, 0, .02, 0, [[r * .62, .1], [r * .3, .17], [0, .17]], 16, { flute: (a) => 1 + .2 * sin(a * 7) }); };
  // the tall sign: the bolt that never left
  put(B, -PI * .7, 70, () => { scar(9); bolt(44, 2.5, { big: 1 }); B.lamp(0, 12, 4, '#9fe8ff', 34, 1.6); B.lamp(0, 32, 2, '#9fe8ff', 36, 1.6); }, 12);
  let i = 0; for (const [a, R, h] of [[-.62, 62, 9], [-.82, 70, 13], [-1.05, 63, 7], [-1.3, 70, 11], [-1.62, 64, 14], [-1.9, 71, 8], [.6, 63, 11], [.84, 70, 7], [1.1, 64, 13], [1.4, 70, 9], [1.75, 64, 8], [2.1, 68, 15], [2.4, 64, 9], [2.62, 72, 12], [-2.62, 63, 8]]) put(B, a, R, () => { scar(h * .26); bolt(h, .26 + h * .025, { lean: .12 * sin(i * 2.1) }); if (i++ % 3 === 0) B.lamp(0, h * .5, 1.5, '#9fe8ff', 15, 1); }, 9);
}

// ---------- magic: a stone egg as high as a tower fell here and broke open; the slabs of its shell have not come down yet
export function brokenGeode(B) {
  const husk = S('rock', '#7a6a98', { scale: .8 }), husk2 = S('rock', '#a08cc0', { scale: .6 }), rind = S('marble', '#f0e4ff', { scale: 1 }), lining = S('shell', '#8a60d8', { scale: 1.2 }), gems = [S('ice', '#a070f0', { glow: 'pulse', power: .5, scale: .4 }), S('ice', '#d0a0ff', { glow: 'pulse', power: .35, scale: .4 }), S('ice', '#70d8f0', { glow: 'pulse', power: .6, scale: .4 })];
  // half a hollow egg, open towards +z. R half width, H height
  const half = (R, H, sd, n) => { const D = R * .86, th = .17, tooth = (v, e) => .3 * noise(sd + e * 9, v * 9) + .2 * noise(sd + e * 5, v * 23) + .16 * abs(((v * 7 + e * .37 + sd) % 1) - .5), sh = (u, v, k) => { const a = lerp(-PI / 2 - .1 - tooth(v, 0), PI / 2 + .1 + tooth(v, 1), u), t = lerp(.06, PI - .02, v), w = sin(t) * (1 - .12 * cos(t)), b = 1 + .05 * noise(sd + u * 6, v * 7) + .03 * noise(sd + u * 15, v * 17); return [sin(a) * w * R * k * b, H * .5 * (1 - cos(t) * k) - 1.2, -cos(a) * w * D * k * b]; };
    B.surf(husk, 26, 22, (u, v) => sh(u, v, 1), { flip: true, su: PI * R, sv: H * 1.3, tint: (u, v) => .78 + .3 * v }); B.surf(lining, 22, 18, (u, v) => sh(u, v, 1 - th), { su: PI * R, sv: H * 1.3 });
    for (const e of [0, 1]) B.surf(rind, 2, 26, (u, v) => { const p = sh(e, v, lerp(1, 1 - th, u)); return [p[0], p[1], p[2] + .25 * sin(u * PI)]; }, { both: true, su: 2, sv: H * 1.3 });
    for (let i = 0; i < n; i++) { const u = .07 + .86 * ((i * .618) % 1), v = .1 + .8 * ((i + .5) / n), p = sh(u, v, 1 - th * .8), c = [0, H * .5 - 1.2, 0], d = [c[0] - p[0], (c[1] - p[1]) * .7, c[2] - p[2]], l = Math.hypot(...d) || 1, L = R * (.24 + .38 * ((i * .37) % 1)), w = L * .15, s = gems[i % 7 === 3 ? 2 : i % 2], q = d.map((x) => x / l); B.tube(s, [p, [p[0] + q[0] * L * .6, p[1] + q[1] * L * .6, p[2] + q[2] * L * .6], [p[0] + q[0] * L, p[1] + q[1] * L, p[2] + q[2] * L]], (t) => (t > .9 ? .02 : w * (1 - .25 * t)), 6, { cap: false }); }
    B.lamp(0, H * .42, R * .4, '#c090ff', H * 1.3, 1.6); for (const x of [-.55, 0, .55]) B.post(x * R, -D * (x ? .5 : .8), R * .36, H * .8); };
  // the tall sign: both halves beside the gate, leaning away from each other
  put(B, PI * .81, 78, () => B.at(0, 0, 0, .12, () => half(12, 33, 2, 58), 1, -.05, -.1), 14); put(B, -PI * .8, 75, () => B.at(0, 0, 0, -.2, () => half(9.6, 24, 8, 44), 1, -.08, .16), 14);
  // splinters stuck in the grass, and slabs that still hang in the air
  for (const [a, R, h] of [[-.7, 64, 7], [-1.15, 70, 10], [-1.5, 62, 5], [.72, 66, 9], [1.2, 63, 6], [1.55, 71, 11], [2, 65, 5]]) put(B, a, R, () => B.at(0, 0, 0, a * 3, () => { stack(B, [[.86, husk], [1, rind]], h * .2, h, { sd: a * 7, prof: (v) => 1.25 - 1.05 * v, dome: .2, tilt: .3, seg: 10, sink: 1.5 }); for (let k = 0; k < 3; k++) { const e = k * 2.1 + a; B.at(sin(e) * h * .3, 0, cos(e) * h * .3, e, () => B.tube(gems[k], [[0, -.5, 0], [0, h * .22, h * .06], [0, h * .3, h * .08]], (t) => (t > .9 ? .02 : h * .05), 6, { cap: false })); } }, 1, .16 * sin(a * 5), .2 * cos(a * 4)), 12);
  for (let i = 0; i < 11; i++) { const a = -2.2 + i * .43, R = 74 + (i % 3) * 5, y = 9 + i * 2.1, r = 2.2 + (i * 7 % 5) * .55; if (abs(a) < .5) continue; B.mover(sin(a) * R, y, cos(a) * R, { type: 'float', speed: .28 + (i % 4) * .05, amp: .8, far: 1400 }, () => B.at(0, 0, 0, i * 1.3, () => { const n = 9, q = (u, k) => { const e = u * TAU; return r * k * (1 + .24 * sin(e * 2 + i) + .13 * sin(e * 5 + i * 2)); }; B.surf(husk, n * 2, 4, (u, v) => { const k = q(u, sin(clamp(v * .92 + .08) * PI * .5)), e = u * TAU; return [sin(e) * k, -r * .55 * (1 - v), cos(e) * k]; }, { wrap: true }); B.surf(husk2, n * 2, 2, (u, v) => { const k = q(u, 1 - v), e = u * TAU; return [sin(e) * k, .06 * v, cos(e) * k]; }, { wrap: true }); B.tube(gems[i % 3], [[0, -r * .3, 0], [.2, -r * .85, 0], [.25, -r * 1.05, 0]], (t) => (t > .9 ? .02 : r * .16), 6, { cap: false }); }, 1, .2 * sin(i * 2), .2 * cos(i * 3))); }
}

// ---------- poison: hot springs have built their own towers, layer on layer in the colours of the five moods; they still steam
export function springTowers(B) {
  const crust = ['#b8a860', '#94a45c', '#a88a94', '#c8a058', '#8aa48c'].map((c) => S('rock', c, { scale: .35 })), lip = S('shell', '#f0e8c4', { scale: 1 }), mud = S('dirt', '#6a5a48', { scale: 1 }), brew = ['#9ae83a', '#c86ae0', '#5ae0b8', '#f0c83a', '#ff8a5a'];
  // storeys of bowls, each smaller than the one below and pushed a little to one side; scalloped rims, dripstone under them, and the water of every bowl runs over into the next
  const tower = (r, h, n, sd) => { const T = []; let y = 0; for (let i = 0; i < n; i++) { const t = i / n, H = h / n * (.7 + .6 * ((i * .618 + sd * .3) % 1)) * (1.25 - .5 * t), R = r * (1.5 * Math.pow(1 - t, 1.25) + .34) * (.9 + .2 * ((i * .37 + sd) % 1)), a = sd * 2 + i * 2.1, d = R * .16 * (i ? 1 : 0); y += H; T.push([sin(a) * d + (i ? T[i - 1][0] * .5 : 0), cos(a) * d + (i ? T[i - 1][1] * .5 : 0), y, H, R, i]); }
    for (const [x, z, y, H, R, i] of T) { const m = 5 + (i + round2(sd)) % 4, sc = (a) => 1 + .1 * abs(sin(a * m * .5 + i)) + .1 * noise(sd + i + sin(a) * 1.4, cos(a) * 1.4), drip = (a, v) => 1 + .035 * sin(a * 23 + i) * (1 - v) + .03 * noise(a * 9, v * 5 + i), nu = R > 3 ? 40 : 26;
      B.surf(crust[(i + round2(sd)) % 5], nu, 6, (u, v) => { const a = u * TAU, k = R * sc(a) * drip(a, v) * (.8 + .1 * v * v + .1 * Math.pow(v, 4) + .1 * Math.pow(1 - v, 3)); return [x + sin(a) * k, y - (H + 1.4) * (1 - v), z + cos(a) * k]; }, { wrap: true, su: TAU * R, sv: H, tint: (u, v) => .62 + .42 * v + .1 * sin(u * TAU * 23 + i) });
      B.surf(lip, nu, 4, (u, v) => { const a = u * TAU, q = v * PI, k = R * sc(a) * drip(a, 1); return [x + sin(a) * (k * 1.0 + .12 * R ** .5 * cos(q) - .05), y + .26 * R ** .5 * sin(q) - .3 * v, z + cos(a) * (k * 1.0 + .12 * R ** .5 * cos(q) - .05)]; }, { wrap: true, su: TAU * R, sv: 1 });
      const L = W.LIQ(0, brew[(i + round2(sd)) % 5]); B.surf(L, nu, 2, (u, v) => { const a = u * TAU, k = R * sc(a) * .985 * (1 - v); return [x + sin(a) * k, y + .02, z + cos(a) * k]; }, { wrap: true, nrm: () => [0, 1, 0], su: R * 6, sv: R });
      // icicles of stone under the rim, and a thin fall
      B.detail(R > 4 ? 0 : 1, () => { for (let k = 0; k < m * 2; k++) { const a = (k + .5 * noise(k, i + sd)) / (m * 2) * TAU, q = R * sc(a) * .97, l = H * (.25 + .5 * ((k * .618) % 1)); B.tube(lip, [[x + sin(a) * q, y - .05, z + cos(a) * q], [x + sin(a) * q * .985, y - l, z + cos(a) * q * .985]], (t) => (.1 + R * .02) * (1 - .9 * t), 5); } });
      if (i) { const a = sd + i * 1.7, q = R * sc(a), w = R * .32, D = H * .96; B.surf(W.LIQ(2, brew[(i + round2(sd)) % 5]), 4, 6, (u, t) => { const e = a + (u - .5) * w / q * 1.6, k = q * (1.02 + .05 * sin(t * PI * .5)); return [x + sin(e) * k, y + .16 - t * D, z + cos(e) * k]; }, { both: true, su: 1, sv: 3 }); } }
    const e = T[n - 1]; for (const [k, dy] of [[.55, .4], [.3, .9]]) B.lathe(lip, e[0], e[2] - .2, e[1], [[e[4] * k, 0], [e[4] * k * .7, dy + e[4] * .5], [e[4] * k * .4, dy + e[4] * .7]], 14, { flute: (a) => 1 + .1 * sin(a * 5 + sd) }); B.post(0, 0, r * 1.7, h * .4); B.post(0, 0, r * .9, h * .9); breath(B, e[0], h + 1, e[1], 1 + h * .07); };
  // the tall sign
  put(B, -PI * .76, 70, () => { tower(6.6, 33, 9, 2); B.lamp(6, 8, 6, '#d8f070', 26, 1.2); B.lamp(4, 20, 4, '#f0c8ff', 24, 1); }, 9);
  for (const [a, R, r, h, sd] of [[-PI * .64, 64, 3.4, 11, 4], [-PI * .86, 76, 3, 14, 6], [PI * .7, 68, 4.4, 17, 1], [PI * .62, 62, 2.2, 6, 3], [-PI * .4, 63, 3, 8, 5], [PI * .3, 64, 2.8, 9, 7]]) put(B, a, R, () => tower(r * .9, h, max(3, round2(h * .36)), sd), 7);
  // mud pots between them
  for (let i = 0; i < 9; i++) { const a = [-.55, -.8, -1.05, -1.65, -1.85, .6, 1.25, 1.55, 1.8][i]; put(B, a, 59 + (i % 3) * 4, () => { const r = 1.7 + (i % 3) * .6; basin(B, mud, W.LIQ(4, i % 2 ? '#8a7a4a' : '#7f8f3a'), r, .45, i); B.detail(1, () => { for (let k = 0; k < 4; k++) B.ball(S('shell', '#a89a62', { scale: .6 }), sin(k * 1.7 + i) * r * .5, .12, cos(k * 1.7 + i) * r * .5, .22 + .1 * (k % 3), 8, { t0: .5 }); }); if (i % 2) breath(B, 0, .7, 0, .8); }, 5); }
}
