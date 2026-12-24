// The small animals beside the trail. Foxes that trot ahead and show you where something is buried, and squirrels that run up the nearest tree.
import { ISLE } from './isle.js';
import { Beast, fetchBeast } from './beasts.js';
import { rng } from './world.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), hyp = Math.hypot;
export const trunk = (o, h) => { const q = h / o.s, r = q < 2.6 ? .115 - q / 2.6 * .03 : q < 5.6 ? .085 - (q - 2.6) / 3 * .04 : .03; return r * 1.1 * o.s; };
// Who is where today. Only depends on the trail, the trees and the day.
export function lives(land, grid, nights) {
  const out = []; const tree = (x, z, r) => { let b = null, bd = r; const c = Math.floor(x / 32), d = Math.floor(z / 32); for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) for (const o of (grid && grid.get((c + i) + ',' + (d + j))) || []) { const q = hyp(o.x - x, o.z - z); if (o.s > .9 && q < bd) { bd = q; b = o; } } return b; };
  land.trail.forEach((t, k) => { const r = rng(4100 + nights * 53 + k * 11), n = t.length; if (k > 3 || ISLE.bare) return; const away = (x, z, m) => land.places.every(p => hyp(p.x - x, p.z - z) > m); { const i = Math.round(n * (.2 + r() * .45)), s = r() < .5 ? 1 : -1; if (away(t[i][0], t[i][1], 26)) out.push({ kind: 'fox', trail: k, i, s, id: 'fox' + k }); } if (k > 2) return; let d = 20 + r() * 20; for (let i = 3; i < n - 3; i++) { d -= hyp(t[i][0] - t[i - 1][0], t[i][1] - t[i - 1][1]); if (d > 0) continue; const o = tree(t[i][0], t[i][1], 9); if (!o || !away(o.x, o.z, 16)) { d = 6; continue; } d = 46 + r() * 50; const a = r() * 6.28, q = 1.1 + r() * 1.4; let x = o.x + Math.sin(a) * q, z = o.z + Math.cos(a) * q; out.push({ kind: 'squirrel', trail: k, i, x, z, tree: o, id: 'sq' + k + '-' + i, nut: r() < .55 }); } }); return out;
}
export class Life {
  constructor(scene, land, grid, finds) { this.scene = scene; this.land = land; this.grid = grid; this.finds = finds; this.live = new Map(); this.free = { fox: [], squirrel: [] }; this.L = {}; this.list = []; this.gone = new Set(); this.say = null; this.told = 0; this.ground = (x, z) => land.at(x, z); }
  async load(loader, layers) { if (this.wait) return this.wait; return this.wait = Promise.all(['fox', 'squirrel'].map(async k => { this.L[k] = await fetchBeast(loader, k, layers); })); }
  set(nights) { for (const [i, a] of this.live) this.drop(i, a); this.list = lives(this.land, this.grid, nights); this.gone = new Set(); this.nights = nights; }
  drop(i, a) { this.live.delete(i); a.b.show(false); this.free[a.p.kind].push(a.b); }
  // hush: nobody comes out while something dangerous is happening. on(kind, what, animal): tells the journey.
  update(dt, w, eye, on, hush) {
    this.t = (this.t || 0) + dt; this.list.forEach((p, i) => { if (this.live.has(i) || this.gone.has(i) || !this.L[p.kind] || hush) return; const t = this.land.trail[p.trail][p.i], x = p.x === undefined ? t[0] : p.x, z = p.z === undefined ? t[1] : p.z, d = hyp(x - w.x, z - w.z); if (d > (p.kind === 'fox' ? 62 : 34) || d < (p.kind === 'fox' ? 20 : 12)) return; const b = this.free[p.kind].pop() || new Beast(this.L[p.kind], this.scene); b.show(true); b.free = true; b.lift = 0; b.v = 0; b.g.quaternion.identity(); const a = { p, b, st: 'idle', t: 0, leg: 0 }; if (p.kind === 'fox') { const [X, Z] = this.beside(p.trail, p.i, p.s * 2.4); b.at(X, Z, Math.atan2(w.x - X, w.z - Z)); } else b.at(p.x, p.z, p.i * 1.7); this.live.set(i, a); });
    for (const [i, a] of this.live) { a.t += dt; const b = a.b, d = hyp(b.x - w.x, b.z - w.z); if (a.p.kind === 'fox') this.fox(dt, a, w, d, on, hush); else this.squirrel(dt, a, w, d, on); if (a.st === 'gone' || d > 95) { this.gone.add(i); this.drop(i, a); continue; } if (a.st !== 'climb' && a.st !== 'up') b.set(dt, this.ground, eye); }
  }
  beside(k, i, off) { const t = this.land.trail[k]; i = clamp(i, 1, t.length - 2); const dx = t[i + 1][0] - t[i - 1][0], dz = t[i + 1][1] - t[i - 1][1], l = hyp(dx, dz) || 1; return [t[i][0] - dz / l * off, t[i][1] + dx / l * off]; }
  // Sits and looks, trots ahead twice, then digs something up beside the trail. Run at it and it is gone.
  fox(dt, a, w, d, on, hush) {
    const b = a.b, T = this.land.trail[a.p.trail]; if ((d < 5 && w.v > 5.2 || d < 2.2 || hush) && a.st !== 'flee' && a.st !== 'dig') { a.st = 'flee'; a.t = 0; const [x, z] = [b.x - w.x, b.z - w.z], l = hyp(x, z) || 1; a.to = [b.x + x / l * 60 + z / l * 20, b.z + z / l * 60 - x / l * 20]; on('yip', a); }
    if (a.st === 'idle') { b.stop(dt); b.rest = d < 24 ? 'look' : 'idle'; b.face(dt, w.x, w.z, 2.5); if (d < 24 && !a.said) { a.said = 1; on('fox', a); } if (d < 13 || a.t > 40) { a.st = 'trot'; a.t = 0; a.at = clamp(a.p.i + 9, 2, T.length - 3); } }
    else if (a.st === 'trot') { const q = T[clamp(a.p.i + 1, 1, T.length - 2)]; if (hyp(q[0] - b.x, q[1] - b.z) < 2.6 && a.p.i < a.at) a.p.i++; const [x, z] = this.beside(a.p.trail, a.p.i + 1, a.p.s * 1.2); b.to(dt, x, z, clamp(3 + (14 - d) * .45, 2.2, 6.6)); if (a.p.i >= a.at) { a.st = a.leg++ < 1 ? 'wait' : 'side'; a.t = 0; if (a.st === 'side') a.to = this.spot(a); } }
    else if (a.st === 'wait') { b.stop(dt); b.rest = 'look'; b.face(dt, w.x, w.z, 3.5); if (d < 10) { a.st = 'trot'; a.t = 0; a.at = clamp(a.p.i + 8, 2, T.length - 3); } if (a.t > 45 || d > 50) { a.st = 'flee'; a.t = 0; a.to = this.beside(a.p.trail, a.p.i, a.p.s * 70); } }
    else if (a.st === 'side') { if (b.to(dt, a.to[0], a.to[1], 3.2) < .3) { a.st = 'dig'; a.t = 0; b.v = 0; b.play('snap', false, .15); } }
    else if (a.st === 'dig') { b.stop(dt); if (a.t > .4 && a.t < 2.4) on('dirt', a); if (a.t > 2.6) { b.free = true; const f = [Math.sin(b.yaw), Math.cos(b.yaw)]; this.finds.add('coin', b.x + f[0] * .45, b.z + f[1] * .45, 3 + (this.nights + a.p.trail) % 3); on('stash', a); a.st = 'proud'; a.t = 0; } }
    else if (a.st === 'proud') { b.stop(dt); b.rest = 'look'; b.face(dt, w.x, w.z); if (a.t > 2.4 || d < 4) { a.st = 'flee'; a.t = 0; a.to = this.beside(a.p.trail, a.p.i, a.p.s * 70); } }
    else if (a.st === 'flee') { b.free = true; b.to(dt, a.to[0], a.to[1], 7.4); if (a.t > 9 || d > 46) a.st = 'gone'; }
  }
  spot(a) { for (let q = 0; q < 14; q++) { const [x, z] = this.beside(a.p.trail, a.p.i + (q >> 1), a.p.s * (q % 2 ? -1 : 1) * (4.4 + q * .1)); if (Math.abs(this.land.at(x + .8, z) - this.land.at(x - .8, z)) < .9 && Math.abs(this.land.at(x, z + .8) - this.land.at(x, z - .8)) < .9) return [x, z]; } return this.beside(a.p.trail, a.p.i, 2.6); }
  squirrel(dt, a, w, d, on) {
    const b = a.b, o = a.p.tree; if (a.st === 'idle') { b.stop(dt); b.rest = a.t % 5 < 3.4 ? 'eat' : 'look'; if (d < (w.v > 5 ? 9.5 : w.v > 2 ? 6.6 : 4.2)) { a.st = 'dash'; a.t = 0; on('scold', a); } return; }
    if (a.st === 'dash') { const r = trunk(o, .3) + .05, x = b.x - o.x, z = b.z - o.z, l = hyp(x, z) || 1; b.to(dt, o.x + x / l * r, o.z + z / l * r, 5.2, 14); if (l < r + .16 || a.t > 2) { a.st = 'climb'; a.t = 0; a.h = .1; a.a = Math.atan2(x, z); a.top = 3.2 + (a.p.i % 5) * .5; a.y0 = this.land.at(o.x, o.z); b.free = false; b.go('run', .1); } return; }
    // Up the trunk in a spiral, belly to the bark, always round the far side.
    const far = Math.atan2(o.x - w.x, o.z - w.z), side = Math.atan2(Math.sin(far - a.a), Math.cos(far - a.a)); let v = 0; if (a.st === 'climb') { v = 2.3; a.h += dt * v; a.a += clamp(side, -1, 1) * dt * 1.4 * (a.h < a.top * .7 ? 1 : .3); if (a.h >= a.top) { a.st = 'up'; a.t = 0; b.go('look', .15); if (a.p.nut) { on('nut', a); a.drop = 1; } } } else { if (Math.abs(side) > 1.9 && !a.hide) a.hide = 1; if (a.hide && Math.abs(side) < .5) a.hide = 0; if (a.hide && d < 12) { a.a += Math.sign(side) * dt * 1.9; if (b.clip !== 'run') b.go('run', .1); } else if (b.clip === 'run') b.go('look', .15); if (a.drop && a.t > .75) { a.drop = 0; const q = 1 + trunk(o, 1); this.finds.add('acorn', o.x + Math.sin(far + 2.6) * q, o.z + Math.cos(far + 2.6) * q, 1 + a.p.i % 2); on('plop', a); } }
    const R = trunk(o, a.h) + .012, s = Math.sin(a.a), c = Math.cos(a.a), lean = a.hide ? Math.sign(side) * 1.1 : 0; b.x = o.x + s * R; b.z = o.z + c * R; b.g.position.set(b.x, a.y0 + a.h, b.z); b.g.rotation.set(0, 0, 0); b.g.rotation.order = 'YXZ'; b.g.rotation.set(-Math.PI / 2, a.a + Math.PI, 0); if (lean) b.g.rotateY(lean); b.m.update(dt * 1.3); b.far = 6;
  }
  // A shot: foxes run off into the trees and squirrels make for their trunk.
  scare(w) { for (const a of this.live.values()) { if (a.p.kind === 'fox') { if (a.st !== 'flee') { a.st = 'flee'; a.t = 0; const x = a.b.x - w.x, z = a.b.z - w.z, l = hyp(x, z) || 1; a.to = [a.b.x + x / l * 60 + z / l * 20, a.b.z + z / l * 60 - x / l * 20]; } } else if (a.st === 'idle') { a.st = 'dash'; a.t = 0; } } }
  show(on) { for (const a of this.live.values()) a.b.show(on); }
}
