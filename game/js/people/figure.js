// Builds a complete clothed person out of code: one skinned mesh with painted colours. Used until the artist's models arrive, and for townsfolk without a model of their own.
import * as THREE from 'three';
import { JOINTS, PARENT } from './rig.js';
import { rng, lerp, clamp, smooth } from '../util.js';

const sA = Math.sin(0.5), cA = Math.cos(0.5); // arms are modelled 29 degrees out
const col = (h) => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
const mixc = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)], mul = (a, k) => [a[0] * k, a[1] * k, a[2] * k];
export const SKINS = ['#f3cfb0', '#e6b48c', '#cf9468', '#a96f47', '#7d4d30', '#5a3623'], HAIRS = ['#2a1d18', '#4a2f20', '#7a4a28', '#b5793c', '#d9b36a', '#8f8a86', '#e9e4dc', '#7a2f20'];

// Body builds: shoulder half width, waist, hip, depth, limb thickness, belly
const BUILDS = { slim: [0.150, 0.108, 0.128, 0.92, 0.92, 0], medium: [0.166, 0.122, 0.132, 1, 1, 0], broad: [0.192, 0.142, 0.142, 1.14, 1.2, 0.01], round: [0.168, 0.170, 0.172, 1.25, 1.12, 0.07], woman: [0.146, 0.103, 0.146, 0.94, 0.9, 0], old: [0.150, 0.130, 0.135, 1.02, 0.9, 0.025] };

class Maker {
  constructor(bones) { this.p = []; this.c = []; this.si = []; this.sw = []; this.ix = []; this.g = []; this.bones = bones; this.group = 0; this.ro = []; this.rough = 0.86; }
  id(n) { return this.bones.indexOf(n); }
  vert(x, y, z, c, w) {
    this.p.push(x, y, z); this.c.push(c[0], c[1], c[2]); this.g.push(this.group); this.ro.push(this.rough); let t = 0; const W = w.filter((q) => q[1] > 0.004).sort((a, b) => b[1] - a[1]).slice(0, 4); for (const q of W) t += q[1]; for (let i = 0; i < 4; i++) { this.si.push(W[i] ? this.id(W[i][0]) : 0); this.sw.push(W[i] ? W[i][1] / t : 0); } return this.p.length / 3 - 1;
  }
  // rings: {c, rx, rz, u, v, w, col, f(angle)->radius factor, n roundness}. Angle 0 is along v (front), then towards u
  loft(R, { sides = 14, a0 = 0, a1 = Math.PI * 2, cap0 = false, cap1 = false, flip = false, same = false } = {}) {
    if (!same) this.group++; const closed = a1 - a0 > 6.28, n = closed ? sides : sides + 1, rows = [];
    for (const r of R) {
      const u = r.u || [1, 0, 0], v = r.v || [0, 0, 1], row = []; for (let i = 0; i < n; i++) {
        const a = a0 + (a1 - a0) * i / sides, e = 2 / (r.n || 2), s = Math.sin(a), k = Math.cos(a), f = r.f ? r.f(a) : 1, x = Math.sign(s) * Math.abs(s) ** e * r.rx * f, z = Math.sign(k) * Math.abs(k) ** e * (r.rz ?? r.rx) * f, P = [r.c[0] + u[0] * x + v[0] * z, r.c[1] + u[1] * x + v[1] * z, r.c[2] + u[2] * x + v[2] * z];
        const cc = typeof r.col === 'function' ? r.col(a, P) : r.col; row.push(this.vert(P[0], P[1], P[2], cc, typeof r.w === 'function' ? r.w(P, a) : r.w));
      } rows.push(row);
    }
    for (let j = 0; j + 1 < rows.length; j++) for (let i = 0; i < sides; i++) { const a = rows[j][i], b = rows[j][(i + 1) % n], c = rows[j + 1][i], d = rows[j + 1][(i + 1) % n]; flip ? this.ix.push(a, b, c, b, d, c) : this.ix.push(a, c, b, b, c, d); }
    for (const [on, k] of [[cap0, 0], [cap1, R.length - 1]]) if (on) { const r = R[k], m = this.vert(r.c[0], r.c[1], r.c[2], typeof r.col === 'function' ? r.col(0, r.c) : r.col, typeof r.w === 'function' ? r.w(r.c, 0) : r.w); for (let i = 0; i < sides; i++) { const a = rows[k][i], b = rows[k][(i + 1) % n]; (k === 0) !== flip ? this.ix.push(m, a, b) : this.ix.push(m, b, a); } }
    return rows;
  }
  // tapered lock, strap or petal along a curve; flat = thickness share
  lock(pts, wid, { flat = 0.35, side = [1, 0, 0], sides = 6, col: c, tip, w, blunt = 0 } = {}) {
    const n = pts.length, R = []; for (let i = 0; i < n; i++) {
      const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n - 1, i + 1)], d = nrm([b[0] - a[0], b[1] - a[1], b[2] - a[2]]); let u = side; const e = u[0] * d[0] + u[1] * d[1] + u[2] * d[2]; u = nrm([u[0] - d[0] * e, u[1] - d[1] * e, u[2] - d[2] * e]); const v = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]], t = i / (n - 1), r = typeof wid === 'function' ? wid(t) : wid * Math.max(blunt, Math.sqrt(Math.max(0, 1 - t ** 2.2)) * (0.75 + 0.6 * t * (1 - t) * 2));
      R.push({ c: pts[i], rx: Math.max(r, 0.0008), rz: Math.max(r * flat, 0.0006), u, v, col: tip ? mixc(c, tip, t * t) : c, w: typeof w === 'function' ? w(t) : w });
    } this.loft(R, { sides, cap0: true, cap1: true, flip: true });
  }
  build() {
    const g = new THREE.BufferGeometry(), n = this.p.length / 3, nm = new Float32Array(n * 3), map = new Map(), key = (i) => `${this.g[i]}|${Math.round(this.p[i * 3] * 2e4)}|${Math.round(this.p[i * 3 + 1] * 2e4)}|${Math.round(this.p[i * 3 + 2] * 2e4)}`;
    const acc = new Map(), P = this.p; for (let i = 0; i < this.ix.length; i += 3) { const [a, b, c] = [this.ix[i], this.ix[i + 1], this.ix[i + 2]], ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2], vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2], x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx; for (const q of [a, b, c]) { let k = map.get(q); if (!k) map.set(q, (k = key(q))); const m = acc.get(k) || [0, 0, 0]; m[0] += x; m[1] += y; m[2] += z; acc.set(k, m); } }
    for (let i = 0; i < n; i++) { const m = nrm(acc.get(map.get(i)) || [0, 1, 0]); nm.set(m, i * 3); }
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nm, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(this.si, 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(this.sw, 4)); g.setIndex(this.ix); return g;
  }
}
const nrm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

let MAT = null; const material = () => (MAT ||= new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.84, metalness: 0, side: THREE.DoubleSide }));
const CACHE = new Map();

