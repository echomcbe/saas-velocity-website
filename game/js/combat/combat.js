// The battle system: who fights, who steers, actions and their hit shapes, wins and losses. The rules of a hit are in rules.js, flying and falling things in parts.js, looks, sound and the clock in show.js, keys in hands.js, swapping in team.js, brains in ai.js, bosses in boss.js.
//
// FOR OTHER BUILDERS
//   combat.me            the actor you fight as right now: game.player in human form, player.body while a ring is worn
//   combat.foe           the wild creature, boss or rival you are fighting (for the enemy bar), or null.   actor.fight.stag / .stagMax = stagger meter, actor.fight.stagT > 0 = open to punishment
//   combat.hud           the same object every frame: {who:'human'|'worn'|'companion', actor, abilities:[{move,cd,cdMax,k,can,why,hold 0..1}], finisher:{move,can,k}|null-ish, charge 0..1, guard, guardLeft 0..1, combo, trick:{name,text,k 0..1}|null, team:[{uid,id,cls,name,hp,energy,out,can,down,hint}], left 0..3, swapWait seconds}
//                        team[i].hint = name of the element reaction that ring would set off on the foe right now: worth a glow on its picture
//   combat.boss          null or {creature, name, title, cls, tier, phases:[{name, at}], phase, hp, max, stagger 0..1, staggered, state, arena:{pos, radius}, time, enraged, shell:null | {hp, max, needs, text, broken}}
//   combat.applyHit(actor, {power | amount, cls, from, kind, heavy, part:'head', at})   one hit from an arrow, a spear, a rock. Works on every actor: creatures, people, ordinary animals (js/wildlife), walls of a base. Returns the damage, 0 = missed
//   combat.damage(actor, {amount, cls, from})  direct loss of life;  combat.heal(actor, n);  combat.cast(actor, move, {dir, target});  combat.basic(actor);  combat.dodge(actor, dir)
//   combat.stats(id, level, stage, role) -> {maxHp, atk, def, spd};  combat.loadout(actor) -> its four moves (ring.moves, or actor.moveIds, or a good choice);  combat.effect(cls, targetClassOrActor) -> 0.6 | 1 | 1.6, times 1.3 soft / 0.75 tough when an actor is given
//   combat.trick(actor) -> {id, name, text} the special skill of that body;  REACTIONS in reactions.js and TIERS in tiers.js are plain tables for menus
//   combat.moveScale(actor)   0..1.3: how fast the actor may walk right now. Also written to actor.moveScale every frame. Player code multiplies its speed with it.
//   combat.engage(creature, target, {stay})  make a creature attack (stay: it keeps to that target, for raids on a base);  combat.calm(creature)  make it stop;  combat.danger  list of warned areas {shape,x,z,yaw,radius,length,angle,left,team}
//   combat.swap(slot)  quick change to ring 0..2 with a tag-in strike;  combat.team  the three rings of this fight (team.js);  trinkets, tempering and recut moves: mods.js;  combat.startBoss(creature, {tier 1..15, arena:{pos, radius}});  combat.registerBoss(id, () => import('./file.js'))  a module that exports `class Boss extends BossFight`
// TEAM BATTLES AND LATER MULTIPLAYER (js/arena)
//   combat.beginMatch({seed, arena:{pos, radius}, onFaint(actor, by), onSwap(actor, slot)})   from now on only actors you add take part, luck comes from the seed, nobody turns into a ring.   combat.endMatch()
//   combat.addFighter(actor, {team:'player' | any other word, controller:'human' | 'ai' | 'remote' | {update(dt)}, level, moves:[ids], skill 0..1, role:'duel'})   both sides use the same sheet (ROLE.duel).   combat.removeFighter(actor)
//   combat.controller(actor, ctrl) changes who steers and returns the controller. 'human' = this machine (the actor must be game.player or player.body so that the player code moves it), 'remote' -> hands.pad.set({x,z,aim,pitch,hold,tap,target}), 'ai' -> a Brain with .skill
//   onSwap gets the keys 5 6 7: bring the new creature in, addFighter it and call combat.tagIn(newActor) for the entrance strike.   Base parts: addFighter(wall, {team:'player', role:'thing'}) makes them attackable, they keep their own hp / maxHp.
// Extra events: 'status {actor,name,word,on,time}', 'stagger {actor,on,time}', 'guard {actor,perfect,broken}', 'dodge {actor,perfect}', 'counter {actor}', 'punish {actor,target}', 'reaction {id,name,text,target,from}', 'trick {actor,name}', 'swap {slot,from,to,actor}',
//   'fight:start {creature}', 'fight:end {won}', 'win {creature,uid,boss}', 'ability:no {move,why}', 'warn {actor,move,hard,time}', 'notice', 'order', 'shield', 'grab', 'trap'
import * as THREE from 'three';
import { clamp, angDiff, damp } from '../util.js';
import { HUMAN, GREAT_RING, TUNE, ROLE, RISEN, reach, statsFor, wildness, humanStats, comboFor, styleOf, loadoutFor, kindOf, seeded, FEEL } from './moves.js';
import { tierRow, tierFor } from './tiers.js';
import { trickOf, trickTick, DROP } from './tricks.js';
import { Mods, NO_MODS, TEMPER, recut } from './mods.js';
import { Rules } from './rules.js';
import { Parts } from './parts.js';
import { Show } from './show.js';
import { Bodies } from './bodies.js';
import { Giant, Riding, isGiant } from './giant.js';
import { Memories } from './memory.js';
import { Words } from './words.js';
import { Hands, LocalPad, RemotePad } from './hands.js';
import { Team, SWAP } from './team.js';
import { Brain } from './ai.js';
import { BossFight, BOSS_SCRIPTS } from './boss.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), W = new THREE.Vector3(), flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
const ONE = {}, face = (a, y) => { a.yaw = y; if (a.heading !== undefined) { a.heading = y; a.yawRate = 0; } }; // creatures steer by heading, so both must agree
const BODY = { glide: 1, swim: 0, climb: 0, path: 0 }, GLIDE = HUMAN.slice(0, 2).map((s) => ({ ...s, anim: 'reach', w: 0.16, r: 0.3 })); // `reach` moves one arm only
const HOLD_KIND = { claws: 'bite', hooves: 'charge', mass: 'slam', wings: 'dash', tide: 'dash', arms: 'slash', drift: 'bolt' };

/** Fighting state, kept on every actor as actor.fight */
class Fight {
  constructor(a) {
    this.a = a; this.role = 'wild'; this.r = ROLE.wild; this.key = ''; this.atk = 1; this.def = 1; this.spd = 7; this.harm = 1; this.clock = 1; this.tier = null; this.act = null; this.cds = {}; this.cdMax = {}; this.combo = 0; this.comboT = 0; this.same = 0; /* plain strikes in a row, see TUNE.dull */ this.freshT = 0; this.freshK = 0; /* a rested ring that has just come in */
    this.stag = 0; this.stagMax = 100; this.stagT = 0; this.stagLen = 0; this.stagRest = 0; this.poise = 0; this.poiseMax = 30; this.flinchT = 0; this.mercy = 0; this.reactT = 0;
    this.iT = 0; this.dodgeT = 9; this.dodgeLen = 0; this.dodgeDir = new THREE.Vector3(); this.dodgeSpeed = 0; this.dodgeCool = 0; this.wasPerfect = false; this.counterT = 0; this.passed = new Set();
    this.guard = false; this.guardT = 0; this.guardLeft = 1; this.shield = null; this.buffT = 0; this.buffAtk = 1; this.buffSpd = 1; this.buffStop = null; this.push = new THREE.Vector3(); this.air = 0; this.airV = 0; this.build = {}; this.resist = {}; this.held = null; this.hurtT = 99; this.dealtT = 99;
    this.hands = null; this.brain = null; this.custom = null; this.steer = null; this.immune = false; this.dim = this.bare = 1; this.safe = false; this.gone = false; this.called = false; this.charging = 0; this.rage = 1; this.stamina = 100; this.trick = null; this.tv = 0; this.echo = 0; this.pace = 0; this.vx = 0; this.vz = 0; this.rushing = false; this.px = a.pos.x; this.pz = a.pos.z; this.style = null; this.m = NO_MODS; this.recuts = null; this.giant = null; this.ride = null; this.ridden = null; this.rideRest = 0; this.girth = 0.5; this.tempo = 1; this.heavy = 1; this.wind2 = false; this.falls = 0; this.risen = false; this.wounds = null; this.trapT = 0; this.counterG = 0; this.lastBy = null;
  }
}

export class Combat {
  constructor(game) {
    this.g = game; this.fighters = []; this.preys = []; this.extra = new Set(); this.things = []; this.danger = []; this.boss = null; this.bossRun = null; this.match = null; this.inFight = false; this.calmT = 9; this.foe = null; this.stopT = 0; this.slowT = 0; this.slowK = 1; this.mine = false; this.cine = null; this.time = 0; this.fightTime = 0; this.off = []; this.downT = 0; this.preyT = 0; this.stats = this.stats.bind(this);
    this.hud = { who: 'human', actor: null, abilities: [0, 1, 2, 3].map(() => ({ move: null, cd: 0, cdMax: 1, k: 1, can: false, why: '', hold: 0 })), finisher: { move: null, can: false, k: 0 }, charge: 0, guard: false, guardLeft: 1, combo: 0, trick: null, team: [], swapWait: 0 }; this._trick = { name: '', text: '', k: 0 };
    this.fits = new WeakMap(); this.scripts = { ...BOSS_SCRIPTS }; this.local = new Hands(this, new LocalPad(this)); this.team = new Team(this); this.memories = new Memories(this); this.words = new Words(this); this.seed((Math.random() * 4294967296) >>> 0);
  }
  async init() {
    const on = (n, f) => this.off.push(this.g.bus.on(n, f)); on('level', () => { this.dirty = true; }); on('evolve', () => { this.dirty = true; }); const again = () => { for (const a of this.fighters) a.fight.ks = -1; this.dirty = true; }; for (const n of ['ring:mods', 'ring:temper', 'ring:recut', 'ring:dress']) on(n, again); on('ring:wear', () => this.local.clear()); on('player:respawn', () => this.revive());
    this.memories.init(); const p = this.g.player; this.state(p); if (p.hp >= p.maxHp) p.hp = p.maxHp;
  }
  registerBoss(id, loader) { this.scripts[id] = loader; }

