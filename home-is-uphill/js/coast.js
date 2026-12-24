// Everything wet, in one place: the sea, the shore, the tarn and the fishing. main.js makes one of these and calls update().
import { Sea, SAND } from './sea.js';
import { Shore } from './shore.js';
import { ShoreSound } from './shore-sound.js';
import { mirrored } from './mirror.js';
import { Tarn } from './tarn.js';
import { Angling } from './angling.js';
import { ISLE } from './isle.js';
export class Coast {
  constructor(g) {
    this.g = g; const v = g.village; this.sea = new Sea(g.world, v.lamps.filter(p => g.world.land.at(p.x, p.z) < 6).map(p => ({ x: p.x, y: p.y, z: p.z })));
    const P = v.pier; this.sea.u.uPier.value.set((P.x0 + P.x1) / 2, P.z, (P.x1 - P.x0) / 2, 1.15); this.shore = new Shore(this); this.sound = new ShoreSound(g.snd, this.shore);
    if (this.sea.mir) { for (const G of v.groups) if (G.name === 'harbour') mirrored(G.group); for (const b of this.shore.boats) if (b.g) mirrored(b.g.children[0]); mirrored(g.hero.root); }
    if (ISLE.main) try { this.tarn = new Tarn(this); this.tarn.open(this.shore.mark); } catch (e) { console.warn('tarn', e); }
    if (ISLE.main) this.rod = new Angling(this);
  }
  // Is it sand here?
  sandy(x, z) { return SAND.some(([a, b, r, w0, w1]) => Math.abs(z - b) < r + 14 && x < w1 && x > w0); }
  update(dt) { const on = !(this.g.trek.cave && !this.g.trek.cave.outside); this.sea.update(dt); this.shore.update(dt, this.g.cam); if (this.tarn) this.tarn.update(dt, this.g.cam); this.sound.update(dt, this.g.cam, on); }
}
