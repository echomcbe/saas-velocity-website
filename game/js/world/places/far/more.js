// What still moves in a village seen from far away. A baked form (kit/far.js) stands still; what one steers by, like the beam of a lighthouse, is added here after it.
// One entry per place: (B) => {...}, in metres from the middle of the place, already turned by its yaw. Keep it tiny: one mover, one kind, under 100 triangles.
// `sync` lets a mover run by the clock, so that near and far form turn alike and nothing jumps when they change places.
import { S } from '../kit/layers.js';
import * as D from '../kit/deco_a.js';
import { fire } from '../kit/village.js';

export const MORE = {
  // Kilnfoot: the great fire on the kiln, and the one in the middle of the square
  cinderhorn(B) { for (const [x, y, z, s] of [[6, 31.3, -29, 2.6], [7.3, 31.1, -28.3, 1.9], [4.7, 31.1, -28.2, 1.9], [6, 31.1, -30.5, 1.9], [2, 2, 6, 1.5]]) fire(B, x, y, z, s); },
  // the light of The Patience: same place, speed and rays as in towns/deep_ship.js
  deep(B) {
    // the white bands of the tower: baking melts them into the red (same numbers as tower() in towns/deep_ship.js, a hand's breadth further out)
    const R = (y) => 4.1 + (2.75 - 4.1) * (y / 21.6) ** .8 + .12, WHITE = S('plate', '#f1e8d4', { scale: 1.4 }); B.at(-9.931, 6.6, -16.198, .55, () => { for (const [a, b] of [[5.6, 9.4], [13.2, 17]]) B.lathe(WHITE, 0, 0, 0, [[R(a) - .12, a], [R(a), a], [R(b), b], [R(b) - .12, b]], 14); });
    B.at(-9.931, 31.7, -16.198, .55, () => B.mover(0, 0, 0, { type: 'spin', axis: [0, 1, 0], speed: .42, far: 1e5, sync: true }, () => { for (const q of [0, Math.PI]) B.at(0, 1.4, 0, q, () => { D.ray(B, [0, 0, 1.4], [0, -5.6, 92], '#fff0c0', 2, .34, { w1: 21, end: 0 }); D.ray(B, [0, 0, 1.4], [0, -2.4, 40], '#fff6dc', 1.6, .4, { w1: 5, end: 0 }); }); }));
  },
};
