// Shared GPU state of the world: one set of uniforms, the GLSL every world material has in common, and full-screen passes.
import * as THREE from 'three';
import { WORLD, HALO } from './layout.js';

export const G = {
  uTime: { value: 0 }, uWorld: { value: WORLD }, uCam: { value: new THREE.Vector3() }, uPlayer: { value: new THREE.Vector4() },
  uSunDir: { value: new THREE.Vector3(0, 1, 0) }, uSunCol: { value: new THREE.Color() }, uTrueSun: { value: new THREE.Vector3(0, 1, 0) },
  uZen: { value: new THREE.Color() }, uMid: { value: new THREE.Color() }, uHor: { value: new THREE.Color() }, uBack: { value: new THREE.Color() }, uGlowCol: { value: new THREE.Color() }, uAmb: { value: new THREE.Color() },
  uNight: { value: 0 }, uCover: { value: 0.45 }, uDark: { value: 0 }, uWind: { value: new THREE.Vector3(1, 0.4, 1) },
  uHeight: { value: null }, uHeightN: { value: 2048 }, uField: { value: null }, uNrm: { value: null }, uCtrl1: { value: null }, uCtrl2: { value: null }, uId: { value: null }, uNoise: { value: null },
  uPalA: { value: null }, uPalB: { value: null }, uPalR: { value: null }, uTex: { value: null },
  uShade: { value: null }, uSkyMap: { value: null }, uIsles: { value: [] },
  uFog: { value: new THREE.Vector4(1, 1, 0, 0) }, uFogTint: { value: new THREE.Color(1, 1, 1) }, uWet: { value: 0 }, uSnowfall: { value: 0 }, uCave: { value: 0 }, uSub: { value: 0 }, uVeil: { value: new THREE.Vector4(1, 1, 1, 0) }, uFlash: { value: 0 }, uMist: { value: new THREE.Vector4(18, 0, 9, 0) },
  // weather of the calendar: what lies on the land (colour, how much) and its kind, waves of wind in the grass, banks of fog (how much, height, size, drift) and their colour, curtains far off (how much, streaks, turn, height), rainbow (middle, how much), ring round the sun, shimmering air
  // uFront: ceiling of rolling ash, towering storm cloud, turn towards the volcano or the tower, how near the curtains stand (1 = far); uGlim: light inside the tower (turn, height, strength); uGale: sheets of sand or snow that fly past
  uFilm: { value: new THREE.Vector4(1, 1, 1, 0) }, uFilmK: { value: 0 }, uGust: { value: 0 }, uBank: { value: new THREE.Vector4(0, 9, 90, 0) }, uBankC: { value: new THREE.Color(1, 1, 1) }, uWall: { value: new THREE.Vector4(0, 1, 0, 600) }, uBow: { value: new THREE.Vector4(0, 1, 0, 0) }, uHalo: { value: 0 }, uHeat: { value: 0 }, uFront: { value: new THREE.Vector4(0, 0, 0, 1) }, uGlim: { value: new THREE.Vector3(0, 0.2, 0) }, uGale: { value: 0 }, uVale: { value: null }, uCloud: { value: new THREE.Vector4(0.4, 560, 0.3, 720) }, uCloudT: { value: new THREE.Color(1, 1, 1) },
};
// Values the shared light chunk needs, packed in a plain array so that every material of the whole game sees the same live copy.
//  0 sun direction, on | 1 cover, night, time, world size | 2 cave, lamps on, -, - | 3..5 near box, 6..8 middle box, 9..11 far box (three rows of a matrix each)
//  12..14 where the boxes lie on the shadow sheet | 15 1 / half width of the boxes, ready | 16 sky map: middle x z, 1 / half width, height 0 | 17 the same for the lamp map
//  18 light from the top of the sky, strength of the sky map | 19 from the side of the sun | 20 from the other side | 21 thrown back by the ground
//  22..24 box round a giant, 25 where it lies on the sheet, 26 1 / half width, on
export const RWN = 28, SHARED = new Float32Array(RWN * 4);

