// What you can stand on and bump into in a base. Lives in the space of the base (which may be turned), answers in the space of the world.
// Doors stand open for you and your creatures and stay shut for everybody else.
const C = 6, TAU = Math.PI * 2, { cos, sin, hypot, floor, abs, max, min, atan2, sign } = Math;
export class Solid {
  constructor(base) { this.b = base; this.x = base.x; this.z = base.z; this.r = 0; this.cells = new Map(); this.doors = new Map(); this.roofs = []; this.friends = new WeakSet(); }
  set(data) {
    this.x = this.b.x; this.z = this.b.z; this.cs = cos(this.b.yaw); this.sn = sin(this.b.yaw); this.cells.clear(); this.r = 4; this.floors = data.floors; this.blocks = data.colliders; const old = this.doors; this.doors = new Map(); this.roofs = [];
    for (const m of data.movers) if (m.type === 'door') { let d = this.doors.get(m.part); if (!d) this.doors.set(m.part, d = { open: old.get(m.part)?.open || 0, part: m.part, x: 0, z: 0, n: 0, y: m.pos[1], yaw: m.yaw, w: 0 }); d.n++; d.w += m.w; const k = m.side * m.w / 2; d.x += m.pos[0] + cos(m.yaw) * k; d.z += m.pos[2] - sin(m.yaw) * k; }
    for (const d of this.doors.values()) { d.x /= d.n; d.z /= d.n; const c = [d.x, d.z, d.w / 2, .09, d.yaw, d.y, d.y + 2.3, d.part]; c.door = d; this.blocks.push(c); }
    const put = (x, z, r, i, k) => { this.r = max(this.r, hypot(x, z) + r); for (let a = floor((x - r) / C); a <= floor((x + r) / C); a++) for (let b = floor((z - r) / C); b <= floor((z + r) / C); b++) { const key = (a + 512) * 1024 + b + 512; let c = this.cells.get(key); if (!c) this.cells.set(key, c = { f: [], b: [] }); c[k].push(i); } };
    for (const f of this.floors) { if (f.t === 0) { f.c = cos(f.a); f.s = sin(f.a); put(f.x, f.z, hypot(f.w, f.d), f, 'f'); } else if (f.t === 3) { this.roofs.push(f); const w = f.nx * f.s / 2, d = f.nz * f.s / 2; f.cx = f.x + w; f.cz = f.z + d; f.hw = w; f.hd = d; for (let a = floor(f.x / C); a <= floor((f.x + w * 2) / C); a++) for (let b = floor(f.z / C); b <= floor((f.z + d * 2) / C); b++) { const key = (a + 512) * 1024 + b + 512; let c = this.cells.get(key); if (!c) this.cells.set(key, c = { f: [], b: [] }); c.f.push(f); } this.r = max(this.r, hypot(f.cx, f.cz) + hypot(w, d)); } else put(f.x, f.z, f.r, f, 'f'); }
    for (const b of this.blocks) { b.c = cos(b[4]); b.s = sin(b[4]); put(b[0], b[1], b[3] ? hypot(b[2], b[3]) : b[2], b, 'b'); }
  }
  cell(x, z) { return this.cells.get((floor(x / C) + 512) * 1024 + floor(z / C) + 512); }
  /** World point to base point. */
  lx(wx, wz) { return (wx - this.b.x) * this.cs - (wz - this.b.z) * this.sn; } lz(wx, wz) { return (wx - this.b.x) * this.sn + (wz - this.b.z) * this.cs; }
  roofY(f, x, z) { const u = (x - f.x) / f.s, v = (z - f.z) / f.s, i = floor(u), j = floor(v); if (i < 0 || j < 0 || i >= f.nx || j >= f.nz || !f.on[j * f.nx + i]) return -Infinity; const W = f.nx + 1, k = j * W + i, a = u - i, b = v - j; return f.y + (f.H[k] * (1 - a) + f.H[k + 1] * a) * (1 - b) + (f.H[k + W] * (1 - a) + f.H[k + W + 1] * a) * b; }
  /** Highest floor that is not above top, or -Infinity. */
  floorAt(wx, top, wz) { const dx = wx - this.b.x, dz = wz - this.b.z; if (dx * dx + dz * dz > this.r * this.r || !this.cs) return -Infinity; return this.local(dx * this.cs - dz * this.sn, top - this.b.y, dx * this.sn + dz * this.cs) + this.b.y; }
  local(x, t, z, skip) {
    const c = this.cell(x, z); if (!c) return -Infinity; let best = -Infinity; this.hitPart = 0;
    for (const f of c.f) { let y; const dx = x - f.x, dz = z - f.z; if (f.t === 3) y = this.roofY(f, x, z); else if (f.t === 0) { const u = dx * f.c - dz * f.s, v = dx * f.s + dz * f.c; if (u < -f.w || u > f.w || v < -f.d || v > f.d) continue; const k = v / f.d; y = f.y + (f.y1 - f.y) * (k + 1) / 2 + f.arc * (1 - k * k); } else { const d = hypot(dx, dz); if (d > f.r || d < (f.r0 || 0)) continue; if (f.t === 1) y = f.y + f.cone * (1 - d / f.r); else { const sp = f.a1 - f.a0, s = sign(sp) || 1, L = abs(sp); let a = (atan2(dx, dz) - f.a0) * s; a -= floor(a / TAU) * TAU; for (; a <= L + 1e-4; a += TAU) { const q = f.y + (f.y1 - f.y) * a / L; if (q <= t && q > best) best = q; } continue; } } if (y <= t && y > best) best = y; }
    for (const b of c.b) { if (b[6] > t || b[6] <= best || b.door || (skip && skip === b[7])) continue; const dx = x - b[0], dz = z - b[1]; if (b[3]) { const u = dx * b.c - dz * b.s, v = dx * b.s + dz * b.c; if (u < -b[2] || u > b[2] || v < -b[3] || v > b[3]) continue; } else if (dx * dx + dz * dz > b[2] * b[2]) continue; best = b[6]; this.hitPart = b[7]; }
    return best;
  }
  /** Pushes a body out of the walls. Things lower than a step are walked over. */
  push(pos, r, h = 1.7) {
    const ex = pos.x - this.b.x, ez = pos.z - this.b.z; if (ex * ex + ez * ez > (this.r + r) * (this.r + r) || !this.cs) return false; const friend = this.friends.has(pos); r = min(r, friend ? .5 : 1.5); const x0 = ex * this.cs - ez * this.sn, z0 = ex * this.sn + ez * this.cs, y = pos.y - this.b.y; let x = x0, z = z0, hit = false;
    const a0 = floor((x0 - r) / C), a1 = floor((x0 + r) / C), b0 = floor((z0 - r) / C), b1 = floor((z0 + r) / C);
    for (let a = a0; a <= a1; a++) for (let e = b0; e <= b1; e++) { const c = this.cells.get((a + 512) * 1024 + e + 512); if (!c) continue; for (const b of c.b) { if (y + .45 > b[6] || y + h < b[5]) continue; if (b.door && (friend || b.door.open > .45)) continue; const dx = x - b[0], dz = z - b[1]; if (!b[3]) { const d = hypot(dx, dz), m = r + b[2]; if (d < m && d > 1e-4) { x = b[0] + dx / d * m; z = b[1] + dz / d * m; hit = true; this.bumped = b[7]; } continue; }
      const u = dx * b.c - dz * b.s, v = dx * b.s + dz * b.c, qu = max(-b[2], min(b[2], u)), qv = max(-b[3], min(b[3], v)), pu = u - qu, pv = v - qv, d = hypot(pu, pv); if (d >= r) continue; hit = true; this.bumped = b[7]; let nu = u, nv = v; if (d > 1e-5) { nu = qu + pu / d * r; nv = qv + pv / d * r; } else { const l = b[2] - abs(u), w = b[3] - abs(v); if (l < w) nu = sign(u || 1) * (b[2] + r); else nv = sign(v || 1) * (b[3] + r); } x = b[0] + nu * b.c + nv * b.s; z = b[1] - nu * b.s + nv * b.c; } }
    if (hit) { pos.x = this.b.x + x * this.cs + z * this.sn; pos.z = this.b.z - x * this.sn + z * this.cs; } return hit;
  }
  /** Is this point inside a wall, a roof or a floor plate? For the camera, for arrows and for aiming. */
  inside(wx, wy, wz, grow = .1) { const dx = wx - this.b.x, dz = wz - this.b.z; if (dx * dx + dz * dz > this.r * this.r || !this.cs) return false; return !!this.what(dx * this.cs - dz * this.sn, wy - this.b.y, dx * this.sn + dz * this.cs, grow); }
  what(x, y, z, grow = 0) {
    const c = this.cell(x, z); if (!c) return null; for (const b of c.b) { if (y > b[6] || y < b[5] || (b.door && b.door.open > .5)) continue; const dx = x - b[0], dz = z - b[1]; if (b[3]) { if (abs(dx * b.c - dz * b.s) < b[2] + grow && abs(dx * b.s + dz * b.c) < b[3] + grow) return b; } else if (dx * dx + dz * dz < (b[2] + grow) * (b[2] + grow)) return b; }
    for (const f of c.f) { if (f.t === 3) { const h = this.roofY(f, x, z); if (y < h + .06 && y > h - .28) return f; } else if (f.t === 0 && f.y === f.y1 && f.w > 1.4 && y < f.y && y > f.y - .2) { if (abs(x - f.x) < f.w && abs(z - f.z) < f.d) return f; } } return null;
  }
  /** First thing a ray hits, all in base space: {t, x, y, z, part, kind: 'wall'|'roof'|'floor', b} or null. */
  ray(ox, oy, oz, dx, dy, dz, maxT = 20) {
    let t = 0, last = 0; const st = .14; for (; t <= maxT; t += st) { const w = this.what(ox + dx * t, oy + dy * t, oz + dz * t); if (w) { let a = last, b = t; for (let i = 0; i < 6; i++) { const m = (a + b) / 2; if (this.what(ox + dx * m, oy + dy * m, oz + dz * m)) b = m; else a = m; } const roof = w.t === 3, floorp = w.t === 0; return { t: a, x: ox + dx * a, y: oy + dy * a, z: oz + dz * a, part: roof || floorp ? 0 : w[7], kind: roof ? 'roof' : floorp ? 'floor' : 'wall', b: w }; } last = t; } return null;
  }
}
/** The plain test world has no list of solids: teach it. Returns a function that takes the base out again. */
export function join(world, s) {
  if (world.addSolid) return world.addSolid(s); if (!world.__bases) { const L = (world.__bases = []), ga = world.groundAt.bind(world), co = world.collide.bind(world); world.groundAt = (x, y, z) => { let h = ga(x, y, z); for (const q of L) { const f = q.floorAt(x, y + 1.2, z); if (f > h) h = f; } return h; }; world.collide = (p, r = .4, h = 1.7) => { const q = co(p, r, h); for (const k of L) k.push(p, r, h); return q ?? p; }; const ins = world.inside?.bind(world); world.inside = (x, y, z) => (ins ? ins(x, y, z) : y < world.heightAt(x, z)) || L.some((q) => q.inside(x, y, z)); }
  world.__bases.push(s); return () => { const i = world.__bases.indexOf(s); if (i >= 0) world.__bases.splice(i, 1); };
}
