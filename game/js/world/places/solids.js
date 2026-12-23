// What the game can stand on and bump into inside one built place. Everything is kept in a small grid, so a question looks at a handful of things only.
const C = 6;
export class Solids {
  constructor(data, o) {
    this.x = o.x; this.y = o.y; this.z = o.z; this.r = 0; this.cells = new Map(); this.floors = data.floors; this.blocks = data.colliders; const put = (x, z, r, i, k) => { this.r = Math.max(this.r, Math.hypot(x, z) + r); for (let a = Math.floor((x - r) / C); a <= Math.floor((x + r) / C); a++) for (let b = Math.floor((z - r) / C); b <= Math.floor((z + r) / C); b++) { const key = (a + 512) * 1024 + b + 512; let c = this.cells.get(key); if (!c) this.cells.set(key, c = { f: [], b: [] }); c[k].push(i); } };
    this.floors.forEach((f, i) => put(f.x, f.z, f.t === 0 ? Math.hypot(f.w, f.d) : f.r, f, 'f')); this.blocks.forEach((b) => put(b[0], b[1], b[3] ? Math.hypot(b[2], b[3]) : b[2], b, 'b')); for (const b of this.blocks) { b.c = Math.cos(b[4]); b.s = Math.sin(b[4]); } for (const f of this.floors) if (f.t === 0) { f.c = Math.cos(f.a); f.s = Math.sin(f.a); }
  }
  cell(x, z) { return this.cells.get((Math.floor(x / C) + 512) * 1024 + Math.floor(z / C) + 512); }
  /** Highest floor here that is not above top, or -Infinity. World coordinates. */
  floorAt(wx, top, wz) {
    const x = wx - this.x, z = wz - this.z; if (x * x + z * z > this.r * this.r) return -Infinity; const c = this.cell(x, z); if (!c) return -Infinity; let best = -Infinity; const t = top - this.y;
    for (const f of c.f) { const dx = x - f.x, dz = z - f.z; let y; if (f.t === 0) { const u = dx * f.c - dz * f.s, v = dx * f.s + dz * f.c; if (u < -f.w || u > f.w || v < -f.d || v > f.d) continue; const k = v / f.d; y = f.y + (f.y1 - f.y) * (k + 1) / 2 + f.arc * (1 - k * k); } else { const d = Math.hypot(dx, dz); if (d > f.r || d < (f.r0 || 0)) continue; if (f.t === 3) { let o = false; const P = f.p; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if (P[i][1] > z !== P[j][1] > z && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) o = !o; if (!o) continue; if (f.y <= t && f.y > best) best = f.y; continue; } if (f.t === 1) y = f.y + f.cone * (1 - d / f.r); else { const span = f.a1 - f.a0, s = Math.sign(span) || 1; let a = (Math.atan2(dx, dz) - f.a0) * s; a -= Math.floor(a / (Math.PI * 2)) * Math.PI * 2; const L = Math.abs(span); for (; a <= L + 1e-4; a += Math.PI * 2) { const q = f.y + (f.y1 - f.y) * a / L; if (q <= t && q > best) best = q; } continue; } } if (y <= t && y > best) best = y; }
    for (const b of c.b) { if (b.off || b[6] > t || b[6] <= best) continue; const dx = x - b[0], dz = z - b[1]; if (b[3]) { const u = dx * b.c - dz * b.s, v = dx * b.s + dz * b.c; if (u < -b[2] || u > b[2] || v < -b[3] || v > b[3]) continue; } else if (dx * dx + dz * dz > b[2] * b[2]) continue; best = b[6]; }
    return best + this.y;
  }
  /** Pushes pos (feet) out of walls. Things lower than a step (0.45 m) are walked over. */
  push(pos, r, h = 1.7) {
    const x0 = pos.x - this.x, z0 = pos.z - this.z; if (x0 * x0 + z0 * z0 > (this.r + r) * (this.r + r)) return false; let x = x0, z = z0, hit = false; const y = pos.y - this.y; const n = r > C * .5 ? 1 : 0;
    for (let a = -n; a <= n; a++) for (let e = -n; e <= n; e++) { const c = this.cell(x0 + a * C, z0 + e * C); if (!c) continue; for (const b of c.b) { if (b.off || y + .45 > b[6] || y + h < b[5]) continue; const dx = x - b[0], dz = z - b[1]; if (!b[3]) { const d = Math.hypot(dx, dz), m = r + b[2]; if (d < m && d > 1e-4) { x = b[0] + dx / d * m; z = b[1] + dz / d * m; hit = true; } continue; }
      const u = dx * b.c - dz * b.s, v = dx * b.s + dz * b.c, qu = Math.max(-b[2], Math.min(b[2], u)), qv = Math.max(-b[3], Math.min(b[3], v)); let pu = u - qu, pv = v - qv; const d = Math.hypot(pu, pv); if (d >= r) continue; hit = true; let nu = u, nv = v; if (d > 1e-5) { nu = qu + pu / d * r; nv = qv + pv / d * r; } else { const l = b[2] - Math.abs(u), w = b[3] - Math.abs(v); if (l < w) nu = Math.sign(u || 1) * (b[2] + r); else nv = Math.sign(v || 1) * (b[3] + r); } x = b[0] + nu * b.c + nv * b.s; z = b[1] - nu * b.s + nv * b.c; } }
    if (hit) { pos.x = x + this.x; pos.z = z + this.z; } return hit;
  }
  /** Is this point inside something solid? For the camera and for arrows. Railings (mark 2) hold feet only. */
  inside(wx, wy, wz, grow = .12) { const x = wx - this.x, z = wz - this.z, y = wy - this.y; if (x * x + z * z > this.r * this.r) return false; const c = this.cell(x, z); if (!c) return false; for (const b of c.b) { if (b.off || b[7] === 2 || y > b[6] || y < b[5]) continue; const dx = x - b[0], dz = z - b[1]; if (b[3]) { if (Math.abs(dx * b.c - dz * b.s) < b[2] + grow && Math.abs(dx * b.s + dz * b.c) < b[3] + grow) return true; } else if (dx * dx + dz * dz < (b[2] + grow) * (b[2] + grow)) return true; } return false; }
}
