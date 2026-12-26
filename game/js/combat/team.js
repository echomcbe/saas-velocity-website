// Three rings are one team, in every fight. Each keeps its own life, energy, waiting times and effects while it rests in your hand. Swap at any time (keys 5 6 7): the one that comes in strikes at once,
// and that strike is made to finish what the last one started (see reactions.js). When a creature faints the next ring takes over by itself; when you fall in human form a ring catches you. A fight is lost only when all three are down.
//   combat.swap(slot)   combat.team.left  how many can still fight   combat.team.next()  the slot that suits the foe best   combat.team.view()  the three pictures of the HUD
// Events: 'swap {slot, from, to, actor, forced}', 'ring:down {uid, id, left}', 'team:down {by}'
import * as THREE from 'three';
import { clamp } from '../util.js';
import { REACTIONS } from './reactions.js';
import { TUNE } from './moves.js';

const W = new THREE.Vector3();
export const SWAP = { cool: 7, power: 24, radius: 3.6, rest: 5 }; // rest = energy per second that comes back in the hand

export class Team {
  constructor(C) { this.C = C; this.cool = 0; this.working = false; this.falling = null; this.bench = new Map(); this.down = new Set(); this.life = new Map(); this.gift = null; this.slots = [0, 1, 2].map(() => ({ uid: null, id: null, cls: null, name: '', hp: 0, energy: 0, out: false, can: false, down: false, hint: null, fresh: 0 })); }
  get R() { return this.C.g.rings; }
  ring(slot) { const R = this.R, u = R?.equipped?.[slot]; return (u && R.get?.(u)) || null; }
  get out() { const R = this.R; return R?.worn || (R?.companion && R.companionRing) || null; }
  get body() { const R = this.R; return R?.worn ? this.C.g.player.body : R?.companion || null; }
  able(r) { return !!r && (r.hp ?? 1) > 0.02 && !this.down.has(r.uid) && this.taken?.r !== r; }
  /** The ring that Aeonyx holds for a moment (call.js): {r, left}. It is not lost, it only cannot be used. */
  taken = null;
  get left() { let n = 0; for (let i = 0; i < 3; i++) { const r = this.ring(i); if (r && (this.able(r) || this.taken?.r === r)) n++; } return n; }
  /** A new fight: everybody may take part who has life left. */
  begin() { this.taken = null; this.down.clear(); this.life.clear(); this.bench.clear(); this.gift = null; }
  update(dt) {
    const C = this.C, hot = C.inFight; if (this.cool > 0) this.cool -= dt * (hot ? 1 : 4); if (!hot) { if (this.down.size) this.down.clear(); if (this.life.size) this.life.clear(); return; }
    for (let i = 0; i < 3; i++) { const r = this.ring(i); if (!r) continue; if (this.down.has(r.uid)) { r.hp = 0; continue; } if (r === this.out) { this.life.delete(r.uid); continue; } const h = this.life.get(r.uid); if (h === undefined) this.life.set(r.uid, r.hp ?? 1); else if (r.hp > h) r.hp = h; } // wounds do not close by themselves in the middle of a fight
  }
  /** How well a ring has rested in the hand, 0..1. */
  rested(k) { return k ? clamp((this.C.time - k.at) / TUNE.fresh.rest) : 1; }
  /** What a swap would do right now. fresh = 0..1, at 1 it comes in with more power for a while. hint = name of the reaction that ring would set off on the foe. */
  view() {
    const C = this.C, g = C.g, foe = C.foe, out = this.out, body = this.body; for (let i = 0; i < 3; i++) {
      const s = this.slots[i], r = this.ring(i), d = r && g.data.byId[r.id], b = r && r === out ? body : null, k = r && this.bench.get(r.uid); s.uid = r?.uid || null; s.id = r?.id || null; s.cls = d?.cls || null; s.name = d?.name || ''; s.out = !!b; s.taken = r && this.taken?.r === r ? Math.max(0, this.taken.left) : 0; s.down = !!r && !this.able(r) && !s.taken; s.hp = r ? (b ? clamp(b.hp / b.maxHp) : s.down ? 0 : r.hp ?? 1) : 0; s.energy = b ? b.energy : k ? Math.min(100, k.energy + (C.time - k.at) * SWAP.rest) : r ? r.energy ?? 60 : 0; s.can = !!r && !s.out && !s.down && !s.taken && this.cool <= 0 && !this.working; s.hint = null; s.fresh = s.can ? this.rested(k) : 0;
      if (r && !s.out && !s.down && foe?.status) for (const q of REACTIONS) if (foe.status[q.on] && (q.by === s.cls || q.by === 'heavy')) { s.hint = q.name; break; }
    } return this.slots;
  }
  /** The best of the others against this foe: class first, then life. -1 when nobody is left. */
  next(foe = this.C.foe) { let b = -1, bs = -1; for (let i = 0; i < 3; i++) { const r = this.ring(i); if (!this.able(r) || r === this.out) continue; const d = this.C.g.data.byId[r.id], s = (foe && d ? this.C.matchup(d.cls, foe) / Math.max(0.5, this.C.effect(foe.cls, d.cls)) : 1) * (0.4 + (r.hp ?? 1)); if (s > bs) { bs = s; b = i; } } return b; }
  why(slot) { const R = this.R, r = this.ring(slot), name = () => this.C.g.data.byId[r.id]?.name || 'This creature'; if (!r) return 'No ring in this slot yet'; if (r === this.out) return ' '; if (this.taken?.r === r) return `${name()} does not hear you right now. Call it back!`; if (!this.able(r)) return `${name()} needs a rest first`; if (this.cool > 0 || this.working || R.busy || R.loading) return 'wait'; return ''; }

