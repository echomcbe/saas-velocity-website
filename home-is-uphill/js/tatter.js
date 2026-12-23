// Clothes wear out. Boots go first, then trousers, then everything else. What you sew yourself is quick to make and quick to fall apart; what you find or buy lasts far longer.
// Only rules, no drawing, so it can be tested on its own. worn: { id: 0 (new) to 1 (worn out) }
import { WARDROBE, SLOTS } from './wardrobe.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
// How many metres a pair of boots would last. Everything else is worn less with every step.
const SHARE = { feet: 1, legs: .72, top: .55, back: .5, hat: .38, eyes: .3, hands: .3 };
export const GEARS = { gloves: 5200, mitts: 1700 };
export const life = k => { const w = WARDROBE[k]; if (!w) return GEARS[k] || Infinity; return w.pack ? Infinity : w.life || (k.startsWith('hide') ? 1700 : w.have ? 2700 : w.find ? 9000 : 6000); };
export const lasts = k => { const n = life(k); return n === Infinity ? 'Never wears out' : n < 2000 ? 'Wears out quickly' : n < 3000 ? 'Lasts a while' : n < 7000 ? 'Lasts long' : 'Lasts very long'; };
export const cond = (S, k) => 1 - clamp((S.worn && S.worn[k]) || 0, 0, 1);
export const state = c => c <= 0 ? 'Worn out' : c < .18 ? 'Falling apart' : c < .48 ? 'Worn thin' : c < .8 ? 'Used' : 'Good as new';
const STAGE = [.52, .82, 1];
// What is on your body right now: [slot, id].
export const dressed = (S, gear) => { const o = SLOTS.map(([s]) => [s, S.on[s]]).filter(q => q[1] && WARDROBE[q[1]]), h = gear.includes('mitts') ? 'mitts' : gear.includes('gloves') ? 'gloves' : null; if (h) o.push(['hands', h]); return o; };
// Wear everything by so many metres of walking. Returns what the player should hear about: [{ k, slot, stage }], stage 3 is worn through.
export function wearDown(S, gear, metres, o = {}) {
  const news = []; S.worn = S.worn || {}; for (const [slot, k] of dressed(S, gear)) {
    if (o.only && !o.only.includes(slot)) continue; const L = life(k); if (L === Infinity) continue; const a = S.worn[k] || 0, b = a + metres * (o.flat ? 1 : SHARE[slot]) * (o.rain ? 1 + .5 * o.rain : 1) * (o.run ? 1.3 : 1) / L; S.worn[k] = b; for (let i = 2; i >= 0; i--) if (a < STAGE[i] && b >= STAGE[i]) { news.push({ k, slot, stage: i + 1 }); break; }
    if (b >= 1) fall(S, gear, slot, k);
  } return news;
}
// Worn right through. What you sewed is gone. Something you found or bought stays in the bag as rags, until you sew it whole again.
function fall(S, gear, slot, k) { S.worn[k] = 1; if (slot === 'hands') { const i = gear.indexOf(k); if (i >= 0) gear.splice(i, 1); delete S.worn[k]; return; } S.on = { ...S.on, [slot]: null }; if (k.startsWith('hide')) { S.own = S.own.filter(q => q !== k); delete S.worn[k]; } }
export const rags = (S, k) => !!(S.worn && S.worn[k] >= 1);
// Mending by the fire: a patch for something thin, more for rags.
export const patch = (S, k) => rags(S, k) ? { hide: 2, feather: 1 } : { hide: 1 };
export const mended = (S, k) => { const w = S.worn[k]; S.worn[k] = w >= 1 ? .3 : Math.max(0, w - .65); if (S.worn[k] < .02) delete S.worn[k]; };
export const torn = (S, gear) => [...S.own.filter(k => WARDROBE[k] && life(k) < Infinity), ...['mitts', 'gloves'].filter(k => gear.includes(k))].filter(k => (S.worn && S.worn[k] || 0) >= .3).sort((a, b) => S.worn[b] - S.worn[a]);
export const START_WORN = { brown: .34, work: .3, mustard: .3, red: .12 };
export const clean = v => { const o = {}; if (v && typeof v === 'object') for (const k in v) if ((WARDROBE[k] || GEARS[k]) && Number.isFinite(v[k]) && v[k] > 0) o[k] = clamp(v[k], 0, 1); return o; };
