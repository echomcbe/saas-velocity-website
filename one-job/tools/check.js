// node tools/check.js : every job is played at every level and pace, once well and once by doing nothing.
global.window = global; require('../js/draw.js'); require('../js/jobs.js');
const { JOBS, Shift } = window.OneJobs; const rng = a => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
let bad = 0;
for (const j of JOBS) {
  const res = [];
  for (let L = 0; L <= 5; L++) { let w = 0, idle = 0, n = 0, time = 0; for (const pace of [1, 1.5, 2.1]) for (let k = 0; k < 30; k++) { n++;
    const run = play => { const s = new Shift(j, rng(k * 97 + L * 7 + 1), L), p = { x: 180, y: 300, down: false }, dt = (1 / 60) * pace; let g = 0; while (!s.s.done && g++ < 2000) { if (play) s.auto(dt, p); s.step(dt, p); } return s; };
    const a = run(true); if (a.s.done > 0) { w++; time += a.s.time / a.t; } if (run(false).s.done > 0) idle++; }
    res.push([Math.round((100 * w) / n), Math.round((100 * idle) / n), time / Math.max(1, w)]); }
  const low = Math.min(...res.map(q => q[0])), idle = res.map(q => q[1]); const ok = low >= 90; if (!ok) bad++;
  console.log((ok ? 'ok  ' : 'FIX ') + j.id.padEnd(10), 'won by level', res.map(q => String(q[0]).padStart(3)).join(' ') + '%', ' doing nothing', idle.map(q => String(q).padStart(3)).join(' ') + '%', ' time used', Math.round(100 * res[0][2]) + '%');
}
console.log(JOBS.length, 'jobs,', bad ? bad + ' need fixing' : 'all can be won at every level'); process.exit(bad ? 1 : 0);
