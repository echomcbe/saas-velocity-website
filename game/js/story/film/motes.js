// Light in small pieces: dust, sparks, snow, falling rings, streams of life. All of it moves on the graphics card.
import * as THREE from 'three';
import { CLOCK, NOISE } from './stone.js';
import { rng } from '../../util.js';

const SHAPE = { dot: 0, ring: 1, flake: 2, streak: 3, puff: 4 };
/** Points that live in a box around `at` and drift. o: n, box [w,h,d], at, size, color or colors[], drift [x,y,z] per second, sway, shape, add (light) or solid, twinkle */
export class Motes {
  constructor(set, o = {}) {
    const n = o.n || 200, r = rng(o.seed || 7), B = o.box || [20, 10, 20], p = new Float32Array(n * 3), s = new Float32Array(n * 4), c = new Float32Array(n * 3), C = new THREE.Color(), cols = o.colors || [o.color || '#ffe2b0']; for (let i = 0; i < n; i++) { p[i * 3] = r() * B[0]; p[i * 3 + 1] = r() * B[1]; p[i * 3 + 2] = r() * B[2]; s[i * 4] = r(); s[i * 4 + 1] = r(); s[i * 4 + 2] = r(); s[i * 4 + 3] = r(); C.set(cols[Math.floor(r() * cols.length)]); c[i * 3] = C.r; c[i * 3 + 1] = C.g; c[i * 3 + 2] = C.b; }
    const g = (this.geo = new THREE.BufferGeometry()); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aS', new THREE.BufferAttribute(s, 4)); g.setAttribute('aC', new THREE.BufferAttribute(c, 3)); this.k = { value: o.k ?? 1 }; this.size = { value: o.size ?? 0.05 }; this.drift = { value: new THREE.Vector3(...(o.drift || [0.05, 0.03, 0.02])) }; this.at = { value: new THREE.Vector3(...(o.at || [0, 0, 0])) };
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, blending: o.solid ? THREE.NormalBlending : THREE.AdditiveBlending, uniforms: { uFT: CLOCK, uK: this.k, uSize: this.size, uD: this.drift, uAt: this.at, uB: { value: new THREE.Vector3(...B) }, uSway: { value: o.sway ?? 0.3 }, uTw: { value: o.twinkle ?? 0.5 }, uH: { value: 540 }, uG: { value: o.glow ?? 1.5 } }, defines: { SH: SHAPE[o.shape || 'dot'] },
      vertexShader: `attribute vec4 aS; attribute vec3 aC; uniform float uFT,uSize,uSway,uTw,uH,uK; uniform vec3 uD,uAt,uB; varying vec3 vC; varying vec4 vS; varying float vA; void main(){ vec3 q=mod(position+uD*uFT*(.6+.8*aS.x)+uB,uB)-uB*.5; q.x+=sin(uFT*(.4+aS.y)+aS.x*40.)*uSway; q.z+=cos(uFT*(.3+aS.z)+aS.y*40.)*uSway; q.y+=sin(uFT*(.5+aS.w*.5)+aS.z*40.)*uSway*.4; vec3 e=abs(q)/(uB*.5); vA=smoothstep(1.,.8,max(e.x,max(e.y,e.z))); vA*=1.-uTw+uTw*sin(uFT*(1.+3.*aS.y)+aS.w*60.); vA*=step(aS.w,uK)*1.; vC=aC; vS=aS; vec4 m=modelViewMatrix*vec4(q+uAt,1.); gl_Position=projectionMatrix*m; gl_PointSize=min(uSize*(.45+1.1*aS.x*aS.x)*projectionMatrix[1][1]*uH/max(.2,-m.z),220.); vA*=smoothstep(.3,1.4,-m.z); }`,
      fragmentShader: `uniform float uFT,uG; varying vec3 vC; varying vec4 vS; varying float vA; void main(){ vec2 q=gl_PointCoord*2.-1.; float a=0.;
        #if SH==1
        float t=uFT*(1.+2.*vS.y)+vS.x*9.; q=mat2(cos(t),-sin(t),sin(t),cos(t))*q; q.x/=.35+.6*abs(sin(t*.7+vS.z*6.)); float r=length(q); a=smoothstep(.26,.10,abs(r-.62))+.25*smoothstep(1.,.2,r);
        #elif SH==2
        float r=length(q); a=smoothstep(1.,.35,r)*.9;
        #elif SH==3
        a=smoothstep(.055,.0,abs(q.x+q.y*.085))*smoothstep(1.,.2,abs(q.y))*.6;
        #elif SH==4
        float r=length(q); a=pow(max(0.,1.-r),1.6)*.35;
        #else
        float r=length(q); a=pow(max(0.,1.-r),2.2)+.6*smoothstep(.3,.0,r);
        #endif
        a*=vA; if(a<.003) discard; gl_FragColor=vec4(vC*uG,a); }` });
    this.obj = new THREE.Points(g, this.mat); this.obj.frustumCulled = false; this.obj.renderOrder = 5; set.scene.add(this.obj); set.actors.push(this);
  }
  update() { this.mat.uniforms.uH.value = (globalThis.game?.renderer?.domElement.height || 540) * 0.5; } dispose() { this.geo.dispose(); this.mat.dispose(); this.obj.removeFromParent(); }
}

