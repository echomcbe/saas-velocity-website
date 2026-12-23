// The mixing desk: five groups (music, sfx, voice, amb, ui), two echo rooms, ducking, and a safety chain so that nothing clips however much happens at once.
import { reverbIR, clamp } from './dsp.js';
export const ROOMS = { // echo of the place you stand in
  open: { low: 1.1, mid: 0.9, high: 0.5, pre: 0.02, early: 0.25, tone: 0.8, len: 1.2, seed: 11 }, forest: { low: 1.3, mid: 1.1, high: 0.35, pre: 0.025, early: 0.6, tone: 0.6, len: 1.3, seed: 12 }, cave: { low: 4.2, mid: 3.4, high: 1.1, pre: 0.03, early: 0.7, tone: 0.8, len: 3.8, seed: 13 },
  valley: { low: 2.8, mid: 2.2, high: 0.8, pre: 0.07, early: 0.3, tone: 0.7, len: 2.8, seed: 14 }, city: { low: 1.2, mid: 1.1, high: 0.7, pre: 0.012, early: 0.8, tone: 1, len: 1.2, seed: 15 }, under: { low: 2.6, mid: 1.4, high: 0.2, pre: 0.005, early: 0.4, tone: 0.2, len: 2, seed: 16 } };
const HALL = { low: 2.7, mid: 2.3, high: 1.05, pre: 0.024, rise: 0.03, early: 0.35, tone: 0.85, len: 2.8, seed: 5 };
const LEVEL = { music: 0.92, sfx: 0.95, voice: 0.95, amb: 0.6, ui: 0.6 };

