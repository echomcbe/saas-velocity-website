// node tools/people.js : plays full runs with slow, shaky, human-like hands to see how long a shift lasts and which jobs are unfair.
global.window = global; require('../js/draw.js'); require('../js/jobs.js');
const { JOBS, Shift } = window.OneJobs; const rng = a => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const TIMED = new Set(['usb', 'park', 'burger', 'five', 'plant', 'phone']);          // jobs where people see the moment coming
const TYPES = [['new player', 0.34, 0.055, 15, 0.09], ['regular', 0.26, 0.035, 9, 0.03], ['very good', 0.2, 0.022, 6, 0.01]];
const pace = n => Math.min(2, 1 + n * 0.02), level = n => Math.min(5, Math.floor(n / 7));
function play(j, L, k, r, [, react, wob, aim, lapse]) {                     // real seconds: reaction, timing wobble, aim error in units, chance of misreading the order
  if (r() < lapse) return false; const gs = () => (r() + r() + r() - 1.5) * 1.15, s = new Shift(j, rng((r() * 1e9) | 0), L), a = { x: 180, y: 300, down: false }, q = [], p = { x: 180, y: 300, down: false }, dt = k / 60;
  const lag = Math.max(0, Math.round(60 * (TIMED.has(j.id) ? 0.03 + gs() * wob : ['coffee', 'baby', 'cat', 'sign', 'toast'].includes(j.id) ? react * 0.6 : react + gs() * 0.05))); let ex = gs() * aim, ey = gs() * aim, g = 0, wd = false;
  while (!s.s.done && g++ < 1500) { if (g > 60 * react * 0.8 || TIMED.has(j.id)) s.auto(dt, a); if (a.down && !wd) { ex = gs() * aim; ey = gs() * aim; } wd = a.down; q.push([a.x + ex, a.y + ey, a.down]); const o = q.length > lag ? q[q.length - 1 - lag] : [180, 300, false]; [p.x, p.y, p.down] = o; s.step(dt, p); }
  return s.s.done > 0;
}
const r = rng(7);
for (const T of TYPES) {
  const n = []; for (let i = 0; i < 400; i++) { let c = 0, miss = 0, won = 0, bag = []; while (miss < 3 && c < 400) { if (!bag.length) { bag = JOBS.slice(); for (let x = bag.length - 1; x > 0; x--) { const y = Math.floor(r() * (x + 1)); [bag[x], bag[y]] = [bag[y], bag[x]]; } } play(bag.pop(), level(c), pace(c), r, T) ? won++ : miss++; c++; } n.push(won); }
  n.sort((a, b) => a - b); console.log(T[0].padEnd(11), 'jobs before being fired: typical', n[200], ' unlucky', n[40], ' lucky', n[360]);
}
console.log('\nwin % for a regular player at start / job 20 / job 45'); const out = JOBS.map(j => [j.id, ...[0, 20, 45].map(c => { let w = 0; for (let i = 0; i < 200; i++) w += play(j, level(c), pace(c), r, TYPES[1]); return Math.round(w / 2); })]); out.sort((a, b) => a[3] - b[3]); console.log(out.map(o => `${o[0]} ${o.slice(1).join('/')}`).join('   '));
