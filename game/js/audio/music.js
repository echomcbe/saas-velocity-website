// Plays the written music: looks a little ahead, starts every note exactly on time, opens and closes layers with the mood, and changes pieces on the beat.
import { INST, zone } from './instruments.js';
import { prepare, render, needs } from './score.js';
import { THEMES } from './themes.js';
import { BATTLES } from './battle.js';
import { clamp, lerp, smooth, db } from './dsp.js';
export const PIECES = Object.fromEntries([...THEMES, ...BATTLES].map((p) => [p.id, p]));
export const TRIM = {}; // loudness corrections in dB, measured with the test bench (tune.js)
const AHEAD = 0.4;
const keyOf = (i, m) => { const I = INST[i]; return I.drum ? `i:${i}:${((m % I.n) + I.n) % I.n}` : `i:${i}:${zone(i, m).key}`; };

class Deck {
  constructor(M, P, { at, night = 0, mood = 0.5, up = 0, alt = -1 }) {
    prepare(P); this.M = M; this.P = P; this.night = night; this.mood = mood; this.up = up; this.up0 = up; this.phase = null; this.idx = 0; this.pass = 0; this.form = P.form; this.bpm = null; this.done = false; this.start = at; this.t0 = at; this.live = new Set(); this.alt = alt; const c = (this.ctx = M.ctx);
    this.out = c.createGain(); this.out.gain.value = db(TRIM[P.id] ?? 0) * M.level; this.fade = c.createGain(); this.fade.gain.value = 1; this.out.connect(this.fade); this.fade.connect(M.mixer.bus.music); this.wet = c.createGain(); this.wet.gain.value = db(TRIM[P.id] ?? 0) * M.level; this.wetFade = c.createGain(); this.wet.connect(this.wetFade); this.wetFade.connect(M.mixer.hall);
    this.lfo = c.createOscillator(); this.lfo.frequency.value = 5.4; this.lfo.start(at);
    this.parts = P.parts.map((p) => { const g = c.createGain(), pan = c.createStereoPanner(), s = c.createGain(); g.gain.value = this.target(p); pan.pan.value = clamp(p.pan || 0, -1, 1); s.gain.value = p.rev ?? 0.3; g.connect(pan); pan.connect(this.out); pan.connect(s); s.connect(this.wet); return { p, g, pan, s, on: g.gain.value, i: 0, ev: [] }; });
    this.section();
  }
  target(p) { let g = p.g ?? 0.5; const n = this.night; if (p.t === 'd') g *= clamp(1 - n * 1.6 + 0.3); if (p.t === 'n') g *= clamp(n * 1.6 - 0.3); if (p.t) g = g < 0.02 ? 0 : g; const lo = p.min ?? 0; if (lo > 0) g *= smooth(lo - 0.1, lo + 0.08, this.mood); return g < 0.004 ? 0 : g; }
  section() { // writes out the next section
    const f = this.form, name = f[this.idx % f.length]; this.R = render(this.P, name, this.pass, this.R?.last); this.name = name; const base = this.phaseBpm || lerp(this.P.bpm, this.P.night || this.P.bpm, this.night); this.bpm = base; this.spb = 60 / base; this.len = this.R.beats * this.spb; if (this.P.turn) this.up = this.up0 + ((this.pass * f.length + this.idx) * this.P.turn) % 12 - (((this.pass * f.length + this.idx) * this.P.turn) % 12 > 6 ? 12 : 0);
    this.parts.forEach((q, i) => { q.ev = this.R.parts[i].slice().sort((a, b) => a.t - b.t); q.i = 0; });
  }
  bar() { return this.P.meter * this.spb; }
  nextBeat(t) { const b = Math.ceil((t - this.t0) / this.spb - 0.02); return this.t0 + Math.max(0, b) * this.spb; }
  nextBar(t) { const b = Math.ceil((t - this.t0) / this.bar() - 0.01); return this.t0 + Math.max(0, b) * this.bar(); }
  setPhase(n) { const F = this.P.phases?.[Math.min(n, (this.P.phases?.length || 1) - 1)]; if (!F || this.phase === F) return; const t = this.nextBar(this.ctx.currentTime + AHEAD + 0.05); this.phase = F; this.cut = { t, F }; this.mood = Math.max(this.mood, F.i ?? this.mood); return t; }
  tick(now) {
    if (this.done) return; const end = this.stopAt ?? Infinity; const cut = this.cut?.t ?? Infinity;
    for (const q of this.parts) { const w = this.target(q.p); if (Math.abs(w - q.on) > 0.002) { q.on = w; q.g.gain.setTargetAtTime(w, now, this.P.battle ? 0.35 : 1.1); } }
    for (let guard = 0; guard < 4; guard++) {
      for (const q of this.parts) while (q.i < q.ev.length) { const e = q.ev[q.i], t = this.t0 + e.t * this.spb; if (t > now + AHEAD + (q.ahead ||= 1e-9 + (INST[q.p.i].at || 0))) break; q.i++; if (t >= end - 0.005 || t >= cut - 0.005 || t < now - 0.08) continue; if (q.on > 0.003) this.note(q, e, Math.max(t, now)); }
      if (this.cut && now + AHEAD >= cut) { const F = this.cut.F; this.cut = null; this.t0 = cut; this.form = F.form; this.idx = 0; this.pass++; this.up = this.up0 + (F.up || 0); this.phaseBpm = F.bpm; this.section(); this.M.accent(cut, this); continue; }
      if (this.t0 + this.len < now + AHEAD) { this.t0 += this.len; this.idx++; if (this.idx >= this.form.length) { this.idx = 0; this.pass++; if (this.P.once) { this.done = true; this.close(this.t0 + 3 - now); return; } if (this.P.loop) this.form = this.P.loop; this.t0 += (this.P.rest || 0) * this.bar() * (this.phase ? 0 : 1); } this.section(); continue; } break;
    }
    if (this.stopAt && now > this.stopAt + (this.tail || 3)) this.close(0);
  }
  note(q, e, t) {
    const p = q.p, name = p.alt && this.alt >= 0 ? p.alt[this.alt % p.alt.length] : p.i, I = INST[name], m = I.drum ? e.m : e.m + this.up, M = this.M, v = Math.pow(clamp(e.v, 0, 1.3), 1.35); if (v < 0.02) return; if (M.voices >= M.maxVoices && !e.lead && !(I.drum && e.v > 0.7)) return;
    const s = M.bank.get(keyOf(name, m), 6); if (!s) return; const rate = I.drum ? 1 + (Math.random() - 0.5) * 0.03 : zone(name, m).rate * Math.pow(2, (Math.random() - 0.5) * 3 / 1200), c = this.ctx, src = c.createBufferSource(), g = c.createGain(); src.buffer = s.buffer; src.playbackRate.value = rate; t += I.at ? 0 : (Math.random() - 0.5) * (I.drum ? 0.004 : 0.011); t = Math.max(t, c.currentTime);
    let d = e.d * this.spb; const A = I.env.a, Rr = I.env.r; if (I.at) t = Math.max(c.currentTime, t - I.at); if (I.drum) d = s.buffer.duration;
    if (s.loop) { src.loop = true; src.loopStart = s.loop[0]; src.loopEnd = s.loop[1]; if (I.hold) d = Math.min(d, I.hold); const a = Math.min(A, d * 0.45); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + a); if (d > 1.2 && e.lead) { g.gain.linearRampToValueAtTime(v * 1.08, t + d * 0.45); g.gain.linearRampToValueAtTime(v * 0.9, t + d); } g.gain.setTargetAtTime(0, t + Math.max(a, d - (e.lead ? 0 : A * 0.25)), Rr / 2.6); src.start(t); src.stop(t + d + Rr * 2.2 + 0.05);
      if (e.lead && e.from !== null && e.from !== undefined && I.slide && Math.abs(e.from - e.m) <= 5) { src.playbackRate.setValueAtTime(rate * Math.pow(2, (e.from - e.m) * 0.6 / 12), t); src.playbackRate.exponentialRampToValueAtTime(rate, t + 0.075); }
      if (I.vib && d > 0.55) { const vg = c.createGain(), k = rate * I.vib / 1731; vg.gain.setValueAtTime(0, t); vg.gain.setValueAtTime(0, t + 0.22); vg.gain.linearRampToValueAtTime(k, t + 0.22 + Math.min(0.6, d * 0.5)); this.lfo.connect(vg); vg.connect(src.playbackRate); src.vg = vg; } }
    else { g.gain.setValueAtTime(v, t); const ring = Math.max(d, 0.12) + (I.drum ? 0 : 0.02); src.start(t); if (!I.drum && ring < s.buffer.duration / rate) { g.gain.setTargetAtTime(0, t + ring, Rr / 3); src.stop(t + ring + Rr * 1.8); } }
    src.connect(g); g.connect(q.g); M.voices++; M.notes++; this.live.add(src); src.onended = () => { M.voices--; this.live.delete(src); src.disconnect(); g.disconnect(); if (src.vg) { try { this.lfo.disconnect(src.vg); } catch (x) { /* gone */ } src.vg.disconnect(); } };
  }
  release(t, fade) { this.stopAt = t; this.tail = fade + 2.5; for (const f of [this.fade.gain, this.wetFade.gain]) { f.cancelScheduledValues(t); f.setValueAtTime(1, t); f.setTargetAtTime(0, t, fade / 3); } }
  close(wait) { if (this.closed) return; this.closed = true; this.done = true; const end = () => { for (const s of this.live) { try { s.stop(); } catch (e) { /* ended */ } } this.lfo.stop(); this.lfo.disconnect(); this.parts.forEach((q) => { q.g.disconnect(); q.pan.disconnect(); q.s.disconnect(); }); this.out.disconnect(); this.fade.disconnect(); this.wet.disconnect(); this.wetFade.disconnect(); }; if (wait > 0.05 && this.ctx.state !== 'closed') setTimeout(end, wait * 1000); else end(); }
}

