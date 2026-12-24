// What only the First Ring can do (see MYTHICALS.md): it calls the spirit of a creature out of its ring, takes hold of yours, and turns the sky inside out.
//   fx.spiritReady(ids)            loads figures ahead
//   fx.spirit(id, {pos, yaw, cls, time, size, tall}) -> {root, pos, yaw, play(name, opts), stop(), ready}   a body of light made from the real creature: only its edge shines
//   fx.eyes(actor, true | false | 'seen')   the eyes become empty rings of light; 'seen': a point of light in them
//   fx.thread(from, to, {cls}) -> {pull(k), snap(), stop()}   the thin thread between a ring and the horns. from, to: Vector3, Object3D or a function that writes into a vector
//   fx.outside(on, {time, at, radius, from})   the night comes out of him and closes round the arena: everything beyond radius is stars
import * as THREE from 'three';
import { material, FRAG } from './gpu.js';
import { pal } from './palette.js';

const clamp = THREE.MathUtils.clamp, out3 = (x) => 1 - (1 - clamp(x, 0, 1)) ** 3, soft = (x) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }, col = (c, m = 1) => ({ value: new THREE.Color(c[0] * m, c[1] * m, c[2] * m) }), v = new THREE.Vector3();

// ---------- spirits ----------
const SVS = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
invariant gl_Position;
uniform vec4 uP; attribute vec2 _wonder; varying vec3 vN2,vV2,vR2; varying vec2 vU2; // uP: where its feet are, 1 / height
void main(){ vU2=uv;
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 p=modelMatrix*vec4(transformed,1.); vR2=(p.xyz-uP.xyz)*uP.w; vN2=normalize(mat3(modelMatrix)*objectNormal); vV2=cameraPosition-p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }`;
const SFS = /* glsl */`
uniform vec3 uD_,uA_,uB_; uniform vec4 uS; varying vec3 vN2,vV2,vR2; varying vec2 vU2; // uS: how far it has come 0..1, how far it has gone 0..1, strength of its light, number of its own
#ifdef CUT
uniform sampler2D uCut;
#endif
void main(){ if(uS.x<.004) discard;
  #ifdef CUT
  if(texture2D(uCut,vU2).a<.4) discard;
  #endif
  float n=nz(vec2(vR2.x*.62+vR2.z*.47+uS.w,vR2.y*.50-uT*.08)).r,come=uS.x*1.5-n*.9-.25*abs(vR2.y-.5),go=n*.85+vR2.y*.30-uS.y*1.25; if(come<0.||go<0.) discard; // it thickens out of the air from the middle, and goes up into it
  #ifdef DEEP
  gl_FragColor=vec4(0.);
  #else
  float e=max(smoothstep(.20,.0,come)*step(uS.x,.999),smoothstep(.16,.0,go)*step(.001,uS.y));
  #ifdef EYE
  put(uB_*2.2,1.,.85);
  #else
  float f=1.-abs(dot(normalize(vN2),normalize(vV2))),r=smoothstep(.34,.96,f),s=smoothstep(.52,.86,nz(vec2(vR2.x*1.4+vR2.z*1.1+uS.w,vR2.y*.8-uT*.42)).g);
  vec3 c=mix(uD_*.55,uA_,clamp(.10+.55*s*(1.-r)+.75*r,0.,1.)); c=mix(c,uB_,r*r*.95)+uB_*(e*1.3+r*r*.35*uS.z); put(c,clamp(.30+.18*s+.68*r+e,0.,.97),.30+.45*max(r,e));
  #endif
  #endif
}`;
const MOST = 12;

class Spirit {
  constructor(set, id) {
    this.set = set; this.id = id; this.on = false; this.root = new THREE.Group(); this.root.name = 'fx-spirit'; this.root.visible = false; this.pos = this.root.position; this.yaw = 0; this.speed = 0; this.t = 0; this.u = { uP: { value: new THREE.Vector4(0, 0, 0, 1) }, uD_: col([0, 0, 0]), uA_: col([1, 1, 1]), uB_: col([1, 1, 1]), uS: { value: new THREE.Vector4(0, 0, 1, Math.random() * 9) } }; this.mats = []; this.ready = false; set.parent.add(this.root);
    this.loading = this.load().catch((e) => { this.bad = true; console.warn('spirit of ' + id + ': ' + (e?.message || e)); return false; });
  }
  async load() {
    const [M, N] = await Promise.all([import('../../creatures/model.js'), import('../../creatures/anim.js')]), m = await M.loadCreature(this.id, { stage: 3, far: true }); if (this.dead || !m.root) { m.info?.dispose?.(); return false; } this.m = m; const rec = (await M.creatureTables()).byId[this.id] || { id: this.id }; if (this.dead) { m.info.dispose(); return false; }
    const make = (d, x, more) => { const q = material('', '', { uniforms: more ? { ...this.u, ...more } : this.u, side: THREE.DoubleSide, defines: d }); q.vertexShader = SVS; q.fragmentShader = FRAG + SFS; Object.assign(q, x); this.mats.push(q); return q; }, deep = make({ DEEP: 1 }, { colorWrite: false, depthWrite: true }), skin = make({}, { depthFunc: THREE.LessEqualDepth }), eye = make({ EYE: 1 }, { depthFunc: THREE.LessEqualDepth });
    for (const s of m.info.meshes) { const q = s.material, cut = q.map && (q.alphaTest > 0 || q.transparent) && !s.userData.eye ? { uCut: { value: q.map } } : null, L = s.userData.eye ? [eye] : cut ? [make({ DEEP: 1, CUT: 1 }, { colorWrite: false, depthWrite: true }, cut), make({ CUT: 1 }, { depthFunc: THREE.LessEqualDepth }, cut)] : [deep, skin]; L.forEach((mat, i) => { const c = new THREE.SkinnedMesh(s.geometry, mat); c.bindMode = s.bindMode; c.bind(s.skeleton, s.bindMatrix); c.boundingSphere = s.boundingSphere; c.boundingBox = s.boundingBox; c.position.copy(s.position); c.quaternion.copy(s.quaternion); c.scale.copy(s.scale); c.frustumCulled = false; c.renderOrder = s.userData.eye ? 15.2 : 15 + i * 0.1; c.name = 'fx-spirit'; s.parent.add(c); }); s.visible = false; }
    this.an = new N.Animator(m.root, rec, m.info); this.an.ground = null; this.an.setLocomotion({ speed: 0, turn: 0 }); this.root.add(m.root); this.height = m.info.height || 1.8; this.ready = true; if (this.on) this.fit(); if (this.wish) { this.an.play(...this.wish); this.wish = null; } return true;
  }
  /** giants come as large as fits between two fighters */
  fit() { const h = this.height, s = Math.min(1, this.o.tall / h) * this.o.size; this.m.root.scale.setScalar(s); this.tall = h * s; this.an.first = true; }
  start(o) { const k = pal(o.cls || this.id.split('_')[0]); this.o = { size: o.size || 1, tall: o.tall || 7 }; this.u.uD_.value.setRGB(...k.deep); this.u.uA_.value.setRGB(...k.main).multiplyScalar(1.15); this.u.uB_.value.setRGB(...k.hot).multiplyScalar(1.35); if (o.pos) this.pos.copy(o.pos); this.yaw = o.yaw || 0; this.speed = 0; this.t = 0; this.end = o.time || Infinity; this.gone = -1; this.on = true; this.n = ++this.set.n; if (this.ready) this.fit(); this.root.visible = true; return this.hand(); }
  hand() { const S = this, n = this.n, live = () => S.on && S.n === n; return { id: this.id, root: this.root, pos: this.pos, get ready() { return S.ready; }, get alive() { return live(); }, get height() { return S.tall || 0; }, get yaw() { return S.yaw; }, set yaw(a) { if (live()) S.yaw = a; }, get speed() { return S.speed; }, set speed(a) { if (live()) { S.speed = a; S.an?.setLocomotion({ speed: a, turn: 0 }); } }, play(name, o) { if (!live()) return 0; if (S.an) return S.an.play(name, o); S.wish = [name, o]; return 0; }, stop() { if (live() && S.gone < 0) S.gone = 0; } }; }
  update(dt) {
    if (!this.on) return; this.t += dt; this.root.rotation.y = this.yaw; if (this.gone < 0 && this.t > this.end) this.gone = 0; if (this.gone >= 0) this.gone += dt; const S = this.u.uS.value; if (!this.ready) { this.t = Math.min(this.t, 0.02); if (this.gone > 0) { this.on = false; this.root.visible = false; } return; }
    S.x = out3(this.t / 0.4); S.y = this.gone > 0 ? this.gone / 0.6 : 0; S.z = 1 + 1.4 * Math.max(0, 1 - this.t / 0.5); this.an.update(dt); this.u.uP.value.set(this.pos.x, this.pos.y, this.pos.z, 1 / Math.max(0.2, this.tall)); if (this.gone > 0.6) { this.on = false; this.root.visible = false; this.an.cancel?.(0); }
  }
  dispose() { this.dead = true; this.on = false; this.an?.dispose?.(); for (const m of this.mats) m.dispose(); this.m?.info?.dispose?.(); this.root.removeFromParent(); }
}
class Spirits {
  constructor(parent) { this.parent = parent; this.list = []; this.n = 0; }
  ready(ids) { return Promise.all([...new Set(ids)].map((id) => { let s = this.list.find((q) => q.id === id); if (!s) { this.room(); this.list.push((s = new Spirit(this, id))); } return s.loading; })); }
  room() { while (this.list.length >= MOST + 6) { const i = this.list.findIndex((q) => !q.on); if (i < 0) return; this.list.splice(i, 1)[0].dispose(); } }
  call(id, o = {}) { if (this.list.filter((q) => q.on).length >= MOST) return null; let s = this.list.find((q) => q.id === id && !q.on && !q.bad); if (!s) { this.room(); this.list.push((s = new Spirit(this, id))); } return s.start(o); }
  update(dt) { for (const s of this.list) s.update(dt); }
  dispose() { for (const s of this.list) s.dispose(); this.list.length = 0; }
}

// ---------- empty eyes ----------
const EVS = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
invariant gl_Position; uniform float uRows; varying vec2 vQ;
void main(){ vQ=vec2(uv.x-.5,fract(uv.y*uRows)-.5)*2.;
  #include <skinbase_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  gl_Position=projectionMatrix*modelViewMatrix*vec4(transformed,1.); gl_Position.z-=.0004*gl_Position.w; }`;
