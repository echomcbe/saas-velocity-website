// The light of things that want to be found: a soft pulse, a breath of light that stands above the grass at dusk and at night, and slow sparks. One draw call for all of them.
//   const B = new Beacon(scene);  id = B.add({x, y, z, color, size, tall, kind})   B.move(id, x, y, z)   B.dim(id, 0..1)   B.remove(id)   B.update(t, night 0..1, still)
import * as THREE from 'three';

const MAX = 26, PER = 8; // one halo, one breath, six sparks
export class Beacon {
  constructor(scene) {
    this.scene = scene; this.slots = Array(MAX).fill(null); const g = (this.geo = new THREE.InstancedBufferGeometry()), q = new THREE.PlaneGeometry(2, 2); g.index = q.index; g.setAttribute('position', q.attributes.position); this.n = MAX * PER; g.instanceCount = 0;
    const A = (n) => { const b = new THREE.InstancedBufferAttribute(new Float32Array(this.n * n), n); b.setUsage(THREE.DynamicDrawUsage); return b; }; this.P = A(4); this.C = A(4); this.K = A(4); g.setAttribute('iP', this.P); g.setAttribute('iC', this.C); g.setAttribute('iK', this.K);
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uN: { value: 0 }, uS: { value: 1 } },
      vertexShader: `attribute vec4 iP, iC, iK; uniform float uT, uN, uS; varying vec2 q; varying vec4 c; varying float k; void main(){ q=position.xy; k=iK.x; float ph=iK.y, tall=iK.z, dim=iK.w, w=2.*3.14159*uT/3.4+ph; float puls=.5+.5*sin(w); puls=puls*puls*(3.-2.*puls); vec3 p=iP.xyz; vec4 m; float far=length((viewMatrix*vec4(p,1.)).xyz); float a=dim*smoothstep(95.,60.,far)*smoothstep(.6,2.2,far);
        if(k<.5){ float s=iP.w*(.75+.5*puls)*(1.+.5*uN)*(1.+far*.012); m=viewMatrix*vec4(p,1.); vec3 d=normalize(m.xyz); m.xyz-=d*min(.6,far*.2); m.xy+=position.xy*s; a*=mix(.34,.62,uN)*(.35+.65*puls); }
        else if(k<1.5){ float h=tall*(.75+.35*puls); m=viewMatrix*vec4(p+vec3(0.,h*(position.y*.5+.5),0.),1.); m.x+=position.x*iP.w*.34*(1.+far*.01); a*=(.05+.62*uN)*(.4+.6*puls); }
        else { float u=fract(uT*.16*(.7+.3*uS)+ph*.159), an=ph*3.7+uT*.5*uS, r=iP.w*(.35+.5*fract(ph*5.3)); m=viewMatrix*vec4(p+vec3(cos(an)*r,-.15+u*(1.+tall*.32),sin(an)*r),1.); float s=(.018+.022*fract(ph*7.7))*(1.+far*.035); m.xy+=position.xy*s; a*=sin(u*3.1416)*(.55+.45*uN)*1.6; }
        c=vec4(iC.rgb,a); gl_Position=projectionMatrix*m; }`,
      fragmentShader: `varying vec2 q; varying vec4 c; varying float k; void main(){ float r=length(q), a; vec3 o=c.rgb; if(k<.5){ a=pow(max(0.,1.-r),2.2)+.5*exp(-r*r*30.); o=mix(o,vec3(1.),.45*exp(-r*r*18.)); } else if(k<1.5){ float x=abs(q.x), y=q.y*.5+.5; a=pow(max(0.,1.-x),2.4)*smoothstep(1.,.05,y)*smoothstep(0.,.08,y)*.55; o=mix(o,vec3(1.),.35*pow(max(0.,1.-x),8.)); } else { a=smoothstep(1.,.0,r); a*=a; o=mix(o,vec3(1.),.6); } a*=c.a; if(a<.002) discard; gl_FragColor=vec4(o*a*1.5,a); }` });
    this.mesh = new THREE.Mesh(g, this.mat); this.mesh.frustumCulled = false; this.mesh.renderOrder = 18; this.mesh.visible = false; this.mesh.name = 'beacons'; scene.add(this.mesh);
  }
  add(o) { const i = this.slots.indexOf(null); if (i < 0) return -1; this.slots[i] = o; const c = new THREE.Color(o.color || '#ffe0a0'); for (let k = 0; k < PER; k++) { const j = i * PER + k; this.C.setXYZW(j, c.r, c.g, c.b, 1); this.K.setXYZW(j, k === 0 ? 0 : k === 1 ? 1 : 2, i * 1.7 + (k > 1 ? k * 1.047 : 0), o.tall ?? 3.4, 1); } this.C.needsUpdate = this.K.needsUpdate = true; this.move(i, o.x, o.y, o.z); this.count(); return i; }
  move(i, x, y, z) { const o = this.slots[i]; if (!o) return; for (let k = 0; k < PER; k++) this.P.setXYZW(i * PER + k, x, y + (k === 1 ? -0.1 : 0.25), z, o.size ?? 0.9); this.P.needsUpdate = true; }
  dim(i, v) { if (!this.slots[i]) return; for (let k = 0; k < PER; k++) this.K.setW(i * PER + k, v); this.K.needsUpdate = true; }
  /** 0..1, the breath of one light right now */
  pulse(i, t) { const w = (2 * Math.PI * t) / 3.4 + i * 1.7, p = 0.5 + 0.5 * Math.sin(w); return p * p * (3 - 2 * p); }
  remove(i) { if (i < 0 || !this.slots[i]) return; this.dim(i, 0); this.slots[i] = null; this.count(); }
  count() { let n = 0; this.slots.forEach((s, i) => { if (s) n = i + 1; }); this.geo.instanceCount = n * PER; this.mesh.visible = n > 0; }
  update(t, night, still) { const u = this.mat.uniforms; u.uT.value = t; u.uN.value = night; u.uS.value = still ? 0.2 : 1; }
  dispose() { this.mesh.removeFromParent(); this.geo.dispose(); this.mat.dispose(); }
}