export class Music {
  constructor(mixer, bank, { maxVoices = 64 } = {}) { this.mixer = mixer; this.ctx = mixer.ctx; this.bank = bank; this.maxVoices = maxVoices; this.voices = 0; this.notes = 0; this.level = 0.9; this.deck = null; this.old = []; this.over = []; this.night = 0; this.mood = 0.5; this.want = null; }
  keys(id) { const P = PIECES[id]; if (!P) return []; return (P.keys ||= [...new Set(needs(P).map(([i, m]) => keyOf(i, m)))]); }
  load(id, prio = 3) { this.bank.want(this.keys(id), prio); }
  get playing() { return this.deck && !this.deck.stopAt ? this.deck.P.id : null; }
  // fade: seconds for the old piece to leave. sync: 'beat', 'bar' or 'now'
  set(id, o = {}) { if (id && !PIECES[id]) return false; if (this.want ? this.want.id === id : this.playing === id) { if (this.want) Object.assign(this.want.o, o); return true; } this.want = { id, o, since: this.ctx.currentTime }; if (id) this.load(id, 8); return true; }
  begin(id, at, o = {}) { const d = new Deck(this, PIECES[id], { at, night: this.night, mood: o.mood ?? this.mood, up: o.up || 0, alt: o.alt ?? -1 }); if (o.phase !== undefined) { const F = d.P.phases?.[o.phase]; if (F && o.phase > 0) { d.form = F.form; d.up = d.up0 + (F.up || 0); d.phaseBpm = F.bpm; d.phase = F; d.mood = F.i; d.section(); } } return d; }
  accent(t, deck) { const g = deck?.parts?.find((q) => q.p.i === 'crash'); if (g) deck.note({ ...g, p: { i: 'crash' } }, { m: 0, d: 2, v: 1 }, t); }
  phase(n) { return this.deck?.setPhase(n); }
  once(id, o = {}) { if (!PIECES[id]) return 0; this.load(id, 9); const go = () => { if (this.bank.ready(this.keys(id)) < 0.85) return false; const d = this.begin(id, Math.max(this.ctx.currentTime + 0.03, o.at || 0), { ...o, mood: 1 }); this.over.push(d); const len = d.len; if (o.duck !== 0) this.mixer && this.deck && this.dip(o.duck ?? 0.12, len + 0.2, 2); return true; }; if (!go()) (this.later ||= []).push({ go, until: this.ctx.currentTime + 1.5 }); prepare(PIECES[id]); return Object.values(PIECES[id].sections)[0].bars * PIECES[id].meter * 60 / PIECES[id].bpm; }
  dip(to, hold, back) { const d = this.deck; if (!d) return; const t = this.ctx.currentTime; for (const f of [d.fade.gain, d.wetFade.gain]) { if (d.stopAt) return; f.cancelScheduledValues(t); f.setTargetAtTime(to, t, 0.08); f.setTargetAtTime(1, t + hold, back / 3); } } // the piece steps back while something else speaks
  update() {
    const now = this.ctx.currentTime; if (this.want) { const W = this.want, cur = this.deck && !this.deck.stopAt ? this.deck : null, ok = !W.id || this.bank.ready(this.keys(W.id)) >= (now - W.since > 5 ? 0.5 : 0.97) || now - W.since > 14; if (ok) { const s = W.o.sync || 'bar', min = now + (cur ? 0.06 : 0.12); let at = W.o.at ?? min; if (cur && s !== 'now') { at = s === 'beat' ? cur.nextBeat(min) : cur.nextBar(min); if (at - now > (s === 'beat' ? 0.9 : 4.5)) at = cur.nextBeat(min); }
      if (cur) { cur.release(at, W.o.fade ?? 2.5); this.old.push(cur); } this.deck = null; if (W.id) { const wait = W.o.gap ?? 0; this.deck = this.begin(W.id, at + wait, W.o); const f = W.o.rise ?? (PIECES[W.id].battle ? 0 : 1.2); if (f) for (const g of [this.deck.fade.gain, this.deck.wetFade.gain]) { g.setValueAtTime(0, now); g.setValueAtTime(0, at + wait); g.linearRampToValueAtTime(1, at + wait + f); } } this.want = null; } }
    if (this.later) this.later = this.later.filter((l) => now < l.until && !l.go()); if (this.deck) { this.deck.night = this.night; if (!this.deck.phase) this.deck.mood = this.mood; this.deck.tick(now); }
    for (const L of [this.old, this.over]) for (let i = L.length - 1; i >= 0; i--) { L[i].tick(now); if (L[i].closed) L.splice(i, 1); }
  }
  stop(fade = 0.5) { this.set(null, { fade, sync: 'now' }); }
  dispose() { for (const d of [this.deck, ...this.old, ...this.over]) d?.close(0); }
}
