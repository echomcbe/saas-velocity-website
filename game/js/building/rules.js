// What a part costs, where it may stand and what falls down when something is taken away. No pictures here.
import { Plan, WALLS, FULL, DECKS, RUN, SPREAD } from './compose.js';
import { clamp } from '../util.js';

export const M = 3, H = 3, DIR = [[0, 1], [1, 0], [0, -1], [-1, 0]], near = (a, b) => Math.abs(a - b) < .1;
const { round, hypot, abs, cos, sin, PI, max, min, floor, ceil } = Math;
/** The build book: all parts, looked up by name. */
export class Book {
  constructor(d) { this.d = d || {}; this.list = d.parts || []; this.by = {}; for (const p of this.list) this.by[p.id] = p; this.cats = d.cats || []; this.crops = d.crops || {}; this.names = d.materials || {}; }
  get(id) { return this.by[id]; } cost(id) { return this.by[id]?.cost || {}; }
  sum(parts, k = 1) { const o = {}; for (const p of parts) for (const [i, n] of Object.entries(this.cost(p.p))) o[i] = (o[i] || 0) + n * k; return o; }
}
/** Bag and storages together. Works without a story, too. */
export class Stock {
  constructor(g) { this.g = g; this.own = {}; this.bases = () => []; }
  get bag() { const b = this.g.story?.bag, s = this.g.story; if (b && typeof b.count === 'function') return b; if (typeof s?.count === 'function' && typeof s.give === 'function') return s; const v = this.g.survival?.bag; return v && typeof v.count === 'function' && typeof v.give === 'function' ? v : null; }
  inBag(id) { const b = this.bag, n = b ? b.count(id) : this.own[id]; return (typeof n === 'object' ? n?.n : n) || 0; }
  count(id) { let n = this.inBag(id); for (const b of this.bases()) n += b.stock[id] || 0; return n; }
  give(id, n) { const b = this.bag; if (b) b.give(id, n, { quiet: true }); else this.own[id] = (this.own[id] || 0) + n; }
  fromBag(id, n) { const b = this.bag, k = min(n, this.inBag(id)); if (k <= 0) return 0; if (b) b.take(id, k); else this.own[id] -= k; return k; }
  can(cost) { for (const k in cost) if (this.count(k) < cost[k]) return false; return true; }
  missing(cost) { const L = []; for (const k in cost) { const n = cost[k] - this.count(k); if (n > 0) L.push([k, n]); } return L; }
  pay(cost) { if (!this.can(cost)) return false; for (const k in cost) { let n = cost[k]; n -= this.fromBag(k, n); for (const b of this.bases()) if (n > 0 && b.stock[k]) { const q = min(n, b.stock[k]); b.stock[k] -= q; if (b.stock[k] <= 0) delete b.stock[k]; n -= q; } } return true; }
  back(cost) { for (const k in cost) this.give(k, cost[k]); }
}

const key = (x, z, y) => `${round(x * 2)},${round(z * 2)},${round(y * 4)}`;
/** Ids of all parts that have lost what held them. */
export function falling(parts) {
  const P = new Plan(parts), gone = new Set(); let more = true, live = parts;
  while (more) { more = false; const Q = more || gone.size ? new Plan(live) : P, byId = Q.byId, bad = (p) => { gone.add(p.id); more = true; };
    const held = (x, z, y) => { for (const [i, j] of DIR) if (Q.fullAt(x + i * 1.5, z + j * 1.5, y - H)) return true; for (const [i, j] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) if (Q.edge.has('n' + key(x + i * 1.5, z + j * 1.5, y - H))) return true; return false; };
    const reach = (map, at, far) => { const d = new Map(), q = []; for (const p of map.values()) if (held(p.x, p.z, p.y) || (at && Q.deckAt(p.x, p.z, p.y)?.p === 'foundation')) { d.set(p, 0); q.push(p); } while (q.length) { const a = q.shift(), k = d.get(a); if (k >= far) continue; for (const [i, j] of DIR) { const b = map.get(key(a.x + i * M, a.z + j * M, a.y)); if (b && !d.has(b)) { d.set(b, k + 1); q.push(b); } } } return d; };
    const floors = new Map([...Q.deck].filter(([, p]) => p.p === 'floor')), F = reach(floors, false, 2), R = reach(Q.roof, false, 3); // a floor may also hang on the foundation next to it at the same level
    for (const p of floors.values()) if (!F.has(p) && DIR.some(([i, j]) => Q.deckAt(p.x + i * M, p.z + j * M, p.y)?.p === 'foundation')) F.set(p, 0);
    for (const p of live) {
      if (p.p === 'floor') { if (!F.has(p)) bad(p); } else if (p.p === 'roof') { if (!R.has(p)) bad(p); } else if (WALLS.has(p.p) || p.p === 'railing') { const n = p.r % 12 === 0 ? [[0, 1.5], [0, -1.5]] : [[1.5, 0], [-1.5, 0]]; if (!n.some(([i, j]) => Q.deckAt(p.x + i, p.z + j, p.y)) && !Q.fullAt(p.x, p.z, p.y - H)) bad(p); } else if (p.p === 'pillar') { if (p.on && !byId.has(p.on)) bad(p); } else if (p.p === 'stairs' || p.p === 'spiral') { if (!Q.deckAt(p.x, p.z, p.y)) bad(p); } else if (p.p === 'chimney' || p.p === 'dormer') { if (!Q.roofOver(p.x, p.z)) bad(p); } else if (p.on && !byId.has(p.on)) bad(p);
    }
    if (more) live = live.filter((p) => !gone.has(p.id)); }
  return gone;
}

