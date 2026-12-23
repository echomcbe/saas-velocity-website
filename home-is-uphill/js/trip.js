// What a new journey starts with.
import { emptyBag } from './bag.js';
import { ISLE } from './isle.js';
export const freshTrip = () => ({ step: 0, x: null, z: 0, yaw: 0, day: .06, st: 100, warm: 100, food: 80, camp: 'harbour', nights: 0, seen: [], roam: false, bag: emptyBag(), gear: ['bow', 'rifle'], tool: 'bow', met: [], heard: [], told: [], got: [], sips: 0, strong: null, did: [], reck: 0, cave: 0, life: 100, feet: 100, lit: [], safe: null, fell: 0, lives: {}, guard: 0, warmed: [], bond: {}, ...(ISLE.fresh ? ISLE.fresh() : {}) });
