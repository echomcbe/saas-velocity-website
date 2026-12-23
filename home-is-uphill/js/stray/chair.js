// The rope chair: a rope from his cliff to hers, and a seat hanging off it.
export class Chair {
  constructor(J) { this.J = J; }
  async ride(to) { const J = this.J, g = J.g, p = J.land.places.find(q => q.name === (to === 'west' ? 'westchair' : 'eastchair')); await g.veil(true); J.w.place(p.x, p.z, to === 'west' ? -1.6 : 1.6); J.cam.snap(J.w); g.veil(false); }
  update() { }
}
