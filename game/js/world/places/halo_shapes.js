// Shapes for the Halo: skins with their own colour and shade at every point, seamless in both directions. Pure maths (runs in the worker).
import { S, mix } from './kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, sqrt, hypot, atan2, round, floor, lerp, clamp, sstep, noise } from './kit/mesh.js';
export { S, mix, V, TAU, PI, sin, cos, abs, min, max, sqrt, hypot, atan2, round, floor, lerp, clamp, sstep, noise };

export const rgb = (h) => { if (typeof h !== 'string') return h; const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
/** How finely round things are drawn: seg(36) pieces round a ring. The halo sets it, see halo_rings.js. */
export const FINE = { k: 1 }, seg = (n) => max(3, round(n * FINE.k));
/** f(u, v) -> [x, y, z]. o: wu, wv closed in u or v; col(u, v, p) -> [r, g, b]; ao(u, v, p) 0..1; flip; flat (hard facets); both; su, sv texture size in metres; one: [x, y] the same point of the texture everywhere, so that a surface has no joints and no grain; raw + v0: the texture starts at 0 + v0, for pieces that continue each other; swap: the grain runs along u; pl: the texture lies flat as seen from above; nrm. */
export function skin(B, s, nu, nv, f, o = {}) {
  B.use(o.one || o.raw ? { ...s, raw: true } : s); const W = nu + 1, P = []; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) P.push(f(i / nu, j / nv));
  const at = (i, j) => P[(o.wv ? (j + nv) % nv : clamp(j, 0, nv)) * W + (o.wu ? (i + nu) % nu : clamp(i, 0, nu))], sg = o.flip ? -1 : 1, su = o.su ?? 1, sv = o.sv ?? 1;
  const paint = (i, j) => { const p = P[j * W + i]; if (o.col) { const c = o.col(i / nu, j / nv, p); B.cr = clamp(c[0], 0, 255); B.cg = clamp(c[1], 0, 255); B.cb = clamp(c[2], 0, 255); } B.ca = o.ao ? 255 * clamp(o.ao(i / nu, j / nv, p)) : 255; return p; };
  if (o.flat) { for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const q = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], c = q.map(([a, b]) => P[b * W + a]); let n = V.cross(V.sub(c[2], c[0]), V.sub(c[3], c[1])); n = V.norm(n).map((k) => k * sg); const k = q.map(([a, b]) => { const p = paint(a, b); return B.v(p[0], p[1], p[2], n[0], n[1], n[2], a / nu * su, b / nv * sv); }); for (const [a, b, d] of [[0, 1, 2], [0, 2, 3]]) { const l = V.len(V.cross(V.sub(c[b], c[a]), V.sub(c[d], c[a]))); if (l > 1e-7) o.flip ? B.tri(k[a], k[d], k[b]) : B.tri(k[a], k[b], k[d]); } } return; }
  const b = B.k.n; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { let n; if (o.nrm) n = o.nrm(i / nu, j / nv); else { n = V.cross(V.sub(at(i + 1, j), at(i - 1, j)), V.sub(at(i, j + 1), at(i, j - 1))); if (V.len(n) < 1e-9) { const k = j < nv / 2 ? j + 1 : j - 1; n = V.cross(V.sub(at(i + 1, k), at(i - 1, k)), V.sub(at(i, k + 1), at(i, k - 1))); } n = V.norm(n); } const p = paint(i, j), g = o.nrm ? 1 : sg; B.v(p[0], p[1], p[2], n[0] * g, n[1] * g, n[2] * g, o.pl ? p[0] : o.one ? o.one[0] : o.swap ? j / nv * sv : i / nu * su, o.pl ? p[2] : o.one ? o.one[1] : o.swap ? i / nu * su : (o.v0 || 0) + j / nv * sv); }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = b + j * W + i, c = a + W; if (o.flip) { B.tri(a, c, a + 1); B.tri(a + 1, c, c + 1); } else { B.tri(a, a + 1, c); B.tri(a + 1, c + 1, c); } }
  B.ca = 255;
}
/** Pipe along f(t) with thickness r(t); k sides. up = which way its top looks. col(t, a), h = height of the section compared with its width. */
export function pipe(B, s, f, r, n, k, o = {}) {
  if (!o.flat && n > 3) n = seg(n);
  const Q = [], T = []; for (let i = 0; i <= n; i++) Q.push(f(i / n)); for (let i = 0; i <= n; i++) T.push(V.norm(V.sub(Q[min(n, i + 1)], Q[max(0, i - 1)]))); const up = o.up || [0, 1, 0], h = o.h ?? 1, L = V.len(V.sub(Q[n], Q[0]));
  skin(B, s, k, n, (u, v) => { const i = round(v * n), t = T[i], x = V.norm(V.cross(up, t)), y = V.cross(t, x), a = u * TAU, R = typeof r === 'function' ? r(v, a) : r, p = Q[i]; return [0, 1, 2].map((q) => p[q] + (x[q] * cos(a) + y[q] * sin(a) * h) * R); }, { wu: 1, col: o.col && ((u, v, p) => o.col(v, u * TAU, p)), ao: o.ao || ((u) => .68 + .32 * sin(u * TAU)), su: o.su ?? .6, sv: o.sv ?? L, flat: o.flat });
}
/** Closed stone, egg or bead: d(dir) -> radius factor. */
export function lump(B, s, c, r, nu, nv, o = {}) { if (FINE.k < 1) { nu = max(5, round(nu * .8)); nv = max(3, round(nv * .8)); } const R = Array.isArray(r) ? r : [r, r, r], y = o.yaw || 0; skin(B, s, nu, nv, (u, v) => { const a = u * TAU, b = v * PI, d = [sin(b) * sin(a), -cos(b), sin(b) * cos(a)], k = o.d ? o.d(d) : 1, x = d[0] * R[0] * k, z = d[2] * R[2] * k; return [c[0] + x * cos(y) + z * sin(y), c[1] + d[1] * R[1] * k, c[2] + z * cos(y) - x * sin(y)]; }, { wu: 1, col: o.col, ao: o.ao || ((u, v) => .5 + .5 * sstep(.1, .55, v)), su: o.su ?? 1, sv: o.sv ?? .5, flat: o.flat }); }
