// Shared graphics: colours for each part of the journey, noise textures, fog, and the material used by everything solid.
import * as THREE from '../vendor/three.module.js';
import { rng } from './route.js';

const V3 = THREE.Vector3, col = h => new THREE.Color(h);
const sunDir = (az, el) => { const a = (az * Math.PI) / 180, e = (el * Math.PI) / 180; return new V3(Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)); };

// One mood per leg. az 0 is straight ahead on the way out.
export const MOODS = [
  { name: 'night', sun: sunDir(-32, 24), sunCol: col('#9fc0ff').multiplyScalar(1.15), zenith: col('#071233'), horizon: col('#27578a'), glow: 0.35, aurora: 1.0, stars: 1.0, cloud: 0.15, fog: 0.00052, disc: 0.5, expo: 1.18, warm: col('#e9f0ff'), cool: col('#93b4ff') },
  { name: 'first light', sun: sunDir(-24, 6), sunCol: col('#ff9a78').multiplyScalar(2.9), zenith: col('#1d2f72'), horizon: col('#d9778a'), glow: 0.95, aurora: 0.35, stars: 0.35, cloud: 0.5, fog: 0.00046, disc: 1, expo: 1.02, warm: col('#fff0e6'), cool: col('#a9a6ff') },
  { name: 'gold', sun: sunDir(20, 11), sunCol: col('#ffcf8f').multiplyScalar(3.6), zenith: col('#2c62a8'), horizon: col('#f6be8a'), glow: 0.9, aurora: 0, stars: 0, cloud: 0.55, fog: 0.00042, disc: 1, expo: 0.92, warm: col('#fff3df'), cool: col('#a8c4ff') },
  { name: 'clear', sun: sunDir(-34, 27), sunCol: col('#fff0d8').multiplyScalar(3.7), zenith: col('#1763b4'), horizon: col('#a9d9e8'), glow: 0.5, aurora: 0, stars: 0, cloud: 0.42, fog: 0.00034, disc: 1, expo: 0.88, warm: col('#fffaf0'), cool: col('#a5dcff') },
  { name: 'storm', sun: sunDir(12, 21), sunCol: col('#9fb6d8').multiplyScalar(0.95), zenith: col('#141c2c'), horizon: col('#42566e'), glow: 0.25, aurora: 0, stars: 0, cloud: 1.0, fog: 0.00115, disc: 0.05, expo: 1.2, warm: col('#e8f2ff'), cool: col('#8fa8d8') },
  { name: 'last light', sun: sunDir(4, 8.5), sunCol: col('#ff9242').multiplyScalar(4.6), zenith: col('#2b2a66'), horizon: col('#ff9350'), glow: 1.15, aurora: 0.15, stars: 0.12, cloud: 0.6, fog: 0.0004, disc: 1.2, expo: 0.95, warm: col('#fff0dc'), cool: col('#a795ff') },
  { name: 'morning', sun: sunDir(172, 10), sunCol: col('#ffc186').multiplyScalar(4.2), zenith: col('#2f74c8'), horizon: col('#ffc9a0'), glow: 1.0, aurora: 0, stars: 0, cloud: 0.45, fog: 0.00036, disc: 1.1, expo: 0.95, warm: col('#fff4e2'), cool: col('#b0ccff') },
];

export const U = {
  uTime: { value: 0 }, uSeaT: { value: 40 }, uGreatZ: { value: 0 }, uGreatH: { value: 0 }, uSeaScale: { value: 1 },
  uSun: { value: new V3(0, 1, 0) }, uSunCol: { value: col('#fff') }, uZenith: { value: col('#000') }, uHorizon: { value: col('#000') },
  uGlow: { value: 1 }, uAurora: { value: 0 }, uStars: { value: 0 }, uCloud: { value: 0 }, uFog: { value: 0.0005 }, uDisc: { value: 1 },
  uLamp: { value: new V3() }, uLampPow: { value: 1 }, uBeacon: { value: new THREE.Vector4(0, 0, 0, 0) },
  uNoise: { value: null }, uWave: { value: null }, uMove: { value: 0 }, uFall: { value: 0 },
};
export const look = { expo: 1, warm: col('#fff'), cool: col('#fff') };

