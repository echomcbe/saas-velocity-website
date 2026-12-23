// Moves that belong to one creature alone: something extra on top of what its class does. Key: id of the creature and kind of the move. (f, k, o) as in cast.js
import * as THREE from 'three';
import { setting } from './bring.js';
import { tipsOf } from './drops.js';
import { T } from './atlas.js';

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
const fan = (f, k, o) => { const q = plan(f, o, 20); if (!q) return; const I = q.a.view?.info; if (o.finisher) f.drops.spray(I, k, { from: 'mat:spine', to: new THREE.Vector3(q.hx, floor(f, q.hx, q.y, q.hz), q.hz), wide: Math.max(1.2, Math.min(4, 1.1 * q.s + (o.target?.radius || 0.4))), long: 0.55 * q.s, wait: 0.25, color: '#c84ab0', tip: '#c8ff5a' }); else f.drops.drip(I, k, { from: 'mat:spine', n: q.low ? 3 : 6, size: 0.05 * q.s, color: '#a8ff3a', tip: '#f4ffd0' }); };
/** Corvellum: signs lift off the pages of his wings, grow and fly at the target; their places stay empty for a moment, then they write themselves back. x, y, z in the rest pose, for the right wing */
const PAGES = [[0.414, 1.113, 0.063, 'wa', 1], [0.721, 1.467, -0.146, 'wb', 0], [0.997, 1.959, -0.159, 'wc', 1], [0.216, 0.989, 0.155, 'wa', 0], [1.029, 2.402, -0.269, 'wc', 0]]; let turn = 0;
function letters(f, k, o, n) {
  const q = plan(f, o, 24), I = q?.a.view?.info, U = I?.wonder?.u.uPg?.value, sp = f.sprites.pool, root = I?.wonder?.root; if (!U || !root || I.key !== 'magic_03' || I.grown === false) return; const A = hex('#b48cff', 1.25), B = hex('#fff0c8', 1.5), grain = { ...k.spark, a: A, b: B, add: 0.8 }, sc = root.matrixWorld.getMaxScaleOnAxis() || 1;
  for (let i = 0; i < n; i++) f.after(i * 0.13, () => {
    const side = turn % 2 ? -1 : 1, [x, y, z, bone, star] = PAGES[turn++ % PAGES.length], t = tipsOf(I, [[bone + (side > 0 ? 'R' : 'L'), x * side, y, z]])[0], slot = U.findIndex((u) => u.w <= 0); if (!t || slot < 0 || !root.parent) return;
    const gap = U[slot].set(x * side, y, z, 1); f.after(0.85, () => f.drive(0.5, (u) => { gap.w = Math.max(1e-3, 1 - u); }, () => { gap.w = 0; }));
    const from = V(), to = V(), mid = V(), p = V(), tg = o.target && q.D < 26 ? o.target : null, H = tg?.height || 1; t.bone.updateWorldMatrix(true, false); from.copy(t.o).applyMatrix4(t.bone.matrixWorld); const aim = () => (tg ? to.copy(tg.pos).setY(tg.pos.y + H * 0.55) : to.set(q.hx, q.y + 0.6 * q.s, q.hz)); aim();
    const fly = Math.max(0.18, from.distanceTo(to) / (o.speed || 24)), T0 = 0.14, all = T0 + fly, r0 = 0.075 * sc, parts = star ? [0, Math.PI / 4] : [0], S = parts.map((rot) => { const j = sp.slot(f.time, f.time + all), e = j * sp.F, D = sp.data; D.fill(0, e, e + sp.F); D[e + 3] = f.time; D[e + 7] = all * 2; D[e + 10] = rot; D[e + 16] = star ? T.star4 : T.moon; D[e + 17] = 0.55; D[e + 19] = -1e4; for (let c = 0; c < 3; c++) { D[e + 20 + c] = A[c]; D[e + 24 + c] = B[c]; } D[e + 23] = 1; D[e + 27] = 0.02; return { j, e, g: sp.gen[j], rot }; }); let last = 0;
    f.drive(all, (u) => { const s = u * all, a = Math.min(1, s / T0), b = Math.max(0, (s - T0) / fly); if (b <= 0) { t.bone.updateWorldMatrix(true, false); from.copy(t.o).applyMatrix4(t.bone.matrixWorld); } aim(); mid.copy(from).lerp(to, 0.35); mid.y += 0.22 * from.distanceTo(to) * 0.6; p.copy(from).multiplyScalar((1 - b) * (1 - b)).addScaledVector(mid, 2 * b * (1 - b)).addScaledVector(to, b * b); p.y += 0.12 * sc * a * (1 - b); const R1 = r0 * (1 + 0.9 * a + (star ? 0.5 : 0));
      for (const c of S) { if (sp.gen[c.j] !== c.g) continue; const D = sp.data; D[c.e] = p.x; D[c.e + 1] = p.y; D[c.e + 2] = p.z; D[c.e + 8] = D[c.e + 9] = R1 * (c.rot ? 0.75 : 1); D[c.e + 10] = c.rot + b * 5; sp.mark(c.j); } if (b > 0 && s - last > 0.03) { last = s; f.sprites.spray(grain, p.x, p.y, p.z, 1, 0.35 * sc); } },
    () => { for (const c of S) if (sp.gen[c.j] === c.g) { sp.end[c.j] = 0; sp.data[c.e + 7] = 0.001; sp.mark(c.j); } f.sprites.spray(grain, p.x, p.y, p.z, 6, 0.7 * sc); });
  });
}
/** Ratelgar: a paw comes down, the wave of rock on his back slides one step forward and chalk dust runs from its crest */
const CREST = [-0.62, -0.3, 0, 0.3, 0.62];
function slide(f, k, o) {
  const q = plan(f, o, 6), W = q?.a.view?.info?.wonder, b = W?.slip && W.root.getObjectByName('veil2'); if (!b) return; W.slip.go(); const m = W.root.matrixWorld, sc = m.getMaxScaleOnAxis() || 1, P = { ...k.puff, a: hex('#8f8698'), b: hex('#e9e2da'), alpha: 0.5, size: [0.16, 0.26], speed: [0.1, 0.5], up: [-0.5, 0.1], life: [0.7, 1.2] }, G = { ...k.spark, a: hex('#b9b0b4'), b: hex('#f2ece2'), speed: [0.1, 0.7], up: [0, 0.4], life: [0.4, 0.7] }, p = V(), c = V(); b.updateWorldMatrix(true, false);
  f.after(0.07, () => { c.setFromMatrixPosition(b.matrixWorld); for (const x of CREST) { if (q.low && Math.abs(x) === 0.3) continue; p.set(x, -0.02 - 0.1 * Math.abs(x), 0.55).applyMatrix4(m).sub(d.setFromMatrixPosition(m)).add(c); f.sprites.spray(P, p.x, p.y, p.z, 2, sc, null, 0.1 * sc); f.sprites.spray(G, p.x, p.y, p.z, 3, sc, null, 0.1 * sc); if (!q.low) f.debris.spray({ ...k.chunk, a: hex('#a79ba6'), b: hex('#efe6dc'), speed: [0.3, 1], size: [0.03, 0.08] }, p.x, p.y, p.z, 1, sc); } });
}
export const OWN = {
  'earth_07:slam': slide, 'earth_07:slash': slide, 'earth_07:burst': slide, 'earth_07:wave': slide, 'earth_07:trap': slide, 'earth_07:charge': slide, // Ratelgar, every time a paw comes down
  'magic_03:volley': (f, k, o) => letters(f, k, o, 3), 'magic_03:bolt': (f, k, o) => letters(f, k, o, 1), 'magic_03:wave': (f, k, o) => letters(f, k, o, 1), 'magic_03:slam': (f, k, o) => letters(f, k, o, 1), // Corvellum, Loose Pages and Say It Back; wave or slam is the heavy last blow of his ordinary attack (his turn in the air)
  'poison_06:volley': fan, // Fanfaronne, Eight O'Clock
  'earth_04:beam': (f, k, o) => gems(f, k, o, { light: '#ffd9b8', gem: '#b5123a', tip: '#ffb0a0', rare: '#c8661a', rareTip: '#ffd98a', glow: '#ff4a5e' }), // Stellurrow, Ruby Feelers
  'earth_01:slash': stones, // Graniceros, Amber Hook
  'earth_02:wave': wall, // Ankylade, Siege Shock
  'earth_05:slam': tables, // Camelaya, Twin Summits
  'poison_02:bolt': (f, k, o) => f.after(0.4, () => toads(f, k, o)), 'poison_02:beam': (f, k, o) => f.after(0.35, () => toads(f, k, o)), 'poison_02:pool': (f, k, o) => f.after(0.3, () => toads(f, k, o)), // Scorvial, where his venom lands
  'poison_05:trap': wheel, 'poison_05:burst': wheel, 'poison_05:charge': wheel, // Fugusto, while he spins
  'poison_04:slam': fog, 'poison_04:wave': fog, // Whiffriot
};
