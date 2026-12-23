// A real wave: a body of water with a back, a crest that curls over, a hollow face and foam. It rises as a swell, breaks and falls into foam.
//   surf.add(o, x, y, z, r0, r1, height, life, {yaw, arc, ease, delay, inward})   o: a = water, b = foam, glow (0 .. 1, light through the crest), st: 0 water, 1 thick (poison, mud)
// The wave runs from radius r0 to r1 round x z over the ground. inward: it breaks towards the middle (then r0 > r1).
import * as THREE from 'three';
import { Pool, material } from './gpu.js';

// the cut through the wave, from the foot of the back over the crest to the tip and down the hollow face: forward, up. First as a swell, then broken
const SWELL = [[-1.5, 0], [-1.15, 0.08], [-0.85, 0.24], [-0.6, 0.45], [-0.36, 0.65], [-0.15, 0.78], [0.03, 0.83], [0.18, 0.8], [0.27, 0.74], [0.31, 0.68], [0.33, 0.62], [0.36, 0.54], [0.4, 0.45], [0.44, 0.35], [0.48, 0.25], [0.53, 0.15], [0.58, 0.06], [0.62, -0.04]];
const CURL = [[-1.5, 0], [-1.1, 0.1], [-0.75, 0.3], [-0.45, 0.58], [-0.2, 0.83], [0.05, 0.97], [0.3, 1.0], [0.52, 0.93], [0.68, 0.78], [0.74, 0.62], [0.63, 0.70], [0.46, 0.76], [0.26, 0.71], [0.12, 0.55], [0.07, 0.36], [0.14, 0.17], [0.32, 0.04], [0.5, -0.05]];
const norms = (P) => P.map((_, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], x = -(b[1] - a[1]), y = b[0] - a[0], l = Math.hypot(x, y) || 1; return [x / l, y / l]; });
function sheet(nu) { const nv = SWELL.length, A = norms(SWELL), B = norms(CURL), p = [], s = [], c = [], n = [], ix = []; for (let j = 0; j < nv; j++) for (let i = 0; i <= nu; i++) { p.push(i / nu, j / (nv - 1), 0); s.push(...SWELL[j], ...A[j]); c.push(...CURL[j], ...B[j]); } for (let j = 0; j < nv - 1; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, d = a + nu + 1, e = d + 1; ix.push(a, d, b, b, d, e); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aA', new THREE.Float32BufferAttribute(s, 4)); g.setAttribute('aB', new THREE.Float32BufferAttribute(c, 4)); g.setIndex(ix); return g; }

const VS = /* glsl */`
attribute vec4 aA,aB; attribute vec4 i0,i1,i2,i3,i4,i5,i6; // pos birth | r0 r1 height life | yaw arc ease seed | ground | A style | B glow | inward
varying vec3 vN,vP; varying vec4 vA,vB,vK; varying vec3 vL; // vK: across 0..1, along the cut 0..1, how broken, end
void main(){ float t=uT-i0.w,u=t/i1.w; if(t<0.||u>=1.){ gl_Position=GONE; return; } float q=1.-pow(1.-u,i2.z),r=mix(i1.x,i1.y,q),e=position.x*2.-1.,sd=i2.w;
  float wob=nz(vec2(position.x*.20+sd,u*.16)).r-.5,wo2=nz(vec2(position.x*.55+sd*2.,u*.30)).g-.5; float lag=abs(e)*.10+wob*.16; float br=smoothstep(.12+lag,.46+lag,u),fall=smoothstep(.66,1.,u+wob*.12);
  float side=pow(max(1.-pow(abs(e),3.2),0.),.55); float h=i1.z*side*smoothstep(0.,.20,u)*(1.-.80*fall)*(1.+wob*.40+wo2*.10); vec4 a=mix(aA,aB,br*(1.-.65*fall)); float dir=i6.x>.5?-1.:1.;
  float x=a.x*mix(1.,1.25,fall)+wo2*.10*a.y; float an=i2.x+(position.x-.5)*i2.y; vec2 D=vec2(sin(an),cos(an)); float R=max(r+x*h*dir,.05); vec2 w=i0.xz+D*R; float g=gh(w,i3); vec3 p=vec3(w.x,g+a.y*h-.03,w.y);
  float slope=wob*.5; vec3 T=vec3(D.y,0.,-D.x); vN=normalize(vec3(D.x*a.z*dir,a.w,D.y*a.z*dir)+T*(wo2*.9+slope*.6)); vP=p; vL=vec3((position.x-.5)*i2.y*max(R,1.)/max(i1.z,.3),a.y,position.y); vA=i4; vB=i5; vK=vec4(position.x,position.y,br,fall); vN*=1.; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = /* glsl */`
varying vec3 vN,vP; varying vec4 vA,vB,vK; varying vec3 vL;
void main(){ vec3 N=normalize(vN),V=normalize(cameraPosition-vP); if(dot(N,V)<0.) N=-N; float t=uT,y=vL.y,v=vL.z,br=vK.z,fall=vK.w; vec3 A=vA.rgb,B=vB.rgb,deep=A*A*.55; float st=vA.w;
  float up=v*3.4; vec2 q=vec2(vL.x*.55,up*.07-t*(v>.52?.10:-.05)); float l1=nz(q).r,l2=nz(q*vec2(2.3,1.6)+.3).b; float line=smoothstep(.52,.68,l1)*.6+smoothstep(.58,.72,l2)*.4; // streaks that run up the face
  float face=smoothstep(.50,.60,v); vec3 c=mix(deep,A,clamp(.25+.75*y+(l1-.5)*.35,0.,1.)); vec3 li=uAmbC*(.75+.35*N.y)+uSunC*(.25+.65*max(dot(N,uSunD),0.)); c*=li; c+=A*vB.w*(.22+uSunC*.30)*smoothstep(.35,1.,y)*(.6+.4*face); // light through the thin crest
  c=mix(c,mix(A,B,.55)*li,line*(.12+.40*face)); vec3 H=normalize(uSunD+V); float sp=pow(max(dot(N,H),0.),70.); c+=uSunC*sp*.9; float fr=pow(1.-max(dot(N,V),0.),4.); c+=mix(uAmbC,B,.3)*fr*.35;
  float e=abs(vK.x*2.-1.),n=nz(vec2(vL.x*.55,v*1.6-t*.35)).g*.6+nz(vec2(vL.x*1.5+.4,v*4.-t*.5)).r*.4,cut=smoothstep(.80,1.,e)*.75+smoothstep(.55,1.,fall)*.85-.02; if(n<cut) discard;
  // foam: heaped on the crest, a net of thin lines down the back, a boiling hem at the ground, white where the water tears. Small bubbles give it light and shade
  float lip=smoothstep(.15,.02,abs(v-.53))*(.35+.65*br),toe=smoothstep(.16,.02,y),torn=smoothstep(.12,.02,n-cut)*step(.001,cut); vec2 z=vec2(vL.x*.42,v*1.5-t*.22),zf=vec2(vL.x*1.9,v*6.2-t*.55);
  float b1=nz(zf).r,b2=nz(zf*2.6+.37).g,re=clamp(.5+(b1-nz(zf+vec2(.035,.05)).r)*2.2+(b2-nz(zf*2.6+.37+vec2(.05,.07)).g)*1.3,0.,1.);
  float r1=1.-abs(nz(z*1.5+vec2(b2*.05,0.)).b*2.-1.),r2=1.-abs(nz(z*3.1+.4).g*2.-1.),net=max(smoothstep(.62,1.,r1)*.8,smoothstep(.72,1.,r2)*.5)*smoothstep(.04,.22,v)*mix(1.,.35,face)*smoothstep(.36,.60,nz(z*.55+.7).r)*(.55+.45*re);
  float heap=smoothstep(.52,.98,n*.50+(b1-.5)*.45+(b2-.5)*.25+max(lip,max(toe,fall*.72))*.70); float fo=max(max(heap,torn),net*(.22+.40*smoothstep(.10,.45,v)));
  vec3 wh=mix(B,vec3(1.),.45)*(uAmbC*(.55+.75*re)+uSunC*(.25+.80*re)*(.55+.45*max(dot(N,uSunD),0.))+A*vB.w*.10); wh=mix(mix(A,B,.45)*li,wh,smoothstep(.15,.75,fo)); c=mix(c,wh,smoothstep(.02,.45,fo)*(st>.5?.55:1.));
  #if defined(TONE_MAPPING)
  c=toneMapping(c);
  #endif
  gl_FragColor=linearToOutputTexel(vec4(max(c,0.),1.)); }`;

export class Surf {
  constructor(fx, parent) { this.fx = fx; this.base = sheet(fx.tier === 'low' ? 26 : 44); this.pool = new Pool(parent, this.base, 7, fx.tier === 'low' ? 6 : 12, material(VS, FS, { opaque: true }), { order: 0, name: 'surf' }); }
  add(o, x, y, z, r0, r1, height, life, { yaw = 0, arc = 1.3, ease = 1.12, delay = 0, inward = false } = {}) { const now = this.fx.time, p = this.pool, i = p.slot(now, now + delay + life), k = i * p.F, D = p.data, t = this.fx.ground.tile(x, y, z, Math.max(r0, r1) + height, now, now + delay + life); D.set([x, y, z, now + delay, r0, r1, height, life, yaw, arc, ease, Math.random() * 7, t.x, t.z, t.half, t.i, o.a[0], o.a[1], o.a[2], o.st || 0, o.b[0], o.b[1], o.b[2], o.glow ?? 0.6, inward ? 1 : 0, 0, 0, 0], k); return i; }
  dispose() { this.pool.dispose(); this.base.dispose(); }
}
