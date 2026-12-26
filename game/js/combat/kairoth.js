// Kairoth, the Hour That Waits. Its shadow runs three seconds ahead: the shadow on the ground already does what the body will only do in three seconds. Watch the ground, not the body.
//   1 Its Shadow Goes First     every blow is struck by the shadow first and leaves a dark splash; the body strikes there when it has caught up. In front of it: quick small blows from the young side. Behind it: slow vast ones from the old side. You choose where you stand.
//                               An old eye near the tip of the wave opens now and then: what happens until it closes will not have been. Three seconds go back, for both of you: its wounds, your wounds, your strength.
//   2 You, a Moment Ago         your own strong blows step out of the amber once more, where you struck them, and strike at you. And the world stops for everyone but one of your three rings: four seconds in which only that one moves.
//   3 All the Rain at Once      the wave breaks and every drop that hung in the air falls. The shadow is only a second and a half ahead now.
//   the end                     at a last bit of life it stands still and waits. Who strikes now loses ten seconds. Who lets five seconds pass has won: it lets nobody win who hurries.
// combat.boss carries more here:  eye null | {k 0..1}   one null | {slot, k, on}   waits null | {left, of}.   Events: kairoth:eye, kairoth:back {secs}, kairoth:one {slot, on}, kairoth:waits {on}
// The clock is fx.late (js/combat/fx/time.js): it draws the shadow now and the body late. Without it (tests) the small Clock below keeps the same time.
import * as THREE from 'three';
import { clamp, angDiff } from '../util.js';
import { BossFight } from './boss.js';
import { Signs } from './signs.js';
import { Forms } from './forms.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), TAU = Math.PI * 2, flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
export const TIME = { ahead: 3, late: 1.5, back: 3, eye: 2.2, first: 3, run: 0.8, cap: 0.05, one: 4, call: 0.9, waits: 5, last: 0.05, fined: 0.14 };
const LINES = new Set(['beam', 'bolt', 'dash', 'charge', 'line']), MANY = new Set(['rain', 'volley', 'summon', 'trap', 'pool']), WIDE = new Set(['burst', 'wave']);
const NAME = { steps: 'Hand of the Clock', dart: 'Hand of the Clock', fan: 'Hand of the Clock', wave: 'It Has Already Hurt', hand: 'Hand of the Clock', ring: 'It Has Already Hurt', rain: 'All the Rain at Once' };

/** Keeps the time of the shadow and of the body when the effects do not. Same names as fx.late. */
export class Clock {
  constructor(lead, secs) { this.lead = lead; this.secs = secs; this.now = this.shown = this.age = 0; this.pos = lead.pos.clone(); this.yaw = lead.yaw; this.still = false; this.way = []; this.back = null; this.fast = 0.5; }
  hold(on = true) { this.still = !!on; return this; }
  let(time = 1) { this.secs = 0; this.fast = this.age / Math.max(0.1, time); return this; }
  rewind(secs, time) { secs = Math.min(secs, Math.max(0, this.shown - (this.way[0]?.t ?? 0))); this.back = { t: 0, T: time, secs, now: this.now, shown: this.shown }; }
  read(t, out, spot) { const L = this.way; let a = 0, b = L.length - 1; if (b < 0) return; while (b - a > 1) { const m = (a + b) >> 1; if (L[m].t <= t) a = m; else b = m; } const p = L[a], q = L[b], k = q.t > p.t ? clamp((t - p.t) / (q.t - p.t)) : 0; spot.set(p.x + (q.x - p.x) * k, p.y + (q.y - p.y) * k, p.z + (q.z - p.z) * k); out.yaw = p.yaw + angDiff(p.yaw, q.yaw) * k; }
  update(dt) {
    const b = this.back, l = this.lead; if (b) { b.t += dt; const k = Math.min(1, b.t / b.T); this.now = b.now - b.secs * k; this.shown = b.shown - b.secs * k; this.read(this.now, l, l.pos); if (k >= 1) { this.back = null; while (this.way.length > 1 && this.way[this.way.length - 1].t > this.now) this.way.pop(); } }
    else if (!this.still) { this.now += dt; const d = this.secs - this.age; this.age = Math.max(0, this.age + clamp(d, -dt * Math.max(0.5, this.fast), dt * 0.5)); this.shown = this.now - this.age; this.way.push({ t: this.now, x: l.pos.x, y: l.pos.y, z: l.pos.z, yaw: l.yaw }); if (this.way.length > 420) this.way.shift(); }
    this.read(this.shown, this, this.pos);
  }
  stop() {}
}

