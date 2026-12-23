// The battle system: hits, defence, status effects, stagger, the player's fighting controls, the clock (hit-stop and slow moments), wins and losses.
//
// For other builders:
//   combat.me            the actor the player fights as right now: game.player in human form, player.body while a ring is worn
//   combat.hud           {who:'human'|'worn'|'companion', actor, abilities:[{move,cd,cdMax,k,can,why}], finisher:{move,can,k}|null, charge 0..1, guard, guardLeft 0..1, combo} refreshed every frame, same objects every time
//   combat.foe           the wild creature or boss the player is fighting (for the enemy bar), or null;  actor.fight.stag / actor.fight.stagMax = stagger meter;  actor.fight.stagT > 0 while it is open to punishment
//   combat.boss          null or {creature, name, title, cls, phases:[{name, at}], phase, hp, max, stagger 0..1, state, arena:{pos, radius}, time}
//   combat.stats(id|data, level, stage, role)   role 'own' | 'wild' | 'boss' -> {maxHp, atk, def, spd};  combat.loadout(actor) -> up to four moves;  ring entry .moves = [move ids] picks them
//   combat.moveScale(actor)   0..1.3: how fast the actor may walk right now (attacking, guarding, frozen, rooted, slowed). Also written to actor.moveScale every frame.
//   combat.dodge(actor, dir)  start a dodge;  combat.engage(creature, target)  make a creature fight;  combat.calm(creature)  make it stop;  combat.danger  list of warned areas {shape,x,z,yaw,radius,length,angle,left,team}
//   combat.registerBoss(id, () => import('./file.js'))  a module that exports `class Boss extends BossFight`
//   Extra events: 'status {actor,name,word,on,time}', 'stagger {actor,on,time}', 'guard {actor,perfect,broken}', 'dodge {actor,perfect}', 'fight:start {creature}', 'fight:end {won}', 'counter {actor}', 'win {creature,uid}'
import * as THREE from 'three';
import { clamp, angDiff, rand, smooth } from '../util.js';
import { STATUS, STATUS_CLASS, HUMAN, GREAT_RING, TUNE, statsFor, humanStats, growth, comboFor, loadoutFor, kindOf } from './moves.js';
import { Brain } from './ai.js';
import { BossFight, BOSS_SCRIPTS } from './boss.js';

const V = new THREE.Vector3(), W = new THREE.Vector3(), U = new THREE.Vector3(), Q = new THREE.Quaternion(), M4 = new THREE.Matrix4(), UP = new THREE.Vector3(0, 1, 0);
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
const face = (a, y) => { a.yaw = y; if (a.heading !== undefined) { a.heading = y; a.yawRate = 0; } }; // creatures steer by heading, so both must agree

/** Fighting state, kept on every actor as actor.fight */
class Fight {
  constructor(a) {
    this.a = a; this.role = 'wild'; this.key = ''; this.atk = 1; this.def = 1; this.spd = 7; this.act = null; this.cds = {}; this.cdMax = {}; this.combo = 0; this.comboT = 0;
    this.stag = 0; this.stagMax = 100; this.stagT = 0; this.stagLen = 0; this.stagRest = 0; this.poise = 0; this.poiseMax = 30; this.flinchT = 0; this.mercy = 0;
    this.iT = 0; this.dodgeT = 9; this.dodgeLen = 0; this.dodgeDir = new THREE.Vector3(); this.dodgeSpeed = 0; this.dodgeCool = 0; this.wasPerfect = false; this.counterT = 0;
    this.guard = false; this.guardT = 0; this.guardLeft = 1; this.shield = null; this.buffT = 0; this.buffAtk = 1; this.buffSpd = 1; this.buffStop = null; this.push = new THREE.Vector3(); this.air = 0; this.airV = 0; this.build = {}; this.resist = {}; this.held = null; this.hurtT = 99; this.dealtT = 99; this.brain = null; this.immune = false; this.charging = 0; this.rage = 1; this.stamina = 100;
  }
}

export class Combat {
  constructor(game) {
    this.g = game; this.fighters = []; this.things = []; this.danger = []; this.boss = null; this.bossRun = null; this.inFight = false; this.calmT = 9; this.foe = null; this.stopT = 0; this.slowT = 0; this.slowK = 1; this.mine = false; this.cine = null; this.buf = { name: '', t: 0 }; this.holdT = 0; this.wins = []; this.stats = this.stats.bind(this); this.time = 0; this.fightTime = 0; this.off = []; this.downT = 0;
    this.hud = { who: 'human', actor: null, abilities: [0, 1, 2, 3].map(() => ({ move: null, cd: 0, cdMax: 1, k: 1, can: false, why: '' })), finisher: { move: null, can: false, k: 0 }, charge: 0, guard: false, guardLeft: 1, combo: 0, danger: 0 };
    this.scripts = BOSS_SCRIPTS;
  }
  async init() {
    const on = (n, f) => this.off.push(this.g.bus.on(n, f)); on('level', () => { this.dirty = true; }); on('evolve', () => { this.dirty = true; }); on('ring:wear', () => { this.clearInput(); }); on('player:respawn', () => this.revive());
    this.g.player.fight = this.state(this.g.player) && this.g.player.fight; if (this.g.player.hp >= this.g.player.maxHp) this.g.player.hp = this.g.player.maxHp;
  }
  registerBoss(id, loader) { this.scripts[id] = loader; }

  // ======== who is who ========
  get me() { const p = this.g.player; return p.mode === 'creature' && p.body ? p.body : p; }
  data(a) { return a === this.g.player ? null : a.data || this.g.data.byId[a.id]; }
  clsOf(a) { if (a === this.g.player) { const r = this.g.rings?.current; return (r && this.g.data.byId[r.id]?.cls) || 'light'; } return a.cls || this.data(a)?.cls || 'light'; }
  effect(a, b) { const c = this.g.data.classes?.[a]; if (!c || !b) return 1; return c.strong?.includes(b) ? TUNE.strong : c.weak?.includes(b) ? TUNE.weak : 1; }
  stats(id, level, stage, role = 'own') { return statsFor(typeof id === 'string' ? this.g.data.byId[id] : id, level, stage, role); }
  loadout(a) { const d = this.data(a); if (!d) return []; const r = a.uid && this.g.rings?.get?.(a.uid); return loadoutFor(d, Math.min(3, a.stage || 3), r?.moves); }
  humanLevel() { const p = this.g.player, R = this.g.rings; let best = p.level || 1; for (const u of R?.equipped || []) { const r = u && R.get?.(u); if (r) best = Math.max(best, r.level - 1); } return best; }
  roleOf(a) { return a === this.g.player ? 'human' : a === this.g.player.body ? 'worn' : a.boss ? 'boss' : a.team === 'player' ? 'companion' : 'wild'; }
  same(a, b) { return (a.team || 'wild') === (b.team || 'wild'); }

  /** Fighting state of an actor, made the first time and refreshed when its level, stage or role changes. */
  state(a) {
    const T = (a.fight ||= new Fight(a)), role = this.roleOf(a), level = role === 'human' ? this.humanLevel() : a.level || 1, stage = a.form || a.stage || 3, key = role + level + '/' + stage;
    if (T.key !== key) {
      const had = T.key; T.key = key; T.role = role; const d = this.data(a), s = role === 'human' ? humanStats(level) : statsFor(d, level, Math.min(3, stage), role === 'worn' || role === 'companion' ? 'own' : role); T.atk = s.atk; T.def = s.def; T.help = s.help; T.spd = s.spd; T.level = level;
      const big = clamp(a.radius || 0.8, 0.4, 3); T.stagMax = role === 'boss' ? 260 : role === 'wild' ? 78 + s.def * 14 + big * 8 : 100; T.poiseMax = role === 'boss' ? 1e9 : role === 'wild' ? 24 + big * 9 : 30; a.status ||= {}; a.maxEnergy ||= 100; a.energy ??= 100; if (!(a._hp3 > 0) || !had) { const k = a.maxHp ? clamp((a.hp ?? a.maxHp) / a.maxHp) : 1; a.maxHp = s.maxHp; a.hp = Math.max(a.alive === false ? 0 : 1, Math.round(s.maxHp * k)); }
      if (role !== 'human') T.combo3 = comboFor(a);
    }
    return T;
  }
  chest(a, out) { if (a.bonePos) { try { a.bonePos('chest', out); if (Number.isFinite(out.x) && Math.abs(out.x - a.pos.x) < 12) return out; } catch (e) { /* no skeleton yet */ } } return out.set(a.pos.x, a.pos.y + (a.height || 1.6) * 0.55, a.pos.z); }
  mouth(a, out) { if (a.bonePos) { try { a.bonePos(a === this.g.player ? 'handR' : 'head', out); if (Number.isFinite(out.x) && out.distanceTo(a.pos) < 14 && out.distanceTo(a.pos) > 0.1) return out; } catch (e) { /* no skeleton yet */ } } return out.set(a.pos.x + Math.sin(a.yaw) * (a.radius || 0.5), a.pos.y + (a.height || 1.6) * 0.75, a.pos.z + Math.cos(a.yaw) * (a.radius || 0.5)); }
  busy(a) { const T = a.fight; return !!T && (!!T.act || T.stagT > 0 || T.flinchT > 0 || !!T.held || T.dodgeT < T.dodgeLen || !!a.status.freeze || !!a.status.lift); }
  stunned(a) { const T = a.fight; return !!T && (T.stagT > 0 || T.flinchT > 0 || !!T.held || !!a.status?.freeze || !!a.status?.lift); }
  alive(a) { return !!a && a.alive !== false && a.hp > 0; }

  // ======== frame ========
  update(dt) {
    this.time += dt; this.clock(); this.roster(); if (this.dirty) { this.dirty = false; for (const a of this.fighters) this.state(a); }
    this.control(dt); for (let i = 0; i < this.fighters.length; i++) this.tick(this.fighters[i], dt);
    for (let i = this.danger.length - 1; i >= 0; i--) { const d = this.danger[i]; d.left -= dt; if (d.left <= 0 || d.dead) this.danger.splice(i, 1); }
    for (let i = this.things.length - 1; i >= 0; i--) { const t = this.things[i]; if (t.dead || !t.update(dt)) { t.stop?.(); this.things.splice(i, 1); } }
    this.bossRun?.update(dt); this.mood(dt); this.fillHud(); this.cinema();
  }
  roster() {
    const l = this.fighters, p = this.g.player, me = this.me; l.length = 0; if (this.alive(me)) { this.state(me); l.push(me); } if (me !== p) this.state(p);
    for (const c of this.g.creatures.list || []) { if (c === p.body || c === me || c.worn || !this.alive(c) || c.hold || (c.root && c.root.visible === false && !c.boss)) continue; const d = flat(c.pos, me.pos); if (d > 70 && !c.boss) { if (c.fight?.brain?.mode === 'fight') this.calm(c); continue; } if (d > 40 && !c.fight?.brain && !c.boss) continue; this.state(c); const T = c.fight; if (!T.brain) T.brain = new Brain(this, c); l.push(c); }
  }
  foes(a, r = 60, out = (this._foes ||= [])) { out.length = 0; for (const b of this.fighters) if (b !== a && !this.same(a, b) && this.alive(b) && flat(a.pos, b.pos) < r + (b.radius || 0.5)) out.push(b); return out; }

