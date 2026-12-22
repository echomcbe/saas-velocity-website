// node tools/pick.js : the robots try several versions of every order and keep one that is fair. Writes js/seeds.js.
import { Worker, isMainThread, parentPort } from 'node:worker_threads'; import fs from 'node:fs'; import { play, PEOPLE } from './play.js';
// Stops early once a version is clearly outside the range
const rate = (n, seed, up, who, m, day, lo, hi) => { let f = 0, k = 0; while (k < m) { f += play(n, up, PEOPLE[who], k++ + 50, seed, day, 1 / 60).fed; if (k >= 4 && ((f + m - k) / m < lo - .01 || f / m > hi + .01)) return f / k; } return f / m; };
function choose([i, day]) {
  const n = day ? 12 : i + 1, u = day ? 0 : Math.min(8, Math.floor((n - 1) * .4)), up = { grip: u, reach: u, tips: 0 }, [lo, hi] = day ? [.4, .8] : n === 1 ? [1, 1] : n === 2 ? [.9, 1] : n < 7 ? [.75, 1] : n < 16 ? [.6, .92] : [.55, .85]; let best = null;
  for (let t = 0; t < 8; t++) { const seed = (day ? 900001 : 13) + i * 7919 + t * 104729, a = rate(n, seed, up, 'regular', 10, day, lo, hi), b = a < lo - .15 ? 0 : rate(n, seed, up, 'expert', 4, day, .7, 1), miss = Math.max(0, lo - a) + Math.max(0, a - hi) * .5 + Math.max(0, .75 - b) * 2; if (!best || miss < best.miss) best = { seed, a, b, miss }; if (!miss) break; } return best;
}
if (!isMainThread) parentPort.on('message', j => parentPort.postMessage([j, choose(j)]));
else {
  const jobs = []; for (let i = 0; i < 60; i++) jobs.push([i, false]); for (let i = 0; i < 40; i++) jobs.push([i, true]); const S = [], D = [];
  await Promise.all([0, 1, 2, 3].map(() => new Promise(done => { const w = new Worker(new URL(import.meta.url)), next = () => { const j = jobs.pop(); if (j) w.postMessage(j); else { w.terminate(); done(); } }; w.on('message', ([[i, d], r]) => { (d ? D : S)[i] = r; next(); }); next(); })));
  fs.writeFileSync(new URL('../js/seeds.js', import.meta.url), `// Orders tested by tools/pick.js, so each one is known to be fair. DAYS is the pool for Today's special.\nexport const SEEDS = [${S.map(q => q.seed)}];\nexport const DAYS = [${D.map(q => q.seed)}];\n`);
  for (const [t, l] of [['orders', S], ['daily', D]]) console.log(t, 'regular', l.map(q => Math.round(q.a * 100)).join(' '), '\n   expert lowest', Math.round(100 * Math.min(...l.map(q => q.b))), 'missed target', l.map((q, i) => q.miss > .02 ? i + 1 : 0).filter(Boolean).join(' ') || 'none');
}
