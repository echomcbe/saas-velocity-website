// Grass around the player: squares of tufts that are planted once and drawn while they are near. Colour follows the ground below.
import * as THREE from 'three';
import { rng, clamp, lerp, smooth, noise, hexRgb, TAU } from '../../util.js';
import { newSpot, LOOK, Y } from './site.js';
import { T } from './tables.js';
import { grassMaterial } from './material.js';

const RGB = {}; for (const [id, l] of Object.entries(LOOK)) RGB[id] = { a: hexRgb(l.a[0]), b: hexRgb(l.b[0]), tip: hexRgb(T[id].grass.tip), open: { 14: 0.85, 3: 0.6, 4: 0.7, 15: 0.5 }[l.b[1]] || 0 }; RGB.hollow_floor = { a: hexRgb(T.hollow_floor.grass.root), b: hexRgb('#5a4a86'), tip: hexRgb(T.hollow_floor.grass.tip) };
function tuft(blades, rows, seed, w) {
  const r = rng(seed), P = [], N = [], U = [], I = []; for (let k = 0; k < blades; k++) { const a = k / blades * TAU + r() * 0.9, q = 0.04 + 0.2 * Math.sqrt(r()), ox = Math.sin(a) * q, oz = Math.cos(a) * q, d = a + (r() - 0.5) * 1.6, dx = Math.sin(d), dz = Math.cos(d), base = P.length / 3; rows.forEach((t, i) => { const last = i === rows.length - 1; for (const s of last ? [0] : [-1, 1]) { P.push(ox, s * w * (1 - t * t * 0.55), oz); N.push(dx, 0, dz); U.push(k + 0.37, t); } if (i) { const b = base + i * 2; if (last) I.push(b - 2, b - 1, b); else I.push(b - 2, b - 1, b, b - 1, b + 1, b); } }); }
  return { position: new THREE.Float32BufferAttribute(P, 3), normal: new THREE.Float32BufferAttribute(N, 3), uv: new THREE.Float32BufferAttribute(U, 2), index: new THREE.Uint16BufferAttribute(I, 1), tris: I.length / 3 };
}
export class Grass {
  constructor(game, site, q) {
    this.g = game; this.site = site; this.R = q.grassR || 42; this.size = q.name === 'low' ? 9 : q.name === 'high' ? 14 : 12; this.per = (q.grass || 34000) / (Math.PI * this.R * this.R); this.fine = this.per / 0.48; this.q = Math.floor(Math.sqrt(this.fine) * this.size); this.cap = this.q * this.q; const mix = rng(77); this.perm = Uint16Array.from({ length: this.cap }, (_, i) => i); for (let i = this.cap - 1; i > 0; i--) { const j = Math.floor(mix() * (i + 1)), t = this.perm[i]; this.perm[i] = this.perm[j]; this.perm[j] = t; } this.range = { value: this.R }; this.mat = grassMaterial(this.range);
    this.near = tuft(q.name === 'low' ? 5 : 6, q.name === 'high' ? [0, 0.35, 0.7, 1] : [0, 0.5, 1], 5, 0.021); this.far = tuft(4, [0, 1], 9, 0.03); this.cells = new Map(); this.pool = []; this.group = new THREE.Group(); this.group.name = 'grass'; this.count = 0; this.lat = []; this.spot = newSpot();
  }
  make() {
    const g = [this.near, this.far].map((b) => { const G = new THREE.InstancedBufferGeometry(); G.setAttribute('position', b.position); G.setAttribute('normal', b.normal); G.setAttribute('uv', b.uv); G.setIndex(b.index); return G; }), at = { iA: [Float32Array, 4], iB: [Float32Array, 4], iR: [Uint8Array, 4, true], iG: [Uint8Array, 4, true] }, c = { a: {}, ball: new THREE.Sphere(), steps: new Uint16Array(17), first: (d) => c.steps[Math.min(16, Math.ceil(d * 16))] };
    for (const [k, [C, n, nm]] of Object.entries(at)) { const A = (c.a[k] = new THREE.InstancedBufferAttribute(new C(this.cap * n), n, nm)); A.setUsage(THREE.DynamicDrawUsage); for (const G of g) G.setAttribute(k, A); }
    c.m = g.map((G) => { G.boundingSphere = c.ball; const m = new THREE.Mesh(G, this.mat); m.receiveShadow = true; m.matrixAutoUpdate = false; m.visible = false; this.group.add(m); return m; }); return c;
  }
  /** Plant one square. */
  /** Fills one square. Pauses now and then, so that it can be spread over several frames. */
  *sow(c, layer, cx, cz) {
    const S = this.size, x0 = cx * S, z0 = cz * S, st = this.site, n = Math.ceil(S / 2), d = S / n, W = n + 1, L = this.lat, r = rng((Math.imul(cx + 5000, 73856093) ^ Math.imul(cz + 5000, 19349663)) >>> 0), A = c.a.iA.array, B = c.a.iB.array, R = c.a.iR.array, G = c.a.iG.array; const some = layer === 'g' && st.gather(x0 + S / 2, z0 + S / 2, S / 2); let any = false, k = 0, step = 0, lo = 1e9, hi = -1e9;
    const isle = layer === 'i' ? Y.ISLES.filter((I) => Math.hypot(I.x - x0 - S / 2, I.z - z0 - S / 2) < I.r + S) : null;
    for (let j = 0; j < W; j++) for (let i = 0; i < W; i++) { const s = L[j * W + i] || (L[j * W + i] = newSpot()), x = x0 + i * d, z = z0 + j * d; let ok = true; if (layer === 'g') { st.at(x, z, s); s.free = st.freeAt(x, z, true); } else if (layer === 'c') ok = st.under(x, z, s); else { ok = false; for (const I of isle) if (st.isle(I, x, z, s)) { ok = true; break; } }
      s.ok = ok; const E = T[layer === 'c' ? 'hollow_floor' : s.reg].grass; let v = ok ? E.n * smooth(0.36, 0.2, s.st) * smooth(0.5, 0.25, s.heat) * smooth(0.95, 0.55, s.snow) * (1 - 0.75 * s.bare) * lerp(1, 0.75, smooth(0.45, 0.9, s.forest)) * smooth(0, 1.6, s.road) * smooth(-0.5, 2.5, s.free) : 0; if (layer === 'g') v *= smooth(1.5, 3.2, s.y + (s.reg === 'mirefen' || s.reg === 'lanternport' ? 1.6 : 0)); if (s.depth > -0.12) v = 0; s.v = v; if (v > 0.02) any = true; if (i === W - 1 && j % 2) yield; }
    if (any) { const q = this.q, e = S / q, all = this.cap, perm = this.perm; for (let w = 0; w < all; w++) { if (w % 150 === 149) { yield; if (some) st.gather(x0 + S / 2, z0 + S / 2, S / 2); } const i = perm[w] % q, j = (perm[w] / q) | 0, rank = w / all; while (step < 17 && rank >= step / 16) c.steps[step++] = k;
      const u = (i + r()) * e, v = (j + r()) * e, x = x0 + u, z = z0 + v, a = r(), b = r(), f = r(), p = Math.min(n - 1, (u / d) | 0), o = Math.min(n - 1, (v / d) | 0), s = u / d - p, t = v / d - o, q0 = L[o * W + p], q1 = L[o * W + p + 1], q2 = L[(o + 1) * W + p], q3 = L[(o + 1) * W + p + 1], w0 = (1 - s) * (1 - t), w1 = s * (1 - t), w2 = (1 - s) * t, w3 = s * t, mix = (h) => q0[h] * w0 + q1[h] * w1 + q2[h] * w2 + q3[h] * w3; if (!q0.ok || !q1.ok || !q2.ok || !q3.ok) continue;
      const near = w0 > 0.5 ? q0 : w1 > w2 && w1 > w3 ? q1 : w2 > w3 ? q2 : q3, id = layer === 'c' ? 'hollow_floor' : f < near.mix ? near.reg2 : near.reg, E = T[id].grass, C = RGB[id], wave = 0.5 + 0.5 * noise(x / 11 + 3, z / 11), spots = noise(x / 5.5 + 90, z / 5.5); let dn = mix('v') * (0.72 + 0.5 * wave + 0.35 * spots); if (E.n < 0.4) dn *= smooth(-0.05, 0.3, noise(x / 9, z / 9)) * 2.4; if (C.open) dn *= 1 - C.open * smooth(0.5, 0.72, mix('patch')); if (a > dn) continue; if (some && st.isClear(x, z, true)) continue;
      const y = layer === 'g' ? st.height(x, z) : mix('y'), nx = mix('nx'), ny = mix('ny'), nz = mix('nz'), fo = mix('forest'), rd = mix('road'), h = E.h * (0.55 + 0.62 * wave + 0.25 * b) * lerp(1, 0.8, fo) * lerp(0.45, 1, smooth(0.5, 4, rd)) * lerp(0.6, 1, smooth(0.1, 0.5, dn)); const o4 = k * 4; A[o4] = x; A[o4 + 1] = y; A[o4 + 2] = z; A[o4 + 3] = h; B[o4] = nx / ny; B[o4 + 1] = nz / ny; B[o4 + 2] = b * TAU; B[o4 + 3] = rank; if (y < lo) lo = y; if (y > hi) hi = y;
      const pt = smooth(0.4, 0.6, mix('patch') * 0.9 + (b - 0.5) * 0.35 + 0.05), tone = 0.86 + 0.24 * noise(x / 30 + 7, z / 30) + 0.16 * (f - 0.5), dry = clamp(0.5 + 0.8 * noise(x / 21, z / 21 + 60)), sn = mix('snow'), wet = mix('wet'); for (let c3 = 0; c3 < 3; c3++) { const base = lerp(C.a[c3], lerp(C.a[c3], C.b[c3], 0.3), pt); let tip = lerp(base * 1.35, C.tip[c3], 0.18 + 0.66 * dry * (1 - wet * 0.6)); tip = lerp(tip, [0.9, 0.94, 0.98][c3], sn * 0.7); R[o4 + c3] = clamp(base * 0.94 * tone) * 255; G[o4 + c3] = clamp(tip * tone * lerp(1, 0.86, fo)) * 255; } R[o4 + 3] = clamp((E.w / 0.02 - 0.4) / 1.4 + (b - 0.5) * 0.2) * 255; G[o4 + 3] = E.s * 255; k++;
    } while (step < 17) c.steps[step++] = k; }
    c.n = k; c.x = x0 + S / 2; c.z = z0 + S / 2; c.ball.center.set(c.x, k ? (lo + hi) / 2 + 0.4 : 0, c.z); c.ball.radius = Math.hypot(S * 0.72, k ? (hi - lo) / 2 : 0) + 1; for (const [q, at] of Object.entries(c.a)) { void q; at.clearUpdateRanges(); at.addUpdateRange(0, k * 4); at.needsUpdate = true; }
  }
  /** Keeps squares around the eye. `ms` = time it may use. */
  update(eye, layer, ms) {
    const S = this.size, R = this.R, cx = Math.floor(eye.x / S), cz = Math.floor(eye.z / S), N = Math.ceil(R / S) + 1, t0 = performance.now(); if (layer !== this.layer) { this.clear(); this.layer = layer; }
    for (const [k, c] of this.cells) if (Math.hypot(c.x - eye.x, c.z - eye.z) > R + S * 1.5) { this.cells.delete(k); this.free(c); }
    const order = this.order || (this.order = (() => { const o = []; for (let j = -N; j <= N; j++) for (let i = -N; i <= N; i++) o.push([i, j]); return o.sort((a, b) => Math.hypot(...a) - Math.hypot(...b)); })()); this.count = 0;
    for (const [i, j] of order) { const x = cx + i, z = cz + j, d = Math.hypot((x + 0.5) * S - eye.x, (z + 0.5) * S - eye.z); if (d > R + S * 0.71) continue; const k = (x + 4096) * 8192 + z + 4096; let c = this.cells.get(k); if (!c) { if (performance.now() - t0 > ms) continue; let J = this.job; if (J && J.k !== k) { if (Math.hypot((J.x + 0.5) * S - eye.x, (J.z + 0.5) * S - eye.z) < R + S * 0.7) continue; this.drop(); J = null; } if (!J) { const n = this.pool.pop() || this.make(); J = this.job = { k, x, z, c: n, go: this.sow(n, layer, x, z) }; } let q; do q = J.go.next(); while (!q.done && performance.now() - t0 < ms); if (!q.done) continue; c = J.c; this.job = null; this.cells.set(k, c); } const n = d < R * 0.42, u = c.m[n ? 0 : 1], w = Math.max(0, d - S * 0.71), t = clamp((w / R - 0.14) / 0.66), den = 1 - 0.66 * t * t * (3 - 2 * t), a = Math.min(c.n, c.first(den + 0.06)); c.m[0].visible = n && a > 0; c.m[1].visible = !n && a > 0; u.geometry.instanceCount = a; this.count += a; }
  }
  drop() { if (this.job) { this.free(this.job.c); this.job = null; } }
  free(c) { c.m[0].visible = c.m[1].visible = false; this.pool.push(c); }
  clear() { this.drop(); for (const c of this.cells.values()) this.free(c); this.cells.clear(); }
  refresh(x, z, r) { this.drop(); for (const [k, c] of this.cells) if (Math.hypot(c.x - x, c.z - z) < r + this.size) { this.cells.delete(k); this.free(c); } }
  dispose() { this.drop(); for (const c of [...this.pool, ...this.cells.values()]) for (const m of c.m) m.geometry.dispose(); this.mat.dispose(); }
}
