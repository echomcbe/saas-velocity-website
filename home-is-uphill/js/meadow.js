// The meadow. Every blade of grass is worked out on the graphics card: where it stands, how it bends in the wind, how the sun shines through it.
// The ground around you is cut into small squares. Only squares in view are drawn, with fewer and wider blades the further away they are.
import { frost } from './frost.js';
import * as T from '../vendor/three.module.js';
import { AIR, LAND, GRASS, airU, U } from './air.js';
import { drift, moor } from './bloom.js';
const P = 1.5, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, fl = Math.floor;
const hash = (i, j) => { let h = Math.imul(i, 374761393) ^ Math.imul(j, 668265263); h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
const vn = (x, z) => { const i = fl(x), j = fl(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return (hash(i, j) * (1 - a) + hash(i + 1, j) * a) * (1 - b) + (hash(i, j + 1) * (1 - a) + hash(i + 1, j + 1) * a) * b; };
// share of all blades, pieces in a blade, how far away
const LOD = [[1, 4, 9], [.5, 3, 20], [.225, 2, 43], [.09, 1, 94]];
const VERT = `#define NODERIV
#include <common>
#include <shadowmap_pars_vertex>
${AIR}${LAND}${GRASS}
attribute vec2 bl, pt; uniform highp sampler2D uF0, uF1; uniform vec2 uMid; uniform vec4 uFeet[8]; uniform float uWind, uWet, uPx; varying vec3 vA, vB; varying vec4 vH;
vec4 fet(highp sampler2D t, vec2 p, float c, int m) { vec2 q = p / c, i = floor(q), f = q - i; ivec2 a = ivec2(i); return mix(mix(texelFetch(t, a & m, 0), texelFetch(t, (a + ivec2(1, 0)) & m, 0), f.x), mix(texelFetch(t, (a + ivec2(0, 1)) & m, 0), texelFetch(t, (a + ivec2(1, 1)) & m, 0), f.x), f.y); }
uint rn(inout uint s) { s = s * 747796405u + 2891336453u; uint w = ((s >> ((s >> 28u) + 4u)) ^ s) * 277803737u; return (w >> 22u) ^ w; }
float rf(inout uint s) { return float(rn(s) >> 8u) / 16777216.; }
void main() {
 uint s = (uint(int(pt.x) + 8192) * 73856093u) ^ (uint(int(pt.y) + 8192) * 19349663u); vec2 off = vec2(rf(s), rf(s)); s += uint(position.z * 4096. + .5) * 83492791u; rn(s); vec4 h = vec4(rf(s), rf(s), rf(s), rf(s)), h2 = vec4(rf(s), rf(s), rf(s), rf(s));
 vec2 p = (pt + fract(position.xy + off)) * ${P.toFixed(1)} + (h2.xy - .5) * .1; vec2 q = abs(p - uMid); vec4 f = max(q.x, q.y) < 60. ? fet(uF0, p, .5, 255) : fet(uF1, p, 1.5, 127); vec3 root = vec3(p.x, f.x, p.y); float d = distance(root, cameraPosition), rank = position.z;
 float lim = mix(1., .5, smoothstep(5., 8.6, d)); lim = mix(lim, .225, smoothstep(12.5, 18.5, d)); lim = mix(lim, .09, smoothstep(27., 41., d)); float s0 = smoothstep(lim, lim * .78, rank) * (1. - smoothstep(62., 91., d)) * smoothstep(h.x * .8, h.x * .8 + .2, f.y);
 // tussocks: neighbours grow away from the same middle and share a height
 vec2 cw = p + (vec2(gvn(p * 1.9), gvn(p * 1.9 + 31.)) - .5) * .5, cc = floor(cw / .42), cf = cw - (cc + .5) * .42; float ch = ghash(cc + 7.3), an = h.y * 6.2832; vec2 dir = normalize(vec2(sin(an), cos(an)) + cf * mix(3., 7., ch));
 float t = bl.y, side = bl.x; bool stalk = h2.z > .955 && f.z > .2 && rank < .5; float len = f.z * (.5 + .62 * h.z) * (.72 + .5 * ch) * s0; if (stalk) len *= 1.5; float lean = stalk ? .16 + .2 * h.w : .22 + .62 * h.w * h.w + .12 * ch;
 vec3 up = vec3(0., 1., 0.), b = up * len * mix(.62, .8, h.w), c = vec3(dir.x * lean, sqrt(max(.05, 1. - lean * lean)) * mix(.97, .82, lean), dir.y * lean) * len;
 vec2 wd = vec2(.93, .37); float g1 = gvn(p * .055 - wd * uTime * .62), g2 = gvn(p * .31 - wd * uTime * 1.5), g = g1 * g1 * 1.25 + g2 * .28, w = (.05 + .42 * g) * (.35 + .65 * uWind), fx = sin(uTime * (3.2 + 3. * h.x) + h.y * 40.) * .035 * (.4 + g) * uWind; c.xz += (wd * min(w, .95) + dir.yx * vec2(-1., 1.) * fx) * len; c.y -= w * w * .42 * len; b.xz += wd * w * .25 * len;
 for (int i = 0; i < 8; i++) { vec4 k = uFeet[i]; if (k.w < .01) continue; vec2 v = p - k.xy; float l = length(v) + .001, a = smoothstep(k.z, k.z * .3, l) * k.w; if (a > .001) { c.xz += v / l * a * len * .75; c.y *= 1. - a * .82; b.y *= 1. - a * .7; b.xz += v / l * a * len * .3; } }
 vec3 o = (2. * (1. - t) * t) * b + t * t * c, tg = normalize((2. - 4. * t) * b + 2. * t * c + up * .0001), V = normalize(cameraPosition - root - o);
 vec3 S = normalize(vec3(-dir.y, .0, dir.x)), R = normalize(cross(up, V)); S = normalize(mix(S, R * (dot(S, R) < 0. ? -1. : 1.), .45 + .25 * smoothstep(6., 30., d)));
 float wide = (.0031 + .0034 * h2.w) * pow(1. / lim, .8) * (1. - .55 * float(stalk)), pr = stalk ? (t > .55 ? 1.05 : .8) : 1. - t * t * .85; if (t > .99) pr = 0.; wide = max(wide, d * uPx * .62) * min(1., s0 * 3.); vec3 wp = root + o + S * side * wide * pr; wp.y -= .015;
 vec3 N = normalize(cross(S, tg)); if (dot(N, V) < 0.) N = -N; vec3 nb = normalize(N + S * side * .55), n = normalize(mix(nb, up, .3 + .4 * smoothstep(8., 40., d)));
 float dry = clamp(f.w + dryAt(p, f.x) + (h2.x - .5) * .5 + (ch - .5) * .22, 0., 1.); vec3 alb = grassAt(p, dry) * mix(.62, 1.25, t) * (.8 + .4 * h.x); alb = mix(alb, vec3(.24, .19, .085), smoothstep(.72, 1., t) * smoothstep(.35, .9, h2.y + dry * .4) * .75); if (stalk) alb = mix(alb, vec3(.2, .155, .075), smoothstep(.3, .6, t)); alb *= 1. - .25 * uWet;
 float deep = clamp(f.z * 3.2, .3, 1.) * f.y, fa = smoothstep(14., 48., d), ao = mix(1., mix(mix(.2, .5, fa), 1., pow(t, .75)), deep), so = mix(1., mix(mix(.14, .5, fa), 1., smoothstep(0., .8, t)), deep); float sh = sunOn(faceAt(p).b) * canopy(wp, .25);
 float nl = dot(n, uSun), front = max(nl, 0.) * .8 + max(nl * .5 + .5, 0.) * .2, back = max(-dot(nb, uSun), 0.) * .55 + pow(max(dot(-V, uSun), 0.), 5.) * .95; vec3 hv = normalize(V + uSun); float sp = pow(max(dot(nb, hv), 0.), mix(22., 60., uWet)) * (.1 + .5 * uWet) * t;
 vA = uSunCol * sh * so * (alb * front + alb * vec3(1.25, 1.3, .55) * back * (.35 + .65 * t) + sp); vB = alb * (skyLight(n) * ao * 1.05 + fireAt(wp, n) * 1.2) + skyAt(reflect(-V, nb) * vec3(1., 1., 1.) + vec3(0., .25, 0.), 6.) * .028 * t * ao * (1. + 2. * uWet) * uAmb;
 vec3 hd = normalize(wp - cameraPosition), hc = skyAt(normalize(vec3(hd.x, max(hd.y, 0.) * .5 + .035, hd.z)), 5.); float hm = max(hc.r, max(hc.g, hc.b)); vH = vec4(hc / (1. + max(0., hm - .9) * .42), hazeAt(cameraPosition, wp));
 vec3 transformedNormal = vec3(0., 1., 0.); vec4 worldPosition = vec4(wp, 1.);
 #include <shadowmap_vertex>
 gl_Position = s0 < .02 ? vec4(2., 2., 2., 1.) : projectionMatrix * viewMatrix * vec4(wp, 1.); }`;
const FRAG = `#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
varying vec3 vA, vB; varying vec4 vH; void main() { gl_FragColor = vec4(mix(vA * getShadowMask() + vB, vH.rgb, vH.a), 1.); }`;
export class Meadow {
  constructor(scene, land, amount, trees) {
    this.land = land; this.trees = trees; this.solids = []; this.feet = Array.from({ length: 8 }, () => new T.Vector4(0, 0, .5, 0)); this.F = [this.field(256, .5), this.field(128, 1.5)]; const n = Math.round(420 * amount); this.lods = [];
    const mat = this.mat = new T.ShaderMaterial({ lights: true, side: T.DoubleSide, vertexShader: VERT, fragmentShader: FRAG, uniforms: { ...T.UniformsUtils.merge([T.UniformsLib.lights]), ...airU(), uF0: { value: this.F[0].t }, uF1: { value: this.F[1].t }, uMid: { value: new T.Vector2() }, uFeet: { value: this.feet }, uPx: { value: .001 } } });
    this.group = new T.Group(); scene.add(this.group); LOD.forEach(([share, seg, far], k) => { const g = new T.InstancedBufferGeometry(), pos = [], bl = [], id = [], m = Math.ceil(n * share); for (let i = 0; i < m; i++) { const x = (.5 + i * .7548776662466927) % 1, z = (.5 + i * .5698402909980532) % 1, r = i / n, a = pos.length / 3; for (let j = 0; j < seg; j++) for (const s of [-1, 1]) { pos.push(x, z, r); bl.push(s, j / seg); } pos.push(x, z, r); bl.push(0, 1); for (let j = 0; j < seg - 1; j++) { const q = a + j * 2; id.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); } const q = a + (seg - 1) * 2; id.push(q, q + 1, q + 2); } g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('bl', new T.Float32BufferAttribute(bl, 2)); g.setIndex(id); const max = [420, 1200, 3600, 14000][k], at = new T.InstancedBufferAttribute(new Float32Array(max * 2), 2); at.setUsage(T.DynamicDrawUsage); g.setAttribute('pt', at); g.instanceCount = 0; const o = new T.Mesh(g, mat); o.frustumCulled = false; o.receiveShadow = true; this.group.add(o); this.lods.push({ o, g, at, far, max, n: 0, blades: m, per: (seg * 2 - 1) * 3 }); });
    this.ring = []; const R = Math.ceil(94 / P); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) if (Math.hypot(i, j) * P < 95) this.ring.push(i, j);
  }
  field(n, c) { const d = new Float32Array(n * n * 4), t = new T.DataTexture(d, n, n, T.RGBAFormat, T.FloatType); t.minFilter = t.magFilter = T.NearestFilter; t.needsUpdate = true; return { n, c, d, t, x: 1e9, z: 1e9 }; }
  // What the ground is like here: how high, how thick the grass, how long, how dry.
  cell(x, z, o, k, near) {
    const L = this.land, y = L.at(x, z), dx = L.at(x + 1.5, z) - L.at(x - 1.5, z), dz = L.at(x, z + 1.5) - L.at(x, z - 1.5), ny = 3 / Math.hypot(dx, 3, dz), a = vn(x * .021, z * .021), b = vn(x * .13, z * .13), c = vn(x * .7 + 9, z * .7), away = L.path(x, z); let dens = sm(1.05, 2, away + (c - .5) * 1.2 + (b - .5) * .7) * (1 - sm(.24, .42, 1 - ny + (b - .5) * .1)), snow = U.uSnow.value; dens *= sm(2.8, 5.4, y + (b - .5) * 2.4) * (1 - sm(snow - 60, snow - 8, y + frost(x, z) + (a - .5) * 90 + (c - .5) * 20)); dens *= .62 + .38 * sm(.2, .55, b * .55 + c * .45);
    const high = clamp((y - 150) / 170, 0, 1); let len = (.24 + .44 * sm(.3, .7, a * .5 + b * .5) + .1 * c) * (1 - .45 * high), dry = 0; const edge = 1 - sm(1.4, 4, away); const fd = sm(.05, .5, drift(x, z)), md = moor(x, z, y); len *= (1 - Math.max(.55 * edge, .36 * fd)) * (1 - .4 * md); dens *= (1 - .15 * fd) * (1 - .4 * md); if (dens > 0) { let wood = 0; for (const q of this.close(x, z)) { const r = Math.hypot(q.x - x, q.z - z); wood = Math.max(wood, 1 - sm(.6, 4.4, r)); } dens *= 1 - .72 * wood; len *= 1 - .4 * wood; dry += wood * .1; for (const q of near) { const X = x - q.x, Z = z - q.z; if (!q.box) { if (X * X + Z * Z < (q.r + .1) ** 2) dens = 0; } else { const c1 = Math.cos(q.yaw), s1 = Math.sin(q.yaw); if (Math.abs(X * c1 - Z * s1) < q.w / 2 + .15 && Math.abs(X * s1 + Z * c1) < q.d / 2 + .15) dens = 0; } } }
    o[k] = y; o[k + 1] = dens; o[k + 2] = len; o[k + 3] = dry;
  }
  close(x, z) { const k = fl(x / 6) + ',' + fl(z / 6); if (!this.map) { this.map = new Map(); for (const t of this.trees) for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const q = (fl(t.x / 6) + i) + ',' + (fl(t.z / 6) + j); (this.map.get(q) || this.map.set(q, []).get(q)).push(t); } } return this.map.get(k) || []; }
  fill(f, x, z, all) { const { n, c } = f, m = n - 1, cx = Math.round(x / c / 4) * 4, cz = Math.round(z / c / 4) * 4; if (!all && cx === f.x && cz === f.z) return; const h = n / 2, R = h * c + 3, near = this.solids.filter(q => Math.abs(q.x - x) < R && Math.abs(q.z - z) < R), old = !all && Math.abs(cx - f.x) < n && Math.abs(cz - f.z) < n; for (let j = cz - h; j < cz + h; j++) for (let i = cx - h; i < cx + h; i++) { if (old && i >= f.x - h && i < f.x + h && j >= f.z - h && j < f.z + h) { i = f.x + h - 1; continue; } this.cell(i * c, j * c, f.d, ((j & m) * n + (i & m)) * 4, near); } f.x = cx; f.z = cz; f.t.needsUpdate = true; }
  trim(k) { for (const l of this.lods) l.g.setDrawRange(0, Math.floor(l.blades * k) * l.per); }
  again() { for (const f of this.F) f.x = 1e9; }
  // Things that push the grass aside: feet, paws.
  push(i, x, z, r, k) { this.feet[i].set(x, z, r, k); }
  frame(cam, px) {
    if (!this.group.visible) return; const p = cam.position, C = this.F[1], n = 128, D = C.d; this.fill(this.F[0], p.x, p.z); this.fill(C, p.x, p.z); this.mat.uniforms.uMid.value.set(this.F[0].x * .5, this.F[0].z * .5); this.mat.uniforms.uPx.value = px; const fr = this.fr || (this.fr = new T.Frustum()), M = this.M || (this.M = new T.Matrix4()); fr.setFromProjectionMatrix(M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); const pl = fr.planes, L = this.lods; for (const l of L) l.n = 0; const ox = fl(p.x / P), oz = fl(p.z / P), Q = this.ring;
    for (let q = 0; q < Q.length; q += 2) { const i = ox + Q[q], j = oz + Q[q + 1], a = ((j & 127) * n + (i & 127)) * 4, b = ((j & 127) * n + (i + 1 & 127)) * 4, c = ((j + 1 & 127) * n + (i & 127)) * 4, e = ((j + 1 & 127) * n + (i + 1 & 127)) * 4; if (D[a + 1] + D[b + 1] + D[c + 1] + D[e + 1] < .02) continue; const x = (i + .5) * P, z = (j + .5) * P, y = (D[a] + D[b] + D[c] + D[e]) / 4 + .2; let out = false; for (let k = 0; k < 5; k++) { const w = pl[k]; if (w.normal.x * x + w.normal.y * y + w.normal.z * z + w.constant < -1.7) { out = true; break; } } if (out) continue; const d = Math.hypot(x - p.x, y - p.y, z - p.z) - 1.15; for (const l of L) if (d < l.far) { if (l.n < l.max) { l.at.array[l.n * 2] = i; l.at.array[l.n * 2 + 1] = j; l.n++; } break; } }
    for (const l of L) { l.g.instanceCount = l.n; l.o.visible = l.n > 0; l.at.clearUpdateRanges(); l.at.addUpdateRange(0, l.n * 2); l.at.needsUpdate = true; }
  }
}
