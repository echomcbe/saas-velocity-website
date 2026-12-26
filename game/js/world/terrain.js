// The land: loads the baked heights (assets/world, made by tools/worldbake.mjs), answers questions about them on the CPU,
// and draws them with a quadtree of patches that get finer near the camera. The GPU and heightAt() use the same smooth surface.
import * as THREE from 'three';
import { clamp, lerp, smooth, nextFrame } from '../util.js';
import * as Y from './layout.js';
import { LOOK } from './regions.js';
import { G, patch, Pass } from './gfx.js';
import { paintGround } from './ground.js';
import { relief, makeRelief, levelRelief, stoneAt, midGrass, roadLine, roadHalf, RELIEF_GLSL, TILE, TILE_LAYER } from './relief.js';

const W = Y.WORLD, IDS = Y.REGION_LIST.map((r) => r.id);
export class Land {
  async load(progress) {
    const [meta, buf] = await Promise.all([fetch('assets/world/world.json').then((r) => r.json()), fetch('assets/world/world.bin').then(async (r) => { if (!r.ok) throw new Error('no world.bin'); return new Uint8Array(await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); })]);
    progress(0.3); this.meta = meta; const N = this.N = meta.n, P = meta.parts, M = this.M = 1024;
    const un16 = (off, n, [lo, hi]) => { const o = new Float32Array(n * n), v = new Uint16Array(n * n), nn = n * n, s = (hi - lo) / 65535; for (let j = 0, k = 0; j < n; j++) for (let i = 0; i < n; i++, k++) { const z = (buf[off + k] << 8) | buf[off + nn + k], d = z & 1 ? -((z + 1) >> 1) : z >> 1; const p = i ? (j ? v[k - 1] + v[k - n] - v[k - n - 1] : v[k - 1]) : j ? v[k - n] : 0; o[k] = lo + (v[k] = p + d) * s; } return o; };
    const undelta = (off, n, ch) => { const o = new Uint8Array(n * ch); for (let c = 0; c < ch; c++) { let p = 0; for (let k = 0, q = off + c * n; k < n; k++) o[k * ch + c] = p = (p + buf[q + k]) & 255; } return o; };
    this.H = un16(P.h, N, meta.range); await nextFrame(); const cn = meta.cave.n; this.cave = { ...meta.cave, F: un16(P.cf, cn, meta.caveRange), C: un16(P.cc, cn, meta.caveRange) }; { // solid cells beside a cave carry on its floor, so that the edge of a tunnel never drops away
      const F = this.cave.F, C = this.cave.C, done = new Uint8Array(cn * cn); for (let k = 0; k < cn * cn; k++) done[k] = C[k] > F[k] ? 1 : 0; for (let ring = 2; ring < 5; ring++) for (let j = 1; j < cn - 1; j++) for (let i = 1; i < cn - 1; i++) { const k = j * cn + i; if (done[k]) continue; let sum = 0, m = 0; for (const o of [-1, 1, -cn, cn, -cn - 1, -cn + 1, cn - 1, cn + 1]) if (done[k + o] && done[k + o] < ring) { sum += F[k + o]; m++; } if (m) { F[k] = sum / m; C[k] = F[k] - 2; done[k] = ring; } } }
    this.id = undelta(P.id, M * M, 3); this.c1 = undelta(P.c1, M * M, 4); this.c2 = undelta(P.c2, M * M, 4); this.calm = P.calm === undefined ? null : undelta(P.calm, M * M, 1); progress(0.6); await nextFrame();
    for (const l of Y.LAKES) l.level = meta.lakes[l.id] ?? l.level; for (const v of Y.RIVERS) v.levels = meta.rivers[v.id]; for (const b of Y.BRIDGES) b.h = meta.bridges[b.id]; for (const s of Y.SPOTS) s.h = s.floor ?? meta.spots[s.id]; for (const r of Y.ROADS) { const q = meta.roads[r.id]; r.h = q.h; r.cave = q.cave; }
    // distance to the nearest road edge, 0..255 = -4..28 m
    const rd = this.road = new Uint8Array(N * N).fill(255), cell = this.cell = W / N;
    for (const r of Y.ROADS) { const n = r.cave < 0 ? r.pts.length - 1 : r.cave; for (let q = 0; q < n; q++) { const [ax, az] = r.pts[q], [bx, bz] = r.pts[q + 1], dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz || 1, R = 32; for (let j = Math.max(0, ((Math.min(az, bz) - R + W / 2) / cell) | 0); j <= Math.min(N - 1, (Math.max(az, bz) + R + W / 2) / cell); j++) { const z = (j + 0.5) * cell - W / 2 - az; for (let i = Math.max(0, ((Math.min(ax, bx) - R + W / 2) / cell) | 0); i <= Math.min(N - 1, (Math.max(ax, bx) + R + W / 2) / cell); i++) { const x = (i + 0.5) * cell - W / 2 - ax, t = clamp((x * dx + z * dz) / l2), d = (Math.hypot(x - dx * t, z - dz * t) - roadHalf(r) + 4) * 8, k = j * N + i; if (d < rd[k]) rd[k] = d < 0 ? 0 : d; } } } }
    makeRelief(this, this.calm); progress(0.75); await nextFrame();
    // coarser copies for far triangles, and lowest and highest point of every 32 m square for culling
    this.mips = [{ data: this.H, width: N, height: N }]; for (let n = N >> 1; n >= 32; n >>= 1) { const a = this.mips[this.mips.length - 1].data, p = n * 2, o = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) o[j * n + i] = this.mip(a, p, i, j); this.mips.push({ data: o, width: n, height: n }); }
    const mn = 256, ms = N / mn; this.mm = []; let lo = new Float32Array(mn * mn), hi = new Float32Array(mn * mn); for (let j = 0; j < mn; j++) for (let i = 0; i < mn; i++) this.range(i, j, ms, lo, hi, mn); this.mm.push([lo, hi, mn]); for (let n = mn >> 1; n >= 1; n >>= 1) { const a = lo, b = hi, p = n * 2; lo = new Float32Array(n * n); hi = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = j * 2 * p + i * 2; lo[j * n + i] = Math.min(a[k], a[k + 1], a[k + p], a[k + p + 1]); hi[j * n + i] = Math.max(b[k], b[k + 1], b[k + p], b[k + p + 1]); } this.mm.push([lo, hi, n]); }
    this.patches = new Map(); this.orig = new Map();
    const tex = (d, n, fmt, type, f, o = {}) => { const t = new THREE.DataTexture(d, n, n, fmt, type); Object.assign(t, { magFilter: f, minFilter: f, needsUpdate: true }, o); return t; }, lin = THREE.LinearFilter, near = THREE.NearestFilter;
    const mip = { minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true };
    this.tH = tex(this.H, N, THREE.RedFormat, THREE.FloatType, near, { minFilter: THREE.NearestMipmapNearestFilter, mipmaps: this.mips }); G.uHeight.value = this.tH; G.uHeightN.value = N;
    G.uCtrl1.value = tex(this.c1, M, THREE.RGBAFormat, THREE.UnsignedByteType, lin, mip); G.uCtrl2.value = tex(this.c2, M, THREE.RGBAFormat, THREE.UnsignedByteType, lin, mip);
    const id4 = new Uint8Array(M * M * 4); for (let k = 0; k < M * M; k++) { id4[k * 4] = this.id[k * 3]; id4[k * 4 + 1] = this.id[k * 3 + 1]; id4[k * 4 + 2] = this.id[k * 3 + 2]; id4[k * 4 + 3] = 255; } G.uId.value = tex(id4, M, THREE.RGBAFormat, THREE.UnsignedByteType, near);
    this.tRelA = tex(this.relA, M, THREE.RGBAFormat, THREE.UnsignedByteType, lin); this.tRelR = tex(this.relR, M, THREE.RGBAIntegerFormat, THREE.ShortType, near, { internalFormat: 'RGBA16I' });
    const cf = new Float32Array(cn * cn * 2); for (let k = 0; k < cn * cn; k++) { cf[k * 2] = this.cave.F[k]; cf[k * 2 + 1] = this.cave.C[k]; } this.tCave = tex(cf, cn, THREE.RGFormat, THREE.FloatType, near);
    // slim list for quick "is there a river here" questions
    this.water = new Map(); const S = this.wc = 32; for (const v of Y.RIVERS) for (let i = 0; i < v.pts.length - 1; i++) { const [ax, az] = v.pts[i], [bx, bz] = v.pts[i + 1], R = Math.max(v.widths[i], v.widths[i + 1]) / 2 + 6; for (let z = Math.floor((Math.min(az, bz) - R) / S); z <= Math.floor((Math.max(az, bz) + R) / S); z++) for (let x = Math.floor((Math.min(ax, bx) - R) / S); x <= Math.floor((Math.max(ax, bx) + R) / S); x++) { const k = x * 4096 + z; (this.water.get(k) || this.water.set(k, []).get(k)).push([v, i]); } }
    progress(0.9);
  }
  mip(a, p, i, j) { const k = j * 2 * p + i * 2, A = a[k], B = a[k + 1], C = a[k + p], D = a[k + p + 1]; return (A + B + C + D) * 0.1875 + Math.max(A, B, C, D) * 0.25; }
  range(i, j, ms, lo, hi, mn) { let l = 1e9, h = -1e9; for (let v = -1; v <= ms; v++) { const q = clamp(j * ms + v, 0, this.N - 1) * this.N; for (let u = -1; u <= ms; u++) { const y = this.H[q + clamp(i * ms + u, 0, this.N - 1)]; if (y < l) l = y; if (y > h) h = y; } } lo[j * mn + i] = l; hi[j * mn + i] = h; }
  /** Height of the open ground, with mounds, stones, wheel ruts and ditches. */
  height(x, z) { return this.base(x, z) + relief(this, x, z); }
  /** Grass in the middle strip of a dirt road, 0..1; the ground is painted green by the same numbers. */
  midGrass(x, z) { return midGrass(this, x, z); }
  /** 0 = no stone in the turf here .. 1 = the top of a big one. */
  stoneAt(x, z) { return stoneAt(this, x, z); }
  /** Metres from the edge of the nearest road, its half width and roughness: {d, hw, k}. The same object every time. */
  roadLine(x, z) { return roadLine(this, x, z); }
  /** The smooth land without its small unrest. */
  base(x, z) {
    const N = this.N, H = this.H, px = clamp(x / W + 0.5, 0.0005, 0.9995) * N, pz = clamp(z / W + 0.5, 0.0005, 0.9995) * N, i = px | 0, j = pz | 0, u = px - i - 0.5, v = pz - j - 0.5;
    const a0 = 0.5 * (0.5 - u) * (0.5 - u), a1 = 0.75 - u * u, a2 = 0.5 * (0.5 + u) * (0.5 + u), b0 = 0.5 * (0.5 - v) * (0.5 - v), b1 = 0.75 - v * v, b2 = 0.5 * (0.5 + v) * (0.5 + v), k = j * N + i, m = k - N, n = k + N;
    return (H[m - 1] * a0 + H[m] * a1 + H[m + 1] * a2) * b0 + (H[k - 1] * a0 + H[k] * a1 + H[k + 1] * a2) * b1 + (H[n - 1] * a0 + H[n] * a1 + H[n + 1] * a2) * b2;
  }
  /** Floor and ceiling of Hollowdeep here, or false. out = [floor, ceiling] */
  hollow(x, z, out) {
    const c = this.cave, u = (x - c.x) / c.cell - 0.5, v = (z - c.z) / c.cell - 0.5; if (u < 0 || v < 0 || u >= c.n - 1 || v >= c.n - 1) return false; const i = u | 0, j = v | 0, p = u - i, q = v - j, k = j * c.n + i, L = (A) => (A[k] * (1 - p) + A[k + 1] * p) * (1 - q) + (A[k + c.n] * (1 - p) + A[k + c.n + 1] * p) * q;
    out[1] = L(c.C); if (out[1] <= 0) return false; out[0] = L(c.F); return out[1] > out[0] + 0.05;
  }
  ctrl(A, ch, x, z) { const M = this.M, u = clamp((x / W + 0.5) * M - 0.5, 0, M - 1.01), v = clamp((z / W + 0.5) * M - 0.5, 0, M - 1.01), i = u | 0, j = v | 0, p = u - i, q = v - j, k = (j * M + i) * 4 + ch, r = M * 4; return ((A[k] * (1 - p) + A[k + 4] * p) * (1 - q) + (A[k + r] * (1 - p) + A[k + r + 4] * p) * q) / 255; }
  regionId(x, z) { const M = this.M, i = clamp(((x / W + 0.5) * M) | 0, 0, M - 1), j = clamp(((z / W + 0.5) * M) | 0, 0, M - 1); return IDS[this.id[(j * M + i) * 3]]; }
  /** Metres from the edge of the nearest road, up to 28. Negative on the road. */
  roadAt(x, z) { const N = this.N, u = clamp((x / W + 0.5) * N - 0.5, 0, N - 1.01), v = clamp((z / W + 0.5) * N - 0.5, 0, N - 1.01), i = u | 0, j = v | 0, p = u - i, q = v - j, k = j * N + i, R = this.road; return ((R[k] * (1 - p) + R[k + 1] * p) * (1 - q) + (R[k + N] * (1 - p) + R[k + N + 1] * p) * q) / 8 - 4; }

  // ---- Levelled ground for building ----
  setPatch(id, p) { const old = this.patches.get(id); if (p) this.patches.set(id, p); else if (!this.patches.delete(id)) return null; const a = old || p, b = p || old; const M = (q) => q.r + (q.blend ?? Math.max(8, q.r * 0.6)) + 10; return this.rework(Math.min(a.x - M(a), b.x - M(b)), Math.max(a.x + M(a), b.x + M(b)), Math.min(a.z - M(a), b.z - M(b)), Math.max(a.z + M(a), b.z + M(b))); }
  rework(x0, x1, z0, z1) {
    const N = this.N, c = this.cell, i0 = clamp(Math.floor((x0 + W / 2) / c), 1, N - 2), i1 = clamp(Math.ceil((x1 + W / 2) / c), 1, N - 2), j0 = clamp(Math.floor((z0 + W / 2) / c), 1, N - 2), j1 = clamp(Math.ceil((z1 + W / 2) / c), 1, N - 2);
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const k = j * N + i; let h = this.orig.get(k); const first = h === undefined; if (first) h = this.H[k]; let t = h; const x = (i + 0.5) * c - W / 2, z = (j + 0.5) * c - W / 2; for (const p of this.patches.values()) { const d = Math.hypot(x - p.x, z - p.z) - p.r - c * 1.5, b = p.blend ?? Math.max(8, p.r * 0.6); if (d < b) t = lerp(p.y, t, smooth(0, b, d)); } if (t !== h) { if (first) this.orig.set(k, h); } else if (!first) this.orig.delete(k); this.H[k] = t; }
    const box = { i0, i1, j0, j1 }; let a = i0, b = i1, e = j0, f = j1; for (let l = 1; l < 4; l++) { a >>= 1; b >>= 1; e >>= 1; f >>= 1; const m = this.mips[l], p = this.mips[l - 1]; for (let j = e; j <= f; j++) for (let i = a; i <= b; i++) m.data[j * m.width + i] = this.mip(p.data, p.width, i, j); }
    const [lo, hi, mn] = this.mm[0], ms = N / mn; for (let j = Math.floor(j0 / ms); j <= j1 / ms; j++) for (let i = Math.floor(i0 / ms); i <= i1 / ms; i++) this.range(i, j, ms, lo, hi, mn); const e2 = levelRelief(this, this.patches.values(), x0, x1, z0, z1), o2 = this.dirtyR; this.dirtyR = o2 ? { i0: Math.min(e2.i0, o2.i0), i1: Math.max(e2.i1, o2.i1), j0: Math.min(e2.j0, o2.j0), j1: Math.max(e2.j1, o2.j1) } : e2;
    this.dirty = this.dirty ? { i0: Math.min(i0, this.dirty.i0), i1: Math.max(i1, this.dirty.i1), j0: Math.min(j0, this.dirty.j0), j1: Math.max(j1, this.dirty.j1) } : box; return box;
  }
  /** Sends levelled ground to the GPU. */
  flush(r) {
    const d = this.dirty; if (!d) return false; this.dirty = null;
    for (let l = 0; l < 4; l++) { const m = this.mips[l], a = d.i0 >> l, b = d.i1 >> l, e = d.j0 >> l, f = d.j1 >> l, w = b - a + 1, h = f - e + 1, s = new Float32Array(w * h); for (let j = 0; j < h; j++) s.set(m.data.subarray((e + j) * m.width + a, (e + j) * m.width + a + w), j * w); const t = new THREE.DataTexture(s, w, h, THREE.RedFormat, THREE.FloatType); t.needsUpdate = true; r.copyTextureToTexture(t, this.tH, null, new THREE.Vector2(a, e), 0, l); t.dispose(); }
    const e = this.dirtyR; this.dirtyR = null; if (e) for (const [A, T, C, fmt, type, inf] of [[this.relA, this.tRelA, Uint8Array, THREE.RGBAFormat, THREE.UnsignedByteType, null], [this.relR, this.tRelR, Int16Array, THREE.RGBAIntegerFormat, THREE.ShortType, 'RGBA16I']]) { const w = e.i1 - e.i0 + 1, h = e.j1 - e.j0 + 1, s = new C(w * h * 4); for (let j = 0; j < h; j++) s.set(A.subarray(((e.j0 + j) * this.M + e.i0) * 4, ((e.j0 + j) * this.M + e.i0 + w) * 4), j * w * 4); const t = new THREE.DataTexture(s, w, h, fmt, type); if (inf) t.internalFormat = inf; t.needsUpdate = true; r.copyTextureToTexture(t, T, null, new THREE.Vector2(e.i0, e.j0)); t.dispose(); } if (e) this.relevel?.();
    this.fields?.(r, d); return true;
  }
}

