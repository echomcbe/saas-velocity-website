// Everything solid in the world, built from code: lighthouses, ships, the whale, the village, gulls, lightning.
import * as THREE from '../vendor/three.module.js';
import { solid, join, at, U, AIR, airUniforms } from './gfx.js';
import { rng, LAMPS, pathX } from './route.js';

const { PI, sin, cos, pow, abs, max, min, floor } = Math;
const cyl = (a, b, h, s = 10, open = false) => new THREE.CylinderGeometry(a, b, h, s, 1, open);
const box = (x, y, z) => new THREE.BoxGeometry(x, y, z);

// A skin stretched over a grid: fn(u, v) gives [x, y, z, colour]
function loft(nu, nv, fn) {
  const p = [], c = [], ix = [], C = new THREE.Color();
  for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) { const q = fn(i / nu, j / nv); p.push(q[0], q[1], q[2]); C.set(q[3] || '#fff'); c.push(C.r, C.g, C.b); }
  for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const a = i * (nv + 1) + j, b = a + nv + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals();
  return g;
}
const lathe = (pts, n = 28) => new THREE.LatheGeometry(pts.map(q => new THREE.Vector2(q[0], q[1])), n);

function rock(r, seed, tall = 1, detail = 4) {
  const g = new THREE.IcosahedronGeometry(1, detail), a = g.attributes.position, R = rng(seed), o = [];
  for (let i = 0; i < 26; i++) { const t = R() * 2 * PI, y = R() * 2 - 1, k = Math.sqrt(1 - y * y); o.push([cos(t) * k, y, sin(t) * k, 0.62 + R() * 0.3]); }
  for (let i = 0; i < a.count; i++) {
    let x = a.getX(i), y = a.getY(i), z = a.getZ(i), d = 1;
    for (const q of o) { const k = x * q[0] + y * q[1] + z * q[2]; if (k > q[3]) d = min(d, q[3] / k); }      // chisel flat faces
    d *= 1 + 0.05 * sin(x * 9 + seed) * sin(y * 11) * sin(z * 8);
    a.setXYZ(i, x * d * r, y * d * r * tall, z * d * r);
  }
  g.computeVertexNormals(); return g;
}

const glassMat = () => new THREE.MeshBasicMaterial({ color: new THREE.Color(0.10, 0.14, 0.18), transparent: true, opacity: 0.85 });

