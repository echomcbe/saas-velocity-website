// AEONYX, THE LIVING RING: everything of light and air that belongs to his body (MYTHICALS.md). The body is his artist's work, the fight is combat's; this file hangs the rest on his empty points.
//   const G = fx.living(info, {at, radius, bed})      info: of his model (creatures/model.js) or {root, meshes}. at, radius, bed: where the 168 rings lie asleep (halo.js)
//   G.halo        the circle of the rings (halo.js), for step(), spot(), hit(), quake(), spin()
//   G.sleep()     rings on the floor, the signs breathe very faintly, the spirits lie still on them
//   G.rise(time)  the rings lift inside him; the first ring of a class that lands wakes its sign, its spirit and its weather; the last one wakes all of him
//   G.wake(cls | null, 0..1, time)      the class whose power he has now burns through its whole part, its rings blaze, light runs down the threads into him; the others go dark
//   G.open(time)  the ring opens: the rings follow the long line of his body.   G.close(time)   G.strike(k) a blow against him
// Bones: halo (middle of the circle, z = his left, y = up), part_<class> x 12 (outer skin, z outwards), optional spirit0..11 (seats of the spirits), stone0..n (stones and arches, pivot in their middle), head.
// Materials: sign_<class> x 12, or one emissive map in grey on the horn; ember = the warm seams under the plates.
import * as THREE from 'three';
import { material, quad } from './gpu.js';
import { T as TILE } from './atlas.js';
import { CIRCLE, HANG, LEAN, HUE, partAngle } from './halo.js';

const TAU = Math.PI * 2, clamp = THREE.MathUtils.clamp, soft = (x) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }, to = (a, b, k) => a + (b - a) * Math.min(1, k), V = () => new THREE.Vector3();
const v1 = V(), v2 = V(), v3 = V(), v4 = V(), X = V(), Y = V(), Z = V(), m1 = new THREE.Matrix4(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), FZ = new THREE.Vector3(0, 0, 1), WARM = new THREE.Color(1, 0.42, 0.11), PALE = new THREE.Color(1, 0.90, 0.74);

// ---------- the body itself: the part of the waking class burns from inside ----------
const NOISE = /* glsl */`
float lvh(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float lvn(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(lvh(i),lvh(i+vec3(1,0,0)),f.x),mix(lvh(i+vec3(0,1,0)),lvh(i+vec3(1,1,0)),f.x),f.y),mix(mix(lvh(i+vec3(0,0,1)),lvh(i+vec3(1,0,1)),f.x),mix(lvh(i+vec3(0,1,1)),lvh(i+vec3(1,1,1)),f.x),f.y),f.z); }`;
const BURN = /* glsl */`
{ float lu=mod((3.14159265-atan(vHl.y,vHl.x))*1.9098593,12.),lr=length(vHl.xy); int li=int(min(lu,11.)); float lf=fract(lu),le=smoothstep(0.,.09,lf)*smoothstep(1.,.91,lf); vec3 lh=uLvHue[li];
  #ifdef USE_EMISSIVEMAP
  if(uLvMap>.5){ float g=texture2D(emissiveMap,vEmissiveMapUv).g; totalEmissiveRadiance=(lh+vec3(.35)*g*g)*g*uLvSign[li]*1.6; }
  #endif
  float lk=uLvPart[li]*le*smoothstep(uLvRim*1.34,uLvRim*1.12,lr); if(lk>.002){ float lw=lvn(vec3(lr*.9+uLvT*.10,lu*7.,vHl.z*.9)),lc=lvn(vec3(lr*2.6,lu*22.-uLvT*.5,vHl.z*2.6)),lq=pow(1.-saturate(abs(dot(normal,normalize(vViewPosition)))),2.); float lg=1.-smoothstep(.0,.13,abs(lw-.5)); totalEmissiveRadiance+=lh*lk*(.16+1.25*lg*(.4+.9*lc)+.95*lq)+vec3(1.,.95,.85)*lk*lg*lg*lc*.35; } }
`;