// ---- Maps made on the GPU at the start ---------------------------------------------------
export function makeFields(r, land) {
  const N = land.N, M = 1024, rt = (n, o) => new THREE.WebGLRenderTarget(n, n, { depthBuffer: false, magFilter: THREE.LinearFilter, minFilter: THREE.LinearFilter, ...o });
  const nrm = rt(N, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, anisotropy: 4 }), fld = rt(N, { type: THREE.HalfFloatType, format: THREE.RedFormat });
  const pn = new Pass(/* glsl */`void main(){ vec2 xz=(vUv-.5)*uWorld; ivec2 i=ivec2(gl_FragCoord.xy),m=ivec2(int(uHeightN)-1);
    #define TT(a,c) texelFetch(uHeight,clamp(i+ivec2(a,c),ivec2(0),m),0).r
    float s=uWorld/uHeightN, l=TT(-1,0),r=TT(1,0),u=TT(0,-1),d=TT(0,1),h=TT(0,0); vec2 g=vec2(l-r,u-d)*.375+(vec2(TT(-1,-1)-TT(1,-1),TT(-1,-1)-TT(-1,1))+vec2(TT(-1,1)-TT(1,1),TT(1,-1)-TT(1,1)))*.0625; vec3 n=normalize(vec3(g.x/s,1.,g.y/s));
    float ao=0.; for(int k=1;k<5;k++){ float dif=(Hb(xz,k)*.9+.1*h-h)/(s*exp2(float(k))); ao+=clamp(dif,-.12,.7); } float cv=(h-Hb(xz,3))*.085+(h-Hb(xz,4))*.04+(h-Hb(xz,2))*.10; gl_FragColor=vec4(n.xz*.5+.5,clamp(1.-ao*.42,.25,1.),clamp(.5+cv,0.,1.)); }`); // alpha: .5 = even, less = hollow, more = crest
  const pf = new Pass(`void main(){ gl_FragColor=vec4(texelFetch(uHeight,ivec2(gl_FragCoord.xy),0).r,0.,0.,1.); }`);
  land.fields = (r2, d) => { for (const [p, t] of [[pn, nrm], [pf, fld]]) { t.scissorTest = !!d; if (d) t.scissor.set(d.i0 - 2, d.j0 - 2, d.i1 - d.i0 + 5, d.j1 - d.j0 + 5); else t.scissor.set(0, 0, N, N); p.render(r2, t); } };
  land.fields(r); G.uNrm.value = nrm.texture; G.uField.value = fld.texture;
  const hex = (h) => new THREE.Color(h), R = Y.REGION_LIST.map((q) => LOOK[q.id]), pal = (f) => ({ value: R.map(f) });
  const arr = new THREE.WebGLArrayRenderTarget(M, M, 7, { depthBuffer: false, magFilter: THREE.LinearFilter, minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true }); land.tLand = arr.texture; // all maps of the land in one texture: the ground may use sixteen, and light and shade need many of them
  const cp = new Pass('uniform sampler2D tS; void main(){ gl_FragColor=texelFetch(tS,ivec2(gl_FragCoord.xy),0); }', { tS: { value: null } }), copy = (t, layer) => { cp.u.tS.value = t; cp.render(r, arr, layer); }; copy(G.uCtrl1.value, 3); copy(G.uCtrl2.value, 4); copy(land.tRelA, 5); copy(G.uId.value, 6); land.relevel = () => copy(land.tRelA, 5);
  [['uPalA', (q) => hex(q.a[0])], ['uPalB', (q) => hex(q.b[0])], ['uPalR', (q) => hex(q.rock[0])]].forEach(([key, f], layer) => {
    const p = new Pass(/* glsl */`uniform vec4 uP[17]; vec4 at(ivec2 i){ vec4 t=texelFetch(uSkyMap,clamp(i,ivec2(0),ivec2(1023)),0); return mix(uP[int(t.r*255.+.5)],uP[int(t.g*255.+.5)],min(t.b*2.008,1.)); }
      void main(){ vec2 xz=(vUv-.5)*uWorld; vec2 w=xz+(textureLod(uNoise,xz*.0031,0.).rg-.5)*84.+(textureLod(uNoise,xz*.013,0.).rg-.5)*34.; vec2 q=wuv(w)*1024.-.5,f=fract(q); ivec2 i=ivec2(floor(q)); vec4 c=mix(mix(at(i),at(i+ivec2(1,0)),f.x),mix(at(i+ivec2(0,1)),at(i+ivec2(1,1)),f.x),f.y);
      vec4 n=textureLod(uNoise,xz*.0019,0.); c.rgb*=mix(vec3(1.10,1.02,.86),vec3(.88,1.,1.04),smoothstep(.35,.65,n.r)); c*=.86+.28*n.g; gl_FragColor=sqrt(clamp(c,0.,1.)); }`, { uP: pal((q) => { const c = f(q), s = hex((q.far || q.a)[0]); return new THREE.Vector4(c.r, c.g, c.b, [s.r, s.g, s.b][layer]); }), uSkyMap: { value: G.uId.value } });
    p.render(r, arr, layer); const t = rt(512, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); p.render(r, t); p.dispose(); G[key].value = t.texture; // the water reads a small copy
  });
}

