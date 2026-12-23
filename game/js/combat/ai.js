// The fighting brain. It never moves bones or counts damage: it looks, decides where to stand, picks a move that fits the moment and then leaves an opening. One brain serves wild creatures, companions, rivals in team battles and bosses.
// While it is in charge creature.brain is this object; when the fight is over it is null and the creature's own mind takes over again. All luck comes from the match (combat.rng), so the same seed gives the same choices.
import * as THREE from 'three';
import { clamp, angDiff, dampAng } from '../util.js';
import { kindOf, loadoutFor, movesOf, inside } from './moves.js';
import { reactionFor } from './reactions.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
// gap = pause between turns, chain = chance to follow up at once, dodge / guard = chance to answer an attack it can see, back = chance to step away after its turn, ring = how far out it likes to circle, tired = how long it stands open after its turn
export const TEMPER = {
  calm: { gap: [0.7, 1.25], chain: 0.26, dodge: 0.12, guard: 0.28, back: 0.3, ring: 1, tired: 1.05 }, curious: { gap: [0.55, 1.1], chain: 0.34, dodge: 0.26, guard: 0.1, back: 0.42, ring: 1.15, tired: 1 }, proud: { gap: [0.6, 1], chain: 0.46, dodge: 0.07, guard: 0.32, back: 0.08, ring: 0.9, tired: 1.1 },
  fierce: { gap: [0.3, 0.75], chain: 0.58, dodge: 0.1, guard: 0.05, back: 0.06, ring: 0.8, tired: 1 }, shy: { gap: [0.7, 1.35], chain: 0.2, dodge: 0.36, guard: 0.1, back: 0.68, ring: 1.3, tired: 0.9 },
};
const HIGH = ['bite', 'slash', 'slam', 'charge', 'dash', 'grab', 'burst', 'wave', 'trap', 'pool']; // cannot reach someone high in the air

const SOAR = ['slam', 'burst', 'beam', 'volley', 'wave']; // a flyer climbs while it gathers these

export class Brain {
  constructor(C, c, o = {}) {
    this.C = C; this.c = c; this.R = () => C.rng(); this.mode = 'calm'; this.st = 'size'; this.t = 0; this.gap = 0; this.target = null; this.home = c.pos.clone(); this.side = this.R() < 0.5 ? -1 : 1; this.sideT = C.rnd(1.5, 3); this.last = null; this.uses = {}; this.links = 0; this.was = null; this.lost = 0; this.pokes = 0; this.lookT = C.rnd(4, 7); this.airT = C.rnd(4, 8); this.up = true; this.plan = null; this.queue = []; this.orders = null; this.seen = null; this.near = 0; this.hits = 0; this.stay = false;
    const d = c.data || {}, p = TEMPER[c.nature?.temper || d.temper] || TEMPER.calm, lv = c.level || 1; this.p = p; this.temper = c.nature?.temper || d.temper || 'calm'; this.ease = clamp(1.3 - lv * 0.011, 0.84, 1.3); this.bold = clamp(0.45 + lv * 0.018, 0.45, 1.1); this.mul = { gap: 1, chain: 0, links: 1 }; this.moves = null; this.skill = o.skill ?? null;
    if (this.skill !== null) { this.ease = 1.35 - 0.55 * this.skill; this.bold = 0.6 + 0.9 * this.skill; this.mul.links = this.skill > 0.6 ? 2 : 1; } // a rival of a team battle: skill 0..1 instead of the level
  }
  get role() { return this.c.fight.role; }
  /** How far this body reaches, compared with one of ordinary size. */
  get s() { return this.C.reachOf(this.c); }
  far(K) { return K.giant ? K.far : K.role === 'melee' ? K.far * this.s : K.far * (1 + this.s) / 2; }
  get duel() { return this.c.fight.role === 'duel'; }
  get speed() { const c = this.c; return clamp((c.top || 4 + (c.data?.stats?.spd || 7) * 0.7) * 0.7, 3.4, 9.5) * (c.fight.rage || 1); }
  kit() { const c = this.c, L = this.moves; if (L) return L; const up = c.fight?.risen, l = c.boss ? movesOf(c.data, up) : this.duel ? [...new Set([c.data?.moves?.[0], ...this.C.loadout(c)])].filter(Boolean) : movesOf(c.data, up).filter((m) => (m.stage || 1) <= Math.max(1, Math.min(3, c.stage || 3))); return (this.moves = [...new Set(l.map((m) => this.C.fit(m)))]); }

