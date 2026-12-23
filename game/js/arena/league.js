// The Round League: twelve challengers and the one who has never lost. Every one of them fights in their own way (style) and a little better than the one before (skill 1 to 3).
// Also here: small helpers for teams of village champions, the rival and practice.
import { Dice } from './fixed.js';
import { SKILLS } from './brain.js';
import { barred } from './fair.js';

/** Skill between two of the three levels, for example 1.4. */
export function skillAt(x) { if (typeof x === 'object' && x) return x; if (x === 1 || x === 2 || x === 3) return SKILLS[x]; x = Math.min(3, Math.max(1, +x || 2)); const a = SKILLS[Math.floor(x)], b = SKILLS[Math.min(3, Math.floor(x) + 1)], k = x - Math.floor(x), o = { name: k < 0.5 ? a.name : b.name }; for (const q in a) if (q !== 'name') o[q] = Array.isArray(a[q]) ? a[q].map((v, i) => v + (b[q][i] - v) * k) : a[q] + (b[q] - a[q]) * k; return o; }
const R = (id, name, title, skill, rings, style, say, won, lost) => ({ id, name, title, skill, rings, style, say, won, lost });
export const LEAGUE = [
  R('l01', 'Nat Bunting', 'first week', 1, ['leaf_06', 'light_02', 'earth_04'], { push: 0.35, guard: 0.6, swap: 0.2 }, 'Is this the ladder? I was told there would be a ladder.', 'I am going to lie down on the floor. It is a very nice floor.', 'I won? Do I have to do another one now?'),
  R('l02', 'Oona Fairweather', 'reads the clouds', 1.2, ['sky_03', 'water_06', 'electric_05'], { far: 0.8, push: 0.4, jump: 0.7 }, 'There will be a shower at about four. And then there will be you.', 'I did not see that coming, and seeing it coming is my whole job.', 'Bright spells later. Not for you.'),
  R('l03', 'Big Lorne', 'carries things', 1.35, ['earth_02', 'ice_09', 'fire_04'], { push: 0.75, far: 0.15, guard: 0.35, power: 0.7 }, 'I do not dodge. I have never needed to.', 'So that is what the dodging is for.', 'Shall I carry you down?'),
  R('l04', 'Tansy and Tam', 'one coat, two people', 1.5, ['fairy_02', 'fairy_07', 'magic_04'], { swap: 0.9, circle: 0.8 }, 'We are one person. Do not look at the coat.', 'It was my fault. No, it was my fault.', 'We win! I win. One of us wins.'),
  R('l05', 'Greaves', 'night porter', 1.65, ['dark_05', 'poison_08', 'dark_11'], { guard: 0.8, hold: 0.8, push: 0.3 }, 'Keep it down, please. People are asleep.', 'Good night, then.', 'Lights out. That is not a threat, it is half past ten.'),
  R('l06', 'Iris Copperthwaite', 'mends clocks', 1.8, ['electric_02', 'electric_09', 'light_06'], { guard: 0.7, power: 0.35, hold: 0.6 }, 'You are four seconds late. I have added them to the end.', 'You were exactly on time. How annoying.', 'Tick.'),
  R('l07', 'Ferro', 'two-time runner up', 2, ['fire_09', 'sky_08', 'fire_11'], { push: 0.95, guard: 0.15, far: 0.3 }, 'Second place twice. Nobody writes songs about second place.', 'Third time. I am going to buy a boat.', 'Now somebody write that down.'),
  R('l08', 'Madam Hesper Vane', 'reads palms and moves', 2.15, ['magic_02', 'dark_09', 'light_09'], { far: 0.75, circle: 0.7, swap: 0.6 }, 'I already know how this ends. I will not spoil it for you.', 'Yes. I did say I would not spoil it.', 'As foretold. That will be two washers.'),
  R('l09', 'The Undertow', 'nobody has asked their name', 2.3, ['water_05', 'water_09', 'electric_10'], { swap: 0.75, power: 0.65, circle: 0.6 }, '...', '... good.', '...'),
  R('l10', 'Juniper Ashdown', 'wrote the rule book', 2.5, ['leaf_08', 'poison_10', 'fairy_09'], { guard: 0.6, jump: 0.6, swap: 0.7, hold: 0.7 }, 'Rule one: have fun. Rule two is forty pages.', 'That was allowed. I have checked. I have checked twice.', 'Page thirty-one. It is all in there.'),
  R('l11', 'Cass Ironmonger', 'has not smiled since spring', 2.7, ['ice_05', 'earth_07', 'ice_12'], { push: 0.6, guard: 0.75, hold: 0.8, power: 0.6 }, 'Begin.', 'Hm. ... That was a smile. You may tell people.', 'End.'),
  R('l12', 'Wren Halfpenny', 'champion of the Round', 3, ['light_10', 'magic_11', 'water_10'], { push: 0.65, guard: 0.5, jump: 0.6, swap: 0.8, hold: 0.8 }, 'Six years up here. The view is lovely. Come and stand where I stand, if you can.', 'There you are. I have been waiting for you. It gets lonely with only a view.', 'Not yet. Soon, though. I can tell.'),
];
export const PRIZE = (i) => ({ washer: 40 + i * 20 + (i === 11 ? 280 : 0), xp: 120 + i * 45 });
/** The village champions grow with the number of champions you have already met, so every order of travel works: 1.1 for the first, 2.6 for the last. */
export const championSkill = (met) => 1.1 + Math.min(11, Math.max(0, met)) / 11 * 1.5;
/** Tamsin learns from every match. */
export const rivalSkill = (met) => Math.min(3, 1.3 + Math.max(0, met) * 0.35);
/** A fair random team: three classes, no legendary, the same one for the same seed. */
export function drawTeam(data, seed) { const d = new Dice(seed), L = data.creatures.filter((c) => !c.legendary && !barred(c)), out = []; let guard = 200; while (out.length < 3 && guard--) { const c = L[Math.floor(d.next() * L.length)]; if (!out.some((o) => o.cls === c.cls)) out.push(c); } return out.map((c) => c.id); }
