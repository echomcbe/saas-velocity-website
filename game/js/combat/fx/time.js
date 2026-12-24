// Kairoth, the Hour That Waits: his shadow runs ahead. The shadow on the ground acts now; the body you see does the same thing some seconds later, out of a memory of poses.
//   const L = fx.late(actor, 3, {lead: {pos, yaw}})   lead: where the one who runs ahead stands; combat steers it and starts motions as always
//   L.pos, L.yaw          the body the player sees      L.now   his own clock      L.shown  the moment of it the body is at      L.age = now - shown
//   L.secs = 1.5          the gap glides there, never jumps      L.hold(on)   his clock stands      L.let(time)   the body catches up
//   L.rewind(secs, time)  -> Promise: both run backwards; his clock is earlier afterwards, and what lay ahead of the body comes once more
//   L.mark({kind: 'circle' | 'lane' | 'cone', x, z, r, len, width, angle, yaw}, t = L.now)   a dark splash where the shadow struck; it fills from the edge and bursts in amber when the body gets there
//   L.when(t)   game time at which the body gets to the moment t, if nothing changes      L.stop()
// How it works: the skin of a creature is moved by one matrix per bone. They are kept thirty times a second together with the place; the drawn skeletons get old ones. The live ones are drawn from above into a small picture, laid flat along a line that turns like the hand of a clock, and that picture lies on the ground as the shadow.
import * as THREE from 'three';
import { material, FRAG } from './gpu.js';

const RATE = 30, KEEP = 230, CELLS = 18, clamp = THREE.MathUtils.clamp, soft = (x) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }, m1 = new THREE.Matrix4(), v1 = new THREE.Vector3(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), p0 = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), BALL = new THREE.Sphere(new THREE.Vector3(), 1e5), turn = (a, b, k) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return a + d * k; };
export const AMBER = [1, 0.47, 0.075], TEAL = [0.004, 0.032, 0.040];