  /** Everything that runs by itself on one actor: timers, energy, pushes, statuses, its current action and its brain. */
  tick(a, dt) {
    const T = a.fight, role = T.role; T.hurtT += dt; T.dealtT += dt; T.dodgeT += dt; if (T.iT > 0) T.iT -= dt; if (T.mercy > 0) T.mercy -= dt; if (T.dodgeCool > 0) T.dodgeCool -= dt; if (T.counterT > 0) T.counterT -= dt; if (T.comboT > 0) { T.comboT -= dt; if (T.comboT <= 0) T.combo = 0; } if (T.flinchT > 0) T.flinchT -= dt;
    for (const k in T.cds) if (T.cds[k] > 0) T.cds[k] -= dt;
    const player = role === 'human' || role === 'worn', rest = !this.inFight; a.energy = Math.min(a.maxEnergy, a.energy + dt * (rest ? 14 : player ? 3.4 : role === 'companion' ? 3 : 7));
    if (role === 'human' && a.stamina !== undefined && !a.ownsStamina) a.stamina = Math.min(a.maxStamina || 100, a.stamina + dt * 26); T.stamina = Math.min(100, T.stamina + dt * 26);
    if (rest && a.hp < a.maxHp && T.hurtT > 6 && player) a.hp = Math.min(a.maxHp, a.hp + a.maxHp * 0.03 * dt); else if (rest && role === 'companion' && T.hurtT > 6) a.hp = Math.min(a.maxHp, a.hp + a.maxHp * 0.02 * dt);
    if (T.poise > 0) T.poise = Math.max(0, T.poise - dt * 9);
    if (T.stagT > 0) { T.stagT -= dt; T.stag = T.stagMax * clamp(T.stagT / T.stagLen); if (T.stagT <= 0) { T.stag = 0; T.stagRest = 2; this.g.bus.emit('stagger', { actor: a, on: false }); T.brain?.rise?.(); } } else if (T.stagRest > 0) T.stagRest -= dt; else if (T.stag > 0 && T.hurtT > 3) T.stag = Math.max(0, T.stag - dt * T.stagMax * 0.05);
    if (T.guard) { T.guardT += dt; } else T.guardLeft = Math.min(1, T.guardLeft + dt * 0.28);
    if (T.shield) { T.shield.t -= dt; if (T.shield.t <= 0) this.dropShield(a, false); } if (T.buffT > 0) { T.buffT -= dt; if (T.buffT <= 0) { T.buffAtk = T.buffSpd = 1; T.buffStop?.(); T.buffStop = null; } }
    this.tickStatus(a, T, dt); if (!this.alive(a)) return;
    if (T.held) { T.held.t -= dt; if (T.held.t <= 0 || !this.alive(T.held.by)) T.held = null; }
    if (T.dodgeT < T.dodgeLen) { const k = 1 - T.dodgeT / T.dodgeLen; this.drive(a, T.dodgeDir, T.dodgeSpeed * (0.35 + 1.3 * k * k) * dt); }
    const l = Math.hypot(T.push.x, T.push.z); if (l > 0.15) { this.shove(a, T.push.x * dt, T.push.z * dt); T.push.multiplyScalar(Math.exp(-6.5 * dt)); } else T.push.set(0, 0, 0);
    if (T.airV !== 0 || T.air > 0) { T.airV -= 22 * dt; T.air += T.airV * dt; if (T.air <= 0) { T.air = 0; T.airV = 0; } else if (a !== this.g.player) a.pos.y = this.g.world.groundAt(a.pos.x, a.pos.y - T.air + 1, a.pos.z) + T.air; }
    if (!player && a.vel && (T.act || T.guard || this.stunned(a) || l > 1.5)) { const k = Math.exp(-11 * dt); a.vel.x *= k; a.vel.z *= k; }
    if (T.act) this.runAction(T.act, dt); if (T.brain && !player) T.brain.update(dt); a.moveScale = this.moveScale(a);
  }
  moveScale(a) {
    const T = a.fight, s = a.status || {}; if (!T) return 1; if (T.stagT > 0 || T.flinchT > 0 || T.held || s.freeze || s.lift || s.root) return 0; let k = T.buffSpd; if (T.dodgeT < T.dodgeLen) return 0; if (T.act) k *= T.act.K.moving ? 0 : T.act.basic ? 0.35 : T.act.phase === 'rec' ? 0.45 : 0.12; else if (T.guard) k *= 0.42; else if (T.charging) k *= 0.5;
    if (s.soak) k *= 0.84; if (s.chill) k *= 0.76; if (s.crush) k *= 0.9; if (T.slowT > this.time) k *= T.slowBy || 1; return k;
  }

  // ======== the player's hands ========
  clearInput() { this.buf.name = ''; this.holdT = 0; const T = this.g.player.fight; if (T) { T.guard = false; T.charging = 0; } }
  canAct() { const g = this.g, p = g.player; return p.alive !== false && p.controlled !== false && !g.ui?.current && !g.rings?.busy && g.input.enabled && !this.cine?.lock; }
  control(dt) {
    const g = this.g, I = g.input, p = g.player, me = this.me, T = me.fight; if (!T || !this.alive(me)) { this.deadTick(dt); return; } this.downT = 0;
    if (!this.canAct()) { this.clearInput(); T.guard = false; T.charging = 0; return; }
    const B = this.buf; if (B.t > 0) { B.t -= dt; if (B.t <= 0) B.name = ''; } for (const n of ['attack', 'ability1', 'ability2', 'ability3', 'ability4', 'dodge', 'transform']) if (I.hit(n)) { B.name = n; B.t = 0.26; }
    if (I.hit('lock') && !p.ownsLock) p.lockTarget = p.lockTarget ? null : this.pickTarget(me, 45, 1.1); if (p.lockTarget && (!this.alive(p.lockTarget) || flat(p.lockTarget.pos, me.pos) > 60)) p.lockTarget = this.nextLock(me, p.lockTarget);
    if (T.held) { if (I.hit('dodge') || I.hit('attack') || I.hit('jump')) { T.held.t -= 0.13; g.fx?.shake?.(0.08, 0.1); } return; }
    if (B.name === 'dodge' && !this.stunned(me)) { B.name = ''; this.dodgeInput(me); return; }
    if (this.stunned(me)) { T.guard = false; T.charging = 0; this.holdT = 0; return; }
    const A = T.act, free = !A || (A.phase === 'rec' && A.rt >= A.rec * (A.basic ? 0.3 : 0.7)), g0 = T.guard; T.guard = I.is('guard') && (!A || (A.basic && A.phase === 'rec')) && T.guardLeft > 0.02 && T.dodgeT > T.dodgeLen; if (T.guard && !g0) { T.guardT = 0; if (A) this.endAction(A); this.play(me, 'guard'); this.sound('guard_up', me); } if (T.guard) { this.turnTo(me, this.pickTarget(me, 30, 1.2), dt * 14); }
    if (B.name === 'transform' && this.finish()) { B.name = ''; return; }
    const n = B.name[0] === 'a' && B.name[1] === 'b' ? +B.name[7] : 0; if (n) { if (me === p) { if (this.order(n - 1)) B.name = ''; } else if (free || A?.basic) { const m = this.loadout(me)[n - 1]; if (m && this.ready(me, m)) { B.name = ''; if (A) this.endAction(A); this.start(me, m, { target: this.pickTarget(me, 40, 1.3) }); } else if (m && B.t > 0.2) this.deny(me, m); } return; }
    const hold = I.is('attack'); this.holdT = hold ? this.holdT + dt : 0;
    if (me === p) { // blades, and the great ring when held
      if (B.name === 'attack' && !T.guard && this.nextBasic(me, free)) B.name = ''; else if (hold && !T.act && this.holdT > 0.24 && !T.guard) { if (!T.charging) { this.sound('charge_ring', me); T.chargeStop = g.fx?.aura?.(me, { cls: this.clsOf(me), strength: 0.5 }) || null; } T.charging = Math.min(1, T.charging + dt / 0.75); this.turnTo(me, this.pickTarget(me, 40, 1.2), dt * 12); }
      if (!hold && T.charging) { const k = T.charging; T.charging = 0; T.chargeStop?.(); T.chargeStop = null; if (k > 0.45) this.greatRing(me, k); }
    } else if ((B.name === 'attack' || (hold && this.holdT > 0.2)) && !T.guard && this.nextBasic(me, free)) B.name = '';
  }
  deny(me, m) { const now = this.time; if (now - (this._deny || -9) < 0.8) return; this._deny = now; this.sound('denied', me); this.g.bus.emit('ability:no', { move: m, why: (me.fight.cds[m.id] || 0) > 0 ? 'resting' : 'energy' }); }
  /** The direction the player pushes, seen from the camera. False when the stick is at rest. */
  wish(out) { const p = this.g.player, m = this.g.input.move, f = Math.atan2(p.aim.x, p.aim.z), s = Math.sin(f), c = Math.cos(f); if (Math.hypot(m.x, m.y) < 0.2) return false; out.set(s * m.y - c * m.x, 0, c * m.y + s * m.x).normalize(); return true; }
  dodgeInput(me) { const t = this.g.player.lockTarget; if (!this.wish(V)) { if (t) V.set(me.pos.x - t.pos.x, 0, me.pos.z - t.pos.z).normalize(); else V.set(-Math.sin(me.yaw), 0, -Math.cos(me.yaw)); } this.dodge(me, V); }
  /** Short quick step. The first 0.3 s cannot be hit; being missed in the first 0.24 s is a perfect dodge. */
  dodge(a, dir, o = {}) {
    const T = this.state(a); if (T.dodgeCool > 0 || T.held || T.stagT > 0) return false; const player = T.role === 'human' || T.role === 'worn'; if (player) { const pool = a.stamina !== undefined ? a : T; if (pool.stamina < 12) { this.sound('denied', a); return false; } pool.stamina -= 20; }
    if (T.act) this.endAction(T.act); T.flinchT = 0; T.guard = false; T.charging = 0; T.chargeStop?.(); T.chargeStop = null; T.dodgeT = 0; T.dodgeLen = o.time || (player ? 0.4 : 0.42); T.dodgeCool = player ? 0.5 : 2.2; T.dodgeSpeed = (o.len || (player ? 4.4 + (a.radius || 0.5) * 0.8 : 4.6)) / T.dodgeLen / 0.78; T.iT = o.safe ?? (player ? 0.31 : 0.24); T.wasPerfect = false; T.dodgeDir.copy(dir).setY(0).normalize(); if (T.dodgeDir.lengthSq() < 0.5) T.dodgeDir.set(0, 0, 1);
    if (o.move === false) T.dodgeLen = 0; this.play(a, 'dodge', { dir: T.dodgeDir }); this.sound('dodge', a); this.g.fx?.trail && a.root && T.dodgeLen && this.trail(a, this.clsOf(a), 0.5 + (a.radius || 0.4) * 0.5, 0.35); this.g.bus.emit('dodge', { actor: a, perfect: false }); return true;
  }
  nextBasic(me, free) {
    const T = me.fight, A = T.act; if (A && !(A.basic && A.phase === 'rec' && A.rt >= A.rec * 0.3) && !free) return false; if (A) this.endAction(A); if (T.charging) return false; return !!this.basic(me);
  }
  /** One step of the basic combo. Works for the player in both forms and for every creature. */
  basic(a, o = {}) {
    const T = this.state(a); if (this.stunned(a) || T.act) return null; const human = T.role === 'human', L = human ? HUMAN : T.combo3, s = L[T.combo % L.length], target = o.target || (T.role === 'human' || T.role === 'worn' ? this.pickTarget(a, human ? 32 : 9 + a.radius, 1.3) : null), last = T.combo % L.length === L.length - 1; T.combo = (T.combo + 1) % L.length; T.comboT = 0.95;
    const A = this.begin(a, { move: { id: 'basic', name: s.name || 'Strike', kind: human ? 'bolt' : 'slash', power: s.p, cost: 0, cool: 0, range: human ? 20 : 3, stage: 1 }, K: human ? BLADE : CLAW, target, basic: true, step: s, last, w: s.w, act: s.a, rec: s.r, rate: o.rate || 1 }); return A;
  }
  greatRing(a, k) { const T = a.fight, A = this.begin(a, { move: GREAT_RING, K: GREAT, target: this.pickTarget(a, 45, 1.2), w: 0.1, act: 0.06, rec: 0.36, charge: k }); this.sound('great_ring', a); T.combo = 0; return A; }
  /** The ability keys in human form give orders to the creature at your side. */
  order(i) { const c = this.g.rings?.companion; if (!this.alive(c) || !c.fight) return false; const m = this.loadout(c)[i], t = this.pickTarget(this.g.player, 45, 1.4); if (!m) return false; if (!this.ready(c, m)) { this.deny(c, m); return false; } if (!t && kindOf(m).role !== 'self') return false; c.fight.brain ||= new Brain(this, c); c.fight.brain.order(m, t); return true; }
  finish() { const f = this.me === this.g.player ? this.g.rings?.companion : this.me; if (!f || !(f.form >= 4) || !this.alive(f)) return false; const m = this.data(f)?.finisher, best = this.g.rings?.bestForm?.() || 4; if (!m || best > f.form || !this.ready(f, m)) return false; const t = this.pickTarget(this.me, 40, 2); if (f.fight.act) this.endAction(f.fight.act); return !!this.start(f, m, { target: t, finisher: true }); }

