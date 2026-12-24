// The motion engine: gives any rigged creature a life of its own. No recorded clips; gait, balance, breath, glances and every action are made here.
// new Animator(root, dexRecord, info) with root and info from model.js. Use: play(name, opts) -> seconds, setLocomotion({...}), lookAt(pos|null), update(dt), bone(name), timing(name).
// play options: time (whole length, s), wind (seconds until the hit), quick (fight timing), loop, dir (Vector3 a hit or dodge comes from / goes to), side (1|-1), step (0,1,2 of a combo), speed, hold (extra seconds in the held part).
import { Quaternion, Vector3, Object3D } from 'three';
import { TAU, PI, clamp, lerp, smooth, damp, frac, wrap, ease, euler, yawOf, Spring } from './anim/math.js';
import { RigDef } from './anim/rig.js';
import { Feet } from './anim/gait.js';
import { Wings } from './anim/wings.js';
import { Ground } from './anim/ground.js';
import { Springs } from './anim/springs.js';
import { Snake, Arms } from './anim/line.js';
import { CH, build, pace } from './anim/actions.js';
import { fightTiming } from './anim/signature.js';
import { styleOf } from './anim/style.js';

const V = (x = 0, y = 0, z = 0) => new Vector3(x, y, z), Q = () => new Quaternion(), a = V(), b = V(), c = V(), q = Q(), q2 = Q(), cos = Math.cos, sin = Math.sin;
const LOOPS = { walk: 1, run: 1, swim: 1, fly: 1, glide: 1, fall: 1 }, RIGID = /ring|halo|disc|orb|hours|gear|wheel/;
const LEG = 1, SKIP = 2, WING = 3, TENT = 4, ARM = 5, FREE = 6, TAIL = 7, EAR = 8, NECK = 9, HEAD = 10, JAW = 11, SPINE = 12, HIPS = 13, FISH = 14, ROOT = 15, TRUNK = 16, SPIN = 17, SNAKE = 18, PETAL = 19;
const LEADS = new Set(['bite', 'slash', 'slam', 'charge', 'cast', 'tail', 'special', 'roar', 'guard', 'hit', 'stagger', 'dodge', 'tagin']);
/** Names used by fights for parts that are not bones of every body. */
const ALIAS = { mouth: ['mouth'], head: ['head', 's47', 'body1'], chest: ['chest', 'spine', 'core'], body: ['chest', 'spine', 'core'], tail: ['tailtip'], handR: ['fbR', 'faR', 'waR'], handL: ['fbL', 'faL', 'waL'] };

