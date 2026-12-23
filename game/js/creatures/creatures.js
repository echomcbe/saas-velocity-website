// All living creatures: spawning, updating by distance, looking them up. See body.js (how they move), life.js (what they do), spawn.js (who lives where), companion.js (the one that walks with you), view.js (models), nature.js (species facts).
import * as THREE from 'three';
import { Creature } from './body.js';
import { Spawner, stageFor } from './spawn.js';
import { Companion } from './companion.js';
import { natureOf, bodyPowers, sizeAt } from './nature.js';
import { Mind, awake } from './life.js';
import { viewReady, modelTools } from './view.js';

export { Creature, natureOf, bodyPowers, sizeAt, stageFor, awake };
const FAR = { low: [26, 60, 190], medium: [42, 90, 280], high: [62, 130, 380] }, STEP = [0, 1 / 32, 1 / 14, 1 / 5, 1 / 2.5], THINK = [0.12, 0.2, 0.34, 0.6, 1.1], v = new THREE.Vector3(), w = new THREE.Vector3();

export class Creatures {
  constructor(g) { this.g = g; this.list = []; this.groups = new Set(); this.frustum = new THREE.Frustum(); this.ball = new THREE.Sphere(); this.pm = new THREE.Matrix4(); this.spawner = new Spawner(this); this.tick = 0; this.slow = 0; this.stats = { shown: 0, near: 0, moved: 0 }; this.auras = new Map(); }
  async init() {
    await viewReady(); await this.spawner.init(); const g = this.g, on = (n, f) => g.bus.on(n, f); if (g.query?.get('wild') === '0') this.spawner.enabled = false;
    on('hit', (e) => { const t = e.target; if (t?.sys !== this) return; this.lift(t); if (t.mind && !t.brain && t.wild && !t.boss && e.from) t.mind.hurt(e.from); }); on('faint', (e) => this.fainted(e.actor, e.by)); on('ring:recall', () => {}); on('player:respawn', () => { for (const c of this.list) if (c.wild && !c.boss) c.mind?.stop?.(); });
    on('boss:end', (e) => { if (e.won && e.creature?.lair) (this.spawner.beaten ||= new Set()).add(e.creature.id); }); g.save?.slice?.('creatures', () => ({ beaten: [...(this.spawner.beaten || [])] }), (s) => { this.spawner.beaten = new Set(s.beaten || []); });
  }

  // ---- making and finding ------------------------------------------------------------------------------------
  /** Puts a creature in the world. Resolves when its body can be seen. o: stage, level, pos, yaw, wild, boss, team, uid, skin, scale, medium ('air' to start flying). */
  async spawn(id, o = {}) {
    const rec = this.g.data.byId[id] || this.g.data.creatures[0] || { id, name: id, cls: 'fire', draft: true }; const c = new Creature(this, rec, { ...o, pos: o.pos || this.g.player.pos }); this.list.push(c); const d = c.pos.distanceTo(this.g.camera.position), far = c.wild && !c.boss && d > FAR[this.q][0] * 1.1; c.body.visible = false; await c.view.want(far ? 1 : 0); c.body.visible = true; c.tier = far ? 2 : 0; if (c.gone) return null; if (c.rare) this.shine(c); c.view.update(0.01); return c;
  }
  get q() { return FAR[this.g.quality?.name] ? this.g.quality.name : 'medium'; }
  nearest(pos, r = 40, f) { let b = null, bd = r; for (const c of this.list) { if (!c.alive || c.worn) continue; const d = c.pos.distanceTo(pos) - c.radius * 0.5; if (d < bd && (!f || f(c))) { b = c; bd = d; } } return b; }
  within(pos, r, f, out = []) { out.length = 0; for (const c of this.list) if (c.alive && c.pos.distanceTo(pos) < r && (!f || f(c))) out.push(c); return out; }
  /** Speeds, jump, swim and flight a body gives the player: see bodyPowers in nature.js. Takes a Creature, a ring entry or an id. */
  powers(x, stage) { return x?.powers || bodyPowers(this.g.data.byId[x?.id || x] || { id: x?.id || x, cls: 'fire' }, stage || x?.stage || 3); }
  sizeOf(id, stage = 3) { return sizeAt(natureOf(this.g.data.byId[id] || { id }), stage); }
  nature(id) { return natureOf(this.g.data.byId[id] || { id }); }
  levelAt(x, z) { return this.spawner.levelAt(x, z); }
  get companion() { const c = this.g.rings?.companion; return c && !c.gone && c.mind?.pet ? c : null; }
  pet() { const c = this.companion; return !!c && c.pos.distanceTo(this.g.player.pos) < 4 + c.radius * 2 && c.mind.pet(); }
  remove(c) { const i = this.list.indexOf(c); if (i >= 0) { this.list[i] = this.list[this.list.length - 1]; this.list.pop(); } this.auras.get(c)?.(); this.auras.delete(c); }

