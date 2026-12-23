// Turns written music (themes.js) into notes. A piece is melody lines in scale steps, chord symbols, and parts that follow the chords.
// Melody: `5,e 1e 2q 6h |` = step, octave marks (, down ' up), length (w h q e s, dot = half longer, T and t = long and short of a triplet). `-q` is a rest, `^` a grace note, # and b bend a step.
// Chords: roman numerals on the steps of the piece's own scale, big = major, small = minor, then 7 M7 6 9 sus2 sus4 o +, `/3` = bass step, `:2` = beats. Bars are split by |.
import { rng, hash, clamp } from './dsp.js';
export const MODES = { major: [0, 2, 4, 5, 7, 9, 11], lydian: [0, 2, 4, 6, 7, 9, 11], mixolydian: [0, 2, 4, 5, 7, 9, 10], dorian: [0, 2, 3, 5, 7, 9, 10], aeolian: [0, 2, 3, 5, 7, 8, 10], phrygian: [0, 1, 3, 5, 7, 8, 10], phrygdom: [0, 1, 4, 5, 7, 8, 10], harmonic: [0, 2, 3, 5, 7, 8, 11] };
const KEY = { C: 0, 'C#': 1, Db: 1, D: 2, Eb: 3, E: 4, F: 5, 'F#': 6, Gb: 6, G: 7, Ab: 8, A: 9, Bb: 10, B: 11 };
const LEN = { w: 4, h: 2, q: 1, e: 0.5, s: 0.25, T: 2 / 3, t: 1 / 3 }, ROM = { I: 1, II: 2, III: 3, IV: 4, V: 5, VI: 6, VII: 7 };
const acc = (s) => (s === '#' ? 1 : s === 'b' ? -1 : 0);
export const step = (P, deg) => { const S = MODES[P.mode], k = Math.floor((deg - 1) / 7), i = (((deg - 1) % 7) + 7) % 7; return S[i] + 12 * k; }; // semitones above the tonic

