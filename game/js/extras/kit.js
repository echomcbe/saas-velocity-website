// The prop box: builds every shape once (in a worker), hands out copies that share it, and lets shapes go when nobody has used them for a while.
import * as THREE from 'three';
import { makeMaterials } from '../world/places/kit/materials.js';
import { meshOf } from '../world/places/view.js';
import { build } from '../world/places/build.js';
import { report } from '../core/core.js';
import { fxMaterials } from './fxs.js';

const FILE = '../../extras/shapes', REACH = [170, 60, 30];
/** One prop in the world. root is a normal Object3D: move, turn and scale it. */
const AT = new THREE.Vector3();
export class Thing {
  constructor(kit, name, env) { this.kit = kit; this.name = name; this.env = env; this.root = new THREE.Group(); this.root.name = 'x:' + name; this.parts = []; this.ready = false; this.off = []; this.solid = []; this.shown = true; this.grow = null; }
  fill(T) { this.T = T; T.uses++; for (const p of T.parts) { const m = new THREE.Mesh(p.geometry, p.material); m.castShadow = p.castShadow; m.receiveShadow = p.receiveShadow; m.renderOrder = p.renderOrder; if (p.customDepthMaterial) m.customDepthMaterial = p.customDepthMaterial; m.userData.lod = p.userData.lod; m.matrixAutoUpdate = false; this.root.add(m); this.parts.push(m); } this.ready = true; this.lit = this.env.solid !== false; if (this.placed && this.lit) this.firm(); this.onReady?.(this); }
  /** Puts it somewhere. y is the ground there. */
  at(x, y, z, yaw = 0, s = 1) { this.root.position.set(x, y, z); this.root.rotation.y = yaw; this.root.scale.setScalar(s); this.placed = true; if (this.ready && this.lit) this.firm(); return this; }
  /** Colliders and floors where it stands now. */
  firm() { this.soft(); const w = this.kit.g.world, T = this.T, p = this.root.position, s = this.root.scale.x, a = this.root.rotation.y, c = Math.cos(a), d = Math.sin(a), X = (x, z) => [p.x + (x * c + z * d) * s, p.z + (-x * d + z * c) * s]; if (!w.addCollider || !w.addPlatform) return;
    for (const b of T.data.colliders) { const [x, z] = X(b[0], b[1]), y = p.y + b[5] * s, h = (b[6] - b[5]) * s; if (!b[3]) { this.solid.push(w.addCollider({ x, y, z, r: b[2] * s, h })); continue; } const L = Math.max(b[2], b[3]), S = Math.min(b[2], b[3]), n = Math.max(1, Math.ceil(L / S)), q = b[4] + (b[2] > b[3] ? Math.PI / 2 : 0); for (let i = 0; i < n; i++) { const o = (n === 1 ? 0 : ((i + .5) / n * 2 - 1) * (L - S * .4)), lx = b[0] + Math.sin(q) * o, lz = b[1] + Math.cos(q) * o, [ax, az] = X(lx, lz); this.solid.push(w.addCollider({ x: ax, y, z: az, r: S * 1.08 * s, h })); } } // walls as a row of round posts
    for (const f of T.data.floors) { const [x, z] = X(f.x, f.z), y = p.y + f.y * s; if (f.t === 1) this.solid.push(w.addPlatform({ x, z, r: f.r * s, y })); else if (f.t === 0) this.solid.push(w.addPlatform({ x, z, w: f.w * 2 * s, d: f.d * 2 * s, y: y, yaw: f.a + a, rise: (f.y1 - f.y) * s })); } }
  soft() { for (const f of this.solid) f(); this.solid.length = 0; }
  show(on = true) { this.shown = on; this.root.visible = on; if (!on) this.soft(); else if (this.ready && this.lit) this.firm(); return this; }
  /** Grows from nothing (or shrinks away) over T seconds. axis 'y' only stretches upwards. */
  pop(T = .6, out = false, axis = '') { this.show(true); const s = this.root.scale.x || 1; this.grow = { t: 0, T, out, s: this.size || (this.size = s > .01 ? s : 1), axis }; if (out) this.soft(); return new Promise((ok) => { this.grow.ok = ok; }); }
  update(dt, cam) {
    const G = this.grow; if (G) { G.t += dt; let k = Math.min(1, G.t / G.T); const done = k >= 1; if (G.out) k = 1 - k * k; else { const c = 1.9; k = 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2; } const s = Math.max(.001, k * G.s); if (G.axis === 'y') this.root.scale.set(G.s, s, G.s); else this.root.scale.setScalar(s); if (done) { this.grow = null; this.root.scale.setScalar(G.s); if (G.out) this.show(false); else if (this.lit) this.firm(); G.ok?.(); } }
    if (cam && this.shown) { const d = (this.carried ? this.root.getWorldPosition(AT) : this.root.position).distanceTo(cam), k = this.kit.far; for (const m of this.parts) { m.visible = d < REACH[m.userData.lod] * k * (this.reach || 1); m.castShadow = d < 45 && m.userData.lod < 2 && m.material !== this.kit.M.glow && m.material !== this.kit.M.water; } }
  }
  dispose() { this.dead = true; this.soft(); this.root.removeFromParent(); if (this.T) { this.T.uses--; this.T.at = this.kit.time; } this.parts.length = 0; }
}