  // ======== luck ========
  seed(n) { this.seedNow = n >>> 0; this.rng = seeded(this.seedNow); }
  rnd(a, b) { return a + (b - a) * this.rng(); }

  // ======== who is who ========
  get me() { const p = this.g.player; return p.mode === 'creature' && p.body ? p.body : p; }
  data(a) { return a === this.g.player ? null : a.data || this.g.data.byId[a.id]; }
  clsOf(a) { if (a === this.g.player) { const r = this.g.rings?.current; return (r && this.g.data.byId[r.id]?.cls) || 'light'; } return a.cls || this.data(a)?.cls || 'light'; }
  /** Class against class, as the wheel says. With an actor as the second value its personal weakness (soft) and strength (tough) count too. */
  effect(a, b) { if (b && typeof b === 'object') return this.matchup(a, b); const c = this.g.data.classes?.[a]; if (!c || !b) return 1; return c.strong?.includes(b) ? TUNE.strong : c.weak?.includes(b) ? TUNE.weak : 1; }
  matchup(cls, to) { if (!cls) return 1; const d = this.data(to); let e = this.effect(cls, this.clsOf(to)); if (to.cls2) e = Math.max(e, this.effect(cls, to.cls2)); /* two classes at once: what beats either of them works */ return e * (d?.soft === cls ? TUNE.soft : d?.tough === cls ? TUNE.tough : 1); }
  /** The part of a class advantage that reaches the damage. Everywhere else (menus, brains, words on the screen) the wheel keeps its full, clear numbers. */
  weigh(e, a, b) { return 1 + (e - 1) * (a?.fight?.role === 'duel' || b?.fight?.role === 'duel' ? TUNE.edge.duel : TUNE.edge.open); }
  /** Small corrections found by the balance bench (data/balance.json, world): life and attack per creature, power per kind of move. What is not listed counts as 1. */
  even(d) { return (d && this.g.data.balance?.world?.creatures?.[d.id]) || ONE; }
  fit(m) { const k = m && !m.fit && m.power > 0 ? this.g.data.balance?.world?.kinds?.[m.kind]?.power || 1 : 1; if (k === 1) return m; let c = this.fits.get(m); if (!c) this.fits.set(m, (c = { ...m, power: m.power * k, fit: true })); return c; }
  stats(id, level, stage, role = 'own', risen = false) { const d = typeof id === 'string' ? this.g.data.byId[id] : id, s = statsFor(d, level, stage, role), q = this.even(d); s.maxHp = Math.round(s.maxHp * (q.hp || 1)); s.atk *= q.atk || 1; if (role === 'wild') { const w = wildness(level); s.maxHp = Math.round(s.maxHp * w.life); s.atk *= w.atk; } if (risen) { s.maxHp = Math.round(s.maxHp * RISEN.life); s.atk *= RISEN.atk; s.def *= RISEN.def; } return s; }
  loadout(a) { const d = this.data(a); if (!d) return []; return loadoutFor(d, Math.min(3, a.stage || 3), a.moveIds || (a.uid && this.g.rings?.get?.(a.uid)?.moves), this.risen(a)).map((m) => this.fit(recut(m, a.fight?.recuts))); }
  trick(a) { return a && a !== this.g.player ? trickOf(a) : null; }
  humanLevel() { const p = this.g.player, R = this.g.rings; let best = p.level || 1; for (const u of R?.equipped || []) { const r = u && R.get?.(u); if (r) best = Math.max(best, r.level - 1); } return best; }
  roleOf(a) { if (a.fightRole) return a.fightRole; const p = this.g.player; if (a === p) return 'human'; if (a === p.body) return 'worn'; if (!this.data(a) && (a.kind || a.loot !== undefined)) return 'prey'; return a.boss ? 'boss' : a.team === 'player' ? 'companion' : 'wild'; }
  same(a, b) { return (a.team || 'wild') === (b.team || 'wild'); }

  /** A legendary in its second stage: the creature says so, or the ring it came from. */
  risen(a) { return !!(a && a !== this.g.player && (a.risen ?? (a.uid && this.g.rings?.get?.(a.uid)?.risen)) && this.data(a)?.legendary); }
  /** Fighting state of an actor, made the first time and refreshed when its level, stage or role changes. */
  state(a) {
    const T = (a.fight ||= new Fight(a)), role = this.roleOf(a), level = role === 'human' ? this.humanLevel() : a.level || 1, stage = a.form || a.stage || 3, up = this.risen(a); if (T.role === role && T.kl === level && T.ks === stage && T.kt === a.tier && T.key && T.kz === a.size && T.risen === up) return T;
    const had = T.key, R = ROLE[role] || ROLE.wild, d = this.data(a); T.role = role; T.r = R; T.kl = level; T.ks = stage; T.kt = a.tier; T.kz = a.size; T.risen = up; T.key = role + level + '/' + stage + (up ? 'r' : ''); T.level = level; a.status ||= {}; a.maxEnergy ||= 100; a.energy ??= 100; T.tier = R.vast && a.tier ? tierRow(a.tier, this.g.data.balance?.boss, a.id) : null; T.harm = (T.tier?.harm ?? 1) * (T.tier && !d?.mythic ? this.bulk(d) : 1); const big = clamp(this.girth(a), 0.4, 3); /* only for the meters */ T.girth = this.girth(a); T.tempo = R.plain || role === 'duel' ? 1 : this.tempoOf(a); T.heavy = Math.pow(T.tempo, -0.65);
    if (R.own) { a.maxHp ||= a.hp || 30; a.hp ??= a.maxHp; a.alive ??= true; T.m = NO_MODS; T.atk = 1; T.def = 1; T.help = 1; T.spd = 6; T.stagMax = R.meter; T.poiseMax = R.poise; return T; }
    const s = role === 'human' ? humanStats(level) : this.stats(d, level, Math.min(3, stage), role, up); if (T.tier) s.maxHp = Math.round(s.maxHp * T.tier.life); const M = role === 'human' ? (T.m = NO_MODS) : this.sheet(a), step = 1 + TEMPER * M.temper; s.maxHp = Math.round(s.maxHp * step * (1 + M.hp)); T.atk = s.atk * step * (1 + M.atk); T.def = s.def * step * (1 + M.def); T.help = s.help * step; T.spd = s.spd; T.stagMax = (R.meter + (R.tell && !R.vast ? s.def * 14 + big * 8 : 0)) * (T.tier?.meter ?? 1) * (R.wild && isGiant(a) ? 2.1 * (1 + 0.35 * T.falls) : 1); /* a giant falls seldom, but then it is a feast */ T.poiseMax = R.poise + (R.tell && !R.vast ? big * 9 : 0);
    if (!(a._hp3 > 0) || !had) { const k = a.maxHp ? clamp((a.hp ?? a.maxHp) / a.maxHp) : 1; a.maxHp = s.maxHp; a.hp = Math.max(a.alive === false ? 0 : 1, Math.round(s.maxHp * k)); } if (role !== 'human') { T.combo3 = comboFor(a); T.style = styleOf(a); T.trick = R.skill ? trickOf(a) : null; const G = R.wild && isGiant(a) && !d?.mythic; if (G && !T.giant) T.giant = new Giant(this, a); else if (!G && T.giant) { T.giant.dispose(); T.giant = null; } } return T;
  }
  chest(a, out) { if (a.bonePos) { try { a.bonePos('chest', out); if (Number.isFinite(out.x) && Math.abs(out.x - a.pos.x) < 12 + (a.size || 0)) return out; } catch (e) { /* no skeleton yet */ } } return out.set(a.pos.x, a.low ? a.pos.y : a.pos.y + (a.height || 1.6) * 0.55, a.pos.z); }
  /** Where the power of a creature gathers and where its attacks leave from. The effects know the place (fx.source); without a mark it is the head for breath and shots, the chest for the rest. */
  source(a, out, body = false) { if (a !== this.g.player) try { const p = this.g.fx?.source?.(a, out); if (p && Number.isFinite(out.x) && out.distanceTo(a.pos) < 14 + (a.size || 0)) return out; } catch (e) { /* not marked yet */ } return body ? this.chest(a, out) : this.mouth(a, out); }
  mouth(a, out) { if (a.bonePos) { try { a.bonePos(a === this.g.player ? 'handR' : 'head', out); const d = out.distanceTo(a.pos); if (Number.isFinite(d) && d < 14 + (a.size || 0) && d > 0.1) return out; } catch (e) { /* no skeleton yet */ } } return out.set(a.pos.x + Math.sin(a.yaw) * this.front(a), a.low ? a.pos.y : a.pos.y + (a.height || 1.6) * 0.75, a.pos.z + Math.cos(a.yaw) * this.front(a)); }
  busy(a) { const T = a.fight; return !!T && (!!T.act || T.dodgeT < T.dodgeLen || this.stunned(a)); }
  /** What the body of a person is free to do: 2 everything, 1 gliding (one hand holds the ring: single blades only), 0 swimming, climbing or vaulting (nothing). Creatures always 2. */
  bodyFree(a) { return a.fight?.role === 'human' ? BODY[a.state] ?? 2 : 2; }
  stunned(a) { const T = a.fight; return !!T && (T.gone || T.called || T.stagT > 0 || T.flinchT > 0 || !!T.held || !!a.status?.freeze || !!a.status?.lift); }
  alive(a) { return !!a && a.alive !== false && a.hp > 0; }
  /** Metres above the floor; 0 in water, where nothing falls. */
  height(a) { if (a.low) return a.air ? Math.max(0, this.foot(a) - this.g.world.groundAt(a.pos.x, a.pos.y, a.pos.z)) : 0; const w = this.g.world, s = w.waterAt?.(a.pos.x, a.pos.z) ?? -Infinity; if (a.pos.y < s + 0.4) return 0; return Math.max(0, a.pos.y - Math.max(s, w.groundAt(a.pos.x, a.pos.y, a.pos.z))); }
  gap(A) { return this.room(A.actor, A.target); }
  /** From the widest place of a body to the tip of its nose. */
  nose(c) { return Math.max(0, this.front(c) - this.girth(c)); }

