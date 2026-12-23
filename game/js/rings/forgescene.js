// The smith's fire. One small playable scene for two jobs:
//   forgeScene(g, {mode: 'forge', record, cls, parents: [ids], pieces: n, title, line})   the Ring Forge: blow the bellows, three timed blows, quench, the new ring rises and turns
//   forgeScene(g, {mode: 'temper', id, stage, cls, smith, from: 0..4, trinkets, name})    a village smith: three timed blows, a quick quench, one more gold nail in the ring
// Resolves with {quality 0..1, blows: [..], left: true if the player walked away before the first blow}. Nothing can fail: a bad blow is only a less loud one.
// It draws its own room with its own lights and its own film, so the world outside stands still and nothing in it is touched. Everything is thrown away at the end.
import * as THREE from 'three';
import { Jewel, S, M, at, arc, curve, mix, lerp, clamp, smooth, PI, TAU, smithMaterials } from './designs/kit.js';
import { line as seg } from './designs/parts.js';
import { buildRing } from './ringmodel.js';

const { sin, cos, abs, max, min, exp } = Math, COL = { fire: '#ff6a2b', water: '#2fb6d8', ice: '#bfeaff', earth: '#d99a55', leaf: '#7fc84a', magic: '#9a5cff', sky: '#8fc4ff', electric: '#ffd21f', fairy: '#ff8fc0', dark: '#7a6ad0', light: '#ffe08a', poison: '#a6f02f' }, TWELVE = Object.keys(COL);
const ANVIL = new THREE.Vector3(0, 0.13, 0), HEARTH = new THREE.Vector3(-5.6, 0.75, -2.6), TROUGH = new THREE.Vector3(5.2, -1.0, -1.1), RISE = new THREE.Vector3(0.0, 1.25, 0.9), K = 0.72; // K = size of a ring here
const ease = (k) => k * k * (3 - 2 * k), out = (k) => 1 - (1 - k) ** 3, rnd = (a, b) => a + Math.random() * (b - a);
const V = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------- the film: glow, curve, soft dark corners ----------
const QUAD = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
class Film {
  constructor(r, low) {
    this.r = r; this.low = low; const H = { type: THREE.HalfFloatType, depthBuffer: false }; this.raw = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: low ? 2 : 4 }); this.d = []; this.b = []; for (let i = 0; i < 5; i++) { this.d.push(new THREE.WebGLRenderTarget(4, 4, H)); this.b.push(new THREE.WebGLRenderTarget(4, 4, H)); }
    const mat = (fragmentShader, uniforms) => new THREE.ShaderMaterial({ vertexShader: QUAD, fragmentShader, uniforms, depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.NoBlending }), v2 = () => ({ value: new THREE.Vector2() });
    this.down = mat('uniform sampler2D t;uniform vec2 p;uniform float f;varying vec2 u;vec3 S(float x,float y){return texture2D(t,u+vec2(x,y)*p).rgb;}void main(){vec3 c=S(0.,0.)*.25+(S(1.,1.)+S(-1.,1.)+S(1.,-1.)+S(-1.,-1.))*.125+(S(2.,0.)+S(-2.,0.)+S(0.,2.)+S(0.,-2.))*.0625;if(f>.5){c=min(c,vec3(12.));float l=max(c.r,max(c.g,c.b));c*=smoothstep(.7,2.,l);}gl_FragColor=vec4(c,1.);}', { t: { value: null }, p: v2(), f: { value: 0 } });
    this.up = mat('uniform sampler2D t,b;uniform vec2 p;varying vec2 u;vec3 S(float x,float y){return texture2D(t,u+vec2(x,y)*p).rgb;}void main(){gl_FragColor=vec4(texture2D(b,u).rgb+.9*((S(1.,0.)+S(-1.,0.)+S(0.,1.)+S(0.,-1.))*.125+(S(1.,1.)+S(-1.,1.)+S(1.,-1.)+S(-1.,-1.))*.0625+S(0.,0.)*.25),1.);}', { t: { value: null }, b: { value: null }, p: v2() });
    this.end = mat(`uniform sampler2D t,b;uniform float fade,white,time,asp;uniform vec3 tint;varying vec2 u;float hs(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}vec3 aces(vec3 v){v=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*v;v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081);return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*v,0.,1.);}
      void main(){vec2 q=u-.5;vec3 c=texture2D(t,u).rgb+texture2D(b,u).rgb*.11;c+=tint*white;c*=1.12;c=aces(c);c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c));c=mix(c,c*c*(3.-2.*c),.16);c*=1.-.6*smoothstep(.12,.62,dot(q,q));c+=(hs(gl_FragCoord.xy+fract(time)*91.)-.5)*.013;gl_FragColor=vec4(c*fade,1.);}`, { t: { value: null }, b: { value: null }, fade: { value: 0 }, white: { value: 0 }, time: { value: 0 }, asp: { value: 1 }, tint: { value: new THREE.Color('#ffe2b0') } });
    this.s = new THREE.Scene(); this.c = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.down); this.q.frustumCulled = false; this.s.add(this.q);
  }
  size(w, h) { if (w === this.w && h === this.h) return; this.w = w; this.h = h; this.raw.setSize(w, h); for (let i = 0; i < 5; i++) { const a = max(2, w >> (i + 1)), b = max(2, h >> (i + 1)); this.d[i].setSize(a, b); this.b[i].setSize(a, b); } }
  pass(m, to) { this.q.material = m; this.r.setRenderTarget(to); this.r.render(this.s, this.c); }
  draw(scene, cam) {
    const r = this.r, o = { a: r.autoClear, s: r.shadowMap.autoUpdate, t: r.toneMapping, rt: r.getRenderTarget() }; r.toneMapping = THREE.NoToneMapping; r.autoClear = true; r.shadowMap.autoUpdate = true; r.shadowMap.needsUpdate = true; r.setRenderTarget(this.raw); r.render(scene, cam); r.shadowMap.autoUpdate = false; let src = this.raw; const D = this.down.uniforms, P = this.up.uniforms, E = this.end.uniforms;
    for (let i = 0; i < 5; i++) { D.t.value = src.texture; D.p.value.set(1 / src.width, 1 / src.height); D.f.value = i ? 0 : 1; this.pass(this.down, this.d[i]); src = this.d[i]; } for (let i = 3; i >= 0; i--) { P.t.value = src.texture; P.b.value = this.d[i].texture; P.p.value.set(1 / src.width, 1 / src.height); this.pass(this.up, this.b[i]); src = this.b[i]; }
    E.t.value = this.raw.texture; E.b.value = src.texture; this.pass(this.end, null); r.autoClear = o.a; r.shadowMap.autoUpdate = o.s; r.toneMapping = o.t; r.setRenderTarget(o.rt);
  }
  dispose() { this.raw.dispose(); for (const t of [...this.d, ...this.b]) t.dispose(); this.down.dispose(); this.up.dispose(); this.end.dispose(); this.q.geometry.dispose(); }
}

