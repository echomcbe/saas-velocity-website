// The creature that walks with you. It has a place beside you that fits its character, keeps up over water and cliffs, explores while you stand still, rests when you rest, and warns you before trouble starts.
import * as THREE from 'three';
import { clamp, rand, angDiff } from '../util.js';

const a = new THREE.Vector3(), b = new THREE.Vector3(), R = Math.random, flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z);
const STYLE = { // side and back: where it likes to walk; roam: how far it explores; idle: seconds until it gets bored
  calm: { side: 1.6, back: 1.4, roam: 5, bored: 9, look: 0.35 }, curious: { side: 1.8, back: -2.6, roam: 13, bored: 4, look: 0.75 }, proud: { side: 2.1, back: -0.4, roam: 6, bored: 8, look: 0.4 }, fierce: { side: 2, back: -1.8, roam: 10, bored: 6, look: 0.6 }, shy: { side: 1.2, back: 2, roam: 4, bored: 11, look: 0.3 },
};

export class Companion {
  constructor(c) { this.c = c; this.g = c.game; this.S = STYLE[c.nature.temper] || STYLE.calm; this.side = R() < 0.5 ? -1 : 1; this.still = 0; this.script = null; this.wait = 0; this.t = 0; this.warnAt = 0; this.far = 0; this.trail = []; this.trailT = 0; this.glance = 3; this.lost = 0; }
  end() { this.script = null; }
  start(gen, name) { this.script = gen; this.name = name; this.wait = 0; this.arrive = false; this.c.state = name; }
  drop() { if (!this.script) return; this.script = null; this.name = ''; const c = this.c; c.calm(); c.stop(); c.lookAt(null); }
  tick(dt) {
    const c = this.c, p = this.g.player; if (!c.alive || c.hold || !p?.pos) return; const lead = p.body || p, d = flat(c.pos, lead.pos), dy = lead.pos.y - c.pos.y, sp = p.vel ? Math.hypot(p.vel.x, p.vel.z) : 0; this.moving = sp > 0.6; this.still = this.moving ? 0 : this.still + dt; this.trailT -= dt; this.danger(dt, p);
    if (this.moving && this.trailT < 0 && this.g.world.groundAt(p.pos.x, p.pos.y, p.pos.z) > p.pos.y - 0.6) { this.trailT = 0.45; const T = this.trail; if (T.length > 24) T.push(T.shift().copy(p.pos)); else T.push(p.pos.clone()); } // footprints to follow round corners
    if (d > 46 || Math.abs(dy) > 26 || (this.lost > 3.2 && d > 9)) { this.catchUp(p); return; } if (this.name === 'pet' || this.name === 'eat') { this.run(dt); return; }
    const max = 5.5 + c.size * 0.9, near = this.moving ? 3.2 + c.radius : max; if (this.moving || d > max + this.S.roam) this.drop();
    if (this.script) { this.run(dt); return; }
    // the spot beside the player, turned with the walking direction
    const yaw = this.moving ? Math.atan2(p.vel.x, p.vel.z) : p.yaw, s = this.S, k = 0.8 + c.radius, sx = Math.sin(yaw), sz = Math.cos(yaw), bk = this.g.combat?.inFight ? 1 : s.back * (sp > 6 ? 0.4 : 1); a.set(p.pos.x + sz * this.side * s.side * k - sx * bk * k, p.pos.y, p.pos.z - sx * this.side * s.side * k - sz * bk * k); const q = flat(a, c.pos);
    if (c.nature.flies) { const over = this.g.world.waterAt(p.pos.x, p.pos.z) > p.pos.y - 1, high = lead.medium === 'air' || dy > 5; if (high || over || (this.moving && sp > 6.5) || d > 14) c.fly(high ? clamp(lead.pos.y - Math.max(c.ground, c.water) + 0.6, 1.5, 200) : 2 + c.size * 0.45); else if (!this.moving && d < max) c.landNow(); } if (c.medium === 'water') c.depth = p.pos.y < c.water - 1.6 ? c.water - p.pos.y - 0.8 : 0;
    if (this.moving || d > max) { this.lost = c.trapped > 2 || (c.stuck || 0) > 1 || (d > this.far - 0.2 && d > 12) ? this.lost + dt : Math.max(0, this.lost - dt * 2); this.far = d; if (q > (this.moving ? 0.7 : 1.4)) { let to = a; if ((c.trapped > 0 || c.stuck) && this.trail.length) { let bd = 1e9; for (const t of this.trail) { const e = flat(t, p.pos); if (flat(t, c.pos) < 9 && e < bd && e < d) { bd = e; to = t; } } } const speed = clamp(sp + (q - 0.6) * 1.15, c.cruise * 0.7, Math.max(c.top, sp * 1.3, 9)); c.moveTo(to, speed, { near: 0.6 }); } else c.stop(); if ((this.glance -= dt) < 0) { this.glance = rand(3, 7); c.lookAt(c.lookTo ? null : R() < s.look ? this.interest() : p); } return; }
    if (c.arrived || !c.goal || d < near) { if (c.goal && d < near) c.stop(); } this.lost = 0; if (this.still > 1.2) this.start(this.pass(p), 'idle');
  }
  run(dt) { const c = this.c; if (this.arrive) { this.limit -= dt; if (c.goal && !c.arrived && this.limit > 0) return; this.arrive = false; c.stop(); } else if ((this.wait -= dt) > 0) return; const r = this.script.next(); if (r.done) { this.script = null; this.name = ''; c.lookAt(null); return; } if (r.value === -1) { this.arrive = true; this.limit = 7; } else this.wait = r.value || 0.1; }
  interest() { let best = null, bd = 26; for (const o of this.c.sys.list) { if (o === this.c || !o.alive) continue; const d = o.pos.distanceTo(this.c.pos); if (d < bd) { bd = d; best = o; } } return best || this.g.people?.nearest?.(this.c.pos, 14) || null; }

