// What is fair in the Round. Used by codes, echoes, the league, friend matches and the engine itself, on both sides, so a changed code or a changed game cannot bring in what is not allowed.
//   - The four mythical beings (Aeonyx, Kairoth, Vastaryn, Twelvane) stay out of battles between players: any record with `multiplayer: false` or cls 'myth', and also by name, in case somebody edits their copy of the creature book.
//     Each has its own friendly sentence that says why: polite(record, id).
//   - One legendary ring in a team. Every ring once.
//   - Tempering is evened out: whatever step the rings have, everybody fights at the same one (rules.temper, 0 to 5). Recut moves count as the move they came from.
//   - Trinkets cost points by rarity (1 to 4, or `points` in the record). A team may carry BUDGET points and three per ring. In the Round a trinket works as plain factors: its own `duel` record if it has one, such as {"atk": 1.04, "cool": 0.95}, or else what its `mods` (js/combat/mods.js) are worth between equals, see WORTH.
import { clamp, settle } from './fixed.js';

export const BUDGET = 8, SLOTS = 3, TEMPER = 0.04;
export const DUEL = { hp: [0.85, 1.15], atk: [0.85, 1.15], def: [0.85, 1.15], walk: [0.85, 1.15], cool: [0.8, 1.2], cost: [0.8, 1.2], energy: [0.7, 1.4], basic: [0.8, 1.25] }; // everything a trinket may change in a duel, and how far
const RARE = { common: 1, fine: 2, uncommon: 2, rare: 3, epic: 4, legendary: 4, mythic: 4 };
export const POLITE = 'The First Ring commands all the others. It would not be a fair fight, so it stays home and watches.';
const BEINGS = [[/aeonyx|^first[_-]?ring$|^creator/i, POLITE],
  [/^myth_time|kairoth|kairaeon/i, 'Kairoth has already seen how this fight ends. That would not be fair, so Kairoth waits outside.'],
  [/^myth_space|vastaryn/i, 'Vastaryn can be on both sides of a fight at once. That would not be fair, so Vastaryn stays outside.'],
  [/^myth_nature|twelvane|twelvenant/i, 'Twelvane keeps the balance of all twelve powers and takes no side. Twelvane only watches.'],
  [/^myth[_-]/i, 'The mythical beings do not fight for anybody. They stay outside and watch.']], who = (t) => BEINGS.find(([q]) => q.test(String(t || '')));
export const barred = (d, id) => (d ? d.multiplayer === false || d.creator === true || d.mythic === true || d.cls === 'myth' || !!(who(d.id) || who(d.name)) : !!who(id));
/** The friendly sentence for a ring that may not come. */
export const polite = (d, id) => (who(d?.id) || who(d?.name) || who(id) || (d?.creator ? BEINGS[0] : BEINGS[4]))[1];

