// Sound-making tools in plain JavaScript, without WebAudio, so the same code runs in the worker, in the page and in Node tests.
// A "sound" is {sr, ch: [Float32Array, (Float32Array)], loop?: [startSample, endSample]}.
export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const mtof = (m) => 440 * Math.pow(2, (m - 69) / 12);
export const db = (x) => Math.pow(10, x / 20);
export const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h ^ (h >>> 13)) >>> 0; };
export function rng(seed) {
  let s = seed >>> 0;
  return () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
export const buf = (n) => new Float32Array(Math.max(1, Math.round(n)));

// ---------- noise ----------
export function white(n, r) { const b = buf(n); for (let i = 0; i < b.length; i++) b[i] = r() * 2 - 1; return b; }
export function pink(n, r) { const b = buf(n); let a = 0, c = 0, d = 0; for (let i = 0; i < b.length; i++) { const w = r() * 2 - 1; a = 0.99765 * a + w * 0.099046; c = 0.963 * c + w * 0.2965164; d = 0.57 * d + w * 1.0526913; b[i] = (a + c + d + w * 0.1848) * 0.22; } return b; }
export function brown(n, r) { const b = buf(n); let a = 0; for (let i = 0; i < b.length; i++) { a = a * 0.996 + (r() * 2 - 1) * 0.09; b[i] = a; } return b; }
// Slow random curve through points spaced `step` samples apart, 0..1.
export function wander(n, step, r) { const b = buf(n); let a = r(), c = r(), k = 0; for (let i = 0; i < b.length; i++) { const t = k / step; b[i] = a + (c - a) * t * t * (3 - 2 * t); if (++k >= step) { k = 0; a = c; c = r(); } } return b; }

// ---------- filters ----------
export class Biquad {
  constructor(type, f, q, sr, g = 0) { this.x1 = this.x2 = 0; this.set(type, f, q, sr, g); }
  set(type, f, q, sr, g = 0) {
    const w = TAU * Math.min(f, sr * 0.48) / sr, c = Math.cos(w), s = Math.sin(w), al = s / (2 * q), A = Math.pow(10, g / 40); let b0, b1, b2, a0, a1, a2;
    if (type === 'lp') { b1 = 1 - c; b0 = b2 = b1 / 2; a0 = 1 + al; a1 = -2 * c; a2 = 1 - al; } else if (type === 'hp') { b1 = -(1 + c); b0 = b2 = -b1 / 2; a0 = 1 + al; a1 = -2 * c; a2 = 1 - al; } else if (type === 'bp') { b0 = al; b1 = 0; b2 = -al; a0 = 1 + al; a1 = -2 * c; a2 = 1 - al; } else if (type === 'notch') { b0 = b2 = 1; b1 = -2 * c; a0 = 1 + al; a1 = b1; a2 = 1 - al; } else if (type === 'pk') { b0 = 1 + al * A; b1 = -2 * c; b2 = 1 - al * A; a0 = 1 + al / A; a1 = b1; a2 = 1 - al / A; } else { const k = 2 * Math.sqrt(A) * al, hi = type === 'hs' ? -1 : 1; b0 = A * ((A + 1) - hi * (A - 1) * c + k); b1 = hi * 2 * A * ((A - 1) - hi * (A + 1) * c); b2 = A * ((A + 1) - hi * (A - 1) * c - k); a0 = (A + 1) + hi * (A - 1) * c + k; a1 = -hi * 2 * ((A - 1) + hi * (A + 1) * c); a2 = (A + 1) + hi * (A - 1) * c - k; }
    this.b0 = b0 / a0; this.b1 = b1 / a0; this.b2 = b2 / a0; this.a1 = a1 / a0; this.a2 = a2 / a0; return this;
  }
  run(x) { const y = this.b0 * x + this.x1; this.x1 = this.b1 * x - this.a1 * y + this.x2; this.x2 = this.b2 * x - this.a2 * y; return y; }
}
export function filt(b, sr, type, f, q = 0.707, g = 0) { const F = new Biquad(type, f, q, sr, g); for (let i = 0; i < b.length; i++) b[i] = F.run(b[i]); return b; }
// Moving filter; fn(seconds, 0..1) gives the cutoff. mode lp, bp, hp.
export function sweep(b, sr, mode, fn, q = 0.8) {
  let z1 = 0, z2 = 0, g = 0, a1 = 0, a2 = 0, a3 = 0; const k = 1 / q, n = b.length;
  for (let i = 0; i < n; i++) {
    if (!(i & 15)) { g = Math.tan(Math.PI * clamp(fn(i / sr, i / n), 15, sr * 0.45) / sr); a1 = 1 / (1 + g * (g + k)); a2 = g * a1; a3 = g * a2; }
    const x = b[i], v3 = x - z2, v1 = a1 * z1 + a2 * v3, v2 = z2 + a2 * z1 + a3 * v3; z1 = 2 * v1 - z1; z2 = 2 * v2 - z2; b[i] = mode === 'lp' ? v2 : mode === 'bp' ? v1 * k : x - k * v1 - v2;
  }
  return b;
}

// ---------- shaping ----------
export function env(b, sr, fn) { const n = b.length; let a = fn(0, 0), c = a; for (let i = 0; i < n; i++) { const k = i & 31; if (!k) { a = c; c = fn((i + 32) / sr, Math.min(1, (i + 32) / n)); } b[i] *= a + (c - a) * (k / 32); } return b; }
export const adr = (a, d, r = 3) => (t) => (t < a ? t / a : Math.exp(-(t - a) * r / d)); // attack time, then dies away over about d seconds
export function points(p) { return (t) => { if (t <= p[0][0]) return p[0][1]; for (let i = 1; i < p.length; i++) if (t < p[i][0]) { const u = (t - p[i - 1][0]) / (p[i][0] - p[i - 1][0]); return p[i - 1][1] + (p[i][1] - p[i - 1][1]) * u; } return p[p.length - 1][1]; }; }
export function mix(a, b, g = 1, at = 0) { const n = Math.min(b.length, a.length - at); for (let i = Math.max(0, -at); i < n; i++) a[at + i] += b[i] * g; return a; }
export function gain(b, g) { for (let i = 0; i < b.length; i++) b[i] *= g; return b; }
export function drive(b, k) { const n = Math.tanh(k); for (let i = 0; i < b.length; i++) b[i] = Math.tanh(b[i] * k) / n; return b; }
export function edges(b, sr, a = 0.002, r = 0.02) { const na = Math.min(b.length, Math.round(a * sr)), nr = Math.min(b.length, Math.round(r * sr)); for (let i = 0; i < na; i++) b[i] *= i / na; for (let i = 0; i < nr; i++) b[b.length - 1 - i] *= i / nr; return b; }
export function peak(b) { let p = 0; for (let i = 0; i < b.length; i++) { const v = Math.abs(b[i]); if (v > p) p = v; } return p; }
export function reverse(b) { return b.reverse(); }
export function at(b, t, speed) { const i = t * speed, k = i | 0, f = i - k; return k + 1 < b.length ? b[k] * (1 - f) + b[k + 1] * f : 0; }

// Loudest short stretch, weighted roughly like the ear (low bass counts less, 2 to 5 kHz more), in dB.
export function loud(s, win = 0.12) {
  const sr = s.sr, W = Math.max(8, Math.round(win * sr)); let best = 0; const n = s.ch[0].length, e = new Float64Array(Math.ceil(n / (W / 2)) + 1);
  for (const c of s.ch) { const a = new Biquad('hs', 1500, 0.707, sr, 4), h = new Biquad('hp', 60, 0.6, sr); for (let i = 0; i < n; i++) { const y = h.run(a.run(c[i])); e[(i / (W / 2)) | 0] += y * y; } }
  for (let i = 0; i + 1 < e.length; i++) best = Math.max(best, e[i] + e[i + 1]); if (e.length < 3) best = Math.max(best, e[0]);
  return 10 * Math.log10(best / W / s.ch.length + 1e-12);
}
// Brings a sound to a loudness, then rounds off any peak above the ceiling so that nothing ever clips.
export function level(s, target = -16, win = 0.12, ceil = 0.94) {
  const g = db(target - loud(s, win)); let p = 0; for (const c of s.ch) p = Math.max(p, peak(c) * g);
  const knee = 0.6; for (const c of s.ch) { if (p <= ceil) gain(c, g); else for (let i = 0; i < c.length; i++) { const v = c[i] * g, a = Math.abs(v); c[i] = a <= knee ? v : Math.sign(v) * (knee + (ceil - knee) * Math.tanh((a - knee) / (ceil - knee))); } } return s;
}

// ---------- sources ----------
// Struck things: a bank of ringing modes [frequency, loudness, seconds to -60 dB]. With `exc` the modes are driven by that signal instead of a clean strike.
export function modal(n, sr, modes, exc) {
  const o = buf(n); for (const [f, a, t60, late = 0] of modes) {
    if (f > sr * 0.46 || f < 8 || !a) continue; const r = Math.pow(10, -3 / (t60 * sr)), w = TAU * f / sr, k1 = 2 * r * Math.cos(w), k2 = r * r; let y1, y2;
    if (exc) { y1 = y2 = 0; const g = a * (1 - r) * 2 * Math.sin(w) * 0.5; for (let i = 0; i < o.length; i++) { const y = k1 * y1 - k2 * y2 + (i < exc.length ? exc[i] * g : 0); y2 = y1; y1 = y; o[i] += y; } }
    else { const s0 = Math.round(late * sr), m = Math.min(o.length, s0 + Math.ceil(t60 * sr * 1.15)); y2 = 0; y1 = a * r * Math.sin(w); for (let i = s0 + 1; i < m; i++) { o[i] += y1; const y = k1 * y1 - k2 * y2; y2 = y1; y1 = y; } }
  } return o;
}
// Plucked string: a delay loop with separate ringing times for the low and the high end, exact tuning and a pick position.
export function string(n, sr, f, { t60 = 3, hi = 0.5, pick = 0.13, soft = 0.4, nz = 0.6, r }) {
  const o = buf(n), P = sr / f, w = TAU * f / sr, wh = TAU * Math.min(4000, sr * 0.4) / sr, gl = Math.pow(10, -3 / (f * t60)), want = Math.pow(10, -3 / (f * hi)) / gl; let lo = 0, up = 0.995;
  for (let i = 0; i < 24; i++) { const a = (lo + up) / 2; if ((1 - a) / Math.sqrt(1 - 2 * a * Math.cos(wh) + a * a) > want) lo = a; else up = a; }
  const a = (lo + up) / 2, dl = Math.atan2(a * Math.sin(w), 1 - a * Math.cos(w)) / w, D = P - dl, M = Math.max(1, Math.floor(D - 0.35)), fr = D - M, eta = (1 - fr) / (1 + fr), m = Math.max(2, Math.round(P)), e = new Float64Array(m);
  for (let i = 0; i < m; i++) e[i] = (r() * 2 - 1) * nz + (i < m * pick ? i / (m * pick) : 1 - (i - m * pick) / (m * (1 - pick))) * 2 * (1 - nz) - (1 - nz);
  const c = new Float64Array(m), k = Math.round(m * pick); for (let i = 0; i < m; i++) c[i] = e[i] - 0.9 * e[(i - k + m) % m];
  let z = 0, dc = 0; for (let q = 0; q < 2; q++) for (let i = 0; i < m; i++) { z += (c[i] - z) * (1 - soft); e[i] = z; } for (let i = 0; i < m; i++) dc += e[i] / m;
  const d = new Float64Array(M); for (let i = 0; i < M; i++) d[i] = e[i % m] - dc; let p = 0, y1 = 0, ax = 0, ay = 0; const g = gl;
  for (let i = 0; i < o.length; i++) { const x = d[p]; o[i] = x; y1 = (1 - a) * x + a * y1; const v = y1 * g, y = eta * v + ax - eta * ay; ax = v; ay = y; d[p] = y; if (++p >= M) p = 0; }
  return o;
}

let TW = null; // twiddles for the largest size used so far
function ifft(re, im) {
  const n = re.length; if (!TW || TW.n !== n) { TW = { n, c: new Float64Array(n / 2), s: new Float64Array(n / 2) }; for (let i = 0; i < n / 2; i++) { TW.c[i] = Math.cos(TAU * i / n); TW.s[i] = Math.sin(TAU * i / n); } }
  for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; } }
  for (let l = 2; l <= n; l <<= 1) { const h = l >> 1, st = n / l; for (let i = 0; i < n; i += l) for (let k = 0, t = 0; k < h; k++, t += st) { const c = TW.c[t], s = TW.s[t], x = i + k, y = x + h, a = re[y] * c - im[y] * s, b = re[y] * s + im[y] * c; re[y] = re[x] - a; im[y] = im[x] - b; re[x] += a; im[x] += b; } }
}
// Many players at once: every partial is spread over a small band, so the result is a wide ensemble that loops without a seam. parts = [[ratio, loudness, cents of spread?]..]
export function ensemble(N, sr, f0, parts, { cents = 30, grow = 1, r }) {
  const re = new Float64Array(N), im = new Float64Array(N), df = sr / N, A = new Float64Array(N / 2);
  for (const [ratio, a, c = cents] of parts) { const f = f0 * ratio; if (f > sr * 0.46 || !a) continue; const bw = Math.max(df * 0.7, (Math.pow(2, c / 1200) - 1) * f0 * Math.pow(ratio, grow)), s = bw / 2, k = a / Math.sqrt(s / df), i0 = Math.max(1, Math.floor((f - s * 4) / df)), i1 = Math.min(N / 2 - 1, Math.ceil((f + s * 4) / df)); for (let i = i0; i <= i1; i++) { const x = (i * df - f) / s; A[i] += k * Math.exp(-x * x); } }
  for (let i = 1; i < N / 2; i++) if (A[i] > 1e-7) { const p = r() * TAU; re[i] = A[i] * Math.cos(p); im[i] = A[i] * Math.sin(p); } ifft(re, im); const o = buf(N); for (let i = 0; i < N; i++) o[i] = re[i]; return o;
}
export const rotate = (b, k) => { const o = buf(b.length); for (let i = 0; i < b.length; i++) o[i] = b[(i + k) % b.length]; return o; };
// One player, sustained: a single wave drawn from harmonics, read with a moving speed. frames = [[time, (n, hz) => loudness]..] lets the tone open up during the attack.
const WT = 2048;
export function wave(f, sr, harm, r, top = 64) { const w = new Float32Array(WT + 1), N = Math.min(top, Math.floor(sr * 0.45 / f)); for (let n = 1; n <= N; n++) { const a = harm(n, n * f); if (!a) continue; const p = r ? r() * TAU : 0; for (let i = 0; i < WT; i++) w[i] += a * Math.sin(TAU * n * i / WT + p); } w[WT] = w[0]; return w; }
export function sustained(sr, f, { lead = 0.25, loop = 1.6, frames, breath = 0, breathQ = 25, air = 0, players = 1, spread = 0, drift = 3, shake = 0.06, chiff = 0, scoop = 0, top = 64, seed = 1 }) {
  const r = rng(seed), Ln = Math.round(Math.round(loop * f) * sr / f), xf = Math.round(0.12 * sr), S = Math.max(Math.round(lead * sr), xf + 8), n = S + Ln, o = buf(n), base = Math.round(loop * f) / Ln; // cycles per sample, whole number of cycles in the loop
  for (let v = 0; v < players; v++) {
    const seedW = seed * 7 + v, F = frames.map(([t, h]) => [t * sr, wave(f, sr, h, frames.length > 1 || players > 1 ? rng(seedW) : null, top)]), sp = players > 1 ? Math.round(spread * clamp(f / 260, 0.25, 2.5) * (v / (players - 1) - 0.5) * 2 * loop) / Ln : 0, c1 = 2 + ((v * 3 + 1) % 4), c2 = 5 + ((v * 5 + 2) % 4), p1 = r() * TAU, p2 = r() * TAU, p3 = r() * TAU, dc = Math.pow(2, drift / 1200) - 1; let ph = players > 1 ? r() : 0, fi = 0;
    for (let i = 0; i < n; i++) {
      const u = TAU * (i - S) / Ln, mv = Math.sin(u * c1 + p1) * 0.6 + Math.sin(u * c2 + p2) * 0.4, sc = scoop ? 1 + scoop * Math.exp(-i / (0.035 * sr)) : 1; ph += (base + sp) * (1 + dc * mv) * sc; ph -= ph | 0; if (ph < 0) ph += 1;
      while (fi < F.length - 2 && i > F[fi + 1][0]) fi++; const x = ph * WT, k = x | 0, q = x - k; let y = F[fi][1][k] * (1 - q) + F[fi][1][k + 1] * q; if (F.length > 1) { const w = clamp((i - F[fi][0]) / (F[fi + 1][0] - F[fi][0])); if (w > 0) y += ((F[fi + 1][1][k] * (1 - q) + F[fi + 1][1][k + 1] * q) - y) * w; }
      o[i] += y * (1 + shake * Math.sin(u * (c1 + 1) + p3)) / players;
    }
  }
  if (breath || air || chiff) {
    let e = 0; for (let i = S; i < n; i++) e += o[i] * o[i]; const rms = Math.sqrt(e / Ln), nz = white(n, r), t = buf(n), hiss = filt(Float32Array.from(nz), sr, 'hp', 2500);
    for (const [h, a] of [[1, 1], [2, 0.7], [3, 0.4], [4, 0.2]]) if (f * h < sr * 0.4) mix(t, filt(Float32Array.from(nz), sr, 'bp', f * h, breathQ), a * Math.sqrt(breathQ)); for (let i = 0; i < n; i++) { const c = chiff * Math.exp(-i / (0.03 * sr)) * Math.min(1, i / (0.004 * sr)); o[i] += rms * (t[i] * (breath + c * 2) + hiss[i] * (air + c)); }
  }
  for (let i = 0; i < xf; i++) { const w = i / xf; o[n - xf + i] = o[n - xf + i] * (1 - w) + o[S - xf + i] * w; } return { sr, ch: [o], loop: [S, n] };
}

