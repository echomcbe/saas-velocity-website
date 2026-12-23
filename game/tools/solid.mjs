// Finds small holes that a see-through part has dissolved into the skin of a packed creature, and closes them without a new build.
// node tools/solid.mjs assets/creatures/ID.glb ...          counts only, writes nothing
// node tools/solid.mjs --mend assets/creatures/ID.glb ...   closes them in the packed file
// Leave a creature alone whose own skin shall dissolve (a mark in ends=[...], or painted fur with ends): such files are named and only mended with --force.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const NM = process.env.NPM_DIR || '/tmp/claude-0/s/398885315569/scratchpad/npm/', R = createRequire(NM + 'x.js'), { NodeIO } = R('@gltf-transform/core'), { ALL_EXTENSIONS } = R('@gltf-transform/extensions'), { MeshoptEncoder, MeshoptDecoder } = R('meshoptimizer');
await MeshoptEncoder.ready; await MeshoptDecoder.ready; const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const a = process.argv.slice(2), mend = a.includes('--mend'), force = a.includes('--force'), here = path.dirname(fileURLToPath(import.meta.url));
/** true when the creature file asks for its own skin to dissolve: a mark (a bare name or K.m_...) in ends, or locks painted as fur */
function onPurpose(id) {
  const f = path.join(here, 'forge/creatures', id + '.py'); if (!fs.existsSync(f)) return false; const s = fs.readFileSync(f, 'utf8'), m = s.match(/wonder\(K[\s\S]*?ends=(\[[^\n]*)/); if (!m) return false;
  let d = 0, t = ''; for (const c of m[1]) { if (c === '[') d++; if (c === ']') d--; t += c; if (!d) break; } const bare = t.replace(/'[^']*'/g, '').replace(/\b(AIR|air|Air|\w+)\.fade\b/g, '').replace(/\([^()]*\)/g, '');
  return /K\.m_|lambda|\b[A-Za-z_]\w+\b(?!\s*\()/.test(bare.replace(/\b(for|in|if|else|range)\b/g, '')) || /\bK\.lock\(|\.mane\(|furmap/.test(s);
}
for (const file of a.filter((x) => !x.startsWith('--'))) {
  const id = path.basename(file, '.glb'), d = await io.read(file); let best = null;
  for (const me of d.getRoot().listMeshes()) for (const p of me.listPrimitives()) {
    const w = p.getAttribute('_WONDER'); if (p.getMaterial()?.getName() !== 'skin' || !w) continue; const pos = p.getAttribute('POSITION'), ix = p.getIndices(), n = pos.getCount(), up = new Int32Array(n), first = new Map(), v = [0, 0, 0];
    const top = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }; for (let i = 0; i < n; i++) { pos.getElement(i, v); const k = v.map((x) => Math.round(x * 2e4)).join(); up[i] = first.has(k) ? first.get(k) : (first.set(k, i), i); }
    const m = ix ? ix.getCount() : n, T = (i) => (ix ? ix.getScalar(i) : i); for (let i = 0; i < m; i += 3) { const r = top(T(i)); up[top(T(i + 1))] = r; up[top(T(i + 2))] = r; }
    const size = new Map(); for (let i = 0; i < m; i += 3) { const r = top(T(i)); size.set(r, (size.get(r) || 0) + 1); } const [root, tris] = [...size].sort((x, y) => y[1] - x[1])[0]; if (!best || tris > best.tris) best = { p, w, root, tris, top, T, m, n };
  }
  if (!best) { console.log(id, 'nothing dissolves here'); continue; }
  const e = [0, 0], soft = (i) => { best.w.getElement(i, e); return e[0] > 0.02; }; let open = 0; for (let i = 0; i < best.m; i += 3) if (best.top(best.T(i)) === best.root && [0, 1, 2].some((k) => soft(best.T(i + k)))) open++;
  const own = onPurpose(id); console.log(`${id}: ${open} of ${best.tris} triangles of the largest closed piece can dissolve${own ? '   (its file asks for its own skin or fur to dissolve: judge by eye)' : ''}`);
  if (mend && open && (!own || force)) { const w = best.w.clone(); best.p.setAttribute('_WONDER', w); for (let i = 0; i < best.n; i++) if (best.top(i) === best.root) { w.getElement(i, e); e[0] = 0; w.setElement(i, e); } await io.write(file, d); console.log(`${id}: closed`); }
}