export function lighthouse(l, i, sea) {
  const g = new THREE.Group(), T = l.tall, band = [['#e9e4da', '#b3352f'], ['#efe9dd', '#c23b32'], ['#e8e6df', '#2c4a6e'], ['#ece7da', '#27706b'], ['#d9dbe0', '#33363f'], ['#f2ead8', '#d0762c']][i];
  const top = 3.0, foot = 5.0, base = 6;
  const tower = loft(48, 28, (u, v) => { const a = v * 2 * PI, r = foot + (top - foot) * pow(u, 0.8) + 0.7 * pow(1 - u, 8); return [cos(a) * r, base + u * T, sin(a) * r, band[floor(u * 6.999) % 2]]; });
  const parts = [[tower], [rock(15.5, 40 + i, 0.62), '#4b5260', at(0, -1, 0)], [rock(8, 60 + i, 0.8, 3), '#454b58', at(11, -2, 7)], [rock(7, 80 + i, 0.9, 3), '#525a69', at(-10, -2, -9)]];
  const y = base + T;
  parts.push([cyl(4.6, 3.4, 1.0, 24), '#3a4150', at(0, y + 0.2, 0)], [cyl(4.7, 4.7, 0.3, 24), '#252a35', at(0, y + 0.8, 0)]);
  for (let k = 0; k < 14; k++) { const a = (k / 14) * 2 * PI; parts.push([cyl(0.06, 0.06, 1.4, 5), '#20242e', at(cos(a) * 4.45, y + 1.6, sin(a) * 4.45)]); }
  for (const h of [1.55, 2.3]) parts.push([new THREE.TorusGeometry(4.45, 0.06, 5, 30), '#20242e', at(0, y + h, 0, PI / 2)]);
  for (let k = 0; k < 8; k++) { const a = (k / 8) * 2 * PI; parts.push([box(0.16, 4.2, 0.16), '#1d212b', at(cos(a) * 2.5, y + 3, sin(a) * 2.5, 0, -a)]); }
  parts.push([lathe([[3.1, 0], [3.0, 0.5], [2.2, 1.7], [1.0, 2.5], [0.25, 2.9], [0.25, 3.8], [0.001, 4.4]], 24), i === 2 ? '#24425f' : '#8e2b27', at(0, y + 5, 0)]);
  parts.push([cyl(2.9, 2.6, 0.5, 20), '#262b36', at(0, y + 1.1, 0)]);
  // Keeper's house
  const hx = 9.5, hz = -2;
  parts.push([box(6, 4.2, 5), '#d8d0c2', at(hx, 7.2, hz)], [new THREE.CylinderGeometry(0.01, 4.3, 2.8, 4, 1), '#5b2e2b', at(hx, 10.6, hz, 0, PI / 4, 0, 1.05, 1, 0.88)], [box(0.9, 2.8, 0.9), '#7a5648', at(hx + 1.7, 11.2, hz)]);
  parts.push([box(1.2, 2.2, 0.3), '#4a3326', at(hx, 6.3, hz + 2.55)]);
  const body = new THREE.Mesh(join(parts), solid({ snow: 0.95, frost: 0.18 })); body.castShadow = body.receiveShadow = true; g.add(body);
  const win = []; for (let k = 0; k < 4; k++) { const a = 1.2 + k * 1.5, u = 0.16 + k * 0.2, r = foot + (top - foot) * pow(u, 0.8) + 0.02; win.push([box(0.9, 1.5, 0.24), '#fff', at(cos(a) * r, base + u * T, sin(a) * r, 0, PI / 2 - a)]); }
  for (const s of [-1.8, 1.8]) win.push([box(1.0, 1.1, 0.1), '#fff', at(hx + s, 7.4, hz + 2.55)]);
  const winMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.02, 0.03, 0.05) }); g.add(new THREE.Mesh(join(win), winMat));
  const gm = glassMat(), glass = new THREE.Mesh(cyl(2.35, 2.35, 3.6, 16, true), gm); glass.position.y = y + 3.1; g.add(glass);
  const beam = new THREE.Mesh(beamGeo(), beamMat()); beam.position.y = y + 3.1; beam.visible = false; g.add(beam);
  g.position.set(l.x, sea.height(l.x, l.z) * 0.4 - 1.2, l.z);
  const o = { ...l, g, glass, beam, winMat, gm, on: 0, lit: !!l.lit, fire: new THREE.Vector3(l.x, g.position.y + y + 3.1, l.z) };
  o.update = (dt, t) => {
    o.on += ((o.lit ? 1 : 0) - o.on) * min(1, dt * 1.6); const k = o.on;
    gm.color.setRGB(0.10 + 26 * k, 0.14 + 15 * k, 0.18 + 6.5 * k); winMat.color.setRGB(0.02 + 3.4 * k, 0.03 + 1.7 * k, 0.05 + 0.5 * k);
    beam.visible = k > 0.02; beam.rotation.y = t * 0.42 + i * 1.3; beam.material.uniforms.k.value = k;
  };
  return o;
}
function beamGeo() { const L = 420, a = cyl(1.4, 21, L, 24, true); a.rotateX(-PI / 2); a.translate(0, 0, L / 2); const b = a.clone(); b.rotateY(PI); return join([[a], [b]]); }
function beamMat() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { k: { value: 0 } },
    vertexShader: 'varying float d; varying vec3 n, e; void main() { d = length(position); vec4 m = modelViewMatrix * vec4(position, 1.0); n = normalMatrix * normal; e = -m.xyz; gl_Position = projectionMatrix * m; }',
    fragmentShader: 'varying float d; varying vec3 n, e; uniform float k; void main() { float f = pow(abs(dot(normalize(n), normalize(e))), 2.4); float a = f * exp(-d * 0.0085) * smoothstep(420.0, 220.0, d); gl_FragColor = vec4(vec3(1.0, 0.72, 0.38) * a * 0.75 * k, 1.0); }' });
}

