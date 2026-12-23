// The stuff the old story is made of: carved stone that can wake up. Every figure, hill and wall of the opening wears this one material.
//   stone({pattern, a, b, ...}) -> MeshStandardMaterial with .u (its dials)      wake dials: u.life 0..1, u.wave (x,y,z,radius) spreads life from a point, u.waveC colour of the edge
//   carve(material, {...}) turns a finished creature or person material into stone that remembers its colours
import * as THREE from 'three';

export const CLOCK = { value: 0 };                                                          // film time, shared by everything
export const NOISE = /* glsl */`
float fH(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float fN(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(fH(i),fH(i+vec3(1,0,0)),f.x),mix(fH(i+vec3(0,1,0)),fH(i+vec3(1,1,0)),f.x),f.y),mix(mix(fH(i+vec3(0,0,1)),fH(i+vec3(1,0,1)),f.x),mix(fH(i+vec3(0,1,1)),fH(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fF(vec3 p){ return fN(p)*.55+fN(p*2.13+3.1)*.3+fN(p*4.4+7.)*.15; }`;

const HEAD_V = `varying vec3 vSP; varying vec3 vSW; varying vec2 vST; uniform float uSc;`;
const HEAD_F = /* glsl */`varying vec3 vSP; varying vec3 vSW; varying vec2 vST; uniform float uLife,uTone,uBump,uGrain,uWaveN,uGoldK,uPaintK,uGone,uLine,uCarve,uEmK,uDust; uniform vec4 uWave,uGlow,uLit; uniform vec3 uStA,uStB,uWaveC,uGold,uGoneC; uniform vec4 uRing; uniform float uFT;
${NOISE}
float fLife,fEdge,fGoldM,fHi,fGoneE;
/** The hand of the carver: how high the surface stands at this point, in metres. */
float fHeight(vec3 P, float px, float lum){
  float h=0.; float k1=1.-smoothstep(.02,.09,px), k2=1.-smoothstep(.006,.03,px);
  h+=fF(P*3.)*.016; if(k1>0.) { float c=fN(vec3(dot(P,vec3(3.1,1.7,2.3)),dot(P,vec3(-2.6,19.,5.2)),dot(P,vec3(7.,3.,-4.)))); h+=c*.0075*k1; } if(k2>0.) h+=fN(P*46.)*.0022*k2;
  h*=uGrain; h+=lum*uCarve;
  #if PATTERN==1
  { vec2 q=vST-uRing.xy; float r=length(q),a=atan(q.y,q.x); float w=uRing.z; float f=r/w+(fN(vec3(q*.35/w,1.))-.5)*.9; float id=floor(f); float g=1.-abs(fract(f)-.5)*2.; float dash=fN(vec3(a*(9.+id*1.3)*.8,id*3.7,2.)); float d=smoothstep(.0,.55,g)*(.45+.75*smoothstep(.22,.5,dash)); h+=d*uRing.w*(1.-smoothstep(.3,.9,px/w)); }
  #elif PATTERN==2
  { float w=uRing.z; float f=vST.y/w+(fN(vec3(vST*.22/w,3.))-.5)*1.5; float g=1.-abs(fract(f)-.5)*2.; float dash=fN(vec3(vST.x*1.3/w*.12,floor(f)*5.1,4.)); h+=smoothstep(.05,.6,g)*(.35+.8*smoothstep(.2,.55,dash))*uRing.w*(1.-smoothstep(.3,.9,px/w)); }
  #elif PATTERN==3
  { vec2 s=uRing.xy; vec2 q=vST/s; float row=floor(q.y); q.x+=.5*mod(row,2.)+fH(vec3(row,2.,5.))*.3; vec2 c=floor(q); vec2 e=abs(fract(q)-.5); vec2 m=smoothstep(vec2(.5),vec2(.5)-uRing.z/s,e); h+=(m.x*m.y+(fH(vec3(c,3.))-.5)*.7)*uRing.w; }
  #endif
  return h; }`;

