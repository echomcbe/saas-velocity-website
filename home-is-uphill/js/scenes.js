// Quiet poses for the story scenes: standing, sitting with the letter. And the little tin box.
import * as T from '../vendor/three.module.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), m4 = new T.Matrix4();
const face = (u, f) => { const g = f.clone().addScaledVector(u, -f.dot(u)).normalize(), s = V().crossVectors(u, g); return new T.Quaternion().setFromRotationMatrix(m4.makeBasis(s, u, g)); };
const turn = yaw => { const f = V(Math.sin(yaw), 0, Math.cos(yaw)); return { f, r: V(-f.z, 0, f.x), u: V(0, 1, 0) }; };
// p: a point on the ground. t: seconds, for breathing. ground(x, z): how high the ground is there.
export function stand(hero, p, yaw, t, ground, look = 0, o = {}) {
  const { f, r, u } = turn(yaw), b = Math.sin(t * 1.4) * .008, sway = Math.sin(t * .5) * .02; const hip = p.clone().addScaledVector(r, sway).add(V(0, .9 + b * .4, 0)), up = u.clone().addScaledVector(r, -sway * .8).addScaledVector(f, .03).normalize();
  const feet = [0, 1].map(i => { const s = i ? 1 : -1, q = p.clone().addScaledVector(r, s * .13).addScaledVector(f, s * .04); q.y = ground(q.x, q.z) + .01; return { p: q, toe: f.clone().addScaledVector(r, s * .22).normalize(), up: u, pole: f.clone().addScaledVector(r, s * .1) }; }); hip.y = Math.min(feet[0].p.y, feet[1].p.y) + .9 + b * .4;
  const hands = [0, 1].map(i => { const s = i ? 1 : -1, q = hip.clone().addScaledVector(r, s * .29).addScaledVector(f, .07 + s * sway * .5).add(V(0, -.2 + b, 0)); return { p: q, dir: V(0, -1, 0).addScaledVector(f, .15).normalize(), palm: r.clone().multiplyScalar(-s), pole: f.clone().multiplyScalar(-1).addScaledVector(r, s * .5), curl: .35, grip: .5, shrug: 0 }; });
  if (o.hands) o.hands(hands);
  hero.pose({ hip, hipQ: face(up, f), chestQ: face(up.clone().addScaledVector(f, .02 + b).normalize(), f), head: o.look ? o.look : f.clone().addScaledVector(r, Math.sin(t * .27) * .25 + look).add(V(0, .06 + Math.sin(t * .19) * .06, 0)), hands, feet });
}
export function sit(hero, p, yaw, t, ground, letter, o = {}) {
  const { f, r, u } = turn(yaw), b = Math.sin(t * 1.3) * .008, hip = p.clone().add(V(0, .14, 0)), up = u.clone().addScaledVector(f, letter ? .3 : .16 + b).normalize();
  const feet = [0, 1].map(i => { const s = i ? 1 : -1, q = p.clone().addScaledVector(f, .52 + s * .09).addScaledVector(r, s * .16); q.y = Math.min(p.y + .02, Math.max(p.y - .45, ground(q.x, q.z) + .02)); return { p: q, toe: f.clone().addScaledVector(r, s * .15).normalize(), up: u, pole: u.clone().addScaledVector(f, .4).addScaledVector(r, s * .18) }; });
  const hands = [0, 1].map(i => { const s = i ? 1 : -1, q = letter ? p.clone().addScaledVector(f, .4).addScaledVector(r, s * .12).add(V(0, .56 + b, 0)) : p.clone().addScaledVector(f, .47 + s * .04).addScaledVector(r, s * .1).add(V(0, .36 + b, 0)); return { p: q, dir: (letter ? f.clone().addScaledVector(r, -s * .5).add(V(0, .35, 0)) : f.clone().addScaledVector(r, -s * .55).add(V(0, -.35, 0))).normalize(), palm: letter ? r.clone().multiplyScalar(-s).add(V(0, .5, 0)) : V(0, -1, 0), pole: r.clone().multiplyScalar(s * .45).add(V(0, -1, 0)), curl: letter ? .7 : .4, grip: .7, shrug: 0 }; });
  if (o.talk > .01) { const k = o.talk, a = Math.sin(t * 2.3) * .5 + Math.sin(t * 3.7) * .5, h = hands[1]; h.p.addScaledVector(f, -.06 * k).addScaledVector(r, (.12 + a * .05) * k).add(V(0, (.2 + Math.sin(t * 2.9) * .06) * k, 0)); h.dir.lerp(f.clone().addScaledVector(r, .25 + a * .3).add(V(0, .55, 0)), k * .8).normalize(); h.palm.lerp(V(0, .9, 0).addScaledVector(r, -.6), k * .8); up.addScaledVector(r, a * .02 * k).normalize(); }
  const hipQ = face(u.clone().addScaledVector(f, -.12).normalize(), f), chestQ = face(up, f); if (o.hands) o.hands(hands, { hip, f, r, u, t, k: 1, P: { hip, hipQ, chestQ } }); hero.pose({ hip, hipQ, chestQ, head: o.look ? o.look : letter ? f.clone().add(V(0, -.55, 0)) : f.clone().addScaledVector(r, Math.sin(t * .23) * .22).add(V(0, .05, 0)), hands, feet });
}
export class Props { // the tin box and one page
  constructor(scene) { this.g = new T.Group(); scene.add(this.g); const tin = new T.MeshStandardMaterial({ color: 0x4a6a5c, metalness: .7, roughness: .5 }), b = new T.Mesh(new T.BoxGeometry(.26, .09, .18), tin), l = new T.Mesh(new T.BoxGeometry(.27, .03, .19), tin); b.position.y = .045; l.position.set(0, .1, -.1); l.rotation.x = -1.25; this.lid = l; this.g.add(b, l); this.page = new T.Mesh(new T.PlaneGeometry(.21, .29), new T.MeshStandardMaterial({ color: 0xe9dcc0, roughness: .95, side: T.DoubleSide })); scene.add(this.page); for (const m of [b, l, this.page]) m.castShadow = true; this.show(false); }
  show(on, letter) { this.g.visible = on; this.page.visible = on && !!letter; }
  open(on) { this.lid.position.set(0, on ? .13 : .1, on ? -.1 : 0); this.lid.rotation.x = on ? -1.25 : 0; }
  put(p, yaw, ground) { const f = V(Math.sin(yaw), 0, Math.cos(yaw)), r = V(-f.z, 0, f.x), q = p.clone().addScaledVector(r, .55).addScaledVector(f, .1); q.y = ground(q.x, q.z) + .01; this.g.position.copy(q); this.g.rotation.y = yaw + .3; this.page.position.copy(p).addScaledVector(f, .46).add(V(0, .6, 0)); this.page.rotation.set(0, yaw, 0); this.page.rotateX(-.75); }
}
