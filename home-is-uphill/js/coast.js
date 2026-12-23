// Everything wet, in one place: the sea, the shore, the tarn and the fishing. main.js makes one of these and calls update().
import { Sea, SAND } from './sea.js';
import { Shore } from './shore.js';
import { ShoreSound } from './shore-sound.js';
export class Coast {
  constructor(g) {
    this.g = g; const v = g.village; this.sea = new Sea(g.world, v.lamps.filter(p => g.world.land.at(p.x, p.z) < 6).map(p => ({ x: p.x, y: p.y, z: p.z })));
    const P = v.pier; this.sea.u.uPier.value.set((P.x0 + P.x1) / 2, P.z, (P.x1 - P.x0) / 2, 1.15); this.shore = new Shore(this); this.sound = new ShoreSound(g.snd, this.shore);
  }
  // Is it sand here?
  sandy(x, z) { return SAND.some(([a, b, r]) => Math.abs(z - b) < r + 14) && x < -438 && x > -490; }
  update(dt) { const on = this.g.trek.cave ? false : true; this.sea.update(dt); this.shore.update(dt, this.g.cam); this.sound.update(dt, this.g.cam, on); }
}
