// One painted material for every plant, tree and rock, its shadow version, the far picture version and the grass.
// Vertex data: aA = colour A + shade, aB = colour B + glow, aK = mode (0..15 surface layer, 32 fixed leaf card, 33 card that turns to the eye), sway, flutter, phase; aX = card corner, or for solids moss cover (negative = glowing veins) and gloss.
// Per plant: iVar = tint of the leaves (three bytes in one number, 128 = unchanged, 0 = none), brightness, phase, how far it bends away from walkers; iLod = distance where it fades in, and where it ends:
// positive = the next, simpler version already stands there: leaf after leaf changes over, the trunk in one step; negative = nothing follows, so the
// plant shrinks into the ground. iLod.x < 0 = it stays its size and only loses its leaves. Nothing fades in a pattern of dots.
import * as THREE from 'three';
import { GRID } from './paint.js';

export const U = {
  uT: { value: 0 }, uWind: { value: new THREE.Vector4(0.86, 0.5, 1, 0.5) }, uEye: { value: new THREE.Vector3() }, uPush: { value: [0, 1, 2, 3].map(() => new THREE.Vector4(0, -999, 0, 0.01)) }, // walkers; js/rings/transform.js writes here too, so it stays four
  uFeet: { value: Array.from({ length: 8 }, () => new THREE.Vector4(0, -999, 0, 0.01)) }, uFeetK: { value: new Float32Array(8) }, uFeetN: { value: 0 }, uShake: { value: new THREE.Vector4(0, 0, 0, 1) }, uShakeK: { value: 0 }, uMow: { value: new THREE.Vector4(0, -999, 0, 1) }, uMowK: { value: 0 }, uCut: { value: 0.06 }, // uCut: where the soft edge of a leaf ends; .5 when the picture has no smoothing (low), so half pixels do not turn into dots
  // prints of big feet, and trees that tremble under them
  uAtlas: { value: null }, uSurf: { value: null }, uAtlasN: { value: 2048 }, uNight: { value: 0 }, uFoliage: { value: 1 }, uFar: { value: null }, uFarN: { value: null }, uFarG: { value: new THREE.Vector3(16, 128, 16) }, uUnder: { value: 0 }, uFilm: { value: new THREE.Vector4(1, 1, 1, 0) }, uSnowfall: { value: 0 }, uGust: { value: 0 }, uMe: { value: new THREE.Vector4(0, -999, 0, 0) }, uSunAt: { value: new THREE.Vector3(0.4, 0.8, 0.3) }, uMoonAt: { value: new THREE.Vector3(-0.4, 0.6, -0.3) },
};

