// Who steers a fighter. A controller is anything with update(dt) that sits in actor.fight.hands (people) or actor.fight.brain (ai.js).
//   Hands     turns wishes (a Pad) into fighting: buffering, combos, cancels, charging, aiming. The same class serves you and a player far away, and works in human form and as a creature.
//   LocalPad  reads game.input and the camera of this machine.   RemotePad  is filled by the network: pad.set({x, z, aim, pitch, hold:{attack:true}, tap:['dodge'], target}).
// Keys: attack = combo, hold = signature strike (or the great ring), in the air = drop, right after a dodge = quick strike. ability 1..4 = tap for speed, hold to make it bigger, let go in time for a perfect release. dodge cancels almost everything.
import * as THREE from 'three';
import { clamp, angDiff } from '../util.js';
import { TUNE, kindOf } from './moves.js';
import { heldOf } from './tricks.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), TAPS = ['attack', 'ability1', 'ability2', 'ability3', 'ability4', 'dodge', 'transform', 'swap1', 'swap2', 'swap3'], HOLDS = ['attack', 'guard', 'ability1', 'ability2', 'ability3', 'ability4', 'interact'];

export class Pad {
  constructor() { this.x = 0; this.z = 0; this.aim = 0; this.pitch = 0; this.hold = {}; this.tap = []; this.target = null; this.on = true; this.point = new THREE.Vector3(); this.hasPoint = false; }
  get moving() { return hyp(this.x, this.z) > 0.2; }
  read() {}
}
export class LocalPad extends Pad {
  constructor(C) { super(); this.C = C; this.local = true; }
  read() {
    const C = this.C, g = C.g, I = g.input, p = g.player, m = I.move; this.on = C.canAct(); this.tap.length = 0; this.target = p.lockTarget || null; if (!this.on) return;
    const tool = g.survival?.tool, free = !tool || tool === 'gauntlet' || p.mode === 'creature'; // with a bow or a rod in the hand the attack keys belong to the tool
    for (const n of HOLDS) this.hold[n] = I.is(n) && (free || (n !== 'attack' && n !== 'guard')); for (const n of TAPS) if (I.hit(n) && (free || n !== 'attack')) this.tap.push(n);
    this.aim = Math.atan2(p.aim.x, p.aim.z) - (p.cam?.over || 0); /* over the shoulder the view stands aside, forward stays forward */ this.pitch = Math.asin(clamp(p.aim.y, -1, 1)); const s = Math.sin(this.aim), c = Math.cos(this.aim); this.x = s * m.y - c * m.x; this.z = c * m.y + s * m.x; this.hasPoint = false;
  }
  /** The place on the ground in the middle of the view, for moves that land somewhere. */
  ground(a, range, out) { const g = this.C.g, o = g.camera.position, d = g.player.aim; for (let t = 4; t < 90; t += t < 20 ? 0.8 : 1.6) { const x = o.x + d.x * t, y = o.y + d.y * t, z = o.z + d.z * t, h = g.world.groundAt(x, y + 1, z); if (y <= h + 0.1) { out.set(x, h, z); return this.fit(a, range, out); } } return this.fit(a, range, out.set(a.pos.x + Math.sin(this.aim) * range, a.pos.y, a.pos.z + Math.cos(this.aim) * range)); }
  fit(a, range, out) { const dx = out.x - a.pos.x, dz = out.z - a.pos.z, l = hyp(dx, dz) || 1, k = clamp(l, 2.5, range) / l; out.x = a.pos.x + dx * k; out.z = a.pos.z + dz * k; out.y = this.C.g.world.groundAt(out.x, out.y + 1.5, out.z); return out; }
}
export class RemotePad extends Pad {
  /** Newest wishes from the other machine. Taps are kept until they are used. */
  set(s) { for (const k of ['x', 'z', 'aim', 'pitch']) if (Number.isFinite(s[k])) this[k] = s[k]; if (s.hold) for (const n of HOLDS) this.hold[n] = !!s.hold[n]; if (s.tap) for (const n of s.tap) if (TAPS.includes(n) && this.next.length < 6) this.next.push(n); if ('target' in s) this.target = s.target; }
  next = [];
  read() { this.tap.length = 0; for (const n of this.next) this.tap.push(n); this.next.length = 0; }
  ground(a, range, out) { return out.set(a.pos.x + Math.sin(this.aim) * range * 0.7, a.pos.y, a.pos.z + Math.cos(this.aim) * range * 0.7); }
}

