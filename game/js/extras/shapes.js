// Lets the town builder's worker (js/world/places/worker.js) draw our props off the main thread: one entry with build(B, env) for every function in props.js.
import * as D from './props.js';
import { look } from './looks.js';

const all = {}; for (const [k, f] of Object.entries(D)) all[k] = { seed: 7 + k.length * 13, build: (B, e) => { B.r = seeded(e.seed || 7 + k.length * 13); f(B, look(e.region), e); }, finish: { cell: k === 'thorns' || k === 'needle' ? .4 : .22, chunk: 0, ao: k === 'glory' || k === 'gate' || k === 'gateLast' ? 0 : .9, floorY: /gate|cage|lid|wheel|Leaf|vine|door/i.test(k) ? null : 0 } };
function seeded(s) { return () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export const { hint, keepbox, lid, glory, brazier, flame, thorns, ash, iceFoot, boulder, rubble, mound, hole, needle, pod, bigLeaf, bud, bloom, vine, anchor, coil, spark, cage, gallows, basin, basinWater, stream, wheel, windRing, windWheel, stander, stanzaLight, vault, vaultDoor, dolmen, painting, guardian, mud, mistRing, moonDish, start, gate, gateLast, peddler, rug, bottle } = all;
export default all;
