// What rings are made of. One material draws every solid substance (metal, lava rock, stone, wood, crystal, water, petals, feathers, enamel, pearl, night sky ...),
// a second one draws everything see-through (flames, arcs, rays, smoke, wing glass, soft light). Each vertex says what it is made of, so a whole ring is one or two draw calls and nothing new has to be compiled.
import * as THREE from 'three';
import { rng, tileNoise } from '../../util.js';

export const P = { PLAIN: 0, METAL: 1, LAVA: 2, STONE: 3, WOOD: 4, CRYSTAL: 5, WATER: 6, PETAL: 7, FEATHER: 8, ENAMEL: 9, PEARL: 10, NIGHT: 11, SCALE: 12, LAMP: 13, FUR: 14, CLOUD: 15, HORN: 16, PLUME: 17 };
export const V = { FLAME: 0, ARC: 1, RAY: 2, GLASS: 3, SMOKE: 4, FLARE: 5, SOFT: 6 };
export const ROW = { none: 0, flame: 1, wave: 2, frost: 3, key: 4, vine: 5, rune: 6, feather: 7, circuit: 8, lace: 9, moon: 10, sun: 11, thorn: 12, dots: 13, rope: 14, chevron: 15 };
// c colour, m metal, r roughness, g glow, w clearness (solids) or opacity (see-through), p pattern, e engraving row, v pattern option 0..255, f flutter 0..255
const D = (c, m, r, p, o = {}) => ({ c, m, r, g: 0, w: 0, p, e: 0, v: 0, f: 0, ...o });
export const S = {
  gold: D('#f0b445', 1, 0.2, P.METAL), paleGold: D('#f6d894', 1, 0.2, P.METAL), roseGold: D('#eba583', 1, 0.2, P.METAL), oldGold: D('#b98a3c', 1, 0.34, P.METAL), silver: D('#e2e8f0', 1, 0.17, P.METAL), steel: D('#9fb0c4', 1, 0.24, P.METAL), copper: D('#e08352', 1, 0.24, P.METAL), bronze: D('#b5793f', 1, 0.32, P.METAL), brass: D('#d9b24c', 1, 0.28, P.METAL), iron: D('#5a5f6b', 1, 0.42, P.METAL), gunmetal: D('#5d5576', 1, 0.28, P.METAL), blackMetal: D('#2c2b38', 1, 0.3, P.METAL),
  lava: D('#2a2024', 0, 0.62, P.LAVA, { g: 0.8 }), basalt: D('#33292b', 0, 0.55, P.LAVA, { g: 0.12 }), obsidian: D('#1d1418', 0, 0.12, P.PLAIN), ember: D('#ff7a22', 0, 0.5, P.LAMP, { g: 0.8 }), coal: D('#2b2223', 0, 0.8, P.LAVA, { g: 1 }),
  stone: D('#b58a5e', 0, 0.82, P.STONE, { v: 120 }), granite: D('#8b8c90', 0, 0.85, P.STONE, { v: 20 }), clay: D('#c0633d', 0, 0.75, P.STONE, { v: 60 }), onyx: D('#17151f', 0, 0.16, P.PLAIN), jade: D('#4fae86', 0, 0.18, P.CRYSTAL, { w: 0.3, v: 1 }), satin: D('#d8a060', 0.55, 0.36, P.PLAIN), marble: D('#efe9df', 0, 0.35, P.STONE, { v: 40 }), sand: D('#dcb377', 0, 0.85, P.STONE, { v: 160 }),
  wood: D('#7a5033', 0, 0.75, P.WOOD), bark: D('#5b3f2b', 0, 0.9, P.WOOD, { v: 200 }), bamboo: D('#9bbf5a', 0, 0.45, P.WOOD, { v: 10 }),
  ice: D('#aee4fb', 0, 0.06, P.CRYSTAL, { w: 0.85 }), frost: D('#e8f7ff', 0, 0.45, P.CRYSTAL, { w: 0.35 }), gem: D('#e0304a', 0, 0.03, P.CRYSTAL, { w: 0.95, v: 1 }), glass: D('#cfeffb', 0, 0.04, P.WATER, { w: 0.9, v: 0 }), water: D('#3fc4e0', 0, 0.05, P.WATER, { w: 0.85, v: 200 }), jelly: D('#ffb7c4', 0, 0.12, P.WATER, { w: 0.55, v: 40 }),
  petal: D('#ff9ecb', 0, 0.55, P.PETAL, { f: 18 }), leaf: D('#5fae3e', 0, 0.5, P.PETAL, { v: 120, f: 14 }), silk: D('#f3e8ff', 0, 0.4, P.PETAL, { v: 40, f: 30 }), feather: D('#f4f7fb', 0, 0.55, P.FEATHER, { f: 14 }), gloss: D('#2348b8', 0.35, 0.3, P.FEATHER, { v: 200, f: 10 }), plume: D('#e8eef5', 0, 0.5, P.PLUME, { v: 0 }),
  enamel: D('#7bc41e', 0, 0.09, P.ENAMEL), lacquer: D('#c81f2a', 0, 0.07, P.ENAMEL, { v: 0 }), porcelain: D('#fff6f2', 0, 0.12, P.ENAMEL, { v: 0 }), pearl: D('#fbeff0', 0, 0.16, P.PEARL), nacre: D('#dff3f2', 0, 0.2, P.PEARL, { v: 255 }),
  night: D('#141233', 0, 0.3, P.NIGHT, { g: 0.5 }), ink: D('#12101e', 0, 0.22, P.NIGHT, { g: 0.12 }), scale: D('#2c7a68', 0, 0.35, P.SCALE), skin: D('#c79a78', 0, 0.55, P.PLAIN), fur: D('#f2ede4', 0, 0.85, P.FUR), wool: D('#fff2ee', 0, 0.95, P.CLOUD), cloud: D('#f4f8ff', 0, 1, P.CLOUD, { g: 0.06 }),
  ivory: D('#f3e6c8', 0, 0.35, P.HORN, { v: 30 }), horn: D('#5a4334', 0, 0.42, P.HORN, { v: 160 }), bone: D('#e9dfc6', 0, 0.55, P.HORN, { v: 60 }), lamp: D('#ffd98a', 0, 0.4, P.LAMP, { g: 1 }), plain: D('#888888', 0, 0.4, P.PLAIN),
  // see-through: g glow strength, w how much it covers what is behind
  flame: { ...D('#ff8a2a', 0, 1, V.FLAME, { g: 0.9, w: 0.75, f: 90 }), veil: true }, arc: { ...D('#8fdcff', 0, 1, V.ARC, { g: 1, w: 0.5, f: 0 }), veil: true }, ray: { ...D('#ffe9a8', 0, 1, V.RAY, { g: 0.7, w: 0.1 }), veil: true }, wing: { ...D('#cfe9ff', 0, 1, V.GLASS, { g: 0.2, w: 0.45, f: 24 }), veil: true }, smoke: { ...D('#b7c7d8', 0, 1, V.SMOKE, { g: 0.2, w: 0.6, f: 40 }), veil: true }, flare: { ...D('#fff0b8', 0, 1, V.FLARE, { g: 0.8, w: 0 }), veil: true }, soft: { ...D('#ffffff', 0, 1, V.SOFT, { g: 0.6, w: 0.2 }), veil: true },
};

