// The shape of a body in a fight: true lengths, no upper limits. A small kitten and a whale of 26 metres use the same few questions. Mixed into class Combat.
//   hull     circles on the ground along the back, tail to head: {f: metres ahead of the middle, s: metres to the side (left out = 0), r: half width}. creature.hull from js/creatures/body.js; people, walls and test bodies get one made here
//   edge     from a place to the skin of a body, below zero = inside it       room   from skin to skin       ext   from the middle to the skin in one direction       front   from the middle to the tip of the nose
//   step     room for walking: the big ones on high legs only stand in your way with their feet, so you can run between them       under   how much space there is below the belly, 0 = none
//   reach    how much further the blow of a big body goes (1 up to 3 m, 2.1 at 26 m)       tempo   how fast it moves its weight (1.1 for the smallest, 1 up to 4 m, 0.74 at 26 m). What a slow body loses in blows it gains in weight (heavy)
import * as THREE from 'three';
import { clamp } from '../util.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), HIGH = new Set(['quad', 'hoof', 'cat', 'brute', 'knuckle', 'wader', 'winged', 'raptor', 'biped', 'hopper', 'bird', 'crab']), FOOT = ['fcL', 'fcR', 'bcL', 'bcR'], TWO = new Set(['biped', 'winged', 'raptor', 'bird', 'wader']);
export const GIANT = 7; // from this length on a creature fights like a giant
const two = (c) => c.nature?.P?.legs === 2 || c.nature?.plan === 'biped';