  /** What the player means to hit: the locked target, or the best foe near the middle of the view. */
  pickTarget(me, r = 30, wide = 1.2) {
    const p = this.g.player, k = p.lockTarget; if (this.alive(k) && !this.same(k, me) && flat(k.pos, me.pos) < r + 25) return k; const aim = Math.atan2(p.aim.x, p.aim.z); let best = null, bs = 1e9;
    for (const b of this.fighters) { if (b === me || this.same(b, me) || !this.alive(b)) continue; const d = flat(b.pos, me.pos) - (b.radius || 0.5); if (d > r) continue; const hot = b.fight?.brain?.mode === 'fight' || b.boss, off = Math.abs(angDiff(aim, Math.atan2(b.pos.x - me.pos.x, b.pos.z - me.pos.z))); if (off > (hot ? wide * 1.6 : wide * 0.55) && d > 4) continue; const s = d * (hot ? 0.6 : 1.4) + off * 14; if (s < bs) { bs = s; best = b; } } return best;
  }
  nextLock(me, old) { let b = null, bd = 32; for (const c of this.foes(me, 32)) if (c !== old && (c.fight.brain?.mode === 'fight' || c.boss)) { const d = flat(c.pos, me.pos); if (d < bd) { bd = d; b = c; } } return b; }

  // ======== actions ========
  finisherOf(a) { return a && a !== this.g.player && a.form >= 4 ? this.data(a)?.finisher || null : null; }
  cooldown(a, m) { return Math.max(0, a.fight?.cds[m.id] || 0); }
  ready(a, m) { return this.cooldown(a, m) <= 0 && a.energy >= (m.cost || 0); }
  /** Public: use a move. Returns the action or null when the actor cannot do it now. */
  cast(actor, move, o = {}) { return this.start(actor, move, o); }
  start(a, move, o = {}) {
    const T = this.state(a), K = kindOf(move); if (!this.alive(a) || T.act || this.stunned(a)) return null; if (!o.free && !this.ready(a, move)) return null; if (!o.free) { a.energy -= move.cost || 0; const wildish = T.role === 'wild' || T.role === 'boss'; T.cds[move.id] = T.cdMax[move.id] = Math.max(0.4, (move.cool || 1) * (T.role === 'companion' ? 1.5 : wildish ? 0.9 : 0.85)); }
    const hostile = T.role === 'wild' || T.role === 'boss', w = hostile ? Math.max(K.wind * 1.45, T.role === 'boss' ? 0.62 : 0.7) * (o.quick ? 0.74 : 1) : K.wind; T.combo = 0;
    const A = this.begin(a, { move, K, target: o.target || null, dir: o.dir, w, act: K.act, rec: K.rec * (hostile ? 1.25 : 1), finisher: o.finisher, rate: o.rate || 1, big: !!(o.finisher || o.big) }); this.g.bus.emit('cast', { actor: a, move, finisher: !!o.finisher });
    if (o.finisher) { A.power = 1; this.slow(0.35, 0.5); this.g.fx?.flash?.(this.g.data.classes[A.cls]?.color || '#fff', 0.35, 0.4); const me = this.me; if (a === me) T.iT = Math.max(T.iT, A.w + 0.4); } return A;
  }
  begin(a, o) {
    const T = a.fight, A = { actor: a, f: T, role: T.role, cls: this.clsOf(a), wild: T.role === 'wild' || T.role === 'boss', boss: T.role === 'boss', radius: a.radius || 0.5, phase: 'wind', t: 0, at: 0, rt: 0, hits: new Set(), locked: false, ...o }; A.dir = new THREE.Vector3(Math.sin(a.yaw), 0, Math.cos(a.yaw)); T.act = A; T.guard = false; if (o.dir) { A.dir.copy(o.dir).setY(0).normalize(); A.fixed = true; }
    if (T.role === 'worn' && A.move.kind === 'dash' && !(A.move.power > 0) && this.wish(V)) { A.dir.copy(V); A.fixed = true; face(a, Math.atan2(V.x, V.z)); } else if (T.role === 'human' || T.role === 'worn') { if (A.target) this.faceTarget(A); else { const p = this.g.player, m = this.g.input.move; if (Math.hypot(m.x, m.y) < 0.2 || T.role === 'human') face(a, Math.atan2(p.aim.x, p.aim.z)); A.dir.set(Math.sin(a.yaw), 0, Math.cos(a.yaw)); } } else a.stop?.();
    A.lockAt = A.w * (A.wild ? Math.min(A.K.lock ?? 0.5, 0.36) : A.K.lock ?? 0.8); this.play(a, o.step?.anim || A.K.anim, { time: (A.w + A.act + A.rec) / A.rate, wind: A.w / A.rate, move: A.move, step: T.combo }); if (A.wild) this.sound('windup', a, 0.6); else if (A.basic) this.sound('swing', a, 0.7); A.K.begin?.(this, A); this.windLook(A); return A;
  }
  runAction(A, dt) {
    const a = A.actor, T = A.f; dt *= A.rate * (A.boss ? T.rage : 1); if (A.phase === 'wind') {
      A.t += dt; if (A.t < A.lockAt) { if (!A.fixed && A.target && this.alive(A.target)) { this.turn(A, dt * (A.wild ? (a.status.dazzle ? 0.8 : 5.5) : 16)); } } else if (!A.locked) { A.locked = true; if (A.wild) this.warn(A); }
      if (A.t < A.w) return; A.phase = 'on'; A.at = 0; if (!A.locked && A.wild) this.warn(A); if (!A.wild && A.target && !A.fixed) this.faceTarget(A);
      const go = (A.step ? A.step.go : A.K.lunge) || 0; if (go && !a.status.root) { const gap = A.target ? flat(a.pos, A.target.pos) - A.radius - (A.target.radius || 0.5) - 0.5 : 99; T.push.addScaledVector(A.dir, (go < 0 ? go : clamp(Math.min(go * (A.wild ? 1.25 : 1.15), gap), 0, 9)) * 6.5); } if (A.K.leap && a === this.g.player) a.vel.y = 5;
      this.castLook(A); A.K.fire?.(this, A);
    }
    if (A.phase === 'on') { A.at += dt; if (!A.dead) A.K.tick?.(this, A, dt); if (A.held) this.runHold(A, dt); if (A.at < A.act || T.act !== A) return; A.phase = 'rec'; A.rt = 0; A.K.end?.(this, A); return; }
    A.rt += dt; if (A.rt >= A.rec) this.endAction(A);
  }
  endAction(A) { if (A.phase === 'on') A.K.end?.(this, A); A.dead = true; A.warnStop?.(); A.warnStop = null; if (A.zone) A.zone.dead = true; A.windStop?.(); A.windStop = null; if (A.f.act === A) A.f.act = null; if (A.held) { const H = A.held.fight; if (H) H.held = null; A.held = null; } }
  turn(A, max) { const t = A.target; if (!t) return; const y = Math.atan2(t.pos.x - A.actor.pos.x, t.pos.z - A.actor.pos.z), d = clamp(angDiff(A.actor.yaw, y), -max, max); face(A.actor, A.actor.yaw + d); A.dir.set(Math.sin(A.actor.yaw), 0, Math.cos(A.actor.yaw)); }
  turnTo(a, t, max) { if (!t) return; const y = Math.atan2(t.pos.x - a.pos.x, t.pos.z - a.pos.z); face(a, a.yaw + clamp(angDiff(a.yaw, y), -max, max)); }
  faceTarget(A) { const t = A.target; if (!t) return; face(A.actor, Math.atan2(t.pos.x - A.actor.pos.x, t.pos.z - A.actor.pos.z)); A.dir.set(Math.sin(A.actor.yaw), 0, Math.cos(A.actor.yaw)); }
  ahead(A, d) { return new THREE.Vector3(A.actor.pos.x + A.dir.x * d, A.actor.pos.y, A.actor.pos.z + A.dir.z * d); }

