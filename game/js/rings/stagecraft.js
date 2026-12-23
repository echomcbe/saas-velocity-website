// The graphics tools behind every ring scene: bodies of light, flowing streams, flying matter, curtains, discs, flooded ground, backdrop, ribbons, the giant ring.
// Everything is drawn over the untouched creature and human models: a second skin of light covers a body, so no model material is ever changed or recompiled.
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { TAU, clamp, rng } from '../util.js';

export const CLS = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'poison', 'dark', 'light', 'first'];
// c1 main colour, c2 bright edge, deep the dark inside of the body of light, hot the thin line where things burn away, night the colour of the dimmed world
export const TONES = {
  fire: ['#ff5a1c', '#ffc85a', '#5c0f12', '#fff0b0', '#1c0a10'], water: ['#1fa3cf', '#a9f4ff', '#07304f', '#eaffff', '#041a2c'], ice: ['#6cc4f2', '#e4faff', '#1b4a7c', '#ffffff', '#0b1c34'], earth: ['#c07a3a', '#ffd48e', '#4a2a18', '#fff0c0', '#1b120d'],
  leaf: ['#4fae3a', '#d8ff86', '#123f20', '#f8ffd0', '#081c10'], magic: ['#8a49ff', '#ffd76a', '#260f5e', '#fff2ff', '#110726'], sky: ['#58a2ff', '#fff3cc', '#1d3f84', '#ffffff', '#0d1c3a'], electric: ['#ffc812', '#8fe0ff', '#41309a', '#ffffff', '#0e0c26'],
  fairy: ['#ff7cbb', '#fff0b8', '#7a2270', '#ffffff', '#24102c'], poison: ['#8fd11a', '#c678ff', '#2c1650', '#f2ffc0', '#120a20'], dark: ['#5a55e0', '#cdd9ff', '#0d0a2c', '#ffffff', '#05040f'], light: ['#ffb92e', '#fff6d8', '#8a4a10', '#ffffff', '#251708'],
  first: ['#e6b45c', '#fff1d0', '#1c1740', '#ffffff', '#08070f'], // the Creator: gold of its own, and all twelve colours through the wheel below
};
const V = new THREE.Vector3(), W = new THREE.Vector3(), M4 = new THREE.Matrix4();

const NOISE = /* glsl */`
float h11(float p){ p=fract(p*.1031); p*=p+33.33; p*=p+p; return fract(p); }
float h13(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
float vn(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fb(vec3 p){ return vn(p)*.55+vn(p*2.03+3.1)*.29+vn(p*4.1+7.7)*.16; }
vec3 cel(vec3 p){ vec3 i=floor(p),f=fract(p); float a=9.,b=9.,id=0.; for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int z=-1;z<=1;z++){ vec3 g=vec3(x,y,z),q=i+g; vec3 o=vec3(h13(q),h13(q+17.3),h13(q+41.7)); vec3 r=g+o*.85-f; float d=dot(r,r); if(d<a){ b=a; a=d; id=h13(q+5.); } else if(d<b) b=d; } return vec3(sqrt(a),sqrt(b),id); }
vec2 rot(vec2 p,float a){ float c=cos(a),s=sin(a); return vec2(p.x*c-p.y*s,p.x*s+p.y*c); }
float sgd(vec2 p,vec2 a,vec2 b){ vec2 q=p-a,d=b-a; return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.)); }
// one written sign of the rings, chosen by the seed. g in 0..1
float sign_(vec2 g,float s){ vec2 q=vec2((g.x-.5)*.8,g.y); float a=h11(s*7.3+1.),b=h11(s*3.1+5.),c=h11(s*5.7+9.); vec2 m=vec2(0.,.38+.24*a); float R=.17+.07*b,d=abs(length(q-m)-R); d=max(d,.15-length(q-m-R*vec2(cos(c*6.28),sin(c*6.28)))); if(a+b<1.) d=min(d,length(q-m)-.02); vec2 n=q-vec2(0.,a<.5?.88:.12); d=min(d,b<.4?length(n)-.03:length(vec2(max(abs(n.x)-.24,0.),n.y-.05*sin(n.x*14.)))); float w=fwidth(g.y)*1.1+.012; return smoothstep(.045+w,.045,d); } // night script: open moons, seeds and waves; invented, never real letters or runes
`;
const HEAD = /* glsl */`#include <common>
uniform float uTime,uBoost; uniform int uCls; uniform vec3 uC1,uC2,uDeep,uHot,uCenter;
`;
// The First Ring is all twelve classes at once. wheel(q) picks the class and its colours at q turns round the circle, in the order of the rainbow so that neighbours belong together;
// twelve(shader, q) lets a shader written for one class run as all of them, each part of the picture in its own class.
const ROUND = ['fire', 'earth', 'light', 'electric', 'poison', 'leaf', 'ice', 'water', 'sky', 'dark', 'magic', 'fairy'], glv = (h) => { const c = new THREE.Color(h); return `vec3(${c.r.toFixed(4)},${c.g.toFixed(4)},${c.b.toFixed(4)})`; }, pal = (k) => `vec3[12](${ROUND.map((c) => glv(TONES[c][k])).join(',')})`;
const ALL = /* glsl */`
const int WO[12]=int[12](${ROUND.map((c) => CLS.indexOf(c)).join(',')}); const vec3 PA[12]=${pal(0)}; const vec3 PB[12]=${pal(1)}; const vec3 PD[12]=${pal(2)};
int kls; float all_; vec3 k1,k2,k3; // all_ = 1 for the First Ring
void wheel(float q){ float x=fract(q)*12.; int i=min(int(x),11),j=i==11?0:i+1; float f=smoothstep(.7,1.,fract(x)); kls=WO[i]; k1=mix(PA[i],PA[j],f); k2=mix(PB[i],PB[j],f); k3=mix(PD[i],PD[j],f); }
`;
export const twelve = (src, q, after = '') => ALL + src.replace(/uCls/g, 'kls').replace(/uC1\b/g, 'k1').replace(/uC2\b/g, 'k2').replace(/uDeep\b/g, 'k3').replace('void main(){', `void main(){ kls=uCls; all_=uCls==12?1.:0.; k1=uC1; k2=uC2; k3=uDeep; if(uCls==12){ wheel(${q}); ${after} }`);
const OUT = `
gl_FragColor.rgb*=uBoost;
#include <tonemapping_fragment>
#include <colorspace_fragment>`;
const over = { transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendEquation: THREE.AddEquation }; // colour is already multiplied; alpha 0 adds light, alpha 1 covers

/** The world goes dark by exposure; this lifts the light of the scene by the same amount. One value for all scenes. */
export const BOOST = { value: 1 };
/** Shared values of one scene. */
export function tones(cls) {
  const t = TONES[cls] || TONES.fire, c = (h) => ({ value: new THREE.Color(h) });
  return { uTime: { value: 0 }, uBoost: BOOST, uCls: { value: Math.max(0, CLS.indexOf(cls)) }, uC1: c(t[0]), uC2: c(t[1]), uDeep: c(t[2]), uHot: c(t[3]), uNight: c(t[4]), uCenter: { value: new THREE.Vector3() } };
}
export function retone(u, cls) { const t = TONES[cls] || TONES.fire; u.uCls.value = Math.max(0, CLS.indexOf(cls)); u.uC1.value.set(t[0]); u.uC2.value.set(t[1]); u.uDeep.value.set(t[2]); u.uHot.value.set(t[3]); u.uNight.value.set(t[4]); }
const share = (u, own) => Object.assign({ uTime: u.uTime, uBoost: BOOST, uCls: u.uCls, uC1: u.uC1, uC2: u.uC2, uDeep: u.uDeep, uHot: u.uHot, uNight: u.uNight, uCenter: u.uCenter }, own);

// ---------------------------------------------------------------------------------------------------------------
// Body of light
// ---------------------------------------------------------------------------------------------------------------
const PAT = /* glsl */`
// How each element eats and builds a body: 0..1, small numbers go first
float pat(vec3 p,float t){
  if(uCls==0) return fb(vec3(p.x*3.6,p.y*2.6-t*1.4,p.z*3.6));
  if(uCls==1) return .5+.5*sin(p.y*7.+sin(p.x*4.+t*3.)*1.3+sin(p.z*5.-t*2.4)*1.1);
  if(uCls==2) return cel(p*3.1).z;
  if(uCls==3) return h13(floor(p*vec3(3.4,4.2,3.4)+.5*step(.5,fract(floor(p.y*4.2)*.5))));
  if(uCls==4){ vec3 q=p; q.xz=rot(q.xz,.6); vec3 c=cel(q*vec3(4.4,2.2,4.4)); return c.z*.75+c.x*.3; }
  if(uCls==5) return .5+.5*sin(p.y*20.+atan(p.z,p.x)*2.);
  if(uCls==6) return fb(vec3(p.x*1.4+t*2.,p.y*7.,p.z*1.4));
  if(uCls==7) return h13(vec3(floor(p.y*16.),floor(t*11.),3.));
  if(uCls==8){ vec3 c=cel(p*4.6); return smoothstep(.1,.75,c.x)*.8+c.z*.2; }
  if(uCls==9) return smoothstep(.2,.8,vn(p*2.3+vec3(0.,-t*.8,0.)));
  if(uCls==10) return fb(p*2.4+vec3(t*.5,-t*.7,0.));
  return vn(vec3(p.x*15.,p.y*1.1-t*1.6,p.z*15.));
}`;
const BODY_V = HEAD + /* glsl */`
#include <skinning_pars_vertex>
#include <morphtarget_pars_vertex>
uniform float uSc,uLift,uPuff,uWob,uTwist,uY0,uY1,uSpin,uSqueeze; uniform vec3 uPivot,uShift; varying vec3 vP,vN,vW; varying float vH; varying vec2 vMapUv;
void main(){
  #include <beginnormal_vertex>
  #include <morphnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <morphtarget_vertex>
  #include <skinning_vertex>
  vMapUv=uv; vec3 w=(modelMatrix*vec4(transformed,1.)).xyz; vec3 n=normalize(mat3(modelMatrix)*objectNormal);
  vH=(w.y-uY0)/max(uY1-uY0,.01); vP=w-vec3(uPivot.x,uY0,uPivot.z);
  w+=n*(uPuff+uWob*(sin(vP.y*5.+uTime*7.)+sin(vP.x*6.-uTime*5.+vP.z*4.))*.5);
  vec3 d=w-uPivot; float a=uSpin+uTwist*(vH-.3); float c=cos(a),s=sin(a); d.xz=vec2(d.x*c+d.z*s,-d.x*s+d.z*c); n.xz=vec2(n.x*c+n.z*s,-n.x*s+n.z*c);
  d.xz*=mix(1.,.22,uSqueeze*smoothstep(0.,1.,vH)); d.y*=1.+uSqueeze*.55;
  w=uPivot+d*uSc+uShift+vec3(0.,uLift,0.); vW=w; vN=n; gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);
}`;
const BODY_F = HEAD + NOISE + twelve(PAT + /* glsl */`
uniform float uRad,uIn,uOut,uDirIn,uDirOut,uRag,uAdd,uGlow,uHeat,uCut,uAlphaTest,uFloor; uniform sampler2D uMap; uniform vec3 uSun; varying vec3 vP,vN,vW; varying float vH; varying vec2 vMapUv;
// dir 1 feet first, -1 head first, 2 from the heart outwards, 3 from the edges inwards, 0 everywhere at once
float key(float dir,float k){ float h=clamp(vH,0.,1.); float r=clamp(length(vec3(vP.x/uRad,(vH-.55)*1.7,vP.z/uRad)),0.,1.); float g=dir>1.5?(dir>2.5?1.-r:r):dir>.5?h:dir<-.5?1.-h:k; return mix(g,k,dir==0.?1.:uRag); }
void main(){
  if(uAlphaTest>0.&&texture2D(uMap,vMapUv).a<uAlphaTest) discard;
  if(vW.y<uFloor) discard;
  float k=pat(vP,uTime); float a=uIn-key(uDirIn,k), b=key(uDirOut,k)-uOut; if(a<0.||b<0.) discard;
  float edge=max(smoothstep(.075,.0,a)*step(uIn,1.05),smoothstep(.085,.0,b)*step(-.02,uOut));
  vec3 N=normalize(vN)*(gl_FrontFacing?1.:-1.), E=normalize(cameraPosition-vW); float f=1.-clamp(dot(N,E),0.,1.);
  if(uAdd>.5){ float rim=pow(f,2.4); float vein=smoothstep(.56,.72,vn(vec3(vP.x*4.,vP.y*3.-uTime*1.3,vP.z*4.)+k*.6)); vec3 c=uC1*rim*1.5+uC2*rim*rim*1.3+uC1*vein*.35*(.4+f); c=c*uGlow+uHot*edge; gl_FragColor=vec4(c,rim*.25*uGlow);
  ${OUT}
  return; }
  float up=N.y*.5+.5, lit=max(dot(N,uSun),0.); vec3 c=mix(uDeep,uC1,.10+.42*lit+.20*up); float flow=pat(vP*1.15+vec3(0.,-uTime*.55,0.),uTime*.6); c+=uC1*smoothstep(.52,.95,flow)*.45; c+=uC2*(pow(f,2.4)*1.05+pow(f,6.)*.9); c*=.62+uGlow*.5; c=mix(c,mix(uC2,uHot,.4),uHeat*.5); c=mix(c,mix(uC2,uHot,.6)*1.7,edge);
  gl_FragColor=vec4(c,1.);
  ${OUT}
}`, 'atan(vP.z,vP.x)/6.2831853+vH*.6-uTime*.12', 'k1=mix(k1,uC1,.22)*.9; k2=mix(k2,uC2,.5); k3=mix(k3,uDeep,.75);');
let blank; const noMap = () => (blank ||= (() => { const t = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); t.needsUpdate = true; return t; })());
function bodyMaterial(u, own, add) {
  const m = new THREE.ShaderMaterial({ vertexShader: BODY_V, fragmentShader: BODY_F, uniforms: share(u, own), side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1.5, polygonOffsetUnits: -3 });
  if (add) Object.assign(m, over, { side: THREE.FrontSide }); m.toneMapped = true; return m;
}

