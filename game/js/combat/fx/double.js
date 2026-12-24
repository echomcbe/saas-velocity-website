// A living shadow: a second body out of night that belongs to a creature. It stands behind and beside it, larger, moves a third of a second late (a cub's shadow more), and steps forward to strike with it.
//   data: models.json line `shadow` = {file, size: 1.8, late: .33} or just the file name. Without a file of its own the far model of the creature is used.
//   file: one light mesh with the bone names of the creature. COLOR_0 (may be missing): r = light and shade inside, g = how much the edge flows away (0 firm .. 1 burns like a flame), b = eye
// How it works: the bone matrices of the creature are kept for half a second; the shadow uses old ones, moved and enlarged as a whole. No second animation, no second rig.
// Drawn in three calls: a depth pass (so that legs do not shine through each other), the solid core (one piece of night), and soft flames of night that stand on back, mane and tail and wave, with the stars in it.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { material, FRAG, rehearse } from './gpu.js';

const ROOT = new URL('../../../', import.meta.url), HAVE = { dark_01: { size: 1.8, late: 0.33, rim: '#5b48d6', eye: '#dff1ff' } }, STEP = 1 / 36, KEEP = 30, files = new Map(); let loader = null, table = null;
const lines = () => (table ||= fetch(new URL('data/models.json', ROOT)).then((r) => (r.ok ? r.json() : {})).catch(() => ({})));
const biggest = (g) => { let m = null; g.scene.updateMatrixWorld(true); g.scene.traverse((o) => { if (o.isSkinnedMesh && (!m || (o.geometry.index?.count || 0) > (m.geometry.index?.count || 0))) m = o; }); if (!m) throw new Error('no skinned mesh'); return { geo: m.geometry, bones: m.skeleton.bones.map((b) => b.name), inv: m.skeleton.boneInverses, world: m.skeleton.bones.map((b) => b.matrixWorld.clone()) }; };
/** the far model stands in when there is no file of its own: without the things that float round the creature (moons, crowns), and its painted light is no light and shade for a shadow */
function plain(b) { const g = b.geo, I = g.index, J = g.attributes.skinIndex, W8 = g.attributes.skinWeight, cut = b.bones.map((n) => /^(orb|perch|ring|halo)/i.test(n)), ix = []; const out = (i) => { let k = 0; for (let c = 1; c < 4; c++) if (W8.getComponent(i, c) > W8.getComponent(i, k)) k = c; return cut[J.getComponent(i, k)]; }; for (let i = 0; i < I.count; i += 3) { const a = I.getX(i), c = I.getX(i + 1), d = I.getX(i + 2); if (!(out(a) || out(c) || out(d))) ix.push(a, c, d); } const n = new THREE.BufferGeometry(); for (const [k, a] of Object.entries(g.attributes)) if (k !== 'color') n.setAttribute(k, a); n.setIndex(ix); return { ...b, geo: n }; }
const fetchBody = (file) => { let e = files.get(file); if (!e) { loader ||= new GLTFLoader().setMeshoptDecoder(MeshoptDecoder); e = loader.loadAsync(new URL(file, ROOT).href).then(biggest); e.catch(() => files.delete(file)); files.set(file, e); } return e; };

