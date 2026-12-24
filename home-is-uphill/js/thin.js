// Fewer things to draw, and the same picture.
import * as T from '../vendor/three.module.js';
import { mergeGeometries } from '../vendor/BufferGeometryUtils.js';
// Melts the still pieces of a group into one piece for each material. paint: one material for all of it, with the colours on the corners (for very small things).
export function fuse(g, paint) {
  g.updateMatrixWorld(true); const inv = g.matrixWorld.clone().invert(), sets = new Map(), gone = [];
  // userData.own: a part that moves by itself, or that is lit or hidden: it is left alone
  const go = (o, f) => { if (o !== g && o.userData.own) return; f(o); for (const c of o.children) go(c, f); };
  go(g, o => { if (!o.isMesh || o.isInstancedMesh || o.isSkinnedMesh || Array.isArray(o.material) || !o.visible) return; let q = o.geometry.clone(); if (q.index) q = q.toNonIndexed(); const M = inv.clone().multiply(o.matrixWorld); q.applyMatrix4(M);
    if (paint) { for (const k of Object.keys(q.attributes)) if (k !== 'position' && k !== 'normal') q.deleteAttribute(k); const c = o.material.color, n = q.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set([c.r, c.g, c.b], i * 3); q.setAttribute('color', new T.BufferAttribute(a, 3)); }
    if (M.determinant() < 0) for (const a of Object.values(q.attributes)) for (let i = 0; i < a.count; i += 3) for (let k = 0; k < a.itemSize; k++) { const x = a.getComponent(i, k); a.setComponent(i, k, a.getComponent(i + 2, k)); a.setComponent(i + 2, k, x); }
    const key = (paint ? '' : o.material.uuid) + '|' + o.castShadow + o.receiveShadow + '|' + Object.entries(q.attributes).map(([k, a]) => k + a.itemSize + a.array.constructor.name + a.normalized).sort().join(); if (!sets.has(key)) sets.set(key, { o, l: [] }); sets.get(key).l.push(q); gone.push(o); });
  for (const o of gone) o.removeFromParent(); for (const { o, l } of sets.values()) { const m = new T.Mesh(l.length > 1 ? mergeGeometries(l) : l[0], paint || o.material); m.castShadow = o.castShadow; m.receiveShadow = o.receiveShadow; m.frustumCulled = o.frustumCulled; g.add(m); } return g;
}
// Leaves out single things that would be smaller than a dot on the screen. Only while the picture is drawn: the rest of the game never notices.
export class Tiny {
  constructor(scene) { this.scene = scene; this.list = []; this.out = []; this.t = 0; }
  look() { const L = this.list = []; const go = o => { if (!o.visible) return; if (o.isMesh && !o.isInstancedMesh && !o.isSkinnedMesh && !o.children.length && o.geometry.attributes.position && o.material.isMaterial && !o.material.isShaderMaterial) { const g = o.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); const s = g.boundingSphere, r = s.radius + s.center.length(); if (r < 8 && r > 0) L.push({ o, r: r * o.matrixWorld.getMaxScaleOnAxis() }); } for (const c of o.children) go(c); }; go(this.scene); }
  // H: the height of the picture in dots
  before(dt, cam, H) { if ((this.t -= dt) <= 0) { this.t = 1.2; this.look(); } const p = cam.matrixWorld.elements, x = p[12], y = p[13], z = p[14], k = (H / Math.tan(cam.fov * Math.PI / 360) / 1.5) ** 2; for (const { o, r } of this.list) if (o.visible) { const e = o.matrixWorld.elements, a = e[12] - x, b = e[13] - y, c = e[14] - z; if (r * r * k < a * a + b * b + c * c) { o.visible = false; this.out.push(o); } } }
  after() { for (const o of this.out) o.visible = true; this.out.length = 0; }
}
