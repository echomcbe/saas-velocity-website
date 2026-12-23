// Flat particles that always face the camera: sparks, smoke, leaves, bubbles, runes... Movement is worked out on the graphics card from the birth values.
import * as THREE from 'three';
import { Pool, material, quad, U, paceOf, manyOf, footOf, tallOf } from './gpu.js';

const VS = /* glsl */`
uniform vec4 uFo[2]; // the middles of the two fighters as the camera sees them, and how far they reach
attribute vec4 i0,i1,i2,i3,i4,i5,i6,i7; // pos birth | vel life | size0 size1 rot spin | gravity drag turb stretch | tile add erode floor | colA alpha | colB fade+distort | centre xz omega pull
varying vec2 vUv; varying vec4 vA,vB,vM,vS; 
float sd;
vec3 P(float t){ float d=max(i3.y,.001); float e=(1.-exp(-d*t))/d; vec3 p=i0.xyz+i1.xyz*e; p.y+=i3.x*(t-e)/d; if(i7.z!=0.||i7.w!=0.){ vec2 q=p.xz-i7.xy; q=rot(i7.z*(t<1.?t:1.+(t-1.)*.8))*q*exp(-i7.w*t); p.xz=i7.xy+q; }
  if(i3.z>0.){ vec3 s=i0.xyz*1.3+sd*7.; float k=i3.z*min(t*1.6,1.); p+=k*vec3(sin(s.y+t*2.3+sd*9.)+.5*sin(t*4.7+s.x),.6*sin(s.x*1.7+t*2.9),sin(s.z+t*2.6+sd*4.)+.5*cos(t*5.1+s.y)); } return p; }
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } sd=fract(i0.w*7.13+i2.z*.37+i0.x*1.7);
  vec3 p=P(age); float sz=mix(i2.x,i2.y,1.-pow(1.-u,1.8)); if(i4.w>-9e3&&i3.x<0.) p.y=max(p.y,i4.w+sz*.3);
  vec4 mv=viewMatrix*vec4(p,1.); vec2 q=position.xy; float a=i2.z+i2.w*age; 
  if(i3.w!=0.){ vec3 v=(P(age+.02)-p)/.02; vec2 d=(mat3(viewMatrix)*v).xy; float l=length(d); vec2 up=l>.001?d/l:vec2(0.,1.); vec2 k=vec2(1.,1.+min(abs(i3.w)*l,7.)); if(i3.w<0.) up=-up; q*=k; q=vec2(q.x*up.y+q.y*up.x,-q.x*up.x+q.y*up.y); } else q=rot(-a)*q;
  float ff=1.; if(i4.y<.15&&i4.z>.2) for(int j=0;j<2;j++){ vec4 g=uFo[j]; if(g.w<=0.||mv.z<g.z+.1*g.w) continue; float z=max(.2,-mv.z),R=g.w/-g.z+.5*sz/z; ff=min(ff,1.-.5*smoothstep(1.3*R,.65*R,length(mv.xy/z-g.xy/-g.z))); }
  mv.xy+=q*sz; gl_Position=projectionMatrix*mv; vUv=position.xy*.5+.5; float fi=fract(i6.w); vA=vec4(i5.rgb,i5.a*smoothstep(0.,fi+.001,u)*(1.-smoothstep(i4.z>.01?.5:.62,1.,u))*ff*smoothstep(.35,1.1+.8*sz,-mv.z)); vB=vec4(i6.rgb,floor(i6.w)*.1); vM=vec4(i4.xyz,u); vS=vec4(sd,(i4.w>-9e3)?p.y+q.y*sz-i4.w:9.,sz,0.); }`;