// A wooden hull. L long, B half-wide, D deep.
function hull(L, B, D, paint, trim, wood = '#6b4a34') {
  const half = u => B * pow(max(0, sin(PI * min(1, 0.06 + u * 0.97))), 0.55) * (u > 0.72 ? 1 - pow((u - 0.72) / 0.28, 2) * 0.93 : 1), sheer = u => D * (0.10 + 0.34 * pow(abs(u - 0.42) * 1.7, 2.2));
  const side = loft(40, 18, (u, v) => { const a = (v - 0.5) * 2, k = 1 - pow(abs(a), 1.0), h = half(u), y = sheer(u) - (D + sheer(u)) * pow(k, 0.72); const w = h * pow(1 - pow(k, 2.6), 0.6); return [Math.sign(a) * w, y, (u - 0.5) * L + (u > 0.8 ? (y / D) * L * 0.05 : 0), abs(a) > 0.86 ? trim : abs(a) > 0.40 ? paint : '#5a2f2a']; });
  const deck = loft(30, 6, (u, v) => { const h = half(u) * 0.97; return [(v - 0.5) * 2 * h, sheer(u) - D * 0.10, (u - 0.5) * L, floor(v * 6) % 2 ? wood : '#77543c']; });
  const flip = deck.index.array; for (let i = 0; i < flip.length; i += 3) { const t = flip[i]; flip[i] = flip[i + 1]; flip[i + 1] = t; } deck.computeVertexNormals();
  return { side, deck, sheer };
}
function sail(w, h, belly, tear, seed) { const R = rng(seed), rip = R() * 9; return loft(12, 12, (u, v) => { const x = (u - 0.5) * w * (1 - 0.14 * (1 - v)), b = sin(u * PI) * sin(min(1, v * 0.9 + 0.1) * PI * 0.85); const hem = v < 0.12 ? sin(u * 19 + rip) * tear : 0; return [x, v * h + hem, -b * belly, (floor(u * 5) % 2 ? '#e6dcc6' : '#dccfb4')]; }); }

export function tallShip(seed, size = 1) {
  const R = rng(seed), L = 46 * size, B = 5.4 * size, D = 6.4 * size, paint = ['#27455f', '#6d2f2c', '#2c5a50', '#3b3a44', '#8a6a35'][floor(R() * 5)];
  const h = hull(L, B, D, paint, '#d8c9a4'), parts = [[h.side], [h.deck]], masts = size > 0.7 ? [-0.26, 0.05, 0.31] : [-0.05, 0.25];
  parts.push([box(B * 1.5, D * 0.5, L * 0.13), '#7d5a3e', at(0, D * 0.42, -L * 0.40)], [box(B * 1.6, D * 0.08, L * 0.15), '#d8c9a4', at(0, D * 0.68, -L * 0.40)]);
  parts.push([cyl(0.16 * size, 0.34 * size, L * 0.26, 7), '#6b4a34', at(0, D * 0.66, L * 0.58, PI / 2 - 0.35)]);
  masts.forEach((m, i) => {
    const H = L * (0.66 - abs(m - 0.05) * 0.38), z = m * L; parts.push([cyl(0.16 * size, 0.42 * size, H, 8), '#5f4230', at(0, H / 2, z)]);
    for (let k = 0; k < 3; k++) { const y = H * (0.34 + k * 0.215), w = B * (3.3 - k * 0.75); parts.push([cyl(0.13 * size, 0.13 * size, w, 6), '#4d3527', at(0, y + H * 0.19, z + 0.3, 0, 0, PI / 2)]); if (R() < 0.8) parts.push([sail(w * 0.94, H * 0.185, w * 0.20, size * (0.2 + R() * 0.7), seed + k + i * 5), undefined, at(0, y, z + 0.35, 0, PI, 0)]); }
    for (const s of [-1, 1]) for (const q of [-0.05, 0.02]) { const dx = s * B * 0.92, len = Math.hypot(dx, H * 0.86); parts.push([cyl(0.045, 0.045, len, 4), '#2b2320', at(dx / 2, H * 0.43 + D * 0.08, z + q * L, 0, 0, Math.atan2(dx, H * 0.86))]); }
  });
  const m = new THREE.Mesh(join(parts), solid({ side: THREE.DoubleSide, snow: 0.85, frost: 0.42 })); m.castShadow = m.receiveShadow = true; m.userData.sink = D * 0.42; return m;
}

