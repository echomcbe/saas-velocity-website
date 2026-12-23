// Big clear silhouettes: the one strong shape of a move that you recognise in half a second. A leaping wolf, a bat, wings that open, claws, a crescent.
// The outlines are drawn once as small distance pictures; the paint is living ink with a bright rim (dark) or the matter of the class.
import * as THREE from 'three';
import { Pool, material, quad } from './gpu.js';

export const SHAPE = { wolf: 0, bat: 1, wing: 2, leather: 3, claw: 4, moon: 5, disc: 6, eagle: 7 };
const N = 128, COLS = 4, ROWS = 2, RANGE = 0.32;
/** outlines in -1..1, x forward, y up. l = smooth line through points, eye = holes that glow */
const DRAW = [
  { l: [[[0.95, 0.27], [0.86, 0.37], [0.70, 0.44], [0.635, 0.50], [0.60, 0.72], [0.52, 0.53], [0.44, 0.68], [0.39, 0.50], [0.22, 0.52], [0.04, 0.42], [-0.18, 0.31], [-0.40, 0.28], [-0.54, 0.25], [-0.72, 0.36], [-0.98, 0.30], [-0.80, 0.18], [-0.60, 0.08], [-0.62, -0.10], [-0.76, -0.27], [-0.95, -0.36], [-0.99, -0.45], [-0.84, -0.44], [-0.62, -0.29], [-0.46, -0.12], [-0.50, -0.32], [-0.68, -0.54], [-0.74, -0.65], [-0.60, -0.62], [-0.38, -0.36], [-0.24, -0.10], [-0.02, -0.03], [0.16, -0.12], [0.36, -0.33], [0.54, -0.43], [0.66, -0.55], [0.73, -0.47], [0.60, -0.34], [0.42, -0.16], [0.56, -0.13], [0.78, -0.17], [0.92, -0.27], [0.97, -0.17], [0.80, -0.06], [0.56, 0.01], [0.50, 0.10], [0.58, 0.18], [0.70, 0.14], [0.86, 0.09], [0.87, 0.15], [0.72, 0.235], [0.88, 0.22]]], sharp: 0.35, eye: [[0.70, 0.355, 0.045, 0.02, 0.35]] },
  { l: [[[0, 0.40], [0.07, 0.38], [0.15, 0.62], [0.20, 0.34], [0.22, 0.20], [0.40, 0.34], [0.52, 0.62], [0.60, 0.50], [0.80, 0.46], [0.99, 0.20], [0.94, -0.18], [0.84, -0.02], [0.72, -0.22], [0.62, -0.04], [0.48, -0.28], [0.38, -0.08], [0.22, -0.26], [0.13, -0.22], [0.09, -0.46], [0.03, -0.32], [0, -0.38]]], mirror: true, sharp: 0.45, eye: [[0.075, 0.24, 0.04, 0.022, -0.5]] },
  { l: [[[-0.99, -0.62], [-0.90, -0.24], [-0.74, 0.12], [-0.50, 0.44], [-0.20, 0.66], [0.20, 0.82], [0.60, 0.90], [0.99, 0.97], [0.66, 0.78], [0.38, 0.66], [0.70, 0.71], [0.96, 0.70], [0.66, 0.56], [0.34, 0.45], [0.62, 0.46], [0.88, 0.40], [0.60, 0.29], [0.28, 0.22], [0.52, 0.19], [0.74, 0.08], [0.46, 0.02], [0.18, 0.00], [0.38, -0.08], [0.54, -0.22], [0.28, -0.22], [0.04, -0.20], [0.18, -0.32], [0.28, -0.48], [0.02, -0.42], [-0.18, -0.38], [-0.10, -0.52], [-0.06, -0.66], [-0.32, -0.56], [-0.56, -0.56], [-0.78, -0.70]]], sharp: 0.62, rib: 1 },
  { l: [[[-0.98, -0.52], [-0.80, -0.08], [-0.52, 0.50], [-0.36, 0.95], [-0.30, 0.66], [0.10, 0.76], [0.60, 0.70], [0.98, 0.44], [0.70, 0.28], [0.64, -0.06], [0.42, 0.06], [0.24, -0.30], [0.04, -0.10], [-0.20, -0.50], [-0.42, -0.30], [-0.68, -0.66]]], sharp: 0.6, rib: 2 },
  { l: [[[-0.30, -0.98], [-0.62, -0.62], [-0.76, -0.14], [-0.62, 0.34], [-0.24, 0.68], [0.26, 0.76], [0.92, 0.52], [0.42, 0.44], [0.10, 0.18], [-0.04, -0.20], [-0.08, -0.60]]], sharp: 0.55 },
  { arc: [[0, 0, 0.92], [0.36, 0.14, 0.76]] },
  { arc: [[0, 0, 0.92]] },
  { l: [[[0.98, 0.14], [0.84, 0.30], [0.66, 0.34], [0.46, 0.26], [0.26, 0.30], [0.16, 0.62], [-0.12, 0.96], [-0.10, 0.74], [-0.38, 0.90], [-0.30, 0.66], [-0.58, 0.74], [-0.42, 0.50], [-0.62, 0.52], [-0.30, 0.22], [-0.56, 0.10], [-0.98, 0.16], [-0.80, 0.00], [-0.99, -0.10], [-0.70, -0.14], [-0.40, -0.10], [-0.10, -0.14], [0.10, -0.24], [0.16, -0.46], [0.30, -0.40], [0.34, -0.20], [0.54, 0.00], [0.72, 0.12], [0.82, 0.10], [0.93, 0.02]]], sharp: 0.45, eye: [[0.76, 0.225, 0.035, 0.018, 0.2]] },
];
function edt(g, n) { const f = new Float64Array(n), v = new Int16Array(n), z = new Float64Array(n + 1), run = (o, st) => { v[0] = 0; z[0] = -1e20; z[1] = 1e20; f[0] = g[o]; for (let q = 1, k = 0, s = 0; q < n; q++) { f[q] = g[o + q * st]; do { const r = v[k]; s = (f[q] - f[r] + q * q - r * r) / (q - r) / 2; } while (s <= z[k] && --k > -1); k++; v[k] = q; z[k] = s; z[k + 1] = 1e20; } for (let q = 0, k = 0; q < n; q++) { while (z[k + 1] < q) k++; const r = v[k]; g[o + q * st] = f[r] + (q - r) * (q - r); } }; for (let x = 0; x < n; x++) run(x, n); for (let y = 0; y < n; y++) run(y * n, 1); }
/** red: distance to the outline (0.5 = on it), green: what glows or shines inside */
export function outlines() {
  const W = N * COLS, H = N * ROWS, out = new Uint8Array(W * H * 4), cv = document.createElement('canvas'); cv.width = cv.height = N; const x = cv.getContext('2d', { willReadFrequently: true }), P = (p, m = 1) => [(p[0] * m * 0.94 + 1) * N / 2, (1 - p[1] * 0.94) * N / 2];
  const line = (pts, m, k) => { const q = pts.map((p) => P(p, m)), n = q.length; x.beginPath(); for (let i = 0; i < n; i++) { const a = q[(i + n - 1) % n], b = q[i], c = q[(i + 1) % n], r = 0.5 * (1 - k), s = [b[0] + (a[0] - b[0]) * r, b[1] + (a[1] - b[1]) * r], e = [b[0] + (c[0] - b[0]) * r, b[1] + (c[1] - b[1]) * r]; if (i) x.lineTo(s[0], s[1]); else x.moveTo(s[0], s[1]); x.quadraticCurveTo(b[0], b[1], e[0], e[1]); } x.closePath(); x.fill(); };
  DRAW.forEach((D, t) => {
    x.globalCompositeOperation = 'source-over'; x.fillStyle = '#000'; x.fillRect(0, 0, N, N); x.fillStyle = '#fff';
    if (D.arc) { D.arc.forEach((c, i) => { x.fillStyle = i ? '#000' : '#fff'; const p = P(c); x.beginPath(); x.arc(p[0], p[1], c[2] * 0.94 * N / 2, 0, 7); x.fill(); }); } else for (const l of D.l) if (D.mirror) line(l.concat(l.slice(1, -1).reverse().map((p) => [-p[0], p[1]])), 1, D.sharp); else line(l, 1, D.sharp);
    const px = x.getImageData(0, 0, N, N).data, o = new Float64Array(N * N), n = new Float64Array(N * N); for (let i = 0; i < N * N; i++) { const a = px[i * 4] / 255; o[i] = a >= 1 ? 0 : a <= 0 ? 1e20 : Math.max(0, 0.5 - a) ** 2; n[i] = a >= 1 ? 1e20 : a <= 0 ? 0 : Math.max(0, a - 0.5) ** 2; } edt(o, N); edt(n, N);
    x.fillStyle = '#000'; x.fillRect(0, 0, N, N); x.fillStyle = '#fff'; for (const e of D.eye || []) for (const m of D.mirror ? [1, -1] : [1]) { const p = P(e, m); x.save(); x.translate(p[0], p[1]); x.rotate(-e[4] * m); x.beginPath(); x.ellipse(0, 0, e[2] * N / 2, e[3] * N / 2, 0, 0, 7); x.fill(); x.restore(); }
    if (D.rib) { x.strokeStyle = 'rgba(255,255,255,.55)'; x.lineWidth = N * 0.012; const from = D.rib === 1 ? [-0.86, -0.46] : [-0.34, 0.74]; for (const q of D.rib === 1 ? [[0.86, 0.9], [0.82, 0.6], [0.72, 0.3], [0.54, 0.02], [0.32, -0.24], [0.04, -0.44]] : [[0.66, 0.04], [0.26, -0.2], [-0.18, -0.4], [0.92, 0.46]]) { const a = P(from), b = P(q), c = P([(from[0] + q[0]) / 2 - 0.08, (from[1] + q[1]) / 2 + 0.16]); x.beginPath(); x.moveTo(a[0], a[1]); x.quadraticCurveTo(c[0], c[1], b[0], b[1]); x.stroke(); } }
    const gl = x.getImageData(0, 0, N, N).data, ox = (t % COLS) * N, oy = Math.floor(t / COLS) * N; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const s = j * N + i, d = (Math.sqrt(n[s]) - Math.sqrt(o[s])) / (N / 2), k = ((oy + N - 1 - j) * W + ox + i) * 4; out[k] = Math.max(0, Math.min(255, (0.5 + d / (2 * RANGE)) * 255)); out[k + 1] = gl[s * 4]; out[k + 2] = 0; out[k + 3] = 255; }
  });
  const T = new THREE.DataTexture(out, W, H); T.magFilter = THREE.LinearFilter; T.minFilter = THREE.LinearFilter; T.needsUpdate = true; return T;
}

