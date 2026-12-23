// Boss fights. BossFight builds a whole fight from the creature's own data: a title moment, phases that open more of its moves, one arena danger per class, rage near the end, and a win that ends with the ring in your hand.
// To write a special boss, register a module that exports `class Boss extends BossFight` and override what you need:
//   makePhases() -> [{name, at, ...}] at = share of life where the phase begins (first is 1)    enter(i) when a phase starts working    change(i) the moment between phases
//   setShell({hp: 0.12, needs: 'awakenedLegendary'})   a shell that only some fighters can crack (SHELLS); shellBroken() is called when it opens. Everyone starts with three rings, and the numbers in tiers.js expect that.
//   intro()   think(dt) every frame while fighting   danger() one arena danger   win() / lost()   take(n) -> damage really dealt   dispose()
// The dangers take a class of their own as the last word (wall) or as o.cls (tide, ripple, roamer, nightfall, strike). Handy pieces: this.C (combat), this.g (game), this.c (creature), this.brain, this.info (what the boss bar shows), this.arena {pos, radius}, this.aim (the player), this.act (a stand-in action for hits), this.strike / wall / ripple / roamer / safe / pillars / spokes, this.C.camera(...).
import * as THREE from 'three';
import { clamp, angDiff } from '../util.js';
import { Brain, stringsFor } from './ai.js';
import { tierRow, tierFor, marks } from './tiers.js';
import { seeded } from './moves.js';

/** Who can crack a boss's shell. */
export const SHELLS = { awakenedLegendary: { test: (a) => !!a?.data?.legendary && a.form >= 4, text: 'Only a legendary ring in its awakened stage can crack this shell.' }, awakened: { test: (a) => a?.form >= 4, text: 'Only an awakened ring can crack this shell.' } };
export const BOSS_SCRIPTS = { aeonyx: () => import('./aeonyx.js') };
const V = new THREE.Vector3(), W = new THREE.Vector3(), flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), TAU = Math.PI * 2;
const PHASES = { // names of the first and middle phases; the last phase carries the name of the creature's own finisher
  fire: ['First Spark', 'Open Furnace', 'White Heat', 'Burning Crown'], water: ['Rising Tide', 'Undertow', 'High Water', 'The Deep'], ice: ['First Frost', 'Deep Winter', 'Still Air', 'White Silence'], earth: ['Waking Stone', 'Broken Ground', 'Landslide', 'Mountain Heart'], leaf: ['Green Shoots', 'Tangled Roots', 'Old Growth', 'Crown of Thorns'], magic: ['The Opening Trick', 'Bent Rules', 'No More Tricks', 'Behind the Curtain'],
  sky: ['Head Wind', 'Storm Front', 'Eye of the Storm', 'Thin Air'], electric: ['Static', 'Live Wire', 'Overload', 'Thunder Heart'], fairy: ['Morning Dance', 'Falling Petals', 'Last Waltz', 'The Wild Dance'], dark: ['Dusk', 'Moonless', 'Midnight', 'The Longest Night'], light: ['Daybreak', 'High Noon', 'Blinding Sky', 'Second Sun'], poison: ['Sweet Scent', 'Bitter Ground', 'Full Bloom', 'Heavy Air'],
};
const LINES = { fire: 'The ground is splitting open!', water: 'A wave is coming. Find the gap!', ice: 'Ice is breaking off above you!', earth: 'Stone pillars rise. Use them as cover!', leaf: 'Roots are racing through the ground!', magic: 'Stars are circling the arena!', sky: 'Whirlwinds! Keep moving!', electric: 'Lightning is drawing lines!', fairy: 'Rings of petals. Slip through the gaps!', dark: 'Night is falling. Stand in the moonlight!', light: 'The sun wheel is turning. Run with it or jump it!', poison: 'The ground is turning bad. Move away!' };
const OTHER = { ...LINES, ice: 'Look up! Something is falling!', leaf: 'Lines are racing through the ground!', electric: 'Rows of strikes are coming!', fairy: 'Rings are spreading. Slip through the gaps!', dark: 'Only the bright circles are safe!', light: 'The wheel is turning. Run with it or jump it!' }; // the same danger used by a boss of another class
// Dangers a class mixes in as the tiers go up: its own first, then two that suit it
const DANGERS = { fire: ['fire', 'light', 'leaf'], water: ['water', 'fairy', 'sky'], ice: ['ice', 'leaf', 'water'], earth: ['earth', 'leaf', 'ice'], leaf: ['leaf', 'poison', 'fairy'], magic: ['magic', 'dark', 'electric'], sky: ['sky', 'electric', 'fairy'], electric: ['electric', 'light', 'magic'], fairy: ['fairy', 'magic', 'ice'], dark: ['dark', 'magic', 'fairy'], light: ['light', 'electric', 'fairy'], poison: ['poison', 'fire', 'sky'] };
const hash = (t) => { let h = 2166136261; for (let i = 0; i < t.length; i++) h = Math.imul(h ^ t.charCodeAt(i), 16777619); return h >>> 0; };

