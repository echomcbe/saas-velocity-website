// The Breaking Wave: a storm wave that has been about to break for a thousand years, and the strip of shore in front of it.
// Frame of the place: x along the shore, z out to sea (where the evening sun goes down), y from the place's own zero, 1.9 m above the sea. Nothing here moves but one shadow.
//   wave_water.js   the wave, its foam, what of it can be walked on        wave_shore.js   ground, seasons, trees, the way up
//   wave_things.js  boat, gulls, drops, what the wave carries              wave_small.js   the small secrets
import { S } from './kit/layers.js';
import { PI, hypot, clamp, sstep } from './kit/mesh.js';
import { SEA, wall, light, amber, veil, cap, lace, lustre, foam, spray, burst, collar, solid } from './wave_water.js';
import { ground, meadow, trees, sapling, ledges, way, rubble } from './wave_shore.js';
import { boat, gulls, drops, shells, drowned } from './wave_things.js';
import { small } from './wave_small.js';

/** The still water before the wave, a hand higher than the sea: only where the ground lies lower. */
function pool(B) {
  const s = { ...S('dirt', '#1c4a4c', { kind: 'water', raw: true, jit: 0 }), l: 5 }, d = 2, X = 46, W = X * 2 / d + 1, id = new Map(); B.use(s); const lvl = SEA + .42, low = (x, z) => B.ground(x, z) < lvl + .12 && z > 0 && z < 66, v = (i, j) => { const k = j * W + i; if (!id.has(k)) id.set(k, B.v(-X + i * d, lvl, j * d, 0, 1, 0, -X + i * d, j * d)); return id.get(k); };
  for (let j = 0; j < 34; j++) for (let i = 0; i < W - 1; i++) { const x = -X + i * d, z = j * d; if (hypot(x + 1, z - 29) > 43) continue; if (![[0, 0], [d, 0], [0, d], [d, d]].some(([a, b]) => low(x + a, z + b))) continue; const a = v(i, j), b = v(i + 1, j), c = v(i, j + 1), e = v(i + 1, j + 1); B.tri(a, c, b); B.tri(b, c, e); }
}
export default { id: 'still_wave', seed: 7411, finish: { cell: 1.7, floorY: null, ao: .8 }, farAo: 0,
  build(B, env) {
    wall(B, 240, 80, 1); light(B, 150, 44); amber(B); veil(B, 260); cap(B); lace(B); lustre(B); collar(B); foam(B); B.detail(1, () => spray(B, 480)); burst(B); solid(B); drowned(B); boat(B);
    pool(B); ground(B); const P = ledges(B); way(B, P); meadow(B, P); trees(B); sapling(B); rubble(B);
    gulls(B); drops(B); shells(B); small(B);
    B.spot('lair', 0, B.ground(0, 37), 37, { yaw: PI }); B.spot('start', 0, B.ground(0, 7), 7, { yaw: 0 });
  },
  far(B) { wall(B, 96, 32, 0); } };
