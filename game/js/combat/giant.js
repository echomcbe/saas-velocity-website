// Fighting something huge. From 7 metres on a wild creature or a boss gets a Giant: heavy blows that are shown on the ground early, safe room between its legs, weak places at different heights, and one big moment when it topples.
//   weak places   low: the legs (or the flanks and the tail of a body without legs).   middle: the belly, reached from below.   high: the back. Reached by riding, from the air, by big fighters and by shots.
//                 A blow on one counts more and wears it out; a broken place makes the giant stumble and fills a good part of its stagger meter. It heals again after a while.
//   leap          attack in the air next to a giant: you land on its back and every strike hits the weak place there. It shakes itself: jump or dodge in that moment and you leave with a counter ready, else you are thrown off. Small wild ones do the same to you when you are the giant.
//   toppled       a staggered giant falls on its side, longer than others stay down. Everything can be reached then.
// Nothing here asks who is steering. Looks: game.fx.weakspot and game.fx.stamp.   Events: 'giant:break {actor, place, by}', 'topple {actor, time}', 'ride {actor, on, state:'up'|'off'|'thrown'}'
import * as THREE from 'three';
import { clamp, angDiff, damp, smooth } from '../util.js';
import { GIANT } from './bodies.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), U = new THREE.Vector3(), flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
const WORDS = { leg: 'Leg gives way', side: 'Flank cracked', tail: 'Tail cracked', belly: 'Belly struck', back: 'Back broken' };
const HEAL = 17, SHAKE = 0.95, RIDE = 3.4;

// ---------- three blows only something heavy can do. They carry their own rules (move.K, see kindOf)
const STOMP = { anim: 'slam', wind: 0.6, act: 0.16, rec: 0.62, role: 'melee', near: 0, far: 4.5, lock: 0.5, stag: 24, kb: 10, heavy: true, giant: true,
  R: (A) => 1.2 + (A.actor.size || 7) * 0.16,
  spot(C, A) { // a foot is lifted towards the one it means, as far as a leg can reach
    const a = A.actor, F = C.feetOf(a), t = A.target, p = (A.spot = new THREE.Vector3()); let q = F[0], b = 1e9; if (C.under(a) > 0) { for (let i = 0; i < F.n; i++) { const d = t ? hyp(t.pos.x - F[i].x, t.pos.z - F[i].z) : 0; if (d < b) { b = d; q = F[i]; } } } else { const f = C.front(a) * 0.8; q = { x: a.pos.x + A.dir.x * f, z: a.pos.z + A.dir.z * f }; }
    p.set(q.x, a.pos.y, q.z); if (t) { const x = t.pos.x - q.x, z = t.pos.z - q.z, l = hyp(x, z) || 1, k = Math.min(l, C.front(a) * 0.45 + 1) / l; p.x += x * k; p.z += z * k; } p.y = C.g.world.groundAt(p.x, a.pos.y + 1.5, p.z); return p; },
  tele(A, C) { return { shape: 'circle', radius: A.K.R(A), at: A.K.spot(C, A) }; },
  fire(C, A) { const p = A.spot || A.K.spot(C, A), R = A.K.R(A), s = A.actor.size || 7; C.circle(A, p, R, { power: A.move.power, ground: true }); C.g.fx?.stamp?.(p, { size: s, cls: A.cls, power: 1 }); C.sound('slam', A.actor); const B = { ...A, hits: new Set(A.hits) }; C.surge(B, { from: p, r: R * 0.7, range: R + 2.5 + s * 0.2, half: 3.2, speed: 8.5, power: A.move.power * 0.5 }); C.g.fx?.shockwave?.(p, { cls: A.cls, radius: R + 2.5 + s * 0.2, time: (2.5 + s * 0.2 + R * 0.3) / 8.5, wall: false }); } };