export class Kit {
  constructor(g) { this.g = g; this.time = 0; this.T = new Map(); this.jobs = new Map(); this.n = 0; this.far = { low: .7, medium: 1, high: 1.4 }[g.quality?.name] || 1; this.clean = 20; this.ice = new THREE.MeshStandardMaterial({ color: 0xbfe4f6, roughness: .08, metalness: 0, transparent: true, opacity: .5, depthWrite: false, emissive: 0x1a4a66, emissiveIntensity: .35 }); }
  async init() {
    const P = this.g.world?.places; if (P?.M) this.M = P.M; else { this.M = await makeMaterials(this.g.renderer, this.g.quality); this.own = true; this.M.U.uGate.value.fill(0); } this.fx = fxMaterials(this.g, this.M);
    try { this.worker = new Worker(new URL('../world/places/worker.js', import.meta.url), { type: 'module' }); this.worker.onmessage = (e) => { const { n, r, err } = e.data, j = this.jobs.get(n); if (!j) return; this.jobs.delete(n); if (err) { report(err, 'prop ' + j.job.key); j.no(); } else j.ok(r); }; this.worker.onerror = (e) => { e.preventDefault?.(); this.alone(); }; } catch (e) { this.worker = null; }
  }
  alone() { this.worker = null; for (const [n, j] of this.jobs) { this.jobs.delete(n); build(j.job).then(j.ok, (e) => { report(e, 'prop'); j.no(); }); } }
  ask(key, env) { const job = { file: FILE, key, env, seed: 1 }; return new Promise((ok, no) => { if (!this.worker) { build(job).then(ok, (e) => { report(e, 'prop ' + key); no(); }); return; } const n = ++this.n; this.jobs.set(n, { job, ok, no }); this.worker.postMessage({ n, job }); }); }
  /** A prop by name. env: region and what the shape asks for (see props.js). Appears by itself when its shape is ready. */
  make(name, env = {}, parent = this.g.scene) {
    const e = { region: 'goldgrass', ...env }, key = name + JSON.stringify(e), t = new Thing(this, name, e); parent.add(t.root); let T = this.T.get(key); if (!T) { T = { key, uses: 0, at: this.time, parts: null }; this.T.set(key, T); T.wait = this.ask(name, e).then((d) => { T.data = d; T.parts = d.chunks.map((c) => { const m = meshOf(c, this.M); m.userData.lod = c.lod; for (const k in m.geometry.attributes) m.geometry.attributes[k].onUploadCallback = () => {}; m.geometry.index.onUploadCallback = () => {}; return m; }); d.chunks = null; }, () => { T.parts = []; T.data = { colliders: [], floors: [], lamps: [] }; }); }
    if (T.parts) t.fill(T); else T.wait.then(() => { if (!t.dead) t.fill(T); }); return t;
  }
  update(dt) {
    this.time += dt; const w = this.g.world; if (this.own) { const U = this.M.U, h = w?.hour ?? 12, e = Math.sin((h - 6) / 24 * Math.PI * 2); U.uPT.value = this.time; U.uPNight.value = Math.min(1, Math.max(0, (.16 - e) / .24)); const s = w?.sun; if (s?.position) { U.uPSun.value.copy(s.position).sub(s.target.position).normalize(); U.uPSunC.value.copy(s.color).multiplyScalar(s.intensity); } }
    this.fx.update(dt, this.time); if ((this.clean -= dt) < 0) { this.clean = 15; for (const [k, T] of this.T) if (!T.uses && T.parts && this.time - T.at > 90) { for (const p of T.parts) p.geometry.dispose(); this.T.delete(k); } }
  }
  get night() { return this.M?.U.uPNight.value || 0; }
}
