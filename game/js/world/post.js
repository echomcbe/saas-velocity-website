// From the raw picture to the film: contact shadows, haze that lies in the valleys, sun shafts, glow, lens and colour.
import * as THREE from 'three';
import { G, Pass, SHARED, CAST_GLSL } from './gfx.js';

export class Post {
  constructor(renderer, quality) {
    this.r = renderer; this.q = quality; this.scale = 1; this.ms = 14; const H = THREE.HalfFloatType, rt = (o = {}) => new THREE.WebGLRenderTarget(4, 4, { type: H, depthBuffer: false, ...o });
    this.scene = rt({ depthBuffer: true, samples: quality.msaa }); this.scene.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType);
    this.air = rt(); this.down = []; this.up = []; for (let i = 0; i < 6; i++) { this.down.push(rt()); this.up.push(rt()); }
    this.iv = { value: new THREE.Matrix4() }; this.px = { value: new THREE.Vector2() }; this.near = { value: 0.2 }; const tD = { value: this.scene.depthTexture };
    this.half = rt({ type: THREE.HalfFloatType }); this.hpx = { value: new THREE.Vector2() };
    this.passHalf = new Pass(/* glsl */`${CAST_GLSL} const int BAYER[16]=int[16](0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5); uniform highp sampler2D tD; uniform mat4 uIV; uniform vec2 uPx; uniform vec4 uUnder; uniform float uNear; float lin(float d){ return uNear/max(1.-d,1e-7); }
      void main(){ ivec2 sz=ivec2(uPx),c0=min(ivec2(gl_FragCoord.xy)*2,sz-1); vec2 uv=(vec2(c0)+.5)/uPx; float d=texelFetch(tD,c0,0).r; vec4 w=uIV*vec4(uv*2.-1.,d*2.-1.,1.); vec3 P=w.xyz/w.w; vec3 D=P-uCam; float L=length(D); D/=L; bool sky=d>=.9999999; ivec2 g=ivec2(gl_FragCoord.xy)&3; float j=(float(BAYER[g.y*4+g.x])+.5)/16.; float ao=0.,s=1.,s2=1.;
        #if AO>0
        if(!sky&&L<300.){ float z=lin(d),o=0.; float a=j*6.283; for(int i=0;i<AO;i++){ float f=(float(i)+.5)/float(AO); bool w=(i&1)==1; float R=w?3.4:.85, rad=clamp(R/z,.0035,w?.13:.08)*uPx.x; ivec2 k=ivec2(round(vec2(cos(a),sin(a))*rad*sqrt(f))); a+=2.399963; // narrow looks find the crease where things touch, wide ones find niches, lanes and the underside of crowns. Both samples of a pair lie the same whole number of pixels away: any rounding here darkens every slope
          ivec2 p1=c0+k,p2=c0-k; if(k==ivec2(0)||any(lessThan(min(p1,p2),ivec2(0)))||any(greaterThanEqual(max(p1,p2),sz))) continue; float z1=lin(texelFetch(tD,p1,0).r),z2=lin(texelFetch(tD,p2,0).r); float dz=z*2.-z1-z2; o+=clamp(dz/(R*sqrt(f))-.06,0.,1.)*smoothstep(R*3.5,R,abs(z-z1))*smoothstep(R*3.5,R,abs(z-z2)); } ao=clamp(o/float(AO)*1.55,0.,.58)*smoothstep(300.,140.,L); }
        #endif
        #if RAYS>0
        if(uUnder.w<.5&&uCave<.5){ float T=min(sky?1100.:L,1100.),w=0.,n=0.,t0=0.; s=s2=0.; for(int i=0;i<RAYS;i++){ float t=T*pow((float(i)+j)/float(RAYS),2.1),t1=T*pow((float(i)+1.)/float(RAYS),2.1),dt=t1-t0; t0=t1; vec3 p=uCam+D*t; float v=terrainSun(p)*rwRay(p),a=dt*(.25+uFog.y*exp(-max(p.y-uFog.z,0.)*.0062))*exp(-t*.0012),b=dt*exp(-t*.034); s+=v*a; w+=a; s2+=v*b; n+=b; } s/=max(w,1e-4); s2/=max(n,1e-4); }
        #endif
        gl_FragColor=vec4(ao,s,min(lin(d),6e4),s2); }`, { tD, uIV: this.iv, uPx: this.px, uUnder: this.uUnder = { value: new THREE.Vector4(0.012, 0.13, 0.16, 0) }, uNear: this.near }, { defines: { AO: quality.ao, RAYS: quality.rays } });
    this.passAir = new Pass(/* glsl */`uniform sampler2D tC; uniform highp sampler2D tD; uniform mat4 uIV; uniform vec2 uPx; uniform vec4 uUnder; uniform float uNear; uniform sampler2D tH; uniform vec2 uHp; uniform vec4 uVeil,uBank,uWall,uBow; uniform vec3 uBankC; uniform float uHalo,uHeat;
      float lin(float d){ return uNear/max(1.-d,1e-7); }
      void main(){ vec2 uv=vUv; float d=texture2D(tD,uv).r;
        if(uHeat>.01&&uUnder.w<.5){ vec4 q=uIV*vec4(uv*2.-1.,d*2.-1.,1.); vec3 D0=q.xyz/q.w-uCam; float L0=length(D0),a=uHeat*smoothstep(30.,240.,L0)*smoothstep(.20,.0,abs(D0.y/L0+.03)); if(a>.01){ vec2 o=vec2(textureLod(uNoise,vUv*vec2(5.,15.)+vec2(0.,-uTime*.16),0.).r,textureLod(uNoise,vUv*vec2(7.,21.)+vec2(.3,-uTime*.23),0.).g)-.5; uv+=o*a*vec2(.0045,.0085); d=texture2D(tD,uv).r; } } // hot air trembles
        vec3 c=min(texture2D(tC,uv).rgb,vec3(60.)); vec4 w=uIV*vec4(uv*2.-1.,d*2.-1.,1.); vec3 P=w.xyz/w.w; vec3 D=P-uCam; float L=length(D); D/=L; bool sky=d>=.9999999;
        float ray=1.,dust=1.;
        { float z=min(lin(d),6e4),ws=0.; vec3 h=vec3(0.); ivec2 hb=ivec2(floor(vUv*uHp-.5)),hm=ivec2(uHp)-1; for(int i=0;i<16;i++){ vec4 t=texelFetch(tH,clamp(hb+ivec2(i%4-1,i/4-1),ivec2(0),hm),0); /* a whole 4 x 4 block, so the dither pattern cancels out */ float k=exp(-abs(t.b-z)*6./(z*.35+1.))+1e-4; h+=t.rga*k; ws+=k; } h/=ws; c*=1.-h.x*vec3(1.06,1.,.88); ray=h.y; dust=h.z; }
        float mu=max(dot(D,uSunDir),0.); vec3 hz=skyClear(normalize(vec3(D.x,max(D.y*.6,.02),D.z)));
        if(uUnder.w>.5){ float a=1.-exp(-L*.040); c=mix(c*exp(-L*vec3(.15,.035,.03)),uUnder.rgb*(uSunCol*max(uSunDir.y,.1)*.4+uAmb),a); }
        else if(!sky){ float k=.0062,dy=D.y*L,h0=uCam.y-uFog.z; float ha=exp(-clamp(h0*k,-.6,9.)); float it=abs(dy)>.01?(1.-exp(-dy*k))/(dy*k):1.; float o=L*(uFog.x*.000115+uFog.y*.00026*ha*clamp(it,0.,9.)); float f=1.-exp(-o);
          // air changes the hue, not only the contrast: blue comes first, the colour of the horizon last; air in shadow is darker and cooler than air in the sun
          // far mountains get their folds back: gullies lie dark and cool, ridges catch the light
          { float fw=smoothstep(350.,1300.,L); if(fw>.01){ float fd=clamp((Hb(P.xz,5)-Hb(P.xz,3))/(9.+L*.006),-1.,1.); c*=mix(vec3(1.),fd>0.?mix(vec3(1.),vec3(.40,.50,.70),fd):mix(vec3(1.),vec3(1.16,1.11,1.03),-fd),fw); } }
          vec3 F=clamp(1.-exp(-o*vec3(.80,1.,1.30)),0.,.985),air=mix(mix(mix(uMid*.86+uBack*.10,hz*.80,smoothstep(.36,.06,uTrueSun.y)*(1.-uNight)*(.35+.55*mu)),hz*.94,smoothstep(.10,.80,f)),uMid*.42+uAmb*.10,(1.-ray)*.80*(1.-smoothstep(.55,1.,f)));
          c=mix(c,mix(air,uFogTint*(uAmb*.62+uSunCol*.045),uCave),F);
          // mist that fills the valleys up to a line you can see
          if(uMist.y>1e-5&&uCave<.5){ vec2 q=P.xz*.0016; float n=textureLod(uNoise,q+uTime*.0006,0.).r-.5+(textureLod(uNoise,q*3.1-uTime*.0011,0.).g-.5)*.4,top=textureLod(uVale,wuv(P.xz),0.).r+uMist.x+n*uMist.z*2.; float m=smoothstep(top+uMist.z*.45,top-uMist.x*.9,P.y)*(1.-exp(-max(L-18.,0.)*uMist.y)); c=mix(c,(uSunCol*(.035+.10*pow(mu,4.)+.07*ray)+uAmb*.52+hz*.16)*mix(vec3(1.),uFogTint,.6-.45*uNight),min(m,.93)); } }
        else { float low=uFog.y*exp(-max(D.y,0.)*9.); c=mix(c,hz*.94,clamp(1.-exp(-low*.10),0.,.9)*(1.-uCave)); c=mix(c,vec3(.012,.010,.02),uCave); }
        if(uUnder.w<.5&&uVeil.w>1e-5){ float vl=1.-exp(-min(sky?1e5:L,420./max(D.y,.03))*uVeil.w); c=mix(c,uVeil.rgb*(uSunCol*(.19+.22*pow(max(dot(D,uSunDir),0.),5.))+uAmb*.62),vl*.97); }
        if(uUnder.w<.5&&uCave<.9){
          vec3 airC=uSunCol*(.13+.20*pow(mu,5.))+uAmb*.60;
          // far off over hot ground the sky lies on the land like water
          if(uHeat>.01&&!sky&&D.y<0.){ float m=uHeat*smoothstep(.060,.012,-D.y)*smoothstep(90.,240.,L)*(1.-smoothstep(900.,1700.,L))*smoothstep(.42,.60,textureLod(uNoise,P.xz*.0042+vec2(uTime*.002,0.),0.).r); c=mix(c,skyClear(normalize(vec3(D.x,-D.y+.05,D.z)))*.95,m*.8); }
          // curtains of rain or dust that travel over the land
          if(uWall.x>.01){ float az=atan(D.x,D.z); for(int i=0;i<3;i++){ float fi=float(i),dd=300.+260.*fi,da=mod(az-uWall.z-fi*2.27+9.4247780,6.2831853)-3.1415927,wd=.34+.13*fi; if(abs(da)>wd) continue; float k=sky?1.:smoothstep(dd,dd*1.6,L); if(k<.01) continue;
            vec2 q=mix(vec2(da*3.4-uTime*.012,D.y*4.2+uTime*.006),vec2((da+D.y*.20)*7.5+fi*.37,D.y*.55+uTime*.13),uWall.y)+fi*.31; float s=textureLod(uNoise,q,0.).r*.65+textureLod(uNoise,q*vec2(3.1,1.7),0.).g*.35,top=uWall.w/dd; s=mix(smoothstep(.30,.62,s+(1.-smoothstep(top*.25,top,D.y))*.24-.10),.35+1.2*smoothstep(.32,.68,s),uWall.y);
            float e=smoothstep(wd,wd*.30,abs(da)+(textureLod(uNoise,vec2(D.y*1.3+fi,fi*.2),0.).b-.5)*.10)*smoothstep(top,top*.45,D.y+(s-.5)*.12); c=mix(c,uVeil.rgb*airC*mix(1.,.80,uWall.y),clamp(e*s*k*uWall.x*mix(.92,.62,uWall.y),0.,.95)); } }
          // banks of fog or low cloud that drift by
          if(uBank.x>.01){ float T=min(sky?460.:L,460.),jj=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),sum=0.,t0=0.; vec2 dr=uWind.xy*uBank.w; for(int i=0;i<BANKS;i++){ float a=(float(i)+1.)/float(BANKS),t1=T*a*a,t=mix(t0,t1,jj); vec3 p=uCam+D*t; vec2 q=(p.xz-dr)/uBank.z; float n=textureLod(uNoise,q*.21,0.).r*.72+textureLod(uNoise,q*.66+.4,0.).g*.28,hh=p.y-Hf(p.xz); n=uBank.y>100.?smoothstep(.49,.63,n+(textureLod(uNoise,vec2(p.y*.011,.3),0.).g-.5)*.30):smoothstep(.40,.62,n+.10*exp(-hh*hh*.4))*exp(-max(hh,0.)*max(hh,0.)/(uBank.y*uBank.y)*1.2);
            sum+=n*(t1-t0)*smoothstep(2.,14.,t); t0=t1; } float k=1.-exp(-sum*uBank.x*.030); c=mix(c,uBankC*airC*(1.04+.10*(1.-k)),k*.93); }
          // rainbow, a second one outside it, and the lighter sky inside; a ring with two false suns in icy air
          if(uBow.w>.01){ float q=acos(clamp(dot(D,uBow.xyz),-1.,1.))*57.29578,k=(q-39.6)/2.6,k2=(q-50.2)/3.4,far=sky?1.:smoothstep(50.,420.,L); vec3 r=clamp(abs(fract(.80*(1.-clamp(k,0.,1.))+vec3(0.,.6667,.3333))*6.-3.)-1.,0.,1.)*smoothstep(-.12,.2,k)*smoothstep(1.12,.82,k)+.34*clamp(abs(fract(.80*clamp(k2,0.,1.)+vec3(0.,.6667,.3333))*6.-3.)-1.,0.,1.)*smoothstep(-.12,.2,k2)*smoothstep(1.12,.82,k2); float li=dot(uSunCol,vec3(.33)); c=c*(1.+.10*uBow.w*far*smoothstep(41.,36.,q))+r*(li*.115*uBow.w*far); }
          if(uHalo>.01&&(sky||L>400.)){ float q=acos(clamp(dot(D,uSunDir),-1.,1.))*57.29578; vec3 r=vec3(exp(-pow((q-21.4)/.55,2.)),exp(-pow((q-22.)/.75,2.)),exp(-pow((q-22.9)/1.3,2.)))*.55+exp(-pow((q-46.)/1.1,2.))*.12; vec2 sh=normalize(uSunDir.xz+1e-5),dh=normalize(D.xz+1e-5); float az=acos(clamp(dot(sh,dh),-1.,1.))*57.29578*sqrt(max(1.-uSunDir.y*uSunDir.y,.05)),de=(D.y-uSunDir.y)*57.3; r+=vec3(1.1,.95,.75)*exp(-pow((az-22.6)/1.3,2.)-pow(de/1.2,2.))*1.2; r+=vec3(1.,.9,.7)*exp(-pow(az/.8,2.)-pow(de/14.,2.))*.35; c+=r*(uSunCol*.16+vec3(.03,.035,.05)*uNight)*uHalo; }
        }
        // light you can see in the air: beams between trunks, houses and hills
        if(uUnder.w<.5) c+=uSunCol*dust*uFog.w*(.05+.16*mu*mu+.62*pow(mu,9.))*(1.-exp(-min(sky?90.:L,90.)*.028))*(1.-uCave);
        gl_FragColor=vec4(c,1.); }`, { tC: { value: this.scene.texture }, tD, uIV: this.iv, uPx: this.px, uUnder: this.uUnder, uNear: this.near, tH: { value: this.half.texture }, uHp: this.hpx }, { defines: { BANKS: { low: 5, high: 10 }[quality.name] || 8 } });
    this.passDown = new Pass(`uniform sampler2D tC; uniform vec2 uT; uniform float uFirst; vec3 S(vec2 o){ return texture2D(tC,vUv+o*uT).rgb; }
      void main(){ vec3 c=S(vec2(0.))*.25+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.125+(S(vec2(2.,0.))+S(vec2(-2.,0.))+S(vec2(0.,2.))+S(vec2(0.,-2.)))*.0625; if(uFirst>.5){ float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.75,2.2,l); c=clamp(c,0.,14.); } gl_FragColor=vec4(c,1.); }`, { tC: { value: null }, uT: { value: new THREE.Vector2() }, uFirst: { value: 0 } });
    this.passUp = new Pass(`uniform sampler2D tC,tB; uniform vec2 uT; vec3 S(vec2 o){ return texture2D(tC,vUv+o*uT).rgb; }
      void main(){ vec3 c=(S(vec2(1.,0.))+S(vec2(-1.,0.))+S(vec2(0.,1.))+S(vec2(0.,-1.)))*.125+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.0625+S(vec2(0.))*.25; gl_FragColor=vec4(texture2D(tB,vUv).rgb+c*.92,1.); }`, { tC: { value: null }, tB: { value: null }, uT: { value: new THREE.Vector2() } });
    this.passOut = new Pass(/* glsl */`uniform sampler2D tC,tB; uniform highp sampler2D tD; uniform float uBloom,uExp,uSat,uCA,uBlur,uVig,uHurt,uSlow,uFocus,uDof,uWhite,uNear; uniform vec3 uLift,uGain,uTintC,uShadeT,uHighT; uniform float uCurve,uMoon; uniform vec3 uMoonT; uniform vec2 uPx;
      vec3 aces(vec3 v){ v=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*v; v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081); return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*v,0.,1.); }
      void main(){ vec2 c=vUv-.5; float r2=dot(c,c); vec3 col;
        if(uDof>.01){ float z=uNear/max(1.-texture2D(tD,vUv).r,1e-7); float co=clamp(abs(z-uFocus)/uFocus-.18,0.,1.)*uDof*.011; vec3 s=vec3(0.); float a=0.; for(int i=0;i<20;i++){ float f=sqrt((float(i)+.5)/20.); s+=min(texture2D(tC,vUv+vec2(cos(a),sin(a)*uPx.x/uPx.y)*f*co).rgb,vec3(20.)); a+=2.399963; } col=s/20.; }
        else if(uBlur>.002){ vec3 s=vec3(0.); for(int i=0;i<10;i++) s+=texture2D(tC,vUv-c*uBlur*float(i)/10.*smoothstep(.02,.3,r2)).rgb; col=s/10.; }
        else { vec2 o=c*(uCA+.0008)*r2*4.; col=vec3(texture2D(tC,vUv+o).r,texture2D(tC,vUv).g,texture2D(tC,vUv-o).b); }
        #if SHARP>0
        if(uDof<=.01){ vec2 t=1./uPx; vec3 b=(texture2D(tC,vUv+vec2(t.x,0.)).rgb+texture2D(tC,vUv-vec2(t.x,0.)).rgb+texture2D(tC,vUv+vec2(0.,t.y)).rgb+texture2D(tC,vUv-vec2(0.,t.y)).rgb)*.25; col=max(col+clamp(col-b,-.25,.25)*.35,-4.); /* below 0 on purpose: creatures hand over strong violets and cyans that way (creatures/model.js) */ }
        #endif
        col+=texture2D(tB,vUv).rgb*uBloom*(1.+uMist.w); col*=uExp; { float m=dot(col,vec3(.2126,.7152,.0722)); col=mix(col,m*uMoonT,uMoon*(1.-smoothstep(.06,.55,m))); } // moonlight has little colour, lamps keep theirs
         col=aces(col*1.12);
        col=pow(col,vec3(1./2.2)); float l=dot(col,vec3(.2126,.7152,.0722)); col=mix(vec3(l),col,uSat*(1.-uSlow*.45)*(1.+.20*(1.-l))); /* shade keeps its colour */ col=col*uGain+uLift*(1.-col)*(1.-col); l=dot(col,vec3(.2126,.7152,.0722)); { float dk=1.-l; dk*=dk*dk; col+=uShadeT*dk*dk; } /* the darkest dark keeps a colour and about an eighth of the light */ col*=mix(vec3(1.),uHighT,l); col=clamp(col,0.,1.); col=mix(col,col*col*(3.-2.*col),uCurve); col=mix(col,col*vec3(.78,.98,1.22),uSlow*.8);
        col*=1.-uVig*smoothstep(.16,.62,r2); col=mix(col,vec3(.55,.03,.02),uHurt*smoothstep(.08,.5,r2)); col+=(hash12(gl_FragCoord.xy+fract(uTime)*317.)-.5)*.014; col=mix(col,uTintC,uWhite); gl_FragColor=vec4(col,1.); }`,
      { tC: { value: this.air.texture }, tB: { value: this.up[0].texture }, tD, uBloom: { value: 0.085 }, uExp: { value: 1.3 }, uSat: { value: 1.1 }, uCA: { value: 0 }, uBlur: { value: 0 }, uVig: { value: 0.21 }, uHurt: { value: 0 }, uSlow: { value: 0 }, uFocus: { value: 10 }, uDof: { value: 0 }, uWhite: { value: 0 }, uTintC: { value: new THREE.Color(1, 1, 1) }, uNear: this.near, uLift: { value: new THREE.Vector3(0, 0, 0) }, uShadeT: { value: new THREE.Vector3(0, 0, 0) }, uHighT: { value: new THREE.Vector3(1, 1, 1) }, uCurve: { value: 0.2 }, uMoon: { value: 0 }, uMoonT: { value: new THREE.Vector3(0.62, 0.96, 1.62) }, uGain: { value: new THREE.Color(1, 1, 1) }, uPx: this.px }, { defines: { SHARP: quality.sharp } });
    /** Dials for the rest of the game: uBlur, uCA, uHurt, uSlow, uDof with uFocus, uWhite with uTintC (full-screen flash), uExp, uSat, uVig, uBloom. */
    this.o = this.passOut.u; this.under = this.uUnder.value;
  }
  size(w, h) { this.W = w; this.H = h; this.resize(); }
  resize() {
    const w = Math.max(16, Math.round(this.W * this.scale)), h = Math.max(16, Math.round(this.H * this.scale)); this.px.value.set(w, h); this.scene.setSize(w, h); this.air.setSize(w, h); const hw = Math.max(8, w >> 1), hh = Math.max(8, h >> 1); this.hpx.value.set(hw, hh); this.half.setSize(hw, hh);
    let a = w, b = h; for (let i = 0; i < 6; i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); this.down[i].setSize(a, b); this.up[i].setSize(a, b); }
  }
  /** Lowers the inner resolution when frames take too long and raises it again when there is room. */
  adapt(dt, min) {
    this.ms += (Math.min(dt * 1000, 80) - this.ms) * 0.04; this.wait = (this.wait || 0) - dt; if (this.wait > 0) return; let s = this.scale; if (this.ms > 21) s = Math.max(min, s - 0.1); else if (this.ms < 17.6 && s < 1) s = Math.min(1, s + 0.05); if (s !== this.scale) { this.scale = s; this.resize(); this.wait = this.ms > 21 ? 1.2 : 5; }
  }
  render(scene, cam) {
    const r = this.r, old = r.autoClear; this.near.value = cam.near; SHARED[3] = 1; r.autoClear = false; r.setRenderTarget(this.scene); r.clear(); if (this.shade) this.shade.arm = scene; r.render(scene, cam); SHARED[3] = 0;
    this.iv.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); this.passHalf.render(r, this.half); this.passAir.render(r, this.air);
    const D = this.passDown.u, U = this.passUp.u; let src = this.air;
    for (let i = 0; i < 6; i++) { D.tC.value = src.texture; D.uT.value.set(1 / src.width, 1 / src.height); D.uFirst.value = i ? 0 : 1; this.passDown.render(r, this.down[i]); src = this.down[i]; }
    for (let i = 4; i >= 0; i--) { U.tC.value = src.texture; U.tB.value = this.down[i].texture; U.uT.value.set(1 / src.width, 1 / src.height); this.passUp.render(r, this.up[i]); src = this.up[i]; }
    this.passOut.render(r, null); r.autoClear = old;
  }
}
