// The Call: Aeonyx commands every ring in the world, so he also reaches for yours.
//   0.0 s  his horns turn to your creature, a thread of light runs from it to him, the button shows itself. You still move freely.
//   1.0 s  your creature stops and turns its head to him, its eyes become rings of light. Now HOLD the action key ('interact') and it comes back: the higher its trust, the faster. From trust 90 it stays by itself.
//   2.0 s  too late: the next ring takes over at once. The lost one stands on his side for five seconds and strikes with its own moves, warned like every other blow. It never takes your last tenth of life.
//          Hold the key near it, or touch it with a few blows (they do not hurt it), and it comes home earlier.
// Never more than one second without your controls, and nothing can hurt you in that second. Changing rings during the warning slips away from him. An awakened ring (stage 4 or 5) does not hear him.
// combat.call for the screen: null or { slot, uid, name, k 0..1 how far you have called, left seconds, soon, state 'soon'|'pull'|'kept'|'lost'|'free', queue [slots still to come] }.   Event 'call' { state, slot, uid, actor }; 'home' when a lost one is back
import * as THREE from 'three';
import { clamp } from '../util.js';
import { Spirit, bladeOf } from './spirits.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

export const CALL = { warn: 1, pull: 1, away: 5, slow: 0.9, fast: 0.35, sure: 90, energy: 25, blows: 4 };
/** Seconds of holding that a ring needs. */
export const need = (r) => CALL.slow + (CALL.fast - CALL.slow) * clamp((r?.bond ?? 50) / 75);
const V = new THREE.Vector3();

export class Call {
  constructor(B) { this.B = B; this.C = B.C; this.g = B.g; this.X = null; this.lost = null; this.queue = []; this.after = null; this.kept = 0; this.missed = 0; this.view = { slot: 0, uid: null, name: '', k: 0, left: 0, soon: false, state: 'soon', queue: this.queue }; }
  /** He is reaching right now: nothing else may begin. */
  get busy() { return !!this.X || this.queue.length > 0 || !!this.after; }
  get held() { const C = this.C, P = C.me.fight?.hands?.pad; return P && !P.local ? !!P.hold.interact : !!this.g.input?.enabled && !!this.g.input.is?.('interact'); }

  /** He calls the ring that is out. mild: a missed call costs only strength. Returns false when there is nobody he could call now. */
  start(o = {}) {
    const C = this.C, T = C.team, r = T.out, b = T.body, R = this.g.rings; if (this.busy || this.lost || !r || !b || !C.alive(b) || R.form || C.stunned(b) || T.working || T.falling || R.busy || R.loading || b.fight.ride) return false;
    this.begin(R.equipped.indexOf(r.uid), o); return true;
  }
  /** The Command: every ring you have left, one after the other, in one rhythm. done(kept, all) at the end. */
  all(done) { const T = this.C.team, out = this.g.rings.equipped.indexOf(T.out?.uid), L = []; for (let i = 0; i < 3; i++) if (T.able(T.ring(i))) L.push(i); L.sort((a, b) => (b === out) - (a === out)); this.queue.push(...L); this.after = { done, kept: 0, n: L.length, wait: 0 }; }
  begin(slot, o) {
    const C = this.C, T = C.team, r = T.ring(slot), out = r === T.out, b = out ? T.body : null, d = this.g.data.byId[r.id], v = this.view, at = b || C.me; this.X = { slot, r, b, o, t: 0, k: 0, need: need(r), sure: (r.bond ?? 50) >= CALL.sure, cls: d?.cls || 'light' }; v.slot = slot; v.uid = r.uid; v.name = r.nick || d?.name || 'your ring'; v.k = 0; this.say('soon');
    C.number(at, out ? 'He calls ' + v.name : v.name, 'word'); C.sound('whisper', at); C.sound('charge_ring', this.B.c, 0.7); this.B.reaches(at, r); this.thread = this.g.fx?.thread?.((p) => C.chest(at, p), (p) => this.B.crown(p, r.id)) || null; this.B.tell('call', o.mild ? `He dreams of your ring. Hold the key, and ${v.name} stays with you.` : `He reaches for ${v.name}. Hold the key and call it back!`, this.X.cls);
  }
  say(state) { const v = this.view, X = this.X; v.state = state; v.soon = state === 'soon'; this.C.call = v; this.g.bus.emit('call', { state, slot: v.slot, uid: v.uid, actor: X?.b || null }); }

