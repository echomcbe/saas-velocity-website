import * as THREE from 'three';
import { G, Pass } from './gfx.js';

export class Post {
  constructor(renderer, quality) {
    this.r = renderer; this.q = quality; const H = THREE.HalfFloatType;
    const rt = (o = {}) => new THREE.WebGLRenderTarget(4, 4, { type: H, depthBuffer: false, ...o });
    this.scene = rt({ depthBuffer: true, samples: quality.msaa }); this.scene.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType);
    this.air = rt(); this.down = []; this.up = []; for (let i = 0; i < 6; i++) { this.down.push(rt()); this.up.push(rt()); }
    this.iv = { value: new THREE.Matrix4() }; this.px = { value: new THREE.Vector2() }; const tD = { value: this.scene.depthTexture };
    this.passAir = new Pass(/* glsl */`uniform sampler2D tC; uniform highp sampler2D tD; uniform mat4 uIV; uniform vec2 uPx; uniform float uUnder,uNear;
      float lin(float d){ return uNear/max(1.-d,1e-7); }
      void main(){ vec3 c=min(texture2D(tC,vUv).rgb,vec3(60.)); float d=texture2D(tD,vUv).r; vec4 w=uIV*vec4(vUv*2.-1.,d*2.-1.,1.); vec3 P=w.xyz/w.w; vec3 D=P-uCam; float L=length(D); D/=L; bool sky=d>=.9999999;
        float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
        #if AO>0
        if(!sky&&L<260.){ float z=lin(d),o=0.,rad=clamp(.95/z,.0035,.09); float a=j*6.283; for(int i=0;i<AO;i++){ float f=(float(i)+.5)/float(AO); vec2 k=vec2(cos(a),sin(a)*uPx.y/uPx.x)*rad*sqrt(f); a+=2.399963; float z1=lin(texture2D(tD,vUv+k).r),z2=lin(texture2D(tD,vUv-k).r); float dz=z*2.-z1-z2; float R=.95; o+=clamp(dz/(R*sqrt(f))-.06,0.,1.)*smoothstep(R*3.5,R,abs(z-z1))*smoothstep(R*3.5,R,abs(z-z2)); } c*=1.-clamp(o/float(AO)*1.5,0.,.72)*smoothstep(260.,120.,L); }
        #endif
        float FL=sky?2600.:L; vec3 hz=skyClear(normalize(vec3(D.x,max(D.y*.6,.02),D.z)));
        if(uUnder>.5){ float a=1.-exp(-L*.045); c=mix(c*exp(-L*vec3(.16,.035,.03)),vec3(.012,.13,.16)*(uSunCol*max(uSunDir.y,.1)*.4+uAmb),a); }
        else if(!sky){ float k=.0085,dy=D.y*L; float ha=exp(-max(uCam.y,0.)*k*.55); float it=abs(dy)>.01?(1.-exp(-dy*k*.55))/(dy*k*.55):1.; float f=1.-exp(-L*uFogAmt*(.00019+.00036*ha*clamp(it,0.,8.))); c=mix(c,hz*.92,clamp(f,0.,1.)); }
        #if RAYS>0
        if(uUnder<.5){ float mu=max(dot(D,uSunDir),0.); float ph=.07+.55*pow(mu,7.)+.16*mu; float len=min(FL,620.),st=len/float(RAYS),s=0.; for(int i=0;i<RAYS;i++){ vec3 p=uCam+D*(float(i)+j)*st; s+=terrainSun(p)*exp(-max(p.y,0.)*.0065); } c+=uSunCol*s*st*ph*.00026*uFogAmt; }
        #endif
        gl_FragColor=vec4(c,1.); }`, { tC: { value: this.scene.texture }, tD, uIV: this.iv, uPx: this.px, uUnder: { value: 0 }, uNear: { value: 0.12 } }, { defines: { AO: quality.ao, RAYS: quality.rays } });
    this.passDown = new Pass(`uniform sampler2D tC; uniform vec2 uT; uniform float uFirst; vec3 S(vec2 o){ return texture2D(tC,vUv+o*uT).rgb; }
      void main(){ vec3 c=S(vec2(0.))*.25+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.125+(S(vec2(2.,0.))+S(vec2(-2.,0.))+S(vec2(0.,2.))+S(vec2(0.,-2.)))*.0625; if(uFirst>.5){ float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.75,2.2,l); c=min(c,vec3(14.)); } gl_FragColor=vec4(c,1.); }`, { tC: { value: null }, uT: { value: new THREE.Vector2() }, uFirst: { value: 0 } });
    this.passUp = new Pass(`uniform sampler2D tC,tB; uniform vec2 uT; vec3 S(vec2 o){ return texture2D(tC,vUv+o*uT).rgb; }
      void main(){ vec3 c=(S(vec2(1.,0.))+S(vec2(-1.,0.))+S(vec2(0.,1.))+S(vec2(0.,-1.)))*.125+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.0625+S(vec2(0.))*.25; gl_FragColor=vec4(texture2D(tB,vUv).rgb+c*.92,1.); }`, { tC: { value: null }, tB: { value: null }, uT: { value: new THREE.Vector2() } });
    this.passOut = new Pass(/* glsl */`uniform sampler2D tC,tB; uniform highp sampler2D tD; uniform float uBloom,uExp,uSat,uCA,uBlur,uVig,uHurt,uSlow,uFocus,uDof,uFlash,uNear; uniform vec3 uLift,uGain; uniform vec2 uPx;
      vec3 aces(vec3 v){ v=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*v; v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081); return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*v,0.,1.); }
      void main(){ vec2 c=vUv-.5; float r2=dot(c,c); vec3 col;
        if(uDof>.01){ float z=uNear/max(1.-texture2D(tD,vUv).r,1e-7); float co=clamp(abs(z-uFocus)/uFocus-.18,0.,1.)*uDof*.011; vec3 s=vec3(0.); float a=0.; for(int i=0;i<20;i++){ float f=sqrt((float(i)+.5)/20.); s+=min(texture2D(tC,vUv+vec2(cos(a),sin(a)*uPx.x/uPx.y)*f*co).rgb,vec3(20.)); a+=2.399963; } col=s/20.; }
        else if(uBlur>.002){ vec3 s=vec3(0.); for(int i=0;i<10;i++) s+=texture2D(tC,vUv-c*uBlur*float(i)/10.*smoothstep(.02,.3,r2)).rgb; col=s/10.; }
        else { vec2 o=c*(uCA+.0012)*r2*4.; col=vec3(texture2D(tC,vUv+o).r,texture2D(tC,vUv).g,texture2D(tC,vUv-o).b); }
        #if SHARP>0
        if(uDof<=.01){ vec2 t=1./uPx; vec3 b=(texture2D(tC,vUv+vec2(t.x,0.)).rgb+texture2D(tC,vUv-vec2(t.x,0.)).rgb+texture2D(tC,vUv+vec2(0.,t.y)).rgb+texture2D(tC,vUv-vec2(0.,t.y)).rgb)*.25; col=max(col+clamp(col-b,-.25,.25)*.35,0.); }
        #endif
        col+=texture2D(tB,vUv).rgb*uBloom; col*=uExp; col=aces(col*1.12); 
        col=pow(col,vec3(1./2.2)); float l=dot(col,vec3(.2126,.7152,.0722)); col=mix(vec3(l),col,uSat*(1.-uSlow*.45)); col=col*uGain+uLift*(1.-col)*(1.-col); col=mix(col,col*col*(3.-2.*col),.22); col=mix(col,col*vec3(.78,.98,1.22),uSlow*.8);
        col*=1.-uVig*smoothstep(.12,.62,r2); col=mix(col,vec3(.55,.03,.02),uHurt*smoothstep(.08,.5,r2)); col+=(hash12(gl_FragCoord.xy+fract(uTime)*317.)-.5)*.022; col=mix(col,vec3(1.),uFlash); gl_FragColor=vec4(col,1.); }`,
      { tC: { value: this.air.texture }, tB: { value: this.up[0].texture }, tD, uBloom: { value: 0.085 }, uExp: { value: 1.32 }, uSat: { value: 1.1 }, uCA: { value: 0 }, uBlur: { value: 0 }, uVig: { value: 0.5 }, uHurt: { value: 0 }, uSlow: { value: 0 }, uFocus: { value: 10 }, uDof: { value: 0 }, uFlash: { value: 0 }, uNear: { value: 0.12 }, uLift: { value: new THREE.Vector3(0, 0, 0) }, uGain: { value: new THREE.Vector3(1, 1, 1) }, uPx: this.px }, { defines: { SHARP: quality.sharp } });
    this.o = this.passOut.u;
  }
  size(w, h) {
    this.px.value.set(w, h); this.scene.setSize(w, h); this.air.setSize(w, h);
    let a = w, b = h; for (let i = 0; i < 6; i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); this.down[i].setSize(a, b); this.up[i].setSize(a, b); }
  }
  render(scene, cam) {
    const r = this.r; r.setRenderTarget(this.scene); r.clear(); r.render(scene, cam);
    this.iv.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); this.passAir.render(r, this.air);
    const D = this.passDown.u, U = this.passUp.u; let src = this.air;
    for (let i = 0; i < 6; i++) { D.tC.value = src.texture; D.uT.value.set(1 / src.width, 1 / src.height); D.uFirst.value = i ? 0 : 1; this.passDown.render(r, this.down[i]); src = this.down[i]; }
    for (let i = 4; i >= 0; i--) { U.tC.value = src.texture; U.tB.value = this.down[i].texture; U.uT.value.set(1 / src.width, 1 / src.height); this.passUp.render(r, this.up[i]); src = this.up[i]; }
    this.passOut.render(r, null);
  }
}