  // ---- when to fight -----------------------------------------------------------------------------------------
  provoke(target, sure) {
    const c = this.c, C = this.C; if (this.mode === 'fight') { if (target && target !== this.target && !this.stay && this.R() < 0.12) this.target = target; return; } if (!C.alive(c)) return;
    this.mode = 'fight'; c.brain = this; c.state = 'fight'; this.target = target || C.me; this.home.copy(c.pos); this.lost = 0; this.moves = null; c.calm?.(); c.stop?.(); c.lookAt?.(this.target); if (c.group && !c.boss) c.group.scare?.(c.pos, 0.8);
    if (c.boss || this.duel) { this.st = 'size'; this.gap = 0.7; return; } if (this.temper === 'shy' && !sure) { this.go('back', 1.3); this.gap = 1.1; } else { this.go('notice', this.temper === 'fierce' ? 0.6 : 0.85); C.play(c, 'roar', { time: 0.9 }); C.sound('roar_' + (c.cls || 'fire'), c); C.g.bus.emit('notice', { actor: c }); this.gap = C.rnd(0.2, 0.7) + Math.max(0, 9 - (c.level || 9)) * 0.3; /* the first ones let you look around before they strike */ }
  }
  relax() { const c = this.c; this.mode = 'calm'; this.target = null; this.orders = null; this.plan = null; this.queue.length = 0; if (c.brain === this) c.brain = null; c.lookAt?.(null); c.stop?.(); if (c.fight) { if (c.fight.act) this.C.endAction(c.fight.act); c.fight.stag = 0; c.fight.guard = false; } if (c.alive !== false && c.state === 'fight') c.state = 'idle'; if (c.nature?.flies && !c.nature.P.hover) c.landNow?.(); }
  go(st, t = 1) { this.st = st; this.t = t; this.near = 0; this.rush = false; if (this.c.fight) this.c.fight.rushing = false; }

