// All visual effects of battles, rings and transformations. One class, `FX`, used by everybody through game.fx (see ARCHITECTURE.md).
// Everything moves on the graphics card from its birth values; the processor only starts things and moves what follows an actor.
import * as THREE from 'three';
import { CLASSES, IDX, PAL, pal, tint } from './fx/palette.js';
import { makeAtlases } from './fx/atlas.js';
import { U, Ground } from './fx/gpu.js';
import { Sprites } from './fx/sprites.js';
import { Debris } from './fx/debris.js';
import { Strands, Trails } from './fx/strands.js';
import { Decals, Telegraphs, Walls } from './fx/ground.js';
import { Hoops, Domes } from './fx/shells.js';
import { Numbers, Lights, Flash, Ghosts, Shake } from './fx/screen.js';
import { buildKits } from './fx/kits.js';
import { extras } from './fx/extras.js';
import { KINDS } from './fx/cast.js';

const UP = new THREE.Vector3(0, 1, 0), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), q1 = new THREE.Quaternion(), YES = {};
const num = (a, b) => (Number.isFinite(a) ? a : b);

export class FX {
  constructor(game) { this.g = game; this.time = 1; this.jobs = []; this.drivers = []; this.slow = []; this.density = 1; this.tier = game.quality?.name || 'medium'; }

  async init() {
    const g = this.g, parts = g.quality?.parts || 2400, calm = g.settings?.v?.reducedMotion; this.density = Math.min(1.35, Math.max(0.5, parts / 2400)) * (calm ? 0.6 : 1); const k = this.tier === 'low' ? 0.7 : 1;
    this.tex = makeAtlases(g.renderer, this.tier); U.uNoise.value = this.tex.noise.texture; U.uSpr.value = this.tex.sprites.texture; U.uSig.value = this.tex.sigils.texture;
    this.root = new THREE.Group(); this.root.name = 'fx'; this.root.matrixAutoUpdate = false; g.scene.add(this.root); const R = this.root;
    this.ground = new Ground(g); this.kits = extras(buildKits());
    this.decals = new Decals(this, R, Math.round(44 * k)); this.warn = new Telegraphs(this, R, 22); this.walls = new Walls(this, R, 22); this.domes = new Domes(this, R, 44); this.hoops = new Hoops(this, R, 90); this.strands = new Strands(this, R, Math.round(170 * k)); this.trails = new Trails(this, R, 16);
    this.sprites = new Sprites(this, R, parts); this.debris = new Debris(this, R, k); this.numbers = new Numbers(this, R); this.lights = new Lights(this, R, this.tier === 'low' ? 1 : this.tier === 'high' ? 4 : 3); this.screen = new Flash(R); this.ghosts = new Ghosts(this, R, this.tier === 'low' ? 3 : 7); this.shaker = new Shake(g);
    this.pools = [this.decals, this.warn, this.walls, this.domes, this.hoops, this.strands, this.sprites, this.numbers].map((q) => q.pool).concat(this.warn.lines, Object.values(this.debris.pools));
    const wrap = () => { const draw = g.draw; if (!draw || draw.fx) return; g.draw = () => { this.flush(); const s = this.shaker.apply(g.camera); try { draw(); } finally { if (s) this.shaker.undo(g.camera); } }; g.draw.fx = true; }; this.off = g.bus?.on('ready', () => setTimeout(wrap, 0)); if (g.ready) wrap();
  }
  dispose() { this.off?.(); for (const o of [this.decals, this.warn, this.walls, this.domes, this.hoops, this.strands, this.trails, this.sprites.pool, this.debris, this.numbers, this.lights, this.screen, this.ghosts, this.ground]) o.dispose(); for (const t of Object.values(this.tex)) t.dispose(); this.root.removeFromParent(); this.jobs.length = this.drivers.length = 0; }

