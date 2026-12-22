// The frozen sea and the sky above it.
import * as THREE from '../vendor/three.module.js';
import { seaGLSL } from './sea.js';
import { AIR, airUniforms, U } from './gfx.js';

const BASE = 0.7;

export class Ocean {
  constructor(quality) {
    const N = quality.grid, levels = quality.levels;
    this.group = new THREE.Group(); this.meshes = [];
    const full = this.grid(N, 0), ring = this.grid(N, N / 4 - 2);
    this.mat = new THREE.ShaderMaterial({
      uniforms: { ...THREE.UniformsUtils.merge([THREE.UniformsLib.lights]), ...airUniforms(), uCam: { value: new THREE.Vector2() }, uHalf: { value: N / 2 }, uBase: { value: BASE } },
      lights: true,
      vertexShader: `
        #include <common>
        #include <shadowmap_pars_vertex>
        uniform vec2 uCam; uniform float uHalf; uniform vec3 uSun;
        varying vec3 vP; varying float vA, vShade, vLift; varying vec4 vHole;
        ${seaGLSL}
        void main() {
          float s = modelMatrix[0][0]; vec2 c = modelMatrix[3].xz;
          vec2 w = c + position.xz * s;
          // Ease each ring into the coarser one outside it, so no seams show.
          float far = max(abs(w.x - uCam.x), abs(w.y - uCam.y)) / (uHalf * s);
          w -= mod(position.xz, 2.0) * s * smoothstep(0.66, 0.92, far);
          float a = seaSize(w.y); vec3 h = seaAt(w, a);
          vA = a;
          vP = vec3(w.x, h.x, w.y);
          // The great wave leans over at the top. Only the look changes, not the riding.
          float d = w.y - (uGreatZ - w.x * w.x * 0.00012);
          vLift = uGreatH > 1.0 ? exp(-d * d / (d > 0.0 ? 12544.0 : 144400.0)) : 0.0;
          float curl = smoothstep(0.72, 1.0, vLift) * uGreatH * 0.34 * (d > -30.0 ? 1.0 : smoothstep(-90.0, -30.0, d));
          vP.z += curl; vP.y -= curl * curl * 0.006;
          // Waves cast long shadows on each other.
          float sh = 1.0, y0 = h.x + 0.35;
          for (int i = 1; i <= 11; i++) {
            float q = float(i * i) * 1.9 + 3.0; vec2 p = w + uSun.xz * q;
            sh = min(sh, 0.5 + (y0 + uSun.y * q - seaAt(p, seaSize(p.y)).x) / (0.05 * q + 0.8));
          }
          vShade = clamp(sh, 0.0, 1.0);
          float inner = floor(uCam.x / s + 0.5) * s, inner2 = floor(uCam.y / s + 0.5) * s;
          vHole = vec4(inner, inner2, uHalf * s * 0.5, s);
          vec3 transformedNormal = normalMatrix * normalize(vec3(-h.y, 1.0, -h.z));
          vec4 worldPosition = vec4(vP, 1.0);
          #include <shadowmap_vertex>
          gl_Position = projectionMatrix * viewMatrix * worldPosition;
        }`,
      fragmentShader: `
        #include <common>
        #include <packing>
        #include <lights_pars_begin>
        #include <shadowmap_pars_fragment>
        #include <shadowmask_pars_fragment>
        ${AIR}
        ${seaGLSL}
        uniform float uBase, uMove;
        varying vec3 vP; varying float vA, vShade, vLift; varying vec4 vHole;
        float crack(vec2 p) { return texture2D(uNoise, p).b; }
        void main() {
          if (vHole.w > uBase * 1.5 && max(abs(vP.x - vHole.x), abs(vP.z - vHole.y)) < vHole.z && vLift < 0.8) discard;
          vec3 eye = cameraPosition - vP; float dist = length(eye); vec3 V = eye / dist;
          vec3 w = seaAt(vP.xz, vA);
          vec3 N0 = normalize(vec3(-w.y, 1.0, -w.z));
          if (vLift > 0.8) { vec3 g = normalize(cross(dFdx(vP), dFdy(vP))); N0 = normalize(mix(N0, dot(g, V) < 0.0 ? -g : g, smoothstep(0.8, 0.9, vLift))); }
          vec2 p = vP.xz + vP.y * vec2(0.25, 0.4) * smoothstep(0.2, 0.8, 1.0 - N0.y);
          float n1 = texture2D(uNoise, p * 0.0065).r, n2 = texture2D(uNoise, p * 0.031).r, n3 = texture2D(uNoise, p * 0.21).g;
          float near = 1.0 / (1.0 + dist * 0.012);

          float crest = clamp(w.x / max(vA, 1.0) * 0.62 + 0.46, 0.0, 1.0);
          crest = max(crest, smoothstep(0.35, 1.0, vLift));
          float steep = 1.0 - N0.y;

          // Snow lies on the sheltered side and in the hollows; wind strips the rest to bare ice.
          float lee = dot(N0.xz, normalize(vec2(0.35, -0.94)));
          float sn = n1 * 0.62 + n2 * 0.34 + n3 * 0.12 + lee * 0.85 - steep * 0.35 - 0.10;
          sn *= 1.0 - uMove;
          float snow = smoothstep(0.45, 0.56, sn);

          // Fine shape
          vec2 g1 = texture2D(uWave, p * 0.047).rg - 0.5, g2 = texture2D(uWave, p * 0.19 + uMove * uTime * 0.03).rg - 0.5, g3 = texture2D(uWave, p * 0.013 - uMove * uTime * 0.008).rg - 0.5;
          vec2 g = (g1 * 0.32 + g2 * 0.20 * near + g3 * 0.36) * mix(1.0, 0.45, snow);
          float rib = texture2D(uWave, vec2(p.x * 0.02 + p.y * 0.006, p.y * 0.018)).a;
          g.y += snow * (rib - 0.5) * 0.10 * near;
          vec3 N = normalize(N0 + vec3(g.x, 0.0, g.y));

          float shade = vShade * getShadowMask();
          vec3 L = uSun; float nl = max(dot(N, L), 0.0), nv = max(dot(N, V), 0.02);
          vec3 amb = mix(uHorizon, uZenith, 0.45) * 0.62 + vec3(0.004, 0.010, 0.018);

          // ---- Ice ----
          float thin = pow(crest, 2.2) * (0.35 + 1.5 * steep) + smoothstep(0.10, 0.85, vLift) * 1.15;
          vec3 deep = vec3(0.004, 0.030, 0.052), body = vec3(0.012, 0.150, 0.190), glow = vec3(0.075, 0.62, 0.60);
          vec3 T = refract(-V, N, 0.76); vec2 slide = T.xz / max(-T.y, 0.25);
          float c0 = crack(p * 0.034), c1 = crack((p + slide * 1.1) * 0.034 + 0.31), c2 = crack((p + slide * 2.9) * 0.021 + 0.67), c3 = crack((p + slide * 6.5) * 0.013 + 0.11);
          float veins = (pow(c0, 5.0) * 0.55 * near + pow(c1, 4.0) * 0.45 + pow(c2, 3.2) * 0.34 + pow(c3, 2.6) * 0.26) * (1.0 - uMove);
          float milk = smoothstep(0.42, 0.78, texture2D(uNoise, (p + slide * 3.5) * 0.017).r);
          vec3 ice = mix(deep, body, 0.16 + 0.62 * crest + 0.25 * milk);
          vec3 lightIn = amb * 1.25 + uSunCol * (0.10 + 0.30 * nl) * (0.35 + 0.65 * shade);
          ice *= lightIn * 2.1;
          ice += (vec3(0.42, 0.80, 0.88) * veins + vec3(0.10, 0.26, 0.29) * milk * 0.35) * lightIn * 0.62;
          float through = pow(max(dot(-V, normalize(L + N * 0.28)), 0.0), 2.6);
          vec3 white0 = mix(uSunCol, vec3(dot(uSunCol, vec3(0.33))), 0.62);
          ice += glow * white0 * thin * (0.95 * through + 0.055) * (0.45 + 0.55 * vShade);
          ice += glow * amb * thin * 0.55;
          // Lace of frozen foam near the tops
          float lace = texture2D(uWave, p * 0.10 + g3 * 0.25).b * 0.65 + texture2D(uWave, p * 0.031 + g1 * 0.1).b * 0.35, fo = smoothstep(0.62, 1.05, crest * smoothstep(2.0, 9.0, vA) + (n2 - 0.5) * 0.55 + vLift * 0.35) * (1.0 - uMove * 0.35);
          float foam = fo * smoothstep(0.34, 0.66, lace) * 0.75 + smoothstep(0.93, 1.0, crest + (n3 - 0.5) * 0.12) * 0.5;
          foam = clamp(foam, 0.0, 1.0);

          vec3 R = reflect(-V, N); R.y = abs(R.y);
          float F = 0.022 + 0.978 * pow(1.0 - nv, 5.0);
          vec3 sky = clouds(R, skyBase(R)) + aurora(R) * 1.3;
          ice = mix(ice, sky, F * 0.85);
          vec3 H = normalize(L + V); float nh = max(dot(N, H), 0.0);
          float rough = mix(420.0, 60.0, n3);
          ice += uSunCol * shade * (pow(nh, rough) * rough * 0.012 + pow(nh, 40.0) * 0.06) * (0.3 + F * 4.0);

          // ---- Snow and foam ----
          vec3 white = vec3(0.80, 0.87, 0.95) * (amb * 1.05 + uSunCol * shade * (0.07 + 0.42 * nl)) + vec3(0.02, 0.10, 0.17) * (1.0 - shade) * (amb * 1.3);
          white += uSunCol * 0.13 * pow(max(dot(-V, L), 0.0), 4.0) * (0.3 + 0.7 * shade);
          vec2 q = vP.xz * 5.5; float sp = texture2D(uNoise, q * 0.13).a * texture2D(uNoise, q * 0.071 + V.xz * 0.35 + V.y * 0.2).a;
          float twinkle = smoothstep(0.80, 0.97, sp) * smoothstep(75.0, 5.0, dist);
          white += (uSunCol * shade * 1.6 + amb * 2.0) * twinkle;

          vec3 c = mix(ice, white, clamp(snow + foam * (1.0 - snow), 0.0, 1.0));

          // ---- The lantern: soft on snow, deep inside ice ----
          vec3 fl = fires(vP, N);
          c += fl * mix(vec3(0.20, 0.17, 0.12) + 0.5 * veins, vec3(0.72, 0.62, 0.52), max(snow, foam));
          vec3 Lr = normalize(uLamp - vP); float rs = max(dot(R, Lr), 0.0);
          c += vec3(1.0, 0.5, 0.18) * uLampPow * pow(rs, 90.0) * 2.2 * (1.0 - snow) / (1.0 + 0.004 * dot(uLamp - vP, uLamp - vP));

          c = haze(c, vP, cameraPosition);
          gl_FragColor = vec4(min(c, vec3(40.0)), 1.0);
        }`,
    });
    for (let l = 0; l < levels; l++) {
      const m = new THREE.Mesh(l ? ring : full, this.mat);
      m.frustumCulled = false; m.receiveShadow = true; m.matrixAutoUpdate = false; m.renderOrder = -levels + l;
      m.userData.s = BASE * 2 ** l; this.meshes.push(m); this.group.add(m);
    }
  }