const COLOUR = /* glsl */`
{ float px=max(length(fwidth(vSP)),1e-5); float n1=fF(vSP*1.7+4.),n2=fN(vSP*9.),n3=fN(vSP*31.); fLife=uLife; fEdge=0.;
  if(uWave.w>0.){ float q=distance(vSW,uWave.xyz)+(fF(vSW*2.6)-.5)*uWaveN*1.4; fLife=max(fLife,1.-smoothstep(uWave.w-uWaveN*.35,uWave.w,q)); float e=(q-uWave.w)/(uWaveN*.3); fEdge=exp(-e*e)*step(.001,uWave.w); }
  fGoneE=0.; if(uGone>.001){ float g=fF(vSP*3.3)*.8+fN(vSP*13.)*.2-uGone*1.05+.06; if(g<0.) discard; fGoneE=1.-smoothstep(0.,.07,g); }
  vec3 paint=diffuseColor.rgb; float lum=dot(paint,vec3(.3,.59,.11)); lum=sqrt(max(lum,0.));
  vec3 st=mix(uStA,uStB,smoothstep(.30,.66,n1)); st*=.80+.24*n2+.16*n3*(1.-smoothstep(.01,.05,px)); st*=mix(1.,.38+1.05*lum,uTone);
  fGoldM=0.;
  #ifdef USE_EMISSIVEMAP
  { vec3 em=texture2D(emissiveMap,vEmissiveMapUv).rgb; fGoldM=smoothstep(.05,.35,max(em.r,max(em.g,em.b)))*uGoldK; }
  #endif
  fHi=fHeight(vSP,px,lum);
  #if PATTERN==1
  { vec2 q=vST-uRing.xy; float id=floor(length(q)/uRing.z+(fN(vec3(q*.35/uRing.z,1.))-.5)*.9); float gl=step(.80,fH(vec3(id,9.,1.)))*uGoldK; fGoldM=max(fGoldM,gl*(.45+.55*smoothstep(.3,.6,n2+n1*.5))); }
  #endif
  st=mix(st,uGold*(.7+.5*n2),fGoldM);
  float cav=clamp(fHi*uLine,-.6,1.); st*=.72+.5*cav;
  diffuseColor.rgb=mix(st,paint*uPaintK,fLife); }`;

const BUMP = /* glsl */`
{ vec3 S=-vViewPosition; vec3 sx=dFdx(S),sy=dFdy(S); vec2 dh=vec2(dFdx(fHi),dFdy(fHi))*uBump*(1.-fLife); vec3 r1=cross(sy,normal),r2=cross(normal,sx); float det=dot(sx,r1)*faceDirection; vec3 g=sign(det)*(dh.x*r1+dh.y*r2); normal=normalize(abs(det)*normal-g);
  float up=(vec4(normal,0.)*viewMatrix).y; diffuseColor.rgb=mix(diffuseColor.rgb,mix(diffuseColor.rgb,uStB*1.25,.55),smoothstep(.35,.95,up)*uDust*(1.-fLife)); }`;

const GLOW = /* glsl */`
#include <emissivemap_fragment>
{ float fr=pow(1.-saturate(abs(dot(normalize(vViewPosition),normal))),2.4); totalEmissiveRadiance*=fLife*uEmK; totalEmissiveRadiance+=uGold*fGoldM*(1.-fLife)*uGlow.a*.8; totalEmissiveRadiance+=uWaveC*fEdge*3.2; totalEmissiveRadiance+=uGlow.rgb*uGlow.a*(.04+fr); totalEmissiveRadiance+=uGoneC*fGoneE*4.; }`;
const LIT = /* glsl */`{ float fr=pow(1.-saturate(abs(dot(normalize(vViewPosition),normal))),1.5); vec3 L=mix(uLit.rgb,vec3(1.),.35+.45*fr)*(1.5+1.6*fr+.5*sin(vSW.y*5.-uFT*9.+fN(vSW*3.)*5.)); outgoingLight=mix(outgoingLight,L,uLit.a); }
#include <opaque_fragment>`;

