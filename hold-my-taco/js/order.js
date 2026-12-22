// One order: which giant, what they want, and everything that will come down the tortilla. The same number always gives the same order.
import { GIANTS, FOOD, JUNK, THINGS } from './things.js';
import { SEEDS, DAYS } from './seeds.js';
export const rng = a => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const { min, max, floor, sin, PI } = Math;
export const seedFor = n => SEEDS[n <= SEEDS.length ? n - 1 : 30 + (n - 31) % (SEEDS.length - 30)] || n * 7919 + 13, dayOrder = d => makeOrder(12, DAYS[((d % DAYS.length) + DAYS.length) % DAYS.length] || d, true);
export function makeOrder(n, seed = seedFor(n), daily = false) {
  const r = rng(seed), pick = a => a[floor(r() * a.length)], g = GIANTS[daily ? floor(r() * GIANTS.length) : (n - 1) % GIANTS.length], hard = daily ? .25 : min(.5, (n - 1) / 45); let { wants, hates } = g;
  if (daily || n > GIANTS.length) { const all = [...FOOD, ...JUNK].sort(() => r() - .5), k = 2 + floor(r() * 2); wants = all.slice(0, k); hates = all.slice(k, k + 2 + floor(r() * 2)); }
  const T = n === 1 ? 26 : 30 + min(12, n), v0 = 12 + hard * 3, v1 = 14.5 + hard * 5.5, v = t => v0 + (v1 - v0) * min(1, t / T), at = t => v0 * t + (v1 - v0) * t * t / (2 * T);
  const list = []; let good = 0, bad = 0; const put = (t, u, id, kind) => { if (t < 2.2 || t > T - .5) return; list.push({ id, kind, u: max(-.93, min(.93, u)), p: at(t), r: THINGS[id].r, phase: r() * 6.28 }); if (kind === 'want') good++; if (kind === 'hate') bad++; };
  const W = (t, u) => put(t, u, pick(wants), 'want'), H = (t, u) => put(t, u, pick(hates), 'hate'), side = () => (r() < .5 ? -1 : 1);
  const P = {
    spread(t) { const m = 4 + floor(r() * 2); for (let i = 0; i < m; i++) W(t + r() * .25, -.8 + 1.6 * i / (m - 1)); return .9; },
    snake(t) { const a = side() * .75; for (let i = 0; i < 6; i++) W(t + i * .2, a * sin(i / 5 * PI * 1.6)); return 1.5; },
    clump(t) { const c = side() * (.3 + r() * .4); for (let i = 0; i < 5; i++) W(t + r() * .5, c + (r() - .5) * .4); return .95; },
    flank(t) { for (const a of [-1, 1]) H(t + .1 + r() * .1, a * (.62 + r() * .2)); W(t, 0); W(t + .3, .12); if (hard > .3) W(t + .15, -.15); return 1.35; },
    odd(t) { const a = side(); H(t, a * (.35 + r() * .35)); W(t + .1, -a * .15); W(t + .5, -a * .3); W(t + .7, a * .2); return 1.45; },
    pair(t) { const a = side(); H(t, a * (.3 + r() * .2)); H(t + .3, a * (.6 + r() * .2)); W(t + .75, 0); W(t + .9, -a * .3); return 1.6; },
    burst(t) { const m = 2 + floor(hard * 2.6); for (let i = 0; i < m; i++) H(t + r() * .4, side() * (.32 + r() * .5)); for (let i = 0; i < 4; i++) W(t + 1.1 + i * .1, (i - 1.5) * .3); return 2.1; },
    mixed(t) { for (let i = 0; i < 7; i++) (i % 4 === 1 ? H : W)(t + i * .24, (i % 2 ? 1 : -1) * (.3 + r() * .5)); return 2.1; },
    chilli(t) { put(t, side() * (.35 + r() * .35), 'chilli', 'bomb'); W(t + .25, 0); W(t + .7, .35); W(t + .7, -.35); return 1.7; },
    sauce(t) { put(t, side() * .3, 'sauce', 'sauce'); for (let i = 0; i < 4; i++) W(t + .4 + i * .15, (r() - .5) * 1.2); return 1.3; },
    star(t) { const a = side(); put(t, a * .8, 'star', 'star'); H(t + .05, -a * .55); return 1.1; },
    coins(t) { for (let i = 0; i < 6; i++) put(t + i * .13, -.75 + i * .3, 'coin', 'coin'); return 1; },
  };
  const first = n === 1 ? ['spread', 'snake', 'spread', 'flank', 'clump', 'flank', 'spread', 'coins', 'odd', 'snake', 'flank'] : n === 2 ? ['spread', 'odd', 'sauce', 'flank'] : n === 4 ? ['spread', 'chilli'] : ['spread'];
  const bag = n === 1 ? ['spread', 'snake', 'clump', 'coins'] : ['spread', 'snake', 'clump', 'flank', 'odd', 'coins', 'sauce', 'star', ...(n > 1 ? ['pair', 'flank', 'odd'] : []), ...(n > 2 ? ['burst', 'mixed', 'star'] : []), ...(n > 3 ? ['chilli'] : []), ...(n > 7 ? ["burst", "chilli"] : [])];
  let t = 2.4, last = ''; while (t < T - 1.4) { let k = first.shift(); if (!k) do k = pick(bag); while (k === last || (n === 1 && k === 'star')); last = k; t += P[k](t) + (.5 - hard * .22); } list.sort((a, b) => a.p - b.p);
  const bends = Array.from({ length: 12 }, () => (r() - .5) * 2);
  return { n, seed, daily, giant: g, wants, hates, T, v, at, length: at(T), list, good, bad, need: max(8, Math.round(good * (.42 + hard * .1))), bends };
}
