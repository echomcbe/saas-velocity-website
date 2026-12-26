// The last fight: Aeonyx, the First Ring. Not evil: the oldest child in the world, woken with a hole in its chest. Nobody lands a killing blow here; the fight ends when you hold out a hand.
//   1 The Circle   calm and geometric. Two of its twelve parts are lit, and with them two classes; what beats either of them hits hard. Every few breaths the wheel turns one place.
//   2 The Twelve   the parts come loose, three at a time, each with one signature attack of its class. A beaten part goes home to its place on the floor, lights up and helps you.
//                  The body closes in a shell that only a risen legendary ring can crack. Every crack opens it for a while; then the next three come.
//   3 The Whole    above the clouds, all twelve at once. Unmake takes a stage from your creature: run through your own light to take it back, or change rings. Full Circle gives the strongest blows of the fight back, yours too.
//   the end        it sinks down, the empty middle opens, and the last input is reaching out a hand: event `aeonyx:reach {creature, pos}`, then boss:end {won:true}. No ring is handed out here: the story asks what happens next.
// The warning is always the same: the parts stop, all at once, and it is quiet. Everything can be walked out of, dodged through or (in human form) jumped.
// The model has bones part0..part11 around its chest in the order of ORDER; until it is there, twelve pieces made here stand in for them. A loose piece is always one of these.
// combat.boss carries two more things here:  cls, cls2  the classes it has right now,  wheel {now:[a, b], next:[c, d], k 0..1 until it turns, lit:[classes that came home]}.   Events: boss:class {creature, cls, cls2}, boss:part {cls, state:'loose|home|back'}, unmake {actor, on, time}
import * as THREE from 'three';
import { clamp, angDiff, smooth, damp } from '../util.js';
import { BossFight } from './boss.js';
import { Rig, ORDER, FLOOR, PLACE } from './aeonyx_look.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), W = new THREE.Vector3(), TAU = Math.PI * 2, flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
const WAVES = [['fire', 'ice', 'fairy'], ['water', 'electric', 'leaf'], ['earth', 'magic', 'poison'], ['sky', 'light', 'dark']]; // together they never ask for two things at once
const SIGN = { // each part: the name of its one attack, and what to do about it
  fire: ['Closing Fire', 'Fire closes round you. Leave by the gap!'], water: ['The Stopped Wave', 'The wave stops, then it runs. Find the gap!'], ice: ['Snowflake', 'Stand between the arms. Then they turn!'], earth: ['Three Steps', 'Near, middle, far. Step in behind the blow!'], leaf: ['Sprouts', 'Step on the sprouts before they grow!'], magic: ['Constellation', 'The lines light up one by one. The middle is safe!'],
  sky: ['The Eye', 'Walk with the eye of the storm!'], electric: ['Zigzag', 'It leaps along its line. Step aside each time!'], fairy: ['Round Dance', 'The gaps walk round. Walk with them!'], poison: ['Puffballs', 'They follow you, then they burst. Lead them away!'], light: ['Sundial', 'Two hands turn, one fast, one slow!'], dark: ['Lanterns', 'It goes dark. Stand by a lantern!'],
};
const STEP = { id: 'aeonyx_step', name: 'Slow Step', kind: 'slam', power: 24, cost: 0, cool: 3.4, range: 6, stage: 1 }, TAIL = { id: 'aeonyx_tail', name: 'The Long Tail', kind: 'burst', power: 20, cost: 0, cool: 9, range: 7, stage: 1 };
const LINES = new Set(['beam', 'bolt', 'dash', 'charge', 'line']), MANY = new Set(['rain', 'volley', 'summon', 'trap', 'pool']), WIDE = new Set(['burst', 'wave']);
const DOWN = { 5: 0.8, 4: 0.75, 3: 0.78, 2: 0.76, 1: 0.8 }; // one stage weaker

const SHAPE = { fire: 'burst', water: 'line', ice: 'line', earth: 'burst', leaf: 'line', magic: 'line', sky: 'burst', electric: 'line', fairy: 'wave', poison: 'rain', light: 'beam', dark: 'burst' };

export class Boss extends BossFight {
  static SIGN = SIGN;
  constructor(C, creature, opts) {
    super(C, creature, opts); this.arena.radius = Math.min(this.arena.radius, 34); this.act.K.kb = 5; this.at = 0; this.turnT = 1e9; this.pat = 1e9; this.deckN = 0; this.quiet = 0; this.openT = 0; this.wave = -1; this.floor = 1; this.sigT = 0; this.sigN = 0; this.helpT = 4; this.helpN = 0; this.focus = null; this.lit = []; this.book = []; this.ends = null; this.cut = null; this.busy = 0; this.circleT = 1e9; this.unT = 1e9; this.offs = [];
    this.rig = new Rig(this); this.parts = this.rig.parts; this.info.wheel = { now: [], next: [], k: 0, lit: this.lit }; this.old = new THREE.Vector3().copy(creature.pos); this.offs.push(C.g.bus.on('hit', (e) => this.note(e)), C.g.bus.on('swap', () => { this.cut?.end?.(false); }));
  }
  makePhases() { return [{ name: 'The Circle', at: 1 }, { name: 'The Twelve', at: 0.76 }, { name: 'The Whole', at: 0.4 }]; }
  loom() { this.act.radius = this.C.girth(this.c); this.tip = this.C.front(this.c); } // it is large enough. tip: from its middle to the end of its nose or its tail
  border() {} // the floor of the Halo is a clock already; the rig draws one thin line where the arena ends
  /** Huge and calm: it never walks over anybody, and it stays near the middle of its clock. */
  stay() {
    const c = this.c, o = this.old, m = this.aim, L = this.arena, dx = c.pos.x - o.x, dz = c.pos.z - o.z, tx = m.pos.x - o.x, tz = m.pos.z - o.z, d = hyp(tx, tz) || 1, f = (dx * tx + dz * tz) / d, near = this.C.room(c, m) - 1.4;
    if (f > 0 && near < 0) { const cut = Math.min(f, -near); c.pos.x -= tx / d * cut; c.pos.z -= tz / d * cut; } const r = flat(c.pos, L.pos), top = Math.max(9, flat(o, L.pos)); if (r > top) { c.pos.x = L.pos.x + (c.pos.x - L.pos.x) * top / r; c.pos.z = L.pos.z + (c.pos.z - L.pos.z) * top / r; } o.copy(c.pos);
  }
  name(cls) { return this.g.data.classes[cls]?.name || cls; }
  tell(key, text, cls, kind = 'warn') { if (this.told.has(key)) return; this.told.add(key); this.g.ui?.hint?.('aeonyx', key, text, { cls: cls || this.cls }); this.g.bus.emit('boss:warn', { text, kind: key }); }
  hand(cls) { return { ...this.act, cls, hits: new Set() }; }
  get on() { return !this.off && this.state === 'fight'; }
  get still() { return !!this.g.settings?.v.reducedMotion; }

  // ======== the wheel: two classes at a time ========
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

