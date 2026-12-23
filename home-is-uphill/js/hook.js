// The thinking part of fishing: what the fish want, how they come to the hook, and the fight. No drawing here, so it can be tested on its own.
import { FISH, hungry, pickKind, length } from './fishes.js';
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, k) => a + (b - a) * k, hyp = Math.hypot, turn = (a, b) => { let d = (b - a) % 6.28319; if (d > 3.14159) d -= 6.28319; if (d < -3.14159) d += 6.28319; return d; };

// Fish swimming about in front of him. o: place, x, z, yaw, near, far, arc, inside(x, z), flow (a heading, or null), day, rain, r, first, old
export class School {
  constructor(o) { this.o = o; this.r = o.r || Math.random; this.list = []; this.it = null; this.wait = 0; const n = o.n || 7; let left = n; while (left > 0) { const k = pickKind(o.place, o.day, o.rain, this.r), had = this.list.some(f => f.k === k), m = Math.min(left, FISH[k].school && !had ? 2 + Math.floor(this.r() * 2) : 1); let lead = null; if (had && FISH[k].school && this.r() < .8 && (this.tries = (this.tries || 0) + 1) < 40) continue; for (let i = 0; i < m; i++) { const f = this.make(k, lead); if (!lead) lead = f; } left -= m; } if (o.old) this.make('landlord'); if (o.first) for (const f of this.list.slice(0, 3)) { f.k = o.place === 'stream' ? 'trout' : o.place === 'tarn' ? 'perch' : o.place === 'beach' ? 'flounder' : 'mackerel'; f.cm = FISH[f.k].size[1] * (.95 + this.r() * .15); } }
  make(k, lead) { const f = { k, cm: length(k, this.r), x: 0, z: 0, yaw: this.r() * 6.28, v: 0, beat: this.r() * 6, st: 'swim', t: this.r() * 3, mind: 0, dark: 0, lead, off: [(this.r() - .5) * 1.4, (this.r() - .5) * 1.4], deep: this.r() }; if (lead) f.cm = lead.cm * (.85 + this.r() * .3); const p = this.somewhere(); f.x = p[0]; f.z = p[1]; f.go = this.somewhere(); this.list.push(f); return f; }
  // A place in the water that he can reach.
  somewhere() { const o = this.o; for (let i = 0; i < 30; i++) { const a = o.yaw + (this.r() - .5) * 2 * o.arc, d = lerp(o.near, o.far, Math.sqrt(this.r())), x = o.x + Math.sin(a) * d, z = o.z + Math.cos(a) * d; if (o.inside(x, z)) return [x, z]; } return [o.x + Math.sin(o.yaw) * o.near, o.z + Math.cos(o.yaw) * o.near]; }
  want(f) { return clamp(hungry(f.k, this.o.day, this.o.rain), .22, 1.7); }
  // The float comes down on the water.
  splash(x, z) { this.wait = 0; for (const f of this.list) { const d = hyp(f.x - x, f.z - z), F = FISH[f.k]; if (d < .55 + F.shy * .8) this.scare(f, x, z); else if (d < 3.2 && f.st === 'swim') f.mind = Math.max(f.mind, .5 * (1 - F.shy * .7)); } }
  scare(f, x, z) { if (f === this.it) this.it = null; f.st = 'flee'; f.t = 1.6 + this.r(); f.mind = -1.2; const a = Math.atan2(f.x - x, f.z - z) + (this.r() - .5); f.go = [f.x + Math.sin(a) * 6, f.z + Math.cos(a) * 6]; }
  // L: the hook, { x, z, move (0 to 1), still (seconds) } or null. Gives back what happened: [what, fish] or null.
  step(dt, L) {
    let ev = null; const o = this.o, boost = o.first ? 3 : 1; if (L) this.wait += dt; else if (this.it && this.it.st !== 'hook') { this.it.st = 'swim'; this.it.mind = 0; this.it = null; }
    for (const f of this.list) {
      const F = FISH[f.k]; f.t -= dt; f.dark += ((f.st === 'flee' ? .35 : 1) - f.dark) * Math.min(1, dt * 1.2); let v = F.v * .55, tx = f.go[0], tz = f.go[1], sharp = 1.5; if (f.st === 'hook') { f.dark = 1; continue; }
      if (f.st === 'flee') { v = 3.4; sharp = 5; if (f.t <= 0) { f.st = 'swim'; f.go = this.somewhere(); f.t = 6; } }
      else if (f.st === 'swim') {
        if (f.lead && f.lead.st === 'swim') { tx = f.lead.x + f.off[0]; tz = f.lead.z + f.off[1]; v = F.v * (.4 + Math.min(1, hyp(tx - f.x, tz - f.z) * .6)); } else if (f.t <= 0 || hyp(tx - f.x, tz - f.z) < .7) { f.go = this.somewhere(); f.t = 5 + this.r() * 8; f.rest = this.r() < .35 ? 1 + this.r() * 3 : 0; } if (f.rest > 0) { f.rest -= dt; v *= .12; if (o.flow !== undefined && o.flow !== null) { tx = f.x - Math.sin(o.flow) * 3; tz = f.z - Math.cos(o.flow) * 3; } }
        if (f.mind < 0) f.mind = Math.min(0, f.mind + dt * .22); else if (L) { const d = hyp(f.x - L.x, f.z - L.z), see = 2.7 - F.shy * .5 + Math.min(5, this.wait * .3) + (o.first ? 5 : 0) + (f.k === 'landlord' ? 9 : 0); if (d < see) { const like = F.likes === 'move' ? .3 + 1.1 * L.move : F.likes === 'still' ? 1.05 - .6 * L.move + (L.move > .1 && L.move < .6 ? .25 : 0) : .8 + .35 * L.move; f.mind += dt * .62 * boost * this.want(f) * like * (1 - .6 * d / see) * (1 + this.wait * .05); if (f.mind > .35) { tx = L.x; tz = L.z; if (d < 1.4) v *= .3; } if (f.mind > 1 && !this.it) { this.it = f; f.st = 'come'; f.t = 8; f.lead = null; const [a, b] = F.nib; f.n = o.first ? 1 : a + Math.floor(this.r() * (b - a + 1)); } } else f.mind = Math.max(0, f.mind - dt * .1); } }
      else if (f.st === 'come' || f.st === 'nose') { const s = f.cm / 200 + .16, a = Math.atan2(L.x - f.x, L.z - f.z), d = hyp(L.x - f.x, L.z - f.z); tx = L.x; tz = L.z; sharp = 3.4; v = f.st === 'come' ? clamp((d - s) * 1.6, 0, F.v * 1.7 + .5) : clamp((d - s) * 3, -.4, 1.4); void a;
        if (f.st === 'come' && d < s + .12) { f.st = 'nose'; f.t = .5 + this.r() * .7; f.poke = 0; } else if (f.st === 'come' && f.t <= 0) { f.st = 'swim'; f.mind = 0; this.it = null; }
        else if (f.st === 'nose') { f.poke = Math.max(0, f.poke - dt * 5); if (L.move > .55 && F.likes === 'still' && this.r() < dt * 1.1 && !o.first) { this.scare(f, L.x, L.z); ev = ['shy', f]; } else if (F.likes === 'move' && L.move < .06 && L.still > 6 && this.r() < dt * .25 && !o.first) { f.st = 'swim'; f.mind = -.4; this.it = null; ev = ['bored', f]; } else if (f.t <= 0) { if (f.n > 0) { f.n--; f.t = .75 + this.r() * 1.1; f.poke = 1; ev = ['nib', f]; } else { f.st = 'bite'; f.t = F.win * (o.first ? 2.2 : o.easy || 1); ev = ['bite', f]; } } } }
      else if (f.st === 'bite') { tx = L.x + Math.sin(f.yaw) * 2; tz = L.z + Math.cos(f.yaw) * 2; v = .5; if (f.t <= 0) { this.scare(f, L.x, L.z); f.mind = -.5; ev = ['late', f]; } }
      const want = Math.atan2(tx - f.x, tz - f.z), t = turn(f.yaw, want); f.yaw += clamp(t, -sharp * dt, sharp * dt); const c = f.st === 'nose' ? 1 : Math.max(.15, Math.cos(t)); f.v += (v * c - f.v) * Math.min(1, dt * 3.5); const x = f.x + Math.sin(f.yaw) * f.v * dt, z = f.z + Math.cos(f.yaw) * f.v * dt; if (o.inside(x, z) || !o.inside(f.x, f.z)) { f.x = x; f.z = z; } else { f.v *= .5; f.yaw += 2.2 * dt; if (f.st === 'swim') f.go = this.somewhere(); } f.beat += dt * (2.2 + Math.abs(f.v) * 9 / Math.sqrt(f.cm / 40)); }
    return ev;
  }
  // He pulls. True: it is on the hook.
  strike(L) { const f = this.it; if (f && f.st === 'bite') { f.st = 'hook'; return f; } if (f && f.st === 'nose') { this.scare(f, L.x, L.z); return 'soon'; } return null; }
  drop(f) { const i = this.list.indexOf(f); if (i >= 0) this.list.splice(i, 1); if (this.it === f) this.it = null; for (const q of this.list) if (q.lead === f) q.lead = null; }
}