const VS = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
invariant gl_Position;
uniform mat4 uQ; uniform vec4 uBody; uniform vec3 uWind; // uBody: size of the shadow in metres, floor height, 1 / size of the model in rest, time. uWind: where the flames lean
varying vec3 vR,vN3,vV3,vW3,vRN,vS;
#ifdef TUFT
attribute vec3 aP,aN; attribute vec4 aT; varying vec4 vT; // the point on the body where a flame stands. aT: length, half width (both in sizes of the shadow), two numbers of its own (the second below 0: a star)
float h9(float n){ return fract(sin(n*127.1+3.7)*43758.5453); }
#else
#ifdef HASC
attribute vec4 color;
#endif
#endif
void main(){
  #ifdef TUFT
  vec3 objectNormal=aN,transformed=aP;
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <skinning_vertex>
  vec4 w=modelMatrix*vec4(transformed,1.); vec3 n=normalize(mat3(modelMatrix)*objectNormal); float S=uBody.x,t=uBody.w,y=position.y; vT=vec4(position.x,y,aT.zw);
  if(aT.w<0.){ vec3 vw=normalize(cameraPosition-w.xyz),sd=normalize(cross(vec3(0.,1.,0.),vw)),u=cross(vw,sd); w.xyz+=n*S*.004+vw*S*.02+(sd*position.x+u*(y*2.-1.))*aT.x*S; vT.y=y*2.-1.; }
  else { float ln=aT.x*S; vec3 d=normalize(vec3(0.,.95,0.)+n*.38+uWind),b=w.xyz-d*ln*.24,vw=normalize(cameraPosition-b),sd=normalize(cross(d,vw)); float bend=.15*sin(y*2.4-t*2.1+aT.z*6.28)*y*y; w.xyz=b+d*ln*y+uWind*ln*.7*y*y+sd*(position.x*aT.y*S+bend*ln); }
  vW3=w.xyz; vV3=cameraPosition-w.xyz; vR=vN3=vRN=vS=vec3(0.); gl_Position=projectionMatrix*viewMatrix*w;
  #else
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 w=modelMatrix*vec4(transformed,1.); vec3 n=normalize(mat3(modelMatrix)*objectNormal); vR=(uQ*vec4(position,1.)).xyz*uBody.z; vRN=normalize(mat3(uQ)*normal);
  #ifdef HASC
  vS=color.rgb;
  #else
  vS=vec3(.5,.5,0.);
  #endif
  vN3=n; vV3=cameraPosition-w.xyz; vW3=w.xyz; gl_Position=projectionMatrix*viewMatrix*w;
  #endif
}`;
const FS = /* glsl */`
uniform vec4 uBody,uE0,uE1; uniform vec3 uA_,uB_; uniform vec2 uK2; varying vec3 vR,vN3,vV3,vW3,vRN,vS;
// the night it is made of: indigo inside, violet where light falls from above, pale violet at the edge and under the chin
vec3 ink(float x){ x=clamp(x,0.,1.)*3.; vec3 a=vec3(.0146,.0106,.0554),b=vec3(.0277,.0136,.1137),c=vec3(.0572,.0337,.2337),d=vec3(.1327,.1066,.6977); return x<1.?mix(a,b,x):x<2.?mix(b,c,x-1.):mix(c,d,x-2.); }
float flow(vec3 r,float t){ float x=r.z*.62+r.x*.41; return nz(vec2(x*.62,r.y*.20-t*.055)).r*.62+nz(vec2(x*1.45+.3,r.y*.44-t*.120)).b*.38; }
float feetOf(float x){ return smoothstep(.012,.135,(vW3.y-uBody.y)/uBody.x+.05*(nz(vec2(x*.5,uBody.w*.03)).r-.5)); } // it does not quite touch the ground
#ifdef TUFT
varying vec4 vT;
float tongue(float x,float y,float c,float w,float h,float k,float s){ float q=y/h; if(q>=1.) return 0.; float hw=w*pow(1.-q,.75)*(.12+.88*smoothstep(0.,.34,q))*(.72+.56*k); return smoothstep(1.,.30,abs(x-c-(s-.5)*.5*q)/max(hw,1e-3))*pow(1.-q,.55); }
void main(){ float x=vT.x,y=vT.y,t=uBody.w,near=smoothstep(.06,.30,length(vV3)/uBody.x);
  if(vT.w<0.){ float l=length(vec2(x,y)),g=smoothstep(1.,.2,l); put(uB_*1.7,(smoothstep(.42,.26,l)+.30*g*g)*(.55+.45*sin(t*1.7+vT.z*40.))*near*uK2.x,.9); return; }
  vec4 n=nz(vec2(vT.z*7.+x*.10,y*.30-t*.22+vT.w)); float a=max(tongue(x,y,-.12+.2*(vT.w-.5),.70,1.,n.r,n.g),tongue(x,y,vT.z>.5?.42:-.42,.38,.62,n.b,n.g))*smoothstep(0.,.10,y)*smoothstep(.03,.20,(vW3.y-uBody.y)/uBody.x);
  float e=y+.25*(1.-a); put(mix(ink(clamp(.22+.55*e,0.,.75)),vec3(.150,.120,.480),smoothstep(.45,1.,e)*.75),a*.92*near*uK2.x*mix(uK2.x,1.,.5),.05+.12*y); }
