// Shows a match: bodies, blows, camera and ceremony. The engine decides everything; this file only looks at it (between two steps it blends positions, and it turns the engine's events into the effects, sounds and motions of the normal fighting system).
import * as THREE from 'three';
import { THING } from './engine.js';
import { Round, SEAT, FLOOR } from './round.js';
import { STATUS_CLASS } from '../combat/moves.js';
import { natureOf, sizeAt } from '../creatures/nature.js';
import { clamp, lerp, damp, dampAng, angDiff } from '../util.js';

const V = new THREE.Vector3(), W = new THREE.Vector3(), L = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), M4 = new THREE.Matrix4(), v3 = () => new THREE.Vector3();
const HEIGHT = 58, stopper = (s) => (typeof s === 'function' ? s : typeof s?.stop === 'function' ? () => s.stop() : null), LOOKS = { ring: 'slam', gust: 'wave', shot: 'bolt' };

export class Stage {
  constructor(g) { this.g = g; this.round = new Round(g); this.bodies = [[], []]; this.rings = [[], []]; this.mid = v3(); this.things = new Map(); this.auras = new Map(); this.people = []; this.shot = null; this.t = 0; this.camYaw = 0; this.look = { x: 0, y: 0 }; this.camPos = v3(); this.camLook = v3(); this.slow = 0; this.rate = 1; this.on = false; this.warns = new Map(); }

