// One creature: an actor with a body that walks, swims or flies with weight. Minds (life, companion, combat) only say where to go; this file decides how a body of that kind gets there.
import * as THREE from 'three';
import { clamp, damp, angDiff } from '../util.js';
import { natureOf, sizeAt, bodyPowers, wadeOf } from './nature.js';
import { foldSize } from './fold.js';
import { View } from './view.js';

const G = 22, probe = new THREE.Vector3(), tmp = new THREE.Vector3(), FAN = [0, 0.42, -0.42, 0.85, -0.85, 1.35, -1.35, 1.95, -1.95, 2.6, -2.6];
let serial = 0;

export class Creature {
  constructor(sys, rec, o = {}) {
    const g = sys.g, n = natureOf(rec); Object.assign(this, { sys, game: g, id: rec.id, data: rec, cls: rec.cls, name: rec.name, nature: n, serial: ++serial, stage: o.stage || 3, risen: !!o.risen && !!n.legendary, level: Math.max(1, Math.round(o.level || 10)), wild: !!o.wild, boss: !!o.boss, team: o.team || (o.wild || o.boss ? 'wild' : 'player'), uid: o.uid, skin: o.skin, rare: !!o.rare, vary: o.scale || 1 });
    this.root = new THREE.Group(); this.root.name = rec.id; this.root.rotation.order = 'YXZ'; this.pos = this.root.position; this.body = new THREE.Group(); this.root.add(this.body); g.scene.add(this.root); if (o.pos) this.pos.set(o.pos.x, o.pos.y ?? 0, o.pos.z); this.vel = new THREE.Vector3(); this.yaw = o.yaw ?? 0; this.yawRate = 0; this.pitch = 0; this.roll = 0;
    this.goal = null; this.target = new THREE.Vector3(); this.speed = n.walk; this.near = 0.6; this.heading = this.yaw; this.alt = 0; this.depth = 1; this.bias = Math.random() < 0.5 ? -1 : 1; this.alive = true; this.state = 'idle'; this.status = {}; this.energy = this.maxEnergy = 100; this.brain = null; this.hold = false; this.follow = null; this.worn = false; this.invulnerable = false; this.air = false; this.wet = 0; this.blocked = 0; this.trapped = 0; this.busyUntil = 0; this.lookTo = null; this.tier = 0; this.acc = 0; this.frames = 0; this.seen = true; this.fold = 1; this.rise = 0; this.hull = []; this.fallTime = 0; this.idleTime = 0; this.phase = Math.random() * 9;
    this.view = new View(this); this.shape(); this.setLevel(this.level); this.medium = 'ground'; this.settle(o.medium);
  }
  setLevel(n) { this.level = Math.max(1, Math.round(n)); const full = this.hp === undefined || this.hp >= this.maxHp; this.maxHp = Math.round((this.data.stats?.hp || 100) * (1 + this.level * 0.11) * (0.7 + this.stage * 0.1) * (this.boss ? 3.2 : 1)); this.hp = full ? this.maxHp : Math.min(this.hp, this.maxHp); }
  shape() { // sizes that follow from species and stage
    const n = this.nature, s = (this.grown = sizeAt(n, this.stage, this.risen) * this.vary * (this.boss ? 1.2 : 1)); this.tall ||= n.P.sea ? 0.35 : n.P.flat ? 0.4 : n.P.legs === 2 || n.plan === 'biped' ? 0.95 : 0.68; this.long ||= n.P.legs === 2 || n.plan === 'biped' ? 0.6 : 1; this.wide ||= Math.max(0.34, this.long * 0.48); this.cruise = n.walk * Math.pow(this.stage < 3 ? Math.min(1, s / n.size) : 1, 0.35); this.top = n.run * (this.stage < 3 ? 0.72 + this.stage * 0.1 : 1); this.resize();
  }
  /** Everything that is metres follows from `grown` and from how far its ring has folded it (fold.js; 1 = not at all). */
  resize() { const P = this.nature.P, s = (this.size = foldSize(this.grown, this.fold)), w = Math.pow(Math.max(0.7, s / 2), 0.55); this.body.scale.setScalar(s); this.turnMax = P.turn / w; this.accel = P.acc / Math.sqrt(w); this.slack = Math.max(0, s - 4) * 0.22; this.measure(); }
  /** radius: for walking between trees and houses, limited. height and hull: the true body. hull = circles along the back from tail to head, {f: metres from the middle, + is towards the head, r: half width there}. */
  measure() {
    const s = this.size, P = this.nature.P, L = s * this.long, half = s * this.wide * 0.5, H = this.hull; this.radius = clamp(s * Math.max(0.17, this.long * 0.24), 0.2, 3.2); this.height = Math.max(0.4, s * this.tall * 0.95); this.wade = P.sea ? this.height * 0.4 : wadeOf(P, s, this.height); this._pw = null;
    const n = L > half * 2.3 ? clamp(Math.ceil(L / (1.8 * half)), 2, 7) : 1; H.length = n; for (let i = 0; i < n; i++) { const o = (H[i] ||= { f: 0, r: 0 }); o.f = n > 1 ? (-0.5 + i / (n - 1)) * (L - 2 * half) : 0; o.r = Math.max(0.18, s * 0.14 * (!i && n > 2 ? 0.75 : 1), !i && n > 2 ? half * 0.6 : half); } // never so thin that a clean aim misses it
    this.halfLong = Math.max(L * 0.5, half); this.reach = s > 5 && n > 1 ? L * 0.5 - Math.min(half, 2) : 0; // reach: how far from the middle the two ends touch walls
    if (P.sea) { this.low = s * (this.lowK ?? this.tall * 0.4); this.above = s * (this.highK ?? this.tall * 0.5); this.draft = Math.max(0.5, Math.min(s * 0.3, this.height * 0.75, this.low * 1.1 + s * 0.12)); this.roofD = Math.min(s * 0.3, this.above * 0.55); this.bedD = Math.min(s * 0.24, this.low + 0.05); this.float = this.low + clamp(s * 0.1, 0.2, 1.2) + s * 0.025; } // on land its lowest fin is about a metre above the ground
  }
  /** The model tells its true proportions (parts of `size`) once it is loaded. */
  fit(tall, long, wide) { this.tall = clamp(tall, 0.15, 1); this.long = clamp(long, 0.25, 1); this.wide = clamp(wide || Math.max(0.34, this.long * 0.48), 0.1, 1); this.measure(); }
  /** Sea bodies: skin hangs `low` below and stands `high` above the middle of the trunk, which is where the body is (parts of the size). */
  fitSwim(low, high) { this.lowK = clamp(low, 0, 0.6); this.highK = clamp(high, 0.02, 1); this.measure(); }
  get powers() { if (this._pw) return this._pw; const o = bodyPowers(this.data, this.stage, this.size); o.radius = this.radius; o.height = this.height; o.wade = this.nature.P.sea ? this.draft : this.wade; if (this.float) { o.float = this.float; o.roof = this.roofD; o.bed = this.bedD; } o.step = clamp(this.height * 0.45, 0.45, 2.4); return (this._pw = o); }
  get player() { return this.team === 'player'; }
  /** Another stage: the body changes at once in size, the new model follows. risen: the second stage of a legendary (its stage stays 3). */
  async setStage(n, risen = this.risen) { risen = !!risen && !!this.nature.legendary; if (n === this.stage && risen === this.risen) return; this.stage = n; this.risen = risen; this.shape(); const l = Math.max(0, this.view.level); this.view.level = -1; await this.view.want(l); }
  async ready() { await this.view.want(this.view.level < 0 ? 0 : this.view.level); return this; }