#else
void main(){ float feet=feetOf(vR.z+vR.x*1.2); if(feet<.06) discard;
  #ifdef DEEP
  gl_FragColor=vec4(0.);
  #else
  vec3 n=normalize(vN3),v=normalize(vV3); float f=1.-abs(dot(n,v)),near=smoothstep(.06,.30,length(vV3)/uBody.x),n0=flow(vR,uBody.w),hd=smoothstep(.13,.24,length(vR-(uE0.xyz+uE1.xyz)*.5)); // hd: 0 at the head
  float up=clamp(.5+.6*n.y+.15*dot(n,uSunD),0.,1.),low=smoothstep(.10,-.65,n.y)*(1.-hd)*smoothstep(-.03,.05,uE0.y-.035-vR.y); // the throat is pale, the brow is dark
  vec3 c=ink(.02+.26*up*up*(.35+.65*n0)+.14*smoothstep(.42,.75,n0)+.16*f*f+.72*low); float rim=smoothstep(.60,.96,f); c=mix(c,mix(ink(.8),uA_,.25),rim*.62*(.35+.65*clamp(.5+.7*n.y,0.,1.)));
  float ey=0.,ha=0.; for(int i=0;i<2;i++){ vec4 E=i==0?uE0:uE1; vec3 d=(vR-E.xyz)/max(E.w,1e-4); d.y=d.y*2.1-.35*abs(d.z); float l=length(d); ey=max(ey,smoothstep(1.,.72,l)); vec3 d0=(vR-E.xyz)*vec3(1.,1.7,1.); ha=max(ha,exp(-dot(d0,d0)*1500.)); }
  #ifdef HASC
  ey=smoothstep(.55,.85,vS.z); // the file says where the eyes are
  #endif
  c=mix(mix(c,vec3(.035,.16,.40),.62*ha),uB_*1.9,ey); float a=.98*near*mix(smoothstep(0.,.7,feet),1.,ey)*(1.-.55*smoothstep(.80,1.,f)*hd*(1.-ey)); put(c,a*mix(smoothstep(0.,1.,uK2.x),1.,ey*.6*step(.05,uK2.x)),.02+.08*rim+.6*ey);
  #endif
}
#endif`;

