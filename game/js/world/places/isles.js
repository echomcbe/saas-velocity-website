// The floating islands. One formula says how high the grass is (ground, for walking) and the same formula makes the picture, so feet and eyes agree.
// All islands are one light model that is always there, because you see them from half the world. Bridges, waterfalls and what hangs below come from skyway.js when you are near.
import { ISLES, POOLS, REGIONS, ARENAS } from '../layout.js';
import { S } from './kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, round, atan2, lerp, clamp, noise, sstep } from './kit/mesh.js';

const FLAT = [REGIONS.skyshards.site, ARENAS.magic], hash = (I) => I.x * .013 + I.z * .007;
/** How far the island reaches in direction a. */
export const edge = (I, a) => { const h = hash(I), c = cos(a), s = sin(a); return I.r * clamp(.88 + .09 * noise(c * 1.4 + h, s * 1.4) + .045 * noise(c * 4 + h, s * 4 + 7), .7, .99); };
/** Height of the grass at a point of the world, or -Infinity beside the island. */
export function isleTop(I, x, z) {
  const dx = x - I.x, dz = z - I.z, d = hypot(dx, dz); if (d > I.r) return -Infinity; const q = d / edge(I, atan2(dx, dz)); if (q > 1) return -Infinity; const h = hash(I), big = I.r > 60;
  let calm = 1; for (const f of FLAT) calm = min(calm, sstep(f.r - 4, f.r + 46, hypot(x - f.x, z - f.z))); let y = I.y + (big ? min(11, I.r * .055) * calm * (noise(x / 74 + h, z / 74) * .9 + .34 * noise(x / 27, z / 27 + h)) : .35 * noise(x / 9, z / 9) * sstep(0, .5, q));
  y -= I.r * .035 * sstep(.8, 1, q) ** 2; for (const p of POOLS) if (p.isle === I.id) { const k = hypot(x - p.x, z - p.z) / p.rx; if (k < 1.7) { const bed = p.level - p.depth * (1 - min(1, k * k)), rim = p.level + .5; y = k < 1 ? lerp(bed, rim, k ** 6) : lerp(rim, y, sstep(1, 1.7, k)); } } return y;
}
/** Underside, for things that fly into it. */
export const isleLow = (I, x, z) => { const dx = x - I.x, dz = z - I.z, q = hypot(dx, dz) / edge(I, atan2(dx, dz)); return q > 1 ? Infinity : I.y - I.r * .55 * (1 - q) ** .8 - 2; };
export const ground = ISLES.map((I) => ({ I, x: I.x, z: I.z, r: I.r, floorAt: (x, top, z) => { const y = isleTop(I, x, z); return y <= top ? y : -Infinity; }, push: () => false, inside: (x, y, z) => y < I.y + 14 && y > I.y - I.r * .6 && y < isleTop(I, x, z) - .05 && y > isleLow(I, x, z) }));

const grass = S('moss', '#8fb06a', { scale: 2.2 }), lip = S('moss', '#7a9a62', { scale: 1.6 }), stone = S('rock', '#a294b4', { scale: 1.8 }), stone2 = S('rock', '#86789c', { scale: 2.6 }), vein = S('ice', '#b08ae8', { scale: 3, glow: 'pulse', power: .5 });
/** seen from everywhere: grass, a torn rim, a root of rock that ends in long teeth */
function isle(B, I) {
  const big = I.r > 200 ? 2 : I.r > 60 ? 1 : 0, nu = [30, 72, 132][big], nv = [7, 18, 38][big], m = [6, 9, 12][big], h = hash(I), sp = [0, 5, 9][big];
  B.at(I.x, 0, I.z, 0, () => {
    const P = (a, q) => { const R = edge(I, a) * min(q, .9995), x = sin(a) * R, z = cos(a) * R; return [x, isleTop(I, I.x + x, I.z + z), z]; };
    B.surf(grass, nu, nv, (u, v) => P(u * TAU, v), { wrap: true, flip: true, su: I.r * 5, sv: I.r, tint: (u, v) => .92 + .16 * noise(u * 40, v * 9) - .12 * sstep(.86, 1, v) });
    const low = (a, v) => { const R0 = edge(I, a), ca = cos(a), sa = sin(a), teeth = max(0, noise(ca * sp * .5 + h + v * .7, sa * sp * .5 - h)) * .55 + max(0, noise(ca * sp + h * 2, sa * sp + v)) * .25, k = (1 - v) ** .72 * (1 + .1 * noise(a * 3 + h, v * 7) + .05 * noise(a * 9, v * 15)), y0 = P(a, 1)[1]; return [sa * R0 * max(0, k), y0 - .02 - (v ** 1.25) * I.r * (.55 + .5 * teeth) - (v > .04 ? 1.4 : 0) - .8 * sin(v * 40) * (v > .1 && v < .9 ? 1 : 0), ca * R0 * max(0, k)]; };
    const cut = max(1, round(m * .16)); B.surf(lip, nu, 1, (u, v) => { const a = u * TAU, p = low(a, v * .035), b = 1 + .012 * sin(v * PI); return [p[0] * b, p[1] - v * 1.2, p[2] * b]; }, { wrap: true, flip: true, su: I.r * 6, sv: 3 }); B.surf(stone, nu, cut + 3, (u, v) => { const p = low(u * TAU, lerp(.035, .42, v)); if (v < .01) p[1] -= 1.2; return p; }, { wrap: true, flip: true, su: I.r * 6, sv: I.r * .4, tint: (u, v) => 1.05 - .25 * v }); B.surf(stone2, nu, m, (u, v) => low(u * TAU, lerp(.42, 1, v)), { wrap: true, flip: true, su: I.r * 4, sv: I.r * .7, tint: (u, v) => .82 + .1 * sin(v * 22) });
    if (big) for (let i = 0; i < [0, 5, 14][big]; i++) { const a = i * 2.4 + h, v = .12 + (i * 7 % 10) * .05, p = low(a, v), s = I.r * .045 * (1 + (i % 3) * .5); B.at(p[0] * .97, p[1], p[2] * .97, a, () => B.surf(vein, 5, 1, (u, w) => { const t = TAU * round(u * 5) / 5, R = s * .3 * (1 - w); return [sin(t) * R, -w * s * 2.6 + s * .6, cos(t) * R + w * s * .5]; }, { su: 6, sv: 9 })); }
  });
}
export const all = { id: 'isles', seed: 401, farAo: 0, farFinish: { ao: 0, chunk: 520 }, far(B) { for (const I of ISLES) isle(B, I); }, build(B) { this.far(B); } };
void V; void abs;
