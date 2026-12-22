import * as THREE from 'three';
import { G, Pass, GLSL_COMMON } from './gfx.js';
import { smooth, clamp } from './util.js';

const KEYS = [ // sun height, zenith, horizon, glow, sunlight, ambient
  [-0.3, [0.004, 0.009, 0.026], [0.014, 0.026, 0.055], [0.0, 0.0, 0.0], [0.20, 0.30, 0.52], [0.050, 0.078, 0.150]],
  [-0.08, [0.03, 0.05, 0.14], [0.36, 0.15, 0.13], [0.8, 0.22, 0.10], [0.10, 0.10, 0.16], [0.09, 0.09, 0.16]],
  [0.03, [0.09, 0.17, 0.38], [1.02, 0.50, 0.24], [2.1, 0.75, 0.22], [2.6, 1.05, 0.36], [0.36, 0.33, 0.42]],
  [0.2, [0.11, 0.27, 0.58], [0.92, 0.72, 0.50], [1.7, 1.0, 0.45], [4.0, 2.55, 1.35], [0.46, 0.50, 0.60]],
  [0.5, [0.075, 0.235, 0.60], [0.52, 0.72, 0.92], [1.1, 0.95, 0.7], [4.1, 3.65, 3.05], [0.40, 0.50, 0.62]],
  [1.1, [0.06, 0.21, 0.58], [0.48, 0.70, 0.92], [1.0, 0.95, 0.8], [4.2, 3.85, 3.35], [0.42, 0.53, 0.66]],
];
const mix3 = (o, i, a, b, t) => o.setRGB(a[i][0] + (b[i][0] - a[i][0]) * t, a[i][1] + (b[i][1] - a[i][1]) * t, a[i][2] + (b[i][2] - a[i][2]) * t);

