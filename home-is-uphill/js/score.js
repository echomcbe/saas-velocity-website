// The orchestra: plays the pieces in score-music.js with the notes in assets/score, a bar at a time, and changes from one to the next on the beat.
import { tune } from './sound.js';
import { NOTES } from './score-notes.js';
import { MOODS, STINGS, ALIAS, SONG, BUSK } from './score-music.js';
const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t;
// where each player sits, from 0 (far left) to 4 (far right), one letter for each half of a section; and how much of the hall we hear: 0 close, 1 in the room, 2 far back
const SEAT = { vln: [0, 2, 1], vla: [1, 3, 1], vc: [2, 4, 1], cb: [3, 3, 0], sol: [2, 2, 1], flt: [1, 1, 2], clr: [3, 3, 1], fid: [1, 1, 1], hrp: [1, 1, 1], gtr: [3, 3, 0], pno: [2, 2, 1], gls: [0, 4, 2], chm: [3, 3, 2], cho: [0, 4, 2], hu1: [2, 2, 0], hrn: [1, 1, 2], lbr: [3, 3, 1], trv: [0, 2, 1], trc: [2, 4, 1], spv: [1, 1, 1], spc: [3, 3, 0], piz: [2, 2, 1], bel: [3, 3, 2], bo: [2, 2, 0], bd: [2, 2, 0], tk: [2, 2, 1], tl: [3, 3, 0], th: [1, 1, 0], sh: [4, 4, 0], cy: [3, 3, 1], gg: [1, 1, 2], rl: [2, 2, 1] };
const LOUD = 2.3; // music against everything else
const PLACE = [-.85, -.44, 0, .44, .85], ROOM = [.16, .38, .62];
const SAME = { hu2: 'hu1', hu3: 'hu1', bt: 'bo', bm: 'bo', bg: 'bd', ts: 'tk', tb: 'sh', ta: 'sh', sl: 'sh', sw: 'cy', gf: 'gg' };
// how each kind of player starts and lets go of a note: rise, fall (seconds), and how far into the recording a joined-up note starts
const HAND = { vln: [.16, .2, .26], vla: [.18, .22, .26], vc: [.14, .2, .24], cb: [.09, .16, .2], sol: [.07, .13, .22], flt: [.045, .07, .24], clr: [.05, .08, .2], fid: [.03, .06, .2], gls: [.5, .5, .2], cho: [.4, .4, .1], hrn: [.06, .14, .2], lbr: [.05, .13, .2], trv: [.12, .16, .2], trc: [.12, .16, .2], rl: [.1, .2, .2] };
const BIAS = { sol: -5 }; // a double bass played high and tuned up is very nearly a cello
const PAIR = { vln: 7, vla: 6, vc: 5, cho: 5, gls: 3, trv: 8, trc: 6 };
const BIG = { thunder: [.45, 1.6], roar: [.5, 1.3], timber: [.45, 1.1], rumble: [.6, 2.2], crack: [.6, .9], hull: [.7, .4], tumble: [.6, .8], boulder: [.75, .3] };

export class Score {
  constructor(snd, see, o = {}) { this.snd = snd; this.see = see; this.base = o.base || 'assets/score/'; this.bank = {}; this.want = null; this.held = null; this.cur = null; this.x = 0; this.lit = 0; this.log = []; this.end = []; this.due = []; this.wake0 = 0; this.past = {}; this.key = { r: 2, minor: 0 }; this.step = 0; this.seed = 11; }
  rnd() { this.seed = (this.seed * 1664525 + 1013904223) >>> 0; return this.seed / 4294967296; }

  // ---- the room and the desk
  build(c) {
    this.c = c; const S = this.snd, lv = this.level(); this.low = lv < 1; this.cap = lv < 1 ? 20 : 38; this.bus = c.createGain(); this.dry = c.createGain(); this.wet = c.createGain(); this.send = c.createGain(); this.dry.gain.value = this.wet.gain.value = S.music ? LOUD : 0; this.send.gain.value = 1; { const air = c.createBiquadFilter(); air.type = 'highshelf'; air.frequency.value = 4200; air.gain.value = 3.5; this.bus.connect(air); air.connect(this.dry); this.dry.connect(S.main); } this.send.connect(this.wet); this.wet.connect(S.rev);
    this.place = PLACE.map(p => { const g = c.createGain(); if (c.createStereoPanner) { const q = c.createStereoPanner(); q.pan.value = p; g.connect(q); q.connect(this.bus); } else g.connect(this.bus); return g; }); this.room = ROOM.map(v => { const g = c.createGain(); g.gain.value = v; g.connect(this.send); return g; });
    try { S.rev.buffer = this.hall(c, lv < 1 ? 1.1 : 2.4); } catch (e) { /* keep the old one */ }
    // the last thing before the speaker: catches peaks, so thunder over a full orchestra never crackles
    { const K = c.createDynamicsCompressor(), w = c.createWaveShaper(), n = 1025, y = new Float32Array(n); K.threshold.value = -16; K.ratio.value = 3; for (let i = 0; i < n; i++) { const x = (i / (n - 1) * 2 - 1) * 2, a = Math.abs(x); y[i] = Math.sign(x) * (a < .62 ? a : .62 + .25 * Math.tanh((a - .62) / .25)); } const g = c.createGain(); g.gain.value = .5; w.curve = y; S.main.disconnect(); S.main.connect(K); K.connect(g); g.connect(w); w.connect(c.destination); this.glue = K; }
  }
  level() { try { return this.see ? this.see().level ?? 1 : 1; } catch (e) { return 1; } }
  // A hall made of thousands of fading echoes: high notes die first, the two ears hear different ones.
  hall(c, T) { const sr = c.sampleRate, n = Math.floor(sr * T), b = c.createBuffer(2, n, sr); let s = 5; const R = () => (s = (s * 1664525 + 1013904223) >>> 0) / 2147483648 - 1; for (let k = 0; k < 2; k++) { const d = b.getChannelData(k); let l1 = 0, l2 = 0, h = 0; for (let i = 0; i < n; i++) { const t = i / sr, w = R(), a = .62 * Math.exp(-t * 1.1 * 3.1 / T) + .12; l1 += (w - l1) * a; l2 += (l1 - l2) * Math.min(1, a * 1.6); h += (l2 - h) * .018; d[i] = (l2 - h) * Math.min(1, t / .028) * Math.exp(-t * 6.9 / T) * (1 - i / n); } for (let j = 0; j < 9; j++) { const i = Math.floor(sr * (.011 + j * .0083 + (R() + 1) * .003)); d[i] += (R() < 0 ? -1 : 1) * .5 * .8 ** j; } let e = 0; for (let i = 0; i < n; i++) e += d[i] * d[i]; e = 1 / Math.sqrt(e); for (let i = 0; i < n; i++) d[i] *= e * .5; } return b; }
  // Each piece gets its own set of faders, so it can fade away while the next one starts. Two for a section (one each side), one for a single player.
  fader(d, k) { k = SAME[k] || k; let f = d.f[k]; if (!f) { const [a, b, room] = SEAT[k] || [2, 2, 1]; f = d.f[k] = (a === b ? [a] : this.low ? [Math.round((a + b) / 2)] : [a, b]).map(p => { const g = this.c.createGain(); g.gain.value = d.v; g.connect(this.place[p]); g.connect(this.room[room]); return g; }); } return f; }