// ---------- the twelve spirits: slender beings of light. Fins, ears and tail are different for every class ----------
//             fins  ears  body  beat        fins 0..1 how long, ears 0..1, body: how slender, beat: how quickly the fins beat
const FORM = { fire: [0.55, 0.9, 1.0, 9], earth: [0.30, 0.7, 1.35, 5], light: [0.75, 0.5, 0.9, 7], electric: [0.60, 1.0, 0.75, 13], poison: [0.45, 0.3, 1.15, 5], leaf: [0.70, 0.6, 0.95, 6], water: [0.50, 0.0, 1.1, 5], ice: [0.80, 0.4, 0.8, 6], sky: [1.0, 0.1, 0.8, 5], dark: [0.90, 0.8, 0.95, 6], magic: [0.65, 0.7, 0.85, 7], fairy: [0.95, 0.6, 0.8, 11] };
const BACK = 26;
const SVS = /* glsl */`attribute float aI; uniform highp sampler2D uWay; uniform vec3 uHue[12]; uniform vec4 uForm[12]; varying vec2 vQ; varying vec3 vH; varying vec4 vF; varying float vA,vB;
void main(){ int i=int(aI+.5); vec4 a=texelFetch(uWay,ivec2(i,0),0),b=texelFetch(uWay,ivec2(i,3),0),z=texelFetch(uWay,ivec2(i,${BACK}),0); vec3 e=cameraPosition-a.xyz,d=a.xyz-b.xyz; float far=length(e); e/=far; d-=e*dot(d,e)*.75; if(dot(d,d)<1e-6) d=vec3(0.,1.,0.); d=normalize(d); vec3 s=normalize(cross(e,d)); float S=max(z.x,far*.010); vQ=position.xy*1.25; vH=uHue[i]; vF=uForm[i]; vA=a.w; vB=z.y; gl_Position=projectionMatrix*viewMatrix*vec4(a.xyz+(d*position.y+s*position.x)*S*1.25,1.); if(a.w<.01) gl_Position=GONE; }`;
const SFS = /* glsl */`varying vec2 vQ; varying vec3 vH; varying vec4 vF; varying float vA,vB;
void main(){ float x=abs(vQ.x),y=vQ.y,b=.5+.5*vB; // y: nose at +.9
  float w=.17*vF.z*smoothstep(-1.05,.35,y)*sqrt(max(0.,1.-smoothstep(.35,.92,y)*smoothstep(.35,.92,y))),body=smoothstep(.05,-.03,x-w);
  float L=.30+.68*vF.x,u=x/L,ed=.30-u*u*(.55-.75*b)*.9,fin=smoothstep(.05,-.02,abs(y-ed+.10*(1.-u))-.17*(1.-u)*(.35+u*1.9))*smoothstep(1.,.86,u);
  float ea=vF.y*smoothstep(.045,-.02,abs(x-.10-.20*max(0.,.98-y-.0)*.0-.16*(y-.62))-.050*smoothstep(1.02,.62,y))*step(.55,y);
  float d=max(body,max(fin*.72,ea*.9)),core=smoothstep(w*.75+.01,0.,x)*smoothstep(-.7,.45,y)*smoothstep(.95,.6,y),halo=exp(-dot(vQ*vec2(1.25,1.),vQ*vec2(1.25,1.))*2.6)*smoothstep(1.25,.8,length(vQ));
  float a=(d*.9+halo*.34)*vA; vec3 c=mix(vH,vec3(1.),clamp(core*.92+fin*u*.35,0.,1.)); put(c*(1.15+core*.9),a,mix(.85,.45,d)); }`;
const RVS = /* glsl */`attribute float aI; attribute vec2 aW; uniform highp sampler2D uWay; uniform vec3 uHue[12]; varying vec3 vH; varying float vS,vK,vA;
void main(){ int i=int(aI+.5); float k=aW.x/${BACK - 1}.; bool end=aW.x>${BACK - 2}.5; vec4 p=texelFetch(uWay,ivec2(i,int(aW.x)),0),q=texelFetch(uWay,ivec2(i,int(aW.x)+(end?-1:1)),0),z=texelFetch(uWay,ivec2(i,${BACK}),0); vec3 d=(q.xyz-p.xyz)*(end?-1.:1.),e=cameraPosition-p.xyz; float far=length(e),l=length(d); vec3 s=l>1e-4?normalize(cross(d,e)):vec3(0.); vS=aW.y; vK=k; vA=p.w; vH=uHue[i]; gl_Position=projectionMatrix*viewMatrix*vec4(p.xyz+s*aW.y*max(z.x*.30*(1.-k)*(.55+.45*sin(k*9.+uT*5.+aI)),far*.0011),1.); if(vA<.01) gl_Position=GONE; }`;
const RFS = /* glsl */`varying vec3 vH; varying float vS,vK,vA; void main(){ float x=abs(vS),u=1.-vK,a=(smoothstep(.5,0.,x)*.75+(1.-x)*.35)*u*u*vA; if(a<.006) discard; put(mix(vH,vec3(1.),u*u*u*.5)*1.35,min(1.,a),.8); }`;

