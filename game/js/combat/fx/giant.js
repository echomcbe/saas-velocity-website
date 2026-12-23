// What only big bodies need: the dust of a foot that weighs tons, and weak places that can be read from far away.
import * as THREE from 'three';
import { T } from './atlas.js';

const c = new THREE.Vector3(), v = new THREE.Vector3();
/** what flies up when something heavy lands: colours of the ground there */
const SOIL = { snow: [[0.66, 0.74, 0.86], [1.05, 1.1, 1.18]], ice: [[0.6, 0.72, 0.86], [1, 1.08, 1.16]], sand: [[0.6, 0.47, 0.29], [1.02, 0.88, 0.64]], stone: [[0.38, 0.37, 0.36], [0.86, 0.84, 0.8]], rock: [[0.32, 0.29, 0.26], [0.76, 0.7, 0.63]] }, EARTH = [[0.34, 0.28, 0.18], [0.82, 0.74, 0.54]];
const CLOUD = { tile: [T.dust, T.puff, 5], shape: 'ring', life: [0.8, 1.35], size: [0.5, 0.9], grow: [2, 2.9], up: [0.12, 0.5], drag: 2.4, erode: 0.5, soft: true, alpha: 0.82, spin: [0.1, 0.4], fade: 0.08 };

/** a ring of dust (or spray, when the foot lands in water) that rolls outwards over R metres */
export function stampDust(f, x, y, z, R, m, power, wet, d) {
  const less = d > 45 ? 0.55 : 1;
  if (wet) { const k = f.kits.water; f.sprites.spray(k.puffRing, x, y + 0.15, z, 8 * power * less, m, null, R * 0.5); f.sprites.spray(k.sparkUp, x, y + 0.1, z, 9 * power * less, m, null, R * 0.5); f.walls.add({ ...k.wall, alpha: 0.75 }, x, y, z, R * 0.35, R * 1.05, 0.25 + m * 0.35 * power, 0.7); return; }
  const kind = f.g.world?.floorKind?.(x, z, y), [a, b] = SOIL[kind] || EARTH, P = { ...CLOUD, a, b, speed: [1.5 * R / m, 2.3 * R / m] };
  f.sprites.spray(P, x, y + 0.3 * m, z, (6 + 5 * m) * power * less, m, null, R * 0.5); f.sprites.spray({ ...P, shape: 'up', spread: 0.7, speed: [0.6, 1.8] }, x, y + 0.25 * m, z, (1 + m) * power * less, m * 0.8, null, R * 0.4);
  if (less === 1) f.debris.spray({ ...f.kits.earth.chunkRing, a: a.map((q) => q * 0.8), b: a }, x, y + 0.15, z, 3 * power, Math.min(1.5, m * 0.55), null, R * 0.5);
}

/** a slowly turning broken ring of light round a small crystal, in the colour of cls (the class that beats the giant). pos: a point on the skin; out: metres it is pulled towards the camera, more when the point lies deep in the body. Faces the camera, never smaller than a certain size on the screen */
export function weakspot(f, actor, { pos, radius = 0.7, cls, out = radius * 0.8 + 0.25 } = {}) {
  const k = f.kit(cls || actor?.cls || 'light'), H = f.hoops, A = k.hoopLit?.a || k.hoop.a, B = k.hoopLit?.b || k.hoop.b, big = Math.max(...A, 0.01), a = A.map((q) => 0.10 + q / big * 1.05), b = B.map((q) => Math.min(1.7, 0.35 + q));
  const P = { tile: 30, a, b, add: 0.35, inner: 0, alpha: 1, fade: 0.985, spin: 0.55 }, LONG = 7200, i = H.add(P, 0, -400, 0, null, 0.01, 0.01, LONG), g = H.pool.gen[i], o = i * H.pool.F, D = H.pool.data; let how = 0, shown = 0, flash = 0, grow = 0, on = true, R = radius;
  const place = () => { const p = typeof pos === 'function' ? pos() : pos; if (!p || !Number.isFinite(p.x)) return false; c.copy(p); const cam = f.g.camera; if (cam) { v.copy(cam.position).sub(c); const d = v.length() || 1; R = Math.min(radius * 2.4, Math.max(radius, d * 0.026)); c.addScaledVector(v, Math.min(out, d * 0.4) / d); } return true; };
  const J = f.drive(1e9, (u, dt) => { if (!on || H.pool.gen[i] !== g) return false; if (actor?.alive === false) { api.stop(); return false; } if (!place()) { D[o + 19] = 0; H.pool.mark(i); return; } grow = Math.min(1, grow + dt * 3.2); flash = Math.max(0, flash - dt * 5); shown += (how - shown) * Math.min(1, dt * 7);
    const e = 1 - Math.pow(1 - grow, 3), s = R * e * (1 + 0.22 * flash + 0.04 * Math.sin(f.time * 3.1)); D[o] = c.x; D[o + 1] = c.y; D[o + 2] = c.z; D[o + 8] = D[o + 9] = s; D[o + 15] = Math.min(0.999, shown); D[o + 19] = e; D[o + 27] = 200; for (let q = 0; q < 3; q++) { D[o + 16 + q] = a[q] * (1 + 1.1 * flash); D[o + 20 + q] = b[q] * (1 + 0.8 * flash); } H.pool.mark(i); });
  const end = (t) => { if (!on) return false; on = false; J.off = true; H.finish(i, g, t); return true; };
  const api = {
    set(q) { how = Math.min(1, Math.max(0, q || 0)); },
    hit() { if (!on) return; flash = 1; f.sprites.spray(k.spark, c.x, c.y, c.z, 6, Math.min(2.2, R * 0.9)); },
    break() { if (!on) return; place(); const p = c.clone(), s = Math.min(3.4, radius * 1.9); end(0.05); f.burst(p, { cls: k.cls, size: s, power: 1.3, ground: false }); f.hoops.add({ ...k.hoopLit, fade: 0.4 }, p.x, p.y, p.z, null, R, R * 3, 0.5); f.debris.spray({ ...k.chunk, shape: 'sphere' }, p.x, p.y, p.z, 8, s * 0.7); f.lights.add(p, k.light, 1, 0.4); },
    stop() { end(0.3); },
  }; place(); return api;
}
