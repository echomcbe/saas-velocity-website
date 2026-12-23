// What all drills share: the yard as a small map (x right, z away from the way in), the clock, the count, the marks, beats for the display.
import * as THREE from 'three';
import { clamp, lerp, angDiff } from '../../util.js';
import { Kit, Mark } from './parts.js';

export const MEDALS = [0.4, 0.65, 0.85], READY = 3, DONE = 1.1;
const W = new THREE.Vector3();

export class Drill {
  /** T = game.training, yard {id, x, y, z, yaw, w, d, cls}, body = the creature you wear, ring = its entry, hard 0..1 */
  constructor(T, yard, body, ring, hard) {
    this.T = T; this.g = T.g; this.C = T.g.combat; this.yard = yard; this.body = body; this.ring = ring; this.hard = hard; this.cos = Math.cos(yard.yaw); this.sin = Math.sin(yard.yaw); this.marks = []; this.phase = 'ready'; this.t = -READY; this.end = 0; this.secs = 35; this.beats = []; this.streak = 0; this.kit = new Kit(this.g, this.look()); this.fxs = new Set();
    this.girth = this.C.girth(body); this.front = this.C.front(body); this.s = this.C.reachOf(body); this.tall = body.height || 1.6;
  }
  look() { return this.yard.cls || this.ring && this.g.data.byId[this.ring.id]?.cls || 'light'; }
  get cls() { return this.g.data.byId[this.ring.id]?.cls || 'light'; }
  mix(easy, hard) { return lerp(easy, hard, this.hard); }
  // ---------- the yard as a map
  at(x, z, out) { const Y = this.yard; return out.set(Y.x + x * this.cos + z * this.sin, Y.y, Y.z - x * this.sin + z * this.cos); }
  lx(p) { return (p.x - this.yard.x) * this.cos - (p.z - this.yard.z) * this.sin; }
  lz(p) { return (p.x - this.yard.x) * this.sin + (p.z - this.yard.z) * this.cos; }
  get mx() { return this.lx(this.body.pos); } get mz() { return this.lz(this.body.pos); }
  /** Metres of the body above the floor of the yard. */
  get my() { return this.body.pos.y - this.yard.y; }
  get W2() { return this.yard.w / 2; } get D2() { return this.yard.d / 2; }
  far(m) { return Math.hypot(m.lx - this.mx, m.lz - this.mz); }
  mark(o) { return new Mark(this, o); }
  // ---------- count
  /** One thing done: 2 very well, 1 done, -1 missed or struck. */
  score(got, at = null, word = '') {
    this.streak = got > 0 ? this.streak + 1 : 0; const g = this.g; if (at) { const p = W.copy(at.pos || at); if (at.pos) p.y += (at.height || 1.5) + 0.5; if (word) g.fx?.number?.(p, word, { kind: got > 1 ? 'perfect' : got > 0 ? 'word' : 'block', size: 0.9 }); } if (got > 1) g.audio?.play?.('beat', { gain: 0.7, rate: 1 + Math.min(12, this.streak) * 0.035 }); this.T.hitSaid(got, this.streak);
  }
  burst(p, size = 1, cls = this.kit.cls) { this.g.fx?.burst?.(p, { cls, size, power: 0.7, ground: false }); }
  sound(n, at, gain = 0.8, rate = 1) { this.g.audio?.play?.(n, at ? { pos: at.pos || at, gain, rate } : { gain, rate }); }
  /** Keeps the stop function of an effect, so that nothing burns on when the drill ends. */
  keep(stop) { if (typeof stop === 'function') this.fxs.add(stop); return stop; }
  drop(stop) { if (typeof stop !== 'function') return; this.fxs.delete(stop); stop(); }
  // ---------- clock
  update(dt) {
    this.t += dt; if (this.phase === 'ready' && this.t >= 0) { this.phase = 'go'; this.t = 0; this.go?.(); this.sound('match_start', null, 0.7); } if (this.phase === 'go') { this.tick(dt); if (this.t >= this.secs || this.over) { this.phase = 'done'; this.end = DONE; this.stopAll?.(); for (const m of this.marks) m.fall(); } } else if (this.phase === 'done') this.end -= dt; this.show?.(dt); for (const m of this.marks) m.update(dt);
  }
  tick() {} rating() { return 0; }
  result() { return clamp(this.rating()); }
  dispose() { for (const s of this.fxs) s(); this.fxs.clear(); for (const m of this.marks) m.free(); this.marks.length = 0; this.clean?.(); this.kit.dispose(); }
}
export { clamp, lerp, angDiff, THREE };
