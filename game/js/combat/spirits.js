// The spirits of the 168 rings. Aeonyx calls a ring out of his horns, the creature that lives in it appears in the light of its class, strikes ONCE with its own move, and then only its ring hangs there.
// Strike the ring free and it goes home as a friend: its light stays lit on your side. Every fight brings other creatures, but the group of rings that lights up tells you the class before.
//   new Spirits(boss)   .pick(cls, o) -> {d, m}   .call(cls, {pos, stay, quick, onDone}) -> Spirit   .live  all that are here   .hung  rings that hang and wait
// A Spirit is a fighter made of almost nothing: it takes strength, class rules and warnings from the boss, nobody can touch it while it strikes, and it leaves no ring to win.
import * as THREE from 'three';
import { clamp } from '../util.js';
import { kindOf } from './moves.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), NEAR = new Set(['slam', 'burst', 'slash', 'bite']), GOOD = new Set(['slam', 'burst', 'slash', 'bite', 'charge', 'dash', 'bolt', 'volley', 'beam', 'wave', 'rain']), TOP = 26, blows = new WeakMap();
/** The blows of a creature that a spirit can use: they hurt, and one of them is one clear thing. */
function bladesOf(d) { let L = blows.get(d); if (!L) { L = (d.moves || []).filter((m) => GOOD.has(m.kind) && m.power > 0).map((m) => ({ ...m, power: clamp(m.power, 16, TOP), cost: 0, cool: 1 })).sort((a, b) => b.power - a.power || (b.stage || 1) - (a.stage || 1)); blows.set(d, L); } return L; }
/** The blow that suits a distance. */
export function bladeOf(d, far = 6, ring = null) { const L = bladesOf(d), M = ring?.moves?.length ? L.filter((m) => ring.moves.includes(m.id)) : L, K = M.length ? M : L; return K.find((m) => (far < 6.5 ? NEAR.has(m.kind) : !NEAR.has(m.kind))) || K[0] || { id: 'spirit', name: 'Strike', kind: 'bolt', power: 20, cost: 0, cool: 1, range: 24, stage: 1 }; }

export class Spirits {
  constructor(B) { this.B = B; this.C = B.C; this.g = B.g; this.live = []; this.seen = new Set(); this.ahead = new Map(); }
  get hung() { let n = 0; for (const s of this.live) if (s.state === 'hang') n++; return n; }
  get acting() { for (const s of this.live) if (s.state === 'come' || s.state === 'strike') return true; return false; }
  /** A creature of this class that has not been here yet. near true|false: only one that strikes from close by, or only from afar. */
  pick(cls, near) {
    const D = this.g.data, all = (D.creatures || Object.values(D.byId)).filter((d) => d.cls === cls && !d.mythic && bladesOf(d).length), fits = (d) => near === undefined || NEAR.has(bladesOf(d)[0].kind) === near; let L = all.filter((d) => !this.seen.has(d.id) && fits(d)); if (!L.length) L = all.filter(fits); if (!L.length) L = all; if (!L.length) return null; const d = L[(this.C.rng() * L.length) | 0], B = bladesOf(d); return { d, m: B[B.length > 1 && this.C.rng() < 0.35 ? 1 : 0] };
  }
  /** Chooses the next one early, so that its model is there in time. */
  plan(cls) { const q = this.pick(cls); if (!q) return; this.ahead.set(cls, q); this.g.fx?.spiritReady?.([q.d.id]); }
  call(cls, o = {}) {
    const q = o.d ? { d: o.d, m: o.m || bladeOf(o.d) } : this.ahead.get(cls) || this.pick(cls, o.near); this.ahead.delete(cls); if (!q) return null; this.seen.add(q.d.id); const s = new Spirit(this.B, q.d, { ...o, move: q.m }); this.live.push(s); s.enter(); return s;
  }
  update(dt) { for (let i = this.live.length - 1; i >= 0; i--) { const s = this.live[i]; if (s.over) this.live.splice(i, 1); else s.update(dt); } }
  clear() { for (const s of this.live) s.leave(); this.live.length = 0; }
}