/** A ribbon of light along a curve: a stream of life, a falling ring, a comet. head and tail 0..1 say which part can be seen. */
export class Stream {
  constructor(set, pts, o = {}) {
    const N = o.seg || 72, curve = new THREE.CatmullRomCurve3(pts.map((p) => (p.isVector3 ? p : new THREE.Vector3(...p)))); this.curve = curve; const p = [], t = [], uv = [], ix = [], a = new THREE.Vector3(), b = new THREE.Vector3(); for (let i = 0; i <= N; i++) { const u = i / N; curve.getPoint(u, a); curve.getTangent(u, b); for (const s of [-1, 1]) { p.push(a.x, a.y, a.z); t.push(b.x, b.y, b.z); uv.push(u, s); } if (i < N) { const q = i * 2; ix.push(q, q + 1, q + 2, q + 2, q + 1, q + 3); } }
    const g = (this.geo = new THREE.BufferGeometry()); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aT', new THREE.Float32BufferAttribute(t, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); this.u = { uFT: CLOCK, uHead: { value: o.head ?? 1 }, uTail: { value: o.tail ?? 1 }, uW: { value: o.width ?? 0.2 }, uC: { value: new THREE.Color(o.color || '#ffd27a') }, uG: { value: o.glow ?? 2.2 }, uK: { value: o.k ?? 1 }, uSeed: { value: o.seed ?? Math.random() * 50 }, uFlow: { value: o.flow ?? 1 } };
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: this.u,
      vertexShader: `attribute vec3 aT; uniform float uW,uHead,uTail; varying vec2 vU; void main(){ vec4 m=modelViewMatrix*vec4(position,1.); vec3 T=normalize((modelViewMatrix*vec4(aT,0.)).xyz); vec3 S=normalize(cross(T,normalize(m.xyz))); float k=(uHead-uv.x)/max(uTail,.001); float w=uW*smoothstep(-.02,.03,k)*pow(clamp(1.-k,0.,1.),.7); m.xyz+=S*uv.y*w; vU=uv; gl_Position=projectionMatrix*m; }`,
      fragmentShader: `${NOISE} uniform float uFT,uHead,uTail,uG,uK,uSeed,uFlow; uniform vec3 uC; varying vec2 vU; void main(){ float k=(uHead-vU.x)/max(uTail,.001); if(k<-.02||k>1.) discard; float n=fN(vec3(vU.x*16.-uFT*3.*uFlow,vU.y*2.2,uSeed))*.6+fN(vec3(vU.x*42.-uFT*6.*uFlow,vU.y*4.,uSeed+4.))*.4; float e=1.-abs(vU.y); float a=pow(e,1.3)*(.25+1.1*smoothstep(.35,.75,n))*pow(1.-clamp(k,0.,1.),1.1); float core=pow(e,5.)*smoothstep(.14,0.,k); vec3 c=mix(uC,vec3(1.),.25*pow(e,4.)+core*.7)*(uG+core*4.); gl_FragColor=vec4(c,clamp(a+core,0.,1.)*uK); }` });
    this.obj = new THREE.Mesh(g, this.mat); this.obj.frustumCulled = false; this.obj.renderOrder = 6; set.scene.add(this.obj); set.actors.push(this);
  }
  set(head, tail, k) { this.u.uHead.value = head; if (tail !== undefined) this.u.uTail.value = tail; if (k !== undefined) this.u.uK.value = k; this.obj.visible = head > 0.001 && head - this.u.uTail.value < 1 && this.u.uK.value > 0.002; }
  point(t, out) { return this.curve.getPoint(Math.max(0, Math.min(1, t)), out); }
  update() {} dispose() { this.geo.dispose(); this.mat.dispose(); this.obj.removeFromParent(); }
}

