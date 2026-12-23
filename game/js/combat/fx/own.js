// Moves that belong to one creature alone: something extra on top of what its class does. Key: id of the creature and kind of the move. (f, k, o) as in cast.js
import * as THREE from 'three';
import { setting } from './bring.js';

const V = () => new THREE.Vector3(), d = V(), Q = new THREE.Quaternion(), E = new THREE.Euler(), C = new THREE.Color(), TAU = Math.PI * 2, hex = (h, m = 1) => { C.set(h); return [C.r * m, C.g * m, C.b * m]; }, R = (a, b) => a + Math.random() * (b - a);
/** what a move of a creature needs to know: its size, where it stands and looks, how far the target is, and the spot it hits */
function plan(f, o, most = 14) { const a = o.actor; if (!a?.pos) return null; const s = Math.min(2.2, f.scale(a)); d.copy(o.dir || d.set(Math.sin(a.yaw || 0), 0, Math.cos(a.yaw || 0))).setY(0); if (d.lengthSq() < 1e-4) return null; d.normalize(); const T = o.target, r = a.radius || 0.6, x = a.pos.x, z = a.pos.z, y = a.pos.y, D = T ? Math.hypot(T.pos.x - x, T.pos.z - z) : 0, L = Math.min(o.range || most, most), hit = T && D < L * 1.6 + 3 ? D : Math.min(L, r + 1.6 * s); return { a, s, r, x, y, z, dx: d.x, dz: d.z, L, D, hx: T && hit === D ? T.pos.x : x + d.x * hit, hz: T && hit === D ? T.pos.z : z + d.z * hit, low: f.tier === 'low' }; }
const floor = (f, x, y, z) => f.floorAt(x, y + 1.2, z);
/** one solid thing that rises, stands and sinks. lean: how far it tips towards yaw */
function rise(f, P, x, y, z, h, w, yaw, lean, life, dl, up = 0.13, down = 0.35, deep = w) { Q.setFromEuler(E.set(lean, yaw, 0, 'YXZ')); f.debris.one(P, x, y - h * 0.06, z, 0, 0, 0, life, w, h, deep, Q, dl, -1e4, up, down, 0, 0, 1); }

