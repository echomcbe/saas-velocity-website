// The twelve feathers of Twelvane as things of their own: each one is cut out of the real model, so the feather that leaves the wing is the one that flies at you.
// Every feather is laid along x (root at -0.5, tip at +0.5), y across, z out of its flat side, 1 long. Textures belong to the model's file; geometry and materials belong to whoever calls this.
import * as THREE from 'three';

const P = new THREE.Vector3(), N = new THREE.Vector3(), M = new THREE.Matrix4();

/** The direction in which a cloud of points is longest: power iteration on its covariance. */
function longest(c, seed) { const v = seed.clone(); for (let k = 0; k < 40; k++) { const x = c[0] * v.x + c[1] * v.y + c[2] * v.z, y = c[1] * v.x + c[3] * v.y + c[4] * v.z, z = c[2] * v.x + c[4] * v.y + c[5] * v.z; v.set(x, y, z); if (v.lengthSq() < 1e-20) return seed.clone(); v.normalize(); } return v; }

/** info = view.info of the near model. Returns twelve {geo, mat, long, mid, turn} or null. long: its real length in the model's own units, mid: its middle and turn: its axes, both in the space of its bone.
 *  A generator: every next() does a small slice of the work, so no frame waits for it. */
export function* feathers(info, n = 12) {
  const skin = info?.meshes?.find((m) => m.isSkinnedMesh && !m.userData.eye && m.material?.map && m.geometry.index); if (!skin || info.far) return null;
  const g = skin.geometry, pos = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, ix = g.index, B = skin.skeleton.bones, own = new Int8Array(B.length).fill(-1); if (!nor || !uv || !si || !sw) return null;
  B.forEach((b, j) => { const f = /^(?:part|tip)(\d+)$/.exec(b.name); if (f && +f[1] < n) own[j] = +f[1]; }); const of = new Int8Array(pos.count).fill(-1);
  const raw = (a) => (a.isInterleavedBufferAttribute ? [a.data.array, a.data.stride, a.offset] : [a.array, a.itemSize, 0]), [wa, ws, wo] = raw(sw), [ja, js, jo] = raw(si); for (let v = 0; v < pos.count; v++) { let best = 0, w = -1; for (let k = 0; k < 4; k++) { const q = wa[v * ws + wo + k]; if (q > w) { w = q; best = ja[v * js + jo + k]; } } of[v] = own[best]; if (v % 12000 === 11999) yield null; }
  const tris = Array.from({ length: n }, () => []), ia = ix.array; for (let t = 0; t < ix.count; t += 3) { const a = ia[t], b = ia[t + 1], c = ia[t + 2], o = of[a]; if (o >= 0 && of[b] === o && of[c] === o) tris[o].push(a, b, c); }
  const out = []; for (let i = 0; i < n; i++) {
    yield null;    const T = tris[i], j = B.findIndex((b) => b.name === 'part' + i); if (T.length < 60 || j < 0) return null; M.multiplyMatrices(skin.skeleton.boneInverses[j], skin.bindMatrix); const map = new Map(), idx = []; for (const v of T) { let k = map.get(v); if (k === undefined) map.set(v, (k = map.size)); idx.push(k); }
    const c = map.size, p = new Float32Array(c * 3), q = new Float32Array(c * 3), u = new Float32Array(c * 2), mean = new THREE.Vector3(); let k = 0; for (const v of map.keys()) { P.fromBufferAttribute(pos, v).applyMatrix4(M).toArray(p, k * 3); N.fromBufferAttribute(nor, v).transformDirection(M).toArray(q, k * 3); u[k * 2] = uv.getX(v); u[k * 2 + 1] = uv.getY(v); mean.add(P); k++; } mean.divideScalar(c);
    const C = [0, 0, 0, 0, 0, 0]; for (let v = 0; v < c; v++) { const x = p[v * 3] - mean.x, y = p[v * 3 + 1] - mean.y, z = p[v * 3 + 2] - mean.z; C[0] += x * x; C[1] += x * y; C[2] += x * z; C[3] += y * y; C[4] += y * z; C[5] += z * z; }
    const X = longest(C, mean.clone().normalize()); if (X.dot(mean) < 0) X.negate(); /* from the bone outwards: that end is the tip */ const l = C[0] * X.x * X.x + C[3] * X.y * X.y + C[5] * X.z * X.z + 2 * (C[1] * X.x * X.y + C[2] * X.x * X.z + C[4] * X.y * X.z), D = [C[0] - l * X.x * X.x, C[1] - l * X.x * X.y, C[2] - l * X.x * X.z, C[3] - l * X.y * X.y, C[4] - l * X.y * X.z, C[5] - l * X.z * X.z];
    const s = Math.abs(X.y) < 0.8 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0), Y = longest(D, s.addScaledVector(X, -s.dot(X)).normalize()); Y.addScaledVector(X, -Y.dot(X)).normalize(); const Z = new THREE.Vector3().crossVectors(X, Y); if (N.copy(Z).transformDirection(M.copy(skin.skeleton.boneInverses[j]).invert()).z < 0) { Y.negate(); Z.negate(); } /* the painted side looks to the front of the creature */ let lo = 1e9, hi = -1e9, yl = 1e9, yh = -1e9;
    for (let v = 0; v < c; v++) { P.fromArray(p, v * 3); const x = P.dot(X), y = P.dot(Y); lo = Math.min(lo, x); hi = Math.max(hi, x); yl = Math.min(yl, y); yh = Math.max(yh, y); } const long = hi - lo, mx = (hi + lo) / 2, my = (yl + yh) / 2, mz = mean.dot(Z);
    for (let v = 0; v < c; v++) { P.fromArray(p, v * 3); p[v * 3] = (P.dot(X) - mx) / long; p[v * 3 + 1] = (P.dot(Y) - my) / long; p[v * 3 + 2] = (P.dot(Z) - mz) / long; N.fromArray(q, v * 3); q[v * 3] = N.dot(X); q[v * 3 + 1] = N.dot(Y); q[v * 3 + 2] = N.dot(Z); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(q, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(u, 2)); geo.setIndex(idx); geo.computeBoundingSphere();
    const O = skin.material, mat = new THREE.MeshStandardMaterial({ map: O.map, emissiveMap: O.emissiveMap, emissive: O.emissiveMap ? 0xffffff : 0x000000, roughness: 0.75, metalness: 0, side: THREE.DoubleSide });
    out.push({ geo, mat, long, wide: (yh - yl) / long, mid: new THREE.Vector3().addScaledVector(X, mx).addScaledVector(Y, my).addScaledVector(Z, mz), turn: new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)), tris: idx.length / 3 });
  }
  return out;
}
