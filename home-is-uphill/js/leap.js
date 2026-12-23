// How everybody else gets over the mountain. Looks a few steps ahead: jumps what is low, walks round what is big, bounds up steep steps and drops off ledges.
import { ISLE } from './isle.js';
const G = 11.6, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), turn = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a));
// How springy they are. Below 1 they put a hand on it and swing their legs over.
const SPRY = { frida: 1.25, kaja: 1.2, tam: 1.15, ivar: 1.05, runa: 1, signe: 1, gro: .9, odd: .8, halvard: .7, eskil: .7 };
// Low stones that lie in somebody's way: [trail, point, side of the path, size].
export const STEPS = ISLE.stones || [[0, 29, .8, .3], [0, 86, -.8, .27], [0, 113, .8, .33], [1, 11, .8, .29], [1, 133, -.8, .31], [2, 53, .8, .3], [2, 64, -.8, .26], [2, 162, .8, .34], [2, 224, .8, .3], [3, 26, .8, .33], [3, 49, -.8, .29], [3, 70, .8, .3], [3, 91, .8, .27], [3, 137, -.8, .32], [4, 24, .8, .3], [4, 46, -.8, .31], [4, 80, .8, .29]];
export const stepAt = (L, [k, i, o]) => { const T = L.trail[k], a = T[i - 1], b = T[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [T[i][0] - (b[1] - a[1]) / l * o, T[i][1] + (b[0] - a[0]) / l * o]; };

export class Leap {
  constructor(J) { this.J = J; }
  // The first thing in the way. low: to jump over. tall: to walk round.
  ahead(x, z, yaw, reach, wide = .26) {
    const W = this.J.w, fx = Math.sin(yaw), fz = Math.cos(yaw), L = []; let low = null, tall = null; const cells = new Set();
    for (const d of [0, reach / 2, reach]) cells.add(Math.floor((x + fx * d) / 16) + ',' + Math.floor((z + fz * d) / 16));
    for (const c of cells) for (const s of W.cells.get(c) || []) {
      if (s.box || s.dead) continue; const dx = s.x - x, dz = s.z - z, a = dx * fx + dz * fz, b = dx * fz - dz * fx, r = s.r; if (a < -r || a - r > reach) continue;
      if (s.top && s.top < .9) { if (Math.abs(b) > r + wide) continue; const h = Math.sqrt(Math.max(.012, r * r - b * b)); if (!L.some(q => q.s === s)) L.push({ s, near: a - h, far: a + h, top: s.top }); }
      else if (r < 2.6 && a > 0 && Math.abs(b) < r + .4 && (!tall || a - r < tall.near)) tall = { near: a - r, x: s.x, z: s.z, r, b, s };
    }
    if (W.trees) for (const c of new Set([0, reach].map(d => Math.floor((x + fx * d) / 32) + ',' + Math.floor((z + fz * d) / 32)))) for (const o of W.trees.get(c) || []) { const dx = o.x - x, dz = o.z - z, a = dx * fx + dz * fz, b = dx * fz - dz * fx, r = .16 * o.s; if (a > 0 && a - r < reach && Math.abs(b) < r + .4 && (!tall || a - r < tall.near)) tall = { near: a - r, x: o.x, z: o.z, r, b, s: o }; }
    // Things that lie close together are one jump.
    L.sort((p, q) => p.near - q.near); for (const q of L) { if (q.far < -.05) continue; if (!low) low = { near: q.near, far: q.far, top: q.top }; else if (q.near < low.far + .8 && q.far - low.near < 1.9) { low.far = Math.max(low.far, q.far); low.top = Math.max(low.top, q.top); } }
    return { low, tall };
  }
  // yaw, want: where they would go. room: how far to the place where they want to stop. Gives back where to go now, and how fast.
  mind(p, dt, yaw, want, room = 99, free = false) {
    const w = p.w, L = this.J.land; if (w.over) return [null, w.over.v]; w.prep = 0; w.calm = Math.max(0, (w.calm || 0) - dt); if (yaw === null || want < .2 || w.kneel > .02 || w.trip > 0 && !free) return [yaw, want];
    const spry = SPRY[p.id] || .95, h = this.ahead(w.x, w.z, w.yaw, 1.5 + w.v * .5), q = h.low, straight = Math.abs(turn(w.yaw, yaw)) < .55;
    if (q && q.near < room && straight && !(h.tall && h.tall.near < q.far + .5)) {
      const up = Math.sqrt(2 * G * (q.top + .2)) * (.95 + .05 * spry), T = 2 * up / G, v = clamp((q.far - q.near + .9) / T, 1.35, 5), off = .3 + v * .06, m = q.far + .3, rise = (L.at(w.x + Math.sin(w.yaw) * m, w.z + Math.cos(w.yaw) * m) - L.at(w.x, w.z)) / m, v0 = up + rise * v * (rise > 0 ? 1.1 : .6); w.prep = 1; want = Math.max(want, v);
      if (q.near <= off) { const hand = spry < .95 && q.top > .4 && w.v < 2.6; this.spring(p, v0, Math.max(v, w.v)); if (hand) { const m = (q.near + q.far) / 2, sd = Math.sin(w.phase) > 0 ? 1 : -1, x = w.x + Math.sin(w.yaw) * m - Math.cos(w.yaw) * .34 * sd, z = w.z + Math.cos(w.yaw) * m + Math.sin(w.yaw) * .34 * sd; w.over.hand = { x, z, y: L.at(x, z) + q.top + .02, side: sd > 0 ? 1 : 0 }; } return [null, w.over.v]; }
      return [yaw, want];
    }
    if (free) return [yaw, want];
    // Round a big stone or a tree, on the side that is nearer to where they are going.
    const o = h.tall; if (o && o.near < Math.min(2.4, room)) { const dx = o.x - w.x, dz = o.z - w.z, d = Math.hypot(dx, dz), c = Math.atan2(dx, dz), half = Math.asin(Math.min(1, (o.r + .46) / Math.max(d, .01))), a = turn(c, yaw); if (Math.abs(a) < half) { if (!p.dodge || p.dodge.s !== o.s) p.dodge = { s: o.s, k: Math.abs(a) > .06 ? Math.sign(a) : L.path(w.x + Math.cos(c), w.z - Math.sin(c)) < L.path(w.x - Math.cos(c), w.z + Math.sin(c)) ? 1 : -1 }; yaw = c + half * p.dodge.k; } }
    // Steep ground: every so often a bound up, or a drop down to the next step.
    if (w.v > .7 && w.calm <= 0) { const e = .9, s = (L.at(w.x + Math.sin(w.yaw) * e, w.z + Math.cos(w.yaw) * e) - L.at(w.x, w.z)) / e; if (Math.abs(s) > .5 && straight && room > 2) { w.calm = (2.4 + Math.random() * 4.5) / spry; if (spry > .85) this.spring(p, s > 0 ? 1.75 + s * 1.9 : 1.5, s > 0 ? 1.75 : 1.6); if (w.over) return [null, w.over.v]; } }
    return [yaw, want];
  }
  // Still standing in what was jumped: nothing pushes them until they are out of it.
  up(w) { if (w.over) return 9; if (w.past) { for (const s of this.J.w.cells.get(Math.floor(w.x / 16) + ',' + Math.floor(w.z / 16)) || []) if (s.top && !s.dead && Math.hypot(w.x - s.x, w.z - s.z) < s.r + .36) return 9; w.past = 0; } return w.hop; }
  spring(p, v0, v) { const w = p.w; w.past = 1; w.vy = w.v0 = v0; w.hop = Math.max(w.hop, .001); w.over = { v }; w.lead = Math.sin(w.phase) > 0; w.v = Math.max(w.v, v * .9); w.bank = 0; if (p.fx) p.fx('step', w, .8); }
  // Up and down. y: how high the ground is where they are now.
  fly(p, dt, y) {
    const w = p.w; w.soft = Math.max(0, (w.soft || 0) - dt * 3.4); const drop = w.y - y; if (!w.vy && !(w.hop > 0) && drop > .45 && drop < 6) { w.hop = .001; w.vy = -.01; w.v0 = 3.4; w.over = w.over || { v: w.v }; }
    if (w.vy || w.hop > 0) { w.vy -= G * dt; w.hop += w.vy * dt + drop; w.y = y; if (w.hop <= 0 && w.vy < 0) { const hit = -w.vy; w.hop = w.vy = 0; w.over = null; w.soft = 1; w.calm = Math.max(w.calm || 0, .8); if (p.fx) p.fx('step', w, clamp(hit * .3, .5, 1.4)); const b = this.J.g.bits; if (b && b.puff && this.J.w && Math.hypot(this.J.w.x - w.x, this.J.w.z - w.z) < 24) b.puff({ x: w.x, y: w.y + .04, z: w.z }, 4, [.32, .28, .21], .1, .5, .24); return 'landed'; } }
    else w.y += (y - w.y) * Math.min(1, dt * 15); return null;
  }
  // An animal on a string: it jumps when it gets there, not when its owner does.
  beast(b, dt) {
    if (!b.w0) b.w0 = { hop: 0, vy: 0 }; const w = b.w0; if (!w.vy && b.v > .25) { const q = this.ahead(b.x, b.z, b.yaw, 1.1, .12).low; if (q && q.near < .5 + b.v * .06) { w.vy = w.v0 = Math.sqrt(2 * G * (q.top + .2)); w.go = clamp((q.far - q.near + 1.25) / (2 * w.vy / G), 1.7, 4); w.hop = .001; } }
    if (w.vy) { w.vy -= G * dt; w.hop += w.vy * dt; const m = Math.max(0, w.go * dt - b.v * dt); b.x += Math.sin(b.yaw) * m; b.z += Math.cos(b.yaw) * m; if (w.hop <= 0) { w.hop = w.vy = 0; } } b.lift = Math.max(0, w.hop); b.tip = w.vy ? -clamp(w.vy / w.v0, -1, 1) * .42 : (b.tip || 0) * Math.exp(-dt * 14); return !!w.vy;
  }
}
