// Everything wet: the open sea with real waves, rivers and waterfalls that follow their beds, lakes, hot springs, the pink salt lake, cloud pools, and lava.
import * as THREE from 'three';
import { smooth, clamp } from '../util.js';
import * as Y from './layout.js';
import { lakeR, lakeEdge } from './shape.js';
import { G, GLSL_COMMON, CAST_GLSL, clipGeometry, CLIP_GLSL } from './gfx.js';
// The shade of houses, masts and trees on the water, and the lamps of a village drawn out into long streaks (maps of shade.js)
const ON_WATER = /* glsl */`${CAST_GLSL} uniform highp sampler2D rwLamp;
  vec3 lampAt(vec2 q){ q=(q-rwW[17].xy)*rwW[17].z; float e=max(abs(q.x),abs(q.y)); return e<1.?textureLod(rwLamp,q*.5+.5,0.).rgb*(1.-smoothstep(.8,1.,e)):vec3(0.); }
  vec3 lampWater(vec3 p,vec3 R,float F){ if(rwW[2].y<.01) return vec3(0.); vec2 s=R.xz/max(R.y,.10); return ((lampAt(p.xz+s*1.6)+lampAt(p.xz+s*3.4))*(.10+.9*F)*.5+lampAt(p.xz)*.05)*rwW[2].y; }`;

// direction x, z, wavelength, amplitude. The same table drives the shader and the height under a swimmer.
const WV = [[0.86, 0.5, 64, 0.60], [0.35, 0.94, 39, 0.36], [-0.5, 0.87, 23, 0.20], [0.97, -0.26, 13.5, 0.11], [0.1, -0.99, 8.2, 0.06]];
export const sea = { time: 0, swell: 1 };
export function waveY(x, z, depth, open) { if (depth < 0) return 0; const a = smooth(0, 9, depth) * (0.12 + 0.88 * open) * sea.swell; let y = 0; for (const w of WV) { const k = 6.2831853 / w[2]; y += w[3] * Math.sin((w[0] * x + w[1] * z) * k - Math.sqrt(9.8 * k) * sea.time); } return y * a; }
const uSwell = { value: 1 }, MIRE = Y.REGIONS.mirefen;

const REFLECT = /* glsl */`
uniform sampler2D uPalA,uPalR; uniform vec4 uIs[NI];
vec3 ground(vec3 p){ vec4 a=texture2D(uCtrl1,wuv(p.xz)); vec4 t=textureLod(uNrm,wuv(p.xz),1.); vec3 n=Nd(t); vec3 c=textureLod(uPalA,wuv(p.xz),1.).rgb,r=textureLod(uPalR,wuv(p.xz),1.).rgb; c=mix(c*c,r*r,smoothstep(.2,.36,1.-n.y)); c=mix(c,c*.45+vec3(.40,.355,.28),smoothstep(4.5,2.,p.y)*smoothstep(.3,.15,1.-n.y)); c=mix(c,vec3(.035,.075,.02),a.r*.75); c=mix(c,vec3(.8,.86,.95),a.g*smoothstep(.6,.35,1.-n.y)); return c*(uSunCol*max(dot(n,uSunDir),0.)*terrainSun(p+vec3(0.,2.,0.))*.32+uAmb*.62*t.b); }
vec3 trace(vec3 o,vec3 d){ vec3 sky=skyAt(normalize(vec3(d.x,max(d.y,.012),d.z))); float best=1e9; vec3 hc=vec3(0.);
  #if RT>0
  if(d.y>.03) for(int i=0;i<NI;i++){ vec4 s=uIs[i]; vec3 r=vec3(s.w,s.w*.5,s.w),c=vec3(s.x,s.y-s.w*.36,s.z),q=(o-c)/r,e=d/r; float A=dot(e,e),B=dot(q,e),C=dot(q,q)-1.,D=B*B-A*C; if(D>0.){ float t=(-B-sqrt(D))/A; if(t>0.&&t<best){ best=t; vec3 p=o+d*t,n=normalize((p-c)/r/r); hc=mix(vec3(.16,.13,.17),vec3(.10,.16,.05),smoothstep(-.1,.35,n.y))*(uSunCol*max(dot(n,uSunDir),0.)*.32+uAmb*.6); } } }
  float t=3.,pt=0.; for(int i=0;i<RT;i++){ vec3 p=o+d*t; float h=Hf(p.xz); if(p.y<h){ float a=pt,b=t; for(int k=0;k<4;k++){ float m=(a+b)*.5; vec3 q=o+d*m; if(q.y<Hf(q.xz)) b=m; else a=m; } if(b<best){ best=b; vec3 q=o+d*b; hc=ground(q); } break; } if(p.y>700.||t>3200.) break; pt=t; t+=max((p.y-h)*.6,2.+t*.075); }
  #endif
  if(best<1e8) return mix(hc,skyAt(normalize(vec3(d.x,.03,d.z)))*uFogTint,1.-exp(-best*.00035*uFog.x)); return sky; }
// Light in, light out: bed seen through the water, colour of the water itself, mirror on top.
vec3 waterBody(vec3 bed,vec3 absorb,vec3 scat,float path,vec3 light){ vec3 ab=exp(-path*absorb); return bed*light*ab+scat*light*(1.-ab)*1.5; }
float glint(vec3 n,vec3 V,float rough){ vec3 h=normalize(V+uSunDir); float nh=max(dot(n,h),0.),a2=rough*rough,dd=nh*nh*(a2-1.)+1.; return min(a2/(3.14159*dd*dd),60.)*(.02+.98*pow(1.-max(dot(V,h),0.),5.))*max(dot(n,uSunDir)+.2,0.); }
`;
const isles = () => Y.ISLES.map((i) => new THREE.Vector4(i.x, i.y, i.z, i.r));