  update(dt) {
    if (this.lost) this.away(dt); const X = this.X; if (!X) { this.next(dt); return; } const C = this.C, v = this.view, b = X.b, hold = this.held; X.t += dt; v.left = Math.max(0, CALL.warn + CALL.pull - X.t);
    if (X.ending) { if (X.t > X.ending) { this.X = null; if (C.call === v && !this.after) C.call = null; } return; }
    if (b && (C.team.body !== b || !C.alive(b) || this.g.rings.form)) { this.free(b); C.number(C.me, 'Slipped away', 'perfect'); this.close('kept'); return; } // you changed rings in time, or awakened it: he holds nothing
    X.k = clamp(hold ? X.k + dt / X.need : X.k - dt * 0.4); if (X.t < CALL.warn) { X.k = Math.min(X.k, 0.5); v.k = X.k; this.thread?.pull?.(X.t / CALL.warn * 0.5); return; }
    if (v.state === 'soon') { this.say('pull'); if (b) { if (b.fight.act) C.endAction(b.fight.act); b.fight.called = true; b.stop?.(); this.g.fx?.eyes?.(b, true); } C.sound('ring_select', b || C.me); }
    if (b) { b.fight.iT = Math.max(b.fight.iT, 0.12); b.lookAt?.(this.B.c); } v.k = X.k; const late = X.t - CALL.warn; this.thread?.pull?.(0.5 + late * 0.5); if (X.k >= 1 || (X.sure && late > 0.35)) this.stays(X.k < 1); else if (late >= CALL.pull) this.gone();
  }
  free(b) { if (!b) return; if (b.fight) b.fight.called = false; b.lookAt?.(null); this.g.fx?.eyes?.(b, false); }
  close(state) { const X = this.X; if (this.thread?.snap && state === 'kept') this.thread.snap(); else this.thread?.stop?.(); this.thread = null; if (state === 'kept') this.view.k = 1; this.say(state); X.t = 0; X.ending = this.after ? 0.42 : 0.9; if (this.after && state === 'kept') this.after.kept++; }
  /** It stays with you. */
  stays(sure) {
    const X = this.X, C = this.C, b = X.b, a = b || C.me; this.free(b); this.kept++; if (b) { b.energy = Math.min(b.maxEnergy ?? 100, b.energy + CALL.energy); b.fight.iT = Math.max(b.fight.iT, 0.35); b.fight.counterT = Math.max(b.fight.counterT, 1.6); } C.pressure(this.B.c, 14); this.g.rings.bondUp?.(X.r, 1);
    C.number(a, sure ? 'It stays with you' : 'It hears you', 'perfect'); C.sound('perfect', a); C.sound('ring_get', a, 0.7); this.g.fx?.shockwave?.(a.pos, { cls: X.cls, radius: 4.5 }); this.close('kept'); this.B.answered?.(true, X);
  }
  /** Too late. */
  gone() {
    const X = this.X, C = this.C, b = X.b, a = b || C.me; this.missed++; C.sound('denied', a); const next = b && !X.o.mild && !this.after ? C.team.next(this.B.c) : -1; this.close('lost');
    if (next >= 0) this.take(X, next); else { this.free(b); if (b) { b.energy = Math.max(0, b.energy - 35); C.number(a, 'He took its strength', 'stagger'); } if (this.after) this.B.strays?.(X); } this.B.answered?.(false, X);
  }
  async take(X, next) {
    const C = this.C, T = C.team, b = X.b, B = this.B, at = b.pos.clone(), yaw = b.yaw, L = (this.lost = { r: X.r, slot: X.slot, left: CALL.away, k: 0, a: null, cls: X.cls }); T.taken = L; b.fight.called = false; C.number(b, 'Lost for a moment', 'stagger'); C.shake(0.3, 0.3); let ok = false; try { ok = await T.swap(next, { taken: true }); } catch (e) { console.error('call: ' + (e?.stack || e)); }
    if (!ok || !B.on || this.lost !== L) { this.g.fx?.eyes?.(b, false); if (this.lost === L) this.home(false); return; }
    const a = new Stray(B, X.r, at, yaw); L.a = a; L.left = CALL.away; await a.arrive(); if (this.lost !== L || !B.on) { a.leave(); return; } B.tell('stray', 'It strikes at you now, but it is still yours. Go to it and hold the key, or touch it with a few blows.', X.cls, 'lore');
  }
  /** While one of yours stands on his side. */
  away(dt) {
    const L = this.lost, C = this.C, a = L.a, v = this.view; if (!a?.here) { if ((L.wait = (L.wait || 0) + dt) > 6) this.home(false); return; } L.left -= dt; const near = C.room(C.me, a) < 3.2; L.k = near && this.held ? L.k + dt / 0.6 : Math.max(0, L.k - dt * 0.6); if (a.touched >= CALL.blows) L.k = 1;
    if (!this.X) { if (near) { v.slot = L.slot; v.uid = L.r.uid; v.state = 'free'; v.soon = false; v.k = clamp(L.k); v.left = L.left; C.call = v; } else if (C.call === v) C.call = null; } if (L.k >= 1 || L.left <= 0) this.home(L.k >= 1);
  }
  /** Back into your hand. */
  home(by) {
    const L = this.lost, C = this.C; if (!L) return; this.lost = null; if (C.team.taken === L) C.team.taken = null; if (C.call === this.view && !this.X) C.call = null; const a = L.a; if (a) { C.number(a, by ? 'It remembers you' : 'It comes back', 'perfect'); C.sound('ring_win', a, 0.8); this.g.fx?.beam?.(C.chest(a, new THREE.Vector3()), C.chest(C.me, new THREE.Vector3()), { cls: L.cls, width: 0.3, time: 0.4 }); a.leave(); }
    if (by) { this.g.rings.bondUp?.(L.r, 1); C.pressure(this.B.c, 10); } this.g.bus.emit('call', { state: 'home', slot: L.slot, uid: L.r.uid, actor: a, by });
  }
  /** The rhythm of the Command. */
  next(dt) { const A = this.after; if (!A || (A.wait -= dt) > 0) return; if (this.queue.length) { const s = this.queue.shift(); if (!this.C.team.able(this.C.team.ring(s))) return; A.wait = 0.12; this.begin(s, { command: true }); return; } this.after = null; if (this.C.call === this.view) this.C.call = null; A.done?.(A.kept, A.n); }
  stop() { const X = this.X, L = this.lost; if (X) this.free(X.b); this.X = null; this.queue.length = 0; this.after = null; this.thread?.stop?.(); this.thread = null; if (L) { this.lost = null; if (this.C.team.taken === L) this.C.team.taken = null; L.a?.leave(); } if (this.C.call === this.view) this.C.call = null; }
}

