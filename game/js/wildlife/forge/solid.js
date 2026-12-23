// Soft bodies: a list of blended shapes (cones and eggs, each tied to a bone) becomes a smooth closed mesh, is thinned out where nothing happens, and gets skin weights.
// Plain numbers only, no three.js, so it runs in a worker.
const rot = (rx = 0, ry = 0, rz = 0) => { // inverse rotation (world to shape), order Y X Z
  const a = Math.cos(rx), b = Math.sin(rx), c = Math.cos(ry), d = Math.sin(ry), e = Math.cos(rz), f = Math.sin(rz);
  return [c * e + d * b * f, a * f, -d * e + c * b * f, -c * f + d * b * e, a * e, d * f + c * b * e, d * a, -b, c * a];
};
/** Tapered rod from a to b. o.k = how softly it melts into the shapes before it, o.flat = squash sideways (x). */
export const cone = (bone, a, b, ra, rb = ra, o = {}) => ({ t: 0, bone, a, b, ra, rb, rc: 0, k: o.k ?? 0.02, fx: 1 / (o.flat || 1), sub: !!o.sub, hard: o.w ?? 1, R: rot() });
/** Egg: centre, three radii, turn [rx, ry, rz]. */
export const egg = (bone, c, r, turn, o = {}) => ({ t: 1, bone, a: c, b: c, ra: r[0], rb: r[1], rc: r[2], k: o.k ?? 0.02, fx: 1, sub: !!o.sub, hard: o.w ?? 1, R: rot(...(turn || [])) });
const other = (n) => (n.endsWith('L') ? n.slice(0, -1) + 'R' : n);
/** The same shape on both sides; write it for the left side (x > 0), bone names end in L. */
export const both = (...list) => list.flatMap((p) => { const R = p.R; return [p, { ...p, bone: other(p.bone), a: [-p.a[0], p.a[1], p.a[2]], b: [-p.b[0], p.b[1], p.b[2]], R: [R[0], -R[1], -R[2], -R[3], R[4], R[5], -R[6], R[7], R[8]] }]; });

export function dist(p, x, y, z) {
  if (p.t === 1) {
    const X = x - p.a[0], Y = y - p.a[1], Z = z - p.a[2], R = p.R, u = (R[0] * X + R[1] * Y + R[2] * Z) / p.ra, v = (R[3] * X + R[4] * Y + R[5] * Z) / p.rb, w = (R[6] * X + R[7] * Y + R[8] * Z) / p.rc, k0 = Math.sqrt(u * u + v * v + w * w), a = u / p.ra, b = v / p.rb, c = w / p.rc, k1 = Math.sqrt(a * a + b * b + c * c);
    return k1 < 1e-9 ? -Math.min(p.ra, p.rb, p.rc) : k0 * (k0 - 1) / k1;
  }
  const f = p.fx, bx = (p.b[0] - p.a[0]) * f, by = p.b[1] - p.a[1], bz = p.b[2] - p.a[2], ax = (x - p.a[0]) * f, ay = y - p.a[1], az = z - p.a[2]; let t = (ax * bx + ay * by + az * bz) / (bx * bx + by * by + bz * bz || 1); t = t < 0 ? 0 : t > 1 ? 1 : t;
  const X = ax - bx * t, Y = ay - by * t, Z = az - bz * t; return Math.sqrt(X * X + Y * Y + Z * Z) - (p.ra + (p.rb - p.ra) * t);
}
export function field(ps, x, y, z) {
  let d = 1e9;
  for (let i = 0; i < ps.length; i++) {
    const p = ps[i], k = p.k; let e = dist(p, x, y, z);
    if (p.sub) { e = -e; if (e < d - k) continue; if (d < e - k) { d = e; continue; } const h = Math.max(k - Math.abs(d - e), 0) / k; d = Math.max(d, e) + h * h * k * 0.25; } else { if (e > d + k) continue; if (d > e + k) { d = e; continue; } const h = Math.max(k - Math.abs(d - e), 0) / k; d = Math.min(d, e) - h * h * k * 0.25; }
  }
  return d;
}
export function slope(ps, x, y, z, e, out) { const a = field(ps, x + e, y, z) - field(ps, x - e, y, z), b = field(ps, x, y + e, z) - field(ps, x, y - e, z), c = field(ps, x, y, z + e) - field(ps, x, y, z - e), l = Math.hypot(a, b, c) || 1; out[0] = a / l; out[1] = b / l; out[2] = c / l; return out; }