  // ---- orders from minds -------------------------------------------------------------------------------------
  /** Walk, swim or fly to a place. o.near how close is close enough, o.y true to use the height of pos (in water and air). */
  moveTo(p, speed, o) { if (!Number.isFinite(p.x + p.z)) return; this.target.set(p.x, p.y ?? this.pos.y, p.z); this.goal = this.target; this.speed = speed || this.cruise; this.near = o?.near ?? 0.6; this.high = !!o?.y; this.arrived = false; this.face = null; }
  stop() { this.goal = null; this.face = null; }
  /** Turn on the spot towards a place (or keep turning towards something that moves). */
  turnTo(p) { this.face = p; }
  lookAt(p) { this.lookTo = p || null; }
  play(name, o) { const s = this.view.play(name, o); if (!o?.loop) this.busyUntil = this.game.time + s; this.anim = name; return s; }
  calm() { if (this.view.loop && !['walk', 'run', 'swim', 'fly', 'glide'].includes(this.view.loop)) { this.view.loop = null; this.view.play('idle', { loop: true }); } this.anim = 'idle'; }
  get flying() { return this.medium === 'air'; }
  fly(alt) { if (!this.nature.flies) return false; this.alt = Math.max(0.8, this.size > 6 ? this.size * 0.3 : 0, alt); return true; }
  landNow() { this.alt = 0; }
  /** A jump in the air, or out of the water: up is take-off speed, on is forward speed. */
  leap(up, on = 0, yaw = this.yaw) { this.air = true; this.fallTime = 0; this.vel.y = up; this.vel.x += Math.sin(yaw) * on; this.vel.z += Math.cos(yaw) * on; if (this.medium === 'ground') this.view.play('jump'); }
  /** Jump in an arc that ends at p. Returns the flight time. */
  arcTo(p, high = 2) { const d = Math.hypot(p.x - this.pos.x, p.z - this.pos.z), rise = Math.max(0, p.y - this.pos.y) + high, v = Math.sqrt(2 * G * rise), t = v / G + Math.sqrt(2 * Math.max(0.1, rise - (p.y - this.pos.y)) / G); this.air = true; this.arc = t; this.fallTime = 0; this.vel.set((p.x - this.pos.x) / t, v, (p.z - this.pos.z) / t); if (d > 0.5) this.heading = this.yaw = Math.atan2(this.vel.x, this.vel.z); this.view.play('jump'); return t; }
  push(v) { this.vel.add(v); }
  bonePos(name, out) { const b = this.view.bone(name); if (b && this.body.visible && this.tier < 2) { b.getWorldPosition(out); return out; } const s = this.size, f = name === 'head' ? 0.42 : name === 'tail' ? -0.45 : 0, h = this.view.half.y * 2 * s, y = this.nature.P.sea ? (name === 'head' ? this.above * 0.3 : name === 'feet' ? -this.low : 0) : name === 'head' ? h * 0.78 : name === 'feet' ? 0 : h * 0.45; return out.set(this.pos.x + Math.sin(this.yaw) * f * s, this.pos.y + y, this.pos.z + Math.cos(this.yaw) * f * s); }
  distTo(p) { return Math.hypot(p.x - this.pos.x, p.z - this.pos.z); }

