// Rings that hang in the air (the sign of this world, one per class) and domes: shields, bursts, magic bodies of projectiles.
import * as THREE from 'three';
import { Pool, material, quad } from './gpu.js';

const HVS = /* glsl */`
attribute vec4 i0,i1,i2,i3,i4,i5,i6; // centre birth | normal life | size0 size1 rot spin | tile add reveal inner | colA alpha | colB fadestart | vel billboard
varying vec2 vP; varying vec4 vA,vB,vM; varying vec3 vR;
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } vec3 n=normalize(i1.xyz+vec3(0.,1e-4,0.)); vec3 c=i0.xyz+i6.xyz*age; vec3 h=abs(n.y)>.95?vec3(1.,0.,0.):vec3(0.,1.,0.); vec3 a=normalize(cross(h,n)),b=cross(n,a); if(i6.w>.5){ a=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]); b=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]); }
  float s=mix(i2.x,i2.y,outc(u)); vec3 p=c+(a*position.x+b*position.y)*s; vP=position.xy; vA=i4; vB=i5; vM=vec4(i3.x,i3.y,u,i3.w); vR=vec3(i2.z+i2.w*age,i3.z,i6.w>.5?(p.y-i0.y+i6.w-50.)/max(s,.1):9.); vec4 mv=viewMatrix*vec4(p,1.); vA.a*=smoothstep(.15,.9,-mv.z); gl_Position=projectionMatrix*mv; }`;
const HFS = /* glsl */`
varying vec2 vP; varying vec4 vA,vB,vM; varying vec3 vR;
void main(){ float r=length(vP); if(r>1.) discard; float code=floor(vM.x+.5),u=vM.z; vec2 p=rot(vR.x)*vP,q=rot(-vR.x*1.6-1.)*vP; vec2 ti=vec2(mod(code,4.),floor(code/4.)); vec4 t=texture2D(uSig,(ti+(p/1.03*.5+.5))/4.); float inn=texture2D(uSig,(ti+(q/1.03*.5+.5))/4.).a*vM.w;
  float k=1.; if(vR.y>0.) k=smoothstep(0.,.1,u/vR.y*1.12-fract(atan(vP.x,vP.y)/TAU+1.)); float out_=smoothstep(1.,vB.a,u); k*=smoothstep(-.02,.16,t.b-(1.-out_)*1.15+.12)*smoothstep(.02,.42,vR.z);
  vec3 c=mix(vA.rgb,vB.rgb,t.g); c=mix(c,vB.rgb*.8+vA.rgb*.35,step(t.r,inn)*.7); put(c*(vM.y<.1?lit():vec3(1.)),max(t.r,inn*.85)*k*vA.a*out_,vM.y); }`;
export class Hoops {
  constructor(fx, parent, cap = 60) { this.fx = fx; this.pool = new Pool(parent, quad(), 7, cap, material(HVS, HFS), { order: 21, name: 'hoops' }); }
  /** o: tile a b alpha add inner reveal fade spin. n = direction the ring faces, or null to face the camera */
  add(o, x, y, z, n, s0, s1, life, delay = 0, vel = null, spin = o.spin || 0) {
    const now = this.fx.time, i = this.pool.slot(now, now + delay + life), k = i * this.pool.F, D = this.pool.data; D[k] = x; D[k + 1] = y; D[k + 2] = z; D[k + 3] = now + delay; D[k + 4] = n ? n.x : 0; D[k + 5] = n ? n.y : 0; D[k + 6] = n ? n.z : 1; D[k + 7] = life; D[k + 8] = s0; D[k + 9] = s1; D[k + 10] = Math.random() * 6.28; D[k + 11] = spin;
    D[k + 12] = o.tile; D[k + 13] = o.add ?? 0.5; D[k + 14] = o.reveal || 0; D[k + 15] = o.inner ?? 0; D[k + 16] = o.a[0]; D[k + 17] = o.a[1]; D[k + 18] = o.a[2]; D[k + 19] = o.alpha ?? 1; D[k + 20] = o.b[0]; D[k + 21] = o.b[1]; D[k + 22] = o.b[2]; D[k + 23] = o.fade ?? 0.45; D[k + 24] = vel ? vel.x : 0; D[k + 25] = vel ? vel.y : 0; D[k + 26] = vel ? vel.z : 0; D[k + 27] = n ? 0 : 50 + Math.max(-20, Math.min(40, y - this.fx.floorAt(x, y, z))); return i;
  }
  move(i, gen, x, y, z, n) { if (this.pool.gen[i] !== gen) return false; const k = i * this.pool.F, D = this.pool.data; D[k] = x; D[k + 1] = y; D[k + 2] = z; if (n) { D[k + 4] = n.x; D[k + 5] = n.y; D[k + 6] = n.z; } this.pool.mark(i); return true; }
  /** end early, dissolving in t seconds */
  finish(i, gen, t = 0.25) { const p = this.pool; if (p.gen[i] !== gen) return; const k = i * p.F, D = p.data, now = this.fx.time, age = now - D[k + 3], life = Math.max(0.05, age + t); if (life >= D[k + 7]) return; const s = D[k + 9]; D[k + 8] = D[k + 9] = s; D[k + 14] = 0; D[k + 23] = Math.min(0.97, age / life); D[k + 7] = life; p.end[i] = now + t; p.mark(i); }
  dispose() { this.pool.dispose(); }
}

