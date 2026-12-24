// The jeweller's bench: every shape a ring is built from. A design calls these on a Jewel; finish() turns the lot into one or two meshes with baked soft shadows.
// Axes: the ring lies in the XY plane, hole along z, seen from +z. The crest stands at the top (+y). The band's outer edge is radius 1.
import * as THREE from 'three';
import { rng, clamp, lerp, smooth, TAU } from '../../util.js';
import { S, P, V, ROW, U, materials, smithMaterials } from './substance.js';
export { S, P, V, ROW, smithMaterials, clamp, lerp, smooth, TAU };
export const PI = Math.PI, sin = Math.sin, cos = Math.cos, D2R = PI / 180;

const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _ax = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 1, 0), z: new THREE.Vector3(0, 0, 1) };
/** Chainable matrix. Each step happens in the space made by the steps before it. */
export class Mat extends THREE.Matrix4 {
  t(x, y = 0, z = 0) { return this.multiply(_m.makeTranslation(x, y, z)); }
  rx(a) { return this.multiply(_m.makeRotationX(a)); } ry(a) { return this.multiply(_m.makeRotationY(a)); } rz(a) { return this.multiply(_m.makeRotationZ(a)); }
  s(x, y = x, z = x) { return this.multiply(_m.makeScale(x, y, z)); }
  /** go to angle a (radians, 0 = right, PI/2 = top) at radius r; local y points outward */
  ring(a, r = 1, z = 0) { return this.rz(a - PI / 2).t(0, r, z); }
  c() { return new Mat().copy(this); }
}
export const M = () => new Mat();
export const at = (a, r, z) => M().ring(a, r, z);
export const deg = (d) => d * D2R;

const HEX = {}; export function rgb(c) { if (typeof c !== 'string') return c; return HEX[c] || (HEX[c] = [parseInt(c.slice(1, 3), 16) / 255, parseInt(c.slice(3, 5), 16) / 255, parseInt(c.slice(5, 7), 16) / 255]); }
export const mix = (a, b, t) => { a = rgb(a); b = rgb(b); return [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)]; };
export const shade = (c, k) => { c = rgb(c); return k > 1 ? mix(c, [1, 1, 1], k - 1) : [c[0] * k, c[1] * k, c[2] * k]; };
export const ramp = (list, t) => { const x = clamp(t) * (list.length - 1), i = Math.min(list.length - 2, Math.floor(x)); return mix(list[i], list[i + 1], x - i); };

/** Smooth curve through points; returns f(t) -> [x,y,z] */
export function curve(pts, closed = false) { const c = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(p[0], p[1], p[2] || 0)), closed, 'centripetal'); return (t) => { c.getPoint(closed ? t : clamp(t), _v); return [_v.x, _v.y, _v.z]; }; }
export const arc = (r, a0, a1, z = 0) => (t) => { const a = lerp(a0, a1, t); return [r * cos(a), r * sin(a), typeof z === 'function' ? z(t) : z]; };
/** Spiral: radius shrinks from r0 to r1 over turns, centred on (cx,cy) */
export const spiral = (cx, cy, r0, r1, a0, turns, z = 0) => (t) => { const r = r0 * Math.pow(r1 / r0, t), a = a0 + turns * TAU * t; return [cx + r * cos(a), cy + r * sin(a), typeof z === 'function' ? z(t) : z]; };
export const mapPath = (f, m) => (t) => { const p = f(t); _v.set(p[0], p[1], p[2]).applyMatrix4(m); return [_v.x, _v.y, _v.z]; };

export class Jewel {
  constructor({ stage = 3, detail = 1, seed = 1 } = {}) { this.stage = this.s = stage; this.q = detail; this.r = rng(seed); this.solid = mesh(); this.veil = mesh(); this.stack = [new Mat()]; this.spinNow = null; }
  rnd(a = 0, b = 1) { return a + (b - a) * this.r(); }
  /** pick by stage */
  st(a, b, c) { return [a, b, c][clamp(this.stage, 1, 3) - 1]; }
  seg(n, min = 3) { return Math.max(min, Math.round(n * this.q)); }
  /** everything built inside fn is moved by matrix m */
  in(m, fn) { this.stack.push(this.stack.at(-1).c().multiply(m)); fn(this); this.stack.pop(); return this; }
  /** build twice, once mirrored left/right. fn(side) side = 1 or -1 */
  mirror(fn) { const seed = this.r; let log = []; this.r = () => { const x = seed(); log.push(x); return x; }; fn(1); let i = 0; this.r = () => (i < log.length ? log[i++] : seed()); this.in(M().s(-1, 1, 1), () => fn(-1)); this.r = seed; return this; }
  /** n copies round the ring between two angles (a full turn by default) */
  around(n, r, fn, a0 = PI / 2, a1 = null) { for (let i = 0; i < n; i++) { const a = a1 === null ? a0 - (i / n) * TAU : n === 1 ? (a0 + a1) / 2 : lerp(a0, a1, i / (n - 1)); this.in(at(a, r), () => fn(i, a, n > 1 ? i / (n - 1) : 0.5)); } return this; }
  /** parts made in fn turn forever about an axis through a point (local space) */
  spin(axis, speed, piv, fn) { const m = this.stack.at(-1), p = new THREE.Vector3(...piv).applyMatrix4(m), a = new THREE.Vector3(...axis).transformDirection(m), old = this.spinNow; this.spinNow = { a, speed, p }; fn(this); this.spinNow = old; return this; }

  /** parts made in fn move by themselves: 'hover' (to and fro along the axis, amp in ring units), 'sway' (turns to and fro, amp in radians), 'drip' (falls along the axis again and again), 'lid' (shrinks along the axis towards piv and shuts now and then, amp 0..0.95), 'beat' (swells), 'orbit' (runs round the axis, amp = part of a full turn, then starts again; speed = rounds a second) */
  move(kind, axis, amp, speed, piv, fn) { const m = this.stack.at(-1), p = new THREE.Vector3(...piv).applyMatrix4(m), k = { hover: 2, sway: 3, drip: 4, lid: 5, beat: 6, orbit: 7 }[kind], a = new THREE.Vector3(...axis).transformDirection(m).multiplyScalar(k + clamp(amp * (k === 2 || k === 4 ? m.getMaxScaleOnAxis() : 1), 0, 0.95)), old = this.spinNow; this.spinNow = { a, speed, p }; fn(this); this.spinNow = old; return this; }