const SWEEP = { anim: 'tail', wind: 0.72, act: 0.26, rec: 0.6, role: 'melee', near: 0, far: 6, lock: 0.45, stag: 20, kb: 14, heavy: true, giant: true, half: 1.5,
  begin(C, A) { A.fixed = true; const t = A.target, a = A.actor; if (t) A.dir.set(t.pos.x - a.pos.x, 0, t.pos.z - a.pos.z).normalize(); }, // the tail comes round: the body itself does not turn first
  I: (A, C) => (C.under(A.actor) > 0 ? C.girth(A.actor) * 1.05 + 0.3 : 0), R: (A) => A.radius + (A.nose || 0) + 1.6 * (A.s || 1),
  tele(A, C) { A.K.begin(C, A); return { shape: 'cone', radius: A.K.R(A), inner: A.K.I(A, C), angle: A.K.half * 2 }; },
  fire(C, A) { C.mow(A, { inner: A.K.I(A, C), outer: A.K.R(A), half: A.K.half, power: A.move.power }); C.sound('swing_heavy', A.actor); } };
const FLOP = { anim: 'slam', wind: 0.9, act: 0.18, rec: 1.25, role: 'melee', near: 0, far: 1, lock: 0, stag: 30, kb: 14, heavy: true, hard: true, giant: true,
  R: (A) => Math.max(A.radius * 1.55, (A.radius + (A.nose || 0)) * 0.62) + 0.8, tele: (A) => ({ shape: 'circle', radius: A.K.R(A) }),
  fire(C, A) { const a = A.actor; C.circle(A, a.pos, A.K.R(A), { power: A.move.power, ground: true, tall: 3 }); C.g.fx?.stamp?.(a.pos, { size: a.size || 7, cls: A.cls, power: 1.6 }); C.sound('slam', a); C.shake(0.4, 0.35); if (a.fight.giant) a.fight.giant.sit = 1; } };
const NAMES = { fire: ['Ember Step', 'Fire Sweep', 'Falling Oven'], water: ['Water Hammer', 'Tide Sweep', 'Deep Drop'], ice: ['Ice Step', 'Frost Sweep', 'Falling Shelf'], earth: ['Quake Step', 'Boulder Sweep', 'Falling Hill'], leaf: ['Root Step', 'Bough Sweep', 'Falling Tree'], magic: ['Rune Step', 'Star Sweep', 'Falling Tower'], sky: ['Thunder Step', 'Gale Sweep', 'Falling Cloud'], electric: ['Spark Step', 'Arc Sweep', 'Falling Mast'], fairy: ['Petal Step', 'Ribbon Sweep', 'Falling Bloom'], poison: ['Mire Step', 'Venom Sweep', 'Falling Swamp'], light: ['Sun Step', 'Ray Sweep', 'Falling Noon'], dark: ['Night Step', 'Shade Sweep', 'Falling Night'] };

/** Does this fighter count as a giant? */
export const isGiant = (c) => (c?.size || 0) >= GIANT;

export class Giant {
  constructor(C, c) {
    this.C = C; this.c = c; this.legs = C.under(c) > 0; this.places = []; this.live = false; this.underT = 0; this.k = 0; this.fallT = 0; this.sit = 0; this.lean = 1; this.rideRest = 0; this.rider = null; this.calmT = 0; this.told = 0; this.broke = 0; const n = NAMES[c.cls] || NAMES.earth;
    this.moves = [{ id: 'giant_stomp', name: n[0], kind: 'slam', power: 25, cost: 0, cool: 5, range: 5, stage: 1, K: STOMP }, { id: 'giant_sweep', name: n[1], kind: 'slash', power: 23, cost: 0, cool: 6.5, range: 6, stage: 1, K: SWEEP }, { id: 'giant_drop', name: n[2], kind: 'burst', power: 30, cost: 0, cool: 9, range: 5, stage: 1, K: FLOP }]; if (!this.legs) this.moves.length = 2;
    for (const [kind, i] of this.legs ? [['leg', 0], ['leg', 1], ['belly', 0], ['back', 0]] : [['side', 0], ['side', 1], ['tail', 0], ['back', 0]]) this.places.push({ kind, i, hp: 1, down: 0, r: 0.6, at: new THREE.Vector3(), t: -1, fx: null });
  }
  get fallen() { return this.c.fight.stagT > 0; }
  /** Where a weak place is right now. */
  spot(p) {
    const C = this.C, c = this.c; if (p.t === C.time) return p.at; p.t = C.time; const H = C.tall(c), g = C.girth(c), s = Math.sin(c.yaw || 0), k = Math.cos(c.yaw || 0), y = C.foot(c), low = c.low ? Math.max(0.8, c.pos.y - c.low * 0.75 - y - (c.fight.sunk || 0)) : 0; /* what hangs over the ground is struck at its lowest skin */ p.r = clamp((c.size || 7) * 0.06, 0.5, 1.5);
    if (p.kind === 'leg') { const F = C.feetOf(c), q = F[p.i % F.n]; return p.at.set(q.x, y + Math.max(0.6, H * 0.13, q.y), q.z); }
    if (p.kind === 'side') { const w = p.i ? -g : g; return p.at.set(c.pos.x + k * w, y + Math.max(low, Math.min(H * 0.35, 1.8 + H * 0.08)), c.pos.z - s * w); }
    if (p.kind === 'tail') { const h = C.hullOf(c)[0]; return p.at.set(c.pos.x + s * h.f, y + Math.max(low, Math.min(H * 0.25, 1.6 + H * 0.05)), c.pos.z + k * h.f); }
    if (p.kind === 'belly') { const f = C.front(c) * 0.12; return p.at.set(c.pos.x + s * f, y + C.under(c) * (1 - 0.3 * this.k), c.pos.z + k * f); } return this.top(p.at);
  }
  /** The place on the back where a rider holds on. */
  top(out) { return backOf(this.C, this.c, out); }

