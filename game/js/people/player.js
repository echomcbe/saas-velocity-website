// The Ringbearer: the actor you control, as a human or inside a ring creature.
//
// For other systems (besides the Actor fields in ARCHITECTURE.md):
//   player.state        ground | air | glide | swim | climb | slide | path (vaulting)  and, inside a creature, ground | air | fly | swim
//   player.controlled   false while a scene owns the body;  player.canMove  true when keys may move it;  player.aiming  true while the bow is up
//   player.dodging / player.invulnerable   true during the safe part of a dodge (and just after getting up)
//   player.knockback(dir, power, up)       push the body away;  player.launch(up)  throw it up
//   player.cutscene(async (cam, player) => {...})   takes the camera and the keys, gives both back at the end (see camera.js for cam.to, cam.path, cam.orbit ...). Returns a promise.
//   player.walkTo(pos, {speed, yaw, time})  -> promise, used in scenes;  player.face(yaw | pos)
//   player.addInteract({pos | actor, r, text, key, fn, when, high}) -> remove      a prompt appears when close; `interact` calls fn(player)
//   player.hold(object3D, 'right' | 'left' | 'both' | 'back') -> remove      a tool in the hand. Build tools with the grip at (0,0,0), the shaft along +y, the working side towards +z. hold(null) empties the hands
//   player.act(clip, {time, loop, face, onHit, stay}) -> promise   play a work clip while standing still; moving or player.act(null) ends a loop
//                       a held bow gets obj.userData.pull = 0..1 and obj.userData.nock (Vector3, where the fingers hold the string, in the space of the bow)
//   player.aimMode(on, {fov, clip})        camera over the shoulder, the body turns with the view, walking is slow. player.aimPoint(range, out) = where the middle of the screen points
//   player.lookAt(pos | actor | null, seconds)   where the head looks
//   player.catch        falls that end on the last rest stone: see catch.js, player.catch.watch({...}) for a course of your own.   player.air.k   how much the air carries here, 0..1 (air.js)
//   player.teleport(pos, yaw)   player.put(pos, yaw) = the same without loading, for short ways   player.setSpawn(pos, yaw)   player.respawn()   player.gainXp(n)   player.useStamina(n) -> had enough
//   Events sent: player:state {state, from}, player:down, player:respawn, player:hurt {amount, why}, step {foot, speed}, level {player: true, level}
import * as THREE from 'three';
import { clamp, lerp, smooth, damp, dampAng, angDiff } from '../util.js';
import { Humanoid } from './humanoid.js';
import { CameraRig } from './camera.js';
import { Walker } from './walker.js';
import { Beast } from './beast.js';
import { Air } from './air.js';
import { Catch } from './catch.js';

export const HERO = { build: 'medium', skin: '#e6b48c', eyes: '#2f7f86', hair: { style: 'tousled', color: '#4a2f20' }, top: { type: 'jacket', color: '#2f5f73', trim: '#e2c27c', under: '#f2e8d5' }, legs: { type: 'trousers', color: '#6b5a48' }, boots: { color: '#4a3020', top: 0.38 }, scarf: { color: '#d9822b', tip: '#a83d22' }, gauntlet: { color: '#6b3d26', trim: '#e6bb62' }, pack: null, model: 'hero' };
const A = new THREE.Vector3(), B = new THREE.Vector3(), v3 = () => new THREE.Vector3(), xpNeed = (l) => Math.round(60 + l * 34 + l * l * 3);
const CREATURE_NAMES = new Set(['idle', 'walk', 'run', 'bite', 'slash', 'slam', 'charge', 'cast', 'roar', 'tail', 'guard', 'hit', 'stagger', 'dodge', 'faint', 'sleep', 'wake', 'eat', 'happy', 'sad', 'evolve', 'special', 'jump', 'land', 'fall']);
const HURTS = new Set(['hit', 'stagger', 'down', 'faint', 'guardhit']);