  // ---- raw surfaces ----
  /** grid of points f(u,v) -> [x,y,z], u and v 0..1. o: substance s, colour c, wrapU, wrapV, uvS [su,sv], uvO, flip */
  grid(nu, nv, f, o = {}) {
    const s = sub(o), G = s.veil ? this.veil : this.solid, b = G.count, m = this.stack.at(-1), flip = (m.determinant() < 0) !== !!o.flip, row = nv + 1, P0 = G.p, us = o.uvS?.[0] ?? 1, vs = o.uvS?.[1] ?? 1, vo = o.uvO ?? 0, seed = Math.floor(this.r() * 255), n0 = P0.length;
    for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) { const u = i / nu, v = j / nv, p = f(u, v); _v.set(p[0], p[1], p[2]).applyMatrix4(m); P0.push(_v.x, _v.y, _v.z); const uv = o.uv ? o.uv(u, v) : null; G.t.push(uv ? uv[0] : u * us, uv ? uv[1] : v * vs + vo); paint(G, s, o, u, v, seed, this.spinNow); }
    for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const a = b + i * row + j, c = a + row; if (flip) G.i.push(a, c, a + 1, a + 1, c, c + 1); else G.i.push(a, a + 1, c, a + 1, c + 1, c); }
    G.count += (nu + 1) * row; normals(G, b, G.count, n0, nu, nv, o, flip); return this;
  }
  /** thin sheet seen from both sides: wings, fins, ribbons */
  sheet(nu, nv, f, o = {}) { const n = o.exact ? nu : this.seg(nu, 2), m = o.exact ? nv : this.seg(nv, 2); this.grid(n, m, f, o); if (!(o.s || S.plain).veil) this.grid(n, m, f, { ...o, flip: !o.flip, ...(o.back ? { c: o.back } : null) }); return this; }
  /** flat-faced polygons: faces = list of point lists (anticlockwise seen from outside) */
  facets(faces, o = {}) {
    const s = sub(o), G = s.veil ? this.veil : this.solid, m = this.stack.at(-1), flip = m.determinant() < 0, seed = Math.floor(this.r() * 255), A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3();
    for (const f of faces) { const b = G.count, k = f.length; for (const p of f) { _v.set(p[0], p[1], p[2]).applyMatrix4(m); G.p.push(_v.x, _v.y, _v.z); G.t.push(p[0], p[1]); paint(G, s, o, p[3] ?? 0.5, p[4] ?? 0.5, seed, this.spinNow); } const q = b * 3; A.fromArray(G.p, q); B.fromArray(G.p, q + 3); C.fromArray(G.p, q + 6); B.sub(A); C.sub(A); B.cross(C); if (B.lengthSq() < 1e-14 && k > 3) { B.fromArray(G.p, q + 6).sub(A); C.fromArray(G.p, q + 9).sub(A); B.cross(C); } B.normalize(); if (flip) B.negate(); for (let i = 0; i < k; i++) G.n.push(B.x, B.y, B.z); for (let i = 1; i < k - 1; i++) flip ? G.i.push(b, b + i + 1, b + i) : G.i.push(b, b + i, b + i + 1); G.count += k; }
    return this;
  }
  /** any three.js geometry; creases sharper than `crease` radians stay sharp */
  geo(g, o = {}) {
    let q = g.index ? g.toNonIndexed() : g; const p = q.attributes.position, tris = p.count / 3, crease = cos(o.crease ?? 0.7), fn = [], map = new Map(), key = (i) => `${Math.round(p.getX(i) * 4e3)},${Math.round(p.getY(i) * 4e3)},${Math.round(p.getZ(i) * 4e3)}`, A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3();
    for (let t = 0; t < tris; t++) { A.fromBufferAttribute(p, t * 3); B.fromBufferAttribute(p, t * 3 + 1).sub(A); C.fromBufferAttribute(p, t * 3 + 2).sub(A); B.cross(C); const ar = B.length(); fn.push(ar ? [B.x / ar, B.y / ar, B.z / ar, ar] : [0, 0, 1, 0]); for (let k = 0; k < 3; k++) { const h = key(t * 3 + k); if (!map.has(h)) map.set(h, []); map.get(h).push(t); } }
    const s = sub(o), G = s.veil ? this.veil : this.solid, m = this.stack.at(-1), nm = new THREE.Matrix3().getNormalMatrix(m), flip = m.determinant() < 0, seed = Math.floor(this.r() * 255), b = G.count; g.computeBoundingBox(); const bb = g.boundingBox, sx = bb.max.x - bb.min.x || 1, sy = bb.max.y - bb.min.y || 1;
    for (let t = 0; t < tris; t++) for (let k = 0; k < 3; k++) { const i = t * 3 + k, me = fn[t]; let x = 0, y = 0, z = 0; for (const j of map.get(key(i))) { const f = fn[j]; if (f[0] * me[0] + f[1] * me[1] + f[2] * me[2] >= crease) { x += f[0] * f[3]; y += f[1] * f[3]; z += f[2] * f[3]; } } _v.set(x, y, z).applyMatrix3(nm).normalize(); G.n.push(_v.x, _v.y, _v.z); _v.fromBufferAttribute(p, i); const u = (_v.y - bb.min.y) / sy, v = (_v.x - bb.min.x) / sx; _v.applyMatrix4(m); G.p.push(_v.x, _v.y, _v.z); G.t.push(o.uvS ? u * o.uvS[0] : u, o.uvS ? v * o.uvS[1] : v * 2 - 1); paint(G, s, o, u, v, seed, this.spinNow); }
    for (let t = 0; t < tris; t++) { const a = b + t * 3; flip ? G.i.push(a, a + 2, a + 1) : G.i.push(a, a + 1, a + 2); } G.count += tris * 3; if (q !== g) q.dispose(); g.dispose(); return this;
  }

  // ---- bench shapes ----
  /** A body swept along a path f(t). r: thickness number or r(t). flat: height of the section compared with its width. sec: 'round' | 'lens' | 'box' | fn(a,t)->[x,y]. */
  tube(f, o = {}) {
    const n = this.seg(o.n || 28, 4), k = this.seg(o.k || 10, 4), rf = typeof o.r === 'function' ? o.r : () => o.r ?? 0.05, fl = typeof o.flat === 'function' ? o.flat : () => o.flat ?? 1, tw = typeof o.twist === 'function' ? o.twist : (t) => (o.twist || 0) * t, pts = [], T = [], N = [], B = [], closed = !!o.closed;
    for (let i = 0; i <= n; i++) pts.push(new THREE.Vector3(...f(i / n)));
    for (let i = 0; i <= n; i++) { const a = pts[i === 0 ? (closed ? n - 1 : 0) : i - 1], b = pts[i === n ? (closed ? 1 : n) : i + 1]; T.push(new THREE.Vector3().subVectors(b, a).normalize()); }
    let len = 0; const L = [0]; for (let i = 1; i <= n; i++) { len += pts[i].distanceTo(pts[i - 1]); L.push(len); }
    // start frame: normal lies toward `up` (default +z so flat things face the viewer)
    const up = new THREE.Vector3(...(o.up || [0, 0, 1])); let nn = up.clone().addScaledVector(T[0], -up.dot(T[0])); if (nn.lengthSq() < 1e-6) nn.set(0, 1, 0).addScaledVector(T[0], -T[0].y); nn.normalize();
    for (let i = 0; i <= n; i++) { if (o.fixed) { nn = up.clone().addScaledVector(T[i], -up.dot(T[i])).normalize(); } else if (i) { _q.setFromUnitVectors(T[i - 1], T[i]); nn = nn.clone().applyQuaternion(_q); nn.addScaledVector(T[i], -nn.dot(T[i])).normalize(); } N.push(nn); B.push(new THREE.Vector3().crossVectors(T[i], nn)); }
    const sec = SEC[o.sec] || (typeof o.sec === 'function' ? o.sec : SEC.round), cap = o.cap ?? 0.5, aspect = Math.max(1, Math.round(len / (TAU * (o.r0 ?? rf(0.4)) + 1e-4)));
    return this.grid(n, k, (u, v) => { const i = Math.round(u * n), a = v * TAU, t = closed ? u : u; let r = rf(t); const F = fl(t); if (!closed && cap) { const e = Math.min(L[i], len - L[i]), c = r * cap; if (e < c) r *= Math.sqrt(Math.max(0, 1 - (1 - e / c) ** 2)); } const q = sec(a, t), w = tw(t), x = q[0] * r, y = q[1] * r * F, X = x * cos(w) - y * sin(w), Y = x * sin(w) + y * cos(w), p = pts[i], b = B[i], m = N[i]; return [p.x + b.x * X + m.x * Y, p.y + b.y * X + m.y * Y, p.z + b.z * X + m.z * Y]; }, { flip: true, wrapV: true, wrapU: closed, uvS: [len, 1], ...(o.p === P.SCALE || o.s?.p === P.SCALE || o.s?.p === P.PLUME || o.scales ? { uvS: [len / (o.cell || 0.06), o.around || 8] } : null), ...(o.uvU ? { uvS: [o.uvU === true ? 1 : o.uvU, 1] } : null), ...o, _asp: aspect });
  }
  /** The shank: cross-section w wide (along the finger, z), t thick, swept round the hole. R, w, t may be functions of the angle. e engraves the outer face, rep = how many times the pattern repeats. */
  band(o = {}) {
    const F = (x, d) => (typeof x === 'function' ? x : () => x ?? d), R = F(o.R, 0.9), w = F(o.w, 0.16), t = F(o.t, 0.1), n = this.seg(o.n || 72, 24), k = this.seg(o.k || 16, 8), dome = o.dome ?? 0.35, d = o.disp, a0 = o.a0 ?? 0, a1 = o.a1 ?? TAU, full = Math.abs(a1 - a0 - TAU) < 1e-6, ex = o.sq ?? 3.2, face = o.face || 'front', rep = o.rep || Math.max(1, Math.round(5.6 / (16 * 2.1 * (face === 'front' ? t(0) : w(0)) * 1.05)));
    return this.grid(n, k, (u, v) => { const a = lerp(a0, a1, u), s = v * TAU, c = cos(s), q = sin(s), W = w(a) * (full ? 1 : cap2(u, o.tip ?? 0.04)), H = t(a) * (full ? 1 : cap2(u, o.tip ?? 0.04)); let z = Math.sign(c) * Math.pow(Math.abs(c), 2 / ex) * W, y = Math.sign(q) * Math.pow(Math.abs(q), 2 / ex) * H; if (y > 0) y += (1 - (z / W) ** 2 || 0) * dome * H; let r = R(a) + y; if (d) r += d(a, z / (W || 1), y > 0 ? 1 : 0); return [r * cos(a), r * sin(a), z + (o.z ? F(o.z)(a) : 0)]; }, { wrapU: full, wrapV: true, ...o, uv: o.scales ? (u, v) => [u * (o.rep || 40), v * (o.around || 8)] : o.woodish ? (u, v) => [u * 5, v] : (u, v) => { const z = Math.sign(cos(v * TAU)) * Math.pow(Math.abs(cos(v * TAU)), 2 / ex); if (face === 'front') return [u * rep, Math.sign(sin(v * TAU)) * Math.pow(Math.abs(sin(v * TAU)), 2 / ex) * 0.6 + 0.5]; return [u * rep, v < 0.5 ? z * 0.6 + 0.5 : -1]; } });
  }
  /** A leaf-shaped plate pointing +y: petals, feathers, scales, fins, flames, leaves. prof(u) width along its length, bend curls it toward +z, sweep leans it sideways (+x), curl cups it. */
  blade(o = {}) {
    const L = o.L || 0.4, W = o.W || 0.08, T = o.T ?? 0.018, prof = PROF[o.prof] || (typeof o.prof === 'function' ? o.prof : PROF.leaf), bend = o.bend || 0, sweep = o.sweep || 0, curl = o.curl || 0, tw = o.twist || 0, ridge = o.ridge ?? 0.5, n = this.seg(o.n || 9, 4), k = this.seg(o.k || 8, 6), edge = o.edge, X = [0], Y = [0], Z = [0]; let bx = 0, bz = 0; const m = 40, bp = o.bendP || 1; for (let i = 1; i <= m; i++) { const u = i / m; bz = bend * Math.pow(u, bp); bx = sweep * Math.pow(u, o.sweepP || 1); const st = L / m; X.push(X[i - 1] + sin(bx) * st * cos(bz)); Y.push(Y[i - 1] + cos(bx) * cos(bz) * st); Z.push(Z[i - 1] + sin(bz) * st); }
    return this.grid(n, k, (u, v) => { const g = u * m, i = Math.min(m - 1, Math.floor(g)), f = g - i, px = lerp(X[i], X[i + 1], f), py = lerp(Y[i], Y[i + 1], f), pz = lerp(Z[i], Z[i + 1], f), a = v * TAU, c = cos(a), s = sin(a), pw = Math.max(0, prof(u)), side = o.shift ? o.shift(u) * W : 0; let x = W * pw * c + side, z = T * (0.35 + 0.65 * Math.min(1, pw * 1.5)) * (pw > 0.001 ? 1 : 0) * (s > 0 ? s * (1 + ridge * (1 - Math.abs(c)) * 1.6) : s) + curl * W * c * c * pw * pw; if (edge) z += edge(u, c) * W; const w = tw * u; const xx = x * cos(w) - z * sin(w), zz = x * sin(w) + z * cos(w), A = sweep * Math.pow(u, o.sweepP || 1), Bn = bend * Math.pow(u, bp); return [px + xx * cos(A), py - xx * sin(A) - zz * sin(Bn), pz + zz * cos(Bn)]; }, { flip: true, wrapV: true, ...o, uv: (u, v) => [u, cos(v * TAU)] });
  }
  /** Turned on a lathe about local y. pts: [[r,y],...] from bottom to top; corners sharper than 35 degrees stay crisp. */
  lathe(pts, o = {}) {
    const n = this.seg(o.n || 20, 6), runs = [[pts[0]]]; for (let i = 1; i < pts.length; i++) { runs.at(-1).push(pts[i]); if (i < pts.length - 1) { const a = Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]), b = Math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0]); let d = Math.abs(a - b); if (d > PI) d = TAU - d; if (d > (o.crease ?? 0.6)) runs.push([pts[i]]); } }
    const y0 = pts[0][1], y1 = pts.at(-1)[1] - y0 || 1, mod = o.mod; for (const q of runs) { const k = q.length - 1; this.grid(k, n, (u, v) => { const p = q[Math.round(u * k)], a = v * TAU, r = p[0] * (mod ? mod(a, (p[1] - y0) / y1) : 1); return [r * sin(a), p[1], r * cos(a)]; }, { wrapV: true, ...o, c: typeof o.c === 'function' ? o.c : Array.isArray(o.c) && typeof o.c[0] === 'string' ? (u) => ramp(o.c, (q[Math.round(u * k)][1] - y0) / y1) : o.c, uv: (u, v) => [((q[Math.round(u * k)][1] - y0)) * (o.uvK || 3), v] }); } return this;
  }
  ball(r, o = {}) { const n = this.seg(o.n || 10, 5), k = this.seg(o.k || 14, 6), [a, b, c] = Array.isArray(r) ? r : [r, r, r], d = o.disp; return this.grid(n, k, (u, v) => { const p = u * PI, q = v * TAU, s = sin(p), x = s * sin(q), y = -cos(p), z = s * cos(q), e = d ? 1 + d(x, y, z) : 1; return [x * a * e, y * b * e, z * c * e]; }, { wrapV: true, ...o }); }
  /** soft-edged rock with a few flat chiselled faces */
  boulder(r, o = {}) { const g = new THREE.IcosahedronGeometry(1, o.lod ?? 3), p = g.attributes.position, cuts = [], n = o.cuts ?? 9, [a, b, c] = Array.isArray(r) ? r : [r, r, r]; for (let i = 0; i < n; i++) { const v = new THREE.Vector3(this.rnd(-1, 1), this.rnd(-1, 1), this.rnd(-1, 1)).normalize(); cuts.push([v, this.rnd(0.62, 0.86)]); } for (let i = 0; i < p.count; i++) { _v.fromBufferAttribute(p, i); for (const [q, d] of cuts) { const e = _v.dot(q) - d; if (e > 0) _v.addScaledVector(q, -e * 0.94); } p.setXYZ(i, _v.x * a, _v.y * b, _v.z * c); } return this.geo(g, { crease: 0.5, ...o }); }
  /** flat outline cut from plate with rounded edges. pts: [[x,y],...] or a THREE.Shape; faces +z */
  plate(pts, o = {}) { let sh = pts; if (Array.isArray(pts)) { sh = new THREE.Shape(pts.map((p) => new THREE.Vector2(p[0], p[1]))); } for (const h of o.holes || []) sh.holes.push(Array.isArray(h) ? new THREE.Path(h.map((p) => new THREE.Vector2(p[0], p[1]))) : h); const b = o.bevel ?? 0.012, d = o.depth ?? 0.04, g = new THREE.ExtrudeGeometry(sh, { depth: Math.max(0.001, d - 2 * b), bevelEnabled: b > 0, bevelSize: b, bevelThickness: b, bevelOffset: -b * 0.6, bevelSegments: this.q < 0.8 ? 1 : 2, curveSegments: o.seg || 10 }); g.translate(0, 0, -d / 2 + b); if (o.warp) { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const q = o.warp(p.getX(i), p.getY(i), p.getZ(i)); p.setXYZ(i, q[0], q[1], q[2]); } } return this.geo(g, { crease: 0.6, ...o }); }

  // ---- stones ----
  /** cut stone, table facing +z. cut: round, step, pear, marquise, hex. h = depth compared with radius */
  gem(r, o = {}) {
    const cut = o.cut || 'round', N = o.n || { round: 10, step: 8, pear: 11, marquise: 10, hex: 6, tri: 3 }[cut] || 10, out = (a) => { const c = cos(a), s = sin(a); if (cut === 'step') { const p = 8, d = Math.pow(Math.abs(c) ** p + Math.abs(s) ** p, -1 / p) * 0.9; return [c * d * (o.wide || 0.75), s * d]; } if (cut === 'pear') return [c * 0.78 * (1 - 0.34 * s), s * (s > 0 ? 1.3 : 0.85)]; if (cut === 'marquise') return [Math.sign(c) * Math.pow(Math.abs(c), 1.35) * 0.56, s * 1.2]; return [c, s]; };
    const h = (o.h ?? 0.55) * r, ring = (k, z, off) => Array.from({ length: N }, (_, i) => { const a = ((i + off) / N) * TAU + PI / 2 + (cut === 'step' ? PI / 8 : 0), p = out(a); return [p[0] * k * r, p[1] * k * r, z]; }), tb = ring(0.56, h * 0.62, 0.5), md = ring(0.84, h * 0.36, 0), gd = ring(1, 0, 0.5), lo = ring(0.55, -h * 0.55, 0), bot = [0, 0, -h], F = [tb]; const nx = (i) => (i + 1) % N;
    for (let i = 0; i < N; i++) { F.push([tb[i], md[i], md[nx(i)]].reverse().reverse(), [tb[nx(i)], tb[i], md[nx(i)]], [md[i], gd[i], md[nx(i)]], [md[nx(i)], gd[i], gd[nx(i)]], [gd[nx(i)], gd[i], lo[nx(i)]], [lo[i], bot, lo[nx(i)]], [gd[i], lo[i], lo[nx(i)]]); }
    return this.facets(orient(F, [0, 0, 0]), { s: S.gem, ...o });
  }
  /** natural pointed crystal growing along +y */
  shard(h, r, o = {}) { const n = o.sides || 6, tip = o.tip ?? 0.32, lean = o.lean || 0, j = Array.from({ length: n }, () => this.rnd(0.78, 1.15)), base = [], top = [], F = [], ph = this.rnd(0, 1), tx = this.rnd(-0.3, 0.3) * r + lean * h, tz = this.rnd(-0.25, 0.25) * r, fl = o.flat ?? 1; for (let i = 0; i < n; i++) { const a = ((i + ph) / n) * TAU, x = cos(a) * r * j[i], z = sin(a) * r * j[i] * fl; base.push([x * (o.foot ?? 0.8), 0, z * (o.foot ?? 0.8), 0]); const k = 1 - tip + this.rnd(-0.07, 0.07); top.push([x * (o.neck ?? 0.86) + lean * h * k, h * k, z * (o.neck ?? 0.86), k]); } const p = [tx, h, tz, 1]; for (let i = 0; i < n; i++) { const q = (i + 1) % n; F.push([base[i], base[q], top[q], top[i]], [top[i], top[q], p]); } F.push(base); return this.facets(orient(F, [lean * h * 0.5, h * 0.45, 0]), { s: S.ice, ...o }); }
  /** domed stone in a rim, facing +z. rays: small claws round it */
  cab(r, o = {}) { const rim = o.rim ?? 0.14, sx = o.sx ?? 1, sy = o.sy ?? 1; this.in(M().s(sx, sy, 1), () => { this.in(M().rx(PI / 2), () => { this.lathe([[r * 0.9, -r * 0.3], [r * (1 + rim), -r * 0.24], [r * (1 + rim), r * 0.02], [r * (1 + rim * 0.55), r * 0.13], [r * 0.97, r * 0.05]], { s: o.set || S.gold, n: o.n || 18 }); }); this.ball([r, r, r * (o.dome ?? 0.6)], { s: S.enamel, n: 8, k: 14, ...o, set: null }); }); if (o.claws) for (let i = 0; i < o.claws; i++) { const a = ((i + 0.5) / o.claws) * TAU; this.tube((t) => [cos(a) * sx * r * lerp(1.18, 0.78, t * t), sin(a) * sy * r * lerp(1.18, 0.78, t * t), r * lerp(-0.3, 0.62, sin(t * PI * 0.5))], { r: (t) => r * 0.11 * (1 - t * 0.35), n: 6, k: 6, s: o.set || S.gold }); } return this; }
  /** gem held by claws, facing +z */
  set(r, o = {}) { const n = o.claws ?? 4, m = o.set || S.gold; this.gem(r, o); this.in(M().rx(PI / 2), () => this.lathe([[r * 0.45, -r * 0.62], [r * 0.9, -r * 0.2], [r * 1.02, -r * 0.05], [r * 0.93, -r * 0.02]], { s: m, n: 14 })); for (let i = 0; i < n; i++) { const a = ((i + 0.5) / n) * TAU; this.tube((t) => [cos(a) * r * lerp(0.7, 1.08, sin(t * 2.2)) , sin(a) * r * lerp(0.7, 1.08, sin(t * 2.2)), r * lerp(-0.5, 0.34, t)], { r: r * 0.1, n: 5, k: 5, s: m, cap: 1 }); } return this; }
  bead(p, r, o = {}) { return this.in(M().t(...p), () => this.ball(r, { n: 7, k: 10, ...o })); }
  /** animal eye: glossy gem with a slit or round pupil and a lid; looks along +z */
  eye(r, o = {}) { const c = o.c || '#ffd23a', pu = o.pupil ?? 0.45, slit = o.slit || 0; this.ball([r, r, r * 0.8], { s: S.enamel, v: 0, n: 12, k: 18, c: (u, v) => { const p = u * PI, q = v * TAU, x = sin(p) * sin(q), y = -cos(p), z = sin(p) * cos(q); if (z < 0) return c; const d = Math.hypot(x / (slit ? slit : 1), y); if (d < pu) return o.dark || '#07060c'; const e = (Math.hypot(x, y) - 0.2) / 0.8; return mix(shade(c, 1.12), shade(c, 0.4), clamp(e) ** 1.6); }, g: o.g ?? 0.25, r: 0.05 }); this.bead([-r * 0.28, r * 0.34, r * 0.72], r * 0.13, { s: S.lamp, c: '#ffffff', g: 0.5, n: 5, k: 6 }); if (o.lid) this.in(M().rx(-(o.lidTilt ?? 0.5)), () => this.grid(6, 12, (u, v) => { const p = u * PI * 0.5, q = lerp(-PI, PI, v), R = r * 1.1; return [R * sin(p) * sin(q), R * cos(p) * 1.02, R * 0.86 * sin(p) * cos(q)]; }, { s: o.lid, c: o.lidC, flip: true })); return this; }

  // ---- light and air ----
  flare(p, size, o = {}) { const s = { ...S.flare, ...o }, G = this.veil, m = this.stack.at(-1), b = G.count, k = clamp(size * m.getMaxScaleOnAxis() * 64, 1, 255); _v.set(...p).applyMatrix4(m); const x = _v.x, y = _v.y, z = _v.z; for (const [a, c] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { G.p.push(x, y, z); G.n.push(a, c, 0); G.t.push(a, c); paint(G, { ...s, f: k }, { c: o.c }, 0, 0, Math.floor(this.r() * 255), this.spinNow, k); } G.i.push(b, b + 1, b + 2, b, b + 2, b + 3); G.count += 4; return this; }
  flame(L, W, o = {}) { return this.blade({ L, W, T: W * 0.55, prof: 'flame', s: S.flame, n: 9, k: 8, bend: 0, ridge: 0, ...o }); }
  /** jagged spark along a path */
  bolt(f, o = {}) { const n = o.n || 9, amp = o.amp ?? 0.05, P0 = []; for (let i = 0; i <= n; i++) { const p = f(i / n), e = sin((i / n) * PI) ** 0.4; P0.push([p[0] + this.rnd(-amp, amp) * e, p[1] + this.rnd(-amp, amp) * e, p[2] + this.rnd(-amp, amp) * 0.7 * e]); } const g = (t) => { const x = t * n, i = Math.min(n - 1, Math.floor(x)), k = x - i; return [lerp(P0[i][0], P0[i + 1][0], k), lerp(P0[i][1], P0[i + 1][1], k), lerp(P0[i][2], P0[i + 1][2], k)]; }; this.tube(g, { r: o.r ?? 0.012, n: n * 2, k: 6, s: S.arc, ...o }); if (o.core !== false) this.tube(g, { r: (o.r ?? 0.012) * 0.45, n: n * 2, k: 4, s: S.lamp, c: '#ffffff', g: 1 }); return this; }
  ray(L, W, o = {}) { return this.grid(3, 2, (u, v) => [(v - 0.5) * 2 * W * lerp(0.35, 1, u), u * L, 0], { s: S.ray, ...o, uv: (u, v) => [u, v * 2 - 1] }); }
  halo(r, w, o = {}) { return this.grid(this.seg(o.n || 40, 12), 2, (u, v) => { const a = u * TAU, q = r + (v - 0.5) * 2 * w; return [q * cos(a), q * sin(a), o.z || 0]; }, { s: S.ray, wrapU: true, ...o, uv: (u, v) => [0, v * 2 - 1] }); }
  puff(r, o = {}) { const d = this.rnd(0, 9); return this.ball(r, { n: 9, k: 12, s: S.cloud, disp: (x, y, z) => 0.09 * sin(x * 5 + d) * sin(y * 6 + d) + 0.05 * sin(z * 9 + x * 7), ...o }); }

  /** sculpted soft shape: a list of ellipsoids and limbs melted together. parts: {p, r|[rx,ry,rz], q (z rotation) | a,b,r0,r1, k blend, c colour, cut} */
  sculpt(parts, o = {}) {
    const N = Math.round((o.res || 30) * (this.q < 0.8 ? 0.8 : 1)), lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9], K = o.k ?? 0.05, prims = parts.map((e) => { const q = { ...e, col: rgb(e.c || o.c || '#888888'), k: e.k ?? K }; if (e.a) { q.mx = Math.max(e.r0, e.r1 ?? e.r0); for (let i = 0; i < 3; i++) { if (!e.cut) { lo[i] = Math.min(lo[i], Math.min(e.a[i], e.b[i]) - q.mx); hi[i] = Math.max(hi[i], Math.max(e.a[i], e.b[i]) + q.mx); } } q.d = [e.b[0] - e.a[0], e.b[1] - e.a[1], e.b[2] - e.a[2]]; q.dd = q.d[0] ** 2 + q.d[1] ** 2 + q.d[2] ** 2; q.r1 = e.r1 ?? e.r0; } else { q.r = Array.isArray(e.r) ? e.r : [e.r, e.r, e.r]; q.mx = Math.max(...q.r); q.inv = new THREE.Matrix3().setFromMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...(e.rot || [0, 0, 0]))).invert()).elements; q.mr = Math.min(...q.r); for (let i = 0; i < 3; i++) if (!e.cut) { lo[i] = Math.min(lo[i], e.p[i] - (e.rot ? q.mx : q.r[i])); hi[i] = Math.max(hi[i], e.p[i] + (e.rot ? q.mx : q.r[i])); } } return q; });
    const pad = 0.06 * Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) + K * 0.3; for (let i = 0; i < 3; i++) { lo[i] -= pad; hi[i] += pad; } const h = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / N, nx = Math.ceil((hi[0] - lo[0]) / h) + 1, ny = Math.ceil((hi[1] - lo[1]) / h) + 1, nz = Math.ceil((hi[2] - lo[2]) / h) + 1;
    const one = (e, x, y, z) => { if (e.a) { const px = x - e.a[0], py = y - e.a[1], pz = z - e.a[2], t = clamp((px * e.d[0] + py * e.d[1] + pz * e.d[2]) / e.dd), a = px - e.d[0] * t, b = py - e.d[1] * t, c = pz - e.d[2] * t; return Math.sqrt(a * a + b * b + c * c) - lerp(e.r0, e.r1, t); } let px = x - e.p[0], py = y - e.p[1], pz = z - e.p[2]; if (e.rot) { const m = e.inv, a = m[0] * px + m[3] * py + m[6] * pz, b = m[1] * px + m[4] * py + m[7] * pz, c = m[2] * px + m[5] * py + m[8] * pz; px = a; py = b; pz = c; } const a = px / e.r[0], b = py / e.r[1], c = pz / e.r[2], k0 = Math.sqrt(a * a + b * b + c * c); if (k0 < 1e-5) return -e.mr; const d = a / e.r[0], g = b / e.r[1], f = c / e.r[2]; return k0 * (k0 - 1) / Math.sqrt(d * d + g * g + f * f); };
    const field = (x, y, z) => { let d = 1e3; for (const e of prims) { const q = one(e, x, y, z), k = e.k; if (e.cut) { const w = Math.max(k - Math.abs(-q - d), 0) / k; d = Math.max(d, -q) + w * w * k * 0.25; } else { const w = Math.max(k - Math.abs(q - d), 0) / k; d = Math.min(d, q) - w * w * k * 0.25; } } return o.carve ? d + o.carve(x, y, z) : d; };
    const colour = (x, y, z) => { let a = 0, r = 0, g = 0, b = 0; for (const e of prims) { if (e.cut && !e.c) continue; const w = Math.exp(-Math.max(e.cut ? Math.abs(one(e, x, y, z)) : one(e, x, y, z), 0) * (o.colK || 60)) * (e.cw ?? 1) + 1e-7; a += w; r += e.col[0] * w; g += e.col[1] * w; b += e.col[2] * w; } return [r / a, g / a, b / a]; };
    this.field = field; const F = new Float32Array(nx * ny * nz), I = (i, j, k) => (k * ny + j) * nx + i; for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) F[I(i, j, k)] = field(lo[0] + i * h, lo[1] + j * h, lo[2] + k * h);
    const s = sub(o), G = s.veil ? this.veil : this.solid, m = this.stack.at(-1), nm = new THREE.Matrix3().getNormalMatrix(m), flip = m.determinant() < 0, id = new Int32Array(F.length).fill(-1), seed = Math.floor(this.r() * 255), e = h * 0.7;
    for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
      let sx = 0, sy = 0, sz = 0, c = 0; for (const [a, b] of EDGE) { const p = F[I(i + (a & 1), j + ((a >> 1) & 1), k + (a >> 2))], q = F[I(i + (b & 1), j + ((b >> 1) & 1), k + (b >> 2))]; if (p < 0 !== q < 0) { const t = p / (p - q); sx += lerp(a & 1, b & 1, t); sy += lerp((a >> 1) & 1, (b >> 1) & 1, t); sz += lerp(a >> 2, b >> 2, t); c++; } } if (!c) continue;
      let x = lo[0] + (i + sx / c) * h, y = lo[1] + (j + sy / c) * h, z = lo[2] + (k + sz / c) * h; let gx, gy, gz; for (let it = 0; it < 2; it++) { const d = field(x, y, z); gx = field(x + e, y, z) - field(x - e, y, z); gy = field(x, y + e, z) - field(x, y - e, z); gz = field(x, y, z + e) - field(x, y, z - e); const l = Math.hypot(gx, gy, gz) || 1; gx /= l; gy /= l; gz /= l; const mv = clamp(d, -h * 0.5, h * 0.5) * 0.8; x -= gx * mv; y -= gy * mv; z -= gz * mv; }
      id[I(i, j, k)] = G.count; const col = colour(x, y, z); _v.set(x, y, z).applyMatrix4(m); G.p.push(_v.x, _v.y, _v.z); _v.set(gx, gy, gz).applyMatrix3(nm).normalize(); G.n.push(_v.x, _v.y, _v.z); const uv = o.uvF ? o.uvF(x, y, z) : [x * 3, y * 3]; G.t.push(uv[0], uv[1]); paint(G, s, { ...o, c: col }, 0, 0, seed, this.spinNow); G.count++;
    }
    const quad = (a, b, c, d, fl) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; if (fl !== flip) G.i.push(a, c, b, a, d, c); else G.i.push(a, b, c, a, c, d); };
    for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) { const a = F[I(i, j, k)] < 0; if (a !== F[I(i + 1, j, k)] < 0) quad(id[I(i, j - 1, k - 1)], id[I(i, j, k - 1)], id[I(i, j, k)], id[I(i, j - 1, k)], !a); if (a !== F[I(i, j + 1, k)] < 0) quad(id[I(i - 1, j, k - 1)], id[I(i - 1, j, k)], id[I(i, j, k)], id[I(i, j, k - 1)], !a); if (a !== F[I(i, j, k + 1)] < 0) quad(id[I(i - 1, j - 1, k)], id[I(i, j - 1, k)], id[I(i, j, k)], id[I(i - 1, j, k)], !a); }
    return this;
  }

  /** where a straight line from outside meets the last sculpted shape: from point p going along direction d */
  hit(p, d, max = 2) { let t = 0; for (let i = 0; i < 60 && t < max; i++) { const e = this.field(p[0] + d[0] * t, p[1] + d[1] * t, p[2] + d[2] * t); if (e < 0.0008) break; t += Math.max(0.0008, e * 0.8); } return [p[0] + d[0] * t, p[1] + d[1] * t, p[2] + d[2] * t]; }

  finish() { const out = {}; if (this.solid.count) { shadeAO(this.solid); out.solid = pack(this.solid); } if (this.veil.count) out.veil = pack(this.veil); out.tris = (this.solid.i.length + this.veil.i.length) / 3; this.solid = this.veil = null; return out; }
}