export const GLSL_COMMON = /* glsl */`
#ifndef RW_COMMON
#define RW_COMMON
uniform float uTime, uWorld, uNight, uCover, uDark, uHeightN, uWet, uSnowfall, uCave, uFlash;
uniform vec3 uCam, uSunDir, uSunCol, uTrueSun, uZen, uMid, uHor, uBack, uGlowCol, uAmb, uWind, uFogTint;
uniform vec4 uPlayer, uFog, uMist, uFilm; uniform float uFilmK, uGust; uniform sampler2D uVale;
uniform highp sampler2D uHeight; uniform highp sampler2D uField; uniform sampler2D uNrm, uCtrl1, uCtrl2, uNoise, uSkyMap; uniform highp sampler2D uShade;
vec2 wuv(vec2 xz){ return xz/uWorld+.5; }
// Exact height, the same smooth surface as heightAt() on the CPU
float Hx(vec2 xz){
  vec2 p=clamp(wuv(xz),.0005,.9995)*uHeightN; vec2 b=floor(p); vec2 t=p-b-.5; ivec2 i=ivec2(b);
  vec2 w0=.5*(.5-t)*(.5-t), w1=.75-t*t, w2=.5*(.5+t)*(.5+t);
  #define TF(a,c) texelFetch(uHeight,i+ivec2(a,c),0).r
  return (TF(-1,-1)*w0.x+TF(0,-1)*w1.x+TF(1,-1)*w2.x)*w0.y+(TF(-1,0)*w0.x+TF(0,0)*w1.x+TF(1,0)*w2.x)*w1.y+(TF(-1,1)*w0.x+TF(0,1)*w1.x+TF(1,1)*w2.x)*w2.y;
}
// Coarser copies of the land for far triangles
float Hb(vec2 xz,int l){
  float n=uHeightN/float(1<<l); vec2 p=clamp(wuv(xz),0.,.9999)*n-.5; vec2 f=fract(p); ivec2 i=ivec2(floor(p)),m=ivec2(int(n)-1);
  return mix(mix(texelFetch(uHeight,clamp(i,ivec2(0),m),l).r,texelFetch(uHeight,clamp(i+ivec2(1,0),ivec2(0),m),l).r,f.x),mix(texelFetch(uHeight,clamp(i+ivec2(0,1),ivec2(0),m),l).r,texelFetch(uHeight,clamp(i+ivec2(1,1),ivec2(0),m),l).r,f.x),f.y);
}
float Hf(vec2 xz){ return textureLod(uField,wuv(xz),0.).r; }
vec4 Nt(vec2 xz){ return texture2D(uNrm,wuv(xz)); }
vec3 Nd(vec4 t){ vec2 n=t.xy*2.-1.; return vec3(n.x,sqrt(max(1.-dot(n,n),.0025)),n.y); }
vec3 Nf(vec2 xz){ return Nd(textureLod(uNrm,wuv(xz),0.)); }
float hash12(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
vec2 skyUV(vec3 d){ return vec2(atan(d.z,d.x)*.15915494+.5, sqrt(clamp(d.y,0.,1.))*.985+.008); }
// four colours: the horizon under the sun, the horizon across from it, the band above, and the top. At dusk the shade of the earth rises on the far side with a rosy belt over it.
vec3 skyBase(vec3 d){ float y=max(d.y,0.),a=dot(normalize(d.xz+vec2(1e-5,0.)),normalize(uTrueSun.xz+vec2(1e-5,0.)))*.5+.5,lo=smoothstep(.34,.0,uTrueSun.y)*smoothstep(-.20,-.02,uTrueSun.y); vec3 h=mix(uBack,uHor,smoothstep(.0,.85,a));
  vec3 c=mix(mix(h,uMid,1.-exp(-y*7.)),uZen,1.-exp(-y*y*3.6-y*.5)); float b=(1.-a)*lo; c=mix(c,vec3(.80,.40,.46)*dot(uMid,vec3(.6,.8,.5)),b*exp(-pow((y-.17)/.09,2.))*.62); return mix(c,vec3(.20,.27,.46)*dot(uMid,vec3(.6,.7,.4)),b*smoothstep(.12,.01,y)*.62); }
vec3 skyClear(vec3 d){ float mu=max(dot(d,uTrueSun),0.); return skyBase(d)+uGlowCol*(pow(mu,3.5)*.16+pow(mu,12.)*.16+pow(mu,60.)*.22); }
vec3 skyAt(vec3 d){ return textureLod(uSkyMap,skyUV(d),0.).rgb; }
// uShade.r holds, for each spot on the map, the height above which the sun is visible.
float cloudSun(vec3 p){ vec2 q=p.xz-uSunDir.xz*(p.y/max(uSunDir.y,.12)); float c=textureLod(uNoise,q*.00042+uTime*.0009,0.).r*.65+textureLod(uNoise,q*.0013-uTime*.0013,0.).r*.35; return mix(1.,.40,smoothstep(.62-uCover*.34,.80-uCover*.22,c)*(1.-uNight)); }
float terrainSun(vec3 p){ vec2 s=textureLod(uShade,wuv(p.xz),0.).rg; return smoothstep(-s.g,s.g*1.6+.6,p.y-s.r)*cloudSun(p); }
#endif
`;

