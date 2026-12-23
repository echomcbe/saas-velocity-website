// The transformation and every other ring scene. stagecraft.js holds the drawing tools, stagings.js the twelve class versions; this file is the director: time, bodies, ring, light, camera, sound.
//   run('wear',   {from: player, coming|to: creature, cls, ring, size, skip, control})   human -> creature, control() is called when the player may move again, the promise ends with the scene
//   run('unwear', {from: creature, to: player, ...})      run('form', {from: creature, stage, grow, ...})      run('evolve', {from, to, rings, ...})
//   run('throw',  {from: player, at, coming, ...}) -> creature      run('recall', {from: creature, ...})
import * as THREE from 'three';
import { clamp, lerp, TAU, angDiff } from '../util.js';
import { LightBody, Streams, Ribbons, Disc, Flood, Backdrop, RingActor, tones, retone, ease, seg, SHAPES, TONES, TRAIL, FLASHRING, GATE, BOOST } from './stagecraft.js';
import { STAGINGS, TIME, buildKit } from './stagings.js';

const { io, in2, in3, out2, out3, back, bump } = ease, D2R = Math.PI / 180;
const V = new THREE.Vector3(), W = new THREE.Vector3(), X = new THREE.Vector3(), Q = new THREE.Quaternion(), M = new THREE.Matrix4(), UP = new THREE.Vector3(0, 1, 0);
const setY = (o, v) => { o.y = v; return o; };

/** All the reusable pieces for one scene at a time. */
class Rig {
  constructor(g, big) {
    const q = g.quality?.name; this.g = g; this.big = big; this.few = q === 'low' ? 0.5 : q === 'high' ? 1.25 : 1; this.node = new THREE.Group(); this.node.name = 'ring scene'; g.scene.add(this.node); this.u = tones('fire'); this.free = true; this.kits = new Map();
    this.a = new LightBody(this.u); this.b = new LightBody(this.u); this.ring = new RingActor(this.u); this.trail = new Ribbons(this.u, 1, 24, TRAIL); this.streams = new Streams(this.u, Math.round((big ? 1300 : 420) * this.few)); this.flood = new Flood(this.u, big ? 26 : 12, big ? 60 : 40, big ? 3 : 1); this.shock = new Disc(this.u, FLASHRING); this.gate = new Disc(this.u, GATE); this.extra = [];
    this.node.add(this.ring.node, this.trail.mesh, this.streams.mesh, this.flood.mesh, this.shock.mesh, this.gate.mesh); if (big) { this.back = new Backdrop(this.u); this.node.add(this.back.mesh); }
  }
  take(cls) { this.free = false; retone(this.u, cls); this.cls = cls; this.a.reset(); this.b.reset(); this.node.visible = true; return this; }
  kit(cls) { let k = this.kits.get(cls); if (k) { this.kits.delete(cls); this.kits.set(cls, k); return k; } k = buildKit(cls, this); this.kits.set(cls, k); if (this.kits.size > 4) { const [o, v] = this.kits.entries().next().value; v.dispose(); this.kits.delete(o); } return k; }
  more(n, make) { while (this.extra.length < n) { const r = new RingActor(this.u); this.node.add(r.node); this.extra.push(r); } for (let i = 0; i < n; i++) this.extra[i].set(make(i)); return this.extra; }
  give() { this.a.detach(); this.b.detach(); this.ring.clear(); for (const e of this.extra) e.clear(); for (const k of this.kits.values()) k.hide(); for (const m of [this.trail, this.streams, this.flood, this.shock, this.gate]) m.mesh.visible = false; this.back?.set(0, 0); this.node.visible = false; this.free = true; }
}

export class Transform {
  constructor(g, rings) { this.g = g; this.rings = rings; this.scenes = []; this.rigs = []; this.time = 0; this.dark = 0; this.lamp = new THREE.PointLight(0xffffff, 0, 16, 1.4); this.lamp.name = 'ring lamp'; g.scene.add(this.lamp); }
  async init() { // build the shaders while the loading picture is still up, so the first scene does not stutter
    const g = this.g, r = this.rig(true); this.rigs.push(new Rig(g, false)); this.form = new Form(g); const T = [];
    try { const bones = [new THREE.Bone()], sk = new THREE.Skeleton(bones), geo = new THREE.BoxGeometry(0.1, 0.1, 0.1), n = geo.attributes.position.count; geo.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(new Uint16Array(n * 4), 4)); geo.setAttribute('skinWeight', new THREE.Float32BufferAttribute(new Float32Array(n * 4).fill(0.25), 4)); const mesh = new THREE.SkinnedMesh(geo, new THREE.MeshBasicMaterial()), plain = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 0.1), new THREE.MeshBasicMaterial()), root = new THREE.Group(); mesh.add(bones[0]); mesh.bind(sk); root.add(mesh, plain); r.a.attach(root).addTo(r.node); r.a.show(true); this.form.body.attach(root).addTo(this.form.node); this.form.body.show(true); this.form.node.visible = true; r.kit('fire'); const hid = []; for (const o of [r.node, this.form.node]) o.traverse((x) => { if (!x.visible) { hid.push(x); x.visible = true; } }); g.renderer.compile(g.scene, g.camera); for (const x of hid) x.visible = false; r.a.detach(); this.form.body.detach(); T.push(geo); } catch (e) { console.warn('ring scenes: ' + e.message); }
    for (const q of T) q.dispose(); r.give(); this.rigs[1].give(); this.form.node.visible = false;
  }
  rig(big) { let r = this.rigs.find((x) => x.free && x.big === big); if (!r) { r = new Rig(this.g, big); this.rigs.push(r); } r.free = false; return r; }
  get calm() { return !!this.g.settings.v.reducedMotion; }
  ground = (x, z) => { const y = this.y0 ?? 0, w = this.g.world, h = w.groundAt(x, y + 1.4, z), s = w.waterAt?.(x, z) ?? -Infinity; return Math.max(h > y - 5 && h < y + 4 ? h : clamp(h, y - 1.5, y + 1.5), isFinite(s) && s > h && s < y + 3 ? s : -1e9); };
  sound(n, pos, o) { this.g.audio?.play?.(n, { pos, ...o }); }

  run(kind, o) { return new Promise((ok) => { const K = { wear: Change, unwear: Change, form: Grow, evolve: Evolve, throw: Throw, recall: Recall }[kind], s = new K(this, kind, o); s.ok = ok; this.scenes.push(s); }); }
  /** real seconds: the scene keeps its own time while the world around it slows down */
  update(dt) {
    const real = this.g.dt || dt; this.time += real; this.dark = 0; this.lampOn = 0; for (let i = 0; i < this.scenes.length; i++) { const s = this.scenes[i]; let end; try { end = s.step(real); } catch (e) { console.error('ring scene ' + s.kind + ': ' + (e?.stack || e)); end = true; s.o.control?.(); s.o.control = null; } if (end) { this.scenes.splice(i--, 1); s.finish(); s.ok(s.result ?? true); } } this.form.update(dt, real); this.lights();
  }
  /** Turns the exposure of the whole picture down by dark (0..1) while the scene's own light stays as bright. */
  lights() {
    const g = this.g, k = 1 - 0.62 * this.dark, P = g.post?.o?.uExp, now = P ? P.value : g.renderer.toneMappingExposure; if (this.expMine === undefined || now !== this.expMine) this.exp0 = now; if (this.dark <= 0 && this.expMine === undefined) { this.lamp.intensity = 0; return; } const v = this.exp0 * k; if (P) P.value = v; else g.renderer.toneMappingExposure = v; this.expMine = this.dark > 0 ? v : undefined; BOOST.value = 1 / k; if (!this.lampOn) this.lamp.intensity = 0;
  }
  shine(p, color, power) { this.lampOn = 1; this.lamp.position.copy(p); this.lamp.color.set(color); this.lamp.intensity = power; }
  get playing() { return this.scenes.some((s) => s.camera); }
  formTick(k) { this.form.left = k; }
  endForm(c, quick) { this.form.stop(quick); }
  levelUp(c) { const g = this.g; g.fx?.burst?.(c.bonePos?.('chest', V) || c.pos, { cls: c.cls || 'light', size: 1.4, power: 0.6 }); }
}

// ---------------------------------------------------------------------------------------------------------------
class Scene {
  constructor(T, kind, o, big) { this.T = T; this.g = T.g; this.kind = kind; this.o = o; this.cls = STAGINGS[o.cls] ? o.cls : 'fire'; this.spec = STAGINGS[this.cls]; this.rig = T.rig(big).take(this.cls); this.t = 0; this.rate = 1; this.said = {}; this.rig.ring.set(o.ring); }
  once(k, when, f) { if (!this.said[k] && this.t >= when) { this.said[k] = 1; f(); } }
  handOf(a, out) { const p = a || this.g.player; if (p.handPos) return p.handPos(out); p.bonePos?.('handR', out); if (!isFinite(out.x) || out.distanceToSquared(p.pos) > 9) out.set(p.pos.x, p.pos.y + 1.2, p.pos.z); return out; }
  finish() { this.rig.give(); }
}

