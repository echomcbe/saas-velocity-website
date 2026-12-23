// The orchestra. Every instrument is a small physical model or additive tone that draws a few notes; the player stretches them to the notes between.
// INST[name] = {lo, hi, step, env:{a, r}, g, make(midi, variant) -> sound}. Drums have `n` variants instead of a range.
import { TAU, clamp, lerp, mtof, rng, buf, white, pink, filt, sweep, env, adr, mix, gain, drive, edges, modal, string, ensemble, rotate, sustained, level, stereo, widen, Biquad } from './dsp.js';

const HI = 44100, MID = 32000, LO = 24000;
const bump = (f, list, base = 0) => { let s = base; for (const [c, bw, g] of list) { const x = (f - c) / (bw / 2); s += g / Math.sqrt(1 + x * x); } return s; };
const VOW = { // singing vowels: centre, width, loudness
  ah: [[800, 150, 1], [1150, 160, 0.5], [2800, 260, 0.13], [3500, 320, 0.07]], oh: [[450, 130, 1], [800, 150, 0.32], [2830, 260, 0.08], [3500, 300, 0.05]], oo: [[325, 120, 1], [700, 140, 0.17], [2700, 260, 0.025], [3700, 300, 0.012]],
  low: [[600, 130, 1], [1040, 150, 0.42], [2250, 240, 0.26], [2650, 260, 0.2]], mm: [[260, 110, 1], [900, 220, 0.06], [2200, 300, 0.02]],
};
const VIOLIN = [[280, 90, 0.9], [460, 120, 1.1], [720, 260, 0.7], [1050, 380, 0.7], [2500, 1300, 0.95], [3600, 1400, 0.35]], CELLO = [[110, 50, 0.9], [220, 90, 1.1], [400, 180, 0.8], [900, 500, 0.55], [2000, 1100, 0.55]];
const roll = (f, c, p = 4) => 1 / (1 + Math.pow(f / c, p));

// ---------- plucked ----------
const pluck = (o) => ({ lo: 40, hi: 88, step: 3, env: { a: 0.001, r: o.damp || 0.35 }, ...o, make(m) {
  const sr = o.sr || HI, f = mtof(m), k = (m - 60) / 12, dur = clamp((o.t60 || 2.5) * Math.pow(0.72, k) * 0.85, 0.35, o.max || 4), n = dur * sr, r = rng(m * 131 + (o.seed || 1)), out = buf(n), S = o.strings || 2;
  for (let s = 0; s < S; s++) mix(out, string(n, sr, f * Math.pow(2, ((S > 1 ? s / (S - 1) - 0.5 : 0) * (o.cents ?? 2)) / 1200), { t60: clamp((o.t60 || 2.5) * Math.pow(0.72, k), 0.25, 8) * (1 - s * 0.12), hi: (o.ring || 0.4) * Math.pow(0.85, k), pick: o.pick || 0.13, soft: clamp((o.soft ?? 0.5) - k * 0.08, 0.02, 0.92), nz: o.nz ?? 0.5, r }), 1 / S);
  if (o.knock) mix(out, modal(0.25 * sr, sr, [[o.knock, 0.5, 0.12], [o.knock * 1.9, 0.3, 0.07], [o.knock * 3.3, 0.12, 0.05]], filt(white(0.006 * sr, r), sr, 'lp', 2500)), (o.knockG || 0.5) * 6);
  for (const [bf, q, g] of o.body || []) filt(out, sr, 'pk', bf, q, g); if (o.hp) filt(out, sr, 'hp', o.hp, 0.7); if (o.lp) filt(out, sr, 'lp', o.lp, 0.6); if (o.drive) { gain(out, 1 / 0.4); drive(out, o.drive); }
  edges(out, sr, o.a || 0.0008, 0.12); return level({ sr, ch: [out] }, -20); } });

// ---------- struck and ringing ----------
const strike = (o) => ({ lo: 48, hi: 96, step: 4, env: { a: 0.001, r: o.damp || 0.6 }, ...o, make(m, v = 0) {
  const sr = o.sr || HI, f = mtof(m), k = (m - 72) / 12, dc = Math.pow(o.fall || 0.75, k), dur = clamp(Math.max(...o.modes.map((q) => q[2])) * dc * 0.95, 0.3, o.max || 5), r = rng(m * 71 + v * 13 + 5), L = [], R = [];
  for (const [x, a, t, d = 0] of o.modes) { const c = Math.pow(2, (r() - 0.5) * (o.rough || 1) / 1200); L.push([f * x * c, a, t * dc]); R.push([f * x * Math.pow(2, (d || (o.wide ?? 1.2)) / 1200) * c, a * (0.9 + r() * 0.2), t * dc * (0.92 + r() * 0.1)]); }
  const n = dur * sr, a = modal(n, sr, L), b = modal(n, sr, R); if (o.tap) { const h = filt(white(0.02 * sr, r), sr, 'bp', o.tapF || 2500, 0.8); env(h, sr, adr(0.0005, 0.018)); mix(a, h, o.tap); mix(b, h, o.tap); if (o.wood) mix(a, modal(0.1 * sr, sr, [[o.wood, 0.5, 0.07], [o.wood * 2.7, 0.25, 0.04]]), o.tap); }
  if (o.trem) { const g = o.trem; for (let i = 0; i < a.length; i++) { const s = Math.sin(TAU * 5.2 * i / sr); a[i] *= 1 + g * s; b[i] *= 1 - g * s; } } if (o.drive) { drive(a, o.drive); drive(b, o.drive); } for (const c of [a, b]) { if (o.lp) filt(c, sr, 'lp', o.lp, 0.6); edges(c, sr, o.a || 0.0006, 0.08); } return level(stereo(sr, a, b), -20); } });