  // ---- the ground, water and air around it -------------------------------------------------------------------
  floor(x = this.pos.x, z = this.pos.z, y = this.pos.y) { return this.game.world.groundAt(x, y, z); }
  settle(medium) { // put the body where it belongs at its position
    const n = this.nature, w = this.game.world, p = this.pos, f = w.groundAt(p.x, p.y, p.z), s = w.waterAt(p.x, p.z), deep = s - f; this.water = s; this.ground = f;
    if (medium === 'air' && n.flies) { this.medium = 'air'; if (p.y < f + 1) p.y = f + this.nature.P.alt[0]; this.alt ||= this.nature.P.alt[0]; return; }
    if (n.P.sea) { if (deep > this.draft) { this.medium = 'water'; p.y = clamp(p.y, f + this.bedD, Math.max(f + this.bedD, s - this.roofD)); } else { this.medium = 'hover'; p.y = f + this.float; } return; }
    if (n.P.bed || deep < this.wade) { this.medium = 'ground'; p.y = f; return; } this.medium = 'water'; p.y = n.amph ? clamp(p.y, f, s - this.height * 0.5) : s - this.height * 0.62;
  }
  /** Can this body be at (x, z)? 0 no, 1 yes. here = height it stands on now, d = distance to the point. */
  open(x, z, here, d) {
    const S = this.wild && !this.boss && !this.brain ? this.sys.spawner : null; if (S?.still.length && S.hush(x, z, this.pos.y) && !S.hush(this.pos.x, this.pos.z, this.pos.y)) return false; // a place where nothing runs about
    const n = this.nature, P = n.P, w = this.game.world, m = this.medium, f = w.groundAt(x, Math.max(here, this.pos.y) + 0.6, z), s = w.waterAt(x, z), deep = s - f;
    if (m === 'air') { if (f > this.pos.y - Math.max(0.6, this.height * 0.2)) return 0; return 1; }
    if (P.sea && m === 'water') return deep > Math.min(this.size * 0.42, this.height * 1.05) + 0.3 ? 1 : 0; // fish keep off the beach
    if (m === 'water' && n.amph) return 1; if (m === 'hover') return Math.abs(f - here) / d < 1.6 ? 1 : 0;
    if (!n.swims && !this.brave && deep > this.wade) return this.medium === 'water' ? 1 : 0;
    const rise = (f - here) / Math.max(0.5, d); if (rise > (P.slope || 0.9) || rise < -(P.slope || 0.9) * 1.25) return 0;
    probe.set(x, f, z); w.collide(probe, Math.min(this.radius, 2.4) * 0.9); return Math.hypot(probe.x - x, probe.z - z) > 0.25 ? 0 : 1;
  }
  /** Looks ahead and bends the wish to go to `want` round trees, rocks, cliffs and shores. Called at thinking rate, not every frame. */
  steer(want) {
    const p = this.pos, here = this.ground, v = Math.hypot(this.vel.x, this.vel.z), a = Math.max(this.radius, this.reach) + 0.7 + v * 0.35, b = a + 1.2 + v * 0.55 + this.slack; let best = null;
    for (let i = 0; i < FAN.length; i++) { const y = want + FAN[i] * this.bias, sx = Math.sin(y), sz = Math.cos(y); if (!this.open(p.x + sx * a, p.z + sz * a, here, a)) continue; if (this.open(p.x + sx * b, p.z + sz * b, here, b)) { best = y; break; } best ??= y; }
    if (best === null) { this.trapped++; this.blocked++; return want + Math.PI * (0.6 + Math.random() * 0.8); } this.trapped = 0; const off = angDiff(want, best); if (Math.abs(off) > 0.1) this.bias = Math.sign(off) || this.bias; return best;
  }
  /** Wild animals keep to their own side of the shore: false when a step would leave it (unless it was already on the wrong side). */
  keepsOff(f, s, px, pz) { const n = this.nature, w = this.game.world, deep = s - f; if (n.P.sea) { const lim = Math.min(this.size * 0.36, this.height * 0.9) + 0.2; return this.medium !== 'water' || deep > lim || deep > w.waterAt(px, pz) - w.heightAt(px, pz); } if (n.swims || n.floats) return true; const lim = this.wade * (this.brave ? 1.3 : 1); return deep < lim || deep < w.waterAt(px, pz) - w.heightAt(px, pz) + 1e-4; }
  think(dt) { // course keeping, a few times a second
    const g = this.goal; if (g && !this.arc) {
      const dx = g.x - this.pos.x, dz = g.z - this.pos.z, d = Math.hypot(dx, dz); if (d < this.near + this.slack + (this.medium === 'air' && !this.nature.P.hover ? 5 + this.slack : 0)) { this.arrived = true; if (this.medium !== 'air' || this.nature.P.hover) this.goal = null; } else this.heading = d < a2(this) ? Math.atan2(dx, dz) : this.steer(Math.atan2(dx, dz));
      this.mark = (this.mark || 0) + dt; if (this.mark > 2.2) { const got = Math.hypot(this.pos.x - (this.mx ?? 1e9), this.pos.z - (this.mz ?? 1e9)); if (got < Math.min(1.2, this.speed * 0.5) && this.speed > 0.4) { this.blocked++; this.stuck = (this.stuck || 0) + 1; this.bias = -this.bias; } else { this.stuck = 0; } this.mark = 0; this.mx = this.pos.x; this.mz = this.pos.z; }
    } else { this.mark = 0; this.mx = 1e9; if (this.medium === 'air' && !this.nature.P.hover) this.heading = this.steer(this.yaw + this.bias * 0.5); }
  }