  // ======== moving bodies ========
  shove(a, x, z) { const p = a.pos, ox = p.x, oz = p.z; p.x += x; p.z += z; this.g.world.collide?.(p, a.radius || 0.5); const h = this.g.world.heightAt(p.x, p.z), h0 = this.g.world.heightAt(ox, oz); if (h - h0 > Math.max(0.35, Math.hypot(x, z) * 2.2) && p.y < h - 0.6) { p.x = ox; p.z = oz; } const B = this.boss?.arena; if (B && a !== this.boss.creature) { const d = Math.hypot(p.x - B.pos.x, p.z - B.pos.z), m = B.radius - (a.radius || 0.5); if (d > m) { p.x = B.pos.x + (p.x - B.pos.x) * m / d; p.z = B.pos.z + (p.z - B.pos.z) * m / d; } } return Math.hypot(p.x - ox, p.z - oz); }
  /** Moves an actor along a direction, stops in front of `target`, tells whether something solid was in the way. */
  drive(a, dir, dist, target) { if (dist <= 0) return false; if (target) { const gap = flat(a.pos, target.pos) - (a.radius || 0.5) - (target.radius || 0.5) - 0.2; if (gap < dist) dist = Math.max(0, gap); } if (dist < 1e-4) return false; const m = this.shove(a, dir.x * dist, dir.z * dist); return m < dist * 0.45; }

  // ======== hit shapes ========
  arc(A, o) { const a = A.actor, y = Math.atan2(A.dir.x, A.dir.z); for (const b of this.foes(a, o.r + 6, [])) { const d = flat(a.pos, b.pos), br = b.radius || 0.5; if (d - br > o.r || !this.level(a, b)) continue; if (d > br + 0.3 && Math.abs(angDiff(y, Math.atan2(b.pos.x - a.pos.x, b.pos.z - a.pos.z))) > o.half + Math.asin(clamp(br / d))) continue; this.strike(A, b, o); } }
  circle(A, p, r, o) { for (const b of this.foes(A.actor, 400, [])) { if (Math.hypot(b.pos.x - p.x, b.pos.z - p.z) - (b.radius || 0.5) * 0.8 > r) continue; if (Math.abs(b.pos.y - p.y) > (o.tall || 2.2) + (b.height || 1.6)) continue; if (o.ground && this.hop(b)) continue; this.strike(A, b, { ...o, at: p }); } }
  line(A, len, w, o) { const a = A.actor; for (const b of this.foes(a, len + 4, [])) { const dx = b.pos.x - a.pos.x, dz = b.pos.z - a.pos.z, f = dx * A.dir.x + dz * A.dir.z, s = Math.abs(dx * A.dir.z - dz * A.dir.x); if (f < -0.3 || f > len + (b.radius || 0.5) || s > w + (b.radius || 0.5) * 0.85) continue; this.strike(A, b, o); } }
  touch(A, r, o) { const a = A.actor; for (const b of this.foes(a, r + 4, [])) if (flat(a.pos, b.pos) < r + (b.radius || 0.5) && this.level(a, b)) this.strike(A, b, o); }
  level(a, b) { const d = b.pos.y - a.pos.y; return d < (a.height || 1.6) + 2.4 && d > -(b.height || 1.6) - 1.8; }
  hop(b) { if (b !== this.g.player && b !== this.g.player.body) return false; return b.pos.y - this.g.world.groundAt(b.pos.x, b.pos.y, b.pos.z) > 0.85; } // jumping over ground attacks is a player's trick
  strike(A, b, o) { if (!(o.power > 0) || A.hits.has(b)) return 0; /* power 0 = a move that is not meant to hurt */ A.hits.add(b); const K = A.K, s = A.step; return this.hit(A.actor, b, { power: o.power * (A.finisher ? 1.15 : 1), cls: A.cls, kind: A.move.kind, stag: (s ? s.stag : K.stag) * (o.tick ? 0.6 : 1), kb: o.kb ?? (s ? s.kb : K.kb), heavy: s ? !!s.heavy : !!K.heavy || !!A.finisher, hard: !!K.hard, tick: o.tick, beam: o.beam, at: o.at, basic: A.basic, finisher: A.finisher, name: A.move.name }); }

  // ======== the hit itself ========
  hit(from, to, o) {
    const T = this.state(to), F = from ? this.state(from) : null; if (!this.alive(to) || !(o.power > 0)) return 0; const player = T.role === 'human' || T.role === 'worn'; if (to.invulnerable || (player && this.g.rings?.busy)) return 0; if (T.immune) { if (!(this._imm > this.time)) { this._imm = this.time + 0.7; this.number(to, 'Guarded', 'word'); } return 0; }
    if (T.iT > 0 && !o.sure) { this.missed(to, from, o); return 0; } if (T.mercy > 0 && !o.tick && !o.sure) return 0;
    const sx = o.at ? o.at.x : from ? from.pos.x : to.pos.x, sz = o.at ? o.at.z : from ? from.pos.z : to.pos.z; let kx = to.pos.x - sx, kz = to.pos.z - sz, kl = Math.hypot(kx, kz); if (kl < 0.05 && from) { kx = Math.sin(from.yaw); kz = Math.cos(from.yaw); kl = 1; } kx /= kl || 1; kz /= kl || 1;
    const role = F?.role || 'wild', human = role === 'human'; let eff = this.effect(o.cls, this.clsOf(to)); if (T.role === 'human') eff = 1; if (human) eff = 1 + (eff - 1) * TUNE.humanSoft;
    let n = (o.power || 0) * (F ? F.atk * F.buffAtk * F.rage * (from.boost || 1) * (from.care || 1) : 1) * (TUNE.dmg[role] ?? 1) / T.def * eff * rand(0.95, 1.05), crit = false, word = '';
    const st = to.status, sf = from?.status || {}; if (st.hex) n *= 1.18; if (st.soak && (o.cls === 'electric' || o.cls === 'ice')) n *= 1.3; if (st.shock) n *= 1.1; if (sf.charm) n *= 0.68; if (sf.dazzle) n *= 0.82; if (st.freeze && o.heavy) { n *= 1.5; word = 'Shatter'; this.endStatus(to, 'freeze'); }
    if (F && F.counterT > 0 && !o.tick) { n *= TUNE.counter; crit = true; word = 'Counter'; F.counterT = 0; this.g.bus.emit('counter', { actor: from }); } else if (T.stagT > 0) { n *= TUNE.staggered; crit = !o.tick; } else if (!o.tick && Math.random() < (F && !((role === 'wild') || role === 'boss') ? 0.07 : 0)) { n *= TUNE.crit; crit = true; }
    if (T.guard && !o.hard && !o.sure) { const face = angDiff(to.yaw, Math.atan2(-kx, -kz)); if (Math.abs(face) < 1.75) { if (T.guardT < 0.2 && !o.tick) return this.perfectGuard(to, from, o); return this.blocked(to, from, n, o, kx, kz); } }
    return this.apply(to, { amount: n, cls: o.cls, from, kind: o.kind, crit, word, eff, stag: (o.stag || 0) * (role === 'companion' ? 0.4 : 1) * (crit ? 1.25 : 1) * (st.crush ? 1.5 : 1) * (o.cls === 'earth' ? 1.25 : 1) * (eff > 1 ? 1.2 : eff < 1 ? 0.8 : 1), knock: (o.kb || 0), kx, kz, tick: o.tick, heavy: o.heavy, build: o.build ?? (o.power || 0) * (o.basic ? 0.55 : o.finisher ? 0.6 : 1.15) * (human ? 0.5 : 1), basic: o.basic, finisher: o.finisher, name: o.name });
  }
  /** Public: hurt someone directly (lava, falls, traps). Class strengths count, guard and dodges do not. */
  damage(target, o = {}) { if (!this.alive(target)) return 0; this.state(target); if (target.invulnerable || target.fight.immune) return 0; const eff = o.cls && target.fight.role !== 'human' ? this.effect(o.cls, this.clsOf(target)) : 1; let kx = 0, kz = 0; if (o.from?.pos) { kx = target.pos.x - o.from.pos.x; kz = target.pos.z - o.from.pos.z; const l = Math.hypot(kx, kz) || 1; kx /= l; kz /= l; } return this.apply(target, { stag: 0, build: 0, tick: !(o.knock > 0), ...o, amount: (o.amount || 0) * eff, eff, knock: o.knock || 0, kx, kz }); }