// the live pose from above. r: covered, g: how high the part is that throws it (the higher, the softer)
const MVS = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
uniform vec4 uBox,uSun; varying float vH; // uBox: middle x z, half a side, floor. uSun: direction of the hand x z, its length, 1 / height of the body
void main(){
  #include <skinbase_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 p=modelMatrix*vec4(transformed,1.); float h=max(p.y-uBox.w,0.); vH=clamp(h*uSun.w,0.,1.); vec2 g=p.xz+uSun.xy*h*uSun.z; gl_Position=vec4((g-uBox.xy)/uBox.z*vec2(1.,1.),0.,1.); }`;
const MFS = /* glsl */`varying float vH; void main(){ gl_FragColor=vec4(1.,vH,0.,1.); }`;
const SVS = /* glsl */`varying vec3 vW; void main(){ vW=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`;
const SFS = /* glsl */`
uniform sampler2D uMask; uniform vec4 uBox,uSun; uniform vec3 uAm,uTe; uniform vec4 uK_; varying vec3 vW; // uK_: strength, pulse of the second, running back 0..1, his clock
void main(){ vec2 g=(vW.xz-uBox.xy)/uBox.z,u=g*.5+.5; float out_=max(abs(g.x),abs(g.y)); if(out_>.995) discard; vec2 a=textureLod(uMask,u,3.).rg; if(a.r<.004) discard; float h=clamp(a.g/max(a.r,.02),0.,1.);
  float s=textureLod(uMask,u,.4+h*2.6).r,w=textureLod(uMask,u,3.6).r,in_=smoothstep(.22,.62,s),rim=smoothstep(.10,.42,s)*smoothstep(.95,.50,s)*mix(1.,.45,h);
  float n=nz(vW.xz*.09+uSun.xy*(uK_.w*.05)).r,grain=smoothstep(.80,.95,nz(vW.xz*.55-uSun.xy*uK_.w*mix(.10,-1.1,uK_.z)).a); float k=uK_.x*smoothstep(1.,.86,out_);
  vec3 c=uTe*(.55+1.1*n)+uAm*grain*in_*.10*(1.+3.*uK_.z); float L=rim*(.42+.75*uK_.y+1.4*uK_.z)+smoothstep(.0,.5,w)*(1.-in_)*.10*(1.+uK_.y); float al=clamp(in_*mix(.80,.62,h)+rim*.25,0.,.9); put(mix(c,uAm*1.35,clamp(L*1.1,0.,1.)),clamp(al+L*.35,0.,1.)*k,clamp(L*.75,0.,.8)); }`;

// a blow that is on its way: x z in metres from its place, the way it goes is +z
const BVS = /* glsl */`attribute vec2 aL; varying vec2 vL; varying vec3 vW; void main(){ vL=aL; vW=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`;
const BFS = /* glsl */`
uniform vec3 uAm,uTe; uniform vec4 uS_,uF_; varying vec2 vL; varying vec3 vW; // uS_: kind, r | len, width, half angle. uF_: how full 0..1, burst 0..1, how it comes 0..1, number of its own
float sd(vec2 p){ if(uS_.x<.5) return length(p)-uS_.y; if(uS_.x<1.5){ vec2 q=abs(p-vec2(0.,uS_.y*.5))-vec2(uS_.z*.5,uS_.y*.5); return length(max(q,0.))+min(max(q.x,q.y),0.); } float c=cos(uS_.w),s=sin(uS_.w); return max(length(p)-uS_.y,abs(p.x)*c-p.y*s); }
void main(){ float d=sd(vL),D=uS_.x<.5?uS_.y:uS_.x<1.5?uS_.z*.5:uS_.y*sin(uS_.w)/(1.+sin(uS_.w)); float e=max(fwidth(d),.012),u=uF_.y; if(d>u*D*.35+e) discard;
  float n=nz(vL*.11+uF_.w).r,m=nz(vL*.31-uF_.w).g,x=clamp(-d/D,0.,1.),f=uF_.x*1.04-x-(n-.5)*.10*(1.-uF_.x),full=smoothstep(-.012,.012,f),front=exp(-abs(f)*26.)*step(.001,uF_.x)*step(uF_.x,.999);
  float line=smoothstep(max(.05,e*1.6)+e,max(.05,e*1.6),abs(d+max(.05,e*1.6))),ink=smoothstep(.30,.62,m+.28*full); vec3 c=uTe*(.6+.9*n); float a=mix(.30+.22*ink,.80,full)*step(d,0.),L=line*.9+front*(.55+.6*m); L*=uF_.z; a*=uF_.z;
  if(u>0.){ float k=1.-u; float b=smoothstep(D*.35*u+e,D*.35*u-.6*D*k-.1,d)*k*k; put(mix(uAm,vec3(1.,.93,.72),k*k*.8)*1.8,min(1.,b*(.75+.6*m)),.8); return; }
  put(mix(c,uAm*1.5,clamp(L,0.,1.)),clamp(a+L*.6,0.,1.),clamp(L*.7,0.,.7)); }`;

// where he sets his foot grass grows, flowers and withers, in just the time the body needs to get there
const GVS = /* glsl */`
attribute vec4 aA_,aB_; uniform vec3 uC_; varying vec4 vG; varying float vU,vX; // aA_: place, his clock when it sprang up. aB_: height, turn, lean, number. uC_: his clock, how long it lives, wind
void main(){ float u=(uC_.x-aA_.w-aB_.w*.12)/uC_.y,x=position.x,y=position.y; vU=u; float grow=1.-pow(1.-clamp(u*5.,0.,1.),3.),dry=smoothstep(.55,.95,u),fl=step(.86,aB_.w); if(u<=0.||u>=1.) { gl_Position=vec4(2.,2.,2.,1.); return; }
  float H=aB_.x*grow*(1.-.35*dry),c=cos(aB_.y),s=sin(aB_.y),b=aB_.z*(.6+1.9*dry)+.10*sin(uT*2.3+aA_.x*.7+aA_.z)*(1.-dry); vec3 p=vec3(0.); float w=fl>.5?mix(.030,.36,smoothstep(.62,.80,y)):.17*(1.-y*.92); w*=aB_.x*(1.-.4*dry); vec2 q=vec2(x*w,y*H); float a=b*y; p.x=q.x*c+sin(a)*q.y*s; p.z=-q.x*s+sin(a)*q.y*c; p.y=cos(a)*q.y; vX=x*2.; vG=vec4(y,fl,dry,aB_.w); vec4 v=viewMatrix*vec4(aA_.xyz+p,1.); if(fl>.5&&y>.6){ v.xy+=vec2(x,(y-.8)*1.)*w*.9*smoothstep(.15,.42,u); } gl_Position=projectionMatrix*v; }`;
const GFS = /* glsl */`
uniform vec3 uAm; varying vec4 vG; varying float vU,vX; void main(){ if(vU<=0.||vU>=1.) discard; vec3 c=mix(vec3(.012,.085,.060),vec3(.13,.42,.20),vG.x); float L=0.; if(vG.y>.5&&vG.x>.6){ vec2 q=vec2(vX*.5,(vG.x-.8)*2.5); float r=length(q)*2.,a=atan(q.y,q.x); if(r>.62+.36*abs(cos(a*2.5+vG.w*9.))) discard; c=mix(vec3(1.,.93,.70),uAm*1.2,smoothstep(.15,.9,r)); L=.35*(1.-vG.z); }
  c=mix(c,vec3(.20,.105,.030)*(.5+.8*vG.x),vG.z); float gone=smoothstep(.86,1.,vU); if(gone>0.&&nz(vec2(vX*.13+vG.w,vG.x*.4)).r<gone*.9) discard; put(c*(.55+.75*uAmbC*1.6)+uAm*gone*.8,1.,L); }`;

/** a stand-in for a skeleton that only has numbers */
const bones = (n) => ({ bones: Array.from({ length: n }, () => null), boneMatrices: new Float32Array(n * 16), boneTexture: null, update() {}, computeBoneTexture() { THREE.Skeleton.prototype.computeBoneTexture.call(this); return this; }, dispose() { this.boneTexture?.dispose(); this.boneTexture = null; } });

export class Late {
  constructor(fx, actor, secs = 3, o = {}) {
    this.fx = fx; this.actor = actor; const I = (this.info = actor.view?.info || actor.info), root = (this.body = actor.root || actor.view?.root); this.lead = o.lead || { pos: actor.pos.clone(), yaw: actor.yaw || 0 }; this.secs = secs; this.age = o.age ?? 0; this.now = 0; this.shown = 0; this.pos = actor.pos.clone(); this.yaw = actor.yaw || 0; this.glide = o.glide || 0.5; this.still = false; this.k = 0; this.low = fx.tier === 'low'; this.marks = []; this.off = false;
    this.sk = [...new Set(I.meshes.map((m) => m.skeleton))]; this.n = this.sk.reduce((a, s) => a + s.bones.length, 0); this.mem = new Float32Array(KEEP * this.n * 16); this.at = new Float64Array(KEEP); this.way = new Float32Array(KEEP * 4); this.head = -1; this.first = 0; this.live = new Float32Array(this.n * 16); this.old = new Float32Array(this.n * 16); this.ahead = new Float32Array(this.n * 16);
    let f = 0; for (const s of this.sk) { const from = f * 16, L = this; s.update = function () { if (this.fxLate !== L.tick) { this.fxLate = L.tick; this.boneMatrices.set(L.old.subarray(from, from + s.bones.length * 16)); if (this.boneTexture) this.boneTexture.needsUpdate = true; } }; f += s.bones.length; } this.tick = 0;
    this.casts = I.meshes.map((m) => m.castShadow); for (const m of I.meshes) m.castShadow = false; // the sun has no say in his shadow
    this.H = Math.max(1, (I.height || 4) * (root.scale?.y || 1)); this.W = Math.max(1, (I.length || 4) * (root.scale?.x || 1)); this.long = o.long || 0.85; this.dir = o.dir ?? 0.7; this.half = this.W * 0.62 + this.H * this.long * 0.62 + 1;
    const size = this.low ? 256 : 512; this.mask = new THREE.WebGLRenderTarget(size, size, { depthBuffer: false, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: true }); this.u = { uMask: { value: this.mask.texture }, uBox: { value: new THREE.Vector4(0, 0, this.half, 0) }, uSun: { value: new THREE.Vector4(1, 0, this.long, 1 / this.H) }, uAm: { value: new THREE.Vector3(...AMBER) }, uTe: { value: new THREE.Vector3(...TEAL) }, uK_: { value: new THREE.Vector4() }, uC_: { value: new THREE.Vector3(0, 3, 0) } };
    this.scene = new THREE.Scene(); this.eye = new THREE.Camera(); this.flat = material('', '', { uniforms: this.u }); this.flat.vertexShader = MVS; this.flat.fragmentShader = MFS; Object.assign(this.flat, { blendEquation: THREE.MaxEquation, blendEquationAlpha: THREE.MaxEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor, depthTest: false });
    this.bone = this.sk.map((s) => bones(s.bones.length)); for (const m of I.meshes) { if (m.userData.eye) continue; const c = new THREE.SkinnedMesh(m.geometry, this.flat); c.bindMode = m.bindMode; c.bindMatrix.copy(m.bindMatrix); c.skeleton = this.bone[this.sk.indexOf(m.skeleton)]; c.boundingSphere = BALL; c.computeBoundingSphere = () => {}; c.frustumCulled = false; this.scene.add(c); }
    const g = (this.geo = new THREE.BufferGeometry()), ix = [], M = CELLS + 1; this.grid = new Float32Array(M * M * 3); g.setAttribute('position', new THREE.BufferAttribute(this.grid, 3).setUsage(THREE.DynamicDrawUsage)); for (let z = 0; z < CELLS; z++) for (let x = 0; x < CELLS; x++) { const i = z * M + x; ix.push(i, i + M, i + 1, i + 1, i + M, i + M + 1); } g.setIndex(ix); this.mat = material(SVS, SFS, { uniforms: this.u, offset: -4 }); this.mesh = new THREE.Mesh(g, this.mat); this.mesh.frustumCulled = false; this.mesh.renderOrder = 9; this.mesh.name = 'fx-ahead'; this.mesh.matrixAutoUpdate = false; fx.root.add(this.mesh); this.cells = new Map(); this.cell = (this.half * 2) / (CELLS - 1);
    { const G = (this.grass = new THREE.InstancedBufferGeometry()), Q = [], qi = [], R = 6; for (let i = 0; i <= R; i++) { Q.push(-0.5, i / R, 0, 0.5, i / R, 0); if (i < R) qi.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); } G.setAttribute('position', new THREE.Float32BufferAttribute(Q, 3)); G.setIndex(qi); this.max = this.low ? 240 : 900; this.gA = new THREE.InstancedBufferAttribute(new Float32Array(this.max * 4).fill(-99), 4); this.gB = new THREE.InstancedBufferAttribute(new Float32Array(this.max * 4), 4); for (const a of [this.gA, this.gB]) a.setUsage(THREE.DynamicDrawUsage); G.setAttribute('aA_', this.gA); G.setAttribute('aB_', this.gB); G.instanceCount = this.max; this.gi = 0; this.grassMat = material(GVS, GFS, { uniforms: this.u }); this.grassMat.depthWrite = true; this.plants = new THREE.Mesh(G, this.grassMat); this.plants.frustumCulled = false; this.plants.renderOrder = 7; this.plants.name = 'fx-hours'; this.plants.matrixAutoUpdate = false; fx.root.add(this.plants); }
    f = 0; this.feet = []; for (const s of this.sk) { s.bones.forEach((b, i) => { if (/(foot|hoof|paw|toe|hand)/i.test(b.name) && !b.children.some((c) => c.isBone && /(foot|hoof|paw|toe|hand)/i.test(c.name))) this.feet.push({ b, up: true, y: 0 }); }); if (this.feet.length) break; } if (!this.feet.length) for (const s of this.sk) for (const b of s.bones) if (/[LR]\d*$/.test(b.name) && !/^(eye|ear|horn|wing)/i.test(b.name) && !b.children.some((c) => c.isBone)) { b.getWorldPosition(v1); if (v1.y - this.actor.pos.y < 0.38 * this.H) this.feet.push({ b, up: true, y: 0 }); } this.feet.length = Math.min(this.feet.length, 8); // no foot of that name: the last bones of the limbs
    this.pose(); this.keep(true); this.old.set(this.live); this.ahead.set(this.live);
  }
  get root() { return this.mesh; }

  // ---------- memory ----------
  /** the matrices of this moment, with the body standing where the shadow stands */
  pose() {
    const b = this.body, A = this.actor, L = this.lead; p0.copy(b.position); q0.copy(b.quaternion); const lift = p0.y - A.pos.y; b.position.set(L.pos.x, L.pos.y + (Math.abs(lift) < 40 ? lift : 0), L.pos.z); b.quaternion.premultiply(q1.setFromAxisAngle(UP, L.yaw - (A.yaw || 0))); b.updateWorldMatrix(true, true); let o = 0; for (const s of this.sk) for (let i = 0; i < s.bones.length; i++, o += 16) m1.multiplyMatrices(s.bones[i] ? s.bones[i].matrixWorld : m1.identity(), s.boneInverses[i]).toArray(this.live, o);
    for (const f of this.feet) { f.b.getWorldPosition(v1); f.x = v1.x; f.y = v1.y; f.z = v1.z; } b.position.copy(p0); b.quaternion.copy(q0); b.updateWorldMatrix(false, true);
  }
  keep(force) { const last = this.head < 0 ? -9 : this.at[this.head % KEEP]; if (!force && this.now - last < 1 / RATE - 1e-4) return; this.head++; const i = this.head % KEEP; this.at[i] = this.now; this.mem.set(this.live, i * this.n * 16); this.way.set([this.lead.pos.x, this.lead.pos.y, this.lead.pos.z, this.lead.yaw], i * 4); this.first = Math.max(this.first, this.head - KEEP + 1); }
  /** the pose and the place at a moment of his clock */
  read(t, out, spot) {
    const N = this.n * 16; let k = this.head; while (k > this.first && this.at[k % KEEP] > t) k--; const a = k % KEEP, fresh = k >= this.head, b = (k + 1) % KEEP, t0 = this.at[a], t1 = fresh ? this.now : this.at[b], w = t1 - t0 > 1e-5 ? clamp((t - t0) / (t1 - t0), 0, 1) : 0, A = this.mem, B = fresh ? this.live : A, i = a * N, j = fresh ? 0 : b * N; for (let q = 0; q < N; q++) out[q] = A[i + q] + (B[j + q] - A[i + q]) * w;
    if (spot) { const S = this.way, x = a * 4, y = b * 4, L = this.lead; if (fresh) spot.pos.set(S[x] + (L.pos.x - S[x]) * w, S[x + 1] + (L.pos.y - S[x + 1]) * w, S[x + 2] + (L.pos.z - S[x + 2]) * w), (spot.yaw = turn(S[x + 3], L.yaw, w)); else spot.pos.set(S[x] + (S[y] - S[x]) * w, S[x + 1] + (S[y + 1] - S[x + 1]) * w, S[x + 2] + (S[y + 2] - S[x + 2]) * w), (spot.yaw = turn(S[x + 3], S[y + 3], w)); }
  }

  // ---------- what combat asks for ----------
  hold(on = true) { this.still = !!on; return this; }
  let(time = 1) { this.secs = 0; this.fast = this.age / Math.max(0.1, time); return this; }
  when(t) { return this.fx.time + Math.max(0, t - this.shown); }
  rewind(secs = 3, time = 1.2) { const room = Math.max(0, this.shown - this.at[this.first % KEEP]); secs = Math.min(secs, room); if (this.back) return this.back.p; let go; const p = new Promise((r) => (go = r)); this.back = { t: 0, T: Math.max(0.1, time), secs, from: this.now, p, go }; this.fx.flash?.('#ffbe5c', 0.22, time * 0.8); return p; }
  mark(o, t = this.now, secs = 0) {
    let m = this.marks.find((q) => !q.on); const M = 13; if (!m) { if (this.marks.length >= 16) return { done: true, off() {} }; const g = new THREE.BufferGeometry(), ix = []; for (let z = 0; z < M - 1; z++) for (let x = 0; x < M - 1; x++) { const i = z * M + x; ix.push(i, i + M, i + 1, i + 1, i + M, i + M + 1); } g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(M * M * 3), 3)); g.setAttribute('aL', new THREE.BufferAttribute(new Float32Array(M * M * 2), 2)); g.setIndex(ix); const u = { uAm: this.u.uAm, uTe: this.u.uTe, uS_: { value: new THREE.Vector4() }, uF_: { value: new THREE.Vector4() } }, mat = material(BVS, BFS, { uniforms: u, offset: -6 }), mesh = new THREE.Mesh(g, mat); mesh.frustumCulled = false; mesh.renderOrder = 10; mesh.matrixAutoUpdate = false; mesh.name = 'fx-ahead-blow'; this.fx.root.add(mesh); m = { g, u, mat, mesh, n: 0 }; this.marks.push(m); }
    const kind = o.kind === 'lane' ? 1 : o.kind === 'cone' ? 2 : 0, r = kind === 1 ? o.len || 8 : o.r || 3, wide = o.width || 2, half = (o.angle || 1.2) / 2, yaw = o.yaw || 0, s = Math.sin(yaw), c = Math.cos(yaw), P = m.g.attributes.position.array, A = m.g.attributes.aL.array, x0 = kind === 1 ? -wide * 0.7 : -r * 1.35, x1 = -x0, z0 = kind === 0 ? -r * 1.35 : -r * 0.2, z1 = kind === 0 ? r * 1.35 : r * (kind === 1 ? 1.12 : 1.35); m.u.uS_.value.set(kind, r, wide, Math.min(half, 1.55)); m.u.uF_.value.set(0, 0, 0, Math.random() * 9);
    for (let j = 0, i = 0; j < M; j++) for (let q = 0; q < M; q++, i++) { const lx = x0 + ((x1 - x0) * q) / (M - 1), lz = z0 + ((z1 - z0) * j) / (M - 1), x = o.x + lx * c + lz * s, z = o.z - lx * s + lz * c; P[i * 3] = x; P[i * 3 + 2] = z; P[i * 3 + 1] = this.fx.floorAt(x, (o.y ?? this.lead.pos.y) + 1.5, z) + 0.05; A[i * 2] = lx; A[i * 2 + 1] = lz; }
    m.g.attributes.position.needsUpdate = m.g.attributes.aL.needsUpdate = true; m.on = true; m.mesh.visible = true; m.t = t; m.secs = secs; m.age = 0; m.gap = Math.max(0.05, t - this.shown); m.burst = -1; const n = ++m.n; return { get done() { return m.n !== n || !m.on; }, off() { if (m.n === n) { m.on = false; m.mesh.visible = false; } } };
  }
  sprout(x, y, z, big = 1) { const n = this.low ? 12 : 34, A = this.gA.array, B = this.gB.array, R = this.H * 0.085 * big + 0.35; for (let i = 0; i < n; i++) { const q = this.gi * 4, a = Math.random() * 6.283, r = Math.sqrt(Math.random()) * R, px = x + Math.cos(a) * r, pz = z + Math.sin(a) * r, h = Math.random(); this.gi = (this.gi + 1) % this.max; A[q] = px; A[q + 1] = y; A[q + 2] = pz; A[q + 3] = this.now; B[q] = (0.32 + 0.5 * Math.random()) * (1.15 - (0.6 * r) / R) * (0.6 + 0.05 * this.H) * (h > 0.86 ? 1.25 : 1); B[q + 1] = a; B[q + 2] = 0.25 + 0.5 * Math.random(); B[q + 3] = h; } this.gA.needsUpdate = this.gB.needsUpdate = true; }

  // ---------- every frame ----------
  update(dt) {
    if (this.off) return; if (!this.body.parent) return this.stop(); this.tick++; this.k = Math.min(1, this.k + dt * 1.6); const back = this.back; let see = null;
    if (back) { back.t += dt; const e = soft(back.t / back.T) * back.secs; see = back.from - e; this.shown = see - this.age; this.read(see, this.ahead); this.now = see; if (back.t >= back.T) { this.read(see, this.live, this.lead); while (this.head > this.first && this.at[this.head % KEEP] > see) this.head--; this.now = see; this.back = null; this.keep(true); back.go(this); } }
    else { if (!this.still) { this.now += dt; const r = (this.fast || this.glide) * dt; this.age += clamp(this.secs - this.age, -r, r); if (this.fast && this.age <= this.secs + 1e-3) this.fast = 0; } this.shown = this.now - this.age; this.pose(); this.keep(); this.ahead.set(this.live); if (!this.still) this.step(); }
    this.read(this.shown, this.old, this); this.blows(dt); this.draw(back ? 1 : 0);
  }
  step() { const gate = this.H * 0.045 + 0.1; for (const f of this.feet) { const g = this.fx.floorAt(f.x, f.y + 0.5, f.z), h = f.y - g; if (f.base === undefined || h < f.base) f.base = h; f.base += 0.0006 * this.H; if (h > f.base + gate) f.up = true; else if (f.up && h < f.base + gate * 0.45) { f.up = false; this.sprout(f.x, g, f.z); this.onstep?.(f.x, g, f.z); } } }
  blows(dt) { for (const m of this.marks) { if (!m.on) continue; m.age += dt; const F = m.u.uF_.value; F.z = Math.min(1, m.age * 7); if (m.burst < 0) { F.x = m.secs ? clamp(m.age / m.secs, 0, 1) : clamp(1 - (m.t - this.shown) / m.gap, 0, 1); if (F.x >= 1) m.burst = 0; } else { m.burst += dt / 0.45; F.y = clamp(m.burst, 0.001, 1); if (m.burst >= 1) { m.on = false; m.mesh.visible = false; } } } }
  draw(back) {
    const U = this.u, B = U.uBox.value, S = U.uSun.value, P = this.lead.pos, sec = Math.floor(this.now), tick = sec + soft((this.now - sec) * 4.5), a = this.dir + tick * 0.1047 * 1.5, sx = Math.sin(a), sz = Math.cos(a), off = this.H * this.long * 0.42, fy = this.fx.floorAt(P.x, P.y + 0.5, P.z); if (back) this.read(this.now, this.ahead, (this.tmp ||= { pos: new THREE.Vector3(), yaw: 0 })); const px = back ? this.tmp.pos.x : P.x, pz = back ? this.tmp.pos.z : P.z;
    B.set(px + sx * off, pz + sz * off, this.half, back ? this.fx.floorAt(px, P.y + 0.5, pz) : fy); S.set(sx, sz, this.long, 1 / this.H); U.uK_.value.set(this.k * soft(this.age / 0.35 + 0.15), Math.exp(-(this.now - sec) * 5), back, this.now); U.uC_.value.set(this.now, Math.max(1, this.age), 0);
    let o = 0; for (const s of this.bone) { const n = s.bones.length * 16; s.boneMatrices.set(this.ahead.subarray(o, o + n)); if (s.boneTexture) s.boneTexture.needsUpdate = true; o += n; }
    const M = CELLS + 1, c = this.cell, x0 = Math.floor((B.x - this.half) / c), z0 = Math.floor((B.y - this.half) / c), H = this.cells, G = this.grid; if (H.size > 6000) H.clear(); if (this.gx !== x0 || this.gz !== z0) { this.gx = x0; this.gz = z0; for (let z = 0, i = 0; z < M; z++) for (let x = 0; x < M; x++, i += 3) { const X = x0 + x, Z = z0 + z, key = X * 65536 + Z; let h = H.get(key); if (h === undefined) H.set(key, (h = this.fx.floorAt(X * c, P.y + 1.5, Z * c))); G[i] = X * c; G[i + 1] = h + 0.04; G[i + 2] = Z * c; } this.geo.attributes.position.needsUpdate = true; }
    const R = this.fx.g.renderer; if (!R?.setRenderTarget) return; const T = R.getRenderTarget(), col = R.getClearColor(new THREE.Color()), al = R.getClearAlpha(), au = R.autoClear, sh = R.shadowMap.autoUpdate; R.shadowMap.autoUpdate = false; R.autoClear = true; R.setClearColor(0, 0); R.setRenderTarget(this.mask); R.render(this.scene, this.eye); R.setRenderTarget(T); R.setClearColor(col, al); R.autoClear = au; R.shadowMap.autoUpdate = sh;
  }
  stop() { if (this.off) return; this.off = true; this.back?.go(this); for (const s of this.sk) { delete s.update; delete s.fxLate; } this.info.meshes.forEach((m, i) => { m.castShadow = this.casts[i]; }); for (const m of this.marks) { m.mesh.removeFromParent(); m.g.dispose(); m.mat.dispose(); } for (const s of this.bone) s.dispose(); this.mesh.removeFromParent(); this.plants.removeFromParent(); this.geo.dispose(); this.grass.dispose(); for (const m of [this.mat, this.flat, this.grassMat]) m.dispose(); this.mask.dispose(); if (this.fx.lates) this.fx.lates = this.fx.lates.filter((l) => l !== this); }
}
void FRAG;
