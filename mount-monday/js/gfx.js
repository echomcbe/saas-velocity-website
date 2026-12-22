// Shared graphics: the light at each hour of the day, noise, haze, the one material everything solid uses, and a kit for building shapes.
import * as T from '../vendor/three.module.js';
const { PI, sin, cos, min, max, abs, floor, hypot, sqrt } = Math, col = h => new T.Color(h), V3 = T.Vector3;
const sun = (az, el) => { const a = az * PI / 180, e = el * PI / 180; return new V3(sin(a) * cos(e), sin(e), cos(a) * cos(e)); };
// The light at each height. y is metres climbed.
export const HOURS = [
  { y: -30, sun: sun(100, 3.5), c: col('#ff9d7a').multiplyScalar(2.5), top: col('#24408f'), low: col('#f3a3a0'), glow: 1.15, fog: .0042, sea: col('#8f86c8'), lit: col('#ffb9a2'), expo: 1.2, warm: col('#fff1ea'), cool: col('#b9b4ff'), stars: .45, high: .4, amb: 1.05 },
  { y: 14, sun: sun(112, 9), c: col('#ffb27a').multiplyScalar(3.5), top: col('#2f62b8'), low: col('#ffc3a0'), glow: 1.1, fog: .0036, sea: col('#a39ad6'), lit: col('#ffd3b0'), expo: 1.1, warm: col('#fff3e4'), cool: col('#b9c2ff'), stars: .1, high: .5, amb: 1 },
  { y: 34, sun: sun(128, 17), c: col('#ffce94').multiplyScalar(3.9), top: col('#2a78d0'), low: col('#ffe0bd'), glow: .9, fog: .003, sea: col('#a9b6e6'), lit: col('#ffe9cf'), expo: 1.06, warm: col('#fff6e8'), cool: col('#bccfff'), stars: 0, high: .5, amb: 1 },
  { y: 62, sun: sun(150, 30), c: col('#ffeccb').multiplyScalar(3.8), top: col('#1f7fe0'), low: col('#cdebff'), glow: .6, fog: .0025, sea: col('#a8c8f2'), lit: col('#ffffff'), expo: 1.04, warm: col('#fffaf0'), cool: col('#c3dcff'), stars: 0, high: .42, amb: 1.02 },
  { y: 92, sun: sun(172, 44), c: col('#fff6e4').multiplyScalar(3.7), top: col('#1a78e6'), low: col('#bfe6ff'), glow: .45, fog: .0021, sea: col('#a9d0f6'), lit: col('#ffffff'), expo: 1.04, warm: col('#fffcf4'), cool: col('#c9e2ff'), stars: 0, high: .36, amb: 1.05 },
  { y: 190, sun: sun(215, 60), c: col('#fff4dc').multiplyScalar(3.6), top: col('#1a6fdc'), low: col('#c6e6ff'), glow: .5, fog: .0018, sea: col('#b0d2f6'), lit: col('#ffffff'), expo: .88, warm: col('#fffaf0'), cool: col('#c9dcff'), stars: 0, high: .4, amb: 1 },
  { y: 300, sun: sun(262, 15), c: col('#ffb060').multiplyScalar(4.4), top: col('#3553b4'), low: col('#ffbf86'), glow: 1.15, fog: .0016, sea: col('#b08fd0'), lit: col('#ffcf98'), expo: .95, warm: col('#fff0da'), cool: col('#bfb2ff'), stars: .05, high: .55, amb: 1 },
];
export const U = { uTime: { value: 0 }, uSun: { value: new V3(0, 1, 0) }, uSunC: { value: col('#fff') }, uTop: { value: col('#000') }, uLow: { value: col('#000') }, uGlow: { value: 1 }, uFog: { value: .003 }, uSea: { value: col('#000') }, uLit: { value: col('#000') }, uStars: { value: 0 }, uHigh: { value: 0 }, uFoot: { value: new T.Vector4(0, -99, 0, 0) }, uNoise: { value: null }, uDither: { value: 0 } };
export const look = { expo: 1, warm: col('#fff'), cool: col('#fff'), amb: 1 };
export function setHour(y) { let i = 0; while (i < HOURS.length - 2 && y > HOURS[i + 1].y) i++; const a = HOURS[i], b = HOURS[i + 1], t = min(1, max(0, (y - a.y) / (b.y - a.y))), k = t * t * (3 - 2 * t); U.uSun.value.copy(a.sun).lerp(b.sun, k).normalize(); for (const [u, n] of [['uSunC', 'c'], ['uTop', 'top'], ['uLow', 'low'], ['uSea', 'sea'], ['uLit', 'lit']]) U[u].value.copy(a[n]).lerp(b[n], k); for (const [u, n] of [['uGlow', 'glow'], ['uFog', 'fog'], ['uStars', 'stars'], ['uHigh', 'high']]) U[u].value = a[n] + (b[n] - a[n]) * k; look.expo = a.expo + (b.expo - a.expo) * k; look.amb = a.amb + (b.amb - a.amb) * k; look.warm.copy(a.warm).lerp(b.warm, k); look.cool.copy(a.cool).lerp(b.cool, k); }

