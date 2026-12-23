// All living creatures: spawning, updating by distance, looking them up. See body.js (how they move), life.js (what they do), spawn.js (who lives where), companion.js (the one that walks with you), view.js (models), nature.js (species facts).
import * as THREE from 'three';
import { Creature } from './body.js';
import { Spawner, stageFor } from './spawn.js';
import { Companion } from './companion.js';
import { natureOf, bodyPowers, sizeAt } from './nature.js';
import { Mind, awake } from './life.js';
import { viewReady } from './view.js';
import { Settler } from './settler.js';
import { raidParty, raidTick } from './raid.js';
import { Night, dark } from './night.js';
import { Peace } from './peace.js';
import { foldNow, foldTick, narrow, FOLDED } from './fold.js';
import { clamp } from '../util.js';

export { Creature, Settler, natureOf, bodyPowers, sizeAt, stageFor, awake, narrow, FOLDED };
const FAR = { low: [26, 60, 190], medium: [42, 90, 280], high: [62, 130, 380] }, STEP = [0, 1 / 32, 1 / 14, 1 / 5, 1 / 2.5], THINK = [0.12, 0.2, 0.34, 0.6, 1.1], v = new THREE.Vector3(), w = new THREE.Vector3();

export class Creatures {
  constructor(g) { this.g = g; this.list = []; this.groups = new Set(); this.frustum = new THREE.Frustum(); this.ball = new THREE.Sphere(); this.pm = new THREE.Matrix4(); this.spawner = new Spawner(this); this.night = new Night(this); this.peace = new Peace(this); this.tick = 0; this.slow = 0; this.stats = { shown: 0, near: 0, moved: 0 }; this.auras = new Map(); }
  async init() {
    await viewReady(); await this.spawner.init(); const g = this.g, on = (n, f) => g.bus.on(n, f); if (g.query?.get('wild') === '0') this.spawner.enabled = false;
    on('hit', (e) => { const t = e.target; if (t?.sys !== this) return; this.lift(t); if (t.mind && !t.brain && t.wild && !t.boss && e.from) t.mind.hurt(e.from); else if (t.lair && e.from) this.challenge(t); }); on('faint', (e) => this.fainted(e.actor, e.by)); on('ring:recall', () => {}); on('player:respawn', () => { for (const c of this.list) if (c.wild && !c.boss) c.mind?.stop?.(); });
    on('boss:end', (e) => { if (e.won && e.creature?.lair) (this.spawner.beaten ||= new Set()).add(e.creature.id); }); g.save?.slice?.('creatures', () => ({ beaten: [...(this.spawner.beaten || [])] }), (s) => { this.spawner.beaten = new Set(s.beaten || []); });
  }

