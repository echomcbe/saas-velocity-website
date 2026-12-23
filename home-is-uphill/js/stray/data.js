// The Stray, the free first island: everything the rest of the game needs to know before it is loaded.
import W from './words.js';
// Fires you can find and light. k: which trail. i: which point of it you leave from.
const fires = [
  { id: 'organfire', name: 'The top of the pipes', line: 'Somebody sat here and listened to the wind play the rocks.', x: -286, z: 176, k: 1, i: 8, flag: [.40, .052, .036] },
  { id: 'burrows', name: 'The puffin street', line: 'Holes on both sides, and a fire pit in the middle of the road.', x: -388, z: 62, k: 1, i: 60, flag: [.52, .30, .045] },
  { id: 'wreckfire', name: 'The ribs', line: 'Half a boat, standing in the grass. A good wall.', x: 128, z: 88, k: 2, i: 100, flag: [.055, .14, .24] },
  { id: 'headfire', name: 'The lee of the Head', line: 'The last dry place before the tower.', x: 372, z: -92, k: 4, i: 30, flag: [.40, .052, .036] }];
// The three people. They trade like everybody else in the game; what they say is in words.js and how they say it in talk.js.
const folk = {
  hesper: { camp: 'hesper', tall: 1.46, voice: 2, wares: [], buys: [[{ feather: 2 }, 3], [{ fish: 1 }, 3]], sells: [[{ berry: 4 }, 3]], ammo: [[{ arrow: 3 }, 3, { feather: 2 }]], swaps: [[{ glass: 2 }, { berry: 4 }], [{ wood: 2 }, { feather: 3 }]] },
  corwin: { camp: 'corwin', tall: 1.97, voice: 0, wares: [], buys: [[{ meat: 1 }, 7], [{ mush: 3 }, 4]], sells: [[{ peg: 1 }, 4], [{ wood: 3 }, 2]], ammo: [[{ arrow: 4 }, 4, { wood: 2 }]], swaps: [[{ wood: 2 }, { peg: 1 }], [{ feather: 2 }, { wood: 3 }]] },
  pell: { camp: 'pell', tall: 1.74, voice: 1, wares: [], buys: [[{ glass: 1 }, 2], [{ feather: 1 }, 2]], sells: [[{ glass: 2 }, 3], [{ peg: 1 }, 4]], ammo: [[{ arrow: 3 }, 3, { glass: 2 }]], swaps: [[{ glass: 1 }, { feather: 2 }], [{ coin: 0 }, { glass: 0 }]].slice(0, 1) } };
for (const k in folk) Object.assign(folk[k], W.people[k], { id: k });
export const STRAY = {
  id: 'stray', main: false, dir: 'isles/stray/', fires, bare: true, size: 2048, lee: [-352, 292, 60, 26], sand: [[-352, 276, 26, -440, -262]], flowers: ['pink', 'pink', 'star', 'cotton'],
  folk, camps: { arch: 0, hesper: 1, pell: 2, corwin: 3 },
  // Room to move around the houses and the fires: x, z, how far, which trail.
  clear: L => { const P = n => L.places.find(p => p.name === n), o = []; for (const [n, r, ks] of [['cove', 44, [0]], ['arch', 14, [0]], ['hesper', 34, [1, 2]], ['westchair', 14, [1, 2]], ['pell', 26, [2]], ['hole', 17, [2]], ['lip', 16, [3]], ['corwin', 36, [3, 4]], ['eastchair', 16, [3, 4]], ['tower', 22, [4]]]) { const p = P(n); if (p) for (const k of ks) o.push([p.x, p.z, r, k]); } return o; },
  pier: { x0: 9000, x1: 9001, z: 9000, w: 1, y: 0 },
  // Where the story takes you. open: which trails you may walk on, one bit each.
  steps: [{ id: 'shore', name: 'The Organ', trail: 0, wall: 0, open: 1 }, { id: 'hesper', name: 'Quill West', trail: 1, open: 2 }, { id: 'hole', name: 'The Blowhole', trail: 2, open: 6 }, { id: 'corwin', name: 'Quill East', trail: 3, open: 30 }, { id: 'crown', name: 'The Head', trail: 4, wall: 2, open: 30 }],
  places: { cove: ['The cove', 'Pebbles, weed, and one goat.'], arch: ['The arch', 'Dry under here. Nearly.'], hesper: ['Quill West', 'Smoke, nettles, a line of socks.'], pell: ['The Museum of Things That Were Not Mine', 'A boat, upside down, with a chimney through it.'], hole: ['The Blowhole', 'A flat rock with a hole in it. The hole is breathing.'], lip: ['The ledge', 'The sea put me here.'], corwin: ['Quill East', 'Barrels, coils, a very tidy woodpile.'], tower: ['The lamp', 'Dark for nine years.'], cellar: ['The oil cellar', 'Old stone steps, going up out of the water.'] },
  // Low stones in somebody's way: trail, point, side of the path, size.
  stones: [[1, 14, .8, .3], [1, 52, -.8, .28], [1, 88, .8, .31], [2, 12, -.8, .29], [2, 96, .8, .3], [4, 16, -.8, .3]],
  // The seven mountains stand in the north. x, z, size, how tall, turn, which shape; the last one is home.
  far: [[-1900, -4700, 1.5, 1.35, 1.2, 1], [900, -5900, 1.45, 1.1, 2.7, 0], [-4300, -6400, 1.55, 1.25, 5.1, 2], [3300, -7400, 1.7, 1.2, .3, 1], [-1300, -8300, 1.9, 1.25, 2.2, 2], [-6900, -8600, 2, 1.1, .4, 0], [900, -10900, 1.7, 1.35, .9, 0]], home: 6,
  title: [[[-700, 60, 560], [120, 44, -60]], [[-560, 74, 700], [160, 44, -60]]],
};
