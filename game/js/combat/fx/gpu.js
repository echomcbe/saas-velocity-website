// Shared parts of every effect: common uniforms and GLSL, and an instance pool that uploads only what changed.
import * as THREE from 'three';

export const U = {
  uT: { value: 0 }, uNoise: { value: null }, uSpr: { value: null }, uSig: { value: null }, uGround: { value: null },
  uSunD: { value: new THREE.Vector3(0.4, 0.8, 0.3) }, uSunC: { value: new THREE.Color(1, 0.95, 0.85) }, uPaint: { value: new THREE.Vector2(0, 1) }, uAmbC: { value: new THREE.Color(0.45, 0.5, 0.55) },
};
/** how much slower a thing of size s moves than one of size 1: a giant takes its time, a wren is quick */
export const paceOf = (s) => (s > 1.3 ? Math.min(2, Math.pow(s / 1.3, 0.42)) : s < 0.8 ? Math.max(0.72, Math.pow(s / 0.8, 0.3)) : 1);
/** more pieces for big effects, fewer for tiny ones; keeps inside the budget */
export const manyOf = (s) => (s > 1.3 ? Math.min(1.8, Math.sqrt(s / 1.3)) : s < 0.6 ? 0.7 : 1);
/** the lowest point of a body: creatures of the sea have their place in the middle of the trunk, all others at their feet */
export const footOf = (a) => (a.low ? a.pos.y - (a.medium === 'water' ? a.low : Math.max(a.low, a.float || 0)) : a.pos.y);
/** how far the body reaches up from there */
export const tallOf = (a) => (a.low ? a.pos.y + (a.above || a.low) - footOf(a) : a.height || 1.8);
export const PATCHES = 8, PN = 17; // ground tiles: 8 x 8 of 17 x 17 heights

export const COMMON = /* glsl */`
precision highp float; precision highp int;
#define PI 3.14159265
#define TAU 6.2831853
uniform float uT; uniform sampler2D uNoise,uSpr,uSig; uniform vec3 uSunD,uSunC,uAmbC; uniform vec2 uPaint;
float h1(float n){ return fract(sin(n*127.1+3.7)*43758.5453); }
mat2 rot(float a){ float c=cos(a),s=sin(a); return mat2(c,-s,s,c); }
vec4 nz(vec2 p){ return texture2D(uNoise,p); }
`;
export const VERT = COMMON + /* glsl */`
uniform highp sampler2D uGround;
// height of the ground at xz, from the small tile sampled when the effect began (half size < 0: flat ground at height pt.x). pt = centre x, centre z, half size, tile number
float gh(vec2 xz,vec4 pt){ if(pt.z<0.) return pt.x; vec2 g=clamp((xz-pt.xy)/pt.z*.5+.5,0.,1.)*16.; vec2 i=min(floor(g),15.),f=g-i; int n=int(pt.w+.5); ivec2 o=ivec2(n%${PATCHES},n/${PATCHES})*${PN}+ivec2(i);
  float a=texelFetch(uGround,o,0).r,b=texelFetch(uGround,o+ivec2(1,0),0).r,c=texelFetch(uGround,o+ivec2(0,1),0).r,d=texelFetch(uGround,o+ivec2(1,1),0).r; return mix(mix(a,b,f.x),mix(c,d,f.x),f.y); }
const vec4 GONE=vec4(2.,2.,2.,1.);
float back(float x){ float y=clamp(x,0.,1.)-1.; return 1.+y*y*(2.9*y+1.9); }
float outc(float x){ x=1.-clamp(x,0.,1.); return 1.-x*x*x; }
`;
export const FRAG = COMMON + /* glsl */`
// what is inside a shadow: nearly black by day, deep colour at night, so that the shape stays readable on dark ground too
vec3 night(vec3 A){ return mix(vec3(.010,.007,.026),A*.13+vec3(.004,.004,.012),clamp(1.-uSunC.g*1.5,0.,1.)); }
// small round stars, one at most in every square of p
float dots(vec2 p){ vec2 i=floor(p),f=fract(p)-.5; float r=h1(i.x*17.3+i.y*5.13),q=h1(r*91.7+1.); vec2 o=(vec2(h1(r*47.+3.),q)-.5)*.55; float s=.045+.10*q*q; return smoothstep(s,s*.45,length(f-o))*step(.60,r); }
// c = light or paint colour, a = cover, add = 0 paint .. 1 pure light. Blending is ONE, ONE_MINUS_SRC_ALPHA, so paint and light share one draw call.
// uPaint: x = how pale the sunlit floor is (snow, sand, white stone): colours get deeper and cover more, so that light on white still reads. y = how much light may shine through
void put(vec3 c,float a,float add){ a=clamp(a,0.,1.); if(a<.004) discard; add*=uPaint.y;
  if(uPaint.x>.01){ c=max(c,0.); float m=max(max(c.r,c.g),max(c.b,1e-3)); float w=min(min(c.r,c.g),c.b)*.62*uPaint.x; c=(c-w)/max(m-w,1e-3); c=pow(max(c,1e-4),vec3(1.+.4*uPaint.x))*m*(1.-.2*uPaint.x); a=mix(a,a*(2.-a),uPaint.x*.8); }
  #if defined(TONE_MAPPING)
  c=toneMapping(c);
  #endif
  c=linearToOutputTexel(vec4(max(c,0.),1.)).rgb; gl_FragColor=vec4(c*a,a*(1.-clamp(add,0.,1.))); }
vec3 lit(){ return uAmbC+uSunC*.55; }
float edge(float d,float w){ return smoothstep(w,0.,abs(d)); }
`;