  /** Which weak place does this blow reach? null = none. A shot counts where it flies, a blow as far as the arm reaches, up as well as sideways. */
  struck(from, o) {
    if (!from || o.kind === 'reaction' || o.kind === 'thorns' || o.kind === 'echo' || o.mod || !this.live) return null; const C = this.C, ride = from.fight?.ride?.on === this.c; let best = null, bs = 1e9;
    const at = o.spot || (o.at && !o.proj && (o.kind === 'rain' || o.kind === 'trap' || o.kind === 'pool') ? o.at : null), top = o.spot ? o.spot.y + 1.6 : at ? at.y + 2 : C.foot(from) + C.tall(from) * 1.2 + 0.8, far = at ? 1.8 + C.girth(this.c) * 0.35 : C.front(from) + 2.4 * C.reachOf(from);
    for (const p of this.places) { if (p.down > 0) continue; if (ride) { if (p.kind === 'back') return p; continue; } const q = this.spot(p); if (!this.fallen && q.y - p.r > top) continue; if (p.kind === 'belly' && !this.fallen && !at && !(C.fitsUnder(from, this.c) && C.edge(this.c, from.pos.x, from.pos.z) < 0.4)) continue; const d = hyp((at || from.pos).x - q.x, (at || from.pos).z - q.z) - p.r; if (d < far && d < bs) { bs = d; best = p; } }
    return best;
  }
  /** What one blow took away from a weak place. */
  wear(p, n, from) {
    const c = this.c, C = this.C, big = c.fight.r.vast; p.hp -= n / (c.maxHp * (big ? 0.03 : 0.11)); p.fx?.set?.(clamp(1 - p.hp)); p.fx?.hit?.(); C.sound('weak_hit', c, 0.5); if (p.hp > 0) return;
    p.down = HEAL; p.hp = 1; p.fx?.break?.(); p.fx = null; this.broke++; this.lean = p.kind === 'leg' || p.kind === 'side' ? (p.i ? -1 : 1) : this.lean; const T = c.fight; C.number(c, WORDS[p.kind], 'stagger'); C.sound('giant_break', c); C.shake(0.45, 0.35); C.hitstop(0.1); C.g.bus.emit('giant:break', { actor: c, place: p.kind, by: from });
    if (T.stagT <= 0 && !T.immune) { if (T.act && !T.act.finisher) C.endAction(T.act); if (!T.act) { T.flinchT = Math.max(T.flinchT, 0.85); c.stop?.(); C.play(c, 'hit'); } C.lean(c, T.stagMax * (big ? 0.24 : 0.3)); }
  }
  /** It goes down: the big moment of the fight. */
  /** The class to strike it with: one of the three in your hand if you have it, else the first that beats it. */
  foil() { const C = this.C, R = C.g.rings, mine = C.clsOf(this.c); let b = null, m = 1.01; for (const u of R?.equipped || []) { const r = u && R.get?.(u), q = r && C.g.data.byId[r.id]?.cls, e = q ? C.matchup(q, this.c) : 0; if (e > m) { m = e; b = q; } } if (b) return b; for (const q in C.g.data.classes || {}) if (C.matchup(q, this.c) > 1.01) return q; return mine; }
  fall(time) { const C = this.C, c = this.c; this.fallT = time; C.slow(0.26, 0.85); C.sound('topple', c); C.g.bus.emit('topple', { actor: c, time }); C.later(0.42, () => { if (c.fight.stagT <= 0) return; C.g.fx?.stamp?.(c.pos, { size: c.size || 7, cls: c.cls, power: 1.6 }); C.sound('slam', c); C.shake(0.7, 0.6); C.hitstop(0.12); }); }

