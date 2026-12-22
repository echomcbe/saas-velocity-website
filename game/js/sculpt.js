// Sculpts creatures: soft bodies are blended capsules turned into a mesh, then skinned to a skeleton.
import * as THREE from 'three';

const cap = (b, a, c, ra, rb = ra) => ({ b, a, c, ra, rb });
const ell = (b, a, r) => ({ b, a, r });
function dPrim(p, x, y, z) {
  if (p.r) {
    const X = x - p.a[0], Y = y - p.a[1], Z = z - p.a[2], k0 = Math.hypot(X / p.r[0], Y / p.r[1], Z / p.r[2]), k1 = Math.hypot(X / (p.r[0] * p.r[0]), Y / (p.r[1] * p.r[1]), Z / (p.r[2] * p.r[2]));
    return k1 < 1e-6 ? -Math.min(...p.r) : k0 * (k0 - 1) / k1;
  }
  const ax = x - p.a[0], ay = y - p.a[1], az = z - p.a[2], bx = p.c[0] - p.a[0], by = p.c[1] - p.a[1], bz = p.c[2] - p.a[2];
  let t = (ax * bx + ay * by + az * bz) / (bx * bx + by * by + bz * bz || 1); t = t < 0 ? 0 : t > 1 ? 1 : t;
  return Math.hypot(ax - bx * t, ay - by * t, az - bz * t) - (p.ra + (p.rb - p.ra) * t);
}
function field(ps, k, x, y, z) {
  let d = 1e9;
  for (let i = 0; i < ps.length; i++) { const e = dPrim(ps[i], x, y, z); if (e > d + k) continue; if (d > e + k) { d = e; continue; } const h = Math.max(k - Math.abs(d - e), 0) / k; d = Math.min(d, e) - h * h * k * 0.25; }
  return d;
}
function surfaceNets(ps, k, res) {
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  for (const p of ps) for (let i = 0; i < 3; i++) {
    const r = p.r ? p.r[i] : Math.max(p.ra, p.rb); lo[i] = Math.min(lo[i], p.a[i] - r, p.c ? p.c[i] - r : 1e9); hi[i] = Math.max(hi[i], p.a[i] + r, p.c ? p.c[i] + r : -1e9);
  }
  const s = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / res, n = [0, 1, 2].map((i) => Math.ceil((hi[i] - lo[i]) / s) + 5); for (let i = 0; i < 3; i++) lo[i] -= 2 * s;
  const [nx, ny, nz] = n, v = new Float32Array(nx * ny * nz), id = new Int32Array(nx * ny * nz).fill(-1), at = (i, j, l) => (l * ny + j) * nx + i;
  for (let l = 0; l < nz; l++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) v[at(i, j, l)] = field(ps, k, lo[0] + i * s, lo[1] + j * s, lo[2] + l * s);
  const pos = [], idx = [], C = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1]], E = [[0, 1], [0, 2], [0, 4], [1, 3], [1, 5], [2, 3], [2, 6], [3, 7], [4, 5], [4, 6], [5, 7], [6, 7]];
  for (let l = 0; l < nz - 1; l++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    let m = 0; const c = C.map((q, w) => { const e = v[at(i + q[0], j + q[1], l + q[2])]; if (e < 0) m |= 1 << w; return e; }); if (m === 0 || m === 255) continue;
    let x = 0, y = 0, z = 0, t = 0;
    for (const [a, b] of E) if (((m >> a) & 1) !== ((m >> b) & 1)) { const f = c[a] / (c[a] - c[b]), A = C[a], B = C[b]; x += A[0] + (B[0] - A[0]) * f; y += A[1] + (B[1] - A[1]) * f; z += A[2] + (B[2] - A[2]) * f; t++; }
    id[at(i, j, l)] = pos.length / 3; pos.push(lo[0] + (i + x / t) * s, lo[1] + (j + y / t) * s, lo[2] + (l + z / t) * s);
  }
  const quad = (a, b, c, d, f) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; if (f) idx.push(a, b, c, a, c, d); else idx.push(a, c, b, a, d, c); };
  for (let l = 1; l < nz - 1; l++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const a = v[at(i, j, l)] < 0;
    if (a !== v[at(i + 1, j, l)] < 0) quad(id[at(i, j - 1, l - 1)], id[at(i, j, l - 1)], id[at(i, j, l)], id[at(i, j - 1, l)], a);
    if (a !== v[at(i, j + 1, l)] < 0) quad(id[at(i - 1, j, l - 1)], id[at(i - 1, j, l)], id[at(i, j, l)], id[at(i, j, l - 1)], a);
    if (a !== v[at(i, j, l + 1)] < 0) quad(id[at(i - 1, j - 1, l)], id[at(i, j - 1, l)], id[at(i, j, l)], id[at(i - 1, j, l)], a);
  }
  return { pos, idx, s };
}

