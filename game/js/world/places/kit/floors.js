// What lies on the ground floor of a house, region by region, and the marks that a trade leaves on its walls.
//   DRESS[place].art = [kind, ...surfaces]    sun | check | border | star | grate | mats | rounds     (K.art in a village's inside.dress() overrides it, K.art = null: plain)
//   DRESS[place].mark or room: { mark }       soot (over the fire) | salt (white line by the sea) | damp (green at the foot) | paint (splashes)     none is the rule
import { TAU, PI, sin, cos, abs, min, max, floor, ceil, round, lerp, hypot } from './mesh.js';
import { S } from './layers.js';

const cutBy = (P, f) => { const o = []; P.forEach((p, i) => { const q = P[(i + 1) % P.length], a = f(p), b = f(q); if (a >= 0) o.push(p); if ((a >= 0) !== (b >= 0)) { const t = a / (a - b); o.push([lerp(p[0], q[0], t), lerp(p[1], q[1], t)]); } }); return o; };
const area = (P) => { let a = 0; P.forEach((p, i) => { const q = P[(i + 1) % P.length]; a += p[0] * q[1] - q[0] * p[1]; }); return a / 2; };
/** The outline moved inwards by g. */
function inset(P, g) { const n = P.length, q = area(P) > 0 ? 1 : -1, L = P.map((a, i) => { const b = P[(i + 1) % n], l = hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / l * q, nz = (b[0] - a[0]) / l * q; return { nx, nz, d: nx * a[0] + nz * a[1] + g }; }); return P.map((p, i) => { const a = L[(i + n - 1) % n], b = L[i], D = a.nx * b.nz - b.nx * a.nz; if (abs(D) < .08) return [p[0] + b.nx * g, p[1] + b.nz * g]; return [(a.d * b.nz - b.d * a.nz) / D, (a.nx * b.d - b.nx * a.d) / D]; }); }
/** A flat piece on the floor, lying inside the room. */
function lay(B, s, P, y, room) { if (room) { const q = area(room) > 0 ? 1 : -1, n = room.length; for (let i = 0; i < n && P.length > 2; i++) { const a = room[i], b = room[(i + 1) % n]; P = cutBy(P, (p) => q * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))); } } if (P.length < 3 || abs(area(P)) < .004) return; B.use(s); const b = B.k.n, up = area(P) > 0; for (const p of P) B.v(p[0], y, p[1], 0, 1, 0, p[0], p[1]); for (let i = 1; i + 1 < P.length; i++) up ? B.tri(b, b + i + 1, b + i) : B.tri(b, b + i, b + i + 1); }
const ring = (B, s, a, b, y) => { const n = a.length; for (let i = 0; i < n; i++) { const j = (i + 1) % n, L = hypot(a[j][0] - a[i][0], a[j][1] - a[i][1]), m = max(1, round(L / .9)); for (let k = 0; k < m; k++) { const f = (P, t) => [lerp(P[i][0], P[j][0], t), lerp(P[i][1], P[j][1], t)]; lay(B, s, [f(a, k / m), f(a, (k + 1) / m), f(b, (k + 1) / m), f(b, k / m)], y); } } };
const rect = (x, z, w, d, a = 0) => { const c = cos(a), s = sin(a); return [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]].map(([u, v]) => [x + u * c + v * s, z - u * s + v * c]); };
const disc = (x, z, r, n, t = 0) => Array.from({ length: n }, (_, i) => [x + sin(t + i * TAU / n) * r, z + cos(t + i * TAU / n) * r]);

