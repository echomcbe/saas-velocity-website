// Reads a creature's skeleton once per model and works out what kind of animal it is:
// which chains are legs, wings, fins, tails or loose parts, where the feet touch, how it stands in the approved pose.
import { Quaternion, Vector3 } from 'three';
import { euler, between, frame, toEuler, clamp, ID } from './math.js';

const V = (x = 0, y = 0, z = 0) => new Vector3(x, y, z), AX = V(1, 0, 0);
const SPINE = /^(root|hips|spine\d*|chest|neck\d*|head|jaw|body\d+|s\d+|trunk\d*|tail\d+)$/;
const RIGID = /ring|halo|disc|shell|lure0|orb|hours|crown|stone/;
/** Bones that carry something the animal stands or sits on in its picture (a branch, a stump). It is no part of the body: the game hides it. */
export const PROP = /^(perch|prop)/;

export class RigDef {
  /** scene: the loaded GLB scene; rec: its line in models.json */
  constructor(scene, rec = {}) {
    const meshes = []; scene.traverse((o) => { if (o.isSkinnedMesh) meshes.push(o); }); const sk = meshes[0].skeleton, raw = sk.bones;
    const depth = (b) => { let d = 0; for (let p = b.parent; p && raw.includes(p); p = p.parent) d++; return d; };
    const order = raw.map((b, i) => ({ b, i, d: depth(b) })).sort((a, b) => a.d - b.d || a.i - b.i); this.n = order.length; this.names = order.map((o) => o.b.name); this.index = {}; this.names.forEach((q, i) => (this.index[q] = i));
    this.parent = order.map((o) => (raw.includes(o.b.parent) ? this.index[o.b.parent.name] : -1)); this.p = []; this.off = []; this.kids = order.map(() => []);
    order.forEach((o, i) => { const pi = this.parent[i], off = o.b.position.clone(); this.off.push(off); this.p.push(pi < 0 ? off.clone() : off.clone().add(this.p[pi])); if (pi >= 0) this.kids[pi].push(i); });
    this.props = this.names.map((q, i) => (PROP.test(q) ? i : -1)).filter((i) => i >= 0); this.isProp = this.names.map((q, i) => { for (let k = i; k >= 0; k = this.parent[k]) if (PROP.test(this.names[k])) return true; return false; }); this.rec = rec; this.lift = rec.lift || 0; this._points(meshes, sk); this._rest(rec.pose || {}); this._chains(); this._plan(); this._neutral(); this._measure();
  }
  has(q) { return this.index[q] !== undefined; }

  // ---------------------------------------------------------------- the skin, thinned out, in the space the bones were built in
  _points(meshes, sk) {
    const P = [], J = [], W = [], map = sk.bones.map((b) => this.index[b.name]), v = V(); let total = 0; for (const m of meshes) total += m.geometry.attributes.position.count; const step = Math.max(1, Math.floor(total / 14000));
    for (const m of meshes) {
      const g = m.geometry, p = g.attributes.position, si = g.attributes.skinIndex, sw = g.attributes.skinWeight;
      for (let i = 0; i < p.count; i += step) { const w = [sw.getX(i), sw.getY(i), sw.getZ(i), sw.getW(i)], j = [si.getX(i), si.getY(i), si.getZ(i), si.getW(i)]; let k = 0; for (let q = 1; q < 4; q++) if (w[q] > w[k]) k = q; const o = [k, ...[0, 1, 2, 3].filter((q) => q !== k)], b = map[j[k]]; if (this.isProp[b]) { if (w[k] > 0.5) { v.fromBufferAttribute(p, i).applyMatrix4(sk.boneInverses[j[k]]).add(this.p[b]); this.propTop = Math.max(this.propTop ?? 0, v.y); } continue; } v.fromBufferAttribute(p, i).applyMatrix4(sk.boneInverses[j[k]]).add(this.p[b]); P.push(v.x, v.y, v.z); for (const q of o) { J.push(map[j[q]]); W.push(w[q]); } }
    }
    this.pts = new Float32Array(P); this.pj = new Uint8Array(J); this.pw = new Float32Array(W); this.np = P.length / 3; this.of = this.p.map(() => []); for (let i = 0; i < this.np; i++) this.of[this.pj[i * 4]].push(i);
  }
  /** Lowest skin point for a pose (D: turn of every bone, P: place of every bone). */
  lowest(D, P, only) {
    let lo = 1e9; const v = V(), a = V(); for (let i = 0; i < this.np; i++) { if (only && !only.has(this.pj[i * 4])) continue; a.set(0, 0, 0); let s = 0; for (let k = 0; k < 4; k++) { const w = this.pw[i * 4 + k]; if (w < 0.02) continue; const j = this.pj[i * 4 + k]; v.set(this.pts[i * 3], this.pts[i * 3 + 1], this.pts[i * 3 + 2]).sub(this.p[j]).applyQuaternion(D[j]).add(P[j]); a.addScaledVector(v, w); s += w; } if (a.y / s < lo) lo = a.y / s; } return lo;
  }
  fk(L, G = V()) { const D = [], P = []; for (let i = 0; i < this.n; i++) { const q = this.parent[i]; if (q < 0) { D.push(L[i].clone()); P.push(this.off[i].clone().add(G)); } else { D.push(D[q].clone().multiply(L[i]).normalize()); P.push(this.off[i].clone().applyQuaternion(D[q]).add(P[q])); } } return { D, P }; }

