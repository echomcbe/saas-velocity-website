// The night of the storm: black sky, rain in sheets, lightning far out. k: how much of it there is, 0 to 1.
import * as T from '../../vendor/three.module.js';
import { U } from '../air.js';
import { skyU } from '../clouds.js';
import { Bolt, Downpour } from '../thunder.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), R = Math.random;
export class Gale {
  constructor(J) {
    this.J = J; this.g = J.g; this.k = this.to = 0; this.dry = false; this.next = 4; this.fl = { t: 9, k: 0, d: V(0, 1, 0), two: 0, az: 0 }; this.claps = []; this.C = V(); const A = this.air = J.g.air, light = A.light, update = A.update;
    A.update = (dt, day, nights, y, hold, force) => { this.step(dt); return update.call(A, dt, day, nights, y, hold, this.k > .02 ? { rain: Math.max(this.k, force ? force.rain || 0 : 0), wind: Math.max(.95 * this.k, force ? force.wind || 0 : 0) } : force); };
    A.light = (world, cam, dt, px) => { light.call(A, world, cam, dt, px); this.light(world, cam, dt); };
  }
  // now: at once, for a cut between two pictures.
  set(to, now) { this.to = to; if (now) { this.k = to; const A = this.air; A.rain = to; A.wind = to * .95; A.wet = to; A.mist = 0; skyU.uTow.value.x = to; } }
  build() { if (this.bolt) return; const g = this.g; this.bolt = new Bolt(g.scene); this.pour = new Downpour({ g, J: this.J, air: this.air }); }
  // One flash, and the thunder after it, as late as it is far.
  flash(k = .6, d = 1400, az = null, two = true) { if (this.fl.t < 1.15) return; const c = this.g.calm, cam = this.g.cam, f = V(0, 0, -1).applyQuaternion(cam.quaternion); if (az === null) az = Math.atan2(f.x, f.z) + (R() - .5) * 1.7; const el = .5 + R() * .4; this.fl = { t: 0, k: c ? k * .3 : k, d: V(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)), az, two: !c && two && R() < .6 ? .56 + R() * .12 : 0 }; this.build(); const p = cam.position, to = V(p.x + Math.sin(az) * d, 0, p.z + Math.cos(az) * d); this.bolt.make(to.clone().add(V((R() - .5) * 300, 620 + R() * 260, (R() - .5) * 300)), to, p, 1.4); this.claps.push({ t: d / 340, d }); }
  get glow() { const f = this.fl, one = t => t < 0 ? 0 : Math.min(1, t / .045) * Math.exp(-t * 5.2); return f.k * (one(f.t) + (f.two ? .5 * one(f.t - f.two) : 0)); }
  step(dt) {
    this.k += clamp(this.to - this.k, -dt * .16, dt * .12); this.fl.t += dt; if (this.k > .35 && this.to > .3 && (this.next -= dt) < 0) { this.next = 6 + R() * 9; this.flash(.35 + R() * .45, 900 + R() * 1500); }
    for (const c of this.claps) if ((c.t -= dt) < 0 && !c.done) { c.done = 1; const s = this.g.snd; if (s.out) s.out('thunder', clamp(c.d / 2400, .05, .8), 0, clamp(1.1 - c.d / 1600, .15, 1)); } if (this.claps.length && this.claps[0].done) this.claps.shift();
  }
  light(world, cam, dt) {
    const S = skyU.uTow.value; if (this.k < .004 && S.x < .004) { if (this.bolt) { this.bolt.draw(0); this.pour.k = 0; this.pour.update(dt, cam); } S.x = S.y = 0; return; } this.build(); S.x += (this.k - S.x) * Math.min(1, dt * 1.2); S.w = 0; const q = this.glow; S.y = q; S.z = this.fl.az; this.bolt.draw(q); this.pour.k += ((this.dry ? 0 : this.k * .8) - this.pour.k) * Math.min(1, dt * .8); if (this.dry) this.pour.k = 0; this.pour.update(dt, cam); if (this.dry) this.air.m.visible = false;
    const C = U.uSunCol.value, d = 1 - .55 * S.x; C.multiplyScalar(d); world.sun.color.multiplyScalar(d); const deep = this.deep || 0; U.uGain.value.multiplyScalar(1 - .5 * S.x - .26 * deep * S.x); U.uAmb.value *= 1 - .52 * deep * S.x; if (q > .012) { U.uSun.value.copy(this.fl.d); U.uSunEl.value = 50; C.copy(this.C.set(.72, .84, 1.25)).multiplyScalar(q * 4.6); world.sun.color.setRGB(C.x, C.y, C.z); }
  }
}
