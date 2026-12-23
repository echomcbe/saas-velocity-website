// What a storm does to somebody hanging on a cliff: hands get wet and start to slide, and stones come down past them.
import * as T from '../vendor/three.module.js';
import { rockMat } from './wall.js';
import W0 from './words-sky.js';
const W = W0.wall, V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), R = Math.random, any = l => l[Math.floor(R() * l.length)], $ = id => document.getElementById(id);
const WHEN = [1.1, 1.35, 1.55, 1.7, 1.95, 2.1, 2.2, 2.35, 2.45, 2.6, 2.7, 2.95, 3.1, 3.3, 3.45, 3.7, 3.9, 4.2, 4.6]; // when each stone comes over the edge
const M = new T.Matrix4(), S3 = V(), N = 14; // how many stones at most
export class WallStorm {
  constructor(c, parts) {
    this.c = c; this.slick = 0; this.t = -1; this.sh = 0; this.part = -1; this.wait = 1e9; this.list = []; this.on = !c.lv.key && c.wallN > 0; this.button(); if (!this.on) return;
    const P = parts.rock_moss_set_01, mat = this.mat = rockMat('rock_moss_set_01', P[0].m, { key: 'wallfall' }); this.sets = [0, 3].map(i => { const k = P[i % P.length], b = V(); k.g.computeBoundingBox(); k.g.boundingBox.getSize(b); const m = new T.InstancedMesh(k.g, mat, N); m.k = 1 / Math.max(b.x, b.y, b.z); m.mid = k.g.boundingBox.getCenter(V()); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = true; c.wall.group.add(m); return m; });
  }
  button() { let b = $('dry'); if (!b) { b = document.createElement('button'); b.id = 'dry'; b.type = 'button'; b.textContent = W.dry; b.hidden = true; const p = $('peg'); p.parentNode.insertBefore(b, p); } b.onclick = () => { b.blur(); this.dry(); }; this.b = b; }
  off() { this.b.hidden = true; if (this.mine) this.c.cl.drop(); this.mine = null; for (const m of this.sets || []) { m.removeFromParent(); m.dispose(); } if (this.mat) this.mat.dispose(); this.c.cl.tuck = 0; }
  // Both hands are holding on, and nothing is moving.
  get still() { const c = this.c; return !c.cl.free && !c.arm && !c.cl.job && !c.cl.hand.some(k => k.t < 1 && !k.quiet); }
  get ledge() { const c = this.c; return c.s.h.some(i => c.lv.holds[i].t === 'rest'); }
  how(k) { const g = this.c.game; return k[g.touch ? 'touch' : g.pad ? 'pad' : 'keys']; }
  // ---------- wet hands
  dry() { const c = this.c; if (this.mine || !c.ready || c.over || c.cl.fall || !this.still || !(c.wet || this.slick > .05)) return; const h = c.lv.holds; this.mine = { kind: 'dry', t: 0, i: h[c.s.h[0]].t === 'small' ? 0 : h[c.s.h[1]].t === 'small' ? 1 : 0, n: 0 }; c.wake(); c.game.snd.fx('go'); }
  hands(dt) {
    const c = this.c, g = c.game, cl = c.cl, m = this.mine, live = c.ready && !c.over && !cl.fall; if (!live) { if (m) this.mine = null; this.b.hidden = true; if (cl.fall) this.slick = Math.min(this.slick, .3); return; }
    if (m) {
      if (m.held && (!cl.free || cl.free.i !== m.i)) { this.mine = null; return; } m.t += dt; if (m.t < 0) return; m.held = 1; const s = m.i ? 1 : -1, q = cl.S.v, at = c.holds.grip(c.s.h[m.i], m.i, c.s.h[0] === c.s.h[1]);
      if (m.kind === 'dry') { const u = m.t, k = clamp(u * 4, 0, 1), w = Math.sin(u * 34) * .055 * k; cl.drag(m.i, V(q.x + s * .4 + w, q.y - .34 + Math.abs(w) * .7, q.z + .14)); if (u > .22 && (m.d = (m.d || 0) - dt) < 0) { m.d = .06; const p = c.world(cl.hand[m.i].p); g.bits.add(p.x, p.y, p.z, (R() - .5) * 1.6, R() * .8 - .2, R() * 1.2, .012, .5, [.75, .82, .9], .8); } if (u > .62) { cl.drop(); m.held = 0; if (m.n++ < 1) { m.i = 1 - m.i; m.t = -.4; } else { this.mine = null; this.slick = 0; g.snd.fx('grab'); g.tell(any(W.dried), { s: 2.6 }); } } }
      else { cl.drag(m.i, V(at.x + s * .03, at.y - .05 - Math.min(.55, m.t * m.t * 3.4), at.z + .05 + m.t * .16)); if (m.t > .55) { cl.drop(); this.mine = null; this.slick = .5; g.snd.fx('grab'); } } return;
    }
    const wet = c.wet && !this.dryRock(), hang = !this.ledge; this.slick = clamp(this.slick + dt * (wet && hang ? c.s.h.some(i => c.lv.holds[i].t === 'small') ? .088 : .056 : c.wet ? -.12 : -.3), 0, 1.2);
    if (this.slick > .5 && !this.taught) { this.taught = 1; g.tell(this.how(W.wet), { s: 6 }); } if (this.slick > .8 && !this.late && this.still) { this.late = 1; g.tell(W.late, { s: 2.4 }); g.snd.fx('strain', .4); } if (this.slick < .5) this.late = 0; cl.tired = Math.max(cl.tired, (this.slick - .6) * 3);
    if (this.slick >= 1.15 && this.still) { const h = c.lv.holds, i = h[c.s.h[1]].t === 'small' && h[c.s.h[0]].t !== 'small' ? 1 : h[c.s.h[0]].t === 'small' ? 0 : R() < .5 ? 0 : 1; this.mine = { kind: 'slip', t: 0, i }; c.queue = null; c.grip = Math.max(.02, c.grip - .42); g.snd.fx('slip'); g.buzz(45); this.sh = .5; } const show = this.slick > .3; if (this.b.hidden === show) this.b.hidden = !show; this.b.classList.toggle('hot', this.slick > .8);
  }
  // Under a roof of rock the holds stay dry.
  dryRock() { const c = this.c, w = c.wall, q = c.cl.S.v; let out = -9; for (let y = .5; y < 2.6; y += .3) out = Math.max(out, w.mid(q.x, q.y + y)); const roof = out > w.mid(q.x, q.y) + .55; if (roof && c.wet && !this.saidRoof && this.slick > .2) { this.saidRoof = 1; c.game.tell(W.roof, { s: 4 }); } return roof; }
  // ---------- stones
  plan(dt) {
    const c = this.c, k = c.part(); if (k !== this.part) { this.part = k; this.wait = k > 0 ? 7 + R() * 7 : 1e9; } if (!c.ready || c.over || c.cl.fall || this.ledge || this.t >= 0) return; if ((this.wait -= dt) < 0) { this.wait = 1e9; this.start(); }
  }
  start() { const c = this.c, g = c.game; this.t = 0; this.big = null; this.done = 0; this.n = 0; g.tell(W.middle + (g.save.told.includes('wallfall') ? '' : ' Keep both hands on.'), { s: 3.2 }); g.told('wallfall'); g.snd.out('groan', 0, .1, .8); g.snd.out('clatter', .5, .3, .4); g.snd.sting('scare'); }
  drop(big) {
    const c = this.c, w = c.wall, q = c.cl.S.v, side = R() < .5 ? -1 : 1, x = big ? q.x + side * .12 : q.x + side * (.6 + R() * R() * 2.6), y = q.y + 5 + R() * 2.4, z = Math.max(w.mid(q.x, q.y), w.z(x, y)) + (big ? 1.15 : .4 + R() * .5), s = big ? .72 : .14 + R() * R() * .6; const o = { x, y, z, vx: big ? 0 : (R() - .5) * .8, vy: -1.5 - R() * 2.5, vz: 0, s, big, set: R() < .5 ? 0 : 1, q: new T.Quaternion().setFromEuler(new T.Euler(R() * 6, R() * 6, 0)), ax: V(R() - .5, R() - .5, R() - .5).normalize(), w: 3 + R() * 7, last: 0 }; this.list.push(o); if (big) this.big = o;
  }
  stones(dt) {
    const c = this.c, g = c.game, cl = c.cl, q = cl.S.v, w = c.wall; if (this.t >= 0) {
      this.t += dt; const t = this.t, when = WHEN; if (R() < dt * 34 && t < 4.6) { const p = c.world(V(q.x + (R() - .5) * 3, q.y + 3.4 + R(), 0)); p.z = c.wall.group.position.z + w.z(q.x, q.y + 3) + .2; g.bits.add(p.x, p.y, p.z, (R() - .5) * .8, -1.5, R() * .7, .025 + R() * R() * .07, 1.6, [.34, .3, .27], 1, 1); if (R() < .45 && t > .9) g.bits.add(p.x, p.y - R(), p.z + .15, (R() - .5) * .5, -1.4 - R(), .35, .5 + R() * .7, 2.2, [.56, .51, .46], .2); }
      while (this.n < when.length && t > when[this.n]) { this.drop(this.n === 9); this.n++; } if (this.big && !this.done && this.big.y < q.y + .35) { this.done = 1; const ok = this.still && !this.mine; this.sh = ok ? .55 : 1; g.snd.out('whoosh', 0, 0, 1); if (ok) { this.say = t + 1.3; } else { cl.drop(); c.arm = null; this.mine = null; c.queue = null; c.grip -= .55; g.buzz(80); g.snd.fx('tumble'); g.tell(W.hit, { s: 3 }); if (c.grip <= .06) { c.grip = .6; c.fall(); } } } if (this.say && t > this.say) { this.say = 0; g.tell(any(W.safe), { story: true, s: 4 }); g.snd.sting('safe'); } if (t > 7 && !this.list.length) this.t = -1;
    }
    const tuck = this.t >= 0 && !this.done && this.still ? 1 : 0; cl.tuck = (cl.tuck || 0) + (tuck - (cl.tuck || 0)) * Math.min(1, dt * 5); if (!this.list.length) { for (const m of this.sets) m.visible = false; return; }
    for (const o of this.list) {
      o.vy -= 9.5 * dt; o.x += o.vx * dt; o.y += o.vy * dt; o.z += o.vz * dt; o.last += dt; const f = w.z(o.x, o.y) + o.s * .42; if (o.z < f) { o.z = f; if (o.last > .12) { o.last = 0; const v = Math.min(9, -o.vy); o.vz = .7 + R() * .28 * v; o.vy *= .62; o.vx += (R() - .5) * 1.6; if (o.big) o.vx = 0; o.w = 5 + R() * 9; const p = c.world(V(o.x, o.y, o.z - o.s * .4)); g.bits.chips(p, 4, [.36, .32, .28]); g.bits.puff(p, 5, [.56, .51, .46], .3 + o.s * .9, 1, .34); if (Math.abs(o.y - q.y) < 6) g.snd.out('clatter', 0, clamp((o.x - q.x) * .4, -1, 1), .25 + o.s); } } else o.vz -= 1.4 * dt; o.q.premultiply(Q.setFromAxisAngle(o.ax, o.w * dt));
    }
    this.list = this.list.filter(o => o.y > q.y - 9); for (const m of this.sets) m.count = 0; for (const o of this.list) { const m = this.sets[o.set]; if (m.count >= N) continue; const k = o.s * m.k; S3.setScalar(k); M.compose(V(o.x, o.y, o.z).sub(m.mid.clone().multiplyScalar(k).applyQuaternion(o.q)), o.q, S3); m.setMatrixAt(m.count++, M); } for (const m of this.sets) { m.visible = m.count > 0; m.instanceMatrix.needsUpdate = true; }
  }
  update(dt, eye) {
    if (!this.on) return; this.T = (this.T || 0) + dt; this.plan(dt); this.stones(dt); this.hands(dt); if (this.sh > .004) { this.sh *= Math.exp(-dt * 3.2); if (eye) { const k = this.sh * (this.c.game.calm ? .1 : 1), t = this.T; eye.p.x += Math.sin(t * 41) * .035 * k; eye.p.y += Math.sin(t * 53 + 1) * .05 * k; eye.t.y += Math.sin(t * 47 + 2) * .04 * k; } }
  }
}
const Q = new T.Quaternion();