  // ---------- coming and going ----------
  /** Lifts the Round over `pos` and calls the six creatures. The match must exist already. */
  async open(m, pos, o = {}) {
    const g = this.g, w = g.world; this.m = m; await this.round.build(); let top = -1e9; for (let i = 0; i < 40; i++) { const t = i * 0.785, r = [0, 11, 22, 32, 42][i % 5]; const y = w.heightAt?.(pos.x + Math.cos(t) * r, pos.z + Math.sin(t) * r) ?? 0; if (y > top) top = y; } const lift = g.query?.get('flat') ? 34 : HEIGHT; this.mid.set(pos.x, Math.max(top, pos.y ?? -1e9, 0) + lift, pos.z); this.yaw = o.yaw ?? 0; this.cos = Math.cos(this.yaw); this.sin = Math.sin(this.yaw);
    const c = this.mid, S = this, floorAt = (x, top2, z) => { const dx = x - c.x, dz = z - c.z, d = Math.hypot(dx, dz); if (top2 < c.y - 3) return -Infinity; if (d < FLOOR + 1.4) return d > FLOOR + 0.1 ? c.y + 0.36 : c.y; const lx = dx * S.cos - dz * S.sin, lz = dx * S.sin + dz * S.cos; return Math.abs(lx) < 2.9 && Math.abs(Math.abs(lz) - SEAT) < 2.9 ? c.y : -Infinity; };
    if (w.addSolid) this.unsolid = w.addSolid({ x: c.x, z: c.z, r: 24, floorAt, push() {}, inside: () => false }); else { const old = w.groundAt; w.groundAt = function (x, y, z) { const f = floorAt(x, y + 1.2, z); return f > -1e9 ? f : old.call(this, x, y, z); }; this.unsolid = () => { w.groundAt = old; }; }
    this.round.show(c, this.yaw); this.on = true; this.camYaw = this.yaw; this.snap = true;
    const jobs = m.sides.map((s) => s.team.map(async (f) => { const n = natureOf(f.data), p = this.world(f.pos.x, f.pos.z, v3()); const b = await g.creatures.spawn(f.id, { stage: f.stage, risen: f.risen, level: f.level, pos: p, yaw: f.yaw + this.yaw, team: s.i === this.mine ? 'player' : 'match', scale: f.size / Math.max(0.2, sizeAt(n, f.stage, f.risen)) }); if (!b) return null; if (!this.on || this.m !== m) { b.dispose?.(); return null; } b.worn = true; b.hold = true; b.wild = false; b.root.visible = false; b.maxHp = f.maxHp; b.hp = f.hp; b.radius = f.radius; this.bodies[s.i][f.slot] = b; return b; }));
    for (const s of m.sides) for (const f of s.team) { let r = null; try { r = g.rings?.model?.(f.id, { stage: f.stage }); } catch (e) { r = null; } if (r) { this.fitRing(r); this.round.root.add(r); r.position.copy(this.round.stands[s.i][f.slot]); this.rings[s.i][f.slot] = r; } }
    await this.seat(o); await Promise.all(jobs.flat()); for (const s of m.sides) for (const f of s.team) { f.lx = f.pos.x; f.ly = f.pos.y; f.lz = f.pos.z; f.lyaw = f.yaw; } this.warm();
  }
  get mine() { return this.side || 0; }
  fitRing(r) { const box = new THREE.Box3().setFromObject(r), s = box.getSize(V); r.scale.multiplyScalar(0.95 / Math.max(0.01, s.x, s.y, s.z)); }
  /** You stand on one balcony, the other side's person (when they are somebody you know) on the other. */
  async seat(o) {
    const g = this.g, p = g.player; this.back = { pos: p.pos.clone(), yaw: p.yaw, controlled: p.controlled, camYaw: p.camYaw }; const at = this.world(0, this.mine ? SEAT : -SEAT, v3()); at.y = this.mid.y; p.controlled = false; p.pos.copy(at); p.vel?.set(0, 0, 0); p.yaw = this.yaw + (this.mine ? Math.PI : 0); p.walker?.reset?.(); if (p.last) p.last?.copy?.(p.pos); p.lockTarget = null;
    const npc = o.npc && g.data.npcs?.[o.npc]; if (!npc) return; try { const { Humanoid } = await import('../people/humanoid.js'), h = new Humanoid(g, { look: npc.look || {} }); await h.ready; if (!this.on) { h.dispose?.(); return; } h.root.position.copy(this.world(0, this.mine ? -SEAT : SEAT, V)).setY(this.mid.y); h.root.rotation.y = this.yaw + (this.mine ? 0 : Math.PI); g.scene.add(h.root); this.people.push(h); } catch (e) { console.warn('arena guest: ' + String(e?.message || e).slice(0, 160)); }
  }
  warm() { for (const l of this.bodies) for (const b of l) if (b) b.root.visible = true; try { this.g.renderer.compile?.(this.g.scene, this.g.camera); } catch (e) { /* only a warm-up */ } for (const l of this.bodies) for (const b of l) if (b) b.root.visible = false; }
  close() {
    if (!this.on) return; this.on = false; const g = this.g, p = g.player; for (const t of this.things.values()) t.stop?.(); this.things.clear(); for (const s of this.auras.values()) s?.(); this.auras.clear(); for (const s of this.warns.values()) s?.(); this.warns.clear(); for (const l of this.bodies) { for (const b of l) b?.dispose?.(); l.length = 0; } for (const l of this.rings) { for (const r of l) { r?.removeFromParent(); r?.userData?.release?.(); } l.length = 0; } for (const h of this.people) h.dispose?.(); this.people.length = 0; this.round.hide(); this.unsolid?.(); this.unsolid = null;
    const b = this.back; if (b) { p.pos.copy(b.pos); p.yaw = b.yaw; p.camYaw = b.camYaw; p.vel?.set(0, 0, 0); p.controlled = b.controlled !== false; p.walker?.reset?.(); if (p.last) p.last?.copy?.(p.pos); p.cam?.snap?.(); } this.back = null; this.m = null; this.shot = null;
  }
  dispose() { this.close(); this.round.dispose(); }

  // ---------- places ----------
  world(x, z, out) { out.set(this.mid.x + x * this.cos + z * this.sin, this.mid.y, this.mid.z - x * this.sin + z * this.cos); return out; }
  body(f) { return f ? this.bodies[f.side]?.[f.slot] : null; }
  mark() { for (const s of this.m.sides) for (const f of s.team) { f.lx = f.pos.x; f.ly = f.pos.y; f.lz = f.pos.z; f.lyaw = f.yaw; } for (const t of this.m.things) { t.lx = t.x; t.ly = t.y; t.lz = t.z; } }