export function smallBoat(paint = '#c4312b', name = false) {
  const h = hull(9.5, 1.75, 2.0, paint, '#f1e7cf'), p = [[h.side], [h.deck]];
  p.push([box(2.0, 1.9, 2.3), '#f1e7cf', at(0, 1.35, -1.3)], [box(2.35, 0.2, 2.8), paint, at(0, 2.4, -1.3)], [cyl(0.06, 0.1, 5.4, 6), '#5f4230', at(0, 3, 0.6)], [cyl(0.05, 0.05, 2.6, 5), '#5f4230', at(0, 4.4, 0.6, 0, 0, PI / 2)]);
  p.push([new THREE.TorusGeometry(0.42, 0.12, 8, 18), '#f1e7cf', at(1.05, 1.5, -1.3, 0, PI / 2)]);
  const m = new THREE.Mesh(join(p), solid({ side: THREE.DoubleSide, snow: name ? 0.4 : 0.9, frost: 0.2 })); m.castShadow = m.receiveShadow = true; m.userData.sink = 0.75; return m;
}

// A grown-up in a blue coat, waving.
export function figure(coat = '#2f5f9e', hair = '#5a3420') {
  const p = [[lathe([[0.001, 0], [0.42, 0], [0.36, 0.5], [0.25, 1.05], [0.1, 1.2]], 14), coat], [new THREE.SphereGeometry(0.19, 14, 10), '#e0ac8a', at(0, 1.38, 0)], [new THREE.SphereGeometry(0.21, 12, 8), hair, at(0, 1.43, -0.05)], [cyl(0.07, 0.08, 0.62, 7), coat, at(-0.32, 0.86, 0, 0, 0, -0.35)]];
  const g = new THREE.Group(), m = solid({ snow: 0.1, frost: 0 }); g.add(new THREE.Mesh(join(p), m));
  const arm = new THREE.Group(); arm.position.set(0.24, 1.05, 0); arm.add(new THREE.Mesh(join([[cyl(0.07, 0.08, 0.62, 7), coat, at(0, 0.31, 0)], [new THREE.SphereGeometry(0.08, 8, 6), '#e0ac8a', at(0, 0.66, 0)]]), m)); g.add(arm); g.userData.arm = arm; return g;
}