const IDS_BLOOM = Y.REGION_LIST.findIndex((q) => q.id === 'bloomvale'), IDS_MOOR = Y.REGION_LIST.findIndex((q) => q.id === 'duskmoor');
export const TERRAIN_GLSL = RELIEF_GLSL + /* glsl */`
uniform mediump sampler2DArray uTex;
uniform vec4 uLay[17],uPar[17],uExt[17],uCli[17]; uniform vec4 uPathC[17]; uniform vec3 uSandC[17],uCanC[17],uFlo[34]; uniform vec4 uIce,uCrater; uniform vec3 uSkyL; uniform float uNoGrain; uniform float uTreeD;
float gRough,gAO,gSun,gK; vec3 gEmis,gN;
vec2 turn(vec2 n){ return vec2(n.x*.82+n.y*.57,n.y*.82-n.x*.57); }
/* a ground picture in two sizes, turned against each other and mixed in patches, so that no square is seen twice */
uniform vec4 uStep[16];
/* the last steps of the player: x = how deep (minus) or the pushed up rim (plus), yz = slope of the edge */ vec3 prints(vec2 p){ vec3 r=vec3(0.); for(int i=0;i<16;i++){ vec4 s=uStep[i]; vec2 q=p-s.xy; if(dot(q,q)<.07){ float k=length(s.zw); if(k<.02) continue; vec2 f=s.zw/k; float a=dot(q,f),b=dot(q,vec2(f.y,-f.x)),w=.060+.014*smoothstep(-.03,.08,a)-.014*exp(-pow((a+.035)*22.,2.)),e=pow(abs(a)/.150,2.6)+pow(abs(b)/w,2.); float in1=smoothstep(1.25,.70,e),rim=smoothstep(.95,1.5,e)*smoothstep(3.2,1.6,e); r.x=mix(r.x,-1.,in1*k); r.x+=rim*k*(1.-in1); r.yz+=normalize(q+1e-4)*k*(smoothstep(.35,1.,e)*smoothstep(1.6,1.,e)*-.95+smoothstep(1.4,2.,e)*smoothstep(3.4,2.2,e)*.45); } } return r; }
vec4 gt(float l,vec2 p,float f){ vec4 a=texture(uTex,vec3(p*.23,l)); vec2 q=vec2(p.x*.82-p.y*.57,p.x*.57+p.y*.82);
  #if DETAIL>0
  vec4 b=texture(uTex,vec3(q*.151+.37,l)); b.ba=turn(b.ba*2.-1.)*.5+.5; a=mix(a,b,smoothstep(.3,.7,gK+(b.g-a.g)*.6));
  #endif
  if(f>.01||DETAIL<1){ vec4 c=texture(uTex,vec3(q*.043+.71,l)); c.ba=turn(c.ba*2.-1.)*.5+.5; a=mix(a,c,max(f*.74,.25*float(1-DETAIL))); } return a; }
vec4 tile(vec2 p){ return texture(uTex,vec3(p/TILE_M,TILE_L)); }
#define BLOOM ${IDS_BLOOM}
#define MOOR ${IDS_MOOR}
vec4 terrain(vec3 P,float dist){
  vec2 xz=P.xz; vec4 nt=Nt(xz); vec3 N=Nd(nt),Ng=N; gAO=nt.b; gEmis=vec3(0.); gSun=1.; float px=length(fwidth(xz));
  vec4 a=texture2D(uNoise,xz*.0047),b=texture2D(uNoise,xz*.037),c=texture2D(uNoise,xz*.0113),d=texture2D(uNoise,xz.yx*.19+.31);
  gK=b.g*.7+d.r*.3; float cu=nt.a*2.-1.,crest=smoothstep(.06,.55,cu+(b.r-.5)*.25),hollow=smoothstep(.06,.55,-cu+(b.r-.5)*.25);
  // small unrest of the ground: mounds, stones, slabs, ripples, ruts and ditches
  reliefOpen(xz); vec4 t=tile(xz); float big=tile(reliefB(xz)).r; vec3 rl=roadLine(xz); float h0=reliefMix(t,big,rl),near=smoothstep(190.,60.,dist);
  if(near>0.){ float e=max(.11,px*1.2); vec2 ex=xz+vec2(e,0.),ez=xz+vec2(0.,e); vec2 gr=vec2(reliefMix(tile(ex),tile(reliefB(ex)).r,roadLine(ex))-h0,reliefMix(tile(ez),tile(reliefB(ez)).r,roadLine(ez))-h0)/e*near; N=normalize(vec3(N.x/N.y-gr.x,1.,N.z/N.y-gr.y)); gAO*=mix(1.,clamp(1.+h0*1.5,.5,1.06)*(1.-.45*smoothstep(0.,.07,t.g)*smoothstep(.2,.08,t.g)*step(.02,rA.y)*stoneG(big)),near); }
  #if DETAIL>0
  if(dist<60.&&uSunDir.y>.02){ vec2 sd=uSunDir.xz/max(length(uSunDir.xz),.02); float ty=uSunDir.y/max(length(uSunDir.xz),.02),s=.16,m=0.; for(int k=0;k<5;k++){ vec2 q=xz+sd*s; m=max(m,(reliefMix(tile(q),big,roadLine(q))-h0-s*ty)/(.035+.07*s)); s=s*1.7+.05; } gSun=1.-.88*clamp(m,0.,1.)*smoothstep(60.,30.,dist); }
  #endif
  vec2 w=xz+(b.rg-.5)*22.+(a.ba-.5)*46.+(d.rg-.5)*2.6; vec4 it=texelFetch(uLand,ivec3(ivec2(clamp(wuv(w),0.,.9999)*1024.),6),0); it.b=min(it.b*2.008,1.); /* the baker writes the share of the second region as 0 to 127 */ float rn0=clamp((c.r*.34+b.g*.26+d.g*.20+t.r*.20-.5)*2.9+.5+(d.a-.5)*.24,.02,.98),rnd=it.r>it.g?1.-rn0:rn0,bd=it.b-rnd,wd=min(.30,min(it.b,1.-it.b)*1.1)+.001,bs=smoothstep(-wd,wd,bd),ow=bd>0.?1.-bs:bs,ed=1.-2.*ow; int ia=int(it.r*255.+.5),ib=int(it.g*255.+.5),id=bd>0.?ib:ia,ic=bd>0.?ia:ib; if(ia==ib) ow=0.; // two regions meet in a ragged line; what can be mixed is mixed over a wider band
  vec4 L=uLay[id],K=uPar[id]; vec4 c1=texture(uLand,vec3(wuv(xz+(b.rg-.5)*9.+(d.rg-.5)*2.4),3.)),c2=texture(uLand,vec3(wuv(xz+(b.gb-.5)*12.+(d.gr-.5)*3.),4.)); float green=mix(uPar[ia].z,uPar[ib].z,bs),mix2=(d.g-.5)*.34+(t.r-.5)*.30; // breaks every border at 0.2 to 2 m
  vec4 pA=texture(uLand,vec3(wuv(xz),0.)),pB=texture(uLand,vec3(wuv(xz),1.)),pR=texture(uLand,vec3(wuv(xz),2.)); vec3 cA=pA.rgb,cB=pB.rgb,cR=pR.rgb,cF=vec3(pA.a,pB.a,pR.a); cF*=cF; vec4 pth=mix(uPathC[ia],uPathC[ib],bs); float fst=pth.w,turf=max(green,fst); cA*=cA; cB*=cB; cR*=cR; float f=smoothstep(12.,75.,dist),far=smoothstep(260.,900.,dist);
  vec4 dA=gt(L.x,xz,f),dB=gt(L.y,xz,f); if(ow>.01){ vec4 M=uLay[ic]; dA=mix(dA,gt(M.x,xz,f),ow); dB=mix(dB,gt(M.y,xz,f),ow); } float pw0=.13+.17*smoothstep(150.,900.,dist); float dry=abs(L.y-10.)<.5?1.:0.; float pm=smoothstep(.50-pw0,.50+pw0,c2.r*.85+.04+(dB.g-dA.g)*.5*(1.-dry)+(b.a-.5)*.35+mix2+dry*(hollow*.55-crest*.60-.24-.8*smoothstep(.05,.16,1.-Ng.y))); /* dry cracks: only on the flat floor of the hollows, never on a dune */ vec4 g=mix(dA,dB,pm); vec3 col=mix(cA,cB,pm)*mix(vec3(.30,.34,.38),vec3(1.62,1.60,1.52),g.r); gRough=.95;
  // slow drift of colour over 20 to 60 m, wet dark hollows, bleached crests
  col*=mix(vec3(1.16,1.03,.80),vec3(.82,1.,1.10),smoothstep(.36,.64,c.g*.65+a.b*.35))*mix(.80,1.20,smoothstep(.3,.7,c.r*.6+b.r*.4)); float st=1.-Ng.y;
  col*=mix(vec3(1.),mix(vec3(.80,.78,.78),vec3(.62,.80,.50),green),hollow*.85); col*=mix(vec3(1.),vec3(1.26,1.14,.88),crest*.75); float lush=smoothstep(.12,.55,c1.b+(b.g-.5)*.3)*green; col*=mix(vec3(1.),vec3(.66,.98,.48),lush*.7); col*=mix(1.,.72+.5*t.r,near*step(.01,rA.x)*.8);
  // standing grass goes on into the distance as colour: ripe on crowns and sunny sides, olive in the hollows
  if(fst>.01){ float low=smoothstep(-.04,.30,-cu+(b.r-.5)*.22),sun=clamp(dot(N.xz,vec2(.55,.45))*2.2+crest*.55+(c.r-.5)*1.5-low*.45+.45,0.,1.); float sw=fst*mix(.40,1.,smoothstep(14.,80.,dist))*(1.-.75*smoothstep(.25,.7,c1.r))*(1.-smoothstep(.35,.8,c1.a))*(1.-c1.g)*smoothstep(.36,.12,st)*(1.-.85*low)*(1.-.75*lush)*mix(.42,1.,smoothstep(.36,.56,c.b*.45+a.b*.35+sun*.25+(d.b-.5)*.10));
    vec3 ripe=mix(cF*vec3(.66,.74,.60),cF*vec3(1.12,1.10,1.22),sun); ripe=mix(ripe,cF*vec3(.94,.60,.40),smoothstep(.56,.76,c.g*.6+a.r*.4+(b.b-.5)*.2)*.55); col=mix(col,ripe*(.40+1.15*g.r)*mix(.86,1.12,b.b),sw); } // pale straw on the crowns, olive on the shady side, a russet drift here and there
  // stony earth on crests and where the slope begins to tear
  { float gm=smoothstep(.50,.72,crest*.42+c1.a*.55+smoothstep(.05,.17,st)*.42+(b.b-.5)*.55+mix2*.8-hollow*.4); if(gm>.01){ vec4 l=gt(4.,xz,f); vec3 ec=mix(cR,mix(cA,vec3(.24,.18,.115),.55),.5); col=mix(col,ec*(.36+1.25*l.r)*mix(.85,1.12,b.g),gm*.82); g=mix(g,l,gm*.8); } }
  // a third earth in patches: copper soil, sulphur, silver lichen
  { vec4 X=uExt[id]; float xk=floor(X.w*.01),xs=X.w-xk*100.; if(xs>.01){ float xm=smoothstep(.46,.64,c.r*.5+b.r*.22+a.g*.28+(g.g-.5)*.14+mix2*.35)*xs*ed; if(xm>.01){ vec4 l=gt(xk,xz,f); col=mix(col,X.rgb*(.34+1.28*l.r)*mix(.8,1.16,b.g),xm); g=mix(g,l,xm*.8); } } }
  // forest floor; fallen leaves lie in the hollows between the mounds
  if(c1.r>.03){ float fm=smoothstep(.25,.75,c1.r+(b.r-.5)*.5+mix2*.6); vec4 l=gt(2.,xz,f); float ms=smoothstep(.34,.54,c.g*.7+b.g*.3+hollow*.10-crest*.06); vec4 mo=gt(13.,xz,f); vec3 lc=mix(vec3(.13,.082,.036)*(.4+1.3*l.r),mix(vec3(.070,.115,.034),vec3(.150,.205,.055),b.r*.6+mo.g*.4)*(.45+1.2*mo.r),ms); l=mix(l,mo,ms); /* moss carpets with leaf litter between them */ col=mix(col,lc,fm*.72); g=mix(g,l,fm*.7); float lv=fm*smoothstep(.52,.34,t.r+(d.b-.5)*.2-hollow*.12)*near; col=mix(col,mix(vec3(.30,.13,.035),vec3(.24,.19,.05),d.g)*(.35+1.25*l.r),lv*.75); }
  // Bloomvale: petals blown together under the pink trees and along the hollows, a breath of rose and lilac on the crowns
  float bw=(ia==BLOOM?1.-bs:0.)+(ib==BLOOM?bs:0.);
  if(bw>.01){ float dr=c1.r*.72+hollow*.34+(a.b-.5)*1.1+(c.g-.5)*.9+(b.r-.5)*.35; float pt=smoothstep(.10,1.02,dr)*(1.-c1.a*.6)*smoothstep(.40,.15,st)*bw; if(pt>.004){ vec4 l=gt(2.,xz*1.6,f); // thin at the rim, thick in the middle: near you see single petals, far away only their colour
    float one=clamp((l.g*.55+d.b*.25+b.a*.20-.5)*2.2+.5,0.,1.),cov=mix(smoothstep(1.-pt-.14,1.-pt+.14,one),pt,.25+.65*f); vec3 pc=mix(vec3(.94,.27,.46),vec3(1.02,.58,.72),l.r); pc=mix(pc,vec3(.56,.34,.90),smoothstep(.52,.80,a.g*.6+c.b*.4)*.65);
    col=mix(col,vec3(.60,.50,.23)*(.40+1.05*g.r),smoothstep(0.,.55,cov)*.62); col=mix(col,pc*(.50+.70*l.r),smoothstep(.12,.95,cov)*.74); } // pink straight over green would turn grey, so it goes by way of a warm straw colour
    float br=crest*smoothstep(.40,.75,c.r*.5+a.r*.5+.05)*(1.-pt)*.20*bw; col=mix(col,mix(vec3(.86,.46,.56),vec3(.60,.46,.84),smoothstep(.35,.65,a.a))*(.45+.8*g.r),br); }
  // flower fields far away: a breath of colour, never a painted carpet
  if(c2.b>.03){ float fl=smoothstep(.34,.80,c2.b*.75+(c.r-.5)*.8+mix2*1.2)*(.25+.75*smoothstep(.42,.68,d.b*.5+b.a*.5)); vec3 fc=mix(uFlo[id*2],uFlo[id*2+1],smoothstep(.30,.70,a.g*.5+b.r*.3+d.r*.2)); col=mix(col,fc*(.45+.7*g.r),fl*mix(.05,.30,f)); }
  // bare earth where water runs and where the slope is torn
  float bare=c1.a*smoothstep(.3,.8,b.r+.2+mix2*.5)*.6; col=mix(col,mix(col,vec3(.21,.155,.10),.6)*(.6+.8*g.r),bare);
  float swp=smoothstep(.72,.58,mix(uPar[ia].w,uPar[ib].w,bs)),beach=smoothstep(mix(4.4,1.25,swp),mix(2.2,.25,swp),P.y+(b.r-.5)*mix(2.6,.9,swp))*mix(K.w,.92,swp)*smoothstep(.34,.16,st); // in the swamp there is no beach, only a dark muddy rim
  if(beach>.01){ vec4 s=gt(swp>.5?L.y:7.,xz,f); vec3 sc=mix(uSandC[ia],uSandC[ib],bs); beach*=1.-.85*smoothstep(.49,.60,c.r*.45+b.r*.30+a.g*.25+mix2*.3)*smoothstep(1.3,2.3,P.y); // grass comes in from the higher ground
    sc*=mix(vec3(1.),vec3(.95,.82,.68),smoothstep(.42,.64,c.g*.55+b.b*.45)*.65)*mix(.86,1.10,b.g); float wl=P.y+(b.r-.5)*.9+(d.r-.5)*.25; sc*=mix(vec3(.60,.57,.52),vec3(1.),smoothstep(.1,.95,wl)); float dl=smoothstep(.16,.02,abs(wl-1.25-.35*sin(a.r*20.)))*smoothstep(.40,.62,d.g*.6+b.a*.4); sc=mix(sc,vec3(.20,.16,.10),dl*.55); // wet edge, line of things the sea left
    col=mix(col,sc*(.55+.9*s.r)*mix(.86,1.1,c.g),beach); g=mix(g,s,beach); }
  if(P.y<-.5){ float sb=smoothstep(-.5,-2.5,P.y)*K.w; vec3 dc=mix(uSandC[id]*.8,vec3(.12,.14,.10),smoothstep(-6.,-30.,P.y+(b.r-.5)*8.)); dc=mix(dc,vec3(.42,.20,.17),smoothstep(.62,.72,b.b+c.r*.3)*smoothstep(-26.,-5.,P.y)*.5); col=mix(col,dc*(.5+1.*g.r),sb*(1.-beach)); }
  vec2 dn=(g.ba*2.-1.); vec3 T=vec3(dn.x,0.,dn.y);
  // slabs and stones of the small relief
  if(rA.z>.02){ float gp=smoothstep(.30,.02,t.b)*min(rA.z*5.,1.); col*=1.-.55*gp; }
  float grp=stoneG(big)*min(rA.y*7.,1.); { float foot=smoothstep(.004,.05,t.g+(d.g-.5)*.02)*grp*near; vec4 l=gt(4.,xz,f); col=mix(col,mix(cR,vec3(.20,.145,.09),.7)*(.35+1.1*l.r),foot*.62*smoothstep(.30,.62,l.g*.5+b.g*.5)); }
  float sto=smoothstep(.09,.17,t.g+(d.b-.5)*.05)*grp*smoothstep(-.4,.7,rl.x+(t.r-.5)*1.3)*smoothstep(130.,45.,dist); if(sto>.01){ vec4 l=gt(5.,xz*1.9,f); vec3 sc=mix(cR,cR.ggg*vec3(1.06,1.,.92),.35)*(.34+1.25*l.r)*mix(.42,1.28,smoothstep(.08,.75,t.g+(l.g-.5)*.15)); sc=mix(sc,cA*vec3(.62,.86,.40),green*.55*smoothstep(.45,.7,b.g*.4+d.r*.6)); col=mix(col,sc,sto); T=mix(T,vec3(l.b*2.-1.,0.,l.a*2.-1.),sto); g=mix(g,l,sto); gRough=mix(gRough,.82,sto); }
  // cliffs: beds of rock, each with a lit ledge on top, a wall, and a dark undercut where the next one hangs over
  float snowOff=0.,ledge=0.; vec4 Q=uCli[id];
  float rm=smoothstep(K.x-.05,K.x+.09,st+(b.a-.5)*.12+c1.a*.05-(g.g-.5)*.10+mix2*.10+smoothstep(.62,.80,c1.a)*.24);
  if(rm>.004){ vec3 an=abs(Ng); float sx=smoothstep(.38,.62,an.x/(an.x+an.z+.001)); vec2 u1=vec2(P.x,-P.y)*.072,u2=vec2(P.z,-P.y)*.072; vec4 r1=texture(uTex,vec3(u1,L.z)),r2=texture(uTex,vec3(u2,L.z));
    #if DETAIL>0
    r1=mix(r1,texture(uTex,vec3(u1*.19+.3,L.z)),.25+.4*f); r2=mix(r2,texture(uTex,vec3(u2*.19+.6,L.z)),.25+.4*f);
    #endif
    vec4 r=mix(r1,r2,sx); float fr=smoothstep(60.,420.,dist),flu=texture2D(uNoise,xz*.0105+vec2(a.r*.4,P.y*.0014)).r*.6+texture2D(uNoise,xz*.041+vec2(.0,P.y*.0042+.3)).g*.4; /* by place, not along one axis: on a face that turns, an axis would jump */ // far cliffs: big ledges and long streaks where water runs
    if(fr>.01){ vec4 r3=mix(texture(uTex,vec3(u1*.055+.21,L.z)),texture(uTex,vec3(u2*.055+.73,L.z)),sx); r=mix(r,vec4(clamp((r3.rg-.5)*1.5+.5,0.,1.),r3.ba),fr*.72); }
    float y=P.y+(a.r-.5)*26.+(c.g-.5)*9.; float bn=texture2D(uNoise,vec2(y*.0085,.31)).r,b2=texture2D(uNoise,vec2(y*.031,.77)).g; vec3 rc=cR*(.34+1.32*r.r)*mix(1.,mix(.62,1.34,smoothstep(.36,.64,flu)),.35+.55*fr); snowOff=((flu-.5)*1.9+(r.g-.5)*.55)*rm*(.35+.65*fr); rc*=mix(vec3(1.),mix(vec3(.66,.58,.58),vec3(1.30,1.22,1.08),smoothstep(.36,.64,bn*.6+b2*.4)),K.y*.85);
    float up=0.,un=0.,ly=P.y+(a.r-.5)*12.+(c.g-.5)*7.+(b.r-.5)*2.6+(r.g-.5)*1.3; ly+=17.*(texture2D(uNoise,vec2(P.y*.0085+a.g*.02,.63)).r-.5)+5.*(texture2D(uNoise,vec2(P.y*.031,.21)).g-.5); // thick and thin beds, never level for long
    for(int k=0;k<2;k++){ float th=k==0?Q.x:Q.x*.31,q=ly/th+float(k)*.37,fl=floor(q),fq=q-fl,wq=max(px*.7,fwidth(P.y))/th; vec2 hp=xz*(k==0?.0125:.031)+vec2(fl*.37,fl*.61); float sb=smoothstep(.36,.64,texture2D(uNoise,vec2(fl*.173+.09,.37+float(k)*.4)).r); /* strong and faint beds; the faint ones run out along the wall */ float on=Q.y*smoothstep(.34,.08,wq)*(k==0?1.:.5*smoothstep(150.,50.,dist))*mix(.22,1.,sb)*smoothstep(.56-.20*sb,.70-.16*sb,texture2D(uNoise,hp*(.55+.5*sb)).r); if(on<.01) continue; float tq=.70+.16*(texture2D(uNoise,hp.yx*1.7).g-.3);
      up+=on*smoothstep(tq,tq+.10,fq)*smoothstep(1.,.95,fq); un+=on*(smoothstep(.17,.0,fq)+.6*smoothstep(tq-.12,tq-.02,fq)*smoothstep(tq+.05,tq-.02,fq)); float jk=texture2D(uNoise,xz*(k==0?.034:.083)+fl*.29).g; un+=on*.7*Q.w*smoothstep(.026,.005,abs(jk-.5))*smoothstep(.10,.03,wq); }
    up=min(up,1.); un=min(un,1.); ledge=up; rc*=1.-.62*un; rc*=1.+.75*up; rc=mix(rc,mix(rc,cA*(.45+1.1*dA.r),.85),up*green*smoothstep(.95,.5,st)*smoothstep(.30,.62,b.g*.45+c.b*.30+dA.g*.25+.06)); gAO*=1.-.45*un*rm; float ws=Q.z*smoothstep(.54,.40,flu)*rm; rc*=1.-.30*ws;
    rc=mix(rc,rc*vec3(.78,.95,.66),c1.r*.6*smoothstep(.75,.45,st));
    col=mix(col,rc,rm);
    #if DETAIL>0
    // near rock has grain: beds, cracks, lichen and its own fine normal, all from the rock pattern and the noise, gone beyond 9 m
    float nk=rm*smoothstep(9.,3.,dist)*(1.-uNoGrain); if(nk>.01){ vec4 n1=mix(texture(uTex,vec3(u1*7.3+.17,L.z)),texture(uTex,vec3(u2*7.3+.41,L.z)),sx),n2=mix(texture(uTex,vec3(u1*27.+.6,L.z)),texture(uTex,vec3(u2*27.+.2,L.z)),sx); vec2 h=mix(vec2(P.x,P.y),vec2(P.z,P.y),sx); float wob=texture2D(uNoise,h*.07).g;
      float crack=smoothstep(.028,.004,abs(texture2D(uNoise,h*vec2(.11,.19)+wob*.35+(n2.r-.5)*.012).r-.5)),bed=smoothstep(.09,.0,abs(fract(h.y*1.6+wob*3.+n1.r*.7)-.5))*smoothstep(.35,.6,texture2D(uNoise,h*.13+.71).g); float lich=smoothstep(.60,.70,texture2D(uNoise,h*.31+.53).b*.65+n2.g*.35);
      col*=1.+nk*((n1.r-.5)*.75+(n2.r-.5)*.55-.5*crack-.3*bed); col=mix(col,vec3(.40,.44,.22)*(.55+1.1*n2.r),lich*.5*nk); vec2 n3=n1.ba*2.-1.+(n2.ba*2.-1.)*.6; T+=mix(vec3(n3.x,-n3.y,0.),vec3(0.,-n3.y,n3.x),sx)*nk; T.y-=(crack+bed*.6)*nk*.8; }
    col*=1.-.30*(1.-uNoGrain)*smoothstep(.02,.45,rm)*smoothstep(.98,.55,rm)*smoothstep(40.,6.,dist); // a soft dark line where rock meets grass
    #endif
    gRough=mix(gRough,mix(.84,.30,ws),rm); vec2 rn=r.ba*2.-1.; vec3 t1=vec3(rn.x,-rn.y,0.),t2=vec3(0.,-rn.y,rn.x); T=mix(T,mix(t1,t2,sx)*1.25+vec3(0.,1.3*up-.75*un,0.),rm); g=mix(g,r,rm); }
  // the rock round the Skylight looks like the cave below it
  { float sk=smoothstep(uSkyL.z*2.1,uSkyL.z*1.25,length(P.xz-uSkyL.xy)+(b.r-.5)*30.)*smoothstep(125.,85.,P.y); col=mix(col,mix(vec3(.17,.15,.215),vec3(.26,.22,.27),c.r)*(.35+1.35*g.r),sk*.9); }
  // roads: two worn tracks, a higher middle where grass comes back, an edge eaten by tufts, dust on the verge
  float rd=rl.x,pw=0.,rut=0.; if(rd<12.){ float paved=step(10.5,L.w)*step(L.w,11.5),ra=rd+rl.y; vec3 pC=pth.rgb; float dv=smoothstep(8.,.5,rd+(c.g-.5)*5.)*(1.-rm)*step(-.4,P.y); col=mix(col,pC*(.45+.95*g.r)*.86,dv*.34*smoothstep(.35,.65,b.r*.5+d.g*.5+.08));
    pw=smoothstep(.55+px,-.35-px,rd+(t.r-.5)*1.3+(d.g-.5)*.9+(g.g-.5)*.9)*(1.-rm*.7)*step(-.4,P.y); rut=rBump(ra,.68+.3*t.r,.40+.24*big)*smoothstep(-.1,.75,t.r+big*.4)*(1.-paved*.7)*smoothstep(1.2,.3,px); float mid=smoothstep(.72,.16,ra+(d.r-.5)*.5)*(1.-paved)*turf*smoothstep(.35,.47,big+(t.r-.5)*.4)*smoothstep(.3,.6,rl.z); pw*=1.-.72*mid;
    if(pw>.01){ vec4 s=gt(L.w,xz,f*.6); if(ow>.01) s=mix(s,gt(uLay[ic].w,xz,f*.6),ow); vec4 du=gt(3.,xz,f*.5); float dust=smoothstep(.42,.60,b.r*.45+c.g*.35+a.b*.2+(.5-s.g)*.45)*.8; dust=mix(dust,1.,rut*.45*(1.-paved)); vec3 pc=mix(pC*(.40+1.2*s.r)*mix(.76,1.18,b.g),pC*mix(vec3(1.),vec3(1.06,.90,.70),.8)*(.42+1.0*du.r),dust)*mix(vec3(1.10,1.02,.90),vec3(.84,.90,.98),c.g); pc*=1.-.17*rut; s=mix(s,du,dust); col=mix(col,pc,pw*.95); T=mix(T,vec3(s.b*2.-1.,0.,s.a*2.-1.)*(1.-.5*rut),pw); g=mix(g,s,pw); gRough=mix(gRough,.88,pw); } }
  // heat of the volcano
  if(c2.g>.02){ vec4 s=gt(9.,xz,f*.5); float h=smoothstep(.17,.52,c2.g+(b.r-.5)*.30+mix2*.45)*(1.-rm*.5); col=mix(col,mix(vec3(.070,.061,.064),vec3(.150,.122,.112),smoothstep(.35,.7,c.g*.6+b.b*.4))*(.45+1.35*s.r),h); g=mix(g,s,h); float gap=max(smoothstep(.30,.12,s.g),smoothstep(.22,.05,t.b)*min(rA.z*5.,1.)); float cr=gap*smoothstep(.50,.80,c2.g+(c.r-.5)*.42)*(1.-pw); gEmis=vec3(3.4,.62,.06)*cr*(.6+.4*sin(uTime*1.1+xz.x*.13+a.r*9.)); float ember=smoothstep(.52,.66,c.r*.5+b.r*.5+(.5-s.g)*.35); gEmis+=vec3(.115,.021,.003)*smoothstep(.45,.98,c2.g)*(.10+.90*ember)*(.45+1.1*smoothstep(.55,.2,s.g))*(1.-pw); } // glow sits in the hollows of the crust, never as one red sheet
  // wet ground, puddles after rain in ruts and low places, dark pools on the moor
  float wet=max(smoothstep(.35,.9,c1.b)*.75,smoothstep(1.2,.1,P.y)*step(-2.,P.y)); wet=max(wet,uWet*(.55+.45*smoothstep(.55,.35,g.g))*(1.-rm*.4)); float flatG=smoothstep(.035,.008,st)*step(.4,P.y),pool=smoothstep(.86,.95,c1.b+(t.r-.5)*.10+(d.g-.5)*.05)*flatG*(1.-pw)*green; pool=max(pool,flatG*uWet*max(smoothstep(.40,.32,t.r+(d.g-.5)*.06)*step(.02,rA.x),rut*pw*smoothstep(.45,.62,b.g)));
  // snow: blue in the hollows, warm where the ridge meets the light, blown thin on the crests
  float soft=max(beach*(1.-swp),abs(L.x-7.)<.5?(1.-pm*dry)*(1.-.5*pw):0.)*(1.-rm); float sm=c1.g*smoothstep(.66,.36,st+snowOff*(1.-.5*far)+(b.g-.5)*.30*(1.-.6*far)-(g.g-.5)*-.16-ledge*.30-.09*far)*(1.-pw*(.10+.62*rut*smoothstep(.50,.62,b.r*.45+d.g*.30+t.r*.25))); /* the wind blows snow back into the tracks, so they break off and come again */ sm*=1.-.70*smoothstep(.62,.95,crest*(.25+a.g*.7+b.r*.6)+mix2*.4)-.25*sto; sm=max(sm,uSnowfall*smoothstep(.35,.1,st+(b.g-.5)*.4)*.8*smoothstep(-.2,1.,P.y)); sm*=smoothstep(.2,1.6,P.y); if(sm>.01){ vec4 s=gt(8.,xz,f*.6); float ke=mix(.07,.20,smoothstep(6.,50.,dist))+.10*pw,k=smoothstep(.45-ke,.45+ke,sm+(.5-g.g)*.42+mix2*.35); float lit=smoothstep(-.42,.42,cu*.9+(s.r-.5)*.30+(b.r-.5)*.35+(t.a-.45)*rA.w*2.6+(t.r-.5)*rA.x*1.6); vec3 sc=mix(vec3(.33,.47,.75),vec3(.76,.81,.88),lit); sc=mix(sc,vec3(.90,.84,.74),smoothstep(.62,1.,lit)*max(dot(N,uSunDir),0.)*.7); col=mix(col,vec3(.36,.36,.38)*(.55+.9*g.r),pw*.80*c1.g); /* grey slush under thin snow */ sc=mix(sc,sc*vec3(.60,.70,.86),rut*pw*(.55+.45*b.g)); /* snow pressed hard by the wheels */ if(dist<15.){ vec2 q=mod(floor(xz*85.),289.); float h=fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453); sc*=1.+2.4*step(.955,h)*smoothstep(.80,1.,fract(h*61.+dot(normalize(uCam-P),vec3(3.1,5.3,2.3))))*smoothstep(11.,3.5,dist)*max(dot(N,uSunDir),0.); } /* single crystals flash as you walk by */ col*=mix(vec3(1.),vec3(.56,.62,.78),far*.85*c1.g); col=mix(col,sc,k); T=mix(T,(vec3(s.b*2.-1.,0.,s.a*2.-1.)*1.5+vec3(a.g-.5,0.,a.b-.5)*.35)*(1.-pw*.7),k); gRough=mix(gRough,.55,k); wet*=1.-k; pool*=1.-k; soft=max(soft*(1.-k),k); }
  if(soft>.25&&dist<18.&&dot(uStep[0].zw,uStep[0].zw)>0.){ vec3 fp=prints(xz); float w1=smoothstep(.25,.6,soft)*smoothstep(18.,11.,dist); col*=1.+w1*(.16*max(fp.x,0.)-.42*max(-fp.x,0.)*(c1.g>.3?vec3(1.15,.95,.62):vec3(1.))); T+=vec3(fp.y,0.,fp.z)*w1; } // where the player walked
  // ash, sand or petals of the weather on the land (calendar.js), thin on slopes and in the tracks; waves of wind over the grass
  if(uFilm.w>.01){ float up=smoothstep(.55,.12,st)*(1.-.45*rut*pw)*smoothstep(.0,.8,P.y),n=uFilm.w*1.15*up; vec3 fc=uFilm.rgb; if(uFilmK<.5){ float k=smoothstep(.38,.82,n+(.5-g.g)*.55+(b.g-.5)*.45); fc*=.55+.75*mix(g.r,gt(12.,xz,f*.6).r,.6); col=mix(col,fc,k*.90); gRough=mix(gRough,.95,k); T*=1.-.55*k; wet*=1.-.6*k; } else { float k=0.; if(dist<34.){ vec2 q=xz*(uFilmK<1.5?9.:13.),i=floor(q),o=fract(q)-.5; float h=hash12(i),h2=hash12(i+37.); o+=vec2(h-.5,h2-.5)*.55; float an=h*6.283; o=mat2(cos(an),sin(an),-sin(an),cos(an))*o; o.x*=uFilmK<1.5?1.9:1.; k=smoothstep(.30,.20,length(o))*step(h2,n*(.45+1.1*smoothstep(.35,.65,b.g)))*smoothstep(34.,20.,dist); fc*=.80+.4*h; } float ff=n*.42*smoothstep(12.,34.,dist)*smoothstep(.35,.65,b.g+.12); col=mix(col,fc,max(k*.94,ff)); } }
  if(uGust>.02){ float w1=sin(dot(xz,uWind.xy)*.15-uTime*2.1+(c.r-.5)*9.+(b.g-.5)*3.); col*=1.+uGust*.20*smoothstep(.2,1.,w1)*turf*(1.-rm)*(1.-pw)*smoothstep(14.,60.,dist)*(1.-smoothstep(500.,1200.,dist)); }
  col*=1.-.45*wet; gRough=mix(gRough,.32,wet); T*=1.-.45*wet;
  if(uWet>.05&&rm>.05&&dist<900.){ vec3 V=normalize(uCam-P),Q=normalize(N+(vec3(b.r,d.g,g.r)-.5)*.35); float F=.05+.95*pow(1.-max(dot(V,Q),0.),4.),s=smoothstep(.40,.62,textureLod(uNoise,vec2(dot(xz,vec2(.045,.038)),P.y*.010),0.).r); gRough=mix(gRough,.20,uWet*rm*(.4+.6*s)); gEmis+=skyClear(reflect(-V,Q))*F*uWet*rm*(.30+.70*s)*.55; } // water runs down wet rock and shines
  if(pool>.01){ vec3 V=normalize(uCam-P); float F=.04+.96*pow(1.-max(V.y,0.),5.); vec3 pc=id==MOOR?vec3(.020,.017,.016):col*vec3(.30,.40,.40)+vec3(.014,.040,.044)*(.6+.8*b.g); /* peat water on the moor, clear shallow water everywhere else */ col=mix(col,pc,pool*.92); gRough=mix(gRough,.07,pool); T*=1.-pool; N=normalize(mix(N,vec3(0.,1.,0.),pool)); gEmis+=skyClear(reflect(-V,vec3(0.,1.,0.)))*F*pool*(id==MOOR?.8:1.15); gAO=mix(gAO,1.,pool*.5); }
  // frozen lake, frozen brooks
  { vec2 q=(xz-uIce.xy)/uIce.zw; float qd=dot(q,q),k=0.; if(qd<1.2&&st<.02&&P.y>300.) k=smoothstep(1.15,1.,qd+(b.r-.5)*.1); k=max(k,smoothstep(.80,.93,c1.b+(d.r-.5)*.08)*(1.-smoothstep(.02,.25,c1.g))*(1.-green)*smoothstep(.10,.05,st)*step(60.,P.y)*(1.-step(.02,c2.g)));
    if(k>.01){ float cr=smoothstep(.045,.0,abs(texture2D(uNoise,xz*.021+b.rg*.05).r-.5))*.7+smoothstep(.03,.0,abs(texture2D(uNoise,xz*.083).g-.5))*.4; vec3 ic=mix(vec3(.10,.27,.36),vec3(.34,.55,.64),smoothstep(.3,.7,c.r)); ic=mix(ic,vec3(.80,.90,.95),clamp(cr,0.,1.)); float dr=smoothstep(.55,.75,c.g+(b.r-.5)*.4); col=mix(col,mix(ic,vec3(.86,.9,.95),dr*.9),k); gRough=mix(gRough,mix(.10,.6,dr),k); T*=1.-k*.85; } }
  { vec2 q=xz-uCrater.xy; float d1=length(q),up=P.y-uCrater.w; float l=smoothstep(uCrater.z*2.1,uCrater.z*.75,d1)*smoothstep(330.,0.,up)*step(-4.,up); vec3 to=normalize(vec3(-q.x,-.35*d1,-q.y)); gEmis+=col*vec3(3.4,.78,.13)*l*l*(.35+.65*max(dot(N,to),0.))*(.35+.65*nt.b)*(.92+.08*sin(uTime*1.7)); }
  // tree tops seen from far away
  float cn=smoothstep(uTreeD*.80,uTreeD*1.25,dist+(b.a-.5)*uTreeD*.5); if(cn>.01&&c1.r>.02){ vec4 t1=texture2D(uNoise,xz*.021),t2=texture2D(uNoise,xz*.0085); float cl=1.-t1.b; cn*=smoothstep(.02,.30,c1.r*1.25+(b.r-.5)*.7+(cl-.55)*.55-.10); vec3 cc=uCanC[id]*mix(vec3(.5,.55,.55),vec3(1.35,1.25,.95),smoothstep(.2,.9,cl*.7+t2.a*.4))*(.8+.4*c.r); cc=mix(cc,vec3(.62,.70,.80),smoothstep(.45,.85,cl+(b.g-.5)*.6)*sm*.75); col=mix(col,cc,cn*.92); vec2 e=vec2(.012,0.); T=mix(T,vec3(texture2D(uNoise,xz*.021+e).b-t1.b,0.,texture2D(uNoise,xz*.021+e.yx).b-t1.b)*5.,cn*.8); gAO=mix(gAO,gAO*(.65+.35*cl),cn); gRough=mix(gRough,.95,cn); }
  col*=mix(.9,1.12,c.a)*mix(.88,1.1,a.g); gN=normalize(N+T*mix(1.05,.5,far)); return vec4(col*mix(.72,1.,nt.b),1.);
}`;

