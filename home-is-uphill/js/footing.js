// Where a person can stand. Ground that is too steep is an edge in both directions, whoever ends up on it slips down to the next ledge,
// and the way he came he can always go back. Shared by every island.
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), hyp = Math.hypot;
export const TOO = 1.25; // about 51 degrees: steeper than that is a cliff
// How much steeper than a person can manage this ground is. Up to 0 is fine. The trail itself, floors, steps and stones laid out to walk on always hold.
// The flatter of the two sides: at the edge or at the foot of a cliff somebody can stand.
const less = (a, b) => a * b <= 0 ? 0 : Math.abs(a) < Math.abs(b) ? a : b;
export function steep(w, x, z, e = .5) {
  if (!w.ways) return -1; const L = w.land, y = L.at(x, z), g = hyp(less(L.at(x + e, z) - y, y - L.at(x - e, z)), less(L.at(x, z + e) - y, y - L.at(x, z - e))) / e; if (g <= TOO || y < .1) return Math.min(0, g - TOO);
  if (w.ground(x, z) > y + .04) return -1; const p = L.path(x, z); return g - (TOO + 1.2 * clamp((6 - p) / 3, 0, 1));
}
// The way he came, as a row of steps. Along it he may go back over ground that is too steep to go up otherwise. Never higher than he has been.
export class Trace {
  constructor() { this.p = []; }
  add(x, z, y) { const P = this.p, l = P[P.length - 1]; if (l && hyp(l[0] - x, l[1] - z) < .45) return; P.push([x, z, y]); if (P.length > 700) P.splice(0, 200); }
  // Has he been put somewhere else? Then this row of steps does not lead there.
  jump(x, z) { const P = this.p, l = P[P.length - 1]; if (l && hyp(l[0] - x, l[1] - z) > 4) P.length = 0; }
  back(x, z, y) { const P = this.p; for (let i = P.length - 1; i >= 0; i--) { const q = P[i], a = q[0] - x, b = q[1] - z; if (a * a + b * b < .36 && y < q[2] + .14) return true; } return false; }
}
// Too steep to stand: he sits down and slips to where it gets flatter. Gives back true while that goes on.
export function slip(w, dt) {
  const s = w.hop > 0 || w.hold > 0 || w.land.at(w.x, w.z) < .1 ? -1 : steep(w, w.x, w.z); w.hold = Math.max(0, (w.hold || 0) - dt); if (s <= (w.slip > 0 ? -.12 : .06)) { w.slip = 0; w.hang = 0; return false; }
  const L = w.land, e = .6, gx = L.at(w.x - e, w.z) - L.at(w.x + e, w.z), gz = L.at(w.x, w.z - e) - L.at(w.x, w.z + e), a0 = Math.atan2(gx, gz); w.slip = Math.min(4.2, (w.slip || .4) + dt * 7); let l = w.slip * dt; const y = w.ground(w.x, w.z), p = {}; let q = null;
  for (const a of [0, .5, -.5, 1, -1, 1.4, -1.4]) { p.x = w.x + Math.sin(a0 + a) * l; p.z = w.z + Math.cos(a0 + a) * l; w.push(p); const y1 = w.ground(p.x, p.z); if (!w.free(p.x, p.z) || y1 > y + .02 || (y - y1) / Math.max(.02, hyp(p.x - w.x, p.z - w.z)) > 3.2) continue; q = p; break; }
  if (!q) { w.slip = .4; w.hang = (w.hang || 0) + dt; return false; } const d = Math.atan2(Math.sin(a0 - w.yaw), Math.cos(a0 - w.yaw)); w.yaw += clamp(d, -dt * 9, dt * 9); w.x = q.x; w.z = q.z; w.y += (w.ground(q.x, q.z) - w.y) * Math.min(1, dt * 18); w.v = Math.min(w.slip, 3); w.low = Math.max(w.low, .12); w.hang = 0; w.trace.add(w.x, w.z, w.y); return true;
}
// Can he get from here to a trail that is open? Looks step by step with the walker's own rules, nearest to the trail first.
// slack: how tight a gap may be. Gives back the way there as a list of points and null if there is none. If it is too far to look at once, the way to the nearest place it got to, marked .part.
const D16 = []; for (let u = -2; u <= 2; u++) for (let v = -2; v <= 2; v++) if (Math.abs(u) + Math.abs(v) === 3 || Math.max(Math.abs(u), Math.abs(v)) === 1) D16.push([u, v, hyp(u, v)]);
export function lead(w, x, z, max = 9000, goal = null, slack = .04) {
  const s = .5, T = goal || (w.ways || []).filter(t => w.roam || !w.zone || w.open >> t[0] & 1).map(t => t[1]), near = new Map(), keep = [w.x, w.z], Q = [], from = new Map(), P = { x: 0, z: 0 }, key = (i, j) => i * 65536 + j + 32768, X = i => x + i * s, Z = j => z + j * s;
  const dist = (x, z) => { let d = 1e18; for (const p of T) { const a = p[0] - x, b = p[1] - z, q = a * a + b * b; if (q < d) d = q; } return Math.sqrt(d); }, far = (x, z) => { const k = Math.round(x / 2) * 65536 + Math.round(z / 2) + 32768; let d = near.get(k); if (d === undefined) near.set(k, d = dist(x, z)); return d; };
  const put = q => { let i = Q.push(q) - 1; while (i) { const p = i - 1 >> 1; if (Q[p][0] <= Q[i][0]) break; [Q[p], Q[i]] = [Q[i], Q[p]]; i = p; } }, get = () => { const t = Q[0], l = Q.pop(); if (Q.length) { Q[0] = l; let i = 0; for (;;) { let c = i * 2 + 1; if (c >= Q.length) break; if (c + 1 < Q.length && Q[c + 1][0] < Q[c][0]) c++; if (Q[i][0] <= Q[c][0]) break; [Q[c], Q[i]] = [Q[i], Q[c]]; i = c; } } return t; };
  put([0, 0, 0, 0]); from.set(key(0, 0), null); let end = null, best = [0, 0], bd = 1e9, n = 0; while (Q.length && n++ < max) {
    const [, i, j, g] = get(), a = X(i), b = Z(j), y = w.ground(a, b), f = far(a, b); if (f < 5 && dist(a, b) < 2.2) { end = [i, j]; break; } if (f < bd) { bd = f; best = [i, j]; } const here = Math.max(0, steep(w, a, b)), lim = limit(w, a, b);
    for (const [u, v, l] of D16) { const k = key(i + u, j + v); if (from.has(k)) continue; const c = X(i + u), d = Z(j + v); w.x = a; w.z = b; if (!w.free(c, d)) continue; P.x = c; P.z = d; w.push(P, .6); if (hyp(P.x - c, P.z - d) > slack) continue; if (l > .9) { P.x = (a + c) / 2; P.z = (b + d) / 2; w.push(P, .6); if (hyp(P.x - (a + c) / 2, P.z - (b + d) / 2) > slack) continue; } const q = (w.ground(a + u / l * .55, b + v / l * .55) - y) / .55; if (!(q < lim && q > -1.6 && steep(w, c, d) <= here) && !w.trace.back(c, d, w.ground(c, d))) continue; from.set(k, [i, j]); put([g + l * s + far(c, d) * 1.6, i + u, j + v, g + l * s]); }
  }
  w.x = keep[0]; w.z = keep[1]; const part = !end && Q.length > 0; if (!end && !part) return null; const o = []; for (let q = end || best; q; q = from.get(key(q[0], q[1]))) o.push([X(q[0]), Z(q[1])]); o.reverse(); if (part) o.part = true; return o;
}
// Is this on the way that was found for him?
export function along(a, x, z) { for (let i = Math.max(0, a.i - 2); i <= a.i && i < a.own - 1; i++) { const p = a.pts[i], q = a.pts[i + 1], dx = q[0] - p[0], dz = q[1] - p[1], k = clamp(((x - p[0]) * dx + (z - p[1]) * dz) / (dx * dx + dz * dz || 1), 0, 1); if (hyp(p[0] + dx * k - x, p[1] + dz * k - z) < .4) return true; } return false; }
// How steep a step up may be: more on the trail, less in the wild.
export const limit = (w, x, z) => w.land.path(x, z) < 5 || w.land.at(x, z) < .15 ? 1.12 : w.roam ? .92 : .66;
