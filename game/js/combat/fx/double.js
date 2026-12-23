// A living shadow: a second body out of night that belongs to a creature. It stands behind and beside it, larger, moves a third of a second late (a cub's shadow more), and steps forward to strike with it.
//   data: models.json line `shadow` = {file, size: 1.8, late: .33} or just the file name. Without a file of its own the far model of the creature is used.
//   file: one light mesh with the bone names of the creature. COLOR_0 (may be missing): r = light and shade inside, g = how much the edge flows away (0 firm .. 1 burns like a flame), b = eye
// How it works: the bone matrices of the creature are kept for half a second; the shadow uses old ones, moved and enlarged as a whole. No second animation, no second rig.
// Drawn in three calls: a depth pass (so that legs do not shine through each other), the solid core, and a few thin skins that flow away upwards at the outline.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { material, FRAG } from './gpu.js';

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
uniform mat4 uQ; uniform vec4 uBody; uniform vec3 uWind; // uBody: size of the shadow in metres, floor height, 1 / size of the model in rest, time
#ifdef HASC
attribute vec4 color;
#endif
#ifdef SHELL
attribute float aS;
#endif
varying vec3 vR,vN3,vV3,vW3,vRN,vS;
void main(){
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
  vN3=n; vV3=cameraPosition-w.xyz;
  #ifdef SHELL
  { float h=aS,t=uBody.w,g=.35+.65*vS.y; float s1=sin(vR.z*9.+t*2.1),s2=sin(vR.z*17.+vR.y*11.-t*3.1); vec3 o=n*(.016+.030*h)+vec3(0.,.115*h*(.6+.4*max(n.y,0.)),0.)+uWind*h*h; o.xz+=vec2(s2,s1)*.010*h; 
  #ifdef HASC
  o*=.34;
  #endif
  w.xyz+=o*uBody.x*g*(.45+.75*smoothstep(-.3,.5,n.y)); vS.z=aS; }
  #endif
  vW3=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`;
const FS = /* glsl */`
uniform vec4 uBody,uE0,uE1; uniform vec3 uA_,uB_; uniform vec2 uK2; varying vec3 vR,vN3,vV3,vW3,vRN,vS;
// the night it is made of: dark indigo inside, blue violet where light falls from above, pale violet at the edge
vec3 ink(float x){ x=clamp(x,0.,1.)*3.; vec3 a=vec3(.0024,.0015,.0170),b=vec3(.0062,.0036,.0440),c=vec3(.0240,.0150,.1350),d=mix(uA_,vec3(.17,.12,.52),.55); return x<1.?mix(a,b,x):x<2.?mix(b,c,x-1.):mix(c,d,x-2.); }
float flow(vec3 r,float t){ float x=r.z*.62+r.x*.41; return nz(vec2(x*.62,r.y*.20-t*.055)).r*.62+nz(vec2(x*1.45+.3,r.y*.44-t*.120)).b*.38; }
void main(){ vec3 n=normalize(vN3),v=normalize(vV3); float f=1.-abs(dot(n,v)),t=uBody.w,h=(vW3.y-uBody.y)/uBody.x; float dist=length(vV3);
  float feet=smoothstep(.045,.24,h+.09*(nz(vec2(vR.z*.5+vR.x*.6,t*.03)).r-.5)),near=smoothstep(.06,.30,dist/uBody.x); float n0=flow(vR,t),hd=smoothstep(.13,.24,length(vR-(uE0.xyz+uE1.xyz)*.5)),gr=vS.y*mix(.30,1.,hd); // hd: 0 at the head, there it keeps its shape
  #ifdef SHELL
  float s=vS.z; float cut=n0-(.40+.30*s)+.10*f; float a=smoothstep(.0,.05,cut)*smoothstep(.42,.85,f)*feet; vec3 c=ink(.30+.40*smoothstep(.10,.0,cut)+.26*s*s); put(c,a*(1.-.62*s)*near*uK2.x*uK2.x*.72*smoothstep(.25,.95,feet)*mix(.35,1.,hd),.02+.10*s);
  #else
  float tear=smoothstep(.70,.93,f)*(.55+.45*gr)*mix(.35,1.,hd);
  #ifdef HASC
  tear=max(tear,smoothstep(.40,1.,gr)*.92);
  #endif
  if(n0<tear*.62&&vS.z<.4) discard; if(feet<.10) discard;
  #ifdef DEEP
  gl_FragColor=vec4(0.);
  #else
  vec2 q=abs(vRN.x)>.55?vR.zy:abs(vRN.y)>.7?vR.xz:vR.xy; float st=smoothstep(.35,.95,dots(q*21.+vec2(3.1,7.7)))*(.60+.40*sin(t*1.7+q.x*40.))*hd*smoothstep(.75,.35,f)*smoothstep(.35,.9,feet);
  float up=clamp(.5+.6*n.y+.15*dot(n,uSunD),0.,1.); float low=smoothstep(.10,-.55,n.y)*(1.-hd); vec3 c=ink(.16+.34*pow(up,2.6)*(.25+.9*vS.x)*(.55+.9*n0)*mix(.62,1.,hd)+.26*pow(f,2.)+.42*low); float rim=smoothstep(.66,.98,f)*(1.-.55*smoothstep(.2,.7,vS.y)); c=mix(c,ink(1.),rim*.60); // the cheek is pale, the brow is dark c+=uB_*st*1.6*(1.-rim);
  float ey=0.,ha=0.; for(int i=0;i<2;i++){ vec4 E=i==0?uE0:uE1; vec3 d=(vR-E.xyz)/max(E.w,1e-4); d.y=d.y*2.1-.35*abs(d.z); float l=length(d); ey=max(ey,smoothstep(1.,.72,l)); vec3 d0=vR-E.xyz; ha=max(ha,exp(-dot(d0,d0)*900.)); }
  #ifdef HASC
  ey=smoothstep(.55,.85,vS.z); // the file says where the eyes are
  #endif
  c=mix(c*(1.-.5*ha)+vec3(.02,.17,.27)*ha,uB_*1.9,ey); float a=(.94+.06*ey)*near*mix(smoothstep(.0,.75,feet),1.,ey); put(c,a*mix(uK2.x,1.,ey*.6*step(.05,uK2.x)),.03+.10*rim+.6*ey);
  #endif
  #endif
}`;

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
    const def = col ? { HASC: 1 } : {}, shell = new THREE.InstancedBufferGeometry(), N = D.low ? 2 : D.fx.tier === 'high' ? 5 : 4; for (const [a, b] of Object.entries(body.geo.attributes)) shell.setAttribute(a, b); shell.setIndex(body.geo.index); shell.setAttribute('aS', new THREE.InstancedBufferAttribute(new Float32Array(Array.from({ length: N }, (_, i) => (i + 1) / N)), 1)); shell.instanceCount = N;
    const M = (d, x, side_ = THREE.FrontSide) => { const q = material('', '', { uniforms: this.u, side: side_, defines: { ...def, ...d } }); q.vertexShader = VS; q.fragmentShader = FRAG + FS; return Object.assign(q, x); }; this.mat = [M({ DEEP: 1 }, { colorWrite: false, depthWrite: true }), M({}, { depthFunc: THREE.LessEqualDepth }), M({ SHELL: 1 }, {}, THREE.DoubleSide)];
    this.meshes = this.mat.map((q, i) => { const m = new THREE.SkinnedMesh(i === 2 ? shell : body.geo, q); m.skeleton = this.skel; m.bindMatrix.identity(); m.bindMatrixInverse.identity(); m.updateMatrixWorld = function () { this.matrixWorldNeedsUpdate = false; }; m.matrixAutoUpdate = m.matrixWorldAutoUpdate = false; m.frustumCulled = false; m.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 9); m.computeBoundingSphere = m.computeBoundingBox = () => {}; m.renderOrder = 7 + i * 0.1; m.name = 'fx-double'; m.visible = false; D.parent.add(m); return m; });
    this.k = 0; this.side = 1; this.off = new THREE.Vector3(); this.set = false; this.act = null; this.grow = o.size * 0.8; this.wind = new THREE.Vector3(); this.cov = 1;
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
    const want = S.mood === 'faint' || S.gone > 0.25 || S.lit > 0.25 ? 0 : S.mood === 'sleep' ? 0.12 : Math.min(1, Math.max(0.30 + 0.55 * (1 - F.day), S.mood === 'angry' ? 0.72 : 0, c ? 0.95 : 0, x > 0 ? 1 : 0, st > 4 ? 0.9 : st > 3 ? 0.7 : 0)) * (1 - soft(far, 32, 40));
    this.k += (want - this.k) * Math.min(1, dt * (want > this.k && (c || x) ? 7 : 1.6)); const on = this.k > 0.02 && this.at[this.head] > 0; for (const m of this.meshes) m.visible = on; if (!on) return;
    // it looms over its creature on the far side as seen from the camera, a little towards the tail (or to one side when that points at us), like a shadow thrown on mist
    const P = this.past(t - this.o.late * (1 - 0.6 * x)), cam = F.wonders.cam; w.setFromMatrixColumn(S.root.matrixWorld, 2).setY(0).normalize(); const fx = w.x, fz = w.z; v.set(P.x - cam.x, 0, P.z - cam.z); const cd = v.length() || 1; v.divideScalar(cd); const rx = -v.z, rz = v.x, tail = clamp(-(fx * rx + fz * rz), -1, 1); if (Math.abs(tail) > 0.2) this.side = Math.sign(tail);
    const own = clamp((v.x * fx + v.z * fz - 0.25) / 0.6, 0, 1) * (1 - x), B = this.L * S.root.matrixWorld.getMaxScaleOnAxis(), deep = 0.27 * (1 - 0.7 * x) * (1 - 0.75 * own), wide = tail * 0.30 + this.side * (0.30 + 0.30 * own) * (1 - Math.abs(tail)), go = x * 0.85 * (A?.far || 1); /* own: we look over its back, so it walks beside and leaves the way ahead free */ const ox = (v.x * deep + rx * wide * (1 - 0.6 * x) + fx * go) * B, oz = (v.z * deep + rz * wide * (1 - 0.6 * x) + fz * go) * B; this.own = own;
    const f = this.set ? Math.min(1, dt * (x > 0 ? 12 : 2.2)) : 1; this.set = true; this.off.x += (ox - this.off.x) * f; this.off.z += (oz - this.off.z) * f; this.grow += (this.o.size * (0.80 + (c ? 0.10 : 0) + 0.24 * x * (A?.big || 1)) - this.grow) * Math.min(1, dt * 5);
    const X = P.x + this.off.x, Z = P.z + this.off.z, fl = F.floorAt(X, P.y + 0.5, Z), Y = o?.medium === 'air' || Math.abs(fl - P.y) > L ? P.y : fl, g = this.grow; this.y = this.y === undefined ? Y : this.y + (Y - this.y) * Math.min(1, dt * 6); m1.makeTranslation(X, this.y, Z).multiply(m2.makeScale(g, g, g)).multiply(m2.makeTranslation(-P.x, -P.y, -P.z)); for (const m of this.meshes) m.matrixWorld.copy(m1);
    // between us and the creature it becomes thin: it never hides who it belongs to
    const ax = P.x - cam.x, az = P.z - cam.z, bx = X - cam.x, bz = Z - cam.z, q = (ax * bx + az * bz) / (cd * cd), aside = Math.abs(ax * bz - az * bx) / cd, cover = q < 0.98 && q > 0 ? 1 - 0.72 * (1 - soft(aside, L * 0.35, L)) : 1; this.cov += (cover - this.cov) * Math.min(1, dt * 5);
    this.wind.lerp(v.set(-S.vel.x * 0.02 - fx * 0.05, 0, -S.vel.z * 0.02 - fz * 0.05), Math.min(1, dt * 3)); this.u.uWind.value.copy(this.wind); this.u.uBody.value.set(B * g, this.y, 1 / this.L, t); this.u.uK2.value.set(this.k * this.cov * (1 - 0.4 * own), x);
  }
  dispose() { for (const m of this.meshes) m.removeFromParent(); for (const m of this.mat) m.dispose(); this.tex.dispose(); }
}

/** All living shadows. The nearest ones are drawn (1 on low, 2 on medium, 4 on high). */
export class Doubles {
  constructor(fx, parent) { this.fx = fx; this.parent = parent; this.low = fx.tier === 'low'; this.max = this.low ? 1 : fx.tier === 'high' ? 4 : 2; this.list = new Map(); this.bad = new Set(); this.table = {}; lines().then((t) => { this.table = t || {}; }); }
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
  dispose() { for (const T of this.list.values()) T?.dispose(); this.list.clear(); }
}