// ---------- small weather, each kind only near its own part ----------
//            tile          up m/s  spread swirl  size | light  flutter jump  turning
const AIR = {
  fire: [TILE.spark, 1.5, 0.8, 0.9, 0.20, 0.95, 0.5, 0, 2], earth: [TILE.chip, 0.22, 1.1, 0.35, 0.30, 0, 0.12, 0, 0.6], light: [TILE.glow, 0.25, 1.2, 0.5, 0.26, 0.95, 0.5, 0, 0], electric: [TILE.zig, 0.1, 0.9, 0.2, 0.46, 0.95, 0, 1, 0],
  poison: [TILE.bubble, 0.55, 0.9, 0.5, 0.30, 0.35, 0.45, 0, 0.4], leaf: [TILE.leaf, -0.75, 1.1, 0.9, 0.40, 0, 0.9, 0, 1.8], water: [TILE.drop, -2.4, 0.8, 0.15, 0.26, 0.35, 0, 0, 0], ice: [TILE.flake, -0.6, 1.3, 0.5, 0.30, 0.45, 0.7, 0, 0.8],
  sky: [TILE.feather, -0.35, 1.3, 1.5, 0.46, 0.15, 1.2, 0, 1.1], dark: [TILE.wisp, 0.6, 1.0, 0.7, 0.75, 0, 0.6, 0, 0.7], magic: [TILE.star4, 0.12, 1.3, 1.2, 0.34, 0.9, 0.4, 0, 0.9], fairy: [TILE.petal, -0.45, 1.2, 1.1, 0.36, 0.1, 1.0, 0, 1.5],
};
const WVS = /* glsl */`attribute float aC; attribute vec4 aD; uniform vec4 uPo[12]; uniform vec3 uNo[12]; uniform vec3 uAx,uHue[12]; uniform vec4 uMa[12],uMb[12]; uniform float uKind[12]; varying vec2 vUv; varying vec3 vH; varying float vA,vT,vL;
void main(){ int i=int(aC+.5); vec4 a=uMa[i],b=uMb[i]; float S=uPo[i].w,life=clamp(4.6/(.4+abs(a.x)),2.4,9.),t=fract(aD.w+uT/life),sd=aD.x*37.+aD.y*11.; vec3 n=uNo[i],tg=normalize(cross(uAx,n)+1e-5);
  float ja=floor(uT*13.+sd)*b.z; vec3 o=n*(.35+3.0*aD.y*aD.y)+tg*(aD.x*2.-1.)*3.7+uAx*(aD.z*2.-1.)*2.3*a.y; o+=(tg*(h1(ja+sd)-.5)+uAx*(h1(ja*1.7+sd)-.5))*b.z*1.1;
  float w=uT*.7+sd; o+=(tg*sin(w*1.1)+uAx*cos(w*.9))*a.z*.55+n*sin(w*.7)*a.z*.3; o.y+=a.x*(t-.35)*life*.85+sin(w*2.3)*b.y*.22; vec3 p=uPo[i].xyz+o*uMa[0].w; // his size
  float on=smoothstep(0.,.14,t)*smoothstep(1.,.76,t)*S; if(b.z>.5) on*=step(.62,h1(ja*2.3+sd)); vA=on; vH=uHue[i]; vT=uKind[i]; vL=b.x; float far=distance(cameraPosition,p),sz=max(uMb[i].w*(.6+.8*aD.y),far*.0021);
  float ro=sd+uT*(aD.z-.5)*4.*b.y; vec2 q=position.xy; vUv=q*.5+.5; if(uKind[i]==${TILE.drop}.) ro=0.; else q.x*=1.-.75*abs(sin(uT*(1.1+aD.x)*b.y+sd))*step(.8,b.y); q=rot(ro)*q; vec4 v=viewMatrix*vec4(p,1.); v.xy+=q*sz; gl_Position=projectionMatrix*v; if(on<.01||aD.w>S*1.3) gl_Position=GONE; }`;
const WFS = /* glsl */`varying vec2 vUv; varying vec3 vH; varying float vA,vT,vL; void main(){ vec4 t=texture2D(uSpr,(vec2(mod(vT,8.),floor(vT/8.))+clamp(vUv,.02,.98))/8.); float a=t.r*vA; if(a<.01) discard; vec3 c=mix(vH,vec3(1.),t.g*(.25+.55*vL)); c*=mix((.35+.8*t.a)*lit(),vec3(1.25),vL); put(c,a*mix(.95,.85,vL),vL*.85); }`;

// ---------- thin threads of light from the rings to his body ----------
const TVS = /* glsl */`attribute vec4 aA,aB; attribute vec2 aW; uniform vec3 uHue[12]; uniform vec4 uTh; varying vec3 vH; varying float vS,vK,vP,vE; // A: ring, class. B: skin, strength
vec3 at(float k){ vec3 m=mix(aA.xyz,aB.xyz,.5),d=aB.xyz-aA.xyz; float l=length(d); vec3 s=normalize(cross(d,vec3(.31,.2,.9))+1e-5),u=normalize(cross(s,d)+1e-5); float w=sin(k*3.14159); return mix(aA.xyz,aB.xyz,k)+(s*sin(uT*.8+aW.y*0.+aA.x*3.+k*4.)+u*cos(uT*.63+aA.y*2.+k*3.))*w*l*.10; }
void main(){ float k=aW.x; vec3 p=at(k),q=at(k+.04),e=cameraPosition-p; float far=length(e); vec3 s=normalize(cross(q-p,e)+1e-6); vS=aW.y; vK=k; vH=uHue[int(aA.w+.5)]; vP=aB.w; vE=aA.x*1.7+aA.y; gl_Position=projectionMatrix*viewMatrix*vec4(p+s*aW.y*max(uTh.x*(.6+.7*vP),far*.0010),1.); if(vP<.01) gl_Position=GONE; }`;
const TFS = /* glsl */`varying vec3 vH; varying float vS,vK,vP,vE; void main(){ float x=abs(vS),r=pow(.5+.5*cos(6.2831853*(vK*1.4-uT*(.35+.9*vP)+vE)),10.),a=pow(1.-x,1.6)*(.20+.45*vP+r*(.35+.6*vP))*smoothstep(0.,.08,vK)*smoothstep(1.02,.9,vK)*min(1.,vP*2.5); if(a<.008) discard; put(mix(vH,vec3(1.),.25+.6*r)*(1.1+r*vP),min(1.,a),.85); }`;

/** where a bone stands in the bind pose, from the skeleton (null: not a part of it) */
function restOf(bone, sk) { const i = sk.bones.indexOf(bone); if (i >= 0) return sk.boneInverses[i].clone().invert(); if (!bone.parent) return null; const p = restOf(bone.parent, sk); return p && p.multiply(m1.compose(bone.position, bone.quaternion, bone.scale)); }

