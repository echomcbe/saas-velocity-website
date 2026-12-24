// Solid little things with real light on them: rocks, crystals, slabs, leaves, petals, feathers, drops, thorns, mushrooms, stars, moon slices, bolts, small rings.
// They fly, bounce and come to rest, grow out of the ground, circle, or fall and stick.
import * as THREE from 'three';
import { Pool, material, paceOf, manyOf } from './gpu.js';

const VS = /* glsl */`
attribute float aG; attribute vec4 i0,i1,i2,i3,i4,i5,i6,i7; // pos birth | vel life | scale mode | quat | spin gravity | colA floor | colB emit | centre xz omega pull
varying vec3 vN,vP,vL; varying vec4 vA,vB; varying float vG,vU;
vec3 qr(vec4 q,vec3 v){ return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v); }
void main(){ float age=uT-i0.w,life=i1.w,u=age/life; if(age<0.||u>=1.){ gl_Position=GONE; return; }
  vec3 p=i0.xyz,l=position*i2.xyz,n=normalize(normal/max(i2.xyz,vec3(.001))); float mode=i2.w; vec4 q=i3; vec3 sp=i4.xyz; float tt=age;
  if(mode>.5&&mode<1.5){ // grow from the ground: i7 = grow time, sink time, delay between, tilt wobble
    float g=back(age/i7.x),s=smoothstep(life-i7.y,life,age); l.y*=g; l.xz*=mix(.35,1.,min(g,1.))*(1.-s*.35); l=qr(q,l); n=qr(q,n); p.y-=s*i2.y*1.15; p+=l; }
  else { l.y-=(mode>2.5&&mode<3.5)?0.:.5*i2.y; float g=i4.w,fl=i5.w; vec3 v=i1.xyz;
    if(g<0.&&fl>-9e3){ float lift=(mode>2.5&&mode<3.5)?0.:min(i2.x,i2.y)*.35; float y0=p.y-fl-lift; float th=(-v.y-sqrt(max(v.y*v.y-2.*g*y0,0.)))/g; if(age<th||y0<0.){ p+=v*age; p.y+=.5*g*age*age; } else if(mode>2.5&&mode<3.5){ p+=v*th; p.y=fl; tt=0.; } else { float b=age-th,vy=-(v.y+g*th)*.34; float t2=-2.*vy/g; float bb=min(b,t2); p+=v*th; p.xz+=v.xz*.45*bb; p.y=fl+lift+vy*bb+.5*g*bb*bb; tt=th+bb*.7; } }
    else { p+=v*age; p.y+=.5*g*age*age; if(i7.z!=0.||i7.w!=0.){ vec2 c=p.xz-i7.xy; p.xz=i7.xy+rot(i7.z*age)*c*exp(-i7.w*age); } }
    float sl=length(sp); if(sl>.001){ vec3 ax=sp/sl; float a=sl*tt*.5; vec4 r=vec4(ax*sin(a),cos(a)); l=qr(r,l); n=qr(r,n); } l=qr(q,l); n=qr(q,n);
    float s=smoothstep(0.,.06,u)*(1.-smoothstep(.72,1.,u)); if(mode>1.5&&mode<2.5) s=smoothstep(0.,.12,u)*(1.-smoothstep(.8,1.,u)); if(mode>3.5) s=back(age*7.); p+=l*s; }
  vN=n; vP=p; vL=position; vA=vec4(i5.rgb,fract(i0.w*3.1+i0.x)); vB=i6; vG=aG; vU=u; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = /* glsl */`
