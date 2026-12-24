// Every house has an inside. This file finds the houses, opens their walls and describes the room; the room itself is built when you come near (buildRoom), and js/world/places/indoor.js shows it.
//
// ---- For everybody who builds a village (towns/*.js) -------------------------------------------------------------------
// You need to do NOTHING for a house to be open. Every ring of walls with a door in it becomes a house you can walk into:
//     P.house(B, K, {...})        a box house with a 'd' in its front
//     P.tower(B, K, {...})        a round or many-sided tower with a 'd' in its ground floor
//     H.wrapWalls(B, K, sh, ...)  any curved house with a 'd'
//     P.facade(...) x 4           four walls you put together yourself, when their ends touch
//     P.hollow(B, K, r, h, {...}) a body you draw yourself (candle, shell, boot): gives it a porch with a door and a house behind
//     P.behind(B, K, () => P.doorBay(...), { poly })   the same for a door you put into a wall of your own
// The walls become solid with a gap at the door, B.block / H.solidOf inside the ring is cut away by itself (what stands higher than the room stays, so roofs still hold),
// there is a floor, the door leaf swings, and the inside is furnished with your K, your village and an owner that nobody else in the village has.
// To say more, give the wall maker one more option:    room: { owner, trade, name, seed, w, d, h, ceil, traits }
//     owner or trade   a key of OWNERS or SAME in kit/owners.js ('baker', 'netmender', 'widow', 'glassblower', ...). Say nothing and the village casts somebody.      name: who lives there, for the neighbour's words
//             Two houses with the same trade in one village: the first gets the room of that trade, the others get a person with other habits and the trade's things on the bench.
//     traits  small second habits, keys of TRAITS: 'cats', 'birthday', 'muddy', 'plants', 'baby', 'hatch', ...
//     lamps   'own' = the village hangs the lamps of its big hall itself (after()), the plan leaves its wheels of candles out
//     plan    how the room is laid out, a key of PLANS in kit/plans.js: 'split' | 'pit' | 'round' | 'cabin' | 'niches' | 'twin' | 'gallery' | 'longhall' | 'feast' | 'classic'. Say nothing and neighbours get different ones.
//     inside  a file of the village that gives this room its own surfaces, its own people or its own walls (see buildRoom below)
//     w, d, h how big the inside is at least, in metres (a small house is bigger inside than outside; nobody can see it)      ceil: 'beams' | 'open' | 'dome' | 'flat'
//     room: false    this door stays shut (sheds, doors that belong to a story)
// Good to know: a door is at least 1.3 m wide and 2.25 m high where the wall leaves room for it, so make walls 2.6 m or higher. Doors of 1.9 m and more get two leaves.
//     door: { leaf(B, K, w, h, ar) {...} } draws your own door leaf (hinge at x 0, out to x w).      Keep 2.5 m in front of a door free.
//     A house whose walls start below the ground (B.at(0, -.35, ...)) is fine: the floor is laid at .1.      A house on a deck: the floor lies on the walls' foot.
//     K.floor, K.lining, K.wainscot, K.ceiling, K.rug, K.quilt may name the inside surfaces of your village; without them kit/dress.js decides.
// ------------------------------------------------------------------------------------------------------------------------
import { Builder, TAU, PI, sin, cos, abs, min, max, hypot, atan2, sqrt, floor, round, lerp, clamp } from './mesh.js';
import { finishRoom } from './pack.js';
import { dress } from './dress.js';
import { furnish } from './furnish.js';
import { OWNERS, cast } from './owners.js';
import { PLANS, planOf } from './plans.js';
import { floorArt, marks } from './floors.js';

const T = .34; // from the outside of a wall to its inside
const clean = (K) => { const o = {}; for (const k in K) { const v = K[k]; if (v && typeof v === 'object' ? v.layer !== undefined || Array.isArray(v) : typeof v !== 'function') o[k] = v; } return o; };

