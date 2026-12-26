// Twelvane, the Keeper of the Twelve. It never wants to destroy you. It wants to know whether you can carry balance.
//   1 The Twelve Feathers   its twelve feathers stand in the ground around it, one of each class. YOU choose: strike one, and its trial begins: one sign, asked of you again until the feather is beaten. Then it stands on your side. While a trial runs the others wait and it only watches.
//                           The scales: no ring of yours may be more than two feathers ahead of the others. The ring that is ahead can fight a feather down, but the last blow must come from another one.
//   2 The Balance           all twelve powers in one body. Two classes at a time, signs in pairs, and Full Circle: the strongest blows of the fight come back once, its own and yours, on an even beat; then it stands empty.
//   the end                 it bows. If all your rings were of one single class it bows too, and walks on: event `twelvane:bow {creature, even}` and boss:end {won:false, bowed:true}. Come back with rings that differ.
// combat.boss carries more here:  cls, cls2,  wheel {now, next, k, lit},  scales {n: [feathers per ring], heavy: slot that may not end the next trial or -1, uids}.   Events: boss:class, boss:part {cls, state:'loose|home|back'}, twelvane:scales {n, heavy}
import * as THREE from 'three';
import { clamp, angDiff, smooth } from '../util.js';
import { BossFight } from './boss.js';
import { Rig } from './twelvane_look.js';
import { Signs, SIGN, ORDER } from './signs.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), TAU = Math.PI * 2, flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
const STEP = { id: 'twelvane_step', name: 'Slow Step', kind: 'slam', power: 23, cost: 0, cool: 3.4, range: 6, stage: 1 }, TAIL = { id: 'twelvane_tail', name: 'The Long Tail', kind: 'burst', power: 20, cost: 0, cool: 9, range: 7, stage: 1 };
const LINES = new Set(['beam', 'bolt', 'dash', 'charge', 'line']), MANY = new Set(['rain', 'volley', 'summon', 'trap', 'pool']), WIDE = new Set(['burst', 'wave']);
const SHAPE = { fire: 'burst', water: 'line', ice: 'line', earth: 'burst', leaf: 'line', magic: 'line', sky: 'burst', electric: 'line', fairy: 'wave', poison: 'rain', light: 'beam', dark: 'burst' };
const HALF = 0.4, LEAD = 2; // where the Balance begins; how many feathers one ring may be ahead

export class Boss extends BossFight {
  static SIGN = SIGN;
  constructor(C, creature, opts) {
    super(C, creature, opts); this.arena.radius = clamp(this.arena.radius, 26, 34); this.act.K.kb = 5; this.cap = 0.45; this.at = 0; this.turnT = 1e9; this.pat = 1e9; this.deckN = 0; this.quiet = 0; this.openT = 0; this.sigT = 0; this.helpT = 4; this.helpN = 0; this.focus = null; this.active = null; this.lit = []; this.book = []; this.busy = 0; this.circleT = 1e9; this.offs = []; this.won3 = new Map(); this.kinds = new Set();
    this.rig = new Rig(this); this.parts = this.rig.parts; this.info.wheel = { now: [], next: [], k: 0, lit: this.lit }; this.info.scales = { n: [0, 0, 0], heavy: -1, uids: this.g.rings.equipped.slice(0, 3) }; this.old = new THREE.Vector3().copy(creature.pos); this.offs.push(C.g.bus.on('hit', (e) => this.note(e)));
  }
  makePhases() { return [{ name: 'The Twelve Feathers', at: 1 }, { name: 'The Balance', at: HALF }]; }
  loom() { this.act.radius = this.C.girth(this.c); this.tip = this.C.front(this.c); } // it is large enough. tip: from its middle to the end of its nose or its tail
  border() {} // the rig draws one thin line where the arena ends
  /** Huge and calm: it never walks over anybody, and it stays near the middle of its clock. */
  stay() {
    const c = this.c, o = this.old, m = this.aim, L = this.arena, dx = c.pos.x - o.x, dz = c.pos.z - o.z, tx = m.pos.x - o.x, tz = m.pos.z - o.z, d = hyp(tx, tz) || 1, f = (dx * tx + dz * tz) / d, near = this.C.room(c, m) - 1.4;
    if (f > 0 && near < 0) { const cut = Math.min(f, -near); c.pos.x -= tx / d * cut; c.pos.z -= tz / d * cut; } const r = flat(c.pos, L.pos), top = Math.max(9, flat(o, L.pos)); if (r > top) { c.pos.x = L.pos.x + (c.pos.x - L.pos.x) * top / r; c.pos.z = L.pos.z + (c.pos.z - L.pos.z) * top / r; } o.copy(c.pos);
  }
  name(cls) { return this.g.data.classes[cls]?.name || cls; }
  tell(key, text, cls, kind = 'warn') { if (this.told.has(key)) return; this.told.add(key); this.g.ui?.hint?.('twelvane', key, text, { cls: cls || this.cls }); this.g.bus.emit('boss:warn', { text, kind: key }); }
  hand(cls) { return { ...this.act, cls, hits: new Set() }; }
  get on() { return !this.off && this.state === 'fight'; }
  get still() { return !!this.g.settings?.v.reducedMotion; }