export function setMood(p) {
  const i = Math.max(0, Math.min(MOODS.length - 1, Math.floor(p))), j = Math.min(MOODS.length - 1, i + 1), t = Math.min(1, Math.max(0, p - i));
  const a = MOODS[i], b = MOODS[j], k = t * t * (3 - 2 * t);
  U.uSun.value.copy(a.sun).lerp(b.sun, k).normalize();
  if (U.uSun.value.y < 0.06) { U.uSun.value.y = 0.06; U.uSun.value.normalize(); }
  for (const [u, n] of [['uSunCol', 'sunCol'], ['uZenith', 'zenith'], ['uHorizon', 'horizon']]) U[u].value.copy(a[n]).lerp(b[n], k);
  for (const [u, n] of [['uGlow', 'glow'], ['uAurora', 'aurora'], ['uStars', 'stars'], ['uCloud', 'cloud'], ['uFog', 'fog'], ['uDisc', 'disc']]) U[u].value = a[n] + (b[n] - a[n]) * k;
  look.expo = a.expo + (b.expo - a.expo) * k; look.warm.copy(a.warm).lerp(b.warm, k); look.cool.copy(a.cool).lerp(b.cool, k);
}

// ---- Tiling noise, made once at load ----
export function makeNoise(aniso) {
  const N = 512, r = rng(3);
  const grid = n => { const g = new Float32Array(n * n); for (let i = 0; i < g.length; i++) g[i] = r(); return g; };
  const layer = n => { const g = grid(n); return (x, y) => {
    const fx = (x / N) * n, fy = (y / N) * n, x0 = Math.floor(fx), y0 = Math.floor(fy); let u = fx - x0, v = fy - y0;
    u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v);
    const a = g[(y0 % n) * n + (x0 % n)], b = g[(y0 % n) * n + ((x0 + 1) % n)], c = g[((y0 + 1) % n) * n + (x0 % n)], d = g[((y0 + 1) % n) * n + ((x0 + 1) % n)];
    return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; }; };
  const fbm = (n, o) => { const L = []; let amp = 0.5, sum = 0; for (let i = 0; i < o; i++) { L.push([layer(n), amp]); sum += amp; n *= 2; amp *= 0.52; } return (x, y) => { let s = 0; for (const [f, a] of L) s += f(x, y) * a; return s / sum; }; };
  // Cracks: borders between random cells
  const cells = n => { const p = []; for (let i = 0; i < n * n; i++) p.push([(i % n + r()) / n * N, (Math.floor(i / n) + r()) / n * N]); return (x, y) => {
    let a = 1e9, b = 1e9; const cx = Math.floor((x / N) * n), cy = Math.floor((y / N) * n);
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const q = p[((cy + j + n) % n) * n + ((cx + i + n) % n)]; let dx = Math.abs(q[0] - x), dy = Math.abs(q[1] - y); dx = Math.min(dx, N - dx); dy = Math.min(dy, N - dy); const d = Math.hypot(dx, dy); if (d < a) { b = a; a = d; } else if (d < b) b = d; }
    return b - a; }; };
  const f1 = fbm(5, 6), f2 = fbm(17, 5), c1 = cells(7), c2 = cells(19), wx = fbm(8, 4), wy = fbm(8, 4), rip = fbm(24, 4), lace = cells(26);
  const A = new Uint8Array(N * N * 4), B = new Uint8Array(N * N * 4), H = new Float32Array(N * N);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) H[y * N + x] = rip(x, y) * 0.7 + f1(x, y) * 1.6;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = (y * N + x) * 4, X = (x + (wx(x, y) - 0.5) * 60 + N) % N, Y = (y + (wy(x, y) - 0.5) * 60 + N) % N;
    A[i] = f1(x, y) * 255; A[i + 1] = f2(x, y) * 255;
    A[i + 2] = Math.min(255, 255 * Math.max(Math.exp(-c1(X, Y) * 0.55), 0.6 * Math.exp(-c2(X, Y) * 0.9)));
    A[i + 3] = r() * 255;
    const gx = H[y * N + ((x + 1) % N)] - H[y * N + ((x + N - 1) % N)], gy = H[((y + 1) % N) * N + x] - H[((y + N - 1) % N) * N + x];
    B[i] = Math.max(0, Math.min(255, 128 + gx * 900)); B[i + 1] = Math.max(0, Math.min(255, 128 + gy * 900));
    B[i + 2] = Math.min(255, 255 * Math.exp(-lace(X, Y) * 0.32));
    B[i + 3] = 255 * (0.5 + 0.5 * Math.sin((y / N) * 2 * Math.PI * 22 + (wx(x, y) - 0.5) * 16));
  }
  const tex = d => { const t = new THREE.DataTexture(d, N, N, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = aniso; t.needsUpdate = true; return t; };
  U.uNoise.value = tex(A); U.uWave.value = tex(B);
}

