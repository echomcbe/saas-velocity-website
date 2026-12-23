// Smoke from chimneys and steam from hot water. Every 'smoke' and 'steam' spot near the camera shares one draw call of soft moving puffs.
import * as THREE from 'three';

const N = 7; // puffs in one column
export class Puffs {
  constructor(M, max = 20) {
    this.max = max; this.key = ''; const g = (this.geo = new THREE.InstancedBufferGeometry()); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
    this.a = new THREE.InstancedBufferAttribute(new Float32Array(max * N * 4), 4); this.b = new THREE.InstancedBufferAttribute(new Float32Array(max * N * 4), 4); g.setAttribute('aA', this.a); g.setAttribute('aB', this.b); g.instanceCount = 0;
    const U = M.U; this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: true, uniforms: THREE.UniformsUtils.clone(THREE.UniformsLib.fog), vertexShader: /* glsl */`
      #include <common>
      #include <fog_pars_vertex>
      attribute vec4 aA,aB; uniform float uPT,uPWind; varying vec2 vQ; varying float vA,vS,vD;
      void main(){ float smoke=aB.z,s=aA.w,l=fract(uPT*(smoke>.5?.075:.14)*(.8+.4*fract(aB.x*7.3))+aB.y+aB.x); vS=aB.x*13.+floor(uPT*.1+aB.y); float H=(smoke>.5?9.:3.4)*s;
        vec3 c=aA.xyz; c.y+=l*H*(1.-.25*l); float w=l*l*H*.42*uPWind; c.x+=w*.8+sin(uPT*.7+aB.x*20.+l*4.)*.22*s*l; c.z+=w*.55+cos(uPT*.6+aB.x*31.+l*5.)*.22*s*l;
        float r=s*(smoke>.5?mix(.32,1.9,pow(l,.8)):mix(.35,1.25,l)); vec3 rt=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),up=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]); float an=aB.x*6.28+l*(fract(aB.x*3.1)-.5)*2.; vec2 k=mat2(cos(an),sin(an),-sin(an),cos(an))*position.xy; c+=(rt*k.x+up*k.y)*r;
        vQ=position.xy; vD=smoke; float d=distance(c,cameraPosition); vA=smoothstep(0.,.14,l)*pow(1.-l,1.3)*(smoke>.5?.5:.42)*smoothstep(1.2,5.,d)*smoothstep(330.,230.,d); vec4 mvPosition=viewMatrix*vec4(c,1.); gl_Position=projectionMatrix*mvPosition;
        #include <fog_vertex>
      }`, fragmentShader: /* glsl */`
      #include <common>
      #include <fog_pars_fragment>
      precision highp sampler2DArray; uniform sampler2DArray tPA; uniform float uPNight; uniform vec3 uPHor,uPZen,uPSunC; varying vec2 vQ; varying float vA,vS,vD;
      void main(){ float r=length(vQ),n=texture(tPA,vec3(vQ*.16+vS*.37,0.)).r+.5*texture(tPA,vec3(vQ*.4-vS*.21,0.)).r; float a=smoothstep(1.,.15,r+(n-.75)*.9)*vA; if(a<.004) discard;
        vec3 li=uPHor*.62+uPZen*.18+uPSunC*.10+vec3(.012,.014,.022)*uPNight; vec3 col=li*mix(vec3(1.),vec3(.50,.47,.46),vD)*(.86+.2*vQ.y); gl_FragColor=vec4(col,a);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }` }); Object.assign(this.mat.uniforms, U); this.mesh = new THREE.Mesh(g, this.mat); this.mesh.frustumCulled = false; this.mesh.renderOrder = 6; this.mesh.visible = false; this.mesh.matrixAutoUpdate = false;
  }
  /** Picks the nearest columns again. Called a few times a second; writes only when something changed. */
  pick(on, pos) {
    const L = []; let key = ''; for (const s of on) { if (!s.spots || !s.view) continue; if (Math.hypot(s.p.x - pos.x, s.p.z - pos.z) > s.p.r + 300) continue; key += s.p.id + ','; for (const q of s.spots) if (q.kind === 'smoke' || q.kind === 'steam') L.push([0, q.x + s.p.x, q.y + s.p.y, q.z + s.p.z, q.s || 1, q.kind === 'smoke' ? 1 : 0]); }
    key += L.length > this.max ? `${Math.round(pos.x / 30)},${Math.round(pos.z / 30)}` : ''; if (key === this.key) return; this.key = key; for (const q of L) q[0] = Math.hypot(q[1] - pos.x, q[3] - pos.z); L.sort((a, b) => a[0] - b[0]); const n = Math.min(this.max, L.length), A = this.a.array, B = this.b.array;
    for (let i = 0, k = 0; i < n; i++) { const [, x, y, z, s, smoke] = L[i], seed = Math.abs(Math.sin(x * 12.9 + z * 78.2) * 43758.5) % 1; for (let j = 0; j < N; j++, k += 4) { A[k] = x; A[k + 1] = y; A[k + 2] = z; A[k + 3] = s; B[k] = (seed + j * .618) % 1; B[k + 1] = j / N - ((seed + j * .618) % 1) + 1; B[k + 2] = smoke; } } this.a.needsUpdate = this.b.needsUpdate = true; this.geo.instanceCount = n * N; this.mesh.visible = n > 0;
  }
  dispose() { this.geo.dispose(); this.mat.dispose(); this.mesh.parent?.remove(this.mesh); }
}