  // ======== controllers and matches ========
  /** Who steers this actor: 'human', 'ai', 'remote' or your own object with update(dt). Without ctrl it only returns the present one. */
  controller(a, ctrl, o = {}) {
    const T = this.state(a); if (ctrl === undefined) return T.hands || T.custom || T.brain; if (T.hands === this.local) this.local.attach(null); T.hands = null; T.custom = null; if (ctrl !== 'ai') { T.brain?.relax?.(); T.brain = null; } T.steer = typeof ctrl === 'string' ? ctrl : 'custom';
    if (ctrl === 'human') { this.local.attach(a); return this.local; } if (ctrl === 'remote') { const h = new Hands(this, new RemotePad(), 'remote'); h.attach(a); return h; } if (ctrl === 'ai') { T.brain = new Brain(this, a, o); return T.brain; } T.custom = ctrl; return ctrl;
  }
  addFighter(a, o = {}) { if (o.team) a.team = o.team; if (o.level) a.level = o.level; if (o.moves) a.moveIds = o.moves; a.fightRole = o.role || (this.match ? 'duel' : null); this.extra.add(a); const T = this.state(a); if (o.controller) this.controller(a, o.controller, o); return T; }
  removeFighter(a) { this.extra.delete(a); const T = a.fight; if (!T) return; T.giant?.dispose(); if (T.ride) this.leapOff(a, 'off'); if (T.act) this.endAction(T.act); if (T.hands === this.local) this.local.attach(null); T.brain?.relax?.(); T.hands = T.brain = T.custom = T.steer = null; a.fightRole = null; a.moveIds = null; this.clearStatus(a); }
  beginMatch(o = {}) { this.endMatch(); for (const c of this.fighters) if (c.fight.brain?.mode === 'fight') this.calm(c); this.sweep(); this.match = { ...o, time: 0 }; this.seed(o.seed ?? this.seedNow + 1); return this.match; }
  endMatch() { if (!this.match) return; for (const a of [...this.extra]) if (a.fightRole === 'duel') this.removeFighter(a); this.match = null; this.sweep(); }
  sweep() { for (const t of this.things) { t.dead = true; t.stop?.(); } this.things.length = 0; for (const z of this.danger) z.dead = true; this.danger.length = 0; }
  get arena() { return this.boss?.arena || this.match?.arena || null; }

  // ======== frame ========
  update(dt) {
    this.time += dt; if (this.match) this.match.time += dt; this.clock(); this.roster(); if (this.dirty) { this.dirty = false; for (const a of this.fighters) this.state(a); }
    const me = this.me, st = me.fight?.steer; this.local.attach(this.alive(me) && !me.fight?.gone && (!st || st === 'human') && (!this.match || this.extra.has(me)) ? me : null); if (!this.alive(me)) this.deadTick(dt); else { this.downT = 0; this.lockKey(me); } this.team.update(dt); this.awaken(); const safe = !!this.g.rings?.busy; if (me.fight) me.fight.safe = safe; if (me !== this.g.player && this.g.player.fight) this.g.player.fight.safe = true;
    for (let i = 0; i < this.fighters.length; i++) this.tick(this.fighters[i], dt);
    for (let i = this.danger.length - 1; i >= 0; i--) { const d = this.danger[i]; d.left -= dt; if (d.left <= 0 || d.dead) this.danger.splice(i, 1); }
    for (let i = this.things.length - 1; i >= 0; i--) { const t = this.things[i]; if (t && (t.dead || !t.update(dt))) { t.stop?.(); const j = this.things.indexOf(t); if (j >= 0) this.things.splice(j, 1); } }
    if (this.inFight) this.spread(dt); this.mown(dt); this.bossRun?.update(dt); this.memories.update(dt); this.mood(dt); this.fillHud(); this.cinema();
  }
  roster() {
    const l = this.fighters, p = this.g.player, me = this.me; l.length = 0; this.preys.length = 0; if (this.match) { for (const a of this.extra) if (this.alive(a) && !a.hold) { this.state(a); l.push(a); } if (me.fight === undefined) this.state(me); return; }
    if (this.alive(me)) { this.state(me); l.push(me); } if (me !== p) this.state(p);
    for (const c of this.g.creatures.list || []) { if (c === p.body || c === me || c.worn || !this.alive(c) || c.hold || this.extra.has(c) || (c.root?.visible === false && !c.boss && !c.fight?.act)) continue; const d = flat(c.pos, me.pos); if (d > 70 && !c.boss) { if (c.fight?.brain?.mode === 'fight') this.calm(c); continue; } if (d > 40 && !c.fight?.brain && !c.boss) continue; const T = this.state(c); if (!T.brain && !T.steer) T.brain = new Brain(this, c); l.push(c); }
    for (const a of this.extra) if (this.alive(a) && !a.hold && !l.includes(a)) { this.state(a); l.push(a); } const L = this.g.wildlife?.list; if (L) for (const a of L) if (a && a.pos && a.alive !== false && flat(a.pos, me.pos) < 45) this.preys.push(a);
  }
  /** Room for everybody: fighters never stand inside each other, and nobody stays between the camera and your creature. */
  spread(dt) {
    const F = this.fighters, me = this.me, cam = this.g.player.cam?.frameW > 0.5 ? this.g.camera.position : null, mr = this.girth(me); let lx = 0, lz = 0, L = 0, side = 1; const foe = cam ? this.g.player.cam.foe : null; if (cam) { lx = me.pos.x - cam.x; lz = me.pos.z - cam.z; L = hyp(lx, lz) || 1; lx /= L; lz /= L; if (foe) side = (foe.pos.x - cam.x) * lz - (foe.pos.z - cam.z) * lx > 0 ? -1 : 1; /* away from the foe */ }
    for (let i = 0; i < F.length; i++) {
      const c = F[i], T = c.fight, A = T.act; if (T.ride) continue; if (c === me) { if (me !== this.g.player) this.spreadMe(me, dt); continue; } if (c === this.g.player || c.thin || (T.r.vast && (A || c.hold || this.bossRun?.state !== 'fight')) || T.r.fixed || T.held || T.air > 0 || T.dodgeT < T.dodgeLen || (A && (A.K.moving || A.phase === 'on'))) continue; let x = 0, z = 0;
      for (let j = 0; j < F.length; j++) { const o = F[j]; if (o === c || o.thin || o.fight.held || o.fight.ride || flat(c.pos, o.pos) > 40 || Math.abs(this.foot(c) - this.foot(o)) > (this.tall(c) + this.tall(o)) * 0.6) continue; const in_ = this.rest(c, o) * 0.9 - this.step(c, o); if (in_ <= 0) continue; const small = T.girth > (o.fight.girth || 0.5) * 2.2; /* the big one does not make way for a kitten */ this.wayOut(c, o, V); const k = in_ * (o === me || o.fight.r.vast ? 8 : 4) * (small ? 0.15 : 1); x += V.x * k; z += V.z * k; }
      if (cam && c !== foe && !(A && A.phase === 'wind' && T.r.tell) && (me === this.g.player || this.room(c, me) > 0.15)) { // the picture stays free: nobody stands between the view and you, or between the view and your foe, or right before the lens
        const px = c.pos.x - cam.x, pz = c.pos.z - cam.z, e = this.ext(c, lz, -lx), up = this.foot(c) + this.tall(c); for (let v = 0; v < 2; v++) { const t = v ? foe : me; if (!t) continue; let ax = t.pos.x - cam.x, az = t.pos.z - cam.z; const l = hyp(ax, az) || 1; ax /= l; az /= l; const s = px * ax + pz * az, q = px * az - pz * ax, w = e + this.girth(t) * 0.9 + 0.3, u = clamp(s / l); if (s < -e || s > l - this.girth(t) * 0.6 || Math.abs(q) > w || up < cam.y + (this.foot(t) + this.tall(t) * 0.4 - cam.y) * u) continue;
          const out = foe && me !== foe ? (v ? -1 : 1) * side : q >= 0 ? 1 : -1, k = (Math.abs(q) < w * 0.5 ? out : q >= 0 ? 1 : -1) * (w - Math.abs(q)) * 5; x += az * k; z -= ax * k; }
        const near = e + 3.2, d = hyp(px, pz); if (d < near && px * lx + pz * lz > -e * 0.5) { const q = px * lz - pz * lx >= 0 ? 1 : -1, k = (near - d) * 4; x += lz * q * k; z -= lx * q * k; } }
      const l = hyp(x, z); if (l > 0.02) { const k = Math.min(1, 9 / l) * dt; this.shove(c, x * k, z * k); }
    }
  }
  /** Your own creature: never inside another body. It gives way softly, and not at all while it strikes or dodges. */
  spreadMe(me, dt) {
    const T = me.fight, A = T.act; if (T.held || T.ride || T.air > 0 || T.dodgeT < T.dodgeLen || A?.K.moving) return; const on = A && A.phase !== 'rec' ? A.target : null; let x = 0, z = 0;
    for (const o of this.fighters) { if (o === me || o === on || o.thin || o === this.g.player || o.fight.held || o.fight.ride || o.fight.air > 0 || flat(me.pos, o.pos) > 45 || (T.girth > (o.fight.girth || 0.5) * 3 && !o.fight.r.vast) || o.fight.dodgeT < o.fight.dodgeLen || Math.abs(this.foot(o) - this.foot(me)) > (this.tall(me) + this.tall(o)) * 0.6) continue; const under = this.fitsUnder(me, o), in_ = -this.step(me, o) + (o.fight.r.vast && !under ? Math.min(1.4, this.rest(me, o) * 0.6) : 0.05); if (in_ > 0) { this.wayOut(me, o, V); const k = in_ * 7; x += V.x * k; z += V.z * k; } }
    const l = hyp(x, z); if (l > 0.03) { const k = Math.min(1, 9 / l) * dt; this.shove(me, x * k, z * k); }
  }
  /** Which way round a foe should walk to come back into your view: 1, -1 or 0 when it is in view already. */
  wayBack(c, t) { const p = this.g.player; if (t !== this.me || !(p.cam?.frameW > 0.5) || c.boss) return 0; const d = angDiff(p.camYaw + (p.cam.over || 0) + Math.PI, Math.atan2(c.pos.x - t.pos.x, c.pos.z - t.pos.z)); return Math.abs(d) > 1.15 ? (d > 0 ? -1 : 1) : 0; }

  /** Everyone this actor could hit: the fighters, and ordinary animals for those who are steered by a person. */
  targets(a) { if (!this.preys.length || !a.fight?.hands) return this.fighters; const l = (this._all ||= []); l.length = 0; for (const b of this.fighters) l.push(b); for (const b of this.preys) l.push(b); return l; }
  foes(a, r = 60, out = (this._foes ||= [])) { out.length = 0; for (const b of this.fighters) if (b !== a && !b.thin && !this.same(a, b) && this.alive(b) && flat(a.pos, b.pos) < r + (b.fight?.girth || b.radius || 0.5) + (b.size || 0) * 0.5) out.push(b); if (this.preys.length && a.fight?.hands) for (const b of this.preys) if (this.alive(this.wake(b)) && !this.same(a, b) && flat(a.pos, b.pos) < r + (b.radius || 0.5)) out.push(b); return out; }
  wake(b) { this.state(b); return b; }