  // ---- frame -------------------------------------------------------------------------------------------------
  update(dt) { if (this.asleep) return; /* a boss that lets its arena do the talking */
    const c = this.c, C = this.C, T = c.fight; if (this.role === 'companion') return this.help(dt); if (this.duel) { if (this.mode !== 'fight') { const t = C.nearestFoe(c, 80); if (t) this.provoke(t, true); return; } } else if (this.mode !== 'fight') return this.rest(dt);
    if (c.brain !== this) c.brain = this; if (!this.choose(dt)) { this.relax(); return; } const t = this.target, d = this.dist(t);
    if (!c.boss && !this.duel && !this.stay) { this.lost = d > 42 || (flat(c.pos, this.home) > 90 && c.fight.hurtT > 8) ? this.lost + dt : 0; if (this.lost > 4) { this.relax(); return; } }
    if (T.ride) { this.rides(dt, T); return; } if (this.was && !T.act) { this.was = null; this.after(); } if (T.act) { this.was = T.act; this.air(dt); return; } if (C.stunned(c) || T.dodgeT < T.dodgeLen) return; if (C.g.rings?.busy && !C.match) { c.stop?.(); return; }
    this.t -= dt; this.gap -= dt; if ((this.sideT -= dt) < 0) { this.sideT = C.rnd(1.6, 3.6); if (flat(c.pos, this.home) > 16) this.side = angDiff(Math.atan2(c.pos.x - t.pos.x, c.pos.z - t.pos.z), Math.atan2(this.home.x - t.pos.x, this.home.z - t.pos.z)) > 0 ? 1 : -1; else if (this.R() < 0.6) this.side = -this.side; const f = C.wayBack(c, t); if (f) this.side = f; /* nobody sneaks round behind the camera */ } this.air(dt); if (this.st !== 'notice' && this.answer(t, d)) return;
    if (this.st === 'size' && this.climb(t, d)) return; const f = this[this.st + 'ing']; if (f) f.call(this, dt, t, d); else this.sizeing(dt, t, d);
  }
  /** On the back of a giant: strike as fast as you can, and be gone before it shakes you off (a clever one is, most of the time). */
  rides(dt, T) { const C = this.C, R = T.ride; if (!T.act && (this.rideT = (this.rideT ?? 0) - dt) <= 0) { this.rideT = 0.34; C.basic(this.c, { target: R.on }); } if (R.warned && !R.asked) { R.asked = true; if (this.R() < 0.62) C.later(0.45, () => { if (T.ride === R) C.leapOff(this.c, 'jump'); }); } }
  /** Small ones jump on the back of something huge now and then. */
  climb(t, d) { if (d > 3.5 || (this.climbT ?? 0) > this.C.time || !this.C.canRide(this.c, t)) return false; this.climbT = this.C.time + this.C.rnd(5, 9); return this.R() < 0.4 && this.C.leapOn(this.c, t); }
  /** Keeps a living target. Wild creatures look at the leader most of the time and at the helper now and then; duellists go for whoever is close and weak against them. */
  choose(dt) {
    const C = this.C, c = this.c, me = C.me; if (this.duel) { if (!C.alive(this.target) || (this.lookT -= dt) <= 0) { this.lookT = C.rnd(2.5, 5); let b = null, bs = 1e9; for (const q of C.foes(c, 90, [])) { const s = flat(q.pos, c.pos) / (0.6 + 0.4 * C.matchup(c.cls, q)) + (q.hp / q.maxHp) * 6; if (s < bs) { bs = s; b = q; } } this.target = b; c.lookAt?.(b); } return !!this.target; }
    if (this.stay && C.alive(this.target)) return true; if (!C.alive(this.target) || (this.target === C.g.player && me !== this.target)) { this.stay = false; this.target = C.alive(me) ? me : null; } if (!this.target) return false;
    if ((this.lookT -= dt) <= 0) { this.lookT = C.rnd(4, 8); const h = C.g.rings?.companion; this.target = h && C.alive(h) && h !== me && this.R() < (me === C.g.player ? 0.38 : 0.2) ? h : me; c.lookAt?.(this.target); } return true;
  }
  dist(t) { return this.C.room(this.c, t); }
  rest(dt) { // calm: the creature's own mind is in charge; test-field creatures without one react to someone walking up
    const c = this.c; if (c.hp < c.maxHp && c.fight.hurtT > 6) c.hp = Math.min(c.maxHp, c.hp + c.maxHp * 0.08 * dt); if (c.mind || !c.wild) return; const me = this.C.me, d = this.dist(me); const H = this.C.g.creatures.hostility; let hot = (this.temper === 'fierce' && d < 13) || (this.temper === 'proud' && d < 6); if (typeof H === 'function') { if (d < 26 && (this.askT = (this.askT ?? 0) - dt) <= 0) { this.askT = 0.7; this.anger = +H.call(this.C.g.creatures, c.pos, c) || 0; } hot = d < 4 + 20 * (this.anger || 0) && (this.anger || 0) > 0.45; } if (this.C.alive(me) && hot) { this.pokes += dt; if (this.pokes > 0.6) { this.pokes = 0; this.provoke(me, true); } } else this.pokes = 0;
  }
  /** Flying creatures swap between circling overhead and standing on the ground, so close fighters get their turn too. */
  air(dt) { // it fights at a height you can reach, rises only to gather a special attack, and comes down quickly from where it soared before
    const c = this.c, A = c.fight.act; if (!c.nature?.flies || !c.fly) return; this.airT -= dt; if (this.airT <= 0 && !A) { this.up = !this.up; this.airT = this.up ? this.C.rnd(5, 8) : this.C.rnd(7, 11); }
    const low = clamp(Math.min(1 + (c.size || 2) * 0.14, (this.target?.height || 1.6) + 1.3), 0.9, 2.6), rise = this.up && A?.phase === 'wind' && SOAR.includes(A.move.kind); if (this.up) c.fly(rise ? low + 1.6 + (c.size || 2) * 0.22 : low); else c.landNow?.();
    if (rise || c.medium !== 'air' || !c.vel) return; const over = c.pos.y - Math.max(c.ground ?? -1e6, c.water ?? -1e6) - (this.up ? low : 0); if (over > 1.2 && over < 200) c.vel.y = Math.min(c.vel.y, -clamp(over * 1.6, 3, 16));
  }

