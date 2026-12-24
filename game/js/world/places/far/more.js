// What still moves in a village seen from far away. A baked form (kit/far.js) stands still; what one steers by, like the beam of a lighthouse, is added here after it.
// One entry per place: (B) => {...}, in metres from the middle of the place, already turned by its yaw. Keep it tiny: one mover, one kind, under 100 triangles.
// `sync` lets a mover run by the clock, so that near and far form turn alike and nothing jumps when they change places.
import * as D from '../kit/deco_a.js';

export const MORE = {
  // the light of The Patience: same place, speed and rays as in towns/deep_ship.js
  deep(B) { B.at(-9.931, 31.7, -16.198, .55, () => B.mover(0, 0, 0, { type: 'spin', axis: [0, 1, 0], speed: .42, far: 1e5, sync: true }, () => { for (const q of [0, Math.PI]) B.at(0, 1.4, 0, q, () => { D.ray(B, [0, 0, 1.4], [0, -5.6, 92], '#fff0c0', 2, .34, { w1: 21, end: 0 }); D.ray(B, [0, 0, 1.4], [0, -2.4, 40], '#fff6dc', 1.6, .4, { w1: 5, end: 0 }); }); })); },
};