  /** Remembers how a creature leaves the field. */
  keep(c, r) { if (!c?.fight || !r) return; const T = c.fight, st = []; for (const n in c.status) { const s = c.status[n]; if (s && s.t > 0.6) st.push({ name: n, t: s.t, by: s.by }); } this.bench.set(r.uid, { energy: c.energy ?? 60, cds: { ...T.cds }, max: { ...T.cdMax }, status: st, at: this.C.time, wind2: T.wind2, low: T.lowTold }); }
  /** ... and how it comes back. */
  resume(c, r) {
    const C = this.C, T = c.fight, k = r && this.bench.get(r.uid); if (!k) { c.energy = clamp(r?.energy ?? c.energy ?? 60, 0, c.maxEnergy || 100); C.freshFight(c); return; } /* the first time in this fight: as rested as the ring is */ const t = C.time - k.at; c.energy = Math.min(c.maxEnergy || 100, Math.max(30, k.energy + t * SWAP.rest)); for (const n in k.cds) T.cds[n] = Math.max(0, k.cds[n] - t); Object.assign(T.cdMax, k.max); T.wind2 = k.wind2; T.lowTold = k.low; for (const s of k.status) if (s.t - t > 0.5) C.setStatus(c, s.name, s.by, s.t - t); this.bench.delete(r.uid);
  }

  async swap(slot, o = {}) {
    const C = this.C, g = C.g, R = g.rings, p = g.player, quick = o.forced || o.taken, why = quick ? (R.loading ? 'wait' : '') : this.why(slot); if (why) { if (why === 'wait') C.sound('denied', p); else if (why !== ' ') g.ui?.line?.(/rest/.test(why) ? 'It needs a rest first.' : /hear/.test(why) ? 'It cannot hear. Call it back!' : 'No ring in this slot.', 'ring'); return false; }
    const r = this.ring(slot), old = this.body, oldRing = this.out, worn = !!R.worn, foe = C.foe; if (old && C.stunned(old) && !quick) { C.sound('denied', p); return false; } this.working = true; this.cool = SWAP.cool * (1 - (old?.fight?.m.swapFast || 0)); if (old && !o.forced) this.keep(old, oldRing);
    try {
      let c = null; if (typeof R.swapTo === 'function') c = await R.swapTo(slot); else if (!old) c = await R.throwRing?.(slot); else if (typeof R.spawn === 'function') { // a plain change without a picture, for tests
        if (R.form) R.endForm?.(true); c = await R.spawn(r, old.pos); if (c) { c.yaw = old.yaw; if (c.heading !== undefined) c.heading = old.yaw; c.pos.copy(old.pos); if (old.fight?.act) C.endAction(old.fight.act); C.clearStatus(old); if (!o.forced) oldRing.hp = clamp(old.hp / (old.maxHp || 1)); if (worn) { c.worn = true; R.worn = r; p.body = c; p.mode = 'creature'; p.onBody?.(c); } else { c.follow = p; R.companion = c; R.companionRing = r; } R.active = slot; old.dispose?.(); }
      }
      if (!c) { this.cool = 0.4; return false; } if (c === true) c = this.body; if (o.forced && oldRing) oldRing.hp = 0; if (quick) this.cool = 3; this.enter(c, slot, oldRing, foe, quick); return true;
    } catch (e) { console.error('swap: ' + (e?.stack || e)); this.cool = 1; return false; } finally { this.working = false; }
  }
  /** The entrance: light, a shockwave and the tag-in strike. */
  enter(c, slot, oldRing, foe = this.C.foe, forced = false) {
    const C = this.C, g = C.g; if (!c) return; C.state(c); C.roster(); const cls = C.clsOf(c), T = c.fight, r = slot >= 0 ? this.ring(slot) : null; T.iT = Math.max(T.iT, forced ? 1.1 : 0.55); if (r) { const k = this.bench.get(r.uid), q = forced ? 0 : this.rested(k); T.freshK = TUNE.fresh.more * q; T.freshT = q > 0.3 ? TUNE.fresh.time : 0; if (q > 0.9 && foe) C.number(c, 'Fresh', 'perfect'); this.resume(c, r); } const fx = g.fx; if (fx?.tagIn) fx.tagIn(c, cls); else { fx?.shockwave?.(c.pos, { cls, radius: SWAP.radius + 1.5 }); fx?.burst?.(C.chest(c, W), { cls, size: 2.4, power: 1.2 }); } C.sound('swap_in', c); C.play(c, 'special', { time: 0.6 }); C.slow(0.45, 0.25);
    if (foe && C.alive(foe)) { C.turnTo(c, foe, 9); const d = C.room(c, foe); if (d > 1.5 && d < 12) { T.push.x += Math.sin(c.yaw) * Math.min(d - 1, 8) * 6.5; T.push.z += Math.cos(c.yaw) * Math.min(d - 1, 8) * 6.5; } C.later(0.2, () => C.tagStrike(c, SWAP.power, SWAP.radius * C.reachOf(c))); }
    C.answer(c, 'onSwap', foe); if (this.gift) { for (const q of this.gift) C.give(c, q.do, foe, q.name); this.gift = null; } g.bus.emit('swap', { slot, from: oldRing?.uid || null, to: r?.uid || null, actor: c, forced });
  }

