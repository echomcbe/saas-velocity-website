// One painted material for every plant, tree and rock, its shadow version, the far picture version and the grass.
// Vertex data: aA = colour A + shade, aB = colour B + glow, aK = mode (0..15 surface layer, 32 fixed leaf card, 33 card that turns to the eye), sway, flutter, phase; aX = card corner, or for solids moss cover (negative = glowing veins) and gloss.
// Per plant: iVar = warmth, brightness, phase, how far it bends away from walkers; iLod = distance where it fades in, and where it ends:
// positive = the next, simpler version already stands there and takes over at once; negative = nothing follows, so it thins out softly.
import * as THREE from 'three';
import { GRID } from './paint.js';

export const U = {
  uT: { value: 0 }, uWind: { value: new THREE.Vector4(0.86, 0.5, 1, 0.5) }, uEye: { value: new THREE.Vector3() }, uPush: { value: [0, 1, 2, 3].map(() => new THREE.Vector4(0, -999, 0, 0.01)) },
  uAtlas: { value: null }, uSurf: { value: null }, uAtlasN: { value: 2048 }, uNight: { value: 0 }, uFoliage: { value: 1 }, uFar: { value: null }, uFarN: { value: null }, uFarG: { value: new THREE.Vector2(16, 128) }, uUnder: { value: 0 },
};