export class Sky {
  constructor(quality) {
    this.tod = 16.6; this.w = quality.sky; this.h = quality.sky / 3; this.slice = 0;
    this.rt = new THREE.WebGLRenderTarget(this.w, this.h, { type: THREE.HalfFloatType, depthBuffer: false, wrapS: THREE.RepeatWrapping });
    this.pass = new Pass(/* glsl */`
      float den(vec3 p){ vec2 q=p.xz*.000105+vec2(uTime*.00055,uTime*.0002); float k=clamp((p.y-520.)/520.,0.,1.);
        float b=textureLod(uNoise,q,0.).r*.62+textureLod(uNoise,q*2.7+.3,0.).g*.38; float c=b-mix(.60,.36,uCover)-k*k*.16-(1.-smoothstep(0.,.12,k))*.12; if(c<=0.) return 0.;
        float e=textureLod(uNoise,q*9.+vec2(p.y*.0011,-uTime*.0012),0.).r*.6+textureLod(uNoise,q*26.+p.y*.002,0.).a*.4; return clamp(c*5.5-e*.62,0.,1.); }
      void main(){ float az=(vUv.x-.5)*6.2831853, y=pow(clamp((vUv.y-.008)/.985,0.,1.),2.); vec3 d=vec3(cos(az)*sqrt(1.-y*y),y,sin(az)*sqrt(1.-y*y));
        float mu=max(dot(d,uTrueSun),0.); vec3 col=mix(uHor,uZen,1.-exp(-y*4.4)); col+=uGlowCol*(pow(mu,5.)*.22*(1.-y*.7)+pow(mu,40.)*.45);
        vec3 bg=col; float T=1.; vec3 S=vec3(0.); float yy=y+.035; float t0=520./yy,t1=1040./yy; float fade=exp(-t0*.000105);
        if(fade>.03){ const int N=CLOUD_STEPS; float dt=(t1-t0)/float(N); float ds=min(dt,120.); float j=hash12(gl_FragCoord.xy+fract(uTime*7.13)*91.); 
          for(int i=0;i<N;i++){ vec3 p=d*(t0+(float(i)+j)*dt); p.y=520.+(float(i)+j)/float(N)*520.; float c=den(p); if(c>.01){ float l=den(p+uSunDir*60.)+den(p+uSunDir*150.)*1.4; float be=exp(-l*1.55)*.85+exp(-l*.4)*.15; 
            float ph=.45+1.5*pow(mu,9.)+.35*mu; float k=float(i)/float(N); vec3 lit=uSunCol*be*ph*.36+mix(uHor*.5,uZen*1.6+uHor*.45,k)*.75+uGlowCol*pow(mu,12.)*.25*be; float a=1.-exp(-c*ds*.021); S+=T*a*lit; T*=1.-a; if(T<.03) break; } }
          col=mix(bg,bg*T+S,smoothstep(.03,.4,fade)); }
        gl_FragColor=vec4(min(col,vec3(24.)),T); }`, {}, { defines: { CLOUD_STEPS: quality.clouds }, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.ConstantAlphaFactor, blendDst: THREE.OneMinusConstantAlphaFactor, blendAlpha: 1 });
    G.uSkyMap.value = this.rt.texture;
    const mat = new THREE.ShaderMaterial({
      uniforms: G, side: THREE.BackSide, depthWrite: false,
      vertexShader: 'varying vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }',
      fragmentShader: `varying vec3 vD; ${GLSL_COMMON}
        void main(){ vec3 d=normalize(vD); vec4 s=textureLod(uSkyMap,skyUV(d),0.); vec3 c=s.rgb; float T=s.a;
          float mu=dot(d,uTrueSun); c+=uGlowCol*smoothstep(.99965,.9999,mu)*40.*T*smoothstep(-.03,.02,d.y); 
          if(uNight>.01&&d.y>0.){ vec3 q=d*190.; vec3 id=floor(q); float h=fract(sin(dot(id,vec3(12.9,78.2,37.7)))*43758.5); float st=smoothstep(.35,.0,length(fract(q)-.5))*step(.985,h); c+=vec3(.8,.9,1.2)*st*(.5+.5*sin(uTime*2.+h*900.))*2.2*uNight*T*smoothstep(0.,.2,d.y);
            float band=textureLod(uNoise,d.xz*.7/(d.y+.6),0.).r; c+=vec3(.05,.06,.11)*smoothstep(.45,.8,band)*uNight*T*smoothstep(.75,.2,abs(d.x*.7+d.z*.3));
            float md=dot(d,uSunDir); c+=vec3(.9,1.,1.15)*(smoothstep(.9994,.9997,md)*3.+pow(max(md,0.),700.)*.35)*uNight*T;
            float az=atan(d.x,d.z); float aw=textureLod(uNoise,vec2(az*.32+uTime*.004,uTime*.006),0.).r; float cur=smoothstep(.16,.0,abs(d.y-.2-aw*.28))*smoothstep(1.5,.4,abs(az)); float ray=textureLod(uNoise,vec2(az*4.+aw,uTime*.02),0.).g; c+=mix(vec3(.08,.9,.45),vec3(.5,.15,.8),smoothstep(.2,.6,d.y))*cur*(.3+ray)*.32*uNight*T; }
          gl_FragColor=vec4(c,1.); }`,
    });
    this.dome = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), mat); this.dome.frustumCulled = false; this.dome.renderOrder = -10;
    this.sun = new THREE.DirectionalLight(0xffffff, 1); this.sun.castShadow = true; this.sun.shadow.mapSize.set(quality.shadow, quality.shadow);
    const c = this.sun.shadow.camera; this.ext = quality.shadowExt; c.left = c.bottom = -this.ext; c.right = c.top = this.ext; c.near = 10; c.far = 520; this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 0.05;
    this.hemi = new THREE.HemisphereLight(0xffffff, 0x445533, 1);
    this.apply();
  }
  apply() {
    const a = (this.tod - 6) / 12 * Math.PI, s = G.uTrueSun.value; s.set(Math.cos(a), Math.sin(a) * 0.84, -0.42 - 0.12 * Math.sin(a)).normalize();
    let i = 0; while (i < KEYS.length - 2 && s.y > KEYS[i + 1][0]) i++;
    const A = KEYS[i], B = KEYS[i + 1], t = clamp((s.y - A[0]) / (B[0] - A[0]));
    mix3(G.uZen.value, 1, A, B, t); mix3(G.uHor.value, 2, A, B, t); mix3(G.uGlowCol.value, 3, A, B, t); mix3(G.uSunCol.value, 4, A, B, t); mix3(G.uAmb.value, 5, A, B, t);
    G.uNight.value = smooth(0.02, -0.14, s.y);
    const L = G.uSunDir.value; if (s.y > -0.06) L.copy(s).setY(Math.max(s.y, 0.025)).normalize(); else L.set(-s.x * 0.7, 0.62, 0.35).normalize();
    const f = s.y > -0.06 ? smooth(-0.06, 0.06, s.y) : smooth(-0.06, -0.16, s.y); this.sun.color.copy(G.uSunCol.value); this.sun.intensity = Math.max(0.02, f);
    this.hemi.color.copy(G.uAmb.value); this.hemi.groundColor.setRGB(0.10, 0.10, 0.07).lerp(G.uAmb.value, 0.25); this.hemi.intensity = 2.0;
  }
  full(r) { const t = G.uTime.value; for (let i = 0; i < 6; i++) { G.uTime.value = t + i * 0.031; this.pass.mat.blendAlpha = 1 / (i + 1); this.pass.render(r, this.rt); } G.uTime.value = t; this.pass.mat.blendAlpha = 0.3; }
  update(r, dt, focus, freeze) {
    if (!freeze) this.tod = (this.tod + dt / 52) % 24; // a full day is about 21 minutes
    if (this.tod > 20.5 || this.tod < 4.5) this.tod = (this.tod + dt / 70) % 24; // nights pass faster
    this.apply();
    const k = 12, w = this.w / k; this.rt.scissorTest = true; this.rt.scissor.set(Math.floor(this.slice * w), 0, Math.ceil(w), this.h); this.pass.render(r, this.rt); this.rt.scissorTest = false; this.slice = (this.slice + 1) % k;
    const tx = this.ext * 2 / this.sun.shadow.mapSize.x * 4; // snap to avoid shimmer
    const fx = Math.round(focus.x / tx) * tx, fz = Math.round(focus.z / tx) * tx;
    this.sun.target.position.set(fx, focus.y, fz); this.sun.position.copy(this.sun.target.position).addScaledVector(G.uSunDir.value, 260); this.sun.target.updateMatrixWorld();
  }
}
