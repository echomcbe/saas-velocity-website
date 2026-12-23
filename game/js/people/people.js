// The townsfolk. The story says who is where (spawn, walkTo, do); this file makes them alive: their own work and tools, strolls, a wave when you come by, a word with the neighbour, a step back from a worn beast, hiding from a fight.
//   people.spawn(id, pos, {doing, yaw}) -> Promise<npc>   npc is built in a queue, so a village never costs one slow frame
//   people.list, people.get(id), people.nearest(pos, r), people.remove(npc)
//   people.humanoid({look}) -> Humanoid   a bare human body: add .root to the scene, set .m, call play(clip) and update(dt)
//   npc: id data pos yaw root human  walkTo(p, {fast}) stop() teleport(p) face(p) do(clip|null) say(seconds|text) play(clip, o) bonePos(bone, out) busy dispose()
import * as THREE from 'three';
import { Humanoid } from './humanoid.js';
import { prop } from './props.js';
import { FOLK, SAME, DOING, PLAIN } from './folk.js';
import { clamp, damp, dampAng, angDiff, rand } from '../util.js';

const HSL = {}, A = new THREE.Vector3(), B = new THREE.Vector3(), HI = new THREE.Vector3(), SPH = new THREE.Sphere(), FR = new THREE.Frustum(), PM = new THREE.Matrix4(), LONG = new Set(['crossed', 'akimbo', 'behind', 'think', 'read', 'carry', 'staff', 'lampup', 'chinhand', 'sit', 'sitground', 'sleep', 'kneel', 'leanwall', 'clap']);
const TALKY = new Set(['talk', 'talk1', 'talk2', 'talk3', 'laugh', 'cheer', 'give', 'shout']), GESTURE = ['talk1', 'talk2', 'talk3'], DOWN = new Set(['sit', 'sitground', 'sleep', 'kneel', 'forage']);

