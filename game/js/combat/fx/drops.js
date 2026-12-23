// A full drop lets go of the tip of a bone, falls and hisses out on the ground in a small puff of its colour. And the other way round: every spine leaves its bone at the same time.
// fx.drip(actor, { from: 'spine*', n: 1 }) for one, or a setting in bring.js / data/models.json: "bring": [{ "drip": "spine*", "every": 5 }]
// from: 'mat:venom' (every separate piece of the mesh with that material), names of bones (a * at the end stands for the rest of the name), one name, a list, or places [bone, x, y, z] in the rest pose of the model. The drop hangs where the skin of that bone ends.
import * as THREE from 'three';
import { S as TILE } from './atlas.js';

const V = () => new THREE.Vector3(), a = V(), b = V(), d = V(), UP = new THREE.Vector3(0, 1, 0), Q = new THREE.Quaternion(), Q0 = new THREE.Quaternion(), C = new THREE.Color(), hex = (h, m = 1) => { C.set(h); return [C.r * m, C.g * m, C.b * m]; }, R = (p, q) => p + Math.random() * (q - p);
const fits = (list) => { const L = (Array.isArray(list) ? list : [list]).filter((n) => typeof n === 'string'); return (n) => L.some((q) => (q.endsWith('*') ? n.startsWith(q.slice(0, -1)) : n === q)); };

/** the separate pieces of a mesh (every spine, every drop): the bone that carries it and its point farthest from the middle of all of them */
function pieces(m) {
  const g = m.geometry, C = (g.userData.pieces_ ||= (() => {
    const { position: P, skinIndex: J, skinWeight: W } = g.attributes, n = P.count, up = new Int32Array(n), key = new Map(), I = g.index; for (let i = 0; i < n; i++) { const q = `${P.getX(i).toFixed(4)},${P.getY(i).toFixed(4)},${P.getZ(i).toFixed(4)}`, o = key.get(q); up[i] = o === undefined ? (key.set(q, i), i) : o; }
    const top = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, mid = V(), L = new Map(); for (let i = 0; i < I.count; i += 3) { const x = top(I.getX(i)); up[top(I.getX(i + 1))] = x; up[top(I.getX(i + 2))] = x; } for (let i = 0; i < n; i++) mid.add(a.fromBufferAttribute(P, i)); mid.divideScalar(n);
    for (let i = 0; i < n; i++) { const c = top(i), e = L.get(c) || { n: 0, l: -1, i: 0 }, l = a.fromBufferAttribute(P, i).distanceToSquared(mid); e.n++; if (l > e.l) { e.l = l; e.i = i; } L.set(c, e); }
    return [...L.values()].sort((p, q) => q.n - p.n).slice(0, 48).map((e) => { let k = 0; for (let c = 1; c < 4; c++) if (W.getComponent(e.i, c) > W.getComponent(e.i, k)) k = c; return { j: J.getComponent(e.i, k), p: new THREE.Vector3().fromBufferAttribute(P, e.i) }; });
  })()); return C.map((e) => ({ bone: m.skeleton.bones[e.j], o: e.p.clone().applyMatrix4(m.bindMatrix).applyMatrix4(m.skeleton.boneInverses[e.j]) }));
}
/** where the skin of each chosen bone ends, in the space of that bone. Looked up once for a body and a choice. 'mat:venom' means every separate piece of the mesh with that material */
function tipsOf(info, from) {
  const key = JSON.stringify(from), all = (info.tips_ ||= {}); if (all[key]) return all[key]; const out = [], ok = fits(from), best = new Map(), mats = (Array.isArray(from) ? from : [from]).filter((q) => typeof q === 'string' && q.startsWith('mat:')).map((q) => q.slice(4));
  for (const m of info.meshes || []) { const sk = m.skeleton; if (!sk) continue; if (mats.includes(m.material?.name)) { out.push(...pieces(m)); continue; } const G = m.geometry.attributes, P = G.position, J = G.skinIndex, W = G.skinWeight, pick = sk.bones.map((q) => ok(q.name)); if (pick.some(Boolean)) for (let i = 0; i < P.count; i++) { let k = 0; for (let c = 1; c < 4; c++) if (W.getComponent(i, c) > W.getComponent(i, k)) k = c; const j = J.getComponent(i, k); if (!pick[j]) continue; a.fromBufferAttribute(P, i).applyMatrix4(m.bindMatrix).applyMatrix4(sk.boneInverses[j]); const l = a.lengthSq(), e = best.get(sk.bones[j].name); if (!e || l > e.l) best.set(sk.bones[j].name, { l, bone: sk.bones[j], o: a.clone() }); }
    if (Array.isArray(from)) for (const q of from) if (Array.isArray(q)) { const j = sk.bones.findIndex((e) => e.name === q[0]); if (j >= 0 && !best.has('at' + q)) best.set('at' + q, { l: 0, bone: sk.bones[j], o: (info.unfit ? V().set(q[1], q[2], q[3]).applyMatrix4(info.unfit) : V().set(q[1], q[2], q[3])).applyMatrix4(sk.boneInverses[j]) }); } }
  out.push(...best.values()); return (all[key] = out);
}
export { tipsOf };
const world = (t, out) => out.copy(t.o).applyMatrix4(t.bone.matrixWorld);

