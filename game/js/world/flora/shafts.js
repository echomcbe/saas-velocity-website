// Lanes of light in the deep wood: where the crowns leave a gap, the sun falls on a bed of flowers in two or three slanting beams; at night the moon does it, blue and faint.
// They stand on the same beds that place.js plants, so the light always shows something. One draw for all of them.
import * as THREE from 'three';
import { rng, clamp, smooth, damp, TAU } from '../../util.js';
import { newSpot } from './site.js';
import { h32 } from './place.js';
import { U } from './material.js';

const CAP = 60, CLEAR = { clear: 1, mist: 1.15, cloudy: 0.5, windy: 0.8 }, SHARE = { elderwood: 0.55, mirefen: 0.3, hollowdeep: 0.35 };
const mem = new Map(), O = newSpot();
/** The lane that falls on one bed, or null: { x, z, y, R, beams: [dx, dz, width, length, strength, seed] }. The grass asks too: it is brighter there. */
export function lane(site, b) {
  const k = b.i * 65536 + b.j; let L = mem.get(k); if (L !== undefined) return L; if (mem.size > 4000) mem.clear(); L = null; site.at(b.x, b.z, O); const r = rng(h32(b.i, b.j, 64)), go = r();
  if (O.forest > 0.4 && go < (SHARE[O.reg] || 0) && b.q[0] !== 'bare' && O.road > 2) { const n = 2 + Math.floor(r() * 2.2), beams = []; for (let i = 0; i < n; i++) { const a = r() * TAU, q = i ? 0.5 + 1.6 * r() : 0; beams.push([Math.sin(a) * q, Math.cos(a) * q, (i ? 0.35 : 0.8) + 0.55 * r(), 15 + 8 * r(), i ? 0.5 + 0.4 * r() : 1, r()]); } L = { x: b.x, z: b.z, y: O.y, R: 2.6 + 1.2 * r(), beams }; }
  mem.set(k, L); return L;
}
export class Shafts {
  constructor(f, q) {
    this.f = f; this.R = q.name === 'low' ? 52 : 74; this.max = q.name === 'low' ? 24 : CAP; this.k = 0; this.n = 0; this.at = new THREE.Vector3(0, -999, 0); this.list = [];
    const g = (this.g = new THREE.InstancedBufferGeometry()); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); this.A = new THREE.InstancedBufferAttribute(new Float32Array(CAP * 4), 4); this.B = new THREE.InstancedBufferAttribute(new Float32Array(CAP * 3), 3); for (const a of [this.A, this.B]) a.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iP', this.A); g.setAttribute('iQ', this.B); g.instanceCount = 0;
    this.col = { value: new THREE.Color() }; this.dir = { value: new THREE.Vector3(0.4, 0.8, 0.2) }; this.day = new THREE.Color('#ffe7a0'); this.low = new THREE.Color('#ffb468'); this.moon = new THREE.Color('#8fb4ff');
    this.m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uT: U.uT, uCol: this.col, uDir: this.dir, uR: { value: this.R } },
      vertexShader: 'uniform vec3 uDir; uniform float uR; attribute vec4 iP; attribute vec3 iQ; varying vec3 q; varying float a; void main(){ vec3 e=cameraPosition-iP.xyz,s=normalize(cross(uDir,e)); float y=position.y,d=length(e.xz); vec3 p=iP.xyz+uDir*(iQ.x*y-.25)+s*position.x*iP.w*(1.-.3*y); q=vec3(position.xy,iQ.z); vec4 v=viewMatrix*vec4(p,1.); a=iQ.y*(1.-smoothstep(uR*.62,uR,d))*smoothstep(1.2,5.,-v.z)*(.55+.45*clamp(1.-abs(dot(normalize(e),uDir)),0.,1.)); gl_Position=projectionMatrix*v; }',
      fragmentShader: 'uniform vec3 uCol; uniform float uT; varying vec3 q; varying float a; void main(){ float x=abs(q.x),k=1.-x; k=k*k*(3.-2.*k); float w=q.x*4.+q.z*31.,s=.72+.28*sin(w+sin(uT*.21+q.z*9.))*sin(w*2.3-uT*.13); float y=smoothstep(0.,.05,q.y)*pow(1.-q.y,1.15); vec3 c=uCol*(a*k*s*y); if(c.g+c.b<.004) discard; gl_FragColor=vec4(c,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}' }); this.m.name = 'plant light';
    this.mesh = new THREE.Mesh(g, this.m); this.mesh.name = 'lanes of light'; this.mesh.frustumCulled = false; this.mesh.matrixAutoUpdate = false; this.mesh.renderOrder = 4; this.mesh.visible = false; f.group.add(this.mesh);
  }
  fill(e, layer) {
    this.at.copy(e); const P = this.f.place, S = 16, R = this.R; let n = 0; if (layer === 'g') { const L = this.list; L.length = 0; for (let j = Math.floor((e.z - R) / S); j <= Math.floor((e.z + R) / S); j++) for (let i = Math.floor((e.x - R) / S); i <= Math.floor((e.x + R) / S); i++) { const b = P.bed('g', i, j), l = b && lane(this.f.site, b); if (l) { l.d = Math.hypot(l.x - e.x, l.z - e.z); if (l.d < R) L.push(l); } } L.sort((a, b) => a.d - b.d); for (const l of L) for (const q of l.beams) if (n < this.max) { this.A.setXYZW(n, l.x + q[0], l.y, l.z + q[1], q[2]); this.B.setXYZ(n++, q[3], q[4], q[5]); } }
    this.n = n; this.g.instanceCount = n; this.A.needsUpdate = this.B.needsUpdate = true;
  }
  update(dt, e, layer) {
    if (layer !== this.layer || Math.abs(e.x - this.at.x) + Math.abs(e.z - this.at.z) > 6) { this.layer = layer; this.fill(e, layer); } this.mesh.visible = this.n > 0; if (!this.n) return;
    const s = U.uSunAt.value, N = U.uNight.value, w = this.f.world.weather, up = clamp(s.y), D = this.dir.value; this.k = damp(this.k, w === undefined ? 1 : CLEAR[w] ?? 0.12, 0.8, dt); D.copy(N > 0.5 ? U.uMoonAt.value : s); D.y = Math.max(D.y, 0.62); D.normalize();
    const day = (1 - N) * smooth(0.03, 0.2, up); this.col.value.copy(this.low).lerp(this.day, smooth(0.15, 0.5, up)).multiplyScalar(day * 0.42 * this.k); this.col.value.r += this.moon.r * 0.1 * N * this.k; this.col.value.g += this.moon.g * 0.1 * N * this.k; this.col.value.b += this.moon.b * 0.1 * N * this.k;
  }
  dispose() { this.f.group.remove(this.mesh); this.g.dispose(); this.m.dispose(); mem.clear(); }
}
