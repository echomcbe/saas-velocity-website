// Strike: rings on posts rise in the rhythm of your own combo. The light ones fall to any blow, the last one of each round is stone and only gives way to the heavy blow that ends the combo.
// The rhythm comes from the body: a cat gets three quick ones, a bear slow ones, arms four. What it teaches without saying so: do not hammer the key, and know where your heavy blow is.
import { Drill, clamp, THREE } from './drill.js';
import { build, box, cyl, hoop } from './parts.js';
import { comboFor } from '../../combat/moves.js';

const PLACES = { 3: [[-1, 0], [1, 0.15], [0, 1.15]], 4: [[-1, 0], [1, 0.1], [-0.6, 0.95], [0.5, 1.25]] };
export class Strike extends Drill {
  constructor(...a) {
    super(...a); this.name = 'Strike'; this.secs = 36; const T = this.C.state(this.body), L = T.combo3 || comboFor(this.body), k = T.tempo || 1; this.steps = L; this.win = this.mix(0.13, 0.085); const K = this.kit, h = clamp(this.tall * 0.95, 0.9, 6), r = clamp(h * 0.27, 0.26, 1.5); this.r = r; this.h = h;
    const post = K.geo('post', () => build([[cyl(r * 0.2, r * 0.26, h * 0.62, 8), '#7a5a3a', 0, h * 0.31], [hoop(r, r * 0.2, 20, 6), K.color, 0, h * 0.78], [cyl(r * 0.84, r * 0.84, r * 0.16, 16), '#efe2c0', 0, h * 0.78, 0, Math.PI / 2], [cyl(r * 0.3, r * 0.3, r * 0.24, 12), K.color, 0, h * 0.78, 0, Math.PI / 2], [cyl(r * 0.95, r * 1.1, h * 0.05, 12), '#5d4630', 0, h * 0.025]])), H = h * 1.12, R = r * 1.25;
    const stone = K.geo('stone', () => build([[box(R * 1.7, H * 0.86, R * 0.9), '#8d8a84', 0, H * 0.43], [box(R * 1.86, H * 0.1, R * 1.05), '#6f6b66', 0, H * 0.05], [box(R * 1.86, H * 0.1, R * 1.05), '#a5a19a', 0, H * 0.88], [hoop(R * 0.62, R * 0.14, 20, 6), K.color, 0, H * 0.5, R * 0.46], [hoop(R * 0.62, R * 0.14, 20, 6), K.color, 0, H * 0.5, -R * 0.46], [cyl(R * 0.2, R * 0.2, R * 1.06, 10), K.glow, 0, H * 0.5, 0, Math.PI / 2]]));
    const ring = K.geo('close', () => new THREE.RingGeometry(0.93, 1, 40).rotateX(-Math.PI / 2)), n = L.length; this.pool = []; for (let i = 0; i < n * 2; i++) { const last = i % n === n - 1, g = K.group(); K.mesh(last ? stone : post, K.solid, g); const m = this.mark({ r: last ? R : r, h: last ? H : h, root: g, hurt: (o, f, q) => this.struck(q, o) }); m.last = last; m.beat = null; const c = K.mesh(ring, K.light('close' + i, K.glow, 0)); c.renderOrder = 3; m.close = c; this.pool.push(m); }
    this.plan(L, k, n);
  }
  /** All beats are known before the first one: a drummer does not make it up on the way. */
  plan(L, tempo, n) {
    const P = PLACES[n] || PLACES[3], a = 0.75 + this.girth * 1.05 + this.r, X = Math.max(1, this.W2 - a - 2), Z = Math.max(1, this.D2 - a * 1.2 - 1.6), slow = this.mix(1.75, 1.25); let t = 1.1, x = 0, z = -this.D2 * 0.35, dir = 0, i = 0; const rnd = this.C.rng;
    while (t < this.secs - 1.6 && i < 60 - n) { // a new place, never on the spot, never far
      let nx = 0, nz = 0, d = 0, tries = 0; do { const q = dir + (rnd() - 0.5) * 3.4, l = Math.min(3.2 + this.front + rnd() * 2.4, X + Z); nx = clamp(x + Math.sin(q) * l, -X, X); nz = clamp(z + Math.cos(q) * l, -Z, Z); d = Math.hypot(nx - x, nz - z); } while (d < Math.min(3, X) && ++tries < 12); dir = Math.atan2(nx - x, nz - z); const s = Math.sin(dir), c = Math.cos(dir);
      for (let j = 0; j < n; j++, i++) { const S = L[j], q = P[j], ox = q[0] * a * 0.72, oz = q[1] * a; if (j) { const B = L[j - 1]; t += Math.max(0.4, (B.a + B.r * 0.3 + S.w) / tempo * slow); } this.beats.push({ at: t - S.w / tempo, act: 'attack', got: 0, land: t, heavy: j === n - 1, x: nx + c * ox + s * oz, z: nz - s * ox + c * oz, yaw: dir, state: 0, i, early: j ? Math.min(0.3, (t - this.beats[this.beats.length - 1].land) * 0.55) : 0.3 }); } x = nx + s * a; z = nz + c * a; t += this.mix(1.45, 1.05) + (this.front > 2 ? 0.25 : 0);
    }
  }
  tick() {
    const n = this.pool.length; for (const b of this.beats) { if (b.state === 0 && this.t > b.land - 0.62) { b.state = 1; const m = this.pool[b.i % n]; m.beat = b; m.yaw = this.yard.yaw + b.yaw; m.put(b.x, b.z); m.rise(); m.hold = true; if (b.i % this.steps.length === 0 && !this.C.busy(this.body)) this.body.fight.combo = 0; this.sound('ui_move', m, 0.35, b.heavy ? 0.6 : 1.1); } if (b.state === 1) { const m = this.pool[b.i % n]; if (this.t > b.land - b.early) m.hold = false; if (this.t > b.land + (b.heavy ? 0.75 : 0.45)) { b.state = 2; b.got = -1; m.fall(); m.beat = null; this.score(-1); } } if (b.state === 0) break; }
  }
  struck(m, o) {
    const b = m.beat; if (!b || b.state !== 1) return; const A = this.body.fight.act; if (A && A === this.used && b.i !== this.usedAt) return; /* one blow, one ring: a wide swing does not take the next one with it */ if (b.heavy && !o.heavy && !o.finisher) { if (!m.told || this.t - m.told > 0.4) { m.told = this.t; this.sound('shell_hold', m, 0.6); if (!this.toldHeavy) { this.toldHeavy = true; this.g.fx?.number?.(m.pos.clone().setY(m.pos.y + m.height + 0.4), 'The last blow is the heavy one', { kind: 'word', size: 0.9 }); } } return; }
    const off = Math.abs(this.t - b.land), got = off <= this.win ? 2 : 1; b.state = 2; b.got = got; this.used = A; this.usedAt = b.i; m.fall(); m.beat = null; this.burst(m.pos.clone().setY(m.pos.y + m.height * 0.7), b.heavy ? 1.6 : 0.9); if (b.heavy) this.g.fx?.shockwave?.(m.pos, { cls: this.kit.cls, radius: 1.6 + this.r * 2, wall: false }); this.score(got, m, got > 1 ? (b.heavy ? 'Right on it' : 'On the beat') : '');
  }
  show() { const calm = this.g.settings?.v.reducedMotion; for (const m of this.pool) { const b = m.beat, c = m.close, q = b ? (b.land - this.t) / 0.62 : -1, on = b && q > -0.3; c.visible = !!on; if (!on) continue; const r = m.radius * (1.5 + Math.max(0, q) * (calm ? 1.2 : 2.6)); c.position.set(m.pos.x, m.pos.y + 0.06, m.pos.z); c.scale.setScalar(r); c.material.opacity = q > 0 ? 0.35 + 0.6 * (1 - q) : 0.9 * (1 + q / 0.3); } }
  rating() { let n = 0; for (const b of this.beats) n += Math.max(0, b.got); return this.beats.length ? n / (2 * this.beats.length) : 0; }
}