// ---- Shadows of things (see shade.js), used by the lit materials and by the light in the air ----
const TAPS = [[-0.326, -0.406], [-0.840, -0.074], [-0.696, 0.457], [-0.203, 0.621], [0.962, -0.195], [0.473, -0.480], [0.519, 0.767], [0.185, -0.893], [0.507, 0.064], [0.896, 0.412], [-0.322, -0.933], [-0.792, -0.598]];
export const CAST_GLSL = /* glsl */`
uniform highp sampler2DShadow rwFar; uniform highp vec4 rwW[${RWN}];
vec3 rwBox(int i,vec4 p){ return vec3(dot(rwW[i],p),dot(rwW[i+1],p),dot(rwW[i+2],p)); }
float rwTap(vec3 q,vec4 r){ return textureLod(rwFar,vec3(q.xy*r.zw+r.xy,q.z),0.); }
// one quick look at the sun, for light shafts and water
float rwRay(vec3 p){ if(rwW[15].w<.5) return 1.; vec4 P=vec4(p,1.); vec3 q=rwBox(6,P); if(max(abs(q.x),abs(q.y))<.97) return rwTap(q,rwW[13]); q=rwBox(9,P); return max(abs(q.x),abs(q.y))<.97?rwTap(q,rwW[14]):1.; }
`;
// ---- Every lit material in the game (plants, people, houses, creatures) gets mountain shadows, cloud shadows, shadows of far things, light from the sky and the ground, and lamp light.
const LIT_PARS = (q) => /* glsl */`
#ifndef RW_LIT
#define RW_LIT
#ifdef RW_COMMON
#define rwShade uShade
#define rwNoise uNoise
#else
uniform highp sampler2D rwShade; uniform sampler2D rwNoise;
#endif
uniform highp sampler2D rwSky,rwLamp;
${CAST_GLSL}
#ifndef RW_LEAF
#define RW_LEAF .05
#if defined(STANDARD) && !defined(RW_COMMON) // houses, creatures, people and things, but no ground and no plants
#define RW_FLAT
#endif
#endif
const vec2 RWD[${q.taps}]=vec2[${q.taps}](${TAPS.slice(0, q.taps).map((t) => `vec2(${t[0].toFixed(3)},${t[1].toFixed(3)})`).join(',')});
float rwPcf(vec3 c,vec4 r,float rad,mat2 M){ float s=0.; for(int i=0;i<${q.taps};i++) s+=rwTap(vec3(c.xy+M*RWD[i]*rad,c.z),r); return s*${(1 / q.taps).toFixed(5)}; }
// The near box is sharp where the thing stands close to its shadow and soft where it is far away. The middle and the far box take over with distance, and bring the long evening shadows of things outside the near box.
float rwCast(vec3 p,vec3 n){ if(rwW[15].w<.5) return 1.; vec3 L=rwW[0].xyz; ${q.taps > 5 ? 'float a=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831853; mat2 M=mat2(cos(a),sin(a),-sin(a),cos(a));' : 'const mat2 M=mat2(1.);'}
  float lf=RW_LEAF; const vec3 tx=vec3(${q.boxes.map((b) => (b[1] * 2 / b[0]).toFixed(3)).join(',')}); // metres per spot of the sheet. A look r metres wide needs the point r metres off its own surface, or slanting walls shade themselves
  vec3 c=rwBox(3,vec4(p+L*lf,1.)); float m=max(abs(c.x),abs(c.y)),k=smoothstep(.82,.98,m),j=smoothstep(.62,.80,m),s=1.; bool f=c.z>1.||c.z<0.; if(f){ k=1.; j=1.; }
  if(k<1.){ float r=${q.taps > 5 ? '.045' : '.060'}; ${q.taps > 5 ? `{ vec3 e=vec3(c.xy,c.z+dot(rwW[5].xyz,L)*3.); float b=0.; for(int i=0;i<4;i++) b+=rwTap(vec3(e.xy+M*RWD[i*2]*.34*rwW[15].x,e.z),rwW[12]); r=mix(.32,r,b*.25); }` : ''} s=mix(rwPcf(rwBox(3,vec4(p+n*(r+tx.x)+L*lf,1.)),rwW[12],r*rwW[15].x,M),1.,k); }
  if((k>0.||L.y<.62)&&s>.01){ c=rwBox(6,vec4(p+n*(.42+tx.y)+L*mix(10.,max(.7,lf*1.5),j),1.)); m=max(abs(c.x),abs(c.y)); k=smoothstep(.86,.98,m); if(k<1.) s=min(s,mix(rwPcf(c,rwW[13],.42*rwW[15].y,M),1.,k));
    if(k>0.||L.y<.3){ c=rwBox(9,vec4(p+n*(1.1+tx.z)+L*mix(60.,max(1.8,lf*2.),smoothstep(.72,.86,m)),1.)); m=max(abs(c.x),abs(c.y)); k=smoothstep(.88,.99,m); if(k<1.) s=min(s,mix(rwPcf(c,rwW[14],1.1*rwW[15].z,M),1.,k)); } }
  if(rwW[26].y>.5&&s>.01){ c=rwBox(22,vec4(p+n*.28+L*.35,1.)); m=max(abs(c.x),abs(c.y)); if(m<.97&&c.z<1.&&c.z>0.) s=min(s,rwPcf(c,rwW[25],.20*rwW[26].x,M)); }
  return s; }
// The Halo is far bigger than the shadow box round the player, so its shadow is worked out from its shape: a standing ring, 230 m in radius, with the missing piece at the upper right.
float rwHalo(vec3 p){ vec3 L=rwW[0].xyz; float t=(${(HALO.z - 150).toFixed(1)}-p.z)/L.z; if(t*abs(L.z)<14.5||t>4000.) return 1.; vec2 q=p.xy+L.xy*t-vec2(${HALO.x.toFixed(1)},${(HALO.h + 188).toFixed(1)}); float r=length(q),w=17.+14.*abs(dot(q/max(r,1.),L.xy/L.z)),e=1.+t*.006,k=smoothstep(w-e,w+e,abs(r-230.)); if(k<1.){ float a=atan(q.x,q.y); k=max(k,smoothstep(.41,.43+e*.002,a)*smoothstep(1.03,1.01-e*.002,a)); } return k; }
float rwSun(vec3 p,vec3 nv,vec3 ng){ if(rwW[0].w<.5) return 1.;
  float g=1.;
  #ifdef RW_FLAT
  ng*=dot(ng,nv)<0.?-1.:1.; /* two-sided sheets may be wound the other way */ nv=ng; g=smoothstep(-.02,.12,dot(inverseTransformDirection(ng,viewMatrix),rwW[0].xyz)); if(g<=0.) return 0.; // a wall that turns away from the sun gets none, also not on the bumps of its plaster
  #endif
  vec2 u=p.xz/rwW[1].w+.5; vec2 s=textureLod(rwShade,u,0.).rg; float v=smoothstep(-s.g,s.g*1.6+.6,p.y-s.r)*rwHalo(p); if(v<.004) return 0.;
  vec2 q=p.xz-rwW[0].xz*(p.y/max(rwW[0].y,.12)); float c=textureLod(rwNoise,q*.00042+rwW[1].z*.0009,0.).r*.65+textureLod(rwNoise,q*.0013-rwW[1].z*.0013,0.).r*.35; v*=mix(1.,.36,smoothstep(.62-rwW[1].x*.34,.80-rwW[1].x*.22,c)*(1.-rwW[1].y)); return g*(receiveShadow?v*rwCast(p,inverseTransformDirection(nv,viewMatrix)):v); }
// How much of the sky is hidden by what stands around: 0 on open land, 1 under a roof or a dense crown.
float rwOcc(vec3 p){ vec2 q=(p.xz-rwW[16].xy)*rwW[16].z; float e=max(abs(q.x),abs(q.y)); if(e>1.) return 0.; vec2 h=textureLod(rwSky,q*.5+.5,0.).rg+rwW[16].w-p.y; return ((1.-exp(-max(h.x,0.)*.55))*.62+(1.-exp(-max(h.y,0.)*.16))*.38)*(1.-smoothstep(.8,1.,e))*rwW[18].w; }
vec3 rwLamps(vec3 p,vec3 N){
  #ifndef RW_BAKED
  if(rwW[2].y>.01){ vec2 q=(p.xz-rwW[17].xy)*rwW[17].z; float e=max(abs(q.x),abs(q.y)); if(e<1.){ q=q*.5+.5; vec4 t=textureLod(rwLamp,q,0.); float l=(t.r+t.g+t.b)/3.; if(l>.001){ float h=t.a/l+rwW[17].w-p.y; vec3 a=textureLod(rwLamp,q+vec2(.0078,0.),0.).rgb,b=textureLod(rwLamp,q+vec2(0.,.0078),0.).rgb; vec2 g=(vec2(a.r+a.g+a.b,b.r+b.g+b.b)/3.-l)/l;
    vec3 D=normalize(vec3(g.x*4.,clamp(h,-5.,5.)*.6,g.y*4.)+1e-4); return t.rgb*(clamp(dot(N,D)*.62+.38,0.,1.)*(1.-smoothstep(.85,1.,e))*rwW[2].y/(1.+h*h*.045)); } } }
  #endif
  return vec3(0.); }
// Light that comes from everywhere: blue from the top, the colour of the horizon from the sides (warmer towards the sun), the colour of the ground from below.
// Creatures, people and things also get a thin edge of sky light, so that they stand out against a dark background; it is widest towards the moon or the low sun and gone under a roof.
vec3 rwEdge=vec3(0.);
vec3 rwAmb(vec3 nv,vec3 p,vec3 old){ if(rwW[0].w<.5) return old; vec3 N=inverseTransformDirection(nv,viewMatrix); float u=.5+.5*N.y,t=u*u,b=pow(1.-u,1.6),s=1.-t-b,f=.5+.5*dot(N.xz,normalize(rwW[0].xz+vec2(1e-4,0.))),o=rwOcc(p);
  float see=1.;
  #if defined(RW_FLAT) && !defined(RW_BAKED)
  see+=.45*rwW[1].y; // eyes find living things first, also by night
  #ifndef RW_NOEDGE // a material that draws its own edge light sets this define
  { float e=smoothstep(.42,1.,1.-abs(dot(N,normalize(cameraPosition-p)))),ni=rwW[1].y,lo=smoothstep(.45,.06,rwW[0].y)*(1.-ni); float ms=smoothstep(-.4,.7,dot(N,rwW[0].xyz)); rwEdge=(rwW[18].rgb*(.5+.5*N.y)+rwW[19].rgb*lo*.6)*(e*e*(.30+.70*ms)*(.08+.26*lo+.62*ni)*(1.-.7*o))+vec3(.24,.36,.62)*(ni*ms*mix(e*e,e,.5)*(1.-.75*o)); }
  #endif
  #endif
  return ((rwW[18].rgb*t+mix(rwW[20].rgb,rwW[19].rgb,f*f*(3.-2.*f))*s)*(1.-.60*o)+rwW[21].rgb*(b*(1.-.4*o)+.10*o))*see+rwLamps(p,N); }
#endif
`;
const lateTexture = () => { const t = new THREE.DataTexture(new Uint8Array([128, 128, 128, 255]), 1, 1); t.needsUpdate = true; return t; };
/** Call once before any material is compiled. `shade` and `noise` are the real textures, `sh` the maps of shade.js; marking them keeps three.js from copying them. */
export function installLight(shade, noise, sh, q) {
  const C = THREE.ShaderChunk; if (C.lights_pars_begin.includes('RW_LIT')) return; const T = { rwShade: shade, rwNoise: noise, rwFar: sh.map, rwSky: sh.sky.texture, rwLamp: sh.lamp.texture };
  for (const t of Object.values(T)) Object.defineProperty(t, 'isTexture', { value: false }); // handled by reference in UniformsUtils.clone
  C.lights_pars_begin += LIT_PARS(q); const at = 'cameraPosition + ( vec4( - vViewPosition, 0.0 ) * viewMatrix ).xyz', put = (a, b) => { if (!C.lights_fragment_begin.includes(a)) console.error('light: three.js has changed, not found: ' + a); C.lights_fragment_begin = C.lights_fragment_begin.replace(a, b); };
  put('getDirectionalLightInfo( directionalLight, directLight );', `getDirectionalLightInfo( directionalLight, directLight );\n#if UNROLLED_LOOP_INDEX < 1\n directLight.color *= rwSun( ${at}, geometryNormal, nonPerturbedNormal );\n#endif`);
  put('irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );', `#if UNROLLED_LOOP_INDEX < 1\n irradiance += rwAmb( geometryNormal, ${at}, getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal ) );\n#else\n irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );\n#endif`);
  C.lights_fragment_begin += '\n#if NUM_HEMI_LIGHTS > 0 && defined( RE_IndirectDiffuse )\n reflectedLight.directDiffuse += rwEdge;\n#endif\n';
  for (const k of ['standard', 'physical', 'lambert', 'phong', 'toon']) { const u = THREE.ShaderLib[k].uniforms; for (const n in T) u[n] = { value: T[n] }; u.rwW = { value: SHARED }; }
}
export { lateTexture };

