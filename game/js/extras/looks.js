// The surfaces the small props wear in each part of the world, so a brazier in the marsh is not the same brazier as one in the desert.
import { S } from '../world/places/kit/layers.js';
import { palette } from '../world/places/kit/village.js';

const leaf = (c) => S('leaves', c, { kind: 'leaf', jit: .16 }), tuft = (c) => S('tuft', c, { kind: 'leaf', jit: .15 }), bloom = (c) => S('blossom', c, { kind: 'leaf', jit: .12 });
const L = { // [stone, rock, carved trim, wood, beam, metal, cloth, leaves, flowers, grass, earth, lamp light, snow]
  goldgrass: ['#c9b48c', '#b9a27a', '#e0cfa8', '#a5764a', '#7d5636', '#8a7a5a', '#d9763f', '#9aa647', '#ffd36b', '#c3b255', '#8f6f48', '#ffb45c'],
  elderwood: ['#8f9482', '#7f8574', '#b5b59b', '#7a5a3c', '#5d4530', '#6f6b57', '#5d8f4f', '#5f8a3c', '#f2e3a0', '#7f9a48', '#5c4632', '#ffc070'],
  bloomvale: ['#d3bfb3', '#bfa99d', '#f2ddd0', '#c79a74', '#a87a58', '#d0a262', '#ef93ae', '#7fa851', '#ff9cc0', '#a8c060', '#8d6a4c', '#ffb98a'],
  mirefen: ['#7e8574', '#6d7466', '#a3a588', '#6f5d43', '#544533', '#7a735a', '#8b9d3f', '#6f8a3c', '#c9e05a', '#8a9440', '#4b3f30', '#d8f07a'],
  duskmoor: ['#7b7b86', '#6b6a75', '#a5a3b0', '#5f5348', '#4a4038', '#6d6a78', '#6f63a8', '#5d6b55', '#b7b2ff', '#77765a', '#463d3a', '#a9a4ff'],
  sunscar: ['#cf9563', '#c2824f', '#e8bd8a', '#a8713f', '#7f5230', '#9a7a48', '#c2492f', '#8f9a52', '#ffb35c', '#c9b06a', '#c08a55', '#ffb060'],
  cinderhorn: ['#5a5250', '#4b4442', '#8a7a70', '#5b4438', '#40312a', '#7a5a48', '#d8481f', '#7a6a3f', '#ff7a3a', '#8a7750', '#3d3230', '#ff8a3a'],
  hollowdeep: ['#696575', '#5c5868', '#9993a8', '#6d5a48', '#4f4236', '#75708a', '#7a5ac8', '#6a7f86', '#9fe8ff', '#77858a', '#4a4350', '#9fe0ff'],
  frostmantle: ['#b4c0cc', '#a3b0bd', '#dbe6ee', '#8a705a', '#665241', '#8593a0', '#4f8fc0', '#7f9a90', '#cfeaff', '#a9b8ac', '#8d8a86', '#ffc88a', 1],
  stormbreak: ['#8d9298', '#7d8288', '#b9bdc0', '#7f6a55', '#5f4e3f', '#7f8a94', '#3f6fb0', '#76895a', '#ffe88a', '#8f9a66', '#5f564c', '#ffd070'],
  empire: ['#d9d0bd', '#b9ae99', '#efe8d8', '#9a7350', '#6f5038', '#c29a50', '#9c3a4a', '#7f9450', '#e8c8ff', '#a9a468', '#8f7d60', '#ffc070'],
  cogspire: ['#9c8d7c', '#877a6d', '#c4b49c', '#80583a', '#5b3f2b', '#b98a4a', '#2f7f8a', '#8a944f', '#ffd23f', '#a59a5a', '#6d5a46', '#ffce5c'],
  lanternport: ['#a99b88', '#958876', '#d3c5ac', '#6f7a78', '#51605f', '#a08250', '#c84a3a', '#7f9a5a', '#ffcf8a', '#a2a567', '#7d6b55', '#ffb35c'],
  coral: ['#d8c9ae', '#c9b69a', '#f3e6cc', '#b98f66', '#93704e', '#b5a070', '#2f9fb0', '#76a869', '#ff9f8a', '#b9bf73', '#d9c08f', '#ffc98a'],
  deep: ['#6f8f98', '#5f7f88', '#a3c2c4', '#5f7a78', '#465e5e', '#8aa09a', '#2f8fa0', '#5fa08a', '#8fffe8', '#6fa08a', '#8a9a88', '#8ffff0'],
  skyshards: ['#c5c6d6', '#aeb0c6', '#e6e4f2', '#a38a98', '#7a6675', '#c0a8d8', '#8a6ad8', '#8fb088', '#d8b8ff', '#a4bd8c', '#9a90a0', '#d8c0ff'],
  halo: ['#d6cba8', '#b9ac8a', '#efe6c8', '#9a7850', '#6f5638', '#d8b45a', '#5a4a8a', '#8fa055', '#ffe9a0', '#b4b066', '#8a7a5c', '#ffd98a'],
};
const made = new Map();
/** All surfaces of a region. rock = raw rock, stone = worked stone, earth = bare soil. */
export function look(region) {
  if (made.has(region)) return made.get(region); const q = L[region] || L.goldgrass, [stone, rock, trim, wood, beam, metal, cloth, lf, fl, gr, earth, light, snow] = q, sand = region === 'sunscar', dark = region === 'cinderhorn', fine = region === 'empire' || region === 'skyshards' || region === 'halo';
  const K = palette({ wall: S('plaster', trim), trim: S(fine ? 'marble' : 'plaster', trim, { scale: .5 }), stone: S(sand ? 'adobe' : fine ? 'ashlar' : 'cobble', stone, { scale: fine ? .5 : .8 }), foot: S('cobble', rock), step: S('plaster', trim, { scale: .5 }), beam: S('wood', beam), wood: S('plank', wood), metal: S('metal', metal), gold: S('gold', '#e8b84a'), cloth: S('cloth', cloth), cloth2: S('cloth', '#f1e6cf'), rope: S('cloth', '#a58a5c'), leaf: leaf(lf), flower: bloom(fl), grass: tuft(gr), light });
  K.rock = S(dark ? 'basalt' : sand ? 'adobe' : 'rock', rock, { scale: dark ? .6 : .32 }); K.earth = S('dirt', earth, { scale: .5 }); K.snowy = !!snow; K.region = region; K.snow = S('snow', '#eef4fa', { scale: .4 }); K.moss = S('moss', lf, { scale: .5 }); K.hue = fl; made.set(region, K); return K;
}