const RESTING = new Set(['sit', 'sitground', 'sitfire', 'kneel', 'sleep', 'wakeup', 'leanwall', 'cower', 'forage', 'cook', 'skin', 'hammer', 'sweep', 'dig']);
const AIM = new THREE.Vector3(), TMP = new THREE.Vector3();
export class Player {
  constructor(g) {
    this.g = g; Object.assign(this, { isPlayer: true, pos: v3(), vel: v3(), yaw: 0, camYaw: Math.PI, camPitch: 0.24, mode: 'human', body: null, maxHp: 100, hp: 100, stamina: 100, maxStamina: 100, energy: 100, maxEnergy: 100, level: 1, xp: 0, radius: 0.4, height: 1.75, alive: true, team: 'player', status: {}, aim: new THREE.Vector3(0, 0, 1), lockTarget: null, controlled: true, invulnerable: false, dodging: false, cls: 'light', ownsStamina: true });
    this.state = 'ground'; this.wish = v3(); this.wishLen = 0; this.canMove = true; this.moveScale = 1; this.rolling = 0; this.crouch = 0; this.visY = 0; this.turnRate = 0; this.slopeAhead = 0; this.steep = 0; this.wade = 0; this.dive = 0; this.breath = 1; this.vigour = 1; this.aiming = false; this.burden = false; this.spent = false; this.tired = false; this.faceYaw = null; this.sprinting = false; this.restT = 0; this.bank = 0; this.powers = null; this.climbUp = 0; this.climbSide = 0; this.climbPitch = 0; this.slidePitch = 0; this.visible = true; this.spots = []; this.near = null; this.idleT = 0; this.gazeAt = null; this.gazeT = 0; this.lookFor = 0; this.doing = null; this.safe = v3(); this.safeT = 0; this.spawn = null; this.spawnYaw = 0; this.mercy = 0; this.downT = 0; this.last = v3(); this.real = v3(); this.shot = null;
  }
  async init() {
    const g = this.g; this.human = new Humanoid(g, { look: HERO }); this.human.m.auto = false; this.root = this.human.root; g.scene.add(this.root); this.walker = new Walker(g, this); this.beast = new Beast(g, this); this.cam = new CameraRig(g, this); this.air = new Air(g, this); this.catch = new Catch(g, this); this.human.onStep = (s, v) => this.footstep(s, v); await this.human.ready; this.root.updateMatrixWorld(true);
    this.restBody(); g.save?.slice?.('player', () => ({ pos: [this.pos.x, this.pos.y, this.pos.z].map((q) => +q.toFixed(2)), yaw: +this.yaw.toFixed(2), thin: this.air.told ? 1 : 0, level: this.level, xp: this.xp, hp: Math.round(this.hp), spawn: this.spawn && [this.spawn.x, this.spawn.y, this.spawn.z], sy: this.spawnYaw }), (s) => { if (!s) return; if (s.pos) this.pos.set(...s.pos); this.air.told = !!s.thin; this.yaw = s.yaw || 0; this.camYaw = this.yaw + Math.PI; this.level = s.level || 1; this.xp = s.xp || 0; this.maxHp = this.hpFor(this.level); this.hp = clamp(s.hp || this.maxHp, 1, this.maxHp); if (s.spawn) this.setSpawn(new THREE.Vector3(...s.spawn), s.sy); });
    this.pos.y = g.world.groundAt(this.pos.x, this.pos.y + 1, this.pos.z); this.safe.copy(this.pos); this.last.copy(this.pos); const on = (n, f) => g.bus.on?.(n, f); on('ring:unwear', () => this.afterWear()); on('hit', (e) => { if (e?.target === this) this.wasHit(e); });
  }
  hpFor(l) { return 100 + (l - 1) * 8; }

  // ---------- every frame
  update(dt) {
    const g = this.g, I = g.input, st0 = this.state; this.canMove = this.controlled !== false && this.alive && !g.ui?.current && !g.rings?.busy && !this.script && !this.catch.busy && I.enabled !== false; this.air.look(); if (this.mercy > 0) this.mercy -= dt; this.wishes(); this.condition(dt); const F = (this.mode === 'creature' && this.body ? this.body : this).fight; this.acting = !!(F?.act || F?.charging > 0.05) || !!this.doing || this.stuck > 0; if (this.stuck > 0) this.stuck -= dt; if (this.rolling > 0) this.rolling -= dt; this.dodging = this.rolling > 0.2 || F?.iT > 0; this.invulnerable = this.mercy > 0 || (this.ownDodge && this.rolling > 0.16);
    if (this.mode === 'creature' && this.body) { const b = this.body; if (this.beast.b !== b) { this.dropAll(); this.beast.take(b); this.cam.idle = 0; } this.powers = this.beast.pw; this.radius = 0.4; if (this.controlled !== false || g.rings?.busy !== true) this.beast.update(dt); this.stamina = Math.min(this.maxStamina, this.stamina + 26 * dt); this.lastBody = b; }
    else { if (this.beast.b) { this.beast.b = null; this.powers = null; this.bank = 0; this.walker.reset(); } this.humanDodge(dt); if (this.script) this.follow(dt); else if (this.alive) this.walker.update(dt); else this.lie(dt); this.showHuman(dt); }
    if (st0 !== this.state) g.bus.emit('player:state', { state: this.state, from: st0 }); this.air.feel(dt); this.catch.update(dt); this.lockKeys(dt); this.interact(dt); if (!this.alive) this.fallen(dt); this.cam.update(dt);
  }
  wishes() { // the direction you ask for, in the world, seen from the camera
    const m = this.g.input.move, l = Math.min(1, Math.hypot(m.x, m.y)), f = this.camYaw + Math.PI, s = Math.sin(f), c = Math.cos(f); this.wishLen = l < 0.12 || !this.canMove ? 0 : l; if (this.wishLen) this.wish.set(s * m.y - c * m.x, 0, c * m.y + s * m.x); else this.wish.set(0, 0, 0);
  }
  /** Food, rest, wounds and stamina. */
  condition(dt) {
    const s = this.g.survival, food = s?.food ?? 100, rest = s?.rest ?? 100, need = Math.min(food, rest); this.tired = rest < 22; this.hungry = food < 22; const k = lerp(0.72, 1.1, smooth(5, 85, need)); this.maxStamina = Math.round(damp(this.maxStamina, 100 * k * (s?.buffs?.stamina || 1), 1.5, dt)); this.vigour = (need < 12 ? 0.94 : 1) * (s?.buffs?.speed || 1); this.restT += dt; if (this.restT > 0.65 && this.state !== 'climb' && this.state !== 'glide') this.stamina = Math.min(this.maxStamina, this.stamina + (this.wishLen > 0.1 ? 22 : 30) * (0.75 + 0.25 * k) * dt); this.stamina = Math.min(this.stamina, Math.max(this.maxStamina, 1)); if (this.stamina <= 0.01) this.spent = true; else if (this.stamina > this.maxStamina * 0.24) this.spent = false;
    if (!this.g.combat?.tick && this.hp < this.maxHp && this.alive && (this.hurtT = (this.hurtT || 0) + dt) > 6) this.hp = Math.min(this.maxHp, this.hp + this.maxHp * 0.03 * dt);
  }
  useStamina(n) { if (n <= 0) return true; this.restT = 0; const ok = this.stamina >= n; this.stamina = Math.max(0, this.stamina - n); return ok; }