  // ---- moving ------------------------------------------------------------------------------------------------
  /** Trunks and walls. A long body feels them with its middle, its chest and its hips: a push at one end turns it. */
  bump(w) {
    const p = this.pos, r = Math.min(this.radius * 0.85, 2.4), h = Math.min(this.height, 3), ox = p.x, oz = p.z; w.collide(p, r, h);
    if (this.reach > 1 && this.tier < 2) { const sx = Math.sin(this.yaw), sz = Math.cos(this.yaw); for (let i = 1; i > -2; i -= 2) { const f = i * this.reach, x = p.x + sx * f, z = p.z + sz * f; probe.set(x, p.y, z); w.collide(probe, r * 0.8, h); const dx = probe.x - x, dz = probe.z - z; if (!dx && !dz) continue; p.x += dx * 0.5; p.z += dz * 0.5; this.yaw += clamp((dx * sz - dz * sx) / f, -0.04, 0.04); } }
    if (ox !== p.x || oz !== p.z) this.bumped = this.game.time;
  }
  move(dt) {
    const w = this.game.world, n = this.nature, P = n.P, p = this.pos, v = this.vel, m = this.medium; let want = this.goal && !this.hold && this.alive ? this.speed : 0; if (this.moveScale === 0 && (this.brain || this.player)) want = 0; if (this.status.freeze || this.status.root) want = 0;
    if (m === 'air' && !P.hover && this.alive && !this.hold) want = Math.max(want, this.top * 0.42); // most birds cannot stop in the air
    const landSlow = m === 'ground' && P.landSlow ? P.landSlow : m === 'ground' && n.flies ? 0.34 : m === 'hover' ? 0.8 : m === 'water' && !n.swims ? 0.4 : 1; want *= want > this.cruise * 1.2 ? landSlow : Math.max(landSlow, 0.6);
    // turning: heavy bodies answer slowly and slow down in tight turns
    if (this.face && !want) { const y = Math.atan2(this.face.x - p.x, this.face.z - p.z); if (y === y) this.heading = y; } const err = angDiff(this.yaw, this.heading), turning = want > 0 || (this.face && Math.abs(err) > 0.12), lim = this.turnMax * (m === 'ground' ? clamp(1.25 - want / 40, 0.6, 1.25) : 1), rate = turning && !this.hold && this.alive ? clamp(err * 3.4, -lim, lim) : 0; this.yawRate = damp(this.yawRate, rate, 7, dt); this.yaw += this.yawRate * dt;
    const go = want * clamp(Math.cos(clamp(err, -1.45, 1.45)) + 0.06, 0.12, 1) * (this.goal && this.arriveSoft !== false ? clamp((this.distTo(this.goal) - this.near * 0.5) / (0.35 + want * 0.22), 0.25, 1) : 1), fx = Math.sin(this.yaw), fz = Math.cos(this.yaw), dvx = fx * go - v.x, dvz = fz * go - v.z, dl = Math.hypot(dvx, dvz), grip = this.air ? (m === 'air' ? this.accel : 0.4) : this.accel * (go < 0.1 ? 1.6 : 1) * (dl > this.top ? 1.6 : 1), k = dl > 1e-4 ? Math.min(1, (grip * dt) / dl + (this.air ? 0 : 1.6 * dt)) : 0;
    v.x += dvx * k; v.z += dvz * k; if (this.hold) { v.x *= 0.8; v.z *= 0.8; } const px = p.x, pz = p.z; p.x += v.x * dt; p.z += v.z * dt;
    if (!this.noclip) this.bump(w);
    let f = w.groundAt(p.x, p.y, p.z), s = w.waterAt(p.x, p.z); if (this.wild && !this.air && m !== 'air' && !this.keepsOff(f, s, px, pz)) { p.x = px; p.z = pz; v.x *= -0.2; v.z *= -0.2; f = w.groundAt(px, p.y, pz); s = w.waterAt(px, pz); this.blocked++; if (this.goal && this.game.time - (this.shyT || 0) > 0.8) { this.shyT = this.game.time; this.heading = this.steer(this.heading + 1.6 * this.bias); } } this.ground = f; this.water = s; const deep = s - f; this.speedNow = Math.hypot(v.x, v.z); let pitch = 0, roll = -this.yawRate * (P.lean || 0) * clamp(this.speedNow / 5, 0, 1);
    if (this.fight?.air > 0) { v.y = 0; this.air = false; } // thrown into the air by a hit: the fight moves it
    else if (m === 'ground') {
      const gf = f; f += this.rise; if (this.arc) this.arc = Math.max(0, this.arc - dt) || 0;
      if (this.air || p.y > f + Math.max(0.7, this.height * 0.12)) { this.air = true; this.fallTime += dt; v.y -= G * dt; p.y += v.y * dt; if (p.y <= f && v.y <= 0) { p.y = f; if (v.y < -7) { this.view.play('land'); this.thud = -v.y; } v.y = 0; this.air = false; this.arc = 0; this.fallTime = 0; } else if (s > p.y + this.height * 0.3 && !P.bed) { this.enterWater(s); } }
      else { p.y = p.y < f ? damp(p.y, f, 22, dt) : damp(p.y, f, 26, dt); if (Math.abs(p.y - f) < 0.02) p.y = f; v.y = 0; if (!P.bed && deep > (n.amph && this.dive ? this.height * 0.9 : this.wade * (n.amph ? 1.5 : 1.35))) this.enterWater(s); }
      if (this.tier < 2 && !this.air) { /* four points under the body: front, back and, for wide or long ones, both sides */
        const big = this.size > 5, two = P.legs === 2 || n.plan === 'biped', low = n.plan === 'crawler' || n.plan === 'crab' || n.plan === 'snail' || n.plan === 'lizard', r = Math.max(0.3, this.size * this.long * 0.4), e = p.y + 0.8 + (big ? r * 0.35 : 0), a = w.groundAt(p.x + fx * r, e, p.z + fz * r), b = w.groundAt(p.x - fx * r, e, p.z - fz * r); pitch = Math.atan2(clamp(a - b, -r * 2, r * 2), r * 2) * (two ? 0.35 : 0.9);
        if (low || big) { const q = Math.max(0.25, big ? this.size * this.wide * 0.4 : r * 0.7), c1 = w.groundAt(p.x + fz * q, e, p.z - fx * q), c2 = w.groundAt(p.x - fz * q, e, p.z + fx * q); roll += Math.atan2(clamp(c1 - c2, -q * 1.4, q * 1.4), q * 2) * (low ? 0.8 : two ? 0.15 : 0.45); }
        const up = big && !two ? clamp((a + b) * 0.5 - gf, 0, this.height * 0.22) : 0; this.rise = up || this.rise > 0.01 ? damp(this.rise, up, 4, dt) : 0; /* over a hollow it stands on its front and hind feet */
      }
      if (n.flies && this.alt > 0.3 && !this.air && this.alive && !this.hold) { this.medium = 'air'; this.air = true; v.y = 3.4; this.liftedAt = this.game.time; this.view.play('jump'); this.view.loop = null; this.wing = null; }
    } else if (m === 'water') {
      if (!(s > -1e6)) { this.medium = P.sea ? 'hover' : 'ground'; this.view.loop = null; this.air = p.y > f + 0.3; if (!this.air) p.y = f; } // swam over the edge of the water in one step
      else if (this.air) { v.y -= 15 * dt; p.y += v.y * dt; pitch = Math.atan2(v.y, Math.max(2, this.speedNow)); if (p.y < s - Math.min(this.size * 0.12, this.height * 0.4) && v.y < 0) { this.air = false; v.y *= 0.35; this.sys.splash(this, Math.min(2.2, this.size * 0.5)); } else if (deep < 0) { this.medium = P.sea ? 'hover' : 'ground'; this.air = true; } }
      else if (n.swims) { const roof = s - (P.sea ? this.roofD : this.size > 4 ? this.height * 0.55 : this.size * 0.34), bed = f + (P.sea ? this.bedD : this.size * 0.05), want2 = this.goal && this.high ? this.goal.y : roof - this.depth, ty = clamp(want2, Math.min(bed, roof), roof); let vy = clamp((ty - p.y) * 0.9, -1 - this.speedNow * 0.55, 1 + this.speedNow * 0.55); v.y = damp(v.y, vy, this.accel * 0.4, dt); p.y += v.y * dt; if (p.y > roof) p.y = damp(p.y, roof, 5, dt); if (p.y < bed) p.y = damp(p.y, bed, 9, dt); pitch = Math.atan2(v.y, Math.max(1.2, this.speedNow)) * 0.85; if (Math.abs(roof - p.y) < 0.5) p.y += Math.sin(this.game.time * 1.4 + this.phase) * 0.05 * this.size * dt; }
      else { const ty = s - this.height * 0.62; p.y = damp(p.y, ty + Math.sin(this.game.time * 2 + this.phase) * 0.05, 5, dt); v.y = 0; this.roof = s; }
      if (!P.sea && !this.air && deep < this.wade * (n.amph ? 1.1 : 0.95)) { this.medium = 'ground'; this.view.loop = null; } if (P.sea && !this.air && deep < this.draft) this.medium = 'hover';
      if (n.flies && this.alt > 0.3 && this.alive && !this.hold && s - p.y < this.height * 1.2) { this.medium = 'air'; this.air = true; v.y = 4; this.sys.splash(this, 0.7); }
    } else if (m === 'hover') { // a water creature on dry land swims in the air inside its own water ring
      const ty = f + this.float + Math.sin(this.game.time * 1.5 / Math.sqrt(Math.max(1, this.size / 3)) + this.phase) * Math.min(0.35, 0.06 * this.size); if (this.air) { v.y -= G * 0.7 * dt; p.y += v.y * dt; if (p.y < ty && v.y < 0) { this.air = false; v.y = 0; } } else p.y = damp(p.y, ty, 4, dt); if (deep > this.draft * 1.2 + 0.2) { this.medium = 'water'; this.sys.splash(this, 0.8); } pitch = 0;
    } else { // air
      let base = Math.max(f, s); if (this.size > 6 && this.alive && this.alt > 0.3) { const l = this.halfLong + this.speedNow * 0.8; base = Math.max(base, w.groundAt(p.x + fx * l, p.y + 6, p.z + fz * l)); } /* wide wings rise before the hill comes */ const toLand = this.alt < 0.3 && this.alive, gd = this.goal ? this.distTo(this.goal) : 0; let ty = this.goal && this.high ? Math.max(this.goal.y, base + 0.6) : base + this.alt; if (toLand) ty = base - 0.4 + (this.goal ? Math.min(p.y - base + 0.2, gd * 0.42) : 0); if (!this.alive) ty = -1e3;
      const up = 3 + this.accel * 0.7, down = this.alive ? 2.4 + this.speedNow * 0.42 : 14; v.y = damp(v.y, clamp((ty - p.y) * (P.hover ? 1.8 : 0.9), -down, up), this.alive ? 2.6 : 1.4, dt); p.y += v.y * dt; if (P.hover) p.y += Math.sin(this.game.time * 2.1 + this.phase) * 0.12 * dt; pitch = clamp(Math.atan2(v.y, Math.max(2.5, this.speedNow)) * 0.8, -0.7, 0.6) * (P.hover ? 0.35 : 1);
      if (p.y <= Math.max(f, s) + 0.05 && this.game.time - (this.liftedAt || 0) > 0.5) { p.y = Math.max(f, s); if (s > f + 0.35 && !n.floats && this.alive) { this.alt = this.nature.P.alt[0]; v.y = 2; } else { this.air = false; v.y = 0; this.medium = s > f + this.wade ? 'water' : 'ground'; this.view.loop = null; this.view.play('land'); this.touched = this.game.time; } }
    }
    if (!this.view.leans && this.medium !== 'ground') { pitch *= 0.45; roll *= 0.12; } // the animator already leans into curves and dives
    const pr = m === 'ground' ? 8 : 4; this.pitch = damp(this.pitch, clamp(pitch, -1.2, 1.2), pr, dt); this.roll = damp(this.roll, clamp(roll, -1, 1), 5, dt); this.root.rotation.set(-this.pitch, this.yaw, this.roll);
  }
  enterWater(s) { this.medium = 'water'; this.view.loop = null; if (this.vel.y < -3) { this.sys.splash(this, 1); this.vel.y *= 0.3; } this.air = false; this.arc = 0; this.fallTime = 0; this.water = s; }