export function makeOcean(quality) {
  const n = quality.seaClip, uS0 = { value: quality.seaS }, uHalf = { value: n / 2 }, isl = isles();
  const waves = WV.map((w) => `{ float k=${(6.2831853 / w[2]).toFixed(5)}; vec2 D=vec2(${w[0].toFixed(2)},${w[1].toFixed(2)}); float ph=dot(D,xz)*k-${Math.sqrt(9.8 * 6.2831853 / w[2]).toFixed(5)}*uTime; float s=sin(ph),c=cos(ph); y+=${w[3].toFixed(3)}*s; n.xz-=D*k*${w[3].toFixed(3)}*c/(1.+k*k*gF*gF*.7); o-=D*c*${(w[3] * 0.75).toFixed(3)}; }`).join('\n');
  const wave = `float gF=0.;\nvoid wave(vec2 xz,out float y,out vec2 o,out vec3 n){ y=0.;o=vec2(0.);n=vec3(0.,1.,0.);\n${waves}\n}`;
  const mat = new THREE.ShaderMaterial({
    uniforms: { ...G, uS0, uHalf, uIs: { value: isl }, uSwell, uMire: { value: new THREE.Vector3(MIRE.x, MIRE.z, 1150) }, uCoral: { value: new THREE.Vector3(Y.REGIONS.coral.x, Y.REGIONS.coral.z, 1500) } }, side: THREE.DoubleSide, defines: { RT: quality.rt, NI: isl.length },
    vertexShader: `${GLSL_COMMON}\n${CLIP_GLSL}\nuniform float uSwell; varying vec3 vW; varying vec2 vB; varying float vA;\n${wave}
      void main(){ vec2 xz=clipXZ(position); float dep=max(abs(xz.x),abs(xz.y))>uWorld*.499?60.:-Hf(xz); float a=smoothstep(0.,9.,dep)*(.12+.88*textureLod(uCtrl2,wuv(xz),0.).a); if(max(abs(xz.x),abs(xz.y))>uWorld*.49) a=1.; a*=smoothstep(1500.,500.,length(xz-uCam.xz))*uSwell;
        float y; vec2 o; vec3 n; wave(xz,y,o,n); vB=xz; vA=a; vW=vec3(xz.x+o.x*a,y*a,xz.y+o.y*a); gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.); }`,
    fragmentShader: `precision highp float; ${GLSL_COMMON}\n${ON_WATER}\nvarying vec3 vW; varying vec2 vB; varying float vA; uniform vec3 uMire,uCoral;\n${wave}\n${REFLECT}
      float NS(vec2 p){ return texture2D(uNoise,p*.061+uTime*vec2(.013,.006)).r+texture2D(uNoise,p*.147-uTime*vec2(.011,.019)).g*.55+texture2D(uNoise,p*.37+uTime*vec2(-.02,.024)).a*.22; }
      void main(){ vec3 V=uCam-vW; float dist=length(V); V/=dist; gF=max(length(dFdx(vB)),length(dFdy(vB))); /* metres under one pixel: waves smaller than that turn into gloss */ float yy; vec2 oo; vec3 n; wave(vB,yy,oo,n); n=normalize(vec3(n.x*vA,1.,n.z*vA)); bool off=max(abs(vW.x),abs(vW.z))>uWorld*.498;
        float dep=off?80.:max(vW.y-Hf(vW.xz),0.); vec2 q=vW.xz; float lod=smoothstep(1200.,60.,dist);
        float s0=NS(q),sx=NS(q+vec2(.45,0.)),sz=NS(q+vec2(0.,.45)); float rip=mix(.12,.42,lod)*(.4+.6*smoothstep(0.,3.,dep))/(1.+gF*.9); n=normalize(n+vec3(s0-sx,0.,s0-sz)*rip*2.1);
        bool under=uCam.y<vW.y; if(under) n=-n; float nv=max(dot(n,V),.02); float F=.02+.98*pow(1.-nv,5.)/(1.+.9*smoothstep(.0,2.5,gF)); vec3 R=reflect(-V,n); R.y=abs(R.y)+.004; R=normalize(R);
        float mire=smoothstep(uMire.z,uMire.z*.62,length(q-uMire.xy)+(texture2D(uNoise,q*.0021).r-.5)*260.),coral=smoothstep(uCoral.z,uCoral.z*.6,length(q-uCoral.xy));
        float sun=terrainSun(vW+vec3(0.,.5,0.))*(dist<420.?rwRay(vW+vec3(n.x,.5,n.z)):1.); vec2 rq=q-n.xz*min(dep,4.)*.9; float rd=off?80.:max(vW.y-Hf(rq),0.); if(rd<.02) rd=dep; float path=rd*(1.+1./max(V.y,.22))*.62;
        vec4 bc=texture2D(uCtrl2,wuv(rq)); vec3 bed=mix(vec3(.50,.43,.29),vec3(.10,.12,.09),smoothstep(5.,22.,rd)); bed=mix(bed,vec3(.70,.60,.43),coral*smoothstep(16.,4.,rd)); bed=mix(bed,vec3(.40,.18,.16),coral*smoothstep(.55,.7,texture2D(uNoise,rq*.02).b*.7+texture2D(uNoise,rq*.0113).r*.4)*smoothstep(.8,2.4,rd)*.7); bed=mix(bed,vec3(.05),bc.g*.85); bed=mix(bed,vec3(.16,.115,.06),mire*.85);
        float ca=texture2D(uNoise,rq*.12+uTime*.012).b*texture2D(uNoise,rq*.17-uTime*.015).b; bed*=1.+smoothstep(.25,.6,ca)*1.7*sun*exp(-rd*.25)*lod*(1.-uNight);
        vec3 light=uSunCol*max(uSunDir.y,.08)*sun*.34+uAmb*.65; vec3 scat=mix(vec3(.006,.062,.095),vec3(.012,.135,.150),exp(-rd*.075)); scat=mix(scat,vec3(.02,.27,.26),coral*exp(-rd*.06)); scat=mix(scat,vec3(.055,.065,.022),mire); vec3 ab=mix(vec3(.42,.105,.080),vec3(.55,.42,.75),mire);
        vec3 body=waterBody(bed,ab,scat,path,light); body+=vec3(.02,.28,.22)*uSunCol*pow(max(dot(-V,uSunDir),0.),3.)*clamp(vW.y*.9+.15,0.,1.)*.10*sun;
        vec3 c=mix(body,trace(vW+vec3(0.,.15,0.),R),F); c+=uSunCol*glint(n,V,mix(.13,.032,lod)+min(gF*.03,.12))*sun*.22; if(dist<160.) c+=lampWater(vW,R,F);
        float fn=texture2D(uNoise,q*.11+uTime*.008).a*.6+texture2D(uNoise,q*.043-uTime*.006).b*.6; float band=sin(dep*3.1-uTime*1.25+fn*5.)*.5+.5; float foam=(smoothstep(1.5,.05,dep)*smoothstep(.35,.75,band*.65+fn*.5)+smoothstep(.38,.0,dep)*.75)*(1.-mire*.85); foam+=smoothstep(.62,1.35,vW.y+fn*.55)*vA*smoothstep(.45,.75,fn)*.8;
        float ring=length(q-uPlayer.xz); foam+=smoothstep(.5,.0,abs(ring-1.2-fract(uTime*.9)*2.2)-.15)*uPlayer.w*step(uPlayer.y,1.5)*(1.-fract(uTime*.9))*.6; foam=clamp(foam,0.,1.)*smoothstep(1300.,300.,dist); c=mix(c,vec3(.82,.88,.9)*light*1.55,foam);
        c+=vec3(.10,.55,.50)*uNight*coral*smoothstep(.55,.9,fn)*smoothstep(3.,.4,dep)*.25;
        if(under){ float snell=smoothstep(.62,.72,abs(dot(n,V))); c=mix(vec3(.01,.12,.15)*light,skyAt(vec3(0.,1.,0.))*.9,snell); }
        gl_FragColor=vec4(max(c,0.),1.); }`,
  });
  const m = new THREE.Mesh(clipGeometry(n, quality.seaLevels), mat); m.frustumCulled = false; m.renderOrder = 2; return m;
}

