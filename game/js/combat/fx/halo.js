// The 168 rings of the world: every one its own real ring, all of them one mesh and one drawing. They lie as a great circle on the floor, wake, fly up and hang between the horns of Aeonyx, where they move when he moves his head.
//   const H = fx.halo({at, radius, ring, bed})   at: middle of the circle on the floor. bed: the 168 prints in the floor of the Halo (world/places/halo_bed.js). radius: how far the outermost crests reach. ring: size of the rings against the usual one (1)
//   H.lie(at, radius)   H.rise(time, {follow: bone, radius, ring})   H.follow(bone)   H.hold({at, quat, radius}, time)   H.scatter(time)
//   H.light(cls | id | null, 0..1, time)   H.spin(speed)   H.step(id, {to, time, size}) -> {pos, back(time)}   H.spot(id, out)   H.quake(k)   H.ember (colour of the lit class)   H.onland = (cls, n) => {}
// The mesh is baked from js/rings/designs by tools/halo_bake.mjs into assets/fx/halo.bin; the skin is the skin of the real rings.
import * as THREE from 'three';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { material, quad, U } from './gpu.js';
import { pal } from './palette.js';

import { HALO_ORDER } from '../../rings/designs/halo.js';

export const CIRCLE = ['fire', 'earth', 'light', 'electric', 'poison', 'leaf', 'water', 'ice', 'sky', 'dark', 'magic', 'fairy']; // the order in the baked file: fourteen rings each. Where a class hangs in the circle is said by HALO_ORDER of the ring maker
const N = 168, ROWS = 4, TAU = Math.PI * 2, clamp = THREE.MathUtils.clamp, lerp = THREE.MathUtils.lerp, soft = (x) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
/** three circles: seven rings of a class outside, five in the middle, its two legends inside. r where, s half the width of a ring (the circle is 1). A crest stands about 1.1 s above its ring. z: every circle hangs a little before the one outside of it, and neighbours lie over each other like scales */
const TIER = [{ n: 7, r: 0.904, s: 0.040, w: 0.96, z: 0 }, { n: 5, r: 0.790, s: 0.046, w: 0.95, z: 0.018 }, { n: 2, r: 0.632, s: 0.068, w: 0.92, z: 0.036 }];
const SEAT = Array.from({ length: N }, (_, i) => { const c = Math.floor(i / 14), o = HALO_ORDER.indexOf(CIRCLE[c]), j = i % 14, t = j < 7 ? 0 : j < 12 ? 1 : 2, m = j - [0, 7, 12][t], T = TIER[t]; return { c, o, t, a: ((o + 0.5 + ((m + 0.5) / T.n - 0.5) * T.w) / 12) * TAU, r: T.r, s: T.s, z: T.z + (m & 1 ? 0.007 : -0.007), h: (i * 0.61803) % 1, g: (i * 0.75488) % 1 }; });

let file = null;
/** the baked rings, loaded once */
export function haloData() {
  return (file ||= (async () => {
    await MeshoptDecoder.ready; const f = await (await fetch(new URL('../../../assets/fx/halo.bin', import.meta.url))).arrayBuffer(), n = new DataView(f).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(f, 4, n))), a = 4 + n, count = H.near + H.far + H.veil, V = new Uint8Array(H.verts * H.stride), I = new Uint8Array(count * 4);
    MeshoptDecoder.decodeVertexBuffer(V, H.verts, H.stride, new Uint8Array(f, a, H.vb)); MeshoptDecoder.decodeIndexBuffer(I, count, 4, new Uint8Array(f, a + H.vb, H.ib)); const ix = new Uint32Array(I.buffer), d = new DataView(V.buffer), v = H.verts, L = { position: [Int16Array, 3, true], aNo: [Uint8Array, 1, false], normal: [Int8Array, 3, true], aC: [Uint8Array, 4, true], aM: [Uint8Array, 4, true], aK: [Uint8Array, 4, false], uv: [Int16Array, 2, true] }, A = {}; for (const k in L) A[k] = new L[k][0](v * (L[k][1] === 3 ? 4 : L[k][1]));
    for (let i = 0, o = 0; i < v; i++, o += H.stride) { for (let q = 0; q < 3; q++) { A.position[i * 4 + q] = d.getInt16(o + q * 2, true); A.normal[i * 4 + q] = d.getInt8(o + 8 + q); } A.aNo[i] = d.getInt16(o + 6, true); for (let q = 0; q < 4; q++) { A.aC[i * 4 + q] = V[o + 12 + q]; A.aM[i * 4 + q] = V[o + 16 + q]; A.aK[i * 4 + q] = V[o + 20 + q]; } A.uv[i * 2] = d.getInt16(o + 24, true); A.uv[i * 2 + 1] = d.getInt16(o + 26, true); }
    const at = {}; for (const k in L) at[k] = new THREE.BufferAttribute(A[k], L[k][1] === 3 ? 4 : L[k][1], L[k][2]); const geo = (from, len) => { const g = new THREE.BufferGeometry(); for (const k in at) g.setAttribute(k, at[k]); g.setIndex(new THREE.BufferAttribute(ix.slice(from, from + len), 1)); return g; };
    return { ...H, no: Object.fromEntries(H.rings.map((r, i) => [r.id, i])), near: geo(0, H.near), far: geo(H.near, H.far), veil: H.veil ? geo(H.near + H.far, H.veil) : null };
  })().catch((e) => { file = null; throw e; }));
}

