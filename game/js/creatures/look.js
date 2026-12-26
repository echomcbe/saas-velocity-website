// The look of living things: the light and the finish that make a creature in the running game look like its picture from the studio (tools/parity.sh compares the two).
//   finish(material, { eye, ao })   called once by model.js for every copy, before the wonder layer
//   lookFrame(game)                 once per frame from creatures.js: where the light behind them comes from, how strong it is, and which film the picture is developed on
// What it adds to the light of the world, which it does not touch:
//   shade in folds   measured when the model was packed (_AO, tools/bake_ao.mjs): between tufts, under scales, in the mouth, where a leg meets the body. Colour bounces about in there, so it is never dead black.
//   edge light       the studio has a lamp behind the animal, opposite to the main light. Here it stands behind it as seen by the camera, on the side away from sun or moon, in the colour of the sky.
//   soft light       from the front where the main light does not reach: little by day, more against the light, most at night, so that dark skins keep their shape and never turn into a hole
//   eyes             a small wet point of light that stays towards the camera, on the side of the main light
//   film             the world is developed on a cinema film (post.js, passOut) that bends violet to blue and bleaches light colours. Artists paint for the neutral curve of the studio. Creatures hand on a colour that comes out of that film
//                    exactly as the neutral curve would show it. Exposure, haze, night and the mood of the land stay as they are; far away, in the haze, they are developed like the land.
import * as THREE from 'three';
import { G } from '../world/gfx.js';

export const LOOK = {
  lkRim: { value: new THREE.Vector3() }, lkRimD: { value: new THREE.Vector3(-0.42, 0.7, -0.6) }, lkFill: { value: new THREE.Vector3() }, lkFillD: { value: new THREE.Vector3(-0.8, 0.42, 0.42) },
  lkFilm: { value: new THREE.Vector4(1.3, 1.08, 0.2, 0) }, lkShade: { value: new THREE.Vector3() }, lkHigh: { value: new THREE.Vector3(1, 1, 1) }, lkEye: { value: new THREE.Vector4(0.5, 0.5, 0.1, 1) }, lkMoon: { value: new THREE.Vector4(1, 1, 1, 0) },
  lkSun: { value: new THREE.Vector3(0, 1, 0) }, lkTone: { value: new THREE.Vector4(0, 0, 0, 9) }, lkInner: { value: new THREE.Vector3() },
};
/** Dials; tools and tests may turn them. rig: 1 = our own edge, soft light, folds and wet eyes instead of the edge light of the world; 0 = only the film (read when a creature is dressed). rim, fill, night, eye: strength. film: how bright the neutral curve is exposed against the film of the world. moon: how much of their colour they keep when moonlight takes it from the land. */
export const DIAL = { rim: 1, fill: 1, night: 1, eye: 1, film: 0.88, moon: 0.6, on: 1, rig: 1, pale: 0.65, knee: 0.74, lift: 0.3, inner: 1, spill: 1.3 };

