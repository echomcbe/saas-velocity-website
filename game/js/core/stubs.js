// Plain stand-ins with the same functions as the real systems, so every part of the game can be built and tested alone.
import * as THREE from 'three';
import { fbm, dampAng } from '../util.js';

export class World {
  constructor(g) { this.g = g; this.hour = 10; this.weather = 'clear'; this.colliders = []; this.platforms = []; }
  async init() {
    const n = 160, size = 1600, geo = new THREE.PlaneGeometry(size, size, n, n).rotateX(-Math.PI / 2), p = geo.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, this.heightAt(p.getX(i), p.getZ(i))); geo.computeVertexNormals();
    this.mesh = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0x7f9a55, roughness: 1 })); this.mesh.receiveShadow = true; this.g.scene.add(this.mesh); this.g.scene.background = new THREE.Color(0x9cc3e6); this.g.scene.fog = new THREE.Fog(0x9cc3e6, 200, 900);
    this.sun = new THREE.DirectionalLight(0xfff0d8, 3); this.sun.castShadow = true; this.sun.shadow.mapSize.set(1024, 1024); Object.assign(this.sun.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, far: 200 }); this.g.scene.add(this.sun, this.sun.target, new THREE.HemisphereLight(0xcfe4ff, 0x6d6a4a, 1.6));
  }
  heightAt(x, z) { return fbm(x / 180, z / 180, 3) * 9; }
  groundAt(x, y, z) { let h = this.heightAt(x, z); for (const p of this.platforms) if (Math.abs(x - p.x) < p.w / 2 && Math.abs(z - p.z) < p.d / 2 && p.y <= y + 1.2 && p.y > h) h = p.y; return h; }
  waterAt() { return -Infinity; }
  regionAt() { return this.g.data.world?.regions?.[7] || { name: 'Test field' }; }
  addCollider(c) { this.colliders.push(c); return () => this.colliders.splice(this.colliders.indexOf(c), 1); }
  addPlatform(p) { this.platforms.push(p); }
  collide(pos, r) { for (const c of this.colliders) { const dx = pos.x - c.x, dz = pos.z - c.z, d = Math.hypot(dx, dz), m = r + c.r; if (d < m && d > 1e-4 && pos.y < c.y + c.h) { pos.x = c.x + dx / d * m; pos.z = c.z + dz / d * m; } } return pos; }
  update() { const p = this.g.player?.pos; if (p) { this.sun.position.set(p.x + 40, p.y + 70, p.z + 30); this.sun.target.position.copy(p); } }
}

export class Creatures {
  constructor(g) { this.g = g; this.list = []; }
  async init() {}
  async spawn(id, o = {}) {
    const d = this.g.data.byId[id] || { id, name: id, cls: 'fire' }, m = new THREE.Mesh(new THREE.CapsuleGeometry(0.6, 1.2, 6, 12), new THREE.MeshStandardMaterial({ color: this.g.data.classes[d.cls]?.color || '#c66' })); m.position.y = 1.2; m.castShadow = true; const root = new THREE.Group(); root.add(m); root.position.copy(o.pos || this.g.player.pos); this.g.scene.add(root);
    const g = this.g, c = { id, data: d, stage: o.stage || 3, level: o.level || 10, wild: !!o.wild, boss: !!o.boss, team: o.team || (o.wild || o.boss ? 'wild' : 'player'), maxHp: 100 + (o.level || 10) * 12, pos: root.position, vel: new THREE.Vector3(), yaw: 0, radius: 0.8, height: 2.2, root, state: 'idle', alive: true, status: {}, energy: 100,
      play(name) { this.anim = name; return 0.6; }, moveTo(p, speed = 5) { this.goal = p; this.speed = speed; }, stop() { this.goal = null; }, bonePos(n, v) { return v.set(this.pos.x, this.pos.y + (n === 'head' ? 2 : 1), this.pos.z); }, dispose() { g.scene.remove(root); g.creatures.list = g.creatures.list.filter((q) => q !== c); this.alive = false; } };
    c.hp = c.maxHp; this.list.push(c); return c;
  }
  nearest(pos, r = 40, f = () => true) { let b = null, bd = r; for (const c of this.list) { const d = c.pos.distanceTo(pos); if (d < bd && c.alive && f(c)) { b = c; bd = d; } } return b; }
  update(dt) { for (const c of this.list) { if (c.goal) { const dx = c.goal.x - c.pos.x, dz = c.goal.z - c.pos.z, l = Math.hypot(dx, dz); if (l > 0.4) { c.yaw = dampAng(c.yaw, Math.atan2(dx, dz), 8, dt); c.pos.x += dx / l * c.speed * dt; c.pos.z += dz / l * c.speed * dt; } } c.pos.y = this.g.world.groundAt(c.pos.x, c.pos.y, c.pos.z); c.root.rotation.y = c.yaw; } }
}