const VS = /* glsl */`
attribute vec4 i0,i1,i2,i3,i4,i5,i6; // centre birth | velocity life | half width, half height, shape, style | right axis (0 = faces the camera), flip | colour alpha | colour2 add | gravity roll hinge grow
varying vec2 vP; varying vec4 vA,vB,vM; varying float vSd;
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } vec3 c=i0.xyz+i1.xyz*age; c.y+=.5*i6.x*age*age; float s=i6.w>0.?mix(i6.w,1.,back(age/.16)):mix(1.,-i6.w,outc(u));
  vec3 r=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),up=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]); if(dot(i3.xyz,i3.xyz)>.01){ r=normalize(i3.xyz); up=normalize(vec3(0.,1.,0.)-r*r.y); }
  vec2 q=position.xy; vP=q; q*=i2.xy*s; float an=i6.y; if(i6.z!=0.){ vec2 h=vec2(-.92,-.52)*i2.xy*s; float o=back(age/.30); o=1.-o+.05*sin(age*7.)*step(.3,age); an+=i6.z*o; q-=h; q*=vec2(mix(.55,1.,clamp(1.-o,0.,1.)),1.); q=rot(-an)*q+h; } else q=rot(-an)*q; q.x*=i3.w;
  vec3 p=c+r*q.x+up*q.y; vA=i4; vB=i5; vM=vec4(i2.zw,u,age); vSd=fract(i0.w*7.31+i0.x*.37); vec4 mv=viewMatrix*vec4(p,1.); vA.a*=smoothstep(.4,1.6,-mv.z); gl_Position=projectionMatrix*mv; }`;
