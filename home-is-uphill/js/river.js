// The river in the gorge: where it runs, how it falls, how the water moves, and the raft on it.
// Nothing here draws. Places are given as s (metres along the river) and t (metres to the right of the middle).
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k;
export const sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
const hash = (i, j) => { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
// Smooth noise, -1 to 1, and three octaves of it.
export function vn(x, y) { const i = Math.floor(x), j = Math.floor(y); let u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return ((hash(i, j) * (1 - u) + hash(i + 1, j) * u) * (1 - v) + (hash(i, j + 1) * (1 - u) + hash(i + 1, j + 1) * u) * v) * 2 - 1; }
export const fbm = (x, y) => vn(x, y) * .55 + vn(x * 2.1 + 7.3, y * 2.1 - 3.1) * .29 + vn(x * 4.3 - 11.7, y * 4.3 + 5.9) * .16;

export const LEN = 664, END = 640, DS = .5, NU = 36, DECK = 1.18;
// s, half width left, half width right, speed, roughness, height of the left wall, of the right wall, how far the walls lean in per metre
const SHAPE = [
  [0, 5.6, 5.4, 3, 0, 13, 15, 0], [24, 5, 5.2, 3.9, .01, 17, 18, 0], [60, 4.4, 4.7, 4.7, .03, 22, 20, .02], [92, 4.6, 4.4, 5.2, .06, 23, 24, .05],
  [118, 5.2, 5.4, 5.6, .34, 20, 24, 0], [150, 5.2, 5.6, 6, .5, 18, 23, 0], [172, 4.6, 4.7, 6.2, .4, 21, 24, .03], [180, 4.2, 4.2, 6.4, .3, 22, 24, .04], [190, 5, 5.2, 5.4, .5, 22, 22, .02],
  [202, 6.6, 6.8, 3.9, .07, 19, 20, 0], [222, 5.8, 6, 4.6, .05, 20, 18, 0], [242, 6.4, 6.2, 6, .45, 22, 18, 0], [272, 6.4, 6.6, 6.5, .7, 24, 20, 0], [304, 6, 6.3, 6.8, .75, 24, 22, .02],
  [320, 4.5, 4.7, 7.2, .5, 23, 24, .04], [326, 4.2, 4.4, 7.4, .4, 23, 24, .04], [336, 5.6, 5.4, 6.2, .7, 22, 24, .02], [350, 6.4, 6, 4, .08, 22, 24, .02], [364, 4.4, 4.4, 5.2, .1, 24, 25, .08],
  [377, 2.75, 2.75, 7, .3, 27, 27, .055], [400, 2.6, 2.7, 7.6, .38, 28, 28, .05], [424, 2.65, 2.6, 7.8, .42, 28, 27, .05], [434, 4, 3.6, 6, .2, 26, 25, .08], [446, 7.6, 4.8, 4.2, .12, 22, 24, .02],
  [463, 7, 5, 4.4, .14, 22, 24, .02], [476, 5.2, 5, 5.8, .3, 22, 22, 0], [488, 5, 5.2, 6.8, .55, 21, 20, 0], [510, 5.2, 5.4, 7.1, .75, 19, 19, 0], [534, 5.2, 5.2, 7.2, .7, 17, 18, 0],
  [548, 4.4, 4.4, 7.4, .3, 16, 17, .02], [558, 4, 4, 7.8, .12, 15, 16, .03], [563, 5.2, 5.2, 6.4, 1, 20, 21, .03], [572, 7.4, 7.6, 4.8, .75, 19, 19, 0], [586, 9.4, 9.8, 3.8, .22, 14, 12, -.05],
  [606, 12, 13, 3.4, .03, 7, 5, -.3], [636, 15, 16, 2.6, .01, 4, 3, -.5], [664, 17, 18, 1.8, 0, 3, 3, -.6]];
const HEAD = [[0, -84], [30, -72], [62, -46], [92, -58], [122, -34], [150, -52], [180, -58], [204, -36], [240, 2], [276, -16], [304, 8], [326, 22], [352, 30], [376, 48], [398, 70], [420, 46], [446, 66], [478, 90], [508, 78], [540, 100], [566, 112], [598, 140], [630, 160], [664, 164]];
// Where it falls: at s, how far, over what length. big: the one you hear long before you see it.
export const DROPS = [{ s: 180, h: 1.15, l: 1.9 }, { s: 326, h: 1.95, l: 2.3 }, { s: 492, h: .95, l: 1.6 }, { s: 507, h: 1.05, l: 1.6 }, { s: 523, h: 1.2, l: 1.7 }, { s: 558, h: 6.6, l: 3.2, big: true }];
// Rocks that stand in the water: s, t, radius, height above the water
export const ROCKS = [[129, -2.7, 1, .7], [141, 2.7, 1.15, .9], [153, -1, 1, .7], [163, 3.6, 1.2, 1], [167, -3.6, 1.2, 1.1],
  [241, 1.9, 1.3, 1], [251, -3.7, 1.55, 1.5], [254, 4.6, 1.2, 1], [264, .5, 1.6, 1.5], [274, -4.7, 1.35, 1.1], [276, 4.1, 1.7, 1.7], [287, -1.7, 1.5, 1.3], [289, 5, 1.2, 1], [299, 2.4, 1.45, 1.3], [301, -4.7, 1.6, 1.6], [311, -1, 1.15, 1],
  [356, 5, 1.1, 1], [482, 3.1, 1.1, 1], [499, -2.9, 1.25, 1.2], [515, 2.6, 1.3, 1.3], [532, -2.3, 1.25, 1.2], [539, 3.4, 1.1, 1],
  [570, -6.6, 1.7, 1.9], [576, 7.2, 1.9, 2]].map(([s, t, r, h]) => ({ s, t, r, h }));
// Things to duck under: s, from t to t, how thick
export const BARS = [{ s: 84, a: -9, b: 9, k: 'log' }, { s: 217, a: .4, b: 9, k: 'branch' }, { s: 404, a: -5, b: 5, k: 'log' }, { s: 545, a: -8, b: 8, k: 'log' }];
export const EDDIES = [2, 202, 350, 440];
// Worth reaching for. coin: a brass wick in a little bark boat. crate: from the wreck. berry: on a branch over the water, only if you are not ducking.
export const FINDS = [['coin', 40, 1.6], ['coin', 45, 2.4], ['coin', 50, 2.9], ['crate', 69, -2.6], ['coin', 104, -2], ['coin', 109, -2.6], ['coin', 134, 1], ['coin', 146, -.2], ['crate', 158, 2.2], ['coin', 194, -3], ['berry', 212, 3.7], ['coin', 226, 0],
  ['coin', 246, .4], ['coin', 257, -1.8], ['crate', 269, 2.2], ['coin', 281, 1.6], ['coin', 293, -3.3], ['coin', 305, 0], ['crate', 341, 3.2], ['berry', 358, -3], ['coin', 386, 0], ['coin', 394, .8], ['coin', 413, -.7], ['crate', 453, -4.4], ['coin', 449, -4.2], ['coin', 459, -4], ['coin', 497, 1.8], ['coin', 512, -2], ['coin', 528, 1], ['crate', 582, 3], ['coin', 590, -2], ['coin', 594, 0], ['coin', 598, 2]].map(([k, s, t], i) => ({ k, s, t, i }));
export const FALL = { a: 446, b: 463, t0: -6.4, t1: 1.3, h: 15 };       // the waterfall: springs from the left wall, lands past the middle

function curve(K, s, j) { let i = 0; while (i < K.length - 2 && K[i + 1][0] <= s) i++; const a = K[i], b = K[i + 1], h = b[0] - a[0], k = clamp((s - a[0]) / h, 0, 1), p = K[Math.max(0, i - 1)], q = K[Math.min(K.length - 1, i + 2)]; let m = i ? (b[j] - p[j]) / (b[0] - p[0]) : (b[j] - a[j]) / h, n = i < K.length - 2 ? (q[j] - a[j]) / (q[0] - a[0]) : (b[j] - a[j]) / h; const d = (b[j] - a[j]) / h; if (d === 0) m = n = 0; else { m = clamp(m / d, 0, 3) * d; n = clamp(n / d, 0, 3) * d; } const k2 = k * k, k3 = k2 * k; return a[j] * (2 * k3 - 3 * k2 + 1) + m * h * (k3 - 2 * k2 + k) + b[j] * (3 * k2 - 2 * k3) + n * h * (k3 - k2); }

export class River {
  constructor() {
    const n = this.n = Math.round(LEN / DS) + 1, F = () => new Float32Array(n), C = this.C = { x: F(), z: F(), yaw: F(), y: F(), wl: F(), wr: F(), v: F(), rough: F(), tl: F(), tr: F(), lean: F(), bend: F() };
    // Turns are rounded off, so the middle line never has a corner.
    const raw = F(); for (let i = 0; i < n; i++) raw[i] = curve(HEAD, i * DS, 1) * Math.PI / 180; for (let i = 0; i < n; i++) { let a = 0, w = 0; for (let k = -16; k <= 16; k++) { const q = 17 - Math.abs(k), j = clamp(i + k, 0, n - 1); a += raw[j] * q; w += q; } C.yaw[i] = a / w; }
    let x = 0, z = 0, y = 25; for (let i = 0; i < n; i++) { const s = i * DS; ['wl', 'wr', 'v', 'rough', 'tl', 'tr', 'lean'].forEach((k, j) => { C[k][i] = curve(SHAPE, s, j + 1); }); C.x[i] = x; C.z[i] = z; C.y[i] = y; const a = C.yaw[i]; x += Math.sin(a) * DS; z += Math.cos(a) * DS; y -= DS * (.0012 + .017 * C.rough[i] ** 1.3); C.bend[i] = i ? wrap(a - C.yaw[i - 1]) / DS : 0; }
    this.base = C.y.slice(); this.fill();
  }
  // How far the falls have dropped the water by here, along a curve that bends over the lip and shoots out.
  fall(s) { let d = 0; for (const D of DROPS) { const k = (s - D.s) / D.l; if (k <= 0) continue; if (k >= 1) { d += D.h; continue; } d += D.h * (k * k * (D.big ? 1.9 - .9 * k : 3 - 2 * k)); } return d; }
  // Everything about the water on a grid: n steps along, NU steps across, edges a little inside the rock.
  fill() {
    const { n, C } = this, W = NU + 1, N = n * W; Object.assign(this, { W, H: new Float32Array(N), F: new Float32Array(N), VS: new Float32Array(N), VT: new Float32Array(N), R: new Float32Array(N), T: new Float32Array(N) });
    for (let i = 0; i < n; i++) {
      const s = i * DS, wl = C.wl[i], wr = C.wr[i], ro = C.rough[i], v = C.v[i], lvl = this.base[i] - this.fall(s); C.y[i] = lvl; const el = 1.5 + .16 * wl, er = 1.5 + .16 * wr;
      const near = ROCKS.filter(b => s > b.s - b.r * 4 && s < b.s + b.r * 13);
      for (let j = 0; j < W; j++) {
        const u = j / NU, t = lerp(-wl - el, wr + er, u), q = t < 0 ? t / wl : t / wr, aq = Math.min(1.15, Math.abs(q)), k = i * W + j; let h = 0, f, vs = v * (1.12 - .5 * aq * aq), vt = C.bend[i] * v * v * .5 * (1 - aq * aq), r = ro;
        // waves that stand still while the water runs through them
        const w1 = fbm(s * .13, t * .2 + 40), w2 = fbm(s * .21 + 9, t * .3); h += ro * (.28 * Math.sin(s * 1.45 + w1 * 3.4) + .18 * Math.sin(s * 2.2 + t * .75 + w2 * 3) + .16 * Math.sin(s * 1.1 - t * 1.25 + 2) + .22 * w2) * (1 - .35 * aq);
        f = clamp(ro * (w1 * 1.2 + .95 + .3 * aq), 0, .92) * sm(.12, .5, ro + .12 * w2); f = Math.max(f, sm(.72, 1.02, Math.abs(q)) * sm(.05, .5, ro) * (.45 + .3 * w2)); f = Math.max(f, .1 * sm(.35, .7, w1) * (1 - ro));
        // falls: a smooth tongue over the lip, a hole at the foot, then one big wave and its children
        for (const D of DROPS) { const a = s - D.s, L = D.l; if (a < -9 || a > 34) continue; const amp = D.big ? .85 : .2 + D.h * .3, lam = D.big ? 5.4 : 3 + D.h * .6, b = a - L, tongue = Math.exp(-((t / (D.big ? 9 : 2.1)) ** 2)); if (a < 0) { vs *= 1 + .25 * sm(-9, 0, a); h -= .16 * D.h ** .5 * sm(-6, 0, a) * tongue * .6; if (!D.big) vt -= t * .16 * sm(-9, -1, a); r *= 1 - .65 * sm(-7, -1, a); f *= 1 - .8 * tongue * sm(-7, -1, a); } if (a >= 0 && b < 0) { vs *= 1.3; f = Math.max(f, D.big ? sm(.0, .45, a / L + .22 * vn(t * 1.3, 3)) : sm(.35, 1, a / L) * (1 - .55 * tongue)); r = Math.max(r, .4); } if (b >= 0) { const e = Math.exp(-b / (D.big ? 11 : 6 + D.h * 2)), arc = .8 + .35 * vn(t * .5, D.s) - .02 * t * t; h += -amp * .95 * Math.exp(-(((b - .5) / 1.1) ** 2)) + amp * 1.25 * arc * Math.sin((b - 1.3) / lam * 6.283) * sm(.6, 1.8, b) * e; f = Math.max(f, clamp(1.25 * Math.exp(-b / (D.big ? 9 : 3.6 + D.h * 1.8)) + .2 * vn(s * .7, t * .8) * e, 0, 1)); r = Math.max(r, (D.big ? 1.5 : .95) * e); vs *= 1 - .35 * Math.exp(-(((b - 1.5) / 2.4) ** 2)); } }
        // rocks: water piles up in front, parts, and leaves a slack hole with two white seams behind
        for (const b of near) { const X = s - b.s, Y = t - b.t, R = b.r * 1.12, d2 = Math.max(X * X + Y * Y, R * R * .8), k2 = R * R / d2, fade = Math.exp(-Math.max(0, Math.sqrt(d2) - R) / (R * 2.2)); vs -= v * k2 * (X * X - Y * Y) / d2 * fade; vt -= v * 1.6 * k2 * X * Y / d2 * fade; if (X > -R) { const w = Y / (R * (.82 + Math.max(0, X) * .035)), sl = Math.exp(-w * w) * Math.exp(-Math.max(0, X) / (R * 4.5)) * sm(-R, R * .4, X); vs *= 1 - .92 * sl; h -= .2 * sl * Math.exp(-X / R); f = Math.max(f, .85 * Math.exp(-(((Math.abs(w) - 1.05) / .34) ** 2)) * Math.exp(-Math.max(0, X) / (R * 5)) * sm(-R * .9, .2, X)); f = Math.max(f, .75 * sl * sm(.9, .2, X / (R * 2.6)) * (.7 + .4 * w2)); } const pil = Math.exp(-(((X + R * 1.05) / (R * .5)) ** 2) - (Y / (R * .95)) ** 2); h += .3 * b.r * pil * Math.min(1, v / 5); f = Math.max(f, pil * .8 * sm(2, 5, v)); }
        // the waterfall drums on the water
        if (s > FALL.a - 6 && s < FALL.b + 16) { const g = sm(FALL.a - 3, FALL.a + 2, s) * sm(FALL.b + 2, FALL.b - 2, s), d = (t - FALL.t1) / 1.5, ln = Math.exp(-d * d); f = Math.max(f, g * ln, g * .75 * Math.exp(-(((t - FALL.t1 - 1) / 3) ** 2)) * (.7 + .5 * w1), .6 * Math.exp(-Math.max(0, s - FALL.b) / 7) * sm(FALL.b - 4, FALL.b, s) * (.5 + .8 * w1)); r = Math.max(r, g * .9 * Math.exp(-Math.abs(t - FALL.t1) / 2.2)); h -= g * ln * .12; vt += g * 1.1 * clamp((t - FALL.t1) / 1.5, -1, 1) * Math.exp(-Math.abs(t - FALL.t1) / 2.4); }
        if (aq > 1) vs *= .4; this.H[k] = lvl + h; this.F[k] = clamp(f, 0, 1); this.VS[k] = vs; this.VT[k] = vt; this.R[k] = r; this.T[k] = t;
      }
    }
  }
  // One value along the river.
  one(a, s) { const x = clamp(s / DS, 0, this.n - 1.001), i = x | 0, k = x - i; return a[i] + (a[i + 1] - a[i]) * k; }
  at(s, o = {}) { const x = clamp(s / DS, 0, this.n - 1.001), i = x | 0, k = x - i, C = this.C; o.yaw = C.yaw[i] + (C.yaw[i + 1] - C.yaw[i]) * k; o.x = C.x[i] + (C.x[i + 1] - C.x[i]) * k; o.z = C.z[i] + (C.z[i + 1] - C.z[i]) * k; o.y = C.y[i] + (C.y[i + 1] - C.y[i]) * k; o.fx = Math.sin(o.yaw); o.fz = Math.cos(o.yaw); return o; }
  // s, t and height to a place in the gorge
  place(s, t, o = {}) { this.at(s, o); o.x += -o.fz * t; o.z += o.fx * t; return o; }
  // One value on the water grid.
  read(A, s, t) { const x = clamp(s / DS, 0, this.n - 1.001), i = x | 0, k = x - i, C = this.C, W = this.W, side = q => { const wl = C.wl[q], wr = C.wr[q], a = -wl - 1.5 - .16 * wl, b = wr + 1.5 + .16 * wr, y = clamp((t - a) / (b - a), 0, .9999) * NU, j = y | 0, m = q * W + j; return A[m] + (A[m + 1] - A[m]) * (y - j); }; const p = side(i); return p + (side(i + 1) - p) * k; }
  // The part of the waves that moves. The shader does the same sum.
  live(s, t, T, r) { return r * (.12 * Math.sin(1.9 * s + .8 * t - 2.6 * T) + .09 * Math.sin(3.1 * s - 1.7 * t - 4.1 * T) + .065 * Math.sin(1.3 * s + 2.9 * t + 3.3 * T)) + .014 * Math.sin(.9 * s + 1.3 * t - 1.2 * T) + .01 * Math.sin(1.7 * s - 1.1 * t - 1.7 * T); }
  water(s, t, T) { return this.read(this.H, s, t) + this.live(s, t, T, this.read(this.R, s, t)); }
}

// ---------- the raft
const G = 9.8, RAD = .92, OFF = [-1.05, 0, 1.05], INERT = 1.5;
export class Ride {
  constructor(river) { this.r = river; this.T = 0; this.ev = []; this.reset(0); }
  reset(s, grip = 100) {
    const r = this.r; Object.assign(this, { s, t: s < 5 ? -2.4 : 0, vs: s < 5 ? .3 : r.one(r.C.v, s) * .6, vt: 0, yaw: 0, spin: 0, pitch: 0, roll: 0, vp: 0, vr: 0, vy: 0, air: 0, grip, hold: 0, oar: 0, stuck: 0, cool: 0, slapt: 0, fell: null, free: 0, far: s, tries: 0, side: 1, safe: 0, jolt: 0, wet: 0, over: '', ease: this.ease || 0 }); this.y = this.last = r.water(s, this.t, this.T) + .02; this.taken = this.taken || new Set(); this.next = BARS.findIndex(b => b.s > s); if (this.next < 0) this.next = BARS.length; this.dropped = DROPS.filter(d => d.s < s).length;
  }
  say(k, v = 0, o) { this.ev.push([k, v, o]); }
  // Losing hold. Holding on, and having been here before, both help.
  hurt(v, why) { if (this.over) return; const c = v * (1 - .16 * Math.min(5, this.ease)); this.grip = Math.max(0, this.grip - c); this.safe = 0; if (this.grip <= 0) { this.over = why; this.say('thrown', c, why); } }
  // nx, ny point away from the rock, in s and t. off: which part of the raft touched, along its length.
  bump(nx, ny, depth, off, soft) {
    this.s += nx * depth; this.t += ny * depth; const px = Math.cos(this.yaw) * off - nx * RAD, py = Math.sin(this.yaw) * off - ny * RAD, vx = this.vs - this.spin * py, vy = this.vt + this.spin * px, v = vx * nx + vy * ny; if (v >= 0) return; const arm = px * ny - py * nx, j = -1.28 * v / (1 + arm * arm / INERT); this.vs += nx * j; this.vt += ny * j; this.spin = clamp(this.spin + arm * j / INERT, -2.6, 2.6);
    const tan = this.vt * nx - this.vs * ny; const drag = tan * Math.min(.06, j * .07); this.vs += ny * drag; this.vt -= nx * drag; const hit = -v; if (hit < .9 || this.cool > 0) return; this.cool = .45; this.jolt = Math.max(this.jolt, Math.min(1, hit / 5)); this.vr -= ny * hit * .32; this.vp += nx * hit * .22; this.say('hit', hit, soft ? 'wall' : 'rock'); const c = clamp((hit - 1.2) * 9.5, 0, 42) * (soft ? .6 : 1) * (this.hold > .5 ? .55 : 1); if (c > 0) this.hurt(c, 'rock');
  }
  // x: which way to pull the oar, -1 to 1. hold: crouch and hang on.
  step(dt, x, hold) { const n = Math.max(1, Math.ceil(dt / .0125)); for (let i = 0; i < n; i++) this.tick(dt / n, x, hold); }
  tick(dt, x, hold) {
    const r = this.r, C = r.C; this.T += dt; this.cool -= dt; this.slapt -= dt; this.safe += dt; this.jolt = Math.max(0, this.jolt - dt * 2.2); this.wet = Math.max(0, this.wet - dt * .4); this.hold += ((hold ? 1 : 0) - this.hold) * Math.min(1, dt * 13); x = this.over || this.free > 0 ? 0 : clamp(x, -1, 1);
    // near the end the current carries the raft to the bank by itself
    const home = sm(588, 610, this.s); if (home > 0) x = lerp(x, clamp((-7.5 - this.t) * .4, -1, 1), home); this.oar += (x * (1 - .75 * this.hold) - this.oar) * Math.min(1, dt * 6.5); const o = this.oar;
    const ws = r.read(r.VS, this.s, this.t), wt = r.read(r.VT, this.s, this.t), wet = this.air > .12 ? .06 : 1, pull = 3.35 * (home > 0 ? .6 : 1); const slope = (r.read(r.H, this.s + .8, this.t) - r.read(r.H, this.s - .8, this.t)) / 1.6;
    this.vs += ((ws - this.vs) * 1.25 * wet - G * clamp(slope, -1.2, .5) * .42 * wet) * dt; this.vt += (wt + o * pull - this.vt) * 2.05 * wet * dt; if (this.s > END - 14) this.vs += (Math.max(0, (END - this.s) * .16) - this.vs) * Math.min(1, dt * 1.6);
    // turning: along the way it drifts, pushed by the oar, slow to stop
    const way = Math.atan2(this.vt, Math.max(1.2, this.vs)) * .62 + o * .22, w = wrap(way - this.yaw); this.spin += (Math.sin(w) * 5.2 - this.spin * 2.1) * dt * (wet > .5 ? 1 : .1); this.yaw += this.spin * dt; this.s += this.vs * dt / Math.max(.6, 1 + C.bend[clamp(Math.round(this.s / DS), 0, r.n - 1)] * this.t); this.t += this.vt * dt; this.s = clamp(this.s, .5, END + 4);
    // rock and walls
    const cy = Math.cos(this.yaw), sy = Math.sin(this.yaw); for (const f of OFF) { let a = this.s + cy * f, b = this.t + sy * f; if (this.tries < 3) for (const R of ROCKS) { const dx = a - R.s; if (dx > 4 || dx < -4) continue; const dy = b - R.t, m = R.r * .94 + RAD, d = dx * dx + dy * dy; if (d < m * m && d > 1e-6) { const l = Math.sqrt(d); this.bump(dx / l, dy / l, m - l, f); } } b = this.t + sy * f; const L = -r.one(C.wl, a) + RAD, Q = r.one(C.wr, a) - RAD; if (b < L) { this.bump(0, 1, L - b, f, 1); } if (b > Q) { this.bump(0, -1, b - Q, f, 1); } }
    // Never left hanging on a rock: he pushes off with the oar, to whichever side has more room.
    if (this.s > this.far + 1.2) { this.far = this.s; this.stuck = 0; this.tries = 0; } else if (this.s < this.far - 4) this.far = this.s; else if (this.s > 6 && this.s < END - 20) this.stuck += dt * (this.vs < 1 ? 1.6 : 1);
    if (this.free > 0) { this.free -= dt; this.vt += (this.side * 3.2 - this.vt) * dt * 5; this.vs += (1.8 - this.vs) * dt * 3; } else if (this.stuck > 1.7) { this.side = this.t > (r.one(C.wr, this.s) - r.one(C.wl, this.s)) / 2 ? -1 : 1; this.stuck = .6; this.free = 1; this.tries++; this.say('push', this.side); }
    // up and down: five places under the logs say how high and how tilted the water is
    const e = 1.25, q = .82, W = (a, b) => r.water(this.s + cy * a - sy * b, this.t + sy * a + cy * b, this.T), f1 = W(e, 0), b1 = W(-e, 0), l1 = W(0, -q), r1 = W(0, q), m1 = W(0, 0), yw = (f1 + b1 + l1 + r1 + m1 * 2) / 6 + .02, wv = clamp((yw - this.last) / dt, -16, 9); this.last = yw; const gap = this.y - yw;
    if (gap > .07) { this.vy -= G * dt; this.air += dt; const a = Math.atan2(this.vy * .55, Math.max(2, this.vs)); this.vp += ((-a - this.pitch) * 9 - this.vp * 2.4) * dt; this.vr -= this.vr * 1.2 * dt; } else { if (this.air > .16 || this.vy - wv < -2.4) { const v = Math.max(0, wv - this.vy); if (v > 1.6 && this.slapt <= 0) { const D = this.fell; this.fell = null; this.slapt = .5; this.say('slap', D ? Math.max(v, 2 + D.h * 1.6) : v, D); this.wet = Math.min(1, this.wet + v * .07 + (D ? D.h * .12 : 0)); this.jolt = Math.max(this.jolt, D ? clamp(.4 + D.h * .14, 0, 1) : Math.min(.5, v / 14)); this.vp *= .3; if (D) this.hurt((17 + D.h * 9.4) * (this.hold > .5 ? .14 : 1), 'drop'); } } this.air = 0; this.vy += (-gap * 95 - (this.vy - wv) * 12.5) * dt; const tp = -Math.atan2(f1 - b1, 2 * e), tr = Math.atan2(r1 - l1, 2 * q) - this.vt * .018 + o * .03; this.vp += ((tp - this.pitch) * 62 - this.vp * 9) * dt; this.vr += ((tr - this.roll) * 58 - this.vr * 7.5) * dt; }
    this.y += this.vy * dt; if (this.y < yw - .55) { this.y = yw - .55; this.vy = Math.max(this.vy, wv); } this.pitch = clamp(this.pitch + this.vp * dt, -1.15, 1.15); this.roll = clamp(this.roll + this.vr * dt, -.75, .75);
    // falls ahead and behind
    if (this.dropped < DROPS.length && this.s > DROPS[this.dropped].s) { this.fell = DROPS[this.dropped]; this.say('over', this.fell.h, this.fell); this.dropped++; }
    // branches
    const B = BARS[this.next]; if (B && this.s > B.s - .2) { this.next++; if (this.t > B.a && this.t < B.b) { if (this.hold > .5) this.say('under', 0, B); else { this.say('smack', 1, B); this.jolt = 1; this.hurt(40, 'branch'); } } }
    // under the waterfall
    if (this.s > FALL.a && this.s < FALL.b && Math.abs(this.t - FALL.t1) < 1.7) { this.wet = 1; if (this.cool <= 0) { this.cool = .45; this.say('drench'); this.hurt(this.hold > .5 ? 3 : 11, 'fall'); } }
    for (const f of FINDS) { const d = f.s - this.s; if (d > 1.5 || d < -1.3 || this.taken.has(f.i) || Math.abs(f.t - this.t) > 1.45 || this.over || this.hold > .5) continue; this.taken.add(f.i); this.say('got', 0, f); }
    if (!this.over && this.safe > 1.4) this.grip = Math.min(100, this.grip + dt * (r.one(C.rough, this.s) < .15 ? 13 : 5)); if (this.s > END - 2.5 && !this.done) { this.done = true; this.say('home'); }
  }
  // What is coming that he should hold on for: how many seconds away, or null.
  ahead(sec = 1.5) { const v = Math.max(2, this.vs); if (this.fell) return { k: 'drop', a: 0, big: !!this.fell.big }; for (const d of DROPS) { const a = (d.s - this.s) / v; if (a > -(d.big ? .75 : .45) && a < sec * (d.big ? 1.25 : 1)) return { k: 'drop', a, big: !!d.big }; } const B = BARS[this.next]; if (B) { const a = (B.s - this.s) / v; if (a < sec * .9 && this.t > B.a - .6 && this.t < B.b + .6) return { k: 'bar', a }; } return null; }
}
