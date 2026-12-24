// Team battles: three rings against three on the Round, a stone floor inside a giant ring that rises over the land.
//
// FOR OTHER BUILDERS
//   await arena.startTeam({mine:[uid, uid, uid], foe:{name, npc?, title?, say?, rings:[{id, level?, up?, moves?, trinkets?}], skill:1..3, style?}, rules})  -> {won, draw, why, time, tally} or null when it cannot start
//     rules: {size 1..3, level:'even' everybody at your best level (default) | 'match' everybody at 50 and fully grown | 'own' as they are, time seconds, pos:{x,y,z} place it rises from, title, again:false no second try, legends, seed}
//   arena.fight(id, [uids])        one of arena.rivals (village champions, the league, a stranger's team, echoes of friends)
//   arena.rivals                   [{id, name, title, rings:[ids], cls?, npc?, open, why, won}]     arena.champions = how many village champions you have beaten     arena.league = steps climbed (0..12)
//   arena.exportTeam([uids])       '' or a short code with the three rings, their moves, trinkets and your way of fighting. Nothing about the person.
//   arena.importTeam(code)         {ok:true, name, rings, style, rules} (give it to startTeam as foe) or {ok:false, why:'plain sentence'}. Never throws.
//   arena.match                    null, or {engine (js/arena/engine.js Match, read only), me:0, view, title}. While it is there nothing else should take the keys or start a fight.
//   arena.giveUp()
//   Legendaries that have risen may show it (rings: [{id, risen: true}]): stronger, with their seventh attack, but both sides are brought to the same total (engine.js, liftOf).
//   The four mythical beings, Aeonyx the First Ring among them, never take part (js/arena/fair.js). Three rings, one legendary, 8 points of trinkets, tempering evened out.
//   Events: 'match:start {me, title, foe}', 'match:swap {side, id}', 'match:say {text, cls}', 'match:end {won, result:{foe, tally, reward, draw, why, time}}', 'champion {cls, npc, first}', 'league {step, of, name}', and the normal 'reaction'
// Inside: engine.js decides, brain.js plays, net.js connects (hands, computer, recording, friend over a line), stage.js and round.js show it, hud.js adds moves and choices, code.js + fair.js check, league.js knows people.
import { DT, IN, Match, dirBits, reactionOn, stageAt, isRisen } from './engine.js';
import { movesOf } from '../combat/moves.js';
import { Session, Hands, Ai } from './net.js';
import { pack, unpack, Habits } from './code.js';
import { barred, refusal, trim, polite } from './fair.js';
import { LEAGUE, PRIZE, skillAt, championSkill, rivalSkill, drawTeam } from './league.js';
import { Stage } from './stage.js';
import { ArenaHud } from './hud.js';
import { wrap } from './fixed.js';
import { REGIONS } from '../world/layout.js';

const KEYS = [['ability1', IN.A1], ['ability2', IN.A2], ['ability3', IN.A3], ['ability4', IN.A4], ['transform', IN.FIN], ['swap1', IN.S1], ['swap2', IN.S2], ['swap3', IN.S3], ['dodge', IN.DODGE], ['jump', IN.JUMP], ['attack', IN.ATTACK], ['guard', IN.GUARD]];
const LEVELS = { even: 'Same level for everybody', match: 'Level 50 for everybody, fully grown', own: 'Every ring as it is' };

export class Arena {
  constructor(g) { this.g = g; this.match = null; this.balance = {}; this.style = {}; this.likes = {}; this.league = 0; this.champs = {}; this.rivalMet = 0; this.echoes = []; this.count = { won: 0, lost: 0 }; this.stage = null; this.hud = new ArenaHud(g); this.timers = []; this.offs = []; this.acc = 0; this.near = []; this.nearT = 0; this.told = -99; this.training = null; }