  // ---- making and finding ------------------------------------------------------------------------------------
  /** Puts a creature in the world. Resolves when its body can be seen. o: stage, level, pos, yaw, wild, boss, team, uid, skin, scale, medium ('air' to start flying). */
  async spawn(id, o = {}) {
    const rec = this.g.data.byId[id] || this.g.data.creatures[0] || { id, name: id, cls: 'fire', draft: true }; const c = new Creature(this, rec, { ...o, pos: o.pos || this.g.player.pos }); this.list.push(c); if (c.team === 'player' && !c.settler) foldNow(c); const d = c.pos.distanceTo(this.g.camera.position), far = c.wild && d > FAR[this.q][0] * Math.max(1.1, c.size / 2.4); c.body.visible = false; await c.view.want(far ? 1 : 0); c.body.visible = true; c.tier = far ? 2 : 0; if (c.gone) return null; if (c.rare) this.shine(c); c.view.update(0.01); return c;
  }
  get q() { return FAR[this.g.quality?.name] ? this.g.quality.name : 'medium'; }
  nearest(pos, r = 40, f) { let b = null, bd = r; for (const c of this.list) { if (!c.alive || c.worn) continue; const d = c.pos.distanceTo(pos) - c.radius * 0.5; if (d < bd && (!f || f(c))) { b = c; bd = d; } } return b; }
  within(pos, r, f, out = []) { out.length = 0; for (const c of this.list) if (c.alive && c.pos.distanceTo(pos) < r && (!f || f(c))) out.push(c); return out; }
  /** Speeds, jump, swim and flight a body gives the player: see bodyPowers in nature.js. Takes a Creature, a ring entry or an id. */
  powers(x, stage) { return x?.powers || bodyPowers(this.g.data.byId[x?.id || x] || { id: x?.id || x, cls: 'fire' }, stage || x?.stage || 3); }
  /** Half the length in metres a creature will have when it comes out of its ring here (folded in villages, houses and caves): for the place where it appears. */
  halfAt(id, stage = 3, pos = null, risen = false) { const s = this.sizeOf(id, stage, risen), w = this.g.world; if (s <= FOLDED || !pos) return s / 2; const v = this.night?.village?.(pos), roof = w.ceilingAt ? w.ceilingAt(pos.x, pos.y + 0.5, pos.z) - pos.y : Infinity; return (v && Math.hypot(v.x - pos.x, v.z - pos.z) < v.r + 2) || w.places?.indoor?.at?.(pos.x, pos.y + 0.5, pos.z) || roof < s * 0.8 ? FOLDED / 2 : s / 2; }
  /** Metres from end to end. risen: a legendary in its second stage. */
  sizeOf(id, stage = 3, risen = false) { return sizeAt(natureOf(this.g.data.byId[id] || { id }), stage, risen); }
  nature(id) { return natureOf(this.g.data.byId[id] || { id }); }
  levelAt(x, z) { return this.spawner.levelAt(x, z); }
  get companion() { const c = this.g.rings?.companion; return c && !c.gone && c.mind?.pet ? c : null; }
  pet() { const c = this.companion; return !!c && c.pos.distanceTo(this.g.player.pos) < 4 + c.radius * 2 && c.mind.pet(); }
  /** Gives the creature that walks with you a task: 'stay | follow | fetch | gather | guard | hunt | scout', target = a place, thing or animal (found by itself when missing). False when it cannot. Events: companion:order, companion:pick {target, got}, companion:done {order, ok, found}. */
  command(c, order, target) { c ||= this.companion; if (!c || c.gone || !c.alive || c.hold || c.worn) return false; if (!(c.mind instanceof Companion)) c.mind = new Companion(c); return c.mind.command(order, target); }
  /** Life at a player's base. settle(creature, {home, radius, nest, food, base}) lets it live there: it rests, plays, eats and sleeps by itself. */
  settle(c, o = {}) { if (!c || c.gone) return null; c.follow = null; c.hold = false; if (c.mind instanceof Settler) c.mind.place(o); else { c.stop(); c.calm(); c.mind = new Settler(c, o); c.settler = true; } return c.mind; }
  /** Walks to the work place and works. o: {pos, job, seconds, yaw | face, play, near, start(c), tick(c, part)}. Resolves true when finished, false when interrupted. Knows farm, dig, mine, chop, gather, water, cook, fire, forge, craft, build, power, cool, light, heal, brew, wind, fish, guard, carry, study. */
  workAt(c, o) { if (!c || c.gone || !c.alive) return Promise.resolve(false); if (!(c.mind instanceof Settler)) this.settle(c, { home: o.home || o.pos }); return c.mind.work(o); }
  /** How hostile a creature is at a place, 0..1: temper, hour, weather, region, noise, light and food all count; 0 inside villages (until the third night in a row). Without a creature: the boldest kinds that live there. See night.js. */
  hostility(pos, c) { return this.night.of(pos, c); }
  /** Tells the animals about a camp or base: {kind:'camp|base', pos, radius, light, food, guard, id}, values 0..1 or functions. Returns a function that ends it. Bases of game.building count by themselves. */
  care(place) { return this.night.care(place); }
  /** The village around a point, or null. */
  villageAt(pos) { return this.night.village(pos); }
  /** Real groups near a place that may come, boldest first: [{group, leader, hostility, distance}]. */
  around(pos, r) { return this.night.around(pos, r); }
  /** Lets one of these groups go for the place now (a night that is slept through). Returns the visit {kind, members, leader, state, nerve, scare(k), retreat(), done} or null. */
  draw(group, place) { return this.night.draw(group, place); }
  /** After the ending: asks a wild creature for a friendly match; false when it does not want to. Events friendly:start {creature}, friendly:end {creature, won}. See peace.js. */
  invite(c) { return this.peace.invite(c); }
  /** Test helper: strangers out of nowhere; see raid.js. */
  raidParty(o) { return raidParty(this, o); }
  remove(c) { if (c.mind instanceof Settler) c.mind.end(); const i = this.list.indexOf(c); if (i >= 0) { this.list[i] = this.list[this.list.length - 1]; this.list.pop(); } this.auras.get(c)?.(); this.auras.delete(c); }

