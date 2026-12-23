// Everybody who appears in the films: the real creatures and the real people of the game, dressed in stone that can come alive, and the rings.
import * as THREE from 'three';
import { loadCreature, hasModel } from '../../creatures/model.js';
import { Animator } from '../../creatures/anim.js';
import { Humanoid } from '../../people/humanoid.js';
import { buildRing, releaseRing } from '../../rings/ringmodel.js';
import { carve, dials, tint, dial } from './stone.js';
import { clamp } from '../../util.js';

const A = new THREE.Vector3(), B = new THREE.Vector3();
/** A small world the figures believe in: flat stage ground or whatever ground the shot gives them. */
export const stageWorld = (ground = () => 0) => ({ groundAt: (x, y, z) => ground(x, z), heightAt: (x, z) => ground(x, z), waterAt: () => -Infinity, collide: (p) => p, wind: new THREE.Vector3(0.4, 0, 0.2) });

export class Beast {
  /** o: at [x,y,z], yaw, size (whole length or height in metres, optional), stage, far, stone dials */
  static async load(set, id, o = {}) { await set.rest(); const m = await loadCreature(id, { stage: o.stage || 3, far: !!o.far }); await set.rest(); return new Beast(set, id, m, o); }
  constructor(set, id, m, o) {
    this.set = set; this.id = id; this.info = m.info; this.root = m.root; this.holder = new THREE.Group(); this.holder.add(m.root); this.pos = this.holder.position; const g = globalThis.game, rec = g?.data?.byId?.[id] || {}; this.cls = rec.cls || id.split('_')[0]; this.color = g?.data?.classes?.[this.cls]?.color || '#ffd27a';
    const big = Math.max(m.info.length, m.info.height), k = (this.k = o.size ? o.size / big : 1); this.holder.scale.setScalar(k); this.height = m.info.height * k; this.length = m.info.length * k;
    this.u = dials({ gold: 0.9, tone: 0.75, carve: 0.03, waveC: this.color, waveN: 0.45, bump: 1.1, dust: 0.45, paint: 1.12, ...o }); this.mats = o.real ? (m.info.meshes.forEach((q) => { q.castShadow = !q.userData.eye; q.receiveShadow = true; }), []) : m.info.meshes.map((q) => { const s = q.material, n = new THREE.MeshStandardMaterial(); n.copy(s); n.userData = {}; n.envMapIntensity = 0; const bb = q.geometry.boundingBox || (q.geometry.computeBoundingBox(), q.geometry.boundingBox), h = Math.max(bb.max.x - bb.min.x, bb.max.y - bb.min.y, bb.max.z - bb.min.z); if (!q.userData.eye) this.u.uSc.value = (big * k) / h; carve(n, { u: this.u }); q.material = n; q.castShadow = !q.userData.eye && o.shadow !== false; q.receiveShadow = true; return n; });
    if (o.placeholderTint !== false && m.info.placeholder) for (const n of this.mats) n.color.set(this.color).lerp(new THREE.Color('#fff'), 0.45);
    this.anim = new Animator(m.root, rec, m.info); this.anim.ground = (x, y, z) => set.ground(x, z); if (o.at) this.pos.set(...o.at); this.yaw = o.yaw ?? 0; this.holder.rotation.y = this.yaw; this.speed = 0; this.last = this.pos.clone(); set.scene.add(this.holder); set.actors.push(this); this.time = 0; this.rate = o.rate ?? 1;
  }
  play(n, o) { return this.anim.play(n, o); }
  life(k) { this.u.uLife.value = k; }
  wave(p, r) { this.u.uWave.value.set(p.x ?? p[0], p.y ?? p[1], p.z ?? p[2], r); }
  glow(a, c = this.color) { tint(this.u.uGlow.value, c, a); }
  light(a, c = this.color) { tint(this.u.uLit.value, c, a); }
  gone(k, c) { this.u.uGone.value = k; if (c) this.u.uGoneC.value.set(c); this.holder.visible = k < 0.995; }
  head(out) { const b = this.anim.bone('head'); return b ? b.getWorldPosition(out) : out.copy(this.pos).setY(this.pos.y + this.height * 0.8); }
  /** Moves by itself along a straight line; the legs follow the real speed. */
  to(x, z, v, dt) { const dx = x - this.pos.x, dz = z - this.pos.z, d = Math.hypot(dx, dz); if (d > 0.05) { const s = Math.min(d, v * dt); this.pos.x += (dx / d) * s; this.pos.z += (dz / d) * s; const y = Math.atan2(dx, dz); let e = (y - this.yaw) % 6.2832; if (e > Math.PI) e -= 6.2832; if (e < -Math.PI) e += 6.2832; this.yaw += e * Math.min(1, dt * 7); } return d; }
  update(dt) {
    const h = this.holder; h.rotation.y = this.yaw; if (this.air === undefined) this.pos.y = this.fixY ?? this.set.ground(this.pos.x, this.pos.z); const v = dt > 0 ? A.copy(this.pos).sub(this.last).length() / dt : 0; this.last.copy(this.pos); this.speed += ((v > 60 ? 0 : v) - this.speed) * Math.min(1, dt * 12);
    if (!h.visible) return; this.anim.setLocomotion({ speed: this.still ? 0 : this.speed / this.k, mode: this.air ? 'air' : 'ground', grounded: !this.air, ...(this.loco || {}) }); h.updateWorldMatrix(true, false); if (!this.frozen) this.anim.update(dt * this.rate);
  }
  dispose() { this.anim.dispose(); this.holder.removeFromParent(); for (const m of this.mats) m.dispose(); this.info.dispose(); }
}
export { hasModel };

