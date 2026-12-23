// The way down: the line of the run, the shape of its snow, and what stands on it. No drawing in here, so it can be tested on its own.
// Places on the run are written as s (metres down the line) and u (metres to the right of it).
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, bump = (x, w) => Math.exp(-x * x / (w * w));
// x, z, height (null: as the land lies), half the width of the flat part. The names are used further down.
const WAY = [
  [131, -112, 543.4, 5, 'top'], [118, -113.5, 542.6, 5], [106, -115, 540.2, 6], [97, -116.5, 535.4, 6, 'shoulder'], [84, -117.5, null, 8], [66, -114.5, null, 9], [40, -107.5, null, 10], [3, -100, null, 10], [-36, -91, null, 10], [-75, -81, null, 10], [-112, -70, null, 10], [-146, -53, null, 9, 'hut'], [-169, -28, null, 9], [-186, 8, null, 9], [-204, 42, null, 9], [-212, 66, 373.2, 8.5],
  [-211, 85, 368.6, 8, 'high'], [-201, 97, 363.6, 7.5], [-186, 96, 357, 7], [-171, 85, 347.6, 6.5], [-155, 74.5, 339.6, 6.5], [-137, 67, 331, 6.5], [-116, 73, 318, 6.5], [-101, 91, 303, 7], [-97, 114, 287, 7.5], [-86, 137, 271.5, 8], [-66, 158, 259, 9], [-46, 177, 249.5, 9], [-30, 191, 243.2, 9, 'wall'],
  [-19, 200.5, 240.2, 9, 'lip'], [6, 223, 214, 9], [27, 244, 187, 10], [46, 268, 171, 10], [64, 300, 158.5, 9], [80, 334, 150.6, 9], [93, 368, 145, 8.5], [101, 402, 139.6, 8], [111, 436, 135.4, 8], [123, 466, 132.6, 7.5, 'fern'], [128, 496, 128.6, 7],
  [123, 528, 121.6, 6.5], [121, 556, 116, 6.5], [116, 580, 112.4, 7], [104, 599, 109.6, 7.5, 'scarp'], [84, 618, 97, 9], [58, 632, 87.2, 10], [24, 640, 83.8, 10, 'cruise'], [-20, 640, 82, 10], [-64, 633, 80.6, 10], [-110, 626, 79, 9.5, 'barn'], [-160, 624, 76.6, 9.5], [-214, 618, 74.4, 9.5], [-268, 607, 72.4, 9.5], [-318, 597, 70.4, 9], [-352, 597, 68.9, 9], [-378, 607, 67.6, 9],
  [-393, 622, 66.8, 9, 'rim'], [-404, 642, 52, 10], [-410, 664, 40.5, 10], [-413, 690, 30, 10], [-414, 716, 20.8, 10], [-414, 740, 13.6, 10], [-413, 764, 8.8, 10], [-411, 790, 6.4, 9], [-409, 815, 5.7, 8], [-408.4, 836, 5.65, 7, 'quay'], [-408.2, 852, 5.6, 6] ];