// ---------- one player, blown or bowed ----------
const solo = (o) => ({ lo: 48, hi: 84, step: 3, env: { a: 0.03, r: 0.12 }, vib: 18, ...o, make(m) {
  const f = mtof(m), sr = o.sr || MID, k = (m - 60) / 12, F = o.tone(f, k); const s = sustained(sr, f, { lead: 0.3, loop: 1.7, seed: m * 17 + (o.seed || 3), drift: 3, ...o.play, frames: F }); if (o.eq) for (const e of o.eq) filt(s.ch[0], sr, ...e); s.ch[0] = s.ch[0]; return level(s, -20, 0.4); } });

// ---------- many players ----------
const many = (o) => ({ lo: 48, hi: 84, step: 4, env: { a: 0.25, r: 0.5 }, ...o, make(m) {
  const sr = o.sr || MID, N = o.size || 65536, f0 = Math.round(mtof(m) * N / sr) * sr / N, r = rng(m * 57 + (o.seed || 1)), p = []; for (let n = 1; n <= (o.top || 48); n++) { const f = n * f0; if (f > sr * 0.45) break; const a = o.harm(n, f); if (a > 0.0004) p.push([n * (o.stretch ? 1 + o.stretch * n * n : 1), a]); } for (const q of o.extra || []) p.push(q);
  const b = ensemble(N, sr, f0, p, { cents: o.cents || 28, grow: o.grow || 1, r }); if (o.breath) { const h = filt(filt(white(N, r), sr, 'bp', o.breath, 0.7), sr, 'hp', 300), x = 3000; for (let i = 0; i < x; i++) h[N - x + i] = h[N - x + i] * (1 - i / x) + h[i] * (i / x) * 0; mix(b, h, 0.02 * (o.breathG || 1)); }
  if (o.shiver) { const c = Math.round(o.shiver * N / sr), c2 = c + 3; for (let i = 0; i < N; i++) b[i] *= 0.62 + 0.38 * Math.sin(TAU * c * i / N) + 0.16 * Math.sin(TAU * c2 * i / N); }
  return level({ ...stereo(sr, b, rotate(b, (N * 0.41) | 0)), loop: [0, N] }, -20, 0.5); } });

// ---------- drums ----------
const drum = (n, g, fn, o = {}) => ({ drum: true, n, g, env: { a: 0.0005, r: 0.2 }, ...o, make(v) { const r = rng(v * 991 + n * 7 + 3), s = fn(r, v); const out = s.ch ? s : { sr: HI, ch: [s] }; for (const c of out.ch) edges(c, out.sr, 0.0003, 0.04); return level(out, -16, 0.09); } });
// A skin: modes that start a little high and settle, plus the stroke itself.
function skin(sr, dur, f, { t60 = 0.6, bend = 0.25, bendT = 0.04, hit = 0.4, hitF = 1500, hitD = 0.03, modes = [[1, 1, 1], [1.59, 0.55, 0.6], [2.14, 0.35, 0.45], [2.3, 0.28, 0.4], [2.65, 0.2, 0.35], [2.92, 0.16, 0.3], [3.5, 0.1, 0.25]], r }) {
  const o = buf(dur * sr), n = o.length; for (const [x, a, t] of modes) { let p = r() * 0.4; const ff = f * x * (1 + (r() - 0.5) * 0.02), k = 3 * Math.LN10 / (t60 * t * sr); for (let i = 0; i < n; i++) { p += ff * (1 + bend * Math.exp(-i / (bendT * sr))) / sr; o[i] += Math.sin(TAU * p) * a * Math.exp(-k * i); } }
  const h = env(filt(filt(white(Math.min(n, hitD * 6 * sr), r), sr, 'lp', hitF, 0.9), sr, 'hp', hitF * 0.12), sr, adr(0.0006, hitD)); return mix(o, h, hit * 3);
}
const metal = (n, sr, r, lo, hi, count, t0, t1) => { const m = []; for (let i = 0; i < count; i++) { const u = r(), f = lo * Math.pow(hi / lo, u); m.push([f, (0.3 + r() * 0.7) * Math.pow(f / lo, -0.25), lerp(t0, t1, u) * (0.6 + r() * 0.8)]); } return modal(n, sr, m); };
const hiss = (sec, r, f1, f2, a, d) => env(filt(filt(white(sec * HI, r), HI, 'hp', f1), HI, 'lp', f2), HI, adr(a, d));
const cym = (r, dur, t1, t0, a = 0.001) => { const mk = (q) => { const b = metal(dur * HI, HI, q, 320, 13000, 90, t1, t0); const h = env(filt(white(dur * HI, q), HI, 'hp', 4500), HI, adr(a, t0 * 0.7)); mix(b, h, 2.2); return filt(b, HI, 'hp', 260); }; return stereo(HI, mk(r), mk(rng(r() * 1e6))); };