// ---------- textures made by code ----------
let noise3, engrave;
function noiseTexture() { // R soft noise, G distance to nearest cell, B cell borders, A fine grain; tiles in every direction
  const n = 40, cells = 5, r = rng(77), d = new Uint8Array(n * n * n * 4), pts = []; for (let i = 0; i < cells ** 3; i++) pts.push([r(), r(), r()]);
  const lat = (k) => { const a = new Float32Array(k * k * k); for (let i = 0; i < a.length; i++) a[i] = r(); return (x, y, z) => { const X = x * k, Y = y * k, Z = z * k, xi = Math.floor(X), yi = Math.floor(Y), zi = Math.floor(Z), s = (t) => t * t * (3 - 2 * t), u = s(X - xi), v = s(Y - yi), w = s(Z - zi), g = (i, j, l) => a[((l % k) * k + (j % k)) * k + (i % k)], m = (p, q, t) => p + (q - p) * t; return m(m(m(g(xi, yi, zi), g(xi + 1, yi, zi), u), m(g(xi, yi + 1, zi), g(xi + 1, yi + 1, zi), u), v), m(m(g(xi, yi, zi + 1), g(xi + 1, yi, zi + 1), u), m(g(xi, yi + 1, zi + 1), g(xi + 1, yi + 1, zi + 1), u), v), w); }; };
  const a = lat(4), b = lat(8), c = lat(16), e = lat(20); let o = 0;
  for (let z = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const px = x / n, py = y / n, pz = z / n, cx = Math.floor(px * cells), cy = Math.floor(py * cells), cz = Math.floor(pz * cells); let f1 = 9, f2 = 9;
    for (let k = -1; k <= 1; k++) for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const X = (cx + i + cells) % cells, Y = (cy + j + cells) % cells, Z = (cz + k + cells) % cells, q = pts[(Z * cells + Y) * cells + X], dx = cx + i + q[0] - px * cells, dy = cy + j + q[1] - py * cells, dz = cz + k + q[2] - pz * cells, l = Math.sqrt(dx * dx + dy * dy + dz * dz); if (l < f1) { f2 = f1; f1 = l; } else if (l < f2) f2 = l; }
    d[o++] = 255 * (a(px, py, pz) * 0.55 + b(px, py, pz) * 0.3 + c(px, py, pz) * 0.15); d[o++] = Math.min(255, f1 * 220); d[o++] = Math.min(255, (f2 - f1) * 330); d[o++] = 255 * e(px, py, pz);
  }
  const t = new THREE.Data3DTexture(d, n, n, n); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = t.wrapR = THREE.RepeatWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}
