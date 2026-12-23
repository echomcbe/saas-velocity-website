// Shared GPU state of the world: one set of uniforms, the GLSL every world material has in common, and full-screen passes.
import * as THREE from 'three';
import { HALO } from './layout.js';
import { WORLD } from './layout.js';

export const G = {
  uTime: { value: 0 }, uWorld: { value: WORLD }, uCam: { value: new THREE.Vector3() }, uPlayer: { value: new THREE.Vector4() },
  uSunDir: { value: new THREE.Vector3(0, 1, 0) }, uSunCol: { value: new THREE.Color() }, uTrueSun: { value: new THREE.Vector3(0, 1, 0) },
  uZen: { value: new THREE.Color() }, uHor: { value: new THREE.Color() }, uGlowCol: { value: new THREE.Color() }, uAmb: { value: new THREE.Color() },
  uNight: { value: 0 }, uCover: { value: 0.45 }, uDark: { value: 0 }, uWind: { value: new THREE.Vector3(1, 0.4, 1) },
  uHeight: { value: null }, uHeightN: { value: 2048 }, uField: { value: null }, uNrm: { value: null }, uCtrl1: { value: null }, uCtrl2: { value: null }, uId: { value: null }, uNoise: { value: null },
  uPalA: { value: null }, uPalB: { value: null }, uPalR: { value: null }, uTex: { value: null },
  uShade: { value: null }, uSkyMap: { value: null }, uIsles: { value: [] },
  uFog: { value: new THREE.Vector4(1, 1, 0, 0) }, uFogTint: { value: new THREE.Color(1, 1, 1) }, uWet: { value: 0 }, uSnowfall: { value: 0 }, uCave: { value: 0 }, uSub: { value: 0 }, uVeil: { value: new THREE.Vector4(1, 1, 1, 0) }, uFlash: { value: 0 },
};
// Values the shared light chunk needs, packed in a plain array so that every material of the whole game sees the same live copy.
export const SHARED = new Float32Array(12); // sun direction xyz, on | cover, night, time, world size | cave, -, -, -

export const GLSL_COMMON = /* glsl */`
#ifndef RW_COMMON
#define RW_COMMON
uniform float uTime, uWorld, uNight, uCover, uDark, uHeightN, uWet, uSnowfall, uCave, uFlash;
uniform vec3 uCam, uSunDir, uSunCol, uTrueSun, uZen, uHor, uGlowCol, uAmb, uWind, uFogTint;
uniform vec4 uPlayer, uFog;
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
vec3 skyClear(vec3 d){ float y=max(d.y,0.),mu=max(dot(d,uTrueSun),0.); return mix(uHor,uZen,1.-exp(-y*4.4))+uGlowCol*(pow(mu,5.)*.22+pow(mu,40.)*.2); }
vec3 skyAt(vec3 d){ return textureLod(uSkyMap,skyUV(d),0.).rgb; }
// uShade.r holds, for each spot on the map, the height above which the sun is visible.
float cloudSun(vec3 p){ vec2 q=p.xz-uSunDir.xz*(p.y/max(uSunDir.y,.12)); float c=textureLod(uNoise,q*.00042+uTime*.0009,0.).r*.65+textureLod(uNoise,q*.0013-uTime*.0013,0.).r*.35; return mix(1.,.40,smoothstep(.62-uCover*.34,.80-uCover*.22,c)*(1.-uNight)); }
float terrainSun(vec3 p){ vec2 s=textureLod(uShade,wuv(p.xz),0.).rg; return smoothstep(-s.g,s.g*1.6+.6,p.y-s.r)*cloudSun(p); }
#endif
`;

// ---- Every lit material in the game (plants, people, houses, creatures) gets mountain shadows, cloud shadows and dark caves for free.
const LIT_PARS = /* glsl */`
#ifndef RW_LIT
#define RW_LIT
uniform highp sampler2D rwShade; uniform sampler2D rwNoise; uniform vec4 rwW[3];
// The Halo is far bigger than the shadow box round the player, so its shadow is worked out from its shape: a standing ring, 230 m in radius, with the missing piece at the upper right.
float rwHalo(vec3 p){ vec3 L=rwW[0].xyz; float t=(${(HALO.z - 150).toFixed(1)}-p.z)/L.z; if(t*abs(L.z)<14.5||t>4000.) return 1.; vec2 q=p.xy+L.xy*t-vec2(${HALO.x.toFixed(1)},${(HALO.h + 188).toFixed(1)}); float r=length(q),w=17.+14.*abs(dot(q/max(r,1.),L.xy/L.z)),e=1.+t*.006,k=smoothstep(w-e,w+e,abs(r-230.)); if(k<1.){ float a=atan(q.x,q.y); k=max(k,smoothstep(.41,.43+e*.002,a)*smoothstep(1.03,1.01-e*.002,a)); } return k; }
float rwSun(vec3 p){ if(rwW[0].w<.5) return 1.; vec2 u=p.xz/rwW[1].w+.5; vec2 s=textureLod(rwShade,u,0.).rg; float v=smoothstep(-s.g,s.g*1.6+.6,p.y-s.r);
  vec2 q=p.xz-rwW[0].xz*(p.y/max(rwW[0].y,.12)); float c=textureLod(rwNoise,q*.00042+rwW[1].z*.0009,0.).r*.65+textureLod(rwNoise,q*.0013-rwW[1].z*.0013,0.).r*.35; return v*rwHalo(p)*mix(1.,.40,smoothstep(.62-rwW[1].x*.34,.80-rwW[1].x*.22,c)*(1.-rwW[1].y)); }
#endif
`;
const lateTexture = () => { const t = new THREE.DataTexture(new Uint8Array([128, 128, 128, 255]), 1, 1); t.needsUpdate = true; return t; };
export const share = { shade: { value: null }, noise: { value: null }, w: { value: SHARED } };
/** Call once before any material is compiled. `shade` and `noise` are the real textures; marking them keeps three.js from copying them. */
export function installLight(shade, noise) {
  const C = THREE.ShaderChunk; if (C.lights_pars_begin.includes('RW_LIT')) return;
  Object.defineProperty(shade, 'isTexture', { value: false }); Object.defineProperty(noise, 'isTexture', { value: false }); // handled by reference in UniformsUtils.clone
  C.lights_pars_begin = LIT_PARS + C.lights_pars_begin;
  C.lights_fragment_begin = C.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight );\n#if UNROLLED_LOOP_INDEX < 1\n directLight.color *= rwSun( cameraPosition + ( vec4( - vViewPosition, 0.0 ) * viewMatrix ).xyz );\n#endif');
  for (const k of ['standard', 'physical', 'lambert', 'phong', 'toon']) Object.assign(THREE.ShaderLib[k].uniforms, { rwShade: { value: shade }, rwNoise: { value: noise }, rwW: { value: SHARED } });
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