export class Animator {
  constructor(root, record = {}, info = {}) {
    this.root = root; this.record = record; this.info = info; const R = (this.rig = info.rig || new RigDef(root, info.rec || {})), S = (this.style = styleOf(record, info.motion || {}, R, info.stage || 3, info.metres, info.was)), n = R.n;
    const byName = {}; root.traverse((o) => { if (o.isBone && !byName[o.name]) byName[o.name] = o; }); this.bones = R.names.map((q) => byName[q]); this.lite = !!info.far;
    this.loco = { speed: 0, turn: 0, vertical: 0, grounded: true, swimming: false, flying: false, glide: false, alert: null }; this.time = Math.random() * 20; this.force = null; this.lay = []; this.broken = 0; this.holdUntil = -1; this._state();
    this.look = null; this.lookP = V(); this.glance = { y: 0, p: 0, next: 1 + Math.random() * 2 }; this.blinkT = 1 + Math.random() * 3; this.lid = 0; this.lidOut = -1; this.glOut = 0; this.flick = [0, 0]; this.nextFlick = 1; this.nextHabit = 2.5 + Math.random() * 3; this.habits = 0; this.breathing = Math.random(); this.unit = clamp(R.legs.length > 2 ? R.base : R.stand * 0.9, 0.12, 3); if (this.floats) this.unit = 0.45 * R.length;
    this.ground = null; const g = globalThis.game; if (g?.world?.groundAt) this.ground = (x, y, z) => g.world.groundAt(x, y, z);
    this._parts(); this.headScale = info.headScale || 1; this._reach(); this._base(R.pose || S.pose ? this.stance() : 1); this.anchors = {};
    this.update(1 / 60);
  }
  /** Everything that changes from frame to frame, brand new. */
  _state() {
    const R = this.rig, n = R.n;
    this.C = {}; for (const k of CH) this.C[k] = 0; const arr = (f) => Array.from({ length: n }, f); this.D = arr(Q); this.P = arr(V); this.acc = arr(Q); this.D0 = arr(Q); this.L0 = arr(Q); this.E = new Float32Array(n * 3); this.kind = new Uint8Array(n); this.at = new Array(n).fill(null); this.base = -1;
    this.Gq = Q(); this.Gt = V(); this.GqI = Q(); this.wp = V(); this.wq = Q(); this.wqI = Q(); this.Wq = Q(); this.wYaw = 0; this.wScale = 1; this.vm = V(); this.vel = V(); this.last = V(); this.baseY = 0; this.first = true;
    this.speed = this.speedW = this.turn = this.vertical = 0; this.move = 0; this.rest = 1; this.idleFor = 0; this.settled = 0; this.alert = 0; this.alertUntil = -9; this.effort = 0;
    this.tread = false; this.still = 0; this.stepNow = false; this.jolt = new Spring(3.2, 0.5); this.pitchS = new Spring(1.6, 0.8); this.tuck = 0; this.trail = 0; this.flying = false; this.flyW = 0; this.swim = 0; this.air0 = 0; this.tookOff = -9; this.wingLift = 0; this.bank = 0; this.sweep = 0; this.bx = 0; this.gliding = false;
    this.floats = ['swimmer', 'flipper', 'tentacle', 'float'].includes(R.plan) || (R.plan === 'serpent' && R.lift > 0.25); this.floatW = this.floats ? 1 : 0; this.lying = 0; this.flyP = 0; this.axisUp = 0; if (R.chest >= 0 && R.hips >= 0) this.axisUp = Math.atan2(R.nP[R.chest].y - R.nP[R.hips].y, Math.max(0.05, R.nP[R.chest].z - R.nP[R.hips].z)); this.gw = {}; this.gp = 0; this.ga = { y: 0, P: 0, hy: 0, hr: 0, cy: 0, cr: 0, flex: 0, nod: 0, x: 0, R: 0, reach: 0 };
    this.ly = new Spring(2.1, 0.95); this.lp = new Spring(2.1, 0.95); this.lookW = 0; this.wP = this.wR = this.dive = 0; this.slideW = this.sliding = this.hoverP = this.perchW = 0; this.dt = 1 / 60;
  }
  _parts() { const R = this.rig; this.feet = new Feet(this); this.wings = new Wings(this); this.springs = new Springs(this); this.snake = R.plan === 'serpent' ? new Snake(this) : null; this.arms = new Arms(this); this.floor = new Ground(this); this._map(); }
  // ------------------------------------------------------------------------------------------------ set-up: which bone is moved by what
  _map() {
    const R = this.rig, K = this.kind, N = R.names, S = this.style, put = (list, k) => list.forEach((i) => (K[i] = k)); this.legOf = {}; this.f = new Float32Array(R.n); this.chain = new Array(R.n).fill(null);
    for (let i = 0; i < R.n; i++) K[i] = R.role[i] === 'core' ? SPINE : FREE; if (R.snake.length > 6) put(R.snake, SNAKE);
    for (const l of this.feet.legs) { put(l.d.b, SKIP); K[l.d.b[0]] = LEG; this.at[l.d.b[0]] = l; } for (const w of this.wings.list) { put(w.d.b, SKIP); K[w.d.b[0]] = WING; this.at[w.d.b[0]] = w; } for (const t of this.arms.list) { put(t.c.b, SKIP); K[t.c.b[0]] = TENT; this.at[t.c.b[0]] = t; }
    for (const m of R.arms) m.b.forEach((i, j) => { K[i] = ARM; this.at[i] = { m, j, n: m.b.length }; });
    const run = (l, k) => l.forEach((i, j) => { K[i] = k; this.f[i] = (j + 1) / l.length; this.at[i] = { j, n: l.length }; }); run(R.neck, NECK); run(R.tail, TAIL); run(R.trunk, TRUNK); for (const e of R.ears) e.b.forEach((i, j) => { K[i] = EAR; this.f[i] = (j + 1) / e.b.length; this.at[i] = { e, j, n: e.b.length }; });
    if (R.head >= 0) K[R.head] = HEAD; if (R.jaw >= 0) K[R.jaw] = JAW; if (R.hips >= 0) K[R.hips] = HIPS; K[0] = K[0] === SNAKE ? SNAKE : ROOT; const path = []; for (let i = R.chest; i > 0 && i !== R.hips && R.role[i] === 'core'; i = R.parent[i]) path.unshift(i); path.forEach((i, j) => (this.f[i] = (j + 1) / path.length)); if (!path.length && R.spine >= 0) this.f[R.spine] = 0.6;
    if (R.fish.length > 1) { const z0 = Math.max(...R.fish.map((i) => R.p[i].z)), z1 = Math.min(...R.fish.map((i) => R.p[i].z), ...R.tail.map((i) => R.p[i].z)); this.fishL = Math.max(0.1, z0 - z1); for (const i of R.fish.concat(R.tail)) { K[i] = FISH; this.f[i] = clamp((z0 - R.p[i].z) / this.fishL); } if (R.hips >= 0) K[R.hips] = SPINE; }
    // loose things: rings that turn by themselves, manes and trains that hang
    const v = V(); for (const l of R.loose) l.b.forEach((i, j) => {
      this.at[i] = { l, j, n: l.b.length }; this.f[i] = (j + 1) / l.b.length; if (RIGID.test(N[i]) && l.b.length === 1) { // is it a ring around its own bone?
        const cl = R._cloud([i]); if (cl.length > 20) { v.set(0, 0, 0); for (const o of cl) v.add(o); v.multiplyScalar(1 / cl.length); let r = 0; for (const o of cl) r += o.distanceTo(v); r /= cl.length; if (v.distanceTo(R.p[i]) < 0.35 * r) { let best = null, low = 1e9; for (let u = 0; u < 60; u++) { const y = 1 - (u + 0.5) / 60, ph = u * 2.39996, s = Math.sqrt(Math.max(0, 1 - y * y)); a.set(cos(ph) * s, y, sin(ph) * s); let m = 0; for (const o of cl) { const d = b.subVectors(o, v).dot(a); m += d * d; } if (m < low) { low = m; best = a.clone(); } } this.at[i].axis = best; this.at[i].spin = Math.sqrt(low / cl.length) < 0.45 * r; } } if (this.at[i].spin) K[i] = SPIN; } });
    // petals of a mouth (cone0, cone1, ...): closed like a bud, they turn outward from their common centre when it opens
    const cones = N.map((q, i) => (/^cone\d+$/.test(q) && R.parent[i] >= 0 ? i : -1)).filter((i) => i >= 0).sort((x, y) => N[x].slice(4) - N[y].slice(4)); if (cones.length > 1) {
      const mid = V(), way = V(), dir = cones.map((i) => this._far(i).clone().sub(R.p[i]).normalize()); cones.forEach((i, j) => { mid.add(R.p[i]); way.add(dir[j]); }); mid.multiplyScalar(1 / cones.length); way.normalize();
      cones.forEach((i, j) => { const out = V().subVectors(R.p[i], mid); out.addScaledVector(way, -out.dot(way)); if (out.length() < 1e-4) out.copy(dir[j]).addScaledVector(way, -dir[j].dot(way)); const axis = V().crossVectors(dir[j], out); if (axis.length() < 1e-8) return; K[i] = PETAL; this.at[i] = { axis: axis.normalize(), j, w: 0 }; });
    }
    // springs. A longer or heavier part swings slower.
    if (!this.lite) {
      const tip = (i) => { const k = R.kids[i].filter((x) => R.role[x] === R.role[i]); return k.length ? R.p[k[0]] : this._far(i); }, soft = S.soft; const hz = (l) => clamp(1.15 / Math.sqrt(Math.max(0.05, l)), 1.1, 6.5) * lerp(1.15, 0.85, S.weight);
      const sum = (l) => { let d = 0; for (let j = 1; j < l.length; j++) d += R.p[l[j]].distanceTo(R.p[l[j - 1]]); return d + R.p[l[l.length - 1]].distanceTo(tip(l[l.length - 1])); };
      if (R.tail.length && R.fish.length < 2) { const L = sum(R.tail) / 2; R.tail.forEach((i) => this.springs.add(i, tip(i), { hz: hz(L) * 1.25, ratio: 0.42 + 0.3 * this.f[i], max: 0.32 * soft, drag: 0.1 })); }
      for (const e of R.ears) { const L = sum(e.b); if (L > 0.03 * R.H) e.b.forEach((i, j) => this.springs.add(i, tip(i), { hz: hz(L) * (e.b.length > 4 ? 1.2 : 1.5), ratio: e.b.length > 4 ? 0.62 + 0.3 * this.f[i] : 0.36, max: (e.b.length > 4 ? 0.2 : 0.26) * soft, drag: e.b.length > 4 ? 0.28 : 0.12 })); }
      for (const l of R.loose) if (K[l.b[0]] !== SPIN && K[l.b[0]] !== PETAL) { const L = sum(l.b), stiff = RIGID.test(N[l.b[0]]) || L < 0.03 * R.H; if (!stiff) l.b.forEach((i) => this.springs.add(i, tip(i), { hz: hz(L) * 1.3, ratio: 0.4 + (l.b.length > 3 ? 0.2 + 0.25 * this.f[i] : 0), max: (l.b.length > 4 ? 0.22 : 0.3) * soft, drag: l.b.length > 3 ? 0.22 : 0.12 })); }
      for (const f of R.fins) f.b.forEach((i) => this.springs.add(i, tip(i), { hz: hz(f.len) * 1.5, ratio: 0.5, max: 0.24 * soft, drag: 0.2 }));
      for (const i of R.trunk) this.springs.add(i, tip(i), { hz: hz(sum(R.trunk) / 2), ratio: 0.45, max: 0.3, drag: 0.1 });
      for (const m of R.arms) { const e = m.b[m.b.length - 1]; if (m.b.length > 2) this.springs.add(e, tip(e), { hz: 3.6, ratio: 0.5, max: 0.3, drag: 0.2 }); }
    }
    this.breath = R.chest >= 0 ? R.chest : R.fish.length ? R.core : R.spine; this.kidsOf = this.breath >= 0 ? R.kids[this.breath] : [];
    this.thick = R.tail.map((i) => { const cl = R._cloud([i]); let r = 0; const e = tipOf(R, i), u = V().subVectors(e, R.p[i]).normalize(); for (const o of cl) { a.subVectors(o, R.p[i]); a.addScaledVector(u, -a.dot(u)); r += a.length(); } return cl.length ? (1.15 * r) / cl.length : 0.02; });
  }
  _far(i) { const R = this.rig, cl = R._cloud([i]); let far = null, d = 0; for (const o of cl) { const l = o.distanceTo(R.p[i]); if (l > d) { d = l; far = o; } } return far || R.p[i].clone().add(V(0, 0, -0.05)); }
  /** Finds how far the neck has to bend to bring the mouth to the ground. */
  _reach() {
    const R = this.rig; this.nd = { n: 0.6, h: 0.4, P: 0 }; this.ndL = { n: 0.2, h: 0.1, P: 0 }; if (R.head < 0 || this.snake) return; const m = R.neck.length, pivot = R.hips >= 0 ? R.hips : 0, chain = R.neck.concat([R.head]), turn = (v, p) => v.applyQuaternion(euler(q, p, 0, 0)), prev = V();
    a.copy(R.mouth).sub(R.p[R.head]).applyQuaternion(R.nD[R.head]); const face = -Math.atan2(a.y, Math.max(1e-3, a.z)) * 0.5; const solve = (goal, pMax, flat) => { // neck joints turn together; the face never turns past straight down (a short neck makes the front of the body dip), or stays level when the chin is to rest
      let best = 1e9, out = null; for (let P = 0; P <= pMax; P += 0.06) for (let t = flat ? -0.6 : 0; t <= 2.3; t += 0.05) { prev.copy(R.nP[R.neck[0] ?? R.head]).sub(R.nP[pivot]); turn(prev, P).add(R.nP[pivot]); for (let j = 0; j < m; j++) { a.copy(R.nP[chain[j + 1]]).sub(R.nP[chain[j]]); turn(a, P + (t * (j + 1)) / m); prev.add(a); } const hp = flat ? 0.12 : clamp(t * 0.8, 0, 1.1); a.copy(R.mouth).sub(R.p[R.head]).applyQuaternion(R.nD[R.head]); turn(a, P + hp); prev.add(a); const e = Math.abs(prev.y - goal) + P * (flat ? 0.25 : 0.12) * R.H + Math.abs(t) * (m ? 0.002 : 0.02) + (flat ? 0 : Math.max(0, P + t + hp + face - 1.2) * 0.9 * R.H); if (e < best) { best = e; out = { n: t, h: hp, P }; } } return out; };
    this.nd = solve(this.floats ? -9 : 0.045 * R.H, R.legs.length > 2 ? 0.5 : 0.36, false); let mane = 0; const chin = a.copy(R.mouth).sub(R.p[R.head]).applyQuaternion(R.nD[R.head]).y; for (const e of this.floor.ext[R.head]) mane = Math.max(mane, chin - a.copy(e).applyQuaternion(R.nD[R.head]).y - 0.03 * R.H); if (!this.floats && R.hips >= 0) this.ndL = solve(R.nP[R.hips].y - R.bodyR * 0.96 + 0.05 * R.H + mane, 0, true); // a big mane carries the chin
  }
  /** 0 = the approved picture pose, 1 = plain standing: which one it rests in. */
  stance() { const S = this.style, R = this.rig; if (S.pose <= 0) return 1; if (R.sitting || R.rearing) return Math.max(1 - S.pose, this.alert > 0.05 ? this.alert : 0, 1 - smooth(1.4, 2.6, this.idleFor)); return Math.max(1 - S.pose, this.alert * 0.7); }
  _base(w) {
    if (Math.abs(w - this.base) < 1e-4) return; this.base = w; const R = this.rig, L = this.L0, D = this.D0; for (let i = 0; i < R.n; i++) { L[i].copy(R.rest[i]); if (w > 0) w >= 1 ? L[i].copy(R.neut[i]) : L[i].slerp(R.neut[i], w); const p = R.parent[i]; if (p < 0) D[i].copy(L[i]); else D[i].copy(D[p]).multiply(L[i]).normalize(); } this.baseY = lerp(R.restY, R.neutY, w);
    const h = R.hips >= 0 ? R.hips : R.core; (this.pivot ||= V()).set(0, lerp(R.rP[h].y - R.restY, R.nP[h].y - R.neutY, w), lerp(R.rP[h].z, R.nP[h].z, w)); if (this.floats) this.pivot.set(0, R.p[R.core].y, R.p[R.core].z);
  }
  localBase(i) { return this.L0[i]; }