const HUE = 'vec3 hue(float p){ return p<1.?vec3(1.):vec3(floor(p/65536.),floor(mod(p,65536.)/256.),mod(p,256.))/128.; }';
const HEAD_V = /* glsl */`
uniform float uT; uniform vec4 uWind; uniform vec3 uEye; uniform vec4 uPush[4],uFeet[8],uShake; uniform float uFeetK[8],uShakeK,uMowK; uniform vec4 uMow; uniform int uFeetN;
vec3 lin(vec3 c){ return c*(c*(c*.305306+.682171)+.012523); }
${HUE}
// 1 inside the clearing around a fight, 0 outside, with a frayed edge (h = 0..1, different for every plant)
float mown(vec3 p,float h){ return uMowK<.004||abs(uMow.y-p.y)>9.?0.:uMowK*(1.-smoothstep(uMow.w-.5,uMow.w+.5,distance(p.xz,uMow.xz)+h-.5)); }
// slow waves of wind that travel over the land
float gust(vec2 p){ float a=dot(p,uWind.xy); return clamp(.5+.32*sin(a*.055-uT*1.15)+.24*sin(a*.021+p.x*.013-uT*.62)+.12*sin(a*.13+p.y*.09-uT*2.1),0.,1.3); }
`;
// Plants with power (wonders.js) move by themselves. aW = kind of motion, size, speed, phase; aD = way from the centre of the moving piece, or from the closed to the open shape; aD.w = how it glows.
const ACT_V = /* glsl */`
#ifdef WONDER
attribute vec4 aD,aW; uniform vec4 uMe; uniform vec3 uSunAt,uMoonAt; uniform float uNight; varying float vGl;
vec2 rot(vec2 v,float a){ float c=cos(a),s=sin(a); return vec2(c*v.x-s*v.y,s*v.x+c*v.y); }
vec2 aim(mat4 M){ vec3 v=uMe.xyz-M[3].xyz; float s=1.-smoothstep(16.,26.,length(v)); vec3 q=(aW.y<.5?mix(uSunAt*40.,v,s):aW.y<1.5?uSunAt*40.:uMoonAt*40.)*mat3(M); return vec2(atan(q.x,q.z),clamp(atan(max(q.y,-.4*length(q.xz)),length(q.xz)),-.35,.9)*.8); }
vec3 aimed(vec3 d,vec2 a){ float c=cos(a.y),s=sin(a.y); d.yz=vec2(c*d.y+s*d.z,c*d.z-s*d.y); c=cos(a.x); s=sin(a.x); d.xz=vec2(c*d.x+s*d.z,c*d.z-s*d.x); return d; }
vec3 actN(vec3 n,mat4 M){ float ty=aW.x,T=uT*aW.z; if(ty>1.5&&ty<2.5) n.xz=rot(n.xz,-T); else if(ty>5.5&&ty<6.5) n=aimed(n,aim(M)); else if(ty>6.5&&ty<7.5) n.xz=rot(n.xz,T); else if(ty>8.5&&ty<9.5) n.xy=rot(n.xy,T); return n; }
vec3 act(vec3 p,mat4 M){
  vec3 org=M[3].xyz,d=aD.xyz,c=p-d; float R=max(M[1][1],length(M[1].xyz)),l=distance(org,uMe.xyz),nr=1.-smoothstep(uMe.w*.35,uMe.w*(1.+.25*R),l),ty=aW.x,ph=aW.w+iVar.z,T=uT*aW.z,g=1.;
  if(ty<.5){}
  else if(ty<1.5){ c.y+=aW.y*sin(T+ph*6.283); c.xz+=aW.y*.35*vec2(sin(T*.63+ph*9.),cos(T*.71+ph*7.)); p=c+d; }
  else if(ty<2.5){ p.xz=rot(p.xz,-T); p.y+=aW.y*sin(T*1.7+ph*6.283); }
  else if(ty<3.5){ float q=fract(T+ph); c.y+=aW.y*q; c.xz+=uWind.xy*uWind.z*q*q*aW.y*.16+vec2(sin(q*7.+ph*20.),cos(q*6.+ph*31.))*.05*aW.y*q; d.xz=rot(d.xz,q*5.); float k=smoothstep(0.,.1,q)*(1.-smoothstep(.7,1.,q)); gK*=k; p=c+d*k; g=1.2-q; }
  else if(ty<4.5){ float q=fract(T+ph),f=max(0.,q-.62)/.38; c.y-=aW.y*f*f; float k=smoothstep(0.,.55,q)*(1.-step(.985,q)); gK*=k; p=c+d*vec3(1.,1.+f*.8,1.)*k; }
  else if(ty<5.5){ float m=aW.y,o=m<.5?nr:m<1.5?uNight:m<2.5?max(nr,uNight):m<3.5?1.-nr:.5+.5*sin(T+ph*6.283); o=clamp(o*(1.+aW.w)-aW.w+.02*sin(uT*1.7+ph*20.),0.,1.); o=o*o*(3.-2.*o); p=position-d*(1.-o); }
  else if(ty<6.5){ p=c+aimed(d,aim(M)); }
  else if(ty<7.5){ d.xz=rot(d.xz,T); p=c+d*(1.+aW.y*sin(uT*.9+ph*6.283)); }
  else if(ty<8.5){ float k=floor(uT*aW.z+ph*7.),h=fract(sin(k*12.99+ph*78.2)*43758.5),on=step(1.-aW.y*(1.+nr),h); d+=(fract(sin(vec3(position.x+k,position.y+k*1.7,position.z-k)*vec3(91.7,37.3,57.1))*4375.5)-.5)*.16*length(d); gK*=on; p=c+d*on; g=1.5; }
  else if(ty<9.5){ d.xy=rot(d.xy,T); p=c+d; }
  else { float q=fract(T+ph); p=c+d*(.15+q*aW.y)*vec3(1.,1.-.3*q,1.); g=(1.-q)*smoothstep(0.,.1,q); }
  #ifdef SHADE
  if((ty>2.5&&ty<4.5)||(ty>7.5&&ty<8.5)||ty>9.5) gK=0.; // sparks, drops and light throw no shadow
  #endif
  float w=aD.w; vGl=g*(w<.5?1.:w<1.5?.7+.45*sin(uT*1.5+ph*6.283+position.y*.8):w<2.5?.35+2.2*nr:w<3.5?.12+2.1*pow(gust(org.xz+position.xz*3.),3.):w<4.5?.65+.6*fract(sin(floor(uT*11.+ph*30.)*17.3)*437.5):.25+1.8*pow(.5+.5*sin(uT*1.7-length(position)*1.35+ph*6.283),6.)); return p;
}
#else
vec3 act(vec3 p,mat4 M){ return p; }
#endif
`;
const PLANT_V = /* glsl */`
attribute vec4 aA,aB,aK; attribute vec3 aX; attribute vec4 iVar; attribute vec2 iLod;
varying vec4 vA,vB,vM; varying vec2 vU; varying vec3 vN2; float gK=1.,gS=1.;
float leafIn(float f,float h){ return clamp((f*1.4-h)/.4,0.,1.); }
void fade(float ed){ float h=aK.x>32.5?fract(dot(position,vec3(7.31,3.17,5.77))):fract(aK.w*.0777),x=iLod.x,y=iLod.y; bool solid=aK.x<31.5; gK=1.; gS=1.;
  if(x>0.) gK=solid?step(x*.95,ed):leafIn(smoothstep(x*.9,x*.95,ed),h);
  if(y>0.) gK=min(gK,solid?1.-step(y*.95,ed):leafIn(1.-smoothstep(y*.95,y,ed),h)); else { float q=1.-smoothstep(y*-.72,-y,ed); if(x<0.) gK=solid?step(.5,q):leafIn(q,h); else gS=q; }
  if(aK.x<32.5) gK=step(.5,gK); }
${ACT_V}
vec3 bend(vec3 p,mat4 M,bool still){
  if(iVar.w>.99) gS*=1.-.74*mown(M[3].xyz,iVar.z);
  p=act(p,M); if(gK*gS<.004) return vec3(0.); p*=gS; mat3 im=mat3(M); float s2=dot(im[0],im[0]); vec3 org=M[3].xyz;
  if(aK.x>32.5){ vec3 R=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),Q=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]),Z=vec3(viewMatrix[0][2],viewMatrix[1][2],viewMatrix[2][2]); p+=((R*aX.x+Q*aX.y+Z*aX.z)*im)*inversesqrt(s2)*gK*gS; }
  if(still) return p;
  vec3 w=(M*vec4(p,1.)).xyz,o=vec3(0.); float sw=aK.y*.01,fl=aK.z/255.,ph=aK.w*.0246+iVar.z*6.28,g=gust(org.xz),st=uWind.z;
  if(sw>0.||fl>0.){ o.xz+=uWind.xy*sw*st*(.25+1.15*g); o+=vec3(sin(uT*1.35+ph),.35*sin(uT*1.9+ph*1.7),cos(uT*1.1+ph*1.3))*sw*.32*(.4+st*.6);
    o+=vec3(sin(uT*4.3+ph*3.+w.y*2.1),sin(uT*5.1+w.x*1.7+ph),cos(uT*4.7+w.z*1.9+ph*2.))*fl*.045*(.3+g*st); o.y-=dot(o.xz,o.xz)*.12/max(.5,sw+.5); }
  if(iVar.w>0.){ float h=max(0.,w.y-org.y); for(int i=0;i<4;i++){ vec2 d=w.xz-uPush[i].xz; float r=uPush[i].w,l=length(d); if(l<r&&abs(uPush[i].y-org.y)<2.5){ float k=1.-l/r; k*=k*iVar.w; o.xz+=d/max(l,.05)*k*min(h,1.2)*1.1; o.y-=k*h*.6; } }
    for(int i=0;i<8;i++){ if(i>=uFeetN) break; vec2 d=w.xz-uFeet[i].xz; float r=uFeet[i].w,l=length(d); if(l<r*1.3&&abs(uFeet[i].y-org.y)<3.){ float k=(1.-smoothstep(r*.8,r*1.3,l))*uFeetK[i]*min(1.,iVar.w*1.4); o.xz+=d/max(l,.05)*k*min(h,1.2)*.7; o.y-=k*h*.86; } } }
  if(uShakeK>.01&&sw>0.){ float k=uShakeK*(1.-smoothstep(uShake.w*.25,uShake.w,distance(org.xz,uShake.xz))); o+=vec3(sin(uT*17.+ph),.3*sin(uT*23.+ph*2.),cos(uT*15.+ph*1.3))*sw*.3*k; }
  return p+(o*im)/s2;
}
`;
export const PLANT_F = /* glsl */`
uniform sampler2D uAtlas; uniform mediump sampler2DArray uSurf; uniform float uT,uAtlasN,uNight,uCut,uSnowfall; uniform vec4 uFilm;
varying vec4 vA,vB,vM; varying vec2 vU; varying vec3 vN2;
float gWrap=0.,gTr=0.,gGl=0.,gIn=0.; vec3 gEm=vec3(0.); float gH=0.,gBump=0.;
float cut(float a,vec2 uv,float n){ vec2 x=dFdx(uv*n),y=dFdy(uv*n); float l=max(0.,.5*log2(max(dot(x,x),dot(y,y)))); return a*(1.+l*.32); }
vec4 paintIt(){
  vec3 c; float a=1.;
  if(vM.x>31.5){ vec4 t=texture2D(uAtlas,vU); a=cut(t.a,vU,uAtlasN); if(a<.3) discard; a=clamp((a-.5)/max(fwidth(a),.0001)+.5,0.,1.); if(a<uCut) discard; float v=t.r*2.; c=mix(vA.rgb,vB.rgb,t.g)*v*mix(1.,v,.75)*vA.a; gWrap=.3; gTr=t.b*vA.a*vA.a*(1.-.9*t.g*smoothstep(.7,.95,vB.b)); gIn=gTr; gEm=vB.rgb*(vB.a*4.*t.g*v); }
  else { vec4 t=texture(uSurf,vec3(vU,floor(vM.x+.5))); float v=t.r*2.; vec3 A=vA.rgb*v*mix(1.,v,.75); float up=normalize(vN2).y,m=vM.y>0.?smoothstep(1.-vM.y*1.15,1.25-vM.y*1.15,up+(t.r-.5)*.6):0.; c=mix(A,vB.rgb*mix(1.,v,.7),max(t.g*.55*step(-.5,vM.y),m))*vA.a; gH=t.b; gBump=(1.-m*.7); gWrap=.12+m*.25; gGl=vM.z*(1.-m);
    
#ifdef WONDER
    vec3 ec=mix(vA.rgb,vB.rgb,.6); ec*=ec/max(.02,max(ec.r,max(ec.g,ec.b))); gEm=vM.y<-.5?ec*vB.a*16.*smoothstep(.40,.26,t.r):ec*vB.a*3.2;
#else
    gEm=vM.y<-.5?vB.rgb*vB.a*16.*smoothstep(.40,.26,t.r):mix(vA.rgb,vB.rgb,.35)*v*vB.a*3.;
#endif
     gTr=vM.z>.6?.35:0.; }
  // what the weather leaves on leaves and stone: snow, ash, sand (calendar.js)
  { float u=normalize(vN2).y,w=max(uSnowfall,uFilm.w*.8); if(w>.02){ float k=smoothstep(.62-w*.42,1.02-w*.30,u+(vA.g-vA.b)*.3+(vA.a-.6)*.25)*w*(vM.x>31.5?.62:.85); c=mix(c,uSnowfall>uFilm.w*.8?vec3(.80,.86,.94)*(.72+.28*vA.a):uFilm.rgb*(.55+.35*vA.a),k); gEm*=1.-.5*k; } }
  return vec4(c,a);
}`;
// Soft wrapped light, light shining through leaves, a small highlight on glossy things
const LIGHT_F = /* glsl */`
varying vec3 vViewPosition;
struct LambertMaterial { vec3 diffuseColor; float specularStrength; };
void RE_Direct_Lambert(const in IncidentLight directLight,const in vec3 geometryPosition,const in vec3 geometryNormal,const in vec3 geometryViewDir,const in vec3 geometryClearcoatNormal,const in LambertMaterial material,inout ReflectedLight reflectedLight){
  float nl=dot(geometryNormal,directLight.direction),d=clamp((nl+gWrap)/(1.+gWrap),0.,1.); d=mix(d,d*d*(3.-2.*d),.5); vec3 B=BRDF_Lambert(material.diffuseColor);
  reflectedLight.directDiffuse+=d*directLight.color*B;
  if(gTr>0.){ float t=pow(clamp(dot(geometryViewDir,-directLight.direction)*.55+.45,0.,1.),3.)*(.35+.65*clamp(.6-nl*.7,0.,1.)); reflectedLight.directDiffuse+=directLight.color*B*vec3(1.25,1.12,.55)*t*gTr*.9; }
  if(gGl>0.){ vec3 h=normalize(directLight.direction+geometryViewDir); float s=pow(clamp(dot(geometryNormal,h),0.,1.),mix(12.,140.,gGl)); reflectedLight.directSpecular+=directLight.color*s*gGl*gGl*step(0.,nl)*.9; }
}
void RE_IndirectDiffuse_Lambert(const in vec3 irradiance,const in vec3 geometryPosition,const in vec3 geometryNormal,const in vec3 geometryViewDir,const in vec3 geometryClearcoatNormal,const in LambertMaterial material,inout ReflectedLight reflectedLight){ reflectedLight.indirectDiffuse+=irradiance*BRDF_Lambert(material.diffuseColor)*(1.+gIn*vec3(.85,.85,.3)); /* light from the sky that comes through a leaf from behind */ }
#define RE_Direct RE_Direct_Lambert
#define RE_IndirectDiffuse RE_IndirectDiffuse_Lambert
`;
const SKY_F = /* glsl */`
  { float fr=pow(1.-clamp(dot(normal,geometryViewDir),0.,1.),3.); vec3 sk=vec3(.5);
  #if NUM_HEMI_LIGHTS > 0
    sk=hemisphereLights[0].skyColor;
  #endif
    if(gGl>0.){ vec3 rf=inverseTransformDirection(reflect(-geometryViewDir,normal),viewMatrix); outgoingLight+=reflectedLight.directSpecular+sk*RECIPROCAL_PI*(.25+1.1*smoothstep(-.1,.7,rf.y))*gGl*(.12+.75*fr); }
    else outgoingLight+=sk*RECIPROCAL_PI*diffuseColor.rgb*fr*.3; }
`;
const BUMP_F = /* glsl */`
  vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;
  if(gBump>0.){ vec3 sx=dFdx(vViewPosition),sy=dFdy(vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx); float dt=dot(sx,r1); vec2 ux=dFdx(vU),uy=dFdy(vU); float ly=floor(vM.x+.5),kx=max(1.,1.6/max(length(ux)*256.,.02)),ky=max(1.,1.6/max(length(uy)*256.,.02)); vec2 dh=vec2((texture(uSurf,vec3(vU+ux*kx,ly)).b-gH)/kx,(texture(uSurf,vec3(vU+uy*ky,ly)).b-gH)/ky); normal=normalize(abs(dt)*normal+sign(dt)*(dh.x*r1+dh.y*r2)*.07*gBump); }
`;
const VARY = 'vA=vec4(lin(aA.rgb),aA.a); vB=vec4(lin(aB.rgb),aB.a); vM=vec4(aK.x,aX.x,aX.y,0.); vU=uv; ';
const TINT = 'vec3 wk=iVar.y*mix(vec3(1.),hue(iVar.x),aK.x>31.5||aK.z>0.?1.:.2); vA.rgb*=wk; vB.rgb*=mix(vec3(1.),wk,.5);'; // leaves and their dark heart take the whole tint, bark and stone a little