  /** Everything that runs by itself on one actor: its controller, timers, energy, pushes, statuses and its current action. */
  tick(a, dt) {
    const T = a.fight, r = T.r; if (!r) return; if (T.hands) T.hands.update(dt); else if (T.custom) T.custom.update?.(dt, a, this); const id = 1 / Math.max(dt, 1e-3), vx = clamp((a.pos.x - T.px) * id, -16, 16), vz = clamp((a.pos.z - T.pz) * id, -16, 16), mv = hyp(vx, vz); T.vx = damp(T.vx, vx, 7, dt); T.vz = damp(T.vz, vz, 7, dt); T.px = a.pos.x; T.pz = a.pos.z; T.pace = damp(T.pace, Math.min(mv, 30), 9, dt); if (T.trick) trickTick(T, a, dt);
    T.hurtT += dt; T.dealtT += dt; T.dodgeT += dt; if (T.iT > 0) T.iT -= dt; if (T.freshT > 0) T.freshT -= dt; if (T.mercy > 0) T.mercy -= dt; if (T.reactT > 0) T.reactT -= dt; if (T.echo > 0) T.echo -= dt; if (T.dodgeCool > 0) T.dodgeCool -= dt; if (T.counterT > 0) T.counterT -= dt; if (T.comboT > 0 && (T.comboT -= dt) <= 0) T.combo = 0; if (T.flinchT > 0) T.flinchT -= dt; for (const k in T.cds) if (T.cds[k] > 0) T.cds[k] -= dt;
    const rest = !this.inFight, ours = !this.match && (T.hands === this.local || r.polite); a.energy = Math.min(a.maxEnergy, a.energy + dt * (rest ? 14 : r.breath)); if (T.role === 'human' && a.stamina !== undefined && !a.ownsStamina) a.stamina = Math.min(a.maxStamina || 100, a.stamina + dt * 26); T.stamina = Math.min(100, T.stamina + dt * 26); if (rest && ours && a.hp < a.maxHp && T.hurtT > 6) a.hp = Math.min(a.maxHp, a.hp + a.maxHp * 0.03 * (this.g.survival?.healing ?? 1) * dt);
    if (T.poise > 0) T.poise = Math.max(0, T.poise - dt * 9); else if (T.poise < 0) T.poise = Math.min(0, T.poise + dt * 6);
    if (T.stagT > 0) { T.stagT -= dt; T.stag = T.stagMax * clamp(T.stagT / T.stagLen); if (T.stagT <= 0) { T.stag = 0; T.stagRest = 2.5; this.g.bus.emit('stagger', { actor: a, on: false }); T.brain?.rise?.(); } } else if (T.stagRest > 0) T.stagRest -= dt; else if (T.stag > 0 && T.hurtT > 3) T.stag = Math.max(0, T.stag - dt * T.stagMax * 0.05);
    if (T.guard) T.guardT += dt; else T.guardLeft = Math.min(1, T.guardLeft + dt * 0.28); if (T.shield && (T.shield.t -= dt) <= 0) this.dropShield(a, false); if (T.buffT > 0 && (T.buffT -= dt) <= 0) { T.buffAtk = T.buffSpd = 1; T.buffStop?.(); T.buffStop = null; }
    this.tickStatus(a, T, dt); if (!this.alive(a)) return; if (T.giant) T.giant.update(dt); if (T.ride) this.riding(a, T, dt); if (T.held && ((T.held.t -= dt) <= 0 || !this.alive(T.held.by))) T.held = null;
    if (T.dodgeT < T.dodgeLen) { const k = 1 - T.dodgeT / T.dodgeLen; this.drive(a, T.dodgeDir, T.dodgeSpeed * (0.35 + 1.3 * k * k) * dt); if (T.trick?.id === 'through') this.passThrough(a, T); }
    const l = hyp(T.push.x, T.push.z); if (l > 0.15) { this.shove(a, T.push.x * dt, T.push.z * dt); T.push.multiplyScalar(Math.exp(-6.5 * dt)); } else T.push.set(0, 0, 0);
    if (!T.ride && (T.airV !== 0 || T.air > 0)) { T.airV -= 22 * dt; T.air += T.airV * dt; if (T.air <= 0) { T.air = 0; T.airV = 0; } else if (a !== this.g.player) a.pos.y = this.g.world.groundAt(a.pos.x, a.pos.y - T.air + 1, a.pos.z) + T.air + (a.low ? a.float || 0 : 0); }
    if (!T.hands && a.vel && (T.act || T.guard || this.stunned(a) || l > 1.5)) { const k = Math.exp(-11 * dt); a.vel.x *= k; a.vel.z *= k; } if (T.act) this.runAction(T.act, dt); if (T.brain && !T.hands) T.brain.update(dt); a.moveScale = this.moveScale(a);
  }
  moveScale(a) {
    const T = a.fight, s = a.status || {}; if (!T) return 1; if (T.gone || T.called || T.stagT > 0 || T.flinchT > 0 || T.held || s.freeze || s.lift || s.root) return 0; let k = T.buffSpd * (1 + T.m.speed); if (T.dodgeT < T.dodgeLen) return 0; const A = T.act; if (A) k *= A.K.moving && A.phase !== 'rec' ? 0 : A.basic ? (FEEL[T.style]?.walk ?? 0.4) : A.phase === 'rec' ? 0.5 : A.K.walk ?? (A.charge > 0 ? 0.5 : 0.14); else if (T.guard) k *= 0.42; else if (T.charging) k *= 0.5;
    if (T.trick?.id === 'flow') k *= 1 + 0.18 * T.tv; else if (T.trick?.id === 'run') k *= 1 + 0.12 * T.tv; if (s.soak) k *= 0.84; if (s.chill) k *= 0.76; if (s.crush) k *= 0.9; if (T.slowT > this.time) k *= T.slowBy || 1; return k;
  }

  // ======== your own hands ========
  canAct() { const g = this.g, p = g.player; return p.alive !== false && p.controlled !== false && !g.ui?.current && !g.building?.active && !g.rings?.busy && g.input.enabled && !this.cine?.lock; }
  lockKey(me) { const p = this.g.player; if (this.g.input.hit('lock') && !p.ownsLock && this.canAct()) p.lockTarget = p.lockTarget ? null : this.pickTarget(me, 45, 1.1); if (p.lockTarget && (!this.alive(p.lockTarget) || flat(p.lockTarget.pos, me.pos) > 60)) p.lockTarget = this.nextLock(me, p.lockTarget); }
  deny(me, m) { const now = this.time; if (now - (this._deny ?? -9) < 0.8) return; this._deny = now; this.sound('denied', me); this.g.bus.emit('ability:no', { move: m, why: (me.fight.cds[m.id] || 0) > 0 ? 'resting' : 'energy' }); }
  /** Keys 5 6 7. Returns true when the key is used up. */
  swapKey(a, i, hands) { if (this.match) { this.match.onSwap?.(a, i); return true; } if (!hands.pad.local) return true; const R = this.g.rings; if (this.inFight || R?.worn || R?.companion) this.team.swap(i); else R?.select?.(i); return true; }
  swap(slot) { return this.team.swap(slot); }
  /** Trinkets that touch the awakened stages. */
  awaken() { const R = this.g.rings, b = R?.formBody, m = b?.fight?.m; if (!R?.form) { this._awake = null; return; } if (this._awake === b) return; this._awake = b; if (m?.awakenLonger && R.formLeft > 0) { R.formLeft *= 1 + m.awakenLonger; R.formTime *= 1 + m.awakenLonger; } }
  /** Entrance of a creature that joins the fight: light, a shockwave and a strike that sets off reactions. */
  tagIn(a) { this.team.enter(a, -1, null, this.nearestFoe(a)); }
  nearestFoe(a, r = 60) { let b = null, bd = r; for (const c of this.foes(a, r, [])) { if (c.fight.r.flat) continue; const d = flat(c.pos, a.pos); if (d < bd) { bd = d; b = c; } } return b; }
  tagStrike(a, power, r) { if (!this.alive(a)) return; const T = a.fight, cls = this.clsOf(a), f = Math.max(1.2, this.front(a) * 0.8), x = a.pos.x + Math.sin(a.yaw) * f, z = a.pos.z + Math.cos(a.yaw) * f, p = new THREE.Vector3(x, a.pos.y, z); this.g.fx?.shockwave?.(p, { cls, radius: r }); this.shake(0.3, 0.25); this.sound('slam', a); for (const b of this.foes(a, r + 4, [])) if (this.edge(b, x, z) < r + this.girth(a) * 0.5) this.hit(a, b, { power, cls, kind: 'swap', heavy: true, stag: 24, kb: 6, build: 78, at: a.pos, name: 'Tag in' }); T.counterT = 0; }