  async init() {
    const g = this.g; this.stage = new Stage(g); if (g.data?.balance?.creatures) this.balance = g.data.balance; else try { const r = await fetch('data/balance.json'); if (r.ok) this.balance = await r.json(); } catch (e) { /* without corrections it still works */ }
    if (!g.data.byId) g.data.byId = Object.fromEntries((g.data.creatures || []).map((c) => [c.id, c]));
    g.save?.slice?.('arena', () => ({ style: this.style, likes: this.likes, league: this.league, champs: this.champs, rivalMet: this.rivalMet, echoes: this.echoes, count: this.count }), (s) => { this.style = s.style || {}; this.likes = s.likes || {}; this.league = Math.min(12, s.league || 0); this.champs = s.champs || {}; this.rivalMet = s.rivalMet || 0; this.echoes = (s.echoes || []).filter((c) => typeof c === 'string').slice(0, 8); this.count = { won: 0, lost: 0, ...s.count }; });
    this.hud.onQuit = () => this.giveUp();
    try { const { Training } = await import('../rings/training.js'); this.training = g.training = new Training(g); this.training.init(); } catch (e) { console.error('training: ' + (e?.stack || e)); }
    const menu = (name) => setTimeout(() => { const M = this.match, on = name === 'pause' && this.g.ui?.current === 'pause' && !!M?.live && M.engine.phase !== 'over'; this.hud.pause(on); }, 0); this.offs.push(g.bus.on('menu:open', (e) => menu(e?.name)), g.bus.on('menu:close', () => menu(null)));
  }

  // ---------- teams and codes ----------
  get champions() { return Object.keys(this.champs).length; }
  ring(u) { return typeof u === 'object' && u ? u : this.g.rings?.get?.(u) || this.g.rings?.owned?.find((r) => r.uid === u) || null; }
  spec(r) { const t = r.trinkets || this.g.rings?.trinketsOf?.(r.uid) || []; return { id: r.id, uid: r.uid, level: r.level || 1, stage: Math.min(3, r.stage || 0) || undefined, risen: isRisen(this.g.data, r) || undefined, moves: r.moves?.length ? r.moves.map((m) => m?.id || m).filter((m) => movesOf(this.g.data.byId[r.id], isRisen(this.g.data, r)).some((q) => q.id === m)) : undefined, trinkets: t.map?.((q) => q?.id || q).filter(Boolean) || [] }; }
  /** Own rings, made fair: a mythical being stays home and the next best ring steps in. */
  own(uids, size) { const g = this.g, L = (uids || g.rings?.equipped || []).map((u) => this.ring(u)).filter((r) => r && g.data.byId[r.id]), out = []; let why = ''; for (const r of L) if (barred(g.data.byId[r.id], r.id)) why ||= polite(g.data.byId[r.id], r.id); else if (out.length < size && !out.some((o) => o.id === r.id)) out.push(r); if (why) { this.say(why); for (const r of [...(g.rings?.owned || [])].sort((a, b) => b.level - a.level)) if (out.length < size && !barred(g.data.byId[r.id], r.id) && !out.some((o) => o.id === r.id)) out.push(r); } return out.map((r) => this.spec(r)); }
  say(t, o) { if (this.g.time - this.told < 2 && this.last === t) return; this.told = this.g.time; this.last = t; this.g.ui?.toast?.(t, { icon: 'arena', ...o }); }
  exportTeam(uids) { const g = this.g, L = (uids || g.rings?.equipped || []).map((u) => this.ring(u)).filter(Boolean).map((r) => this.spec(r)); if (!L.length) return ''; const why = refusal(g.data, L.map((r) => ({ ...r, trinkets: [] }))); if (why) { this.say(why); return ''; } try { return pack(g.data, trim(g.data, L).rings, { ...this.style, moves: L.map((r) => this.likes[r.id] || [0.5, 0.5, 0.5, 0.5]) }); } catch (e) { return ''; } }
  importTeam(code) { const r = unpack(this.g.data, code); if (!r.ok) { if (code) this.say(r.why); return r; } if (!this.echoes.includes(r.code)) this.echoes = [r.code, ...this.echoes].slice(0, 8); return { ...r, title: 'Echo of a friend', rules: { level: 'match' }, echo: true }; }