  // ---------- the human body follows what the feet do
  showHuman(dt) {
    const h = this.human, m = h.m, st = this.state, k = 1 / Math.max(dt, 1e-3); this.real.set((this.pos.x - this.last.x) * k, 0, (this.pos.z - this.last.z) * k); if (this.real.lengthSq() > 900) this.real.set(0, 0, 0); this.last.copy(this.pos); const fight = (!!this.g.combat?.inFight || !!this.lockTarget) && !this.toolOut; { const F = this.fight; if (F) { if (this.held_ === 'guard' && !F.guard) { h.stop('guard'); this.held_ = ''; } else if (this.held_ === 'charge' && !(F.charging > 0)) { for (const a of h.acts) if (a.freeze) { a.freeze = 0; if (!F.act) h.stop(a.name); } this.held_ = ''; } if (F.guard && h.action === 'guard') this.held_ = 'guard'; else if (F.charging > 0) this.held_ = 'charge'; } }
    m.state = st === 'path' ? 'ground' : st; if (st === 'ground' || st === 'path') m.vel.lerp(this.real, 1 - Math.exp(-30 * dt)); else m.vel.copy(this.vel); if (st === 'path') m.vel.set(0, 0, 0); m.vel.y = this.vel.y; m.yaw = this.yaw; m.ready = damp(m.ready, fight && !this.sprinting && this.alive ? 1 : 0, 9, dt); m.crouch = this.crouch; m.pitch = st === 'climb' ? this.climbPitch : st === 'slide' ? this.slidePitch : 0; m.climbUp = this.climbUp; m.climbSide = this.climbSide; m.dive = this.dive; m.hurt = damp(m.hurt, clamp(Math.max((0.34 - this.hp / this.maxHp) * 2.4, this.spent ? 0.75 : 0, this.tired ? 0.45 : 0)), 3, dt); m.weary = damp(m.weary || 0, this.tired ? 1 : 0, 1.5, dt);
    m.aim = damp(m.aim || 0, this.aiming ? 1 : 0, 14, dt); m.aimPitch = clamp(Math.asin(clamp(this.aim.y, -1, 1)), -1, 1); const y0 = this.yaw; this.turnRate = damp(this.turnRate, angDiff(this.lastYaw ?? y0, y0) * k, 10, dt); this.lastYaw = y0;
    this.root.position.set(this.pos.x, this.pos.y + this.visY, this.pos.z); this.root.rotation.set(0, this.yaw, 0); this.gaze(dt); if (this.wishLen > 0.3 && !this.doing && !this.stuck && RESTING.has(h.action)) h.stop(); this.fidget(dt); if (this.aiming && !h.action && !this.doing && !h.acts.length) h.play(this.aimClip, { loop: true }); h.update(dt);
    if (this.doing) this.work(dt);
  }
  restBody() { this.root.position.copy(this.pos); this.root.rotation.y = this.yaw; }
  afterWear() { this.walker.reset(); this.last.copy(this.pos); this.human.carry.first = true; }
  fade3d(on) { if (this.faded === on) return; this.faded = on; if (this.mode === 'creature' && this.body) { if (!this.g.rings?.busy && this.body.body?.isObject3D) this.body.body.visible = !on; this.fadeB = this.body; } else { this.human.tilt.visible = !on; if (this.fadeB?.body) this.fadeB.body.visible = true; } }