  apply(to, o) {
    const g = this.g, T = to.fight, from = o.from || null, F = from?.fight, player = T.role === 'human' || T.role === 'worn', mine = from && (from === this.me); let n = Math.max(o.amount > 0 ? 1 : 0, o.amount);
    if (T.shield && n > 0) { const s = T.shield, k = Math.min(s.hp, n); s.hp -= k; n -= k; T.hurtT = 0; g.fx?.burst?.(this.point(to, o.kx, o.kz, W), { cls: s.cls, size: 0.6, power: 0.5 }); this.sound('shield_hit', to); if (s.hp <= 0) this.dropShield(to, true); if (n < 1) { this.number(to, 'Blocked', 'word'); this.engaged(to, from); return 0; } }
    if (F?.role === 'companion' && to.hp / to.maxHp < 0.12 && !to.boss) n *= 0.4; // helpers leave the last blow to the player
    n = Math.round(n); const dealt = this.bossRun && to === this.boss?.creature ? this.bossRun.take(n) : Math.min(to.hp, n); to.hp = Math.max(0, to.hp - dealt); T.hurtT = 0; if (F) F.dealtT = 0;
    if (from && to.status.shade && dealt > 0 && this.alive(from)) this.heal(from, dealt * (F.role === 'wild' || F.role === 'boss' ? 0.5 : 0.12), { quiet: true });
    if (from && !o.tick) { from.energy = Math.min(from.maxEnergy, from.energy + (o.basic ? 5.5 : 1.5)); } if (player) to.energy = Math.min(to.maxEnergy, to.energy + 3);
    if (to.hp > 0) this.engaged(to, from); g.bus.emit('hit', { target: to, from, amount: n, cls: o.cls, crit: !!o.crit, kind: o.kind, effect: o.eff || 1, tick: !!o.tick }); if (to.boss && this.boss) this.bossRun.changed = true; this.showHit(to, o, n, mine, player);
    if (to.hp <= 0) { this.faint(to, from); return n; } T.brain?.hurt?.(from, n, o);
    if (o.stag && T.stagT <= 0 && T.stagRest <= 0 && !player) { T.stag += o.stag; if (T.stag >= T.stagMax) this.stagger(to, T.role === 'boss' ? 5.5 : 3.2); }
    if (o.build && o.cls && this.alive(to)) this.addBuild(to, o.cls, o.build, from);
    const weight = T.role === 'boss' ? 0.06 : 1 / Math.max(0.7, (to.radius || 0.6) * 1.1), kb = o.knock * weight * (T.act?.K.heavy && !player ? 0.3 : 1); if (kb > 0.2 && !to.status.root) { T.push.x += o.kx * kb * 1.5; T.push.z += o.kz * kb * 1.5; }
    if (!o.tick && T.stagT <= 0) { if (player) { if (!(T.act?.K.heavy && T.act.phase === 'on')) { if (T.act) this.endAction(T.act); T.charging = 0; const big = o.heavy && o.knock >= 9; T.flinchT = big ? 0.62 : 0.24; T.mercy = T.flinchT + (big ? 0.6 : TUNE.mercy); T.combo = 0; this.play(to, big ? 'stagger' : 'hit'); } } else { T.poise += (o.stag || 0) * (o.crit ? 1.4 : 1); if (T.poise >= T.poiseMax && !(T.act && T.act.K.heavy)) this.flinch(to, 0.42); else if (!T.act && T.role !== 'boss') this.play(to, 'hit', { soft: true }); } }
    return n;
  }
  flinch(a, t = 0.4) { const T = a.fight; if (T.role === 'boss') return; T.poise = -T.poiseMax * 0.9; if (T.act) this.endAction(T.act); T.flinchT = Math.max(T.flinchT, t); a.stop?.(); this.play(a, 'hit'); T.brain?.flinched?.(); }
  stagger(a, time) { const T = a.fight; if (T.act) this.endAction(T.act); T.stagT = T.stagLen = time; T.poise = 0; T.flinchT = 0; a.stop?.(); this.play(a, 'stagger', { time }); this.sound('stagger', a); this.number(a, 'Staggered', 'stagger'); this.g.fx?.shockwave?.(a.pos, { cls: 'light', radius: 3 + (a.radius || 1) }); this.hitstop(0.11); this.slow(0.4, 0.45); this.shake(0.35, 0.3); this.g.bus.emit('stagger', { actor: a, on: true, time }); }
  blocked(to, from, n, o, kx, kz) {
    const T = to.fight, k = Math.max(1, Math.round(n * TUNE.guard)), cost = clamp(n / to.maxHp * 1.9, 0.02, 0.6) * (o.heavy ? 1.3 : 1); T.guardLeft -= cost; to.hp = Math.max(1, to.hp - k); T.hurtT = 0; T.push.x += kx * (o.kb || 2) * 0.7; T.push.z += kz * (o.kb || 2) * 0.7; this.g.bus.emit('hit', { target: to, from, amount: k, cls: o.cls, crit: false, blocked: true, kind: o.kind }); this.g.fx?.burst?.(this.point(to, kx, kz, W), { cls: 'light', size: 0.6, power: 0.5 }); this.number(to, String(k), 'block'); this.sound('guard', to); if (!o.tick) this.hitstop(0.03); this.engaged(to, from);
    if (T.guardLeft <= 0) { T.guardLeft = 0; T.guard = false; T.flinchT = 1; T.mercy = 0.35; this.play(to, 'stagger', { time: 1 }); this.number(to, 'Guard broken', 'word'); this.sound('guard_break', to); this.shake(0.4, 0.3); this.g.bus.emit('guard', { actor: to, broken: true }); } else this.g.bus.emit('guard', { actor: to, perfect: false }); return k;
  }
  perfectGuard(to, from, o) {
    const T = to.fight; T.counterT = 2.2; T.guardLeft = Math.min(1, T.guardLeft + 0.25); to.energy = Math.min(to.maxEnergy, to.energy + 15); T.mercy = 0.25; this.number(to, 'Perfect guard', 'perfect'); this.sound('perfect', to); this.g.fx?.burst?.(this.point(to, 0, 0, W), { cls: 'light', size: 1.4, power: 1 }); this.g.fx?.shockwave?.(to.pos, { cls: 'light', radius: 3 }); this.hitstop(0.09); this.slow(0.45, 0.3); this.g.bus.emit('guard', { actor: to, perfect: true });
    if (from && !o.proj && this.alive(from)) { const F = from.fight; if (F.stagT <= 0 && F.stagRest <= 0) { F.stag += F.role === 'boss' ? 34 : 38; if (F.stag >= F.stagMax) this.stagger(from, F.role === 'boss' ? 5.5 : 3.2); else if (F.role !== 'boss') { if (F.act && !F.act.K.moving) this.endAction(F.act); F.flinchT = Math.max(F.flinchT, 0.7); this.play(from, 'hit'); } } } return -1;
  }
  missed(to, from, o) { const T = to.fight; if (o.tick || T.wasPerfect || T.dodgeT > 0.26 || !(T.role === 'human' || T.role === 'worn')) return; T.wasPerfect = true; T.counterT = 2.4; T.iT = Math.max(T.iT, 0.42); T.dodgeCool = 0; to.energy = Math.min(to.maxEnergy, to.energy + 16); const pool = to.stamina !== undefined ? to : T; pool.stamina = Math.min(100, pool.stamina + 20); this.number(to, 'Perfect dodge', 'perfect'); this.sound('perfect_dodge', to); this.slow(0.28, 0.75); this.g.bus.emit('dodge', { actor: to, perfect: true, from }); }

  heal(a, n, o = {}) { if (!this.alive(a)) return 0; const T = this.state(a); if (a.status.venom) n *= 0.6; n = Math.round(Math.min(a.maxHp - a.hp, n)); if (n <= 0) return 0; a.hp += n; if (!o.quiet) { this.number(a, '+' + n, 'heal'); this.sound('heal', a, 0.6); } this.g.bus.emit('heal', { actor: a, amount: n }); if (T.role === 'boss' && this.bossRun) this.bossRun.changed = true; return n; }

  // ======== status effects ========
  addBuild(a, cls, n, by) { const S = STATUS[cls], T = a.fight; if (!S) return; const player = T.role === 'human' || T.role === 'worn'; if (a.status[S.name] && !['chill', 'venom'].includes(S.name)) return; const b = (T.build[S.name] = (T.build[S.name] || 0) + n * (T.role === 'boss' ? 0.6 : player ? 0.62 : 1) / (T.resist[S.name] || 1)); if (b >= S.need) { T.build[S.name] = 0; T.resist[S.name] = Math.min(4, (T.resist[S.name] || 1) * (T.role === 'boss' ? 1.35 : 1.15)); if (S.name === 'chill' && a.status.chill) { this.endStatus(a, 'chill'); this.setStatus(a, 'freeze', by); } else this.setStatus(a, S.name, by); } }
  setStatus(a, name, by, time) {
    const cls = STATUS_CLASS[name], S = name === 'freeze' ? STATUS.freeze : STATUS[cls], T = this.state(a), hard = ['freeze', 'root', 'lift'].includes(name), player = T.role === 'human' || T.role === 'worn', dur = (time || S.time) * (T.role === 'boss' ? (hard ? 0.45 : 0.7) : player ? (hard ? 0.6 : 0.8) : 1), old = a.status[name];
    if (old) { old.t = dur; old.stacks = Math.min(4, (old.stacks || 1) + 1); old.by = by; return; } const s = (a.status[name] = { t: dur, dur, stacks: 1, by, power: by?.fight ? by.fight.atk * (TUNE.dmg[by.fight.role] ?? 1) * (by.boost || 1) : growth(T.level), next: 0.5, cls }); s.stop = this.g.fx?.aura?.(a, { cls, strength: 0.45, status: name }) || null;
    if (name === 'freeze' || name === 'lift') { if (T.act) this.endAction(T.act); a.stop?.(); this.play(a, 'hit'); } if (name === 'lift' && T.role !== 'boss') { if (a === this.g.player) a.vel.y = 7; else if (a.leap && !player) a.leap(8); else T.airV = 8.5; } if (name === 'shock' && T.role !== 'boss' && !player) this.flinch(a, 0.35); if (name === 'dazzle' && player) this.g.fx?.flash?.('#fff3c0', 0.35, 0.6);
    this.number(a, S.word, 'status-' + name); this.sound('status_' + name, a); this.g.bus.emit('status', { actor: a, name, word: S.word, on: true, time: dur });
  }
  endStatus(a, name) { const s = a.status[name]; if (!s) return; delete a.status[name]; if (typeof s.stop === 'function') s.stop(); this.g.bus.emit('status', { actor: a, name, on: false }); }
  clearStatus(a) { for (const k of Object.keys(a.status || {})) this.endStatus(a, k); }
  tickStatus(a, T, dt) {
    for (const name in a.status) { const s = a.status[name]; if (!s || s.t === undefined) continue; s.t -= dt; if (s.t <= 0) { this.endStatus(a, name); continue; } if (name === 'hex') a.energy = Math.max(0, a.energy - 4 * dt); if (name !== 'burn' && name !== 'venom' && name !== 'shock') continue; s.next -= dt; if (s.next > 0) continue;
      if (name === 'shock') { s.next = 1.3; if (T.role === 'wild' && Math.random() < 0.6) this.flinch(a, 0.2); continue; } s.next = name === 'burn' ? 0.5 : 0.8; const n = (name === 'burn' ? 2.4 : 1.5 * s.stacks) * s.power / T.def; this.apply(a, { amount: n, cls: s.cls, from: this.alive(s.by) ? s.by : null, kind: name, eff: 1, stag: 0, knock: 0, kx: 0, kz: 0, tick: true, build: 0, dot: true }); if (!this.alive(a)) return; }
  }

