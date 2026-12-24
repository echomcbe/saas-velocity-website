// The Stair to the Stars: stones from everywhere, from the lip of Starisle up to where the sky is black at noon. No name, no sign, no marker.
//   stair_path.js   where every stone hangs          stair_shapes.js   torn stones, calm stones, ribs
//   stair_things.js what the lower stones carry      stair_far.js      the openings with another place in them      stair_top.js   the great stone
// Frame: x and z as in the world, zero = middle of the first stone, y 0 = 399.5 m. Every stone is built in its own frame, +z the way up.
import { PI, cos, sin, max, abs } from './kit/mesh.js';
import { WAY, rib } from './stair_path.js';
import * as T from './stair_things.js';
import { calm, tongue, ribStone, torn, S, rockCol, rgb, skin } from './stair_shapes.js';
import { opening } from './stair_far.js';
import { great, moons, behind, ground } from './stair_top.js';

const stand = (B, st, fn) => B.at(st.x, st.y, st.z, st.yaw, fn);
const MAKE = { meadow: (B, s) => T.meadow(B, s, 1), giant: (B, s) => T.meadow(B, s, 2), rock: T.rock, paving: T.paving, seabed: T.seabed, snow: T.snow, sill: T.sill, cinder: T.cinder, hill: T.hill, pier: T.pier, tiny: T.tiny, forest: T.forest, chip: T.chip, flight: T.flight, sand: T.sand, last: T.last };
export default { id: 'star_stair', seed: 6507, finish: { cell: 1.2, floorY: null, ao: .75 }, farAo: 0, farFinish: { ao: 0, chunk: 0 },
  build(B, env) {
    const low = env.quality === 'low'; let n = 0;
    for (const st of WAY.stones) {
      if (st.kind === 'rib') { ribStone(B, (t) => rib(st, t), st.seed, st.side); continue; }
      stand(B, st, () => { if (st.kind === 'calm') calm(B, st.len, st.seed, !low || n++ % 2 === 0); else if (st.kind === 'wide') calm(B, st.len, st.seed, 0, { nu: 44, deep: 3.8 }); else if (st.kind === 'tongue') tongue(B, st); else MAKE[st.kind](B, st); });
    }
    // two openings beside the way: an evening somewhere, and the lip where you began
    const at = (kind, i, x, y, z, turn, r, view, a0) => { const st = WAY.stones.filter((s) => s.kind === kind)[i]; stand(B, st, () => B.at(x, y, z, turn, () => opening(B, r, view, { a0 }))); };
    at('rock', 4, -6.6, 2.6, 2.2, PI * .5 + .75, 2.1, 'evening', .7); at('last', 0, 8.6, 3.2, 5.4, -PI * .5 - .7, 2.7, 'lip', 1.9);
    const t = WAY.top; B.at(t.x, t.y, t.z, t.yaw, () => { great(B); moons(B); behind(B); B.spot('lair', 1.5, ground(13.1), 13, { yaw: PI }); B.spot('start', 0, ground(31), -31, { yaw: 0 }); B.spot('rest', 0, ground(31), -31, { n: 5 }); });
    // where one stands again after a fall: the first stone, then the three wide ones
    for (const [n, k] of ['meadow', 'hill', 'last', 'wide'].entries()) stand(B, WAY.stones.find((s) => s.kind === k), () => B.spot('rest', 0, 0, 0, { n })); { const y = (WAY.top.y + WAY.stones.find((s) => s.kind === 'wide').y) / 2, c = WAY.stones.filter((s) => s.kind === 'calm').sort((a, b) => abs(a.y - y) - abs(b.y - y))[0]; stand(B, c, () => B.spot('rest', 0, 0, 0, { n: 4 })); } // half way between the wide stone and the top
  },
  far(B) {
    for (const st of WAY.stones) {
      if (st.kind === 'rib') { const d = S('rock', '#2c2738', { jit: 0 }), n = 8, p = []; for (let i = 0; i <= n; i++) p.push(rib(st, i / n)); B.surf(d, 4, n, (u, v) => { const q = p[Math.round(v * n)], a = p[Math.min(n, Math.round(v * n) + 1)], b = p[max(0, Math.round(v * n) - 1)], h = Math.hypot(a[0] - b[0], a[2] - b[2]), e = [-1, 0, 1, 0, -1][Math.round(u * 4)], y = Math.round(u * 4) === 3 ? -1.9 : 0; return [q[0] + (a[2] - b[2]) / h * q[3] * e, q[1] + y, q[2] - (a[0] - b[0]) / h * q[3] * e]; }, { both: true }); continue; }
      stand(B, st, () => { const c = MAKE[st.kind] ? { meadow: '#93b060', giant: '#93b060', chip: '#93b060', hill: '#b89a50', snow: '#f0f2f8', sand: '#cf7a48', cinder: '#5a5054', forest: '#6d8a4e', tiny: '#8fb06a', seabed: '#b7a283' }[st.kind] || '#b0a08e' : '#2b2736', r = MAKE[st.kind] ? rockCol(st.y, 0) : rgb('#1a1626'), k = MAKE[st.kind] ? .6 : .45, m = 8, f = (u, q, y) => [sin(u * 2 * PI) * st.w / 2 * q, y + st.rise * cos(u * 2 * PI) * q / 2, cos(u * 2 * PI) * st.len / 2 * q]; skin(B, S('rock', c, { jit: 0 }), m, 1, (u, v) => f(u, v, 0), { wu: 1, flip: true }); skin(B, S('rock', '#ffffff', { jit: 0 }), m, 2, (u, v) => (v < .1 ? f(u, 1, 0) : v < .6 ? f(u, .72, -st.w * k * .5) : f(u, 0, -st.w * k)), { wu: 1, flip: true, col: () => r });
        if (st.kind === 'hill') B.ball(S('moss', '#c9702c'), -4, st.rise * .1 + 3.2, 1.5, 3.6, 7); if (st.kind === 'forest') B.ball(S('moss', '#6d8a3e'), 0, -13, 0, 4, 7); if (st.kind === 'giant') B.ball(S('moss', '#d8432f'), -2, 7.5, 3, 1.7, 6); });
    }
    const t = WAY.top; B.at(t.x, t.y, t.z, t.yaw, () => { skin(B, S('rock', '#ffffff', { jit: 0 }), 26, 5, (u, v) => { const a = u * 2 * PI, i = Math.round(v * 5), r = [0, 44.5, 42.5, 34, 17, 0][i], y = [0, 0, -3.4, -11, -17.5, -19.5][i]; return [sin(a) * r, y, cos(a) * r]; }, { wu: 1, flip: true, col: (u, v) => rgb(v < .3 ? '#221e2b' : v < .5 ? '#5f5a72' : '#1a1626') }); });
  } };
void torn; void cos;
