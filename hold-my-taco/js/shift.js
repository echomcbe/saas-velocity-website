// The rules. The tortilla bends; everything on it slides. No drawing in here.
import { THINGS } from './things.js';
const { min, max, abs, sin, cos, exp, sign, hypot } = Math;
export const W = 4.2, G = 27, SEE = 48, FOLD = 1.32, HUMP = -.78;      // half-width in metres, gravity, how far ahead things appear, bend when held, bend when let go
export const surfX = (k, u) => (abs(k) < 1e-3 ? W * u : W * sin(k * u) / k), surfY = (k, u) => (abs(k) < 1e-3 ? W * k * u * u / 2 : W * (1 - cos(k * u)) / k);
// One sideways slide step, shared with the robots so they judge things the way the game does
// Junk is slippery, and never balances on the very top of a hump.
export function slide(q, k, slip, drag, dt) { let a = sin(k * q.u); if (k < -.12 && slip > 1.2 && abs(a) < .24) a = (q.u < 0 ? 1 : -1) * .24; q.v += (-G / W * a * slip - q.v * drag) * dt; q.u += q.v * dt; if (abs(q.u) > 1 && k > .25) { q.u = sign(q.u); q.v *= -.25; } }

export class Shift {
  constructor(order, up = { grip: 0, reach: 0, tips: 0 }) {
    this.order = order; this.up = up; this.time = 0; this.pos = 0; this.k = 0; this.kv = 0; this.hold = false; this.phase = 'run'; this.past = new Float32Array(120); this.pi = 0; this.coins = 0; this.bites = 0; this.junk = 0; this.glue = 0; this.chain = 0; this.chainT = 0; this.most = 0; this.t2 = 0; this.i = 0; this.events = []; this.things = []; this.taco = []; this.shed = 0; this.lost = 0; this.ruined = false; this.v = order.v(0);
    this.reach = .52 + .02 * up.reach; this.id = 0;
  }
  say(k, o) { this.events.push({ k, ...o }); }
  bendAt(d) { const i = min(118, max(0, d) / 1.15); const a = Math.floor(i), n = this.past.length; return this.past[(this.pi - a + n * 2) % n] * (1 - i + a) + this.past[(this.pi - a - 1 + n * 2) % n] * (i - a); }   // the fold ripples away from you
  slip(q) { return q.kind === 'hate' || q.kind === 'bomb' ? 2.5 : (this.glue > 0 ? .25 : .72 - .018 * this.up.grip); }
  drag(q) { return q.kind === 'hate' || q.kind === 'bomb' ? .5 : this.glue > 0 ? 5 : 1.9 + .05 * this.up.grip; }
  get front() { return 1.5 + min(3.2, this.taco.length * .055); }
  get done() { return this.phase === 'end'; }