  /** Everybody you can fight from the menu. */
  get rivals() {
    const g = this.g, out = [], V = g.data.villages || {}, seen = (v) => !!this.champs[v.cls] || !!g.ui?.wmap?.seen?.['village:' + (v.id || v.cls)] || !!g.query?.get('all'), inCity = !!g.ui?.wmap?.seen?.['city:lanternport'] || this.league > 0 || !!g.query?.get('all');
    for (const v of Object.values(V)) { const c = v?.champion; if (!c?.team) continue; const n = g.data.npcs?.[c.npc]; out.push({ id: 'champ:' + v.cls, npc: c.npc, cls: v.cls, name: n?.name || c.npc, title: `${v.village}: ${c.title || 'champion'}`, rings: c.team, open: seen(v), why: `Visit ${v.village} first`, won: !!this.champs[v.cls] }); }
    LEAGUE.forEach((l, i) => { if (i <= this.league + 1) out.push({ id: l.id, name: l.name, title: `Round League, step ${i + 1}: ${l.title}`, rings: l.rings, cls: g.data.byId[l.rings[0]]?.cls, open: inCity && i <= this.league, why: inCity ? `Beat ${LEAGUE[i - 1].name} first` : 'The league meets in Lanternport', won: i < this.league }); });
    const day = Math.floor(g.story?.day || 1); out.push({ id: 'stranger', name: 'A stranger', title: 'Three new rings every day', rings: drawTeam(g.data.creatures ? g.data : { creatures: Object.values(g.data.byId) }, day * 7919 + 5), open: true });
    for (const code of this.echoes) { const r = unpack(g.data, code); if (r.ok) out.push({ id: 'echo:' + code, name: r.name, title: 'Echo of a friend', rings: r.rings.map((q) => q.id), open: true }); } return out;
  }
  async fight(id, mine) {
    const g = this.g, q = this.rivals.find((r) => r.id === id); if (!q) return null; if (!q.open) { this.say(q.why); return null; } let r = null;
    if (id.startsWith('champ:')) return this.champion(id.slice(6), mine); if (id.startsWith('echo:')) { const t = unpack(g.data, id.slice(5)); return t.ok ? this.startTeam({ mine, foe: { ...t, title: 'Echo of a friend' }, rules: { level: 'match' } }) : null; }
    if (id === 'stranger') return this.startTeam({ mine, foe: { name: q.name, title: 'passing through', say: 'Nice evening for it.', rings: q.rings.map((x) => ({ id: x })), skill: 1.4 + Math.min(1.2, this.count.won * 0.05) }, rules: { level: 'even', prize: { washer: 20 } } });
    const i = LEAGUE.findIndex((l) => l.id === id), l = LEAGUE[i]; if (!l) return null; r = await this.startTeam({ mine, foe: { ...l, title: l.title, rings: l.rings.map((x) => ({ id: x })) }, rules: { level: 'match', title: `Round League, step ${i + 1}`, prize: i === this.league ? PRIZE(i) : { washer: 15 } } });
    if (r?.won && i === this.league) { this.league = i + 1; g.bus.emit('league', { step: this.league, of: 12, name: l.name }); this.say(this.league === 12 ? 'You are the champion of the Round.' : `${LEAGUE[this.league].name} is next.`, { icon: 'trophy', kind: 'good' }); } return r;
  }
  /** Village champions: their words come from data/villages.json. */
  async champion(cls, mine) {
    const g = this.g, v = Object.values(g.data.villages || {}).find((q) => q.cls === cls), c = v?.champion; if (!c || this.match) return null; const talk = async (l) => { if (!l?.length) return; try { if (g.story?.scenes?.run) await g.story.scenes.run(l, {}); } catch (e) { /* words are not worth a broken match */ } }; await talk(c.ask); const first = !this.champs[cls];
    const r = await this.startTeam({ mine, foe: { npc: c.npc, name: g.data.npcs?.[c.npc]?.name || c.npc, title: c.title, rings: c.team.map((id) => ({ id })), skill: championSkill(this.champions) }, rules: { level: 'even', title: `Champion of ${v.village}`, prize: first ? { washer: 80 + this.champions * 15, xp: 160 + this.champions * 40 } : { washer: 20 }, pos: this.at || undefined } }); if (!r) return null;
    if (r.won) { this.champs[cls] = (this.champs[cls] || 0) + 1; g.bus.emit('champion', { cls, npc: c.npc, first }); g.story?.touch?.(); } await talk(r.won ? c.won : c.lost); return r;
  }