  // where the head looks: the rival, whoever talks, something interesting, or along the view
  lookAt(p, secs = 3) { this.gazeAt = p; this.gazeT = p ? secs : 0; }
  gaze(dt) {
    const h = this.human, st = this.state; if (this.gazeT > 0 && (this.gazeT -= dt) <= 0) this.gazeAt = null; let t = this.gazeAt || (st === 'climb' ? null : this.lockTarget) || (this.g.combat?.inFight ? this.g.combat.foe : null), w = 1; if (!t) { this.lookFor -= dt; if (this.lookFor <= 0) { this.lookFor = 0.5; this.curious = this.interesting(); } t = this.curious; w = 0.8; }
    if (t) { const p = t.isVector3 ? A.copy(t) : t.bonePos ? t.bonePos('head', A) || A : A.copy(t.pos || t.position || this.pos).setY((t.pos?.y ?? 0) + (t.height || 1) * 0.8); if (!isFinite(p.x)) p.copy(t.pos); h.lookAt(p, w); return; } const a = Math.atan2(this.aim.x, this.aim.z), d = Math.abs(angDiff(this.yaw, a)); if (st !== 'climb' && this.idleT < 6 && (d < 1.5 || this.aiming)) { A.copy(this.pos).addScaledVector(this.aim, 14); A.y += 1.5; h.lookAt(A, this.aiming ? 0 : 0.55); } else h.lookAt(null);
  }
  interesting() { let best = null, s = 1e9; const f = (o, r) => { if (!o || o === this || o.alive === false) return; const x = o.pos.x - this.pos.x, z = o.pos.z - this.pos.z, d = Math.hypot(x, z), a = Math.abs(angDiff(this.yaw, Math.atan2(x, z))); if (d > r || d < 0.8 || a > 1.6 || Math.abs(o.pos.y - this.pos.y) > 6) return; const q = d + a * 3; if (q < s) { s = q; best = o; } }; for (const c of this.g.creatures?.list || []) f(c, 13); for (const n of this.g.people?.list || []) f(n, 8); if (this.near?.at) f({ pos: this.near.at, height: 1 }, 5); return best; }
  fidget(dt) { const busy = this.wishLen > 0 || this.state !== 'ground' || this.acting || this.aiming || !this.alive || this.g.combat?.inFight || this.script || this.toolOut; if (busy) { if (this.idleT > 0 && this.fidgeting) { this.human.stop(this.fidgeting); this.fidgeting = null; } this.idleT = 0; this.nextFidget = 7; return; } this.idleT += dt; if (this.idleT > this.nextFidget) { this.nextFidget = this.idleT + 7 + Math.random() * 7; const l = this.tired ? ['yawn', 'stretch', 'wipe'] : this.hungry ? ['belly', 'lookaround', 'belly'] : ['lookaround', 'gauntlet', 'stretch', 'lookaround', 'scarf']; const n = l[(this.fi = ((this.fi ?? -1) + 1) % l.length)]; if (this.human.has(n)) { this.fidgeting = n; this.human.play(n, { onEnd: () => (this.fidgeting = null) }); } } }

  // ---------- clips
  play(name, o = {}) {
    if (this.mode === 'creature' && this.body && CREATURE_NAMES.has(name)) return this.body.play(name, o); const h = this.human; if (HURTS.has(name) && name !== 'guardhit') this.act(null); if (name === 'dodge') { if (this.state !== 'ground' && this.state !== 'air') return 0; const d = o?.dir; this.rollTurn(d); this.rolling = 0.4; this.crouch = 0; return h.play('dodge', { time: 0.54 }); }
    if (o.step !== undefined && this.g.combat?.inFight !== undefined) { if (name === 'slash') name = o.step % 2 ? 'combo1' : 'combo2'; else if (name === 'cast' && o.move?.id === 'basic') name = 'crossblades'; }
    if (name === 'hit' && h.action === 'hit') { h.bump(0.8, Math.random() - 0.5); return 0.3; } if (name === 'faint') { this.act(null); this.dropAll(); return h.play('down', { hold: true }); } return h.play(name, o);
  }
  stop(name) { if (this.doing) return; this.human.stop(name); }
  bonePos(n, out) { if (this.mode === 'creature' && this.body) return this.body.bonePos(n === 'handR' || n === 'handL' ? 'head' : n, out); return this.human.bonePos(n, out); }
  handPos(out) { return this.human.bonePos('handR', out); }
  wasHit(e) { this.hurtT = 0; const f = e.from?.pos; if (f && this.mode === 'human') { const a = angDiff(this.yaw, Math.atan2(f.x - this.pos.x, f.z - this.pos.z)); this.human.bump(-Math.cos(a) * 1.6, Math.sin(a) * 1.4); } this.act(null); }

  // ---------- dodge roll. With the real combat system its key, cost and safe time live there; the body only rolls. Alone it does all of it.
  rollTurn(d) { if (d && (d.x || d.z)) this.yaw = Math.atan2(d.x, d.z); }
  humanDodge(dt) { const I = this.g.input; this.ownDodge = !this.g.combat?.dodge; if (!this.ownDodge) { if (this.fight && (this.state === 'swim' || this.state === 'glide' || this.state === 'climb' || this.state === 'path' || this.state === 'slide' || this.doing || this.burden)) this.fight.dodgeCool = Math.max(this.fight.dodgeCool, 0.05); return; } if (this.canMove && I.hit('dodge')) this.dodgeBuf = 0.2; this.dodgeBuf = Math.max(0, (this.dodgeBuf || 0) - dt); if (this.dodgeBuf > 0 && this.rolling <= 0.05 && (this.state === 'ground') && this.stamina > 10 && !this.doing) { this.dodgeBuf = 0; const w = this.wishLen > 0.1; this.roll(w ? this.wish.x : -Math.sin(this.yaw), w ? this.wish.z : -Math.cos(this.yaw)); this.useStamina(18); } if (this.rollV > 0 && this.rolling > 0) { const s = this.rollV * smooth(0, 0.16, this.rolling) * dt; this.walker.go(this.rollX * s, this.rollZ * s, true); this.vel.x = this.rollX * 4; this.vel.z = this.rollZ * 4; } else this.rollV = 0; }
  roll(x, z, landing) { const l = Math.hypot(x, z) || 1; this.rollX = x / l; this.rollZ = z / l; this.rollTurn({ x, z }); this.rolling = landing ? 0.36 : 0.5; this.rollV = landing && this.g.combat?.dodge ? 0 : landing ? 5 : 10.5; this.human.play('dodge', { time: landing ? 0.5 : 0.56 }); this.sound('dodge', 0.5); this.puff(0.7); }