  // ======== the parts moves are made of (called from moves.js) ========
  add(t) { this.things.push(t); return t; }
  aimAt(a, target, out) { if (target) { this.chest(target, out); return out; } const p = this.g.player; if (a === p || a === p.body) return out.copy(this.mouth(a, U)).addScaledVector(p.aim, 25); return out.set(a.pos.x + Math.sin(a.yaw) * 20, a.pos.y + 1, a.pos.z + Math.cos(a.yaw) * 20); }
  shoot(A, o) {
    const a = A.actor, from = o.from ? o.from.clone() : this.mouth(a, new THREE.Vector3()), d = this.aimAt(a, A.target, V).clone().sub(from); if (A.wild) { const h = Math.hypot(d.x, d.z) || 1; d.x = A.dir.x * h; d.z = A.dir.z * h; } d.normalize(); if (o.spread) d.applyAxisAngle(UP, o.spread); if (o.rise) { d.y += o.rise; d.normalize(); }
    const P = { team: a.team || 'wild', actor: a, target: A.target, cls: A.cls, pos: from, vel: d.clone().multiplyScalar(o.speed), speed: o.speed, r: o.r, home: o.home || 0, life: o.life || (A.move.range || 24) * 1.35 / o.speed, power: o.power, stag: o.stag ?? A.K.stag, kb: o.kb ?? A.K.kb, light: o.light, basic: A.basic, heavy: o.heavy, hits: new Set(), pierce: o.pierce || 0, kind: A.move.kind, name: A.move.name, t: 0, wait: o.wait || 0, cb: this, dir: d };
    P.vis = this.flyLook(P, o); P.update = flyStep; P.stop = flyStop; return this.add(P);
  }
  front(A, o) { // a rolling wall that spreads out from the actor
    const p = A.actor.pos.clone(), yaw = Math.atan2(A.dir.x, A.dir.z), F = { r: 1, hits: A.hits, update: (dt) => { F.r += o.speed * dt; for (const b of this.foes(A.actor, o.range + 4, [])) { const dx = b.pos.x - p.x, dz = b.pos.z - p.z, d = Math.hypot(dx, dz), br = b.radius || 0.5; if (Math.abs(d - F.r) > 0.9 + br * 0.7 || Math.abs(angDiff(yaw, Math.atan2(dx, dz))) > o.half + br / Math.max(d, 1) || this.hop(b)) continue; this.strike(A, b, { power: o.power, at: p }); } return F.r < o.range; } }; return this.add(F);
  }
  spotNear(A, spread) { const t = A.target, a = A.actor, p = new THREE.Vector3(); if (t) { const k = 0.35; p.set(t.pos.x + (t.vel?.x || 0) * k, t.pos.y, t.pos.z + (t.vel?.z || 0) * k); } else p.set(a.pos.x + A.dir.x * 7, a.pos.y, a.pos.z + A.dir.z * 7); if (spread) { const y = Math.random() * 6.283, r = Math.sqrt(Math.random()) * spread; p.x += Math.sin(y) * r; p.z += Math.cos(y) * r; } p.y = this.g.world.groundAt(p.x, p.y + 1.5, p.z); return p; }
  rain(A, o) { for (let i = 0; i < o.n; i++) this.later(i * o.gap, () => { if (!this.alive(A.actor)) return; const p = this.spotNear(A, i % 2 ? 4.5 : 0.3); this.fall(A, p, o); }); }
  /** One warned strike from above. */
  fall(A, p, o) { const z = this.zone(A.actor.team, { shape: 'circle', x: p.x, z: p.z, y: p.y, radius: o.r, left: o.delay }); if (A.wild) z.stopFx = this.g.fx?.telegraph?.('circle', { pos: p, radius: o.r, time: o.delay, cls: A.cls }); this.dropLook(A, p, o); this.later(o.delay, () => { if (z.dead || !this.alive(A.actor)) { z.stopFx?.(); return; } z.dead = true; const B = { ...A, hits: new Set() }; this.landLook(A, p, o); this.circle(B, p, o.r, { power: o.power, ground: false, kb: o.kb }); }); }
  trap(A, o) {
    for (let i = 0; i < o.n; i++) { const p = this.spotNear(A, 0), y = Math.atan2(A.dir.x, A.dir.z) + (i - 1) * 1.9 + (A.wild ? 0.6 : 0), k = i === 0 && !A.wild ? 0 : 2.9; p.x += Math.sin(y) * k; p.z += Math.cos(y) * k; p.y = this.g.world.groundAt(p.x, p.y + 1, p.z);
      const X = { t: 0, look: this.trapLook(A, p, o), stop: () => { X.look?.(); X.z.dead = true; }, update: (dt) => { X.t += dt; if (X.t < 0.6) return true; if (X.t > o.life || !this.alive(A.actor)) return false; for (const b of this.foes(A.actor, 80, [])) if (Math.hypot(b.pos.x - p.x, b.pos.z - p.z) < o.r + (b.radius || 0.5) * 0.5 && !this.hop(b) && Math.abs(b.pos.y - p.y) < 3) { if (b.fight.iT > 0) continue; this.landLook(A, p, o); this.hit(A.actor, b, { power: o.power, cls: A.cls, kind: 'trap', stag: 14, kb: 1, build: 70, at: p, name: A.move.name }); this.g.bus.emit('trap', { actor: b }); return false; } return true; } }; X.z = this.zone(A.actor.team, { shape: 'circle', x: p.x, z: p.z, y: p.y, radius: o.r, left: o.life, calm: true }); this.add(X); }
  }
  pool(A, o) { const p = o.pos ? o.pos.clone() : this.spotNear(A, 0), X = { t: 0, n: 0.35, look: this.poolLook(A, p, o), stop: () => { X.look?.(); X.z.dead = true; }, update: (dt) => { X.t += dt; X.n -= dt; if (X.t > o.life || (A.boss && !this.boss)) return false; if (X.n > 0) return true; X.n = 0.5; for (const b of this.foes(A.actor, 200, [])) if (Math.hypot(b.pos.x - p.x, b.pos.z - p.z) < o.r && !this.hop(b) && Math.abs(b.pos.y - p.y) < 2.5) { b.fight.slowT = this.time + 0.6; b.fight.slowBy = 0.8; this.hit(A.actor, b, { power: o.power, cls: A.cls, kind: 'pool', stag: 2, kb: 0, tick: true, build: 14, at: p, name: A.move.name }); } return true; } }; X.z = this.zone(A.actor.team, { shape: 'circle', x: p.x, z: p.z, y: p.y, radius: o.r, left: o.life, calm: true }); return this.add(X); }
  summon(A, o) { for (let i = 0; i < o.n; i++) { const y = i / o.n * 6.283, X = { t: 0, pos: new THREE.Vector3(), stop: () => X.vis?.stop?.(), update: (dt) => { X.t += dt; const a = A.actor; if (!this.alive(a)) return false; const w = y + X.t * 2.4, r = 1.3 + (a.radius || 0.5); X.pos.set(a.pos.x + Math.sin(w) * r, a.pos.y + (a.height || 1.6) * 0.85 + Math.sin(X.t * 3 + i) * 0.2, a.pos.z + Math.cos(w) * r); X.vis?.set?.(X.pos); if (X.t < 0.9 + i * 0.6) return true; const t = this.alive(A.target) ? A.target : this.foes(a, 40, [])[0]; if (!t) return X.t < 8; const B = { ...A, target: t }; B.dir = new THREE.Vector3(t.pos.x - X.pos.x, 0, t.pos.z - X.pos.z).normalize(); this.shoot(B, { from: X.pos, power: o.power, speed: A.wild ? 15 : 24, r: 0.45, home: A.wild ? 1.1 : 4, size: 0.7, look: 'orb', light: true }); return false; } }; X.vis = this.orbLook(A, X); this.add(X); } }
  /** What one point of shield or healing power is worth on this actor right now: grows with level and stage like damage does. */
  help(a, kind) { const T = a.fight; return (T.help || 1) * (TUNE[kind][T.role] ?? 1) * (a.boost || 1) * (a.care || 1); }
  share(A, fn) { for (const b of this.fighters) if (b !== A.actor && this.same(b, A.actor) && flat(b.pos, A.actor.pos) < A.move.range + 2) fn(b); }
  shield(a, cls, n, time) { const T = a.fight; if (T.shield) this.dropShield(a, false); T.shield = { hp: n, max: n, t: time, cls, stop: this.g.fx?.aura?.(a, { cls, strength: 1, shield: true, time }) || null }; this.sound('shield', a); this.g.bus.emit('shield', { actor: a, on: true, time }); }
  /** A step through leaves, light or shadow: gone for a blink, then back at the other end. */
  blink(A, on) { const a = A.actor; this.g.fx?.burst?.(this.chest(a, W), { cls: A.cls, size: 1 + A.radius, power: 0.7, blink: true }); this.sound(on ? 'blink_out' : 'blink_in', a); this.unseen(a, on); }
  unseen(a, on) { const v = a === this.g.player ? a.root : a.view ? a.body : a.root; if (v) v.visible = !on; }
  dropShield(a, broken) { const T = a.fight, s = T.shield; if (!s) return; T.shield = null; if (typeof s.stop === 'function') s.stop(); if (broken) { this.g.fx?.burst?.(this.chest(a, W), { cls: s.cls, size: 1.8, power: 1 }); this.sound('shield_break', a); if (T.role === 'wild' || T.role === 'boss') { T.stag += T.stagMax * 0.2; } } else a.energy = Math.min(a.maxEnergy, a.energy + 8); this.g.bus.emit('shield', { actor: a, on: false, broken }); }
  mend(A, n) { const a = A.actor; this.heal(a, n); if (A.wild) return; for (const b of this.fighters) if (b !== a && this.same(a, b) && flat(a.pos, b.pos) < Math.max(12, A.move.range || 0)) this.heal(b, n * 0.7); if (a === this.g.player.body) { const p = this.g.player; p.hp = Math.min(p.maxHp, p.hp + Math.round(n * 0.6)); } }
  buff(a, cls, o) { const T = a.fight; T.buffT = o.time; T.buffAtk = o.atk; T.buffSpd = o.spd; T.buffStop?.(); T.buffStop = this.g.fx?.aura?.(a, { cls, strength: 0.8, buff: true, time: o.time }) || null; this.number(a, 'Power up', 'word'); this.sound('buff', a); }
  seize(A, r) {
    const a = A.actor; for (const b of this.foes(a, r + 3, [])) { const d = flat(a.pos, b.pos) - (b.radius || 0.5); if (d > r || !this.level(a, b) || A.hits.has(b)) continue; if (Math.abs(angDiff(Math.atan2(A.dir.x, A.dir.z), Math.atan2(b.pos.x - a.pos.x, b.pos.z - a.pos.z))) > 1) continue; A.hits.add(b); const T = b.fight; if (T.iT > 0) { this.missed(b, a, {}); continue; } if (T.immune || T.mercy > 0 || b.invulnerable) continue;
      if (T.role === 'boss' || (b.radius || 0.5) > A.radius * 2.4) { this.hit(a, b, { power: A.move.power, cls: A.cls, kind: 'grab', stag: 26, kb: 4, heavy: true, hard: true, name: A.move.name }); A.at = A.act; return; }
      if (T.act) this.endAction(T.act); T.guard = false; const hold = clamp(0.45 + A.move.power / 42, 0.6, 1.2); T.held = { by: a, t: hold }; A.held = b; A.act = A.at + hold; A.next = A.at + 0.1; A.n = 0; this.play(b, 'stagger', { time: hold }); this.sound('grab', a); this.hitstop(0.06); this.g.bus.emit('grab', { actor: a, target: b }); return; }
  }
  runHold(A) { const a = A.actor, b = A.held, T = b.fight; if (!T.held || T.held.by !== a || !this.alive(b)) { A.held = null; A.at = A.act; return; } const r = A.radius + (b.radius || 0.5) + 0.15; b.pos.x += (a.pos.x + A.dir.x * r - b.pos.x) * 0.3; b.pos.z += (a.pos.z + A.dir.z * r - b.pos.z) * 0.3; if (A.at >= A.next) { A.next += 0.27; this.hit(a, b, { power: A.move.power / 6, cls: A.cls, kind: 'grab', stag: 3, kb: 0, tick: true, sure: true, name: A.move.name }); } if (A.at >= A.act - 0.03 && this.alive(b)) { T.held = null; A.held = null; T.mercy = 0; this.hit(a, b, { power: A.move.power * 0.45, cls: A.cls, kind: 'grab', stag: 18, kb: A.K.kb, heavy: true, hard: true, sure: true, name: A.move.name }); this.play(a, 'slam'); } }
  bonk(a) { this.g.fx?.burst?.(this.mouth(a, W), { cls: 'earth', size: 1.4, power: 1 }); this.sound('bonk', a); this.shake(0.4, 0.25); const T = a.fight; if (T.role === 'wild' || T.role === 'boss') { T.stag += T.stagMax * (T.role === 'boss' ? 0.14 : 0.3); if (T.stag >= T.stagMax && T.stagT <= 0) this.stagger(a, 3.2); else this.play(a, 'stagger', { time: 1 }); } }
  later(t, fn) { if (t <= 0) { fn(); return; } const X = { t, update: (dt) => { X.t -= dt; if (X.t > 0) return true; fn(); return false; } }; this.add(X); }
  zone(team, d) { d.team = team || 'wild'; this.danger.push(d); return d; }

