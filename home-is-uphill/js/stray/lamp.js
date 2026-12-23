// The lamp: the lens goes in, the wick is lit, and you turn the light yourself, for one small boat among six rocks.
import W from './words.js';
import * as T from '../../vendor/three.module.js';
import { U } from '../air.js';
import { stand, sit } from '../scenes.js';
import { Light, TOP, EYE } from './light.js';
import { Gale } from './gale.js';
import { Teeth } from './teeth.js';
import { Made, at, CLOTH, ROPE } from './made.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), $ = id => document.getElementById(id), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, S = W.story, PI = Math.PI, DOOR = -PI / 4;
const think = q => q.flatMap(a => a.think || []);
export class Lamp {
  constructor(J) {
    this.J = J; const p = this.p = J.land.places.find(q => q.name === 'tower'); this.y = J.land.at(p.x, p.z); this.light = new Light(J, p, this.y); this.gale = new Gale(J); this.teeth = new Teeth(J, p.x, p.z); this.C = this.light.at; this.F = this.y + TOP; this.k = 0; this.turn = 0; this.up = false; this.on = null; this.kept = {}; this.run = 0; this.t = 0;
    // what lights the faces up here: the lantern by the door, and then the flame
    const v = J.g.village, light = v.light; v.light = (...a) => { light.apply(v, a); if (!this.lamp0) return; const F = U.uFire.value, K = U.uFireC.value, t = U.uTime.value, fl = .9 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 23.1), l = this.light.lit || 0, k = this.light.power; F[0].set(this.lamp0.x, this.lamp0.y, this.lamp0.z, 2.4); K[0].set(2.1, 1.12, .44).multiplyScalar(fl); if (this.up) { F[1].set(this.C.x, this.C.y - .05, this.C.z, 2.6); K[1].set(2.6 + k * 1.6, 1.5 + k * 2.1, .66 + k * 2.3).multiplyScalar(fl * l * (1 + k * .9)); } else K[1].set(0, 0, 0); };
    const s = document.createElement('div'); s.id = 'teeth'; s.setAttribute('aria-hidden', 'true'); for (let i = 0; i < 6; i++) s.append(document.createElement('i')); $('walk').append(s); this.marks = [...s.children];
  }
  stage(id) { this.gale.set(id === 'head' || id === 'light' ? 1 : 0); this.light.lens.visible = this.J.tale.over; }
  show(on) { if (on) { this.stage(this.J.tale.stage.id); return; } this.run++; this.stop(); this.gale.set(0, true); }
  stop() { this.on = null; this.up = false; this.lamp0 = null; this.gale.deep = 0; this.gale.dry = false; this.teeth.show(false); document.body.classList.remove('beaming'); for (const id in this.kept) this.back(id); if (this.marta) this.marta.root.visible = false; if (this.float) this.float.visible = false; this.post = null; this.light.lit = 0; if (this.scarves) this.scarves.visible = false; }
  // Inside the lamp room the floor is up there, and not on the hill.
  ground(x, z, h) { return this.up && Math.hypot(x - this.p.x, z - this.p.z) < 3.4 ? this.F : h; }
  // ---------- somebody is put on a spot, and later sent home
  async put(id, x, y, z, yaw) {
    const F = this.J.folk; if (!F.all[id]) await F.fetch(id, this.J.g.loader); const p = F.all[id]; if (!p) return; if (!this.kept[id]) this.kept[id] = { low: p.low, way: F.way[id], had: !!p.w, w: p.w ? { x: p.w.x, y: p.w.y, z: p.w.z, yaw: p.w.yaw } : null, p: p.p.clone(), yaw: p.yaw, seat: p.seat, kit: p.kit };
    const here = [{ x, z, yaw }]; F.way[id] = here; if (!p.w) p.roam(here, this.J.land); p.list = here; p.i = 0; p.mind = () => { }; p.kit = null; p.low = () => y / p.s; Object.assign(p.w, { x, y, z, yaw, v: 0, slope: 0, kneel: 0, hop: 0 }); p.low1 = 0; p.did = 0; p.p.set(x, y, z); p.yaw = yaw; p.g.visible = true; p.posed = 9;
  }
  back(id) {
    const F = this.J.folk, p = F.all[id], k = this.kept[id]; delete this.kept[id]; if (!k) return; if (k.way) F.way[id] = k.way; else delete F.way[id]; if (!p) return; delete p.mind; p.low = k.low; p.kit = k.kit; if (k.had) { Object.assign(p.w, k.w); p.p.copy(k.p); p.yaw = k.yaw; if (k.way) p.list = k.way; } else { p.w = null; p.at(k.p, k.yaw, k.seat, p.ground); p.posed = 9; }
  }
  // A point near the lamp: a degrees round from north, r away, h above the middle of the lens.
  off(a, r, h = 0) { a = PI - a * PI / 180; return V(this.C.x + Math.sin(a) * r, this.C.y + h, this.C.z + Math.cos(a) * r); }
  // ---------- the night
  async night() {
    const J = this.J, g = J.g, me = ++this.run, L = this.light, T1 = this.teeth, sc = J.tale.sc, ok = () => me === this.run, at0 = (a, r) => [this.p.x + Math.sin(DOOR + a) * r, this.p.z + Math.cos(DOOR + a) * r]; await g.veil(true); if (!ok()) return false; this.gale.set(1, true); this.gale.deep = 1; this.day(1.92); g.snd.scene = 'crown'; L.lens.visible = false; L.set(0, PI, .3); this.k = 0;
    // at the door
    const [hx, hz] = at0(-.16, 5.05), [cx, cz] = at0(.17, 5.1), [mx, mz] = at0(.0, 7.3), G = (x, z) => J.land.at(x, z); await Promise.all([this.put('hesper', hx, G(hx, hz) + .1, hz, DOOR + .1), this.put('corwin', cx, G(cx, cz) + .1, cz, DOOR - .1), T1.load()]); if (!ok()) return false; J.w.place(mx, mz, DOOR + PI); J.cam.snap(J.w); this.lamp0 = L.hook; g.veil(false);
    if (!await sc.play(S.lampTop, { cast: J.tale.cast('hesper', 'corwin'), keep: true, cam: (l, i) => i === 0 ? [V(mx, G(mx, mz) + 2.3, mz).add(V(Math.sin(DOOR + .5) * 3.4, .2, Math.cos(DOOR + .5) * 3.4)), V(mx, G(mx, mz) + 2.1, mz).add(V(Math.sin(DOOR + .4) * 2.2, 0, Math.cos(DOOR + .4) * 2.2)), V(this.p.x, this.y + 2.1, this.p.z), V(this.p.x, this.y + 1.8, this.p.z), 46] : null }) || !ok()) return false;
    await g.veil(true); if (!ok()) return false;
    // in the lamp room
    this.lamp0 = this.off(118, 1.45, -.7); this.up = true; this.gale.dry = true; const h = this.off(62, 1.18), c = this.off(-62, 1.22), m = this.off(180, 1.06); await this.put('hesper', h.x, this.F, h.z, Math.atan2(this.C.x - h.x, this.C.z - h.z)); await this.put('corwin', c.x, this.F, c.z, Math.atan2(this.C.x - c.x, this.C.z - c.z)); J.w.place(m.x, m.z, PI); J.w.y = this.F; J.cam.snap(J.w); L.lens.visible = true; L.lit = 0; this.post = { t: 0 }; g.veil(false); const O = (a, r, q) => this.off(a, r, q), C = this.C, E = q => C.clone().add(V(0, q, 0));
    const cam = (l, i) => { this.drop = i === 0 ? 1 : 0; this.wick = i < 2 ? 0 : i === 2 ? .35 : i === 3 ? .75 : 1; if (i === 4) { this.gale.dry = false; this.flood = 1; g.snd.sting('win'); return [O(-38, 46, 9), O(-20, 58, 15), E(-1), E(-3), 40]; } if (i > 4) { this.gale.dry = true; return [O(20, 1.62, .22), O(12, 1.6, .2), h.clone().add(V(0, -.12, 0)), h.clone().add(V(0, -.1, 0)), 46]; } return i === 0 ? [O(-32, 1.5, .32), O(-26, 1.36, .22), E(.12), E(.02), 48] : i === 1 ? [O(26, 1.6, .3), O(34, 1.56, .34), c.clone().add(V(0, .12, 0)), c.clone().add(V(0, .1, 0)), 52] : i === 2 ? [O(8, 1.5, .04), O(4, 1.3, -.02), E(-.06), E(-.06), 34] : [O(-14, 1.66, .3), O(-20, 1.66, .34), E(.1), E(.16), 58]; };
    if (!await sc.play(S.lit, { cast: J.tale.cast('hesper', 'corwin'), cam, keep: true }) || !ok()) return false; await g.veil(true); if (!ok()) return false;
    // the beam is yours
    sc.end(); g.veil(true); this.gale.dry = false; if (!await this.beam(me)) return false;
    // the wrong way
    await g.veil(true); if (!ok()) return false; this.on = null; this.gale.dry = true; const sh = S.shout, far = T1.R[5]; const boatCam = (a, r, q, f, tx = 0) => { const b = T1.p; return [V(b.x + Math.sin(a) * r, q, b.z + Math.cos(a) * r), V(b.x + Math.sin(a + .12) * r * .9, q * .95, b.z + Math.cos(a + .12) * r * .9), V(b.x + tx, 2, b.z), V(b.x + tx, 2.2, b.z), f]; }; g.veil(false);
    const cam2 = (l, i) => { this.gale.dry = i > 0; if (i === 1) this.put('hesper', h.x, this.F, h.z, PI - 62 * PI / 180); if (i === 2) this.put('corwin', c.x, this.F, c.z, PI + .08); if (i === 0) return boatCam(.6, 46, 9, 38); return i === 1 ? [O(66, 2.75, .34), O(60, 2.6, .3), h.clone().add(V(0, -.1, 0)), h.clone().add(V(0, -.1, 0)), 36] : i < 4 ? [O(-24, 1.78, .06), O(-28, 1.76, .06), c.clone().add(V(0, .02, 0)), c.clone().add(V(0, .02, 0)), 50] : [O(-33, 1.72, .1), O(-36, 1.68, .1), c.clone().add(V(0, .08, 0)), c.clone().add(V(0, .08, 0)), 40]; };
    if (!await sc.play([{ think: sh[0].think }, sh[1]], { cast: J.tale.cast('hesper', 'corwin'), cam: cam2, keep: true }) || !ok()) return false; await g.veil(true); if (!ok()) return false; sc.end(); g.veil(true); this.gale.dry = false; if (!await this.last(me, sh[2].think[0])) return false;
    // round it, and into the quiet
    await g.veil(true); if (!ok()) return false; this.on = null; this.flow = 1; g.snd.scene = 'summit'; g.veil(false); if (!await sc.play([{ think: sh[2].think.slice(1) }], { cast: J.tale.cast('hesper', 'corwin'), keep: true, hold: 1, cam: (l, i) => { if (i === 2) { this.gale.dry = true; return [O(10, 1.6, .24), O(4, 1.5, .24), h.clone().add(V(0, -.05, 0)), h.clone().add(V(0, -.05, 0)), 52]; } this.follow = 1; return boatCam(i ? 2.6 : 2.2, i ? 70 : 52, i ? 16 : 11, 36); } }) || !ok()) return false;
    await g.veil(true); this.flow = 0; if (!ok()) return false; sc.end(); g.veil(true); return true;
  }
  day(v) { this.J.g.setDay(v); this.J.trip.day = v; }
  // ---------- turning the light
  beam(me) { const J = this.J, g = J.g, T1 = this.teeth; T1.show(true); T1.start(); this.enter(PI - 46 * PI / 180); g.snd.scene = 'chase'; g.veil(false); g.tell(matchMedia('(pointer: coarse)').matches ? 'Drag, or push the stick, to turn the light' : 'Drag, or press A and D, to turn the light', { s: 5 }); return new Promise(ok => { this.on = { kind: 'beam', t: 0, say: 4.6, ok: v => { this.on = null; ok(v && me === this.run); }, me }; }); }
  enter(aim) { const J = this.J; J.cam.yaw = 0; this.cy = 0; this.aim = aim; this.av = 0; this.dip = .3; this.eyeYaw = aim; this.fovv = 40; document.body.classList.add('beaming'); J.near = J.near2 = null; J.hud(true); this.marks.forEach(e => e.className = ''); this.post = { t: 0 }; }
  last(me, line) { const J = this.J, g = J.g, T1 = this.teeth, q = T1.R[5]; this.enter(q.yaw - .19); q.seen = 0; this.marks.forEach((e, i) => e.className = i < 5 ? 'on' : 'now'); g.veil(false); g.tell(line, { story: true, s: 5 }); return new Promise(ok => { this.on = { kind: 'last', t: 0, k: 0, ok: v => { this.on = null; ok(v && me === this.run); }, me }; }); }
  // How far out the beam is set: it always falls on the sea about where the rocks are.
  reach(aim) { let s = 0, w = 0; for (const q of this.teeth.R) { const d = wrap(aim - q.yaw), k = 1 / (d * d * 60 + .02); s += q.d * k; w += k; } return s / w; }
  holds(dt, inp, eye) {
    const o = this.on; if (!o) return this.view ? this.look(dt, eye) : false; const J = this.J, g = J.g, T1 = this.teeth, R = T1.R; if (this.run !== o.me) { o.ok(false); return false; } o.t += dt; J.t += dt;
    // the hand on the ring: heavy to start, easy to keep going
    let push = -clamp(inp.x || 0, -1, 1); const dy = wrap(J.cam.yaw - this.cy); this.cy = J.cam.yaw; const drag = clamp(dy * 1.15, -.12, .12); if (o.kind === 'last') { push = push * .55 + (o.t > 7 ? .5 : 0); } this.av += (push * .62 - this.av) * (1 - Math.exp(-dt * (push ? 2.4 : 5))); const b = wrap(this.aim - PI); this.aim += this.av * dt + drag; const lo = PI - 58 * PI / 180, hi = PI + 48 * PI / 180; if (o.kind === 'beam') this.aim = clamp(this.aim, lo, hi); this.dip += (Math.atan(this.C.y / this.reach(this.aim)) - this.dip) * (1 - Math.exp(-dt * 4));
    if (o.kind === 'beam') this.guide(dt, o); else this.pull(dt, o);
    // the camera stands behind and above the lamp and looks where the light goes
    this.eyeYaw += wrap(this.aim - this.eyeYaw) * (1 - Math.exp(-dt * 3.2)); const y = this.eyeYaw, f = V(Math.sin(y), 0, Math.cos(y)), r = V(-f.z, 0, f.x), tall = g.W / g.H < .8, d = this.reach(y); eye.p.copy(this.C).addScaledVector(f, tall ? -13 : -10.5).addScaledVector(r, tall ? 2.6 : 4.8).add(V(0, tall ? 9.5 : 7.4, 0)); eye.t.copy(this.C).addScaledVector(f, d).setY(tall ? 10 : 44); eye.fov = tall ? 46 : 34; if (!g.calm) { eye.p.y += Math.sin(o.t * 1.1) * .06; eye.p.x += Math.sin(o.t * .73) * .06; }
    const c = this.light; c.set(1, this.aim, this.dip); this.hero(dt); T1.move(dt); T1.spray(dt); this.J.folk.update(dt, V(J.w.x, J.w.y, J.w.z), g.loader, null); return true;
  }
  say(text, s) { this.J.g.tell('“' + text + '”', { story: true, s }); this.quiet = 2.2; }
  guide(dt, o) {
    const T1 = this.teeth, g = this.J.g, B = S.beam, q = T1.next; this.quiet = Math.max(0, (this.quiet || 0) - dt); if (!q) { T1.s += T1.v * dt; return; } const i = T1.R.indexOf(q); this.marks.forEach((e, k) => { e.className = k < i ? 'on' : k === i ? q.seen ? 'on' : 'now' : ''; });
    if (o.told !== i && o.t > o.say) { o.told = i; o.since = o.t; if (i === 5) { this.say(B.rocks[5].text, 4); } else this.say(B.rocks[i].text, 4.5); }
    const e = Math.abs(wrap(this.aim - q.yaw)), wide = (Math.atan(q.r / q.d) + .042) * (1 + .5 * (q.miss || 0)), hit = o.told === i && e < wide; if (hit) q.lit += dt; else q.lit = Math.max(0, q.lit - dt * .5); if (!q.seen && q.lit > 1.05) { q.seen = .001; g.snd.sting('clue'); if (navigator.vibrate) try { navigator.vibrate(18); } catch (e) { /* no motor */ } this.say(B.good[i % B.good.length], 1.8); o.say = o.t + 1.9; } if (q.seen) q.seen = Math.min(1, q.seen + dt * .8);
    // turned the wrong way
    if (o.told === i && !q.seen && o.t - o.since > 1.4 && !hit && Math.abs(this.av) > .2 && Math.sign(this.av) !== Math.sign(wrap(q.yaw - this.aim)) && e > wide * 1.7 && this.quiet <= 0 && (o.w || 0) < o.t) { o.w = o.t + 6; this.say(B.wrong[(o.wi = (o.wi || 0) + 1) % B.wrong.length], 1.8); }
    // the boat
    const gate = T1.at[i], left = gate - T1.s, want = i === 5 && q.seen ? 7 : q.seen ? 13 : left > 130 ? 12 : left > 60 ? 7.5 : 4.6 / (1 + .5 * (q.miss || 0)); T1.v += (want - T1.v) * Math.min(1, dt * 1.2); T1.s += T1.v * dt; if (!q.seen && left < 34 && this.quiet <= 0 && o.warn !== i + '' + (q.miss || 0)) { o.warn = i + '' + (q.miss || 0); this.say(B.slow[i % B.slow.length], 2.2); g.snd.fx('gust'); }
    if (!q.seen && T1.s > gate - 9) { q.miss = (q.miss || 0) + 1; T1.back = 1.4; this.gale.flash(.6, 900); g.snd.fx('thud'); const b = g.bits; for (let k = 0; k < 26; k++) b.add(T1.p.x, 1, T1.p.z, (Math.random() - .5) * 9, 6 + Math.random() * 8, (Math.random() - .5) * 9, 1.2 + Math.random() * 1.6, 1.5, [.6, .64, .66], .4); this.say(B.slow[2], 2.6); }
    if (T1.back > 0) { T1.back -= dt; T1.s -= dt * 34; T1.lean = Math.sin(T1.back * 5) * .5; } else T1.lean = (T1.lean || 0) * (1 - Math.min(1, dt * 2));
    if (i === 5 && q.seen >= 1) { o.ok(true); return; } if (q.seen && T1.s > gate + 6) { q.gone = 1; q.seen = 1; }
  }
  // The last one: hold it left until the boat has swung round.
  pull(dt, o) {
    const T1 = this.teeth, g = this.J.g, q = T1.R[5], w = wrap(this.aim - q.yaw); if (!T1.wrong && o.t < .2) { const a = T1.p, d = V(q.x - a.x, 0, q.z - a.z).normalize(); T1.wx = -d.z; T1.wz = d.x; } T1.wrong = 0; const good = w > .02 && w < .3; o.k = clamp(o.k + (good ? dt / 3.4 : -dt * .12), 0, 1); if (w > .24) { this.av *= .8; this.aim -= (w - .24) * Math.min(1, dt * 4); } q.seen = Math.max(q.seen, o.k); T1.s = Math.min(T1.at[5] - 14 + o.k * 26, T1.s + dt * 6); if (o.t > 5.4 && !o.hint && o.k < .1) { o.hint = 1; g.tell('Hold the light to the left', { s: 4 }); } if (o.k >= 1 && !o.done) { o.done = 1; q.gone = 1; g.snd.sting('win'); this.marks.forEach(e => e.className = 'on'); g.wait(1.6).then(() => o.ok(true)); }
  }
  // You, with both hands on the ring.
  // The island with its lamp lit, behind the last card.
  look(dt, eye) { const t = this.view += dt, g = this.J.g, tall = g.W / g.H < .8, a = (-118 + t * .9) * PI / 180, r = tall ? 120 : 82, p = V(this.C.x + Math.sin(a) * r, 0, this.C.z - Math.cos(a) * r); p.y = Math.max(this.C.y - 9, this.J.land.at(p.x, p.z) + 3); eye.p.copy(p); const f = V(Math.cos(a), 0, Math.sin(a)); eye.t.copy(this.C).addScaledVector(f, tall ? 0 : 27).add(V(0, tall ? -14 : -4, 0)); eye.fov = 40; this.J.t += dt; this.update(dt, eye); return true; }
  hero(dt) { const J = this.J, h = J.g.hero, y = this.aim, f = V(Math.sin(y), 0, Math.cos(y)), p = this.C.clone().addScaledVector(f, -1.04).setY(this.F); J.w.x = p.x; J.w.z = p.z; J.w.y = this.F; J.w.v = 0; stand(h, p, y, J.t, () => this.F, 0, { look: f.clone().add(V(0, -.12, 0)), hands: a => a.forEach((q, i) => { const r = V(-f.z, 0, f.x), s = i ? 1 : -1; q.p.copy(this.C).addScaledVector(f, -.62).addScaledVector(r, s * .28).add(V(0, -.7, 0)); q.dir.copy(f).add(V(0, -.2, 0)).normalize(); q.palm.set(0, -1, 0); q.curl = .8; }) }); h.root.visible = true; }
  // ---------- the morning after
  async morning() {
    const J = this.J, g = J.g, me = this.run, L = this.light, sc = J.tale.sc, ok = () => me === this.run, st = J.st; this.stop(); this.teeth.show(false); this.gale.set(0, true); this.day(.05); this.dawn = 1; g.snd.scene = 'summit'; const D = (a, r, h = 0) => { const x = this.p.x + Math.sin(DOOR + a) * r, z = this.p.z + Math.cos(DOOR + a) * r; return V(x, Math.max(J.land.at(x, z), r < 5.6 ? this.y - 10 : 0) + h, z); };
    if (!this.marta) this.marta = await st.crewman('marta'); if (!this.float) { const m = new Made(9); m.turn(at(0, 0, 0, 0, PI / 2), [[.001, -.055], [.075, -.055], [.09, -.04], [.09, .04], [.075, .055], [.001, .055]], [.3, .19, .09], [.95, 0, 0, 0], 22); for (const [a, b] of [[[-.034, -.04, .058], [0, .042, .058]], [[.036, -.043, .058], [0, .042, .058]], [[-.02, -.012, .058], [.024, -.006, .058]]]) m.rope([a, b], .0055, [.02, .012, .008], [1, 0, 0, 0], { n: 1, seg: 5 }); m.rope([[0, .08, 0], [.03, .17, .01], [-.04, .2, .02], [-.05, .12, 0]], .008, [.13, .16, .2], ROPE, { n: 14, seg: 5 }); this.float = m.mesh(); g.scene.add(this.float); } if (!ok()) return;
    const seat = this.seat = D(0, 4.62, 0), he = D(-.42, 5.7), co = D(-.2, 6.5), ma = D(.32, 6.9); seat.y = this.y + .52; await this.put('hesper', he.x, he.y, he.z, Math.atan2(seat.x - he.x, seat.z - he.z)); await this.put('corwin', co.x, co.y, co.z, Math.atan2(seat.x - co.x, seat.z - co.z)); if (!ok()) return; J.w.place(seat.x, seat.z, DOOR); this.sat = 1; this.martaAt = { p: ma, yaw: Math.atan2(seat.x - ma.x, seat.z - ma.z) }; const mart = { face: () => this.marta && this.up2 ? this.marta.B.Head.getWorldPosition(V()).add(V(0, .07, 0)) : ma.clone().add(V(0, 1.6, 0)), yaw: this.martaAt.yaw }, me0 = { face: () => seat.clone().add(V(0, .86, 0)), yaw: DOOR }, cast = { ...J.tale.cast('hesper', 'corwin'), marta: mart, aren: me0 }; g.veil(false);
    const wide = (l, i) => i === 0 ? [this.off(-60, 40, 6), this.off(-48, 46, 9), this.C.clone().add(V(0, -6, 0)), this.C.clone().add(V(0, -8, 0)), 42] : i < 3 ? [seat.clone().add(V(Math.sin(DOOR + .5) * 2.3, .8, Math.cos(DOOR + .5) * 2.3)), seat.clone().add(V(Math.sin(DOOR + .4) * 1.9, .75, Math.cos(DOOR + .4) * 1.9)), me0.face().add(V(0, -.1, 0)), me0.face().add(V(0, -.1, 0)), 40] : [D(.75, 11.5, 2.4), D(.62, 10.4, 2.2), D(0, 5, 1.1), D(0, 5, 1.1), 46];
    if (!await sc.play(S.dawn, { cast, cam: wide, keep: true }) || !ok()) return; this.here = 1;
    const m = S.marta, k = m.findIndex(q => q.think && /cork float/.test(q.think[0])); if (!await sc.play(m.slice(0, k), { cast, keep: true, side: -1 }) || !ok()) return; this.show1 = 1; const fp = () => this.floatAt(); if (!await sc.play([m[k]], { cast, keep: true, cam: () => { const p = fp(), y = this.martaAt.yaw; return [p.clone().add(V(Math.sin(y + .35) * .62, .16, Math.cos(y + .35) * .62)), p.clone().add(V(Math.sin(y + .25) * .5, .12, Math.cos(y + .25) * .5)), p, p, 34]; } }) || !ok()) return; if (!await sc.play(m.slice(k + 1), { cast, keep: true }) || !ok()) return;
    const beam = (l, i) => l.who ? null : i < 2 ? [D(.5, 9, 1.5), D(.42, 8, 1.4), D(0, 4.4, 1.3), D(0, 4.4, 1.3), 40] : (this.north = 1, [this.off(180, 34, 6), this.off(180, 27, 5), this.off(0, 300, 6), this.off(0, 300, 12), 44]); if (!await sc.play(S.after, { cast, cam: beam, keep: true }) || !ok()) return; await g.veil(true); sc.end(); g.veil(true); this.sat = this.here = this.show1 = this.north = this.dawn = 0; this.stop();
  }
  floatAt() { const y = this.martaAt.yaw; return this.martaAt.p.clone().add(V(Math.sin(y) * .36 - Math.cos(y) * .0, 1.12, Math.cos(y) * .36)); }
  // ---------- every frame
  update(dt, eye) {
    const J = this.J, L = this.light, d = J.g.day, id = J.tale.stage.id; this.t += dt; if (this.on) { L.update(dt, eye); return; } const night = d > .93 || d < .1;
    if (this.post) { const q = this.post; q.t += dt; L.lens.position.y = Math.max(0, this.drop ? .3 - q.t * .11 : 0); L.lit = (L.lit || 0) + clamp((this.wick || 0) - (L.lit || 0), -dt, dt * .5); this.k += clamp((this.wick >= 1 ? 1 : 0) - this.k, -dt, dt * .9); if (this.wick >= 1) this.turn += dt * .3; else this.turn = PI; if (this.follow) { L.set(this.k, PI - .2 * 1, this.dip || .4); const b = this.teeth.p; L.set(1, Math.atan2(b.x - this.C.x, b.z - this.C.z), Math.atan(this.C.y / Math.hypot(b.x - this.C.x, b.z - this.C.z))); } else L.set(this.k, this.turn, .1); }
    else if (id === 'light') { L.set(this.dawn ? 1 : 0, this.turn = this.north ? this.turn + wrap(PI - this.turn) * Math.min(1, dt * .9) : (this.turn || 0) + dt * .42, .02); L.lens.visible = !!this.dawn; }
    else { const on = J.tale.over && night ? 1 : 0; this.k += clamp(on - this.k, -dt * .5, dt * .5); this.turn += dt * .42; L.set(this.k, this.turn, .02); }
    if (this.flow) { const T1 = this.teeth; T1.s += dt * 9; T1.move(dt); T1.spray(dt); } L.update(dt, eye); if (this.sat && J.tale.sc.on) this.posed(dt);
  }
  // Who sits and stands about in the morning. Runs after the others have been placed.
  posed() { const J = this.J, t = J.t, m = this.marta; if (m) { m.root.visible = !!this.here; this.up2 = !!this.here; if (this.here) { const q = this.martaAt, f = V(Math.sin(q.yaw), 0, Math.cos(q.yaw)); stand(m, q.p, q.yaw, t, (x, z) => J.land.at(x, z), 0, { look: f.clone().add(V(0, -.24, 0)), hands: h => { if (this.show1) { const p = this.floatAt(), r = V(-f.z, 0, f.x); h.forEach((a, i) => { const s = i ? 1 : -1; a.p.copy(p).addScaledVector(r, s * .1).addScaledVector(f, -.06); a.dir.copy(f).addScaledVector(r, -s * .5).normalize(); a.palm.copy(r).multiplyScalar(-s); a.curl = .55; }); } } }); } } if (this.float) { this.float.visible = !!this.show1; if (this.show1) { this.float.position.copy(this.floatAt()); this.float.rotation.y = this.martaAt.yaw; } } }
  seatPose(h, t, talk) {
    sit(h, this.seat, DOOR, t, (x, z) => Math.max(this.J.land.at(x, z), this.y - .02), false, { talk: talk ? .8 : 0 });
    // four scarves, none of them yours
    if (!this.scarves) { const m = new Made(23), C = [[.34, .07, .05], [.42, .27, .06], [.05, .16, .24], [.28, .29, .26]]; C.forEach((c, i) => { const r = .098 + i * .017, y = .035 - i * .032, P = []; for (let k = 0; k <= 16; k++) { const a = k / 16 * PI * 2 + i * 1.3; P.push([Math.sin(a) * r * 1.06, y + Math.sin(a * 2 + i) * .012 - Math.cos(a) * .028, Math.cos(a) * r * 1.02 + .012]); } m.rope(P, .031, c, CLOTH, { n: 40, seg: 10 }); for (const s of i % 2 ? [-1] : [1, -1]) { const x = s * (.035 + i * .022), z = r + .036; m.rope([[x * .7, y - .02, z - .01], [x, y - .1, z + .022], [x * 1.15, y - .2 - i * .025, z + .018 - i * .002]], .026, c, CLOTH, { n: 14, seg: 8 }); } }); this.scarves = m.mesh(); this.J.g.scene.add(this.scarves); }
    const n = h.B.Neck || h.B.Head, p = n.getWorldPosition(this.tmp || (this.tmp = V())); this.scarves.visible = true; this.scarves.position.copy(p); this.scarves.rotation.set(.12, DOOR, 0, 'YXZ');
  }
}