function wire(s, extra = {}) { Object.assign(s.uniforms, U, extra); return s; }
/** wonder: the version for plants with power, with their own motion and light. */
export function plantMaterial(wonder) {
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }); m.alphaToCoverage = true; if (wonder) m.defines = { ...m.defines, WONDER: 1 };
  m.onBeforeCompile = (s) => { wire(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\n${PLANT_V}`)
      .replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n#ifdef WONDER\n objectNormal=actN(objectNormal,instanceMatrix);\n#endif')
      .replace('#include <begin_vertex>', `fade(distance(uEye,instanceMatrix[3].xyz)); vec3 transformed=bend(position,instanceMatrix,false); ${VARY} ${TINT} vN2=normalize(mat3(instanceMatrix)*objectNormal); if(aK.x<31.5&&uUnder_(vN2)) {}`.replace(' if(aK.x<31.5&&uUnder_(vN2)) {}', ''))
      .replace('#include <worldpos_vertex>', `#include <worldpos_vertex>\n#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHTS > 0\n if(aK.x>31.5) worldPosition.xyz+=uSunW*.55*min(1.6,length(instanceMatrix[0].xyz)+.2);\n#endif`).replace('#include <shadowmap_pars_vertex>', '#include <shadowmap_pars_vertex>\nuniform vec3 uSunW;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\n#ifdef WONDER\nvarying float vGl;\n#endif\n${PLANT_F}`).replace('#include <map_fragment>', `diffuseColor=paintIt();\n#ifdef WONDER\n totalEmissiveRadiance+=gEm*min(vGl,2.4)*(.3+.6*uNight);\n#else\n totalEmissiveRadiance+=gEm*(.16+1.0*uNight);\n#endif\n`).replace('#include <color_fragment>', '')
      .replace('#include <normal_fragment_begin>', BUMP_F).replace('#include <lights_lambert_pars_fragment>', LIGHT_F).replace('#include <opaque_fragment>', `${SKY_F}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => (wonder ? 'flora-wonder' : 'flora'); return m;
}
U.uSunW = { value: new THREE.Vector3(0.4, 0.8, 0.3) };
export function plantDepth(wonder) {
  const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); if (wonder) m.defines = { ...m.defines, WONDER: 1, SHADE: 1 };
  m.onBeforeCompile = (s) => { wire(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\n${PLANT_V}`).replace('#include <begin_vertex>', `fade(distance(uEye,instanceMatrix[3].xyz)); vec3 transformed=bend(position,instanceMatrix,false); ${VARY} ${TINT} vN2=normal;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D uAtlas; varying vec4 vM; varying vec2 vU;`).replace('#include <map_fragment>', 'if(vM.x>31.5&&texture2D(uAtlas,vU).a<.42) discard;');
  };
  m.customProgramCacheKey = () => (wonder ? 'flora-wonder-depth' : 'flora-depth'); return m;
}