  // ---- help for minds ----------------------------------------------------------------------------------------
  /** Something a hunter may chase for show. */
  prey(c) { let b = null, bd = 48; const sea = c.nature.P.sea; for (const o of this.list) { if (o === c || !o.wild || !o.alive || o.boss || o.brain || o.id === c.id || !o.group || o.size > c.size * 0.95 || o.nature.temper === 'fierce' || sea !== o.nature.P.sea || (o.medium === 'air' && c.medium !== 'air') || o.nature.legendary) continue; const d = o.pos.distanceTo(c.pos); if (d < bd) { b = o; bd = d; } } return b; }
  /** Asks the fight system to take this creature over. False when there is none (it then bluffs). */
  engage(c, target) { if (this.fighting(c)) return true; const k = this.g.combat; if (!k?.engage) return false; try { k.engage(c, target?.body || target); } catch (e) { console.error('engage: ' + (e?.stack || e)); } return this.fighting(c); }
  fighting(c) { return !!c.brain || c.fight?.brain?.mode === 'fight'; }
  splash(c, k = 1, spout = false) { if (c.tier > 2 || !c.seen) return; v.set(c.pos.x, Number.isFinite(c.water) && c.water > -1e6 ? c.water : c.pos.y, c.pos.z); const f = this.g.fx; if (spout) v.y += 0.6; f?.splash ? f.splash(v, k * Math.min(3, c.size * 0.5)) : f?.burst?.(v, { cls: 'water', size: k * Math.min(2.5, c.size * 0.4), power: 0.6 * k, splash: true }); this.g.audio?.play?.('splash', { pos: v, gain: Math.min(1, 0.35 * k), rate: Math.max(0.6, Math.min(1.5, 2 / c.size)) }); }
  lift(c) { if (c.view.loop === 'sleep' || c.view.loop === 'eat') c.calm(); }
  shine(c) { const stop = this.g.fx?.aura?.(c, { cls: 'light', strength: 0.6 }); if (typeof stop === 'function') this.auras.set(c, stop); this.g.bus.emit('creature:rare', { creature: c }); }
  fainted(c, by) { if (!c || c.sys !== this || c.faintAt) return; c.alive = false; c.faintAt = this.g.time; c.brain = null; c.stop(); if (c.view.loop !== 'faint' && c.anim !== 'faint') c.play('faint'); if (c.wild) this.spawner.lost(c); c.group?.scare?.(by?.pos || c.pos, 1.2); }

