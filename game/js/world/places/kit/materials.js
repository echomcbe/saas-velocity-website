// The four materials of every place: solid (lit), leaf (cut-out, lit), glow (additive), water (rivers, falls, lava, magic pools).
import * as THREE from 'three';
import { LAYERS, NLAYERS } from './layers.js';
import { loadLayers } from './textures.js';
import { PAL } from './palette.js';

/** Ripples: a small tile of smooth noise that repeats without a seam. r height, g and b its slope (-2..2), a finer noise for foam. No stains, no edges: water must not show the pattern of a wall. */
function ripples(n = 128) {
  const R = (s) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }, waves = (list) => (u, v) => { let h = 0; for (const [a, b, k, q] of list) h += k * Math.sin(6.283185 * (a * u + b * v + q)); return h; };
  const pick = (m, lo, hi, s) => { const o = []; let t = 0; for (let i = 0; o.length < m && i < 900; i++) { const a = Math.round((R(i + s) * 2 - 1) * hi), b = Math.round((R(i * 1.7 + s + 9) * 2 - 1) * hi), l = Math.hypot(a, b); if (l < lo || l > hi) continue; const k = 1 / l; t += k * k; o.push([a, b, k, R(i * 2.3 + s + 5)]); } const z = 1 / Math.sqrt(t / 2); for (const w of o) w[2] *= z; return o; };
  const A = pick(22, 3, 10, 1), f = waves(A), F = waves(pick(20, 5, 16, 40)), d = new Uint8Array(n * n * 4), b = (x) => Math.max(0, Math.min(255, Math.round(x * 255))); let g2 = 0; const G = new Float32Array(n * n * 2);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const u = i / n, v = j / n, e = .5 / n, k = j * n + i; G[k * 2] = f(u + e, v) - f(u - e, v); G[k * 2 + 1] = f(u, v + e) - f(u, v - e); g2 += G[k * 2] ** 2 + G[k * 2 + 1] ** 2; d[k * 4] = b(.5 + f(u, v) * .16); d[k * 4 + 3] = b(.5 + F(u, v) * .16); }
  const s = .85 / Math.sqrt(g2 / (n * n)); for (let k = 0; k < n * n; k++) { d[k * 4 + 1] = b(.5 + G[k * 2] * s / 4); d[k * 4 + 2] = b(.5 + G[k * 2 + 1] * s / 4); }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}
