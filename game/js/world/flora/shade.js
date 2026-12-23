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
export function patch(K, s) {
  if (K.type === 'tree') return [Math.min(13, (span(K) * 1.05 + K.h * 0.1) * s), 0.62, 0.55]; if (K.type === 'rock') { const R = span(K) * s; return R > 0.45 ? [R * 1.7, 0.55, 1.75] : null; } return K.h * s > 0.85 && !K.water ? [span(K) * s * 1.5, 0.5, 0.45] : null;
}

export class Shade {
  constructor(f, q) {
    this.f = f; this.R = q.name === 'low' ? 95 : q.name === 'high' ? 210 : 150; this.all = new Map(); this.grid = new Map(); this.free = []; this.cap = 0; this.mesh = null; this.group = new THREE.Group(); this.group.name = 'plant shade'; f.group.add(this.group); const k = q.name === 'low' ? 1 : 0.8;
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -8, blending: THREE.CustomBlending, blendSrc: THREE.DstColorFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, uniforms: { uEye: U.uEye, uNight: U.uNight, uSunW: U.uSunW, uR: { value: this.R }, uK: { value: k }, uWide: { value: 1 } },
      vertexShader: 'attribute vec4 aS; uniform vec3 uEye,uSunW; uniform float uR; varying vec4 v; varying float d,nr; void main(){ vec3 p=position,t=uEye-p; d=length(t); nr=mix(.5,1.,smoothstep(34.,64.,d)); p+=t/d*(.03+d*.006); v=aS; v.xy+=uSunW.xz/max(.35,uSunW.y)*.1; d=1.-smoothstep(uR*.6,uR,d); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }',
      fragmentShader: 'uniform float uNight,uK,uWide; varying vec4 v; varying float d,nr; void main(){ float r=length(v.xy),a=1.-smoothstep(.12,1.,r); a=a*a*(3.-2.*a)*v.z*uWide*nr; /* near the eye the true shadow is there too, so the soft patch takes a step back */ float s=step(1.,v.w),c=exp(-r*r*mix(34.,3.4,s))*(v.w-s)*mix(.9,1.,uWide); a=1.-(1.-a)*(1.-c); gl_FragColor=vec4(mix(vec3(1.),vec3(.34,.42,.56),clamp(a*d*uK*(1.-.4*uNight),0.,1.)),1.); }' }); this.mat.name = 'plant shade';
  }
  /** Once the light of the whole map (world.shade) is there, it draws the wide shade; only the dark core at the foot stays here. */
  get core() { return !!this.f.world?.shade; }
  height(l, x, z, y) { const st = this.f.site; if (l === 'g') return st.height(x, z); if (l === 'c') return st.under(x, z, SPOT) ? SPOT.y : y; for (const I of Y.ISLES) if (Math.abs(I.x - x) < I.r && Math.abs(I.z - z) < I.r && st.isle(I, x, z, SPOT)) return SPOT.y; return y; }
  /** Room for `n` patches. All of them lie in one mesh, so the shade of the whole land is one single draw. */
  room(n) {
    if (n <= this.cap) return; const cap = Math.max(256, this.cap * 2, n), P = new Float32Array(cap * NV * 3), S = new Float32Array(cap * NV * 4), I = new Uint32Array(cap * IDX.length); if (this.cap) { P.set(this.P); S.set(this.S); } for (let j = 0, k = 0; j < cap; j++) for (const v of IDX) I[k++] = j * NV + v; for (let j = cap - 1; j >= this.cap; j--) this.free.push(j); this.cap = cap; this.P = P; this.S = S;
    const old = this.mesh, g = new THREE.BufferGeometry(), a = new THREE.BufferAttribute(P, 3), b = new THREE.BufferAttribute(S, 4); a.setUsage(THREE.DynamicDrawUsage); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute('position', a); g.setAttribute('aS', b); g.setIndex(new THREE.BufferAttribute(I, 1)); const m = (this.mesh = new THREE.Mesh(g, this.mat)); m.name = 'plant shade'; m.frustumCulled = false; m.matrixAutoUpdate = false; m.renderOrder = -5; this.group.add(m); if (old) { this.group.remove(old); old.geometry.dispose(); }
  }
  /** Marks one patch for the graphics card. */
  sent(j) { const { position: a, aS: b } = this.mesh.geometry.attributes; a.addUpdateRange(j * NV * 3, NV * 3); b.addUpdateRange(j * NV * 4, NV * 4); a.needsUpdate = b.needsUpdate = true; }
  make(c) {
    const own = [], MT = this.f.place.metas; for (let i = 0; i < c.n; i++) {
      if (c.hide[i] || c.bare[i]) continue; const q = patch(MT[c.K[i]].k, c.S[i]); if (!q) continue; if (!this.free.length) this.room(this.cap + 1); const j = this.free.pop(), { P, S } = this, o = i * 16, [R, a, b] = q, x = c.M[o + 12], z = c.M[o + 14], yp = c.M[o + 13], y = this.height(c.layer, x, z, yp); let k = j * NV; own.push(j);
      const put = (X, Yy, Z, u, v) => { P[k * 3] = X; P[k * 3 + 1] = Yy; P[k * 3 + 2] = Z; S[k * 4] = u; S[k * 4 + 1] = v; S[k * 4 + 2] = a; S[k * 4 + 3] = b; k++; }; put(x, y, z, 0, 0); for (const [w, m] of RINGS) for (let e = 0; e < m; e++) { const g = e / m * TAU, u = Math.sin(g), v = Math.cos(g), px = x + u * R * w, pz = z + v * R * w; put(px, clamp(this.height(c.layer, px, pz, yp), y - R * w, y + R * w), pz, u * w, v * w); } this.sent(j);
    } return own;
  }
  /** Trees of one large square, for the grass. */
  note(key, c) { if (c.size !== BIG) return; const L = [], MT = this.f.place.metas; for (let i = 0; i < c.n; i++) { if (c.hide[i]) continue; const K = MT[c.K[i]].k, q = K.type === 'plant' ? null : patch(K, c.S[i]); if (q) L.push([c.M[i * 16 + 12], c.M[i * 16 + 14], q[0], K.type === 'tree' ? 0.6 : 0.5]); } this.grid.set(key, L); }
  /** Everything that throws shade into a square of grass. */
  around(layer, x0, z0, S, out) { out.length = 0; const a = Math.floor((x0 - 13) / BIG), b = Math.floor((x0 + S + 13) / BIG), c = Math.floor((z0 - 13) / BIG), d = Math.floor((z0 + S + 13) / BIG); for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) for (const q of this.grid.get(`${layer}b${i}.${j}`) || []) if (q[0] > x0 - q[2] && q[0] < x0 + S + q[2] && q[1] > z0 - q[2] && q[1] < z0 + S + q[2]) out.push(q); return out; }
  /** Is everything planted that could throw shade here? */
  ready(layer, x0, z0, S) { const a = Math.floor((x0 - 6) / BIG), b = Math.floor((x0 + S + 6) / BIG), c = Math.floor((z0 - 6) / BIG), d = Math.floor((z0 + S + 6) / BIG), C = this.f.cells, W = Y.WORLD / 2; for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) if (!C.has(`${layer}b${i}.${j}`) && Math.abs((i + 0.5) * BIG) < W && Math.abs((j + 0.5) * BIG) < W && layer === 'g') return false; return true; }
  drop(key) { const m = this.all.get(key); if (m) for (const j of m.own) { this.P.fill(0, j * NV * 3, (j + 1) * NV * 3); this.S.fill(0, j * NV * 4, (j + 1) * NV * 4); this.sent(j); this.free.push(j); } this.all.delete(key); }
  /** Builds at most one square at a time (all of them when `now`) and forgets the ones that are far. */
  update(eye, layer, now) {
    const C = this.f.cells, R = this.core ? Math.min(60, this.R) : this.R, u = this.mat.uniforms; u.uR.value = R; u.uWide.value = this.core ? 0 : 1; let made = false, n = 0; for (const k of this.all.keys()) if (!C.has(k)) this.drop(k); for (const k of this.grid.keys()) if (!C.has(k)) this.grid.delete(k);
    for (const [k, c] of C) {
      if (!c.n) continue; const d = Math.hypot(c.x - eye.x, c.z - eye.z) - R * (c.size === BIG ? 1 : 0.42) - c.size * 0.5, near = (c.layer === 'c') === (layer === 'c'); let m = this.all.get(k); if (m && (m.cell !== c || m.stamp !== (c.stamp || 0))) { this.drop(k); this.note(k, c); m = null; } if (m && (!near || d > 24)) { this.drop(k); m = null; }
      if (!m && near && d < 0 && (now || !made)) { made = true; m = { cell: c, stamp: c.stamp || 0, own: this.make(c) }; this.all.set(k, m); } if (m) n += m.own.length;
    }
    this.tris = this.cap * IDX.length / 3; this.draws = n ? 1 : 0; this.used = n; if (this.mesh) { let top = this.cap; if (this.free.length) { top = 0; for (const m of this.all.values()) for (const j of m.own) if (j >= top) top = j + 1; } this.mesh.geometry.setDrawRange(0, top * IDX.length); this.tris = top * IDX.length / 3; this.mesh.visible = n > 0; } return made;
  }
  dispose() { this.all.clear(); this.grid.clear(); if (this.mesh) this.mesh.geometry.dispose(); this.mesh = null; this.mat.dispose(); this.f.group.remove(this.group); }
}
