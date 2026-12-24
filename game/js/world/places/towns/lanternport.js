// Lanternport, the harbour city at the end of the Longwater. Everything arrives here by water after dark, so the whole town learned to be seen. On the hill two crooked towers hold the Deep Fish,
// a lantern of paper and cane as long as three houses; its light hangs out over the roofs on a rod, and every ship steers by it. Below it: terraces of thin houses with fins of glazed tile, the lanes
// where the lanterns are made, a square round a tree of glass bells, a market that opens when others go to bed, quiet gardens on the water and a harbour with a hall like a fish.
// Files: _site (plan, water, quays, bridges, hill), _parts (roofs, house forms, lanterns, boats), _homes (who lives where), _rooms (inside), _big (landmark and great buildings), _life (quarters).
import { TAU, PI, sin, cos, hypot } from '../kit/mesh.js';
import * as L from './lanternport_parts.js';
import * as T from './lanternport_site.js';
import * as M from './lanternport_homes.js';
import * as G from './lanternport_big.js';
import * as Q from './lanternport_life.js';
export const { K, boat } = L, CAN = T.CAN;
let PLAN = null; const plan = () => PLAN || (PLAN = T.lots(M.dealer()));

export default { id: 'lanternport', seed: 71, finish: { cell: 1.6 }, farFinish: { ao: 0, cell: 8, chunk: 0 },
  far(B) { const { Hs } = plan(); T.hill(B, true); for (const h of Hs) Q.farHouse(B, h); const t = T.HILL[3]; B.at(t.x, t.y, t.z, Q.LOOK, () => G.landmark(B, true)); B.at(196, 0, 108, -2.6, () => G.fishHall(B, true)); for (const [x, z, c, l] of Q.MOUTH) B.at(x, 0, z, 0, () => G.mouthLight(B, c, l, true)); Hs.forEach((h, i) => { if (i % 5 === 0) B.lamp(h.x + sin(h.yaw) * 5, h.y + 3.4, h.z + cos(h.yaw) * 5, L.LAMPS[i % 6], 18, .8); }); },
  build(B) {
    Q.fixed(B); const { Hs, over } = plan(); T.hill(B); T.quays(B, Hs); T.bridges(B, (B2) => Q.onBridge(B2)); for (const h of Hs) M.house(B, h); for (const o of over) M.across(B, o);
    const t = T.HILL[3]; B.at(t.x, t.y, t.z, Q.LOOK, () => G.landmark(B, false)); Q.life(B, Hs); T.ground(B, Hs); T.water(B);
  } };
