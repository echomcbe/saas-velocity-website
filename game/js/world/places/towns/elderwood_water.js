// Underleaf, the water: brook and pools are one sheet, so there is no seam where they meet. The bank lies over its edge, wet and dark, with stones, moss and reeds.
import { S } from '../kit/layers.js';
import { TAU, sin, cos, abs, min, max, hypot, round, floor, lerp, clamp, noise } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as W from '../kit/village.js';
import * as D from '../kit/deco_a.js';
import { TUFT, FERN, cushion, mossy } from './elderwood_parts.js';

const hx = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)), mx = (a, b, t) => a.map((v, i) => lerp(v, b[i], clamp(t)));
/** Distance to the shore (negative in the water) and the way along the brook. */
export function shoreOf(BR, pools) {
  const L = [0]; for (let i = 1; i < BR.length; i++) L.push(L[i - 1] + hypot(BR[i][0] - BR[i - 1][0], BR[i][1] - BR[i - 1][1])); const tot = L[L.length - 1];
  return (x, z) => { let m = 1e9, s = 0, e = 0; for (let i = 0; i < BR.length - 1; i++) { const [ax, az] = BR[i], dx = BR[i + 1][0] - ax, dz = BR[i + 1][1] - az, l2 = dx * dx + dz * dz || 1, t = clamp(((x - ax) * dx + (z - az) * dz) / l2), px = x - ax - dx * t, pz = z - az - dz * t, q = px * px + pz * pz; if (q < m) { m = q; s = L[i] + Math.sqrt(l2) * t; e = px * dz - pz * dx > 0 ? 1 : -1; } }
    const q = Math.sqrt(m), w = 1.75 + .5 * noise(s * .19, 3.3) + .3 * noise(s * .6, e * 5) + .28 * sin(s * .3) * e; let d = q - w * lerp(.62, 1, clamp(min(s, tot - s) / 6));
    for (const [a, b, rx, rz] of pools) { const p = (hypot((x - a) / rx, (z - b) / rz) - 1) * min(rx, rz) + .55 * noise(x * .33 + a, z * .33), h = clamp(.5 + .5 * (p - d) / 1.8); d = lerp(p, d, h) - 1.8 * h * (1 - h); }
    return [d + .16 * noise(x * 1.3, z * 1.3), s, q * e]; }; }