  setPair() {
    const c = this.c, I = this.info, a = ORDER[this.at], b = ORDER[(this.at + 6) % 12], w = I.wheel; this.cls = c.cls = I.cls = a; c.cls2 = I.cls2 = b; this.act.cls = b; w.now[0] = a; w.now[1] = b; w.next[0] = ORDER[(this.at + 1) % 12]; w.next[1] = ORDER[(this.at + 7) % 12]; w.k = 0; this.rig.light(a, b); this.g.bus.emit('boss:class', { creature: c, cls: a, cls2: b });
  }
  /** One place on. Shown four ways: the parts, the wheel on the ground, the two words above it and the boss bar. */
  turn() {
    this.at = (this.at + 1) % 12; this.setPair(); const [a, b] = this.info.wheel.now, K = this.g.data.classes, good = ORDER.filter((q) => K[q].strong.includes(a) || K[q].strong.includes(b)); this.C.number(this.c, `${this.name(a)} and ${this.name(b)}`, 'word'); this.C.sound('hammer', this.c, 0.5); this.C.sound('charge_full', this.c, 0.8); this.g.fx?.shockwave?.(this.c.pos, { cls: a, radius: 7, wall: false }); this.g.fx?.shockwave?.(this.c.pos, { cls: b, radius: 5, wall: false });
    this.turns = (this.turns || 0) + 1; if (this.turns === 1) this.tell('turn', 'The wheel turns, and its class turns with it. Two parts are lit: hit them with what beats them.', a, 'lore'); else if (this.turns === 2) this.tell('turn2', `${this.name(a)} and ${this.name(b)} are lit. ${good.slice(0, 3).map((q) => this.name(q)).join(', ')} beat them.`, a, 'lore');
  }
  /** The parts stop, all at once: something is coming. */
  hush(t = 0.7) { this.quiet = Math.max(this.quiet, t); this.C.sound('whisper', this.c, 0.8); this.C.sound('knock', this.c, 0.45); }

  // ======== the scales ========
  slot() { const R = this.g.rings; return R.equipped.indexOf(this.C.team.out?.uid); }
  /** How far ahead of the others this ring is. Rings that need a rest do not count. */
  ahead(slot) { const T = this.C.team, n = this.info.scales.n; let low = 1e9; for (let i = 0; i < 3; i++) if (i !== slot && T.able(T.ring(i))) low = Math.min(low, n[i]); return low === 1e9 ? 0 : n[slot] - low; }
  heavy(slot = this.slot()) { return slot >= 0 && this.ahead(slot) >= LEAD; }
  weigh() { const s = this.info.scales; let h = -1; for (let i = 0; i < 3; i++) if (this.heavy(i)) h = i; if (h !== s.heavy) { s.heavy = h; this.g.bus.emit('twelvane:scales', { n: s.n, heavy: h }); } }