  // ------------------------------------------------------------------------------------------------ what others call
  /** Starts an action and returns how long it takes. Any action may replace any other at once. */
  play(name, o = {}) {
    o = o || {}; if (name === 'idle') { this.force = null; this.release(); return 2; }
    if (LOOPS[name]) { if (this.style.flightless && (name === 'fly' || name === 'glide')) name = 'run'; this.release(); this.force = { name, gait: null }; return 2; }
    if (this.force?.name === 'fall') this.force = null; /* the landing, or anything else it does, ends a fall: rings open with one, and the feet must find the ground afterwards */
    const S = this.style, R = this.rig; if (LEADS.has(name)) this.alertUntil = this.time + 5; let pick = name;
    if (name === 'special' && S.attack) pick = S.attack; else { const alt = S.acts[name]; if (alt) { const l = Array.isArray(alt) ? alt : [alt]; pick = l[(o.step ?? (this.turnOf = ((this.turnOf || 0) + 1) % l.length)) % l.length]; } } if (name === 'jump' && this.flying) pick = 'takeoff'; if (name === 'takeoff' && S.flightless) pick = 'jump';
    let fx = 0, fz = 1; if (o.dir) { a.copy(o.dir).setY(0); if (a.lengthSq() > 1e-6) { a.normalize().applyQuaternion(q.copy(this.wq).invert()); fx = Math.abs(a.x) > 0.5 ? Math.sign(a.x) : 0; fz = Math.abs(a.z) > 0.38 || !fx ? Math.sign(a.z || 1) : 0; } } else if (name === 'hit') { fx = Math.random() < 0.5 ? -1 : 1; } else if (name === 'dodge') fx = o.side || 1;
    const side = o.side || (name === 'slash' || name === 'bite' || name === 'tail' ? ((o.step ?? (this.steps = (this.steps || 0) + 1)) % 2 ? -1 : 1) : name === 'hit' || name === 'dodge' ? 1 : this.same(name) ? 1 : Math.random() < 0.5 ? -1 : 1);
    const kin = this.style.hands && R.plan === 'quad' ? 'ape' : S.stiff ? 'blade' : R.plan; let A = build(pick, kin, { fx, fz, side }); if (!A) A = build(name, kin, { fx, fz, side }); if (!A) return 0; return this._start(A, name, o);
  }
  same(n) { const l = this.lay[this.lay.length - 1]; return n === 'wake' || n === 'faint' || (l && l.name === n); }
  _start(A, name, o) {
    const S = this.style, L = { A, name, t: 0, w: 0, out: 0, off: null }, p = pace(S, A) / (o.speed || 1); let wind = o.wind, time = o.time; if (o.quick && time === undefined) { const f = fightTiming(name, S.weight, S.tempo); wind = f.windup; time = f.windup + f.active + f.recover; }
    // the strike keeps its snap: a longer wind-up lengthens the gather, not the blow
    const s = A.strike || 0, whole = A.dur; L.loop = !!(o.loop || A.loop); L.hold = A.hold || null; L.stay = !!((A.stay || o.loop) && A.hold && time === undefined); if (A.limp || A.asleep) L.stay = true;
    if (s > 0 && wind !== undefined) { wind = Math.max(0.05, wind); const g = s * 0.56, snap = Math.min((s - g) * p, wind * 0.5); L.wind = wind; L.g = g; L.gt = wind - snap; } else { L.wind = s * p; L.g = s; L.gt = s * p; } L.s = s;
    let rest = time !== undefined ? Math.max(0.08, time - L.wind) : (whole - s) * p; L.extra = 0; if (L.hold && time !== undefined && rest > (whole - s) * p * 1.15) { L.extra = rest - (whole - s) * p; rest = (whole - s) * p; } if (o.hold && L.hold) L.extra += o.hold; L.rest = rest; L.total = L.wind + rest + L.extra; if (L.loop && !L.hold) L.stay = false;
    let zero = true; for (const [, k] of A.tracks) if (Math.abs(k.v[0]) > 1e-3) { zero = false; break; } L.fade = zero ? 0 : name === 'wear' || name === 'tagin' ? 0.02 : 0.2; if (L.loop && zero) L.fade = 0.12; const fast = A.quick || LEADS.has(name); for (const l of this.lay) if (!l.out) this._drop(l, fast ? 0.1 : 0.22); this.lay.push(L); if (this.lay.length > 6) this.lay.shift();
    this.habit = false; this.nextHabit = this.time + 3 + Math.random() * 4; if (A.asleep || A.limp) this.alertUntil = -9; this.effort = Math.min(1, this.effort + (LEADS.has(name) ? 0.14 : 0)); return L.total;
  }
  _drop(l, fade) { l.out = Math.max(0.05, fade); l.from = Math.max(l.w, 0.001); if (l.A.spin) l.off = true; }
  /** Lets go of a held or looping action (guard, sleep, work). fade: seconds. */
  release(fade) { for (const l of this.lay) if (!l.out && (l.loop || l.stay || fade)) this._drop(l, fade ?? (l.A.asleep || l.A.limp ? 0.8 : 0.2)); }
  /** Stops the running action at once, for cancelled attacks. */
  cancel(fade = 0.09) { for (const l of this.lay) if (!l.out) this._drop(l, fade); }
  /** {windup, active, recover} in seconds as played by play(name, {quick:true}); hits belong at the end of windup. */
  timing(name) { return fightTiming(name, this.style.weight0 ?? this.style.weight, this.style.tempo0 ?? this.style.tempo); }
  get playing() { for (let i = this.lay.length - 1; i >= 0; i--) if (!this.lay[i].out) return this.lay[i].name; return null; }
  /** {speed m/s, turn rad/s, vertical m/s, grounded, swimming, flying}; also mode 'ground'|'water'|'air', climb, air, glide, alert 0..1, perch: true shows the branch or stump of the creature's picture and stands on it */
  setLocomotion(o) {
    const l = this.loco; if (o.speed !== undefined) l.speed = real(o.speed); if (o.turn !== undefined) l.turn = real(o.turn); const v = o.vertical ?? o.climb; if (v !== undefined) l.vertical = real(v); if (o.mode !== undefined) { l.flying = o.mode === 'air'; l.swimming = o.mode === 'water'; l.grounded = o.mode === 'ground' && !o.air; } if (o.grounded !== undefined) l.grounded = o.grounded; if (o.flying !== undefined) l.flying = o.flying; if (o.swimming !== undefined) l.swimming = o.swimming; if (o.glide !== undefined) l.glide = o.glide; if (o.alert !== undefined) l.alert = o.alert; if (o.perch !== undefined) l.perch = o.perch;
  }
  /** World point to watch (a live Vector3 or an actor with pos); null looks around by itself. */
  lookAt(p) { this.look = p?.pos || p || null; }
  /** A bone, or a point fixed to one: head, mouth, chest, tail, handR, handL, footR, footL ... */
  bone(name) {
    if (this.anchors[name]) return this.anchors[name]; const R = this.rig, fix = (i, p) => { const o = new Object3D(); o.name = 'anchor-' + name; o.position.copy(p).sub(R.p[i]); this.bones[i].add(o); return (this.anchors[name] = o); };
    if (name === 'mouth' && R.head >= 0) return fix(R.head, R.mouth); if (name === 'tail' || name === 'tailtip') { const l = R.tail.length ? R.tail : R.fish; if (l.length) return fix(l[l.length - 1], this._far(l[l.length - 1])); } if (/^foot[RL]$/.test(name)) { const l = R.legs.find((x) => (x.side > 0) === (name[4] === 'R')); if (l) return fix(l.b[l.b.length - 1], l.F); } if (/^hand[RL]$/.test(name)) { const w = name[4] === 'R', l = R.arms.find((x) => (x.side > 0) === w) || R.legs.find((x) => (x.side > 0) === w); if (l) return fix(l.b[l.b.length - 1], l.tip); } if (/^wing[RL]$/.test(name)) { const l = R.wings.find((x) => (x.side > 0) === (name[4] === 'R')); if (l) return fix(l.b[l.b.length - 1], l.tip); }
    let i = R.index[name]; if (i === undefined && ALIAS[name]) for (const k of ALIAS[name]) { i = k === 'core' ? R.core : R.index[k]; if (i !== undefined) break; } return i === undefined ? null : this.bones[i];
  }
  dispose() { for (const k in this.anchors) this.anchors[k].removeFromParent(); this.anchors = {}; this.lay.length = 0; this.dead = true; }

  // ------------------------------------------------------------------------------------------------ spaces
  /** How far the belly lies in front of the hips once the body has tipped forward by lie. */
  _front(lie) { const R = this.rig, h = this.pivot, co = cos(lie), si = sin(lie); let lo = 0; for (const i of this.floor.core) for (const e of this.floor.ext[i]) { a.copy(e).applyQuaternion(R.nD[i]).add(R.nP[i]); lo = Math.min(lo, (a.y - R.neutY - h.y) * co - (a.z - h.z) * si); } return -lo; }
  bodyToWorld(v) { return v.applyQuaternion(this.Gq).add(this.Gt).multiplyScalar(this.wScale).applyQuaternion(this.wq).add(this.wp); }
  gInv(v) { return v.sub(this.Gt).applyQuaternion(this.GqI); }
  gMul(v) { return v.applyQuaternion(this.Gq).add(this.Gt); }
  toWorld(v, out = v) { return out.copy(v).multiplyScalar(this.wScale).applyQuaternion(this.wq).add(this.wp); }
  toModel(v, out = v) { return out.copy(v).sub(this.wp).applyQuaternion(this.wqI).multiplyScalar(1 / this.wScale); }
  turnBy(d, p, y, r) { return d.premultiply(euler(q, p, y, r)); }