/** Runs at the end of a build: turns wall rings with a door into houses. */
export function makeRooms(B) {
  if (B.o.far) return; loose(B); const cut = [];
  for (const L of B.loops) {
    if (L.room === false || L.bays.length < 3) continue; const di = L.bays.findIndex((b) => b.c === 'd' && b.hole); if (di < 0) continue; const D = L.bays[di], dx = (D.a[0] + D.b[0]) / 2, dz = (D.a[1] + D.b[1]) / 2, yaw = atan2(-(D.b[1] - D.a[1]), D.b[0] - D.a[0]), c = cos(yaw), s = sin(yaw), loc = (p) => { const x = p[0] - dx, z = p[1] - dz; return [x * c - z * s, x * s + z * c]; };
    const bays = [...L.bays.slice(di), ...L.bays.slice(0, di)], poly = bays.map((b) => loc(b.a)); let x0 = 1e9, x1 = -1e9, z0 = 1e9; for (const p of poly) { x0 = min(x0, p[0]); x1 = max(x1, p[0]); z0 = min(z0, p[1]); } if (x1 - x0 < 3.4 || -z0 < 3.2) continue;
    const gy = D.y > -1.2 && D.y < .1 ? .1 : D.y + .02, sc = D.sc, dh = D.y + (D.hole.y1 + D.hole.ar) * sc - gy, o = L.room || {}, i = B.rooms.length;
    const R = { i, x: dx, y: gy, z: dz, yaw, dw: D.hole.w * sc, dh, ar: D.hole.ar * sc, open: !!D.hole.open, poly, wall: D.y + D.h - gy, floors: L.floors, full: L.full, roof: L.roof, round: !!L.round, bays: bays.map((b) => ({ c: b.c, h: b.hole ? { k: b.hole.k, w: b.hole.w * sc, y0: b.y + b.hole.y0 * sc - gy, y1: b.y + b.hole.y1 * sc - gy, ar: b.hole.ar * sc, round: !!b.hole.round } : null })), K: clean(L.K), o: clean(o), place: B.env.id, cls: B.env.cls, seed: o.seed ?? ((B.seed0 || 1) * 31 + i * 977) % 99991, lv: (D.hole.lv || []).map((k) => B.leaves.indexOf(k)) };
    size(R); B.rooms.push(R); cut.push(R);
  }
  cast(B.rooms, B.env?.id || 'x'); for (const R of B.rooms) { const g = OWNERS[R.o.owner]?.big || 0; if (g) { R.o.w = R.o.w || 7.2 + g * 1.6; R.o.d = R.o.d || 7 + g * 1.4; size(R); } R.plan = planOf(R, R.i + (B.seed0 || 0)); const q = PLANS[R.plan].room; if (q) { R.o = { ...q, ...R.o }; size(R); } }
  for (const R of cut) shellOf(B, R);
}
/** Walls that were put together by hand: find those whose ends touch and make rings of them. */
function loose(B) {
  const L = B.loose, used = new Set(); for (let i = 0; i < L.length; i++) { if (L[i].c !== 'd' || !L[i].hole || used.has(i)) continue; const ring = [i]; let end = L[i].b, ok = false; const near = (p, q) => hypot(p[0] - q[0], p[1] - q[1]) < .5; for (let g = 0; g < 40; g++) { if (ring.length > 2 && near(end, L[i].a)) { ok = true; break; } const n = L.findIndex((e, j) => !ring.includes(j) && abs(e.y - L[i].y) < .6 && near(e.a, end)); if (n < 0) break; ring.push(n); end = L[n].b; } if (ok) { ring.forEach((n) => used.add(n)); B.loops.push({ K: L[i].K, bays: ring.map((n) => L[n]), floors: 1, full: L[i].h, roof: 0, room: L[i].room }); } }
}
/** How big the inside is: the wall ring moved in by the wall, then stretched away from the door until people have room to move. */
function size(R) {
  const P = R.poly, n = P.length, I = []; for (let i = 0; i < n; i++) { const p = P[(i + n - 1) % n], q = P[i], r = P[(i + 1) % n], N = (a, b) => { const l = hypot(b[0] - a[0], b[1] - a[1]) || 1; return [-(b[1] - a[1]) / l * -1, (b[0] - a[0]) / l * -1]; }; /* inwards */ const u = N(p, q), v = N(q, r), k = 1 + u[0] * v[0] + u[1] * v[1]; I.push([q[0] + (u[0] + v[0]) / max(k, .3) * T, q[1] + (u[1] + v[1]) / max(k, .3) * T]); }
  let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; const box = () => { x0 = z0 = 1e9; x1 = z1 = -1e9; for (const p of I) { x0 = min(x0, p[0]); x1 = max(x1, p[0]); z0 = min(z0, p[1]); z1 = max(z1, p[1]); } }; box(); let A = 0; for (let i = 0; i < n; i++) { const a = I[i], b = I[(i + 1) % n]; A += a[0] * b[1] - b[0] * a[1]; } A = abs(A) / 2; const fill = A / ((x1 - x0) * (z1 - z0)), W = R.o.w || 7.2, D = R.o.d || 7; let sx = max(1, min(1.7, W / (x1 - x0))), sz = max(1, min(1.7, D / (z1 - z0))); if (R.round && abs((x1 - x0) / (z1 - z0) - 1) < .25) sx = sz = max(sx, sz);
  for (const p of I) { p[0] *= sx; p[1] = -T + (p[1] + T) * sz; } box(); const hx = (x1 - x0) / 2, hz = (z1 - z0) / 2, r = sqrt(max(0, 4 * hx * hz * (1 - fill)) / (4 - PI)); R.in = I; R.vol = { cx: (x0 + x1) / 2, cz: (z0 + z1) / 2, hx, hz, r: min(r, hx, hz) };
  const span = min(hx, hz); R.H = R.o.h || max(2.75, min(3.3, R.wall)); R.ceil = R.o.ceil || (R.floors > 1 ? 'beams' : R.round && abs(hx / hz - 1) < .25 ? 'dome' : 'open'); R.rise = R.ceil === 'beams' || R.ceil === 'flat' ? 0 : R.o.rise ?? min(2.6, span * .62); R.top = R.H + R.rise;
}
/** Height of the ceiling over a point of the room (door frame coordinates). Also used by the camera. */
export function ceilAt(R, x, z) { if (!R.rise) return R.H; const V = R.vol, u = (x - V.cx) / V.hx, v = (z - V.cz) / V.hz; if (R.ceil === 'dome') { const q = min(1, u * u + v * v); return R.H + R.rise * sqrt(1 - q * .999) * (1 - .12 * q); } return R.H + R.rise * (1 - min(1, abs(V.hx >= V.hz ? v : u))); }
/** Walls you bump into: a ring with a gap at the door. Whatever solid was inside goes. */
function shellOf(B, R) {
  const c = cos(R.yaw), s = sin(R.yaw), P = R.poly, n = P.length, inside = (x, z, g) => { for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n], l = hypot(b[0] - a[0], b[1] - a[1]) || 1; if (((b[0] - a[0]) * (z - a[1]) - (b[1] - a[1]) * (x - a[0])) / l > -g) return false; } return true; }, loc = (x, z) => [(x - R.x) * c - (z - R.z) * s, (x - R.x) * s + (z - R.z) * c], V = R.vol; let top = R.y + R.wall; const keep = [];
  for (const b of B.colliders) { const q = loc(b[0], b[1]); if (b[7] !== 1 && inside(q[0], q[1], .12) && b[6] > R.y + .1 && b[5] < R.y + R.wall) { const big = b[3] ? min(b[2], b[3]) > .5 : b[2] > .8; if (big) top = max(top, b[6]); if (big && b[6] > R.y + R.wall + .4) { b[5] = R.y + R.wall; keep.push(b); } continue; } keep.push(b); } B.colliders = keep;
  const put = (x, z, w, d, y0, y1, a) => { const e = [R.x + x * c + z * s, R.z - x * s + z * c, w / 2, d / 2, R.yaw + a, R.y + y0, R.y + y1]; e[7] = 1; B.colliders.push(e); };
  for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n], l = hypot(b[0] - a[0], b[1] - a[1]); if (l < .05) continue; const yw = atan2(-(b[1] - a[1]), b[0] - a[0]), nx = sin(yw), nz = cos(yw), mx = (a[0] + b[0]) / 2 - nx * .16, mz = (a[1] + b[1]) / 2 - nz * .16, ux = cos(yw), uz = -sin(yw); if (i) { put(mx, mz, l + .1, .34, -.8, R.wall, yw); continue; } const g = R.dw / 2, e = l / 2 - g; if (e > .03) for (const q of [-1, 1]) put(mx + ux * q * (g + e / 2), mz + uz * q * (g + e / 2), e + .04, .34, -.8, R.wall, yw); put(mx, mz, R.dw, .34, R.dh, R.wall, yw); if (!R.open) { put(mx, mz, R.dw, .22, -.3, R.dh, yw); B.colliders[B.colliders.length - 1][8] = R.i; } }
  B.floors.push({ t: 3, x: R.x + V.cx * c + V.cz * s, z: R.z - V.cx * s + V.cz * c, r: max(...P.map((p) => hypot(p[0] - V.cx, p[1] - V.cz))), y: R.y, p: P.map((p) => [R.x + p[0] * c + p[1] * s, R.z - p[0] * s + p[1] * c]) });
}

