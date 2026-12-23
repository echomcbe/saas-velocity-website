// The light around plants with power (wonders.js): soft glows, pools of light on the ground, pillars and signs, all in one draw; and what flies up when somebody comes close, in a second one.
import * as THREE from 'three';
import { hexRgb, clamp } from '../../util.js';
import { U } from './material.js';

const FORM = { orb: 0, pool: 1, beam: 2, sign: 3 }, WAY = { steady: 0, near: 1, pulse: 2, flicker: 3, gust: 4, wave: 5 };
// what flies up: shape (0 dot, 1 petal, 2 star, 3 streak, 4 ring), how many, speed, how much of it goes up, pull (up +, down -), seconds, size
const FLY = { ray: [3, 16, 2.6, 0.9, 0.3, 1.5, 0.13], petal: [1, 18, 1.7, 0.8, -0.35, 2.6, 0.12], star: [2, 16, 1.6, 0.9, 0.35, 2.4, 0.13], spark: [0, 20, 3.0, 1, -1.2, 1.4, 0.06], snow: [2, 18, 1.5, 0.6, -0.4, 2.8, 0.09], feather: [1, 14, 1.8, 0.8, 0.5, 3, 0.13], leaf: [1, 18, 2, 0.9, -0.4, 2.8, 0.14], wisp: [0, 14, 0.9, 0.9, 0.6, 3, 0.16], bubble: [4, 14, 0.9, 1, 0.55, 2.8, 0.12], spore: [0, 24, 1.1, 0.7, 0.2, 3.2, 0.06], dust: [0, 18, 1.4, 0.7, -0.5, 2.0, 0.09], drop: [0, 18, 2.6, 1.1, -3.4, 1.4, 0.07] };
const SOUND = { light: 'light', chime: 'fairy', stone: 'earth', leaves: 'leaf', dark: 'dark', bubble: 'poison', zap: 'electric', water: 'water', horn: 'water', magic: 'magic' }; // class of the soft chord; fire and wind have sounds of their own
const COMMON = /* glsl */`
float gust(vec2 p){ float a=dot(p,uWind.xy); return clamp(.5+.32*sin(a*.055-uT*1.15)+.24*sin(a*.021+p.x*.013-uT*.62)+.12*sin(a*.13+p.y*.09-uT*2.1),0.,1.3); }
float h1(float n){ return fract(sin(n*127.1)*43758.5453); }
`;
const CAP = 420, BIT = 384, S = new THREE.Vector3();
export const REACT = 9;