const BULK = [[0.6, 1], [1.5, 1], [2.2, 1.04], [4.5, 1.18], [6, 1.03], [8, 0.88], [27, 0.88]].map(([s, k]) => [Math.log(s), k]);
export const Bodies = {
  hullOf(c) {
    if (c.footprint) return c.footprint; /* a being whose body is not one line: legs that stand apart, a ring that lies on the ground */ const h = c.hull; if (h && h.length) return h; let q = c._hull; const s = c.size > 0 && c.nature ? c.size : 0, k = s || c.radius || 0.5; if (q && q.k === k) return q; q = c._hull = []; q.k = k; if (!s) { q.push({ f: 0, r: k }); return q; }
    const long = c.long || (two(c) ? 0.6 : 1), w = s * (c.wide || Math.max(0.34, long * 0.48)) / 2, L = s * long, n = clamp(Math.ceil(L / (1.8 * w)), 1, 7); for (let i = 0; i < n; i++) q.push({ f: n > 1 ? (-0.5 + i / (n - 1)) * (L - 2 * w) : 0, r: i === 0 && n > 2 ? w * 0.6 : w }); return q;
  },
  /** Half the width at the widest place. */
  girth(c) { const h = this.hullOf(c); let r = 0; for (let i = 0; i < h.length; i++) if (h[i].r > r) r = h[i].r; return r; },
  front(c) { const h = this.hullOf(c), q = h[h.length - 1]; return q.f + q.r; },
  edge(c, x, z) { const h = this.hullOf(c), px = x - c.pos.x, pz = z - c.pos.z; if (h.length === 1) return hyp(px, pz) - h[0].r; const s = Math.sin(c.yaw || 0), k = Math.cos(c.yaw || 0); let b = 1e9; for (let i = 0; i < h.length; i++) { const f = h[i].f, q = h[i].s || 0, d = hyp(px - s * f - k * q, pz - k * f + s * q) - h[i].r; if (d < b) b = d; } return b; },
  /** The free space between two bodies. Below zero they stand inside each other. */
  room(a, b) { const h = this.hullOf(a); if (h.length === 1) return this.edge(b, a.pos.x, a.pos.z) - h[0].r; const s = Math.sin(a.yaw || 0), k = Math.cos(a.yaw || 0); let m = 1e9; for (let i = 0; i < h.length; i++) { const q = h[i].s || 0, d = this.edge(b, a.pos.x + s * h[i].f + k * q, a.pos.z + k * h[i].f - s * q) - h[i].r; if (d < m) m = d; } return m; },
  /** From the middle of a body to its skin in a direction: long to the front, narrow to the side. */
  ext(c, x, z) { const h = this.hullOf(c); if (h.length === 1) return h[0].r; const l = hyp(x, z) || 1, yaw = c.yaw || 0, co = (Math.sin(yaw) * x + Math.cos(yaw) * z) / l, si = (Math.cos(yaw) * x - Math.sin(yaw) * z) / l; let e = 0; for (let i = 0; i < h.length; i++) { const f = h[i].f, w = h[i].s || 0, on = f * co + w * si, q = h[i].r * h[i].r - (f * f + w * w - on * on); if (q > 0) { const t = on + Math.sqrt(q); if (t > e) e = t; } } return e; },
  /** The space two fighters leave between them while nobody strikes. */
  rest(a, b) { return 0.4 + 0.22 * (this.girth(a) + this.girth(b)); },
  /** The place on the skin of `to` that is nearest to `from`, at a height `from` can reach: where a blow lands on somebody much bigger. */
  contact(from, to, out) {
    const h = this.hullOf(to), s = Math.sin(to.yaw || 0), k = Math.cos(to.yaw || 0); let b = 1e9, x = to.pos.x, z = to.pos.z, r = 0.5; for (let i = 0; i < h.length; i++) { const w = h[i].s || 0, cx = to.pos.x + s * h[i].f + k * w, cz = to.pos.z + k * h[i].f - s * w, d = hyp(from.pos.x - cx, from.pos.z - cz) - h[i].r; if (d < b) { b = d; x = cx; z = cz; r = h[i].r; } }
    const dx = from.pos.x - x, dz = from.pos.z - z, d = hyp(dx, dz) || 1, q = Math.min(r * 0.85, d) / d, H = this.tall(to), y0 = this.foot(to); return out.set(x + dx * q, clamp(this.foot(from) + this.tall(from) * 0.6, to.low ? to.pos.y - to.low * 0.8 : y0 + H * 0.08, y0 + H * 0.85), z + dz * q);
  },

  reachOf(c) { const s = c.size || 0; return s > 3 ? Math.pow(s / 3, 0.35) : 1; },
  tempoOf(c) { const s = c.size || 2; return s > 4 ? Math.max(0.7, 1 - 0.26 * Math.log(s / 4) / 1.872) : s < 1.6 ? 1 + 0.1 * clamp((1.6 - s) / 0.8) : 1; },

  /** The floor under a body and how far it rises above it. Whales and other sea animals carry their place in the middle of the trunk and float over dry land; everybody else stands on their place. */
  foot(c) { return c.low ? c.pos.y - (c.medium === 'water' ? c.low : Math.max(c.low, c.float || 0)) : c.pos.y; },
  tall(c) { return c.low ? c.pos.y - this.foot(c) + (c.size || 1) * (c.highK ?? (c.tall || 0.4) * 0.5) : c.height || 1.6; },
  /** Measured, not guessed: bosses of 3 to 6 m are the easiest to hit and have no heavy ground blows yet, the giants above them have many. Their blows are evened out here, so that a boss is as hard as its tier says and not as its size. */
  bulk(d) { const s = Math.log(clamp(d?.size || 2, 0.7, 26)); for (let i = 1; i < BULK.length; i++) if (s <= BULK[i][0]) { const a = BULK[i - 1], b = BULK[i]; return a[1] + (b[1] - a[1]) * (s - a[0]) / (b[0] - a[0]); } return BULK[BULK.length - 1][1]; },

  // ---- between the legs
  under(c) { return !c.footprint && (c.size || 0) >= 5 && HIGH.has(c.nature?.plan) ? (c.height || 1.6) * 0.36 : 0; },
  /** Four (or two) places where a giant stands, {x, z, r}. From the bones of its feet; without a skeleton from its proportions. The same array every time. */
  feetOf(c) {
    const F = (c._feet ||= [0, 1, 2, 3].map(() => ({ x: 0, z: 0, y: 0, r: 0.5 }))); if (F.t === this.time) return F; F.t = this.time; const g = this.girth(c), L = this.front(c), pair = TWO.has(c.nature?.plan), s = Math.sin(c.yaw || 0), k = Math.cos(c.yaw || 0), v = c.view, bones = v?.bone && (c.tier || 0) < 2; F.n = pair ? 2 : 4;
    for (let i = 0; i < F.n; i++) { const q = F[i], b = bones ? v.bone(FOOT[pair ? i + 2 : i]) : null; q.r = g * (pair ? 0.42 : 0.34); if (b) { b.getWorldPosition(V); if (hyp(V.x - c.pos.x, V.z - c.pos.z) < L * 1.6) { q.x = V.x; q.z = V.z; q.y = V.y - c.pos.y; continue; } } const f = pair ? 0 : (i < 2 ? 0.5 : -0.5) * L, w = (i % 2 ? -1 : 1) * g * 0.62; q.y = 0; q.x = c.pos.x + s * f + k * w; q.z = c.pos.z + k * f - s * w; } return F;
  },
  /** Does the small one fit below the big one? */
  fitsUnder(a, b) { const u = this.under(b); return u > 0 && (a.height || 1.6) * 0.85 < u && !(b.fight?.stagT > 0);  },
  /** Room for walking. */
  step(a, b) { if (this.fitsUnder(b, a)) return this.step(b, a); if (!this.fitsUnder(a, b)) return this.room(a, b); const F = this.feetOf(b), r = this.girth(a); let m = 1e9; for (let i = 0; i < F.n; i++) { const d = hyp(a.pos.x - F[i].x, a.pos.z - F[i].z) - F[i].r - r; if (d < m) { m = d; F.near = i; } } return m; },
  /** The way out of another body, written into out.x / out.z (length 1): away from the nearest circle of its hull, or from the nearest foot. */
  wayOut(a, b, out) {
    let x, z; if (this.fitsUnder(a, b)) { this.step(a, b); const q = this.feetOf(b)[b._feet.near || 0]; x = a.pos.x - q.x; z = a.pos.z - q.z; } else { const h = this.hullOf(b), s = Math.sin(b.yaw || 0), k = Math.cos(b.yaw || 0); let m = 1e9; for (let i = 0; i < h.length; i++) { const w = h[i].s || 0, dx = a.pos.x - b.pos.x - s * h[i].f - k * w, dz = a.pos.z - b.pos.z - k * h[i].f + s * w, d = hyp(dx, dz) - h[i].r; if (d < m) { m = d; x = dx; z = dz; } } }
    const l = hyp(x, z); if (l < 0.02) { out.set(Math.cos(b.yaw || 0), 0, -Math.sin(b.yaw || 0)); return out; } return out.set(x / l, 0, z / l);
  },
};
