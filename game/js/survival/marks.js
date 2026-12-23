// Signs drawn in the world itself, so the small games can be read without looking away from them:
//   Gauge   a ring that closes on a ring (timing), the pull of a line, or the sight of a bow; always the same size on screen
//   Label   a name floating in the world      Bits   chips, drops, crumbs, bees      Ripples   rings on water, shadows of fish
import * as THREE from 'three';
import { clamp, damp, TAU } from '../util.js';

const V = new THREE.Vector3(), W = new THREE.Vector3(), COL = new THREE.Color();
const VERT = 'varying vec2 vUv; void main(){ vUv=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }';
const GAUGE = `varying vec2 vUv; uniform float uMode,uK,uT,uW,uHit,uA,uArc,uSide,uB,uGood; uniform vec3 uC,uC2; uniform vec4 uPins;
float line(float d,float w){ float e=fwidth(d)*1.1; return 1.-smoothstep(w-e,w+e,abs(d)); }
void over(inout vec4 o, vec3 c, float a){ a=clamp(a,0.,1.); o.rgb=mix(o.rgb*o.a,c,a)/max(o.a+a-o.a*a,1e-4)*1.; o.a=o.a+a-o.a*a; }
void put(inout vec4 o, vec3 c, float a){ a=clamp(a,0.,1.); float n=a+o.a*(1.-a); o.rgb=(c*a+o.rgb*o.a*(1.-a))/max(n,1e-4); o.a=n; }
void main(){ float r=length(vUv), a=atan(vUv.x,vUv.y); vec4 o=vec4(0.); vec3 dark=vec3(.07,.05,.09), cream=vec3(1.,.95,.84);
 if(uMode<.5){ // timing: a wide ring shrinks onto the small one
  put(o,dark,.34*(1.-smoothstep(.0,uT+.16,r))*.8); put(o,uC,.16*(1.-smoothstep(uT-uW,uT+uW,r)));
  put(o,uC,line(r-uT,uW)*.38); put(o,dark,line(r-uT,.034)*.6); put(o,cream,line(r-uT,.02));
  float f=smoothstep(1.05,.8,uK); put(o,dark,line(r-uK,.04)*.5*f); put(o,mix(uC2,vec3(1.),uGood),line(r-uK,.024)*f);
  put(o,uC,line(r-(uT+uHit*.5),.03*(1.-uHit)+.004)*(1.-uHit)*step(.001,uHit));
  float s=step(0.,uArc)*step(abs(r-(uT-.13)),.02)*step(a+3.14159,uArc*6.28318); put(o,uC,s*.9);
 } else if(uMode<1.5){ // pull of the line: arc open at the bottom, needle, strength of the fish inside, lean marks. The screens draw the dial themselves (uGood 1): then only the arrow is left here
  if(uGood<.5){ float t=(a+2.4)/4.8, in1=step(0.,t)*step(t,1.), R=.66; put(o,dark,.42*(1.-smoothstep(.72,.86,r))); put(o,dark,line(r-R,.1)*in1*.75);
  vec3 zone=mix(vec3(.45,.62,.75),vec3(.55,.86,.42),smoothstep(.36,.42,t)); zone=mix(zone,vec3(.98,.72,.25),smoothstep(.76,.8,t)); zone=mix(zone,vec3(.95,.25,.18),smoothstep(.88,.92,t));
  put(o,zone,line(r-R,.055)*in1*(t<uK?1.:.28)); float nd=abs(t-uK)*4.8*R; put(o,cream,(1.-smoothstep(.016,.032,nd))*step(R-.13,r)*step(r,R+.13)*in1);
  put(o,dark,line(r-.4,.05)*.8); put(o,uC,line(r-.4,.034)*step((a+3.14159)/6.28318,uB)); }
  vec2 p=vec2(abs(vUv.x),vUv.y); float ch=abs(p.y)+(p.x-.17)*1.; float sd=step(0.,vUv.x*uSide)*step(.05,abs(uSide))*(.5+.5*sin(uHit*9.)); put(o,cream,line(ch-.1,.022)*step(.1,p.x)*step(p.x,.28)*sd*(1.-uGood)); if(uGood>.5) for(int i=0;i<2;i++){ float e=abs(p.y)*.9+(p.x-.42-float(i)*.26); put(o,dark,line(e,.075)*step(abs(p.y),.4)*sd*.6); put(o,uC,line(e,.05)*step(abs(p.y),.37)*sd); }
  put(o,vec3(.95,.25,.18),line(r-.82,.02)*uArc*(1.-uGood)*(.6+.4*sin(uHit*30.)));
 } else { // sight of the bow: ring closes with the draw, dot, small steps for the drop, gold on a weak spot
  vec3 c=mix(cream,uC,uGood); float R=mix(.62,.2,uK); put(o,dark,line(r-R,.028)*.45*uB); put(o,c,line(r-R,.013)*uB); float dt=max(uB,uGood); put(o,dark,.6*(1.-smoothstep(.03,.05,r))*dt); put(o,c,(1.-smoothstep(.016,.03,r))*dt); put(o,uC,line(r-.13,.02)*uGood);
  put(o,c,line(r-.2,.008)*.5*uB); for(int i=0;i<3;i++){ float y=i==0?uPins.x:i==1?uPins.y:uPins.z; put(o,c,(1.-smoothstep(.006,.014,abs(vUv.y+y)))*step(abs(vUv.x),.07-float(i)*.016)*.75*step(.001,y)*uPins.w); }
  float t=(a+3.14159)/6.28318; put(o,uC,line(r-R-.06,.016)*step(t,uArc)*.9);
 }
 gl_FragColor=vec4(o.rgb,o.a*uA);
#include <colorspace_fragment>
}`;
const quad = new THREE.PlaneGeometry(1, 1);