export class Magic {
  constructor(f) {
    this.f = f; this.n = 0; this.col = new Map(); this.rest = new Map(); this.calm = 0; this.head = 0; this.until = 0; this.near = []; this.tick = 0;
    const quad = (n, at) => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); const a = {}; for (const [k, s] of Object.entries(at)) { a[k] = new THREE.InstancedBufferAttribute(new Float32Array(n * s), s); a[k].setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a[k]); } g.instanceCount = 0; return [g, a]; };
    const base = { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }, un = { uT: U.uT, uWind: U.uWind, uNight: U.uNight, uMe: U.uMe }; [this.g, this.a] = quad(CAP, { iP: 4, iC: 4, iM: 4, iN: 3 });
    this.m = new THREE.ShaderMaterial({ ...base, uniforms: un, vertexShader: /* glsl */`uniform float uT,uNight; uniform vec4 uWind,uMe; attribute vec4 iP,iC,iM; attribute vec3 iN; varying vec2 q; varying vec3 vC; varying float vF,vR;${COMMON}
      void main(){ q=position.xy; vF=iM.x; float ph=iM.z,r=iP.w,d=distance(cameraPosition,iP.xyz),nr=1.-smoothstep(uMe.w*.35,uMe.w*1.2,distance(iP.xyz,uMe.xyz)),far=step(9.5,iM.y),w=iM.y-10.*far; vR=ph*6.283+uT*.12;
        float g=w<.5?1.:w<1.5?.5+1.25*nr:w<2.5?.72+.4*sin(uT*1.5+ph*6.283):w<3.5?.75+.5*h1(floor(uT*9.+ph*30.)):w<4.5?.2+1.5*pow(gust(iP.xz),2.):.45+.8*pow(.5+.5*sin(uT*1.7+ph*6.283),4.);
        g*=(far>.5?1.-smoothstep(1500.,3000.,d):1.-smoothstep(105.,150.,d))*(.22+.78*uNight); if(iM.x<.5) g*=smoothstep(.5*r,1.9*r,d); vC=iC.rgb*iC.a*g; vec3 p=iP.xyz; vec4 v;
        if(iM.x<.5){ v=viewMatrix*vec4(p,1.); v.xy+=q*r*(1.+.08*nr); }
        else if(iM.x<1.5||iM.x>2.5){ vec3 n=normalize(iN),t=normalize(cross(n,vec3(.31,.02,.95))),b=cross(n,t); p+=n*.07+(t*q.x+b*q.y)*r*(iM.x>2.5?.82+.18*nr:1.); v=viewMatrix*vec4(p,1.); }
        else { vec3 t=normalize(cross(cameraPosition-p,vec3(0.,1.,0.))); p+=t*q.x*r*(1.+.35*nr)+vec3(0.,(q.y*.5+.5)*iM.w*(.7+.5*nr),0.); v=viewMatrix*vec4(p,1.); }
        gl_Position=projectionMatrix*v; float pull=iM.x<.5?r*.45:.35; vec4 z=projectionMatrix*vec4(v.xy,min(v.z+pull,-.2),1.); gl_Position.z=z.z/z.w*gl_Position.w; if(g<.004) gl_Position=vec4(0.,0.,-9.,1.); }`,
      fragmentShader: /* glsl */`uniform float uT; varying vec2 q; varying vec3 vC; varying float vF,vR; float h1(float n){ return fract(sin(n*127.1)*43758.5453); }
      float ln(vec2 p,vec2 a,vec2 b){ vec2 u=p-a,v=b-a; return length(u-v*clamp(dot(u,v)/dot(v,v),0.,1.)); }
      void main(){ float d=length(q),a; if(vF<.5){ float k=max(0.,1.-d); a=k*k*(.35+.65*k*k); }
        else if(vF<1.5){ float k=max(0.,1.-d); a=k*k*(.75+.25*sin(d*16.-uT*1.6)); }
        else if(vF<2.5){ float y=q.y*.5+.5,x=abs(q.x),k=max(0.,1.-x/(.35+.65*y)); a=k*k*smoothstep(0.,.08,y)*pow(1.-y,1.4)*(.8+.2*sin(q.x*13.+uT*.7)*sin(q.x*7.-uT*.5)); }
        else { float an=atan(q.y,q.x)+vR,e=fwidth(d)+.006,R=smoothstep(e*1.6,e*.4,abs(d-.94))+.8*smoothstep(e*1.4,e*.4,abs(d-.66))+.5*smoothstep(e*1.4,e*.4,abs(d-.6)),c=an/6.2831853*12.,i=floor(c),f=fract(c)-.5; vec2 u=vec2(f*d*.5236,d-.8); float g=1.; for(int k=0;k<3;k++){ float s=i*3.7+float(k)*11.3; g=min(g,ln(u,vec2(h1(s)-.5,h1(s+1.)-.5)*vec2(.2,.2),vec2(h1(s+2.)-.5,h1(s+3.)-.5)*vec2(.2,.2))); }
          float an2=an*-1.7,st=abs(fract(an2/6.2831853*5.)-.5)*2.; R+=smoothstep(.02+e*1.2,e*.3,g)*step(abs(d-.8),.13)+.7*smoothstep(e*1.5,e*.4,abs(d-(.2+.34*st)));  a=R*step(d,.99)+.16*max(0.,1.-d); }
        gl_FragColor=vec4(vC*a,1.); if(a<.002) discard; }` });
    this.mesh = new THREE.Mesh(this.g, this.m); [this.g2, this.b] = quad(BIT, { iO: 4, iV: 4, iC: 4, iS: 3 });
    this.m2 = new THREE.ShaderMaterial({ ...base, uniforms: { ...un, uNow: (this.now = { value: 0 }) }, vertexShader: /* glsl */`uniform float uNow,uNight; uniform vec4 uWind; attribute vec4 iO,iV,iC; attribute vec3 iS; varying vec2 q; varying vec4 vC; varying float vF;
      void main(){ float t=uNow-iO.w,k=t/iV.w; q=position.xy; vF=iS.x; float on=step(0.,t)*step(k,1.),dr=(1.-exp(-2.2*t))/2.2; vec3 p=iO.xyz+iV.xyz*dr+vec3(0.,iS.z*t*t*.5,0.)+vec3(uWind.x,0.,uWind.y)*uWind.z*.22*t*t*step(iS.x,2.5); float w=iC.w*29.; p+=vec3(sin(t*2.1+w),.4*sin(t*2.9+w*2.),cos(t*1.8+w*3.))*.16*min(t,1.);
        float s=iC.w*smoothstep(0.,.12,k)*(1.-smoothstep(.55,1.,k))*on; float a=iS.y+t*(iS.x>.5&&iS.x<2.5?2.4*(fract(w)-.5):0.),c=cos(a),n=sin(a); vec4 v=viewMatrix*vec4(p,1.); vec2 e=q; if(iS.x>2.5&&iS.x<3.5) e*=vec2(.16,2.2); else if(iS.x>.5&&iS.x<1.5) e.x*=.55+.45*sin(t*3.+w); v.xy+=vec2(c*e.x-n*e.y,n*e.x+c*e.y)*s; vC=vec4(iC.rgb*(.75+.6*uNight),1.); gl_Position=s>0.?projectionMatrix*v:vec4(0.,0.,-9.,1.); }`,
      fragmentShader: /* glsl */`varying vec2 q; varying vec4 vC; varying float vF; void main(){ float d=length(q),a; if(vF<.5){ a=max(0.,1.-d); a=a*a*1.6; } else if(vF<1.5){ float w=.62*sqrt(max(0.,1.-q.y*q.y))*(.75-.25*q.y); a=smoothstep(w,w-.18,abs(q.x))*(.55+.45*q.y*.5+.3*smoothstep(.08,0.,abs(q.x))); } else if(vF<2.5){ float n=atan(q.y,q.x),r=.34+.62*pow(abs(cos(n*2.5)),6.); a=smoothstep(r,r*.55,d)*1.2; } else if(vF<3.5){ a=max(0.,1.-abs(q.x))*max(0.,1.-abs(q.y))*1.5; } else { a=smoothstep(.2,.0,abs(d-.8))*.8+.12*step(d,.8)+.9*smoothstep(.22,.05,distance(q,vec2(-.35,.4))); } if(a<.01) discard; gl_FragColor=vec4(vC.rgb*a,1.); }` });
    this.mesh2 = new THREE.Mesh(this.g2, this.m2); for (const m of [this.mesh, this.mesh2]) { m.frustumCulled = false; m.matrixAutoUpdate = false; m.visible = false; m.renderOrder = 4; m.name = 'flora magic'; f.group.add(m); }
  }
  tint(h) { let c = this.col.get(h); if (!c) { c = new THREE.Color(...hexRgb(h)).convertSRGBToLinear(); this.col.set(h, c); } return c; }
  begin() { this.n = 0; this.near.length = 0; }
  /** Called for every plant with power that is near and in view. */
  see(m, M, o, V, i, s, r, far) {
    const K = m.k, ph = V[i + 2], x = M[o + 12], y = M[o + 13], z = M[o + 14]; if (!far && r < 40 && K.near) { const q = this.near; q.push(m, x, y, z, s, ph); } if ((r > 150 && !far) || !K.glow) return; const A = this.a;
    for (let j = 0; j < K.glow.length; j++) { const n = this.n; if (n >= CAP) return; if (r > (far ? 400 : 80) && j > (far ? 0 : 1)) return; const [form, gx, gy, gz, R, h, st, way, hi] = K.glow[j], c = this.tint(h), a = n * 4, up = n * 3; A.iP.array[a] = x + M[o] * gx + M[o + 4] * gy + M[o + 8] * gz; A.iP.array[a + 1] = y + M[o + 1] * gx + M[o + 5] * gy + M[o + 9] * gz; A.iP.array[a + 2] = z + M[o + 2] * gx + M[o + 6] * gy + M[o + 10] * gz; A.iP.array[a + 3] = R * s; A.iC.array[a] = c.r; A.iC.array[a + 1] = c.g; A.iC.array[a + 2] = c.b; A.iC.array[a + 3] = st; A.iM.array[a] = FORM[form] ?? 0; A.iM.array[a + 1] = (WAY[way] ?? 0) + (far ? 10 : 0); A.iM.array[a + 2] = ph; A.iM.array[a + 3] = (hi ?? 1) * s; A.iN.array[up] = M[o + 4]; A.iN.array[up + 1] = M[o + 5]; A.iN.array[up + 2] = M[o + 6]; this.n = n + 1; }
  }
  end() { const n = this.n, A = this.a; this.g.instanceCount = n; this.mesh.visible = n > 0; if (n) for (const k in A) { const b = A[k]; b.clearUpdateRanges(); b.addUpdateRange(0, n * b.itemSize); b.needsUpdate = true; } }
  /** Throws a handful of seeds, sparks or petals into the air. */
  burst(kind, cols, x, y, z, R, much = 1) {
    const F = FLY[kind] || FLY.star, B = this.b, still = this.f.g.settings?.v?.reducedMotion, n = Math.ceil(F[1] * much * (still ? 0.4 : 1)); let lo = BIT, hi = 0;
    for (let j = 0; j < n; j++) { const i = this.head; this.head = (i + 1) % BIT; lo = Math.min(lo, i); hi = Math.max(hi, i); const a = Math.random() * 6.283, q = Math.sqrt(Math.random()), v = F[2] * (0.45 + 0.75 * Math.random()) * (still ? 0.5 : 1), c = this.tint(cols[j % cols.length]), o = i * 4, s = i * 3, life = F[5] * (0.7 + 0.5 * Math.random()); B.iO.array[o] = x + Math.sin(a) * q * R; B.iO.array[o + 1] = y + (Math.random() - 0.4) * R * 0.7; B.iO.array[o + 2] = z + Math.cos(a) * q * R; B.iO.array[o + 3] = this.now.value + Math.random() * 0.35; B.iV.array[o] = Math.sin(a) * v * 0.7; B.iV.array[o + 1] = v * F[3]; B.iV.array[o + 2] = Math.cos(a) * v * 0.7; B.iV.array[o + 3] = life; B.iC.array[o] = c.r; B.iC.array[o + 1] = c.g; B.iC.array[o + 2] = c.b; B.iC.array[o + 3] = F[6] * (0.7 + 0.7 * Math.random()); B.iS.array[s] = F[0]; B.iS.array[s + 1] = F[0] === 3 ? (Math.random() - 0.5) * 0.5 : Math.random() * 6.283; B.iS.array[s + 2] = F[4]; this.until = Math.max(this.until, this.now.value + life + 0.4); }
    for (const k in B) { const b = B[k]; b.addUpdateRange(lo * b.itemSize, (hi - lo + 1) * b.itemSize); b.needsUpdate = true; } this.g2.instanceCount = BIT; this.mesh2.visible = true;
  }
  update(dt, p) {
    const t = (this.now.value += dt); if (this.mesh2.visible && t > this.until) { this.mesh2.visible = false; for (const k in this.b) this.b[k].clearUpdateRanges(); } this.calm -= dt; if ((this.tick -= dt) > 0 || !p) return; this.tick = 0.12; const N = this.near;
    for (let i = 0; i < N.length; i += 6) { const m = N[i], x = N[i + 1], y = N[i + 2], z = N[i + 3], s = N[i + 4], R = 3.2 + m.k.h * s * 0.35, d = Math.hypot(p.x - x, p.z - z), id = Math.round(x * 8) * 65536 + Math.round(z * 8), on = this.rest.get(id); if (d > R * 1.8 || Math.abs(p.y - y) > 5) { if (on !== undefined && t - on > 5) this.rest.delete(id); continue; } if (d > R || on !== undefined || this.calm > 0) continue; // it answers once, and again when you have been away
      this.rest.set(id, t); if (this.rest.size > 200) this.rest.clear(); this.calm = 0.22; const w = m.k.near, h = Math.min(m.k.h * s * 0.62, 3); this.burst(w[0], [w[1], w[2]], x, y + h, z, 0.35 + m.k.h * s * 0.16); const o = { pos: S.set(x, y + h, z), gain: 0.3, rate: 0.92 + 0.2 * clamp(N[i + 5]), cls: SOUND[w[3]] }; this.f.g.audio?.play?.(w[3] === 'fire' ? 'fire_light' : w[3] === 'wind' ? 'gust' : 'ring_open', o); this.f.g.bus?.emit?.('flora:wonder', { kind: m.id, pos: { x, y, z } }); }
  }
  dispose() { for (const m of [this.mesh, this.mesh2]) this.f.group.remove(m); this.g.dispose(); this.g2.dispose(); this.m.dispose(); this.m2.dispose(); }
}