  // ---------------------------------------------------------------- the approved pose, applied exactly as the picture tool does it
  _rest(pose) {
    const D = this.p.map(() => new Quaternion()), L = this.p.map(() => new Quaternion()), R = new Quaternion(); this.serp = this.names.filter((q) => /^s\d+$/.test(q)).length > 6;
    for (const [name, r] of Object.entries(pose)) { const i = this.index[name]; if (i === undefined) continue; const pr = name === 'root' && !this.serp ? [r[0], 0, r[2]] : r; const D0 = this.fk(L).D, par = this.parent[i]; R.copy(euler(R, ...pr)); L[i].copy(par < 0 ? ID : D0[par]).invert().multiply(R).multiply(D0[i]).normalize(); } // long chains blow up without this
    for (const q of L) if (!Number.isFinite(q.x + q.y + q.z + q.w)) q.identity(); this.rest = L; const f = this.fk(L); this.rD = f.D; this.rP = f.P; this.restY = -this.lowest(f.D, f.P) + this.lift; for (const p of f.P) p.y += this.restY;
  }

  // ---------------------------------------------------------------- side chains
  _chains() {
    const side = (q) => (q.length > 1 && /[a-z\d][LR]$/.test(q) ? q.slice(-1) : ''), n = this.n; this.role = new Array(n).fill(''); this.chains = [];
    for (let i = 0; i < n; i++) if (this.isProp[i]) this.role[i] = 'prop'; else if (SPINE.test(this.names[i])) this.role[i] = 'core';
    for (let i = 0; i < n; i++) {
      if (this.role[i]) continue; const s = side(this.names[i]), par = this.parent[i]; const ch = [i]; let c = i;
      for (;;) { const k = this.kids[c].filter((q) => !SPINE.test(this.names[q]) && !this.isProp[q] && side(this.names[q]) === s); if (!k.length) break; k.sort((a, b) => this._deep(b) - this._deep(a)); c = k[0]; ch.push(c); if (ch.length > 40) break; }
      for (const q of ch) this.role[q] = 'side'; this.chains.push({ b: ch, side: s === 'R' ? 1 : s === 'L' ? -1 : 0, par, name: this.names[i] });
    }
    this.lo = V(1e9, 1e9, 1e9); this.hi = V(-1e9, -1e9, -1e9); const v = V(); for (let i = 0; i < this.np; i++) { v.set(this.pts[i * 3], this.pts[i * 3 + 1], this.pts[i * 3 + 2]); this.lo.min(v); this.hi.max(v); }
    this.H = this.hi.y - Math.max(0, this.lo.y); for (const c of this.chains) this._shape(c);
  }
  _deep(i) { let d = 0; for (const k of this.kids[i]) d = Math.max(d, 1 + this._deep(k)); return d; }
  _cloud(bones) { const o = []; for (const b of bones) for (const i of this.of[b]) o.push(V(this.pts[i * 3], this.pts[i * 3 + 1], this.pts[i * 3 + 2])); return o; }
  _shape(c) {
    const last = c.b[c.b.length - 1], base = this.p[c.b[0]], cl = this._cloud([last]), all = this._cloud(c.b); c.tip = this.p[last].clone(); let far = 0; for (const q of cl) { const d = q.distanceTo(c.b.length > 1 ? base : this.p[last]); if (d > far) { far = d; c.tip = q; } }
    c.len = 0; for (let i = 1; i < c.b.length; i++) c.len += this.p[c.b[i]].distanceTo(this.p[c.b[i - 1]]); c.len += c.tip.distanceTo(this.p[last]); c.low = 1e9; for (const q of all) c.low = Math.min(c.low, q.y); c.all = all.length;
    // how flat the chain's skin is: thin wide sheets are wings and fins
    const u = c.tip.clone().sub(base).normalize(); let sxx = 0, syy = 0, sxy = 0; const a = V().crossVectors(u, Math.abs(u.y) < 0.9 ? V(0, 1, 0) : V(0, 0, 1)).normalize(), b = V().crossVectors(u, a), m = V(); for (const q of all) m.add(q); m.multiplyScalar(1 / Math.max(1, all.length)); for (const q of all) { const d = q.clone().sub(m), x = d.dot(a), y = d.dot(b); sxx += x * x; syy += y * y; sxy += x * y; } const tr = sxx + syy, dt = Math.sqrt(Math.max(0, (sxx - syy) ** 2 / 4 + sxy * sxy)); c.flat = Math.sqrt(Math.max(1e-9, tr / 2 - dt) / Math.max(1e-9, tr / 2 + dt)); c.wide = Math.sqrt((tr / 2 + dt) / Math.max(1, all.length)); const w = 0.5 * Math.atan2(2 * sxy, sxx - syy); c.across = a.multiplyScalar(Math.cos(w)).addScaledVector(b, Math.sin(w));
  }