const EFS = /* glsl */`
uniform vec4 uE; uniform vec3 uB_; varying vec2 vQ; // uE: how far they are taken, the point of light, time of its own, width of the ring
void main(){ float r=length(vQ),a=atan(vQ.y,vQ.x),R=mix(.10,.54,uE.x),e=max(fwidth(r),.01),k=smoothstep(uE.w+e,uE.w*.35,abs(r-R)); k*=.82+.18*sin(a*3.+uT*2.1); float g=exp(-abs(r-R)*7.)*.35,p=uE.y*(smoothstep(.13,.05,r)+.35*exp(-r*9.)); put(mix(vec3(.002,.002,.006),uB_*(k*2.6+g+p*3.),clamp(k+g+p,0.,1.)),uE.x>.98?1.:smoothstep(0.,.5,uE.x),0.); }`;
class Eyes {
  constructor() { this.map = new Map(); }
  set(actor, on) {
    const info = actor?.view?.info || actor?.info; if (!info?.meshes) return false; let e = this.map.get(info); if (!e) { if (!on) return false; const L = info.meshes.filter((m) => m.userData.eye && m.isSkinnedMesh); if (!L.length) return false; e = { info, k: 0, p: 0, L: [] }; for (const s of L) { const u = { uRows: { value: s.material.userData.rows || 1 }, uE: { value: new THREE.Vector4(0, 0, 0, 0.13) }, uB_: col([1, 0.86, 0.56]) }, m = material('', '', { uniforms: u }); m.vertexShader = EVS; m.fragmentShader = FRAG + EFS; const c = new THREE.SkinnedMesh(s.geometry, m); c.bindMode = s.bindMode; c.bind(s.skeleton, s.bindMatrix); c.boundingSphere = s.boundingSphere; c.boundingBox = s.boundingBox; c.frustumCulled = false; c.renderOrder = 16; c.name = 'fx-eyes'; c.position.copy(s.position); c.quaternion.copy(s.quaternion); c.scale.copy(s.scale); s.parent.add(c); e.L.push({ s, c, m, u }); } this.map.set(info, e); }
    e.to = on ? 1 : 0; e.point = on === 'seen' ? 1 : 0; return true;
  }
  update(dt) { for (const [i, e] of this.map) { e.k = clamp(e.k + (e.to ? 1 : -1) * dt * 2.6, 0, 1); e.p += clamp(e.point - e.p, -dt * 1.6, dt * 1.6); for (const q of e.L) q.u.uE.value.set(soft(e.k), e.p, 0, 0.13); if ((e.k <= 0 && !e.to) || !e.L[0].s.parent) this.off(i); } }
  off(i) { const e = this.map.get(i); if (!e) return; for (const q of e.L) { q.c.removeFromParent(); q.m.dispose(); } this.map.delete(i); }
  dispose() { for (const i of [...this.map.keys()]) this.off(i); }
}

