// The Blowhole: stand on it, wait for the sea, and go up thirty metres.
export class Hole {
  constructor(J) { this.J = J; const p = J.land.places.find(q => q.name === 'hole'); J.spots.push({ id: 'blow', x: p.x, z: p.z, r: 2.6, say: 'Stand on the hole', on: () => J.w.y < 12 && J.tale.has('blow') && !J.tale.busy, act: () => J.tale.act(() => this.up()) }); }
  async up() { const J = this.J, g = J.g, first = J.tale.at('hole'), p = J.land.places.find(q => q.name === 'lip'); J.w.auto = null; await g.veil(true); J.w.place(p.x, p.z, .9); J.cam.snap(J.w); if (first) J.tale.go('east'); J.keep(); g.veil(false); }
  update() { }
}
