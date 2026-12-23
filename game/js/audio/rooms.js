// The echoes of places, worked out in code: how long low, middle and high sounds stay, and how the first reflections come back.
import { reverbIR } from './dsp.js';
export const ROOMS = { // echo of the place you stand in
  open: { low: 1.1, mid: 0.9, high: 0.5, pre: 0.02, early: 0.25, tone: 0.8, len: 1.2, seed: 11 }, forest: { low: 1.3, mid: 1.1, high: 0.35, pre: 0.025, early: 0.6, tone: 0.6, len: 1.3, seed: 12 }, cave: { low: 4.2, mid: 3.4, high: 1.1, pre: 0.03, early: 0.7, tone: 0.8, len: 3.8, seed: 13 },
  valley: { low: 2.8, mid: 2.2, high: 0.8, pre: 0.07, early: 0.3, tone: 0.7, len: 2.8, seed: 14 }, city: { low: 1.2, mid: 1.1, high: 0.7, pre: 0.012, early: 0.8, tone: 1, len: 1.2, seed: 15 }, under: { low: 2.6, mid: 1.4, high: 0.2, pre: 0.005, early: 0.4, tone: 0.2, len: 2, seed: 16 },
  hall: { low: 2.7, mid: 2.3, high: 1.05, pre: 0.024, rise: 0.03, early: 0.35, tone: 0.85, len: 2.8, seed: 5 } }; // the hall is for the music
export function roomEcho(name, R) { // echo filters want the rate of the sound card, so it is worked out at 32 kHz and stretched to fit
  const s = reverbIR(Math.min(32000, R), ROOMS[name]); if (s.sr === R) return s; const k = s.sr / R, n = Math.floor(s.ch[0].length / k) - 1, g = Math.sqrt(k); return { sr: R, ch: s.ch.map((c) => { const o = new Float32Array(n); for (let i = 0; i < n; i++) { const x = i * k, j = x | 0, f = x - j; o[i] = (c[j] * (1 - f) + c[j + 1] * f) * g; } return o; }) };
}