const FS = /* glsl */`
varying vec2 vUv; varying vec4 vA,vB,vM,vS;
void main(){ vec2 uv=vUv; if(vB.w>0.){ vec2 n=nz(vUv*.3+vec2(vS.x,vS.x*3.7-uT*.42)).ra-.5; uv+=n*vB.w*(.15+.85*uv.y)*.5; uv=clamp(uv,.02,.98); }
  float ti=floor(vM.x+.5); vec4 t=texture2D(uSpr,(vec2(mod(ti,8.),floor(ti/8.))+uv)/8.); float u=vM.w; float k=1.; if(vM.z>.01){ float th=smoothstep(.12,1.,u)*vM.z*1.25-.08; k=smoothstep(th,th+.3,t.b); }
  float a=t.r*k*vA.a*smoothstep(-.02,min(.3,vS.z*.55),vS.y); float glow=smoothstep(0.,.3,vM.y); vec3 c=mix(vA.rgb,vB.rgb,clamp(t.g*(1.15-u*.6),0.,1.)); c*=mix((.34+.8*t.a)*lit(),vec3(1.),glow); put(c,a,vM.y); }`;

const r = (a) => (typeof a === 'number' ? a : a[0] + Math.random() * (a[1] - a[0]));
/** Presets (made once in kits.js) describe a spray:
 *  {tile|[tiles], n, shape, life, size, grow, speed, up, g, drag, turb, stretch, add, erode, fade, distort, a:[rgb], b:[rgb], alpha, spin, omega, pull, R, flat, spread} */
