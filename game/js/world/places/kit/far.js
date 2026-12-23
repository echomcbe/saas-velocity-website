// The far form of a village: what one sees of it from a dragon's back until the village itself is built. Nobody draws it. tools/map/bake_far.mjs films the finished
// village from all sides, keeps what can be seen, melts it down to about 10,000 triangles in one draw call and writes js/world/places/far/<id>.bin (and the list far/index.js).
// build.js asks baked(id) first when a far form is wanted; without a file everything goes on as before (the module's own far(), or none). After a change to a village: bake it again.
import { LAYERS } from './layers.js';
import { BAKED } from '../far/index.js';

const TILE = Object.values(LAYERS).reduce((a, l) => ((a[l[0]] = l[1]), a), []);
/** Reads the file of a place. null when there is none. */
export async function baked(id) {
  if (!BAKED.has(id)) return null; try { const a = await fetch(new URL('../far/' + id + '.bin', import.meta.url)); if (!a.ok) return null; return new Uint8Array(await new Response(a.body.pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()); } catch (e) { return null; }
}
/** Puts the baked form into the builder. All of it goes into the cut-out kind, so that soft edges of the ground, leaves and walls share a single draw call.
 *  File: length of the head (4 bytes), head as JSON {n corners, m indices, cards, S surfaces [layer, glow, phase, power], L lamps}, then planes of bytes, each as differences to the byte before:
 *  x y z low and high (1/32 m), normal as octahedron (2), colour (3), alpha, surface, leaf picture u v (2 x low and high, only the first `cards` corners), indices (how far behind the next new corner, low and high). */
export function farForm(B, raw) {
  const v = new DataView(raw.buffer, raw.byteOffset), hl = v.getUint32(0, true), F = JSON.parse(new TextDecoder().decode(raw.subarray(4, 4 + hl))), n = F.n; let o = 4 + hl; const plane = (k) => { const a = new Uint8Array(k); let q = 0; for (let i = 0; i < k; i++) a[i] = q = (q + raw[o++]) & 255; return a; }, wide = (k) => { const a = raw.subarray(o, o + k), b = raw.subarray(o + k, o + 2 * k), r = new Int16Array(k); o += 2 * k; let q = 0; for (let i = 0; i < k; i++) r[i] = q = (q + (a[i] | (b[i] << 8))) << 16 >> 16; return r; };
  const X = wide(n), Y = wide(n), Z = wide(n), NA = plane(n), NB = plane(n), CR = plane(n), CG = plane(n), CB = plane(n), CA = plane(n), SF = plane(n), U = wide(F.cards), W = wide(F.cards), IL = raw.subarray(o, o + F.m), IH = raw.subarray(o + F.m, o + 2 * F.m);
  const s = { layer: 'plaster', l: 0, c: [255, 255, 255], us: 1, k: 0, p: 0, j: 0, kind: 'leaf', sway: 0, raw: true, ph: 0 }, b = B.use(s), i0 = b.n;
  for (let i = 0; i < n; i++) { const q = F.S[SF[i]], x = X[i] / 32, y = Y[i] / 32, z = Z[i] / 32, t = 1 / (TILE[q[0]] || 3); let a = NA[i] / 32 - 1, c = NB[i] / 32 - 1, ny = 1 - Math.abs(a) - Math.abs(c); if (ny < 0) { const e = (1 - Math.abs(c)) * (a < 0 ? -1 : 1); c = (1 - Math.abs(a)) * (c < 0 ? -1 : 1); a = e; }
    B.tl = q[0]; B.tk = q[1]; B.tp = q[2]; B.ts = q[3]; B.cr = CR[i]; B.cg = CG[i]; B.cb = CB[i]; B.ca = CA[i]; if (i < F.cards) B.v(x, y, z, a, ny, c, U[i] / 1024, W[i] / 1024); else if (Math.abs(ny) > .7 * Math.hypot(a, ny, c)) B.v(x, y, z, a, ny, c, x * t, z * t); else B.v(x, y, z, a, ny, c, (Math.abs(a) > Math.abs(c) ? z : x) * t, y * t); }
  const I = new Uint32Array(F.m); let top = 0; for (let i = 0; i < F.m; i++) { const d = IL[i] | (IH[i] << 8); I[i] = i0 + top - d; if (!d) top++; } for (let i = 0; i < F.m; i += 3) b.tri(I[i], I[i + 1], I[i + 2]); for (const l of F.L) B.lamps.push([...l]);
}