// ---- GLSL used in several places ----
export const AIR = `
uniform vec3 uSun, uSunCol, uZenith, uHorizon; uniform float uGlow, uFog, uAurora, uStars, uCloud, uDisc, uTime;
uniform vec3 uLamp; uniform float uLampPow; uniform vec4 uBeacon;
uniform sampler2D uNoise, uWave;
vec3 skyBase(vec3 d) {
  float y = max(d.y, 0.0), mu = max(dot(d, uSun), 0.0);
  vec3 c = mix(uHorizon, uZenith, pow(y, 0.52));
  c += uSunCol * uGlow * (0.055 * pow(mu, 5.0) + 0.16 * pow(mu, 28.0)) * (1.0 - 0.5 * y);
  c += uSunCol * uGlow * 0.10 * exp(-y * 9.0) * pow(0.5 + 0.5 * dot(normalize(d.xz + 1e-5), normalize(uSun.xz)), 3.0);
  return c;
}
vec3 aurora(vec3 d) {
  if (uAurora < 0.01 || d.y < 0.03) return vec3(0.0);
  vec3 s = vec3(0.0);
  for (int i = 0; i < 7; i++) {
    float h = 0.55 + float(i) * 0.075; vec2 p = d.xz / (d.y + 0.12) * h;
    float w = texture2D(uNoise, p * 0.035 + vec2(uTime * 0.0006, 0.0)).r;
    float band = 1.0 - abs(fract(p.y * 0.21 + w * 1.7) * 2.0 - 1.0);
    float ray = 0.45 + 0.9 * texture2D(uNoise, vec2(p.x * 0.16 + w, 0.31 + uTime * 0.0012)).g;
    s += pow(band, 7.0) * ray * mix(vec3(0.05, 0.95, 0.55), vec3(0.45, 0.2, 0.95), float(i) / 6.0) * (1.0 - float(i) * 0.11);
  }
  return s * 0.30 * uAurora * smoothstep(0.03, 0.22, d.y) * smoothstep(1.0, 0.45, d.y);
}
vec3 clouds(vec3 d, vec3 c) {
  if (uCloud < 0.01) return c;
  float y = max(d.y, 0.0); vec2 p = d.xz / (y + 0.16);
  float n = texture2D(uNoise, p * 0.05 + 0.2).r * 0.62 + texture2D(uNoise, p * vec2(0.17, 0.12)).r * 0.28 + texture2D(uNoise, p * 0.55).g * 0.10;
  float m = smoothstep(0.66 - uCloud * 0.30, 0.86 - uCloud * 0.22, n);
  float toward = pow(max(dot(d, uSun), 0.0), 3.0);
  float edge = 1.0 - smoothstep(0.0, 0.8, m);
  vec3 lit = mix(uHorizon * 0.75 + uZenith * 0.35, uSunCol * 0.34 + uHorizon * 0.55, 0.25 + 0.55 * toward + 0.2 * edge) + uSunCol * uGlow * edge * toward * 0.5;
  lit *= mix(1.0, 0.42, smoothstep(0.7, 1.0, uCloud) * (1.0 - edge * 0.6));
  return mix(c, lit, m * smoothstep(0.0, 0.10, y) * 0.92);
}
// Haze between the eye and a point
vec3 haze(vec3 c, vec3 pos, vec3 eye) {
  vec3 d = pos - eye; float l = length(d); d /= l;
  float low = exp(-max(min(pos.y, eye.y) + 4.0, 0.0) * 0.012);
  float f = 1.0 - exp(-pow(l * uFog * (0.45 + 1.15 * low), 1.25));
  vec3 a = skyBase(normalize(vec3(d.x, max(d.y, 0.0) * 0.6 + 0.012, d.z)));
  return mix(c, a, clamp(f, 0.0, 1.0));
}
vec3 fires(vec3 pos, vec3 n) {
  vec3 L = uLamp - pos; float d2 = dot(L, L);
  vec3 c = vec3(1.0, 0.44, 0.13) * uLampPow * 0.62 * (0.35 + 0.65 * max(dot(n, L) / sqrt(d2 + 0.01), 0.0)) * 34.0 / (7.0 + d2);
  L = uBeacon.xyz - pos; d2 = dot(L, L);
  return c + vec3(1.0, 0.62, 0.28) * uBeacon.w * (0.3 + 0.7 * max(dot(n, normalize(L)), 0.0)) * 2600.0 / (900.0 + d2);
}
`;
export const airUniforms = () => { const o = {}; for (const k in U) o[k] = U[k]; return o; };