/** Draws the land as one instanced patch, chosen each frame from a quadtree. */
export class TerrainMesh {
  constructor(quality, land, tex) {
    const n = this.n = quality.patch || 32; this.k = quality.lodK || 2.6; this.land = land; const max = this.max = 1500; this.fine = quality.name === 'low' ? 16 : 8;
    const pos = [], idx = []; for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) pos.push(i / n, 0, j / n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; if ((i + j) & 1) idx.push(a, c, b, b, c, d); else idx.push(a, c, d, a, d, b); }
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); this.inst = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); this.inst.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iP', this.inst); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
    const R = Y.REGION_LIST.map((r) => LOOK[r.id]), col = (h) => new THREE.Color(h), v4 = (f) => ({ value: R.map((q, i) => new THREE.Vector4(...f(q, IDS[i]))) }), ice = Y.LAKES.find((l) => l.kind === 'ice');
    this.uH = { value: 0 }; const cv = land.cave;
    this.steps = Array.from({ length: 16 }, () => new THREE.Vector4(0, -9999, 0, 0)); this.stepN = 0;
    this.uniforms = { uStep: { value: this.steps }, uGrid: { value: n }, uLodK: { value: this.k }, uCamH: this.uH, uLand: { value: land.tLand }, uRelR: { value: land.tRelR }, uTex: { value: tex }, uTreeD: { value: quality.treeDist || 600 }, uCaveT: { value: land.tCave }, uCaveB: { value: new THREE.Vector4(cv.x, cv.z, cv.cell, cv.n) }, uCrater: { value: new THREE.Vector4(Y.CRATER.x, Y.CRATER.z, Y.CRATER.r, Y.CRATER.lava) }, uNoGrain: (this.noGrain = { value: 0 }), uSkyL: { value: new THREE.Vector3(Y.SKYLIGHT.x, Y.SKYLIGHT.z, Y.SKYLIGHT.r) }, uIce: { value: new THREE.Vector4(ice.x, ice.z, ice.rx, ice.rz) },
      uLay: v4((q) => [q.a[1], q.b[1], q.rock[1], q.path[1]]), uPar: v4((q, id) => [q.steep, q.band, q.green ?? 1, { mirefen: 0.55, cinderhorn: 0.9, frostmantle: 0.8 }[id] ?? 1]), uCli: v4((q) => q.cliff || [7, 0.8, 0, 0.7]), uExt: v4((q) => { const c = col(q.extra?.[0] || '#000000'); return [c.r, c.g, c.b, q.extra ? q.extra[1] * 100 + q.extra[2] : 0]; }), uSandC: { value: R.map((q) => col(q.sand)) }, uPathC: v4((q) => { const c = col(q.path[0]); return [c.r, c.g, c.b, q.far ? q.far[1] : 0]; }), uCanC: { value: R.map((q) => col(q.canopy)) }, uFlo: { value: R.flatMap((q) => [col(q.flower[0]), col(q.flower[1])]) } };
    const mat = this.mat = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, envMapIntensity: 0.35 }); mat.defines = { ...mat.defines, DETAIL: quality.name === 'low' ? 0 : 1, TILE_M: TILE.toFixed(1), TILE_L: TILE_LAYER.toFixed(1) };
    patch(mat, {
      key: 'terrain', uniforms: this.uniforms,
      vHead: `uniform mediump sampler2DArray uTex;\n${RELIEF_GLSL}\nattribute vec4 iP; uniform float uGrid,uLodK,uCamH,uTreeD; varying float vDist;
        float HL(vec2 p,float l){ if(l<=0.) return Hx(p); if(l<1.) return mix(Hx(p),Hb(p,1),l); l=min(l,5.999); int i=int(l); return mix(Hb(p,i),Hb(p,i+1),fract(l)); }`,
      normal: 'vec3 objectNormal=vec3(0.,1.,0.);',
      begin: `float cs=iP.z/uGrid; vec2 wp2=iP.xy+position.xz*iP.z; float ds=length(vec3(wp2-uCam.xz,uCamH)),r1=uLodK*2.*iP.z; float mo=iP.w>4.5?0.:clamp((ds/r1-.72)/.24,0.,1.); vec2 q2=position.xz*uGrid; wp2-=fract(q2*.5)*2.*cs*mo; float lod=log2(cs*(1.+mo)/4.); vec3 transformed=vec3(wp2.x,HL(wp2,lod),wp2.y); vDist=ds; float rw=smoothstep(-.9,-1.9,lod); if(rw>0.){ reliefOpen(wp2); transformed.y+=rw*reliefMix(textureLod(uTex,vec3(wp2/TILE_M,TILE_L),0.),textureLod(uTex,vec3(reliefB(wp2)/1.,TILE_L),0.).r,roadLine(wp2)); }
        float fo=smoothstep(uTreeD*.85,uTreeD*1.15,ds); if(fo>0.){ float ca=textureLod(uLand,vec3(wuv(wp2),3.),0.).r; transformed.y+=fo*smoothstep(.3,.75,ca)*(5.+7.*textureLod(uNoise,wp2*.0113,0.).b); }`,
      fHead: `varying float vDist; uniform highp sampler2D uCaveT; uniform vec4 uCaveB;
        bool inCave(vec3 P){ vec2 u=(P.xz-uCaveB.xy)/uCaveB.z-.5; if(u.x<0.||u.y<0.||u.x>=uCaveB.w-1.||u.y>=uCaveB.w-1.) return false; ivec2 i=ivec2(u); vec2 f=fract(u); vec2 v=mix(mix(texelFetch(uCaveT,i,0).rg,texelFetch(uCaveT,i+ivec2(1,0),0).rg,f.x),mix(texelFetch(uCaveT,i+ivec2(0,1),0).rg,texelFetch(uCaveT,i+ivec2(1,1),0).rg,f.x),f.y); return v.y>v.x+.3&&P.y>v.x+.25&&P.y<v.y; }\n` + TERRAIN_GLSL,
      clip: 'if(inCave(vWPos)) discard;',
      color: 'diffuseColor=terrain(vWPos,length(vWPos-uCam));', rough: 'roughnessFactor=gRough;', fNormal: 'normal=normalize((viewMatrix*vec4(gN,0.)).xyz);', ao: 'reflectedLight.directDiffuse*=gSun; reflectedLight.directSpecular*=gSun; reflectedLight.indirectDiffuse*=.34+.66*gAO; reflectedLight.indirectSpecular*=gAO*gAO;',
      emissive: `totalEmissiveRadiance+=gEmis; if(vWPos.y<0.&&uCam.y<6.){ vec2 q=vWPos.xz*.13; float k1=texture2D(uNoise,q+uTime*.013).b,k2=texture2D(uNoise,q*1.3-uTime*.017).b; totalEmissiveRadiance+=diffuseColor.rgb*uSunCol*smoothstep(.55,.95,k1*k2*2.2)*.5*exp(vWPos.y*.12)*max(uSunDir.y,0.)*(1.-uNight); }`,
    });
    const f0 = mat.onBeforeCompile; mat.onBeforeCompile = (s) => { f0(s); const D = 'uniform sampler2D rwNoise;', C = THREE.ShaderChunk.lights_pars_begin; if (C.includes(D)) s.fragmentShader = s.fragmentShader.replace('#include <lights_pars_begin>', () => C.replace(D, '').replaceAll('rwNoise', 'uNoise')); }; // the same picture twice would waste one of the sixteen places for textures
    this.mesh = new THREE.Mesh(g, mat); this.mesh.frustumCulled = false; this.mesh.receiveShadow = true; this.mesh.matrixAutoUpdate = false; this.fr = new THREE.Frustum(); this.m4 = new THREE.Matrix4(); this.box = new THREE.Box3(); this.count = 0;
  }
  /** A foot comes down at x, z: the ground keeps the last 16 of them, the oldest ones fade. Snow and sand show them. */
  print(x, z, yaw, foot = 0) {
    const s = foot ? -0.1 : 0.1, sn = Math.sin(yaw), cs = Math.cos(yaw); this.steps[this.stepN++ % 16].set(x + cs * s + sn * 0.08, z - sn * s + cs * 0.08, sn, cs); // the four floats: place, then direction times depth
    for (let i = 0; i < 16; i++) { const age = (this.stepN - 1 - i + 160) % 16, k = age < 9 ? 1 : (16 - age) / 7, v = this.steps[i], l = Math.hypot(v.z, v.w); if (l > 0.01) { v.z *= k / l; v.w *= k / l; } }
  }
  update(cam) {
    const c = cam.position, L = this.land; this.uH.value = Math.max(0, c.y - L.height(c.x, c.z)) * 0.85; this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); this.fr.setFromProjectionMatrix(this.m4); this.count = 0; this.cx = c.x; this.cz = c.z;
    this.node(-W / 2, -W / 2, W, 8, 0, 0); this.mesh.geometry.instanceCount = this.count; this.inst.clearUpdateRanges(); this.inst.addUpdateRange(0, this.count * 4); this.inst.needsUpdate = true;
  }
  put(x, z, s, l) { if (this.count < this.max) { const a = this.inst.array, o = this.count++ * 4; a[o] = x; a[o + 1] = z; a[o + 2] = s; a[o + 3] = l; } }
  /** Squares of 16 and 8 m near the camera carry the small relief. */
  small(x, z, s, lo, hi) { const b = this.box; b.min.set(x, lo, z); b.max.set(x + s, hi, z + s); if (!this.fr.intersectsBox(b)) return; const d = Math.hypot(Math.max(x - this.cx, 0, this.cx - x - s), Math.max(z - this.cz, 0, this.cz - z - s), this.uH.value); if (s > this.fine && d < this.k * s) { const h = s / 2; for (let v = 0; v < 2; v++) for (let u = 0; u < 2; u++) this.small(x + u * h, z + v * h, h, lo, hi); return; } this.put(x, z, s, 0); }
  node(x, z, s, l, i, j) { // l = level in the pyramid of heights, 0 = 32 m squares
    const m = this.land.mm[l], k = j * m[2] + i, b = this.box; b.min.set(x, m[0][k] - 1, z); b.max.set(x + s, m[1][k] + 13, z + s); if (!this.fr.intersectsBox(b)) return;
    const dx = Math.max(x - this.cx, 0, this.cx - x - s), dz = Math.max(z - this.cz, 0, this.cz - z - s), d = Math.hypot(dx, dz, this.uH.value);
    if (l > 5 || (l > 0 && d < this.k * s)) { const h = s / 2; for (let v = 0; v < 2; v++) for (let u = 0; u < 2; u++) this.node(x + u * h, z + v * h, h, l - 1, i * 2 + u, j * 2 + v); return; }
    if (l === 0 && d < this.k * s) { const h = s / 2; for (let v = 0; v < 2; v++) for (let u = 0; u < 2; u++) this.small(x + u * h, z + v * h, h, b.min.y, b.max.y); return; }
    this.put(x, z, s, l);
  }
}