// ---------- space ----------
export function reverbIR(sr, { low = 2.4, mid = 2, high = 0.9, pre = 0.012, rise = 0.02, len = 0, early = 0.5, tone = 1, seed = 5 }) {
  const L = Math.round((len || Math.max(low, mid) * 1.05) * sr), out = [], bands = [[90, low * 0.9, 0.7], [220, low, 0.95], [520, mid, 1], [1200, mid * 0.92, 0.9], [2800, lerp(mid, high, 0.6), 0.72 * tone], [6200, high, 0.5 * tone], [11000, high * 0.55, 0.26 * tone]];
  for (let c = 0; c < 2; c++) { const r = rng(seed * 31 + c * 977), o = buf(L), p = Math.round(pre * sr); for (const [f, t60, a] of bands) { if (f > sr * 0.45) continue; const b = filt(white(L - p, r), sr, 'bp', f, 0.75), k = 3 * Math.LN10 / (t60 * sr); for (let i = 0; i < b.length; i++) o[p + i] += b[i] * a * Math.exp(-k * i) * (1 - Math.exp(-i / (rise * sr))); }
    const E = [0.007, 0.0113, 0.0171, 0.0227, 0.0311, 0.0413, 0.0533, 0.0671]; E.forEach((t, i) => { const k = Math.round((t * (1 + 0.09 * r()) + pre * 0.4) * sr); for (let j = 0; j < 12; j++) o[k + j] += (r() * 2 - 1) * early * Math.pow(0.8, i) * 0.9; }); filt(o, sr, 'hp', 110); edges(o, sr, 0, 0.05); out.push(o); }
  let e = 0; for (const o of out) for (let i = 0; i < o.length; i++) e += o[i] * o[i]; const g = 1 / Math.sqrt(e / 2); out.forEach((o) => gain(o, g)); return { sr, ch: out };
}
export const stereo = (sr, l, r) => ({ sr, ch: [l, r] });
// Makes a wide pair out of a mono sound with short, different echoes on both sides.
export function widen(b, sr, amt = 0.35, seed = 3) { const r = rng(seed), L = Float32Array.from(b), R = Float32Array.from(b); for (const [t, g] of [[0.0071, 1], [0.0137, -0.8], [0.0229, 0.6]]) { const a = Math.round(t * (1 + r() * 0.2) * sr), c = Math.round(t * (1.13 + r() * 0.2) * sr); for (let i = b.length - 1; i >= a; i--) L[i] += b[i - a] * g * amt; for (let i = b.length - 1; i >= c; i--) R[i] -= b[i - c] * g * amt; } return { sr, ch: [L, R] }; }
