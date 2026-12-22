// Shared GPU state: one set of uniforms used by every material, plus the GLSL they have in common.
import * as THREE from 'three';
import { WORLD } from './layout.js';

export const G = {
  uTime: { value: 0 }, uWorld: { value: WORLD }, uCam: { value: new THREE.Vector3() }, uPlayer: { value: new THREE.Vector4() },
  uSunDir: { value: new THREE.Vector3(0, 1, 0) }, uSunCol: { value: new THREE.Color() }, uTrueSun: { value: new THREE.Vector3(0, 1, 0) },
  uZen: { value: new THREE.Color() }, uHor: { value: new THREE.Color() }, uGlowCol: { value: new THREE.Color() }, uAmb: { value: new THREE.Color() },
  uNight: { value: 0 }, uCover: { value: 0.45 }, uWind: { value: new THREE.Vector2(1, 0.4) },
  uHeight: { value: null }, uField: { value: null }, uCtrl1: { value: null }, uCtrl2: { value: null }, uNoise: { value: null },
  uShade: { value: null }, uSkyMap: { value: null }, uHeightN: { value: 1024 },
  uIsles: { value: [] }, uFogAmt: { value: 1 },
};

export const GLSL_COMMON = /* glsl */`
#ifndef RW_COMMON
#define RW_COMMON
uniform float uTime, uWorld, uNight, uCover, uHeightN, uFogAmt;
uniform vec3 uCam, uSunDir, uSunCol, uTrueSun, uZen, uHor, uGlowCol, uAmb;
uniform vec4 uPlayer; uniform vec2 uWind;
uniform highp sampler2D uHeight; uniform sampler2D uField, uCtrl1, uCtrl2, uNoise, uShade, uSkyMap;
vec2 wuv(vec2 xz){ return xz/uWorld+.5; }
// Exact height, matching the CPU copy used for collisions
float Hx(vec2 xz){
  vec2 p=clamp(wuv(xz),0.,.9995)*uHeightN-.5; vec2 f=fract(p); ivec2 i=ivec2(floor(p)); ivec2 m=ivec2(int(uHeightN)-1);
  float a=texelFetch(uHeight,clamp(i,ivec2(0),m),0).r,b=texelFetch(uHeight,clamp(i+ivec2(1,0),ivec2(0),m),0).r;
  float c=texelFetch(uHeight,clamp(i+ivec2(0,1),ivec2(0),m),0).r,d=texelFetch(uHeight,clamp(i+ivec2(1,1),ivec2(0),m),0).r;
  return mix(mix(a,b,f.x),mix(c,d,f.x),f.y);
}
float Hf(vec2 xz){ return textureLod(uField,wuv(xz),0.).r; }
vec3 Nf(vec2 xz){ vec2 n=textureLod(uField,wuv(xz),0.).gb; return normalize(vec3(n.x,1.,n.y)); }
float hash12(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
vec2 skyUV(vec3 d){ return vec2(atan(d.z,d.x)*.15915494+.5, sqrt(clamp(d.y,0.,1.))*.985+.008); }
vec3 skyClear(vec3 d){ float y=max(d.y,0.),mu=max(dot(d,uTrueSun),0.); return mix(uHor,uZen,1.-exp(-y*4.4))+uGlowCol*(pow(mu,5.)*.22+pow(mu,40.)*.2); }
vec3 skyAt(vec3 d){ return textureLod(uSkyMap,skyUV(d),0.).rgb; }
// uShade.r holds, for each spot on the map, the height above which the sun is visible.
float terrainSun(vec3 p){
  float s=textureLod(uShade,wuv(p.xz),0.).r; float v=smoothstep(-1.2,3.5,p.y-s);
  vec2 q=p.xz-uSunDir.xz*(p.y/max(uSunDir.y,.12)); float c=textureLod(uNoise,q*.00055+uTime*.0011,0.).r*.65+textureLod(uNoise,q*.0017-uTime*.0016,0.).r*.35;
  return v*mix(1.,.42,smoothstep(.62-uCover*.32,.78-uCover*.2,c)*(1.-uNight));
}
#endif
`;

// Light chunk with ray-traced terrain and cloud shadows applied to the sun
const LIGHTS = THREE.ShaderChunk.lights_fragment_begin.replace(
  'getDirectionalLightInfo( directionalLight, directLight );',
  'getDirectionalLightInfo( directionalLight, directLight ); directLight.color *= terrainSun( vWPos );');

/** Extend a built-in lit material with shared uniforms and optional GLSL snippets. */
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
    f = f.replace('#include <lights_fragment_begin>', LIGHTS);
    if (o.color) f = f.replace('#include <color_fragment>', `#include <color_fragment>\n${o.color}`);
    if (o.rough) f = f.replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\n${o.rough}`);
    if (o.fNormal) f = f.replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n${o.fNormal}`);
    if (o.emissive) f = f.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n${o.emissive}`);
    if (o.end) f = f.replace('#include <opaque_fragment>', `${o.end}\n#include <opaque_fragment>`);
    s.vertexShader = v; s.fragmentShader = f;
    mat.userData.shader = s;
  };
  mat.customProgramCacheKey = () => o.key || 'rw';
  return mat;
}

// Full-screen pass helper
const tri = new THREE.BufferGeometry();
tri.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
export class Pass {
  constructor(frag, uniforms = {}, opts = {}) {
    this.mat = new THREE.ShaderMaterial({
      uniforms: { ...G, ...uniforms }, depthTest: false, depthWrite: false, ...opts,
      vertexShader: 'varying vec2 vUv; void main(){ vUv=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }',
      fragmentShader: `precision highp float; varying vec2 vUv;\n${GLSL_COMMON}\n${frag}`,
    });
    this.scene = new THREE.Scene(); const m = new THREE.Mesh(tri, this.mat); m.frustumCulled = false; this.scene.add(m);
    this.u = this.mat.uniforms;
  }
  render(r, target) { r.setRenderTarget(target || null); r.render(this.scene, quadCam); }
}

/** Nested square rings around the camera that double in size: detail near, coverage far. */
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
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
  g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
  return g;
}
export const CLIP_GLSL = /* glsl */`
uniform float uS0,uHalf;
vec2 clipXZ(vec3 g){
  float s=uS0*exp2(g.y); vec2 c=floor(uCam.xz/(2.*s))*2.*s; vec2 w=c+g.xz*s;
  vec2 dd=abs(w-uCam.xz); float e=(uHalf-3.)*s; float m=clamp((max(dd.x,dd.y)-e*.7)/(e*.28),0.,1.);
  return w-fract(g.xz*.5)*2.*s*m;
}`;
