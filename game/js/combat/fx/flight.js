// Bodies of things that fly, roll or wander: made of the class's own matter, moved by whoever owns them.
import * as THREE from 'three';
import { climb, solid } from './extras.js';
const V = () => new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), a = V(), b = V(), c = V(), LONG = 30;

const LOOK = {
  shard: (f, k, p, s, P, S) => k.body_(f, p, s, P, S, true),
  orb: (f, k, p, s, P, S) => { k.body_(f, p, s * 1.15, P, S, true); hoop(f, k, P, p, 0.55 * s, 2.2); },
  /** a thrown cut: a crescent lying across the way it flies */
  blade(f, k, p, s, P, S) { const Z = f.strands, side = V(), mk = (Q, r, w, back, roll) => { const i = Z.arc({ ...Q, taper: 4, grow: 0, tail: 1 }, p.pos, UP, UP, r, w, 0.25, 2.9, LONG), g = Z.pool.gen[i]; const put = () => { side.crossVectors(UP, p.dir).normalize().multiplyScalar(Math.cos(roll)); side.y += Math.sin(roll); a.copy(p.pos).addScaledVector(p.dir, -back); Z.moveArc(i, g, a, side, p.dir); }; put(); P.push({ move: put, kill: () => Z.finish(i, g, 0.14) }); }; const q = (Math.random() - 0.5) * 0.7; mk(k.line, 1.25 * s, 0.7 * s, 0.75 * s, q); mk(k.line2, 1.38 * s, 0.14 * s, 0.75 * s, q); mk({ ...k.line, alpha: 0.5 }, 0.95 * s, 0.4 * s, 0.95 * s, q); },
  /** a big ring of the element that flies through things */
  ring(f, k, p, s, P, S) { hoop(f, k, P, p, 1.25 * s, 3); hoop(f, k, P, p, 0.8 * s, -4, -0.35 * s); k.body_(f, p, s * 0.8, P, S, true); const side = V(); for (const q of [1, -1]) S.push(f.trails.add((o) => { side.crossVectors(UP, p.dir).normalize(); const w = p.age * 6; o.copy(p.pos).addScaledVector(side, Math.cos(w) * 1.05 * s * q); o.y += Math.sin(w) * 1.05 * s * q; }, k.line2, 0.16 * s, 0.35)); },
  /** a piece of a rolling front */
  wall(f, k, p, s, P) { const R = 9, arc = (s * 1.25) / R, W = f.walls, yaw = () => Math.atan2(p.dir.x, p.dir.z), mk = (h, off, o) => { const i = W.stand({ ...o, lean: (o.lean ?? 0.15) + 0.1 }, p.pos.x - p.dir.x * (R + off), p.pos.y, p.pos.z - p.dir.z * (R + off), R, h, arc, yaw()), g = W.pool.gen[i]; P.push({ move() { W.moveStand(i, g, p.pos.x - p.dir.x * (R + off), p.pos.y, p.pos.z - p.dir.z * (R + off), yaw()); }, kill: () => W.finish(i, g, 0.3) }); }; mk(s * 0.95, 0, k.wall); mk(s * 0.6, 0.6, { ...k.wall, alpha: 0.85 }); p.ground = s * 0.6; },
  /** a piece of a growing ring */
  petal(f, k, p, s, P) { const C = k.grow && k.grow.geo !== 'slab' ? k.grow : k.chunk; solid(f, P, C, p, 0.62 * s, 0.95 * s, 4); for (const q of [0.75, -0.75]) solid(f, P, C, p, 0.45 * s, 0.7 * s, 4, [0, 1, 0], q); hoop(f, k, P, p, 0.8 * s, 2.5); p.ground = 0.3 * s; p.low = 0.8; },
  /** a whirl that stands on the ground */
  tornado(f, k, p, s, P) { const Z = f.strands, h = 2.2 + s * 1.7, top = V(); for (let j = 0; j < 4; j++) { a.copy(p.pos); b.set(a.x, a.y + h, a.z); const i = Z.helix({ ...(j === 3 ? k.line2 : k.line), taper: 5, grow: 0.01, tail: 1, alpha: 0.95 }, a, b, s * (0.16 + j * 0.05), s * (0.75 + j * 0.24), 1.7 - j * 0.12, LONG, 0, 1, 7 - j * 0.7, s * (j === 3 ? 0.12 : 0.42)), g = Z.pool.gen[i]; P.push({ move() { top.set(p.pos.x + Math.sin(p.age * 1.7) * 0.4, p.pos.y + h, p.pos.z + Math.cos(p.age * 1.3) * 0.4); Z.setHelix(i, g, p.pos, top); }, kill: () => Z.finish(i, g, 0.35) }); } for (let j = 0; j < 3; j++) flat(f, k, P, p, s * (0.7 + j * 0.42), h * (0.08 + j * 0.42)); p.ground = s; },
  /** a heavenly body with its own rings */
  star(f, k, p, s, P, S) { const D = f.domes, lift = s * 0.9; for (const [r, o] of [[0.62, k.dome], [0.4, { ...k.dome, alpha: 1 }]]) { const i = D.add(o, p.pos.x, p.pos.y + lift, p.pos.z, 0.05, r * s, LONG, { mode: 2 }), g = D.pool.gen[i]; P.push({ move: () => D.move(i, g, p.pos.x, p.pos.y + lift, p.pos.z), kill: () => D.finish(i, g, 0.3) }); } for (let j = 0; j < 2; j++) { const H = f.hoops, i = H.add({ ...k.hoopLit, fade: 0.98 }, p.pos.x, p.pos.y + lift, p.pos.z, UP, (0.95 + j * 0.25) * s, (0.95 + j * 0.25) * s, LONG), g = H.pool.gen[i]; P.push({ move() { c.set(Math.sin(p.age * 1.4 + j * 2), 1.1, Math.cos(p.age * 1.1 + j * 2)).normalize(); H.move(i, g, p.pos.x, p.pos.y + lift, p.pos.z, c); }, kill: () => H.finish(i, g, 0.2) }); } flat(f, k, P, p, s * 1.05, 0.1); S.push(f.trails.add((o) => o.set(p.pos.x, p.pos.y + lift, p.pos.z), k.line, 0.45 * s, 0.5)); p.ground = s * 0.7; },
};
function hoop(f, k, P, p, r, spin, off = 0) { const H = f.hoops, i = H.add({ ...k.hoopLit, inner: 0.8, fade: 0.98 }, p.pos.x, p.pos.y, p.pos.z, p.dir, r, r, LONG, 0, null, spin), g = H.pool.gen[i]; P.push({ move: () => H.move(i, g, p.pos.x + p.dir.x * off, p.pos.y + p.dir.y * off, p.pos.z + p.dir.z * off, p.dir), kill: () => H.finish(i, g, 0.16) }); }
function flat(f, k, P, p, r, y) { const H = f.hoops, i = H.add({ ...k.hoop, fade: 0.98 }, p.pos.x, p.pos.y + y, p.pos.z, UP, r, r, LONG), g = H.pool.gen[i]; P.push({ move: () => H.move(i, g, p.pos.x, p.pos.y + y, p.pos.z), kill: () => H.finish(i, g, 0.25) }); }

