// Loose tufts. Artists hang fur and feathers on the nearest bone; now and then a tuft of the back ends up on the wing and floats off when the wing lifts.
// Once per model file: a small separate piece that touches the body, hangs on a limb, and has nothing of that limb near it, is given to the skin it touches.
import { Vector3 } from 'three';

const LIMB = /[a-z\d][LR]$/, v = new Vector3();
/** meshes: the skinned meshes of one loaded file. Changes their skin weights in place and returns how many pieces moved. */
export function reseat(meshes) {
  const bones = meshes[0].skeleton.bones, root = bones.map((b) => { let k = b; while (k.parent?.isBone && LIMB.test(k.name) && LIMB.test(k.parent.name) && k.parent.name.slice(-1) === k.name.slice(-1)) k = k.parent; return LIMB.test(k.name) ? bones.indexOf(k) : -1; });
  let n = 0; for (const m of meshes) n += m.geometry.attributes.position.count; const P = new Float32Array(n * 3), B = new Uint8Array(n), M = new Uint8Array(n), up = new Int32Array(n), find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }; let at = 0; const start = []; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  meshes.forEach((m, mi) => { start.push(at); const g = m.geometry.attributes, sk = m.skeleton; if (sk.bones.length !== bones.length) throw new Error('two skeletons'); for (let i = 0; i < g.position.count; i++) { let k = 0; for (let c = 1; c < 4; c++) if (g.skinWeight.getComponent(i, c) > g.skinWeight.getComponent(i, k)) k = c; const b = g.skinIndex.getComponent(i, k), q = at + i; v.fromBufferAttribute(g.position, i).applyMatrix4(sk.boneInverses[b]).add(place(sk.bones[b])); P[q * 3] = v.x; P[q * 3 + 1] = v.y; P[q * 3 + 2] = v.z; B[q] = b; M[q] = mi; up[q] = q; for (let c = 0; c < 3; c++) { const x = P[q * 3 + c]; if (x < lo[c]) lo[c] = x; if (x > hi[c]) hi[c] = x; } } at += g.position.count; });
  const H = Math.max(hi[1] - lo[1], 0.6 * (hi[2] - lo[2])), fine = 2e-4 * H, same = new Map(); for (let i = 0; i < n; i++) { const key = (Math.round(P[i * 3] / fine) * 73856093) ^ (Math.round(P[i * 3 + 1] / fine) * 19349663) ^ (Math.round(P[i * 3 + 2] / fine) * 83492791), o = same.get(key); if (o === undefined) same.set(key, i); else if (Math.abs(P[i * 3] - P[o * 3]) + Math.abs(P[i * 3 + 1] - P[o * 3 + 1]) + Math.abs(P[i * 3 + 2] - P[o * 3 + 2]) < 3 * fine) up[find(i)] = find(o); }
  meshes.forEach((m, mi) => { const ix = m.geometry.index, s = start[mi]; for (let t = 0; t < ix.count; t += 3) { const a = find(s + ix.getX(t)); up[find(s + ix.getX(t + 1))] = a; up[find(s + ix.getX(t + 2))] = a; } });
  const groups = new Map(); for (let i = 0; i < n; i++) { const r = find(i); let g = groups.get(r); if (!g) groups.set(r, (g = [])); g.push(i); } const small = [...groups.values()].filter((g) => g.length < 0.02 * n && root[B[g[0]]] >= 0 && g.every((i) => root[B[i]] === root[B[g[0]]])); if (!small.length) return 0;
  const cell = 0.03 * H, grid = new Map(), K = (x, y, z) => x * 262144 + y * 512 + z, c3 = (i, c) => Math.floor((P[i * 3 + c] - lo[c]) / cell) + 1; for (let i = 0; i < n; i++) { const k = K(c3(i, 0), c3(i, 1), c3(i, 2)); let g = grid.get(k); if (!g) grid.set(k, (g = [])); g.push(i); }
  let moved = 0; for (const g of small) {
    const id = find(g[0]), limb = root[B[g[0]]]; let bd = 1e9, best = -1, own = 1e9; const step = Math.max(1, Math.floor(g.length / 10));
    for (let j = 0; j < g.length; j += step) { const i = g[j], x = c3(i, 0), y = c3(i, 1), z = c3(i, 2); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (let c = -1; c < 2; c++) { const l = grid.get(K(x + a, y + b, z + c)); if (l) for (const o of l) { if (find(o) === id) continue; const d = Math.hypot(P[i * 3] - P[o * 3], P[i * 3 + 1] - P[o * 3 + 1], P[i * 3 + 2] - P[o * 3 + 2]); if (root[B[o]] === limb) { if (d < own) own = d; } else if (root[B[o]] < 0 && d < bd) { bd = d; best = o; } } } }
    if (best < 0 || bd > 0.02 * H || (own < 1e9 && (own < 0.012 * H || bd > 0.6 * own))) continue; // it sits among its own kind, or touches nothing
    const from = meshes[M[best]].geometry.attributes, fi = best - start[M[best]]; for (const i of g) { const to = meshes[M[i]].geometry.attributes, k = i - start[M[i]]; for (let c = 0; c < 4; c++) { to.skinIndex.setComponent(k, c, from.skinIndex.getComponent(fi, c)); to.skinWeight.setComponent(k, c, from.skinWeight.getComponent(fi, c)); } } moved++;
  }
  return moved;
}
const home = new WeakMap();
function place(b) { let p = home.get(b); if (!p) { p = b.position.clone(); if (b.parent?.isBone) p.add(place(b.parent)); home.set(b, p); } return p; }