const still = () => {}; // the covered mesh already keeps the matrices up to date
/** A skin of light over any model (skinned or not). */
export class LightBody {
  constructor(u, add = false) {
    this.u = { uSc: { value: 1 }, uLift: { value: 0 }, uPuff: { value: add ? 0.012 : 0.004 }, uWob: { value: 0 }, uTwist: { value: 0 }, uSpin: { value: 0 }, uSqueeze: { value: 0 }, uY0: { value: 0 }, uY1: { value: 1 }, uPivot: { value: new THREE.Vector3() }, uShift: { value: new THREE.Vector3() }, uRad: { value: 1 }, uIn: { value: 2 }, uOut: { value: -1 }, uDirIn: { value: 1 }, uDirOut: { value: 1 }, uRag: { value: 0.22 }, uAdd: { value: add ? 1 : 0 }, uGlow: { value: 1 }, uHeat: { value: 0 }, uFloor: { value: -1e6 }, uSun: { value: new THREE.Vector3(0.45, 0.75, 0.45).normalize() } };
    this.shared = u; this.add = add; this.shells = []; this.mats = new Map(); this.root = null; this.box = new THREE.Box3(); this.on = false;
  }
  material(src) { // cut-out parts such as eyes keep their outline
    const at = src?.alphaTest || 0, map = at > 0 ? src.map : null, key = map ? map.uuid : ''; if (this.mats.has(key)) return this.mats.get(key); const m = bodyMaterial(this.shared, { ...this.u, uMap: { value: map || noMap() }, uAlphaTest: { value: map ? at : 0 } }, this.add); this.mats.set(key, m); return m;
  }
  attach(root) {
    this.detach(); this.root = root; if (!root) return this; root.updateWorldMatrix(true, false); root.updateMatrixWorld(true); /* not updateWorldMatrix(true, true): only this one tells a skinned mesh where it stands */ const list = []; const shown = (o) => { for (let q = o; q && q !== root; q = q.parent) if (!q.visible) return false; return true; }; root.traverse((o) => { if (o.isMesh && !o.isInstancedMesh && !o.userData.lightShell && !o.userData.noShell && shown(o) && o.geometry?.attributes.position && !(o.material?.transparent && o.material.opacity < 0.2)) list.push(o); });
    for (const o of list) {
      const mat = this.material(Array.isArray(o.material) ? o.material[0] : o.material); let s;
      if (o.isSkinnedMesh) { s = new THREE.SkinnedMesh(o.geometry, mat); s.skeleton = o.skeleton; s.bindMatrix = o.bindMatrix; s.bindMatrixInverse = o.bindMatrixInverse; } else s = new THREE.Mesh(o.geometry, mat);
      if (o.morphTargetInfluences) { s.morphTargetInfluences = o.morphTargetInfluences; s.morphTargetDictionary = o.morphTargetDictionary; }
      s.userData.lightShell = true; s.frustumCulled = false; s.castShadow = s.receiveShadow = false; s.renderOrder = this.add ? 6 : 1; s.matrixAutoUpdate = false; s.matrixWorldAutoUpdate = false; s.matrixWorld = o.matrixWorld; s.updateMatrixWorld = s.updateWorldMatrix = still; s.visible = this.on; s.userData.of = o; this.shells.push(s);
    }
    this.measure(); return this;
  }
  /** Which scene node holds the shells: they share the world matrix of the mesh they cover, so any parent will do. */
  addTo(node) { for (const s of this.shells) node.add(s); this.node = node; return this; }
  measure() { // real size of the posed body, from a spread of its points
    const b = this.box.makeEmpty(); for (const s of this.shells) { const o = s.userData.of, n = o.geometry.attributes.position.count, step = Math.max(1, Math.floor(n / 260)); if (o.isSkinnedMesh) o.skeleton.update(); for (let i = 0; i < n; i += step) { o.getVertexPosition(i, V).applyMatrix4(o.matrixWorld); if (isFinite(V.x)) b.expandByPoint(V); } }
    if (b.isEmpty()) { this.root.getWorldPosition(V); b.set(V, W.copy(V).addScalar(1)); } this.u.uY0.value = b.min.y; this.u.uY1.value = b.max.y; this.u.uRad.value = Math.max(0.3, (b.max.x - b.min.x) / 2, (b.max.z - b.min.z) / 2); this.root.getWorldPosition(this.u.uPivot.value); return b;
  }
  refit() { this.root.getWorldPosition(this.u.uPivot.value); }
  get lost() { const s = this.shells[0]; if (!s) return true; let o = s.userData.of; while (o) { if (o === this.root) return false; o = o.parent; } return true; } // the model was swapped underneath
  show(on) { this.on = on; for (const s of this.shells) s.visible = on; }
  reset() { const u = this.u; u.uSc.value = 1; u.uLift.value = u.uWob.value = u.uTwist.value = u.uSpin.value = u.uHeat.value = u.uSqueeze.value = 0; u.uGlow.value = 1; u.uIn.value = 2; u.uOut.value = -1; u.uFloor.value = -1e6; u.uShift.value.set(0, 0, 0); u.uPuff.value = this.add ? 0.012 : 0.004; }
  detach() { for (const s of this.shells) s.removeFromParent(); this.shells.length = 0; for (const [k, m] of this.mats) if (k) { m.dispose(); this.mats.delete(k); } this.root = null; this.on = false; }

  /** n points spread evenly over the skin, world space, sorted from the feet up. Returns Float32Array n*3. */
  points(n, seed = 1) {
    const r = rng(seed), src = []; let total = 0; for (const s of this.shells) { const o = s.userData.of, g = o.geometry, c = g.index ? g.index.count : g.attributes.position.count; if (o.isSkinnedMesh) o.skeleton.update(); src.push({ o, c, a: total }); total += c; }
    const out = new Float32Array(n * 3), P = [], A = V, B = W, C = new THREE.Vector3(); let avg = 0, seen = 0; if (!total) return out;
    for (let i = 0, guard = 0; i < n && guard < n * 7; guard++) {
      const t = r() * total; let e = src[0]; for (const q of src) if (t >= q.a) e = q; const g = e.o.geometry, tri = Math.min(Math.floor((t - e.a) / 3), Math.floor(e.c / 3) - 1) * 3, ix = g.index, pa = g.attributes.position; if (tri < 0) continue; const i0 = ix ? ix.getX(tri) : tri, i1 = ix ? ix.getX(tri + 1) : tri + 1, i2 = ix ? ix.getX(tri + 2) : tri + 2;
      A.fromBufferAttribute(pa, i0); B.fromBufferAttribute(pa, i1); C.fromBufferAttribute(pa, i2); B.sub(A); C.sub(A); const area = B.cross(C).length(); seen++; avg += (area - avg) / Math.min(seen, 400); if (seen > 40 && area < avg * r() * 1.8) continue;
      const v = new THREE.Vector3(); e.o.getVertexPosition(r() < 0.34 ? i0 : r() < 0.5 ? i1 : i2, v).applyMatrix4(e.o.matrixWorld); if (!isFinite(v.x)) continue; P.push(v); i++;
    }
    while (P.length && P.length < n) P.push(P[Math.floor(r() * P.length)]); P.sort((a, b) => a.y - b.y); P.forEach((p, i) => { out[i * 3] = p.x; out[i * 3 + 1] = p.y; out[i * 3 + 2] = p.z; }); return out;
  }
  dispose() { this.detach(); for (const m of this.mats.values()) m.dispose(); this.mats.clear(); }
}