uniform int uLook; varying vec3 vN,vP,vL; varying vec4 vA,vB; varying float vG,vU;
void main(){ vec3 N=normalize(vN); if(!gl_FrontFacing) N=-N; vec3 V=normalize(cameraPosition-vP),L=uSunD; float nl=dot(N,L),fr=pow(1.-clamp(dot(N,V),0.,1.),3.); vec3 H=normalize(L+V); float sp=pow(max(dot(N,H),0.),uLook==1?60.:36.); vec3 A=vA.rgb,B=vB.rgb,c; float E=vB.a; vec3 sky=uAmbC*(.72+.28*N.y);
  if(uLook==0){ float n=nz(vL.xy*.7+vL.z*.31+vA.a).r; c=mix(A,B,vG*.35+n*.3)*(sky+uSunC*max(nl,0.)*.8); float cr=smoothstep(.09,.0,abs(nz(vL.xz*.45+vL.y*.3+vA.a).a-.5)); float ms=step(9.,E); c+=B*(E-10.*ms)*cr*(1.-vU); float n2=nz(vL.xz*2.1+vL.y*1.3+vA.a*1.7).g,mo=ms*smoothstep(.52,.86,N.y*.8+1.1*(n-.5)+.5*(n2-.5)+.2*smoothstep(.72,1.,vL.y)*step(0.,N.y)); c=mix(c,mix(vec3(.018,.048,.010),vec3(.105,.165,.034),clamp(n*.5+n2*.6,0.,1.))*(sky+uSunC*(.35+.65*max(nl,0.))),mo); }            // stone, glowing seams if E > 0; E from 10 on: E - 10 and moss on what looks up
  else if(uLook==1){ vec3 a=mix(A,B,clamp(.18+vG*.5+fr*.7+nl*.22,0.,1.)); c=a*(sky*.9+uSunC*(.35+.5*max(nl,0.)))*(.55+.45*E+.25)+B*fr*.55+uSunC*sp*.7+A*E*.35; }                              // crystal
  else if(uLook==2){ vec3 a=mix(A,B,vG); c=a*(sky+uSunC*(.3+.6*abs(nl)))+A*.12*uSunC*max(-nl,0.)+B*E*.4*vG; }                                                                              // leaf, petal, feather: light shines through
  else if(uLook==3){ vec3 a=mix(A,B,clamp(fr*.9+vG*.25,0.,1.)); c=a*(sky+uSunC*(.25+.6*max(nl,0.)))+uSunC*sp*.9+B*fr*.35+A*E*.4; }                                                             // drops, caps: glossy
  else { vec3 a=mix(A,B,clamp(vG*.6+fr*.6+.2*max(nl,0.),0.,1.)); c=a*(.55+.35*uSunC*max(nl,0.)+E*1.1); }                                                                                      // glowing shapes
  #if defined(TONE_MAPPING)
  c=toneMapping(c);
  #endif
  gl_FragColor=linearToOutputTexel(vec4(max(c,0.),1.)); }`;

// ---------- shapes. y runs 0..1 (or centred for round ones), aG = paint gradient
const V3 = THREE.Vector3; const h = (n) => { const s = Math.sin(n * 127.1 + 3.7) * 43758.5453; return s - Math.floor(s); };
function build(tris, g, smooth) { // tris: array of V3 triples, g: function(point) -> gradient
  const p = [], a = []; for (const v of tris) { p.push(v.x, v.y, v.z); a.push(g(v)); } let geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); geo.setAttribute('aG', new THREE.Float32BufferAttribute(a, 1)); geo.computeVertexNormals();
  if (smooth) { const m = new Map(), P = geo.attributes.position, N = geo.attributes.normal, key = (i) => `${P.getX(i).toFixed(3)},${P.getY(i).toFixed(3)},${P.getZ(i).toFixed(3)}`; for (let i = 0; i < P.count; i++) { const k = key(i), v = m.get(k) || new V3(); v.add(new V3().fromBufferAttribute(N, i)); m.set(k, v); } for (let i = 0; i < P.count; i++) { const v = m.get(key(i)); const l = v.length() || 1; N.setXYZ(i, v.x / l, v.y / l, v.z / l); } }
  return geo;
}
const lathe = (prof, n, g, smooth = true, twist = 0) => { const t = [], pt = (i, j) => { const [r, y] = prof[j], a = (i / n) * 6.28318 + twist * j; return new V3(Math.cos(a) * r, y, Math.sin(a) * r); }; for (let j = 0; j < prof.length - 1; j++) for (let i = 0; i < n; i++) { const a = pt(i, j), b = pt(i + 1, j), c = pt(i, j + 1), d = pt(i + 1, j + 1); if (prof[j][0] > 1e-4) t.push(a, c, b); if (prof[j + 1][0] > 1e-4) t.push(b, c, d); } return build(t, g, smooth); };
const sheet = (wf, bend, cup, g, nx = 2, ny = 7) => { const t = [], pt = (i, j) => { const y = j / ny, s = (i / nx) * 2 - 1, w = wf(y); return new V3(s * w, y, bend(y) + Math.abs(s) * cup * w); }; for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = pt(i, j), b = pt(i + 1, j), c = pt(i, j + 1), d = pt(i + 1, j + 1); t.push(a, b, c, b, d, c); } return build(t, g, false); };
const extrude = (pts, d, g) => { const n = pts.length, cx = pts.reduce((s, p) => s + p[0], 0) / n, cy = pts.reduce((s, p) => s + p[1], 0) / n, t = []; for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; for (const s of [1, -1]) { const A = new V3(a[0], a[1], 0), B = new V3(b[0], b[1], 0), C = new V3(cx, cy, d * s); s > 0 ? t.push(A, B, C) : t.push(B, A, C); } } return build(t, g, false); };
const strip = (n, f, d, g) => { const t = []; for (let i = 0; i < n; i++) { const [a, b, m] = f(i / n), [c, e, q] = f((i + 1) / n); for (const s of [1, -1]) { const A = new V3(a[0], a[1], 0), B = new V3(b[0], b[1], 0), M = new V3(m[0], m[1], d * s), C = new V3(c[0], c[1], 0), E = new V3(e[0], e[1], 0), Q = new V3(q[0], q[1], d * s); if (s > 0) t.push(A, C, M, C, Q, M, M, Q, B, Q, E, B); else t.push(C, A, M, Q, C, M, Q, M, B, E, Q, B); } } return build(t, g, false); };
const SHAPES = {
  rock() { const g = new THREE.IcosahedronGeometry(0.5, 1), P = g.attributes.position, t = []; for (let i = 0; i < P.count; i++) { const v = new V3().fromBufferAttribute(P, i), k = Math.round(v.x * 50) * 3.1 + Math.round(v.y * 50) * 7.7 + Math.round(v.z * 50) * 13.3; v.multiplyScalar(0.72 + 0.46 * h(k)); v.y = v.y * 0.86 + 0.5; t.push(v); } return build(t, (v) => v.y, false); },
  slab() { const c = (x, y, z) => new V3(x * (0.5 - y * 0.1) + (h(x * 3 + y * 5 + z * 7) - 0.5) * 0.12, y + (y > 0.5 ? (x * 0.16 + (h(x + z * 2.3) - 0.5) * 0.2) : 0), z * (0.3 - y * 0.06) + (h(x * 9 + y + z * 4) - 0.5) * 0.08); const t = [], f = (a, b, cc, d) => t.push(a, b, cc, a, cc, d); const L = [0, 0.55, 1]; for (let k = 0; k < 2; k++) { const y0 = L[k], y1 = L[k + 1]; f(c(-1, y0, 1), c(1, y0, 1), c(1, y1, 1), c(-1, y1, 1)); f(c(1, y0, -1), c(-1, y0, -1), c(-1, y1, -1), c(1, y1, -1)); f(c(1, y0, 1), c(1, y0, -1), c(1, y1, -1), c(1, y1, 1)); f(c(-1, y0, -1), c(-1, y0, 1), c(-1, y1, 1), c(-1, y1, -1)); } f(c(-1, 1, 1), c(1, 1, 1), c(1, 1, -1), c(-1, 1, -1)); return build(t, (v) => v.y * v.y, false); },
  shard: () => lathe([[0.16, 0], [0.24, 0.12], [0.19, 0.72], [0, 1]], 6, (v) => v.y, false, 0.05),
  /** a broken plate of rock: thin, pointed, with sharp edges and a ridge */
  plate() { const P = [[-0.5, 0], [-0.44, 0.40], [-0.20, 0.66], [-0.04, 1.0], [0.16, 0.82], [0.30, 0.52], [0.52, 0.30], [0.5, 0]], t = []; const th = (y) => 0.15 * (1 - y) + 0.03, F = P.map(([x, y]) => new V3(x, y, th(y))), B = P.map(([x, y]) => new V3(x * 0.94, y * 0.97, -th(y))), c = new V3(-0.06, 0.42, 0.26), c2 = new V3(0.05, 0.36, -0.24); for (let i = 0; i < P.length; i++) { const j = (i + 1) % P.length; t.push(F[j], F[i], c, B[i], B[j], c2, F[i], F[j], B[i], F[j], B[j], B[i]); } return build(t, (v) => Math.min(1, v.y * 0.75 + (Math.abs(v.z) > 0.2 ? 0.35 : 0)), false); },
  spike: () => lathe([[0.26, 0], [0.2, 0.25], [0.12, 0.6], [0, 1]], 5, (v) => v.y, false, 0.22),
  leaf: () => sheet((y) => 0.3 * Math.pow(Math.max(Math.sin(Math.PI * Math.pow(y, 0.8)), 0), 0.85) + 0.012, (y) => -0.28 * (y - 0.5) * (y - 0.5) * 2, 0.35, (v) => 1 - Math.min(1, Math.abs(v.x) * 5), 2, 7),
  petal: () => sheet((y) => 0.44 * Math.pow(Math.max(Math.sin(Math.PI * 0.5 * Math.min(y * 1.36, 1.75)), 0), 0.9) * Math.sqrt(Math.max(1 - Math.pow(y, 8), 0.02)) + 0.01, (y) => 0.34 * y * y - 0.1, 0.45, (v) => Math.pow(1 - v.y, 1.6), 4, 6),
  feather: () => sheet((y) => (y < 0.16 ? 0.014 : 0.15 * Math.pow(Math.sin(Math.PI * Math.pow((y - 0.14) / 0.87, 0.65)), 0.8) + 0.004) * (1 + 0.16 * Math.sin(y * 40)), (y) => 0.3 * (y - 0.3) * (y - 0.3), 0.25, (v) => 1 - Math.min(1, Math.abs(v.x) * 9) * 0.8, 2, 14),
  drop: () => lathe([[0, 0], [0.17, 0.05], [0.28, 0.17], [0.3, 0.32], [0.24, 0.5], [0.12, 0.74], [0, 1]], 9, (v) => v.y),
  cap: () => lathe([[0.1, 0], [0.075, 0.35], [0.09, 0.56], [0.42, 0.5], [0.46, 0.6], [0.36, 0.82], [0.18, 0.96], [0, 1]], 11, (v) => (v.y < 0.55 && Math.hypot(v.x, v.z) < 0.2 ? 1 : 0.15 + 0.5 * v.y * v.y)),
  thorn() { const g = lathe([[0, -0.10], [0.15, -0.05], [0.23, 0.07], [0.21, 0.24], [0.15, 0.5], [0.07, 0.8], [0, 1]], 7, (v) => v.y), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setX(i, P.getX(i) + 0.30 * P.getY(i) * P.getY(i) - 0.07); g.computeVertexNormals(); return g; },
  fork: () => extrude([[0.22, 0], [0.05, 0.44], [0.24, 0.4], [-0.12, 1], [-0.03, 0.54], [-0.24, 0.58], [0.02, 0]], 0.06, (v) => (v.z ? 1 : 0.2)),
  prism: () => lathe([[0, 0], [0.34, 0.42], [0, 1]], 4, (v) => Math.abs(v.y - 0.42) * 1.4, false),
  star() { const p = []; for (let i = 0; i < 10; i++) { const r = i % 2 ? 0.23 : 0.5, a = (i / 10) * 6.28318 + Math.PI / 2; p.push([Math.cos(a) * r, Math.sin(a) * r + 0.5]); } return extrude(p, 0.13, (v) => (v.z ? 1 : 0.15)); },
  moon: () => strip(14, (t) => { const a = -2.1 + t * 4.2, w = 0.24 * Math.sin(Math.PI * t) + 0.002, c = [Math.cos(a), Math.sin(a)]; return [[c[0] * 0.5, c[1] * 0.5 + 0.5], [c[0] * (0.5 - w) , c[1] * (0.5 - w) + 0.5], [c[0] * (0.5 - w * 0.35), c[1] * (0.5 - w * 0.35) + 0.5]]; }, 0.05, (v) => (v.z ? 0.35 : Math.hypot(v.x, v.y - 0.5) > 0.49 ? 1 : 0)),
  bolt: () => extrude([[0.02, 1], [-0.24, 0.42], [-0.03, 0.46], [-0.12, 0], [0.24, 0.6], [0.05, 0.56], [0.22, 1]], 0.06, (v) => (v.z ? 1 : 0.2)),
  hoop() { const t = [], pt = (i, j) => { const a = (i / 22) * 6.28318, b = (j / 6) * 6.28318, r = 0.42 + 0.08 * Math.cos(b); return new V3(Math.cos(a) * r, 0.5 + Math.sin(a) * r, 0.08 * Math.sin(b)); }; for (let i = 0; i < 22; i++) for (let j = 0; j < 6; j++) t.push(pt(i, j), pt(i + 1, j), pt(i, j + 1), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)); return build(t, (v) => Math.min(1, Math.abs(v.z) * 12), true); },
};
const LOOK = { rock: 0, slab: 0, plate: 0, shard: 1, prism: 1, spike: 1, leaf: 2, petal: 2, feather: 2, drop: 3, cap: 3, star: 4, moon: 4, bolt: 4, hoop: 4, thorn: 4, fork: 4 };
const CAP = { rock: 120, slab: 90, plate: 90, shard: 150, leaf: 170, petal: 150, feather: 90, drop: 130, spike: 90, cap: 40, prism: 70, star: 70, moon: 50, bolt: 50, hoop: 40, thorn: 40, fork: 30 };

const r = (a) => (typeof a === 'number' ? a : a[0] + Math.random() * (a[1] - a[0])), Q = new THREE.Quaternion(), UP = new V3(0, 1, 0), D3 = new V3(), E = new THREE.Euler(), Q2 = new THREE.Quaternion();
export class Debris {
  constructor(fx, parent, k) { this.fx = fx; this.pools = {}; this.base = {}; for (const n of Object.keys(SHAPES)) { const geo = (this.base[n] = SHAPES[n]()); this.pools[n] = new Pool(parent, geo, 8, Math.round(CAP[n] * k), material(VS, FS, { opaque: true, uniforms: { uLook: { value: LOOK[n] } } }), { order: 0, name: n }); this.pools[n].geo.index = null; } }
  /** low-level: one piece. Returns its slot. mode 0 fly and bounce, 1 grow, 2 circle, 3 fall and stick */
  one(P, px, py, pz, vx, vy, vz, life, sx, sy, sz, q, delay, floor, cx = 0, cz = 0, om = 0, pull = 0, mode = P.mode || 0) {
    const now = this.fx.time, pool = this.pools[P.geo], i = pool.slot(now, now + delay + life), o = i * pool.F, D = pool.data, m = P.vary ? 1 - Math.random() * P.vary : 1;
    D[o] = px; D[o + 1] = py; D[o + 2] = pz; D[o + 3] = now + delay; D[o + 4] = vx; D[o + 5] = vy; D[o + 6] = vz; D[o + 7] = life; D[o + 8] = sx; D[o + 9] = sy; D[o + 10] = sz; D[o + 11] = mode; D[o + 12] = q.x; D[o + 13] = q.y; D[o + 14] = q.z; D[o + 15] = q.w;
    const sp = P.spin ? r(P.spin) : 0; let ax = Math.random() - 0.5, ay = Math.random() - 0.5, az = Math.random() - 0.5; const al = Math.hypot(ax, ay, az) || 1; ax /= al; ay /= al; az /= al; if (P.axis) { ax = P.axis[0]; ay = P.axis[1]; az = P.axis[2]; }
    D[o + 16] = ax * sp; D[o + 17] = ay * sp; D[o + 18] = az * sp; D[o + 19] = P.g || 0; D[o + 20] = P.a[0] * m; D[o + 21] = P.a[1] * m; D[o + 22] = P.a[2] * m; D[o + 23] = floor; const b = P.b || P.a; D[o + 24] = b[0] * m; D[o + 25] = b[1] * m; D[o + 26] = b[2] * m; D[o + 27] = P.emit || 0; D[o + 28] = cx; D[o + 29] = cz; D[o + 30] = om; D[o + 31] = pull; return i;
  }
  /** a burst of pieces. shapes as in sprites: sphere, up, cone, disc, ring, circle (orbiting at radius R) */
  spray(P, x, y, z, n, k = 1, dir = null, R = 0, delay = 0) {
    const sl = paceOf(k); n = Math.max(1, Math.round(n * this.fx.density * manyOf(k))); const fl = P.g < 0 ? this.fx.floorAt(x, y, z) : -1e4;
    const body = this.fx.frame(); for (let j = 0; j < n; j++) {
      const a = Math.random() * 6.283, af = ((j + Math.random() * 0.6) / n) * 6.283, sp = r(P.speed || 0) * k / sl, sh = P.shape || 'sphere'; let vx = 0, vy = 0, vz = 0, px = x, py = y, pz = z;
      if (sh === 'sphere') { const c = Math.random() * 2 - 1, s = Math.sqrt(1 - c * c); vx = Math.cos(a) * s; vy = Math.abs(c) * (P.lift ?? 1); vz = Math.sin(a) * s; } else if (sh === 'up') { const s = Math.sqrt(Math.random()) * (P.spread ?? 0.45); vx = Math.cos(a) * s; vy = 1; vz = Math.sin(a) * s; } else if (sh === 'cone') { const s = P.spread ?? 0.3; vx = dir.x + (Math.random() - 0.5) * 2 * s; vy = dir.y + (Math.random() - 0.5) * 2 * s; vz = dir.z + (Math.random() - 0.5) * 2 * s; } else { vx = Math.cos(af); vz = Math.sin(af); vy = P.lift ?? 0; }
      if (R) { if (sh === 'up') { const t = Math.sqrt(Math.random()) * R; px += Math.cos(a) * t; pz += Math.sin(a) * t; } else { px += vx * R; pz += vz * R; if (sh !== 'ring' && sh !== 'circle') py += vy * R; } }
      if (sh === 'circle') { vx = 0; vz = 0; py += Math.random() * (P.h || 0) * k; }
      const s = body ? Math.min(r(P.size) * k, 0.28 * body) : r(P.size) * k, l = P.long ? r(P.long) : 1; if (P.face) { D3.set(vx, vy + 1e-4, vz).normalize(); Q.setFromUnitVectors(UP, D3); } else { E.set(Math.random() * 6.28, Math.random() * 6.28, Math.random() * 6.28); Q.setFromEuler(E); }
      const f2 = P.g < 0 && (sh !== 'sphere' || sp > 0) ? this.fx.floorAt(px + vx * sp * 0.4, y + 0.5, pz + vz * sp * 0.4) : fl;
      this.one(P, px, py, pz, vx * sp, vy * sp + r(P.up || 0) * k / sl, vz * sp, r(P.life) * sl, s, s * l, s, Q, delay + (P.over ? Math.random() * P.over : 0), f2, x, z, P.omega ? r(P.omega) : 0, P.pull || 0, sh === 'circle' ? 2 : P.mode || 0);
    }
  }
  /** something that rises out of the ground at a spot: height, width, lean direction (yaw) and amount */
  grow(P, x, z, y, height, width, yaw, lean, life, delay = 0, rise = 0.22, sink = 0.35, shift = 0) {
    const H = this.fx.frame(); if (H) { const m = Math.min(1, 0.95 * H / height, 0.95 * H / width) * this.fx.clear(x, z, width); height *= m; width *= m; } const fy = this.fx.floorAt(x, y, z); E.set(lean, yaw, 0, 'YXZ'); Q.setFromEuler(E); E.set(0, Math.random() * 6.28, 0); Q2.setFromEuler(E); Q.multiply(Q2); return this.one(P, x, fy - height * (0.06 + shift), z, 0, 0, 0, life, width, height, width * (P.flat || 1), Q, delay, -1e4, rise, sink, 0, 0, 1);
  }
  /** a crown of them: n around a circle, leaning outwards */
  crown(P, x, y, z, R, n, height, width, lean, life, { delay = 0, wave = 0, yaw = 0, arc = 6.2832, jitter = 0.25, sink = 0.35, rise = 0.22 } = {}) {
    n = Math.max(3, Math.round(n * Math.max(0.6, this.fx.density))); const H = this.fx.frame(), m = H ? Math.min(1, (P.geo === 'slab' ? 0.42 : 0.85) * H / Math.max(height, width)) : 1; height *= m; width *= m; // a ring of stones is no higher than the knees of those who fight
    for (let j = 0; j < n; j++) { const a = arc > 6 ? (j / n) * 6.2832 + yaw : yaw + ((j + 0.5) / n - 0.5) * arc, q = 1 + (Math.random() - 0.5) * jitter * 1.4, rr = R * (1 + (Math.random() - 0.5) * jitter), k = 0.7 + Math.random() * 0.55; this.grow(P, x + Math.sin(a) * rr, z + Math.cos(a) * rr, y, height * k, width * q, a, lean * (0.7 + Math.random() * 0.6), life * (0.85 + Math.random() * 0.3), delay + wave * Math.random(), rise, sink); }
  }
  flush(now) { for (const k in this.pools) this.pools[k].flush(now); }
  dispose() { for (const k in this.pools) { this.pools[k].dispose(); this.base[k].dispose(); } }
}
Debris.prototype.move = function (geo, i, gen, x, y, z, q) { const p = this.pools[geo]; if (p.gen[i] !== gen) return false; const o = i * p.F, D = p.data; D[o] = x; D[o + 1] = y; D[o + 2] = z; if (q) { D[o + 12] = q.x; D[o + 13] = q.y; D[o + 14] = q.z; D[o + 15] = q.w; } p.mark(i); return true; };
Debris.prototype.size = function (geo, i, gen, w, h) { const p = this.pools[geo]; if (p.gen[i] !== gen) return; const o = i * p.F, D = p.data; D[o + 8] = w; D[o + 9] = h; D[o + 10] = w; p.mark(i); };
Debris.prototype.kill = function (geo, i, gen) { this.pools[geo].kill(i, gen); };