  /** The creature you wear, or the one beside you, has no life left. Returns true when the next ring takes over. */
  fallen(a, by) {
    const C = this.C, g = C.g, r = this.out, p = g.player; if (!r || a !== this.body) return false; if (this.falling === a) return true; this.down.add(r.uid); this.gift = a.fight.m.on?.onFaint || null; if (this.taken && this.next(by) < 0) C.bossRun?.call?.home(false); /* the last one comes home at once */ const i = this.next(by); g.bus.emit('ring:down', { uid: r.uid, id: r.id, left: i < 0 ? 0 : this.left }); if (i < 0) return false;
    this.falling = a; a.hp = 1; a.alive = true; a.fight.gone = true; C.play(a, 'faint'); C.sound('faint', a); C.slow(0.25, 0.6); C.hitstop(0.1); C.shake(0.4, 0.3); C.number(a, 'Down', 'stagger'); const name = g.data.byId[r.id]?.name || 'Your creature', nx = g.data.byId[this.ring(i).id]?.name || 'The next ring'; g.ui?.line?.(`${nx} takes over!`, 'ring'); let tries = 0;
    const go = async () => { if (this.falling !== a) return; if (this.working || g.rings.loading || g.rings.busy) { if (++tries < 40) { C.later(0.1, go); return; } } const ok = this.body === a && p.alive !== false && await this.swap(i, { forced: true }); this.falling = null; if (ok) return; r.hp = 0; if (this.body === a) { a.hp = 0; a.alive = false; a.state = 'faint'; g.bus.emit('faint', C.tale(a, by)); } }; C.later(0.6, go); return true;
  }
  /** You fall in human form: a ring that can still fight closes around you. */
  catchYou(by) {
    const C = this.C, g = C.g, R = g.rings, p = g.player; if (!C.inFight || p.mode === 'creature' || typeof R?.wear !== 'function' || this.falling) return !!this.falling && this.falling === p; if (this.taken && this.next(by) < 0) C.bossRun?.call?.home(false); const at = R.companion && this.able(R.companionRing) ? R.equipped.indexOf(R.companionRing.uid) : this.next(by); if (at < 0) return false;
    this.falling = p; p.hp = 1; p.fight.gone = true; C.play(p, 'stagger', { time: 0.8 }); C.sound('ring_catch', p); C.slow(0.25, 0.8); g.ui?.line?.(`${g.data.byId[this.ring(at).id]?.name || 'Your ring'} catches you!`, 'ring');
    const done = (ok) => { this.falling = null; p.fight.gone = false; if (ok) { p.hp = Math.max(p.hp, Math.round(p.maxHp * 0.2)); C.freshFight(p.body || p); } else { p.hp = 0; C.faint(p, by); } }; let tries = 0; const go = () => { if (this.falling !== p) return; if ((R.busy || R.loading || R.recalling) && ++tries < 60) { C.later(0.1, go); return; } Promise.resolve(R.wear(at)).then((ok) => done(!!ok && !!p.body)).catch(() => done(false)); }; C.later(0.35, go); return true;
  }
}