/** the ground cracks open in a line in front of the creature, clusters of gems shoot up along the crack and sink back */
function gems(f, k, o, { light, gem, tip, rare, rareTip, glow }) {
  const q = plan(f, o, 16); if (!q) return; const { s } = q, from = q.r + 0.4 * s, L = Math.max(2.5, Math.min(q.L, q.D ? q.D + 2.5 * s : 12) - from), n = Math.max(3, Math.round(L / (1.15 * s))), G = { geo: 'prism', emit: 0.35, vary: 0.25 };
  for (let i = 0; i < n; i++) { const u = (i + 0.5) / n, side = (i % 2 ? 1 : -1) * R(0.05, 0.28) * s, x = q.x + q.dx * (from + L * u) - q.dz * side, z = q.z + q.dz * (from + L * u) + q.dx * side, y = floor(f, x, q.y, z), dl = 0.05 + u * L * 0.022, r = R(0.85, 1.15) * s; if (Math.abs(y - q.y) > 3 * s) continue;
    f.decals.add(12, x, y, z, 0.3 * r, 1.25 * r, 2.4, { ...k.mark, code: 12, a: hex('#3a0a12'), b: hex(light, 1.7), grow: 0.08, fadeIn: 0.02, fadeOut: 0.6 }, dl); const odd = i % 5 === 3, P = { ...G, a: hex(odd ? rare : gem, 1.1), b: hex(odd ? rareTip : tip, 1.05) }, m = q.low ? 3 : 5;
    for (let j = 0; j < m; j++) { const w = j / m * TAU + R(0, 0.8), e = j ? 0.20 * r : 0, h = (j ? R(0.40, 0.75) : R(0.9, 1.3)) * r; rise(f, P, x + Math.sin(w) * e, y, z + Math.cos(w) * e, h, h * R(0.26, 0.36), w, j ? R(0.25, 0.6) : R(-0.12, 0.12), 1.35 + R(0, 0.3), dl + 0.04 + j * 0.012, 0.11); }
    f.sprites.spray({ ...k.spark, a: hex(tip, 1.4), b: hex(light, 1.6), add: 0.8 }, x, y + 0.3, z, 3, 0.7 * s, null, 0.1, dl); }
  f.after(0.1, () => f.lights.add(V().set(q.x + q.dx * (from + L * 0.45), q.y + 0.9 * s, q.z + q.dz * (from + L * 0.45)), hex(glow), 0.9, 1.1));
}
/** slanted standing stones shoot up round the point that is hit and lean outwards */
function stones(f, k, o) {
  const q = plan(f, o, 7); if (!q) return; const H = q.a.height || 1.6 * q.s, n = q.low ? 6 : 9, r = Math.max(0.55, Math.min(1.6, 0.42 * H)), y = floor(f, q.hx, q.y, q.hz), P = { geo: 'slab', a: hex('#2b3068', 1.05), b: hex('#8f9cd2', 0.95), vary: 0.3 }; f.decals.add(12, q.hx, y, q.hz, 0.4 * r, 2.3 * r, 2.6, { ...k.mark, code: 12, a: hex('#1c1a3a'), b: hex('#ff9a24', 1.9), grow: 0.06, fadeIn: 0.02, fadeOut: 0.6 });
  for (let i = 0; i < n; i++) { const w = (i + R(-0.2, 0.2)) / n * TAU, m = r * R(0.85, 1.25), x = q.hx + Math.sin(w) * m, z = q.hz + Math.cos(w) * m, h = Math.min(2.4, H * R(0.22, 0.6)), yy = floor(f, x, q.y, z); if (Math.abs(yy - q.y) > 2 * q.s) continue; rise(f, P, x, yy, z, h, h * R(0.36, 0.5), w, R(0.22, 0.42), 2.1 + R(0, 0.2), i * 0.018); f.sprites.spray({ ...k.spark, a: hex('#ff9a24', 1.3), b: hex('#ffd98a', 1.4), add: 0.7 }, x, yy + 0.1, z, 2, 0.6 * q.s, null, 0.1, i * 0.018); }
  f.sprites.spray(k.puffRing, q.hx, y + 0.2, q.hz, 7, 0.8 * q.s, null, r);
}
/** blocks of a wall jump out of the earth one after the other in a line */
function wall(f, k, o) {
  const q = plan(f, o, 16); if (!q) return; const { s } = q, n = 6, from = q.r + 0.7 * s, L = Math.max(4 * s, Math.min(q.L, 13)) - from, P = { geo: 'slab', a: hex('#5a2748', 1.1), b: hex('#c86a42', 1.0), vary: 0.2 };
  for (let i = 0; i < n; i++) { const u = (i + 0.5) / n, x = q.x + q.dx * (from + L * u), z = q.z + q.dz * (from + L * u), y = floor(f, x, q.y, z), dl = u * 0.55, h = (1.0 + 0.5 * u) * s * R(0.9, 1.1); if (Math.abs(y - q.y) > 3 * s) continue; f.decals.add(12, x, y, z, 0.4 * s, 1.5 * s, 2.4, { ...k.mark, code: 12, a: hex('#3a1626'), b: hex('#2fc9bb', 1.4), grow: 0.05, fadeIn: 0.02, fadeOut: 0.6 }, dl); rise(f, P, x, y, z, h, h * 1.05, Math.atan2(q.dx, q.dz) + R(-0.12, 0.12), R(-0.06, 0.1), 1.7 - dl * 0.7, dl, 0.10, 0.4, h * 0.8); f.sprites.spray(k.puffRing, x, y + 0.2, z, 4, 0.7 * s, null, 0.4 * s, dl); f.debris.spray({ ...k.chunk, a: hex('#5a2748'), b: hex('#c86a42') }, x, y + 0.2, z, 3, 0.7 * s, null, 0.2, dl); }
}
/** flat tables of layered sandstone rise, gold sand runs off their edges, then all fall at once */
function tables(f, k, o) {
  const q = plan(f, o, 10); if (!q) return; const s = q.s, rad = Math.max(2.2, Math.min(7, o.radius || 3 * s)), P1 = { geo: 'slab', a: hex('#8a4a24', 1.05), b: hex('#e0a860', 0.95), vary: 0.22 }, n = q.low ? 5 : 8, end = 1.9, sand = { ...k.spark, tile: k.spark.tile, speed: [0.2, 0.7], up: [0, 0.4], g: -5, life: [0.5, 0.8], a: hex('#ffcb58', 1.05), b: hex('#ffe6a0', 1.1) };
  for (let i = 0; i < n; i++) { const w = i / n * TAU + R(-0.2, 0.2), m = rad * (i % 2 ? 0.86 : 0.5), x = q.hx + Math.sin(w) * m, z = q.hz + Math.cos(w) * m, y = floor(f, x, q.y, z), dl = 0.04 + i * 0.03, h = R(0.45, 0.95) * s, b = h * R(1.5, 2.1); if (Math.abs(y - q.y) > 3 * s) continue; rise(f, P1, x, y, z, h, b, w, R(-0.05, 0.05), end - dl, dl, 0.14, 0.12, b * 1.25); for (let j = 0; j < 4; j++) { const v = R(0, TAU), c = b * 0.45; f.sprites.spray(sand, x + Math.sin(v) * c, y + h * 0.95, z + Math.cos(v) * c, 2, 0.8 * s, null, 0.1, dl + 0.2 + j * 0.22); } }
  f.after(end - 0.05, () => { f.sprites.spray(k.puffRing, q.hx, q.y + 0.25, q.hz, 14, 1.1 * s, null, rad * 0.7); f.shake?.(0.25, 0.3, s); });
}
/** a drop flattens to a small green puddle and toadstools shoot up out of it */
const TOAD = setting({ thing: 'mushroom', where: 'ring', color: '#3a2060', tip: '#6a3a9a', heart: '#a8f02c', stem: '#c8b0e0', glow: 0.35 });
function toads(f, k, o, at = null) { const q = plan(f, o, 22); if (!q) return; const s = Math.min(1.5, q.s), x = at?.x ?? q.hx, z = at?.z ?? q.hz, y = floor(f, x, q.y, z), B = f.wonders.bring; f.decals.add(27, x, y, z, 0.15 * s, 0.85 * s, 3, { a: k.wall.a, b: k.wall.b, grow: 0.12, alpha: 0.95, fadeIn: 0.03, fadeOut: 0.75 }); const n = q.low ? 3 : 5, w0 = R(0, TAU); for (let i = 0; i < n; i++) { const w = w0 + i / n * TAU, r = (i ? R(0.35, 0.6) : 0.1) * s, X = x + Math.sin(w) * r, Z = z + Math.cos(w) * r; const h = B.one(TOAD, X, floor(f, X, q.y, Z), Z, (i ? R(0.35, 0.55) : 0.7) * s, 0.12 + i * 0.05); B.close(h, 2.2 + i * 0.06); } }
/** a wheel pressed into the sand: straight rays round a middle, raised lines with light in them */
function wheel(f, k, o) { const q = plan(f, o, 4); if (!q) return; const r = Math.max(1.2, Math.min(6, q.r * 2)); f.decals.add(32, q.x, floor(f, q.x, q.y, q.z), q.z, r * 0.3, r, 6, { a: k.c('main', 0.9), b: k.c('hot', 1), grow: 0.08, alpha: 0.95, fadeIn: 0.02, fadeOut: 0.8 }); f.sprites.spray(k.puffRing, q.x, q.y + 0.2, q.z, 8, 0.8 * q.s, null, r * 0.8); }
/** one low ring of fog runs out over the ground */
function fog(f, k, o) { const q = plan(f, o, 4); if (!q) return; const r = Math.max(q.r * 2, 0.9 * Math.max(q.a.view?.info?.length || 0, q.r * 2.4)); f.walls.add({ ...k.wall, alpha: 0.55 }, q.x, q.y, q.z, r * 0.3, r, 0.22 * Math.min(3, q.s) + 0.12, 1.1); f.sprites.spray({ ...k.puffRing, life: [1.0, 1.8], alpha: 0.45 }, q.x, q.y + 0.18, q.z, 12, Math.min(2, q.s) * 0.8, null, r * 0.45); }