/** the line of his body through the middles of the twelve parts: a circle, or opened between the tips of horns and tail (between leaf and water) */
class Line {
  constructor(parts) { this.b = parts; this.P = parts.map(V); this.O = parts.map(V); this.gap = 0; }
  live() { let s = 0; for (let i = 0; i < 12; i++) { const e = this.b[i]; e.updateWorldMatrix(true, false); const m = e.matrixWorld.elements; this.P[i].set(m[12], m[13], m[14]); this.O[i].set(m[8], m[9], m[10]).normalize(); if (i) s += i === 6 ? 0 : this.P[i].distanceTo(this.P[i - 1]); } s = (s + this.P[0].distanceTo(this.P[11])) / 11; this.step = s; this.gap = this.P[5].distanceTo(this.P[6]) > 1.7 * s ? 1 : 0; }
  /** u: 0 = middle of fire, 1 = middle of earth … round. tangent: the way the classes run */
  at(u, p, out, tan) {
    u = ((u % 12) + 12) % 12; const i = Math.floor(u), t = u - i, P = this.P, a = P[i], b = P[(i + 1) % 12]; if (i === 5 && this.gap) { const h = t < 0.5, c = h ? P[5] : P[6], d = h ? P[4] : P[7]; tan.copy(c).sub(d).multiplyScalar(h ? 1 : -1); p.copy(c).addScaledVector(tan, h ? t : t - 1); out.copy(this.O[h ? 5 : 6]); tan.normalize(); return; }
    let c = P[(i + 11) % 12], d = P[(i + 2) % 12]; if (this.gap && i === 6) c = v3.copy(a).multiplyScalar(2).sub(b); if (this.gap && i === 4) d = v4.copy(b).multiplyScalar(2).sub(a); const t2 = t * t, t3 = t2 * t;
    for (const k of ['x', 'y', 'z']) { p[k] = 0.5 * (2 * a[k] + (b[k] - c[k]) * t + (2 * c[k] - 5 * a[k] + 4 * b[k] - d[k]) * t2 + (3 * a[k] - c[k] - 3 * b[k] + d[k]) * t3); tan[k] = 0.5 * (b[k] - c[k] + 2 * (2 * c[k] - 5 * a[k] + 4 * b[k] - d[k]) * t + 3 * (3 * a[k] - c[k] - 3 * b[k] + d[k]) * t2); } tan.normalize(); out.copy(this.O[i]).lerp(this.O[(i + 1) % 12], t).addScaledVector(tan, -out.dot(tan)).normalize();
  }
}