const CORNER = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1]], EDGE = [[0, 1], [0, 2], [0, 4], [1, 3], [1, 5], [2, 3], [2, 6], [3, 7], [4, 5], [4, 6], [5, 7], [6, 7]];
/** Skin of the field on a grid with cells of size s. */
export function skinOf(ps, s) {
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  for (const p of ps) { if (p.sub) continue; for (let i = 0; i < 3; i++) { const r = p.t ? Math.max(p.ra, p.rb, p.rc) : Math.max(p.ra, p.rb); lo[i] = Math.min(lo[i], p.a[i] - r, p.b[i] - r); hi[i] = Math.max(hi[i], p.a[i] + r, p.b[i] + r); } }
  const n = [0, 1, 2].map((i) => Math.ceil((hi[i] - lo[i]) / s) + 7), [nx, ny, nz] = n; for (let i = 0; i < 3; i++) lo[i] -= 3 * s;
  const v = new Float32Array(nx * ny * nz).fill(1), S = 4, far = s * S * 1.3, id = new Int32Array(nx * ny * nz).fill(-1);
  for (let c = 0; c < nz; c += S) for (let b = 0; b < ny; b += S) for (let a = 0; a < nx; a += S) { // skip blocks that are nowhere near the skin
    const d = field(ps, lo[0] + (a + 1.5) * s, lo[1] + (b + 1.5) * s, lo[2] + (c + 1.5) * s), out = Math.abs(d) > far * 1.35;
    for (let l = c; l < Math.min(nz, c + S); l++) for (let j = b; j < Math.min(ny, b + S); j++) for (let i = a, o = (l * ny + j) * nx + a; i < Math.min(nx, a + S); i++, o++) v[o] = out ? d : field(ps, lo[0] + i * s, lo[1] + j * s, lo[2] + l * s);
  }
  const P = [], F = [], step = CORNER.map((q) => (q[2] * ny + q[1]) * nx + q[0]), c = new Float64Array(8);
  for (let l = 0; l < nz - 1; l++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    const o = (l * ny + j) * nx + i; let m = 0; for (let w = 0; w < 8; w++) { c[w] = v[o + step[w]]; if (c[w] < 0) m |= 1 << w; } if (m === 0 || m === 255) continue; let x = 0, y = 0, z = 0, t = 0;
    for (let e = 0; e < 12; e++) { const a = EDGE[e][0], b = EDGE[e][1]; if (((m >> a) & 1) === ((m >> b) & 1)) continue; const f = c[a] / (c[a] - c[b]), A = CORNER[a], B = CORNER[b]; x += A[0] + (B[0] - A[0]) * f; y += A[1] + (B[1] - A[1]) * f; z += A[2] + (B[2] - A[2]) * f; t++; }
    id[o] = P.length / 3; P.push(lo[0] + (i + x / t) * s, lo[1] + (j + y / t) * s, lo[2] + (l + z / t) * s);
  }
  const quad = (a, b, c, d, f) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; if (f) F.push(a, b, c, a, c, d); else F.push(a, c, b, a, d, c); }, X = 1, Y = nx, Z = nx * ny;
  for (let l = 1; l < nz - 1; l++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const o = (l * ny + j) * nx + i, a = v[o] < 0; if (a !== v[o + X] < 0) quad(id[o - Y - Z], id[o - Z], id[o], id[o - Y], a); if (a !== v[o + Y] < 0) quad(id[o - X - Z], id[o - X], id[o], id[o - Z], a); if (a !== v[o + Z] < 0) quad(id[o - X - Y], id[o - Y], id[o], id[o - X], a);
  }
  return { P, F };
}