  update(dt) {
    this.time += dt; U.uT.value = this.time; const s = this.g.world?.sun; if (s?.isLight) { v1.copy(s.position).sub(s.target.position); if (v1.lengthSq() > 0) U.uSunD.value.copy(v1.normalize()); const i = Math.min(1.25, s.intensity / 3); U.uSunC.value.copy(s.color).multiplyScalar(0.85 * i); const a = 0.3 + 0.24 * i; U.uAmbC.value.setRGB(a * 0.96, a, a * 1.06); }
    for (let i = this.jobs.length - 1; i >= 0; i--) if (this.jobs[i].t <= this.time) { const j = this.jobs[i]; this.jobs[i] = this.jobs[this.jobs.length - 1]; this.jobs.pop(); if (!j.off) j.fn(); }
    for (let i = this.drivers.length - 1; i >= 0; i--) { const d = this.drivers[i]; if (d.off || this.time >= d.end) { this.drivers[i] = this.drivers[this.drivers.length - 1]; this.drivers.pop(); d.done?.(!!d.off); continue; } const age = this.time - d.t0; if (age >= 0 && d.fn(age / d.T, dt, age) === false) d.off = true; }
    this.trails.update(dt); this.lights.update(); this.ghosts.update(); const real = this.g.dt || dt; this.screen.update(real); this.shaker.update(real);
    if (this.slow.length) { let m = 1; for (const q of this.slow) { q.t -= real; if (q.t > 0) m = Math.min(m, q.s); } this.slow = this.slow.filter((q) => q.t > 0); this.g.timeScale = this.slow.length ? m : this.baseScale; }
    this.flush();
  }
  flush() { for (const p of this.pools) if (p.hi >= 0 || p.high) p.flush(this.time); }

  // ---------- small services
  kit(cls) { return this.kits[cls] || this.kits.light; }
  color(cls, name = 'main', m = 1) { return tint(cls, name, m); }
  floorAt(x, y, z) { const h = this.ground.at(x, num(y, 0) + 0.4, z), w = this.g.world.waterAt?.(x, z); return w > h && w < h + 60 ? w : h; }
  after(t, fn) { if (t <= 0) { fn(); return { off: true }; } const j = { t: this.time + t, fn, off: false }; this.jobs.push(j); return j; }
  /** runs fn(u 0..1, dt, age) every frame for T seconds; return false to end. done(cut) at the end */
  drive(T, fn, done) { const d = { t0: this.time, T, end: this.time + T, fn, done, off: false }; this.drivers.push(d); return d; }

  // ---------- public effects
  /** the hit of a class: sparks, its ring, its pieces */
  burst(pos, { cls = 'light', size = 1, power = 1, dir = null, ground = true } = {}) { const k = this.kit(cls), s = size, x = pos.x, y = pos.y, z = pos.z, p = 0.6 + 0.4 * power;
    this.hoops.add(k.hoop, x, y, z, null, 0.22 * s, 1.15 * s, 0.42); this.domes.add(k.dome, x, y, z, 0.12 * s, 0.62 * s, 0.3); this.sprites.spray(k.spark, x, y, z, 14 * p, s * 0.9); this.sprites.spray(k.bits, x, y, z, 6 * p, s * 0.85); this.sprites.spray(k.puff, x, y, z, 3 * p, s * 0.7, null, 0, 0.05); this.debris.spray(k.chunk, x, y, z, 5 * p, s * 0.8);
    k.burst?.(this, x, y, z, s, p, dir); this.lights.add(pos, k.light, 0.55 * s, 0.32); if (ground && k.mark && y - this.floorAt(x, y, z) < 1.1 * s) this.mark(k, x, y, z, 0.9 * s, 2.2); }
  mark(k, x, y, z, r, life, delay = 0, o = k.mark) { return this.decals.add(o.code, x, y, z, r * 0.7, r, life, { ...o, grow: 0.08, fadeIn: 0.02, fadeOut: 0.55, inner: o.inner ?? 1 }, delay); }

  shockwave(pos, { cls = 'light', radius = 6, height = 0, time = 0, wall = true, mark = true, power = 1 } = {}) { const k = this.kit(cls), x = pos.x, y = pos.y, z = pos.z, R = radius, T = time || 0.45 + R * 0.055, h = height || 0.55 + R * 0.16;
    if (wall) this.walls.add(k.wall, x, y, z, R * 0.12, R, h, T); if (mark) this.decals.add(k.hoop.tile, x, y, z, R * 0.15, R * 1.04, T * 1.35, { ...k.hoop, alpha: 0.9, grow: 0.8, fadeIn: 0.03, fadeOut: 0.4, inner: 0, spin: (k.hoop.spin || 0) * 0.5 }); const m = Math.min(1.6, 0.6 + R * 0.1), P = k.puffRing;
    this.sprites.spray(P, x, y + 0.3, z, (8 + R * 1.6) * power, m, null, R * 0.2); this.sprites.spray(k.sparkRing, x, y + 0.3, z, (10 + R * 1.5) * power, m, null, R * 0.25); this.debris.spray(k.chunkRing, x, y + 0.25, z, (4 + R) * power, m * 0.85, null, R * 0.25); k.shock?.(this, x, y, z, R, T, m); this.lights.add(v1.set(x, y + 1.2, z), k.light, 0.5 + R * 0.12, T); }