export function figure(look = {}) {
  const L = { build: 'medium', skin: SKINS[1], eyes: '#3d6b57', hair: { style: 'tousled', color: HAIRS[1] }, top: { type: 'tunic', color: '#6d7f95', trim: '#d8c391', under: '#efe6d3' }, legs: { type: 'trousers', color: '#5a4b3e' }, boots: { color: '#3d2a20' }, ...look }, key = JSON.stringify(L);
  const extra = [['lids', 4], ['eyeA', 4], ['eyeB', 4], ['scarf0', 2], ['scarf1', 18 + 3], ['scarf2', 18 + 4], ['scarf3', 2], ['scarf4', 18 + 6], ['hair0', 4], ['hair1', 18 + 8], ['coat0', 0], ['coat1', 0], ['gripA', 8], ['gripB', 11]], names = [...JOINTS, ...extra.map((e) => e[0])], par = [...PARENT, ...extra.map((e) => e[1])];
  const B = BUILDS[L.build] || BUILDS.medium, [sh, wa, hi, dep, thick, belly] = B, shx = sh * 0.985;
  const P = { hips: [0, 0.95, 0], spine: [0, 1.06, 0], chest: [0, 1.2, -0.004], neck: [0, 1.455, -0.018], head: [0, 1.535, 0.0], jaw: [0, 1.565, 0.03], lids: [0, 1.628, 0.081], eyeA: [-0.038, 1.628, 0.081], eyeB: [0.038, 1.628, 0.081], scarf0: [-0.05, 1.40, -0.105], scarf1: [-0.065, 1.27, -0.145], scarf2: [-0.075, 1.13, -0.165], scarf3: [0.03, 1.395, -0.11], scarf4: [0.045, 1.28, -0.145], hair0: [0, 1.655, -0.118], hair1: [0, 1.56, -0.165], coat0: [-0.07, 0.93, -0.09], coat1: [0.07, 0.93, -0.09] };
  for (const [e, s] of [['L', -1], ['R', 1]]) { const sx = s * shx, ex = sx + s * sA * 0.27, wx = ex + s * sA * 0.25; P['fa' + e] = [sx, 1.388, -0.012]; P['fb' + e] = [ex, 1.388 - cA * 0.27, -0.018]; P['fc' + e] = [wx, 1.388 - cA * 0.52, 0.004]; P['ba' + e] = [s * 0.092, 0.905, 0]; P['bb' + e] = [s * 0.1, 0.492, 0.012]; P['bc' + e] = [s * 0.103, 0.085, -0.012]; P[s < 0 ? 'gripA' : 'gripB'] = [wx + s * sA * 0.09, 1.388 - cA * 0.61, 0.008]; }
  const bones = names.map((n) => { const b = new THREE.Bone(); b.name = n; return b; }); names.forEach((n, i) => { const p = par[i], a = P[n], q = p >= 0 ? P[names[p]] : [0, 0, 0]; bones[i].position.set(a[0] - q[0], a[1] - q[1], a[2] - q[2]); if (p >= 0) bones[p].add(bones[i]); });
  bones[names.indexOf('scarf2')].userData.tip = new THREE.Vector3(-0.005, -0.15, -0.012); bones[names.indexOf('scarf4')].userData.tip = new THREE.Vector3(0.01, -0.15, -0.012); bones[names.indexOf('hair1')].userData.tip = new THREE.Vector3(0, -0.13, -0.01); for (const n of ['coat0', 'coat1']) bones[names.indexOf(n)].userData.tip = new THREE.Vector3(0, -0.24, -0.05);
  let geo = CACHE.get(key); if (!geo) { geo = paint(new Maker(names), L, P, { sh: shx, wa, hi, dep, thick, belly }); CACHE.set(key, geo); }
  const mesh = new THREE.SkinnedMesh(geo, material()); mesh.castShadow = true; mesh.receiveShadow = true; mesh.frustumCulled = false; const root = new THREE.Group(); root.add(bones[0], mesh); root.updateMatrixWorld(true); mesh.bind(new THREE.Skeleton(bones)); const byName = {}; bones.forEach((b) => (byName[b.name] = b)); return { root, mesh, bones: byName, height: 1.77 };
}

