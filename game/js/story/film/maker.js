// The man who made the rings, and the few things that are his: his hands, his mug, his child's wooden horse, his coat.
// He is never shown with his face. The same pieces come back in the ending (the same mug, the same window), so they live here.
// greatOne() is the somebody very old he asked: only an edge of ivory, a breath and one eye. To put a real body in later, change that one function and keep open() and breathe().
import * as THREE from 'three';
import { Sculpt, cap, ell } from '../../sculpt.js';
import { Person } from './actors.js';
import { Mason } from './build.js';
import { Motes, Flare } from './motes.js';
import { CLOCK, NOISE } from './stone.js';
import { rng } from '../../util.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z), PI = Math.PI;
export const LOOK = { build: 'medium', skin: '#c8946c', height: 1.8, hair: { style: 'tousled', color: '#584232' }, top: { type: 'coat', color: '#6e4a2e', trim: '#8d6a44', under: '#c9b18c' }, legs: { type: 'trousers', color: '#463a30' }, boots: { color: '#4a3220' } };
export const maker = (S, o = {}) => Person.load(S, LOOK, { cloak: { color: '#66432a', len: 0.78, open: 0.75, wide: 0.9 }, life: 1, ...o });

// ---------------------------------------------------------------- hands
const HANDS = new Map();
/** One hand with its wrist and a sleeve that ends too early. Fingers point +z, the back of the hand +y, the thumb +x (a right hand). curl: index..little 0..1, thumb 0..1 (towards the fingers). Metres, a big hand. */
function handGeo(curl, thumb) {
  const s = new Sculpt(); s.bone('h', null, [0, 0, 0]);
  s.add(0, ell('h', [0.002, 0, 0.0], [0.05, 0.022, 0.058]), ell('h', [0.028, -0.008, -0.012], [0.028, 0.022, 0.042]), cap('h', [0, 0, -0.17], [0, 0, -0.04], 0.039, 0.033));
  const X = [0.033, 0.011, -0.012, -0.033], L = [[0.044, 0.031, 0.026], [0.05, 0.034, 0.028], [0.046, 0.032, 0.027], [0.034, 0.024, 0.022]], R = [0.0135, 0.014, 0.0132, 0.0115];
  X.forEach((x, i) => { let p = [x, 0.004, 0.045], a = 0; L[i].forEach((len, j) => { a += (curl[i] ?? curl[0]) * [0.75, 1.15, 0.9][j]; const side = i === 3 && j === 2 ? 0.011 : 0; /* the little finger is a bit crooked */ const q = [p[0] + x * 0.12 * (1 - j * 0.3) + side, p[1] - Math.sin(a) * len, p[2] + Math.cos(a) * len]; s.add(0, cap('h', p, q, R[i] * (1 - j * 0.11), R[i] * (0.89 - j * 0.11))); if (!j) s.add(0, ell('h', [p[0], p[1] + 0.004, p[2]], [0.014, 0.012, 0.016])); p = q; }); });
  { const a = thumb, p0 = [0.034, -0.008, -0.02], p1 = [0.066 - a * 0.012, -0.016 - a * 0.016, 0.022], p2 = [0.074 - a * 0.034, -0.02 - a * 0.026, 0.056], p3 = [0.074 - a * 0.054, -0.022 - a * 0.03, 0.082]; s.add(0, cap('h', p0, p1, 0.022, 0.017), cap('h', p1, p2, 0.016, 0.0135), cap('h', p2, p3, 0.0135, 0.011)); }
  s.add(1, cap('h', [0, 0.001, -0.42], [0, 0.001, -0.14], 0.066, 0.049), cap('h', [0, 0.001, -0.147], [0, 0.001, -0.128], 0.056, 0.055));
  s.res = { 0: 100, 1: 46 }; const { geo } = s.build(0.011); geo.deleteAttribute('skinIndex'); geo.deleteAttribute('skinWeight');
  const sl = geo.attributes.aSlot, pos = geo.attributes.position, col = new Float32Array(sl.count * 3), skin = new THREE.Color('#b9805c'), warm = new THREE.Color('#a8604a'), coat = new THREE.Color('#4f3120'), c = new THREE.Color(), r = rng(4);
  for (let i = 0; i < sl.count; i++) { const z = pos.getZ(i); if (sl.getX(i) > 0.5) c.copy(coat).multiplyScalar(z > -0.15 && z < -0.12 ? 1.35 : 0.9 + 0.2 * r()); else c.copy(skin).lerp(warm, Math.max(0, Math.min(1, (z - 0.07) * 9)) * 0.7).multiplyScalar(0.96 + 0.08 * r()); col.set([c.r, c.g, c.b], i * 3); }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); geo.deleteAttribute('aSlot'); return geo;
}
/** A hand on the stage. o: curl [4] or number, thumb, left (mirrored), at, turn, k. Returns the group. */
export function hand(S, o = {}) {
  const curl = [].concat(o.curl ?? 0.25), thumb = o.thumb ?? 0.2, key = curl.join() + '|' + thumb + (o.left ? 'L' : '');
  let g = HANDS.get(key); if (!g) { g = handGeo(curl, thumb); if (o.left) { g.scale(-1, 1, 1); const I = g.index.array; for (let i = 0; i < I.length; i += 3) { const t = I[i + 1]; I[i + 1] = I[i + 2]; I[i + 2] = t; } } HANDS.set(key, g); }
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.72, metalness: 0 }), q = new THREE.Mesh(g, m), root = new THREE.Group(); q.castShadow = q.receiveShadow = true; root.add(q); if (o.at) root.position.set(...o.at); if (o.turn) root.rotation.set(...o.turn); root.scale.setScalar(o.k || 1); (o.in || S.scene).add(root); S.junk.push(m); return root;
}