const EDGE = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
const cap2 = (u, e) => { const d = Math.min(u, 1 - u); return d < e ? Math.sqrt(1 - (1 - d / e) ** 2) : 1; };
const SEC = { round: (a) => [cos(a), sin(a)], lens: (a) => [cos(a), sin(a) * (0.35 + 0.65 * Math.abs(sin(a)))], box: (a) => { const c = cos(a), s = sin(a), d = Math.pow(c ** 6 + s ** 6, -1 / 6); return [c * d, s * d]; }, drop: (a) => [cos(a), sin(a) * (1 - 0.45 * cos(a))], keel: (a) => [cos(a), sin(a) > 0 ? (1 - Math.abs(cos(a))) ** 0.8 : sin(a)], tri: (a) => { const k = TAU / 3, b = ((a % k) + k) % k - k / 2, d = cos(k / 2) / cos(b); return [cos(a) * lerp(1, d * 1.6, 0.6), sin(a) * lerp(1, d * 1.6, 0.6)]; } };
export const PROF = {
  leaf: (u) => Math.pow(sin(Math.pow(u, 0.72) * PI), 0.85) * (1 - 0.15 * u) + (u < 0.05 ? 0.12 : 0), petal: (u) => Math.pow(Math.max(0, sin(Math.pow(u, 1.5) * PI * 0.94 + 0.12)), 0.6) * (u >= 1 ? 0 : 1), round: (u) => Math.sqrt(Math.max(0, 1 - (2 * u - 1) ** 2)), feather: (u) => (0.25 + 0.75 * smooth(0, 0.3, u)) * Math.sqrt(Math.max(0, 1 - Math.pow(u, 5))), blade: (u) => (0.55 + 0.45 * smooth(0, 0.25, u)) * Math.pow(Math.max(0, 1 - u), 0.6) * 1.25, thorn: (u) => Math.pow(1 - u, 0.85), flame: (u) => Math.pow(Math.max(0, sin(Math.pow(u, 0.55) * PI)), 1.1) + (u < 0.02 ? 0.1 : 0), scale: (u) => (u < 0.55 ? 0.8 + 0.2 * smooth(0, 0.4, u) : Math.sqrt(Math.max(0, 1 - ((u - 0.55) / 0.45) ** 2))), fan: (u) => (0.12 + 0.88 * Math.pow(u, 0.85)) * (u > 0.9 ? Math.sqrt(Math.max(0, 1 - ((u - 0.9) / 0.1) ** 2)) : 1), spear: (u) => (u < 0.28 ? 0.35 + 0.65 * smooth(0, 0.28, u) : Math.pow(1 - (u - 0.28) / 0.72, 0.8)), strap: (u) => Math.min(1, Math.sqrt(Math.max(0, u / 0.08))) * Math.sqrt(Math.max(0, 1 - Math.max(0, (u - 0.86) / 0.14) ** 2)), heart: (u) => (u < 0.7 ? 0.05 + 0.95 * Math.pow(u / 0.7, 0.8) : Math.sqrt(Math.max(0, 1 - ((u - 0.7) / 0.3) ** 2))) };