export class Spirit {
  constructor(B, d, o = {}) {
    this.B = B; this.o = o; this.data = d; this.id = d.id; this.name = d.name; this.cls = d.cls; this.real = o.real || null; this.level = B.c.level || 60; this.stage = o.real?.stage || 3; this.team = 'wild'; this.wild = false; this.move = o.move || bladeOf(d); this.nature = B.g.creatures?.nature?.(d.id) || null; const s = (this.size = o.real ? d.size || 2 : clamp(d.size || 2, 2.8, 9)); this.tall = 0.68; this.long = 1; this.radius = clamp(s * 0.24, 0.4, 2.2); this.height = Math.max(1, s * 0.65); this.pos = new THREE.Vector3(); this.vel = new THREE.Vector3(); this.yaw = o.yaw || 0; this.status = {}; this.energy = this.maxEnergy = 100; this.hp = this.maxHp = 100; this.alive = true; this.thin = !o.real; this.over = false; this.state = 'new'; this.t = 0; this.soft = 1; this.root = null; this.ring = null; this.double = null; if (o.pos) this.pos.copy(o.pos); else this.stand();
  }
  /** Where it appears: in your view, between him and you or a little beside, as far away as its blow needs. */
  stand() { const B = this.B, C = B.C, m = B.aim, c = B.c, L = B.arena, near = NEAR.has(this.move.kind), r = (near ? 3.6 : this.move.kind === 'charge' || this.move.kind === 'dash' ? 8 : 10.5) + this.radius + C.girth(m), to = Math.atan2(c.pos.x - m.pos.x, c.pos.z - m.pos.z); let best = -1e9; for (let i = 0; i < 9; i++) { const a = to + (i - 4) * 0.42 + C.rnd(-0.12, 0.12), x = m.pos.x + Math.sin(a) * r, z = m.pos.z + Math.cos(a) * r, out = hyp(x - L.pos.x, z - L.pos.z) - (L.radius - this.radius - 1), body = C.edge(c, x, z) - this.radius - 0.5, s = -Math.max(0, out) * 4 + Math.min(0, body) * 4 - Math.abs(i - 4 + (this.B.spirits?.live.length % 2 ? 1.6 : -1.6)) * 0.5; if (s > best) { best = s; this.pos.set(x, 0, z); } } B.ground(this.pos); this.yaw = Math.atan2(m.pos.x - this.pos.x, m.pos.z - this.pos.z); }
  get floor() { return this.B.g.world.groundAt(this.pos.x, this.pos.y + 2, this.pos.z); }
  play(n, o) { if (this.double) return this.double.play?.(n, o) || 0; this.look?.play?.(n, o); return 0.6; }
  stop() {} calm() {}
  lookAt() {}
  bonePos(n, out) { if (this.double?.bonePos) return this.double.bonePos(n, out); return out.set(this.pos.x + (n === 'head' ? Math.sin(this.yaw) * this.radius : 0), this.pos.y + this.height * (n === 'head' ? 0.8 : 0.55), this.pos.z + (n === 'head' ? Math.cos(this.yaw) * this.radius : 0)); }
  /** Strength comes from the one who called it. */
  arm() { const T = this.fight, F = this.B.c.fight; T.atk = F.atk * this.soft; T.harm = F.harm; T.def = F.def; T.rage = 1; T.tier = F.tier; T.dim = 1; }