export function whale() {
  const g = new THREE.Group(), L = 58, rad = u => 6.6 * pow(max(0, sin(PI * pow(u, 0.62) * 0.985 + 0.02)), 0.72) * (u > 0.6 ? 1 - 0.42 * pow((u - 0.6) / 0.4, 1.3) : 1) + 0.3;
  const skin = loft(90, 44, (u, v) => { const a = v * 2 * PI, r = rad(u), under = max(0, -cos(a)); const gro = u < 0.52 && under > 0.25 ? 0.17 * sin(a * 34) * smooth(0.25, 0.5, under) * smooth(0.52, 0.4, u) : 0; const bend = pow(u - 0.35, 2) * 13 * (u > 0.35 ? -1 : 0.6); const bump = u < 0.16 && cos(a) > 0.3 ? 0.18 * max(0, sin(u * 190) * sin(a * 15)) : 0; const R = r + gro + bump;
    return [sin(a) * R * 0.98, cos(a) * R * (0.92 + 0.10 * under) + bend, (0.5 - u) * L, under > 0.38 + 0.12 * sin(u * 30) && u < 0.7 ? '#b9c4cc' : u < 0.03 ? '#46525f' : '#2a3644']; });
  const parts = [[skin]];
  const fin = (l, w) => loft(22, 12, (u, v) => { const a = v * 2 * PI, c = w * pow(max(0, sin(PI * (0.10 + u * 0.88))), 0.6) * (1 - 0.35 * u) * (1 + 0.07 * sin(u * 26)); return [u * l, sin(a) * 0.38 * (1 - u * 0.7), cos(a) * c * 0.5 - pow(u, 1.7) * l * 0.32, sin(a) < 0 ? '#d5dde2' : '#33404e']; });
  parts.push([fin(19, 5.2), undefined, at(5.2, -3.0, 12, 0, 0.18, -0.55)], [fin(19, 5.2), undefined, at(-5.2, -3.0, 12, PI, PI - 0.18, 0.55)]);
  const bend = pow(0.62, 2) * -13; parts.push([fin(10, 6.5), undefined, at(0.6, bend + 0.2, -26.5, 0, 0.42, 0.10)], [fin(10, 6.5), undefined, at(-0.6, bend + 0.2, -26.5, PI, PI - 0.42, -0.10)]);
  parts.push([loft(8, 8, (u, v) => { const a = v * 2 * PI; return [cos(a) * 0.5 * (1 - u), u * 2.2, sin(a) * 2.2 * (1 - u) - u * 1.8, '#2a3644']; }), undefined, at(0, 1.2, -11)]);
  for (const s of [-1, 1]) parts.push([new THREE.SphereGeometry(0.42, 12, 10), '#0b0d10', at(s * 5.55, -1.7, 16.5)]);
  const m = new THREE.Mesh(join(parts), solid({ roughness: 0.38, snow: 0.35, frost: 0.22, side: THREE.DoubleSide })); m.castShadow = m.receiveShadow = true; g.add(m); g.userData.skin = m; return g;
}
const smooth = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// Water thrown up and stopped in the air
export function splash(R0, n, tall, seed) {
  const r = rng(seed), g = new THREE.Group(), spike = lathe([[0.001, 0], [0.52, 0.0], [0.36, 0.35], [0.22, 0.68], [0.24, 0.8], [0.12, 0.93], [0.001, 1]], 7), M = solid({ color: '#9fdce6', roughness: 0.16, snow: 0.15, frost: 0.1, ice: 1, vertexColors: false });
  const a = new THREE.InstancedMesh(spike, M, n), b = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), M, n * 3), q = new THREE.Object3D();
  for (let i = 0; i < n; i++) { const t = r() * 2 * PI, d = R0 * (0.85 + r() * 0.4), h = tall * (0.35 + r() * r()); q.position.set(cos(t) * d, -1.5, sin(t) * d); q.rotation.set(0, 0, 0); q.rotateY(-t); q.rotateZ(-(0.12 + r() * 0.5)); q.scale.set(1 + h * 0.12, h, 1 + h * 0.12); q.updateMatrix(); a.setMatrixAt(i, q.matrix); }
  for (let i = 0; i < n * 3; i++) { const t = r() * 2 * PI, h = r(), d = R0 * (0.9 + h * 1.3 * r() + 0.2), s = 0.10 + pow(r(), 5) * 1.0; q.position.set(cos(t) * d, 1 + tall * 1.5 * pow(h, 0.7), sin(t) * d); q.scale.set(s, s * (1 + r()), s); q.rotation.set(r() * 6, r() * 6, 0); q.updateMatrix(); b.setMatrixAt(i, q.matrix); }
  a.castShadow = true; g.add(a, b); return g;
}

