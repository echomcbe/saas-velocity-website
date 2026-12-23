// The land: loads the baked heights (assets/world, made by tools/worldbake.mjs), answers questions about them on the CPU,
// and draws them with a quadtree of patches that get finer near the camera. The GPU and heightAt() use the same smooth surface.
import * as THREE from 'three';
import { clamp, lerp, smooth, nextFrame } from '../util.js';
import * as Y from './layout.js';
import { LOOK } from './regions.js';
import { G, patch, Pass } from './gfx.js';
import { paintGround } from './ground.js';

const W = Y.WORLD, IDS = Y.REGION_LIST.map((r) => r.id);
export class Land {
  async load(progress) {
    const [meta, buf] = await Promise.all([fetch('assets/world/world.json').then((r) => r.json()), fetch('assets/world/world.bin').then(async (r) => { if (!r.ok) throw new Error('no world.bin'); return new Uint8Array(await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); })]);
    progress(0.3); this.meta = meta; const N = this.N = meta.n, P = meta.parts, M = this.M = 1024;
    const un16 = (off, n, [lo, hi]) => { const o = new Float32Array(n * n), v = new Uint16Array(n * n), nn = n * n, s = (hi - lo) / 65535; for (let j = 0, k = 0; j < n; j++) for (let i = 0; i < n; i++, k++) { const z = (buf[off + k] << 8) | buf[off + nn + k], d = z & 1 ? -((z + 1) >> 1) : z >> 1; const p = i ? (j ? v[k - 1] + v[k - n] - v[k - n - 1] : v[k - 1]) : j ? v[k - n] : 0; o[k] = lo + (v[k] = p + d) * s; } return o; };
    const undelta = (off, n, ch) => { const o = new Uint8Array(n * ch); for (let c = 0; c < ch; c++) { let p = 0; for (let k = 0, q = off + c * n; k < n; k++) o[k * ch + c] = p = (p + buf[q + k]) & 255; } return o; };
    this.H = un16(P.h, N, meta.range); await nextFrame(); const cn = meta.cave.n; this.cave = { ...meta.cave, F: un16(P.cf, cn, meta.caveRange), C: un16(P.cc, cn, meta.caveRange) }; { // solid cells beside a cave carry on its floor, so that the edge of a tunnel never drops away
      const F = this.cave.F, C = this.cave.C, done = new Uint8Array(cn * cn); for (let k = 0; k < cn * cn; k++) done[k] = C[k] > F[k] ? 1 : 0; for (let ring = 2; ring < 5; ring++) for (let j = 1; j < cn - 1; j++) for (let i = 1; i < cn - 1; i++) { const k = j * cn + i; if (done[k]) continue; let sum = 0, m = 0; for (const o of [-1, 1, -cn, cn, -cn - 1, -cn + 1, cn - 1, cn + 1]) if (done[k + o] && done[k + o] < ring) { sum += F[k + o]; m++; } if (m) { F[k] = sum / m; C[k] = F[k] - 2; done[k] = ring; } } }
    this.id = undelta(P.id, M * M, 3); this.c1 = undelta(P.c1, M * M, 4); this.c2 = undelta(P.c2, M * M, 4); progress(0.6); await nextFrame();
    for (const l of Y.LAKES) l.level = meta.lakes[l.id] ?? l.level; for (const v of Y.RIVERS) v.levels = meta.rivers[v.id]; for (const b of Y.BRIDGES) b.h = meta.bridges[b.id]; for (const s of Y.SPOTS) s.h = s.floor ?? meta.spots[s.id]; for (const r of Y.ROADS) { const q = meta.roads[r.id]; r.h = q.h; r.cave = q.cave; }
    // distance to the nearest road edge, 0..255 = -4..28 m
    const rd = this.road = new Uint8Array(N * N).fill(255), cell = this.cell = W / N;
    for (const r of Y.ROADS) { const n = r.cave < 0 ? r.pts.length - 1 : r.cave; for (let q = 0; q < n; q++) { const [ax, az] = r.pts[q], [bx, bz] = r.pts[q + 1], dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz || 1, R = 32; for (let j = Math.max(0, ((Math.min(az, bz) - R + W / 2) / cell) | 0); j <= Math.min(N - 1, (Math.max(az, bz) + R + W / 2) / cell); j++) { const z = (j + 0.5) * cell - W / 2 - az; for (let i = Math.max(0, ((Math.min(ax, bx) - R + W / 2) / cell) | 0); i <= Math.min(N - 1, (Math.max(ax, bx) + R + W / 2) / cell); i++) { const x = (i + 0.5) * cell - W / 2 - ax, t = clamp((x * dx + z * dz) / l2), d = (Math.hypot(x - dx * t, z - dz * t) - r.w / 2 + 4) * 8, k = j * N + i; if (d < rd[k]) rd[k] = d < 0 ? 0 : d; } } } }
    progress(0.75); await nextFrame();
    // coarser copies for far triangles, and lowest and highest point of every 32 m square for culling
    this.mips = [{ data: this.H, width: N, height: N }]; for (let n = N >> 1; n >= 32; n >>= 1) { const a = this.mips[this.mips.length - 1].data, p = n * 2, o = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) o[j * n + i] = this.mip(a, p, i, j); this.mips.push({ data: o, width: n, height: n }); }
    const mn = 256, ms = N / mn; this.mm = []; let lo = new Float32Array(mn * mn), hi = new Float32Array(mn * mn); for (let j = 0; j < mn; j++) for (let i = 0; i < mn; i++) this.range(i, j, ms, lo, hi, mn); this.mm.push([lo, hi, mn]); for (let n = mn >> 1; n >= 1; n >>= 1) { const a = lo, b = hi, p = n * 2; lo = new Float32Array(n * n); hi = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = j * 2 * p + i * 2; lo[j * n + i] = Math.min(a[k], a[k + 1], a[k + p], a[k + p + 1]); hi[j * n + i] = Math.max(b[k], b[k + 1], b[k + p], b[k + p + 1]); } this.mm.push([lo, hi, n]); }
    this.patches = new Map(); this.orig = new Map();
    const tex = (d, n, fmt, type, f, o = {}) => { const t = new THREE.DataTexture(d, n, n, fmt, type); Object.assign(t, { magFilter: f, minFilter: f, needsUpdate: true }, o); return t; }, lin = THREE.LinearFilter, near = THREE.NearestFilter;
    const mip = { minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true };
    this.tH = tex(this.H, N, THREE.RedFormat, THREE.FloatType, near, { minFilter: THREE.NearestMipmapNearestFilter, mipmaps: this.mips }); G.uHeight.value = this.tH; G.uHeightN.value = N;
    G.uCtrl1.value = tex(this.c1, M, THREE.RGBAFormat, THREE.UnsignedByteType, lin, mip); G.uCtrl2.value = tex(this.c2, M, THREE.RGBAFormat, THREE.UnsignedByteType, lin, mip);
    const id4 = new Uint8Array(M * M * 4); for (let k = 0; k < M * M; k++) { id4[k * 4] = this.id[k * 3]; id4[k * 4 + 1] = this.id[k * 3 + 1]; id4[k * 4 + 2] = this.id[k * 3 + 2]; id4[k * 4 + 3] = 255; } G.uId.value = tex(id4, M, THREE.RGBAFormat, THREE.UnsignedByteType, near);
    this.tRoad = tex(rd, N, THREE.RedFormat, THREE.UnsignedByteType, near);
    const cf = new Float32Array(cn * cn * 2); for (let k = 0; k < cn * cn; k++) { cf[k * 2] = this.cave.F[k]; cf[k * 2 + 1] = this.cave.C[k]; } this.tCave = tex(cf, cn, THREE.RGFormat, THREE.FloatType, near);
    // slim list for quick "is there a river here" questions
    this.water = new Map(); const S = this.wc = 32; for (const v of Y.RIVERS) for (let i = 0; i < v.pts.length - 1; i++) { const [ax, az] = v.pts[i], [bx, bz] = v.pts[i + 1], R = Math.max(v.widths[i], v.widths[i + 1]) / 2 + 6; for (let z = Math.floor((Math.min(az, bz) - R) / S); z <= Math.floor((Math.max(az, bz) + R) / S); z++) for (let x = Math.floor((Math.min(ax, bx) - R) / S); x <= Math.floor((Math.max(ax, bx) + R) / S); x++) { const k = x * 4096 + z; (this.water.get(k) || this.water.set(k, []).get(k)).push([v, i]); } }
    progress(0.9);
  }
  mip(a, p, i, j) { const k = j * 2 * p + i * 2, A = a[k], B = a[k + 1], C = a[k + p], D = a[k + p + 1]; return (A + B + C + D) * 0.1875 + Math.max(A, B, C, D) * 0.25; }
  range(i, j, ms, lo, hi, mn) { let l = 1e9, h = -1e9; for (let v = -1; v <= ms; v++) { const q = clamp(j * ms + v, 0, this.N - 1) * this.N; for (let u = -1; u <= ms; u++) { const y = this.H[q + clamp(i * ms + u, 0, this.N - 1)]; if (y < l) l = y; if (y > h) h = y; } } lo[j * mn + i] = l; hi[j * mn + i] = h; }
  /** Smooth height of the open ground. */
  height(x, z) {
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
    const [lo, hi, mn] = this.mm[0], ms = N / mn; for (let j = Math.floor(j0 / ms); j <= j1 / ms; j++) for (let i = Math.floor(i0 / ms); i <= i1 / ms; i++) this.range(i, j, ms, lo, hi, mn); this.dirty = this.dirty ? { i0: Math.min(i0, this.dirty.i0), i1: Math.max(i1, this.dirty.i1), j0: Math.min(j0, this.dirty.j0), j1: Math.max(j1, this.dirty.j1) } : box; return box;
  }
  /** Sends levelled ground to the GPU. */
  flush(r) {
    const d = this.dirty; if (!d) return false; this.dirty = null;
    for (let l = 0; l < 4; l++) { const m = this.mips[l], a = d.i0 >> l, b = d.i1 >> l, e = d.j0 >> l, f = d.j1 >> l, w = b - a + 1, h = f - e + 1, s = new Float32Array(w * h); for (let j = 0; j < h; j++) s.set(m.data.subarray((e + j) * m.width + a, (e + j) * m.width + a + w), j * w); const t = new THREE.DataTexture(s, w, h, THREE.RedFormat, THREE.FloatType); t.needsUpdate = true; r.copyTextureToTexture(t, this.tH, null, new THREE.Vector2(a, e), 0, l); t.dispose(); }
    this.fields?.(r, d); return true;
  }
}