const KIND = { river: 0, water: 1, hot: 2, salt: 3, cloud: 4 };
/** Rivers, lakes and pools in a few meshes, plus lava. Returns {group, lava, falls:[{x, y, z, h, w}], steam:[{x, y, z, r}]} */
export function makeInland(quality, pools = []) {
  const chunks = new Map(), lava = { p: [], f: [], k: [], i: [], u: [] }, falls = [];
  const chunk = (x, z) => { const k = Math.floor(x / 1366) + ',' + Math.floor(z / 1366); if (!chunks.has(k)) chunks.set(k, { p: [], f: [], k: [], i: [], u: [] }); return chunks.get(k); };
  for (const v of Y.RIVERS) {
    const n = v.pts.length, L = v.levels, isLava = v.kind === 'lava', along = [0]; let run = null, drop = null; for (let i = 1; i < n; i++) along.push(along[i - 1] + Math.hypot(v.pts[i][0] - v.pts[i - 1][0], v.pts[i][1] - v.pts[i - 1][1], Math.max(0, L[i - 1] - L[i])));
    for (let i = 0; i < n - 1; i++) {
      const [ax, az] = v.pts[i], [bx, bz] = v.pts[i + 1], inside = Y.LAKES.some((l) => (l.kind === 'lava') === isLava && lakeR(l, ax, az) < 0.97 && lakeR(l, bx, bz) < 0.97); if (inside || (L[i] < 0.06 && L[i + 1] < 0.06)) { run = null; continue; }
      const c = isLava ? lava : chunk(ax, az), sl = (L[i] - L[i + 1]) / Math.hypot(bx - ax, bz - az); if (sl > 0.9 && !isLava) { if (!drop) falls.push(drop = { x: bx, z: bz, y: L[i + 1], top: L[i], w: v.widths[i] }); else { drop.x = bx; drop.z = bz; drop.y = L[i + 1]; } } else drop = null;
      if (run !== c) run = null; const row = (j) => { const p = v.pts[Math.max(0, j - 1)], q = v.pts[Math.min(n - 1, j + 1)], dx = q[0] - p[0], dz = q[1] - p[1], l = Math.hypot(dx, dz) || 1, w = v.widths[j] / 2 + (isLava ? 5 : 4), s = j < n - 1 ? (L[j] - L[j + 1]) / 10 : 0, s2 = j ? (L[j - 1] - L[j]) / 10 : 0, st = Math.max(s, s2), base = c.p.length / 3; for (let u = -2; u <= 2; u++) { c.p.push(v.pts[j][0] - dz / l * w * u / 2, L[j] + 0.02, v.pts[j][1] + dx / l * w * u / 2); c.f.push(dx / l, dz / l, 0.5 + Math.min(st * 5, 6), clamp((st - 0.05) / 0.5)); c.k.push(KIND.river); c.u.push(w * u / 2, along[j]); } return base; };
      if (!run) row(i); const b = row(i + 1), a = b - 5; for (let u = 0; u < 4; u++) c.i.push(a + u, a + u + 1, b + u, b + u, a + u + 1, b + u + 1); run = c;
    }
  }
  const steam = []; for (const l of [...Y.LAKES, ...pools]) {
    if (l.kind === 'ice' || (l.id === 'skylight' && !l)) continue; const c = l.kind === 'lava' ? lava : l.kind === 'cloud' ? chunk(l.x + 1e5, l.z) : chunk(l.x, l.z), b = c.p.length / 3, A = 56, R = 5, k = KIND[l.kind] ?? 1; if (l.kind === 'hot') steam.push({ x: l.x, y: l.level, z: l.z, r: Math.min(l.rx, l.rz) * 0.8 });
    c.p.push(l.x, l.level, l.z); c.f.push(0.5, 0.2, 0.05, 0); c.k.push(k); c.u.push(l.x, l.z); for (let r = 1; r <= R; r++) for (let a = 0; a < A; a++) { const t = a / A * 6.2831853, cs = Math.cos(t), sn = Math.sin(t), e = (r / R) * 1.05 / lakeEdge(l, cs, sn); c.p.push(l.x + cs * l.rx * e, l.level, l.z + sn * l.rz * e); c.f.push(-sn * 0.4, cs * 0.4, 0.06, 0); c.k.push(k); c.u.push(l.x + cs * l.rx * e, l.z + sn * l.rz * e); }
    for (let a = 0; a < A; a++) { const n = (a + 1) % A; c.i.push(b, b + 1 + n, b + 1 + a); for (let r = 1; r < R; r++) { const o = b + 1 + (r - 1) * A, u = o + A; c.i.push(o + a, o + n, u + a, u + a, o + n, u + n); } }
  }
  const geo = (c) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(c.p, 3)); g.setAttribute('aF', new THREE.Float32BufferAttribute(c.f, 4)); g.setAttribute('aK', new THREE.Float32BufferAttribute(c.k, 1)); g.setAttribute('aU', new THREE.Float32BufferAttribute(c.u, 2)); g.setIndex(c.i); g.computeBoundingSphere(); return g; }, isl = isles();
  const mat = new THREE.ShaderMaterial({
    uniforms: { ...G, uIs: { value: isl } }, side: THREE.DoubleSide, defines: { RT: Math.round(quality.rt * 0.6), NI: isl.length },
    vertexShader: 'attribute vec4 aF; attribute float aK; attribute vec2 aU; varying vec2 vU; varying vec3 vW; varying vec4 vF; varying float vK; void main(){ vW=position; vU=aU; vF=aF; vK=aK; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }',
    fragmentShader: `precision highp float; ${GLSL_COMMON}\n${ON_WATER}\nvarying vec3 vW; varying vec4 vF; varying float vK; varying vec2 vU; uniform float uSub;\n${REFLECT}
      float N2(vec2 p){ return texture2D(uNoise,p*.09).r+texture2D(uNoise,p*.23).g*.6+texture2D(uNoise,p*.51).a*.3; }
      void main(){ vec3 V=uCam-vW; float dist=length(V); V/=dist; vec2 q=vW.xz,fl=normalize(vF.xy+1e-4)*vF.z; float lod=smoothstep(700.,40.,dist),fall=smoothstep(.05,.9,vF.w); int kd=int(vK+.5);
        float cyc=.45,t0=fract(uTime*cyc),t1=fract(uTime*cyc+.5),wm=abs(t0*2.-1.); vec2 p0=q-fl*t0/cyc*1.3,p1=q-fl*t1/cyc*1.3+7.3; vec2 e=vec2(.4,0.);
        float h0=mix(N2(p0),N2(p1),wm),hx=mix(N2(p0+e),N2(p1+e),wm),hz=mix(N2(p0+e.yx),N2(p1+e.yx),wm); float amp=(.35+.5*min(vF.z*.3,1.)+fall)*mix(.25,1.,lod); vec3 n=normalize(vec3((h0-hx)*amp,1.,(h0-hz)*amp)); if(fall>.3) n=normalize(n+vec3(fl.x,0.,fl.y)*.25);
        bool under=uCam.y<vW.y&&!gl_FrontFacing==false&&uCam.y>vW.y-30.&&uCam.y<vW.y-.02; float nv=max(abs(dot(n,V)),.02),F=.02+.98*pow(1.-nv,5.); vec3 R=reflect(-V,n); R.y=abs(R.y)+.004; R=normalize(R);
        float gh=Hf(q); bool deep=gh>vW.y+3.; float dep=(kd==4||deep)?3.:max(vW.y-gh,0.); vec2 rq=q-n.xz*min(dep,3.)*.8; float rd=(kd==4||deep)?3.:max(vW.y-Hf(rq),0.); if(rd<.02) rd=dep; float path=rd*(1.+1./max(V.y,.22))*.62; float sun=deep?0.:terrainSun(vW+vec3(0.,.6,0.))*rwRay(vW+vec3(n.x,.5,n.z));
        vec3 light=uSunCol*max(uSunDir.y,.08)*sun*.34+uAmb*.65; vec3 pa=textureLod(uPalR,wuv(q),2.).rgb; vec3 bed=mix(pa*pa*.9+.03,vec3(.13,.12,.085),smoothstep(.6,5.,rd)),ab=vec3(.42,.17,.15),sc=vec3(.012,.085,.085);
        if(kd==2){ float rim=smoothstep(3.6,.2,rd+(h0-1.)*1.2); bed=mix(vec3(.12,.42,.44),mix(vec3(.62,.55,.12),vec3(.62,.23,.05),smoothstep(1.6,.3,rd)),rim); ab=vec3(.55,.06,.05); sc=vec3(.01,.30,.36); }
        else if(kd==3){ bed=mix(vec3(.80,.52,.50),vec3(.86,.78,.70),smoothstep(.6,.05,rd)); ab=vec3(.12,.55,.35); sc=vec3(.55,.17,.23); }
        else if(kd==4){ float sw=texture2D(uNoise,q*.011+vec2(uTime*.004,h0*.05)).r*.6+texture2D(uNoise,q*.031-uTime*.006).g*.4; bed=mix(vec3(.42,.60,.86),vec3(.94,.93,.98),smoothstep(.34,.62,sw)); ab=vec3(.05); sc=vec3(.5,.6,.8); }
        float ca=texture2D(uNoise,rq*.14+uTime*.014).b*texture2D(uNoise,rq*.19-uTime*.017).b; bed*=1.+smoothstep(.25,.6,ca)*1.3*sun*exp(-rd*.4)*lod*(1.-uNight)*step(vK,3.5);
        vec3 body=waterBody(bed,ab,sc,path,light); vec3 refl=deep?vec3(.02,.018,.03):trace(vW+vec3(0.,.15,0.),R); if(kd==4) F*=.6; vec3 c=mix(body,refl,F); c+=uSunCol*glint(n,V,mix(.09,.035,lod))*sun*.2+lampWater(vW,R,F);
        vec2 s0=vec2(vU.x*.16,(vU.y-vF.z*t0/cyc*1.3)*.03),s1=vec2(vU.x*.16+.37,(vU.y-vF.z*t1/cyc*1.3)*.03); float st=mix(texture2D(uNoise,s0).a+texture2D(uNoise,p0*.13).r,texture2D(uNoise,s1).a+texture2D(uNoise,p1*.13).r,wm)*.5;
        float foam=smoothstep(.62,.80,st+fall*.55+min(vF.z*.03,.12))*(.2+.8*fall)+fall*.35; float bank=smoothstep(.55,.02,dep)*smoothstep(.45,.62,st+.05)*(kd<2?.55:0.); foam=clamp(foam+bank,0.,1.);
        if(vF.w>.35){ float fk=smoothstep(.35,.8,vF.w),y=vU.y,x=vU.x+(texture2D(uNoise,vec2(vU.x*.03,y*.012-uTime*.10)).g-.5)*3.; // falling water: long threads, fast fine ones over slow broad ones, open gaps
          float big=texture2D(uNoise,vec2(x*.085,y*.006-uTime*.13)).r,mid=texture2D(uNoise,vec2(x*.23+.4,y*.013-uTime*.30)).g,thin=texture2D(uNoise,vec2(x*.62,y*.022-uTime*.52)).a; float str=big*.45+mid*.35+thin*.35; float puls=texture2D(uNoise,vec2(x*.05+.7,y*.035-uTime*.62)).r;
          c=mix(c,vec3(.075,.20,.25)*light*1.25,fk*.9); foam=mix(foam,clamp(.04+1.05*smoothstep(.46,.68,str)+.45*smoothstep(.55,.75,puls),0.,1.),fk); foam=max(foam,fk*smoothstep(9.,1.,vW.y-max(gh,0.)-0.)*step(gh,1.)*.8); }
        float ring=length(q-uPlayer.xz); foam=clamp(foam+smoothstep(.5,.0,abs(ring-1.2-fract(uTime*.9)*2.2)-.15)*uPlayer.w*step(abs(uPlayer.y-vW.y),2.)*(1.-fract(uTime*.9))*.6,0.,1.); c=mix(c,vec3(.80,.87,.90)*light*mix(1.5,1.05,fall),foam*smoothstep(3000.,600.,dist));
        if(kd==4) c+=vec3(.25,.30,.5)*uNight*.35; if(uSub>.5&&uCam.y<vW.y-.02&&!deep&&vF.w<.3&&dist<60.) c=mix(vec3(.02,.14,.15)*light,skyAt(vec3(0.,1.,0.))*.85,smoothstep(.62,.74,abs(dot(n,V))));
        gl_FragColor=vec4(max(c,0.),1.); }`,
  });
  const group = new THREE.Group(); for (const c of chunks.values()) if (c.i.length) { const m = new THREE.Mesh(geo(c), mat); m.renderOrder = 1; m.matrixAutoUpdate = false; group.add(m); }
  const lm = new THREE.ShaderMaterial({ uniforms: G, side: THREE.DoubleSide, vertexShader: 'attribute vec4 aF; varying vec3 vP; varying vec4 vF; void main(){ vP=position; vF=aF; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }',
    fragmentShader: `precision highp float; varying vec3 vP; varying vec4 vF; ${GLSL_COMMON}
      float plates(vec2 q,out float hot){ vec2 w=(vec2(textureLod(uNoise,q*.31+uTime*.0012,0.).r,textureLod(uNoise,q.yx*.33-uTime*.001,0.).g)-.5)*1.1; float a=texture2D(uNoise,q*.5+w*.35).b,b=texture2D(uNoise,q*1.7+w*.6).b; hot=smoothstep(.55,.92,a)+.45*smoothstep(.62,.95,b)*smoothstep(.35,.7,a); return a; }
      void main(){ vec2 fl=normalize(vF.xy+1e-4)*min(vF.z,3.); float cyc=.10,t0=fract(uTime*cyc),t1=fract(uTime*cyc+.5),wm=abs(t0*2.-1.),h0,h1; vec2 q=vP.xz*.028; plates(q-fl*t0*.10,h0); plates(q-fl*t1*.10+.37,h1); float hot=mix(h0,h1,wm); hot+=smoothstep(.55,.8,texture2D(uNoise,vP.xz*.004+uTime*.002).r)*.35; float d=length(vP-uCam);
        float edge=smoothstep(3.,.0,vP.y-Hf(vP.xz)); hot+=edge*.35; float pulse=.88+.12*sin(uTime*1.3+vP.x*.02+vP.z*.017); vec3 crust=vec3(.040,.026,.026)*(uSunCol*max(uSunDir.y,0.)*.5+uAmb)+vec3(.30,.03,.004)*.3; float pl=texture2D(uNoise,q*1.9).a; crust*=.6+.9*pl; vec3 c=mix(crust,vec3(2.2,.26,.012),smoothstep(.16,.62,hot)); c=mix(c,vec3(7.6,2.6,.36),smoothstep(.58,1.2,hot)); gl_FragColor=vec4(c*pulse,1.); }` });
  const lavaMesh = new THREE.Mesh(geo(lava), lm); lavaMesh.renderOrder = 1; lavaMesh.matrixAutoUpdate = false; group.add(lavaMesh);
  return { group, lava: lavaMesh, falls, steam, mat };
}
/** Spray under waterfalls and steam over hot springs: soft puffs near the camera. */
export class Vapour {
  constructor(falls, steam, max) {
    this.src = falls.filter((f) => f.top - f.y > 7).map((f) => ({ x: f.x, y: f.y + 1.5, z: f.z, r: f.w * 0.6 + 3, k: 0, n: Math.min(12, 5 + (f.top - f.y) * 0.12 | 0), s: 3 + Math.min(9, (f.top - f.y) * 0.16) })).concat(steam.map((q) => ({ ...q, k: 1, n: 16, s: 15 }))); this.max = max; this.t = 0;
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); this.a = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); this.b = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); g.setAttribute('aA', this.a); g.setAttribute('aB', this.b); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6); g.instanceCount = 0;
    const m = new THREE.ShaderMaterial({ uniforms: G, transparent: true, depthWrite: false, vertexShader: `${GLSL_COMMON}\nattribute vec4 aA,aB; varying vec2 vQ; varying float vT,vS,vK,vH; void main(){ float t=fract(uTime*(aB.y>.5?.045:.16)+aB.x); vT=t; vS=aB.x; vK=aB.y; vec3 c=aA.xyz+vec3(uWind.x*uWind.z,0.,uWind.y*uWind.z)*t*(vK>.5?5.:2.); c.y+=t*(vK>.5?9.:aB.w*.9); float s=aB.w*(.5+t); vec3 r=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),u=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]); vQ=position.xy; c+=(r*position.x+u*position.y)*s; vH=c.y-aA.y; gl_Position=projectionMatrix*viewMatrix*vec4(c,1.); }`,
      fragmentShader: `${GLSL_COMMON}\nvarying vec2 vQ; varying float vT,vS,vK,vH; void main(){ float d=dot(vQ,vQ); if(d>1.) discard; float n=texture2D(uNoise,vQ*.13+vS*7.+uTime*.01).r*.6+texture2D(uNoise,vQ*.34+vS*3.-uTime*.02).g*.4; float a=(1.-d)*smoothstep(.30,.66,n)*smoothstep(0.,.2,vT)*smoothstep(1.,.45,vT)*.5*(vK>.5?smoothstep(.2,7.,vH):smoothstep(-1.4,2.2,vH)); /* thins out towards the water, so no straight cut shows */ gl_FragColor=vec4((uSunCol*max(uSunDir.y,.15)*.36+uAmb*.8)*.95,a*(1.-uCave*.5)); }` });
    this.mesh = new THREE.Mesh(g, m); this.mesh.frustumCulled = false; this.mesh.renderOrder = 28;
  }
  update(dt, c) { if ((this.t -= dt) > 0) return; this.t = 0.7; let n = 0; const A = this.a.array, B = this.b.array; for (const s of this.src) { const d = Math.hypot(s.x - c.x, s.z - c.z); if (d > 650) continue; for (let i = 0; i < s.n && n < this.max; i++, n++) { const a = i * 2.4 + s.x, q = Math.sqrt((i + 0.5) / s.n) * s.r; A[n * 4] = s.x + Math.cos(a) * q; A[n * 4 + 1] = s.y; A[n * 4 + 2] = s.z + Math.sin(a) * q; B[n * 4] = (i * 0.618 + s.x * 0.01) % 1; B[n * 4 + 1] = s.k; B[n * 4 + 3] = s.s; } } this.mesh.geometry.instanceCount = n; this.mesh.visible = n > 0; this.a.needsUpdate = this.b.needsUpdate = true; }
}
/** Weather makes the sea rougher. */
export function setSwell(v) { sea.swell = v; uSwell.value = v; }
