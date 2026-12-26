// Vastaryn, the Far and the Near. One whole animal, always in one place; but for its blows there is no distance: it strikes into a gate in the air, and the blow, a shape of light, comes out of another gate beside you.
//   0 before     it never attacks first. It looks at you and measures you, until your first blow.
//   1 It Measures        its body lies far away. The rim of an opening shows 1.2 s before something comes through; then a claw, a sweep or a turning beam of light stays out for a moment: strike the light, and the creature feels it. Now and then a pair of openings lies on the ground: step in and you stand beside its body.
//   2 Up Is Down         for six seconds the ground lets go, three times. Hold on to a stone, or you fall upwards. And it folds the arena: the ring under your feet and the ring beside its body become the same place.
//   3 The Small Dark Point   a point no bigger than an apple pulls everything in for five seconds. When it is gone, the creature lies open there for eight.
// combat.boss carries more here:  begun, open [{x, z, r}] openings in the air, point null | {x, z, k}, flip null | {k 0..1, beat}.   Events: vastaryn:begin, vastaryn:out {kind}, vastaryn:flip {on}, vastaryn:point {on}, vastaryn:open {on}
// Openings are fx.opening(pos, normal, radius, {time, cls}) -> {root, link(other), close()}; without it a plain ring of this file stands there.
import * as THREE from 'three';
import { clamp, smooth } from '../util.js';
import { BossFight } from './boss.js';
import { Signs } from './signs.js';
import { Forms } from './forms.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), TAU = Math.PI * 2, flat = (a, b) => hyp(a.x - b.x, a.z - b.z);
export const SPACE = { rim: 1.2, first: 1.9, stay: 2.6, far: 9, dim: 0.45, more: 1.25, contact: 4, share: 0.035, doors: 7, beat: 2, pull: 5, open: 8 };
const NAME = { many: 'From Everywhere', fold: 'Everywhere Is Here', flip: 'The Ground Lets Go', point: 'The Small Dark Point' };

/** The light of a blow that has come through a gate: a fighter of its own as long as it is there. Every blow on it hurts the creature it belongs to. Never a piece of the body: that stands whole where it is. */
class Limb {
  constructor(B, kind, p, yaw, size) { const c = B.c; this.B = B; this.kind = kind; this.id = 'vastaryn_' + kind; this.name = B.info.name; this.cls = c.cls; this.data = { id: this.id, name: this.name, cls: c.cls, stages: [{ name: this.name }], moves: [] }; this.level = c.level || 60; this.team = 'wild'; this.wild = false; this.stage = 3; this.radius = size; this.height = 2.6; this.size = size * 2; this.tall = this.long = 1; this.pos = p; this.vel = new THREE.Vector3(); this.yaw = yaw; this.status = {}; this.energy = this.maxEnergy = 100; this.hp = this.maxHp = 1e6; this.alive = true; this.nature = null; this.root = null; this.t = 0; }
  play() { return 0.3; } stop() {} calm() {} lookAt() {}
  arm() { const T = this.fight, F = this.B.c.fight; if (!T) return; T.atk = F.atk; T.harm = F.harm; T.def = F.def; T.tier = F.tier; T.rage = 1; T.stagMax = 1e9; T.stag = 0; }
}

export class Boss extends BossFight {
  constructor(C, creature, opts) {
    super(C, creature, opts); this.arena.radius = clamp(this.arena.radius, 30, 40); this.act.K.kb = 5; this.cap = 0.45; this.offs = []; this.limbs = []; this.rims = []; this.pat = 2.6; this.patN = 0; this.focus = null; this.begun = false; this.busy = 0; this.visit = 0; this.visitHp = 0; this.doorT = 16; this.flipT = this.foldT = this.pointT = 1e9; this.flip = null; this.point = null; this.pair = null; this.lit = []; this.root = new THREE.Group(); this.root.name = 'vastaryn stage'; this.g.scene.add(this.root);
    this.info.begun = false; this.info.open = this.rims; this.info.point = this.info.flip = null; this.forms = new Forms(null); this.forms.bind?.(creature.view); this.offs.push(C.g.bus.on('hit', (e) => this.felt(e)));
  }
  makePhases() { return [{ name: 'It Measures', at: 1 }, { name: 'Up Is Down', at: 0.68 }, { name: 'The Small Dark Point', at: 0.36 }]; }
  loom() { this.act.radius = this.C.girth(this.c); this.tip = this.C.front(this.c); }
  border() {}
  tell(key, text, kind = 'warn', cls = 'magic') { if (this.told.has(key)) return; this.told.add(key); this.g.ui?.hint?.('vastaryn', key, text, { cls }); this.g.bus.emit('boss:warn', { text, kind: key }); }
  hand(cls) { return { ...this.act, cls, hits: new Set() }; }
  get on() { return !this.off && this.state === 'fight'; }
  get still() { return !!this.g.settings?.v.reducedMotion; }
  anim(name, other, time) { return this.C.play(this.c, this.c.view?.anim?.style?.acts?.[name] ? name : other, { time }); }