  // ---------- one match from the first card to the last ----------
  async startTeam(o = {}) {
    const g = this.g, R = { size: 3, level: 'even', ...o.rules }; if (this.match || this.busy) return null; const size = Math.max(1, Math.min(3, R.size || 3)), mine = this.own(o.mine, size), foe = o.foe || {}, ids = new Set(); if (!mine.length) { this.say('You need a ring for that.'); return null; }
    let rings = (foe.rings || []).map((r) => (typeof r === 'string' ? { id: r } : { ...r })).filter((r) => g.data.byId[r.id] && !ids.has(r.id) && ids.add(r.id)); const no = rings.find((r) => barred(g.data.byId[r.id], r.id)); if (no) { this.say(polite(g.data.byId[no.id], no.id)); return null; } rings = rings.slice(0, size); if (!rings.length) return null;
    const friend = !!(foe.code || foe.echo), at = R.level === 'match' ? 50 : Math.max(...mine.map((r) => r.level)); let a = mine.map((r) => ({ ...r })); if (R.level !== 'match') for (const l of [a, rings]) for (const r of l) { if (R.level === 'even') r.level = Math.min(60, at + (r.up || 0)); else r.level ||= at; r.stage = l === rings ? r.stage || stageAt(r.level) : Math.max(r.stage || 1, stageAt(r.level)); }
    const cut = trim(g.data, a); a = cut.rings; if (cut.out.length) this.say(`Too many trinket points. ${cut.out.join(', ')} stays in your bag.`); const rules = { size, level: R.level === 'match' ? 'match' : 'own', at: 50, time: R.time || (size === 1 ? 120 : 240), items: false, legends: R.legends ?? (friend || R.level === 'match' ? 1 : 3), finisher: size > 1, trinkets: true }, why = refusal(g.data, a, rules.legends) || refusal(g.data, rings, rules.legends); if (why) { this.say(why); return null; }
    this.busy = true; const who = foe.npc && g.data.npcs?.[foe.npc], name = foe.name || who?.name || 'A friend', met = foe.npc === 'tamsin' ? this.rivalMet++ : 0, skill = foe.skill ?? (foe.npc === 'tamsin' ? rivalSkill(met) : 2); if (g.rings?.worn) await g.rings.unwear?.({ quick: true }); if (g.rings?.companion) await g.rings.recall?.({ quick: true }); g.player.lockTarget = null; const was = { controlled: g.player.controlled }; g.player.controlled = false;
    const p0 = g.player.pos, pos = { x: R.pos?.x ?? p0.x, y: R.pos?.y ?? p0.y, z: R.pos?.z ?? p0.z }; let out = null, turn = 0; try { for (;;) { out = await this.one({ a, b: rings, rules, pos, skill, style: foe.style, seed: ((R.seed ?? Math.floor(g.time * 977) + 1) + turn * 7919) >>> 0, name, foe, title: R.title || (size === 1 ? 'One against one' : 'Three against three'), note: LEVELS[R.level] || LEVELS.even, prize: turn && out?.won ? null : R.prize, again: R.again !== false, friend }); turn++; if (!out?.again) break; } } catch (e) { console.error('arena: ' + (e?.stack || e)); this.stage.close(); this.hud.close(); this.match = null; g.ui?.fade?.(false); } finally { this.busy = false; g.player.controlled = was.controlled !== false; }
    return out;
  }
  async one(o) {
    const g = this.g, ui = g.ui, S = this.stage, F = this.wait.bind(this); ui?.fade?.(true, 0.35); g.audio?.play?.('match_open'); await F(0.4); const engine = new Match({ data: g.data, balance: this.balance, teams: [{ rings: o.a }, { rings: o.b }], rules: o.rules, seed: o.seed, watch: true }), hands = (this.hands = new Hands()), ai = new Ai(1, { skill: skillAt(o.skill), seed: o.seed ^ 0x5bd1, style: o.style }), habits = new Habits(0);
    const view = this.makeView(engine, o), M = (this.match = { engine, me: 0, view, title: o.title, session: new Session(engine, [hands, ai]), habits, live: false }); this.acc = 0; this.over = null; this.hud.versus(view); ui?.fade?.(false, 0.35); const t0 = performance.now();
    S.side = 0; await S.open(engine, o.pos, { npc: o.foe.npc, yaw: o.yaw || 0 }); if (this.match !== M) return null; await F(Math.max(0, 2.2 - (performance.now() - t0) / 1000)); this.hud.open(); S.opening(engine.rules.intro); M.live = true; g.audio?.music?.('duel'); g.bus.emit('match:start', { me: 0, title: o.title, foe: o.name }); g.audio?.play?.('bell');
    await new Promise((done) => { this.over = done; }); this.over = null; const r = engine.result, won = r.winner === 0, draw = r.winner < 0, tally = { ...engine.sides[0].tally }; M.live = true; this.count[won ? 'won' : 'lost']++; this.style = habits.style(this.style); engine.sides[0].team.forEach((f, i) => { const l = habits.likes(i); if (l.some((q) => q > 0)) this.likes[f.id] = l; });
    let reward = null; if (won && o.prize) { reward = {}; if (o.prize.washer) { reward.washer = o.prize.washer; if (g.story?.give) g.story.give('washer', o.prize.washer); } if (o.prize.xp) for (const q of o.a) if (q.uid != null) g.rings?.gainXp?.(q.uid, o.prize.xp); }
    S.finale(won, r.winner); await F(won ? 0.9 : 0.6); g.audio?.music?.(won ? 'victory' : 'explore'); g.bus.emit('match:end', { won: draw ? null : won, result: { foe: o.name, tally, reward, draw, why: r.why, time: r.time } }); const line = won ? o.foe.won : o.foe.lost; if (typeof line === 'string') this.say(`${o.name}: ${line}`, { icon: 'person' });
    await F(1.6); const pick = await this.hud.buttons(o.again ? (won ? [['leave', 'Go on', 'check'], ['again', 'Once more', 'versus']] : [['again', 'Try again', 'versus'], ['leave', 'Leave', 'close']]) : [['leave', 'Go on', 'check']]); ui?.fade?.(true, 0.35); await F(0.4); if (ui?.battle?.n?.won) ui.battle.n.won.classList.remove('on'); S.close(); this.hud.close(); this.match = null; ui?.fade?.(false, 0.5); if (pick !== 'again') g.audio?.music?.('explore');
    return { won, draw, why: r.why, time: r.time, score: r.score, tally, again: pick === 'again' };
  }
  giveUp() { const m = this.match; if (m?.live && m.engine.phase !== 'over') m.engine.giveUp(0); }