/** Extend a built-in lit material with the world uniforms and optional GLSL snippets. */
export function patch(mat, o = {}) {
  mat.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, G, o.uniforms || {});
    let v = s.vertexShader, f = s.fragmentShader;
    v = v.replace('#include <common>', `#include <common>\n${GLSL_COMMON}\nvarying vec3 vWPos;\n${o.vHead || ''}`);
    if (o.normal) v = v.replace('#include <beginnormal_vertex>', o.normal);
    if (o.begin) v = v.replace('#include <begin_vertex>', o.begin);
    if (o.afterBegin) v = v.replace('#include <begin_vertex>', `#include <begin_vertex>\n${o.afterBegin}`);
    v = v.replace('#include <project_vertex>', `#include <project_vertex>
      { vec4 wp_=vec4(transformed,1.);
      #ifdef USE_INSTANCING
        wp_=instanceMatrix*wp_;
      #endif
        vWPos=(modelMatrix*wp_).xyz; ${o.vTail || ''} }`);
    f = f.replace('#include <common>', `#include <common>\n${GLSL_COMMON}\nvarying vec3 vWPos;\n${o.fHead || ''}`);
    if (o.clip) f = f.replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>\n${o.clip}`);
    if (o.color) f = f.replace('#include <color_fragment>', `#include <color_fragment>\n${o.color}`);
    if (o.rough) f = f.replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\n${o.rough}`);
    if (o.fNormal) f = f.replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n${o.fNormal}`);
    if (o.emissive) f = f.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n${o.emissive}`);
    if (o.ao) f = f.replace('#include <aomap_fragment>', `#include <aomap_fragment>\n${o.ao}`);
    if (o.end) f = f.replace('#include <opaque_fragment>', `${o.end}\n#include <opaque_fragment>`);
    s.vertexShader = v; s.fragmentShader = f; mat.userData.shader = s;
  };
  mat.customProgramCacheKey = () => o.key || 'rw';
  return mat;
}

