// Turns packed building data into three.js objects, and keeps moving parts moving.
import * as THREE from 'three';
import { SIZES } from './kit/pack.js';

export const GEO = (c) => { const g = new THREE.BufferGeometry(), A = (a, n, z) => new THREE.BufferAttribute(a, n, z); g.setAttribute('position', A(c.P, 3)); g.setAttribute('normal', A(c.N, 4, true)); g.setAttribute('aCol', A(c.C, 4, true)); g.setAttribute('aUv', A(c.U, 2)); g.setAttribute('aMat', A(c.T, 4)); if (c.L) g.setAttribute('aLamp', A(c.L, 4, true)); g.setIndex(A(c.I, 1)); g.boundingBox = new THREE.Box3(new THREE.Vector3(...c.lo), new THREE.Vector3(...c.hi)); g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere()); g.boundingSphere.radius += 1; return g; };
const DROP = function () { this.array = null; }; // the graphics card has its copy; let the memory go
export function meshOf(c, M) { const g = GEO(c); for (const k in g.attributes) g.attributes[k].onUpload(DROP); g.index.onUpload(DROP); const m = new THREE.Mesh(g, M[c.kind]); m.matrixAutoUpdate = false; if (c.kind === 'leaf') m.customDepthMaterial = M.depth; m.castShadow = c.lod < 2 && (c.kind === 'solid' || c.kind === 'leaf'); m.receiveShadow = c.kind === 'solid' || c.kind === 'leaf'; if (c.kind === 'glow') m.renderOrder = 20; if (c.kind === 'water') m.renderOrder = 4; return m; }

