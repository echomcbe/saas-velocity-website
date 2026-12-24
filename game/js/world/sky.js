// Sky, sun, moon and stars. Clouds are marched into a panorama a slice at a time; every region tints its own light and air.
import * as THREE from 'three';
import { G, Pass, GLSL_COMMON, SHARED } from './gfx.js';
import { smooth, clamp, lerp } from '../util.js';

const KEYS = [ // sun height, top of the sky, horizon, glow, sunlight, light from everywhere, band above the horizon, horizon across from the sun
  [-0.3, [0.007, 0.018, 0.062], [0.030, 0.062, 0.132], [0.0, 0.0, 0.0], [0.50, 0.80, 1.36], [0.115, 0.205, 0.420], [0.014, 0.036, 0.104], [0.022, 0.050, 0.120]],
  [-0.17, [0.012, 0.028, 0.108], [0.165, 0.092, 0.150], [0.26, 0.085, 0.085], [0.30, 0.46, 0.80], [0.160, 0.225, 0.430], [0.046, 0.052, 0.170], [0.040, 0.064, 0.160]],
  [-0.08, [0.022, 0.050, 0.180], [0.360, 0.165, 0.185], [0.70, 0.215, 0.140], [0.18, 0.21, 0.36], [0.225, 0.245, 0.43], [0.105, 0.095, 0.255], [0.090, 0.105, 0.225]],
  [0.03, [0.062, 0.140, 0.430], [1.20, 0.520, 0.200], [2.8, 0.95, 0.26], [5.0, 2.45, 1.05], [0.43, 0.46, 0.84], [0.42, 0.300, 0.450], [0.270, 0.300, 0.560]],
  [0.2, [0.080, 0.240, 0.600], [0.98, 0.725, 0.420], [1.7, 1.0, 0.42], [5.0, 3.15, 1.62], [0.44, 0.56, 0.88], [0.290, 0.445, 0.690], [0.480, 0.545, 0.700]],
  [0.5, [0.052, 0.205, 0.600], [0.62, 0.745, 0.840], [1.2, 0.95, 0.62], [4.5, 3.90, 3.10], [0.44, 0.57, 0.80], [0.160, 0.415, 0.780], [0.450, 0.655, 0.880]],
  [1.1, [0.036, 0.172, 0.575], [0.51, 0.710, 0.880], [1.0, 0.93, 0.72], [4.4, 4.08, 3.62], [0.46, 0.60, 0.82], [0.122, 0.385, 0.790], [0.430, 0.665, 0.890]],
];
const mix3 = (o, i, a, b, t) => o.setRGB(a[i][0] + (b[i][0] - a[i][0]) * t, a[i][1] + (b[i][1] - a[i][1]) * t, a[i][2] + (b[i][2] - a[i][2]) * t), lum = (c) => c.r * 0.3 + c.g * 0.59 + c.b * 0.11, tmp = new THREE.Color(), tint = new THREE.Color();

