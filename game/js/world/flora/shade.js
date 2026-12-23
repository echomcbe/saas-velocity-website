// The soft dark patch on the ground under every tree, bush and stone. It follows the land, costs one draw per square and is there at every quality level,
// so that nothing seems to float. shadeAt() tells the grass the same thing, so that blades under a tree are as dark as the ground they stand on.
import * as THREE from 'three';
import { clamp, TAU } from '../../util.js';
import { newSpot, Y } from './site.js';
import { U } from './material.js';
import { span, BIG } from './place.js';

const RINGS = [[0.16, 6], [0.5, 8], [1, 10]], NV = 25, SPOT = newSpot(), IDX = [];
{ // centre, then the rings, sewn together
  let a = 1; for (let i = 0; i < 6; i++) IDX.push(0, a + i, a + (i + 1) % 6); for (let q = 1; q < 3; q++) { const [, m] = RINGS[q - 1], [, n] = RINGS[q], b = a + m; let i = 0, j = 0; while (i < m || j < n) { if (j >= n || (i < m && (i + 1) / m <= (j + 1) / n)) { IDX.push(a + (i % m), b + (j % n), a + ((i + 1) % m)); i++; } else { IDX.push(a + (i % m), b + (j % n), b + ((j + 1) % n)); j++; } } a = b; }
}
/** How wide and how dark: [radius, soft shade 0..1, dark core 0..1] or null. */
function patch(K, s) {
  if (K.type === 'tree') return [Math.min(13, (span(K) * 1.05 + K.h * 0.1) * s), 0.62, 0.55]; if (K.type === 'rock') { const R = span(K) * s; return R > 0.45 ? [R * 1.7, 0.55, 0.75] : null; } return K.h * s > 0.85 && !K.water ? [span(K) * s * 1.5, 0.5, 0.45] : null;
}

