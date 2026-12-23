// Small things to find. Built once, shown wherever finds.js needs one.
import { S } from './kit/layers.js';
import { TAU, PI, sin, cos, lerp } from './kit/mesh.js';
import * as P from './kit/parts.js';
import * as W from './kit/village.js';

const LEA = S('plank', '#a8683c', { scale: .5 }), LEA2 = S('plank', '#7a4426', { scale: .5 }), CAN = S('cloth', '#c8b078', { scale: .4 }), ROLL = S('cloth', '#b8483c', { scale: .4 }), BR = S('gold', '#e8bc5c');
/** An old travel pack: leaning a little, bedroll on top, cup and a small ring hanging at the side. It glimmers so that you see it in grass. */
export const backpack = { seed: 3, finish: { chunk: 0 }, build(B) {
  B.at(0, 0, 0, 0, () => {
    B.surf(CAN, 20, 9, (u, v) => { const a = u * TAU, sx = sin(a), cz = cos(a), k = (.84 + .2 * sin(v * PI * .9)) * (v > .93 ? .78 : 1), q = .72; return [Math.sign(sx) * Math.abs(sx) ** q * .3 * k, .02 + v * .62, Math.sign(cz) * Math.abs(cz) ** q * .2 * k + .02 * sin(v * 3)]; }, { wrap: true, su: 1.6, sv: .7 }); B.box(CAN, 0, .6, 0, .46, .03, .3, { bev: .012 });
    B.surf(LEA, 10, 7, (u, v) => { const x = (u - .5) * .56, t = v * 1.9; return [x * (1 - .12 * v), .655 + .02 * sin(u * PI) - Math.max(0, v - .42) * .62, lerp(-.2, .235, Math.min(1, t)) + .012 * sin(u * 9)]; }, { both: true, su: .6, sv: .8 }); // the lid
    B.box(LEA, 0, .1, .2, .34, .23, .1, { bev: .035 }); B.surf(LEA2, 6, 3, (u, v) => [(u - .5) * .37, .345 - v * .1, .2 + .06 * Math.min(1, v * 2.4)], { both: true }); B.box(BR, 0, .2, .255, .06, .07, .014, { bev: .005 }); for (const q of [-1, 1]) { B.box(LEA, q * .285, .08, .02, .1, .26, .2, { bev: .035 }); B.box(LEA2, q * .13, .3, .222, .045, .3, .012); B.box(BR, q * .13, .4, .232, .07, .06, .016, { bev: .006 }); B.tube(LEA2, [[q * .13, .62, -.18], [q * .17, .56, -.31], [q * .18, .3, -.35], [q * .17, .1, -.2]], .024, 5); }
    B.at(0, .74, -.02, 0, () => { B.lathe(ROLL, 0, -.34, 0, [[0, 0], [.1, .005], [.112, .04], [.112, .64], [.1, .675], [0, .68]], 14); for (const y of [-.2, .2]) B.lathe(LEA2, 0, y - .02, 0, [[.112, 0], [.12, .005], [.12, .04], [.112, .045]], 14); }, 1, 0, PI / 2); B.tube(LEA2, [[-.05, .84, -.12], [0, .92, -.13], [.05, .84, -.12]], .016, 5);
    W.hoop(B, BR, .37, .36, .08, .07, .014, 18); B.tube(LEA2, [[.33, .5, .05], [.37, .44, .08]], .008, 4); B.lathe(S('metal', '#9aa0a4'), -.36, .2, .06, [[.035, 0], [.05, .01], [.055, .1], [.05, .1], [.045, .02]], 10); }, 1.25, -.16, .05); B.lamp(0, .9, .3, '#ffe0a0', 5, .9);
} };
/** A quarter of a broken ring, turning slowly over its own light. */
export const piece = { seed: 4, finish: { chunk: 0 }, build(B) {
  const gold = S('gold', '#f0c868', { scale: .5 }), hot = W.G('#fff0b8', 1.9);
  B.mover(0, .85, 0, { type: 'float', speed: 1.4, amp: .08, far: 120 }, () => B.at(0, 0, 0, 0, () => { const Q = []; for (let i = 0; i <= 18; i++) { const a = -.2 + 1.9 * i / 18; Q.push([cos(a) * .42 - .2, sin(a) * .42 - .22, 0]); } B.tube(gold, Q, (t) => .062 * (1 - .16 * Math.abs(t * 2 - 1) ** 4), 10, { cap: true }); B.tube(hot, Q.map((p) => [(p[0] + .2) * .87 - .2, (p[1] + .22) * .87 - .22, 0]), .014, 5); for (let i = 2; i < 17; i += 3) { const a = -.2 + 1.9 * i / 18; B.at(cos(a) * .42 - .2, sin(a) * .42 - .22, 0, 0, () => B.box(gold, 0, .045, 0, .05, .045, .08, { bev: .01, top: .7 }), 1, 0, a - PI / 2); } for (const e of [0, 18]) B.at(Q[e][0], Q[e][1], 0, 0, () => B.lathe(hot, 0, -.01, 0, [[.05, 0], [.03, .03], [0, .02]], 7), 1, 0, e ? .6 : 2.4); }, 1.25)); B.lathe(W.G('#ffe8a0', .7), 0, .02, 0, [[.34, 0], [.36, .012], [.3, .012]], 24); B.lamp(0, .9, 0, '#ffe08a', 6, 1.2); void P;
} };