  // ======== the flow ========
  roar(k = 1) { this.C.play(this.c, 'roar', { time: 1.6 }); this.C.sound('whisper', this.c); this.C.sound('wave_far', this.c); if (this.state !== 'intro') { this.C.sound('boss_roar', this.c, 0.8); this.g.fx?.shockwave?.(this.c.pos, { cls: 'magic', radius: 9 * k + this.act.radius }); this.C.shake(0.4 * k, 0.7); } }
  enter(i) {
    const c = this.c, B = this.brain; B.asleep = true; B.strings = []; this.hazT = this.finT = 1e9; c.fight.rage = 1; c.stop?.(); this.pat = i ? 2 : 1; if (!i) { this.tell('look', 'It does nothing. It looks at you, and it measures you.', 'lore'); return; }
    this.doorT = 9; this.foldT = 7; this.flipT = i === 1 ? 3 : 24; this.pointT = i === 2 ? 2.5 : 1e9;
  }
  think(dt) {
    const T = this.c.fight, i = this.info.phase; if (!this.begun) { this.C.turnYaw(this.c, this.toAim(), dt * 0.5); this.focus = this.c; return; } if (!this.rage && this.time > this.tier.rage) { this.rage = true; this.info.enraged = true; T.rage += 0.12; this.g.bus.emit('boss:enrage', { creature: this.c }); }
    this.focusOn(); if (T.stagT > 0) return; if (this.bareT) this.shut(); this.stand(dt); if (this.busy > 0) { this.busy -= dt; return; } this.pat -= dt; this.doorT -= dt; this.flipT -= dt; this.foldT -= dt; this.pointT -= dt; if (this.pat > 0) return;
    if (this.pointT <= 0) { this.pull(); return; } if (this.flipT <= 0) { this.letGo(); return; } if (this.doorT <= 0) { this.doors(); this.pat = 1.6; return; } if (this.foldT <= 0) { this.fold(); return; }
    const L = i === 0 ? ['claw', 'claw', 'tail', 'claw', 'head'] : i === 1 ? ['claws', 'tail', 'many', 'head'] : ['many', 'claws', 'tail', 'head', 'claws']; this.pat = 3.6 - i * 0.45; this['p_' + L[this.patN++ % L.length]](i);
  }
  update(dt) {
    super.update(dt); if (this.off) return; this.forms.update?.(dt); for (let i = this.limbs.length - 1; i >= 0; i--) { const q = this.limbs[i]; q.t += dt; q.arm(); this.bend(q, dt); if (q.t > q.out || !this.on) this.back(q, i); } for (let i = this.rims.length - 1; i >= 0; i--) { const r = this.rims[i]; r.t += dt; this.draw(r); if (r.t > r.life) this.close(r, i); }
    if (this.pair) this.step(dt); if (this.flip) this.falling(dt); if (this.point) this.sucks(dt); this.lean();
  }
  /** The horizon tips while up is down (js/people/camera.js, cam.tip). */
  lean() { const P = this.g.player.cam || this.g.cam, f = this.flip; if (!P || !('tip' in P)) return; P.tip = f && !this.still ? 0.42 * smooth(0, 1.4, f.t) * smooth(f.T, f.T - 1.2, f.t) : 0; }
  toAim() { const m = this.aim, c = this.c; return Math.atan2(m.pos.x - c.pos.x, m.pos.z - c.pos.z); }
  /** What to strike at: something that has come out, else the way to its body, else the body. */
  focusOn() { let b = null, bd = 1e9; for (const q of this.limbs) { const d = flat(q.pos, this.aim.pos); if (d < bd) { bd = d; b = q; } } this.focus = b || (this.pair && this.C.room(this.aim, this.c) > 5 ? this.pair.near : this.c); const P = this.g.player; if (b && P.lockTarget === this.c && this.C.room(this.aim, this.c) > SPACE.far) { P.lockTarget = b; this.lent = true; } else if (!b && this.lent) { this.lent = false; if (!P.lockTarget || P.lockTarget.kind) P.lockTarget = this.c; } }