  // ---------------------------------------------------------------- what kind of animal
  _plan() {
    const H = this.H, core = (r) => this.names.map((q, i) => [q, i]).filter(([q]) => r.test(q)).sort((a, b) => parseInt(a[0].replace(/\D/g, '') || 0) - parseInt(b[0].replace(/\D/g, '') || 0)).map((q) => q[1]);
    this.tail = core(/^tail\d+$/); this.neck = core(/^neck\d*$/); this.snake = core(/^s\d+$/); this.fish = core(/^body\d+$/); this.trunk = core(/^trunk\d*$/); this.head = this.index.head ?? -1; this.jaw = this.index.jaw ?? -1; this.hips = this.index.hips ?? -1; this.spine = this.index.spine ?? -1; this.chest = this.index.chest ?? -1;
    this.core = this.kids[0].find((i) => this.role[i] === 'core') ?? this.kids[0][0] ?? 0; this.legs = []; this.arms = []; this.flippers = []; this.wings = []; this.tentacles = []; this.loose = []; this.fins = []; this.ears = [];
    const ground = (this.props.length ? Math.max(0, this.lo.y) : 0) + 0.1 * H + 0.02; // without its branch or stump the ground is where the feet are
    for (const c of this.chains) {
      const nm = c.name, limb = /^(fa|ba|l\d+a|[fb]\d?a)[LR]$/.test(nm), base = this.p[c.b[0]], reach = Math.hypot(c.tip.x - base.x, c.tip.z - base.z), trunk = c.par >= 0 && this.role[c.par] === 'core' && this.names[c.par] !== 'head' && this.names[c.par] !== 'jaw' && !this.tail.includes(c.par);
      if (!c.side) { c.kind = 'loose'; this.loose.push(c); continue; }
      if (limb && this.lift < 0.3 * H && c.low < ground) { c.kind = 'leg'; this.legs.push(c); continue; }
      if (limb && /^l\d/.test(nm)) { c.kind = 'leg'; this.legs.push(c); continue; }
      if (limb && reach > 0.75 * c.len && c.b.length >= 2 && Math.abs(c.tip.y - base.y) < 0.6 * c.len) { c.kind = 'flipper'; this.flippers.push(c); continue; }
      if (limb) { c.kind = c.low < ground ? 'leg' : 'arm'; (c.kind === 'leg' ? this.legs : this.arms).push(c); continue; }
      if (trunk && /^[wvu]/.test(nm) && c.b.length <= 4 && c.len > 0.2 * H) { c.kind = 'wing'; this.wings.push(c); continue; }
      if (c.b.length >= 5 && trunk) { c.kind = 'tentacle'; this.tentacles.push(c); continue; }
      if (trunk && c.flat < 0.3 && c.b.length <= 3 && c.len > 0.42 * H && c.tip.y > base.y - 0.3 * c.len && !/^(ec|el|cov|sk|pf|df|fl)/.test(nm)) { c.kind = 'wing'; this.wings.push(c); continue; }
      if (c.flat < 0.35 && /^(p?f|df|pf|fl|fin)/.test(nm)) { c.kind = 'fin'; this.fins.push(c); continue; }
      if (this.names[c.par] === 'head') { c.kind = 'ear'; this.ears.push(c); continue; }
      c.kind = 'loose'; this.loose.push(c);
    }
    // both sides of an animal are the same thing, and somebody with three or more pairs of legs has pincers, not flippers
    const many = this.legs.length >= 6, move = (c, k) => { const from = this[c.kind + 's'], to = this[k + 's']; from.splice(from.indexOf(c), 1); c.kind = k; to.push(c); }; for (const c of [...this.flippers]) { const twin = this.chains.find((o) => o !== c && o.side === -c.side && o.name.slice(0, -1) === c.name.slice(0, -1)); if (many || twin?.kind === 'arm') move(c, 'arm'); }
    for (const c of this.wings) this._wing(c); for (const c of this.fins) this._wing(c); for (const c of this.flippers) this._wing(c); this.legs.sort((a, b) => this.p[b.b[0]].z - this.p[a.b[0]].z || a.side - b.side); for (const c of this.legs) this._leg(c);
    const pairs = this.legs.length / 2; this.bugwings = this.wings.filter((w) => w.b.length === 1);
    this.plan = this.snake.length > 6 ? 'serpent' : this.fish.length > 1 ? 'swimmer' : pairs >= 3 ? 'bug' : pairs >= 2 ? 'quad' : pairs >= 1 ? (this.wings.length && !this.arms.length ? 'bird' : 'biped') : this.flippers.length ? 'flipper' : this.tentacles.length >= 4 ? 'tentacle' : 'float';
    if (pairs === 2) { const k = this.legs[0], a = this.p[k.b[0]], e = this.p[k.b[1]], hipH = Math.max(0.05, a.y); this.sprawl = Math.abs(e.x) - Math.abs(a.x) > 0.34 * hipH && k.b.length <= 3 && e.y > a.y - 0.25 * hipH; } else this.sprawl = false;
    this.legs.forEach((c, i) => { c.row = Math.floor(i / 2); c.rows = pairs; c.front = c.row === 0 && pairs > 1; c.back = c.row === pairs - 1; });
  }
  _leg(c) {
    const last = c.b[c.b.length - 1], under = [last]; let cl = this._cloud(under), lo = 1e9; if (!cl.length) cl = [c.tip.clone()]; /* a paw without skin of its own stands where its bone ends */ for (const q of cl) lo = Math.min(lo, q.y); const h = Math.max(0.012, 0.035 * this.H * 0.6), sole = cl.filter((q) => q.y < lo + h), m = V(); let z0 = 1e9, z1 = -1e9; for (const q of sole) { m.add(q); z0 = Math.min(z0, q.z); z1 = Math.max(z1, q.z); } if (sole.length) m.multiplyScalar(1 / sole.length); else m.copy(c.tip); m.y = lo; c.F = m; c.toe = Math.min(z1 - m.z, 0.16 * this.H) * 0.7; c.heel = Math.min(m.z - z0, 0.12 * this.H) * 0.8; c.sole = lo;
    c.pt = c.b.map((i) => this.p[i]); const e = c.pt.concat([m]); c.seg = e.slice(1).map((q, i) => q.distanceTo(e[i])); c.reach = c.seg.reduce((a, b) => a + b, 0); c.stand = Math.max(0.03, c.pt[0].y - lo); c.nIK = c.b.length;
    // plane the knee bends in, from the way the leg was built
    const a = c.pt[0], k = c.b.length > 1 ? c.pt[1] : m, f = c.b.length > 2 ? c.pt[2] : m, u = V().subVectors(k, a), w = V().subVectors(f, a), n = V().crossVectors(w, u); c.bend = n.length() / Math.max(1e-6, u.length() * w.length()); const flat = V(Math.sign(n.x || 1), 0, 0); if (c.bend < 0.06) n.copy(flat); n.normalize(); c.nrm = n; c.kneeOut = Math.abs(n.x) < 0.75;
  }
  _wing(c) {
    const b0 = this.p[c.b[0]]; c.shut = c.b.length > 1 && c.tip.y < b0.y - 0.3 * c.len && Math.abs(c.tip.x) - Math.abs(b0.x) < 0.3 * c.len; // built hanging closed beside the body: that shape is its folded wing
    // direction of every wing bone and of the skin hanging behind it
    const n = c.b.length; c.u0 = []; c.t0 = []; c.F0 = []; const mean = V(), all = this._cloud(c.b); for (const q of all) mean.add(q); mean.multiplyScalar(1 / Math.max(1, all.length));
    for (let i = 0; i < n; i++) { const a = this.p[c.b[i]], cl = this._cloud([c.b[i]]), u = (i < n - 1 ? this.p[c.b[i + 1]].clone() : c.tip.clone()).sub(a).normalize(), m = V(); for (const q of cl) m.add(q); if (cl.length > 6) m.multiplyScalar(1 / cl.length); else m.copy(mean); let t = m.sub(a); t.addScaledVector(u, -t.dot(u)); if (i < n - 1 || t.length() < 0.02 * c.len) { const t2 = mean.clone().sub(a); t2.addScaledVector(u, -t2.dot(u)); if (t.length() < 0.35 * t2.length()) t = t2; } if (t.length() < 1e-3) t.set(0, 0, -1).addScaledVector(u, u.z); t.normalize(); c.u0.push(u); c.t0.push(t); c.F0.push(frame(new Quaternion(), u, t).invert()); }
  }