// ---------------------------------------------------------------------------------------------------------------
// Streams: long soft sparks that carry a body from one shape to the next, each element on its own road
// ---------------------------------------------------------------------------------------------------------------
const ROAD = /* glsl */`
uniform float uR,uH,uGround;
vec3 ringP(float a,float r,float y){ return vec3(uCenter.x+cos(a)*r,y,uCenter.z+sin(a)*r); }
vec3 road(vec3 a,vec3 b,float k,vec4 s){
  float e=k*k*(3.-2.*k), u=sin(k*3.14159), st=floor(s.w*5.)/5.; vec3 m=mix(a,b,e), c=uCenter, o; float an;
  if(uCls==0){ an=k*7.+st*6.283+s.z*.8; o=ringP(an,uR*(.35+.5*s.y),m.y+u*uH*.35); return mix(m,o,u*.85); }
  if(uCls==1){ an=st*6.283+k*5.2; o=ringP(an,uR*(.75+.12*s.y),c.y+sin(an*2.+st*9.)*uH*.32+(s.z-.5)*.18); return mix(m,o,u*u*.95+.05*u); }
  if(uCls==2){ float q=k*6.; float f=smoothstep(.55,1.,fract(q)); float kk=(floor(q)+f)/6.; m=mix(a,b,kk); o=normalize(m-c+1e-3)*uR*.45*sin(kk*3.14159); return m+floor(o*6.+.5)/6.*(.5+s.y); }
  if(uCls==3){ o=ringP(s.w*6.283,uR*(.3+.8*s.y),uGround+.05); return k<.42?mix(a,o,pow(k/.42,2.)):mix(o,b,1.-pow(1.-(k-.42)/.58,2.2)); }
  if(uCls==4){ an=st*6.283-k*8.; o=ringP(an+sin(k*21.+s.z*6.)*.1,uR*(.45+.65*u*s.y),mix(uGround,uGround+uH*1.05,fract(k*.9+s.y*.25))+sin(k*17.+s.z*20.)*.1); return mix(m,o,u*.9); }
  if(uCls==5){ float ax=floor(s.w*3.); an=s.z*6.283+k*5.; vec3 q=vec3(cos(an),sin(an),0.)*uR*.95; if(ax>1.5) q=vec3(q.x,0.,q.y); else if(ax>.5) q=vec3(0.,q.y,q.x); o=c+q; return k<.5?mix(a,o,smoothstep(0.,.5,k)):mix(o,b,smoothstep(.5,1.,k)); }
  if(uCls==6){ an=k*9.+st*6.283; float up=uH*(1.1+.5*s.y); o=ringP(an,uR*(.25+.35*s.y),uGround+up); return k<.55?mix(a,o,1.-pow(1.-k/.55,2.)):mix(o,b,pow((k-.55)/.45,2.2)); }
  if(uCls==7){ float q=floor(k*9.+s.z); vec3 j=vec3(h11(q+s.x*91.),h11(q+s.y*57.+3.),h11(q+s.z*73.+7.))-.5; return m+j*u*uR*1.25; }
  if(uCls==8){ an=st*6.283+k*6.283; o=ringP(an,uR*(.55+.25*sin(k*9.+s.z*6.)),mix(uGround+.1,uGround+uH,k)+sin(an*3.)*.08); return mix(m,o,u*.92); }
  if(uCls==9){ return m+vec3(sin(uTime*2.+s.x*40.),0.,cos(uTime*1.7+s.y*40.))*.16*u+vec3(0.,u*uH*.22*s.z,0.)+(m-c)*vec3(1.,0.,1.)*u*.5; }
  if(uCls==10){ an=s.w*6.283+k*4.; o=ringP(an,uR*(.15+.75*s.y)*(1.-k*.4),uGround+.04); return k<.5?mix(a,o,pow(k*2.,1.6)):mix(o,b,1.-pow(1.-(k-.5)*2.,2.)); }
  o=vec3(m.x,uGround+uH*(1.25+.25*s.y),m.z); return k<.5?mix(vec3(a.x,a.y,a.z),vec3(a.x,o.y,a.z),pow(k*2.,1.5)):mix(vec3(b.x,o.y,b.z),b,1.-pow(1.-(k-.5)*2.,1.8));
}`;
const STREAM_V = HEAD + `float h11(float p){ p=fract(p*.1031); p*=p+33.33; p*=p+p; return fract(p); }\n` + twelve(ROAD + /* glsl */`
attribute vec3 aA,aB; attribute vec4 aS; uniform float uK,uSpread,uSize,uLen; uniform vec3 uDA,uDB; varying vec2 vQ; varying float vL,vSeed,vStr,vK;
void main(){ vK=floor(fract(aS.z*7.31+aS.x*3.17)*12.);
  float k=clamp((uK*(1.+uSpread)-aS.x*uSpread),0.,1.); vec3 a=aA+uDA,b=aB+uDB; vec3 p=road(a,b,k,aS), q=road(a,b,max(k-uLen*(.6+.8*aS.y),0.),aS);
  vec4 v0=viewMatrix*vec4(p,1.), v1=viewMatrix*vec4(q,1.); vec2 d=v0.xy-v1.xy; float l=length(d); d=l>1e-4?d/l:vec2(0.,1.); vec2 n=vec2(-d.y,d.x); float life=smoothstep(0.,.08,k)*(1.-smoothstep(.9,1.,k)); float w=uSize*(.3+pow(aS.z,5.)*2.2)*life; w*=clamp(-v0.z*.16,.5,2.2);
  vec4 v=mix(v1,v0,position.y*.5+.5); v.xy+=n*position.x*w+d*position.y*w; vQ=position.xy; vStr=clamp(l/(l+w*2.),0.,1.); vL=life; vSeed=aS.w; gl_Position=projectionMatrix*v; if(life<=0.) gl_Position=vec4(2.,2.,2.,1.);
}`, '(floor(fract(aS.z*7.31+aS.x*3.17)*12.)+.1)/12.');
const STREAM_F = HEAD + twelve(/* glsl */`
uniform float uA; varying vec2 vQ; varying float vL,vSeed,vStr,vK;
void main(){ float x=abs(vQ.x), y=vQ.y*.5+.5; float tail=mix(1.,smoothstep(0.,1.,y),vStr); float g=(1.-smoothstep(0.,1.,x))*smoothstep(1.,.75,abs(vQ.y)); float core=(1.-smoothstep(.0,.42,x))*tail; vec3 c=mix(uC1,uC2,step(.55,vSeed))*g*g*tail+uHot*core*core*mix(.85,.3,all_); float a=g*tail*vL*uA; if(a<.004) discard; gl_FragColor=vec4(c*vL*uA*1.25,a*.5);
${OUT}
}`, '(floor(vK+.5)+.1)/12.');
export class Streams {
  constructor(u, max) {
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); this.max = max; this.A = new THREE.InstancedBufferAttribute(new Float32Array(max * 3), 3); this.B = new THREE.InstancedBufferAttribute(new Float32Array(max * 3), 3); const s = new Float32Array(max * 4), r = rng(77); for (let i = 0; i < s.length; i++) s[i] = r(); this.S = new THREE.InstancedBufferAttribute(s, 4);
    g.setAttribute('aA', this.A); g.setAttribute('aB', this.B); g.setAttribute('aS', this.S); g.instanceCount = max; this.u = { uK: { value: 0 }, uSpread: { value: 0.55 }, uSize: { value: 0.045 }, uLen: { value: 0.07 }, uA: { value: 1 }, uDA: { value: new THREE.Vector3() }, uDB: { value: new THREE.Vector3() }, uR: { value: 1 }, uH: { value: 2 }, uGround: { value: 0 } };
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: STREAM_V, fragmentShader: STREAM_F, uniforms: share(u, this.u), side: THREE.DoubleSide, forceSinglePass: true, ...over })); this.mesh.frustumCulled = false; this.mesh.renderOrder = 8; this.mesh.visible = false;
  }
  /** From one cloud of points to another, both sorted from the feet up; heads go to heads and feet to feet. */
  set(a, b) { const n = Math.min(this.max, a.length / 3); this.A.array.set(a.subarray(0, n * 3)); this.B.array.set(b.subarray(0, n * 3)); this.A.needsUpdate = this.B.needsUpdate = true; this.mesh.geometry.instanceCount = n; }
  k(v, a = 1) { this.u.uK.value = v; this.u.uA.value = a; this.mesh.visible = v > 0 && v < 1 && a > 0.01; }
  dispose() { this.mesh.geometry.dispose(); this.mesh.material.dispose(); }
}

