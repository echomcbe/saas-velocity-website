// The Deep: the lightship Patience. The last wave of the war carried her up onto this rock, and she never stopped shining. She was told to wait here until somebody came to fetch her.
// Nobody came, so her keepers planted beans on the deck; then somebody needed a bed, and somebody a loaf, and by now a whole small world lives on her, under her and round her.
import { PI, sin, cos } from '../kit/mesh.js';
import * as W from '../kit/village.js';
import * as X from './deep_parts.js';
import * as SH from './deep_ship.js';
import * as DK from './deep_deck.js';
import * as R from './deep_rock.js';
import * as Y from './deep_yard.js';
import * as C from './deep_crags.js';
import * as L from './deep_land.js';
export const K = X.K;
const YAW = .55, c = cos(YAW), s = sin(YAW), ship = (x, z) => [x * c + z * s, -x * s + z * c];
/** Everything other files of the game look for, in the order in which it has always been listed. */
function fixed(B) { for (const [k, x, y, z, yaw, o] of [['smoke', -4.54, 12.23, -12.08, .55], ['deck', 1.41, 6.6, 1.67, .55], ['npc', -.37, 6.6, -4.28, .55], ['cook', 17.8, .12, 5.66, 1.942], ['npc', 19.9, 0, 17.29, -2.2, { role: 'trader' }], ['shop', 18.09, 0, 15.97, .942], ['bed', 5.83, .25, 24.36, 2.7], ['shrine', -12.39, .6, 19.34, 5.542], ['memorial', 12.82, 0, -7.01, 2.542], ['smoke', 0, 12, -10, 0]]) B.spot(k, x, y, z, { yaw, ...o }); }

export default { id: 'deep', seed: 95, finish: { cell: 1 }, farFinish: { ao: 0, cell: 5 },
  far(B) { C.giants(B); B.at(0, 0, 0, YAW, () => { SH.hull(B, true); SH.name(B, 1, -3.6, 3.7, 2.5, 1); SH.name(B, -1, -27, 3.7, 2.5, 1); SH.tower(B, true); SH.light(B, true); B.box(X.pk('#d8a24a'), 4.25, 6.6, -10.4, 4.9, 3.2, 6); B.cyl(X.RED, 5.23, 9.6, -8.5, .8, .75, 2.8, 8); }); B.at(0, 0, 0, YAW, () => { for (const z of [-22, -12, -2, 8]) B.box(X.DROCK, 0, -.6, z, 7, 2.4, 1.4); }); B.lamp(-10.4, 24, -16.2, '#ffe0a0', 16, .7); },
  build(B) {
    const G = (x, z) => (B.ground ? B.ground(x, z) : 0), Gs = (x, z) => G(...ship(x, z));
    fixed(B);
    B.at(0, 0, 0, YAW, () => { SH.hull(B); SH.solid(B); SH.decks(B); SH.rails(B); SH.face(B); SH.cradle(B, Gs); SH.ways(B, Gs); SH.tower(B); SH.light(B); SH.engine(B); DK.mainDeck(B); DK.foredeck(B); DK.poop(B); DK.dress(B); Y.hold(B); });
    R.bay(B, G); R.moorings(B, G, (x, y, z) => { const p = ship(x, z); return [p[0], y, p[1]]; });
    Y.ways(B, G); Y.yard(B, G); Y.buoyHut(B); Y.workshop(B, G); Y.waves(B, G, C.goat(B, G)); Y.west(B, G); Y.south(B, G); Y.harbour(B, G);
    C.beach(B, G); C.rocks(B, G); C.cleft(B, G); C.pools(B, G); L.terraces(B, G); L.orchard(B, G); L.boneyard(B, G); L.drying(B, G); L.mowers(B, G);
    const Kg = { ...K, wall: X.pk('#8fb0b0'), foot: X.ROCK, trim: X.WHITE }, Kk = { ...K, roof: X.TEAL, stone: X.ROCK, wood: X.pk('#c09a68') };
    X.hush(B, () => { W.kitchen(B, Kk, 19, 6, -1.2, {}); W.shop(B, K, 19.5, 17, -2.2, {}); W.guestHouse(B, Kg, 6, 24, 2.7, { c1: X.cl('#5f8a9a'), c2: X.cl('#c8553c'), rug: X.cl('#d8a02c'), roofFn: Y.boatRoof(B) }); W.shrine(B, K, -13, 20, 2.4, 'water', { stone: K.trim }); W.memorial(B, K, 13.5, -8, -.6, 'water'); });
    void PI;
  } };