  /** follows from and to as long as they live: pass vectors you keep updating. Returns { set(from,to), stop() } */
  beam(from, to, { cls = 'light', width = 0.6, time = 0.8, impact = true } = {}) {
    const k = this.kit(cls), S = this.strands, a = from.clone(), b = to.clone(), id = [], w = width, T = time + 0.16; let live = true, F = from, G = to; const add = (P, m, extra) => { const i = S.line({ ...P, taper: 5, grow: 0.12 / T, tail: 1, ...extra }, a, b, T, 0, 1, w * m); id.push([i, S.pool.gen[i], 0]); return i; };
    const hx = (P, r, turns, spin, m) => { const i = S.helix({ ...P, taper: 5, grow: 0.16 / T, tail: 1 }, a, b, r * 0.5, r, turns, T, 0, 1, spin, w * m); id.push([i, S.pool.gen[i], 1]); }; const L = a.distanceTo(b);
    if (k.beam) k.beam(this, add, hx, w, L); else { add(k.line, 1, { amp: 0 }); hx(k.line2, w * 1.25, L * 0.22, -5, 0.35); }
    let em = 0, rg = 0; const dir = b.clone().sub(a).normalize(); this.hoops.add(k.hoop, a.x, a.y, a.z, dir, w * 0.7, w * 2.1, 0.45); const stopL = this.lights.add(b, k.light, 1, T, true);
    const d = this.drive(T, (u, dt) => { a.copy(F); b.copy(G); for (const q of id) q[2] ? S.setHelix(q[0], q[1], a, b) : S.setEnds(q[0], q[1], a, b); if (u > 1 - 0.18 / T) return; em += dt * 34 * this.density; rg += dt; dir.copy(b).sub(a).normalize();
      if (rg > 0.13) { rg = 0; this.hoops.add(k.hoop, a.x + dir.x * 0.4, a.y + dir.y * 0.4, a.z + dir.z * 0.4, dir, w * 0.8, w * 1.7, 0.5, 0, v2.copy(dir).multiplyScalar(L / 0.5 * 0.9)); if (impact) this.hoops.add(k.hoop, b.x - dir.x * 0.25, b.y - dir.y * 0.25, b.z - dir.z * 0.25, dir, w * 0.6, w * 2.6, 0.34); }
      while (em > 1) { em--; if (impact) { v2.copy(dir).negate(); this.sprites.spray(k.sparkCone, b.x, b.y, b.z, 1, 0.75 + w * 0.3, v2); if (Math.random() < 0.4) this.sprites.spray(k.bits, b.x, b.y, b.z, 1, 0.6 + w * 0.5); } if (Math.random() < 0.35) this.sprites.spray(k.wake, a.x, a.y, a.z, 1, 0.4 + w * 0.3, null, 0); } });
    if (impact) this.after(0.1, () => { if (live) this.burst(b, { cls, size: 0.7 + w * 0.8, ground: false }); });
    return { set(f, t) { if (f) F = f; if (t) G = t; }, stop: () => { if (!live) return; live = false; for (const q of id) if (S.pool.gen[q[0]] === q[1]) { const o = q[0] * S.pool.F, D = S.pool.data, age = this.time - D[o + 3]; D[o + 7] = age + 0.18; S.pool.end[q[0]] = this.time + 0.18; D[o + 28] = 0; S.pool.mark(q[0]); } d.off = true; stopL(); } };
  }