function paint(M, L, P, S) {
  const skin = col(L.skin), blush = mixc(skin, [0.75, 0.2, 0.13], 0.22), top = col(L.top.color), trim = col(L.top.trim || '#d8c391'), under = col(L.top.under || '#efe6d3'), legc = col(L.legs.color), boot = col(L.boots.color), hairc = col(L.hair.color), leather = col(L.leather || '#5b3a26'), metal = col('#d9b15c'), rnd = rng((L.seed || 7) * 131), T = L.top.type, long = T === 'coat' || T === 'robe', female = L.build === 'woman';
  const spineW = (y) => { const a = smooth(0.98, 1.1, y), b = smooth(1.13, 1.27, y), c = smooth(1.425, 1.475, y); return [['hips', 1 - a], ['spine', a * (1 - b)], ['chest', b * (1 - c)], ['neck', c]]; };
  const torsoW = (Q) => { const w = spineW(Q[1]), k = smooth(S.sh * 0.62, S.sh * 1.05, Math.abs(Q[0])) * smooth(1.27, 1.38, Q[1]) * 0.5; if (k > 0) { for (const q of w) q[1] *= 1 - k; w.push([Q[0] < 0 ? 'faL' : 'faR', k]); } return w; };
  // ---- torso: rows of [height, half width, half depth, forward shift, roundness]
  const d = S.dep, tor = [[0.90, S.hi * 0.94, 0.098 * d, -0.004, 2.3], [0.95, S.hi, 0.104 * d, -0.006, 2.4], [1.01, lerp(S.hi, S.wa, 0.55), 0.1 * d + S.belly * 0.6, 0.002 + S.belly * 0.4, 2.3], [1.08, S.wa, 0.09 * d + S.belly, 0.006 + S.belly * 0.6, 2.3], [1.16, lerp(S.wa, S.sh, 0.32), 0.097 * d + S.belly * 0.6, 0.006 + S.belly * 0.3, 2.35], [1.24, lerp(S.wa, S.sh, 0.62), 0.108 * d + (female ? 0.012 : 0), 0.006 + (female ? 0.012 : 0), 2.45], [1.31, S.sh * 0.93, 0.111 * d + (female ? 0.004 : 0), 0.001 + (female ? 0.006 : 0), 2.6], [1.365, S.sh * 1.0, 0.1 * d, -0.007, 2.5], [1.402, S.sh * 0.97, 0.084 * d, -0.013, 2.3], [1.432, S.sh * 0.74, 0.07, -0.018, 2.15], [1.462, 0.056, 0.052, -0.017, 2]];
  const shade = (c, y, lo = 0.72) => mul(c, lerp(lo, 1.06, smooth(0.85, 1.4, y)));
  const shell = (g, y0, y1, c, o = {}) => { const R = []; for (let i = 0; i < tor.length; i++) { const t = tor[i]; if (t[0] < y0 - 0.001 || t[0] > y1 + 0.001) continue; R.push({ c: [0, t[0], t[3]], rx: t[1] + g, rz: t[2] + g, n: t[4], w: torsoW, col: typeof c === 'function' ? c : (a, Q) => shade(c, Q[1]) }); } if (o.hem) { const f = R[0]; R.unshift({ ...f, rx: f.rx - 0.012, rz: f.rz - 0.012 }); } M.loft(R, { sides: 26, ...o }); };
  shell(0, 0.9, 1.47, T === 'none' ? skin : under); // shirt
  // neck and collar
  M.loft([[1.44, 0.055, 0.05], [1.475, 0.0475, 0.046], [1.52, 0.046, 0.046], [1.565, 0.05, 0.05]].map(([y, rx, rz], i) => ({ c: [0, y, -0.017 + i * 0.004], rx, rz, w: [['neck', 1 - i * 0.28], ['head', i * 0.28]], col: mul(skin, 0.68 + (1.565 - y) * 1.2) })), { sides: 14 });
  // ---- upper clothes
  const open = T === 'jacket' || T === 'coat' || T === 'vest', g = 0.013; if (T !== 'none' && T !== 'shirt') {
    const y0 = long || T === 'tunic' ? 0.9 : 0.95, gap = open ? 0.34 : 0; shell(g, y0, 1.44, top, { a0: gap, a1: Math.PI * 2 - gap, sides: 28 }); shell(g + 0.0035, y0, 1.44, trim, { a0: gap - 0.005, a1: gap + 0.1, sides: 2 }); shell(g + 0.0035, y0, 1.44, trim, { a0: Math.PI * 2 - gap - 0.1, a1: Math.PI * 2 - gap + 0.005, sides: 2 });
    // skirt of the coat, tunic or robe
    const len = T === 'robe' ? 0.7 : T === 'coat' ? 0.42 : T === 'tunic' ? 0.24 : 0; if (len) { const R = [], n = 9; for (let i = 0; i <= n; i++) { const t = i / n, y = 0.965 - len * t, k = 1 + (T === 'robe' ? 0.32 : 0.36) * t ** 1.1; R.push({ c: [0, y, -0.004 - t * 0.014], rx: (S.hi + g + 0.003) * k, rz: (0.104 * S.dep + g + 0.004) * (k + 0.06 * t), n: 2.2, f: (a) => 1 + 0.028 * t * Math.sin(a * 7 + 1), w: (Q, a) => { const s = Q[0] < 0 ? 'L' : 'R', back = smooth(1.7, 2.6, Math.abs(a - Math.PI) < 1.6 ? 3.2 - Math.abs(a - Math.PI) : 0), side = smooth(0.015, 0.08, Math.abs(Q[0])), leg = t * 0.72, kn = smooth(0.62, 0.42, Q[1]) * 0.6; const lg = leg * (1 - back * 0.65); return [['hips', 1 - lg - back * t * 0.5], ['ba' + s, lg * (1 - kn) * (0.5 + side * 0.5)], ['ba' + (s === 'L' ? 'R' : 'L'), lg * (1 - kn) * (0.5 - side * 0.5)], [Q[0] < 0 ? 'coat0' : 'coat1', back * t * 0.5 + lg * kn]]; }, col: (a) => i === n ? trim : mul(top, lerp(0.98, 0.66, t) * (1 + 0.1 * Math.sin(a * 7 + 1) * t)) }); if (i === n - 1) R.push({ ...R[R.length - 1], col: trim }); } M.loft(R, { sides: 34, a0: open ? 0.26 : 0, a1: Math.PI * 2 - (open ? 0.26 : 0), flip: true }); }
    // belt
    if (L.belt !== false) { const b = (y, k) => ({ c: [0, y, -0.003 + S.belly * 0.4], rx: lerp(S.hi, S.wa, 0.4) + g + k, rz: 0.102 * S.dep + S.belly * 0.55 + g + k, n: 2.35, w: spineW(y), col: leather }); M.loft([b(0.972, 0.002), b(0.975, 0.011), b(1.012, 0.010), b(1.016, 0.001)], { sides: 26 }); M.rough = 0.4; const bz = 0.102 * S.dep + S.belly * 0.95 + g + 0.012; M.loft([0, 1].map((i) => ({ c: [0, 0.994, bz - 0.004 + i * 0.009], rx: 0.026, rz: 0.021, u: [1, 0, 0], v: [0, 1, 0], n: 3.4, w: [['hips', 0.7], ['spine', 0.3]], col: metal })), { sides: 12, cap1: true }); M.rough = 0.86; }
    // standing collar
    M.loft([[1.432, 0.084, 0.068, 0.9], [1.462, 0.072, 0.066, 1], [1.49, 0.07, 0.067, 1.05], [1.492, 0.064, 0.061, 0.8], [1.462, 0.06, 0.056, 0.55]].map(([y, rx, rz, k]) => ({ c: [0, y, -0.016], rx, rz, w: [['chest', 0.75], ['neck', 0.25]], col: mul(mixc(top, trim, 0.25), k) })), { sides: 18, a0: 0.42, a1: Math.PI * 2 - 0.42 });
  }
  // ---- arms
  const sleeve = T === 'none' || T === 'vest' ? under : top, bare = L.sleeves === 'short' || T === 'none';
  for (const [e, s] of [['L', -1], ['R', 1]]) {
    const o = P['fa' + e], dir = [s * sA, -cA, 0], u = [s * cA, sA, 0], k = S.thick, at = (t, dz = 0) => [o[0] + dir[0] * t, o[1] + dir[1] * t, o[2] + dz - 0.006 * smooth(0, 0.27, t) + 0.022 * smooth(0.27, 0.52, t)], fa = 'fa' + e, fb = 'fb' + e, fc = 'fc' + e;
    const wt = (t) => { const a = smooth(-0.07, 0.05, t), b = smooth(0.215, 0.325, t), c = smooth(0.495, 0.535, t); return [['chest', 1 - a], [fa, a * (1 - b)], [fb, b * (1 - c)], [fc, c]]; };
    const row = (t, r, c, f = 0, dz = 0) => ({ c: at(t, dz), rx: r * k, rz: r * k * (1 + f), u, v: [0, 0, 1], w: wt(t), col: c });
    const sl = (c, m) => mul(c, m), end = bare ? 0.17 : 0.475, arm = [[-0.062, 0.012, 0.1], [-0.058, 0.03, 0.16], [-0.046, 0.042, 0.25], [-0.026, 0.0515, 0.24], [0.002, 0.0565, 0.17], [0.035, 0.0575, 0.1], [0.075, 0.0545, 0.05], [0.13, 0.0515, 0.06], [0.19, 0.047, 0.05], [0.24, 0.0445, 0.02], [0.27, 0.045, 0.06], [0.3, 0.0465, 0.05], [0.35, 0.0455, 0.02], [0.41, 0.0405, -0.02], [0.475, 0.0355, -0.04]];
    M.loft(arm.filter((q) => q[0] <= end + 0.01).map(([t, r, f]) => row(t, r, sl(sleeve, 1.04 - 0.5 * t), f)).concat(bare ? [row(0.172, 0.0405, mul(sleeve, 0.5))] : [row(0.478, 0.028, mul(sleeve, 0.45))]), { sides: 14, cap0: true });
    if (bare) M.loft([[0.12, 0.041], [0.19, 0.0385], [0.24, 0.035], [0.27, 0.0355], [0.31, 0.038], [0.36, 0.036], [0.43, 0.029], [0.51, 0.0235]].map(([t, r], i) => row(t, r, mul(skin, 1 - i * 0.012), 0.05)), { sides: 12 });
    else if (T !== 'vest') { M.loft([row(0.44, 0.0385, trim), row(0.442, 0.0425, trim), row(0.476, 0.0405, trim), row(0.479, 0.03, mul(trim, 0.5))], { sides: 14 }); }
    hand(M, o, dir, at, s, e, L.gloves ? col(L.gloves) : skin, k ** 0.4, fb, fc);
    if (s < 0 && L.gauntlet) gauntlet(M, row, at, dir, u, k, col(L.gauntlet.color || '#6b3d26'), col(L.gauntlet.trim || '#e0b660'), fb);
  }
  // ---- legs and boots
  const shorts = L.legs.type === 'shorts', skirt = L.legs.type === 'skirt', bt = L.boots.top ?? 0.36;
  for (const [e, s] of [['L', -1], ['R', 1]]) {
    const ba = 'ba' + e, bb = 'bb' + e, bc = 'bc' + e, k = S.thick, X = (y) => s * lerp(0.103, 0.088, smooth(0.1, 0.9, y)), wt = (y) => { const h = smooth(0.84, 0.95, y), kn = smooth(0.545, 0.44, y), an = smooth(0.125, 0.07, y); return [['hips', h], [ba, (1 - h) * (1 - kn)], [bb, kn * (1 - an)], [bc, kn * an]]; };
    const row = (y, rx, rz, z, c) => ({ c: [X(y) + (y > 0.8 ? s * -0.004 : 0), y, z], rx: rx * k, rz: rz * k, w: wt(y), col: c });
    const leg = [[0.945, 0.088, 0.098, -0.008], [0.89, 0.0895, 0.1, -0.008], [0.83, 0.086, 0.094, -0.004], [0.75, 0.0785, 0.085, 0.002], [0.66, 0.069, 0.075, 0.006], [0.57, 0.0605, 0.066, 0.008], [0.515, 0.058, 0.063, 0.012], [0.48, 0.0565, 0.062, 0.012], [0.43, 0.056, 0.061, 0.003], [0.36, 0.056, 0.063, -0.008], [0.28, 0.05, 0.056, -0.011], [0.18, 0.042, 0.046, -0.012], [0.11, 0.04, 0.044, -0.012]], lc = (y) => mul(legc, 0.7 + 0.42 * smooth(0.1, 0.8, y));
    if (skirt) { M.loft(leg.filter((q) => q[0] < 0.8).map(([y, a, b, z]) => row(y, a * 0.8, b * 0.8, z, mul(skin, 0.9))), { sides: 14 }); }
    else if (shorts) { M.loft(leg.filter((q) => q[0] > 0.55).map(([y, a, b, z]) => row(y, a * 1.06, b * 1.06, z, lc(y))).concat([row(0.565, 0.052, 0.056, 0.008, mul(legc, 0.4))]), { sides: 16 }); M.loft(leg.filter((q) => q[0] < 0.7).map(([y, a, b, z]) => row(y, a * 0.83, b * 0.83, z, mul(skin, 0.92))), { sides: 14 }); }
    else M.loft(leg.map(([y, a, b, z]) => row(y, a, b, z, lc(y))), { sides: 16 });
    // boot shaft, cuff, foot and sole
    const br = (y, m, c) => { const i = leg.findIndex((q) => q[0] <= y), A = leg[Math.max(0, i - 1)], C = leg[i < 0 ? leg.length - 1 : i], t = clamp((A[0] - y) / Math.max(1e-3, A[0] - C[0])); return row(y, lerp(A[1], C[1], t) + m, lerp(A[2], C[2], t) + m, lerp(A[3], C[3], t), c); }, bc0 = mul(boot, 1.05), cuff = mul(mixc(boot, trim, 0.22), 1.1);
    M.loft([br(bt, 0.002, mul(boot, 0.4)), br(bt + 0.004, 0.013, cuff), br(bt - 0.05, 0.0145, cuff), br(bt - 0.052, 0.009, mul(cuff, 0.6))], { sides: 16 });
    M.loft([br(bt - 0.04, 0.007, bc0), br((bt + 0.16) / 2, 0.008, bc0), br(0.18, 0.008, mul(boot, 0.95)), br(0.12, 0.0105, mul(boot, 0.9)), row(0.085, 0.049, 0.056, -0.012, mul(boot, 0.88))], { sides: 16 });
    const F = (z, rx, ry, y, c) => ({ c: [s * (0.103 + 0.02 * smooth(-0.05, 0.16, z)), y, z], rx, rz: ry, u: [1, 0, 0], v: [0, 1, 0], n: 2.5, w: [[bc, 1]], col: c });
    const foot = [[-0.078, 0.012, 0.018, 0.05], [-0.074, 0.032, 0.04, 0.052], [-0.055, 0.041, 0.05, 0.058], [-0.02, 0.0435, 0.052, 0.064], [0.02, 0.043, 0.046, 0.058], [0.06, 0.046, 0.036, 0.047], [0.1, 0.05, 0.03, 0.041], [0.14, 0.047, 0.026, 0.038], [0.168, 0.034, 0.02, 0.034], [0.178, 0.012, 0.01, 0.03]]; M.loft(foot.map(([z, a, b, y]) => F(z, a, b, y, mul(boot, 0.9 + z * 1.2))), { sides: 14, cap0: true, cap1: true, flip: true });
    const sole = foot.map(([z, a]) => [z * 1.03, a + 0.005]); M.loft([[0, 0.96], [0.001, 1], [0.017, 1.01], [0.0175, 0.8]].map(([y, m]) => ({ y, m })).map(({ y, m }) => ({ y, m })).map((q) => ({ c: [s * 0.113, q.y, 0.048], rx: 0.052 * q.m, rz: 0.134 * q.m, n: 2.6, f: (a) => (Math.cos(a) < -0.2 ? 0.93 : 1), w: [[bc, 1]], col: mul(leather, 0.45) })), { sides: 18, cap0: true });
  }
  if (skirt) { const R = []; for (let i = 0; i <= 8; i++) { const t = i / 8, y = 0.99 - 0.5 * t, k = 1 + 0.55 * t; R.push({ c: [0, y, -0.005], rx: (S.hi + 0.008) * k, rz: (0.105 * S.dep + 0.01) * (k + 0.1 * t), f: (a) => 1 + 0.03 * t * Math.sin(a * 9), w: (Q) => { const l = t * 0.7, sd = smooth(0.01, 0.09, Math.abs(Q[0])), s = Q[0] < 0 ? 'L' : 'R'; return [['hips', 1 - l], ['ba' + s, l * (0.5 + 0.5 * sd)], ['ba' + (s === 'L' ? 'R' : 'L'), l * (0.5 - 0.5 * sd)]]; }, col: (a) => i === 8 ? trim : mul(legc, lerp(1.05, 0.7, t) * (1 + 0.12 * t * Math.sin(a * 9))) }); if (i === 7) R.push({ ...R[R.length - 1], col: trim }); } M.loft(R, { sides: 36, flip: true }); }
  if (L.apron) { const ac = col(L.apron); M.loft([1.3, 1.16, 1.02, 0.9, 0.76, 0.62].map((y, i) => ({ c: [0, y, 0.0], rx: 0.135 + i * 0.012, rz: 0.13 + S.belly + i * 0.013, w: y > 0.95 ? spineW(y) : [['hips', 0.5], ['baL', 0.25], ['baR', 0.25]], col: mul(ac, 1 - i * 0.04) })), { sides: 10, a0: i0(-0.72), a1: 0.72 }); }
  head(M, L, { skin, blush, hairc, rnd, trim, S, female });
  if (L.scarf) scarf(M, col(L.scarf.color || L.scarf), L.scarf.tip ? col(L.scarf.tip) : null);
  if (L.pack) { const pc = col(L.pack.color || '#7a5a38'), w = [['chest', 0.85], ['spine', 0.15]]; M.loft([[1.09, 0.07, 0.05], [1.1, 0.105, 0.07], [1.2, 0.115, 0.082], [1.32, 0.11, 0.074], [1.36, 0.085, 0.05]].map(([y, rx, rz]) => ({ c: [0, y, -0.165], rx, rz, n: 3, w, col: mul(pc, 0.75 + (y - 1.09) * 1.2) })), { sides: 18, cap0: true, cap1: true }); M.loft([[1.27, 0.12, 0.09], [1.36, 0.115, 0.082], [1.385, 0.07, 0.05]].map(([y, rx, rz]) => ({ c: [0, y, -0.167], rx, rz, n: 3, w, col: mul(leather, 1.15) })), { sides: 18, cap1: true }); for (const s of [-1, 1]) M.lock([[s * 0.075, 1.4, -0.1], [s * 0.085, 1.455, -0.02], [s * 0.088, 1.36, 0.112], [s * 0.095, 1.22, 0.123], [s * 0.115, 1.13, 0.06], [s * 0.11, 1.12, -0.09]], () => 0.013, { flat: 0.35, side: [1, 0, 0], col: leather, w }); }
  return M.build();
}
const i0 = (x) => x;