  // ---- the notes
  async load() {
    const get = async k => { const r = await fetch(this.base + k + '.mp3', { priority: 'low' }); if (!r.ok) throw new Error('score ' + r.status); const d = await r.arrayBuffer(); for (let i = 0; i < 400 && this.see && !this.c; i++) { let l = 1; try { l = this.see().level; } catch (e) { l = undefined; } if (l !== undefined) break; await new Promise(y => setTimeout(y, 250)); } return this.fill(k, d); }; // small machines get a lighter copy, so wait until the game knows what it runs on
    try { await get('a'); this.ready = true; } catch (e) { this.failed = true; console.warn('The music did not arrive.', e.message); return; }
    try { await get('b'); } catch (e) { console.warn('Some of the music did not arrive.', e.message); }
  }
  async fill(k, data) {
    const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, read = (c, d) => new Promise((y, n) => { const p = c.decodeAudioData(d, y, n); if (p && p.then) p.then(y, n); }); let b = null;
    try { b = await read(new O(1, 1, this.level() < 1 ? 24000 : 32000), data.slice(0)); } catch (e) { b = await read(new O(1, 1, 44100), data); }
    const d = b.getChannelData(0); let m = 0, at = 0; for (let i = 0; i < b.sampleRate * .3; i++) if (Math.abs(d[i]) > m) { m = Math.abs(d[i]); at = i; } at /= b.sampleRate;
    for (const [ins, root, a, z, g, on, l0, l1] of NOTES[k]) (this.bank[ins] = this.bank[ins] || []).push({ b, root, a: at + a, z: at + z, g, on, l0: l0 && at + l0, l1: l1 && at + l1 });
  }
  pick(ins, m) { const Z = this.bank[ins]; if (!Z) return null; m += BIAS[ins] || 0; let best = null, bd = 99; const off = (this.turn = (this.turn || 0) + 1); for (let i = 0; i < Z.length; i++) { const z = Z[(i + off) % Z.length], d = Math.abs(z.root - m); if (d < bd - .3) { bd = d; best = z; } } return best; }
  // One note: who, which key (60 is middle C), when, how long, how loud (1 is a player at full voice).
  note(d, ins, m, t, len, v, o = {}) { if (v < .004 || !this.bank[ins]) return; if (this.rec) this.rec.push({ t, ins, m, len, v, mood: d.name }); this.due.push({ d, ins, m, t, len, v, o }); this.mess = 1; }
  // Notes wait as plain numbers and only become sound a quarter of a second ahead.
  flush(until) { const Q = this.due; if (this.mess) { Q.sort((a, b) => a.t - b.t); this.mess = 0; } let i = 0; while (i < Q.length && Q[i].t < until) { const q = Q[i++]; if (q.d.v) this.sound(q.d, q.ins, q.m, q.t, q.len, q.v, q.o); } if (i) Q.splice(0, i); }
  sound(d, ins, m, t, len, v, o) {
    const c = this.c, z = this.pick(ins, m), now = c.currentTime; if (!z) return;
    const hand = HAND[ins], rate = 2 ** ((m - z.root) / 12), F = this.fader(d, ins), pair = hand && F.length > 1 && o.side === undefined; let t0 = t - z.on / rate; if (t0 < now) { if (t < now - .15) return; t0 = now; }
    this.end = this.end.filter(e => e.z > now); let busy = 0; for (const e of this.end) if (e.t <= t && e.z > t) busy++; if (busy >= this.cap && !o.key) return;
    const g = c.createGain(), G = v * z.g * (pair ? .72 : 1), p = g.gain; let stop;
    if (hand) { const a = Math.min(o.a ?? hand[0], len * .6), r = o.r ?? hand[1], t1 = t0 + Math.max(len, a + .02), hi = G, lo = G * (o.from ?? .82), end = G * (o.to ?? .86), mid = t0 + a + (t1 - t0 - a) * .4; p.value = 0; p.setValueAtTime(0, t0); p.linearRampToValueAtTime(lo, t0 + a); p.linearRampToValueAtTime(hi, mid); p.linearRampToValueAtTime(end, t1); p.setTargetAtTime(0, t1, r); stop = t1 + r * 5; }
    else { p.value = G; stop = t0 + (z.z - z.a) / rate; if (o.damp) { p.setValueAtTime(G, t0); p.setTargetAtTime(0, t + len, o.damp); stop = Math.min(stop, t + len + o.damp * 5); } }
    const list = []; for (let i = 0; i < (pair ? 2 : 1); i++) {
      const s = c.createBufferSource(), cents = pair ? (i ? 1 : -1) * PAIR[ins] / 2 : 0, r = rate * 2 ** (cents / 1200); s.buffer = z.b; if (o.scoop) { s.playbackRate.setValueAtTime(r * 2 ** (-o.scoop / 12), t0); s.playbackRate.linearRampToValueAtTime(r, t0 + .09); } else s.playbackRate.value = r;
      let at = z.a; if (z.l1) { s.loop = true; s.loopStart = z.l0; s.loopEnd = z.l1; at = z.a + (o.leg ? hand[2] : pair && i ? .12 : 0) + (pair && i ? .31 : 0); }
      s.connect(g); s.start(t0, at); s.stop(stop); list.push(s); if (pair) { if (!i) { g.connect(F[0]); } else { s.disconnect(); const h = c.createGain(); this.copy(h.gain, g.gain, t0, o, hand, len, G); s.connect(h); h.connect(F[1]); s.onended = () => h.disconnect(); } }
    }
    if (!pair) g.connect(F[(o.side || 0) % F.length]); list[0].onended = () => g.disconnect(); this.end.push({ t: t0, z: stop, d, s: list });
  }
  copy(p, q, t0, o, hand, len, G) { const a = Math.min(o.a ?? hand[0], len * .6), r = o.r ?? hand[1], t1 = t0 + Math.max(len, a + .02); p.value = 0; p.setValueAtTime(0, t0); p.linearRampToValueAtTime(G * (o.from ?? .82), t0 + a); p.linearRampToValueAtTime(G, t0 + a + (t1 - t0 - a) * .4); p.linearRampToValueAtTime(G * (o.to ?? .86), t1); p.setTargetAtTime(0, t1, r); }