/** Common to all scenes with a stage: one body of light becomes another, with the class set pieces around it and a camera of its own. */
class Stage extends Scene {
  constructor(T, kind, o) {
    super(T, kind, o, true); const g = this.g, p = g.player; this.kick = 0; this.camera = !(o.quick && kind === 'unwear'); this.calm = T.calm; this.kit = this.rig.kit(this.cls); this.fromHuman = o.from === p; this.toHuman = o.to === p; this.pos = new THREE.Vector3().copy(o.from.pos); T.y0 = this.pos.y;
    const S = (this.S = { T: { ...TIME, ...this.spec.T }, C: this.rig.u.uCenter.value, base: new THREE.Vector3().copy(this.pos), R: 1.6, H: 2.4, size: 1, B: 0, spin: 0, glow: 1, yaw: o.from.yaw || 0, cam: g.camera, ground: T.ground }); S.base.y = T.ground(this.pos.x, this.pos.z); this.spinV = 0;
    this.A = this.rig.a; this.Bd = this.rig.b; this.cam0 = this.orbitOf(g.camera, new THREE.Vector3(this.pos.x, this.pos.y + 1.4, this.pos.z), {}); this.side = this.pickSide(); this.w = 0; this.far = 1; this.shot = { yaw: 0, pitch: 0, dist: 4, look: 1, fov: 50, roll: 0 }; this.out = {};
  }
  rootOf(a) { return a === this.g.player ? a.root || a.body3d || a.model?.root : a.root; }
  show(a, on) { const r = this.rootOf(a); if (r) r.visible = on; }
  cover(body, a) { const r = this.rootOf(a); if (!r) return false; const v = r.visible; r.visible = true; if (a.body?.isObject3D && a !== this.g.player) a.body.visible = true; body.attach(r); body.addTo(this.rig.node); r.visible = v; return body.shells.length > 0; }
  /** Sizes of the stage from the body that will fill it. */
  fit(b) { const x = b.max.x - b.min.x, y = b.max.y - b.min.y, z = b.max.z - b.min.z; return { R: clamp(Math.hypot(x, z) * 0.36, 0.75, 5), H: clamp(y, 1.2, 9), rad: Math.hypot(x, y, z) / 2, mid: (b.min.y + b.max.y) / 2 }; }

  // ---- camera: an orbit round the stage, in degrees from behind the player ----
  orbitOf(cam, f, o) { V.subVectors(cam.position, f); o.dist = Math.max(0.5, V.length()); o.yaw = Math.atan2(V.x, V.z); o.pitch = Math.asin(clamp(V.y / o.dist, -1, 1)); return o; }
  pickSide() { // turn towards the more open side
    const w = this.g.world; let best = 1, score = -1e9; for (const s of [1, -1]) { let q = 0; for (const a of [50, 95, 120]) { const y = this.cam0.yaw + s * a * D2R; for (const d of [3, 6]) { V.set(this.pos.x + Math.sin(y) * d, this.pos.y + 1.2, this.pos.z + Math.cos(y) * d); W.copy(V); w.collide?.(W, 0.4); q -= W.distanceTo(V) * 3; const h = w.heightAt?.(V.x, V.z) ?? this.pos.y; q -= Math.max(0, h - this.pos.y - 0.3) * 2; } } const lk = this.g.player.lockTarget; if (lk?.pos) q += 0.01 * s; if (q > score + 0.01) { score = q; best = s; } } return best;
  }
  keys(list, t) { // smooth curve through [time, yaw, pitch, distance, look height, roll]
    const o = this.shot; let i = 0; while (i < list.length - 1 && t > list[i + 1][0]) i++; const a = list[i], b = list[Math.min(i + 1, list.length - 1)], p = list[Math.max(0, i - 1)], n = list[Math.min(i + 2, list.length - 1)], dt = Math.max(1e-3, b[0] - a[0]), k = clamp((t - a[0]) / dt), at = (c) => { const v0 = a[c] || 0, v1 = b[c] || 0, m0 = a === p ? (v1 - v0) / dt * 0.4 : ((v1 - (p[c] || 0)) / Math.max(1e-3, b[0] - p[0])), m1 = b === n ? 0 : (((n[c] || 0) - v0) / Math.max(1e-3, n[0] - a[0])), k2 = k * k, k3 = k2 * k; return (2 * k3 - 3 * k2 + 1) * v0 + (k3 - 2 * k2 + k) * m0 * dt + (3 * k2 - 2 * k3) * v1 + (k3 - k2) * m1 * dt; };
    if (a === b) { o.yaw = a[1]; o.pitch = a[2]; o.dist = a[3]; o.look = a[4]; o.roll = a[5] || 0; } else { o.yaw = at(1); o.pitch = at(2); o.dist = at(3); o.look = at(4); o.roll = at(5); } return o;
  }
  film(list, weight, unit, dt) {
    const g = this.g, cam = g.camera, w = io(weight); if (this.myFov !== undefined && cam.fov === this.myFov) cam.fov = this.fov0; else this.fov0 = cam.fov; if (weight <= 0) { cam.updateProjectionMatrix(); return; } const s = this.keys(list, this.t), S = this.S, fov = 46, ar = Math.min(1.25, cam.aspect || 1.6), fit = unit / Math.sin(fov * D2R / 2) / Math.min(1, ar * 0.92); const f = X.set(S.base.x, S.base.y + s.look * lerp(1.75, S.H, S.B), S.base.z);
    let yaw = this.cam0.yaw + this.side * s.yaw * (this.calm ? 0.35 : 1) * D2R, pitch = Math.max(-0.42, s.pitch * D2R), dist = fit * s.dist; if (this.calm) { pitch = 0.12; }
    // no wall or hill between the lens and the stage
    let ok = 1; for (let i = 1; i <= 6; i++) { const d = dist * i / 6; V.set(f.x + Math.sin(yaw) * Math.cos(pitch) * d, f.y + Math.sin(pitch) * d, f.z + Math.cos(yaw) * Math.cos(pitch) * d); if (d > S.R * 1.1) { W.copy(V); g.world.collide?.(W, 0.25); if (Math.hypot(W.x - V.x, W.z - V.z) > 0.12) { ok = Math.min(ok, Math.max(0.62, (i - 1) / 6)); break; } } } this.far += (ok - this.far) * Math.min(1, dt * 9); dist *= this.far;
    if (w < 1) { const o = this.orbitOf(cam, f, this.out); yaw = o.yaw + angDiff(o.yaw, yaw) * w; pitch = lerp(o.pitch, pitch, w); dist = Math.exp(lerp(Math.log(o.dist), Math.log(dist), w)); }
    const eye = V.set(f.x + Math.sin(yaw) * Math.cos(pitch) * dist, f.y + Math.sin(pitch) * dist, f.z + Math.cos(yaw) * Math.cos(pitch) * dist), low = (g.world.groundAt(eye.x, S.base.y + 2.5, eye.z) || 0) + 0.32; if (eye.y < low) eye.y = low; const sea = g.world.waterAt?.(eye.x, eye.z); if (isFinite(sea) && eye.y < sea + 0.3) eye.y = sea + 0.3;
    if (this.kick > 0.001 && !this.calm) { const k = this.kick * (g.settings.v.shake ?? 1) * 0.16, t = this.t * 46; eye.x += Math.sin(t) * k; eye.y += Math.sin(t * 1.31 + 1) * k; eye.z += Math.sin(t * 0.87 + 2) * k; this.kick *= Math.exp(-dt * 7.5); }
    M.lookAt(eye, f, UP); Q.setFromRotationMatrix(M); if (s.roll && !this.calm) Q.multiply(W4.setFromAxisAngle(ZED, s.roll * D2R * this.side)); if (w < 1) { cam.quaternion.slerp(Q, w); } else cam.quaternion.copy(Q); cam.position.copy(eye); cam.fov = this.myFov = lerp(this.fov0, fov, w); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  }
  /** the world grows dark and the glowing body lights what is near */
  mood(dim, c) { this.T.dark = Math.max(this.T.dark, dim); const S = this.S; W.copy(c); W.y += S.H * 0.35; W.addScaledVector(V.subVectors(S.cam.position, c).setY(0).normalize(), S.R * 0.9 + 0.6); this.T.shine(W, TONES[this.cls][1], dim * (10 + 10 * S.size)); }
  slow(k) { const g = this.g; if (this.calm) return; if (this.slowed || k < 0.999) { g.timeScale = k >= 0.999 ? 1 : k; this.slowed = k < 0.999; } }
  shake(n) { this.kick = Math.max(this.kick, n); }
  thump(k = 1) { const g = this.g, S = this.S; if (!this.calm) { this.shake((this.spec.shake ?? 0.4) * k); } g.fx?.light?.(setY(W.copy(S.base), S.base.y + S.H * 0.6), TONES[this.cls][1], 14 * k, 0.5); g.input.rumble?.(0.6 * k, 0.25); }
  finish() { this.slow(1); if (this.myFov !== undefined) { this.g.camera.fov = this.fov0; this.g.camera.updateProjectionMatrix(); } super.finish(); }
}
const W4 = new THREE.Quaternion(), ZED = new THREE.Vector3(0, 0, 1);

