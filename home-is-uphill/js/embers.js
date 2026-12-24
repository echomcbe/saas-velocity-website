// Ten cold fires hidden beside the trail. Light one and it is yours: a place to rest, cook, sew, and wake up if the mountain wins.
import * as T from '../vendor/three.module.js';
import { real } from './air.js';
import { WINDS } from './wind.js';
import W from './words-camps.js';
import { dig } from './sea.js';
import { ROPE } from './meet.js';
import { ISLE } from './isle.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v));
// k: which trail. i: which point of it you leave from.
const KETTLE = [
  { id: 'cove', name: 'The boat fire', line: 'Somebody turned a boat over here and slept beside it.', x: -391.2, z: 932, k: 0, i: 42, flag: [.40, .052, .036] },
  { id: 'forest', name: 'Big Root', line: 'Cold ashes, and a dry place under the root.', x: -138.2, z: 1030.4, k: 1, i: 43, flag: [.52, .30, .045] },
  { id: 'rock', name: 'The leaning rock', line: 'A roof made of one stone. Somebody has used it lately.', x: 9, z: 653.6, k: 2, i: 25, flag: [.055, .14, .24] },
  { id: 'birches', name: 'The quiet ring', line: 'Out of the wind at last. Somebody else thought so too.', x: -20, z: 262, k: 2, i: 209, flag: [.40, .052, .036] },
  { id: 'windwall', name: 'The wind wall', line: 'Knee high, stacked in a hurry, and it works.', x: -201, z: 10.3, k: 3, i: 132, flag: [.52, .30, .045] },
  { id: 'snowhollow', name: 'The snow hollow', line: 'A hole in the wind, just big enough for three.', x: -10.3, z: -132.6, k: 4, i: 72, flag: [.40, .052, .036] },
  { id: 'look', name: 'The long look', line: 'You can see the whole way you have come. It looks shorter from here.', x: 145, z: 618.9, k: 2, i: 65, flag: [.52, .30, .045] },
  { id: 'kettle', name: 'The left-behind kettle', line: 'A kettle on a stone, and nobody to say whose.', x: 32.4, z: 344.8, k: 2, i: 171, flag: [.055, .14, .24] },
  { id: 'chair', name: 'The stone chair', line: 'A rock with a back to it, turned to the last of the sun.', x: -89.2, z: 128.5, k: 3, i: 30, flag: [.40, .052, .036] },
  { id: 'door', name: 'The hut that blew away', line: 'Four posts, a ring of stones, and a door lying flat in the snow.', x: -114.7, z: -60.5, k: 4, i: 28, flag: [.52, .30, .045] } ];