/** The trinkets as a list in the order of the file. New ones must be added at the end, because codes hold their number. */
export function trinketsOf(data) { if (data._trinkets && data._from === data.trinkets) return data._trinkets; const T = data.trinkets, l = !T ? [] : Array.isArray(T) ? T : Array.isArray(T.trinkets) ? T.trinkets : Object.entries(T.trinkets || T).filter(([, v]) => v && typeof v === 'object' && !Array.isArray(v)).map(([id, v]) => ({ id, ...v })); try { Object.defineProperty(data, '_trinkets', { value: l, writable: true, enumerable: false }); Object.defineProperty(data, '_from', { value: T, writable: true, enumerable: false }); } catch (e) { /* frozen book */ } return l; }
export const pointsOf = (t) => clamp(Math.round(t?.points ?? (typeof t?.rarity === 'number' ? t.rarity : RARE[t?.rarity]) ?? 2), 1, 4);
/** Plain reason why these rings may not fight, or ''. */
export function refusal(data, rings, legends = 1) {
  if (!Array.isArray(rings) || !rings.length) return 'A team needs at least one ring.'; if (rings.length > 3) return 'A team has three rings.'; const seen = new Set(); let gold = 0, pts = 0; const T = trinketsOf(data);
  for (const r of rings) { const d = data.byId?.[r?.id]; if (barred(d, r?.id)) return polite(d, r?.id); if (!d) return 'This team holds a creature nobody knows.'; if (seen.has(d.id)) return 'A ring may be in a team only once.'; seen.add(d.id); if (d.legendary) gold++; const l = r.trinkets || []; if (l.length > SLOTS) return 'A ring carries three trinkets at most.'; const own = new Set(); for (const id of l) { const t = T.find((q) => q.id === id); if (!t) return 'One of the trinkets is unknown here.'; if (own.has(id)) return 'The same trinket twice on one ring does not work.'; own.add(id); pts += pointsOf(t); } }
  if (gold > legends) return legends === 1 ? 'Only one legendary ring is allowed in a team.' : `Only ${legends} legendary rings are allowed in a team.`; if (pts > BUDGET) return `The trinkets of this team cost ${pts} points. ${BUDGET} are allowed.`; return '';
}
/** Makes an own team fair instead of refusing it: too dear trinkets stay in the bag, in the order of the rings. */
export function trim(data, rings) { let left = BUDGET; const T = trinketsOf(data), out = []; return { rings: rings.map((r) => ({ ...r, trinkets: (r.trinkets || []).map((q) => q?.id || q).filter((id, i, l) => { const t = T.find((x) => x.id === id), p = t && pointsOf(t); if (!t || l.indexOf(id) !== i || i >= SLOTS) return false; if (p > left) { out.push(t.name || id); return false; } left -= p; return true; }) })), left, out }; }
/** What one modifier of js/combat/mods.js is worth in a duel: which factor it moves, and by how much per k. */
const up = (key, by) => (m) => [key, 1 + by * (+m.k || 0)], WORTH = {
  hp: up('hp', 1), atk: up('atk', 1), def: up('def', 1), speed: up('walk', 1), cheap: up('cost', -1), crit: up('atk', 0.5), critPower: up('atk', 0.08), counterPower: up('atk', 0.14), punishPower: up('atk', 0.16), power: (m) => (m.kind === 'basic' || m.role === 'basic' ? ['basic', 1 + (+m.k || 0)] : ['atk', 1 + (+m.k || 0) * (m.kind || m.role ? 0.22 : 0.8)]),
  secondElement: up('basic', 0.1), split: (m) => ['atk', 1 + (m.n || 2) * (m.k || 0.25) * 0.05], chain: up('atk', 0.1), pierce: () => ['atk', 1.01], homing: up('atk', 0.06), shotSpeed: up('atk', 0.08), wide: up('atk', 0.14), comboWave: (m) => ['basic', 1 + (m.power || 9) * 0.008], chargeFast: up('basic', 0.12), chargeHold: () => ['def', 1.01], lifesteal: up('hp', 0.6), statusPower: up('atk', 0.08), statusLong: up('atk', 0.06), reactionPower: up('atk', 0.05), cleanse: up('def', 0.06), resist: up('def', 0.12),
  energyOnHit: (m) => ['energy', 1 + (m.n || 1) * 0.06], coolRefund: up('cool', -0.2), swapFast: up('hp', 0.08), dashTrap: (m) => ['atk', 1 + (m.power || 12) * 0.002], dodgeFar: up('def', 0.06), dodgeCheap: up('def', 0.08), guardCounter: (m) => ['atk', 1 + (m.power || 12) * 0.002], guardStrong: up('def', 0.08), thorns: up('atk', 0.15), secondWind: (m) => ['hp', 1 + (m.hp || 0.2) * 0.3], startShield: up('hp', 0.45), whenLow: up('atk', 0.3), whenFull: up('atk', 0.12), awakenLonger: up('energy', 0.1), awakenSooner: up('energy', 0.15), trickPower: up('atk', 0.05) };
/** An answer such as onPerfectDodge: a little of what it does. */
const answer = (m) => { const d = m.do || {}; return d.heal || d.shield ? ['hp', 1 + ((d.heal || 0) + (d.shield || 0)) * 0.5] : d.energy ? ['energy', 1 + d.energy * 0.005] : d.cool ? ['cool', 1 - d.cool * 0.15] : d.spd && !d.atk ? ['walk', 1 + d.spd * 0.15] : ['atk', 1 + Math.min(0.03, (d.atk || 0) * 0.12 + (+(d.burst?.power ?? d.burst) || 0) * 0.0015 + (d.status ? 0.01 : 0))]; };
/** Between equals a trinket counts a little less than in the wild, so that none of them moves a duel by more than about 6 points (node tools/balance.mjs --trinkets). */
const CALM = 0.75;
/** The factors of all trinkets of one ring together, held inside DUEL. */
export function duelOf(data, ids) {
  const m = {}; for (const k in DUEL) m[k] = 1; if (!ids?.length) return m; const T = trinketsOf(data);
  for (const id of ids) { const t = T.find((q) => q.id === id); if (!t) continue; if (t.duel) { for (const k in DUEL) if (Number.isFinite(t.duel[k])) m[k] *= t.duel[k]; continue; } for (const q of [].concat(t.mods || t.mod || [])) { const w = q && (WORTH[q.type] ? WORTH[q.type](q) : /^on[A-Z]/.test(q.type || '') ? answer(q) : null); if (w && Number.isFinite(w[1])) m[w[0]] *= w[1]; } }
  for (const k in DUEL) m[k] = settle(clamp(1 + (m[k] - 1) * CALM, DUEL[k][0], DUEL[k][1])); return m;
}