function hand(M, o, dir, at, s, e, c, k, fb, fc) { // mitten palm with four fingers and a thumb, softly curled
  const u = [0, 0, 1], v = [s * cA, sA, 0], w = [[fc, 1]], wg = (t) => [[fc, 1 - smooth(0, 0.18, t)], [s < 0 ? 'gripA' : 'gripB', smooth(0, 0.18, t)]], P = (t, z, h) => { const q = at(t); return [q[0] + v[0] * h, q[1] + v[1] * h, 0.004 + z]; }; // z forward (thumb side), h towards the back of the hand
  M.loft([[0.5, 0.025, 0.02, 0], [0.53, 0.0285, 0.019, 0], [0.565, 0.036, 0.0185, 0.001], [0.595, 0.0385, 0.0175, 0.001], [0.61, 0.036, 0.0155, -0.001]].map(([t, a, b, h], i) => ({ c: P(t, 0.001, h), rx: a * k, rz: b * k, u, v, n: 2.4, w: i ? w : [[fb, 0.4], [fc, 0.6]], col: mul(c, 1 - i * 0.02) })), { sides: 12, cap1: true });
  for (let f = 0; f < 4; f++) { const z = 0.027 - f * 0.018, l = [0.062, 0.07, 0.066, 0.052][f]; const pts = [0, 0.2, 0.42, 0.62, 0.82, 1].map((t) => { const q = t * 1.35; return P(0.6 + l * 1.12 * Math.sin(q) / 1.35 * 1.12, z * (1 - t * 0.14), 0.002 - l * 1.12 * (1 - Math.cos(q)) / 1.35); }); M.lock(pts, (t) => 0.0102 * k * (1 - 0.26 * t) * (t > 0.95 ? 0.6 : 1), { flat: 0.95, side: [0, 0, 1], col: mul(c, 0.98), tip: mixc(c, [0.7, 0.25, 0.18], 0.15), w: wg }); }
  const pts = [0, 0.35, 0.7, 1].map((t) => P(0.535 + 0.058 * t, 0.024 + 0.031 * t ** 0.8, -0.004 - 0.02 * t)); M.lock(pts, (t) => 0.0125 * k * (1 - 0.35 * t) * (t > 0.95 ? 0.6 : 1), { flat: 0.9, side: [0, 0, 1], col: mul(c, 0.98), w });
}
function gauntlet(M, row, at, dir, u, k, c, t, fb) { // the ring keeper's gauntlet: leather sleeve, gold rims and three ring seats
  M.rough = 0.5; M.loft([row(0.292, 0.044, mul(c, 0.5)), row(0.292, 0.0545, t), row(0.306, 0.0555, t), row(0.307, 0.0525, c), row(0.36, 0.0515, mul(c, 1.1)), row(0.43, 0.0465, c), row(0.488, 0.0445, mul(c, 0.9)), row(0.489, 0.048, t), row(0.503, 0.0485, t), row(0.505, 0.038, mul(c, 0.5))], { sides: 18 });
  for (let i = 0; i < 3; i++) { const q = at(0.338 + i * 0.053), r = 0.02, h = 0.0505 * k - i * 0.003; for (const [a, b, cc] of [[r, 0.007, t], [r * 0.55, 0.008, mul(c, 0.35)]]) M.loft([[0, 1], [b, 1], [b + 0.0015, 0.8]].map(([y, m]) => ({ c: [q[0] + u[0] * (h - 0.004 + y), q[1] + u[1] * (h - 0.004 + y), q[2]], rx: a * m, rz: a * m, u: [0, 0, 1], v: dir, w: [[fb, 1]], col: cc })), { sides: 14, cap1: true }); } M.rough = 0.86;
}
function scarf(M, c, tip) {
  const w = [['chest', 0.6], ['neck', 0.4]], R = []; for (let i = 0; i <= 9; i++) { const a = i / 9 * Math.PI * 2; R.push([Math.cos(a), Math.sin(a)]); }
  M.loft(R.map(([a, b], i) => ({ c: [0, 1.452 + b * 0.03, -0.012], rx: 0.09 + a * 0.024, rz: 0.084 + a * 0.024, f: (q) => 1 + 0.045 * Math.sin(q * 3 + b * 1.4) + 0.03 * Math.cos(q * 5 + a), w, col: mul(c, 0.72 + 0.3 * (b * 0.5 + 0.5) + 0.12 * a) })), { sides: 26, flip: true });
  M.loft(R.map(([a, b]) => ({ c: [0.006, 1.487 + b * 0.022, 0.002], rx: 0.078 + a * 0.02, rz: 0.076 + a * 0.02, f: (q) => 1 + 0.05 * Math.sin(q * 2 + 1), w, col: mul(c, 0.8 + 0.3 * (b * 0.5 + 0.5) + 0.1 * a) })), { sides: 24, flip: true });
  for (const [b, x0, x1, l] of [[['scarf0', 'scarf1', 'scarf2'], -0.05, -0.085, 0.45], [['scarf3', 'scarf4', 'scarf4'], 0.03, 0.055, 0.31]]) { const pts = [], n = 8; for (let i = 0; i <= n; i++) { const t = i / n; pts.push([lerp(x0, x1, t), 1.445 - l * t, -0.098 - 0.07 * Math.sin(t * 1.7)]); } M.lock(pts, (t) => lerp(0.03, 0.05, t) * (t > 0.99 ? 0.92 : 1), { flat: 0.14, side: [1, 0, 0], col: c, tip: tip || mul(c, 0.7), w: (t) => { const s = t * 2.6; return [['chest', clamp(0.8 - s)], [b[0], clamp(1 - Math.abs(s - 0.5) / 0.8)], [b[1], clamp(1 - Math.abs(s - 1.25) / 0.8)], [b[2], clamp((s - 1.4) / 0.8)]]; } }); }
}

