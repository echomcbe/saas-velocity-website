// What falls from the sky and floats in the air: rain with splashes, snow, ash, embers, sand, petals, and the small drifting things of each region. Also lightning.
import * as THREE from 'three';
import { G, GLSL_COMMON } from './gfx.js';
import { damp, rng } from '../util.js';

// colour, size, fall speed, drift, stretch, glow, spin
const FALL = {
  rain: { a: '#b9cbd8', b: '#dfeaf2', size: 0.013, fall: 21, drift: 1.4, stretch: 34, glow: 0.25, wob: 0, alpha: 0.34 }, snow: { a: '#ffffff', b: '#e8f1ff', size: 0.034, fall: 1.5, drift: 1, stretch: 1, glow: 0.4, wob: 0.6, alpha: 0.9 },
  ash: { a: '#6f6765', b: '#a39a95', size: 0.036, fall: 0.9, drift: 0.8, stretch: 1.4, glow: 0, wob: 0.9, alpha: 0.85 }, ember: { a: '#ff7a1e', b: '#ffc04a', size: 0.022, fall: -1.1, drift: 1.2, stretch: 1.3, glow: 6, wob: 1.3, alpha: 1 },
  sand: { a: '#e2b77c', b: '#f3d6a4', size: 0.022, fall: 0.8, drift: 5, stretch: 9, glow: 0.1, wob: 0.4, alpha: 0.5 }, petal: { a: '#f6a9c6', b: '#fbe0ec', size: 0.052, fall: 0.8, drift: 1.1, stretch: 1.6, glow: 0.1, wob: 1.4, alpha: 0.95 },
};
const MOTE = {
  none: null, gold: { a: '#ffe7a0', b: '#fff6d8', glow: 1.4, size: 0.016, fall: -0.12, wob: 0.8, alpha: 0.75 }, ember: { a: '#ff6a18', b: '#ffb347', glow: 5, size: 0.017, fall: -0.7, wob: 1, alpha: 0.9 }, glitter: { a: '#dcefff', b: '#ffffff', glow: 1.6, size: 0.012, fall: 0.25, wob: 0.5, alpha: 0.8 },
  spray: { a: '#e6f1f5', b: '#ffffff', glow: 0.4, size: 0.013, fall: 0.2, wob: 0.6, alpha: 0.45 }, pollen: { a: '#fff3c4', b: '#ffffff', glow: 0.7, size: 0.013, fall: 0.05, wob: 0.8, alpha: 0.65 }, spore: { a: '#d6f3a8', b: '#f6ffd9', glow: 1.1, size: 0.016, fall: -0.05, wob: 1, alpha: 0.75, night: 2.5 },
  wisp: { a: '#9fb4ff', b: '#d9d2ff', glow: 1.6, size: 0.022, fall: -0.1, wob: 1.6, alpha: 0.6, night: 3 }, seed: { a: '#fff4d6', b: '#ffffff', glow: 0.4, size: 0.026, fall: 0.1, wob: 0.9, alpha: 0.8 }, spark: { a: '#ffd98a', b: '#fff2c8', glow: 2, size: 0.012, fall: 0.1, wob: 0.7, alpha: 0.5 },
  petal: { a: '#f7aecb', b: '#fde6ef', glow: 0.1, size: 0.042, fall: 0.35, wob: 1.2, alpha: 0.9 }, firefly: { a: '#e8f58a', b: '#fbffd0', glow: 1, size: 0.02, fall: 0, wob: 1.8, alpha: 0.7, night: 7 }, dust: { a: '#f2cf96', b: '#ffe9c4', glow: 0.3, size: 0.015, fall: 0.05, wob: 0.7, alpha: 0.5 },
  lantern: { a: '#ffd08a', b: '#fff0cc', glow: 1, size: 0.015, fall: -0.1, wob: 0.9, alpha: 0.55, night: 3 }, rune: { a: '#d9b8ff', b: '#fff0b8', glow: 2.2, size: 0.018, fall: -0.25, wob: 1.1, alpha: 0.85 },
};
const quads = (n, seed) => { const g = new THREE.InstancedBufferGeometry(), r = rng(seed), s = new Float32Array(n * 4); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); for (let i = 0; i < s.length; i++) s[i] = r(); g.setAttribute('aS', new THREE.InstancedBufferAttribute(s, 4)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6); g.instanceCount = 0; return g; };
class Drift { // one cloud of flying bits in a box that travels with the camera
  constructor(n, box, seed) {
    this.n = n; this.amount = 0; this.off = new THREE.Vector3(); this.u = { uOff: { value: this.off }, uVel: { value: new THREE.Vector3() }, uBox: { value: box }, uA: { value: new THREE.Color() }, uB: { value: new THREE.Color() }, uP: { value: new THREE.Vector4() }, uQ: { value: new THREE.Vector4() } };
    const mat = new THREE.ShaderMaterial({ uniforms: { ...G, ...this.u }, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      vertexShader: `${GLSL_COMMON}\nattribute vec4 aS; uniform vec3 uOff,uVel; uniform float uBox; uniform vec4 uP,uQ; varying vec2 vQ; varying float vF,vR,vL;
        void main(){ vec3 b=vec3(uBox,uBox*.6,uBox); vec3 p=aS.xyz*b+uOff*(.8+.4*aS.w); float t=uTime*(.5+aS.w); p+=vec3(sin(t*1.3+aS.x*40.),sin(t*.9+aS.y*30.)*.6,cos(t*1.1+aS.z*40.))*uP.w; p=mod(p-uCam,b)-b*.5; vec3 w=p+uCam; float d=length(p); vF=smoothstep(uBox*.5,uBox*.34,max(length(p.xz),abs(p.y)*1.4))*smoothstep(.5,1.6,d); if(w.y<Hf(w.xz)-.3&&uCave<.5) vF=0.;
          vec3 vel=normalize(uVel+vec3(0.,1e-4,0.)); vec3 to=p/max(d,.01); vec3 side=normalize(cross(vel,to)+1e-5),up=cross(to,side); float a=aS.w*6.283+t*uQ.y; if(uP.y<4.){ vec2 c=vec2(cos(a),sin(a)); vec3 s2=side*c.x+up*c.y; up=up*c.x-side*c.y; side=s2; } else up=vel;
          float s=uP.x*(.6+.8*aS.w)*max(1.,d*.11); vec3 q=w+side*position.x*s*(uQ.y>0.?.35+.65*abs(sin(a*1.7)):1.)+up*position.y*s*uP.y; vQ=position.xy; vR=aS.x; vL=.55+.45*sin(t*3.+aS.y*50.); gl_Position=projectionMatrix*viewMatrix*vec4(q,1.); }`,
      fragmentShader: `${GLSL_COMMON}\nvarying vec2 vQ; varying float vF,vR,vL; uniform vec3 uA,uB; uniform vec4 uP,uQ; void main(){ float r=dot(vQ,vQ); float a=smoothstep(1.,uP.z>.9?.0:.35,r)*vF*uQ.x; if(a<.004) discard; vec3 c=mix(uA,uB,vR); vec3 l=(uAmb*.8+uSunCol*.22)*(1.-uCave*.8); vec3 e=c*uP.z*mix(1.,uQ.z,uNight)*vL; gl_FragColor=vec4(c*l*a+e*a,a*(uP.z>1.?.15:1.)); }` });
    this.mesh = new THREE.Mesh(quads(n, seed), mat); this.mesh.frustumCulled = false; this.mesh.renderOrder = 30; this.mesh.visible = false;
  }
  set(k) { const u = this.u; u.uA.value.set(k.a); u.uB.value.set(k.b); u.uP.value.set(k.size, k.stretch || 1, k.glow, k.wob); u.uQ.value.set(k.alpha, k.stretch > 4 ? 0 : 1.6, k.night || 1, 0); this.k = k; }
  update(dt, amount, wind) { this.amount = damp(this.amount, amount, 1.6, dt); const c = Math.round(this.n * this.amount); this.mesh.visible = c > 4 && !!this.k; this.mesh.geometry.instanceCount = c; if (!this.k) return; const v = this.u.uVel.value, d = this.k.drift || 0.4; v.set(wind.x * d, -this.k.fall, wind.z * d); this.off.addScaledVector(v, dt); }
}
export class Weather {
  constructor(quality) {
    const n = quality.parts; this.fall = new Drift(n, 34, 5); this.sheet = new Drift(Math.round(n * 0.6), 84, 6); this.mote = new Drift(Math.min(420, Math.round(n * 0.3)), 30, 7); this.group = new THREE.Group(); this.group.add(this.fall.mesh, this.sheet.mesh, this.mote.mesh);
    const m = Math.round(n * 0.4); this.splashAmt = 0; const mat = new THREE.ShaderMaterial({ uniforms: { ...G, uAm: { value: 0 } }, transparent: true, depthWrite: false,
      vertexShader: `${GLSL_COMMON}\nattribute vec4 aS; varying vec2 vQ; varying float vT; uniform float uAm; void main(){ float c=uTime*(1.8+aS.z)+aS.w*7.; float k=floor(c); vT=fract(c); vec2 r=fract(aS.xy+k*vec2(.754877,.569841)); vec2 w=uCam.xz+(r-.5)*26.; w=w; float h=max(Hx(w),0.); vec3 N=Nf(w); vec3 t=normalize(vec3(1.,-N.x/N.y,0.)),b=cross(t,N); float s=.03+.10*vT; vQ=position.xy; vec3 q=vec3(w.x,h+.03,w.y)+(t*position.x+b*position.y)*s; gl_Position=projectionMatrix*viewMatrix*vec4(q,1.); }`,
      fragmentShader: `${GLSL_COMMON}\nvarying vec2 vQ; varying float vT; uniform float uAm; void main(){ float r=length(vQ); float a=smoothstep(.25,.0,abs(r-.72))*(1.-vT)*.5*uAm; if(a<.01) discard; gl_FragColor=vec4((uAmb*.9+uSunCol*.12)*1.2,a); }` });
    this.splash = new THREE.Mesh(quads(m, 9), mat); this.splash.geometry.instanceCount = m; this.splash.frustumCulled = false; this.splash.renderOrder = 29; this.splash.visible = false; this.group.add(this.splash);
    const bg = new THREE.BufferGeometry(); this.bp = new Float32Array(64 * 6 * 3); bg.setAttribute('position', new THREE.BufferAttribute(this.bp, 3).setUsage(THREE.DynamicDrawUsage)); this.bolt = new THREE.Mesh(bg, new THREE.MeshBasicMaterial({ color: new THREE.Color(14, 17, 26), side: THREE.DoubleSide, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); this.bolt.frustumCulled = false; this.bolt.visible = false; this.group.add(this.bolt); this.boltT = 0; this.kind = null; this.moteKind = null;
  }
  /** w = weather record (blended by the world), mote = name, open = 0 inside caves, calm = fewer moving things */
  update(dt, w, wind, mote, open, calm) {
    const f = w.fall || null; if (f !== this.kind) { if (this.fall.amount < 0.03 || !this.kind) { this.kind = f; if (f) { this.fall.set(FALL[f]); this.sheet.set({ ...FALL[f], size: FALL[f].size * 1.5, alpha: FALL[f].alpha * 0.6 }); } } }
    const on = f && f === this.kind ? w.rate * open * (calm ? 0.45 : 1) : 0; this.fall.update(dt, on, wind); this.sheet.update(dt, on, wind);
    if (mote !== this.moteKind && (this.mote.amount < 0.04 || !this.moteKind)) { this.moteKind = mote; const k = MOTE[mote]; if (k) this.mote.set(k); else this.mote.k = null; } this.mote.update(dt, mote === this.moteKind && MOTE[mote] ? (f === 'rain' ? 0.1 : 1) : 0, wind);
    this.splashAmt = damp(this.splashAmt, f === 'rain' ? on : 0, 1.5, dt); this.splash.visible = this.splashAmt > 0.03; this.splash.material.uniforms.uAm.value = this.splashAmt; if (this.boltT > 0) { this.boltT -= dt; this.bolt.visible = this.boltT > 0 && (this.boltT > 0.16 || this.boltT < 0.1); }
  }
  /** Draws a jagged bolt down to a point. */
  strike(x, y, z, cam) {
    const P = this.bp; let k = 0, n = 0; const dx = z - cam.z, dz = -(x - cam.x), l = Math.hypot(dx, dz) || 1, w = Math.max(0.9, l * 0.0024), put = (a, b, wa, wb) => { if (n >= 64) return; n++; const X = dx / l, Z = dz / l; for (const [p, s, q] of [[a, -1, wa], [a, 1, wa], [b, 1, wb], [a, -1, wa], [b, 1, wb], [b, -1, wb]]) { P[k++] = p[0] + X * s * q; P[k++] = p[1]; P[k++] = p[2] + Z * s * q; } };
    const run = (a, b, wd, depth) => { let p = a; const m = depth ? 8 : 20; for (let i = 1; i <= m; i++) { const t = i / m, j = (depth ? 16 : 30) * (1 - t * 0.6), q = i === m ? b : [a[0] + (b[0] - a[0]) * t + (Math.random() - 0.5) * j, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t + (Math.random() - 0.5) * j]; put(p, q, wd * (1 - t * 0.5), wd * (1 - t * 0.5)); if (!depth && Math.random() < 0.2) run(q, [q[0] + (Math.random() - 0.5) * 190, q[1] - 60 - Math.random() * 110, q[2] + (Math.random() - 0.5) * 190], wd * 0.4, 1); p = q; } };
    run([x + (Math.random() - 0.5) * 160, y + 760, z + (Math.random() - 0.5) * 160], [x, y, z], w, 0); this.bolt.geometry.setDrawRange(0, n * 6); this.bolt.geometry.attributes.position.needsUpdate = true; this.boltT = 0.3; this.bolt.visible = true;
  }
}
