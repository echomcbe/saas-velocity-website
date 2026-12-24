/** Turns inside-out beads right: a small CLOSED loose piece (drop, spark, bead) whose faces point inward is lit from behind and looks like dark glass in the game, although the studio render does not care.
 *  Happens with closed shapes built with chicks.py grid(). Turned are ONLY pieces that are closed (every edge used by exactly two faces), smaller than `small` of the body and of negative volume; open blades, petals, wings,
 *  mouth insides, eye sockets and skins are never touched. Faces turn, and the normals turn with them. Call after weld(). Returns the number of pieces turned. */
export function outward(d, small = 0.2) {
  const list = d.getRoot().listMeshes().flatMap((m) => m.listPrimitives()).filter((p) => p.getIndices() && p.getAttribute('NORMAL')); let tall = 0; const v = [];
  for (const p of list) { const q = p.getAttribute('POSITION'), lo = q.getMin([]), hi = q.getMax([]); tall = Math.max(tall, Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2])); }
  let turned = 0;
  for (const p of list) { if (p.getMaterial()?.getAlphaMode() === 'BLEND' || /eye/i.test(p.getMaterial()?.getName() || '')) continue; const q = p.getAttribute('POSITION'), nr = p.getAttribute('NORMAL'), n = q.getCount(), ix = Uint32Array.from(p.getIndices().getArray()), P = new Float64Array(n * 3), id = new Uint32Array(n), key = new Map();
    for (let i = 0; i < n; i++) { q.getElement(i, v); P.set(v, i * 3); const k = v.map((x) => Math.round(x * 2e4)).join(); let t = key.get(k); if (t === undefined) key.set(k, t = key.size); id[i] = t; }
    const par = Uint32Array.from({ length: key.size }, (_, i) => i), root = (i) => { while (par[i] !== i) i = par[i] = par[par[i]]; return i; }; for (let i = 0; i < ix.length; i += 3) { par[root(id[ix[i + 1]])] = root(id[ix[i]]); par[root(id[ix[i + 2]])] = root(id[ix[i]]); }
    const parts = new Map(); for (let i = 0; i < ix.length; i += 3) { const r = root(id[ix[i]]); let a = parts.get(r); if (!a) parts.set(r, a = []); a.push(i); }
    const flipN = new Set(); let changed = false;
    for (const tri of parts.values()) { if (tri.length < 8 || tri.length > 6000) continue; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9], verts = new Set(), edges = new Map(); for (const i of tri) { for (let k = 0; k < 3; k++) { const x = ix[i + k]; verts.add(x); for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], P[x * 3 + a]); hi[a] = Math.max(hi[a], P[x * 3 + a]); } } const t = [0, 1, 2].map((k) => id[ix[i + k]]); if (t[0] === t[1] || t[1] === t[2] || t[0] === t[2]) continue; for (let k = 0; k < 3; k++) { const a = t[k], b = t[(k + 1) % 3], e = a < b ? a + ',' + b : b + ',' + a, o = edges.get(e) || [0, 0]; o[0]++; o[1] += a < b ? 1 : -1; edges.set(e, o); } }
      const size = Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]); if (size > small * tall || !edges.size || [...edges.values()].some((o) => o[0] !== 2 || o[1] !== 0)) continue;
      const c = lo.map((x, a) => (x + hi[a]) / 2); let vol = 0; for (const i of tri) { const [a, b, e] = [0, 1, 2].map((k) => { const x = ix[i + k]; return [P[x * 3] - c[0], P[x * 3 + 1] - c[1], P[x * 3 + 2] - c[2]]; }); vol += a[0] * (b[1] * e[2] - b[2] * e[1]) + a[1] * (b[2] * e[0] - b[0] * e[2]) + a[2] * (b[0] * e[1] - b[1] * e[0]); }
      if (Math.abs(vol) / 6 < 0.02 * (hi[0] - lo[0]) * (hi[1] - lo[1]) * (hi[2] - lo[2])) continue; // flat closed blades: which side is out cannot be told
      if (vol >= 0) continue;
      for (const i of tri) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; } changed = true; turned++;
      const face = new Map(); for (const i of tri) { const [a, b, e] = [0, 1, 2].map((k) => { const x = ix[i + k]; return [P[x * 3], P[x * 3 + 1], P[x * 3 + 2]]; }), u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [e[0] - a[0], e[1] - a[1], e[2] - a[2]], f = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; for (let k = 0; k < 3; k++) { const x = ix[i + k], o = face.get(x) || [0, 0, 0]; face.set(x, [o[0] + f[0], o[1] + f[1], o[2] + f[2]]); } }
      for (const [x, f] of face) { nr.getElement(x, v); if (v[0] * f[0] + v[1] * f[1] + v[2] * f[2] < 0) flipN.add(x); } }
    if (changed) p.getIndices().setArray(p.getIndices().getArray() instanceof Uint16Array ? Uint16Array.from(ix) : ix);
    for (const x of flipN) { nr.getElement(x, v); nr.setElement(x, [-v[0], -v[1], -v[2]]); } }
  return turned;
}
