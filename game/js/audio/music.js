// Plays the written music: looks a little ahead, starts every note exactly on time, opens and closes layers with the mood, and changes pieces on the beat.
import { INST, zone } from './instruments.js';
import { prepare, render, needs } from './score.js';
import { THEMES } from './themes.js';
import { BATTLES } from './battle.js';
import { TALES } from './tales.js';
import { SONGS } from './songs.js';
import { clamp, lerp, smooth, db } from './dsp.js';
export const PIECES = Object.fromEntries([...THEMES, ...SONGS, ...BATTLES, ...TALES].map((p) => [p.id, p]));
export const TRIM = { title: 1, city: 3, 'The Halo': -1.2, Frostmantle: 0.7, 'Stormbreak Cliffs': 1.8, 'The Old Empire': 4, Elderwood: 1.3, Duskmoor: 2.2, 'Goldgrass Plains': 2.8, Cogspire: 3.4, Bloomvale: 4.5, Mirefen: 3.3, 'Sunscar Desert': 5.7, Lanternport: 4.5, 'Coral Shallows': 2.5, 'The Deep': -0.5, Hollowdeep: -1.2, 'The Skyshards': 1.2, build: 4.5, camp: 5, sad: -1.5, tender: 1, wild1: 5.5, wild2: 5.7, wild3: 4.4, raid: 5, team: 5.5, boss: 2.5, legendary: 2.5, final1: 3, final2: 3, final3: 2.5, victory: 2.5, triumph: 1.5, evolve: 1, ringwon: 2.5, defeat: 1, inn: 3.5, whisper: 0, grass_day: 4.7, grass_night: 4.3, high_day: 3.1, high_night: 4, hot_day: 5.7, hot_night: 5, sea_day: 3.3, sea_night: 6.5, dark_day: 4.8, dark_night: 3, old_day: 3.2, old_night: 3, road: 5, stars: 5.5, ride: 4.3, fly: 4, prologue: 2, finale: 2 }; // loudness corrections in dB, measured by rendering each piece: lands near -24 LUFS, fights near -20, bosses near -18
const trimOf = (id) => TRIM[id] ?? TRIM[id.split(':')[0]] ?? 0;
const AHEAD = 0.4;
const keyOf = (i, m) => { const I = INST[i]; return I.drum ? `i:${i}:${((m % I.n) + I.n) % I.n}` : `i:${i}:${zone(i, m).key}`; };