const QUAD = new THREE.PlaneGeometry(2, 2);
export const quad = () => QUAD;

export function material(vs, fs, o = {}) {
  return new THREE.ShaderMaterial({
    uniforms: o.uniforms ? { ...U, ...o.uniforms } : U, vertexShader: VERT + vs, fragmentShader: FRAG + fs, side: o.side ?? THREE.DoubleSide, defines: o.defines || {},
    ...(o.opaque ? {} : { transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor, premultipliedAlpha: true }),
    depthTest: o.depthTest ?? true, polygonOffset: !!o.offset, polygonOffsetFactor: o.offset || 0, polygonOffsetUnits: o.offset || 0,
  });
}

/** Draws programs a few times unseen as soon as the world is drawn, so that none has to be built in the middle of a fight, just when somebody should dodge. mats: materials for skinned bodies, whose numbers stand on "nothing to see". They must stay alive, or the program is thrown away again */
export function rehearse(parent, mats) {
  const g = new THREE.BufferGeometry(), z = (n) => new THREE.Float32BufferAttribute(new Float32Array(n * 3), n); g.setAttribute('position', z(3)); g.setAttribute('normal', z(3)); g.setAttribute('uv', z(2)); g.setAttribute('skinIndex', z(4)); g.setAttribute('skinWeight', z(4)); const bone = new THREE.Bone(), sk = new THREE.Skeleton([bone]), box = new THREE.Box3(new THREE.Vector3(-1, -1, -1), new THREE.Vector3(1, 1, 1)), ball = new THREE.Sphere(new THREE.Vector3(), 1), all = [];
  for (const m of mats) { const s = new THREE.SkinnedMesh(g, m); s.bind(sk, new THREE.Matrix4()); s.boundingBox = box; s.boundingSphere = ball; s.frustumCulled = false; s.name = 'fx-warm'; s.renderOrder = 1; let n = 0; s.onAfterRender = () => { if (++n > 4) s.visible = false; }; parent.add(s); all.push(s); }
  return () => { for (const s of all) s.removeFromParent(); g.dispose(); sk.dispose(); };
}