  // ---- which piece, and when
  name(k) { k = ALIAS[k] || k; return MOODS[k] ? k : null; }
  // Ask for a mood by hand. It stays until another is asked for; mood(null) hands the choice back to the game.
  mood(k, o = {}) { if (o.intensity !== undefined) this.heat(o.intensity); if (!k || k === 'auto') { this.held = null; return; } const n = this.name(k); if (!n) return; this.held = { n, scene: this.snd.scene }; this.go(n, o.now, 'asked'); }
  heat(x) { this.hot = clamp(+x || 0, 0, 1); this.x = this.hot; }
  go(n, now, why = '') {
    if (now) this.rush = 1; if (this.want === n) return; this.want = n; this.why = why; this.log.push({ at: this.c ? +this.c.currentTime.toFixed(2) : 0, n, why }); if (this.log.length > 400) this.log.shift();
  }
  // A phrase now, even if the music was resting between two pieces.
  stir() { const p = this.cur; if (p && p.resting && this.c) { p.next = Math.min(p.next, this.c.currentTime + .15); } }
  begin(n, t) {
    const m = MOODS[n], d = { name: n, f: {}, v: m.vol ?? 1 }, was = this.past[n] || { pass: 0, until: 0 }; this.cur = { n, m, d, b: 0, pass: was.pass, next: t, u: 60 / m.bpm / m.beat, x: this.x, start: t };
    if (was.until > t && !m.eager) { this.cur.next = Math.max(t, Math.min(was.until, t + 90)); this.cur.resting = true; }
    this.send.gain.setTargetAtTime(m.wet ?? 1, t, .8); this.at = { t, n }; (this.marks = this.marks || []).push({ t, n }); if (this.marks.length > 400) this.marks.shift();
  }
  drop(p, t, tau) { // let a piece go
    for (const f of Object.values(p.d.f)) for (const g of f) { g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(p.d.v, t); g.gain.setTargetAtTime(0, t, tau); } this.due = this.due.filter(q => q.d !== p.d || q.t < t + tau * 2.5); for (const e of this.end) if (e.d === p.d && e.t > t + tau * 3) for (const s of e.s) try { s.stop(e.t); } catch (x) { /* already gone */ }
    if (!p.resting) this.past[p.n] = { pass: p.pass + (p.b > p.m.bars / 2 ? 1 : 0), until: p.m.gap ? t + p.m.gap[0] * (p.b > 4 ? .8 : .2) : 0 }; else this.past[p.n] = { pass: p.pass, until: p.next }; const f = Object.values(p.d.f).flat(); if (typeof setTimeout === 'function' && !this.offline) setTimeout(() => { p.d.v = 0; f.forEach(g => g.disconnect()); }, (t - this.c.currentTime + tau * 8 + 1) * 1000);
  }
  pump(H = this.low ? .9 : .6) {
    const c = this.c; if (!c || !this.ready || !this.snd.music) return; const now = c.currentTime; let p = this.cur, guard = 0;
    if (p && !p.resting && p.next < now - .25) p.next = now + .06;
    if (this.want && (!p || p.n !== this.want)) { // change on the next bar, or on the next beat if the bar is long, or this instant if something bites
      let t = now + .05, tau = .1; if (p && !this.rush && !p.resting) { const beat = p.u * p.m.beat, left = p.next - now; tau = p.m.tail ?? .7; t = left < 2.2 ? p.next : p.next - beat * Math.floor((left - .08) / beat); } this.rush = 0; if (p) this.drop(p, Math.max(t, now + .02), tau); this.begin(this.want, Math.max(t, now + .02)); p = this.cur;
    } else this.rush = 0;
    while (p && p.next < now + H && guard++ < 400) this.bar(p); this.flush(now + (this.low ? .45 : .28));
  }
  bar(p) {
    const m = p.m; p.resting = false; if (p.b >= m.bars) { p.pass++; p.b = 0; if (m.once) { p.next = 1e9; p.resting = true; this.past[p.n] = { pass: p.pass, until: 0 }; return; } if (m.gap) { p.next += m.gap[0] + (m.gap[1] - m.gap[0]) * this.rnd(); p.resting = true; return; } }
    const X = typeof this.x === 'function' ? this.x(p.next) : this.x; p.x = X > p.x ? Math.min(X, p.x + .5) : Math.max(X, p.x - .22); this.key = { r: ((2 + (m.tr || 0)) % 12 + 12) % 12, minor: m.minor ? 1 : 0 }; p.u = 60 / m.bpm / m.beat * (1 + (m.flex ? m.flex(p.b, p.pass) : 0)); const w = this.w || (this.w = new Hand(this)); p.count = (p.count || 0) + 1; w.set(p); this.beat = { t: p.next, u: p.u, m }; m.play(w, p.b, p.x); p.next += p.u * m.n; p.b++;
  }
  // A few notes over whatever is playing: scares, finds, a view.
  sting(k, a = 0) { const s = STINGS[k], c = this.c; if (!s || !c || !this.ready || !this.snd.music) return; const t = c.currentTime + .03, d = this.over = this.over && this.over.t > t - 20 ? this.over : { name: 'sting', f: {}, v: 1, t }; if (s.duck) this.duck(s.duck, s.len || 2); const w = new Hand(this); w.set({ d, m: { n: 6, beat: 3, tr: 0 }, next: t, u: s.u || .16, x: a, pass: 0, b: 0 }); s.play(w, 0, a); this.flush(t + .3); (this.marks = this.marks || []).push({ t, n: 'sting ' + k }); }
  // The fiddler on the trail. v: how near he is (nothing to 1), pan: left or right. The orchestra makes room for him.
  busk(v, pan) {
    const c = this.c; this.near = v; let k = this.bk; if (!c || !this.ready || !this.snd.music || v < .01 && !k) return; const now = c.currentTime;
    if (!k) { const g = c.createGain(), s = c.createGain(), q = c.createStereoPanner ? c.createStereoPanner() : c.createGain(); g.gain.value = 0; s.gain.value = .3; g.connect(q); q.connect(this.dry); q.connect(s); s.connect(this.send); k = this.bk = { g, q, b: 0, next: 0, t0: 0, u: 60 / 63 / 3, d: { name: 'busk', f: { fid: [g] }, v: 1 }, hand: new Hand(this) }; }
    k.g.gain.setTargetAtTime(v, now, .12); if (k.q.pan) k.q.pan.setTargetAtTime(clamp(pan, -1, 1) * .8, now, .1); if (v < .01) return; if (k.next < now - .05) k.next = now + .08;
    while (k.next < now + .7) { const n = k.b % 27, w = k.hand; k.t0 = k.next; w.set({ d: k.d, m: { n: 6, tr: 0 }, next: k.next, u: k.u, x: 0, pass: 0, b: n }); if (n < 24) { w.mel('fid', BUSK, n, .95, { up: n >= 16 ? 12 : 0, scoop: 1 }); if (n % 2 === 0 || n >= 16) w.one('fid', n % 8 === 3 || n % 8 === 7 ? 57 : 62, 0, 5.6, .26, { leg: 1, a: .12 }); } k.b++; k.next += k.u * 6; }
  }
  duck(v, s) { this.low1 = { v, t: this.c.currentTime + s }; }
  // Each hold you take plays the next note of Dad's song.
  grab() { const c = this.c; if (!c || !this.ready || !this.snd.music || !this.cur || !/climb|crown/.test(this.cur.n)) return; const n = SONG[this.step++ % SONG.length], b = this.beat, now = c.currentTime + .02, q = b.u / 2, t = b.t + Math.ceil((now - b.t) / q) * q; this.over = this.over || { name: 'sting', f: {}, v: 1, t: now }; this.over.t = now; this.note(this.over, 'hrp', n + 12, t, 2, .5, { key: 1 }); this.note(this.over, 'chm', n + 24, t, 2, .07, { key: 1 }); this.flush(now + .25); }