export function lightning(seed, H = 620) {
  const r = rng(seed), parts = [], tips = [], up = new THREE.Vector3(0, 1, 0);
  const run = (p, dir, len, w, depth) => { let a = p.clone(); const n = Math.ceil(len / 13);
    for (let i = 0; i < n; i++) { const b = a.clone().add(new THREE.Vector3(dir.x * 13 + (r() - 0.5) * 17, dir.y * 13, dir.z * 13 + (r() - 0.5) * 17)), d = b.clone().sub(a), l = d.length(); const m = new THREE.Matrix4().compose(a.clone().add(b).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(up, d.normalize()), new THREE.Vector3(1, 1, 1)); parts.push([cyl(w, w, l * 1.02, 5), '#fff', m]); if (i % 3 === 0) tips.push(b.clone());
      if (depth < 2 && r() < 0.13) run(b, new THREE.Vector3((r() - 0.5) * 1.5, -0.75, (r() - 0.5) * 1.5), len * 0.26 * (0.5 + r()), w * 0.5, depth + 1); a = b; } return a; };
  run(new THREE.Vector3((r() - 0.5) * 60, H, 0), new THREE.Vector3(0, -1, 0), H, 0.85, 0);
  const m = new THREE.Mesh(join(parts), new THREE.MeshBasicMaterial({ color: new THREE.Color(15, 18, 34) })); m.userData.tips = tips; m.frustumCulled = false; return m;
}

export function gulls(sea) {
  const w = new THREE.BufferGeometry(), P = [], F = [], tri = (a, b, c) => { for (const q of [a, b, c]) { P.push(q[0], q[1], q[2]); F.push(q[3] || 0); } };
  for (const s of [-1, 1]) { tri([0, 0, 0.32], [s * 0.85, 0.24, 0.12, 0.5], [0, 0, -0.18]); tri([s * 0.85, 0.24, 0.12, 0.5], [s * 0.72, 0.20, -0.2, 0.4], [0, 0, -0.18]); tri([s * 0.85, 0.24, 0.12, 0.5], [s * 1.9, 0.10, -0.42, 1.4], [s * 0.72, 0.20, -0.2, 0.4]); }
  tri([0, 0.09, 0.62], [0.11, 0, 0.2], [-0.11, 0, 0.2]); tri([-0.11, 0, 0.2], [0.11, 0, 0.2], [0, 0.06, -0.62]); tri([0, -0.1, 0.1], [-0.11, 0, 0.2], [0, 0.06, -0.62]); tri([0, -0.1, 0.1], [0, 0.06, -0.62], [0.11, 0, 0.2]);
  w.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); w.setAttribute('flap', new THREE.Float32BufferAttribute(F, 1)); w.computeVertexNormals();
  const r = rng(77), n = 260, S = new Float32Array(n), m = new THREE.InstancedMesh(w, solid({ color: '#eef1f4', vertexColors: false, side: THREE.DoubleSide, snow: 0, frost: 0, flap: true }), n), q = new THREE.Object3D();
  for (let i = 0; i < n; i++) { const c = i < 90 ? LAMPS[1] : LAMPS[1 + floor(r() * 5)], t = r() * 2 * PI, d = 14 + r() * (i < 90 ? 70 : 150), x = c.x + cos(t) * d, z = c.z + sin(t) * d; q.position.set(x, max(sea.height(x, z) + 5, 8 + r() * 46), z); q.rotation.set((r() - 0.5) * 0.5, r() * 6.3, (r() - 0.5) * 0.9, 'YXZ'); q.scale.setScalar(0.8 + r() * 0.5); q.updateMatrix(); m.setMatrixAt(i, q.matrix); S[i] = r(); }
  w.setAttribute('seed', new THREE.InstancedBufferAttribute(S, 1)); m.frustumCulled = false; return m;
}