/** Wear and unwear. */
class Change extends Stage {
  constructor(T, kind, o) {
    super(T, kind, o); const S = this.S, back_ = kind === 'unwear'; this.back = back_; if (this.calm) S.T = { cast: 0, grow: 0.12, light: 0.2, flow: 0.5, close: 0.95, land: 1.05, free: 1.3, end: 1.6 }; if (back_) S.T = o.quick ? { cast: 0, grow: 0, light: 0, flow: 0.16, close: 0.5, land: 0.56, free: 0.62, end: 0.8 } : { cast: 0, grow: 0, light: 0.04, flow: 0.42, close: 0.98, land: 1.08, free: 1.2, end: 1.55 };
    this.hand = this.handOf(this.g.player, new THREE.Vector3()); this.cover(this.A, o.from); this.fa = this.fit(this.A.box); if (back_) { S.R = this.fa.R; S.H = this.fa.H; S.B = 1; S.size = this.fa.R / 1.4; }
    S.C.set(S.base.x, this.fa.mid, S.base.z); this.ready = false; this.want = o.to || null; if (o.coming) o.coming.then((c) => { this.want = c; if (!c) this.lost = true; }, () => { this.lost = true; }); this.layR = 0; this.floodFor(this.back ? this.fa : { R: 2.2, H: 2.4 }); this.pA = this.A.points(this.rig.streams.max, 3); this.kit.start(S); T.sound(back_ ? 'transform_back' : 'transform_start', this.pos, { cls: this.cls }); this.g.audio?.play?.('transform_' + this.cls, { pos: this.pos, gain: back_ ? 0.4 : 1 }); this.trail0 = false;
  }
  floodFor(f) { const R = clamp(f.R * 2.3 + 1.2, 3.2, 9); if (Math.abs(R - this.layR) < 0.4) return; this.layR = R; this.rig.flood.lay(this.S.ground, this.S.base, R); }
  arrive() { // the new body is loaded: measure it, scatter the streams over it
    const S = this.S, to = this.want, r = this.rootOf(to); if (!r) { this.lost = true; return; } if (to.pos && to !== this.g.player) { to.pos.x = this.pos.x; to.pos.z = this.pos.z; } r.position.x = this.pos.x; r.position.z = this.pos.z; if (!this.back) { to.yaw = S.yaw; r.rotation.y = to.yaw; } if (!this.toHuman) { to.play?.('fall', { loop: true }); } r.updateWorldMatrix(true, true); if (!this.cover(this.Bd, to)) return; this.show(to, false); this.Bd.show(false); this.fb = this.fit(this.Bd.box); if (!this.back) { S.R = this.fb.R; S.H = this.fb.H; S.size = clamp(this.fb.R / 1.4, 0.6, 3); this.floodFor(this.fb); this.kit.start(S); }
    this.pB = this.Bd.points(this.rig.streams.max, 5); const st = this.rig.streams, n = st.u; st.set(this.pA, this.pB); n.uR.value = S.R; n.uH.value = this.back ? this.fa.H : S.H; n.uGround.value = S.base.y; n.uSize.value = 0.026 * Math.sqrt(Math.max(1, S.size)); this.ready = true;
  }
  step(dt) {
    const S = this.S, T = S.T, o = this.o, g = this.g; if (!this.ready && this.want) this.arrive(); if (this.lost && !this.ready) { this.show(o.from, true); o.control?.(); this.result = null; return true; }
    if (o.skip && !this.skipped && this.t > 0.15 && this.t < T.land && ['wear', 'attack', 'jump', 'dodge', 'interact', 'menu'].some((k) => g.input.hitAny(k))) { this.skipped = true; } this.rate = this.skipped && this.t < T.land - 0.1 ? 4.5 : 1;
    let t = this.t + dt * this.rate; if (!this.ready) t = Math.min(t, T.flow - 0.03); this.t = t; const u = this.rig.u, A = this.A, B = this.Bd, a = A.u, b = B.u, sp = this.spec, C = S.C; u.uTime.value += dt;
    if (A.lost && t < T.flow) this.cover(A, o.from); if (this.ready && B.lost && t < T.land + 0.5) { this.cover(B, this.want); }
    // how far from the size of the person to the size of the creature
    const m = io(seg(t, T.flow - 0.05, T.close)); S.B = this.back ? 1 - m : m; this.spinV = lerp(2, 9, io(seg(t, T.grow, T.flow))) * (1 - 0.35 * bump(seg(t, T.flow, T.land))); S.spin += dt * this.spinV * this.rate * (this.calm ? 0.25 : 1); S.glow = 0.25 + 1.1 * io(seg(t, T.light, T.flow)) + 0.6 * bump(seg(t, T.close - 0.1, T.land + 0.2)) - 1.2 * seg(t, T.land + 0.1, T.free);

    // the bodies of light
    const cover = seg(t, T.light, T.light + (this.back ? 0.26 : 0.4)); a.uDirIn.value = this.back ? -1 : 1; a.uRag.value = 0.16; a.uIn.value = lerp(-0.12, 1.2, cover); A.show(cover > 0 && t < T.close + 0.12); a.uGlow.value = 0.75 + 0.5 * bump(seg(t, T.light, T.close));
    a.uDirOut.value = this.back ? -1 : sp.dirA ?? 1; const va = seg(t, T.flow - 0.04, T.flow + (T.close - T.flow) * 0.72); a.uOut.value = lerp(-0.1, 1.15, io(va)); if (t > T.flow - 0.04) a.uRag.value = a.uDirOut.value === 0 ? 1 : sp.ragA ?? 0.34; this.show(o.from, t < T.light + (this.back ? 0.26 : 0.4) && cover < 1);
    if (this.ready) {
      const vb = seg(t, T.flow + 0.1, T.close + 0.02); b.uDirIn.value = this.back ? 1 : sp.dirB ?? 1; b.uRag.value = b.uDirIn.value === 0 ? 1 : sp.ragB ?? 0.3; b.uIn.value = t >= T.land ? 2 : lerp(-0.1, 1.2, out2(vb)); b.uGlow.value = 0.8 + 0.5 * bump(seg(t, T.close - 0.1, T.land + 0.25)); b.uOut.value = -1; b.uFloor.value = -1e6;
      if (!this.back && !this.calm) sp.move(t, S, a, b); else if (this.back) { a.uSc.value = lerp(1, lerp(0.5, 0.3, clamp(S.size - 1)), in2(seg(t, T.flow, T.close))); b.uSc.value = lerp(1.35, 1, out3(vb)); b.uLift.value = 0.35 * (1 - io(seg(t, T.flow, T.land))); a.uTwist.value = 1.6 * in2(va); }
      const col = seg(t, T.land + 0.03, T.land + (this.back ? 0.32 : 0.56)); if (t > T.land) { b.uDirOut.value = this.back ? 1 : sp.dirC ?? 1; b.uRag.value = 0.16; b.uOut.value = lerp(-0.12, 1.16, col); b.uSc.value = 1; b.uLift.value = 0; b.uWob.value = 0; b.uTwist.value = 0; b.uSpin.value = 0; b.uShift.value.set(0, 0, 0); } B.show(vb > 0 && col < 1); this.show(this.want, t >= T.land);
      const s = this.rig.streams, k = seg(t, T.flow - 0.05, T.close + 0.1); s.k(k, 1); s.u.uR.value = S.R * 1.02; s.u.uDA.value.set(a.uShift.value.x, a.uLift.value * 0.6, a.uShift.value.z); s.u.uDB.value.set(b.uShift.value.x, b.uLift.value, b.uShift.value.z);
    }
    const midA = this.fa.mid + a.uLift.value, midB = this.ready ? S.base.y + (this.fb.mid - S.base.y) * b.uSc.value + b.uLift.value : midA; C.set(S.base.x + lerp(a.uShift.value.x, b.uShift.value.x, m), Math.max(S.base.y + 0.3, lerp(midA, midB, m)), S.base.z + lerp(a.uShift.value.z, b.uShift.value.z, m));

    this.ringRoad(t); if (!this.back || !o.quick) this.kitFrame(t);
    // ground, backdrop, shock
    const f = this.rig.flood, soft = sp.soft || 0, fk = this.back ? 0.62 * out2(seg(t, 0, T.flow)) : lerp(0.42, 1, io(seg(t, T.flow - 0.1, T.close))) * out3(seg(t, T.grow - 0.08, T.flow + 0.1)); f.u.uK.value = fk; f.u.uShock.value = this.back ? 0 : seg(t, T.land, T.land + 0.6); f.u.uGlow2.value = 0.75 + 0.5 * bump(seg(t, T.close, T.land + 0.4)); f.u.uA.value = 1 - io(seg(t, T.land + (this.back ? 0 : 0.28), T.end - 0.05)); f.mesh.visible = t > T.grow - 0.08 && t < T.end;
    const dim = (this.back ? 0.42 : 0.85) * io(seg(t, T.grow * 0.5, T.light + 0.15)) * (1 - io(seg(t, T.land + 0.05, T.free + 0.15))); f.u.uDim.value = dim * 0.72; if (this.rig.back) { const q = this.rig.back; f.u.uDim.value = dim * 0.72; q.u.uFocus.value.copy(C); q.mesh.position.copy(S.base); q.mesh.scale.setScalar(this.layR * 2.96); q.set(dim * 0.72, dim * (0.7 + 0.5 * S.glow)); } this.mood(dim, C);
    const sh = this.rig.shock, sk = seg(t, T.land, T.land + 0.5); sh.mesh.position.set(S.base.x, S.base.y + 0.25, S.base.z); sh.mesh.rotation.set(-Math.PI / 2, 0, 0); sh.mesh.scale.setScalar(this.layR * 1.25); sh.set(!this.back && sk > 0 && sk < 1 ? out2(sk) : 0, 0.9 - soft * 0.4);

    // beats
    if (!this.back) { this.once('flow', T.flow, () => { this.T.sound('transform_flow', this.pos, { cls: this.cls }); g.fx?.light?.(W.copy(C), TONES[this.cls][0], 8, 0.9); }); if (this.ready) this.once('fall', T.land - 0.16, () => this.want.play?.('land')); this.once('land', T.land, () => { this.thump(1); this.T.sound('transform_land', this.pos, { cls: this.cls }); }); this.once('roar', T.land + 0.12, () => { this.want?.play?.('roar'); this.T.sound('roar', this.pos, { id: this.want?.id, rate: 1 / Math.sqrt(S.size) }); g.bus.emit('ring:roar', { id: this.want?.id }); }); }
    else this.once('land', T.land, () => { this.want?.play?.('land'); this.T.sound('ring_catch', this.pos); });
    this.once('free', T.free, () => { this.slow(1); o.control?.(); o.control = null; });
    this.slow(this.back || this.skipped ? 1 : lerp(1, sp.slow ?? 0.35, io(seg(t, T.grow, T.light)) * (1 - io(seg(t, T.land - 0.06, T.land + 0.02)))));
    if (this.camera) { const w = this.back ? 0.55 * bump(seg(t, 0, T.end)) : Math.min(seg(t, 0.02, 0.42), 1 - seg(t, T.free - 0.12, T.end + 0.12)); const unit = lerp(1.35, (this.fb && !this.back ? this.fb.rad : this.back ? this.fa.rad : 1.35) * 1.02, S.B); this.film(this.back ? [[0, 20, 8, 1.1, 0.55], [T.end, 40, 8, 1.1, 0.62]] : sp.cam, w, Math.max(1.35, unit), dt); }
    return t >= T.end + (this.back ? 0 : 0.12);
  }
  kitFrame(t) { if (this.back) { const S = this.S, T = S.T, r = STAGINGS[this.cls].T, F = { ...TIME, ...r }; this.kitT = lerp(F.land, F.land + 0.95, seg(t, T.light, T.close)); const keep = S.T; S.T = F; this.kit.frame(S, this.kitT); S.T = keep; } else this.kit.frame(this.S, t); }