// ---- Full-screen passes ------------------------------------------------------------------
const tri = new THREE.BufferGeometry();
tri.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
export class Pass {
  constructor(frag, uniforms = {}, opts = {}) {
    this.mat = new THREE.ShaderMaterial({
      uniforms: { ...G, ...uniforms }, depthTest: false, depthWrite: false, toneMapped: false, ...opts,
      vertexShader: 'varying vec2 vUv; void main(){ vUv=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }',
      fragmentShader: `precision highp float; precision highp sampler2DArray; varying vec2 vUv;\n${GLSL_COMMON}\n${frag}`,
    });
    this.scene = new THREE.Scene(); const m = new THREE.Mesh(tri, this.mat); m.frustumCulled = false; this.scene.add(m); this.u = this.mat.uniforms;
  }
  render(r, target, layer = 0) { const old = r.getRenderTarget(), ac = r.autoClear; r.autoClear = false; r.setRenderTarget(target || null, layer); r.render(this.scene, quadCam); r.setRenderTarget(old); r.autoClear = ac; }
  dispose() { this.mat.dispose(); }
}

/** Nested square rings around the camera that double in size: detail near, coverage far. Used by the sea. */
export function clipGeometry(n, levels) {
  const pos = [], idx = []; const half = n / 2, hole = n / 4 - 3;
  for (let l = 0; l < levels; l++) {
    const base = pos.length / 3;
    for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) pos.push(i - half, l, j - half);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const x = i - half, z = j - half;
      if (l > 0 && x >= -hole && x < hole && z >= -hole && z < hole) continue;
      const a = base + j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; idx.push(a, c, b, b, c, d);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
  return g;
}
export const CLIP_GLSL = /* glsl */`
uniform float uS0,uHalf;
vec2 clipXZ(vec3 g){
  float s=uS0*exp2(g.y); vec2 c=floor(uCam.xz/(2.*s))*2.*s; vec2 w=c+g.xz*s;
  vec2 dd=abs(w-uCam.xz); float e=(uHalf-3.)*s; float m=clamp((max(dd.x,dd.y)-e*.7)/(e*.28),0.,1.);
  return w-fract(g.xz*.5)*2.*s*m;
}`;