export class Drops {
  constructor(fx) { this.fx = fx; this.now = 0; }
  look(k, o) { return { geo: 'drop', a: o.color ? hex(o.color, 0.95) : k.c('main', 0.95), b: o.tip ? hex(o.tip, 1.1) : k.c('hot', 1.1), emit: 0.45, vary: 0 }; }
  /** one or more drops. info: the body (view.info); o: from, n, size (metres), color, tip, wait */
  drip(info, k, o = {}) {
    const T = info && tipsOf(info, o.from || o.drip || '*'); if (!T?.length || !k) return 0; const f = this.fx, n = Math.min(o.n || 1, T.length), i0 = (Math.random() * T.length) | 0; for (let i = 0; i < n; i++) if (this.now < (f.tier === 'low' ? 6 : 24)) f.after((o.wait || 0) + i * R(0.03, 0.12), () => this.one(info, T[(i0 + i) % T.length], k, o)); return n;
  }
  one(info, t, k, o) {
    if (!info.root?.parent && !t.bone.parent) return; const f = this.fx, D = f.debris, P = this.look(k, o), s = o.size || 0.06, hang = 0.55, i = D.one(P, 0, -1e4, 0, 0, 0, 0, hang + 0.5, s, s * 1.7, s, Q0, 0, -1e4, 0, 0, 0, 0, 0), pool = D.pools.drop, g = pool.gen[i], at = i * pool.F, p = V(), old = V(), v = V(); this.now++;
    f.drive(hang, (u, dt) => { t.bone.updateWorldMatrix(true, false); world(t, p); if (dt > 0 && u > 0.1) v.copy(p).sub(old).divideScalar(Math.max(dt, 0.008)).clampLength(0, 2); old.copy(p); if (pool.gen[i] !== g) return; const e = pool.data, q = u * u * (3 - 2 * u), w = s * (0.35 + 0.65 * q), h = w * (1.25 + 0.9 * q); e[at] = p.x; e[at + 1] = p.y - h * 0.42; e[at + 2] = p.z; e[at + 8] = w; e[at + 9] = h; e[at + 10] = w; pool.mark(i); },
      () => { if (pool.gen[i] === g) { pool.end[i] = 0; pool.data[at + 7] = 0.001; pool.mark(i); } this.now--; p.y -= s * 0.8; const y = f.floorAt(p.x, p.y, p.z), G = 13, H = Math.max(0.02, p.y - y), T = Math.min(1.6, Math.sqrt(2 * H / G)); v.y = 0; v.multiplyScalar(0.35); D.one({ ...P, g: -G }, p.x, p.y, p.z, v.x, 0, v.z, T / 0.72, s, s * 1.9, s, Q0, 0, -1e4, 0, 0, 0, 0, 0); f.after(T, () => this.hiss(k, P, p.x + v.x * T, y, p.z + v.z * T, s)); });
  }
  /** it lands: a small blot, a ring, a puff that rises and thins out */
  hiss(k, P, x, y, z, s) {
    const f = this.fx, wet = (f.g.world?.waterAt?.(x, z) ?? -1e9) >= y - 0.02, r = s * 3.2; if (wet) { f.decals.add(30, x, y + 0.02, z, r * 0.5, r * 2.4, 1.2, { a: P.a, b: P.b, alpha: 0.6, add: 0.1, grow: 0.8, fadeIn: 0.05, fadeOut: 0.3, inner: 0, spin: 0 }); return; }
    f.decals.add(TILE.splat, x, y, z, r * 0.5, r, 2.6, { ...k.mark, code: TILE.splat, a: P.a.map((q) => q * 0.6), b: P.b.map((q) => q * 0.8), alpha: 0.9, add: 0, grow: 0.05, fadeIn: 0.02, fadeOut: 0.5, inner: 0, spin: 0 }); f.sprites.spray({ ...k.puff, life: [0.7, 1.25], speed: [0.05, 0.25], up: [0.25, 0.7], a: P.a.map((q) => q * 0.8), b: P.b, size: [0.8, 1.2], alpha: 0.62 }, x, y + s, z, 4, s * 3.1); f.sprites.spray({ ...k.spark, a: P.a, b: P.b }, x, y + s * 0.5, z, 5, Math.max(0.16, s * 3.6));
  }
  /** every spine leaves its bone at the same time, crosses the air and stands in the ground round the target. o: from, to (Vector3), wide (radius), speed, wait, long (length of a spine in metres), color, tip */
  spray(info, k, o = {}) {
    const T = info && tipsOf(info, o.from || '*'); if (!T?.length || !k || !o.to) return 0; const f = this.fx, D = f.debris, L = o.long || 0.6, wide = o.wide || 1.4, G = 9, P = { geo: 'prism', /* a needle, pointed at both ends */ a: o.color ? hex(o.color) : k.c('acc', 0.95), b: o.tip ? hex(o.tip, 1.15) : k.c('hot', 1.15), emit: 0.35, vary: 0.12, g: -G }, most = f.tier === 'low' ? 10 : 24, N = Math.min(T.length, most);
    f.after(o.wait || 0, () => { for (let i = 0; i < N; i++) { const t = T[Math.floor(i * T.length / N)]; t.bone.updateWorldMatrix(true, false); world(t, a); const w = i * 2.39996, r = wide * Math.sqrt((i + 0.5) / N), x = o.to.x + Math.sin(w) * r, z = o.to.z + Math.cos(w) * r, y = f.floorAt(x, o.to.y + 0.6, z); b.set(x, y, z).sub(a); const far = Math.max(0.6, Math.hypot(b.x, b.z)), tt = Math.max(0.14, far / (o.speed || 30)), vy = (b.y + 0.5 * G * tt * tt) / tt; d.set(b.x / tt, vy - G * tt * 0.5, b.z / tt).normalize(); Q.setFromUnitVectors(UP, d.negate()); const l = L * R(0.85, 1.1); D.one({ ...P, mode: 3 }, a.x, a.y, a.z, b.x / tt, vy, b.z / tt, tt + 1.5, l * 0.17, l, l * 0.17, Q, 0, y, 0, 0, 0, 0, 3);
        f.after(tt, () => { f.sprites.spray({ ...k.spark, a: P.a, b: P.b }, x, y + 0.1, z, 3, 0.45); if (i % 3 === 0) f.sprites.spray(k.puff, x, y + 0.15, z, 1, 0.5); }); f.sprites.spray(k.spark, a.x, a.y, a.z, 1, 0.4); } }); return N;
  }
}