  // ---- help for minds ----------------------------------------------------------------------------------------
  /** Something a hunter may chase for show. */
  prey(c) { let b = null, bd = 48; const sea = c.nature.P.sea; const W = this.g.wildlife?.list; if (W && c.nature.hunter !== false) for (const o of W) { if (!o.alive || !o.pos || (o.size || 1) > c.size || (sea ? o.medium !== 'water' : o.medium === 'water' && !c.nature.swims)) continue; const d = o.pos.distanceTo(c.pos); if (d < bd) { b = o; bd = d; } } if (b) return b; for (const o of this.list) { if (o === c || !o.wild || !o.alive || o.boss || o.brain || o.id === c.id || !o.group || o.size > c.size * 0.95 || o.nature.temper === 'fierce' || sea !== o.nature.P.sea || (o.medium === 'air' && c.medium !== 'air') || o.nature.legendary) continue; const d = o.pos.distanceTo(c.pos); if (d < bd) { b = o; bd = d; } } return b; }
  /** Asks the fight system to take this creature over. False when there is none (it then bluffs). */
  engage(c, target) { if (this.fighting(c)) return true; const k = this.g.combat; if (!k?.engage) return false; try { k.engage(c, target?.body || target); } catch (e) { console.error('engage: ' + (e?.stack || e)); } return this.fighting(c); }
  fighting(c) { return !!c.brain || c.fight?.brain?.mode === 'fight'; }
  /** A foot of a big one comes down (from anim/gait.js) at the place `at`: dust, a deep beat, a soft tremble that fades with distance, and birds go up. power 0..1.5. */
  foot(c, at, power = 1) {
    const s = c.size; if (s < (c.worn ? 3.4 : 4.5) || c.tier > 1 || power < 0.12) return; const g = this.g, p = g.player?.pos; if (!p) return; const d = Math.hypot(p.x - at.x, p.z - at.z), big = clamp((s - 4) / 18), hard = Math.min(1.3, 0.45 + power * 0.7), reach = 10 + s * 3.2;
    const you = c.worn, beat = s > (you ? 3.4 : 6) && d < reach * 2.2 && g.time - (c.beat || 0) > 0.14; if (d < 90) { w.set(at.x, at.y + 0.05, at.z); g.world.flora?.press?.(w, 0.4 + s * 0.07, hard); if (c.seen || you) { const cam = g.camera?.position, near = you ? 0.4 : cam ? clamp((Math.hypot(cam.x - at.x, cam.z - at.z) - 4) / 22, 0.4, 1) : 1; /* a full cloud right before the camera hides the creature: near ones and your own body raise only a low puff, now and then */
        if (near < 0.75 && g.time - (c.puffT || -9) < 0.42) { /* the last puff still hangs there */ } else { c.puffT = g.time; if (s > 6 && beat && near >= 0.75 && g.fx?.stamp) g.fx.stamp(w, { size: s, power: 0.22 + 0.24 * hard, shake: false, mark: false }); else g.fx?.simple?.('dust', w, { n: Math.round((4 + big * 8) * (0.4 + 0.6 * near)), size: Math.min(you ? 1.1 : 3, (0.7 + big * 2.2) * hard * near) }); } } }
    if (beat) { c.beat = g.time; g.audio?.play?.('stomp', { pos: at, gain: clamp((0.35 + big * 0.9) * hard * (you ? 0.8 : 1), 0.2, 1.4), rate: clamp(1.12 - big * 0.5, 0.6, 1.1) }); }
    if (beat && d < reach) { const k = 1 - d / reach, q = you ? (Math.hypot(c.vel.x, c.vel.z) > (c.powers?.run || 8) * 0.7 ? 0.5 : 0.16) : 1; /* your own steps shake the picture only a little */ g.fx?.shake?.((0.012 + 0.07 * big) * k * k * hard * q, 0.16 + 0.22 * big, 1 + big * 2.5); } if (s > 7 && g.time - (c.birds || -9) > 5) { c.birds = g.time; g.wildlife?.scare?.(c.pos, 5 + s * 0.9, c); }
  }
  /** All feet at once: a giant lands, wakes up or grows to its full size. */
  tread(c, power = 1) { this.foot(c, c.pos, power); if (c.size > 6 && c.seen && c.tier < 2) this.g.fx?.shockwave?.(c.pos, { cls: c.cls, radius: c.halfLong + 1.5, wall: false, mark: false, power: 0.4, soft: true }); }
  splash(c, k = 1, spout = false) { if (c.tier > 2 || !c.seen) return; v.set(c.pos.x, Number.isFinite(c.water) && c.water > -1e6 ? c.water : c.pos.y, c.pos.z); const f = this.g.fx; if (spout) v.y += 0.6; f?.splash ? f.splash(v, k * Math.min(3, c.size * 0.5)) : f?.burst?.(v, { cls: 'water', size: k * Math.min(2.5, c.size * 0.4), power: 0.6 * k, splash: true }); this.g.audio?.play?.('splash', { pos: v, gain: Math.min(1, 0.35 * k), rate: Math.max(0.6, Math.min(1.5, 2 / c.size)) }); }
  lift(c) { if (c.view.loop === 'sleep' || c.view.loop === 'eat') c.calm(); }
  shine(c) { const stop = this.g.fx?.aura?.(c, { cls: 'light', strength: 0.6 }); if (typeof stop === 'function') this.auras.set(c, stop); this.g.bus.emit('creature:rare', { creature: c }); }
  fainted(c, by) { if (!c || c.sys !== this || c.faintAt) return; c.alive = false; c.faintAt = this.g.time; c.brain = null; c.stop(); if (c.view.loop !== 'faint' && c.anim !== 'faint') c.play('faint'); if (c.friendly) return; if (c.wild) this.spawner.lost(c); c.group?.scare?.(by?.pos || c.pos, 1.2); }