  // hole: half-width, in cells, of the empty middle
  grid(N, hole) {
    const g = new THREE.BufferGeometry(), p = [], ix = [], h = N / 2, id = (i, j) => (j + h) * (N + 1) + i + h;
    for (let j = -h; j <= h; j++) for (let i = -h; i <= h; i++) p.push(i, 0, j);
    for (let j = -h; j < h; j++) for (let i = -h; i < h; i++) {
      if (hole && i >= -hole && i < hole && j >= -hole && j < hole) continue;
      const a = id(i, j), b = id(i + 1, j), c = id(i, j + 1), d = id(i + 1, j + 1);
      if ((i + j) & 1) ix.push(a, c, b, b, c, d); else ix.push(a, c, d, a, d, b);
    }
    g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); return g;
  }

  update(cam) {
    this.mat.uniforms.uCam.value.set(cam.x, cam.z);
    for (const m of this.meshes) {
      const s = m.userData.s, q = 2 * s;
      m.matrix.makeScale(s, 1, s); m.matrix.setPosition(Math.floor(cam.x / q + 0.5) * q, 0, Math.floor(cam.z / q + 0.5) * q); m.matrixWorldNeedsUpdate = true;
    }
  }
}

export function makeSky() {
  const m = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, uniforms: airUniforms(),
    vertexShader: `varying vec3 vD; void main() { vD = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.0); gl_Position = p.xyww; }`,
    fragmentShader: `${AIR} varying vec3 vD;
      float hash(vec3 p) { p = fract(p * 0.3183 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
      void main() {
        vec3 d = normalize(vD); vec3 c = skyBase(d);
        if (uStars > 0.01 && d.y > 0.0) {
          vec3 q = d * 210.0, i = floor(q), f = fract(q) - 0.5; float h = hash(i);
          float s = smoothstep(0.985, 1.0, h) * smoothstep(0.30, 0.0, length(f + (hash(i + 7.0) - 0.5) * 0.4));
          c += s * (0.5 + 2.5 * hash(i + 3.0)) * mix(vec3(0.7, 0.8, 1.0), vec3(1.0, 0.85, 0.7), hash(i + 5.0)) * uStars * smoothstep(0.02, 0.25, d.y);
        }
        c += aurora(d);
        float mu = dot(d, uSun);
        c += uSunCol * uDisc * (smoothstep(0.99975, 0.99992, mu) * 14.0 + pow(max(mu, 0.0), 900.0) * 1.2);
        c = clouds(d, c);
        if (d.y < 0.0) c = skyBase(vec3(d.x, 0.012, d.z));
        gl_FragColor = vec4(min(c, vec3(60.0)), 1.0);
      }`,
  }));
  m.frustumCulled = false; m.renderOrder = 50;
  return m;
}