  // ---- watching the game, a few times a second
  watch() {
    const c = this.c, S = this.snd; if (!c || !this.see) return; const now = c.currentTime; if (now - (this.saw || -9) < .22) return; this.saw = now; let s; try { s = this.see(); } catch (e) { return; }
    const said = ['tell', 'tell2', 'line'].some(id => { const e = document.getElementById(id); return e && e.classList.contains('on'); }), l = this.low1; this.bus.gain.setTargetAtTime((said ? .66 : 1) * (l && l.t > now ? l.v : 1) * (1 - .95 * clamp((this.near || 0) * 2.4, 0, 1)), now, l && l.t > now ? .06 : .5); 
    if (this.held && (S.scene !== this.held.scene || (this.mode && s.mode !== this.mode))) this.held = null; this.mode = s.mode; if (this.held) return; const [n, x, now1, why] = this.choose(s, now); if (x !== undefined) this.x = x; if (!n) return; const C = this.cur; if (C && C.m.once && !C.resting && !now1 && AMBLE[n]) return; // let the last phrase finish
    // small changes of heart have to last a moment before the music follows
    if (n !== this.want) { if (now1 || !this.want) this.go(n, now1, why); else { if (this.maybe !== n) { this.maybe = n; this.since = now; } if (now - this.since > (CALM[n] ?? 1.2)) this.go(n, false, why); } } else this.maybe = null;
  }
  // What the game is doing says what to play: [mood, how tense, at once, why].
  choose(s, now) {
    const S = this.snd, T = s.trek, sc = S.scene, own = this.name(sc), gale = this.gale = lerp(this.gale || 0, clamp((S.storm || 0) * .7 + (S.rain || 0) * .5, 0, 1.2), .05), blow = gale > (this.want === 'storm' ? .5 : .72); if (own && !PLAIN[sc]) return [own, undefined, false, 'scene ' + sc];
    if (s.mode === 'camp') return ['camp', 0, false, 'camp screen']; if (s.mode === 'letter') return ['letter', 0, false, 'letter']; if (s.mode === 'ski') return ['ski', clamp(.45 + (s.ride ? s.ride.v || 0 : 0) / 40, 0, 1), false, 'ski'];
    if (sc === 'summit') return ['summit', 0, false, 'summit']; if (sc === 'isle') return ['evening', 0, false, 'isle'];
    if (s.mode === 'climb' && s.climb) { const C = s.climb, h = clamp(C.height() / 23, 0, 1), rest = C.s && C.s.h && C.s.h[0] === C.s.h[1] && C.lv.holds[C.s.h[0]] && C.lv.holds[C.s.h[0]].t === 'rest'; if (C.cl && C.cl.fall) { if (!this.fell) { this.fell = 1; this.sting('fall'); this.step = 0; } } else this.fell = 0; const x = rest ? 0 : .12 + .88 * h; if (blow) return ['storm', .3 + .5 * h, false, 'storm']; return [sc === 'crown' ? 'crown' : 'climb', x, false, rest ? 'resting' : 'height ' + h.toFixed(2)]; }
    if (T && (s.mode === 'walk' || s.mode === 'rest')) {
      if (T.trial && T.trial.out) return ['caught', 0, true, 'worn out'];
      const D = T.danger; if (D && !D.vine) { const st = D.st; if (st === 'run') return ['chase', .3 + .7 * clamp(1 - (D.gap - 1.2) / 8.5, 0, 1), this.want !== 'chase', 'gap']; if (st === 'caught') return ['caught', 0, true, 'caught']; if (st === 'safe') return ['escaped', 0, false, 'safe']; if (st === 'over') return [this.want === 'caught' ? 'caught' : 'escaped', 0, false, 'over']; return ['danger', st === 'intro' ? .8 : .35, st === 'intro' && this.want !== 'danger', st]; }
      if (T.tam && T.tam.hot) return ['chase', .4, this.want !== 'chase', 'bandit'];
      if (T.cave && T.hill && T.cave === T.hill.film) return ['title', 0, false, 'carried by the hill'];
      if (T.cave && T.cave === T.rapids) { const q = T.cave.ride, k = T.cave.st === 'ride' ? clamp(.3 + (100 - (q.grip ?? 100)) / 110 + (q.rough || 0) * .5, 0, 1) : .9; return ['raft', k, false, 'river']; }
      if (T.cave) { const g = sc === 'glow' || S.lake; let dug = false; try { dug = T.cave.mine.here(T.cave.w); } catch (e) { /* no mine yet */ } return [g ? 'glow' : dug ? 'mystery' : 'cave', .3, false, g ? 'lake' : dug ? 'mine' : 'cave']; }
      if (T.hill && T.hill.hot && !T.chat) return ['mystery', .12, false, 'the hill'];
      const r = T.reck; if (r && r.st && r.st !== 'off' && !(r.st === 'leave' && r.fade > .85)) return ['watched', r.close ? 1 : r.told ? .7 : r.st === 'bell' ? .1 : .35, false, 'reckoner ' + r.st]; if (T.chat) return ['talk', 0, false, 'talk'];
      const did = T.trip && T.trip.did || [], near = did.includes('howl') && !did.includes('wolf') || did.includes('sign') && !did.includes('bear'); if (!near) this.eery = 0; else { this.eery = this.eery || now; if (now - this.eery < 100) return ['danger', clamp(.15 + (now - this.eery) / 160, 0, .5), false, 'something is near']; }
      if (blow) return ['storm', clamp(gale - .4, .2, .7), false, 'storm']; if (T.sat || s.mode === 'rest') return ['camp', 0, false, 'sat down'];
      if (T.castle && T.castle.here) return ['mystery', .3, false, 'castle'];
      const seen = T.trip && T.trip.seen ? T.trip.seen.length : 0; if (this.seen !== undefined && seen > this.seen) { this.stir(); if (!/watched|danger|storm|talk/.test(this.want)) this.sting('view'); } this.seen = seen;
      const y = s.y ?? 0, d = s.day ?? 1, was = this.want; if (S.fire > .72 && d > 1.4) return ['camp', 0, false, 'fire']; if (S.night > .5 || d > 1.9) return ['night', 0, false, 'night']; if (d > 1.45) return ['evening', 0, false, 'evening']; if (S.rain > (was === 'evening' ? .25 : .5) && y < 300) return ['evening', 0, false, 'rain']; if (y > (was === 'snow' ? 285 : 300)) return ['snow', 0, false, 'snow']; if (y < (was === 'harbour' ? 16 : 9)) return ['harbour', 0, false, 'shore']; return ['walk', 0, false, 'walk'];
    }
     if (s.mode === 'film') { if (sc !== 'title') return [this.want || 'title', 0]; if (S.storm > .45 || S.rain > .7) { this.wet1 = 1; return ['sea', clamp(.5 + S.storm * .5, 0, 1), false, 'storm at sea']; } return this.wet1 ? ['letter', 0, false, 'after the storm'] : ['hum', 0, false, 'opening']; } this.wet1 = 0; return ['title', 0, false, 'title'];
  }
}
const AMBLE = { walk: 1, evening: 1, night: 1, snow: 1, harbour: 1 };
const PLAIN = { title: 1, climb: 1, crown: 1, summit: 1, ski: 1, cave: 1, glow: 1, isle: 1, chase: 1 }, CALM = { talk: 1.4, camp: 2.5, walk: 5, evening: 6, night: 6, snow: 6, harbour: 8, storm: 5, climb: .2, crown: .2, ski: 0, summit: .2, cave: .4, glow: .2, danger: 0, escaped: 0, caught: 0, letter: .3, title: .3, hum: .1, watched: .4 };

