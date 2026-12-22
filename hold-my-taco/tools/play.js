// node tools/play.js : robot players of different skill fill many orders, to check that each is fair, beatable and worth playing well.
import { Worker, isMainThread, parentPort } from 'node:worker_threads';
import { makeOrder, rng } from '../js/order.js'; import { Shift, slide, FOLD, HUMP } from '../js/shift.js';
const DT = 1 / 120, { abs, min, max } = Math;
// Look 1.5 seconds ahead for one plan: keep doing this for `wait`, let go for `off`, then hold.
function guess(g, off, wait) {
  let score = -off * .6; const S = .05, l = []; for (const q of g.things) if ((q.state === 'road' && q.d < g.v * 1.7) || q.state === 'taco') l.push({ q, u: q.u, v: q.v, d: q.d, t: q.state === 'taco', out: false, s: g.slip(q), c: g.drag(q) }); let k = g.k;
  for (let t = 0; t < 1.6; t += S) { const hold = t < wait ? g.hold : t >= wait + off; k += ((hold ? FOLD : HUMP) - k) * min(1, S * 13); for (const o of l) { if (o.out) continue; slide(o, k, o.s, o.c, S); if (!o.t) { o.d -= g.v * S; if (o.d < g.front) { if (abs(o.u) < g.reach) o.t = true; else o.out = true; } } if (abs(o.u) > 1) o.out = true; } }
  for (const o of l) { const w = { want: 1, star: 5, hate: -5, bomb: -6, coin: .3, sauce: 1.5 }[o.q.kind]; if (o.out) continue; if (o.t) score += w; else score += w * .35 * (1 - abs(o.u) * .5); } return score;
}
const PLANS = [0, .16, .26, .36, .48, .62, .8];
export function play(n, up, [react, shaky, blind, every], salt = 1, seed, daily, DT = 1 / 120) {
  const g = new Shift(makeOrder(n, seed, daily), up), r = rng(salt * 977 + n); let think = .5, until = -1, from = 1e9, hold = true, s = 0;
  while (!g.done && s++ < 90 / DT) { if ((think -= DT) <= 0 && g.time > until) { think = every * (.7 + r() * .6); if (r() > blind) { let best = -1e9, off = 0; for (const p of PLANS) { const q = guess(g, p, react * .5) + (r() - .5) * shaky * 3; if (q > best) { best = q; off = p; } } if (off) { from = g.time + react * (.7 + r() * .6); until = from + max(.08, off + (r() - .5) * shaky); } } } hold = !(g.time >= from && g.time < until); g.step(DT, hold); }
  return g;
}
export const PEOPLE = { 'always holds': null, 'first try': [.36, .3, .45, .3], regular: [.25, .16, .2, .2], expert: [.12, .05, .03, .1] };
const GROUPS = [[1, 1], [2, 2], [3, 3], [4, 6], [7, 10], [11, 15], [16, 25], [26, 40]];
function group(who, [a, b]) {
  const how = PEOPLE[who], med = a => a.sort((x, y) => x - y)[a.length >> 1], pc = x => String(Math.round(100 * x)).padStart(3) + '%', l = [], m = max(4, Math.floor(20 / (b - a + 1))); let worst = 1, at = a;
  for (let n = a; n <= b; n++) { const u = min(10, Math.floor((n - 1) * .5)), up = { grip: u, reach: u, tips: 0 }; let f = 0; for (let k = 0; k < m; k++) { let g; if (how) g = play(n, up, how, k); else { g = new Shift(makeOrder(n), up); while (!g.done) g.step(DT, true); } l.push(g); f += g.fed; } if (f / m < worst) { worst = f / m; at = n; } }
  const avg = f => Math.round(l.reduce((s, g) => s + f(g), 0) / l.length);
  return { who, fed: l.filter(g => g.fed).length / l.length, worst, text: `order ${a}-${b}`.padEnd(12) + ` fed ${pc(l.filter(g => g.fed).length / l.length)} (hardest ${pc(worst)}, order ${at})  ruined ${pc(l.filter(g => g.ruined).length / l.length)}  bites ${avg(g => g.bites)} of ${avg(g => g.order.good)}, needs ${avg(g => g.order.need)}  lost ${avg(g => g.lost)}  shook off ${avg(g => g.shed)} of ${avg(g => g.order.bad)}  stars ${(l.reduce((s, g) => s + g.stars, 0) / l.length).toFixed(1)}  coins ${med(l.map(g => g.prize))}  ${med(l.map(g => g.time)).toFixed(0)}s` };
}
if (!isMainThread && process.argv[1].endsWith('play.js')) parentPort.on('message', ([i, who, r]) => parentPort.postMessage([i, group(who, r)]));
else if (process.argv[1].endsWith('play.js')) {
  const jobs = []; for (const who in PEOPLE) for (const r of GROUPS) jobs.push([jobs.length, who, r]); const out = Array(jobs.length), queue = [...jobs].reverse();
  await Promise.all([0, 1, 2, 3].map(() => new Promise(done => { const w = new Worker(new URL(import.meta.url)), next = () => { const j = queue.pop(); if (j) w.postMessage(j); else { w.terminate(); done(); } }; w.on('message', ([i, r]) => { out[i] = r; next(); }); w.on('error', e => { throw e; }); next(); })));
  let last = '', bad = []; out.forEach((o, i) => { if (o.who !== last) console.log('\n' + (last = o.who)); console.log(o.text); const g = i % GROUPS.length; if (o.who === 'always holds' && o.fed > 0) bad.push('holding the whole time wins'); if (o.who === 'first try' && g === 0 && o.fed < .85) bad.push('the first order is too hard'); if (o.who === 'regular' && o.fed < .5) bad.push(`orders ${GROUPS[g]} too hard for a regular player`); if (o.who === 'expert' && o.worst < .5) bad.push(`an order in ${GROUPS[g]} is nearly impossible`); });
  console.log(bad.length ? '\nPROBLEMS\n' + bad.join('\n') : '\nEvery order is fair.'); process.exit(bad.length ? 1 : 0);
}