// ---- Solid things: standard shading, plus snow settling on top, frost, lamp light and haze ----
export function solid(o = {}) {
  const { snow = 0.6, frost = 0.15, wind = 0, ice = 0, ...rest } = o;
  const m = new THREE.MeshStandardMaterial({ roughness: 0.82, metalness: 0, vertexColors: true, ...rest });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, airUniforms());
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vWp; varying vec3 vWn; uniform float uTime, uMove; ${o.flap ? 'attribute float flap; attribute float seed;' : ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        ${wind ? `transformed += normal * sin(uTime * 7.0 + position.y * 5.0 + position.x * 4.0) * ${wind.toFixed(3)} * smoothstep(0.2, -0.8, position.y);` : ''}
        ${o.flap ? 'transformed.y += abs(flap) * sin(uTime * 7.0 + seed * 40.0) * 0.55 * uMove;' : ''}`)
      .replace('#include <project_vertex>', `#include <project_vertex>
        vec4 wp4 = vec4(transformed, 1.0); vec3 wn3 = objectNormal;
        #ifdef USE_INSTANCING
          wp4 = instanceMatrix * wp4; wn3 = mat3(instanceMatrix) * wn3;
        #endif
        vWp = (modelMatrix * wp4).xyz; vWn = normalize(mat3(modelMatrix) * wn3);`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vWp; varying vec3 vWn;\n${AIR}`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        float nA = texture2D(uNoise, vWp.xz * 0.07 + vWp.y * 0.05).r, nB = texture2D(uNoise, (vWp.xy + vWp.zz) * 0.19).g;
        diffuseColor.rgb *= 0.78 + 0.44 * nB;
        float up = normalize(vWn).y * (gl_FrontFacing ? 1.0 : -1.0);
        float sn = smoothstep(0.42, 0.62, up * 0.8 + (nA - 0.5) * 0.9 + 0.12) * ${snow.toFixed(2)};
        sn = max(sn, ${frost.toFixed(2)} * smoothstep(0.45, 0.8, nB + nA * 0.3));
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.83, 0.90, 0.98), sn);`)
      .replace('#include <opaque_fragment>', `
        vec3 wn = normalize(vWn) * (gl_FrontFacing ? 1.0 : -1.0), wv = normalize(cameraPosition - vWp);
        outgoingLight += diffuseColor.rgb * fires(vWp, wn) * 0.32;
        float rim = pow(1.0 - max(dot(wn, wv), 0.0), 3.0);
        outgoingLight += rim * (skyBase(reflect(-wv, wn)) * 0.35 + uSunCol * 0.18 * pow(max(dot(-wv, uSun), 0.0), 3.0));
        ${ice ? `outgoingLight += vec3(0.10, 0.62, 0.66) * ${ice.toFixed(2)} * (0.18 + uSunCol * 0.5 * pow(max(dot(-wv, uSun), 0.0), 2.0) + rim * 0.5) ;` : ''}
        outgoingLight = haze(outgoingLight, vWp, cameraPosition);
        #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => JSON.stringify([snow, frost, wind, ice, !!o.flap]);
  return m;
}

// Join coloured pieces into one mesh so each big object is a single draw.
export function join(parts) {
  let nv = 0, ni = 0;
  const L = parts.map(([g, c, m]) => { if (m) { g = g.clone(); g.applyMatrix4(m); } if (!g.attributes.normal) g.computeVertexNormals(); nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; return [g, c]; });
  const p = new Float32Array(nv * 3), n = new Float32Array(nv * 3), k = new Float32Array(nv * 3), ix = new Uint32Array(ni);
  let v = 0, i = 0; const C = new THREE.Color();
  for (const [g, c] of L) {
    const cnt = g.attributes.position.count; p.set(g.attributes.position.array, v * 3); n.set(g.attributes.normal.array, v * 3);
    if (g.attributes.color && c === undefined) k.set(g.attributes.color.array, v * 3);
    else { C.set(c === undefined ? '#ffffff' : c); for (let q = 0; q < cnt; q++) { k[(v + q) * 3] = C.r; k[(v + q) * 3 + 1] = C.g; k[(v + q) * 3 + 2] = C.b; } }
    if (g.index) for (let q = 0; q < g.index.count; q++) ix[i++] = g.index.array[q] + v; else for (let q = 0; q < cnt; q++) ix[i++] = q + v;
    v += cnt;
  }
  const o = new THREE.BufferGeometry();
  o.setAttribute('position', new THREE.BufferAttribute(p, 3)); o.setAttribute('normal', new THREE.BufferAttribute(n, 3)); o.setAttribute('color', new THREE.BufferAttribute(k, 3)); o.setIndex(new THREE.BufferAttribute(ix, 1));
  return o;
}
export const at = (x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) => new THREE.Matrix4().compose(new V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new V3(sx, sy, sz));
