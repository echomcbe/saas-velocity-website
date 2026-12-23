// Who sleeps where. Every creature likes the nest of its own class best; flyers like a perch, and straw is fine for everybody.
export class Settle {
  constructor(C) { this.C = C; this.of = new Map(); } get B() { return this.C.B; }
  cls(r) { return this.C.g.data.byId?.[r.id]?.cls; }
  like(r, s) { const d = this.C.g.data.byId?.[r.id]; if (s.cls) return s.cls === d?.cls ? 3 : .6; return /perch/.test(s.p || '') ? (d?.lives === 'air' ? 2.4 : .3) : 1.2; }
  taken(b, id, uid) { for (const [u, n] of this.of) if (u !== uid && n.b === b.id && n.id === id) return true; return false; }
  nest(b, r) { const mine = this.of.get(r.uid), L = b.stats.nests.filter((s) => !this.taken(b, s.part, r.uid)).map((s) => [this.like(r, s) + (mine?.id === s.part ? .4 : 0), s]).sort((p, q) => q[0] - p[0]); if (!L.length) { this.of.delete(r.uid); return null; } this.of.set(r.uid, { b: b.id, id: L[0][1].part }); return L[0][1]; }
  yard(b) { const w = this.B.g.world; let best = null; for (let i = 0; i < 40; i++) { const a = i * 2.4, k = 2 + i * .45, x = Math.cos(a) * k, z = Math.sin(a) * k; if (b.rooms.find(x, b.ground(x, z) + .3, z)) continue; const [X, Z] = b.toWorld(x, z), y = w.heightAt(X, Z); if (b.solid.inside(X, y + .8, Z, .8) || Math.abs(y - b.y) > 3) continue; best = { x: X, y, z: Z }; if (i > 5) break; } return best || { x: b.x, y: w.groundAt(b.x, b.y + 4, b.z), z: b.z }; }
  place(b, r) { const s = this.nest(b, r); if (s) { const q = b.world(s); return { pos: { x: q.x, y: q.y, z: q.z }, nest: { x: q.x, y: q.y, z: q.z }, yaw: q.yaw }; } return { pos: this.yard(b), nest: null, yaw: b.yaw }; }
  food(b) { const s = b.spots.find((q) => q.kind === 'food') || b.spots.find((q) => q.kind === 'store') || b.spots.find((q) => q.kind === 'work' && q.job === 'cook'); if (!s) return null; const q = b.world(s); return { x: q.x, y: q.y, z: q.z }; }
  /** After building: new nests, a new trough, another way round. */
  again(b) { const G = this.C.g, R = this.C.R; for (const r of this.C.of(b.id)) { const was = this.of.get(r.uid)?.id, s = this.nest(b, r), c = R.standins?.get?.(r.uid), food = this.food(b); if (!s && !food) continue; if (s && was !== s.part) { const q = b.world(s); r.home = { x: q.x, y: q.y, z: q.z, r: Math.min(18, Math.max(7, b.stats.radius)) }; } if (c && !c.gone && G.creatures?.settle) { const q = s && b.world(s); G.creatures.settle(c, { home: r.home, radius: r.home.r, nest: q ? { x: q.x, y: q.y, z: q.z } : null, food, base: b.id }); } } }
  save() { return [...this.of].map(([u, n]) => [u, n.b, n.id]); } load(L) { for (const [u, b, id] of L || []) this.of.set(u, { b, id }); }
}