  // ---------- every frame ----------
  /** alpha 0..1 = how far we are between the last step and the next one. */
  update(dt, alpha) {
    const m = this.m; if (!m || !this.on) return; this.t += dt; this.round.update(dt, this.t); const p = this.g.player; p.mercy = Math.max(p.mercy || 0, 0.5);
    for (const s of m.sides) for (const f of s.team) {
      const b = this.body(f), r = this.rings[s.i][f.slot], out = f === s.active && m.phase !== 'intro' || f === s.active && m.phaseT < m.rules.intro - 0.9; if (r) { const down = !f.alive; r.rotation.y += dt * (down ? 0 : out ? 0.3 : 1.1); const home = this.round.stands[s.i][f.slot]; r.position.y = damp(r.position.y, down ? home.y - 0.62 : home.y + 0.06 * Math.sin(this.t * 1.7 + f.slot * 2), 5, dt); r.rotation.x = damp(r.rotation.x, down ? 1.4 : 0, 5, dt); const q = out && !down ? 0.55 : 1; r.userData.q = damp(r.userData.q ?? 1, q, 6, dt); }
      if (!b) continue; const home = !f.alive && b.homeAt !== undefined && this.t > b.homeAt, show = f === s.active && out && !home; if (home && b.root.visible) this.goHome(f, b, r); if (b.root.visible !== show && (show || f.alive || home || f !== s.active)) { b.root.visible = show; if (show) { this.place(f, b, 1); b.wx = undefined; } } if (show) this.place(f, b, alpha); b.hp = f.hp;
    }
    for (const [t, x] of this.things) if (x.pos) { const a = t.lx === undefined ? 1 : alpha, y0 = t.ly ?? t.y; this.world(lerp(t.lx ?? t.x, t.x, a), lerp(t.lz ?? t.z, t.z, a), x.pos); x.pos.y += lerp(y0, t.y, a); if (t.vx !== undefined) { const l = Math.hypot(t.vx, t.vz) || 1; x.dir.set((t.vx * this.cos + t.vz * this.sin) / l, 0, (-t.vx * this.sin + t.vz * this.cos) / l); } x.v?.set?.(x.pos, x.dir); }
    for (const h of this.people) h.update(dt); this.camera(dt);
  }
  place(f, b, a) { const jump = Math.abs(f.pos.x - f.lx) + Math.abs(f.pos.z - f.lz) > 4; if (jump) a = 1; this.world(lerp(f.lx, f.pos.x, a), lerp(f.lz, f.pos.z, a), b.pos); b.pos.y += lerp(f.ly, f.pos.y, a); b.yaw = b.heading = this.yaw + f.lyaw + angDiff(f.lyaw, f.yaw) * a; b.root.rotation.y = b.yaw; }

