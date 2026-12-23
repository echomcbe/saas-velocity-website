// The character of each class, beyond colours: how it bursts out of the ground, how it breaks on a target, how its beam and its projectiles are built, how it falls from the sky.
import * as THREE from 'three';
import { T, S } from './atlas.js';
import { SIGNS } from './signs.js';
import { IDX } from './palette.js';

const V = () => new THREE.Vector3(), a = V(), b = V(), c = V(), d = V(), e = V(), UP = new THREE.Vector3(0, 1, 0), qd = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), Math.PI), TAU = 6.28318;
const R = (x, y) => x + Math.random() * (y - x);

/** a strand that shoots up from a spot and leans */
export function tongue(f, P, x, y, z, h, w, yaw, lean, life, delay = 0, bend = 0.4) { const sx = Math.sin(yaw), cz = Math.cos(yaw), px = cz, pz = -sx, k = (Math.random() - 0.5) * 2 * bend * h; a.set(x, y - 0.15, z); b.set(x + sx * lean * h * 0.15 + px * k, y + h * 0.35, z + cz * lean * h * 0.15 + pz * k); c.set(x + sx * lean * h * 0.5 - px * k, y + h * 0.75, z + cz * lean * h * 0.5 - pz * k); d.set(x + sx * lean * h, y + h, z + cz * lean * h); return f.strands.curve({ ...P, amp: 0 }, a, b, c, d, life, delay, 1, w); }
/** a spiral that climbs */
export function climb(f, P, x, y, z, h, r0, r1, turns, life, w, delay = 0, spin = 0) { a.set(x, y, z); b.set(x, y + h, z); return f.strands.helix(P, a, b, r0, r1, turns, life, delay, 1, spin, w); }
/** lightning between two points with side branches */
export function zap(f, k, p, q, life, w, branches = 3, delay = 0, P = k.line) { const i = f.strands.line(P, p, q, life, delay, 1, w); f.strands.pool.data[i * f.strands.pool.F + 30] = Math.min(0.85, p.distanceTo(q) * 0.075 + 0.08); for (let j = 0; j < branches; j++) f.strands.branch(i, R(0.12, 0.75), R(0.16, 0.34), R(0.5, 1.5) * (Math.random() < 0.5 ? -1 : 1), 0.55); return i; }
const spot = (v, x, y, z) => v.set(x, y, z);

// ---------- pieces of projectiles
const LONG = 30;
function orb(f, parts, o, p, r, stretch) { r *= 1.4; const D = f.domes, i = D.add(o, p.pos.x, p.pos.y, p.pos.z, 0.02, r, LONG, { mode: 2, dir: p.dir, stretch }), g = D.pool.gen[i]; parts.push({ move(q, dir) { D.turn(i, g, dir); D.move(i, g, q.x, q.y, q.z); }, kill() { D.pool.kill(i, g); } }); }
function ring(f, parts, k, p, s, off = 0) { s *= 1.25; const H = f.hoops, i = H.add({ ...k.hoopLit, inner: 0.8, fade: 0.98 }, p.pos.x, p.pos.y, p.pos.z, p.dir, s, s, LONG), g = H.pool.gen[i]; parts.push({ move(q, dir) { H.move(i, g, q.x + dir.x * off, q.y + dir.y * off, q.z + dir.z * off, dir); }, kill() { H.finish(i, g, 0.16); } }); }
const Q0 = new THREE.Quaternion(), QT = new THREE.Quaternion();
export function solid(f, parts, P, p, w, h, spin, axis = [0, 1, 0], tilt = 0) { w *= 1.25; h *= 1.25; const X = { ...P, spin, axis, mode: 4, g: 0, vary: 0 }; QT.setFromAxisAngle(a.set(0, 0, 1), tilt); Q0.setFromUnitVectors(UP, p.dir).multiply(QT); const i = f.debris.one(X, p.pos.x, p.pos.y, p.pos.z, 0, 0, 0, LONG, w, h, w, Q0, 0, -1e4), g = f.debris.pools[P.geo].gen[i], t = QT.clone(); parts.push({ move(q, dir, qq) { Q0.copy(qq).multiply(t); f.debris.move(P.geo, i, g, q.x, q.y, q.z, Q0); }, kill() { f.debris.kill(P.geo, i, g); } }); }
function wake(f, stops, P, p, w, t) { stops.push(f.trails.add(p.pos, P, w, t)); }
function spiral(f, stops, P, p, w, t, r, sp, ph) { stops.push(f.trails.add((o) => { const q = p.age * sp + ph; e.crossVectors(p.dir, Math.abs(p.dir.y) > 0.9 ? a.set(1, 0, 0) : UP).normalize(); b.crossVectors(e, p.dir); o.copy(p.pos).addScaledVector(e, Math.cos(q) * r).addScaledVector(b, Math.sin(q) * r); }, P, w, t)); }