  /** o.onUpdate(p, dt) may move or steer it; return true to make it hit now. p = {pos, dir, speed, size, cls, age, alive, hit(target), kill()} . target: homing, gravity: falls, range: metres */
  projectile({ from, dir, speed = 22, cls = 'light', size = 1, look = null, target = null, turn = 3, gravity = 0, range = 45, onUpdate = null, onHit = null, burst = true, delay = 0 }) {
    const k = this.kit(look && this.kits[look] ? look : cls), fx = this, s = size, p = { pos: from.clone(), dir: dir.clone().normalize(), speed, size, cls, age: 0, dist: 0, alive: true, target, vy: 0 }; const parts = []; let q = q1.clone(), em = 0, rg = 0, stops = [];
    const start = () => { if (!p.alive) return; k.body_(fx, p, s, parts, stops); fx.hoops.add(k.hoop, p.pos.x, p.pos.y, p.pos.z, p.dir, 0.2 * s, 0.95 * s, 0.38); fx.sprites.spray(k.sparkCone, p.pos.x, p.pos.y, p.pos.z, 7, 0.7 * s, p.dir); };
    const end = (t, hit) => { if (!p.alive) return; p.alive = false; for (const a of parts) a.kill(); for (const f of stops) f(); if (hit) { if (burst) fx.burst(p.pos, { cls, size: 1.05 * s, dir: p.dir }); onHit?.(p.pos, t, p); } else { fx.sprites.spray(k.bits, p.pos.x, p.pos.y, p.pos.z, 5, 0.6 * s); } };
    p.hit = (t = null) => end(t, true); p.kill = () => end(null, false);
    const run = (u, dt) => { if (!p.alive) return false; p.age += dt; if (p.target && p.target.alive !== false) { const T = p.target; if (T.bonePos) T.bonePos('chest', v1); else v1.copy(T.pos || T); v1.sub(p.pos); const l = v1.length(); v1.multiplyScalar(1 / (l || 1)); p.dir.lerp(v1, Math.min(1, turn * dt * (1 + p.age * 1.5))).normalize(); }
      if (gravity) { v1.copy(p.dir).multiplyScalar(p.speed); v1.y -= gravity * dt; p.speed = v1.length(); p.dir.copy(v1).multiplyScalar(1 / p.speed); } p.pos.addScaledVector(p.dir, p.speed * dt); p.dist += p.speed * dt; q.setFromUnitVectors(UP, p.dir); for (const a of parts) a.move(p.pos, p.dir, q, p.age); em += dt * 30 * fx.density; rg += p.speed * dt; while (em > 1) { em--; fx.sprites.spray(Math.random() < 0.6 ? k.wake : k.puffSoft, p.pos.x, p.pos.y, p.pos.z, 1, 0.55 * s, null, 0.08 * s); if (Math.random() < 0.3) fx.sprites.spray(k.spark, p.pos.x, p.pos.y, p.pos.z, 1, 0.45 * s); } if (rg > 2.6) { rg = 0; fx.hoops.add(k.hoop, p.pos.x, p.pos.y, p.pos.z, p.dir, 0.3 * s, 0.75 * s, 0.4); }
      if (onUpdate && onUpdate(p, dt) === true) { p.hit(p.target); return false; } if (!p.alive) return false; if (p.pos.y < fx.floorAt(p.pos.x, p.pos.y, p.pos.z) + 0.12) { p.pos.y += 0.1; p.hit(null); return false; } if (p.dist > range) { p.kill(); return false; } };
    if (delay > 0) this.after(delay, () => { if (!p.alive) return; start(); this.drive(12, run); }); else { start(); this.drive(12, run); } return p;
  }

  trail(object, { cls = 'light', width = 0.35, time = 0.45, second = false, paint = null } = {}) { const k = this.kit(cls), P = paint || (second ? k.line2 : k.line); return this.trails.add(object, P, width, time); }

  /** the element lives around an actor until stop() */
  aura(actor, { cls = actor.cls || actor.data?.cls || 'light', strength = 1, feet = true } = {}) { const k = this.kit(cls), s = this.scale(actor); let em = 0, rg = 1, sw = 0.4, st = 0; const c = v2.clone(); const d = this.drive(1e9, (u, dt) => { if (actor.alive === false) return false; const p = actor.pos, h = actor.height || 1.8, r = (actor.radius || 0.5); em += dt * 13 * strength * this.density; rg += dt; sw += dt; while (em > 1) { em--; this.sprites.spray(k.moteCol, p.x, p.y + 0.1, p.z, 1, 0.7 + s * 0.35, null, r * 1.35); if (Math.random() < 0.25 * strength) this.sprites.spray(k.wake, p.x, p.y + h * Math.random() * 0.8, p.z, 1, 0.45 + 0.2 * s, null, r); }
      if (feet && rg > 1.05) { rg = 0; this.decals.add(k.hoop.tile, p.x, p.y, p.z, r * 1.5, r * 2.1, 1.5, { ...k.hoop, alpha: 0.5 * Math.min(1, strength), fadeIn: 0.35, fadeOut: 0.5, inner: 0.7, spin: (k.hoop.spin || 0) * 0.4 }); } if (sw > 1.1 / strength) { sw = Math.random() * 0.4; c.set(p.x, p.y + 0.1, p.z); v1.set(p.x, p.y + h * 1.05, p.z); this.strands.helix({ ...k.line2, alpha: 0.75 }, c, v1, r * 1.5, r * 0.9, 1.1, 0.95, 0, 0.8 + s * 0.2, 2.2, 0, YES.v); } }); return () => { d.off = true; }; }