/** the three skins of a shadow: depth, core, flames */
function skins(u, def) { const M = (d, x, side = THREE.FrontSide) => { const q = material('', '', { uniforms: u, side, defines: { ...def, ...d } }); q.vertexShader = VS; q.fragmentShader = FRAG + FS; return Object.assign(q, x); }; return [M({ DEEP: 1 }, { colorWrite: false, depthWrite: true }), M({}, { depthFunc: THREE.LessEqualDepth }), M({ TUFT: 1 }, {}, THREE.DoubleSide)]; }
const m1 = new THREE.Matrix4(), m2 = new THREE.Matrix4(), v = new THREE.Vector3(), w = new THREE.Vector3(), e1 = new THREE.Vector3(), { clamp, smoothstep: soft } = THREE.MathUtils;
const rootOf = (names) => Math.max(0, names.indexOf('root'));
class Twin {
  constructor(D, S, body, o) {
    this.D = D; this.S = S; this.o = o; const sk = S.info.meshes[0].skeleton, n = body.bones.length, r = rootOf(body.bones); this.src = sk; this.map = body.bones.map((name) => sk.bones.findIndex((b) => b.name === name)); if (this.map.filter((i) => i >= 0).length < n * 0.7) throw new Error('bones do not fit');
    this.fix = this.map.map((i, k) => (i < 0 ? new THREE.Matrix4() : sk.boneInverses[i].clone().invert().multiply(body.inv[k]))); // the two files store their points in different units
    this.hist = Array.from({ length: KEEP }, () => new Float32Array(sk.bones.length * 16)); this.at = new Float64Array(KEEP).fill(-1); this.pos = Array.from({ length: KEEP }, () => new THREE.Vector3()); this.head = -1; this.last = -1;
    const side = Math.max(4, Math.ceil(Math.sqrt(n * 4) / 4) * 4); this.mats = new Float32Array(side * side * 4); const tex = new THREE.DataTexture(this.mats, side, side, THREE.RGBAFormat, THREE.FloatType); tex.needsUpdate = true; this.skel = { bones: sk.bones.slice(0, n), boneInverses: body.inv, boneMatrices: this.mats, boneTexture: tex, update() {}, computeBoneTexture() { return this; }, dispose() {} }; this.tex = tex;
    const Q = body.world[r].clone().multiply(body.inv[r]), col = !!body.geo.attributes.color; body.geo.computeBoundingBox(); const B = body.geo.boundingBox.clone().applyMatrix4(Q), L = Math.max(B.max.z - B.min.z, B.max.y - B.min.y); this.L = L; const V4 = (y = 0) => ({ value: new THREE.Vector4(0, y, 0, 1) });
    this.u = { uQ: { value: Q }, uBody: { value: new THREE.Vector4(1, 0, 1 / L, 0) }, uWind: { value: new THREE.Vector3() }, uE0: V4(-9), uE1: V4(-9), uA_: { value: new THREE.Color(o.rim || '#5b48d6') }, uB_: { value: new THREE.Color(o.eye || '#dff1ff') }, uK2: { value: new THREE.Vector2() } }; this.eyes(body.world[r], L);
    const def = col ? { HASC: 1 } : {}, tufts = this.tufts(body.geo, Q, L);
    this.mat = skins(this.u, def);
    this.meshes = this.mat.map((q, i) => { const m = new THREE.SkinnedMesh(i === 2 ? tufts : body.geo, q); m.skeleton = this.skel; m.bindMatrix.identity(); m.bindMatrixInverse.identity(); m.updateMatrixWorld = function () { this.matrixWorldNeedsUpdate = false; }; m.matrixAutoUpdate = m.matrixWorldAutoUpdate = false; m.frustumCulled = false; m.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 9); m.computeBoundingSphere = m.computeBoundingBox = () => {}; m.renderOrder = 7 + i * 0.1; m.name = 'fx-double'; m.visible = false; D.parent.add(m); return m; });
    this.k = 0; this.side = 1; this.off = new THREE.Vector3(); this.set = false; this.act = null; this.grow = o.size * 0.8; this.wind = new THREE.Vector3(); this.cov = 1;
  }
  /** where the flames stand: spread evenly over mane, back and tail (where the file says that the edge flows), never on the head. And the stars, on the whole body */
  tufts(geo, Q, L) {
    const p = geo.attributes.position, nn = geo.attributes.normal, col = geo.attributes.color, J = geo.attributes.skinIndex, W8 = geo.attributes.skinWeight, N = p.count, q3 = new THREE.Matrix3().setFromMatrix4(Q), r = [], rn = [], g = [], hd = [], E = this.u.uE0.value, H = this.u.uE1.value, low = this.D.low, h = (x) => { const s = Math.abs(Math.sin(x * 12.9898) * 43758.5453); return s - Math.floor(s); };
    for (let i = 0; i < N; i++) { r.push(new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(Q).divideScalar(L)); rn.push(new THREE.Vector3().fromBufferAttribute(nn, i).applyMatrix3(q3).normalize()); g.push(col ? col.getY(i) : 0.5); hd.push(r[i].distanceTo(v.set((E.x + H.x) / 2, (E.y + H.y) / 2, (E.z + H.z) / 2))); }
    const T = [], add = (i, a, b, c, d) => { T.push([i, a, b, c, d]); }, D = new Float32Array(N).fill(9), gap = 0.036, most = low ? 34 : 60;
    for (let m = 0; m < most; m++) { let best = -1, s = 0.25; for (let i = 0; i < N; i++) { if (D[i] < gap * 0.8 || hd[i] < 0.15 || r[i].y < 0.15 || (rn[i].y <= 0.05 && g[i] <= 0.8)) continue; const q = (g[i] * 0.8 + clamp(rn[i].y, 0, 1) * 0.5 + (Math.abs(r[i].x) < 0.03 ? 0.25 : 0)) * Math.min(1, D[i] / gap) ** 2; if (q > s) { s = q; best = i; } } if (best < 0) break; for (let i = 0; i < N; i++) D[i] = Math.min(D[i], r[i].distanceTo(r[best]));
      const a = h(m * 1.7 + 0.3), b = h(m * 3.1 + 7), tail = soft(-r[best].z, 0.30, 0.50) * soft(r[best].y, 0.22, 0.40), ln = (0.060 + 0.055 * g[best] + 0.075 * tail) * (0.75 + 0.6 * a); add(best, ln, ln * (0.30 + 0.16 * b), a, b); }
    D.fill(9); for (let m = 0; m < (low ? 16 : 34); m++) { let best = -1, s = 0; for (let i = 0; i < N; i++) { if (hd[i] < 0.17 || r[i].y < 0.12 || g[i] > 0.85) continue; const q = D[i] * (0.6 + 0.4 * h(i * 1.31)); if (q > s) { s = q; best = i; } } if (best < 0) break; for (let i = 0; i < N; i++) D[i] = Math.min(D[i], r[i].distanceTo(r[best])); add(best, 0.0135 * (0.45 + 0.9 * h(m * 2.3 + 1) ** 2), 0, h(m * 5.1), -1); }
    const o = new THREE.InstancedBufferGeometry(), P = [], I = [], F4 = (n, k, fn) => { const a = new Float32Array(T.length * k); T.forEach((t, i) => { for (let c = 0; c < k; c++) a[i * k + c] = fn(t, c); }); o.setAttribute(n, new THREE.InstancedBufferAttribute(a, k)); }; for (let j = 0; j <= 5; j++) P.push(-1, j / 5, 0, 1, j / 5, 0); for (let j = 0; j < 5; j++) { const q = j * 2; I.push(q, q + 1, q + 3, q, q + 3, q + 2); }
    o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setIndex(I); F4('aP', 3, (t, c) => p.getComponent(t[0], c)); F4('aN', 3, (t, c) => nn.getComponent(t[0], c)); F4('skinIndex', 4, (t, c) => J.getComponent(t[0], c)); F4('skinWeight', 4, (t, c) => W8.getComponent(t[0], c)); F4('aT', 4, (t, c) => t[c + 1]); o.instanceCount = T.length; this.flames = o; return o;
  }
  /** where the eyes of the creature are in rest: there the shadow has its two pale eyes */
  eyes(rest, L) {
    const box = [new THREE.Box3(), new THREE.Box3()]; for (const m of this.S.info.meshes) if (m.userData.eye) { const p = m.geometry.attributes.position, sk = m.skeleton; m1.copy(rest).multiply(sk.boneInverses[rootOf(sk.bones.map((b) => b.name))]); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m1); box[v.x > 0 ? 0 : 1].expandByPoint(v); } }
    box.forEach((b, i) => { if (b.isEmpty()) return; b.getCenter(v); b.getSize(w); this.u[i ? 'uE1' : 'uE0'].value.set(v.x / L, v.y / L, v.z / L, Math.max(0.028, (Math.max(w.y, w.z) * 0.85) / L)); });
  }
  keep(t) { if (this.last >= 0 && t - this.last < STEP && t >= this.last) return; v.setFromMatrixPosition(this.S.root.matrixWorld); if (this.head >= 0 && v.distanceTo(this.pos[this.head]) > 6 * Math.max(1, this.S.size)) this.at.fill(-1); /* it was put somewhere else: forget the past */ this.last = t; this.head = (this.head + 1) % KEEP; const H = this.hist[this.head]; this.src.update(); H.set(this.src.boneMatrices.subarray(0, H.length)); this.at[this.head] = t; this.pos[this.head].copy(v); }
  /** the pose at the time t, mixed from the two nearest pictures. returns where the creature stood */
  past(t) {
    let a = this.head, b = this.head; for (let i = 0; i < KEEP; i++) { const j = (this.head - i + KEEP) % KEEP; if (this.at[j] < 0) break; b = a; a = j; if (this.at[j] <= t) break; }
    const A = this.hist[a], B = this.hist[b], d = this.at[b] - this.at[a], f = d > 1e-4 ? clamp((t - this.at[a]) / d, 0, 1) : 0, q = m1.elements; for (let i = 0; i < this.map.length; i++) { const s = this.map[i] * 16; if (s < 0) continue; for (let k = 0; k < 16; k++) q[k] = A[s + k] + (B[s + k] - A[s + k]) * f; m1.multiply(this.fix[i]).toArray(this.mats, i * 16); }
    this.tex.needsUpdate = true; return e1.lerpVectors(this.pos[a], this.pos[b], f);
  }
  strike(o) { this.act = { t0: this.D.fx.time, T: o.time || 0.9, far: o.far || 1, big: o.big || 1 }; }
  update(dt, o, far) {
    const S = this.S, F = this.D.fx, t = F.time, c = S.charge, L = S.size * S.root.matrixWorld.getMaxScaleOnAxis(), st = o?.form || 0, A = this.act; this.keep(t); let x = 0; if (A) { const u = (t - A.t0) / A.T; if (u >= 1) this.act = null; else x = Math.min(1, u * 5) * (1 - soft(u, 0.55, 1)); }
    const want = S.mood === 'faint' || S.gone > 0.25 || S.lit > 0.25 ? 0 : S.mood === 'sleep' ? 0.12 : Math.min(1, Math.max(0.42 + 0.58 * (1 - F.day) ** 0.7, S.mood === 'angry' ? 0.72 : 0, c ? 0.95 : 0, x > 0 ? 1 : 0, st > 4 ? 0.9 : st > 3 ? 0.7 : 0)) * (1 - soft(far, 32, 40));
    this.k += (want - this.k) * Math.min(1, dt * (want > this.k && (c || x) ? 7 : 2.2)); const on = this.k > 0.02 && this.at[this.head] > 0; for (const m of this.meshes) m.visible = on; if (!on) return;
    // it looms over its creature on the far side as seen from the camera, a little towards the tail (or to one side when that points at us), like a shadow thrown on mist
    const P = this.past(t - this.o.late * (1 - 0.6 * x)), cam = F.wonders.cam; w.setFromMatrixColumn(S.root.matrixWorld, 2).setY(0).normalize(); const fx = w.x, fz = w.z; v.set(P.x - cam.x, 0, P.z - cam.z); const cd = v.length() || 1; v.divideScalar(cd); const rx = -v.z, rz = v.x, tail = clamp(-(fx * rx + fz * rz), -1, 1); if (Math.abs(tail) > 0.2) this.side = Math.sign(tail);
    const own = clamp((v.x * fx + v.z * fz - 0.25) / 0.6, 0, 1) * (1 - x), B = this.L * S.root.matrixWorld.getMaxScaleOnAxis(), deep = 0.27 * (1 - 0.7 * x) * (1 - 0.75 * own), wide = tail * 0.30 + this.side * (0.30 + 0.30 * own) * (1 - Math.abs(tail)), go = x * 0.85 * (A?.far || 1); /* own: we look over its back, so it walks beside and leaves the way ahead free */ const ox = (v.x * deep + rx * wide * (1 - 0.6 * x) + fx * go) * B, oz = (v.z * deep + rz * wide * (1 - 0.6 * x) + fz * go) * B; this.own = own;
    const f = this.set ? Math.min(1, dt * (x > 0 ? 12 : 2.2)) : 1; this.set = true; this.off.x += (ox - this.off.x) * f; this.off.z += (oz - this.off.z) * f; this.grow += (this.o.size * (0.80 + (c ? 0.10 : 0) + 0.24 * x * (A?.big || 1)) - this.grow) * Math.min(1, dt * 5);
    const X = P.x + this.off.x, Z = P.z + this.off.z, fl = F.floorAt(X, P.y + 0.5, Z), Y = o?.medium === 'air' || Math.abs(fl - P.y) > L ? P.y : fl, g = this.grow; this.y = this.y === undefined ? Y : this.y + (Y - this.y) * Math.min(1, dt * 6); m1.makeTranslation(X, this.y, Z).multiply(m2.makeScale(g, g, g)).multiply(m2.makeTranslation(-P.x, -P.y, -P.z)); for (const m of this.meshes) m.matrixWorld.copy(m1);
    // between us and the creature it becomes thin: it never hides who it belongs to
    const ax = P.x - cam.x, az = P.z - cam.z, bx = X - cam.x, bz = Z - cam.z, q = (ax * bx + az * bz) / (cd * cd), aside = Math.abs(ax * bz - az * bx) / cd, cover = q < 0.98 && q > 0 ? 1 - 0.72 * (1 - soft(aside, L * 0.35, L)) : 1; this.cov += (cover - this.cov) * Math.min(1, dt * 5);
    this.wind.lerp(v.set(-S.vel.x * 0.07 - fx * 0.3, 0, -S.vel.z * 0.07 - fz * 0.3).clampLength(0, 1.1), Math.min(1, dt * 3)); this.u.uWind.value.copy(this.wind); this.u.uBody.value.set(B * g, this.y, 1 / this.L, t); this.u.uK2.value.set(this.k * this.cov * (1 - 0.4 * own), x);
  }
  dispose() { for (const m of this.meshes) m.removeFromParent(); for (const m of this.mat) m.dispose(); this.flames.dispose(); this.tex.dispose(); }
}

