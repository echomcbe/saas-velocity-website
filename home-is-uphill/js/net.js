// The last safe place. If a walker ends up under the ground, off the map, or somewhere with no way out at all, he is brought back with a short fade.
// It only acts after looking at every way on, step by step, so it never comes in ordinary walking. The same on every island.
import { lead, steep } from './footing.js';
import { PACE } from './walk.js';
const hyp = Math.hypot, LINES = ['Nothing leads on from there. I climb back to where I came from.', 'That was a dead end. Back to the path, then.'];
export class Net {
  constructor(J) {
    this.J = J; this.safe = null; this.busy = false; this.still = [0, 0, 0]; this.wide = [0, 0, 0]; this.t = 0; this.at = 0; this.n = 0; this.own = []; // own: places with their own way out, [x, z, r]
    J.w.anew = () => J.way(); const begin = J.begin, watch = J.watch; J.begin = () => { begin.call(J); this.start(); }; J.watch = () => { watch.call(J); const dt = Math.min(.1, Math.max(0, J.t - this.at)); this.at = J.t; if (dt > 0) this.tick(dt); };
  }
  // Is he doing something with rules of its own?
  get away() { const J = this.J, c = J.castle; return !!(J.cave || J.sat || J.chat || J.fish || J.reach || J.danger || J.gl || J.trial.out || J.glide.on || J.lift.mode || J.swim.on || J.tale && J.tale.busy || c && c.up || J.g.mode() !== 'walk' || J.w.down > .05); }
  mine(x, z) { return this.own.some(q => hyp(q[0] - x, q[1] - z) < q[2]); }
  // Can somebody stand here, and does a way lead on?
  good(x, z) { const w = this.J.w; if (![x, z].every(Number.isFinite) || Math.abs(x) > 1500 || Math.abs(z) > 1500 || !(w.ground(x, z) > PACE.sea + .03) || w.shut && w.shut(x, z) || !w.inside(x, z)) return false; const p = { x, z }; w.push(p); if (hyp(p.x - x, p.z - z) > .5 || steep(w, x, z) > .1) return false; return this.mine(x, z) || lead(w, x, z) !== null; }
  // The nearest place on a trail that is open now.
  home(x, z) { const J = this.J, w = J.w, all = w.ways || [], k0 = J.step.trail; let b = null, d = 1e18; for (const only of [0, 1]) { for (let i = 0; i < all.length; i++) { const [k, p] = all[i]; if (only ? k !== k0 : !(w.roam || w.open >> k & 1)) continue; const q = Number.isFinite(x) && Number.isFinite(z) ? (p[0] - x) ** 2 + (p[1] - z) ** 2 : i; if (q < d && w.ground(p[0], p[1]) > .5 && !(w.shut && w.shut(p[0], p[1]))) { d = q; const n = all[i + 1] && all[i + 1][0] === k ? all[i + 1][1] : p; b = { x: p[0], z: p[1], yaw: Math.atan2(n[0] - p[0], n[1] - p[1]) }; } } if (b) break; } return b; }
  start() { const J = this.J, w = J.w; this.busy = false; this.still = [w.x, w.z, 0]; this.wide = [w.x, w.z, 0]; this.safe = null; this.under = 0; if (J.cave || J.lift.mode || J.trip.cave > 0) return; if (this.good(w.x, w.z)) return; const p = { x: w.x, z: w.z }; w.push(p); /* close against a bench or a rock: a step aside is enough */ if (hyp(p.x - w.x, p.z - w.z) < 1.3 && this.good(p.x, p.z)) { w.place(p.x, p.z, w.yaw); return; } const h = this.home(w.x, w.z); if (h) { w.trace.p.length = 0; w.place(h.x, h.z, h.yaw); J.cam.snap(w); } }
  tick(dt) {
    const J = this.J, w = J.w; if (this.busy) return; const lost = ![w.x, w.z, w.y, w.yaw, w.v].every(Number.isFinite); if (lost) { w.v = 0; w.yaw = Number.isFinite(w.yaw) ? w.yaw : 0; this.rescue(); return; } if (this.away) { this.still = [w.x, w.z, 0]; this.wide = [w.x, w.z, 0]; this.under = 0; return; }
    const g = w.ground(w.x, w.z); this.under = w.y < g - 1.6 || g < PACE.sea - .12 || Math.abs(w.x) > 1500 || Math.abs(w.z) > 1500 ? (this.under || 0) + dt : 0; if (this.under > .6) { this.rescue(); return; }
    if ((this.t += dt) > .8) { this.t = 0; if (!w.hop && !w.slip && w.land.path(w.x, w.z) < 3.5 && w.inside(w.x, w.z) && steep(w, w.x, w.z) < -.2) this.safe = { x: w.x, z: w.z, yaw: w.yaw }; }
    if (w.lost) { w.lost = false; w.auto = null; if (!this.mine(w.x, w.z) && lead(w, w.x, w.z) === null) { this.rescue(); return; } } const push = w.wish > .5 || w.hang > 0; for (const [a, r, s, k] of [[this.still, 2, 4, .04], [this.wide, 14, 16, .13]]) { if (hyp(w.x - a[0], w.z - a[1]) > r) { a[0] = w.x; a[1] = w.z; a[2] = 0; } else if (push) a[2] += dt; if (a[2] > s) { a[2] = -20; if (!this.mine(w.x, w.z) && lead(w, w.x, w.z, 9000, null, k) === null) { this.rescue(); return; } } }
  }
  async rescue() {
    const J = this.J, g = J.g, w = J.w; if (this.busy) return; this.busy = true; w.auto = null; const s = this.safe; await g.veil(true); if (this.away && Number.isFinite(w.x + w.z + w.y)) { this.busy = false; if (g.mode() === 'walk') g.veil(false); return; }
    const h = s && this.good(s.x, s.z) ? s : this.home(w.x, w.z); if (h) { w.trace.p.length = 0; w.y = 0; w.place(h.x, h.z, h.yaw); w.st = Number.isFinite(w.st) ? w.st : 100; w.warm = Number.isFinite(w.warm) ? w.warm : 60; J.cam.snap(w); } this.still = [w.x, w.z, 0]; this.wide = [w.x, w.z, 0]; J.near = J.near2 = undefined; J.keep(); J.hud(true); await g.wait(.25); g.veil(false); this.busy = false; g.tell(LINES[this.n++ % LINES.length], { story: true, s: 5 });
  }
}