  // ---- every frame -------------------------------------------------------------------------------------------
  update(dt) {
    const g = this.g, cam = g.camera, D = FAR[this.q], p = g.player?.pos; if (!p) return; this.tick++; cam.updateMatrixWorld(); this.pm.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); this.frustum.setFromProjectionMatrix(this.pm); const st = this.stats; st.shown = st.near = st.moved = 0;
    for (let i = this.list.length - 1; i >= 0; i--) {
      const c = this.list[i]; if (!c) continue; if (c.worn) { c.body.visible = true; c.view.shadows(true); if (c.view.level) c.view.want(0); c.ride(dt); st.shown++; continue; }
      if (c.faintAt && !c.keep && g.time - c.faintAt > 7 && c.wild) { c.dispose(); continue; }
      const war = this.fighting(c), own = c.team === 'player' || c.boss || war, d = c.pos.distanceTo(cam.position); this.ball.center.set(c.pos.x, c.pos.y + c.size * 0.45, c.pos.z); this.ball.radius = c.size * 1.35; const seen = (c.seen = d < D[2] + c.size * 30 && this.frustum.intersectsSphere(this.ball)); c.body.visible = seen; const k = Math.max(1, c.size / 2.4), near = d < D[0] * k, tier = own ? 0 : near ? (seen ? 0 : 2) : d < D[1] * k ? (seen ? 1 : 3) : seen ? 2 : 4; c.tier = tier; if (seen) st.shown++; if (tier === 0) st.near++;
      if (c.view.level === 1 ? d < D[0] * k * 0.92 && (seen || d < 22) : !own && d > D[0] * k * 1.25) c.view.want(c.view.level === 1 ? 0 : 1); if (c.view.shadow !== (seen && d < 34 * k)) c.view.shadows(seen && d < 34 * k);
      c.acc += dt; const every = STEP[tier]; if (c.acc < every) continue; const s = Math.min(c.acc, 0.5); c.acc = 0; st.moved++; c.tacc = (c.tacc || 0) + s;
      if (c.tacc >= THINK[tier]) { const t = c.tacc; c.tacc = 0; if (!war && !c.hold) { if (c.team === 'player' && c.follow) { if (!(c.mind instanceof Companion)) c.mind = new Companion(c); c.mind.tick(t); } else if (c.group && c.mind) { if (c.fought) { c.fought = false; c.mind.stop(); c.alt = 0; c.group.mood = 'rest'; c.group.until = g.time + 8; } c.mind.tick(t); } } else if (war) { c.fought = true; if (c.mind?.script) { c.mind.script = null; c.calm(); c.face = null; c.arriveSoft = true; c.brave = false; c.depth = c.size * 0.3; if (c.nature.flies && c.medium === 'air') c.alt = 1.2 + c.size * 0.35; } } c.think(t); }
      if (tier === 4 && c.view.loop === 'sleep') continue; if (s > 0.12) { c.move(s / 2); c.move(s / 2); } else c.move(s); if (seen) c.show(s); else c.sync = true;
    }
    this.apart(dt); this.slow -= dt; if (this.slow <= 0) { this.slow = 0.7; for (const G2 of this.groups) { if (!G2.members.length) { this.groups.delete(G2); continue; } G2.think(0.7); } this.bosses(p); } this.spawner.update(dt);
  }
  apart(dt) { // bodies do not stand inside each other
    const L = this.list, odd = this.tick & 1; for (let i = odd; i < L.length; i += 2) { const c = L[i]; if (c.tier > 1 || c.worn || !c.alive || c.hold) continue; for (let j = 0; j < L.length; j++) { const o = L[j]; if (o === c || !o.alive || o.hold) continue; const dx = c.pos.x - o.pos.x, dz = c.pos.z - o.pos.z, m = (c.radius + o.radius) * 0.95, d2 = dx * dx + dz * dz; if (d2 > m * m || d2 < 1e-6 || Math.abs(c.pos.y - o.pos.y) > (c.height + o.height) * 0.5) continue; const d = Math.sqrt(d2), f = Math.min(0.12, (m - d) * Math.min(1, 9 * dt)) * (o.worn || o.boss ? 1 : o.radius / (c.radius + o.radius)); c.pos.x += (dx / d) * f; c.pos.z += (dz / d) * f; } if (this.g.player.mode !== 'creature') { const q = this.g.player.pos, dx = c.pos.x - q.x, dz = c.pos.z - q.z, m = c.radius * 0.8 + 0.35, d = Math.hypot(dx, dz); if (d < m && d > 0.01 && Math.abs(q.y - c.pos.y) < c.height && c.size < 3) { const f = Math.min(0.1, (m - d) * 0.3); c.pos.x += (dx / d) * f; c.pos.z += (dz / d) * f; } } }
  }
  bosses(p) { // the arena creature wakes when you step inside its ring
    const k = this.g.combat; if (!k?.startBoss || k.boss || !this.g.player.alive || this.g.player.controlled === false) return; for (const s of this.spawner.special.values()) { const c = s.c; if (!c || !c.alive || c.hold || c.brain || s.kind !== 'arena' || s.quiet > this.g.time) continue; if (Math.hypot(p.x - s.x, p.z - s.z) < s.r * 0.62 && Math.abs(p.y - c.pos.y) < 25) { s.quiet = this.g.time + 20; if (this.g.story?.boss?.(c, s) === true) continue; k.startBoss(c, { arena: { pos: new THREE.Vector3(s.x, c.pos.y, s.z), radius: s.r, id: s.key, cls: s.cls } }); } }
  }
  clear() { this.spawner.reset(); for (const c of [...this.list]) if (c.wild) c.dispose(); this.groups.clear(); }
  /** One line about cost, for tests. */
  report() { const t = { list: this.list.length, groups: this.groups.size, ...this.stats, states: {} }; for (const c of this.list) t.states[c.state] = (t.states[c.state] || 0) + 1; return t; }
}
export { Mind, w };