export function makeNoise(aniso) {       // r: soft clouds, g: fine grain, b: weave, a: white noise. Tiles.
  const N = 256; let s = 11; const r = () => (s = (s * 16807) % 2147483647) / 2147483647, layer = n => { const g = Float32Array.from({ length: n * n }, r); return (x, y) => { const fx = x / N * n, fy = y / N * n, a = floor(fx), b = floor(fy); let u = fx - a, v = fy - b; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); const q = (i, j) => g[((b + j) % n) * n + (a + i) % n]; return (q(0, 0) * (1 - u) + q(1, 0) * u) * (1 - v) + (q(0, 1) * (1 - u) + q(1, 1) * u) * v; }; };
  const fbm = (n, o) => { const L = []; let a = .5, t = 0; for (let i = 0; i < o; i++) { L.push([layer(n), a]); t += a; n *= 2; a *= .53; } return (x, y) => { let q = 0; for (const [f, w] of L) q += f(x, y) * w; return q / t; }; }, A = fbm(4, 6), B = fbm(20, 4), d = new Uint8Array(N * N * 4);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = (y * N + x) * 4; d[i] = A(x, y) * 255; d[i + 1] = B(x, y) * 255; d[i + 2] = 255 * (.5 + .25 * sin(x / N * PI * 2 * 32) * (floor(y / 4) % 2 ? 1 : -1) + .25 * sin(y / N * PI * 2 * 32)); d[i + 3] = r() * 255; }
  const t = new T.DataTexture(d, N, N, T.RGBAFormat); t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = aniso; t.needsUpdate = true; U.uNoise.value = t;
}
export const AIR = `
uniform vec3 uSun, uSunC, uTop, uLow, uSea, uLit; uniform float uGlow, uFog, uStars, uHigh, uTime; uniform sampler2D uNoise;
vec3 skyBase(vec3 d) { float y = max(d.y, 0.), mu = max(dot(d, uSun), 0.); vec3 c = mix(uLow, uTop, pow(y, .55)); c += uSunC * uGlow * (.05 * pow(mu, 4.) + .13 * pow(mu, 22.)) * (1. - .5 * y); c += uSunC * uGlow * .09 * exp(-y * 8.) * pow(.5 + .5 * dot(normalize(d.xz + 1e-5), normalize(uSun.xz)), 3.); return c; }
vec3 haze(vec3 c, vec3 pos, vec3 eye) { vec3 d = pos - eye; float l = length(d); d /= l; float low = exp(-max(min(pos.y, eye.y) + 16., 0.) * .085); float f = 1. - exp(-pow(l * uFog * (.62 + 1.7 * low), 1.35)); vec3 a = mix(skyBase(normalize(vec3(d.x, max(d.y, 0.) * .6 + .03, d.z))), uLit * .85, clamp(low * .7, 0., .8)); return mix(c, a, clamp(f, 0., 1.)); }
`;
export const air = () => ({ ...U });
// The material for everything solid. Per-vertex: colour, then mat = roughness, metalness, glow, softness (cloth sheen), and baked shade.
export function solid(o = {}) {
  const { skin, ghost, plain, own, ...rest } = o, m = new T.MeshStandardMaterial({ vertexColors: true, roughness: 1, metalness: 1, ...rest });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, own || {}); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 mat; attribute float shade; attribute vec2 tile; varying vec4 vMat; varying float vShade; varying vec2 vTile; varying vec3 vWp, vWn;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vMat = mat; vShade = shade; vTile = tile;').replace('#include <project_vertex>', `#include <project_vertex>
      { vec4 w4 = vec4(transformed, 1.); vec3 n3 = objectNormal;
      #ifdef USE_INSTANCING
        w4 = instanceMatrix * w4; n3 = mat3(instanceMatrix) * n3;
      #endif
      vWp = (modelMatrix * w4).xyz; vWn = mat3(modelMatrix) * n3; }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec4 vMat; varying float vShade; varying vec2 vTile; varying vec3 vWp, vWn; uniform vec4 uFoot; ${plain || skin ? '' : 'uniform sampler2D uAtlas;'} ${ghost ? 'uniform float uFade; uniform vec3 uGhost;' : ''}\n${AIR}`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 wn0 = normalize(vWn); ${ghost ? 'if (texture2D(uNoise, gl_FragCoord.xy / 256.).a > uFade) discard;' : ''}
        ${plain || skin ? '' : 'if (vTile.x >= 0.) { vec4 q = texture2D(uAtlas, vTile); if (q.a < .5) discard; diffuseColor.rgb = q.rgb; }'}
        { vec3 an = abs(wn0); vec2 p = an.y > .6 ? vWp.xz : an.x > an.z ? vWp.zy : vWp.xy; vec4 q = texture2D(uNoise, p * .11), g = texture2D(uNoise, p * .9); float soft = vMat.w; diffuseColor.rgb *= ${skin ? '1.' : '1. + (q.r - .5) * .22 + (g.g - .5) * .1 * (1. - vMat.y)'}; diffuseColor.rgb *= 1. - soft * .16 * (1. - texture2D(uNoise, p * 1.15).b); }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(vMat.x + (texture2D(uNoise, vWp.xz * .4 + vWp.y * .3).g - .5) * .16, .05, 1.);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = vMat.y;')
      .replace('#include <aomap_fragment>', '{ float ao = vShade; reflectedLight.indirectDiffuse *= ao; reflectedLight.indirectSpecular *= ao * ao; reflectedLight.directDiffuse *= mix(.62, 1., ao); reflectedLight.directSpecular *= ao; }')
      .replace('#include <opaque_fragment>', `{ vec3 V = normalize(cameraPosition - vWp); float nv = max(dot(wn0, V), 0.), rim = pow(1. - nv, 3.4);
          outgoingLight += diffuseColor.rgb * vMat.w * pow(1. - nv, 2.) * (skyBase(wn0) * .35 + uSunC * .05) * vShade;
          outgoingLight += rim * vShade * (skyBase(reflect(-V, wn0)) * .16 + uSunC * .1 * pow(max(dot(-V, uSun), 0.), 3.)); outgoingLight += diffuseColor.rgb * vMat.z * 2.4;
          ${skin ? '' : 'float under = uFoot.y - vWp.y; if (under > -.35 && wn0.y > .25 && uFoot.w > 0.) { float q = length(vWp.xz - uFoot.xz), w = .4 + min(under, 6.) * .02; outgoingLight *= 1. - uFoot.w * (.62 * smoothstep(w, w * .35, q) + .3 * smoothstep(.07, .02, abs(q - w - .1)) * step(.6, under)); }'}
          ${ghost ? 'outgoingLight = mix(outgoingLight, uGhost * (.35 + dot(outgoingLight, vec3(.4))), .5) + uGhost * rim * 1.1;' : ''}
          outgoingLight = haze(outgoingLight, vWp, cameraPosition); }
        #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'solid' + [skin, ghost, plain].map(q => (q ? 1 : 0)).join(''); return m;
}