function head(M, L, { skin, blush, hairc, rnd, trim, female }) {
  const w = [['head', 1]], cy = 1.632, old = L.build === 'old';
  // skull rows from chin to crown: [height, half width, front reach, back reach]
  const rows = [[1.502, 0.016, 0.082, -0.03], [1.51, 0.034, 0.091, 0.004], [1.527, 0.052, 0.094, 0.03], [1.55, 0.066, 0.095, 0.056], [1.578, 0.0765, 0.0965, 0.077], [1.605, 0.082, 0.0955, 0.092], [1.63, 0.0855, 0.09, 0.101], [1.655, 0.0875, 0.0935, 0.105], [1.685, 0.0865, 0.0925, 0.104], [1.713, 0.079, 0.082, 0.094], [1.737, 0.061, 0.062, 0.073], [1.752, 0.034, 0.034, 0.042], [1.757, 0.008, 0.008, 0.012]], jawk = L.jaw ?? (female ? 0.94 : 1);
  M.loft(rows.map(([y, x, f, b]) => ({ c: [0, y, 0.004], rx: x * (y < 1.58 ? jawk : 1), rz: 1, n: 2.15, f: () => 1, u: [1, 0, 0], v: [0, 0, 1], w: (Q) => { const j = smooth(1.558, 1.53, Q[1]) * smooth(-0.02, 0.04, Q[2]); return [['head', 1 - j * 0.85], ['jaw', j * 0.85]]; }, col: (a, Q) => { const cheek = Math.exp(-(((Math.abs(Q[0]) - 0.052) / 0.02) ** 2) - ((Q[1] - 1.585) / 0.016) ** 2) * (Q[2] > 0.03 ? 1 : 0); let c = mul(mixc(skin, blush, cheek * 0.8), lerp(0.78, 1.03, smooth(1.5, 1.6, Q[1]))); if (L.beard === 'stubble' && Q[1] < 1.572 && Q[2] > 0) c = mixc(c, hairc, 0.25); return c; }, z: [f, b] })).map((r) => { const [f, b] = r.z; const base = r.rx; r.f = undefined; r.rz = (f + b) / 2; r.c = [0, r.c[1], 0.004 + (f - b) / 2]; r.rx = base; return r; }), { sides: 26, cap0: true, cap1: true });
  // nose, ears
  M.lock([[0, 1.655, 0.0925], [0, 1.628, 0.0965], [0, 1.603, 0.1075], [0, 1.5935, 0.107], [0, 1.588, 0.094]], (t) => [0.0068, 0.0076, 0.0118, 0.0112, 0.005][Math.round(t * 4)] * (L.nose || 1), { flat: 0.95, side: [1, 0, 0], col: mixc(skin, blush, 0.25), w });
  for (const s of [-1, 1]) M.lock([[s * 0.083, 1.592, -0.004], [s * 0.091, 1.604, -0.01], [s * 0.098, 1.628, -0.018], [s * 0.096, 1.648, -0.016], [s * 0.088, 1.652, -0.004]], (t) => [0.008, 0.013, 0.018, 0.015, 0.006][Math.round(t * 4)], { flat: 0.5, side: [0, 0.2, 1], col: mixc(skin, blush, 0.45), w });
  // eyes: ball, coloured ring, pupil, light spot; upper lid with a dark lash line that can close
  const ez = 0.081, ey = 1.628, ex = 0.038, r = 0.0222, iris = col(L.eyes), white = [0.86, 0.85, 0.82];
  for (const [n, s] of [['eyeA', -1], ['eyeB', 1]]) {
    const we = [[n, 1]], cap = (a, c, push = 1, sx = 1.08) => ({ c: [s * ex, ey, ez - 0.004 + Math.cos(a) * r * 0.86 * push], rx: Math.sin(a) * r * sx, rz: Math.sin(a) * r * 1.12, v: [0, 1, 0], w: we, col: c });
    M.rough = 0.3; M.loft([cap(1.5, mul(white, 0.7)), cap(1.1, white), cap(0.72, white), cap(0.71, mul(iris, 0.35)), cap(0.62, mul(iris, 0.6)), cap(0.45, iris), cap(0.33, mul(iris, 1.25)), cap(0.32, [0.012, 0.01, 0.012]), cap(0.1, [0.012, 0.01, 0.012])], { sides: 18, cap1: true, flip: true });
    M.loft([0, 1].map((i) => ({ c: [s * ex + 0.0065, ey + 0.0078, ez + r * 0.8 + i * 0.0012], rx: 0.0036 * (1 - i * 0.3), rz: 0.0042 * (1 - i * 0.3), v: [0, 1, 0], w: we, col: [1, 1, 1] })), { sides: 8, cap1: true, flip: true }); M.rough = 0.86;
    const lid = (a, m, c) => ({ c: [s * ex, ey + Math.sin(a) * r * 1.22 * m, ez - 0.006 + Math.cos(a) * r * 0.98 * m], a }), R = []; for (const [a, m, c] of [[1.75, 1.02, skin], [1.35, 1.1, skin], [0.95, 1.13, mul(skin, 0.95)], [0.6, 1.14, mul(skin, 0.86)], [0.58, 1.17, mul(hairc, 0.22)], [0.44, 1.16, mul(hairc, 0.16)], [0.43, 1.05, mul(hairc, 0.16)]]) { const row = [], q = 10; for (let i = 0; i <= q; i++) { const b = (i / q - 0.5) * 2.5, x = Math.sin(b), z = Math.cos(b); row.push([s * ex + x * r * 1.2 * m, ey + Math.sin(a - (1 - z) * 0.3) * r * 1.16 * m, ez - 0.005 + Math.cos(a) * z * r * 0.96 * m]); } R.push([row, c]); }
    M.group++; const ids = R.map(([row, c]) => row.map((p) => M.vert(p[0], p[1], p[2], c, [['lids', 1]]))); for (let j = 0; j + 1 < ids.length; j++) for (let i = 0; i < ids[0].length - 1; i++) M.ix.push(ids[j][i], ids[j + 1][i], ids[j][i + 1], ids[j][i + 1], ids[j + 1][i], ids[j + 1][i + 1]);
    // lower lid shade and brow
    M.lock([-1, -0.5, 0, 0.5, 1].map((t) => [s * ex + t * 0.02, ey - 0.0225 + t * t * 0.008, ez + 0.0105 - Math.abs(t) ** 1.5 * 0.013]), (t) => 0.0024 * (1.15 - Math.abs(t - 0.5) * 1.6), { flat: 0.8, side: [0, 1, 0], col: mul(blush, 0.7), w });
    const bw = (female ? 0.0052 : 0.0074) * (L.brow || 1); M.lock([0, 0.25, 0.5, 0.75, 1].map((t) => [s * (0.014 + t * 0.051), 1.6655 + Math.sin(t * 2.4) * 0.0085 - t * 0.0035 - (L.brow > 1.2 ? 0.002 : 0), 0.0975 - t * t * 0.0225]), (t) => bw * (1 - t * 0.72) + 0.0008, { flat: 0.6, side: [0, 1, 0], col: mul(old ? [0.7, 0.68, 0.65] : hairc, 0.8), w });
  }
  // mouth: two lips with a dark inside that shows when the jaw drops
  const lip = mixc(skin, [0.55, 0.13, 0.1], female ? 0.5 : 0.34), mz = 0.0985; M.lock([-1, -0.5, 0, 0.5, 1].map((t) => [t * 0.0255, 1.5575 - (1 - t * t) * 0.0016 + Math.abs(t) * 0.0018, mz + 0.0012 - t * t * 0.0125]), (t) => 0.0036 * (1.1 - Math.abs(t - 0.5) * 1.8), { flat: 0.7, side: [0, 1, 0], col: lip, w });
  M.lock([-1, -0.5, 0, 0.5, 1].map((t) => [t * 0.0205, 1.5525 + t * t * 0.003, mz + 0.001 - t * t * 0.0095]), (t) => 0.0044 * (1.1 - Math.abs(t - 0.5) * 1.8), { flat: 0.75, side: [0, 1, 0], col: mul(lip, 1.12), w: [['jaw', 1]] });
  hair(M, L, hairc, rnd, trim, cy);
}