const SVS = /* glsl */`
attribute vec4 i0,i1,i2,i3,i4,i5; // centre birth | r0 r1 flat life | style mode floor seed | colA alpha | colB add | dir stretch
varying vec3 vD,vN,vV; varying vec4 vA,vB,vS; varying float vU,vG;
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } vec3 d=position; float r; if(i2.y<.5) r=mix(i1.x,i1.y,1.-pow(1.-u,2.6)); else { r=i1.y*back(age/.28)*(1.+.02*sin(age*3.)); float o=smoothstep(i1.w-.22,i1.w,age); r*=1.+o*.22; if(i2.y>1.5) r=mix(i1.x,i1.y,min(age/.12,1.)); }
  vec3 q=d; if(int(i2.x+.5)==0||int(i2.x+.5)==9) q*=1.+.09*(nz(d.xy*.3+d.z*.2+vec2(i2.w,-uT*.35)).r-.5)*2.; if(int(i2.x+.5)==11||int(i2.x+.5)==1) q*=1.+.035*sin(d.y*5.+uT*4.+i2.w*9.)*sin(d.x*4.+uT*3.); q.y*=i1.z; if(i5.w!=0.){ vec3 f=i5.xyz; q+=f*dot(q,f)*i5.w*(dot(q,f)<0.?1.6:.2); }
  vec3 p=i0.xyz+q*r; vD=d; vN=normalize(d/vec3(1.,max(i1.z,.05),1.)); vec4 mv=viewMatrix*vec4(p,1.); vV=cameraPosition-p; vA=i3; vA.a*=smoothstep(.2,1.2,-mv.z); vB=i4; vS=vec4(i2.x,i2.y,age,r); vU=u; vG=i2.z>-9e3?(p.y-i2.z)/max(r,.1):9.; gl_Position=projectionMatrix*mv; vD+=0.; vS.z=i2.y<.5?u:max(1.-smoothstep(0.,.3,age),smoothstep(i1.w-.22,i1.w,age)); }`;