const FS = /* glsl */`
uniform sampler2D uShp; varying vec2 vP; varying vec4 vA,vB,vM; varying float vSd;
vec2 shp(vec2 p){ if(max(abs(p.x),abs(p.y))>.995) return vec2(-${RANGE.toFixed(2)},0.); float t=vM.x; vec2 ti=vec2(mod(t,${COLS}.),floor(t/${COLS}.+.01)); vec4 s=texture2D(uShp,(ti+clamp(p*.5+.5,.006,.994))/vec2(${COLS}.,${ROWS}.)); return vec2((s.r-.5)*${(2 * RANGE).toFixed(2)},s.g); }
void main(){ int st=int(vM.y+.5); float u=vM.z,t=uT; vec2 p=vP; float tail=smoothstep(.55,-1.,p.x); // the edge streams backwards, the front stays sharp
  vec2 fl=(nz(p*.16+vec2(t*.22,vSd)).rb-.5)*(.05+.22*tail*(.4+u)); vec2 s=shp(p+fl); float d=s.x; float n=nz(p*.2+vec2(t*.10,-t*.05)+vSd).r,n2=nz(p*.45+vec2(t*.3,0.)+vSd).b; float die=smoothstep(.55,1.,u); d-=die*(.10+.42*n*(.5+tail));
  float w=max(fwidth(d),.006),a=smoothstep(-w,w,d),rim=a*smoothstep(st==0?.050:.075,.010,d),deep=smoothstep(.0,.22,d); vec3 A=vA.rgb,B=vB.rgb,c; float add=0.;
  if(st==0){ c=mix(A*.55,night(A),smoothstep(.15,.8,deep+(n-.5)*.7)); c=mix(c,A*.8,smoothstep(.07,.0,abs(n2-.5))*.35); float sr=dots(p*4.5+vSd*9.)*step(.06,d); vec3 E_=mix(A*1.7,B*1.2,smoothstep(.35,1.,rim)*.75); c=mix(c,E_,clamp(rim+sr*.8,0.,1.)); c=mix(c,B*1.3,s.y*(1.-die)*.85); add=rim*.35+s.y*.4; a*=.95; float gl=exp(min(d,0.)*22.)*(1.-a)*.34; c=mix(c,A*1.3,clamp(gl*3.,0.,1.)*(1.-a)); a=max(a,gl*(1.-die)); }
  else if(st==2){ c=mix(A*.7,night(A),deep); a*=.55; add=0.; } // the echo behind a shape: only its shadow
  else { c=mix(A*(.55+.6*n),B,clamp(rim*.9+deep*.25*n2+s.y*.6,0.,1.)); add=vB.a*(.4+.6*rim); float gl=exp(min(d,0.)*20.)*(1.-a)*.4*vB.a; c=mix(c,A*1.2,(1.-a)); a=max(a*.94,gl*(1.-die)); }
  put(c,a*vA.a,add); }`;