  // ---- states ------------------------------------------------------------------------------------------------
  noticeing(dt, t) { this.face(t, dt); this.c.stop?.(); if (this.t <= 0) this.go('size', 1); }
  sizeing(dt, t, d) { // circle at a comfortable distance and wait for the moment
    const c = this.c, want = this.comfort(); if (this.gap <= 0 && this.myTurn(t)) { if (this.strings?.length && (this.turnN = (this.turnN || 0) + 1) % 2 === 0) { this.perform(this.strings[this.stringN = ((this.stringN ?? -1) + 1) % this.strings.length]); return; } const m = this.pick(t, d); if (m) { this.plan = m; this.go('close', 2.4); return; } this.gap = 0.3; }
    if (this.p.guard > 0.2 && !c.boss && d < 5 * this.s && this.R() < dt * 0.05) { this.raise(0.9); return; } this.circle(t, d, want, 0.5);
  }
  closeing(dt, t, d) { // walk into range of the chosen move, then do it
    const c = this.c, m = this.plan, K = kindOf(m), set = this.queue.length > 0 || this.scripted; if (!m || (!set && !this.C.ready(c, m))) { this.plan = null; this.go('size'); return; } const s = this.s, far = K.giant ? K.far * 0.7 : K.role === 'melee' ? Math.min(K.far, 3) * s : this.far(K) * 0.92, low = this.tooHigh(t) && HIGH.includes(m.kind);
    if (K.role === 'self' || (d <= far && !low)) { if (d < K.near * 0.5 && K.role !== 'any' && K.role !== 'self' && this.near < 0.8 && !set) { this.near += dt; this.away(t, 6 * s, 0.75); return; } if (K.giant || this.face(t, dt) < 0.5 || this.near > 1.4) { this.strike(m, t); return; } this.near += dt; c.stop?.(); return; }
    if (K.role === 'melee' && d > 5 * s && !this.rush && this.near === 0) { this.rush = true; this.t = 3.6; this.C.sound('rush', c); } this.c.fight.rushing = this.rush && d > 3 * s; // it comes running: light hits do not stop it now, so get out of the way or meet it with a heavy one
    if (this.t <= 0) { this.plan = null; const alt = this.pick(t, d, true); if (alt) { this.strike(alt, t); return; } this.gap = 0.25; this.go('size'); return; } this.walk(t.pos, this.rush ? 1.75 : K.role === 'melee' ? 1.15 : 0.95, far * 0.8 + flat(c.pos, t.pos) - d);
  }
  resting(dt, t) { this.c.stop?.(); if (this.t < this.tired * 0.35) this.face(t, dt * 0.6); if (this.t <= 0) { if (this.R() < this.p.back && this.dist(t) < 9 * this.s) this.go('back', this.C.rnd(0.6, 1.1)); else this.go('size'); } }
  backing(dt, t) { this.away(t, 8 * this.s, 0.85); if (this.t <= 0) this.go('size'); }
  guarding(dt, t) { const c = this.c, T = c.fight; c.stop?.(); this.face(t, dt); if (this.t <= 0 || T.guardLeft <= 0) { T.guard = false; this.gap = Math.min(this.gap, 0.15); this.go('size'); } }
  raise(t) { const T = this.c.fight; T.guard = true; T.guardT = this.duel && this.R() < (this.skill ?? 0.5) * 0.4 ? 0.05 : 0.5; T.guardLeft = Math.max(T.guardLeft, 0.6); this.C.play(this.c, 'guard', { time: t }); this.go('guard', t); }