class Deck {
  constructor(M, P, { at, night = 0, mood = 0.5, up = 0, alt = -1 }) {
    prepare(P); this.M = M; this.P = P; this.night = night; this.mood = mood; this.up = up; this.up0 = up; this.phase = null; this.idx = 0; this.pass = 0; this.form = P.form; this.bpm = null; this.done = false; this.start = at; this.t0 = at; this.live = new Set(); this.alt = alt; const c = (this.ctx = M.ctx);
    this.out = c.createGain(); this.out.gain.value = db(trimOf(P.id)) * M.level; this.fade = c.createGain(); this.fade.gain.value = 1; this.out.connect(this.fade); this.fade.connect(M.mixer.bus.music); this.wet = c.createGain(); this.wet.gain.value = db(trimOf(P.id)) * M.level; this.wetFade = c.createGain(); this.wet.connect(this.wetFade); this.wetFade.connect(M.mixer.hall);
    this.lfo = c.createOscillator(); this.lfo.frequency.value = 5.4; this.lfo.start(at);
    this.parts = P.parts.map((p) => { const g = c.createGain(), pan = c.createStereoPanner(), s = c.createGain(); g.gain.value = this.target(p); pan.pan.value = clamp(p.pan || 0, -1, 1); s.gain.value = p.rev ?? 0.3; g.connect(pan); pan.connect(this.out); pan.connect(s); s.connect(this.wet); return { p, g, pan, s, on: g.gain.value, i: 0, ev: [] }; });
    this.section();
  }
  target(p) { let g = p.g ?? 0.5; if (p.calm) return this.M.calm && !this.P.battle ? g : 0; if (this.M.calm && this.P.land) g *= p.l === 'perc' ? 0.35 : p.l === 'pad' ? 1.25 : p.l === 'arp' ? 0.85 : 1; const n = this.night; if (p.t === 'd') g *= clamp(1 - n * 1.6 + 0.3); if (p.t === 'n') g *= clamp(n * 1.6 - 0.3); if (p.t) g = g < 0.02 ? 0 : g; const lo = p.min ?? 0; if (lo > 0) g *= smooth(lo - 0.1, lo + 0.08, this.mood); return g < 0.004 ? 0 : g; }
  section() { // writes out the next section
    const f = this.form, name = f[this.idx % f.length]; this.R = render(this.P, name, this.pass, this.R?.last); this.name = name; const base = (this.phaseBpm || lerp(this.P.bpm, this.P.night || this.P.bpm, this.night)) * (this.M.calm && this.P.land ? 0.93 : 1); this.bpm = base; this.spb = 60 / base; this.rit = (this.R.S.rit || 0) / this.R.beats; this.len = this.when(this.R.beats); this.count = (this.count ?? -1) + 1; if (this.P.climb) this.up = this.up0 + this.P.climb[Math.min(this.count, this.P.climb.length - 1)];
    this.parts.forEach((q, i) => { q.ev = this.R.parts[i].slice().sort((a, b) => a.t - b.t); q.i = 0; });
  }
  when(b) { return this.spb * b * (1 + this.rit * b); } // seconds from the start of the section to a beat; an ending slows down bit by bit
  bar() { return this.P.meter * this.spb; }
  nextBeat(t, n = 1) { let b = 0; while (this.t0 + this.when(b) < t - 0.02 * this.spb) b += n; return this.t0 + this.when(b); }
  nextBar(t) { return this.nextBeat(t, this.P.meter); }
  /** A story piece has named sections that go round until the next one is asked for. Changes on the next bar, or on the next half bar when bars are long; a scene that opens with a blow comes on the next beat. Gives the seconds until then. */
  scene(name) { const F = this.P.scenes?.[name]; if (!F || this.phase === F) return 0; const min = this.ctx.currentTime + AHEAD + 0.05; let t = F.hit ? this.nextBeat(min) : this.nextBar(min); if (t - min > 2.2) { const h = this.spb * this.P.meter / 2; t = this.t0 + Math.max(0, Math.ceil((min - this.t0) / h)) * h; } this.phase = F; this.cut = { t, F }; this.mood = F.i ?? 1; this.settle(t); return t - this.ctx.currentTime; }
  settle(t) { for (const s of this.live) if (s.till > t + 0.1 && s.env) { s.env.cancelScheduledValues(t); s.env.setTargetAtTime(0, t, 0.22); s.stop(t + 1.3); s.till = t; } } // long notes let go when the harmony changes under them
  setPhase(n) { const F = this.P.phases?.[Math.min(n, (this.P.phases?.length || 1) - 1)]; if (!F || this.phase === F) return; const t = this.nextBar(this.ctx.currentTime + AHEAD + 0.05); this.phase = F; this.cut = { t, F }; this.mood = Math.max(this.mood, F.i ?? this.mood); this.settle(t); return t; }
  tick(now) {
    if (this.done) return; const end = this.stopAt ?? Infinity; const cut = this.cut?.t ?? Infinity;
    for (const q of this.parts) { const w = this.target(q.p); if (Math.abs(w - q.on) > 0.002) { q.on = w; q.g.gain.setTargetAtTime(w, now, this.P.battle ? 0.35 : 1.1); } }
    for (let guard = 0; guard < 4; guard++) {
      for (const q of this.parts) while (q.i < q.ev.length) { const e = q.ev[q.i], t = this.t0 + this.when(e.t); if (t > now + AHEAD + (q.ahead ||= 1e-9 + (INST[q.p.i].at || 0))) break; q.i++; if (t >= end - 0.005 || t >= cut - 0.005 || t < now - 0.08) continue; if (q.on > 0.003 && !(q.p.join > this.count) && (q.p.solo ?? this.count) === this.count) this.note(q, e, Math.max(t, now)); }
      if (this.cut && now + AHEAD >= cut) { const F = this.cut.F; this.cut = null; this.t0 = cut; this.form = F.form; this.idx = 0; this.pass++; this.up = this.up0 + (F.up || 0); this.phaseBpm = F.bpm; this.section(); this.M.accent(cut, this, F); continue; }
      if (this.t0 + this.len < now + AHEAD) { this.t0 += this.len; this.idx++; if (this.idx >= this.form.length) { this.idx = 0; this.pass++; if (this.P.once || this.P.song || this.phase?.once) { this.done = true; if (!this.P.once) this.M.ended(this); this.close(this.t0 + 4 - now); return; } if (this.P.loop) this.form = this.P.loop; this.t0 += (this.P.rest || 0) * this.bar() * (this.phase ? 0 : 1); } this.section(); continue; } break;
    }
    if (this.stopAt && now > this.stopAt + (this.tail || 3)) this.close(0);
  }
  note(q, e, t) {
    const p = q.p, name = p.alt && this.alt >= 0 ? p.alt[this.alt % p.alt.length] : p.i, I = INST[name], m = I.drum ? e.m : e.m + this.up, M = this.M, v = Math.pow(clamp(e.v, 0, 1.3), 1.35); if (v < 0.02) return; if (M.voices >= M.maxVoices && !e.lead && !(I.drum && e.v > 0.7)) return;
    const s = M.bank.get(keyOf(name, m), 6); if (!s) return; const rate = I.drum ? 1 + (Math.random() - 0.5) * 0.03 : zone(name, m).rate * Math.pow(2, (Math.random() - 0.5) * 3 / 1200), c = this.ctx, src = c.createBufferSource(), g = c.createGain(); src.buffer = s.buffer; src.playbackRate.value = rate; t += I.at ? 0 : (Math.random() - 0.5) * (I.drum ? 0.004 : 0.011); t = Math.max(t, c.currentTime);
    let d = e.d * this.spb * (1 + this.rit * 2 * e.t); const A = I.env.a, Rr = I.env.r; if (I.at) t = Math.max(c.currentTime, t - I.at); if (I.drum) d = s.buffer.duration;
    if (s.loop) { src.loop = true; src.loopStart = s.loop[0]; src.loopEnd = s.loop[1]; if (I.hold) d = Math.min(d, I.hold); const a = Math.min(A, d * 0.45); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + a); if (d > 1.2 && e.lead) { g.gain.linearRampToValueAtTime(v * 1.08, t + d * 0.45); g.gain.linearRampToValueAtTime(v * 0.9, t + d); } g.gain.setTargetAtTime(0, t + Math.max(a, d - (e.lead ? 0 : A * 0.25)), Rr / 2.6); src.start(t); src.stop(t + d + Rr * 2.2 + 0.05);
      if (e.lead && e.from !== null && e.from !== undefined && I.slide && Math.abs(e.from - e.m) <= 5) { src.playbackRate.setValueAtTime(rate * Math.pow(2, (e.from - e.m) * 0.6 / 12), t); src.playbackRate.exponentialRampToValueAtTime(rate, t + 0.075); }
      if (I.vib && d > 0.55) { const vg = c.createGain(), k = rate * I.vib / 1731; vg.gain.setValueAtTime(0, t); vg.gain.setValueAtTime(0, t + 0.22); vg.gain.linearRampToValueAtTime(k, t + 0.22 + Math.min(0.6, d * 0.5)); this.lfo.connect(vg); vg.connect(src.playbackRate); src.vg = vg; } }
    else { g.gain.setValueAtTime(v, t); const ring = Math.max(d, 0.12) + (I.drum ? 0 : 0.02); src.start(t); if (!I.drum && ring < s.buffer.duration / rate) { g.gain.setTargetAtTime(0, t + ring, Rr / 3); src.stop(t + ring + Rr * 1.8); } }
    src.connect(g); g.connect(q.g); M.voices++; M.notes++; src.env = g.gain; src.till = I.drum ? 0 : t + d; this.live.add(src); src.onended = () => { M.voices--; this.live.delete(src); src.disconnect(); g.disconnect(); if (src.vg) { try { this.lfo.disconnect(src.vg); } catch (x) { /* gone */ } src.vg.disconnect(); } };
  }
  release(t, fade) { this.stopAt = t; this.tail = fade + 2.5; for (const f of [this.fade.gain, this.wetFade.gain]) { f.cancelScheduledValues(t); f.setValueAtTime(1, t); f.setTargetAtTime(0, t, fade / 3); } }
  close(wait) { if (this.closed) return; this.closed = true; this.done = true; const end = () => { for (const s of this.live) { try { s.stop(); } catch (e) { /* ended */ } } this.lfo.stop(); this.lfo.disconnect(); this.parts.forEach((q) => { q.g.disconnect(); q.pan.disconnect(); q.s.disconnect(); }); this.out.disconnect(); this.fade.disconnect(); this.wet.disconnect(); this.wetFade.disconnect(); }; if (wait > 0.05 && this.ctx.state !== 'closed') setTimeout(end, wait * 1000); else end(); }
}