  /** Short quick step. The first 0.3 s cannot be hit; being missed in the first 0.26 s is a perfect dodge. */
  dodge(a, dir, o = {}) {
    const T = this.state(a); if (T.ride) return this.leapOff(a, 'jump'); if (T.ridden && T.hands) this.leapOff(T.ridden, 'thrown'); /* a quick step throws off whoever sits on you */ if (T.dodgeCool > 0 || T.held || T.stagT > 0 || this.bodyFree(a) < 2) return false; const person = !!T.hands; if (person) { const pool = a.stamina !== undefined ? a : T; const cost = 20 * (1 - T.m.dodgeCheap); if (pool.stamina < cost * 0.6) { this.sound('denied', a); return false; } pool.stamina -= cost; }
    if (T.act) this.endAction(T.act); T.flinchT = 0; T.guard = false; T.hands?.drop(T); T.dodgeT = 0; T.dodgeLen = o.time || (person ? 0.36 : 0.42); T.dodgeCool = person ? 0.46 : 2.2; T.dodgeSpeed = (o.len || (person ? 4.6 + this.girth(a) * 0.8 : 4.6)) * (1 + T.m.dodgeFar) / T.dodgeLen / 0.78; T.iT = o.safe ?? (person ? 0.31 : 0.24); T.wasPerfect = false; T.passed.clear(); T.dodgeDir.copy(dir).setY(0).normalize(); if (T.dodgeDir.lengthSq() < 0.5) T.dodgeDir.set(0, 0, 1);
    if (o.move === false) T.dodgeLen = 0; this.play(a, 'dodge', { dir: T.dodgeDir }); this.sound('dodge', a); if (a.root && T.dodgeLen) this.trail(a, this.clsOf(a), 0.5 + (a.radius || 0.4) * 0.5, 0.35); this.g.bus.emit('dodge', { actor: a, perfect: false }); if (T.m.dashTrap && T.trapT <= this.time) { T.trapT = this.time + T.m.dashTrap.rest; const X = { actor: a, f: T, cls: this.clsOf(a), wild: !!T.r.wild, k: 1, dir: T.dodgeDir, spot: a.pos.clone(), move: { name: 'Left behind', range: 3 }, hits: new Set() }; this.trap(X, { n: 1, r: 1.6, life: 7, power: T.m.dashTrap.power, build: 16, stag: 5 }); } return true;
  }
  /** Trick 'through': a dodge that crosses an enemy cuts it and can be repeated at once. */
  passThrough(a, T) { for (const b of this.foes(a, 5, [])) { if (T.passed.has(b) || this.room(a, b) > 0.5 || !this.level(a, b)) continue; T.passed.add(b); this.hit(a, b, { power: 12, cls: this.clsOf(a), kind: 'dash', stag: 9, kb: 2, name: T.trick.name }); T.dodgeCool = 0; const pool = a.stamina !== undefined ? a : T; pool.stamina = Math.min(100, pool.stamina + 14); this.tricked(a); } }
  tricked(a) { const T = a.fight; if (!T?.trick || this.time < (T.trickSaid ?? 0)) return; T.trickSaid = this.time + 1.6; this.number(a, T.trick.name, 'word'); this.sound('trick', a); this.g.bus.emit('trick', { actor: a, name: T.trick.name }); }

  /** One step of the basic combo. Works for people in both forms and for every creature. */
  basic(a, o = {}) {
    const T = this.state(a), free = this.bodyFree(a); if (this.stunned(a) || T.act || !this.alive(a) || !free) return null; const human = T.role === 'human', L = human ? (free < 2 ? GLIDE : HUMAN) : T.combo3 || comboFor(a), i = T.combo % L.length, s = L[i], target = o.target || (T.hands ? this.pickTarget(a, human ? 32 : 9 * this.reachOf(a) + this.front(a), 1.3) : null), fresh = T.dodgeT < T.dodgeLen + 0.3 && !human; T.combo = (T.combo + 1) % L.length; T.comboT = 0.95;
    const A = this.begin(a, { move: { id: 'basic', name: s.name || 'Strike', kind: human ? 'bolt' : s.anim === 'bite' ? 'bite' : 'slash', power: s.p, cost: 0, cool: 0, range: human ? 20 : 3, stage: 1 }, K: human ? BLADE : CLAW, target, basic: true, step: s, last: i === L.length - 1, w: s.w * (fresh ? 0.6 : 1), act: s.a, rec: s.r, rate: o.rate || 1 });
    if (T.hands && T.pace > 6.5 && i === 0) { A.k *= 1.2; A.far = 1.6; } // a running start carries you in
    if (fresh) { A.k *= 1.15; if (T.trick?.id === 'step') { A.twice = true; A.far = 1.8; this.tricked(a); } T.dodgeLen = Math.min(T.dodgeLen, T.dodgeT); } if (T.onBeat) { A.k *= [1, 1.15, 1.3, 1.5][T.streak || 0]; T.onBeat = false; } return A;
  }
  greatRing(a, k, sharp) { if (this.bodyFree(a) < 2) return null; const T = a.fight, A = this.begin(a, { move: GREAT_RING, K: GREAT, target: this.pickTarget(a, 45, 1.2), w: 0.06, act: 0.06, rec: 0.34, charge: k }); this.sharp(A, sharp); this.sound('great_ring', a); T.combo = 0; return A; }
  /** The strike a creature gives after its attack key was held: see HELD in tricks.js. k = charge 0..1. */
  held(a, K, k, sharp) { const T = a.fight, base = clamp((this.data(a)?.moves?.[0]?.power ?? 14) / 14, 0.8, 1.4), A = this.begin(a, { move: { id: 'held', name: K.name, kind: HOLD_KIND[T.style] || 'slam', power: K.power * base, cost: 0, cool: 0, range: K.reachy, stage: 1 }, K, target: this.pickTarget(a, K.reachy + 3, 1.1), w: K.wind, act: K.act, rec: K.rec, charge: k }); A.k *= 0.45 + 0.55 * k; this.sharp(A, sharp); this.sound('swing_heavy', a); T.combo = 0; return A; }
  /** Let go in the right moment: a little stronger, and it says so. */
  sharp(A, yes) { if (!yes) return; A.k *= 1.18; this.number(A.actor, 'Perfect release', 'perfect'); this.sound('perfect_release', A.actor); this.g.bus.emit('sharp', { actor: A.actor }); }
  /** Attack in the air: straight down. */
  drop(a) { const T = a.fight; T.combo = 0; if (!this.match && a !== this.g.player) for (const b of this.foes(a, 8, [])) if (this.room(a, b) < 2.6 && this.leapOn(a, b)) return T.act; return this.begin(a, { move: { id: 'drop', name: 'Drop', kind: 'slam', power: 20, cost: 0, cool: 0, range: 4, stage: 1 }, K: DROP, target: this.pickTarget(a, 9, 1.4), w: DROP.wind, act: DROP.act, rec: DROP.rec }); }
  sink(a, d) { const f = this.g.world.groundAt(a.pos.x, a.pos.y, a.pos.z), p = this.g.player; a.pos.y = Math.max(f + (a.low ? a.float || 0 : 0), a.pos.y - d); if (a.vel) a.vel.y = -18; if (a === p.body) { p.pos.y = a.pos.y; p.vel.y = -18; } }
  /** The ability keys in human form give orders to the creature at your side. */
  order(i) { const c = this.g.rings?.companion; if (!this.alive(c) || !c.fight) return false; const m = this.loadout(c)[i], t = this.pickTarget(this.g.player, 45, 1.4); if (!m) return false; if (!this.ready(c, m)) { this.deny(c, m); return false; } if (!t && kindOf(m).role !== 'self') return false; c.fight.brain ||= new Brain(this, c); c.fight.brain.order(m, t); return true; }
  /** The transform key once the body is in its battle form: the finisher. */
  finish(a = this.me) { const f = a === this.g.player ? this.g.rings?.companion : a; if (!f || !(f.form >= 4) || !this.alive(f)) return false; const m = this.data(f)?.finisher, best = this.g.rings?.bestForm?.() || 4; if (!m || (f === this.me && best > f.form) || !this.ready(f, m)) return false; const t = this.pickTarget(a, 40, 2); if (f.fight.act) this.endAction(f.fight.act); return !!this.start(f, m, { target: t, finisher: true }); }

  /** What someone means to hit: the locked target, or the best foe near the middle of the view and in the direction of the stick. */
  pickTarget(a, r = 30, wide = 1.2) {
    const P = a.fight?.hands?.pad, k = P ? P.target : null; if (this.alive(k) && !this.same(k, a) && flat(k.pos, a.pos) < r + 25 + (k.size || 0)) return k; const aim = P ? P.aim : a.yaw, stick = P?.moving && a.fight.role !== 'human' ? Math.atan2(P.x, P.z) : null; let best = null, bs = 1e9;
    for (const b of this.foes(a, r, (this._pick ||= []))) { const d = Math.max(0, this.edge(b, a.pos.x, a.pos.z)), T = b.fight, prey = T.r.flat, hot = !prey && (T.r.hot || T.brain?.mode === 'fight' || T.r.vast || T.role === 'duel'), y = Math.atan2(b.pos.x - a.pos.x, b.pos.z - a.pos.z), off = Math.abs(angDiff(aim, y)); if (off > (hot ? wide * 1.6 : wide * 0.5) && d > (hot ? 4 : 1.5) && !(stick !== null && Math.abs(angDiff(stick, y)) < 0.7 && d < 9)) continue; let s = d * (hot ? 0.6 : 1.4) + off * 14 + (prey ? 14 : 0); if (stick !== null) s += Math.abs(angDiff(stick, y)) * 7; if (s < bs) { bs = s; best = b; } } return best;
  }
  nextLock(me, old) { let b = null, bd = 32; for (const c of this.foes(me, 32, [])) if (c !== old && (c.fight.brain?.mode === 'fight' || c.fight.r.hot || c.boss)) { const d = flat(c.pos, me.pos); if (d < bd) { bd = d; b = c; } } return b; }