  /** The ring: hand, overhead, down round the feet, up over the body as it turns to light, wide around the new shape, then closing into its heart. */
  ringRoad(t) {
    const S = this.S, T = S.T, R = this.rig.ring, C = S.C, h = this.o.size || 0.085, p = W; let size, glow, tx = 0, tz = 0, fast = 0;
    if (this.back) { // out of the chest, once around, back into the hand
      const k = seg(t, 0, T.flow), m = seg(t, T.flow, T.close), q = seg(t, T.close - 0.06, T.end - 0.12); this.handOf(this.g.player, this.hand); p.copy(C); size = lerp(0.3, this.fa.R * 0.95, out3(k)); size = lerp(size, 0.7, io(m)); p.y = lerp(C.y, S.base.y + 1.75 * (1 - m) + 0.1, io(m) * 0.6); if (q > 0) { const e = in2(q); size = lerp(size, h, io(q)); p.lerp(this.hand, io(q)); p.y += bump(q) * 0.7; tx = 1.4 * io(q); } glow = 1 - q * 0.8; fast = bump(seg(t, 0, T.close)); R.place(p, q >= 1 ? 0 : size, S.spin * 1.6, tx + 0.18 * Math.sin(S.spin * 0.7), tz, 0, glow, fast); this.wake(p, size, q > 0 && q < 1); return;
    }
    if (t < T.grow) { const k = seg(t, 0, T.grow); if (k < 0.35) this.handOf(this.g.player, this.hand); p.copy(this.hand); const e = out2(k); p.x = lerp(this.hand.x, S.base.x, io(k)); p.z = lerp(this.hand.z, S.base.z, io(k)); p.y = lerp(this.hand.y, S.base.y + 2.35, e); size = lerp(h, 0.55, in2(k)); tx = lerp(1.35, 0.1, io(k)); glow = 0.35 + 0.65 * k; fast = k * 0.6; R.place(p, size, S.spin * 2.2, tx, 0, S.yaw, glow, fast); this.wake(p, size, true); return; }
    this.wake(p, 0, false); const g = seg(t, T.grow, T.light), l = seg(t, T.light, T.light + 0.4), f = seg(t, T.flow - 0.08, T.close - 0.1), c = seg(t, T.close - 0.14, T.land + 0.02), H0 = this.fa.H; p.set(C.x, 0, C.z); let y = lerp(S.base.y + 2.35, S.base.y + 0.12, io(g)); y = lerp(y, S.base.y + H0 * 1.02 + this.A.u.uLift.value, io(l)); size = lerp(0.55, 0.98, out2(g)); size = lerp(size, 0.84, bump(l) * 0.7);
    const wide = Math.max(S.R * 1.12, 1.05); size = lerp(size, wide, io(f)); y = lerp(y, C.y + Math.sin(t * 6) * 0.06 * S.size, io(f)); const mode = this.cls; tx = Math.sin(S.spin * 0.45) * 0.34 * f; tz = Math.cos(S.spin * 0.45) * 0.34 * f; if (mode === 'light' || mode === 'dark') { tx = lerp(tx, Math.PI / 2 * 0.86, io(f)); tz = 0; } else if (mode === 'magic') tx = lerp(tx, 0.9, f); else if (mode === 'ice') { tx *= 0.25; tz *= 0.25; }
    size = lerp(size, Math.max(0.16, this.fb ? this.fb.R * 0.3 : 0.3), in3(c)); fast = Math.max(io(g), io(l), 0.4) * (mode === 'ice' ? 1 - seg(t, T.close - 0.2, T.close) : 1); glow = 1 + 0.5 * c; const gone = seg(t, T.land - 0.02, T.land + 0.1); p.y = y; R.place(p, gone >= 1 ? 0 : size, S.spin * (mode === 'electric' ? 2.2 : 1.3), tx, tz, mode === 'light' || mode === 'dark' ? Math.atan2(S.cam.position.x - C.x, S.cam.position.z - C.z) : S.yaw, glow * (1 - gone), fast);
  }
  wake(p, size, on) { const r = this.rig.trail; if (!on) { if (this.trail0) { r.u.uA.value *= 0.82; if (r.u.uA.value < 0.03) { this.trail0 = false; r.mesh.visible = false; } } return; } if (!this.trail0) { this.trail0 = true; r.fill(0, p); r.u.uA.value = 1; r.mesh.visible = true; } r.push(0, p, 1); r.u.uW.value = Math.max(0.05, size * 0.55); r.done(); }
  finish() { this.o.control?.(); this.result = this.want; if (this.want) { this.show(this.want, true); if (!this.toHuman) this.want.hold = false; } if (this.back) this.show(this.o.from, false); super.finish(); }
}