export class Sprites {
  constructor(fx, parent, cap) { this.fx = fx; this.fo = { value: [new THREE.Vector4(), new THREE.Vector4()] }; this.pool = new Pool(parent, quad(), 8, cap, material(VS, FS, { uniforms: { uFo: this.fo } }), { order: 24, ring: true, name: 'sprites' }); }
  /** smoke and dust are only half as thick in front of the two that fight */
  face(d, cam) { for (let i = 0; i < 2; i++) { const g = this.fo.value[i], q = d && cam && (i ? d.b : d.a); g.w = 0; if (!q?.pos) continue; const h = tallOf(q); g.set(q.pos.x, footOf(q) + h * 0.55, q.pos.z, 1).applyMatrix4(cam.matrixWorldInverse); g.w = g.z < -0.3 ? Math.max(h * 0.6, (q.radius || 0) * 1.1) : 0; } }
  /** shape: sphere, up, cone (along dir), disc (flat outwards), ring (on a circle of R, outwards), gather (from R inwards), column (in a cylinder of R), line (from pos to dir as an end point) */
  spray(P, x, y, z, n, k = 1, dir = null, R = 0, delay = 0, floor = null) {
    const now = this.fx.time, pool = this.pool, D = pool.data; const gat = P.shape === 'gather', sl = gat ? 1 : paceOf(k), big = gat ? (R > 1.7 ? Math.pow(R / 1.7, 0.7) : R > 0 && R < 0.7 ? Math.pow(R / 0.7, 0.7) : 1) : k > 1.5 ? 1.5 * Math.pow(k / 1.5, 0.88) : k; /* a giant's sparks are larger, more and slower */ n = Math.max(1, Math.round(n * this.fx.density * manyOf(gat ? big : k))); R = R || (P.R || 0) * k; const fl = floor === null ? (P.g < 0 || P.soft ? this.fx.floorAt(x, y, z) : -1e4) : floor;
    const H = P.dust ? this.fx.frame() : 0; // dust follows the size of the bodies
    for (let q = 0; q < n; q++) {
      const life = r(P.life) * sl, born = now + delay + (P.over ? Math.random() * P.over : 0), i = pool.slot(now, born + life), o = i * pool.F, f = (q + Math.random() * 0.7) / n; let sp = r(P.speed || 0) * k / sl, vx = 0, vy = 0, vz = 0, px = x, py = y, pz = z;
      const a = Math.random() * 6.283, af = f * 6.283, sh = P.shape || 'sphere';
      if (sh === 'sphere') { const c = Math.random() * 2 - 1, s = Math.sqrt(1 - c * c); vx = Math.cos(a) * s; vy = c * (P.flat ?? 1); vz = Math.sin(a) * s; if (R) { px += vx * R; py += vy * R; pz += vz * R; } }
      else if (sh === 'up') { const s = Math.sqrt(Math.random()) * (P.spread ?? 0.4); vx = Math.cos(a) * s; vy = 1; vz = Math.sin(a) * s; if (R) { const t = Math.sqrt(Math.random()) * R; px += Math.cos(a) * t; pz += Math.sin(a) * t; } }
      else if (sh === 'cone') { const s = P.spread ?? 0.35; vx = dir.x + (Math.random() - 0.5) * 2 * s; vy = dir.y + (Math.random() - 0.5) * 2 * s; vz = dir.z + (Math.random() - 0.5) * 2 * s; if (R) { px += (Math.random() - 0.5) * 2 * R; py += (Math.random() - 0.5) * 2 * R; pz += (Math.random() - 0.5) * 2 * R; } }
      else if (sh === 'disc' || sh === 'ring') { vx = Math.cos(af); vz = Math.sin(af); vy = P.up2 ? P.up2 * Math.random() : 0; if (R) { px += vx * R; pz += vz * R; } }
      else if (sh === 'gather') { const c = Math.random() * 1.6 - 0.6, s = Math.sqrt(Math.max(0, 1 - c * c)); const rr = (R || k) * (0.75 + Math.random() * 0.5); vx = Math.cos(a) * s; vy = c; vz = Math.sin(a) * s; px += vx * rr; py += vy * rr; pz += vz * rr; sp = -rr / life * 1.05; }
      else if (sh === 'column') { const t = Math.sqrt(Math.random()) * (R || k); px += Math.cos(a) * t; pz += Math.sin(a) * t; py += Math.random() * (P.h || 0) * k; vy = 1; }
      else if (sh === 'line') { px += (dir.x - x) * f; py += (dir.y - y) * f; pz += (dir.z - z) * f; const c = Math.random() * 2 - 1, s = Math.sqrt(1 - c * c); vx = Math.cos(a) * s; vy = c; vz = Math.sin(a) * s; if (R) { px += vx * R; py += vy * R; pz += vz * R; } }
      vx *= sp; vy = (vy * sp + r(P.up || 0) * k / sl) * (H ? Math.min(1, H / 2.4) : 1); vz *= sp; const gr = r(P.grow ?? 1), s0 = H ? Math.min(r(P.size) * big, 0.4 * H / gr) : r(P.size) * (P.fixed ? 1 : big), dr = (P.drag || 0) / sl;
      D[o] = px; D[o + 1] = py; D[o + 2] = pz; D[o + 3] = born; D[o + 4] = vx; D[o + 5] = vy; D[o + 6] = vz; D[o + 7] = life;
      D[o + 8] = s0; D[o + 9] = s0 * gr; D[o + 10] = P.rot === undefined ? a : P.rot + (Math.random() - 0.5) * (P.rotv || 0); D[o + 11] = P.spin ? (Math.random() < 0.5 ? -1 : 1) * r(P.spin) : 0;
      D[o + 12] = r(P.g || 0); D[o + 13] = dr; D[o + 14] = (P.turb || 0) * k; D[o + 15] = P.stretch || 0;
      D[o + 16] = Array.isArray(P.tile) ? P.tile[(Math.random() * P.tile.length) | 0] : P.tile; D[o + 17] = P.add || 0; D[o + 18] = P.erode || 0; D[o + 19] = fl;
      const m = P.vary ? 1 - Math.random() * P.vary : 1; D[o + 20] = P.a[0] * m; D[o + 21] = P.a[1] * m; D[o + 22] = P.a[2] * m; D[o + 23] = P.alpha ?? 1; const bb = P.b || P.a; D[o + 24] = bb[0] * m; D[o + 25] = bb[1] * m; D[o + 26] = bb[2] * m; D[o + 27] = Math.min(0.99, P.fade ?? 0.08) + Math.floor((P.distort || 0) * 10);
      D[o + 28] = x; D[o + 29] = z; D[o + 30] = P.omega ? r(P.omega) : 0; D[o + 31] = P.pull || 0;
    }
  }
}