  // ======== actions: wind-up, active, recovery ========
  finisherOf(a) { return a && a !== this.g.player && a.form >= 4 ? this.fit(this.data(a)?.finisher) || null : null; }
  cooldown(a, m) { return Math.max(0, a.fight?.cds[m.id] || 0); }
  ready(a, m) { return this.cooldown(a, m) <= 0 && a.energy >= this.costOf(a, m); }
  costOf(a, m) { return (m.cost || 0) * (1 - (a.fight?.m.cheap || 0)); }
  /** Public: use a move. Returns the action or null when the actor cannot do it now. */
  cast(actor, move, o = {}) { return this.start(actor, move, o); }
  start(a, move, o = {}) {
    move = this.fit(move); const T = this.state(a), K = kindOf(move), r = T.r; if (!this.alive(a) || T.act || this.stunned(a)) return null; if (!o.free && !this.ready(a, move)) return null; if (!o.free) a.energy -= this.costOf(a, move); if (!o.free || o.cool) T.cds[move.id] = T.cdMax[move.id] = Math.max(0.4, (move.cool || 1) * r.cool);
    const w = r.windup && !(T.hands && !r.wild && K.wind < 0.2) ? Math.max(K.wind * r.windup[0], r.windup[1]) * (T.tier?.read ?? 1) * (o.quick ? 0.72 : 1) : o.finisher ? Math.max(K.wind, 0.7) : K.wind, open = !!(K.heavy || K.hard || o.open); T.combo = 0;
    const A = this.begin(a, { move, K, target: o.target || null, dir: o.dir, w, act: K.act, rec: (o.rec ?? K.rec) * (r.rec || 1) * (r.wild && open ? 1.5 : 1), open, finisher: o.finisher, rate: o.rate || 1, big: !!(o.finisher || o.big), canHold: !!T.hands && K.role !== 'self' && !o.finisher && !(move.kind === 'dash' && !(move.power > 0)) }); this.g.bus.emit('cast', { actor: a, move, finisher: !!o.finisher });
    if (T.echo > 0 && T.trick?.id === 'echo' && move.power > 0 && K.role !== 'self') { T.echo = 0; A.echo = true; this.tricked(a); }
    if (o.finisher) { this.slow(0.35, 0.5); this.g.fx?.flash?.(this.g.data.classes[A.cls]?.color || '#fff', 0.35, 0.4); if (T.hands) T.iT = Math.max(T.iT, A.w + 0.4); if (a === this.me && !this.match) this.showPower(A); } return A;
  }
  begin(a, o) {
    const T = a.fight, r = T.r, H = T.hands, P = H?.pad, A = { actor: a, f: T, role: T.role, cls: this.clsOf(a), wild: !!r.wild, boss: !!r.vast, radius: T.girth = this.girth(a), nose: this.nose(a), s: this.reachOf(a), phase: 'wind', t: 0, at: 0, rt: 0, k: 1, rate: 1, charge: 0, far: 1, hits: new Set(), locked: false, ...o }; { const h = this.hullOf(a), q = h[h.length - 1]; A.of = q.f; A.fr = q.r; } if (T.tempo !== 1) { A.rate *= T.tempo; A.k *= T.heavy; } A.dir = new THREE.Vector3(Math.sin(a.yaw), 0, Math.cos(a.yaw)); T.act = A; T.guard = false; if (o.dir) { A.dir.copy(o.dir).setY(0).normalize(); A.fixed = true; } const W2 = T.m.power; if (o.finisher && T.risen) A.k *= RISEN.finisher; if (W2) A.k *= 1 + (W2.all || 0) + (W2[o.basic ? 'basic' : o.finisher ? 'finisher' : o.move.id === 'held' ? 'held' : o.move.kind] || 0) + (!o.basic && W2[o.K.role] || 0);
    if (!A.basic) T.same = 0; else if (H && T.role === 'worn') T.same = T.dealtT > 4 ? 1 : T.same + 1; const y0 = a.yaw, air = this.bodyFree(a) < 2; if (H) { if (A.move.kind === 'dash' && P.moving && (!(A.move.power > 0) || !A.target)) { A.dir.set(P.x, 0, P.z).normalize(); A.fixed = true; face(a, Math.atan2(P.x, P.z)); } else if (A.target) this.faceTarget(A); else { face(a, P.moving && T.role !== 'human' && A.basic ? Math.atan2(P.x, P.z) : P.aim); A.dir.set(Math.sin(a.yaw), 0, Math.cos(a.yaw)); } } else a.stop?.();
    if (air) { face(a, y0); A.fixed = true; } // under the glider the blade is aimed, the body keeps flying where it flies
    A.lockAt = A.w * (A.wild ? Math.min(A.K.lock ?? 0.5, 0.36) : A.K.lock ?? 0.8); this.play(a, o.step?.anim || A.K.anim, { time: (A.w + A.act + A.rec) / A.rate, wind: A.w / A.rate, move: A.move, step: T.combo }); if (r.wild) this.sound('windup', a, 0.6); else if (A.basic) this.sound('swing', a, 0.7); A.K.begin?.(this, A); this.windLook(A); return A;
  }
  /** Into the hit: close enough to touch, never into the other body. */
  lunge(A) { const a = A.actor, T = A.f; let go = ((A.step ? A.step.go : A.K.lunge) || 0) * A.far; A.went = true; if (!go || a.status.root) return; go *= A.s || 1; const u = T.push.x * A.dir.x + T.push.z * A.dir.z; if (u < 0) T.push.addScaledVector(A.dir, -u); T.push.addScaledVector(A.dir, (go < 0 ? go : clamp(Math.min(go * (A.wild ? 1.25 : 1.15), A.target ? this.gap(A) + 0.2 : 99), 0, 9)) * 6.5); }
  /** After a hit from close by the body springs back to a clear distance. */
  stepOut(A) { const a = A.actor, t = A.target; if (!t || !this.alive(t) || A.role === 'human' || A.held || A.f.ride || a.status.root || !(A.basic || A.K.role === 'melee') || (this.fitsUnder(a, t) && this.room(a, t) < -0.3)) return; /* who fights below a giant stays there */ const x = a.pos.x - t.pos.x, z = a.pos.z - t.pos.z, l = hyp(x, z), back = clamp(this.rest(a, t) - this.room(a, t), 0, 2.4 * (A.s || 1)); if (back > 0.08 && l > 0.05) { const k = back * 5.8 / l; A.f.push.x += x * k; A.f.push.z += z * k; } }
  runAction(A, dt) {
    const a = A.actor, T = A.f; dt *= A.rate * T.rage * (A.phase === 'wind' ? 1 : T.tier?.speed ?? 1); if (A.phase === 'wind') {
      A.t += dt; if (A.t < A.lockAt || A.charge > 0) { if (!A.fixed) this.turn(A, dt * (A.wild ? Math.min(this.turnCap(a), a.status.dazzle ? 0.8 : 5.5) : 16)); } else if (!A.locked) { A.locked = true; if (T.r.tell) this.warn(A); } if (A.basic && T.hands && !A.went && A.t > A.w - 0.13) this.lunge(A); if (A.t < A.w) return;
      if (A.canHold && A.holding && A.charge < 1.6) { this.gather(A, dt); return; } if (A.charge > 0) this.letGo(A);
      A.phase = 'on'; A.at = 0; A.windStop?.(); A.windStop = null; if (!A.locked && T.r.tell) this.warn(A); if (!A.wild && A.target && !A.fixed) this.faceTarget(A);
      if (!A.went) this.lunge(A); if (A.K.leap && a === this.g.player) a.vel.y = 5;
      this.castLook(A); A.K.fire?.(this, A); if (A.echo) this.echoes(A); if (A.twice) this.later(0.1, () => { if (!this.alive(a) || A.actor.fight.stagT > 0) return; const B = { ...A, hits: new Set(), k: A.k * 0.8, twice: false }; this.look('slash', B, { side: -(A.step?.side || 1), small: true, second: true }); B.K.fire?.(this, B); });
    }
    if (A.phase === 'on') { A.at += dt; if (!A.dead) A.K.tick?.(this, A, dt); if (A.held) this.runHold(A, dt); if (A.at < A.act || T.act !== A) return; A.phase = 'rec'; A.rt = 0; A.K.end?.(this, A); this.stepOut(A); return; }
    A.rt += dt; if (A.rt >= A.rec) this.endAction(A);
  }
  /** The ability key stays down: the move grows while you aim it. */
  gather(A, dt) { const a = A.actor, P = A.f.hands?.pad, w = A.charge; if (w === 0) { A.windStop?.(); A.windStop = this.auraStop(a, A.cls); this.sound('charge_hold', a); } A.charge = w + dt / TUNE.hold * (1 + A.f.m.chargeFast); if (w < 1 && A.charge >= 1) { this.full(a); A.fullAt = this.time; } if (P?.ground && !A.target && (A.move.kind === 'rain' || A.move.kind === 'trap' || A.move.kind === 'pool')) { A.spot = P.ground(a, Math.min(A.move.range || 12, 22), A.spot || new THREE.Vector3()); if ((A.spotT = (A.spotT ?? 0) - dt) <= 0) { A.spotT = 0.24; this.g.fx?.decal?.(A.spot, { cls: A.cls, radius: 2.4, time: 0.4, kind: 'ring', alpha: 0.7 }); } } }
  letGo(A) { const c = Math.min(1, A.charge); A.k *= 1 + 0.5 * c; if (c >= 1) { A.big = true; A.k *= A.move.kind === 'rain' || A.move.kind === 'volley' || A.move.kind === 'summon' ? 1.05 : 1; } this.sharp(A, A.charge >= 1 && this.time - A.fullAt < 0.24 && !A.holding); A.charge = c; A.windStop?.(); A.windStop = null; }
  auraStop(a, cls) { const s = this.g.fx?.aura?.(a, { cls, strength: 0.8 }); return typeof s === 'function' ? s : null; }
  /** Trick 'echo': the move strikes its target once more by itself. */
  echoes(A) { const a = A.actor, t = A.target; this.later(0.55, () => { if (!this.alive(a) || !this.alive(t)) return; this.g.fx?.ghost?.(a, { cls: A.cls, time: 0.6 }); this.g.fx?.burst?.(this.chest(t, W), { cls: A.cls, size: 1.8, power: 1 }); this.hit(a, t, { power: A.move.power * 0.55, cls: A.cls, kind: 'echo', stag: 10, kb: 2, plain: true, name: A.move.name }); }); }
  endAction(A) { if (A.phase === 'on') A.K.end?.(this, A); A.dead = true; A.warnStop?.(); A.warnStop = null; if (A.zone) A.zone.dead = true; A.windStop?.(); A.windStop = null; if (A.blink) this.unseen(A.actor, false); if (A.f.act === A) A.f.act = null; if (A.held) { const H = A.held.fight; if (H) H.held = null; A.held = null; } }
  turn(A, max) { const t = A.target, a = A.actor, P = A.f.hands?.pad; let y; if (t && this.alive(t)) { let x = t.pos.x - a.pos.x, z = t.pos.z - a.pos.z; const q = A.wild && A.K.role === 'far' && t.fight ? this.lead(A, hyp(x, z)) : 0; if (q) { x += t.fight.vx * q; z += t.fight.vz * q; } y = Math.atan2(x, z); } else if (P) y = P.aim; else return; face(a, a.yaw + clamp(angDiff(a.yaw, y), -max, max)); A.dir.set(Math.sin(a.yaw), 0, Math.cos(a.yaw)); }
  /** How many seconds ahead a wild shooter aims. Young ones hardly do, old ones nearly get it right: change direction or dodge. */
  lead(A, d) { const b = A.f.brain; return clamp(0.3 + (A.f.level || 1) * 0.011, 0.3, 0.8) * (b?.skill != null ? 0.6 + b.skill * 0.6 : 1) * ((A.w - A.t) / A.rate / A.f.rage + (A.move.kind === 'beam' ? 0.1 : d / 19)); }
  turnTo(a, t, max) { if (t) this.turnYaw(a, Math.atan2(t.pos.x - a.pos.x, t.pos.z - a.pos.z), max); }
  turnYaw(a, y, max) { face(a, a.yaw + clamp(angDiff(a.yaw, y), -max, max)); }
  faceTarget(A) { const t = A.target; if (!t) return; face(A.actor, Math.atan2(t.pos.x - A.actor.pos.x, t.pos.z - A.actor.pos.z)); A.dir.set(Math.sin(A.actor.yaw), 0, Math.cos(A.actor.yaw)); }
  ahead(A, d) { return new THREE.Vector3(A.actor.pos.x + A.dir.x * d, this.foot(A.actor), A.actor.pos.z + A.dir.z * d); }