/** Collects bones, soft parts and hard parts, then builds one skinned geometry. */
export class Sculpt {
  constructor() { this.bones = []; this.map = {}; this.soft = {}; this.P = []; this.N = []; this.I = []; this.W = []; this.S = []; this.X = []; }
  bone(n, parent, at) { this.map[n] = this.bones.length; this.bones.push({ n, parent, at }); return n; }
  add(slot, ...prims) { (this.soft[slot] ||= []).push(...prims); }
  _v(p, n, b, slot) { const i = this.P.length / 3; this.P.push(...p); this.N.push(...n); this.X.push(this.map[b], 0, 0, 0); this.W.push(1, 0, 0, 0); this.S.push(slot); return i; }
  /** Triangles with a bone per vertex; used for wings and fins. */
  sheet(slot, verts, tris) {
    const n = verts.map(() => new THREE.Vector3()), V = verts.map((q) => new THREE.Vector3(...q[0])), a = new THREE.Vector3(), b = new THREE.Vector3();
    for (const [i, j, k] of tris) { a.subVectors(V[j], V[i]); b.subVectors(V[k], V[i]); a.cross(b); n[i].add(a); n[j].add(a); n[k].add(a); }
    const o = verts.map((q, i) => { n[i].normalize(); return this._v(q[0], n[i].toArray(), q[1], slot); }); for (const t of tris) this.I.push(o[t[0]], o[t[1]], o[t[2]]);
  }
  /** Tapered tube through points: horns, claws, antlers, spines, whiskers. */
  horn(slot, b, pts, r0, r1 = 0.004, seg = 6, flat = 1) {
    const V = pts.map((p) => new THREE.Vector3(...p)), up = new THREE.Vector3(), T = new THREE.Vector3(), A = new THREE.Vector3(), Bn = new THREE.Vector3(), rings = [];
    for (let i = 0; i < V.length; i++) {
      T.subVectors(V[Math.min(i + 1, V.length - 1)], V[Math.max(i - 1, 0)]).normalize(); up.set(Math.abs(T.x) > 0.8 ? 0 : 1, Math.abs(T.x) > 0.8 ? 1 : 0, 0); A.crossVectors(T, up).normalize(); Bn.crossVectors(T, A);
      const r = r0 + (r1 - r0) * i / (V.length - 1), ring = [];
      for (let j = 0; j < seg; j++) { const t = j / seg * 6.2832, c = Math.cos(t), s = Math.sin(t) * flat, n = [A.x * s + Bn.x * c, A.y * s + Bn.y * c, A.z * s + Bn.z * c]; ring.push(this._v([V[i].x + n[0] * r, V[i].y + n[1] * r, V[i].z + n[2] * r], n, Array.isArray(b) ? b[i] : b, slot)); }
      rings.push(ring);
    }
    for (let i = 0; i < rings.length - 1; i++) for (let j = 0; j < seg; j++) { const k = (j + 1) % seg; this.I.push(rings[i][j], rings[i + 1][j], rings[i][k], rings[i][k], rings[i + 1][j], rings[i + 1][k]); }
  }
  geo(slot, b, g, m) {
    if (m) g = g.clone().applyMatrix4(m); g = g.index ? g.toNonIndexed() : g; if (slot === 1 || slot === 2) g.computeVertexNormals(); const p = g.attributes.position, n = g.attributes.normal;
    for (let i = 0; i < p.count; i += 3) { const t = [0, 1, 2].map((k) => this._v([p.getX(i + k), p.getY(i + k), p.getZ(i + k)], [n.getX(i + k), n.getY(i + k), n.getZ(i + k)], b, slot)); this.I.push(...t); }
  }
  /** Faceted crystal or rock shard from base point along a direction. */
  shard(slot, b, at, dir, len, w, seg = 5) {
    const d = new THREE.Vector3(...dir).normalize(), g = new THREE.CylinderGeometry(w * 0.72, w, len * 0.62, seg, 1), t = new THREE.ConeGeometry(w * 0.72, len * 0.38, seg, 1); g.translate(0, len * 0.31, 0); t.translate(0, len * 0.81, 0);
    const m = new THREE.Matrix4().compose(new THREE.Vector3(...at), new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d), new THREE.Vector3(1, 1, 1)); this.geo(slot, b, g, m); this.geo(slot, b, t, m);
  }
  ball(slot, b, at, r, sx = 1, sy = 1, sz = 1) { this.geo(slot, b, new THREE.SphereGeometry(r, 12, 9), new THREE.Matrix4().makeScale(sx, sy, sz).setPosition(...at)); }
  build(k = 0.12, res = 58) {
    for (const slot in this.soft) {
      const ps = this.soft[slot], q = surfaceNets(ps, k, this.res?.[slot] || res), base = this.P.length / 3, by = {}; ps.forEach((p) => (by[p.b] ||= []).push(p)); const names = Object.keys(by), e = q.s * 0.7;
      for (let i = 0; i < q.pos.length; i += 3) {
        const x = q.pos[i], y = q.pos[i + 1], z = q.pos[i + 2]; let nx = field(ps, k, x + e, y, z) - field(ps, k, x - e, y, z), ny = field(ps, k, x, y + e, z) - field(ps, k, x, y - e, z), nz = field(ps, k, x, y, z + e) - field(ps, k, x, y, z - e); const l = Math.hypot(nx, ny, nz) || 1;
        this.P.push(x, y, z); this.N.push(nx / l, ny / l, nz / l); this.S.push(+slot);
        const w = names.map((n) => { let d = 1e9; for (const p of by[n]) d = Math.min(d, dPrim(p, x, y, z)); return [this.map[n], 1 / Math.pow(Math.max(d, 0) + 0.035, 3)]; }).sort((a, b) => b[1] - a[1]).slice(0, 4); while (w.length < 4) w.push([0, 0]);
        const t = w.reduce((a, b) => a + b[1], 0); this.X.push(...w.map((a) => a[0])); this.W.push(...w.map((a) => a[1] / t));
      }
      for (const i of q.idx) this.I.push(base + i);
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.N, 3)); g.setAttribute('aSlot', new THREE.Float32BufferAttribute(this.S, 1));
    g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(this.X, 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(this.W, 4)); g.setIndex(this.I); g.computeBoundingSphere(); g.boundingSphere.radius *= 1.6;
    return { geo: g, bones: this.bones };
  }
}
export { cap, ell };