  // ------------------------------------------------------------------------------------------------ one frame
  update(dt) {
    if (this.dead || !(dt > 0)) return; dt = Math.min(dt, 0.12); this.dt = dt; this.time += dt; if (this.time < this.holdUntil) return;
    this._world(dt); this._loco(dt); this._act(dt); this._base(this.move); this._live(dt); this._body(dt); this._solve(dt); this.floor.run(); this._write(dt); this.first = false; if (!this._sound()) this._rescue();
  }
  /** Is every bone a real number? One bad number would spread over the whole skin and make the creature vanish. */
  _sound() { let s = 0; for (const o of this.bones) if (o) { const r = o.quaternion, p = o.position; s += r.x + r.y + r.z + r.w + p.x + p.y + p.z + o.scale.x; } return Number.isFinite(s); }
  /** Puts the creature back in its resting pose with a clean memory and says so once. If it keeps failing it stands still for two seconds between tries. */
  _rescue() {
    const R = this.rig, B = this.bones, id = this.info.id || this.record.id || 'creature', act = this.playing || this.force?.name || (this.feet.moving ? this.feet.gait : 'idle'), bad = B.findIndex((o) => o && !Number.isFinite(o.quaternion.x + o.quaternion.w + o.position.x + o.position.y + o.position.z + o.scale.x));
    if (!TOLD.has(id)) { TOLD.add(id); console.warn(`motion: ${id} had a broken bone (${R.names[bad]}) during ${act}; back to its resting pose`); }
    for (let i = 0; i < R.n; i++) { const o = B[i]; if (!o) continue; const r = R.rest[i]; o.quaternion.copy(Number.isFinite(r.x + r.y + r.z + r.w) ? r : ID); o.position.copy(R.off[i]); if (R.parent[i] < 0 && Number.isFinite(R.restY)) o.position.y += R.restY; o.scale.setScalar(1); }
    this.lay.length = 0; this.habit = false; this.force = null; this._state(); this._parts(); this.base = -1; this.idleFor = 0; if (this.time - (this.brokeAt ?? -99) > 5) this.broken = 0; this.brokeAt = this.time; if (++this.broken > 2) this.holdUntil = this.time + 2;
  }
  _world(dt) {
    const r = this.root; r.updateWorldMatrix(true, false); const m = r.matrixWorld, e = m.elements; if (!Number.isFinite(e[0] + e[1] + e[2] + e[4] + e[5] + e[6] + e[8] + e[9] + e[10] + e[12] + e[13] + e[14])) { this.vm.set(0, 0, 0); return; } /* placed nowhere: it keeps its last place */ this.wScale = Math.max(1e-4, Math.hypot(e[0], e[1], e[2])); this.wp.setFromMatrixPosition(m); m.decompose(a, this.wq, b); this.wqI.copy(this.wq).invert(); this.wP = -Math.asin(clamp(e[9] / this.wScale, -1, 1)); this.wR = Math.asin(clamp(e[1] / this.wScale, -1, 1)); const yaw = yawOf(this.wq); if (this.first) { this.last.copy(this.wp); this.wYaw = yaw; }
    a.subVectors(this.wp, this.last); this.last.copy(this.wp); if (a.length() > 2.5 * this.rig.H * this.wScale + 25 * dt * 2) { a.set(0, 0, 0); this.feet.reset = this.springs.reset = true; if (this.snake) this.snake.trail.length = 0; } a.multiplyScalar(1 / dt); const real = Math.hypot(a.x, a.z), want = this.loco.speed || this._natural(); this.still = want > 0.05 && real < 0.08 * want ? this.still + dt : 0; this.tread = this.still > 0.12 || (this.first && want > 0.05);
    const rate = wrap(yaw - this.wYaw) / dt; this.wYaw = yaw; this.turn = damp(this.turn, clamp(Math.abs(this.loco.turn) > 1e-3 ? this.loco.turn : rate, -7, 7), 9, dt); if (this.tread) a.set(0, a.y, want).applyQuaternion(this.wq); const k = this.first ? 1 : 1 - Math.exp(-14 * dt), was = this.speedW; this.vel.lerp(a, k); this.speedW = Math.hypot(this.vel.x, this.vel.z); this.speed = this.speedW; const acc = clamp((this.speedW - was) / dt, -40, 40); this.accel = damp(this.accel || 0, acc, 8, dt); this.vm.copy(this.vel).applyQuaternion(this.wqI).multiplyScalar(1 / this.wScale); this.vm.y = 0; this.vertical = damp(this.vertical, this.loco.vertical || 0, 12, dt);
    if (this.tread) (this.shift ||= V()).set(this.vm.x, 0, this.vm.z).applyQuaternion(this.wq).multiplyScalar(-this.wScale * dt); this.air0 = this.floats ? 1 : 0;
  }
  /** Speed used when somebody asks for "walk" or "run" without moving the creature. */
  _natural() { const f = this.force?.name; if (!f || f === 'fall') return 0; const L = this.rig.stand * this.wScale, g = Math.sqrt(9.8 * L); return this.floats || f === 'swim' ? 0.8 * Math.sqrt(9.8 * this.rig.length * this.wScale) * 0.4 : f === 'walk' ? 0.42 * g : f === 'run' ? (this.style.hop ? 1.3 : 1.95) * g : 6; }
  _loco(dt) {
    const l = this.loco, R = this.rig, S = this.style, f = this.force?.name, was = this.flying; this.flying = !!(l.flying || f === 'fly' || f === 'glide') && !this.floats && !S.flightless; const swim = l.swimming || f === 'swim'; this.gliding = !!(l.glide || f === 'glide'); if (this.flying && !was) this.tookOff = this.time; this.flyW = damp(this.flyW, this.flying ? 1 : 0, this.flying ? 7 : 9, dt); this.swim = damp(this.swim, swim ? 1 : 0, 5, dt);
    const air = !this.floats && (this.flying || swim || !l.grounded || f === 'fall'); this.feet.air = this.first ? +air : damp(this.feet.air, air ? 1 : 0, air ? 16 : 20, dt); if (this.feet.air < 0.02) this.feet.air = 0;
    this.dive = damp(this.dive, air && !swim ? smooth(this.flying ? 4.5 : 5.5, this.flying ? 11 : 12, -this.vertical) : 0, this.vertical < -4 ? 9 : 6, dt); if (this.dive < 0.004) this.dive = 0; // falling fast on wings: they close, and open again to brake
    const v = this.speedW, go = air || this.feet.moving || (this.floats ? v > 0.25 : v > 0.14 * Math.sqrt(R.stand * this.wScale)); const lead = this.lay.length ? this.lay[this.lay.length - 1] : null, busy = lead && !lead.out; if (go || (busy && !this.habit)) this.idleFor = 0; else this.idleFor += dt; this.settled = damp(this.settled, this.idleFor > 0.4 ? 1 : 0, 3, dt); const al = l.alert ?? (this.time < this.alertUntil ? 1 : 0); this.alert = damp(this.alert, al, 5, dt);
    const goal = go ? 1 : busy && !this.habit ? Math.max(this.stance(), lead.A.asleep || lead.A.limp ? 1 : 0.6) : this.stance(); this.move = this.first ? goal : damp(this.move, goal, go ? 9 : 3.2, dt); if (this.move < 0.003) this.move = 0; if (this.move > 0.997) this.move = 1; this.effort = damp(this.effort, clamp(this.feet.fr > 1.2 && this.feet.moving ? 1 : this.flying && !this.gliding ? 0.5 : 0), 0.35, dt);
    if (S.slide) { const fr = v / Math.sqrt(9.8 * R.stand * this.wScale); this.sliding = !air && !(busy && !this.habit && lead.name !== 'charge' && lead.name !== 'hit') && fr > S.slide * (this.sliding > 0.5 ? 0.8 : 1) ? 1 : 0; this.slideD = this.first ? this.sliding : damp(this.slideD || 0, this.sliding, this.sliding ? 6 : 5, dt); } /* in a hurry: down on the belly */
    this.perchW = this.first ? +!!l.perch : damp(this.perchW, l.perch && R.props.length ? 1 : 0, 6, dt); if (this.perchW < 0.003) this.perchW = 0;
    if (this.force?.name === 'walk') this.force.gait = null; const up = this.flying ? 0 : clamp(this.vertical / 6, -1, 1), legs = R.plan === 'bird' ? (S.leather ? 0.15 : S.outstretched ? 0.25 : 0.85) : 0.5; /* cranes and swans trail their legs, they don't pull them up */ this.tuck = damp(this.tuck, this.flying ? legs * smooth(0, 0.8, this.time - this.tookOff) : swim ? 0.25 : up > 0 ? 0.35 : 0.12, 7, dt); this.trail = damp(this.trail, this.flying ? (S.leather && R.plan === 'bird' ? -0.6 : -0.55 * smooth(1, 6, v)) - 0.1 : swim ? -0.1 : -0.25 * up, 7, dt);
    if (swim && !this.floats) for (const g of this.feet.legs) { const ph = this.time * TAU * (0.7 + 0.12 * v) * S.tempo + (g.side > 0 ? PI : 0) + (g.d.back ? PI * 0.5 : 0); if (S.stiff) { g.pady = 0.07 * cos(ph) * this.swim; g.padz = -0.05; } else g.padz = -0.34 * cos(ph) * this.swim; if (!S.stiff) g.pady = 0.16 * Math.max(0, sin(ph)) * this.swim; } else if (this.slideW > 0.3) for (const g of this.feet.legs) { const ph = this.time * TAU * clamp(0.5 + 0.22 * v, 0.6, 1.7) + (g.side > 0 ? PI : 0); g.pady = 0.3 * cos(ph) * this.slideW; g.padz = -0.22 * Math.max(0, sin(ph)) * this.slideW; } /* belly slide: the toes push in turn */ else for (const g of this.feet.legs) if (g.padz) { g.padz = damp(g.padz, 0, 10, dt); g.pady = damp(g.pady, 0, 10, dt); }
  }
  // actions and habits -> channel values
  _act(dt) {
    const C = this.C, S = this.style; for (const k of CH) C[k] = 0; if (!this.first) this._habits();
    for (let i = 0; i < this.lay.length; i++) {
      const l = this.lay[i], A = l.A; if (l.out) { l.from -= dt / l.out * (l.peak || 1); if (l.from <= 0) { this.lay.splice(i--, 1); continue; } l.w = l.from; } else { l.w = l.fade ? Math.min(1, l.w + dt / l.fade) : 1; l.peak = 1; l.t += dt; }
      let u; const t = l.t, W = l.wind; if (t < l.gt) { const x = t / l.gt; u = l.g * (l.gt > l.g * 1.3 ? 1 - (1 - x) * (1 - x) : x); } else if (t < W) u = l.g + (l.s - l.g) * ((t - l.gt) / Math.max(1e-4, W - l.gt)); else { const k = (A.dur - l.s) / Math.max(1e-3, l.rest); let x = t - W; if (l.hold && (l.extra || l.stay)) { const h0 = (l.hold[0] - l.s) / k, h1 = (l.hold[1] - l.s) / k; if (x > h0) { if (l.stay && !l.out) { const n = h1 - h0; x = h0 + (n > 0.15 && !A.limp && !A.asleep ? n * (0.5 - 0.5 * cos(((x - h0) / n) * PI)) : Math.min(x - h0, n)); } else if (l.extra) { const over = x - h0, n = h1 - h0; x = over < n * 0.5 ? x : over < n * 0.5 + l.extra ? h0 + n * 0.5 + 0.0 * n : x - l.extra; } } } u = l.s + x * k; }
      if (!l.out && !l.stay && t >= l.total) { if (l.loop) { l.t -= l.total; } else { l.done = true; } }
      const w = l.w * l.w * (3 - 2 * l.w); for (const [ch, cv] of A.tracks) { let v = cv.at(u); if (l.off && (ch === 'Y' || ch === 'R' || ch === 'P')) v -= Math.round(v / TAU) * TAU; C[ch] += v * w; } if (l.done) { this.lay.splice(i--, 1); if (this.habit) this.habit = false; }
    }
    const m = this.feet.moving || this.flying ? this.move : 0; for (const [k, v] of S.stand) C[k] += v; for (const [k, v] of S.carry) C[k] += v * m; for (const [k, v] of S.ready) C[k] += v * this.alert;
    if (this.alert > 0.01 && !this.floats) { const e = this.alert * (1 - 0.5 * m); C.y -= 0.07 * e; C.er += 0.35 * e; C.tp += 0.08 * e; C.nx += 0.18 * e; C.y += sin(this.time * TAU * 1.5 * S.tempo) * 0.012 * e * S.energy; }
    this.gl = C.gl;
  }
  _habits() {
    const S = this.style, still = this.idleFor > 0.8 && !this.alert && !(this.loco.speed > 0.1) && Math.abs(this.turn) < 0.3 && !this.flying; if (this.habit && (!still || this.look) && this.lay.length) { this.release(0.18); this.habit = false; return; } if (!still || this.lay.length || this.force || this.lite) { if (!still) this.nextHabit = Math.max(this.nextHabit, this.time + 1.6 + Math.random()); return; }
    if (this.time < this.nextHabit) return; const sig = S.sig && (this.habits === 0 || Math.random() < 0.38 || !S.idles.length), n = sig ? S.sig : S.idles[(Math.random() * S.idles.length) | 0]; if (this.swim > 0.4 && !this.floats && !/look|tilt|yawn/.test(n)) return; this.habits++; const A = build(n, S.stiff ? 'blade' : this.rig.plan, { side: Math.random() < 0.5 ? -1 : 1 }); if (!A) return; this._start(A, 'habit', {}); this.habit = true; this.nextHabit = this.time + A.dur * pace(S, A) + lerp(7, 2.4, S.energy) * (0.6 + Math.random() * 0.8);
  }
  // breath, eyes, ears, glances
  _live(dt) {
    const S = this.style, C = this.C, R = this.rig, asleep = C.ey > 0.85; this.breathing += dt * S.breath * (1 + this.effort * 1.9) * (asleep ? 0.6 : 1); const br = this.breathing % 1; this.br = br < 0.42 ? ease(br / 0.42) : 1 - ease((br - 0.42) / 0.58); this.brA = (0.012 + 0.012 * this.effort + (asleep ? 0.012 : 0)) * lerp(1.1, 0.85, S.weight); this.brA *= S.deep || 1; if (C.ey > 1.5) this.brA = 0;
    if ((this.blinkT -= dt) < 0) { this.lid = 1; this.blinkT = Math.random() < 0.16 ? 0.28 : 1.6 + Math.random() * 4.5; } this.lid = Math.max(0, this.lid - dt / 0.17); const shut = clamp(Math.max(this.lidMin || 0 /* half shut eyes, set from outside (combat: the first phase of Aeonyx) */, this.lid > 0 ? sin(PI * Math.pow(this.lid, 0.8)) * 1.05 : 0, C.ey)); if (Math.abs(shut - this.lidOut) > 0.01) { this.lidOut = shut; this.info.setBlink?.(shut); } if (Math.abs(this.gl - this.glOut) > 0.01) { this.glOut = this.gl; this.info.setAct?.(this.gl); }
    // eyes are never quite still: small quick darts, mostly back to the middle, calmer when it stares at someone
    if (!this.lite && this.info.setGaze) { if ((this.gazeT = (this.gazeT ?? 0.6) - dt) < 0) { const home = Math.random() < 0.45, wide = asleep ? 0 : this.gl > 0.3 ? 0.25 : 1; this.gazeT = home ? 0.7 + Math.random() * 2.4 : 0.25 + Math.random() * 0.9; this.gzX = home ? 0 : (Math.random() * 2 - 1) * wide; this.gzY = home ? 0 : (Math.random() * 1.1 - 0.5) * 0.6 * wide; }
      const q = Math.min(1, dt * 26), x = (this.gx || 0) + ((this.gzX || 0) - (this.gx || 0)) * q, y = (this.gy || 0) + ((this.gzY || 0) - (this.gy || 0)) * q; if (Math.abs(x - (this.gx || 0)) + Math.abs(y - (this.gy || 0)) > 1e-4) { this.gx = x; this.gy = y; this.info.setGaze(x, y); } }
    for (let s = 0; s < 2; s++) this.flick[s] = Math.max(0, this.flick[s] - dt * 3.2); if (this.time > this.nextFlick) { this.nextFlick = this.time + lerp(4, 1.2, S.energy) * (0.4 + Math.random()); if (!asleep) this.flick[Math.random() < 0.5 ? 0 : 1] = 1; }
    // where to look
    const g = this.glance; let y = 0, p = 0, w = 1; if (this.look && R.head >= 0) { this.toModel(a.copy(this.look)); if (!Number.isFinite(a.x + a.y + a.z)) a.set(0, R.nP[R.head].y, 9); const h = R.nP[R.head]; b.set(a.x, a.y - h.y, a.z - h.z * 0.6); const d = Math.hypot(b.x, b.z); if (d > 1e-3) { y = Math.atan2(b.x, b.z); p = clamp(-Math.atan2(b.y, d), -0.8, 0.7); if (Math.abs(y) > 2.2) { w = 0; } y = clamp(y, -1.35, 1.35); } } else { if (this.time > g.next) { const calm = this.feet.moving || this.flying; g.next = this.time + (calm ? 1.4 : 0.9) + Math.random() * lerp(4.2, 1.5, S.energy); const c0 = Math.random() < 0.35; g.y = c0 ? 0 : (Math.random() * 2 - 1) * (calm ? 0.28 : 0.62) * S.look; g.p = c0 ? 0 : (Math.random() * 0.4 - 0.22) * (calm ? 0.4 : 1); } y = g.y; p = g.p; }
    this.lookW = damp(this.lookW, asleep || this.playing === 'faint' || this.playing === 'sleep' ? 0 : w, 5, dt); const quick = this.look ? 1 : lerp(0.8, 1.25, S.energy); this.ly.to(clamp(y + this.turn * 0.14, -1.35, 1.35) * this.lookW, dt * quick); this.lp.to(p * this.lookW, dt * quick);
  }
  // the whole body: balance, gait bounce, leaning
  _body(dt) {
    if (this.floor.on !== false) this.floor.look();
    const C = this.C, R = this.rig, S = this.style, F = this.feet, st = R.stand, k = this.wScale, G = this.ga; for (const n in G) G[n] = 0; const sl = (this.slideW = clamp(Math.max(this.slideD || 0, C.sl))); if (sl > 0.001) { C.lb = Math.max(C.lb, smooth(0, 0.5, sl)); C.tb = Math.min(C.tb, -0.1 * sl); }
    F.step(dt); this.gp = this.first ? +F.moving : damp(this.gp, F.moving ? 1 : 0, F.moving ? 10 : 8, dt); if (R.legs.length && !this.lite || F.moving) { let sum = 0; for (const n in WAVES) { const on = n === (F.gait === 'amble' ? 'walk' : F.gait === 'wave' ? 'tripod' : F.gait) ? 1 : 0; this.gw[n] = this.first ? on : damp(this.gw[n] ?? on, on, 9, dt); sum += this.gw[n]; } if (this.gp > 0.01 && !this.floats) for (const n in WAVES) { const w = (this.gw[n] / sum) * this.gp; if (w > 0.01) WAVES[n](G, F.phase * TAU, w * lerp(0.75, 1.1, smooth(0.15, 1, F.fr)), S, F); } }
    const v = this.speedW, lean = clamp(Math.atan((this.turn * v) / 9.8), -0.5, 0.5); this.bank = damp(this.bank, (this.flying ? 1.5 : this.floats || this.swim > 0.5 ? 1 : 0.55 * (R.plan === 'bug' ? 0.2 : 1)) * (lean + (this.floats || this.flying ? this.turn * 0.12 : 0)), 5, dt); const acc = clamp(this.accel / 9.8, -1.2, 1.2) * (this.flying ? 0.3 : 1), aloft = this.floats && this.wings.aloft;
    if (S.slump && this.playing === 'faint') { const k = clamp(C.dn); C.R *= 0.08; C.P += 0.2 * k; C.np += 0.55 * k; C.hp += 0.35 * k; }
    if (this.snake?.ground) { if (C.y < 0) { C.nx -= C.y * 1.2; C.y = 0; } C.nr += C.R; C.np += C.P * 0.7; C.R = C.P = 0; } // a snake cannot crouch: its neck gathers instead
    let y = C.y + G.y * S.bounce, P = C.P + G.P - this.pitchS.to(acc * (R.plan === 'bug' ? 0.05 : aloft ? 0.32 : 0.13), dt), Y = C.Y, Rr = C.R + G.R + (this.flying || this.floats ? beyond(-this.bank, this.wR) : -this.bank), x = C.x, z = C.z; const T = this.time;
    // on a hillside the body leans with the ground; animals on two legs only a little
    const tilt = this.floor.on === false ? 0 : -Math.atan(this.floor.gk) * (this.snake ? 1 - this.snake.w : R.legs.length > 2 ? 0.88 : lerp(0.22, 0.95, sl)) * (1 - F.air); this.hill = this.first ? tilt : damp(this.hill, tilt, 9, dt); this.hillY = this.first ? this.floor.at(this.pivot.z) : damp(this.hillY, this.floor.on === false ? 0 : this.floor.at(this.pivot.z), 9, dt); P += this.hill;
    if (R.legs.length <= 2 && R.legs.length && F.moving) P += lerp(0.05, S.stiff ? 0.09 : R.plan === 'bird' ? 0.16 : 0.26, smooth(0.5, 1.7, F.fr)) * this.gp * (1 - sl); this.lying = this.floats ? 0 : smooth(0.35, 1, C.dn) * (1 - smooth(0.35, 0.9, Math.abs(Rr))); this.ndN = lerp(this.nd.n, this.ndL.n, this.lying); this.ndH = lerp(this.nd.h, this.ndL.h, this.lying); if (C.nd > 0 && !this.snake) P += this.nd.P * C.nd * (1 - this.lying); this.jolt.to(0, dt); y += clamp(this.jolt.x, -0.12, 0.12);
    if (this.flyW > 0.01) { const w = this.flyW, fast = smooth(2, 6.5, v), beat = this.wings.down || 0, bird = R.plan === 'bird'; const lie = bird ? clamp(this.axisUp - 0.08, 0, 1.4) : 0.02; P += w * (this.flyP = lerp(bird ? Math.min(-0.2, lie - 0.85) : -0.3, lie, Math.max(fast, this.dive)) + beyond(-clamp(this.vertical * 0.05, -0.5, 0.45) * lerp(0.5, 1, fast) + 0.4 * this.dive, this.wP)); y += w * (beat * 0.11 * this.wings.amp * lerp(1, 0.5, S.weight) - 0.05); if (!this.gliding) y += w * 0.05 * sin(T * 1.9); }
    if (this.floats) { const L = this.unit; y += (0.05 * sin(T * TAU * 0.21 * S.tempo + 1) + 0.02 * sin(T * TAU * 0.37)) * L / st * (this.speedW > 1 ? 0.7 : 1.3) * (this.wings.aloft ? 0.5 : 1); P += beyond(-clamp(this.vertical * 0.09, -0.7, 0.7), this.wP); Rr += 0.045 * sin(T * TAU * 0.13 * S.tempo) * S.sway; x += 0.02 * sin(T * TAU * 0.11); } else if (this.swim > 0.02) { P += this.swim * (S.stiff ? (this.level = (this.axisUp - 0.1) * lerp(0.74, 1, smooth(0.2, 2, v))) + 0.05 * this.wings.need * cos(this.wings.phase * TAU - 0.6) : R.plan === 'biped' || R.plan === 'bird' ? 0.18 : -0.1 + 0.03 * sin(T * 2.2)) + beyond(-clamp(this.vertical * 0.08, -0.6, 0.6), this.wP) * this.swim; y += this.swim * 0.06 * sin(T * 1.7); }
    if (!this.flying && F.air > 0.1 && this.swim < 0.3 && !this.floats) P += beyond(-clamp(this.vertical * 0.035, -0.3, 0.28) + (this.wings.list.length ? 0.35 * this.dive : 0), this.wP) * F.air; if (C.sh > 0.01) { const s = C.sh * 0.02; Rr += sin(T * 71) * s * 1.6; x += sin(T * 63 + 1) * s * 0.35; }
    if (!F.moving && !F.air && R.legs.length && !this.alert) { const w = sin(T * TAU * 0.07 * S.tempo + 2) * 0.6 + sin(T * TAU * 0.031) * 0.4; x += (w * 0.028 * R.half) / this.unit * (1 - clamp(C.dn)); Rr += w * 0.011; }
    y += (this.br - 0.4) * this.brA * 0.7; const dn = clamp(C.dn); let drop = 0; if (dn > 0) { const co = cos(Rr), si = sin(Rr), up = Math.hypot(R.bodyR * co, R.half * si) * 0.96; drop = dn * (this.floats ? R.cy + this.baseY - up : this.pivot.y + this.baseY - up); }
    if (aloft) { // a hummingbird: the body lies flatter the faster it goes, throws its tail against every stop, and never quite hangs still: tiny darts from spot to spot
      const fast = smooth(0.8, 8, v), D3 = (this.darts ||= [new Spring(3.4, 0.62), new Spring(3.4, 0.62), new Spring(3.4, 0.62)]); P += fast * clamp(this.axisUp - 0.35, 0, 0.8); C.tp += clamp(this.accel * 0.05, -0.5, 0.4) + 0.12 * fast; C.ty += clamp(this.turn * 0.32, -0.7, 0.7); this.hP0 = P;
      if (T > (this.dartAt || 0)) { this.dartAt = T + 0.5 + Math.random() * 1.7; const w = v > 0.6 || this.lay.length ? 0 : S.energy; (this.dartTo ||= V()).set((Math.random() - 0.5) * 0.34 * w, (Math.random() - 0.5) * 0.3 * w, (Math.random() - 0.5) * 0.26 * w); } const to = this.dartTo; x += D3[0].to(to.x, dt); y += (D3[1].to(to.y, dt) * this.unit) / st; z += D3[2].to(to.z, dt); Rr -= clamp(D3[0].v * 0.12, -0.3, 0.3); P += clamp(D3[2].v * 0.12, -0.3, 0.3); this.hoverP = -P;
    }
    let raise = 0; if (sl > 0.001) { const lie = this.axisUp - 0.12, f0 = (this.frontR ||= this._front(lie)); P += sl * lie; drop = lerp(drop, this.pivot.y + this.baseY - f0, sl); Rr += 0.05 * sl * sin(T * 5.2); } if (S.stiff && this.swim > 0.02) raise = this.swim * (0.42 * R.H - this.pivot.y - this.baseY); if (S.stiff) z -= (0.34 * R.H * Math.max(sl, this.swim)) / this.unit; /* lying down, the middle of the body stays where the feet were */ if (R.props.length) raise += this.perchW * (R.propTop || 0) + (1 - this.perchW) * R.clear * (1 - clamp(C.dn)) * (1 - F.air) * (1 - sl); // off its branch or stump it stretches its legs, so that wings and tail stay clear of the ground
    this.bodyP = P; this.flyN = S.outstretched ? this.flyW * smooth(1.5, 5, v) : 0; F.settle(dt); euler(this.Gq, P, Y, Rr); this.GqI.copy(this.Gq).invert(); const pv = this.pivot; this.Gt.copy(pv).applyQuaternion(this.Gq).multiplyScalar(-1).add(pv); a.set(x * this.unit + G.x * R.half, y * st - drop - F.sag, z * this.unit); if (Math.abs(Y) > 1e-4) a.applyAxisAngle(UP, Y); this.Gt.add(a); this.Gt.y += this.baseY + this.floor.up + this.hillY * (1 - F.air) + raise; this.Wq.copy(this.wq).multiply(this.Gq);
    this.gP = G.P; this.hP = G.P + this.hill * 0.5 + (R.plan === 'bird' ? this.flyP * this.flyW * 1.25 : 0) + (S.stiff ? 1.3 * (sl * (this.axisUp - 0.12) + (1 - sl) * this.swim * (this.level || 0)) : aloft ? this.hP0 * 0.9 : 0); this.toes = 1.05 * sl + (S.stiff ? 0.9 * this.swim : 0); this.gR = G.R - this.bank * 0.5; this.wings.update(dt); this.arms.update(dt); this.wingLift = C.dn > 0.2 ? 0 : clamp(-this.vertical * 0.02, -0.1, 0.25) * F.air * (this.flying ? 0 : 1 - this.dive) + 0.03 * this.effort * this.br; this.sweep = this.flying ? smooth(6, 15, v) * 0.8 + clamp(-this.vertical * 0.05, 0, 0.7) : 0; this.floatW = this.floats ? 1 : 0; this.stepNow = false; if (this.tread) this.springs.shift = this.shift; else this.springs.shift = null;
  }
  // ------------------------------------------------------------------------------------------------ every bone, from the body outwards
_rise(i) { const R = this.rig, k = i === R.neck[R.neck.length - 1] ? R.head : R.neck[R.neck.indexOf(i) + 1]; return Math.atan2(R.nP[k].y - R.nP[i].y, R.nP[k].z - R.nP[i].z); } // how steeply neck bone i points upwards when standing
  _solve(dt) {
    const R = this.rig, D = this.D, P = this.P, K = this.kind, C = this.C, S = this.style, G = this.ga, acc = this.acc, T = this.time, st = R.stand, n = R.n; const ly = this.ly.x, lp = this.lp.x, sw = this.swimWave = (this.swimWave || 0) + dt * TAU * (S.wave === 'vertical' ? 0.32 : 0.55) * S.tempo * (0.55 + 0.55 * clamp(this.speedW / 4, 0, 2.2)), swA = (S.wave === 'vertical' ? 0.24 : 0.3) * S.sway * (0.32 + 0.68 * smooth(0, 3, this.speedW));
    this.steady = this.snake ? 0 : S.steady; const cp = C.sp + G.flex, cy = C.sy + G.cy + this.turn * 0.05 * clamp(this.speedW / 2) * (R.legs.length > 2 ? 1 : 0.3), cr = C.sr + G.cr, hy = G.hy, hr = G.hr; const bird = R.plan === 'bird'; if (this.snake) { this.snake.solve(dt); for (const i of R.snake) acc[i].copy(D[i]).multiply(q.copy(this.D0[i]).invert()); acc[0].identity(); }
    for (let i = 0; i < n; i++) {
      const kd = K[i]; if (kd === SKIP || kd === SNAKE) continue; const p = R.parent[i], A = acc[i]; if (p < 0) { P[0].copy(R.off[0]); A.identity(); D[0].copy(this.D0[0]); if (this.snake) P[0].copy(this.P[0]); continue; }
      if (kd === LEG) { this.feet.solve(this.at[i], dt); this._after(this.at[i].d.b); continue; } if (kd === WING) { this.wings.solve(this.at[i], acc[p]); this._after(this.at[i].d.b); continue; } if (kd === TENT) { this.arms.solve(this.at[i], dt); this._after(this.at[i].c.b); continue; }
      P[i].copy(R.off[i]).applyQuaternion(D[p]).add(P[p]); const f = this.f[i], o = this.at[i]; let spring = true;
      switch (kd) {
        case HIPS: euler(A, -G.flex * 0.7 + C.sp * -0.25, hy, hr); break;
        case SPINE: euler(A, cp * f - G.flex * 0.7 * (1 - f), lerp(hy, cy, f), lerp(hr, cr, f)); if (R.fish.length > 1 || this.floats) A.premultiply(q.identity()); break;
        case FISH: { const w = sw - f * (S.wave === 'vertical' ? 3.6 : 5), am = swA * (0.12 + 0.88 * f * f) * (f < 0.2 ? 0.5 : 1); const back = f * f; if (S.wave === 'vertical') euler(A, sin(w) * am + C.tp * back + cp * f * 0.6 + C.tc * back * f, -C.ty * back - this.turn * 0.16 * back + C.sy * (1 - f), 0); else euler(A, C.tp * back * 0.8 + cp * f * 0.5 + 0.04 * sin(w * 0.5), sin(w) * am - C.ty * back - this.turn * 0.24 * back + C.sy * (1 - f) + C.tc * back * f, 0); break; }
        case NECK: { const m = o.n, s = this.steady * f, bend = m > 1 ? -cos(PI * ((o.j + 0.5) / m)) : -0.55, ndp = C.nd * this.ndN * f; let up = C.sp * 0.8 + G.flex * (1 - s) - this.hP * s * (m > 1 ? 1 : 0.6) + C.np * (m > 1 ? 0.35 + 0.65 * f : 0.85) + C.nx * bend * 0.62 + G.reach * bend + ndp + G.nod * f + lp * 0.35 * f; if (this.flyN > 0.001) up = lerp(up, (o.e0 ??= this._rise(i)) - 0.06 - this.bodyP + (C.np + lp) * 0.3 * f, this.flyN); /* a long neck is held out straight in flight */ euler(A, up, C.sy + G.cy * (1 - s) + C.ny * f + ly * 0.52 * f + (m > 3 ? sin(T * 0.7 * S.tempo - o.j * 0.5) * 0.05 * f : 0), (C.sr + G.cr) * (1 - s) - this.gR * s + C.nr * f); if (C.sh > 0.01) A.premultiply(euler(q, 0, sin(T * 66 + o.j) * C.sh * 0.05, 0)); break; }
        case HEAD: { const s = this.steady, m = R.neck.length, base = this.snake ? 0 : m ? 0.75 : 0.35; let e = C.hp + C.np * (m ? 0.55 : 0.6) + C.nd * this.ndH + lp * 0.75 + C.sp * 0.4 - this.hP * s - (m ? 0 : G.nod) + C.nx * (m === 1 ? 0.12 : 0); if (this.snake) e = C.hp + lp * 0.6 + (this.D0headP || 0); euler(A, e, C.hy + C.sy * base + C.ny * (this.snake ? 0 : 1) + ly * (this.snake ? 0.5 : 0.92), C.hr + C.nr * 0.8 - this.gR * s + (this.look ? 0 : ly * -0.06)); if (this.snake) { A.multiply(this._snakeHead(p)); if (C.nd > 0.001) { const N = this.snake.b.length - 1; A.slerp(euler(q, C.hp, C.hy, C.hr * 0.5), C.nd); A.premultiply(q.setFromAxisAngle(UP, (this.snake.heading(N, 1, C) - this.snake.face[N]) * C.nd)); } } if (C.sh > 0.01) A.premultiply(euler(q, 0, sin(T * 66 + 2) * C.sh * 0.05, sin(T * 58) * C.sh * 0.05)); break; }
        case JAW: A.copy(acc[p]); euler(q, (Math.max(-0.12, C.jw) * 0.6 * S.gape + this.effort * 0.12 * this.br + 0.012 * this.br), 0, 0); q2.copy(this.D0[p]); A.multiply(q2).multiply(q); A.multiply(q2.invert()); spring = false; break;
        case PETAL: o.w = damp(o.w, clamp(C.jw * S.gape), 30 / (1 + 0.22 * o.j), dt); q.setFromAxisAngle(o.axis, 0.9 * o.w + 0.02 * this.br); q2.copy(this.D0[p]); A.copy(acc[p]).multiply(q2).multiply(q).multiply(q2.invert()); spring = false; break;
        case TAIL: { const j = o.j, w = T * TAU * lerp(0.42, 0.2, S.weight) * S.tempo - j * 0.62, live = (0.05 + 0.09 * S.energy) * S.tailAmp * (1 - 0.6 * clamp(C.dn)) * (this.lite ? 0.7 : 1), gait = F_(this) * 0.12 * sin(this.feet.phase * TAU - 1 - j * 0.5), up = this.flyW * -0.05; const fall = 1 - 0.45 * f; euler(A, (C.tp + up) * (0.45 + 0.55 * f) + C.tc * f * f * 1.5 + (-G.flex * 0.7 - this.gP * 0.4) * fall + sin(w * 0.63 + 1) * live * 0.35 * f, -(C.ty * (0.35 + 0.65 * f)) - (sin(w) * live * (0.35 + 0.85 * f) + gait * S.sway) + hy * fall - this.turn * 0.1 * f, hr * fall * 0.6); break; }
        case TRUNK: { const j = o.j; euler(A, 0, 0, 0); A.copy(acc[p]); this.turnBy(A, sin(T * 1.1 * S.tempo - j * 0.7) * 0.05 - (C.nd > 0.3 ? 0.12 * f : 0) + C.tc * 0.2 * f - C.jw * 0.1, sin(T * 0.8 - j * 0.6) * 0.07, 0); break; }
        case EAR: { const s = o.e.side, first = o.j === 0, long = o.n > 4, fl = this.flick[s > 0 ? 1 : 0], fk = fl > 0 ? sin(fl * PI * 3) * fl : 0; A.copy(acc[p]); this.turnBy(A, (first ? -C.er * (long ? 0.55 : 0.75) : long ? -C.er * 0.05 : 0) + (first && !long ? G.y * 0.6 : 0) + (long ? sin(T * 1.5 - o.j * 0.5) * 0.03 : 0), first ? s * (-0.25 * fk + clamp(ly * s, 0, 1) * 0.12) : 0, first ? s * (0.22 * fk - C.er * 0.2) : long ? s * sin(T * 1.1 - o.j * 0.45 + s) * 0.03 : 0); break; }
        case ARM: this._arm(i, o, A, acc[p], p); break;
        case SPIN: { A.copy(acc[p]); o.w = (o.w || 0) + dt * (0.35 + 0.9 * clamp(C.gl) + 0.12 * this.speedW) * S.tempo * (S.spin ? S.spin * (o.low ??= 1 + 0.12 * ((parseInt(/\d+$/.exec(R.names[i])?.[0]) || 1) - 1)) : 1); /* a whirlwind turns faster than a mobile, its lower rings most of all */ q.setFromAxisAngle(o.axis, o.w); A.multiply(q); D[i].copy(acc[p]).multiply(this.D0[i]).multiply(q2.setFromAxisAngle(o.axis, o.w)); A.copy(D[i]).multiply(q2.copy(this.D0[i]).invert()); continue; }
        case ROOT: A.identity(); break;
        default: A.copy(acc[p]); if (K[p] === ROOT && /^ghost/.test(R.names[i])) A.copy(this.GqI).multiply(euler(q, this.bodyP, C.Y, 0)); /* a ghost stays upright when its body rolls over */ if (o?.l && o.n > 1) this.turnBy(A, sin(T * 1.2 * S.tempo - o.j * 0.6) * 0.03 * f, sin(T * 0.9 - o.j * 0.6 + 1) * 0.035 * f, 0);
      }
      D[i].copy(A).multiply(this.D0[i]); if (kd === TAIL && !this.floats && !this.feet.air) { if (C.dn > 0.05) this._lay(i, o, smooth(0.1, 0.9, C.dn) * 0.9); this._floor(i, o); }
      if (spring && this.springs.by[i]) this.springs.apply(i, dt); if (spring && (this.springs.by[i] || kd === TAIL)) A.copy(D[i]).multiply(q2.copy(this.D0[i]).invert());
    }
    this.springs.reset = false;
  }
  _after(l) { for (const i of l) this.acc[i].copy(this.D[i]).multiply(q2.copy(this.D0[i]).invert()); }
  /** A resting animal lets its tail down to the ground. */
  _lay(i, o, w) { const R = this.rig, e = b.copy(o.j + 1 < o.n ? R.off[R.tail[o.j + 1]] : (o.end ||= this._far(i).sub(R.p[i]))).applyQuaternion(this.D[i]).applyQuaternion(this.Gq), up = Math.asin(clamp(e.y / Math.max(1e-4, e.length()), -1, 1)), want = o.j < 2 ? -0.5 : 0; c.set(0, 0, -0.35 * e.length()).applyQuaternion(this.Gq); const hx = e.x + c.x, hz = e.z + c.z; c.set(hz, 0, -hx); if (c.lengthSq() < 1e-8) return; c.normalize().applyQuaternion(this.GqI); q.setFromAxisAngle(c, (up - want) * w); this.D[i].premultiply(q); }
  /** Keeps a tail from sinking into the ground. */
  _floor(i, o) { const R = this.rig, r = this.thick[o.j] * 0.9, e = b.copy(o.j + 1 < o.n ? R.off[R.tail[o.j + 1]] : (o.end ||= this._far(i).sub(R.p[i]))), l = e.length(); e.applyQuaternion(this.D[i]).applyQuaternion(this.Gq); a.copy(this.P[i]); this.gMul(a); const y = a.y + e.y; if (y >= r || l < 1e-3) return; const flat = Math.hypot(e.x, e.z), now = Math.atan2(e.y, flat), want = Math.asin(clamp((r - a.y) / l, -0.95, 0.75)); if (want <= now) return; c.set(-e.z, 0, e.x); if (c.lengthSq() < 1e-8) return; c.normalize().applyQuaternion(this.GqI); q.setFromAxisAngle(c, want - now); this.D[i].premultiply(q); }
  /** Arms of animals that stand on two legs: swing against the legs, and act. */
  _arm(i, o, A, pa, p) {
    const C = this.C, S = this.style, R = this.rig, s = o.m.side, r = s > 0, w = r ? C.rw : C.lw; let l = (r ? C.aR : C.aL) + w * (r ? C.ry : C.ly) * 1.25, out = (r ? C.sR : C.sL) + w * (r ? C.rx : C.lx) * 0.5, el = r ? C.bR : C.bL; A.copy(pa); const T = this.time, F = this.feet;
    if (o.j === 0) { const sw = this.gp * (R.plan === 'bug' ? 0.05 : F.gait === 'hop' ? 0.1 : lerp(0.22, 0.6, smooth(0.5, 1.8, F.fr))) * sin(F.phase * TAU + (r ? 0 : PI) + 0.6), fly = this.flyW * 0.5; l += sw - fly + this.swim * 0.7 * sin(T * 3 + (r ? 0 : PI)); out += 0.03 * sin(T * TAU * S.breath) + F.air * 0.35 * (1 - this.swim) + 0.04 * this.br; this.turnBy(A, -l, 0, s * out); } else if (o.j === 1) { const e = el + this.gp * lerp(0.1, 0.7, smooth(0.5, 1.6, F.fr)); q.copy(pa); A.multiply(euler(q, -e, 0, 0)); } else { A.multiply(euler(q, 0.15 * sin(T * 1.3 + s) * 0.3, 0, 0)); }
  }
  /** A body of the water: long ones never coil up. */
  float() { this.afloat = true; if (this.snake) this.snake = new Snake(this); }
  _snakeHead(p) { return q2.copy(this.acc[p]).slerp(ID, 0.25 + 0.45 * this.snake.w); }
  /** Raised part of a snake or long dragon: sway, strike, look. t 0..1 from the ground to the head. */
  lineAdd(i, t, j, breath) {
    const C = this.C, S = this.style, T = this.time, d = this.D[i], e = smooth(0, 0.85, t), sway = 0.09 * S.sway * (1 - 0.6 * this.snake.w); const col = lerp(this.snake.col[j], 1, this.snake.ground ? this.snake.w : 1); let p = (C.np * e * 0.9 - C.nx * (cos(PI * clamp(t)) * 0.75 + (C.nx < 0 ? 0.3 : 0.1))) * col + breath * 0.012 * e + this.lp.x * 0.3 * e, up1 = 1 - C.nd, y = C.ny * e * up1 + sin(T * 0.9 * S.tempo - t * 1.6) * sway * e * up1 + this.ly.x * 0.45 * e; const r = (C.nr * e + sin(T * 0.7 - t) * 0.03 * e) * up1; d.premultiply(euler(q, p, y, r)); if (C.nd > 0.001 && !this.snake.wet) this.snake.lay(j, t, d, C); if (C.sh > 0.01) d.premultiply(euler(q, 0, sin(T * 60 + j) * C.sh * 0.012, 0));
  }
  // ------------------------------------------------------------------------------------------------ hand the pose to the skeleton
  _write() {
    const R = this.rig, D = this.D, P = this.P, B = this.bones; for (let i = 0; i < R.n; i++) { const o = B[i], p = R.parent[i]; if (!o) continue; if (p < 0) { o.quaternion.copy(this.Gq).multiply(D[i]); o.position.copy(P[i]).applyQuaternion(this.Gq).add(this.Gt); } else o.quaternion.copy(D[p]).invert().multiply(D[i]).normalize(); }
    const b0 = this.breath; if (b0 >= 0 && !this.lite) { const s = 1 + (this.br - 0.4) * this.brA * 1.6; B[b0].scale.setScalar(s); for (const k of this.kidsOf) { B[k].scale.setScalar(1 / s); B[k].position.copy(R.off[k]).multiplyScalar(1 / s); } } const h = R.head; if (h >= 0 && this.headScale !== 1) B[h].scale.setScalar(this.headScale * (b0 >= 0 && !this.lite && this.kidsOf.includes(h) ? B[h].scale.x : 1));
    this.floor.write(B); for (const i of R.props) B[i].scale.setScalar(Math.max(1e-4, this.perchW));
    for (const w of this.wings.list) if (!w.flip && !w.bug) { const i = w.d.b[0], s = 1 - (w.skin ? 0.2 : 0.07) * this.wings.fold; B[i].scale.setScalar((this.kidsOf.includes(i) && !this.lite ? B[b0].scale.x ** -1 : 1) * s); } // a closed wing gathers its skin
  }
}
const TOLD = new Set(), ID = Q(), UP = V(0, 1, 0), F_ = (an) => an.gp;
/** What is still missing of a wanted tilt when the owner has already tilted the whole body by has. */
const beyond = (want, has) => (want > 0 ? Math.max(0, want - Math.max(0, has)) : Math.min(0, want - Math.min(0, has)));
const real = (x) => (Number.isFinite(x) ? x : 0);
function tipOf(R, i) { const k = R.kids[i].filter((x) => R.tail.includes(x)); if (k.length) return R.p[k[0]]; const cl = R._cloud([i]); let far = null, d = 0; for (const o of cl) { const l = o.distanceTo(R.p[i]); if (l > d) { d = l; far = o; } } return far || V(0, 0, -0.05).add(R.p[i]); }