export class Shades {
  constructor(fx, parent, cap) { this.fx = fx; this.tex = outlines(); this.pool = new Pool(parent, quad(), 7, cap, material(VS, FS, { uniforms: { uShp: { value: this.tex } } }), { order: 23, name: 'shades' }); }
  /** P = {a, b, alpha, add, st}. o: vel, right (axis of the picture; without it the shape faces the camera), flip, g, roll, hinge (opens like a wing from this angle), grow (starts at this share; below 0: ends at that share), delay */
  add(P, shape, x, y, z, w, h, life, { vel = null, right = null, flip = 1, g = 0, roll = 0, hinge = 0, grow = 0.6, delay = 0, alpha = 1 } = {}) {
    const now = this.fx.time, i = this.pool.slot(now, now + delay + life), k = i * this.pool.F, D = this.pool.data; D[k] = x; D[k + 1] = y; D[k + 2] = z; D[k + 3] = now + delay; D[k + 4] = vel ? vel.x : 0; D[k + 5] = vel ? vel.y : 0; D[k + 6] = vel ? vel.z : 0; D[k + 7] = life; D[k + 8] = w; D[k + 9] = h; D[k + 10] = shape; D[k + 11] = P.st ?? 1; D[k + 12] = right ? right.x : 0; D[k + 13] = right ? right.y : 0; D[k + 14] = right ? right.z : 0; D[k + 15] = flip;
    D[k + 16] = P.a[0]; D[k + 17] = P.a[1]; D[k + 18] = P.a[2]; D[k + 19] = (P.alpha ?? 1) * alpha; D[k + 20] = P.b[0]; D[k + 21] = P.b[1]; D[k + 22] = P.b[2]; D[k + 23] = P.add ?? 0.4; D[k + 24] = g; D[k + 25] = roll; D[k + 26] = hinge; D[k + 27] = grow; return i;
  }
  move(i, gen, x, y, z) { if (this.pool.gen[i] !== gen) return false; const k = i * this.pool.F, D = this.pool.data; D[k] = x; D[k + 1] = y; D[k + 2] = z; this.pool.mark(i); return true; }
  dispose() { this.pool.dispose(); this.tex.dispose(); }
}
