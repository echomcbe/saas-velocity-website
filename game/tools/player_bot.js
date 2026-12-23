// player_bot.js: plays the story with the same stick and buttons a person has, and writes down where it hurts.
// In a page started by tools/play.mjs:
//   const { Bot } = await import('/tools/player_bot.js'); const b = new Bot(game, run, shot); return await b.play({ minutes: 6, real: 60, until: 'm04' });
// minutes: play time; real: seconds of computer time; until: stop when this quest is done; shots: a name for pictures (null: none).
// The report: when each step was reached, where it got stuck, how fights went, errors.
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), num = (v) => Math.round(v * 10) / 10;

export class Bot {
  constructor(g, run, shot) {
    this.g = g; this.run = run; this.shot = shot; this.t = 0; this.steps = []; this.stuck = []; this.fights = []; this.notes = []; this.side = 1; this.fight = null; this.k = 0; this.low = 1;
    g.bus.on('hit', (e) => { const f = this.fight; if (!f || !e) return; const mine = e.from && this.mine(e.from); if (mine) { f.hits++; f.dealt += e.amount || e.dmg || 0; } else { f.taken += e.amount || e.dmg || 0; f.got++; } });
    g.bus.on('team:down', () => { this.fight && (this.fight.lost = true); this.say('team down'); }); g.bus.on('player:down', () => this.say('player down'));
  }
  say(t) { this.notes.push([num(this.t), t]); }
  mine(a) { const g = this.g; return a === g.player || a === g.combat?.me || a.team === (g.combat?.me || g.player).team; }
  async wait(s) { this.t += s; await this.run(s, 30); }
  async tap(a, s = 0.07) { const I = this.g.input; I.setAction(a, true); await this.wait(s); I.setAction(a, false); await this.wait(0.04); }
  /** Pushes the stick towards a place in the world, whatever the camera does. */
  push(p, turn = 0, len = 1) {
    const g = this.g, me = g.player.pos, c = g.camera, f = new c.position.constructor(); c.getWorldDirection(f); f.y = 0; f.normalize(); let x = p.x - me.x, z = p.z - me.z; const l = Math.hypot(x, z) || 1; x /= l; z /= l; const C = Math.cos(turn), S = Math.sin(turn);[x, z] = [x * C - z * S, x * S + z * C];
    g.input.stick.y = (x * f.x + z * f.z) * len; g.input.stick.x = (x * -f.z + z * f.x) * len; // the view turns after the walker, like a person's hand
    const side = x * -f.z + z * f.x, ahead = x * f.x + z * f.z; g.input.look.x += Math.max(-14, Math.min(14, Math.atan2(side, ahead) * 16));
  }
  still() { const I = this.g.input; I.stick.x = I.stick.y = 0; I.setAction('sprint', false); }
  target() { const S = this.g.story, id = S.tracked; if (!id || S.quests[id]?.state === 'done') return null; const o = S.objectiveOf(id); return o ? { ...o, step: S.quests[id].step, goal: this.goal(id) } : null; }
  goal(id) { const S = this.g.story, q = S.quests[id], st = S.byId[id].steps[q.step]; if (!st) return null; const G = st.goals || [st.goal]; for (let i = 0; i < G.length; i++) { const n = G[i].n && !['go', 'talk', 'use', 'beat', 'level'].includes(G[i].do) ? G[i].n : 1; if ((q.p[i] || 0) < n) return G[i]; } return G[0]; }

