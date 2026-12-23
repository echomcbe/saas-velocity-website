// What animals want. A group shares one home and one fear: it eats, looks up in turns, rests, sleeps, hears, sees and smells you, warns each other and runs, flies or dives away.
import * as THREE from 'three';
import { clamp, lerp, TAU, angDiff } from '../util.js';
const R = Math.random, rand = (a, b) => a + R() * (b - a), A = new THREE.Vector3(), B = new THREE.Vector3();
export const between = (h, r) => !r || (r[0] <= r[1] ? h >= r[0] && h < r[1] : h >= r[0] || h < r[1]);
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
export class Group {
  constructor(W, K, home, r) { this.W = W; this.g = W.g; this.K = K; this.home = home.clone(); this.r = r; this.list = []; this.alarm = 0; this.from = new THREE.Vector3(); this.think = R(); this.lead = home.clone(); this.leadT = 0; this.runT = 0; this.calmT = 0; this.awake = true; this.mood = 'calm'; this.away = R() * TAU; this.key = null; this.stir = 0; this.lure = null; }
  add(a) { a.group = this; this.list.push(a); }
  drop(a) { const i = this.list.indexOf(a); if (i >= 0) this.list.splice(i, 1); }
  /** Something frightening at `pos`. k 0..1 makes them look up, 1 and more makes them go. Other systems call this too. */
  scare(pos, k = 1, who) {
    this.from.copy(pos); if (k < 1) { this.alarm = Math.max(this.alarm, k * 0.8); return; } const first = this.alarm < 1; this.alarm = Math.max(1, this.alarm); this.runT = rand(3.5, 6) * (this.K.calm ?? 1); this.mood = 'flee'; let c = null, d = 1e9; for (const a of this.list) { const q = flat(a.pos, pos); if (q < d) { d = q; c = a; } }
    if (!first) return; const w = who && this.list.includes(who) ? who : c; if (!w) return; this.away = Math.atan2(this.center(A).x - pos.x, A.z - pos.z) + rand(-0.35, 0.35); if (!this.K.water) w.call('alarm'); for (const a of this.list) a.react = a === w ? 0.02 : 0.06 + flat(a.pos, w.pos) * 0.035 + R() * 0.22; this.lead.set(A.x + Math.sin(this.away) * 40, A.y, A.z + Math.cos(this.away) * 40);
    if (!this.told) { this.told = true; const k2 = this.K.warn ?? 0.7; for (const G of this.W.groups) if (G !== this && G.alarm < 0.6 && !!G.K.water === !!this.K.water && flat(G.home, this.home) < 45) G.scare(pos, this.K.water ? 0.4 : k2); }
  }
  center(out) { out.set(0, 0, 0); let n = 0; for (const a of this.list) if (a.alive) { out.add(a.pos); n++; } return n ? out.divideScalar(n) : out.copy(this.home); }
  update(dt) {
    const W = this.W, K = this.K, p = this.g.player; this.stir = Math.max(0, this.stir - dt * 0.4); if (!this.list.length) return; if ((this.think -= dt) < 0) { this.think = 0.22 + R() * 0.1; this.center(A); const near = p ? A.distanceTo(p.pos) : 99; this.near = near; this.awake = between(this.g.world.hour ?? 12, K.hours) || (!!K.rain && /rain|storm|mist/.test(this.g.world.weather || '')); if (near < 75) this.sense(0.27); if (K.water) this.school(); }
    if (this.runT > 0) { this.runT -= dt; if (this.runT <= 0) { this.mood = 'wary'; this.calmT = rand(4, 9); this.told = false; } } else if (this.alarm > 0) { this.alarm = Math.max(0, this.alarm - dt * (this.mood === 'wary' ? 0.12 : 0.25)); if (this.alarm < 0.15) this.mood = 'calm'; }
    for (const a of this.list) if (a.alive && !a.leash) { if (a.react > 0) { a.react -= dt; if (a.react <= 0) this.start(a); } if ((a.doT -= dt) < 0 || a.done) this.next(a); this.mind(a, dt); }
  }
  // ---------- senses
  sense(dt) {
    const W = this.W, g = this.g, p = g.player, K = this.K; let worst = 0, at = null, who = null;
    if (p && p.alive !== false && !(W.blind > 0)) for (const a of this.list) { if (!a.alive || a.leash) continue; const n = W.notice(a, p); a.sus = clamp(a.sus + (n * 1.9 - 0.16) * dt * (a.mv.graze > 0.5 ? 0.75 : 1) * (K.keen || 1), 0, 1.5); if (n > 0.5 && a.far < (K.nerve || 5)) a.sus = 1.2; if (a.sus > worst) { worst = a.sus; who = a; } } if (worst > 0.3) at = p.pos;
    if (K.water) { this.fishy(p, dt); return; }
    if ((this.huntT = (this.huntT || 0) - dt) < 0) { this.huntT = 0.7; const L = g.creatures?.list; if (L) for (const c of L) { if (!c.wild || c.alive === false || !c.pos) continue; const d = flat(c.pos, this.near < 200 ? A : this.home); if (d > 26 || c.pos.y - A.y > 14) continue; const fierce = c.nature?.temper === 'fierce' ? 1 : c.nature?.temper === 'gentle' ? 0.25 : 0.6, sp = c.vel ? Math.hypot(c.vel.x, c.vel.z) : 0, n = clamp(1 - d / (8 + (c.size || 1.5) * 4)) * fierce * (0.5 + sp * 0.35); if (n > 0.55) { this.scare(c.pos, 1); return; } if (n > worst) { worst = n; at = c.pos; who = null; } } }
    if (worst >= 1 && at) this.scare(at, 1, who); else if (worst > 0.35 && at) { if (this.alarm < 0.5) { this.alarm = Math.max(this.alarm, 0.5); if (this.mood === 'calm') { this.mood = 'wary'; this.calmT = 3; } } this.from.copy(at); }
  }
  // ---------- choices
  /** The first moment of a flight. */
  start(a) { const K = this.K; a.rest(); a.fear = 1; a.lookAt = null; if (K.fly && !(K.runs && R() < K.runs)) { this.W.flush(a, this); a.doT = 30; return; } if (K.style === 'shell') { a.halt(); a.rest('hide'); a.wish.sit = 1; a.doT = rand(4, 8); return; } this.flee(a); if (a.mv.speed < K.run * 0.5) a.mv.speed = K.run * 0.45; a.doT = rand(0.7, 1.3); }
  flee(a) { const K = this.K, d = 14 + R() * 10; let an = Math.atan2(a.pos.x - this.from.x, a.pos.z - this.from.z); an += clamp(angDiff(an, this.away), -0.7, 0.7) * 0.7 + rand(-0.25, 0.25); if (K.dives) { const q = this.W.nearWater(a.pos, 16); if (q) { a.go(q.x, q.z, K.run); return; } } a.go(a.pos.x + Math.sin(an) * d, a.pos.z + Math.cos(an) * d, K.run * rand(0.92, 1.06)); }
  next(a) {
    const K = this.K, W = this.W; a.done = false; if (a.air) { a.doT = 2; return; } if (K.water) { this.fishNext(a); return; }
    if (this.runT > 0 && a.fear > 0) { if (K.style === 'shell') { a.doT = 1; return; } this.flee(a); a.doT = rand(0.8, 1.6); return; } if (a.fear > 0) { a.fear = 0; a.halt(); a.sus = 0.3; a.rest('alert'); a.lookAt = this.from; a.doT = rand(1.5, 4); a.doing = 'look'; return; }
    if (this.alarm > 0.32) { a.halt(); a.rest(K.rise && R() < 0.6 ? 'rise' : 'alert'); a.wish.alert = 1; a.lookAt = this.from; a.doT = rand(1, 2.4); a.doing = 'look'; return; } a.lookAt = null;
    const far = flat(a.pos, a.home); if (!this.awake) { if (far > 3.5 && a.far < 110) { a.rest(); a.go(a.home.x, a.home.z, K.walk * 1.2); a.doT = rand(3, 5); return; } a.halt(); a.rest('sleep'); a.wish.sit = 1; a.doing = 'sleep'; a.doT = rand(6, 14); return; }
    if (a.doing === 'sleep') { a.rest('alert'); a.doing = 'look'; a.doT = rand(1, 3); return; }
    const busy = this.list.length > 1 && !this.list.some((o) => o !== a && o.alive && o.doing === 'look'), x = R(); if (a.doing !== 'look' && (busy ? x < 0.45 : x < 0.16)) { a.halt(); a.rest(K.rise && R() < 0.5 ? 'rise' : 'alert'); a.doing = 'look'; a.doT = rand(1.1, 2.8); if (R() < 0.35) a.call(); return; }
    if ((this.leadT -= 1) < 0) { this.leadT = 9 + this.list.length * 4; const q = R() * TAU, r = Math.sqrt(R()) * this.r; this.lead.set(this.home.x + Math.sin(q) * r, 0, this.home.z + Math.cos(q) * r); } const dl = flat(a.pos, this.lead);
    if (dl > (K.wide_ || 3.5) + this.list.length * 0.5 || x < 0.34) { const q = R() * TAU, r = R() * (1.2 + this.list.length * 0.4) * (0.6 + a.size); a.rest(); a.go(this.lead.x + Math.sin(q) * r, this.lead.z + Math.cos(q) * r, K.walk * rand(0.8, 1.25)); a.doing = 'walk'; a.doT = clamp(dl / Math.max(0.2, K.walk), 1.2, 7); a.done = false; return; }
    if (x < 0.44 && K.sits !== 0) { a.halt(); a.rest('sit'); a.doing = 'rest'; a.doT = rand(5, 12); return; } if (x < 0.52 && K.digs) { a.halt(); a.rest('graze'); a.mv.paw = 1.4; a.doing = 'dig'; a.doT = 1.6; return; } if (x < 0.55 && K.flares && a.far < 40) { a.halt(); a.rest('alert'); a.flaring = 0.8; a.doing = 'shake'; a.doT = 1; return; }
    if (R() < 0.45) { const q = a.yaw + rand(-0.8, 0.8); a.go(a.pos.x + Math.sin(q) * rand(0.3, 1.2) * (0.5 + a.size), a.pos.z + Math.cos(q) * rand(0.3, 1.2) * (0.5 + a.size), K.walk * 0.7); a.doing = 'step'; a.doT = rand(0.7, 1.4); a.wish.alert = 0; a.wish.graze = K.nibble ?? 0; return; } a.halt(); a.rest(a.afloat && !K.dabbles ? 'sit' : 'graze'); if (a.afloat) a.wish.sit = 0; a.doing = 'graze'; a.doT = rand(2.2, 6.5);
  }
  mind(a, dt) { if (a.doing === 'walk' && a.pace === 0 && a.doT > 0.3) a.doT = 0.1 + R() * 0.3; if (a.flaring > 0) { a.flaring -= dt; a.flare = 0.5 + 0.35 * Math.sin(a.mv.t * 26); a.mv.flap += dt * 5; } if (a.doing === 'graze' && a.sus > 0.3 && this.alarm < 0.32) { a.rest('alert'); a.doing = 'look'; a.lookAt = this.from; a.doT = rand(1, 2); } }
  landed(a) { a.fear = 0; a.rest('alert'); a.doing = 'look'; a.doT = rand(1.2, 3); if (this.nest) this.home.copy(this.nest); a.home.copy(this.home).add(a.slot); this.nest = null; }
  // ---------- fish
  /** The place a school swims around, wandering through its water. */
  school() { const K = this.K; if ((this.leadT -= 0.27) > 0 && flat(A, this.lead) > (K.len || 0.3) * 2) return; this.leadT = rand(3, 9) * (K.lazy || 1); for (let i = 0; i < 6; i++) { const q = R() * TAU, r = Math.sqrt(R()) * this.r, x = this.home.x + Math.sin(q) * r, z = this.home.z + Math.cos(q) * r, w = this.W.wet(x, z, this.home.y); if (!w || w.depth < 0.35) continue; this.lead.set(x, w.level - clamp(K.level === 'top' ? rand(0.12, 0.5) : K.level === 'bed' ? w.depth - 0.12 : lerp(0.2, Math.min(w.depth * 0.8, 3.5), R()), 0.1, Math.max(0.12, w.depth - 0.1)), z); break; } }
  fishy(p, dt) {
    const W = this.W, f = this.lure || W.float; this.lure = null; if (this.runT > 0) return; for (const a of this.list) { if (!a.alive || a.leash) continue; if (a.sus > 0.95) { a.sus = 0.2; this.scare(p.pos, 1, a); return; }
      if (f && a.far < 40 && !(a.wary > 0)) { const d = Math.hypot(f.pos.x - a.pos.x, f.pos.z - a.pos.z); if (f.fresh && d < 1.1 + a.size) { this.scare(f.pos, 1, a); return; } if (d < (f.r || 6) && (f.likes ? f.likes(a) : true)) { if (a.doing !== 'bait') { if (R() < 0.35) { a.doing = 'bait'; a.doT = rand(5, 11); a.stage = 0; } } if (a.doing === 'bait') a.bait = f; } } }
  }
  fishNext(a) {
    const K = this.K; if (this.runT > 0) { this.dart(a); a.doT = rand(0.35, 0.8); return; } if (a.fear > 0) { a.fear = 0; a.sus = 0; } if (a.doing === 'bait') { a.wary = rand(4, 12); a.bait = null; a.doing = 'swim'; }
    const walker = !a.deep; a.slot.set(rand(-1, 1), rand(-0.6, 0.6), rand(-1, 1)).multiplyScalar(0.25 + a.size * (0.9 + Math.sqrt(this.list.length) * 0.75) + (K.spread || 0)); a.doing = !this.awake ? 'rest' : R() < (K.lazy > 1 ? 0.4 : 0.12) ? 'rest' : 'swim'; a.doT = rand(1.5, 5) * (K.lazy || 1); if (walker) { a.rest(); if (a.doing === 'rest') { a.halt(); a.wish.sit = 1; } else a.go(this.lead.x + a.slot.x * 2, this.lead.z + a.slot.z * 2, K.walk * rand(0.7, 1.2)); a.mv.guard = 0; return; } if (K.jumps && this.awake && this.near < 60 && R() < K.jumps && a.far > 5) a.jump();
  }
  dart(a) { const q = Math.atan2(a.pos.x - this.from.x, a.pos.z - this.from.z) + rand(-0.9, 0.9), d = 3 + a.size * 6; a.fear = 1; a.doing = 'flee'; const x = a.pos.x + Math.sin(q) * d, z = a.pos.z + Math.cos(q) * d; if (a.deep) { a.goal.set(x, a.pos.y - rand(0, 0.8), z); a.pace = this.K.run * rand(0.8, 1.1); if (this.K.jumps > 0.1 && R() < 0.3) a.jump(); } else a.go(x, z, this.K.run); }
  steer(a, dt) { // every frame for a fish that is not afraid
    if (a.wary > 0) a.wary -= dt; if (!a.deep || a.fear > 0 || a.leash) return; const K = this.K, f = a.bait; if (a.doing === 'bait' && f) { const d = Math.hypot(f.pos.x - a.pos.x, f.pos.z - a.pos.z); a.stT = (a.stT || 0) - dt; if (a.stage === 0) { const q = a.mv.t * 0.7 * a.side; a.goal.set(f.pos.x + Math.sin(q) * (0.5 + a.size * 1.4), f.pos.y - 0.3, f.pos.z + Math.cos(q) * (0.5 + a.size * 1.4)); a.pace = K.walk * (d > 2 ? 1.3 : 0.6); if (d < 1.2 + a.size * 1.5 && a.stT < 0) { a.stT = rand(1.2, 3); if (R() < 0.6) { a.stage = 1; a.stT = 1.5; } } } else { a.goal.set(f.pos.x, f.pos.y - 0.12, f.pos.z); a.pace = K.walk * 1.1; if (d < a.size * 0.62 + 0.05 || a.stT < 0) { a.mv.bite = 1; a.stage = 0; a.stT = rand(1.5, 3.5); a.speed = 0; f.nibble?.(a); } } return; }
    B.copy(a.slot).applyAxisAngle(UP, Math.sin(a.mv.t * 0.2 + a.mv.seed * 6) * 0.6).add(this.lead); if (this.list.length === 1) B.copy(this.lead); a.goal.copy(B); const d = flat(a.pos, a.goal); a.pace = a.doing === 'rest' ? K.walk * 0.18 : K.walk * clamp(0.45 + d * 0.3, 0.4, 1.7);
  }
}
const UP = new THREE.Vector3(0, 1, 0);
