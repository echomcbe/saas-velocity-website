// Turns a list of placed parts into one drawing. Looks at the whole base at once: walls grow corner posts where they meet, floors open over stairs, roofs join up.
// Pure maths, runs in the worker. A part: {id, p: part name, s: style, c: colours, x, y, z, r: quarter-of-an-hour turns (24 = full circle), v: variant, g: ground below}. Everything in the space of the base.
import { Builder, PI } from '../world/places/kit/mesh.js';
import { rng } from '../util.js';
import { kOf } from './styles.js';
import * as Sh from './draw/shell.js';
import * as Rf from './draw/roof.js';
import { FREE } from './draw/things.js';

const M = 3, R24 = PI / 12, lv = (y) => Math.round(y * 4), hash = (x, y, z) => { let h = (Math.round(x * 8) * 73856093) ^ (Math.round(y * 8) * 19349663) ^ (Math.round(z * 8) * 83492791); h = Math.imul(h ^ (h >>> 15), 2246822519); return (h ^ (h >>> 13)) >>> 0; };
export const WALLS = new Set(['wall', 'window', 'windows', 'bay', 'door', 'gate', 'arch', 'half']), FULL = new Set(['wall', 'window', 'windows', 'bay', 'door', 'gate', 'arch']), DECKS = new Set(['foundation', 'floor']);
const DIR = [[0, 1], [1, 0], [0, -1], [-1, 0]], ek = (x, z, y) => `${Math.round(x * 2)},${Math.round(z * 2)},${lv(y)}`;
export const seedOf = (p) => hash(p.x, p.y, p.z);

/** Quick lookups over a set of parts; also used by the build mode to decide what may go where. */
export class Plan {
  constructor(parts) { this.parts = parts; this.deck = new Map(); this.edge = new Map(); this.roof = new Map(); this.stair = new Map(); this.byId = new Map(); for (const p of parts) { this.byId.set(p.id, p); if (DECKS.has(p.p)) this.deck.set(ek(p.x, p.z, p.y), p); else if (WALLS.has(p.p) || p.p === 'railing') this.edge.set(ek(p.x, p.z, p.y), p); else if (p.p === 'roof') this.roof.set(ek(p.x, p.z, p.y), p); else if (p.p === 'stairs' || p.p === 'spiral') this.stair.set(ek(p.x, p.z, p.y), p); else if (p.p === 'pillar') this.edge.set('n' + ek(p.x, p.z, p.y), p); } }
  deckAt(x, z, y) { return this.deck.get(ek(x, z, y)); } wallAt(x, z, y) { return this.edge.get(ek(x, z, y)); } roofAt(x, z, y) { return this.roof.get(ek(x, z, y)); } stairAt(x, z, y) { return this.stair.get(ek(x, z, y)); }
  fullAt(x, z, y) { const w = this.wallAt(x, z, y); return w && FULL.has(w.p) ? w : null; }
  /** Roof tiles joined into regions of one height, style and shape. */
  regions() { const out = [], seen = new Set(); for (const p of this.roof.values()) { if (seen.has(p)) continue; const list = [], q = [p]; seen.add(p); while (q.length) { const a = q.pop(); list.push(a); for (const [i, j] of DIR) { const b = this.roofAt(a.x + i * M, a.z + j * M, a.y); if (b && !seen.has(b) && b.s === p.s && b.v === p.v) { seen.add(b); q.push(b); } } } out.push(list); } return out; }
  field(list) { const p = list[0], y = p.y, K = kOf(p.s, p.c); const F = Rf.roofField(list.map((t) => [Math.round(t.x / M), Math.round(t.z / M)]), { shape: p.v || 'gable', st: p.s, axis: Math.round((p.r || 0) / 6) % 2, thatch: K.roof.layer === 'thatch', abut: (i, j, q) => !!this.fullAt(i * M + DIR[q][0] * 1.5, j * M + DIR[q][1] * 1.5, y) }); F.y = y; F.list = list; F.K = K; return F; }
  fields() { return (this._f ||= this.regions().map((l) => this.field(l))); }
  /** The roof over a place, highest first. */
  roofOver(x, z) { let best = null; for (const F of this.fields()) if (F.shape !== 'terrace' && F.has(Math.round(x / M), Math.round(z / M)) && (!best || F.y > best.y)) best = F; return best; }
}
const isGround = (P, p) => { const n = p.r % 12 === 0 ? [[p.x, p.z + 1.5], [p.x, p.z - 1.5]] : [[p.x + 1.5, p.z], [p.x - 1.5, p.z]]; return n.some(([x, z]) => P.deckAt(x, z, p.y)?.p === 'foundation'); };

