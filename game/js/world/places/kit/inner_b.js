// More tools for rooms (towns/*_rooms.js), next to kit/inner.js: carpets that are woven only once, and one call that turns a list of skins into { skin, inside }.
//   const V = rooms('duskmoor_rooms', SK, { rugs, chords, all, each });   export const skin = V.skin, inside = V.inside;
//   SK[name] = { floor, lining, wainscot, ceiling, h, rise, ceil, beam, trim, cloth: [3], ware: [3], lamp, fire }      in a house: room: { trade, name, ...skin('moon') }
//   all(L, K, B, R, s) runs in every room of the village, each[name](L, K, B, R, s) only in that kind
import { S } from './layers.js';
import { TAU, PI, sin, cos, min, max, lerp, floor } from './mesh.js';
import { flat, disc } from './inner.js';
import { OWNERS } from './owners.js';

export const cl = (c, s = .7) => S('cloth', c, { scale: s });
/** Always the same number between 0 and 1 for the same i. */
export const hash = (i) => { const x = sin(i * 12.9898 + 4.1) * 43758.5453; return x - floor(x); };
/** Points moved, turned and scaled. */
export const put = (P, x, y, k = 1, r = 0) => P.map(([a, b]) => { const c = cos(r), s = sin(r); return [x + (a * c - b * s) * k, y + (a * s + b * c) * k]; });
/** A strip from one point to another, w to each side. */
export const bar = (x0, y0, x1, y1, w) => { const l = Math.hypot(x1 - x0, y1 - y0) || 1, a = -(y1 - y0) / l * w, b = (x1 - x0) / l * w; return [[x0 + a, y0 + b], [x0 - a, y0 - b], [x1 - a, y1 - b], [x1 + a, y1 + b]]; };
// carpets lie on y 0, 9 mm thick; up(...) lays a flat piece on them
export const up = (B, s, P, y = .0095) => flat(B, s, P, y, true), ground = (B, s, w, d, y = 0) => B.box(s, 0, y, 0, w, .008, d), round0 = (B, s, r, y = 0, n = 30) => B.lathe(s, 0, y, 0, [[r, 0], [r - .015, .008], [0, .009]], n);
export const run = (B, s, P, w, y = .0095) => { for (let i = 1; i < P.length; i++) up(B, s, bar(...P[i - 1], ...P[i], w), y + i * .0002); };
export const loop = (B, s, x, z, r0, r1, y = .0095, n = 28) => { for (let i = 0; i < n; i++) { const a = i * TAU / n, b = a + TAU / n; up(B, s, [[x + cos(a) * r1, z + sin(a) * r1], [x + cos(b) * r1, z + sin(b) * r1], [x + cos(b) * r0, z + sin(b) * r0], [x + cos(a) * r0, z + sin(a) * r0]], y); } };
export { disc };

/** Skins, carpets and what every room of the village shares, as one file for room: { inside }. */
export function rooms(file, SK, o) {
  const first = Object.keys(SK)[0], C = o.chords.map((r) => r.map((c) => cl(c)));
  return {
    skin: (k) => { const s = SK[k]; if (!s) throw new Error('no such room ' + k); return { inside: file, skin: k, h: s.h || 2.8, rise: s.rise || 0, ceil: s.ceil || 'beams' }; },
    inside: {
      dress(K, R) { const s = SK[R.o.skin] || SK[first]; for (const k of ['floor', 'lining', 'wainscot', 'ceiling']) K[k] = s[k]; K.beam2 = K.post = s.beam; K.trim2 = K.rail2 = K.frame2 = K.sill2 = s.trim; K.skirt = s.skirt || s.beam; K.reveal2 = s.reveal || s.lining || s.ceiling; const f = s.wood || o.wood; K.fw = f[R.i % f.length]; K.fd = o.wood2; [K.c1, K.c2, K.c3] = s.cloth.map((c) => cl(c)); [K.w1, K.w2, K.w3] = s.ware.map((c) => S(o.ware || 'plaster', c, { scale: .4 })); K.light2 = s.lamp; K.flame = S('plaster', s.lamp, { glow: 'neon', power: 2.6, jit: 0 }); K.D = { ...K.D, cloth: s.cloth, ware: s.ware, light: s.lamp, fire: s.fire || K.D.fire }; },
      recipe(R) { const w = OWNERS[R.o.owner] || OWNERS.gardener; if (w.rug === 0) return null; const i = R.i, n = o.rugs.length, P = o.rugs[i % n], c = C[(floor(i / n) + i) % C.length], q = w.rug && typeof w.rug === 'object' ? w.rug : {}; return { ...w, rug: { ...q, fn: (B) => { const V = R.vol; P(B, c, q.w || min(3.4, V.hx * 1.1), q.d || min(2.5, V.hz * .85)); } } }; },
      after(L, K, B, R) { const s = SK[R.o.skin] || SK[first]; o.all?.(L, K, B, R, s); o.each?.[R.o.skin]?.(L, K, B, R, s); },
    },
  };
}
void PI; void max; void lerp;