export class Boss extends BossFight {
  constructor(C, creature, opts) {
    super(C, creature, opts); this.arena.radius = clamp(this.arena.radius, 26, 34); this.act.K.kb = 5; this.cap = 0.45; this.lead_ = { pos: creature.pos.clone(), yaw: creature.yaw || 0 }; this.gap = TIME.ahead; this.queue = []; this.todo = []; this.track = []; this.book = []; this.offs = []; this.pat = 2; this.patN = 0; this.goT = 0; this.goal = creature.pos.clone(); this.dash = null; this.eye = null; this.rew = null; this.one = null; this.waits = null; this.hurried = 0; this.eyeT = 24; this.ghostT = this.oneT = this.rainT = 1e9; this.fell = false; this.trackT = 0; this.waters = 0; this.lit = [];
    let L = null; try { L = this.g.fx?.late?.(creature, this.gap, { lead: this.lead_ }) || null; } catch (e) { console.error('kairoth late: ' + (e?.stack || e)); } this.own = !L; this.L = L || new Clock(this.lead_, this.gap); this.forms = new Forms(null); this.forms.bind?.(creature.view); this.info.eye = this.info.one = this.info.waits = null; this.offs.push(C.g.bus.on('hit', (e) => this.note(e)));
  }
  makePhases() { return [{ name: 'Its Shadow Goes First', at: 1 }, { name: 'You, a Moment Ago', at: 0.68 }, { name: 'All the Rain at Once', at: 0.36 }]; }
  loom() { this.act.radius = this.C.girth(this.c); this.tip = this.C.front(this.c); }
  border() {} // the edge of the still water is drawn by its place
  tell(key, text, kind = 'warn', cls = 'light') { if (this.told.has(key)) return; this.told.add(key); this.g.ui?.toast?.(text, { kind, icon: cls }); this.g.bus.emit('boss:warn', { text, kind: key }); }
  hand(cls) { return { ...this.act, cls, hits: new Set() }; }
  get on() { return !this.off && this.state === 'fight'; }
  get still() { return !!this.g.settings?.v.reducedMotion; }
  get running() { return !!this.rew || !!this.L.back; }
  /** The shadow does this motion now, the body does it when it gets there. Its own motions first, else the nearest one every body has. */
  anim(name, other, time) { return this.C.play(this.c, this.c.view?.anim?.style?.acts?.[name] ? name : other, { time }); }

  // ======== the flow ========
  intro() { super.intro(); this.tell('shadow', 'Its shadow is already ahead. Watch the ground, not the body.', 'lore'); }
  roar(k = 1) { this.C.play(this.c, 'roar', { time: 1.6 }); this.C.sound('chimes', this.c); this.C.sound('whisper', this.c); if (this.state !== 'intro') { this.C.sound('boss_roar', this.c, 0.8); this.g.fx?.shockwave?.(this.c.pos, { cls: 'light', radius: 9 * k + this.act.radius }); this.C.shake(0.4 * k, 0.7); } }
  enter(i) {
    const c = this.c, B = this.brain; B.asleep = true; B.strings = []; this.hazT = this.finT = 1e9; c.fight.rage = 1; c.stop?.(); this.L.secs = this.gap = i === 2 ? TIME.late : TIME.ahead; this.pat = i ? 2.4 : 1.2; this.goT = 0;
    if (i === 1) { this.ghostT = 4; this.oneT = 13; this.eyeT = 24; } else if (i === 2) { this.ghostT = 9; this.oneT = 20; this.eyeT = 30; this.rainT = 1; }
  }
  /** It never becomes furious. It has time. */
  think(dt) {
    const T = this.c.fight, i = this.info.phase; if (this.waits) { this.wait(dt); return; } if (T.stagT > 0 && !this.one) { if (!this.fell) { this.fell = true; this.drop(); this.shut(); this.L.let(0.35); } return; } if (this.fell) { this.fell = false; this.L.secs = this.gap; this.pat = 1.6; this.lead_.pos.copy(this.c.pos); }
    if (this.running || this.eye || this.one) return; this.eyeT -= dt; this.ghostT -= dt; this.oneT -= dt; this.rainT -= dt; if (this.rainT <= 0) { this.rain(); return; } if (this.oneT <= 0) { this.stop(); return; } if (this.eyeT <= 0) { this.open(); return; } if (this.ghostT <= 0) this.ghosts();
    if ((this.pat -= dt) <= 0 && !this.dash) this.strikeNow(i);
  }
  update(dt) {
    super.update(dt); if (this.off) return; if (this.own) this.L.update(dt); const L = this.L, c = this.c, live = this.state === 'fight'; this.forms.update?.(dt); if (this.rew) this.running_(dt); else if (this.eye) this.look(dt); if (this.one) this.moves(dt);
    if (live && !this.running && !L.still && !this.fell) { this.steer(dt); for (let i = 0; i < this.todo.length; i++) if (L.now >= this.todo[i].t) { const f = this.todo[i].f; this.todo.splice(i--, 1); f(); if (this.off) return; } }
    if (!this.running) this.land(); if (live) this.remember(dt); if (this.gone) return; c.pos.copy(L.pos); c.yaw = L.yaw; if (c.heading !== undefined) c.heading = L.yaw; c.vel?.copy(this.pace || V.set(0, 0, 0));
  }