const SFS = /* glsl */`
varying vec3 vD,vN,vV; varying vec4 vA,vB,vS; varying float vU,vG;
vec4 tri(vec3 p,float s){ vec3 w=abs(normalize(vD)); w=pow(w,vec3(4.)); w/=w.x+w.y+w.z; return nz(p.yz*s)*w.x+nz(p.xz*s+.37)*w.y+nz(p.xy*s+.71)*w.z; }
// hexagon plates over a sphere, good enough for the eye: returns distance to the nearest edge and an id
vec2 hexa(vec2 p){ const vec2 s=vec2(1.,1.7320508); vec4 h=vec4(floor(p/s)+.5,floor((p-vec2(.5,.866))/s)+.5); vec4 g=vec4(p-h.xy*s,p-(h.zw)*s-vec2(.5,.866)); vec2 q=dot(g.xy,g.xy)<dot(g.zw,g.zw)?g.xy:g.zw; vec2 id=dot(g.xy,g.xy)<dot(g.zw,g.zw)?h.xy:h.zw+9.3; q=abs(q); return vec2(.5-max(q.x,dot(q,vec2(.5,.8660254))),h1(id.x*3.1+id.y*17.3)); }
vec4 dome(int st,vec3 d,float f,float br,vec3 A,vec3 B,float base,float R,out float add){ vec3 D=A*A*.5,c=A; float a=0.,t=uT; add=base; float la=atan(d.x,d.z)/TAU,lo=d.y; vec2 ll=vec2(la*8.,asin(clamp(lo,-1.,1.))*2.4);
  if(st==0){ float n=tri(d+vec3(0.,-t*.5,0.),.45).r,n2=tri(d+vec3(t*.12,-t*.9,0.),.8).b; float b=n*.9+n2*.6+f*.55-br*.9; a=smoothstep(.55,.95,b)*(.35+.65*f+.35*n2); c=mix(D*2.,A*1.15,smoothstep(.5,.95,b)); c=mix(c,B,smoothstep(1.05,1.6,b)); add=base*.8; }
  else if(st==1){ float n=tri(d+vec3(t*.06),.4).b,n2=tri(d-vec3(t*.05,t*.09,0.),.55).b; float ca=smoothstep(1.05,1.6,n+n2); a=.16+.6*pow(f,1.6)+ca*.45; c=mix(A,B,clamp(ca*.8+pow(f,3.),0.,1.)); a*=1.-smoothstep(.2,1.,br)*.8; add=base*.6; }
  else if(st==2){ vec2 h=hexa(ll*vec2(1.6,1.9)); float g=smoothstep(.055,.015,h.x); float fc=.25+.6*h.y; a=.22+.4*f+g*.6+fc*.22; c=mix(A,B,clamp(fc*.6+g+f*.5,0.,1.)); float gone=step(h.y,br*1.15-.1); a*=1.-gone; add=base*.55; }
  else if(st==3){ vec2 h=hexa(ll*vec2(1.25,1.5)); float gp=smoothstep(.03,.055,h.x); float n=tri(d,.9).r; float bv=smoothstep(.13,.06,h.x); c=mix(A*.55,mix(A,B,.5),clamp(h.y*.55+n*.4+bv*.25*max(d.y,0.),0.,1.))*lit()*(.55+.5*max(dot(d,uSunD),0.)); float on=step(.36,h.y); a=gp*on*.96; float gl=(1.-gp)*on+smoothstep(.0,.03,h.x)*0.; if(a<.5){ a=max(gl*.75,pow(f,2.)*.35); c=mix(A,B,.7); add=.4; } else add=0.; a*=1.-step(h.y,br*1.2-.1+.36*step(.01,br)); }
  else if(st==4){ float m=0.,sh=0.; for(int k=0;k<2;k++){ vec2 g=vec2(la*(13.-2.*float(k)),ll.y*1.5+float(k)*.5); g.x+=mod(floor(g.y),2.)*.5; vec2 i=floor(g),q=fract(g)-vec2(.5,.02); float w=.46*sqrt(max(sin(PI*clamp(q.y,0.,1.)),0.))*(1.-.4*q.y); float v=smoothstep(0.,.04,w-abs(q.x)); if(v>.05&&h1(i.x*3.+i.y*7.+float(k)*5.)>br*1.1){ m=max(m,v*(.7+.25*float(k))); sh=.2+.4*step(0.,q.x)+.35*smoothstep(.05,.0,abs(q.x))+.2*h1(i.x+i.y*3.); } } c=mix(A*.8,B,clamp(sh,0.,1.))*mix(vec3(1.),lit(),.6); a=m*(.34+.5*f)+f*f*.3; add=.12; }
  else if(st==5){ vec2 g=vec2(la*12.,ll.y*2.2); vec2 k=vec2(g.x+g.y*.577,g.x-g.y*.577); vec3 e=abs(fract(vec3(g.y*1.1547,k))-.5); float ln=smoothstep(.45,.485,max(e.x,max(e.y,e.z))); float id=h1(floor(k.x)*3.+floor(k.y)*7.+floor(g.y*1.1547)*13.); float fl=.5+.5*sin(t*2.6+id*TAU); a=ln*.85+fl*fl*.2+pow(f,2.2)*.7; float ban=smoothstep(.03,.012,abs(lo-.12+.0*sin(t))); a=max(a,ban); c=mix(A,B,clamp(ln*.5+ban+pow(f,4.),0.,1.)); a*=1.-br; add=base*.8; }
  else if(st==6){ float n=0.; for(int i=0;i<4;i++){ float k=float(i); float yy=-.5+.38*k+.16*sin(la*TAU*2.+k*2.+t*2.5); float br2=smoothstep(.3,.6,nz(vec2(la*1.-t*.22+k*.31,k*.27)).r); n=max(n,smoothstep(.075,.0,abs(lo-yy))*br2); } float v=smoothstep(.4,.8,tri(d+vec3(t*.12,0.,t*.09),.35).r); a=max(n*.95,v*(.12+.35*f)+pow(f,2.)*.45); c=mix(A,B,clamp(n+f*.5+v*.4,0.,1.)); a*=1.-br; add=base*.7; }
  else if(st==7){ float k=floor(t*15.); float v=tri(d+vec3(h1(k),h1(k+1.),0.)*.08,.42).g; float ar=smoothstep(.05,.0,abs(v-.55)); float ar2=smoothstep(.028,.0,abs(tri(d+vec3(k*.13),.7).g-.5)); a=max(ar*.95,ar2*.5)+pow(f,2.4)*.65+.05; c=mix(A,B,clamp(ar,0.,1.)); c=mix(c,vec3(.3,.55,1.6),clamp(f*.8-ar,0.,1.)*.75); a*=(1.-br)*(.75+.25*step(.3,h1(k))); add=base; }
  else if(st==8){ vec2 g=vec2(la*10.,lo*1.6+.8); float m=0.; c=A; for(int k=0;k<2;k++){ float x=g.x+float(k)*.5; float q=fract(x)-.5; float hh=fract(g.y*.75+float(k)*.5); float w=.5*pow(max(sin(PI*.5*clamp(hh,0.,1.)*1.45),0.),.8); float e=smoothstep(.1,.0,w-abs(q)); float v=smoothstep(0.,.03,w-abs(q)); m=max(m,v*(.3+.7*e)); c=mix(c,mix(A,B,e*.8+.15),v); } float sp=smoothstep(.94,1.,tri(d+t*.02,1.3).a); a=m*.5+pow(f,2.)*.7+sp; c=mix(c,B,clamp(pow(f,3.)+sp,0.,1.)); a*=1.-br; add=base*.7; }
  else if(st==9){ float n=tri(d+vec3(0.,t*.08,t*.05),.38).r; float b=n+f*.45-br*.9; float cv=smoothstep(.42,.72,b); float s=smoothstep(.94,1.,tri(d,1.1).a); a=cv*.8+pow(f,1.6)*.35; c=mix(vec3(.006,.004,.018),A*.6,smoothstep(.75,1.15,b)); float ed=smoothstep(.0,.05,b-.42)*smoothstep(.16,.05,b-.42); c=mix(c,B,clamp(ed*.7+pow(f,5.)*.8+s*cv,0.,1.)); add=ed*.4+pow(f,5.)*.3; a*=1.-smoothstep(.6,1.,br); }
  else if(st==10){ float s=.5+.5*sin(la*TAU*18.+sin(lo*6.)*.8); float g=pow(f,1.5); float ha=smoothstep(.05,.0,abs(f-.72)); a=g*.62+ha*.3+.07+s*.08*g; c=mix(A,B,clamp(g*.8+ha,0.,1.)); float gl=smoothstep(.9,1.,sin(la*TAU*2.+lo*3.-t*1.5)); a+=gl*.13; a*=1.-br; add=base; }
  else { float n=tri(d+vec3(t*.05,-t*.07,0.),.4).r; float ir=fract(n*1.3+f*.7+t*.05); vec3 film=mix(mix(A,vec3(.42,.12,1.),smoothstep(.2,.6,ir)),B,smoothstep(.75,1.,ir)); vec2 g=vec2(la*9.,ll.y*1.3+t*.25); vec2 i=floor(g); vec2 q=fract(g)-.5-(vec2(h1(i.x+i.y*5.),h1(i.x*3.+i.y))-.5)*.4; float rr=.1+.2*h1(i.x*7.+i.y); float bb=length(q)-rr; float bu=smoothstep(.02,-.01,bb)*(.25+.75*smoothstep(-.09,-.0,bb)); float hi=smoothstep(.06,.02,length(d-normalize(vec3(-.4,.75,.5)))-.1); a=.2+.62*pow(f,1.5)+bu*.5+hi*.7; c=mix(film,B,clamp(bu*.6+hi+pow(f,4.)*.6,0.,1.)); a*=1.-smoothstep(.1,.9,br); add=.12; }
  return vec4(c,a); }
void main(){ vec3 V=normalize(vV); float f=clamp(1.-abs(dot(normalize(vN),V)),0.,1.); float add; vec4 c=dome(int(vS.x+.5),normalize(vD),f,vS.z,vA.rgb,vB.rgb,vB.a,vS.w,add); float ba=gl_FrontFacing?1.:.55; float gr=smoothstep(-.02,.1,vG)*(1.+.9*smoothstep(.16,.0,vG)); put(c.rgb,c.a*vA.a*ba*gr,add); }`;
export class Domes {
  constructor(fx, parent, cap = 40) { this.fx = fx; this.base = new THREE.SphereGeometry(1, 36, 22); this.pool = new Pool(parent, this.base, 6, cap, material(SVS, SFS), { order: 19, name: 'domes' }); }
  /** mode 0 burst that grows and fades, 1 shield that holds and pops at the end, 2 small body that appears fast. dir+stretch: comet shape */
  add(o, x, y, z, r0, r1, life, { mode = 0, flat = 1, floor = -1e4, delay = 0, dir = null, stretch = 0, alpha = o.alpha ?? 1 } = {}) {
    const now = this.fx.time, i = this.pool.slot(now, now + delay + life), k = i * this.pool.F, D = this.pool.data; D[k] = x; D[k + 1] = y; D[k + 2] = z; D[k + 3] = now + delay; D[k + 4] = r0; D[k + 5] = r1; D[k + 6] = flat; D[k + 7] = life; D[k + 8] = o.st; D[k + 9] = mode; D[k + 10] = floor; D[k + 11] = Math.random();
    D[k + 12] = o.a[0]; D[k + 13] = o.a[1]; D[k + 14] = o.a[2]; D[k + 15] = alpha; D[k + 16] = o.b[0]; D[k + 17] = o.b[1]; D[k + 18] = o.b[2]; D[k + 19] = o.add ?? 0.5; D[k + 20] = dir ? dir.x : 0; D[k + 21] = dir ? dir.y : 0; D[k + 22] = dir ? dir.z : 1; D[k + 23] = stretch; return i;
  }
  move(i, gen, x, y, z, floor) { if (this.pool.gen[i] !== gen) return false; const k = i * this.pool.F, D = this.pool.data; D[k] = x; D[k + 1] = y; D[k + 2] = z; if (floor !== undefined) D[k + 10] = floor; this.pool.mark(i); return true; }
  turn(i, gen, d) { if (this.pool.gen[i] !== gen) return; const k = i * this.pool.F, D = this.pool.data; D[k + 20] = d.x; D[k + 21] = d.y; D[k + 22] = d.z; }
  /** end early, with the pop of a shield */
  finish(i, gen, t = 0.24) { const p = this.pool; if (p.gen[i] !== gen) return; const k = i * p.F, now = this.fx.time, life = now - p.data[k + 3] + t; if (life < p.data[k + 7]) { p.data[k + 7] = life; p.end[i] = now + t; p.mark(i); } }
  dispose() { this.pool.dispose(); this.base.dispose(); }
}