  // ======== where its body lies: always somewhere else ========
  /** However far you walk, it stays as far away. When you have come close through an opening, you have a few seconds. */
  stand(dt) { const C = this.C, c = this.c, d = C.room(this.aim, c); C.turnYaw(c, this.toAim(), dt * 0.7); if (d < SPACE.far - 2) { if (!(this.visit > 0)) this.visitHp = c.hp; this.visit += dt; if (this.visit > SPACE.contact || this.visitHp - c.hp > c.maxHp * SPACE.share) this.elsewhere(); } else this.visit = Math.max(0, this.visit - dt * 0.5); }
  elsewhere(at) {
    const c = this.c, L = this.arena, m = this.aim, R = this.act.radius; this.visit = 0; let p = at; if (!p) { p = new THREE.Vector3(); let bs = -1e9; const y0 = Math.atan2(c.pos.x - m.pos.x, c.pos.z - m.pos.z); for (let i = 0; i < 10; i++) { const a = y0 + i / 10 * TAU, r = L.radius - R * 0.5 - 1, x = L.pos.x + Math.sin(a) * r, z = L.pos.z + Math.cos(a) * r, d = hyp(x - m.pos.x, z - m.pos.z) - R, s = -Math.abs(d - 17) + this.C.rng() * 4 - (hyp(x - c.pos.x, z - c.pos.z) < 8 ? 9 : 0); if (s > bs) { bs = s; p.set(x, 0, z); } } this.ground(p); }
    this.rim(c.pos.clone(), c.yaw, R * 1.2, 0.8); this.rim(p.clone(), Math.atan2(m.pos.x - p.x, m.pos.z - p.z), R * 1.2, 1); this.C.sound('whisper', c); c.pos.x = p.x; c.pos.z = p.z; c.pos.y += p.y - this.g.world.groundAt(c.pos.x, L.pos.y + 6, c.pos.z); c.yaw = this.toAim(); if (c.heading !== undefined) c.heading = c.yaw; this.C.sound('swap_in', c, 0.6);
  }