/** Removes triangles one edge at a time, cheapest first (quadric errors). heavy(x,y,z) > 1 keeps more detail there. */
export function thin({ P, F }, want, heavy = () => 1) {
  const nv = P.length / 3, nf = F.length / 3, Q = new Float64Array(nv * 10), at = Array.from({ length: nv }, () => []), alive = new Uint8Array(nf).fill(1), stamp = new Int32Array(nv), dead = new Uint8Array(nv); let count = nf;
  for (let f = 0; f < nf; f++) {
    const a = F[f * 3], b = F[f * 3 + 1], c = F[f * 3 + 2]; at[a].push(f); at[b].push(f); at[c].push(f); const ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2], wx = P[c * 3] - P[a * 3], wy = P[c * 3 + 1] - P[a * 3 + 1], wz = P[c * 3 + 2] - P[a * 3 + 2];
    let x = uy * wz - uz * wy, y = uz * wx - ux * wz, z = ux * wy - uy * wx; const l = Math.hypot(x, y, z) || 1e-12, w = l * heavy(P[a * 3], P[a * 3 + 1], P[a * 3 + 2]); x /= l; y /= l; z /= l; const d = -(x * P[a * 3] + y * P[a * 3 + 1] + z * P[a * 3 + 2]), q = [x * x, x * y, x * z, x * d, y * y, y * z, y * d, z * z, z * d, d * d]; for (const v of [a, b, c]) for (let i = 0; i < 10; i++) Q[v * 10 + i] += q[i] * w;
  }
  const H = [], up = (i) => { const e = H[i]; while (i) { const p = (i - 1) >> 1; if (H[p].c <= e.c) break; H[i] = H[p]; i = p; } H[i] = e; }, pop = () => { const r = H[0], e = H.pop(), n = H.length; if (n) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= n) break; if (c + 1 < n && H[c + 1].c < H[c].c) c++; if (H[c].c >= e.c) break; H[i] = H[c]; i = c; } H[i] = e; } return r; };
  const q = new Float64Array(10), err = (x, y, z) => q[0] * x * x + 2 * q[1] * x * y + 2 * q[2] * x * z + 2 * q[3] * x + q[4] * y * y + 2 * q[5] * y * z + 2 * q[6] * y + q[7] * z * z + 2 * q[8] * z + q[9];
  const push = (a, b) => {
    for (let i = 0; i < 10; i++) q[i] = Q[a * 10 + i] + Q[b * 10 + i]; const det = q[0] * (q[4] * q[7] - q[5] * q[5]) - q[1] * (q[1] * q[7] - q[5] * q[2]) + q[2] * (q[1] * q[5] - q[4] * q[2]), mx = (P[a * 3] + P[b * 3]) / 2, my = (P[a * 3 + 1] + P[b * 3 + 1]) / 2, mz = (P[a * 3 + 2] + P[b * 3 + 2]) / 2, L = Math.hypot(P[a * 3] - P[b * 3], P[a * 3 + 1] - P[b * 3 + 1], P[a * 3 + 2] - P[b * 3 + 2]); let x = mx, y = my, z = mz;
    if (Math.abs(det) > 1e-14) { const r = -q[3], s = -q[6], t = -q[8], X = (r * (q[4] * q[7] - q[5] * q[5]) - q[1] * (s * q[7] - q[5] * t) + q[2] * (s * q[5] - q[4] * t)) / det, Y = (q[0] * (s * q[7] - q[5] * t) - r * (q[1] * q[7] - q[5] * q[2]) + q[2] * (q[1] * t - s * q[2])) / det, Z = (q[0] * (q[4] * t - s * q[5]) - q[1] * (q[1] * t - s * q[2]) + r * (q[1] * q[5] - q[4] * q[2])) / det; if (Math.hypot(X - mx, Y - my, Z - mz) < L) { x = X; y = Y; z = Z; } }
    H.push({ a, b, x, y, z, c: Math.max(0, err(x, y, z)) + L * L * L * L * 0.004, sa: stamp[a], sb: stamp[b] }); up(H.length - 1);
  };
  for (let f = 0; f < nf; f++) for (let i = 0; i < 3; i++) { const a = F[f * 3 + i], b = F[f * 3 + (i + 1) % 3]; if (a < b) push(a, b); }
  const flips = (v, w, x, y, z) => { for (const f of at[v]) { if (!alive[f]) continue; const i = F[f * 3] === v ? 0 : F[f * 3 + 1] === v ? 1 : 2, b = F[f * 3 + (i + 1) % 3], c = F[f * 3 + (i + 2) % 3]; if (b === w || c === w) continue; const bx = P[b * 3], by = P[b * 3 + 1], bz = P[b * 3 + 2], ex = P[c * 3] - bx, ey = P[c * 3 + 1] - by, ez = P[c * 3 + 2] - bz, ox = P[v * 3] - bx, oy = P[v * 3 + 1] - by, oz = P[v * 3 + 2] - bz, qx = x - bx, qy = y - by, qz = z - bz, n1x = ey * oz - ez * oy, n1y = ez * ox - ex * oz, n1z = ex * oy - ey * ox, n2x = ey * qz - ez * qy, n2y = ez * qx - ex * qz, n2z = ex * qy - ey * qx, l = Math.hypot(n1x, n1y, n1z) * Math.hypot(n2x, n2y, n2z); if (n1x * n2x + n1y * n2y + n1z * n2z < 0.25 * l) return true; } return false; };
  while (count > want && H.length) {
    const e = pop(), { a, b } = e; if (dead[a] || dead[b] || e.sa !== stamp[a] || e.sb !== stamp[b]) continue; if (flips(a, b, e.x, e.y, e.z) || flips(b, a, e.x, e.y, e.z)) continue;
    const near = new Set(); let shared = 0; for (const f of at[a]) if (alive[f]) for (let i = 0; i < 3; i++) near.add(F[f * 3 + i]); const seen = new Set(); for (const f of at[b]) if (alive[f]) for (let i = 0; i < 3; i++) { const v = F[f * 3 + i]; if (v !== a && v !== b && near.has(v) && !seen.has(v)) { seen.add(v); shared++; } } if (shared > 2) continue;
    P[a * 3] = e.x; P[a * 3 + 1] = e.y; P[a * 3 + 2] = e.z; for (let i = 0; i < 10; i++) Q[a * 10 + i] += Q[b * 10 + i]; dead[b] = 1; stamp[a]++;
    for (const f of at[b]) { if (!alive[f]) continue; let has = false; for (let i = 0; i < 3; i++) if (F[f * 3 + i] === a) has = true; if (has) { alive[f] = 0; count--; } else { for (let i = 0; i < 3; i++) if (F[f * 3 + i] === b) F[f * 3 + i] = a; at[a].push(f); } }
    at[a] = at[a].filter((f) => alive[f]); const nb = new Set(); for (const f of at[a]) for (let i = 0; i < 3; i++) { const v = F[f * 3 + i]; if (v !== a) nb.add(v); } for (const v of nb) push(Math.min(a, v), Math.max(a, v));
  }
  const map = new Int32Array(nv).fill(-1), P2 = [], F2 = []; for (let f = 0; f < nf; f++) if (alive[f]) for (let i = 0; i < 3; i++) { const v = F[f * 3 + i]; if (map[v] < 0) { map[v] = P2.length / 3; P2.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); } F2.push(map[v]); }
  return { P: P2, F: F2 };
}

