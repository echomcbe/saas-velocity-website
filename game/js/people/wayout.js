// Is there a way out of here? Looks for one the way a person moves: a step or a jump up (1.5 m), any drop, swimming, climbing bare land, never through a wall. It walks towards `goal` first, so where a way
// exists it is found after a few hundred steps, and only a place that is really shut is looked through completely. A little is done in every frame: begin(from, goal, r), then work(n) -> null = still looking, true, false.
//   goal {x, y, z} counts as reached within 4 m; more than goal.far metres from goal.cx, goal.cz (the edge of the place) is a way out too. More than MAX steps: it is so large in there that nobody is shut in.
import * as THREE from 'three';
const C = 0.6, MAX = 7000, UP = 1.55, R = 0.35, D = [[1, 0], [-1, 0], [0, 1], [0, -1], [0.7, 0.7], [0.7, -0.7], [-0.7, 0.7], [-0.7, -0.7]], A = new THREE.Vector3();
const key = (x, y, z) => ((Math.round(x / C) & 4095) * 4096 + (Math.round(z / C) & 4095)) * 64 + (Math.round(y / 1.2) & 63);

export class WayOut {
  constructor() { this.heap = []; this.seen = new Set(); this.box = new THREE.Box3(); this.done = null; }
  begin(from, goal, w) { this.goal = goal; if (w) this.w = w; this.heap.length = 0; this.seen.clear(); this.box.makeEmpty(); this.done = null; this.add(from.x, from.y, from.z); }
  add(x, y, z) {
    const k = key(x, y, z); if (this.seen.has(k)) return; this.seen.add(k); this.box.expandByPoint(A.set(x, y, z)); const G = this.goal, n = { x, y, z, d: Math.hypot(x - G.x, z - G.z) + Math.abs(y - G.y) * 0.5 }, H = this.heap;
    let i = H.push(n) - 1; while (i) { const p = (i - 1) >> 1; if (H[p].d <= n.d) break; H[i] = H[p]; i = p; } H[i] = n;
  }
  next() { const H = this.heap, top = H[0], n = H.pop(); if (H.length) { let i = 0; for (;;) { let c = i * 2 + 1; if (c >= H.length) break; if (c + 1 < H.length && H[c + 1].d < H[c].d) c++; if (H[c].d >= n.d) break; H[i] = H[c]; i = c; } H[i] = n; } return top; }
  work(steps = 24) {
    const G = this.goal, w = this.w; while (this.done === null && steps-- > 0) {
      if (!this.heap.length) return (this.done = false); const n = this.next(); if (Math.hypot(n.x - G.x, n.z - G.z) < 4 && Math.abs(n.y - G.y) < 4 || Math.hypot(n.x - G.cx, n.z - G.cz) > G.far || this.seen.size > MAX) return (this.done = true);
      for (const [a, b] of D) {
        let x = n.x + a * C, z = n.z + b * C, y = w.groundAt(x, n.y + UP - 1.2, z); const s = w.waterAt(x, z); if (s - y > 1.1) y = s - 1.2; /* groundAt itself looks 1.2 m up; bare land comes back at any height, because it can be climbed */
        A.set(x, Math.max(y, n.y), z); w.collide(A, R, 1.6); if (Math.hypot(A.x - x, A.z - z) > 0.3) continue; if (y < n.y - 0.5) { A.set(x, y, z); w.collide(A, R, 1.6); if (Math.hypot(A.x - x, A.z - z) > 1.2) continue; x = A.x; z = A.z; } this.add(x, y, z);
      }
    } return this.done;
  }
}