  // ======== moving bodies ========
  shove(a, x, z) { const p = a.pos, ox = p.x, oz = p.z, w = this.g.world; if (a.fight?.r.fixed || !Number.isFinite(x + z)) return 0; p.x += x; p.z += z; w.collide?.(p, a.radius || 0.5); const h = w.heightAt(p.x, p.z), h0 = w.heightAt(ox, oz); if (h - h0 > Math.max(0.35, hyp(x, z) * 2.2) && p.y < h - 0.6) { p.x = ox; p.z = oz; } const B = this.arena; if (B && a !== this.boss?.creature && a.fight && !a.fight.r.flat) { const d = hyp(p.x - B.pos.x, p.z - B.pos.z), m = B.radius - Math.min(this.girth(a), B.radius * 0.25); if (d > m) { p.x = B.pos.x + (p.x - B.pos.x) * m / d; p.z = B.pos.z + (p.z - B.pos.z) * m / d; } } if (a === this.g.player.body) { this.g.player.pos.x = p.x; this.g.player.pos.z = p.z; } return hyp(p.x - ox, p.z - oz); }
  /** How fast a body of this size can turn, radians per second: the nose of a whale cannot whip round like that of a cat. */
  turnCap(a) { return Math.max(0.9, 17 / Math.max(1, this.front(a))); }
  /** Moves an actor along a direction, stops in front of `target`, tells whether something solid was in the way. */
  drive(a, dir, dist, target) { if (dist <= 0) return false; if (target) { const gap = this.room(a, target) - 0.2; if (gap < dist) dist = Math.max(0, gap); } if (dist < 1e-4) return false; const m = this.shove(a, dir.x * dist, dir.z * dist); return m < dist * 0.45; }

  // ======== hit shapes ========
  /** In front of the head: r counts from the middle of the head circle, which is also where the warning on the ground starts. Rounds of more than half a circle count from the skin. A person who steers a big body also hits what stands right at its chest. */
  arc(A, o) {
    const a = A.actor, y = Math.atan2(A.dir.x, A.dir.z), r = o.r * (A.big ? 1.25 : 1) * (1 + (A.f?.m.wide || 0)), of = A.of || 0, x = a.pos.x + A.dir.x * of, z = a.pos.z + A.dir.z * of; for (const b of this.foes(a, r + of + 8, [])) { if (A.hits.has(b) || !this.level(a, b)) continue; let on;
      if (o.half > 2) on = this.room(a, b) <= r - (A.fr || A.radius); else on = this.fan(b, x, z, y, r, o.half) || (!A.wild && of > 0.5 && this.fan(b, a.pos.x, a.pos.z, y, of, o.half)); if (on) this.strike(A, b, o); }
  }
  /** Is any part of body b inside a fan that starts at x, z? */
  fan(b, x, z, yaw, r, half, inner = 0) { const h = this.hullOf(b), s = Math.sin(b.yaw || 0), k = Math.cos(b.yaw || 0); for (let i = 0; i < h.length; i++) { const w = h[i].s || 0, dx = b.pos.x + s * h[i].f + k * w - x, dz = b.pos.z + k * h[i].f - s * w - z, d = hyp(dx, dz), q = h[i].r; if (d - q > r || d + q < inner) continue; if (d < q + 0.3 || Math.abs(angDiff(yaw, Math.atan2(dx, dz))) <= half + Math.asin(clamp(q / d))) return true; } return false; }
  circle(A, p, r, o) { r *= 1 + (A.f?.m.wide || 0); const y = p === A.actor.pos ? this.foot(A.actor) : p.y; for (const b of this.foes(A.actor, 400, [])) { if (this.edge(b, p.x, p.z) + this.girth(b) * 0.2 > r) continue; if (Math.abs(this.foot(b) - y) > (o.tall || 2.2) + this.tall(b)) continue; if (o.ground && this.hop(b)) continue; this.strike(A, b, { ...o, at: p }); } }
  line(A, len, w, o) { const a = A.actor; if (A.big) w *= 1.5; for (const b of this.foes(a, len + 6, [])) { const h = this.hullOf(b), s = Math.sin(b.yaw || 0), k = Math.cos(b.yaw || 0); for (let i = 0; i < h.length; i++) { const e = h[i].s || 0, dx = b.pos.x + s * h[i].f + k * e - a.pos.x, dz = b.pos.z + k * h[i].f - s * e - a.pos.z, f = dx * A.dir.x + dz * A.dir.z, q = Math.abs(dx * A.dir.z - dz * A.dir.x), r = h[i].r; if (f < -0.3 || f > len + r || q > w + r * 0.85) continue; this.strike(A, b, o); break; } } }
  touch(A, r, o) { const a = A.actor, pad = r - A.radius; for (const b of this.foes(a, r + (A.nose || 0) + 6, [])) if (!A.hits.has(b) && this.room(a, b) < pad && this.level(a, b)) this.strike(A, b, o); }
  level(a, b) { const d = this.foot(b) - this.foot(a); return d < this.tall(a) + 2.4 && d > -this.tall(b) - 1.8; }
  hop(b) { return !!b.fight?.r.hop && b.pos.y - this.g.world.groundAt(b.pos.x, b.pos.y, b.pos.z) > 0.85; } // jumping over ground attacks is a trick of people and duellists
  strike(A, b, o) { if (!(o.power > 0) || A.hits.has(b) || (b.fight?.ride && b.fight.ride.on === A.actor)) return 0; /* nobody hits the one on his own back */ /* power 0 = a move that is not meant to hurt */ A.hits.add(b); if (b.part) { if (A.hits.has(b.part)) return 0; A.hits.add(b.part); } /* a sign on his body and the body itself: one blow, not two */ const K = A.K, s = A.step; return this.hit(A.actor, b, { power: o.power * (A.k || 1) * (A.finisher ? 1.15 : 1), cls: A.cls, kind: A.move.kind, stag: (s ? s.stag : K.stag) * (o.tick ? 0.6 : 1) * (A.charge >= 1 ? 1.35 : 1), kb: o.kb ?? (s ? s.kb : K.kb), heavy: s ? !!s.heavy : !!K.heavy || !!A.finisher || A.charge >= 1, hard: !!K.hard, tick: o.tick, beam: o.beam, at: o.at, basic: A.basic, finisher: A.finisher, name: A.move.name }); }