/** Builds the body. p = {pos, dir, age} is read live. */
export function fly(f, k, p, s, look, parts, stops) { (LOOK[look] || ((F, K, q, z, P, S) => K.body_(F, q, z, P, S, false)))(f, k, p, s, parts, stops); }
/** what a flying body leaves behind it, per frame */
export function shed(f, k, p, s, dt, moved) {
  p.em = (p.em || 0) + dt * (p.ground ? 10 : 24) * f.density * Math.min(1, 0.35 + moved); p.run = (p.run || 0) + moved * (dt > 0 ? 1 : 0); const x = p.pos.x, y = p.pos.y, z = p.pos.z;
  while (p.em > 1) { p.em--; if (p.ground) { const g = y - (p.low || 0), r = p.ground; f.sprites.spray(k.puffSoft, x, g + 0.25, z, 1, 0.6 + 0.35 * r, null, r * 0.7); if (Math.random() < 0.5) f.sprites.spray(k.sparkUp, x, g + 0.3, z, 1, 0.5 + 0.25 * r, null, r * 0.6); } else { f.sprites.spray(Math.random() < 0.6 ? k.wake : k.puffSoft, x, y, z, 1, 0.55 * s, null, 0.08 * s); if (Math.random() < 0.3) f.sprites.spray(k.spark, x, y, z, 1, 0.45 * s); } }
  if (!p.ground && p.run > 3.2) { p.run = 0; f.hoops.add(k.hoop, x, y, z, p.dir, 0.3 * s, 0.8 * s, 0.4); }
}
export { climb };