  // ---------- every frame ----------
  wait(s) { return new Promise((done) => { if (s <= 0) done(); else this.timers.push({ t: s, done }); }); }
  update(dt) {
    const g = this.g, real = Math.min(0.1, g.dt || dt || 0); for (let i = this.timers.length - 1; i >= 0; i--) if ((this.timers[i].t -= real) <= 0) this.timers.splice(i, 1)[0].done(); const M = this.match; if (!M) { this.training?.update(dt); return this.around(real); } if (!M.live) return; this.hud.poll();
    const E = M.engine, S = this.stage; if (E.phase !== 'over') { this.read(E, M); this.acc += Math.min(0.12, real) * S.pace(real); let n = 0; while (this.acc >= DT && n++ < 5) { this.acc -= DT; S.mark(); const s = E.phase === 'over' ? false : M.session.step(); if (s) M.habits.see(E, M.session.tape[0][M.session.tape[0].length - 1]); this.tell(E, S); if (!s) break; } if (n >= 5) this.acc = 0; } else { S.mark(); this.acc = 0; S.pace(real); if (this.over) this.over(); }
    S.update(real * (S.slow > 0 ? S.rate : 1), Math.min(1, this.acc / DT)); this.fill(M.view, E); this.hud.update(M.view);
  }
  /** Keys become one input. Walking is seen from the camera; a key pressed between two steps is not lost. */
  read(E, M) {
    const I = this.g.input, H = this.hands; if (!I) return; if (E.phase === 'intro') { H.now = I.hit('jump') || I.hit('attack') || I.hit('interact') ? IN.READY : H.now & IN.READY; return; } let b = 0; const l = Math.hypot(I.move.x, I.move.y); if (I.enabled && l > 0.25) b |= dirBits(wrap(this.stage.camYaw - this.stage.yaw + 0 - Math.atan2(I.move.x, I.move.y))); for (const [a, bit] of KEYS) { if (I.is(a)) b |= bit; if (I.hit(a)) H.tap |= bit; } H.now = b;
  }
  tell(E, S) {
    const L = E.events, g = this.g; for (let i = 0; i < L.length; i++) { const e = L[i]; try { S.show(e); } catch (x) { if (!this.oops) { this.oops = true; console.error('arena view: ' + (x?.stack || x)); } }
      const say = (text, cls) => g.bus.emit('match:say', { text, cls }); switch (e.t) {
        case 'go': say('Go!', 'light'); g.audio?.play?.('go'); break; case 'swap': g.bus.emit('match:swap', { side: e.side, id: e.a.id }); break; case 'enter': if (e.forced) g.bus.emit('match:swap', { side: e.side, id: e.a.id }); break; case 'cast': if (e.a.side === 0) this.hud.said(e.move.name, e.a.cls); break; case 'reaction': if (e.from?.side === 0 || e.from === undefined) say(e.name, e.cls); break;
        case 'finisher': say(e.move?.name || 'Together', e.a.cls); break; case 'last': say(e.side === 0 ? 'Your last ring' : 'Their last ring', E.sides[e.side].active.cls); g.audio?.music?.('duel_last'); g.audio?.play?.('heartbeat'); break; case 'faint': g.audio?.play?.('crowd'); break; case 'over': say(E.result.why === 'time' ? 'Time' : E.result.why === 'gave up' ? 'The match is over' : 'Finished', 'light'); g.audio?.play?.('bell'); break; } } L.length = 0;
  }
  /** The numbers of the screen, always the same objects. */
  makeView(E, o) {
    const side = (s, name, title, say) => ({ name, title, say, rings: s.team.map((f) => ({ id: f.id, name: f.name, cls: f.cls, stage: f.risen ? 'r' : f.stage, level: f.level, slot: f.slot, hp: 1, gray: 0, energy: 1, alive: true, hint: '' })), active: 0, meter: 0, wait: 0, whole: 8 }), v = { phase: 'intro', clock: E.clock, note: o.note, title: o.title, sides: [side(E.sides[0], 'You', '', ''), side(E.sides[1], o.name, o.foe.title || '', typeof o.foe.say === 'string' ? o.foe.say : '')], moves: [], great: null, choose: null }; v.pool = { great: { cls: '', name: '', k: 0 }, moves: [0, 1, 2, 3].map(() => ({ id: '', name: '', kind: '', cls: '', cost: 0, wait: 0, whole: 1, poor: false, hot: false })), choose: { left: 1, cards: [] } }; return v;
  }
  fill(v, E) {
    v.phase = E.phase; v.clock = E.clock; for (let i = 0; i < 2; i++) { const s = E.sides[i], q = v.sides[i], o = E.sides[1 - i].active; q.active = s.slot; q.meter = s.meter / 100; q.wait = Math.max(0, s.cool); if (q.wait > q.whole || q.wait <= 0) q.whole = Math.max(q.wait, 1); for (let k = 0; k < s.team.length; k++) { const f = s.team[k], r = q.rings[k]; r.hp = f.hp / f.maxHp; r.gray = f.gray / f.maxHp; r.energy = f.energy / 100; r.alive = f.alive; if (i === 0) r.hint = o.alive && f.alive ? reactionOn(o, f.cls, false)?.name || '' : ''; } }
    const s = E.sides[0], a = s.active, foe = E.sides[1].active; v.moves.length = a.kit.length; for (let i = 0; i < a.kit.length; i++) { const m = a.kit[i], q = (v.moves[i] = v.pool.moves[i]); q.id = m.id; q.name = m.name; q.kind = m.kind; q.cls = a.cls; q.cost = m.cost; q.wait = Math.max(0, a.cds[i]); q.whole = a.cdMax[i] || 1; q.poor = a.energy < m.cost; q.hot = !q.poor && q.wait <= 0 && foe.alive && m.power > 0 && !!foe.marks && !!reactionOn(foe, a.cls, false); }
    if (E.rules.finisher) { const f = (v.great = v.pool.great); f.cls = a.cls; f.name = a.fin.name; f.k = s.meter / 100; } if (E.phase === 'ko' && !a.alive && s.pick < 0) { const c = v.pool.choose; if (!v.choose) { c.cards = v.sides[0].rings.filter((r) => r.alive); c.whole = Math.max(0.1, E.phaseT); for (const r of c.cards) { const e = E.effect(r.cls, foe), b = E.effect(foe.cls, s.team[r.slot]); r.good = Math.sign(Math.round((e - b) * 20)); } if (c.cards.length > 1) v.choose = c; } c.left = E.phaseT / c.whole; } else v.choose = null;
  }