const X = {
  fire: { sprout: jet,
    burst(f, x, y, z, s, p) { for (let i = 0; i < 3; i++) { const q = R(0, TAU); tongue(f, this.line, x, y - 0.1, z, s * R(0.8, 1.3), s * 0.16, q, 0.8, 0.34, i * 0.02, 0.5); } },
    shock(f, x, y, z, r, t) { f.mark(this, x, y, z, r * 0.75, 3); f.sprites.spray(this.bitsRing, x, y + 0.2, z, 8, 1.1, null, r * 0.45, 0.05); },
    erupt(f, x, y, z, h, w, life, dl) { for (let i = 0; i < 4; i++) { const q = i * 1.7 + R(0, 1); tongue(f, this.line, x + Math.sin(q) * w * 0.25, y, z + Math.cos(q) * w * 0.25, h * R(0.7, 1.15), w * R(0.36, 0.6), q, 0.22, life * R(0.7, 1), dl + i * 0.03, 0.22); } f.sprites.spray(this.bitsUp, x, y + 0.2, z, 6, 0.7 + h * 0.18, null, w * 0.4, dl); f.sprites.spray(this.puffUp, x, y + h * 0.6, z, 3, 0.6 + w * 0.3, null, w * 0.3, dl + 0.2); f.sprites.spray(this.sparkUp, x, y, z, 6, 0.8, null, w * 0.3, dl); f.debris.spray(this.chunk, x, y + 0.1, z, 3, 0.8, null, 0, dl); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, this.dome, p, 0.3 * s, 1.5); wake(f, stops, this.line, p, 0.3 * s, 0.32); if (!lite) ring(f, parts, this, p, 0.58 * s, -0.1 * s); },
    beam(f, add, hx, w, L) { add(this.line, 1.15, { amp: 0 }); add(this.line2, 0.6, { amp: 0 }); hx(this.line2, w * 0.95, L * 0.2, -7, 0.4); hx(this.line2, w * 1.25, L * 0.16, -5, 0.26); },
    fallBody: { geo: 'rock', w: 0.85, h: 0.85, trail: 0.75 },
  },
  water: {
    sprout(f, x, y, z, s) { for (let i = 0; i < 3; i++) tongue(f, { ...this.line, taper: 4 }, x, y, z, s * R(0.8, 1.3), s * R(0.13, 0.2), R(0, 1.4) + i * 2.1, 0.7, 0.6, i * 0.04, 0.35); f.sprites.spray({ ...this.bits, tile: T.splash, n: 1, speed: 0, up: 0, g: 0, size: 0.55, grow: 1.7, rot: 0, rotv: 0.2, spin: 0, life: 0.42, erode: 0.7 }, x, y + 0.4 * s, z, 1, s); f.sprites.spray(this.sparkUp, x, y + 0.3, z, 5, 0.8 * s); f.sprites.spray(this.bitsUp, x, y + 0.3, z, 1, 0.8 * s); },
    burst(f, x, y, z, s, p) { f.walls.add(this.wall, x, y - 0.45 * s, z, 0.12 * s, 0.75 * s, 0.75 * s, 0.4); f.sprites.spray({ ...this.bits, tile: T.splash, n: 1, speed: 0, up: 0, g: 0, size: 0.6, grow: 1.6, rot: 0, rotv: 0.2, spin: 0, life: 0.34, erode: 0.7 }, x, y + 0.25 * s, z, 1, s); },
    shock(f, x, y, z, r, t, m) { f.sprites.spray(this.bitsRing, x, y + 0.15, z, 12, m, null, r * 0.55, t * 0.35); f.decals.add(S.water, x, y, z, r * 0.4, r * 1.1, t * 2, { ...this.mark, alpha: 0.6, grow: 0.9 }, 0.12); },
    erupt(f, x, y, z, h, w, life, dl) { tongue(f, { ...this.line, taper: 4 }, x, y, z, h, w * 0.6, R(0, TAU), 0.05, life, dl, 0.03); climb(f, this.line2, x, y, z, h * 0.95, w * 0.4, w * 0.62, 1.4, life * 0.9, w * 0.16, dl + 0.03, -5); climb(f, this.line2, x, y, z, h * 0.8, w * 0.45, w * 0.8, 1.2, life * 0.8, w * 0.12, dl + 0.06, -6); f.walls.add(this.wall, x, y, z, w * 0.25, w * 0.85, h * 0.4, life * 0.75, { delay: dl }); f.sprites.spray(this.sparkUp, x, y + h * 0.4, z, 12, 0.7 + h * 0.12, null, w * 0.3, dl + 0.08); f.sprites.spray(this.bits, x, y + h * 0.85, z, 4, 0.9, null, w * 0.2, dl + 0.12); f.debris.spray(this.chunk, x, y + 0.2, z, 4, 0.7, null, 0, dl); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, this.dome, p, 0.33 * s, 0.9); orb(f, parts, { ...this.dome, a: this.wall.a, add: 0.05, alpha: 0.8 }, p, 0.22 * s, 1.1); wake(f, stops, this.line, p, 0.24 * s, 0.34); if (!lite) ring(f, parts, this, p, 0.5 * s, -0.15 * s); },
    beam(f, add, hx, w, L) { add(this.line, 1, { amp: 0 }); hx(this.line2, w * 0.95, L * 0.18, -8, 0.36); hx(this.line2, w * 1.05, L * 0.18, -8, 0.3); },
    fallBody: { geo: 'drop', w: 0.55, h: 0.8 },
  },
  ice: {
    burst(f, x, y, z, s, p) { const P = { ...this.chunk, face: true, g: 0, spin: 0, speed: [1.6, 2.6], life: [0.24, 0.34], size: [0.14, 0.24], long: [2.4, 3.6] }; f.debris.spray(P, x, y, z, 8, s, null, 0.12 * s); },
    shock(f, x, y, z, r, t, m) { f.mark(this, x, y, z, r * 0.95, 3.4); f.debris.crown(this.grow, x, y, z, r * 0.72, 9 + r, 0.55 + r * 0.1, 0.3 + r * 0.025, 0.55, 1.3, { delay: t * 0.2, wave: 0.12 }); },
    erupt(f, x, y, z, h, w, life, dl) { f.debris.grow(this.grow, x, z, y, h, w * 1.05, R(0, TAU), 0.06, life * 1.5, dl, 0.16); f.debris.crown(this.grow, x, y, z, w * 0.42, 6, h * 0.55, w * 0.62, 0.55, life * 1.45, { delay: dl + 0.04, wave: 0.12 }); f.sprites.spray(this.puffRing, x, y + 0.2, z, 6, 0.6 + w * 0.2, null, w * 0.2, dl); f.sprites.spray(this.bits, x, y + h * 0.5, z, 7, 0.8, null, w * 0.4, dl + 0.1); },
    body_(f, p, s, parts, stops, lite) { solid(f, parts, this.chunk, p, 0.42 * s, 1.15 * s, 5); solid(f, parts, this.chunk, p, 0.26 * s, 0.7 * s, 5, [0, 1, 0], 0.5); solid(f, parts, this.chunk, p, 0.26 * s, 0.7 * s, 5, [0, 1, 0], -0.5); wake(f, stops, this.line2, p, 0.17 * s, 0.3); if (!lite) ring(f, parts, this, p, 0.5 * s, -0.3 * s); },
    beam(f, add, hx, w, L) { add(this.line2, 1.1, { amp: 0 }); add(this.line, 0.5, { amp: 0 }); hx(this.line2, w * 1.1, L * 0.14, -3, 0.18); hx(this.line2, w * 1.15, L * 0.14, -3, 0.12); },
    fallBody: { geo: 'shard', w: 0.6, h: 1.9, stick: true },
  },
  earth: {
    burst(f, x, y, z, s, p) { f.sprites.spray(this.bits, x, y, z, 4, s * 0.9); f.debris.spray({ ...this.chunk, shape: 'sphere' }, x, y, z, 5, s * 0.9); },
    shock(f, x, y, z, r, t, m) { f.mark(this, x, y, z, r * 0.95, 4.2); f.debris.crown(this.grow, x, y, z, r * 0.62, 8 + r, 0.5 + r * 0.11, 0.7 + r * 0.07, 0.62, 1.7, { delay: t * 0.18, wave: 0.1, sink: 0.5 }); },
    erupt(f, x, y, z, h, w, life, dl) { f.debris.grow(this.grow, x, z, y, h, w * 1.3, R(0, TAU), 0.05, life * 1.5, dl, 0.15, 0.5); f.debris.crown(this.grow, x, y, z, w * 0.62, 5, h * 0.5, w * 0.85, 0.42, life * 1.4, { delay: dl + 0.03, wave: 0.1, sink: 0.5 }); f.sprites.spray(this.puffRing, x, y + 0.2, z, 7, 0.8 + w * 0.2, null, w * 0.4, dl); f.debris.spray(this.chunk, x, y + 0.2, z, 6, 0.9, null, 0, dl); f.sprites.spray(this.spark, x, y + 0.3, z, 4, 1, null, 0, dl); f.mark(this, x, y, z, w * 1.5, life * 2.4, dl); },
    body_(f, p, s, parts, stops, lite) { solid(f, parts, { ...this.chunk, geo: 'rock' }, p, 0.95 * s, 0.95 * s, 6, [0.8, 0.2, 0.5]); if (!lite) { solid(f, parts, { ...this.chunk, geo: 'rock' }, p, 0.42 * s, 0.42 * s, 9, [0, 1, 0], 0.7); ring(f, parts, this, p, 0.72 * s, -0.2 * s); } wake(f, stops, this.line, p, 0.4 * s, 0.4); },
    beam(f, add, hx, w, L) { add(this.line, 1.4, { amp: 0 }); add(this.line2, 0.8, { amp: 0 }); hx(this.line2, w * 1.0, L * 0.12, -4, 0.45); },
    fallBody: { geo: 'rock', w: 1.15, h: 1.15 },
  },
  leaf: {
    burst(f, x, y, z, s, p) { f.debris.spray({ ...this.chunk, shape: 'sphere', speed: [2.6, 5] }, x, y, z, 6, s); f.sprites.spray(this.spark, x, y, z, 6, s, null, 0, 0.03); },
    shock(f, x, y, z, r, t, m) { f.debris.crown({ ...this.grow, geo: 'leaf' }, x, y, z, r * 0.6, 14 + r, 0.7 + r * 0.09, 0.85, 0.75, 1.5, { delay: t * 0.2, wave: 0.14 }); f.debris.spray({ ...this.chunk, shape: 'circle', omega: [1.6, 2.8], pull: -0.5, g: 0, up: [0.6, 1.6], life: [0.8, 1.4], h: 0.5 }, x, y + 0.3, z, 14, 1, null, r * 0.45, t * 0.2); },
    erupt(f, x, y, z, h, w, life, dl) { climb(f, this.line, x, y, z, h, w * 0.5, w * 0.2, 1.3, life, w * 0.26 + 0.08, dl, 0.6); climb(f, this.line, x, y, z, h * 0.85, w * 0.35, w * 0.55, -1.2, life, w * 0.22 + 0.08, dl + 0.05, -0.6); f.debris.crown(this.grow, x, y, z, w * 0.35, 9, h * 0.6, h * 0.62, 0.75, life * 1.3, { delay: dl + 0.03, wave: 0.12 }); f.debris.spray({ ...this.chunk, shape: 'circle', omega: [2, 4], g: 0, up: [0.8, 2.2], h: 0.6, life: [0.6, 1.1] }, x, y + 0.2, z, 6, 0.8, null, w * 0.7, dl + 0.08); f.sprites.spray(this.bits, x, y + h * 0.5, z, 6, 1, null, w * 0.4, dl + 0.1); },
    body_(f, p, s, parts, stops, lite) { solid(f, parts, { ...this.grow, geo: 'spike', emit: 0.1 }, p, 0.5 * s, 1.1 * s, 6); solid(f, parts, this.chunk, p, 0.62 * s, 0.62 * s, 9, [0, 1, 0], 2.4); if (!lite) { solid(f, parts, this.chunk, p, 0.62 * s, 0.62 * s, 9, [0, 1, 0], -2.4); ring(f, parts, this, p, 0.58 * s, -0.25 * s); } wake(f, stops, this.line, p, 0.2 * s, 0.36); },
    beam(f, add, hx, w, L) { hx(this.line, w * 0.55, L * 0.16, -3, 0.5); hx(this.line, w * 0.8, L * 0.16, -3, 0.42); add({ ...this.line2, st: 10, a: this.bits.a, b: this.bits.b, add: 0.7 }, 0.55, { amp: 0 }); hx(this.line2, w * 1.1, L * 0.12, 3, 0.3); },
    fallBody: { geo: 'leaf', w: 1.3, h: 1.9, stick: true },
  },
  magic: {
    burst(f, x, y, z, s, p) { f.hoops.add({ ...this.hoop, tile: S.magic, reveal: 0 }, x, y, z, UP, 0.3 * s, 1.1 * s, 0.5); f.debris.spray(this.chunk, x, y, z, 4, s * 0.9); },
    shock(f, x, y, z, r, t, m) { for (let i = 1; i < 4; i++) f.hoops.add(this.hoop, x, y + i * 0.38, z, UP, r * 0.2, r * (1 - i * 0.2), t * 1.1, i * 0.06); f.sprites.spray(this.bitsRing, x, y + 0.6, z, 9, 1.1, null, r * 0.4, 0.06); },
    erupt(f, x, y, z, h, w, life, dl) { a.set(x, y, z); b.set(x, y + h * 1.5, z); f.strands.line({ ...this.line2, taper: 2, grow: 0.12, tail: 0.6 }, a, b, life, dl, 1, w * 0.4); const P = { ...this.grow, spin: 0 }; f.debris.grow(P, x, z, y, h, w * 1.2, R(0, TAU), 0, life * 1.3, dl, 0.2, 0.2, -0.25); for (let i = 0; i < 3; i++) f.hoops.add(this.hoop, x, y + h * (0.12 + i * 0.36), z, UP, w * 0.25, w * (1.05 - i * 0.24), life * 0.9, dl + i * 0.06, null, i % 2 ? -1.4 : 1.4); f.sprites.spray(this.bitsUp, x, y + 0.2, z, 5, 0.9, null, w * 0.6, dl + 0.08); f.sprites.spray(this.sparkUp, x, y + h * 0.4, z, 7, 0.8, null, w * 0.4, dl + 0.05); },
    body_(f, p, s, parts, stops, lite) { solid(f, parts, this.chunk, p, 0.5 * s, 0.95 * s, 6); if (!lite) { ring(f, parts, this, p, 0.72 * s, -0.12 * s); ring(f, parts, this, p, 0.42 * s, -0.45 * s); } wake(f, stops, this.line2, p, 0.16 * s, 0.36); },
    beam(f, add, hx, w, L) { add(this.line2, 0.8, { amp: 0 }); add(this.line, 1.05, { amp: 0 }); hx({ ...this.line2, a: this.hoop.b }, w * 1.1, L * 0.16, -5, 0.13); },
    fallBody: { geo: 'prism', w: 0.85, h: 1.9, stick: true },
  },
  sky: {
    sprout(f, x, y, z, s) { for (let i = 0; i < 2; i++) climb(f, i ? this.line2 : { ...this.line, grow: 0.5, tail: 0.4 }, x, y + 0.05, z, s * (1.5 - i * 0.3), 0.12 * s, s * (0.5 + i * 0.12), 1.3, 0.7, s * 0.16, i * 0.05, 6 + i); f.sprites.spray(this.puffSoft, x, y + 0.2, z, 1, 0.8 * s); f.debris.spray(this.chunk, x, y + 0.3, z, 1, 0.7 * s); },
    burst(f, x, y, z, s, p) { const q = R(0, TAU); for (let i = 0; i < 2; i++) { a.set(Math.cos(q + i * 1.6), 0.35, Math.sin(q + i * 1.6)).normalize(); b.crossVectors(a, UP).normalize(); c.set(x, y, z); f.strands.arc({ ...this.line, taper: 4 }, c, a, b, 0.95 * s, 0.34 * s, 0, 4.6, 0.36, i * 0.05, null, 5); } },
    shock(f, x, y, z, r, t, m) { for (let i = 0; i < 3; i++) { a.set(1, 0, 0); b.set(0, 0, 1); c.set(x, y + 0.35 + i * 0.4, z); f.strands.arc({ ...this.line, taper: 1, alpha: 0.8 }, c, a, b, r * (0.95 - i * 0.2), r * 0.13, i * 2.1, i * 2.1 + 4.8, t * 1.1, i * 0.05, null, 5); } f.debris.spray(this.chunkRing, x, y + 0.5, z, 5, 0.9, null, r * 0.3); },
    erupt(f, x, y, z, h, w, life, dl) { for (let i = 0; i < 3; i++) climb(f, { ...this.line, grow: 0.5, tail: 0.4 }, x, y + 0.05, z, h * (1.1 - i * 0.12), w * (0.3 + i * 0.13), w * (0.75 + i * 0.22), 1.2, life, w * 0.32, dl + i * 0.05, 5 + i); f.sprites.spray(this.puffRing, x, y + 0.25, z, 7, 0.6 + w * 0.2, null, w * 0.4, dl); f.debris.spray({ ...this.chunk, shape: 'circle', omega: [4, 7], g: 0, up: [1.6, 3.4], h: 0.3, life: [0.6, 1] }, x, y + 0.2, z, 4, 0.8, null, w * 0.6, dl); f.sprites.spray(this.sparkUp, x, y, z, 5, 0.9, null, w * 0.4, dl); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, this.dome, p, 0.32 * s, 0.9); spiral(f, stops, { ...this.line, alpha: 1 }, p, 0.2 * s, 0.34, 0.26 * s, 17, 0); if (!lite) { ring(f, parts, this, p, 0.62 * s, -0.1 * s); spiral(f, stops, this.line, p, 0.2 * s, 0.34, 0.26 * s, 17, Math.PI); } else solid(f, parts, this.chunk, p, 0.6 * s, 0.9 * s, 8); },
    beam(f, add, hx, w, L) { hx(this.line, w * 0.5, L * 0.2, -9, 0.75); hx(this.line, w * 0.8, L * 0.17, -8, 0.6); hx(this.line, w * 1.1, L * 0.14, -7, 0.45); add(this.line2, 0.35, { amp: 0 }); },
    fallBody: { geo: 'feather', w: 1.5, h: 2, stick: true },
  },
  electric: {
    burst(f, x, y, z, s, p) { a.set(x, y, z); for (let i = 0; i < 4; i++) { const q = i * 1.57 + R(0, 1), h = R(-0.5, 0.9); d.set(x + Math.sin(q) * s * 1.1, Math.max(y + h * s, f.floorAt(x, y, z) + 0.05), z + Math.cos(q) * s * 1.1); zap(f, this, a, d, 0.2, 0.1 * s, 1, i * 0.03, i % 2 ? this.line2 : this.line); a.set(x, y, z); } f.sprites.spray(this.bits, x, y, z, 5, s); },
    shock(f, x, y, z, r, t, m) { f.mark(this, x, y, z, r * 0.6, 2.4); for (let i = 0; i < 9; i++) { const q = i / 9 * TAU + R(0, 0.4), rr = r * R(0.75, 1.05); a.set(x + Math.sin(q) * r * 0.1, y + 0.3, z + Math.cos(q) * r * 0.1); const gx = x + Math.sin(q) * rr, gz = z + Math.cos(q) * rr; b.set(gx, f.floorAt(gx, y + 0.5, gz) + 0.1, gz); zap(f, this, a, b, 0.3, 0.13, 2, R(0, 0.14), i % 3 ? this.line : this.line2); } },
    erupt(f, x, y, z, h, w, life, dl) { for (let i = 0; i < 3; i++) { a.set(x + R(-1, 1) * w * 0.9, y + h * 2.2 + 2, z + R(-1, 1) * w * 0.9); b.set(x + R(-1, 1) * w * 0.15, y, z + R(-1, 1) * w * 0.15); zap(f, this, a, b, life * (i ? 0.3 : 0.5), w * (i ? 0.1 : 0.2) + 0.05, i ? 1 : 4, dl + i * 0.08, i === 2 ? this.line2 : this.line); } for (let i = 0; i < 4; i++) { const q = i * 1.57 + R(0, 1); a.set(x, y + 0.15, z); const gx = x + Math.sin(q) * w * 1.2, gz = z + Math.cos(q) * w * 1.2; b.set(gx, f.floorAt(gx, y + 0.4, gz) + 0.08, gz); zap(f, this, a, b, life * 0.4, 0.09, 1, dl + 0.05 + i * 0.03); } f.sprites.spray(this.sparkUp, x, y + 0.1, z, 14, 0.8, null, 0, dl); f.sprites.spray(this.bits, x, y + 0.5, z, 5, 1, null, w * 0.4, dl); f.mark(this, x, y, z, w * 0.9, 2, dl); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, this.dome, p, 0.3 * s, 0.7); wake(f, stops, { ...this.line, st: 7 }, p, 0.34 * s, 0.2); if (!lite) { ring(f, parts, this, p, 0.62 * s, 0); spiral(f, stops, this.line2, p, 0.14 * s, 0.2, 0.2 * s, 40, 0); } },
    beam(f, add, hx, w, L) { const J = Math.min(0.5, 0.16 + w * 0.3); add(this.line, 0.95, { amp: 0.05, taper: 0 }); add({ ...this.line2, st: 10, a: this.puff.a, b: this.puff.b }, 1.3, { amp: 0, alpha: 0.7 }); for (let i = 0; i < 3; i++) { const j = add(i ? this.line2 : this.line, 0.42, { amp: J, taper: 0 }); f.strands.branch(j, R(0.1, 0.4), 0.2, 0.7, 0.5); } },
    fallBody: null,
  },
  fairy: {
    burst(f, x, y, z, s, p) { f.debris.spray({ ...this.chunk, face: true, g: 0, spin: 0, speed: [1.8, 2.4], life: [0.4, 0.55], size: [0.3, 0.36] }, x, y, z, 7, s, null, 0.1 * s); f.debris.spray({ geo: 'star', shape: 'sphere', lift: 1, size: [0.1, 0.2], speed: [2.4, 5], g: -4, life: [0.6, 1.1], spin: [3, 8], a: this.chunk.b, b: this.hoop.b, emit: 0.3 }, x, y, z, 3, s); },
    shock(f, x, y, z, r, t, m) { f.debris.crown(this.grow, x, y, z, r * 0.6, 14 + r, 0.6 + r * 0.07, 0.8, 0.95, 1.4, { delay: t * 0.2, wave: 0.1, jitter: 0.1 }); f.sprites.spray({ ...this.bitsRing, up: [0.8, 2] }, x, y + 0.3, z, 14, 1.1, null, r * 0.45, 0.05); f.decals.add(S.fairy, x, y, z, r * 0.3, r * 0.75, 2.6, { ...this.mark, grow: 0.3 }, 0.1); },
    erupt(f, x, y, z, h, w, life, dl) { const P = this.grow, n = 6, q0 = R(0, TAU); f.debris.crown(P, x, y, z, w * 0.16, n, h * 0.75, h * 0.72, 0.42, life * 1.4, { delay: dl + 0.05, jitter: 0.05, yaw: q0 }); f.debris.crown({ ...P, a: this.line2.a }, x, y, z, w * 0.24, n, h * 0.68, h * 0.72, 0.95, life * 1.4, { delay: dl, jitter: 0.05, yaw: q0 + 0.52 }); climb(f, this.line, x, y, z, h * 1.25, w * 0.6, w * 0.3, 1.2, life, 0.1 + w * 0.05, dl, 1.5); f.sprites.spray(this.sparkUp, x, y + h * 0.3, z, 8, 0.8, null, w * 0.2, dl + 0.12); f.debris.spray({ geo: 'star', shape: 'up', spread: 0.5, size: [0.12, 0.2], speed: [2.6, 4.4], g: -6, life: [0.7, 1.1], spin: [3, 8], a: this.chunk.b, b: this.hoop.b, emit: 0.3 }, x, y + h * 0.4, z, 3, 1, null, 0, dl + 0.12); },
    body_(f, p, s, parts, stops, lite) { solid(f, parts, { geo: 'star', a: this.chunk.b, b: this.hoop.b, emit: 0.35 }, p, 0.72 * s, 0.72 * s, 7); spiral(f, stops, this.line, p, 0.12 * s, 0.4, 0.17 * s, 11, 0); if (!lite) { ring(f, parts, this, p, 0.62 * s, -0.15 * s); spiral(f, stops, this.line2, p, 0.12 * s, 0.4, 0.17 * s, 11, Math.PI); } },
    beam(f, add, hx, w, L) { add({ ...this.line2, st: 10, a: this.line.a, b: this.line.b, add: 0.7 }, 0.8, { amp: 0 }); hx(this.line, w * 0.8, L * 0.15, -4, 0.3); hx(this.line2, w * 0.95, L * 0.15, -4, 0.24); hx({ ...this.line, a: this.hoop.b }, w * 0.6, L * 0.12, 4, 0.12); },
    fallBody: { geo: 'star', w: 0.95, h: 0.95 },
  },
  dark: {
    burst: null, // signs.js hit()
    shock(f, x, y, z, r, t, m) { f.decals.add(28, x, y, z, r * 0.4, r * 1.15, 0.9 + r * 0.04, { a: this.line.a, b: this.line.b, alpha: 0.85, grow: 0.25, fadeIn: 0.04, fadeOut: 0.35 }); const n = 6; for (let i = 0; i < n; i++) { const q = i / n * TAU + R(-0.2, 0.2), d = r * 0.6, gx = x + Math.sin(q) * d, gz = z + Math.cos(q) * d; tongue(f, { ...this.line, taper: 1 }, gx, f.floorAt(gx, y + 0.8, gz), gz, 0.6 + r * R(0.14, 0.24), 0.22 + r * 0.04, q, 1, 0.6, t * 0.25 + R(0, 0.05), 0.3); } f.debris.spray({ ...this.grow, shape: 'ring', lift: 1.1, size: [0.3, 0.55], speed: [2.4, 5], g: -3, life: [0.9, 1.5], spin: [2, 7] }, x, y + 0.3, z, 5, m * 0.8, null, r * 0.3); },
    erupt(f, x, y, z, h, w, life, dl) { for (let i = 0; i < 5; i++) { const q = i * 1.57 + R(-0.3, 0.3), d = w * (i ? 0.3 : 0); tongue(f, { ...this.line, taper: 1, grow: 0.4, tail: 0.5 }, x + Math.sin(q) * d, y, z + Math.cos(q) * d, h * (i ? R(0.75, 1.1) : 1.4), w * (i ? 0.42 : 0.7), q, i ? 0.6 : 0.08, life * (i ? 1 : 1.15), dl + i * 0.02, 0.35); } f.debris.spray({ ...this.grow, shape: 'ring', lift: 1.4, size: [0.28, 0.5], speed: [2.4, 5], g: -3, life: [0.9, 1.5], spin: [2, 7] }, x, y + 0.3, z, 3, 0.8, null, w * 0.4, dl); f.sprites.spray(this.sparkUp, x, y + h * 0.4, z, 6, 0.9, null, w * 0.3, dl + 0.1); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, this.core, p, (lite ? 0.33 : 0.44) * s, 0.12); wake(f, stops, this.line, p, (lite ? 0.42 : 0.66) * s, 0.4); if (!lite) { ring(f, parts, this, p, 0.78 * s, -0.2 * s); spiral(f, stops, this.line2, p, 0.1 * s, 0.4, 0.5 * s, 13, 0); } },
    beam(f, add, hx, w, L) { add(this.ray, 1.35, { amp: 0 }); hx(this.line, w * 1.5, L * 0.12, -4, 0.42); hx(this.line2, w * 1.6, L * 0.12, 4, 0.1); },
    fallBody: null,
  },
  light: {
    burst(f, x, y, z, s, p) { f.hoops.add({ ...this.hoop, tile: S.light }, x, y, z, null, 0.4 * s, 1.7 * s, 0.55, 0.04); f.sprites.spray({ ...this.bits, shape: 'sphere', speed: [0.6, 1.2] }, x, y, z, 6, s * 0.9); },
    shock(f, x, y, z, r, t, m) { f.decals.add(S.light, x, y, z, r * 0.4, r * 0.8, t * 2.4, { ...this.mark, grow: 0.5, reveal: 0 }, 0.08); f.sprites.spray({ ...this.moteCol, up: [1, 2.6], life: [0.7, 1.3] }, x, y, z, 14, 1.2, null, r * 0.8, 0.1); },
    erupt(f, x, y, z, h, w, life, dl) { a.set(x, y + h * 2.4 + 3, z); b.set(x, y - 0.1, z); const P = { ...this.line, taper: 0, grow: 0.1, tail: 1 }; f.strands.line({ ...P, alpha: 0.75 }, a, b, life, dl, 1, w * 0.62); f.strands.line({ ...P, a: this.line.b }, a, b, life * 0.8, dl + 0.03, 1, w * 0.22); f.walls.add({ ...this.wall, alpha: 0.75 }, x, y, z, w * 0.3, w * 0.75, h * 0.9, life * 0.9, { delay: dl }); f.decals.add(S.light, x, y, z, w * 0.4, w * 1.2, life * 1.2, { ...this.mark, grow: 0.3 }, dl); f.sprites.spray({ ...this.moteCol, up: [1.2, 3] }, x, y, z, 9, 1, null, w * 0.6, dl + 0.05); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, this.dome, p, 0.24 * s, 2); wake(f, stops, this.line, p, 0.24 * s, 0.26); wake(f, stops, { ...this.line2, a: this.line.b }, p, 0.09 * s, 0.34); if (!lite) ring(f, parts, this, p, 0.66 * s, -0.1 * s); },
    beam(f, add, hx, w, L) { add({ ...this.line, b: this.line.a }, 1.35, { amp: 0, alpha: 0.6 }); add(this.line, 0.55, { amp: 0 }); hx(this.line2, w * 1.15, L * 0.1, -2, 0.1); hx(this.line2, w * 0.85, L * 0.1, 2.4, 0.07); },
    fallBody: null,
  },
  poison: {
    burst(f, x, y, z, s, p) { f.sprites.spray(this.bits, x, y, z, 6, s, null, 0.1, 0.03); f.debris.spray({ ...this.chunk, shape: 'sphere', a: this.line2.a }, x, y, z, 4, s * 0.8); },
    shock(f, x, y, z, r, t, m) { f.mark(this, x, y, z, r * 0.8, 3.4); f.sprites.spray({ ...this.bitsRing, speed: [1.4, 3], up: [0.8, 2] }, x, y + 0.3, z, 14, 1.2, null, r * 0.4, 0.05); f.debris.crown(this.grow, x, y, z, r * 0.6, 7 + r * 0.6, 0.55 + r * 0.05, 0.75, 0.3, 1.9, { delay: t * 0.3, wave: 0.2, jitter: 0.5 }); },
    erupt(f, x, y, z, h, w, life, dl) { f.debris.grow(this.grow, x, z, y, h * 0.8, w * 1.1, R(0, TAU), 0.06, life * 1.5, dl, 0.24); f.debris.crown(this.grow, x, y, z, w * 0.6, 5, h * 0.42, w * 0.62, 0.3, life * 1.45, { delay: dl + 0.06, wave: 0.16, jitter: 0.4 }); f.sprites.spray(this.puffUp, x, y + h * 0.4, z, 5, 0.9 + w * 0.2, null, w * 0.5, dl + 0.12); f.sprites.spray(this.bitsUp, x, y + 0.2, z, 7, 1, null, w * 0.5, dl + 0.05); f.debris.spray(this.chunk, x, y + 0.2, z, 4, 0.8, null, 0, dl); tongue(f, this.line, x + 0.15 * w, y, z, h * 0.7, w * 0.2, R(0, TAU), 0.7, life * 0.7, dl, 0.3); },
    body_(f, p, s, parts, stops, lite) { orb(f, parts, { ...this.dome, alpha: 1 }, p, 0.34 * s, 0.7); orb(f, parts, { ...this.dome, a: this.line2.a, alpha: 0.9 }, p, 0.2 * s, 0.9); wake(f, stops, this.line, p, 0.22 * s, 0.34); if (!lite) ring(f, parts, this, p, 0.54 * s, -0.15 * s); },
    beam(f, add, hx, w, L) { add(this.line, 1.05, { amp: 0 }); hx(this.line2, w * 0.9, L * 0.16, -5, 0.3); hx(this.line, w * 1.05, L * 0.12, -4, 0.2); },
    fallBody: { geo: 'drop', w: 0.8, h: 1.1, a: 'acc' },
  },
};