function engraveTexture() { // 16 rows of repeating engraved borders, white = cut into the metal
  const W = 1024, H = 1024, h = 64, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.strokeStyle = x.fillStyle = '#fff'; x.lineCap = x.lineJoin = 'round'; x.filter = 'blur(0.8px)';
  const r = rng(5), rep = (row, step, fn) => { x.save(); x.beginPath(); x.rect(0, row * h + 1, W, h - 2); x.clip(); for (let i = -1; i <= W / step; i++) { x.save(); x.translate(i * step, row * h); fn(i); x.restore(); } x.restore(); }, L = (w, ...p) => { x.lineWidth = w; x.beginPath(); x.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) x.lineTo(p[i], p[i + 1]); x.stroke(); }, C = (w, a, b, q, s = 0, e = 7) => { x.lineWidth = w; x.beginPath(); x.arc(a, b, q, s, e); x.stroke(); }, B = (w, ...p) => { x.lineWidth = w; x.beginPath(); x.moveTo(p[0], p[1]); x.bezierCurveTo(...p.slice(2)); x.stroke(); }, dot = (a, b, q) => { x.beginPath(); x.arc(a, b, q, 0, 7); x.fill(); }, leaf = (a, b, len, wid, ang) => { x.save(); x.translate(a, b); x.rotate(ang); x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(len / 2, -wid, len, 0); x.quadraticCurveTo(len / 2, wid, 0, 0); x.fill(); x.restore(); };
  rep(1, 64, () => { B(5, 0, 58, 26, 52, 8, 26, 32, 6); B(4, 32, 6, 28, 26, 52, 30, 40, 56); B(3, 20, 54, 32, 44, 24, 36, 34, 26); });
  rep(2, 64, () => { B(5, 0, 50, 18, 50, 18, 14, 40, 14); C(5, 42, 28, 13, -1.7, 2.6); B(3, 0, 60, 24, 60, 40, 50, 64, 60); });
  rep(3, 64, () => { for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3 + Math.PI / 6, c = Math.cos(a), s = Math.sin(a); L(3.4, 32, 32, 32 + c * 25, 32 + s * 25); for (const q of [12, 18]) { L(2.4, 32 + c * q, 32 + s * q, 32 + c * q + Math.cos(a + 0.8) * 7, 32 + s * q + Math.sin(a + 0.8) * 7); L(2.4, 32 + c * q, 32 + s * q, 32 + c * q + Math.cos(a - 0.8) * 7, 32 + s * q + Math.sin(a - 0.8) * 7); } } dot(0, 32, 4); dot(64, 32, 4); });
  rep(4, 64, () => { L(5, 0, 54, 0, 12, 50, 12, 50, 42, 24, 42, 24, 28, 36, 28); L(5, 0, 54, 64, 54); L(2.5, 0, 4, 64, 4); });
  rep(5, 128, () => { B(4, 0, 32, 32, 4, 96, 60, 128, 32); leaf(28, 20, 22, 9, -0.9); leaf(44, 24, 24, 10, 0.9); leaf(80, 42, 24, 10, -0.8); leaf(96, 44, 22, 9, 0.8); C(3, 62, 12, 6); C(3, 64, 52, 6); });
  rep(6, 64, (i) => { const q = ((i + 16) % 16) * 7; const g = rng(100 + q); L(4.5, 32, 8, 32, 56); const n = 2 + Math.floor(g() * 3); for (let k = 0; k < n; k++) { const y0 = 12 + g() * 36, side = g() < 0.5 ? -1 : 1, t = g(); if (t < 0.35) L(4, 32, y0, 32 + side * 17, y0 - 8 + g() * 16); else if (t < 0.7) C(3.6, 32 + side * 10, y0, 8, side < 0 ? 1.57 : -1.57, side < 0 ? 4.71 : 1.57); else dot(32 + side * 14, y0, 4); } L(2, 0, 3, 64, 3); L(2, 0, 61, 64, 61); });
  rep(7, 32, () => { B(3, 0, 32, 10, 28, 18, 14, 34, 6); B(3, 0, 32, 10, 36, 18, 50, 34, 58); B(2, 6, 32, 14, 30, 22, 20, 36, 14); B(2, 6, 32, 14, 34, 22, 44, 36, 50); L(4, 0, 32, 32, 32); });
  rep(8, 128, () => { L(4, 0, 16, 40, 16, 56, 32, 90, 32, 104, 16, 128, 16); L(4, 0, 48, 20, 48, 34, 34); L(4, 60, 52, 128, 52); C(4, 36, 32, 5); C(4, 58, 52, 5); dot(92, 32, 6); L(3, 74, 32, 74, 10); dot(74, 9, 4); });
  rep(9, 64, () => { C(3, 32, 64, 26, 3.14, 6.28); C(2.4, 32, 64, 17, 3.14, 6.28); for (let k = 0; k < 5; k++) { const a = 3.14 + (k + 0.5) * 0.628; dot(32 + Math.cos(a) * 33, 64 + Math.sin(a) * 33, 3); } C(3, 0, 18, 9, 0, 7); C(3, 64, 18, 9, 0, 7); dot(32, 18, 4); });
  rep(10, 256, () => { for (let k = 0; k < 5; k++) { const cx = 26 + k * 51, q = 17, f = [0.1, 0.55, 1, 0.55, 0.1][k], sgn = k < 2 ? 1 : -1; C(2.6, cx, 32, q); x.save(); x.beginPath(); x.arc(cx, 32, q, 0, 7); x.clip(); if (f === 1) dot(cx, 32, q); else { x.beginPath(); x.arc(cx, 32, q, 0, 7); x.arc(cx - sgn * q * (0.5 + f), 32, q * 1.02, 7, 0, true); x.fill('evenodd'); } x.restore(); dot(cx + 25.5, 32, 2.5); } });
  rep(11, 64, () => { for (let k = 0; k < 9; k++) { const a = Math.PI + (k * Math.PI) / 8; L(3, 32 + Math.cos(a) * 20, 58 + Math.sin(a) * 20, 32 + Math.cos(a) * (k % 2 ? 34 : 46), 58 + Math.sin(a) * (k % 2 ? 34 : 46)); } C(3.4, 32, 58, 13, 3.14, 6.28); L(3, 0, 60, 64, 60); });
  rep(12, 64, () => { B(4.5, 0, 32, 16, 18, 48, 46, 64, 32); L(4, 16, 27, 8, 8); L(4, 48, 38, 58, 58); leaf(30, 32, 18, 7, -1.1); C(2.6, 44, 22, 5); });
  rep(13, 32, (i) => { dot(16, 32, i % 2 ? 5 : 9); L(2.4, 0, 8, 32, 8); L(2.4, 0, 56, 32, 56); });
  rep(14, 32, () => { B(5, 0, 58, 14, 58, 18, 6, 32, 6); B(3, 10, 60, 22, 58, 26, 8, 40, 6); });
  rep(15, 32, () => { L(5, 0, 54, 16, 10, 32, 54); L(3, 4, 60, 16, 28, 28, 60); });
  void r; const px = x.getImageData(0, 0, W, H).data, d = new Uint8Array(W * H); for (let i = 0; i < d.length; i++) d[i] = px[i * 4];
  const t = new THREE.DataTexture(d, W, H, THREE.RedFormat); t.wrapS = THREE.RepeatWrapping; t.wrapT = THREE.ClampToEdgeWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; cv.width = 1; return t;
}
// A jeweller's photo studio: dark room, big soft lights, warm floor. Gives metal and gems their shine everywhere in the game.
export function studioEnv(renderer) {
  const s = new THREE.Scene(), box = (x, y, z, w, h, c, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  const dome = new THREE.Mesh(new THREE.SphereGeometry(20, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 d; void main(){ d=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec3 d; void main(){ float y=d.y; vec3 c=mix(vec3(.34,.27,.24),vec3(.2,.23,.3),smoothstep(-.5,.1,y)); c=mix(c,vec3(.62,.74,.95),smoothstep(.05,1.,y)); c*=.75+.25*sin(atan(d.z,d.x)*3.+.8); gl_FragColor=vec4(c,1.); }' })); s.add(dome);
  box(-7, 8, 7, 7, 6, '#fff4e2', 15); box(9, 3, 5, 2.2, 9, '#e6f0ff', 11); box(-10, 1, 0, 1.4, 9, '#ffffff', 8); box(2, 10, -6, 10, 2.5, '#dfe9ff', 9); box(8, 5, -8, 3, 7, '#ffe6c4', 9); box(-6, -7, 6, 8, 3, '#ffcf9c', 1.6); box(0, 1.2, 12, 2.4, 2.4, '#ffffff', 3.2);
  const g = new THREE.PMREMGenerator(renderer), rt = g.fromScene(s, 0.015, 0.1, 100); g.dispose(); s.traverse((o) => { o.geometry?.dispose(); o.material?.dispose(); }); return rt.texture;
}

export const U = { uT: { value: 0 }, uN: { value: null }, uEng: { value: null }, uStill: { value: 1 }, uPower: { value: 1 } };
const VERT_HEAD = /* glsl */`
attribute vec4 aC, aM, aK, aSpin; attribute vec3 aPiv; uniform float uT, uStill;
varying vec3 vP; varying vec4 vC, vM; varying vec2 vT; flat varying vec4 vK; varying float vS;
vec3 spinV(vec3 v){ float l=dot(aSpin.xyz,aSpin.xyz); if(l<.01) return v; vec3 k=aSpin.xyz/sqrt(l); float a=uT*uStill*aSpin.w,c=cos(a),s=sin(a); return v*c+cross(k,v)*s+k*dot(k,v)*(1.-c); }
vec3 flutter(vec3 p, vec3 n){ if(aK.w<1.) return p; float a=aK.w/255.*.16*uStill*min(uv.x*uv.x,1.); return p+n*a*sin(uT*(2.2+aK.w*.02)+aK.z*.37+uv.x*3.+p.x*2.)+vec3(a*.5*sin(uT*3.1+aK.z+uv.x*4.),0.,0.); }
`;
const FRAG = /* glsl */`
uniform highp sampler3D uN; uniform sampler2D uEng; uniform float uT, uPower;
varying vec3 vP; varying vec4 vC, vM; varying vec2 vT; flat varying vec4 vK; varying float vS;
vec3 heat(float x){ return vec3(1.,.09,.004)*smoothstep(0.,.4,x)*1.1+vec3(.55,.3,.01)*smoothstep(.3,.8,x)*1.3+vec3(.2,.35,.08)*smoothstep(.75,1.,x); }
vec3 hue(float t){ return .5+.5*cos(6.2831*(t+vec3(0.,.33,.67))); }
`;
// height field of each pattern: how the surface is carved, in ring units
const HEIGHT = /* glsl */`
// overlapping scales, tips toward +x: x height, y how close to the rim, z random per scale, w along the scale
vec4 scales(vec2 q){ float r=floor(q.x), f=q.x-r, y=fract(q.y+.5*mod(r,2.))-.5, id=floor(q.y+.5*mod(r,2.)), e=.42+.58*sqrt(max(0.,1.-4.*y*y)); if(f>e){ r+=1.; f-=1.; y=fract(q.y+.5*mod(r,2.))-.5; id=floor(q.y+.5*mod(r,2.)); e=.42+.58*sqrt(max(0.,1.-4.*y*y)); } float t=clamp((f+.3)/1.3,0.,1.), rim=(e-f); float k=fract(sin(dot(vec2(r,id),vec2(12.98,78.23)))*43758.5); return vec4((.25+.75*t)*(1.-1.5*y*y)*smoothstep(-.02,.12,rim),smoothstep(.16,.0,rim),k,t); }
float carve(int id, vec3 p, vec2 t, float eng){
  float h=0.;
  if(id==1) h=texture(uN,p*1.3).g*.006+texture(uN,p*5.).r*.0016;
  else if(id==2){ vec4 q=texture(uN,p*.62+texture(uN,p*.9).r*.12); h=smoothstep(0.,.3,q.b)*.03+q.r*.03+texture(uN,p*3.).r*.012; }
  else if(id==3){ float b=p.y*7.+texture(uN,p*.5).r*2.6; h=texture(uN,p*1.1).b*.012+texture(uN,p*3.3).r*.012+abs(fract(b)-.5)*.02*vK.z/255.; }
  else if(id==4){ float a=t.y*6.2831; vec3 q=vec3(t.x*.35,cos(a)*.42,sin(a)*.42); h=(texture(uN,q).r*.05+abs(texture(uN,q*2.3).r-.5)*.06)*(.25+vK.z/255.); }
  else if(id==5) h=vK.z<.5?texture(uN,p*.8).r*.012+texture(uN,p*.5).b*.004:0.;
  else if(id==6){ vec3 f=vec3(uT*.06,-uT*.04,uT*.03); h=(texture(uN,p*.45+f).r+texture(uN,p*.9-f*1.4).r*.4)*(.03+.06*vK.z/255.); }
  else if(id==7){ float v=abs(t.y); h=smoothstep(.09,0.,v)*.008*(1.-t.x)+(.5+.5*cos((t.x*9.-v*4.)*6.2831))*.0022*(vK.z>50.?1.:.35)*(1.-v*.5); }
  else if(id==8){ float v=abs(t.y); h=(.5+.5*cos((t.x*26.-v*8.)*6.2831))*.0022+smoothstep(.1,0.,v)*.009; }
  else if(id==9) h=texture(uN,p*.4).r*.004;
  else if(id==17) h=scales(t).x*.016;
  else if(id==12) h=scales(t).x*.034;
  else if(id==14){ float a=t.y*6.2831; vec3 q=vec3(t.x*.5,cos(a)*1.7,sin(a)*1.7); h=texture(uN,q).r*.045+texture(uN,q*vec3(1.,2.5,2.5)).r*.02; }
  else if(id==15) h=texture(uN,p*.9).r*.05+texture(uN,p*1.7).g*-.05;
  else if(id==16) h=(.5+.5*sin(t.x*(20.+vK.z*.25)+texture(uN,p*1.2).r*3.))*.012*(vK.z/255.)+texture(uN,p*2.5).r*.006;
  return h-eng*.022;
}
float cut(vec2 t){ if(vK.y<.5||t.y<0.||t.y>1.) return 0.; return texture(uEng,vec2(t.x,(vK.y+.03+.94*t.y)/16.)).r; }
`;
const SURFACE = /* glsl */`
  int id=int(vK.x+.5); float ao=vC.a, eng=cut(vT), glow=vM.z, clear=vM.w; vec3 base=pow(vC.rgb,vec3(2.2)); vec3 V=normalize(vViewPosition);
  vec3 dx=dFdx(vP), dy=dFdy(vP); vec2 tx=dFdx(vT), ty=dFdy(vT); float h0=carve(id,vP,vT,eng);
  { vec2 dh=vec2(carve(id,vP+dx,vT+tx,cut(vT+tx)),carve(id,vP+dy,vT+ty,cut(vT+ty)))-h0; dh*=vS; vec3 sx=dFdx(-vViewPosition), sy=dFdy(-vViewPosition), R1=cross(sy,normal), R2=cross(normal,sx); float det=dot(sx,R1); vec3 g=sign(det)*(dh.x*R1+dh.y*R2); float lim=abs(det); g*=min(1.,lim*1.3/max(length(g),1e-9)); normal=normalize(lim*normal-g); }
  float nv=clamp(dot(normal,V),0.,1.), fr=pow(1.-nv,3.); metalnessFactor=vM.x; roughnessFactor=vM.y; vec3 em=vec3(0.); float cav=smoothstep(.95,.25,ao); vec4 n1=texture(uN,vP*1.1);
  if(id==1){ roughnessFactor+=(texture(uN,vP*4.).a-.5)*.14+cav*.3; base*=mix(1.,.28,cav*.9); base*=1.-eng*.82; roughnessFactor+=eng*.3; em+=pow(vC.rgb,vec3(2.2))*eng*glow*3.; }
  else if(id==2){ vec4 q=texture(uN,vP*.62+texture(uN,vP*.9).r*.12); float c=smoothstep(.17,.03,q.b)*smoothstep(.2,.55,q.r+glow*.35)+smoothstep(.07,.0,texture(uN,vP*1.45+.3).b)*.22; float pulse=.75+.35*sin(uT*1.3+q.r*9.); base*=.75+q.r*.7; c*=pulse; em+=heat(clamp(c*(.2+glow*.75),0.,1.))*c*glow*1.7+heat(.3)*cav*glow*.35; roughnessFactor-=.25*smoothstep(.5,.8,q.r); }
  else if(id==3){ float s=vK.z/255., b=vP.y*7.+n1.r*0.+texture(uN,vP*.5).r*2.6, i=floor(b), k=fract(sin(i*12.99)*43758.5); base*=mix(1.,.58+k*.85,s); base=mix(base,base*vec3(1.12,.86,.7),s*fract(k*7.)); base*=.78+n1.r*.45; base*=1.-.35*cav; float sp=smoothstep(.72,.9,texture(uN,vP*4.1).a); base=mix(base,base*1.8,sp*(1.-s)*.6); base*=1.-eng*.6; }
  else if(id==4){ float a=vT.y*6.2831; float g=texture(uN,vec3(vT.x*.35,cos(a)*.42,sin(a)*.42)).r; base*=.55+g*.95; base*=1.-.4*cav; }
  else if(id==5){ float f=vK.z<.5?smoothstep(.45,.85,n1.r+cav*.5)*.55+smoothstep(.06,.0,texture(uN,(vP-V*.12)*.7).b)*.35:0.; base=mix(base,vec3(.86,.95,1.),f); clear*=1.-f*.75; roughnessFactor+=f*.35; em+=base*glow; }
  else if(id==6){ float c=texture(uN,vP*.8-V*.1+vec3(uT*.05,uT*.03,0.)).b; float l=smoothstep(.22,.02,c)*(.25+.5*vK.z/255.); em+=mix(base,vec3(1.),.6)*l*(.35+glow); em+=base*glow*.6; }
  else if(id==7){ float v=abs(vT.y); base*=.86+.2*smoothstep(0.,.6,v); base=mix(base,base*1.35,smoothstep(.06,.0,v)*.4*(1.-vT.x)); base*=mix(vec3(1.),base*.6+.45,cav*.8); em+=base*(.1+.22*fr)+base*glow; }
  else if(id==8){ float v=abs(vT.y); base*=.82+.22*(.5+.5*cos((vT.x*26.-v*8.)*6.2831)); base=mix(base,base*1.5+.03,smoothstep(.09,.0,v)*.5); base*=1.-.45*cav; em+=base*.07; base=mix(base,base*.4+hue(nv*.9+vT.x*.3)*max(base.r,max(base.g,base.b))*.9,vK.z/255.*.45*(1.-nv*.5)); em+=base*glow; }
  else if(id==9){ float g=vK.z<.5?0.:sin(atan(vP.y,vP.x)*vK.z*.7+length(vP.xy)*30.)*.5+.5; base*=(.62+.5*nv)*(1.-.2*g); base*=1.-.5*cav; em+=base*glow; }
  else if(id==10){ base=mix(base,base*(.55+.75*hue(nv*1.1+n1.r*.35+.1)),.4+.35*vK.z/255.); em+=base*.1*(1.-nv)+base*glow; base*=1.-.35*cav; }
  else if(id==11){ vec3 q=vP-V*.18; float s=smoothstep(.83,.95,texture(uN,q*2.3).a)*(.6+.4*sin(uT*2.+q.x*30.)); float neb=texture(uN,q*.55+uT*.01).r; em+=mix(vec3(.16,.1,.5),vec3(.1,.4,.62),neb)*(smoothstep(.45,.8,neb)*.5+fr*1.15)*glow+vec3(.8,.88,1.)*s*glow*2.; em+=vec3(.62,.7,1.)*eng*(.8+glow*2.); base*=1.-.4*cav; }
  else if(id==12){ vec4 q=scales(vT); base*=.7+q.z*.4; base*=mix(.42,1.12,smoothstep(.1,.7,q.w)); base=mix(base,base*1.5+.02,q.y*.55); base=mix(base,base*.6+hue(nv+q.z*.3)*.35,vK.z/255.*.5); base*=1.-.4*cav; em+=base*glow; }
  else if(id==13){ float f=texture(uN,vP*.7+vec3(0.,-uT*.12,uT*.05)).r; float p=.82+.3*f+.08*sin(uT*2.+vK.z); em+=mix(base,vec3(1.),pow(nv,3.)*.16*glow)*p*glow*1.55; base*=.4; }
  else if(id==14){ float a=vT.y*6.2831; float g=texture(uN,vec3(vT.x*.5,cos(a)*1.7,sin(a)*1.7)).r; base*=.62+g*.75; base*=1.-.4*cav; em+=base*(.05+.35*fr)+base*glow; }
  else if(id==17){ vec4 q=scales(vT); base*=.88+q.z*.2; base*=mix(.68,1.08,smoothstep(.1,.75,q.w)); base=mix(base,base*1.25+.01,q.y*.5); base=mix(base,base*.45+hue(nv*.9+q.z*.15)*max(base.r,max(base.g,base.b))*.9,vK.z/255.*.45); base*=1.-.4*cav; em+=base*(.05+.2*fr)+base*glow; }
  else if(id==15){ base*=1.-.35*cav; em+=base*(.12+.2*fr)+base*glow; }
  else if(id==16){ base*=.75+.4*texture(uN,vP*vec3(2.,2.,2.)).r; base*=.86+.14*sin(vT.x*(20.+vK.z*.25)+n1.r*3.); base*=1.-.5*cav; }
  else { base*=1.-.4*cav; em+=base*glow*2.; }
  base*=mix(1.,.8,smoothstep(.5,1.,dot(base,vec3(.3333)))); vec3 tint=base; diffuseColor.rgb=base*(1.-clear*.86); roughnessFactor=clamp(roughnessFactor,.035,1.);
`;
const AFTER = /* glsl */`
  reflectedLight.indirectDiffuse*=ao; reflectedLight.directDiffuse*=mix(1.,ao,.6); { float so=clamp(pow(nv+ao,1.4)-1.+ao,0.,1.); reflectedLight.indirectSpecular*=mix(so,1.,.12); reflectedLight.directSpecular*=mix(so,1.,.4); }
  #ifdef USE_ENVMAP
  if(clear>.01){ vec3 rd=refract(-V,normal,.7); vec3 w=inverseTransformDirection(rd,viewMatrix); vec3 e1=textureCubeUV(envMap,envMapRotation*w,.08).rgb; if(id==5){ vec3 k=normalize(w.yzx*vec3(1.,-1.,1.)+w*.35+(texture(uN,vP*.6).rgb-.5)*1.4); e1=mix(e1,textureCubeUV(envMap,envMapRotation*k,.16).rgb,.45); e1=min(e1,vec3(1.9)); } float th=.45+.75*nv; vec3 tr=pow(max(tint,vec3(.002)),vec3(th)); em+=e1*tr*clear*(1.-fr)*.85*(.35+.65*ao)+tint*clear*.12; }
  #endif
  totalEmissiveRadiance+=em*uPower;
`;
let solid, veil, envTex;
export function materials(renderer) {
  if (!noise3) { noise3 = noiseTexture(); engrave = engraveTexture(); U.uN.value = noise3; U.uEng.value = engrave; }
  if (!envTex && renderer) { const rt = renderer.getRenderTarget(), tm = renderer.toneMapping, sh = renderer.shadowMap.autoUpdate; envTex = studioEnv(renderer); renderer.setRenderTarget(rt); renderer.toneMapping = tm; renderer.shadowMap.autoUpdate = sh; if (solid) { solid.envMap = envTex; solid.needsUpdate = true; } }
  if (!solid) {
    solid = new THREE.MeshStandardMaterial({ envMap: envTex || null, envMapIntensity: 1 }); solid.name = 'ring'; solid.customProgramCacheKey = () => 'ring-solid';
    solid.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VERT_HEAD).replace('#include <beginnormal_vertex>', 'vec3 objectNormal=spinV(normal);').replace('#include <begin_vertex>', 'vec3 transformed=spinV(flutter(position,normal)-aPiv)+aPiv; vP=position; vC=aC; vM=aM; vK=aK; vT=uv; vS=length(modelMatrix[0].xyz);');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FRAG).replace('void main() {', HEIGHT + '\nvoid main() {').replace('#include <normal_fragment_maps>', SURFACE).replace('#include <aomap_fragment>', AFTER);
    };
    veil = new THREE.ShaderMaterial({ name: 'ring-veil', uniforms: { ...U, ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog) }, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
      vertexShader: `${VERT_HEAD}\nvarying vec3 vN,vV;\n#include <common>\n#include <fog_pars_vertex>\nvoid main(){ vec3 q=spinV(flutter(position,normal)-aPiv)+aPiv; vP=position; vC=aC; vM=aM; vK=aK; vT=uv; vS=length(modelMatrix[0].xyz); vec4 mvPosition=modelViewMatrix*vec4(q,1.); if(int(aK.x+.5)==5){ mvPosition=modelViewMatrix*vec4(spinV(position-aPiv)+aPiv,1.); mvPosition.xy+=normal.xy*aK.w/64.*vS; mvPosition.z+=.05*vS; } vN=normalMatrix*spinV(normal); vV=-mvPosition.xyz; gl_Position=projectionMatrix*mvPosition;\n#include <fog_vertex>\n}`,
      fragmentShader: `${FRAG}\nvarying vec3 vN,vV;\n#include <common>\n#include <fog_pars_fragment>\nvoid main(){ int id=int(vK.x+.5); vec3 c=pow(vC.rgb,vec3(2.2)); float a=1.,g=vM.z*1.35,w=vM.w; vec3 N=normalize(vN),W=normalize(vV); float nv=abs(dot(N,W)); vec3 o=c;
        if(id==0){ float n=texture(uN,vec3(vP.xy*.9,vP.z)+vec3(0.,-uT*.5,vK.z*.1)).r; float e=vT.x+ (n-.5)*.9; a=smoothstep(1.04,.6,e)*smoothstep(.0,.4,nv+.1)*smoothstep(0.,.2,vT.x); float k=smoothstep(.95,.15,e)*nv; o=mix(c*vec3(1.1,.62,.5),mix(c,vec3(1.,.66,.2),.55),k)*(.75+n*.5); }
        else if(id==1){ float k=pow(nv,1.6); a=.25+.75*k; float f=.72+.4*step(.42,texture(uN,vec3(uT*.9,vK.z*.13,vT.x*.6)).r); o=mix(c,vec3(1.),k*.75)*f; }
        else if(id==2){ a=pow(1.-clamp(vT.x,0.,1.),1.5)*(1.-vT.y*vT.y)*(.8+.2*sin(uT*1.5+vK.z)); o=mix(c,vec3(1.),.35*(1.-vT.x)); }
        else if(id==3){ float v=texture(uN,vec3(vT*1.6,vK.z*.05)).b; float vein=smoothstep(.1,.02,v); float ed=smoothstep(.8,.98,abs(vT.y)); vec3 ir=hue(nv*1.3+vT.x*.5); o=mix(c,c*.5+ir*.6,.35)*(.26+1.*pow(1.-nv,2.))+vein*c*.7+pow(nv,24.)*.45; a=clamp(.62+vein*.5+ed*.5+.4*(1.-nv),0.,1.); g=.75+vM.z; }
        else if(id==4){ float n=texture(uN,vP*.55+vec3(uT*.03,uT*.05,vK.z*.1)).r*.7+texture(uN,vP*1.3-vec3(0.,uT*.07,0.)).r*.3; a=smoothstep(.3,.66,n+nv*.35-.12-max(0.,vT.x-.6)*.5)*smoothstep(0.,.45,nv); o=c*(.6+.8*n); g=.55+vM.z*1.6; }
        else if(id==5){ float d=length(vT); a=pow(max(0.,1.-d),2.4)+.35*exp(-d*d*26.); a*=.88+.12*sin(uT*2.3+vK.z); o=mix(c,vec3(1.),.5*exp(-d*9.)); }
        else { a=smoothstep(0.,.5,nv)*(1.-vT.x*.0); }
        a*=vC.a; vec3 col=o*g*a*uPower; gl_FragColor=vec4(col,clamp(a*w,0.,1.));
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #ifdef USE_FOG
          #ifdef FOG_EXP2
            float ff=1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth);
          #else
            float ff=smoothstep(fogNear,fogFar,vFogDepth);
          #endif
          gl_FragColor*=1.-ff;
        #endif
      }` });
  }
  return { solid, veil };
}
// ---------- the same substances in the smith's fire ----------
/** Own copies of both materials for the forge scene. u.uHeat 0..1 makes things glow from inside, u.uCrust 0..1 covers them with black scale that breaks off in flakes, u.uShine dims or raises everything see-through. */
const HOT = /* glsl */`
  { float q=texture(uN,vP*1.25).r, q2=texture(uN,vP*2.3+.4).b, m=q*.62+texture(uN,vP*.55+.2).r*.38, cr=smoothstep(.0,.05,uCrust*1.12-.08-m*.9), rim=smoothstep(.09,.0,abs(uCrust*1.12-.08-m*.9))*step(.01,uCrust);
    base=mix(base,vec3(.05,.042,.04)*(.5+q),cr); tint=base; metalnessFactor*=1.-cr; roughnessFactor=mix(roughnessFactor,.62+q*.3,max(cr,uHeat*.7)); clear*=1.-max(cr,uHeat); float h=clamp(uHeat*(.8+.4*q)-cr*(.12+.3*uHeat)*(1.-smoothstep(.12,.02,q2))+rim*.22*uHeat,0.,1.); vec3 bb=heat(h); em=em*(1.-max(cr,uHeat))+bb*h*h*(2.1+1.9*smoothstep(.7,1.,h))*(.55+.45*nv)*mix(.7,1.,ao); base*=1.-.7*uHeat; diffuseColor.rgb=base*(1.-clear*.86); }
`;
export function smithMaterials(renderer, env = 1) {
  materials(renderer); const u = { ...U, uT: { value: 0 }, uStill: { value: 1 }, uPower: { value: 1 }, uHeat: { value: 0 }, uCrust: { value: 0 } }, shine = { value: 1 }, m = new THREE.MeshStandardMaterial({ envMap: envTex || null, envMapIntensity: env }); m.name = 'ring-hot'; m.customProgramCacheKey = () => 'ring-hot';
  m.onBeforeCompile = (s) => { solid.onBeforeCompile(s); Object.assign(s.uniforms, u); s.fragmentShader = s.fragmentShader.replace('uniform float uT, uPower;', 'uniform float uT, uPower, uHeat, uCrust;').replace('reflectedLight.indirectDiffuse*=ao;', 'reflectedLight.indirectDiffuse*=ao;'); const k = s.fragmentShader.indexOf('roughnessFactor=clamp(roughnessFactor,.035,1.);'); s.fragmentShader = s.fragmentShader.slice(0, k) + HOT + s.fragmentShader.slice(k); };
  const v = veil.clone(); v.uniforms = { ...veil.uniforms, ...u, uPower: shine }; v.fog = false; v.name = 'ring-veil-hot'; return { solid: m, veil: v, u: { ...u, uShine: shine }, dispose() { m.dispose(); v.dispose(); } };
}
export function setRenderer(r) { materials(r); }
void tileNoise;