// ---- pictures of trees for the distance ---------------------------------------------------------------------------
export function bakeMaterial() { // writes paint + coverage and direction + glow into two pictures
  return new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, side: THREE.DoubleSide, uniforms: { ...U, uFilm: { value: new THREE.Vector4() }, uSnowfall: { value: 0 } }, // painted once: never with the snow of today on it
    vertexShader: `#define attribute in\n#define varying out\n${HEAD_V}\n${PLANT_V}\nvoid main(){ vec3 p=bend(position,modelMatrix,true); ${VARY} vN2=normal; vec4 ip=iVar*0.; gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(p+ip.xyz+vec3(iLod*0.,0.),1.); }`,
    fragmentShader: `precision highp float; precision highp sampler2DArray;\n#define varying in\n#define texture2D texture\n${PLANT_F}\nlayout(location=0) out vec4 o0; layout(location=1) out vec4 o1;\nvoid main(){ vec4 c=paintIt(); if(c.a<.5) discard; o0=vec4(sqrt(clamp(c.rgb,0.,1.)),1.); float e=clamp(max(gEm.r,max(gEm.g,gEm.b))*.25,0.,1.); o1=vec4(normalize(vN2)*.5+.5,1.-e); }` });
}
export function farMaterial() { // instanced picture cards: iPos = place, iSize = half width, height, foot, slot; iTurn = yaw, scale, warmth, brightness
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }); m.alphaToCoverage = true;
  m.onBeforeCompile = (s) => { wire(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\nattribute vec3 iPos; attribute vec4 iSize,iTurn; attribute vec2 iLod; uniform vec3 uFarG; varying vec4 vUV2,vCell; varying vec4 vI; varying vec3 vTint;`)
      .replace('#include <beginnormal_vertex>', 'vec3 objectNormal=vec3(0.,1.,0.);')
      .replace('#include <begin_vertex>', `vec3 to=uEye-iPos; float ed=length(to); vec2 f=normalize(to.xz+vec2(1e-4,0.)); float tilt=clamp(to.y/ed,-1.,1.)*.75; vec3 rt=vec3(f.y,0.,-f.x),up=normalize(vec3(-f.x*tilt,1.,-f.y*tilt));
        float sc=iTurn.y*(iLod.x>0.?step(iLod.x*.9,ed):1.)*(iLod.y<0.?1.-smoothstep(iLod.y*-.84,-iLod.y,ed):step(ed,iLod.y)),h=position.y*iSize.y+iSize.z; float sway=.012*uWind.z*position.y*position.y*iSize.y*(gust(iPos.xz)*1.3-.2)*min(1.,60./iSize.y); vec3 transformed=iPos+(rt*(position.x*iSize.x+sway*dot(uWind.xy,rt.xz))+up*h)*sc;
        float vw=fract((atan(f.x,f.y)-iTurn.x)/6.2831853+1.)*8.,v0=floor(vw),v1=mod(v0+1.,8.); vec2 u=vec2(position.x*.5+.5,position.y); float cx=mod(iSize.w,2.)*8.,cy=floor(iSize.w/2.); vCell=vec4(cx+mod(v0,8.),cy,cx+v1,cy);
        vUV2=vec4((vec2(cx+mod(v0,8.),cy)+u)/uFarG.xz,(vec2(cx+v1,cy)+u)/uFarG.xz); vI=vec4(fract(vw),sin(iTurn.x),cos(iTurn.x),1.); vTint=iTurn.w*mix(vec3(1.),hue(iTurn.z),.88);`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D uFar,uFarN; uniform vec3 uFarG; uniform float uNight,uCut,uSnowfall; uniform vec4 uFilm; varying vec4 vUV2,vCell; varying vec4 vI; varying vec3 vTint; float gWrap=.3,gTr=.35,gGl=0.,gIn=.35; vec3 gN;`)
      .replace('#include <map_fragment>', `vec2 gx=dFdx(vUV2.xy)*1.25,gy=dFdy(vUV2.xy)*1.25,dx=gx*uFarG.xz*uFarG.y,dy=gy*uFarG.xz*uFarG.y; float lq=max(0.,.5*log2(max(dot(dx,dx),dot(dy,dy)))),ee=min(.5*exp2(ceil(lq))/uFarG.y,.25),mx=smoothstep(.3,.7,vI.x); // two of the eight pictures melt into each other
        vec4 t=vec4(0.),n4=vec4(0.); if(mx<1.){ vec2 ce=floor(vCell.xy+.5),fu=(ce+clamp(vUV2.xy*uFarG.xz-ce,ee,1.-ee))/uFarG.xz; t+=textureGrad(uFar,fu,gx,gy)*(1.-mx); n4+=textureGrad(uFarN,fu,gx,gy)*(1.-mx); } if(mx>0.){ vec2 ce=floor(vCell.zw+.5),fu=(ce+clamp(vUV2.zw*uFarG.xz-ce,ee,1.-ee))/uFarG.xz; t+=textureGrad(uFar,fu,gx,gy)*mx; n4+=textureGrad(uFarN,fu,gx,gy)*mx; }
        float lv=min(lq,3.); float al=t.a*(1.+lv*.4); al=clamp((al-.42)/max(fwidth(al),.05)+.5,0.,1.); if(al<uCut) discard; vec3 cc=t.rgb/max(t.a,.05); diffuseColor=vec4(cc*cc*vTint,al);
        vec3 on=n4.rgb/max(t.a,.05)*2.-1.; on=normalize(on+vec3(0.,.001,0.)); gN=vec3(on.x*vI.z+on.z*vI.y,on.y,on.z*vI.z-on.x*vI.y); { float w=max(uSnowfall,uFilm.w*.8); if(w>.02) diffuseColor.rgb=mix(diffuseColor.rgb,uSnowfall>uFilm.w*.8?vec3(.76,.82,.90):uFilm.rgb*.8,smoothstep(.55-w*.42,1.-w*.25,on.y)*w*.70); } totalEmissiveRadiance+=cc*cc*clamp(1.-n4.a/max(t.a,.05),0.,1.)*4.*(.16+1.0*uNight);`).replace('#include <color_fragment>', '')
      .replace('#include <normal_fragment_begin>', 'vec3 normal=normalize((viewMatrix*vec4(gN,0.)).xyz); vec3 nonPerturbedNormal=normal;').replace('#include <lights_lambert_pars_fragment>', LIGHT_F).replace('#include <opaque_fragment>', `${SKY_F}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'flora-far'; return m;
}

// ---- grass --------------------------------------------------------------------------------------------------------
// iA = place + height, iB = ground slope x, z, turn, random; iR and iG = root and tip colour, iR.a = width, iG.a = how stiff
export function grassMaterial(range, thin, at) { // thin = how much is left far out, at = the middle of the meadow (the eye, or the player when the camera is far away)
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide });
  m.onBeforeCompile = (s) => { wire(s, { uRange: range, uThin: thin || { value: 0.14 }, uAt: at || { value: new THREE.Vector2() } });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\nattribute vec4 iA,iB,iR,iG; uniform float uRange,uThin,uSnowfall,uGust; uniform vec4 uFilm; uniform vec2 uAt; varying vec3 vC; varying float vH;`)
      .replace('#include <beginnormal_vertex>', `vec3 gn=normalize(vec3(iB.x,1.,iB.y)); float ca=cos(iB.z),sa=sin(iB.z); vec3 q=position; q.xz=mat2(ca,sa,-sa,ca)*q.xz; vec2 sd=mat2(ca,sa,-sa,ca)*normal.xz; vec3 objectNormal=normalize(gn+vec3(sd.x,0.,sd.y)*.2);`)
      .replace('#include <begin_vertex>', `float t=uv.y,dist=distance(uAt,iA.xz); float dt=clamp((dist/uRange-.1)/.62,0.,1.),den=1.-(1.-uThin)*dt*(2.-dt); float keep=smoothstep(0.,.14,den-iB.w*1.0+.06*(1.-iB.w))*(1.-smoothstep(uRange*.62,uRange,dist+uRange*.2*iB.w)); float hh=iA.w*keep*(.62+.5*fract(uv.x*7.13+iB.w*3.7)); float mw=mown(iA.xyz,fract(iB.w*7.7)); hh=mix(hh,min(hh,.07+hh*.13),mw); float wd=(.4+iR.a*1.4)*(1.+dist*.01)*pow(den,-.5);
        vec3 root=iA.xyz; root.y+=-(q.x*iB.x+q.z*iB.y)-.03; float g=gust(iA.xz+q.xz*.4),stf=1.-iG.a*.75; if(uGust>.02){ float w1=sin(dot(iA.xz,uWind.xy)*.15-uT*1.6+(g-.5)*2.); g=mix(g,.15+1.05*smoothstep(-.1,1.,w1),uGust*.85); } vec2 lean=sd*(.22+.5*fract(uv.x*3.7))*hh*.9; lean+=uWind.xy*uWind.z*hh*stf*(.12+.62*g); lean+=vec2(sin(uT*2.3+iB.w*40.+uv.x*9.),cos(uT*1.9+iB.w*30.+uv.x*7.))*.05*hh*uWind.z*stf;
        float dn=0.; for(int i=0;i<4;i++){ vec2 d=iA.xz+q.xz-uPush[i].xz; float r=uPush[i].w,l=length(d); if(l<r&&abs(uPush[i].y-iA.y)<2.5){ float k=1.-l/r; k=k*k*(3.-2.*k); lean+=d/max(l,.05)*k*hh*1.05; dn=max(dn,k); } }
        float fl=0.; for(int i=0;i<8;i++){ if(i>=uFeetN) break; vec2 d=iA.xz+q.xz-uFeet[i].xz; float r=uFeet[i].w,l=length(d); if(l<r*1.3&&abs(uFeet[i].y-iA.y)<3.){ float k=(1.-smoothstep(r*.75,r*1.3,l))*uFeetK[i]; lean+=(d/max(l,.05)*.7+sd*.6)*k*hh*1.3; fl=max(fl,k); } }
        float ll=length(lean); lean*=min(1.,hh*.92/max(ll,1e-4)); ll=min(ll,hh*.92); float up=sqrt(max(hh*hh-ll*ll,.0004)); vec3 transformed=root+vec3(q.x,0.,q.z)*(.85+.15*keep); vec2 side=vec2(-sd.y,sd.x); transformed.xz+=side*position.y*wd; float cv=t*t*.55+t*.45; transformed.xz+=lean*cv; transformed.y+=up*t*(1.-dn*.35)*(1.-min(fl,1.)*.88);
        float fk=smoothstep(12.,uRange*.55,dist); /* far out a blade is a pixel: one calm tone, or it sparkles black and white */ vH=t*(1.-.85*fk); vec3 cr=lin(iR.rgb),ct=lin(iG.rgb); ct=mix(ct,cr*1.2,.85*fk); vC=mix(cr,ct,mix(t*t*.35+t*.65,.6,fk))*mix((.82+.36*fract(iB.w*13.7+uv.x*2.3))*mix(.74,1.,smoothstep(0.,.5,t)),1.,.85*fk); vC*=1.+(.16+.22*uGust)*(g-.5)*t*uWind.z; vC=mix(vC,vec3(.80,.86,.93),uSnowfall*.80*smoothstep(.25,.95,t)); vC=mix(vC,uFilm.rgb*.8,uFilm.w*.42*smoothstep(.2,.9,t));`)
      .replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\n#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHTS > 0\n worldPosition.y+=.05;\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vC; varying float vH; float gWrap=.55,gTr=.0,gGl=0.,gIn=0.; ').replace('#include <map_fragment>', 'gTr=.75*vH; diffuseColor=vec4(vC,1.);').replace('#include <color_fragment>', '').replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;').replace('#include <lights_lambert_pars_fragment>', LIGHT_F);
  };
  m.customProgramCacheKey = () => 'flora-grass'; return m;
}
export { HEAD_V, GRID };