// ---- boxes on the floor ----------------------------------------------------------------------
const corners = (p, w, d) => { const a = p.r * PI / 12, c = cos(a), s = sin(a); return [[-w, -d], [w, -d], [w, d], [-w, d]].map(([x, z]) => [p.x + x * c + z * s, p.z - x * s + z * c]); };
const apart = (A, B) => { for (const P of [A, B]) for (let i = 0; i < 2; i++) { const e = [P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]], n = [-e[1], e[0]]; let a0 = 1e9, a1 = -1e9, b0 = 1e9, b1 = -1e9; for (const q of A) { const k = q[0] * n[0] + q[1] * n[1]; a0 = min(a0, k); a1 = max(a1, k); } for (const q of B) { const k = q[0] * n[0] + q[1] * n[1]; b0 = min(b0, k); b1 = max(b1, k); } if (a1 <= b0 || b1 <= a0) return true; } return false; };
export function box(p, d, shrink = .06) { const [w, z, h] = d.size; return { c: corners(p, max(.05, w / 2 - shrink), max(.05, z / 2 - shrink)), y0: p.y + .02, y1: p.y + max(.1, h - .1) }; }
export const crosses = (A, B) => A.y0 < B.y1 && B.y0 < A.y1 && !apart(A.c, B.c);
/** Checks a free piece against everything around it: {ok, why}. */
export function clash(p, d, parts, book) {
  if (d.flat) return null; const A = box(p, d); for (const q of parts) { if (q.id === p.id || q.id === p.on) continue; const e = book.get(q.p); if (!e || e.flat || q.p === 'roof' || q.p === 'path') continue; if (hypot(q.x - p.x, q.z - p.z) > (d.size[0] + d.size[1] + e.size[0] + e.size[1]) / 2 + .5) continue; if (DECKS.has(q.p)) { if (q.p === 'foundation' && p.y < q.y - .1 && p.y + d.size[2] > q.y - 1 && !apart(A.c, corners({ ...q, r: 0 }, 1.5, 1.5))) return 'The foundation is in the way'; if (q.p === 'floor' && p.y < q.y - .25 && p.y + min(d.size[2], 3) - .15 > q.y - .2 && !apart(A.c, corners({ ...q, r: 0 }, 1.45, 1.45))) return 'It is too tall for this room'; continue; }
    if (q.p === 'stairs' || q.p === 'spiral') { if (p.y < q.y + 2.4 && p.y > q.y - .3 && !apart(A.c, corners(q, q.p === 'stairs' ? .75 : 1.2, q.p === 'stairs' ? 1.2 : 1.2))) return 'The stairs need this space'; continue; } if (e.snap === 'wall' || e.snap === 'roofspot' || e.snap === 'ceil' || q.p === 'balcony') continue;
    const thick = WALLS.has(q.p) || q.p === 'railing' ? { c: corners(q, 1.42, .1), y0: q.y + .02, y1: q.y + (FULL.has(q.p) ? H : 1) } : box(q, e); if (crosses(A, thick)) return WALLS.has(q.p) ? 'A wall is in the way' : e.name + ' is in the way'; } return null;
}
export { WALLS, FULL, DECKS, RUN, SPREAD, key, clamp, floor, ceil, abs };