export function line(P, text) { // -> [{t, d, s (semitones above tonic), g}], checks that every bar is full
  const out = []; let t = 0, bar = 0, problem = null; for (const tok of text.trim().split(/\s+/)) {
    if (tok === '|') { bar++; if (Math.abs(t - bar * P.meter) > 1e-6) { problem ||= `bar ${bar} ends at ${t}, wanted ${bar * P.meter}`; } continue; }
    const m = /^(\^?)([#b]?)([1-7-])([',]*)([whqesTt])(\.?)$/.exec(tok); if (!m) { problem ||= 'cannot read ' + tok; continue; } const d = LEN[m[5]] * (m[6] ? 1.5 : 1);
    if (m[3] !== '-') { let o = 0; for (const c of m[4]) o += c === "'" ? 1 : -1; out.push({ t, d, s: step(P, +m[3]) + acc(m[2]) + 12 * o, g: !!m[1] }); } t += d;
  } bar++; if (Math.abs(t - bar * P.meter) > 1e-6) problem ||= `last bar ends at ${t}, wanted ${bar * P.meter}`; out.bars = bar; out.problem = problem; return out;
}
export function chords(P, text) { // -> [{t, d, pcs:[semitones], root, bass, name}]
  const out = []; text.split('|').forEach((b, i) => { const L = b.trim().split(/\s+/); let t = i * P.meter; for (const tok of L) { const [sym, dur] = tok.split(':'), d = dur ? +dur : P.meter / L.length, m = /^([b#]?)(VII|VI|IV|V|III|II|I|vii|vi|iv|v|iii|ii|i)(M7|7|6|9|sus2|sus4|o|\+|5)?(?:\/([b#]?)([1-7]))?$/.exec(sym); if (!m) throw new Error(`${P.id}: cannot read chord ${tok}`);
    const big = m[2] === m[2].toUpperCase(), root = step(P, ROM[m[2].toUpperCase()]) + acc(m[1]), q = m[3] || ''; let iv = big ? [0, 4, 7] : [0, 3, 7]; if (q === 'o') iv = [0, 3, 6]; if (q === '+') iv = [0, 4, 8]; if (q === 'sus2') iv = [0, 2, 7]; if (q === 'sus4') iv = [0, 5, 7]; if (q === '5') iv = [0, 7]; if (q === '7') iv = [...iv, 10]; if (q === 'M7') iv = [...iv, 11]; if (q === '6') iv = [...iv, 9]; if (q === '9') iv = [...iv, 14];
    out.push({ t, d, pcs: iv.map((x) => ((root + x) % 12 + 12) % 12), root: ((root % 12) + 12) % 12, bass: m[5] ? ((step(P, +m[5]) + acc(m[4])) % 12 + 12) % 12 : ((root % 12) + 12) % 12, name: sym }); t += d; } if (Math.abs(t - (i + 1) * P.meter) > 1e-6) out.problem ||= `chord bar ${i + 1} is ${t - i * P.meter} beats`; }); out.bars = text.split('|').length; return out;
}
// Picks the set of notes nearest to the last one, so inner voices move by small steps and never leap together.
export function voicing(pcs, tonic, lo, hi, n, prev, top) {
  const all = []; for (let m = lo; m <= hi; m++) if (pcs.includes((((m - tonic) % 12) + 12) % 12)) all.push(m); if (all.length <= n) return all; let best = null, cost = 1e9; const pick = [];
  const need = new Set(pcs.length > 3 ? pcs.filter((_, i) => i !== 2) : pcs), mid = (lo + hi) / 2;
  const go = (i) => {
    if (pick.length === n) { let c = 0; const got = new Set(pick.map((m) => (((m - tonic) % 12) + 12) % 12)); for (const p of need) if (!got.has(p)) c += n >= need.size ? 14 : 5; for (let k = 1; k < n; k++) { const g = pick[k] - pick[k - 1]; if (g < 3) c += pick[k] < 60 ? 8 : 3; if (g > 9) c += (g - 9) * 1.2; }
      if (prev && prev.length === n) { let up = 0, dn = 0; for (let k = 0; k < n; k++) { const d = pick[k] - prev[k]; c += Math.abs(d) + (Math.abs(d) > 4 ? 3 : 0); if (d > 0) up++; if (d < 0) dn++; for (let j = k + 1; j < n; j++) { const a = (prev[j] - prev[k]) % 12, b = (pick[j] - pick[k]) % 12; if (d && a === b && (a === 7 || a === 0) && pick[j] !== prev[j]) c += 7; } } if (up === n || dn === n) c += 2; } else c += Math.abs(pick.reduce((a, b) => a + b, 0) / n - mid) * 0.8;
      if (top !== undefined && pick[n - 1] > top) c += (pick[n - 1] - top) * 0.6; if (c < cost) { cost = c; best = pick.slice(); } return; }
    for (let k = i; k <= all.length - (n - pick.length); k++) { pick.push(all[k]); go(k + 1); pick.pop(); }
  }; go(0); return best;
}
const toks = (s) => s.trim().split(/\s+/);
const VEL = { X: 1, x: 0.78, o: 0.52, g: 0.34 };

// Writes out one part over one section. Each event: {t, d (beats), m (midi or drum variant), v 0..1, from (previous melody note, for slides)}
function part(P, S, p, ctx) {
  const ev = [], M = P.meter, len = S.bars * M, T = P.tonic, [cmd] = toks(p.p), rest = p.p.trim().slice(cmd.length).trim(), r = ctx.r, C = S.C, put = (t, d, m, v, x) => { if (t < len - 1e-6) ev.push({ t, d, m, v, ...x }); };
  const range = p.at || [55, 74], vo = (ch, i) => { const key = p.k; if (!ctx.vo[key]) { let prev = ctx.last?.[key]; ctx.vo[key] = C.map((c) => (prev = voicing(c.pcs, T, range[0], range[1], p.n || 3, prev))); } return ctx.vo[key][i]; };
  if (cmd === 'hold') C.forEach((c, i) => { const v = vo(c, i); v.forEach((m, k) => { const pv = i && vo(C[i - 1], i - 1)[k] === m && p.tie; if (pv) { const e = ev.findLast((q) => q.m === m && q.k === k); if (e) { e.d += c.d; return; } } put(c.t, c.d, m, (p.v || 0.7) * (k === v.length - 1 ? 1 : 0.86), { k }); }); });
  else if (cmd === 'drone') toks(rest || '1').forEach((q) => put(0, len, range[0] + ((T + step(P, +q) - range[0]) % 12 + 12) % 12, p.v || 0.7));
  else if (cmd === 'arp' || cmd === 'step') { // arp: numbers climb through the chord notes; step: numbers are scale steps above the chord's root
    const L = toks(rest), d = p.d || 0.5; for (let i = 0, t = 0; t < len - 1e-6; i++, t = i * d) { const q = L[i % L.length]; if (q === '.' || q === '-') continue; let hold = 1; while (L[(i + hold) % L.length] === '-' && hold < L.length) hold++; const c = C.findLast((x) => x.t <= t + 1e-6), acc2 = q.endsWith('!'), n = parseInt(q, 10); let m;
      if (cmd === 'arp') { const a = []; for (let k = range[0]; k <= range[1] + 24; k++) if (c.pcs.includes((((k - T) % 12) + 12) % 12)) a.push(k); m = a[Math.min(n, a.length - 1)]; } else { const scale = MODES[P.mode].map((x) => (x + T) % 12); let b = range[0] + (((c.root + T - range[0]) % 12) + 12) % 12, k = b, left = n, s = 0; const ok = (x) => { const pc = ((x % 12) + 12) % 12, ch = c.pcs.includes((((pc - T) % 12) + 12) % 12); if (ch) return true; return scale.includes(pc) && !c.pcs.some((y) => Math.abs((((y + T) % 12) - pc + 18) % 12 - 6) === 1 && !scale.includes((y + T) % 12)); }; while (left > 0 && s++ < 40) { k++; if (ok(k)) left--; } while (left < 0 && s++ < 40) { k--; if (ok(k)) left++; } m = k; }
      const beat = Math.abs(t % 1) < 1e-6; put(t, d * hold * (p.len || 1), m, (p.v || 0.62) * (acc2 ? 1.35 : t % M < 1e-6 ? 1.15 : beat ? 1 : 0.84)); } }
  else if (cmd === 'bass') { const L = toks(rest), d = p.d || 1; let last = null; for (let i = 0, t = 0; t < len - 1e-6; i++, t = i * d) { const q = L[i % L.length]; if (q === '.' || q === '-') continue; let hold = 1; while (L[(i + hold) % L.length] === '-' && hold < L.length) hold++; const ci = C.findLastIndex((x) => x.t <= t + 1e-6), c = C[ci], nx = C[(ci + 1) % C.length]; const near = (pc, ref) => { let m = range[0] + ((((pc + T - range[0]) % 12) + 12) % 12); while (ref !== null && ref !== undefined && Math.abs(m + 12 - ref) < Math.abs(m - ref) && m + 12 <= range[1]) m += 12; return m; }; const at0 = Math.abs(t - c.t) < 1e-6; let m = near(c.bass, last ?? range[0] + 5); if (q[0] === '5') { const f = c.pcs[2] ?? c.pcs[1]; m = near(f, m + 5); } else if (q[0] === '3') m = near(c.pcs[1], m + 3); else if (q[0] === '8') { m = m + 12 <= range[1] + 5 ? m + 12 : m; } else if (q[0] === 'a') { const g = near(nx.bass, m); const S2 = MODES[P.mode].map((x) => (x + T) % 12); m = g > m ? g - 1 : g + 1; while (!S2.includes(((m % 12) + 12) % 12)) m += g > m ? -1 : 1; } if (q[0] === '1') last = m; put(t, d * hold * (p.len || 0.95), m, (p.v || 0.8) * (at0 ? 1.05 : 0.9) * (q.endsWith('!') ? 1.2 : 1)); } }
  else if (cmd === 'chop') { const L = toks(rest).join(''), d = p.d || 0.5; for (let i = 0; i * d < len - 1e-6; i++) { const q = L[i % L.length]; if (!VEL[q]) continue; let hold = 1; while (L[(i + hold) % L.length] === '-' && hold < L.length) hold++; const ci = C.findLastIndex((x) => x.t <= i * d + 1e-6), v = vo(C[ci], ci), up = p.strum && i % 2; (up ? v.slice().reverse() : v).forEach((m, k) => put(i * d + (p.strum || 0) * k, d * hold * (p.len || 0.9), m, VEL[q] * (p.v || 0.8) * (up ? 0.8 : 1))); } }
  else if (cmd === 'roll') C.forEach((c, i) => { if (p.every && Math.round(c.t / M) % p.every) return; const a = []; for (let k = range[0]; k <= range[1]; k++) if (c.pcs.includes((((k - T) % 12) + 12) % 12)) a.push(k); a.forEach((m, k) => put(c.t + k * (p.d || 0.12), 2, m, (p.v || 0.6) * (0.7 + 0.3 * k / a.length))); });
  else if (cmd === 'beat') { const L = toks(rest).join(''), d = p.d || 0.5, F = p.fill && toks(p.fill).join(''); for (let i = 0; i * d < len - 1e-6; i++) { const t = i * d, last = F && t >= len - M - 1e-6, q = last ? F[Math.round((t - (len - M)) / d) % F.length] : L[i % L.length]; if (!VEL[q]) continue; const alt = p.split && p.pick !== undefined ? p.pick * p.split + Math.floor(r() * p.split) : null; put(t, d, alt ?? Math.floor(r() * 64), VEL[q] * (p.v || 0.8)); } }
  else if (cmd === 'hit') { const L = toks(rest).map(Number); for (const b of L) put(b, 4, 0, p.v || 0.8); }
  else if (cmd === 'lead' || cmd === 'counter') { const src = cmd === 'lead' ? S.M : S.K; if (src) src.forEach((n, i) => { const m = T + (p.o || 0) * 12 + n.s, pv = src[i - 1], hi = src.hi ?? (src.hi = Math.max(...src.map((q) => q.s))), lo = src.lo ?? (src.lo = Math.min(...src.map((q) => q.s))); const shape = 0.78 + 0.2 * (n.s - lo) / Math.max(1, hi - lo) + (Math.abs(n.t % M) < 1e-6 ? 0.06 : 0); if (n.g) put(n.t, 0.12, m + (MODES[P.mode].includes((((n.s + 2) % 12) + 12) % 12) ? 2 : 1), shape * 0.6); put(n.t + (n.g ? 0.1 : 0), (n.d - (n.g ? 0.1 : 0)) * (p.len || 1), m, shape * (p.v || 1), { from: pv && Math.abs(pv.t + pv.d - n.t) < 1e-6 ? T + (p.o || 0) * 12 + pv.s : null, lead: true }); }); }
  else if (cmd === 'under') { if (S.M) S.M.forEach((n) => { const c = C.findLast((x) => x.t <= n.t + 1e-6), m = T + (p.o || 0) * 12 + n.s; let k = m - 3; while (k > m - 10 && !c.pcs.includes((((k - T) % 12) + 12) % 12)) k--; put(n.t, n.d, k, (p.v || 0.7), { lead: true }); }); }
  else if (cmd === 'double') { if (S.M) S.M.forEach((n) => put(n.t, Math.min(n.d, p.len || 9), T + (p.o || 0) * 12 + n.s, p.v || 0.7)); }
  else throw new Error(`${P.id}: unknown part ${p.p}`);
  return ev;
}

export function prepare(P) { // reads the text once and checks it
  if (P.ready) return P; P.meter ||= 4; P.tonic = P.tonic ?? 60 + KEY[P.key] - (KEY[P.key] > 7 ? 12 : 0) + (P.oct || 0) * 12; P.problems = [];
  for (const [k, S] of Object.entries(P.sections)) { S.C = chords(P, S.ch); S.bars = S.C.bars; if (S.C.problem) P.problems.push(`${k}: ${S.C.problem}`); for (const [a, b] of [['m', 'M'], ['c', 'K']]) if (S[a]) { S[b] = line(P, S[a]); if (S[b].problem) P.problems.push(`${k}.${a}: ${S[b].problem}`); if (S[b].bars !== S.bars) P.problems.push(`${k}.${a}: ${S[b].bars} bars of tune over ${S.bars} bars of chords`); } }
  P.parts.forEach((p, i) => { p.k = i; }); P.ready = true; return P;
}
// One pass of a section. `mark` is the sign after the letter in the form: * tune rests, + everyone plays.
export function render(P, name, pass = 0, last = null) {
  prepare(P); const [, id, mark] = /^([A-Za-z]+)([*+]?)$/.exec(name), S = P.sections[id], ctx = { r: rng(hash(P.id + name + pass)), vo: {}, last }; const out = P.parts.map((p) => { if (p.s && !p.s.includes(id)) return []; if (mark === '*' && /^(lead|under|double|counter)/.test(p.p) && !p.always) return []; if (mark !== '+' && p.plus) return []; if (p.bare && mark !== '*') return []; return part(P, S, p, ctx); });
  const lastV = {}; for (const [k, v] of Object.entries(ctx.vo)) lastV[k] = v[v.length - 1]; return { bars: S.bars, beats: S.bars * P.meter, parts: out, last: lastV, S };
}
// Every drawn note a piece will ever need: [[instrument, midi]..]
export function needs(P) { prepare(P); const set = new Map(), ups = [0, ...(P.phases || []).map((q) => q.up || 0), ...(P.turn ? [0, 1, 2, 3].map((k) => k * P.turn) : [])]; for (const s of new Set([...P.form, ...(P.phases || []).flatMap((q) => q.form || [])])) { const R = render(P, s); R.parts.forEach((L, i) => { const p = P.parts[i]; for (const e of L) for (const u of p.drum ? [0] : ups) for (const I of [p.i, ...(p.alt || [])]) set.set(I + ':' + (e.m + u), [I, e.m + u]); }); } return [...set.values()]; }