  // ======== the one who runs ahead ========
  /** The shadow walks round you and turns to you, slowly enough that you can choose a side. */
  steer(dt) {
    const l = this.lead_, m = this.aim, A = this.arena, R = this.act.radius, v = (this.pace ||= new THREE.Vector3()); let sp = 5.5; if (this.dash) { const d = this.dash; d.t += dt; const k = Math.min(1, d.t / d.T); v.set((d.x - l.pos.x), 0, (d.z - l.pos.z)).multiplyScalar(1 / Math.max(dt, d.T - d.t + dt)); l.pos.x += v.x * dt; l.pos.z += v.z * dt; if (k >= 1) this.dash = null; }
    else {
      if ((this.goT -= dt) <= 0) { this.goT = this.C.rnd(3.2, 4.8); const a = Math.atan2(l.pos.x - m.pos.x, l.pos.z - m.pos.z) + this.C.rnd(0.35, 1.2) * (this.C.rng() < 0.5 ? -1 : 1), r = R + this.C.rnd(3, 5.5); this.goal.set(m.pos.x + Math.sin(a) * r, 0, m.pos.z + Math.cos(a) * r); const d = flat(this.goal, A.pos), top = Math.max(4, A.radius - R - 2); if (d > top) { this.goal.x = A.pos.x + (this.goal.x - A.pos.x) * top / d; this.goal.z = A.pos.z + (this.goal.z - A.pos.z) * top / d; } }
      const dx = this.goal.x - l.pos.x, dz = this.goal.z - l.pos.z, d = hyp(dx, dz); sp = Math.min(sp, d * 2); if (d > 0.1) v.set(dx / d * sp, 0, dz / d * sp); else v.set(0, 0, 0); l.pos.x += v.x * dt; l.pos.z += v.z * dt; const e = angDiff(l.yaw, Math.atan2(m.pos.x - l.pos.x, m.pos.z - l.pos.z)); l.yaw += clamp(e, -1.35 * dt, 1.35 * dt);
    }
    l.pos.y = this.g.world.groundAt(l.pos.x, A.pos.y + 6, l.pos.z);
  }
  in(t, f) { this.todo.push({ t: this.L.now + t, f }); }
  /** The shadow strikes here, now. The body will. o {kind circle|lane|cone, x, z, r | len, width | angle (half), yaw, power, kb, name, big} */
  blow(o) { const q = { ...o, t: this.L.now, done: false, mark: null, z: null, y: this.g.world.groundAt(o.x, this.arena.pos.y + 6, o.z) }; this.queue.push(q); this.arm(q); this.C.sound('whisper', { pos: V.set(o.x, q.y, o.z) }, 0.35); }
  arm(q) {
    const C = this.C, left = Math.max(0.05, q.t - this.L.shown), pos = { x: q.x, y: q.y, z: q.z }; q.done = false; q.z_ = C.zone('wild', q.kind === 'circle' ? { shape: 'circle', x: q.x, z: q.z, y: q.y, radius: q.r, left } : q.kind === 'lane' ? { shape: 'line', x: q.x, z: q.z, y: q.y, yaw: q.yaw, length: q.len, radius: q.width / 2, left } : { shape: 'cone', x: q.x, z: q.z, y: q.y, yaw: q.yaw, radius: q.len, angle: q.angle * 2, left });
    if (this.L.mark) q.mark = this.L.mark(q.kind === 'cone' ? { kind: 'cone', x: q.x, z: q.z, r: q.len, len: q.len, angle: q.angle, yaw: q.yaw } : q, q.t); else this.g.fx?.telegraph?.(q.kind === 'circle' ? 'circle' : q.kind === 'lane' ? 'line' : 'cone', { pos, radius: q.kind === 'circle' ? q.r : q.kind === 'lane' ? q.width / 2 : q.len, yaw: q.yaw, length: q.len, angle: (q.angle || 0) * 2, time: left, cls: 'light' });
  }
  hits(q, b) { const dx = b.pos.x - q.x, dz = b.pos.z - q.z, d = hyp(dx, dz), r = (b.radius || 0.5) * 0.6; if (q.kind === 'circle') return d < q.r + r; if (q.kind === 'cone') return d < q.len + r && Math.abs(angDiff(q.yaw, Math.atan2(dx, dz))) < q.angle + r / Math.max(1, d); const s = Math.sin(q.yaw), k = Math.cos(q.yaw), f = dx * s + dz * k; return f > -r && f < q.len + r && Math.abs(dx * k - dz * s) < q.width / 2 + r; }
  /** What the shadow did comes true when the body gets there. */
  land() {
    const L = this.L, Q = this.queue, C = this.C; for (let i = Q.length - 1; i >= 0; i--) {
      const q = Q[i]; if (!q) return; /* a blow ended this part of the fight */ if (q.done) { if (q.t < L.shown - 4.5) Q.splice(i, 1); continue; } if (q.z_) q.z_.left = L.still ? 9 : Math.max(0.01, q.t - L.shown); if (L.shown < q.t) continue; q.done = true; q.z_.dead = true; if (!this.on) continue; const A = this.hand(this.c.cls), at = V.set(q.x, q.y, q.z); A.move = { ...this.act.move, name: q.name || 'Arena' }; C.sound(q.big ? 'slam' : 'impact_light', { pos: at.clone() }, q.big ? 1 : 0.55); if (q.big) C.shake(0.3, 0.3);
      if (this.own || q.big) { if (q.kind === 'circle') this.g.fx?.shockwave?.(at, { cls: 'light', radius: q.r, wall: false }); else for (let d = 3; d < q.len; d += 4) this.g.fx?.burst?.(this.ground(V.set(q.x + Math.sin(q.yaw) * d, 0, q.z + Math.cos(q.yaw) * d)), { cls: 'light', size: 1.4, power: 0.6 }); }
      for (const b of C.foes(this.c, 200, (this.near ||= []))) if (this.hits(q, b) && !C.hop(b)) C.strike(A, b, { power: q.power, kb: q.kb ?? 5, at: q });
    }
  }
  drop() { for (const q of this.queue) { q.mark?.off?.(); if (q.z_) q.z_.dead = true; } this.queue.length = 0; this.todo.length = 0; this.dash = null; }