export class Mixer {
  constructor(ctx, { rooms = true } = {}) {
    this.ctx = ctx; const G = (g, to) => { const n = ctx.createGain(); n.gain.value = g; if (to) n.connect(to); return n; };
    const clip = ctx.createWaveShaper(), N = 2049, c = new Float32Array(N); for (let i = 0; i < N; i++) { const x = (i / (N - 1)) * 2 - 1, a = Math.abs(x); c[i] = a < 0.8 ? x : Math.sign(x) * (0.8 + 0.17 * Math.tanh((a - 0.8) / 0.17)); } clip.curve = c; clip.connect(ctx.destination);
    const comp = (th, ratio, at, re, knee) => { const n = ctx.createDynamicsCompressor(); n.threshold.value = th; n.ratio.value = ratio; n.attack.value = at; n.release.value = re; n.knee.value = knee; const makeup = Math.pow(10, 0.6 * (th - th / ratio) / 20); return [n, makeup]; }; // the browser adds its own make-up gain; take it back out
    const [lim, lm] = comp(-7, 20, 0.002, 0.12, 2), [glue, gm] = comp(-17, 2.2, 0.012, 0.22, 12); this.limiter = lim; this.glue = glue;
    const afterLim = G(lm * 1.28, clip); lim.connect(afterLim); const afterGlue = G(gm * 1.12, lim); glue.connect(afterGlue); this.tone = ctx.createBiquadFilter(); this.tone.type = 'lowpass'; this.tone.frequency.value = 20000; this.tone.Q.value = 0.5; this.tone.connect(glue); this.master = G(1, this.tone);
    this.bus = {}; this.duckG = {}; this.vol = {}; for (const k of Object.keys(LEVEL)) { this.vol[k] = G(LEVEL[k], k === 'ui' ? glue : this.master); this.duckG[k] = G(1, this.vol[k]); this.bus[k] = this.duckG[k]; }
    this.musicTone = ctx.createBiquadFilter(); this.musicTone.type = 'lowpass'; this.musicTone.frequency.value = 20000; this.musicTone.Q.value = 0.4; this.musicTone.connect(this.duckG.music); this.bus.music = this.musicTone;
    const verb = (ir, g, to) => { const n = ctx.createConvolver(); n.normalize = false; n.buffer = this.toBuffer(ir); const o = G(g, to); n.connect(o); n.out = o; return n; };
    this.hall = verb(reverbIR(Math.min(32000, ctx.sampleRate), HALL), 0.55, this.musicTone); this.rooms = {}; this.room = null; if (rooms) { this.roomIn = G(1); this.setRoom('open', 0); }
    this.set = { volume: 1, music: 1, sfx: 1, voice: 1, amb: 1 }; this.scale = { music: 1, sfx: 1, voice: 1, amb: 1, ui: 1 };
  }
  toBuffer(s) { // convolvers want the context's own rate
    const R = this.ctx.sampleRate; if (s.sr !== R) { const k = s.sr / R, n = Math.floor(s.ch[0].length / k) - 1; s = { sr: R, ch: s.ch.map((c) => { const o = new Float32Array(n); for (let i = 0; i < n; i++) { const x = i * k, j = x | 0, f = x - j; o[i] = c[j] * (1 - f) + c[j + 1] * f; } return o; }) }; const g = Math.sqrt(k); s.ch.forEach((c) => { for (let i = 0; i < c.length; i++) c[i] *= g; }); }
    const b = this.ctx.createBuffer(s.ch.length, s.ch[0].length, R); s.ch.forEach((c, i) => b.copyToChannel(c, i)); return b;
  }
  setRoom(name, fade = 1.2) {
    if (!ROOMS[name] || this.room === name || !this.roomIn) return; const t = this.ctx.currentTime, old = this.rooms[this.room]; this.room = name;
    if (!this.rooms[name]) { const n = this.ctx.createConvolver(); n.normalize = false; n.buffer = this.toBuffer(reverbIR(Math.min(32000, this.ctx.sampleRate), ROOMS[name])); const o = this.ctx.createGain(); o.gain.value = 0; n.connect(o); o.connect(this.master); n.out = o; this.rooms[name] = n; }
    const R = this.rooms[name]; this.roomIn.connect(R); R.out.gain.cancelScheduledValues(t); R.out.gain.setTargetAtTime(0.5, t, fade / 3 + 0.001); if (old) { old.out.gain.cancelScheduledValues(t); old.out.gain.setTargetAtTime(0, t, fade / 3 + 0.001); setTimeout(() => { if (this.rooms[this.room] !== old) { try { this.roomIn.disconnect(old); } catch (e) { /* already apart */ } } }, fade * 2500 + 200); }
  }
  // Turns a group down for a moment: duck('music', 0.4, hold seconds, back in seconds)
  duck(k, to, hold = 0.1, back = 0.6, at = 0) { const g = this.duckG[k].gain, t = Math.max(at, this.ctx.currentTime); const cur = this.level?.[k] ?? 1; if ((this.until?.[k] || 0) > t + hold && to >= (this.low?.[k] ?? 1)) return; (this.until ||= {})[k] = t + hold; (this.low ||= {})[k] = to; g.cancelScheduledValues(t); g.setTargetAtTime(Math.min(cur, to), t, 0.025); g.setTargetAtTime(cur, t + hold, back / 3); }
  hold(k, level) { (this.level ||= {})[k] = level; const t = this.ctx.currentTime; if ((this.until?.[k] || 0) < t) { this.duckG[k].gain.cancelScheduledValues(t); this.duckG[k].gain.setTargetAtTime(level, t, 0.25); } } // a longer change of level, until told otherwise
  muffle(f, m = f) { const t = this.ctx.currentTime; this.tone.frequency.setTargetAtTime(clamp(f, 200, 20000), t, 0.12); this.musicTone.frequency.setTargetAtTime(clamp(m, 200, 20000), t, 0.15); }
  settings(v) { // called every frame; only acts on a change
    const s = this.set, w = { volume: v.mute ? 0 : clamp(v.volume ?? 0.8), music: clamp(v.music ?? 0.6), sfx: clamp(v.sfx ?? v.effects ?? 0.9), voice: clamp(v.voice ?? v.voices ?? v.sfx ?? 0.9), amb: clamp(v.ambience ?? v.amb ?? 0.8) }; let ch = false; for (const k in w) if (w[k] !== s[k]) { s[k] = w[k]; ch = true; } if (!ch) return; const t = this.ctx.currentTime, q = (x) => Math.pow(x, 1.5);
    this.master.gain.setTargetAtTime(q(s.volume) * 1.25, t, 0.05); this.vol.ui.gain.setTargetAtTime(LEVEL.ui * q(s.volume) * 1.25 * q(s.sfx) * 1.1, t, 0.05); this.vol.music.gain.setTargetAtTime(LEVEL.music * q(s.music) * 2.1, t, 0.05); this.vol.sfx.gain.setTargetAtTime(LEVEL.sfx * q(s.sfx) * 1.17, t, 0.05); this.vol.voice.gain.setTargetAtTime(LEVEL.voice * q(s.voice) * 1.17, t, 0.05); this.vol.amb.gain.setTargetAtTime(LEVEL.amb * q(s.amb) * 1.4, t, 0.05);
  }
}
