// Where the Keeper of the Twelve has slept, everything is in bloom, whatever the ground is made of: a ring of flowers round the place where something very large lay on its side.
// Beds are named places. They can be seen once the story allows it (story.is(when)), and nothing marks them.
import * as THREE from 'three';
const BEDS = [['bed_snow', 'gates>=8', '#f4fbff', '#9fd4ff'], ['bed_ash', 'gates>=8', '#ff7a4d', '#ffd08a'], ['bed_salt', 'gates>=8', '#ff9ec7', '#ffe3f0'], ['halo_field', 'done:t_feather', '#ffe08a', '#c9b6ff']], N = 72;
function petals() { // a small open flower: six petals and a heart
  const v = [], i = []; for (let k = 0; k < 6; k++) { const a = (k / 6) * 6.283, b = a + 0.42, c = a - 0.42, n = v.length / 3; v.push(0, 0.02, 0, Math.cos(c) * 0.075, 0.05, Math.sin(c) * 0.075, Math.cos(a) * 0.15, 0.035, Math.sin(a) * 0.15, Math.cos(b) * 0.075, 0.05, Math.sin(b) * 0.075); i.push(n, n + 2, n + 1, n, n + 3, n + 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(i); g.computeVertexNormals(); return g;
}
export class Bloom {
  constructor(S) { this.S = S; this.g = S.g; this.on = new Map(); this.wait = 0; }
  make(name, a, b) {
    this.geo ||= { head: petals(), stem: new THREE.CylinderGeometry(0.008, 0.013, 1, 4).translate(0, 0.5, 0), mid: new THREE.SphereGeometry(0.03, 6, 5) }; this.mat ||= { head: new THREE.MeshStandardMaterial({ color: '#fff', roughness: 0.7, side: THREE.DoubleSide }), stem: new THREE.MeshStandardMaterial({ color: '#5f9a4c', roughness: 0.9 }), mid: new THREE.MeshStandardMaterial({ color: '#ffd35c', roughness: 0.6 }) };
    const p = this.S.places.at(name); if (!p) return null; const o = new THREE.Group(), L = ['stem', 'head', 'mid'].map((k) => { const m = new THREE.InstancedMesh(this.geo[k], this.mat[k], N); m.frustumCulled = false; m.castShadow = k === 'head'; o.add(m); return m; }), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), Z = new THREE.Vector3(), c1 = new THREE.Color(a), c2 = new THREE.Color(b), c = new THREE.Color(), w = this.g.world; let s = 7; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647);
    for (let i = 0; i < N; i++) { const t = (i / N) * 6.283 + r() * 0.12, out = 1 + r() * r() * 0.9, x = p.x + Math.cos(t) * 4.6 * out + r() * 0.5, z = p.z + Math.sin(t) * 3.1 * out + r() * 0.5, h = 0.22 + r() * 0.34, y = (p.hint != null ? w.groundAt?.(x, p.y + 1.5, z) : w.heightAt?.(x, z)) ?? p.y, lean = E.set((r() - 0.5) * 0.4, r() * 6, (r() - 0.5) * 0.4); Q.setFromEuler(lean); L[0].setMatrixAt(i, M.compose(P.set(x, y - 0.02, z), Q, Z.set(1, h, 1))); const up = P.set(0, h, 0).applyQuaternion(Q); const X = x + up.x, Y = y + up.y, W = z + up.z, k = 0.8 + r() * 0.8; L[1].setMatrixAt(i, M.compose(P.set(X, Y - 0.02, W), Q, Z.setScalar(k))); L[2].setMatrixAt(i, M.compose(P.set(X, Y + 0.02 * k, W), Q, Z.setScalar(k))); L[1].setColorAt(i, c.lerpColors(c1, c2, r())); }
    this.g.scene.add(o); return { o, L };
  }
  drop(k) { const b = this.on.get(k); if (!b) return; this.g.scene.remove(b.o); for (const m of b.L) m.dispose(); this.on.delete(k); }
  update(dt) { if ((this.wait -= dt) > 0) return; this.wait = 0.8; const me = this.g.player.pos; for (const [k, when, a, b] of BEDS) { const p = this.S.places.at(k), near = p && Math.hypot(p.x - me.x, p.z - me.z) < (this.on.has(k) ? 170 : 140) && this.S.is(when); if (near && !this.on.has(k)) { const m = this.make(k, a, b); if (m) this.on.set(k, m); } else if (!near && this.on.has(k)) this.drop(k); } }
}
