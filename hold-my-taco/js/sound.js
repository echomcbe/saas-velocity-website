// Music and effects, made in code.
const hz = n => 261.63 * 2 ** (n / 12), PENTA = [0, 2, 4, 7, 9];
export class Sound {
  constructor() { this.on = true; this.held = 0; this.tune = false; this.wild = false; this.step = 0; this.next = 0; }
  wake() {
    if (!this.c) { const A = window.AudioContext || window.webkitAudioContext; if (!A) return; try { const c = this.c = new A(); this.out = c.createGain(); this.out.gain.value = this.level; const z = c.createDynamicsCompressor(); this.out.connect(z); z.connect(c.destination); const b = this.noise = c.createBuffer(1, c.sampleRate, c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; const r = c.createBufferSource(); r.buffer = b; r.loop = true; this.rf = c.createBiquadFilter(); this.rf.type = 'lowpass'; this.rf.frequency.value = 300; this.rg = c.createGain(); this.rg.gain.value = 0; r.connect(this.rf); this.rf.connect(this.rg); this.rg.connect(this.out); r.start(); setInterval(() => this.beat(), 45); } catch (e) { this.c = null; return; } }
    if (this.c.state !== 'running') this.c.resume().catch(() => {});
  }
  get level() { return this.on && !this.held ? .75 : 0; }
  apply() { if (this.c) this.out.gain.setTargetAtTime(this.level, this.c.currentTime, .03); }
  set(on) { this.on = on; this.apply(); }
  hold(on) { this.held = Math.max(0, this.held + (on ? 1 : -1)); this.apply(); }        // silence during an ad or a pause
  roll(v, size) { if (!this.c) return; const t = this.c.currentTime; this.rg.gain.setTargetAtTime(v * .06, t, .08); this.rf.frequency.setTargetAtTime(700 / (1 + size * .45) + 110 + v * 160, t, .1); }
  note(f, t, len, vol, type = 'triangle', to) { const c = this.c, o = c.createOscillator(), g = c.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + .006); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g); g.connect(this.out); o.start(t); o.stop(t + len + .03); }
  hiss(t, len, vol, f, type = 'highpass', to) { const c = this.c, s = c.createBufferSource(), q = c.createBiquadFilter(), g = c.createGain(); s.buffer = this.noise; q.type = type; q.frequency.setValueAtTime(f, t); if (to) q.frequency.exponentialRampToValueAtTime(to, t + len); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + len); s.connect(q); q.connect(g); g.connect(this.out); s.start(t, Math.random() * .4); s.stop(t + len + .03); }
  play(on) { if (on && !this.tune && this.c) { this.next = this.c.currentTime + .05; this.step = 0; } this.tune = on; }
  beat() {
    const c = this.c; if (!this.tune || !c || c.state !== 'running' || this.held) return; if (this.next < c.currentTime - .3) this.next = c.currentTime + .03;
    const d = 60 / (this.wild ? 168 : 132) / 4, roots = [0, 9, 5, 7], up = this.wild ? 2 : 0;
    while (this.next < c.currentTime + .15) { const n = this.step, s = n % 16, t = this.next, r = roots[Math.floor(n / 16) % 4] - 12 + up;
      if (s % 8 === 0) this.note(hz(r - 12), t, .26, .26); if (s % 8 === 4) this.note(hz(r - 5), t, .2, .18); if (s % 4 === 2) for (const k of [0, r === -3 + up ? 3 : 4, 7]) this.note(hz(r + k + 12), t, .1, .045, 'square');
      if (s % 2 === 0) this.hiss(t, .035, s % 4 === 0 ? .05 : .09, 7600); if (s === 4 || s === 12) this.hiss(t, .09, .1, 2200, 'bandpass'); if (this.wild && s % 4 === 0) this.note(130, t, .13, .4, 'sine', 45);
      const m = [7, , 4, , 7, 9, , 12, , 9, 7, , 4, , 2, , 0, , 4, 7, , 4, , 9, , 7, , 12, 9, , 7, ][n % 32]; if (m !== undefined && Math.floor(n / 32) % 4 !== 3) this.note(hz(m + 12 + up), t, .16, .07, 'triangle');
      this.next += d; this.step++; }
  }
  fx(k, a = 0) {
    if (!this.c || !this.on || this.held) return; const t = this.c.currentTime, run = (l, gap, f) => l.forEach((n, i) => f(hz(n), t + i * gap, i));
    if (k === 'catch') { const i = Math.min(a - 1, 19), n = PENTA[i % 5] + 12 * Math.floor(i / 5); this.note(hz(n), t, .13, .19, 'triangle'); this.note(hz(n) * .5, t, .07, .15, 'sine', hz(n)); this.hiss(t, .03, .08, 4000); }
    if (k === 'star') run([12, 16, 19, 24, 28], .05, (f, q) => this.note(f, q, .22, .13, 'square'));
    if (k === 'coin') { this.note(hz(23), t, .06, .08, 'square'); this.note(hz(28), t + .05, .16, .08, 'square'); }
    if (k === 'yuck') { this.note(180, t, .3, .5, 'sawtooth', 70); this.note(120, t, .25, .6, 'sine', 45); }
    if (k === 'fuse') for (let i = 0; i < 12; i++) this.hiss(t + i * .17, .06, .1 + i * .01, 5200 + i * 220, 'bandpass');
    if (k === 'boom') { this.note(140, t, .6, .95, 'sine', 30); this.hiss(t, .6, .7, 1700, 'lowpass', 140); }
    if (k === 'sauce') { this.note(300, t, .3, .3, 'sine', 90); this.note(200, t + .1, .3, .3, 'sine', 420); }
    if (k === 'fold') this.hiss(t, .13, .07, 500, 'bandpass', 1500);
    if (k === 'drop') this.hiss(t, .16, .08, 1500, 'bandpass', 420);
    if (k === 'plop') this.note(210 + a * 60, t, .07, .08, 'sine', 110);
    if (k === 'shed') { this.note(620, t, .3, .1, 'triangle', 190); }
    if (k === 'close') { this.note(hz(0), t, .5, .2, 'triangle', hz(19)); this.hiss(t, .5, .12, 700, 'bandpass', 3000); }
    if (k === 'open') this.note(110, t, .5, .32, 'sawtooth', 240);
    if (k === 'chomp') { this.note(160, t, .22, .9, 'sine', 45); this.hiss(t, .16, .6, 2600, 'bandpass', 700); this.hiss(t + .07, .1, .35, 4200); }
    if (k === 'munch') { this.hiss(t, .1, .34, 1900 + Math.random() * 900, 'bandpass', 700); this.note(130, t, .09, .3, 'sine', 70); }
    if (k === 'burp') { const c = this.c, o = c.createOscillator(), l = c.createOscillator(), lg = c.createGain(), g = c.createGain(), q = c.createBiquadFilter(); o.type = 'sawtooth'; o.frequency.setValueAtTime(74, t); o.frequency.linearRampToValueAtTime(112, t + .22); o.frequency.linearRampToValueAtTime(58, t + .72); l.frequency.setValueAtTime(29, t); l.type = 'square'; lg.gain.value = 17; l.connect(lg); lg.connect(o.frequency); q.type = 'lowpass'; q.frequency.setValueAtTime(420, t); q.frequency.linearRampToValueAtTime(1100, t + .25); q.frequency.linearRampToValueAtTime(260, t + .7); q.Q.value = 5; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.55, t + .05); g.gain.setValueAtTime(.55, t + .5); g.gain.exponentialRampToValueAtTime(.0001, t + .75); o.connect(q); q.connect(g); g.connect(this.out); o.start(t); l.start(t); o.stop(t + .8); l.stop(t + .8); }
    if (k === 'hmm') { this.note(150, t, .32, .4, 'triangle', 175); this.note(170, t + .34, .5, .4, 'triangle', 105); }
    if (k === 'ruin') { this.hiss(t, .7, .5, 1600, 'lowpass', 160); this.note(200, t, .5, .5, 'sine', 40); run([7, 6, 5, 0], .16, (f, q) => this.note(f / 2, q + .2, .2, .13, 'sawtooth')); }
    if (k === 'win') run([0, 4, 7, 12, 7, 12, 16], .1, (f, q, i) => { this.note(f, q, i === 6 ? .6 : .16, .16, 'square'); this.note(f / 2, q, .2, .16); });
    if (k === 'tap') this.note(hz(16), t, .05, .13, 'triangle');
    if (k === 'buy') run([12, 16, 19, 24], .05, (f, q) => this.note(f, q, .14, .13, 'square'));
    if (k === 'nope') run([3, 0], .09, (f, q) => this.note(f / 2, q, .1, .14, 'sawtooth'));
    if (k === 'tick') this.note(hz(19), t, .03, .05, 'square');
  }
}