// ---------------------------------------------------------------- his things
const paint = (S, geo, color, o = {}) => { const m = S.mesh(geo, new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? 0.7, side: o.side ?? THREE.FrontSide, emissive: o.emissive || '#000000' }), o); return m; };
/** The mug: brown clay, one pale stripe, a thick handle. The same one everywhere. */
export function mug(S, o = {}) {
  const g = new THREE.Group(), P = (a) => a.map(([x, y]) => new THREE.Vector2(x, y)); (o.in || S.scene).add(g);
  paint(S, new THREE.LatheGeometry(P([[0, 0], [0.036, 0], [0.043, 0.008], [0.044, 0.05], [0.041, 0.088], [0.043, 0.096], [0.0385, 0.097], [0.036, 0.09], [0.038, 0.03], [0, 0.022]]), 32), '#7d4330', { in: g, rough: 0.45, side: THREE.DoubleSide });
  paint(S, new THREE.CylinderGeometry(0.0445, 0.045, 0.014, 32, 1, true), '#e3cfa4', { in: g, at: [0, 0.058, 0], rough: 0.5 });
  paint(S, new THREE.TorusGeometry(0.027, 0.0085, 10, 24, PI * 1.25), '#7d4330', { in: g, at: [0.046, 0.05, 0], turn: [0, 0, -PI * 0.62], rough: 0.45 });
  paint(S, new THREE.CircleGeometry(0.0375, 28), '#3a1f12', { in: g, at: [0, 0.078, 0], turn: [-PI / 2, 0, 0], rough: 0.2 });
  if (o.at) g.position.set(...o.at); g.rotation.y = o.yaw || 0; g.scale.setScalar(o.k || 1); return g;
}
/** A small wooden horse on wheels, with its string. */
export function toy(S, o = {}) {
  const g = new THREE.Group(); (o.in || S.scene).add(g); const wood = '#c28c4e', dark = '#8a5a30', B = (x, y, z, r, sx, sy, sz, c = wood) => { const q = new THREE.SphereGeometry(r, 18, 12); q.scale(sx, sy, sz); paint(S, q, c, { in: g, at: [x, y, z], rough: 0.55 }); };
  B(0, 0.055, 0, 0.03, 1.55, 0.95, 0.8); B(0.035, 0.088, 0, 0.018, 0.85, 1.6, 0.75); B(0.052, 0.112, 0, 0.019, 1.4, 0.95, 0.8); B(0.045, 0.133, 0.008, 0.006, 0.8, 1.9, 0.7, dark); B(0.045, 0.133, -0.008, 0.006, 0.8, 1.9, 0.7, dark); B(0.066, 0.116, 0.013, 0.0035, 1, 1, 1, '#2a1a10'); B(-0.048, 0.062, 0, 0.012, 0.8, 1.9, 0.8, dark); B(0.026, 0.1, 0, 0.011, 0.7, 1.8, 0.5, dark);
  paint(S, new THREE.BoxGeometry(0.12, 0.012, 0.05), dark, { in: g, at: [0, 0.028, 0] });
  for (const x of [-0.042, 0.042]) for (const z of [-0.034, 0.034]) { paint(S, new THREE.CylinderGeometry(0.02, 0.02, 0.012, 20), wood, { in: g, at: [x, 0.02, z], turn: [PI / 2, 0, 0] }); B(x, 0.02, z + Math.sign(z) * 0.008, 0.005, 1, 1, 0.6, dark); }
  paint(S, new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0.06, 0.03, 0), V(0.1, 0.004, 0.01), V(0.14, 0.004, -0.03), V(0.2, 0.004, 0)]), 30, 0.0022, 6), '#a33a2c', { in: g });
  if (o.at) g.position.set(...o.at); g.rotation.y = o.yaw || 0; g.scale.setScalar(o.k || 1); return g;
}
/** His brown coat on a hook, the sleeves short. */
export function coat(S, o = {}) {
  const g = new THREE.Group(); (o.in || S.scene).add(g); const c = '#5c3b26';
  const body = new THREE.CylinderGeometry(0.075, 0.2, 0.62, 28, 8, true), p = body.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(x, z), f = 1 + 0.13 * Math.sin(a * 7) * (0.5 - y / 0.62); p.setXYZ(i, x * f, y, z * f * 0.42); } body.computeVertexNormals(); paint(S, body, c, { in: g, at: [0, -0.36, 0], side: THREE.DoubleSide, rough: 0.9 });
  for (const sg of [-1, 1]) paint(S, new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0.05 * sg, -0.07, 0.01), V(0.15 * sg, -0.17, 0.03), V(0.19 * sg, -0.42, 0.04)]), 16, 0.043, 10), c, { in: g, rough: 0.9 });
  paint(S, new THREE.TorusGeometry(0.075, 0.022, 10, 24), '#6e4a30', { in: g, at: [0, -0.055, 0], turn: [PI / 2 - 0.3, 0, 0], rough: 0.9 }); paint(S, new THREE.SphereGeometry(0.022, 10, 8), '#2c2018', { in: g, at: [0, 0.0, -0.02] });
  if (o.at) g.position.set(...o.at); g.scale.setScalar(o.k || 1); return g;
}

