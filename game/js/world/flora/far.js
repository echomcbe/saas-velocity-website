// Pictures of trees for the distance: every kind is painted once from eight sides into one big sheet, then drawn as cards that turn to the eye and still take the light of the day.
import * as THREE from 'three';
import { U, bakeMaterial, farMaterial } from './material.js';
import { TAU } from '../../util.js';

const SLOTS = 48; // two kinds in every row of the sheet
export class Far {
  constructor(renderer, q) {
    const px = (this.px = q.name === 'low' ? 128 : q.name === 'high' ? 192 : 160), o = { count: 2, depthBuffer: true, samples: 4, generateMipmaps: false, magFilter: THREE.LinearFilter, minFilter: THREE.LinearFilter }; this.r = renderer; this.slots = new Array(SLOTS).fill(null);
    this.row = new THREE.WebGLRenderTarget(px * 8, px, o); this.sheet = new THREE.WebGLRenderTarget(px * 16, px * SLOTS / 2, { ...o, depthBuffer: false, samples: 0, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); U.uFar.value = this.sheet.textures[0]; U.uFarN.value = this.sheet.textures[1]; U.uFarG.value.set(16, px, SLOTS / 2);
    this.bakeMat = bakeMaterial(); this.scene = new THREE.Scene(); this.cam = new THREE.OrthographicCamera(0, 1, 1, 0, 0.1, 4000); this.cam.position.set(0, 0, 2000);
    this.copy = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, depthTest: false, depthWrite: false, uniforms: { a: { value: this.row.textures[0] }, b: { value: this.row.textures[1] } }, vertexShader: 'out vec2 v; void main(){ v=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'precision highp float; in vec2 v; uniform sampler2D a,b; layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; void main(){ o0=texture(a,v); o1=texture(b,v); }' });
    const t = new THREE.BufferGeometry(); t.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3)); this.tri = new THREE.Mesh(t, this.copy); this.tri.frustumCulled = false; this.cs = new THREE.Scene(); this.cs.add(this.tri);
    const G = (this.geo = new THREE.InstancedBufferGeometry()); G.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); G.setIndex([0, 1, 2, 0, 2, 3]); this.cap = q.name === 'low' ? 9000 : q.name === 'high' ? 36000 : 20000; this.at = [['iPos', 3], ['iSize', 4], ['iTurn', 4], ['iLod', 2]].map(([k, n]) => { const a = new THREE.InstancedBufferAttribute(new Float32Array(this.cap * n), n); a.setUsage(THREE.DynamicDrawUsage); G.setAttribute(k, a); return a; }); G.instanceCount = 0; G.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
    this.mat = farMaterial(); this.mesh = new THREE.Mesh(G, this.mat); this.mesh.frustumCulled = false; this.mesh.matrixAutoUpdate = false; this.mesh.name = 'far trees'; this.n = 0; this.now = 0;
  }
  /** Paint one kind into the sheet. `geo` is its near or simple mesh. */
  bake(m, geo) {
    let s = this.slots.indexOf(null); if (s < 0) { let old = 1e12; this.slots.forEach((q, i) => { if (q.used < old) { old = q.used; s = i; } }); if (old >= this.now - 1) return false; this.slots[s].slot = -1; } this.slots[s] = m; m.used = this.now;
    const u = geo.userData, half = u.rad * 1.08 + 0.05, b0 = Math.max(u.y0, -0.6), pad = (u.y1 - b0) * 0.04, y0 = b0 - pad, h = u.y1 - b0 + pad * 2; m.half = half; m.tall = h; m.foot = y0; m.slot = s; const r = this.r, C = this.cam; C.left = 0; C.right = half * 16; C.bottom = y0; C.top = y0 + h; C.updateProjectionMatrix();
    const g = new THREE.BufferGeometry(); g.setIndex(geo.index); for (const k of ['position', 'normal', 'uv', 'aA', 'aB', 'aK', 'aX']) g.setAttribute(k, geo.attributes[k]); const n = geo.attributes.position.count; const z = (this.zero && this.zero.count >= n ? this.zero : (this.zero = new THREE.BufferAttribute(new Uint8Array(Math.max(n, 9000) * 4), 4))); g.setAttribute('iVar', z); g.setAttribute('iLod', z); this.scene.clear();
    for (let v = 0; v < 8; v++) { const q = new THREE.Mesh(g, this.bakeMat); q.frustumCulled = false; q.position.set((v * 2 + 1) * half, 0, 0); q.rotation.y = -v / 8 * TAU; this.scene.add(q); }
    const old = r.getRenderTarget(), ac = r.autoClear, cc = r.getClearColor(new THREE.Color()), ca = r.getClearAlpha(), am = r.shadowMap.autoUpdate; r.shadowMap.autoUpdate = false; r.setClearColor(0, 0); r.autoClear = true; r.setRenderTarget(this.row); r.render(this.scene, C); r.autoClear = false; const p = this.px; this.sheet.viewport.set((s % 2) * 8 * p, Math.floor(s / 2) * p, 8 * p, p); this.sheet.scissor.copy(this.sheet.viewport); this.sheet.scissorTest = true; r.setRenderTarget(this.sheet); r.render(this.cs, C); r.setRenderTarget(old); r.autoClear = ac; r.setClearColor(cc, ca); r.shadowMap.autoUpdate = am; this.scene.clear(); return true;
  }
  add(m, M, o, V, vo, s, a, b) { const n = this.n; if (n >= this.cap) return; this.n = n + 1; const [P, S, R, L] = this.at; P.array[n * 3] = M[o + 12]; P.array[n * 3 + 1] = M[o + 13]; P.array[n * 3 + 2] = M[o + 14]; const q = n * 4; S.array[q] = m.half; S.array[q + 1] = m.tall; S.array[q + 2] = m.foot; S.array[q + 3] = m.slot; R.array[q] = Math.atan2(M[o + 8], M[o + 10]); R.array[q + 1] = s; R.array[q + 2] = V[vo]; R.array[q + 3] = V[vo + 1]; L.array[n * 2] = a; L.array[n * 2 + 1] = b; }
  flush() { for (const a of this.at) { a.clearUpdateRanges(); a.addUpdateRange(0, this.n * a.itemSize); a.needsUpdate = true; } this.geo.instanceCount = this.n; this.mesh.visible = this.n > 0; }
  dispose() { this.row.dispose(); this.sheet.dispose(); this.bakeMat.dispose(); this.copy.dispose(); this.mat.dispose(); this.geo.dispose(); this.tri.geometry.dispose(); }
}
