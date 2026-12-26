// How boss fights grow over the whole game. One row per tier, tier = gates already lit + 1. Every column moves a little from row to row and never jumps.
// combat.startBoss(creature, {tier}) uses the row; without a tier the level of the creature decides (tierFor).
//   level    level the fight is made for (the creature keeps its own level; use this when you place a boss)
//   life     times its life                  harm     times its damage                  speed   clock of its attacks after the warning      read   times the warning time (lower = less time to react)
//   gap      times its pause between turns   chain    longest string of attacks         strings  how many fixed attack strings it knows (they can be learned)
//   dangers  arena dangers it mixes          every    seconds between arena dangers     phases                                             meter   times its stagger meter       rage   seconds until it gets furious
export const TIERS = [
  null,
  { tier: 1, level: 6, life: 0.53, harm: 0.60, speed: 0.93, read: 1.22, gap: 1.30, chain: 2, strings: 1, dangers: 1, every: 17, phases: 3, meter: 0.78, rage: 420 },
  { tier: 2, level: 10, life: 0.59, harm: 0.74, speed: 0.94, read: 1.20, gap: 1.27, chain: 2, strings: 1, dangers: 1, every: 16.5, phases: 3, meter: 0.82, rage: 415 },
  { tier: 3, level: 14, life: 0.65, harm: 0.80, speed: 0.96, read: 1.17, gap: 1.23, chain: 2, strings: 2, dangers: 1, every: 16, phases: 3, meter: 0.86, rage: 410 },
  { tier: 4, level: 18, life: 0.72, harm: 1.04, speed: 0.97, read: 1.15, gap: 1.20, chain: 3, strings: 2, dangers: 1, every: 15.5, phases: 3, meter: 0.9, rage: 405 },
  { tier: 5, level: 22, life: 0.79, harm: 1.18, speed: 0.99, read: 1.13, gap: 1.16, chain: 3, strings: 2, dangers: 2, every: 15, phases: 3, meter: 0.94, rage: 400 },
  { tier: 6, level: 26, life: 0.87, harm: 1.27, speed: 1.00, read: 1.10, gap: 1.13, chain: 3, strings: 3, dangers: 2, every: 14.5, phases: 3, meter: 0.98, rage: 395 },
  { tier: 7, level: 30, life: 0.94, harm: 1.41, speed: 1.02, read: 1.08, gap: 1.10, chain: 3, strings: 3, dangers: 2, every: 14, phases: 4, meter: 1.02, rage: 390 },
  { tier: 8, level: 34, life: 1.01, harm: 1.61, speed: 1.03, read: 1.06, gap: 1.06, chain: 3, strings: 3, dangers: 2, every: 13.5, phases: 4, meter: 1.06, rage: 385 },
  { tier: 9, level: 38, life: 1.09, harm: 1.73, speed: 1.05, read: 1.04, gap: 1.03, chain: 4, strings: 4, dangers: 2, every: 13, phases: 4, meter: 1.1, rage: 380 },
  { tier: 10, level: 42, life: 1.16, harm: 1.95, speed: 1.06, read: 1.01, gap: 1.00, chain: 4, strings: 4, dangers: 3, every: 12.5, phases: 4, meter: 1.14, rage: 375 },
  { tier: 11, level: 45, life: 1.22, harm: 2.07, speed: 1.08, read: 0.99, gap: 0.96, chain: 4, strings: 4, dangers: 3, every: 12, phases: 4, meter: 1.18, rage: 370 },
  { tier: 12, level: 48, life: 1.26, harm: 2.20, speed: 1.09, read: 0.97, gap: 0.93, chain: 4, strings: 5, dangers: 3, every: 11.5, phases: 4, meter: 1.22, rage: 365 }, // the last guardian
  { tier: 13, level: 52, life: 1.30, harm: 2.28, speed: 1.11, read: 0.94, gap: 0.89, chain: 5, strings: 5, dangers: 3, every: 11, phases: 5, meter: 1.26, rage: 360 }, // the hidden second legendaries, up to tier 14
  { tier: 14, level: 56, life: 1.33, harm: 2.33, speed: 1.12, read: 0.92, gap: 0.86, chain: 5, strings: 5, dangers: 3, every: 10.5, phases: 5, meter: 1.3, rage: 360 },
  { tier: 15, level: 60, life: 3.05, harm: 7.4, speed: 1.16, read: 0.88, gap: 0.8, chain: 5, strings: 6, dangers: 3, every: 10, phases: 3, meter: 1.7, rage: 620 }, // Aeonyx, the Creator: a step of its own above the curve. Three risen rings, six to nine minutes. His fight is written in aeonyx.js
];
/** The optional mythical beings have fights of their own shape, so life and harm are measured for each of them. */
export const MYTHS = { myth_nature: { life: 1.75, harm: 3.2 }, myth_time: { life: 1.2, harm: 11 }, myth_space: { life: 1.1, harm: 6.5 } };
const rows = {};
/** The row of a tier. life and harm come from data/balance.json (boss) when the balance bench has measured them; the numbers above are the fallback. */
export function tierRow(t, book, id) { t = Math.max(1, Math.min(15, Math.round(t) || 1)); const R = TIERS[t], k = (id && (book?.[id] || MYTHS[id])) || book?.[t]; if (!k) return R; const o = (rows[id && (book?.[id] || MYTHS[id]) ? id : t] ||= Object.create(R)); o.life = k.life ?? R.life; o.harm = k.harm ?? R.harm; return o; }
/** The tier whose level is closest. The Creator is never chosen this way. */
export function tierFor(level) { let b = 1; for (let i = 2; i < 15; i++) if (Math.abs(TIERS[i].level - level) < Math.abs(TIERS[b].level - level)) b = i; return b; }
/** Life marks where phases begin, evenly spread. */
export const marks = (n) => Array.from({ length: n }, (_, i) => (i ? Math.round((1 - i / n) * 100) / 100 : 1));