// ---------------------------------------------------------------- somebody very old
/** A ridged tube that gets thin at both ends. */
function ivory(pts, r, ridges = 26, seg = 140, around = 20) {
  const C = new THREE.CatmullRomCurve3(pts.map((p) => V(...p))), F = C.computeFrenetFrames(seg, false), P = [], uv = [], ix = [], q = V(), len = C.getLength();
  for (let i = 0; i <= seg; i++) { const u = i / seg; C.getPointAt(u, q); const taper = Math.pow(Math.sin(PI * (0.04 + u * 0.92)), 0.6), g = 1 + 0.085 * Math.pow(Math.abs(Math.sin(u * ridges * PI + Math.sin(u * 17) * 1.4)), 0.35) - 0.06; for (let j = 0; j <= around; j++) { const a = (j / around) * PI * 2, c = Math.cos(a), s = Math.sin(a), R = r * taper * g; P.push(q.x + (F.normals[i].x * c + F.binormals[i].x * s) * R, q.y + (F.normals[i].y * c + F.binormals[i].y * s) * R, q.z + (F.normals[i].z * c + F.binormals[i].z * s) * R * 0.7); uv.push(u * len, a * r); if (i < seg && j < around) { const k = i * (around + 1) + j, b = k + around + 1; ix.push(k, b, k + 1, k + 1, b, b + 1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
/** One eye in the dark: lids that part, an iris like a slow fire, two points of light. */
function eye(S, at, w) {
  const u = { open: { value: 0 }, k: { value: 1 }, look: { value: new THREE.Vector2() }, uFT: CLOCK }, m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, toneMapped: false, vertexShader: 'varying vec2 v; void main(){ v=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: `${NOISE} uniform float open,k,uFT; uniform vec2 look; varying vec2 v;
    void main(){ vec2 p=v*vec2(1.25,.82); float x=p.x/1.05; if(abs(x)>1.18) discard; float tilt=p.y-.09*x; float top=.62*pow(max(0.,1.-x*x),.8)*open, bot=-.4*pow(max(0.,1.-x*x),.9)*open; float inside=smoothstep(-.012,.012,top-tilt)*smoothstep(-.012,.012,tilt-bot)*step(abs(x),1.);
      vec2 q=vec2(p.x,tilt)-look-vec2(0.,.06); float r=length(q)/.47; float a=atan(q.y,q.x); float fib=fN(vec3(a*9.,r*3.-uFT*.12,1.))*.6+fN(vec3(a*23.,r*7.,4.))*.4;
      vec3 iris=mix(vec3(1.,.86,.45),vec3(1.,.5,.12),smoothstep(.2,.65,r)); iris=mix(iris,vec3(.06,.45,.5),smoothstep(.62,.95,r)); iris*=.45+1.15*fib; iris+=vec3(1.,.8,.4)*exp(-pow((r-.34)*9.,2.))*.7; float pup=smoothstep(.245,.215,length(q*vec2(1.45,.92))/.47); iris=mix(iris,vec3(.004,.004,.01),pup);
      vec3 ball=mix(vec3(.03,.045,.08),iris*1.9,smoothstep(1.03,.97,r)); ball*=1.-.75*smoothstep(.16,0.,top-tilt); ball+=vec3(1.,.97,.9)*(smoothstep(.075,.05,length(q-vec2(-.13,.16)))*2.6+smoothstep(.038,.022,length(q-vec2(.12,-.1)))*1.4)*step(.25,open);
      float lid=exp(-pow((tilt-top)/.035,2.))+exp(-pow((tilt-bot)/.028,2.))*.55; lid*=smoothstep(1.16,.7,abs(x)); float crease=exp(-pow((tilt-top-.14-.05*(1.-x*x))/.05,2.))*smoothstep(1.15,.6,abs(x))*.35;
      vec3 col=ball*inside*k+vec3(.95,.78,.52)*(lid*.55+crease*.3)*(.35+.65*open)*k; float al=max(inside,clamp(lid*.8+crease,0.,1.)); if(al<.01) discard; gl_FragColor=vec4(col,al); }` }), q = S.mesh(new THREE.PlaneGeometry(w, w * 0.78), m, { at, cast: false, order: 2 }); q.receiveShadow = false; return { mesh: q, u };
}
/** Returns { at, open(0..1), breathe(t), look(x, y) }. at = where the eye is. */
export function greatOne(S, o = {}) {
  const [x, y, z] = o.at || [1.4, 5.4, -10], k = o.k || 1, at = V(x, y, z), W = (a) => a.map(([p, q, r]) => [x + p * k, y + q * k, z + r * k]);
  const mat = new THREE.MeshStandardMaterial({ color: '#cdbb95', roughness: 0.55 }), dark = new THREE.MeshStandardMaterial({ color: '#0d101c', roughness: 0.9 });
  S.mesh(ivory(W([[-9, -6, 1], [-6.4, 0.2, 0.6], [-3.6, 3, 0.2], [0.4, 3.5, -0.2], [4.6, 2.6, -0.4], [8.6, 4.2, -1.5], [12, 8, -3]]), 0.78 * k, 34), mat);
  S.mesh(ivory(W([[-5.6, -5, 1.2], [-2.6, -3.1, 1.3], [1, -2.9, 0.9], [4.4, -4, 0.4]]), 0.34 * k, 14), mat);
  S.mesh(ivory(W([[-7.5, 2.6, -2], [-5.4, 6, -2.4], [-1.4, 7.6, -3], [3, 7.2, -3.5]]), 0.3 * k, 18), mat);
  S.mesh(new THREE.SphereGeometry(6.4 * k, 48, 32).scale(1.3, 0.86, 0.5), dark, { at: [x + 0.6 * k, y - 0.6 * k, z - 4.6 * k], cast: false });
  const E = eye(S, [x, y, z - 0.3], 4.6 * k), halo = new Flare(S, { size: 8 * k, color: '#ffc870', k: 0 }); halo.pos.set(x, y, z - 0.6);
  const air = new Motes(S, { n: 240, box: [3.4, 2, 6], at: [x - 0.6 * k, y - 3.6 * k, z + 3], size: 0.11, color: '#cfe4ff', drift: [-0.1, -0.12, 0.9], sway: 0.4, glow: 0.55, k: 0 });
  return { at, open: (a) => { E.u.open.value = a; halo.k(0.22 * a); }, look: (a, b) => E.u.look.value.set(a, b), breathe: (t) => { const b = Math.max(0, Math.sin((t - 0.6) * 1.35)); air.k.value = 0.15 + 0.85 * b * b; air.drift.value.z = 0.9; return b; }, dispose() {} };
}
export { paint, Mason };
