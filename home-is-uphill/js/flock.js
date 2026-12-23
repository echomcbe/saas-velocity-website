// Tobba's sheep: they graze, look up when you come, and move off a little if you get too close.
import { Beast, fetchBeast } from './beasts.js';
import { PASTURE } from './meet.js';
import { rng } from './world.js';
const hyp = Math.hypot, clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export class Flock {
  constructor(scene, land) { this.scene = scene; this.land = land; this.list = []; this.ground = (x, z) => land.at(x, z); this.t = 0; this.ring = 0; }
  async load(loader, layers) { if (this.wait) return this.wait; return this.wait = fetchBeast(loader, 'sheep', layers).then(L => { if (!L) return; const r = rng(77), Q = PASTURE; for (let i = 0; i < 7; i++) { const b = new Beast(L, this.scene), a = i * 2.4 + r(), d = Q.r * Math.sqrt((i + .6) / 7) * .9, k = i > 4 ? .56 + r() * .08 : .92 + r() * .14; b.g.scale.setScalar(k); b.size = k; b.at(Q.x + Math.sin(a) * d, Q.z + Math.cos(a) * d, r() * 6.28); b.rest = 'eat'; this.list.push({ b, st: 'eat', t: r() * 9, long: 6 + r() * 12, i, lamb: i > 4 ? i - 5 : -1 }); } }); }
  // on(what, sheep): a bleat or the bell. bell: the lost bell is back on its young sheep.
  update(dt, w, eye, on, bell) {
    const Q = PASTURE, far = hyp(w.x - Q.x, w.z - Q.z); for (const a of this.list) a.b.show(far < 210 && !this.off); if (far > 150 || this.off) return; this.t += dt; const slow = far > 60; if (slow && (this.skip = (this.skip || 0) + dt) < .12) return; const h = slow ? this.skip : dt; this.skip = 0;
    for (const a of this.list) { const b = a.b, d = hyp(b.x - w.x, b.z - w.z); a.t += h; if (d < (w.v > 3 ? 5 : 2.4) && a.st !== 'run') { a.st = 'run'; a.t = 0; const x = b.x - w.x, z = b.z - w.z, l = hyp(x, z) || 1; let X = b.x + x / l * 6, Z = b.z + z / l * 6; if (hyp(X - Q.x, Z - Q.z) > Q.r) { const s = Math.atan2(X - Q.x, Z - Q.z) + (a.i % 2 ? .7 : -.7); X = Q.x + Math.sin(s) * Q.r * .85; Z = Q.z + Math.cos(s) * Q.r * .85; } a.to = [X, Z]; on('bleat', a); }
      if (a.st === 'run') { const l = b.to(h, a.to[0], a.to[1], 3.4, 6); if (l < .4 || a.t > 4) { a.st = 'look'; a.t = 0; a.long = 2 + a.i * .3; } }
      else if (a.st === 'walk') { const l = b.to(h, a.to[0], a.to[1], a.lamb >= 0 ? .95 : .62, 1.8); if (l < .25 || a.t > 16) { a.st = 'eat'; a.t = 0; a.long = 7 + (a.i * 37 + this.t) % 12; } }
      else { b.stop(h); b.rest = a.st === 'look' ? 'look' : 'eat'; if (a.st === 'look' && d < 16) b.face(h, w.x, w.z, 1.4); if (a.t > a.long) { a.t = 0; const r = Math.abs(Math.sin(this.t * 1.7 + a.i * 9)); if (a.st === 'eat' && r < .3) { a.st = 'look'; a.long = 2.5 + r * 8; if (r < .1) on('bleat', a); } else { a.st = 'walk'; const m = a.lamb >= 0 ? this.list[a.lamb].b : null, s = r * 40 + a.i, k = m ? 1.1 : 1.5 + r * 3.2, o = m || b; let X = o.x + Math.sin(s) * k, Z = o.z + Math.cos(s) * k; const l = hyp(X - Q.x, Z - Q.z); if (l > Q.r) { X = Q.x + (X - Q.x) / l * Q.r * .9; Z = Q.z + (Z - Q.z) / l * Q.r * .9; } a.to = [X, Z]; } } }
      // round the stones and the trees, nose first
      for (const f of [.62, 0, -.3]) { const p = { x: b.x + Math.sin(b.yaw) * f * b.size, z: b.z + Math.cos(b.yaw) * f * b.size }, x = p.x, z = p.z; if (w.push(p)) { b.x += p.x - x; b.z += p.z - z; if (a.st === 'walk' && (a.stuck = (a.stuck || 0) + h) > .8) { a.stuck = 0; a.t = 0; const s = b.yaw + (a.i % 2 ? 1.5 : -1.5); a.to = [b.x + Math.sin(s) * 2.4, b.z + Math.cos(s) * 2.4]; } } }
      for (const o of this.list) { if (o === a) continue; const x = b.x - o.b.x, z = b.z - o.b.z, l = hyp(x, z), m = .8 * (b.size + o.b.size) * .5; if (l < m && l > .01) { b.x += x / l * (m - l) * .3; b.z += z / l * (m - l) * .3; } }
      if (bell && a.i === 1 && b.v > .3 && (this.ring -= h) < 0) { this.ring = .42 + Math.abs(Math.sin(this.t * 7)) * .5; on('clank', a); } b.set(h, this.ground, eye); }
  }
  // Nobody stands inside a sheep.
  part(w) { for (const a of this.list) { const b = a.b, x = w.x - b.x, z = w.z - b.z, d = hyp(x, z), m = .5 * b.size + .1; if (d < m && d > .01) { const X = b.x + x / d * m, Z = b.z + z / d * m; if (w.free(X, Z)) { w.x = X; w.z = Z; } } } }
  show(on) { this.off = !on; for (const a of this.list) a.b.show(on); }
}