// ---------------------------------------------------------------- people
/** Long cloak with a high collar, hung on the same bones as the body. */
function cloak(h, o) {
  const f = h.fig, sk = f.mesh?.skeleton; if (!sk) return null; const id = (n) => sk.bones.findIndex((b) => b.name === n), I = { chest: id('chest'), spine: id('spine'), hips: id('hips'), l: id('baL'), r: id('baR'), neck: id('neck'), head: id('head') }; const W = 26, H = 16, p = [], uv = [], si = [], sw = [], ix = [], len = o.len ?? 1.24, open = o.open ?? 0.95, wide = o.wide ?? 1;
  const rows = []; for (let j = 0; j <= H; j++) { const t = j / H; const y = 1.50 - t * len; let rx, rz, z0; if (t < 0.05) { rx = 0.105; rz = 0.1; z0 = -0.03; } else if (t < 0.14) { const q = (t - 0.05) / 0.09; rx = 0.105 + q * 0.125; rz = 0.1 + q * 0.04; z0 = -0.03; } else { const q = (t - 0.14) / 0.86; rx = 0.23 + q * 0.17 * wide; rz = 0.14 + q * 0.2 * wide; z0 = -0.035 - q * 0.05; } rows.push([y, rx, rz, z0, t]); }
  rows.unshift([1.56, 0.135, 0.13, -0.035, -0.02], [1.585, 0.15, 0.142, -0.035, -0.04]); rows[0][4] = -0.04; [rows[0], rows[1]] = [[1.585, 0.15, 0.142, -0.035, -0.04], [1.545, 0.118, 0.112, -0.032, -0.02]];
  for (const [y, rx, rz, z0, t] of rows) for (let i = 0; i <= W; i++) { const u = i / W, a = open + u * (Math.PI * 2 - open * 2), fold = 1 + 0.07 * Math.max(0, t) * Math.sin(u * 34 + 1) + 0.035 * Math.max(0, t) * Math.sin(u * 13); p.push(Math.sin(a) * rx * fold, y, z0 + Math.cos(a) * rz * fold); uv.push(u, Math.max(0, t)); const w = [0, 0, 0, 0], b = [0, 0, 0, 0]; const k = clamp((t - 0.2) / 0.3), sd = Math.sin(a) > 0 ? I.r : I.l; if (t < 0.03) { b[0] = I.neck; w[0] = 0.5; b[1] = I.chest; w[1] = 0.5; } else { b[0] = I.chest; w[0] = 1 - k; b[1] = I.hips; w[1] = k * (t > 0.5 ? 0.62 : 0.8); b[2] = sd; w[2] = k * (t > 0.5 ? 0.38 : 0.2) * Math.min(1, Math.abs(Math.sin(a)) * 1.6); w[1] += k - w[1] - w[2]; } si.push(...b.map((q) => Math.max(0, q))); sw.push(...w); }
  const n = W + 1; for (let j = 0; j + 1 < rows.length; j++) for (let i = 0; i < W; i++) { const a = j * n + i; ix.push(a, a + n, a + 1, a + 1, a + n, a + n + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4)); g.setIndex(ix); g.computeVertexNormals(); const m = new THREE.MeshStandardMaterial({ color: o.color || '#6a4a8a', side: THREE.DoubleSide, roughness: 0.9 }); return { g, m, sk };
}
export class Person {
  static async load(set, look, o) { await set.rest(); return new Person(set, look, o); }
  constructor(set, look, o = {}) {
    const g = globalThis.game; this.set = set; const w = stageWorld((x, z) => set.ground(x, z)); this.h = new Humanoid({ world: o.world || w, settings: g.settings, quality: g.quality, time: 0 }, { look }); this.root = this.h.root; this.pos = this.root.position; this.k = (look.height || 1.75) / 1.75; set.scene.add(this.root); this.yaw = o.yaw ?? 0; if (o.at) this.pos.set(...o.at); this.root.rotation.y = this.yaw; set.actors.push(this); this.color = o.color || '#ffd27a';
    this.u = dials({ tone: 0.35, carve: 0.006, waveC: this.color, waveN: 0.3, bump: 0.8, dust: 0.35, scale: 2.2, line: 20, ...o }); this.mats = []; this.junk = [];
    if (!o.real) { const m = carve(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.84, side: THREE.DoubleSide }), { u: this.u }); this.h.fig.mesh.material = m; this.mats.push(m); }
    if (o.cloak) { const c = cloak(this.h, o.cloak === true ? { color: this.color } : { color: this.color, ...o.cloak }); if (c) { const m = o.real ? c.m : carve(c.m, { u: this.u }), q = new THREE.SkinnedMesh(c.g, m); q.frustumCulled = false; q.castShadow = q.receiveShadow = true; this.h.fig.mesh.parent.add(q); q.bind(c.sk, this.h.fig.mesh.bindMatrix); this.mats.push(m); this.junk.push(c.g); } }
    this.h.fig.mesh.castShadow = o.shadow !== false;
  }
  play(n, o) { return this.h.play(n, o); }
  /** Something with the arms only, while the body goes on sitting or lying. */
  also(n, o) { const A = this.h.acts.filter((a) => a.full && !a.out); const s = this.h.play(n, o); for (const a of A) a.out = false; return s; }
  life(k) { this.u.uLife.value = k; } wave(p, r) { this.u.uWave.value.set(p.x, p.y, p.z, r); } glow(a, c = this.color) { tint(this.u.uGlow.value, c, a); } light(a, c = this.color) { tint(this.u.uLit.value, c, a); } gone(k, c) { this.u.uGone.value = k; if (c) this.u.uGoneC.value.set(c); this.root.visible = k < 0.995; }
  hand(out, side = 'handR') { return this.h.bonePos(side, out); }
  head(out) { return this.h.bonePos('head', out); }
  to(x, z, v, dt) { return Beast.prototype.to.call(this, x, z, v, dt); }
  update(dt) { if (!this.root.visible) return; this.root.rotation.y = this.yaw; this.pos.y = this.fixY ?? this.set.ground(this.pos.x, this.pos.z); this.root.updateWorldMatrix(true, false); if (dt > 0 && !this.frozen) this.h.update(Math.min(dt, 0.1)); }
  dispose() { this.h.dead = true; this.root.removeFromParent(); for (const m of this.mats) m.dispose(); for (const j of this.junk) j.dispose(); this.h.fig.free?.(); if (this.h.fig.mesh) this.h.fig.mesh.skeleton?.dispose(); }
}

// ---------------------------------------------------------------- rings
/** A real ring of the game. size = outer radius in metres */
export class Ring {
  /** Making a ring is real work: load() gives every ring a frame of its own. */
  static async load(set, id, o) { await set.rest(); return new Ring(set, id, o); }
  constructor(set, id, o = {}) { const rec = globalThis.game?.data?.byId?.[id] || id; this.set = set; this.model = buildRing(rec, { stage: o.stage || 3, shadow: !!o.shadow, detail: o.detail || 0.75 }); this.root = new THREE.Group(); this.root.add(this.model); this.root.scale.setScalar(o.size || 0.2); this.pos = this.root.position; if (o.at) this.pos.set(...o.at); if (o.turn) this.root.rotation.set(...o.turn); set.scene.add(this.root); set.actors.push(this); const c = globalThis.game?.data?.classes?.[rec.cls || String(id).split('_')[0]]; this.color = c?.color || '#ffd27a'; }
  update() {} dispose() { releaseRing(this.model); this.root.removeFromParent(); }
}
export { dial };
