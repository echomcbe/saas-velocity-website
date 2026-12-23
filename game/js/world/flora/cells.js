// Where each painted leaf, flower and bark lies in the textures of paint.js. No imports, so that worker.js can read it too.
export const GRID = 8;
// name: [column, row, columns wide, rows high]
export const CELL = {
  round: [0, 0, 1, 1], round2: [1, 0, 1, 1], lance: [2, 0, 1, 1], lance2: [3, 0, 1, 1], lobed: [4, 0, 1, 1], tiny: [5, 0, 1, 1], tiny2: [6, 0, 1, 1], spray: [7, 0, 1, 1],
  needle: [0, 1, 1, 1], bough: [1, 1, 1, 1], scaly: [2, 1, 1, 1], snowy: [3, 1, 1, 1], blossom: [4, 1, 1, 1], blossom2: [5, 1, 1, 1], cup: [6, 1, 1, 1], fan: [7, 1, 1, 1],
  strand: [0, 2, 1, 2], moss: [1, 2, 1, 2], frond: [2, 2, 1, 2], fern: [3, 2, 1, 2], feather: [4, 2, 1, 2], broad: [5, 2, 1, 2], kelp: [6, 2, 1, 2], ivy: [7, 2, 1, 2],
  tuft: [0, 4, 1, 1], plume: [1, 4, 1, 1], heather: [2, 4, 1, 1], spike: [3, 4, 1, 1], daisy: [4, 4, 1, 1], poppy: [5, 4, 1, 1], bells: [6, 4, 1, 1], orchid: [7, 4, 1, 1],
  star: [0, 5, 1, 1], lily: [1, 5, 1, 1], pad: [2, 5, 1, 1], coal: [3, 5, 1, 1], shard: [4, 5, 1, 1], seafan: [5, 5, 1, 1], polyp: [6, 5, 1, 1], twig: [7, 5, 1, 1],
  bamboo: [0, 6, 1, 1], ginkgo: [1, 6, 1, 1], puff: [2, 6, 1, 1], clover: [3, 6, 1, 1], cloud: [4, 6, 1, 1], wing: [5, 6, 1, 1], leaf1: [6, 6, 1, 1], dot: [7, 6, 1, 1],
  petal: [0, 7, 1, 1], fish: [1, 7, 1, 1], shadow: [2, 7, 1, 1], thistle: [3, 7, 1, 1], cattail: [4, 7, 1, 1], bush: [5, 7, 1, 1], snowbough: [6, 7, 1, 1], raceme: [7, 7, 1, 1],
};
export const cellUV = (name) => { const c = CELL[name] || CELL.round, e = 0.012; return [(c[0] + e) / GRID, 1 - (c[1] + c[3] - e) / GRID, (c[0] + c[2] - e) / GRID, 1 - (c[1] + e) / GRID]; };
export const SURF = { bark: 0, birch: 1, stone: 2, skin: 3, palm: 4, slate: 5, grain: 6, glass: 7 };