export class Npc {
  constructor(P, id, data) {
    const g = (this.g = P.g); this.P = P; this.id = id; this.data = data; const F = FOLK[id] || ['', PLAIN]; this.kit = F[0]; this.habit = F[1]; this.manner = F[3] || {}; const look = { ...data.look, ...(F[2] || {}), seed: (id.charCodeAt(0) * 7 + id.length * 13 + id.charCodeAt(id.length - 1)) % 97 }; delete look.notes; const q = look.seed, sk = new THREE.Color(look.skin || '#d8a47f').getHSL(HSL).l; look.eyes ??= (sk < 0.42 ? ['#4a2f1c', '#3a2618', '#5b3b20'] : ['#4b6f8f', '#5b7a4c', '#6b4a2a', '#3d6b57', '#7a5a34', '#5f6b78'])[q % (sk < 0.42 ? 3 : 6)]; look.jaw ??= 0.93 + (q % 7) * 0.026 + (look.build === 'round' ? 0.06 : 0); look.nose ??= 0.86 + (q % 5) * 0.1; look.brow ??= 0.8 + (q % 4) * 0.16; look.smile ??= this.manner.jolly ? 0.95 : this.manner.shy ? 0.05 : this.manner.kid ? 0.85 : 0.25 + (q % 3) * 0.2; look.lid ??= this.manner.kid ? 0.24 : 0.08 + (q % 4) * 0.04;
    this.human = new Humanoid(g, { look }); this.root = this.human.root; this.root.name = 'npc:' + id; this.human.m.auto = true; this.pos = new THREE.Vector3(); this.vel = new THREE.Vector3(); this.home = new THREE.Vector3(); this.yaw = this.want = this.homeYaw = 0; this.goal = null; this.busy = false; this.alive = true; this.team = 'folk'; this.height = data.look?.height || 1.72; this.radius = 0.35; this.doing = null; this.own = false; this.i = Math.floor(Math.random() * this.habit.length); this.t = rand(0.5, 4); this.hello = 0; this.fearT = 0; this.sayT = 0; this.acc = 0; this.held = ''; this.frame = Math.floor(Math.random() * 4); this.speed = 0; this.walkY = 0; this.settle = 0; g.scene.add(this.root); this.equip(this.kit.startsWith('>') ? '' : this.kit); if (this.kit.startsWith('>')) { const o = prop(this.kit.slice(1)); if (o) this.human.hold(o, 'back'); }
  }
  // ---------- tools
  equip(n) { n ||= this.kit.startsWith('>') ? '' : this.kit; if (n === this.held) return; this.held = n; this.human.hold(null); if (!n) return; const [r, l] = n.split('+'); if (r === 'axe' || r === 'pick') { const o = prop(r === 'axe' ? 'hammer' : 'spade'); if (o) { o.scale.setScalar(r === 'axe' ? 1.9 : 1.05); this.human.hold(o, 'both'); } } else { const o = prop(r); if (o) this.human.hold(o, 'right'); } const o2 = l && prop(l); if (o2) this.human.hold(o2, 'left'); }
  /** Something to lean on stands on the ground, a lantern is held out, at rest and while walking. */
  lean() { const k = this.held; if (k === 'cane' || k === 'staff' || k === 'broom') this.human.play('staff'); }
  // ---------- orders from the story and others
  play(n, o) { if (n === 'talk') n = GESTURE[Math.floor(Math.random() * 3)]; if (TALKY.has(n)) this.say(n === 'laugh' ? 1.3 : 2.4); if (n === 'idle') { this.quiet(); return 0; } return this.human.play(n, o); }
  say(x) { this.sayT = Math.max(this.sayT, typeof x === 'string' ? clamp(0.6 + x.length * 0.045, 0.8, 6) : x); }
  quiet() { this.human.stop(); this.acting = null; }
  do(n) { if (n === this.doing) return; this.doing = n || null; this.quiet(); this.t = 0; }
  stop() { this.goal = null; this.then = null; this.quiet(); this.t = Math.max(this.t, 1.2); }
  teleport(p) { this.pos.copy(p); this.home.copy(p); this.goal = null; this.settle = 0; this.human.carry.first = true; this.ground(1); }
  walkTo(p, o = {}) { this.goal = p; this.home.copy(p); this.fast = o.fast ? 3.2 : 0; this.stuck = 0; this.roaming = false; if (DOWN.has(this.acting)) this.t = 0; this.quiet(); }
  face(p) { this.want = Math.atan2(p.x - this.pos.x, p.z - this.pos.z); }
  bonePos(n, out) { return this.human.bonePos(n, out); }
  stroll(r) { const a = Math.random() * 6.283, d = r * (0.35 + Math.random() * 0.65), x = this.home.x + Math.sin(a) * d, z = this.home.z + Math.cos(a) * d, w = this.g.world, y = w.groundAt(x, this.pos.y + 1.5, z); if (Math.abs(y - this.home.y) > 1.6 || (w.waterAt?.(x, z) ?? -1e9) > y + 0.2) return false; this.spot = (this.spot || new THREE.Vector3()).set(x, y, z); this.goal = this.spot; this.fast = this.manner.quick ? 3.4 : this.manner.kid && Math.random() < 0.6 ? 3 : 0; this.roaming = true; this.stuck = 0; return true; }

