// The people you meet at the fires: who they are, what they say, what they trade, and how they sit and move.
import W from './words.js';
import * as T from '../vendor/three.module.js';
import { Hero } from './hero.js';
import { sit } from './scenes.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), ease = (a, b, k) => a + (b - a) * k;
// story: read one part at a time. wares: gear for things you found, cheaper once you know them. swaps: can be done again and again.
export const PEOPLE = {
  marta: { camp: 'harbour', buys: [[{ fish: 1 }, 3], [{ acorn: 4 }, 2]], sells: [[{ wood: 3 }, 2]], tall: 1.63, look: .1, gift: 'rod', wares: [['bow', { glass: 4, wood: 3 }, { glass: 3, wood: 2 }]], swaps: [[{ glass: 1 }, { wood: 2 }], [{ fish: 2 }, { glass: 3 }]] },
  pip: { camp: 'shorecamp', buys: [[{ acorn: 3 }, 3], [{ feather: 1 }, 2]], sells: [[{ peg: 1 }, 4], [{ glass: 1 }, 2]], seat: 1, tall: 1.38, wares: [['lantern', { feather: 3, glass: 2 }, { feather: 2, glass: 1 }]], swaps: [[{ feather: 1 }, { glass: 2 }], [{ berry: 3 }, { feather: 2 }]] },
  ona: { camp: 'tea', buys: [[{ rowan: 2 }, 3], [{ mush: 3 }, 4]], sells: [[{ mush: 3 }, 5]], tall: 1.46, wares: [['flask', { berry: 5, wood: 2 }, { berry: 3, wood: 1 }], ['chalk', { feather: 4, glass: 2 }, { feather: 3, glass: 1 }]], swaps: [[{ wood: 2 }, { mush: 3 }], [{ glass: 2 }, { berry: 5 }]] },
  ilse: { camp: 'ferncamp', buys: [[{ rowan: 2 }, 4], [{ feather: 2 }, 4]], sells: [[{ peg: 1 }, 4], [{ berry: 5 }, 4]], seat: 0, tall: 1.64, wares: [['ribbon', { feather: 3, berry: 3 }, { feather: 2, berry: 2 }], ['gloves', { feather: 5, wood: 3 }, { feather: 3, wood: 2 }]], swaps: [[{ berry: 4 }, { feather: 3 }], [{ mush: 3 }, { glass: 2 }]] },
  bram: { camp: 'highcamp', buys: [[{ quartz: 1 }, 3], [{ meat: 1 }, 8]], sells: [[{ wood: 4 }, 2]], seat: 1, tall: 1.84, wares: [['spikes', { quartz: 3, wood: 3 }, { quartz: 2, wood: 2 }]], swaps: [[{ quartz: 1 }, { wood: 3 }], [{ meat: 1 }, { quartz: 3 }]] },
  jonas: { camp: 'hut', buys: [[{ meat: 1 }, 8], [{ acorn: 5 }, 4]], sells: [[{ peg: 1 }, 5], [{ quartz: 1 }, 4]], tall: 1.77, gave: 'axe', wares: [['gloves', { feather: 4, quartz: 2 }, { feather: 2, quartz: 1 }]], swaps: [[{ wood: 3 }, { quartz: 2 }], [{ mush: 2 }, { berry: 4 }]] },
};
for (const k in PEOPLE) Object.assign(PEOPLE[k], W.PEOPLE[k]);
export const CREDITS = 'People made with MakeHuman and MPFB. Clothes and hair in the public domain by Margaret Toigo, Cortu, RehmanPolanski, WDG, jujube, kwnet_at and the MakeHuman team. Used under CC BY 4.0, with colours changed: jumpers and jacket by Mindfront, beanie and flat cap by Elvaerwyn. Deer, hare and fish by \u010cestm\u00edr Dammer (CC0). Rocks, trees, plants, skies and tools from Poly Haven (CC0).';
const mI = new T.Matrix4(), up = V(0, 1, 0), q = new T.Quaternion();
class Person {
  constructor(id, glb, scene) { const P = PEOPLE[id]; this.id = id; this.P = P; this.s = P.tall / 1.72; glb.scene.scale.multiplyScalar(1 / this.s); glb.scene.updateMatrixWorld(true); this.hero = new Hero(glb, { plain: true }); this.g = new T.Group(); this.g.matrixAutoUpdate = false; this.g.add(this.hero.root); scene.add(this.g); this.t = Math.random() * 50; this.look = V(0, 0, 1); this.talk = 0; this.posed = 0; }
  at(p, yaw, seat, ground) { this.p = p; this.yaw = yaw; this.seat = seat; this.ground = ground; this.M = new T.Matrix4().compose(p, q.setFromAxisAngle(up, yaw), V(this.s, this.s, this.s)); this.I = this.M.clone().invert(); }
  // eye: who they look at, or null
  update(dt, eye, saying) { this.t += dt; this.talk = ease(this.talk, saying ? 1 : 0, 1 - Math.exp(-dt * 4)); const t = this.t, w = eye ? eye.clone().applyMatrix4(this.I).sub(V(0, 1.15, .1)) : V(Math.sin(t * .21) * .35, -.12 + Math.sin(t * .13) * .1, 1); w.normalize(); if (w.z < .15) w.set(Math.sign(w.x) * .85, w.y * .5, .5).normalize(); this.look.lerp(w, 1 - Math.exp(-dt * 3)); this.g.matrix.identity(); this.g.matrixWorld.identity(); const g = (x, z) => { const a = V(x, 0, z).applyMatrix4(this.M); return (this.ground(a.x, a.z) - this.p.y) / this.s; }; sit(this.hero, V(0, this.seat / this.s, 0), 0, t, g, false, { look: this.look, talk: this.talk }); this.g.matrix.copy(this.M); this.g.matrixWorldNeedsUpdate = true; this.g.updateMatrixWorld(true); }
  face() { return this.hero.B.Head.getWorldPosition(V()).add(V(0, .07 * this.s, 0)); }
}
export class Folk {
  constructor(scene, village, land) { this.scene = scene; this.v = village; this.land = land; this.all = {}; this.wait = {}; }
  // Each person is fetched when you come near, so the start of the game stays quick.
  async fetch(id, loader) { if (this.wait[id]) return this.wait[id]; return this.wait[id] = (async () => { try { const g = await loader.loadAsync('./assets/folk/' + id + '.glb'), p = new Person(id, g, this.scene), s = this.v.seatOf(id, PEOPLE[id]); p.at(V(s.x, this.land.at(s.x, s.z), s.z), s.yaw, s.h, (x, z) => this.land.at(x, z)); this.all[id] = p; p.update(.1, null); return p; } catch (e) { console.warn('person', id, e); delete this.wait[id]; return null; } })(); }
  update(dt, at, loader, who) { for (const id in PEOPLE) { const s = this.v.seatOf(id, PEOPLE[id]), d = Math.hypot(s.x - at.x, s.z - at.z), p = this.all[id]; if (!p) { if (d < 230 && loader) this.fetch(id, loader); continue; } p.g.visible = d < 260; if (d > 90 || !p.g.visible) continue; if (d > 40 && (p.posed += dt) < .2) continue; const e = d < 7 ? at.clone().add(V(0, 1.55, 0)) : null; p.update(d > 40 ? .2 : dt, e, who === id); p.posed = 0; } }
  show(on) { for (const p of Object.values(this.all)) p.g.visible = on && p.g.visible; }
}