// ---------- sparks, embers and steam: thrown once, then moved by the graphics card ----------
class Bits {
  constructor(n, time, steam, noise) {
    this.n = n; this.i = 0; const g = (this.g = new THREE.InstancedBufferGeometry()), q = new THREE.PlaneGeometry(2, 2); g.index = q.index; g.setAttribute('position', q.attributes.position); g.instanceCount = n; this.a = {}; for (const [k, m] of [['iP', 3], ['iV', 3], ['iT', 4]]) { const b = (this.a[k] = new THREE.InstancedBufferAttribute(new Float32Array(n * m), m)); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, b); } for (let i = 0; i < n; i++) this.a.iT.array[i * 4] = -99;
    this.m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { uT: time, uN: { value: noise }, uC: { value: new THREE.Color('#ffd0a0') } }, defines: steam ? { STEAM: 1 } : {},
      vertexShader: `attribute vec3 iP,iV; attribute vec4 iT; uniform float uT; varying vec2 q; varying float k,sd; void main(){ q=position.xy; float a=uT-iT.x; k=a/iT.y; sd=fract(iT.x*7.31+iP.x*3.7+iV.y); if(a<0.||k>1.){ gl_Position=vec4(2.,2.,2.,1.); return; }
        #ifdef STEAM
        float dr=(1.-exp(-1.6*a))/1.6; vec3 p=iP+iV*dr+vec3(sin(a*1.3+sd*6.)*.12,a*a*.10,0.); float s=iT.z*(.35+1.5*sqrt(k)), an=sd*6.283+a*(sd-.5)*.8; vec4 m=modelViewMatrix*vec4(p,1.); m.xy+=mat2(cos(an),sin(an),-sin(an),cos(an))*position.xy*s; gl_Position=projectionMatrix*m; }
        #else
        float D=iT.w>0.?1.5:.7, dr=(1.-exp(-D*a))/D; vec3 g=vec3(0.,-iT.w,0.); vec3 p=iP+iV*dr+g*a*a*.5; if(iT.w<=0.) p+=vec3(sin(a*2.1+sd*9.)*.16,0.,cos(a*1.7+sd*5.)*.12)*a; vec3 v=iV*exp(-D*a)+g*a; vec4 m=modelViewMatrix*vec4(p,1.); vec2 d=(modelViewMatrix*vec4(v,0.)).xy; float l=length(d); d=l>1e-4?d/l:vec2(0.,1.); float s=iT.z*(1.-.6*k); m.xy+=d*position.x*s*(1.+min(l*(iT.w>0.?1.7:.4),16.))+vec2(-d.y,d.x)*position.y*s; gl_Position=projectionMatrix*m; }
        #endif`,
      fragmentShader: `precision highp sampler3D; uniform sampler3D uN; uniform vec3 uC; uniform float uT; varying vec2 q; varying float k,sd; void main(){ float r=length(q); if(r>1.) discard;
        #ifdef STEAM
        float n=texture(uN,vec3(q*.42+sd*3.,sd*5.+uT*.05)).r*.65+texture(uN,vec3(q*.95-sd,uT*.08)).r*.35; float a=smoothstep(.34,.72,n+.34*(1.-r))*smoothstep(1.,.35,r)*smoothstep(0.,.06,k)*(1.-k)*(1.-k)*.5; gl_FragColor=vec4(uC*(.35+.75*n)*a,a);
        #else
        float a=pow(1.-r,1.6)*smoothstep(1.,.55,k); vec3 c=mix(vec3(9.,5.4,2.2),vec3(4.,.7,.06),smoothstep(0.,.75,k+sd*.2)); gl_FragColor=vec4(c*a,a*.2);
        #endif
      }` });
    this.mesh = new THREE.Mesh(g, this.m); this.mesh.frustumCulled = false; this.mesh.renderOrder = steam ? 4 : 5; this.t = time;
  }
  add(p, v, life, size, fall = 7, late = 0) { const i = this.i++ % this.n, A = this.a; A.iP.setXYZ(i, p.x, p.y, p.z); A.iV.setXYZ(i, v.x, v.y, v.z); A.iT.setXYZW(i, this.t.value + late, life, size, fall); A.iP.needsUpdate = A.iV.needsUpdate = A.iT.needsUpdate = true; }
  dispose() { this.g.dispose(); this.m.dispose(); }
}