// ---- Maps made on the GPU at the start ---------------------------------------------------
export function makeFields(r, land) {
  const N = land.N, M = 1024, rt = (n, o) => new THREE.WebGLRenderTarget(n, n, { depthBuffer: false, magFilter: THREE.LinearFilter, minFilter: THREE.LinearFilter, ...o });
  const nrm = rt(N, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, anisotropy: 4 }), fld = rt(N, { type: THREE.HalfFloatType, format: THREE.RedFormat });
  const pn = new Pass(/* glsl */`uniform sampler2D tR; void main(){ vec2 xz=(vUv-.5)*uWorld; ivec2 i=ivec2(gl_FragCoord.xy),m=ivec2(int(uHeightN)-1);
    #define TT(a,c) texelFetch(uHeight,clamp(i+ivec2(a,c),ivec2(0),m),0).r
    float s=uWorld/uHeightN, l=TT(-1,0),r=TT(1,0),u=TT(0,-1),d=TT(0,1),h=TT(0,0); vec2 g=vec2(l-r,u-d)*.375+(vec2(TT(-1,-1)-TT(1,-1),TT(-1,-1)-TT(-1,1))+vec2(TT(-1,1)-TT(1,1),TT(1,-1)-TT(1,1)))*.0625; vec3 n=normalize(vec3(g.x/s,1.,g.y/s));
    float ao=0.; for(int k=1;k<5;k++){ float dif=(Hb(xz,k)*.9+.1*h-h)/(s*exp2(float(k))); ao+=clamp(dif,-.12,.7); } gl_FragColor=vec4(n.xz*.5+.5,clamp(1.-ao*.42,.25,1.),texelFetch(tR,i,0).r); }`, { tR: { value: land.tRoad } });
  const pf = new Pass(`void main(){ gl_FragColor=vec4(texelFetch(uHeight,ivec2(gl_FragCoord.xy),0).r,0.,0.,1.); }`);
  land.fields = (r2, d) => { for (const [p, t] of [[pn, nrm], [pf, fld]]) { t.scissorTest = !!d; if (d) t.scissor.set(d.i0 - 2, d.j0 - 2, d.i1 - d.i0 + 5, d.j1 - d.j0 + 5); else t.scissor.set(0, 0, N, N); p.render(r2, t); } };
  land.fields(r); G.uNrm.value = nrm.texture; G.uField.value = fld.texture;
  const hex = (h) => new THREE.Color(h), R = Y.REGION_LIST.map((q) => LOOK[q.id]), pal = (f) => ({ value: R.map(f) });
  for (const [key, f] of [['uPalA', (q) => hex(q.a[0])], ['uPalB', (q) => hex(q.b[0])], ['uPalR', (q) => hex(q.rock[0])]]) {
    const t = rt(M, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }), p = new Pass(/* glsl */`uniform vec3 uP[17]; vec3 at(ivec2 i){ vec4 t=texelFetch(uSkyMap,clamp(i,ivec2(0),ivec2(1023)),0); return mix(uP[int(t.r*255.+.5)],uP[int(t.g*255.+.5)],t.b); }
      void main(){ vec2 xz=(vUv-.5)*uWorld; vec2 w=xz+(textureLod(uNoise,xz*.0031,0.).rg-.5)*60.+(textureLod(uNoise,xz*.013,0.).rg-.5)*24.; vec2 q=wuv(w)*1024.-.5,f=fract(q); ivec2 i=ivec2(floor(q)); vec3 c=mix(mix(at(i),at(i+ivec2(1,0)),f.x),mix(at(i+ivec2(0,1)),at(i+ivec2(1,1)),f.x),f.y);
      vec4 n=textureLod(uNoise,xz*.0019,0.); c*=mix(vec3(1.10,1.02,.86),vec3(.88,1.,1.04),smoothstep(.35,.65,n.r)); c*=.86+.28*n.g; gl_FragColor=vec4(sqrt(clamp(c,0.,1.)),1.); }`, { uP: pal(f), uSkyMap: { value: G.uId.value } });
    p.render(r, t); p.dispose(); G[key].value = t.texture;
  }
}