  // ======== the flow ========
  intro() { super.intro(); const at = this.c.pos; this.C.later(1.7, () => { if (!this.off) this.rig.appear(); }); this.g.fx?.shockwave?.(at, { cls: 'light', radius: this.arena.radius * 0.8, soft: true }); }
  enter(i) {
    const c = this.c, B = this.brain, d = c.data || {}, m = (k) => (d.moves || []).find((q) => q.kind === k); this.hazT = this.finT = 1e9; B.strings = []; c.fight.rage = 1; B.asleep = i === 1; if (i === 1 && c.fight.act) this.C.endAction(c.fight.act);
    if (i === 0) { this.setPair(); B.moves = [STEP, TAIL, m('wave')].filter(Boolean); B.mul = { gap: 2.1, chain: -1, links: 0 }; this.turnT = 17; this.pat = 3; this.tell('two', `Two of its parts are lit: ${this.name(c.cls)} and ${this.name(c.cls2)}. That is what it is, for now.`, c.cls, 'lore'); }
    else if (i === 1) { c.stop?.(); this.turnT = 1e9; this.pat = 1e9; this.floor = this.phases[1].at; this.close(); this.C.later(0.8, () => this.loosen()); }
    else { this.focus = null; B.moves = [STEP, TAIL, m('wave')].filter(Boolean); B.mul = { gap: 1.45, chain: -0.6, links: 1 }; c.fight.rage = 1.06; this.turnT = 11; this.pat = 2.5; this.circleT = 26; this.unT = 13; this.rig.wake(1); this.tell('whole', 'All twelve at once. Watch the ground, and swap to what beats the two that are lit.', c.cls, 'lore'); }
  }
  think(dt) {
    const T = this.c.fight, calm = T.stagT <= 0; if (!this.rage && this.time > this.tier.rage) { this.rage = true; this.info.enraged = true; T.rage += 0.1; this.roar(0.8); this.g.bus.emit('boss:enrage', { creature: this.c }); }
    if (this.quiet > 0) this.quiet -= dt; if (this.busy > 0) this.busy -= dt; if (this.info.phase === 1) this.twelve(dt); else if (calm) { if (this.busy <= 0) this.wheel(dt); this.pat -= dt; if (this.info.phase === 0) this.circle(); else this.whole(dt); } this.gifts(dt);
  }
  wheel(dt) { const w = this.info.wheel, every = this.info.phase === 0 ? 17 : 11; this.turnT -= dt; w.k = clamp(1 - this.turnT / every); if (this.turnT < 1.3 && !this.warned) { this.warned = true; this.quiet = Math.max(this.quiet, 1.3); this.rig.soon = 1.3; this.C.sound('ring_select', this.c, 0.7); } if (this.turnT <= 0) { this.turnT = every; this.warned = false; this.turn(); } }
  update(dt) { super.update(dt); if (this.off) return; const c = this.c; this.stay(); if (this.info.phase === 1 && this.state === 'fight') { const L = this.arena, d = flat(c.pos, L.pos); if (d > 0.6 && c.fight.stagT <= 0) { const k = Math.min(1, dt * 1.6 / d * 2); c.pos.x += (L.pos.x - c.pos.x) * k; c.pos.z += (L.pos.z - c.pos.z) * k; } const m = this.aim, y = Math.atan2(m.pos.x - c.pos.x, m.pos.z - c.pos.z); this.C.turnYaw(c, y, dt * 0.7); } else if (this.state === 'change') this.C.turnYaw(c, Math.atan2(this.aim.pos.x - c.pos.x, this.aim.pos.z - c.pos.z), dt * 1.5); /* it opens towards you */ this.rig.update(dt); if (this.ends) this.ending(dt); }

  // ======== 1 The Circle ========
  circle() {
    if (this.pat > 0 || this.c.fight.act) return; const L = ['inout', 'slices', 'square', 'word'], k = L[this.deckN++ % 4], cls = this.deckN % 2 ? this.c.cls2 : this.c.cls; this.hush(); const n = this.deckN > 4 ? 1 : 0; this.brain.gap = Math.max(this.brain.gap, 3.4); this.C.later(0.65, () => { if (this.on) this['g_' + k](cls, n); }); this.pat = 7.6 - n;
  }
  g_inout(cls, n) { const p = this.c.pos.clone(), r = Math.max(this.act.radius + 5.5, this.tip + 3), L = [[0, r], [r, r + 8]], a = flat(this.aim.pos, p) > r ? 1 : 0; for (let i = 0; i < 2 + n; i++) this.C.later(i * 1.3, () => this.band(p, ...L[(i + a) % 2], i ? 1.3 : 1.45, 20, cls)); this.tell('inout', 'Near, then far. Step into the place it has just struck!', cls); }
  g_slices(cls, n) { const p = this.c.pos.clone(), y = Math.atan2(this.aim.pos.x - p.x, this.aim.pos.z - p.z); for (let i = 0; i < 2 + n; i++) this.C.later(i * 1.3, () => { for (const q of [0, Math.PI]) this.slice(p, y + q + i * Math.PI / 2, 0.62, 21, 1.25, 20, i % 2 ? this.c.cls : cls); }); }
  g_square(cls, n) { const p = this.lead(0.15), s = 4.4, y = this.C.rng() * TAU; for (let i = 0; i < 4; i++) { const a = y + i * Math.PI / 2, q = this.ground(new THREE.Vector3(p.x + Math.sin(a) * s - Math.cos(a) * s * 1.5, 0, p.z + Math.cos(a) * s + Math.sin(a) * s * 1.5)); this.wall(q, a + Math.PI / 2, s * 3, 1, 1.3, 19, cls); } this.C.later(1.35, () => { if (this.on) this.strike(p, s * 0.95, 1.2, 20, { cls }); }); if (n) this.C.later(2.8, () => { if (this.on) this.g_slices(cls, -1); }); this.tell('square', 'Stay inside the square. Then get out of it!', cls); }
  g_word(cls, n) { for (let i = 0; i < 2 + n; i++) this.C.later(i * 1.6, () => { if (this.on) this.ripple(this.c.pos, 7, 3, 18, { cls: i % 2 ? this.c.cls : cls }); }); this.tell('word', 'A word, as slow as a breath. Slip through its gaps!', cls); }

  // ======== shapes ========
  /** Everything between two distances from a place. */
  band(p, r0, r1, delay, power, cls) {
    if (!this.on) return; const C = this.C, g = this.g, z = C.zone('wild', { shape: 'circle', x: p.x, z: p.z, y: p.y, radius: r1, left: delay, safe: r0 > 0 ? [{ x: p.x, z: p.z, r: r0 }] : null }); g.fx?.telegraph?.('circle', { pos: p, radius: r1, time: delay, cls, soft: r0 > 0 }); if (r0 > 0) g.fx?.decal?.(p, { cls: 'light', radius: r0, time: delay + 0.15, kind: 'safe' });
    C.later(delay, () => { z.dead = true; if (!this.on) return; const A = this.hand(cls); C.sound('impact_' + cls, { pos: p }); C.shake(0.25, 0.25); g.fx?.shockwave?.(p, { cls, radius: r1 }); const n = Math.round(5 + r1 * 0.5), r = r0 > 0 ? (r0 + r1) / 2 : r1 * 0.55; for (let i = 0; i < n; i++) { const a = i / n * TAU; g.fx?.burst?.(this.ground(V.set(p.x + Math.sin(a) * r, 0, p.z + Math.cos(a) * r)), { cls, size: 1.3, power: 0.6 }); } for (const b of C.foes(this.c, 200, [])) { const d = flat(b.pos, p), q = (b.radius || 0.5) * 0.6; if (d < r1 + q && d > r0 - q && !C.hop(b)) C.strike(A, b, { power, at: p }); } });
  }
  /** One slice of the clock. */
  slice(p, yaw, half, len, delay, power, cls) {
    if (!this.on) return; const C = this.C, g = this.g, z = C.zone('wild', { shape: 'cone', x: p.x, z: p.z, y: p.y, yaw, radius: len, angle: half * 2, left: delay }); g.fx?.telegraph?.('cone', { pos: p, yaw, radius: len, angle: half * 2, time: delay, cls });
    C.later(delay, () => { z.dead = true; if (!this.on) return; const A = this.hand(cls); C.sound('impact_' + cls, { pos: p }, 0.7); for (let d = 5; d < len; d += 5) for (const k of [-0.45, 0.45]) { const a = yaw + half * k; g.fx?.burst?.(this.ground(V.set(p.x + Math.sin(a) * d, 0, p.z + Math.cos(a) * d)), { cls, size: 1.1 + d * 0.05, power: 0.6 }); } for (const b of C.foes(this.c, 200, [])) { const d = flat(b.pos, p), q = (b.radius || 0.5) * 0.5; if (d < len + q && Math.abs(angDiff(yaw, Math.atan2(b.pos.x - p.x, b.pos.z - p.z))) < half + q / Math.max(1, d) && !C.hop(b)) C.strike(A, b, { power, at: p }); } });
  }

