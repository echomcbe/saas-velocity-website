// Little pictures of the parts for the build book, painted once with the real model and kept.
import * as THREE from 'three';
import { Draw, Plan, compose } from './compose.js';
import { ghostMesh } from './view.js';

const N = 144, v = new THREE.Vector3();
export class Thumbs {
  constructor(B) { this.B = B; this.g = B.g; this.done = new Map(); this.queue = []; this.wait = new Map(); }
  start() {
    this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(24, 1, .1, 200); this.rt = new THREE.WebGLRenderTarget(N, N, { samples: 4 }); this.px = new Uint8Array(N * N * 4); this.cv = document.createElement('canvas'); this.cv.width = this.cv.height = N; this.cx = this.cv.getContext('2d', { willReadFrequently: true });
    this.mat = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: 'attribute vec4 aCol; varying vec3 n,w,c; void main(){ c=aCol.rgb; n=normalize(mat3(modelMatrix)*normal); vec4 p=modelMatrix*vec4(position,1.); w=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }', fragmentShader: 'varying vec3 n,w,c; void main(){ vec3 V=normalize(cameraPosition-w),N=normalize(n); if(dot(N,V)<0.) N=-N; float l=.5+.62*max(dot(N,normalize(vec3(.35,.8,.5))),0.); float r=pow(1.-max(dot(N,V),0.),3.); vec3 k=c*l*mix(vec3(.86,.88,1.04),vec3(1.05,1.,.92),smoothstep(.5,1.1,l)); gl_FragColor=vec4(min(k*1.08+r*.12,1.),1.); }' });
  }
  /** Calls back with a picture (data URL), at once when it is ready. */
  ask(id, style, pal, v2, then) { const k = `${id}|${style}|${pal}|${v2 || ''}`, d = this.done.get(k); if (d) { then(d); return; } const w = this.wait.get(k); if (w) { w.push(then); return; } this.wait.set(k, [then]); this.queue.push([k, id, style, pal, v2]); }
  forget() { for (const [k] of this.queue) this.wait.delete(k); this.queue.length = 0; }
  parts(id, s, c, vv) { const t = { p: id, s, c, x: 0, y: 0, z: 0, r: 0 }; if (id.startsWith('plan:')) return this.B.plans[id.slice(5)].parts.filter((p) => p.y > 1.4 || !p.t || /tree|mill|tower|fence|palisade|hedge/.test(p.p)); if (id === 'roof') return [0, 1, 2].flatMap((i) => [0, 1].map((j) => ({ ...t, id: i * 2 + j + 1, x: i * 3, z: j * 3, v: vv || 'gable' }))); if (id === 'chimney' || id === 'dormer') return [...this.parts('roof', s, c, 'gable'), { ...t, id: 40, x: 3, z: id === 'dormer' ? 3 : 1.5, r: 0 }]; const o = { ...t, id: 1 }; if (vv !== undefined) o.v = vv; if (id === 'steps') o.v = 1.2; if (id === 'foundation') o.g = [.6, .6, .6, .6]; if (/field|planter|trellis/.test(id)) o.d = { c: id === 'trellis' ? 'black_grapes' : id === 'planter' ? 'rose_petals' : 'copper_corn', g: 4 }; return [o]; }
  update() { // one picture per frame at most
    const q = this.queue.shift(); if (!q) return; if (!this.scene) this.start(); const [k, id, s, c, vv] = q, fs = this.wait.get(k) || []; this.wait.delete(k); let url = '';
    try {
      const m = ghostMesh(compose(this.parts(id, s, c, vv), { builder: new Draw(id.startsWith('plan:') ? 0 : 1, {}) }), { ghost: this.mat }); this.scene.add(m); m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox, R = this.g.renderer, C = this.cam, wall = b.max.z - b.min.z < .9; b.getCenter(v); const dir = wall ? [.42, .22, 1] : [.75, id.startsWith('plan:') ? .62 : .72, 1], L = Math.hypot(...dir), d = [dir[0] / L, dir[1] / L, dir[2] / L]; C.up.set(0, 1, 0); C.position.set(v.x + d[0], v.y + d[1], v.z + d[2]); C.lookAt(v); C.updateMatrixWorld(true); const inv = C.matrixWorldInverse, P = m.geometry.attributes.position, st = Math.max(1, Math.floor(P.count / 900)); let far = 0; const t = Math.tan(C.fov * Math.PI / 360), a = new THREE.Vector3(); C.position.copy(v); C.updateMatrixWorld(true); for (let i = 0; i < P.count; i += st) { a.fromBufferAttribute(P, i).applyMatrix4(inv); far = Math.max(far, Math.max(Math.abs(a.x), Math.abs(a.y)) / t * 1.08 + a.z); } C.position.set(v.x + d[0] * far, v.y + d[1] * far, v.z + d[2] * far); C.far = far * 4; C.near = far * .05; C.updateProjectionMatrix(); C.updateMatrixWorld(true);
      const old = R.getRenderTarget(), ac = R.autoClear, col = new THREE.Color(), al = R.getClearAlpha(); R.getClearColor(col); R.setRenderTarget(this.rt); R.setClearColor(0, 0); R.autoClear = true; R.clear(); R.render(this.scene, C); R.readRenderTargetPixels(this.rt, 0, 0, N, N, this.px); R.setRenderTarget(old); R.setClearColor(col, al); R.autoClear = ac; this.scene.remove(m); m.geometry.dispose(); const D = this.cx.createImageData(N, N); for (let y = 0; y < N; y++) D.data.set(this.px.subarray((N - 1 - y) * N * 4, (N - y) * N * 4), y * N * 4); this.cx.putImageData(D, 0, 0); url = this.cv.toDataURL();
    } catch (e) { console.warn('picture of ' + id + ': ' + e.message); }
    if (url) this.done.set(k, url); if (this.done.size > 520) this.done.delete(this.done.keys().next().value); for (const f of fs) f(url);
  }
  dispose() { this.rt?.dispose(); this.mat?.dispose(); this.queue.length = 0; this.wait.clear(); }
}
