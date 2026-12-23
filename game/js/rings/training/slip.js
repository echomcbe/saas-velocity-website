// Slip: things of the class of this village come at you. Standing still never works, walking away is worth one, and a dodge in the last moment is worth two.
//   shot   from one of four throwers at the fence, a line on the ground shows its way      roll   something big and round crosses the whole yard      sweep   a long bar as wide as the yard: there is no way round it, only through
// The dodge is the real one (combat.missed gives the perfect dodge with its slow moment). A hit pushes and is heard, but never takes life.
import { Drill, clamp, THREE } from './drill.js';
import { build, box, cyl, ball, cone, hoop } from './parts.js';

const V = new THREE.Vector3(), DIR = new THREE.Vector3();
// what rolls and what flies in each village: [shape, first colour, second colour]
const LOOK = { fire: ['rock', '#3a2a26', '#ff7a2a'], water: ['drop', '#2f8fc4', '#bfeaff'], ice: ['drop', '#e6f4ff', '#9fd4f5'], earth: ['rock', '#a07748', '#6e4f30'], leaf: ['bale', '#6f9440', '#c9b25a'], magic: ['gem', '#8b5bd6', '#e0b8ff'], sky: ['bale', '#cfe3ea', '#7fb8c9'], electric: ['wheel', '#6d727c', '#ffd83a'], fairy: ['bale', '#f2a7c8', '#fff0c8'], dark: ['gem', '#3b3350', '#9a7be0'], light: ['wheel', '#caa04a', '#fff3c0'], poison: ['drop', '#7fae3a', '#d6f07a'] };
const ROLL = { rock: (r, a, b) => [[ball(r, 1), a, 0, 0, 0, 0.3, 0.2, 0], [ball(r * 0.42, 0), b, r * 0.62, r * 0.3, 0], [ball(r * 0.4, 0), b, -r * 0.5, -r * 0.45, r * 0.3], [ball(r * 0.36, 0), b, 0, r * 0.3, -r * 0.72]], drop: (r, a, b) => [[ball(r, 2), a], [hoop(r * 0.99, r * 0.07, 24, 5), b, 0, 0, 0, 0, Math.PI / 2], [hoop(r * 0.99, r * 0.07, 24, 5), b]], bale: (r, a, b) => [[cyl(r, r, r * 2, 14), a, 0, 0, 0, 0, 0, Math.PI / 2], [hoop(r * 1.01, r * 0.07, 18, 5), b, r * 0.5, 0, 0, 0, Math.PI / 2], [hoop(r * 1.01, r * 0.07, 18, 5), b, -r * 0.5, 0, 0, 0, Math.PI / 2]], gem: (r, a, b) => [[ball(r, 0), a], [ball(r * 0.8, 0), b, 0, 0, 0, 0.6, 0.6, 0]], wheel: (r, a, b) => [[hoop(r * 0.86, r * 0.16, 24, 6), a, 0, 0, 0, 0, Math.PI / 2], [box(r * 0.16, r * 1.6, r * 0.16), b], [box(r * 0.16, r * 0.16, r * 1.6), b], [cyl(r * 0.24, r * 0.24, r * 0.6, 10), a, 0, 0, 0, 0, 0, Math.PI / 2]] };

