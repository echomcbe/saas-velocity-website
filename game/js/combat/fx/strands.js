// Long shapes: slashes, whips, vines, wind ribbons, beams, lightning, tentacles and the trails behind moving things.
// A strand is one instance of a strip whose path is worked out in the vertex shader. Trails follow real movement and share the same paint.
import * as THREE from 'three';
import { Pool, material, U, COMMON } from './gpu.js';

// paint for every class. q.x = metres along, q.y = -1..1 across, v = 0..1 along, u = life. returns colour + cover, sets add
export const PAINT = /* glsl */`
vec4 paint(int st,vec2 q,float v,float u,float sd,vec3 A,vec3 B,float base,out float add){ add=base; float y=q.y,ay=abs(y),x=q.x+sd*17.; vec3 c=A; float a=0.; vec3 D=A*A*.55;
  if(st==0){ float n=nz(vec2(x*.16-uT*.9,y*.22+sd)).r,n2=nz(vec2(x*.38-uT*1.5,y*.4+sd*3.)).b; float in_=min(1.,(1.-ay)*2.4); float b=1.-ay+((n-.5)*1.5+(n2-.5)*.45)*in_-u*.35*in_; a=smoothstep(.13,.36,b); float h=smoothstep(.45,1.15,b); c=mix(mix(D*1.6,A,smoothstep(.2,.55,b)),B,h*h); add=base*(.45+.55*h); }
  else if(st==1){ float n=nz(vec2(x*.12-uT*.5,y*.3+sd)).r,l=nz(vec2(x*.07-uT*.8,y*.55+sd)).b; float w=.74+(n-.5)*.36+(nz(vec2(x*.42-uT*1.1,sd+step(0.,y)*.37)).r-.5)*.5; float e=smoothstep(w,w-.1,ay); float rim=smoothstep(.24,.03,abs(ay-w+.1))*(y>0.?1.:.35); float st2=smoothstep(.62,.86,l); float fo=smoothstep(.45,.75,nz(vec2(x*.5-uT*.7,y*.9)).g*1.4*ay); c=mix(D*1.2+A*.22,A*1.2,.5+.5*y); c=mix(c,B,clamp(rim*.9+st2*.38+fo*.30,0.,1.)); a=e*(.84+.16*max(rim,st2)); add=base*(.3+.7*rim); }
  else if(st==2){ float cx=x*2.4; float id=floor(cx),f=fract(cx); float h=h1(id+7.*step(0.,y)); float w=.42+.55*h*(1.-abs(f*2.-1.)); a=smoothstep(w,w-.05,ay); float fc=f<.5?.2:.58; c=mix(A,B,clamp(fc*(1.-ay*.4)+smoothstep(w-.16,w,ay)*.6,0.,1.)); a*=.92; add=base*.45; }
  else if(st==3){ float n=nz(vec2(x*.1-uT*.12,y*.35+sd)).r,g=nz(vec2(x*.9,y*1.3+sd)).g; float in_=min(1.,(1.-ay)*2.2); float b=1.-ay*ay+((n-.5)*1.3-u*.45)*in_; a=smoothstep(.1,.55,b); c=mix(A*.7,B,clamp(n*.9+.15*(y+.4),0.,1.)); c*=.75+.5*smoothstep(.12,.4,g); add=0.; }
  else if(st==4){ float vy=y+.32*sin(x*2.3); float va=abs(vy)/.24; float vine=smoothstep(1.,.8,va); float sh=.45+.55*sqrt(max(1.-va*va,0.)); c=mix(D,A,sh); a=vine; float cx=x*1.5; float id=floor(cx); float sg=mod(id,2.)<.5?1.:-1.; vec2 z=vec2(fract(cx)-.3,(y*sg-.1)); z=rot(.75)*z; float ly=z.x/.62; float lw=.26*sqrt(max(sin(PI*clamp(ly,0.,1.)),0.))*(1.-.3*ly); float lf=(ly>0.&&ly<1.)?smoothstep(.0,.03,lw-abs(z.y)):0.; if(lf>.02){ c=mix(c,mix(A,B,.25+.55*step(0.,z.y)+.3*smoothstep(.03,.0,abs(z.y))),lf); a=max(a,lf); } add=0.; }
  else if(st==5){ float n=nz(vec2(x*.07-uT*.14,y*.25+sd)).r; float w=.86+.09*sin(x*1.4-uT*2.2+sd*9.); a=smoothstep(w,w-.06,ay); float ri=a*smoothstep(w-.20,w-.05,ay); float s2=dots(vec2(x*1.4-uT*.5+sd*7.,y*2.2+sd*3.)); c=mix(D*.40+vec3(.018,.0,.065),A*1.0,smoothstep(.38,.85,n)); c=mix(c,B*1.15,ri); c+=B*s2*(1.-ri)*1.1; a*=.96; add=base*(.12+.55*ri+.6*s2); } // a ribbon of night sky with two golden edges
  else if(st==6){ float hi=0.; for(int i=0;i<3;i++){ float f=float(i); float yc=-.2+.52*f+.14*sin(x*.45+f*2.1+uT*1.3); float wd=.62+.3*h1(f+sd*9.); float br=.45+.55*smoothstep(.26,.56,nz(vec2(x*.035-uT*.34+f*.37,f*.21+sd)).r); float e=(yc-y)/wd; a=max(a,smoothstep(-.05,.05,e)*pow(max(1.-max(e,0.),0.),1.25)*br*.9); hi=max(hi,smoothstep(.24,.0,abs(e-.08))*br); } float in_=smoothstep(1.,.86,ay); c=mix(A*.9,B,clamp(a*.35+hi*.8,0.,1.)); a=max(a*.95,hi)*in_; }
  else if(st==7){ float fl=.65+.35*step(.35,h1(floor(uT*26.)+sd*31.)); float co=smoothstep(.2,.07,ay); float gl=exp(-ay*3.6)*(1.-ay); a=clamp(co+gl*.8,0.,1.)*fl; c=mix(mix(A*(.55+.45*co),vec3(.09,.12,.62),uPaint.x*.85*(1.-co)),B,co*co*(1.-.65*uPaint.x)); }
  else if(st==8){ float tw=.5+.5*sin(x*1.5+y*1.5+sd*6.); float w=.9; a=smoothstep(w,w-.08,ay)*.93; float sh=.55+.55*tw; c=mix(A,B,smoothstep(.72,.98,tw)*.75)*sh; float ed=smoothstep(.12,.03,abs(ay-.78)); c=mix(c,B*1.15,ed*.85); vec2 z=vec2(fract(x*1.8)-.5,y); c=mix(c,B*1.3,smoothstep(.16,.1,length(z*vec2(.7,1.)))*.8); add=base*.5; }
  else if(st==9){ float in_=min(1.,(1.-ay)*2.6); float cen=y+.30*sin(x*1.9-uT*2.4+sd*9.)*in_; float n=nz(vec2(x*.08-uT*.20,cen*.32+sd)).r,n2=nz(vec2(x*.21-uT*.36,cen*.55+sd*3.)).b; float b=1.-abs(cen)+((n-.5)*.85+(n2-.5)*.32-u*.5)*in_; a=smoothstep(.17,.25,b); float rim=a*smoothstep(.40,.25,b),deep=smoothstep(.28,.62,b); c=mix(A*.60,night(A),deep*(.65+.5*n)); c=mix(c,A*1.1,smoothstep(.055,.0,abs(n2-.5))*.55*deep); float gl=dots(vec2(x*1.3+sd*7.,y*2.2+sd*3.))*step(.5,b); c=mix(c,mix(A*1.7,B*1.1,.28),rim*.9); c=mix(c,B*1.3,gl); a*=.95-.25*u; add=rim*.30+gl*.4; } // living ink: deep inside, a bright rim, ends that taper
  else if(st==10){ float b=pow(max(1.-ay,0.),1.5); float r=.8+.2*nz(vec2(x*.02,y*1.2+sd)).b; a=b*r; c=mix(A,B,smoothstep(.35,.95,b)); float hl=smoothstep(.1,.0,abs(ay-.62))*.22; a+=hl; }
  else if(st==12){ float n=nz(vec2(x*.05+sd,y*.3)).r; float ro=smoothstep(.60,.90,y),ri=smoothstep(-.72,-.95,y); float s2=dots(vec2(x*1.6+sd*7.,y*2.4)); c=mix(night(A),A*.62,clamp(n*.55+.35*max(y,0.)-.1,0.,1.)); c=mix(c,A*1.5,smoothstep(.25,.72,y)*.55); float k_=max(ro,ri*.6); c=mix(c,mix(A*1.7,B*1.35,ro),k_); c+=B*s2*(1.-k_); a=smoothstep(1.,.94,ay)*.97; add=k_*.4; } // a blade of night: dark inside, the outer edge is moonlight
  else if(st==13){ float n=nz(vec2(x*.10-uT*.9,y*.35+sd)).r; float w=.80+.16*sin(x*2.2-uT*9.)*(1.-.5*ay)+(n-.5)*.25; a=smoothstep(w,w-.07,ay); float ri=a*smoothstep(w-.21,w-.08,ay); float s2=dots(vec2(x*1.2-uT*5.,y*2.2+sd*3.)); c=mix(night(A),A*.8,smoothstep(.45,.95,n)*.6); c=mix(c,mix(A*1.6,B*1.3,smoothstep(.2,.8,ri)),ri); c+=B*s2*(1.-ri)*1.2; a*=.97; add=ri*.45+s2*.3; } // the dark core of a beam between two bright rims
  else if(st==14){ float n=nz(vec2(x*.10-uT*.05,y*.22+sd)).r,b=exp(-ay*ay*3.4)*(1.-smoothstep(.10,1.,v))*smoothstep(1.,.80,ay); c=mix(A,B,b); float du=dots(vec2(x*2.6-uT*.12,y*1.6+uT*.22+sd*5.))*smoothstep(1.,.5,ay); a=b*(.50+.55*n)+du*.55*(1.-v); c+=B*du*.7; } // a ray of light: soft at both sides and at its end, dust drifts in it
  else { float w=.6+.2*sin(x*2.1+sd*9.)+.16*sin(x*4.7-uT*2.); a=smoothstep(w,w-.1,ay); float rim=smoothstep(.28,.0,w-ay); float hi=smoothstep(.12,.03,abs(y+.32*w))*smoothstep(.3,.5,fract(x*.55+.2*sin(x))); vec2 z=vec2(fract(x*1.3)-.5,y-.25); float bb=length(z*vec2(.77,1.)); float bu=smoothstep(.2,.17,bb)*(.3+.7*smoothstep(.1,.18,bb)); c=mix(A*.95,B,clamp(rim*.55+bu*.6,0.,1.))+hi*.8; c=mix(c,vec3(.32,.05,.6),rim*.45); a*=.93; add=base*.3*rim; }
  return vec4(c,a); }
`;
const VS = /* glsl */`
attribute vec4 i0,i1,i2,i3,i4,i5,i6,i7; // p0 birth | p1 life | p2 width | p3 code(style+32*taper+seed) | colA alpha | colB add | mode q1 q2 q3 | grow tail amp flow
varying vec2 vQ; varying vec4 vA,vB,vT; varying float vSt;
float sd; 
float zz(float x,float s){ float i=floor(x),f=fract(x); return mix(h1(i+s),h1(i+1.+s),f)*2.-1.; }
vec3 bez(float t){ float k=1.-t; return i0.xyz*k*k*k+i1.xyz*3.*k*k*t+i2.xyz*3.*k*t*t+i3.xyz*t*t*t; }
void frame(vec3 ax,out vec3 a,out vec3 b){ vec3 h=abs(ax.y)>.93?vec3(1.,0.,0.):vec3(0.,1.,0.); a=normalize(cross(ax,h)); b=cross(a,ax); }
vec3 path(float t,float age){ int m=int(i6.x+.5); vec3 p;
  if(m==1){ vec3 d=i3.xyz-i0.xyz; vec3 a,b; frame(normalize(d),a,b); float r=mix(i6.y,i6.z,t); float g=sd*TAU+i6.w*TAU*t+i7.w*age; p=i0.xyz+d*t+(a*cos(g)+b*sin(g))*r+(i1.xyz*age); }
  else if(m==2){ float g=mix(i6.z,i6.w,t)+i7.w*age; p=i0.xyz+i3.xyz*age+(i1.xyz*cos(g)+i2.xyz*sin(g))*i6.y; }
  else { float tt=t; if(m==3) tt=i6.y+t*i6.z; p=bez(tt); vec3 d=normalize(i3.xyz-i0.xyz+vec3(.0001)); vec3 a,b; frame(d,a,b);
    if(i7.z>0.){ float L=length(i3.xyz-i0.xyz); float en=min(1.,tt*7.)*(m==3?1.:min(1.,(1.-tt)*7.)); if(int(mod(i3.w,32.))==7){ float s=floor(uT*17.+sd*5.)*3.7+sd*50.; float x=tt*L; p+=(a*(zz(x*.7,s)+.5*zz(x*1.9,s+9.)+.28*zz(x*4.3,s+3.))+b*(zz(x*.75,s+40.)+.5*zz(x*2.,s+60.)+.28*zz(x*4.1,s+80.)))*i7.z*en; }
      else p+=(a*sin(tt*L*1.1-uT*5.+sd*20.)+b*cos(tt*L*.9-uT*4.+sd*9.))*i7.z*en; }
    if(m==3){ float g=i6.w; p+=(a*cos(g*20.)+b*sin(g*20.))*abs(g)*t*t+(a*zz(t*3.,g*9.)+b*zz(t*3.+5.,g*7.))*abs(g)*.22*t; } }
  return p; }
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } float code=i3.w; sd=fract(code); float ta=floor(mod(code,256.)/32.); vSt=floor(mod(code,32.));
  float t=position.x,sidey=position.y; int m=int(i6.x+.5); vec3 p=path(t,age),p2=path(min(t+.012,1.),age),p1=path(max(t-.012,0.),age); vec3 tg=normalize(p2-p1+vec3(1e-5)); 
  vec3 side; float w=i2.w; if(m==2){ w=i7.z; side=normalize(p-(i0.xyz+i3.xyz*age)); } else { vec3 vd=cameraPosition-p; w=max(w,length(vd)*.0021); vd=normalize(vd); side=cross(tg,vd); float l=length(side); side=l>.05?side/l:vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]); }
  float pr=ta<.5?1.:ta<1.5?pow(max(sin(PI*clamp(t,.0,1.)),0.),.6):ta<2.5?pow(max(1.-t,0.),.55):ta<3.5?pow(t,.6):ta<4.5?pow(max(sin(PI*pow(clamp(t,0.,1.),1.9)),0.),.75):smoothstep(0.,.06,t)*smoothstep(1.,.94,t);
  if(ta>.5&&ta<1.5||ta>3.5){ float he=i7.x>0.?clamp(u/i7.x,0.,1.):1.; he=1.-(1.-he)*(1.-he); if(he<.999) pr*=sqrt(clamp((he*1.08-t)/.30,0.,1.)); if(i7.y<1.){ float te=clamp((u-i7.y)/(1.-i7.y),0.,1.)*1.12-.12; pr*=sqrt(clamp((t-te)/.30,0.,1.)*.96+.04*step(te,t)); } } // the growing head and the fading tail are pointed, never cut off
  if(m==2) p+=side*w*pr*(sidey*.5-.5); else p+=side*w*pr*sidey;
  float L=length(i3.xyz-i0.xyz); if(m==2) L=abs(i6.w-i6.z)*i6.y; else if(m==1) L=length(vec2(L,i6.w*TAU*max(i6.y,i6.z)));  else if(m==3) L*=i6.z;
  float hd=i7.x>0.?clamp(u/i7.x,0.,1.):1.; float tl=i7.y<1.?clamp((u-i7.y)/(1.-i7.y),0.,1.):0.; hd=1.-(1.-hd)*(1.-hd); 
  float fade=i7.y<1.?1.:smoothstep(1.,.66,u); vQ=vec2(t*L,sidey); vA=i4; vA.a*=fade; vB=i5; vT=vec4(t,u,hd*1.08,tl*1.12-.12); vec4 mv=viewMatrix*vec4(p,1.); vA.a*=smoothstep(.2,.8,-mv.z); gl_Position=projectionMatrix*mv; vSt+=sd*.99; }`;