  strike(m, t, quick) { if (m.kind === 'shield' || m.kind === 'heal') this.wallAt = this.C.time + (this.duel ? 12 : 26);
    const set = this.queue.length > 0 || this.scripted, a = this.C.start(this.c, m, { target: t, quick: quick || (set && this.step > 0), free: set, cool: set }); this.plan = null; if (!a) { this.gap = 0.3; this.queue.length = 0; this.scripted = false; this.go('size'); return false; }
    if (set) { this.step++; if (!this.queue.length) { a.open = true; a.rec *= 1.5; } } this.last = m.id; this.uses[m.id] = (this.uses[m.id] || 0) + 1; this.was = a; this.stepped = !!a.blink; this.go('size'); return true;
  }
  /** A fixed string of moves: always the same order, a short breath between them and a long opening after the last. Learn it, then punish it. */
  perform(list) { this.queue = list.slice(1); this.scripted = true; this.step = 0; this.plan = list[0]; this.go('close', 2.4); }
  after() { // the action is over: follow up at once, or show it is tired
    const c = this.c, C = this.C, t = this.target, T = c.fight; if (this.queue.length && t && !C.stunned(c)) { this.plan = this.queue.shift(); this.scripted = true; this.go('close', 1.3); return; } const ended = this.scripted; this.scripted = false;
    if (!ended && t && this.stepped) { this.stepped = false; const m = this.pick(t, this.dist(t), true); if (m && this.strike(m, t)) return; }
    const chain = clamp((this.p.chain * this.bold + this.mul.chain) * (c.hp / c.maxHp < 0.3 ? 1.35 : 1), 0, 0.92); if (!ended && t && this.links < this.mul.links && this.R() < chain && !C.stunned(c)) { const m = this.pick(t, this.dist(t), true); if (m && kindOf(m).role !== 'self') { this.links++; if (this.strike(m, t, true)) return; } }
    this.links = 0; const end = c.hp / c.maxHp < 0.3 && !c.boss ? 0.75 : 1; this.tired = C.rnd(0.45, 0.8) * this.p.tired * (c.boss ? (ended ? 1.9 : 1.25) : 1) * this.ease * (this.duel ? 0.6 : 1); this.gap = (C.rnd(...this.p.gap) * this.ease * this.mul.gap + this.tired * 0.3) * (c.status?.charm ? 1.5 : 1) * (c.status?.dazzle ? 1.3 : 1) * end; T.guard = false; this.go('rest', this.tired);
  }