/** A soft round light that always looks at you: lamps, eyes, sparks, the heart of a ring. */
export class Flare {
  constructor(set, o = {}) { this.u = { uC: { value: new THREE.Color(o.color || '#ffd9a0') }, uA: { value: o.k ?? 1 }, uFT: CLOCK, uF: { value: o.flicker ?? 0 } }; this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: o.depth !== false, toneMapped: false, blending: THREE.AdditiveBlending, uniforms: this.u, vertexShader: 'varying vec2 v; void main(){ v=position.xy*2.; vec4 m=modelViewMatrix*vec4(0.,0.,0.,1.); float s=length(modelMatrix[0].xyz); m.xy+=position.xy*s; m.z+=s*.02; gl_Position=projectionMatrix*m; }', fragmentShader: 'uniform vec3 uC; uniform float uA,uFT,uF; varying vec2 v; void main(){ float d=length(v); if(d>1.) discard; float f=1.-uF*(.5+.5*sin(uFT*17.+sin(uFT*7.)*3.))*.4; float a=pow(1.-d,3.)*.55+exp(-d*d*60.); gl_FragColor=vec4(mix(uC,vec3(1.),exp(-d*d*90.)*.8)*(1.+2.*exp(-d*d*40.)),a*uA*f); }' }); this.obj = new THREE.Mesh(Flare.geo ||= new THREE.PlaneGeometry(1, 1), this.mat); this.obj.scale.setScalar(o.size || 1); this.obj.renderOrder = 7; this.obj.frustumCulled = false; this.pos = this.obj.position; if (o.at) this.pos.set(...o.at); set.scene.add(this.obj); set.actors.push(this); }
  k(a) { this.u.uA.value = a; this.obj.visible = a > 0.002; } update() {} dispose() { this.mat.dispose(); this.obj.removeFromParent(); }
}
/** A flat sheet of light in the air: sun shafts, smoke lit from behind. */
export class Shaft {
  constructor(set, o = {}) { this.u = { uC: { value: new THREE.Color(o.color || '#ffdca0') }, uA: { value: o.k ?? 0.3 }, uFT: CLOCK, uS: { value: o.seed ?? 1 }, uM: { value: new THREE.Vector2(...(o.scale || [6, 1.2])) } }; this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide, blending: o.solid ? THREE.NormalBlending : THREE.AdditiveBlending, uniforms: this.u, defines: { SMOKE: o.smoke ? 1 : 0 }, vertexShader: 'varying vec2 v; varying float z; void main(){ v=uv; vec4 m=modelViewMatrix*vec4(position,1.); z=-m.z; gl_Position=projectionMatrix*m; }', fragmentShader: `${NOISE} uniform vec3 uC; uniform vec2 uM; uniform float uA,uFT,uS; varying vec2 v; varying float z; void main(){
      #if SMOKE
      vec2 q=v*uM; float w=fF(vec3(q*.7+vec2(uFT*.05,-uFT*.03),uS)); float n=fF(vec3(q*1.4+w*1.6+vec2(uFT*.09,-uFT*.05),uS+uFT*.05)); float a=smoothstep(.36,.78,n)*smoothstep(0.,.28,v.x)*smoothstep(1.,.72,v.x)*smoothstep(0.,.2,v.y)*smoothstep(1.,.45,v.y);
      #else
      float n=fF(vec3(v.x*uM.x,v.y*uM.y*.2-uFT*.02,uS+uFT*.04)); float a=smoothstep(.35,.75,n)*smoothstep(0.,.2,v.x)*smoothstep(1.,.8,v.x)*smoothstep(0.,.35,v.y)*smoothstep(1.,.9,v.y);
      #endif
      a*=smoothstep(.5,3.,z); gl_FragColor=vec4(uC,a*uA); }` }); this.obj = new THREE.Mesh(new THREE.PlaneGeometry(o.w || 10, o.h || 10), this.mat); if (o.at) this.obj.position.set(...o.at); if (o.turn) this.obj.rotation.set(...o.turn); this.obj.renderOrder = o.order ?? 4; this.obj.frustumCulled = false; set.scene.add(this.obj); set.actors.push(this); }
  k(a) { this.u.uA.value = a; this.obj.visible = a > 0.002; } update() {} dispose() { this.obj.geometry.dispose(); this.mat.dispose(); this.obj.removeFromParent(); }
}
