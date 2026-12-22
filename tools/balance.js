// node tools/balance.js [runs]
// Plays many runs with bots of different skill, to see how long runs last and what pays.
// Each kind of player runs in its own process.
const { fork } = require('child_process');
const { Sim, Bot, TPS } = require('../js/sim.js');
const runs = +process.argv[2] || 30, only = process.argv[3];
const players = {
  'straight line': null,
  clumsy: { care: 0.3, greed: 99, every: 14, blunder: 0.35 },
  'dodger, never loops': { care: 1, greed: 99, every: 6, blunder: 0.05 },
  'loops one at a time': { care: 1, greed: 1, every: 6, blunder: 0.05 },
  'waits for 4': { care: 1, greed: 4, every: 6, blunder: 0.05 },
  'waits for 8': { care: 1, greed: 8, every: 6, blunder: 0.05 },
};
const mid = (a, q) => a.slice().sort((x, y) => x - y)[Math.floor((a.length - 1) * q)];
for (const [name, opt] of Object.entries(players)) {
  if (!only) { fork(__filename, [runs, name]); continue; }
  if (only !== name) continue;
  for (const aspect of [0.62, 1.4]) {
    const t = [], sc = [], c = [], l = [], ago = [];
    for (let i = 0; i < runs; i++) {
      const s = new Sim({ aspect, seed: i + 1 });
      const b = opt && new Bot({ ...opt, seed: i + 99 });
      while (!s.dead && s.tick < 600 * TPS) { s.step(b ? b.think(s) : null); s.events.length = 0; }
      t.push(s.tick / TPS); sc.push(s.score); c.push(s.caught); l.push(s.bestLoop); if (s.dead) ago.push(s.dead.ago);
    }
    console.log(name.padEnd(20), aspect < 1 ? 'phone  ' : 'desktop',
      `secs ${[0.1, 0.5, 0.9].map(q => mid(t, q).toFixed(0)).join('/')}`.padEnd(18),
      `score ${[0.1, 0.5, 0.9].map(q => mid(sc, q)).join('/')}`.padEnd(26),
      `caught ${mid(c, 0.5)}  best loop ${mid(l, 0.5)}/${Math.max(...l)}  ago ${ago.length ? mid(ago, 0.5).toFixed(1) : '-'}s`);
  }
}
