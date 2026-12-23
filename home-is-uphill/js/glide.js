// The skis you carry. Not a marked run: the whole white side of the mountain, any way you like.
// The weight, the edges, the flips and the falls are the same as on the last run home (ski-ride.js), only the way is free.
import { kept } from './bond.js';
import * as T from '../vendor/three.module.js';
import { U } from './air.js';
import { Ride } from './ski-ride.js';
import { SkiView as Look, SkiCam } from './ski-view.js';
import { Marks, Spray } from './ski-snow.js';
import { snowAt } from './frost.js';
import W from './words-ski.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), hyp = Math.hypot, G = 9.81, $ = id => document.getElementById(id), pick = a => a[Math.floor(Math.random() * a.length)];

// ---- "the run" is only the way he is going right now: a straight line through him, drawn again all the time.
const MID = 100;
class Open {
  constructor(at) { this.at = at; this.length = 1e5; this.stop = 1e6; this.lanterns = []; this.rails = []; this.trees = []; this.barn = { u: 9 }; for (const k of ['X', 'Y', 'Z', 'FX', 'FZ', 'W']) this[k] = k; this.J = ['J', 'J']; this.x = this.z = 0; this.fx = 0; this.fz = 1; }
  aim(x, z, yaw) { this.x = x; this.z = z; this.fx = Math.sin(yaw); this.fz = Math.cos(yaw); }
  get(A, s) { const d = s - MID; return A === 'FX' ? this.fx : A === 'FZ' ? this.fz : A === 'X' ? this.x + this.fx * d : A === 'Z' ? this.z + this.fz * d : A === 'Y' ? this.at(this.x + this.fx * d, this.z + this.fz * d) : A === 'W' ? 1e4 : 0; }
  spot(s, u, o = {}) { const d = s - MID; o.fx = this.fx; o.fz = this.fz; o.x = this.x + this.fx * d - this.fz * u; o.z = this.z + this.fz * d + this.fx * u; return o; }
  find(x, z, o) { const a = x - this.x, b = z - this.z; o.s = MID + a * this.fx + b * this.fz; o.u = b * this.fx - a * this.fz; o.d = Math.abs(o.u); return o; }
  high(s, u, x, z) { return this.at(x, z); }
  y(x, z) { return this.at(x, z); }
}
class Free extends Ride {
  constructor(land, w) { super(land, new Open((x, z) => w.ground(x, z))); this.w = w; this.n = V(); this.rest = true; }
  place(x, z, yaw) { this.line.aim(x, z, yaw); this.reset(MID); this.x = x; this.z = z; this.yaw = yaw; this.y = this.h(x, z); this.vx = this.vy = this.vz = this.v = 0; this.X = x; this.Y = this.y; this.Z = z; this.px = x; this.py = this.y; this.pz = z; this.rest = true; this.wall = 0; this.off = 0; this.bare = 0; this.safe = [x, z, yaw]; }
  // Ground a ski can stand on: inside the open country, and not a cliff.
  ok(x, z) { return this.w.free(x, z) && this.land.normal(x, z, this.n, 2).y > .62; }
  tick(dt, I) { const v = hyp(this.vx, this.vz); this.line.aim(this.x, this.z, v > 2 ? Math.atan2(this.vx, this.vz) : this.yaw); super.tick(dt, I); if (!this.air && !this.tumble && (this.st = (this.st || 0) + dt) > .5) { this.st = 0; if (this.ok(this.x, this.z)) { this.safe = [this.x, this.z, this.yaw]; this.lost = 0; } } if (!this.ok(this.x, this.z)) this.lost = (this.lost || 0) + dt; else this.lost = 0; }
  glide(dt, I, steer) {
    const held = this.tumble > 0, sp = hyp(this.vx, this.vz); let turn = -this.edge * lerp(1.9, Math.min(1.62, .62 + sp * .075, 1.05 + 9 / Math.max(sp, 6)), sm(1, 6, sp));
    // Hands off, and the skis look for the way down by themselves.
    const x = this.x, z = this.z, sx = this.grade(x, z, 1, 0), sz = this.grade(x, z, 0, 1), steep = hyp(sx, sz), free = 1 - Math.min(1, Math.abs(steer) * 1.6 + Math.abs(this.edge) * .5); if (sp > 2.5) turn += (wrap(Math.atan2(-sx, -sz) - this.yaw) * sm(.08, .35, steep) * .55 + wrap(Math.atan2(this.vx, this.vz) - this.yaw) * .8) * free;
    // A cliff, or the end of the open country, further on: he turns away in time.
    { const dx = sp > .5 ? this.vx / sp : Math.sin(this.yaw), dz = sp > .5 ? this.vz / sp : Math.cos(this.yaw), far = 2.5 + sp * .95; let near = 0; for (const k of [1, .66, .33]) if (!this.ok(x + dx * far * k, z + dz * far * k)) near = 1.15 - k * .85; this.wall += (near - this.wall) * (1 - Math.exp(-dt * 12)); if (near) { const a0 = Math.atan2(dx, dz); if (!this.side || this.sideT <= 0) { this.side = 1; for (const a of [.4, -.4, .8, -.8, 1.3, -1.3, 1.9, -1.9]) if (this.ok(x + Math.sin(a0 + a) * far, z + Math.cos(a0 + a) * far)) { this.side = Math.sign(a); break; } this.sideT = .8; } turn += this.side * near * 2.2; } this.sideT = Math.max(0, (this.sideT || 0) - dt); if (!near && this.sideT <= 0) this.side = 0; }
    if (held) turn = 0; this.yaw = wrap(this.yaw + turn * dt); const fx = Math.sin(this.yaw), fz = Math.cos(this.yaw), rx = -fz, rz = fx, gf = this.grade(x, z, fx, fz), gr = this.grade(x, z, rx, rz), gx = gf * fx + gr * rx, gz = gf * fz + gr * rz, gg = 1 + gx * gx + gz * gz; this.gx = gx; this.gz = gz; let vf = this.vx * fx + this.vz * fz, vr = this.vx * rx + this.vz * rz; this.slope = -gf; const v = hyp(vf, vr);
    // He stands still until he pushes off.
    const push = I.push && !held && !this.up && this.brake < .3; if (push) this.rest = false; else if (v < .7 && (this.brake > .4 || steep < .09 || gf > .02)) this.rest = true;
    const skid = clamp(this.brake + (held ? .8 : 0) + this.wall * .7, 0, 1.4), grip = lerp(11 + Math.abs(this.edge) * 5, 3.2, Math.min(1, skid)), k = lerp(.0026, .0017, this.tuck) + Math.max(0, v - 15) * .00092; let a = this.rest ? 0 : -G * gf / gg; a -= (v > .05 ? .14 : 0) * (this.wax || 1) + k * (this.wax || 1) * v * v + skid * (2.2 + v * .42) + (held ? 2.5 + v * .8 : 0) + (this.wobble > 0 ? 1.1 : 0) + this.bare * (3 + v * .7);
    // Pushing with the poles: quick on the flat, slow uphill, never backwards.
    if (push && this.wall < .5) { const want = gf > .01 ? Math.max(1.1, 4.8 - gf * 7.5) : 5.2 + Math.min(4, -gf * 20); if (vf < want && gf < .82) { a = Math.max(a, (want - vf) * 1.9); if (this.pole <= 0) { this.pole = 1; this.say('push'); } } }
    vf = Math.max(0, vf + a * dt); vr += (this.rest ? 0 : -G * gr / gg * dt * lerp(.3, 1, Math.min(1, skid))); vr *= Math.exp(-(this.rest ? 9 : grip) * dt); if (this.rest) vf *= Math.exp(-dt * 7); this.slip = vr; this.vx = fx * vf + rx * vr; this.vz = fz * vf + rz * vr;
    const y0 = this.y, vy0 = this.vy, nx = x + this.vx * dt, nz = z + this.vz * dt, g = this.h(nx, nz), rise = g - y0; if ((rise > .5 && rise > 4 * v * dt) || (!this.ok(nx, nz) && this.ok(x, z))) { this.bump(nx, nz); return; } this.x = nx; this.z = nz;
    const vs = this.vx * gx + this.vz * gz, yb = y0 + vy0 * dt - .5 * G * dt * dt, apart = vy0 - G * dt - vs; this.load += (clamp((vs - vy0) / dt, -G, 40) - this.load) * (1 - Math.exp(-dt * 26)); const pop = I.pop ? 1 : 0, drop = g < y0 - .22 && g < y0 + vs * dt - .2;
    if ((pop && !held && !this.up) || drop || (yb > g + .004 && apart > (held ? 3 : .75))) { const up = pop ? 2.5 + 2.1 * I.pop : 0; this.y = Math.max(y0, y0 + vy0 * dt); this.vy = Math.max(vy0, vs) + up; this.rest = false; this.leave(up); return; } this.y = g; this.vy = vs;
    if (Math.abs(this.edge) > .86 && v > 13) { this.hand += dt; if (this.hand > .95 && this.hand - dt <= .95) { this.warm(.08); this.say('trick', 'handDown', this.edge); } } else this.hand = 0;
  }
  bump(x, z) { const v = hyp(this.vx, this.vz); if (!this.air && v < 3) { this.vx = this.vz = 0; return; } this.vx *= -.18; this.vz *= -.18; const g = this.h(this.x, this.z); if (this.y < g) this.y = g; this.say('hit', v); if (v > 9) this.fall(.6); else this.wobble = .7; }
  // Trees, rocks, houses and posts: the same ones that stop you on foot.
  things() { const w = this.w, g = this.h(this.x, this.z), p = { x: this.x, z: this.z }; if (this.y - g > 7) return; const h0 = w.hop; w.hop = Math.max(0, this.y - g); const hit = w.push(p); w.hop = h0; if (!hit) return; const dx = p.x - this.x, dz = p.z - this.z, l = hyp(dx, dz) || 1, nx = dx / l, nz = dz / l, into = -(this.vx * nx + this.vz * nz), v = hyp(this.vx, this.vz); this.x = p.x + nx * .02; this.z = p.z + nz * .02; if (into <= 0) return; this.vx += nx * into * 1.3; this.vz += nz * into * 1.3; if (this.t - (this.nearT || -9) < .8) return; this.nearT = this.t; this.say('tree', { x: this.x - nx * .7, z: this.z - nz * .7, y: g }, into); if (into > 6) this.fall(.7); else if (v > 5 && !this.tumble) this.wobble = Math.max(this.wobble, .8); }
  lamps() { }
}