// A box with soft edges. n: how smooth the corners are.
export function rbox(w, h, d, r, n = 2) {
  if (Kit.detail < .35) return new T.BoxGeometry(w, h, d);
  r = min(r, w / 2, h / 2, d / 2); const H = [w / 2, h / 2, d / 2], p = [], nn = [], ix = [], t = []; for (let i = 0; i <= n; i++) t.push(-1 - 1 + i / n); const K = [...t.map(q => q + 1), ...t.map(q => -(q + 1)).reverse()], m = K.length;      // -1..0 on one corner, 0..1 on the other
  for (let ax = 0; ax < 3; ax++) for (const sg of [-1, 1]) { const u = (ax + 1) % 3, v = (ax + 2) % 3, b = p.length / 3; for (let j = 0; j < m; j++) for (let i = 0; i < m; i++) { const q = [0, 0, 0], c = [0, 0, 0], lo = i <= n, lv = j <= n; q[ax] = sg; q[u] = Math.tan(K[i] * PI / 4); q[v] = Math.tan(K[j] * PI / 4); c[ax] = sg * (H[ax] - r); c[u] = (lo ? -1 : 1) * (H[u] - r); c[v] = (lv ? -1 : 1) * (H[v] - r); const l = hypot(...q); for (let k = 0; k < 3; k++) { nn.push(q[k] / l); p.push(c[k] + q[k] / l * r); } } for (let j = 0; j < m - 1; j++) for (let i = 0; i < m - 1; i++) { const a = b + j * m + i; if (sg > 0) ix.push(a, a + 1, a + m, a + 1, a + m + 1, a + m); else ix.push(a, a + m, a + 1, a + 1, a + m, a + m + 1); } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(nn, 3)); g.setIndex(ix); return g;
}
// A disc with rounded rims
export function rcan(r, h, e = .08, seg = 28, r2 = r) { e = min(e, h / 2, r * .5); const q = [[0, -h / 2]]; const S = Kit.detail < .7 ? 1 : 3; for (let i = 0; i <= S; i++) { const a = i / S * PI / 2; q.push([r2 - e + sin(a) * e, -h / 2 + e - cos(a) * e]); } for (let i = 0; i <= S; i++) { const a = i / S * PI / 2; q.push([r - e + cos(a) * e, h / 2 - e + sin(a) * e]); } q.push([0, h / 2]); return new T.LatheGeometry(q.map(v => new T.Vector2(max(0, v[0]), v[1])), seg); }

