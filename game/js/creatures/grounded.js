// Birds that cannot fly: a flag in the model's motion data decides first, then the animal's name. No imports, so the tools can use it too.
const GROUNDED = /penguin|great auk|ostrich|\bemu\b|cassowary|\brhea\b|\bdodo\b/;
export const isFlightless = (rec, m = {}) => m?.flightless ?? GROUNDED.test(String(rec?.animal || '').toLowerCase());