  /** kind: 'mark' (the class's own mark), 'pool' (a living patch of the element), 'crack', 'scorch', 'frost', 'splat', 'ring' (its emblem). returns { stop() } */
  decal(pos, { cls = 'earth', radius = 2, time = 4, kind = 'mark', yaw, alpha = 1 } = {}) { const k = this.kit(cls), N = { crack: 12, splat: 13, frost: 14, scorch: 15 }; let i; if (kind === 'pool') i = this.decals.add(16 + k.i, pos.x, pos.y, pos.z, radius * 0.25, radius, time, { a: k.wall.a, b: k.wall.b, grow: 0.35 / time, fadeIn: 0.05 / time, fadeOut: 1 - 0.5 / time, yaw, alpha }); else if (kind === 'ring') i = this.decals.add(k.hoop.tile, pos.x, pos.y, pos.z, radius, radius, time, { ...k.hoop, reveal: 0.35 / time, fadeIn: 0.02, fadeOut: 1 - 0.4 / time, inner: 1, yaw, alpha, spin: (k.hoop.spin || 0) * 0.25 }); else i = this.decals.add(N[kind] ?? k.mark.code, pos.x, pos.y, pos.z, radius * 0.8, radius, time, { ...k.mark, grow: 0.1 / time, fadeIn: 0.03 / time, fadeOut: 0.55, yaw, alpha: (k.mark.alpha ?? 1) * alpha }); const g = this.decals.pool.gen[i]; return { stop: (fade = 0.5) => this.decals.finish(i, g, fade) }; }

  /** warning on the ground before an attack. circle: radius. cone: radius + angle (radians, whole opening). line: length + width (or radius = half width). returns cancel() */
  telegraph(shape, { pos, yaw = 0, radius = 3, length = 0, angle = 1.2, width = 0, time = 1, cls = 'fire', color = null } = {}) { const c = color ? (Array.isArray(color) ? color : new THREE.Color(color).toArray()) : this.kit(cls).warn; const h = shape === 'line' ? this.warn.add(shape, pos.x, pos.y, pos.z, yaw, length || 8, width || radius * 2, time, c) : this.warn.add(shape, pos.x, pos.y, pos.z, yaw, radius || length, shape === 'cone' ? angle : 6.3, time, c); return () => h.pool.kill(h.i, h.gen); }

  /** kinds: hit crit hurt heal miss weak strong block xp text */
  number(pos, text, o = {}) { this.numbers.add(pos, text, typeof o === 'string' ? { kind: o } : o); }
  shake(amount = 0.4, time = 0.35) { this.shaker.add(amount, time); }
  flash(color = '#ffffff', amount = 0.35, time = 0.2) { const c = Array.isArray(color) ? color : PAL[color] ? pal(color).hot : new THREE.Color(color).toArray(); const calm = this.g.settings?.v?.reducedMotion; this.screen.add(c, Math.min(calm ? 0.14 : 0.8, amount), calm ? Math.max(0.35, time) : time, 0.35); }
  slowmo(scale = 0.25, time = 0.3) { if (!this.slow.length) this.baseScale = this.g.timeScale || 1; const s = Math.max(0.02, scale); this.slow.push({ s, t: time }); this.g.timeScale = Math.min(this.g.timeScale, s); }
  light(pos, color, power = 1, time = 0.4) { const c = Array.isArray(color) ? color : PAL[color] ? pal(color).main : new THREE.Color(color).toArray(); return this.lights.add(pos, c, power, time); }
  /** frozen after-image of an actor (or any Object3D) in the colours of a class */
  ghost(actor, { cls = 'electric', time = 0.4, strength = 1 } = {}) { const k = this.kit(cls); this.ghosts.add(actor.root || actor, k.dome.a, k.dome.b, time, Math.max(0.25, k.add), strength); }
  scale(actor) { const h = actor?.height || 1.8; return Math.min(2.6, Math.max(0.65, h / 2.2)); }

  /** complete show for a move. returns { hits:[seconds from now], end, pos, cancel(), trigger() }. extra options: range, radius, time, wind, power, onHit(pos,target), scale */
  cast(kind, cls, o = {}) { const f = KINDS[kind] || KINDS.burst; return f(this, this.kit(cls), o); }
}