const PARS = /* glsl */`uniform vec3 lkRim,lkRimD,lkFill,lkFillD,lkShade,lkHigh; uniform vec4 lkFilm,lkEye,lkMoon; uniform vec3 lkSun; uniform vec4 lkTone; uniform vec3 lkInner;
#ifdef LK_AO
varying float vLkAo;
#endif
float lkP=0.;
vec3 lkInv(vec3 w){ vec3 a=1.-.983729*w,b=.0245786-.432951*w,c=.000090537+.238081*w; return (-b+sqrt(b*b+4.*a*c))/(2.*a); }
vec3 lkDevelop(vec3 c){ // neutral curve of the studio, then backwards through post.js: contrast, tints, colour strength, cinema film, exposure
  c=max(c,0.)*lkFilm.x*lkFilm.w; { float m=max(c.r,max(c.g,c.b)); if(m>lkTone.w) c*=mix(1.,(lkTone.w+(m-lkTone.w)/(1.+(m-lkTone.w)/.34))/m,lkP); } float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); if(p>.76){ float n=1.-.0576/(p-.52); c*=n/p; c=mix(c,vec3(n),1.-1./(.15*(p-n)+1.)); }
  c=mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c)); vec3 y=c; y=c-lkFilm.z*(y*y*(3.-2.*y)-y); y=c-lkFilm.z*(y*y*(3.-2.*y)-y); float l=dot(y,vec3(.2126,.7152,.0722)); y/=mix(vec3(1.),lkHigh,l);
  l=dot(y,vec3(.2126,.7152,.0722)); float d=1.-l; d*=d*d; y=max(y-lkShade*d*d*.8,0.); l=dot(y,vec3(.2126,.7152,.0722)); y=pow(max(l+(y-l)/(lkFilm.y*(1.+.2*(1.-l))),0.),vec3(2.2));
  y=clamp(mat3(.64304,.05927,.00596,.31119,.93144,.06393,.04578,.00929,.93012)*y,0.,.95); y=mat3(1.76474,-.14703,-.03634,-.67578,1.16025,-.16244,-.08896,-.01322,1.19877)*lkInv(y)/1.12; { float m=dot(y,vec3(.2126,.7152,.0722)),k=lkMoon.w*(1.-smoothstep(.06,.55,m)); y=(y-m*lkMoon.rgb*k)/(1.-k); } return y/lkFilm.x; }
`;
// under a high sun the field is far brighter than the studio: white skins burn out to flat paper and black ones turn grey. Both are pulled back; pale ones keep a blue shade on every feather and scale that looks away from the sun.
const TONE = /* glsl */`
 { float l=dot(diffuseColor.rgb,vec3(.2126,.7152,.0722)), mx=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b)), mn=min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b)), p=smoothstep(.22,.62,l)*(1.-smoothstep(.1,.4,(diffuseColor.r-diffuseColor.b)/max(mx,.001))); /* white, cream-white, pale blue; not gold, not red */ lkP=p; vec3 sh=mix(vec3(.46,.57,.84),vec3(.80,.82,.86),smoothstep(.05,.95,dot(normal,lkSun))); gl_FragColor.rgb=(gl_FragColor.rgb-totalEmissiveRadiance)*mix(vec3(1.),sh,p*lkTone.x)*(1.+p*lkTone.z)+totalEmissiveRadiance; }
#ifdef USE_EMISSIVEMAP
#ifdef LK_INNER
 if(lkTone.y>0.){ vec3 s=texture2D(emissiveMap,vEmissiveMapUv,4.5).rgb*emissive; float w=smoothstep(.012,.14,s.r)*smoothstep(1.3,2.6,s.r/max(s.b,.001)); gl_FragColor.rgb+=(vec3(1.,.83,.5)*(diffuseColor.rgb*.6+.1*smoothstep(.05,.25,dot(diffuseColor.rgb,vec3(.2126,.7152,.0722))))+s*.2)*w*lkTone.y; } // what lies close to a creature's own fire glows with it
#endif
#endif
`;
const LIGHT = /* glsl */`
#ifdef LK_AO
 float lkA=.35+.65*vLkAo; // never a hole: what a cloud or a mane lets through would show it as a dark stain
#else
 float lkA=1.;
#endif
#if NUM_HEMI_LIGHTS > 0
 { IncidentLight lk; lk.visible=true; float open=1.;
  #ifdef RW_LIT
  open=1.-.7*rwOcc(cameraPosition+(vec4(-vViewPosition,0.)*viewMatrix).xyz);
  #endif
  lk.color=lkRim*open*smoothstep(.1,.75,lkA); lk.direction=lkRimD; RE_Direct(lk,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight);
  
  #ifdef LK_INNER
  reflectedLight.indirectDiffuse+=lkInner*(saturate(dot(geometryNormal,geometryViewDir))*(1.-smoothstep(.1,.35,dot(material.diffuseColor,vec3(.2126,.7152,.0722)))))*BRDF_Lambert(material.diffuseColor);
  #endif
  reflectedLight.indirectDiffuse+=lkFill*(open*pow(.5+.5*dot(geometryNormal,lkFillD),1.5))*BRDF_Lambert(material.diffuseColor); }
#endif
`;
const FOLDS = /* glsl */`
#ifdef LK_AO
 { vec3 A=material.diffuseColor,a=vec3(lkA),M=max(a,((a*(2.0404*A-.3324)+(-4.7951*A+.6417))*a+(2.7552*A+.6903))*a); reflectedLight.indirectDiffuse*=M; reflectedLight.indirectSpecular*=clamp(lkA*1.3-.1,0.,1.); float d=smoothstep(0.,.55,lkA); reflectedLight.directDiffuse*=d; reflectedLight.directSpecular*=d; }
#endif
`;
// the painted eye has its own light; this one is what a wet ball shows of the sun. eT, eB (model.js, DEEP) say which way is right and up on the eye.
const GLINT = /* glsl */`
 { vec2 e=vec2((vMapUv.x-.5)*3.,(.5-fract(vMapUv.y*uRows))*2.2),g=lkEye.xy; vec2 c=vec2(dot(lkGT,vec3(g,.0)),-dot(lkGB,vec3(g,.0))); c=c/max(length(c),1e-3)*.36; float r=lkEye.z,q=length(e-c),w=max(fwidth(q),1e-3); float s=(1.-smoothstep(r-w,r+w,q))+.22*(1.-smoothstep(r*.5-w,r*.5+w,length(e+c*.8))); totalEmissiveRadiance+=lkRim*0.+vec3(s*lkEye.w)*(1.-crLid); }
`;
export function finish(m, { eye = false, ao = false, inner = false } = {}) {
  if (!m.isMeshStandardMaterial) return m; const rig = !!DIAL.rig; ao = ao && rig; if (rig) m.defines = { ...m.defines, RW_NOEDGE: 1 }; if (ao) m.defines = { ...m.defines, LK_AO: 1 }; inner = inner && rig; if (inner) m.defines = { ...m.defines, LK_INNER: 1 }; const old = m.onBeforeCompile, key = m.customProgramCacheKey;
  m.onBeforeCompile = function (s, r) {
    old?.call(m, s, r); Object.assign(s.uniforms, LOOK); if (ao) s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float _ao; varying float vLkAo;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLkAo=_ao;');
    let f = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', '#include <lights_physical_pars_fragment>\n' + PARS).replace('#include <lights_fragment_begin>', '#include <lights_fragment_begin>\n' + (rig ? LIGHT : '')).replace('#include <aomap_fragment>', FOLDS + '\n#include <aomap_fragment>');
    f = f.replace('#include <opaque_fragment>', '#include <opaque_fragment>\n' + (eye ? '' : TONE) + '#ifdef RW_LIT\n if(lkFilm.w>0.&&rwW[0].w>.5) gl_FragColor.rgb=mix(lkDevelop(gl_FragColor.rgb),gl_FragColor.rgb,smoothstep(70.,260.,length(vViewPosition)));\n#endif'); if (eye && rig) f = f.replace('vec2 eyO=vec2(0.);', 'vec2 eyO=vec2(0.); vec3 lkGT=vec3(0.),lkGB=vec3(0.);').replace('eyO*=eM; }', 'eyO*=eM; lkGT=eT; lkGB=eB; }').replace('totalEmissiveRadiance*=1.-crLid;', 'totalEmissiveRadiance*=1.-crLid;' + GLINT);
    s.fragmentShader = f;
  };
  m.customProgramCacheKey = () => (key ? key.call(m) : '') + 'L' + (rig ? 'r' : '') + (ao ? 'a' : '') + (eye ? 'e' : '') + (inner ? 'i' : ''); return m;
}

