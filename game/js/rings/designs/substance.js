// What rings are made of. One material draws every solid substance (metal, lava rock, stone, wood, crystal, water, petals, feathers, enamel, pearl, night sky ...),
// a second one draws everything see-through (flames, arcs, rays, smoke, wing glass, soft light). Each vertex says what it is made of, so a whole ring is one or two draw calls and nothing new has to be compiled.
import * as THREE from 'three';
import { rng, tileNoise } from '../../util.js';

export const P = { PLAIN: 0, METAL: 1, LAVA: 2, STONE: 3, WOOD: 4, CRYSTAL: 5, WATER: 6, PETAL: 7, FEATHER: 8, ENAMEL: 9, PEARL: 10, NIGHT: 11, SCALE: 12, LAMP: 13, FUR: 14, CLOUD: 15, HORN: 16, PLUME: 17,
  // aged and living matter: worn metal, rough rock, tree resin, old mother-of-pearl, cracked ice, a moon with phases, drifting stars, flowing flame/water/shadow (v 0/120/220), written paper, bark with light in its furrows (v 0 gold, 120 cyan, 220 green), moss and velvet, molten rock, crackled glaze
  FORGED: 18, ROCK: 19, RESIN: 20, SHELL: 21, FLOE: 22, MOON: 23, STARS: 24, FLOW: 25, PAGE: 26, BARK: 27, MOSS: 28, MAGMA: 29, GLAZE: 30 };