/** Body motion that belongs to each gait. ph: stride in radians (left hind foot lands at 0). Values in leg lengths and radians. */
const WAVES = {
  walk(G, ph, w, S) { const r = S.roll; G.y += w * 0.022 * cos(2 * (ph - 1.9)); G.hr += w * 0.05 * r * cos(ph - 5.15); G.cr += w * 0.05 * r * cos(ph - 0.44); G.hy += w * 0.075 * S.sway * cos(ph); G.cy += w * -0.06 * S.sway * cos(ph - 1.57 + PI) * 1; G.nod += w * 0.05 * cos(2 * (ph - 2.4)); G.x += w * -0.05 * r * cos(ph - 2.0); },
  trot(G, ph, w, S) { G.y += w * 0.055 * cos(2 * (ph - 3.02)); G.flex += w * 0.035 * cos(2 * (ph - 3.0)); G.hy += w * 0.05 * S.sway * cos(ph); G.cy -= w * 0.05 * S.sway * cos(ph); G.nod += w * 0.03 * cos(2 * (ph - 3.6)); G.cr += w * 0.02 * S.roll * sin(ph); },
  gallop(G, ph, w, S) { G.y += w * 0.115 * cos(ph - 5.97); G.P += w * -0.1 * cos(ph - 2.2); G.flex += w * 0.2 * cos(ph - 5.97); G.nod += w * 0.07 * cos(ph - 5.2); G.hy += w * 0.03 * cos(ph); },
  bound(G, ph, w, S) { G.y += w * 0.17 * cos(ph - 5.97); G.P += w * -0.16 * cos(ph - 2.1); G.flex += w * 0.34 * cos(ph - 5.97); G.nod += w * 0.1 * cos(ph - 5.2); },
  two(G, ph, w, S) { G.y += w * 0.03 * cos(2 * (ph - 1.88)); G.x += w * -0.12 * S.roll * cos(ph - 1.88); G.R += w * 0.045 * S.roll * cos(ph - 1.88); G.hr += w * -0.06 * S.roll * cos(ph - 1.88); G.hy += w * 0.12 * S.sway * cos(ph); G.cy -= w * 0.14 * S.sway * cos(ph); G.cr += w * 0.03 * cos(ph - 1.88); if (S.bob) { const t = frac(ph / PI + 0.1), hold = t < 0.68 ? 1 - 2 * (t / 0.68) : -1 + 2 * ease((t - 0.68) / 0.32); G.reach += w * -S.bob * hold; } },
  run2(G, ph, w, S) { G.y += w * 0.09 * cos(2 * (ph - 2.85)); G.hy += w * 0.16 * S.sway * cos(ph); G.cy -= w * 0.2 * S.sway * cos(ph); G.P += w * 0.03 * cos(2 * (ph - 1.2)); G.nod += w * -0.03 * cos(2 * (ph - 1.2)); G.hr += w * -0.05 * cos(ph - 1.1); if (S.bob) G.reach += w * -S.bob * 0.4 * cos(2 * ph); },
  hop(G, ph, w, S, F) { const t = frac(ph / TAU), d = Math.max(0.2, F.duty), h = 0.34 * Math.min(1.2, S.hop || 0.8) * lerp(0.7, 1.25, smooth(0.5, 1.8, F.fr)); if (t < d) { const u = t / d; G.y -= w * 0.16 * sin(PI * u); G.flex += w * 0.24 * sin(PI * u); G.P += w * (0.1 * sin(PI * u) - 0.12 * smooth(0.5, 1, u)); } else { const u = (t - d) / (1 - d); G.y += w * h * 4 * u * (1 - u); G.flex += w * (-0.16 * sin(PI * u)); G.P += w * (-0.12 + 0.24 * u); } },
  tripod(G, ph, w, S) { G.y += w * 0.03 * cos(2 * ph); G.R += w * 0.02 * S.roll * cos(ph); G.cy += w * 0.03 * S.sway * cos(ph); G.P += w * 0.012 * sin(2 * ph); },
};