  step(dt, hold) {
    if (this.done) return; this.time += dt; const run = this.phase === 'run'; if (!run) hold = true; if (hold !== this.hold) { this.hold = hold; this.say(hold ? 'fold' : 'drop'); }
    const goal = !run ? 1.95 : hold ? FOLD : HUMP, w = run ? 15 : 7; this.kv += ((goal - this.k) * w * w - this.kv * 2 * w * .62) * dt; this.k += this.kv * dt;
    this.tick = (this.tick || 0) + dt; while (this.tick > 1 / 120) { this.tick -= 1 / 120; this.pi = (this.pi + 1) % this.past.length; this.past[this.pi] = this.k; }
    this.v = this.order.v(this.time) * (run ? 1 : max(0, 1 - this.t2 * 1.4)); this.pos += this.v * dt; this.glue = max(0, this.glue - dt); if (this.chainT > 0 && (this.chainT -= dt) <= 0) this.chain = 0;
    const L = this.order.list; while (this.i < L.length && L[this.i].p < this.pos + SEE) { const q = L[this.i++]; this.things.push({ ...q, no: this.id++, v: 0, y: 6, vy: 0, on: false, state: 'road', d: SEE, tilt: 0, top: 0, fuse: 0, age: 0 }); }
    for (const q of this.things) this.move(q, dt); if ((this.odd = !this.odd)) this.heap(dt * 2);
    let gone = false; for (const q of this.things) if (q.state === 'gone') gone = true; if (gone) this.things = this.things.filter(q => q.state !== 'gone');
    this.tally(); if (run && this.junk >= 3) { this.phase = 'end'; this.ruined = true; this.say('ruin'); return; }
    if (run && this.pos >= this.order.length) { this.phase = 'close'; this.say('close'); } if (!run && (this.t2 += dt) > 1.05) { this.phase = 'end'; this.say('serve'); }
  }
  move(q, dt) {
    q.age += dt;
    if (q.state === 'fall') { q.fv -= G * dt; q.fx += q.fu * dt; q.fy += q.fv * dt; q.d -= (q.stay ? 0 : this.v) * dt; if (q.fy < -46 || q.d < -14) q.state = 'gone'; return; }
    if (q.state !== 'taco') q.d = q.p - this.pos; if (q.d < -9) { q.state = 'gone'; return; }
    const k = this.bendAt(q.d), a = THINGS[q.id], old = q.u, s = this.slip(q); slide(q, k, q.on ? s : s * .7, this.drag(q), dt); q.tilt -= (q.u - old) * W / q.r * a.roll;
    // up and down: rides the surface, and is thrown when the surface whips away
    const Y = surfY(k, q.u) + q.top; q.vy -= G * dt; q.y += q.vy * dt; if (q.y <= Y) { const up = (Y - (q.sy === undefined ? Y : q.sy)) / dt; if (!q.on && q.vy < -5) this.say('plop', { q, hard: -q.vy }); q.y = Y; q.vy = max(-9, min(8.5, up)); q.on = true; } else q.on = q.y - Y < .08; q.sy = Y;
    if (abs(q.u) > 1.01) { const c = k * q.u, z = q.v * W; q.stay = q.state === 'taco'; if (q.stay) { this.taco.splice(this.taco.indexOf(q), 1); if (q.kind === 'want' || q.kind === 'star') { this.lost++; this.say('lose', { q }); } } if (q.kind === 'hate' || q.kind === 'bomb') { this.shed++; this.say('shed', { q }); } q.state = 'fall'; q.fx = surfX(k, q.u); q.fy = q.y; q.fu = z * cos(c) + sign(q.u) * 1.5; q.fv = min(4, z * sin(c)); return; }
    if (q.fuse > 0 && (q.fuse -= dt) <= 0) { this.boom(q); return; }
    if (q.state === 'road' && q.d < this.front) { if (abs(q.u) < this.reach && this.phase !== 'end') this.catch(q); else q.state = 'pass'; }
  }
  catch(q) {
    if (q.kind === 'coin') { q.state = 'gone'; const n = 2; this.coins += n; this.say('coin', { q }); return; }
    if (q.kind === 'sauce') { q.state = 'gone'; this.glue = 6.5; this.say('sauce', { q }); return; }
    q.state = 'taco'; this.taco.push(q); q.d = this.front * (.55 + .45 * Math.abs(sin(q.no * 12.9))); if (q.kind === 'bomb') { q.fuse = 2.1; this.say('fuse', { q }); return; }
    if (q.kind === 'hate') { this.chain = 0; this.say('yuck', { q }); return; } this.chain++; this.chainT = 1.6; this.most = max(this.most, this.chain); this.say(q.kind === 'star' ? 'star' : 'catch', { q, chain: this.chain });
  }
  boom(b) { this.taco.splice(this.taco.indexOf(b), 1); b.state = 'gone'; for (const q of this.taco) { q.v += sign(q.u - b.u || Math.sin(q.no)) * (2.2 + abs(sin(q.no * 7)) * 2.6); q.vy = 7 + 5 * abs(sin(q.no * 3)); q.on = false; q.y += .1; } this.say('boom', { q: b }); }
  // Filling nudges its neighbours apart and piles up
  heap(dt) {
    const l = this.taco, n = l.length, f = this.front; for (let i = 0; i < n; i++) { const a = l[i]; let top = 0; for (let j = 0; j < n; j++) { const b = l[j], dz = a.d - b.d; if (dz > 1.1 || dz < -1.1 || i === j) continue; const dx = (a.u - b.u) * W, R = (a.r + b.r) * .8, D = dx * dx + dz * dz; if (D > R * R) continue; const m = Math.sqrt(D) || .01, o = 1 - m / R; if (j < i) top = max(top, b.top + (a.r + b.r) * .62 * (1 - (m / R) ** 2)); const z = o * dt * 2.6; a.d += (D < 1e-4 ? sin(a.no) : dz / m) * z * 1.5; a.u += (D < 1e-4 ? cos(a.no) : dx / m) * z / W * .7; } a.d = max(-1.7, min(f, a.d)); a.top += (min(4.2, top) - a.top) * min(1, dt * 9); }
  }
  tally() { let b = 0, j = 0; for (const q of this.taco) { if (q.kind === 'want') b++; else if (q.kind === 'star') b += 5; else if (q.kind === 'hate') j++; } this.bites = b; this.junk = j; }
  // A second chance: the junk is gone and the road ahead is clear for a moment
  rescue() { this.taco = this.taco.filter(q => { if (q.kind !== 'hate' && q.kind !== 'bomb') return true; q.state = 'gone'; return false; }); for (const q of this.things) if (q.state === 'road' && q.d < 24 && (q.kind === 'hate' || q.kind === 'bomb')) q.state = 'gone'; this.junk = 0; this.ruined = false; this.phase = 'run'; }
  get fed() { return !this.ruined && this.bites >= this.order.need; }
  get stars() { return !this.fed ? 0 : this.junk === 0 && this.bites >= this.order.good * .82 ? 3 : this.bites >= this.order.good * .62 ? 2 : 1; }
  get prize() { return Math.round((this.coins + this.bites * 2 + (this.fed ? 25 + this.stars * 25 : 0)) * (1 + .12 * this.up.tips)); }
  receipt() { const c = {}; for (const q of this.taco) if (q.kind !== 'bomb') c[q.id] = (c[q.id] || 0) + 1; return Object.entries(c).sort((a, b) => b[1] - a[1]); }
}