  // ---- it comes, strikes once, and leaves its ring
  enter() {
    const B = this.B, C = B.C, g = B.g, fx = g.fx; C.addFighter(this, { team: 'wild', role: 'spirit' }); this.arm(); C.controller(this, this); this.state = this.real ? 'stray' : 'come'; this.t = 0; if (this.real) return; this.look = fx?.spirit?.(this.id, { pos: this.pos, yaw: this.yaw, cls: this.cls, size: this.size }) || null; this.root = this.look?.root || null; const from = B.crown(new THREE.Vector3(), this.id);
    fx?.beam?.(from, C.chest(this, new THREE.Vector3()), { cls: this.cls, width: 0.35, time: 0.35 }); fx?.burst?.(C.chest(this, V), { cls: this.cls, size: 1.6, power: 0.7 }); if (!this.look) fx?.shockwave?.(this.pos, { cls: this.cls, radius: this.radius + 1.5 }); C.sound('cast_' + this.cls, this, 0.8); C.sound('ring_select', this); C.number(this, `${this.name}: ${this.move.name}`, 'word');
  }
  blow(m, target) { const C = this.B.C; this.fight.cds[m.id] = 0; const A = C.start(this, m, { target, free: true, rate: this.o.rate || 1 }); return A; }
  /** Called by the fight for everybody who has a controller. */
  update(dt) {
    const C = this.B.C, T = this.fight; if (this.over || !T || this.stamp === C.time) return; this.stamp = C.time; this.t += dt; this.arm();
    if (this.state === 'come') { C.turnTo(this, this.B.aim, dt * 6); if (this.t > (this.o.quick ? 0.25 : 0.5)) { this.state = 'strike'; this.A = this.blow(this.move, this.B.aim); if (!this.A) this.hang(); } }
    else if (this.state === 'strike') { if (!T.act && this.t > 0.7) this.hang(); }
    else if (this.state === 'hang') this.sway(dt); else if (this.state === 'stray') this.think(dt);
    if (this.look?.root && this.state !== 'hang') { this.look.root.position.copy(this.pos); this.look.root.rotation.y = this.yaw; } const q = this.double; if (q) { q.pos.copy(this.pos); q.yaw = this.yaw; if (q.heading !== undefined) q.heading = this.yaw; }
  }
  think() {}
  /** The body goes out like a light; its ring stays in the air and can be struck. */
  hang() {
    const B = this.B, C = B.C, g = B.g; this.look?.stop?.(); this.look = null; this.root = null; if (!this.o.stay) { this.o.onDone?.(this); this.leave(); return; } this.state = 'hang'; this.t = 0; this.thin = false; this.radius = 1.15; this.height = 2.6; this.size = 2.4; this._hull = null; this.nature = null; if (this.fight.act) C.endAction(this.fight.act); C.addFighter(this, { team: 'wild', role: 'part' }); this.arm(); this.fight.stagMax = 1e9; this.hp = this.maxHp = Math.round(this.o.life || 100); this.o.onDone?.(this);
    try { this.ring = g.rings?.model?.(this.id, { stage: 3 }) || null; } catch (e) { this.ring = null; } if (this.ring) { this.ring.scale.setScalar(1.5); this.root = this.ring; g.scene.add(this.ring); } g.fx?.shockwave?.(this.pos, { cls: this.cls, radius: 3 }); const s = g.fx?.decal?.(this.pos, { cls: this.cls, radius: 1.6, time: 60, kind: 'ring' }); this.mark = typeof s === 'function' ? s : null; B.tell('ring', 'Its ring hangs there now. Strike it free, and it helps you.', this.cls, 'lore'); this.again = this.o.again || 11;
  }
  sway(dt) { const r = this.ring, still = this.B.still; if (r) { r.position.set(this.pos.x, this.floor + 1.6 + (still ? 0 : Math.sin(this.t * 1.8) * 0.14), this.pos.z); r.rotation.y += dt * (still ? 0.2 : 0.7) * (this.again < 1.2 ? 5 : 1); } if (!this.B.quietTime) this.again -= dt; }
  /** A ring that waits too long calls its creature once more. */
  wake() { const C = this.B.C; this.drop(); C.removeFighter(this); this.thin = true; const s = (this.size = clamp(this.data.size || 2, 2.8, 9)); this.radius = clamp(s * 0.24, 0.4, 2.2); this.height = Math.max(1, s * 0.65); this._hull = null; this.nature = this.B.g.creatures?.nature?.(this.id) || null; const hp = this.hp; this.stand(); this.enter(); this.o.life = Math.max(1, hp); }
  onFaint(by) { this.B.freed(this, by); this.leave(true); }
  drop() { const r = this.ring; if (r) { r.removeFromParent(); const u = r.userData; if (u.dispose) u.dispose(); else u.release?.(); this.ring = null; } this.mark?.(0.3); this.mark = null; }
  leave(freed) { if (this.over) return; this.over = true; this.alive = false; const C = this.B.C, g = this.B.g; this.look?.stop?.(); this.look = null; if (freed) g.fx?.shockwave?.(this.pos, { cls: this.cls, radius: 6 }); this.drop(); if (C.extra.has(this) || this.fight?.act) C.removeFighter(this); const q = this.double; if (q) { this.double = null; g.fx?.eyes?.(q, false); g.fx?.burst?.(C.chest(q, V), { cls: this.cls, size: 1.8, power: 0.9 }); q.dispose?.(); } this.root = null; }
}
export { bladesOf };