  // ======== warnings, light and sound (every call into fx and audio lives here) ========
  warn(A) { const t = A.K.tele?.(A); if (!t) return; const left = Math.max(0.12, (A.w - A.t) / A.rate / (A.boss ? A.f.rage : 1)), yaw = Math.atan2(A.dir.x, A.dir.z), fwd = t.fwd || 0, p = new THREE.Vector3(A.actor.pos.x + A.dir.x * fwd, A.actor.pos.y, A.actor.pos.z + A.dir.z * fwd); A.zone = this.zone(A.actor.team, { shape: t.shape, x: p.x, z: p.z, y: p.y, yaw, radius: t.radius, length: t.length || 0, angle: t.angle || 0, left: left + (A.K.moving || A.move.kind === 'beam' ? A.act : 0.08), by: A.actor, hard: A.K.hard }); if (A.actor.team === 'player') return; const stop = this.g.fx?.telegraph?.(t.shape, { pos: p, yaw, radius: t.radius, length: t.length, angle: t.angle, time: left, cls: A.cls, soft: A.K.soft, hard: A.K.hard, actor: A.actor }); A.warnStop = typeof stop === 'function' ? stop : null; this.g.bus.emit('warn', { actor: A.actor, move: A.move, hard: !!A.K.hard, time: left }); }
  windLook(A) { if (A.basic) return; const s = this.g.fx?.windup?.(A.actor, { cls: A.cls, kind: A.move.kind, time: A.w / A.rate, power: A.move.power, finisher: A.finisher }); A.windStop = typeof s === 'function' ? s : null; }
  castLook(A) { const s = A.step; if (A.K.quiet) return; if (s) { this.look(s.ring ? 'slam' : s.gust ? 'wave' : s.anim === 'bite' ? 'bite' : 'slash', A, { side: s.side, small: true, radius: s.ring || s.len + A.radius }); return; } this.sound('cast_' + A.move.kind, A.actor); this.sound('cast_' + A.cls, A.actor, 0.7); this.look(A.move.kind, A, {}); }
  look(kind, A, x) { const K = A.K, a = A.actor; this.g.fx?.cast?.(kind, A.cls, { actor: a, target: A.target, dir: A.dir, power: A.move.power, range: A.move.range, radius: K.R?.(A) || (kind === 'wave' ? clamp(A.move.range || 14, 8, 20) : 0), length: K.len?.(A), angle: (K.half || 0.9) * 2, time: A.act, speed: kind === 'wave' ? (A.wild ? 13 : 19) : 0, finisher: A.finisher, combat: true, ...x }); }
  flyLook(P, o) { const v = this.g.fx?.projectile?.({ from: P.pos, dir: P.dir, speed: P.speed, cls: P.cls, size: o.size || 1, look: o.look, driven: true, body: P }); return v && typeof v === 'object' ? v : null; }
  orbLook(A, X) { X.pos.copy(A.actor.pos); const v = this.g.fx?.projectile?.({ from: X.pos, dir: A.dir, speed: 0, cls: A.cls, size: 0.6, look: 'orb', driven: true, body: X }); return v && typeof v === 'object' ? v : null; }
  dropLook(A, p, o) { this.g.fx?.drop?.(p, { cls: A.cls, time: o.delay, radius: o.r }); }
  landLook(A, p, o) { this.g.fx?.burst?.(W.set(p.x, p.y + 0.4, p.z), { cls: A.cls, size: o.r * 0.8, power: 0.9 }); this.g.fx?.shockwave?.(p, { cls: A.cls, radius: o.r }); this.sound('impact_' + A.cls, { pos: p }, 0.6); }
  crack(A, p, r) { this.g.fx?.shockwave?.(p, { cls: A.cls, radius: r }); this.g.fx?.decal?.(p, { cls: A.cls, radius: r * 0.8, time: 4 }); this.shake(0.3, 0.25); this.sound('slam', A.actor); }
  trapLook(A, p, o) { const s = this.g.fx?.decal?.(p, { cls: A.cls, radius: o.r, time: o.life, kind: 'trap' }); return typeof s === 'function' ? s : null; }
  poolLook(A, p, o) { const s = this.g.fx?.decal?.(p, { cls: A.cls, radius: o.r, time: o.life, kind: 'pool' }); return typeof s === 'function' ? s : null; }
  trail(a, cls, width, time) { const s = a.root ? this.g.fx?.trail?.(a.root, { cls, width, time }) : null; return typeof s === 'function' ? s : null; }
  point(to, kx = 0, kz = 0, out) { this.chest(to, out); const r = (to.radius || 0.5) * 0.7; out.x -= kx * r; out.z -= kz * r; return out; }
  number(a, text, kind) { if (!this.g.fx?.number) return; this.chest(a, W); W.y += (a.height || 1.6) * 0.45; this.g.fx.number(W, text, { kind, actor: a }); }
  sound(name, a, gain = 1) { this.g.audio?.play?.(name, a?.pos ? { pos: a.pos, gain } : { gain }); }
  play(a, name, o) { try { return a.play?.(name, o) || 0; } catch (e) { return 0; } }
  shake(n, t) { this.g.fx?.shake?.(n, t); }
  showHit(to, o, n, mine, player) {
    const p = this.point(to, o.kx, o.kz, W), k = o.finisher ? 2.2 : o.heavy || o.crit ? 1.35 : 0.85; if (!o.dot) this.g.fx?.burst?.(p, { cls: o.cls || 'light', size: k * (o.tick ? 0.5 : 1), power: o.tick ? 0.4 : o.heavy ? 1.2 : 0.8 });
    if (n > 0) this.number(to, (o.word ? o.word + ' ' : '') + n, player ? 'hurt' : o.crit ? 'crit' : o.eff > 1.2 ? 'strong' : o.eff < 0.8 ? 'weak' : o.dot ? 'dot' : 'hit');
    if (o.dot) return; this.sound(o.tick ? 'hit_tick' : o.heavy || o.crit ? 'hit_heavy' : 'hit', to, player || mine ? 1 : 0.5); if (o.cls && !o.tick) this.sound('impact_' + o.cls, to, 0.5); if (o.tick) return; if (mine) { this.hitstop(o.finisher ? 0.14 : o.crit ? 0.085 : o.heavy ? 0.07 : 0.042); if (o.heavy || o.crit) this.shake(o.finisher ? 0.7 : 0.22, 0.2); } else if (player) { this.hitstop(o.heavy ? 0.08 : 0.05); this.shake(o.heavy ? 0.5 : 0.25, 0.25); }
  }

  // ======== time: hit-stop and slow moments ========
  hitstop(t) { this.stopT = Math.max(this.stopT, Math.min(0.15, t)); }
  slow(k, t) { if (this.g.settings?.v.reducedMotion) t *= 0.5; if (this.slowT <= 0 || k <= this.slowK) { this.slowK = k; this.slowT = Math.max(this.slowT, t); } }
  clock() {
    const g = this.g, raw = Math.min(0.05, g.dt || 0); if (this.stopT > 0) { this.stopT -= raw; } else if (this.slowT > 0) this.slowT -= raw; const want = this.stopT > 0 ? 0.03 : this.slowT > 0 ? this.slowK + (1 - this.slowK) * smooth(0.14, 0, this.slowT) : 1;
    if (want < 1) { g.timeScale = want; this.mine = true; } else if (this.mine) { g.timeScale = 1; this.mine = false; }
  }
  /** A short camera moment over the normal camera. fn(k 0..1, posOut, lookOut); blends in and out. o.lock keeps the player from acting. */
  camera(time, fn, o = {}) { if (this.g.settings?.v.reducedMotion && !o.always) { this.cine = { t: 0, time, fn: null, lock: o.lock, in: 0.01, out: 0.01 }; return; } this.cine = { t: 0, time, fn, lock: o.lock, in: o.in ?? 0.35, out: o.out ?? 0.55 }; }
  cinema() {
    const c = this.cine; if (!c) return; c.t += Math.min(0.05, this.g.dt); if (c.t >= c.time) { this.cine = null; return; } if (!c.fn) return; const cam = this.g.camera; c.fn(clamp(c.t / c.time), V, U); const w = smooth(0, c.in, c.t) * smooth(0, c.out, c.time - c.t); V.y = Math.max(V.y, this.g.world.heightAt(V.x, V.z) + 0.6); M4.lookAt(V, U, UP); Q.setFromRotationMatrix(M4); cam.position.lerp(V, w); cam.quaternion.slerp(Q, w);
  }