export class Slip extends Drill {
  constructor(...a) {
    super(...a); this.name = 'Slip'; this.secs = 38; const K = this.kit, L = LOOK[K.cls] || LOOK.earth; this.flying = []; this.next = 0.6; this.count = 0; this.R = clamp(this.tall * 0.42, 0.62, 1.5); this.mach = this.mark({ r: 0.4, h: 1, x: 0, z: this.D2 + 2 }); this.mach.fall();
    const pot = K.geo('pot', () => build([[cyl(0.5, 0.66, 0.5, 10), '#6b5138', 0, 0.25], [cyl(0.24, 0.4, 0.95, 10), L[1], 0, 0.95, 0.24, 0.95], [hoop(0.27, 0.07, 14, 5), L[2], 0, 1.22, 0.62, 0.95 - Math.PI / 2], [box(0.12, 0.7, 0.12), '#4a3828', 0.42, 0.72, 0], [box(0.12, 0.7, 0.12), '#4a3828', -0.42, 0.72, 0]])); this.pots = [[-1, -0.35], [-1, 0.8], [1, 0.8], [1, -0.35]].map(([x, z]) => { const m = K.mesh(pot, K.solid), q = { m, x: x * (this.W2 - 0.4), z: z * (this.D2 - 0.6), kick: 0, up: 0 }; this.at(q.x, q.z, m.position); return q; });
    this.gRoll = K.geo('roll', () => build(ROLL[L[0]](this.R, L[1], L[2]))); this.gShot = K.geo('shot', () => build([[ball(0.3, 1), L[2]], [cone(0.2, 0.9, 7), L[1], 0, 0, -0.5, -Math.PI / 2]])); const w = this.yard.w - 1, h = clamp(this.tall * 0.55, 0.7, 1.6); this.barH = h; this.gBar = K.geo('bar', () => build([[cyl(0.17, 0.17, w, 9), L[1], 0, h, 0, 0, 0, Math.PI / 2], ...[-1, -0.5, 0, 0.5, 1].map((q) => [hoop(0.32, 0.09, 12, 5), L[2], q * (w / 2 - 0.4), h, 0, 0, Math.PI / 2]), [box(0.5, h, 0.3), '#5d4630', -w / 2, h / 2], [box(0.5, h, 0.3), '#5d4630', w / 2, h / 2]])); this.pool = { roll: [], shot: [], bar: [] };
  }
  take(kind) { let m = this.pool[kind].pop(); if (!m) m = this.kit.mesh({ roll: this.gRoll, shot: this.gShot, bar: this.gBar }[kind], this.kit.solid); m.visible = true; return m; }
  back(q) { q.m.visible = false; this.pool[q.kind].push(q.m); }
  /** The warning is a promise: what it shows is where the thing goes, and when it is over the thing is there. */
  send() {
    const n = this.count++, r = this.C.rng(), hard = this.hard, kind = n < 2 ? 'shot' : n % 5 === 4 ? 'bar' : r < 0.42 + hard * 0.05 ? 'roll' : 'shot', q = { kind, m: this.take(kind), t: 0, done: false, got: 0, near: 1e9 }, v = this.body.vel, lead = 0.25 + hard * 0.3, tx = this.mx + (v ? v.x * this.cos - v.z * this.sin : 0) * lead, tz = this.mz + (v ? v.x * this.sin + v.z * this.cos : 0) * lead; const cls = this.kit.cls, bw = this.W2, bd = this.D2;
    if (kind === 'shot') { const P = this.pots.reduce((b, p) => { const d = Math.hypot(p.x - this.mx, p.z - this.mz) + this.C.rng() * 9; return !b || d < b.d ? { p, d } : b; }, null).p; q.pot = P; q.wait = this.mix(0.8, 0.55); q.v = this.mix(15, 20); q.x = P.x; q.z = P.z; q.r = 0.42; P.kick = 1; q.y0 = 1.3; const d = Math.hypot(tx - P.x, tz - P.z) || 1; q.dx = (tx - P.x) / d; q.dz = (tz - P.z) / d; q.len = d + 9; q.land = q.wait + d / q.v; q.m.visible = false; this.sound('windup', { pos: P.m.position }, 0.5); }
    else if (kind === 'roll') { const side = this.C.rng() < 0.5, s = this.C.rng() < 0.5 ? -1 : 1; q.wait = this.mix(0.95, 0.7); q.v = this.mix(9.5, 13); q.r = this.R; if (side) { q.x = s * (bw + 0.6); q.z = clamp(tz, -bd + 1, bd - 1); q.dx = -s; q.dz = 0; q.len = bw * 2 + 1.2; } else { q.x = clamp(tx, -bw + 1, bw - 1); q.z = bd + 0.6; q.dx = 0; q.dz = -1; q.len = bd * 2 + 1.2; } q.y0 = this.R; q.land = q.wait + Math.abs((q.x - this.mx) * q.dx + (q.z - this.mz) * q.dz) / q.v; this.sound('windup', { pos: this.at(q.x, q.z, V) }, 0.7, 0.8); }
    else { q.wait = this.mix(1.1, 0.8); q.v = this.mix(8, 10.5); q.r = 0.3; const s = this.mz > 0 ? -1 : 1; q.x = 0; q.z = s * (bd + 0.2); q.dx = 0; q.dz = -s; q.len = bd * 2 + 0.4; q.y0 = 0; q.land = q.wait + Math.abs(q.z - this.mz) / q.v; this.sound('warn_hard', null, 0.5); }
    q.yaw = Math.atan2(q.dx, q.dz) + this.yard.yaw; this.place(q); if (kind !== 'bar') { this.at(q.x, q.z, V); V.y += 0.05; q.stop = this.keep(this.g.fx?.telegraph?.('line', { pos: V.clone(), yaw: q.yaw, length: q.len, radius: q.r + 0.12, width: (q.r + 0.12) * 2, time: q.wait + 0.1, cls, soft: kind === 'shot' })); }
    q.beat = { at: this.t + q.land, act: 'dodge', got: 0 }; if (this.beats.length < 60) this.beats.push(q.beat); this.flying.push(q);
  }
  place(q) { const m = q.m, bar = q.kind === 'bar'; this.at(q.x, q.z, m.position); m.position.y += q.y0; if (bar) { m.rotation.set(0, this.yard.yaw, 0); m.position.y -= (1 - clamp(q.t / (q.wait * 0.8))) * (this.barH + 0.4); } else if (q.kind === 'roll') { m.rotation.set(0, 0, 0); m.rotation.order = 'YXZ'; m.rotation.y = q.yaw; m.rotation.x = q.go ? q.go / q.r : 0; m.position.y -= (1 - clamp(q.t / (q.wait * 0.7))) * q.r * 2.2; } else { m.rotation.order = 'YXZ'; m.rotation.set(0, q.yaw, 0); m.rotation.z = this.t * 9; } }
  /** Does it touch the body now? */
  touches(q) {
    const C = this.C, b = this.body; if (this.my > (q.kind === 'bar' ? this.barH + 0.3 : q.kind === 'roll' ? q.r * 2 : 2.4)) return 9; if (q.kind !== 'bar') { this.at(q.x, q.z, V); return C.edge(b, V.x, V.z) - q.r; } const h = C.hullOf(b), k = Math.cos(b.yaw - this.yard.yaw); let m = 1e9; for (let i = 0; i < h.length; i++) { const d = Math.abs(this.mz + k * h[i].f - q.z) - h[i].r - q.r; if (d < m) m = d; } return m;
  }
  tick(dt) {
    if ((this.next -= dt) <= 0 && this.t < this.secs - 2.4) { this.send(); this.next = this.mix(1.75, 1.12) * (0.85 + this.C.rng() * 0.3) + (this.count % 5 === 4 ? 0.35 : 0); if (this.hard > 0.55 && this.count % 4 === 3) this.next *= 0.45; }
    for (let i = this.flying.length - 1; i >= 0; i--) {
      const q = this.flying[i]; q.t += dt; if (q.t < q.wait) { this.place(q); continue; } if (!q.go) { q.go = 0.001; q.m.visible = true; this.sound(q.kind === 'shot' ? 'throw' : 'swing_heavy', q.m.position, 0.6); if (q.pot) this.burst(this.at(q.pot.x, q.pot.z, V).setY(V.y + 1.3), 0.7); }
      const n = Math.ceil(q.v * dt / 0.4); for (let k = 0; k < n; k++) { const l = q.v * dt / n; q.x += q.dx * l; q.z += q.dz * l; q.go += l; const d = this.touches(q); if (d < q.near) q.near = d; if (d < 0 && !q.done) { this.meet(q); if (q.gone) break; } } this.place(q); if (q.gone || q.go >= q.len) this.finish(q, i);
    }
  }
  meet(q) {
    const C = this.C, b = this.body, T = b.fight; if (T.iT > 0) { const was = T.wasPerfect; if (!was) C.missed(b, this.mach, {}); q.got = Math.max(q.got, T.wasPerfect ? 2 : 1); q.slip = true; return; } if (q.slip) return; /* it is still passing through the dodge */
    DIR.set(q.dx * this.cos + q.dz * this.sin, 0, q.dz * this.cos - q.dx * this.sin); if (T.guard && q.kind === 'shot') { const hp = b.hp, n = C.hit(this.mach, b, { power: 4, cls: this.kit.cls, kind: 'bolt', kb: 3, stag: 4, proj: true, at: V.copy(b.pos).addScaledVector(DIR, -2) }); b.hp = Math.max(hp, b.hp); q.got = n === -1 ? 2 : 1; q.done = q.gone = true; return; }
    q.got = -1; q.done = true; const heavy = q.kind !== 'shot'; T.push.x += DIR.x * (heavy ? 10 : 5); T.push.z += DIR.z * (heavy ? 10 : 5); if (T.act) C.endAction(T.act); T.hands?.drop(T); T.combo = 0; T.flinchT = heavy ? 0.4 : 0.22; T.mercy = T.flinchT + 0.4; C.play(b, heavy ? 'stagger' : 'hit'); C.hitstop(0.05); C.shake(heavy ? 0.35 : 0.2, 0.2); this.sound('hit', b); this.burst(C.chest(b, V), heavy ? 1.5 : 0.9); if (q.kind === 'shot') q.gone = true;
  }
  finish(q, i) {
    this.flying.splice(i, 1); this.drop(q.stop); this.back(q); if (q.kind === 'roll' && !q.gone) this.burst(q.m.position, 1); let got = q.got || (this.my > 2.4 ? 0 : 1); if (!got && !this.high) { this.high = true; this.g.fx?.number?.(this.C.chest(this.body, V), 'Stay low. The air is another lesson', { kind: 'word', size: 0.9 }); } q.beat.got = got || -1; this.score(got || -1);
  }
  stopAll() { for (const q of this.flying) { this.drop(q.stop); q.m.visible = false; } this.flying.length = 0; }
  show(dt) { const on = this.phase !== 'done'; for (const p of this.pots) { p.up += ((on ? 1 : 0) - p.up) * Math.min(1, dt * 7); p.kick = Math.max(0, p.kick - dt * 1.6); this.at(p.x, p.z, p.m.position); p.m.position.y -= (1 - p.up) * 1.6; const l = this.mx - p.x, z = this.mz - p.z; p.m.rotation.y = this.yard.yaw + Math.atan2(l, z); p.m.scale.set(1 + p.kick * 0.1, 1 - p.kick * 0.14, 1 + p.kick * 0.1); } }
  rating() { let n = 0, s = 0; for (const b of this.beats) if (b.got) { n++; s += Math.max(0, b.got); } return n ? s / (2 * n) : 0; }
}