  // ======== 2 The Twelve ========
  change(i) {
    const c = this.c, h = c.height || 6, me = this.aim, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z), r = this.C.front(c) * 0.8 + h * 0.8 + 3, L = this.arena; const seen = this.C.memories?.wins, first = i === 1 && !seen?.aeonyx_open, open = first ? 14 : 5.5; if (first && seen) seen.aeonyx_open = { n: 0 }; /* the feathers open: one great slow movement the first time, a short one at every new try */ this.t = i === 2 ? 5.2 : this.still ? 3.4 : open + 1.6; this.cut?.end?.(true); this.C.hitstop(0.14); this.C.slow(0.25, 0.7); this.C.play(c, 'stagger', { time: 0.9 }); this.quiet = 1; this.focus = null; this.gift(0.3, 40);
    const high = i === 2 ? 0.5 : 0; this.C.camera(this.t - 0.2, (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 - 0.5 + e * 0.6; p.set(c.pos.x + Math.sin(y) * (r + e * h * high), c.pos.y + h * (0.35 + e * (0.3 + high)), c.pos.z + Math.cos(y) * (r + e * h * high)); l.set(c.pos.x, c.pos.y + h * (0.55 + e * 0.1), c.pos.z); }, { lock: true, clear: true, in: 0.4, out: 0.7 });
    c.fight.bare = 1; if (i === 1) this.C.later(0.7, () => { if (!this.off) this.rig.forms.unfold(this.still ? 1.2 : open); }); this.C.later(i === 2 || this.still ? 1.1 : open + 0.1, () => { if (this.off) return; this.C.play(c, i === 2 ? 'special' : 'roar', { time: 1.6 }); this.roar(1.2); this.push(14, 15); if (i === 2) this.rig.forms.go('whole', 2.4); else { this.rig.wake(0.6); this.g.fx?.shockwave?.(c.pos, { cls: 'light', radius: 16 }); } });
    if (i === 2) { for (const p of this.parts) if (this.C.extra.has(p)) { this.C.removeFighter(p); p.loose = false; }
      for (const [k, p] of this.parts.entries()) this.C.later(0.5 + k * 0.11, () => { if (!this.off) p.back(); }); this.C.later(2.1, () => { if (this.off) return; this.C.sound('gate_open', c); this.g.fx?.flash?.('#fff6e4', 0.5, 0.9); this.rig.rise(L); this.C.shake(0.6, 1.4); for (const q of ORDER) this.g.fx?.shockwave?.(c.pos, { cls: q, radius: 6 + ORDER.indexOf(q) * 1.6, wall: false, mark: false, power: 0.4 }); }); this.info.shell = null; }
  }
  push(r, k) { for (const f of this.C.fighters) { if (f.team !== 'player') continue; const d = Math.max(1, flat(f.pos, this.c.pos)); if (this.C.edge(this.c, f.pos.x, f.pos.z) < r) { f.fight.push.x += (f.pos.x - this.c.pos.x) / d * k; f.fight.push.z += (f.pos.z - this.c.pos.z) / d * k; } } }
  /** A breath for your side. */
  gift(life, energy) { for (const f of this.C.fighters) if (f.team === 'player') { f.energy = Math.min(f.maxEnergy, f.energy + energy); this.C.heal(f, f.maxHp * life); } const p = this.g.player; if (this.aim !== p) p.hp = Math.min(p.maxHp, p.hp + p.maxHp * life); }
  close() { this.setShell({ hp: 0.05, needs: 'risenLegendary' }); this.dome?.(); const s = this.g.fx?.shield?.(this.c, 'light', 58); this.dome = typeof s === 'function' ? s : null; this.domeT = 56; this.openT = 0; const T = this.c.fight; T.stag = 0; T.stagT = 0; this.C.clearStatus(this.c); this.tell('shell', 'It closes in a shell. Free its parts, then crack the shell with a risen legendary ring.', 'light', 'lore'); }
  /** While parts are loose they hold the shell together: free them first. */
  chip(n, from) { if (this.loose && this.opened === this.wave && super.opens(from)) { if (!(this.waitT > this.C.time)) { this.waitT = this.C.time + 4; this.C.number(this.c, 'Free its parts first', 'word'); } return; } super.chip(this.loose ? n * 0.3 : n, from); }
  /** Its shell can be cracked now: a risen legendary strikes, and no feather of this wave flies loose any more. */
  opens(a) { return super.opens(a) && !(this.loose && this.opened === this.wave); }
  closed(from) { const s = this.info.shell; return !!s && !s.broken && !super.opens(from); }
  /** Something slid off: say why, and what would help right now. */
  held() {
    const R = this.g.rings, me = this.aim, d = me.data || {}; if (this.C.time < (this.heldT || 0)) return; this.heldT = this.C.time + 9; const t = !d.legendary ? 'Only a legendary ring can crack this shell, and only wide awake.' : (R?.charge ?? 0) >= 1 ? 'Now! Awaken your ring, and hit the shell.' : 'Your ring must be awake to crack it. Fight on, the meter fills with every blow.'; this.g.ui?.line?.(!d.legendary ? 'Only an awake legendary cracks it.' : (R?.charge ?? 0) >= 1 ? 'Transform now, then hit the shell!' : 'Fill your ring first: keep striking.', 'light', 'light');
  }
  shellBroken() { this.dome?.(); this.dome = null; this.openT = 7; this.opened = this.wave; this.c.fight.bare = 2.4; this.c.fight.stagT = 7; this.chorus(); this.sigT = Math.max(this.sigT, 3); this.C.slow(0.3, 0.7); this.C.shake(0.6, 0.5); this.g.fx?.flash?.('#fffaf0', 0.35, 0.4); this.floor = Math.max(this.phases[2].at + 0.09 * (WAVES.length - 1 - this.wave), this.floor - 0.09); this.tell('open', 'The shell is open. Everybody, now!', 'light', 'great'); }
  /** Everyone who has come home strikes into the opening, one after the other; when all twelve are home they end it together. */
  chorus() {
    const L = this.lit.slice(), last = L.length === 12, c = this.c, C = this.C; L.forEach((q, i) => C.later(0.8 + i * (last ? 0.3 : 0.5), () => { if (this.on && this.openT > 0) this.ray(this.rig.of(q), 0.006); })); if (!last) return; this.finale = true;
    C.later(5.6, () => { if (!this.on || this.info.phase !== 1) return; C.number(c, 'All twelve', 'word'); C.sound('chimes', c); for (const p of this.parts) this.ray(p, 0); C.later(0.45, () => { if (!this.on || this.info.phase !== 1) return; C.shake(0.6, 0.6); this.g.fx?.flash?.('#fff8ea', 0.4, 0.5); c.hp = Math.min(c.hp, Math.round(c.maxHp * this.phases[2].at)); this.changed = true; this.next = 2; this.toPhase(); }); });
  }
  ray(p, share) { const C = this.C, c = this.c; if (!p.lit) return; p.flash = 1; this.g.fx?.beam?.(p.mid.clone(), C.chest(c, new THREE.Vector3()), { cls: p.cls, width: 0.4, time: 0.4 }); C.sound('impact_' + p.cls, c, 0.6); if (!share) return; const n = Math.min(c.maxHp * share, c.hp - Math.ceil(c.maxHp * this.floor) - 1); if (n > 0) { c.hp -= n; this.changed = true; C.number(c, String(Math.round(n)), 'part'); } }
  take(n, from) {
    const c = this.c, I = this.info; if (!this.on) return 0; if (I.phase === 2 && c.hp - n < 1) { this.sink(); return 0; } if (I.phase !== 1 || (I.shell && !I.shell.broken)) return super.take(n, from);
    const low = Math.round(c.maxHp * this.floor); if (this.floor <= this.phases[2].at || c.hp - n > low) return super.take(n, from); if (this.openT > 0.3) this.openT = 0.3; return Math.max(0, c.hp - low);
  }
  get loose() { let n = 0; for (const p of this.parts) if (p.loose && p.alive) n++; return n; }
  loosen() {
    if (!this.on || this.wave >= WAVES.length - 1) return; const L = WAVES[++this.wave]; this.hush(0.9); this.waveT = 0; this.sigT = 2.6; this.freeT = 0; const life = this.c.maxHp * 0.021, y = Math.atan2(this.aim.pos.x - this.c.pos.x, this.aim.pos.z - this.c.pos.z);
    L.forEach((cls, i) => this.C.later(0.5 + i * 0.28, () => { if (!this.on) return; const p = this.rig.of(cls); p.out(y + (i - 1) * 0.95, life); this.C.addFighter(p, { team: 'wild', role: 'part' }); const T = p.fight; T.def = this.c.fight.def; T.stagMax = 170; this.C.number(p, 'The ' + this.name(cls), 'word'); this.C.sound('cast_' + cls, p); this.g.fx?.shockwave?.(p.pos, { cls, radius: 3.5 }); this.g.bus.emit('boss:part', { cls, state: 'loose' }); }));
    if (this.wave === 0) this.tell('loose', 'Its parts have come loose. Each one knows one trick. Beat them and they remember you.', 'light', 'lore');
  }
  twelve(dt) {
    const c = this.c, T = c.fight, I = this.info, n = this.loose; this.waveT += dt; if (I.shell) { const w = n && this.opened === this.wave ? 'Free its parts first' : ''; if (I.shell.wait !== w) { I.shell.wait = w; this.changed = true; } } /* for the boss bar */ if ((this.domeT -= dt) < 0 && I.shell && !I.shell.broken) { this.dome?.(); const s = this.g.fx?.shield?.(c, 'light', 58); this.dome = typeof s === 'function' ? s : null; this.domeT = 56; }
    if (I.shell && !I.shell.broken) { T.stag = 0; T.stagRest = 0.5; } else if (this.openT > 0) { this.openT -= dt; if (this.openT <= 0) { T.stagT = 0.01; T.bare = 1; if (this.finale) return; this.push(9, 13); this.C.sound('charge_ring', c); this.g.fx?.shockwave?.(c.pos, { cls: 'light', radius: 9 }); this.close(); this.freeT = 99; } }
    let f = null, bd = 1e9; if (n) for (const p of this.parts) if (p.loose && p.alive) { const d = flat(p.pos, this.aim.pos) - (p === this.g.player.lockTarget ? 100 : 0) - (p === this.focus ? 2.5 : 0); if (d < bd) { bd = d; f = p; } } this.focus = I.shell?.broken ? null : f;
    if (this.openT > 0) return; if (n) { this.sigT -= dt; if (this.sigT <= 0) { const L = this.parts.filter((p) => p.loose && p.alive && p.free); if (L.length) { L.sort((a, b) => a.last - b.last); L[0].perform(); this.sigT = n > 2 ? 3.7 : n > 1 ? 4 : 4.8; } else this.sigT = 0.4; } }
    else if (this.wave >= 0 && this.waveT > 3) { // nobody loose: the body itself hums on, calmly, until the shell gives way or it sends the next three
      this.freeT += dt; if (this.wave < WAVES.length - 1 && (this.opened === this.wave || this.freeT > 22)) { this.loosen(); return; } this.pat = Math.min(this.pat, 4) - dt; if (this.pat <= 0) { this.pat = 6.5; const L = ['word', 'slices', 'inout'], k = L[this.deckN++ % 3], q = ORDER[(this.at = (this.at + 1) % 12)]; this.hush(); this.C.later(0.65, () => { if (this.on && this.openT <= 0) this['g_' + k](q, 0); }); }
    }
  }
  /** A part has been beaten: it wakes, goes home to its place and lights up. */
  freed(p) {
    this.C.removeFighter(p); const n = this.lit.push(p.cls), R = this.g.rings; p.goHome(); this.C.slow(0.35, 0.45); this.C.hitstop(0.1); this.C.sound('gate_open', p, 0.7); this.g.fx?.shockwave?.(p.pos, { cls: p.cls, radius: 6 }); this.C.number(p, 'Awake', 'perfect'); if (R && typeof R.charge === 'number' && !R.form) R.charge = clamp(R.charge + (this.loose ? 0.14 : 0.55)); /* the third one gives most: now the shell */ this.gift(0.05, 12); this.g.bus.emit('boss:part', { cls: p.cls, state: 'home', n }); this.tell('home', `The ${this.name(p.cls)} is awake. It goes home, and it helps you now.`, p.cls, 'good'); this.freeT = 0; this.pat = 4; if (n === 12) this.tell('all', 'All twelve are home. Only the shell is left.', 'light', 'great');
  }
  /** What the lit ones do for you: strike what you fight, or, while there is only the shell, fill your meter and mend you. */
  gifts(dt) {
    if (!this.lit.length || this.info.phase !== 1 || (this.helpT -= dt) > 0) return; this.helpT = Math.max(1.5, 5 - this.lit.length * 0.3); const p = this.rig.of(this.lit[this.helpN++ % this.lit.length]), me = this.aim, C = this.C, f = this.focus, open = this.info.shell?.broken; if (!p.lit || !C.alive(me)) return; p.flash = 1;
    if (!f && !open) { const R = this.g.rings; if (R && typeof R.charge === 'number' && !R.form) R.charge = clamp(R.charge + 0.05); C.heal(me, me.maxHp * 0.02, { quiet: true }); this.g.fx?.beam?.(p.mid.clone(), C.chest(me, new THREE.Vector3()), { cls: p.cls, width: 0.25, time: 0.5 }); C.sound('ring_get', me, 0.4); return; }
    const t = f || this.c, A = { actor: me, f: me.fight, target: t, cls: p.cls, dir: V.subVectors(t.pos, p.pos).setY(0).normalize().clone(), wild: false, k: 1, K: { stag: 8, kb: 1, role: 'far' }, move: { id: 'gift', name: `Gift of the ${this.name(p.cls)}`, kind: 'bolt', power: 11, range: 60 }, hits: new Set() }; C.shoot(A, { from: p.mid, speed: 27, r: 0.7, power: 11, home: 5, size: 1.1, look: 'orb', light: true, heavy: false, life: 3 }); C.sound('cast_' + p.cls, p, 0.6);
  }

  // ---- the twelve signatures. Each gives the time it takes. p = the part that does it ----
  s_fire(p) { const q = this.lead(0.25), a0 = Math.atan2(q.x - p.pos.x, q.z - p.pos.z) + this.C.rnd(-0.5, 0.5), n = 13; for (let i = 0; i < n; i++) { const a = a0 + Math.PI + (i - n / 2) / n * TAU * 0.98; if (Math.abs(angDiff(a0, a)) < 0.66) continue; this.C.later(i * 0.05, () => { if (this.on) this.C.pool(this.hand('fire'), { pos: this.ground(new THREE.Vector3(q.x + Math.sin(a) * 5.6, 0, q.z + Math.cos(a) * 5.6)), r: 1.4, life: 2.6, power: 4 }); }); } this.strike(q, 5, 2.15, 24, { cls: 'fire' }); return 2.5; }
  s_water(p) { const L = this.arena, y = Math.atan2(this.aim.pos.x - p.pos.x, this.aim.pos.z - p.pos.z); this.tide(y, 24, { cls: 'water', speed: 13, stop: { at: -L.radius * 0.32, time: 1.2, speed: 15, on: () => this.C.sound('whisper', p), off: () => this.C.sound('wave_far', p) } }); return 4.6; }
  s_ice() { const q = this.lead(0.2), y = this.C.rng() * TAU; for (let b = 0; b < 2; b++) this.C.later(b * 1.35, () => { if (this.on) for (let i = 0; i < 6; i++) this.wall(q, y + (i + b / 2) / 6 * TAU, 10, 0.85, 1.25, 20, 'ice'); }); return 3; }
  s_earth(p) { const q = this.lead(0.2), L = this.C.rng() < 0.65 ? [0, 1, 2] : [2, 1, 0]; p.to(q, 3.2); for (const [i, k] of L.entries()) this.C.later(i * 1.05, () => { if (!this.on) return; this.band(q, k * 4.3, k * 4.3 + 4.3, 1.1, 21, 'earth'); this.C.later(0.75, () => { p.drop = 1; }); }); return 3.5; }
  s_leaf() {
    const C = this.C, n = 5, a0 = C.rng() * TAU; for (let i = 0; i < n; i++) { const a = a0 + i / n * TAU, m = this.aim, q = this.ground(new THREE.Vector3(m.pos.x + Math.sin(a) * C.rnd(3.4, 6), 0, m.pos.z + Math.cos(a) * C.rnd(3.4, 6))), s = this.g.fx?.decal?.(q, { cls: 'leaf', radius: 1.2, time: 3.9, kind: 'trap' }); let t = 0; this.g.fx?.light?.(V.copy(q).setY(q.y + 1), 'leaf', 1, 3.4);
      this.props.push({ stop: () => { if (typeof s === 'function') s(0.2); }, update: (dt) => { t += dt; if (!this.on) return false; for (const b of C.foes(this.c, 300, (this.near ||= []))) if (flat(b.pos, q) < 1.15 + (b.radius || 0.5) * 0.6 && b.pos.y - q.y < 1.4) { C.number(b, 'Trodden', 'block'); C.sound('impact_leaf', b, 0.5); b.energy = Math.min(b.maxEnergy ?? 100, (b.energy ?? 0) + 5); this.g.fx?.burst?.(q, { cls: 'leaf', size: 1, power: 0.6 }); return false; } if (t < 3.3 + i * 0.18) return true; const m2 = this.aim; this.wall(q, Math.atan2(m2.pos.x - q.x, m2.pos.z - q.z), 15, 0.95, 0.95, 17, 'leaf'); return false; } }); } return 4.6;
  }
  s_magic() { const q = this.lead(0.1), y = this.C.rng() * TAU, P = [], R = 8.5; for (let i = 0; i < 5; i++) { const a = y + i / 5 * TAU; P.push(this.ground(new THREE.Vector3(q.x + Math.sin(a) * R, 0, q.z + Math.cos(a) * R))); this.g.fx?.decal?.(P[i], { cls: 'magic', radius: 1.3, time: 4, kind: 'ring' }); } for (let i = 0; i < 5; i++) { const a = P[(i * 2) % 5], b = P[(i * 2 + 2) % 5]; this.C.later(0.15 + i * 0.32, () => { if (this.on) this.wall(a, Math.atan2(b.x - a.x, b.z - a.z), flat(a, b), 0.85, 1.3, 19, 'magic'); }); } return 3.4; }
  s_sky(p) {
    const C = this.C, L = this.arena, m = this.aim, eye = { x: m.pos.x, z: m.pos.z, r: 4.6 }, life = 7, z = C.zone('wild', { shape: 'circle', x: L.pos.x, z: L.pos.z, y: L.pos.y, radius: L.radius + 2, left: life, safe: [eye] }), mark = this.rig.eye(eye.r), A = this.hand('sky'); let t = 0, next = 0, gust = 0, dir = Math.atan2(L.pos.x - eye.x, L.pos.z - eye.z) + C.rnd(-0.9, 0.9); const bend = C.rng() < 0.5 ? -1 : 1; C.sound('wave_far', p);
    this.props.push({ stop: () => { z.dead = true; mark.stop(); }, update: (dt) => {
      if (!this.on) return false; t += dt; if (t > 1.5 && t < life - 0.6) { dir += bend * 0.3 * dt; if (hyp(eye.x + Math.sin(dir) * 4 - L.pos.x, eye.z + Math.cos(dir) * 4 - L.pos.z) > L.radius - 5) dir += bend * 2.6 * dt; eye.x += Math.sin(dir) * 3.1 * dt; eye.z += Math.cos(dir) * 3.1 * dt; } mark.set(eye.x, eye.z, smooth(0, 0.5, t) * smooth(life, life - 0.5, t), dir); if ((gust -= dt) <= 0 && !this.still) { gust = 0.16; const a = Math.random() * TAU, r = 6 + Math.random() * 12; this.g.fx?.burst?.(V.set(eye.x + Math.sin(a) * r, this.arena.pos.y + 1, eye.z + Math.cos(a) * r), { cls: 'sky', size: 0.9, power: 0.4, ground: false }); }
      if (t < 1.5) return true; next -= dt; const hit = next <= 0; if (hit) { next = 0.62; A.hits.clear(); } for (const b of C.foes(this.c, 300, (this.near ||= []))) { const d = hyp(b.pos.x - eye.x, b.pos.z - eye.z); if (d < eye.r + 0.2) continue; const a = Math.atan2(b.pos.x - eye.x, b.pos.z - eye.z) + bend * 1.3; b.fight.push.x += Math.sin(a) * 9 * dt; b.fight.push.z += Math.cos(a) * 9 * dt; if (hit) C.strike(A, b, { power: 7, kb: 1, tick: true }); } return t < life;
    } }); return life;
  }
  s_electric(p) { const go = (i) => { if (!this.on || !p.ready) return; const q = this.lead(0.35), a = Math.atan2(q.x - p.pos.x, q.z - p.pos.z), len = Math.min(22, flat(q, p.pos) + 5), f = this.ground(p.pos.clone()), e = this.ground(new THREE.Vector3(f.x + Math.sin(a) * len, 0, f.z + Math.cos(a) * len)), L = this.arena, d = flat(e, L.pos); if (d > L.radius - 1) { e.x = L.pos.x + (e.x - L.pos.x) * (L.radius - 1) / d; e.z = L.pos.z + (e.z - L.pos.z) * (L.radius - 1) / d; } this.wall(f, Math.atan2(e.x - f.x, e.z - f.z), flat(e, f), 1, 0.85, 20, 'electric'); this.C.later(0.85, () => { if (!this.on || !p.ready) return; p.zip(e); if (i < 3) go(i + 1); }); }; go(0); return 3.8; }
  s_fairy(p) { const s = this.C.rng() * TAU, k = this.C.rng() < 0.5 ? -1 : 1; for (let i = 0; i < 3; i++) this.C.later(i * 1.15, () => { if (this.on) this.ripple(p.pos, 8.5, 3, 18, { cls: 'fairy', start: s + i * k * 0.62, half: 0.4, r: 0.6 }); }); return 4; }
  s_poison(p) { for (let i = 0; i < 4; i++) this.C.later(i * 0.3, () => { if (this.on) this.puff(p.pos, p.yaw + (i - 1.5) * 0.8, 4 + i * 0.55); }); return 4.6; }
  puff(from, y, life) {
    const C = this.C, pos = this.ground(from.clone()), dir = new THREE.Vector3(Math.sin(y), 0, Math.cos(y)); pos.addScaledVector(dir, 1.5); const vis = C.flyLook({ pos, dir, speed: 3, cls: 'poison' }, { size: 1.6, look: 'orb' }), z = C.zone('wild', { shape: 'circle', x: pos.x, z: pos.z, y: pos.y, radius: 1.4, left: life, roam: true }); let t = 0;
    this.props.push({ stop: () => { z.dead = true; vis?.stop?.(); }, update: (dt) => { if (!this.on) return false; t += dt; W.set(this.aim.pos.x - pos.x, 0, this.aim.pos.z - pos.z); const d = W.length(); W.multiplyScalar(1 / (d || 1)); dir.lerp(W, Math.min(1, dt * 2.2)).normalize(); pos.addScaledVector(dir, (t < 0.5 ? 6 : 3.5) * dt); this.ground(pos); pos.y += 0.9; z.x = pos.x; z.z = pos.z; vis?.set?.(pos, dir); if (t < life && (d > 1.3 || t < 0.8)) return true; const q = this.ground(pos.clone()); this.strike(q, 3.1, 0.75, 17, { cls: 'poison' }); C.later(0.8, () => { if (this.on) C.pool(this.hand('poison'), { pos: q, r: 2.6, life: 3.5, power: 3 }); }); return false; } });
  }
  s_light(p) { this.dial(p.pos.clone(), [{ len: this.arena.radius * 1.5, v: 0.62, w: 0.65 }, { len: 13, v: -0.36, w: 0.9 }], 6.8, 17, 'light'); return 6.9; }
  /** Hands of a clock: beams of their own length and speed round one middle. Run with them, jump them or dodge through. */
  dial(mid, L, life, power, cls) {
    const C = this.C, c = this.c, s = Math.atan2(this.aim.pos.x - mid.x, this.aim.pos.z - mid.z) + Math.PI * 0.75, H = L.map((h, i) => ({ ...h, a: s + i * 0.9, A: this.hand(cls), from: new THREE.Vector3(), to: new THREE.Vector3(), beam: null, again: 0, z: C.zone('wild', { shape: 'line', x: mid.x, z: mid.z, y: mid.y, yaw: s + i * 0.9, length: h.len, radius: h.w, left: life + 0.2, spin: h.v }) })); let t = 0; for (const h of H) this.g.fx?.telegraph?.('line', { pos: mid, yaw: h.a, length: h.len, radius: h.w, time: 1.1, cls }); C.sound('beam_wheel', { pos: mid });
    this.props.push({ stop: () => { for (const h of H) { h.z.dead = true; h.beam?.stop?.(); } }, update: (dt) => {
      if (!this.on) return false; t += dt; if (t < 1.1) return true; for (const h of H) { h.a += h.v * dt; const sx = Math.sin(h.a), sz = Math.cos(h.a); h.z.yaw = h.a; h.from.set(mid.x + sx * 0.8, mid.y + 0.8, mid.z + sz * 0.8); h.to.set(mid.x + sx * h.len, mid.y + 0.8, mid.z + sz * h.len); if (!h.beam) { h.beam = this.g.fx?.beam?.(h.from, h.to, { cls, width: h.w, time: 0.2, hold: life, impact: false }) || {}; } h.beam.set?.(h.from, h.to); if ((h.again -= dt) <= 0) { h.again = 0.8; h.A.hits.clear(); } for (const b of C.foes(c, 300, (this.near ||= []))) { const dx = b.pos.x - mid.x, dz = b.pos.z - mid.z, f = dx * sx + dz * sz; if (f > 0.6 && f < h.len && Math.abs(dx * sz - dz * sx) < h.w + (b.radius || 0.5) * 0.5 && !C.hop(b)) C.strike(h.A, b, { power, kb: 4 }); } } return t < life;
    } });
  }
  s_dark() { const m = this.aim, a = this.C.rng() * TAU, near = (y, d) => { const q = this.ground(new THREE.Vector3(m.pos.x + Math.sin(y) * d, 0, m.pos.z + Math.cos(y) * d)), L = this.arena, e = flat(q, L.pos); if (e > L.radius - 4) { q.x = L.pos.x + (q.x - L.pos.x) * (L.radius - 4) / e; q.z = L.pos.z + (q.z - L.pos.z) * (L.radius - 4) / e; } return q; }, S = [near(a, 7), near(a + 2.6, 10)]; this.lit.slice(-2).forEach((q, i) => { const p = this.rig.of(q); if (p.lit) p.lantern(S[i], 3.4); }); this.nightfall(2, 3, 30, { cls: 'dark', spots: S }); return 3.6; }

  // ======== 3 The Whole ========
  whole(dt) {
    this.unT -= dt; this.circleT -= dt; if (this.busy > 0 || this.c.fight.act || this.C.stunned(this.c)) return; if (this.circleT <= 0 && this.book.length > 2) { this.fullCircle(); return; } if (this.unT <= 0) { this.unmake(); return; } if (this.pat > 0) return;
    const L = ['clock', 'pair', 'hand', 'pair', 'stars', 'pair'], k = L[this.deckN++ % L.length]; this.hush(0.8); this.brain.gap = Math.max(this.brain.gap, 2.4); this.pat = 8.2; this.C.later(0.75, () => { if (this.on) this['w_' + k](); });
  }
  /** All twelve in turn, like a hand going round. Run behind it. */
  w_clock() { const p = this.c.pos.clone(), y = Math.atan2(this.aim.pos.x - p.x, this.aim.pos.z - p.z), k = this.C.rng() < 0.5 ? -1 : 1, s = ORDER.indexOf(this.c.cls); for (let i = 0; i < 14; i++) this.C.later(i * 0.2, () => this.slice(p, y + k * (i - 3) / 12 * TAU, TAU / 24, this.arena.radius * 1.2, 1.1, 21, ORDER[(s + i) % 12])); this.busy = 3.2; this.tell('clock', 'Twelve strokes, once round. Get behind the hand!', this.c.cls); }
  /** Two parts leave the ring and do what they are known for, one after the other. */
  w_pair() { const P = [['fire', 'fairy'], ['ice', 'earth'], ['electric', 'magic'], ['leaf', 'poison'], ['water', 'light'], ['earth', 'fairy'], ['magic', 'poison'], ['dark', 'ice']][(this.pairN = (this.pairN ?? this.C.rng() * 8 | 0) + 1) % 8]; let t = 0; for (const [i, q] of P.entries()) this.C.later(i * 1.9, () => { if (!this.on) return; const p = this.rig.of(q), y = Math.atan2(this.aim.pos.x - this.c.pos.x, this.aim.pos.z - this.c.pos.z) + (i ? 0.7 : -0.7); p.sortie(y, () => { t = this['s_' + q](p); return t; }); this.C.number(p, SIGN[q][0], 'word'); this.tell('s_' + q, SIGN[q][1], q); }); this.pat += 1.5; }
  /** The empty ring opens under you and gently, very strongly, pulls. */
  w_hand() {
    const C = this.C, q = this.lead(0.3), r = 6.5, life = 2.1, mark = this.rig.eye(r, '#fff4dc'), z = C.zone('wild', { shape: 'circle', x: q.x, z: q.z, y: q.y, radius: 3.1, left: life }); this.g.fx?.telegraph?.('circle', { pos: q, radius: 3, time: life, cls: 'light', hard: true }); this.tell('hand', 'The empty ring opens under you. Run out of it before it closes!', 'light'); C.sound('charge_ring', { pos: q }); let t = 0;
    this.props.push({ stop: () => { z.dead = true; mark.stop(); }, update: (dt) => { if (!this.on) return false; t += dt; mark.set(q.x, q.z, smooth(0, 0.3, t), 0, 1 - 0.55 * clamp(t / life)); for (const b of C.foes(this.c, 300, (this.near ||= []))) { const d = flat(b.pos, q); if (d < r + 1 && d > 0.6) { b.fight.push.x += (q.x - b.pos.x) / d * 15 * dt; b.fight.push.z += (q.z - b.pos.z) / d * 15 * dt; } } if (t < life) return true; const A = this.hand('light'); this.g.fx?.shockwave?.(q, { cls: 'light', radius: 6 }); C.sound('slam', { pos: q }); C.shake(0.45, 0.4); for (const b of C.foes(this.c, 300, [])) if (flat(b.pos, q) < 3.1 + (b.radius || 0.5) * 0.5 && !C.hop(b)) C.strike(A, b, { power: 27, kb: 10, at: q }); return false; } }); this.busy = 1.5;
  }
  /** Before the First Day: small new stars fall where you stand. */
  w_stars() { this.tell('stars', 'New stars are falling where you stand. Keep walking!', 'magic'); for (let i = 0; i < 18; i++) this.C.later(i * 0.27, () => { if (this.on) this.strike(i % 3 === 1 ? this.lead(0.6, 4) : i % 3 ? this.spot(0.8) : this.lead(0.55, 0.4), 2, 1.1, 18, { cls: ORDER[i % 12] }); }); this.busy = 2; }

  /** Unmake: a line with nothing in it. It follows you, stops, and then it is there. What it touches loses one stage for a while. */
  unmake() {
    this.unT = 25; this.busy = 3.4; this.pat = Math.max(this.pat, 3.6); const C = this.C, c = this.c, line = this.rig.line(), from = new THREE.Vector3(), dir = new THREE.Vector3(0, 0, 1); this.hush(2.2); this.brain.gap = Math.max(this.brain.gap, 3); C.number(c, 'Unmake', 'word'); C.sound('boss_charge', c); C.play(c, 'cast', { time: 2.4 }); this.tell('unmake', 'A line with nothing in it. When it stops moving, step off it!', 'dark'); let t = 0, yaw = null, z = null, hit = false; const len = this.arena.radius * 1.6, w = 1.15;
    this.props.push({ stop: () => { line.stop(); if (z) z.dead = true; }, update: (dt) => {
      if (!this.on) return false; t += dt; const m = this.aim, y = Math.atan2(m.pos.x - c.pos.x, m.pos.z - c.pos.z); this.C.turnYaw(c, y, dt * 2); if (yaw === null) yaw = y; if (t < 1.35) yaw += clamp(angDiff(yaw, y), -dt * 2.6, dt * 2.6); else if (!z) { z = C.zone('wild', { shape: 'line', x: c.pos.x, z: c.pos.z, y: c.pos.y, yaw, length: len, radius: w, left: 0.72, hard: true }); this.g.fx?.telegraph?.('line', { pos: c.pos, yaw, length: len, radius: w, time: 0.7, cls: 'dark', hard: true }); C.sound('warn_hard', c); }
      C.chest(c, from); dir.set(Math.sin(yaw), 0, Math.cos(yaw)); const on = t > 2.05; line.set(from, c.pos.y, dir, len, on ? w * 2 * smooth(2.65, 2.3, t) : 0.12 + 0.1 * t, on); if (on && !hit) { hit = true; C.sound('beam_wheel', c); C.sound('night_fall', c); C.shake(0.45, 0.4); C.hitstop(0.05); const A = this.hand('dark'); for (const b of C.foes(c, 300, [])) { const dx = b.pos.x - c.pos.x, dz = b.pos.z - c.pos.z, f = dx * dir.x + dz * dir.z; if (f > 0 && f < len && Math.abs(dx * dir.z - dz * dir.x) < w + (b.radius || 0.5) * 0.6) { A.K = { ...A.K }; if (C.hit(c, b, { power: 19, cls: null, kind: 'beam', hard: true, heavy: true, kb: 4, at: c.pos, name: 'Unmake' }) > 0) this.undo(b); } } } return t < 2.7;
    } });
  }
  /** One stage gone, for nine seconds or until you run through your own light. */
  undo(b) {
    if (!this.C.alive(b)) return; this.cut?.end?.(true); const C = this.C, T = b.fight, g = this.g, cls = C.clsOf(b), stage = b.form || b.stage || 3, L = this.arena, side = Math.atan2(b.pos.x - this.c.pos.x, b.pos.z - this.c.pos.z) + (C.rng() < 0.5 ? 1.35 : -1.35), q = new THREE.Vector3(b.pos.x + Math.sin(side) * 8.5, 0, b.pos.z + Math.cos(side) * 8.5), e = flat(q, L.pos), time = 9; if (e > L.radius - 3) { q.x = L.pos.x + (q.x - L.pos.x) * (L.radius - 3) / e; q.z = L.pos.z + (q.z - L.pos.z) * (L.radius - 3) / e; } this.ground(q); q.y += 0.9;
    T.dim = DOWN[stage] || 0.78; const small = b.root?.scale && b !== g.player ? 0.86 : 1; if (small < 1) b.root.scale.setScalar(small); C.number(b, 'One stage less', 'stagger'); C.sound('transform_end', b); g.fx?.ghost?.(b, { cls, time: 0.8 }); g.fx?.burst?.(C.chest(b, W), { cls, size: 2.4, power: 1.2 }); g.bus.emit('unmake', { actor: b, on: true, time }); this.tell('undo', 'One stage less. Run through your own light to take it back, or change rings.', cls, 'warn');
    const vis = C.flyLook({ pos: q, dir: new THREE.Vector3(0, 1, 0), speed: 0, cls }, { size: 1.5, look: 'orb' }), ring = g.fx?.decal?.(q, { cls, radius: 1.9, time, kind: 'safe' }); const X = { t: 0, end: (got) => { if (X.done) return; X.done = true; T.dim = 1; if (small < 1 && b.root) b.root.scale.setScalar(1); vis?.stop?.(got); if (typeof ring === 'function') ring(0.2); g.bus.emit('unmake', { actor: b, on: false }); if (this.cut === X) this.cut = null; if (got && C.alive(b)) { C.number(b, 'Whole again', 'perfect'); C.sound('charge_full', b); b.energy = Math.min(b.maxEnergy ?? 100, (b.energy ?? 0) + 25); g.fx?.shockwave?.(b.pos, { cls, radius: 5 }); } } };
    X.stop = () => X.end(false); X.update = (dt) => { X.t += dt; if (X.done || !this.on || !C.alive(b) || (b !== this.aim && b !== g.rings?.companion)) return false; if (flat(b.pos, q) < 1.6 + (b.radius || 0.5) * 0.7) { X.end(true); return false; } return X.t < time; }; this.cut = X; this.props.push(X);
  }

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

  // ======== the end: no killing blow ========
  sink() {
    if (!this.on) return; const c = this.c, C = this.C, g = this.g, R = g.rings; this.cut?.end?.(true); this.setState('sink'); this.t = 1e9; c.fight.immune = true; c.invulnerable = true; c.hp = 1; this.focus = null; this.brain.relax(); this.brain.asleep = true; c.stop?.(); this.sweep(); if (c.fight.act) C.endAction(c.fight.act); c.fight.stagT = 0; C.clearStatus(c); this.info.hp = 0; g.bus.emit('boss:hp', { hp: 0, max: c.maxHp, stagger: 0 });
    g.audio?.music?.('silence'); C.hitstop(0.15); C.slow(0.2, 1.6); C.sound('boss_fall', c); g.fx?.flash?.('#fff8ea', 0.4, 0.8); C.play(c, 'stagger', { time: 1.6 }); const y = Math.atan2(this.aim.pos.x - c.pos.x, this.aim.pos.z - c.pos.z), h = c.height || 6, r = this.C.front(c) * 0.8 + h * 0.8 + 4.5, at = c.pos.clone(), out = this.C.ext(c, Math.sin(y), Math.cos(y)) + 2.8; this.ends = { t: 0, y, state: 0, spot: this.ground(new THREE.Vector3(at.x + Math.sin(y) * out, 0, at.z + Math.cos(y) * out)) }; const E0 = this.ends.spot; this.rig.rest(E0, y);
    C.camera(6.2, (k, p, l) => { const e = smooth(0, 1, k), a = y + 1.55 - e * 1.2; p.set(at.x + Math.sin(a) * r * (1.05 - e * 0.15), at.y + 1 + h * (0.5 - e * 0.28), at.z + Math.cos(a) * r * (1.05 - e * 0.15)); l.set(at.x + (E0.x - at.x) * e, at.y + h * 0.5 * (1 - e) + 2 * e, at.z + (E0.z - at.z) * e); }, { lock: true, in: 0.6, out: 0.9 }); if (R?.form) R.endForm?.(); g.bus.emit('aeonyx:sink', { creature: c, pos: this.ends.spot });
  }
  ending(dt) {
    const E = this.ends, c = this.c, g = this.g, C = this.C, p = g.player; E.t += dt; if (E.state === 0 && E.t > 1.7) { E.state = 1; C.play(c, 'faint'); this.rig.forms.go('circle', 5); C.shake(0.4, 0.8); g.fx?.shockwave?.(c.pos, { cls: 'light', radius: 14, soft: true }); if (p.mode === 'creature' && typeof g.rings?.unwear === 'function') Promise.resolve(g.rings.unwear({ quick: true })).catch(() => {}); }
    if (E.state === 1 && E.t > 5.6) { E.state = 2; C.play(c, 'sleep', { loop: true }); g.ui?.toast?.('It is quiet. The empty middle is open. It is exactly big enough for a hand.', { kind: 'lore', id: c.id }); }
    if (E.state === 2) { const me = this.aim, d = flat(me.pos, E.spot), near = d < 2.9 + (me.radius || 0.4) && !C.cine?.lock; if (near !== E.near) { E.near = near; g.ui?.prompt?.(near ? 'Reach out' : ''); } if (near && g.ui?.prompt) g.ui.prompt('Reach out'); const I = g.input; if (near && I?.enabled !== false && (I.hit?.('interact') || I.hit?.('attack'))) this.reach(); else if (E.t > 22 && !E.hint) { E.hint = true; g.ui?.toast?.('Walk to the open ring and hold out your hand.', { kind: 'lore', id: c.id }); } }
    if (E.state === 3) { const q = this.aim, d = flat(E.from, E.spot), k = smooth(0, 0.9, E.t - E.done + 3.6) * Math.max(0, 1 - 0.72 / (d || 1)); q.pos.x = E.from.x + (E.spot.x - E.from.x) * k; q.pos.z = E.from.z + (E.spot.z - E.from.z) * k; if (E.t > E.done) this.end(true); } // one step closer, so that the hand is in the ring
  }
  /** The last input of the game. */
  reach() {
    const E = this.ends, C = this.C, g = this.g, p = this.aim, s = E.spot, c = this.c; if (E.state !== 2) return; E.state = 3; E.done = E.t + 3.6; E.from = p.pos.clone(); g.ui?.prompt?.(''); const y = Math.atan2(s.x - p.pos.x, s.z - p.pos.z); p.yaw = y; if (p.heading !== undefined) p.heading = y; p.stop?.(); C.play(p, 'reach', { time: 4.8 }); C.sound('whisper', { pos: s }, 0.6);
    C.later(1.35, () => { this.rig.touch(); C.sound('knock', { pos: s }); C.sound('ring_get', { pos: s }, 0.8); g.fx?.light?.(V.copy(s).setY(s.y + 1.4), '#fff2d8', 1.2, 2.4); g.fx?.shockwave?.(s, { cls: 'light', radius: 10, soft: true }); }); const a = p.pos.clone().lerp(s, 0.4);
    C.camera(4.8, (k, q, l) => { const e = smooth(0, 1, k), b = y + 1.15 - e * 0.25; q.set(a.x - Math.sin(b) * (2.6 + e * 1.6), a.y + 1.5 + e * 0.5, a.z - Math.cos(b) * (2.6 + e * 1.6)); l.set((a.x + s.x) / 2, a.y + 1.35, (a.z + s.z) / 2); }, { lock: true, in: 0.7, out: 0.9 }); g.bus.emit('aeonyx:reach', { creature: c, pos: s.clone() });
  }
  beaten() { this.sink(); }
  lost() { if (this.ends) return; this.cut?.end?.(true); super.lost(); this.dome?.(); this.dome = null; this.info.shell = null; }
  end(won) {
    if (this.off) return; const c = this.c; this.cut?.end?.(false); this.restore(); if (won) { c.hold = true; c.boss = true; c.invulnerable = true; this.brain.relax?.(); c.hp = c.maxHp; this.g.player.lockTarget = null; } else c.invulnerable = false; super.end(won);
  }
  restore() { const c = this.c, d = c.data || {}; c.cls = d.cls || 'light'; delete c.cls2; this.brain.asleep = false; for (const p of this.parts) if (p.fight && this.C.extra.has(p)) this.C.removeFighter(p); this.dome?.(); this.dome = null; for (const f of this.offs) f?.(); this.offs.length = 0; }
  dispose() {
    this.cut?.end?.(false); this.restore(); super.dispose(); this.g.ui?.prompt?.(''); if (this.ends?.state !== 3) { this.rig.dispose(); return; } // the open ring and the sky stay for the words that follow; they go when the story moves on or you leave
    const R = this.rig, g = this.g, L = this.arena; let t = 0; this.quiet = 0; this.C.add({ boss: false, stop: () => R.dispose(), update: (dt) => { t += dt; R.update(dt); if (!R.leaving && (t > 900 || (t > 5 && (g.story?.flags?.act >= 4 || flat(g.player.pos, L.pos) > 80)))) { R.leaving = t; R.sink(); } return !R.leaving || t - R.leaving < 5; } });
  }
}
export { SIGN, WAVES, FLOOR, PLACE };
