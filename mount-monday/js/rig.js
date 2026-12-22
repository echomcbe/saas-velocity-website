// The camera: follows the path around the mountain by itself, lets you look around, and turns every big fall into a scene.
import * as T from '../vendor/three.module.js';
import { drop, away } from './sim.js'; import { CORE } from './level.js';
const { sin, cos, min, max, abs, exp, PI, atan2, hypot } = Math, V3 = T.Vector3, wrap = a => atan2(sin(a), cos(a)), dmp = (a, b, k, dt) => a + (b - a) * (1 - exp(-k * dt)), near = [];
export class Rig {
  constructor(cam, world) { this.cam = cam; this.w = world; this.yaw = 0; this.pitch = .3; this.dist = 6.6; this.d = 6.6; this.eye = new V3(); this.look = new V3(); this.pos = new V3(); this.aim = new V3(); this.free = 0; this.fall = 0; this.shake = 0; this.t = 0; this.zoom = 0; this.fov = 58; this.mix = 1; this.fromP = new V3(); this.fromA = new V3(); this.fromF = 58; this.calm = false; this.kick = 0; }
  static home(p) { return atan2(p[0], p[2]) + PI / 2 + .3; }
  snap(p) { this.yaw = Rig.home(p.p); this.pitch = .3; this.free = 0; this.fall = 0; this.look.set(p.p[0], p.p[1] + 1.25, p.p[2]); this.d = this.dist; this.mix = 1; this.place(p, 0); this.pos.copy(this.eye); this.aim.copy(this.look); }
  blend() { this.fromP.copy(this.cam.position); this.cam.getWorldDirection(this.fromA).multiplyScalar(6).add(this.cam.position); this.fromF = this.cam.fov; this.mix = 0; }
  bump(k) { this.shake = min(1, max(this.shake, this.calm ? k * .3 : k)); }
  place() { const c = cos(this.pitch); this.eye.set(this.look.x - sin(this.yaw) * c * this.d, this.look.y + sin(this.pitch) * this.d, this.look.z - cos(this.yaw) * c * this.d); }
  follow(dt, p, inp, tall) {
    this.t += dt; const P = p.p, home = Rig.home(P); this.dist = max(3.4, min(11, (tall ? 8.4 : 6.7) + this.zoom)); if (inp.zoom) { this.zoom = max(-3, min(3.5, this.zoom + inp.zoom)); inp.zoom = 0; }
    if (abs(inp.dx) + abs(inp.dy) > .0004) { this.yaw -= inp.dx; this.pitch = max(-.55, min(1.25, this.pitch + inp.dy * (inp.flip ? -1 : 1))); this.free = 2.6; inp.dx = inp.dy = 0; } else if (p.speed > 1 || this.free <= 0) this.free = max(0, this.free - dt);
    if (this.free <= 0 && p.speed > .6) { const k = 1.9 * min(1, p.speed / 5); this.yaw += wrap(home - this.yaw) * (1 - exp(-k * dt)); this.pitch = dmp(this.pitch, .3 + max(-.12, min(.32, -p.v[1] * .012)), 1.4, dt); }
    const L = this.look, lead = .1; L.x = dmp(L.x, P[0] + p.v[0] * lead, 13, dt); L.z = dmp(L.z, P[2] + p.v[2] * lead, 13, dt); const ty = P[1] + 1.25 + (tall ? .5 : .15), gap = abs(ty - L.y); L.y = dmp(L.y, ty, p.ground || p.mode === 'climb' ? 9 : gap > 2.2 ? 12 : 4.5, dt); if (P[1] + .4 < L.y - 3) L.y = P[1] + 3.4;
    // keep solid things out from between the eye and the climber
    this.d = this.d || this.dist; { const c = cos(this.pitch), dx = -sin(this.yaw) * c, dy = sin(this.pitch), dz = -cos(this.yaw) * c; let ok = this.dist; for (let s = 1; s <= 10; s++) { const q = this.dist * s / 10, x = L.x + dx * q, y = L.y + dy * q, z = L.z + dz * q; let hit = hypot(x, z) < CORE(y) + 1.5; if (!hit) { this.w.near(x, y - .4, y + .4, z, near); for (const sh of near) if (away(sh, x, y, z) < .3) { hit = true; break; } } if (hit) { ok = max(1.5, this.dist * (s - 1) / 10); break; } } this.d = ok < this.d ? dmp(this.d, ok, 16, dt) : dmp(this.d, ok, 2.6, dt); }
    this.place(); let fov = tall ? 66 : 58; fov += min(9, max(0, p.speed - 7)) * .8; this.pos.copy(this.eye); this.aim.copy(L);
    if (this.fall > 0) {       // hang back and watch the drop, then dive after it
      this.fall += dt; const f = this.fall, a = atan2(P[0], P[2]), k = min(1, f / .5), R = hypot(P[0], P[2]), o = new V3(sin(a - .16) * (R + 7.5), P[1] + 5.2 + max(0, 1.2 - f) * 2, cos(a - .16) * (R + 7.5)); this.dive.lerp(o, 1 - exp(-(f < .9 ? 1.2 : 5.5) * dt)); if (this.dive.y > P[1] + 15) this.dive.y = P[1] + 15; this.pos.copy(this.dive); this.aim.set(P[0], P[1] + .8, P[2]); fov += 10 * k; this.look.set(P[0], P[1] + 1.4, P[2]); this.yaw = home; this.d = this.dist; }
    this.apply(dt, fov);
  }
  drop() { if (this.fall > 0) return; this.fall = .001; this.dive = this.cam.position.clone(); }
  landed() { if (this.fall > 0) { this.fall = 0; this.blend(); this.place(); } }
  apply(dt, fov) { if (this.mix < 1) { this.mix = min(1, this.mix + dt / .7); const k = this.mix * this.mix * (3 - 2 * this.mix); this.pos.lerpVectors(this.fromP, this.pos, k); this.aim.lerpVectors(this.fromA, this.aim, k); fov = this.fromF + (fov - this.fromF) * k; } this.shake = max(0, this.shake - dt * 1.5); const s = this.shake * this.shake * .5, t = this.t * 34; this.cam.position.set(this.pos.x + sin(t) * s, this.pos.y + sin(t * 1.3 + 1) * s, this.pos.z + sin(t * .9 + 2) * s); this.cam.lookAt(this.aim.x + sin(t * 1.1) * s * .6, this.aim.y + sin(t * .8) * s * .6, this.aim.z); this.fov = this.mix < 1 ? fov : dmp(this.fov, fov, 7, dt); this.set(this.fov); }
  set(f) { if (abs(this.cam.fov - f) > .01) { this.cam.fov = f; this.cam.updateProjectionMatrix(); } }
}
