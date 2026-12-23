// Puts the great landmark plants (giants.js) on the map and draws them from very far: full shape when near, a simple one up to three kilometres away.
// flora.landmarks = [{ region, id, name, pos }] for the map and for the story.
import * as THREE from 'three';
import { clamp } from '../../util.js';
import { GIANTS } from './giants.js';
import { GIANT_AT } from './tables.js';
import { newSpot } from './site.js';

export class Giants {
  constructor(f) {
    this.f = f; this.all = []; this.t = 0; const st = f.site, o = newSpot(), q = f.g.quality.name; this.end = q === 'low' ? 2400 : q === 'high' ? 4200 : 3600; f.landmarks = []; if (!st.land) return;
    for (const [region, [x, z, yaw = 0, on]] of Object.entries(GIANT_AT)) { const G = GIANTS[region]; if (!G) continue; let y; if (region === 'hollowdeep') { if (!st.under(x, z, o)) continue; y = o.y; } else if (region === 'skyshards') y = f.world.groundAt(x, 1e4, z); else { y = st.height(x, z); if (on === 'sea') y = 0; }
      const m = f.place.meta(G.id), c = Math.cos(yaw), s = Math.sin(yaw); this.all.push({ m, x, y, z, cave: region === 'hollowdeep', M: new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, x, y - 0.3, z, 1]), V: new Float32Array([0, 1, 0.3, 0]), cols: null }); f.landmarks.push({ region, id: G.id, name: G.name, pos: new THREE.Vector3(x, y, z) }); }
  }
  /** Adds the ones in view to the lists of the frame. */
  list(e, fx, fz, half, all) {
    const f = this.f, D = 175 * (f.g.quality.name === 'low' ? 0.7 : 1), under = f.layer === 'c'; for (const g of this.all) { if (g.cave !== under) continue; const dx = g.x - e.x, dz = g.z - e.z, d = Math.hypot(dx, dz); if (d > this.end) continue; if (d > 75 && !all && Math.acos(clamp((dx * fx + dz * fz) / d, -1, 1)) - Math.asin(Math.min(1, 45 / d)) > half) continue;
      const r = Math.hypot(d, g.y - e.y); if (r < D + 4) { const b = f.batch(g.m, 0), c = f.batch(g.m, 1); if (b.mesh) b.add(g.M, 0, g.V, 0, 0, c.mesh ? D : 1e5); else if (c.mesh) c.add(g.M, 0, g.V, 0, 0, 1e5); } if (r > D * 0.9 - 4 && (r > D + 4 || f.batch(g.m, 0).mesh)) { const b = f.batch(g.m, 1); if (b.mesh) { b.mesh.castShadow = false; b.add(g.M, 0, g.V, 0, D, -this.end); } } f.magic.see(g.m, g.M, 0, g.V, 0, 1, r, true); }
  }
  update(dt) { // trunks are solid while you are near
    if ((this.t -= dt) > 0) return; this.t = 0.4; const p = this.f.g.player?.pos, W = this.f.world; if (!p || !W.addCollider) return; for (const g of this.all) { const near = Math.hypot(g.x - p.x, g.z - p.z) < 90 && Math.abs(g.y - p.y) < 120; if (near && !g.cols && g.m.cols) { const M = g.M; g.cols = g.m.cols.filter((c) => c.r > 0.5).map((c) => W.addCollider({ x: g.x + M[0] * c.x + M[8] * c.z, y: g.y - 3, z: g.z + M[2] * c.x + M[10] * c.z, r: c.r, h: c.h + 3, kind: 'tree' })); } else if (!near && g.cols) { for (const off of g.cols) off?.(); g.cols = null; } }
  }
  dispose() { for (const g of this.all) if (g.cols) { for (const off of g.cols) off?.(); g.cols = null; } }
}
