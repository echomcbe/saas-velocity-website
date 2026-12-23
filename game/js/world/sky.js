// Sky, sun, moon and stars. Clouds are marched into a panorama a slice at a time; every region tints its own light and air.
import * as THREE from 'three';
import { G, Pass, GLSL_COMMON, SHARED } from './gfx.js';
import { smooth, clamp, lerp } from '../util.js';

const KEYS = [ // sun height, zenith, horizon, glow, sunlight, ambient
  [-0.3, [0.008, 0.017, 0.050], [0.028, 0.050, 0.100], [0.0, 0.0, 0.0], [0.56, 0.80, 1.26], [0.150, 0.215, 0.365]],
  [-0.08, [0.036, 0.062, 0.170], [0.285, 0.165, 0.215], [0.62, 0.235, 0.175], [0.20, 0.22, 0.34], [0.275, 0.265, 0.40]],
  [0.03, [0.09, 0.17, 0.39], [1.00, 0.51, 0.27], [2.0, 0.75, 0.25], [2.7, 1.12, 0.40], [0.50, 0.44, 0.55]],
  [0.2, [0.11, 0.27, 0.58], [0.88, 0.70, 0.50], [1.6, 1.0, 0.48], [4.0, 2.65, 1.45], [0.49, 0.52, 0.63]],
  [0.5, [0.080, 0.240, 0.60], [0.52, 0.71, 0.90], [1.1, 0.95, 0.7], [4.1, 3.62, 2.98], [0.40, 0.50, 0.62]],
  [1.1, [0.062, 0.215, 0.58], [0.48, 0.69, 0.90], [1.0, 0.95, 0.8], [4.2, 3.82, 3.30], [0.42, 0.53, 0.66]],
];
const mix3 = (o, i, a, b, t) => o.setRGB(a[i][0] + (b[i][0] - a[i][0]) * t, a[i][1] + (b[i][1] - a[i][1]) * t, a[i][2] + (b[i][2] - a[i][2]) * t), lum = (c) => c.r * 0.3 + c.g * 0.59 + c.b * 0.11, tmp = new THREE.Color();