const sun = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3(), lum = (v) => v.x * 0.2126 + v.y * 0.7152 + v.z * 0.0722; let side = 1;
export function lookFrame(g) {
  const w = g.world, cam = g.camera, S = w?.sun, H = w?.sky?.hemi || w?.hemi, o = w?.post?.o, n = G.uNight.value; if (!S || !cam) return;
  sun.copy(S.position).sub(S.target.position).normalize().transformDirection(cam.matrixWorldInverse); const want = sun.x > 0.12 ? 1 : sun.x < -0.12 ? -1 : side; side += Math.sign(want - side) * Math.min(Math.abs(want - side), 0.04); if (Math.abs(want - side) < 0.05) side = want; // crosses over behind the animal, never jumps
  a.set(S.color.r, S.color.g, S.color.b).multiplyScalar(S.intensity); if (H) b.set(H.color.r, H.color.g, H.color.b).multiplyScalar(H.intensity); else b.set(0.6, 0.75, 1); const key = lum(a), sky = Math.max(lum(b), 0.05), against = Math.max(0, -sun.z);
  LOOK.lkRimD.value.set(-0.42 * side, 0.72, -0.6).normalize(); LOOK.lkFillD.value.set(-0.72 * side, 0.35, 0.6).normalize();
  const day = 0.62 * key * (1 - n) * (1 - 0.6 * against) + 0.35 * sky * (1 - n), moon = 1.8 * n * DIAL.night; // colour: by day half sun, half sky; at night the blue of the moon
  LOOK.lkRim.value.set(0.5 * a.x / (key + 1e-3) + 0.5 * b.x / sky, 0.5 * a.y / (key + 1e-3) + 0.5 * b.y / sky, 0.5 * a.z / (key + 1e-3) + 0.5 * b.z / sky).multiplyScalar(day * DIAL.rim); LOOK.lkRim.value.x += 0.62 * moon * DIAL.rim; LOOK.lkRim.value.y += 0.85 * moon * DIAL.rim; LOOK.lkRim.value.z += 1.35 * moon * DIAL.rim;
  const soft = (0.10 + 0.34 * against) * key * (1 - n); LOOK.lkFill.value.copy(b).multiplyScalar(soft / sky * DIAL.fill); const f = 0.5 * n * DIAL.night * DIAL.fill; LOOK.lkFill.value.x += 0.72 * f; LOOK.lkFill.value.y += 0.88 * f; LOOK.lkFill.value.z += 1.2 * f;
  sun.copy(S.position).sub(S.target.position).normalize(); const high = THREE.MathUtils.smoothstep(sun.y, 0.35, 0.75) * (1 - n); LOOK.lkTone.value.set(DIAL.pale * high, DIAL.spill * (1 - 0.55 * high), DIAL.lift * n, THREE.MathUtils.lerp(9, DIAL.knee, high) /* only under a high sun */); LOOK.lkInner.value.set(2.2, 1.15, 0.55).multiplyScalar(DIAL.inner * (0.65 + 0.95 * n)); LOOK.lkSun.value.copy(sun).transformDirection(cam.matrixWorldInverse);
  LOOK.lkEye.value.set(0.5 * side, 0.62, 0.066, (0.35 + 1.4 * Math.min(1, key) * (1 - n) + 0.1 * n) * DIAL.eye);
  if (o && DIAL.on) { LOOK.lkFilm.value.set(o.uExp.value, o.uSat.value, o.uCurve?.value ?? 0.2, DIAL.film * (1 + 0.11 * n)) /* at night a touch more, or light skins sink */; if (o.uShadeT) LOOK.lkShade.value.copy(o.uShadeT.value); if (o.uHighT) LOOK.lkHigh.value.copy(o.uHighT.value); if (o.uMoonT) LOOK.lkMoon.value.set(o.uMoonT.value.x, o.uMoonT.value.y, o.uMoonT.value.z, Math.min(0.8, o.uMoon.value * DIAL.moon)); } else LOOK.lkFilm.value.w = 0;
}