// ---------- the thread ----------
const TVS = /* glsl */`
attribute vec2 aS; uniform vec3 uA,uZ; uniform vec4 uG; varying float vS,vK,vF; // uG: how far it has grown, how tight, age since it tore 0..1, number of its own
vec3 at(float s){ float L=distance(uA,uZ),b=4.*s*(1.-s),t=uG.z; vec3 d=(uZ-uA)/max(L,.01),x=normalize(cross(d,vec3(.13,1.,.07))),y=cross(x,d); vec3 p=mix(uA,uZ,s)+vec3(0.,1.,0.)*b*L*.10*(1.-uG.y); p+=(x*sin(s*11.-uT*3.1+uG.w)+y*cos(s*8.-uT*2.3+uG.w))*b*min(L*.012,.35)*(1.-.75*uG.y);
  if(t>0.){ float k=1.-(1.-t)*(1.-t); float q=s<.10?s*(1.-k):mix(s,1.,k*.86); float c=s<.10?0.:(1.-q)*k; p=mix(uA,uZ,q)+(x*sin(q*14.+t*9.)+y*cos(q*10.-t*7.))*L*.09*c*(1.-t)-vec3(0.,1.,0.)*L*.10*c*k; } return p; }
void main(){ float s=aS.x*uG.x; vec3 p=at(s),q=at(s+.004),e=cameraPosition-p; float far=length(e); vec3 n=normalize(cross(q-p,e)); float w=max(.020,far*.0021); p+=n*aS.y*w*2.; vS=aS.y*2.; vK=s; vF=distance(uA,uZ); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const TFS = /* glsl */`
uniform vec4 uG; uniform vec3 uA_; varying float vS,vK,vF;
void main(){ float x=abs(vS),c=smoothstep(.55,.10,x),g=exp(-x*2.2)*smoothstep(2.,1.2,x)*.42; float run=pow(.5+.5*sin(vK*vF*1.1-uT*8.),10.); float k=(c*(.75+.8*run)+g*(.6+.9*run))*(1.-uG.z); k*=smoothstep(uG.x+.001,uG.x-.03,vK); float tip=smoothstep(.05,.0,abs(vK-.10))*smoothstep(0.,.12,uG.z)*(1.-uG.z); k+=tip*c*2.; if(k<.01) discard; put(mix(uA_,vec3(1.,.95,.82),c*.75)*1.7,min(1.,k),.8); }`;
const read = (q, o) => { if (typeof q === 'function') q(o); else if (q?.isObject3D) q.getWorldPosition(o); else if (q) o.copy(q); return o; };
class Threads {
  constructor(parent) { this.parent = parent; this.list = []; const p = [], ix = [], M = 56; for (let i = 0; i <= M; i++) { p.push(i / M, -1, i / M, 1); if (i < M) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); } const g = (this.geo = new THREE.BufferGeometry()); g.setAttribute('aS', new THREE.Float32BufferAttribute(p, 2)); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array((M + 1) * 6), 3)); g.setIndex(ix); }
  add(from, to, { cls = 'light', time = 0.45 } = {}) {
    let t = this.list.find((q) => !q.on); if (!t) { if (this.list.length >= 6) return { alive: false, pull() {}, snap() {}, stop() {} }; const u = { uA: { value: new THREE.Vector3() }, uZ: { value: new THREE.Vector3() }, uG: { value: new THREE.Vector4(0, 0, 0, 0) }, uA_: col([1, 1, 1]) }, m = material(TVS, TFS, { uniforms: u }); t = { u, mesh: new THREE.Mesh(this.geo, m), n: 0 }; t.mesh.frustumCulled = false; t.mesh.renderOrder = 23; t.mesh.name = 'fx-thread'; this.parent.add(t.mesh); this.list.push(t); }
    const n = ++t.n, h = pal(cls).main; Object.assign(t, { on: true, from, to, T: time, age: 0, torn: -1, pull: 0, want: 0, end: false }); t.u.uA_.value.setRGB(...h); t.u.uG.value.set(0, 0, 0, Math.random() * 9); t.mesh.visible = true; const live = () => t.on && t.n === n;
    return { get alive() { return live(); }, pull(k) { if (live()) t.want = clamp(k, 0, 1); }, snap: () => { if (live() && t.torn < 0) { t.torn = 0; this.torn?.(t.u.uA.value.clone(), cls); } }, stop() { if (live()) t.end = true; } };
  }
  update(dt) { for (const t of this.list) { if (!t.on) continue; t.age += dt; if (t.torn < 0) { read(t.from, t.u.uA.value); read(t.to, t.u.uZ.value); } else t.torn += dt; t.pull += (t.want - t.pull) * Math.min(1, dt * 6); const G = t.u.uG.value; G.x = t.end ? G.x - dt * 3 : out3(t.age / t.T); G.y = t.pull; G.z = t.torn < 0 ? 0 : Math.min(1, t.torn / 0.75); if (G.z >= 1 || (t.end && G.x <= 0.02)) { t.on = false; t.mesh.visible = false; } } }
  dispose() { for (const t of this.list) { t.mesh.removeFromParent(); t.mesh.material.dispose(); } this.geo.dispose(); this.list.length = 0; }
}

// ---------- the sky turned inside out ----------
const NVS = /* glsl */`varying vec3 vW; void main(){ vec4 p=modelMatrix*vec4(position,1.); vW=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }`;
/** stars at three depths and thin clouds of light between them; O is where the eye is, I where it looks, C and S the middle and the size of what they stand round */
export const NIGHT = /* glsl */`
vec3 h33(vec3 p){ p=fract(p*vec3(.1031,.1030,.0973)); p+=dot(p,p.yxz+33.33); return fract((p.xxy+p.yxx)*p.zyx); }
vec2 grain(vec3 q){ vec3 i=floor(q),f=q-i-.5,h=h33(i),o=(h33(i+17.)-.5)*.62; float m=h.x*h.x*h.x; m*=m*h.x; float r=.075+.115*m,a=1.-smoothstep(.2,1.,length(f-o)/r); return vec2(a*(.16+1.9*m)*(.8+.2*sin(uT*(1.+h.y*2.)+h.z*40.)),h.z); }
vec3 field(vec3 d,float fw,float N){ float l=log2(1./max(fw*N,1e-6)),k=floor(l),w=l-k; vec2 a=grain(d*exp2(k)),b=grain(d*exp2(k+1.)+7.3); w=w*w*(3.-2.*w); a.x*=1.-w; b.x*=w; float t=a.x>b.x?a.y:b.y; vec3 c=mix(vec3(1.),vec3(1.,.78,.46),smoothstep(.70,.95,t)); c=mix(c,vec3(.62,.76,1.),1.-smoothstep(.05,.32,t)); return c*(a.x+b.x); }
vec2 st(vec3 d){ return d.xy/(1.+abs(d.z)); }
vec3 abyss(vec3 O,vec3 I,vec3 C,float S,float px){ vec3 o=(O-C)/S; float b=dot(o,I),c=dot(o,o); vec3 T=vec3(-b)+sqrt(max(vec3(b*b-c)+vec3(1.6*1.6,4.5*4.5,2.4*2.4),0.)); vec3 q1=(o+I*T.x)/1.6,q2=(o+I*T.y)/4.5,q3=(o+I*T.z)/2.4;
  vec2 p=st(q3); float n1=nz(p*.42+vec2(.13,.4)).r,n2=nz(p*1.3+(n1-.5)*.35).g,dust=smoothstep(.50,.86,n1*.62+n2*.46); p=st(I); float m1=nz(p*.33+vec2(.6,.2)).b,m2=nz(p*.95+(m1-.5)*.5).g,bd=dot(I,vec3(.4132,.7871,-.4230))*2.3+(m1-.5)*1.1,milk=exp(-bd*bd)*smoothstep(.32,.85,m2*.7+m1*.4);
  vec3 c3=vec3(.0030,.0048,.0150)+vec3(.050,.056,.150)*milk+vec3(.046,.014,.082)*smoothstep(.52,.9,m1)*.8+vec3(.090,.060,.030)*milk*milk;
  c3+=field(I,px,20.)*(.55+1.1*milk);
  #ifndef LOW
  c3=c3*(1.-.78*dust)+vec3(.014,.026,.066)*dust*(1.-dust)*2.2; c3+=field(q2,px*max(T.y,.05)/4.5,34.)*(1.-.45*dust);
  #endif
  return c3+field(q1,px*max(T.x,.05)/1.6,60.)*1.55; }