  /** Its own blows among the others: how well does each fit right now? */
  score(m, t, d) {
    const C = this.C, c = this.c, K = m.K, off = Math.abs(angDiff(c.yaw, Math.atan2(t.pos.x - c.pos.x, t.pos.z - c.pos.z))), below = d < 0 && C.fitsUnder(t, c); if (K === FLOP) return below && this.underT > 1.6 ? 3.2 : 0; if (K === SWEEP) return below ? 0 : d < SWEEP.far * 0.5 ? (off > 1.1 ? 2.6 : 0.95) : 0.15; return below ? 1.1 : d < K.far ? (off > 1.1 ? 1.9 : 1.15) : 0.4;
  }
  /** Its blows take turns with those of its kind in the fixed strings of a boss. */
  weave(list, kindOf) { return list.map((s, i) => { const l = s.slice(), j = i % 2 ? l.length - 1 : 0, at = kindOf(l[j]).role === 'melee' || kindOf(l[j]).role === 'close' ? j : l.findIndex((m) => kindOf(m).role === 'melee'); if (at >= 0) l[at] = this.moves[i % 2]; return l; }); }

  update(dt) {
    const C = this.C, c = this.c, T = c.fight, t = T.brain?.target, on = C.alive(c) && T.brain?.mode === 'fight' && !T.immune && c.team !== C.g.player.team; if (this.rideRest > 0) this.rideRest -= dt; this.underT = t && C.fitsUnder(t, c) && C.room(c, t) < 0 ? this.underT + dt : Math.max(0, this.underT - dt * 2); this.live = on || (this.live && T.stagT > 0);
    if ((this.markT = (this.markT || 0) - dt) <= 0) { this.markT = 0.25; this.choose(on); } for (const p of this.places) { if (p.down > 0) { p.down -= dt; continue; } if (on && p.show && !p.fx && C.g.fx?.weakspot) { this.spot(p); p.fx = C.g.fx.weakspot(c, { pos: () => this.spot(p), radius: p.r * 0.5, cls: this.foil() }); p.fx?.set?.(1 - p.hp); } else if ((!on || !p.show) && p.fx) { p.fx.stop?.(); p.fx = null; } }
    this.sit = Math.max(0, this.sit - dt / 1.2); const want = T.stagT > 0.7 ? 1 : 0, k = (this.k = damp(this.k, want, want ? 7 : 3.4, dt)), b = c.body; if (b && (k > 0.002 || this.sit > 0 || this.bent)) { const e = smooth(0, 1, k), drop = c.low && c.medium !== 'water' ? Math.max(0, (c.float || 0) - C.girth(c) * 0.7) : 0; /* who swims in the air comes down with its belly on the ground */ T.sunk = drop * e; const s = Math.sin(Math.min(1, this.sit * 1.6) * 1.57), H = c.height || 5; b.rotation.z = this.lean * e * (this.legs ? 0.42 : 0.55); b.position.y = drop ? -drop * e : -H * (e * (this.legs ? 0.16 : 0.05) + s * (this.legs ? 0.2 : 0)); this.bent = k > 0.002 || this.sit > 0; if (!this.bent) { b.rotation.z = 0; b.position.y = 0; T.sunk = 0; } }
    if (on && this.told < 3 && c.fight.brain.target === C.me) this.hint(dt);
  }
  /** Only the marks that help you right now: the nearest place you can reach, and one more; everything when it lies on the ground. */
  choose(on) {
    const C = this.C, me = C.me, ride = me?.fight?.ride?.on === this.c, up = me ? C.foot(me) + C.tall(me) * 1.2 + 3 : 0; for (const p of this.places) p.was = p.show; for (const p of this.places) p.show = false; if (!on || !me) return; let left = this.fallen ? 3 : 2;
    while (left-- > 0) { let b = null, m = 1e9; for (const p of this.places) { if (p.show || p.down > 0) continue; if (ride ? p.kind !== 'back' : false) continue; const q = this.spot(p); if (!ride && !this.fallen) { if (p.kind === 'back') { if (!canRide(C, me, this.c) || C.room(me, this.c) > 6) continue; } else if (p.kind === 'belly') { if (!C.fitsUnder(me, this.c) || C.edge(this.c, me.pos.x, me.pos.z) > 1.5) continue; } else if (q.y - p.r > up || (p.kind === 'leg' && this.places.some((o) => o !== p && o.kind === 'leg' && o.show))) continue; } const d = hyp(me.pos.x - q.x, me.pos.z - q.z) - (p.was ? 1.2 : 0); if (d < m) { m = d; b = p; } } if (!b) return; b.show = true; }
  }
  /** Three short words of advice in the first fights against something huge, one after the other. */
  hint(dt) {
    const C = this.C, S = (C.giantTips ||= { n: 0, wait: 2 }), me = C.me, W = [this.legs ? 'Strike the shining leg. Stand between its legs when it swings its tail!' : 'Strike the shining places on its sides!', 'Jump and strike beside a giant to leap on its back.', 'Break the weak places and it topples.']; if (S.n >= W.length || this.told >= W.length) { this.told = 3; return; } if ((S.wait -= dt) > 0 || C.room(me, this.c) > 9) return; S.wait = 9; if (S.n === 1 && !canRide(C, me, this.c, true)) S.n++; C.g.ui?.hint?.('giant', S.n === 0 ? (this.legs ? 'a' : 'a2') : S.n === 1 ? 'b' : 'c', W[S.n++], { cls: C.clsOf(this.c) });
  }
  dispose() { for (const p of this.places) { p.fx?.stop?.(); p.fx = null; } const b = this.c.body; if (b && this.bent) { b.rotation.z = 0; b.position.y = 0; this.bent = false; if (this.c.fight) this.c.fight.sunk = 0; } this.live = false; if (this.rider) this.C.leapOff(this.rider, 'off'); }
}