export class BossFight {
  constructor(C, creature, opts = {}) {
    this.C = C; this.g = C.g; this.c = creature; this.opts = opts; const d = creature.data || {}, a = opts.arena || {}, r = clamp(a.radius || a.r || 26, 16, 60), pos = new THREE.Vector3().copy(a.pos || creature.pos); this.arena = { pos, radius: r }; this.cls = creature.cls || d.cls || 'light'; this.tier = tierRow(opts.tier || tierFor(creature.level || 10), C.g.data.balance?.boss);
    this.phases = this.makePhases(); this.time = 0; this.t = 0; this.state = 'intro'; this.changed = true; this.hazT = 9; this.finT = 6; this.props = []; this.rage = false; this.next = -1; this.told = new Set(); this.dangerN = 0; this.off = false; this.strings = stringsFor(d, this.tier.strings, this.tier.chain, seeded(hash(creature.id || 'boss'))); // the same creature always knows the same strings
   
    this.info = { creature, name: d.name || 'Unknown', title: d.title || '', cls: this.cls, legendary: !!d.legendary, tier: this.tier.tier, phases: this.phases.map((p) => ({ name: p.name, at: p.at })), phase: 0, hp: creature.hp, max: creature.maxHp, stagger: 0, staggered: false, state: 'intro', arena: this.arena, time: 0, enraged: false, shell: null };
    this.brain = C.controller(creature, 'ai');
    this.act = { actor: creature, f: creature.fight, role: 'boss', cls: this.cls, wild: true, boss: true, radius: creature.radius || 1, K: { stag: 0, kb: 6, role: 'far' }, move: { id: 'arena', name: 'Arena', kind: 'burst', power: 20, range: 6 }, hits: new Set(), dir: new THREE.Vector3(0, 0, 1), target: null };
  }
  get aim() { return this.C.me; }
  makePhases() { const d = this.c.data || {}, n = PHASES[this.cls] || PHASES.light, k = this.tier.phases; return marks(k).map((at, i) => ({ name: i === k - 1 ? d.finisher?.name || n[2] : n[i], at })); }