export const INST = {
  // strings you pluck
  harp: pluck({ lo: 36, hi: 96, ring: 0.42, t60: 3.6, soft: 0.72, nz: 0.18, pick: 0.32, cents: 0.8, body: [[190, 1.2, 2.5], [420, 1.4, 1.5]], damp: 0.9, max: 3.6 }),
  lute: pluck({ lo: 40, hi: 88, ring: 0.5, t60: 2.7, soft: 0.42, nz: 0.42, pick: 0.17, cents: 2.4, body: [[105, 5, 4], [205, 6, 4], [410, 3, 2], [2600, 1.2, -2]], knock: 160, knockG: 0.25 }),
  nylon: pluck({ lo: 40, hi: 86, ring: 0.3, t60: 2.4, soft: 0.68, nz: 0.25, pick: 0.24, strings: 1, body: [[100, 5, 5], [195, 6, 4], [380, 3, 2]], knock: 130, knockG: 0.2 }),
  oud: pluck({ lo: 38, hi: 80, ring: 0.22, t60: 1.6, soft: 0.55, nz: 0.5, pick: 0.09, cents: 5, body: [[95, 4, 5], [180, 4, 4], [350, 3, 3], [900, 1.4, 2]], knock: 210, knockG: 0.7 }),
  koto: pluck({ lo: 45, hi: 90, ring: 0.75, t60: 2.2, soft: 0.22, nz: 0.4, pick: 0.075, strings: 1, body: [[260, 4, 3], [620, 3, 3], [1500, 1.5, 2]], knock: 420, knockG: 0.35 }),
  kora: pluck({ lo: 43, hi: 91, ring: 0.42, t60: 1.8, soft: 0.5, nz: 0.35, pick: 0.21, cents: 1.4, body: [[170, 4, 4], [330, 4, 3], [2200, 1.2, 2]], knock: 240, knockG: 0.45 }),
  santur: pluck({ lo: 48, hi: 91, ring: 0.7, t60: 3.2, soft: 0.34, nz: 0.15, pick: 0.11, strings: 4, cents: 8, body: [[300, 3, 2], [1900, 1, 2]], knock: 700, knockG: 0.5, damp: 1.2, max: 3 }),
  pizz: pluck({ lo: 40, hi: 88, ring: 0.12, t60: 0.62, soft: 0.66, nz: 0.4, pick: 0.2, strings: 3, cents: 9, body: [[280, 3, 4], [480, 3, 3], [1000, 1.5, 2]], knock: 230, knockG: 0.6, damp: 0.2 }),
  ubass: pluck({ sr: LO, lo: 28, hi: 60, ring: 0.16, t60: 2.6, soft: 0.8, nz: 0.35, pick: 0.2, strings: 1, body: [[70, 2, 4], [140, 2, 3], [700, 1, 2]], knock: 90, knockG: 0.5, lp: 3200, damp: 0.14 }),
  wire: pluck({ lo: 33, hi: 84, ring: 0.6, t60: 1.3, soft: 0.2, nz: 0.3, pick: 0.06, strings: 2, cents: 6, drive: 2.2, body: [[700, 1, 3]], hp: 70, damp: 0.09 }),
  // keys and mallets
  piano: strike({ lo: 33, hi: 96, step: 3, sr: MID, fall: 0.68, wide: 1.1, rough: 0.6, a: 0.0025, lp: 5200, tap: 0.06, tapF: 700, wood: 110, damp: 0.4, max: 5, modes: [[1, 1, 5], [1, 0.25, 1.6, 1.8], [2.001, 0.42, 3.4], [3.004, 0.2, 2.5], [4.009, 0.11, 1.9], [5.018, 0.055, 1.4], [6.03, 0.03, 1.1], [7.05, 0.018, 0.9], [8.07, 0.01, 0.7]] }),
  epiano: strike({ lo: 36, hi: 88, step: 4, sr: MID, fall: 0.72, trem: 0.16, damp: 0.25, drive: 1.1, modes: [[1, 1, 3.2], [2, 0.16, 1.8], [3, 0.05, 1.1], [7.02, 0.05, 0.3], [14.1, 0.035, 0.12]] }),
  celesta: strike({ lo: 55, hi: 103, tap: 0.05, wood: 420, modes: [[1, 1, 2], [2.0, 0.07, 1.1], [3.98, 0.16, 0.6], [9.7, 0.05, 0.2]] }),
  glock: strike({ lo: 67, hi: 108, tap: 0.04, tapF: 5000, modes: [[1, 1, 2.6], [2.756, 0.36, 1.2], [5.404, 0.16, 0.45], [8.93, 0.07, 0.18]] }),
  musicbox: strike({ lo: 60, hi: 98, tap: 0.12, tapF: 4200, wood: 900, modes: [[1, 1, 1.7], [2.01, 0.2, 0.9], [6.27, 0.13, 0.4], [10.4, 0.04, 0.15]], wide: 3 }),
  kalimba: strike({ lo: 48, hi: 91, tap: 0.16, tapF: 1100, wood: 260, modes: [[1, 1, 1.5], [2.01, 0.08, 0.7], [5.6, 0.12, 0.16], [12.1, 0.03, 0.05]], damp: 0.8 }),
  marimba: strike({ lo: 41, hi: 91, fall: 0.6, tap: 0.1, tapF: 900, modes: [[1, 1, 0.95], [3.93, 0.22, 0.32], [9.24, 0.06, 0.1]] }),
  vibes: strike({ lo: 53, hi: 89, trem: 0.24, a: 0.002, modes: [[1, 1, 4], [3.98, 0.14, 1.4], [10.1, 0.03, 0.3]] }),
  log: strike({ lo: 36, hi: 72, fall: 0.8, tap: 0.3, tapF: 700, wood: 180, modes: [[1, 1, 0.42], [2.71, 0.28, 0.2], [4.4, 0.12, 0.1]] }),
  steel: strike({ lo: 52, hi: 88, tap: 0.08, tapF: 1800, drive: 1.3, wide: 5, modes: [[1, 1, 1.1], [2.003, 0.5, 0.9], [3.01, 0.22, 0.5], [4.02, 0.16, 0.42], [5.1, 0.06, 0.2]] }),
  tubular: strike({ lo: 48, hi: 84, fall: 0.8, tap: 0.06, tapF: 2600, max: 6, modes: [[0.5, 0.25, 5], [1, 0.8, 6], [1.19, 0.35, 3.6], [1.5, 0.3, 3], [2, 0.6, 3.6], [2.51, 0.24, 2], [2.98, 0.18, 1.6], [4.1, 0.14, 1], [5.4, 0.08, 0.6]] }),
  gong: strike({ lo: 48, hi: 84, fall: 0.8, a: 0.002, tap: 0.05, tapF: 1200, modes: [[1, 1, 3.6, 14], [1.49, 0.16, 2], [2.0, 0.3, 2.4, 9], [2.76, 0.3, 1.5], [4.6, 0.1, 0.7], [6.1, 0.05, 0.4]] }),
  crystal: strike({ lo: 60, hi: 100, a: 0.012, wide: 6, max: 5, modes: [[1, 1, 5], [2.32, 0.12, 2.4], [2.9, 0.06, 1.6], [4.25, 0.07, 1.2], [6.63, 0.03, 0.5]] }),
  synth: { lo: 40, hi: 90, step: 4, env: { a: 0.002, r: 0.18 }, make(m) { const f = mtof(m), n = 1.1 * HI, r = rng(m), a = buf(n), b = buf(n), w = [0.996, 1.004, 1]; for (let v = 0; v < 3; v++) { let p = r(); const q = f * w[v] / HI, o = v === 1 ? b : a; for (let i = 0; i < n; i++) { p += q; p -= p | 0; let y = 2 * p - 1; if (p < q) { const t = p / q; y -= 2 * t - t * t - 1; } else if (p > 1 - q) { const t = (p - 1) / q; y -= t * t + 2 * t + 1; } o[i] += y * 0.5; if (v === 2) b[i] += y * 0.5; } } for (const o of [a, b]) { sweep(o, HI, 'lp', (t) => 240 + f * 1.2 + (2600 + f * 2) * Math.exp(-t * 9), 1.6); env(o, HI, adr(0.002, 0.7)); edges(o, HI, 0.001, 0.1); } return level(stereo(HI, a, b), -20); } },
  // one player
  flute: solo({ lo: 55, hi: 96, env: { a: 0.045, r: 0.14 }, vib: 16, play: { breath: 0.05, air: 0.012, chiff: 0.13, scoop: -0.012 }, tone: (f) => [[0, (n) => [0, 0.9, 0.12, 0.03][n] || 0], [0.12, (n, h) => ([0, 1, 0.42, 0.2, 0.08, 0.04, 0.02][n] || 0.01 / n) * roll(h, 5200)]] }),
  whistle: solo({ lo: 62, hi: 98, env: { a: 0.02, r: 0.09 }, vib: 14, play: { breath: 0.035, air: 0.02, chiff: 0.2, scoop: 0.01 }, tone: () => [[0, (n) => [0, 1, 0.16, 0.24, 0.05, 0.05, 0.02][n] || 0]] }),
  ocarina: solo({ lo: 53, hi: 86, env: { a: 0.05, r: 0.12 }, vib: 12, play: { breath: 0.09, air: 0.01, chiff: 0.1, scoop: -0.02 }, tone: () => [[0, (n) => [0, 1, 0.06, 0.05, 0.012][n] || 0]] }),
  pan: solo({ lo: 50, hi: 86, env: { a: 0.03, r: 0.1 }, vib: 10, play: { breath: 0.2, breathQ: 14, air: 0.035, chiff: 0.42, scoop: -0.015 }, tone: () => [[0, (n) => [0, 1, 0.09, 0.22, 0.03, 0.05][n] || 0]] }),
  ney: solo({ lo: 50, hi: 84, env: { a: 0.07, r: 0.16 }, vib: 22, play: { breath: 0.16, breathQ: 10, air: 0.03, chiff: 0.12, scoop: -0.03 }, tone: () => [[0, (n) => [0, 0.8, 0.5, 0.16, 0.05][n] || 0], [0.18, (n) => [0, 0.8, 0.7, 0.38, 0.2, 0.09, 0.05, 0.02][n] || 0]] }),
  clarinet: solo({ lo: 43, hi: 84, env: { a: 0.035, r: 0.09 }, vib: 7, play: { breath: 0.012, air: 0.003, chiff: 0.03 }, tone: () => [[0, (n, h) => (n % 2 ? 1 / n : 0.05 / n) * roll(h, 1400, 2)], [0.08, (n, h) => (n % 2 ? 1 / Math.pow(n, 0.9) : 0.12 / n) * roll(h, 2600, 3)]] }),
  duduk: solo({ lo: 45, hi: 77, env: { a: 0.09, r: 0.18 }, vib: 24, play: { breath: 0.03, air: 0.004, scoop: -0.035 }, tone: () => [[0, (n, h) => (n % 2 ? 1 : 0.55) / n * roll(h, 700, 2)], [0.2, (n, h) => (n % 2 ? 1 : 0.6) * bump(h, [[520, 420, 1], [1150, 500, 0.45], [2700, 900, 0.1]], 0.12) / Math.pow(n, 0.5) * roll(h, 3600)]] }),
  oboe: solo({ lo: 58, hi: 88, env: { a: 0.03, r: 0.1 }, vib: 16, play: { breath: 0.008, air: 0.003, chiff: 0.02 }, tone: () => [[0, (n, h) => bump(h, [[1000, 700, 1], [2900, 1000, 0.4]], 0.18) / Math.pow(n, 0.35) * roll(h, 5200)]] }),
  harmonium: solo({ lo: 41, hi: 84, env: { a: 0.08, r: 0.14 }, vib: 5, play: { players: 3, spread: 1.1, breath: 0.01, air: 0.006 }, tone: () => [[0, (n, h) => Math.pow(n, -0.75) * bump(h, [[900, 900, 0.8], [2100, 1200, 0.4]], 0.4) * roll(h, 4600)]] }),
  horn: solo({ lo: 38, hi: 79, env: { a: 0.06, r: 0.2 }, vib: 5, play: { players: 3, spread: 0.8, air: 0.003, chiff: 0.02 }, tone: () => [[0, (n, h) => Math.pow(n, -1.6) * roll(h, 600, 2)], [0.14, (n, h) => Math.pow(n, -0.55) * roll(h, 1150, 3.2)], [0.3, (n, h) => Math.pow(n, -0.7) * roll(h, 950, 3)]] }),
  brass: solo({ lo: 34, hi: 79, env: { a: 0.03, r: 0.16 }, vib: 6, play: { players: 4, spread: 1.6, air: 0.004, chiff: 0.04, scoop: -0.012 }, tone: () => [[0, (n, h) => Math.pow(n, -1.1) * roll(h, 800, 2)], [0.07, (n, h) => Math.pow(n, -0.15) * roll(h, 2600, 2.6)], [0.3, (n, h) => Math.pow(n, -0.35) * roll(h, 1900, 2.6)]] }),
  trumpet: solo({ lo: 52, hi: 86, env: { a: 0.02, r: 0.12 }, vib: 12, play: { players: 2, spread: 0.9, air: 0.003, chiff: 0.05, scoop: -0.01 }, tone: () => [[0, (n, h) => Math.pow(n, -0.9) * roll(h, 1200, 2)], [0.05, (n, h) => bump(h, [[1300, 1500, 1], [2700, 1600, 0.5]], 0.3) * Math.pow(n, -0.1) * roll(h, 4600, 3)]] }),
  fiddle: solo({ lo: 55, hi: 91, env: { a: 0.05, r: 0.1 }, vib: 26, slide: 1, play: { breath: 0.02, breathQ: 6, air: 0.012, chiff: 0.05, scoop: -0.012, shake: 0.09, drift: 5 }, tone: () => [[0, (n, h) => bump(h, VIOLIN, 0.12) / n * roll(h, 7000)]] }),
  cello: solo({ lo: 36, hi: 72, env: { a: 0.08, r: 0.18 }, vib: 22, slide: 1, play: { breath: 0.02, breathQ: 6, air: 0.006, chiff: 0.04, scoop: -0.012, shake: 0.08, drift: 4 }, tone: () => [[0, (n, h) => bump(h, CELLO, 0.12) / Math.pow(n, 0.9) * roll(h, 4200)]] }),
  voice: solo({ lo: 55, hi: 86, env: { a: 0.12, r: 0.25 }, vib: 34, slide: 1, play: { breath: 0.03, breathQ: 8, air: 0.012, scoop: -0.02, shake: 0.07, drift: 6 }, tone: () => [[0, (n, h) => Math.pow(n, -1.2) * bump(h, VOW.oo, 0.02)], [0.24, (n, h) => Math.pow(n, -0.9) * (bump(h, VOW.oh, 0.02) + 0.5 * bump(h, VOW.ah, 0))]] }),
  lead: solo({ lo: 48, hi: 91, sr: HI, env: { a: 0.01, r: 0.12 }, vib: 12, slide: 1, play: { players: 3, spread: 1.8 }, tone: () => [[0, (n, h) => 1 / n * roll(h, 5200, 2)], [0.25, (n, h) => 1 / n * roll(h, 2600, 2)]] }),
  square: solo({ lo: 36, hi: 88, env: { a: 0.006, r: 0.08 }, vib: 8, play: { players: 2, spread: 0.7 }, tone: () => [[0, (n, h) => (n % 2 ? 1 : 0.18) / n * roll(h, 3600, 2)], [0.2, (n, h) => (n % 2 ? 1 : 0.18) / n * roll(h, 1500, 2)]] }),
  sbass: solo({ sr: LO, lo: 26, hi: 60, env: { a: 0.006, r: 0.09 }, vib: 0, play: { players: 2, spread: 0.4, lead: 0.3 }, tone: () => [[0, (n, h) => (n === 1 ? 1.6 : 1 / n) * roll(h, 1500, 3)], [0.16, (n, h) => (n === 1 ? 1.6 : 1 / n) * roll(h, 420, 3)]] }),
  // many players
  strings: many({ lo: 48, hi: 91, env: { a: 0.28, r: 0.45 }, cents: 24, harm: (n, f) => bump(f, VIOLIN, 0.35) / n * roll(f, 5200) }),
  spicc: many({ lo: 43, hi: 86, env: { a: 0.012, r: 0.07 }, hold: 0.09, cents: 20, seed: 9, harm: (n, f) => bump(f, VIOLIN, 0.35) / Math.pow(n, 0.8) * roll(f, 6000) }),
  tremolo: many({ lo: 43, hi: 88, env: { a: 0.2, r: 0.3 }, cents: 26, shiver: 13, seed: 4, harm: (n, f) => bump(f, VIOLIN, 0.35) / Math.pow(n, 0.9) * roll(f, 5600) }),
  lowstr: many({ sr: LO, lo: 28, hi: 60, env: { a: 0.16, r: 0.35 }, cents: 18, harm: (n, f) => bump(f, CELLO, 0.3) / Math.pow(n, 0.9) * roll(f, 2600) }),
  lowspicc: many({ sr: LO, lo: 28, hi: 60, env: { a: 0.01, r: 0.08 }, hold: 0.1, cents: 16, seed: 6, harm: (n, f) => bump(f, CELLO, 0.4) / Math.pow(n, 0.65) * roll(f, 3600) }),
  choir: many({ lo: 52, hi: 84, env: { a: 0.4, r: 0.7 }, cents: 34, breath: 2600, harm: (n, f) => Math.pow(n, -0.85) * bump(f, VOW.ah, 0.015) }),
  choiroo: many({ lo: 50, hi: 84, env: { a: 0.5, r: 0.8 }, cents: 32, breath: 1200, breathG: 1.2, harm: (n, f) => Math.pow(n, -0.9) * bump(f, VOW.oo, 0.012) }),
  men: many({ sr: LO, lo: 36, hi: 62, env: { a: 0.35, r: 0.6 }, cents: 26, breath: 1000, harm: (n, f) => Math.pow(n, -0.75) * bump(f, VOW.low, 0.02) }),
  warm: many({ sr: LO, lo: 40, hi: 80, env: { a: 0.7, r: 1.1 }, cents: 38, harm: (n, f) => Math.pow(n, -1.5) * roll(f, 1500, 2) }),
  glass: many({ lo: 55, hi: 95, env: { a: 0.6, r: 1.2 }, cents: 12, top: 1, harm: () => 1, extra: [[2.0, 0.14], [2.76, 0.07, 18], [3, 0.1], [4.1, 0.05, 20], [5.4, 0.04, 20], [6, 0.03]] }),
  air: many({ lo: 48, hi: 84, env: { a: 0.9, r: 1.4 }, cents: 120, grow: 0.7, harm: (n, f) => Math.pow(n, -1.1) * roll(f, 4200, 2) }),
  dark: many({ sr: LO, lo: 24, hi: 52, env: { a: 0.8, r: 1.2 }, cents: 30, harm: (n, f) => Math.pow(n, -0.9) * bump(f, [[180, 160, 1], [420, 220, 0.4], [950, 300, 0.12]], 0.03) }),
  bowed: many({ lo: 43, hi: 79, env: { a: 0.9, r: 1.3 }, cents: 10, top: 1, harm: () => 1, extra: [[1.0, 0.5, 30], [2.41, 0.26, 24], [2.93, 0.2, 24], [4.07, 0.13, 26], [5.21, 0.1, 26], [6.8, 0.05, 30]] }),
  organ: many({ lo: 43, hi: 91, env: { a: 0.08, r: 0.35 }, cents: 7, top: 1, harm: () => 1, extra: [[2, 0.6], [3, 0.2], [4, 0.34], [6, 0.12], [8, 0.12]] }),
  // drums and small percussion
  kick: drum(2, 1, (r) => skin(HI, 0.6, 46, { t60: 0.55, bend: 1.6, bendT: 0.022, hit: 0.16, hitF: 2400, hitD: 0.006, modes: [[1, 1, 1], [1.6, 0.16, 0.4]], r })),
  taiko: drum(4, 1, (r, v) => { const b = skin(HI, 1.5, 62 + v * 1.2, { t60: 1.15, bend: 0.32, bendT: 0.05, hit: 0.5, hitF: 1300, hitD: 0.022, r }); return widen(drive(gain(b, 0.6), 1.4), HI, 0.25, v + 3); }),
  tom: drum(4, 1, (r, v) => widen(skin(HI, 0.8, [98, 100, 131, 133][v], { t60: 0.6, bend: 0.2, hit: 0.45, hitF: 2200, hitD: 0.016, r }), HI, 0.2, v + 9), { split: 2 }),
  doum: drum(3, 1, (r, v) => skin(HI, 0.9, 84 + v, { t60: 0.7, bend: 0.12, hit: 0.22, hitF: 900, hitD: 0.014, modes: [[1, 1, 1], [1.59, 0.3, 0.5], [2.14, 0.14, 0.4], [2.65, 0.08, 0.3]], r })),
  tak: drum(4, 1, (r, v) => { const b = skin(HI, 0.22, 340 + v * 9, { t60: 0.16, bend: 0.05, hit: 1.1, hitF: 5200, hitD: 0.012, r }); mix(b, modal(0.2 * HI, HI, [[6100, 0.14, 0.1], [7450, 0.1, 0.12], [8900, 0.07, 0.09]])); return filt(b, HI, 'hp', 240); }),
  tabla: drum(4, 1, (r, v) => { const b = v < 2 ? skin(HI, 0.7, 92, { t60: 0.6, bend: v ? 0.5 : -0.18, bendT: 0.09, hit: 0.12, hitF: 1400, hitD: 0.01, modes: [[1, 1, 1], [2, 0.3, 0.6], [3, 0.12, 0.4]], r }) : skin(HI, 0.5, 294, { t60: 0.45, bend: 0.02, hit: 0.3, hitF: 3800, hitD: 0.006, modes: [[1, 0.5, 0.7], [2, 1, 1], [3, 0.55, 0.7], [4, 0.22, 0.5], [5.02, 0.12, 0.35]], r }); return b; }, { split: 2 }),
  conga: drum(4, 1, (r, v) => v < 2 ? skin(HI, 0.45, [196, 262][v], { t60: 0.32, bend: 0.06, hit: 0.3, hitF: 2400, hitD: 0.008, modes: [[1, 1, 1], [1.61, 0.3, 0.4], [2.4, 0.14, 0.3]], r }) : filt(skin(HI, 0.22, 400, { t60: 0.12, bend: 0.03, hit: 1, hitF: 4600, hitD: 0.02, r }), HI, 'hp', 300), { split: 1 }),
  snare: drum(3, 1, (r) => { const b = skin(HI, 0.32, 186, { t60: 0.16, bend: 0.12, hit: 0.3, hitF: 3500, hitD: 0.008, r }); mix(b, hiss(0.3, r, 1500, 9500, 0.001, 0.13), 1.5); return b; }),
  march: drum(3, 1, (r) => { const b = skin(HI, 0.26, 228, { t60: 0.12, bend: 0.08, hit: 0.5, hitF: 4200, hitD: 0.005, r }); mix(b, hiss(0.22, r, 2400, 11000, 0.001, 0.085), 1.5); return b; }),
  brush: drum(3, 0.8, (r) => hiss(0.3, r, 1400, 7000, 0.03, 0.12)),
  clap: drum(3, 1, (r) => { const b = buf(0.3 * HI); [0, 0.011, 0.021, 0.029].forEach((t, i) => mix(b, env(filt(white(0.2 * HI, r), HI, 'bp', 1500, 1.1), HI, adr(0.0005, i === 3 ? 0.11 : 0.009)), 1, Math.round(t * HI))); return b; }),
  shaker: drum(4, 0.8, (r) => hiss(0.12, r, 5200, 12000, 0.018, 0.045)),
  shakerb: drum(4, 0.8, (r) => hiss(0.16, r, 3600, 9000, 0.008, 0.08)),
  hat: drum(4, 0.8, (r) => { const b = metal(0.12 * HI, HI, r, 4200, 14000, 26, 0.09, 0.05); return mix(b, hiss(0.1, r, 7000, 16000, 0.0005, 0.03), 1.6); }),
  hato: drum(2, 0.8, (r) => { const b = metal(0.6 * HI, HI, r, 3800, 14000, 34, 0.6, 0.35); return mix(b, hiss(0.5, r, 6500, 16000, 0.001, 0.25), 1.6); }),
  ride: drum(2, 0.8, (r) => { const b = metal(1.6 * HI, HI, r, 500, 12000, 50, 1.6, 0.8); return mix(b, modal(0.4 * HI, HI, [[3300, 1.6, 0.5], [5120, 1, 0.4]])); }),
  crash: drum(2, 1, (r) => cym(r, 3, 2.8, 1.5)),
  swell: { drum: true, n: 1, g: 1, env: { a: 0.01, r: 0.3 }, at: 1.8, make() { const s = cym(rng(77), 2.4, 2.4, 2.4); for (const c of s.ch) { sweep(c, HI, 'lp', (t) => 500 + 9000 * Math.pow(clamp(t / 1.8), 2), 0.6); for (let i = 0; i < c.length; i++) { const t = i / HI; c[i] *= t < 1.8 ? Math.pow(t / 1.8, 2.6) : Math.exp(-(t - 1.8) * 7); } edges(c, HI, 0.01, 0.08); } return level(s, -18, 0.2); } },
  tamb: drum(3, 0.8, (r) => { const b = buf(0.3 * HI); for (let k = 0; k < 7; k++) mix(b, modal(0.25 * HI, HI, [[5200 + r() * 1500, 0.5, 0.14], [7800 + r() * 2000, 0.4, 0.16], [10500 + r() * 2000, 0.25, 0.1]]), 0.5 + r() * 0.5, Math.round(r() * 0.03 * HI)); return mix(b, hiss(0.1, r, 6000, 14000, 0.001, 0.03), 0.5); }),
  bells: drum(3, 0.8, (r) => { const b = buf(0.7 * HI); for (let k = 0; k < 9; k++) { const f = 3600 + r() * 2600; mix(b, modal(0.6 * HI, HI, [[f, 0.5, 0.5], [f * 1.52, 0.25, 0.3], [f * 2.3, 0.1, 0.16]]), 0.4 + r() * 0.6, Math.round(r() * 0.05 * HI)); } return b; }),
  tri: drum(2, 0.7, (r) => modal(1.8 * HI, HI, [[4120, 0.5, 1.6], [6230, 0.6, 1.7], [9410, 0.45, 1.2], [12100, 0.25, 0.8]])),
  block: drum(4, 0.9, (r, v) => modal(0.16 * HI, HI, [[[820, 830, 1220, 1230][v], 1, 0.09], [[1900, 1910, 2860, 2870][v], 0.4, 0.05]]), { split: 2 }),
  rim: drum(3, 0.9, (r) => { const b = modal(0.1 * HI, HI, [[1720, 0.8, 0.04], [2650, 0.5, 0.03], [480, 0.5, 0.05]]); return mix(b, hiss(0.03, r, 2000, 8000, 0.0004, 0.006), 0.8); }),
  tick: drum(4, 0.8, (r, v) => modal(0.09 * HI, HI, [[2900 + v * 310, 0.7, 0.03], [5300 + v * 200, 0.5, 0.025], [7900, 0.3, 0.014]])),
  gear: drum(4, 0.9, (r, v) => { const b = metal(0.3 * HI, HI, r, 420, 6500, 16, 0.22, 0.07); return mix(b, hiss(0.05, r, 900, 6000, 0.0005, 0.012), 1.2); }),
  anvil: drum(3, 0.9, (r, v) => { const f = 610 + v * 22; const b = modal(1.3 * HI, HI, [[f, 0.4, 0.6], [f * 2.32, 0.9, 1.1], [f * 3.91, 0.8, 0.9], [f * 5.63, 0.6, 0.6], [f * 8.1, 0.4, 0.4], [f * 10.9, 0.3, 0.25]]); return mix(b, hiss(0.03, r, 2500, 12000, 0.0003, 0.006), 1.5); }),
  steam: drum(2, 0.7, (r) => env(sweep(white(0.5 * HI, r), HI, 'bp', (t) => 5200 - 3800 * t, 0.9), HI, adr(0.02, 0.28))),
  tam: drum(1, 1, (r) => { const mk = (q) => { const b = metal(4.5 * HI, HI, q, 70, 5200, 80, 4.6, 1.3); const h = metal(4.5 * HI, HI, q, 700, 7600, 60, 2, 1); for (let i = 0; i < h.length; i++) h[i] *= Math.min(1, i / (0.35 * HI)); mix(b, h, 0.6); return b; }; return stereo(HI, mk(r), mk(rng(5150))); }),
  boom: drum(2, 1, (r) => { const b = skin(HI, 2.4, 36, { t60: 2, bend: 1.2, bendT: 0.05, hit: 0.6, hitF: 700, hitD: 0.06, modes: [[1, 1, 1], [1.5, 0.35, 0.6], [2.2, 0.2, 0.4]], r }); return widen(drive(gain(b, 0.7), 1.8), HI, 0.3, 5); }),
  rise: { drum: true, n: 1, g: 1, env: { a: 0.01, r: 0.2 }, at: 1.9, make() { const r = rng(8), b = white(2 * HI, r), c = white(2 * HI, r); for (const q of [b, c]) { sweep(q, HI, 'bp', (t) => 300 * Math.pow(18, t / 1.9), 2.2); for (let i = 0; i < q.length; i++) { const t = i / HI; q[i] *= t < 1.9 ? Math.pow(t / 1.9, 2.2) : Math.max(0, 1 - (t - 1.9) * 14); } } return level(stereo(HI, b, c), -20, 0.2); } },
  chimes: { drum: true, n: 1, g: 0.8, env: { a: 0.001, r: 0.5 }, make() { const r = rng(21), L = buf(3 * HI), R = buf(3 * HI); for (let k = 0; k < 26; k++) { const f = 1900 * Math.pow(2, k / 13) * (1 + (r() - 0.5) * 0.02), t = 0.05 + k * 0.038 + r() * 0.02, a = 0.3 + r() * 0.5, p = k / 25; const b = modal(1.6 * HI, HI, [[f, 0.6, 1.4], [f * 2.76, 0.2, 0.6], [f * 5.4, 0.06, 0.2]]); mix(L, b, a * Math.cos(p * 1.4), Math.round(t * HI)); mix(R, b, a * Math.sin(p * 1.4 + 0.1), Math.round(t * HI)); } edges(L, HI, 0.001, 0.2); edges(R, HI, 0.001, 0.2); return level(stereo(HI, L, R), -22); } },
};
// Which drawn note serves a wanted note, and how far it must be stretched.
export function zone(name, midi) { const I = INST[name]; if (!I) return null; if (I.drum) return { key: 0, rate: 1 }; const k = clamp(I.lo + Math.round((midi - I.lo) / I.step) * I.step, I.lo, I.hi); return { key: k, rate: Math.pow(2, (midi - k) / 12) }; }
