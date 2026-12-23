// The way down. Gravity does the work; you lean. Every lantern you pass stays lit behind you.
// ski-line.js: the run and its snow. ski-ride.js: the skier as numbers. ski-view.js: what you see of him, and the camera. ski-snow.js: snow, tracks, spray.
// ski-folk.js: who you pass. ski-end.js: the harbour. This file puts them together.
import * as T from '../vendor/three.module.js';
import { U } from './air.js';
import { Ride, AT } from './ski-ride.js';
import { SkiView as Look, SkiCam } from './ski-view.js';
import { SkiSnow, Marks, Spray } from './ski-snow.js';
import { SkiThings } from './ski-things.js';
import { SkiFolk } from './ski-folk.js';
import { SkiEnd } from './ski-end.js';
import W from './words-ski.js';
export { Ride };
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, $ = id => document.getElementById(id), pick = a => a[Math.floor(Math.random() * a.length)];
export const dayAt = s => 1 + .56 * Math.pow(clamp(s / 1945, 0, 1), 1.25);
export class SkiView {
  constructor(scene, hero, ride) { this.scene = scene; this.hero = hero; this.ride = ride; ride.view = this; this.on = false; this.I = { steer: 0, hop: 0, pop: 0, tuck: 0, brake: 0, flip: 0, spin: 0, grab: 0 }; this.new = new Set(); this.was = new Map(); addEventListener('keydown', e => { if (this.on && !e.repeat && !e.ctrlKey && !e.metaKey && !e.altKey) { this.new.add(e.key.length === 1 ? e.key.toLowerCase() : e.key); this.keyed = 1; } }); }
  // Everything that is only needed for the run is made the first time it is needed.
  build() {
    if (this.snow) return; const x = this.x; this.wood = this.ride.line.wood(x.world.trees); this.snow = new SkiSnow(this.scene, x.world, this.ride.line); this.look = new Look(this.scene, this.hero, this.ride); this.marks = new Marks(this.scene, x.level ? 2600 : 1200); this.spray = new Spray(this.scene, [500, 1100, 1600, 2200][x.level]); this.cam = new SkiCam(this.ride); this.things = new SkiThings(this); { const P = x.post, f = P.render; P.render = (s, c, o) => { if (this.on && o.speed) o.speed *= .45; return f.call(P, s, c, o); }; } this.folk = new SkiFolk(this); this.end = new SkiEnd(this);
    // where each of these trees is in the forest's own lists
    const by = new Map(); for (const e of this.wood) by.set(e.t.x.toFixed(2) + ',' + e.t.z.toFixed(2), e); this.slots = []; for (const m of x.world.woods) { const a = m.geometry.attributes.at; for (let i = 0; i < a.count; i++) { const e = by.get(a.getX(i).toFixed(2) + ',' + a.getZ(i).toFixed(2)); if (e) this.slots.push([a, i, e, e.t.y, e.t.s]); } } for (const e of this.wood) { e.y0 = e.t.y; e.s0 = e.t.s; }
  }
  trees(on) { if (this.cut === on) return; this.cut = on; const g = this.x.world.grid, done = new Set(); for (const e of this.wood) { e.t.y = on && !e.gone ? e.y : e.y0; if (!e.gone) continue; const k = Math.floor(e.t.x / 32) + ',' + Math.floor(e.t.z / 32), l = g.get(k); if (on) { const i = l ? l.indexOf(e.t) : -1; if (i >= 0) l.splice(i, 1); } else if (l) l.push(e.t); else g.set(k, [e.t]); } for (const [a, i, e, y, s] of this.slots) { a.setY(i, on && !e.gone ? e.y : y); a.setW(i, on && e.gone ? 0 : s); done.add(a); } for (const a of done) a.needsUpdate = true; const w = this.x.world; if (w.lastN) w.lastN.set(1e9, 0, 0); if (w.shade) w.shade.at.set(1e9, 0, 0); }
  // Snow, lanterns and trees stay after the run for the evening in the harbour; hide() puts the mountain back.
  stage(on) { if (!this.snow) return; this.snow.show(on); this.trees(on); this.things.show(on); this.look.g.visible = on; this.marks.m.visible = on; this.spray.m.visible = on; if (!on) { this.folk.show(false); this.lampsBack(); } }
  lampsOn() { const v = this.x.village; if (!this.lamps0) this.lamps0 = v.lamps; v.lamps = [...this.lamps0]; this.ride.lanterns.forEach((l, i) => { if (l.on) v.lamps.push(this.look.at[i]); }); }
  restage() { this.stage(true); this.lampsOn(); this.folk.crowd.show(true); this.x.winter(true); this.x.U.uSnow.value = -60; this.hero.root.visible = true; }
  lampsBack() { const v = this.x.village; if (this.lamps0) { v.lamps = this.lamps0; this.lamps0 = null; } }
  show(on) { if (!on) this.hide(); }
  hide() { if (!this.on) return; this.on = false; document.body.classList.remove('skiing', 'skifilm'); this.stage(false); const x = this.x; x.cam.up.set(0, 1, 0); this.word(''); if (this.end) this.end.off(); }
  // ---- begin. from: one of the places in line.starts
  async start(x, from = 'top') {
    this.x = x; const me = x.token(); await x.veil(true, true); if (me !== x.run) return; x.clear(); this.build(); const line = this.ride.line, st = line.starts.find(q => q.id === from) || line.starts[0], r = this.ride; this.from = st.id; r.easy = x.calm || x.touch ? 1 : 0; r.reset(st.s); x.winter(true); x.day = dayAt(st.s); this.on = true; this.stage(true); this.marks.clear(); this.spray.clear(); this.look.reset(); this.look.paint(true); this.hero.root.visible = true; this.lampsOn();
    x.mode = 'ski'; x.ski = this.S = { over: false }; x.snd.scene = 'ski'; x.flakes(.8); Object.assign(this, { ts: 1, t: 0, phase: 'ride', said: 0, heat: 0, cheerT: 6, lightT: -9, lightN: 0, tipT: 0, tip: '', shots: [], lipSeen: false, wantTip: 0, leaned: 0, burst: 0, drop: 0, stillT: 0 }); const I = this.I; for (const k in I) I[k] = 0; this.new.clear(); this.was.clear(); this.folk.start(st.s); this.things.start(st.s); this.end.ready(); document.body.classList.add('skiing');
    this.cam.snap(); r.step(.02, I); r.events.length = 0; if (st.id === 'top') { this.phase = 'set'; r.vx = r.vz = r.vy = 0; } this.look.cam = x.eye.p; this.look.pose(.016); this.cam.update(.016, x.eye, x.W, x.H, x.calm); if (this.phase === 'set') this.setCam(0); x.show('skihud'); this.count(); await x.wait(.35); if (me !== x.run) return; x.veil(false);
  }
  // The moment before: he stands at the edge, the camera goes round him, and then he leans.
  setCam(t) { const r = this.ride, k = sm(0, 1, t / 3.6), e = this.x.eye, a = r.yaw + lerp(2.35, .4, k), d = lerp(3.1, 5, k), tall = this.x.W / this.x.H < .8 ? 1.35 : 1; e.p.set(r.x + Math.sin(a) * d * tall * lerp(-.85, -1, k), r.y + lerp(1.05, 1.95, k), r.z + Math.cos(a) * d * tall * lerp(-.85, -1, k)); if (k < .5) { const g = this.ride.h(e.p.x, e.p.z) + .5; if (e.p.y < g) e.p.y = g; } e.t.set(r.x + Math.sin(r.yaw) * k * 3, r.y + lerp(1.25, 1, k), r.z + Math.cos(r.yaw) * k * 3); e.fov = lerp(38, 50, k) * (this.x.W / this.x.H < .8 ? 1.25 : 1); }
  count() { const r = this.ride; $('lit').textContent = W.lit(r.count, r.total); }
  word(text, big) { let e = $('skiword'); if (!e) { e = document.createElement('div'); e.id = 'skiword'; e.setAttribute('aria-hidden', 'true'); $('skihud').append(e); } if (!text) { e.className = ''; return; } e.textContent = text; e.className = ''; void e.offsetWidth; e.className = big ? 'on big' : 'on'; }
  tell(text, o) { this.x.tell(text, o); }
  // ---- what the player wants
  read(dt) {
    const x = this.x, I = this.I, held = x.held, N = this.new, air = this.ride.air, down = (...k) => k.some(q => held.has(q)), hit = (...k) => k.some(q => N.has(q)); let s = 0, hop = down(' '), tuck = 0, brake = 0, grab = 0; const L = down('a', 'ArrowLeft'), R = down('d', 'ArrowRight'); if (L !== R) s = L ? -1 : 1; if (this.keyed) this.how = 'keys';
    if (!air) { tuck = down('w', 'ArrowUp', 'Shift') ? 1 : 0; brake = down('s', 'ArrowDown') ? 1 : 0; } else { if (hit('w', 'ArrowUp')) I.flip = 1; if (hit('s', 'ArrowDown')) I.flip = -1; if (hit('a', 'ArrowLeft')) I.spin = -1; if (hit('d', 'ArrowRight')) I.spin = 1; grab = down(' ', 'e', 'Shift') ? 1 : 0; } N.clear(); this.keyed = 0;
    // Fingers: a side of the screen leans, a quick move does something. In the air every quick move is a turn.
    let n = 0; for (const [id, p] of x.P) { if (p.stick) continue; n++; let q = this.was.get(id); if (!q) { q = { x: p.x, y: p.y, t: 0, air: air }; this.was.set(id, q); } q.t += dt; q.n = 1; if (p.type === 'touch' || x.touch) this.how = 'touch'; if (q.air !== air) { q.air = air; q.x = p.x; q.y = p.y; q.t = 0; } const dx = p.x - q.x, dy = p.y - q.y, far = Math.max(Math.abs(dx), Math.abs(dy)); if (q.t > .45 && far < 30) { q.x += (p.x - q.x) * Math.min(1, dt * 6); q.y += (p.y - q.y) * Math.min(1, dt * 6); }
      if (far > 38 && x.touch) { if (air) { if (Math.abs(dy) > Math.abs(dx)) I.flip = dy < 0 ? 1 : -1; else I.spin = dx > 0 ? 1 : -1; q.x = p.x; q.y = p.y; } else if (dy < -38 && Math.abs(dy) > Math.abs(dx) * .9) { I.pop = 1; q.x = p.x; q.y = p.y; } } if (!air && q.t > (x.touch ? .07 : 0)) { const c = (p.x / x.W - .5) * 2; s = clamp(Math.sign(c) * (.3 + Math.abs(c) * 1.15), -1, 1); } } for (const [id, q] of this.was) { if (!q.n) this.was.delete(id); else q.n = 0; } if (n > 1) { if (air) grab = 1; else { brake = 1; s = 0; } }
    const g = x.gp; if (g) { const [a, b] = g.sticks[0], q = this.pad || (this.pad = { x: 0, y: 0 }); if (Math.abs(a) > .08 || Math.abs(b) > .5 || g.down.a) this.how = 'pad'; if (!air) { if (Math.abs(a) > .08) s = Math.sign(a) * Math.pow(Math.abs(a), 1.25); if (g.down.a) hop = true; tuck = Math.max(tuck, g.rt || 0); brake = Math.max(brake, g.lt || 0); } else { const fx = Math.abs(a) > .62 ? Math.sign(a) : 0, fy = Math.abs(b) > .62 ? Math.sign(b) : 0; if (fy && fy !== q.y) I.flip = -fy; if (fx && fx !== q.x) I.spin = fx; if (g.down.x || g.down.rb || g.down.a && this.ride.flown > .25) grab = 1; } q.x = Math.abs(a) > .4 ? Math.sign(a) : 0; q.y = Math.abs(b) > .4 ? Math.sign(b) : 0; }
    if (!this.how) this.how = x.touch ? 'touch' : 'keys'; I.steer = s; I.hop = hop ? 1 : 0; I.tuck = tuck; I.brake = brake; I.grab = grab; if (Math.abs(s) > .3) this.leaned += dt; this.any = s || hop || tuck || brake || I.flip || I.spin || I.pop;
  }
  // ---- one picture
  update(dt) {
    const x = this.x, r = this.ride, e = x.eye; if (!this.on) return; this.t += dt; if (this.phase === 'end') { this.after(dt); return; } this.read(dt); if (this.phase === 'set') { this.look.pose(dt, { look: this.t < 1.6 ? V(Math.sin(r.yaw + .5), -.1, Math.cos(r.yaw + .5)) : null }); this.setCam(this.t); if (this.t > 1.5) this.end.album.take('lip'); this.common(dt); if (this.t > 3.3 || (this.any && this.t > .7)) { this.phase = 'ride'; const o = r.line.spot(r.s, 0); r.vx = o.fx * 2.2; r.vz = o.fz * 2.2; this.cam.snap(); this.cam.from(e, 1.5); r.pole = 1; x.snd.fx('hop'); this.t = 0; } return; }
    this.lesson(dt); const slow = this.slowTo || 1; this.slowTo = 0; let want = slow; if (r.air && r.T > 1.7) want = Math.min(want, lerp(1, .74, sm(.15, .7, r.flown) * sm(.15, .6, r.left))); this.ts += (want - this.ts) * (1 - Math.exp(-dt * (want < this.ts ? 7 : 5))); const d = dt * this.ts; r.step(d, this.I); this.happen(); this.look.cam = e.p; this.look.pose(d); this.cam.update(dt, e, x.W, x.H, x.calm); this.common(d); this.powder(d); this.talk(dt); x.dayTo = dayAt(r.s); if (Math.abs(x.day - x.dayTo) > .3) x.day = x.dayTo;
    { const ground = r.air ? 0 : 1, speed = r.v / 23; x.snd.air(clamp(.8 - r.s / 2600, .1, .8), sm(1500, 1950, r.s), speed, ground * clamp(.1 + Math.abs(r.edge) * r.v / 17 + r.brake * .6, 0, 1)); } this.photo(); if (r.done || (r.s > r.line.stop - 46 && Math.abs(r.u) < 7 && !r.air && !r.tumble && !r.up)) this.finish();
  }
  common(dt) { const x = this.x, e = x.eye; this.look.uH.value = x.Hs; this.spray.update(dt, x.Hs); this.marks.frame(); this.snow.update(e.p); this.folk.update(dt); this.things.update(dt); const up = x.cam.up, a = x.calm ? 0 : this.cam.roll; e.t.y += 0; up.set(0, 1, 0); if (Math.abs(a) > .0005) { const f = V().subVectors(e.t, e.p).normalize(); up.applyAxisAngle(f, a); } }
  // What the ride says happened: sounds, snow, words.
  happen() {
    const r = this.ride, x = this.x, S = this.spray; for (const q of r.events.splice(0)) { const [k, a, b] = q;
      if (k === 'light') { this.look.flare(b); x.village.lamps.push(this.look.at[b]); this.lightN = this.t - this.lightT < 6 ? this.lightN + 1 : 0; this.lightT = this.t; x.snd.fx('light', this.lightN); this.count(); const p = this.look.at[b]; for (let i = 0; i < 12; i++) x.bits.add(p.x, p.y, p.z, (Math.random() - .5) * 2.6, Math.random() * 2.4, (Math.random() - .5) * 2.6, .05, 1.1, [3, 1.6, .5], .9); if (this.lightN === 3) this.say(W.another); }
      if (k === 'air') { this.T = a; if (a > 1.1) { x.snd.fx('hop'); this.puff(9, 2.2, .9); } else if (b) x.snd.fx('hop'); if (a > 1.9) { x.snd.sting('win'); this.flew = 1; } }
      if (k === 'turn') x.snd.fx('zip');
      if (k === 'land') { const h = clamp(a.hard / 12, .15, 1.2); if (a.air > .3) { x.snd.fx('land', Math.min(1, h)); this.cam.land(a.hard * Math.min(1, a.air)); this.puff(Math.round(8 + h * 26), 2.2 + h * 3, 1 + h * 2.6); x.buzz(18); } if (a.air > 1.5 && a.state === 0) { x.snd.fx('landed'); } }
      if (k === 'trick') { const big = !['handDown'].includes(a); this.word(W.tricks[a], big); x.snd.fx('light', 4 + this.lightN); if (r.tricks > 1 && Math.random() < .55 && this.t > this.cheerT) { this.cheerT = this.t + 9; this.later = [.9, pick(W.cheers)]; } if (a === 'oneFlip' || a === 'backflip' || a === 'twoFlips') this.lipDone = 1; }
      if (k === 'near') { this.word(W.tricks.nearMiss); x.snd.fx('gust'); this.shed(a, 1); }
      if (k === 'tree') { if (a.post) x.snd.fx('thud'); else { this.shed(a, 2.4); x.snd.fx('timber'); } x.buzz(40); }
      if (k === 'hit') { x.snd.fx('thud'); x.buzz(40); }
      if (k === 'rail') { if (a) { x.snd.fx('scrape'); this.railOn = 1; } else this.railOn = 0; }
      if (k === 'wobble' || k === 'knock') { x.snd.fx('huff'); }
      if (k === 'tumble') { x.snd.fx('tumble'); x.snd.fx('land', 1); x.buzz(60); this.puff(46, 4.6, 3.2); this.later = [1.9, pick(W.oops)]; this.word(''); }
      if (k === 'up') x.snd.fx('huff'); }
  }
  say(text) { if (this.t < this.cheerT && this.t > 1) return; this.cheerT = this.t + 6; this.tell(text, { s: 2.6, story: true }); }
  puff(n, out, up) { const r = this.ride; this.spray.burst(r.X, r.Y, r.Z, Math.round(n * (this.x.level ? 1 : .5)), out, up, .42, 1.5, r.vx * .4, r.vz * .4); }
  // Snow comes down off a tree he brushed past.
  shed(q, k) { const n = Math.round(26 * k), h = q.t.s; for (let i = 0; i < n; i++) { const y = 1.5 + Math.random() * 7 * h, w = Math.max(.3, 1.7 * h * (1 - y / (12 * h))), a = Math.random() * 6.283; this.spray.add(q.x + Math.cos(a) * w, q.y + y, q.z + Math.sin(a) * w, Math.cos(a) * .5, -.4, Math.sin(a) * .5, Math.random() < .3 ? -.04 : .5 + Math.random() * .6, 1.4 + Math.random() * 1.4, 1.1, 4, .6); } }
  // Tracks, spray from the edges, the plume behind him.
  powder(dt) {
    const r = this.ride, L = this.look, S = this.spray, lvl = this.x.level, on = !r.air && !r.rail && r.v > .4; const wide = .058 + clamp(Math.abs(r.slip) * .05, 0, .16) + r.brake * .12; this.marks.add(r.tumble ? [L.pos, L.pos] : L.feet, L.right, L.up, on, r.tumble ? .5 : wide); if (!on) { if (r.rail) { this.drop += dt * 20; while (this.drop > 1) { this.drop--; S.add(r.X, r.Y, r.Z, (Math.random() - .5) * 2, .8 + Math.random(), (Math.random() - .5) * 2, -.03, .7, .8, 9, .2); } } return; }
    const e = Math.abs(r.edge), v = r.v, hard = clamp((e - .15) * 1.25, 0, 1) * clamp((v - 4) / 11, 0, 1.3) + clamp(Math.abs(r.slip) * .22, 0, .8) + r.brake * clamp(v / 8, 0, 1.6) + (r.tumble ? 1.4 : 0), base = clamp((v - 7) / 16, 0, 1) * .4, side = r.brake > .3 && e < .3 ? 0 : -Math.sign(r.edge || 1), load = clamp(1 + r.load / 14, .1, 2.2); this.burst += dt * (hard * 260 * load + base * 40) * [.35, .65, 1, 1.3][lvl]; let n = Math.min(26, this.burst | 0); this.burst -= n; this.burst = Math.min(this.burst, 3); const R = L.right, F = L.f, Up = L.up;
    while (n-- > 0) { const i = Math.random() < .68 ? (side > 0 ? 1 : 0) : (side > 0 ? 0 : 1), f = L.feet[i], z = -.55 + Math.random() * .9, q = side || (Math.random() < .5 ? -1 : 1), out = hard * (1.6 + Math.random() * 4.6), up = (.35 + Math.random() * 2.3) * (.35 + hard), tiny = Math.random() < .42; S.add(f.x + F.x * z + R.x * q * .06, f.y + .03, f.z + F.z * z + R.z * q * .06, r.vx * .5 + R.x * q * out + Up.x * up, r.vy * .5 + up + R.y * q * out, r.vz * .5 + R.z * q * out + Up.z * up, tiny ? -(.016 + Math.random() * .035) : .22 + Math.random() * (.3 + .6 * hard), tiny ? .7 + Math.random() * .6 : .8 + Math.random() * 1.1, tiny ? 1 : 2.1, tiny ? 9 : 2.6, tiny ? .15 : 1); }
    if (r.pole > .55 && r.pole < .6) S.burst(r.X, r.Y, r.Z, 3, .6, .5, .2, .6);
  }
  // Words that belong to a place, and cheers.
  talk(dt) { if (this.later && (this.later[0] -= dt) <= 0) { this.tell(this.later[1], { s: 2.8, story: true }); this.later = null; } const r = this.ride, w = [[AT.shoulder + 60, 'top'], [AT.high - 60, 'high'], [AT.lip + 80, 'wall'], [AT.cruise + 60, 'cruise']]; for (let i = 0; i < w.length; i++) if (r.s > w[i][0] && !(this.said & (1 << i))) { this.said |= 1 << i; if (r.s < w[i][0] + 60) { this.later = [.4, W.way[w[i][1]]]; this.cheerT = this.t + 9; } } }
  // The first lip teaches the jump and the turns; time waits a little while he reads.
  lesson(dt) {
    const x = this.x, r = this.ride, T = W.tips[this.how] || W.tips.keys, know = k => x.save.told.includes(k), learn = k => { if (!know(k)) { x.save.told.push(k); x.keep(); } }; if (this.t > .8 && this.t < 30 && !this.told1) { this.told1 = 1; if (!know('ski1')) this.tell(T.lean, { s: 6 }); } if (this.told1 && this.leaned > 1.2) learn('ski1');
    if (!know('ski2')) { const l = r.line.lips.find(l => l.s > r.s && l.h1 > .7 && l.name !== 'log'); if (l && r.t > 6 && !r.air && l.s - r.s < 26 && l.s - r.s > 0 && !r.tumble) { this.slowTo = l.s - r.s < 15 && !this.I.hop ? .32 : .75; if (this.tip !== 'hop') { this.tip = 'hop'; this.tell(T.hop, { s: 5 }); } if (this.I.hop || this.I.pop) this.didHop = 1; } if (r.air && this.didHop && r.T > .6) learn('ski2'); }
    if (r.air && r.T > .95 && !know('ski3')) { if (this.tip !== 'air' && r.t > 6) { this.tip = 'air'; this.airT = 0; this.tell(T.air, { s: 6 }); } if (this.tip === 'air') { this.airT += dt; if (r.flipTo || r.spinTo) { learn('ski3'); } else if (this.airT < 3.2 && r.flown > .25) this.slowTo = .16; } } else if (!r.air && this.tip === 'air') this.tip = '';
    if (know('ski3') && !know('ski4') && !r.air && r.s > AT.cruise - 10 && r.s < AT.cruise + 200) { learn('ski4'); this.tell(T.slow, { s: 5 }); }
  }
  // Pictures for the album, taken on the way.
  photo() { const r = this.ride, A = this.end.album; if (r.air && r.T > .85 && r.flown > r.T * .3 && r.flown < r.T * .62) A.take('fly', Math.round((r.T + (Math.abs(r.flip) > 1.2 ? 1.5 : 0) + (Math.abs(r.spin) > 1 ? .6 : 0)) * 2)); if (this.folk.close) A.take('deer'); if (r.s > AT.rim + 5 && r.s < AT.rim + 40) A.take('drop'); }
  finish() { if (this.phase === 'end') return; this.phase = 'end'; this.S.over = true; this.ts = 1; this.end.play(); }
  after(dt) { this.end.update(dt); this.common(dt); }
}