// Low quality (pieces with .big): draw only what is large enough to be seen from here, and let only larger things throw a shadow.
const SEEN = .015, CAST = .055, CAST0 = 1.2, upTo = (big, s) => { let k = 0; while (k < SIZES.length - 1 && SIZES[k + 1] <= s) k++; return big[k + 1]; };
const shadeOn = function () { const u = this.userData; this.geometry.setDrawRange(u.big[0], u.cast - u.big[0]); }, shadeOff = function () { this.geometry.setDrawRange(0, this.userData.draw); };
/** One built place in the scene. dist = how far detail levels reach. */
export class View {
  constructor(data, origin, M, reach = [900, 170, 75]) {
    this.root = new THREE.Group(); this.root.position.copy(origin); this.root.updateMatrixWorld(); this.root.matrixAutoUpdate = false; this.M = M; this.reach = reach; this.queue = data.chunks.slice(); this.parts = []; this.movers = []; this.lamps = data.lamps; this.low = data.chunks.some((c) => c.big); this.tris = data.tris; this.mq = data.movers.slice();
  }
  /** Adds a few chunks per call, so a city never stops a frame. True when all are in. */
  feed(n = 3) {
    while (n-- > 0 && this.queue.length) { const c = this.queue.shift(), m = meshOf(c, this.M); m.updateMatrixWorld(true); m.userData = { lod: c.lod, x: (c.lo[0] + c.hi[0]) / 2, z: (c.lo[2] + c.hi[2]) / 2, y: (c.lo[1] + c.hi[1]) / 2, r: Math.hypot(c.hi[0] - c.lo[0], c.hi[2] - c.lo[2]) / 2 }; if (c.big) { Object.assign(m.userData, { big: c.big, draw: c.I.length, cast: c.I.length }); m.onBeforeShadow = shadeOn; m.onAfterShadow = shadeOff; } this.root.add(m); m.matrixWorld.copy(this.root.matrixWorld); this.parts.push(m); }
    while (!this.queue.length && this.mq.length && n-- > -2) { const d = this.mq.shift(), g = new THREE.Group(); g.position.set(...d.pos); g.rotation.y = d.yaw; g.scale.setScalar(d.scale || 1); const inner = new THREE.Group(); g.add(inner); let r = 0; for (const p of d.parts) { const m = meshOf(p, this.M); m.matrixAutoUpdate = false; inner.add(m); r = Math.max(r, ...p.hi.map(Math.abs), ...p.lo.map(Math.abs)); } this.root.add(g); g.updateMatrixWorld(true); this.movers.push({ ...d, parts: null, g, inner, r, t: Math.random() * 10, ax: new THREE.Vector3(...(d.axis || [0, 1, 0])).normalize() }); }
    if (!this.queue.length && !this.mq.length && !this.halo) { this.halos(); return true; } return !this.queue.length && !this.mq.length;
  }
  halos() { // one soft halo sprite per lamp, all in one draw call
    this.halo = true; const L = this.lamps, n = L.length; if (!n) return; const P = new Float32Array(n * 12), N = new Int8Array(n * 16), C = new Uint8Array(n * 16), U = new Float32Array(n * 8), T = new Uint8Array(n * 16), I = new Uint32Array(n * 6); const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    for (let i = 0; i < n; i++) { const l = L[i]; for (let k = 0; k < 4; k++) { const x = k === 0 || k === 3 ? -1 : 1, y = k < 2 ? -1 : 1, j = i * 4 + k; for (let q = 0; q < 3; q++) { P[j * 3 + q] = l[q]; lo[q] = Math.min(lo[q], l[q] - 3); hi[q] = Math.max(hi[q], l[q] + 3); C[j * 4 + q] = l[3 + q] * 255; } C[j * 4 + 3] = Math.min(255, 150 * l[7]); N[j * 4] = x * 127; N[j * 4 + 1] = y * 127; U[j * 2] = x * .5 + .5; U[j * 2 + 1] = y * .5 + .5; T[j * 4] = 0; T[j * 4 + 2] = (i * 37) % 255; T[j * 4 + 3] = Math.min(255, l[6] * 1.7); } I.set([0, 1, 2, 0, 2, 3].map((q) => q + i * 4), i * 6); }
    const m = meshOf({ kind: 'glow', lod: 0, P, N, C, U, T, L: null, I, lo, hi }, this.M); m.userData = { lod: 0, x: (lo[0] + hi[0]) / 2, z: (lo[2] + hi[2]) / 2, y: 0, r: Math.hypot(hi[0] - lo[0], hi[2] - lo[2]) / 2, night: true }; this.root.add(m); m.matrixWorld.copy(this.root.matrixWorld); this.haloMesh = m;
  }
  update(dt, cam, night, still) {
    const ox = cam.x - this.root.position.x, oz = cam.z - this.root.position.z, R = this.reach; for (const m of this.parts) { const u = m.userData, d = Math.hypot(ox - u.x, oz - u.z) - u.r; m.visible = d < R[u.lod]; if (u.lod === 1) m.castShadow = d < 45; if (u.big && m.visible) { const n = d > 0 ? d : 0; u.draw = upTo(u.big, n * SEEN); u.cast = upTo(u.big, Math.max(CAST0, n * CAST)); m.visible = u.draw > 0; m.castShadow = u.lod < 2 && u.cast > u.big[0] && n < 60; m.geometry.setDrawRange(0, u.draw); } } if (this.haloMesh) this.haloMesh.visible = night > .02;
    for (const m of this.movers) { const d = Math.hypot(ox - m.pos[0], oz - m.pos[2]) - m.r; m.g.visible = d < (this.low ? Math.min(m.far || 420, Math.max(45, m.r * 75)) : m.far || 420); if (!m.g.visible) continue; m.t += dt * (still ? .3 : 1); const a = m.amp ?? .2, s = m.speed ?? 1; if (m.type === 'spin') m.inner.quaternion.setFromAxisAngle(m.ax, m.t * s); else if (m.type === 'swing') m.inner.quaternion.setFromAxisAngle(m.ax, Math.sin(m.t * s) * a); else if (m.type === 'bob') { m.inner.position.y = Math.sin(m.t * s) * a; m.inner.quaternion.setFromAxisAngle(m.ax, Math.sin(m.t * s * .7) * a * .1); } else if (m.type === 'float') { m.inner.position.y = Math.sin(m.t * s + m.id) * a; m.inner.quaternion.setFromAxisAngle(m.ax, Math.sin(m.t * s * .6 + m.id) * .06); } m.g.updateMatrixWorld(true); }
  }
  dispose() { this.root.traverse((o) => { if (o.geometry) o.geometry.dispose(); }); this.root.parent?.remove(this.root); this.parts.length = 0; this.movers.length = 0; this.queue.length = 0; }
}