`;
const NFS = NIGHT + /* glsl */`
uniform vec4 uC; uniform vec3 uFrom; uniform vec2 uO; varying vec3 vW; // uC: middle, size. uFrom: where the night comes from. uO: how far it is open, size of a pixel
void main(){ vec3 I=normalize(vW-cameraPosition); float a=acos(clamp(dot(I,uFrom),-1.,1.))/PI,n=nz(st(I)*.9+vec2(uT*.02,0.)).r,k=uO.x*1.22-a-(n-.5)*.16*(1.-uO.x); if(k<0.) discard; float e=smoothstep(.055,.0,k)*step(uO.x,.999),g=exp(-k*16.)*(1.-uO.x); vec3 c=abyss(cameraPosition,I,uC.xyz,uC.w,uO.y); put(c+vec3(1.,.84,.52)*(e*2.4+g*.55),1.,0.); }`;
class Outside {
  constructor(parent, low) { this.u = { uC: { value: new THREE.Vector4(0, 0, 0, 20) }, uFrom: { value: new THREE.Vector3(0, 0.4, -1).normalize() }, uO: { value: new THREE.Vector2(0, 0.001) } }; this.mat = material(NVS, NFS, { uniforms: this.u, side: THREE.BackSide, opaque: true, defines: low ? { LOW: 1 } : {} }); this.geo = new THREE.SphereGeometry(1, 40, 24); this.mesh = new THREE.Mesh(this.geo, this.mat); this.mesh.name = 'fx-outside'; this.mesh.frustumCulled = false; this.mesh.renderOrder = 5; this.mesh.visible = false; parent.add(this.mesh); this.k = 0; this.to = 0; this.T = 2; }
  set(on, o = {}, g) { this.to = on ? 1 : 0; this.T = Math.max(0.05, o.time || 2); if (on) { const at = o.at || g.camera.position, R = o.radius || 90; this.mesh.position.set(at.x, (at.y || 0) + 4, at.z); this.mesh.scale.setScalar(R); this.u.uC.value.set(at.x, (at.y || 0) + 14, at.z, Math.max(20, R * 0.7)); if (o.from) this.u.uFrom.value.copy(o.from).sub(g.camera.position).normalize(); } }
  update(dt, g) { if (!this.to && this.k <= 0) return; this.k = clamp(this.k + ((this.to ? 1 : -1) * dt) / this.T, 0, 1); const M = this.mesh, c = g.camera, h = g.renderer?.domElement?.height || 1080; M.visible = this.k > 0; this.u.uO.value.set(this.to ? soft(this.k) : this.k * this.k, (2 * Math.tan((c.fov * Math.PI) / 360)) / h); const d = v.copy(c.position).distanceTo(M.position); if (d > M.scale.x * 0.92) M.position.lerp(c.position, 1 - (M.scale.x * 0.92) / d); }
  dispose() { this.mesh.removeFromParent(); this.mat.dispose(); this.geo.dispose(); }
}

/** Everything of this file in one hand; made when it is asked for the first time. */
export class Gods {
  constructor(fx) { this.fx = fx; const P = fx.root; this.spirits = new Spirits(P); this.eyes = new Eyes(); this.threads = new Threads(P); this.threads.torn = (a, cls) => fx.burst?.(a, { cls, size: 0.6, ground: false }); this.sky = new Outside(P, fx.tier === 'low'); }
  update(dt) { this.spirits.update(dt); this.eyes.update(dt); this.threads.update(dt); this.sky.update(dt, this.fx.g); }
  dispose() { this.spirits.dispose(); this.eyes.dispose(); this.threads.dispose(); this.sky.dispose(); }
}