export class Sky {
  constructor(quality) {
    this.hour = 9; this.w = quality.sky; this.h = quality.sky / 3; this.slice = 0; this.air = null;
    this.rt = new THREE.WebGLRenderTarget(this.w, this.h, { type: THREE.HalfFloatType, depthBuffer: false, wrapS: THREE.RepeatWrapping });
    this.pass = new Pass(/* glsl */`
      float den(vec3 p){ vec2 q=p.xz*.000105+vec2(uTime*.00055,uTime*.0002)*(.6+uWind.z*.4); float k=clamp((p.y-720.)/560.,0.,1.);
        float b=textureLod(uNoise,q,0.).r*.62+textureLod(uNoise,q*2.7+.3,0.).g*.38; float c=b-mix(.62,.33,uCover)-k*k*.16-(1.-smoothstep(0.,.12,k))*.12; if(c<=0.) return 0.;
        float e=textureLod(uNoise,q*9.+vec2(p.y*.0011,-uTime*.0012),0.).r*.6+textureLod(uNoise,q*26.+p.y*.002,0.).a*.4; return clamp(c*5.5-e*.62,0.,1.); }
      void main(){ float az=(vUv.x-.5)*6.2831853, y=pow(clamp((vUv.y-.008)/.985,0.,1.),2.); vec3 d=vec3(cos(az)*sqrt(1.-y*y),y,sin(az)*sqrt(1.-y*y));
        float mu=max(dot(d,uTrueSun),0.); vec3 col=mix(uHor,uZen,1.-exp(-y*4.4)); col+=uGlowCol*(pow(mu,5.)*.22*(1.-y*.7)+pow(mu,40.)*.45);
        vec3 bg=col; float T=1.; vec3 S=vec3(0.); float yy=y+.035; float t0=720./yy,t1=1280./yy; float fade=exp(-t0*.000085);
        if(fade>.03){ const int N=CLOUD_STEPS; float dt=(t1-t0)/float(N); float ds=min(dt,120.); float j=hash12(gl_FragCoord.xy+fract(uTime*7.13)*91.);
          for(int i=0;i<N;i++){ vec3 p=d*(t0+(float(i)+j)*dt); p.y=720.+(float(i)+j)/float(N)*560.; float c=den(p); if(c>.01){ float l=den(p+uSunDir*60.)+den(p+uSunDir*150.)*1.4; float be=exp(-l*1.55)*.85+exp(-l*.4)*.15;
            float ph=.45+1.5*pow(mu,9.)+.35*mu; float k=float(i)/float(N); vec3 lit=uSunCol*be*ph*.36+mix(uHor*.5,uZen*1.6+uHor*.45,k)*.75+uGlowCol*pow(mu,12.)*.25*be; lit*=mix(1.,.34+.3*k,uDark); lit+=vec3(.55,.62,.9)*uFlash*(.4+k); float a=1.-exp(-c*ds*.021); S+=T*a*lit; T*=1.-a; if(T<.03) break; } }
          col=mix(bg,bg*T+S,smoothstep(.03,.4,fade)); }
        gl_FragColor=vec4(min(col,vec3(24.)),T); }`, {}, { defines: { CLOUD_STEPS: quality.clouds }, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.ConstantAlphaFactor, blendDst: THREE.OneMinusConstantAlphaFactor, blendAlpha: 1 });
    G.uSkyMap.value = this.rt.texture;
    const mat = new THREE.ShaderMaterial({
      uniforms: G, side: THREE.BackSide, depthWrite: false,
      vertexShader: 'varying vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }',
      fragmentShader: `varying vec3 vD; ${GLSL_COMMON}
        void main(){ vec3 d=normalize(vD); vec4 s=textureLod(uSkyMap,skyUV(d),0.); vec3 c=s.rgb; float T=s.a;
          float mu=dot(d,uTrueSun); c+=uGlowCol*smoothstep(.99955,.9999,mu)*34.*T*smoothstep(-.03,.02,d.y);
          if(uNight>.01&&d.y>0.){ vec3 q=d*190.; vec3 id=floor(q); float h=fract(sin(dot(id,vec3(12.9,78.2,37.7)))*43758.5); float st=smoothstep(.35,.0,length(fract(q)-.5))*step(.985,h); c+=mix(vec3(.75,.88,1.3),vec3(1.3,1.0,.7),step(.996,h))*st*(.5+.5*sin(uTime*2.+h*900.))*2.6*uNight*T*smoothstep(0.,.2,d.y);
            float g=abs(d.x*.62+d.z*.45+d.y*.25); float band=textureLod(uNoise,d.xz*.7/(d.y+.6),0.).r,b2=textureLod(uNoise,d.xz*2.3/(d.y+.6),0.).g; c+=mix(vec3(.05,.07,.16),vec3(.17,.10,.20),b2)*smoothstep(.36,.74,band)*uNight*T*smoothstep(.55,.0,g)*smoothstep(0.,.25,d.y);
            float md=dot(d,uSunDir); vec3 mc=vec3(.9,1.,1.15)*(.8+.35*textureLod(uNoise,(d.xz-uSunDir.xz)*9.,0.).r); c+=(mc*smoothstep(.99915,.99945,md)*2.6+vec3(.5,.62,.9)*pow(max(md,0.),600.)*.35)*uNight*T;
            float az=atan(d.x,-d.z); float aw=textureLod(uNoise,vec2(az*.32+uTime*.004,uTime*.006),0.).r; float cur=smoothstep(.16,.0,abs(d.y-.2-aw*.28))*smoothstep(1.35,.4,abs(az)); float ray=textureLod(uNoise,vec2(az*4.+aw,uTime*.02),0.).g; c+=mix(vec3(.08,.9,.45),vec3(.5,.15,.8),smoothstep(.2,.6,d.y))*cur*(.3+ray)*.34*uNight*T; }
          c+=vec3(.35,.42,.65)*uFlash*(1.-T)*.7; gl_FragColor=vec4(c,1.); }`,
    });
    this.dome = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), mat); this.dome.frustumCulled = false; this.dome.renderOrder = -10;
    this.sun = new THREE.DirectionalLight(0xffffff, 1); this.sun.castShadow = true; this.sun.shadow.mapSize.set(quality.shadow, quality.shadow);
    const c = this.sun.shadow.camera; this.ext = quality.shadowExt; c.left = c.bottom = -this.ext; c.right = c.top = this.ext; c.near = 10; c.far = 620; this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 0.05;
    this.hemi = new THREE.HemisphereLight(0xffffff, 0x445533, 1); this.right = new THREE.Vector3(); this.up = new THREE.Vector3();
  }
  /** hour 5.5 sunrise, 12 highest, 18.5 sunset. air = the blended look of where you are: {sun, amb, tint, gain (Colors), dark, cave, flash} */
  apply(air) {
    this.air = air; const H = this.hour, a = H > 5.5 && H < 18.5 ? (H - 5.5) / 13 * Math.PI : Math.PI * (1 + ((H + 24 - 18.5) % 24) / 11), s = G.uTrueSun.value; s.set(Math.cos(a), Math.sin(a) * 0.86, 0.40 + 0.10 * Math.sin(a)).normalize();
    let i = 0; while (i < KEYS.length - 2 && s.y > KEYS[i + 1][0]) i++;
    const A = KEYS[i], B = KEYS[i + 1], t = clamp((s.y - A[0]) / (B[0] - A[0])), sc = G.uSunCol.value, hz = G.uHor.value, zn = G.uZen.value, am = G.uAmb.value, D = air.dark;
    mix3(zn, 1, A, B, t); mix3(hz, 2, A, B, t); mix3(G.uGlowCol.value, 3, A, B, t); mix3(sc, 4, A, B, t); mix3(am, 5, A, B, t);
    const night = G.uNight.value = smooth(0.02, -0.14, s.y); sc.multiply(air.sun).multiplyScalar(1 - 0.78 * D); am.multiply(air.amb).multiplyScalar(1 + 0.12 * D); hz.multiply(air.tint); G.uGlowCol.value.multiplyScalar(1 - 0.9 * D); G.uDark.value = D;
    const g = lum(hz) * 0.82; hz.lerp(tmp.setRGB(g * 0.93, g, g * 1.06), D * 0.85); const g2 = lum(zn) * 1.25; zn.lerp(tmp.setRGB(g2 * 0.92, g2, g2 * 1.1), D * 0.85); void night;
    const L = G.uSunDir.value; if (s.y > -0.06) L.copy(s).setY(Math.max(s.y, 0.03)).normalize(); else L.set(-s.x * 0.7, 0.62, -0.35).normalize();
    const f = s.y > -0.06 ? smooth(-0.06, 0.06, s.y) : smooth(-0.06, -0.16, s.y); this.sun.color.copy(sc); this.sun.intensity = Math.max(0.02, f);
    const cave = air.cave; this.hemi.color.copy(am).lerp(tmp.setRGB(0.064, 0.056, 0.108), cave); this.hemi.groundColor.setRGB(0.185, 0.165, 0.125).multiplyScalar(lerp(1, 0.16, G.uNight.value) * lerp(1, 0.7, D)).lerp(am, 0.25).lerp(tmp.setRGB(0.045, 0.055, 0.075), cave); this.hemi.groundColor.r += air.lava * 3.4; this.hemi.groundColor.g += air.lava * 0.72; this.hemi.groundColor.b += air.lava * 0.10; this.hemi.intensity = 2.45 + air.flash * 5 * (1 - cave);
    SHARED[0] = L.x; SHARED[1] = L.y; SHARED[2] = L.z; SHARED[4] = G.uCover.value; SHARED[5] = G.uNight.value; SHARED[6] = G.uTime.value; SHARED[7] = G.uWorld.value;
  }
  full(r) { const t = G.uTime.value; for (let i = 0; i < 6; i++) { G.uTime.value = t + i * 0.031; this.pass.mat.blendAlpha = 1 / (i + 1); this.pass.render(r, this.rt); } G.uTime.value = t; this.pass.mat.blendAlpha = 0.3; }
  slices(r) { const k = 12, w = this.w / k; this.rt.scissorTest = true; this.rt.scissor.set(Math.floor(this.slice * w), 0, Math.ceil(w), this.h); this.pass.render(r, this.rt); this.rt.scissorTest = false; this.slice = (this.slice + 1) % k; }
  /** Keeps the shadow box on the player, moving in whole shadow texels so that edges do not crawl. */
  follow(focus) {
    const L = G.uSunDir.value, S = this.sun, q = this.ext * 2 / S.shadow.mapSize.x; this.right.set(0, 1, 0).cross(L).normalize(); this.up.copy(L).cross(this.right);
    const a = Math.round(focus.dot(this.right) / q) * q, b = Math.round(focus.dot(this.up) / q) * q, c = focus.dot(L); S.target.position.set(0, 0, 0).addScaledVector(this.right, a).addScaledVector(this.up, b).addScaledVector(L, c); S.position.copy(S.target.position).addScaledVector(L, 330); S.target.updateMatrixWorld();
  }
}