  // ---- the young side: quick and small. The old side: slow and vast. ----
  strikeNow(i) {
    const l = this.lead_, m = this.aim, to = Math.atan2(m.pos.x - l.pos.x, m.pos.z - l.pos.z), young = Math.abs(angDiff(l.yaw, to)) < 1.75, L = young ? ['steps', 'fan', 'dart'] : ['wave', 'ring', 'hand'], n = this.patN++; this.pat = (young ? 2.5 : 3.3) - i * 0.3; this[(young ? 'y_' : 'o_') + L[n % 3]](to, i);
    if (young) this.tell('young', 'The young side is quick. Small blows, one after the other.', 'lore'); else this.tell('old', 'The old side is slow, and vast. After it there is time.', 'lore');
  }
  from(d, y) { const p = this.lead_.pos; return { x: p.x + Math.sin(y) * d, z: p.z + Math.cos(y) * d }; }
  y_steps(to, i) { const R = this.act.radius, n = 3 + (i > 1 ? 1 : 0); this.anim('steps', 'slash', 1); for (let k = 0; k < n; k++) this.in(0.15 + k * 0.32, () => this.blow({ kind: 'circle', ...this.from(R + 1.6 + k * 2.4, to + (k % 2 ? 0.16 : -0.16)), r: 2.3, power: 11, name: NAME.steps })); }
  y_fan(to, i) { const len = this.act.radius + 7, s = this.C.rng() < 0.5 ? -1 : 1; this.anim('fan', 'slash', 1.1); for (let k = 0; k < 2 + (i > 1 ? 1 : 0); k++) this.in(0.2 + k * 0.55, () => this.blow({ kind: 'cone', ...this.from(0, 0), len, angle: 0.52, yaw: to + s * (k % 2 ? -0.5 : 0.5), power: 13, name: NAME.fan })); }
  y_dart(to) { const m = this.aim, l = this.lead_, L = this.arena, len = clamp(flat(m.pos, l.pos) + 4, 7, 17), e = { x: l.pos.x + Math.sin(to) * len, z: l.pos.z + Math.cos(to) * len }, d = flat(e, L.pos), top = L.radius - 3; if (d > top) { e.x = L.pos.x + (e.x - L.pos.x) * top / d; e.z = L.pos.z + (e.z - L.pos.z) * top / d; } this.anim('dart', 'charge', 0.9); this.in(0.3, () => { const y = Math.atan2(e.x - l.pos.x, e.z - l.pos.z), n = flat(e, l.pos); if (n < 2) return; this.blow({ kind: 'lane', x: l.pos.x, z: l.pos.z, len: n + 1, width: 3, yaw: y, power: 16, kb: 7, name: NAME.dart }); this.dash = { t: 0, T: 0.4, x: e.x, z: e.z }; }); }
  o_wave(to, i) { this.anim('wave', 'tail', 1.8); this.in(0.7, () => this.blow({ kind: 'cone', ...this.from(0, 0), len: this.act.radius + 15, angle: 0.6, yaw: to, power: 25, kb: 9, big: true, name: NAME.wave })); if (i) this.in(1.7, () => { const m = this.aim, l = this.lead_.pos; this.blow({ kind: 'lane', x: l.x, z: l.z, len: 24, width: 4, yaw: Math.atan2(m.pos.x - l.x, m.pos.z - l.z), power: 19, big: true, name: NAME.wave }); }); }
  o_ring(to, i) { const R = this.act.radius; this.anim('ring', 'slam', 1.7); this.in(0.6, () => this.blow({ kind: 'circle', ...this.from(0, 0), r: R + 5.5, power: 23, kb: 10, big: true, name: NAME.ring })); if (i) this.in(1.5, () => this.blow({ kind: 'circle', ...this.from(R + 7, to), r: 4.4, power: 19, big: true, name: NAME.ring })); }
  o_hand(to) { const s = this.C.rng() < 0.5 ? -1 : 1, len = this.act.radius + 13; this.anim('hand', 'special', 2.6); for (let k = 0; k < 10; k++) this.in(0.4 + k * 0.2, () => this.blow({ kind: 'cone', ...this.from(0, 0), len, angle: TAU / 24, yaw: to + s * (k - 2) / 12 * TAU, power: 18, name: NAME.hand })); this.tell('hand', 'Its shadow sweeps round once. Get behind the hand.', 'lore'); this.pat += 1; }
  /** Every drop that never finished falling finishes now. */
  rain() { this.rainT = 27; this.pat = 6; this.anim('rain', 'cast', 2.4); this.C.number(this.c, NAME.rain, 'word'); this.tell('rain', 'Every drop that hung in the air falls now. Keep walking!'); for (let i = 0; i < 20; i++) this.in(0.4 + i * 0.22, () => { const p = i % 3 === 2 ? this.spot(0.85) : this.lead(this.gap * (i % 3 ? 0.75 : 0.4), i % 3 ? 3 : 1.2); this.blow({ kind: 'circle', x: p.x, z: p.z, r: 2.1, power: 15, name: NAME.rain }); }); }