export function stacks(sea) {
  const g = new THREE.Group(), r = rng(21), stone = solid({ color: '#4d5564', vertexColors: false, snow: 1, frost: 0.2 }), ice = solid({ color: '#8fd0dc', vertexColors: false, snow: 0.8, frost: 0.1, ice: 0.7, roughness: 0.3 }), q = new THREE.Object3D();
  for (let k = 0; k < 4; k++) { const n = 22, m = new THREE.InstancedMesh(rock(1, 7 + k * 9, 1.5 + k * 0.35, 4), k % 2 ? ice : stone, n);
    for (let i = 0; i < n; i++) { const z = -250 - r() * 9000, s = 14 + r() * r() * 60, x = (r() < 0.5 ? -1 : 1) * (300 + s * 1.6 + r() * 620) + pathX(z) * 0.5; q.position.set(x, sea.height(x, z) - s * 0.25, z); q.rotation.set((r() - 0.5) * 0.3, r() * 6.3, (r() - 0.5) * 0.3); q.scale.set(s, s * (0.7 + r() * 0.9), s); q.updateMatrix(); m.setMatrixAt(i, q.matrix); }
    m.castShadow = m.receiveShadow = true; m.frustumCulled = false; g.add(m); }
  return g;
}

export function waterspout() {
  const m = new THREE.Mesh(loft(70, 26, (u, v) => { const a = v * 2 * PI, r = 7 + 42 * pow(u, 3.2) + 13 * pow(1 - u, 6), w = 1 + 0.14 * sin(a * 5 + u * 34) + 0.07 * sin(a * 9 - u * 50); return [cos(a + u * 3) * r * w + sin(u * 5) * 16, u * 330 - 5, sin(a + u * 3) * r * w + cos(u * 4) * 12, '#a8dfe8']; }), solid({ roughness: 0.2, snow: 0.3, frost: 0.4, ice: 1, side: THREE.DoubleSide }));
  m.castShadow = true; return m;
}

export function buoy() {
  const p = [[lathe([[0.001, -0.9], [1.1, -0.7], [1.5, 0], [1.35, 0.45], [0.7, 0.6], [0.001, 0.6]], 16), '#b8322c'], [new THREE.TorusGeometry(1.42, 0.14, 8, 20), '#e9e2d0', at(0, 0.15, 0, PI / 2)]];
  for (let k = 0; k < 4; k++) { const a = (k / 4) * 2 * PI + 0.4; p.push([cyl(0.06, 0.08, 3.2, 5), '#31353f', at(cos(a) * 0.52, 2.1, sin(a) * 0.52, sin(a) * 0.16, 0, -cos(a) * -0.16)]); }
  p.push([lathe([[0.001, 0.62], [0.12, 0.6], [0.2, 0.35], [0.3, 0.05], [0.36, 0]], 14), '#c9973c', at(0, 2.2, 0)], [cyl(0.32, 0.42, 0.18, 10), '#31353f', at(0, 3.6, 0)]);
  const g = new THREE.Group(), b = new THREE.Mesh(join(p), solid({ snow: 0.7, frost: 0.25 })); b.castShadow = true; const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.26, 10, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.1, 0.12, 0.16) })); lamp.position.y = 3.9; g.add(b, lamp); g.userData.lamp = lamp; return g;
}

