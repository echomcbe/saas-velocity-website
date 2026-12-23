// Packs people for the game: node packp.mjs OUTDIR [--tris 18000] [--tex 1024] [--keep a,b] file.glb ...   A copy of tools/pack.mjs for figures of several parts; it does not touch data/models.json.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const NM = process.env.NPM_DIR || '/tmp/claude-0/s/398885315569/scratchpad/npm/', R = createRequire(NM + 'x.js'), { NodeIO } = R('@gltf-transform/core'), { ALL_EXTENSIONS, EXTMeshoptCompression } = R('@gltf-transform/extensions'), F = R('@gltf-transform/functions'), { MeshoptEncoder, MeshoptDecoder, MeshoptSimplifier } = R('meshoptimizer'), sharp = R('sharp');
const a = process.argv.slice(2), out = path.resolve(a.shift()); let tris = 18000, tex = 1024; const SMALL = 640; const files = []; while (a.length) { const x = a.shift(); if (x === '--tris') tris = +a.shift(); else if (x === '--tex') tex = +a.shift(); else files.push(x); }
await MeshoptEncoder.ready; await MeshoptDecoder.ready; await MeshoptSimplifier.ready; fs.mkdirSync(out, { recursive: true });
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }), tri = (p) => p.getIndices().getCount() / 3;
// Straps, buckles, rings and buttons keep every triangle (they would sink into the cloth); the big garments and the hair give way.
// Cloth directly under a strap, belt or button is locked, otherwise the coarser cloth would swallow it.
const Q = 0.014, cell = (x, y, z) => `${Math.floor(x / Q)},${Math.floor(y / Q)},${Math.floor(z / Q)}`;
function split(p, cells) {
  const pos = p.getAttribute('POSITION').getArray(), nor = p.getAttribute('NORMAL').getArray(), uv = p.getAttribute('TEXCOORD_0')?.getArray(), n = pos.length / 3, idx = new Uint32Array(p.getIndices().getArray()), up = new Uint32Array(n), id = new Map(), par = [];
  for (let i = 0; i < n; i++) { const k = `${pos[i * 3].toFixed(5)},${pos[i * 3 + 1].toFixed(5)},${pos[i * 3 + 2].toFixed(5)}`; let j = id.get(k); if (j === undefined) { j = par.length; id.set(k, j); par.push(j); } up[i] = j; }
  const root = (a) => { while (par[a] !== a) a = par[a] = par[par[a]]; return a; }; for (let i = 0; i < idx.length; i += 3) { const a = root(up[idx[i]]), b = root(up[idx[i + 1]]), c = root(up[idx[i + 2]]); par[b] = a; par[root(c)] = a; }
  const cnt = new Map(); for (let i = 0; i < idx.length; i += 3) { const r = root(up[idx[i]]); cnt.set(r, (cnt.get(r) || 0) + 1); }
  const keep = [], soft = []; for (let i = 0; i < idx.length; i += 3) (cnt.get(root(up[idx[i]])) < SMALL ? keep : soft).push(idx[i], idx[i + 1], idx[i + 2]);
  for (let i = 0; i < keep.length; i += 3) for (const [u, v] of [[1 / 3, 1 / 3], [0, 0], [1, 0], [0, 1], [0.5, 0.5], [0.5, 0], [0, 0.5]]) { const q = [0, 1, 2].map((c) => pos[keep[i] * 3 + c] * (1 - u - v) + pos[keep[i + 1] * 3 + c] * u + pos[keep[i + 2] * 3 + c] * v); for (let x = -1; x < 2; x++) for (let y = -1; y < 2; y++) for (let z = -1; z < 2; z++) cells.add(cell(q[0] + x * Q, q[1] + y * Q, q[2] + z * Q)); }
  return { pos, nor, uv, n, keep, soft };
}
function thin(d, p, want, err, { pos, nor, uv, n, keep, soft }, cells) {
  const goal = Math.max(want * 3 - keep.length, soft.length * 0.42); if (!soft.length || goal >= soft.length * 0.97) return;
  const at = new Float32Array(n * 5); for (let i = 0; i < n; i++) { at.set(nor.slice(i * 3, i * 3 + 3), i * 5); if (uv) { at[i * 5 + 3] = uv[i * 2]; at[i * 5 + 4] = uv[i * 2 + 1]; } }
  const lock = new Uint8Array(n); if (cells) for (let i = 0; i < n; i++) lock[i] = cells.has(cell(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2])) ? 1 : 0;
  const [r] = MeshoptSimplifier.simplifyWithAttributes(new Uint32Array(soft), new Float32Array(pos), 3, at, 5, [0.35, 0.35, 0.35, 0.2, 0.2], lock, Math.floor(goal / 3) * 3, err, []); const out = new Uint32Array(keep.length + r.length); out.set(keep); out.set(r, keep.length); p.setIndices(d.createAccessor().setType('SCALAR').setArray(out).setBuffer(d.getRoot().listBuffers()[0])); F.compactPrimitive?.(p);
}
for (const f of files) {
  const d = await io.read(f), root = d.getRoot(); await d.transform(F.weld()); let sum = 0, soft = 0; const P = []; for (const m of root.listMeshes()) for (const p of m.listPrimitives()) { const n = tri(p), k = p.getMaterial()?.getName(); sum += n; if (k === 'cloth' || k === 'hair' || k === 'gear') { soft += n; P.push([p, k]); } }
  const want = Math.min(1, Math.max(0.35, (tris - (sum - soft)) / soft)); // the face keeps every triangle; cloth and hair give way
  if (want < 0.98) { const cells = new Set(), W = P.map(([p]) => split(p, cells)); P.forEach(([p, k], i) => thin(d, p, Math.round(tri(p) * want), k === 'hair' ? 0.0045 : +(process.env.ERR || 0.002), W[i], k !== 'hair' && cells)); }
  await d.transform(F.prune({ keepLeaves: true, keepAttributes: true })); for (const t of root.listTextures()) { const slots = F.listTextureSlots(t), img = sharp(Buffer.from(t.getImage())), md = await img.metadata(), big = slots.includes('baseColorTexture'), cloth = t.listParents().some((q) => q.propertyType === 'Material' && /^(cloth|gear)$/.test(q.getName())), s = Math.min(md.width, big ? tex : cloth ? tex / 2 : tex / 2); t.setImage(new Uint8Array(await img.resize(s, s).webp({ quality: big ? 84 : 80, effort: 5, smartSubsample: true }).toBuffer())).setMimeType('image/webp'); }
  await d.transform(F.reorder({ encoder: MeshoptEncoder }), F.quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeTexcoord: 13, quantizeColor: 8, quantizeWeight: 8, quantizationVolume: 'scene' })); d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE });
  const o = path.join(out, path.basename(f)); await io.write(o, d); let n = 0; for (const m of root.listMeshes()) for (const p of m.listPrimitives()) n += tri(p); console.log(path.basename(f), sum, '->', Math.round(n), 'tris', (fs.statSync(o).size / 1e6).toFixed(2), 'MB');
}
