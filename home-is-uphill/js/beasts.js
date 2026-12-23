// Furry animals that walk, trot, look round and run: one actor used by the foxes, squirrels, wolves, the bear and the goats.
import * as T from '../vendor/three.module.js';
import { clone } from '../vendor/SkeletonUtils.js';
import { furry, thin } from './fur.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), turnTo = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a));
// k: size for the fur. walk, run: how far the feet carry it in a second at normal speed. half: half its length.
export const BEAST = { wolf: { k: 1, walk: 1.5, run: 8.4, half: .42 }, fox: { k: .5, walk: .8, run: 4.6, half: .22 }, bear: { k: 1.5, walk: 1.5, run: 7.6, half: .6 }, goat: { k: 1, walk: 1.1, run: 6, half: .35 }, squirrel: { k: .19, walk: .5, run: 2.1, half: .08 }, reckon: { k: 1.25, walk: 1, run: 1, half: .2, comb: 1 } };
const LEFT = new T.Vector3(0, 0, 1), lib = {};
export function fetchBeast(loader, kind, layers = 12) { return lib[kind] || (lib[kind] = loader.loadAsync('./assets/animals/' + kind + '.glb').then(g => { let src = null; g.scene.traverse(o => { if (o.isSkinnedMesh) src = o; }); const fur = furry(src, { n: layers, k: BEAST[kind].k, key: BEAST[kind].comb ? 'c' : '', comb: BEAST[kind].comb }); return { kind, scene: g.scene, dep: fur.customDepthMaterial, clips: g.animations }; }).catch(e => { console.warn('animal', kind, e); delete lib[kind]; return null; })); }
export class Beast {
  constructor(L, scene) {
    this.kind = L.kind; this.K = BEAST[L.kind]; this.g = new T.Group(); this.g.rotation.order = 'YXZ'; this.body = clone(L.scene); this.g.add(this.body); scene.add(this.g); this.x = this.y = this.z = this.yaw = this.v = this.pitch = 0; this.far = 0; this.t = Math.random() * 9; this.bones = {}; this.body.traverse(o => { if (o.isBone) this.bones[o.name] = o; if (o.isSkinnedMesh) { this.mesh = o; o.frustumCulled = false; o.castShadow = o.receiveShadow = true; o.customDepthMaterial = L.dep; o.onBeforeShadow = () => thin(o, true); o.onBeforeRender = () => thin(o, this.far > 26 * this.K.k + 8); } }); this.m = new T.AnimationMixer(this.body); this.A = {}; for (const c of L.clips) this.A[c.name] = this.m.clipAction(c); this.now = null; this.free = true; const J = this.bones.Jaw; if (J) { this.jr = J.quaternion.clone(); this.jq = new T.Quaternion(); this.jaw = 0; } if (this.A.idle) this.go('idle', 0);
  }
  // free: the legs pick walking or running from the speed. once: play to the end and stay there.
  go(n, fade = .2, once = false) { const a = this.A[n]; if (!a) return; if (this.now === a && !once) return; a.reset(); a.setLoop(once ? T.LoopOnce : T.LoopRepeat); a.clampWhenFinished = once; a.timeScale = 1; if (this.now && this.now !== a && fade) { this.now.fadeOut(fade); a.fadeIn(fade); } else if (this.now && this.now !== a) this.now.stop(); a.play(); this.now = a; this.clip = n; }
  play(n, once, fade) { this.free = false; this.go(n, fade, once); }
  gait() { if (!this.free) return; const K = this.K, v = this.v, n = v < .08 ? (this.rest || 'idle') : v < K.walk * 1.9 ? 'walk' : 'run'; this.go(n, .18); if (n === 'walk') this.now.timeScale = clamp(v / K.walk, .4, 2.2); if (n === 'run') this.now.timeScale = clamp(v / K.run, .55, 1.6); }
  at(x, z, yaw = this.yaw) { this.x = x; this.z = z; this.yaw = yaw; }
  // Go towards a point, turning at a natural rate. Returns how far away it still is.
  to(dt, x, z, speed, turn = 5) { const dx = x - this.x, dz = z - this.z, d = Math.hypot(dx, dz); if (d < .05) { this.v = 0; return 0; } const w = turnTo(this.yaw, Math.atan2(dx, dz)); this.yaw += clamp(w, -dt * turn, dt * turn); const want = speed * (Math.abs(w) > 1.2 ? .35 : 1); this.v += clamp(want - this.v, -dt * 14, dt * 9); const l = Math.min(d, this.v * dt); this.x += Math.sin(this.yaw) * l; this.z += Math.cos(this.yaw) * l; return d - l; }
  face(dt, x, z, turn = 4) { const w = turnTo(this.yaw, Math.atan2(x - this.x, z - this.z)); this.yaw += clamp(w, -dt * turn, dt * turn); return Math.abs(w); }
  stop(dt) { this.v = Math.max(0, this.v - dt * 12); }
  set(dt, ground, eye) { this.t += dt; const h = this.K.half, s = Math.sin(this.yaw), c = Math.cos(this.yaw), a = ground(this.x + s * h, this.z + c * h), b = ground(this.x - s * h, this.z - c * h); this.y = (a + b) / 2 * .5 + ground(this.x, this.z) * .5; const p = clamp(-Math.atan2(a - b, h * 2), -.9, .9); this.pitch += (p - this.pitch) * Math.min(1, dt * 9); this.g.position.set(this.x, this.y + (this.lift || 0), this.z); this.g.rotation.set(this.pitch, this.yaw, 0); this.gait(); this.m.update(dt); this.mouth(dt); if (eye) this.far = Math.hypot(eye.x - this.x, eye.y - this.y, eye.z - this.z); }
  // The mouth: a little open when running, wide when it roars or bites.
  mouth(dt) { if (!this.jr) return; const t = this.t, c = this.clip, w = this.bite !== undefined ? this.bite : c === 'rear' ? .85 + Math.sin(t * 31) * .06 : c === 'snap' ? .35 + .65 * Math.abs(Math.sin(t * 8)) : c === 'howl' ? .4 : c === 'run' ? .42 + .14 * Math.sin(t * 13) : .05; this.jaw += (w - this.jaw) * Math.min(1, dt * 14); this.bones.Jaw.quaternion.copy(this.jr).multiply(this.jq.setFromAxisAngle(LEFT, this.jaw * (this.kind === 'bear' ? .62 : .58))); }
  show(on) { this.g.visible = on; }
  remove() { this.g.removeFromParent(); this.m.stopAllAction(); }
}