  // ---------- camera: behind you, your opponent always in front ----------
  camera(dt) {
    const m = this.m, cam = this.g.camera, real = Math.min(0.05, this.g.dt || dt), calm = this.g.settings?.v?.reducedMotion; let fov = 52; const s = this.shot; if (s) { s.t += real; if (s.t >= s.time) { this.shot = null; this.snap = !!s.cut; } else if (!calm || s.always) { s.fn(clamp(s.t / s.time), V, L); fov = s.fov || 50; this.set(cam, V, L, fov, s.t < real * 1.5 || s.hard ? 1 : 1 - Math.exp(-9 * real)); return; } }
    const me = this.body(m.sides[this.mine].active), foe = this.body(m.sides[1 - this.mine].active); if (!me || !foe) { this.ring(0.5, 24, 10); this.set(cam, V, L, 50, 1); return; }
    const I = this.g.input, k = (this.g.settings?.v?.sensitivity || 1) * 0.0022; this.look.x = clamp(this.look.x - I.look.x * k, -1.1, 1.1); this.look.y = clamp(this.look.y + I.look.y * k, -0.25, 0.7); if (Math.abs(I.look.x) + Math.abs(I.look.y) < 0.5) { this.look.x = damp(this.look.x, 0, 1.2, real); this.look.y = damp(this.look.y, 0, 1.2, real); }
    const dx = foe.pos.x - me.pos.x, dz = foe.pos.z - me.pos.z, d = Math.hypot(dx, dz), want = Math.atan2(dx, dz); this.camYaw = this.snap ? want : dampAng(this.camYaw, want, d < 1.6 ? 1.2 : 5.5, real); this.sep = this.snap ? d : damp(this.sep ?? d, d, 5, real); const y = this.camYaw + 0.26 + this.look.x, h = Math.max(me.height || 1.5, 1.1), back = clamp(4.3 + this.sep * 0.3 + h * 0.75, 5.4, 11.5), up = 1.55 + h * 0.55 + this.sep * 0.1 + this.look.y * back;
    V.set(me.pos.x - Math.sin(y) * back, lerp(this.mid.y, me.pos.y, 0.35) + up, me.pos.z - Math.cos(y) * back); const q = 0.46; L.set(lerp(me.pos.x, foe.pos.x, q), this.mid.y + lerp(h, foe.height || 1.5, 0.5) * 0.62 + (me.pos.y - this.mid.y) * 0.25, lerp(me.pos.z, foe.pos.z, q)); this.set(cam, V, L, fov, this.snap ? 1 : 1 - Math.exp(-11 * real)); this.snap = false;
  }
  set(cam, p, l, fov, k) { this.camPos.lerp(p, k); this.camLook.lerp(l, k); cam.position.copy(this.camPos); M4.lookAt(this.camPos, this.camLook, UP); cam.quaternion.setFromRotationMatrix(M4); if (Math.abs(cam.fov - fov) > 0.05) { cam.fov += (fov - cam.fov) * k; cam.updateProjectionMatrix(); } cam.updateMatrixWorld(); }
  ring(k, dist, h) { const t = this.yaw + k * Math.PI * 2; V.set(this.mid.x + Math.sin(t) * dist, this.mid.y + h, this.mid.z + Math.cos(t) * dist); L.copy(this.mid); L.y += 1; }
  film(time, fn, o = {}) { this.shot = { t: 0, time, fn, ...o }; }
  /** Moves around one body. a0, a1 in radians from its front. */
  around(b, time, o = {}) { const h = b.height || 1.5, r = Math.max(b.radius || 0.6, h * 0.5), d0 = (o.d0 || 3.4) * r + 1.2, d1 = (o.d1 || 3) * r + 1.2; this.film(time, (k, p, l) => { const e = k * k * (3 - 2 * k), t = b.yaw + lerp(o.a0 ?? 0.7, o.a1 ?? -0.3, e), d = lerp(d0, d1, e); p.set(b.pos.x + Math.sin(t) * d, b.pos.y + h * lerp(o.h0 ?? 0.35, o.h1 ?? 0.7, e), b.pos.z + Math.cos(t) * d); l.set(b.pos.x, b.pos.y + h * 0.52, b.pos.z); }, o); }
  /** The opening: the whole Round from outside, then the two sides, then down behind your own creature. */
  opening(time) { const S = this; this.film(time * 0.42, (k, p, l) => { const e = k * k * (3 - 2 * k), t = S.yaw + lerp(2.5, 1.75, e), d = lerp(44, 20, e); p.set(S.mid.x + Math.sin(t) * d, S.mid.y + lerp(20, 5, e), S.mid.z + Math.cos(t) * d); l.copy(S.mid); l.y += lerp(-2, 1.2, e); }, { hard: true, fov: 46 }); }

  // ---------- events ----------
  sound(name, b, gain = 1) { this.g.audio?.play?.(name, b?.pos ? { pos: b.pos, gain } : { gain }); }
  chest(b, out) { if (b.bonePos) b.bonePos('chest', out); if (!b.bonePos || !Number.isFinite(out.x)) out.set(b.pos.x, b.pos.y + (b.height || 1.5) * 0.55, b.pos.z); return out; }
  number(b, text, kind) { if (!b) return; this.chest(b, W); W.y += (b.height || 1.5) * 0.45; this.g.fx?.number?.(W, String(text), { kind, actor: b }); }
  dirOf(A, out) { return out.set(A.dir.x * this.cos + A.dir.z * this.sin, 0, -A.dir.x * this.sin + A.dir.z * this.cos); }
  aura(f, key, o) { const k = f.side * 10 + f.slot + key, b = this.body(f); this.auras.get(k)?.(); this.auras.delete(k); if (o && b) { const s = stopper(this.g.fx?.aura?.(b, o)); if (s) this.auras.set(k, s); } }
  stopFor(f) { const h = String(f.side * 10 + f.slot); for (const [k, s] of this.auras) if (k.startsWith(h) && !/^\d/.test(k.slice(h.length))) { s(); this.auras.delete(k); } this.warns.get(f)?.(); this.warns.delete(f); }
  cast(A, kind, x) { const K = A.K, b = this.body(A.actor), t = this.body(A.target); if (!b) return; const dir = this.dirOf(A, v3()); this.g.fx?.cast?.(kind, A.cls, { actor: b, target: t, dir, power: A.move.power, range: A.move.range, radius: K.R?.(A) || (kind === 'wave' ? clamp(A.move.range || 14, 8, 18) : 0), length: K.len?.(A), angle: (K.half || 0.9) * 2, time: A.act, speed: kind === 'wave' ? 16.3 : 0, finisher: A.finisher, scale: 1, combat: true, ...x }); }
  slowmo(k, t) { if (this.g.settings?.v?.reducedMotion) t *= 0.5; this.rate = Math.min(this.rate, k); this.slow = Math.max(this.slow, t); }
  /** Speed of the match on this screen, for slow moments. Never used when a friend is on the other end. */
  pace(dt) { if (this.slow > 0) { this.slow -= dt; if (this.slow <= 0) this.rate = 1; } return this.rate; }