const HEAD_V = /* glsl */`
uniform float uT; uniform vec4 uWind; uniform vec3 uEye; uniform vec4 uPush[4];
vec3 lin(vec3 c){ return c*(c*(c*.305306+.682171)+.012523); }
// slow waves of wind that travel over the land
float gust(vec2 p){ float a=dot(p,uWind.xy); return clamp(.5+.32*sin(a*.055-uT*1.15)+.24*sin(a*.021+p.x*.013-uT*.62)+.12*sin(a*.13+p.y*.09-uT*2.1),0.,1.3); }
`;
const PLANT_V = /* glsl */`
attribute vec4 aA,aB,aK; attribute vec3 aX; attribute vec4 iVar; attribute vec2 iLod;
varying vec4 vA,vB,vM; varying vec2 vU,vF; varying vec3 vN2;
vec3 bend(vec3 p,mat4 M,bool still){
  mat3 im=mat3(M); float s2=dot(im[0],im[0]); vec3 org=M[3].xyz;
  if(aK.x>32.5){ vec3 R=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),Q=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]),Z=vec3(viewMatrix[0][2],viewMatrix[1][2],viewMatrix[2][2]); p+=((R*aX.x+Q*aX.y+Z*aX.z)*im)*inversesqrt(s2); }
  if(still) return p;
  vec3 w=(M*vec4(p,1.)).xyz,o=vec3(0.); float sw=aK.y*.01,fl=aK.z/255.,ph=aK.w*.0246+iVar.z*6.28,g=gust(org.xz),st=uWind.z;
  if(sw>0.||fl>0.){ o.xz+=uWind.xy*sw*st*(.25+1.15*g); o+=vec3(sin(uT*1.35+ph),.35*sin(uT*1.9+ph*1.7),cos(uT*1.1+ph*1.3))*sw*.32*(.4+st*.6);
    o+=vec3(sin(uT*4.3+ph*3.+w.y*2.1),sin(uT*5.1+w.x*1.7+ph),cos(uT*4.7+w.z*1.9+ph*2.))*fl*.045*(.3+g*st); o.y-=dot(o.xz,o.xz)*.12/max(.5,sw+.5); }
  if(iVar.w>0.){ float h=max(0.,w.y-org.y); for(int i=0;i<4;i++){ vec2 d=w.xz-uPush[i].xz; float r=uPush[i].w,l=length(d); if(l<r&&abs(uPush[i].y-org.y)<2.5){ float k=1.-l/r; k*=k*iVar.w; o.xz+=d/max(l,.05)*k*min(h,1.2)*1.1; o.y-=k*h*.6; } } }
  return p+(o*im)/s2;
}
`;
export const PLANT_F = /* glsl */`
uniform sampler2D uAtlas; uniform mediump sampler2DArray uSurf; uniform float uT,uAtlasN,uNight;
varying vec4 vA,vB,vM; varying vec2 vU,vF; varying vec3 vN2;
float gWrap=0.,gTr=0.,gGl=0.; vec3 gEm=vec3(0.); float gH=0.,gBump=0.;
float cut(float a,vec2 uv,float n){ vec2 x=dFdx(uv*n),y=dFdy(uv*n); float l=max(0.,.5*log2(max(dot(x,x),dot(y,y)))); return a*(1.+l*.32); }
void fadeOut(){ if(vF.x<1.||vF.y<1.){ float d=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715)))); if(d>=vF.y||d<1.-vF.x) discard; } }
vec4 paintIt(){
  vec3 c; float a=1.;
  if(vM.x>31.5){ vec4 t=texture2D(uAtlas,vU); a=cut(t.a,vU,uAtlasN); if(a<.3) discard; a=clamp((a-.5)/max(fwidth(a),.0001)+.5,0.,1.); float v=t.r*2.; c=mix(vA.rgb,vB.rgb,t.g)*v*mix(1.,v,.75)*vA.a; gWrap=.5; gTr=t.b*vA.a; gEm=vB.rgb*(vB.a*4.*t.g*v); }
  else { vec4 t=texture(uSurf,vec3(vU,floor(vM.x+.5))); float v=t.r*2.; vec3 A=vA.rgb*v*mix(1.,v,.75); float up=normalize(vN2).y,m=vM.y>0.?smoothstep(1.-vM.y*1.15,1.25-vM.y*1.15,up+(t.r-.5)*.6):0.; c=mix(A,vB.rgb*mix(1.,v,.7),max(t.g*.55*step(-.5,vM.y),m))*vA.a; gH=t.b; gBump=(1.-m*.7); gWrap=.12+m*.25; gGl=vM.z*(1.-m);
    gEm=vM.y<-.5?vB.rgb*vB.a*16.*smoothstep(.40,.26,t.r):mix(vA.rgb,vB.rgb,.35)*v*vB.a*3.; gTr=vM.z>.6?.35:0.; }
  return vec4(c,a);
}`;
// Soft wrapped light, light shining through leaves, a small highlight on glossy things
const LIGHT_F = /* glsl */`
varying vec3 vViewPosition;
struct LambertMaterial { vec3 diffuseColor; float specularStrength; };
void RE_Direct_Lambert(const in IncidentLight directLight,const in vec3 geometryPosition,const in vec3 geometryNormal,const in vec3 geometryViewDir,const in vec3 geometryClearcoatNormal,const in LambertMaterial material,inout ReflectedLight reflectedLight){
  float nl=dot(geometryNormal,directLight.direction),d=clamp((nl+gWrap)/(1.+gWrap),0.,1.); d=mix(d,d*d*(3.-2.*d),.35); vec3 B=BRDF_Lambert(material.diffuseColor);
  reflectedLight.directDiffuse+=d*directLight.color*B;
  if(gTr>0.){ float t=pow(clamp(dot(geometryViewDir,-directLight.direction)*.55+.45,0.,1.),3.)*(.35+.65*clamp(.6-nl*.7,0.,1.)); reflectedLight.directDiffuse+=directLight.color*B*vec3(1.25,1.12,.55)*t*gTr*.9; }
  if(gGl>0.){ vec3 h=normalize(directLight.direction+geometryViewDir); float s=pow(clamp(dot(geometryNormal,h),0.,1.),mix(12.,140.,gGl)); reflectedLight.directSpecular+=directLight.color*s*gGl*gGl*step(0.,nl)*.9; }
}
void RE_IndirectDiffuse_Lambert(const in vec3 irradiance,const in vec3 geometryPosition,const in vec3 geometryNormal,const in vec3 geometryViewDir,const in vec3 geometryClearcoatNormal,const in LambertMaterial material,inout ReflectedLight reflectedLight){ reflectedLight.indirectDiffuse+=irradiance*BRDF_Lambert(material.diffuseColor); }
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
const TINT = 'float wm=iVar.x; vec3 wk=iVar.y*(wm>0.?mix(vec3(1.),vec3(1.2,1.0,.62),wm):mix(vec3(1.),vec3(.78,1.0,1.12),-wm)); vA.rgb*=wk; vB.rgb*=mix(vec3(1.),wk,.5); float ed=distance(uEye,instanceMatrix[3].xyz); vF=vec2(iLod.x>0.?smoothstep(iLod.x*.9,iLod.x*.975,ed):1.,iLod.y<0.?1.-smoothstep(iLod.y*-.84,-iLod.y,ed):step(ed,iLod.y));';

function wire(s, extra = {}) { Object.assign(s.uniforms, U, extra); return s; }
export function plantMaterial() {
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }); m.alphaToCoverage = true;
  m.onBeforeCompile = (s) => { wire(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\n${PLANT_V}`)
      .replace('#include <begin_vertex>', `vec3 transformed=bend(position,instanceMatrix,false); ${VARY} ${TINT} vN2=normalize(mat3(instanceMatrix)*normal); if(aK.x<31.5&&uUnder_(vN2)) {}`.replace(' if(aK.x<31.5&&uUnder_(vN2)) {}', ''))
      .replace('#include <worldpos_vertex>', `#include <worldpos_vertex>\n#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHTS > 0\n if(aK.x>31.5) worldPosition.xyz+=uSunW*.55*min(1.6,length(instanceMatrix[0].xyz)+.2);\n#endif`).replace('#include <shadowmap_pars_vertex>', '#include <shadowmap_pars_vertex>\nuniform vec3 uSunW;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\n${PLANT_F}`).replace('#include <map_fragment>', 'fadeOut(); diffuseColor=paintIt(); totalEmissiveRadiance+=gEm*(.16+1.0*uNight);').replace('#include <color_fragment>', '')
      .replace('#include <normal_fragment_begin>', BUMP_F).replace('#include <lights_lambert_pars_fragment>', LIGHT_F).replace('#include <opaque_fragment>', `${SKY_F}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'flora'; return m;
}
U.uSunW = { value: new THREE.Vector3(0.4, 0.8, 0.3) };
export function plantDepth() {
  const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide });
  m.onBeforeCompile = (s) => { wire(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\n${PLANT_V}`).replace('#include <begin_vertex>', `vec3 transformed=bend(position,instanceMatrix,false); ${VARY} ${TINT} vN2=normal;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D uAtlas; varying vec4 vM; varying vec2 vU,vF;`).replace('#include <map_fragment>', 'if(vF.x<.5||vF.y<.5) discard; if(vM.x>31.5&&texture2D(uAtlas,vU).a<.42) discard;');
  };
  m.customProgramCacheKey = () => 'flora-depth'; return m;
}

