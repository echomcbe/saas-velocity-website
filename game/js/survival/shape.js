// Builds the small things of outdoor life out of simple bodies with painted corners: one geometry, one shared material.
//   new Shape().add(geometry, {at, rot, scale, color, color2, ao, jit}).done() -> BufferGeometry with colours
import * as THREE from 'three';
import { noise, rng } from '../util.js';

const M = new THREE.Matrix4(), E = new THREE.Euler(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), S = new THREE.Vector3(), N3 = new THREE.Matrix3(), V = new THREE.Vector3(), A = new THREE.Color(), B = new THREE.Color(), C = new THREE.Color();

export class Shape {
  constructor(seed = 1) { this.p = []; this.n = []; this.c = []; this.i = []; this.r = rng(seed); }
  /** color at the bottom, color2 at the top (default: the same). ao darkens the foot, jit = colour noise, bump = uneven surface. */
  add(geo, o = {}) {
    const at = o.at || [0, 0, 0], rot = o.rot || [0, 0, 0], sc = o.scale ?? 1; E.set(rot[0], rot[1], rot[2]); M.compose(P.set(...at), Q.setFromEuler(E), Array.isArray(sc) ? S.set(...sc) : S.set(sc, sc, sc)); N3.getNormalMatrix(M);
    const p = geo.attributes.position, n = geo.attributes.normal, base = this.p.length / 3; A.set(o.color || '#ccc'); B.set(o.color2 || o.color || '#ccc'); geo.computeBoundingBox(); const y0 = geo.boundingBox.min.y, y1 = Math.max(1e-5, geo.boundingBox.max.y - y0), ao = o.ao ?? 0.25, jit = o.jit ?? 0.08, bump = o.bump || 0, seed = this.r() * 50;
    for (let i = 0; i < p.count; i++) {
      V.fromBufferAttribute(p, i); const t = (V.y - y0) / y1, k = noise(V.x * 7 / (o.grain || 1) + seed, (V.y + V.z * 1.7) * 7 / (o.grain || 1)); if (bump) { const b = 1 + bump * noise(V.x * 3 / y1 + seed, V.z * 3 / y1 + V.y * 2.3 / y1); V.multiplyScalar(b); }
      V.applyMatrix4(M); this.p.push(V.x, V.y, V.z); if (n) V.fromBufferAttribute(n, i).applyMatrix3(N3).normalize(); else V.set(0, 1, 0); this.n.push(V.x, V.y, V.z);
      C.copy(A).lerp(B, o.edge ? Math.min(1, Math.max(0, (t - o.edge) / (1 - o.edge))) : t).multiplyScalar((1 - ao * (1 - t) * (1 - t)) * (1 + jit * k)); this.c.push(C.r, C.g, C.b);
    }
    if (geo.index) for (let i = 0; i < geo.index.count; i++) this.i.push(geo.index.getX(i) + base); else for (let i = 0; i < p.count; i++) this.i.push(i + base); if (!o.keep) geo.dispose(); return this;
  }
  tube(pts, r, o = {}) { const c = new THREE.CatmullRomCurve3(pts.map((q) => new THREE.Vector3(...q))), n = o.n || Math.max(4, pts.length * 3), g = new THREE.TubeGeometry(c, n, 1, o.sides || 6, false), p = g.attributes.position, k = (o.sides || 6) + 1, v = new THREE.Vector3(); for (let i = 0; i <= n; i++) { const t = i / n, rad = typeof r === 'function' ? r(t) : Array.isArray(r) ? r[0] + (r[1] - r[0]) * t : r; c.getPointAt(t, v); for (let j = 0; j < k; j++) { const q = i * k + j; p.setXYZ(q, v.x + (p.getX(q) - v.x) * rad, v.y + (p.getY(q) - v.y) * rad, v.z + (p.getZ(q) - v.z) * rad); } } return this.add(g, o); }
  ball(r, o = {}) { return this.add(new THREE.SphereGeometry(r, o.seg || 10, o.rows || 7), o); }
  rock(r, o = {}) { const g = new THREE.IcosahedronGeometry(r, o.det ?? 1); const p = g.attributes.position, m = new Map(), R = this.r; for (let i = 0; i < p.count; i++) { V.fromBufferAttribute(p, i); const k = V.toArray().map((x) => x.toFixed(3)).join(); if (!m.has(k)) m.set(k, 1 + (R() - 0.5) * (o.rough ?? 0.35)); V.multiplyScalar(m.get(k)); p.setXYZ(i, V.x, V.y, V.z); } g.computeVertexNormals(); return this.add(g, o); }
  cone(r0, r1, h, o = {}) { return this.add(new THREE.CylinderGeometry(r1, r0, h, o.seg || 9, o.rows || 1, !!o.open).translate(0, h / 2, 0), o); }
  box(w, h, d, o = {}) { return this.add(new THREE.BoxGeometry(w, h, d), o); }
  lathe(pts, o = {}) { return this.add(new THREE.LatheGeometry(pts.map((q) => new THREE.Vector2(q[0], q[1])), o.seg || 12), o); }
  ring(r, t, o = {}) { return this.add(new THREE.TorusGeometry(r, t, o.sides || 6, o.seg || 18).rotateX(Math.PI / 2), o); }
  /** A bent leaf: length l, width w, drooping by sag, seen from both sides (drawn twice). */
  leaf(l, w, o = {}) {
    const n = o.n || 4, p = [], idx = [], sag = o.sag ?? 0.3, up = o.up ?? 0.5; for (let i = 0; i <= n; i++) { const t = i / n, ww = w * Math.pow(Math.sin(Math.PI * (o.blunt ? 0.15 + t * 0.8 : 0.08 + t * 0.92)), 0.8) * 0.5, y = up * l * t - sag * l * t * t; p.push(-ww, y + ww * 0.35, t * l, 0, y, t * l, ww, y + ww * 0.35, t * l); }
    for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) { const a = i * 3 + j; idx.push(a, a + 3, a + 1, a + 1, a + 3, a + 4); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(idx); g.computeVertexNormals(); const m = g.attributes.normal; for (let i = 0; i < m.count; i++) { V.fromBufferAttribute(m, i); V.y = Math.abs(V.y) + 0.5; V.normalize(); m.setXYZ(i, V.x, V.y, V.z); } return this.add(g, { ao: 0.45, ...o });
  }
  done() { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setIndex(this.i); g.computeBoundingSphere(); return g; }
}

export const MAT = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.86, metalness: 0, side: THREE.DoubleSide });
export const SHINY = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.05, side: THREE.DoubleSide });
export const GLOW = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, emissive: 0xffffff, emissiveIntensity: 0.5, side: THREE.DoubleSide });
GLOW.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance *= vColor.rgb;'); };
export const mesh = (geo, mat = MAT, shadow = true) => { const m = new THREE.Mesh(geo, mat); m.castShadow = shadow; m.receiveShadow = true; return m; };