  // ---- showing it --------------------------------------------------------------------------------------------
  show(dt) { // legs, wings and head; dt may be several frames for far creatures
    if (this.sync) { this.sync = false; this.view.sync(); } const m = this.medium, o = LOCO; o.speed = this.speedNow || 0; o.mode = m === 'hover' ? 'water' : m; o.turn = this.yawRate; o.climb = m === 'ground' ? 0 : this.vel.y; o.air = this.air && m !== 'air'; o.fall = this.air && m === 'ground' && this.fallTime > 0.12 && this.vel.y < 1; o.walk = this.cruise; o.run = this.top; o.size = this.size; o.pitch = this.pitch; o.glide = m === 'air' && !this.nature.P.hover && this.vel.y < 0.5 && this.speedNow > this.top * 0.3 && Math.sin(this.game.time * 0.45 + this.phase) > (this.alt > 12 ? -0.45 : 0.35); o.wet = m === 'water'; if (m === 'hover' && this.size > 2 && this.view.anim) this.view.anim.nextHabit = Math.max(this.view.anim.nextHabit || 0, this.view.anim.time + 1); /* no somersaults close above the ground */ const mad = this.anger || 0; o.alert = mad > 0.02 && !this.worn ? mad : null; this.view.move(o); this.view.eyes(mad ? mad * this.sys.gloom : 0); this.view.lookAt(this.lookTo); this.view.update(dt);
  }
  /** On your shoulder or head (companion.js hopUp): hops up in an arc, then goes with every step. riding = {p, bone, side, k, from, time}. */
  perch(dt) {
    const R = this.riding, p = R.p, y = p.yaw, sx = Math.sin(y), sz = Math.cos(y); if (p.human?.bonePos) p.human.bonePos(R.bone, probe); else probe.set(p.pos.x, p.pos.y + 1.4, p.pos.z); const head = R.bone === 'head'; probe.y += head ? 0.2 : 0.07; if (!head) { probe.x += sz * R.side * 0.05; probe.z -= sx * R.side * 0.05; }
    if (R.k < 1) { R.k = Math.min(1, R.k + dt / 0.5); const k = R.k * R.k * (3 - 2 * R.k), h = Math.sin(Math.PI * R.k) * 0.5; this.pos.set(R.from.x + (probe.x - R.from.x) * k, R.from.y + (probe.y - R.from.y) * k + h, R.from.z + (probe.z - R.from.z) * k); if (R.k === 1) this.view.play('land'); } else this.pos.copy(probe);
    this.yaw += angDiff(this.yaw, y + (head ? 0 : -R.side * 0.35)) * Math.min(1, dt * 9); this.heading = this.yaw; this.vel.set(0, 0, 0); this.speedNow = 0; this.yawRate = 0; this.medium = 'ground'; this.air = false; this.pitch = damp(this.pitch, 0, 6, dt); this.roll = damp(this.roll, 0, 6, dt); this.root.rotation.set(-this.pitch, this.yaw, this.roll); this.ground = this.game.world.groundAt(p.pos.x, p.pos.y, p.pos.z); this.show(dt);
  }
  /** Used while the player wears it: the player moves pos and yaw, this only keeps the limbs honest. */
  ride(dt) { const p = this.pos, w = this.game.world; if (this.wx !== undefined) { const vx = (p.x - this.wx) / dt, vz = (p.z - this.wz) / dt; this.speedNow = damp(this.speedNow || 0, Math.min(40, Math.hypot(vx, vz)), 14, dt); this.yawRate = damp(this.yawRate, clamp(angDiff(this.wyaw, this.yaw) / dt, -6, 6), 9, dt); } this.wx = p.x; this.wz = p.z; this.wyaw = this.yaw; this.ground = w.groundAt(p.x, p.y, p.z); this.water = w.waterAt(p.x, p.z); this.show(dt); }
  dispose() { if (this.gone) return; this.gone = true; this.alive = false; this.brain = null; this.mind?.end?.(); this.view.dispose(); this.root.removeFromParent(); this.sys.remove(this); }
}
const a2 = (c) => c.radius + c.near + 0.5, LOCO = { speed: 0, mode: 'ground', turn: 0, climb: 0, air: false, fall: false, walk: 1, run: 8, size: 2, pitch: 0, glide: false, wet: false, alert: null };
export { tmp };