// Places where people live keep the ground they stand on: x, z, how far around.
const KEEP = [[-222.2, 102.3, 7.5], [-161, 63, 5.5], [139.2, 481.5, 6.5], [9, 653.6, 4], [-201, 10.3, 4], [-114.2, -12.6, 12]];
export const AT = {}; // name: metres down the line
const NOISE = [[.071, .043, 1.7], [.13, .19, .4], [-.27, .21, 2.9], [.41, .33, 5.1], [-.63, .52, .9]];
const hills = (x, z) => { let v = 0, a = .5; for (const [p, q, o] of NOISE) { v += Math.sin(x * p * 2.4 + z * q * 1.1 + o + Math.sin(z * p * 1.7 + o * 2)) * a; a *= .62; } return v; };
export class Line {
  constructor(land) {
    this.land = land; this.raw = land.at.bind(land); this.lay(); this.shape(); this.furnish();
  }
  // A smooth line through the points, one place for every metre.
  lay() {
    const P = [], d = (a, b) => Math.sqrt(Math.hypot(b[0] - a[0], b[1] - a[1])); const n = WAY.length, G = i => WAY[clamp(i, 0, n - 1)], raw = [];
    for (let i = 0; i < n - 1; i++) { const a = i ? G(i - 1) : [2 * G(0)[0] - G(1)[0], 2 * G(0)[1] - G(1)[1]], b = G(i), c = G(i + 1), e = i < n - 2 ? G(i + 2) : [2 * c[0] - b[0], 2 * c[1] - b[1]], t0 = 0, t1 = t0 + d(a, b), t2 = t1 + d(b, c), t3 = t2 + d(c, e), M = 40; for (let k = 0; k < M; k++) { const t = lerp(t1, t2, k / M), f = (A, B, x, y) => [A[0] * (y - t) / (y - x) + B[0] * (t - x) / (y - x), A[1] * (y - t) / (y - x) + B[1] * (t - x) / (y - x)], A1 = f(a, b, t0, t1), A2 = f(b, c, t1, t2), A3 = f(c, e, t2, t3), B1 = f(A1, A2, t0, t2), B2 = f(A2, A3, t1, t3), q = f(B1, B2, t1, t2); raw.push([q[0], q[1], i + k / M]); } }
    raw.push([G(n - 1)[0], G(n - 1)[1], n - 1]); let L = 0; const cum = [0]; for (let i = 1; i < raw.length; i++) cum.push(L += Math.hypot(raw[i][0] - raw[i - 1][0], raw[i][1] - raw[i - 1][1])); this.length = Math.floor(L); let j = 0; for (let s = 0; s <= this.length; s++) { while (j < cum.length - 2 && cum[j + 1] < s) j++; const k = (s - cum[j]) / (cum[j + 1] - cum[j] || 1); P.push([lerp(raw[j][0], raw[j + 1][0], k), lerp(raw[j][1], raw[j + 1][1], k), lerp(raw[j][2], raw[j + 1][2], k)]); }
    const N = this.n = P.length, X = this.X = new Float32Array(N), Z = this.Z = new Float32Array(N), W = this.W = new Float32Array(N); this.key = new Float32Array(n); for (let s = 0; s < N; s++) { X[s] = P[s][0]; Z[s] = P[s][1]; const q = P[s][2], i = Math.min(n - 2, q | 0); W[s] = lerp(WAY[i][3], WAY[i + 1][3], q - i); }
    { let s = 0; for (let i = 0; i < n; i++) { while (s < N - 1 && P[s][2] < i - 1e-6) s++; this.key[i] = s; if (WAY[i][4]) AT[WAY[i][4]] = s; } }
    this.smooth(X, 3); this.smooth(Z, 3); const FX = this.FX = new Float32Array(N), FZ = this.FZ = new Float32Array(N), C = this.C = new Float32Array(N); for (let s = 0; s < N; s++) { const a = Math.max(0, s - 1), b = Math.min(N - 1, s + 1), x = X[b] - X[a], z = Z[b] - Z[a], l = Math.hypot(x, z) || 1; FX[s] = x / l; FZ[s] = z / l; } for (let s = 2; s < N - 2; s++) { const c = FX[s - 2] * FZ[s + 2] - FZ[s - 2] * FX[s + 2]; C[s] = c / 4; } this.smooth(C, 5); // C > 0: the line bends to the right
  }
  smooth(a, r, times = 2) { const n = a.length, b = new Float32Array(n); for (let k = 0; k < times; k++) { for (let i = 0; i < n; i++) { const m = Math.min(r, i, n - 1 - i); let v = 0; for (let j = -m; j <= m; j++) v += a[i + j]; b[i] = v / (2 * m + 1); } a.set(b); } return a; }
  at(x, z) { return this.raw(x, z); }
  // Is this spot anywhere near the run? Then o is filled in. Quick: there is a coarse map of the whole island.
  close(x, z, o) { const C = 16, n = 256; if (!this.map) { const M = this.map = new Int16Array(n * n).fill(-1), D = new Float32Array(n * n).fill(1e9); for (let s = 0; s < this.n; s += 3) { const a = Math.floor(this.X[s] / C) + 128, b = Math.floor(this.Z[s] / C) + 128; for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) { const p = (b + j) * n + a + i, d = ((a + i - 127.5) * C - this.X[s]) ** 2 + ((b + j - 127.5) * C - this.Z[s]) ** 2; if (d < D[p]) { D[p] = d; M[p] = s; } } } } const a = Math.floor(x / C) + 128, b = Math.floor(z / C) + 128; if (a < 0 || b < 0 || a >= n || b >= n) return false; const s = this.map[b * n + a]; if (s < 0) return false; this.find(x, z, o, s, 30); return o.d <= 34; }
  // How high the middle of the run is, how much it leans, and how far it takes to join the hillside.
  shape() {
    const N = this.n, Y = this.Y = new Float32Array(N), K = [], n = WAY.length, soft = s => { let v = 0, w = 0; for (let k = -9; k <= 9; k += 3) { const i = clamp(Math.round(s + k), 0, N - 1), q = 1 - Math.abs(k) / 12; for (const u of [-3, 0, 3]) { v += this.at(this.X[i] - this.FZ[i] * u, this.Z[i] + this.FX[i] * u) * q; w += q; } } return v / w; };
    for (let i = 0; i < n; i++) { const s = this.key[i]; K.push([s, WAY[i][2] === null ? soft(s) + .25 : WAY[i][2]]); if (i < n - 1 && WAY[i][2] === null && WAY[i + 1][2] === null) { const m = Math.round((s + this.key[i + 1]) / 2); K.push([m, soft(m) + .25]); } }
    const m = K.length, h = [], dl = [], g = new Float32Array(m); for (let i = 0; i < m - 1; i++) { h.push(K[i + 1][0] - K[i][0]); dl.push((K[i + 1][1] - K[i][1]) / h[i]); } g[0] = dl[0]; g[m - 1] = dl[m - 2]; for (let i = 1; i < m - 1; i++) { if (dl[i - 1] * dl[i] <= 0) g[i] = 0; else { const a = 2 * h[i] + h[i - 1], b = h[i] + 2 * h[i - 1]; g[i] = (a + b) / (a / dl[i - 1] + b / dl[i]); } }
    let i = 0; for (let s = 0; s < N; s++) { while (i < m - 2 && K[i + 1][0] < s) i++; const t = clamp((s - K[i][0]) / h[i], 0, 1), t2 = t * t, t3 = t2 * t; Y[s] = K[i][1] * (2 * t3 - 3 * t2 + 1) + K[i + 1][1] * (3 * t2 - 2 * t3) + (g[i] * (t3 - 2 * t2 + t) + g[i + 1] * (t3 - t2)) * h[i]; } this.smooth(Y, 2);
    const B = this.B = new Float32Array(N); for (let s = 0; s < N; s++) B[s] = clamp(this.C[s] * 7.5, -.24, .24); this.smooth(B, 6); // a bend is banked: the outside stands higher
    const J = this.J = [new Float32Array(N), new Float32Array(N)]; for (const [k, sg] of [[0, -1], [1, 1]]) { for (let s = 0; s < N; s++) { let q = 0; for (const e of [7, 12, 17]) { const u = sg * (this.W[s] + e); q = Math.max(q, Math.abs(this.at(this.X[s] - this.FZ[s] * u, this.Z[s] + this.FX[s] * u) - Y[s] - B[s] * -u)); } J[k][s] = clamp(q * 1.25 + 5, 7, 16); const c = -this.C[s] * sg; if (c < 0) { const most = -.86 / c; J[k][s] = Math.min(J[k][s], Math.max(3, most - this.W[s] - 1)); } } this.smooth(J[k], 6); }
  }
  // The nearest place on the line. o.s and o.u are filled in. hint: where he was a moment ago.
  find(x, z, o, hint = -1, reach = 14) { const X = this.X, Z = this.Z, N = this.n; let b = 1e12, i0 = 0, a = 0, e = N - 1, st = 1; if (hint >= 0) { a = Math.max(0, (hint | 0) - reach); e = Math.min(N - 1, (hint | 0) + reach); } else st = 5; for (let i = a; i <= e; i += st) { const q = (X[i] - x) ** 2 + (Z[i] - z) ** 2; if (q < b) { b = q; i0 = i; } } if (st > 1) { a = Math.max(0, i0 - 6); e = Math.min(N - 1, i0 + 6); for (let i = a; i <= e; i++) { const q = (X[i] - x) ** 2 + (Z[i] - z) ** 2; if (q < b) { b = q; i0 = i; } } }
    const dx = x - X[i0], dz = z - Z[i0], t = dx * this.FX[i0] + dz * this.FZ[i0]; let s = clamp(i0 + t, 0, N - 1.001); const i = s | 0, k = s - i, fx = lerp(this.FX[i], this.FX[i + 1], k), fz = lerp(this.FZ[i], this.FZ[i + 1], k); o.s = s; o.u = (x - lerp(X[i], X[i + 1], k)) * -fz + (z - lerp(Z[i], Z[i + 1], k)) * fx; o.d = Math.sqrt(b); return o; }
  get(A, s) { s = clamp(s, 0, this.n - 1.001); const i = s | 0; return A[i] + (A[i + 1] - A[i]) * (s - i); }
  spot(s, u, o = {}) { const fx = this.get(this.FX, s), fz = this.get(this.FZ, s), l = Math.hypot(fx, fz) || 1; o.fx = fx / l; o.fz = fz / l; o.x = this.get(this.X, s) - o.fz * u; o.z = this.get(this.Z, s) + o.fx * u; return o; }
  // The height of the snow at (s, u); x and z are the same place, to know the hillside there. from: which side of a sharp lip counts (1: just after it).
  high(s, u, x, z, from = 0, flat = 0) {
    const i = clamp(s, 0, this.n - 1.001), k = i | 0, f = i - k, W = this.W[k] + (this.W[k + 1] - this.W[k]) * f, au = Math.abs(u), J = this.J[u < 0 ? 0 : 1], w = J[k] + (J[k + 1] - J[k]) * f; if (au >= W + w) return this.at(x, z);
    const Y = this.Y[k] + (this.Y[k + 1] - this.Y[k]) * f, B = this.B[k] + (this.B[k + 1] - this.B[k]) * f, m = (1 - sm(W, W + w, au)) * this.keep(s, x, z) * (s > this.n - 60 ? 1 - .999 * sm(this.n - 58, this.n - 34, s) : 1), q = Math.min(1, au / 9); let y = Y - u * B * (1 - .12 * au / 12) + hills(x, z) * lerp(.05, .2, q * q) + au * au * .0016;
    y += this.extra(s, u, from, flat); return m >= 1 ? y : lerp(this.at(x, z), y, m);
  }
  keep(s, x, z) { const l = this.kept || (this.kept = this.keeps()), b = l[(s / 32) | 0]; if (!b) return 1; let k = 1; for (const q of b) k *= sm(q[2], q[2] + 7, Math.sqrt((q[0] - x) ** 2 + (q[1] - z) ** 2)); return k; }
  keeps() { const out = [], o = { s: 0, u: 0, d: 0 }; for (const q of KEEP) { this.find(q[0], q[1], o); if (o.d < 50) for (let i = Math.max(0, ((o.s - 34) / 32) | 0); i <= ((o.s + 34) / 32) | 0; i++) (out[i] || (out[i] = [])).push(q); } return out; }
  // Rolls, lips and drifts on top of the plain shape.
  // flat: without the roof of the barn, which is drawn as a barn.
  extra(s, u, from, flat) { let y = 0; for (const f of this.near(s)) y += f.deck && flat && s - f.s >= 0 ? 0 : f.h(s - f.s, u, from); return y; }
  near(s) { const b = this.bins[clamp((s / 16) | 0, 0, this.bins.length - 1)]; return b || NONE; }
  y(x, z, o = TMP, hint = -1) { this.find(x, z, o, hint); return o.d > 34 ? this.at(x, z) : this.high(o.s, o.u, x, z); }
  furnish() {
    this.parts = []; this.bins = []; this.lips = []; const add = (s, a, b, h, o = {}) => { const f = { s, a, b, h, ...o }; this.parts.push(f); for (let i = Math.max(0, Math.floor((s + a) / 16)); i <= Math.floor((s + b) / 16); i++) (this.bins[i] || (this.bins[i] = [])).push(f); if (o.lip) this.lips.push(f); return f; };
    // a roll: up and over, for the knees
    const roll = (s, h, w) => add(s, -w * 2.6, w * 2.6, x => h * bump(x, w));
    // a lip to fly from. run: how long the way up is. h: how high. deep: the snow falls away behind it. w: half its width
    const lip = (s, h, run, back, w, o = {}) => add(s, -run - 1, back + 1, (x, u, from) => { const c = u - (o.u || 0), e = 1 - sm(w, w + 2.2, Math.abs(c)); if (e <= 0) return 0; if (x < 0 || (x === 0 && !from)) { const t = clamp(1 + x / run, 0, 1); return h * t * t * (1.35 - .35 * t) * e; } return h * (o.cut || .25) * (1 - sm(0, back, x)) * e; }, { lip: 1, name: o.name, w, u: o.u || 0, h1: h, big: o.big || 0 });
    this.roll = roll; this.lip = lip; const A = AT;
    lip(A.shoulder - 3, .5, 7, 7, 5, { name: 'shoulder', cut: .1 }); for (const [d, h] of [[58, .55], [74, .7], [91, .62]]) roll(A.shoulder + d, h, 4.6);
    lip(A.shoulder + 142, 1.15, 9, 9, 3.4, { u: -3.5, name: 'left' }); roll(A.shoulder + 172, .6, 4.5); roll(A.shoulder + 187, .7, 4.8); lip(A.hut - 18, 1.5, 11, 12, 4.4, { u: 1.5, name: 'hut', big: 1 });
    roll(A.hut + 42, .55, 4.4); roll(A.hut + 57, .6, 4.6); lip(A.hut + 88, .95, 8, 8, 3, { u: 3.5, name: 'right' });
    lip(A.high + 66, .6, 7, 9, 5, { name: 'shelf' }); lip(A.high + 128, .8, 8, 10, 5, { name: 'shelf2' }); roll(A.high + 176, .6, 5);
    lip(A.lip, 1.35, 13, 5, 7.5, { name: 'wall', big: 2, cut: 0 });
    for (const [d, h] of [[82, .6], [97, .75], [112, .6]]) roll(A.lip + d, h, 4.6); lip(A.lip + 150, 1.1, 9, 9, 3.3, { u: 3.2, name: 'wood' }); roll(A.lip + 178, .6, 4.6); lip(A.fern + 26, .9, 8, 8, 3.6, { name: 'fern' });
    lip(A.scarp, 1.4, 11, 5, 6, { name: 'scarp', big: 1, cut: 0 }); for (const [d, h] of [[40, .5], [128, .6], [143, .7], [158, .6]]) roll(A.cruise + d, h, 4.8);
    lip(A.rim, 1.5, 12, 5, 7, { name: 'rim', big: 2, cut: 0 });
    // The hay barn on the tea house meadow. The wind has piled the snow right up to its roof on this side.
    const Bn = this.barn = { s: A.barn, u: 1.6, w: 4.5, eave: 2.5, pitch: .42, half: 4.4 }; add(A.barn, -19, Bn.half * 2 + .3, (x, u, from) => { const c = Math.abs(u - Bn.u), top = Bn.eave + Bn.pitch * Bn.half; if (x < 0 || (x === 0 && !from)) { const e = 1 - sm(Bn.w - .4, Bn.w + 2.4, c); return e * Bn.eave * Math.pow(clamp(1 + x / 18, 0, 1), 2.4); } if (c > Bn.w || x > Bn.half * 2) return 0; const r = Math.abs(x - Bn.half); return top - Bn.pitch * (Math.sqrt(r * r + .3) - .2); }, { lip: 1, deck: 1, name: 'barn', big: 1, w: Bn.w, u: Bn.u, h1: Bn.eave });
    // Fallen firs, lying down the hill, with a drift at the thick end.
    this.rails = [[A.lip + 236, 3.4, 13], [A.barn + 142, -3.2, 15]].map(([s, u, long]) => { lip(s, .85, 7, .6, 1.1, { u, name: 'log', cut: 0 }); const a = this.spot(s, u), b = this.spot(s + long, u), y = o => this.high(o === a ? s + .01 : s + long, u, o.x, o.z, 1) + (o === a ? .86 : .7); return { s0: s, s1: s + long, u, y0: y(a), y1: y(b), r: .27, a, b }; });
    // Forty-three lanterns, from the wall at the top to the quay.
    this.lanterns = []; const s0 = 46, s1 = this.length - 58, no = [...this.lips.map(l => [l.s - 9, l.s + 4]), ...this.rails.map(r => [r.s0 - 8, r.s1 + 2])]; for (let k = 0; k < 43; k++) { let s = s0 + (s1 - s0) * k / 42; for (const [a, b] of no) if (s > a && s < b) s = s - a < b - s ? a : b; const w = this.get(this.W, s), c = this.get(this.C, s); let u = Math.sin(k * 1.17 + .6) * (w - 1.8) * .74; if (Math.abs(c) > .02) u = Math.sign(c) * Math.abs(u) * .8; if (Math.abs(s - A.barn - 4) < 12) u = -6.2; const o = this.spot(s, u); this.lanterns.push({ s, u, x: o.x, z: o.z, y: this.high(s, u, o.x, o.z), on: false }); }
    this.starts = [{ id: 'top', s: 3 }, { id: 'hut', s: A.hut + 6 }, { id: 'high', s: A.high - 4 }, { id: 'wall', s: A.wall - 84 }, { id: 'fern', s: A.fern - 4 }, { id: 'tea', s: A.cruise + 24 }]; this.stop = A.quay - 4; this.trees = [];
  }
  // Trees that stand in the way are taken out for the run, the ones at the side are set on top of the new snow. all: the forest's own list.
  wood(all) { const o = { s: 0, u: 0, d: 0 }, out = [], X = this.X, Z = this.Z, G = new Map(); for (let i = 0; i < this.n; i += 4) { const k = Math.floor(X[i] / 48) + ',' + Math.floor(Z[i] / 48); (G.get(k) || G.set(k, []).get(k)).push(i); } for (const t of all) { let b = 1600, bi = -1; const a = Math.floor(t.x / 48), c = Math.floor(t.z / 48); for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) for (const q of G.get((a + i) + ',' + (c + j)) || NONE) { const d = (X[q] - t.x) ** 2 + (Z[q] - t.z) ** 2; if (d < b) { b = d; bi = q; } } if (bi < 0) continue; this.find(t.x, t.z, o, bi, 8); const w = this.get(this.W, o.s), au = Math.abs(o.u), j = this.get(this.J[o.u < 0 ? 0 : 1], o.s); if (au > w + j) continue; const slim = clamp(t.s * .9, .6, 2.2), gone = au < w + 1.1 + slim || (this.lips.some(l => l.big && o.s > l.s - 8 && o.s < l.s + 90 && au < w + 4)); const e = { t, gone, s: o.s, u: o.u, x: t.x, z: t.z, y: gone ? 0 : this.high(o.s, o.u, t.x, t.z) - .12, r: .3 * t.s, h: 0 }; out.push(e); if (!gone && au < w + 7) this.trees.push(e); } this.trees.sort((a, b) => a.s - b.s); return out; }
}
const NONE = [], TMP = { s: 0, u: 0, d: 0 };
