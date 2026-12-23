// Bakes the 168 rings of the world into one mesh for the circle in the horns of Aeonyx (js/combat/fx/halo.js): node --import HOOK tools/halo_bake.mjs [near tris] [far tris]
// Run it again when ring designs have changed. HOOK resolves 'three' to vendor/ (see tools/names.mjs or any node test).
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
import { Jewel } from '../js/rings/designs/kit.js'; import { DESIGNS } from '../js/rings/designs/index.js';
const NM = process.env.NPM_DIR || '/tmp/claude-0/s/398885315569/scratchpad/npm/', { MeshoptEncoder: ENC, MeshoptSimplifier: SIM } = createRequire(NM + 'x.js')('meshoptimizer'); await ENC.ready; await SIM.ready;
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), [NEAR = 420, FAR = 110, VNEAR = 70] = process.argv.slice(2).map(Number);
const CLASSES = ['fire', 'earth', 'light', 'electric', 'poison', 'leaf', 'water', 'ice', 'sky', 'dark', 'magic', 'fairy'], all = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/dex.json'))).creatures.filter((c) => CLASSES.includes(c.cls) && !c.mythic && !c.bonus && !c.ringLike);
const seedOf = (id) => { let h = 7; for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };
const order = CLASSES.flatMap((k) => { const l = all.filter((c) => c.cls === k), n = l.filter((c) => !/_L[12]$/.test(c.id)).sort((a, b) => a.id < b.id ? -1 : 1).slice(0, 12); return [...n, ...l.filter((c) => /_L[12]$/.test(c.id)).slice(0, 2)].map((c) => c.id); });
if (order.length !== 168) console.log('WARNING: rings', order.length, CLASSES.map((k) => k + ' ' + order.filter((i) => i.startsWith(k)).length).join(', '));
/** joins equal corners, simplifies, throws the tiny parts away; gives lists of indices into the raw vertices */
function thin(G, goal, colour = 0.35) {
  const n = G.count, P = new Float32Array(G.p), A = new Float32Array(n * 5); for (let i = 0; i < n; i++) { A[i * 5] = (G.c[i * 4] / 255) ** 1.5; A[i * 5 + 1] = (G.c[i * 4 + 1] / 255) ** 1.5; A[i * 5 + 2] = (G.c[i * 4 + 2] / 255) ** 1.5; A[i * 5 + 3] = G.m[i * 4 + 2] / 255; A[i * 5 + 4] = G.k[i * 4] / 30; }
  const map = new Map(), re = new Uint32Array(n); for (let i = 0; i < n; i++) { const k = [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]].map((v) => Math.round(v * 900)).join() + '|' + [0, 1, 2].map((q) => G.c[i * 4 + q] >> 4).join() + '|' + G.k[i * 4]; let j = map.get(k); if (j === undefined) map.set(k, j = i); re[i] = j; }
  let ix = []; for (let i = 0; i < G.i.length; i += 3) { const a = re[G.i[i]], b = re[G.i[i + 1]], c = re[G.i[i + 2]]; if (a !== b && b !== c && a !== c) ix.push(a, b, c); } ix = new Uint32Array(ix); const w = [colour, colour, colour, colour, colour]; goal = Math.min(goal, ix.length / 3); if (!ix.length) return [ix, 0, 0];
  let [r, e] = SIM.simplifyWithAttributes(ix, P, 3, A, 5, w, null, goal * 3, 0.35, ['Prune', 'Permissive']);
  if (r.length > goal * 3.6) [r, e] = SIM.simplifySloppy(ix, P, 3, null, goal * 3, 0.5); return [r, e, ix.length / 3];
}
const V = { p: [], n: [], c: [], m: [], k: [], t: [] }, lists = { near: [], far: [], veil: [] }, info = [], raw = { near: 0 }; let worst = 0;
for (const [no, id] of order.entries()) {
  const j = new Jewel({ stage: 3, detail: 0.6, seed: seedOf(id) }), rec = all.find((c) => c.id === id); (DESIGNS[id] || Object.entries(DESIGNS).find(([k]) => k.startsWith(rec.cls))[1])(j); const S = j.solid, W = j.veil, use = new Map(), take = (G, i, tag) => { const key = tag + i; let v = use.get(key); if (v === undefined) { v = V.p.length / 4; use.set(key, v); V.p.push(G.p[i * 3], G.p[i * 3 + 1], G.p[i * 3 + 2], no); V.n.push(G.n[i * 3], G.n[i * 3 + 1], G.n[i * 3 + 2], 0); for (const q of 'cmk') for (let x = 0; x < 4; x++) V[q].push(G[q][i * 4 + x]); V.t.push(G.t[i * 2], G.t[i * 2 + 1]); } return v; };
  const before = V.p.length; const AO = shade(S); for (let i = 0; i < S.count; i++) S.c[i * 4 + 3] = AO[i];
  const [a, ea, na] = thin(S, NEAR), [b, eb] = thin(S, FAR, 0.15); for (const i of a) lists.near.push(take(S, i, 's')); for (const i of b) lists.far.push(take(S, i, 's'));
  let nv = 0; if (W.count) { const keep = []; for (let i = 0; i < W.i.length; i += 3) { const kd = W.k[W.i[i] * 4]; if (kd === 0 || kd === 1 || kd === 3) keep.push(W.i[i], W.i[i + 1], W.i[i + 2]); } if (keep.length) { const [q] = thin({ ...W, i: keep }, VNEAR, 0.05); for (const i of q) lists.veil.push(take(W, i, 'v')); nv = q.length / 3; } }
  let x = 0; for (let i = 0; i < S.p.length; i += 3) x = Math.max(x, Math.hypot(S.p[i], S.p[i + 1])); worst = Math.max(worst, x);
  const col = [0, 0, 0]; let ww = 0; for (const i of a) { const s = Math.max(...S.c.slice(i * 4, i * 4 + 3)) - Math.min(...S.c.slice(i * 4, i * 4 + 3)) + 8; ww += s; for (let q = 0; q < 3; q++) col[q] += S.c[i * 4 + q] * s; }
  info.push({ id, top: +x.toFixed(2), col: col.map((v) => Math.round(v / ww)) }); raw.near += na; if (process.env.TALK) console.log(id, 'raw', Math.round(na), 'near', a.length / 3, ea.toFixed(3), 'far', b.length / 3, eb.toFixed(3), 'veil', nv, 'verts', (V.p.length - before) / 4);
}
function shade(G) { // soft hollows: the sum of what stands close above a corner
  const n = G.count, o = new Uint8Array(n), C = 0.07, grid = new Map(), key = (x, y, z) => (Math.floor(x / C) + 64) * 16384 + (Math.floor(y / C) + 64) * 128 + Math.floor(z / C) + 64; for (let i = 0; i < n; i++) { const k = key(G.p[i * 3], G.p[i * 3 + 1], G.p[i * 3 + 2]); grid.set(k, (grid.get(k) || 0) + 1); }
  const mid = [...grid.values()].sort((a, b) => a - b)[grid.size >> 1] || 1; for (let i = 0; i < n; i++) { let s = 0; for (const d of [0.1, 0.18]) s += Math.min(1.5, (grid.get(key(G.p[i * 3] + G.n[i * 3] * d, G.p[i * 3 + 1] + G.n[i * 3 + 1] * d, G.p[i * 3 + 2] + G.n[i * 3 + 2] * d)) || 0) / mid); o[i] = 255 * Math.max(0.3, 1 - s * 0.26); } return o;
}
// ---- one file: head (json), then the packed blocks
const n = V.p.length / 4;
let big = 0; for (let i = 0; i < V.p.length; i++) if (i % 4 < 3) big = Math.max(big, Math.abs(V.p[i])); let tb = 0; for (const t of V.t) tb = Math.max(tb, Math.abs(t));
const joined = new Uint32Array(lists.near.concat(lists.far, lists.veil)), [remap, unique] = ENC.reorderMesh(joined, true, false), stride = 28, B = new DataView(new ArrayBuffer(unique * stride)), i8 = (v) => Math.max(-127, Math.min(127, Math.round(v * 127)));
for (let i = 0; i < n; i++) { const o = remap[i] * stride; if (remap[i] >= unique) continue; for (let q = 0; q < 3; q++) { B.setInt16(o + q * 2, Math.round((V.p[i * 4 + q] / big) * 32767), true); B.setInt8(o + 8 + q, i8(V.n[i * 4 + q])); } B.setInt16(o + 6, V.p[i * 4 + 3], true); for (let q = 0; q < 4; q++) { B.setUint8(o + 12 + q, Math.max(0, Math.min(255, Math.round(V.c[i * 4 + q])))); B.setUint8(o + 16 + q, Math.max(0, Math.min(255, Math.round(V.m[i * 4 + q])))); B.setUint8(o + 20 + q, Math.max(0, Math.min(255, Math.round(V.k[i * 4 + q])))); } B.setInt16(o + 24, Math.round((V.t[i * 2] / tb) * 32767), true); B.setInt16(o + 26, Math.round((V.t[i * 2 + 1] / tb) * 32767), true); }
const vb = ENC.encodeVertexBuffer(new Uint8Array(B.buffer), unique, stride), ib = ENC.encodeIndexBuffer(new Uint8Array(joined.buffer), joined.length, 4), head = Buffer.from(JSON.stringify({ v: 1, verts: unique, stride, big, tb, near: lists.near.length, far: lists.far.length, veil: lists.veil.length, vb: vb.length, ib: ib.length, rings: info })), pad = Buffer.alloc((4 - (head.length % 4)) % 4, 32), size = Buffer.alloc(4); size.writeUInt32LE(head.length + pad.length);
fs.writeFileSync(path.join(ROOT, 'assets/fx/halo.bin'), Buffer.concat([size, head, pad, vb, ib]));
console.log(order.length, 'rings,', Math.round(raw.near), 'triangles raw ->', lists.near.length / 3, 'near,', lists.far.length / 3, 'far,', lists.veil.length / 3, 'see-through,', unique, 'corners,', ((8 + head.length + vb.length + ib.length) / 1024).toFixed(0), 'KB, farthest point', worst.toFixed(2), 'big', big.toFixed(2), 'uv', tb.toFixed(1));