/** Builds the skin of a list of shapes into a mesh with normals, shade in the folds, and weights. bones = {name: {i, parent}} */
export function solid(ps, bones, { cell, tris, heavy, part = 0, soft = 0.02 }) {
  let m = skinOf(ps, cell); if (m.F.length / 3 > tris) m = thin(m, tris, heavy); const n = m.P.length / 3, N = new Float32Array(n * 3), B = new Uint8Array(n * 4), W = new Float32Array(n * 4), A = new Float32Array(n), Q = new Float32Array(n * 4), g = [0, 0, 0], P = m.P, by = {};
  for (const p of ps) if (!p.sub && p.hard > 0) (by[p.bone] ||= []).push(p); const names = Object.keys(by);
  for (let i = 0; i < n; i++) {
    let x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; for (let k = 0; k < 2; k++) { const d = field(ps, x, y, z); if (Math.abs(d) > cell * 2) break; slope(ps, x, y, z, cell * 0.5, g); x -= g[0] * d * 0.9; y -= g[1] * d * 0.9; z -= g[2] * d * 0.9; } P[i * 3] = x; P[i * 3 + 1] = y; P[i * 3 + 2] = z; slope(ps, x, y, z, cell * 0.6, g); N[i * 3] = g[0]; N[i * 3 + 1] = g[1]; N[i * 3 + 2] = g[2];
    let o = 0, w = 0; for (let k = 1; k <= 4; k++) { const h = cell * 1.1 * k * k; o += Math.max(0, h - field(ps, x + g[0] * h, y + g[1] * h, z + g[2] * h)) / h / k; w += 1 / k; } A[i] = Math.max(0, 1 - o / w * 1.25);
    let best = null, bd = 1e9; const D = []; for (const q of names) { let d = 1e9; for (const p of by[q]) d = Math.min(d, dist(p, x, y, z) / p.hard); D.push(d); if (d < bd) { bd = d; best = q; } }
    const near = bones[best], L = []; for (let k = 0; k < names.length; k++) { const q = names[k], b = bones[q]; if (!b || !near) throw new Error('no bone ' + q); if (q !== best && b.parent !== best && near.parent !== q) continue; L.push([b.i, Math.pow(1 / (Math.max(0, D[k] - bd) + soft), 3)]); } L.sort((a, b) => b[1] - a[1]); let t = 0; for (let k = 0; k < Math.min(4, L.length); k++) t += L[k][1]; for (let k = 0; k < Math.min(4, L.length); k++) { B[i * 4 + k] = L[k][0]; W[i * 4 + k] = L[k][1] / t; }
    Q[i * 4] = part;
  }
  // Two paws that touch in the rest pose must not stay glued together when they walk: drop the few faces that bridge them.
  const leg = {}; for (const q of names) { const r = /^([hf])[abc]([LR])$/.exec(q); if (r) leg[bones[q].i] = r[1] + r[2]; } let F = m.F; if (Object.keys(leg).length) { const keep = [], of = (v) => leg[B[v * 4]]; for (let f = 0; f < F.length; f += 3) { const a = of(F[f]), b = of(F[f + 1]), c = of(F[f + 2]); if ((a && b && a !== b) || (b && c && b !== c) || (a && c && a !== c)) continue; keep.push(F[f], F[f + 1], F[f + 2]); } if (keep.length < F.length) F = F.constructor.from(keep); }
  return { P: Float32Array.from(P), N, B, W, A, Q, F };
}