// ---------------------------------------------------------------------------------------------------------------
// Matter: solid pieces of the element, lit by daylight and by the glowing body in the middle
// ---------------------------------------------------------------------------------------------------------------
export const SWARM = 0, SPIKE = 1, PANEL = 2, PETAL = 3;
const MATTER_V = HEAD + /* glsl */`
attribute vec4 iA,iB; attribute vec3 iG; uniform int uMode; uniform float uIn,uOut,uSuck,uR,uH,uGround,uSpinT,uBend,uScale,uOpen,uLean,uClear; varying vec3 vN,vW; varying float vY,vS,vFade; varying vec3 vL;
mat3 basis(vec3 y,vec3 zh){ vec3 x=normalize(cross(y,zh)); vec3 z=cross(x,y); return mat3(x,y,z); }
mat3 turn(vec3 a,float t){ float c=cos(t),s=sin(t),o=1.-c; return mat3(o*a.x*a.x+c,o*a.x*a.y+a.z*s,o*a.z*a.x-a.y*s,o*a.x*a.y-a.z*s,o*a.y*a.y+c,o*a.y*a.z+a.x*s,o*a.z*a.x+a.y*s,o*a.y*a.z-a.x*s,o*a.z*a.z+c); }
void main(){
  vec3 p=position,n=normal; float seed=iB.z, dl=iA.w, inn=clamp((uIn*1.45-dl*.45),0.,1.), out1=max(uOut-iB.w*.12,0.); vec3 C=uCenter; vec3 axis=normalize(vec3(iB.z-.5,iB.w-.5,fract(iB.z*7.)-.5)+1e-3); vec3 w; mat3 R; float sz=iB.x*uScale; vFade=1.;
  float ang=iA.x+uSpinT*(.6+.5*iB.w); vec3 od=vec3(cos(ang),0.,sin(ang));
  if(uMode==0){ // swarm around the body
    float r=uR*mix(2.4,.55+.75*iA.y,smoothstep(0.,1.,inn)); float y=uGround+uH*(fract(iA.z+uTime*.12*iB.y*.25)*1.15); r*=1.-uSuck*.85; y=mix(y,C.y,uSuck*.8); w=vec3(C.x,y,C.z)+od*r; float ob=out1; w+=(od*1.5+vec3(0.,.55+iB.w*.7,0.))*uR*1.5*(1.-exp(-ob*2.6)); w.y-=ob*ob*2.6; w.y=max(w.y,uGround+.03);
    R=turn(axis,uTime*iB.y+seed*20.); sz*=smoothstep(0.,.3,inn)*(1.-uSuck*.75)*(1.-smoothstep(.75,1.15,ob)); p=R*(p*sz); n=R*n; w+=p; }
  else if(uMode==1){ // grows out of the ground
    float g=inn; g=g<1.?1.-pow(1.-g,3.)*cos(g*7.):1.; vec3 b=C+vec3(cos(iA.x),0.,sin(iA.x))*uR*iA.y; b.y=iG.y; vec3 oo=vec3(cos(iA.x),0.,sin(iA.x)); vec3 eye=normalize(vec3(cameraPosition.x-C.x,0.,cameraPosition.z-C.z)); float fr=dot(oo,eye); g*=1.-uClear*smoothstep(.1,.85,fr); vec3 y=normalize(vec3(0.,1.,0.)-oo*(uLean*(.5+iA.z))+(axis*.16)); float ob=out1; vec3 fo=normalize(oo-eye*max(fr,0.)*1.1*step(.01,uClear)+1e-4); vec3 fly=(fo*1.6+vec3(0.,(1.+seed)*(1.-uClear*smoothstep(-.2,.6,fr)*.8),0.))*uR*.95*(1.-exp(-ob*2.8)); R=turn(axis,ob*4.*(seed-.4))*basis(y,oo); p*=vec3(iB.x,uH*iA.z*1.0*g,iB.x)*vec3(uScale,1.,uScale); float bend=uBend*p.y*p.y; p.z-=bend; w=b+R*p+fly; w.y-=ob*ob*3.4; w.y=max(w.y,uGround-1.5); n=R*n; vFade=1.-smoothstep(.65,1.1,ob); w=mix(b+fly-vec3(0.,ob*ob*3.4,0.),w,mix(.0,1.,vFade)); }
  else if(uMode==2){ // plates closing into a shell
    vec3 d=normalize(vec3(cos(iA.x)*cos(iA.z),sin(iA.z),sin(iA.x)*cos(iA.z))); float far=1.+(1.-smoothstep(0.,1.,inn))*1.6; vec3 b=C+d*vec3(uR,uH*.5,uR)*far; R=basis(normalize(cross(d,vec3(d.z,.2,-d.x))),d); R=turn(axis,(1.-inn)*3.+out1*5.*(seed-.5))*R; w=b+R*(p*iB.x*uScale*smoothstep(0.,.25,inn))+d*uR*1.9*(1.-exp(-out1*2.7)); w.y-=out1*out1*3.; w.y=max(w.y,uGround+.04); n=R*n; vFade=1.-smoothstep(.6,1.1,out1); w=mix(b,w,1.); p*=vFade; }
  else { // petals hinged on the ground: closed bud, open flower
    float ring=iA.y; vec3 oo=vec3(cos(iA.x),0.,sin(iA.x)), tg=vec3(-oo.z,0.,oo.x); float t=clamp(p.y,0.,1.), open=clamp(uOpen*1.3-iA.w*.3,0.,1.1), L=uH*iA.z*smoothstep(0.,1.,inn);
    float p0=mix(.62,.95+.25*ring,open), cu=mix(-1.75,.75,open), ax=0., ay=0.; for(int i=0;i<6;i++){ float ph=p0+cu*t*(float(i)+.5)/6.; ax+=sin(ph)*t/6.; ay+=cos(ph)*t/6.; } float pe=p0+cu*t;
    vec3 b=C+oo*uR*(.2+.1*ring); b.y=iG.y; vec3 fw=oo*cos(pe)-vec3(0.,sin(pe),0.); float wd=p.x*iB.x*uScale*mix(.35,1.,smoothstep(0.,.6,inn)); w=b+(oo*ax+vec3(0.,ay,0.))*L+tg*wd-fw*abs(p.x)*abs(p.x)*mix(1.1,-.5,open)*iB.x*uScale; n=normalize(fw+tg*p.x*mix(1.1,-.5,open)); vFade=1.-uOut; }
  vW=w; vN=n; vY=position.y; vS=seed; vL=position; gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); if(sz<=.0005) gl_Position=vec4(2.,2.,2.,1.);
}`;
const MATTER_F = HEAD + NOISE + twelve(/* glsl */`
uniform float uA,uLit,uGlowIn,uCrack,uThin; uniform int uMode; uniform vec3 uSun; varying vec3 vN,vW,vL; varying float vY,vS,vFade;
void main(){
  vec3 N=normalize(vN); vec3 E=normalize(cameraPosition-vW); if(dot(N,E)<0.) N=-N; float f=1.-max(dot(N,E),0.); vec3 toC=uCenter-vW; float dc=length(toC); toC/=dc; float inner=(max(dot(N,toC),0.)*.8+.25)*uGlowIn/(1.+dc*dc*.35); float sun=max(dot(N,uSun),0.), sky=.5+.5*N.y; vec3 base,em=vec3(0.); float a=1.;
  if(uCls==0){ float k=fb(vL*2.5+vS*9.); base=mix(vec3(.03,.018,.016),uC1*.25,step(.62,k)); em=mix(uC1,uC2,k)*smoothstep(.5,.68,k)*1.4; }
  else if(uCls==1){ base=mix(uDeep*1.2,uC1,.4+.3*sky); em=uC2*(pow(f,2.2)*.95+pow(max(dot(reflect(-uSun,N),E),0.),30.)*1.6); a=.62+.38*f; }
  else if(uCls==2){ float fac=.5+.5*vn(vec3(vL.xz*2.,vS*30.)+vL.y*.7); base=mix(uC1*.75,uC2,.25+.5*fac)*.95; em=uC2*(pow(f,2.)*.55+pow(max(dot(reflect(-uSun,N),E),0.),24.)*1.2)+uC1*.14; float cr=abs(vn(vL*vec3(3.,5.,3.)+vS*7.)-.5); em+=uHot*uCrack*smoothstep(.06,.0,cr)*1.6; a=.9; }
  else if(uCls==3){ float k=vn(vL*vec3(6.,9.,6.)+vS*31.), st=vn(vec3(vS*9.,vL.y*13.,vS*3.)); base=mix(vec3(.17,.105,.065),vec3(.5,.33,.2),k*.6+st*.4); base=mix(base,vec3(.21,.3,.1),smoothstep(.72,.9,N.y+k*.2)*.7); float cr=abs(vn(vL*3.4+vS*13.)-.5); em=uC2*smoothstep(.035,.0,cr)*(.35+uCrack*1.8); }
  else if(uCls==4){ float mid=smoothstep(.07,.0,abs(vL.x)), vein=smoothstep(.12,.0,abs(fract(vL.y*7.+abs(vL.x)*3.2)-.5)-.38); base=mix(uDeep*1.6,uC1*.85,smoothstep(-.1,1.,vY)); base=mix(base,uC2*.75,mid*.55+vein*.1); em=uC1*inner*.6+uC2*pow(f,3.)*.3; }
  else if(uCls==5){ base=uDeep*1.4; em=mix(uC1*1.1,uC2*1.2,step(.6,vS))*(.35+pow(f,1.5)*1.3); }
  else if(uCls==6){ float bar=.5+.5*sin(vL.y*42.+abs(vL.x)*26.); base=mix(vec3(.82,.88,1.),uC1*.75,smoothstep(.55,1.,vY)*.8)*(.86+.14*bar); base=mix(base,uC2,smoothstep(.05,.0,abs(vL.x))*.7); em=uC1*.08; }
  else if(uCls==7){ base=uC1*.8; em=mix(uC1,uHot,.45)*1.25; }
  else if(uCls==8){ float r=length(vL.xy-vec2(0.,.4)); base=mix(uHot*.95,uC1*.95,smoothstep(.15,.8,vY+abs(vL.x)*.4)); em=uC1*inner*.45+uC2*pow(f,2.4)*.35+uC1*.12; }
  else if(uCls==9){ vec3 fl=mix(uC1,uC2,.5+.5*sin(f*5.+vS*20.+vL.y*3.)); base=vec3(0.); em=fl*(pow(f,1.9)*1.25+.06)+vec3(1.)*pow(max(dot(reflect(-uSun,N),E),0.),60.)*1.5; a=pow(f,1.6)*.6+.1; }
  else if(uCls==10){ base=vec3(.012,.01,.03); em=uC2*(pow(f,3.2)*.9)+uC1*pow(f,1.4)*.35; }
  else { base=uC1*.5; em=mix(uC2,uHot,.5)*(.55+pow(f,1.5)*.6); a=.9; }
  vec3 c=base*(sky*vec3(.6,.72,.9)*.85+sun*vec3(1.35,1.2,1.))*uLit+em+uC1*base*inner*2.6+uC1*inner*.22; a*=mix(1.,.05+.6*pow(f,1.9),uThin); if(uMode==1||uMode==2){ float D=distance(cameraPosition,uCenter), nr=smoothstep(.34*D,.62*D,distance(cameraPosition,vW)); if(nr<fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))) discard; } a*=uA*clamp(vFade,0.,1.); if(a<.01) discard; gl_FragColor=vec4(c*a,uCls==9?a*.55:a);
${OUT}
}`, 'floor(vS*11.99)/12.+.004');
export class Matter {
  constructor(u, geo, n, mode, layout) {
    const g = new THREE.InstancedBufferGeometry(); for (const k of ['position', 'normal']) g.setAttribute(k, geo.attributes[k]); if (geo.index) g.setIndex(geo.index); const a = new Float32Array(n * 4), b = new Float32Array(n * 4); this.G = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3); const r = rng(911 + n + mode * 7);
    for (let i = 0; i < n; i++) { const o = layout ? layout(i, n, r) : {}; a.set([o.a ?? r() * TAU, o.r ?? r(), o.h ?? r(), o.d ?? r()], i * 4); b.set([o.s ?? 0.6 + r() * 0.7, o.spin ?? (r() - 0.5) * 9, r(), r()], i * 4); }
    g.setAttribute('iA', new THREE.InstancedBufferAttribute(a, 4)); g.setAttribute('iB', new THREE.InstancedBufferAttribute(b, 4)); g.setAttribute('iG', this.G); g.instanceCount = n; this.a = a; this.n = n; this.mode = mode;
    this.u = { uMode: { value: mode }, uIn: { value: 0 }, uOut: { value: 0 }, uSuck: { value: 0 }, uR: { value: 1 }, uH: { value: 2 }, uGround: { value: 0 }, uSpinT: { value: 0 }, uBend: { value: 0 }, uScale: { value: 0.1 }, uOpen: { value: 0 }, uLean: { value: 0.4 }, uA: { value: 1 }, uLit: { value: 1 }, uGlowIn: { value: 1 }, uCrack: { value: 0 }, uClear: { value: 0 }, uThin: { value: 0 }, uSun: { value: new THREE.Vector3(0.45, 0.75, 0.45).normalize() } };
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: MATTER_V, fragmentShader: MATTER_F, uniforms: share(u, this.u), side: THREE.DoubleSide, ...over, depthWrite: true })); this.mesh.material.forceSinglePass = true; this.mesh.frustumCulled = false; this.mesh.renderOrder = 3; this.mesh.visible = false;
  }
  /** Put the feet of ground pieces on the real ground. */
  seat(ground, c, R) { if (this.mode === SWARM || this.mode === PANEL) return; for (let i = 0; i < this.n; i++) { const an = this.a[i * 4], r = this.mode === PETAL ? 0.3 : this.a[i * 4 + 1]; this.G.array[i * 3 + 1] = ground(c.x + Math.cos(an) * R * r, c.z + Math.sin(an) * R * r) - 0.05; } this.G.needsUpdate = true; }
  dispose() { const g = this.mesh.geometry; g.dispose(); this.mesh.material.dispose(); }
}
const GEO = new Map(); const keep = (k, f) => { if (!GEO.has(k)) GEO.set(k, f()); return GEO.get(k); };
const flat = (g) => { const q = g.index ? g.toNonIndexed() : g; q.computeVertexNormals(); return q; };
function blade(w, seg, shape, curve = 0, fold = 0) { // a leaf, feather or petal: height 0..1, half width from shape(t)
  const p = [], ix = [], cols = 4; for (let i = 0; i <= seg; i++) { const t = i / seg, h = shape(t) * w; for (let j = 0; j <= cols; j++) { const s = j / cols * 2 - 1; p.push(s * h, t, curve * t * t + fold * Math.abs(s) * h); } } for (let i = 0; i < seg; i++) for (let j = 0; j < cols; j++) { const a = i * (cols + 1) + j, b = a + cols + 1; ix.push(a, a + 1, b, b, a + 1, b + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
function rough(g, k, seed) { const q = mergeVertices((g.deleteAttribute('uv'), g.deleteAttribute('normal'), g)), p = q.attributes.position, r = rng(seed); for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) * (1 + (r() - 0.5) * k), p.getY(i) * (1 + (r() - 0.5) * k * 0.6), p.getZ(i) * (1 + (r() - 0.5) * k)); return flat(q); }
export const SHAPES = {
  chip: () => keep('chip', () => rough(new THREE.TetrahedronGeometry(1, 1), 0.7, 4)), drop: () => keep('drop', () => { const g = new THREE.IcosahedronGeometry(1, 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y > 0) { const k = 1 - y * 0.75; p.setXYZ(i, p.getX(i) * k, y * 1.9, p.getZ(i) * k); } } g.computeVertexNormals(); return g; }),
  ball: () => keep('ball', () => new THREE.IcosahedronGeometry(1, 3)), rock: () => keep('rock', () => rough(new THREE.IcosahedronGeometry(1, 1), 0.45, 9)),
  crystal: () => keep('crystal', () => { const g = new THREE.CylinderGeometry(0.72, 1, 0.78, 6, 1).translate(0, 0.39, 0), t = new THREE.ConeGeometry(0.72, 0.22, 6, 1).translate(0, 0.89, 0); const p = [...g.toNonIndexed().attributes.position.array, ...t.toNonIndexed().attributes.position.array], q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); q.computeVertexNormals(); return q; }),
  slab: () => keep('slab', () => { const g = new THREE.BoxGeometry(2, 1, 1, 3, 6, 2).translate(0, 0.5, 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), k = 1 - y * y * 0.42; p.setXYZ(i, p.getX(i) * k, y + (Math.sin(p.getX(i) * 5.1) * 0.05 + p.getX(i) * 0.06) * y, p.getZ(i) * (0.7 - y * 0.25)); } return rough(g, 0.16, 21); }),
  plate: () => keep('plate', () => { const g = new THREE.CylinderGeometry(1, 0.86, 0.22, 6, 1).rotateX(Math.PI / 2); return flat(g); }), shard: () => keep('shard', () => { const g = new THREE.OctahedronGeometry(1, 0).scale(0.36, 1, 0.24); return flat(g); }),
  leaf: () => keep('leaf', () => blade(0.42, 9, (t) => Math.sin(Math.PI * Math.pow(t, 0.72)) * (1 - 0.12 * t), 0.12, 0.35)), petalBig: () => keep('petalBig', () => blade(0.5, 12, (t) => Math.pow(Math.sin(Math.PI * Math.min(1, t * 0.93 + 0.07)), 0.62) * (0.62 + 0.38 * Math.sin(t * 2.6)))), petal: () => keep('petal', () => blade(0.5, 8, (t) => Math.pow(Math.sin(Math.PI * Math.min(1, 0.06 + t * 0.9)), 0.6) * (0.35 + 0.65 * t), 0.25, 0.3)),
  feather: () => keep('feather', () => blade(0.17, 12, (t) => (t < 0.12 ? 0.12 : Math.pow(Math.sin(Math.PI * Math.min(1, (t - 0.08) * 0.98)), 0.5)), 0.24, 0.5)), bolt: () => keep('bolt', () => { const s = new THREE.Shape([[0.1, 1], [-0.34, -0.06], [0.0, 0.02], [-0.12, -1], [0.36, 0.16], [0.04, 0.12]].map(([x, y]) => new THREE.Vector2(x, y))); return flat(new THREE.ExtrudeGeometry(s, { depth: 0.12, bevelEnabled: false })); }),
  crescent: () => keep('crescent', () => { const s = new THREE.Shape(); s.absarc(0, 0, 1, 0.5, TAU - 0.5, false); s.absarc(0.42, 0, 0.72, TAU - 0.86, 0.86, true); return flat(new THREE.ExtrudeGeometry(s, { depth: 0.1, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.06, bevelSegments: 1, curveSegments: 22 })); }),
  rune: () => keep('rune', () => { const s = new THREE.Shape([[1, 1], [-1, 1], [-1, -1], [1, -1]].map(([x, y]) => new THREE.Vector2(x, y))); s.holes.push(new THREE.Path([[0.66, 0.66], [0.66, -0.66], [-0.66, -0.66], [-0.66, 0.66]].map(([x, y]) => new THREE.Vector2(x, y)))); return flat(new THREE.ExtrudeGeometry(s, { depth: 0.18, bevelEnabled: false }).rotateZ(Math.PI / 4)); }),
  jet: () => keep('jet', () => { const L = [[0.62, 0], [0.3, 0.12], [0.17, 0.36], [0.12, 0.62], [0.17, 0.76], [0.24, 0.86], [0.2, 0.94], [0.001, 1]].map(([x, y]) => new THREE.Vector2(x, y)); const g = new THREE.LatheGeometry(L, 8); g.computeVertexNormals(); return g; }),
  thorn: () => keep('thorn', () => { const g = new THREE.ConeGeometry(1, 1, 7, 8).translate(0, 0.5, 0); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), a = y * 1.4; const x = p.getX(i), z = p.getZ(i); p.setXYZ(i, x * Math.cos(a) - z * Math.sin(a), y, x * Math.sin(a) + z * Math.cos(a)); } g.computeVertexNormals(); return g; }),
};