/** One thing of the class drops from the sky onto a spot and lands after T seconds. */
export function fall(f, k, p, T, size, delay = 0, impact = true) {
  const x = p.x, y = p.y, z = p.z, h = 11, ang = R(0, TAU), lean = k.cls === 'light' || k.cls === 'electric' ? 0 : 2.6, sx = x + Math.sin(ang) * lean, sz = z + Math.cos(ang) * lean, B = k.fallBody;
  if (k.sign?.fall) k.sign.fall(f, k, x, y, z, sx, sz, h, T, size, delay);
  else if (B) { const t = T, vx = (x - sx) / t, vz = (z - sz) / t, vy = -(h) / t; c.set(vx, vy, vz).normalize(); const q = new THREE.Quaternion().setFromUnitVectors(UP, c); if (B.stick) { /* geometry base sits behind the tip: shift so that the tip meets the ground */ }
    const P = { ...(k.grow && B.geo === k.grow.geo ? k.grow : k.chunk), geo: B.geo, g: -0.05, vary: 0.1, spin: B.stick ? 0 : 6, axis: undefined }; if (B.a) P.a = k.c(B.a, 0.9); if (B.geo === 'star') { P.a = k.chunk.b; P.b = k.hoop.b; P.emit = 0.3; }
    const L = B.stick ? B.h * size * 0.82 : 0; f.debris.one(P, sx - c.x * L, y + h - c.y * L, sz - c.z * L, vx, vy, vz, B.stick ? T + 0.9 : T, B.w * size, B.h * size, B.w * size, q, delay, B.stick ? y - c.y * L : -1e4, 0, 0, 0, 0, B.stick ? 3 : 4);
    a.set(sx, y + h, sz); b.set(x, y + 0.2, z); f.strands.line({ ...k.line, taper: 1, grow: 1, tail: 0.16, amp: 0 }, a, b, T * 1.0, delay + 0.02, 1, (B.trail || 0.34) * size); if (B.trail) f.strands.helix({ ...k.line, taper: 1, grow: 1, tail: 0.2 }, a, b, 0.5 * size, 0.42 * size, 1.6, T, delay + 0.03, 1, 6, 0.3 * size); }
  else if (k.cls === 'electric') f.after(delay + T - 0.02, () => { a.set(x + R(-1, 1), y + h, z + R(-1, 1)); b.set(x, y, z); zap(f, k, a, b, 0.3, 0.26 * size, 4); a.set(x + R(-1.6, 1.6), y + h, z + R(-1.6, 1.6)); zap(f, k, a, b, 0.2, 0.12 * size, 1, 0.07, k.line2); });
  else { a.set(x, y + h + 5, z); b.set(x, y, z); f.strands.line({ ...k.line, taper: 0, grow: T / (T + 0.45), tail: 0.75, alpha: 0.85 }, a, b, T + 0.45, delay, 1, 0.42 * size); }
  if (impact) f.after(delay + T, () => land(f, k, x, y, z, size));
}
export function land(f, k, x, y, z, s) { a.set(x, y + 0.35 * s, z); f.hoops.add(k.hoop, x, y + 0.12, z, UP, 0.3 * s, 1.6 * s, 0.5); f.walls.add(k.wall, x, y, z, 0.2 * s, 1.35 * s, 0.75 * s, 0.42); f.sprites.spray(k.sparkUp, x, y + 0.1, z, 8, 0.8 * s); f.sprites.spray(k.bitsUp, x, y + 0.15, z, 4, 0.8 * s, null, 0.2); f.sprites.spray(k.puffRing, x, y + 0.2, z, 4, 0.6 * s, null, 0.3 * s); f.debris.spray(k.chunk, x, y + 0.15, z, 3, 0.75 * s); f.mark(k, x, y, z, 1.1 * s, 2); f.lights.add(a, k.light, 0.5 * s, 0.25); }