  async talk() { // words on the screen: read a moment, go on, take the first answer
    const g = this.g, T = g.ui.talk; this.still(); if (T?.choosing) { await this.wait(0.3); T.choose(this.k++ % (T.job?.o.choices.length || 1)); await this.wait(0.2); return; } if (T?.asking) { T.answer(true); await this.wait(0.2); return; }
    if (T?.on) { await new Promise((r) => setTimeout(r, 60)); await this.tap('interact'); } else await this.wait(0.25);
  }
  async battle() {
    const g = this.g, C = g.combat, me = C.me || g.player; let foe = C.foe && C.alive?.(C.foe) ? C.foe : C.nearestFoe?.(me, 30); if (!foe) { await this.wait(0.2); return; }
    if (!this.fight) { this.fight = { at: num(this.t), foe: foe.id || foe.name || '?', level: foe.level || foe.fight?.level, as: g.player.mode, hits: 0, got: 0, dealt: 0, taken: 0, dodged: 0 }; this.say('fight with ' + this.fight.foe); if (this.shots) await this.shot(this.shots + '_fight' + this.fights.length); await this.tap('lock'); }
    const d = flat(foe.pos, me.pos) - (foe.radius || 0.5), A = foe.fight?.act || foe.fight?.A || foe.fight?.action; const warned = A && A.phase === 'wind' && A.t > (A.w || 0.5) * 0.55;
    if (warned && d < 7 && Math.random() < 0.75) { this.push(foe.pos, Math.PI / 2 * this.side); await this.tap('dodge'); this.side = -this.side; this.fight.dodged++; await this.wait(0.12); return; }
    if (d > 2.6) { this.push(foe.pos); await this.wait(0.12); if (d > 5 && Math.random() < 0.3) await this.tap('ability' + (1 + (this.k++ % 3))); return; }
    this.push(foe.pos, 0, 0.25); const r = Math.random(); await this.tap(r < 0.62 ? 'attack' : 'ability' + (1 + (this.k++ % 4))); if (g.player.mode === 'human' && Math.random() < 0.1) await this.tap('wear');
  }
  async walk(p, r = 2.2) {
    const g = this.g, me = g.player.pos, d = flat(p, me); if (d < r) { this.still(); return true; }
    if (!this.leg || flat(this.leg.to, p) > 6) this.leg = { to: { x: p.x, z: p.z }, from: num(this.t), d, best: d, at: this.t, turn: 0 }; const L = this.leg; if (d < L.best - 0.8) { L.best = d; L.at = this.t; if (L.turnEnd < this.t) L.turn = 0; }
    g.input.setAction('sprint', d > 14); if (this.t - L.at > 2.5 && !(L.turnEnd > this.t)) { L.n = (L.n || 0) + 1; L.turn = (L.n % 2 ? 1 : -1) * (0.7 + 0.35 * Math.min(4, L.n >> 1)); L.turnEnd = this.t + 1.2 + 0.5 * L.n; if (L.n === 3) { this.stuck.push({ t: num(this.t), at: [me.x, me.y, me.z].map(num), to: [num(p.x), num(p.z)], left: num(d) }); if (this.shots) await this.shot(this.shots + '_stuck' + this.stuck.length); } await this.tap('jump'); }
    this.push(p, L.turnEnd > this.t ? L.turn : 0); await this.wait(0.2); return false;
  }
  async doGoal(o) {
    const g = this.g, S = g.story, G = o.goal || {}, p = o.pos; switch (G.do) {
      case 'throw': await this.tap('throw'); await this.wait(2.5); return; case 'wear': await this.tap('wear'); await this.wait(2.5); return;
      case 'swap': await this.tap('swap' + (1 + (this.k++ % 3))); await this.wait(1.2); return;
      case 'care': { const R = g.rings; g.survival?.feed?.(R.owned[0]?.uid); g.bus.emit('care', { kind: G.kind, uid: R.owned[0]?.uid }); this.say('care done by hand'); await this.wait(0.5); return; }
      case 'own': { const w = this.wild(); if (w) { if (await this.walk(w.pos, 3)) { await this.tap('attack'); await this.battle(); } } else { this.push({ x: g.player.pos.x + Math.sin(this.t / 9) * 40, z: g.player.pos.z + Math.cos(this.t / 9) * 40 }); await this.wait(0.3); } return; }
      case 'catch': case 'cook': case 'sleep': this.say('helped with ' + G.do); S.goals.count(G.do); await this.wait(0.5); return;
    }
    if (!p) { await this.wait(0.4); return; } const near = G.do === 'go' ? 1.5 : G.do === 'beat' ? 5 : 1.6;
    if (await this.walk(p, near)) { if (G.do === 'talk' || G.do === 'use' || G.do === 'find' || G.do === 'match') { await this.tap('interact'); await this.wait(0.3); if (!S.scenes.busy && (this.close = (this.close || 0) + 1) > 6) { this.close = 0; this.push(p, 1.3); await this.wait(0.5); this.still(); } } else await this.wait(0.3); } else if (S.focus && (G.do === 'talk' || G.do === 'use' || G.do === 'find') && flat(p, g.player.pos) < 4) await this.tap('interact');
  }
  wild() { const g = this.g; let b = null, bd = 90; for (const c of g.combat.fighters) { if (c === g.player || this.mine(c) || !c.fight || c.boss || c.fight.r?.fixed) continue; const d = flat(c.pos, g.player.pos); if (d < bd) { bd = d; b = c; } } return b; }

  async play({ minutes = 5, real = 60, until = null, shots = null } = {}) {
    const g = this.g, S = g.story, t0 = performance.now(); this.shots = shots; let last = '', since = 0, shown = 0;
    while (this.t < minutes * 60 && performance.now() - t0 < real * 1000) {
      if (until && S.done(until)) break; const o = this.target(), key = o ? o.id + ':' + o.step : '-';
      if (key !== last) { if (last) this.steps[this.steps.length - 1].took = num(this.t - since); last = key; since = this.t; this.leg = null; if (o) { this.steps.push({ t: num(this.t), step: key, text: o.text }); if (shots) await this.shot(`${shots}_${String(++shown).padStart(2, '0')}_${key.replace(':', '_')}`); } }
      this.low = Math.min(this.low, g.player.hp / (g.player.maxHp || 100)); if (S.scenes.busy || g.ui.talk?.on || g.ui.current === 'ask') { await this.talk(); continue; } if (g.player.alive === false) { this.still(); await this.wait(1); continue; }
      if (g.ui.current && g.ui.current !== 'hud') { this.say('page open: ' + g.ui.current); g.ui.back?.(); await this.wait(0.3); if (g.ui.current) await this.tap('interact'); continue; } if (g.rings?.busy) { await this.wait(0.3); continue; }
      if (g.combat?.inFight) { await this.battle(); continue; } if (this.fight) { this.fight.secs = num(this.t - this.fight.at); this.fights.push(this.fight); this.fight = null; this.still(); await this.wait(0.6); }
      if (o) await this.doGoal(o); else { this.still(); await this.wait(0.5); }
      if (this.t - since > 240 && o) { this.say('gave up on ' + key + ' and moved on'); S.advance(o.id); since = this.t; }
    }
    this.still(); const p = g.player.pos; return { played: num(this.t), real: Math.round((performance.now() - t0) / 1000), at: [p.x, p.y, p.z].map(num), steps: this.steps, stuck: this.stuck, fights: this.fights, notes: this.notes, lowest: num(this.low * 100) + ' %', rings: (g.rings?.owned || []).map((r) => r.id + ' ' + r.level), errors: (window.__errors || []).length };
  }
}