export class Sky {
  constructor(quality) {
    this.hour = 9; this.w = quality.sky; this.h = quality.sky / 4; this.slice = 0; this.air = null;
    this.rt = new THREE.WebGLRenderTarget(this.w, this.h, { type: THREE.HalfFloatType, depthBuffer: false, wrapS: THREE.RepeatWrapping });
    this.pass = new Pass(/* glsl */`
      uniform vec4 uCloud; uniform vec3 uCloudT; uniform float uPano; // small puffs 0..1, height in metres, high thin streaks 0..1, height of the flat undersides
      // The land plan of the clouds: where there is one, and how strong. Every look at the noise is as fine as one spot of the panorama at that distance, never finer: finer looks are what frays the edges.
      float plan(vec2 q,float ld){ return mix(textureLod(uNoise,q,max(ld-5.6,0.)).r*.66+textureLod(uNoise,q*2.7+.3,max(ld-4.2,0.)).g*.34,textureLod(uNoise,q*2.3+.17,max(ld-4.4,0.)).r*.55+textureLod(uNoise,q*5.1+.6,max(ld-3.2,0.)).g*.45,uCloud.x); }
      float rough(vec2 q,float ld){ return mix(textureLod(uNoise,q,max(ld-5.,0.)).r,textureLod(uNoise,q*2.3+.17,max(ld-4.,0.)).r,uCloud.x); }
      // heaps with a flat foot and round heads: the stronger the plan, the higher the head
      float gP=0.; float den(vec3 p,float ld,bool fine){ vec2 q=p.xz*.000105+vec2(uTime*.00055,uTime*.0002)*(.6+uWind.z*.4); float k=(p.y-uCloud.w)/uCloud.y; if(k<=0.||k>=1.) return 0.; float c=(fine?plan(q,ld):rough(q,ld))-mix(.63,.35,uCover); if(c<=-.04) return 0.; if(fine) gP=c; float top=1.-exp(-max(c,0.)*13.),d=min((top-k)*1.9,c*9.)*smoothstep(0.,.07,k);
        if(fine){ vec3 b=vec3(textureLod(uNoise,q*7.+vec2(p.y*.0009,-uTime*.0010),max(ld-2.8,0.)).r,textureLod(uNoise,q*17.+vec2(-p.y*.0021,uTime*.0014),max(ld-1.5,0.)).g,textureLod(uNoise,q*39.+p.y*.0037,max(ld-.4,0.)).b); b=1.-abs(b*2.-1.); d-=(1.-dot(b,vec3(.55,.30,.15)))*(.34+.42*k); }
        return clamp(d*1.7,0.,1.); }
      void main(){ float az=(vUv.x-.5)*6.2831853, y=pow(clamp((vUv.y-.008)/.985,0.,1.),2.); vec3 d=vec3(cos(az)*sqrt(1.-y*y),y,sin(az)*sqrt(1.-y*y));
        float mu=max(dot(d,uTrueSun),0.),ms=max(dot(d,uSunDir),0.); vec3 col=skyClear(d); float lh=dot(mix(uBack,uHor,.5),vec3(.3,.59,.11));
        // high thin streaks, combed by the wind
        if(uCloud.z>.01&&y>.015){ vec2 q=d.xz/(y+.10)*.115+uTime*.0004; q=vec2(q.x*.8+q.y*.6,(q.y*.8-q.x*.6)*3.6)*.5; float f=1./(y+.12),lq=max(log2(f*1.6),0.); float n=textureLod(uNoise,q,lq).r*.55+textureLod(uNoise,q*vec2(1.7,3.1)+.4,lq+1.).g*.30+textureLod(uNoise,q*vec2(3.,9.)+.7,lq+2.).b*.15; float a=smoothstep(.47,.78,n+uCover*.10)*uCloud.z*smoothstep(.015,.16,y)*(1.-uDark*.8);
          col=mix(col,(uSunCol*(.15+.22*pow(mu,6.))+mix(uBack,uHor,mu)*.42+uMid*.25)*mix(vec3(1.),uCloudT,.5),a*.62); }
        vec3 bg=col; float T=1.; vec3 S=vec3(0.); float yy=y+.035,h0=uCloud.w,h1=uCloud.w+uCloud.y; float t0=h0/yy,t1=h1/yy; float fade=exp(-t0*.000075);
        // cool blue violet below, the open sky on the heads
        vec3 low=((uBack*.4+uMid*.6)*.34+lh*vec3(.52,.62,1.06)*.50)*uCloudT,high=(uZen*.9+uMid*.55+lh*vec3(.55,.60,.70))*mix(vec3(1.),uCloudT,.6)*(1.-.45*uNight);
        if(fade>.03){ const int N=CLOUD_STEPS; float dt=(t1-t0)/float(N); float ds=min(dt,130.); float j=hash12(gl_FragCoord.xy+fract(uTime*7.13)*91.),ld=log2(max(t0*6.2831853/uPano,1.));
          for(int i=0;i<N;i++){ float k=(float(i)+j)/float(N); vec3 p=d*(t0+(float(i)+j)*dt); p.y=h0+k*uCloud.y; float c=den(p,ld,true); if(c>.01){ float l=den(p+uSunDir*70.,ld,false)+den(p+uSunDir*190.,ld,false)*1.7; float be=exp(-l*1.35)*.92+exp(-l*.4)*.08;
            float ph=(.62+.42*ms*ms)*(1.-.88*uNight)+1.6*pow(ms,10.); vec3 lit=uSunCol*be*ph*.40*mix(vec3(1.),uCloudT,.5)+mix(low,high,smoothstep(.0,.75,k)*(.35+.65*be))+uGlowCol*(pow(mu,12.)*.34+pow(mu,3.)*.08)*be; lit*=(.80+.62*exp(-max(gP,0.)*11.))*mix(1.,.36+.34*k,uDark); /* thick heaps are darker below than thin ones: that draws folds into a closed sky */ lit+=vec3(.55,.62,.9)*uFlash*(.4+k); float a=1.-exp(-c*ds*.024); S+=T*a*lit; T*=1.-a; if(T<.03) break; } }
          // far heaps drown in the air above the horizon
          float wh=1.-T; if(wh>.001) S=mix(S,mix(uBack,uHor,smoothstep(.2,1.,mu))*wh,(1.-exp(-t0*.000050))*.85); col=mix(bg,bg*T+S,smoothstep(.03,.4,fade)); }
        gl_FragColor=vec4(min(col,vec3(24.)),T); }`, { uPano: { value: this.w } }, { defines: { CLOUD_STEPS: quality.clouds }, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.ConstantAlphaFactor, blendDst: THREE.OneMinusConstantAlphaFactor, blendAlpha: 1 });
    G.uSkyMap.value = this.rt.texture;
    const mat = new THREE.ShaderMaterial({
      uniforms: G, side: THREE.BackSide, depthWrite: false,
      vertexShader: 'varying vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }',
      fragmentShader: `varying vec3 vD; ${GLSL_COMMON}
        void main(){ vec3 d=normalize(vD); vec2 su=skyUV(d),st1=.42/vec2(textureSize(uSkyMap,0)); vec4 s=(textureLod(uSkyMap,su+st1,0.)+textureLod(uSkyMap,su-st1,0.)+textureLod(uSkyMap,su+vec2(st1.x,-st1.y),0.)+textureLod(uSkyMap,su+vec2(-st1.x,st1.y),0.))*.25; vec3 c=s.rgb; float T=s.a;
          float mu=dot(d,uTrueSun); c+=uGlowCol*smoothstep(.99955,.9999,mu)*34.*T*smoothstep(-.03,.02,d.y);
          if(uNight>.01&&d.y>0.){ vec3 q=d*190.; vec3 id=floor(q); float h=fract(sin(dot(id,vec3(12.9,78.2,37.7)))*43758.5); float st=smoothstep(.35,.0,length(fract(q)-.5))*step(.985,h); c+=mix(vec3(.75,.88,1.3),vec3(1.3,1.0,.7),step(.996,h))*st*(.5+.5*sin(uTime*2.+h*900.))*2.6*uNight*T*smoothstep(0.,.2,d.y);
            float g=abs(d.x*.62+d.z*.45+d.y*.25); float band=textureLod(uNoise,d.xz*.7/(d.y+.6),0.).r,b2=textureLod(uNoise,d.xz*2.3/(d.y+.6),0.).g; c+=mix(vec3(.05,.07,.16),vec3(.17,.10,.20),b2)*smoothstep(.36,.74,band)*uNight*T*smoothstep(.55,.0,g)*smoothstep(0.,.25,d.y);
            float md=dot(d,uSunDir); vec3 mc=vec3(.9,1.,1.15)*(.8+.35*textureLod(uNoise,(d.xz-uSunDir.xz)*9.,0.).r); c+=(mc*smoothstep(.99915,.99945,md)*2.6+vec3(.5,.62,.9)*pow(max(md,0.),600.)*.35)*uNight*T;
            float az=atan(d.x,-d.z); float aw=textureLod(uNoise,vec2(az*.32+uTime*.004,uTime*.006),0.).r; float cur=smoothstep(.16,.0,abs(d.y-.2-aw*.28))*smoothstep(1.35,.4,abs(az)); float ray=textureLod(uNoise,vec2(az*4.+aw,uTime*.02),0.).g; c+=mix(vec3(.08,.9,.45),vec3(.5,.15,.8),smoothstep(.2,.6,d.y))*cur*(.3+ray)*.34*uNight*T; }
          c+=vec3(.35,.42,.65)*uFlash*(1.-T)*.7; gl_FragColor=vec4(c,1.); }`,
    });
    this.dome = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), mat); this.dome.frustumCulled = false; this.dome.renderOrder = -10;
    this.sun = new THREE.DirectionalLight(0xffffff, 1); this.sun.castShadow = false; // the shadows of the world are drawn by shade.js
    this.hemi = new THREE.HemisphereLight(0xffffff, 0x445533, 1);
  }
  /** Points the sun lamp: from where the light comes, seen from p. Shadows are drawn by shade.js. */
  follow(p) { const s = this.sun; s.target.position.copy(p); s.position.copy(p).addScaledVector(G.uSunDir.value, 150); s.updateMatrixWorld(); s.target.updateMatrixWorld(); }
  /** hour 5.5 sunrise, 12 highest, 18.5 sunset. air = the blended look of where you are: {sun, amb, tint, gain (Colors), dark, cave, flash} */
  apply(air) {
    this.air = air; const H = this.hour, a = H > 5.5 && H < 18.5 ? (H - 5.5) / 13 * Math.PI : Math.PI * (1 + ((H + 24 - 18.5) % 24) / 11), s = G.uTrueSun.value; s.set(Math.cos(a), Math.sin(a) * 0.86, 0.40 + 0.10 * Math.sin(a)).normalize();
    let i = 0; while (i < KEYS.length - 2 && s.y > KEYS[i + 1][0]) i++;
    const A = KEYS[i], B = KEYS[i + 1], t = clamp((s.y - A[0]) / (B[0] - A[0])), sc = G.uSunCol.value, hz = G.uHor.value, zn = G.uZen.value, am = G.uAmb.value, D = air.dark;
    mix3(zn, 1, A, B, t); mix3(hz, 2, A, B, t); mix3(G.uGlowCol.value, 3, A, B, t); mix3(sc, 4, A, B, t); mix3(am, 5, A, B, t); const md = G.uMid.value, bk = G.uBack.value; mix3(md, 6, A, B, t); mix3(bk, 7, A, B, t); tint.setRGB(1, 1, 1).lerp(air.sky, 1 - 0.6 * smooth(0.02, -0.16, s.y)); zn.multiply(tint); md.multiply(tint); bk.multiply(tint).multiply(tmp.setRGB(1, 1, 1).lerp(air.tint, 0.3));
    const night = G.uNight.value = smooth(0.02, -0.14, s.y); sc.multiply(tmp.setRGB(1, 1, 1).lerp(air.sun, 0.45 + 0.55 * smooth(0.05, 0.45, s.y))).multiplyScalar(1 - 0.78 * D); am.multiply(air.amb).multiplyScalar(1 + 0.12 * D); tmp.setRGB(1, 1, 1).lerp(air.tint, 0.55); hz.multiply(tmp); G.uGlowCol.value.multiplyScalar(1 - 0.9 * D); G.uDark.value = D;
    // the low sun and the night have a hue of their own in every land
    { const e = smooth(0.34, 0.08, s.y) * smooth(-0.22, -0.06, s.y), n = smooth(-0.02, -0.18, s.y), q = tint.setRGB(1, 1, 1).lerp(air.dusk, 0.42 * e); hz.multiply(q); G.uGlowCol.value.multiply(q); sc.multiply(tint.setRGB(1, 1, 1).lerp(air.dusk, 0.16 * e)); q.setRGB(1, 1, 1).lerp(air.night, 0.50 * n); for (const c of [zn, md, hz, bk]) c.multiply(q); q.setRGB(1, 1, 1).lerp(air.night, 0.30 * n); am.multiply(q); sc.multiply(q); }
    const g = lum(hz) * 0.82; hz.lerp(tmp.setRGB(g * 0.93, g, g * 1.06), D * 0.85); for (const c of [md, bk]) { const q = lum(c) * 1.0; c.lerp(tmp.setRGB(q * 0.90, q, q * 1.10), D * 0.85); } const g2 = lum(zn) * 1.25; zn.lerp(tmp.setRGB(g2 * 0.92, g2, g2 * 1.1), D * 0.85); void night;
    const L = G.uSunDir.value; if (s.y > -0.06) L.copy(s).setY(s.y > 0.17 ? s.y : 0.12 + 0.294 * Math.max(0, s.y)).normalize(); /* light never comes flatter than seven degrees: long shadows and golden slopes, not a land in the dark */ else L.set(-s.x * 0.7, 0.62, -0.35).normalize();
    const f = s.y > -0.06 ? smooth(-0.06, 0.015, s.y) : smooth(-0.06, -0.16, s.y); this.sun.color.copy(sc); this.sun.intensity = Math.max(0.02, f);
    const cave = air.cave; this.hemi.color.copy(am).lerp(tmp.setRGB(0.064, 0.056, 0.108), cave); this.hemi.groundColor.setRGB(0.185, 0.165, 0.125).multiplyScalar(lerp(1, 0.16, G.uNight.value) * lerp(1, 0.7, D)).lerp(am, 0.25).lerp(tmp.setRGB(0.045, 0.055, 0.075), cave); this.hemi.groundColor.r += air.lava * 3.4; this.hemi.groundColor.g += air.lava * 0.72; this.hemi.groundColor.b += air.lava * 0.10; this.hemi.intensity = 2.45 + air.flash * 5 * (1 - cave);
    G.uCloud.value.set(air.puff, air.tall * (1 + 0.5 * D), air.wisp, air.foot); G.uCloudT.value.copy(air.cloud);
    // light from the top, the sides and the ground, each in its own colour
    const n = G.uNight.value, H2 = this.hemi.intensity, put = (o, r, g, b) => { SHARED[o] = r; SHARED[o + 1] = g; SHARED[o + 2] = b; }, h = this.hemi.color, k = 1 - cave, wm = lerp(0.35, 0.16, D) * k * (1 - 0.7 * n), lh = Math.max(0.05, lum(hz)), lb = Math.max(0.05, lum(bk)), lz = Math.max(0.02, lum(md)), la = lum(h) * H2;
    put(72, lerp(h.r * H2, md.r / lz * la, 0.42 * k) * 1.06, lerp(h.g * H2, md.g / lz * la, 0.42 * k) * 1.06, lerp(h.b * H2, md.b / lz * la, 0.42 * k) * 1.06); SHARED[75] = 1 - 0.5 * cave;
    put(76, lerp(h.r * H2, hz.r / lh * la, wm * 1.7) * 0.92, lerp(h.g * H2, hz.g / lh * la, wm * 1.7) * 0.92, lerp(h.b * H2, hz.b / lh * la, wm * 1.7) * 0.92); put(80, lerp(h.r * H2, bk.r / lb * la, 0.5 * k) * 0.70, lerp(h.g * H2, bk.g / lb * la, 0.5 * k) * 0.70, lerp(h.b * H2, bk.b / lb * la, 0.5 * k) * 0.74);
    const gr = air.ground, e = Math.max(L.y, 0.16) * this.sun.intensity * 0.95; put(84, gr.r * (sc.r * e + la * 0.5 * h.r / Math.max(0.02, lum(h))) + air.lava * 8.2, gr.g * (sc.g * e + la * 0.5 * h.g / Math.max(0.02, lum(h))) + air.lava * 1.7, gr.b * (sc.b * e + la * 0.5 * h.b / Math.max(0.02, lum(h))) + air.lava * 0.24); if (cave > 0) { tmp.setRGB(0.11, 0.135, 0.185); for (let q = 0; q < 3; q++) SHARED[84 + q] = lerp(SHARED[84 + q], q === 0 ? tmp.r : q === 1 ? tmp.g : tmp.b, cave); }
    SHARED[0] = L.x; SHARED[1] = L.y; SHARED[2] = L.z; SHARED[4] = G.uCover.value; SHARED[5] = G.uNight.value; SHARED[6] = G.uTime.value; SHARED[7] = G.uWorld.value;
  }
  full(r) { const t = G.uTime.value; for (let i = 0; i < 8; i++) { G.uTime.value = t + i * 0.031; this.pass.mat.blendAlpha = 1 / (i + 1); this.pass.render(r, this.rt); } G.uTime.value = t; this.pass.mat.blendAlpha = 0.16; }
  slices(r) { const k = 12, w = this.w / k; this.rt.scissorTest = true; this.rt.scissor.set(Math.floor(this.slice * w), 0, Math.ceil(w), this.h); this.pass.render(r, this.rt); this.rt.scissorTest = false; this.slice = (this.slice + 1) % k; }
}