const FS = PAINT + /* glsl */`
varying vec2 vQ; varying vec4 vA,vB,vT; varying float vSt;
void main(){ float add,sd=fract(vSt)/.99; vec4 c=paint(int(floor(vSt)),vQ,vT.x,vT.y,sd,vA.rgb,vB.rgb,vB.a,add); float k=smoothstep(vT.z,vT.z-.1,vT.x)*smoothstep(vT.w,vT.w+.14,vT.x); put(c.rgb*(add<.12?lit():vec3(1.)),c.a*k*vA.a,add); }`;

export const TAPER = { none: 0, both: 1, tip: 2, base: 3, blade: 4, ends: 5 };
export class Strands {
  constructor(fx, parent, cap) {
    this.fx = fx; const n = fx.tier === 'low' ? 30 : 44, p = [], ix = []; for (let i = 0; i <= n; i++) { p.push(i / n, -1, 0, i / n, 1, 0); if (i < n) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); this.base = g; this.pool = new Pool(parent, g, 8, cap, material(VS, FS), { order: 22, name: 'strands' });
  }
  _put(st, taper, life, delay, A, B, alpha, add, w) {
    if (life < 0.85) life *= this.fx.pace;
    const now = this.fx.time, i = this.pool.slot(now, now + delay + life), o = i * this.pool.F, D = this.pool.data; D[o + 3] = now + delay; D[o + 7] = life; D[o + 11] = w; D[o + 15] = st + 32 * taper + Math.random() * 0.97;
    D[o + 16] = A[0]; D[o + 17] = A[1]; D[o + 18] = A[2]; D[o + 19] = alpha; D[o + 20] = B[0]; D[o + 21] = B[1]; D[o + 22] = B[2]; D[o + 23] = add; this.i = i; return o;
  }
  /** a bezier. P = {st, w, a, b, alpha, add, taper, grow, tail, amp} */
  curve(P, a, b, c, d, life, delay = 0, k = 1, w = 0) { const o = this._put(P.st, P.taper ?? 1, life, delay, P.a, P.b, P.alpha ?? 1, P.add ?? 0.5, w || P.w * k), D = this.pool.data; D[o] = a.x; D[o + 1] = a.y; D[o + 2] = a.z; D[o + 4] = b.x; D[o + 5] = b.y; D[o + 6] = b.z; D[o + 8] = c.x; D[o + 9] = c.y; D[o + 10] = c.z; D[o + 12] = d.x; D[o + 13] = d.y; D[o + 14] = d.z; D[o + 24] = 0; D[o + 28] = P.grow ?? 0.35; D[o + 29] = P.tail ?? 0.5; D[o + 30] = (P.amp || 0) * k; D[o + 31] = 0; return this.i; }
  line(P, a, b, life, delay = 0, k = 1, w = 0) { const o = this._put(P.st, P.taper ?? 1, life, delay, P.a, P.b, P.alpha ?? 1, P.add ?? 0.5, w || P.w * k), D = this.pool.data; this._ends(o, a.x, a.y, a.z, b.x, b.y, b.z); D[o + 24] = 0; D[o + 28] = P.grow ?? 0.2; D[o + 29] = P.tail ?? 1; D[o + 30] = (P.amp || 0) * k; D[o + 31] = 0; return this.i; }
  _ends(o, ax, ay, az, bx, by, bz) { const D = this.pool.data; D[o] = ax; D[o + 1] = ay; D[o + 2] = az; D[o + 12] = bx; D[o + 13] = by; D[o + 14] = bz; D[o + 4] = ax + (bx - ax) / 3; D[o + 5] = ay + (by - ay) / 3; D[o + 6] = az + (bz - az) / 3; D[o + 8] = ax + (bx - ax) * 2 / 3; D[o + 9] = ay + (by - ay) * 2 / 3; D[o + 10] = az + (bz - az) * 2 / 3; }
  setEnds(i, gen, a, b) { if (this.pool.gen[i] !== gen) return; this._ends(i * this.pool.F, a.x, a.y, a.z, b.x, b.y, b.z); this.pool.mark(i); }
  /** a side branch of strand i (lightning): starts at t0 of the parent, runs len of it, spreads by `spread` metres */
  branch(i, t0, len, spread, wk) { const F = this.pool.F, D = this.pool.data, s = i * F, now = this.fx.time, end = this.pool.end[i]; const j = this.pool.slot(now, end); if (j === i) return j; D.copyWithin(j * F, s, s + F); const o = j * F; D[o + 11] *= wk; D[o + 24] = 3; D[o + 25] = t0; D[o + 26] = len; D[o + 27] = spread; D[o + 15] = (D[o + 15] % 32) + 32 * 2; return j; }
  /** a spiral around the line a to b, radius r0 to r1 */
  helix(P, a, b, r0, r1, turns, life, delay = 0, k = 1, spin = 0, w = 0, drift = null) { const o = this._put(P.st, P.taper ?? 1, life, delay, P.a, P.b, P.alpha ?? 1, P.add ?? 0.5, w || P.w * k), D = this.pool.data; D[o] = a.x; D[o + 1] = a.y; D[o + 2] = a.z; D[o + 4] = drift ? drift.x : 0; D[o + 5] = drift ? drift.y : 0; D[o + 6] = drift ? drift.z : 0; D[o + 12] = b.x; D[o + 13] = b.y; D[o + 14] = b.z; D[o + 24] = 1; D[o + 25] = r0; D[o + 26] = r1; D[o + 27] = turns; D[o + 28] = P.grow ?? 0.45; D[o + 29] = P.tail ?? 0.5; D[o + 30] = 0; D[o + 31] = spin; return this.i; }
  setHelix(i, gen, a, b) { if (this.pool.gen[i] !== gen) return; const o = i * this.pool.F, D = this.pool.data; D[o] = a.x; D[o + 1] = a.y; D[o + 2] = a.z; D[o + 12] = b.x; D[o + 13] = b.y; D[o + 14] = b.z; this.pool.mark(i); }
  /** a flat blade shape: part of a circle around c in the plane of unit vectors u and v, outer radius r, width w, moving with vel */
  arc(P, c, u, v, r, w, a0, a1, life, delay = 0, vel = null, spin = 0) { const o = this._put(P.st, P.taper ?? 4, life, delay, P.a, P.b, P.alpha ?? 1, P.add ?? 0.5, w), D = this.pool.data; D[o] = c.x; D[o + 1] = c.y; D[o + 2] = c.z; D[o + 4] = u.x; D[o + 5] = u.y; D[o + 6] = u.z; D[o + 8] = v.x; D[o + 9] = v.y; D[o + 10] = v.z; D[o + 12] = vel ? vel.x : 0; D[o + 13] = vel ? vel.y : 0; D[o + 14] = vel ? vel.z : 0; D[o + 24] = 2; D[o + 25] = r; D[o + 26] = a0; D[o + 27] = a1; D[o + 28] = P.grow ?? 0.4; D[o + 29] = P.tail ?? 0.4; D[o + 30] = w; D[o + 31] = spin; return this.i; }
  moveArc(i, gen, c, u, v) { if (this.pool.gen[i] !== gen) return; const o = i * this.pool.F, D = this.pool.data; D[o] = c.x; D[o + 1] = c.y; D[o + 2] = c.z; D[o + 4] = u.x; D[o + 5] = u.y; D[o + 6] = u.z; D[o + 8] = v.x; D[o + 9] = v.y; D[o + 10] = v.z; this.pool.mark(i); }
  setCurve(i, gen, a, b, c, d) { if (this.pool.gen[i] !== gen) return; const o = i * this.pool.F, D = this.pool.data; D[o] = a.x; D[o + 1] = a.y; D[o + 2] = a.z; D[o + 4] = b.x; D[o + 5] = b.y; D[o + 6] = b.z; D[o + 8] = c.x; D[o + 9] = c.y; D[o + 10] = c.z; D[o + 12] = d.x; D[o + 13] = d.y; D[o + 14] = d.z; this.pool.mark(i); }
  /** a curve that lives as long as somebody calls this every frame: it draws itself back when the calls stop. returns [index, generation] */
  hold(q, P, a, b, c, d, w) { const p = this.pool, now = this.fx.time; if (!q || p.gen[q[0]] !== q[1] || p.end[q[0]] < now) { const i = this.curve(P, a, b, c, d, 0.5, 0, 1, w); if (q) { q[0] = i; q[1] = p.gen[i]; return q; } return [i, p.gen[i]]; } const i = q[0], o = i * p.F, D = p.data; this.setCurve(i, q[1], a, b, c, d); D[o + 3] = now - 0.004; D[o + 11] = w; p.end[i] = now + 0.5; if (p.last < now + 0.5) p.last = now + 0.5; return q; }
  /** end early in t seconds, fading */
  finish(i, gen, t = 0.18) { const p = this.pool; if (p.gen[i] !== gen) return; const o = i * p.F, D = p.data, now = this.fx.time, age = Math.max(0, now - D[o + 3]), life = age + t; if (life >= D[o + 7]) return; D[o + 28] = 0; if (D[o + 29] < 1) D[o + 29] = Math.min(0.97, age / life); D[o + 7] = life; p.end[i] = now + t; p.mark(i); }
  dispose() { this.pool.dispose(); this.base.dispose(); }
}