/** The highest place of the back between shoulders and hips. */
function backOf(C, c, out) { const b = (c.tier || 0) < 2 ? c.view?.bone?.('spine') : null, H = C.tall(c), y0 = C.foot(c), f = -0.06 * (c.size || 5); if (b) { b.getWorldPosition(out); if (Number.isFinite(out.x) && flat(out, c.pos) < (c.size || 5)) { out.y = Math.min(out.y + C.girth(c) * 0.62, y0 + H); return out; } } return out.set(c.pos.x + Math.sin(c.yaw || 0) * f, c.low ? c.pos.y + C.girth(c) * 0.8 : y0 + H * 0.66, c.pos.z + Math.cos(c.yaw || 0) * f); }
const canRide = (C, a, c, soon) => !!c && !!a && a !== C.g.player && isGiant(c) && (a.size || 9) < c.size * 0.4 && !a.fight?.ride && C.alive(c) && !c.fight?.r.flat && (soon || (!(c.fight.rideRest > C.time) && !c.fight.ridden));

/** Riding, mixed into class Combat. */
export const Riding = {
  canRide(a, c) { return canRide(this, a, c); },
  /** Up onto the back of a giant. Returns true when it worked. */
  leapOn(a, c) {
    if (!canRide(this, a, c)) return false; const T = a.fight, G = c.fight; if (T.act) this.endAction(T.act); T.push.set(0, 0, 0); T.ride = { on: c, t: 0, from: a.pos.clone(), len: RIDE, warned: false, dx: 0 }; G.ridden = a; if (G.giant) G.giant.rider = a; T.iT = Math.max(T.iT, 0.4); T.air = Math.max(T.air, 0.05); T.airV = 0; this.play(a, 'jump'); this.sound('dodge', a); this.number(a, 'On its back', 'perfect'); this.g.bus.emit('ride', { actor: a, on: c, state: 'up' }); return true;
  },
  /** Every frame while somebody sits up there. */
  riding(a, T, dt) {
    const R = T.ride, c = R.on, G = c.fight; if (!this.alive(c) || !this.alive(a) || T.held || T.stagT > 0) { this.leapOff(a, 'off'); return; } R.t += dt; backOf(this, c, V); const k = smooth(0, 0.34, R.t); V.y += Math.sin(Math.min(1, R.t / 0.34) * Math.PI) * 1.6; if (k < 1) V.lerpVectors(R.from, U.copy(V), k); else if (R.left < 0.9 && R.warned) V.x += Math.sin(this.time * 34) * 0.12;
    a.pos.copy(V); if (a.vel) a.vel.set(0, 0, 0); a.yaw = c.yaw; if (a.heading !== undefined) a.heading = a.yaw; T.air = Math.max(0.05, a.pos.y - this.g.world.groundAt(a.pos.x, a.pos.y, a.pos.z)); T.airV = 0; T.push.set(0, 0, 0); if (a === this.g.player.body) this.g.player.pos.copy(a.pos);
    if (G.stagT > 0) { R.len = Math.max(R.len, R.t + 1); return; } R.left = R.len - R.t; if (!R.warned && R.left < SHAKE) { R.warned = true; this.play(c, 'roar', { time: SHAKE }); this.sound('warn_hard', c); if (T.hands) this.number(a, 'Jump!', 'react'); } if (R.left <= 0) this.leapOff(a, G.hands ? 'off' : 'thrown'); /* a giant steered by a person has to shake by itself: a dodge */
  },
  leapOff(a, how = 'off') {
    const T = a.fight, R = T.ride; if (!R) return false; T.ride = null; const c = R.on, G = c.fight; if (G) { G.ridden = null; G.rideRest = this.time + 7; if (G.giant) G.giant.rider = null; } const y = c.yaw + (this.rng() < 0.5 ? 1.57 : -1.57), sharp = how === 'jump' && R.warned; T.airV = how === 'thrown' ? 5 : 6.5; T.air = Math.max(T.air, 0.05); const v = (how === 'thrown' ? 13 : 10) + this.girth(c) * 1.6; T.push.set(Math.sin(y) * v, 0, Math.cos(y) * v);
    if (how === 'thrown') { this.hit(c, a, { power: 15, cls: this.clsOf(c), kind: 'throw', stag: 12, kb: 0, sure: true, name: 'Shaken off' }); } else { T.iT = Math.max(T.iT, 0.45); this.play(a, 'jump'); this.sound('dodge', a); if (sharp) { T.counterT = 2.4; this.number(a, 'Perfect leap', 'perfect'); this.sound('perfect_dodge', a); a.energy = Math.min(a.maxEnergy, a.energy + 12); this.answer(a, 'onPerfectDodge', c); } } this.g.bus.emit('ride', { actor: a, on: c, state: how === 'thrown' ? 'thrown' : 'off' }); return true;
  },
  /** Tail or neck in a wide half circle: everything between inner and outer is hit. Close to a giant on legs nothing passes. */
  mow(A, o) { const a = A.actor, y = Math.atan2(A.dir.x, A.dir.z); for (const b of this.foes(a, o.outer + 14, [])) { const x = b.pos.x - a.pos.x, z = b.pos.z - a.pos.z, d = hyp(x, z), e = this.ext(b, -x, -z); if (d - e > o.outer || !this.level(a, b) || this.hop(b) || b.fight?.ride) continue; if (d < o.inner && this.fitsUnder(b, a)) continue; if (d > 0.5 && Math.abs(angDiff(y, Math.atan2(x, z))) > o.half + Math.asin(clamp(e / d))) continue; this.strike(A, b, { power: o.power }); } },
};