// ---------------------------------------------------------------------------------------------------------------
// Curtain: a wall of flame, water, wind, mist, smoke, light or silk that turns around the body
// ---------------------------------------------------------------------------------------------------------------
export const FLAME = 0, WATER = 1, WIND = 2, MIST = 3, SHAFTS = 4, SMOKE = 5, BUBBLE = 6, SILK = 7, CROWN = 8, PILLAR = 9;
const CURTAIN_V = HEAD + /* glsl */`
uniform int uMode; uniform float uR,uH,uGrow,uOpen,uSpinT,uGround,uWob2; varying vec2 vQ; varying vec3 vN,vW;
vec3 S(vec2 q){ float a=q.x*6.2831853,v=q.y,r=uR,y=v*uH*uGrow;
  if(uMode==0){ r*=.84+.34*v*v+(.05+.13*v)*sin(a*2.+uSpinT*2.+v*5.)+.05*sin(a*5.-uSpinT*3.+v*9.); }
  else if(uMode==1||uMode==6){ float vv=v*max(uGrow,.02); float ph=vv*3.14159; r*=sin(ph)*(1.+uWob2*(sin(a*3.+uTime*4.)*.04+sin(ph*4.-uTime*5.)*.04)); y=uH*(.5-.5*cos(ph))*(1.+uWob2*.03*sin(uTime*6.)); }
  else if(uMode==2){ r*=(.42+.85*pow(v,1.3))*(1.+.05*sin(a*2.+v*6.-uSpinT*2.)); }
  else if(uMode==3||uMode==5){ r*=.75+.55*v; }
  else if(uMode==7){ r*=.8+.3*sin(v*3.14159)+.07*sin(a*4.+uTime*3.); }
  else if(uMode==8){ float tip=pow(.5+.5*cos(a*15.+sin(a*4.)*1.2),3.); y*=mix(1.,.45+.55*tip,v*v)*(.84+.16*sin(a*4.+2.)); r*=1.+.42*v*v*(.6+.4*tip)+.03*sin(a*7.); }
  else if(uMode==9){ r*=mix(1.5,1.,smoothstep(0.,.07,v))*(1.+.04*sin(a*3.+v*20.-uTime*5.)); }
  if(uMode<8){ r*=1.+uOpen*1.6; y*=1.-uOpen*.55; } return vec3(uCenter.x+cos(a)*r,uGround+y,uCenter.z+sin(a)*r); }
void main(){ vQ=uv; vec3 p=S(uv),px=S(uv+vec2(.008,0.)),py=S(uv+vec2(0.,.02)); vN=normalize(cross(py-p,px-p)+1e-5); vW=p; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const CURTAIN_F = HEAD + NOISE + twelve(/* glsl */`
uniform int uMode; uniform float uA,uSpinT,uGrow,uOpen,uDense; varying vec2 vQ; varying vec3 vN,vW;
void main(){
  float a=vQ.x*6.2831853,v=vQ.y; vec3 E=normalize(cameraPosition-vW); vec3 N=normalize(vN); float nd=abs(dot(N,E)); bool front=dot(vec2(vW.x-uCenter.x,vW.z-uCenter.z),E.xz)>0.; float win=front?mix(.12,1.,pow(1.-nd,1.1)):1.; vec3 c=vec3(0.); float al=0.; float D=distance(cameraPosition,uCenter),lens=smoothstep(.22*D,.55*D,distance(cameraPosition,vW)); // what blows past the lens thins out
  float b=a+uSpinT; vec2 cs=vec2(cos(b+v*1.6),sin(b+v*1.6));
  if(uMode==0){ vec2 cw=vec2(cos(b+v*2.6),sin(b+v*2.6)); float n=fb(vec3(cw*2.4,v*2.2-uTime*2.5)), n2=vn(vec3(cw*5.5,v*5.-uTime*4.4)); float arm=.5+.5*sin(b*2.+v*5.2); float k=n*1.35+n2*.25-.52+arm*.55-v*(1.05-arm*.35)*(1.+uOpen)-pow(1.-nd,5.)*.35; float t=smoothstep(.0,.045,k); c=mix(uC1*vec3(.30,.05,.06),uC1*vec3(.9,.5,.4),smoothstep(.02,.15,k)); c=mix(c,mix(uC1,uC2,.35)*.95,smoothstep(.2,.42,k)); c=mix(c,uC2*1.1+uHot*.12,smoothstep(.55,.95,k)); al=t*.96*smoothstep(-.01,.05,v+n*.14-.045); win=(front?.04:.1)+(front?.96:.9)*pow(1.-nd,1.3); }
  else if(uMode==1){ float n1=vn(vec3(cs*3.2,v*5.+uTime*1.4)),n2=vn(vec3(cs.yx*3.6,v*4.-uTime*1.7)); float ca=pow(1.-abs(n1-n2),9.); float f=pow(1.-nd,2.); c=mix(uDeep*1.3,uC1*.9,.35+.65*f)+uC2*(ca*.55+f*.75); float top=smoothstep(.09,.0,1.-v)*step(uGrow,.985); float foam=smoothstep(.5,.75,fb(vec3(cs*5.,v*9.))+top*.8+smoothstep(.12,.0,v)*.3); c=mix(c,uHot,foam*.85*(top+.12)); al=.42+f*.4+ca*.25+top*.4; win=front?mix(.3,1.,f):1.; }
  else if(uMode==2){ float s=vn(vec3(cs*3.5,v*13.)); float q=vn(vec3(cs*1.6,v*6.+3.)); float k=smoothstep(.56,.82,s)*smoothstep(.25,.6,q); c=mix(uC1,uHot,.2+.3*s)*.85; al=k*.5*smoothstep(0.,.12,v)*smoothstep(1.,.7,v); }
  else if(uMode==3){ float n=fb(vec3(cs*1.7,v*1.6-uTime*.35)); float k=smoothstep(.32,.8,n+.25-v*.75); c=mix(uC1,uC2,v+n*.35)*(.55+.4*n); al=k*.55*uDense; }
  else if(uMode==4){ float s=vn(vec3(cs*7.,1.)),s2=vn(vec3(cs*17.,5.)); float k=smoothstep(.45,.9,s*.7+s2*.35); c=mix(uC1,mix(uC2,uHot,.3),k)*.95; al=k*pow(1.-v,1.25)*smoothstep(0.,.14,v)*.62*smoothstep(uGrow+.05,uGrow-.25,v); c*=1.; }
  else if(uMode==5){ float n=fb(vec3(cs*2.,v*2.2-uTime*.8)); float k=smoothstep(.36,.62,n+.3-v*.78); c=mix(vec3(.008,.006,.022),uC1*.5,smoothstep(.62,.38,n+.12-v*.5)*.8); c+=uC2*.25*smoothstep(.05,.0,abs(n+.3-v*.78-.4)); al=k*.9; win=front?mix(.12,1.,pow(1.-nd,.8)):1.; }
  else if(uMode==6){ float f=pow(1.-nd,2.4); vec3 ir=mix(uC1,uC2,.5+.5*sin(v*7.+a*2.+uTime*1.6+nd*4.)); float sw=smoothstep(.55,.75,vn(vec3(cs*1.8,v*3.-uTime*.6))); c=ir*(f*1.5+.1+sw*.24)+uHot*pow(max(dot(reflect(-normalize(vec3(.4,.8,.45)),N),E),0.),40.)*1.4; al=f*.6+.1+sw*.14; win=1.; }
  else if(uMode==8){ float tip=pow(.5+.5*cos(a*15.+sin(a*4.)*1.2),3.); float n1=vn(vec3(cos(a)*7.,sin(a)*7.,v*2.-uTime*2.)); float f=pow(1.-nd,1.6); float rim=smoothstep(.8,.97,v); float hole=smoothstep(.0,.12,1.-uOpen*1.25-n1*.35+.35*rim+.12); c=mix(uDeep*1.4,uC1,.35+.5*f+.25*n1)+uC2*(f*.55+rim*.45); c=mix(c,uHot,rim*tip*.55); al=(.2+.4*f+.4*rim)*hole*smoothstep(0.,.25,v); win=front?.45:1.; }
  else if(uMode==9){ float s=vn(vec3(cos(b+v*9.)*3.,sin(b+v*9.)*3.,v*16.-uTime*3.6)),s2=vn(vec3(cos(b-v*5.)*7.,sin(b-v*5.)*7.,v*9.-uTime*6.)); float k=smoothstep(.38,.8,s*.65+s2*.45); float f=pow(1.-nd,1.5); c=mix(uC1,uC2,k*.6+f*.3)*(.35+k*.75+f*.5); al=(.12+.42*k+.34*f)*smoothstep(uGrow+.02,uGrow-.1,v)*smoothstep(1.,.35,v)*smoothstep(0.,.02,v); win=(front?.1+.35*f:1.)*smoothstep(0.,.42,nd); if(all_>.5){ c=k1*(.25+k*.6); al*=.42; } }
  else { float bnd=.5+.5*sin(a*3.+v*9.-uTime*2.4+uSpinT); float k=smoothstep(.62,.9,bnd); c=mix(uC1,uC2,v)*1.1+uHot*smoothstep(.93,1.,bnd)*.6; al=k*.6*smoothstep(0.,.2,v)*smoothstep(1.,.75,v); }
  if(uMode!=1&&uMode!=6&&uMode<8) al*=smoothstep(0.,.2,nd); al*=uA*win*lens; if(al<.004) discard; float solid=uMode==5||uMode==1||uMode==8?1.:uMode==4?.15:uMode==0?.95:.55; gl_FragColor=vec4(c*al,al*solid);
${OUT}
}`, 'vQ.x+vQ.y*.1+uTime*.03');
export class Curtain {
  constructor(u, mode) {
    const g = mode === CROWN ? keep('crown', () => new THREE.PlaneGeometry(1, 1, 208, 12)) : keep('curtain', () => new THREE.PlaneGeometry(1, 1, 72, 20)); this.u = { uMode: { value: mode }, uR: { value: 1 }, uH: { value: 3 }, uGrow: { value: 0 }, uOpen: { value: 0 }, uSpinT: { value: 0 }, uGround: { value: 0 }, uA: { value: 1 }, uWob2: { value: 1 }, uDense: { value: 1 } };
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: CURTAIN_V, fragmentShader: CURTAIN_F, uniforms: share(u, this.u), side: THREE.DoubleSide, ...over })); this.mesh.material.forceSinglePass = true; this.mesh.frustumCulled = false; this.mesh.renderOrder = 7; this.mesh.visible = false;
  }
  set(grow, a = 1) { this.u.uGrow.value = grow; this.u.uA.value = a; this.mesh.visible = grow > 0.001 && a > 0.004; }
  dispose() { this.mesh.material.dispose(); }
}

// ---------------------------------------------------------------------------------------------------------------
// Discs: magic circles, suns, eclipses, clouds, wings of light. Free in space.
// ---------------------------------------------------------------------------------------------------------------
export const RUNE = 0, SUN = 1, ECLIPSE = 2, CLOUD = 3, WINGS = 4, GATE = 5, FLASHRING = 6, STRIKE = 7, WHEEL = 8, HALO = 9;
const DISC_F = HEAD + NOISE + twelve(/* glsl */`
uniform int uMode; uniform float uA,uK,uM,uSeed; varying vec2 vQ;
float ln(float d,float w){ float a=fwidth(d)*1.2; return smoothstep(w+a,w-a*.2,abs(d)); }
// one point of a halo, drawn the way the class would: x across -1..1, y 0..1 from the hoop outwards; gives the distance to its edge
float point_(float x,float y){ float w=0.; if(uCls==0){ x+=sin(y*4.2)*.32*y; w=pow(1.-y,.75)*.82; } else if(uCls==1) w=sqrt(max(1.-y*y*2.2,0.))*.9; else if(uCls==2) w=(1.-y)*.5; else if(uCls==3) w=y<.52?.74-.2*y:-.2; else if(uCls==4) w=sin(3.1416*pow(y,.62))*.62; else if(uCls==5) w=(.5-abs(y-.5))*.95; else if(uCls==6) w=y<.12?.13:pow(max(sin(3.1416*min(1.,y*.97)),0.),.45)*.42; else if(uCls==7){ x+=(abs(fract(y*1.6+.2)-.5)-.25)*1.5; w=(1.-y)*.34+.03; } else if(uCls==8) w=pow(max(sin(3.1416*min(1.,y*1.05+.05)),0.),.6)*.8; else if(uCls==9){ float q=(y-.66)/.3; w=max(sqrt(max(1.-q*q,0.))*.55,y<.45?.09:-.1); } else if(uCls==10){ x+=y*y*.7-.1; w=(1.-y)*.55; } else w=(1.-y)*.36; return abs(x)-w; }
void main(){
  vec2 p=vQ; float r=length(p),a=atan(p.y,p.x); vec3 c=vec3(0.); float al=0.;
  if(r>1.&&uMode!=4) discard;
  if(uMode==0){ float t=uTime*(.5+uSeed*.3); float g=smoothstep(uK*1.15,uK*1.15-.12,r); float l=ln(r-.96,.012)+ln(r-.88,.005)+ln(r-.56,.008)+ln(r-.22,.006); float an=a+t; float seg=floor(an/6.2831853*24.); float cell=fract(an/6.2831853*24.); float gl=(r>.62&&r<.83)?sign_(vec2(cell,(r-.63)/.19),seg+uSeed*31.+2.):0.; vec2 s=rot(p,-t*.7); float sa=atan(s.y,s.x),sr=length(s); float tri=ln((sr-.36-.13*cos(sa*7.))*.75,.006)+ln((sr-.36+.13*cos(sa*7.))*.75,.004); float sp=ln(fract(an/6.2831853*12.)-.5,.03)*step(.88,r)*step(r,.96); l+=tri*step(r,.56)+sp; c=mix(uC1,uC2,smoothstep(.3,.95,r))*(l*1.15+gl*.75)+uC1*.13*smoothstep(1.,.2,r); al=(l*.8+gl*.6+.14)*g; c*=g; c+=uHot*smoothstep(.05,.0,abs(r-uK*1.1))*step(uK,.98)*.8; }
  else if(uMode==1){ float ray=vn(vec3(cos(a)*5.,sin(a)*5.,uTime*.35))*.6+vn(vec3(cos(a)*13.,sin(a)*13.,-uTime*.3))*.4; float core=smoothstep(.36,.345,r); float rim=smoothstep(.045,.0,abs(r-.35)); float cor=pow(max(1.-r,0.),2.2)*smoothstep(.3,.95,ray+.34); c=mix(uC1*.95,uC2*1.15,smoothstep(.34,.0,r))*core*.82+uHot*rim*.8+mix(uC1,uC2,.4)*cor*1.15*(1.-core); al=core*.9+cor*.5+rim*.4; float lines=ln(r-.62,.003)+ln(r-.74,.006); c+=uC2*lines*.5; float g=smoothstep(0.,1.,uK); c*=g; al*=g; }
  else if(uMode==2){ float disc=smoothstep(.44,.43,r); float th=vn(vec3(cos(a)*3.,sin(a)*3.,uTime*.3)); float cor=pow(max(1.-(r-.42)/.58,0.),4.)*(.65+.6*th); float thin=smoothstep(.02,.0,abs(r-.437)); vec2 dq=p-vec2(.31,.31); float dia=exp(-dot(dq,dq)*160.)*uK; c=vec3(.004,.003,.014)*disc+(uC1*cor*.9+uC2*pow(cor,2.)*.8)*(1.-disc)+uHot*(thin*1.1+dia*1.6); al=disc+cor*.6*(1.-disc)+thin*.6; float g=smoothstep(0.,.25,uK); c*=g; al*=g; }
  else if(uMode==3){ float n=fb(vec3(rot(p,uTime*.5/(r+.3))*3.2,uTime*.25)); float k=smoothstep(.42,.72,n+.34-abs(r-.62)*1.5); c=mix(uDeep*1.5,mix(uC1,uHot,.35)*.8,smoothstep(.3,.8,n)); al=k*.7*uK*smoothstep(1.,.55,r); c*=al*1.25; }
  else if(uMode==4){ vec2 q=vec2(abs(p.x),p.y); float fl=1.; vec2 u=rot(q-vec2(.04,.06),-.62); float r1=length(u*vec2(1.,1.75)-vec2(.44,0.)); vec2 l=rot(q-vec2(.04,-.02),.7); float r2=length(l*vec2(1.25,1.9)-vec2(.36,0.)); float d1=r1-.43,d2=r2-.32; float d=min(d1,d2); float ww=smoothstep(.02,-.01,d); float an=atan(u.y,u.x),an2=atan(l.y,l.x); float vein=d1<d2?smoothstep(.1,.0,abs(fract(an*3.6+.5)-.5)):smoothstep(.1,.0,abs(fract(an2*3.2+.5)-.5)); float edge=smoothstep(.05,.0,abs(d)); float eye=smoothstep(.07,.05,abs(length(u-vec2(.56,.02))-.07)); c=mix(uC1,uC2,smoothstep(-.35,.0,d))*(.5+.5*vein)*ww+uHot*edge*.95+uC2*eye*ww*.6; al=ww*.5+edge*.5; float g=smoothstep(0.,1.,uK*1.4-length(p)*.4); c*=g; al*=g; }
  else if(uMode==5){ float n=vn(vec3(cos(a)*4.,sin(a)*4.,uTime*1.4)); float rim=smoothstep(.09,.0,abs(r-.9+n*.05)); float in_=smoothstep(.92,.86,r); float sw=smoothstep(.45,.8,vn(vec3(rot(p,2.4*(1.-r)+uTime*1.5)*5.,uTime*.4))); c=(uDeep*.8+uC1*sw*.55*r)*in_+mix(uC1,uHot,.55)*rim*1.6+uC2*smoothstep(.02,.0,abs(r-.7))*.5*in_; al=in_*.88+rim*.7; al*=uK; c*=uK; }
  else if(uMode==6){ float d=abs(r-uK*.96); float w=.10*(1.-uK)+.012; float k=smoothstep(w,0.,d); float back=smoothstep(uK,uK*.55,r)*0.; c=mix(uC1,uHot,k*k)*k*1.3; al=k*.7; float f=1.-uK; c*=f; al*=f; }
  else if(uMode==8){ // the wheel: twelve gates light up one after another, send threads to the middle, and run together into one ring (uM)
    float q=fract(.25-a/6.2831853),x=q*12.,id=mod(floor(x+.5),12.),da=(x-floor(x+.5))/12.*6.2831853; float R0=mix(.78,.7,uM); float lit=smoothstep(id/12.,id/12.+.05,uK*1.05),far=1.-uM; wheel((id+.1)/12.);
    vec2 z=vec2(cos(da),sin(da))*r-vec2(R0,0.); float d=length(z),gr=.098; float hoop=ln(d-gr,.007)+ln(d-gr*.74,.0035),orb=smoothstep(gr*.62,gr*.12,d),glow=exp(-d*d*95.); c=(mix(k1,k2,.3)*(hoop*1.1+orb*.95)+uHot*orb*orb*.35+k1*glow*.4)*lit*far+vec3(.8,.56,.26)*hoop*.22*(1.-lit)*far; al=((hoop+orb)*.9+glow*.25)*(lit*.8+.2)*far;
    float th=abs(da)*r; float run=.35+.65*pow(.5+.5*sin(r*22.+uTime*13.+id*2.),3.); float thr=smoothstep(.02,.0,th)*step(r,R0-gr)*smoothstep(.02,.3,r)*lit*far; c+=mix(k1,k2,.4)*thr*run*1.1; al+=thr*.4;
    float dr=step(q,uK*1.04); float band=(ln(r-.95,.006)+ln(r-.915,.003)+ln(r-.61,.004))*dr*(1.-uM*.6); c+=vec3(1.,.74,.38)*band*.9; al+=band*.6; float tick=smoothstep(.16,.07,abs(fract(q*60.)-.5))*step(.915,r)*step(r,.95)*dr; c+=vec3(1.,.74,.38)*tick*.5;
    wheel(q); float m=(r-R0)/.075; float ring=exp(-m*m)*uM,core=exp(-m*m*9.)*uM; c+=k1*ring*.95+uHot*core*.95+k2*exp(-m*m*.28)*uM*.22; al+=ring*.7; }
  else if(uMode==9){ // halo: a hoop with the points of its class; lit points count the time that is left
    float n=max(3.,uSeed),q=fract(.25-a/6.2831853),x=q*n; float big=mod(floor(x),2.); float y=(r-.6)/mix(.24,.385,big); float px=(fract(x)-.5)*2.*mix(1.,1.18,clamp(y,0.,1.)); float d=point_(px*mix(1.3,1.,big),clamp(y,0.,1.)); float aa=length(fwidth(p))*n/(3.1416*max(r,.2))+.02; float in_=smoothstep(aa,-aa*.3,d)*step(.0,y)*step(y,1.); float edge=smoothstep(aa*1.4+.09,.0,abs(d))*step(.0,y)*step(y,1.)*in_; float lit=smoothstep(uK+.02,uK-.02,(floor(x)+.5)/n);
    float hoop=ln(r-.585,.011)+ln(r-.545,.004)+ln(r-.47,.003),gem=smoothstep(.02,.008,length(vec2((fract(x)-.5)/n*6.2831853*.515,r-.515))); vec3 on=mix(uC1,uC2,.25+.55*clamp(y,0.,1.)); c=on*in_*(.12+.62*lit)+mix(uC2,uHot,.4)*edge*(.18+.95*lit)+mix(uC1,uC2,.6)*hoop*1.05+uC2*gem*(.3+lit); float gl=exp(-pow((r-.58)/.1,2.)); c+=uC1*gl*.22; al=in_*(.28+.4*lit)+edge*.3+hoop*.75+gl*.1; }
  else { float k=pow(max(1.-r,0.),3.); c=mix(uC1,uHot,k)*k*1.6; al=k*.4; c*=uK; al*=uK; }
  c*=uA; al*=uA; if(al<.004&&dot(c,c)<1e-5) discard; gl_FragColor=vec4(c,al);
${OUT}
}`, '.25-atan(vQ.y,vQ.x)/6.2831853');
export class Disc {
  constructor(u, mode, seed = 0) {
    this.u = { uMode: { value: mode }, uA: { value: 1 }, uK: { value: 0 }, uM: { value: 0 }, uSeed: { value: seed } };
    this.mesh = new THREE.Mesh(keep('disc', () => new THREE.PlaneGeometry(2, 2)), new THREE.ShaderMaterial({ vertexShader: `varying vec2 vQ; void main(){ vQ=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: DISC_F, uniforms: share(u, this.u), side: THREE.DoubleSide, ...over })); this.mesh.material.forceSinglePass = true; this.mesh.frustumCulled = false; this.mesh.renderOrder = 5; this.mesh.visible = false;
  }
  set(k, a = 1) { this.u.uK.value = k; this.u.uA.value = a; this.mesh.visible = a > 0.004 && k > 0.001; }
  dispose() { this.mesh.material.dispose(); }
}

