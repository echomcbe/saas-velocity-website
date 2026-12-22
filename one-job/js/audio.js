// Music and effects, made in code. The beat speeds up with the work.
(function (root) {
  'use strict';
  const hz = n => 220 * 2 ** (n / 12);
  class Sound {
    constructor() { this.on = true; this.pace = 1; this.playing = false; this.step = 0; this.next = 0; }
    start() {
      if (!this.c) { const A = root.AudioContext || root.webkitAudioContext; if (!A) return; const c = (this.c = new A()); this.out = c.createGain(); this.out.gain.value = this.on ? 0.7 : 0; this.out.connect(c.createDynamicsCompressor()).connect(c.destination); const b = c.createBuffer(1, c.sampleRate * 0.4, c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; this.n = b; setInterval(() => this.beat(), 40); }
      if (this.c.state === 'suspended') this.c.resume().catch(() => {});
    }
    set(on) { this.on = on; if (this.c) this.out.gain.setTargetAtTime(on ? 0.7 : 0, this.c.currentTime, 0.02); }
    note(f, t, len, vol, type = 'square', to) { const c = this.c, o = c.createOscillator(), g = c.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.005); g.gain.exponentialRampToValueAtTime(0.0001, t + len); o.connect(g).connect(this.out); o.start(t); o.stop(t + len + 0.02); }
    hiss(t, len, vol, f, type = 'highpass') { const c = this.c, s = c.createBufferSource(), q = c.createBiquadFilter(), g = c.createGain(); s.buffer = this.n; q.type = type; q.frequency.value = f; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + len); s.connect(q).connect(g).connect(this.out); s.start(t); s.stop(t + len + 0.02); }
    play(on) { if (on && !this.playing && this.c) { this.next = this.c.currentTime + 0.03; this.step = 0; } this.playing = on; }
    beat() {
      const c = this.c; if (!this.playing || c.state !== 'running') return; if (this.next < c.currentTime - 0.3) this.next = c.currentTime + 0.03;
      const d = 60 / (124 * this.pace) / 4; const B = [0, 0, -5, 3];
      while (this.next < c.currentTime + 0.13) { const s = this.step % 16, t = this.next, r = B[Math.floor(this.step / 16) % 4];
        if (s % 4 === 0) this.note(140, t, 0.15, 0.6, 'sine', 45); if (s % 8 === 4) this.hiss(t, 0.09, 0.2, 1900, 'bandpass'); if (s % 2 === 0) this.hiss(t, 0.03, s % 4 ? 0.10 : 0.05, 8000);
        if ([0, 3, 6, 8, 11, 14].includes(s)) this.note(hz(r - 12 + (s === 6 ? 7 : s === 14 ? 10 : 0)), t, 0.12, 0.16, 'triangle'); if ([2, 5, 10, 13].includes(s)) this.note(hz(r + [12, 15, 19, 22][[2, 5, 10, 13].indexOf(s)]), t, 0.07, 0.045);
        this.next += d; this.step++; }
    }
    fx(k, a = 0) {
      if (!this.c || !this.on) return; const t = this.c.currentTime, N = (l, f) => l.forEach((n, i) => f(hz(n), t + i * a, i));
      if (k === 'tick') this.note(hz(24), t, 0.05, 0.16); if (k === 'no') this.note(hz(-3), t, 0.12, 0.16, 'sawtooth', hz(-7)); if (k === 'pop') this.note(300, t, 0.09, 0.3, 'sine', 760);
      if (k === 'card') { a = 0.075 / this.pace; N([12, 19, 24], (f, q) => this.note(f, q, 0.09, 0.14)); this.hiss(t, 0.05, 0.25, 1200, 'bandpass'); }
      if (k === 'win') { a = 0.06; N([12, 16, 19, 24], (f, q) => this.note(f, q, 0.12, 0.15)); }
      if (k === 'lose') { a = 0.17; N([3, 2, 1, -3], (f, q, i) => this.note(f, q, i === 3 ? 0.5 : 0.16, 0.2, 'sawtooth', f * (i === 3 ? 0.8 : 0.97))); }
      if (k === 'promo') { a = 0.09; N([12, 12, 12, 19, 16, 19, 24], (f, q) => { this.note(f, q, 0.16, 0.14); this.note(f / 2, q, 0.16, 0.12, 'triangle'); }); }
      if (k === 'stamp') { this.note(120, t, 0.25, 0.9, 'sine', 40); this.hiss(t, 0.12, 0.5, 700, 'lowpass'); }
      if (k === 'fired') { a = 0.24; N([0, -1, -2, -3, -10], (f, q, i) => this.note(f, q, i === 4 ? 0.9 : 0.24, 0.2, 'sawtooth')); }
    }
  }
  root.OneSound = Sound;
})(window);