const M4 = new T.Matrix4(), N3 = new T.Matrix3(), va = new V3(), C = new T.Color(), Q = new T.Quaternion(), E = new T.Euler();
export const MAT = { wood: [.62, 0, 0, 0], paint: [.38, 0, 0, 0], gloss: [.16, 0, 0, 0], metal: [.28, .95, 0, 0], brass: [.24, 1, 0, 0], cloth: [.95, 0, 0, 1], paper: [.86, 0, 0, 0], plastic: [.42, 0, 0, 0], rubber: [.88, 0, 0, .2], crumb: [.96, 0, 0, .35], china: [.12, 0, 0, 0], glow: [.6, 0, 1, 0], road: [.95, 0, 0, 0], glass: [.06, .1, 0, 0], skin: [.6, 0, 0, .35] };
const seg = (n, lo = 6) => max(lo, Math.round(n * Kit.detail));
export class Kit {
  static detail = 1;       // turn down for things seen from far away
  constructor() { this.p = []; this.n = []; this.c = []; this.m = []; this.t = []; this.i = []; this.base = null; }
  // o: r = [x, y, z] turn, s = scale, tint(x, y, z) = colour change
  put(g, color, mat, x = 0, y = 0, z = 0, o = {}) { const s = o.s === undefined ? [1, 1, 1] : typeof o.s === 'number' ? [o.s, o.s, o.s] : o.s, r = o.r || [0, 0, 0]; M4.compose(va.set(x, y, z), Q.setFromEuler(E.set(r[0], r[1], r[2], o.order || 'XYZ')), new V3(...s)); if (this.base) M4.premultiply(this.base); N3.getNormalMatrix(M4); if (!g.attributes.normal) g.computeVertexNormals(); const P = g.attributes.position, N = g.attributes.normal, b = this.p.length / 3, w = typeof mat === 'string' ? MAT[mat] : mat; C.set(color); const flip = s[0] * s[1] * s[2] < 0; for (let i = 0; i < P.count; i++) { va.fromBufferAttribute(P, i); const lx = va.x, ly = va.y, lz = va.z; va.applyMatrix4(M4); this.p.push(va.x, va.y, va.z); va.fromBufferAttribute(N, i).applyMatrix3(N3).normalize(); this.n.push(va.x, va.y, va.z); const k = o.tint ? o.tint(lx, ly, lz) : 1; if (typeof k === 'number') this.c.push(C.r * k, C.g * k, C.b * k); else this.c.push(k.r, k.g, k.b); this.m.push(w[0], w[1], w[2], w[3]); if (o.uv && g.attributes.uv) { const u = g.attributes.uv; this.t.push(o.uv[0] + u.getX(i) * o.uv[2], o.uv[1] + u.getY(i) * o.uv[3]); } else this.t.push(-1, -1); } const I = g.index ? g.index.array : Array.from({ length: P.count }, (_, i) => i); for (let i = 0; i < I.length; i += 3) flip ? this.i.push(b + I[i], b + I[i + 2], b + I[i + 1]) : this.i.push(b + I[i], b + I[i + 1], b + I[i + 2]); return this; }
  box(w, h, d, c, mat, x, y, z, o = {}) { return this.put(rbox(w, h, d, o.e === undefined ? min(w, h, d) * .16 : o.e, Kit.detail < .7 ? 1 : o.n || 1), c, mat, x, y, z, o); }
  can(r, h, c, mat, x, y, z, o = {}) { return this.put(rcan(r, h, o.e, seg(o.n || 24), o.r2), c, mat, x, y, z, o); }
  ball(r, c, mat, x, y, z, o = {}) { return this.put(new T.SphereGeometry(r, seg(o.n || 18), max(4, floor(seg(o.n || 18) * .65))), c, mat, x, y, z, o); }
  ring(r, t, c, mat, x, y, z, o = {}) { return this.put(new T.TorusGeometry(r, t, seg(o.m || 8, 4), seg(o.n || 28, 7), o.arc || PI * 2), c, mat, x, y, z, o); }
  lathe(q, c, mat, x, y, z, o = {}) { return this.put(new T.LatheGeometry(q.map(v => new T.Vector2(...v)), seg(o.n || 28)), c, mat, x, y, z, o); }
  tube(q, r, c, mat, o = {}) { return this.put(new T.TubeGeometry(new T.CatmullRomCurve3(q.map(v => new V3(...v)), o.closed), o.k || 16, r, o.n || 8, o.closed), c, mat, 0, 0, 0, o); }
  plate(pts, d, c, mat, x, y, z, o = {}) { const s = pts instanceof T.Shape ? pts : new T.Shape(pts.map(v => new T.Vector2(...v))), b = o.b === undefined ? .04 : o.b; const g = new T.ExtrudeGeometry(s, { depth: max(.001, d - b * 2), bevelEnabled: b > 0, bevelSize: b, bevelThickness: b, bevelSegments: Kit.detail < .7 ? 1 : 2, curveSegments: seg(o.n || 14, 3) }); g.translate(0, 0, -d / 2 + b); return this.put(g, c, mat, x, y, z, o); }
  pic(tile, w, h, x, y, z, o = {}) { return this.put(new T.PlaneGeometry(w, h), '#ffffff', o.mat || 'paper', x, y, z, { ...o, uv: tile }); }
  mesh() { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new T.Float32BufferAttribute(this.c, 3)); g.setAttribute('mat', new T.Float32BufferAttribute(this.m, 4)); g.setAttribute('tile', new T.Float32BufferAttribute(this.t, 2)); g.setAttribute('shade', new T.Float32BufferAttribute(new Float32Array(this.p.length / 3).fill(1), 1)); g.setIndex(this.p.length / 3 > 65535 ? new T.Uint32BufferAttribute(this.i, 1) : new T.Uint16BufferAttribute(this.i, 1)); return g; }
}
