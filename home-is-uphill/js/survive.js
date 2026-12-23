// Hunger, cold, and what keeps them away. Only rules, no drawing, so it can be tested on its own.
import { WARDROBE, NONE } from './wardrobe.js';
import W from './words-camps.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const dark = day => clamp((day - 1.15) / .8, 0, 1);
// Degrees outside: colder with every metre up, at night, in rain or snow and in the wind.
export const degrees = (y, day, A) => 14 - Math.max(0, y) * .042 - dark(day) * 8 - 2.5 * clamp(1 - day / .22, 0, 1) - A.rain * 3 - A.wind * 4;
// Thin clothes keep out less. worn: how far each piece is worn, 0 to 1.
export const warmth = (on, gear, worn = {}) => { let s = 0; const q = k => 1 - .5 * Math.max(0, (worn[k] || 0) - .3) / .7; for (const k of Object.values(on)) if (k && WARDROBE[k]) s += (WARDROBE[k].warm || 0) * q(k); for (const k in NONE) if (!on[k]) s += NONE[k].warm; return s + (gear.includes('mitts') ? 2.6 * q('mitts') : gear.includes('gloves') ? 2 * q('gloves') : 0); };
// The coldest you can stand for as long as you like in these clothes.
export const limit = cl => 12 - cl * 1.25;
// Warmth lost each second. Below nothing means you are warming up.
export const loss = (T, cl, run) => { const d = limit(cl) - T - (run ? 2.5 : 0); return d > 0 ? Math.min(1.25, d * .055) : -Math.min(5, 1 + d * -.5); };
export const eats = (dt, metres, cold) => (dt * .028 + metres * .064) * (cold ? 1.3 : 1);
export const coldStage = v => v < 9 ? 3 : v < 34 ? 2 : v < 64 ? 1 : 0;
export const foodStage = v => v < 5 ? 3 : v < 19 ? 2 : v < 38 ? 1 : 0;
// One moment. t: the trip, w: who walks. e: { gone, chill, fire }. Says 'cold' or 'hunger' when the strength is used up.
export function live(t, w, e, dt) {
  t.food = Math.max(0, t.food - eats(dt, e.gone, e.chill > .2) * (t.guard ? .45 : 1)); let d = 0; if (w.warm <= 0 && !e.fire) d -= 1.7 * clamp(e.chill * 1.6, .7, 1.7); if (t.food <= 0 && !e.fire) d -= .8;
  if (!d) d = e.fire ? 14 : w.warm > 20 ? (t.food >= 80 ? 1.6 : t.food >= 50 ? .3 : 0) : 0; t.life = clamp(t.life + d * dt, 0, 100); return t.life > 0 ? null : w.warm <= 0 ? 'cold' : 'hunger';
}
// Something found since the last fire is lost. What you used stays used, so there is nothing to win by it. The story, your gear, clothes and coins stay yours.
const KEEP = ['coin', 'peg', 'letter', 'bell'];
export const pack = bag => Object.fromEntries(Object.entries(bag).filter(([k]) => !KEEP.includes(k)));
export function wakeUp(t) { const lost = {}; for (const [k, n] of Object.entries(t.safe || {})) if (t.bag[k] > n) { lost[k] = t.bag[k] - n; t.bag[k] = n; } t.food = Math.max(t.food, 48); t.warm = 100; t.life = 100; t.fell = (t.fell || 0) + 1; return lost; }
// What you can sew by a fire.
export const SEW = [{ id: 'hidehat', need: { hide: 1, feather: 2 } }, { id: 'mitts', need: { hide: 1, feather: 1 }, gear: 1 }, { id: 'hideboots', need: { hide: 2 } }, { id: 'hidelegs', need: { hide: 2, feather: 2 } }, { id: 'hidecloak', need: { hide: 3 } }, { id: 'hidecoat', need: { hide: 4, feather: 3 } }];
for (const s of SEW) Object.assign(s, W.craft.items[s.id]);
export const COLD = ['', 'chilly', 'cold', 'freezing'], HUNGER = ['', 'peckish', 'hungry', 'starving'];
// People in some countries read the cold in another way.
const F = typeof navigator !== 'undefined' && /^en-US|-US$/.test(navigator.language || '');
export const deg = T => (F ? Math.round(T * 1.8 + 32) : Math.round(T)) + '\u00b0' + (F ? 'F' : 'C');