export class Gauge {
  constructor(g, mode = 0) {
    this.g = g; const u = { uMode: { value: mode }, uK: { value: 1 }, uT: { value: 0.42 }, uW: { value: 0.06 }, uHit: { value: 0 }, uA: { value: 0 }, uArc: { value: mode === 0 ? -1 : 0 }, uSide: { value: 0 }, uB: { value: 1 }, uGood: { value: 0 }, uC: { value: new THREE.Color('#ffd36b') }, uC2: { value: new THREE.Color('#fff2d0') }, uPins: { value: new THREE.Vector4() } };
    this.u = u; this.mesh = new THREE.Mesh(quad, new THREE.ShaderMaterial({ uniforms: u, vertexShader: VERT, fragmentShader: GAUGE, transparent: true, depthTest: false, depthWrite: false, toneMapped: false })); this.mesh.renderOrder = 60 + mode; this.mesh.visible = false; this.mesh.frustumCulled = false; this.want = 0; this.size = 0.2; this.at = new THREE.Vector3(); g.scene.add(this.mesh);
  }
  /** size = share of the picture height */
  show(at, size = 0.2, color) { this.at.copy(at); this.size = size; this.want = 1; if (color) this.u.uC.value.set(color); return this; }
  hide() { this.want = 0; }
  update(dt) {
    const u = this.u, m = this.mesh, c = this.g.camera; u.uA.value = damp(u.uA.value, this.want, 14, dt); m.visible = u.uA.value > 0.01; if (!m.visible) return;
    m.position.copy(this.at); m.quaternion.copy(c.quaternion); const d = Math.max(0.3, V.copy(this.at).sub(c.position).dot(c.getWorldDirection(W))); m.scale.setScalar(2 * d * Math.tan(c.fov * Math.PI / 360) * this.size);
  }
  dispose() { this.mesh.removeFromParent(); this.mesh.material.dispose(); }
}

// Small text in the world. Only redrawn when the words change.
export class Label {
  constructor(g, o = {}) { this.g = g; this.cv = document.createElement('canvas'); this.cv.width = 1024; this.cv.height = 320; this.tex = new THREE.CanvasTexture(this.cv); this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 4; this.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.tex, transparent: true, depthTest: false, depthWrite: false, toneMapped: false, opacity: 0, fog: false })); this.s.renderOrder = 70; this.s.visible = false; g.scene.add(this.s); this.want = 0; this.at = new THREE.Vector3(); this.size = o.size || 0.12; this.key = ''; }
  set(at, big, small = '', o = {}) {
    this.at.copy(at); this.want = 1; if (o.size) this.size = o.size; const k = big + '|' + small + '|' + (o.stars ?? '') + (o.color || ''); if (k === this.key) return; this.key = k; const x = this.cv.getContext('2d'), w = 1024; x.clearRect(0, 0, w, 320); x.textAlign = 'center'; x.lineJoin = 'round';
    const put = (t, y, px, f, c) => { x.font = `${f} ${px}px Ringcut, Georgia, serif`; const m = x.measureText(t).width; if (m > w - 40) x.font = `${f} ${px * (w - 40) / m}px Ringcut, Georgia, serif`; x.lineWidth = px * 0.24; x.strokeStyle = 'rgba(18,12,24,.78)'; x.strokeText(t, w / 2, y); x.fillStyle = c; x.fillText(t, w / 2, y); };
    if (big) put(big, 120, 84, '700', o.color || '#fff3d6'); if (small) put(small, 196, 46, '500', '#f1dfb8'); if (o.stars !== undefined) for (let i = 0; i < 3; i++) { const cx = w / 2 + (i - 1) * 74, on = i < o.stars; x.beginPath(); x.arc(cx, 264, 22, 0, TAU); x.lineWidth = 16; x.strokeStyle = 'rgba(18,12,24,.7)'; x.stroke(); x.lineWidth = 9; x.strokeStyle = on ? '#ffd36b' : 'rgba(255,243,214,.28)'; x.stroke(); }
    this.tex.needsUpdate = true;
  }
  hide() { this.want = 0; }
  update(dt) { const s = this.s, c = this.g.camera, m = s.material; m.opacity = damp(m.opacity, this.want, 10, dt); s.visible = m.opacity > 0.01; if (!s.visible) return; s.position.copy(this.at); const d = Math.max(0.3, V.copy(this.at).sub(c.position).dot(c.getWorldDirection(W))), h = 2 * d * Math.tan(c.fov * Math.PI / 360) * this.size * 2.2; s.scale.set(h * 3.2, h, 1); }
  dispose() { this.s.removeFromParent(); this.tex.dispose(); this.s.material.dispose(); }
}