  // ======== fights start and end ========
  engaged(to, from) { if (!from || this.same(to, from)) return; const wild = to.team === 'player' ? from : to, us = to.team === 'player' ? to : from; if (wild.fight && !wild.boss) { wild.fight.brain ||= new Brain(this, wild); wild.fight.brain.provoke(us); } this.calmT = 0; }
  engage(c, target = this.me) { this.state(c); c.fight.brain ||= new Brain(this, c); c.fight.brain.provoke(target, true); }
  calm(c) { c.fight?.brain?.relax?.(); }
  mood(dt) {
    let foe = this.boss?.creature || null, d = 1e9, hot = !!foe; const me = this.me; if (!foe) for (const c of this.fighters) { if (c.fight.brain?.mode !== 'fight' || c.team === 'player') continue; hot = true; const q = flat(c.pos, me.pos) - (c === this.g.player.lockTarget ? 100 : 0); if (q < d) { d = q; foe = c; } } this.foe = foe;
    this.calmT = hot ? 0 : this.calmT + dt; const now = hot || this.calmT < 2.5; if (now) this.fightTime += dt; if (now !== this.inFight) { this.inFight = now; if (now) { this.fightTime = 0; this.g.bus.emit('fight:start', { creature: foe }); if (!this.boss) this.g.audio?.music?.('battle'); } else { this.g.bus.emit('fight:end', { won: this.alive(me) }); this.g.audio?.music?.('explore'); this.danger.length = 0; } }
  }
  faint(a, by) {
    const g = this.g, T = a.fight, p = g.player; a.hp = 0; if (T.act) this.endAction(T.act); this.clearStatus(a); if (T.shield) this.dropShield(a, false); T.buffStop?.(); T.buffStop = null; T.guard = false; T.push.multiplyScalar(0.5); a.stop?.(); if (p.lockTarget === a) p.lockTarget = this.nextLock(this.me, a);
    if (a === p) { a.alive = false; this.play(a, 'faint'); this.sound('player_down', a); this.slow(0.3, 1); g.bus.emit('faint', { actor: a, by }); g.bus.emit('player:down', { by }); this.bossRun?.lost?.(); for (const c of this.fighters) if (c.team !== 'player') this.calm(c); return; }
    if (a === this.boss?.creature) { this.bossRun.beaten(by); return; }
    a.alive = false; a.state = 'faint'; this.play(a, 'faint'); this.sound('faint', a); g.bus.emit('faint', { actor: a, by }); if (a.team === 'player') return; this.slow(0.3, 0.55); this.hitstop(0.12); this.shake(0.35, 0.3); this.prize(a);
  }
  /** The beaten creature turns back into its ring, which flies to the player's hand. */
  prize(c, o = {}) {
    const g = this.g, uidOf = () => g.rings?.add?.(c.id, { level: c.level, stage: c.boss ? undefined : c.stage, from: c.boss ? 'boss' : 'wild' }), at = new THREE.Vector3(), start = new THREE.Vector3(); const wait = o.wait ?? 1.25; let model = null, t = 0, got = false; const cls = this.clsOf(c);
    this.add({ update: (dt) => {
      t += dt; if (t < wait) return true; if (!model && !got) { this.chest(c, start); g.fx?.burst?.(start, { cls, size: 2.6, power: 1.4 }); g.fx?.shockwave?.(c.pos, { cls, radius: 4 }); this.sound('ring_win', c); try { model = g.rings?.model?.(c.id, { stage: c.stage || 3 }) || null; } catch (e) { model = null; } if (model) { model.scale.setScalar(0.5); model.position.copy(start); g.scene.add(model); model.userData.trail = g.fx?.trail?.(model, { cls, width: 0.3, time: 1.6 }); } c.dispose?.(); }
      const k = clamp((t - wait - 0.7) / 0.75), me = this.me; this.chest(me, at); if (model) { model.rotation.y += dt * 7; model.position.lerpVectors(start, at, k * k * (3 - 2 * k)); model.position.y += Math.sin(k * 3.1416) * 1.6 + Math.min(1, (t - wait) * 2) * 0.8 * (1 - k); model.scale.setScalar(0.5 * (1 - k * 0.75)); }
      if (k < 1) return true; got = true; if (model) { g.scene.remove(model); if (typeof model.userData.trail === 'function') model.userData.trail(); (model.userData.dispose || (() => {}))(); } g.fx?.burst?.(at, { cls, size: 1, power: 0.8 }); this.sound('ring_get', me); const r = uidOf(); g.bus.emit('win', { creature: c, uid: r?.uid, boss: !!c.boss }); return false;
    } });
  }
  deadTick(dt) { const p = this.g.player; if (p.alive !== false || p.ownsRespawn) return; this.downT += dt; if (this.downT > 4.5 && !p.respawning) { this.downT = 0; if (typeof p.respawn === 'function') p.respawn(); else { p.alive = true; p.hp = p.maxHp; this.g.bus.emit('player:respawn', {}); } } }
  revive() { const p = this.g.player; p.alive = true; p.hp = Math.max(p.hp, Math.round(p.maxHp * 0.7)); const T = this.state(p); T.mercy = 2; T.stagT = T.flinchT = 0; T.held = null; this.clearStatus(p); }
  fillHud() {
    const H = this.hud, p = this.g.player, me = this.me, f = me === p ? this.g.rings?.companion || p : me, T = me.fight; H.actor = f; H.who = me !== p ? 'worn' : f !== p ? 'companion' : 'human'; const L = f === p || !f.fight ? null : (f._load && f._loadKey === f.fight.key + (f.uid && this.g.rings?.get?.(f.uid)?.moves?.join() || '')) ? f._load : ((f._loadKey = f.fight.key + (f.uid && this.g.rings?.get?.(f.uid)?.moves?.join() || '')), (f._load = this.loadout(f)));
    for (let i = 0; i < 4; i++) { const s = H.abilities[i], m = L?.[i] || null; s.move = m; if (!m) { s.can = false; s.k = 0; continue; } s.cd = this.cooldown(f, m); s.cdMax = f.fight.cdMax[m.id] || m.cool || 1; s.k = 1 - clamp(s.cd / s.cdMax); s.can = s.cd <= 0 && f.energy >= (m.cost || 0); s.why = s.cd > 0 ? 'resting' : s.can ? '' : 'energy'; }
    const fin = f !== p && f.form >= 4 ? this.data(f)?.finisher : null; H.finisher.move = fin || null; H.finisher.k = fin ? 1 - clamp(this.cooldown(f, fin) / (f.fight.cdMax[fin.id] || 1)) : 0; H.finisher.can = !!fin && this.ready(f, fin); if (T) { H.charge = T.charging; H.guard = T.guard; H.guardLeft = T.guardLeft; H.combo = T.combo; }
  }

  // ======== bosses ========
  /** Starts a boss fight with a creature that is already in the world. opts.arena {pos, radius}. */
  async startBoss(creature, opts = {}) {
    if (!creature || this.bossRun) return null; opts.wasWild = !!creature.wild; creature.boss = true; creature.wild = false; creature.team = 'wild'; let Run = BossFight; const load = this.scripts[creature.id]; if (load) { try { const m = await load(); Run = m.Boss || m.default || BossFight; } catch (e) { console.warn('no script for boss ' + creature.id); } }
    this.state(creature).brain?.relax?.(); creature.hp = creature.maxHp; this.bossRun = new Run(this, creature, opts); this.boss = this.bossRun.info; await this.bossRun.start(); return this.boss;
  }
  endBoss() { this.bossRun?.dispose(); this.bossRun = null; this.boss = null; }
}

// ======== the player's own weapons ========
const BLADE = { quiet: true, anim: 'slash', lock: 1, stag: 5, kb: 2, wind: 0.12, act: 0.05, rec: 0.2, fire(C, A) { const s = A.step, sides = s.pair ? [-1, 1] : [s.side]; for (const k of sides) C.shoot(A, { power: s.p, speed: 34, r: 0.55, home: 6.5, size: 0.8, look: 'blade', spread: -k * 0.42, stag: s.stag, kb: s.kb, light: true, heavy: s.heavy && k > 0 }); C.sound('blade', A.actor); } };
const GREAT = { quiet: true, anim: 'throw', lock: 1, stag: 30, kb: 9, wind: 0.1, act: 0.06, rec: 0.36, heavy: false, fire(C, A) { const k = A.charge >= 1 ? 1 : 0.55; C.shoot(A, { power: A.move.power * k / (k === 1 ? 1.6 : 1), speed: 30, r: 0.9, home: 4, size: 1.2 + k, look: 'ring', pierce: k === 1 ? 2 : 0, stag: 30 * k, kb: 9 * k, heavy: true }); C.shake(0.15, 0.15); } };
// one step of a creature's basic combo
const CLAW = { anim: 'slash', lock: 1, stag: 6, kb: 3, wind: 0.15, act: 0.08, rec: 0.2, fire(C, A) { const s = A.step, k = clamp((C.data(A.actor)?.moves?.[0]?.power ?? 14) / 14, 0.75, 1.4); if (s.shot) { C.shoot(A, { power: s.p * k, speed: 28, r: 0.5, home: 4, size: 0.6, look: 'orb', light: true }); return; } if (s.ring) C.circle(A, s.go > 0 || s.len > 1.5 ? C.ahead(A, A.radius + 0.9) : A.actor.pos, s.ring + A.radius * 0.6, { power: s.p * k, kb: s.kb, tall: 3 }); else C.arc(A, { r: s.len + A.radius, half: s.ang, power: s.p * k, kb: s.kb }); if (s.heavy) C.sound('swing_heavy', A.actor, 0.8); } };

function flyStep(dt) {
  const C = this.cb, w = C.g.world; if (this.wait > 0) { this.wait -= dt; return true; } this.t += dt; if (this.t > this.life) return false;
  if (this.home && C.alive(this.target)) { C.chest(this.target, V).sub(this.pos); const d = V.length(); V.normalize(); W.copy(this.vel).normalize(); const a = Math.acos(clamp(W.dot(V), -1, 1)), m = this.home * dt * (d < 5 && this.actor.team === 'player' ? 2.5 : 1); if (a > 1e-3 && (a < 2 || this.actor.team === 'player')) { W.lerp(V, clamp(m / a)).normalize(); this.vel.copy(W).multiplyScalar(this.speed); } }
  this.pos.addScaledVector(this.vel, dt); this.dir.copy(this.vel).normalize(); this.vis?.set?.(this.pos, this.dir);
  for (const b of C.fighters) { if ((b.team || 'wild') === this.team || !C.alive(b) || this.hits.has(b)) continue; const h = b.height || 1.6, dy = this.pos.y < b.pos.y ? b.pos.y - this.pos.y : this.pos.y > b.pos.y + h ? this.pos.y - b.pos.y - h : 0, r = this.r + (b.radius || 0.5); if (Math.hypot(b.pos.x - this.pos.x, b.pos.z - this.pos.z) > r || dy > this.r + 0.3) continue;
    this.hits.add(b); const g = b.fight, n = C.hit(this.actor, b, { power: this.power, cls: this.cls, kind: this.kind, stag: this.stag, kb: this.kb, heavy: this.heavy, basic: this.basic, proj: true, at: U.copy(this.pos).addScaledVector(this.dir, -2), name: this.name }); if (n === -1) { this.team = b.team; this.target = this.actor; this.actor = b; this.vel.multiplyScalar(-1.25); this.speed *= 1.25; this.power *= 1.4; this.home = 5; this.t = 0; this.hits.clear(); this.hits.add(b); return true; }
    if (g.iT > 0) continue; if (this.pierce-- > 0) { this.life = Math.max(this.life, this.t + 0.5); const me = this; C.later(0.12, () => me.hits.delete(b)); this.vel.multiplyScalar(0.7); this.speed *= 0.7; continue; } this.hitSome = true; return false; }
  if (this.pos.y < w.heightAt(this.pos.x, this.pos.z)) { this.pos.y = w.heightAt(this.pos.x, this.pos.z) + 0.1; if (!this.light) C.g.fx?.burst?.(this.pos, { cls: this.cls, size: 0.7, power: 0.5 }); return false; } if (C.bossRun?.blocks?.(this.pos, this.r)) { C.g.fx?.burst?.(this.pos, { cls: this.cls, size: 0.6, power: 0.5 }); return false; } return true;
}
function flyStop() { this.vis?.stop?.(this.hitSome); }