/** Fanfaronne: at the end of the turn every spine leaves the fan at the same time; in the ordinary volley the drops fall one after another */
const SPINES = ['spine*', 'quill*', 'needle*'], fan = (f, k, o) => { const q = plan(f, o, 20); if (!q) return; const I = q.a.view?.info; if (o.finisher) f.drops.spray(I, k, { from: SPINES, to: new THREE.Vector3(q.hx, floor(f, q.hx, q.y, q.hz), q.hz), wide: Math.max(1.2, Math.min(4, 1.1 * q.s + (o.target?.radius || 0.4))), long: 0.55 * q.s, wait: 0.25, color: '#c84ab0', tip: '#c8ff5a' }); else f.drops.drip(I, k, { from: SPINES, n: q.low ? 3 : 6, size: 0.05 * q.s, color: '#a8ff3a', tip: '#f4ffd0' }); };
export const OWN = {
  'poison_06:volley': fan, // Fanfaronne, Eight O'Clock
  'earth_04:beam': (f, k, o) => gems(f, k, o, { light: '#ffd9b8', gem: '#b5123a', tip: '#ffb0a0', rare: '#c8661a', rareTip: '#ffd98a', glow: '#ff4a5e' }), // Stellurrow, Ruby Feelers
  'earth_01:slash': stones, // Graniceros, Amber Hook
  'earth_02:wave': wall, // Ankylade, Siege Shock
  'earth_05:slam': tables, // Camelaya, Twin Summits
  'poison_02:bolt': (f, k, o) => f.after(0.4, () => toads(f, k, o)), 'poison_02:beam': (f, k, o) => f.after(0.35, () => toads(f, k, o)), 'poison_02:pool': (f, k, o) => f.after(0.3, () => toads(f, k, o)), // Scorvial, where his venom lands
  'poison_05:trap': wheel, 'poison_05:burst': wheel, 'poison_05:charge': wheel, // Fugusto, while he spins
  'poison_04:slam': fog, 'poison_04:wave': fog, // Whiffriot
};