// ---- the room itself, built on demand -------------------------------------------------------------------------------------
/** Everything inside one house, in the frame of its door: x along the front, z outwards, y 0 = floor. */
//   A village can give a room a shape of its own: room: { inside: 'coral_rooms' } and a file towns/coral_rooms.js with
//     export const inside = {
//       dress(K, R, B) {}         first: change the surfaces of this room (K.lining, K.wainscot, K.floor, K.ceiling, K.beam2, K.c1 ...). K belongs to this room alone.
//       recipe(R) {}              who lives here: { name, note, fn(L, K, B, R, kit), bed, fire, rug, loft, windows, dust, bare } like the entries of owners.js, or nothing for the usual owner
//       after(L, K, B, R) {}      last: add walls, ribs, gills, glass. Lamps set here (B.lamp) shine, and L.rects knows where things stand. R.in = the walls, R.H = their height, ceilAt(R, x, z) = the ceiling
//     };                          Each one may be missing. All three run in the worker: no THREE, no page.
export function buildRoom(R, own) {
  const B = new Builder(R.seed || 1, {}); B.indoor = 0; B.env = { id: R.place, cls: R.cls }; const K = dress(R, B); own?.dress?.(K, R, B); shell(B, K, R); const L = furnish(B, K, R, own); own?.after?.(L, K, B, R); marks(B, K, R); return finishRoom(B, R);
}
const edge = (R, i) => { const a = R.in[i], b = R.in[(i + 1) % R.in.length]; return { a, b, L: hypot(b[0] - a[0], b[1] - a[1]), x: (a[0] + b[0]) / 2, z: (a[1] + b[1]) / 2, yaw: atan2(-(b[1] - a[1]), b[0] - a[0]) + PI }; };
export const edges = (R) => R.in.map((_, i) => ({ ...edge(R, i), i, hole: R.bays[i].h, c: R.bays[i].c }));
/** Part of a wall between two heights with the bay's opening cut out. Panels are small so that light can change along them. */
function band(B, s, L, ya, yb, h, z = 0) {
  B.use(s); const G = (x0, y0, x1, y1) => { if (x1 - x0 < .005 || y1 - y0 < .005) return; const nx = max(1, round((x1 - x0) / .75)), ny = max(1, round((y1 - y0) / .7)), b = B.k.n; for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) { const x = lerp(x0, x1, i / nx), y = lerp(y0, y1, j / ny); B.v(x, y, z, 0, 0, 1, x, y); } for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = b + j * (nx + 1) + i; B.tri(a, a + 1, a + nx + 2); B.tri(a, a + nx + 2, a + nx + 1); } }, X = L / 2;
  if (!h || h.y1 + h.ar <= ya + .01 || h.y0 >= yb - .01) return G(-X, ya, X, yb); const w = min(h.w, L - .1) / 2, t = h.y1 + h.ar, a0 = max(ya, h.y0), a1 = min(yb, h.y1); G(-X, ya, -w, yb); G(w, ya, X, yb); if (h.y0 > ya) G(-w, ya, w, min(yb, h.y0));
  if (!h.ar) { if (t < yb) G(-w, max(ya, h.y1), w, yb); } else if (yb > h.y1) { const n = 10, top = (x) => h.y1 + sqrt(max(0, 1 - (x / w) ** 2)) * h.ar; for (let i = 0; i < n; i++) { const x0 = lerp(-w, w, i / n), x1 = lerp(-w, w, (i + 1) / n), y0 = min(yb, max(ya, top(x0))), y1 = min(yb, max(ya, top(x1))); if (yb - min(y0, y1) < .005) continue; const b = B.k.n; B.v(x0, y0, z, 0, 0, 1, x0, y0); B.v(x1, y1, z, 0, 0, 1, x1, y1); B.v(x1, yb, z, 0, 0, 1, x1, yb); B.v(x0, yb, z, 0, 0, 1, x0, yb); B.tri(b, b + 1, b + 2); B.tri(b, b + 2, b + 3); } }
}
/** The inside faces of an opening, from the room out to the outer wall. */
function reveal(B, s, L, h, d, floor) { const w = min(h.w, L - .1) / 2, n = h.ar ? 10 : 1, P = [[-w, max(0, h.y0)]]; for (let i = 0; i <= n; i++) { const x = lerp(-w, w, i / n); P.push([x, h.ar ? h.y1 + sqrt(max(0, 1 - (x / w) ** 2)) * h.ar : h.y1]); } P.push([w, max(0, h.y0)]); B.use(s); for (let i = 0; i < P.length - 1; i++) { const a = P[i], b = P[i + 1]; if (hypot(a[0] - b[0], a[1] - b[1]) < .004) continue; B._quad([a[0], a[1], -d], [b[0], b[1], -d], [b[0], b[1], 0], [a[0], a[1], 0], undefined, d, [a[0] + a[1], 0]); } if (floor) { B.use(floor); B._quad([-w, max(0, h.y0), 0], [w, max(0, h.y0), 0], [w, max(0, h.y0), -d], [-w, max(0, h.y0), -d], w * 2, d); } }
/** Where a wall is cut along its top, 0 to 1 from e.a to e.b. The ceiling and the piece of wall under it use the same cuts and the same heights, so that no sky can shine through between them. */
function rim(R, e) {
  const n = max(1, round(e.L / (R.rise ? .5 : .85))), T = Array.from({ length: n }, (_, i) => i / n); if (R.ceil === 'open') { const V = R.vol, k = V.hx >= V.hz ? 1 : 0, c = k ? V.cz : V.cx, a = e.a[k] - c, b = e.b[k] - c; if (a * b < 0) { const t = a / (a - b), i = T.findIndex((q) => abs(q - t) < .3 / n); if (i > 0) T[i] = t; else { T.push(t); T.sort((x, y) => x - y); } } } // the ridge ends in a cut of its own
  return T.map((t) => { const x = lerp(e.a[0], e.b[0], t), z = lerp(e.a[1], e.b[1], t); return { t, x, z, y: ceilAt(R, x, z) }; });
}
/** Floor, walls, ceiling, beams, windows. */
function shell(B, K, R) {
  const E = edges(R), V = R.vol, P = R.in, n = P.length, H = R.H, per = E.reduce((a, e) => a + e.L, 0), rings = max(3, round(max(V.hx, V.hz) / .78)), C = [V.cx, V.cz];
  const pts = E.flatMap((e) => rim(R, e)), long = V.hx >= V.hz, wide = (p, g) => { const x = p.x - C[0], z = p.z - C[1], l = hypot(x, z) || 1; return { ...p, x: p.x + x / l * g, z: p.z + z / l * g }; };
  const fan = (s, up, L, side = 0) => { B.use(s); const m = L.length, b = B.k.n, H1 = ceilAt(R, C[0], C[1]), e = .05, close = !side, y = (x, z) => ceilAt(R, x, z); for (let j = 0; j <= rings; j++) for (const p of L) { const v = j / rings, x = lerp(C[0], p.x, v), z = lerp(C[1], p.z, v), h = up ? 0 : j === rings ? p.y : side ? lerp(H1, p.y, v) : y(x, z); let nx = 0, ny = up ? 1 : -1, nz = 0; if (!up && R.rise) { if (side) { if (long) nz = -side * R.rise / V.hz; else nx = -side * R.rise / V.hx; } else { nx = (y(x + e, z) - y(x - e, z)) / (2 * e); nz = (y(x, z + e) - y(x, z - e)) / (2 * e); } const l = hypot(nx, 1, nz); nx /= l; ny /= l; nz /= l; } B.v(x, h, z, nx, ny, nz, long ? z : x, long ? x : z); }
    for (let j = 0; j < rings; j++) for (let i = 0; i < (close ? m : m - 1); i++) { const a = b + j * m + i, c = b + j * m + (i + 1) % m, d = a + m, e2 = c + m; if (up) { if (j) B.tri(a, d, c); B.tri(c, d, e2); } else { if (j) B.tri(a, c, d); B.tri(c, e2, d); } } };
  fan(K.floor, 1, pts); B.use(K.floor); B._quad([-R.dw / 2, 0, .04], [R.dw / 2, 0, .04], [R.dw / 2, 0, -T - .02], [-R.dw / 2, 0, -T - .02], R.dw, T); if (R.ceil === 'open') { // two slopes that meet in the ridge
    const w = (p) => (long ? p.z - C[1] : p.x - C[0]), m = pts.length, z0 = pts.findIndex((p, i) => abs(w(p)) < 1e-6 && w(pts[(i + 1) % m]) > 1e-6); if (z0 < 0) fan(K.ceiling, 0, pts); else { const Q = [...pts.slice(z0), ...pts.slice(0, z0)], k = Q.findIndex((p, i) => i && abs(w(p)) < 1e-6); fan(K.ceiling, 0, Q.slice(0, k + 1), 1); fan(K.ceiling, 0, [...Q.slice(k), Q[0]], -1); } openRoof(B, K, R, E); } else fan(K.ceiling, 0, R.rise ? pts : pts.map((p) => wide(p, .06)));
  const low = min(.92, ...E.filter((e) => e.hole && e.c !== 'd').map((e) => e.hole.y0 - .07)), wa = K.wainscot && low > .5 ? low : 0; R.low = wa || .12; R.win = [];
  for (const e of E) B.at(e.x, 0, e.z, e.yaw, () => { const h = e.hole, L = e.L; if (wa) band(B, K.wainscot, L, 0, wa, h); band(B, K.lining, L, wa, H, h); if (R.rise) gableEnd(B, K, R, e);
    const parts = h && e.c === 'd' ? [[-L / 2, -h.w / 2 - .12], [h.w / 2 + .12, L / 2]] : [[-L / 2, L / 2]]; for (const [a, b] of parts) if (b - a > .1) { B.box(K.skirt, (a + b) / 2, 0, .015, b - a, .13, .05); if (wa) B.box(K.trim2, (a + b) / 2, wa - .03, .02, b - a, .07, .06); }
    if (H > 2.4) B.box(K.trim2, 0, H - .1, .03, L + .02, .13, .08); if (R.round) B.box(K.post, L / 2, 0, -.02, .16, H, .16, { bev: .03, skip: 'b' });
    if (!h) return; const d = e.c === 'd' ? .06 : .16; reveal(B, K.reveal2, L, h, d, e.c === 'd' ? null : K.sill2); if (e.c === 'd') return doorIn(B, K, L, h); windowIn(B, K, L, h, d); const o = [0, (h.y0 + h.y1 + h.ar) / 2, -.1], p = B.world(...o); R.win.push({ x: p[0], y: p[1], z: p[2], yaw: e.yaw + PI, w: min(h.w, L - .1), h: h.y1 + h.ar * .7 - h.y0 }); });
  if (R.ceil === 'beams') beams(B, K, R); else if (R.ceil === 'dome') ribs(B, K, R, E); floorArt(B, K, R);
}
function doorIn(B, K, L, h) { const w = min(h.w, L - .1) / 2, t = .1; for (const q of [-1, 1]) B.box(K.trim2, q * (w + t / 2), 0, .02, t, h.y1, .07, { bev: .015 }); if (!h.ar) B.box(K.trim2, 0, h.y1, .02, w * 2 + t * 2.6, .13, .08, { bev: .02 }); else arch(B, K.trim2, w, h.y1, h.ar, t, .055); }
function arch(B, s, w, y, ar, t, d) { const n = 12; B.use(s); for (let i = 0; i < n; i++) { const a = PI * (1 - i / n), b = PI * (1 - (i + 1) / n), p = (q, k) => [cos(q) * (w + k), y + sin(q) * (ar + k)], A = p(a, 0), C = p(b, 0), D = p(b, t), E = p(a, t); B._quad([...A, d], [...C, d], [...D, d], [...E, d]); B._quad([...E, d], [...D, d], [...D, 0], [...E, 0]); B._quad([...C, d], [...A, d], [...A, -.02], [...C, -.02]); } }
function windowIn(B, K, L, h, d) {
  const w = min(h.w, L - .1) / 2, y0 = h.y0, yt = h.y1 + h.ar, t = .075; if (!h.ar) { for (const q of [-1, 1]) B.box(K.trim2, q * (w + t / 2), y0, .012, t, h.y1 - y0, .045); B.box(K.trim2, 0, h.y1, .012, w * 2 + t * 2, t, .045); } else { for (const q of [-1, 1]) B.box(K.trim2, q * (w + t / 2), y0, .012, t, h.y1 - y0, .045); arch(B, K.trim2, w, h.y1, h.ar, t, .035); }
  B.box(K.sill2, 0, y0 - .05, .08, w * 2 + .3, .055, .3, { bev: .015 }); const z = -d + .06; B.box(K.frame2, 0, y0, z, .05, yt - y0, .045); B.box(K.frame2, 0, y0 + (h.y1 - y0) * .55, z, w * 2, .045, .045); for (const q of [-1, 1]) B.box(K.frame2, q * (w - .025), y0, z, .05, h.y1 - y0, .05); B.box(K.frame2, 0, y0, z, w * 2, .05, .05);
}
function beams(B, K, R) { const V = R.vol, H = R.H, X = V.hx >= V.hz, len = X ? V.hx : V.hz, n = max(2, round(len * 2 / 1.25)); for (let i = 0; i <= n; i++) { const t = lerp(-len + .3, len - .3, i / n), q = span(R, X ? V.cx + t : V.cz + t, X); if (!q) continue; const m = (q[0] + q[1]) / 2, l = q[1] - q[0]; if (l < .6) continue; if (X) B.box(K.beam2, V.cx + t, H - .17, m, .13, .17, l + .1); else B.box(K.beam2, m, H - .17, V.cz + t, l + .1, .17, .13); } const g = span(R, X ? V.cz : V.cx, !X); if (g && min(V.hx, V.hz) > 2.6) { if (X) B.box(K.beam2, (g[0] + g[1]) / 2, H - .36, V.cz, g[1] - g[0], .2, .19, { bev: .02 }); else B.box(K.beam2, V.cx, H - .36, (g[0] + g[1]) / 2, .19, .2, g[1] - g[0], { bev: .02 }); } }
/** Where a line across the room meets its walls. x: the line runs along z at x = p. */
/** How many wall pieces of this width have no window and no door: beds in the wall and lockers need them. */
export function blank(R, w) { const E = edges(R), n = E.length; let c = 0, run = 0, yaw = 9; const end = () => { c += floor((run + .06) / w); run = 0; }; let s = 0; for (let i = 0; i < n; i++) if (E[i].hole || abs(E[i].yaw - E[(i + n - 1) % n].yaw) > .05) { s = i; break; } for (let k = 0; k < n; k++) { const e = E[(s + k) % n]; if (abs(e.yaw - yaw) > .05) end(); yaw = e.yaw; if (e.hole) { const f = max(0, (e.L - e.hole.w) / 2 - .16); run += f; end(); run = f; } else run += e.L; } end(); return c; }
export function span(R, p, x) { const I = R.in, n = I.length, k = x ? 0 : 1; let a = 1e9, b = -1e9; for (let i = 0; i < n; i++) { const q = I[i], r = I[(i + 1) % n]; if ((q[k] - p) * (r[k] - p) > 0 || q[k] === r[k]) continue; const v = lerp(q[1 - k], r[1 - k], (p - q[k]) / (r[k] - q[k])); a = min(a, v); b = max(b, v); } return b > a ? [a, b] : null; }
function ribs(B, K, R, E) { const V = R.vol, top = [V.cx, R.top - .06, V.cz]; for (const e of E) { const P = []; for (let i = 0; i <= 7; i++) { const k = i / 7, x = lerp(e.b[0], V.cx, k), z = lerp(e.b[1], V.cz, k); P.push([x, ceilAt(R, x, z) - .05 - .02 * k, z]); } B.tube(K.beam2, P, (t) => .1 - t * .03, 5, { cap: false }); } B.lathe(K.beam2, V.cx, top[1] - .22, V.cz, [[0, 0], [.16, .02], [.26, .1], [.26, .2], [.1, .26]], 12); }
/** Open roof: two slopes, rafters, a ridge and tie beams. */
function openRoof(B, K, R, E) {
  const V = R.vol, X = V.hx >= V.hz, len = X ? V.hx : V.hz, half = X ? V.hz : V.hx, H = R.H, r = R.rise, at = (t, w, y) => (X ? [V.cx + t, y, V.cz + w] : [V.cx + w, y, V.cz - t]);
  const m = max(2, round(len * 2 / 1.15)); for (let i = 0; i <= m; i++) { const t = lerp(-len + .25, len - .25, i / m); for (const q of [-1, 1]) { const p = X ? V.cx + t : V.cz - t, s = span(R, p, X); if (!s) continue; const we = q > 0 ? s[1] - (X ? V.cz : V.cx) : (X ? V.cz : V.cx) - s[0], k = min(1, we / half); B.beam(K.beam2, at(t, q * half * k, H + r * (1 - k) - .07), at(t, 0, H + r - .08), .11, .14); } if (i % 2 === 1 || m < 4) { const s = span(R, X ? V.cx + t : V.cz - t, X); if (s) { const a = X ? [V.cx + t, H - .02, s[0]] : [s[0], H - .02, V.cz - t], b = X ? [V.cx + t, H - .02, s[1]] : [s[1], H - .02, V.cz - t]; B.beam(K.beam2, a, b, .15, .19); B.beam(K.beam2, at(t, 0, H + .05), at(t, 0, H + r - .1), .11, .11); } } }
  const g = span(R, X ? V.cz : V.cx, !X); if (g) { const y = H + r - .1; if (X) B.beam(K.beam2, [g[0], y, V.cz], [g[1], y, V.cz], .15, .2); else B.beam(K.beam2, [V.cx, y, g[0]], [V.cx, y, g[1]], .15, .2); }
}
function gableEnd(B, K, R, e) { const P = [...rim(R, e), { t: 1, y: ceilAt(R, e.b[0], e.b[1]) }]; if (P.every((p) => p.y < R.H + 1e-4)) return; B.use(K.lining); for (let i = 0; i < P.length - 1; i++) { const p = P[i + 1], o = P[i], x0 = e.L / 2 - p.t * e.L, x1 = e.L / 2 - o.t * e.L, q = B.k.n; B.v(x0, R.H, 0, 0, 0, 1, x0, R.H); B.v(x1, R.H, 0, 0, 0, 1, x1, R.H); B.v(x1, max(R.H, o.y), 0, 0, 0, 1, x1, o.y); B.v(x0, max(R.H, p.y), 0, 0, 0, 1, x0, p.y); B.tri(q, q + 1, q + 2); B.tri(q, q + 2, q + 3); } }