export const HIDDEN = ISLE.main ? KETTLE : ISLE.fires;
export const NOTES = Object.fromEntries(W.notes.map(n => [n.id, n]));
// A level place to sit, dug into the hillside. Called once, right after the heights are read.
export function level(L) {
  if (ISLE.main) dig(L); // the two bays of sand beside the pier
  const n = L.n, c = L.cell, R = 11, r = 4.6; for (const q of [...HIDDEN, ...(ISLE.main ? [{ id: 'ropecamp', x: ROPE.x, z: ROPE.z, k: 4, i: 122 }] : [])]) { const y = L.at(q.x, q.z), at = []; for (let j = Math.floor((q.z - R) / c + n / 2); j <= Math.ceil((q.z + R) / c + n / 2); j++) for (let i = Math.floor((q.x - R) / c + n / 2); i <= Math.ceil((q.x + R) / c + n / 2); i++) { const u = clamp((R - Math.hypot((i - n / 2) * c - q.x, (j - n / 2) * c - q.z)) / (R - r), 0, 1), k = u * u * (3 - 2 * u); at.push([j * n + i, k]); } for (const [i, k] of at) L.h[i] = L.h[i] * (1 - k) + y * k; const t = L.trail[q.k][q.i]; L.places.push({ name: q.id, x: q.x, z: q.z, hidden: 1, tx: t[0], tz: t[1] }); }
}
// Where you may walk: from the trail to the fire, and around it.
export const ways = L => HIDDEN.flatMap(q => { const [a, b] = L.trail[q.k][q.i], d = Math.hypot(q.x - a, q.z - b), o = [[q.x, q.z, 11, q.k]]; for (let s = 0; s < d; s += 4) o.push([a + (q.x - a) * s / d, b + (q.z - b) * s / d, 6.5, q.k]); return o; });
// Everything around the fires. v: the village, which has the wood, the stones and the tools.
export function camps(v) {
  const L = v.land; v.embers = []; for (const q of HIDDEN) {
    const G = v.open(q.id, q.x, q.z, 60), t = L.trail[q.k][q.i], a0 = Math.atan2(t[0] - q.x, t[1] - q.z), at = (a, d) => [q.x + Math.sin(a0 + a) * d, q.z + Math.cos(a0 + a) * d], S = v.spots[q.id] = { x: q.x, z: q.z, a0, seats: [] };
    v.put('firepit', q.x, q.z, a0, .86); v.wood(q.x, q.z, .86); v.solid(q.x, q.z, .72); v.embers.push({ id: q.id, p: V(q.x, L.at(q.x, q.z) + .2, q.z) }); for (const [a, s] of [[1.5, 1.12], [-1.75, 1.2], ...(q.id === 'door' ? [[-.2, 1.05]] : [])]) { const [x, z] = at(a, 2); v.put('trunk', x, z, a0 + a, s, -.04); S.seats.push({ x, z, yaw: a0 + a + Math.PI, h: v.kit.trunk.size.y * s - .04 }); v.solid(x, z, .5); }
    const boulder = (a, d, s, sink = .2, k = 'boulder1', tilt = 0, up = 0) => { const [x, z] = at(a, d), y = L.at(x, z) - v.kit[k].size.y * s * sink + up; (G.put[k] || (G.put[k] = [])).push({ M: new T.Matrix4().compose(V(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(tilt, a0 + a * 1.7, 0, 'YXZ')), V(s, s, s)) }); { const R = Math.max(v.kit[k].size.x, v.kit[k].size.z) * s * .4; (S.rocks || (S.rocks = [])).push({ x, z, r: R }); } if (!up) v.solid(x, z, Math.max(v.kit[k].size.x, v.kit[k].size.z) * s * .4, v.kit[k].size.y * s * (1 - sink)); };
    // the box with the scrap of paper: a flat stone with a tin on it, next to a seat
    { const [x, z] = at(2.55, 2.35), m = G.m.stone, y = L.at(x, z); m.M.makeRotationY(a0 + .5).setPosition(x, y, z); m.box(0, -.12, 0, .62, .24, .46, { tint: [.62, .64, .68] }); S.box = { x, z, y: y + .12, yaw: a0 + .5 }; v.solid(x, z, .26); }
    // the pole with the cloth, so there is something to see from the trail
    { const [x, z] = at(.55, 4.3), y = L.at(x, z), m = G.m.plank; m.M.makeRotationY(1).setPosition(x, y, z); m.box(0, -.5, 0, .052, 3.75, .052, { tint: [1.5, 1.35, 1.15] }); v.solid(x, z, .14); for (let i = 0; i < 7; i++) { const a = i * 1.05, d = .15; v.put('stone', x + Math.sin(a) * d, z + Math.cos(a) * d, a * 2.3, 1.7 + (i % 3) * .35, i < 6 ? -.02 : .07); } S.flag = V(x, y + 3.18, z); S.tint = q.flag; }
    // and a short stick with a strip of the same cloth, where you leave the trail
    { const d = Math.hypot(q.x - t[0], q.z - t[1]), x = t[0] + (q.x - t[0]) / d * 2.7, z = t[1] + (q.z - t[1]) / d * 2.7, y = L.at(x, z), m = G.m.plank; m.M.makeRotationY(.4).setPosition(x, y, z); m.box(0, -.4, 0, .038, 1.62, .038, { tint: [1.5, 1.35, 1.15] }); v.solid(x, z, .1); S.strip = V(x, y + 1.14, z); }
    if (q.id === 'cove') { const [x, z] = at(2.9, 5.1); v.boat(x, z, a0 + 1.2, 4.6, [.5, .85, 1.05], [1.6, 1.5, 1.3], L.at(x, z) + .58, Math.PI - .2); v.solid(x, z, 1.2); for (const g of [-1, 1]) v.solid(x + Math.sin(a0 + 1.2) * g * 1.3, z + Math.cos(a0 + 1.2) * g * 1.3, .9); const [bx, bz] = at(-2.5, 4.2); v.put('barrel', bx, bz, 1, .9); v.put('bucket', bx + .8, bz + .5, 0, 1); v.solid(bx, bz, .45); }
    if (q.id === 'forest') { const [x, z] = at(-2.7, 4.6); v.put('stump', x, z, .4, 2.5, -.16); v.solid(x, z, 1); const [a, b] = at(2.9, 5.4); v.put('trunk', a, b, a0 + .3, 2.3, -.2); v.solid(a, b, .9); const [c, d] = at(-2.25, 3.5); for (let i = 0; i < 3; i++) v.put('trunk', c + i * .1, d - i * .05, a0 + 1.1, .36, i * .17 - .04); }
    if (q.id === 'rock') { boulder(3.05, 5.2, 2.6, .22, 'boulder2'); boulder(2.45, 5.6, 2.2, .2, 'boulder1'); boulder(-2.6, 5.3, 2.1, .2, 'boulder1'); { const K = v.kit.boulder2.size, [x, z] = at(2.78, 4.7), [px, pz] = at(3.05, 5.2), [ex, ez] = at(2.45, 5.6), top = Math.min(L.at(px, pz) + K.y * 2.6 * .78, L.at(ex, ez) + v.kit.boulder1.size.y * 2.2 * .8); const s = V(5.2 / K.x, .95 / K.y, 3.9 / K.z); (G.put.boulder2 || (G.put.boulder2 = [])).push({ M: new T.Matrix4().compose(V(x, top - .42, z), new T.Quaternion().setFromEuler(new T.Euler(.2, a0 + 2.78, .05, 'YXZ')), s) }); } }
    if (q.id === 'look') { for (const [a, d, s, k] of [[2.9, 5.6, 1.7, 'boulder2'], [-2.55, 5.4, 1.2, 'boulder1']]) boulder(a, d, s, .32, k); const [x, z] = at(-2.2, 3.7); v.put('stump', x, z, .8, .62, -.03); v.solid(x, z, .5); const [c, d] = at(-.62, 1.15); v.put('cup', c, d, 0, 1.1); }
    if (q.id === 'kettle') { boulder(2.95, 5.5, 1.3, .3); const [x, z] = at(-2.45, 2.5); { const m = G.m.stone, y = L.at(x, z); m.M.makeRotationY(a0 + 1).setPosition(x, y, z); m.box(0, -.14, 0, .5, .34, .42, { tint: [.6, .62, .66] }); v.solid(x, z, .32); (G.put.teapot || (G.put.teapot = [])).push({ M: new T.Matrix4().compose(V(x, y + .2, z), new T.Quaternion().setFromAxisAngle(V(0, 1, 0), a0 + 2), V(1.25, 1.25, 1.25)) }); } const [c, d] = at(2.05, 4.4); v.put('basket', c, d, 1, 1.1); }
    if (q.id === 'chair') { boulder(3.05, 3.3, 1.05, .42, 'boulder1'); boulder(3.05, 4.75, 1.75, .16, 'boulder2'); boulder(-2.5, 5.7, 1.2, .3); }
    if (q.id === 'door') { const m = G.m.plank, [ox, oz] = at(Math.PI, 6.2), ca = Math.cos(a0 + .3), sa = Math.sin(a0 + .3); [[-1.5, -1.2], [1.5, -1.2], [1.5, 1.2], [-1.5, 1.2]].forEach(([a, d], i) => { const x = ox + a * ca + d * sa, z = oz - a * sa + d * ca, y = L.at(x, z), h = [2.3, 1.5, 2.05, .8][i]; m.M.makeRotationY(a0 + .3).setPosition(x, y, z); m.box(0, -.5, 0, .16, h + .5, .16, { tint: [.8, .74, .7] }); v.solid(x, z, .2); }); const [x, z] = at(-2.1, 4.1), y = L.at(x, z); m.M.compose(V(x, y + .035, z), new T.Quaternion().setFromEuler(new T.Euler(.05, a0 + .9, -.035, 'YXZ')), V(1, 1, 1)); for (let i = 0; i < 5; i++) m.box((i - 2) * .172, 0, 0, .166, .045, 1.95, { tint: [.62, .22, .16] }); for (const j of [-.62, .62]) m.box(0, .045, j, .84, .03, .13, { tint: [.5, .19, .14] }); m.box(.3, .05, .05, .05, .06, .13, { tint: [.4, .4, .42] }); boulder(3, 5.9, 1.5, .34, 'boulder2'); }
    if (q.id === 'birches') { for (const [a, d, s] of [[2.7, 5.6, 1.5], [-2.5, 5.2, 1.1], [1.9, 5.8, .9]]) boulder(a, d, s, .3); const [x, z] = at(-2.2, 3.6); v.put('basket', x, z, 1, 1.1); }
    if (q.id === 'windwall' || q.id === 'snowhollow') { const n = 7, w = DIRYAW, pts = []; for (let i = 0; i <= n; i++) { const a = w + (i / n - .5) * 2.5; pts.push([q.x + Math.sin(a) * 3.7, q.z + Math.cos(a) * 3.7]); } v.wall(pts, q.id === 'windwall' ? .95 : .7); boulder(2.4, 6, 1.4, .35); if (q.id === 'snowhollow') { boulder(-2.6, 5.6, 2.1, .3, 'boulder2'); boulder(3.1, 5.8, 1.8, .3); } }
  }
}
// The wind blows towards (.93, .37), so the wall stands on the side it comes from.
const DIRYAW = Math.atan2(-.93, -.37);
// The cloths on the poles and the tins. They are drawn by themselves because they move or open.
export class Embers {
  constructor(scene, village) {
    this.v = village; this.g = new T.Group(); scene.add(this.g); const g = new T.PlaneGeometry(1.15, .34, 18, 3).translate(.575, 0, 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i) / 1.15; p.setY(i, p.getY(i) * (1 - u * .72)); } const M = real(new T.MeshStandardMaterial({ roughness: .95, side: T.DoubleSide, vertexColors: false }), { key: 'pennant', vHead: 'uniform float uTime, uWind;' + WINDS, vert: '{ vec2 at0 = instanceMatrix[3].xz; float x = position.x, w = clamp(.35 + gustW(at0, uTime) * (.5 + uWind * .5), .2, 1.6), lift = clamp(w * .9, .0, 1.), t = uTime * (5. + 2.5 * w) + at0.x; float dr = (1. - lift) * 1.15; transformed.x = x * cos(dr); transformed.y += -x * sin(dr) - x * x * .1; transformed.z += (sin(x * 6.5 - t) * .13 + sin(x * 13. - t * 1.7 + position.y * 6.) * .035) * x * (.4 + w * .6); }', color: 'diffuseColor.rgb *= .95 + .05 * sin(vWp.y * 900.) * sin((vWp.x + vWp.z) * 900.);' });
    const f = this.flags = new T.InstancedMesh(g, M, HIDDEN.length * 2), yaw = new T.Quaternion().setFromAxisAngle(V(0, 1, 0), Math.atan2(-.37, .93)), C = new T.Color(); HIDDEN.forEach((q, i) => { const s = village.spots[q.id]; for (const [k, at, z] of [[i, s.flag, 1], [i + HIDDEN.length, s.strip, .42]]) { f.setMatrixAt(k, new T.Matrix4().compose(at, yaw, V(z, z, z))); f.setColorAt(k, C.setRGB(...s.tint)); } }); f.castShadow = true; f.frustumCulled = false; this.g.add(f);
    const tin = real(new T.MeshStandardMaterial({ color: 0x3f5a4c, metalness: .45, roughness: .5 }), { key: 'tin' }); this.tins = {}; for (const q of HIDDEN) { const s = village.spots[q.id].box, o = new T.Group(), b = new T.Mesh(new T.BoxGeometry(.24, .085, .16), tin), l = new T.Mesh(new T.BoxGeometry(.25, .022, .17).translate(0, .011, .085), tin); b.position.y = .042; l.position.set(0, .085, -.085); b.castShadow = l.castShadow = b.receiveShadow = true; o.add(b, l); o.position.set(s.x, s.y, s.z); o.rotation.y = s.yaw + .3; o.userData.lid = l; this.g.add(o); this.tins[q.id] = o; }
  }
  open(id, on) { this.tins[id].userData.lid.rotation.x = on ? -1.9 : 0; }
  // Which fires burn, and which boxes have been opened.
  set(t) { for (const q of HIDDEN) { this.v.kindle(q.id, t.lit.includes(q.id)); this.open(q.id, t.told.includes('nt-' + q.id)); } }
}