  // ======== the flow ========
  intro() { super.intro(); this.t = this.still ? 4.4 : 6.2; const at = this.c.pos; this.C.later(1.1, () => { if (!this.off) { this.rig.appear(); this.rig.forms.unfold(this.still ? 1.2 : 4.6); } }); this.g.fx?.shockwave?.(at, { cls: 'light', radius: this.arena.radius * 0.8, soft: true }); this.C.camera(this.t - 0.2, this.view(this.t - 0.2), { lock: true, clear: 'all', in: 0.5, out: 0.7 }); }
  /** It opens its feathers, one after the other, and looks at you. */
  view() { const c = this.c, h = this.C.tall(c), r = this.C.front(c) + h * 0.9 + 3, m = this.aim, y0 = Math.atan2(m.pos.x - c.pos.x, m.pos.z - c.pos.z); return (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 + 0.5 - e * 0.7; p.set(c.pos.x + Math.sin(y) * r * (1.2 - e * 0.1), c.pos.y + h * (0.2 + e * 0.35), c.pos.z + Math.cos(y) * r * (1.2 - e * 0.1)); l.set(c.pos.x, c.pos.y + h * (0.45 + e * 0.12), c.pos.z); }; }
  roar(k = 1) { if (this.state === 'intro') { this.C.sound('chimes', this.c); return; } super.roar(k); }
  enter(i) {
    const c = this.c, B = this.brain, d = c.data || {}, m = (k) => (d.moves || []).find((q) => q.kind === k); this.hazT = this.finT = 1e9; B.strings = []; c.fight.rage = 1; if (c.fight.act) this.C.endAction(c.fight.act); c.stop?.();
    if (i === 0) { B.asleep = true; this.setClass(null); this.scatter(); return; }
    B.asleep = false; this.focus = this.active = null; B.moves = [STEP, TAIL, m('slash'), m('volley')].filter(Boolean); B.mul = { gap: 1.35, chain: -0.5, links: 1 }; c.fight.rage = 1.04; this.at = (this.C.rng() * 12) | 0; this.setPair(); this.turnT = 11; this.pat = 2; this.circleT = 20; this.rig.wake(1); this.tell('whole', `All twelve powers in one body. ${this.name(c.cls)} and ${this.name(c.cls2)} shine now: swap to what beats them.`, c.cls, 'lore');
  }
  setClass(cls) { const c = this.c, I = this.info, w = I.wheel; this.cls = I.cls = c.cls = cls || 'myth'; delete c.cls2; I.cls2 = null; this.act.cls = cls || 'light'; w.now.length = w.next.length = 0; if (cls) w.now.push(cls); w.k = 0; this.g.bus.emit('boss:class', { creature: c, cls, cls2: null }); }
  think(dt) {
    const T = this.c.fight, calm = T.stagT <= 0; if (!this.rage && this.time > this.tier.rage) { this.rage = true; this.info.enraged = true; T.rage += 0.1; this.roar(0.8); this.g.bus.emit('boss:enrage', { creature: this.c }); }
    if (this.quiet > 0) this.quiet -= dt; if (this.busy > 0) this.busy -= dt; if (this.info.phase === 0) this.trials(dt); else if (calm) { if (this.busy <= 0) this.wheel(dt); this.pat -= dt; this.whole(dt); } this.gifts(dt);
  }
  wheel(dt) { const w = this.info.wheel, every = 11; this.turnT -= dt; w.k = clamp(1 - this.turnT / every); if (this.turnT < 1.3 && !this.warned) { this.warned = true; this.quiet = Math.max(this.quiet, 1.3); this.rig.soon = 1.3; this.C.sound('ring_select', this.c, 0.7); } if (this.turnT <= 0) { this.turnT = every; this.warned = false; this.turn(); } }
  update(dt) {
    super.update(dt); if (this.off) return; const c = this.c, L = this.arena; this.stay(); if (this.info.phase === 0 && this.state !== 'intro') { const d = flat(c.pos, L.pos); if (d > 0.3 && c.fight.stagT <= 0) { const k = Math.min(1, dt * 1.6); c.pos.x += (L.pos.x - c.pos.x) * k; c.pos.z += (L.pos.z - c.pos.z) * k; } if (this.on) this.C.turnYaw(c, Math.atan2(this.aim.pos.x - c.pos.x, this.aim.pos.z - c.pos.z), dt * 0.7); } else if (this.state === 'change') this.C.turnYaw(c, Math.atan2(this.aim.pos.x - c.pos.x, this.aim.pos.z - c.pos.z), dt * 1.5); this.rig.update(dt); if (this.leaving) this.walkOff(dt);
  }

