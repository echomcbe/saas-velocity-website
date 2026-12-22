// All sound is made here with Web Audio; there are no sound files.
// The tune thickens as past selves pile up: each one plays its own note in the loop.
(function (root) {
  'use strict';
  const PENTA = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22];
  const CHORDS = [0, -4, 3, -2];           // A minor, F, C, G as shifts of the bass
  const hz = n => 220 * Math.pow(2, n / 12);

  class Sound {
    constructor() {
      this.ctx = null; this.on = true; this.playing = false;
      this.voices = []; this.day = 1; this.step = 0; this.next = 0;
    }

    // Must be called from a click or key press.
    start() {
      if (!this.ctx) {
        const AC = root.AudioContext || root.webkitAudioContext;
        if (!AC) return;
        const c = (this.ctx = new AC());
        this.out = c.createGain();
        this.out.gain.value = this.on ? 0.8 : 0;
        const comp = c.createDynamicsCompressor();
        this.out.connect(comp).connect(c.destination);
        this.music = c.createGain();
        this.music.gain.value = 0;
        this.tone = c.createBiquadFilter();
        this.tone.type = 'lowpass'; this.tone.frequency.value = 9000;
        this.music.connect(this.tone).connect(this.out);
        const n = c.createBuffer(1, c.sampleRate * 0.4, c.sampleRate), d = n.getChannelData(0);
        for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
        this.noise = n;
        setInterval(() => this.schedule(), 40);
      }
      if (this.ctx.state === 'suspended') this.ctx.resume().catch(() => {});
    }

    setOn(on) { this.on = on; if (this.ctx) this.out.gain.setTargetAtTime(on ? 0.8 : 0, this.ctx.currentTime, 0.02); }

    play(on) {
      this.playing = on;
      if (!this.ctx) return;
      const t = this.ctx.currentTime;
      if (on) { this.step = 0; this.next = t + 0.05; this.tone.frequency.setTargetAtTime(9000, t, 0.05); }
      this.music.gain.setTargetAtTime(on ? 0.5 : 0, t, on ? 0.05 : 0.35);
    }

    sink() { if (this.ctx) this.tone.frequency.setTargetAtTime(260, this.ctx.currentTime, 0.12); }

    note(f, t, { type = 'sine', len = 0.2, vol = 0.2, to, bus, attack = 0.004 } = {}) {
      const c = this.ctx, o = c.createOscillator(), g = c.createGain();
      o.type = type; o.frequency.setValueAtTime(f, t);
      if (to) o.frequency.exponentialRampToValueAtTime(to, t + len);
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(vol, t + attack);
      g.gain.exponentialRampToValueAtTime(0.0001, t + len);
      o.connect(g).connect(bus || this.out);
      o.start(t); o.stop(t + len + 0.02);
    }

    hiss(t, { len = 0.05, vol = 0.1, freq = 7000, type = 'highpass', bus } = {}) {
      const c = this.ctx, s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
      s.buffer = this.noise; f.type = type; f.frequency.value = freq;
      g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
      s.connect(f).connect(g).connect(bus || this.out);
      s.start(t); s.stop(t + len + 0.02);
    }

    schedule() {
      const c = this.ctx;
      if (!this.playing || c.state !== 'running') return;
      if (this.next < c.currentTime - 0.3) this.next = c.currentTime + 0.05;
      const beat = 60 / Math.min(152, 108 + this.day * 5) / 4;
      while (this.next < c.currentTime + 0.14) {
        const s = this.step % 16, bar = Math.floor(this.step / 16) % 4, t = this.next + (s % 2 ? beat * 0.14 : 0);
        const m = this.music, root0 = CHORDS[bar];
        if (s % 8 === 0) this.note(150, t, { to: 44, len: 0.2, vol: 0.85, bus: m });
        if (s % 8 === 4) this.hiss(t, { len: 0.11, vol: 0.2, freq: 1800, type: 'bandpass', bus: m });
        if (s % 4 === 2 || (this.day > 1 && s % 2 === 1)) this.hiss(t, { len: 0.035, vol: s % 2 ? 0.05 : 0.12, bus: m });
        if ([0, 3, 6, 10, 14].includes(s)) this.note(hz(root0 - 24 + (s === 10 ? 7 : s === 14 ? 12 : 0)), t, { type: 'triangle', len: 0.22, vol: 0.55, bus: m });
        const loud = 0.3 / Math.sqrt(Math.max(3, this.voices.length));
        for (const v of this.voices) {
          if ((v.id * 5) % 16 !== s && !(v.tier === 2 && (v.id * 5 + 8) % 16 === s)) continue;
          const f = hz(PENTA[(v.id * 3) % PENTA.length] + (v.tier === 0 ? 12 : 0));
          this.note(f, t, { len: 0.3, vol: loud, bus: m });
          this.note(f * 4, t, { len: 0.07, vol: loud * 0.35, bus: m });
        }
        this.next += beat; this.step++;
      }
    }

    fx(name, a) {
      if (!this.ctx || !this.on) return;
      const t = this.ctx.currentTime;
      if (name === 'cup') { this.note(hz(12), t, { len: 0.12, vol: 0.25 }); this.note(hz(19), t + 0.06, { len: 0.2, vol: 0.25 }); }
      if (name === 'cold') this.note(hz(-2), t, { type: 'triangle', to: hz(-9), len: 0.3, vol: 0.25 });
      if (name === 'close') this.hiss(t, { len: 0.12, vol: 0.16, freq: 2600, type: 'bandpass' });
      if (name === 'miss') this.note(hz(0), t, { to: hz(-7), len: 0.1, vol: 0.1 });
      if (name === 'pop') {
        const n = PENTA[a % PENTA.length] + 12 * Math.floor(a / PENTA.length) + 7;
        this.note(hz(n), t, { type: 'square', len: 0.13, vol: 0.1 });
        this.note(hz(n + 12), t, { len: 0.25, vol: 0.22 });
        this.hiss(t, { len: 0.05, vol: 0.14, freq: 3000 });
      }
      if (name === 'big') [0, 7, 12, 15, 19].forEach((n, i) => this.note(hz(n + 12), t + i * 0.05, { type: 'triangle', len: 0.5, vol: 0.18 }));
      if (name === 'monday') {
        this.hiss(t, { len: 0.38, vol: 0.4, freq: 1400, type: 'bandpass' });
        [0, 0, 7].forEach((n, i) => this.note(hz(n + 12), t + 0.3 + i * 0.12, { type: 'square', len: 0.1, vol: 0.09 }));
      }
      if (name === 'dayoff') [12, 16, 19, 24].forEach((n, i) => this.note(hz(n), t + i * 0.08, { len: 0.4, vol: 0.2 }));
      if (name === 'dead') {
        this.note(190, t, { to: 38, len: 0.5, vol: 0.9 });
        this.hiss(t, { len: 0.3, vol: 0.5, freq: 900, type: 'lowpass' });
        [7, 6, 5, 0].forEach((n, i) => this.note(hz(n), t + 0.45 + i * 0.17, { type: 'triangle', len: i === 3 ? 0.7 : 0.16, vol: 0.22 }));
      }
    }
  }
  root.DejaSound = Sound;
})(window);