export function paperBoat() {
  const P = [], tri = (...q) => q.forEach(v => P.push(...v)), a = [0, 0.10, 1.25], b = [0, 0.10, -1.25], k = [0, -0.35, 0];
  for (const s of [-1, 1]) { const e = [s * 0.42, 0.42, 0], f = [s * 0.18, 0.70, 1.35], h = [s * 0.18, 0.70, -1.35]; tri(k, e, f); tri(k, f, a); tri(k, h, e); tri(k, b, h); tri([0, 1.15, 0], [s * 0.05, 0.15, 0.78], [s * 0.05, 0.15, -0.78]); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals();
  return new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: '#fffaf0', emissive: '#ffe9c4', emissiveIntensity: 0.9, side: THREE.DoubleSide, roughness: 1, flatShading: true }));
}

export function harbour() {
  const g = new THREE.Group(), r = rng(5), p = [], win = [];
  const land = (x, z) => { const d = z - 96 - 14 * sin(x * 0.02) - 10 * sin(x * 0.053 + 1) + (abs(x) > 150 ? -(abs(x) - 150) * 0.2 : 0); return d < 0 ? d * 0.25 - 2 : min(9, d * 0.42) - 1.5 + pow(max(0, d - 70) * 0.075, 1.65) * (0.72 + 0.28 * sin(x * 0.011 + 2) + 0.12 * sin(x * 0.037) + 0.06 * sin(z * 0.05 + x * 0.06)); };
  const hills = loft(90, 60, (u, v) => { const x = (u - 0.5) * 2600, z = 60 + v * v * 1100; return [x, land(x, z), z, '#5c6675']; });
  for (let i = 0, a = hills.index.array; i < a.length; i += 3) { const t = a[i]; a[i] = a[i + 1]; a[i + 1] = t; } hills.computeVertexNormals();
  const paint = ['#b8433a', '#d9a441', '#3f6f93', '#e2d8c3', '#5d8a72', '#c97b4a'];
  for (let i = 0; i < 19; i++) { const x = -118 + (i % 10) * 25 + (r() - 0.5) * 9 + (i > 9 ? 12 : 0), z = (i > 9 ? 152 : 122) + (r() - 0.5) * 12; if (Math.hypot(x - 46, z - 70) < 30) continue; const y = land(x, z), w = 7 + r() * 3, h = 5 + r() * 3, d = 7, ry = (r() - 0.5) * 0.5;
    const M = (a, b, c, rx = 0, ry2 = 0, rz = 0, sx = 1, sy = sx, sz = sx) => at(x, y, z, 0, ry, 0).multiply(at(a, b, c, rx, ry2, rz, sx, sy, sz));
    p.push([box(w, h, d), paint[i % 6], M(0, h / 2 - 1, 0)], [cyl(0.01, 0.707 * w * 1.12, w * 0.55, 4), '#4b2f2c', M(0, h - 1 + w * 0.275, 0, 0, PI / 4, 0, 1, 1, d / w * 1.05)], [box(1, 3, 1), '#80594a', M(w * 0.26, h + w * 0.32, 0)]);
    for (const s of [-0.27, 0.27]) for (const q of h > 6.5 ? [0.3, 0.68] : [0.45]) if (r() < 0.85) win.push([box(1.15, 1.35, 0.12), '#fff', M(s * w, h * q - 0.5, -d / 2 - 0.03)]); }
  for (let i = 0; i < 13; i++) p.push([box(4.4, 0.3, 4.2), i % 2 ? '#6d4e38' : '#5f4431', at(-26, 2.0, 100 - i * 4.3)], [cyl(0.24, 0.24, 6, 6), '#463225', at(-28, 0, 100 - i * 4.3)], [cyl(0.24, 0.24, 6, 6), '#463225', at(-24, 0, 100 - i * 4.3)]);
  const h = new THREE.Mesh(hills, solid({ snow: 1.0, frost: 0.35 })); h.receiveShadow = true; const m = new THREE.Mesh(join(p), solid({ snow: 1, frost: 0.12 })); m.castShadow = m.receiveShadow = true;
  g.add(h, m, new THREE.Mesh(join(win), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.6, 1.9, 0.65) }))); g.userData.dock = { x: -18, z: 52 }; return g;
}
