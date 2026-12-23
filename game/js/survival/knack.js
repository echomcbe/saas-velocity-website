// The one timing game behind all handwork: a ring closes onto a smaller ring, press when they meet. Used for chopping, mining, pulling, picking, landing a fish and cooking.
import { clamp } from '../util.js';
import { Gauge } from './marks.js';
export class Knack {
  constructor(S) { this.S = S; this.g = S.g; this.gauge = new Gauge(S.g, 0); this.on = false; }
  /** o {at, beats, time (or function(i)), window, gap, size, color, free: true = nothing is lost by not pressing, onBeat(quality 0..2, i), move(i) -> new place}. Resolves to the list of qualities, or null when stopped. */
  run(o) { this.stop(); return new Promise((res) => { this.o = { beats: 1, time: 1.1, window: 0.075, gap: 0.16, size: 0.16, color: '#ffd36b', ...o }; this.res = res; this.i = 0; this.got = []; this.on = true; this.next(); }); }
  next() { const o = this.o; if (o.move) { const q = o.move(this.i); if (q) o.at = q; } this.t = 0; this.wait = this.i ? o.gap : 0.12; this.T = typeof o.time === 'function' ? o.time(this.i) : o.time; this.gauge.show(o.at, o.size, o.color); const u = this.gauge.u; u.uK.value = 1.06; u.uW.value = o.window; u.uGood.value = 0; this.flash = 0; }
  stop() { if (!this.on) return; this.on = false; this.gauge.hide(); const r = this.res; this.res = null; r?.(null); }
  score(q) { this.got.push(q); const u = this.gauge.u; if (q > 0) { u.uHit.value = 0.01; this.flash = 1; u.uGood.value = q > 1 ? 1 : 0.4; } this.o.onBeat?.(q, this.i); if (!this.on) return; this.i++; if (this.i >= this.o.beats) { this.on = false; this.gauge.hide(); const r = this.res; this.res = null; r?.(this.got); } else this.next(); }
  update(dt) {
    const u = this.gauge.u; if (this.flash > 0) { this.flash -= dt * 3.4; u.uHit.value = clamp(1 - this.flash, 0.01, 1); if (this.flash <= 0) u.uHit.value = 0; } this.gauge.update(dt); if (!this.on) return; if (this.o.at !== this.gauge.at) this.gauge.at.copy(this.o.at); if ((this.wait -= dt) > 0) { u.uK.value = 1.06; return; } this.t += dt; const T = u.uT.value, k = 1.04 - (1.04 - T) * (this.t / this.T); u.uK.value = k; const I = this.g.input, hit = this.S.pressed('interact') || this.S.pressed('attack') || I.pressed?.has?.('jump');
    if (hit && this.t > 0.08) { const e = Math.abs(k - T), w = this.o.window * (this.g.settings?.v?.easy ? 1.5 : 1); this.score(e < w * 0.62 ? 2 : e < w * 1.55 ? 1 : 0); } else if (k < T - this.o.window * 2.1) this.score(this.o.free ? -1 : 0);
  }
  dispose() { this.gauge.dispose(); }
}