  // ======== three seconds go back ========
  remember(dt) { if ((this.trackT -= dt) > 0 || this.running) return; this.trackT = 0.1; const b = this.C.team.body, T = this.track, h = T.length > 130 ? T.shift() : { at: 0, hp: 0, uid: null, mhp: 0, en: 0, x: 0, z: 0 }; h.at = this.time; h.hp = this.c.hp; h.uid = b?.uid ?? b?.ring?.uid ?? null; h.mhp = b?.hp || 0; h.en = b?.energy || 0; h.x = this.aim.pos.x; h.z = this.aim.pos.z; T.push(h); }
  ago(secs) { const T = this.track; for (let i = T.length - 1; i >= 0; i--) if (T[i].at <= this.time - secs) return T[i]; return T[0] || null; }
  /** The old eye opens: a clear sign, and time to think. */
  open() { const first = !this.told.has('eye'); this.eye = { t: 0, T: first ? TIME.first : TIME.eye }; this.info.eye = { k: 0 }; this.anim('eye', 'special', this.eye.T); this.C.sound('chimes', this.c); this.C.sound('boss_charge', this.c, 0.5); this.C.number(this.c, 'The old eye opens', 'word'); this.g.fx?.eyes?.(this.c, true); this.g.bus.emit('kairoth:eye', { on: true }); this.tell('eye', 'The old eye is open. What you do now will not have been: save your strong blows, and do not fear its own.', 'lore'); }
  look(dt) { const e = this.eye; e.t += dt; this.info.eye.k = clamp(e.t / e.T); if (e.t < e.T || !this.on) return; this.eye = null; this.goBack(TIME.back); }
  shut() { if (this.eye) { this.eye = null; } this.info.eye = null; this.g.fx?.eyes?.(this.c, false); }
  goBack(secs, fined = 0) {
    const h = this.ago(secs), b = this.aim, C = this.C, c = this.c; this.shut(); this.todo.length = 0; this.dash = null; this.rew = { t: 0, T: this.still ? 0.35 : TIME.run, h, b, x: b.pos.x, z: b.pos.z, fined }; if (b.fight) { if (b.fight.act) C.endAction(b.fight.act); b.fight.called = true; } c.fight.immune = true; for (const q of this.queue) if (q.z_) q.z_.dead = true; this.L.hold(false); this.L.rewind(Math.min(3, secs), this.rew.T); C.sound('gate_open', c); C.sound('whisper', b); this.g.bus.emit('kairoth:back', { secs }); this.eyeT = this.info.phase ? 34 : 29;
  }
  running_(dt) {
    const R = this.rew, C = this.C, c = this.c, b = R.b, h = R.h; R.t += dt; const k = clamp(R.t / R.T), e = k * k * (3 - 2 * k); if (h && b === this.aim && C.alive(b)) { b.pos.x = R.x + (h.x - R.x) * e; b.pos.z = R.z + (h.z - R.z) * e; b.pos.y = Math.max(b.pos.y, this.g.world.groundAt(b.pos.x, b.pos.y + 1, b.pos.z)); if (b !== this.g.player) this.g.player.pos.copy(b.pos); } if (k < 1 || this.L.back) return;
    this.rew = null; c.fight.immune = this.state !== 'fight'; if (b.fight) { b.fight.called = false; b.fight.iT = Math.max(b.fight.iT || 0, 0.8); } if (h) { const top = c.maxHp * this.phases[this.info.phase].at, was = c.hp; c.hp = Math.round(Math.min(top, R.fined || Math.min(Math.max(c.hp, h.hp), c.hp + c.maxHp * TIME.cap))); if (c.hp !== was) this.changed = true; const n = C.team.body; if (n && C.alive(n) && (n.uid ?? n.ring?.uid ?? null) === h.uid) { if (h.mhp > n.hp) { C.number(n, '+' + Math.round(h.mhp - n.hp), 'heal'); n.hp = Math.min(n.maxHp, h.mhp); } n.energy = Math.max(n.energy, Math.min(n.maxEnergy, h.en)); } }
    const L = this.L; for (let i = this.queue.length - 1; i >= 0; i--) { const q = this.queue[i]; if (q.t > L.now) { q.mark?.off?.(); this.queue.splice(i, 1); } else if (q.t > L.shown + 0.25) { if (q.done || !q.mark) { q.mark?.off?.(); this.arm(q); } else { const z = q.z_; z.dead = false; if (!C.danger.includes(z)) C.danger.push(z); } } else q.done = true; }
    this.track.length = 0; this.pat = Math.max(this.pat, 1.2); C.number(c, R.fined ? 'Ten seconds back' : 'Three seconds back', 'word'); C.sound('knock', c); this.tell('back', 'Three seconds have not been. Its wounds are gone, and so are yours. The same blows come once more: now you know them.', 'lore');
  }