  // ---- choices -----------------------------------------------------------------------------------------------
  tooHigh(t) { return this.C.foot(t) - this.C.foot(this.c) > this.C.tall(this.c) + 2.2; }
  comfort() { let far = 0, n = 0; for (const m of this.kit()) { const r = kindOf(m).role; if (r === 'far') far++; if (r !== 'self') n++; } return (3.6 + 4.6 * (n ? far / n : 0.4)) * this.p.ring * (this.up && this.c.flying ? 1.3 : 1) * Math.sqrt(this.s); }
  myTurn(t) { if (this.c.boss || this.duel) return true; let n = 0; for (const o of this.C.fighters) if (o !== this.c && o.team === this.c.team && o.fight.act && o.fight.act.target === t) n++; return n === 0 || this.R() < 0.01; }
  pick(t, d, now) {
    const c = this.c, C = this.C, T = c.fight, hp = c.hp / c.maxHp, high = this.tooHigh(t), G = T.giant; let best = null, bs = 0.12; for (const m of this.kit()) {
      if (!C.ready(c, m)) continue; const K = kindOf(m), far = this.far(K); let s = 1; if (K.role === 'melee') s = d <= far ? 1.35 : d < far + 6 ? 0.9 : 0.35; else if (K.role === 'far') s = d >= K.near && d <= far ? 1.15 : d < K.near ? 0.4 : 0.2; else if (K.role === 'close') s = d >= K.near * 0.8 && d <= far ? 1.3 : 0.15; else if (K.role === 'mid') s = d <= far ? 1.2 : 0.3; else if (K.role === 'any') s = d <= far ? 0.95 : 0.2; if (G && d < 0 && C.fitsUnder(t, c) && K.role !== 'self') s *= 0.35;
      if (m.kind === 'heal') s = this.C.time < (this.wallAt || 0) ? 0 : hp < 0.35 ? 1.9 : hp < 0.6 ? 0.9 : 0; else if (m.kind === 'shield') s = T.shield || this.C.time < (this.wallAt || 0) ? 0 : hp < 0.75 ? 0.75 : 0.3; else if (m.kind === 'buff') s = T.buffT > 0 ? 0 : 0.8; else if (m.kind === 'dash' && !(m.power > 0)) s = now ? 0 : d > 5 ? 0.85 : T.hurtT < 1.5 ? 0.8 : 0.2; else if (m.kind === 'grab' && t.fight?.guard) s *= 2; if (now && (K.role === 'self' || d > far || d < K.near * 0.5)) s *= 0.1;
      if (high && HIGH.includes(m.kind)) s *= 0.05; if (m.id === this.last) s *= 0.35; if (this.duel && m.power > 0) { if (reactionFor(t, c.cls, K.heavy)) s *= 1 + (this.skill ?? 0.5); if (t.fight?.stagT > 0) s *= 1 + m.power / 40; } s *= C.rnd(0.65, 1.35) / (1 + 0.12 * (this.uses[m.id] || 0)); if (s > bs) { bs = s; best = m; }
    } if (G) for (const m of G.moves) { if (!C.ready(c, m)) continue; const s = G.score(m, t, d) * C.rnd(0.75, 1.25) * (m.id === this.last ? 0.45 : 1); if (s > bs) { bs = s; best = m; } } return best;
  }
  /** Sees an attack coming: steps aside or raises its guard. Once per attack, and not every time. */
  answer(t, d) {
    const c = this.c, C = this.C, T = c.fight; if (this.duel && this.sidestep(this.skill ?? 0.5)) return true; const a = t.fight?.act; if (!a || a === this.seen || a.phase === 'rec' || c.boss) return false; this.seen = a; if (d > (a.K.role === 'far' || a.role === 'human' ? 16 : 6 * (a.s || 1))) return false; const r = this.R(), k = this.bold * (this.st === 'rest' ? 0.25 : 1) * (a.basic && !a.last ? 0.35 : 1) * (1 + 0.35 * Math.min(4, Math.max(0, (t.fight.same || 0) - 6))); /* it has learned these strikes */
    if (r < this.p.dodge * k && T.dodgeCool <= 0) { const y = Math.atan2(c.pos.x - t.pos.x, c.pos.z - t.pos.z) + this.side * (d < 3 ? 0.9 : 1.4); V.set(Math.sin(y), 0, Math.cos(y)); C.dodge(c, V, { len: 4 + C.girth(c), safe: 0.26 }); this.gap = Math.min(this.gap, 0.35); this.go('size'); return true; }
    if (r > 1 - this.p.guard * k && d < 6 && T.guardLeft > 0.4 && this.st !== 'rest') { this.raise(C.rnd(0.7, 1.2)); return true; } return false;
  }
  /** Steps out of a warned place just before it is struck. */
  sidestep(skill) {
    const c = this.c, C = this.C; if (c.fight.dodgeCool > 0 || this.queue.length) return false; for (const z of C.danger) if (z.team !== (c.team || 'wild') && !z.calm && z.left < 0.5 && inside(z, c.pos.x, c.pos.z, 0.4)) { if (z.asked === c) continue; z.asked = c; if (this.R() < skill) { const y = Math.atan2(c.pos.x - z.x, c.pos.z - z.z) + (z.shape === 'circle' ? 0 : this.side * 1.3); V.set(Math.sin(y), 0, Math.cos(y)); C.dodge(c, V, { len: 4.5, safe: 0.25 }); return true; } } return false;
  }
  hurt(from, n, o) { if (!from) return; this.hits++; if (this.mode !== 'fight') { this.provoke(from); return; } if (this.c.boss && !o.tick && this.st === 'rest' && this.hits > 10) { this.hits = 0; const m = this.kit().find((q) => (q.kind === 'burst' || q.kind === 'slam') && this.C.ready(this.c, q)); if (m && this.target) this.strike(m, this.target); } if (this.st === 'guard') this.t = Math.max(this.t, 0.3); }
  flinched() { this.plan = null; this.queue.length = 0; this.scripted = false; this.links = 0; if (this.p.back > 0.4 && this.R() < 0.5 && this.target && this.dist(this.target) < 7 * this.s) this.go('back', 0.8); else this.go('size'); this.gap = Math.min(this.gap, 0.6); }
  rise() { this.plan = null; this.queue.length = 0; this.scripted = false; this.links = 0; this.go(this.target && this.dist(this.target) < 6 ? 'back' : 'size', 0.7); this.gap = 0.4; }