// ---- pictures of trees for the distance ---------------------------------------------------------------------------
export function bakeMaterial() { // writes paint + coverage and direction + glow into two pictures
  return new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, side: THREE.DoubleSide, uniforms: { ...U },
    vertexShader: `#define attribute in\n#define varying out\n${HEAD_V}\n${PLANT_V}\nvoid main(){ vec3 p=bend(position,modelMatrix,true); ${VARY} vF=vec2(1.); vN2=normal; vec4 ip=iVar*0.; gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(p+ip.xyz+vec3(iLod*0.,0.),1.); }`,
    fragmentShader: `precision highp float; precision highp sampler2DArray;\n#define varying in\n#define texture2D texture\n${PLANT_F}\nlayout(location=0) out vec4 o0; layout(location=1) out vec4 o1;\nvoid main(){ vec4 c=paintIt(); if(c.a<.5) discard; o0=vec4(sqrt(clamp(c.rgb,0.,1.)),1.); float e=clamp(max(gEm.r,max(gEm.g,gEm.b))*.25,0.,1.); o1=vec4(normalize(vN2)*.5+.5,1.-e); }` });
}
export function farMaterial() { // instanced picture cards: iPos = place, iSize = half width, height, foot, slot; iTurn = yaw, scale, warmth, brightness
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }); m.alphaToCoverage = true;
  m.onBeforeCompile = (s) => { wire(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\nattribute vec3 iPos; attribute vec4 iSize,iTurn; attribute vec2 iLod; uniform vec2 uFarG; varying vec4 vUV2,vCell; varying vec4 vI; varying vec3 vTint; varying vec2 vF; varying float vGy;`)
      .replace('#include <beginnormal_vertex>', 'vec3 objectNormal=vec3(0.,1.,0.);')
      .replace('#include <begin_vertex>', `vec3 to=uEye-iPos; float ed=length(to); vec2 f=normalize(to.xz+vec2(1e-4,0.)); float tilt=clamp(to.y/ed,-1.,1.)*.75; vec3 rt=vec3(f.y,0.,-f.x),up=normalize(vec3(-f.x*tilt,1.,-f.y*tilt));
        float sc=iTurn.y,h=position.y*iSize.y+iSize.z; float sway=.012*uWind.z*position.y*position.y*iSize.y*(gust(iPos.xz)*1.3-.2)*min(1.,60./iSize.y); vec3 transformed=iPos+(rt*(position.x*iSize.x+sway*dot(uWind.xy,rt.xz))+up*h)*sc;
        float vw=fract((atan(f.x,f.y)-iTurn.x)/6.2831853+1.)*8.,v0=floor(vw),v1=mod(v0+1.,8.); vec2 u=vec2(position.x*.5+.5,position.y); float cx=mod(iSize.w,2.)*8.,cy=floor(iSize.w/2.); vCell=vec4(cx+mod(v0,8.),cy,cx+v1,cy);
        vUV2=vec4((vec2(cx+mod(v0,8.),cy)+u)/uFarG.x,(vec2(cx+v1,cy)+u)/uFarG.x); vI=vec4(fract(vw),sin(iTurn.x),cos(iTurn.x),1.); float wm=iTurn.z; vTint=iTurn.w*(wm>0.?mix(vec3(1.),vec3(1.2,1.0,.62),wm):mix(vec3(1.),vec3(.78,1.0,1.12),-wm)); vGy=position.y; vF=vec2(iLod.x>0.?smoothstep(iLod.x*.9,iLod.x*.975,ed):1.,iLod.y<0.?1.-smoothstep(iLod.y*-.84,-iLod.y,ed):step(ed,iLod.y));`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D uFar,uFarN; uniform vec2 uFarG; uniform float uNight; varying vec4 vUV2,vCell; varying vec4 vI; varying vec3 vTint; varying vec2 vF; varying float vGy; float gWrap=.45,gTr=.5,gGl=0.; vec3 gN;`)
      .replace('#include <map_fragment>', `float dt=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715)))); if(dt>=vF.y||dt<1.-vF.x) discard; bool sd=fract(dt*7.31)<smoothstep(.38,.62,vI.x); vec2 fu=sd?vUV2.zw:vUV2.xy,ce=floor((sd?vCell.zw:vCell.xy)+.5),gx=dFdx(vUV2.xy),gy=dFdy(vUV2.xy); vec2 dx=gx*uFarG.x*uFarG.y,dy=gy*uFarG.x*uFarG.y; float lq=max(0.,.5*log2(max(dot(dx,dx),dot(dy,dy)))),ee=min(.5*exp2(ceil(lq))/uFarG.y,.25); fu=(ce+clamp(fu*uFarG.x-ce,ee,1.-ee))/uFarG.x; /* never look into the picture next door */ vec4 t=textureGrad(uFar,fu,gx,gy),n4=textureGrad(uFarN,fu,gx,gy); float lv=min(lq,3.); float al=t.a*(1.+lv*.4); if(al<.4) discard; vec3 cc=t.rgb/max(t.a,.05); diffuseColor=vec4(cc*cc*vTint,1.);
        vec3 on=n4.rgb/max(t.a,.05)*2.-1.; on=normalize(on+vec3(0.,.001,0.)); gN=vec3(on.x*vI.z+on.z*vI.y,on.y,on.z*vI.z-on.x*vI.y); totalEmissiveRadiance+=cc*cc*clamp(1.-n4.a/max(t.a,.05),0.,1.)*4.*(.16+1.0*uNight);`).replace('#include <color_fragment>', '')
      .replace('#include <normal_fragment_begin>', 'vec3 normal=normalize((viewMatrix*vec4(gN,0.)).xyz); vec3 nonPerturbedNormal=normal;').replace('#include <lights_lambert_pars_fragment>', LIGHT_F).replace('#include <opaque_fragment>', `${SKY_F}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'flora-far'; return m;
}

// ---- grass --------------------------------------------------------------------------------------------------------
// iA = place + height, iB = ground slope x, z, turn, random; iR and iG = root and tip colour, iR.a = width, iG.a = how stiff
export function grassMaterial(range) {
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide });
  m.onBeforeCompile = (s) => { wire(s, { uRange: range });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD_V}\nattribute vec4 iA,iB,iR,iG; uniform float uRange; varying vec3 vC; varying float vH;`)
      .replace('#include <beginnormal_vertex>', `vec3 gn=normalize(vec3(iB.x,1.,iB.y)); float ca=cos(iB.z),sa=sin(iB.z); vec3 q=position; q.xz=mat2(ca,sa,-sa,ca)*q.xz; vec2 sd=mat2(ca,sa,-sa,ca)*normal.xz; vec3 objectNormal=normalize(gn+vec3(sd.x,0.,sd.y)*.2);`)
      .replace('#include <begin_vertex>', `float t=uv.y,dist=distance(uEye.xz,iA.xz); float den=mix(1.,.34,smoothstep(uRange*.14,uRange*.8,dist)); float keep=smoothstep(0.,.14,den-iB.w*1.0+.06*(1.-iB.w))*smoothstep(uRange,uRange*.8,dist); float hh=iA.w*keep*(.62+.5*fract(uv.x*7.13+iB.w*3.7)); float wd=(.4+iR.a*1.4)*(1.+dist*.012)*pow(den,-.6);
        vec3 root=iA.xyz; root.y+=-(q.x*iB.x+q.z*iB.y)-.03; float g=gust(iA.xz+q.xz*.4),stf=1.-iG.a*.75; vec2 lean=sd*(.22+.5*fract(uv.x*3.7))*hh*.9; lean+=uWind.xy*uWind.z*hh*stf*(.12+.62*g); lean+=vec2(sin(uT*2.3+iB.w*40.+uv.x*9.),cos(uT*1.9+iB.w*30.+uv.x*7.))*.05*hh*uWind.z*stf;
        float dn=0.; for(int i=0;i<4;i++){ vec2 d=iA.xz+q.xz-uPush[i].xz; float r=uPush[i].w,l=length(d); if(l<r&&abs(uPush[i].y-iA.y)<2.5){ float k=1.-l/r; k=k*k*(3.-2.*k); lean+=d/max(l,.05)*k*hh*1.05; dn=max(dn,k); } }
        float ll=length(lean); lean*=min(1.,hh*.92/max(ll,1e-4)); ll=min(ll,hh*.92); float up=sqrt(max(hh*hh-ll*ll,.0004)); vec3 transformed=root+vec3(q.x,0.,q.z)*(.85+.15*keep); vec2 side=vec2(-sd.y,sd.x); transformed.xz+=side*position.y*wd; float cv=t*t*.55+t*.45; transformed.xz+=lean*cv; transformed.y+=up*t*(1.-dn*.35);
        vH=t; vec3 cr=lin(iR.rgb),ct=lin(iG.rgb); ct=mix(ct,cr*1.25,.72*smoothstep(uRange*.4,uRange*.95,dist)); vC=mix(cr,ct,t*t*.35+t*.65)*(.82+.36*fract(iB.w*13.7+uv.x*2.3))*mix(.74,1.,smoothstep(0.,.5,t)); vC*=1.+.16*(g-.5)*t*uWind.z;`)
      .replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\n#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHTS > 0\n worldPosition.y+=.05;\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vC; varying float vH; float gWrap=.55,gTr=.0,gGl=0.; ').replace('#include <map_fragment>', 'gTr=.75*vH; diffuseColor=vec4(vC,1.);').replace('#include <color_fragment>', '').replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;').replace('#include <lights_lambert_pars_fragment>', LIGHT_F);
  };
  m.customProgramCacheKey = () => 'flora-grass'; return m;
}
export { HEAD_V, GRID };
