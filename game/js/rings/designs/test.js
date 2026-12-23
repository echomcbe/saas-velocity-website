import { S, M } from './kit.js'; import { face, birdHead, topHead, dragonHead } from './heads.js';
export const test = {
 fire_h1: (j) => face(j, { R: 1, s: S.bronze, c: '#c98a48', w: .86, h: .92, d: .75, muz: { w: .44, h: .32, d: .42, y: -.32, z: .6, c: '#e6b878' }, browA: .42, tilt: .3, eye: { c: '#ff8a1e', slit: .5 }, nose: { r: .15, c: '#3a1414' }, fangs: .3, smile: .2 }),
 fire_h2: (j) => birdHead(j, { R: 1, c: '#c4483a', crown: '#3a2a24', throat: '#ead2a8', ring: '#1fb5b0', beak: { L: 2, h: .4 } }),
 fire_h3: (j) => topHead(j, { L: 2, W: 1, H: .6, s: S.scale, c: '#4a7a3c', cell: .16 }),
 fire_h4: (j) => dragonHead(j, { R: 1, s: S.scale, c: '#3a4a8c', c2: '#c9b48a', cell: .16 }),
};