  // ---------- what to do next
  choose() {
    const M = this.manner, h = this.human; this.acting = null; if (this.doing) { const c = this.doing; this.equip(DOING[c] && h.has(c) ? DOING[c] : ''); this.acting = c; h.play(SAME[c] || c, { loop: true, hold: true }); this.t = 1e6; return; }
    if (!M.still && Math.random() < (M.kid ? 0.5 : 0.28) && (this.held === '' || this.held === this.kit) && this.stroll(M.roam || 2.2)) { this.t = 9; return; } if (Math.random() < 0.25) { this.equip(''); this.t = rand(2, 5); return; }
    this.i = (this.i + 1) % this.habit.length; const [c, p, secs] = this.habit[this.i], n = SAME[c] || c; this.equip(p); this.acting = c; if (c === 'shout') this.say(2.2); if (c === 'lookup') this.gazeUp = 3; if (!M.still) this.want = this.homeYaw + rand(-0.5, 0.5); const long = LONG.has(n) || secs > 4, d = h.play(n, { loop: secs > 4 || undefined, hold: LONG.has(n) || undefined }); this.t = long ? secs * rand(0.8, 1.3) : Math.max(d, 0.5) + rand(0.6, 2.4);
  }
  react(dt, me, d) { // you, your beast, a fight
    const g = this.g, h = this.human, beast = me.mode === 'creature' && me.body, C = g.combat; this.hello -= dt; this.fearT -= dt; const fight = !!C?.inFight;
    if (fight && d < 16 && this.fearT < 0 && !this.busy) { this.fearT = rand(4, 6); const a = Math.atan2(this.pos.x - me.pos.x, this.pos.z - me.pos.z) + rand(-0.5, 0.5); A.set(this.pos.x + Math.sin(a) * 9, this.pos.y, this.pos.z + Math.cos(a) * 9); this.spot = (this.spot || new THREE.Vector3()).copy(A); this.equip(''); this.quiet(); this.goal = this.spot; this.fast = 4.6; this.roaming = true; this.scared = true; this.crouched = false; return; }
    if (this.scared && !this.goal) { if (this.fearT > 0) { if (!this.crouched) { this.crouched = true; h.play('cower'); this.want = Math.atan2(me.pos.x - this.pos.x, me.pos.z - this.pos.z); } this.t = 1; } else { this.scared = this.crouched = false; h.stop('cower'); this.goal = this.home; this.fast = 0; this.roaming = true; } return; }
    if (this.busy || this.goal || this.doing === 'sleep' || this.hello > 0 || d > (beast ? 8 : 5)) return; const dy = Math.abs(angDiff(this.yaw, Math.atan2(me.pos.x - this.pos.x, me.pos.z - this.pos.z))); if (dy > 1.9 && !beast) return; this.hello = rand(50, 110); if (DOWN.has(this.acting) || this.acting === 'fiddle') return;
    if (beast && (me.body.height || 1) > 1.1) { this.play('surprise'); this.want = Math.atan2(me.pos.x - this.pos.x, me.pos.z - this.pos.z); this.back = 0.7; this.t = 3; } else if (this.manner.kid) { this.want = Math.atan2(me.pos.x - this.pos.x, me.pos.z - this.pos.z); this.play(Math.random() < 0.5 ? 'cheer' : 'wave'); this.t = 3; } else if (!this.manner.shy) { h.play(this.held || Math.random() < 0.4 ? 'nod' : 'wave'); if (!this.held) { this.t = 2.6; this.want = Math.atan2(me.pos.x - this.pos.x, me.pos.z - this.pos.z); } }
  }
  // ---------- every frame
  ground(k) { const y = this.g.world.groundAt(this.pos.x, this.pos.y + 0.7, this.pos.z); if (Number.isFinite(y)) this.pos.y += clamp(y - this.pos.y, -6, 6) * k; }
  update(dt, me, d, seen) {
    const h = this.human, w = this.g.world, M = this.manner; if (this.busy) { this.want = Math.atan2(me.pos.x - this.pos.x, me.pos.z - this.pos.z); if (!this.wasBusy) { this.wasBusy = true; this.quiet(); if (/book|clip|hammer|axe|pick|letter|crate|bow|ladle|knit|spade|rod|scope/.test(this.held)) { this.held = '-'; this.equip(''); this.held = this.kit.startsWith('>') ? '' : this.kit; } } } else if (this.wasBusy) { this.wasBusy = false; this.t = 1.5; }
    this.react(dt, me, d); let sp = 0;
    if (this.goal && !this.busy) {
      const dx = this.goal.x - this.pos.x, dz = this.goal.z - this.pos.z, q = Math.hypot(dx, dz), top = this.fast || (this.data.look?.build === 'old' ? 0.95 : 1.35) * (M.kid ? 1.15 : 1); if (q < 0.35) { this.goal = null; if (!this.roaming) this.want = this.homeYaw; this.t = rand(0.4, 1.6); }
      else { this.want = Math.atan2(dx, dz); sp = Math.min(top, Math.max(0.6, q * 1.8)) * clamp(1.2 - Math.abs(angDiff(this.yaw, this.want)) * 0.8, 0.1, 1); }
    } else if (this.back > 0) { this.back -= dt; sp = -1.1; }
    this.speed = damp(this.speed, sp, 7, dt); this.yaw = dampAng(this.yaw, this.want, this.goal ? 5 : 3.4, dt); if (Math.abs(this.speed) > 0.03) { A.copy(this.pos); this.pos.x += Math.sin(this.yaw) * this.speed * dt; this.pos.z += Math.cos(this.yaw) * this.speed * dt; w.collide?.(this.pos, 0.32, 1.6); if (this.goal) { const got = Math.hypot(this.pos.x - A.x, this.pos.z - A.z); this.stuck = got < Math.abs(this.speed) * dt * 0.3 ? this.stuck + dt : 0; if (this.stuck > 1.6) { if (this.roaming) this.goal = null; else this.yaw += 0.9 * (Math.random() < 0.5 ? 1 : -1); this.stuck = 0; } } }
    this.vel.set(Math.sin(this.yaw) * this.speed, 0, Math.cos(this.yaw) * this.speed); this.ground(1 - Math.exp(-14 * dt)); if (!this.busy && !this.goal && !this.scared && (this.t -= dt) < 0) { if (this.acting) { this.quiet(); this.t = rand(0.6, 2.2); if (this.doing) this.t = 0; } else this.choose(); }
    // where the eyes go: whoever talks to them, you when near, a neighbour, the sky
    this.gazeUp = (this.gazeUp || 0) - dt; let look = null; if (this.mate && !this.busy) look = this.mate.bonePos('head', HI); else if (this.busy || (d < 5.5 && !this.manner.still) || d < 3.2) look = me.mode === 'creature' && me.body ? HI.copy(me.body.pos).setY(me.body.pos.y + (me.body.height || 1) * 0.75) : HI.set(me.pos.x, me.pos.y + 1.55, me.pos.z); else if (this.gazeUp > 0) look = HI.set(this.pos.x + Math.sin(this.yaw) * 4, this.pos.y + 6, this.pos.z + Math.cos(this.yaw) * 4); h.lookAt(look, this.busy || this.mate ? 1 : 0.8); this.sayT -= dt; h.talking = this.sayT > 0;
    h.m.vel.copy(this.vel); h.m.yaw = this.yaw; h.m.weary = this.data.look?.build === 'old' ? 0.45 : 0; this.root.position.copy(this.pos); this.root.rotation.y = this.yaw; this.root.visible = d < this.P.far; this.acc += dt; const skip = !seen ? 8 : d < 16 ? 1 : d < 34 ? 2 : 4; h.lod = d < 22 ? 0 : 1; if (this.held && !h.acts.length) this.lean(); if (++this.frame % skip === 0) { h.update(Math.min(this.acc, 0.12)); this.acc = 0; }
  }
  dispose() { if (!this.alive) return; this.alive = false; const i = this.P.list.indexOf(this); if (i >= 0) this.P.list.splice(i, 1); if (this.mate) this.mate.mate = null; this.mate = null; this.human.dispose(); }
}

