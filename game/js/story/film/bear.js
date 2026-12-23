// A carved white bear, for the afternoon on the slide. Used until the real one of the game is there.
import * as THREE from 'three';
import { Sculpt, cap, ell } from '../../sculpt.js';
import { carve, dials } from './stone.js';

let G = null; // shared shape
function shape() {
  const s = new Sculpt(); s.bone('hips', null, [0, 1.05, -0.6]); s.bone('chest', 'hips', [0, 1.15, 0.45]); s.bone('neck', 'chest', [0, 1.28, 0.95]); s.bone('head', 'neck', [0, 1.42, 1.3]); for (const [n, x] of [['L', -1], ['R', 1]]) { s.bone('f' + n, 'chest', [0.36 * x, 1.05, 0.6]); s.bone('g' + n, 'f' + n, [0.38 * x, 0.6, 0.6]); s.bone('h' + n, 'hips', [0.34 * x, 0.95, -0.72]); s.bone('k' + n, 'h' + n, [0.37 * x, 0.55, -0.62]); }
  s.add(0, cap('hips', [0, 1.05, -0.62], [0, 1.1, 0], 0.5, 0.53), cap('chest', [0, 1.1, 0], [0, 1.16, 0.6], 0.53, 0.5), ell('hips', [0, 0.9, -0.1], [0.58, 0.5, 0.78]), ell('chest', [0, 1.05, 0.55], [0.55, 0.52, 0.5]), ell('chest', [0, 1.45, 0.52], [0.34, 0.27, 0.4]), ell('hips', [0, 1.08, -0.82], [0.48, 0.47, 0.4]), ell('hips', [0, 1.12, -1.24], [0.1, 0.1, 0.11]), cap('neck', [0, 1.24, 0.75], [0, 1.42, 1.25], 0.46, 0.36), ell('head', [0, 1.5, 1.42], [0.36, 0.32, 0.35]), cap('head', [0, 1.42, 1.62], [0, 1.37, 1.92], 0.19, 0.145));
  for (const [n, x] of [['L', -1], ['R', 1]]) s.add(0, ell('head', [0.27 * x, 1.78, 1.32], [0.1, 0.105, 0.06]), ell('head', [0.17 * x, 1.43, 1.5], [0.18, 0.17, 0.2]), cap('f' + n, [0.34 * x, 1.05, 0.6], [0.38 * x, 0.6, 0.58], 0.25, 0.2), cap('g' + n, [0.38 * x, 0.6, 0.58], [0.38 * x, 0.18, 0.62], 0.19, 0.17), ell('g' + n, [0.38 * x, 0.11, 0.7], [0.19, 0.115, 0.25]), cap('h' + n, [0.32 * x, 0.95, -0.74], [0.37 * x, 0.55, -0.6], 0.29, 0.21), cap('k' + n, [0.37 * x, 0.55, -0.6], [0.37 * x, 0.17, -0.76], 0.18, 0.16), ell('k' + n, [0.37 * x, 0.1, -0.68], [0.18, 0.11, 0.26]));
  s.add(1, ell('head', [0, 1.44, 2.05], [0.072, 0.055, 0.045]), ell('head', [0.135, 1.585, 1.735], [0.034, 0.04, 0.03]), ell('head', [-0.135, 1.585, 1.735], [0.034, 0.04, 0.03])); s.res = { 0: 62, 1: 40 }; const r = s.build(0.13); const a = r.geo.attributes.aSlot, c = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) c.set(a.getX(i) > 0.5 ? [0.012, 0.012, 0.02] : [0.88, 0.87, 0.84], i * 3); r.geo.setAttribute('color', new THREE.BufferAttribute(c, 3)); return r;
}
export const warm = () => (G ||= shape());
export class Bear {
  constructor(set, o = {}) {
    warm(); this.B = {}; const bones = G.bones.map((b) => { const q = new THREE.Bone(); q.name = b.n; this.B[b.n] = q; return q; }); G.bones.forEach((b, i) => { const p = b.parent ? G.bones.find((x) => x.n === b.parent) : null; bones[i].position.set(b.at[0] - (p?.at[0] || 0), b.at[1] - (p?.at[1] || 0), b.at[2] - (p?.at[2] || 0)); if (p) this.B[b.parent].add(bones[i]); });
    this.u = dials({ tone: 0.5, bump: 0.9, waveN: 0.4, ...o }); this.mat = carve(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 }), { u: this.u }); this.mesh = new THREE.SkinnedMesh(G.geo, this.mat); this.mesh.add(bones[0]); this.root = new THREE.Group(); this.tilt = new THREE.Group(); this.root.add(this.tilt); this.tilt.add(this.mesh); this.mesh.updateMatrixWorld(true); this.mesh.bind(new THREE.Skeleton(bones)); this.mesh.castShadow = this.mesh.receiveShadow = true; this.mesh.frustumCulled = false; set.scene.add(this.root); set.actors.push(this); this.pos = this.root.position;
  }
  /** back 0..1 (lying on its back), sit 0..1, wave = how much the legs kick */
  pose(t, back, sit, wave = 0.4, look = 0) {
    const B = this.B, R = (n, x, y = 0, z = 0) => B[n].rotation.set(x, y, z), s = Math.sin; this.tilt.rotation.set(-1.02 * sit, 0, Math.PI * back); this.tilt.position.set(0, back * 1.62 + sit * 0.44, 0.35 * sit); R('chest', 0.16 * sit + 0.1 * back, 0, 0.05 * s(t * 5) * back); R('neck', 0.55 * sit - 0.55 * back, 0.1 * s(t * 2)); R('head', 0.4 * sit - 0.25 * back + look * 0.45, 0.25 * s(t * 1.4) * (1 - look), 0.1 * s(t * 3) * back);
    for (const [n, x, p] of [['L', -1, 0], ['R', 1, 2.1]]) { R('f' + n, -0.35 * back - 0.75 * sit * (0.6 + look) + wave * 0.5 * s(t * 6 + p) * back + look * 0.08 * s(t * 3 + p), 0, x * (0.55 * back + 0.12 * sit)); R('g' + n, -0.5 * back - 0.75 * look * sit + wave * 0.3 * s(t * 7 + p) * back); R('h' + n, -0.5 * back - 0.62 * sit + wave * 0.45 * s(t * 5.4 + p + 1) * back, 0, x * (0.5 * back + 0.42 * sit)); R('k' + n, 0.7 * back + 0.35 * sit + wave * 0.3 * s(t * 6.3 + p) * back); }
  }
  life(k) { this.u.uLife.value = k; } update() {} dispose() { this.mat.dispose(); this.mesh.skeleton.dispose(); this.root.removeFromParent(); }
}