export class Glide {
  constructor(J) { this.J = J; this.g = J.g; this.on = false; this.I = { steer: 0, hop: 0, pop: 0, tuck: 0, brake: 0, flip: 0, spin: 0, grab: 0, push: 0 }; this.px = this.py = 0; this.run = null; this.listen = []; }
  get has() { return this.J.trip.gear.includes('skis'); }
  // Is there enough snow under him to put them on?
  can() { const w = this.J.w; return this.has && !w.hop && w.y > U.uSnow.value - 130 && snowAt(w.x, w.z, w.y) > .3; }
  build() {
    if (this.ride) return; const g = this.g, J = this.J, r = this.ride = new Free(J.land, J.w), n = [500, 1000, 1500, 2000][g.level]; this.look = new Look(g.scene, g.hero, r); const L = this.look; for (const m of [L.posts, L.glass, L.halo]) if (m) m.removeFromParent(); this.marks = new Marks(g.scene, g.level ? 1800 : 900); this.spray = new Spray(g.scene, n); this.cam = new SkiCam(r); r.lane = 0;
    this.word = (text, big) => { let e = $('glword'); if (!e) { e = document.createElement('div'); e.id = 'glword'; e.className = 'skiword'; e.setAttribute('aria-hidden', 'true'); $('walk').append(e); } e.className = 'skiword'; if (!text) return; e.textContent = text; void e.offsetWidth; e.className = 'skiword on' + (big ? ' big' : ''); };
  }
  toggle() { if (this.on) this.off(); else this.start(); }
  start() {
    const J = this.J, g = this.g, w = J.w; if (this.on || J.cave || J.danger || J.sat || J.chat || g.mode() !== 'walk') return false; if (!this.can()) { g.tell(this.has ? 'There is not enough snow here for skis.' : '', { s: 4 }); return false; } if (J.bow) J.bowOut(false); this.build(); w.auto = null; const r = this.ride; r.wax = kept(J.trip, 'kaja', 'wax') ? .84 : 1; r.easy = g.calm || g.touch ? 1 : 0; r.place(w.x, w.z, w.yaw); r.events.length = 0; for (const k in this.I) this.I[k] = 0; this.on = true; this.t = 0; this.burst = 0; this.word(''); this.look.g.visible = this.marks.m.visible = this.spray.m.visible = true; this.look.cam = g.eye ? g.eye.p : null; this.look.reset(); this.cam.snap(); this.free = 0; this.yaw0 = J.cam.yaw = r.yaw + Math.PI; if (this.lastEye) this.cam.from(this.lastEye, .9); document.body.classList.add('gliding'); g.snd.fx('snap'); g.snd.fx('clank'); J.near = J.near2 = undefined; J.hud(true);
    if (!g.save.told.includes('skis')) { g.save.told.push('skis'); g.tell(g.touch ? 'Push the stick up to push off, sideways to turn, and down to brake.' : g.gp ? 'Push the stick up to push off, sideways to turn, and down to brake.' : 'W to push off, A and D to turn, S to brake. Space jumps. In the air the same keys make you spin and flip.', { s: 9 }); this.more = g.touch ? 6 : 0; } return true;
  }
  // Off again. He carries on walking from where he stands.
  off(quiet) {
    if (!this.on) return; const J = this.J, r = this.ride, w = J.w, g = this.g; this.on = false; document.body.classList.remove('gliding'); w.place(r.x, r.z, r.yaw); const v = Math.min(3, r.v); w.v = v; this.look.g.visible = false; this.word(''); const yaw = this.cam.yaw + Math.PI; J.cam.snap(w); J.cam.yaw = yaw; g.cam.up.set(0, 1, 0); this.snowy = 9; if (!quiet) { g.snd.fx('snap'); g.snd.fx('clank'); } if (g.snd.scene === 'ski') g.snd.scene = 'climb'; if (g.snd.air) g.snd.air(.3, 0, 0, 0); J.near = J.near2 = undefined; for (const f of this.listen) f('off'); J.hud(true); J.keep();
  }
  // The tracks stay on the snow for a while after he has walked on.
  after(dt, eye) { this.lastEye = eye; if (this.ride && this.marks.m.visible) { this.marks.frame && this.marks.frame(); const p = this.ride; if (hyp(p.x - this.J.w.x, p.z - this.J.w.z) > 260) this.marks.m.visible = this.spray.m.visible = false; else this.spray.update(dt, this.g.H * .9); } }
  pop() { if (this.on) { this.I.pop = .75; } }
  read(dt, inp) {
    const I = this.I, r = this.ride, x = clamp(inp.x || 0, -1, 1), y = clamp(inp.y || 0, -1, 1), g = this.g.gp;
    if (r.air) { const fx = Math.abs(x) > .62 ? Math.sign(x) : 0, fy = Math.abs(y) > .62 ? Math.sign(y) : 0; if (fy && fy !== this.py) I.flip = fy; if (fx && fx !== this.px) I.spin = fx; I.steer = 0; I.tuck = I.brake = I.push = 0; I.grab = inp.run || (g && (g.down.x || g.down.rb)) ? 1 : 0; }
    else { I.steer = Math.abs(x) > .12 ? Math.sign(x) * Math.pow(Math.abs(x), 1.2) : 0; I.push = y > .35 ? 1 : 0; I.tuck = y > .5 && r.v > 7 ? 1 : 0; I.brake = y < -.35 ? 1 : 0; I.grab = 0; } this.px = Math.abs(x) > .4 ? Math.sign(x) : 0; this.py = Math.abs(y) > .4 ? Math.sign(y) : 0;
  }
  update(dt, inp, eye) {
    const J = this.J, g = this.g, r = this.ride, w = J.w, L = this.look, talk = J.talking; this.t += dt; this.lastEye = eye; this.read(dt, inp); r.bare = 1 - sm(.08, .4, snowAt(r.x, r.z, r.y)); const x0 = r.x, z0 = r.z, slow = r.air && r.T > 1.7 ? lerp(1, .78, sm(.15, .7, r.flown) * sm(.15, .6, r.left)) : 1; this.ts = (this.ts || 1) + (slow - (this.ts || 1)) * (1 - Math.exp(-dt * 6)); const d = dt * this.ts; r.step(d, this.I); this.happen(); L.cam = eye.p; L.pose(d); this.powder(d); this.spray.update(d, g.H * .9); this.marks.frame && this.marks.frame();
    // the walker goes along, so that people, fires, weather and the map know where he is
    const gone = hyp(r.x - x0, r.z - z0); w.x = r.X; w.z = r.Z; w.y = r.Y; w.yaw = r.yaw; w.v = Math.min(r.v, 5); w.walked += gone; w.hop = 0; w.rest = r.v < .4; g.addDay(dt * .0009 + gone * .00011); w.st = Math.min(w.max, w.st + dt * 7); U.uMe.value.set(w.x, w.y + 1.05, w.z, 1); J.slung.update(J.trip.gear.filter(k => k !== 'skis'), null, true, J.trip.bag.arrow); J.trial.after(dt, w, gone * .3);
    // the camera: behind him, and a finger or the mouse can look round for a moment
    this.cam.update(dt, eye, g.W, g.H, g.calm); { const q = wrap(J.cam.yaw - this.yaw0); this.yaw0 = J.cam.yaw; this.free = clamp(this.free + q, -2.8, 2.8); if (J.cam.free > 0) J.cam.free -= dt; else this.free *= Math.exp(-dt * (r.v > 3 ? 2.2 : .25)); if (Math.abs(this.free) > .01) { const a = eye.p.x - r.X, b = eye.p.z - r.Z, c = Math.cos(this.free), s = Math.sin(this.free), a2 = eye.t.x - r.X, b2 = eye.t.z - r.Z; eye.p.x = r.X + a * c + b * s; eye.p.z = r.Z - a * s + b * c; eye.t.x = r.X + a2 * c + b2 * s; eye.t.z = r.Z - a2 * s + b2 * c; const h = w.ground(eye.p.x, eye.p.z) + .8; if (eye.p.y < h) eye.p.y = h; } } { const up = g.cam.up, a = g.calm ? 0 : this.cam.roll; up.set(0, 1, 0); if (Math.abs(a) > .0005) up.applyAxisAngle(V().subVectors(eye.t, eye.p).normalize(), a); }
    { const ground = r.air ? 0 : 1, sp = r.v / 23; if (g.snd.air) g.snd.air(.45, 0, sp, ground * clamp(.05 * sm(.5, 3, r.v) + Math.abs(r.edge) * r.v / 17 + r.brake * .6 * sm(.5, 4, r.v), 0, 1)); this.fast = clamp((this.fast || 0) + dt * (r.v > 7.5 ? 1 : -.5), 0, 6); if (this.fast > 2.2 && g.snd.scene === 'climb') g.snd.scene = 'ski'; else if (this.fast < .1 && g.snd.scene === 'ski') g.snd.scene = 'climb'; }
    if (this.more && r.v > 6 && (this.more -= dt) <= 0) { this.more = 0; g.tell('Tap Jump to jump. In the air, flick the stick to spin or flip.', { s: 6 }); }
    if (r.wall > .5 && this.t - (this.edgeT || -99) > 14) { this.edgeT = this.t; if (!talk) g.tell(pick(EDGE), { story: true, s: 4 }); }
    // Off the snow, over a cliff, or somewhere a ski has no business.
    this.dry = r.bare > .7 && !r.air ? (this.dry || 0) + dt : 0; if (this.dry > .5 && r.v < 1.6) { this.off(); g.tell('No snow here. The skis go back on my shoulder.', { story: true, s: 5 }); return; } if (r.lost > 2.6) { this.back(); return; }
    for (const f of this.listen) f('at', r); if (r.v < 2.2 && !r.air && !r.tumble) J.find(); else if (J.near || J.near2) { J.near = J.near2 = undefined; $('act').classList.remove('on'); $('act2').classList.remove('on'); }
  }
  // He ended up where nobody can stand. Back to the last good snow.
  async back() { if (this.busy) return; this.busy = true; const g = this.g, r = this.ride; await g.veil(true); const [x, z, yaw] = r.safe; r.place(x, z, yaw); r.lost = 0; r.events.length = 0; this.look.reset(); this.cam.snap(); this.J.trial.care.hurt(8, 'fall', 12); await g.wait(.2); g.veil(false); this.busy = false; g.tell(pick(W.oops), { story: true, s: 4 }); }
  happen() {
    const r = this.ride, g = this.g, S = g.snd; for (const [k, a, b] of r.events.splice(0)) {
      if (k === 'push') { S.fx('step'); } if (k === 'air') { if (a > .8 || b) S.fx('hop'); if (a > 1.1) this.puff(9, 2.2, .9); if (a > 1.9) S.sting('win'); } if (k === 'turn') S.fx('zip');
      if (k === 'land') { const h = clamp(a.hard / 12, .15, 1.2); if (a.air > .3) { S.fx('land', Math.min(1, h)); this.cam.land(a.hard * Math.min(1, a.air)); this.puff(Math.round(8 + h * 26), 2.2 + h * 3, 1 + h * 2.6); if (g.buzz) g.buzz(18); } for (const f of this.listen) f('land', a); }
      if (k === 'trick') { this.word(W.tricks[a], a !== 'handDown'); S.fx('light', 4); if (Math.random() < .5 && this.t > (this.cheerT || 0)) { this.cheerT = this.t + 12; setTimeout(() => this.on && g.tell(pick(W.cheers), { story: true, s: 2.6 }), 900); } }
      if (k === 'tree') { S.fx('thud'); for (let i = 0; i < 40; i++) this.spray.add(a.x + (Math.random() - .5) * 2, a.y + 1 + Math.random() * 5, a.z + (Math.random() - .5) * 2, 0, -.4, 0, .5 + Math.random() * .6, 1.4 + Math.random() * 1.2, 1.1, 4, .6); if (b > 7) this.J.trial.care.hurt(4 + b * .5, 'fall', 12); }
      if (k === 'hit') { S.fx('thud'); if (a > 9) this.J.trial.care.hurt(5, 'fall', 12); } if (k === 'wobble') S.fx('huff'); if (k === 'tumble') { S.fx('tumble'); S.fx('land', 1); if (g.buzz) g.buzz(60); this.puff(46, 4.6, 3.2); this.word(''); setTimeout(() => this.on && g.tell(pick(W.oops), { story: true, s: 2.8 }), 1700); } if (k === 'up') S.fx('huff'); }
  }
  puff(n, out, up) { const r = this.ride; this.spray.burst(r.X, r.Y, r.Z, Math.round(n * (this.g.level ? 1 : .5)), out, up, .42, 1.5, r.vx * .4, r.vz * .4); }
  powder(dt) {
    const r = this.ride, L = this.look, S = this.spray, lvl = this.g.level, on = !r.air && r.v > .3 && r.bare < .6, wide = .058 + clamp(Math.abs(r.slip) * .05, 0, .16) + r.brake * .12; this.marks.add(r.tumble ? [L.pos, L.pos] : L.feet, L.right, L.up, on, r.tumble ? .5 : wide); if (!on) return;
    const e = Math.abs(r.edge), v = r.v, hard = clamp((e - .15) * 1.25, 0, 1) * clamp((v - 4) / 11, 0, 1.3) + clamp(Math.abs(r.slip) * .22, 0, .8) + r.brake * clamp(v / 8, 0, 1.6) + (r.tumble ? 1.4 : 0), base = clamp((v - 5) / 14, 0, 1) * .5, side = r.brake > .3 && e < .3 ? 0 : -Math.sign(r.edge || 1), load = clamp(1 + r.load / 14, .1, 2.2); this.burst += dt * (hard * 260 * load + base * 40) * [.35, .65, 1, 1.3][lvl]; let n = Math.min(26, this.burst | 0); this.burst = Math.min(this.burst - n, 3); const R = L.right, F = L.f, Up = L.up;
    while (n-- > 0) { const i = Math.random() < .68 ? (side > 0 ? 1 : 0) : (side > 0 ? 0 : 1), f = L.feet[i], z = -.55 + Math.random() * .9, q = side || (Math.random() < .5 ? -1 : 1), out = hard * (1.6 + Math.random() * 4.6), up = (.35 + Math.random() * 2.3) * (.35 + hard), tiny = Math.random() < .42; S.add(f.x + F.x * z + R.x * q * .06, f.y + .03, f.z + F.z * z + R.z * q * .06, r.vx * .5 + R.x * q * out + Up.x * up, r.vy * .5 + up + R.y * q * out, r.vz * .5 + R.z * q * out + Up.z * up, tiny ? -(.016 + Math.random() * .035) : .22 + Math.random() * (.3 + .6 * hard), tiny ? .7 + Math.random() * .6 : .8 + Math.random() * 1.1, tiny ? 1 : 2.1, tiny ? 9 : 2.6, tiny ? .15 : 1); } if (r.pole > .55 && r.pole < .6) S.burst(r.X, r.Y, r.Z, 3, .6, .5, .2, .6);
  }
}
const EDGE = ['Nothing but air that way. I lean the other way.', 'That is an edge. I like edges from below.', 'Not over there. The mountain stops.'];
