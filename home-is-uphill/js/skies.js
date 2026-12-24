// The big weather and what the ground does: who comes when, so that no two of them ever meet, and none of them meets the bear, the wolves, the raft or the cave.
import * as T from '../vendor/three.module.js';
import { U } from './air.js';
import './sky-sound.js';
import { cloudSky, CloudSea, skyU } from './clouds.js';
import { FogDay } from './fogday.js';
import { Felled } from './felled.js';
import { Thunder } from './thunder.js';
import { Quake } from './quake.js';
import { Twister } from './twister.js';
import W from './words-sky.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
// Where each of them may begin: [trail, from, to] in points of the trail.
const WHEN = { storm: [[1, 107, 128], [2, 12, 44]], quake: [[2, 131, 137]], twist: [[3, 7, 10]] };
export class Skies {
  constructor(J) {
    this.J = J; const g = this.g = J.g; this.air = g.air; this.t = 0; this.force = null; this.sh = 0; this.ask = 1; cloudSky(g.world); this.grass(); this.style(); this.sea = new CloudSea(g.scene, g.world); this.fog = new FogDay(this); this.felled = new Felled(this); this.thunder = new Thunder(this); this.quake = new Quake(this); this.twist = new Twister(this); this.hooks(); const C = this.air.cover; if (C) for (const o of [this.thunder.roof, this.quake.group, this.twist.group, J.castle && J.castle.group, J.hollow && J.hollow.group]) C.add(o); }
  // While the ground or the wind has him, only the buttons that help are there.
  style() { const s = document.createElement('style'); s.textContent = 'body.shaking #walk .tools2, body.shaking #wildt, body.shaking #mark { opacity: 0 !important; } body.shaking #walk .tools2, body.shaking #walk .tools2 * { pointer-events: none !important; } #skyhold { position: fixed; z-index: 4; right: max(22px, env(safe-area-inset-right)); bottom: max(28px, env(safe-area-inset-bottom)); display: none; flex-direction: column; align-items: flex-end; gap: 14px; font-family: inherit; touch-action: none; user-select: none; -webkit-user-select: none; } #skyhold.on { display: flex; } body.held #skyhold { visibility: hidden; } #skyhold .lab { display: flex; align-items: center; gap: 12px; padding: 9px 16px; border-radius: 10px; background: rgba(18, 24, 32, .72); color: #fff; font-size: 15px; } #skyhold i { display: block; width: min(46vw, 220px); height: 10px; border-radius: 5px; background: rgba(255, 255, 255, .22); overflow: hidden; } #skyhold u { display: block; height: 100%; background: #ffd27a; transform-origin: left; } #skyhold.low u { background: #ff6a4d; } #skyhold button { min-width: 148px; min-height: 64px; border: 2px solid rgba(255, 255, 255, .55); border-radius: 32px; background: rgba(18, 24, 32, .72); color: #fff; font: inherit; font-size: 18px; touch-action: none; } #skyhold.now button, #skyhold button.now { background: #ffd27a; color: #1a1408; border-color: #ffd27a; }'; document.head.appendChild(s); }
  // The blades of grass work out their haze by themselves, so they are told about the fog here.
  grass() { const f = this.g.flora, m = f && f.meadow && f.meadow.mat, a = 'hazeAt(cameraPosition, wp));'; if (!m || m.vertexShader.includes('vH = fogMix')) return; if (m.vertexShader.includes(a)) { m.vertexShader = m.vertexShader.replace(a, a + ' vH = fogMix(vH, cameraPosition, wp);'); m.needsUpdate = true; } else console.warn('grass: no place for the fog'); }
  // Grass and flowers are sown again after something has landed on them.
  bare() { const f = this.g.flora; if (!f) return; f.last.set(1e9, 0, 0); if (f.meadow && f.meadow.solids) f.meadow.again(); }
  // The trees close to a spot.
  trees(x, z, r) { const G = this.g.world.grid, o = [], c = Math.floor(x / 32), d = Math.floor(z / 32); for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) for (const t of G.get((c + i) + ',' + (d + j)) || []) if ((t.x - x) ** 2 + (t.z - z) ** 2 < r * r) o.push(t); return o; }
  // Everything here is put round what was there before, so no old line had to change.
  hooks() {
    // the camera lets less light in under a black sky
    const lk = this.g.look; this.dim = 0; let e = lk.expo; Object.defineProperty(lk, 'expo', { configurable: true, enumerable: true, get: () => e * (1 - (this.out ? this.dim : 0)), set: v => { e = v; } });
    const J = this.J, g = this.g, A = this.air, was = { update: J.update, hide: J.hide, light: A.light, air: A.update, before: J.trial.before };
    J.update = (dt, inp, eye) => { if (!J.bow && !J.cave) J.w.slow = !!(this.fog.slow && J.w.auto); was.update.call(J, dt, inp, eye); if (!J.cave) this.step(dt, eye); };
    J.hide = (...a) => { this.quiet(); return was.hide.apply(J, a); };
    A.update = (dt, day, nights, y, hold, force) => was.air.call(A, dt, day, nights, y, hold, hold ? force : this.force || force);
    A.light = (world, cam, dt, px) => { was.light.call(A, world, cam, dt, px); this.light(world, cam, dt, px); };
    // Rain soaks him, and a dry place helps.
    J.trial.before = w => { was.before.call(J.trial, w); const r = this.thunder.on ? A.rain * (1 - (A.white || 0)) : 0; if (r > .3) { const c = this.thunder.cover(w); w.loss += r * .42 * (1 - c); if (c > .8) w.loss = Math.min(w.loss, -1.2); J.trial.chill = w.loss; } };
  }
  get out() { const m = this.g.mode(); return (m === 'walk' || m === 'rest') && !this.J.cave; }
  // Nothing else is going on.
  get free() { const J = this.J; return !(J.busy || J.gl || J.danger || J.cave || J.chat || J.sat || J.bow || J.reach || J.talking) && this.g.mode() === 'walk'; }
  pending(key) { return !this.g.save.told.includes(key) && !this.J.trip.roam; }
  mark(key) { const t = this.g.save.told; if (!t.includes(key)) { t.push(key); this.J.keep(); } }
  // The camera and everything else gets knocked about. Much less of it when the player asked for calm.
  jolt(k) { this.sh = Math.min(1.4, this.sh + k); }
  shake(dt, eye) { if (this.sh < .003) return; this.sh *= Math.exp(-dt * 2.6); const k = this.sh * (this.g.calm ? .12 : 1), t = this.t, n = (f, p) => Math.sin(t * f + p) * .6 + Math.sin(t * f * 1.73 + p * 2.1) * .4; const a = .05 * k; eye.p.x += n(31, 1) * a; eye.p.y += n(37, 2) * a * 1.3; eye.p.z += n(29, 3) * a; const d = eye.p.distanceTo(eye.t) * .012 * k; eye.t.x += n(23, 4) * d; eye.t.y += n(27, 5) * d; eye.t.z += n(21, 6) * d; }
  get busy() { return this.thunder.on > 0 || this.quake.on > 0 || this.twist.on > 0; }
  // Leaving the walk (a wall, a menu, the title): everything lets go at once.
  quiet() { this.thunder.stop(); if (this.quake.on) this.quake.end(); if (this.twist.on) this.twist.end(); this.force = null; this.sh = 0; const s = this.g.snd; if (s.roar) { s.roar(0); s.deep(0); } }
  after() { this.ask = 20; this.clearDay = this.J.trip.nights; }
  // Once in a while: is this the place and the moment for something?
  plan() { const J = this.J, a = J.along(), k = J.step.trail; this.clearing = [['ev-storm', WHEN.storm], ['ev-quake', WHEN.quake], ['ev-twist', WHEN.twist]].some(([q, l]) => this.pending(q) && l.some(([t, from, to]) => t === k && a.i > from - 17 && a.i <= to)) || this.clearDay === J.trip.nights; const here = l => l.some(([t, from, to]) => t === k && a.i >= from && a.i <= to); if (a.off > 8 || this.busy || !this.free) return; if (this.pending('ev-storm') && here(WHEN.storm) && this.fog.in < .2 && this.g.day < 1.25) { this.thunder.start({ nohit: k !== 1 }); if (k !== 1) this.mark('ev-storm'); } if (this.pending('ev-quake') && here(WHEN.quake) && this.fog.in < .4) this.quake.start(); if (this.pending('ev-twist') && here(WHEN.twist) && this.fog.in < .4 && this.g.day < 1.2) this.twist.start(); }
  step(dt, eye) {
    this.t += dt; const m = this.g.mode(), w = this.J.w; if (m !== 'walk' && m !== 'rest') this.awake = 0; else this.awake = (this.awake || 0) + dt; if (this.px !== undefined && Math.hypot(w.x - this.px, w.z - this.pz) > 25) this.awake = 0; this.px = w.x; this.pz = w.z; const on = this.awake > .3; if (on && !this.was) { this.thunder.sync(); this.quake.sync(); this.twist.sync(); } this.was = on;
    this.fog.update(dt, on); if (on && (this.ask -= dt) < 0) { this.ask = .4; this.plan(); } this.thunder.update(dt, eye); this.thunder.tick(dt); this.felled.update(dt); this.quake.step(dt, eye); this.twist.step(dt, eye); this.shake(dt, eye);
  }
  // Just before a picture is drawn: what the weather does to the light.
  light(world, cam, dt, px) { const on = this.out; if (!on) this.fog.update(dt, false); this.thunder.light(world, cam, dt); const f = this.fog, S = U.uSunCol.value, k = f.k; U.uFogC.value.copy(S); if (k > .004) { const i = U.uFogB.value.w, q = 1 - .8 * i; S.multiplyScalar(q); world.sun.color.multiplyScalar(q); } const gl = U.uGloom.value * .85; if (gl > .004) for (const c of [S, world.sun.color]) { const a = c.isColor ? [c.r, c.g, c.b] : [c.x, c.y, c.z], v = a[0] * .3 + a[1] * .5 + a[2] * .2; [.86, 1, .86].forEach((t, i) => { a[i] += (v * t - a[i]) * gl; }); c.isColor ? c.setRGB(a[0], a[1], a[2]) : c.set(a[0], a[1], a[2]); } this.sea.update(cam, f.top, on ? f.up : 0); }
}