/** Builder that remembers which part everything belongs to. */
const own = (Base) => class extends Base { spot(kind, x, y, z, o = {}) { const { yaw = 0, ...r } = o, q = this.world(x, y, z); this.spots.push({ kind, ...r, x: q[0], y: q[1], z: q[2], yaw: this.yaw() + yaw }); } };
export const Draw = own(Builder);
const RUN = new Set(['fence', 'fencegate', 'lowwall', 'palisade', 'palisadegate', 'thorns', 'hedge', 'lights']);
export { RUN };
/** Pieces that lie on the ground and follow it: half of their width. */
export const SPREAD = { path: 1.5, flowerbed: 1.2, field: 1.5 };
const tag = (B, p, fn) => { const a = B.colliders.length, b = B.spots.length, c = B.lamps.length; fn(); for (let i = a; i < B.colliders.length; i++) B.colliders[i][7] = p.id; for (let i = b; i < B.spots.length; i++) { B.spots[i].part = p.id; B.spots[i].p = p.p; } void c; };
/** A broken part: a low heap of what it was made of. */
function rubble(B, K, st, p) { const n = DECKS.has(p.p) ? 0 : 7, r = B.r; for (let i = 0; i < n; i++) { const x = (r() - .5) * 2.3, z = (r() - .5) * 1.1, l = .5 + r() * .9; if (st === 'stone' && i % 2) B.box(K.wall, x, 0, z, .3 + r() * .3, .2 + r() * .2, .3 + r() * .2, { yaw: r() * 6, bev: .05 }); else B.beam(i % 3 ? K.wood : K.beam, [x - l / 2, .06 + r() * .1, z], [x + l / 2, .1 + r() * .45, z + (r() - .5) * .8], .09, .13); } }
export function drawPart(B, P, p) { tag(B, p, () => { if (p.h !== undefined && p.h <= 0 && !DECKS.has(p.p)) { B.r = rng(seedOf(p)); B.o.seed = seedOf(p); B.at(p.x, p.y, p.z, p.r * R24, () => rubble(B, kOf(p.s, p.c), p.s, p)); return; } if (p.q) { const q = p.q, w = SPREAD[p.p] || 1.5; B.o.seed = seedOf(p); B.at(p.x, p.y, p.z, p.r * R24, () => B.warp((x, y, z) => { const u = Math.min(1, Math.max(0, x / w / 2 + .5)), v = Math.min(1, Math.max(0, z / w / 2 + .5)); return [x, y + (q[0] * (1 - u) + q[1] * u) * (1 - v) + (q[2] * (1 - u) + q[3] * u) * v, z]; }, () => part(B, P, { ...p, _in: 1 }))); return; } if (RUN.has(p.p) && p.k) { B.o.seed = seedOf(p); const k = p.k; B.at(p.x, p.y, p.z, p.r * R24, () => B.warp((x, y, z) => [x, y + x * k, z], () => part(B, P, { ...p, _in: 1 }))); return; } part(B, P, p); }); }
const wellOf = (P, p) => { const s = P.stairAt(p.x, p.z, p.y - M); return s ? { round: s.p === 'spiral', q: Math.round(s.r / 6) % 4, side: DIR.map(([i, j]) => !!P.deckAt(p.x + i * M, p.z + j * M, p.y) && !P.wallAt(p.x + i * 1.5, p.z + j * 1.5, p.y)) } : null; };
/** Draws one part (roof tiles are drawn as regions elsewhere). */
function part(B, P, p) {
  const K = kOf(p.s, p.c), st = p.s, a = p.r * R24, seed = seedOf(p); B.r = rng(seed); B.o.seed = seed; const at = p._in ? (fn) => fn() : (fn) => B.at(p.x, p.y, p.z, a, fn);
  if (p.p === 'foundation' || p.p === 'floor') { const edge = DIR.map(([i, j], q) => { const n = P.deckAt(p.x + i * M, p.z + j * M, p.y); if (n) return null; if (p.p === 'floor') return 0; let low = p.g ? p.g[q] : .3; for (let k = 1; k <= 24; k++) { const o = P.deck.get(ek(p.x + i * M, p.z + j * M, p.y - k / 4)); if (o && o.p === 'foundation') { low = Math.min(low, k / 4); break; } } for (let k = 1; k <= 24; k++) if (P.deck.get(ek(p.x + i * M, p.z + j * M, p.y + k / 4))?.p === 'foundation') return null; return low; }); B.at(p.x, p.y, p.z, 0, () => (p.p === 'foundation' ? Sh.foundation(B, K, st, { edge }) : Sh.floorPlate(B, K, st, { edge, well: wellOf(P, p) }))); return; }
  if (WALLS.has(p.p)) { const n = [Math.sin(a), Math.cos(a)], out = P.deckAt(p.x + n[0] * 1.5, p.z + n[1] * 1.5, p.y), c = { ground: isGround(P, p), seed: seed % 997, out: !!out, drop: p.g && !out ? Math.max(0, p.g[0]) : 0, top: P.wallAt(p.x, p.z, p.y + 3) ? 'wall' : P.roofAt(p.x + n[0] * 1.5, p.z + n[1] * 1.5, p.y + 3) || P.roofAt(p.x - n[0] * 1.5, p.z - n[1] * 1.5, p.y + 3) ? 'roof' : 'open' }; at(() => { Sh.wall(B, K, st, p.p, c); if (p.p === 'door' || p.p === 'gate') { const op = Sh.openingOf(st, p.p)[0][1], w = op.x1 - op.x0, z = st === 'stone' ? .04 : 0; if (p.p === 'door') B.mover(op.x0 + .01, .02, z, { type: 'door', part: p.id, side: 1, w: w - .02 }, () => Sh.doorLeaf(B, K, st, w - .02, op.y1 - .03, op.ar || 0, 1)); else for (const q of [1, -1]) B.mover(q > 0 ? op.x0 + .01 : op.x1 - .01, .02, z, { type: 'door', part: p.id, side: q, w: w / 2 - .02 }, () => Sh.doorLeaf(B, K, st, w / 2 - .02, op.y1 - .03, op.ar || 0, q, true)); } }); return; }
  if (p.p === 'railing') return at(() => Sh.railing(B, K, st)); if (p.p === 'balcony') return at(() => Sh.balcony(B, K, st)); if (p.p === 'stairs') return at(() => Sh.stairs(B, K, st, {})); if (p.p === 'spiral') return at(() => Sh.spiral(B, K, st)); if (p.p === 'steps') return at(() => Sh.steps(B, K, st, p.v || 1));
  if (p.p === 'pillar') { const span = DIR.map(([i, j]) => P.edge.has('n' + ek(p.x + i * M, p.z + j * M, p.y))); return B.at(p.x, p.y, p.z, 0, () => Sh.pillar(B, K, st, { span, ground: true, seed: seed % 97, drop: p.g ? p.g[0] : .3 })); }
  if (p.p === 'chimney') { const F = P.roofOver(p.x, p.z); let top = 1; if (F) { for (const [i, j] of F.cells) for (const [u, v] of [[0, 0], [1.5, 0], [0, 1.5]]) if (F.cover(i * M + u, j * M + v)) top = Math.max(top, F.h(i * M + u, j * M + v)); } const h = Math.min(top, (F ? F.h(p.x, p.z) : 0) + 2.2); return B.at(0, F ? F.y : p.y, 0, 0, () => Rf.chimney(B, K, st, F, p.x, p.z, h)); }
  if (p.p === 'dormer') { const F = P.roofOver(p.x, p.z); if (F) B.at(0, F.y, 0, 0, () => Rf.dormer(B, F.K, F.st, F, p.x, p.z, Math.round(p.r / 6) % 4)); return; }
  const f = FREE[p.p]; if (f) at(() => f(B, K, st, { v: p.v, seed: seed % 997, g: p.g, P, p, d: p.d }));
}
export function drawNodes(B, P) { // corner posts
  const N = new Map(); for (const p of P.edge.values()) { if (!FULL.has(p.p)) continue; const flat = p.r % 12 === 0; for (const e of [-1, 1]) { const x = p.x + (flat ? e * 1.5 : 0), z = p.z + (flat ? 0 : e * 1.5), k = ek(x, z, p.y); let n = N.get(k); if (!n) N.set(k, n = { x, z, y: p.y, dirs: [], p, ground: false }); n.dirs.push(flat ? (e < 0 ? 1 : 3) : (e < 0 ? 0 : 2)); n.ground ||= isGround(P, p); if (p.g) n.drop = Math.max(n.drop || 0, p.g[0] || 0); } }
  for (const n of N.values()) { const { p } = n, K = kOf(p.s, p.c), seed = hash(n.x, n.y, n.z); B.r = rng(seed); const roofed = [[1.5, 1.5], [1.5, -1.5], [-1.5, 1.5], [-1.5, -1.5]].some(([a, b]) => P.roofAt(n.x + a, n.z + b, n.y + 3)); B.at(n.x, n.y, n.z, 0, () => Sh.node(B, K, p.s, n.dirs, { ground: n.ground, seed: seed % 97, wallAbove: N.has(ek(n.x, n.z, n.y + 3)), top: roofed ? 'roof' : 'open', drop: n.drop })); }
}
export function drawRoof(B, P, F, axis) { const p = F.list[0], seed = hash(p.x, p.y, p.z); B.r = rng(seed); B.at(0, F.y, 0, 0, () => Rf.roof(B, F.K, F, { seed: seed % 97, axis: axis ?? Math.round((p.r || 0) / 6), thatch: F.K.roof.layer === 'thatch', wallBelow: (i, j, q) => !!P.fullAt(i * M + DIR[q][0] * 1.5, j * M + DIR[q][1] * 1.5, F.y - 3) })); }

