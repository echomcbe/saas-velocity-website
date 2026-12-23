// The shape of the old pine, with nothing about drawing in it, so the holds can be worked out and checked beforehand.
export const HIGH = 25, REST = [1.45, 6.3, 11.3, 15.6, 19.2], LIMB = { a: -Math.PI / 2, y: 11.85, len: 9.75, up: .55 };
const sm = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); };
export const rad = y => .585 * Math.pow(Math.max(0, 1 - y / 26.4), .88) + .028 + .4 * Math.exp(-Math.max(0, y) * 1.9);
export const ax = y => (.34 * Math.sin(y * .23 + .3) - .1) * sm(.5, 7, y);
export const az = y => (-.3 * Math.sin(y * .16) - .05) * sm(1, 8, y);
// How far out from the bark the fingers go, and at which angle round the trunk a branch leaves it to be at x.
export const GRIP = { rest: .15, jug: .16, small: .1, loose: .15 };
export const turn = (x, y, t) => { const k = (x - ax(y)) / (rad(y) + GRIP[t]); return Math.asin(Math.max(-.93, Math.min(.93, k))); };