  // ======== the flow ========
  start() { const g = this.g, c = this.c; this.loom(); c.fight.immune = true; c.hold = false; g.bus.emit('boss:start', { creature: c, info: this.info }); g.audio?.music?.('boss'); this.intro(); }
  /** A boss towers over the ones it fights: small kinds grow a lot, giants only a little. A boss that is not beaten shrinks back. */
  loom() { const c = this.c; if (typeof c.shape !== 'function' || c.vary === undefined || this.grown) return; const h = Math.max(0.4, c.height || 1.5); this.grown = c.vary; c.vary *= clamp(3.4 / h, 1.12, 2.6); c.shape(); this.act.radius = c.radius || 1; }
  /** The edge of the arena stays on the ground for the whole fight. */
  border(dt) { if ((this.edgeAt = (this.edgeAt ?? 5.2) - dt) > 0) return; this.edgeAt = 57; const old = this.edge; this.edge = this.g.fx?.decal?.(this.arena.pos, { cls: this.cls, radius: this.arena.radius, time: 60, kind: 'ring', alpha: 0.42 }); if (typeof old === 'function') old(1); }
  /** Title moment: the camera drops in low in front of the creature, it roars, the bar fills. */
  intro() {
    const c = this.c, me = this.aim, h = c.height || 2, r = (c.radius || 1) + h * 0.8 + 2.6, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z); this.t = 3.6; this.setState('intro'); c.yaw = y0; if (c.heading !== undefined) c.heading = y0; c.stop?.(); c.lookAt?.(me); me.pos && (me.yaw = y0 + Math.PI);
    this.C.camera(3.5, (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 + 0.75 - e * 0.95, q = r * (1.25 - e * 0.25); p.set(c.pos.x + Math.sin(y) * q, c.pos.y + h * (0.22 + e * 0.35), c.pos.z + Math.cos(y) * q); const s = q * 0.24; l.set(c.pos.x - Math.cos(y) * s, c.pos.y + h * (0.42 + e * 0.1) - 0.1 * q * 0.5, c.pos.z + Math.sin(y) * s); /* the name stands on the left, the creature on the right */ }, { lock: true, clear: 'all', in: 0.5, out: 0.7 });
    this.C.later(0.9, () => this.roar(1)); this.g.fx?.decal?.(this.arena.pos, { cls: this.cls, radius: this.arena.radius, time: 6, kind: 'arena' });
  }
  roar(k = 1) { const c = this.c; this.C.play(c, 'roar', { time: 1.6 }); this.C.sound('boss_roar', c, 1); this.C.sound('roar_' + this.cls, c, 0.8); this.g.fx?.shockwave?.(c.pos, { cls: this.cls, radius: 9 * k + (c.radius || 1) }); this.C.shake(0.55 * k, 0.9); }
  setState(s) { this.state = s; this.info.state = s; }
  update(dt) {
    const c = this.c, I = this.info; if (this.off) return; this.t -= dt; this.border(dt); const L = this.arena; if (this.state === 'fight') { this.time += dt; I.time = this.time; } if (c.gone && this.state !== 'won') { this.end(false); return; }
    const d = Math.hypot(c.pos.x - L.pos.x, c.pos.z - L.pos.z), m = Math.max(3, L.radius - (c.radius || 1) * 0.6); if (d > m) { c.pos.x = L.pos.x + (c.pos.x - L.pos.x) * m / d; c.pos.z = L.pos.z + (c.pos.z - L.pos.z) * m / d; } this.keepIn();
    if (this.state === 'intro' && this.t <= 0) { c.fight.immune = false; this.setState('fight'); this.brain.provoke(this.aim, true); this.enter(0); this.g.audio?.music?.('boss', { phase: 0 }); } else if (this.state === 'change') { c.stop?.(); if (this.t <= 0) { c.fight.immune = false; this.setState('fight'); this.enter(I.phase); this.brain.gap = 0.6; } } else if (this.state === 'fight') this.think(dt); else if (this.state === 'won' && this.t <= 0) this.end(true); else if (this.state === 'lost' && this.t <= 0) this.end(false);
    const T = c.fight; I.max = c.maxHp; I.stagger = clamp(T.stag / T.stagMax); I.staggered = T.stagT > 0; if (this.changed || I.hp !== c.hp) { this.changed = false; I.hp = c.hp; this.g.bus.emit('boss:hp', { hp: c.hp, max: c.maxHp, stagger: I.stagger }); }
    for (let i = this.props.length - 1; i >= 0; i--) { const p = this.props[i]; if (!p || p.update(dt)) continue; p.stop(); const j = this.props.indexOf(p); if (j >= 0) this.props.splice(j, 1); }
  }
  keepIn() { const p = this.g.player, L = this.arena, d = Math.hypot(p.pos.x - L.pos.x, p.pos.z - L.pos.z), m = L.radius - 0.4; if (d <= m || this.state === 'won') return; const k = m / d; p.pos.x = L.pos.x + (p.pos.x - L.pos.x) * k; p.pos.z = L.pos.z + (p.pos.z - L.pos.z) * k; if (p.body) { p.body.pos.x = p.pos.x; p.body.pos.z = p.pos.z; } if (!(this.edgeT > this.time)) { this.edgeT = this.time + 0.5; this.g.fx?.burst?.(V.copy(p.pos).setY(p.pos.y + 1), { cls: this.cls, size: 0.8, power: 0.4 }); } }
  /** What each phase opens up. */
  enter(i) {
    const d = this.c.data || {}, R = this.tier, n = this.phases.length, last = i === n - 1, k = n > 1 ? i / (n - 1) : 1, B = this.brain, all = d.moves || [], early = all.filter((m) => (m.stage || 1) <= 2), T = this.c.fight; B.moves = i === 0 && early.length > 2 ? early : all;
    B.mul = { gap: R.gap * (1.12 - 0.26 * k), chain: 0.05 + k * 0.3, links: Math.min(R.chain, 1 + Math.round(k * 2)) }; B.strings = this.strings.slice(0, Math.max(1, Math.ceil(this.strings.length * (i + 1) / n))); T.rage = 1 + 0.12 * k + (this.rage ? 0.12 : 0);
    this.hazEvery = R.every * (1.25 - 0.35 * k); this.hazT = i === 0 ? (R.tier >= 6 ? this.hazEvery : 1e9) : 3.5; this.finT = last ? 5 : 1e9; if (last) { this.aura?.(); const s = this.g.fx?.aura?.(this.c, { cls: this.cls, strength: 1.2, rage: true }); this.aura = typeof s === 'function' ? s : null; }
  }
  think(dt) {
    const T = this.c.fight, calm = T.stagT <= 0; if (calm) { this.hazT -= dt; this.finT -= dt; } if (this.hazT <= 0) { this.hazT = this.hazEvery; this.danger(); }
    if (this.finT <= 0 && !T.act && calm && !this.C.stunned(this.c)) { this.finT = 24; this.grand(); } if (!this.rage && this.time > this.tier.rage) { this.rage = true; this.info.enraged = true; T.rage += 0.12; this.roar(0.8); this.g.bus.emit('boss:enrage', { creature: this.c }); this.g.ui?.toast?.(`${this.info.name} is furious!`, { kind: 'warn' }); }
  }
  /** Its finisher: a long wind-up everyone can see, then the biggest hit of the fight. */
  grand() { const f = this.c.data?.finisher; if (!f) return; const A = this.C.start(this.c, { ...f, cost: 0, cool: 1 }, { target: this.aim, big: true }); if (!A) return; A.w = Math.max(A.w, 1.75); A.lockAt = 0.55; A.rec += 0.9; this.brain.was = A; this.g.bus.emit('boss:finisher', { name: f.name, time: A.w }); this.C.number(this.c, f.name, 'word'); this.C.sound('boss_charge', this.c); }
  /** Damage is counted here so that no hit can skip a phase. Returns what was really taken away. */
  take(n, from) { const c = this.c, I = this.info; if (this.state !== 'fight') return 0; if (I.shell && !I.shell.broken) { this.chip(n, from); return 0; } const next = this.phases[I.phase + 1], floor = next ? Math.round(c.maxHp * next.at) : 0; if (c.hp - n <= floor && next) { const real = Math.max(0, c.hp - floor); this.next = I.phase + 1; this.C.later(0, () => this.toPhase()); return real; } return Math.min(c.hp, n); }
  /** A shell around the creature: no life is lost until it is cracked, and only some fighters can crack it. o {hp: share of its life or a number, needs: a name in SHELLS, text}. Shows up as combat.boss.shell {hp, max, needs, text, broken}; call it again to close it once more. */
  setShell(o) { const s = o ? { max: Math.round(o.hp > 0 && o.hp <= 1 ? this.c.maxHp * o.hp : o.hp || this.c.maxHp * 0.1), hp: 0, needs: o.needs || null, text: o.text || SHELLS[o.needs]?.text || '', broken: false } : null; if (s) s.hp = s.max; this.info.shell = s; this.changed = true; this.g.bus.emit('boss:shell', { ...(s || { hp: 0, max: 0 }), creature: this.c }); return s; }
  /** May this fighter hurt the shell? */
  opens(a) { const s = this.info.shell; return !s?.needs || !!SHELLS[s.needs]?.test(a, this); }
  chip(n, from) {
    const s = this.info.shell, c = this.c; if (!this.opens(from)) { if (!(this.shellSaid > this.C.time)) { this.shellSaid = this.C.time + 2.5; this.C.number(c, 'The shell holds', 'word'); this.C.sound('shell_hold', c); this.held?.(from); if (!this.shellTold) { this.shellTold = true; this.g.ui?.toast?.(s.text, { kind: 'warn', icon: this.cls }); } } return; }
    s.hp = Math.max(0, s.hp - n); this.changed = true; this.C.sound('shell_hit', c, 0.6); if (s.hp > 0) return; s.broken = true; this.C.sound('shell_break', c); this.g.fx?.burst?.(this.C.chest(c, V), { cls: this.cls, size: 5, power: 2 }); this.g.fx?.shockwave?.(c.pos, { cls: this.cls, radius: 12 }); this.C.stagger(c, 6); this.g.bus.emit('boss:shell', { ...s, creature: c }); this.shellBroken?.();
  }
  toPhase() { if (this.next < 0 || this.state !== 'fight') return; const i = this.next; this.next = -1; const c = this.c, T = c.fight, I = this.info; I.phase = i; T.immune = true; T.stag = 0; T.stagT = 0; T.stagRest = 3; T.flinchT = 0; if (T.act) this.C.endAction(T.act); this.C.clearStatus(c); c.stop?.(); this.setState('change'); this.changed = true; for (const t of this.C.things) if (t.team === 'wild') t.dead = true; for (const z of this.C.danger) z.dead = true; this.change(i); this.g.bus.emit('boss:phase', { index: i, name: this.phases[i].name, of: this.phases.length }); this.g.audio?.music?.('boss', { phase: i }); }
  /** The moment between phases: a breath of slow time, a turn of the camera, a roar that pushes everyone back and hands you some strength. */
  change() {
    const c = this.c, h = c.height || 2, me = this.aim, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z), r = (c.radius || 1) + h * 0.7 + 3; this.t = 2.9; this.C.hitstop(0.14); this.C.slow(0.25, 0.7); this.C.play(c, 'stagger', { time: 0.8 });
    this.C.camera(2.7, (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 - 0.9 + e * 0.7; p.set(c.pos.x + Math.sin(y) * r, c.pos.y + h * (0.9 - e * 0.55), c.pos.z + Math.cos(y) * r); l.set(c.pos.x, c.pos.y + h * 0.62, c.pos.z); }, { lock: true, clear: true, in: 0.4, out: 0.6 });
    this.C.later(1, () => { if (this.off) return; this.roar(1.4); this.g.fx?.flash?.(this.g.data.classes[this.cls]?.color || '#fff', 0.3, 0.5); this.g.fx?.cast?.('burst', this.cls, { actor: c, target: me, dir: this.act.dir, radius: 10, power: 40, combat: true }); for (const f of this.C.fighters) { if (f.team !== 'player') continue; const d = Math.max(1, flat(f.pos, c.pos)); if (d < 13) { f.fight.push.x += (f.pos.x - c.pos.x) / d * 16; f.fight.push.z += (f.pos.z - c.pos.z) / d * 16; } f.energy = Math.min(f.maxEnergy, f.energy + 35); this.C.heal(f, f.maxHp * 0.25); } if (me !== this.g.player) this.g.player.hp = Math.min(this.g.player.maxHp, this.g.player.hp + this.g.player.maxHp * 0.3); });
  }

  // ======== arena dangers, one idea per class, stronger with every phase ========
  danger() {
    const L = (DANGERS[this.cls] || ['fire']).slice(0, Math.min(this.tier.dangers, Math.max(1, this.info.phase + (this.tier.dangers > 2 ? 1 : 0)))), kind = L[this.dangerN++ % L.length], n = Math.min(4, this.info.phase + 1); if (!this.told.has(kind)) { this.told.add(kind); const text = (kind === this.cls ? LINES : OTHER)[kind] || 'Watch the ground!'; this.g.ui?.toast?.(text, { kind: 'warn', icon: this.cls }); this.g.bus.emit('boss:warn', { text, kind }); }
    (this['d_' + kind] || this.d_fire).call(this, n);
  }
  spot(r = 0.8) { const a = this.C.rng() * TAU, d = Math.sqrt(this.C.rng()) * this.arena.radius * r; return this.ground(new THREE.Vector3(this.arena.pos.x + Math.sin(a) * d, 0, this.arena.pos.z + Math.cos(a) * d)); }
  ground(p) { p.y = this.g.world.groundAt(p.x, this.arena.pos.y + 6, p.z); return p; }
  lead(k = 0.6, j = 0) { const m = this.aim, v = m === this.g.player || !m.vel ? this.g.player.vel : m.vel; return this.ground(new THREE.Vector3(m.pos.x + (v?.x || 0) * k + this.C.rnd(-j, j), 0, m.pos.z + (v?.z || 0) * k + this.C.rnd(-j, j))); }
  strike(p, r, delay, power, o) { this.C.fall({ ...this.act, hits: new Set(), ...o }, p, { r, delay, power }); }
  d_fire(n) { for (let i = 0; i < 3 + n; i++) this.C.later(i * 0.55, () => { const p = this.lead(0.7, 1); this.strike(p, 2.6, 0.95, 20); if (i % 2) this.C.later(1, () => this.C.pool(this.act, { pos: p, r: 2.4, life: 5, power: 5 })); }); }
  d_electric(n) { for (let s = 0; s < 1 + n; s++) this.C.later(s * 1.3, () => { const p = this.lead(0.4), y = this.C.rng() * TAU; for (let i = -4; i <= 4; i++) this.C.later(Math.abs(i) * 0.06, () => { const q = this.ground(new THREE.Vector3(p.x + Math.sin(y) * i * 3.4, 0, p.z + Math.cos(y) * i * 3.4)); if (Math.hypot(q.x - this.arena.pos.x, q.z - this.arena.pos.z) < this.arena.radius) this.strike(q, 1.7, 1, 18); }); }); }
  d_ice(n) { for (let i = 0; i < 7 + n * 3; i++) this.C.later(i * 0.26, () => this.strike(i % 3 ? this.spot(0.85) : this.lead(0.5), 2.1, 1.1, 19)); this.C.pool(this.act, { pos: this.lead(0.2), r: 4.5, life: 8, power: 2 }); }
  d_poison(n) { for (let i = 0; i < 2 + n; i++) this.C.later(i * 0.8, () => { const p = i ? this.spot(0.75) : this.lead(0.2); this.strike(p, 3.4, 1.1, 10); this.C.later(1.1, () => { if (!this.off) this.C.pool(this.act, { pos: p, r: 3.8, life: 9, power: 4 }); }); }); }
  d_leaf(n) { const s = this.C.rng() * TAU, k = 5 + n; for (let w = 0; w < (n > 2 ? 3 : 2); w++) this.C.later(w * 1.5, () => { for (let i = 0; i < k; i++) this.wall(this.c.pos, s + (i + w * 0.5) / k * TAU, this.arena.radius * 1.3, 1.05, 1.15, 18); }); }
  d_water(n) { for (let i = 0; i < (n > 2 ? 2 : 1); i++) this.C.later(i * 2.6, () => this.tide(this.C.rng() * TAU, 24)); }
  d_fairy(n) { for (let i = 0; i < 1 + n; i++) this.C.later(i * 1.25, () => this.ripple(this.c.pos, 8.5, 3, 18)); }
  d_sky(n) { for (let i = 0; i < 1 + n; i++) this.roamer(this.spot(0.7), { r: 2.3, speed: 5.2, life: 9, power: 13, pull: 7, look: 'tornado', seek: 0.7 }); }
  d_magic(n) { const s = this.C.rng() * TAU, k = 2 + n; for (let i = 0; i < k; i++) this.roamer(this.ground(new THREE.Vector3().copy(this.arena.pos)), { r: 1.5, life: 10, power: 16, look: 'star', orbit: { a: s + i / k * TAU, r: 4, grow: (this.arena.radius - 7) / 10, w: 0.85 } }); }
  d_light(n) { this.spokes(n > 2 ? 4 : 3, 0.5 + n * 0.06, 6.5, 14); }
  d_dark(n) { this.nightfall(n > 2 ? 2 : 3, 2.9, 34); }
  d_earth(n) { this.pillars(3 + n); }

  /** A warned straight line that strikes along its whole length. */
  wall(from, yaw, len, w, delay, power, cls = this.cls) {
    const p = new THREE.Vector3(from.x, from.y, from.z), z = this.C.zone('wild', { shape: 'line', x: p.x, z: p.z, y: p.y, yaw, length: len, radius: w, left: delay }), dir = new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw)); this.g.fx?.telegraph?.('line', { pos: p, yaw, length: len, radius: w, time: delay, cls });
    this.C.later(delay, () => { z.dead = true; if (this.off || this.state !== 'fight') return; const A = { ...this.act, cls, hits: new Set() }; this.C.sound('impact_' + cls, { pos: p }, 0.7); this.g.fx?.cast?.('line', cls, { actor: this.c, dir, from: p, length: len, radius: w, combat: true }); for (let d = 1.5; d < len; d += 3) this.g.fx?.burst?.(this.ground(V.set(p.x + dir.x * d, 0, p.z + dir.z * d)), { cls, size: w, power: 0.6 }); for (const b of this.C.foes(this.c, 200, [])) { const dx = b.pos.x - p.x, dz = b.pos.z - p.z, f = dx * dir.x + dz * dir.z; if (f > 0 && f < len && Math.abs(dx * dir.z - dz * dir.x) < w + (b.radius || 0.5) * 0.7 && !this.C.hop(b)) this.C.strike(A, b, { power, kb: 7 }); } });
  }
  /** A wave across the whole arena with one gap to run through; it can also be jumped or dodged. */
  tide(yaw, power, o = {}) {
    const cls = o.cls || this.cls, v0 = o.speed || 9.5, L = this.arena, dir = new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw)), gap = this.C.rnd(-0.45, 0.45) * L.radius, half = 3.4, A = { ...this.act, cls, hits: new Set() }, C = this.C; let x = -L.radius - 9, held = 0, v = v0; const side = new THREE.Vector3(dir.z, 0, -dir.x), looks = [], n = Math.ceil(L.radius * 2 / 3.6);
    for (let i = 0; i <= n; i++) { const o = -L.radius + i * 3.6; if (Math.abs(o - gap) < half) continue; const X = { pos: new THREE.Vector3(), o }; X.vis = this.C.flyLook({ pos: X.pos, dir, speed: 9, cls }, { size: 2.6, look: 'wall' }); looks.push(X); } const z = C.zone('wild', { shape: 'line', x: 0, z: 0, y: L.pos.y, yaw: yaw + Math.PI / 2, length: 1, radius: 1, left: 12, wave: { dir, gap, half, side } }); this.C.sound('wave_far', { pos: L.pos });
    this.props.push({ stop: () => { z.dead = true; for (const q of looks) q.vis?.stop?.(); }, update: (dt) => { if (this.off) return false; if (o.stop && x >= o.stop.at && held < o.stop.time) { if (!held) o.stop.on?.(); held += dt; v = 0; if (held >= o.stop.time) { v = o.stop.speed || v0; o.stop.off?.(); } } x += v * dt; z.wave.x = x; z.wave.speed = v; for (const q of looks) { this.ground(q.pos.set(L.pos.x + dir.x * x + side.x * q.o, 0, L.pos.z + dir.z * x + side.z * q.o)); q.vis?.set?.(q.pos, dir); } for (const b of C.foes(this.c, 300, (this.near ||= []))) { const dx = b.pos.x - L.pos.x, dz = b.pos.z - L.pos.z, f = dx * dir.x + dz * dir.z, s = dx * side.x + dz * side.z; if (Math.abs(f - x) < 1 + (b.radius || 0.5) * 0.5 && Math.abs(s - gap) > half - (b.radius || 0.5) * 0.3 && !C.hop(b)) C.strike(A, b, { power, kb: 12 }); } return x < L.radius + 6; } });
  }
  /** A growing ring with gaps. Slip through a gap, jump it or dodge through it. */
  ripple(from, speed, gaps, power, o = {}) {
    const p = new THREE.Vector3().copy(from), cls = o.cls || this.cls, s = o.start ?? this.C.rng() * TAU, half = o.half || 0.36, A = { ...this.act, cls, hits: new Set() }, C = this.C, looks = [], k = 24, max = this.arena.radius * 1.5; let r = 1.5 + (o.r ?? this.act.radius); const open = (y) => { for (let i = 0; i < gaps; i++) if (Math.abs(angDiff(y, s + i / gaps * TAU)) < half) return true; return false; };
    for (let i = 0; i < k; i++) { const y = i / k * TAU; if (open(y)) continue; const X = { pos: new THREE.Vector3().copy(p), y, dir: new THREE.Vector3(Math.sin(y), 0, Math.cos(y)) }; X.vis = C.flyLook({ pos: X.pos, dir: X.dir, speed, cls }, { size: 1.1, look: 'petal' }); looks.push(X); } const z = C.zone('wild', { shape: 'circle', x: p.x, z: p.z, y: p.y, radius: 0, left: 9, ripple: { open, speed } });
    this.props.push({ stop: () => { z.dead = true; for (const q of looks) q.vis?.stop?.(); }, update: (dt) => { if (this.off) return false; r += speed * dt; z.ripple.r = r; for (const q of looks) { this.ground(q.pos.set(p.x + q.dir.x * r, 0, p.z + q.dir.z * r)); q.pos.y += 0.8; q.vis?.set?.(q.pos, q.dir); } for (const b of C.foes(this.c, 300, (this.near ||= []))) { const dx = b.pos.x - p.x, dz = b.pos.z - p.z, d = Math.hypot(dx, dz); if (Math.abs(d - r) < 0.7 + (b.radius || 0.5) * 0.4 && !open(Math.atan2(dx, dz)) && !C.hop(b)) C.strike(A, b, { power, kb: 6 }); } return r < max; } });
  }
  /** Something that wanders or circles through the arena and hurts what it touches. */
  roamer(p, o) {
    const C = this.C, L = this.arena, pos = p.clone(), dir = new THREE.Vector3(this.C.rng() - 0.5, 0, this.C.rng() - 0.5).normalize(), cls = o.cls || this.cls, A = { ...this.act, cls, hits: new Set() }; let t = 0, again = 0; const vis = C.flyLook({ pos, dir, speed: o.speed || 4, cls }, { size: o.r, look: o.look }), z = C.zone('wild', { shape: 'circle', x: pos.x, z: pos.z, y: pos.y, radius: o.r, left: o.life, roam: true });
    this.props.push({ stop: () => { z.dead = true; vis?.stop?.(); }, update: (dt) => {
      if (this.off) return false; t += dt; const b0 = this.aim; if (o.orbit) { const q = o.orbit, a = q.a + t * q.w * (1 - t * 0.02), r = q.r + q.grow * t; pos.set(L.pos.x + Math.sin(a) * r, 0, L.pos.z + Math.cos(a) * r); dir.set(Math.cos(a), 0, -Math.sin(a)); } else { W.set(b0.pos.x - pos.x, 0, b0.pos.z - pos.z).normalize(); dir.addScaledVector(W, o.seek * dt).normalize(); pos.addScaledVector(dir, o.speed * dt); V.subVectors(pos, L.pos).setY(0); if (V.length() > L.radius - o.r) { V.normalize(); if (dir.dot(V) > 0) dir.addScaledVector(V, -2 * dir.dot(V)); } }
      this.ground(pos); z.x = pos.x; z.z = pos.z; vis?.set?.(pos, dir); if ((again -= dt) <= 0) { again = 0.9; A.hits.clear(); } if (t < 0.9) return true; for (const b of C.foes(this.c, 300, (this.near ||= []))) { const d = flat(b.pos, pos); if (d < o.r + (b.radius || 0.5) * 0.6) C.strike(A, b, { power: o.power, kb: 7, at: pos }); else if (o.pull && d < o.r + 5) { b.fight.push.x += (pos.x - b.pos.x) / d * o.pull * dt; b.fight.push.z += (pos.z - b.pos.z) / d * o.pull * dt; } } return t < o.life;
    } });
  }
  /** Beams that turn round the boss like a wheel. */
  spokes(n, speed, life, power) {
    const C = this.C, c = this.c, s = this.C.rng() * TAU, sg = this.C.rng() < 0.5 ? -1 : 1, len = this.arena.radius * 1.4, A = { ...this.act, hits: new Set() }, zs = [], from = new THREE.Vector3(), to = new THREE.Vector3(), beams = []; let t = 0, again = 0, draw = 0; for (let i = 0; i < n; i++) { zs.push(C.zone('wild', { shape: 'line', x: c.pos.x, z: c.pos.z, y: c.pos.y, yaw: s, length: len, radius: 0.9, left: life + 1.2, spin: speed * sg })); this.g.fx?.telegraph?.('line', { pos: c.pos, yaw: s + i / n * TAU, length: len, radius: 0.8, time: 1.1, cls: this.cls }); } const mid = c.pos.clone(); this.C.sound('beam_wheel', c);
    this.props.push({ stop: () => { for (const z of zs) z.dead = true; for (const b of beams) b?.stop?.(); }, update: (dt) => {
      if (this.off || this.state !== 'fight') return false; t += dt; if (t < 1.1) return true; const a0 = s + (t - 1.1) * speed * sg; if ((again -= dt) <= 0) { again = 0.7; A.hits.clear(); } draw -= dt; for (let i = 0; i < n; i++) { const y = a0 + i / n * TAU, sx = Math.sin(y), sz = Math.cos(y); zs[i].yaw = y; from.set(mid.x + sx * 1.2, mid.y + 0.75, mid.z + sz * 1.2); to.set(mid.x + sx * len, mid.y + 0.75, mid.z + sz * len); if (beams[i]?.set) beams[i].set(from, to); else if (draw <= 0) { const b = this.g.fx?.beam?.(from, to, { cls: this.cls, width: 0.7, time: 0.14, hold: life }); if (b && b.set) beams[i] = b; } for (const b of C.foes(c, 300, (this.near ||= []))) { const dx = b.pos.x - mid.x, dz = b.pos.z - mid.z, f = dx * sx + dz * sz; if (f > 1 && f < len && Math.abs(dx * sz - dz * sx) < 0.6 + (b.radius || 0.5) * 0.6 && !C.hop(b)) C.strike(A, b, { power, kb: 5 }); } } if (draw <= 0) draw = 0.1; return t < life;
    } });
  }
  /** Everything goes dark except a few pools of moonlight. */
  nightfall(n, delay, power, o = {}) {
    const C = this.C, L = this.arena, cls = o.cls || this.cls, safe = []; for (let i = 0; i < n; i++) { const p = o.spots?.[i] || (i ? this.spot(0.7) : this.lead(0, 5)); safe.push({ x: p.x, z: p.z, r: 3.3 }); this.g.fx?.decal?.(p, { cls: 'light', radius: 3.3, time: delay + 0.8, kind: 'safe' }); this.g.fx?.light?.(V.copy(p).setY(p.y + 3), '#dfe8ff', 6, delay + 0.6); } const z = C.zone('wild', { shape: 'circle', x: L.pos.x, z: L.pos.z, y: L.pos.y, radius: L.radius + 2, left: delay, safe }); this.g.fx?.telegraph?.('circle', { pos: L.pos, radius: L.radius, time: delay, cls, safe }); this.C.sound('night_fall', { pos: L.pos });
    C.later(delay, () => { z.dead = true; if (this.off || this.state !== 'fight') return; const A = { ...this.act, cls, hits: new Set() }; this.g.fx?.flash?.(cls === 'dark' || cls === 'magic' ? '#1a1240' : this.g.data.classes[cls]?.color || '#fff', 0.55, 0.5); this.g.fx?.shockwave?.(L.pos, { cls, radius: L.radius }); C.shake(0.6, 0.5); for (const b of C.foes(this.c, 300, (this.near ||= []))) if (!safe.some((s) => Math.hypot(b.pos.x - s.x, b.pos.z - s.z) < s.r + 0.3)) C.strike(A, b, { power, kb: 5 }); });
  }
  /** Rocks burst out of the ground: painful at first, then good cover. A charging boss that runs into one hurts itself. */
  pillars(n) {
    for (let i = 0; i < n; i++) this.C.later(i * 0.35, () => {
      const p = i % 2 ? this.spot(0.7) : this.lead(0.4, 1.5); if (flat(p, this.c.pos) < (this.c.radius || 1) + 3) { p.x += 6; this.ground(p); } this.strike(p, 2.1, 1.1, 22);
      this.C.later(1.1, () => { if (this.off || this.state !== 'fight') return; const h = 3.4 + this.C.rng() * 1.2, geo = rock(h), mat = (this.stone ||= new THREE.MeshStandardMaterial({ color: 0x8d7a63, roughness: 0.95, flatShading: true })), m = new THREE.Mesh(geo, mat); m.castShadow = m.receiveShadow = true; m.position.copy(p); m.position.y -= h; m.rotation.y = this.C.rng() * TAU; this.g.scene.add(m); const free = this.g.world.addCollider?.({ x: p.x, y: p.y, z: p.z, r: 1.25, h }), P = { p, r: 1.35, h, t: 0, solid: true, hurt: false, stop: () => { geo.dispose(); m.removeFromParent(); if (typeof free === 'function') free(); }, update: (dt) => { P.t += dt; const up = Math.min(1, P.t / 0.22), down = Math.max(0, P.t - 15) / 1.2; m.position.y = p.y - h * (1 - up) * (1 - up) - h * down * down; if (!P.gone && flat(this.c.pos, p) < (this.c.radius || 1) + 1.7 && this.c.fight.act?.K.moving) { P.gone = true; this.C.bonk(this.c); this.g.fx?.burst?.(V.copy(p).setY(p.y + 1.5), { cls: 'earth', size: 2.6, power: 1.3 }); return false; } return down < 1 && !this.off; } }; this.props.push(P); });
    });
  }
  blocks(p, r) { for (const q of this.props) if (q.solid && Math.hypot(p.x - q.p.x, p.z - q.p.z) < q.r + r * 0.4 && p.y < q.p.y + q.h) return true; return false; }

  // ======== endings ========
  beaten(by) {
    if (this.state === 'won') return; const c = this.c, g = this.g; this.setState('won'); this.t = 4.6; c.fight.immune = true; c.alive = false; c.state = 'faint'; this.brain.mode = 'calm'; c.stop?.(); c.keep = true; this.info.hp = 0; g.bus.emit('boss:hp', { hp: 0, max: c.maxHp, stagger: 0 }); this.sweep(); this.aura?.(); this.aura = null; this.C.play(c, 'faint'); this.C.sound('boss_fall', c); g.audio?.music?.('victory'); g.bus.emit('faint', { actor: c, by }); this.C.hitstop(0.15); this.C.slow(0.18, 1.5); this.C.shake(0.7, 0.6); g.fx?.flash?.('#ffffff', 0.5, 0.6); this.win();
  }
  /** The last blow, slowly, from the side; then the creature turns to light and its ring comes to you. */
  win() { const c = this.c, h = c.height || 2, me = this.aim, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z), r = (c.radius || 1) + h * 0.8 + 3.4, at = c.pos.clone(); this.C.camera(4, (k, p, l) => { const y = y0 + 0.8 + k * 0.5; p.set(at.x + Math.sin(y) * r, at.y + h * (0.35 + k * 0.5), at.z + Math.cos(y) * r); l.set(at.x, at.y + h * (0.4 + k * 0.4), at.z); }, { lock: true, clear: true, in: 0.25, out: 0.8 }); this.C.prize(c, { wait: 2.7 }); }
  lost() { if (this.state === 'won' || this.state === 'lost') return; this.setState('lost'); this.t = 2.4; this.c.fight.immune = true; this.sweep(); this.brain.relax(); this.C.play(this.c, 'roar'); }
  sweep() { for (const p of this.props) p.stop(); this.props.length = 0; for (const t of this.C.things) if (t.team === 'wild' || t.boss) t.dead = true; for (const z of this.C.danger) z.dead = true; }
  end(won) { if (this.off) return; this.off = true; const c = this.c; if (typeof this.edge === 'function') this.edge(1); this.edge = null; if (!won && this.grown && c.shape) { c.vary = this.grown; c.shape(); } if (!won) { this.brain.relax(); c.hp = c.maxHp; c.fight.immune = false; c.fight.rage = 1; c.fight.stag = 0; this.C.clearStatus(c); if (!c.data?.legendary && this.opts.wasWild) { c.boss = false; c.wild = true; } } this.g.bus.emit('boss:end', { won, creature: c, time: this.time }); this.C.endBoss(); }
  dispose() { this.off = true; if (typeof this.edge === 'function') this.edge(0.5); this.edge = null; this.sweep(); this.aura?.(); this.stone?.dispose(); }
}
function rock(h) { const g = new THREE.CylinderGeometry(0.75, 1.35, h, 7, 4), p = g.attributes.position; g.translate(0, h / 2, 0); for (let i = 0; i < p.count; i++) { const y = p.getY(i), a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + 0.22 * Math.sin(a * 3 + y * 1.7) + 0.12 * Math.sin(a * 5 - y * 3.1); p.setX(i, p.getX(i) * k + y * 0.05); p.setZ(i, p.getZ(i) * k); if (y > h - 0.01) p.setY(i, y + 0.35 * Math.sin(a * 2 + 1)); } const n = g.toNonIndexed(); g.dispose(); n.computeVertexNormals(); return n; }