// Little flying things: one draw call, no garbage.
const PV = `attribute vec4 aP; attribute vec4 aC; varying vec4 vC; varying float vK; uniform float uH; void main(){ vC=aC; vK=aP.w; vec4 p=modelViewMatrix*vec4(aP.xyz,1.); gl_Position=projectionMatrix*p; gl_PointSize=max(1.5,abs(aP.w)*uH/-p.z); }`;
const PF = `varying vec4 vC; varying float vK; void main(){ vec2 q=gl_PointCoord*2.-1.; float d=vK<0.?length(q):max(abs(q.x*.8+q.y*.6),abs(q.y*.8-q.x*.6)); float a=vK<0.?smoothstep(1.,.2,d):1.-smoothstep(.78,.86,d); if(vC.a*a<.02) discard; gl_FragColor=vec4(vC.rgb*(vK<0.?1.:(.75+.25*(1.-q.y))),vC.a*a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
export class Bits {
  constructor(g, n = 260) { this.g = g; this.n = n; this.i = 0; this.p = new Float32Array(n * 4); this.c = new Float32Array(n * 4); this.v = new Float32Array(n * 3); this.l = new Float32Array(n * 4); this.live = 0; const G = (this.geo = new THREE.BufferGeometry()); G.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); G.setAttribute('aP', new THREE.BufferAttribute(this.p, 4)); G.setAttribute('aC', new THREE.BufferAttribute(this.c, 4)); this.u = { uH: { value: 500 } }; this.mesh = new THREE.Points(G, new THREE.ShaderMaterial({ uniforms: this.u, vertexShader: PV, fragmentShader: PF, transparent: true, depthWrite: false })); this.mesh.frustumCulled = false; this.mesh.renderOrder = 5; this.mesh.visible = false; g.scene.add(this.mesh); }
  /** kind: chip (square, falls), drop, dust, steam, spark */
  puff(at, n = 8, { color = '#caa', color2 = null, size = 0.05, speed = 2, up = 1.6, life = 0.7, kind = 'chip', spread = 0.1, dir = null } = {}) {
    const R = Math.random, soft = kind !== 'chip'; for (let q = 0; q < n; q++) { const i = this.i; this.i = (i + 1) % this.n; COL.set(color2 && R() < 0.5 ? color2 : color); const k = 0.85 + R() * 0.3; this.p[i * 4] = at.x + (R() - 0.5) * spread * 2; this.p[i * 4 + 1] = at.y + (R() - 0.5) * spread * 2; this.p[i * 4 + 2] = at.z + (R() - 0.5) * spread * 2; this.p[i * 4 + 3] = size * (0.6 + R() * 0.8) * (soft ? -1 : 1); this.c.set([COL.r * k, COL.g * k, COL.b * k, 1], i * 4); const a = R() * TAU, s = speed * (0.3 + R() * 0.7); this.v[i * 3] = Math.sin(a) * s + (dir?.x || 0); this.v[i * 3 + 1] = up * (0.5 + R() * 0.8) + (dir?.y || 0); this.v[i * 3 + 2] = Math.cos(a) * s + (dir?.z || 0); const L = life * (0.7 + R() * 0.6); this.l[i * 4] = L; this.l[i * 4 + 1] = L; this.l[i * 4 + 2] = kind === 'steam' || kind === 'dust' ? -0.3 : kind === 'spark' ? -1 : 9.5; this.l[i * 4 + 3] = kind === 'steam' ? 1 : kind === 'dust' ? 2 : 0; }
    this.live = Math.max(this.live, life * 1.4);
  }
  update(dt) {
    if (this.live <= 0) { this.mesh.visible = false; return; } this.live -= dt; this.mesh.visible = true; this.u.uH.value = this.g.renderer.domElement.height / (2 * Math.tan(this.g.camera.fov * Math.PI / 360)) * 2; const { p, c, v, l } = this;
    for (let i = 0; i < this.n; i++) { if (l[i * 4] <= 0) { c[i * 4 + 3] = 0; continue; } l[i * 4] -= dt; const k = clamp(l[i * 4] / l[i * 4 + 1]), soft = l[i * 4 + 3]; v[i * 3 + 1] -= l[i * 4 + 2] * dt; if (soft) { const f = Math.exp(-1.8 * dt); v[i * 3] *= f; v[i * 3 + 2] *= f; v[i * 3 + 1] *= f; p[i * 4 + 3] -= dt * 0.35 * (soft === 2 ? 1.4 : 0.6); } for (let j = 0; j < 3; j++) p[i * 4 + j] += v[i * 3 + j] * dt; c[i * 4 + 3] = soft ? 0.34 * k * Math.min(1, (1 - k) * 6 + 0.2) : Math.min(1, k * 3); }
    this.geo.attributes.aP.needsUpdate = this.geo.attributes.aC.needsUpdate = true;
  }
  dispose() { this.mesh.removeFromParent(); this.geo.dispose(); this.mesh.material.dispose(); }
}

// Rings on the water and dark shapes under it.
const RF = `varying vec2 vUv; uniform float uAge,uA,uKind,uT,uSwim; void main(){ float a=0.; vec3 c=vec3(.93,.98,1.);
 if(uKind<.5){ float r=length(vUv); for(int i=0;i<3;i++){ float R=(uAge-float(i)*.16)*.98; if(R>0.) a+=smoothstep(.05,.0,abs(r-R))*(1.-R)*(1.-float(i)*.25); } a*=uA*.75; }
 else { vec2 p=vUv; p.x+=sin(p.y*3.4+uT)*.13*uSwim*(1.-p.y)*.5; float body=p.y>-.55?length(vec2(p.x/.2,(p.y-.12)/.72)):9.; float t=p.y<-.38?abs(p.x)-(-.38-p.y)*.55:9.; float d=min(body-1.,max(t*4.,-(p.y+.98)*6.)); float fin=length(vec2((abs(p.x)-.2)/.16,(p.y-.18+abs(p.x)*.6)/.1))-1.; d=min(d,fin*.6); a=(1.-smoothstep(-.12,.22,d))*uA; c=vec3(.02,.06,.09); }
 gl_FragColor=vec4(c,a);
#include <colorspace_fragment>
}`;
const flat = new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2);
const skin = (kind) => new THREE.ShaderMaterial({ uniforms: { uAge: { value: 0 }, uA: { value: 0 }, uKind: { value: kind }, uT: { value: 0 }, uSwim: { value: 1 } }, vertexShader: VERT, fragmentShader: RF, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, side: THREE.DoubleSide });
export class Ripples {
  constructor(g) { this.g = g; this.pool = Array.from({ length: 10 }, () => { const m = new THREE.Mesh(flat, skin(0)); m.visible = false; m.renderOrder = 4; g.scene.add(m); return { m, t: 9, T: 1 }; }); }
  add(x, y, z, r = 0.8, time = 1.4, power = 1) { const o = this.pool.reduce((a, b) => (a.t / a.T > b.t / b.T ? a : b)); o.t = 0; o.T = time; o.p = power; o.m.position.set(x, y + 0.03, z); o.m.scale.setScalar(r); o.m.visible = true; }
  update(dt) { for (const o of this.pool) { if (o.t >= o.T) { o.m.visible = false; continue; } o.t += dt; const u = o.m.material.uniforms, k = o.t / o.T; u.uAge.value = k * 1.32; u.uA.value = (1 - k) * o.p; } }
  dispose() { for (const o of this.pool) { o.m.removeFromParent(); o.m.material.dispose(); } }
}
/** The dark shape of a fish below the surface. Head to +z like every body in the game. */
export function shadowFish(g) { const m = new THREE.Mesh(flat.clone().rotateY(Math.PI), skin(1)); m.renderOrder = 3; g.scene.add(m); m.u = m.material.uniforms; return m; }