export function water(B, BR, pools, o = {}) {
  const at = shoreOf(BR, pools), G = .66, N = new Map(), out = 2.7, rows = new Map(); const node = (i, j) => { const k = i * 4096 + j; let n = N.get(k); if (!n) { const x = i * G, z = j * G, [d, s, q] = at(x, z), hh = .26 * clamp(.45 + 1.2 * noise(x * .23 + 7, z * .23)); n = { x, z, d, s, q, y: d < -.25 ? .048 : d < .3 ? lerp(.048, .15, (d + .25) / .55) : d < .9 ? lerp(.15, .16 + hh, (d - .3) / .6) : lerp(.16 + hh, .03, clamp((d - .9) / 1.7)), a: -1, b: -1 }; N.set(k, n); } return n; };
  const seen = new Set(), cells = []; const reach = (x, z, r) => { for (let i = floor((x - r) / G); i <= (x + r) / G; i++) for (let j = floor((z - r) / G); j <= (z + r) / G; j++) { const k = i * 4096 + j; if (!seen.has(k)) { seen.add(k); cells.push([i, j]); } } }; for (const p of BR) reach(p[0], p[1], 5.6); for (const [a, b, rx, rz] of pools) reach(a, b, max(rx, rz) + 3.4);
  const deep = hx('#1d5a50'), mid = hx('#3a7f68'), clear = hx('#7a8a5c'), wet = hx('#2c2a1a'), mud = hx('#4a4a2a'), grass = hx('#5d7236'), bed = hx('#16302a');
  const sheet = (s, lim, vtx) => { B.use(s); const c = [B.cr, B.cg, B.cb]; for (const [i, j] of cells) { const q = [node(i, j), node(i, j + 1), node(i + 1, j + 1), node(i + 1, j)]; if (min(q[0].d, q[1].d, q[2].d, q[3].d) > lim) continue; const id = q.map((n) => { let v = n[vtx.k]; if (v < 0) { v = n[vtx.k] = vtx.put(n); } return v; }); const f = abs(q[0].d - q[2].d) < abs(q[1].d - q[3].d); if (f) { B.tri(id[0], id[1], id[2]); B.tri(id[0], id[2], id[3]); } else { B.tri(id[0], id[1], id[3]); B.tri(id[1], id[2], id[3]); } } [B.cr, B.cg, B.cb] = c; B.ca = 255; };
  const col = (c, a = 1) => { B.cr = clamp(c[0], 0, 255); B.cg = clamp(c[1], 0, 255); B.cb = clamp(c[2], 0, 255); B.ca = 255 * clamp(a); };
  // ground: bed, wet edge, bank, and out into the moss
  sheet({ ...S('dirt', '#ffffff', { scale: .7 }), kind: 'leaf', j: 0 }, out, { k: 'a', put: (n) => { const r = noise(n.x * .7, n.z * .7), e = .5, y = (dx, dz) => node(round(n.x / G) + dx, round(n.z / G) + dz).y, nx = (y(-1, 0) - y(1, 0)) / (2 * G), nz = (y(0, -1) - y(0, 1)) / (2 * G); let c = n.d < 0 ? mx(wet, bed, -n.d * 1.4) : n.d < .55 ? mx(wet, mud, n.d / .55 + r * .3) : mx(mud, grass, (n.d - .55) / .9 + r * .5); c = c.map((v) => v * (1 + .22 * r)); col(c, clamp((out - n.d) * 1.1 + r * .3 - .1)); void e; return B.v(n.x, n.y, n.z, nx, 1, nz, n.x, n.z); } });
  sheet(W.LIQ(1, '#4a9a80'), .5, { k: 'b', put: (n) => { const t = clamp(-n.d / 2.1), f = clamp(noise(n.x * .95 + 3, n.z * .95) * 1.7 - .62) * clamp(1 - abs(n.d + .2) / .75); col(t < .4 ? mx(clear, mid, t / .4) : mx(mid, deep, (t - .4) / .6), 1 - .5 * f); return B.v(n.x, .092, n.z, 0, 1, 0, n.q, n.s); } });
  // stones in families, moss that climbs over them, reeds where there are none
  const st = [S('rock', '#6b7361', { scale: .8 }), S('rock', '#5b6354', { scale: .8 }), S('rock', '#7d8570', { scale: .8 })], way = o.way || (() => 9); let k = 0; for (const n of [...N.values()]) { if (n.d < -.75 || n.d > 1.15 || way(n.x, n.z) < 1.7) continue; k++; const c = noise(n.x * .37 + 11, n.z * .37), r = B.r();
    if (c > .02 && r < .3 && n.d < .7) { const z = B.rr(.16, .42) * (r < .05 ? 2 : 1), x = n.x + B.rr(-.3, .3), y = n.z + B.rr(-.3, .3), f = () => { B.shade = B.rr(.7, 1.08); mossy(B, n.d > .1 ? .95 : .35, () => P.boulder(B, st[k % 3], x, -.04 - z * .2, y, z, { sy: .66, n: z > .4 ? 8 : 6, m: 4, solid: z > .6 }), '#5f8038'); B.shade = 1; }; z > .5 ? f() : B.detail(1, f); }
    else if (r < .2) B.detail(2, () => { for (let i = 0; i < 3; i++) { B.shade = B.rr(.55, 1); P.boulder(B, st[i], n.x + B.rr(-.4, .4), n.y - .03, n.z + B.rr(-.4, .4), B.rr(.05, .13), { sy: .55, n: 5, m: 3, solid: false }); } B.shade = 1; });
    else if (n.d > .15 && c > -.12 && r < .34) B.detail(1, () => cushion(B, n.x, n.z, B.rr(.2, .5), ['#6f9440', '#5f8038', '#86a548'][k % 3], n.y - .03));
    else if (n.d > .0 && c < -.05 && r < .62) B.detail(r < .3 ? 1 : 2, () => { for (let i = 0; i < 3; i++) { const e = B.rr(.3, .62), s = i % 3 ? TUFT[k % 3] : FERN[k % 2]; B.shade = B.rr(.75, 1.05); B.card(s, [n.x + B.rr(-.35, .35), n.y + e * .75, n.z + B.rr(-.35, .35)], e * .62, e, [B.rr(-1, 1), .1, B.rr(-1, 1)], 0, [0, 1, .2], .24); } B.shade = 1; }); }
  void rows; void TAU; void cos; void D; return at;
}