export class Shade {
  constructor(f, q) {
    this.f = f; this.R = q.name === 'low' ? 95 : q.name === 'high' ? 210 : 150; this.all = new Map(); this.grid = new Map(); this.group = new THREE.Group(); this.group.name = 'plant shade'; f.group.add(this.group); const k = q.name === 'low' ? 1 : 0.8;
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -8, blending: THREE.CustomBlending, blendSrc: THREE.DstColorFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, uniforms: { uEye: U.uEye, uNight: U.uNight, uSunW: U.uSunW, uR: { value: this.R }, uK: { value: k } },
      vertexShader: 'attribute vec4 aS; uniform vec3 uEye,uSunW; uniform float uR; varying vec4 v; varying float d; void main(){ vec3 p=position,t=uEye-p; d=length(t); p+=t/d*(.03+d*.006); v=aS; v.xy+=uSunW.xz/max(.35,uSunW.y)*.1; d=1.-smoothstep(uR*.6,uR,d); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }',
      fragmentShader: 'uniform float uNight,uK; varying vec4 v; varying float d; void main(){ float r=length(v.xy),a=1.-smoothstep(.12,1.,r); a=a*a*(3.-2.*a)*v.z; float c=exp(-r*r*34.)*v.w; a=1.-(1.-a)*(1.-c); gl_FragColor=vec4(mix(vec3(1.),vec3(.26,.33,.46),clamp(a*d*uK*(1.-.4*uNight),0.,1.)),1.); }' }); this.mat.name = 'plant shade';
  }
  height(l, x, z, y) { const st = this.f.site; if (l === 'g') return st.height(x, z); if (l === 'c') return st.under(x, z, SPOT) ? SPOT.y : y; for (const I of Y.ISLES) if (Math.abs(I.x - x) < I.r && Math.abs(I.z - z) < I.r && st.isle(I, x, z, SPOT)) return SPOT.y; return y; }
  make(c) {
    const L = [], MT = this.f.place.metas; for (let i = 0; i < c.n; i++) { if (c.hide[i] || c.bare[i]) continue; const s = c.S[i], q = patch(MT[c.K[i]].k, s); if (q) L.push(i, q); } const n = L.length / 2; if (!n) return null; const P = new Float32Array(n * NV * 3), S = new Float32Array(n * NV * 4), I = n * NV > 65535 ? new Uint32Array(n * IDX.length) : new Uint16Array(n * IDX.length); let lo = 1e9, hi = -1e9, k = 0;
    const put = (x, y, z, u, v, a, b) => { P[k * 3] = x; P[k * 3 + 1] = y; P[k * 3 + 2] = z; S[k * 4] = u; S[k * 4 + 1] = v; S[k * 4 + 2] = a; S[k * 4 + 3] = b; k++; if (y < lo) lo = y; if (y > hi) hi = y; };
    for (let j = 0; j < n; j++) { const o = L[j * 2] * 16, [R, a, b] = L[j * 2 + 1], x = c.M[o + 12], z = c.M[o + 14], yp = c.M[o + 13], y = this.height(c.layer, x, z, yp), base = j * NV; put(x, y, z, 0, 0, a, b); for (const [q, m] of RINGS) for (let i = 0; i < m; i++) { const w = i / m * TAU, u = Math.sin(w), v = Math.cos(w), px = x + u * R * q, pz = z + v * R * q; put(px, clamp(this.height(c.layer, px, pz, yp), y - R * q, y + R * q), pz, u * q, v * q, a, b); } for (let i = 0; i < IDX.length; i++) I[j * IDX.length + i] = base + IDX[i]; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('aS', new THREE.BufferAttribute(S, 4)); g.setIndex(new THREE.BufferAttribute(I, 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(c.x, (lo + hi) / 2, c.z), Math.hypot(c.size * 0.72 + 13, (hi - lo) / 2)); const m = new THREE.Mesh(g, this.mat); m.matrixAutoUpdate = false; m.renderOrder = -5; m.userData.tris = I.length / 3; this.group.add(m); return m;
  }
  /** Trees of one large square, for the grass. */
  note(key, c) { if (c.size !== BIG) return; const L = [], MT = this.f.place.metas; for (let i = 0; i < c.n; i++) { if (c.hide[i]) continue; const K = MT[c.K[i]].k, q = K.type === 'plant' ? null : patch(K, c.S[i]); if (q) L.push([c.M[i * 16 + 12], c.M[i * 16 + 14], q[0], K.type === 'tree' ? 0.6 : 0.5]); } this.grid.set(key, L); }
  /** Everything that throws shade into a square of grass. */
  around(layer, x0, z0, S, out) { out.length = 0; const a = Math.floor((x0 - 13) / BIG), b = Math.floor((x0 + S + 13) / BIG), c = Math.floor((z0 - 13) / BIG), d = Math.floor((z0 + S + 13) / BIG); for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) for (const q of this.grid.get(`${layer}b${i}.${j}`) || []) if (q[0] > x0 - q[2] && q[0] < x0 + S + q[2] && q[1] > z0 - q[2] && q[1] < z0 + S + q[2]) out.push(q); return out; }
  /** Is everything planted that could throw shade here? */
  ready(layer, x0, z0, S) { const a = Math.floor((x0 - 6) / BIG), b = Math.floor((x0 + S + 6) / BIG), c = Math.floor((z0 - 6) / BIG), d = Math.floor((z0 + S + 6) / BIG), C = this.f.cells, W = Y.WORLD / 2; for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) if (!C.has(`${layer}b${i}.${j}`) && Math.abs((i + 0.5) * BIG) < W && Math.abs((j + 0.5) * BIG) < W && layer === 'g') return false; return true; }
  drop(key) { const m = this.all.get(key); if (m?.mesh) { this.group.remove(m.mesh); m.mesh.geometry.dispose(); } this.all.delete(key); }
  /** Builds at most one square at a time (all of them when `now`) and shows the ones that are near. */
  update(eye, layer, now) {
    const C = this.f.cells; let made = false; for (const k of this.all.keys()) if (!C.has(k)) this.drop(k); for (const k of this.grid.keys()) if (!C.has(k)) this.grid.delete(k); this.tris = this.draws = 0;
    for (const [k, c] of C) {
      if (!c.n) continue; const near = Math.hypot(c.x - eye.x, c.z - eye.z) < this.R * (c.size === BIG ? 1 : 0.42) + c.size * 0.5 && (c.layer === 'c') === (layer === 'c'); let m = this.all.get(k); if (m && (m.cell !== c || m.stamp !== (c.stamp || 0))) { this.drop(k); this.note(k, c); m = null; }
      if (!m && near && (now || !made)) { made = true; m = { cell: c, stamp: c.stamp || 0, mesh: this.make(c) }; this.all.set(k, m); } if (m?.mesh) { m.mesh.visible = near; if (near) { this.tris += m.mesh.userData.tris; this.draws++; } }
    } return made;
  }
  dispose() { for (const k of [...this.all.keys()]) this.drop(k); this.grid.clear(); this.mat.dispose(); this.f.group.remove(this.group); }
}