/** something small that shoots up where a wave has passed: grown pieces, or a jet of the element */
function sprout(f, x, y, z, s, life = 0.95) { f.debris.crown(this.grow, x, y, z, 0.35 * s, 3, 0.8 * s, 0.5 * s, 0.5, life, { jitter: 0.6 }); }
function jet(f, x, y, z, s, life = 0.95) { for (let i = 0; i < 2; i++) tongue(f, this.line, x + R(-0.3, 0.3) * s, y, z + R(-0.3, 0.3) * s, s * R(0.7, 1.3), s * R(0.2, 0.34), R(0, TAU), 0.35, life * 0.6, i * 0.05, 0.25); f.sprites.spray(this.bitsUp, x, y + 0.15, z, 1, 0.8 * s); }
export function extras(kits) { for (const k of Object.values(kits)) { Object.assign(k, X[k.cls]); k.sign = SIGNS[k.cls] || {}; k.shade ||= { st: 10 + IDX[k.cls], a: k.c('main', 1), b: k.c('hot', 1.1), add: 0.3 }; if (k.sign.head) { const own = k.body_; k.body_ = function (f, p, s, parts, stops, lite) { own.call(this, f, p, s, parts, stops, lite); this.sign.head(f, this, parts, p, s, lite); }; } if (!k.sprout) k.sprout = k.grow ? sprout : jet; k.puffSoft = { ...k.puff, alpha: (k.puff.alpha ?? 1) * 0.6, life: [0.35, 0.7], over: 0 }; k.fang = k.grow && ['spike', 'shard'].includes(k.grow.geo) ? { ...k.grow, vary: 0.08 } : { geo: 'spike', a: k.c('main', 0.95), b: k.c('hot', 1), emit: k.add > 0.3 ? 0.6 : 0.2 }; const w = k.c(k.cls === 'dark' ? 'acc' : 'main', 1), m = Math.max(...w); k.warn = w.map((v) => 0.12 + (v / m) * 0.95); } return kits; }
