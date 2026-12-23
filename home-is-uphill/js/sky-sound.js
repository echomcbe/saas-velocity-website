// Sounds for fog, thunder, the earthquake and the whirlwind, added to the sounds the game already makes.
import { Sound } from './sound.js';
const R = Math.random, clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const MY = {
  // a small bell on a post. a: { p: pitch, v: how hard }
  post(t, a = {}) { const f = 760 * (a.p || 1), v = .2 * (a.v || 1); for (const [m, k, l] of [[1, 1, 1.9], [2.01, .5, 1.2], [2.74, .4, .8], [4.1, .16, .4], [5.35, .1, .22]]) this.tone(f * m, t, l, v * k, { a: .003, det: R() * 8 - 4 }); this.hiss(t, .02, v * .4, 5200); this.tone(f * 1.003, t + .17, 1.1, v * .35, { a: .004 }); },
  // lightning very near: the tear, then the slam
  zap(t) { this.hiss(t, .07, .9, 5200, 'highpass'); for (let i = 0; i < 9; i++) this.hiss(t + .02 + R() * .3, .03 + R() * .05, .5, 1800 + R() * 4200); this.hiss(t + .03, .7, .8, 1300, 'bandpass', 180); this.tone(88, t + .03, 1.3, .8, { to: 26 }); for (let i = 0; i < 7; i++) this.hiss(t + .3 + i * .33, 1.7, .5 * (1 - i * .12), 190 - i * 16, 'lowpass', 50, .06); },
  // wood fibres letting go one after another. a: how fast
  groan(t, a = 1) { for (let i = 0; i < 6; i++) this.tone(70 + R() * 60, t + i * .19 / a + R() * .06, .3, .11, { type: 'sawtooth', to: 52 + R() * 40, a: .04, lp: 420 }); for (let i = 0; i < 9; i++) this.hiss(t + R() * 1.3 / a, .02 + R() * .03, .1 + R() * .22, 900 + R() * 2600); },
  snap(t, a = 1) { this.hiss(t, .035, .6 * a, 2700, 'highpass'); this.tone(230 + R() * 80, t, .06, .4 * a, { to: 90 }); this.hiss(t + .02, .22, .28 * a, 1100, 'bandpass', 420); },
  // a whole tree arriving on the ground
  thud(t) { this.tone(58, t, 1.1, 1, { to: 24 }); this.hiss(t, .7, .8, 300, 'lowpass', 70); this.hiss(t - .002, 1.5, .34, 3000, 'bandpass', 900, .02); for (let i = 0; i < 12; i++) this.hiss(t + .02 + R() * .8, .04, .22 * R(), 1200 + R() * 2600); this.tone(46, t + .42, .7, .4, { to: 26 }); this.hiss(t + .42, .8, .2, 2400, 'bandpass', 800, .03); },
  // air pushed by something big going through branches
  whoosh(t, a = 1) { this.hiss(t, 1.5, .3 * a, 500, 'bandpass', 1900, .9); this.hiss(t + .1, 1.4, .16 * a, 3300, 'highpass', 5000, .9); },
  // a whole wood full of wings going up, and what the crows think about it
  wings(t) { for (let i = 0; i < 46; i++) { const q = t + Math.pow(R(), 1.4) * 2.6; this.hiss(q, .05, .1 * (1 - (q - t) / 3) * (.4 + R()), 900 + R() * 1500, 'bandpass', 500, .012); } },
  caw(t) { for (let j = 0; j < 2 + (R() < .5 ? 1 : 0); j++) { const q = t + j * .3; this.tone(520 + R() * 60, q, .2, .07, { type: 'sawtooth', to: 400, a: .02, lp: 1800 }); this.hiss(q, .17, .09, 1300, 'bandpass', 950, .02); } },
  herring(t) { this.hiss(t, .07, .4, 700, 'lowpass', 200); this.tone(190, t, .06, .3, { to: 80 }); this.hiss(t + .02, .09, .12, 2600); },
  shake(t) { for (let i = 0; i < 4; i++) this.hiss(t + i * .11, .09, .16, 1500 + (i % 2) * 700, 'bandpass', 2500, .03); this.hiss(t + .5, .22, .12, 800, 'bandpass', 500, .05); },
  clatter(t, a = 1) { for (let i = 0; i < 7; i++) { const q = t + i * .07 + R() * .07; this.hiss(q, .04, .24 * a * R(), 1300 + R() * 2200); this.tone(180 + R() * 240, q, .05, .13 * a, { to: 110 }); } }
};
const wild0 = Sound.prototype.wild; Sound.prototype.wild = function (k, a) { if (!(k in MY)) return wild0.call(this, k, a); if (!this.c || !this.sound || this.held) return; try { MY[k].call(this, this.c.currentTime + .008, a); } catch (e) { console.error('sound', k, e); } };
// In fog everything near is close and dull, and everything far is gone.
const air0 = Sound.prototype.air; Sound.prototype.air = function (h, near, ...a) { const d = this.damp || 0; air0.call(this, h * (1 - d * .85), near * (1 - d * .7), ...a); };
// Two sounds that go on and on: deep, the ground itself; roar, the whirlwind. v: 0 to 1, side: -1 to 1.
const bed = (S, name, list) => { const c = S.c, out = c.createGain(), pan = c.createStereoPanner(), rv = c.createGain(); out.gain.value = 0; rv.gain.value = .16; out.connect(pan).connect(S.sfx); pan.connect(rv).connect(S.rev); const b = S[name] = { out, pan, list: list.map(([type, hz, q, rate, wob]) => { const s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain(); s.buffer = S.noise; s.loop = true; s.playbackRate.value = rate; f.type = type; f.frequency.value = hz; f.Q.value = q; g.gain.value = 0; s.connect(f).connect(g).connect(out); s.start(0, R() * 3); return { s, f, g, hz, wob }; }) }; return b; };
const drive = (S, name, list, v, side, shape) => { if (!S.c || !S.noise) return; if (!S[name]) { if (v < .01) return; bed(S, name, list); } const b = S[name], t = S.c.currentTime, on = S.sound && !S.held ? v : 0; b.out.gain.setTargetAtTime(on, t, .18); b.pan.pan.setTargetAtTime(clamp(side, -1, 1) * .8, t, .12); b.list.forEach((q, i) => { const [g, f] = shape(i, t); q.g.gain.setTargetAtTime(g, t, .07); q.f.frequency.setTargetAtTime(q.hz * f, t, .07); }); if (v < .004) { if ((b.off = (b.off || 0) + 1) > 90) { b.list.forEach(q => q.s.stop()); b.out.disconnect(); b.pan.disconnect(); S[name] = null; } } else b.off = 0; };
Sound.prototype.deep = function (v, side = 0) { drive(this, 'bedDeep', [['lowpass', 70, .8, .5], ['lowpass', 160, .6, .7], ['bandpass', 420, .7, .8]], v, side, (i, t) => { const w = .7 + .3 * Math.sin(t * (9 + i * 4)) * Math.sin(t * 2.3 + i); return [[1.5, .7, .2][i] * w * (i === 2 ? v : 1), 1 + .16 * Math.sin(t * 3.1 + i)]; }); };
Sound.prototype.roar = function (v, side = 0) { drive(this, 'bedRoar', [['lowpass', 95, .7, .6], ['bandpass', 230, 1.6, .8], ['bandpass', 520, 2.2, .9], ['highpass', 2600, .3, 1]], v, side, (i, t) => { const w = .74 + .26 * Math.sin(t * [5.1, 7.3, 6.1, 11][i] + i * 2) * Math.sin(t * .9 + i); return [[1.3, .62, .3, .1 * v][i] * w, 1 + (i === 1 || i === 2 ? .22 * Math.sin(t * .7 + i) + v * .3 : .08 * Math.sin(t * 2 + i))]; }); };