  // ======== 2 You, a Moment Ago ========
  /** Strong blows of yours, with the place where you struck them. */
  note(e) { if (!this.on || e.tick || e.blocked || e.basic || !(e.amount > 0) || !e.name || e.from?.team !== 'player' || e.target !== this.c || /^Gift/.test(e.name)) return; const B = this.book, f = e.from, old = B.find((q) => q.name === e.name), q = old || { name: e.name, cls: e.cls, kind: e.kind, id: f.id, size: f.size, x: 0, z: 0, at: 0 }; q.x = f.pos.x; q.z = f.pos.z; q.at = this.time; if (!old) { B.push(q); if (B.length > 6) B.splice(B.reduce((a, x, i) => (x.at < B[a].at ? i : a), 0), 1); } }
  ghosts() {
    const B = this.book.filter((q) => this.time - q.at > 1.5).sort((a, b) => a.at - b.at), n = Math.min(B.length, this.info.phase > 1 || (this.gh = (this.gh || 0) + 1) > 2 ? 2 : 1); this.ghostT = 11; if (!n) { this.ghostT = 4; return; } this.anim('call', 'cast', 1.4); this.C.number(this.c, 'You, a moment ago', 'word'); this.tell('ghost', 'Your own blows step out of the amber once more, from where you struck them.', 'lore');
    for (let i = 0; i < n; i++) { const q = B[i]; q.at = this.time; this.C.later(0.3 + i * 1.1, () => { if (this.on && !this.one) this.ghost(q); }); }
  }
  ghost(q) {
    const C = this.C, g = this.g, m = this.aim, p = new THREE.Vector3(q.x, 0, q.z); let d = flat(p, m.pos); if (d < 5) { const y = d > 0.5 ? Math.atan2(p.x - m.pos.x, p.z - m.pos.z) : C.rng() * TAU; p.x = m.pos.x + Math.sin(y) * 6; p.z = m.pos.z + Math.cos(y) * 6; } this.ground(p); const look = g.fx?.spirit?.(q.id, { pos: p, yaw: Math.atan2(m.pos.x - p.x, m.pos.z - p.z), cls: 'light', amber: true, time: 2.4, size: clamp(q.size || 2, 2, 7), tall: 6, cry: false }); g.fx?.burst?.(V.copy(p).setY(p.y + 1.4), { cls: 'light', size: 1.8, power: 0.8 }); C.sound('ring_select', { pos: p }); C.number({ pos: p, height: 2.6 }, 'You: ' + q.name, 'word');
    C.later(0.45, () => { if (!this.on || this.one) { look?.stop?.(); return; } const t = 1.05, a = this.lead(0.3), y = Math.atan2(a.x - p.x, a.z - p.z), pow = 17; look?.play?.(LINES.has(q.kind) ? 'cast' : 'slam'); if (LINES.has(q.kind)) this.wall(p, y, flat(a, p) + 8, 1.2, t, pow, q.cls); else if (MANY.has(q.kind)) for (let i = 0; i < 3; i++) this.strike(i ? this.ground(new THREE.Vector3(a.x + Math.sin(i * 3.1 + y) * 4.4, 0, a.z + Math.cos(i * 3.1 + y) * 4.4)) : a, 2.3, t, pow, { cls: q.cls }); else if (WIDE.has(q.kind)) this.band(p, 0, Math.min(9, flat(a, p) + 2.5), t, pow, q.cls); else this.strike(a, 3, t, pow, { cls: q.cls }); C.later(1.6, () => look?.stop?.()); });
  }

