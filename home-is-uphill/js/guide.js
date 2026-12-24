// Shows how to climb. On the very first climb the next rock says "Tap here" and the ones he can reach wear a ring, until he stands on the first ledge.
// After that the rings stay on the first wall, and come back on the others when somebody waits and wonders.
import * as R from './rules.js';
const $ = id => document.getElementById(id);
export class Guide {
  constructor(c) {
    this.c = c; this.g = c.game; const lv = c.lv, box = $('reach'); this.off = !!lv.key; this.easy = c.wallN === 0 && !lv.side && !this.off; this.on = !this.off && !lv.side && !this.g.save.told.includes('guide'); this.n = 0; this.from = c.s.last; this.s = null; this.route = null; this.after = 0; this.a = 0; this.b = 0; this.next = -1; this.at = [0, 0];
    this.dots = [...box.querySelectorAll('i')]; this.big = $('next'); $('nextt').textContent = this.g.touch ? 'Tap here' : 'Click here'; $('hud').classList.toggle('lesson', this.on);
  }
  begin() { if (this.on) this.g.tell(this.g.touch ? 'Tap the rock with the ring. Your hand goes there by itself.' : 'Click the rock with the ring. Your hand goes there by itself.', { s: 600 }); return this.on; }
  close() { this.off = true; for (const e of this.dots) e.style.opacity = 0; this.big.style.opacity = 0; $('hud').classList.remove('lesson'); $('undo').classList.remove('now'); }
  // A tap that lands near the marked rock is meant for it.
  meant(x, y) { return this.b > .4 && this.next >= 0 && Math.hypot(this.at[0] - x, this.at[1] - y) < 72; }
  moved() { if (!this.on) return; this.n++; if (this.n === 1) this.g.tell('That is all there is to it. Now the next one.', { s: 5 }); if (this.n === 4) this.g.tell('The small rings are rocks you can reach too. Pick your own way if you like.', { s: 7 }); }
  // On the first ledge: the lesson is over, and the two hands are his.
  learnt() { this.on = false; this.g.told('guide'); this.after = this.g.told('hands') ? 0 : 8.5; }
  update(dt) {
    if (this.off) return; const c = this.c, g = this.g, s = c.s, free = c.ready && !c.falling && !c.over && !c.cl.fall && !c.cl.job; if (this.on && s.last !== this.from) this.learnt();
    if (this.after > 0 && (this.after -= dt) <= 0) { $('hud').classList.remove('lesson'); g.tell(g.touch ? 'You can also move each hand yourself. Push Left hand or Right hand towards a rock, then let go.' : 'You can also use the keys. W A S D moves your left hand and the arrow keys your right. Let go to grab.', { s: 9 }); } else if (!this.on && this.after <= 0) $('hud').classList.remove('lesson');
    if (free && s !== this.s && !c.cl.busy()) { this.s = s; this.route = R.solve(c.lv, s, s.last + 1, c.st, { ids: c.ids(), max: 60000 }); this.dead = !(this.route && this.route.length); if (this.dead && this.on && c.hist.length) g.tell('This way does not go on. Press Step back.', { s: 8 }); }
    const still = c.idle, dead = free && this.dead && s === this.s, rings = free && !c.cl.busy() && (this.on || this.easy || still > 3.5 || c.arm), mark = free && s === this.s && !this.dead && !c.arm && !c.cl.free && !c.wet && (this.on || still > (this.easy ? 4 : 16)); $('undo').classList.toggle('now', !!dead && c.hist.length > 0 && (this.on || still > 3));
    this.a += ((rings ? 1 : 0) - this.a) * Math.min(1, dt * (rings ? 6 : 14)); this.b += ((mark ? 1 : 0) - this.b) * Math.min(1, dt * (mark ? 5 : 16)); if (mark) { const [hand, id] = this.route[0]; this.next = id; if (c.hintId < 0 || c.hintId === id) { c.hintId = id; c.hintHand = hand; c.hintT = 1; } }
  }
  draw() {
    if (this.off) return; const c = this.c, g = this.g, s = c.s; let k = 0; if (this.a > .02) for (const i of c.ids()) { if (k >= this.dots.length) break; if (s.h.includes(i) || s.gone.includes(i) || i === this.next && this.b > .3 || R.handFor(c.lv, s, i, c.now())[1]) continue; const [x, y, z] = c.screen(c.holds.at[i]); if (z > 1 || x < 8 || y < 60 || x > g.W - 8 || y > g.H - 90) continue; const e = this.dots[k++]; e.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`; e.style.opacity = (this.a * .85).toFixed(2); } for (; k < this.dots.length; k++) this.dots[k].style.opacity = 0;
    if (this.b > .02 && this.next >= 0) { const [x, y] = c.screen(c.holds.at[this.next]); this.at = [x, y]; this.big.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`; this.big.style.setProperty('--slide', Math.max(0, 56 - x) - Math.max(0, x + 56 - g.W) + 'px'); } this.big.style.opacity = this.b < .02 ? 0 : this.b.toFixed(2);
  }
}