/** Stage 4 and 5: rings burst out of the body and turn round it, it becomes light from the heart outwards, grows, and keeps a crown and an aura. */
class Grow extends Stage {
  constructor(T, kind, o) {
    super(T, kind, o); const S = this.S, five = o.stage === 5, q = STAGINGS[this.cls].T, base = { ...TIME, ...q }; S.T = this.calm ? { cast: 0, grow: 0.1, light: 0.2, flow: 0.5, close: 0.9, land: 1.0, free: 1.3, end: 1.6 } : { cast: 0, grow: 0.12, light: 0.42, flow: 0.9, close: base.close + (five ? 0.12 : 0), land: base.land + (five ? 0.18 : 0), free: base.land + (five ? 0.85 : 0.66), end: base.land + (five ? 1.25 : 1) };
    this.cover(this.A, o.from); this.fa = this.fit(this.A.box); this.gr = o.grow / (o.from.formScale || 1); S.R = this.fa.R * 1.12 * this.gr; S.H = this.fa.H * this.gr; S.size = clamp(S.R / 1.4, 0.7, 3.2); S.B = 0.7; S.C.set(S.base.x, this.fa.mid, S.base.z); this.layR = clamp(S.R * 2.6 + 2, 5, 12); this.rig.flood.lay(S.ground, S.base, this.layR); this.kit.start(S); this.many = five ? 3 : 2; this.crew = this.rig.more(this.many - 1, () => T.rings.model(o.from.id, { stage: 3 })); o.from.play?.('evolve'); this.set = 0;
    this.pA = this.A.points(this.rig.streams.max, 3); const n = this.rig.streams.u; this.rig.streams.set(this.pA, this.pA); n.uR.value = S.R * 1.3; n.uH.value = S.H; n.uGround.value = S.base.y; n.uSize.value = 0.03 * Math.sqrt(S.size); T.sound('transform_form', this.pos, { stage: o.stage }); this.g.audio?.play?.('transform_' + this.cls, { pos: this.pos });
  }
  step(dt) {
    const S = this.S, T = S.T, o = this.o, c = o.from, g = this.g, A = this.A, a = A.u, five = o.stage === 5; if (o.skip && !this.skipped && this.t > 0.15 && this.t < T.land && ['transform', 'attack', 'jump', 'dodge', 'menu'].some((k) => g.input.hitAny(k))) this.skipped = true; this.rate = this.skipped && this.t < T.land - 0.1 ? 4.5 : 1; const t = (this.t += dt * this.rate); this.rig.u.uTime.value += dt; if (A.lost && t < T.land) this.cover(A, c); A.refit();
    S.B = lerp(0.6, 1, io(seg(t, T.flow, T.close))); S.spin += dt * this.rate * lerp(3, 10, seg(t, 0, T.flow)) * (this.calm ? 0.25 : 1); S.glow = 0.4 + 1.3 * seg(t, T.light, T.close) - 1.3 * seg(t, T.land + 0.1, T.free);
    const swell = back(seg(t, T.flow, T.close + 0.05)), sc = lerp(1, this.gr, swell), cov = seg(t, T.light, T.light + 0.42); a.uDirIn.value = 2; a.uRag.value = 0.2; a.uIn.value = lerp(-0.1, 1.2, cov); a.uGlow.value = 0.85 + 0.6 * bump(seg(t, T.flow, T.land + 0.3)); a.uHeat.value = 0.25 * bump(seg(t, T.flow, T.land)); const hover = S.H * 0.16 * io(seg(t, T.light, T.flow + 0.2)) * (1 - in2(seg(t, T.land - 0.14, T.land)));
    if (t < T.land) { a.uSc.value = sc; a.uLift.value = hover; a.uWob.value = 0.03 * S.size * bump(seg(t, T.flow - 0.1, T.close)); } else { if (!this.set) { this.set = 1; c.formScale = o.grow; c.root.scale.setScalar(o.grow); c.root.updateWorldMatrix(true, true); this.cover(A, c); } a.uSc.value = 1; a.uLift.value = 0; a.uWob.value = 0; a.uDirOut.value = this.spec.dirC ?? 1; a.uOut.value = lerp(-0.12, 1.16, seg(t, T.land + 0.04, T.land + 0.62)); } A.show(cov > 0 && t < T.land + 0.62); this.show(c, cov < 1 || t >= T.land);
    S.C.set(S.base.x, S.base.y + (this.fa.mid - S.base.y) * (t < T.land ? sc : this.gr) + a.uLift.value, S.base.z); const s = this.rig.streams, k = seg(t, T.light + 0.1, T.close + 0.1); s.k(k, 1); s.u.uDB.value.y = hover;
    this.kit.frame(S, t);
    // two or three rings turning round each other like the hoops of a globe, then closing one by one into the heart; the last one becomes the crown
    const born = out3(seg(t, 0, T.light + 0.1)), all = [this.rig.ring, ...this.crew]; all.forEach((r, i) => { const n = all.length, cl = seg(t, T.close - 0.2 + i * 0.05, T.land + (i === n - 1 ? 0.12 : 0.02)), wide = S.R * (1.12 + i * 0.16) * lerp(0.75, 1, S.B), size = lerp(0.2, wide, born) * lerp(1, 0.22, in3(cl)); const ph = i / n * Math.PI, w = S.spin * (0.34 + 0.08 * i) * (i % 2 ? -1 : 1); W.copy(S.C); if (i === n - 1) { this.headOf(c, X, t < T.land ? sc : 1); W.lerp(X, in2(cl)); } r.place(W, cl >= 1 ? 0 : size, S.spin * 1.6, 0.9 * Math.cos(ph) + 0.35 * Math.sin(w), 0.9 * Math.sin(ph) * (i % 2 ? -1 : 1) + 0.35 * Math.cos(w), w, 1.1 * (1 - seg(cl, 0.7, 1)), 0.9); });
    const f = this.rig.flood; f.u.uK.value = out2(seg(t, T.grow, T.flow + 0.3)); f.u.uShock.value = seg(t, T.land, T.land + 0.7); f.u.uGlow2.value = 0.9 + 0.5 * bump(seg(t, T.close, T.land + 0.4)); f.u.uA.value = 1 - io(seg(t, T.land + 0.35, T.end)); f.mesh.visible = t < T.end; const dim = 0.85 * io(seg(t, 0, T.flow)) * (1 - io(seg(t, T.land + 0.1, T.free + 0.15))), q = this.rig.back; f.u.uDim.value = dim * 0.72; q.u.uFocus.value.copy(S.C); q.mesh.position.copy(S.base); q.mesh.scale.setScalar(this.layR * 2.96); q.set(dim * 0.72, dim * (0.7 + 0.5 * S.glow)); this.mood(dim, S.C);
    const sh = this.rig.shock, sk = seg(t, T.land, T.land + 0.55); sh.mesh.position.set(S.base.x, S.base.y + 0.3, S.base.z); sh.mesh.rotation.set(-Math.PI / 2, 0, 0); sh.mesh.scale.setScalar(this.layR * 1.3); sh.set(sk > 0 && sk < 1 ? out2(sk) : 0, 1);
    this.once('land', T.land, () => { this.thump(five ? 1.6 : 1.25); this.T.sound('transform_land', this.pos, { cls: this.cls, gain: 1.2 }); this.T.form.start(c, this.cls, o.stage, o.grow); }); this.once('roar', T.land + 0.1, () => { c.play?.('roar'); this.T.sound('roar', this.pos, { id: c.id, rate: 0.85 / Math.sqrt(S.size) }); }); this.once('free', T.free, () => { this.slow(1); o.control?.(); o.control = null; }); this.slow(this.skipped ? 1 : lerp(1, 0.3, io(seg(t, 0, T.light)) * (1 - io(seg(t, T.land - 0.06, T.land + 0.02)))));
    const w = Math.min(seg(t, 0, 0.36), 1 - seg(t, T.free - 0.1, T.end + 0.12)), k0 = T.land; this.film([[0.2, 24, 12, 1.02, 0.6], [T.light + 0.2, 48, 2, 0.92, 0.56], [T.close, 86, -8, 1.16, 0.54], [k0, 104, -12, 1.04, 0.5], [T.free, 122, -6, 0.94, 0.56]], w, Math.max(1.6, this.fa.rad * lerp(1, this.gr, S.B) * 1.05), dt); return t >= T.end + 0.12;
  }
  headOf(c, out, k = 1) { c.bonePos?.('head', out); if (k !== 1) { out.sub(c.pos).multiplyScalar(k).add(c.pos); } out.y += this.A.u.uLift.value + this.fa.H * 0.16 * k; return out; }
  finish() { this.o.control?.(); this.o.control = null; this.show(this.o.from, true); super.finish(); }
}