  // ---------- being pushed, hurt, falling down and coming back
  knockback(dir, power = 6, up = 2.5) { const v = this.mode === 'creature' && this.body ? this.body.vel : this.vel, l = Math.hypot(dir.x, dir.z) || 1; v.x += dir.x / l * power; v.z += dir.z / l * power; if (up > 0.6) v.y = up; this.act(null); if (power > 9 && this.mode === 'human') { this.human.play('stagger'); this.stuck = 0.3; } }
  launch(up = 7) { up = +(up?.y ?? up) || 0; (this.mode === 'creature' && this.body ? this.body.vel : this.vel).y = up; }
  hurtSelf(n, why) { if (!this.alive || this.mercy > 0) return; n = Math.min(n, Math.max(0, this.hp - 1)); if (n <= 0) return; this.hp -= n; this.hurtT = 0; this.g.fx?.number?.(this.bonePos('head', B), String(Math.round(n)), { kind: 'hurt' }); this.g.bus.emit('player:hurt', { amount: n, why }); this.sound('hurt', 0.6); }
  hurtBody(b, n) { n = Math.min(Math.round(n), b.hp - 1); if (n <= 0) return; b.hp -= n; this.g.fx?.number?.(b.bonePos('head', B), String(n), { kind: 'hurt' }); }
  safeStand(dt, steep) { if (steep < 0.7 && this.wade < 0.4 && (this.safeT -= dt) < 0 && !this.g.combat?.inFight) { this.safeT = 3; this.safe.copy(this.pos); this.safeYaw = this.yaw; } if (this.pos.y < -400) this.teleport(this.safe, this.safeYaw); }
  lie(dt) { const w = this.g.world, P = this.pos, h = w.groundAt(P.x, P.y, P.z), s = w.waterAt(P.x, P.z); this.vel.y -= 26 * dt; P.y += this.vel.y * dt; if (P.y < Math.max(h, s - 0.5)) { P.y = damp(P.y, Math.max(h, s - 0.5), 20, dt); this.vel.set(0, 0, 0); } this.state = 'ground'; }
  fallen(dt) { this.downT += dt; if (!this.g.combat?.tick && this.downT > 4) this.respawn(); }
  setSpawn(p, yaw = 0) { this.spawn = (this.spawn || new THREE.Vector3()).copy(p); this.spawnYaw = yaw; }
  async respawn() {
    if (this.respawning) return; this.respawning = true; try { const to = this.spawn || this.safe; await this.teleport(to, this.spawn ? this.spawnYaw : this.safeYaw || 0); this.alive = true; this.downT = 0; this.hp = Math.round(this.maxHp * 0.7); this.stamina = this.maxStamina; this.spent = false; this.mercy = 3; this.lockTarget = null; this.human.stop(); this.human.play('getup'); this.stuck = 0.9; this.g.bus.emit('player:respawn', {}); } finally { this.respawning = false; }
  }
  async teleport(p, yaw) { const w = this.g.world; if (w.teleport) await w.teleport(p); this.put(p, yaw); }
  put(p, yaw) { const w = this.g.world; this.pos.copy(p); this.pos.y = w.groundAt(p.x, p.y + 0.6, p.z); this.vel.set(0, 0, 0); if (yaw !== undefined) { this.yaw = yaw; this.camYaw = yaw + Math.PI; this.camPitch = 0.22; } if (this.body && this.mode === 'creature') { this.body.pos.copy(this.pos); this.body.yaw = this.yaw; this.beast.take(this.body); } else this.walker.reset(); this.last.copy(this.pos); this.human.planted = false; this.human.frames = 0; this.cam.snap(); this.restBody(); }
  gainXp(n) { this.xp += Math.max(0, Math.round(n)); let up = false; while (this.level < 60 && this.xp >= xpNeed(this.level)) { this.xp -= xpNeed(this.level); this.level++; up = true; } if (up) { this.maxHp = this.hpFor(this.level); this.hp = this.maxHp; this.g.bus.emit('level', { player: true, level: this.level }); } return this.level; }
  get xpNeed() { return xpNeed(this.level); }

  // ---------- locking on: wheel or a flick of the view changes the rival
  lockKeys(dt) {
    const g = this.g, I = g.input, t = this.lockTarget; if (!g.combat?.tick && this.canMove && I.hit('lock')) this.lockTarget = t ? null : g.creatures?.nearest?.(this.pos, 35, (c) => c.team !== 'player') || null; if (t && t.alive === false && !g.combat?.tick) this.lockTarget = null; if (!t || !this.canMove) { this.flick = 0; return; } this.flickRest = Math.max(0, (this.flickRest || 0) - dt); this.flick = (this.flick || 0) * Math.exp(-9 * dt) + I.look.x; let way = I.wheel ? Math.sign(I.wheel) : Math.abs(this.flick) > 260 ? Math.sign(this.flick) : 0; if (!way || this.flickRest > 0) return; this.flickRest = 0.35; this.flick = 0; const y0 = Math.atan2(t.pos.x - this.pos.x, t.pos.z - this.pos.z); let best = null, bd = 9; for (const c of g.combat?.fighters || g.creatures?.list || []) { if (c === t || c.team === 'player' || c.alive === false || c === this) continue; const d = Math.hypot(c.pos.x - this.pos.x, c.pos.z - this.pos.z); if (d > 45) continue; const a = -angDiff(y0, Math.atan2(c.pos.x - this.pos.x, c.pos.z - this.pos.z)) * way; if (a > 0.02 && a < bd) { bd = a; best = c; } } if (best) { this.lockTarget = best; this.sound('ui_move', 0.4); }
  }