// ---------------------------------------------------------------------------------------------------------------
// Flooded ground: the element runs out over the earth in rings
// ---------------------------------------------------------------------------------------------------------------
const FLOOD_F = HEAD + NOISE + twelve(/* glsl */`
uniform float uK,uShock,uA,uGlow2,uDim,uReach,uAll; uniform vec3 uNight; varying vec2 vQ;
float ln(float d,float w){ float a=fwidth(d)*1.3; return smoothstep(w+a,w-a*.2,abs(d)); }
void main(){
  vec2 p=vQ; float r=length(p),a=atan(p.y,p.x),t=uTime; if(r>1.24){ gl_FragColor=vec4(uNight*uDim*.35,uDim*(uReach>1.?1.:0.)); if(uReach<=1.) discard; return; } vec3 g=vec3(0.); float cov=0.; float n=vn(vec3(p*2.2,3.)); float front=uK*(1.+.0)+(n-.5)*.05; if(uCls==2) front=uK+(cel(vec3(p*6.,1.)).z-.5)*.12; if(uCls==7) front=uK+(h11(floor(a*9.))-.5)*.16; if(uAll>.5) front=uK; float inside=smoothstep(front,front-.03,r);
  float rings=0.; for(int i=0;i<3;i++){ float q=fract(t*.55+float(i)/3.); rings+=smoothstep(.05,.0,abs(r-q))*(1.-q)*smoothstep(0.,.1,q); }
  if(uCls==0){ vec3 c=cel(vec3(p*7.5,t*.12)); float cr=smoothstep(.13,.02,c.y-c.x); float heat=fb(vec3(p*3.,-t*.5)); g=mix(uC1,uC2,heat)*cr*(1.5-r)*1.25+uC1*rings*.8; cov=.82; }
  else if(uCls==1){ float w1=vn(vec3(p*7.,t*.9)),w2=vn(vec3(p*7.+4.,-t*.8)); float ca=pow(1.-abs(w1-w2),10.); float rip=.5+.5*sin(r*42.-t*8.); g=uDeep*.6+uC1*(.25+.25*rip*(1.-r))+uC2*ca*.6+uC2*rings*.7; cov=.86; }
  else if(uCls==2){ float br=abs(fract(a/6.2831853*12.)-.5)*2.; float fe=smoothstep(.06/(r+.12),.0,abs(br-.0)*r)+smoothstep(.16,.02,abs(fract(r*13.-br*2.2)-.5))*smoothstep(.55,.1,br)*.6; vec3 c=cel(vec3(p*9.,2.)); g=mix(uC1*.42,uC2*.62,c.z*.7)+uC2*fe*.55+uHot*smoothstep(.05,.0,c.y-c.x)*.3+uC2*rings*.4; cov=.88; }
  else if(uCls==3){ vec3 c=cel(vec3(p*5.2,4.)); float cr=smoothstep(.09,.015,c.y-c.x); g=mix(vec3(.1,.06,.035),vec3(.24,.15,.085),c.z)+uC2*cr*(1.15-r)*(.55+rings)*1.1; cov=.9; }
  else if(uCls==4){ float an=a+r*3.2; float vi=ln(fract(an/6.2831853*7.)-.5,.035*(1.2-r)); float lf=smoothstep(.2,.1,length(vec2(fract(an/6.2831853*7.+.5)-.5,(fract(r*8.)-.5)*.5))); vec3 c=cel(vec3(p*13.,1.)); g=mix(uDeep*.8,uC1*.55,c.z*.8)+uC2*vi*.75+uC1*lf*.55+uC2*rings*.5; cov=.82; }
  else if(uCls==5){ float an=a+t*.35; float l=ln(r-.94,.008)+ln(r-.88,.004)+ln(r-.6,.006)+ln(r-.26,.005); vec2 s=rot(p,t*.25); float sa=atan(s.y,s.x),sr=length(s); l+=(ln((sr-.43-.14*cos(sa*7.))*.7,.006)+ln((sr-.43+.14*cos(sa*7.))*.7,.0045))*step(.27,r)*step(r,.59); /* the same seven petals as in the standing circle */ float seg=fract(an/6.2831853*30.); float gl=(r>.65&&r<.84)?sign_(vec2(seg,(r-.66)/.17),floor(an/6.2831853*30.)+4.):0.; g=uDeep*.45+mix(uC1,uC2,r)*(l*1.1+gl*.95)+uC1*rings*.6; cov=.84; }
  else if(uCls==6){ float sp=vn(vec3(rot(p,2.6*log(r+.12)+t*1.4)*5.,1.)); float k=smoothstep(.5,.75,sp); g=uC1*.22+mix(uC1,uHot,.6)*k*.75*(1.1-r)+uHot*rings*.45; cov=.6; }
  else if(uCls==7){ vec2 q=p*9.; vec2 i=floor(q),f=fract(q)-.5; float h=h13(vec3(i,2.)); if(h>.5) f.x=-f.x; float d=abs(abs(f.x+f.y)-.5); float tr=smoothstep(.09,.03,d); float pu=smoothstep(.25,.0,abs(fract(r*1.6-t*1.8+h*.3)-.5)); g=uDeep*.35+uC2*tr*(.3+pu*1.2)+uC1*rings*1.1; cov=.8; }
  else if(uCls==8){ float pn=abs(cos(a*4.+t*.3)),pm=abs(cos(a*6.-t*.2+.5)); float fl=ln(r-.42-.34*pn,.008)+ln(r-.2-.2*pm,.007)+ln(r-.94,.008)+ln(r-.12,.006); float fill=smoothstep(.0,.3,.42+.34*pn-r); vec3 c=cel(vec3(p*11.,t*.2)); g=mix(uDeep*.55,uC1*.55,fill*.8)+uC2*fl*.95+uHot*smoothstep(.12,.02,c.x)*.7+uC1*rings*.7; cov=.72; }
  else if(uCls==9){ vec3 c=cel(vec3(p*6.,t*.35)); float bub=smoothstep(.34,.3,c.x)-smoothstep(.29,.2,c.x)*.7; g=mix(uDeep*.8,uC2*.35,vn(vec3(p*3.,t*.4)))+uC1*(bub*.7+rings*.8)+uC1*.35*smoothstep(.6,.75,vn(vec3(p*4.+9.,-t*.5))); cov=.9; }
  else if(uCls==10){ float st=step(.985,h13(vec3(floor(p*46.),7.)))*(.5+.5*sin(t*4.+p.x*90.)); float rim=smoothstep(.035,.0,abs(r-front+.02)); float sw=smoothstep(.5,.8,vn(vec3(rot(p,2.4*(1.-r)+t*.6)*4.,2.))); g=vec3(.004,.003,.016)+uC1*sw*.14+uC2*st*.9+uC2*rim*.9+uC1*rings*.45; cov=.97; }
  else { float ry=smoothstep(.55,1.,cos(a*24.))*smoothstep(.2,.35,r)*smoothstep(.62,.5,r)+smoothstep(.6,1.,cos(a*12.+3.14159))*smoothstep(.66,.72,r)*smoothstep(.92,.86,r); float l=ln(r-.18,.008)+ln(r-.64,.007)+ln(r-.94,.01); g=uC1*.32*(1.2-r)+uC2*(ry*.6+l*.85)+uHot*rings*.55; cov=.6; }
  if(uAll>.5){ float x=fract(a/6.2831853+r*.14+t*.03)*12.; float e=min(fract(x),1.-fract(x))*r*.5; float ga=smoothstep(.02,.004,e)*smoothstep(.1,.2,r)+ln(r-.94,.008)+ln(r-.5,.005)+ln(r-.17,.007); g=g*.85*smoothstep(.0,.03,e)+vec3(1.,.72,.34)*ga*1.05; g=mix(g,vec3(.02,.016,.05)+vec3(1.,.8,.5)*smoothstep(.17,.0,r)*.35,smoothstep(.18,.165,r)); cov=.93; }
  float ed=smoothstep(.05,.0,abs(r-front))*step(uK,.995); g+=mix(uC1,uHot,.5)*ed*1.3; float sh=smoothstep(.16*(1.2-uShock),.0,abs(r-uShock*1.05))*(1.-uShock)*step(.001,uShock); sh*=smoothstep(0.,.3,r+.06); g=g*uGlow2+mix(uC1,uC2,.35+.4*sh)*sh*1.25; cov=max(cov*inside,sh*.6); float soft=smoothstep(1.,.86,r);
  vec3 c=g*(inside+sh+ed)*soft*uA; float al=cov*soft*uA; float dm=uDim*(uReach>1.?1.:soft); c+=uNight*dm*.35*(1.-al); al=al+(1.-al)*dm; if(al<.004&&dot(c,c)<1e-5) discard; gl_FragColor=vec4(c,al);
${OUT}
}`, 'atan(vQ.y,vQ.x)/6.2831853+length(vQ)*.14+uTime*.03');
export class Flood {
  constructor(u, rings = 18, seg = 56, reach = 1) {
    const g = new THREE.BufferGeometry(), n = 1 + rings * (seg + 1), p = new Float32Array(n * 3), q = new Float32Array(n * 2), ix = []; this.rings = rings; this.seg = seg; let k = 1; for (let i = 1; i <= rings; i++) for (let j = 0; j <= seg; j++, k++) { const k0 = i / rings, r = reach > 1 ? (k0 < 0.68 ? Math.pow(k0 / 0.68, 1.1) : 1 + (reach - 1) * Math.pow((k0 - 0.68) / 0.32, 1.6)) : Math.pow(k0, 1.15), a = j / seg * TAU; q[k * 2] = Math.cos(a) * r; q[k * 2 + 1] = Math.sin(a) * r; }
    for (let j = 0; j < seg; j++) ix.push(0, 2 + j, 1 + j); for (let i = 1; i < rings; i++) for (let j = 0; j < seg; j++) { const a = 1 + (i - 1) * (seg + 1) + j, b = a + seg + 1; ix.push(a, a + 1, b, b, a + 1, b + 1); }
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aQ', new THREE.BufferAttribute(q, 2)); g.setIndex(ix); this.p = p; this.q = q;
    this.u = { uK: { value: 0 }, uShock: { value: 0 }, uA: { value: 1 }, uGlow2: { value: 1 }, uDim: { value: 0 }, uReach: { value: reach }, uAll: { value: 0 } };
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: `attribute vec2 aQ; varying vec2 vQ; void main(){ vQ=aQ; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: FLOOD_F, uniforms: share(u, this.u), ...over, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -8 })); this.mesh.frustumCulled = false; this.mesh.renderOrder = 2; this.mesh.visible = false;
  }
  /** Lay it over the ground around c with radius R. */
  lay(ground, c, R) { this.R = R; this.u.uAll.value = this.mesh.material.uniforms.uCls.value === 12 ? 1 : 0; const p = this.p, q = this.q; for (let i = 0; i < q.length / 2; i++) { const x = c.x + q[i * 2] * R, z = c.z + q[i * 2 + 1] * R; p[i * 3] = x; p[i * 3 + 2] = z; p[i * 3 + 1] = ground(x, z) + 0.035; } this.mesh.geometry.attributes.position.needsUpdate = true; }
  /** On the sea the picture rides on the waves: 9 x 9 heights of the water every frame, the points between them are mixed. sea(x, z) is the water level, y0 the height of the stage. */
  ride(sea, c, y0) {
    const p = this.p, q = this.q, H = (this.H ||= new Float32Array(81)), R = this.R; for (let j = 0; j < 9; j++) for (let i = 0; i < 9; i++) { const y = sea(c.x + (i / 4 - 1) * R, c.z + (j / 4 - 1) * R); H[j * 9 + i] = y > y0 - 1.5 && y < y0 + 1.5 ? y : y0; }
    for (let i = 0; i < q.length / 2; i++) { const a = q[i * 2], b = q[i * 2 + 1]; if (p[i * 3 + 1] > y0 + 0.75) continue; /* a beach stays as it is */ const u = Math.max(0, Math.min(7.999, a * 4 + 4)), v = Math.max(0, Math.min(7.999, b * 4 + 4)), i0 = u | 0, j0 = v | 0, x = u - i0, z = v - j0, k = j0 * 9 + i0, far = Math.max(0, Math.abs(a) + Math.abs(b) - 1.4); p[i * 3 + 1] = (H[k] * (1 - x) + H[k + 1] * x) * (1 - z) + (H[k + 9] * (1 - x) + H[k + 10] * x) * z + 0.07 + Math.min(0.2, far * 0.2); } this.mesh.geometry.attributes.position.needsUpdate = true;
  }
  dispose() { this.mesh.geometry.dispose(); this.mesh.material.dispose(); }
}

/** Dims the world behind the stage and puts a soft glow behind the body, so its outline is always clear. */
export class Backdrop {
  constructor(u) {
    this.u = { uDim: { value: 0 }, uHalo: { value: 0 }, uFocus: { value: new THREE.Vector3() }, uSpread2: { value: 1 } };
    this.mesh = new THREE.Mesh(keep('dome', () => new THREE.SphereGeometry(1, 40, 24)), new THREE.ShaderMaterial({ side: THREE.BackSide, ...over, depthTest: true, vertexShader: `varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`, uniforms: share(u, this.u),
      fragmentShader: HEAD + NOISE + /* glsl */`uniform vec3 uNight,uFocus; uniform float uDim,uHalo,uSpread2; varying vec3 vW; void main(){ vec3 d=normalize(vW-cameraPosition),f=normalize(uFocus-cameraPosition); float a=acos(clamp(dot(d,f),-1.,1.)); float h=exp(-a*a*7./uSpread2); float up=clamp(d.y*1.4+.25,0.,1.); vec3 c=mix(uNight*1.25,uNight*.55,up); float st=vn(vec3(atan(d.x,d.z)*3.,d.y*5.-uTime*.25,uTime*.1)); c+=uC1*(.05+.10*st)*h; c=c*uDim+uC1*h*h*uHalo*.15+uC2*pow(h,7.)*uHalo*.05; float n=h13(vec3(gl_FragCoord.xy,1.)); gl_FragColor=vec4(c+(n-.5)*.004,uDim);
      ${OUT}
      }` })); this.mesh.frustumCulled = false; this.mesh.renderOrder = -5; this.mesh.visible = false;
  }
  set(dim, halo = dim) { this.u.uDim.value = dim; this.u.uHalo.value = halo; this.mesh.visible = dim > 0.003 || halo > 0.003; }
  dispose() { this.mesh.material.dispose(); }
}

// ---------------------------------------------------------------------------------------------------------------
// Ribbons: ring trails, lightning, vines, silk
// ---------------------------------------------------------------------------------------------------------------
export const TRAIL = 0, BOLT = 1, VINE = 2, SASH = 3;
export class Ribbons {
  constructor(u, count, pts, mode) {
    this.count = count; this.pts = pts; const n = count * pts, g = new THREE.BufferGeometry(), v = n * 2; this.P = new Float32Array(v * 3); this.N = new Float32Array(v * 3); this.I = new Float32Array(v * 3); const ix = [];
    for (let c = 0; c < count; c++) for (let i = 0; i < pts; i++) { const a = (c * pts + i) * 2; for (let s = 0; s < 2; s++) { this.I[(a + s) * 3] = s * 2 - 1; this.I[(a + s) * 3 + 1] = i / (pts - 1); this.I[(a + s) * 3 + 2] = 1; } if (i < pts - 1) ix.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    g.setAttribute('position', new THREE.BufferAttribute(this.P, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('aN', new THREE.BufferAttribute(this.N, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('aI', new THREE.BufferAttribute(this.I, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('aC', new THREE.BufferAttribute(new Float32Array(v).map((_, i) => Math.floor(i / 2 / pts)), 1)); g.setIndex(ix);
    this.u = { uMode: { value: mode }, uW: { value: 0.05 }, uA: { value: 1 }, uHead: { value: 1 }, uTail: { value: 0 } };
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, ...over, uniforms: share(u, this.u), vertexShader: HEAD + /* glsl */`attribute vec3 aN,aI; attribute float aC; uniform float uW; uniform int uMode; varying vec3 vI; varying float vK; void main(){ vK=aC; vec4 a=viewMatrix*vec4(position,1.),b=viewMatrix*vec4(aN,1.); vec2 d=b.xy/max(-b.z,.05)-a.xy/max(-a.z,.05); float l=length(d); d=l>1e-6?d/l:vec2(0.,1.); float w=uW*aI.z; if(uMode==2) w*=(1.-aI.y*.8); a.xy+=vec2(-d.y,d.x)*aI.x*w; vI=aI; gl_Position=projectionMatrix*a; }`,
      fragmentShader: HEAD + twelve(/* glsl */`uniform int uMode; uniform float uA,uHead,uTail; varying vec3 vI; varying float vK; void main(){ float x=abs(vI.x),y=vI.y; float cut=smoothstep(uHead+.001,uHead-.03,y)*smoothstep(uTail-.03,uTail+.001,y); vec3 c; float al;
        if(uMode==0){ float t=1.-y; float g=(1.-x*x)*t; c=mix(uC1,uHot,pow(1.-x,2.5)*t)*g*1.3; al=g*.6; cut=1.; }
        else if(uMode==1){ float core=smoothstep(.34,.1,x),gl=pow(1.-x,2.2); c=uHot*core*1.7+mix(uC2,uC1,.35)*gl*.85; al=core*.9+gl*.35; }
        else if(uMode==2){ float s=1.-x*x; c=mix(uDeep,uC1,.35+.6*vI.x*.5+.3)*(.45+.6*s)+uC2*pow(max(vI.x*.7+.3,0.),6.)*.35; al=1.; }
        else { float s=smoothstep(1.,.7,x); c=mix(uC1,uC2,.5+.5*vI.x)*.95+uHot*smoothstep(.12,.0,abs(x-.86))*.7; al=s*.72; c*=al; }
        al*=cut*uA; c*=cut*uA; if(al<.004) discard; gl_FragColor=vec4(c,al);
        ${OUT}
        }`, '(floor(vK+.5)+.1)/12.') })); this.mesh.frustumCulled = false; this.mesh.renderOrder = 9; this.mesh.visible = false; if (mode === VINE) { this.mesh.renderOrder = 3; this.mesh.material.depthWrite = true; }
  }
  point(c, i, x, y, z, w = 1) { const a = (c * this.pts + i) * 6, P = this.P; P[a] = P[a + 3] = x; P[a + 1] = P[a + 4] = y; P[a + 2] = P[a + 5] = z; this.I[a + 2] = this.I[a + 5] = w; }
  done() { const n = this.pts, P = this.P, N = this.N; for (let c = 0; c < this.count; c++) for (let i = 0; i < n; i++) { const a = (c * n + i) * 6, j = i < n - 1 ? a + 6 : a - 6, s = i < n - 1 ? 1 : -1; for (let k = 0; k < 3; k++) { const v = s > 0 ? P[j + k] : 2 * P[a + k] - P[j + k]; N[a + k] = N[a + 3 + k] = v; } } const g = this.mesh.geometry.attributes; g.position.needsUpdate = g.aN.needsUpdate = g.aI.needsUpdate = true; }
  /** Moving trail: push a new head for ribbon c, the rest follows. */
  push(c, p, w = 1) { const n = this.pts; for (let i = n - 1; i > 0; i--) { const a = (c * n + i) * 6, b = a - 6; for (let k = 0; k < 6; k++) this.P[a + k] = this.P[b + k]; this.I[a + 2] = this.I[b + 2]; this.I[a + 5] = this.I[b + 5]; } this.point(c, 0, p.x, p.y, p.z, w); }
  fill(c, p) { for (let i = 0; i < this.pts; i++) this.point(c, i, p.x, p.y, p.z); }
  dispose() { this.mesh.geometry.dispose(); this.mesh.material.dispose(); }
}

// ---------------------------------------------------------------------------------------------------------------
// The ring as an actor: any ring model, brought to one size and one axis, with a glowing line and an after-image when it spins fast
// ---------------------------------------------------------------------------------------------------------------
export class RingActor {
  constructor(u) {
    this.node = new THREE.Group(); this.tilt = new THREE.Group(); this.fit = new THREE.Group(); this.node.add(this.tilt); this.tilt.add(this.fit); this.tilt.rotation.order = 'XZY'; this.node.visible = false; this.span = 1.1; this.u = { uA: { value: 0 }, uFast: { value: 0 } };
    this.glow = new THREE.Mesh(keep('halo', () => new THREE.PlaneGeometry(3, 3).rotateX(-Math.PI / 2)), new THREE.ShaderMaterial({ side: THREE.DoubleSide, ...over, uniforms: share(u, this.u), vertexShader: `varying vec2 vQ; void main(){ vQ=position.xz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
      fragmentShader: HEAD + NOISE + twelve(/* glsl */`uniform float uA,uFast; varying vec2 vQ; void main(){ float r=length(vQ),a=atan(vQ.y,vQ.x); float d=abs(r-1.); float g=exp(-d*d*70.)*.42+exp(-d*d*900.)*.75; float sw=.45+.55*mix(1.,pow(.5+.5*sin(a*2.-uTime*22.),2.),uFast); float bl=smoothstep(.14,.0,d)*uFast*.35; vec3 c=mix(uC1,mix(uC2,uHot,.45),exp(-d*d*700.)*.8)*(g*sw+bl)*uA; if(dot(c,c)<1e-5) discard; gl_FragColor=vec4(c*1.15,(g*sw+bl)*uA*.35);
      ${OUT}
      }`, 'atan(vQ.y,vQ.x)/6.2831853+uTime*.2') })); this.hoop = new THREE.Mesh(keep('hoop', () => new THREE.TorusGeometry(1, 0.016, 6, 112).rotateX(Math.PI / 2)), new THREE.ShaderMaterial({ ...over, uniforms: this.glow.material.uniforms, vertexShader: `varying vec2 vQ; void main(){ vQ=position.xz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: HEAD + twelve(/* glsl */`uniform float uA; varying vec2 vQ; void main(){ float a=atan(vQ.y,vQ.x); float s=.7+.3*sin(a*3.-uTime*14.); gl_FragColor=vec4(mix(uC2,uHot,.45)*1.25*s*min(uA,1.),min(uA,1.)*.8);
      ${OUT}
      }`, 'atan(vQ.y,vQ.x)/6.2831853+uTime*.2') })); this.hoop.frustumCulled = false; this.hoop.renderOrder = 7; this.hoop.visible = false; this.tilt.add(this.hoop); this.glow.frustumCulled = false; this.glow.renderOrder = 7; this.front = 1; this.glow.material.forceSinglePass = true; this.tilt.add(this.glow);
  }
  set(model) {
    this.clear(); this.light(false); if (!model) return; model.position.set(0, 0, 0); model.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(model), s = b.getSize(new THREE.Vector3()), ax = s.x <= s.y && s.x <= s.z ? 0 : s.y <= s.z ? 1 : 2; let r = model.userData.radius || model.userData.outer * 0.97; if (!r) { const h = [Math.min(b.max.x, -b.min.x), Math.min(b.max.y, -b.min.y), Math.min(b.max.z, -b.min.z)]; h.splice(ax, 1); r = Math.max(0.01, Math.min(...h)) * 0.95; }
    const far = [Math.max(b.max.x, -b.min.x), Math.max(b.max.y, -b.min.y), Math.max(b.max.z, -b.min.z)]; far.splice(ax, 1); this.span = Math.min(1.75, Math.max(1.1, ...far.map((v) => 1.1 + (v / r - 1.1) * 0.6))); /* how far the figure on the ring stands out */ this.fit.rotation.set(ax === 2 ? -Math.PI / 2 * this.front : 0, 0, ax === 0 ? Math.PI / 2 : 0); this.fit.scale.setScalar(1 / r); this.fit.add(model); this.model = model; model.traverse((o) => { if (o.isMesh) o.frustumCulled = false; });
  }
  /** The metal turns into a hoop of pure light (or back). */
  light(on) { this.hoop.visible = on; this.fit.visible = !on; }
  /** size = radius in metres; spin turns it in its own plane; tx, tz lean it over; yaw turns the whole thing. */
  place(p, size, spin, tx = 0, tz = 0, yaw = 0, glow = 0, fast = 0, slim = 1) { const n = this.node; this.tilt.scale.set(1, slim, 1); n.visible = size > 0.002; n.position.copy(p); n.rotation.set(0, yaw, 0); n.scale.setScalar(size); this.tilt.rotation.set(tx, 0, tz); this.tilt.rotation.y = spin; this.u.uA.value = glow; this.u.uFast.value = fast; this.glow.visible = glow > 0.01; }
  clear() { if (this.model) { this.fit.remove(this.model); this.model.userData.release?.(); this.model.userData.dispose?.(); if (typeof this.model.dispose === 'function') this.model.dispose(); this.model = null; } this.node.visible = false; }
  dispose() { this.clear(); this.glow.material.dispose(); this.hoop.material.dispose(); }
}
export const ease = {
  io: (x) => { x = clamp(x); return x * x * (3 - 2 * x); }, io5: (x) => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); }, in2: (x) => { x = clamp(x); return x * x; }, in3: (x) => { x = clamp(x); return x * x * x; }, out2: (x) => { x = clamp(x); return 1 - (1 - x) * (1 - x); }, out3: (x) => { x = clamp(x); return 1 - (1 - x) ** 3; }, out5: (x) => { x = clamp(x); return 1 - (1 - x) ** 5; },
  back: (x) => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; }, bump: (x) => Math.sin(clamp(x) * Math.PI), spring: (x) => { x = clamp(x); return 1 - Math.exp(-6 * x) * Math.cos(x * 11); },
};
/** 0..1 while t runs from a to b */
export const seg = (t, a, b) => clamp((t - a) / Math.max(1e-4, b - a));