const HEAD = /* glsl */`
attribute float aNo; uniform highp sampler2D uSeat; uniform vec2 uFit; uniform vec3 uHue[12]; varying vec4 vLit; varying vec3 vHue; varying vec2 vRim;
mat4 seat(){ int i=int(aNo+.5); vec4 a=texelFetch(uSeat,ivec2(i,0),0),b=texelFetch(uSeat,ivec2(i,1),0),c=texelFetch(uSeat,ivec2(i,2),0); if(texelFetch(uSeat,ivec2(i,3),0).w>.5) return mat4(0.); return mat4(a.x,b.x,c.x,0.,a.y,b.y,c.y,0.,a.z,b.z,c.z,0.,a.w,b.w,c.w,1.); }
`;
/** the skin of the real rings, but every corner asks first where its ring is */
function skin(src, u, extra = '') {
  const m = new THREE.MeshStandardMaterial({ envMap: src.envMap, envMapIntensity: 1 }); m.name = 'halo'; m.customProgramCacheKey = () => 'halo' + extra;
  m.onBeforeCompile = (s) => {
    src.onBeforeCompile(s); Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('aK, aSpin; attribute vec3 aPiv;', 'aK; const vec4 aSpin=vec4(0.); const vec3 aPiv=vec3(0.);' + HEAD).replaceAll('uv.x', '(uv.x*uFit.y)').replace('void main() {', 'void main() { mat4 S_=seat(); vec3 P_=position*uFit.x; vLit=texelFetch(uSeat,ivec2(int(aNo+.5),3),0); vHue=uHue[int(aNo+.5)/14]; vRim=P_.xy;')
      .replace('vec3 objectNormal=spinV(normal);', 'vec3 objectNormal=normalize(mat3(S_)*normal);').replace('flutter(position,normal)', 'flutter(P_,normal)').replace('vP=position;', 'vP=P_;').replace('vT=uv;', 'vT=uv*uFit.y;').replace('vS=length(modelMatrix[0].xyz);', 'vS=length(S_[0].xyz); transformed=(S_*vec4(transformed,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vLit; varying vec3 vHue; varying vec2 vRim; uniform float uFar;').replace('vec3 tint=base;', 'base=mix(base,vHue*(.10+.9*dot(base,vec3(.35,.5,.15))),uFar); vec3 tint=base;').replace('totalEmissiveRadiance+=em*uPower;', 'totalEmissiveRadiance+=em*uPower*(1.+vLit.x*.9)+vHue*vLit.x*(.08+.85*pow(1.-nv,2.2)+.5*smoothstep(.86,.70,length(vRim)))*(.35+.65*ao);'); // lit: its own light grows, the edges and the inside of the hole shine in the colour of its class
  }; return m;
}
function shade(u) { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }); m.customProgramCacheKey = () => 'halo-depth'; m.onBeforeCompile = (s) => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + HEAD).replace('#include <begin_vertex>', 'vec3 transformed=(seat()*vec4(position*uFit.x,1.)).xyz;'); }; return m; }