export class Living {
  constructor(fx, who, o = {}) {
    this.fx = fx; const info = (this.info = who.view?.info || who.info || who), low = fx.tier === 'low', root = info.root || info.meshes?.[0]?.parent, by = {}; let top = root; while (top?.parent && !top.isScene && top.parent.type !== 'Scene') top = top.parent; top?.traverse((e) => { if (!by[e.name]) by[e.name] = e; }); this.bone = by; this.body = by.halo;
    this.parts = CIRCLE.map((c) => by['part_' + c]); if (!this.body || this.parts.some((p) => !p)) throw new Error('living ring: bones halo and part_<class> are missing'); this.seats = CIRCLE.map((_, i) => by['spirit' + i] || null); this.stones = Object.keys(by).filter((n) => /^(stone|arch)_?\d+$/.test(n)).map((n) => by[n]); this.head = by.head || null;
    this.R = o.ring || info.rec?.halo?.r || info.halo?.r || 12.2; this.line = new Line(this.parts); this.t = 0; this.up = 0; this.state = 'up'; this.lead = -1; this.k = 0; this.lap = 0; this.lapTo = 0; this.push = 0; this.opened = 0; this.root = new THREE.Group(); this.root.name = 'fx-living'; fx.root.add(this.root); this.hue = CIRCLE.map((c) => new THREE.Vector3(...HUE[c])); this.C = CIRCLE.map((c, i) => ({ on: 1, flash: 0, part: 0, sign: 0, air: 0, i, p: i, v: 0, turn: i * 2.1, pos: V(), size: 1 }));
    this.measure(); this.u = { uLvHue: { value: this.hue }, uLvPart: { value: new Float32Array(12) }, uLvSign: { value: new Float32Array(12) }, uLvT: { value: 0 }, uLvRim: { value: this.R * 1.35 } }; this.dress(); this.spirits(); if (!low || o.air) this.air(low ? 5 : fx.tier === 'high' ? 26 : 16); this.threads(low ? 1 : 3); this.stoneRest();
    this.halo = fx.halo({ at: o.at || null, radius: o.radius || 30, bed: o.bed }); this.halo.living = this; this.halo.head = this.head; if (o.at) this.sleep(); else this.halo.follow(this.body, this.R, 1); this.ready = this.halo.ready; (fx.livings ||= new Set()).add(this); this.update(0);
  }
  /** how thick he is in every part, from the bind pose: threads end on the skin inside */
  measure() {
    const R = this.R; this.deep = new Float32Array(12).fill(R * 0.16); this.toHalo = new Map(); for (const s of this.info.meshes || []) { if (!s.skeleton) continue; const rest = restOf(this.body, s.skeleton); if (!rest) continue; const M = rest.invert().multiply(s.bindMatrix); this.toHalo.set(s, M.clone()); if (s.userData.eye) continue; const G = s.geometry.attributes.position, near = this.near || (this.near = new Float32Array(12).fill(1e9)), step = Math.max(1, Math.floor(G.count / 40000)); for (let i = 0; i < G.count; i += step) { v1.fromBufferAttribute(G, i).applyMatrix4(M); const r = Math.hypot(v1.x, v1.y); if (r < R * 0.9 || r > R * 1.9 || Math.abs(v1.z) > R * 0.12) continue; const c = Math.floor((((Math.PI - Math.atan2(v1.y, v1.x)) / TAU) * 12 + 12) % 12); if (r < near[c]) near[c] = r; } }
    const sk = this.info.meshes?.find((s) => s.skeleton)?.skeleton; if (sk && this.near) { const H = restOf(this.body, sk)?.invert(); if (H) for (let c = 0; c < 12; c++) { const m = restOf(this.parts[c], sk); if (!m) continue; v1.setFromMatrixPosition(m).applyMatrix4(H); const out = Math.hypot(v1.x, v1.y); if (this.near[c] < out) this.deep[c] = clamp(out - this.near[c], R * 0.03, R * 0.85); } }
  }
  dress() {
    this.own = []; this.signs = CIRCLE.map(() => []); this.embers = []; const made = new Map(), single = !(this.info.meshes || []).some((s) => /^sign_/.test(s.material.name)); for (const s of this.info.meshes || []) {
      const m = s.material, name = m.name || ''; if (s.userData.eye || !m.isMeshStandardMaterial) continue; const sg = /^sign_(\w+)$/.exec(name), c = sg ? CIRCLE.indexOf(sg[1]) : -1; if (c >= 0) { this.own.push({ m, e: m.emissive.clone(), k: m.emissiveIntensity }); m.emissive.setRGB(...HUE[CIRCLE[c]]); this.signs[c].push(m); continue; } if (/ember/.test(name)) { this.own.push({ m, e: m.emissive.clone(), k: m.emissiveIntensity }); this.embers.push(m); continue; }
      const M = this.toHalo.get(s); if (!M) continue; let n = made.get(m); if (!n) { n = m.clone(); n.userData = { ...m.userData }; const u = this.u, map = single && m.emissiveMap ? 1 : 0; n.onBeforeCompile = (h, r) => { m.onBeforeCompile(h, r); Object.assign(h.uniforms, u, { uLvTo: { value: M }, uLvMap: { value: map } }); h.vertexShader = h.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vHl; uniform mat4 uLvTo;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvHl=(uLvTo*vec4(position,1.)).xyz;'); h.fragmentShader = h.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vHl; uniform vec3 uLvHue[12]; uniform float uLvPart[12],uLvSign[12],uLvT,uLvRim,uLvMap;' + NOISE).replace('vec3 outgoingLight = totalDiffuse', BURN + 'vec3 outgoingLight = totalDiffuse'); }; n.customProgramCacheKey = () => m.customProgramCacheKey() + 'LV'; made.set(m, n); } s.material = n; this.own.push({ s, m, n });
    }
  }
  spirits() {
    this.way = new Float32Array(12 * (BACK + 1) * 4); this.wayTex = new THREE.DataTexture(this.way, 12, BACK + 1, THREE.RGBAFormat, THREE.FloatType); const u = { uWay: { value: this.wayTex }, uHue: { value: this.hue }, uForm: { value: CIRCLE.map((c) => new THREE.Vector4(...FORM[c])) } }, no = new THREE.InstancedBufferAttribute(new Float32Array(12).map((_, i) => i), 1), Q = quad(), a = new THREE.InstancedBufferGeometry(), b = new THREE.InstancedBufferGeometry(); a.index = Q.index; a.setAttribute('position', Q.attributes.position); a.setAttribute('aI', no); a.instanceCount = 12;
    const p = [], ix = []; for (let i = 0; i < BACK; i++) { p.push(i, -1, i, 1); if (i < BACK - 1) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); } b.setAttribute('aW', new THREE.Float32BufferAttribute(p, 2)); b.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(BACK * 6), 3)); b.setIndex(ix); b.setAttribute('aI', no); b.instanceCount = 12; this.add('spirits', a, material(SVS, SFS, { uniforms: u }), 22); this.add('trails', b, material(RVS, RFS, { uniforms: u }), 21);
  }
  air(n) {
    const g = new THREE.InstancedBufferGeometry(), Q = quad(), c = new Float32Array(12 * n), d = new Float32Array(48 * n); for (let i = 0; i < 12 * n; i++) { c[i] = i % 12; for (let k = 0; k < 4; k++) d[i * 4 + k] = Math.random(); } g.index = Q.index; g.setAttribute('position', Q.attributes.position); g.setAttribute('aC', new THREE.InstancedBufferAttribute(c, 1)); g.setAttribute('aD', new THREE.InstancedBufferAttribute(d, 4)); g.instanceCount = 12 * n; const A = CIRCLE.map((k) => AIR[k]), size = this.R / 12.2;
    this.airU = { uPo: { value: CIRCLE.map(() => new THREE.Vector4()) }, uNo: { value: CIRCLE.map(V) }, uAx: { value: V() }, uHue: { value: CIRCLE.map((k) => (k === 'dark' ? new THREE.Vector3(0.035, 0.018, 0.10) : k === 'leaf' ? new THREE.Vector3(0.16, 0.55, 0.08) : k === 'earth' ? new THREE.Vector3(0.62, 0.40, 0.20) : new THREE.Vector3(...HUE[k]).lerp(new THREE.Vector3(1, 1, 1), 0.12))) }, uKind: { value: A.map((a) => a[0]) }, uMa: { value: A.map((a, i) => new THREE.Vector4(a[1], a[2], a[3], i ? 1 : size)) }, uMb: { value: A.map((a) => new THREE.Vector4(a[5], a[6], a[7], a[4] * size)) } }; this.add('air', g, material(WVS, WFS, { uniforms: this.airU }), 20);
  }
  threads(n) { const g = new THREE.InstancedBufferGeometry(), p = [], ix = [], M = 12; for (let i = 0; i <= M; i++) { p.push(i / M, -1, i / M, 1); if (i < M) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); } g.setAttribute('aW', new THREE.Float32BufferAttribute(p, 2)); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array((M + 1) * 6), 3)); g.setIndex(ix); this.thN = n; for (const k of ['A', 'B']) { const a = (this['th' + k] = new THREE.InstancedBufferAttribute(new Float32Array(48 * n), 4)); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute('a' + k, a); } g.instanceCount = 12 * n; this.add('threads', g, material(TVS, TFS, { uniforms: { uHue: { value: this.hue }, uTh: { value: new THREE.Vector4(this.R * 0.0045, 0, 0, 0) } } }), 19); }
  add(name, geo, mat, order) { const m = new THREE.Mesh(geo, mat); m.name = 'fx-living-' + name; m.frustumCulled = false; m.renderOrder = order; this.root.add(m); (this.draws ||= []).push(m); }

  // ---------- what he does ----------
  sleep(at, radius, bed) { this.state = 'asleep'; if (at) this.halo.lie(at, radius, 1, bed); for (const c of this.C) { c.on = 0; c.part = c.flash = 0; } this.lead = -1; this.halo.light(null, 0, 0.1); return this; }
  rise(time = 7) { this.state = 'rising'; for (const c of this.C) c.on = 0; this.halo.rise(time, { follow: this.body, radius: this.R, ring: 1 }); return this; }
  /** halo.js: ring i of class c has come to its place */
  land(c, i) { const q = this.C[c]; if (!q.on) { q.on = 1; q.flash = 1; q.v = 2.5; } else q.flash = Math.max(q.flash, i % 14 > 11 ? 0.7 : 0.22); }
  /** halo.js: the last one is there */
  whole() { if (this.state === 'rising') this.state = 'up'; for (const c of this.C) { c.on = 1; c.flash = 1; } this.lapTo += 12; this.push = 1; }
  wake(cls, k = 1, time = 0.6) { const c = cls ? CIRCLE.indexOf(cls) : -1; this.halo.light(null, 0, time * 1.4); if (c >= 0) { this.halo.light(cls, k, time); if (c !== this.lead) { this.C[c].flash = 1; this.halo.hit(partAngle(c), 1.2); } } this.lead = c; this.k = c < 0 ? 0 : k; this.rate = 1 / Math.max(0.05, time); return this; }
  open(time = 3) { this.state = 'open'; this.lapTo += 12; this.push = 1; const D = this.deep, L = this.line, S = this, G = V(), O = V(), t = V(); this.halo.along({ live(pose) { pose.q.identity(); pose.p.copy(S.mid); pose.r = S.R; }, seat(i, p, q) { const h = HANG[i], u = ((h.a + Math.PI) / TAU) * 12 - 0.5; L.at(u, G, O, t); const c = Math.floor(i / 14), T = S.halo.t; X.crossVectors(t, O).normalize(); p.copy(G).addScaledVector(O, -(D[c] + S.R * (0.13 + 0.012 * Math.sin(u * 2.4 - T * 0.9)))); const w = LEAN + 0.16 * Math.sin(T * 0.6 - u * 1.6); Z.copy(t).multiplyScalar(Math.cos(w)).addScaledVector(X, Math.sin(w)); Y.copy(O).negate(); Y.addScaledVector(Z, -Y.dot(Z)).normalize(); X.crossVectors(Y, Z); q.setFromRotationMatrix(m1.makeBasis(X, Y, Z)); return h.s * S.R * Math.min(1, (L.step * 12) / (TAU * S.R * 1.18) + 0.15); } }, time, this.R); return this; }
  close(time = 3) { this.state = 'up'; this.halo.hold({ follow: this.body, radius: this.R, ring: 1 }, time, { way: 0.2, order: 'root' }); return this; }
  /** a blow against his body near a point (or anywhere) */
  strike(k = 1, at = null) { let a = 0; if (at) { q1.setFromRotationMatrix(m1.extractRotation(this.body.matrixWorld)).invert(); v1.copy(at).sub(this.mid).applyQuaternion(q1); a = -Math.atan2(v1.y, v1.x); } this.halo.hit(a, k); this.push = Math.min(1.4, this.push + k * 0.5); return this; }

  // ---------- stones and broken arches ----------
  stoneRest() { this.S = this.stones.map((b, i) => { b.updateWorldMatrix(true, false); this.body.updateWorldMatrix(true, false); const M = m1.copy(this.body.matrixWorld).invert().multiply(b.matrixWorld), p = V(), q = new THREE.Quaternion(), s = V(); M.decompose(p, q, s); return { b, p, q, s, h: (i * 0.618) % 1, g: (i * 0.755) % 1, ax: new THREE.Vector3(Math.sin(i * 2.4), 0.6 + Math.cos(i * 1.7) * 0.4, Math.cos(i * 2.9)).normalize(), at: null, vel: V(), rest: [b.position.clone(), b.quaternion.clone(), b.scale.clone()] }; }); }
  stonesMove(dt) {
    const T = this.t, B = this.bq, asleep = this.state === 'asleep' ? 1 : 0; this.lie_ = to(this.lie_ ?? asleep, asleep, dt * 0.8); for (const s of this.S) { // they hang round him, turn slowly, come after him like something heavy on a long rope, and shy away from every blow
      v1.copy(s.p); const w = 0.05 * Math.sin(T * 0.11 + s.h * 9) * (1 - this.lie_), c = Math.cos(w), n = Math.sin(w), x = v1.x * c - v1.y * n; v1.y = v1.x * n + v1.y * c; v1.x = x; v1.multiplyScalar(1 + 0.05 * Math.sin(T * 0.23 + s.g * 20) * (1 - this.lie_) + 0.16 * this.push * (0.6 + s.g)); v1.z += this.R * 0.03 * Math.sin(T * 0.31 + s.h * 30) * (1 - this.lie_); v1.applyQuaternion(B).add(this.mid);
      if (!s.at) s.at = v1.clone(); else { const f = 7 + 6 * s.h; v2.copy(v1).sub(s.at).multiplyScalar(f * dt); s.vel.add(v2).multiplyScalar(Math.exp(-dt * 3.6)); s.at.addScaledVector(s.vel, dt); if (s.at.distanceToSquared(v1) > this.R * this.R) { s.at.copy(v1); s.vel.set(0, 0, 0); } }
      s.turn = (s.turn || 0) + dt * (0.05 + 0.10 * s.g) * (1 - 0.85 * this.lie_) * (1 + this.push * 5) + s.vel.length() * dt * 0.02; q1.setFromAxisAngle(s.ax, s.turn).premultiply(B); q2.copy(q1).multiply(s.q); const par = s.b.parent; par.updateWorldMatrix(true, false); m1.compose(s.at, q2, v2.copy(s.s).multiply(this.bs)).premultiply(par.matrixWorld.clone().invert()); m1.decompose(s.b.position, s.b.quaternion, s.b.scale); }
  }

  update(dt) {
    if (this.dead) return; const T = (this.t += dt), C = this.C, H = this.halo, L = this.line; this.mid ||= V(); this.bq ||= new THREE.Quaternion(); this.bs ||= V(); this.body.updateWorldMatrix(true, false); this.body.matrixWorld.decompose(this.mid, this.bq, this.bs); X.copy(FZ).applyQuaternion(this.bq); const axis = (this.axis ||= V()).copy(X); if (this.S.length) this.stonesMove(dt); L.live();
    const asleep = this.state === 'asleep', open = this.state === 'open', rate = dt * (this.rate || 1.6); this.push = Math.max(0, this.push - dt * 0.7); this.opened = clamp(this.opened + (open ? dt : -dt) / 2.5, 0, 1); this.lap += (this.lapTo - this.lap) * Math.min(1, dt * 0.55); if (this.lapTo > 24 && this.lapTo - this.lap < 0.01) { this.lap -= this.lapTo; this.lapTo = 0; } this.u.uLvT.value = T;
    for (let i = 0; i < 12; i++) { const c = C[i], lead = i === this.lead, other = this.lead >= 0 && !lead; c.flash = Math.max(0, c.flash - dt * 0.8); c.part += clamp((lead ? this.k : this.opened * 0.30) - c.part, -rate, rate); const breath = 0.5 + 0.5 * Math.sin(T * 0.9 - i * 0.52), sg = asleep || !c.on ? 0.05 + 0.09 * breath * breath : lead ? 2.3 + 0.35 * Math.sin(T * 7 + i) : (other ? 0.20 : 0.62 + 0.14 * breath) + this.opened * 0.9; c.sign = to(c.sign, sg, dt * 5); c.air = to(c.air, asleep || !c.on ? 0 : lead ? 1 : other ? 0.35 : 0.62, dt * 0.9); this.u.uLvSign.value[i] = c.sign + c.flash * 1.9; this.u.uLvPart.value[i] = Math.min(1.4, c.part + soft(c.flash) * 0.75); for (const m of this.signs[i]) m.emissiveIntensity = (c.sign + c.flash * 1.9) * 2.4;
      if (this.airU) { const D = this.deep[i] * 0.4; this.airU.uPo.value[i].set(L.P[i].x - L.O[i].x * D, L.P[i].y - L.O[i].y * D, L.P[i].z - L.O[i].z * D, c.air); this.airU.uNo.value[i].copy(L.O[i]); } }
    if (this.airU) this.airU.uAx.value.copy(axis); this.warm(dt, asleep); this.fly(dt, asleep); this.spin(dt, asleep);
  }
  /** the seams under his plates: warm and slow, the colour of the class that is awake, and at the end nearly white */
  warm(dt, asleep) { const T = this.t, E = (this.ec ||= WARM.clone()), e = this.halo.ember, m = Math.max(e.r, e.g, e.b), w = (this.ew = to(this.ew ?? 0, this.lead >= 0 ? 1 : 0, dt * 2.4)); if (this.lead >= 0 && m > 0.02) (this.el ||= new THREE.Color()).setRGB(e.r / m, e.g / m, e.b / m); E.copy(WARM); if (this.el) E.lerp(this.el, w); E.lerp(PALE, this.opened * 0.55); this.ek = to(this.ek ?? 0.3, asleep ? 0.22 + 0.16 * Math.sin(T * 0.8) : this.opened * 4.2 + (this.lead >= 0 ? 2.6 : 1.15 + 0.35 * Math.sin(T * 1.3)), dt * 1.8); for (const q of this.embers) { q.emissive.copy(E); q.emissiveIntensity = this.ek + this.push * 1.2; } }
  /** the spirits: each one plays round its own part, all of them race round him when something great happens */
  fly(dt, asleep) {
    const T = this.t, W = this.way, L = this.line, shift = T - (this.wayT ?? -1) > 0.022; if (shift) { this.wayT = T; W.copyWithin(48, 0, 48 * (BACK - 1)); }
    for (const c of this.C) { const i = c.i, lead = i === this.lead, calm = asleep || !c.on; c.show = to(c.show ?? 0, calm ? (asleep ? 0.30 : 0) : this.lead >= 0 && !lead ? 0.55 : 1, dt * 1.6); const roam = calm ? 0 : lead ? 0.36 * Math.sin(T * 1.7) : 0.95 * Math.sin(T * 0.31 + i * 1.9) + 0.45 * Math.sin(T * 0.83 + i * 4.1), u = i + roam + this.lap; c.turn += dt * (calm ? 0 : lead ? 3.4 : 0.55 + 0.35 * Math.sin(T * 0.4 + i)) + Math.abs(this.lapTo - this.lap) * dt * 0.35;
      L.at(u, v1, v2, Z); const n = ((Math.round(u) % 12) + 12) % 12, half = this.deep[n] * 0.5, gap = calm ? 0.02 * this.R : this.R * (0.075 + 0.02 * Math.sin(T * 1.3 + i * 5)), a = calm ? 0 : lead ? c.turn : 0.95 * Math.sin(c.turn); X.crossVectors(Z, v2).normalize(); const seat = this.seats[n]; v1.addScaledVector(v2, -half); if (seat && calm) v1.setFromMatrixPosition(seat.matrixWorld); else v1.addScaledVector(v2, Math.cos(a) * (half + gap)).addScaledVector(X, Math.sin(a) * (half + gap)); if (!c.set) { c.pos.copy(v1); c.set = 1; for (let k = 0; k < BACK; k++) W.set([v1.x, v1.y, v1.z, 0], (k * 12 + i) * 4); } c.pos.lerp(v1, Math.min(1, dt * 5)); c.size = to(c.size, lead ? 1.55 : 1, dt * 2);
      W[i * 4] = c.pos.x; W[i * 4 + 1] = c.pos.y; W[i * 4 + 2] = c.pos.z; W[i * 4 + 3] = c.show; const o = (BACK * 12 + i) * 4; W[o] = this.R * 0.062 * c.size * (1 + c.flash * 0.5); W[o + 1] = calm ? -0.9 : Math.sin(T * FORM[CIRCLE[i]][3] + i); }
    this.wayTex.needsUpdate = true;
  }
  /** threads: from three rings of every class to the skin of its part. When the class is awake the light runs down them into him */
  spin(dt, asleep) { const n = this.thN, A = this.thA.array, B = this.thB.array, S = this.halo.S, L = this.line; for (let i = 0; i < 12; i++) { const c = this.C[i]; c.th = to(c.th ?? 0, asleep || !c.on || this.halo.go < 1 ? 0 : i === this.lead ? 1 : this.lead >= 0 ? 0.10 : 0.34, dt * 2.2); for (let k = 0; k < n; k++) { const o = (i * n + k) * 4, s = S[i * 14 + [6, 1, 11][k]].p, u = i + (k ? (k === 1 ? -0.3 : 0.3) : 0); L.at(u, v1, v2, Z); v1.addScaledVector(v2, -this.deep[i] * 0.92); A[o] = s.x; A[o + 1] = s.y; A[o + 2] = s.z; A[o + 3] = i; B[o] = v1.x; B[o + 1] = v1.y; B[o + 2] = v1.z; B[o + 3] = Math.min(1.2, c.th + c.flash * 0.4 * c.th); } } this.thA.needsUpdate = this.thB.needsUpdate = true; }
  dispose() { if (this.dead) return; this.dead = true; this.fx.livings?.delete(this); this.halo.living = null; this.halo.dispose(); for (const q of this.own) if (q.s) { if (q.s.material === q.n) q.s.material = q.m; q.n.dispose(); } else { q.m.emissive.copy(q.e); q.m.emissiveIntensity = q.k; } for (const s of this.S) { s.b.position.copy(s.rest[0]); s.b.quaternion.copy(s.rest[1]); s.b.scale.copy(s.rest[2]); } for (const m of this.draws) { m.geometry.dispose(); m.material.dispose(); } this.wayTex.dispose(); this.root.removeFromParent(); }
}