  // ---------- things to do nearby
  addInteract(o) { const s = { r: 2.2, key: 'interact', ...o }; this.spots.push(s); return () => { const i = this.spots.indexOf(s); if (i >= 0) this.spots.splice(i, 1); if (this.near === s) { this.near = null; this.g.ui?.prompt?.(null); this.asked = null; } }; }
  interact(dt) {
    const g = this.g, ok = this.canMove && !g.combat?.inFight && !this.aiming && !this.doing && (this.state === 'ground' || this.state === 'swim' || this.state === 'fly'); let best = null, bs = 1e9; if (ok) for (const s of this.spots) { const q = s.actor ? s.actor.pos : typeof s.pos === 'function' ? s.pos() : s.pos; if (!q || (this.mode === 'creature' && s.human !== false && !s.beast)) continue; const dx = q.x - this.pos.x, dz = q.z - this.pos.z, d = Math.hypot(dx, dz), r = s.r + (s.actor?.radius || 0) * 0.6; if (d > r || Math.abs(q.y - this.pos.y) > (s.high || 2.6)) continue; if (s.when && !s.when(this)) continue; const a = d < 0.5 ? 0 : Math.abs(angDiff(this.yaw, Math.atan2(dx, dz))); if (a > 2.2 && d > 1.2) continue; const v = d + a * 0.8 - (s.first || 0) - (s === this.near ? 0.25 : 0); if (v < bs) { bs = v; best = s; } }
    if (!best && ok && this.mode === 'human' && this.state === 'ground') { const c = g.rings?.companion || g.creatures?.companion; if (c && c.alive && !c.hold && g.creatures?.pet && c.pos.distanceTo(this.pos) < 1.5 + (c.radius || 0.6) * 1.3 && this.wishLen < 0.1) { const y = Math.abs(angDiff(this.yaw, Math.atan2(c.pos.x - this.pos.x, c.pos.z - this.pos.z))); if (y < 1.1) best = this.petSpot ||= { pet: true, fn: () => this.pet() }; best && (best.text = 'Pet ' + (c.name || 'your friend')); } }
    if (best && g.story?.focus && !(best.first >= 1)) { this.near = null; this.asked = null; return; } // somebody to talk to comes first: one prompt, one answer
    this.near = best; const text = best ? (typeof best.text === 'function' ? best.text(this) : best.text || 'Look') : null, k = text && text + (best.key || ''); if (k !== this.asked) { this.asked = k; g.ui?.prompt?.(text, best?.key || 'interact'); } if (best) { const q = best.actor?.pos || best.pos; best.at = q?.isVector3 ? q : null; if (g.input.hit(best.key || 'interact')) { this.vel.x *= 0.3; this.vel.z *= 0.3; if (q?.isVector3 && this.mode === 'human' && best.turn !== false) this.faceSoon(q); best.fn?.(this, best); } }
  }
  faceSoon(q) { this.faceYaw = Math.atan2(q.x - this.pos.x, q.z - this.pos.z); clearTimeout(this.faceTimer); this.faceTimer = setTimeout(() => (this.faceYaw = null), 900); }
  face(q) { this.faceYaw = typeof q === 'number' ? q : Math.atan2(q.x - this.pos.x, q.z - this.pos.z); }
  async pet() { // your friend turns to you, you step up to it, then the hand really lies on its head (on the chest or leg of a giant)
    const c = this.g.rings?.companion || this.g.creatures?.companion; if (!c || this.petting || this.g.creatures.pet?.() === false) return; this.petting = true; const at = (n, o) => { try { c.bonePos(n, o); } catch (e) { o.copy(c.pos); } return o; }, P = this.pos; let part = 'head', low = 1e9;
    for (const n of ['head', 'chest', 'faL', 'faR']) { at(n, AIM); const y = AIM.y - P.y, k = Math.abs(clamp(y, 0.35, 1.5) - y) * 4 + (n === 'head' ? 0 : 0.5); if (k < low) { low = k; part = n; } }
    try {
      at(part, AIM); const dx = P.x - c.pos.x, dz = P.z - c.pos.z, d = Math.hypot(dx, dz) || 1, want = Math.hypot(AIM.x - c.pos.x, AIM.z - c.pos.z) + 0.66; this.lookAt(c, 4); await this.walkTo(TMP.set(c.pos.x + dx / d * want, P.y, c.pos.z + dz / d * want), { yaw: Math.atan2(-dx, -dz), time: 1.3 }); if (!this.alive || this.mode !== 'human' || c.gone) return;
      const up = Math.min(0.16, 0.05 + (c.powers?.size || 2) * 0.03), side = Math.cos(this.yaw), fwd = Math.sin(this.yaw); this.human.touch((o) => { at(part, o); const q = Math.sin(this.g.time * 4.2) * 0.07; o.y += part === 'head' ? up : 0; o.x += fwd * q * 0.6 + side * q; o.z += side * q * 0.6 - fwd * q; return o; }, 2.3); await this.act('pet', { face: c.pos });
    } finally { this.petting = false; }
  }