  // ======== everyone but one ========
  /** The world stops for all but one of your rings. It shines; if another one is out, it comes by itself. */
  stop() {
    const M = this.C.team, V3 = M.view(), out = V3.findIndex((q) => q.out), can = [0, 1, 2].filter((i) => i !== out && V3[i].can); this.oneN = (this.oneN || 0) + 1; const slot = this.oneN > 1 && can.length ? can[(this.C.rng() * can.length) | 0] : out < 0 ? 0 : out; this.oneT = 36; this.one = { t: 0, slot, on: false, swapped: false }; this.info.one = { slot, k: 0, on: false }; this.anim('still', 'roar', 1.6); this.C.sound('charge_full', this.c); this.C.sound('chimes', this.c); this.C.number(this.aim, 'Everyone but one', 'word'); this.g.bus.emit('kairoth:one', { slot, on: false }); this.tell('one', `The world is about to stop for everyone but one: ${V3[slot]?.name || 'the one that shines'}.`, 'lore'); const to = Math.atan2(this.aim.pos.x - this.lead_.pos.x, this.aim.pos.z - this.lead_.pos.z); this.o_ring(to, 1); this.in(1, () => this.y_steps(to, 1)); this.pat = 3;
  }
  moves(dt) {
    const o = this.one, C = this.C, M = C.team, T = this.c.fight; if (!this.on || this.waits) { this.go(); return; } o.t += dt; if (!o.swapped && o.t > TIME.call) { o.swapped = true; const v = M.view()[o.slot]; if (v && !v.out && v.can && !M.working) M.swap(o.slot, { taken: true }); }
    if (!o.on && o.t > 1.6) { o.on = true; this.info.one.on = true; this.L.hold(true); T.stagT = T.stagLen = TIME.one; T.bare = 0.85; C.slow(0.4, 0.3); C.sound('night_fall', this.c, 0.6); this.g.fx?.flash?.('#ffdca0', 0.3, 0.5); this.g.fx?.outside?.(true, { time: 0.5 }); for (const x of C.things) if (x.team === 'wild') x.dead = true; this.g.bus.emit('kairoth:one', { slot: o.slot, on: true }); C.number(this.aim, 'Now', 'perfect'); }
    if (o.on) { this.info.one.k = clamp((o.t - 1.6) / TIME.one); if (o.t > 1.6 + TIME.one) { this.tell('oneEnd', 'The hour goes on. What hung over you falls now!'); this.go(); } } else this.info.one.k = 0;
  }
  go() { if (!this.one) return; const was = this.one.on; this.one = this.info.one = null; if (was) { this.L.hold(false); this.c.fight.stagT = 0; this.c.fight.bare = 1; this.g.fx?.outside?.(false, { time: 0.6 }); this.C.sound('gate_open', this.c, 0.6); } this.pat = Math.max(this.pat, 2); this.g.bus.emit('kairoth:one', { slot: -1, on: false }); }