  // ---- passing the time ------------------------------------------------------------------------------------
  *pass(p) {
    const c = this.c, s = this.S, ring = this.g.rings?.companionRing, tired = (ring?.rest ?? 100) < 28 || (this.g.world.hour ?? 12) < 5; c.turnTo(p.pos); c.lookAt(p); yield 1.2; c.stop(); yield rand(1.5, 3); c.lookAt(null);
    for (let i = 0; ; i++) {
      const r = R(), long = this.still > 38 || tired; if (long && i > 1 && c.medium === 'ground') { c.turnTo(p.pos); yield 1; c.stop(); c.play('sleep', { loop: true }); yield 60; continue; } // you rest, it rests
      if (r < 0.32) { const it = this.interest(); if (it) { c.lookAt(it); c.turnTo(it.pos); yield rand(1.5, 3); c.stop(); c.lookAt(null); if (it.team === 'wild' && it.size < c.size && R() < 0.3) { yield c.play('happy'); } } else yield 1; }
      else if (r < 0.6) { const an = R() * 6.28, d = rand(2.5, s.roam); a.set(p.pos.x + Math.sin(an) * d, p.pos.y, p.pos.z + Math.cos(an) * d); c.moveTo(a, c.cruise * rand(0.9, 1.4)); yield -1; c.play('eat', { loop: true }); yield rand(1.4, 2.6); c.calm(); } // sniffs at something
      else if (r < 0.72) yield c.play('happy'); else if (r < 0.84) { c.lookAt(p); yield 2.2; c.lookAt(null); } else yield rand(2, s.bored * 0.5); yield rand(0.6, s.bored * 0.4);
    }
  }
  /** Petting: it leans in, closes its eyes, then shows its joy in its own way. */
  pet() { const c = this.c, p = this.g.player; if (c.brain || c.hold || c.air) return false; this.start(this.petted(p), 'pet'); return true; }
  *petted(p) { const c = this.c, T = c.nature.temper; c.stop(); c.calm(); if (c.medium === 'air') { c.landNow(); yield 1; } if (flat(c.pos, p.pos) > 1.4 + c.radius) { const an = Math.atan2(c.pos.x - p.pos.x, c.pos.z - p.pos.z); c.moveTo(a.set(p.pos.x + Math.sin(an) * (1 + c.radius), p.pos.y, p.pos.z + Math.cos(an) * (1 + c.radius)), c.cruise * 1.5); yield -1; } c.turnTo(p.pos); c.lookAt(p); yield 0.7; this.g.audio?.play?.('purr', { pos: c.pos, rate: clamp(2 / c.size, 0.7, 1.5) }); yield c.play('happy'); c.bonePos('head', b); b.y += c.size * 0.2; this.g.fx?.burst?.(b, { cls: 'fairy', size: 0.5, power: 0.3 }); if (T === 'curious' || T === 'fierce') { if (c.medium === 'ground') c.leap(c.nature.P.jump * 0.5, 0); yield 0.7; const y = c.yaw; for (let i = 1; i < 4; i++) { this.sp ||= { x: 0, z: 0 }; this.sp.x = c.pos.x + Math.sin(y + i * 2.1) * 5; this.sp.z = c.pos.z + Math.cos(y + i * 2.1) * 5; c.turnTo(this.sp); yield 0.35; } c.turnTo(p.pos); yield 0.6; } else yield T === 'shy' ? c.play('eat') : 1; yield c.play('happy'); c.lookAt(null); }
  feed() { const c = this.c; if (c.brain || c.hold) return false; this.start(this.fed(this.g.player), 'eat'); return true; }
  *fed(p) { const c = this.c; c.stop(); c.calm(); c.turnTo(p.pos); c.lookAt(p); yield 0.5; c.play('eat', { loop: true }); this.g.audio?.play?.('munch', { pos: c.pos }); yield 2.6; c.calm(); yield c.play('happy'); c.lookAt(null); }