/** What stays on the creature during stage 4 and 5: a crown whose lights go out as time runs down, a skin of light, a slow ring of the element at its feet. */
class Form {
  constructor(g) {
    this.g = g; this.u = tones('fire'); this.node = new THREE.Group(); this.node.visible = false; g.scene.add(this.node); this.body = new LightBody(this.u, true); this.crown = new THREE.Group(); this.node.add(this.crown); this.left = 1; this.on = 0; this.c = null; this.cu = { uLeft: { value: 1 }, uA: { value: 1 }, uTall: { value: 1 } };
    const mat = (this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: true, side: THREE.DoubleSide, uniforms: { ...this.u, ...this.cu }, vertexShader: `attribute float aT; varying float vT; varying vec3 vN,vE; varying float vY; void main(){ vT=aT; vY=position.y; vec4 w=modelMatrix*vec4(position,1.); vN=normalize(mat3(modelMatrix)*normal); vE=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w; }`,
      fragmentShader: `uniform vec3 uC1,uC2,uHot,uDeep; uniform float uLeft,uA,uTime; varying float vT; varying vec3 vN,vE; varying float vY; void main(){ float f=1.-abs(dot(normalize(vN),vE)); float lit=smoothstep(uLeft+.012,uLeft-.012,vT); float b=.8+.2*sin(uTime*5.-vT*25.); vec3 c=mix(uDeep*.5+uC1*.12,mix(uC1,uC2,.35+.5*f)*1.35*b+uHot*pow(f,3.)*.8,lit); float a=uA*mix(.35,.96,lit); gl_FragColor=vec4(c,a);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }` })); this.hoop = [new THREE.Mesh(new THREE.BufferGeometry(), mat), new THREE.Mesh(new THREE.BufferGeometry(), mat)]; this.crown.add(...this.hoop); for (const h of this.hoop) { h.frustumCulled = false; h.renderOrder = 6; }
    this.flood = new Flood(this.u, 8, 40); this.node.add(this.flood.mesh); this.p = new THREE.Vector3(); this.q = new THREE.Quaternion();
  }
  /** a hoop with points of the class on it; aT runs once round, so the light can go out like a clock */
  build(cls, stage) {
    const SH = { fire: ['shard', 13, 0.34], water: ['drop', 11, 0.12], ice: ['crystal', 12, 0.36], earth: ['rock', 9, 0.13], leaf: ['leaf', 13, 0.46], magic: ['rune', 9, 0.12], sky: ['feather', 13, 0.6], electric: ['bolt', 9, 0.24], fairy: ['petal', 12, 0.4], poison: ['ball', 11, 0.1], dark: ['crescent', 9, 0.18], light: ['shard', 18, 0.42] }[cls] || ['shard', 12, 0.3], tall = stage === 5 ? 1.35 : 1;
    const make = (R, tube, n, s) => { const P = [], N = [], T = [], add = (geo, m, t) => { const g = geo.index ? geo.toNonIndexed() : geo, p = g.attributes.position, nn = g.attributes.normal, nm = new THREE.Matrix3().getNormalMatrix(m); for (let i = 0; i < p.count; i++) { V.fromBufferAttribute(p, i).applyMatrix4(m); P.push(V.x, V.y, V.z); W.fromBufferAttribute(nn, i).applyMatrix3(nm).normalize(); N.push(W.x, W.y, W.z); T.push(t ?? ((Math.atan2(V.z, V.x) / TAU + 1) % 1)); } }; add(new THREE.TorusGeometry(R, tube, 8, 64).rotateX(Math.PI / 2), M.identity()); if (n) { const geo = SHAPES[SH[0]](), up = SH[0] === 'leaf' || SH[0] === 'feather' || SH[0] === 'petal' || SH[0] === 'crystal'; for (let i = 0; i < n; i++) { const a = i / n * TAU, big = i % 2 ? 0.72 : 1, L = SH[2] * s * big; Q.setFromEuler(E3.set(0, -a, -0.62, 'YXZ')); X.set(up ? L * 0.62 : L, L, up ? L * 0.62 : L); if (SH[0] === 'crystal') X.set(L * 0.2, L, L * 0.2); M.compose(V.set(Math.cos(a) * R * 1.02, up ? 0 : L * 0.9, Math.sin(a) * R * 1.02), Q, X); add(geo, M.clone(), (i + 0.5) / n); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('aT', new THREE.Float32BufferAttribute(T, 1)); return g; };
    for (const h of this.hoop) h.geometry.dispose(); this.hoop[0].geometry = make(1, 0.035, SH[1], tall); this.hoop[1].geometry = make(1.42, 0.022, 0, 1); this.hoop[1].visible = stage === 5;
  }
  start(c, cls, stage, grow) { this.stop(true); this.c = c; this.cls = cls; this.stage = stage; this.grow = grow; this.left = 1; this.on = 0; this.dying = false; retone(this.u, cls); this.build(cls, stage); this.body.reset(); this.body.attach(c.root).addTo(this.node); this.body.show(true); const b = this.body.box; this.R = clamp(Math.hypot(b.max.x - b.min.x, b.max.z - b.min.z) * 0.36, 0.7, 5); this.node.visible = true; c.bonePos('head', this.p); this.hy = clamp((b.max.y - this.p.y) * 0.72, 0.12, 1.4); this.rc = clamp((b.max.y - b.min.y) * 0.15, 0.2, 0.75); this.aura = this.g.fx?.aura?.(c, { cls, strength: stage === 5 ? 1.2 : 0.8 }); this.lay = 0; }
  stop(quick) { const c = this.c; if (!c) return; if (quick) { this.clear(); return; } this.dying = true; }
  clear() { const c = this.c; if (!c) return; if (typeof this.aura === 'function') this.aura(); this.aura = null; this.body.detach(); if (c.root) c.root.scale.setScalar(1); c.formScale = 1; this.c = null; this.node.visible = false; }
  update(dt, real) {
    const c = this.c; if (!c) return; const calm = !!this.g.settings.v.reducedMotion; this.u.uTime.value += dt; this.on = clamp(this.on + (this.dying ? -dt / 0.9 : dt / 0.35)); const k = io(this.on), low = this.left < 0.22 ? 0.72 + 0.28 * Math.sin(this.g.time * (calm ? 2 : 6)) : 1; if (this.dying && this.on <= 0) { this.clear(); return; } if (c.gone || c.root?.parent == null) { this.clear(); return; }
    c.root.scale.setScalar(this.dying ? lerp(1, this.grow, k) : this.grow); c.formScale = c.root.scale.x; if (this.body.lost) { this.body.attach(c.root).addTo(this.node); this.body.show(true); } const b = this.body.u; b.uGlow.value = k * low * (this.stage === 5 ? 0.95 : 0.7) * (c.root.visible ? 1 : 0); this.u.uCenter.value.set(c.pos.x, c.pos.y + 1, c.pos.z); b.uY0.value = c.pos.y; b.uPivot.value.copy(c.pos);
    c.bonePos('head', V); V.y += this.hy + Math.sin(this.g.time * 2.2) * 0.03; if (this.p.distanceToSquared(V) > 9) this.p.copy(V); this.p.lerp(V, 1 - Math.exp(-dt * 18)); this.crown.position.copy(this.p); this.crown.scale.setScalar(this.rc * lerp(2.4, 1, back(this.on))); this.crown.rotation.set(0.16 * Math.sin(this.g.time * 1.3), this.g.time * 0.7, 0.16 * Math.cos(this.g.time * 1.1)); this.hoop[1].rotation.set(0.5 * Math.sin(this.g.time), -this.g.time * 1.6, 0.4); this.cu.uLeft.value = this.dying ? 0 : this.left * 1.02; this.cu.uA.value = k * low; this.crown.visible = c.root.visible;
    this.lay -= dt; if (this.lay <= 0) { this.lay = 0.05; this.flood.lay((x, z) => this.g.world.groundAt(x, c.pos.y + 1, z), c.pos, this.R * 1.5); } const f = this.flood.u; f.uK.value = 1; f.uA.value = 0.34 * k * low; f.uGlow2.value = 1.2; this.flood.mesh.visible = Math.abs(this.g.world.groundAt(c.pos.x, c.pos.y + 1, c.pos.z) - c.pos.y) < 0.8;
  }
}
const E3 = new THREE.Euler();

/** Permanent growth. The old body rises, its rings turn round it, it becomes its next self, and stands there for a proud moment. */
class Evolve extends Stage {
  constructor(T, kind, o) {
    super(T, kind, o); const S = this.S, b = (this.F = { ...TIME, ...this.spec.T }), k = 1.55; S.T = this.calm ? { cast: 0, grow: 0.3, light: 0.4, flow: 0.8, close: 1.3, land: 1.45, free: 2.6, end: 3 } : { cast: 0, grow: 0.7, light: 0.95, flow: 0.7 + b.flow * k * 0.75, close: 0.7 + b.close * k, land: 0.7 + b.land * k, free: 2.2 + b.land * k, end: 2.9 + b.land * k };
    this.show(o.from, true); this.cover(this.A, o.from); this.fa = this.fit(this.A.box); o.to.pos.copy(o.from.pos); o.to.root.position.copy(o.from.pos); o.to.yaw = o.from.yaw; o.to.root.rotation.y = o.from.yaw; o.to.root.updateWorldMatrix(true, true); this.cover(this.Bd, o.to); this.show(o.to, false); this.fb = this.fit(this.Bd.box); S.R = this.fb.R; S.H = this.fb.H; S.size = clamp(S.R / 1.4, 0.6, 3); S.C.set(S.base.x, this.fa.mid, S.base.z); this.layR = clamp(S.R * 2.6 + 1.6, 4, 10); this.rig.flood.lay(S.ground, S.base, this.layR); this.kit.start(S);
    this.streamsSet(); this.crew = this.rig.more(Math.max(0, (o.rings || 2) - 1), () => T.rings.model(o.from.id, { stage: o.to.stage })); o.from.hold = o.to.hold = true; o.from.play?.('evolve'); T.sound('evolve', this.pos); this.g.ui?.cinematic?.(true); this.cin = true;
  }
  streamsSet() { const s = this.rig.streams; s.set(this.A.points(s.max, 3), this.Bd.points(s.max, 5)); const n = s.u; n.uR.value = this.S.R; n.uH.value = this.S.H; n.uGround.value = this.S.base.y; n.uSize.value = 0.026 * Math.sqrt(Math.max(1, this.S.size)); }
  step(dt) {
    const S = this.S, T = S.T, o = this.o, g = this.g, A = this.A, B = this.Bd, a = A.u, b = B.u; if (o.skip && this.t > 0.5 && this.t < T.land && ['interact', 'attack', 'jump', 'menu'].some((k) => g.input.hitAny(k))) this.skipped = true; const t = (this.t += dt * (this.skipped && this.t < T.land - 0.1 ? 5 : 1)); this.rig.u.uTime.value += dt; if (A.lost && t < T.close) this.cover(A, o.from); if (B.lost && t < T.land + 0.6) this.cover(B, o.to);
    const m = io(seg(t, T.flow, T.close)); S.B = lerp(clamp(this.fa.R / S.R, 0.3, 1), 1, m); S.spin += dt * lerp(1.2, 8, io(seg(t, T.grow, T.flow))) * (this.calm ? 0.25 : 1); S.glow = 0.2 + 1.2 * seg(t, T.light, T.flow) - 1.1 * seg(t, T.land + 0.2, T.free);
    const cov = seg(t, T.light, T.light + 0.6); a.uDirIn.value = 1; a.uIn.value = lerp(-0.12, 1.2, cov); a.uRag.value = t < T.flow ? 0.16 : 0.34; a.uDirOut.value = this.spec.dirA || 0; a.uOut.value = lerp(-0.1, 1.15, io(seg(t, T.flow, lerp(T.flow, T.close, 0.7)))); A.show(cov > 0 && t < T.close + 0.2); this.show(o.from, cov < 1);
    const vb = seg(t, T.flow + 0.2, T.close); b.uDirIn.value = this.spec.dirB ?? 2; b.uRag.value = b.uDirIn.value === 0 ? 1 : 0.3; b.uIn.value = t >= T.land ? 2 : lerp(-0.1, 1.2, vb); const up = S.H * 0.3 + 0.4; a.uLift.value = up * io(seg(t, T.light, T.flow)); b.uLift.value = up * (1 - in2(seg(t, T.land - 0.2, T.land))); b.uSc.value = lerp(clamp(this.fa.H / this.fb.H, 0.35, 0.95), 1, back(seg(t, T.flow + 0.2, T.close + 0.1))); b.uGlow.value = 0.85 + 0.5 * bump(seg(t, T.close, T.land + 0.4)); if (t >= T.land) { b.uLift.value = 0; b.uSc.value = 1; b.uDirOut.value = 1; b.uRag.value = 0.16; b.uOut.value = lerp(-0.12, 1.16, seg(t, T.land + 0.08, T.land + 0.95)); } B.show(vb > 0 && t < T.land + 0.95); this.show(o.to, t >= T.land);
    const s = this.rig.streams; s.k(seg(t, T.flow - 0.05, T.close + 0.15), 1); s.u.uDA.value.y = a.uLift.value; s.u.uDB.value.y = b.uLift.value; S.C.set(S.base.x, S.base.y + lerp(this.fa.mid - S.base.y + a.uLift.value, (this.fb.mid - S.base.y) * b.uSc.value + b.uLift.value, m), S.base.z);
    onClock(this.kit, S, this.F, t);
    const all = [this.rig.ring, ...this.crew], n = all.length; all.forEach((r, i) => { const born = io(seg(t, 0.15 + i * 0.16, 0.75 + i * 0.16)), cl = seg(t, T.close + 0.05 + i * 0.05, T.land), an = i / n * TAU + S.spin * 0.22, wide = io(seg(t, T.light - 0.1, T.flow)), ro = lerp(this.fa.R + 0.7, 0, wide); W.set(S.base.x + Math.cos(an) * ro, lerp(S.base.y - 0.3, S.C.y, Math.max(born * 0.92, wide)), S.base.z + Math.sin(an) * ro); W.lerp(S.C, cl); const size = lerp(0.34 * born, S.R * (1.08 + i * 0.13) * lerp(S.B, 1, 0.4), wide) * lerp(1, 0.2, in3(cl)); r.place(W, cl >= 1 || born <= 0 ? 0 : size, S.spin * 1.2, lerp(Math.PI / 2, 0.75 * Math.cos(i * 2.1) + 0.25 * Math.sin(S.spin * 0.3), wide), 0.6 * Math.sin(i * 2.1) * wide, lerp(-an + Math.PI / 2, S.spin * 0.2, wide), born * (0.5 + 0.6 * wide) * (1 - seg(cl, 0.8, 1)), wide * 0.8); });
    const f = this.rig.flood; f.u.uK.value = out2(seg(t, 0.3, T.flow + 0.2)); f.u.uShock.value = seg(t, T.land, T.land + 0.8); f.u.uGlow2.value = 0.85 + 0.4 * bump(seg(t, T.close, T.land + 0.5)); f.u.uA.value = 1 - io(seg(t, T.land + 0.9, T.end)); f.mesh.visible = t < T.end; const dim = 0.82 * io(seg(t, 0.1, T.light)) * (1 - io(seg(t, T.land + 0.5, T.free + 0.2))), q = this.rig.back; f.u.uDim.value = dim * 0.72; q.u.uFocus.value.copy(S.C); q.mesh.position.copy(S.base); q.mesh.scale.setScalar(this.layR * 2.96); q.set(dim * 0.72, dim * (0.7 + 0.5 * S.glow)); this.mood(dim, S.C); const sh = this.rig.shock, sk = seg(t, T.land, T.land + 0.7); sh.mesh.position.set(S.base.x, S.base.y + 0.25, S.base.z); sh.mesh.rotation.set(-Math.PI / 2, 0, 0); sh.mesh.scale.setScalar(this.layR * 1.2); sh.set(sk > 0 && sk < 1 ? out2(sk) : 0, 0.9);
    this.once('land', T.land, () => { this.thump(1); this.T.sound('evolve_land', this.pos); o.to.play?.('land'); }); this.once('roar', T.land + 0.3, () => { o.to.play?.('roar'); this.T.sound('roar', this.pos, { id: o.to.id }); }); this.once('proud', T.land + 1.5, () => o.to.play?.('happy')); this.slow(1);
    const w = Math.min(seg(t, 0, 0.7), 1 - seg(t, T.free, T.end)); this.film([[0.4, 40, 10, 1.05, 0.5], [T.light, 66, 6, 1.02, 0.52], [T.flow + 0.3, 96, 0, 1.18, 0.52], [T.land, 128, -8, 1.08, 0.46], [T.land + 1, 144, -7, 0.94, 0.52], [T.free, 156, -4, 0.98, 0.54]], w, Math.max(1.3, lerp(this.fa.rad, this.fb.rad, m) * 1.05), dt); if (this.cin && t > T.free) { this.cin = false; g.ui?.cinematic?.(false); } return t >= T.end;
  }
  finish() { if (this.cin) this.g.ui?.cinematic?.(false); this.show(this.o.from, false); this.show(this.o.to, true); this.o.to.hold = false; super.finish(); }
}
/** Runs a class kit, which thinks in its own times, on the clock of another scene. */
const MARKS = ['cast', 'grow', 'light', 'flow', 'close', 'land', 'free', 'end'];
function onClock(kit, S, F, t) { const T = S.T; let i = 0; while (i < MARKS.length - 2 && t >= T[MARKS[i + 1]]) i++; const a = MARKS[i], b = MARKS[i + 1], k = t >= T.land ? F.land + (t - T.land) * 0.85 : lerp(F[a], F[b], seg(t, T[a], T[b])); S.T = F; kit.frame(S, k); S.T = T; }

/** Throw: out of the hand in an arc, flat onto the ground, open like a gate, and the creature rises out of it. No camera, the player keeps moving. */
class Throw extends Scene {
  constructor(T, kind, o) {
    super(T, kind, o, false); this.from = this.handOf(o.from, new THREE.Vector3()); this.at = new THREE.Vector3().copy(o.at); T.y0 = this.at.y; this.at.y = T.ground(this.at.x, this.at.z); this.p = new THREE.Vector3(); this.d = Math.hypot(this.at.x - this.from.x, this.at.z - this.from.z); this.fly = clamp(0.3 + this.d * 0.028, 0.36, 0.72); this.spin = 0; this.wind = 0.14; o.coming?.then((c) => { this.c = c; if (!c) this.none = true; }, () => { this.none = true; }); this.rig.trail.fill(0, this.from);
  }
  step(dt) {
    const o = this.o, r = this.rig, R = r.ring, F = this.fly, t = (this.t += dt); r.u.uTime.value += dt; this.spin += dt * 16; const p = this.p, a = this.at;
    if (t < this.wind) { this.handOf(o.from, this.from); p.copy(this.from); R.place(p, o.size || 0.085, this.spin, 1.2, 0, o.from.yaw, 0.5, 0.2); r.trail.fill(0, p); return false; } const k = seg(t, this.wind, this.wind + F);
    if (k < 1) { p.lerpVectors(this.from, a, k); p.y = lerp(this.from.y, a.y + 0.08, k * k) + Math.sin(k * Math.PI) * (0.7 + this.d * 0.12); const s = lerp(0.1, 0.42, io(k)); R.place(p, s, this.spin * 1.3, lerp(0.9, 0.06, io(k)), 0.25 * (1 - k), o.from.yaw, 0.9, 0.7); r.trail.push(0, p); r.trail.u.uW.value = s * 0.7; r.trail.u.uA.value = 1; r.trail.mesh.visible = true; r.trail.done(); return false; }
    this.once('open', 0, () => {}); if (!this.said.hit) { this.said.hit = 1; this.t1 = t; this.T.sound('ring_open', a, { cls: this.cls }); this.g.fx?.light?.(W.copy(a), TONES[this.cls][0], 6, 0.8); if (!this.T.calm) this.g.fx?.shake?.(0.12, 0.15); r.flood.lay(this.T.ground, a, 2.6); this.lay = 2.6; }
    r.trail.u.uA.value *= 0.8; r.trail.mesh.visible = r.trail.u.uA.value > 0.04; let q = t - this.t1; if (this.none) return true; if (!this.ready && this.c) { const c = this.c, root = c.root; c.pos.copy(a); if (c.root.position !== c.pos) root.position.copy(a); root.rotation.y = c.yaw; root.updateWorldMatrix(true, true); const v = root.visible; root.visible = true; if (c.body?.isObject3D) c.body.visible = true; r.b.attach(root); r.b.addTo(r.node); root.visible = v; this.box = r.b.box; this.R = clamp(Math.hypot(this.box.max.x - this.box.min.x, this.box.max.z - this.box.min.z) * 0.4, 0.8, 4.5); this.H = this.box.max.y - a.y; r.flood.lay(this.T.ground, a, clamp(this.R * 1.9, 2.2, 8)); c.root.visible = false; this.ready = true; this.t2 = Math.max(t, this.t1 + 0.12); const n = r.streams.max, P = r.b.points(n, 4), G = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const an = Math.random() * TAU; G[i * 3] = a.x + Math.cos(an) * this.R * 0.9; G[i * 3 + 1] = a.y + 0.05; G[i * 3 + 2] = a.z + Math.sin(an) * this.R * 0.9; } r.streams.set(G, P); r.streams.u.uR.value = this.R; r.streams.u.uH.value = this.H; r.streams.u.uGround.value = a.y; r.streams.u.uSize.value = 0.022; }
    const RR = this.R || 0.9, open = back(clamp(q / 0.32)), s = this.ready ? t - this.t2 : 0, rise = seg(s, 0.06, 0.62), done = seg(s, 0.62, 1.05), fade = seg(s, 0.72, 1.15); const g = r.gate; g.mesh.position.set(a.x, a.y + 0.09, a.z); g.mesh.rotation.set(-Math.PI / 2, 0, 0); g.mesh.scale.setScalar(RR * 1.12 * open); g.set(1 - io(fade), 1); r.flood.u.uK.value = out2(clamp(q / 0.4)); r.flood.u.uA.value = 0.9 * (1 - io(fade)); r.flood.u.uShock.value = seg(s, 0.56, 1.1); r.flood.mesh.visible = true; p.set(a.x, a.y + 0.12, a.z); r.u.uCenter.value.set(a.x, a.y + (this.H || 1) * 0.5, a.z);
    if (this.ready) { const b = r.b.u; b.uIn.value = 2; b.uLift.value = -(this.H + 0.3) * (1 - out3(rise)); b.uSc.value = lerp(0.8, 1, out3(rise)); b.uFloor.value = a.y + 0.02; b.uGlow.value = 0.9 + 0.4 * bump(rise); b.uDirOut.value = 1; b.uRag.value = 0.16; b.uOut.value = done > 0 ? lerp(-0.12, 1.16, done) : -1; r.b.show(s > 0.06 && done < 1); r.streams.k(seg(s, 0, 0.7), 0.9); if (done > 0 && !this.said.up) { this.said.up = 1; this.c.root.visible = true; this.c.play?.('roar'); this.T.sound('call', a, { id: this.c.id }); b.uSc.value = 1; } if (done > 0) b.uSc.value = 1; const lift = seg(s, 0.05, 0.62); p.y = a.y + 0.12 + (this.H * 1.05) * io(lift); }
    const close = seg(s, 0.5, 0.85); R.place(p, close >= 1 ? 0 : RR * 1.04 * open * lerp(1, 0.25, in2(close)), this.spin, 0, 0, 0, 1 - close, 0.8); return this.ready && s > 1.16;
  }
  finish() { if (this.c) this.c.root.visible = true; this.result = this.c || null; super.finish(); }
}

