// Aiming that works with a thumb on glass. While the bow is drawn or the rifle is up, the animal in front of him goes slowly
// and stops to listen. The view turns more slowly the closer it is zoomed, and on a phone or a gamepad it leans a little towards the animal.
import * as T from '../vendor/three.module.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), turn = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a)), V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
export class Sight {
  constructor(J) { this.J = J; this.a = null; this.seen = false; this.n = 0; this.f = 0; this.lit = 0; this.touch(!!(window.matchMedia && matchMedia('(pointer: coarse)').matches)); addEventListener('pointerdown', e => this.touch(e.pointerType !== 'mouse'), true); }
  // Thumbs and sticks get wider animals and longer stops than a mouse.
  touch(on) { this.finger = on; const W = this.J.wild; if (!W) return; W.fat = on ? 1.38 : 1.08; W.wide = on ? .0034 : .0012; W.long = on ? 1.4 : 1; }
  off() { this.J.cam.low = undefined; this.a = null; this.seen = false; this.f = 0; this.J.cam.gain = 1; }
  middle(a) { const h = a.K.hit[a.K.hit.length > 1 ? 1 : 0]; return V(a.x + Math.sin(a.yaw) * h[0], a.g.position.y + h[1], a.z + Math.cos(a.yaw) * h[0]); }
  // p: the eye. d: where it looks, before his breath moves it. k: how far the bow is drawn or the rifle is up. from, to: the picture's angle before and after zooming.
  update(dt, p, d, k, from, to) {
    const J = this.J, C = J.cam, W = J.wild; if (k < .15) { this.off(); return; }
    C.low = -.72; let best = null, s = .3; for (const a of W.live.values()) { if (a.mood === 'fall') continue; const q = this.middle(a).sub(p), l = q.length(); if (l > 120) continue; const off = q.divideScalar(l).angleTo(d) - (a === this.a ? .05 : 0); if (off < s) { s = off; best = a; } }
    if (best !== this.a) { this.a = best; this.n = 0; this.seen = false; } if (!best) { this.f += (0 - this.f) * Math.min(1, dt * 3); C.gain = Math.tan((from + (to - from) * k) * .00873) / Math.tan(from * .00873); return; }
    const c = this.middle(best).sub(p), l = c.length(); c.divideScalar(l); if ((this.n -= dt) <= 0) { this.n = .2; const r = J.ray(p, c); this.seen = r.a === best || r.d > l - 1.2; }
    // it, and whoever stands with it, feels watched
    if (this.seen) for (const b of W.live.values()) if (b === best || Math.hypot(b.x - best.x, b.z - best.z) < 26) b.eye = .5;
    const size = Math.atan(best.K.tall * .5 / l), off = c.angleTo(d), close = this.seen && off < Math.max(.075, size * 2.6);
    // closer still when it is small in the picture
    this.f += ((this.finger && this.seen && off < .16 ? clamp((to - clamp(best.K.tall / l / .07 * 57.3, to * .6, to)), 0, to * .4) : 0) - this.f) * Math.min(1, dt * 2.6);
    C.gain = Math.tan((from + (to - this.f - from) * k) * .00873) / Math.tan(from * .00873) * (close && this.finger ? .62 : 1);
    if (close && this.finger && k > .3) { const pull = Math.min(1, dt * (C.free > 1.52 ? 1.1 : 3)), y = turn(Math.atan2(d.x, d.z), Math.atan2(c.x, c.z)), e = Math.asin(clamp(c.y, -1, 1)) - Math.asin(clamp(d.y, -1, 1)); C.yaw += clamp(y * pull, -dt * .3, dt * .3); C.pit = clamp(C.pit - clamp(e * pull, -dt * .22, dt * .22), C.low ?? -.32, 1.15); }
  }
  // The ring closed on it: a small tap in the hand.
  on(yes) { if (yes && !this.lit && this.finger && this.J.g.buzz) this.J.g.buzz(12); this.lit = yes; }
}