  // ---- danger ----------------------------------------------------------------------------------------------
  danger(dt, p) {
    this.warnAt -= dt; if (this.warnAt > 0 || this.g.combat?.inFight) return; this.warnAt = 0.8; const c = this.c; for (const o of c.sys.list) { if (o.team === 'player' || !o.alive || o.mood === 'sleep') continue; const d = o.pos.distanceTo(p.pos), T = o.nature.temper, bad = (o.boss && d < 60) || (T === 'fierce' && d < 27 + o.size) || (o.mind?.name === 'warning' && d < 24); if (!bad || (o.warnedAt && this.g.time - o.warnedAt < 70)) continue;
      o.warnedAt = this.g.time; this.warnAt = 6; this.drop(); this.start(this.alert(o, p), 'warn'); this.g.bus.emit('companion:warn', { companion: c, threat: o }); this.g.audio?.play?.('growl', { pos: c.pos, rate: clamp(2.4 / c.size, 0.6, 1.6) }); this.g.ui?.toast?.(o.boss ? `${c.name} feels something mighty ahead` : `${c.name} senses danger close by`, { icon: 'eye', kind: 'warn' }); return; }
  }
  *alert(o, p) { const c = this.c; if (c.medium !== 'air') { const an = Math.atan2(o.pos.x - p.pos.x, o.pos.z - p.pos.z); c.moveTo(a.set(p.pos.x + Math.sin(an) * (2 + c.radius), p.pos.y, p.pos.z + Math.cos(an) * (2 + c.radius)), c.top * 0.7); c.lookAt(o); yield -1; } c.turnTo(o.pos); c.play('guard', { loop: true }); yield 1.6; c.calm(); c.play('roar'); yield 1.4; c.lookAt(null); }

  // ---- keeping up ------------------------------------------------------------------------------------------
  catchUp(p) { // close: one great leap. Far or behind the player: it turns to light and lands beside you, never in front of your eyes
    const c = this.c; this.lost = 0; this.trail.length = 0; const yaw = p.camYaw ?? p.yaw, d = flat(c.pos, p.pos), dy = p.pos.y - c.pos.y; for (let i = 0; i < 9; i++) { const an = yaw + Math.PI * (i ? 0 : 0) + (i % 2 ? 1 : -1) * Math.ceil(i / 2) * 0.5, r = 3 + c.radius + (i > 4 ? 1.5 : 0); a.set(p.pos.x + Math.sin(an) * r, p.pos.y, p.pos.z + Math.cos(an) * r); a.y = this.g.world.groundAt(a.x, p.pos.y, a.z); const wet = this.g.world.waterAt(a.x, a.z); if (Math.abs(a.y - p.pos.y) > 3 && wet < p.pos.y - 3 && i < 8) continue; b.copy(a); this.g.world.collide(b, c.radius); if (flat(a, b) > 0.6 && i < 8) continue; if (wet > a.y) a.y = Math.max(a.y, wet - 1); break; }
    if (c.medium === 'ground' && !c.air && d < 24 && dy < 9 && dy > -26 && p.pos.y - a.y < 2) { c.arcTo(a, 1.6 + Math.max(0, dy) * 0.25 + d * 0.06); return; } this.g.fx?.burst?.(c.bonePos('chest', b), { cls: c.cls, size: c.size * 0.7, power: 0.5 }); c.pos.copy(a); c.vel.set(0, 0, 0); c.yaw = c.heading = Math.atan2(p.pos.x - a.x, p.pos.z - a.z); c.air = false; c.arc = 0; c.settle(p.body?.medium === 'air' ? 'air' : undefined); this.g.fx?.burst?.(c.bonePos('chest', b), { cls: c.cls, size: c.size * 0.7, power: 0.5 }); this.g.audio?.play?.('ring_hop', { pos: c.pos });
  }
}
