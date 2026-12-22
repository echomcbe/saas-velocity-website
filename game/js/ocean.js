import * as THREE from 'three';
import { G, GLSL_COMMON, clipGeometry, CLIP_GLSL } from './gfx.js';
import { height, ctrl } from './terrain.js';
import { smooth } from './util.js';
import { ISLES, VOLCANO } from './layout.js';

// direction x,z, wavelength, amplitude. The same table drives the shader and the CPU buoyancy.
const W = [[0.86, 0.5, 58, 0.62], [0.35, 0.94, 37, 0.38], [-0.5, 0.87, 23, 0.22], [0.97, -0.26, 13.5, 0.12], [0.1, -0.99, 8.2, 0.07]];
let time = 0;
export const seaTime = (t) => { time = t; };
export function waveY(x, z) {
  const d = -height(x, z); if (d < 0) return 0;
  const a = smooth(0, 9, d) * (0.16 + 0.84 * ctrl(x, z).sea); let y = 0;
  for (const w of W) { const k = 6.2831853 / w[2], ph = (w[0] * x + w[1] * z) * k - Math.sqrt(9.8 * k) * time; y += w[3] * Math.sin(ph); }
  return y * a;
}

export function makeOcean(quality) {
  const n = quality.seaClip, uS0 = { value: quality.seaS }, uHalf = { value: n / 2 };
  const isl = ISLES.map((i) => new THREE.Vector4(i[0], i[1], i[2], i[3]));
  const waves = W.map((w) => `{ float k=${(6.2831853 / w[2]).toFixed(5)}; vec2 D=vec2(${w[0].toFixed(2)},${w[1].toFixed(2)}); float ph=dot(D,xz)*k-${Math.sqrt(9.8 * 6.2831853 / w[2]).toFixed(5)}*uTime; float s=sin(ph),c=cos(ph); y+=${w[3].toFixed(3)}*s; n.xz-=D*k*${w[3].toFixed(3)}*c; o-=D*c*${(w[3] * 0.75).toFixed(3)}; }`).join('\n');
  const mat = new THREE.ShaderMaterial({
    uniforms: { ...G, uS0, uHalf, uIs: { value: isl } }, side: THREE.DoubleSide,
    defines: { RT: quality.rt, NI: isl.length },
    vertexShader: `${GLSL_COMMON}\n${CLIP_GLSL}\nvarying vec3 vW; varying vec2 vB; varying float vA;
      void wave(vec2 xz,out float y,out vec2 o,out vec3 n){ y=0.;o=vec2(0.);n=vec3(0.,1.,0.);\n${waves}\n}
      void main(){ vec2 xz=clipXZ(position); float dep=-Hx(xz); float a=smoothstep(0.,9.,dep)*(.16+.84*texture2D(uCtrl2,wuv(xz)).a); a*=smoothstep(1500.,500.,length(xz-uCam.xz));
        float y; vec2 o; vec3 n; wave(xz,y,o,n); vB=xz; vA=a; vW=vec3(xz.x+o.x*a,y*a,xz.y+o.y*a); gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.); }`,
    fragmentShader: `precision highp float; ${GLSL_COMMON}\nvarying vec3 vW; varying vec2 vB; varying float vA; uniform vec4 uIs[NI];
      void wave(vec2 xz,out float y,out vec2 o,out vec3 n){ y=0.;o=vec2(0.);n=vec3(0.,1.,0.);\n${waves}\n}
      vec3 ground(vec3 p){ vec4 a=texture2D(uCtrl1,wuv(p.xz)); vec3 n=Nf(p.xz); vec3 c=mix(vec3(.09,.12,.03),vec3(.17,.16,.14),smoothstep(.2,.4,1.-n.y)); c=mix(c,vec3(.035,.06,.015),a.r*.7); c=mix(c,vec3(.45,.2,.085),a.b); c=mix(c,vec3(.04),a.g); c=mix(c,vec3(.8,.86,.95),a.a*smoothstep(.55,.3,1.-n.y)); return c*(uSunCol*max(dot(n,uSunDir),0.)*terrainSun(p+vec3(0.,2.,0.))*.32+uAmb*.62); }
      // Trace the reflected ray against the terrain and the floating islands
      vec3 trace(vec3 o,vec3 d){ vec3 sky=skyAt(normalize(vec3(d.x,max(d.y,.012),d.z)));
        float best=1e9; vec3 hc=vec3(0.); for(int i=0;i<NI;i++){ vec4 s=uIs[i]; vec3 r=vec3(s.w,s.w*.62,s.w), c=vec3(s.x,s.y-s.w*.42,s.z); vec3 q=(o-c)/r,e=d/r; float A=dot(e,e),B=dot(q,e),C=dot(q,q)-1.,D=B*B-A*C; if(D>0.){ float t=(-B-sqrt(D))/A; if(t>0.&&t<best){ best=t; vec3 p=o+d*t,n=normalize((p-c)/r/r); hc=mix(vec3(.16,.14,.13),vec3(.09,.13,.04),smoothstep(-.1,.35,n.y))*(uSunCol*max(dot(n,uSunDir),0.)*.32+uAmb*.6); } } }
        #if RT>0
        float t=2.5,pt=0.; for(int i=0;i<RT;i++){ vec3 p=o+d*t; float h=Hf(p.xz); if(p.y<h){ float a=pt,b=t; for(int k=0;k<4;k++){ float m=(a+b)*.5; vec3 q=o+d*m; if(q.y<Hf(q.xz)) b=m; else a=m; } if(b<best){ best=b; vec3 q=o+d*b; hc=ground(q); } break; } if(p.y>300.||t>1500.) break; pt=t; t+=max((p.y-h)*.55,1.6+t*.055); }
        #endif
        if(best<1e8) return mix(hc,skyAt(normalize(vec3(d.x,.03,d.z))),1.-exp(-best*.00065)); return sky; }
      void main(){ vec3 V=uCam-vW; float dist=length(V); V/=dist; float yy; vec2 oo; vec3 n; wave(vB,yy,oo,n); n=normalize(vec3(n.x*vA,1.,n.z*vA));
        float dep=max(vW.y-Hf(vW.xz),0.); vec2 q=vW.xz; float lod=smoothstep(900.,60.,dist);
        vec2 e=vec2(.006,0.); 
        #define NS(p) (texture2D(uNoise,(p)*.061+uTime*vec2(.013,.006)).r+texture2D(uNoise,(p)*.147-uTime*vec2(.011,.019)).g*.55+texture2D(uNoise,(p)*.37+uTime*vec2(-.02,.024)).a*.22)
        float s0=NS(q),sx=NS(q+vec2(.45,0.)),sz=NS(q+vec2(0.,.45)); float rip=mix(.10,.42,lod)*(.4+.6*smoothstep(0.,3.,dep)); n=normalize(n+vec3(s0-sx,0.,s0-sz)*rip*2.1);
        bool under=uCam.y<vW.y; if(under) n=-n;
        float nv=max(dot(n,V),.02); float F=.02+.98*pow(1.-nv,5.); 
        vec3 R=reflect(-V,n); R.y=abs(R.y)+.004; R=normalize(R);
        // Body colour: light through water over the real sea bed
        float sun=terrainSun(vW+vec3(0.,.5,0.)); vec2 rq=q-n.xz*min(dep,4.)*.9; float rd=max(vW.y-Hf(rq),0.); if(rd<.02) rd=dep; float path=rd*(1.+1./max(V.y,.22))*.62;
        vec4 bc=texture2D(uCtrl1,wuv(rq)); vec3 bed=mix(vec3(.46,.40,.27),vec3(.11,.12,.09),smoothstep(4.,18.,rd)); bed=mix(bed,vec3(.05),bc.g*.8); float ca=texture2D(uNoise,rq*.12+uTime*.012).b*texture2D(uNoise,rq*.17-uTime*.015).b; bed*=1.+smoothstep(.25,.6,ca)*1.7*sun*exp(-rd*.25);
        vec3 light=uSunCol*max(uSunDir.y,.08)*sun*.34+uAmb*.65; vec3 ab=exp(-path*vec3(.46,.115,.085)); vec3 scat=mix(vec3(.006,.075,.095),vec3(.016,.20,.19),exp(-rd*.11)); vec3 body=bed*light*ab+scat*light*(1.-ab)*1.5;
        float crest=clamp(vW.y*.9+.15,0.,1.); body+=vec3(.02,.28,.22)*uSunCol*pow(max(dot(-V,uSunDir),0.),3.)*crest*.10*sun;
        vec3 refl=trace(vW+vec3(0.,.15,0.),R); vec3 c=mix(body,refl,F);
        vec3 h=normalize(V+uSunDir); float nh=max(dot(n,h),0.); float rough=mix(.075,.028,lod); float a2=rough*rough; float dd=nh*nh*(a2-1.)+1.; float spec=a2/(3.14159*dd*dd); c+=uSunCol*min(spec,60.)*(.02+.98*pow(1.-max(dot(V,h),0.),5.))*sun*.22*max(dot(n,uSunDir)+.2,0.);
        // Foam where waves meet the shore and on breaking crests
        float fn=texture2D(uNoise,q*.11+uTime*.008).a*.6+texture2D(uNoise,q*.043-uTime*.006).b*.6; float band=sin(dep*3.1-uTime*1.25+fn*5.)*.5+.5; float foam=smoothstep(1.5,.05,dep)*smoothstep(.35,.75,band*.65+fn*.5)+smoothstep(.38,.0,dep)*.75; foam+=smoothstep(.62,1.35,vW.y+fn*.55)*vA*smoothstep(.45,.75,fn)*.8;
        float ring=length(q-uPlayer.xz); foam+=smoothstep(.5,.0,abs(ring-1.2-fract(uTime*.9)*2.2)-.15)*uPlayer.w*(1.-fract(uTime*.9))*.6; foam=clamp(foam,0.,1.)*smoothstep(700.,200.,dist);
        c=mix(c,vec3(.82,.88,.9)*light*1.55,foam);
        if(under){ float snell=smoothstep(.62,.72,abs(dot(n,V))); c=mix(vec3(.01,.12,.15)*light,skyAt(vec3(0.,1.,0.))*.9,snell); }
        gl_FragColor=vec4(max(c,0.),1.); }`,
  });
  const m = new THREE.Mesh(clipGeometry(n, quality.seaLevels), mat); m.frustumCulled = false; return m;
}

export function makeLava() {
  const mat = new THREE.ShaderMaterial({
    uniforms: G, vertexShader: 'varying vec3 vP; void main(){ vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }',
    fragmentShader: `varying vec3 vP; ${GLSL_COMMON}
      void main(){ vec2 q=vP.xz*.035; vec2 w=vec2(texture2D(uNoise,q+uTime*.006).r,texture2D(uNoise,q.yx-uTime*.005).g); float a=texture2D(uNoise,q*1.3+w*.35+uTime*.004).r; float cr=texture2D(uNoise,q*2.1+w*.5).b;
        float hot=smoothstep(.35,.7,a)*.7+smoothstep(.55,.95,cr)*.6; vec3 c=mix(vec3(.03,.008,.004),vec3(1.8,.22,.015),smoothstep(.1,.5,hot)); c=mix(c,vec3(5.5,1.9,.25),smoothstep(.5,1.,hot)); gl_FragColor=vec4(c*(.85+.15*sin(uTime*1.3+a*9.)),1.); }`,
  });
  const m = new THREE.Mesh(new THREE.RingGeometry(20, 66, 64).rotateX(-Math.PI / 2), mat); m.position.set(VOLCANO[0], 194.6, VOLCANO[1]); return m;
}