const Y = .006;
export const ART = {
  /** Packed clay: a sun pressed into it, its rays reach for the walls. */
  sun(B, R, P, [a, b]) { const V = R.vol, r = min(V.hx, V.hz), I = inset(P, .22); ring(B, a, I, inset(P, .3), Y); for (let i = 0; i < 16; i++) { const t = i * TAU / 16 + .1, o = r * (i % 2 ? .93 : .8), w = i % 2 ? .1 : .16; lay(B, i % 2 ? b : a, [[V.cx + sin(t - w) * r * .52, V.cz + cos(t - w) * r * .52], [V.cx + sin(t) * o, V.cz + cos(t) * o], [V.cx + sin(t + w) * r * .52, V.cz + cos(t + w) * r * .52]], Y, I); } for (const e of [.48, .4]) ring(B, e > .45 ? a : b, disc(V.cx, V.cz, r * e, 24), disc(V.cx, V.cz, r * e - .07, 24), Y); },
  /** Glazed tiles, every second one in another colour, and a line along the wall. */
  check(B, R, P, [a, b], o) { const V = R.vol, s = o.size || .56, t = o.turn ? PI / 4 : 0, I = inset(P, .26), n = ceil((V.hx + V.hz) / s) + 1, c = cos(t), q = sin(t); for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) { if ((i + j) & 1) continue; const u = i * s, v = j * s, x = V.cx + u * c + v * q, z = V.cz - u * q + v * c; if (abs(x - V.cx) > V.hx + s || abs(z - V.cz) > V.hz + s) continue; lay(B, a, rect(x, z, s - .018, s - .018, t), Y, I); } ring(B, b, inset(P, .14), inset(P, .22), Y); },
  border(B, R, P, [a, b]) { ring(B, a, inset(P, .2), inset(P, .5), Y); if (b) { ring(B, b, inset(P, .54), inset(P, .58), Y); ring(B, b, inset(P, .12), inset(P, .16), Y); } },
  /** Marble with a star of gold. */
  star(B, R, P, [a, b]) { const V = R.vol, r = min(V.hx, V.hz) * .82, I = inset(P, .16); ring(B, a, I, inset(P, .21), Y); for (let k = 0; k < 8; k++) { const t = k * TAU / 8, o = k % 2 ? r * .62 : r; for (const q of [-1, 1]) lay(B, q > 0 ? a : b, [[V.cx, V.cz], [V.cx + sin(t) * o, V.cz + cos(t) * o], [V.cx + sin(t + q * .39) * r * .3, V.cz + cos(t + q * .39) * r * .3]], Y, I); } ring(B, a, disc(V.cx, V.cz, r * .74, 32), disc(V.cx, V.cz, r * .74 - .05, 32), Y - .002); },
  /** Brass plates with gratings between them: something turns down there. */
  grate(B, R, P, [a, b]) { const V = R.vol, I = inset(P, .1); ring(B, a, I, inset(P, .2), Y); for (const q of [-1, 1]) { const x = V.cx + q * V.hx * .52, w = .62; lay(B, b, rect(x, V.cz, w, V.hz * 2), Y - .002, I); const n = round(V.hz * 2 / .15); for (let i = 0; i <= n; i++) lay(B, a, rect(x, V.cz - V.hz + i * .15, w, .05), Y, I); for (const e of [-1, 1]) lay(B, a, rect(x + e * w / 2, V.cz, .06, V.hz * 2), Y + .001, I); } for (let z = V.cz - V.hz + 1.1; z < V.cz + V.hz; z += 1.4) lay(B, a, rect(V.cx, z, V.hx * 2, .035), Y - .002, I); },
  /** Mats of reed, laid like a basket, bound with cloth. */
  mats(B, R, P, [a, b]) { const V = R.vol, I = inset(P, .14), l = 1.72, w = l / 2, n = ceil(max(V.hx, V.hz) / l) + 1; for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) { const cx = V.cx + i * l, cz = V.cz + j * l, t = (i + j) & 1; if (abs(cx - V.cx) > V.hx + l || abs(cz - V.cz) > V.hz + l) continue; for (const q of [-1, 1]) { const x = cx + (t ? 0 : q * w / 2), z = cz + (t ? q * w / 2 : 0); lay(B, a[(i + j * 3 + (q > 0) + 99) % a.length], rect(x, z, (t ? l : w) - .03, (t ? w : l) - .03), Y, I); for (const e of [-1, 1]) lay(B, b, rect(x + (t ? 0 : e * (w / 2 - .055)), z + (t ? e * (w / 2 - .055) : 0), t ? l - .03 : .07, t ? .07 : l - .03), Y + .002, I); } } },
  /** Moss, and rounds of wood to step on. */
  rounds(B, R, P, [a, b]) { const V = R.vol, I = inset(P, .2), n = round(V.hx * V.hz * 1.5), D = []; for (let i = 0; i < n * 6 && D.length < n; i++) { const r = B.rr(.2, .44), x = V.cx + B.rr(-1, 1) * V.hx, z = V.cz + B.rr(-1, 1) * V.hz; if (D.some((d) => hypot(d[0] - x, d[1] - z) < d[2] + r + .05)) continue; D.push([x, z, r]); lay(B, b, disc(x, z, r, 11, r * 9), Y - .002, I); lay(B, a, disc(x, z, r - .035, 11, r * 9), Y, I); lay(B, b, disc(x, z, r * .34, 7), Y + .001, I); } },
};
/** Draws the pattern of the region. */
export function floorArt(B, K, R) { const A = K.art === undefined ? (K.floor === K.D.floor ? K.D.art : null) : K.art; if (!A) return; // a village with a floor of its own gets no pattern of ours
  const [kind, o, ...s] = Array.isArray(A[1]) || A[1]?.c ? [A[0], {}, ...A.slice(1)] : A; B.at(0, 0, 0, 0, () => ART[kind]?.(B, R, R.in, s, o || {})); }

/** Marks on the walls: called at the very end, when it is known where the fire stands. Changes only the colour of what is there. */
export function marks(B, K, R) {
  const m = R.o.mark ?? K.mark ?? K.D.mark; if (!m) return; const fire = B.spots.find((s) => s.kind === 'stove'), H = R.H;
  if (m === 'paint') { const E = [K.c1, K.c2, K.w1, K.w2]; for (const w of B.spots.filter((s) => s.kind === 'stand').slice(0, 2)) for (let i = 0; i < 9; i++) { const a = B.rr(0, TAU), r = B.rr(.15, .7); lay(B, E[i % 4], disc(w.x + sin(a) * r, w.z + cos(a) * r, B.rr(.02, .07), 6, a), .009, R.in); } return; }
  for (const b of B.buckets.values()) { if (b.kind !== 'solid') continue; for (let i = 0; i < b.n; i++) { const ny = b.N[i * 4 + 1] / 127, y = b.P[i * 3 + 1], x = b.P[i * 3], z = b.P[i * 3 + 2]; if (abs(ny) > .5 || b.T[i * 4 + 1]) continue; let k = 0, c = null; if (m === 'soot' && fire) { const d = hypot(x - fire.x, z - fire.z); if (y > 1.3 && d < 1.5) { k = (1 - d / 1.5) * min(1, (y - 1.3) / .8) * .34; c = [70, 58, 54]; } } else if (m === 'salt') { k = max(0, 1 - abs(y - .32) / .3) * .34; c = [250, 250, 246]; } else if (m === 'damp') { k = max(0, 1 - y / .75) * .3; c = [104, 124, 62]; } if (k > .01) for (let q = 0; q < 3; q++) b.C[i * 4 + q] = lerp(b.C[i * 4 + q], c[q], k); } }
  void H; void floor; void S;
}