// Light in and round every ring: a thin skin of light in the hole when it is lit, a soft glow in its plane, a tail while it flies. On the floor the same faces are its soft shadow.
const GV = /* glsl */`
attribute float aNo; uniform highp sampler2D uSeat; uniform vec3 uHue[12]; uniform float uFloor; varying vec2 vQ; varying vec4 vL; varying vec3 vH; varying float vR;
void main(){ int i=int(aNo+.5); vec4 a=texelFetch(uSeat,ivec2(i,0),0),b=texelFetch(uSeat,ivec2(i,1),0),c=texelFetch(uSeat,ivec2(i,2),0); vL=texelFetch(uSeat,ivec2(i,3),0); vH=uHue[i/14]; vR=aNo; vQ=position.xy*2.3; vec4 p=vec4(position.xy*2.3,-.02,1.); vec3 w=vec3(dot(a,p),dot(b,p),dot(c,p)); gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); if(vL.x+vL.y*uFloor<.004) gl_Position=vec4(2.,2.,2.,1.); }`;
const GF = /* glsl */`
uniform float uFloor; varying vec2 vQ; varying vec4 vL; varying vec3 vH; varying float vR;
void main(){ float d=length(vQ),k=vL.x,a=atan(vQ.y,vQ.x); float n=nz(vec2(a*.318+vR*.13,d*.45-uT*.06)).r,m=nz(vQ*.23+vec2(uT*.03,vR*.31)).g;
  float inside=smoothstep(.80,.74,d),film=inside*(.10+.55*smoothstep(.15,.8,d)*(.5+.9*m)),glow=step(.78,d)*exp(-(d-.95)*3.2)*smoothstep(2.3,1.5,d)*(.55+.8*n);
  vec3 c=mix(vH,vec3(1.),.22*smoothstep(1.15,.9,d)*step(.8,d)*k); float l=k*(film*.9+glow*.55);
  float s=vL.y*uFloor*smoothstep(1.55,.85,d)*(1.-.45*inside); // its shadow on the floor
  if(l+s<.004) discard; put(c*l*1.35/max(l+s,.01),min(1.,l+s*.55),l/(l+s)); }`;

// Three threads of light, one for every circle: the rings hang on them.
const LV = /* glsl */`
attribute vec3 aL; uniform mat4 uPose; uniform vec3 uRow[12]; varying float vS; varying vec3 vH; varying float vA;
void main(){ float a=aL.x*TAU+1.5707963,w=length(uPose[0].xyz); vec4 p=uPose*vec4(cos(a)*aL.z,sin(a)*aL.z,-.012,1.),q=uPose*vec4(cos(a+.02)*aL.z,sin(a+.02)*aL.z,-.012,1.); vec3 e=cameraPosition-p.xyz; float far=length(e); vec3 s=normalize(cross(q.xyz-p.xyz,e)); p.xyz+=s*aL.y*max(.0022*w,far*.0011); vS=aL.y; vA=aL.x; float c=aL.x*12.,i=floor(c),f=c-i-.5; int j=int(mod(i+(f>0.?1.:-1.)+12.,12.)); vH=mix(uRow[int(mod(i,12.))],uRow[j],abs(f)); gl_Position=projectionMatrix*viewMatrix*p; }`;
const LF = /* glsl */`
uniform float uLine; varying float vS; varying vec3 vH; varying float vA;
void main(){ float k=pow(max(0.,1.-abs(vS)),1.5)*(.55+.45*sin(vA*75.4-uT*1.3))*smoothstep(0.,.25,uLine-.75*abs(vA*2.-1.)); if(k<.01) discard; put(mix(vH,vec3(1.),.35*k)*1.25,k*.85,.75); }`;

const m1 = new THREE.Matrix4(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), v4 = new THREE.Vector3(), X = new THREE.Vector3(), Y = new THREE.Vector3(), Z = new THREE.Vector3(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), FZ = new THREE.Vector3(0, 0, 1);
const FLAT = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2);

/** a place where the circle can be: middle, turning, size. The rings lie in its xy plane, crests outwards, faces towards +z */
class Pose { constructor(o = {}) { this.p = new THREE.Vector3(); this.q = new THREE.Quaternion(); this.r = 1; this.k = 1; this.flat = 0; this.bone = null; Object.assign(this, o); } take(o) { this.p.copy(o.p); this.q.copy(o.q); this.r = o.r; this.k = o.k; this.flat = o.flat; this.bone = o.bone; return this; } live() { if (this.bone) { const e = this.bone; e.updateWorldMatrix(true, false); e.matrixWorld.decompose(this.p, this.q, v4); } return this; } }