export const V = { FLAME: 0, ARC: 1, RAY: 2, GLASS: 3, SMOKE: 4, FLARE: 5, SOFT: 6, WIND: 7, STRIKE: 8 };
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
  // aged and living matter (patterns 18 and up)
  wornGold: D('#c9963f', 1, 0.38, P.FORGED, { v: 0 }), wornSilver: D('#c3c8d2', 1, 0.36, P.FORGED, { v: 220 }), wornIron: D('#5b5a66', 1, 0.5, P.FORGED, { v: 0 }), greenBronze: D('#a87a45', 1, 0.45, P.FORGED, { v: 120 }), roseMetal: D('#d99a86', 1, 0.36, P.FORGED, { v: 0 }),
  rock: D('#7d746c', 0, 0.9, P.ROCK, { v: 0 }), mossRock: D('#77766a', 0, 0.92, P.ROCK, { v: 230 }), resin: D('#ffa62e', 0, 0.3, P.RESIN, { g: 0.35, w: 0.35 }), nacreOld: D('#efe6e6', 0, 0.42, P.SHELL), floe: D('#7cc4ec', 0, 0.22, P.FLOE, { w: 0.6 }), moon: D('#f2ecd8', 0, 0.8, P.MOON, { g: 0.6 }), heaven: D('#1a1648', 0, 0.55, P.STARS, { g: 0.7 }),
  blaze: D('#ff7a1e', 0, 0.8, P.FLOW, { g: 0.6, v: 0 }), sea: D('#1c8a96', 0, 0.24, P.FLOW, { g: 0.08, w: 0.15, v: 120 }), gloom: D('#17122e', 0, 0.7, P.FLOW, { g: 0.6, v: 220 }), page: D('#f3ead8', 0, 0.85, P.PAGE, { v: 0 }), goldPage: D('#f3ead8', 0, 0.85, P.PAGE, { v: 255 }), rind: D('#6b4a34', 0, 0.92, P.BARK), moss: D('#5d8a35', 0, 0.95, P.MOSS), magma: D('#ff6a1a', 0, 0.7, P.MAGMA, { g: 0.9 }), glaze: D('#2f7a5a', 0, 0.3, P.GLAZE),
  // see-through: g glow strength, w how much it covers what is behind
  flame: { ...D('#ff8a2a', 0, 1, V.FLAME, { g: 0.9, w: 0.75, f: 90 }), veil: true }, arc: { ...D('#8fdcff', 0, 1, V.ARC, { g: 1, w: 0.5, f: 0 }), veil: true }, ray: { ...D('#ffe9a8', 0, 1, V.RAY, { g: 0.7, w: 0.1 }), veil: true }, wing: { ...D('#cfe9ff', 0, 1, V.GLASS, { g: 0.2, w: 0.45, f: 24 }), veil: true }, smoke: { ...D('#b7c7d8', 0, 1, V.SMOKE, { g: 0.2, w: 0.6, f: 40 }), veil: true }, flare: { ...D('#fff0b8', 0, 1, V.FLARE, { g: 0.8, w: 0 }), veil: true }, soft: { ...D('#ffffff', 0, 1, V.SOFT, { g: 0.6, w: 0.2 }), veil: true }, wind: { ...D('#e8f4ff', 0, 1, V.WIND, { g: 0.55, w: 0.35, v: 20 }), veil: true }, aurora: { ...D('#5dffb8', 0, 1, V.WIND, { g: 0.8, w: 0.1, v: 200 }), veil: true }, strike: { ...D('#ffd98a', 0, 1, V.STRIKE, { g: 1, w: 0.4, v: 0 }), veil: true },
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
  const t = new THREE.Data3DTexture(d, n, n, n); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = t.wrapR = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t; // the small copies let every pattern fade to its mean value when it gets finer than a pixel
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
// the length of the axis says which motion: 1 turns, 2 hovers, 3 sways, 4 drips, 5 is a lid, 6 beats, 7 runs along a part of a circle and starts again; what is over the whole number is how far
vec3 turnV(vec3 v, vec3 k, float a){ float c=cos(a),s=sin(a); return v*c+cross(k,v)*s+k*dot(k,v)*(1.-c); }
vec3 spinV(vec3 v){ float l=length(aSpin.xyz); if(l<.1) return v; float m=floor(l+.002); vec3 k=aSpin.xyz/l; if(m<1.5) return turnV(v,k,uT*uStill*aSpin.w); if(m>2.5&&m<3.5) return turnV(v,k,(l-m)*uStill*sin(uT*aSpin.w+aPiv.x*3.1+aPiv.y*5.3)); if(m>6.5) return turnV(v,k,(l-m)*6.28318*mix(.5,fract(uT*aSpin.w),step(.5,uStill))); return v; }
vec3 moveV(vec3 v){ float l=length(aSpin.xyz); if(l<.1) return v; float m=floor(l+.002), a=max(0.,l-m), p=uT*aSpin.w+aPiv.x*3.1+aPiv.y*5.3; vec3 k=aSpin.xyz/l; if(m<1.5||(m>2.5&&m<3.5)||m>6.5) return spinV(v); if(m<2.5) return v+k*a*uStill*sin(p); if(m<4.5){ float f=mix(.3,fract(p),uStill); return v*min(1.,f*6.)*min(1.,(1.-f)*5.)+k*a*2.*f*f; } if(m<5.5) return v-k*dot(k,v)*a*uStill*pow(.5-.5*cos(uT*aSpin.w),12.); return v*(1.+a*uStill*pow(.5+.5*sin(uT*aSpin.w),4.)); }
vec3 flutter(vec3 p, vec3 n){ if(aK.w<1.) return p; float a=aK.w/255.*.16*uStill*min(uv.x*uv.x,1.); return p+n*a*sin(uT*(2.2+aK.w*.02)+aK.z*.37+uv.x*3.+p.x*2.)+vec3(a*.5*sin(uT*3.1+aK.z+uv.x*4.),0.,0.); }
`;
const FRAG = /* glsl */`
uniform highp sampler3D uN; uniform sampler2D uEng; uniform float uT, uPower;
varying vec3 vP; varying vec4 vC, vM; varying vec2 vT; flat varying vec4 vK; varying float vS;
vec3 heat(float x){ return vec3(1.,.09,.004)*smoothstep(0.,.4,x)*1.1+vec3(.55,.3,.01)*smoothstep(.3,.8,x)*1.3+vec3(.2,.35,.08)*smoothstep(.75,1.,x); }
float gP=0.; vec2 gT=vec2(0.);
float fine(float cycles){ return 1.-smoothstep(.18,.5,cycles); }
vec3 hue(float t){ return .5+.5*cos(6.2831*(t+vec3(0.,.33,.67))); }
`;
// height field of each pattern: how the surface is carved, in ring units
const HEIGHT = /* glsl */`
// overlapping scales, tips toward +x: x height, y how close to the rim, z random per scale, w along the scale
vec4 scales(vec2 q){ float r=floor(q.x), f=q.x-r, y=fract(q.y+.5*mod(r,2.))-.5, id=floor(q.y+.5*mod(r,2.)), e=.42+.58*sqrt(max(0.,1.-4.*y*y)); if(f>e){ r+=1.; f-=1.; y=fract(q.y+.5*mod(r,2.))-.5; id=floor(q.y+.5*mod(r,2.)); e=.42+.58*sqrt(max(0.,1.-4.*y*y)); } float t=clamp((f+.3)/1.3,0.,1.), rim=(e-f); float k=fract(sin(dot(vec2(r,id),vec2(12.98,78.23)))*43758.5); return mix(vec4(.44,.2,.5,.55),vec4((.25+.75*t)*(1.-1.5*y*y)*smoothstep(-.02,.12,rim),smoothstep(.16,.0,rim),k,t),fine(max(gT.x,gT.y)*.8)); }
float carve(int id, vec3 p, vec2 t, float eng){
  float h=0.;
  if(id==1) h=texture(uN,p*1.3).g*.006+texture(uN,p*5.).r*.0016;
  else if(id==2){ vec4 q=texture(uN,p*.62+texture(uN,p*.9).r*.12); h=smoothstep(0.,.3,q.b)*.03+q.r*.03+texture(uN,p*3.).r*.012; }
  else if(id==3){ float b=p.y*7.+texture(uN,p*.5).r*2.6; h=texture(uN,p*1.1).b*.012+texture(uN,p*3.3).r*.012+mix(.25,abs(fract(b)-.5),fine(gP*7.))*.02*vK.z/255.; }
  else if(id==4){ float a=t.y*6.2831; vec3 q=vec3(t.x*.35,cos(a)*.42,sin(a)*.42); h=(texture(uN,q).r*.05+abs(texture(uN,q*2.3).r-.5)*.06)*(.25+vK.z/255.); }
  else if(id==5) h=vK.z<.5?texture(uN,p*.8).r*.012+texture(uN,p*.5).b*.004:0.;
  else if(id==6){ vec3 f=vec3(uT*.06,-uT*.04,uT*.03); h=(texture(uN,p*.45+f).r+texture(uN,p*.9-f*1.4).r*.4)*(.03+.06*vK.z/255.); }
  else if(id==7){ float v=abs(t.y); h=smoothstep(.09,0.,v)*.008*(1.-t.x)+(.5+.5*cos((t.x*9.-v*4.)*6.2831)*fine(gT.x*9.+gT.y*4.))*.0022*(vK.z>50.?1.:.35)*(1.-v*.5); }
  else if(id==8){ float v=abs(t.y); h=(.5+.5*cos((t.x*26.-v*8.)*6.2831)*fine(gT.x*26.+gT.y*8.))*.0022+smoothstep(.1,0.,v)*.009; }
  else if(id==9) h=texture(uN,p*.4).r*.004;
  else if(id==17) h=scales(t).x*.016;
  else if(id==12) h=scales(t).x*.034;
  else if(id==14){ float a=t.y*6.2831; vec3 q=vec3(t.x*.5,cos(a)*1.7,sin(a)*1.7); h=texture(uN,q).r*.045+texture(uN,q*vec3(1.,2.5,2.5)).r*.02; }
  else if(id==15) h=texture(uN,p*.9).r*.05+texture(uN,p*1.7).g*-.05;
  else if(id==16) h=(.5+.5*sin(t.x*(20.+vK.z*.25)+texture(uN,p*1.2).r*3.)*fine(gT.x*(3.2+vK.z*.04)))*.012*(vK.z/255.)+texture(uN,p*2.5).r*.006;
  else if(id==18) h=texture(uN,p*1.5).r*.03+texture(uN,p*4.6).r*.005+texture(uN,p*vec3(1.,9.,9.)).a*.0012;
  else if(id==19){ h=texture(uN,p*.9).r*.05+abs(texture(uN,p*2.1).r-.5)*.05+texture(uN,p*5.).a*.012-smoothstep(.3,.05,texture(uN,p*1.7).g)*.022; }
  else if(id==20) h=texture(uN,p*.8).r*.014+texture(uN,p*3.).r*.003;
  else if(id==21) h=sin((texture(uN,p*.7).r*5.+length(p.xy)*3.)*6.2831)*fine(gP*9.)*.0022+texture(uN,p*3.).r*.004;
  else if(id==22) h=texture(uN,p*1.2).r*.022+smoothstep(.1,.0,texture(uN,p*1.1).b)*-.012+texture(uN,p*5.).a*.003;
  else if(id==23) h=smoothstep(.05,.5,texture(uN,p*2.1).g)*.02+smoothstep(.12,.0,abs(texture(uN,p*2.1).g-.42))*.006+texture(uN,p*6.).r*.006;
  else if(id==25){ float a=t.y*6.2831; h=(.5+.5*sin((t.y*7.+texture(uN,vec3(t.x*.6,cos(a)*.3,sin(a)*.3)).r*2.4)*6.2831)*fine(gT.y*7.+gT.x*3.))*.007; }
  else if(id==26) h=texture(uN,p*5.).r*.0035+texture(uN,p*1.3).r*.006;
  else if(id==27){ float a=t.y*6.2831; vec3 q=vec3(t.x*.45,cos(a)*.8,sin(a)*.8); h=smoothstep(.0,.13,abs(texture(uN,q*1.25).r-.5))*.04+texture(uN,q*vec3(1.,3.,3.)).r*.016; }
  else if(id==28) h=texture(uN,p*4.).r*.04+texture(uN,p*9.).a*.018;
  else if(id==30) h=texture(uN,p*1.1).r*.012;
  return h-eng*.022;
}
float cut(vec2 t){ if(vK.y<.5||t.y<0.||t.y>1.) return 0.; return texture(uEng,vec2(t.x,(vK.y+.03+.94*t.y)/16.)).r; }
`;
const SURFACE = /* glsl */`
  int id=int(vK.x+.5); float ao=vC.a, eng=cut(vT), glow=vM.z, clear=vM.w; vec3 base=pow(vC.rgb,vec3(2.2)); vec3 V=normalize(vViewPosition);
  vec3 dx=dFdx(vP), dy=dFdy(vP); vec2 tx=dFdx(vT), ty=dFdy(vT); gP=max(length(dx),length(dy)); gT=abs(tx)+abs(ty); float h0=carve(id,vP,vT,eng); float cv=clamp(length(fwidth(normal))/max(length(fwidth(vP)),1e-5)*.03,0.,1.);
  { vec2 dh=vec2(carve(id,vP+dx,vT+tx,cut(vT+tx)),carve(id,vP+dy,vT+ty,cut(vT+ty)))-h0; dh*=vS; vec3 sx=dFdx(-vViewPosition), sy=dFdy(-vViewPosition), R1=cross(sy,normal), R2=cross(normal,sx); float det=dot(sx,R1); vec3 g=sign(det)*(dh.x*R1+dh.y*R2); float lim=abs(det); g*=min(1.,lim*1.3/max(length(g),1e-9)); normal=normalize(lim*normal-g); }
  float nv=clamp(dot(normal,V),0.,1.), fr=pow(1.-nv,3.); metalnessFactor=vM.x; roughnessFactor=vM.y; vec3 nx=dFdx(normal), ny=dFdy(normal); float spread=min(.22,.4*(dot(nx,nx)+dot(ny,ny))); /* what a pixel cannot show as relief makes it duller instead of glittering */ vec3 em=vec3(0.); float cav=smoothstep(.95,.25,ao); vec4 n1=texture(uN,vP*1.1);
  if(id==1){ roughnessFactor+=(texture(uN,vP*4.).a-.5)*.14+cav*.3; base*=mix(1.,.28,cav*.9); base*=1.-eng*.82; roughnessFactor+=eng*.3; em+=pow(vC.rgb,vec3(2.2))*eng*glow*3.; }
  else if(id==2){ vec4 q=texture(uN,vP*.62+texture(uN,vP*.9).r*.12); float c=smoothstep(.17,.03,q.b)*smoothstep(.2,.55,q.r+glow*.35)+smoothstep(.07,.0,texture(uN,vP*1.45+.3).b)*.22; float pulse=.75+.35*sin(uT*1.3+q.r*9.); base*=.75+q.r*.7; c*=pulse; em+=heat(clamp(c*(.2+glow*.75),0.,1.))*c*glow*1.7+heat(.3)*cav*glow*.35; roughnessFactor-=.25*smoothstep(.5,.8,q.r); }
  else if(id==3){ float s=vK.z/255.*fine(gP*7.), b=vP.y*7.+n1.r*0.+texture(uN,vP*.5).r*2.6, i=floor(b), k=fract(sin(i*12.99)*43758.5); base*=mix(1.,.58+k*.85,s); base=mix(base,base*vec3(1.12,.86,.7),s*fract(k*7.)); base*=.78+n1.r*.45; base*=1.-.35*cav; float sp=smoothstep(.72,.9,texture(uN,vP*4.1).a); base=mix(base,base*1.8,sp*(1.-s)*.6); base*=1.-eng*.6; }
  else if(id==4){ float a=vT.y*6.2831; float g=texture(uN,vec3(vT.x*.35,cos(a)*.42,sin(a)*.42)).r; base*=.55+g*.95; base*=1.-.4*cav; }
  else if(id==5){ float f=vK.z<.5?smoothstep(.45,.85,n1.r+cav*.5)*.55+smoothstep(.06,.0,texture(uN,(vP-V*.12)*.7).b)*.35:0.; base=mix(base,vec3(.86,.95,1.),f); clear*=1.-f*.75; roughnessFactor+=f*.35; em+=base*glow; }
  else if(id==6){ float c=texture(uN,vP*.8-V*.1+vec3(uT*.05,uT*.03,0.)).b; float l=smoothstep(.22,.02,c)*(.25+.5*vK.z/255.); em+=mix(base,vec3(1.),.6)*l*(.35+glow); em+=base*glow*.6; }
  else if(id==7){ float v=abs(vT.y); base*=.86+.2*smoothstep(0.,.6,v); base=mix(base,base*1.35,smoothstep(.06,.0,v)*.4*(1.-vT.x)); base*=mix(vec3(1.),base*.6+.45,cav*.8); em+=base*(.1+.22*fr)+base*glow; }
  else if(id==8){ float v=abs(vT.y); base*=.82+.22*(.5+.5*cos((vT.x*26.-v*8.)*6.2831)*fine(gT.x*26.+gT.y*8.)); base=mix(base,base*1.5+.03,smoothstep(.09,.0,v)*.5); base*=1.-.45*cav; em+=base*.07; base=mix(base,base*.4+hue(nv*.9+vT.x*.3)*max(base.r,max(base.g,base.b))*.9,vK.z/255.*.45*(1.-nv*.5)); em+=base*glow; }
  else if(id==9){ float g=vK.z<.5?0.:sin(atan(vP.y,vP.x)*vK.z*.7+length(vP.xy)*30.)*fine(gP*(vK.z*.11/max(length(vP.xy),.3)+4.8))*.5+.5; base*=(.62+.5*nv)*(1.-.2*g); base*=1.-.5*cav; em+=base*glow; }
  else if(id==10){ base=mix(base,base*(.55+.75*hue(nv*1.1+n1.r*.35+.1)),.4+.35*vK.z/255.); em+=base*.1*(1.-nv)+base*glow; base*=1.-.35*cav; }
  else if(id==11){ vec3 q=vP-V*.18; float s=smoothstep(.83,.95,texture(uN,q*2.3).a)*(.6+.4*sin(uT*2.+q.x*30.)); float neb=texture(uN,q*.55+uT*.01).r; em+=mix(vec3(.16,.1,.5),vec3(.1,.4,.62),neb)*(smoothstep(.45,.8,neb)*.5+fr*1.15)*glow+vec3(.8,.88,1.)*s*glow*2.; em+=vec3(.62,.7,1.)*eng*(.8+glow*2.); base*=1.-.4*cav; }
  else if(id==12){ vec4 q=scales(vT); base*=.7+q.z*.4; base*=mix(.42,1.12,smoothstep(.1,.7,q.w)); base=mix(base,base*1.5+.02,q.y*.55); base=mix(base,base*.6+hue(nv+q.z*.3)*.35,vK.z/255.*.5); base*=1.-.4*cav; em+=base*glow; }
  else if(id==13){ float f=texture(uN,vP*.7+vec3(0.,-uT*.12,uT*.05)).r; float p=.82+.3*f+.08*sin(uT*2.+vK.z); em+=mix(base,vec3(1.),pow(nv,3.)*.16*glow)*p*glow*1.55; base*=.4; }
  else if(id==14){ float a=vT.y*6.2831; float g=texture(uN,vec3(vT.x*.5,cos(a)*1.7,sin(a)*1.7)).r; base*=.62+g*.75; base*=1.-.4*cav; em+=base*(.05+.35*fr)+base*glow; }
  else if(id==17){ vec4 q=scales(vT); base*=.88+q.z*.2; base*=mix(.68,1.08,smoothstep(.1,.75,q.w)); base=mix(base,base*1.25+.01,q.y*.5); base=mix(base,base*.45+hue(nv*.9+q.z*.15)*max(base.r,max(base.g,base.b))*.9,vK.z/255.*.45); base*=1.-.4*cav; em+=base*(.05+.2*fr)+base*glow; }
  else if(id==15){ base*=1.-.35*cav; em+=base*(.12+.2*fr)+base*glow; }
  else if(id==16){ base*=.75+.4*texture(uN,vP*vec3(2.,2.,2.)).r; base*=.86+.14*sin(vT.x*(20.+vK.z*.25)+n1.r*3.)*fine(gT.x*(3.2+vK.z*.04)); base*=1.-.5*cav; }
  else if(id>=18){ float wear=smoothstep(.22,.85,cv)*smoothstep(.45,.9,ao), s1=n1.r, v=vK.z/255.;
    if(id==18){ float pat=smoothstep(.40,.64,texture(uN,vP*.8+.3).r+cav*.4-wear*.35); vec3 pc=v<.33?base*.2:(v<.66?vec3(.10,.30,.25):base*vec3(.30,.28,.50)); vec3 bright=base*1.35; base*=.66+.55*texture(uN,vP*1.5).r; base=mix(base,pc,pat*.7); base=mix(base,bright,wear*.75); base*=mix(1.,.3,cav); base*=1.-eng*.8; metalnessFactor=1.-pat*.55; roughnessFactor=vM.y+pat*.3+(texture(uN,vP*4.).a-.5)*.22-wear*.12; em+=base*glow; }
    else if(id==19){ float gr=texture(uN,vP*6.).a; vec3 lift=base*1.5+.015; base*=.5+s1*.55+texture(uN,vP*2.7).r*.4; base=mix(base,lift*1.3,smoothstep(.72,.9,gr)*.3); base=mix(base,lift,wear*.7); float li=smoothstep(.52,.62,texture(uN,vP*1.2+.2).r+(texture(uN,vP*4.).r-.5)*.45-cav*.2)*v; base=mix(base,vec3(.17,.23,.045)*(.6+gr*.8),li*.85); base*=1.-.6*cav; em+=base*glow; }
    else if(id==20){ float sw=texture(uN,vP*.75).r, th=pow(nv,1.3), bu=smoothstep(.15,.09,texture(uN,(vP-V*.07)*1.5).g), dk=smoothstep(.3,.36,texture(uN,(vP-V*.05)*2.3+.4).a)-1.; vec3 hot=base; em+=mix(hot*vec3(1.,.55,.3),hot*1.5+.02,smoothstep(.3,.7,sw)*th)*(.1+th*.9)*(.12+glow); em+=hot*bu*.5*(.4+glow); base*=mix(.28,.85,th); base*=1.+dk*.35; roughnessFactor=mix(vM.y,.68,smoothstep(.5,.74,texture(uN,vP*2.).r))+cav*.2; base*=1.-.4*cav; }
    else if(id==21){ float k=texture(uN,vP*.7).r*5.+length(vP.xy)*3., l=mix(.5,abs(fract(k)-.5)*2.,fine(gP*9.)), wo=smoothstep(.56,.75,texture(uN,vP*1.7).r); base=mix(base,base*(.45+.85*hue(k*.17+nv*.95)),.42+v*.2); base*=.8+.26*smoothstep(0.,.35,l); base=mix(base,base*.55+vec3(.18,.16,.14),wo*.45); roughnessFactor=vM.y+.12*(1.-l)+wo*.3; em+=base*(.05+glow); base*=1.-.5*cav; }
    else if(id==22){ float c1=smoothstep(.11,.0,texture(uN,(vP-V*.09)*.9+texture(uN,vP*1.4).r*.14).b), c2=smoothstep(.07,.0,texture(uN,(vP-V*.2)*1.9).b), fo=clamp(wear*.8+smoothstep(.55,.78,texture(uN,vP*1.4).r)*.55+cav*.25,0.,1.); base=mix(base,vec3(.74,.9,1.),clamp(c1*.5+c2*.22+fo*.62,0.,.92)); clear*=1.-clamp(fo*.75+c1*.3,0.,1.); roughnessFactor+=fo*.5; em+=base*(glow+.05+.12*(1.-nv)); }
    else if(id==23){ float ph=uT*.22+v*6.2831, la=vT.x*3.14159, lo=vT.y*6.2831; vec3 ln=vec3(sin(la)*sin(lo),-cos(la),sin(la)*cos(lo)); float li=dot(ln,normalize(vec3(sin(ph),.14,cos(ph))))+(texture(uN,vP*2.4).r-.5)*.16, lit=smoothstep(-.05,.16,li); base*=1.-.34*smoothstep(.46,.6,texture(uN,ln*.3+.27).r); base*=.72+.5*texture(uN,vP*3.5).r; em+=base*lit*(.2+glow*1.25)+vec3(.02,.03,.075)*(1.-lit)*(.4+fr); base*=mix(.07,1.,lit); }
    else if(id==24){ float a=uT*.03, ca=cos(a), sa=sin(a), st=0.; vec3 q=vec3(ca*vP.x-sa*vP.y,sa*vP.x+ca*vP.y,vP.z)-V*.05; for(int k=0;k<2;k++){ vec3 g=q*(k==0?7.5:15.)+float(k)*3.7, c=floor(g), f=g-c, h=fract(sin(vec3(dot(c,vec3(127.1,311.7,74.7)),dot(c,vec3(269.5,183.3,246.1)),dot(c,vec3(113.5,271.9,124.6))))*43758.5453); float r=(k==0?.17:.15)*(.4+h.y*.75), d=length(f-.28-.44*h.yzx); st+=step(k==0?.5:.38,h.x)*(smoothstep(r,r*.3,d)+.16*smoothstep(r*2.4,0.,d))*(k==0?1.:.5)*fine(gP*(k==0?14.:26.))*(.65+.35*sin(uT*(1.+h.z*2.)+h.x*40.)); }
      float nb=texture(uN,q*.6+uT*.006).r; vec3 rimc=mix(base*3.,vec3(.13,.12,.62),.5); em+=rimc*(smoothstep(.44,.75,nb)*.34+fr*.8)*glow+vec3(.86,.9,1.)*st*glow*1.7+vec3(.62,.7,1.)*eng*(.7+glow); base*=.7+.6*nb; base*=1.-.4*cav; }
    else if(id==25){ float a=vT.y*6.2831, f=texture(uN,vec3(vT.x*1.1-uT*(v<.33?.3:.07),cos(a)*.34,sin(a)*.34)+vP*.12).r;
      if(v<.33){ float st=smoothstep(.42,.66,f); em+=mix(base*vec3(1.,.42,.12),base*vec3(1.25,1.05,.8),st)*(.32+st*.8)*(.4+.6*nv)*glow*1.9; base*=.55+.6*f; }
      else if(v<.66){ float w=fract(vT.y*7.+(texture(uN,vec3(vT.x*.55-uT*.05,cos(a)*.22,sin(a)*.22)).r-.5)*4.2), ln=mix(.26,smoothstep(.2,.06,abs(w-.5)),fine(gT.y*7.+gT.x*3.)); base*=.62+.75*f; base=mix(base,vec3(.6,.93,.9),ln*.46); em+=base*(glow+ln*.12); roughnessFactor+=ln*.35; clear*=1.-ln; }
      else { vec3 rc=mix(vec3(.17,.08,.62),base*5.,.45); em+=rc*(pow(1.-nv,2.)*1.15+smoothstep(.55,.78,f)*.3)*glow; base*=.4+.6*f; } base*=1.-.45*cav; }
    else if(id==26){ base*=.84+.26*texture(uN,vP*5.).r; base=mix(base,base*vec3(.82,.68,.46),smoothstep(.52,.72,texture(uN,vP*.9).r)*.5+wear*.25); if(vT.y>=0.){ float r=floor(vT.y), x=vT.x+r*7.3, y=vT.y-r-.5, wv=(texture(uN,vec3(x*.21,r*.37,.1)).r-.5)*.95+sin(x*8.+r)*.08, wd=smoothstep(.36,.44,texture(uN,vec3(x*.075,r*.21,.6)).r), ink=mix(.22,smoothstep(.17,.06,abs(y-wv)),fine(gT.y*1.6))*wd; if(v<.5) base=mix(base,vec3(.025,.02,.085),ink*.82); else { base=mix(base,vec3(.6,.33,.05),ink*.6); em+=vec3(1.,.55,.12)*ink*(.25+glow); } } em+=base*(.06+glow*.6); base*=1.-.45*cav; }
    else if(id==27){ float a=vT.y*6.2831; vec3 q=vec3(vT.x*.45,cos(a)*.8,sin(a)*.8); float pl=smoothstep(.015,.12,abs(texture(uN,q*1.25).r-.5)), g=texture(uN,q*vec3(1.,3.,3.)).r; vec3 up=base*1.55+.015; base*=mix(.26,1.,pl)*(.5+.85*g); base=mix(base,up,wear*.45); base=mix(base,vec3(.12,.17,.04),smoothstep(.6,.74,n1.r)*.4*pl); vec3 gc=v<.33?vec3(1.,.5,.07):(v<.66?vec3(.12,.7,1.):vec3(.45,1.,.12)); em+=gc*(1.-smoothstep(.0,.055,abs(texture(uN,q*1.25).r-.5)))*glow*(1.2+.5*sin(uT*1.4+vT.x*5.)); base*=1.-.5*cav; }
    else if(id==28){ base*=.42+.8*texture(uN,vP*4.6).r+.3*texture(uN,vP*10.).a; em+=base*pow(1.-nv,1.5)*.55+base*glow; base*=1.-.55*cav; }
    else if(id==29){ float f=texture(uN,vP*.8+vec3(uT*.02,-uT*.05,uT*.03)).r, k=texture(uN,vP*.7+f*.12).b; em+=mix(heat(clamp(.35+f*.75,0.,1.)),base*1.6,.35)*(.75+.5*f)*glow*1.7*(1.-.55*smoothstep(.3,.6,k)); base*=.2; }
    else { float ck=smoothstep(.055,.0,texture(uN,vP*2.4).b), wo=smoothstep(.56,.72,texture(uN,vP*1.6).r); base*=.62+.6*s1; base=mix(base,base*1.5+.02,wear*.6); base*=1.-ck*.4; base*=1.-.55*cav; roughnessFactor=mix(vM.y,.7,wo*.6)+ck*.2; em+=base*glow; } }
  else { base*=1.-.4*cav; em+=base*glow*2.; }
  base*=mix(1.,.8,smoothstep(.5,1.,dot(base,vec3(.3333)))); vec3 tint=base; diffuseColor.rgb=base*(1.-clear*.86); roughnessFactor=clamp(roughnessFactor,.035,1.); roughnessFactor=sqrt(min(1.,roughnessFactor*roughnessFactor+spread));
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
      Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VERT_HEAD).replace('#include <beginnormal_vertex>', 'vec3 objectNormal=spinV(normal);').replace('#include <begin_vertex>', 'vec3 transformed=moveV(flutter(position,normal)-aPiv)+aPiv; vP=position; vC=aC; vM=aM; vK=aK; vT=uv; vS=length(modelMatrix[0].xyz);');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FRAG).replace('void main() {', HEIGHT + '\nvoid main() {').replace('#include <normal_fragment_maps>', SURFACE).replace('#include <aomap_fragment>', AFTER);
    };
    veil = new THREE.ShaderMaterial({ name: 'ring-veil', uniforms: { ...U, ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog) }, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
      vertexShader: `${VERT_HEAD}\nvarying vec3 vN,vV;\n#include <common>\n#include <fog_pars_vertex>\nvoid main(){ vec3 q=moveV(flutter(position,normal)-aPiv)+aPiv; vP=position; vC=aC; vM=aM; vK=aK; vT=uv; vS=length(modelMatrix[0].xyz); vec4 mvPosition=modelViewMatrix*vec4(q,1.); if(int(aK.x+.5)==5){ mvPosition=modelViewMatrix*vec4(moveV(position-aPiv)+aPiv,1.); mvPosition.xy+=normal.xy*aK.w/64.*vS; mvPosition.z+=.05*vS; } vN=normalMatrix*spinV(normal); vV=-mvPosition.xyz; gl_Position=projectionMatrix*mvPosition;\n#include <fog_vertex>\n}`,
      fragmentShader: `${FRAG}\nvarying vec3 vN,vV;\n#include <common>\n#include <fog_pars_fragment>\nvoid main(){ int id=int(vK.x+.5); vec3 c=pow(vC.rgb,vec3(2.2)); float a=1.,g=vM.z*1.35,w=vM.w; vec3 N=normalize(vN),W=normalize(vV); float nv=abs(dot(N,W)); vec3 o=c;
        if(id==0){ float n=texture(uN,vec3(vP.xy*.9,vP.z)+vec3(0.,-uT*.5,vK.z*.1)).r; float e=vT.x+ (n-.5)*.9; a=smoothstep(1.04,.6,e)*smoothstep(.0,.4,nv+.1)*smoothstep(0.,.2,vT.x); float k=smoothstep(.95,.15,e)*nv; o=mix(c*vec3(1.1,.62,.5),mix(c,vec3(1.,.66,.2),.55),k)*(.75+n*.5); }
        else if(id==1){ float k=pow(nv,1.6); a=.25+.75*k; float f=.72+.4*step(.42,texture(uN,vec3(uT*.9,vK.z*.13,vT.x*.6)).r); o=mix(c,vec3(1.),k*.75)*f; }
        else if(id==2){ a=pow(1.-clamp(vT.x,0.,1.),1.5)*(1.-vT.y*vT.y)*(.8+.2*sin(uT*1.5+vK.z)); o=mix(c,vec3(1.),.35*(1.-vT.x)); }
        else if(id==3){ float v=texture(uN,vec3(vT*1.6,vK.z*.05)).b; float vein=smoothstep(.1,.02,v); float ed=smoothstep(.8,.98,abs(vT.y)); vec3 ir=hue(nv*1.3+vT.x*.5); o=mix(c,c*.5+ir*.6,.35)*(.26+1.*pow(1.-nv,2.))+vein*c*.7+pow(nv,24.)*.45; a=clamp(.62+vein*.5+ed*.5+.4*(1.-nv),0.,1.); g=.75+vM.z; }
        else if(id==4){ float n=texture(uN,vP*.55+vec3(uT*.03,uT*.05,vK.z*.1)).r*.7+texture(uN,vP*1.3-vec3(0.,uT*.07,0.)).r*.3; a=smoothstep(.3,.66,n+nv*.35-.12-max(0.,vT.x-.6)*.5)*smoothstep(0.,.45,nv); o=c*(.6+.8*n); g=.55+vM.z*1.6; }
        else if(id==5){ float d=length(vT); a=pow(max(0.,1.-d),2.4)+.35*exp(-d*d*26.); a*=.88+.12*sin(uT*2.3+vK.z); o=mix(c,vec3(1.),.5*exp(-d*9.)); }
        else if(id==7){ float y=vT.y, ends=smoothstep(0.,.2,vT.x)*smoothstep(1.,.62,vT.x); if(vK.z<128.){ float s=texture(uN,vec3(vT.x*.7-uT*.1,y*.9,vK.z*.031)).r, f=texture(uN,vec3(vT.x*1.5-uT*.16,y*2.6,vK.z*.017)).r; a=ends*pow(max(0.,1.-y*y),.6)*(.22+1.15*smoothstep(.34,.66,s*.55+f*.45)); o=mix(c,vec3(1.),.4*smoothstep(.5,.72,f)); } else { float s=texture(uN,vec3(vT.x*2.4+uT*.02,.3,vK.z*.03+uT*.015)).r, h=(y+1.)*.5; a=ends*smoothstep(0.,.07,h)*pow(max(0.,1.-h),1.2)*(.3+1.3*smoothstep(.35,.68,s)); o=mix(c,vec3(1.),.25*smoothstep(.5,.75,s)*(1.-h)); } }
        else if(id==8){ float t=uT*.19+vK.z/255., q=fract(t), wk=max(exp(-q*26.),.85*step(.075,q)*exp(-(q-.075)*20.)); wk=mix(.55,.3+1.5*wk,step(.001,uT)); float k=pow(nv,1.4); a=(.2+.8*k); o=mix(c,vec3(1.),clamp(k*(.35+wk*.5),0.,1.))*wk; }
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
// The wreath of the second cut (risen.js) lies folded against the ring at uOpen 0 and opens from the foot upwards until 1. The crest and the three seals stay as they are.
const WREATH = `uniform float uOpen;
vec3 wreath(vec3 p){ if(uOpen>.999) return p; float r=length(p.xy), d=max(0.,r-1.17), a=atan(p.x,-p.y), w=smoothstep(2.4,2.05,abs(a))*smoothstep(.08,.04,p.z)*step(.001,d); if(w<=0.) return p;
 float k=clamp(uOpen*1.7-abs(a)*.32,0.,1.); k=k*k*(3.-2.*k)+.12*sin(k*3.14159)*k; float q=(1.-k)*w, b=a-sign(a)*d*.95*q, s=1.17+d*(1.-.72*q); if(r<1.17) s=r; return vec3(sin(b)*s,-cos(b)*s,p.z-.05*d*q); }
`;
export function smithMaterials(renderer, env = 1) {
  materials(renderer); const u = { ...U, uT: { value: 0 }, uStill: { value: 1 }, uPower: { value: 1 }, uHeat: { value: 0 }, uCrust: { value: 0 }, uOpen: { value: 1 } }, shine = { value: 1 }, m = new THREE.MeshStandardMaterial({ envMap: envTex || null, envMapIntensity: env }); m.name = 'ring-hot'; m.customProgramCacheKey = () => 'ring-hot';
  m.onBeforeCompile = (s) => { solid.onBeforeCompile(s); Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + WREATH).replace('vP=position;', 'transformed=wreath(transformed); vP=position;'); s.fragmentShader = s.fragmentShader.replace('uniform float uT, uPower;', 'uniform float uT, uPower, uHeat, uCrust;').replace('reflectedLight.indirectDiffuse*=ao;', 'reflectedLight.indirectDiffuse*=ao;'); const k = s.fragmentShader.indexOf('roughnessFactor=clamp(roughnessFactor,.035,1.);'); s.fragmentShader = s.fragmentShader.slice(0, k) + HOT + s.fragmentShader.slice(k); };
  const v = veil.clone(); v.uniforms = { ...veil.uniforms, ...u, uPower: shine }; v.fog = false; v.name = 'ring-veil-hot'; return { solid: m, veil: v, u: { ...u, uShine: shine }, dispose() { m.dispose(); v.dispose(); } };
}
export function setRenderer(r) { materials(r); }
void tileNoise;