/** Your own creature on his side. Blows wake it, they do not hurt it. */
class Stray extends Spirit {
  constructor(B, r, at, yaw) { super(B, B.g.data.byId[r.id], { pos: at, yaw, real: r }); this.touched = 0; this.touchT = 0; this.rest = 0.9; this.spares = true; this.soft = 0.8; }
  async arrive() {
    const g = this.B.g, r = this.real; let c = null; try { c = await g.creatures?.spawn?.(r.id, { stage: r.stage, risen: !!r.risen, skin: r.skin, level: r.level, pos: this.pos.clone(), yaw: this.yaw, team: 'wild' }); } catch (e) { console.error('stray: ' + (e?.stack || e)); }
    if (c && this.over) { c.dispose?.(); return; } if (c) { c.hold = true; c.invulnerable = true; this.double = c; this.size = c.size; this.height = c.height; this.radius = c.radius; g.fx?.eyes?.(c, true); } this.enter(); this.here = true;
  }
  struck(from, o) { const C = this.B.C; if (from?.team !== 'player' || C.time < this.touchT) return; this.touchT = C.time + 0.2; this.touched++; this.play('hit'); C.sound('ring_select', this, 0.8); this.B.g.fx?.burst?.(C.chest(this, V), { cls: this.cls, size: 0.8, power: 0.5, ground: false }); }
  think(dt) { this.rest -= dt; const m = this.B.aim; if (this.fight.act) return; this.B.C.turnTo(this, m, dt * 4); if (this.rest <= 0 && !this.B.call.X) { this.rest = 1.9; this.blow(bladeOf(this.data, hyp(m.pos.x - this.pos.x, m.pos.z - this.pos.z), this.real), m); } }
}