  // ---------- out in the world: practice rings in the villages, the league in the city ----------
  around(dt) {
    if ((this.nearT -= dt) > 0) return; this.nearT = 1.5; const g = this.g, p = g.player; if (!p?.addInteract || !p.pos) return; const want = new Map(); for (const s of g.world?.places?.spots?.('ring') || []) { if (Math.hypot(s.x - p.pos.x, s.z - p.pos.z) > 60) continue; const v = Object.values(g.data.villages || {}).find((q) => q.id === s.place || q.region === s.place || q.cls === s.cls), c = v?.champion; if (c) want.set('ring:' + v.cls, { pos: s, text: `Challenge ${g.data.npcs?.[c.npc]?.name || c.npc}`, icon: 'versus', fn: () => { this.at = { x: s.x, y: s.y, z: s.z }; this.champion(v.cls, null).finally(() => { this.at = null; }); } }); }
    const c = REGIONS.lanternport?.site; if (c && Math.hypot(c.x - p.pos.x, c.z - p.pos.z) < 60) { const l = LEAGUE[Math.min(11, this.league)]; want.set('league' + this.league, { pos: { x: c.x, y: g.world.groundAt(c.x, 999, c.z), z: c.z }, text: this.league < 12 ? `Round League: ${l.name}` : 'Round League: once more', fn: () => this.fight(l.id, null) }); }
    for (const q of [...this.near]) if (!want.has(q.k)) { q.off?.(); this.near.splice(this.near.indexOf(q), 1); } for (const [k, w] of want) if (!this.near.some((q) => q.k === k)) this.near.push({ k, off: p.addInteract({ pos: { x: w.pos.x, y: w.pos.y, z: w.pos.z }, r: 3.4, text: w.text, when: () => !this.match && !this.busy && !g.combat?.inFight && !g.combat?.boss && (g.rings?.owned?.length || 0) > 0, fn: w.fn }) });
  }
  dispose() { this.training?.dispose(); for (const f of this.offs) f?.(); this.offs.length = 0; for (const q of this.near) q.off?.(); this.near.length = 0; this.stage?.dispose(); this.hud.dispose(); }
}