function hair(M, L, c, rnd, trim, cy) {
  const st = L.hair.style, w = [['head', 1]], dark = mul(c, 0.62), light = mul(mixc(c, [1, 0.85, 0.6], 0.1), 1.35), H = [0, 1.652, -0.006]; // middle of the skull
  const on = (az, el, r = 1) => { const x = Math.sin(az) * Math.cos(el), y = Math.sin(el), z = Math.cos(az) * Math.cos(el); return [H[0] + x * 0.0905 * r, H[1] + y * 0.112 * r, H[2] + z * (z > 0 ? 0.101 : 0.109) * r]; };
  const cap = (front, side, back, r = 1.06, cc = dark) => { const R = [], n = 28; M.group++; const ids = []; for (let j = 0; j <= 7; j++) { const row = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, f = Math.cos(a), lim = f > 0 ? lerp(side, front, f ** 1.5) : lerp(side, back, (-f) ** 0.8), el = lerp(1.57, lim, j / 7), p = on(a, el, r - (j === 7 ? 0.04 : 0)); row.push(M.vert(p[0], p[1], p[2], mul(cc, 0.85 + 0.35 * Math.sin(el)), w)); } ids.push(row); } for (let j = 0; j < 7; j++) for (let i = 0; i < n; i++) M.ix.push(ids[j][i], ids[j + 1][i], ids[j][(i + 1) % n], ids[j][(i + 1) % n], ids[j + 1][i], ids[j + 1][(i + 1) % n]); };
  // a lock starts on the skull at (az, el) and sweeps towards (az2, el2), lifting off by `lift`
  const sweep = (az, el, az2, el2, wid, lift = 0.1, drop = 0, o = {}) => { const pts = []; for (let i = 0; i <= 5; i++) { const t = i / 5, p = on(lerp(az, az2, t), lerp(el, el2, t), 1.0 + lift * Math.sin(Math.min(1, t * 1.15) * 2.1) + (o.flare || 0) * t * t); p[1] -= drop * t * t; pts.push(p); } const a = lerp(az, az2, 0.5); M.lock(pts, wid * 1.18, { flat: 0.42, side: [Math.cos(a), 0, -Math.sin(a)], col: mul(c, 0.82 + rnd() * 0.3), tip: rnd() < 0.55 ? light : c, w: o.w || w, sides: 8 }); };
  const ring = (n, el, el2, wid, lift, from, to, o = {}) => { for (let i = 0; i < n; i++) { const a = lerp(from, to, n > 1 ? i / (n - 1) : 0.5) + (rnd() - 0.5) * 0.12; sweep(a, el + (rnd() - 0.5) * 0.1, a + (o.turn || 0) + (rnd() - 0.5) * 0.25, el2 + (rnd() - 0.5) * 0.14, wid * (0.85 + rnd() * 0.3), lift * (0.8 + rnd() * 0.5), o.drop || 0, o); } };
  if (st === 'bald') return beard(); if (st !== 'mohawk') cap(0.44, st === 'long' || st === 'bob' ? -0.5 : 0.05, -0.55);
  if (st === 'short') { ring(9, 1.1, 0.42, 0.024, 0.07, -1.0, 1.0, { turn: 0.25 }); ring(12, 1.0, -0.3, 0.026, 0.07, 1.3, 4.98); ring(7, 1.45, 0.9, 0.028, 0.09, -1.5, 1.5, { turn: 0.4 }); }
  else if (st === 'curly') { for (let i = 0; i < 46; i++) { const a = rnd() * 6.28, f = Math.cos(a), el = lerp(1.5, f > 0.3 ? 0.55 : -0.35, Math.sqrt(rnd())), p = on(a, el, 1.12), r = 0.022 + rnd() * 0.012; M.lock([[p[0] - r, p[1], p[2]], [p[0] - r * 0.4, p[1] + r * 0.5, p[2]], [p[0] + r * 0.5, p[1] + r * 0.3, p[2]], [p[0] + r, p[1] - r * 0.4, p[2]]], (t) => r * (0.7 + Math.sin(t * 3.1) * 0.45), { flat: 1, side: [0, 0, 1], col: mul(c, 0.8 + rnd() * 0.45), w }); } }
  else if (st === 'bun' || st === 'ponytail' || st === 'braid') {
    ring(8, 0.62, 1.2, 0.03, 0.05, -1.1, 1.1); ring(9, 0.1, 0.7, 0.032, 0.05, 1.4, 4.9); for (const s of [-1, 1]) { sweep(s * 0.75, 0.62, s * 1.25, -0.42, 0.013, 0.12, 0.01); sweep(s * 0.5, 0.75, s * 0.95, 0.1, 0.015, 0.16); }
    if (st === 'bun') { for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; M.lock([0, 1, 2, 3].map((t) => { const q = a + t * 0.55; return [Math.cos(q) * 0.034, 1.762 + Math.sin(q) * 0.03, -0.075 - Math.sin(t) * 0.022]; }), () => 0.021, { flat: 0.8, side: [0, 0, 1], col: mul(c, 0.85 + rnd() * 0.35), w }); } }
    else { const wt = (t) => [['head', clamp(1 - t * 5)], ['hair0', clamp(1.3 - Math.abs(t - 0.25) * 2.6)], ['hair1', clamp((t - 0.3) * 2.2)]]; for (let i = 0; i < (st === 'braid' ? 3 : 7); i++) { const o = i - (st === 'braid' ? 1 : 3), pts = []; for (let k = 0; k <= 8; k++) { const t = k / 8; pts.push(st === 'braid' ? [Math.sin(t * 13 + i * 2.1) * 0.014, 1.69 - 0.4 * t, -0.115 - 0.055 * Math.sin(t * 2.4) + Math.cos(t * 13 + i * 2.1) * 0.008] : [o * 0.0085 * (1 + t), 1.7 - 0.02 * Math.abs(o) * 0.2 - (0.36 - Math.abs(o) * 0.02) * t ** 1.15 + 0.03 * Math.sin(t * 3), -0.112 - 0.08 * Math.sin(t * 2.3)]); } M.lock(pts, st === 'braid' ? () => 0.0155 : 0.019, { flat: 0.8, side: [1, 0, 0], col: mul(c, 0.85 + rnd() * 0.35), tip: light, w: wt }); } M.lock([0, 1, 2].map((k) => [0, 1.697 - k * 0.012, -0.117 - k * 0.006]), () => 0.026, { flat: 0.9, side: [1, 0, 0], col: trim, w }); }
  } else if (st === 'long' || st === 'bob') { const dn = st === 'long' ? 0.2 : 0.055; ring(7, 1.15, 0.36, 0.024, 0.1, -0.95, 0.95, { turn: 0.35 }); ring(6, 1.3, -0.35, 0.034, 0.09, 1.0, 1.75, { drop: dn * 0.7 }); ring(6, 1.3, -0.35, 0.034, 0.09, 4.53, 5.28, { drop: dn * 0.7 }); ring(11, 1.35, -0.5, 0.036, 0.08, 1.7, 4.58, { drop: dn }); }
  else if (st === 'mohawk') { cap(0.6, 0.35, -0.2, 1.02, mul(c, 0.5)); for (let i = 0; i < 9; i++) { const a = i / 8, el = lerp(0.8, 2.9, a), p = [0, H[1] + Math.sin(el) * 0.112, H[2] + Math.cos(el) * 0.104]; M.lock([p, [0, p[1] + 0.05 * Math.sin(el), p[2] - 0.012], [0, p[1] + 0.085 * Math.sin(el), p[2] - 0.045]], 0.024, { flat: 0.6, side: [0, 0, 1], col: c, tip: light, w }); } }
  else if (st !== 'none') { // tousled: the hero's windswept hair, all locks sweep to one side and back
    ring(6, 1.2, 0.5, 0.03, 0.17, -0.75, 0.95, { turn: 0.6, flare: 0.04 }); sweep(-0.35, 1.25, 0.3, 0.33, 0.026, 0.2); sweep(0.05, 1.15, 0.75, 0.3, 0.024, 0.18); sweep(-0.6, 1.0, -1.0, 0.12, 0.022, 0.16); sweep(0.8, 1.0, 1.25, 0.02, 0.024, 0.15);
    for (const s of [-1, 1]) { sweep(s * 1.15, 0.7, s * 1.35, -0.42, 0.021, 0.12, 0.004, { flare: 0.06 }); sweep(s * 1.45, 0.75, s * 1.75, -0.4, 0.026, 0.12, 0, { flare: 0.12 }); }
    ring(9, 1.35, 0.2, 0.034, 0.16, 1.5, 4.8, { turn: 0.25, flare: 0.13 }); ring(9, 0.6, -0.55, 0.031, 0.11, 1.75, 4.55, { turn: 0.15, flare: 0.16 }); ring(6, 1.5, 0.95, 0.034, 0.2, 0.6, 5.2, { turn: 0.7, flare: 0.12 });
  }
  beard();
  if (L.hat) hat(M, L.hat, w, H);
  function beard() { if (!L.beard || L.beard === 'stubble') return; const lg = L.beard === 'long' ? 0.13 : 0.045, wb = [['jaw', 0.8], ['head', 0.2]]; for (let i = 0; i < 13; i++) { const t = i / 12 * 2 - 1, a = t * 1.35, x = Math.sin(a) * 0.069, z = 0.004 + Math.cos(a) * 0.09, y = 1.535 + Math.abs(t) ** 2.5 * 0.055; M.lock([[x * 1.02, y + 0.015, z], [x * 1.08, y - 0.01, z + 0.012], [x * 0.95, y - lg * 0.6 * (1.15 - Math.abs(t)), z + 0.01], [x * 0.6, y - lg * (1.25 - Math.abs(t) * 0.8), z - 0.002]], 0.017, { flat: 0.55, side: [Math.cos(a), 0, -Math.sin(a)], col: mul(c, 0.85 + rnd() * 0.3), tip: light, w: wb }); } for (const s of [-1, 1]) M.lock([[s * 0.002, 1.5665, 0.105], [s * 0.014, 1.566, 0.103], [s * 0.028, 1.556, 0.092], [s * 0.036, 1.546, 0.08]], 0.0085, { flat: 0.6, side: [0, 1, 0], col: c, w }); }
}
function hat(M, h, w, H) {
  const c = col(h.color || '#c79a55'), t = col(h.trim || '#8c3b2c'), R = (y, r, k, z = -0.008) => ({ c: [0, y, z], rx: r, rz: r * 1.1, w, col: k });
  if (h.type === 'straw') M.loft([R(1.69, 0.205, mul(c, 0.8)), R(1.696, 0.207, c), R(1.712, 0.11, mul(c, 0.95)), R(1.713, 0.113, t), R(1.738, 0.108, t), R(1.739, 0.105, c), R(1.785, 0.093, mul(c, 1.05)), R(1.805, 0.06, mul(c, 1.1)), R(1.808, 0.01, mul(c, 1.1))], { sides: 26, cap1: true });
  else if (h.type === 'hood') M.loft([R(1.47, 0.115, mul(c, 0.7), -0.03), R(1.56, 0.115, mul(c, 0.85), -0.03), R(1.66, 0.118, c, -0.02), R(1.74, 0.1, mul(c, 1.05), -0.02), R(1.79, 0.06, mul(c, 1.1), -0.035), R(1.805, 0.01, mul(c, 1.1), -0.05)], { sides: 24, a0: 0.62, a1: 5.66 });
  else M.loft([R(1.69, 0.112, mul(t, 0.9)), R(1.69, 0.119, t), R(1.722, 0.117, t), R(1.723, 0.108, c), R(1.775, 0.1, mul(c, 1.05)), R(1.81, 0.066, mul(c, 1.1), -0.02), R(1.818, 0.01, mul(c, 1.1), -0.025)], { sides: 24, cap1: true });
}