  // ---- openings ----
  /** A round opening with a rim that you see before anything comes. flat: it lies on the ground. */
  rim(p, yaw, r, life, o = {}) {
    const q = { x: p.x, z: p.z, r, t: 0, life, yaw, flat: !!o.flat, pos: p, fx: null, mesh: null }, f = this.g.fx; if (f?.opening) { const n = o.flat ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw)), at = p.clone(); at.y += o.flat ? 0.06 : r * 0.9; try { q.fx = f.opening(at, n, r, { time: life, cls: 'magic' }) || null; } catch (e) { q.fx = null; } }
    if (!q.fx) { const m = (q.mesh = new THREE.Mesh((this.geo ||= new THREE.TorusGeometry(1, 0.07, 10, 48)), (this.mat ||= new THREE.MeshStandardMaterial({ color: 0x3b2366, emissive: 0x9a7bff, emissiveIntensity: 0.9, roughness: 0.4 })))), d = new THREE.Mesh((this.disc ||= new THREE.CircleGeometry(0.95, 40)), (this.dark ||= new THREE.MeshBasicMaterial({ color: 0x0b0716, side: THREE.DoubleSide }))); m.add(d); m.position.copy(p); m.position.y += o.flat ? 0.07 : r * 0.9; if (o.flat) m.rotation.x = -Math.PI / 2; else m.rotation.y = yaw; m.scale.setScalar(0.01); this.root.add(m); }
    this.rims.push(q); this.C.sound('gate_open', { pos: p }, 0.35); return q;
  }
  draw(q) { if (q.mesh) q.mesh.scale.setScalar(Math.max(0.01, q.r * smooth(0, 0.35, q.t) * smooth(q.life, q.life - 0.3, q.t))); }
  close(q, i = this.rims.indexOf(q)) { if (i >= 0) this.rims.splice(i, 1); q.fx?.close?.(); q.mesh?.removeFromParent(); q.t = 1e9; }

  // ---- what comes out ----
  /** The light of a claw, a sweep or a look stands in the world for some seconds. move: function that steers it. */
  comes(kind, p, yaw, size, out, move = null) {
    const C = this.C, q = new Limb(this, kind, p, yaw, size); q.out = out; q.move = move; C.addFighter(q, { team: 'wild', role: 'part' }); q.arm(); this.limbs.push(q); { const m = (q.root = new THREE.Mesh((this.arm_ ||= limb()), (this.skin ||= new THREE.MeshBasicMaterial({ color: 0x8f6cff, transparent: true, opacity: 0.62, blending: THREE.AdditiveBlending, depthWrite: false })))); m.scale.setScalar(size); this.root.add(m); } this.g.bus.emit('vastaryn:out', { kind }); this.tell('hit', 'Strike the light that comes out! The creature feels it, wherever it stands.', 'lore'); return q;
  }
  bend(q, dt) { if (q.move) q.move(q, dt); q.pos.y = this.g.world.groundAt(q.pos.x, this.arena.pos.y + 6, q.pos.z); const m = q.root; if (m) { const k = smooth(0, 0.18, q.t) * smooth(q.out, q.out - 0.4, q.t); m.position.set(q.pos.x, q.pos.y, q.pos.z); m.rotation.y = q.yaw; m.scale.set(q.radius, q.radius, q.radius * Math.max(0.05, k)); } }
  back(q, i = this.limbs.indexOf(q)) { if (i >= 0) this.limbs.splice(i, 1); q.alive = false; q.root?.removeFromParent(); this.C.removeFighter(q); }
  /** A blow on a part is a blow on the creature. */
  felt(e) {
    const q = e.target; if (q?.B !== this || !this.on || e.blocked || !(e.amount > 0)) return; q.hp = q.maxHp; const c = this.c, real = super.take(Math.round(e.amount * SPACE.more), e.from); if (!(real > 0)) return; c.hp = Math.max(0, c.hp - real); this.changed = true; if (e.from) c.fight.lastBy = e.from; if (c.hp <= 0) { this.beaten(e.from); return; }
    q.sore = (q.sore || 0) + real; if (q.sore > c.maxHp * 0.03 && q.t < q.out - 0.5) { q.out = q.t + 0.45; this.C.number(q, 'It pulls back', 'word'); this.C.sound('stagger', q, 0.5); }
  }
  take(n, from) {
    if (!this.on) return 0; if (!this.begun) this.begin(); if (this.c.fight.stagT <= 0 && from && this.C.room(from, this.c) > SPACE.far) { n *= SPACE.dim; if (!(this.farT > this.C.time)) { this.farT = this.C.time + 5; this.C.number(this.c, 'Far away', 'word'); this.tell('far', 'It is far away, and most of your blow gets lost on the way. Hit what comes out of the openings.', 'lore'); } } return super.take(n, from);
  }
  /** It never attacks first. This was your first blow. */
  begin() { this.begun = this.info.begun = true; this.pat = 2.2; const c = this.c; this.C.number(c, 'It has measured you', 'word'); this.C.sound('chimes', c); this.roar(1); this.g.bus.emit('vastaryn:begin', {}); this.C.later(0.7, () => { if (this.on) this.elsewhere(); }); this.tell('rim', 'Watch for the rim of a gate. The blow comes through it a moment later.', 'lore'); }

  // ======== 1 its blows ========
  /** One opening beside you, a claw through it. a: from which side, seen from you. */
  claw(a, warn, power = 21, stay = SPACE.stay) {
    const C = this.C, m = this.aim, r = C.girth(m) + 4.6, p = this.within(new THREE.Vector3(m.pos.x + Math.sin(a) * r, 0, m.pos.z + Math.cos(a) * r)), y = Math.atan2(m.pos.x - p.x, m.pos.z - p.z), rim = this.rim(p, y, 2.1, warn + stay + 0.5); this.anim('claw', 'slash', warn + 0.4); C.later(Math.max(0, warn - 0.85), () => { if (this.on) this.slice(p, y, 0.62, 8.2, Math.min(0.85, warn), power, 'magic'); }); C.later(warn, () => { if (!this.on) { this.close(rim); return; } this.comes('claw', new THREE.Vector3(p.x + Math.sin(y) * 2.2, p.y, p.z + Math.cos(y) * 2.2), y, 1.5, stay); });
  }
  within(p, k = 2.5) { const L = this.arena, d = flat(p, L.pos), top = L.radius - k; if (d > top) { p.x = L.pos.x + (p.x - L.pos.x) * top / d; p.z = L.pos.z + (p.z - L.pos.z) * top / d; } return this.ground(p); }
  /** Behind you: seen from the place where you look. */
  behind(j = 0.8) { const m = this.aim, f = this.focus, y = f && f !== m ? Math.atan2(m.pos.x - f.pos.x, m.pos.z - f.pos.z) : (m.yaw || 0) + Math.PI; return y + this.C.rnd(-j, j); }
  p_claw() { if (!this.told.has('claw1')) { this.tell('claw1', 'A gate beside you! Step out of the way, then strike the claw of light.'); this.claw(this.toAim() + Math.PI + 0.3, SPACE.first, 17, 3.4); this.pat = 5; return; } this.claw(this.behind(), SPACE.rim); }
  p_claws(i) { const a = this.behind(0.4), s = this.C.rng() < 0.5 ? -1 : 1; for (let k = 0; k < 2 + (i > 1 ? 1 : 0); k++) this.C.later(k * 0.85, () => { if (this.on) this.claw(a + s * k * 2.1, SPACE.rim, 19, k ? SPACE.stay : 1.6); }); this.pat = 4.6; }
  /** A blow of its tail goes in on one side of you and out on the other. */
  p_tail() {
    const C = this.C, m = this.lead(0.3), a = C.rng() * TAU, h = 9, p = this.within(new THREE.Vector3(m.x - Math.sin(a) * h, 0, m.z - Math.cos(a) * h)), e = this.within(new THREE.Vector3(m.x + Math.sin(a) * h, 0, m.z + Math.cos(a) * h)), y = Math.atan2(e.x - p.x, e.z - p.z), len = Math.max(5, flat(e, p)), warn = 1.35, r1 = this.rim(p, y, 2, warn + 3.4), r2 = this.rim(e, y + Math.PI, 2, warn + 3.4); r1.fx?.link?.(r2.fx); this.anim('tail', 'tail', warn + 0.6); this.wall(p, y, len, 1.5, warn, 23, 'magic');
    C.later(warn, () => { if (!this.on) return; const at = (q) => { const f = clamp((this.aim.pos.x - p.x) * Math.sin(y) + (this.aim.pos.z - p.z) * Math.cos(y), 2, len - 2); q.pos.x += (p.x + Math.sin(y) * f - q.pos.x) * 0.2; q.pos.z += (p.z + Math.cos(y) * f - q.pos.z) * 0.2; }; this.comes('tail', new THREE.Vector3((p.x + e.x) / 2, p.y, (p.z + e.z) / 2), y, 1.4, 2.8, at); });
  }
  /** Its look comes through a gate and turns like a hand of light. Run behind it, then strike the place where it begins. */
  p_head() {
    const C = this.C, m = this.aim, a = this.toAim() + Math.PI + C.rnd(-1, 1), p = this.within(new THREE.Vector3(m.pos.x + Math.sin(a) * 8, 0, m.pos.z + Math.cos(a) * 8), 6), y = Math.atan2(m.pos.x - p.x, m.pos.z - p.z), life = 4.6; this.rim(p.clone().add(V.set(-Math.sin(y) * 2, 0, -Math.cos(y) * 2)), y, 2.6, life + 2); this.anim('head', 'cast', 2); this.dial(p.clone(), [{ len: 17, v: (C.rng() < 0.5 ? -1 : 1) * 0.72, w: 0.8 }], life, 18, 'magic'); this.pat = life + 1.2; this.tell('head', 'Its look comes through a gate and turns like a hand of light. Get behind it, and strike where the light begins.'); C.later(0.8, () => { if (this.on) this.comes('head', p, y, 1.8, life); });
  }
  /** From Everywhere: openings bloom all round you, one blow out of each, one after the other. */
  p_many(i) { const C = this.C, m = this.lead(0.2), n = 5 + (i > 1 ? 1 : 0), a = C.rng() * TAU, s = n === 5 && C.rng() < 0.5 ? 2 : 1; this.tell('many', 'Gates all round you! They strike one after the other.'); C.number(this.c, NAME.many, 'word'); this.anim('many', 'special', 2.4); for (let k = 0; k < n; k++) { const y = a + ((k * s) % n) / n * TAU, p = this.within(new THREE.Vector3(m.x + Math.sin(y) * 8, 0, m.z + Math.cos(y) * 8)), d = Math.atan2(m.x - p.x, m.z - p.z); this.rim(p, d, 1.7, 2 + k * 0.42); C.later(0.25 + k * 0.42, () => { if (this.on) this.wall(p, d, 13, 1.25, 0.95, 18, 'magic'); }); } C.later(1.2 + n * 0.42, () => { if (this.on) this.claw(this.behind(0.3), 1, 19, 3); }); this.pat = 5.4; }

  // ---- the way to it ----
  /** Two openings on the ground that belong together: step into one and you come out of the other. */
  doors() {
    this.doorT = 19; const m = this.aim, c = this.c, a = this.toAim() + Math.PI, p = this.within(new THREE.Vector3(m.pos.x + Math.sin(a) * 3.6, 0, m.pos.z + Math.cos(a) * 3.6)), y = c.yaw + this.C.rnd(-0.5, 0.5), R = this.act.radius + 2.6, e = this.within(new THREE.Vector3(c.pos.x + Math.sin(y) * R, 0, c.pos.z + Math.cos(y) * R)), T = SPACE.doors, a1 = this.rim(p, 0, 1.7, T, { flat: true }), a2 = this.rim(e, 0, 1.7, T, { flat: true }); a1.fx?.link?.(a2.fx); this.pair = { a: a1, b: a2, near: { pos: p, alive: true, radius: 0.1, height: 0.1, cls: c.cls }, wait: 0.7 }; this.tell('doors', 'Two gates on the ground belong together. Step in, and you stand beside the creature.', 'lore'); this.g.bus.emit('vastaryn:open', { on: true });
  }
  step(dt) { const P = this.pair, m = this.aim; if (P.a.t > P.a.life - 0.2) { this.pair = null; this.g.bus.emit('vastaryn:open', { on: false }); return; } if ((P.wait -= dt) > 0 || m.fight?.called) return; for (const [q, e] of [[P.a, P.b], [P.b, P.a]]) if (hyp(m.pos.x - q.x, m.pos.z - q.z) < q.r * 0.8 && m.pos.y - q.pos.y < 2) { P.wait = 1.4; this.carry(m, e.x, e.z); this.visit = 0; return; } }
  /** You are somewhere else now, looking at it. */
  carry(m, x, z) { const g = this.g, C = this.C; g.fx?.burst?.(V.copy(m.pos).setY(m.pos.y + 1), { cls: 'magic', size: 1.4, power: 0.7 }); m.pos.x = x; m.pos.z = z; m.pos.y = g.world.groundAt(x, this.arena.pos.y + 6, z); m.yaw = Math.atan2(this.c.pos.x - x, this.c.pos.z - z); if (m.heading !== undefined) m.heading = m.yaw; if (m !== g.player) g.player.pos.copy(m.pos); if (g.player.camYaw !== undefined) g.player.camYaw = m.yaw + Math.PI; m.fight.iT = Math.max(m.fight.iT || 0, 0.5); C.sound('swap_in', m); g.fx?.shockwave?.(m.pos, { cls: 'magic', radius: 3, wall: false }); }

  // ======== 2 Up Is Down ========
  /** Three times the ground lets go. Whoever holds on to a stone stays. */
  letGo() { this.flipT = 30; const T = SPACE.beat * 3 + 1.2; this.busy = T + 0.4; this.flip = { t: 0, T, n: 0, next: 1.2, puff: 0 }; this.info.flip = { k: 0, beat: 0 }; this.anim('flip', 'roar', 1.6); this.C.sound('boss_charge', this.c); this.C.number(this.c, NAME.flip, 'word'); this.tell('flip', 'Up is down for a while. Hold on to a stone when the ground lets go!'); this.g.bus.emit('vastaryn:flip', { on: true }); }
  falling(dt) {
    const f = this.flip, C = this.C; f.t += dt; this.info.flip.k = clamp(f.t / f.T); if (!this.on || f.t > f.T) { this.flip = this.info.flip = null; this.g.bus.emit('vastaryn:flip', { on: false }); return; } if (!this.still && (f.puff -= dt) <= 0) { f.puff = 0.12; const p = this.spot(0.95); this.g.fx?.burst?.(V.copy(p).setY(p.y + C.rng() * 7), { cls: 'magic', size: 0.6, power: 0.3, ground: false }); }
    if (f.t < f.next || f.n > 2) return; f.next += SPACE.beat; const n = 3 - f.n, m = this.aim, a = C.rng() * TAU, S = []; f.n++; this.info.flip.beat = f.n; for (let i = 0; i < n; i++) { const y = a + i / n * TAU, d = 5 + i * 1.6; S.push(this.within(new THREE.Vector3(m.pos.x + Math.sin(y) * d, 0, m.pos.z + Math.cos(y) * d), 4)); } this.nightfall(n, SPACE.beat - 0.15, 22, { cls: 'magic', spots: S });
    C.later(SPACE.beat - 0.1, () => { if (!this.on) return; C.sound('slam', this.aim, 0.6); for (const b of C.foes(this.c, 300, (this.near ||= []))) if (!S.some((s) => flat(s, b.pos) < 3.6) && !(b.fight.iT > 0) && b.vel) b.vel.y = Math.max(b.vel.y || 0, 8.5); });
  }
  /** The place under your feet and the place beside its body become one. Step out, or go there. */
  fold() {
    const C = this.C, c = this.c, y = c.yaw, R = this.act.radius + 3, p = this.ground(this.aim.pos.clone()), e = this.within(new THREE.Vector3(c.pos.x + Math.sin(y) * R, 0, c.pos.z + Math.cos(y) * R)), a = this.rim(p, 0, 2.7, 1.7, { flat: true }), b = this.rim(e, 0, 2.7, 1.7, { flat: true }); a.fx?.link?.(b.fx); this.foldT = 21; this.pat = 4; this.anim('fold', 'special', 1.6); C.number(c, NAME.fold, 'word'); this.tell('fold', 'The ground under you folds. Step out of the ring, or stay in it and stand beside the creature.');
    C.later(1.3, () => { if (!this.on) return; const k = this.aim; if (flat(k.pos, p) < 2.7 + (k.radius || 0.5) * 0.4) { this.carry(k, e.x, e.z); this.visit = -1; C.later(0.35, () => { if (this.on) this.band(this.ground(c.pos.clone()), 0, this.act.radius + 6.5, 1.15, 24, 'magic'); }); } else this.claw(this.behind(0.3), 1.1); });
  }

  // ======== 3 The Small Dark Point ========
  pull() {
    const C = this.C, m = this.aim, L = this.arena, y = Math.atan2(L.pos.x - m.pos.x, L.pos.z - m.pos.z) + C.rnd(-0.7, 0.7), p = this.within(new THREE.Vector3(m.pos.x + Math.sin(y) * 9, 0, m.pos.z + Math.cos(y) * 9), 9), ball = new THREE.Mesh((this.orb ||= new THREE.SphereGeometry(1, 24, 16)), (this.black ||= new THREE.MeshBasicMaterial({ color: 0x050309 }))); ball.position.copy(p); ball.position.y += 2; ball.scale.setScalar(0.05); this.root.add(ball); this.pointT = 27; this.pat = 2; this.busy = SPACE.pull + 1.4; this.point = { t: -1.3, p, ball, z: C.zone('wild', { shape: 'circle', x: p.x, z: p.z, y: p.y, radius: 5.5, left: SPACE.pull + 1.3, roam: true }), A: this.hand(this.c.cls), next: 0 };
    this.info.point = { x: p.x, z: p.z, k: 0 }; this.anim('point', 'cast', 2.4); C.number(this.c, NAME.point, 'word'); C.sound('boss_charge', this.c); this.g.fx?.telegraph?.('circle', { pos: p, radius: 5.5, time: 1.3, cls: 'magic' }); this.tell('point', 'A small dark point. It pulls everything in: run away from it!'); this.g.bus.emit('vastaryn:point', { on: true });
  }
  sucks(dt) {
    const q = this.point, C = this.C, p = q.p; q.t += dt; if (!this.on) { this.endPoint(); return; } const k = clamp(q.t / SPACE.pull); this.info.point.k = k; q.ball.scale.setScalar(0.12 + smooth(-1.3, 0, q.t) * 0.25 + Math.sin(q.t * 9) * 0.02); if (q.t < 0) return; const F = 15 + 9 * k, N = C.foes(this.c, 300, (this.near ||= [])); for (const b of N) { const d = flat(b.pos, p) || 1; if (d > 26) continue; const f = F * clamp(1.25 - d / 32, 0.35, 1) * dt; b.fight.push.x += (p.x - b.pos.x) / d * f; b.fight.push.z += (p.z - b.pos.z) / d * f; }
    if ((q.next -= dt) <= 0) { q.next = 0.55; q.A.hits.clear(); for (const b of N) if (flat(b.pos, p) < 2.6 + (b.radius || 0.5) * 0.5) C.strike(q.A, b, { power: 9, kb: 0.5, tick: true, at: p }); if (!this.still) for (let i = 0; i < 2; i++) { const a = C.rng() * TAU, r = 5 + C.rng() * 9; this.g.fx?.burst?.(V.set(p.x + Math.sin(a) * r, p.y + 0.6 + C.rng() * 3, p.z + Math.cos(a) * r), { cls: 'dark', size: 0.7, power: 0.3, ground: false }); } }
    if (q.t > SPACE.pull - 1 && !q.last) { q.last = true; this.band(p, 0, 6.5, 1, 25, 'magic'); } if (q.t >= SPACE.pull) { this.endPoint(); this.C.later(0.25, () => { if (this.on) this.lies(p); }); }
  }
  endPoint() { const q = this.point; if (!q) return; q.z.dead = true; q.ball.removeFromParent(); this.point = this.info.point = null; this.g.bus.emit('vastaryn:point', { on: false }); }
  /** Everything it had is gone into the point: it lies there itself, and its breast is open. */
  lies(p) { const T = this.c.fight, C = this.C; this.elsewhere(p.clone()); T.stagT = T.stagLen = SPACE.open; T.bare = 0.8; this.bareT = true; this.anim('lie', 'stagger', SPACE.open); C.sound('shell_break', this.c); C.slow(0.35, 0.5); this.g.fx?.shockwave?.(p, { cls: 'magic', radius: 12 }); C.number(this.c, 'Its breast is open', 'word'); this.tell('lies', 'It has pulled itself in too. Its breast is open: now!', 'great'); this.g.bus.emit('vastaryn:open', { on: true }); }
  shut() { this.bareT = false; this.c.fight.bare = 1; this.visit = SPACE.contact; this.pat = 1.5; this.g.bus.emit('vastaryn:open', { on: false }); }

  change(i) {
    const c = this.c, C = this.C, h = C.tall(c), me = this.aim, y0 = Math.atan2(me.pos.x - c.pos.x, me.pos.z - c.pos.z), r = C.front(c) + h * 0.9 + 4; this.tidy(); this.t = i === 2 ? 5 : 3.6; C.hitstop(0.14); C.slow(0.25, 0.7); if (this.bareT) this.shut();
    C.camera(this.t - 0.2, (k, p, l) => { const e = k * k * (3 - 2 * k), y = y0 - 0.8 + e * 0.8; p.set(c.pos.x + Math.sin(y) * r, C.foot(c) + h * (0.35 + e * 0.2), c.pos.z + Math.cos(y) * r); l.set(c.pos.x, C.foot(c) + h * 0.6, c.pos.z); }, { lock: true, clear: true, in: 0.4, out: 0.7 });
    C.later(1.2, () => { if (this.off) return; this.roar(1.3); if (i === 2) this.forms.go?.('risen', 1.8); for (const f of C.fighters) { if (f.team !== 'player') continue; f.energy = Math.min(f.maxEnergy, f.energy + 35); C.heal(f, f.maxHp * 0.25); } }); C.later(this.t - 0.3, () => { if (!this.off) this.elsewhere(); });
    if (i === 1) this.tell('two', 'It has your measure. Now it turns the world over.', 'lore'); else this.tell('three', 'One gate behind the other. Its blows run through all of them.', 'lore');
  }
  tidy() { while (this.limbs.length) this.back(this.limbs[0], 0); while (this.rims.length) this.close(this.rims[0], 0); this.pair = null; this.flip = this.info.flip = null; this.endPoint(); this.busy = 0; }
  beaten(by) { this.tidy(); super.beaten(by); }
  lost() { this.tidy(); super.lost(); }
  end(won) { if (this.off) return; this.restore(); super.end(won); }
  restore() { this.tidy(); this.lean(); this.brain.asleep = false; this.c.fight.bare = 1; for (const f of this.offs) f?.(); this.offs.length = 0; }
  dispose() { if (this.gone) return; this.gone = true; this.restore(); this.forms.dispose?.(); super.dispose(); this.root.removeFromParent(); for (const k of ['geo', 'mat', 'disc', 'dark', 'arm_', 'skin', 'orb', 'black']) this[k]?.dispose(); }
}
/** A bent stroke of light with three points, along +z, about a metre and a half long at radius 1. */
function limb() {
  const P = [], I = [], ring = (x, y, z, r) => { const s = P.length / 3; for (let i = 0; i < 10; i++) { const a = i / 10 * TAU; P.push(x + Math.cos(a) * r, y + Math.sin(a) * r, z); } return s; }, tube = (F) => { let a = ring(...F[0]); for (let k = 1; k < F.length; k++) { const b = ring(...F[k]); for (let i = 0; i < 10; i++) { const j = (i + 1) % 10; I.push(a + i, a + j, b + i, a + j, b + j, b + i); } a = b; } };
  tube([[0, 1.7, -1.5, 0.55], [0, 1.75, -0.7, 0.5], [0, 1.45, 0.1, 0.42], [0, 0.95, 0.6, 0.45], [0, 0.6, 0.85, 0.3], [0, 0.5, 0.95, 0.02]]); for (const s of [-1, 0, 1]) tube([[s * 0.28, 0.75, 0.75, 0.17], [s * 0.42, 0.55, 1.15, 0.13], [s * 0.5, 0.2, 1.45, 0.07], [s * 0.52, 0.02, 1.5, 0.01]]);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g;
}
for (const k of Object.keys(Signs)) if (!Object.hasOwn(Boss.prototype, k)) Object.defineProperty(Boss.prototype, k, { value: Signs[k], writable: true, configurable: true });