export class Halo {
  constructor(fx, o = {}) {
    this.fx = fx; this.low = fx.tier === 'low'; this.data = new Float32Array(N * ROWS * 4); this.tex = new THREE.DataTexture(this.data, N, ROWS, THREE.RGBAFormat, THREE.FloatType); this.tex.needsUpdate = true; this.root = new THREE.Group(); this.root.name = 'fx-halo'; fx.root.add(this.root); this.A = new Pose(); this.B = new Pose(); this.go = 1; this.span = 1; this.turn = 0; this.speed = 0.012; this.past = []; this.steps = new Map(); this.shake = 0; this.t = 0; this.wave = 0; this.onland = null;
    this.close = !this.low; this.closeOn = new Set(); this.S = SEAT.map(() => ({ lit: 0, to: 0, rate: 1, flash: 0, big: 1, land: true, p: new THREE.Vector3(), q: new THREE.Quaternion(), s: 0 })); this.ember = new THREE.Color(0, 0, 0); this.hue = CIRCLE.map((c) => { const k = pal(c).main, h = pal(c).hot; return new THREE.Vector3(lerp(k[0], h[0], 0.10), lerp(k[1], h[1], 0.10), lerp(k[2], h[2], 0.10)); });
    this.u = { uSeat: { value: this.tex }, uFit: { value: new THREE.Vector2(1, 1) }, uHue: { value: this.hue }, uRow: { value: HALO_ORDER.map((c) => this.hue[CIRCLE.indexOf(c)]) }, uFloor: { value: 0 }, uFar: { value: 0 }, uPose: { value: new THREE.Matrix4() }, uLine: { value: 0 } }; if (o.at) this.lie(o.at, o.radius || 30, o.ring, o.bed); this.ready = this.load().catch((e) => { console.warn('circle of rings: ' + (e?.message || e)); return false; });
  }
  async load() {
    const g = this.fx.g, [D, R] = await Promise.all([haloData(), import('../../rings/designs/substance.js')]); if (this.dead) return false; this.D = D; if (this.bedWish) this.setBed(this.bedWish); this.u.uFit.value.set(D.big, D.tb); const base = R.materials(g.renderer), high = this.fx.tier === 'high'; this.base = base;
    this.mesh = new THREE.Mesh(this.low ? D.far : D.near, (this.mat = skin(base.solid, this.u))); this.mesh.castShadow = !this.low; this.mesh.receiveShadow = high; this.mesh.customDepthMaterial = this.dark = shade(this.u); this.mesh.name = 'fx-halo-rings';
    if (D.veil && !this.low) { const v = (this.veilMat = base.veil.clone()); v.uniforms = { ...base.veil.uniforms, ...this.u }; v.vertexShader = v.vertexShader.replace('aK, aSpin; attribute vec3 aPiv;', 'aK; const vec4 aSpin=vec4(0.); const vec3 aPiv=vec3(0.);' + HEAD).replaceAll('uv.x', '(uv.x*uFit.y)').replace('void main(){', 'void main(){ mat4 S_=seat(); vec3 P_=position*uFit.x; vLit=vec4(0.); vHue=vec3(0.); vRim=vec2(0.);').replace('flutter(position,normal)', 'flutter(P_,normal)').replace('vP=position;', 'vP=P_;').replace('vT=uv;', 'vT=uv*uFit.y;').replace('vS=length(modelMatrix[0].xyz);', 'vS=length(S_[0].xyz); q=(S_*vec4(q,1.)).xyz;').replace('normalMatrix*spinV(normal)', 'normalMatrix*mat3(S_)*normal'); this.veil = new THREE.Mesh(D.veil, v); this.veil.renderOrder = 19; this.veil.name = 'fx-halo-flames'; }
    const G = new THREE.InstancedBufferGeometry(), Q = quad(); G.index = Q.index; G.setAttribute('position', Q.attributes.position); G.setAttribute('aNo', new THREE.InstancedBufferAttribute(new Float32Array(N).map((_, i) => i), 1)); G.instanceCount = N; this.glow = new THREE.Mesh(G, (this.glowMat = material(GV, GF, { uniforms: this.u, offset: -2 }))); this.glow.renderOrder = 18; this.glow.name = 'fx-halo-glow'; this.glowGeo = G;
    { const g = new THREE.BufferGeometry(), M = 192, p = [], ix = []; for (const T of TIER) { const b = p.length / 3; for (let i = 0; i <= M; i++) { p.push(i / M, -1, T.r + T.s * 0.9, i / M, 1, T.r + T.s * 0.9); if (i < M) ix.push(b + i * 2, b + i * 2 + 1, b + i * 2 + 2, b + i * 2 + 1, b + i * 2 + 3, b + i * 2 + 2); } } g.setAttribute('aL', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('position', g.attributes.aL); g.setIndex(ix); this.lineGeo = g; this.lines = new THREE.Mesh(g, (this.lineMat = material(LV, LF, { uniforms: this.u }))); this.lines.renderOrder = 17; this.lines.name = 'fx-halo-threads'; }
    for (const m of [this.mesh, this.veil, this.glow, this.lines]) if (m) { m.frustumCulled = false; m.matrixAutoUpdate = false; this.root.add(m); }
    this.fx.halos = (this.fx.halos || []).filter((h) => h !== this).concat(this); this.write(0); return true;
  }

  // ---------- where the circle is ----------
  /** all rings lie on the floor, half sunk into it. bed: the places of the prints in the floor of the Halo (BED in js/world/places/halo_bed.js: {id, x, y, z, yaw, pitch, roll, size}), counted from `at` */
  lie(at, radius = 30, ring = 1, bed = null) { this.setBed(bed); this.A.bone = this.B.bone = null; this.B.p.copy(at); this.B.q.copy(FLAT); this.B.r = radius; this.B.k = ring; this.B.flat = 1; this.A.take(this.B); this.go = this.span = 1; this.past.length = 0; for (const s of this.S) s.land = true; return this; }
  setBed(bed) {
    this.bed = null; if (!bed?.length) return; const by = Object.fromEntries(bed.map((b) => [b.id, b])), e = new THREE.Euler(), ids = this.D?.rings.map((r) => r.id); if (!ids) { this.bedWish = bed; return; }
    this.bed = ids.map((id, i) => { const b = by[id] || bed[i]; if (!b) return null; e.set(b.pitch || 0, (b.yaw || 0) + Math.PI, b.roll || 0, 'YXZ'); return { p: new THREE.Vector3(b.x, b.y || 0, b.z), q: new THREE.Quaternion().setFromEuler(e).multiply(FLAT), s: b.size || 1 }; });
  }
  /** hangs in a bone: its middle, z = the axis of the circle */
  follow(bone, radius, ring) { this.B.bone = bone; if (radius) this.B.r = radius; if (ring) this.B.k = ring; this.B.flat = 0; return this; }
  /** from where they are to another place. o: {at, quat, radius, ring, follow}. way: how high the flight goes (1 = the size of the circle), order: 'class' one class after the other, 'all' together */
  hold(o, time = 4, { way = 0.8, order = 'class' } = {}) { this.A.live().take(this.B.live()); this.A.bone = this.B.bone; this.B = new Pose({ r: o.radius || this.B.r, k: o.ring || this.B.k, bone: o.follow || null, flat: o.flat ? 1 : 0 }); if (o.at) this.B.p.copy(o.at); if (o.quat) this.B.q.copy(o.quat); this.B.live(); this.go = 0; this.span = Math.max(0.2, time); this.way = way; this.order = order; q2.copy(this.A.q).invert(); for (const s of this.S) { s.land = false; s.p0 = (s.p0 || new THREE.Vector3()).copy(s.p).sub(this.A.p).applyQuaternion(q2); s.q0 = (s.q0 || new THREE.Quaternion()).copy(q2).multiply(s.q); s.s0 = s.s; } return this; } // every ring starts from where it is at this moment, seen from its old place
  /** the moment that takes the breath away: they tremble, lift off the floor and fly up into the horns, from the root of the horns to their tips, where the last ones meet */
  rise(time = 7, o = {}) { this.wave = 1; return this.hold({ follow: o.follow, at: o.at, quat: o.quat, radius: o.radius || this.B.r / 2, ring: o.ring || this.B.k }, time, { way: 0.9, order: 'horns' }); }
  spin(v) { this.speed = v; return this; }
  quake(k = 1) { this.shake = Math.max(this.shake, k); return this; }

  // ---------- single rings and classes ----------
  has(i, what) { const n = typeof what === 'string' ? this.D?.no[what] : undefined; return n === undefined ? CIRCLE[Math.floor(i / 14)] === what : i === n; }
  /** what: a class, the id of a ring, 'all'. k 0..1. null: everything goes out */
  light(what, k = 1, time = 0.6) { for (let i = 0; i < N; i++) if (what === null || what === 'all' || this.has(i, what)) { const s = this.S[i]; s.to = what === null ? 0 : k; s.rate = 1 / Math.max(0.05, time); } if (k > 0 && CIRCLE.includes(what)) this.lead = what; else if (what === null) this.lead = null; return this; }
  /** where a ring is now */
  spot(id, out = new THREE.Vector3()) { const i = this.D?.no[id]; return i === undefined ? (this.B.live(), out.copy(this.B.p)) : out.copy(this.S[i].p); }
  /** one ring leaves its place, comes to a point, large, turning and shining. to: Vector3 or a function that writes into a vector. The real ring takes the place of the small one */
  step(id, { to, time = 0.9, size = 1.6, stay = Infinity, face = null } = {}) {
    const i = this.D?.no[id]; if (i === undefined) return null; this.steps.get(i)?.end?.(); const s = this.S[i], e = { i, t: 0, T: time, k: 0, out: 1, size, face, pos: s.p, from: new THREE.Vector3().copy(s.p), aim: typeof to === 'function' ? to : (o) => o.copy(to || s.p), stay, back: (T = 0.7) => { e.out = -1; e.T = T; }, end: () => { e.dead = true; this.steps.delete(i); this.real(i, null); } }; this.steps.set(i, e); s.flash = 1; this.real(i, id); return e;
  }
  real(i, id) { const s = this.S[i]; if (s.model) { this.rings?.releaseRing(s.model); s.model = null; } if (!id) return; const put_ = (M) => { this.rings = M; if (this.dead || !(this.steps.has(i) || this.closeOn.has(i)) || s.model) return; const m = M.buildRing({ id, cls: CIRCLE[Math.floor(i / 14)] }, { renderer: this.fx.g.renderer, stage: 3, shadow: !this.low, cull: false }); m.matrixAutoUpdate = false; m.matrixWorldAutoUpdate = true; s.model = m; this.root.add(m); }; if (this.rings) put_(this.rings); else import('../../rings/ringmodel.js').then(put_).catch((e) => console.warn('ring ' + id + ': ' + (e?.message || e))); }

  /** a ring that lies right before your feet is the real one, with everything the ring maker gave it. Five at most, and one new one every quarter of a second */
  closer(i, s, cam, size) {
    if (!cam || this.steps.has(i)) return false; const d = cam.distanceTo(s.p) / size, on = this.closeOn, has = on.has(i); if (has && d > 9.5) { on.delete(i); this.real(i, null); return false; }
    if (!has && d < 7.5 && on.size < 5 && this.t - (this.closeT || -1) > 0.25) { this.closeT = this.t; on.add(i); this.real(i, this.D.rings[i].id); } return on.has(i) && !!s.model;
  }

  // ---------- every frame ----------
  /** where ring i has its place in a pose */
  seat(P, i, p, q) {
    if (P.flat && this.bed?.[i]) { const b = this.bed[i]; p.copy(b.p).add(P.p); q.copy(b.q); return b.s * P.k; }
    const s = SEAT[i], a = s.a + this.turn + Math.PI / 2, c = Math.cos(a), n = Math.sin(a), R = P.r, h = P.flat ? -0.004 * R : R * (s.z + 0.012 * Math.sin(a * 6 + s.t * 2.1 + this.t * 0.5)); v1.set(c * s.r * R, n * s.r * R, h); p.copy(v1).applyQuaternion(P.q).add(P.p);
    Y.set(c, n, 0); X.set(n, -c, 0); m1.makeBasis(X, Y, FZ); q.setFromRotationMatrix(m1); if (!P.flat) { const w = 0.30 * Math.sin(this.t * 0.55 - a * 3 + s.t * 1.3) + 0.10 * Math.sin(this.t * 1.7 + s.h * 40); q3.setFromAxisAngle(UP, w); q.multiply(q3); q3.setFromAxisAngle(FZ, 0.05 * Math.sin(this.t * 1.1 + s.g * 40)); q.multiply(q3); } q.premultiply(P.q); return s.s * R * P.k * (P.flat ? 0.82 : 1);
  }
  update(dt) {
    if (!this.mesh || this.dead) return; this.t += dt; if (!this.B.flat) this.turn += this.speed * dt; /* asleep it lies still, in its own prints */ if (this.go < 1) this.go = Math.min(1, this.go + dt / this.span); this.shake = Math.max(0, this.shake - dt * 0.8); this.write(dt);
  }
  write(dt) {
    const A = this.A, B = this.B.live(), D = this.data, T = this.t, cam = this.fx.g.camera?.position; if (this.go < 1) A.live(); const past = this.past; past.unshift({ t: T, p: B.p.clone(), q: B.q.clone() }); while (past.length > 2 && T - past[past.length - 1].t > 0.8) past.pop(); if (past.length > 90) past.length = 90;
    this.u.uFloor.value = this.go < 1 ? (A.flat ? 1 : 0) + (B.flat ? 1 : 0) : B.flat; let lead = 0, near = 1e9; if (cam) near = Math.abs(cam.distanceTo(B.p) - B.r) / B.r; const FL = 0.42; // share of the whole time that one ring needs for its flight
    for (let i = 0; i < N; i++) {
      const s = this.S[i], e = SEAT[i]; let size = this.seat(B, i, s.p, s.q), hover = B.flat, flying = 0;
      if (this.go < 1) { // in flight
        const f = this.order === 'horns' ? Math.abs((((e.a + 3.1416) / TAU) % 1) * 2 - 1) * 0.86 + e.h * 0.14 : this.order === 'class' ? (e.o + e.g) / 12 : e.h, late = f * (1 - FL), u = clamp((this.go - late) / FL, 0, 1), wake = clamp((this.go - late + 0.16) / 0.16, 0, 1), g = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        v2.copy(s.p0).applyQuaternion(A.q).add(A.p); q1.copy(A.q).multiply(s.q0); const s0 = s.s0, H = B.r * this.way; v1.copy(v2).sub(A.p); X.crossVectors(UP, v1).normalize(); // first straight up, then a great curve round him, then from behind into its place
        const r0 = Math.min(1, v1.length() / Math.max(1, A.r)); v3.copy(v2).addScaledVector(X, H * 0.55 * r0); v3.y += H * (0.55 + 0.4 * e.h); v4.copy(s.p).addScaledVector(X, -H * 0.20); v4.y += H * 0.25 * (e.g - 0.2); const o = 1 - g, b0 = o * o * o, b1 = 3 * o * o * g, b2 = 3 * o * g * g, b3 = g * g * g; s.p.multiplyScalar(b3).addScaledVector(v2, b0).addScaledVector(v3, b1).addScaledVector(v4, b2);
        const lift = A.flat * wake * (1 - g); s.p.y += lift * (0.10 * s0 / Math.max(0.01, e.s) * 0.35 + 0.02 * s0 * Math.sin(T * 38 + e.h * 50) * (1 - u)); q2.copy(q1).slerp(s.q, soft(u * 1.15 - 0.1)); q3.setFromAxisAngle(UP, TAU * (1 + (i & 1)) * soft(u)); s.q.copy(q2).multiply(q3); size = lerp(s0, size, g) * (1 + 0.25 * Math.sin(Math.PI * u)); hover = lerp(A.flat, B.flat, g) * (1 - wake * 0.7); flying = Math.sin(Math.PI * u) * 0.75 + wake * (1 - u) * 0.45; if (u >= 1 && !s.land) { s.land = true; s.flash = 1; this.onland?.(CIRCLE[e.c], i); }
      } else if (B.bone && past.length > 2) { // they hang: each one is a little late when he turns his head
        const lag = 0.06 + 0.16 * e.h + 0.05 * e.t; let k = 0; while (k < past.length - 2 && T - past[k + 1].t < lag) k++; const a = past[k], b = past[k + 1], w = clamp((T - lag - a.t) / Math.min(-1e-4, b.t - a.t), 0, 1); v2.copy(a.p).lerp(b.p, w); q1.copy(a.q).slerp(b.q, w); q2.copy(B.q).invert(); v3.copy(s.p).sub(B.p).applyQuaternion(q2).applyQuaternion(q1).add(v2).sub(s.p); // how far it stays behind
        const d = v3.length(); if (d > 1e-5) { const L = 0.030 * B.r, m = (L * Math.tanh(d / L)) / d; v3.multiplyScalar(m); s.p.add(v3); v3.applyQuaternion(q2); const an = e.a + this.turn + Math.PI / 2; X.set(-Math.sin(an), Math.cos(an), 0).applyQuaternion(B.q); q3.setFromAxisAngle(X, clamp((v3.z / L) * 0.8, -1, 1)); s.q.premultiply(q3); }
      }
      if (this.shake > 0) { s.p.x += this.shake * 0.05 * size * Math.sin(T * 61 + e.h * 90); s.p.y += this.shake * 0.05 * size * Math.sin(T * 53 + e.g * 90); }
      s.lit += clamp(s.to - s.lit, -dt * s.rate, dt * s.rate); s.flash = Math.max(0, s.flash - dt * 1.3); let lit = s.lit;
      if (B.flat || this.go < 1) { const w = Math.pow(0.5 + 0.5 * Math.sin(T * 0.6 - e.a * 2 + e.t * 0.5), 6) * 0.16; lit = Math.max(lit, w * (B.flat || 1 - this.go)); } // asleep: a slow breath of light goes round
      lit = Math.max(lit, 0.14 * (1 - B.flat * 0.5), flying * 0.55, s.flash * 1.15); if (lit > 0.05 && !B.flat && this.go >= 1) { size *= 1 + 0.10 * lit; }
      const st = this.steps.get(i); let hide = this.close && this.closer(i, s, cam, size) ? 1 : 0; if (st) { // called out of the circle
        st.k = clamp(st.k + (st.out * dt) / st.T, 0, 1); st.t += dt; if (st.t > st.stay && st.out > 0) st.back(); const g = soft(st.k); st.aim(v2); v3.copy(s.p); const home = size; s.p.lerp(v2, g); s.p.y += Math.sin(Math.PI * g) * 0.12 * v3.distanceTo(v2); size = lerp(home, st.size, g); if (cam) { Z.copy(cam).sub(s.p).setY(0).normalize(); q1.setFromUnitVectors(FZ, Z); q3.setFromAxisAngle(UP, (1 - g) * 9 + Math.sin(st.t * 1.1) * 0.35); q1.multiply(q3); s.q.slerp(q1, soft(g * 1.6)); } lit = Math.max(lit, 0.55 + 0.45 * g); hide = s.model ? 1 : hide; if (st.k <= 0 && st.out < 0) { st.end(); s.flash = 0.6; hide = 0; } }
      s.s = size; m1.compose(s.p, s.q, v4.setScalar(size)); const E = m1.elements; if (hide) { s.model.matrix.copy(m1); s.model.matrixWorldNeedsUpdate = true; }
      for (let r = 0; r < 3; r++) { const o = (r * N + i) * 4; D[o] = E[r]; D[o + 1] = E[4 + r]; D[o + 2] = E[8 + r]; D[o + 3] = E[12 + r]; } const o = (3 * N + i) * 4; D[o] = lit; D[o + 1] = hover; D[o + 2] = flying; D[o + 3] = hide; if (CIRCLE[e.c] === this.lead) lead = Math.max(lead, s.lit);
    }
    this.tex.needsUpdate = true; this.u.uFar.value = 0.62 * soft((near - 1.6) / 4) * (1 - B.flat); this.u.uPose.value.compose(B.p, B.q, v4.setScalar(B.r)); this.u.uLine.value = B.flat ? 0 : this.go < 1 ? soft((this.go - 0.45) / 0.55) : 1; this.lines.visible = this.u.uLine.value > 0.01; if (this.lead) { const h = this.hue[CIRCLE.indexOf(this.lead)]; this.ember.setRGB(h.x * lead, h.y * lead, h.z * lead); } else this.ember.multiplyScalar(Math.max(0, 1 - dt * 2));
    const fine = !this.low && (this.fx.tier === 'high' || near < 5); if (this.mesh.geometry !== (fine ? this.D.near : this.D.far)) this.mesh.geometry = fine ? this.D.near : this.D.far; if (this.veil) this.veil.visible = near < 7; this.mat.envMapIntensity = 0.42 + 0.5 * this.fx.day;
  }
  dispose() { if (this.dead) return; this.dead = true; for (const st of [...this.steps.values()]) st.end(); for (const i of this.closeOn) this.real(i, null); if (this.fx.halos) this.fx.halos = this.fx.halos.filter((h) => h !== this); this.root.removeFromParent(); this.mat?.dispose(); this.dark?.dispose(); this.veilMat?.dispose(); this.glowMat?.dispose(); this.glowGeo?.dispose(); this.lineGeo?.dispose(); this.lineMat?.dispose(); this.tex.dispose(); }
}
void U;
