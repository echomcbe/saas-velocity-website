// Element reactions: a status that one class left behind meets a hit of another class. Fourteen of them, each easy to say in one line.
// How it plays: ring one leaves its mark (soaked, burning, chilled ...), you swap, and the next real hit of the right class sets it off. The mark is used up. Every class can start at least one reaction and finish at least one.
// The rules are the same for both sides of a fight. Event: 'reaction {id, name, target, from, text}'.
import { STATUS_CLASS } from './moves.js';

// on = the status that must be there, by = class of the hit that sets it off ('heavy' = any heavy hit), mult = that hit counts this many times, run = what else happens (C combat, from, to, k = strength of the attacker's blow 0.6..1.6)
export const REACTIONS = [
  { id: 'livewire', name: 'Live Water', on: 'soak', by: 'electric', mult: 1.35, text: 'Soaked, then electric: the current jumps to everyone close by.', run(C, f, t, k) { C.chainTo(f, t, 9, 3, 16 * k, 'electric'); C.pressure(t, 24, f); } },
  { id: 'flashfreeze', name: 'Flash Freeze', on: 'soak', by: 'ice', mult: 1, text: 'Soaked, then ice: frozen at once.', run(C, f, t) { C.setStatus(t, 'freeze', f, 2.1); } },
  { id: 'shatter', name: 'Shatter', on: 'freeze', by: 'heavy', mult: 1.7, text: 'Frozen, then any heavy hit: the ice breaks and cuts everyone close by.', run(C, f, t, k) { C.blast(f, t, 5, 14 * k, 'ice'); C.pressure(t, 20, f); } },
  { id: 'firestorm', name: 'Firestorm', on: 'burn', by: 'sky', mult: 1.2, text: 'Burning, then sky: the wind feeds the fire and spreads it.', run(C, f, t, k) { C.blast(f, t, 6.5, 20 * k, 'fire', { burn: true }); } },
  { id: 'steam', name: 'Steam Burst', on: 'burn', by: 'water', mult: 1.25, text: 'Burning, then water: a burst of steam that blinds.', run(C, f, t, k) { C.blast(f, t, 5.5, 14 * k, 'water'); C.setStatus(t, 'dazzle', f, 3); } },
  { id: 'toxicblaze', name: 'Toxic Blaze', on: 'venom', by: 'fire', mult: 1.2, text: 'Venom, then fire: all the poison burns up in one blow.', run(C, f, t, k, s) { C.blast(f, t, 4.5, (14 + 7 * (s.stacks || 1)) * k, 'fire', { self: true }); } },
  { id: 'meteor', name: 'Hard Landing', on: 'lift', by: 'earth', mult: 1.45, text: 'Lifted, then earth: pulled down hard. Very good against its balance.', run(C, f, t, k) { C.toGround(t); C.blast(f, t, 5, 12 * k, 'earth'); C.pressure(t, 42, f); } },
  { id: 'mudslide', name: 'Mudslide', on: 'crush', by: 'water', mult: 1.15, text: 'Crushed, then water: the ground turns to mud and holds it.', run(C, f, t, k) { C.mud(f, t, 4.5, 6, 5 * k); C.pressure(t, 22, f); } },
  { id: 'strangle', name: 'Choking Thorns', on: 'root', by: 'poison', mult: 1.15, text: 'Rooted, then poison: the roots carry the venom deep inside.', run(C, f, t) { C.setStatus(t, 'venom', f); const v = t.status.venom; if (v) v.stacks = Math.min(4, v.stacks + 2); C.setStatus(t, 'root', f, 1.2); } },
  { id: 'shortcircuit', name: 'Short Circuit', on: 'shock', by: 'magic', mult: 1.2, text: 'Shocked, then magic: its strength runs out and it nearly falls.', run(C, f, t) { t.energy = Math.max(0, t.energy - 45); C.pressure(t, 46, f); } },
  { id: 'spellbreak', name: 'Broken Spell', on: 'hex', by: 'fairy', mult: 1.2, text: 'Hexed, then fairy: shields and strength break, and the energy is yours.', run(C, f, t) { C.strip(t); if (f) f.energy = Math.min(f.maxEnergy, f.energy + 35); } },
  { id: 'eclipse', name: 'Eclipse', on: 'dazzle', by: 'dark', mult: 1.5, crit: true, text: 'Dazzled, then dark: it never sees the blow coming.', run(C, f, t) { C.setStatus(t, 'shade', f); } },
  { id: 'daybreak', name: 'Daybreak', on: 'shade', by: 'light', mult: 1.35, text: 'Shaded, then light: a burst of morning that also heals your side.', run(C, f, t, k) { C.blast(f, t, 5, 12 * k, 'light'); C.mendSide(f, 16 * k); } },
  { id: 'fullbloom', name: 'Full Bloom', on: 'charm', by: 'leaf', mult: 1.15, text: 'Charmed, then leaf: flowers hold it still and give you life.', run(C, f, t, k) { C.setStatus(t, 'root', f, 2.2); C.mendSide(f, 12 * k); } },
];
const BY = {}; for (const r of REACTIONS) (BY[r.on] ||= []).push(r);
/** The reaction this hit would set off on that actor, or null. */
export function reactionFor(target, cls, heavy) { const s = target?.status; if (!s) return null; for (const on in s) { const l = BY[on]; if (l) for (const r of l) if (r.by === cls || (r.by === 'heavy' && heavy)) return r; } return null; }
/** For menus: every reaction a class can start (its status first) and finish. */
export const reactionsOf = (cls) => ({ starts: REACTIONS.filter((r) => STATUS_CLASS[r.on] === cls), ends: REACTIONS.filter((r) => r.by === cls) });
