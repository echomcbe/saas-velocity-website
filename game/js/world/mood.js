// The mood of a place and an hour: what LOOK[*].air says about a land, what the time of day adds, and how both reach the shaders and the final picture.
import * as THREE from 'three';
import { clamp, lerp, smooth } from '../util.js';
import { LOOK } from './regions.js';
import { G } from './gfx.js';

/** A hue without its brightness: multiplying with it changes the colour, not the light. */
const even = (h) => { const c = new THREE.Color(h); return c.multiplyScalar(1 / (c.r * 0.3 + c.g * 0.59 + c.b * 0.11)); };
export const airOf = (o) => ({ fog: o.fog, low: o.low, cover: o.cover, sat: o.sat, tint: new THREE.Color(o.tint), sun: new THREE.Color(o.sun), amb: new THREE.Color(o.amb), gain: new THREE.Color(o.gain).convertLinearToSRGB(), sky: new THREE.Color(o.sky || '#ffffff'), dusk: even(o.dusk || '#ffa050'), night: even(o.night || '#b0b8ff'), shade: new THREE.Color(o.shade || '#2a3560').convertLinearToSRGB(), ground: new THREE.Color(o.ground || '#6b6a55'), mistH: o.mist?.[0] ?? 14, mist: o.mist?.[1] ?? 0, mistW: o.mist?.[2] ?? 6, dust: o.dust ?? 1, curve: o.curve ?? 0.2, cloud: new THREE.Color(o.cloud?.[0] || '#ffffff'), puff: o.cloud?.[1] ?? 0.3, tall: o.cloud?.[2] ?? 560, wisp: o.cloud?.[3] ?? 0.4, foot: o.cloud?.[4] ?? 720 });
export const NUM = ['fog', 'low', 'cover', 'sat', 'mistH', 'mist', 'mistW', 'dust', 'curve', 'puff', 'tall', 'wisp', 'foot'], COL = ['cloud', 'tint', 'sun', 'amb', 'gain', 'sky', 'dusk', 'night', 'shade', 'ground'], AIR0 = () => ({ ...Object.fromEntries(NUM.map((k) => [k, 0])), ...Object.fromEntries(COL.map((k) => [k, new THREE.Color(0, 0, 0)])) });
export const AIR = Object.fromEntries(Object.entries(LOOK).map(([k, l]) => [k, airOf({ ...l.air, ground: '#' + new THREE.Color(l.a[0]).lerp(new THREE.Color(l.b[0]), 0.4).getHexString() })])), CAVEAIR = airOf({ fog: 5, low: 2.2, tint: '#8f86c0', sun: '#ffffff', amb: '#e6e2ff', cover: 0.4, sat: 1.1, gain: '#faf8ff' });
// The mood of the hours: hour, contrast added, colour strength, tint of the bright parts (r g b), mist in the valleys, beams of light. Everything between is blended.
const HOURS = [[0, -0.03, 1.0, 0.95, 1.0, 1.07, 0.8, 0.5], [4.8, -0.03, 1.02, 0.96, 1.0, 1.06, 1.3, 0.6], [6.4, 0, 1.05, 1.06, 0.985, 0.92, 1.7, 1.7], [9, 0.01, 1.03, 1.03, 1.0, 0.955, 0.8, 1.25], [12.5, 0.03, 1.0, 1.005, 1.0, 0.985, 0.15, 0.7], [16.2, 0.02, 1.02, 1.03, 1.0, 0.95, 0.2, 1.1], [17.9, 0.05, 1.08, 1.075, 0.985, 0.885, 0.22, 1.9], [18.5, 0.05, 1.08, 1.075, 0.975, 0.90, 0.28, 1.7], [19.5, 0, 1.04, 1.0, 0.98, 1.03, 0.8, 0.9], [21, -0.03, 1.0, 0.95, 1.0, 1.07, 0.9, 0.5], [24, -0.03, 1.0, 0.95, 1.0, 1.07, 0.8, 0.5]], mood = new Float32Array(7);
export const moodAt = (h) => { let i = 0; while (i < HOURS.length - 2 && h > HOURS[i + 1][0]) i++; const A = HOURS[i], B = HOURS[i + 1], t = smooth(0, 1, (h - A[0]) / (B[0] - A[0])); for (let k = 0; k < 7; k++) mood[k] = lerp(A[k + 1], B[k + 1], t); return mood; };
/** Haze in the air: light beams, valley mist, and how wide the glow spreads in it. A = air of the land, w = weather. */
export const mist = (A, w, M) => { const wet = clamp(w.fog - 1, 0, 3); G.uFog.value.w = 0.055 * A.dust * M[6] * (1 - 0.6 * w.dark) * (1 + 0.5 * wet) * (1 + (w.beam || 0)); G.uMist.value.set(A.mistH, 0.0042 * (A.mist * (M[5] + wet * 0.8) + (w.vale || 0) * 0.8) * (1 - A.cave), A.mistW, clamp(wet * 0.5 + A.mist * M[5] * 0.22, 0, 1.6)); };
/** Colours of the finished picture. o = dials of post.js. */
export const grade = (o, A, dark, M) => {
  const n = G.uNight.value * 0.6, low = smooth(0.40, 0.10, G.uTrueSun.value.y) * (1 - G.uNight.value), k = 0.50 * (1 - 0.3 * A.cave) * (1 - 0.45 * low), d = dark * 0.7; o.uSat.value = lerp(1.06, 1, dark) * A.sat * M[1]; o.uGain.value.copy(A.gain); o.uCurve.value = clamp(A.curve + M[0], 0, 0.5);
  o.uMoon.value = G.uNight.value * 0.62 * (1 - A.cave); o.uMoonT.value.set(0.80 * (0.5 + 0.5 * A.night.r), 0.98 * (0.5 + 0.5 * A.night.g), 1.24 * (0.5 + 0.5 * A.night.b)); o.uHighT.value.set(lerp(M[2], 1, d), lerp(M[3], 1, d), lerp(M[4], 1, d)); o.uShadeT.value.set(lerp(A.shade.r, 0.09, n) * k, lerp(A.shade.g, 0.24, n) * k, lerp(A.shade.b, 0.56, n) * k);
};