/** Instances live in one interleaved buffer. Slots are reused when their time is up; `ring` pools simply go round. */
export class Pool {
  constructor(parent, base, vecs, cap, mat, { order = 20, ring = false, name = 'fx' } = {}) {
    this.F = vecs * 4; this.cap = cap; this.ring = ring; this.end = new Float32Array(cap).fill(-1); this.gen = new Uint32Array(cap); this.high = 0; this.cur = 0; this.last = -1; this.lo = 1e9; this.hi = -1;
    this.data = new Float32Array(this.F * cap); this.ib = new THREE.InstancedInterleavedBuffer(this.data, this.F, 1); this.ib.setUsage(THREE.DynamicDrawUsage); this.plo = 1e9; this.phi = -1; this.ib.onUpload(() => { this.plo = 1e9; this.phi = -1; }); this.warm = 0;
    const g = (this.geo = new THREE.InstancedBufferGeometry()); g.index = base.index; for (const k of Object.keys(base.attributes)) g.setAttribute(k, base.attributes[k]);
    for (let i = 0; i < vecs; i++) g.setAttribute('i' + i, new THREE.InterleavedBufferAttribute(this.ib, 4, i * 4)); g.instanceCount = 0;
    this.mat = mat; this.mesh = new THREE.Mesh(g, mat); this.mesh.frustumCulled = false; this.mesh.renderOrder = order; this.mesh.name = 'fx-' + name; this.mesh.matrixAutoUpdate = false; this.mesh.castShadow = this.mesh.receiveShadow = false; this.mesh.onAfterRender = () => { this.warm++; }; parent.add(this.mesh);
  }
  /** returns the index of a slot that is free until `end`; write to this.data from index*F and call mark(index) */
  slot(now, end) {
    let i = 0;
    if (this.ring) { if (this.last < now) this.cur = this.high = 0; i = this.cur; this.cur = (this.cur + 1) % this.cap; }
    else { let worst = 0, we = Infinity, found = -1; const E = this.end; for (let k = 0; k < this.cap; k++) { if (E[k] < now) { found = k; break; } if (E[k] < we) { we = E[k]; worst = k; } } i = found < 0 ? worst : found; }
    this.end[i] = end; this.gen[i]++; if (end > this.last) this.last = end; if (i >= this.high) this.high = i + 1; this.mark(i); return i;
  }
  mark(i) { if (i < this.lo) this.lo = i; if (i > this.hi) this.hi = i; }
  kill(i, gen) { if (gen !== undefined && this.gen[i] !== gen) return; this.end[i] = -1; this.data[i * this.F + 3] = -1e6; this.mark(i); }
  alive(i, gen, now) { return this.gen[i] === gen && this.end[i] >= now; }
  flush(now) {
    if (this.hi >= 0) { if (this.lo < this.plo) this.plo = this.lo; if (this.hi > this.phi) this.phi = this.hi; this.ib.clearUpdateRanges(); this.ib.addUpdateRange(this.plo * this.F, (this.phi - this.plo + 1) * this.F); this.ib.needsUpdate = true; this.lo = 1e9; this.hi = -1; } // one range that grows until the graphics card has really taken it
    if (this.last < now) this.high = 0; else if (!this.ring) while (this.high > 0 && this.end[this.high - 1] < now) this.high--;
    this.geo.instanceCount = this.high; if (this.warm > 20) this.mesh.visible = this.high > 0; // drawn empty a few times first, so that no shader is built in the middle of a fight
  }
  count(now) { let n = 0; for (let i = 0; i < this.high; i++) if (this.end[i] >= now) n++; return n; }
  dispose() { this.mesh.removeFromParent(); this.geo.dispose(); this.mat.dispose(); }
}

/** Little height maps under effects, so rings, marks and warnings hug hills, floors and bridges. */
export class Ground {
  constructor(game) {
    this.g = game; const n = PATCHES * PN; this.data = new Float32Array(n * n); this.n = n; this.tex = new THREE.DataTexture(this.data, n, n, THREE.RedFormat, THREE.FloatType); this.tex.needsUpdate = true; U.uGround.value = this.tex;
    this.p = []; for (let i = 0; i < PATCHES * PATCHES; i++) this.p.push({ i, x: 0, z: 0, y: 0, half: 0, end: -1, born: -1 });
  }
  at(x, y, z) { const w = this.g.world; const h = w.groundAt ? w.groundAt(x, y, z) : w.heightAt?.(x, z); return Number.isFinite(h) ? h : y; }
  /** a tile covering at least `half` metres around the point; shared by effects that start together */
  tile(x, y, z, half, now, end) {
    let best = null, old = null;
    for (const p of this.p) { if (p.end >= now) { if (now - p.born < 1.5 && Math.abs(p.y - y) < 0.6 && p.half <= half * 2.2 && Math.abs(p.x - x) + half <= p.half + 0.01 && Math.abs(p.z - z) + half <= p.half + 0.01) { if (end > p.end) p.end = end; return p; } } else if (!best) best = p; if (!old || p.end < old.end) old = p; }
    const p = best || old; p.x = x; p.z = z; p.y = y; p.half = half; p.end = end; p.born = now;
    const w = this.g.world, water = w.waterAt?.(x, z) ?? -Infinity, ox = (p.i % PATCHES) * PN, oz = Math.floor(p.i / PATCHES) * PN, cy = Math.max(this.at(x, y + 0.6, z), water), lim = 1.2 + half * 0.8;
    for (let j = 0; j < PN; j++) for (let i = 0; i < PN; i++) { let h = this.at(x + (i / 16 * 2 - 1) * half, Math.max(y, cy) + 0.8, z + (j / 16 * 2 - 1) * half); if (h < water) h = water; h = Math.min(cy + lim, Math.max(cy - lim, h)); this.data[(oz + j) * this.n + ox + i] = h; }
    this.tex.needsUpdate = true; return p;
  }
  dispose() { this.tex.dispose(); }
}