// One fish on the line. The rod can be leaned to either side; pulling against the way it swims tires it faster.
// o: k, cm, x, z (the fish), px, pz (where he stands), reach (how near it must come), far (how much line there is), inside, easy, r
export class Fight {
  constructor(o) { const F = this.F = FISH[o.k]; Object.assign(this, o); this.o = o; this.r = o.r || Math.random; const q = F.size[2] > F.size[0] ? clamp((o.cm - F.size[0]) / (F.size[2] - F.size[0]), 0, 1) : .4; this.pull = F.pull * (.82 + q * .3) * (o.easy ? .72 : 1); this.go = F.go * (.7 + q * .65) * (o.easy ? .7 : 1); this.str = 1; this.t = .42; this.st = 'run'; this.n = 1.1; this.over = 0; this.slack = 0; this.yaw = Math.atan2(o.x - o.px, o.z - o.pz); this.v = 0; this.T = 0; this.last = 0; this.side = 0; this.leaps = 0; this.out = this.d = hyp(o.x - o.px, o.z - o.pz); }
  away() { const b = Math.atan2(this.x - this.px, this.z - this.pz); let best = b, bs = -1e9; for (let i = -4; i <= 4; i++) { const a = b + i * .36 + (this.r() - .5) * .2; let free = 0; for (let d = .6; d < 7; d += .8) { if (!this.inside(this.x + Math.sin(a) * d, this.z + Math.cos(a) * d)) break; free = d; } const s = free * .5 + Math.cos(i * .36) * 1.2 + this.r() * 2.4; if (s > bs) { bs = s; best = a; } } return best; }
  step(dt, hold, lean = 0) {
    const F = this.F, r = this.r; this.T += dt; this.n -= dt; let ev = null; const tired = 1 - this.str, b = Math.atan2(this.x - this.px, this.z - this.pz);
    if (this.n <= 0) { if (this.st === 'run' || this.st === 'leap') { this.st = 'rest'; this.n = .9 + r() * 1.1 + tired * 1.5; ev = 'rest'; } else { this.st = 'run'; this.n = lerp(F.runs[0], F.runs[1], r()) * (.6 + .4 * this.str); this.head = this.away(); ev = 'run'; if (F.jump && this.leaps < 4 && r() < F.jump * (.4 + this.str * .5) && this.d > this.reach + 1.5) { this.st = 'leap'; this.n = .95; this.leaps++; ev = 'leap'; } } }
    const run = this.st === 'run', leap = this.st === 'leap', P = this.pull * (run ? .72 + .28 * this.str : leap ? .75 : .2 + .14 * this.str) * (1 + .12 * Math.sin(this.T * 9)); if (this.head === undefined) this.head = this.away();
    // leaning the other way than it swims
    const sd = Math.sin(turn(b, this.head)); this.side = run ? sd : 0; const good = run ? clamp(-lean * Math.sign(sd) * Math.min(1, Math.abs(sd) * 2), -1, 1) : 0;
    const want = hold ? Math.min(1.01, .34 + P * (run ? 1.06 : .8) + (leap ? .3 : 0)) - good * .12 : P * .44 + (this.d > this.far ? .5 : 0); this.t += (want - this.t) * Math.min(1, dt * (want > this.t ? 1.9 : 3.4)); this.t = clamp(this.t, 0, 1.05);
    this.str = clamp(this.str - dt * (.028 + Math.min(this.t, .95) * .125 + (run && !hold ? .035 : 0) + Math.max(0, good) * .06) / this.go, 0, 1);
    // where it goes
    const reel = hold ? 1.28 * (1 - clamp(P * 1.05, 0, .95)) * (1 - this.str * .42) : 0, sp = run || leap ? F.v * .5 + this.pull * 2.1 * (.35 + .65 * this.str) : .25; let vx = 0, vz = 0; const slow = hold ? .3 : 1; vx += Math.sin(this.head) * sp * slow; vz += Math.cos(this.head) * sp * slow; if (!run && !leap) { vx *= .4; vz *= .4; } vx -= Math.sin(b) * reel; vz -= Math.cos(b) * reel; vx -= Math.cos(b) * -lean * .35 * (hold ? 1 : .3); vz -= Math.sin(b) * lean * .35 * (hold ? 1 : .3);
    const nx = this.x + vx * dt, nz = this.z + vz * dt, d1 = hyp(nx - this.px, nz - this.pz); if (this.inside(nx, nz) || d1 < this.d && hold) { this.x = nx; this.z = nz; } else { if (run) this.head = this.away(); this.x -= Math.sin(b) * reel * dt; this.z -= Math.cos(b) * reel * dt; } const before = this.d; this.d = hyp(this.x - this.px, this.z - this.pz); this.v = (before - this.d) / Math.max(dt, 1e-4); const h = run || leap ? Math.atan2(vx, vz) : hold ? b + 3.14159 : this.head; this.yaw += clamp(turn(this.yaw, h), -4 * dt, 4 * dt);
    // the line
    const hard = this.o.easy ? 1.5 : .45; this.over = this.t > .9 ? this.over + dt : Math.max(0, this.over - dt * .7); this.slack = this.t < .085 && this.T > 1.5 ? this.slack + dt : Math.max(0, this.slack - dt * 2); if (this.over > hard) return 'snap'; if (this.slack > (this.o.easy ? 3 : 1.7)) return 'lost';
    if (this.d <= this.reach) { if (this.str > .3 && this.last < 2 && !this.o.easy) { this.last++; this.st = 'run'; this.n = F.runs[1] * .8; this.head = this.away(); return 'last'; } return 'got'; }
    return ev;
  }
}
