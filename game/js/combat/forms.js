// The forms of a mythical being are one body in several poses: Aeonyx asleep in his horns (circle), risen (twelve, as he is built) and with open blades (whole); Twelvane folded, open and lifted.
// The numbers live in data/motion.json, creatures.<id>: forms.<name> {add: bone -> [pitch, yaw, roll], lid, light} and opening {order, first, every, each, over, body, lid, light, secs}. Without them a body simply keeps its pose.
// They are turned into the bones after the animator has written its pose, parents before children, so every motion of the animator stays alive underneath.
import * as THREE from 'three';
import { clamp, smooth } from '../util.js';

const E = new THREE.Euler(), R = new THREE.Quaternion(), I = new THREE.Quaternion(), ID = new THREE.Quaternion(), ZERO = [0, 0, 0], NONE = { add: {}, lid: 0, light: 1 };
const part = (t, a) => smooth(a[0], a[1], t);

export class Forms {
  /** opened(i): called once for each part named part<i> at the moment it begins to open. */
  constructor(opened, first = 'circle') { this.opened = opened; this.from = first; this.to = first; this.t = 0; this.time = 0; this.k = 1; this.list = null; this.mats = null; this.open = null; this.lid = 0; this.light = 1; }
  /** A new model (another step of detail) has come: find its bones again. */
  bind(view) {
    this.view = view; const M = view?.info?.motion; this.data = M?.forms ? M : null; this.list = null; this.mats = null; if (!this.data || !view.bone) return; const F = this.data.forms, want = new Set(); for (const f in F) for (const n in F[f].add) want.add(n);
    const top = view.root || null, seen = new Map(), L = []; const walk = (o) => { if (!o || o === top || o === view.c?.body || !o.isObject3D || o.isScene) return -1; if (seen.has(o)) return seen.get(o); const up = walk(o.parent), n = { o, up, name: null, D: new THREE.Quaternion(), base: new THREE.Quaternion(), out: new THREE.Quaternion(9, 9, 9, 9) }; L.push(n); seen.set(o, L.length - 1); return L.length - 1; };
    for (const n of want) { const b = view.bone(n); if (b) { const q = L[walk(b)], f = /^part(\d+)$/.exec(n); q.name = n; q.place = f && this.data.opening ? this.data.opening.order.indexOf(+f[1]) : -1; } } this.list = L; this.mats = (view.info.materials || []).filter((m) => m.emissiveIntensity !== undefined).map((m) => ({ m, k: m.emissiveIntensity }));
  }
  /** Glide into another form. */
  go(name, time = 2) { if (this.to === name && !this.open) return; this.from = this.to; this.to = name; this.t = 0; this.time = time; this.open = null; }
  get real() { return !!(this.data && this.list?.length); }
  /** The parts open one after the other, then the head rises and the eyes open. */
  unfold(time) { this.from = this.to; this.to = 'twelve'; this.t = 0; this.time = time; const O = this.data?.opening; this.open = O ? { O, speed: O.secs / time, n: 0 } : null; }
  value(n, i) {
    const F = this.data.forms, name = n.name, a = (F[this.from] || NONE).add[name] || ZERO, b = (F[this.to] || NONE).add[name] || ZERO, O = this.open; if (!O) return a[i] + (b[i] - a[i]) * this.k; const t = this.t * O.speed;
    if (n.place < 0) return a[i] + (b[i] - a[i]) * part(t, O.O.body); const u = clamp((t - O.O.first - n.place * O.O.every) / O.O.each), e = u * u * (3 - 2 * u), v = a[i] + (b[i] - a[i]) * e; return a[i] ? v - Math.sign(a[i]) * O.O.over * Math.sin(u * Math.PI) * u : v;
  }
  update(dt) {
    if (!this.data || !this.list) return; this.t += dt; this.k = this.time > 0 ? smooth(0, this.time, this.t) : 1; const F = this.data.forms, a = F[this.from] || NONE, b = F[this.to] || NONE, O = this.open; let kl = this.k, kg = this.k;
    if (O) { const t = this.t * O.speed; kl = part(t, O.O.lid); kg = part(t, O.O.light); while (O.n < O.O.order.length && t >= O.O.first + O.n * O.O.every) this.opened?.(O.O.order[O.n++], O.n); if (this.t >= this.time) { this.open = null; this.from = this.to; } }
    this.lid = (a.lid || 0) + ((b.lid || 0) - (a.lid || 0)) * kl; this.light = (a.light ?? 1) + ((b.light ?? 1) - (a.light ?? 1)) * kg; if (this.view.anim) this.view.anim.lidMin = this.lid; for (const q of this.mats) q.m.emissiveIntensity = q.k * this.light;
    if (!O && this.to === 'twelve' && this.k >= 1) return; // as it is built: nothing to add
    for (const n of this.list) {
      const q = n.o.quaternion, P = n.up < 0 ? ID : this.list[n.up].D; if (!n.name) { n.D.multiplyQuaternions(P, q); continue; }
      if (q.x === n.out.x && q.y === n.out.y && q.z === n.out.z && q.w === n.out.w) q.copy(n.base); else n.base.copy(q); // the animator rested this frame: start again from its last pose, never add twice
      const x = this.value(n, 0), y = this.value(n, 1), z = this.value(n, 2); n.D.multiplyQuaternions(P, q); if (x || y || z) { n.D.premultiply(R.setFromEuler(E.set(x, y, z, 'ZYX'))); q.copy(I.copy(P).invert()).multiply(n.D).normalize(); } n.out.copy(q);
    }
  }
  /** Back to the body as it is built. */
  dispose() { if (this.view?.anim) this.view.anim.lidMin = undefined; for (const q of this.mats || []) q.m.emissiveIntensity = q.k; this.list = this.mats = this.data = null; }
}