  // ======== 1 The Twelve Feathers ========
  /** They fly out and stand in the ground around it. */
  scatter() {
    const c = this.c, L = this.arena, r = Math.min(L.radius - 4, Math.max(this.act.radius + 7, this.tip + 4.5)), life = c.maxHp * 0.024, y0 = Math.atan2(this.aim.pos.x - c.pos.x, this.aim.pos.z - c.pos.z) + TAU / 24; this.pat = 1e9;
    this.parts.forEach((p, i) => this.C.later(0.2 + i * 0.09, () => { if (!this.on) return; const a = y0 + i / 12 * TAU; p.plant(this.ground(new THREE.Vector3(L.pos.x + Math.sin(a) * r, 0, L.pos.z + Math.cos(a) * r)), life); this.C.addFighter(p, { team: 'wild', role: 'part' }); const T = p.fight; T.def = c.fight.def; T.stagMax = 170; this.C.sound('cast_' + p.cls, p, 0.4); this.g.bus.emit('boss:part', { cls: p.cls, state: 'loose' }); }));
    this.tell('choose', 'Twelve feathers, twelve short trials. Strike one, and its trial begins. You choose the order.', 'light', 'lore'); const R = this.g.rings, K = new Set(R.equipped.map((u) => u && this.g.data.byId[R.get(u)?.id]?.cls).filter(Boolean)); this.C.later(6, () => { if (!this.on) return; if (K.size < 2) this.tell('one', 'It looks at your rings for a long time. They are all of one kind.', 'light', 'lore'); else this.tell('scales', 'It weighs you. Let every ring win its share of the feathers.', 'light', 'lore'); });
  }
  /** You have struck a waiting feather. */
  chosen(p) {
    if (!this.on || this.active) { if (this.active && this.C.time > (this.oneT || 0)) { this.oneT = this.C.time + 3; this.C.number(p, 'One after the other', 'word'); } return; } this.active = p; const n = this.lit.length; this.setClass(p.cls); this.C.number(p, 'The ' + this.name(p.cls), 'word'); this.C.sound('gate_open', p, 0.6); this.C.sound('cast_' + p.cls, p); this.g.fx?.shockwave?.(p.pos, { cls: p.cls, radius: 5 }); p.rouse(); this.sigT = 0.7; this.sigN = 0; this.round = n; this.hush(0.7); this.tell('trial', 'Its trial has begun. Read its sign, then beat the feather.', p.cls, 'lore');
    if (this.heavy()) this.C.later(1, () => { if (this.on && this.active === p) this.tell('heavy', 'This ring already carries more than the others. Let another one end this trial.', p.cls, 'warn'); });
  }
  trials(dt) {
    const c = this.c, T = c.fight, p = this.active; T.stag = 0; T.stagRest = 0.5; this.weigh(); let f = null, bd = 1e9; if (p) f = p; else for (const q of this.parts) if (q.loose && q.alive && q.state === 'stand') { const d = flat(q.pos, this.aim.pos) - (q === this.g.player.lockTarget ? 100 : 0) - this.liking(q) * 5; if (d < bd) { bd = d; f = q; } } this.focus = f; if (!p) { this.idleT = (this.idleT || 0) + dt; if (this.idleT > 14 && !this.nudged) { this.nudged = true; this.tell('nudge', 'It waits. Strike one of the feathers in the ground.', 'light', 'lore'); } return; } this.idleT = 0;
    this.sigT -= dt; if (this.sigT <= 0 && p.free) { p.perform(); this.sigN++; this.sigT = Math.max(3.4, 5.2 - this.round * 0.16); } else if (this.sigT <= 0) this.sigT = 0.3;
    if (this.round < 5 || this.busy > 0) return; if ((this.pat = Math.min(this.pat, 5) - dt) > 0 || p.state === 'act' || p.state === 'wind') return; this.pat = 7.5 - (this.round > 8 ? 1.5 : 0); const L = ['word', 'slices', 'inout'], k = L[this.deckN++ % 3]; this.hush(); this.busy = 2.4; this.C.later(0.65, () => { if (this.on && this.active) this['g_' + k](p.cls, 0); }); // from the sixth feather on it hums along, calmly
  }
  /** Which waiting feather suits the ring that is out: lock-on and the arrow prefer it a little. */
  liking(q) { const m = this.C.clsOf(this.aim); return this.C.effect(m, q.cls) - this.C.effect(q.cls, m); }
  g_inout(cls, n) { const p = this.c.pos.clone(), r = Math.max(this.act.radius + 5.5, this.tip + 3), L = [[0, r], [r, r + 8]], a = flat(this.aim.pos, p) > r ? 1 : 0; for (let i = 0; i < 2 + n; i++) this.C.later(i * 1.3, () => this.band(p, ...L[(i + a) % 2], i ? 1.3 : 1.45, 20, cls)); this.tell('inout', 'Near, then far. Step into the place it has just struck!', cls); }
  g_slices(cls, n) { const p = this.c.pos.clone(), y = Math.atan2(this.aim.pos.x - p.x, this.aim.pos.z - p.z); for (let i = 0; i < 2 + n; i++) this.C.later(i * 1.3, () => { for (const q of [0, Math.PI]) this.slice(p, y + q + i * Math.PI / 2, 0.62, 21, 1.25, 20, i % 2 ? this.c.cls : cls); }); }
  g_word(cls, n) { for (let i = 0; i < 2 + n; i++) this.C.later(i * 1.6, () => { if (this.on) this.ripple(this.c.pos, 7, 3, 18, { cls: i % 2 ? this.c.cls : cls }); }); this.tell('word', 'A word, as slow as a breath. Slip through its gaps!', cls); }
  /** The last blow of a trial must not come from the ring that is far ahead. */
  spare(p) { if (!this.heavy()) return false; if (this.C.time > (this.sayT || 0)) { this.sayT = this.C.time + 2.5; this.C.number(p, 'The scales tip', 'stagger'); this.C.sound('denied', p); this.g.ui?.hint?.('twelvane', 'tip', 'The scales tip. Let another ring strike the last blow.', { cls: p.cls }); } return true; }
  freed(p) {
    this.C.removeFighter(p); this.active = null; const n = this.lit.push(p.cls), R = this.g.rings, s = this.slot(), S = this.info.scales, c = this.c, C = this.C; if (s >= 0) { S.n[s]++; const d = this.g.data.byId[R.get(R.equipped[s])?.id]; if (d) this.kinds.add(d.cls); } this.weigh(); p.goHome(); C.slow(0.35, 0.45); C.hitstop(0.1); C.sound('gate_open', p, 0.7); this.g.fx?.shockwave?.(p.pos, { cls: p.cls, radius: 6 }); C.number(p, `${n} of 12`, 'perfect'); if (R && typeof R.charge === 'number' && !R.form) R.charge = clamp(R.charge + 0.1); this.gift(0.045, 12); this.g.bus.emit('boss:part', { cls: p.cls, state: 'home', n }); this.g.bus.emit('twelvane:scales', { n: S.n, heavy: S.heavy });
    this.tell('home', `The ${this.name(p.cls)} stands on your side now. Choose the next one.`, p.cls, 'good'); this.setClass(null); const low = c.maxHp * (1 - (1 - HALF) * n / 12); C.later(0.4, () => { if (!this.on || c.hp <= low) return; this.ray(p, 0); c.hp = Math.max(1, Math.round(low)); this.changed = true; if (n === 12) { this.next = 1; this.toPhase(); } });
  }
  /** It only watches while the trials run. */
  take(n, from) { if (!this.on) return 0; if (this.info.phase === 0) { if (this.C.time > (this.watchT || 0)) { this.watchT = this.C.time + 5; this.C.number(this.c, this.active ? 'It only watches' : 'Choose a feather', 'word'); } return 0; } if (this.c.hp - n < 1) { this.bow(); return 0; } return super.take(n, from); }
  ray(p, share) { const C = this.C, c = this.c; if (!p.lit) return; p.flash = 1; this.g.fx?.beam?.(p.mid.clone(), C.chest(c, new THREE.Vector3()), { cls: p.cls, width: 0.4, time: 0.4 }); C.sound('impact_' + p.cls, c, 0.6); if (!share) return; const n = Math.min(c.maxHp * share, c.hp - Math.ceil(c.maxHp * this.floor) - 1); if (n > 0) { c.hp -= n; this.changed = true; C.number(c, String(Math.round(n)), 'part'); } }
  /** What the lit ones do for you: strike what you fight, or, while there is only the shell, fill your meter and mend you. */
  gifts(dt) {
    if (!this.lit.length || (!this.active && this.idleT > 6) || (this.helpT -= dt) > 0) return; this.helpT = Math.max(1.5, 5 - this.lit.length * 0.3); const p = this.rig.of(this.lit[this.helpN++ % this.lit.length]), me = this.aim, C = this.C, f = this.active; if (!p.lit || !C.alive(me)) return; p.flash = 1;
    if (!f) { const R = this.g.rings; if (R && typeof R.charge === 'number' && !R.form) R.charge = clamp(R.charge + 0.05); C.heal(me, me.maxHp * 0.02, { quiet: true }); this.g.fx?.beam?.(p.mid.clone(), C.chest(me, new THREE.Vector3()), { cls: p.cls, width: 0.25, time: 0.5 }); C.sound('ring_get', me, 0.4); return; }
    const t = f, A = { actor: me, f: me.fight, target: t, cls: p.cls, dir: V.subVectors(t.pos, p.pos).setY(0).normalize().clone(), wild: false, k: 1, K: { stag: 8, kb: 1, role: 'far' }, move: { id: 'gift', name: `Gift of the ${this.name(p.cls)}`, kind: 'bolt', power: 11, range: 60 }, hits: new Set() }; C.shoot(A, { from: p.mid, speed: 27, r: 0.7, power: 11, home: 5, size: 1.1, look: 'orb', light: true, heavy: false, life: 3 }); C.sound('cast_' + p.cls, p, 0.6);
  }
  push(r, k) { for (const f of this.C.fighters) { if (f.team !== 'player') continue; const d = Math.max(1, flat(f.pos, this.c.pos)); if (this.C.edge(this.c, f.pos.x, f.pos.z) < r) { f.fight.push.x += (f.pos.x - this.c.pos.x) / d * k; f.fight.push.z += (f.pos.z - this.c.pos.z) / d * k; } } }
  /** A breath for your side. */
  gift(life, energy) { for (const f of this.C.fighters) if (f.team === 'player') { f.energy = Math.min(f.maxEnergy, f.energy + energy); this.C.heal(f, f.maxHp * life); } const p = this.g.player; if (this.aim !== p) p.hp = Math.min(p.maxHp, p.hp + p.maxHp * life); }