  // ---- moving ------------------------------------------------------------------------------------------------
  walk(p, k, near = 0.8) { const c = this.c, s = c.fight ? this.C.moveScale(c) : 1; if (s <= 0) { c.stop?.(); return; } c.moveTo?.(p, Math.max(1.2, this.speed * k * Math.max(0.3, s)), { near }); }
  face(t, dt) { const c = this.c, y = Math.atan2(t.pos.x - c.pos.x, t.pos.z - c.pos.z), off = Math.abs(angDiff(c.yaw, y)); if (c.goal) c.stop?.(); if (c.turnTo) c.turnTo(t.pos); { const was = c.yaw, m = this.C.turnCap(c) * dt; c.yaw = was + clamp(angDiff(was, dampAng(was, y, 7, dt)), -m, m); } if (c.heading !== undefined) c.heading = y; return off; }
  circle(t, d, want, k) { const c = this.c, y = Math.atan2(c.pos.x - t.pos.x, c.pos.z - t.pos.z), r = want + flat(c.pos, t.pos) - d, a = y + this.side * (d > want * 1.6 ? 0.12 : 0.55), q = d < want * 0.55 ? 1.15 : 1; V.set(t.pos.x + Math.sin(a) * r * q, t.pos.y, t.pos.z + Math.cos(a) * r * q); this.walk(V, d > want * 1.7 ? 0.9 : k, 0.5); }
  away(t, r, k) { const c = this.c, y = Math.atan2(c.pos.x - t.pos.x, c.pos.z - t.pos.z) + this.side * 0.5; V.set(c.pos.x + Math.sin(y) * r, c.pos.y, c.pos.z + Math.cos(y) * r); this.stayHome(V, r); this.walk(V, k, 0.8); }
  /** The fight should stay about where it began: steps away bend back towards that place. */
  stayHome(p, r) { if (this.stay) return; const h = this.home, c = this.c, d = flat(c.pos, h); if (d < 14) return; const k = clamp((d - 14) / 16, 0, 0.85); p.x += ((h.x - c.pos.x) / d * r - (p.x - c.pos.x)) * k; p.z += ((h.z - c.pos.z) / d * r - (p.z - c.pos.z)) * k; }