// ---- reading music written as text
const PC = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }, memo = new Map(), once = (k, f) => { let v = memo.get(k); if (!v) memo.set(k, v = f()); return v; };
const midi = s => PC[s[0]] + (s[1] === '#' ? 1 : s[1] === 'b' ? -1 : 0) + 12 * (+s.slice(-1) + 1);
// "A3:2 D4 | ^E4:6" : note, how many counts; ^ a quick note above first, ~ slide up into it, ! strong
export const line = s => once('l' + s, () => s.split('|').map(b => { let p = 0; const out = []; for (const w of b.trim().split(/\s+/)) { const m = /^([\^~!]*)(r|[A-G][#b]?\d)(?::([\d.]+))?$/.exec(w); if (!m) throw new Error('bad note ' + w); const d = +(m[3] || 1); if (m[2] !== 'r') out.push({ p, d, m: midi(m[2]), cut: m[1].includes('^'), scoop: m[1].includes('~'), hard: m[1].includes('!') }); p += d; } return out; }));
const KIND = { '': [0, 4, 7], m: [0, 3, 7], 5: [0, 7], 7: [0, 4, 10, 7], maj7: [0, 4, 11, 7], m7: [0, 3, 10, 7], sus4: [0, 5, 7], sus2: [0, 2, 7], add9: [0, 4, 2, 7], madd9: [0, 3, 2, 7], m9: [0, 3, 2, 10, 7], maj9: [0, 4, 2, 11, 7], 6: [0, 4, 9, 7], m6: [0, 3, 9, 7], dim: [0, 3, 6], '7sus4': [0, 5, 10, 7], '7b9': [0, 4, 1, 10, 7], mM7: [0, 3, 11, 7] };
export const chart = s => once('c' + s, () => s.split('|').map(b => { const L = b.trim().split(/\s+/); return L.map((w, i) => { const m = /^([A-G][#b]?)([^/]*)(?:\/([A-G][#b]?))?$/.exec(w), pc = q => (PC[q[0]] + (q[1] === '#' ? 1 : q[1] === 'b' ? 11 : 0)) % 12; if (!m || !KIND[m[2]]) throw new Error('bad chord ' + w); const r = pc(m[1]); return { p: i / L.length, d: 1 / L.length, name: w, r, bass: m[3] ? pc(m[3]) : r, t: KIND[m[2]].map(x => (x + r) % 12) }; }); }));
// Spread a row of chords over n voices so that each voice moves as little as it can.
const plain = s => once('p' + s, () => s.replace(/7sus4/g, 'sus4').replace(/(m|)(maj[79]|add9|7b9|M7|[679])(?=[\s/]|$)/g, '$1'));
export const voices = (s, n, lo, hi) => once('v' + s + n + '.' + lo + '.' + hi, () => {
  const C = chart(s).flat(); let prev = null; const mid = (lo + hi) / 2, out = C.map(ch => { const all = []; for (let k = lo; k <= hi; k++) if (ch.t.includes(k % 12)) all.push(k); let best = null, bc = 1e9; const need = ch.t.slice(1, 1 + n), go = (i, v) => { if (v.length === n) { let c = 0; const pcs = v.map(x => x % 12); for (const q of need) if (!pcs.includes(q)) c += q === ch.t[1] ? 14 : 5; c += (n - new Set(pcs).size) * 6; for (let j = 1; j < n; j++) { const g = v[j] - v[j - 1]; if (g < 2) c += 7; else if (g < 3 && v[j] < 60) c += 5; if (g < 3) c += 1.5; if (g > 9) c += (g - 9) * 1.2; } for (let j = 0; j < n; j++) { const over = (v[j] - ch.bass + 120) % 12; if (over === 11 && v[j] < 57) c += 8; if (over === 1) c += 6; for (let k = 0; k < j; k++) if ((v[j] - v[k]) % 12 === 1) c += 9; } if (prev) for (let j = 0; j < n; j++) { const m = Math.abs(v[j] - prev[j]); c += m * (j === n - 1 ? 1.15 : 1) + (m > 4 ? 3 : 0); } c += Math.abs(v.reduce((a, b) => a + b) / n - mid) * (prev ? .25 : 1.2); if (prev) for (let j = 1; j < n; j++) for (let k = 0; k < j; k++) { const a = (v[j] - v[k]) % 12, b = (prev[j] - prev[k]) % 12; if (a === b && (a === 7 || a === 0) && v[j] !== prev[j]) c += 2.5; } if (c < bc) { bc = c; best = v; } return; } for (let k = i; k < all.length; k++) go(k + 1, v.concat(all[k])); }; go(0, []); if (!best) best = Array.from({ length: n }, (_, j) => all[j % all.length]); prev = best; return best; });
  let i = 0; return chart(s).map(b => b.map(q => ({ p: q.p, d: q.d, v: out[i++] }))); });

// What a piece can ask of its players. Times are counts from the start of the bar.
class Hand {
  constructor(S) { this.S = S; }
  set(p) { this.p = p; this.d = p.d; this.t = p.next; this.u = p.u; this.n = p.m.n; this.tr = p.m.tr || 0; this.pass = p.pass; this.x = p.x; this.m = p.m; this.go = 1; return this; }
  r() { return this.S.rnd(); }
  // one note
  one(ins, m, at, len, v, o) { this.S.note(this.d, ins, m + this.tr, this.t + at * this.u + (o && o.exact ? 0 : (this.r() - .5) * .014), len * this.u, v * (.94 + this.r() * .12), o); }
  // a drum pattern: X strong, x, o softer, - hardly there
  hit(ins, s, v, o) { const L = { X: 1, x: .72, o: .46, '-': .22 }, k = s.replace(/\s/g, ''), q = this.n / k.length; for (let i = 0; i < k.length; i++) if (L[k[i]]) this.one(ins, 60 - this.tr, i * q, 1, v * L[k[i]] ** 1.15, o); }
  // a tune: bar b of the text; up: semitones; slow: 2 stretches it over twice the bars; soft: detached
  mel(ins, s, b, v, o = {}) {
    const L = line(s), k = o.slow || 1, B = Math.floor(b / k); if (b < 0 || B >= L.length) return; const h = b % k, n = this.n, hand = HAND[ins]; let last = null;
    for (const q of L[B]) { const p = q.p * k; if (Math.floor(p / n + 1e-6) !== h) continue; const at = p - h * n, len = q.d * k, m = this.tone(q.m, o) + (o.up || 0), arc = 1 + clamp((q.m - 64) * .012, -.1, .14) + (at < .01 ? .06 : 0) + (q.hard ? .25 : 0), leg = hand && !o.apart && (last !== null || (at < .01 && b > 0));
      if (q.cut) this.one(ins, m + (o.minor ? 1 : 2), at - .16 / Math.max(.6, this.u * 4), .13 / this.u, v * .7, { leg: 1, a: .01, r: .02, key: 1 });
      this.one(ins, m, at, hand ? len * (o.apart ? .6 : 1) + (o.apart ? 0 : .04 / this.u) : len, v * arc, { leg, scoop: q.scoop ? .7 : last === null && o.scoop ? .35 : 0, key: 1, from: len * this.u > .7 ? .7 : .9, to: len * this.u > .7 ? .72 : .9, a: o.a, r: o.r, damp: hand ? 0 : o.damp }); last = m; }
  }
  tone(m, o) { if (!o.minor) return m; const q = ((m % 12) + 12) % 12; return q === 6 || q === 11 || q === 1 ? m - 1 : m; }
  // Was this player already holding something in the bar before? If not, a tied note has to be started now.
  on(k) { const p = this.p, was = p.held && p.held[k] === p.count - 1; (p.held = p.held || {})[k] = p.count; return was; }
  // held chords; voices that do not move are tied over the bar line
  pad(ins, s, b, v, o = {}) {
    if (o.plain) s = plain(s); const n = o.n || 3, V = voices(s, n, o.lo || 55, o.hi || 74), L = V.length, i = ((b % L) + L) % L, max = o.tie || 4, on = this.on(ins + 'p' + n + (o.up || 0));
    V[i].forEach((c, ci) => { c.v.forEach((m, j) => { // did this voice start earlier?
      const at = (B, C) => { if (C < 0) { B--; if (B < 0 || !V[B]) return null; C = V[B].length - 1; } if (C >= V[B].length) { B++; if (B >= L) return null; C = 0; } return [B, C]; };
      let run = 0, q = at(i, ci - 1), cnt = 0; while (q && V[q[0]][q[1]].v[j] === m && cnt < 64) { run += V[q[0]][q[1]].d; cnt++; q = at(q[0], q[1] - 1); } const fresh = run % max < 1e-6 || (ci === 0 && (b % L === 0 || !on)); if (!fresh) return; let d = c.d; q = at(i, ci + 1); while (q && V[q[0]][q[1]].v[j] === m && d < max - 1e-6 && (run + d) % max > 1e-6) { d += V[q[0]][q[1]].d; q = at(q[0], q[1] + 1); } if (o.until && b + c.p + d > o.until) d = o.until - b - c.p;
      this.one(ins, m + (o.up || 0), c.p * this.n, d * this.n + .12 / this.u, v * (j === n - 1 ? 1.08 : 1), { a: o.a ?? .35, r: o.r, leg: 1, side: j, from: o.from ?? .6, to: o.to ?? .7 }); }); });
  }
  chord(s, b, at = 0) { const C = chart(s), L = C[((b % C.length) + C.length) % C.length]; let c = L[0]; for (const q of L) if (q.p * this.n <= at + 1e-6) c = q; return c; }
  ladder(c, lo) { const out = []; let m = lo; while (m % 12 !== c.bass) m++; out.push(m); for (let k = m + 5; k < 100 && out.length < 12; k++) if (c.t.includes(k % 12) && (k - out[out.length - 1] > 2 || k > 84)) out.push(k); return out; }
  // broken chords: numbers climb the chord from its bass note
  arp(ins, s, b, pat, v, o = {}) { const P = pat.trim().split(/\s+/), q = this.n / P.length; P.forEach((c, i) => { if (c === '.') return; const at = i * q, hard = c.endsWith('!'), L = this.ladder(this.chord(s, b, at), o.lo || 48); const m = L[Math.min(parseInt(c, 10), L.length - 1)] + (o.up || 0); this.one(ins, m, at, o.len || 2, v * (hard ? 1.3 : i ? .82 + .1 * this.r() : 1.08), o); }); }
  // the bass: r root, 5 fifth, 8 octave, 3 the note above that belongs to the chord
  bass(ins, s, b, pat, v, o = {}) { const P = pat.trim().split(/\s+/), q = this.n / P.length; P.forEach((c, i) => { if (c === '.' || c === '-') return; const at = i * q, h = this.chord(s, b, at); let m = o.lo || 36; while (m % 12 !== h.bass) m++; if (c === '5') { let k = m + 5; while (!(h.t.includes(k % 12) && (k % 12 === (h.r + 7) % 12 || k - m > 8))) k++; m = k; } if (c === '8') m += 12; if (c === '3') { let k = m + 2; while (!h.t.includes(k % 12)) k++; m = k; } let len = 1; while (P[i + len] === '-') len++; this.one(ins, m, at, len * q, v * (i ? .86 : 1), o); }); }
  // a held bass note, tied while the harmony stays
  hold(ins, s, b, v, o = {}) { const C = chart(s), L = C.length, i = ((b % L) + L) % L, on = this.on(ins + 'h'); C[i].forEach((c, k) => { const pr = k ? C[i][k - 1] : i ? C[i - 1][C[i - 1].length - 1] : null; let back = 0; if (pr && pr.bass === c.bass) { let j = i - (k ? 0 : 1); while (j >= 0 && C[j].length === 1 && C[j][0].bass === c.bass) { back++; j--; } if (k || (back % 4 && on)) return; } let d = c.d, j = i + 1; if (k === C[i].length - 1) while (j < L && C[j][0].bass === c.bass && C[j].length === 1 && d < 4 - (back % 4)) { d++; j++; } let m = o.lo || 36; while (m % 12 !== c.bass) m++; this.one(ins, m, c.p * this.n, d * this.n + .06 / this.u, v, { a: .2, from: .75, to: .75, leg: 1, ...o }); }); }
}

// Join it to the game's sounds: snd.mood(), snd.sting() and snd.heat() for anyone, and the old thin music only if the notes never arrive.
export function addScore(snd, see, o) {
  const S = snd.score = new Score(snd, see, o), P = k => snd[k].bind(snd), build = P('build'), tick = P('tick'), fx = P('fx'), wild = P('wild'), set = P('set'), hold = P('hold'), safe = f => (...a) => { try { return f(...a); } catch (e) { if (!S.warned) { S.warned = 1; console.error('score', e); } } };
  tune.key = n => { if (!S.cur) return n; const { r, minor } = S.key, q = ((n % 12) + 12) % 12; return n + (r + 9) % 12 - 6 - (minor && (q === 4 || q === 9 || q === 11) ? 1 : 0); };
  snd.build = c => { build(c); safe(() => S.build(c))(); if (typeof setInterval === 'function' && !S.offline) setInterval(safe(() => { if (!snd.held || !document.hidden) S.pump(); }), 90); }; snd.tick = safe(() => { if (S.failed) return tick(); S.watch(); });
  snd.fx = (k, a) => { fx(k, a); if (k === 'grab') safe(() => S.grab())(); if (BIG[k] && S.c) S.duck(...BIG[k]); }; snd.wild = (k, a) => { wild(k, a); if (BIG[k] && S.c) S.duck(...BIG[k]); }; snd.set = (k, on) => { set(k, on); if (k === 'music' && S.c) { const t = S.c.currentTime; for (const g of [S.dry, S.wet]) g.gain.setTargetAtTime(on ? LOUD : 0, t, .08); if (on && S.cur) { S.cur.d.v = 0; S.cur = null; } } };
  snd.hold = on => { hold(on); clearTimeout(S.nap); if (on && document.hidden && S.c) S.nap = setTimeout(() => { if (document.hidden) S.c.suspend().catch(() => {}); }, 500); else if (!on && S.c && S.c.state !== 'running') S.c.resume().catch(() => {}); };
  snd.mood = safe((k, q) => S.mood(k, q)); snd.sting = safe((k, a) => S.sting(k, a)); snd.heat = safe(x => S.heat(x)); snd.busk = safe((v, p) => S.busk(v, p)); if (!S.offline && !(o && o.wait)) S.load(); return S;
}
