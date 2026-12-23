// From the raw picture to the film: contact shadows, haze that lies in the valleys, sun shafts, glow, lens and colour.
import * as THREE from 'three';
import { G, Pass, SHARED } from './gfx.js';

export class Post {
  constructor(renderer, quality) {
    this.r = renderer; this.q = quality; this.scale = 1; this.ms = 14; const H = THREE.HalfFloatType, rt = (o = {}) => new THREE.WebGLRenderTarget(4, 4, { type: H, depthBuffer: false, ...o });
    this.scene = rt({ depthBuffer: true, samples: quality.msaa }); this.scene.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType);
    this.air = rt(); this.down = []; this.up = []; for (let i = 0; i < 6; i++) { this.down.push(rt()); this.up.push(rt()); }
    this.iv = { value: new THREE.Matrix4() }; this.px = { value: new THREE.Vector2() }; this.near = { value: 0.2 }; const tD = { value: this.scene.depthTexture };
    this.fine = !!(quality.ao || quality.rays); this.half = rt({ type: THREE.HalfFloatType }); this.hpx = { value: new THREE.Vector2() };
    this.passHalf = new Pass(/* glsl */`const int BAYER[16]=int[16](0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5); uniform highp sampler2D tD; uniform mat4 uIV; uniform vec2 uPx; uniform vec4 uUnder; uniform float uNear; float lin(float d){ return uNear/max(1.-d,1e-7); }
      void main(){ ivec2 sz=ivec2(uPx),c0=min(ivec2(gl_FragCoord.xy)*2,sz-1); vec2 uv=(vec2(c0)+.5)/uPx; float d=texelFetch(tD,c0,0).r; vec4 w=uIV*vec4(uv*2.-1.,d*2.-1.,1.); vec3 P=w.xyz/w.w; vec3 D=P-uCam; float L=length(D); D/=L; bool sky=d>=.9999999; ivec2 g=ivec2(gl_FragCoord.xy)&3; float j=(float(BAYER[g.y*4+g.x])+.5)/16.; float ao=0.,s=0.;
        #if AO>0
        if(!sky&&L<260.){ float z=lin(d),o=0.,rad=clamp(.95/z,.0035,.09)*uPx.x; float a=j*6.283; for(int i=0;i<AO;i++){ float f=(float(i)+.5)/float(AO); ivec2 k=ivec2(round(vec2(cos(a),sin(a))*rad*sqrt(f))); a+=2.399963; // both samples the same whole number of pixels away: any rounding here darkens every slope
          ivec2 p1=c0+k,p2=c0-k; if(k==ivec2(0)||any(lessThan(min(p1,p2),ivec2(0)))||any(greaterThanEqual(max(p1,p2),sz))) continue; float z1=lin(texelFetch(tD,p1,0).r),z2=lin(texelFetch(tD,p2,0).r); float dz=z*2.-z1-z2; float R=.95; o+=clamp(dz/(R*sqrt(f))-.06,0.,1.)*smoothstep(R*3.5,R,abs(z-z1))*smoothstep(R*3.5,R,abs(z-z2)); } ao=clamp(o/float(AO)*1.4,0.,.66)*smoothstep(260.,120.,L); }
        #endif
        #if RAYS>0
        if(uUnder.w<.5&&uCave<.5){ float len=min(sky?3400.:L,1100.),st=len/float(RAYS); for(int i=0;i<RAYS;i++){ vec3 p=uCam+D*(float(i)+j)*st; s+=terrainSun(p)*exp(-max(p.y-uFog.z,0.)*.0052); } s*=st*.001; }
        #endif
        gl_FragColor=vec4(ao,s,min(lin(d),6e4),1.); }`, { tD, uIV: this.iv, uPx: this.px, uUnder: this.uUnder = { value: new THREE.Vector4(0.012, 0.13, 0.16, 0) }, uNear: this.near }, { defines: { AO: quality.ao, RAYS: quality.rays } });
    this.passAir = new Pass(/* glsl */`uniform sampler2D tC; uniform highp sampler2D tD; uniform mat4 uIV; uniform vec2 uPx; uniform vec4 uUnder; uniform float uNear; uniform sampler2D tH; uniform vec2 uHp; uniform vec4 uVeil;
      float lin(float d){ return uNear/max(1.-d,1e-7); }
      void main(){ vec3 c=min(texture2D(tC,vUv).rgb,vec3(60.)); float d=texture2D(tD,vUv).r; vec4 w=uIV*vec4(vUv*2.-1.,d*2.-1.,1.); vec3 P=w.xyz/w.w; vec3 D=P-uCam; float L=length(D); D/=L; bool sky=d>=.9999999;
        float ray=0.;
        #if FINE>0
        { float z=min(lin(d),6e4),ws=0.; vec2 h=vec2(0.); ivec2 hb=ivec2(floor(vUv*uHp-.5)),hm=ivec2(uHp)-1; for(int i=0;i<16;i++){ vec4 t=texelFetch(tH,clamp(hb+ivec2(i%4-1,i/4-1),ivec2(0),hm),0); /* a whole 4 x 4 block, so the dither pattern cancels out */ float k=exp(-abs(t.b-z)*6./(z*.35+1.))+1e-4; h+=t.rg*k; ws+=k; } h/=ws; c*=1.-h.x; ray=h.y; }
        #endif
        vec3 hz=skyClear(normalize(vec3(D.x,max(D.y*.6,.02),D.z)));
        if(uUnder.w>.5){ float a=1.-exp(-L*.040); c=mix(c*exp(-L*vec3(.15,.035,.03)),uUnder.rgb*(uSunCol*max(uSunDir.y,.1)*.4+uAmb),a); }
        else if(!sky){ float k=.0062,dy=D.y*L,h0=uCam.y-uFog.z; float ha=exp(-clamp(h0*k,-.6,9.)); float it=abs(dy)>.01?(1.-exp(-dy*k))/(dy*k):1.; float f=1.-exp(-L*(uFog.x*.000115+uFog.y*.00026*ha*clamp(it,0.,9.))); c=mix(c,mix(hz*.94,uFogTint*(uAmb*.62+uSunCol*.045),uCave),clamp(f,0.,.985)); }
        else { float low=uFog.y*exp(-max(D.y,0.)*9.); c=mix(c,hz*.94,clamp(1.-exp(-low*.10),0.,.9)*(1.-uCave)); c=mix(c,vec3(.012,.010,.02),uCave); }
        if(uUnder.w<.5&&uVeil.w>1e-5){ float vl=1.-exp(-min(sky?1e5:L,420./max(D.y,.03))*uVeil.w); c=mix(c,uVeil.rgb*(uSunCol*(.19+.22*pow(max(dot(D,uSunDir),0.),5.))+uAmb*.62),vl*.97); }
        #if FINE>0
        { float mu=max(dot(D,uSunDir),0.); c+=uSunCol*ray*(.07+.55*pow(mu,7.)+.16*mu)*.16*min(uFog.y,3.); }
        #endif
        gl_FragColor=vec4(c,1.); }`, { tC: { value: this.scene.texture }, tD, uIV: this.iv, uPx: this.px, uUnder: this.uUnder, uNear: this.near, tH: { value: this.half.texture }, uHp: this.hpx }, { defines: { FINE: this.fine ? 1 : 0 } });
    this.passDown = new Pass(`uniform sampler2D tC; uniform vec2 uT; uniform float uFirst; vec3 S(vec2 o){ return texture2D(tC,vUv+o*uT).rgb; }
      void main(){ vec3 c=S(vec2(0.))*.25+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.125+(S(vec2(2.,0.))+S(vec2(-2.,0.))+S(vec2(0.,2.))+S(vec2(0.,-2.)))*.0625; if(uFirst>.5){ float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.75,2.2,l); c=min(c,vec3(14.)); } gl_FragColor=vec4(c,1.); }`, { tC: { value: null }, uT: { value: new THREE.Vector2() }, uFirst: { value: 0 } });
    this.passUp = new Pass(`uniform sampler2D tC,tB; uniform vec2 uT; vec3 S(vec2 o){ return texture2D(tC,vUv+o*uT).rgb; }
      void main(){ vec3 c=(S(vec2(1.,0.))+S(vec2(-1.,0.))+S(vec2(0.,1.))+S(vec2(0.,-1.)))*.125+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.0625+S(vec2(0.))*.25; gl_FragColor=vec4(texture2D(tB,vUv).rgb+c*.92,1.); }`, { tC: { value: null }, tB: { value: null }, uT: { value: new THREE.Vector2() } });
    this.passOut = new Pass(/* glsl */`uniform sampler2D tC,tB; uniform highp sampler2D tD; uniform float uBloom,uExp,uSat,uCA,uBlur,uVig,uHurt,uSlow,uFocus,uDof,uWhite,uNear; uniform vec3 uLift,uGain,uTintC; uniform vec2 uPx;
      vec3 aces(vec3 v){ v=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*v; v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081); return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*v,0.,1.); }
      void main(){ vec2 c=vUv-.5; float r2=dot(c,c); vec3 col;
        if(uDof>.01){ float z=uNear/max(1.-texture2D(tD,vUv).r,1e-7); float co=clamp(abs(z-uFocus)/uFocus-.18,0.,1.)*uDof*.011; vec3 s=vec3(0.); float a=0.; for(int i=0;i<20;i++){ float f=sqrt((float(i)+.5)/20.); s+=min(texture2D(tC,vUv+vec2(cos(a),sin(a)*uPx.x/uPx.y)*f*co).rgb,vec3(20.)); a+=2.399963; } col=s/20.; }
        else if(uBlur>.002){ vec3 s=vec3(0.); for(int i=0;i<10;i++) s+=texture2D(tC,vUv-c*uBlur*float(i)/10.*smoothstep(.02,.3,r2)).rgb; col=s/10.; }
        else { vec2 o=c*(uCA+.0008)*r2*4.; col=vec3(texture2D(tC,vUv+o).r,texture2D(tC,vUv).g,texture2D(tC,vUv-o).b); }
        #if SHARP>0
        if(uDof<=.01){ vec2 t=1./uPx; vec3 b=(texture2D(tC,vUv+vec2(t.x,0.)).rgb+texture2D(tC,vUv-vec2(t.x,0.)).rgb+texture2D(tC,vUv+vec2(0.,t.y)).rgb+texture2D(tC,vUv-vec2(0.,t.y)).rgb)*.25; col=max(col+clamp(col-b,-.25,.25)*.35,0.); }
        #endif
        col+=texture2D(tB,vUv).rgb*uBloom; col*=uExp; col=aces(col*1.12);
        col=pow(col,vec3(1./2.2)); float l=dot(col,vec3(.2126,.7152,.0722)); col=mix(vec3(l),col,uSat*(1.-uSlow*.45)); col=col*uGain+uLift*(1.-col)*(1.-col); col=mix(col,col*col*(3.-2.*col),.20); col=mix(col,col*vec3(.78,.98,1.22),uSlow*.8);
        col*=1.-uVig*smoothstep(.16,.62,r2); col=mix(col,vec3(.55,.03,.02),uHurt*smoothstep(.08,.5,r2)); col+=(hash12(gl_FragCoord.xy+fract(uTime)*317.)-.5)*.014; col=mix(col,uTintC,uWhite); gl_FragColor=vec4(col,1.); }`,
      { tC: { value: this.air.texture }, tB: { value: this.up[0].texture }, tD, uBloom: { value: 0.085 }, uExp: { value: 1.3 }, uSat: { value: 1.1 }, uCA: { value: 0 }, uBlur: { value: 0 }, uVig: { value: 0.42 }, uHurt: { value: 0 }, uSlow: { value: 0 }, uFocus: { value: 10 }, uDof: { value: 0 }, uWhite: { value: 0 }, uTintC: { value: new THREE.Color(1, 1, 1) }, uNear: this.near, uLift: { value: new THREE.Vector3(0, 0, 0) }, uGain: { value: new THREE.Color(1, 1, 1) }, uPx: this.px }, { defines: { SHARP: quality.sharp } });
    /** Dials for the rest of the game: uBlur, uCA, uHurt, uSlow, uDof with uFocus, uWhite with uTintC (full-screen flash), uExp, uSat, uVig, uBloom. */
    this.o = this.passOut.u; this.under = this.uUnder.value;
  }
  size(w, h) { this.W = w; this.H = h; this.resize(); }
  resize() {
    const w = Math.max(16, Math.round(this.W * this.scale)), h = Math.max(16, Math.round(this.H * this.scale)); this.px.value.set(w, h); this.scene.setSize(w, h); this.air.setSize(w, h); const hw = Math.max(8, w >> 1), hh = Math.max(8, h >> 1); this.hpx.value.set(hw, hh); if (this.fine) this.half.setSize(hw, hh);
    let a = w, b = h; for (let i = 0; i < 6; i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); this.down[i].setSize(a, b); this.up[i].setSize(a, b); }
  }
  /** Lowers the inner resolution when frames take too long and raises it again when there is room. */
  adapt(dt, min) {
    this.ms += (Math.min(dt * 1000, 80) - this.ms) * 0.04; this.wait = (this.wait || 0) - dt; if (this.wait > 0) return; let s = this.scale; if (this.ms > 21) s = Math.max(min, s - 0.1); else if (this.ms < 17.6 && s < 1) s = Math.min(1, s + 0.05); if (s !== this.scale) { this.scale = s; this.resize(); this.wait = this.ms > 21 ? 1.2 : 5; }
  }
  render(scene, cam) {
    const r = this.r, old = r.autoClear; this.near.value = cam.near; SHARED[3] = 1; r.autoClear = false; r.setRenderTarget(this.scene); r.clear(); r.render(scene, cam); SHARED[3] = 0;
    this.iv.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); if (this.fine) this.passHalf.render(r, this.half); this.passAir.render(r, this.air);
    const D = this.passDown.u, U = this.passUp.u; let src = this.air;
    for (let i = 0; i < 6; i++) { D.tC.value = src.texture; D.uT.value.set(1 / src.width, 1 / src.height); D.uFirst.value = i ? 0 : 1; this.passDown.render(r, this.down[i]); src = this.down[i]; }
    for (let i = 4; i >= 0; i--) { U.tC.value = src.texture; U.tB.value = this.down[i].texture; U.uT.value.set(1 / src.width, 1 / src.height); this.passUp.render(r, this.up[i]); src = this.up[i]; }
    this.passOut.render(r, null); r.autoClear = old;
  }
}
