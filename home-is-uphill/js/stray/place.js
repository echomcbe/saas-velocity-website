// What people have built on The Stray: two cottages, a boat turned upside down, a rope over the sea and a tower with no light in it.
import * as T from '../../vendor/three.module.js';
const RAW = [1.25, 1.2, 1.15], WHITE = [3.4, 3.35, 3.2], GREEN = [1, 1.7, 1.1], BLUE = [.8, 1.5, 2.2], MUST = [3.1, 2.1, .7], V = T.Vector3;
export function build(v) {
  const L = v.land, at = n => L.places.find(p => p.name === n), H = -Math.PI / 2; v.pier = { x0: 9000, x1: 9001, z: 9000, w: 1, y: 0 };
  // the first fire, under the arch
  { const p = at('arch'); v.open('arch', p.x, p.z, 160); v.fire(p.x, p.z, .9); }
  // Hesper's cottage: low, whitewashed, everything numbered
  { const p = at('hesper'); v.open('hesper', p.x, p.z, 420); const h = v.house({ x: p.x - 9, z: p.z - 3, yaw: Math.PI / 2 - .25, w: 7.4, d: 5, h: 2.3, rise: 2.3, stoneGable: true, tint: WHITE, door: .7, doorTint: MUST, shutter: MUST, trim: [1.5, 1.35, 1.2], over: .42, wins: [[0, -1.6, .8, .75, .8], [1, 0, .8, .7, .8], [3, 0, .8, .7, .8]], chim: -.36, roofTint: [.7, .72, .62] }); v.spots.hesper = h.at(1, 0, 5); v.lampAt(h.at(1.75, 1.5, 2.72)); v.fire(p.x, p.z + 1); v.sitAt('hesper', 'trunk', p.x - 2.1, p.z + .4, p.x, p.z + 1, .74, .02); v.put('bench', p.x + .6, p.z + 3.4, Math.PI, 1.25); v.put('barrel', p.x - 5.6, p.z + 2.2, 0, .95); v.put('basket', p.x - 3.6, p.z - 2.8, 1, 1.2); v.put('bucket', p.x - 5.2, p.z + 3.1, 0, 1); v.post(p.x + 5.5, p.z - 4.5); }
  // the museum: Pell's boat, keel up
  { const p = at('pell'); v.open('pell', p.x, p.z, 300); v.fire(p.x + 1.5, p.z + 3.5, .9); v.sitAt('pell', 'trunk', p.x + .3, p.z + 1.7, p.x + 1.5, p.z + 3.5, .8, .02); v.put('crate', p.x + 4.6, p.z + 1.2, .4, 1.1); v.put('barrel', p.x + 5.4, p.z + 2.4, 0, .9); v.put('basket', p.x - 2.2, p.z + 4.6, .4, 1.1); v.post(p.x + 4.2, p.z + 6.4); }
  // Corwin's yard: everything stacked by size
  { const p = at('corwin'); v.open('corwin', p.x, p.z, 420); const h = v.house({ x: p.x + 9, z: p.z - 1, yaw: -Math.PI / 2 - .12, w: 9, d: 5.8, h: 2.9, rise: 2.7, stoneGable: true, door: -.9, doorTint: BLUE, shutter: BLUE, wins: [[0, 1.6, .9, .9, 1], [0, 3.1, .9, .7, 1], [1, 0, .9], [3, 0, .9], [3, 0, 3.2, .6, .7]], chim: .33, roofTint: [.6, .62, .68], porch: true }); v.spots.corwin = h.at(-.6, .1, 5.8); v.lampAt(h.at(-1.95, 1.75, 5)); v.fire(p.x - 1, p.z + 1); v.sitAt('corwin', 'trunk', p.x + 1.3, p.z + .4, p.x - 1, p.z + 1, .66, .02); for (let i = 0; i < 4; i++) v.put('barrel', p.x + 2.6 + i * .95, p.z - 9.4, i, 1.05 - i * .07); for (let i = 0; i < 3; i++) for (let j = 0; j < 3 - i; j++) v.put('trunk', p.x - 5.8 + j * .62 + i * .31, p.z - 7.6, .02, 1.1, i * .42 - .02); v.put('bench', p.x - 3.6, p.z + 2.6, Math.PI / 2 + .3, 1.35); v.put('crate', p.x + 1.2, p.z - 9.2, .1, 1.2); v.post(p.x - 7.5, p.z + 5); }
  tower(v, at('tower'));
}
// The tower: round, white once, a gallery with a rail, and a lamp room of glass.
function tower(v, p) {
  v.open('tower', p.x, p.z, 2600); const G = v.G, L = v.land, y = L.at(p.x, p.z), N = 28, m = G.m.stone; m.M.makeTranslation(p.x, y, p.z); const R = h => 3.7 - h * .072, ring = (h0, h1, r0, r1, t, M = m) => { for (let i = 0; i < N; i++) { const a = i / N * 6.2832, b = (i + 1) / N * 6.2832, q = (r, k) => [Math.sin(k) * r, 0, Math.cos(k) * r], P = (r, k, h) => { const e = q(r, k); return [e[0], h, e[2]]; }; M.quad(P(r0, a, h0), P(r0, b, h0), P(r1, b, h1), P(r1, a, h1), { tint: t }); } };
  ring(-3, 0, 3.95, 3.85, [.8, .8, .82]); for (let i = 0; i < 9; i++) { const a = i * 2, b = a + 2; ring(a, b, R(a), R(b), i === 4 || i === 5 ? [2.5, .75, .55] : WHITE); } ring(18, 18.35, R(18) + .1, 3.35, [.9, .9, .9]); ring(18.35, 18.55, 3.35, 3.35, [.75, .75, .75]); for (let i = 0; i < N; i++) { const a = i / N * 6.2832, b = (i + 1) / N * 6.2832; m.quad([0, 18.55, 0], [Math.sin(a) * 3.35, 18.55, Math.cos(a) * 3.35], [Math.sin(b) * 3.35, 18.55, Math.cos(b) * 3.35], [0, 18.55, 0], { tint: [.8, .8, .8], tri: 1 }); }
  v.solid(p.x, p.z, 4); v.groups[v.groups.length - 1].top = y + 18.55;
}