export class Music {
  constructor(mixer, bank, { maxVoices = 64 } = {}) { this.mixer = mixer; this.ctx = mixer.ctx; this.bank = bank; this.maxVoices = maxVoices; this.voices = 0; this.notes = 0; this.level = 0.9; this.deck = null; this.old = []; this.over = []; this.night = 0; this.mood = 0.5; this.want = null; }
  keys(id, alt = -1, up = 0) { const P = PIECES[id]; if (!P) return []; if (!P.parts.some((p) => p.alt)) alt = -1; const M = (P.keyed ||= {}), k = alt + ':' + up; if (M[k]) return M[k]; const N = this.bank.sync ? needs(P, alt) : this.bank.plan(id, alt); if (!N) return null; const L = N.map(([i, m]) => keyOf(i, INST[i].drum ? m : m + up)); let off = 0; if (P.battle) { const n = N.first, d = L.filter((_, i) => i < n && INST[N[i][0]].drum); L.unshift(...d); off = d.length; } const K = (M[k] = [...new Set(L)]); const upTo = (n) => new Set(L.slice(0, n)).size; K.first = upTo(N.first + off); if (N.marks) K.marks = N.marks.map(([s, n]) => [s, upTo(n)]); return K; } // null until the piece has been read
  load(id, prio = 3, alt = -1, up = 0) { const K = this.keys(id, alt, up); if (K) this.bank.want(K.marks ? this.part(K, null) : K, prio); else (this.asked ||= new Map()).set(id + ':' + alt + ':' + up, [id, prio, alt, up]); }
  part(K, scene) { let i = K.marks.findIndex((q) => q[0] === scene); if (i < 0) i = 0; return K.slice(i ? K.marks[i - 1][1] : 0, K.marks[Math.min(i + 1, K.marks.length - 1)][1]); } // a long story piece is drawn scene by scene: this one and the next
  ready(id, alt, up, all, scene) { const K = this.keys(id, alt, up); return K ? this.bank.ready(scene && K.marks ? this.part(K, scene) : all ? K : K.slice(0, K.first)) : 0; } // enough to begin: what the first two sections need; the rest is drawn while they play
  get playing() { return this.deck && !this.deck.stopAt && !this.deck.done ? this.deck.P.id : null; }
  // fade: seconds for the old piece to leave. sync: 'beat', 'bar' or 'now'
  set(id, o = {}) { if (id && !PIECES[id]) return false; if (this.want ? this.want.id === id : this.playing === id) { if (this.want) { Object.assign(this.want.o, o); if (id) this.load(id, 8, this.want.o.alt, this.want.o.up); } return true; } this.want = { id, o, since: this.ctx.currentTime }; if (id) this.load(id, 8, o.alt, o.up); return true; }
  begin(id, at, o = {}) { if (this.last === id) this.last = null; const d = new Deck(this, PIECES[id], { at, night: this.night, mood: o.mood ?? this.mood, up: o.up || 0, alt: o.alt ?? -1 }); if (o.phase !== undefined) { const F = d.P.phases?.[o.phase]; if (F && o.phase > 0) { d.form = F.form; d.up = d.up0 + (F.up || 0); d.phaseBpm = F.bpm; d.phase = F; d.mood = F.i; d.section(); } } const F = o.scene && d.P.scenes?.[o.scene]; if (F) { d.form = F.form; d.phaseBpm = F.bpm; d.phase = F; d.mood = F.i ?? 1; d.count = -1; d.section(); } else if (d.P.scenes) { d.phase = Object.values(d.P.scenes)[0]; d.phaseBpm = d.phase.bpm; d.form = d.phase.form; d.mood = 1; d.count = -1; d.section(); } return d; }
  accent(t, deck, F) { const L = F?.scene ? F.hit : deck.parts.some((q) => q.p.i === 'crash') ? ['crash'] : null; if (L) for (const i of L) this.stroke(deck, i, t); }
  stroke(deck, i, t, v = 1) { const q = deck.parts.find((x) => x.p.i === i) || deck.parts[0]; deck.note({ g: q.g, p: { i } }, { m: 0, d: 2, v, lead: true }, t); }
  section(id, name) { const K = this.keys(id); if (K?.marks) this.bank.want(this.part(K, name), 8); if (this.want?.id === id) { this.want.o.scene = name; return 0; } return this.playing === id ? this.deck.scene(name) : 0; }
  ended(deck) { this.last = deck.P.id; } // a song has come to its end by itself
  phase(n) { return this.deck?.setPhase(n); }
  once(id, o = {}) { if (!PIECES[id]) return 0; this.load(id, 9); const go = () => { if (this.ready(id) < 0.85) return false; const d = this.begin(id, Math.max(this.ctx.currentTime + 0.03, o.at || 0), { ...o, mood: 1 }); this.over.push(d); const len = d.len; if (o.duck !== 0) this.mixer && this.deck && this.dip(o.duck ?? 0.12, len + 0.2, 2); return true; }; if (!go()) (this.later ||= []).push({ go, until: this.ctx.currentTime + 1.5 }); prepare(PIECES[id]); return Object.values(PIECES[id].sections)[0].bars * PIECES[id].meter * 60 / PIECES[id].bpm; }
  dip(to, hold, back) { const d = this.deck; if (!d) return; const t = this.ctx.currentTime; for (const f of [d.fade.gain, d.wetFade.gain]) { if (d.stopAt) return; f.cancelScheduledValues(t); f.setTargetAtTime(to, t, 0.08); f.setTargetAtTime(1, t + hold, back / 3); } } // the piece steps back while something else speaks
  update() {
    const now = this.ctx.currentTime; if (this.asked?.size) for (const [k, q] of this.asked) if (this.keys(q[0], q[2], q[3])) { this.asked.delete(k); this.load(...q); } if (this.want) { const W = this.want, cur = this.deck && !this.deck.stopAt && !this.deck.done ? this.deck : null, ok = !W.id || this.ready(W.id, W.o.alt, W.o.up, W.o.phase > 0, W.o.scene) >= (W.o.hit && now - W.since > 0.4 ? 0.3 : now - W.since > 3 ? 0.6 : 0.97) || now - W.since > 9; if (ok) { const s = W.o.sync || 'bar', min = now + (cur ? 0.06 : 0.12); let at = W.o.at ?? min; if (cur && s !== 'now') { at = s === 'beat' ? cur.nextBeat(min) : cur.nextBar(min); if (at - now > (s === 'beat' ? 0.9 : 4.5)) at = cur.nextBeat(min); }
      if (cur) { cur.release(at, W.o.fade ?? 2.5); this.old.push(cur); } else if (this.deck && !this.deck.closed) this.old.push(this.deck); this.deck = null; if (W.id) { const wait = W.o.gap ?? 0; this.deck = this.begin(W.id, at + wait, W.o); if (W.o.hit) this.accent(at + wait, this.deck); const f = W.o.rise ?? (PIECES[W.id].battle ? 0 : 1.2); if (f) for (const g of [this.deck.fade.gain, this.deck.wetFade.gain]) { g.setValueAtTime(0, now); g.setValueAtTime(0, at + wait); g.linearRampToValueAtTime(1, at + wait + f); } } this.want = null; } }
    if (this.later) this.later = this.later.filter((l) => now < l.until && !l.go()); if (this.deck) { this.deck.night = this.night; if (!this.deck.phase) this.deck.mood = this.mood; this.deck.tick(now); }
    for (const L of [this.old, this.over]) for (let i = L.length - 1; i >= 0; i--) { L[i].tick(now); if (L[i].closed) L.splice(i, 1); }
  }
  stop(fade = 0.5) { this.set(null, { fade, sync: 'now' }); }
  dispose() { for (const d of [this.deck, ...this.old, ...this.over]) d?.close(0); }
}