export class Hands {
  constructor(C, pad, kind = 'human') { this.C = C; this.pad = pad; this.kind = kind; this.a = null; this.name = ''; this.t = 0; this.holdT = 0; }
  attach(a) { if (this.a === a) return; const o = this.a?.fight; if (o && o.hands === this) { o.hands = null; o.guard = false; this.drop(o); } this.a = a; this.clear(); if (a) { a.fight.hands = this; if (a.goal) a.stop?.(); } } // a body that somebody steers forgets where it was walking by itself
  clear() { this.name = ''; this.t = 0; this.holdT = 0; const T = this.a?.fight; if (T) { T.guard = false; this.drop(T); } }
  drop(T) { T.charging = 0; T.chargeStop?.(); T.chargeStop = null; }

  update(dt) {
    const C = this.C, a = this.a, T = a.fight, P = this.pad, human = T.role === 'human', A = T.act; P.read(); if (!P.on) { this.clear(); return; }
    if (this.t > 0 && !(T.flinchT > 0) && (this.t -= dt) <= 0) this.name = ''; /* a wish made while you are being hit waits for the end of the flinch */ for (const n of P.tap) { this.name = n; this.t = TUNE.buffer; if (n === 'attack') this.beat(T, A); } if (!P.local && P.moving && a.moveTo && C.moveScale(a) > 0) { V.set(a.pos.x + P.x * 4, a.pos.y, a.pos.z + P.z * 4); a.moveTo(V, a.top || 7); }
    if (A && A.key) A.holding = !!P.hold['ability' + A.key];
    if (T.ride) { if (P.local && C.g.input.hit('jump')) this.name = 'dodge'; if (this.name === 'dodge') { this.name = ''; C.leapOff(a, 'jump'); return; } T.guard = false; }
    if (T.held) { if (P.tap.length) { T.held.t -= 0.13; if (P.local) C.shake(0.08, 0.1); } return; }
    if (this.name.startsWith('swap')) { const i = +this.name[4] - 1; if (C.swapKey(a, i, this)) { this.name = ''; return; } }
    const free = human ? C.bodyFree(a) : 2; if (free < 2) { // swimming, climbing, gliding: no wrong motions. Rings can still be called, companions still listen, and under the glider single blades still fly
      T.guard = false; this.drop(T); this.holdT = 0; if (A && (!free || A.step?.anim !== 'reach')) C.endAction(A); if (this.name === 'dodge' || this.name === 'transform' || (this.name === 'attack' && !free)) this.name = ''; const k = this.name.startsWith('ability') ? +this.name[7] : 0; if (k && C.order(k - 1)) this.name = ''; if (this.name === 'attack' && !C.stunned(a) && this.strike(a, T)) this.name = ''; return;
    }
    if (this.name === 'dodge' && !C.stunned(a) && !(T.dodgeCool > 0)) { if (!(A && A.phase === 'on' && A.K === kindOf({ kind: 'dash' }))) { this.name = ''; if (P.moving) V.set(P.x, 0, P.z); else if (P.target) V.set(a.pos.x - P.target.pos.x, 0, a.pos.z - P.target.pos.z); else V.set(-Math.sin(a.yaw), 0, -Math.cos(a.yaw)); C.dodge(a, V.normalize()); } return; }
    if (C.stunned(a)) { T.guard = false; this.drop(T); this.holdT = 0; return; }
    // guard: at once from standing, from a combo and from the end of any move
    const late = A && A.phase === 'rec', was = T.guard; T.guard = !!P.hold.guard && (!A || late || (A.basic && A.phase === 'wind')) && T.guardLeft > 0.02 && T.dodgeT > T.dodgeLen; if (T.guard && !was) { T.guardT = 0; if (A) C.endAction(A); this.drop(T); C.play(a, 'guard'); C.sound('guard_up', a); } if (T.guard) { const t = C.pickTarget(a, 30, 1.2); if (t) C.turnTo(a, t, dt * 14); else C.turnYaw(a, P.aim, dt * 10); }
    if (this.name === 'transform' && C.finish(a)) { this.name = ''; return; }
    const n = this.name.startsWith('ability') ? +this.name[7] : 0;
    if (n) { if (human) { if (C.order(n - 1)) this.name = ''; } else if (!A || A.basic || (late && A.rt >= A.rec * 0.35)) { const m = C.loadout(a)[n - 1]; if (m && C.ready(a, m)) { this.name = ''; if (A) C.endAction(A); this.drop(T); T.guard = false; const B = C.start(a, m, { target: C.pickTarget(a, 40, 1.3) }); if (B) { B.key = n; B.holding = !!P.hold['ability' + n]; } } else if (m && this.t > TUNE.buffer - 0.05) C.deny(a, m); } return; }
    const hold = !!P.hold.attack; this.holdT = hold ? this.holdT + dt : 0; if (this.name === 'attack' && !T.guard && this.strike(a, T)) { this.name = ''; return; }
    if (hold && this.holdT > 0.26 && !T.guard && (!T.act || (T.act.basic && T.act.phase === 'rec')) && !(C.height(a) > 1.4 && !human)) { // stay on the key: gather strength, aim with the view or the stick
      if (T.act) C.endAction(T.act); if (!T.charging) { C.sound(human ? 'charge_ring' : 'charge_hold', a); C.play(a, human ? 'cast' : 'guard', { charge: true }); T.chargeStop = C.g.fx?.aura?.(a, { cls: C.clsOf(a), strength: 0.7 }) || null; T.charging = 0.01; }
      const w = T.charging; T.charging = Math.min(1, w + dt / (human ? 0.75 : 0.6) * (1 + T.m.chargeFast)); if (w < 1 && T.charging >= 1) { C.full(a); T.fullAt = C.time; } const t = C.pickTarget(a, 40, 1.2); if (t) C.turnTo(a, t, dt * 12); else C.turnYaw(a, P.moving && !human ? Math.atan2(P.x, P.z) : P.aim, dt * 12);
    } else if (!hold && T.charging) { const k = T.charging, sharp = k >= 1 && C.time - T.fullAt < 0.22; this.drop(T); if (k > 0.4) { if (human) C.greatRing(a, k, sharp); else C.held(a, heldOf(a), k, sharp); } }
  }
  /** The next strike of the combo. It may start as soon as the one before has landed, and cuts short the end of an ability. */
  strike(a, T) { const C = this.C, A = T.act; if (T.charging) return false; if (A) { if (A.basic ? !(A.phase === 'rec' && A.rt >= A.rec * 0.28) : !(A.phase === 'rec' && A.rt >= A.rec * 0.45)) return false; C.endAction(A); } if (T.role !== 'human' && !T.ride && C.height(a) > 1.4 && !T.nodrop) { C.drop(a); return true; } return !!C.basic(a); }
  /** Trick 'beat': pressing attack in the moment a strike lands. Early mashing breaks the rhythm. */
  beat(T, A) { if (T.trick?.id !== 'beat' || !A?.basic) { if (T.trick?.id === 'beat' && T.comboT <= 0) T.streak = 0; return; } const ok = A.phase === 'on' || (A.phase === 'rec' && A.rt < 0.13); if (ok) { T.streak = Math.min(3, (T.streak || 0) + 1); T.onBeat = true; if (T.streak >= 2) this.C.tricked(this.a); this.C.sound('beat', this.a, 0.5); } else if (A.phase === 'wind') { T.streak = 0; T.onBeat = false; } }
}
export { angDiff };
