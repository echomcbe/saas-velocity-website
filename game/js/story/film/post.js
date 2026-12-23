// The film's own camera room: glow, light shafts, soft focus, colour, grain, and the ring that opens from one picture into the next.
import * as THREE from 'three';

const tri = new THREE.BufferGeometry(); tri.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
const eye = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
class Pass {
  constructor(frag, u) { this.u = u; this.mat = new THREE.ShaderMaterial({ uniforms: u, depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.NoBlending, vertexShader: 'varying vec2 v; void main(){ v=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'precision highp float; varying vec2 v;\n' + frag }); this.scene = new THREE.Scene(); const m = new THREE.Mesh(tri, this.mat); m.frustumCulled = false; this.scene.add(m); }
  draw(r, to) { r.setRenderTarget(to || null); r.render(this.scene, eye); }
  dispose() { this.mat.dispose(); }
}
const V = (x) => ({ value: x }), HF = THREE.HalfFloatType;

export class FilmPost {
  constructor(renderer, quality) {
    this.r = renderer; const low = quality?.name === 'low'; this.low = low; const rt = (o = {}) => new THREE.WebGLRenderTarget(4, 4, { type: HF, depthBuffer: false, ...o });
    this.raw = rt({ depthBuffer: true, samples: low ? 0 : 4 }); this.raw.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType); this.down = []; this.up = []; this.n = 5; for (let i = 0; i < this.n; i++) { this.down.push(rt()); this.up.push(rt()); } this.rays = rt();
    this.now = rt({ type: THREE.UnsignedByteType }); this.old = rt({ type: THREE.UnsignedByteType });
    this.pDown = new Pass(`uniform sampler2D t; uniform vec2 p; uniform float first; vec3 S(vec2 o){ return texture2D(t,v+o*p).rgb; }
      void main(){ vec3 c=S(vec2(0.))*.25+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.125+(S(vec2(2.,0.))+S(vec2(-2.,0.))+S(vec2(0.,2.))+S(vec2(0.,-2.)))*.0625; if(first>.5){ c=min(max(c,0.),vec3(18.)); float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.55,2.,l); } gl_FragColor=vec4(c,1.); }`, { t: V(null), p: V(new THREE.Vector2()), first: V(0) });
    this.pUp = new Pass(`uniform sampler2D t,b; uniform vec2 p; vec3 S(vec2 o){ return texture2D(t,v+o*p).rgb; }
      void main(){ vec3 c=S(vec2(0.))*.25+(S(vec2(1.,0.))+S(vec2(-1.,0.))+S(vec2(0.,1.))+S(vec2(0.,-1.)))*.125+(S(vec2(1.,1.))+S(vec2(-1.,1.))+S(vec2(1.,-1.))+S(vec2(-1.,-1.)))*.0625; gl_FragColor=vec4(texture2D(b,v).rgb+c*.95,1.); }`, { t: V(null), b: V(null), p: V(new THREE.Vector2()) });
    this.pRays = new Pass(`uniform sampler2D t; uniform vec2 at; void main(){ vec2 d=(at-v)/22.; vec2 q=v; vec3 c=vec3(0.); float w=1.; for(int i=0;i<22;i++){ c+=texture2D(t,q).rgb*w; w*=.94; q+=d; } gl_FragColor=vec4(c/13.,1.); }`, { t: V(null), at: V(new THREE.Vector2(0.5, 0.5)) });
    this.pOut = new Pass(/* glsl */`uniform sampler2D t,b,ry; uniform highp sampler2D dp; uniform float bloom,rays,ex,sat,con,vig,grain,time,dof,focus,near,far,white,dark; uniform vec3 lift,gain,whiteC; uniform vec2 px;
      vec3 aces(vec3 q){ q=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*q; q=(q*(q+.0245786)-.000090537)/(q*(.983729*q+.4329510)+.238081); return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*q,0.,1.); }
      float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      float lin(float d){ return near*far/(far-d*(far-near)); }
      void main(){ vec3 c; if(dof>.001){ float z=lin(texture2D(dp,v).r); float co=clamp(abs(z-focus)/max(z,.1)-.06,0.,1.)*dof*.02; vec3 s=vec3(0.); float W=0.,a=h(gl_FragCoord.xy)*6.28; for(int i=0;i<TAPS;i++){ float f=sqrt((float(i)+.5)/float(TAPS)); vec2 o=vec2(cos(a),sin(a)*px.x/px.y)*f*co; a+=2.399963; float z2=lin(texture2D(dp,v+o).r); float w=z2<z-.6?clamp(abs(z2-focus)/max(z2,.1)*8.,.05,1.):1.; s+=min(texture2D(t,v+o).rgb,vec3(12.))*w; W+=w; } c=s/W; } else c=texture2D(t,v).rgb;
        c=max(c,0.)+texture2D(b,v).rgb*bloom+texture2D(ry,v).rgb*rays; c=aces(c*ex); c=pow(c,vec3(1./2.2)); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,sat); c=c*gain+lift*(1.-c)*(1.-c); c=mix(c,c*c*(3.-2.*c),con); vec2 q=v-.5; c*=1.-vig*smoothstep(.10,.62,dot(q,q)*1.25); c+=(h(gl_FragCoord.xy+fract(time)*317.)-.5)*grain; c=mix(c,whiteC,white); c*=1.-dark; gl_FragColor=vec4(clamp(c,0.,1.),1.); }`,
      { t: V(this.raw.texture), b: V(this.up[0].texture), ry: V(this.rays.texture), dp: V(this.raw.depthTexture), bloom: V(0.12), rays: V(0), ex: V(1), sat: V(1.05), con: V(0.25), vig: V(0.6), grain: V(0.03), time: V(0), dof: V(0), focus: V(10), near: V(0.1), far: V(500), white: V(0), dark: V(0), lift: V(new THREE.Vector3()), gain: V(new THREE.Color(1, 1, 1)), whiteC: V(new THREE.Color(1, 0.97, 0.9)), px: V(new THREE.Vector2(1, 1)) }); this.pOut.mat.defines = { TAPS: low ? 10 : 24 };
    // the change from one picture to the next. kind 0 none, 1 ring opens, 2 ring closes, 3 melt through carved stone
    this.pMix = new Pass(/* glsl */`uniform sampler2D a,b; uniform float k,kind,asp,zoom,r0; uniform vec2 at; uniform vec3 col;
      float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
      void main(){ vec3 B=texture2D(b,v).rgb; if(kind<.5||k>=1.){ gl_FragColor=vec4(B,1.); return; } vec2 q=(v-at)*vec2(asp,1.); float r=length(q); vec2 za=(v-at)*(1.-zoom*k)+at;
        if(kind<2.5){ bool op=kind<1.5; float far=length(vec2(asp,1.))*.62+length((at-.5)*vec2(asp,1.)); float R=op?mix(r0,far,pow(k,1.7)):mix(r0,far,pow(1.-k,1.35)); float wob=(n(q*9.)-.5)*.012; float d=(r-R+wob); float w=.018+.05*R; vec2 dir=r>1e-4?q/r/vec2(asp,1.):vec2(0.); float bend=exp(-d*d/(w*w))*.05;
          vec3 A=texture2D(a,za-dir*bend).rgb; vec3 N=texture2D(b,v+dir*bend).rgb; if(r0>.001&&!op) A=mix(A,texture2D(b,v).rgb,smoothstep(.72,1.,k)); if(r0>.001&&op) N=mix(texture2D(a,za).rgb,N,smoothstep(0.,.22,k)); vec3 inn=op?N:A,out_=op?A:N; float m=smoothstep(-.003,.003,d); vec3 c=mix(inn,out_,m); float band=smoothstep(w*.9,w*.55,abs(d-w*.2)); float hi=exp(-pow((d+w*.35)/(w*.18),2.)); float lo=exp(-pow((d-w*.75)/(w*.3),2.));
          float vis=smoothstep(0.,.06,k)*smoothstep(1.,.86,k); c=mix(c,col*(.30+.35*n(vec2(atan(q.y,q.x)*7.,r*40.))),band*.92*vis); c+=col*hi*1.15*vis; c*=1.-lo*.55*vis; c+=col*exp(-abs(d)*13.)*.28*vis; gl_FragColor=vec4(c,1.); return; }
        float g=n(v*vec2(asp,1.)*5.)*.6+n(v*vec2(asp,1.)*17.)*.3+n(v*vec2(asp,1.)*51.)*.1; float t=k*1.3-.15; float m=smoothstep(g-.12,g+.12,t); vec3 A=texture2D(a,za).rgb; vec3 c=mix(A,B,m); c+=col*exp(-pow((g-t)/.05,2.))*.22*smoothstep(0.,.1,k)*smoothstep(1.,.8,k); gl_FragColor=vec4(c,1.); }`,
      { a: V(this.old.texture), b: V(this.now.texture), k: V(1), kind: V(0), asp: V(1.78), zoom: V(0.05), r0: V(0), at: V(new THREE.Vector2(0.5, 0.5)), col: V(new THREE.Color('#ffd58a')) });
    this.o = this.pOut.u; this.mix = this.pMix.u; this.base = {}; for (const k in this.o) { const x = this.o[k].value; if (typeof x === 'number') this.base[k] = x; } this.first = true; this.size(renderer.domElement.width, renderer.domElement.height);
  }
  size(w, h) {
    if (!w || !h) return; this.w = w; this.h = h; const k = this.low ? 1 : Math.min(1, Math.sqrt(2.3e6 / (w * h))), W = Math.round(w * k), H = Math.round(h * k); this.raw.setSize(W, H); this.now.setSize(W, H); this.old.setSize(W, H); this.o.px.value.set(W, H); this.mix.asp.value = w / h; let a = W, b = H; for (let i = 0; i < this.n; i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); this.down[i].setSize(a, b); this.up[i].setSize(a, b); } this.rays.setSize(Math.max(2, W >> 2), Math.max(2, H >> 2));
  }
  /** Dials of the look back to their middle position, then the shot's own look. */
  look(o = {}) { for (const k in this.base) this.o[k].value = this.base[k]; this.o.lift.value.set(0, 0, 0); this.o.gain.value.set(1, 1, 1); this.o.whiteC.value.set(1, 0.97, 0.9); this.sun = null; for (const k in o) { const q = this.o[k]; if (!q) continue; if (typeof o[k] === 'number') q.value = o[k]; else if (Array.isArray(o[k])) q.value.set(...o[k]); else q.value.set(o[k]); } }
  /** Keeps the last finished picture, to leave from it. */
  keep(kind, o = {}) { const t = this.now; this.now = this.old; this.old = t; this.mix.a.value = this.old.texture; this.mix.b.value = this.now.texture; this.mix.kind.value = this.first ? 0 : { cut: 0, open: 1, close: 2, melt: 3 }[kind] ?? 0; this.mix.k.value = 0; this.mix.at.value.set(...(o.at || [0.5, 0.5])); this.mix.col.value.set(o.color || '#ffd58a'); this.mix.zoom.value = o.zoom ?? 0.06; this.mix.r0.value = o.r0 || 0; }
  /** A small copy of the last finished picture, to hang on a wall. */
  photo(w = 768) { const h = Math.max(2, Math.round((w * this.h) / this.w)), t = new THREE.WebGLRenderTarget(w, h, { depthBuffer: false }), r = this.r, tm = r.toneMapping, p = (this.pCopy ||= new Pass('uniform sampler2D t; void main(){ gl_FragColor=vec4(texture2D(t,v).rgb,1.); }', { t: V(null) })); r.toneMapping = THREE.NoToneMapping; p.u.t.value = this.now.texture; p.draw(r, t); r.setRenderTarget(null); r.toneMapping = tm; return t; }
  /** Draws the film stage. draw = own way to fill the picture (the real world), otherwise scene and camera. */
  render(scene, cam, own) {
    const r = this.r, ac = r.autoClear, tm = r.toneMapping; r.autoClear = true; r.toneMapping = THREE.NoToneMapping; const O = this.o;
    if (own) own(this.now); else {
      r.setRenderTarget(this.raw); r.clear(); r.render(scene, cam); r.autoClear = false; let src = this.raw; const D = this.pDown.u, U = this.pUp.u;
      for (let i = 0; i < this.n; i++) { D.t.value = src.texture; D.p.value.set(1 / src.width, 1 / src.height); D.first.value = i ? 0 : 1; this.pDown.draw(r, this.down[i]); src = this.down[i]; }
      for (let i = this.n - 2; i >= 0; i--) { U.t.value = src.texture; U.b.value = this.down[i].texture; U.p.value.set(1 / src.width, 1 / src.height); this.pUp.draw(r, this.up[i]); src = this.up[i]; }
      if (O.rays.value > 0.001 && this.sun) { S.copy(this.sun).project(cam); if (S.z < 1) { this.pRays.u.at.value.set(S.x * 0.5 + 0.5, S.y * 0.5 + 0.5); this.pRays.u.t.value = this.down[1].texture; this.pRays.draw(r, this.rays); } }
      O.near.value = cam.near; O.far.value = cam.far; this.pOut.draw(r, this.now);
    }
    r.autoClear = false; this.pMix.draw(r, null); r.autoClear = ac; r.toneMapping = tm; this.first = false;
  }
  dispose() { this.pCopy?.dispose(); for (const p of [this.pDown, this.pUp, this.pRays, this.pOut, this.pMix]) p.dispose(); for (const t of [this.raw, this.rays, this.now, this.old, ...this.down, ...this.up]) t.dispose(); this.raw.depthTexture?.dispose(); }
}
const S = new THREE.Vector3();
