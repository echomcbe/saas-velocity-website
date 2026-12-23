// Everything wet, in one place: the sea, the shore, the tarn and the fishing. main.js makes one of these and calls update().
import { Sea } from './sea.js';
export class Coast {
  constructor(g) {
    this.g = g; const v = g.village; this.sea = new Sea(g.world, v.lamps.filter(p => g.world.land.at(p.x, p.z) < 6).map(p => ({ x: p.x, y: p.y, z: p.z })));
    const P = v.pier; this.sea.u.uPier.value.set((P.x0 + P.x1) / 2, P.z, (P.x1 - P.x0) / 2, 1.15);
  }
  update(dt) { this.sea.update(dt); }
}
