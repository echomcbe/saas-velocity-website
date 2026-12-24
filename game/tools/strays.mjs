/** Stray bits of the far model (a triangle or two left over from thinning) float off when the body moves, because they hang on another bone than what they sat on.
 *  Every loose bit of at most `most` points, no longer than a tenth of the body and within 4 % of something bigger takes the bones of the nearest point there. P, J, W are flat arrays (3, 4, 4 per point), I the triangles; J and W are changed. Returns the number of bits tied. */
export function tieStrays(P, J, W, I, most = 12) {
  const n = P.length / 3, par = Int32Array.from({ length: n }, (_, i) => i), root = (i) => { while (par[i] !== i) i = par[i] = par[par[i]]; return i; };
  for (let i = 0; i < I.length; i += 3) { par[root(I[i + 1])] = root(I[i]); par[root(I[i + 2])] = root(I[i]); }
  const parts = new Map(); for (let i = 0; i < n; i++) { const r = root(i); let a = parts.get(r); if (!a) parts.set(r, a = []); a.push(i); }
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < n * 3; i++) { lo[i % 3] = Math.min(lo[i % 3], P[i]); hi[i % 3] = Math.max(hi[i % 3], P[i]); }
  const H = hi[1] - lo[1], big = []; for (const a of parts.values()) if (a.length > most) big.push(...a);
  let tied = 0;
  for (const a of parts.values()) { if (a.length > most) continue; const span = Math.max(...[0, 1, 2].map((k) => { const v = a.map((i) => P[i * 3 + k]); return Math.max(...v) - Math.min(...v); })); if (span > 0.1 * H) continue;
    let best = -1, d = (0.04 * H) ** 2; for (const i of a) for (const j of big) { const q = (P[i * 3] - P[j * 3]) ** 2 + (P[i * 3 + 1] - P[j * 3 + 1]) ** 2 + (P[i * 3 + 2] - P[j * 3 + 2]) ** 2; if (q < d) { d = q; best = j; } }
    if (best < 0) continue; for (const i of a) for (let k = 0; k < 4; k++) { J[i * 4 + k] = J[best * 4 + k]; W[i * 4 + k] = W[best * 4 + k]; } tied++; }
  return tied;
}