  /** Work with the hands: stand still and play a clip. */
  act(clip, o = {}) {
    const d = this.doing; if (d) { this.doing = null; this.human.stop(d.name); d.res(clip === null ? false : 'next'); } if (!clip) return Promise.resolve(false); if (this.mode !== 'human' || !this.alive) return Promise.resolve(false); this.vel.x = this.vel.z = 0; if (o.face) this.face(o.face); const t = this.human.play(clip, { time: o.time, loop: o.loop, hold: o.stay, speed: o.speed, onHit: o.onHit }); return new Promise((res) => { this.doing = { name: clip, left: o.loop || o.stay ? Infinity : t, res, free: !!o.loop || !!o.stay, move: o.move !== false }; });
  }
  work(dt) { const d = this.doing; d.left -= dt; if (d.left <= 0.04 || (d.move && d.free && (this.wishLen > 0.4 || this.g.input.hit('jump')) && this.canMove)) { this.doing = null; this.faceYaw = null; if (d.free) this.human.stop(d.name); d.res(d.left <= 0.04); } }

  // ---------- tools in the hands
  get humanoid() { return this.human; }
  hold(obj, hand = 'right') { const off = this.human.hold(obj, hand); this.toolOut = this.human.armed; if (!obj && this.aiming) this.aimMode(false); return () => { off(); this.toolOut = this.human.armed; }; }
  dropAll() { this.human.hold(null); this.toolOut = false; if (this.aiming) this.aimMode(false); }
  aimMode(on, o = {}) { on = !!on && this.mode === 'human' && this.alive; if (on === this.aiming) return; this.aiming = on; this.aimFov = o.fov || 44; if (on) { this.act(null); this.human.play(o.clip || 'bowaim', { loop: true }); this.aimClip = o.clip || 'bowaim'; this.lockSave = this.lockTarget; if (this.lockTarget) { const t = this.lockTarget; this.camYaw = Math.atan2(this.pos.x - t.pos.x, this.pos.z - t.pos.z); this.lockTarget = null; } } else { this.human.stop(this.aimClip); this.human.stop('bowdraw'); } this.g.bus.emit('aim', { on }); }
  aimPoint(range = 60, out = v3()) { const c = this.g.camera, w = this.g.world; if (w.rayGround) { const h = w.rayGround(c.position, this.aim, range); if (h?.isVector3) return out.copy(h); if (h?.point) return out.copy(h.point); if (typeof h === 'number' && h > 0) return out.copy(c.position).addScaledVector(this.aim, Math.min(h, range)); } for (let t = 1; t < range; t += 0.75) { out.copy(c.position).addScaledVector(this.aim, t); if (out.y < w.heightAt(out.x, out.z)) return out; } return out.copy(c.position).addScaledVector(this.aim, range); }

  // ---------- scenes
  async cutscene(fn) { const S = this.cam.api(); this.scenes = (this.scenes || 0) + 1; const was = this.controlled; this.controlled = false; this.lockTarget = null; this.act(null); this.aimMode(false); this.g.ui?.cinematic?.(true); this.cam.start({ time: 0.001, run: () => {} }); try { return await fn(S, this); } finally { this.scenes--; if (!this.scenes) { this.cam.release(0.8); this.controlled = was === false && this.g.rings?.busy ? false : true; this.script = null; this.faceYaw = null; this.g.ui?.cinematic?.(false); } } }
  walkTo(p, o = {}) { return new Promise((res) => { this.script = { p: p.clone ? p.clone() : new THREE.Vector3(p.x, p.y, p.z), speed: o.speed || 1.7, yaw: o.yaw, left: o.time || 12, res }; }); }
  follow(dt) { const s = this.script, w = this.g.world, P = this.pos, dx = s.p.x - P.x, dz = s.p.z - P.z, d = Math.hypot(dx, dz); s.left -= dt; if (d > 0.12 && s.left > 0 && !s.end) { const sp = Math.min(s.speed, d * 4 + 0.2); this.yaw = dampAng(this.yaw, Math.atan2(dx, dz), 8, dt); this.vel.x = damp(this.vel.x, dx / d * sp, 10, dt); this.vel.z = damp(this.vel.z, dz / d * sp, 10, dt); } else { s.end = true; this.vel.x = damp(this.vel.x, 0, 14, dt); this.vel.z = damp(this.vel.z, 0, 14, dt); if (s.yaw !== undefined) this.yaw = dampAng(this.yaw, s.yaw, 7, dt); if (s.left <= 0 || s.yaw === undefined || Math.abs(angDiff(this.yaw, s.yaw)) < 0.06) { this.script = null; s.res(true); } } P.x += this.vel.x * dt; P.z += this.vel.z * dt; w.collide(P, this.radius); P.y = w.groundAt(P.x, P.y, P.z); this.state = 'ground'; this.vel.y = 0; }