/** The film stage lies outside the world: clouds and hills of the world throw no shadow on it. */
export const indoors = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replace(/directLight\.color \*= rwSun[^\n]*\n/, '')); };
const c3 = (c) => new THREE.Color(c);
/** All dials of the stone. */
export function dials(o = {}) {
  const v = (x) => ({ value: x }), R = o.ring || [0, 0, 0.5, 0.05];
  return { uSc: v(o.scale ?? 1), uLife: v(o.life ?? 0), uTone: v(o.tone ?? 0), uBump: v(o.bump ?? 1), uGrain: v(o.grain ?? 1), uWaveN: v(o.waveN ?? 0.5), uGoldK: v(o.gold ?? 0), uPaintK: v(o.paint ?? 1), uGone: v(0), uLine: v(o.line ?? 14), uCarve: v(o.carve ?? 0), uEmK: v(o.em ?? 1), uDust: v(o.dust ?? 0.5), uFT: CLOCK,
    uWave: v(new THREE.Vector4(0, 0, 0, 0)), uGlow: v(new THREE.Vector4(1, 1, 1, 0)), uLit: v(new THREE.Vector4(1, 1, 1, 0)), uStA: v(c3(o.a ?? '#6b6258')), uStB: v(c3(o.b ?? '#a3937d')), uWaveC: v(c3(o.waveC ?? '#ffd27a')), uGold: v(c3(o.goldC ?? '#d9a24a')), uGoneC: v(c3('#ffb35a')), uRing: v(new THREE.Vector4(...R)) };
}
const PAT = { none: 0, rings: 1, lines: 2, blocks: 3 };
export function carve(m, o = {}) {
  const u = o.u || dials(o), P = PAT[o.pattern || 'none']; m.u = u;
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + HEAD_V).replace('#include <project_vertex>', '#include <project_vertex>\nvSP=position*uSc;\n#ifdef USE_INSTANCING\n vSP+=instanceMatrix[3].xyz*1.7; vSW=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;\n#else\n vSW=(modelMatrix*vec4(transformed,1.)).xyz;\n#endif\n' + (P ? 'vST=uv;' : 'vST=vec2(0.);'));
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n#define PATTERN ' + P + '\n').replace('void main() {', HEAD_F + '\nvoid main() {').replace('#include <color_fragment>', '#include <color_fragment>\n' + COLOUR)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(mix(.92,.42,fGoldM),roughnessFactor,fLife);').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor=mix(fGoldM*.55,metalnessFactor,fLife);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + BUMP).replace('#include <emissivemap_fragment>', GLOW).replace('#include <opaque_fragment>', LIT);
  };
  const more = m.onBeforeCompile; m.onBeforeCompile = (s) => { more(s); indoors(s); }; m.customProgramCacheKey = () => 'film-stone-' + P; return m;
}
/** Plain carved stone for hills, walls, buildings and props. */
export function stone(o = {}) { const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.92, metalness: 0, side: o.side ?? THREE.FrontSide }); return carve(m, o); }

/** Sets a group of materials at once: set(mats, {life: 1, wave: [x,y,z,r]}) */
export function dial(mats, o) {
  for (const m of mats) { const u = m.u; if (!u) continue; for (const k in o) { const x = o[k], q = u['u' + k[0].toUpperCase() + k.slice(1)]; if (!q) continue; if (Array.isArray(x)) q.value.set(...x); else if (typeof x === 'string') q.value.set(x); else if (x?.isColor) q.value.copy(x); else q.value = x; } }
}
/** Glow and light need a colour and a strength together. */
export const tint = (vec4, color, a) => { T.set(color); vec4.set(T.r, T.g, T.b, a); };
const T = new THREE.Color();