export const TERRAIN_GLSL = /* glsl */`
uniform sampler2D uPalA,uPalB,uPalR; uniform highp sampler2D uId; uniform mediump sampler2DArray uTex;
uniform vec4 uLay[17],uPar[17],uExt[17]; uniform vec3 uSandC[17],uPathC[17],uCanC[17],uFlo[34]; uniform vec4 uIce,uCrater; uniform vec3 uSkyL; uniform float uTreeD;
float gRough,gAO; vec3 gEmis,gN;
vec4 gt(float l,vec2 p,float f){ vec4 a=texture(uTex,vec3(p*.23,l));
  #if DETAIL>0
  if(f>.01) a=mix(a,texture(uTex,vec3(p.yx*.047+.37,l)),f*.78);
  #endif
  return a; }
vec4 terrain(vec3 P,float dist){
  vec2 xz=P.xz; vec4 nt=Nt(xz); vec3 N=Nd(nt); gAO=nt.b; gEmis=vec3(0.);
  vec4 a=texture2D(uNoise,xz*.0047),b=texture2D(uNoise,xz*.037),c=texture2D(uNoise,xz*.0113);
  vec2 w=xz+(b.rg-.5)*16.+(a.ba-.5)*34.; vec4 it=texelFetch(uId,ivec2(clamp(wuv(w),0.,.9999)*1024.),0); float rnd=clamp((c.r*.55+b.g*.45-.5)*2.6+.5,.02,.98); int id=int((rnd<it.b?it.g:it.r)*255.+.5);
  vec4 L=uLay[id],K=uPar[id]; vec4 c1=texture2D(uCtrl1,wuv(xz+(b.rg-.5)*7.)),c2=texture2D(uCtrl2,wuv(xz+(b.gb-.5)*9.));
  vec3 cA=texture2D(uPalA,wuv(xz)).rgb,cB=texture2D(uPalB,wuv(xz)).rgb; cA*=cA; cB*=cB; float f=smoothstep(12.,75.,dist),far=smoothstep(260.,900.,dist);
  vec4 dA=gt(L.x,xz,f),dB=gt(L.y,xz,f); float pw0=.10+.16*smoothstep(150.,900.,dist); float pm=smoothstep(.50-pw0,.50+pw0,c2.r*.9+(dB.g-dA.g)*.4+(b.a-.5)*.35); vec4 g=mix(dA,dB,pm); vec3 col=mix(cA,cB,pm)*mix(vec3(.30,.34,.38),vec3(1.62,1.60,1.52),g.r); gRough=.95; float str=1.;
  // a third earth in patches: copper soil, sulphur, silver lichen
  { vec4 X=uExt[id]; float xk=floor(X.w*.01),xs=X.w-xk*100.; if(xs>.01){ float xm=smoothstep(.49,.62,c.r*.5+b.r*.22+a.g*.28+(g.g-.5)*.10)*xs; if(xm>.01){ vec4 l=gt(xk,xz,f); col=mix(col,X.rgb*(.34+1.28*l.r)*mix(.8,1.16,b.g),xm); g=mix(g,l,xm*.8); } } }
  // forest floor
  if(c1.r>.03){ float fm=smoothstep(.25,.75,c1.r+(b.r-.5)*.5); vec4 l=gt(2.,xz,f); vec3 lc=mix(vec3(.11,.075,.035),vec3(.10,.13,.045),smoothstep(.4,.6,c.g)); col=mix(col,lc*(.4+1.3*l.r),fm*.72); g=mix(g,l,fm*.7); }
  // far flower fields
  if(c2.b>.03){ float fl=smoothstep(.30,.62,c2.b*.75+(c.r-.5)*.9)*(.35+.65*smoothstep(.45,.6,b.a+b.r*.3)); vec3 fc=mix(uFlo[id*2],uFlo[id*2+1],smoothstep(.42,.58,a.g)); col=mix(col,fc*(.5+.7*g.r),fl*mix(.18,.55,f)); }
  // bare earth where water runs and where the slope is torn
  float bare=c1.a*smoothstep(.3,.8,b.r+.2)*.6; col=mix(col,mix(col,vec3(.21,.155,.10),.6)*(.6+.8*g.r),bare);
  float st=1.-N.y; float beach=smoothstep(4.4,2.2,P.y+(b.r-.5)*2.6)*K.w*smoothstep(.34,.16,st);
  if(beach>.01){ vec4 s=gt(7.,xz,f); vec3 sc=uSandC[id]; col=mix(col,sc*(.55+.9*s.r),beach); g=mix(g,s,beach); }
  if(P.y<-.5){ float sb=smoothstep(-.5,-2.5,P.y)*K.w; vec3 dc=mix(uSandC[id]*.8,vec3(.12,.14,.10),smoothstep(-6.,-30.,P.y+(b.r-.5)*8.)); dc=mix(dc,vec3(.42,.20,.17),smoothstep(.62,.72,b.b+c.r*.3)*smoothstep(-26.,-5.,P.y)*.5); col=mix(col,dc*(.5+1.*g.r),sb*(1.-beach)); }
  vec2 dn=(g.ba*2.-1.);
  // cliffs
  float snowOff=0.;
  float rm=smoothstep(K.x-.05,K.x+.09,st+(b.a-.5)*.12+c1.a*.05-(g.g-.5)*.10); vec3 T=vec3(dn.x,0.,dn.y);
  if(rm>.004){ vec3 an=abs(N); float sx=smoothstep(.38,.62,an.x/(an.x+an.z+.001)); vec3 cR=texture2D(uPalR,wuv(xz)).rgb; cR*=cR; vec2 u1=vec2(P.x,-P.y)*.072,u2=vec2(P.z,-P.y)*.072; vec4 r1=texture(uTex,vec3(u1,L.z)),r2=texture(uTex,vec3(u2,L.z));
    #if DETAIL>0
    r1=mix(r1,texture(uTex,vec3(u1*.19+.3,L.z)),.25+.4*f); r2=mix(r2,texture(uTex,vec3(u2*.19+.6,L.z)),.25+.4*f);
    #endif
    vec4 r=mix(r1,r2,sx); float hz=mix(P.x,P.z,sx),fr=smoothstep(60.,420.,dist),flu=texture2D(uNoise,vec2(hz*.0105+a.r*.4,P.y*.0014)).r*.6+texture2D(uNoise,vec2(hz*.041,P.y*.0042+.3)).g*.4; // far cliffs: big ledges and long streaks where water runs
    if(fr>.01){ vec4 r3=mix(texture(uTex,vec3(u1*.055+.21,L.z)),texture(uTex,vec3(u2*.055+.73,L.z)),sx); r=mix(r,vec4(clamp((r3.rg-.5)*1.5+.5,0.,1.),r3.ba),fr*.72); }
    float y=P.y+(a.r-.5)*26.+(c.g-.5)*9.; float bn=texture2D(uNoise,vec2(y*.0085,.31)).r,b2=texture2D(uNoise,vec2(y*.031,.77)).g; vec3 rc=cR*(.34+1.32*r.r)*mix(1.,mix(.62,1.34,smoothstep(.36,.64,flu)),.35+.55*fr); snowOff=((flu-.5)*1.9+(r.g-.5)*.55)*rm*(.35+.65*fr); rc*=mix(vec3(1.),mix(vec3(.66,.58,.58),vec3(1.30,1.22,1.08),smoothstep(.36,.64,bn*.6+b2*.4)),K.y*.85); rc=mix(rc,rc*vec3(.78,.95,.66),c1.r*.6*smoothstep(.75,.45,st));
    col=mix(col,rc,rm); gRough=mix(gRough,.84,rm); vec2 rn=r.ba*2.-1.; vec3 t1=vec3(rn.x,-rn.y,0.),t2=vec3(0.,-rn.y,rn.x); T=mix(T,mix(t1,t2,sx)*1.25,rm); g=mix(g,r,rm); }
  // the rock round the Skylight looks like the cave below it
  { float sk=smoothstep(uSkyL.z*2.1,uSkyL.z*1.25,length(P.xz-uSkyL.xy)+(b.r-.5)*30.)*smoothstep(125.,85.,P.y); col=mix(col,mix(vec3(.17,.15,.215),vec3(.26,.22,.27),c.r)*(.35+1.35*g.r),sk*.9); }
  // roads
  float rd=nt.a*32.-4.; float pw=smoothstep(.9,-.7,rd+(b.a-.5)*2.4+(g.g-.5)*1.2)*(1.-rm*.7)*step(-.4,P.y); if(pw>.01){ vec4 s=gt(L.w,xz,f*.6); vec4 du=gt(3.,xz,f*.5); float dust=smoothstep(.42,.60,b.r*.45+c.g*.35+a.b*.2+(.5-s.g)*.45)*.8; vec3 pc=mix(uPathC[id]*(.40+1.2*s.r)*mix(.82,1.14,b.g),uPathC[id]*mix(vec3(1.),vec3(1.06,.90,.70),.8)*(.42+1.0*du.r),dust); s=mix(s,du,dust); col=mix(col,pc,pw*.94); T=mix(T,vec3(s.b*2.-1.,0.,s.a*2.-1.),pw); g=mix(g,s,pw); gRough=mix(gRough,.88,pw); }
  // heat of the volcano
  if(c2.g>.02){ vec4 s=gt(9.,xz,f*.5); float h=smoothstep(.25,.85,c2.g+(b.r-.5)*.4)*(1.-rm*.5); col=mix(col,vec3(.078,.068,.068)*(.5+1.3*s.r),h); g=mix(g,s,h); float cr=smoothstep(.30,.12,s.g)*smoothstep(.62,.95,c2.g+(c.r-.5)*.5)*(1.-pw); gEmis=vec3(3.4,.62,.06)*cr*(.6+.4*sin(uTime*1.1+xz.x*.13+a.r*9.)); float ember=smoothstep(.52,.66,c.r*.5+b.r*.5+(.5-s.g)*.35); gEmis+=vec3(.115,.021,.003)*smoothstep(.45,.98,c2.g)*(.10+.90*ember)*(.45+1.1*smoothstep(.55,.2,s.g))*(1.-pw); } // glow sits in the hollows of the crust, never as one red sheet
  // wet ground
  float wet=max(smoothstep(.35,.9,c1.b)*.75,smoothstep(1.2,.1,P.y)*step(-2.,P.y)); wet=max(wet,uWet*(.55+.45*smoothstep(.55,.35,g.g))*(1.-rm*.4)); 
  // snow
  float sm=c1.g*smoothstep(.66,.36,st+snowOff+(b.g-.5)*.30-(g.g-.5)*-.16)*(1.-pw*.75); sm=max(sm,uSnowfall*smoothstep(.35,.1,st+(b.g-.5)*.4)*.8*smoothstep(-.2,1.,P.y)); sm*=smoothstep(.2,1.6,P.y); if(sm>.01){ vec4 s=gt(8.,xz,f*.6); float k=smoothstep(.25,.65,sm+(.5-g.g)*.3); col=mix(col,mix(vec3(.46,.57,.77),vec3(.77,.82,.89),smoothstep(.34,.60,s.r*.6+b.r*.4+(N.y-.8)*.4)),k); T=mix(T,vec3(s.b*2.-1.,0.,s.a*2.-1.)*1.5+vec3(a.g-.5,0.,a.b-.5)*.35,k); gRough=mix(gRough,.55,k); wet*=1.-k; }
  col*=1.-.45*wet; gRough=mix(gRough,.32,wet); T*=1.-.45*wet;
  // frozen lake
  { vec2 q=(xz-uIce.xy)/uIce.zw; float d=dot(q,q); if(d<1.2&&st<.02&&P.y>300.){ float k=smoothstep(1.15,1.,d+(b.r-.5)*.1); float cr=smoothstep(.045,.0,abs(texture2D(uNoise,xz*.021+b.rg*.05).r-.5))*.7+smoothstep(.03,.0,abs(texture2D(uNoise,xz*.083).g-.5))*.4; vec3 ic=mix(vec3(.10,.27,.36),vec3(.34,.55,.64),smoothstep(.3,.7,c.r)); ic=mix(ic,vec3(.80,.90,.95),clamp(cr,0.,1.)); float dr=smoothstep(.55,.75,c.g+(b.r-.5)*.4); col=mix(col,mix(ic,vec3(.86,.9,.95),dr*.9),k); gRough=mix(gRough,mix(.10,.6,dr),k); T*=1.-k*.85; } }
  { vec2 q=xz-uCrater.xy; float d=length(q),up=P.y-uCrater.w; float l=smoothstep(uCrater.z*2.1,uCrater.z*.75,d)*smoothstep(330.,0.,up)*step(-4.,up); vec3 to=normalize(vec3(-q.x,-.35*d,-q.y)); gEmis+=col*vec3(3.4,.78,.13)*l*l*(.35+.65*max(dot(N,to),0.))*(.35+.65*nt.b)*(.92+.08*sin(uTime*1.7)); }
  // tree tops seen from far away
  float cn=smoothstep(uTreeD*.80,uTreeD*1.25,dist+(b.a-.5)*uTreeD*.5); if(cn>.01&&c1.r>.02){ vec4 t1=texture2D(uNoise,xz*.021),t2=texture2D(uNoise,xz*.0085); float cl=1.-t1.b; cn*=smoothstep(.02,.30,c1.r*1.25+(b.r-.5)*.7+(cl-.55)*.55-.10); vec3 cc=uCanC[id]*mix(vec3(.5,.55,.55),vec3(1.35,1.25,.95),smoothstep(.2,.9,cl*.7+t2.a*.4))*(.8+.4*c.r); cc=mix(cc,vec3(.62,.70,.80),smoothstep(.45,.85,cl+(b.g-.5)*.6)*sm*.75); col=mix(col,cc,cn*.92); vec2 e=vec2(.012,0.); T=mix(T,vec3(texture2D(uNoise,xz*.021+e).b-t1.b,0.,texture2D(uNoise,xz*.021+e.yx).b-t1.b)*5.,cn*.8); gAO=mix(gAO,gAO*(.65+.35*cl),cn); gRough=mix(gRough,.95,cn); }
  col*=mix(.9,1.12,c.a)*mix(.88,1.1,a.g); gN=normalize(N+T*mix(1.05,.5,far)); return vec4(col*mix(.72,1.,nt.b),1.);
}`;

