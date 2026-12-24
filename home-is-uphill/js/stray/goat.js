// Ballast, the goat: she knows the way, walks ahead, waits, complains, eats the wrong things and is never once wet.
import * as T from '../../vendor/three.module.js';
import { Beast, BEAST, fetchBeast } from '../beasts.js';
import W from './words.js';
const hyp = Math.hypot, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, turn = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a));
// Brown in front and behind, white round the middle, a white blaze, and the left horn a good bit shorter than the right.
function ballast(src) {
  const G = src.geometry, P0 = G.attributes.position, C0 = G.attributes.color, J = G.attributes.skinIndex, Q = G.attributes.skinWeight, name = src.skeleton.bones.map(b => b.name), n = P0.count, P = new Float32Array(n * 3), C = new Float32Array(n * 4), top = [0, 0]; const head = i => { let j = 0; for (let k = 1; k < 4; k++) if (Q.getComponent(i, k) > Q.getComponent(i, j)) j = k; return name[J.getComponent(i, j)]; };
  for (let i = 0; i < n; i++) { let x = P0.getX(i), y = P0.getY(i), z = P0.getZ(i), r = C0.getX(i), g = C0.getY(i), b = C0.getZ(i), a = C0.itemSize > 3 ? C0.getW(i) : 1; const h = head(i), horn = h === 'Head' && y > 1.0 && a < .3;
    if (horn && x > .005) { const k = clamp((y - 1.0) / .3, 0, 1); y = 1.0 + (y - 1.0) * .56; z = z + k * .055; } // broken off once, and worn smooth
    if (!horn && z > .27 && y < .74 && h !== 'Head') z = .27 + (z - .27) * .42; // a chest, not two bumps
    if (!(r < .27 && a < .03)) { const w = Math.sin(x * 8.3 + 2.1 + Math.sin(z * 6.1) * .9) * .22 + Math.sin(y * 13 + z * 5.7) * .1 + .05 * Math.sin(z * 57 + y * 43), belt = sm(.36, .24, Math.abs(z + .10 + w * .5)), sock = sm(.30, .24, y + w * .2), blaze = h === 'Head' ? sm(.034, .020, Math.abs(x)) : 0, k = Math.max(belt, sock, blaze), dark = h === 'Head' || /Neck/.test(h) ? .8 : 1; r = r * .33 * dark * (1 - k) + r * .84 * k; g = g * .175 * dark * (1 - k) + g * .80 * k; b = b * .085 * dark * (1 - k) + b * .70 * k; }
    P.set([x, y, z], i * 3); C.set([r, g, b, a], i * 4); }
  G.setAttribute('position', new T.BufferAttribute(P, 3)); G.setAttribute('color', new T.BufferAttribute(C, 4));
}
BEAST.ballast = { k: 1, walk: 1.1, run: 6, half: .35, from: 'goat', prep: ballast };
const X = new T.Vector3(1, 0, 0), q0 = new T.Quaternion();
// Folded legs, for lying down: how far each joint turns.
export const FOLD = { ThighL: -1.25, ThighR: -1.25, ShinL: 2.1, ShinR: 2.1, FootL: -1.5, FootR: -1.5, ArmL: -.55, ArmR: -.55, ForeL: 1.9, ForeR: 1.9, HandL: -2.2, HandR: -2.2, Neck1: -.12 }; if (typeof window !== 'undefined') window.FOLD = FOLD;
const AT = { cove: 1, organ: 1, west: 1, neck: 1, hole: 1, east: 1, out: 1, ask: 1, back: 1, lens: 1, cellar: 1, head: 1 };
export class Goat {
  constructor(J) { this.J = J; this.s = 0; this.k = -1; this.lie = 0; this.still = 0; this.mood = 'go'; this.t = 0; this.last = -30; this.side = 1; }
  async load(loader) { const lv = this.J.g.q ? this.J.g.q.level : 2, L = await fetchBeast(loader || this.J.g.loader, 'ballast', [6, 9, 12, 14][lv]); if (!L) return; const b = this.b = new Beast(L, this.J.g.scene); b.g.scale.setScalar(.96); b.size = .96; b.rest = 'eat'; b.show(false); const J = this.J; this.spot = { id: 'ballast', x: 0, z: 0, r: 1.5, say: () => 'Scratch the goat', on: () => this.near && !this.air && !this.over && this.still > 1.2 && J.w.v < 1.2 && b.v < .4 && J.t - (this.scr || -9) > 5, act: () => this.scratch() }; J.spots.push(this.spot); }
  show(on) { this.off = !on; if (this.b && this.off) this.b.show(false); }
  // One thing said to her, never the same twice until all of them have been said.
  say(k, gap = 55) { const J = this.J, q = J.tale, L = W.ballast[k]; if (!L || q.q.length || q.busy || J.t - this.last < gap || J.talking) return false; let i = 0; while (i < L.length && q.has('b-' + k + i)) i++; if (i >= L.length) return false; this.last = J.t; q.note('b-' + k + i); q.think([L[i]]); return true; }
  scratch() { const J = this.J, w = J.w, b = this.b; this.scr = J.t; this.rub = 3.4; w.yaw = Math.atan2(b.x - w.x, b.z - w.z); w.stoop = 1; J.near = null; J.g.snd.fx('cloth'); this.last = -99; if (!this.say('scratch', 0)) this.bleat(); }
  bleat() { const J = this.J, b = this.b, d = hyp(b.x - J.w.x, b.z - J.w.z); J.g.snd.out('bleat', clamp(d / 45, 0, .9), Math.sin(J.cam.yaw + Math.PI - Math.atan2(b.x - J.w.x, b.z - J.w.z))); }
  // Along the trail: metres to a place, and the way it points there.
  spotAt(k, s) { const t = this.J.land.trail[k], l = this.J.len[k]; s = clamp(s, 0, l[l.length - 1] - .01); let i = this.i || 0; if (i >= l.length - 1) i = 0; while (i > 0 && l[i] > s) i--; while (i < l.length - 2 && l[i + 1] <= s) i++; this.i = i; const u = (s - l[i]) / (l[i + 1] - l[i] || 1), a = t[i], b = t[i + 1], dx = b[0] - a[0], dz = b[1] - a[1], d = hyp(dx, dz) || 1; return { x: a[0] + dx * u, z: a[1] + dz * u, fx: dx / d, fz: dz / d }; }
  put(x, z, yaw) { const b = this.b; b.at(x, z, yaw); b.v = 0; b.show(true); }
  // Not where somebody can see it happen.
  unseen(x, z) { const J = this.J, p = J.cam.p || J.g.cam.position, d = hyp(x - p.x, z - p.z), a = turn(J.cam.yaw, Math.atan2(x - p.x, z - p.z)); return d > 90 || Math.abs(a) > 1.35; }
  update(dt, eye) {
    const J = this.J, b = this.b, q = J.tale; if (!b || !q || this.off || dt <= 0) return; this.t += dt; const w = J.w, id = q.stage.id; if (id === 'hole' && !this.over && q.has('blow')) { const l = J.m.hole.B[3]; this.put(l.x + 1.7, l.z + 1.2, -2.4); this.shelf(); } if (this.over) { this.over(dt, eye); this.draw(dt, eye); return; }
    if (id === 'light' || id === 'free') this.door(dt); else if (id === 'cove' && !q.has('bow')) this.cheese(dt); else if (AT[id]) this.guide(dt, id); const d = hyp(b.x - w.x, b.z - w.z); this.near = d < 2.2; if (this.spot) { this.spot.x = b.x; this.spot.z = b.z; }
    if (this.rub > 0) { this.rub -= dt; w.stoop = this.rub > .5 ? 1 : 0; b.stop(dt); b.face(dt, w.x, w.z, 1.6); if (this.rub <= 0) w.stoop = 0; }
    this.draw(dt, eye);
  }
  draw(dt, eye) {
    const b = this.b, w = this.J.w; b.gaze = !this.lie && this.look && hyp(w.x - b.x, w.z - b.z) < 26 ? { x: w.x, z: w.z, y: w.y + .5 } : null; b.lift = -.40 * sm(0, 1, this.fold || 0) + (this.up || 0); b.set(dt, this.air ? () => this.airY : (x, z) => w.ground(x, z), eye); if (this.air) b.g.rotation.x = -(this.spin || 0) - .25; this.fold = clamp((this.fold || 0) + (this.lie ? dt : -dt * 1.6) / .9, 0, 1); const k = sm(0, 1, this.fold); if (k > 0) for (const n in FOLD) { const o = b.bones[n]; if (o) o.quaternion.multiply(q0.setFromAxisAngle(X, FOLD[n] * k)); }
    if (!this.air) this.part(w);
  }
  // Nobody stands inside a goat.
  part(w) { const b = this.b; for (const s of [.3, -.25]) { const cx = b.x + Math.sin(b.yaw) * s, cz = b.z + Math.cos(b.yaw) * s, x = w.x - cx, z = w.z - cz, d = hyp(x, z), m = .52; if (d < m && d > .01) { const X = cx + x / d * m, Z = cz + z / d * m; if (w.free(X, Z)) { w.x = X; w.z = Z; } else { b.x -= x / d * (m - d); b.z -= z / d * (m - d); } } } }
  // The blowhole: onto the flat rock, a look over the shoulder, and up.
  leap() {
    const J = this.J, b = this.b, H = J.m.hole, q = J.tale; if (!b || !H) return; H.goat = 1; let st = 0, t = 0, near = 0; this.lie = 0; this.up = 0;
    this.over = (dt, eye) => { t += dt; const w = J.w, d = hyp(H.x - b.x, H.z - b.z);
      if (st === 0) { this.look = false; if (d > .35) b.to(dt, H.x, H.z, d > 5 ? 2.6 : 1.25, 4); else { b.stop(dt); st = 1; t = 0; } if (d < 1.6) this.up = Math.min(.1, (this.up || 0) + dt * .3); if (t > 14) { this.put(H.x, H.z, b.yaw); st = 1; t = 0; } }
      else if (st === 1) { b.stop(dt); b.rest = 'look'; this.look = true; b.face(dt, w.x, w.z, 2); this.up = .1; if (t > 1.6 && (q.q.length <= 2 || t > 16)) { H.hush = 1; near += dt; if (near > 1.5 && H.sp < 0) { H.hush = 0; H.blow(1); this.bleat(); st = 2; t = 0; this.look = false; this.air = 1; b.rest = 'idle'; } } }
      else if (st === 2) { const k = clamp((t - .06) / 3.7, 0, 1), p = H.arc(k), n = H.arc(Math.min(1, k + .02)); b.x = p.x + 1.7 * k; b.z = p.z + 1.2 * k; b.yaw = Math.atan2(n.x - p.x, n.z - p.z); b.v = 5.4 * Math.sin(k * Math.PI); this.airY = p.y; this.spin = Math.sin(k * 9) * .5; if (k >= 1) { this.air = 0; this.up = 0; b.v = 0; H.goat = 0; this.bleat(); this.shelf(); } } };
  }
  // Up on the ledge, chewing.
  shelf() { const J = this.J, b = this.b, H = J.m.hole, q = J.tale; let t = 0; this.over = dt => { t += dt; b.stop(dt); b.rest = t % 9 < 5 ? 'eat' : 'look'; this.look = b.rest === 'look'; b.face(dt, H.x, H.z, 1.5); if (!q.at('hole')) { this.over = null; this.k = -1; } }; }
  // At the start: busy with one of Dad's cheeses.
  cheese(dt) { const J = this.J, b = this.b, c = J.tale.bow, w = J.w; if (this.k !== -2) { this.k = -2; const x = c.x + 2.6, z = c.z - 1.9; this.put(x, z, Math.atan2(c.x - x, c.z - z) + .7); } b.stop(dt); b.rest = hyp(w.x - b.x, w.z - b.z) < 4 && this.t % 9 > 6 ? 'look' : 'eat'; this.look = b.rest === 'look'; if (hyp(w.x - b.x, w.z - b.z) < 7) J.tale.once('b-meet', W.ballast.meet) && this.bleat(); }
  // At the end: in the door of the lighthouse, because somebody should.
  door(dt) { const J = this.J, b = this.b, p = J.tale.P('tower'), w = J.w; if (this.k !== -3) { this.k = -3; const y = J.m.lamp.yaw ?? -2.4; const a = J.m.lamp.doorAt ? J.m.lamp.doorAt() : { x: p.x - 3.9, z: p.z + 3.9, yaw: -.785 }; this.put(a.x, a.z, a.yaw); void y; } b.stop(dt); b.rest = this.t % 23 > 15 ? 'look' : 'idle'; this.look = hyp(w.x - b.x, w.z - b.z) < 14; if (J.tale.over && this.look && hyp(w.x - b.x, w.z - b.z) < 4.5) J.tale.once('b-bye', W.ballast.goodbye); }
  guide(dt, id) {
    const J = this.J, b = this.b, w = J.w, k = J.step.trail, len = J.len[k], a = J.along(k), t = J.land.trail[k], me = len[a.i], end = len[len.length - 1], on = a.off < 16; let first = false;
    if (this.k !== k) { this.k = k; this.i = 0; first = true; this.s = clamp(me + 9, 0, end - 3); const p = this.spotAt(k, this.s), d = hyp(b.x - p.x, b.z - p.z); if (d > 60 || !b.g.visible) this.put(p.x + p.fz * 1.1, p.z - p.fx * 1.1, Math.atan2(-p.fx, -p.fz)); }
    // how far she may go: to the end, and not into the sea
    let far = end - 4; const tide = J.m.tide; if (k === 2 || k === 8) for (let i = a.i; i < t.length && len[i] < me + 40; i++) if (tide.at(t[i][0], t[i][1]) > J.land.at(t[i][0], t[i][1]) - .06 && tide.k > .02 && Math.abs(t[i][0] - 24) < 160) { far = Math.min(far, len[i] - 2.6); break; }
    const wet = far < me + 26 && far < end - 5 && w.y > tide.at(w.x, w.z) + .04, want = wet && tide.k > .3 ? far : Math.min(far, me + (w.v > 3 ? 11 : w.v > .4 ? 7.5 : Math.max(5, Math.min(9, this.s - me)))); const flood = id === 'hole' && w.x > 21 && w.x < 95 && tide.to > 0; if (Math.abs(this.s - want) > 40) this.s = want; if (flood) { let i = a.i; while (i < t.length - 1 && t[i][0] < 101) i++; this.s = len[i]; } else if (this.s < want) this.s = Math.min(want, this.s + dt * 9); else if (this.s > me + 13 && !on) this.s = Math.max(me + 9, this.s - dt * 6); if (!flood) this.s = Math.min(this.s, Math.max(far, 0));
    const sit = J.sat, p = sit ? null : this.spotAt(k, this.s), sd = wet ? -2.6 : sm(-1, 1, Math.sin(this.s * .06)) * 2 - 1, gx = sit ? w.x + Math.cos(w.yaw) * 1.15 : p.x + p.fz * sd * 1.2, gz = sit ? w.z - Math.sin(w.yaw) * 1.15 : p.z - p.fx * sd * 1.2, d = hyp(gx - b.x, gz - b.z), D = hyp(w.x - b.x, w.z - b.z);
    if (!first && D > 46 && p && this.unseen(b.x, b.z)) { if (this.unseen(p.x, p.z)) this.put(gx, gz, Math.atan2(p.fx, p.fz)); else { const o = { x: w.x - Math.sin(J.cam.yaw) * 9, z: w.z - Math.cos(J.cam.yaw) * 9 }; w.push(o, 0); if (J.land.at(o.x, o.z) > .6 && Math.abs(J.land.at(o.x, o.z) - w.y) < 5) this.put(o.x, o.z, J.cam.yaw); } }
    // go there, or wait
    if (this.go2 ? d > .5 : d > 2.2) { this.go2 = true; this.still = 0; this.lie = 0; if ((this.fold || 0) < .1) { b.to(dt, gx, gz, flood ? 5.6 : clamp(Math.max(1.15, w.v * 1.02) + Math.max(0, d - 3) * .5, .9, 6.2), 3.4); if (D > 5 && b.v < 3 && this.t % 11 < 2.2) this.look = true; else this.look = false; } else b.stop(dt); if (w.v > 1 && D > 5 && D < 14) this.say('ahead', 80); }
    else { this.go2 = false; b.stop(dt); this.still += dt; this.look = this.still < 5 || this.t % 14 > 9; b.rest = this.look ? 'look' : 'eat'; if (this.still > .5 && this.still < 9 && D > 3) b.face(dt, w.x, w.z, 1.7); this.lie = (wet && tide.k > .3 && this.still > 2.4) || (sit && this.still > 1.5) || this.still > 60 ? 1 : 0; if (this.lie) { b.rest = 'idle'; this.look = false; }
      if (wet && tide.k > .3) this.say('tide', 26); else if (this.still > 24 && D < 20 && w.v < .2) this.say(sit && J.trip.day > 1.3 ? 'night' : b.rest === 'eat' && D < 6 ? 'eats' : 'waiting', 90); if (this.still > 14 && this.still - dt <= 14 && D < 30) this.bleat(); }
    // round the stones, nose first
    if (b.v > .05) for (const f of [.5, -.2]) { const o = { x: b.x + Math.sin(b.yaw) * f, z: b.z + Math.cos(b.yaw) * f }, x = o.x, z = o.z; if (w.push(o, 0)) { b.x += o.x - x; b.z += o.z - z; } }
  }
}