export class Player {
  constructor(g) { this.g = g; this.pos = new THREE.Vector3(0, 0, 0); this.vel = new THREE.Vector3(); this.yaw = 0; this.camYaw = Math.PI; this.camPitch = 0.28; this.mode = 'human'; this.maxHp = 100; this.hp = 100; this.stamina = 100; this.level = 1; this.xp = 0; this.radius = 0.4; this.height = 1.75; this.alive = true; this.team = 'player'; this.status = {}; this.aim = new THREE.Vector3(0, 0, 1); this.energy = 100; this.maxEnergy = 100; }
  async init() { this.root = new THREE.Group(); const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.35, 1, 6, 12), new THREE.MeshStandardMaterial({ color: 0x3b6ea8 })); m.position.y = 0.85; m.castShadow = true; this.root.add(m); this.g.scene.add(this.root); }
  bonePos(n, v) { return v.set(this.pos.x, this.pos.y + (n === 'head' ? 1.6 : 1.1), this.pos.z); }
  play() { return 0.5; }
  update(dt) {
    const I = this.g.input, C = this.g.camera; this.camYaw -= I.look.x * 0.0025; this.camPitch = Math.min(1.2, Math.max(-0.5, this.camPitch + I.look.y * 0.0022)); const s = Math.sin(this.camYaw), c = Math.cos(this.camYaw), sp = I.is('sprint') ? 9 : 5, x = (-s * I.move.y + c * -I.move.x * -1) , z = (-c * I.move.y - s * I.move.x);
    this.pos.x += x * sp * dt; this.pos.z += z * sp * dt; if (Math.hypot(x, z) > 0.1) this.yaw = dampAng(this.yaw, Math.atan2(x, z), 12, dt); this.g.world.collide(this.pos, this.radius); const h = this.g.world.groundAt(this.pos.x, this.pos.y, this.pos.z); this.vel.y -= 22 * dt; if (I.hit('jump') && this.pos.y <= h + 0.05) this.vel.y = 8; this.pos.y += this.vel.y * dt; if (this.pos.y < h) { this.pos.y = h; this.vel.y = 0; }
    this.root.position.copy(this.pos); this.root.rotation.y = this.yaw; const d = 5.5, cp = Math.cos(this.camPitch); C.position.set(this.pos.x + s * d * cp, this.pos.y + 1.6 + Math.sin(this.camPitch) * d, this.pos.z + c * d * cp); C.position.y = Math.max(C.position.y, this.g.world.heightAt(C.position.x, C.position.z) + 0.4); C.lookAt(this.pos.x, this.pos.y + 1.5, this.pos.z); C.getWorldDirection(this.aim);
  }
}
const quiet = (names) => class { constructor(g) { this.g = g; for (const n of names) this[n] = () => null; } async init() {} update() {} };
export class Rings extends quiet(['add', 'throwRing', 'wear', 'recall', 'transform', 'forge', 'model']) { constructor(g) { super(g); this.owned = []; this.equipped = [null, null, null]; this.active = 0; this.pieces = {}; } }
export class Combat extends quiet(['cast', 'damage', 'startBoss', 'heal']) { constructor(g) { super(g); this.boss = null; } }
export const FX = quiet(['burst', 'beam', 'shockwave', 'trail', 'aura', 'projectile', 'decal', 'shake', 'flash', 'number', 'light']);
export class UI extends quiet(['toast', 'open', 'close', 'bossBar', 'prompt', 'cinematic']) { async dialogue() {} }
export class Story extends quiet(['start', 'advance', 'interact']) { constructor(g) { super(g); this.flags = {}; this.quests = {}; } }
export const Sound = quiet(['play', 'music', 'loop', 'stop']);
export const People = quiet(['spawn', 'nearest']);
export class Wildlife extends quiet(['spawn', 'nearest', 'remove']) { constructor(g) { super(g); this.list = []; } }
export class Survival extends quiet(['eat', 'sleep', 'cook', 'camp', 'gather', 'setTool']) { constructor(g) { super(g); this.food = 100; this.rest = 100; this.tool = 'gauntlet'; } }
export class Building extends quiet(['enter', 'leave', 'place', 'remove', 'raid', 'assign']) { constructor(g) { super(g); this.active = false; this.bases = []; } }
export class Arena extends quiet(['startTeam', 'exportTeam', 'importTeam']) { constructor(g) { super(g); this.match = null; } }
export const Extras = quiet(['photo', 'race', 'event', 'power']);