export class People {
  constructor(g) { this.g = g; this.list = []; this.updatesSelf = true; this.queue = []; this.far = { low: 60, medium: 80, high: 110 }[g.quality?.name] || 80; this.chatT = 4; }
  async init() { this.g.bus?.on?.('dialogue:line', (e) => { const n = e?.who && this.get(e.who); if (n && e.text) n.say(e.text); }); }
  humanoid(o = {}) { return new Humanoid(this.g, o); }
  get(id) { return this.list.find((n) => n.id === id) || null; }
  nearest(pos, r = 4) { let b = null, bd = r; for (const n of this.list) { const d = n.pos.distanceTo(pos); if (d < bd) { bd = d; b = n; } } return b; }
  spawn(id, pos, o = {}) { const data = typeof id === 'object' ? id : this.g.data.npcs?.[id]; if (!data) return Promise.resolve(null); return new Promise((ok) => this.queue.push({ id: data.id || id, data, pos: pos.clone(), o, ok })); }
  make(q) { const n = new Npc(this, q.id, q.data); n.teleport(q.pos); n.yaw = n.want = n.homeYaw = q.o.yaw ?? (q.id.charCodeAt(0) * 1.7) % 6; n.doing = q.o.doing || null; this.list.push(n); return n; }
  remove(n) { n?.dispose(); }
  /** Two people who stand close and have nothing better to do talk with each other for a while. */
  chat(dt) {
    if ((this.chatT -= dt) > 0) return; this.chatT = rand(2.5, 6); const L = this.list; for (const a of L) { if (a.mate) { const m = a.mate, on = (a.chatN = (a.chatN || 0) - 1) > 0 && !a.busy && !m.busy && !a.goal && !m.goal && !a.scared; if (!on) { a.mate = m.mate = null; a.t = m.t = rand(0.5, 2); a.want = a.homeYaw; } else if (a.leads) { const s = Math.random() < 0.5 ? a : m, l = s === a ? m : a; s.play(GESTURE[Math.floor(Math.random() * 3)]); s.t = 9; l.t = 9; if (Math.random() < 0.6) l.human.play(Math.random() < 0.25 ? 'laugh' : 'nod'); } } }
    if (Math.random() > 0.5) return; for (const a of L) { if (a.mate || a.busy || a.goal || a.doing || a.held !== (a.kit.startsWith('>') ? '' : a.kit) || a.manner.shy) continue; for (const b of L) { if (b === a || b.mate || b.busy || b.goal || b.doing || b.pos.distanceToSquared(a.pos) > 12 || b.manner.shy) continue; a.mate = b; b.mate = a; a.leads = true; b.leads = false; a.chatN = b.chatN = 3 + Math.floor(Math.random() * 4); for (const n of [a, b]) { n.quiet(); n.t = 9; n.face(n.mate.pos); } return; } }
  }
  update(dt) {
    const g = this.g, me = g.player, cam = g.camera; if (this.queue.length) { const q = this.queue.shift(); q.ok(this.make(q)); } if (!me?.pos) return;
    if (this.lone === undefined && g.time > 0.6) { this.lone = !g.story?.cast; if (this.lone && g.query?.get('flat') && /people/.test(g.query.get('only') || '')) this.fill(); }
    PM.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); FR.setFromProjectionMatrix(PM); this.chat(dt);
    for (let i = this.list.length - 1; i >= 0; i--) {
      const n = this.list[i], d = n.pos.distanceTo(me.pos); SPH.center.copy(n.pos).y += 0.9; SPH.radius = 1.6; n.update(dt, me, d, FR.intersectsSphere(SPH));
      if (me.mode !== 'creature' && d < 0.72 && me.alive !== false) { const k = (0.72 - d) / Math.max(d, 0.05); B.subVectors(me.pos, n.pos).setY(0).multiplyScalar(k); if (Math.abs(me.pos.y - n.pos.y) < 1.4) { me.pos.add(B); n.pos.addScaledVector(B, -0.25); } } // nobody walks through anybody
      else if (me.mode === 'creature' && me.body) { const r = (me.body.radius || 0.6) + 0.35; if (d < r && Math.abs(me.pos.y - n.pos.y) < 2) { B.subVectors(n.pos, me.pos).setY(0); if (B.lengthSq() < 1e-4) B.set(1, 0, 0); n.pos.addScaledVector(B.normalize(), Math.min(r - d, dt * 9)); if (n.hello > 0 && !n.goal && !n.busy && n.stepped !== me.body) { n.stepped = me.body; n.play('surprise'); } } }
    }
  }
  /** Without a story: the people of one village round the start, to look at them alone. */
  fill() { const N = this.g.data.npcs || {}, p = this.g.player.pos, R = this.g.query.get('village') || 'goldgrass'; for (const [id, d] of Object.entries(N)) if (d.region === R) { const s = d.spot || [0, 0]; this.spawn(id, A.set(p.x + s[0] * 0.5, p.y, p.z + 6 + s[1] * 0.4)); } }
}