  // ======== 2 The Balance ========
  change() {
    const c = this.c, h = c.height || 6, me = this.aim, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z), r = this.C.front(c) * 0.8 + h * 0.8 + 3; this.t = 4.6; this.C.hitstop(0.14); this.C.slow(0.25, 0.7); this.quiet = 1; this.focus = null; this.gift(0.3, 40);
    this.C.camera(this.t - 0.2, (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 - 0.5 + e * 0.6; p.set(c.pos.x + Math.sin(y) * (r + e * h * 0.4), c.pos.y + h * (0.35 + e * 0.6), c.pos.z + Math.cos(y) * (r + e * h * 0.4)); l.set(c.pos.x, c.pos.y + h * (0.55 + e * 0.1), c.pos.z); }, { lock: true, clear: true, in: 0.4, out: 0.7 });
    for (const [k, p] of this.parts.entries()) this.C.later(0.4 + k * 0.1, () => { if (!this.off) p.back(); }); this.C.later(1.9, () => { if (this.off) return; this.C.play(c, 'special', { time: 1.8 }); this.C.sound('gate_open', c); this.roar(1.2); this.push(12, 13); this.rig.forms.go('whole', 2); this.g.fx?.flash?.('#fff6e4', 0.4, 0.7); for (const q of ORDER) this.g.fx?.shockwave?.(c.pos, { cls: q, radius: 5 + ORDER.indexOf(q) * 1.4, wall: false, mark: false, power: 0.4 }); });
  }
  whole(dt) {
    this.circleT -= dt; if (this.busy > 0 || this.c.fight.act || this.C.stunned(this.c)) return; if (this.circleT <= 0 && this.book.length > 2) { this.fullCircle(); return; } if (this.pat > 0) return;
    const L = ['pair', 'clock', 'pair', 'stars'], k = L[this.deckN++ % L.length]; this.hush(0.8); this.brain.gap = Math.max(this.brain.gap, 2.4); this.pat = 7.6; this.C.later(0.75, () => { if (this.on) this['w_' + k](); });
  }
  /** Two parts leave the ring and do what they are known for, one after the other. */
  w_pair() { const P = [['fire', 'fairy'], ['ice', 'earth'], ['electric', 'magic'], ['leaf', 'poison'], ['water', 'light'], ['earth', 'fairy'], ['magic', 'poison'], ['dark', 'ice']][(this.pairN = (this.pairN ?? this.C.rng() * 8 | 0) + 1) % 8]; let t = 0; for (const [i, q] of P.entries()) this.C.later(i * 1.9, () => { if (!this.on) return; const p = this.rig.of(q), y = Math.atan2(this.aim.pos.x - this.c.pos.x, this.aim.pos.z - this.c.pos.z) + (i ? 0.7 : -0.7); p.sortie(y, () => { t = this['s_' + q](p); return t; }); this.C.number(p, SIGN[q][0], 'word'); this.tell('s_' + q, SIGN[q][1], q); }); this.pat += 1.5; }
  /** Remembers the strongest blows of the whole fight, yours and its own. */
  note(e) {
    if (!this.on || e.tick || e.blocked || !(e.amount > 0) || !e.cls || e.basic || !e.name || /^Gift/.test(e.name)) return; const mine = e.from?.team === 'player' && (e.target === this.c || e.target.fight?.r.hot), his = e.from === this.c && e.target.team === 'player'; if (!mine && !his) return; let name = e.name, kind = e.kind; if (name === 'Arena') { const f = this.info.phase === 0; name = f ? 'The Circle' : SIGN[e.cls]?.[0] || name; kind = f ? 'burst' : SHAPE[e.cls]; } const B = this.book, old = B.find((q) => q.name === name && q.mine === mine), n = e.amount / (e.target.maxHp || 1);
    if (old) { if (n > old.n) { old.n = n; old.at = this.time; } return; } const L = B.filter((q) => q.mine === mine); if (L.length < 5) B.push({ name, cls: e.cls, kind, mine, n, at: this.time }); else { const w = L.reduce((a, b) => (b.n < a.n ? b : a)); if (n > w.n) Object.assign(w, { name, cls: e.cls, kind, n, at: this.time }); }
  }
  /** Full Circle: every blow comes back once, in order, on an even beat. Then the ring closes and it stands empty: the best opening of the fight. */
  fullCircle() {
    this.circles = (this.circles || 0) + 1; const C = this.C, c = this.c, his = this.book.filter((q) => !q.mine).sort((a, b) => b.n - a.n), mine = this.book.filter((q) => q.mine).sort((a, b) => b.n - a.n), k = this.circles > 1 ? 4 : 3, L = [...mine.slice(0, k), ...his.slice(0, k)].sort((a, b) => a.at - b.at), beat = this.circles > 1 ? 1.02 : 1.15, top = [Math.max(1e-6, ...his.map((q) => q.n)), Math.max(1e-6, ...mine.map((q) => q.n))]; this.busy = 2.2 + L.length * beat + 5; this.pat = this.busy + 1.5; this.circleT = 48; this.brain.gap = this.busy; this.brain.plan = null; c.stop?.(); this.hush(1.9); this.rig.gather(this.busy - 5);
    C.play(c, 'special', { time: 2 }); C.number(c, 'Full Circle', 'word'); C.sound('boss_charge', c); this.g.bus.emit('boss:finisher', { name: 'Full Circle', time: 1.9, blows: L.map((q) => ({ name: q.name, cls: q.cls, mine: q.mine })) }); this.tell('full', 'Every strong blow of this fight comes back once, yours too. Move on the beat!', 'light'); C.slow(0.4, 0.4);
    L.forEach((b, i) => C.later(1.9 + i * beat, () => { if (this.on) this.replay(b, 15 + 9 * b.n / top[b.mine ? 1 : 0]); })); C.later(2.1 + L.length * beat + 0.8, () => { if (!this.on) return; this.g.fx?.shockwave?.(c.pos, { cls: 'light', radius: 12 }); C.sound('shell_break', c); C.stagger(c, 5); C.number(c, 'Empty', 'word'); this.tell('empty', 'The circle is closed, and it stands empty. Now!', 'light', 'great'); });
  }
  replay(b, power) {
    const c = this.c, C = this.C, cls = b.cls, m = this.aim, p = this.lead(0.35), t = 0.95; this.rig.of(cls).flash = 1; C.sound('ring_select', c); C.number({ pos: p, height: 2 }, (b.mine ? 'Yours: ' : '') + b.name, 'word');
    if (LINES.has(b.kind)) this.wall(this.ground(c.pos.clone()), Math.atan2(p.x - c.pos.x, p.z - c.pos.z), this.arena.radius * 1.5, 1.2, t, power, cls); else if (MANY.has(b.kind)) for (let i = 0; i < 3; i++) this.strike(i ? this.ground(new THREE.Vector3(p.x + Math.sin(i * 3.1 + m.yaw) * 4.4, 0, p.z + Math.cos(i * 3.1 + m.yaw) * 4.4)) : p, 2.3, t, power, { cls }); else if (WIDE.has(b.kind)) this.band(p, 0, 4.4, t + 0.1, power, cls); else this.strike(p, 3, t, power, { cls });
  }

  // ======== the end ========
  /** Nobody beats it down. When it has seen enough it bows. */
  bow() {
    if (!this.on) return; const c = this.c, even = this.kinds.size > 1; this.g.bus.emit('twelvane:bow', { creature: c, even }); if (even) { c.hp = 1; this.beaten(this.aim); return; }
    this.setState('sink'); this.t = 1e9; c.fight.immune = true; this.sweep(); this.brain.relax(); this.brain.asleep = true; if (c.fight.act) this.C.endAction(c.fight.act); this.rig.forms.go('twelve', 1.5); this.C.slow(0.3, 1); this.C.sound('chimes', c); this.C.play(c, 'call', { time: 2 }); this.g.ui?.toast?.('It bows to you, and walks on. All your rings were of one kind. Come back with rings that differ.', { kind: 'lore', id: c.id }); this.leaving = { t: 0, y: Math.atan2(c.pos.x - this.aim.pos.x, c.pos.z - this.aim.pos.z) };
  }
  walkOff(dt) { const E = this.leaving, c = this.c; E.t += dt; if (E.t > 2.2) { c.hold = false; c.moveTo?.(V.set(c.pos.x + Math.sin(E.y) * 20, c.pos.y, c.pos.z + Math.cos(E.y) * 20), 6); } if (E.t > 6.5) { this.leaving = null; this.info.bowed = true; this.end(false); } }
  end(won) { if (this.off) return; this.restore(); super.end(won); }
  restore() { const c = this.c, d = c.data || {}; c.cls = d.cls || 'myth'; delete c.cls2; this.brain.asleep = false; for (const p of this.parts) if (p.fight && this.C.extra.has(p)) this.C.removeFighter(p); for (const f of this.offs) f?.(); this.offs.length = 0; }
  dispose() { this.restore(); super.dispose(); this.rig.dispose(); }
}
for (const k of Object.keys(Signs)) if (!Object.hasOwn(Boss.prototype, k)) Object.defineProperty(Boss.prototype, k, { value: Signs[k], writable: true, configurable: true });