  // ---------- small sounds and dust
  sound(n, gain = 0.5, rate = 1) { this.g.audio?.play?.(n, { pos: this.pos, gain, rate }); }
  surface() { const w = this.g.world, P = this.pos; if (this.wade > 0.08) return 'water'; if (P.y > w.heightAt(P.x, P.z) + 0.05) return w.floorKind?.(P.x, P.y, P.z) || 'wood'; return w.surfaceAt?.(P.x, P.z) || 'grass'; }
  footstep(s, v) { const k = clamp(v / 9); this.g.audio?.play?.('step', { pos: this.pos, gain: 0.12 + k * 0.3, rate: 0.92 + Math.random() * 0.16, surface: this.surface(), speed: v }); this.g.bus.emit('step', { foot: s, speed: v }); if (this.wade > 0.12) this.splash(0.12 + k * 0.2, this.pos.y + this.wade); else if (v > 7) this.puff(0.35); }
  puff(n = 1) { const f = this.g.fx; if (f?.dust) f.dust(this.pos, n, this.surface()); else this.dustOwn(n); }
  dustOwn(n) { this.motes ||= new Dust(this.g); this.motes.add(this.pos, n, this.surface()); }
  splash(n, y) { A.set(this.pos.x, y, this.pos.z); const f = this.g.fx; if (this.g.creatures?.splash && n > 0.5) this.g.creatures.splash({ pos: A, size: n * 2, radius: n, height: n, water: y, cls: 'water', game: this.g }, n); else if (f?.splash) f.splash(A, n); else { this.motes ||= new Dust(this.g); this.motes.add(A, n * 1.6, 'water'); } this.sound(n > 0.5 ? 'splash_big' : 'splash', clamp(0.2 + n * 0.4)); }
  climbStep(dt) { if ((this.ct = (this.ct || 0) - dt) < 0) { this.ct = 0.5; this.sound('climb', 0.25, 0.9 + Math.random() * 0.2); } }
  swimStroke(dt, v, s, size = 1) { if ((this.ss = (this.ss || 0) - dt * (0.4 + v * 0.25)) < 0) { this.ss = 1; if (!this.dive && v > 0.6) this.splash(0.16 * Math.min(3, size), s); this.sound(this.dive > 0.5 ? 'swim_under' : 'swim', 0.22); } }
  dispose() { this.human.dispose(); this.walker.dispose(); this.motes?.dispose(); }
}

/** Soft puffs of dust and drops at the feet, one draw call. */
class Dust {
  constructor(g) {
    this.g = g; const n = (this.n = 90), G = (this.geo = new THREE.InstancedBufferGeometry()); G.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); G.setIndex([0, 1, 2, 0, 2, 3]); this.a = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); this.b = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); this.c = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); G.setAttribute('a', this.a); G.setAttribute('b', this.b); G.setAttribute('c', this.c); G.instanceCount = n; for (let i = 0; i < n; i++) this.a.array[i * 4 + 3] = -99;
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: 0 } }, vertexShader: `attribute vec4 a,b,c; uniform float t; varying vec2 u; varying vec4 k; void main(){ float q=(t-a.w)/b.w; u=position.xy; float s=b.w; vec3 p=a.xyz+vec3(b.x,b.y,b.z)*(1.-exp(-2.6*q))*.5; float drop=step(1.5,c.w); p.y+=drop*(-3.2*q*q*s)+ (1.-drop)*q*.25; float r=mix(.09+.3*q, .035*(1.-q*.4), drop)*(drop>.5?1.:c.w); k=vec4(c.rgb,(1.-q)*smoothstep(0.,.12,q)*mix(.34,.85,drop)*step(q,1.)*step(0.,q)); vec4 m=modelViewMatrix*vec4(p,1.); m.xy+=position.xy*r*step(q,1.); gl_Position=projectionMatrix*m; }`, fragmentShader: `varying vec2 u; varying vec4 k; void main(){ float d=1.-dot(u,u); if(d<0.) discard; gl_FragColor=vec4(k.rgb,k.a*d*d);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` }); this.mesh = new THREE.Mesh(G, this.mat); this.mesh.frustumCulled = false; this.mesh.onBeforeRender = () => { this.mat.uniforms.t.value = g.time; }; g.scene.add(this.mesh); this.i = 0;
  }
  add(p, n, kind) { const wet = kind === 'water', col = { grass: [0.62, 0.6, 0.44], sand: [0.85, 0.74, 0.52], snow: [0.95, 0.97, 1], stone: [0.62, 0.6, 0.58], rock: [0.62, 0.6, 0.58], wood: [0.66, 0.58, 0.47], water: [0.86, 0.95, 1], ash: [0.4, 0.37, 0.37], mud: [0.42, 0.35, 0.26] }[kind] || [0.66, 0.6, 0.48], c = clamp(Math.round(4 + n * (wet ? 12 : 6)), 3, 26); for (let q = 0; q < c; q++) { const i = this.i++ % this.n, o = i * 4, a = Math.random() * 6.283, r = (0.15 + Math.random() * 0.3) * Math.min(2, 0.6 + n * 0.6), sp = (wet ? 1.2 : 0.7) * (0.4 + Math.random()) * (0.6 + n); this.a.array.set([p.x + Math.cos(a) * r * 0.6, p.y + 0.05, p.z + Math.sin(a) * r * 0.6, this.g.time + Math.random() * 0.03], o); this.b.array.set([Math.cos(a) * sp * 1.4, (wet ? 2.4 : 0.55) * (0.4 + Math.random()) * (0.7 + n * 0.5), Math.sin(a) * sp * 1.4, wet ? 0.5 + Math.random() * 0.25 : 0.45 + Math.random() * 0.4], o); this.c.array.set([...col, wet ? 2 : 0.7 + Math.random() * 0.6 * n], o); } this.a.needsUpdate = this.b.needsUpdate = this.c.needsUpdate = true; }
  dispose() { this.mesh.removeFromParent(); this.geo.dispose(); this.mat.dispose(); }
}