/** All living shadows. The nearest ones are drawn (1 on low, 2 on medium, 4 on high). */
export class Doubles {
  constructor(fx, parent) { this.fx = fx; this.parent = parent; this.low = fx.tier === 'low'; this.max = this.low ? 1 : fx.tier === 'high' ? 4 : 2; this.list = new Map(); this.bad = new Set(); this.table = {}; lines().then((t) => { this.table = t || {}; }); const V4 = () => ({ value: new THREE.Vector4() }); this.warm = skins({ uQ: { value: new THREE.Matrix4() }, uBody: { value: new THREE.Vector4(1, 0, 1, 0) }, uWind: { value: new THREE.Vector3() }, uE0: V4(), uE1: V4(), uA_: { value: new THREE.Color() }, uB_: { value: new THREE.Color() }, uK2: { value: new THREE.Vector2() } }, { HASC: 1 }); this.cool = rehearse(parent, this.warm); }
  has(S) { const k = S.info.key; return !!(HAVE[k] || this.table[k]?.shadow) && !this.bad.has(k) && !S.info.placeholder; }
  async build(S) {
    const id = S.info.key; try { const L = (await lines())[id] || {}, own = typeof L.shadow === 'string' ? { file: L.shadow } : L.shadow || {}, body = own.file ? await fetchBody(own.file) : plain(await fetchBody(L.far || L.file)); if (this.list.has(S)) this.list.set(S, new Twin(this, S, body, { size: 1.8, late: 0.33, ...HAVE[id], ...own })); } catch (e) { this.bad.add(id); this.list.delete(S); console.warn('living shadow of ' + id + ': ' + (e?.message || e)); }
  }
  /** called every frame for a near creature that has a living shadow */
  hold(S, dt, o, far) { const T = this.list.get(S); if (T === undefined) { if (this.list.size < this.max + 2) { this.list.set(S, null); this.build(S); } return; } if (!T) return; T.seen = this.fx.time; T.rank = far; T.update(dt, o, far); }
  async ready(S) { if (this.has(S) && !this.list.get(S)) { this.list.set(S, null); await this.build(S); } }
  /** it steps forward and strikes with its creature. o: time (seconds), far (how far, 1 = its own length), big */
  strike(S, o = {}) { this.list.get(S)?.strike(o); }
  update() { if (!this.list.size) return; const t = this.fx.time, L = []; for (const [S, T] of this.list) { if (!T) continue; if (t - (T.seen ??= t) > 0.5) { T.dispose(); this.list.delete(S); } else L.push(T); } if (L.length > this.max) { L.sort((a, b) => a.rank - b.rank); for (const T of L.slice(this.max)) for (const m of T.meshes) m.visible = false; } }
  dispose() { this.cool(); for (const m of this.warm) m.dispose(); for (const T of this.list.values()) T?.dispose(); this.list.clear(); }
}