  // ---------------------------------------------------------------- standing pose used while moving: the built shape, but the head carried as in the approved pose
  _neutral() {
    const N = this.p.map(() => new Quaternion()), e = V(), q = new Quaternion(); this.neut = N;
    if (this.plan === 'serpent') { for (let i = 0; i < this.n; i++) N[i].copy(this.rest[i]); } else {
      const gp = (i) => (i < 0 ? 0 : toEuler(this.rD[i], e).x), want = {}; for (const i of this.neck) want[i] = gp(i) * 0.55; if (this.head >= 0) want[this.head] = clamp(gp(this.head) * 0.85, -0.5, 0.35); if (this.jaw >= 0) want[this.jaw] = (want[this.head] || 0) + (gp(this.jaw) - gp(this.head)) * 0.25;
      if (['swimmer', 'float', 'flipper', 'tentacle'].includes(this.plan)) for (let i = 0; i < this.n; i++) { if (this.role[i] === 'side' || this.tail.includes(i) || this.fish.includes(i)) { toEuler(this.rest[i], e); N[i].copy(this.role[i] === 'side' ? this.rest[i] : euler(q, e.x * 0.3, 0, 0)); } }
      const D = []; for (let i = 0; i < this.n; i++) { const p = this.parent[i], Dp = p < 0 ? ID : D[p]; if (want[i] !== undefined) { euler(q, want[i], 0, 0); N[i].copy(Dp).invert().multiply(q); } else if (this.role[i] === 'side' && !this.chains.find((c) => c.b.includes(i) && (c.kind === 'leg' || c.kind === 'wing'))) N[i].copy(this.rest[i]); D.push(Dp.clone().multiply(N[i])); }
      for (const c of this.loose) if (c.par >= 0) N[c.b[0]].copy(this.rest[c.b[0]]);
    }
    const f = this.fk(N); this.nD = f.D; this.nP = f.P; const feet = this.legs.length ? this.legs.map((c) => c.sole) : [this.lowest(f.D, f.P)]; this.neutY = (this.legs.length ? -Math.min(...feet) : -feet[0]) + this.lift; for (const p of f.P) p.y += this.neutY;
  }
  _measure() {
    const at = (D, P, i, x, o = V()) => o.copy(x).sub(this.p[i]).applyQuaternion(D[i]).add(P[i]);
    for (const c of this.legs) { const l = c.b[c.b.length - 1]; c.rF = at(this.rD, this.rP, l, c.F); c.nF = at(this.nD, this.nP, l, c.F); c.rFoot = this.rD[l].clone(); const lift = c.rF.y; c.raised = lift > Math.max(0.05, 0.1 * c.stand); if (!c.raised) c.rF.y = Math.max(0, Math.min(c.rF.y, 0.03)); const A = this.rP[c.b[0]], K = this.rP[c.b[1] ?? l], C = c.b.length > 2 ? this.rP[c.b[2]] : c.rF, n = V().crossVectors(V().subVectors(C, A), V().subVectors(K, A)); c.rNrm = n.length() / Math.max(1e-6, A.distanceTo(K) * A.distanceTo(C)) > 0.08 ? n.normalize() : c.nrm.clone(); if (c.rNrm.dot(c.nrm) < 0) c.rNrm.copy(c.nrm); }
    const L = this.legs, hip = (f) => { const q = L.filter(f); return q.length ? q.reduce((s, c) => s + this.p[c.b[0]].z, 0) / q.length : null; }; const zb = hip((c) => c.back) ?? this.p[this.core].z, zf = hip((c) => c.row === 0) ?? this.p[this.core].z; this.zHip = zb; this.zShoulder = zf; this.stand = L.length ? L.reduce((s, c) => s + c.stand, 0) / L.length : Math.max(0.2, this.p[this.core].y); this.base = Math.max(0.12, zf - zb);
    const body = new Set([this.hips, this.spine, this.chest, this.core, ...this.fish].filter((i) => i >= 0)); let lo = 1e9, wide = 0; for (const b of body) for (const i of this.of[b]) { lo = Math.min(lo, this.pts[i * 3 + 1]); wide = Math.max(wide, Math.abs(this.pts[i * 3])); } const cy = this.p[this.core].y; const xs = []; for (const b of body) for (const i of this.of[b]) xs.push(Math.abs(this.pts[i * 3])); xs.sort((a, b) => a - b); this.half = xs.length ? xs[Math.floor(xs.length * 0.86)] : 0.2; this.belly = Math.max(0, lo); this.cy = cy; this.bodyR = Math.max(0.05, cy - this.belly);
    this.mouth = this.rec.head ? V(...this.rec.head) : this.head >= 0 ? this.p[this.head].clone() : V(0, cy, 0.3); this.hScale = this.rec.H || 0.3 * this.H; let t = this.hi.y; for (const p of this.rP) t = Math.max(t, p.y); this.top = t; this.length = this.hi.z - this.lo.z; this.width = this.hi.x - this.lo.x;
    this.clear = 0; if (this.props.length && L.length) { const foot = new Set(L.flatMap((c) => c.b)), rest = new Set(this.p.map((_, i) => i).filter((i) => !foot.has(i))), sole = Math.min(...L.map((c) => c.sole)); this.clear = clamp(sole - this.lowest(this.nD, this.nP.map((q) => q.clone().setY(q.y - this.neutY)), rest), 0, 0.9 * Math.min(...L.map((c) => c.reach - c.stand))); }
    this.rearing = this.plan === 'quad' && this.legs.filter((c) => c.front && c.raised).length === 2; this.sitting = this.plan === 'quad' && this.hips >= 0 && this.rP[this.hips].y < 0.78 * this.nP[this.hips].y;
  }
}