  // ---- fighting beside the player ----------------------------------------------------------------------------
  order(m, t) { this.orders = { m, t: t || this.target, left: 3.2 }; this.C.g.bus.emit('order', { actor: this.c, move: m }); this.C.sound('order', this.C.g.player); }
  help(dt) {
    const c = this.c, C = this.C, T = c.fight, p = C.g.player, lock = p.lockTarget, o = this.orders; let t = o?.t && C.alive(o.t) ? o.t : lock && C.alive(lock) && (lock.boss || lock.fight?.brain?.mode === 'fight') ? lock : C.foe && C.alive(C.foe) ? C.foe : null;
    if (!t && !o) { if (c.brain === this) { c.brain = null; c.lookAt?.(null); c.stop?.(); this.mode = 'calm'; if (c.state === 'fight') c.state = 'idle'; if (c.nature?.flies && !c.nature.P.hover) c.landNow?.(); } return; }
    if (c.brain !== this) { c.brain = this; c.state = 'fight'; c.calm?.(); c.stop?.(); this.gap = C.rnd(0.5, 1.2); } this.mode = 'fight'; if (this.target !== t) { this.target = t; c.lookAt?.(t); } if (T.ride) { this.rides(dt, T); return; } if (T.act || C.stunned(c) || T.dodgeT < T.dodgeLen) return; this.gap -= dt; this.t -= dt; this.air(dt); if ((this.sideT -= dt) < 0) { this.sideT = C.rnd(2, 4); this.side = -this.side; } if (this.sidestep(0.62)) return;
    if (o) { o.left -= dt; const K = kindOf(o.m), d = t ? this.dist(t) : 0; if (o.left <= 0 || !C.ready(c, o.m)) this.orders = null; else if (K.role === 'self' || !t || d <= Math.min(this.far(K), 24) * 0.9) { if (t) this.face(t, dt); C.start(c, o.m, { target: t }); this.orders = null; this.gap = C.rnd(1.6, 2.4); return; } else { this.walk(t.pos, 1.15, this.far(K) * 0.6 + flat(c.pos, t.pos) - d); return; } }
    if (!t) return; const d = this.dist(t); if (flat(c.pos, p.pos) > 26 + (c.size || 0) + (C.me.size || 0) * 0.5 && d > 12) { this.walk(p.pos, 1.1, 4); return; }
    if (this.gap <= 0) { const m = this.plan || (this.plan = this.friendly(t, d)); if (!m) { this.gap = 0.6; return; } const K = kindOf(m); if (this.climb(t, d)) { this.plan = null; this.gap = C.rnd(1, 2); return; } if (K.role === 'self' || d <= (K.role === 'melee' ? 2.8 * this.s : this.far(K) * 0.9)) { this.face(t, dt); C.start(c, m, { target: t }); this.last = m.id; this.plan = null; this.gap = C.rnd(2.2, 3.4); return; } if (this.gap < -3) { this.plan = null; this.gap = 0.5; } this.walk(t.pos, 0.95, 1.4 + flat(c.pos, t.pos) - d); return; }
    // the waiting place: a loose line beside you, a step ahead, everyone on a side of their own
    const me = C.me, y = Math.atan2(t.pos.x - me.pos.x, t.pos.z - me.pos.z), sx = Math.cos(y), sz = -Math.sin(y); if (!this.lane) { this.lane = (c.pos.x - me.pos.x) * sx + (c.pos.z - me.pos.z) * sz >= 0 ? 1 : -1; for (const o of C.fighters) if (o !== c && o !== me && o.team === c.team && o.fight.brain?.lane === this.lane) { this.lane = -this.lane; break; } }
    const E = C.girth(c) + C.girth(me) + 1.2 + Math.min(1.6, C.nose(c) + C.nose(me)), cam = p.cam?.frameW > 0.5 ? p.cam.sideSign : 0; let w = this.lane * (E * 1.1 + 0.8), k = Math.min(1.6 + C.girth(c), flat(t.pos, me.pos) * 0.4); if (cam) { /* the view stands on one side of you: both friends stand on the other side, one ahead, one behind, in the picture and never before the lens */ const f = this.lane > 0 ? [0.95, 0.75] : [0.95, -0.4]; w = cam * f[0] * E * 1.1; k = f[1] * E * 1.1; } V.set(me.pos.x + sx * w + Math.sin(y) * k, me.pos.y, me.pos.z + sz * w + Math.cos(y) * k); if (flat(V, c.pos) > 1.8) this.walk(V, flat(V, c.pos) > 6 ? 1.05 : 0.65, 0.9); else this.face(t, dt);
  }
  friendly(t, d) { const L = loadoutFor(this.c.data, Math.min(3, this.c.stage || 3), this.C.g.rings?.get?.(this.c.uid)?.moves, this.c.fight?.risen), first = this.c.data?.moves?.[0]; const keep = this.moves; this.moves = first && !L.includes(first) ? [first, ...L] : L; const m = this.pick(t, d); this.moves = keep; return m; }
}

/** Fixed attack strings for a boss, built once from its own moves. The same creature always knows the same strings. */
export function stringsFor(d, count, longest, rng) {
  const M = d?.moves || [], by = (...r) => M.filter((m) => r.includes(kindOf(m).role) && m.power > 0), near = by('melee'), far = by('far', 'mid'), rush = by('close', 'mid'), heavy = M.filter((m) => kindOf(m).heavy && m.power > 0); let n = Math.floor(rng() * 7); const of = (l, or) => { const L = l.length ? l : or.length ? or : M.filter((m) => m.power > 0); return L[n++ % L.length]; };
  const plans = [() => [of(far, rush), of(rush, near), of(near, far), of(heavy, near), of(near, heavy)], () => [of(near, rush), of(near, rush), of(heavy, far), of(far, near), of(rush, near)], () => [of(rush, near), of(near, far), of(near, heavy), of(far, rush), of(heavy, near)], () => [of(far, near), of(far, near), of(heavy, rush), of(rush, near), of(near, far)], () => [of(heavy, near), of(near, far), of(rush, far), of(near, heavy), of(far, heavy)]];
  const out = []; for (let i = 0; i < count; i++) { const l = plans[i % 5]().filter(Boolean); const k = Math.min(longest, 2 + (i % 3 === 2 ? 1 : 0) + (longest > 3 ? 1 : 0)); if (l.length) out.push(l.slice(0, Math.max(2, k))); } return out;
}