  // ======== fights start and end ========
  engaged(to, from) { if (!from || this.match || this.same(to, from)) return; const R = (x) => x.fight?.r.wild && !x.boss, w = R(to) ? to : R(from) ? from : null; if (w && !w.fight.custom) { w.fight.brain ||= new Brain(this, w); w.fight.brain.provoke(w === to ? from : to); } if (!to.fight?.r.flat) this.calmT = 0; }
  /** Things that are ready once per fight. */
  freshFight(a) { const T = a.fight; if (T.falls) { T.falls = 0; T.key = ''; } T.wind2 = false; T.lowTold = false; if (T.m.startShield && !T.shield && !T.r.wild) this.shield(a, this.clsOf(a), a.maxHp * T.m.startShield, 14); }
  engage(c, target = this.me, o = {}) { this.state(c); c.fight.brain ||= new Brain(this, c); c.fight.brain.stay = !!o.stay; c.fight.brain.provoke(target, true); if (o.stay) c.fight.brain.target = target; }
  calm(c) { c.fight?.brain?.relax?.(); }
  mood(dt) {
    let foe = this.bossRun?.focus || this.boss?.creature || null, d = 1e9, hot = !!foe || !!this.match; const me = this.me; if (!foe) for (const c of this.fighters) { if (c.team === me.team || c.fight.r.fixed || (!this.match && c.fight.brain?.mode !== 'fight')) continue; hot = true; const q = flat(c.pos, me.pos) - (c === this.g.player.lockTarget ? 100 : 0); if (q < d) { d = q; foe = c; } } this.foe = foe;
    this.calmT = hot ? 0 : this.calmT + dt; const now = hot || this.calmT < 2.5; if (now) this.fightTime += dt; if (now !== this.inFight) { this.inFight = now; if (now) { this.fightTime = 0; this.team.begin(); for (const a of this.fighters) this.freshFight(a); this.g.bus.emit('fight:start', { creature: foe }); if (!this.boss) this.g.audio?.music?.('battle'); } else { this.g.bus.emit('fight:end', { won: this.alive(me) }); this.g.audio?.music?.('explore'); this.danger.length = 0; } }
  }
  /** Who beat whom, for everybody who counts victories. uid = your ring that did most of the work, others = the rest of the three in your hand. won: something of the other side is down. */
  tale(a, by) {
    const R = this.g.rings, T = a.fight, w = T?.wounds; let uid = null, m = 0; if (w) for (const k in w) if (w[k] > m && R?.get?.(k)) { m = w[k]; uid = k; } uid ||= (by?.team === 'player' && by.uid) || R?.worn?.uid || (R?.companion && R.companionRing?.uid) || R?.equipped?.[R.active] || null; const others = (R?.equipped || []).filter((u) => u && u !== uid);
    return { actor: a, by: by || null, won: a.team !== 'player' && !T?.r.own, uid, others, id: a.id || null, level: a.level || 1, stage: a.stage || 0, boss: !!a.boss, tier: a.boss ? a.tier || 0 : 0, legendary: !!a.data?.legendary, risen: !!T?.risen, memory: !!a.memory, duel: !!this.match, time: this.fightTime };
  }
  faint(a, by) {
    const g = this.g, T = a.fight, p = g.player; a.hp = 0; if (T.ride) this.leapOff(a, 'off'); T.giant?.dispose(); if (T.act) this.endAction(T.act); this.clearStatus(a); if (T.shield) this.dropShield(a, false); T.buffStop?.(); T.buffStop = null; T.guard = false; T.hands?.drop(T); T.push.multiplyScalar(0.5); a.stop?.(); if (p.lockTarget === a) p.lockTarget = this.nextLock(this.me, a);
    if (this.match && this.extra.has(a)) { a.alive = false; this.play(a, 'faint'); this.sound('faint', a); this.slow(0.3, 0.6); this.hitstop(0.12); this.shake(0.35, 0.3); g.bus.emit('faint', { ...this.tale(a, by), match: true }); this.match.onFaint?.(a, by); return; }
    if (by?.fight) this.answer(by, 'onWin', a); if (a.team === 'player' && !this.match && a !== p && !T.r.own && this.team.fallen(a, by)) return;
    if (a === p && !this.match && this.team.catchYou(by)) return;
    if (a === p) { a.alive = false; this.play(a, 'faint'); this.sound('player_down', a); this.slow(0.3, 1); g.bus.emit('faint', this.tale(a, by)); g.bus.emit('player:down', { by }); this.bossRun?.lost?.(); for (const c of this.fighters) if (c.team !== 'player') this.calm(c); return; }
    if (a === this.boss?.creature) { this.bossRun.beaten(by); return; }
    a.alive = false; if (T.r.own) { this.play(a, 'faint'); this.sound(T.r.fall || (T.r.fixed ? 'break' : 'animal_down'), a); g.bus.emit('faint', this.tale(a, by)); a.onFaint?.(by); this.extra.delete(a); return; }
    a.state = 'faint'; this.play(a, 'faint'); this.sound('faint', a); g.bus.emit('faint', this.tale(a, by)); if (a.team === 'player') { if (this.bossRun && !a.standin && this.team.left === 0 && p.alive !== false) { g.bus.emit('team:down', { by }); this.bossRun.lost?.(); this.later(1.5, () => { if (p.alive !== false && this.bossRun?.state === 'lost') { this.team.falling = null; p.hp = 0; this.faint(p, by); } }); } return; } this.slow(0.3, 0.55); this.hitstop(0.12); this.shake(0.35, 0.3); this.prize(a);
  }
  /** The beaten creature turns back into its ring, which flies to the player's hand. */
  prize(c, o = {}) {
    const g = this.g, at = new THREE.Vector3(), start = new THREE.Vector3(), wait = o.wait ?? 1.25, cls = this.clsOf(c); let model = null, t = 0, got = false; const drop = () => { if (!model) return; g.scene.remove(model); model.userData.trail?.(); (model.userData.dispose || (() => {}))(); model = null; };
    this.add({ stop: drop, update: (dt) => {
      t += dt; if (t < wait) return true; if (!model && !got) { got = true; this.chest(c, start); g.fx?.burst?.(start, { cls, size: 2.6, power: 1.4 }); g.fx?.shockwave?.(c.pos, { cls, radius: 4 }); this.sound('ring_win', c); if (c.memory) { c.dispose?.(); return false; } /* a memory goes back to its place: you wear its ring already */ try { model = g.rings?.model?.(c.id, { stage: c.stage || 3 }) || null; } catch (e) { model = null; } if (model) { model.scale.setScalar(0.5); model.position.copy(start); g.scene.add(model); const s = g.fx?.trail?.(model, { cls, width: 0.3, time: 1.6 }); model.userData.trail = typeof s === 'function' ? s : null; } c.dispose?.(); }
      const k = clamp((t - wait - 0.7) / 0.75), me = this.me; this.chest(me, at); if (model) { model.rotation.y += dt * 7; model.position.lerpVectors(start, at, k * k * (3 - 2 * k)); model.position.y += Math.sin(k * 3.1416) * 1.6 + Math.min(1, (t - wait) * 2) * 0.8 * (1 - k); model.scale.setScalar(0.5 * (1 - k * 0.75)); }
      if (k < 1) return true; drop(); g.fx?.burst?.(at, { cls, size: 1, power: 0.8 }); this.sound('ring_get', me); const r = g.rings?.add?.(c.id, { level: c.level, stage: c.boss ? undefined : c.stage, from: c.boss ? 'boss' : 'wild' }); g.bus.emit('win', { creature: c, uid: r?.uid, boss: !!c.boss }); return false;
    } });
  }
  deadTick(dt) { const p = this.g.player; if (this.match || p.alive !== false || p.ownsRespawn) return; this.downT += dt; if (this.downT > 4.5 && !p.respawning) { this.downT = 0; if (typeof p.respawn === 'function') p.respawn(); else { p.alive = true; p.hp = p.maxHp; this.g.bus.emit('player:respawn', {}); } } }
  revive() { const p = this.g.player; p.alive = true; p.hp = Math.max(p.hp, Math.round(p.maxHp * 0.7)); const T = this.state(p); T.mercy = 2; T.stagT = T.flinchT = 0; T.held = null; this.clearStatus(p); }
  fillHud() {
    const H = this.hud, p = this.g.player, me = this.me, f = me === p ? this.g.rings?.companion || p : me, T = me.fight, F = f.fight; H.actor = f; H.who = me !== p ? 'worn' : f !== p ? 'companion' : 'human'; let L = null; if (f !== p && F) { const own = f.moveIds || (f.uid && this.g.rings?.get?.(f.uid)?.moves) || null; if (f._load && f._loadKey === F.key && f._loadOwn === own && f._loadN === (own?.length || 0)) L = f._load; else { f._loadKey = F.key; f._loadOwn = own; f._loadN = own?.length || 0; L = f._load = this.loadout(f); } }
    for (let i = 0; i < 4; i++) { const s = H.abilities[i], m = L?.[i] || null; s.move = m; s.hold = 0; if (!m) { s.can = false; s.k = 0; continue; } s.cd = this.cooldown(f, m); s.cdMax = F.cdMax[m.id] || m.cool || 1; s.k = 1 - clamp(s.cd / s.cdMax); s.can = s.cd <= 0 && f.energy >= this.costOf(f, m); s.why = s.cd > 0 ? 'resting' : s.can ? '' : 'energy'; if (F.act?.key === i + 1 && F.act.phase === 'wind') s.hold = Math.min(1, F.act.charge); }
    const fin = f !== p && f.form >= 4 ? this.data(f)?.finisher : null; H.finisher.move = fin || null; H.finisher.k = fin ? 1 - clamp(this.cooldown(f, fin) / (F.cdMax[fin.id] || 1)) : 0; H.finisher.can = !!fin && this.ready(f, fin); if (T) { H.charge = T.charging; H.guard = T.guard; H.guardLeft = T.guardLeft; H.combo = T.combo; }
    if (T?.trick) { const q = this._trick; q.name = T.trick.name; q.text = T.trick.text; q.k = T.trick.id === 'beat' ? (T.streak || 0) / 3 : T.trick.id === 'echo' ? clamp(T.echo) : T.tv; H.trick = q; } else H.trick = null; H.team = this.team.view(); H.left = this.team.left; H.swapWait = Math.max(0, this.team.cool);
  }

  // ======== bosses ========
  /** Starts a boss fight with a creature that is already in the world. opts.tier 1..14 (see tiers.js), opts.arena {pos, radius}. */
  async startBoss(creature, opts = {}) {
    if (!creature || this.bossRun || this.match) return null; opts.wasWild = !!creature.wild && !opts.memory; opts.tier ??= tierFor(creature.level || 10); creature.tier = opts.tier; creature.boss = true; creature.wild = false; creature.team = 'wild'; let Run = BossFight; const load = this.scripts[creature.id]; if (load) { try { const m = await load(); Run = m.Boss || m.default || BossFight; } catch (e) { if (!/Failed to fetch|404|Cannot find|error loading/i.test(String(e))) console.error('boss script ' + creature.id + ': ' + (e?.stack || e)); } }
    this.state(creature).brain?.relax?.(); creature.hp = creature.maxHp; this.bossRun = new Run(this, creature, opts); this.boss = this.bossRun.info; await this.bossRun.start(); return this.boss;
  }
  endBoss() { this.bossRun?.dispose(); this.bossRun = null; this.boss = null; }
}
for (const part of [Rules, Parts, Show, Mods, Bodies, Riding]) for (const k of Object.keys(part)) { if (Object.hasOwn(Combat.prototype, k)) console.error('combat: two methods are called ' + k); Object.defineProperty(Combat.prototype, k, { value: part[k], writable: true, configurable: true }); }
export { SWAP };

// ======== weapons of the human form ========
const BLADE = { quiet: true, anim: 'slash', lock: 1, stag: 5, kb: 2, wind: 0.12, act: 0.05, rec: 0.2, fire(C, A) { const s = A.step, sides = s.pair ? [-1, 1] : [s.side]; for (const k of sides) C.shoot(A, { power: s.p, speed: 34, r: 0.55, home: 6.5, size: 0.8, look: 'blade', spread: -k * 0.42, stag: s.stag, kb: s.kb, light: true, heavy: !!s.heavy && k > 0 }); C.sound('blade', A.actor); } };
const GREAT = { quiet: true, anim: 'throw', lock: 1, stag: 30, kb: 9, wind: 0.1, act: 0.06, rec: 0.36, heavy: false, fire(C, A) { const k = A.charge >= 1 ? 1 : 0.55; C.shoot(A, { power: A.move.power * k / (k === 1 ? 1.6 : 1), speed: 30, r: 0.9, home: 4, size: 1.2 + k, look: 'ring', pierce: k === 1 ? 2 : 0, stag: 30 * k, kb: 9 * k, heavy: true }); C.shake(0.15, 0.15); } };
// ======== one step of a creature's basic combo ========
const CLAW = { anim: 'slash', lock: 1, stag: 6, kb: 3, wind: 0.15, act: 0.08, rec: 0.2, fire(C, A) { const s = A.step, k = clamp((C.data(A.actor)?.moves?.[0]?.power ?? 14) / 14, 0.75, 1.4); if (s.shot) { C.shoot(A, { power: s.p * k, speed: 28, r: 0.5, home: 4, size: 0.6, look: 'orb', light: true, heavy: false }); return; } if (s.ring) C.circle(A, s.go > 0 || s.len > 1.5 ? C.ahead(A, A.radius + 0.9 * (A.s || 1) + (A.nose || 0) * 0.8) : A.actor.pos, s.ring * (A.s || 1) + A.radius * 0.6, { power: s.p * k, kb: s.kb, tall: 3 }); else C.arc(A, { r: reach(A, s.len), half: s.ang, power: s.p * k, kb: s.kb }); if (s.heavy) C.sound('swing_heavy', A.actor, 0.8); const w = A.f.m.wave; if (w && A.last) C.later(0.12, () => { if (C.alive(A.actor)) C.blast(A.actor, A.actor, w.radius + A.radius, w.power, A.cls); }); } };