  // ======== 3 the wave breaks ========
  change(i) {
    const c = this.c, C = this.C, h = C.tall(c), me = this.aim, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z), r = C.front(c) + h * 0.9 + 4; this.shut(); this.go(); this.drop(); this.t = i === 2 ? 5.2 : 3.6; C.hitstop(0.14); C.slow(0.25, 0.7); this.L.hold(false); this.L.let(0.6);
    C.camera(this.t - 0.2, (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 - 0.8 + e * 0.8; p.set(c.pos.x + Math.sin(y) * r, C.foot(c) + h * (0.35 + e * 0.2), c.pos.z + Math.cos(y) * r); l.set(c.pos.x, C.foot(c) + h * (0.6 - (i === 2 ? e * 0.15 : 0)), c.pos.z); }, { lock: true, clear: true, in: 0.4, out: 0.7 });
    C.later(i === 2 ? 1.9 : 1, () => { if (this.off) return; this.anim(i === 2 ? 'break' : 'call', 'roar', 1.8); C.sound(i === 2 ? 'wave_far' : 'chimes', c); this.roar(1.2); if (i === 2) { this.forms.go?.('risen', 1.6); C.shake(0.7, 1); this.g.fx?.flash?.('#ffd9a0', 0.4, 0.7); this.g.fx?.cast?.('burst', 'water', { actor: c, target: me, dir: this.act.dir, radius: 14, power: 40, combat: true }); } for (const f of C.fighters) { if (f.team !== 'player') continue; const d = Math.max(1, flat(f.pos, c.pos)); if (C.room(f, c) < 10) { f.fight.push.x += (f.pos.x - c.pos.x) / d * 14; f.fight.push.z += (f.pos.z - c.pos.z) / d * 14; } f.energy = Math.min(f.maxEnergy, f.energy + 35); C.heal(f, f.maxHp * 0.25); } });
    if (i === 1) this.tell('two', 'You, a moment ago: it has kept your own blows.', 'lore'); else this.tell('three', 'The wave breaks. Its shadow is only a second and a half ahead now.', 'lore');
  }

  // ======== the end: who waits has won ========
  take(n, from, o) {
    if (!this.on || this.running) return 0; const c = this.c, w = this.waits; if (w) { if (w.t < 0.9 || o?.tick || !(n > 0)) return 0; this.hurry(); return 0; } const low = c.maxHp * TIME.last; if (this.info.phase === 2 && c.hp - n <= low) { const real = Math.max(0, c.hp - Math.round(low)); this.C.later(0, () => { if (this.on && !this.waits) this.quiet_(); }); return real; } return super.take(n, from);
  }
  quiet_() {
    const c = this.c, C = this.C; this.shut(); this.go(); this.drop(); this.C.clearStatus(c); c.fight.stagT = 0; c.fight.stag = 0; this.fell = false; this.waits = { t: 0, n: 0 }; this.info.waits = { left: TIME.waits, of: TIME.waits }; for (const x of C.things) x.dead = true; for (const f of C.fighters) if (f.team === 'player') f.fight.dotT = 0; this.L.let(0.5); this.anim('wait', 'call', TIME.waits + 1); C.sound('chimes', c); C.slow(0.35, 0.5); this.g.fx?.outside?.(true, { time: 0.8 }); this.g.bus.emit('kairoth:waits', { on: true }); this.g.ui?.toast?.(this.hurried ? 'It stands still again, and waits. It has time.' : 'It stands still and looks at you. It has time. Have you?', { kind: 'lore', id: c.id });
  }
  wait(dt) { const w = this.waits, C = this.C; w.t += dt; this.info.waits.left = Math.max(0, TIME.waits - w.t); const n = Math.floor(w.t); if (n > w.n) { w.n = n; C.sound('knock', this.c, 0.7); this.g.fx?.shockwave?.(this.c.pos, { cls: 'light', radius: 4 + n * 2.5, wall: false, power: 0.4 }); } if (w.t >= TIME.waits) { this.over(); this.beaten(this.aim); } }
  over() { this.waits = this.info.waits = null; this.g.fx?.outside?.(false, { time: 0.6 }); this.g.bus.emit('kairoth:waits', { on: false }); }
  /** Whoever strikes while it waits is thrown back ten seconds. */
  hurry() { this.hurried++; this.over(); this.g.ui?.toast?.(this.hurried > 1 ? 'Ten seconds again. When it stands still, let it be still.' : 'You were in a hurry. Ten seconds are gone. It lets nobody win who hurries.', { kind: 'lore', id: this.c.id }); this.L.secs = this.gap; this.goBack(10, Math.round(this.c.maxHp * TIME.fined)); this.rainT = Math.min(this.rainT, 6); }

  // ======== over ========
  free() { if (this.gone) return; this.gone = true; this.L.stop?.(); }
  beaten(by) { this.drop(); this.shut(); this.go(); this.L.hold(false); this.L.let(0.25); this.C.later(0.7, () => this.free()); super.beaten(by); }
  lost() { this.drop(); this.shut(); this.go(); super.lost(); }
  end(won) { if (this.off) return; this.restore(); super.end(won); }
  restore() { const b = this.rew?.b; if (b?.fight) b.fight.called = false; this.rew = null; this.drop(); this.brain.asleep = false; for (const f of this.offs) f?.(); this.offs.length = 0; this.g.fx?.outside?.(false, { time: 0.4 }); this.g.fx?.eyes?.(this.c, false); }
  dispose() { this.restore(); this.free(); this.forms.dispose?.(); super.dispose(); }
}
for (const k of Object.keys(Signs)) if (!Object.hasOwn(Boss.prototype, k)) Object.defineProperty(Boss.prototype, k, { value: Signs[k], writable: true, configurable: true });