const arr = (i) => { const a = new Array(NLAYERS).fill(0); for (const L of Object.values(LAYERS)) a[L[0]] = L[i]; return a.map((x) => Number(x).toFixed(3)).join(','); };
export async function makeMaterials(renderer, quality) {
  const res = quality.name === 'high' ? 512 : quality.name === 'medium' ? 384 : 256, tex = await loadLayers(renderer, res);
  const U = { tPA: { value: tex.A }, tPN: { value: tex.N }, tRip: { value: ripples() }, uPT: { value: 0 }, uPNight: { value: 0 }, uPSun: { value: new THREE.Vector3(.4, .8, .3) }, uPSunC: { value: new THREE.Color(3, 2.8, 2.4) }, uPZen: { value: new THREE.Color(.12, .3, .7) }, uPHor: { value: new THREE.Color(.6, .75, .9) }, uPGnd: { value: new THREE.Color(.16, .14, .1) }, uPWet: { value: 0 }, uPSnow: { value: 0 }, uPal: { value: PAL.map((c) => new THREE.Color(c)) }, uGate: { value: new Float32Array(16).fill(1) }, uPWind: { value: 1 }, uClear: { value: quality.name === 'low' ? 0 : 2.1 }, uRm: { value: new THREE.Matrix4() }, uRd: { value: new THREE.Vector4(1, 2, 0, 0) }, uRb: { value: new THREE.Vector4() }, uRc: { value: new THREE.Vector4() } };
  // The open house (indoor.js): uRm world -> frame of its door, uRd half width and height of the door, 0 none 1 seen through the door 2 the camera is inside, arch. uRb, uRc: the space inside. The old walls make way there.
  const RM = /* glsl */`uniform mat4 uRm; uniform vec4 uRd,uRb,uRc; bool rThru(vec3 q){ vec3 c=(uRm*vec4(cameraPosition,1.)).xyz; if(c.z<=.02) return false; vec3 p=c+(q-c)*(c.z/max(c.z-q.z,.001)); float x=abs(p.x)/uRd.x; return x<1.&&p.y<uRd.y-uRd.w*(1.-sqrt(max(0.,1.-x*x))); }
    bool rIn(vec3 q){ vec2 e=abs(q.xz-uRb.xy)-uRb.zw+uRc.x; return length(max(e,0.))+min(max(e.x,e.y),0.)<uRc.x&&q.y>uRc.y&&q.y<uRc.z; }`, CUT = 'if(uRd.z>.5){ vec3 rq=(uRm*vec4(vWP,1.)).xyz; if(rIn(rq)&&(uRd.z>1.5||rThru(rq))) discard; }', ROOMCUT = 'if(uRd.z<1.5&&!rThru((uRm*vec4(vWP,1.)).xyz)) discard;';
  const VH = /* glsl */`attribute vec4 aCol; attribute vec4 aMat; attribute vec4 aLamp; attribute vec2 aUv; uniform float uPT,uPWind; varying vec4 vTint; varying vec2 vUvp; flat varying vec4 vMt; varying vec3 vLm; varying float vLd; varying vec3 vWP;
    vec3 swayAt(vec3 p,float k){ float t=uPT*1.3; return vec3(sin(t+p.x*.31+p.z*.23)+.45*sin(t*2.7+p.y*1.1+p.x*.9),.25*sin(t*1.9+p.x*.7+p.z*.5),cos(t*.83+p.z*.35+p.y*.2)+.4*sin(t*3.1+p.z*1.3))*k*uPWind; }`;
  const VB = /* glsl */`vTint=aCol; vUvp=aUv; vMt=aMat; vLm=aLamp.rgb*aLamp.rgb; vLd=aLamp.a; if(aMat.y<.5&&aMat.w>.5) transformed+=swayAt((modelMatrix*vec4(transformed,1.)).xyz,aMat.w/255.*.35); vWP=(modelMatrix*vec4(transformed,1.)).xyz;`;
  const FH = /* glsl */`${RM}
 precision highp sampler2DArray; uniform sampler2DArray tPA,tPN; uniform float uClear,uPT,uPNight,uPWet,uPSnow; uniform vec3 uPSun,uPSunC,uPZen,uPHor,uPGnd; uniform vec3 uPal[16]; uniform float uGate[16]; varying vec4 vTint; varying vec2 vUvp; flat varying vec4 vMt; varying vec3 vLm; varying float vLd; varying vec3 vWP;
    const float LR[${NLAYERS}]=float[${NLAYERS}](${arr(2)}); const float LM[${NLAYERS}]=float[${NLAYERS}](${arr(3)}); const float LF[${NLAYERS}]=float[${NLAYERS}](${arr(4)});
    float hp(float n){ return fract(sin(n*12.9898)*43758.5453); }
    vec3 pSky(vec3 r){ float y=r.y; return y>0.?mix(uPHor,uPZen,1.-exp(-y*3.)):mix(uPHor,uPGnd,1.-exp(y*7.)); }`;
  const lit = (leaf, mode = 0) => { // one lit material, opaque or cut-out. mode 1: the inside of a house (no sun, seen only through its door or from inside), 2: door leaves
    const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, side: leaf ? THREE.DoubleSide : THREE.FrontSide });
    m.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VH).replace('#include <begin_vertex>', '#include <begin_vertex>\n' + VB);
      let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FH);
      f = f.replace('#include <map_fragment>', /* glsl */`
        ${mode === 0 ? CUT : mode === 1 ? ROOMCUT : ''}
        ${quality.name === 'low' || mode === 1 ? '' : '{ vec3 cv=vWP-cameraPosition; float cq=dot(cv,cv); if(cq<uClear*uClear&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>smoothstep(.62,1.,sqrt(cq)/uClear)) discard; } // a lamp or a post right in front of the camera turns see-through'}
        int lay=int(vMt.x+.5); float kd=vMt.y; vec4 tA=texture(tPA,vec3(vUvp,vMt.x)), tN=texture(tPN,vec3(vUvp,vMt.x)); float pAO=vTint.a;
        ${leaf ? /* glsl */`float cov=1.; if(lay>=24&&lay<=27){ vec2 px=fwidth(vUvp)*256.; float mip=max(0.,log2(max(px.x,px.y))); cov=tA.a*(1.+mip*.22); } else { cov=vTint.a*1.25+(texture(tPA,vec3(vWP.xz*.11,1.)).g*.5+texture(tPN,vec3(vUvp,vMt.x)).b*.5-.62)*1.1; pAO=1.; } if(cov<.5) discard;` : ''}
        ${mode === 1 ? 'if(lay==0) tA.rgb=mix(tA.rgb,textureLod(tPA,vec3(vUvp,0.),12.).rgb,.75); /* clean walls: no stains inside */ float mac=1.;' : 'float mac=texture(tPA,vec3(vWP.xz*.019+vWP.y*.013,0.)).r*2.;'} vec3 pc=vTint.rgb*tA.rgb*2.*mix(1.,mac,.55); pc=clamp(pc,0.,1.25); pc=pc*(pc*(pc*.305306011+.682171111)+.012522878);
        float up=0.; diffuseColor.rgb=pc;`);
      f = f.replace('#include <roughnessmap_fragment>', /* glsl */`float roughnessFactor=clamp(${leaf ? 'LR[lay]' : 'tA.a*mix(1.,LR[lay]*1.15,.6)'},.06,1.); roughnessFactor=mix(roughnessFactor,.18,uPWet*.75);`);
      f = f.replace('#include <metalnessmap_fragment>', 'float metalnessFactor=LM[lay]*(1.-tN.a*.8)*step(1.,float(lay==9||lay==10||lay==23));');
      f = f.replace('#include <normal_fragment_maps>', /* glsl */`{ ${leaf ? 'normal=normalize(vNormal);' : ''} vec2 nn=(tN.xy*2.-1.); vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition); vec2 s0=dFdx(vUvp),s1=dFdy(vUvp); vec3 N0=normal,q1p=cross(q1,N0),q0p=cross(N0,q0),T_=q1p*s0.x+q0p*s1.x,B_=q1p*s0.y+q0p*s1.y; float dt=max(dot(T_,T_),dot(B_,B_)); float sc=dt==0.?0.:inversesqrt(dt)*faceDirection; vec3 nw=T_*(nn.x*sc)+B_*(nn.y*sc)+N0*sqrt(max(.04,1.-dot(nn,nn))); normal=normalize(nw); }
        vec3 wN=inverseTransformDirection(normal,viewMatrix); pAO*=mix(1.,tN.b,.42); if(uPSnow>.01&&kd<.5){ float sn=smoothstep(.45,.75,wN.y+(tA.r-.5)*.4)*uPSnow; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.82,.88,.95),sn); roughnessFactor=mix(roughnessFactor,.85,sn); } diffuseColor.rgb*=1.-.35*uPWet*(1.-float(lay==19));`);
      f = f.replace('#include <emissivemap_fragment>', /* glsl */`{ vec3 V_=normalize(cameraPosition-vWP),R_=reflect(-V_,wN); float fr=pow(1.-clamp(dot(wN,V_),0.,1.),4.); float rf=LF[lay]; rf=max(rf,uPWet*.35*step(.3,wN.y)); if(rf>.001){ vec3 sk=pSky(R_); totalEmissiveRadiance+=sk*rf*mix(vec3(.25+.75*fr),diffuseColor.rgb*1.6+fr*.5,LM[lay])*(1.-roughnessFactor*.75)*pAO; }
        totalEmissiveRadiance+=diffuseColor.rgb*vLm*mix(uPNight*3.4,3.,vLd);
        if(kd>.5){ float st=vMt.w/32.,ph=vMt.z; vec3 full=vTint.rgb*vTint.rgb;
          if(kd<1.5){ float h=hp(ph); float on=smoothstep(h*.55,h*.55+.18,uPNight)*step(hp(ph+3.),.8); float fl=1.+.05*sin(uPT*(1.+h*2.)+ph); vec3 wm=mix(vec3(1.,.42,.10),vec3(1.,.62,.24),hp(ph+9.)); totalEmissiveRadiance+=wm*(full*.5+.5)*tN.a*on*st*1.15*fl; diffuseColor.rgb*=.34; }
          else if(kd<2.5){ totalEmissiveRadiance+=full*st*(.35+uPNight*1.75)*(1.+.06*sin(uPT*7.+ph)); }
          else if(kd<3.5){ float fk=1.-.75*step(.985,hp(floor(uPT*11.)+ph))*step(200.,ph); totalEmissiveRadiance+=full*st*(.8+uPNight*1.7)*fk; }
          else if(kd<4.5){ vec3 g=uPal[int(ph+.5)&15]; totalEmissiveRadiance+=g*g*tN.a*st*(1.5+uPNight*1.2)*(.8+.2*sin(uPT*.9+vWP.x*.3+vWP.y*.4+vWP.z*.2)); }
          else if(kd<5.5){ int gi=int(ph+.5)&15; vec3 g=uPal[gi]; totalEmissiveRadiance+=g*g*max(tN.a,step(30.5,vMt.x))*st*uGate[gi]*(1.6+uPNight*1.4)*(.85+.15*sin(uPT*1.3+vWP.y*.6)); }
          else { totalEmissiveRadiance+=full*st*(.7+uPNight*1.2)*(.75+.25*sin(uPT*1.6+ph*.3)); } } }`);
      if (mode === 1) f = f.replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replace('( NUM_DIR_LIGHTS > 0 )', '( 0 > 1 )')).replace('uPSnow>.01', 'uPSnow>9.').replace('if(rf>.001)', 'if(rf>.001&&lay!=0)').replace('vec3 sk=pSky(R_);', 'vec3 sk=mix(uPHor,uPZen,.3)*.45;');
      if (mode === 1) f = f.replace('totalEmissiveRadiance+=diffuseColor.rgb*vLm*mix(uPNight*3.4,3.,vLd);', '{ vec3 lm=vLm*mix(uPNight*3.4,3.,vLd); lm/=1.+.3*lm.g; totalEmissiveRadiance+=diffuseColor.rgb*(lm+vec3(.014,.024,.064)*uPNight*(.4+.6*pAO)); }'); // lamps roll off instead of burning out, corners turn blue at night
      if (mode === 1) f = f.replace(/uPWet\*/g, '0.*').replace('#include <opaque_fragment>', 'outgoingLight*=uRc.w;\n#include <opaque_fragment>');
      f = f.replace('#include <aomap_fragment>', (mode === 1 ? 'reflectedLight.indirectDiffuse=diffuseColor.rgb*(mix(uPHor,uPZen,.35)*.7+uPSunC*.3);' : '') + 'reflectedLight.indirectDiffuse*=pAO; reflectedLight.indirectSpecular*=pAO; reflectedLight.directDiffuse*=mix(1.,pAO,.4);' + (leaf ? ' if(lay>=24&&lay<=27){ float bk=max(0.,dot(-wN,uPSun))*.5+.5*pow(max(0.,dot(normalize(vWP-cameraPosition),uPSun)),4.); reflectedLight.directDiffuse+=diffuseColor.rgb*diffuseColor.rgb*vec3(1.1,1.2,.6)*uPSunC*bk*.22*pAO; }' : ''));
      s.fragmentShader = f;
    }; m.customProgramCacheKey = () => 'place' + (leaf ? 'leaf' : 'solid') + mode; return m;
  };
  const solid = lit(false), leaf = lit(true), room = lit(false, 1), roomLeaf = lit(true, 1), door = lit(false, 2);
  const depth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); depth.onBeforeCompile = (s) => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VH).replace('#include <begin_vertex>', '#include <begin_vertex>\n' + VB); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nprecision highp sampler2DArray; uniform sampler2DArray tPA; varying vec2 vUvp; flat varying vec4 vMt; varying vec4 vTint;').replace('#include <map_fragment>', 'if((vMt.x>23.5&&vMt.x<27.5?texture(tPA,vec3(vUvp,vMt.x)).a:0.)<.5) discard;'); };
  const base = { fog: true, uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]) };
  // ---- additive light: halos (billboards), shafts, flames, veils
  const makeGlow = (inside) => new THREE.ShaderMaterial({ ...base, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: /* glsl */`#include <common>
    #include <fog_pars_vertex>
    ${VH.replace('attribute vec4 aLamp;', '').replace('varying vec3 vLm; varying float vLd;', '')}
    void main(){ vec3 transformed=position; vTint=aCol; vUvp=aUv; vMt=aMat; if(aMat.x<.5||aMat.x>3.5&&aMat.x<4.5||aMat.x>8.5){ /* billboard: the normal carries the corner */ vec4 c=modelMatrix*vec4(position,1.); vec3 rt=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),up=aMat.x>3.?vec3(0.,1.,0.):vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]); vec2 k=normal.xy*(aMat.w/8.); if(aMat.x>8.5&&aMat.x<9.5) c.xyz+=vec3(sin(uPT*.23+aMat.z),.6*sin(uPT*.17+aMat.z*2.1),cos(uPT*.19+aMat.z*1.3))*.28; c.xyz+=rt*k.x+up*k.y; vWP=c.xyz; } else vWP=(modelMatrix*vec4(position,1.)).xyz; vec4 mvPosition=viewMatrix*vec4(vWP,1.); gl_Position=projectionMatrix*mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: /* glsl */`#include <common>
    #include <fog_pars_fragment>
    ${RM}
    precision highp sampler2DArray; uniform sampler2DArray tPA; uniform float uPT,uPNight; uniform vec3 uPSunC,uPSun; uniform float uGate[16]; varying vec4 vTint; varying vec2 vUvp; flat varying vec4 vMt; varying vec3 vWP;
    float nz(vec2 p){ return texture(tPA,vec3(p,0.)).r; }
    void main(){ ${inside ? ROOMCUT : CUT} vec3 c=vTint.rgb*vTint.rgb; float a=vTint.a; vec2 q=vUvp*2.-1.; int md=int(vMt.x+.5); 
      if(md==0){ float r=length(q); a*=pow(max(0.,1.-r),2.8)*(.05+uPNight*.5)*(1.+.05*sin(uPT*6.+vMt.z))*smoothstep(1.,11.,distance(vWP,cameraPosition)); }        // lamp halo
      else if(md==1){ a*=(.55+.45*sin(vUvp.x*9.+uPT*.4+vMt.z)*sin(vUvp.x*3.7-uPT*.23))*(vMt.w/32.); }                       // light shaft, fades by vertex alpha
      else if(md==2){ float n=nz(vUvp*vec2(.6,.22)-vec2(0.,uPT*.09)); a*=smoothstep(.35,.75,n)*(vMt.w/32.); }                // drifting veil
      else if(md==3){ a*=vMt.w/32.*(.75+.25*sin(uPT*2.+vMt.z)); }                                                           // steady sheet
      else if(md==4){ float n=nz(vec2(q.x*.12+vMt.z*.13,q.y*.10-uPT*.42))+.5*nz(vec2(q.x*.3+vMt.z*.31,q.y*.22-uPT*.8)); float y=vUvp.y; float w=(1.-y)*.62*smoothstep(0.,.22,y+.05); float d=abs(q.x+(n-.78)*.9*y)/max(w,.02); float f=smoothstep(1.,.25,d)*smoothstep(1.05,.4,y+(n-.7)*.8); a*=f; c=mix(c,vec3(1.,.86,.5),smoothstep(.65,1.,f)*.7)*1.9; } // flame
      else if(md==5){ float r=length(q),an=atan(q.y,q.x); float n=nz(vec2(an*.32+r*.5,r*.35-uPT*.10)); a*=smoothstep(1.,.8,r)*(.25+smoothstep(.4,.9,n+r*.35))*(vMt.w/32.)*(.34+.66*uPNight); if(abs(vMt.y-77.)<.5) a*=.12+.88*uGate[int(vMt.z+.5)&15]; }                                                          // portal
      else if(md==6){ int gi=int(vMt.z+.5)&15; float n=nz(vec2(vUvp.x*.35+vMt.z*.1,vUvp.y*3.-uPT*.05)); a*=uGate[gi]*pow(max(0.,1.-abs(q.x)),2.2)*(.6+.6*n)*(vMt.w/32.)*(.35+uPNight*.9); }                       // beam from a lit gate to the Halo, vMt.z = class
      else if(md==7){ vec2 e=smoothstep(vec2(0.),vec2(.22,.12),vUvp)*smoothstep(vec2(0.),vec2(.22,.5),1.-vUvp); a*=e.x*e.y*(.75+.25*sin(vUvp.x*11.+uPT*.13)*sin(vUvp.x*5.3-uPT*.09))*(vMt.w/32.); c*=mix(uPSunC*.045,vec3(.010,.018,.042),uPNight); }                // daylight falling through a window
      else if(md==8){ vec2 b=abs(fract(vUvp*vec2(2.,2.)+.5)-.5); float so=step(.5,vMt.z),sf=mix(.07,.34,so); vec2 e=smoothstep(vec2(0.),vec2(sf),vUvp)*smoothstep(vec2(0.),vec2(sf),1.-vUvp); float bar=mix(smoothstep(.035,.06,b.x)*smoothstep(.03,.05,b.y),smoothstep(.0,.16,b.x)*smoothstep(.0,.14,b.y),so); a*=e.x*e.y*mix(.4,1.,bar)*(vMt.w/32.); c*=mix(uPSunC*.5,vec3(.05,.09,.22),uPNight); }            // the bright patch it makes on the floor
      else if(md==9){ a*=pow(max(0.,1.-length(q)),2.)*(vMt.w/32.>0.?1.:0.)*(1.-uPNight)*smoothstep(.02,.2,uPSun.y)*(.5+.5*sin(uPT*.7+vMt.z)); c=uPSunC*.1; }                               // dust in the sun
      else if(md==11){ float n=nz(vec2(q.x*.16+vMt.z*.21,q.y*.13-uPT*.16))+.5*nz(vec2(q.x*.34-vMt.z*.1,q.y*.26-uPT*.27)); float y=vUvp.y,d=abs(q.x+(n-.75)*1.1*y); a*=smoothstep(.75,.1,d)*smoothstep(0.,.25,y)*smoothstep(1.,.45,y)*smoothstep(.55,1.05,n)*.17; }  // steam over a pot
      else if(md==10){ float r=length(q); a*=pow(max(0.,1.-r),2.6)*.2*(1.+.08*sin(uPT*7.+vMt.z)); }                        // candle light, day and night
      if(a<.002) discard; vec4 col=vec4(c*a,1.);
      #ifdef USE_FOG
        #ifdef FOG_EXP2
          float ff=1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth);
        #else
          float ff=smoothstep(fogNear,fogFar,vFogDepth);
        #endif
        col.rgb*=1.-ff;
      #endif
      gl_FragColor=col;
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` });
  const glow = makeGlow(false), roomGlow = makeGlow(true);
  // ---- moving liquids
  const water = new THREE.ShaderMaterial({ ...base, uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]), transparent: true, depthWrite: true, side: THREE.DoubleSide, vertexShader: /* glsl */`#include <common>
    #include <fog_pars_vertex>
    ${VH}
    void main(){ vTint=aCol; vUvp=aUv; vMt=aMat; vLm=aLamp.rgb*aLamp.rgb; vLd=aLamp.a; vec3 p=position; vWP=(modelMatrix*vec4(p,1.)).xyz; if(aMat.x<.5) vWP.y+=.03*sin(uPT*1.2+vWP.x*.5+vWP.z*.4); vNw=normalize(mat3(modelMatrix)*normal); vec4 mvPosition=viewMatrix*vec4(vWP,1.); gl_Position=projectionMatrix*mvPosition;
      #include <fog_vertex>
    }`.replace('varying vec3 vWP;', 'varying vec3 vWP; varying vec3 vNw;'), fragmentShader: /* glsl */`#include <common>
    #include <fog_pars_fragment>
    ${FH} varying vec3 vNw; uniform sampler2D tRip;
    float nz(vec2 p){ return texture(tPA,vec3(p,0.)).r; } vec2 nn(vec2 p){ return texture(tRip,p).gb*4.-2.; } vec2 n2(vec2 p){ vec2 g=nn(vec2(.8*p.x-.6*p.y,.6*p.x+.8*p.y)); return vec2(.8*g.x+.6*g.y,-.6*g.x+.8*g.y); }
    void main(){ int md=int(vMt.x+.5); vec3 c=vTint.rgb*vTint.rgb; vec3 V_=normalize(cameraPosition-vWP); vec3 N=normalize(vNw); if(dot(N,V_)<0.) N=-N; float a=vTint.a; vec3 col; float t=uPT;
      if(md<=1||md==5){ vec2 q=md==1?vUvp:vWP.xz; vec2 fl=md==1?vec2(0.,-t*.10):vec2(t*.012,t*.009); vec2 g=nn(q*.10+fl)*.5+n2(q*.27-fl*1.4+.3)*.5; float amp=md==5?.010:.035; N=normalize(N+vec3(g.x,0.,g.y)*amp*6.); vec3 R=reflect(-V_,N); R.y=abs(R.y); float fr=.04+.96*pow(1.-max(dot(N,V_),0.),5.); fr=md==5?max(fr,.24):fr; vec3 sk=pSky(R); float sp=pow(max(dot(R,uPSun),0.),420.)*18.; float tk=max(dot(N,V_),.12); vec3 body=c*(.25*uPSunC*max(uPSun.y,0.)*.35+uPHor*.45+.02)+c*vLm*mix(uPNight,.9,vLd)*2.6; float foam=smoothstep(.62,.9,texture(tRip,q*.13+fl*1.6).a+(1.-a)*.9)*step(.001,1.-a)*(md==5?0.:1.); col=mix(body,sk,fr)+uPSunC*sp*(1.-uPNight); col+=vLm*mix(uPNight,.9,vLd)*(.10+.26*pow(max(0.,1.-length(g)*.5),2.)); col=mix(col,(uPHor*.7+uPSunC*.2),foam*.75); a=mix(.80,.97,fr); a=max(a,foam); float edge=vTint.a; a*=smoothstep(0.,.25,edge+.2); }
      else if(md==2){ float s1=nz(vec2(vUvp.x*.55,vUvp.y*.05+t*.32)),s2=nz(vec2(vUvp.x*1.4+.4,vUvp.y*.12+t*.55)); float f=smoothstep(.30,.72,s1*.6+s2*.5); col=mix(c*(uPHor*.6+uPSunC*.12+.02),uPHor*.62+uPSunC*.24+.01,f*.85); a=vTint.a*mix(.55,.96,f)*(vMt.w>0.?1.:1.); }
      else if(md==3){ vec2 q=vUvp; vec2 w=vec2(nz(q*.05+t*.004),nz(q*.05+.5-t*.003)); float n1=nz(q*.09+w*.35-vec2(0.,t*.013)),n2=nz(q*.23-w*.3-vec2(0.,t*.022)); float cr=smoothstep(.42,.60,n1*.65+n2*.4); float ht=smoothstep(.62,.80,n1*.6+n2*.5); vec3 hot=mix(vec3(1.,.13,.02),vec3(1.,.62,.12),ht); col=mix(hot*2.6,vec3(.035,.018,.016)+hot*.10,cr*(1.-ht)); a=1.; }
      else { vec2 q=vUvp; float n1=nz(q*.08+vec2(t*.010,-t*.006)),n2=nz(q*.21-t*.012+n1*.4); float bb=smoothstep(.62,.72,nz(q*.55+t*.02)); vec3 R=reflect(-V_,normalize(N+vec3(n1-.5,0.,n2-.5)*.6)); float fr=.05+.95*pow(1.-max(dot(N,V_),0.),5.); col=c*(.35+1.5*smoothstep(.35,.7,n1*.6+n2*.45))*(.45+uPNight*.9)+c*bb*.5; col=mix(col,pSky(vec3(R.x,abs(R.y),R.z)),fr*.6); a=.94*smoothstep(0.,.25,vTint.a+.2); }
      gl_FragColor=vec4(col,a);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
    }` });
  for (const m of [glow, roomGlow, water]) Object.assign(m.uniforms, U); glow.defines = { ...glow.defines }; 
  return { solid, leaf, glow, water, depth, room, roomLeaf, roomGlow, door, U, tex, dispose() { for (const m of [solid, leaf, glow, water, depth, room, roomLeaf, roomGlow, door]) m.dispose(); tex.dispose(); } };
}