  show(e) {
    const g = this.g, fx = g.fx, a = e.a, b = this.body(a), mine = a && a.side === this.mine; switch (e.t) {
      case 'wind': { const A = e.A; if (!b) return; if (A.basic) { b.play(A.step.anim, { time: A.w + A.act + A.rec, wind: A.w, step: a.combo }); this.sound('swing', b, 0.7); return; } b.play(A.K.anim, { time: A.w + A.act + A.rec, wind: A.w, move: A.move }); this.sound('windup', b, 0.6); const s = stopper(fx?.windup?.(b, { cls: A.cls, kind: A.move.kind, time: A.w, power: A.move.power, finisher: A.finisher })); this.warns.get(a)?.(); let w = null; const t = !mine && A.K.tele?.(A); if (t) { const d = this.dirOf(A, V), yaw = Math.atan2(d.x, d.z), f = t.fwd || 0; w = stopper(fx?.telegraph?.(t.shape, { pos: v3().set(b.pos.x + d.x * f, this.mid.y, b.pos.z + d.z * f), yaw, radius: t.radius, length: t.length, width: t.shape === 'line' ? t.radius * 2 : 0, angle: t.angle, time: A.w, cls: A.cls, soft: A.K.soft, hard: A.K.hard, actor: b })); } this.warns.set(a, () => { s?.(); w?.(); }); return; }
      case 'fire': { const A = e.A; if (!b) return; if (A.basic) { const s = A.step, k = Object.keys(LOOKS).find((q) => s[q]); this.cast(A, k ? LOOKS[k] : s.anim === 'bite' ? 'bite' : 'slash', { side: s.side, small: true, radius: s.ring || s.len + A.radius }); return; } this.sound('cast_' + A.move.kind, b); this.sound('cast_' + A.cls, b, 0.7); this.cast(A, A.move.kind, {}); this.round.light(A.cls, 0.6); if (A.K.moving) { const s = stopper(fx?.trail?.(b.root, { cls: A.cls, width: 0.8 + a.radius, time: A.act + 0.15 })); if (s) setTimeout(s, (A.act + 0.2) * 1000); } return; }
      case 'end': { this.warns.get(a)?.(); this.warns.delete(a); return; }
      case 'cast': return;
      case 'hit': return this.hit(e, b, mine);
      case 'block': { if (!b) return; this.chest(b, W); fx?.burst?.(W, { cls: 'light', size: 0.6, power: 0.5, ground: false }); this.number(b, e.n, 'block'); this.sound('guard', b); return; }
      case 'broken': { b?.play('stagger', { time: 1 }); this.number(b, 'Guard broken', 'stagger'); this.sound('guard_break', b); fx?.shake?.(0.35, 0.3); return; }
      case 'guard': { b?.play('guard', { loop: true }); return; }
      case 'perfect': { if (!b) return; this.number(b, e.guard ? 'Perfect guard' : 'Perfect dodge', 'perfect'); this.sound(e.guard ? 'perfect' : 'perfect_dodge', b); if (e.guard) { this.chest(b, W); fx?.burst?.(W, { cls: 'light', size: 1.4, power: 1, ground: false }); fx?.shockwave?.(b.pos, { cls: 'light', radius: 3 }); } else fx?.ghost?.(b, { cls: b.cls, time: 0.5 }); this.slowmo(0.4, 0.28); return; }
      case 'dodge': { if (!b) return; const s = Math.sin(this.yaw), c = Math.cos(this.yaw); b.play('dodge', { dir: v3().set(a.dodgeX * c + a.dodgeZ * s, 0, -a.dodgeX * s + a.dodgeZ * c), time: 0.45 }); this.sound('dodge', b, mine ? 1 : 0.6); const st = stopper(fx?.trail?.(b.root, { cls: b.cls, width: 0.5 + a.radius * 0.5, time: 0.35 })); if (st) setTimeout(st, 400); return; }
      case 'jump': { b?.play('jump'); return; }
      case 'flinch': { b?.play('hit'); if (e.word) this.number(b, e.word, 'word'); return; }
      case 'stagger': { if (!b) return; if (!e.on) return; b.play('stagger', { time: e.time }); this.sound('stagger', b); this.number(b, 'Staggered', 'stagger'); fx?.shockwave?.(b.pos, { cls: 'light', radius: 3.4 }); fx?.shake?.(0.35, 0.3); this.slowmo(0.45, 0.3); return; }
      case 'bonk': { if (!b) return; fx?.burst?.(this.chest(b, W), { cls: 'earth', size: 1.4, power: 1 }); this.sound('bonk', b); b.play('stagger', { time: 0.9 }); return; }
      case 'grab': { this.body(e.target)?.play('stagger', { time: e.time }); this.sound('grab', b); return; }
      case 'throw': { const t = this.body(e.target); if (t) fx?.shockwave?.(t.pos, { cls: b?.cls, radius: 3 }); fx?.shake?.(0.3, 0.25); return; }
      case 'status': { this.aura(a, 's' + e.name, e.on ? { cls: STATUS_CLASS[e.name], strength: 0.45, status: e.name } : null); if (e.on) { this.number(b, e.word, 'status'); this.sound('status_' + e.name, b, 0.7); } return; }
      case 'shield': { this.aura(a, 'shield', e.on ? { cls: a.cls, strength: 1, shield: true, time: e.time } : null); if (e.on) this.sound('shield', b); else if (e.broken) { this.number(b, 'Broken', 'block'); this.sound('shield_break', b); } return; }
      case 'shieldhit': { if (b) { fx?.burst?.(this.chest(b, W), { cls: a.cls, size: 0.6, power: 0.5, ground: false }); this.sound('shield_hit', b); } return; }
      case 'buff': { this.aura(a, 'buff', e.on ? { cls: a.cls, strength: 0.8, buff: true, time: e.time } : null); if (e.on) { this.number(b, 'Power up', 'word'); this.sound('buff', b); } return; }
      case 'heal': { this.number(b, '+' + e.n, 'heal'); this.sound('heal', b, 0.6); return; }
      case 'blink': { if (b) b.body.visible = !e.on; return; }
      case 'reaction': { if (!b) return; const from = this.body(e.from), mark = STATUS_CLASS[this.markOf(e.id)] || e.cls; if (fx?.reaction) fx.reaction(mark, e.cls, b, { name: e.name }); else fx?.burst?.(this.chest(b, W), { cls: e.cls, size: 2.2, power: 1.3 }); this.sound('reaction', b); this.sound('reaction_' + e.id, b, 0.8); this.round.light(mark, 1); this.round.light(e.cls, 1); this.slowmo(0.45, 0.26); fx?.shake?.(0.35, 0.3); g.bus.emit('reaction', { id: e.id, name: e.name, text: e.text, target: b, from }); return; }
      case 'blast': { if (b) fx?.shockwave?.(b.pos, { cls: e.cls, radius: Math.min(5, e.r) }); return; }
      case 'thing': return this.thing(e.th); case 'aim': { const t = e.th; this.world(t.x, t.z, W); this.g.fx?.drop?.(W.clone(), { cls: t.cls, time: t.warn, radius: t.r }); this.sound('cast_' + t.cls, { pos: W }, 0.8); return; }
      case 'gone': return this.gone(e.th, e.hit); case 'reflect': { this.number(b, 'Returned', 'perfect'); return; }
      case 'swap': { const o = this.body(e.from); this.stopFor(e.from); if (o) { fx?.burst?.(this.chest(o, W), { cls: o.cls, size: 1.6, power: 0.8 }); o.root.visible = false; } if (b) { a.lx = a.pos.x; a.ly = 0; a.lz = a.pos.z; a.lyaw = a.yaw; b.wx = undefined; b.play('jump'); fx?.tagIn?.(b, b.cls); } this.sound('swap_in', b); this.round.light(a.cls, 1); this.snapSoft = true; return; }
      case 'land': { if (!b) return; fx?.shockwave?.(b.pos, { cls: b.cls, radius: 3.6 }); this.sound('slam', b, 0.8); if (a.freshT > 2) b.play('slam', { time: 0.55, wind: 0.05 }); fx?.shake?.(0.22, 0.2); return; }
      case 'enter': { if (!b) return; a.lx = a.pos.x; a.ly = a.pos.y; a.lz = a.pos.z; a.lyaw = a.yaw; b.wx = undefined; b.root.visible = true; this.place(a, b, 1); const o = this.body(e.from); if (o) { o.root.visible = false; } this.arrive(b); return; }
      case 'finisher': return this.great(e, b); case 'faint': return this.faint(e, b, mine);
    }
  }
  markOf(id) { return { livewire: 'soak', flashfreeze: 'soak', shatter: 'freeze', firestorm: 'burn', steam: 'burn', toxicblaze: 'venom', meteor: 'lift', mudslide: 'crush', strangle: 'root', shortcircuit: 'shock', spellbreak: 'hex', eclipse: 'dazzle', daybreak: 'shade', fullbloom: 'charm' }[id]; }
  /** A creature steps out of its ring at the start or after another one has fallen. */
  arrive(b) { const fx = this.g.fx; fx?.shockwave?.(b.pos, { cls: b.cls, radius: 4.4 }); fx?.burst?.(this.chest(b, W), { cls: b.cls, size: 2, power: 1.1 }); fx?.tagIn?.(b, b.cls); b.play('roar'); this.sound('swap_in', b); this.sound('roar', b, 0.8); this.round.light(b.cls, 1); }
  hit(e, b, mine) {
    if (!b) return; const fx = this.g.fx, r = (b.radius || 0.5) * 0.7, kx = e.kx * this.cos + e.kz * this.sin, kz = -e.kx * this.sin + e.kz * this.cos, k = e.finisher ? 2.2 : e.heavy || e.crit ? 1.35 : 0.85; this.chest(b, W); W.x -= kx * r; W.z -= kz * r; if (!e.dot) fx?.burst?.(W, { cls: e.cls || 'light', size: k * (e.tick ? 0.5 : 1), power: e.tick ? 0.4 : e.heavy ? 1.2 : 0.8 });
    if (e.n > 0) this.number(b, e.n, mine ? 'hurt' : e.crit ? 'crit' : e.eff > 1.08 ? 'strong' : e.eff < 0.94 ? 'weak' : e.dot ? 'dot' : 'hit'); if (e.word === 'Counter' || e.word === 'Punish') this.number(b, e.word, 'perfect'); if (e.dot) return; this.sound(e.tick ? 'hit_tick' : e.heavy || e.crit ? 'hit_heavy' : 'hit', b); if (e.tick) return; if (e.cls) this.sound('impact_' + e.cls, b, 0.5); if (!e.a.act) b.play('hit', { soft: true });
    if (e.heavy || e.crit || e.finisher) fx?.shake?.(e.finisher ? 0.6 : mine ? 0.32 : 0.2, 0.2);
  }
  // Projectiles and patches. Flying things are driven from here, frame by frame.
  thing(t) {
    const fx = this.g.fx; if (!fx) return; const x = { stop: null, pos: null, dir: null, v: null }; if (t.k === THING.fly || t.k === THING.orb) { x.pos = v3(); x.dir = v3().set(0, 0, 1); t.y ??= 1; this.world(t.x, t.z, x.pos); x.pos.y += t.y; if (t.vx !== undefined) { const l = Math.hypot(t.vx, t.vz) || 1; x.dir.set((t.vx * this.cos + t.vz * this.sin) / l, 0, (-t.vx * this.sin + t.vz * this.cos) / l); } const v = fx.projectile?.({ from: x.pos, dir: x.dir, speed: t.speed || 0, cls: t.cls, size: t.size || 0.6, look: t.look || 'orb', driven: true, body: x }); if (v && typeof v === 'object') { x.v = v.set ? v : null; x.stop = (hit) => (v.stop ? v.stop(hit) : hit ? v.hit?.() : v.kill?.()); } }
    else if (t.k === THING.trap || t.k === THING.pool) { this.world(t.x, t.z, W); x.stop = stopper(fx.decal?.(W.clone(), { cls: t.cls, radius: t.r, time: t.life, kind: t.k === THING.trap ? 'trap' : 'pool' })); } else if (t.k === THING.fall && !t.seek) { this.world(t.x, t.z, W); fx.drop?.(W.clone(), { cls: t.cls, time: t.t, radius: t.r }); } else return; this.things.set(t, x);
  }
  gone(t, hit) { const x = this.things.get(t); this.things.delete(t); const fx = this.g.fx; x?.stop?.(hit); if (!hit) return; if (t.k === THING.fall || t.k === THING.trap) { this.world(t.x, t.z, W); const p = W.clone(); p.y += 0.4; fx?.burst?.(p, { cls: t.cls, size: t.r * 0.8, power: 0.9 }); p.y -= 0.4; fx?.shockwave?.(p, { cls: t.cls, radius: t.r }); this.sound('impact_' + t.cls, { pos: p }, 0.7); if (t.kind === 'assist') { fx?.shake?.(0.3, 0.25); this.round.light(t.cls, 1); } } }
  /** Three rings, one strike. */
  great(e, b) {
    if (!b) return; const fx = this.g.fx; this.sound('finisher', b); this.sound('cast_' + b.cls, b); fx?.flash?.('#fff1cf', 0.3, 0.3); fx?.shockwave?.(b.pos, { cls: b.cls, radius: 5 }); this.round.light(b.cls, 1); for (const f of e.allies) { this.round.light(f.cls, 1); const r = this.rings[f.side][f.slot]; if (r) { r.getWorldPosition(W); fx?.burst?.(W, { cls: f.cls, size: 1.4, power: 1, ground: false }); } } this.around(b, 1.15, { a0: 0.9, a1: 0.25, d0: 3.6, d1: 2.5, h0: 0.2, h1: 0.75, fov: 44, hard: true });
  }
  faint(e, b, mine) { this.stopFor(e.a); if (!b) return; b.play('faint'); b.homeAt = this.t + 1.5; this.sound('faint', b); this.g.fx?.shake?.(0.4, 0.35); this.slowmo(0.3, 0.8); const o = this.body(this.m.sides[1 - e.a.side].active); if (o && !mine) this.around(b, 1.7, { a0: 1.6, a1: 1.0, d0: 4.6, d1: 5.4, h0: 0.7, h1: 1.1, fov: 46 }); }
  /** A fallen creature becomes light again and rests in its ring: nothing lies in the way of the next one. */
  goHome(f, b, r) { const fx = this.g.fx; fx?.burst?.(this.chest(b, W), { cls: b.cls, size: 1.5, power: 0.7, ground: false }); this.sound('ring_recall', b, 0.6); if (r) { r.getWorldPosition(W); fx?.burst?.(W, { cls: b.cls, size: 0.8, power: 0.6, ground: false }); } }
  /** The end: the winner in the middle of the picture. */
  finale(won, w) { const b = w >= 0 ? this.body(this.m.sides[w].active) : null, fx = this.g.fx; if (b) { b.play('happy', { loop: true }); this.around(b, 60, { a0: 0.6, a1: -9, d0: 4.6, d1: 5.6, h0: 0.55, h1: 0.8, fov: 44, always: true }); for (let i = 0; i < 3; i++) fx?.after?.(0.25 + i * 0.35, () => { if (this.on) { fx.shockwave?.(b.pos, { cls: this.m.sides[w].team[i % this.m.sides[w].team.length].cls, radius: 5 + i * 3 }); } }); for (const f of this.m.sides[w].team) this.round.light(f.cls, 1.6); } try { this.g.player.play?.(won ? 'cheer' : 'nod'); this.people[0]?.play?.(won ? 'clap' : 'cheer'); } catch (e) { /* a missing gesture is fine */ } }
}