export function compose(parts, o = {}) { const B = o.builder || new Draw(1, {}), P = new Plan(parts); for (const p of parts) if (p.p !== 'roof') drawPart(B, P, p); drawNodes(B, P); for (const F of P.fields()) drawRoof(B, P, F); return B; }

/** Same drawing without any picture: only walls, floors and spots come out. A house takes about a millisecond. */
class Mute extends Builder {
  constructor() { super(1, {}); this.k = { n: 0, P: new Float32Array(3), N: new Int8Array(4), C: new Uint8Array(4), U: new Float32Array(2), T: new Uint8Array(4), tri() {}, grow() {} }; }
  use() { return this.k; } v() { return 0; } tri() {} quad() {} _quad() {} panel() {} box() {} beam() {} surf() {} lathe() {} cyl() {} ball() {} tube() {} prism() {} poly() {} slab() {} card() {} detail() {} lamp() {}
  mover(x, y, z, m) { this.movers.push({ ...m, pos: this.world(x, y, z), yaw: this.yaw() }); }
}
export const Ghostly = own(Mute);
export const solids = (parts) => { const B = compose(parts, { builder: new Ghostly() }); return { colliders: B.colliders, floors: B.floors, spots: B.spots, movers: B.movers }; };


const OPENS = { window: 1, windows: 1.5, bay: 1.7, door: .7, gate: 1.1, arch: 1.6 };
/** Rooms: tiles joined at one level until a full wall stops them. open = you can feel the wind in there. lights = windows of the room {x, y, z, nx, nz, s}. */
export function rooms(P) {
  const of = new Map(), list = []; for (const d of P.deck.values()) { if (of.has(d)) continue; const R = { cells: [], open: false, doors: 0, lights: [], y: d.y, tall: false, parts: [] }, q = [d]; of.set(d, R); list.push(R);
    while (q.length) { const a = q.pop(); R.cells.push(a); const up = P.deckAt(a.x, a.z, a.y + 3), rf = P.roofAt(a.x, a.z, a.y + 3); if (!up && !rf) R.open = true; if (rf) R.tall = true;
      for (const [i, j] of DIR) { const w = P.fullAt(a.x + i * 1.5, a.z + j * 1.5, a.y), alive = w && !(w.h <= 0), b = P.deckAt(a.x + i * M, a.z + j * M, a.y); if (alive) { if (OPENS[w.p] || w.s === 'canvas') R.lights.push({ x: a.x + i * 1.5, y: a.y + 1.5, z: a.z + j * 1.5, nx: i, nz: j, s: (OPENS[w.p] || .35) * (b && !(P.fullAt(a.x + i * 1.5, a.z + j * 1.5, a.y)?.p === 'window') ? .25 : 1) }); if (w.p === 'door' || w.p === 'gate' || w.p === 'arch') R.doors++; } else if (b) { if (!of.has(b)) { of.set(b, R); q.push(b); } } else R.open = true; } } }
  for (const R of list) R.at = new Set(R.cells.map((c) => `${Math.round(c.x / M)},${Math.round(c.z / M)}`)); list.find = (x, y, z) => { const k = `${Math.round(x / M)},${Math.round(z / M)}`; for (const R of list) if (y > R.y - .3 && y < R.y + (R.tall ? 7 : 3) && R.at.has(k)) return R; return null; }; return list;
}