function mesh() { return { p: [], n: [], t: [], c: [], m: [], k: [], a: [], v: [], i: [], count: 0, spin: false }; }
function sub(o) { const s = o.s || S.plain; if (o.g === undefined && o.m === undefined && o.rough === undefined && o.clear === undefined && o.e === undefined && o.v === undefined && o.f === undefined && o.p === undefined) return s; return { ...s, g: typeof o.g === 'number' ? o.g : s.g, m: o.m ?? s.m, r: o.rough ?? s.r, w: o.clear ?? s.w, e: o.e ?? s.e, v: o.v ?? s.v, f: o.f ?? s.f, p: o.p ?? s.p }; }
function paint(G, s, o, u, v, seed, spin, k) {
  let c = o.c ?? s.c; if (typeof c === 'function') c = c(u, v); else if (Array.isArray(c) && typeof c[0] !== 'number') c = ramp(c, u); c = rgb(c); const g = typeof o.g === 'function' ? o.g(u, v) : s.g;
  G.c.push(clamp(c[0]) * 255, clamp(c[1]) * 255, clamp(c[2]) * 255, 255 * (o.alpha ? o.alpha(u, v) : 1)); G.m.push(s.m * 255, clamp(s.r) * 255, clamp(g) * 255, clamp(s.w) * 255); G.k.push(s.p, s.e, (s.veil ? s.p < 7 : s.p < 18) && (s.veil || s.p !== 3 && s.p !== 4 && s.p !== 16 && s.p !== 9 && s.p !== 5 && s.p !== 6 && s.p !== 7 && s.p !== 8 && s.p !== 10 && s.p !== 12 && s.p !== 17) ? seed : s.v, k ?? s.f);
  if (spin) { if (!G.spin) { G.spin = true; for (let i = G.a.length / 4; i < G.c.length / 4 - 1; i++) { G.a.push(0, 0, 0, 0); G.v.push(0, 0, 0); } } G.a.push(spin.a.x, spin.a.y, spin.a.z, spin.speed); G.v.push(spin.p.x, spin.p.y, spin.p.z); } else if (G.spin) { G.a.push(0, 0, 0, 0); G.v.push(0, 0, 0); }
}
// smooth normals for a grid, joined across seams and at poles
function normals(G, b, e, n0, nu, nv, o, flip) {
  const p = G.p, n = new Float32Array((e - b) * 3), row = nv + 1; void n0;
  const tri = (a, c, d) => { const ax = p[a * 3], ay = p[a * 3 + 1], az = p[a * 3 + 2], ux = p[c * 3] - ax, uy = p[c * 3 + 1] - ay, uz = p[c * 3 + 2] - az, vx = p[d * 3] - ax, vy = p[d * 3 + 1] - ay, vz = p[d * 3 + 2] - az, x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx; for (const q of [a, c, d]) { const k = (q - b) * 3; n[k] += x; n[k + 1] += y; n[k + 2] += z; } };
  for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const a = b + i * row + j, c = a + row; if (flip) { tri(a, c, a + 1); tri(a + 1, c, c + 1); } else { tri(a, a + 1, c); tri(a + 1, c + 1, c); } }
  const join = (x, y) => { x *= 3; y *= 3; for (let k = 0; k < 3; k++) { const s = n[x + k] + n[y + k]; n[x + k] = n[y + k] = s; } };
  if (o.wrapV) for (let i = 0; i <= nu; i++) join(i * row, i * row + nv); if (o.wrapU) for (let j = 0; j <= nv; j++) join(j, nu * row + j);
  if (!o.wrapU) for (const i of [0, nu]) { const a = b + i * row, q = a + Math.floor(nv / 3), w = a + Math.floor(nv / 2); if (Math.hypot(p[a * 3] - p[q * 3], p[a * 3 + 1] - p[q * 3 + 1], p[a * 3 + 2] - p[q * 3 + 2]) + Math.hypot(p[a * 3] - p[w * 3], p[a * 3 + 1] - p[w * 3 + 1], p[a * 3 + 2] - p[w * 3 + 2]) < 1e-5) { let x = 0, y = 0, z = 0; for (let j = 0; j <= nv; j++) { const k = (i * row + j) * 3; x += n[k]; y += n[k + 1]; z += n[k + 2]; } for (let j = 0; j <= nv; j++) { const k = (i * row + j) * 3; n[k] = x; n[k + 1] = y; n[k + 2] = z; } } }
  for (let k = 0; k < n.length; k += 3) { const l = Math.hypot(n[k], n[k + 1], n[k + 2]) || 1; G.n.push(n[k] / l, n[k + 1] / l, n[k + 2] / l); }
}
function orient(F, c) { for (const f of F) { const [a, b, d] = f, ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2], x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx; let mx = 0, my = 0, mz = 0; for (const p of f) { mx += p[0] / f.length; my += p[1] / f.length; mz += p[2] / f.length; } if (x * (mx - c[0]) + y * (my - c[1]) + z * (mz - c[2]) < 0) f.reverse(); } return F; }
// soft contact shadows: how much material sits just in front of each point
function shadeAO(G) {
  const N = 44, lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9], p = G.p, n = G.n; for (let i = 0; i < p.length; i += 3) for (let k = 0; k < 3; k++) { if (p[i + k] < lo[k]) lo[k] = p[i + k]; if (p[i + k] > hi[k]) hi[k] = p[i + k]; }
  const h = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / (N - 5), nx = Math.ceil((hi[0] - lo[0]) / h) + 5, ny = Math.ceil((hi[1] - lo[1]) / h) + 5, nz = Math.ceil((hi[2] - lo[2]) / h) + 5; let D = new Float32Array(nx * ny * nz); const ix = (v, k) => (v - lo[k]) / h + 2, t = G.i;
  for (let i = 0; i < t.length; i += 3) { const a = t[i] * 3, b = t[i + 1] * 3, c = t[i + 2] * 3, ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[c] - p[a], vy = p[c + 1] - p[a + 1], vz = p[c + 2] - p[a + 2], ar = 0.5 * Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / (h * h), m = Math.min(12, 1 + Math.floor(ar * 2)); for (let k = 0; k < m; k++) { let r1 = ((k + 0.5) * 0.7549) % 1, r2 = ((k + 0.5) * 0.5698) % 1; if (r1 + r2 > 1) { r1 = 1 - r1; r2 = 1 - r2; } if (m === 1) r1 = r2 = 1 / 3; const X = Math.round(ix(p[a] + ux * r1 + vx * r2, 0)), Y = Math.round(ix(p[a + 1] + uy * r1 + vy * r2, 1)), Z = Math.round(ix(p[a + 2] + uz * r1 + vz * r2, 2)); D[(Z * ny + Y) * nx + X] += ar / m; } }
  for (let i = 0; i < D.length; i++) D[i] = Math.min(1, D[i] * 0.8); const blur = (st, src) => { const o = new Float32Array(src.length); for (let i = st; i < src.length - st; i++) o[i] = src[i] * 0.5 + (src[i - st] + src[i + st]) * 0.25; return o; }; D = blur(1, D); D = blur(nx, D); D = blur(nx * ny, D);
  const samp = (x, y, z) => { x = clamp(ix(x, 0), 0, nx - 1.01); y = clamp(ix(y, 1), 0, ny - 1.01); z = clamp(ix(z, 2), 0, nz - 1.01); const i = x | 0, j = y | 0, k = z | 0, u = x - i, v = y - j, w = z - k, o = (k * ny + j) * nx + i, s = nx * ny; return lerp(lerp(lerp(D[o], D[o + 1], u), lerp(D[o + nx], D[o + nx + 1], u), v), lerp(lerp(D[o + s], D[o + s + 1], u), lerp(D[o + s + nx], D[o + s + nx + 1], u), v), w); };
  for (let i = 0, j = 3; i < p.length; i += 3, j += 4) { let o = 0; for (const [d, w] of [[1.7, 0.5], [3, 0.6], [5, 0.55]]) o += w * samp(p[i] + n[i] * d * h, p[i + 1] + n[i + 1] * d * h, p[i + 2] + n[i + 2] * d * h); G.c[j] = 255 * clamp(1.08 - o * 0.95, 0.12, 1); }
}
function pack(G) {
  const g = new THREE.BufferGeometry(), N = G.count, n = new Int16Array(N * 4); for (let i = 0; i < N; i++) { n[i * 4] = G.n[i * 3] * 32767; n[i * 4 + 1] = G.n[i * 3 + 1] * 32767; n[i * 4 + 2] = G.n[i * 3 + 2] * 32767; }
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(G.p), 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(G.t), 2)); g.setAttribute('aC', new THREE.BufferAttribute(new Uint8Array(G.c), 4, true)); g.setAttribute('aM', new THREE.BufferAttribute(new Uint8Array(G.m), 4, true)); g.setAttribute('aK', new THREE.BufferAttribute(new Uint8Array(G.k), 4));
  const sp = new Float32Array(G.spin ? G.a : N * 4), pv = new Float32Array(G.spin ? G.v : N * 3); g.setAttribute('aSpin', new THREE.BufferAttribute(sp, 4)); g.setAttribute('aPiv', new THREE.BufferAttribute(pv, 3)); g.setIndex(new THREE.BufferAttribute(N > 65535 ? new Uint32Array(G.i) : new Uint16Array(G.i), 1)); g.computeBoundingSphere(); return g;
}
export { U, materials };