/** Recall: the creature turns to light, its body winds into the ring, the ring flies home and is caught. */
class Recall extends Scene {
  constructor(T, kind, o) {
    super(T, kind, o, false); const c = o.from, r = this.rig; this.c = c; T.y0 = c.pos.y; this.at = new THREE.Vector3().copy(c.pos); r.a.attach(c.root).addTo(r.node); const b = r.a.box; this.R = clamp(Math.hypot(b.max.x - b.min.x, b.max.z - b.min.z) * 0.38, 0.6, 4.5); this.H = b.max.y - b.min.y; this.mid = new THREE.Vector3(c.pos.x, (b.max.y + b.min.y) / 2, c.pos.z); this.k = o.quick ? 1.8 : 1; this.spin = 0; this.p = new THREE.Vector3(); this.hand = new THREE.Vector3(); r.u.uCenter.value.copy(this.mid);
    const n = r.streams.max, P = r.a.points(n, 4), G = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const an = Math.random() * TAU; G[i * 3] = this.mid.x + Math.cos(an) * 0.32; G[i * 3 + 1] = this.mid.y + Math.sin(an) * 0.32; G[i * 3 + 2] = this.mid.z; } r.streams.set(P, G); r.streams.u.uR.value = this.R; r.streams.u.uH.value = this.H; r.streams.u.uGround.value = this.at.y; r.streams.u.uSize.value = 0.024;
  }
  step(dt) {
    const r = this.rig, c = this.c, t = (this.t += dt * this.k), a = r.a.u, p = this.p; r.u.uTime.value += dt; this.spin += dt * 17; const cov = seg(t, 0, 0.24), go = seg(t, 0.2, 0.55), fly = seg(t, 0.62, 1.02); a.uDirIn.value = 1; a.uRag.value = 0.18; a.uIn.value = lerp(-0.12, 1.2, cov); a.uDirOut.value = 2; a.uRag.value = 0.3; a.uOut.value = go > 0 ? lerp(1.2, 1.2, go) * go - 0.05 : -1; a.uSc.value = lerp(1, 0.35, in2(go)); a.uTwist.value = 2.4 * in2(go); a.uLift.value = 0.2 * go; r.a.show(cov > 0 && go < 1); if (cov >= 1) c.root.visible = false; r.streams.k(seg(t, 0.18, 0.72), 0.95);
    const size = lerp(this.R * 1.05, 0.34, io(seg(t, 0.12, 0.6))); p.copy(this.mid); if (fly > 0) { this.handOf(this.g.player, this.hand); const e = in2(fly) * 0.6 + fly * 0.4; p.lerp(this.hand, e); p.y += Math.sin(fly * Math.PI) * 0.9; r.trail.push(0, p); r.trail.u.uW.value = 0.2; r.trail.u.uA.value = 1; r.trail.mesh.visible = true; r.trail.done(); } else r.trail.fill(0, p); this.once('go', 0.62, () => this.T.sound('ring_return', p)); this.once('catch', 0.9, () => this.g.player.play?.('catch'));
    r.ring.place(p, fly >= 1 ? 0 : lerp(size * out2(clamp(t / 0.14)), this.o.size || 0.085, io(fly)), this.spin, lerp(0.2, Math.PI / 2, io(seg(t, 0.2, 0.6))), 0, Math.atan2(this.g.camera.position.x - p.x, this.g.camera.position.z - p.z), 1 - fly * 0.5, 0.8);
    if (fly >= 1 && !this.said.got) { this.said.got = 1; this.T.sound('ring_catch', p); r.trail.mesh.visible = false; } if (this.said.got) { const q = seg(t, 1.02, 1.3), s = r.shock; this.handOf(this.g.player, this.hand); s.mesh.position.copy(this.hand); s.mesh.quaternion.copy(this.g.camera.quaternion); s.mesh.scale.setScalar(0.5); s.set(q < 1 ? out2(q) : 0, 0.8); } return t > 1.32;
  }
  finish() { this.c.root.visible = false; super.finish(); }
}