  // ---- every frame -------------------------------------------------------------------------------------------
  update(dt) {
    const g = this.g, cam = g.camera, D = FAR[this.q], p = g.player?.pos; if (!p) return; this.tick++; cam.updateMatrixWorld(); this.pm.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); this.frustum.setFromProjectionMatrix(this.pm); const st = this.stats; st.shown = st.near = st.moved = 0; this.gloom = 0.12 + 0.88 * dark(g.world.hour ?? 12);
    for (let i = this.list.length - 1; i >= 0; i--) {
      const c = this.list[i]; if (!c) continue; if (c.team === 'player' && !c.settler && !c.hold && c.alive) foldTick(c, dt); if (c.worn) { c.body.visible = true; c.view.shadows(true); if (c.view.level) c.view.want(0); c.ride(dt); st.shown++; continue; }
      if (c.leaving && g.time > c.leaving) { g.fx?.burst?.(c.bonePos('chest', v), { cls: c.cls, size: c.size, power: 0.7 }); c.dispose(); continue; } if (c.faintAt && !c.keep && !c.friendly && g.time - c.faintAt > 7 && c.wild) { c.dispose(); continue; }
      const war = this.fighting(c), n = c.mind?.name, mad = c.worn || c.team === 'player' ? 0 : c.raider ? (c.raider.state === 'flee' ? 0 : c.raider.state === 'come' ? 0.7 : 1) : war || n === 'prowl' || n === 'attack' || n === 'warning' ? 1 : 0; if (c.anger !== mad) c.anger = Math.abs((c.anger || 0) - mad) < 0.02 ? mad : (c.anger || 0) + (mad - (c.anger || 0)) * Math.min(1, dt * 3); const d = c.pos.distanceTo(cam.position), k = Math.max(1, c.size / 2.4), own = (c.team === 'player' && !c.settler) || war || (c.boss && d < D[0] * k * 1.2); this.ball.center.set(c.pos.x, c.pos.y + c.size * 0.45, c.pos.z); this.ball.radius = c.size * 1.35; const seen = (c.seen = d < D[2] + c.size * 30 && this.frustum.intersectsSphere(this.ball)); c.body.visible = seen; const near = d < D[0] * k, tier = own ? 0 : near ? (seen ? 0 : 2) : d < D[1] * k ? (seen ? 1 : 3) : seen ? 2 : 4; c.tier = tier; if (seen) st.shown++; if (tier === 0) st.near++;
      if (c.view.level === 1 ? d < D[0] * k * 0.92 && (seen || d < 22) : !own && d > D[0] * k * 1.25) c.view.want(c.view.level === 1 ? 0 : 1); const shade = seen && d < Math.min(220, 34 * k); if (c.view.shadow !== shade) c.view.shadows(shade);
      c.acc += dt; const every = STEP[tier]; if (c.acc < every) continue; const s = Math.min(c.acc, 0.5); c.acc = 0; st.moved++; c.tacc = (c.tacc || 0) + s;
      if (c.tacc >= THINK[tier]) { const t = c.tacc; c.tacc = 0; if (!war && !c.hold) { if (c.mind instanceof Settler) c.mind.tick(t); else if (c.team === 'player' && c.follow) { if (!(c.mind instanceof Companion)) c.mind = new Companion(c); c.mind.tick(t); } else if (c.group && c.mind) { if (c.fought) { c.fought = false; c.mind.stop(); c.alt = 0; if (!c.raider) { c.group.mood = 'rest'; c.group.until = g.time + 8; } } c.mind.tick(t); } } else if (war) { c.fought = true; if (c.mind?.script) { c.mind.script = null; c.calm(); c.face = null; c.arriveSoft = true; c.brave = false; c.depth = c.size * 0.3; if (c.nature.flies && c.medium === 'air') c.alt = 1.2 + c.size * 0.35; } } if (c.gone) continue; if (!c.riding) c.think(t); } if (c.riding) { if (war || c.hold || !c.alive) { c.riding.p = this.g.player; c.mind?.hopDown?.(); } else { c.body.visible = seen; c.perch(s); continue; } }
      if (tier === 4 && c.view.loop === 'sleep') continue; if (s > 0.12) { c.move(s / 2); c.move(s / 2); } else c.move(s); if (seen) c.show(s); else c.sync = true;
    }
    this.apart(dt); this.slow -= dt; if (this.slow <= 0) { this.slow = 0.7; for (const G2 of this.groups) { if (!G2.members.length) { this.groups.delete(G2); continue; } G2.think(0.7); } if (this.raids) for (const q of this.raids) raidTick(q, this); this.night.tick(0.7); this.peace.tick(); this.bosses(p); this.way(); } this.spawner.update(dt);
  }
  /** Everybody smaller gets out of the way of a walking giant. */
  way() {
    for (const c of this.list) { if (c.size < 6 || !c.alive || c.medium !== 'ground' || c.tier > 2 || !(c.speedNow > 0.7 || (c.worn && Math.hypot(c.vel.x, c.vel.z) > 0.7))) continue; const fx = Math.sin(c.yaw), fz = Math.cos(c.yaw), side = c.size * c.wide * 0.5 + 0.8, ahead = c.halfLong + 3 + (c.speedNow || 0) * 2.2;
      for (const o of this.list) { if (o === c || !o.wild || o.size > c.size * 0.5 || !o.alive || o.brain || o.hold || o.boss || !o.group || !o.mind?.yieldTo || o.mind.rank > 1 || o.mind.name === 'yield' || (o.group === c.group && o.mind.rank > 0) || Math.abs(o.pos.y - c.pos.y) > c.height + 3) continue; const dx = o.pos.x - c.pos.x, dz = o.pos.z - c.pos.z, f = dx * fx + dz * fz; if (f < -1 || f > ahead || Math.abs(dx * fz - dz * fx) > side + o.radius) continue; if (o.view.loop === 'sleep') { o.calm(); o.play('wake'); } o.mind.run('yield', o.mind.yieldTo(c), 2); } }
  }
  apart(dt) { // bodies do not stand inside each other. A body is its hull: one circle for a round one, up to seven along the back of a long one. Fights keep their own distances: whoever is in one is never moved here.
    const L = this.list, odd = this.tick & 1; for (let i = odd; i < L.length; i += 2) { const c = L[i]; if (c.tier > 1 || c.worn || !c.alive || c.hold || c.riding || c.fight?.act || this.fighting(c)) continue; for (let j = 0; j < L.length; j++) { const o = L[j]; if (o === c || !o.alive || o.hold || o.riding) continue; const dx = c.pos.x - o.pos.x, dz = c.pos.z - o.pos.z, m = c.halfLong + o.halfLong, d2 = dx * dx + dz * dz; if (d2 > m * m || d2 < 1e-6 || Math.abs(c.pos.y - o.pos.y) > (c.height + o.height) * 0.5) continue; const deep = overlap(c, o); if (deep <= 0) continue; const mc = c.size * c.size, mo = o.size * o.size, f = Math.min(0.12 + c.size * 0.01, deep * Math.min(1, 9 * dt)) * (o.worn || o.boss ? 1 : mo / (mc + mo)); c.pos.x += out.x * f; c.pos.z += out.z * f; } if (this.g.player.mode !== 'creature') { const q = this.g.player.pos, dx = c.pos.x - q.x, dz = c.pos.z - q.z, m = c.radius * 0.8 + 0.35, d = Math.hypot(dx, dz); if (d < m && d > 0.01 && Math.abs(q.y - c.pos.y) < c.height && c.size < 3.5) { const f = Math.min(0.1, (m - d) * 0.3); c.pos.x += (dx / d) * f; c.pos.z += (dz / d) * f; } } }
  }
  bosses(p) { // the guardian wakes when you step inside its ring, the hidden legendary when you come close
    const k = this.g.combat; if (!k?.startBoss || k.boss || !this.g.player.alive || this.g.player.controlled === false) return;
    for (const s of this.spawner.special.values()) { const c = s.c; if (!c || !c.alive || c.hold || c.brain || s.quiet > this.g.time || Math.abs(p.y - c.pos.y) > 25 || this.peace.gentle(s)) continue; const near = s.kind === 'arena' ? Math.hypot(p.x - s.x, p.z - s.z) < s.r * 0.62 : Math.hypot(p.x - c.pos.x, p.z - c.pos.z) < 11 + c.size * 1.2; if (near) this.challenge(c); }
  }
  /** Starts the boss fight of a legendary. The story may take over by returning true from story.boss(creature, place). */
  challenge(c) { const s = c.lair, k = this.g.combat; if (!s || !k?.startBoss || k.boss) return false; s.quiet = this.g.time + 20; if (this.g.story?.boss?.(c, s) === true) return true; const tier = this.spawner.tier(s), level = this.spawner.bossLevel(s); if (level !== c.level) c.setLevel(level); k.startBoss(c, { tier, arena: { pos: new THREE.Vector3(s.kind === 'lair' ? c.pos.x : s.x, c.pos.y, s.kind === 'lair' ? c.pos.z : s.z), radius: s.r, id: s.key, cls: s.cls } }); return true; }
  clear() { if (this.raids) for (const q of [...this.raids]) q.dispose(); this.spawner.reset(); for (const c of [...this.list]) if (c.wild) c.dispose(); this.groups.clear(); }
  /** One line about cost, for tests. */
  report() { const t = { list: this.list.length, groups: this.groups.size, ...this.stats, states: {} }; for (const c of this.list) t.states[c.state] = (t.states[c.state] || 0) + 1; return t; }
}
/** How deep two bodies stand inside each other (0 or less: not at all); `out` is then the way out for the first. */
const out = { x: 0, z: 0 };
function overlap(c, o) { const cs = Math.sin(c.yaw), cc = Math.cos(c.yaw), os = Math.sin(o.yaw), oc = Math.cos(o.yaw); let best = 0; for (const a of c.hull) { const ax = c.pos.x + cs * a.f, az = c.pos.z + cc * a.f; for (const b of o.hull) { const dx = ax - o.pos.x - os * b.f, dz = az - o.pos.z - oc * b.f, m = (a.r + b.r) * 0.92, d2 = dx * dx + dz * dz; if (d2 >= m * m || d2 < 1e-6) continue; const d = Math.sqrt(d2); if (m - d > best) { best = m - d; out.x = dx / d; out.z = dz / d; } } } return best; }
export { Mind, w, dark, overlap };