/** Follows the sun ray over the land for every map texel; the result shadows everything in the game. r = lowest height in the sun, g = softness. */
export class SunTrace {
  constructor(size) {
    this.n = size; this.rt = new THREE.WebGLRenderTarget(size, size, { type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false }); this.slice = 0; this.next = 0; this.K = 8;
    this.pass = new Pass(/* glsl */`void main(){ vec2 xz=(vUv-.5)*uWorld; vec3 L=uSunDir; float hl=max(length(L.xz),.02); vec2 d=L.xz/hl; float tn=max(L.y,.02)/hl; float s=-300.,t=7.,w=1.;
      for(int i=0;i<44;i++){ vec2 q=xz+d*t; if(max(abs(q.x),abs(q.y))>uWorld*.5) break; float h=textureLod(uField,wuv(q),0.).r-t*tn; if(h>s){ s=h; w=t; } t*=1.125; t+=1.6; } gl_FragColor=vec4(s,1.+w*.012,0.,1.); }`);
  }
  full(r) { this.rt.scissorTest = false; this.pass.render(r, this.rt); }
  update(r, t) { if (t < this.next) return; this.next = t + 0.12; const h = this.n / this.K; this.rt.scissorTest = true; this.rt.scissor.set(0, this.slice * h, this.n, h); this.pass.render(r, this.rt); this.rt.scissorTest = false; this.slice = (this.slice + 1) % this.K; }
}
export { paintGround };
