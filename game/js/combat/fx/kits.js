// What each class is made of. Presets for sprays, solid pieces, walls, strands, rings, domes and ground, plus the class's own way to hit, to burst out of the ground and to glow.
import * as THREE from 'three';
import { CLASSES, tint } from './palette.js';
import { T, S } from './atlas.js';

const V = () => new THREE.Vector3(), A1 = V(), A2 = V(), A3 = V(), A4 = V(), UP = new THREE.Vector3(0, 1, 0);
const TAU = 6.28318, rnd = (a, b) => a + Math.random() * (b - a);

function base(cls, i, own = null) {
  const c = (n, m = 1) => (own?.[n] ? own[n].map((q) => q * m) : tint(cls, n, m)); // class colour with brightness
  return { cls, i, c, light: c(cls === 'dark' || cls === 'fire' ? 'acc' : cls === 'electric' ? 'hot' : 'main'), hit: null };
}
const mix = (o, x) => Object.assign({}, o, x);

const MAKE = {
  fire(k) { const c = k.c;
    k.add = 0.45; k.spark = { tile: T.spark, life: [0.35, 0.9], size: [0.05, 0.11], grow: 0.2, speed: [3, 9], drag: 1.8, g: -3, turb: 0.35, stretch: 0.2, add: 0.9, a: c('main', 2.2), b: c('hot', 2.2) };
    k.bits = { tile: [2, 3, 4], life: [0.35, 0.72], size: [0.4, 0.8], grow: [1.1, 1.6], speed: [0.8, 2.4], up: [1.2, 2.8], drag: 1.6, turb: 0.12, erode: 1, distort: 0.5, add: 0.3, a: c('main', 1.25), b: c('hot', 1.45), rot: 0, rotv: 0.7, fade: 0.12 };
    k.puff = { tile: [5, 6], life: [0.8, 1.5], size: [0.4, 0.7], grow: [1.9, 2.6], speed: [0.3, 1.3], up: [0.9, 1.8], erode: 0.9, a: [0.035, 0.016, 0.014], b: [0.2, 0.085, 0.06], alpha: 0.6, spin: [0.1, 0.5], fade: 0.28, over: 0.15 };
    k.mote = { tile: [T.spark, T.glow], life: [0.8, 1.7], size: [0.03, 0.065], grow: 0.4, speed: [0.1, 0.5], up: [0.7, 1.7], turb: 0.45, add: 1, a: c('main', 2), b: c('hot', 2), stretch: 0.06, vary: 0.4 };
    k.chunk = { geo: 'rock', shape: 'up', spread: 0.75, size: [0.1, 0.26], speed: [4, 8.5], g: -17, life: [0.8, 1.5], spin: [4, 12], a: [0.05, 0.022, 0.018], b: c('main', 1.5), emit: 2.4 };
    k.grow = { geo: 'spike', a: [0.045, 0.018, 0.016], b: c('main', 1.4), emit: 2.6 };
    k.wall = { st: 0, a: c('main', 1.2), b: c('hot', 1.35), add: 0.3, curl: 0, lean: 0.12, height: 1.15 }; k.dome = { st: 0, a: c('main', 1.15), b: c('hot', 1.3), add: 0.35 };
    k.line = { st: 0, w: 0.3, a: c('main', 1.25), b: c('hot', 1.4), add: 0.35, amp: 0.1 }; k.line2 = { st: 0, w: 0.14, a: c('acc', 1.6), b: c('hot', 1.6), add: 0.5, amp: 0.25 };
    k.hoop = { tile: S.fire, a: c('main', 1.3), b: c('hot', 1.35), add: 0.3, spin: -2.6 }; k.mark = { code: S.scorch, a: [0.018, 0.009, 0.008], b: c('main', 2.2), alpha: 0.88, add: 0.85 }; k.body = 0.9;
  },
  water(k) { const c = k.c;
    k.add = 0.25; k.spark = { tile: T.drop, life: [0.45, 0.95], size: [0.05, 0.13], grow: 0.7, speed: [3, 7.5], up: [0.5, 2], drag: 0.7, g: -13, stretch: -0.1, add: 0.12, a: c('main', 0.95), b: c('hot', 1) };
    k.bits = { tile: T.foam, life: [0.45, 0.9], size: [0.22, 0.5], grow: [1.2, 1.7], speed: [1, 3.4], up: [0.2, 1.4], drag: 2, g: -3, erode: 0.9, add: 0.05, a: c('acc', 0.85), b: c('hot', 1), spin: [0.2, 1.2] };
    k.puff = { tile: [T.dust, T.puff], life: [0.7, 1.3], size: [0.5, 0.9], grow: [1.7, 2.3], speed: [0.4, 1.8], up: [0.2, 0.8], drag: 1.6, erode: 0.7, a: [0.35, 0.62, 0.72], b: [0.8, 0.95, 1], alpha: 0.3, spin: [0.1, 0.4], fade: 0.25 };
    k.mote = { tile: [T.bubble, T.drop], life: [0.9, 1.7], size: [0.04, 0.11], grow: 1.2, speed: [0.1, 0.4], up: [0.4, 1.2], turb: 0.3, add: 0.3, a: c('acc', 1), b: c('hot', 1.1) };
    k.chunk = { geo: 'drop', shape: 'up', spread: 0.7, size: [0.1, 0.24], long: [1, 1.5], speed: [3.6, 7.5], g: -16, life: [0.7, 1.2], spin: 2, a: c('main', 0.9), b: c('hot', 1), emit: 0.25 };
    k.surf = { a: c('main', 0.95), b: c('hot', 1.05), glow: 0.7 }; k.grow = null; k.wall = { st: 1, a: c('main', 0.85), b: c('hot', 0.98), add: 0.25, curl: 1.5, lean: 0.1, height: 1.1, rise: 0.22 }; k.dome = { st: 1, a: c('main', 1), b: c('hot', 1.1), add: 0.4 };
    k.line = { st: 1, w: 0.26, a: c('main', 0.95), b: c('hot', 1.05), add: 0.3, amp: 0.12 }; k.line2 = { st: 1, w: 0.12, a: c('acc', 1), b: c('hot', 1.1), add: 0.35, amp: 0.2 };
    k.hoop = { tile: S.water, a: c('main', 1), b: c('hot', 1.05), add: 0.25, spin: 0.9 }; k.mark = { code: S.water, a: c('main', 0.7), b: c('hot', 0.95), alpha: 0.75, add: 0.1, inner: 1, spin: 0.35 }; k.body = 0.8;
  },
  ice(k) { const c = k.c;
    k.add = 0.35; k.spark = { tile: [T.chip, T.chip, T.flake], life: [0.4, 0.95], size: [0.06, 0.15], grow: 0.6, speed: [3, 8], drag: 1.2, g: -9, spin: [2, 9], add: 0.3, a: c('main', 1), b: c('hot', 1.15) };
    k.bits = { tile: [T.flake, T.glint], life: [0.5, 1.1], size: [0.12, 0.3], grow: 1, speed: [0.6, 2.6], up: [0, 0.8], drag: 2, g: -0.8, turb: 0.2, spin: [0.4, 2], add: 0.5, a: c('main', 1.2), b: c('hot', 1.3) };
    k.puff = { tile: [T.dust, T.puff, 5], life: [0.8, 1.6], size: [0.5, 0.9], grow: [1.9, 2.7], speed: [0.5, 2], up: [0, 0.3], drag: 1.8, erode: 0.7, a: [0.5, 0.7, 0.85], b: [0.92, 0.98, 1], alpha: 0.36, spin: [0.1, 0.4], fade: 0.25 };
    k.mote = { tile: T.flake, life: [1, 2], size: [0.04, 0.1], speed: [0.1, 0.4], up: [-0.5, 0.2], turb: 0.35, spin: [0.4, 1.6], add: 0.55, a: c('main', 1.3), b: c('hot', 1.4), fade: 0.3 };
    k.chunk = { geo: 'shard', shape: 'up', spread: 0.8, size: [0.14, 0.3], long: [1.2, 2], speed: [4, 8], g: -16, life: [0.8, 1.5], spin: [5, 13], a: c('deep', 0.9), b: c('hot', 1), emit: 0.5 };
    k.grow = { geo: 'shard', a: c('deep', 0.85), b: c('hot', 1), emit: 0.45, vary: 0.2 }; k.wall = { st: 2, a: c('main', 0.85), b: c('hot', 1.05), add: 0.3, curl: 0, lean: 0.28, height: 1, rise: 0.14 }; k.dome = { st: 2, a: c('main', 1), b: c('hot', 1.1), add: 0.35 };
    k.line = { st: 2, w: 0.22, a: c('main', 0.95), b: c('hot', 1.1), add: 0.35 }; k.line2 = { st: 10, w: 0.12, a: c('main', 1), b: c('hot', 1.2), add: 0.6 };
    k.hoop = { tile: S.ice, a: c('main', 1.1), b: c('hot', 1.2), add: 0.4, spin: 0.5 }; k.mark = { code: S.frost, a: c('main', 0.72), b: c('hot', 1), alpha: 0.85, add: 0.08 }; k.body = 0.85;
  },
  earth(k) { const c = k.c;
    k.add = 0; k.spark = { tile: T.grain, life: [0.4, 0.8], size: [0.25, 0.55], grow: 1.5, speed: [2.5, 6], up: [0.5, 2], drag: 1.6, g: -9, spin: [0.5, 3], a: c('main', 0.9), b: c('hot', 0.9) };
    k.bits = { dust: 1, tile: [T.dust, T.puff, 5], life: [0.6, 1.2], size: [0.5, 0.95], grow: [1.6, 2.2], speed: [0.8, 3], up: [0.3, 1.4], drag: 2, erode: 0.45, a: c('ink', 0.85), b: c('hot', 0.85), alpha: 0.7, spin: [0.1, 0.6], fade: 0.12 };
    k.puff = { dust: 1, tile: [T.dust, 5, 6], life: [0.9, 1.8], size: [0.6, 1], grow: [1.8, 2.6], speed: [0.5, 2.2], up: [0.2, 0.8], drag: 1.8, erode: 0.4, a: c('ink', 0.85), b: c('hot', 0.8), alpha: 0.5, spin: [0.1, 0.4], fade: 0.2 };
    k.mote = { tile: T.grain, life: [0.9, 1.6], size: [0.15, 0.35], grow: 1.2, speed: [0.1, 0.5], up: [0.3, 0.9], turb: 0.3, a: c('main', 0.9), b: c('hot', 0.9), spin: [0.3, 1], fade: 0.25, alpha: 0.9 };
    k.chunk = { geo: 'rock', shape: 'up', spread: 0.75, size: [0.12, 0.36], speed: [3.6, 8], g: -18, life: [1, 1.8], spin: [3, 10], a: c('deep', 1.2), b: c('acc', 0.8), vary: 0.35 };
    k.grow = { geo: 'slab', a: c('deep', 1.15), b: c('acc', 0.8), flat: 1, vary: 0.3, emit: 10.7 }; /* a little ore in the seams, moss on top */ k.plate = { geo: 'plate', a: c('deep', 1.0), b: c('hot', 0.85), flat: 1, vary: 0.35 }; k.wall = { st: 3, a: c('main', 0.85), b: c('hot', 0.8), add: 0, curl: 0, lean: 0.35, height: 0.95, rise: 0.12 }; k.dome = { st: 3, a: c('main', 0.95), b: c('hot', 0.95), add: 0 };
    k.line = { st: 3, w: 0.34, a: c('main', 0.82), b: c('hot', 0.84), add: 0 }; k.line2 = { st: 3, w: 0.18, a: c('acc', 0.9), b: c('hot', 0.95), add: 0 };
    k.hoop = { tile: S.earth, a: c('main', 0.75), b: c('hot', 1.05), add: 0, spin: 0.5 }; k.mark = { code: S.crack, a: c('deep', 0.5), b: [0.016, 0.009, 0.005], alpha: 0.95, add: 0 }; k.body = 1;
  },
  leaf(k) { const c = k.c;
    k.add = 0.1; k.spark = { tile: [T.leaf, T.leaf, T.maple], life: [0.5, 1.1], size: [0.1, 0.22], grow: 0.8, speed: [2.5, 6.5], up: [0.4, 1.6], drag: 2.2, g: -2.5, turb: 0.35, spin: [2, 8], a: c('main', 0.95), b: c('hot', 0.95), vary: 0.35 };
    k.bits = { tile: [T.glow, T.star4], life: [0.5, 1.1], size: [0.06, 0.14], grow: 0.5, speed: [0.8, 2.6], up: [0.4, 1.2], drag: 1.8, turb: 0.4, add: 0.9, a: c('acc', 1.3), b: c('hot', 1.5) };
    k.puff = { tile: [T.dust, T.puff], life: [0.7, 1.4], size: [0.45, 0.8], grow: [1.6, 2.2], speed: [0.4, 1.6], up: [0.2, 0.7], drag: 1.6, erode: 0.8, a: c('main', 0.55), b: c('hot', 0.8), alpha: 0.32, spin: [0.1, 0.4], fade: 0.2 };
    k.mote = { tile: [T.leaf, T.glow, T.leaf], life: [1, 2], size: [0.05, 0.12], speed: [0.1, 0.4], up: [0.3, 0.9], turb: 0.6, spin: [0.6, 3], a: c('main', 1), b: c('hot', 1.1), add: 0.12, fade: 0.2 };
    k.chunk = { geo: 'leaf', shape: 'up', spread: 1, size: [0.22, 0.42], speed: [2.4, 5.5], g: -5, life: [0.9, 1.7], spin: [3, 9], a: c('main', 0.95), b: c('hot', 0.85), vary: 0.4 };
    k.grow = { geo: 'leaf', a: c('main', 0.9), b: c('hot', 0.8), vary: 0.35 }; k.wall = { st: 4, a: c('main', 1.1), b: c('hot', 1), add: 0.1, curl: 0.4, lean: 0.1, height: 1.15 }; k.dome = { st: 4, a: c('main', 1.1), b: c('hot', 1), add: 0.1 };
    k.thick = 1.7; k.line = { st: 4, w: 0.24, a: c('main', 1.05), b: c('hot', 0.95), add: 0, amp: 0.08 }; k.line2 = { st: 4, w: 0.13, a: c('main', 1.15), b: c('acc', 1), add: 0, amp: 0.15 };
    k.hoop = { tile: S.leaf, a: c('deep', 0.95), b: c('main', 1.35), add: 0.03, spin: 0.8 }; k.mark = { code: S.leaf, a: c('main', 0.75), b: c('hot', 0.85), alpha: 0.9, add: 0, inner: 1, spin: 0.25 }; k.body = 0.9;
  },
  magic(k) { const c = k.c;
    k.add = 0.5; k.spark = { tile: T.star4, life: [0.35, 0.85], size: [0.06, 0.15], grow: 0.4, speed: [2.5, 6.5], drag: 2.4, spin: [1, 5], add: 0.85, a: c('main', 1.6), b: c('hot', 1.6) };
    k.bits = { tile: [T.star4, T.star5, T.star4, T.tri], life: [0.5, 1.05], size: [0.13, 0.26], grow: 1, speed: [0.8, 2.6], up: [0.2, 0.8], drag: 2.2, add: 0.8, a: c('main', 1.5), b: c('hot', 1.4), rot: 0, rotv: 0.6, erode: 0.8 };
    k.puff = { tile: [T.dust, T.puff], life: [0.6, 1.2], size: [0.5, 0.9], grow: [1.5, 2], speed: [0.4, 1.4], up: [0.1, 0.6], drag: 1.6, erode: 0.8, a: c('deep', 0.8), b: c('acc', 0.9), alpha: 0.4, add: 0.35, spin: [0.2, 0.6], fade: 0.2 };
    k.mote = { tile: [T.star4, T.star5, T.star4], life: [0.9, 1.8], size: [0.05, 0.12], speed: [0.05, 0.3], up: [0.3, 0.9], turb: 0.2, add: 0.85, a: c('main', 1.7), b: c('hot', 1.6), fade: 0.25 };
    k.chunk = { geo: 'prism', shape: 'sphere', lift: 1, size: [0.12, 0.26], long: [1.2, 1.7], speed: [2.4, 5], g: 0, life: [0.6, 1.1], spin: [3, 9], a: c('main', 1), b: c('hot', 1.1), emit: 0.9 };
    k.grow = { geo: 'prism', a: c('main', 0.95), b: c('acc', 1.1), emit: 0.8, vary: 0.2 }; k.wall = { st: 5, a: c('main', 1.25), b: c('hot', 1.2), add: 0.4, curl: 0, lean: 0, height: 0.95 }; k.dome = { st: 5, a: c('main', 1.2), b: c('hot', 1.2), add: 0.35 };
    k.line = { st: 5, w: 0.24, a: c('main', 1.4), b: c('hot', 1.35), add: 0.4 }; k.line2 = { st: 10, w: 0.09, a: c('main', 1.4), b: c('acc', 1.6), add: 0.55 };
    k.hoop = { tile: S.magic, alpha: 0.7, a: c('main', 1.4), b: c('hot', 1.25), add: 0.3, inner: 1, spin: 0.9 }; k.mark = { code: S.magic, a: c('main', 1.3), b: c('hot', 1.2), alpha: 0.95, add: 0.25, inner: 1, spin: 0.5 }; k.body = 0.8;
  },
  sky(k) { const c = k.c;
    k.add = 0.45; k.spark = { tile: T.spark, life: [0.3, 0.7], size: [0.05, 0.1], grow: 0.3, speed: [4, 9], drag: 2.6, stretch: 0.26, add: 0.5, a: c('main', 1.1), b: c('hot', 1.2), alpha: 0.9 };
    k.bits = { tile: [T.curl, T.feather, T.curl], life: [0.45, 0.95], size: [0.2, 0.44], grow: 1.3, speed: [1.2, 3.4], up: [0.2, 1.2], drag: 2.2, spin: [2, 6], add: 0.25, a: c('main', 0.95), b: c('hot', 1.1), fade: 0.12 };
    k.puff = { tile: [5, 6], life: [0.7, 1.4], size: [0.4, 0.75], grow: [1.7, 2.4], speed: [0.8, 2.6], up: [0, 0.7], drag: 2.2, erode: 0.9, a: [0.55, 0.68, 0.85], b: [1, 1, 1], alpha: 0.55, spin: [0.2, 0.7], fade: 0.16 };
    k.mote = { tile: [T.feather, T.curl, T.spark], life: [1, 1.9], size: [0.06, 0.14], speed: [0.1, 0.5], up: [0.2, 1], turb: 0.55, spin: [0.5, 2.4], add: 0.25, a: c('main', 1), b: c('hot', 1.1), fade: 0.25 };
    k.chunk = { geo: 'feather', shape: 'sphere', lift: 0.9, size: [0.3, 0.55], speed: [2, 4.6], g: -2.6, life: [1, 1.8], spin: [1.5, 5], a: c('main', 0.95), b: c('hot', 1), vary: 0.2 };
    k.grow = null; k.wall = { st: 6, a: c('main', 1.05), b: c('hot', 1.1), add: 0.35, curl: 0.5, lean: 0.3, height: 1.2 }; k.dome = { st: 6, a: c('main', 1.05), b: c('hot', 1.15), add: 0.4 };
    k.line = { st: 6, w: 0.36, a: c('main', 1.05), b: c('hot', 1.15), add: 0.35 }; k.line2 = { st: 10, w: 0.07, a: c('main', 1.1), b: c('hot', 1.2), add: 0.5 };
    k.hoop = { tile: S.sky, a: c('main', 1.05), b: c('hot', 1.15), add: 0.35, spin: 3.4 }; k.mark = { code: S.sky, a: c('main', 0.9), b: c('hot', 1), alpha: 0.7, add: 0.15, inner: 0.8, spin: 2.2 }; k.body = 0.55;
  },
  electric(k) { const c = k.c;
    k.add = 0.85; k.spark = { tile: T.spark, life: [0.16, 0.45], size: [0.035, 0.075], grow: 0.2, speed: [7, 16], drag: 3.2, g: -6, turb: 0.5, stretch: 0.17, add: 0.95, a: c('main', 2.2), b: c('hot', 2) };
    k.bits = { tile: [T.zig, T.zig + 1], life: [0.1, 0.26], size: [0.24, 0.6], grow: 1.15, speed: [0.5, 2], add: 0.9, a: c('main', 1.9), b: c('hot', 1.8), fade: 0.02, over: 0.22 };
    k.puff = { tile: T.glow, life: [0.2, 0.45], size: [0.5, 0.9], grow: 1.4, speed: [0.1, 0.6], add: 0.9, a: c('deep', 0.8), b: c('acc', 0.7), alpha: 0.5 };
    k.mote = { tile: [T.zig, T.spark, T.zig + 1], life: [0.12, 0.3], size: [0.09, 0.22], speed: [0.2, 1.2], add: 0.95, a: c('main', 2), b: c('hot', 1.9), fade: 0.02 };
    k.chunk = { geo: 'bolt', shape: 'sphere', lift: 1, size: [0.18, 0.34], speed: [4, 8], g: -7, life: [0.35, 0.7], spin: [6, 16], a: c('main', 1.3), b: c('hot', 1.4), emit: 0.8, face: false };
    k.grow = null; k.wall = { st: 7, a: c('main', 1.5), b: c('hot', 1.5), add: 0.55, curl: 0, lean: 0.05, height: 1.1 }; k.dome = { st: 7, a: c('main', 1.5), b: c('hot', 1.5), add: 0.55 };
    k.ghost = [c('deep', 0.9), c('main', 1.5)]; k.line = { st: 7, w: 0.27, a: c('main', 1.15), b: c('hot', 1.6), add: 0.35, amp: 0.34, taper: 0, grow: 0.12, tail: 1 }; k.line2 = { st: 7, w: 0.1, a: c('acc', 1.6), b: c('hot', 1.8), add: 0.9, amp: 0.5, taper: 0, grow: 0.12, tail: 1 };
    k.hoop = { tile: S.electric, a: c('main', 1.3), b: c('hot', 1.6), add: 0.3, spin: 5 }; k.mark = { code: S.scorch, a: [0.02, 0.016, 0.03], b: c('main', 2), alpha: 0.7, add: 0.9 }; k.body = 0.7;
  },
  fairy(k) { const c = k.c;
    k.add = 0.35; k.spark = { tile: [T.glint, T.star5, T.glint], life: [0.4, 0.95], size: [0.08, 0.2], grow: 0.5, speed: [2, 5], drag: 2.4, spin: [0.6, 3], add: 0.7, a: c('main', 1.4), b: c('hot', 1.5) };
    k.bits = { tile: T.petal, life: [0.6, 1.3], size: [0.1, 0.2], grow: 1, speed: [1.4, 3.8], up: [0.4, 1.4], drag: 2, g: -1.8, turb: 0.35, spin: [1.4, 5], add: 0.08, a: c('main', 1), b: c('hot', 1), vary: 0.15 };
    k.puff = { tile: [T.dust, T.puff, 6], life: [0.7, 1.3], size: [0.5, 0.85], grow: [1.6, 2.1], speed: [0.4, 1.5], up: [0.1, 0.6], drag: 1.6, erode: 0.8, a: c('main', 0.75), b: c('hot', 0.95), alpha: 0.38, add: 0.15, spin: [0.1, 0.5], fade: 0.2 };
    k.mote = { tile: [T.glint, T.petal, T.star5, T.glint], life: [0.9, 1.9], size: [0.06, 0.13], speed: [0.05, 0.35], up: [0.25, 0.8], turb: 0.4, spin: [0.4, 2], add: 0.5, a: c('main', 1.3), b: c('hot', 1.4), fade: 0.25 };
    k.chunk = { geo: 'petal', shape: 'sphere', lift: 1, size: [0.2, 0.36], speed: [2, 4.8], g: -3.2, life: [0.9, 1.7], spin: [2, 6], a: c('main', 0.95), b: c('hot', 1), vary: 0.15 };
    k.grow = { geo: 'petal', a: c('main', 1), b: c('hot', 1), vary: 0.12 }; k.wall = { st: 8, a: c('main', 1.02), b: c('hot', 1.05), add: 0.2, curl: 0.7, lean: 0.2, height: 0.95 }; k.dome = { st: 8, a: c('main', 1.15), b: c('hot', 1.2), add: 0.45 };
    k.line = { st: 8, w: 0.2, a: c('main', 1.05), b: c('hot', 1.1), add: 0.2, amp: 0.12 }; k.line2 = { st: 8, w: 0.11, a: c('acc', 1.05), b: c('hot', 1.1), add: 0.2, amp: 0.2 };
    k.hoop = { tile: S.fairy, a: c('main', 1.05), b: c('hot', 1.15), add: 0.2, spin: 0.7 }; k.mark = { code: S.fairy, a: c('main', 0.85), b: c('hot', 0.95), alpha: 0.85, add: 0.05, inner: 1, spin: 0.3 }; k.body = 0.8;
  },
  dark(k) { const c = k.c; // living shadow with a bright rim, black moons, crescents, feathers. Shadow is ink and cold flame, never dirty smoke
    k.add = 0; k.spark = { tile: [T.glint, T.moon, T.star4], life: [0.4, 0.95], size: [0.08, 0.19], grow: 0.4, speed: [2, 5.4], drag: 2.2, spin: [0.5, 3], add: 0.6, a: c('acc', 1.3), b: c('hot', 1.4) };
    k.bits = { tile: [T.feather, T.moon, T.feather], life: [0.6, 1.2], size: [0.18, 0.36], speed: [1.2, 3.4], up: [0.3, 1.4], g: -1.2, drag: 2, turb: 0.3, spin: [0.6, 2.6], a: c('deep', 1.6), b: c('acc', 0.8), fade: 0.14, vary: 0.15 };
    k.puff = { tile: [T.wisp, T.blot, 5], life: [0.5, 1], size: [0.35, 0.65], grow: [1.2, 1.6], speed: [0.5, 1.8], up: [0.2, 0.9], drag: 1.8, erode: 1, distort: 0.4, a: [0.012, 0.009, 0.03], b: c('acc', 0.8), alpha: 0.8, spin: [0.15, 0.6], fade: 0.14 };
    k.mote = { tile: [T.glint, T.feather, T.moon], life: [0.9, 1.8], size: [0.07, 0.16], speed: [0.05, 0.3], up: [0.2, 0.8], turb: 0.35, add: 0.35, a: c('acc', 0.9), b: c('hot', 1.3), fade: 0.25 };
    k.chunk = { geo: 'moon', shape: 'sphere', lift: 1, size: [0.24, 0.46], speed: [2.4, 5.4], g: -2, life: [0.7, 1.3], spin: [3, 9], a: c('deep', 1.2), b: c('hot', 1.25), emit: 0.4 };
    k.grow = { geo: 'feather', a: c('deep', 1.4), b: c('acc', 0.95), emit: 0.5 }; k.wall = { st: 9, a: c('main', 1), b: c('hot', 1.1), add: 0, curl: 0.95, lean: 0.2, height: 1.35, rise: 0.16 }; k.dome = { st: 9, a: c('main', 0.95), b: c('hot', 1.1), add: 0 };
    k.core = { st: 12, a: c('acc', 0.75), b: c('hot', 1.2), add: 0 }; k.blade = { st: 12, a: c('acc', 0.75), b: c('hot', 1.2), add: 0 }; k.ray = { st: 13, a: c('acc', 0.75), b: c('hot', 1.2), add: 0 }; k.shade = { st: 0, a: c('acc', 0.75), b: c('hot', 1.15), add: 0 };
    k.line = { st: 9, w: 0.3, a: c('main', 1.1), b: c('hot', 1.1), add: 0, amp: 0.12 }; k.line2 = { st: 10, w: 0.07, a: c('acc', 1.1), b: c('hot', 1.3), add: 0.6 };
    k.hoop = { tile: S.dark, a: c('acc', 0.4), b: c('hot', 1.25), add: 0.12, spin: 0.9 }; k.mark = { code: S.dark, a: c('deep', 0.8), b: c('hot', 1), alpha: 0.95, add: 0.05, inner: 1, spin: 0.4 }; k.body = 1;
  },
  light(k) { const c = k.c;
    k.add = 0.8; k.spark = { tile: T.glint, life: [0.35, 0.9], size: [0.1, 0.26], grow: 0.3, speed: [2.5, 6.5], drag: 2.6, add: 0.95, a: c('main', 1.5), b: c('hot', 1.5) };
    k.bits = { tile: T.ray, life: [0.3, 0.65], size: [0.6, 1.2], grow: 1.5, speed: [1.2, 3], drag: 2, stretch: 0.05, add: 0.95, a: c('main', 0.9), b: c('hot', 0.95), alpha: 0.7, fade: 0.2 };
    k.puff = { tile: T.glow, life: [0.4, 0.9], size: [0.6, 1.1], grow: 1.6, speed: [0.1, 0.8], add: 0.9, a: c('main', 0.7), b: c('hot', 0.6), alpha: 0.42, fade: 0.2 };
    k.mote = { tile: [T.glint, T.glow], life: [1, 2], size: [0.04, 0.12], speed: [0.05, 0.25], up: [0.25, 0.8], turb: 0.3, add: 0.95, a: c('main', 1.5), b: c('hot', 1.6), fade: 0.3 };
    k.chunk = { geo: 'hoop', shape: 'sphere', lift: 1, size: [0.12, 0.24], speed: [2.4, 5], g: 0, life: [0.5, 1], spin: [3, 8], a: c('main', 1.1), b: c('hot', 1.2), emit: 0.6 };
    k.grow = null; k.wall = { st: 10, a: c('main', 1.3), b: c('hot', 1.1), add: 0.55, curl: 0, lean: 0.05, height: 1.5 }; k.dome = { st: 10, a: c('main', 1.15), b: c('hot', 1.2), add: 0.55 };
    k.line = { st: 10, w: 0.2, a: c('main', 1.35), b: c('hot', 1.35), add: 0.55 }; k.line2 = { st: 10, w: 0.08, a: c('acc', 1.3), b: c('hot', 1.4), add: 0.85 };
    k.hoop = { tile: S.light, a: c('main', 1.4), b: c('hot', 1.3), add: 0.45, spin: 0.35 }; k.mark = { code: S.light, a: c('main', 1.1), b: c('hot', 1.1), alpha: 0.9, add: 0.4, inner: 1, spin: 0.2 }; k.body = 0.8;
  },
  poison(k) { const c = k.c;
    k.add = 0.15; k.spark = { tile: T.venom, life: [0.45, 0.95], size: [0.06, 0.14], grow: 0.75, speed: [2.6, 6.4], up: [0.6, 2.2], drag: 0.7, g: -12, stretch: -0.09, add: 0.05, a: c('main', 0.9), b: c('hot', 1) };
    k.bits = { tile: T.bubble, life: [0.5, 1.2], size: [0.1, 0.3], grow: 1.25, speed: [0.7, 2.4], up: [0.5, 1.6], drag: 1.8, turb: 0.2, add: 0.15, a: c('acc', 0.95), b: c('hot', 1.05), fade: 0.06 };
    k.puff = { tile: T.cloud, life: [0.9, 1.7], size: [0.5, 0.85], grow: [1.6, 2.2], speed: [0.4, 1.7], up: [0.1, 0.6], drag: 1.7, erode: 0.9, a: c('acc', 0.62), b: c('main', 1.02), alpha: 0.66, spin: [0.1, 0.5], fade: 0.18 };
    k.mote = { tile: [T.spore, T.bubble, T.spore], life: [1, 2], size: [0.05, 0.13], speed: [0.05, 0.3], up: [0.2, 0.8], turb: 0.4, spin: [0.3, 1.2], add: 0.2, a: c('acc', 1), b: c('hot', 1.1), fade: 0.25 };
    k.chunk = { geo: 'drop', shape: 'up', spread: 0.7, size: [0.1, 0.24], long: [1, 1.5], speed: [3.4, 7], g: -16, life: [0.7, 1.2], spin: 2, a: c('main', 0.85), b: c('hot', 1), emit: 0.2, vary: 0.15 };
    k.grow = { geo: 'cap', a: c('acc', 0.85), b: c('hot', 0.95), emit: 0.25, vary: 0.2 }; k.wall = { st: 11, a: c('main', 0.85), b: c('hot', 0.98), add: 0.1, curl: 0.9, lean: 0.15, height: 0.95, rise: 0.2 }; k.dome = { st: 11, a: c('main', 0.95), b: c('hot', 1.05), add: 0.15 };
    k.line = { st: 11, w: 0.2, a: c('main', 0.9), b: c('hot', 1), add: 0.1, amp: 0.12 }; k.line2 = { st: 11, w: 0.1, a: c('acc', 0.95), b: c('hot', 1), add: 0.1, amp: 0.2 };
    k.hoop = { tile: S.poison, a: c('main', 0.95), b: c('hot', 1.05), add: 0.06, spin: 0.7 }; k.mark = { code: S.splat, a: c('main', 0.55), b: c('hot', 0.8), alpha: 0.85, add: 0, inner: 0 }; k.body = 0.85;
  },
};
/** a creature whose sign is not the moon but its heart and its voice: splinters of its stone and thin rings of sound */
function echo(k) { const c = k.c; k.echo = true; k.hoop = { tile: 29, a: c('acc', 0.8), b: c('hot', 1.1), add: 0.25, spin: 0 }; k.mark = { code: 29, a: c('acc', 0.8), b: c('hot', 1), alpha: 0.9, add: 0.1, inner: 0, spin: 0 }; k.spark = { ...k.spark, tile: [T.glint, T.spark, T.glint] }; k.bits = { ...k.bits, tile: T.feather }; k.mote = { ...k.mote, tile: [T.glint, T.feather, T.spark] }; k.chunk = { ...k.chunk, geo: 'shard', size: [0.12, 0.26], a: c('acc', 0.7), b: c('hot', 1.05), emit: 0.55 }; }
/** own: colours of one creature instead of those of its class, { main, hot, deep, acc } */
export function buildKits(only = null, own = null) { const K = {}; CLASSES.forEach((cls, i) => { if (only && cls !== only) return; const k = (K[cls] = base(cls, i, own)); MAKE[cls](k); if (own?.echo) echo(k); k.puff.soft = true; k.sparkUp = mix(k.spark, { shape: 'up', spread: 0.6 }); k.sparkCone = mix(k.spark, { shape: 'cone', spread: 0.3 }); k.sparkRing = mix(k.spark, { shape: 'disc', up2: 0.4 }); k.puffRing = mix(k.puff, { shape: 'disc', speed: [2, 4.5], drag: 2.4, soft: true }); k.puffUp = mix(k.puff, { shape: 'up', spread: 0.5, soft: true }); k.gather = mix(k.spark, { shape: 'gather', g: 0, drag: 0, turb: 0, up: 0, life: [0.25, 0.45], size: [0.05, 0.11], grow: 0.5, stretch: Math.sign(k.spark.stretch || 1) * 0.1, over: 0.18, omega: 3 }); k.bitsRing = mix(k.bits, { shape: 'disc', speed: [2, 4.4], drag: 2 }); k.bitsUp = mix(k.bits, { shape: 'up', spread: 0.6 }); k.moteCol = mix(k.mote, { shape: 'column', speed: [0.4, 1.2], over: 0.6 }); k.chunkRing = mix(k.chunk, { shape: 'ring', lift: 1.1, speed: [2.4, 5] }); k.chunkCone = mix(k.chunk, { shape: 'cone', spread: 0.4 }); k.wake = mix(k.bits, { life: [0.25, 0.5], speed: [0.1, 0.6], up: Array.isArray(k.bits.up) ? [k.bits.up[0] * 0.3, k.bits.up[1] * 0.3] : 0 }); k.hoopLit = mix(k.hoop, { inner: 1 }); }); return K; }
