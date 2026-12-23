// The big weather and what the ground does: who comes when, so that no two of them ever meet, and none of them meets the bear, the wolves, the raft or the cave.
import * as T from '../vendor/three.module.js';
import { U } from './air.js';
import './sky-sound.js';
import { cloudSky, CloudSea, skyU } from './clouds.js';
import { FogDay } from './fogday.js';
import W from './words-sky.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
export class Skies {
  constructor(J) { this.J = J; const g = this.g = J.g; this.air = g.air; this.t = 0; cloudSky(g.world); this.grass(); this.sea = new CloudSea(g.scene, g.world); this.fog = new FogDay(this); this.acts = []; this.hooks(); }
  // The blades of grass work out their haze by themselves, so they are told about the fog here.
  grass() { const f = this.g.flora, m = f && f.meadow && f.meadow.mat, a = 'hazeAt(cameraPosition, wp));'; if (!m || m.vertexShader.includes('vH = fogMix')) return; if (m.vertexShader.includes(a)) { m.vertexShader = m.vertexShader.replace(a, a + ' vH = fogMix(vH, cameraPosition, wp);'); m.needsUpdate = true; } else console.warn('grass: no place for the fog'); }
  // The trees close to a spot.
  trees(x, z, r) { const G = this.g.world.grid, o = [], c = Math.floor(x / 32), d = Math.floor(z / 32); for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) for (const t of G.get((c + i) + ',' + (d + j)) || []) if ((t.x - x) ** 2 + (t.z - z) ** 2 < r * r) o.push(t); return o; }
  // Everything here is put round what was there before, so no old line had to change.
  hooks() {
    const J = this.J, g = this.g, A = this.air, was = { update: J.update, hide: J.hide, light: A.light };
    J.update = (dt, inp, eye) => { if (!J.bow && !J.cave) J.w.slow = !!(this.fog.slow && J.w.auto); was.update.call(J, dt, inp, eye); if (!J.cave) this.step(dt, eye); };
    A.light = (world, cam, dt, px) => { was.light.call(A, world, cam, dt, px); this.light(world, cam, dt, px); };
  }
  get out() { const m = this.g.mode(); return (m === 'walk' || m === 'rest') && !this.J.cave; }
  // Nothing else is going on.
  get free() { const J = this.J; return !(J.busy || J.gl || J.danger || J.cave || J.chat || J.sat || J.bow || J.reach || J.talking) && this.g.mode() === 'walk'; }
  step(dt, eye) { this.t += dt; const m = this.g.mode(), w = this.J.w; if (m !== 'walk' && m !== 'rest') this.awake = 0; else this.awake = (this.awake || 0) + dt; if (this.px !== undefined && Math.hypot(w.x - this.px, w.z - this.pz) > 25) this.awake = 0; this.px = w.x; this.pz = w.z; this.fog.update(dt, this.awake > .3); }
  // Just before a picture is drawn: what the weather does to the light.
  light(world, cam, dt, px) { const on = this.out; if (!on) this.fog.update(dt, false); const f = this.fog, S = U.uSunCol.value, k = f.k; U.uFogC.value.copy(S); if (k > .004) { const i = U.uFogB.value.w, q = 1 - .8 * i; S.multiplyScalar(q); world.sun.color.multiplyScalar(q); } this.sea.update(cam, f.top, on ? f.up : 0); }
}