/** Draws the land as one instanced patch, chosen each frame from a quadtree. */
export class TerrainMesh {
  constructor(quality, land, tex) {
    const n = this.n = quality.patch || 32; this.k = quality.lodK || 2.6; this.land = land; const max = this.max = 900;
    const pos = [], idx = []; for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) pos.push(i / n, 0, j / n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; if ((i + j) & 1) idx.push(a, c, b, b, c, d); else idx.push(a, c, d, a, d, b); }
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); this.inst = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); this.inst.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iP', this.inst); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
    const R = Y.REGION_LIST.map((r) => LOOK[r.id]), col = (h) => new THREE.Color(h), v4 = (f) => ({ value: R.map((q, i) => new THREE.Vector4(...f(q, IDS[i]))) }), ice = Y.LAKES.find((l) => l.kind === 'ice');
    this.uH = { value: 0 }; const cv = land.cave;
    this.uniforms = { uGrid: { value: n }, uLodK: { value: this.k }, uCamH: this.uH, uPalA: G.uPalA, uPalB: G.uPalB, uPalR: G.uPalR, uId: G.uId, uTex: { value: tex }, uTreeD: { value: quality.treeDist || 600 }, uCaveT: { value: land.tCave }, uCaveB: { value: new THREE.Vector4(cv.x, cv.z, cv.cell, cv.n) }, uCrater: { value: new THREE.Vector4(Y.CRATER.x, Y.CRATER.z, Y.CRATER.r, Y.CRATER.lava) }, uSkyL: { value: new THREE.Vector3(Y.SKYLIGHT.x, Y.SKYLIGHT.z, Y.SKYLIGHT.r) }, uIce: { value: new THREE.Vector4(ice.x, ice.z, ice.rx, ice.rz) },
      uLay: v4((q) => [q.a[1], q.b[1], q.rock[1], q.path[1]]), uPar: v4((q, id) => [q.steep, q.band, 0, { mirefen: 0.55, cinderhorn: 0.9, frostmantle: 0.8 }[id] ?? 1]), uExt: v4((q) => { const c = col(q.extra?.[0] || '#000000'); return [c.r, c.g, c.b, q.extra ? q.extra[1] * 100 + q.extra[2] : 0]; }), uSandC: { value: R.map((q) => col(q.sand)) }, uPathC: { value: R.map((q) => col(q.path[0])) }, uCanC: { value: R.map((q) => col(q.canopy)) }, uFlo: { value: R.flatMap((q) => [col(q.flower[0]), col(q.flower[1])]) } };
    const mat = this.mat = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, envMapIntensity: 0.35 }); mat.defines = { ...mat.defines, DETAIL: quality.name === 'low' ? 0 : 1 };
    patch(mat, {
      key: 'terrain', uniforms: this.uniforms,
      vHead: `attribute vec4 iP; uniform float uGrid,uLodK,uCamH,uTreeD; varying float vDist;
        float HL(vec2 p,float l){ if(l<=0.) return Hx(p); if(l<1.) return mix(Hx(p),Hb(p,1),l); l=min(l,5.999); int i=int(l); return mix(Hb(p,i),Hb(p,i+1),fract(l)); }`,
      normal: 'vec3 objectNormal=vec3(0.,1.,0.);',
      begin: `float cs=iP.z/uGrid; vec2 wp2=iP.xy+position.xz*iP.z; float ds=length(vec3(wp2-uCam.xz,uCamH)),r1=uLodK*2.*iP.z; float mo=iP.w>4.5?0.:clamp((ds/r1-.72)/.24,0.,1.); vec2 q2=position.xz*uGrid; wp2-=fract(q2*.5)*2.*cs*mo; float lod=log2(cs*(1.+mo)/4.); vec3 transformed=vec3(wp2.x,HL(wp2,lod),wp2.y); vDist=ds;
        float fo=smoothstep(uTreeD*.85,uTreeD*1.15,ds); if(fo>0.){ float ca=textureLod(uCtrl1,wuv(wp2),0.).r; transformed.y+=fo*smoothstep(.3,.75,ca)*(5.+7.*textureLod(uNoise,wp2*.0113,0.).b); }`,
      fHead: `varying float vDist; uniform highp sampler2D uCaveT; uniform vec4 uCaveB;
        bool inCave(vec3 P){ vec2 u=(P.xz-uCaveB.xy)/uCaveB.z-.5; if(u.x<0.||u.y<0.||u.x>=uCaveB.w-1.||u.y>=uCaveB.w-1.) return false; ivec2 i=ivec2(u); vec2 f=fract(u); vec2 v=mix(mix(texelFetch(uCaveT,i,0).rg,texelFetch(uCaveT,i+ivec2(1,0),0).rg,f.x),mix(texelFetch(uCaveT,i+ivec2(0,1),0).rg,texelFetch(uCaveT,i+ivec2(1,1),0).rg,f.x),f.y); return v.y>v.x+.3&&P.y>v.x+.25&&P.y<v.y; }\n` + TERRAIN_GLSL,
      clip: 'if(inCave(vWPos)) discard;',
      color: 'diffuseColor=terrain(vWPos,length(vWPos-uCam));', rough: 'roughnessFactor=gRough;', fNormal: 'normal=normalize((viewMatrix*vec4(gN,0.)).xyz);', ao: 'reflectedLight.indirectDiffuse*=.34+.66*gAO; reflectedLight.indirectSpecular*=gAO*gAO;',
      emissive: `totalEmissiveRadiance+=gEmis; if(vWPos.y<0.&&uCam.y<6.){ vec2 q=vWPos.xz*.13; float k1=texture2D(uNoise,q+uTime*.013).b,k2=texture2D(uNoise,q*1.3-uTime*.017).b; totalEmissiveRadiance+=diffuseColor.rgb*uSunCol*smoothstep(.55,.95,k1*k2*2.2)*.5*exp(vWPos.y*.12)*max(uSunDir.y,0.)*(1.-uNight); }`,
    });
    this.mesh = new THREE.Mesh(g, mat); this.mesh.frustumCulled = false; this.mesh.receiveShadow = true; this.mesh.matrixAutoUpdate = false; this.fr = new THREE.Frustum(); this.m4 = new THREE.Matrix4(); this.box = new THREE.Box3(); this.count = 0;
  }
  update(cam) {
    const c = cam.position, L = this.land; this.uH.value = Math.max(0, c.y - L.height(c.x, c.z)) * 0.85; this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); this.fr.setFromProjectionMatrix(this.m4); this.count = 0; this.cx = c.x; this.cz = c.z;
    this.node(-W / 2, -W / 2, W, 8, 0, 0); this.mesh.geometry.instanceCount = this.count; this.inst.clearUpdateRanges(); this.inst.addUpdateRange(0, this.count * 4); this.inst.needsUpdate = true;
  }
  node(x, z, s, l, i, j) { // l = level in the pyramid of heights, 0 = 32 m squares
    const m = this.land.mm[l], k = j * m[2] + i, b = this.box; b.min.set(x, m[0][k] - 1, z); b.max.set(x + s, m[1][k] + 13, z + s); if (!this.fr.intersectsBox(b)) return;
    const dx = Math.max(x - this.cx, 0, this.cx - x - s), dz = Math.max(z - this.cz, 0, this.cz - z - s), d = Math.hypot(dx, dz, this.uH.value);
    if (l > 5 || (l > 0 && d < this.k * s)) { const h = s / 2; for (let v = 0; v < 2; v++) for (let u = 0; u < 2; u++) this.node(x + u * h, z + v * h, h, l - 1, i * 2 + u, j * 2 + v); return; }
    if (this.count < this.max) { const a = this.inst.array, o = this.count++ * 4; a[o] = x; a[o + 1] = z; a[o + 2] = s; a[o + 3] = l; }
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