/** The mark that tells you when to strike, and how hot the fire is. */
const dial = () => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, side: THREE.DoubleSide, uniforms: { mode: { value: 0 }, a: { value: 0 }, r: { value: 2 }, v: { value: 0 }, band: { value: 0 }, pop: { value: 1 }, popC: { value: new THREE.Color() }, col: { value: new THREE.Color() } },
  vertexShader: 'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform float mode,a,r,v,band,pop; uniform vec3 popC,col; varying vec2 p; float ln(float d,float w){ float f=fwidth(d); return smoothstep(w+f,w,abs(d)); }
    void main(){ float R=length(p),A=atan(p.x,p.y); vec4 o=vec4(0.); vec3 iv=vec3(1.,.93,.78);
      if(mode<.5){ float t=(A+2.3)/4.6; float in1=step(0.,t)*step(t,1.); float d=R-1.72; float tr=ln(d,.045)*in1; float zone=step(.62,t)*step(t,.86); vec3 c=mix(vec3(.16,.12,.1),mix(vec3(.9,.62,.2),vec3(2.6,1.9,.8),band),zone); o=vec4(c*tr*.9,tr*.75); float fl=ln(d,.026)*in1*step(t,v); vec3 h=mix(vec3(1.6,.12,.02),vec3(2.6,1.3,.25),smoothstep(.2,.7,v)); h=mix(h,vec3(3.2,2.8,2.),smoothstep(.86,1.,v)); o=mix(o,vec4(h,1.),fl); float nd=ln((t-v)*4.6*1.72,.016)*smoothstep(.17,.15,abs(d)); o=mix(o,vec4(iv*1.8,1.),nd); }
      else { float th=smoothstep(.34,.0,abs(r-1.2)); float tg=ln(R-1.2,.014); float tk=ln((fract(A/6.28318*12.+.5)-.5)/12.*6.28318*R,.010)*smoothstep(1.27,1.28,R)*smoothstep(1.38,1.37,R); o=vec4(iv*(tg+tk)*(.75+.5*th),(tg+tk)*.9); float cl=ln(R-r,.022+.02*th); vec3 cc=mix(iv*.95,vec3(3.4,2.2,.7),th); o=mix(o,vec4(cc,1.),cl*smoothstep(3.0,2.2,r)); float gl=exp(-abs(R-r)*9.)*.22*th; o.rgb+=vec3(1.4,.8,.25)*gl; }
      if(pop<1.){ float e=ln(R-1.2-1.5*pop,.05*(1.-pop)+.004)*(1.-pop); o.rgb+=popC*e*2.; o.a=max(o.a,e*.4); }
      gl_FragColor=o*a; }` });

/** Light that has no surface: the fire (0), the rays behind a new ring (1), dusty light from the roof (2). */
const airy = (mode, time, noise, seed = 0) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: true, toneMapped: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { uT: time, uN: { value: noise }, uC: { value: new THREE.Color('#ffd9a8') }, uK: { value: 1 }, uS: { value: seed } }, defines: { MODE: mode },
  vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `precision highp sampler3D; uniform sampler3D uN; uniform float uT,uK,uS; uniform vec3 uC; varying vec2 u;
    void main(){
    #if MODE==0
      float px=u.x*2.-1., y=u.y/max(.08,uK); vec3 q=vec3(px*.95+uS,u.y*.55-uT*.62,uS*.7+uT*.06); float n=texture(uN,q).r-.5, m=texture(uN,q*2.4+vec3(0.,-uT*.5,0.)).r-.5; float t=n*2.1+m*1.0;
      float x=abs(px+n*.4*y); float f=.46*smoothstep(1.,.35,x+.45*y)+.1-y*.62+t*(.2+1.05*y); float a=smoothstep(.02,.13,f)*smoothstep(1.3,.85,y)*smoothstep(1.,.86,abs(px))*smoothstep(1.,.74,u.y); float c1=smoothstep(.16,.5,f), c2=smoothstep(.5,1.0,f+.12*(1.-y));
      vec3 c=mix(vec3(1.5,.17,.02),vec3(2.3,.72,.09),c1); c=mix(c,vec3(2.7,1.75,.62),c2); a*=.86; gl_FragColor=vec4(c*a*.8,a*.42);
    #elif MODE==1
      vec2 p=u*2.-1.; float d=length(p), a=atan(p.y,p.x)+uT*uS; vec3 q=vec3(cos(a)*.8,sin(a)*.8,uT*.035); float n=texture(uN,q).r*.62+texture(uN,q*2.6+vec3(0.,0.,uT*.05)).r*.38; float b=smoothstep(.44,.74,n), s=smoothstep(1.,.1,d); gl_FragColor=vec4((uC*(b*s*s*.95+exp(-d*d*9.)*.6)+vec3(1.,.9,.7)*exp(-d*d*26.)*.25)*uK,0.);
    #else
      float w=mix(1.,.2,u.y), x=abs(u.x*2.-1.)/w; float n=texture(uN,vec3(u.x*.7,u.y*.6-uT*.012,uT*.02)).r; float a=smoothstep(1.,.0,x); a*=a*smoothstep(0.,.3,u.y)*smoothstep(1.,.55,u.y)*(.35+1.1*n); gl_FragColor=vec4(uC*a*uK,0.);
    #endif
    }` });

// ---------- the hall ----------
function hall(j, hot) { // j: cold things, hot: things that light themselves
  j.in(M().t(0, -2.34, 0).rx(-PI / 2), () => { j.grid(j.seg(40), j.seg(26), (u, v) => { const x = lerp(-15, 15, u), y = lerp(-8, 11, v); return [x, y, 0]; }, { s: S.stone, v: 60, c: '#6a5a5c', flip: true }); j.tube(arc(3.3, 0, TAU, 0.0), { closed: true, r: 0.05, flat: 0.5, n: 90, k: 6, s: S.gold, c: '#b9893e' }); j.tube(arc(3.6, 0, TAU, 0.0), { closed: true, r: 0.022, flat: 0.5, n: 90, k: 5, s: S.gold, c: '#b9893e' }); for (let i = 0; i < 12; i++) j.in(at(i / 12 * TAU, 3.45, 0.01), () => j.ball([0.07, 0.07, 0.03], { s: S.gold, c: '#b9893e', n: 4, k: 8 })); });
  // the great anvil: one block, standing on a stump of black stone
  j.in(M().t(0, 0, -0.78), () => j.plate([[-1.38, -0.02], [-1.36, 0], [1.86, 0], [1.88, -0.02], [1.88, -0.32], [1.3, -0.56], [0.86, -0.74], [0.66, -0.96], [0.64, -1.2], [0.86, -1.46], [1.24, -1.62], [1.3, -1.8], [-1.24, -1.8], [-1.18, -1.62], [-0.82, -1.46], [-0.6, -1.2], [-0.62, -0.96], [-0.86, -0.72], [-1.38, -0.5]], { depth: 1.56, bevel: 0.035, s: S.steel, r: 0.46, v: 200, c: (u, v) => mix('#3f434e', '#868da0', smooth(-1.2, 0, v)) }));
  j.tube(curve([[-1.3, -0.24, 0], [-1.9, -0.19, 0], [-2.5, -0.1, 0], [-3.05, 0.03, 0]]), { r: (t) => 0.36 * (1 - t) ** 0.62 + 0.012, flat: 0.72, n: 26, k: 18, s: S.steel, r0: 0.2, c: '#5c6270', cap: 0 });
  j.in(M().t(0, -1.8, 0), () => j.lathe([[1.75, -0.56], [1.72, -0.3], [1.6, -0.08], [1.5, 0], [0.01, 0.01]], { s: S.basalt, g: 0.02, n: 30 })); for (const s of [-1, 1]) { j.tube(seg([-1.32, -0.085, s * 0.785], [1.82, -0.085, s * 0.785]), { r: 0.02, n: 12, k: 5, s: S.gold }); j.tube(seg([-1.32, -0.16, s * 0.785], [1.82, -0.16, s * 0.785]), { r: 0.011, n: 12, k: 5, s: S.gold }); }
  j.in(M().t(0.02, -1.05, 0.79), () => { j.tube(arc(0.33, 0, TAU), { closed: true, r: 0.026, flat: 0.7, n: 48, k: 7, s: S.gold }); j.tube(arc(0.24, 0, TAU), { closed: true, r: 0.012, n: 44, k: 5, s: S.gold }); });
  j.in(M().t(0.02, -1.05, 0.8), () => { for (let i = 0; i < 12; i++) j.in(at(PI / 2 - i / 12 * TAU, 0.285), () => j.ball([0.022, 0.022, 0.018], { s: S.enamel, c: COL[TWELVE[i]], n: 5, k: 8 })); });
  // twelve small anvils stand in a half circle, one for every class
  for (let i = 0; i < 12; i++) { const a = lerp(PI * 0.94, PI * 0.06, i / 11), x = cos(a) * 8.6, z = -sin(a) * 6.2 - 1.2; j.in(M().t(x, 0, z).ry(-a + PI / 2), () => { j.in(M().t(0, -2.34, 0), () => j.lathe([[0.72, 0], [0.7, 0.2], [0.55, 0.3], [0.5, 1.1], [0.62, 1.22], [0.62, 1.3], [0.01, 1.31]], { s: S.stone, v: 90, c: '#5a4c4c', n: 14 })); j.in(M().t(0, -0.46, -0.26), () => j.plate([[-0.5, 0], [0.62, 0], [0.62, -0.12], [0.26, -0.28], [0.24, -0.4], [0.42, -0.56], [-0.42, -0.56], [-0.24, -0.4], [-0.26, -0.26], [-0.5, -0.18]], { depth: 0.52, bevel: 0.02, s: S.steel, c: '#4a4f5c' })); j.tube(curve([[-0.48, -0.55, 0], [-0.8, -0.52, 0], [-1.05, -0.45, 0]]), { r: (t) => 0.12 * (1 - t) ** 0.7 + 0.005, n: 9, k: 9, s: S.steel, c: '#4a4f5c', cap: 0 }); j.in(M().t(0, -1.42, 0.52), () => j.tube(arc(0.17, 0, TAU), { closed: true, r: 0.022, n: 22, k: 5, s: S.gold })); }); hot.in(M().t(x, 0, z).ry(-a + PI / 2).t(0, -1.42, 0.53), () => { hot.ball([0.12, 0.12, 0.05], { s: S.lamp, c: COL[TWELVE[i]], g: 0.5, n: 5, k: 12 }); hot.flare([0, 0, 0.06], 0.55, { c: COL[TWELVE[i]], g: 0.4 }); }); }
  // pillars that go up into the dark
  for (let i = 0; i < 5; i++) { const x = lerp(-13, 13, i / 4), z = -10.5 + abs(i - 2) * 1.3; j.in(M().t(x, -2.34, z), () => { j.lathe([[1.3, 0], [1.25, 0.5], [0.95, 0.7], [0.82, 1.2], [0.8, 12]], { s: S.basalt, g: 0.0, n: 12, crease: 0.9 }); j.in(M().t(0, 3.4, 0).rx(PI / 2), () => j.tube(arc(0.86, 0, TAU), { closed: true, r: 0.05, n: 30, k: 6, s: S.gold, c: '#a87a34' })); }); }
  // the hearth: a bowl of stone under a ring, full of coal
  j.in(M().t(HEARTH.x, -2.34, HEARTH.z), () => { j.lathe([[2.1, 0], [2.0, 0.5], [1.75, 0.8], [1.75, 1.5], [2.15, 1.75], [2.2, 2.1], [1.95, 2.2], [1.7, 2.0], [1.55, 1.75], [0.01, 1.6]], { s: S.stone, v: 40, c: '#6a5450', n: 26 }); for (const y of [1.62, 2.15]) j.in(M().t(0, y, 0).rx(PI / 2), () => j.tube(arc(y > 2 ? 2.16 : 1.98, 0, TAU), { closed: true, r: 0.035, n: 60, k: 6, s: S.gold })); j.in(M().t(0, 3.2, -1.5), () => { j.tube(arc(2.5, 0, TAU), { closed: true, r: 0.34, flat: 1.1, sec: 'box', n: 54, k: 8, s: S.stone, v: 120, c: '#7a665c' }); j.tube(arc(2.16, 0, TAU, 0.3), { closed: true, r: 0.045, n: 70, k: 6, s: S.gold }); }); });
  hot.in(M().t(HEARTH.x, -0.72, HEARTH.z), () => { for (let i = 0; i < 58; i++) { const a = i * 2.39996, r = 1.62 * Math.sqrt((i + 0.5) / 58); hot.in(M().t(cos(a) * r, 0.12 + 0.2 * (1 - r / 1.6) + hot.rnd(-0.05, 0.05), sin(a) * r).rx(hot.rnd(0, 6)).ry(hot.rnd(0, 6)), () => hot.boulder(hot.rnd(0.17, 0.28), { s: S.coal, lod: 1, cuts: 6 })); } hot.in(M().rx(-PI / 2).t(0, 0, 0.0), () => hot.ball([1.6, 1.6, 0.12], { s: S.ember, g: 0.8, n: 5, k: 20 })); });
  // the trough
  const w = 1.75, d = 1.05, T = M().t(TROUGH.x, -2.34, TROUGH.z).ry(-0.35); j.in(T, () => { const wall = (x, z, a, b) => j.in(M().t(x, 0.72, z), () => j.plate([[-a, -0.72], [a, -0.72], [a, 0.72], [-a, 0.72]], { depth: b, bevel: 0.03, s: S.wood, c: '#5b3f2e' })); wall(0, d - 0.09, w, 0.18); wall(0, -d - 0.09, w, 0.18); for (const s of [-1, 1]) j.in(M().t(s * w, 0, 0).ry(PI / 2), () => wall(0, -0.09, d + 0.09, 0.18)); for (const y of [0.3, 1.18]) for (const s of [-1, 1]) j.tube(seg([-w - 0.12, y, s * (d + 0.13)], [w + 0.12, y, s * (d + 0.13)]), { r: 0.05, flat: 0.4, n: 8, k: 6, s: S.steel, c: '#4d5260' }); j.in(M().t(0, 1.2, 0).rx(-PI / 2), () => j.grid(26, 16, (u, v) => [lerp(-w + 0.08, w - 0.08, u), lerp(-d + 0.06, d - 0.06, v), 0], { s: S.water, c: '#2f8fa8', flip: true })); });
}
function hammer(j) { // head at the origin, face down, handle going off along +x
  j.in(M().t(0, 0.42, 0), () => { j.in(M().t(0, -0.42, 0), () => j.lathe([[0.01, 0], [0.24, 0], [0.275, 0.03], [0.275, 0.16], [0.235, 0.22], [0.2, 0.3], [0.2, 0.54], [0.23, 0.62], [0.24, 0.72], [0.19, 0.8], [0.09, 0.86], [0.01, 0.87]], { s: S.steel, c: '#8a93a4', n: 24 })); for (const y of [-0.13, 0.13]) j.in(M().t(0, y, 0).rx(PI / 2), () => j.tube(arc(0.208, 0, TAU), { closed: true, r: 0.02, n: 30, k: 6, s: S.gold })); j.ball([0.215, 0.1, 0.215], { s: S.gold, e: 1, n: 6, k: 18 });
    j.tube(curve([[-0.24, 0, 0], [0.6, 0.012, 0], [1.7, -0.02, 0], [2.9, 0.03, 0]]), { r: (t) => 0.062 + 0.022 * sin(t * PI * 1.6) + 0.02 * smooth(0.8, 1, t), flat: 1.25, n: 30, k: 12, s: S.wood, c: '#8a5a36' }); for (let i = 0; i < 9; i++) j.in(M().t(2.0 + i * 0.055, 0.0, 0).ry(PI / 2).rz(0.2), () => j.tube(arc(0.092, 0, TAU), { closed: true, r: 0.026, n: 16, k: 6, s: S.skin, c: '#6a3324' })); j.in(M().t(2.92, 0.03, 0), () => j.ball([0.1, 0.12, 0.1], { s: S.gold, n: 7, k: 12 })); });
}
function tongs(j) { // grips the bottom of a ring that stands in the XY plane; the arms leave downwards
  for (const s of [-1, 1]) { j.tube(curve([[0, -0.82, s * 0.17], [0.0, -1.02, s * 0.24], [0.02, -1.26, s * 0.12], [0.06, -1.5, 0], [0.12, -2.1, -s * 0.12], [0.2, -4.2, -s * 0.2]]), { r: (t) => 0.05 + 0.01 * t, flat: 1.4, n: 34, k: 8, s: S.steel, c: '#59606e' }); } j.in(M().t(0.06, -1.5, 0), () => j.ball([0.09, 0.09, 0.12], { s: S.gold, n: 7, k: 12 }));
}
/** one broken piece of a ring: an arc with torn ends and a bright break */
function shard(j, a0, a1, c, row) { const n = 3; j.band({ a0, a1, R: 0.88, w: 0.15, t: 0.1, s: S.gold, c: mix('#c9a566', c, 0.22), e: row, tip: 0.0, n: 40 }); for (const [a, s] of [[a0, -1], [a1, 1]]) for (let i = 0; i < n; i++) j.in(at(a, 0.88 + j.rnd(-0.06, 0.06), lerp(-0.1, 0.1, i / (n - 1))).rz(s * -PI / 2), () => j.shard(j.rnd(0.08, 0.17), 0.05, { s: S.gold, c: mix('#c9a566', c, 0.22), sides: 4 })); j.tube(arc(0.985, a0 + 0.04, a1 - 0.04, 0.09), { r: 0.012, n: 24, k: 5, s: S.lamp, c, g: 0.4 }); }

// ---------- the show ----------
const CSS = `.fscene{position:absolute;inset:0;pointer-events:none;color:var(--iv,#f8f1e2);text-align:center;z-index:60;font-size:1.6rem}.fscene>*{position:absolute;left:0;right:0;transition:opacity .4s,transform .7s cubic-bezier(.2,.8,.2,1);opacity:0;text-shadow:0 .1rem .5rem rgba(10,6,14,.95),0 0 1.6rem rgba(10,6,14,.8)}.fscene>.on{opacity:1}.fs-top{top:6vh;font-family:var(--disp,Georgia,serif);font-size:3rem;transform:translateY(-1rem)}.fs-top.on{transform:none}.fs-top small{display:block;font-family:inherit;font-size:1.6rem;color:var(--gold,#e8d6ae);margin-top:.3rem}.fs-say{bottom:11vh;font-size:1.9rem;display:flex;justify-content:center;align-items:center}.fs-say kbd{font-size:1.45rem;height:2.5rem;padding:0 1rem;margin-right:.9rem;border-radius:.7rem;text-shadow:none}.fs-word{top:21vh;font-family:var(--disp,Georgia,serif);font-size:3.6rem;transform:scale(.8)}.fs-word.on{transform:none;transition-duration:.08s,.25s}.fs-name{bottom:12vh}.fs-name h1{font-family:var(--disp,Georgia,serif);font-weight:400;font-size:min(7rem,14vw);line-height:1;margin:0}.fs-name p{margin:.7rem auto 0;max-width:62rem;padding:0 2rem;font-size:1.9rem;color:var(--gold,#e8d6ae)}.fs-skip{left:auto!important;right:3vw!important;top:3vh;width:auto;pointer-events:auto;background:rgba(20,14,28,.6);border:.1rem solid rgba(232,214,174,.4);border-radius:2rem;color:inherit;font:inherit;font-size:1.4rem;padding:.7rem 1.6rem;cursor:pointer}.fs-skip:hover,.fs-skip:focus-visible{border-color:var(--gold,#e8d6ae);outline:none}`;
class Show {
  constructor(g, o, done) {
    this.g = g; this.o = o; this.done = done; this.t = 0; this.last = 0; this.press = 0; this.hold = false; this.skip = 0; this.blows = []; this.shake = 0; this.white = 0; this.flash = 0; this.bellows = 0.35; this.calm = !!g.settings?.v?.reducedMotion; this.auto = o.auto || g.query?.get?.('auto') === '1'; this.waits = null; this.tweens = new Set(); this.low = g.quality?.name === 'low'; this.build(); this.enter(); this.play = this.o.mode === 'temper' ? this.temper() : this.forge(); this.next();
  }
  // ---- setting up ----
  build() {
    const g = this.g, o = this.o, r = g.renderer, sc = (this.scene = new THREE.Scene()), q = this.low ? 0.6 : 1; sc.background = new THREE.Color('#171017'); sc.fog = new THREE.Fog('#171017', 9, 27); this.film = new Film(r, this.low); this.cam = new THREE.PerspectiveCamera(34, 1, 0.1, 60); this.look = V(0, 0, 0); this.eye = V(0, 0, 0); this.toEye = V(0, 0, 0); this.toLook = V(0, 0, 0); this.c = new THREE.Color(g.data?.classes?.[o.cls]?.color || COL[o.cls] || '#ffd27a'); const hex = '#' + this.c.getHexString();
    this.cold = smithMaterials(r, 0.4); this.warm = smithMaterials(r, 0.25); this.mats = smithMaterials(r, 0.5); this.sets = [this.cold, this.warm, this.mats]; this.time = this.cold.u.uT; this.warm.u.uT.value = 0; this.junk = [this.cold, this.warm, this.mats, this.film]; for (const m of [this.cold, this.warm, this.mats]) m.u.uStill.value = this.calm ? 0.15 : 1;
    const put = (fn, m, parent = sc, cast = true) => { const j = new Jewel({ stage: 3, detail: q, seed: 11 }); fn(j); const e = j.finish(), G = new THREE.Group(); for (const [a, b] of [[e.solid, m.solid], [e.veil, m.veil]]) if (a) { const k = new THREE.Mesh(a, b); k.castShadow = cast && b === m.solid; k.receiveShadow = b === m.solid; G.add(k); this.junk.push(a); } parent.add(G); return G; }; this.put = put;
    const hot = new Jewel({ stage: 3, detail: q, seed: 5 }); this.room = put((j) => hall(j, hot), this.cold); { const e = hot.finish(); for (const [a, b] of [[e.solid, this.warm.solid], [e.veil, this.warm.veil]]) if (a) { sc.add(new THREE.Mesh(a, b)); this.junk.push(a); } }
    const N3 = this.cold.u.uN.value, sheet = (mode, w, h, seed) => { const m = airy(mode, this.time, N3, seed), k = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); k.renderOrder = mode === 1 ? -1 : 3; this.junk.push(m, k.geometry); return k; };
    this.fire = new THREE.Group(); this.fire.position.set(HEARTH.x, -0.72, HEARTH.z); sc.add(this.fire); this.flames = (this.low ? [0, 1] : [0, 1, 2]).map((i) => { const k = sheet(0, [3.3, 2.9, 2.3][i], [2.9, 2.5, 1.9][i], i * 3.7 + 0.4); k.position.set(0, [1.4, 1.17, 0.84][i], [-0.7, 0, 0.75][i]); this.fire.add(k); return k; }); this.halo = put((j) => j.flare([0, 0.5, -0.5], 3.6, { c: '#ff7a2a', g: 0.3 }), this.warm, this.fire, false);
    this.shaft = sheet(2, 7.5, 11, 0); this.shaft.position.set(0, 2.9, -0.4); this.shaft.material.uniforms.uK.value = 0.2; sc.add(this.shaft);
    this.hammer = new THREE.Group(); this.swing = new THREE.Group(); this.hammer.add(this.swing); { const h = put(hammer, this.cold, this.swing); h.position.x = -2.9; } sc.add(this.hammer); this.hammer.visible = false;
    this.ring = new THREE.Group(); sc.add(this.ring); this.grip = put(tongs, this.cold, this.ring); this.grip.visible = false; this.models = [];
    this.sparks = new Bits(this.low ? 220 : 460, this.time, false, this.cold.u.uN.value); this.steam = new Bits(this.low ? 32 : 76, this.time, true, this.cold.u.uN.value); sc.add(this.sparks.mesh, this.steam.mesh); this.junk.push(this.sparks, this.steam); this.steam.m.uniforms.uC.value.set('#d8c8c4').lerp(this.c, 0.22);
    this.dm = dial(); this.dial = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 6.4), this.dm); this.dial.renderOrder = 9; this.dial.visible = false; sc.add(this.dial); this.junk.push(this.dm, this.dial.geometry);
    this.rays = sheet(1, 11, 11, this.calm ? 0.01 : 0.06); this.rays.material.uniforms.uC.value.copy(this.c).lerp(new THREE.Color('#fff2d0'), 0.3); this.rays.visible = false; sc.add(this.rays);
    // lights: the coals, a lamp high above, a cold rim from the door, and the flash of a blow
    this.coal = new THREE.PointLight('#ff7a30', 60, 26, 1.6); this.coal.position.set(HEARTH.x + 0.6, 1.5, HEARTH.z + 0.9); this.key = new THREE.SpotLight('#ffe0b4', 190, 26, 0.5, 0.75, 1.6); this.key.position.set(-2.6, 8.4, 5.2); this.key.target.position.set(0, 0, 0); this.key.castShadow = !this.low; this.key.shadow.mapSize.set(1024, 1024); this.key.shadow.bias = -0.0006; this.key.shadow.normalBias = 0.02; this.key.shadow.radius = 5; this.key.shadow.camera.near = 3; this.key.shadow.camera.far = 18;
    this.rim = new THREE.DirectionalLight('#7f9cf0', 0.8); this.rim.position.set(9, 3.6, -3.5); this.blow = new THREE.PointLight('#ffb060', 0, 9, 1.6); this.glow = new THREE.PointLight('#ff8a3a', 0, 7, 1.7); this.sky = new THREE.HemisphereLight('#8a86b8', '#a8542a', 0.85); this.side = new THREE.DirectionalLight('#ffb27a', 0.7); this.side.position.set(-7, 3, 2.5); sc.add(this.coal, this.key, this.key.target, this.rim, this.blow, this.glow, this.sky, this.side); this.junk.push(this.key.shadow);
  }
  /** puts a ring model on the holder; its substances glow with the fire here */
  model(rec, opts = {}) { const m = buildRing(rec, { renderer: this.g.renderer, detail: this.low ? 0.7 : 1, cull: false, ...opts }); m.scale.setScalar(K); m.traverse((k) => { if (!k.isMesh) return; k.material = k.material.isShaderMaterial ? this.mats.veil : this.mats.solid; k.onBeforeRender = () => {}; k.castShadow = !k.material.isShaderMaterial; k.receiveShadow = !k.material.isShaderMaterial; }); m.visible = false; this.ring.add(m); this.models.push(m); return m; }
  show(m) { for (const k of this.models) k.visible = k === m; }
  enter() {
    const g = this.g, U = g.ui; this.was = { post: g.post, paused: g.paused, enabled: g.input?.enabled }; if (U?.setOpen) { U.setOpen('down'); } else if (g.input) g.input.enabled = false; g.input?.unlock?.(); U?.cinematic?.(true); g.paused = true; const me = this, old = g.post; this.post = { __proto__: old || {}, size(w, h) { old?.size?.(w, h); }, render() { me.frame(); } }; g.post = this.post;
    const root = document.getElementById('ui') || document.body, E = (c, tag = 'div') => { const n = document.createElement(tag); n.className = c; return n; }; this.box = E('fscene'); this.css = document.createElement('style'); this.css.textContent = CSS; this.top = E('fs-top'); this.say = E('fs-say'); this.say.setAttribute('aria-live', 'polite'); this.word = E('fs-word'); this.nameBox = E('fs-name'); this.out = E('fs-skip', 'button'); this.out.type = 'button'; this.out.tabIndex = -1; this.out.textContent = 'Leave'; this.out.classList.add('on'); this.box.append(this.css, this.top, this.word, this.say, this.nameBox, this.out); root.append(this.box);
    const stop = (e) => { e.stopImmediatePropagation(); if (e.cancelable && e.type !== 'keyup') e.preventDefault(); }, GO = /^(Space|Enter|NumpadEnter|KeyE|KeyF|KeyQ)$/; this.on = { keydown: (e) => { if (/^F\d+$/.test(e.code)) return; stop(e); if (e.repeat) return; if (e.code === 'Escape') this.leave(); else if (GO.test(e.code)) this.down(); }, keyup: (e) => { stop(e); if (GO.test(e.code)) this.hold = false; }, pointerdown: (e) => { stop(e); if (e.target === this.out) this.leave(); else this.down(); }, pointerup: (e) => { stop(e); this.hold = false; }, mousedown: stop, mouseup: stop, click: stop, wheel: (e) => e.stopImmediatePropagation(), blur: () => { this.hold = false; } }; for (const [k, f] of Object.entries(this.on)) addEventListener(k, f, { capture: true, passive: k === 'wheel' });
  }
  down() { this.press = 1; this.hold = true; } leave() { if (this.turn) this.press = 1; else this.skip = 1; }
  pads() { const p = navigator.getGamepads?.()[0]; if (!p) return; const a = [0, 2, 3, 5, 7].some((i) => p.buttons[i]?.pressed), b = p.buttons[1]?.pressed || p.buttons[9]?.pressed; if (a && !this.pa) this.down(); if (!a && this.pa) this.hold = false; if (b && !this.pb) this.leave(); this.pa = a; this.pb = b; }
  get dev() { const d = this.g.ui?.keys?.dev; return d || (this.g.input?.touch ? 'touch' : 'keys'); }
  cap(verb = '') { return this.dev === 'touch' ? '' : `<kbd>${this.dev === 'pad' ? 'A' : verb === 'hold' ? 'Hold Space' : 'Space'}</kbd>`; }
  tell(html) { this.say.innerHTML = html || ''; this.say.classList.toggle('on', !!html); }
  head(a, b) { this.top.innerHTML = `${a}<small>${b || ''}</small>`; this.top.classList.toggle('on', !!a); }
  sound(n, o) { try { this.g.audio?.play?.(n, o); } catch (e) { /* silent */ } }

  // ---- the clock. play() yields: a number = wait that long, a function = wait until it says true ----
  next() { const r = this.play.next(); if (r.done) { this.end(); return; } this.waits = typeof r.value === 'number' ? this.t + r.value : r.value; }
  over(sec, fn, e = ease) { const w = { a: this.t, sec: this.fast ? 0.05 : sec, fn, e }; this.tweens.add(w); return () => !this.tweens.has(w); }
  frame() {
    const now = performance.now(), dt = min(0.05, this.last ? (now - this.last) / 1000 : 0.016); this.last = now; if (!this.dead) this.update(this.g.dt && this.o.slave ? this.g.dt : dt); if (!this.dead) this.paint();
  }
  update(dt) {
    this.pads(); this.t += dt; for (const m of this.sets) m.u.uT.value = this.t; for (const w of this.tweens) { const k = clamp((this.t - w.a) / w.sec); w.fn(w.e(k), k); if (k >= 1) this.tweens.delete(w); }
    for (let i = 0; i < 8 && !this.dead; i++) { const w = this.waits; if (typeof w === 'number' ? this.t < w && !this.fast : !w(dt)) break; this.next(); if (typeof this.waits !== 'number') break; } if (this.dead) return; this.press = 0;
    // fire
    const f = 0.86 + 0.14 * sin(this.t * 9) * sin(this.t * 5.3 + 1), b = this.bellows; this.coal.intensity = (26 + 110 * b) * f; this.fire.rotation.y = Math.atan2(this.eye.x - HEARTH.x, this.eye.z - HEARTH.z); this.flames.forEach((k, i) => { k.material.uniforms.uK.value = (0.3 + 0.78 * b) * (0.94 + 0.06 * sin(this.t * 7 + i * 2)); }); this.shaft.rotation.y = Math.atan2(this.eye.x, this.eye.z); this.warm.u.uPower.value = 0.55 + 0.75 * b * f; if (Math.random() < dt * (3 + 26 * b)) this.sparks.add(V(HEARTH.x + rnd(-1.1, 1.1), -0.4, HEARTH.z + rnd(-0.9, 0.9)), V(rnd(-0.3, 0.3), rnd(0.8, 1.8) * (0.6 + b), rnd(-0.2, 0.3)), rnd(1.6, 3.2), rnd(0.012, 0.024), -0.25);
    this.flash = max(0, this.flash - dt * 5.5); this.white = max(0, this.white - dt * 3.2); this.shake = max(0, this.shake - dt * 3.4); this.blow.intensity = this.flash * 90; const h = this.mats.u.uHeat.value; this.glow.intensity = h * h * 26 * f; this.glow.position.copy(this.ring.position).y += 0.5; this.dm.uniforms.pop.value = min(1, this.dm.uniforms.pop.value + dt * 2.4); if (this.rays.visible) { this.rays.position.copy(this.ring.position).addScaledVector(this.cam.getWorldDirection(this.tmp ||= V(0, 0, 0)), 0.42); this.rays.quaternion.copy(this.cam.quaternion); }
    const k = this.cut ? 1 : 1 - exp(-dt * (this.follow || 3.2)); this.cut = false; this.eye.lerp(this.toEye, k); this.look.lerp(this.toLook, k);
  }
  view(ex, ey, ez, lx, ly, lz, follow = 3.2, cut = false) { this.toEye.set(ex, ey, ez); this.toLook.set(lx, ly, lz); this.follow = follow; if (cut) { this.cut = true; this.eye.copy(this.toEye); this.look.copy(this.toLook); } }
  paint() {
    const r = this.g.renderer, w = r.domElement.width, h = r.domElement.height, A = w / h, C = this.cam; this.film.size(w, h); C.aspect = A; C.fov = A < 1 ? min(66, 34 / A ** 0.8) : 34; C.updateProjectionMatrix(); C.position.copy(this.eye); if (!this.calm) { C.position.x += sin(this.t * 0.7) * 0.035; C.position.y += sin(this.t * 0.9 + 1) * 0.025; } C.lookAt(this.look); const s = this.calm ? 0 : this.shake * this.shake * 0.12 * (this.g.settings?.v?.shake ?? 1); if (s) { C.position.x += sin(this.t * 71) * s; C.position.y += sin(this.t * 83) * s; } C.updateMatrixWorld();
    const E = this.film.end.uniforms; E.time.value = this.t; E.white.value = this.white * (this.calm ? 0.25 : 1); this.film.draw(this.scene, C);
  }

  // ---- pieces of the play ----
  *fade(on, sec = 0.6) { const E = this.film.end.uniforms.fade, a = E.value; yield this.over(sec, (k) => { E.value = lerp(a, on ? 1 : 0, k); }); }
  burst(p, n, power = 1) { for (let i = 0; i < n * (this.low ? 0.5 : 1); i++) { const a = rnd(0, TAU), u = rnd(0.15, 1), s = rnd(2, 7.5) * power; this.sparks.add(p, V(cos(a) * s, u * s * 0.75 + 0.6, sin(a) * s * 0.8 + 0.6), rnd(0.35, 1.15), rnd(0.009, 0.021)); } }
  /** three blows. each(i, quality) runs in the moment the hammer lands */
  *strikes(each) {
    const D = this.dm.uniforms, H = this.hammer, spots = [[-0.4, 0.42], [0.42, 0.42], [0, -0.55]]; H.visible = true; H.rotation.y = -0.62; this.dial.visible = true; this.dial.rotation.set(-PI / 2, 0, 0); this.dial.position.copy(ANVIL).y += 0.16; this.dial.scale.setScalar(K); D.mode.value = 1; D.col.value.copy(this.c); this.swing.rotation.z = -0.9;
    this.tell(`${this.cap()}${this.dev === 'touch' ? 'Tap' : 'Strike'} when the circle meets the ring`);
    for (let i = 0; i < 3; i++) {
      const lead = [1.35, 1.12, 0.95][i], t0 = this.t, [x, z] = spots[i], tip = V(ANVIL.x + x * K, ANVIL.y + 0.1, ANVIL.z + z * K), q = V(2.9, 0, 0).applyAxisAngle(V(0, 1, 0), H.rotation.y).add(tip); let q0 = 0; H.userData.at ||= q.clone(); const from = H.userData.at.clone(); this.press = 0; this.fast && (q0 = 0.6);
      yield () => {
        const s = this.t - t0, left = lead - s; D.r.value = 1.2 + max(-0.25, left) * 1.55; D.a.value = min(1, s * 5); H.position.lerpVectors(from, q, ease(clamp(s / 0.4))); this.swing.rotation.z = lerp(-0.5, -1.06, out(clamp(s / (lead * 0.85)))) + (left < 0.12 ? -0.05 : 0); if (this.fast) return true;
        if (this.auto && left <= 0.012) { q0 = 1; return true; } if (this.press && s > lead * 0.42) { const d = abs(left), w = this.calm ? 1.6 : 1; q0 = d < 0.075 * w ? 1 : d < 0.17 * w ? 0.7 : 0.35; return true; } if (left < -0.34) { q0 = 0.3; return true; } return false;
      }; const z0 = this.swing.rotation.z; H.position.copy(q); if (!this.fast) yield this.over(0.065, (k) => { this.swing.rotation.z = lerp(z0, 0, k); }, (k) => k * k);
      this.swing.rotation.z = 0; H.userData.at = q; this.blows.push(q0); const good = q0 >= 1, fine = q0 >= 0.7; D.pop.value = 0; D.popC.value.set(good ? '#ffd76a' : fine ? '#ffb98a' : '#8a93a8'); this.flash = good ? 1 : fine ? 0.7 : 0.4; this.white = good ? 0.2 : fine ? 0.1 : 0.04; this.shake = good ? 1 : 0.7; this.blow.position.copy(tip).y += 0.5; this.burst(tip, good ? 130 : fine ? 80 : 30, good ? 1.15 : 0.9); this.sound(fine ? 'forge_hit' : 'forge_dull', { rate: 1 + i * 0.06 }); if (good) this.sound('perfect_dodge', { gain: 0.35, rate: 0.9 + i * 0.12 }); this.g.input?.rumble?.(good ? 0.9 : 0.5, 0.16);
      this.word.textContent = good ? ['True', 'True again', 'Perfect'][i] : fine ? 'Good' : left0(q0); this.word.classList.add('on'); each(i, q0); this.over(0.4, (k) => { this.swing.rotation.z = -0.62 * out(k); }, (k) => k); if (!this.fast) yield 0.42; this.word.classList.remove('on'); if (!this.fast) yield i < 2 ? 0.16 : 0.3;
    }
    this.tell(''); const a = this.swing.rotation.z; this.over(0.3, (k) => { D.a.value = 1 - k; }); this.over(0.6, (k) => { this.swing.rotation.z = lerp(a, -1.7, k); H.position.y = lerp(ANVIL.y, 2.6, k); }); yield 0.3; this.dial.visible = false;
  }
  *carry(to, sec, lift = 1.1, rot) { const a = this.ring.position.clone(), r0 = this.ring.rotation.clone(); yield this.over(sec, (k) => { this.ring.position.lerpVectors(a, to, k); this.ring.position.y += sin(k * PI) * lift; if (rot) this.ring.rotation.set(lerp(r0.x, rot[0], k), lerp(r0.y, rot[1], k), lerp(r0.z, rot[2], k)); }); }
  *quench(sec = 1.5) {
    const T = TROUGH, M1 = this.mats.u, heat = M1.uHeat.value, crust = M1.uCrust.value; this.view(T.x - 1.9, 3.9, T.z + 5.6, T.x - 0.05, -0.75, T.z, 3.4); this.key.target.position.set(T.x, -1, T.z); this.glow.color.set('#ffb070'); yield* this.carry(V(T.x, T.y + 1.5, T.z), 0.75, 0.9, [-0.35, 0.5, 0]); if (!this.fast) yield 0.12; this.sound('steam', { gain: 1 }); this.sound('sizzle', { gain: 1 });
    this.over(0.26, (k) => { this.ring.position.y = lerp(T.y + 1.5, T.y - 0.15, k); }, (k) => k * k); this.g.input?.rumble?.(0.4, 0.5); const n = this.low ? 22 : 52; for (let i = 0; i < n; i++) this.steam.add(V(T.x + rnd(-0.8, 0.8), -1.05, T.z + rnd(-0.5, 0.6)), V(rnd(-0.9, 0.9), rnd(1.2, 3.6), rnd(-0.4, 0.9)), rnd(1.4, 3), rnd(0.5, 1.05), 0, 0.2 + rnd(0, sec * 0.7)); this.over(sec * 0.8, (k) => { M1.uHeat.value = heat * (1 - k); M1.uCrust.value = crust * (1 - k); }, out); yield sec * 0.62;
  }
  /** the finished ring comes out of the steam, turns, and says its name */
  *rise(name, text, sec) {
    const U1 = this.mats.u; this.models.forEach((m) => (m.rotation.x = 0)); this.grip.visible = false; this.hammer.visible = false; this.sound('ring_forge'); this.ring.rotation.set(0, -2.4, 0); this.ring.position.copy(RISE).y -= 1.9; this.view(RISE.x + 0.1, RISE.y + 0.55, RISE.z + 6.1, RISE.x, RISE.y + 0.02, RISE.z, 5, true); this.rays.visible = true; this.rays.scale.setScalar(0.01); this.mats.solid.envMapIntensity = 0.95; this.key.target.position.copy(RISE); this.bellows = 0.5; this.white = 0.4; for (let i = 0; i < (this.low ? 10 : 22); i++) this.steam.add(V(RISE.x + rnd(-2.2, 2.2), RISE.y - 2.1 + rnd(-0.3, 0.4), RISE.z + rnd(-1.4, 0.5)), V(rnd(-0.7, 0.7), rnd(0.3, 1.2), 0), rnd(1.6, 3.2), rnd(0.7, 1.4), 0, rnd(0, 0.3));
    this.over(1.5, (k) => { this.ring.position.y = lerp(RISE.y - 1.9, RISE.y, k); this.rays.scale.setScalar(0.05 + 0.95 * k); U1.uShine.value = k; }, out); const t0 = this.t, y0 = -2.4; this.turn = () => { const s = this.t - t0; this.ring.rotation.y = y0 + (this.calm ? 2.1 : 2.1 * out(clamp(s / 1.9)) + 0.0) + (this.calm ? 0 : sin(max(0, s - 1.6) * 0.75) * 0.55); this.ring.rotation.x = 0.1 + 0.05 * sin(s * 0.9); }; for (let i = 0; i < 40; i++) { const a = rnd(0, TAU); this.sparks.add(V(RISE.x + cos(a) * 0.9, RISE.y - 0.9 + rnd(-0.3, 0.3), RISE.z + sin(a) * 0.5), V(cos(a) * 0.6, rnd(0.6, 1.7), sin(a) * 0.4), rnd(1.4, 3), rnd(0.012, 0.022), -0.3, rnd(0, 0.9)); }
    this.nameBox.innerHTML = `<h1>${name}</h1><p>${text || ''}</p>`; yield 0.75; this.nameBox.classList.add('on'); this.out.classList.remove('on'); this.press = 0; const t1 = this.t; this.fast = false; yield () => { return (this.press && this.t - t1 > 0.5) || this.t - t1 > sec || (this.auto && this.t - t1 > (this.o.linger ?? 2.4)); };
  }

  // ---- the Ring Forge ----
  *forge() {
    const o = this.o, U1 = this.mats.u, H = HEARTH, rec = o.record, hex = '#' + this.c.getHexString(), N = clamp(o.pieces || 3, 2, 6), D = this.dm.uniforms; this.head('The Ring Forge', o.title || ''); this.view(H.x + 2.6, 2.1, H.z + 7.6, H.x + 0.2, 0.75, H.z, 1.6, true); this.toEye.set(H.x + 0.9, 1.75, H.z + 5.9); this.bellows = 0.12;
    const rough = this.model({ id: 'blank' }, { stage: 1 }), st = [1, 2, 3].map((s) => this.model(rec, { stage: s }));
    // the pieces, each in its place in the ring that they were
    const gap = 0.05, parts = []; let a = -PI / 2; const cuts = Array.from({ length: N }, (_, i) => 1 + 0.35 * sin(i * 2.3 + N)), sum = cuts.reduce((x, y) => x + y); cuts.forEach((c, i) => { const w = c / sum * TAU, a0 = a + gap, a1 = a + w - gap, mid = (a0 + a1) / 2; a += w; const G = this.put((j) => { j.r = Math.random; shard(j, a0, a1, hex, 6); }, this.mats, this.ring); G.scale.setScalar(K); G.userData = { x: cos(mid), y: sin(mid), p: rnd(0, 6), s: rnd(-1, 1) }; parts.push(G); });
    this.ring.position.set(H.x, H.y + 0.1, H.z + 0.5); const kin = (o.parents || []).slice(0, 2).map((id, i) => { const rr = this.g.data?.byId?.[id] || { id }, m = buildRing(rr, { renderer: this.g.renderer, stage: 3, cull: false }); m.traverse((k) => { if (k.isMesh) { k.material = k.material.isShaderMaterial ? this.warm.veil : this.kinMat().solid; k.onBeforeRender = () => {}; } }); m.scale.setScalar(0.44); m.userData.side = i ? 1 : -1; this.scene.add(m); this.junk.push({ dispose: () => m.userData.release() }); return m; });
    let spread = 1, heat = 0, v = 0, good = 0, hot = 0, stage = 0; const float = () => { for (const p of parts) { const q = p.userData, d = spread * (0.42 + 0.06 * sin(this.t * 1.3 + q.p)); p.position.set(q.x * d, q.y * d, sin(this.t + q.p) * 0.08 * spread); p.rotation.set(q.s * 0.7 * spread * sin(this.t * 0.6 + q.p), q.s * spread * cos(this.t * 0.5 + q.p) * 0.8, q.s * 0.35 * spread); } kin.forEach((m) => { const s = m.userData.side, k = clamp(this.t / 1.8); m.position.set(H.x + s * lerp(4, 2.15, ease(k)), H.y + 0.75 + 0.08 * sin(this.t * 1.1 + s), H.z + 0.5); m.rotation.set(0.15, -s * 0.55 + 0.12 * sin(this.t * 0.8), 0); }); };
    this.floating = float; yield* this.fade(true, 0.9); if (!this.skip) yield 1.25; this.head('', ''); yield 0.3; const t0 = this.t; this.dial.visible = true; this.dial.scale.setScalar(K * 1.0); D.mode.value = 0; this.tell(this.dev === 'touch' ? 'Hold to blow the bellows. Keep the heat in the gold' : `${this.cap('hold')}Blow the bellows. Keep the heat in the gold`); this.sound('forge_heat');
    yield (dt) => {
      float(); this.dial.position.copy(this.ring.position); this.dial.quaternion.copy(this.cam.quaternion); D.a.value = min(1, (this.t - t0) * 2); const on = this.auto ? v < 0.74 : this.hold; v = clamp(v + dt * (on ? 0.52 * (1.05 - v * 0.45) : -0.27)); if (v > 0.965) { hot++; v = 0.58; this.burst(this.ring.position, 40, 0.6); this.sound('sizzle'); this.shake = 0.5; this.word.textContent = 'Too hot'; this.word.classList.add('on'); this.over(0.9, () => {}, (k) => k); stage = this.t + 0.9; } if (stage && this.t > stage) { this.word.classList.remove('on'); stage = 0; }
      const inn = v > 0.62 && v < 0.86; if (inn) good += dt; heat = max(heat * 0.999, 0) + (v - heat) * min(1, dt * 2.2); D.v.value = v; D.band.value += ((inn ? 1 : 0) - D.band.value) * min(1, dt * 8); this.bellows += ((on ? 0.95 : 0.22) - this.bellows) * min(1, dt * (on ? 5 : 1.6)); U1.uHeat.value = heat * 0.95; spread = 1 - 0.55 * clamp(good / 1.7); if (this.skip) return true; return good > 1.7 || this.t - t0 > 22;
    }; this.word.classList.remove('on'); if (this.skip) { this.left = true; this.tell(''); yield* this.fade(false, 0.35); return; } this.tell(''); this.out.textContent = 'Skip'; this.heatScore = clamp(1 - hot * 0.25);
    this.over(0.3, (k) => { D.a.value = 1 - k; }); this.bellows = 1; const h0 = U1.uHeat.value; kin.forEach((m) => { m.userData.from = m.position.clone(); }); this.sound('charge_ring', { gain: 0.7 }); this.over(0.75, (k) => { U1.uHeat.value = lerp(h0, 1, k); spread = lerp(0.45, 0, k); float(); }, (k) => k * k); yield 0.72; yield () => !this.tweens.size || this.fast; this.dial.visible = false;
    // they are one ring now
    for (const p of parts) p.visible = false; this.floating = null; this.show(rough); this.white = 0.42; this.shake = 0.8; this.flash = 1; this.blow.position.copy(this.ring.position).z += 1; this.burst(this.ring.position, 90, 0.8); this.sound('forge_hit', { rate: 0.7 }); kin.forEach((m) => this.over(0.9, (k) => { m.position.y = m.userData.from.y + k * 2.5; m.scale.setScalar(0.44 * (1 - k) + 0.001); })); U1.uCrust.value = 0; yield 0.55;
    this.grip.visible = true; this.head('', ''); this.view(0.6, 3.5, 5.3, 0, 0.05, -0.05, 2.7); this.bellows = 0.3; yield* this.carry(ANVIL, 1.15, 1.2, [-PI / 2, 0, 0]); this.sound('ui_ok'); U1.uShine.value = 0; yield 0.1;
    yield* this.strikes((i) => { this.show(st[i]); U1.uHeat.value = [0.92, 0.82, 0.72][i]; U1.uCrust.value = [0.62, 0.42, 0.2][i]; }); yield* this.quench(1.6); this.show(st[2]); U1.uCrust.value = 0; U1.uHeat.value = 0; yield* this.rise(o.name || rec.name, o.line || rec.title || '', 14); yield* this.fade(false, 0.5);
  }
  kinMat() { if (!this.km) { this.km = smithMaterials(this.g.renderer, 0.55); this.sets.push(this.km); this.junk.push(this.km); } return this.km; }

  // ---- a village smith ----
  *temper() {
    const o = this.o, U1 = this.mats.u, rec = this.g.data?.byId?.[o.id] || { id: o.id, cls: o.cls }, n = o.from | 0, tr = o.trinkets || null, a = this.model(rec, { stage: o.stage, temper: n, trinkets: tr }), b = this.model(rec, { stage: o.stage, temper: n + 1, trinkets: tr }); this.show(a); this.head(o.name || rec.name, `Tempering, step ${n + 1} of 5`); this.ring.position.copy(ANVIL); this.ring.rotation.x = -PI / 2; this.grip.visible = true; U1.uShine.value = 1; this.bellows = 0.4; this.view(1.6, 3.0, 6.6, 0, 0.1, 0, 2.2, true); this.toEye.set(0.6, 3.5, 5.3); this.toLook.set(0, 0.05, -0.05);
    yield* this.fade(true, 0.45); this.sound('forge_heat'); this.over(1.0, (k) => { U1.uHeat.value = 0.86 * k; U1.uShine.value = 1 - k; U1.uCrust.value = 0.42 * smooth(0.5, 1, k); this.bellows = 0.4 + 0.5 * sin(k * PI); }); yield 0.95; if (this.skip) { this.left = true; yield* this.fade(false, 0.3); return; } this.out.textContent = 'Skip'; yield* this.strikes((i) => { if (i === 2) this.show(b); U1.uCrust.value = [0.3, 0.17, 0.0][i]; U1.uHeat.value = [0.8, 0.74, 0.7][i]; }); this.head('', ''); yield* this.quench(1.0);
    yield* this.rise(o.name || rec.name, ['', 'One gold nail. A little more life, attack and defence.', 'Two gold nails. The edge is engraved now.', 'Three gold nails and a stone. One attack can be cut anew.', 'Four gold nails. It hums when you put it down.', 'Five gold nails. The strongest a smith can make it. A second attack can be cut anew.'][n + 1], 7); yield* this.fade(false, 0.35);
  }

  end() {
    if (this.dead) return; this.dead = true; const g = this.g, b = this.blows, q = b.length ? b.reduce((x, y) => x + y, 0) / b.length : 0, res = { quality: this.o.mode === 'forge' ? 0.8 * q + 0.2 * (this.heatScore ?? 0.5) : q, blows: b, left: !!this.left };
    for (const [k, f] of Object.entries(this.on)) removeEventListener(k, f, { capture: true }); this.box.remove(); for (const m of this.models) m.userData.release(); for (const x of this.junk) x.dispose?.(); if (g.post === this.post) g.post = this.was.post; g.paused = this.was.paused; if (g.ui?.setOpen) g.ui.setOpen(null); else if (g.input) g.input.enabled = this.was.enabled ?? true; g.ui?.cinematic?.(false); this.done(res);
  }
}
const left0 = () => 'It holds';
// Skip after the first blow has begun: the rest happens at once, nothing is lost.
const watch = (s) => { const u = s.update.bind(s); s.update = (dt) => { if (s.skip && s.out.textContent === 'Skip' && !s.fast) { s.fast = true; s.skip = 0; } if (!s.dead) { s.floating?.(); s.turn?.(); } u(dt); }; return s; };

let now = null;
/** The scene that is running, or null. Test robots may call now().update(dt). */
export const running = () => now;
export function forgeScene(g, o = {}) { if (now) return Promise.resolve(null); return new Promise((res) => { try { now = watch(new Show(g, o, (r) => { now = null; res(r); })); } catch (e) { now = null; console.error('forge scene: ' + (e?.stack || e)); g.paused = false; res({ quality: 0.6, blows: [], left: false }); } }); }