// ---------- trails: a strip through the last positions of something that moves
const N = 26;
const TVS = /* glsl */`
attribute vec4 aP,aT; attribute vec4 aA,aB; varying vec2 vQ; varying vec4 vA,vB,vT; varying float vSt; // pos side | tangent width | colA style+seed | colB add ; position = t, metres, fade
void main(){ vec3 p=aP.xyz; vec3 s=cross(normalize(aT.xyz+vec3(1e-5)),normalize(cameraPosition-p)); float l=length(s); s=l>.02?s/l:vec3(0.); p+=s*aP.w*aT.w; vQ=vec2(position.y,aP.w); vA=vec4(aA.rgb,position.z); vB=aB; vT=vec4(position.x,position.x*.7,2.,-1.); vSt=aA.w; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
export class Trails {
  constructor(fx, parent, max = 14) {
    this.fx = fx; this.max = max; const V = max * N * 2; this.g = new THREE.BufferGeometry(); this.A = {}; for (const [k, s] of [['position', 3], ['aP', 4], ['aT', 4], ['aA', 4], ['aB', 4]]) { const at = new THREE.BufferAttribute(new Float32Array(V * s), s); at.setUsage(THREE.DynamicDrawUsage); this.g.setAttribute(k, at); this.A[k] = at; }
    const ix = []; for (let q = 0; q < max; q++) for (let i = 0; i < N - 1; i++) { const a = (q * N + i) * 2; ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } this.g.setIndex(ix); this.g.setDrawRange(0, 0);
    this.mesh = new THREE.Mesh(this.g, material(TVS, FS)); this.mesh.frustumCulled = false; this.mesh.renderOrder = 22; this.mesh.name = 'fx-trails'; this.mesh.matrixAutoUpdate = false; parent.add(this.mesh);
    this.list = []; for (let i = 0; i < max; i++) this.list.push({ i, on: false, h: new Float32Array(N * 4), n: 0, src: null, off: null, fade: 1 }); this.v = new THREE.Vector3(); this.used = 0; this.S = new Float32Array(N * 4);
  }
  /** src: Object3D or anything with x y z, or a function(out). returns stop() */
  add(src, P, width, time) { let t = this.list.find((q) => !q.on); if (!t) t = this.list.reduce((a, b) => (a.born < b.born ? a : b)); t.on = true; t.stop = false; t.src = src; t.w = width; t.time = time; t.P = P; t.n = 0; t.len = 0; t.fade = 1; t.born = this.fx.time; t.seed = 0.02 + Math.random() * 0.93; t.gen = (t.gen || 0) + 1; const g = t.gen; return () => { if (t.gen === g) t.stop = true; }; }
  update(dt) {
    let any = 0; const A = this.A, v = this.v, now = this.fx.time;
    for (const t of this.list) {
      if (!t.on) continue; const h = t.h;
      if (!t.stop) { const s = t.src; if (typeof s === 'function') s(v); else if (s.isObject3D) { if (!s.parent) t.stop = true; s.getWorldPosition(v); } else v.copy(s);
        if (!Number.isFinite(v.x)) v.set(h[0], h[1], h[2]); const step = (t.time / (N - 2)); if (!t.n) { h[0] = v.x; h[1] = v.y; h[2] = v.z; h[3] = now; t.n = 1; }
        if (t.n < 2 || now - h[7] >= step) { h.copyWithin(4, 0, (N - 1) * 4); t.n = Math.min(N, t.n + 1); } h[0] = v.x; h[1] = v.y; h[2] = v.z; h[3] = now; }
      while (t.n > 1 && now - h[(t.n - 1) * 4 + 3] > t.time) t.n--; if (t.n < 2) { if (t.stop) { t.on = false; t.src = null; } continue; }
      const S = this.S, m = t.n - 1; for (let i = 0; i < N; i++) { const q = i / (N - 1) * m, k = Math.min(m - 1, Math.floor(q)), e = q - k, p0 = Math.max(0, k - 1) * 4, p1 = k * 4, p2 = p1 + 4, p3 = Math.min(m, k + 2) * 4, e2 = e * e, e3 = e2 * e; for (let j = 0; j < 3; j++) { const A0 = h[p0 + j], B0 = h[p1 + j], C0 = h[p2 + j], D0 = h[p3 + j]; S[i * 4 + j] = 0.5 * (2 * B0 + (C0 - A0) * e + (2 * A0 - 5 * B0 + 4 * C0 - D0) * e2 + (3 * B0 - A0 - 3 * C0 + D0) * e3); } S[i * 4 + 3] = h[p1 + 3] + (h[p2 + 3] - h[p1 + 3]) * e; }
      let met = 0; const o0 = any * N * 2; const P = t.P;
      for (let i = 0; i < N; i++) { const o = i * 4, pa = Math.max(0, i - 1) * 4, pb = Math.min(N - 1, i + 1) * 4, age = Math.min(1, (now - S[o + 3]) / t.time); if (i) met += Math.hypot(S[o] - S[o - 4], S[o + 1] - S[o - 3], S[o + 2] - S[o - 2]);
        const w = t.w * Math.pow(Math.max(0, 1 - age), P.widen ? 0.3 : 0.75) * (P.widen ? 0.4 + age : 1) * Math.sin(Math.min(1, (i + 0.8) / 6) * 1.5708) * Math.sin(Math.min(1, (N - 1 - i) / 14) * 1.5708), a = (i === N - 1 ? 0 : 1 - age * age) * (P.alpha ?? 1);
        for (let s = 0; s < 2; s++) { const q = o0 + i * 2 + s; A.position.setXYZ(q, age, met - now * 2 % 1000, a); A.aP.setXYZW(q, S[o], S[o + 1], S[o + 2], s ? 1 : -1); A.aT.setXYZW(q, S[pa] - S[pb], S[pa + 1] - S[pb + 1], S[pa + 2] - S[pb + 2], w); A.aA.setXYZW(q, P.a[0], P.a[1], P.a[2], P.st + t.seed); A.aB.setXYZW(q, P.b[0], P.b[1], P.b[2], P.add ?? 0.5); } }
      any++;
    }
    this.used = any; this.g.setDrawRange(0, any * (N - 1) * 6); if (any) for (const k in A) { A[k].clearUpdateRanges(); A[k].addUpdateRange(0, any * N * 2 * A[k].itemSize); A[k].needsUpdate = true; }
  }
  dispose() { this.mesh.removeFromParent(); this.g.dispose(); this.mesh.material.dispose(); }
}
