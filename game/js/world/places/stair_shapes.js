// Shapes of the stair: torn stones with teeth below, calm stones that turn, ribs, and the skin all of them are made of. Pure maths (runs in the worker).
import { S, mix } from './kit/layers.js';
import { V, TAU, PI, sin, cos, abs, min, max, hypot, atan2, round, lerp, clamp, sstep, noise } from './kit/mesh.js';

export const rgb = (h) => { if (typeof h !== 'string') return h; const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
/** Sheet f(u, v) -> [x, y, z] with a colour for every point. o: wu (closed in u), flip, col(u, v, p) -> [r, g, b], ao(u, v), both, su, sv texture size in metres, one: no texture grain, nrm(u, v). */
export function skin(B, s, nu, nv, f, o = {}) {
  B.use(o.one ? { ...s, raw: true } : s); const W = nu + 1, P = []; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) P.push(f(i / nu, j / nv)); const at = (i, j) => P[clamp(j, 0, nv) * W + (o.wu ? (i + nu) % nu : clamp(i, 0, nu))], c0 = [B.cr, B.cg, B.cb];
  const N = []; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { let n; if (o.nrm) n = o.nrm(i / nu, j / nv); else { n = V.cross(V.sub(at(i + 1, j), at(i - 1, j)), V.sub(at(i, j + 1), at(i, j - 1))); if (V.len(n) < 1e-9) { const k = j < nv / 2 ? j + 1 : j - 1; n = V.cross(V.sub(at(i + 1, k), at(i - 1, k)), V.sub(at(i, k + 1), at(i, k - 1))); } n = V.norm(n); if (o.flip) n = [-n[0], -n[1], -n[2]]; } N.push(n); }
  for (const q of o.both ? [1, -1] : [1]) {
    const b = B.k.n; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const k = j * W + i, p = P[k], n = N[k], u = i / nu, v = j / nv; const c = o.col ? o.col(u, v, p) : c0; B.cr = clamp(c[0], 0, 255); B.cg = clamp(c[1], 0, 255); B.cb = clamp(c[2], 0, 255); B.ca = o.ao ? 255 * clamp(o.ao(u, v)) : 255; B.v(p[0], p[1], p[2], n[0] * q, n[1] * q, n[2] * q, o.one ? 0 : o.pl ? p[0] : u * (o.su ?? 1), o.one ? 0 : o.pl ? p[2] : v * (o.sv ?? 1)); }
    const fl = !!o.flip !== (q < 0); for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = b + j * W + i, c = a + W; if (fl) { B.tri(a, c, a + 1); B.tri(a + 1, c, c + 1); } else { B.tri(a, a + 1, c); B.tri(a + 1, c + 1, c); } }
  } B.ca = 255;
}

// ---- colours. h: height above the first stone; the higher, the more violet and dark the rock (0 pale, 1 dark)
export const high = (h) => sstep(20, 96, h);
const ROCK = ['#a294b4', '#86789c'], DEEP = ['#4a3f68', '#30274c'];
export const rockCol = (h, i = 0) => mix(ROCK[i], DEEP[i], high(h) * .85);
export const DARK = '#352a55', DARK2 = '#241b40', RIM = '#8f80ba';

// ---- torn stones
/** Outline: distance from the middle in direction a (0 = forward, +z). o: w, len, seed, sq (2 round .. 6 square) */
export function outline(o) { const p = o.sq || 2.6, h = o.seed, tear = o.tear ?? 1; return (a) => { const c = cos(a), s = sin(a), k = Math.pow(Math.pow(abs(s) / (o.w / 2), p) + Math.pow(abs(c) / (o.len / 2), p), -1 / p); return k * (.965 + tear * (.07 * noise(c * 1.7 + h, s * 1.7) + .035 * noise(c * 6 + h, s * 6 - h) - .03)); }; }
/** A walkable top: strips that follow the outline, sloping along z. top(z) = height without the small waves. Solid below, so that who jumps too low can take hold of the edge. */
export function walk(B, R, o, top, body = 2.4) {
  const N = 96, P = []; for (let i = 0; i <= N; i++) { const a = TAU * i / N, r = R(a) + .1; P.push([sin(a) * r, cos(a) * r]); } let z0 = 1e9, z1 = -1e9; for (const p of P) { z0 = min(z0, p[1]); z1 = max(z1, p[1]); }
  const row = (z) => { let a = 1e9, b = -1e9; for (let i = 0; i < N; i++) { const p = P[i], q = P[i + 1]; if ((p[1] - z) * (q[1] - z) > 0 || p[1] === q[1]) continue; const x = lerp(p[0], q[0], (z - p[1]) / (q[1] - p[1])); a = min(a, x); b = max(b, x); } return b > a ? [a, b] : null; };
  const n = max(6, round((z1 - z0) / .62)), d = (z1 - z0) / n; for (let i = 0; i < n; i++) { const za = z0 + d * i, zb = za + d, m = (za + zb) / 2, r = row(m); if (!r) continue; B.floor((r[0] + r[1]) / 2, m, r[1] - r[0], d + .12, top(za), { y1: top(zb) }); }
  const k = max(2, round((z1 - z0) / 2)), e = (z1 - z0 - .3) / k; for (let i = 0; i < k; i++) { const za = z0 + .15 + e * i, zb = za + e, q = [row(za), row((za + zb) / 2), row(zb)].filter(Boolean); if (!q.length) continue; const a = q.reduce((s, v) => s + v[0], 0) / q.length + .16, b = q.reduce((s, v) => s + v[1], 0) / q.length - .16, lo = min(top(za), top(zb)); if (b - a > .5) B.block((a + b) / 2, (za + zb) / 2, b - a, e, body, lo - body - .1); }
}
/** A stone torn out of some land. o: w, len, rise, seed, sq, deep (how far it hangs down), teeth, h (height above the first stone), top: surface, tcol(x, z, q, c) -> colour, lip: surface of the cut earth, thick. Gives back {R, Y}: outline and height of the top at x, z. */
export function torn(B, o) {
  const R = outline(o), h = o.seed, plane = (z) => (o.rise || 0) * z / o.len, bump = o.bump ?? .05, Y = (x, z) => { const a = atan2(x, z), q = hypot(x, z) / R(a); return plane(z) + bump * noise(x * .7 + h, z * .7) - (o.drop ?? .16) * sstep(.86, 1, q) + (o.wave ? o.wave(x, z, q) : 0); }, nu = o.nu || 34, D = o.deep || min(o.w, o.len) * .62, th = o.thick ?? .42, low = o.low;
  const P = (a, q) => { const r = R(a) * q, x = sin(a) * r, z = cos(a) * r; return [x, Y(x, z), z]; }, tc = rgb(o.top.c);
  skin(B, o.top, nu, o.nv || 6, (u, v) => P(u * TAU, min(.9995, Math.pow(v, .8))), { wu: 1, flip: true, pl: 1, col: (u, v, p) => { const k = .93 + .14 * noise(p[0] * .9 + h, p[2] * .9) - .16 * sstep(.8, 1, v), c = o.tcol ? o.tcol(p[0], p[2], v, tc) : tc; return [c[0] * k, c[1] * k, c[2] * k]; } });
  // what hangs below: 'earth' (a round clod, roots do the rest), 'slabs' (broken in layers), 'tooth' (one long one), 'bare' (nearly nothing), otherwise a few lobes
  const fam = o.fam, T = [], n = fam === 'tooth' ? 1 : fam ? 0 : o.teeth ?? 4; for (let i = 0; i < n; i++) T.push(fam === 'tooth' ? { a: h, r: .16, d: 1.25, w: .95 } : { a: i * 2.39996 + h, r: .18 + .42 * (((i * 7 + 3) % 5) / 5), d: .55 + .6 * (((i * 3 + 1) % 4) / 3), w: .3 + .12 * (i % 3) }); const span = min(o.w, o.len) / 2;
  const hang = (x, z) => { let y = 0; for (const t of T) { const e = hypot(x / (o.w / 2) - sin(t.a) * t.r, z / (o.len / 2) - cos(t.a) * t.r) / t.w; if (e < 1) y = max(y, t.d * Math.pow(1 - e, fam ? 1.6 : 1.15)); } return y; };
  const LAY = [[1, 0], [1.01, .2], [.8, .23], [.77, .5], [.52, .53], [.47, .86], [.2, .9], [0, .92]];
  const rk = [rockCol(o.h || 0, 0), rockCol(o.h || 0, 1)], lip = o.lip || S('dirt', '#8a745e', { scale: .5 }), lc = rgb(lip.c), rs = o.rock || S('rock', '#ffffff', { scale: .8 });
  const side = (a, v) => { const p = P(a, .9995), k = 1 + .02 * sin(v * PI) - .05 * v; return [p[0] * k, p[1] - v * th * (1 + .5 * noise(a * 3 + h, 4)), p[2] * k]; };
  skin(B, lip, nu, 1, (u, v) => side(u * TAU, v), { wu: 1, flip: true, su: TAU * span, sv: th, col: (u, v) => { const k = 1.05 - .3 * v; return [lc[0] * k, lc[1] * k, lc[2] * k]; } });
  const nv = fam === 'slabs' ? 7 : low ? 5 : o.nd || 9; skin(B, rs, nu, nv, (u, v) => { const a = u * TAU, e = side(a, 1); if (fam === 'slabs') { const i = round(v * 7), [q, y] = LAY[i], s = i >> 1, k = q * (1 + (i ? .09 : 0) * noise(a * 2.2 + h + s * 5, s * 3)), dx = s * .055 * o.w * sin(h + s * 2.1), dz = s * .055 * o.len * cos(h * 2 + s * 1.7); return [e[0] * k + dx, e[1] + (plane(0) - plane(e[2])) * .6 * v - D * .72 * y * (1 + .12 * noise(a * 1.3, s + h) + .16 * sin(a + s + h)), e[2] * k + dz]; } if (fam === 'earth' || fam === 'bare') { const q = Math.pow(max(0, 1 - Math.pow(v, fam === 'earth' ? 2.1 : 1.7)), .6); return [e[0] * q, lerp(e[1], plane(0) - th, v * v) - D * (fam === 'earth' ? .5 : .3) * v * (1 + .3 * noise(a * 1.6 + h, v * 2)), e[2] * q]; } const q = Math.pow(1 - v, .8) * (1 + .07 * noise(a * 2.4 + h, v * 5) * min(1, v * 4)), x = e[0] * q * 1.01, z = e[2] * q * 1.01, b = Math.pow(v, .72); return [x, lerp(e[1], plane(z) - th, min(1, v * 1.4)) - (v < .001 ? 0 : D * (.2 * sin(b * PI / 2) + .13 * noise(x * .5 + h, z * .5 + 3) * b + hang(x, z) * sstep(0, .3, v))) - .1 * sin(v * 26) * (v > 0 ? 1 : 0), z]; }, { wu: 1, flip: true, su: TAU * span, sv: span + D, col: (u, v, p) => { const k = 1.16 - .3 * sstep(0, 1, v) + .1 * noise(p[0] + h, p[1] * 2.2), c = mix(fam === 'earth' ? mix(rk[0], lc, .6) : mix(rk[0], rk[1], sstep(.1, .8, v)), '#7f9fc0', .3 * sstep(.15, 1, v)); return [c[0] * k, c[1] * k, c[2] * k]; } });
  // loose teeth and torn roots below
  if (!low) for (const [i, t] of T.entries()) { const x = sin(t.a) * t.r * o.w / 2, z = cos(t.a) * t.r * o.len / 2, y = plane(z) - th - D * (.2 + t.d * .5), L = D * (.55 + .5 * t.d), r0 = span * (fam ? .3 : .16 + .05 * (i % 2)), lx = .4 * sin(i * 2 + h), lz = .4 * cos(i * 3 + h); skin(B, rs, 7, 4, (u, v) => { const a = u * TAU, r = r0 * Math.pow(1 - v, .85) * (1 + .22 * noise(sin(a) * 2 + i, v * 3 + cos(a))); return [x + sin(a) * r + lx * v * v, y - L * v, z + cos(a) * r + lz * v * v]; }, { wu: 1, flip: true, su: 3, sv: L, col: (u, v) => { const k = .95 - .3 * v; return [rk[1][0] * k, rk[1][1] * k, rk[1][2] * k]; } }); }
  walk(B, R, o, (z) => plane(z), min(2.4, D * .6)); return { R, Y, plane, D };
}
/** Roots or fibres that hang out of the cut earth. */
export function roots(B, o, R, Y, n, c = '#6a5342', L = 1.6) { const s = S('bark', c, { scale: .4 }); B.detail(1, () => { for (let i = 0; i < n; i++) { const a = TAU * (i + .5 * B.r()) / n + o.seed, r = R(a) * .97, x = sin(a) * r, z = cos(a) * r, y = Y(x * .98, z * .98) - .28, l = L * B.rr(.5, 1.3), q = B.rr(-.6, .6); B.tube(s, [[x * .93, y, z * .93], [x * 1.035, y - l * .25, z * 1.035], [x * 1.02 + q * .4, y - l * .65, z * 1.02], [x * .98 + q, y - l, z * .98 + q * .4]], (t) => .055 * (1.15 - t), 4, { cap: false }); } }); }
/** Grass blades as cards, standing on the top. */
export function grass(B, R, Y, s, n, hh, keep, lod = 1) { B.detail(lod, () => { for (let i = 0; i < n; i++) { const a = B.rr(0, TAU), q = R(a) * Math.sqrt(B.r()) * .95, x = sin(a) * q, z = cos(a) * q, h = hh * B.rr(.65, 1.3); if (keep && !keep(x, z, q / R(a))) continue; B.shade = B.rr(.85, 1.1); B.card(s, [x, Y(x, z) + h * .46, z], h * .8, h * .5, [sin(i * 1.3), 0, cos(i * 1.3)], 0, [0, 1, .1], .16); } B.shade = 1; }); }

// ---- the calm stones of the height: river pebbles, nearly black; violet only where the light grazes them, one pale vein
const SKIN = S('plaster', '#ffffff', { scale: 2.4, jit: 0 }), EDGE = S('plaster', RIM, { glow: 'lamp', power: .06, jit: 0, raw: true });
export const STONE = '#26222f', STONE2 = '#15111f', GRAZE = '#454057', VEIN = '#67627a';
const PEB = [[0, 0], [.5, 0], [.8, -.004], [.89, -.02], [.95, -.055], [.985, -.12], [1, -.21], [.985, -.32]]; // profile of the upper half: [part of the radius, height]
/** Pebble with outline R(a), its top on the plane pl(z). D: thickness below. The vein runs across at the side c. */
function pebble(B, R, pl, nu, seed, D, low) {
  const P = (a, q, y) => { const r = R(a) * q, z = cos(a) * r; return [sin(a) * r, pl(z) + y, z]; }, n = PEB.length - 1;
  skin(B, SKIN, nu, n, (u, v) => { const p = PEB[round(v * n)]; return P(u * TAU, p[0], p[1]); }, { wu: 1, flip: true, pl: 1, col: (u, v, p) => { const q = PEB[round(v * n)][0], k = .94 + .09 * noise(p[0] * .5 + seed, p[2] * .5), c = mix(STONE, GRAZE, sstep(.8, .97, q) * (v < .8 ? .85 : .35)); return [c[0] * k, c[1] * k, c[2] * k]; } });
  if (low) low(P);
  // the vein: a thin line, lies on the stone and goes over its edge
  const R0 = R(PI / 2), c0 = R0 * (.25 + .3 * ((seed * 7) % 1)) * (seed % 2 < 1 ? 1 : -1), dir = .5 * sin(seed * 3), hy = (x, z) => { const a = atan2(x, z), q = hypot(x, z) / R(a); if (q >= 1) return -.21; let i = 1; while (i < 6 && PEB[i][0] < q) i++; const s = PEB[i - 1], e = PEB[i]; return lerp(s[1], e[1], clamp((q - s[0]) / (e[0] - s[0]))); }, m = 26; B.use(S('plaster', VEIN, { jit: 0, raw: true })); let last = -1; for (let i = 0; i <= m; i++) { const t = (i / m * 2 - 1) * R0 * 1.15, x = c0 + dir * t + .16 * noise(t * .8, seed), z = t, a = atan2(x, z); if (hypot(x, z) > R(a) * .995) { last = -1; continue; } const w = .03 + .035 * abs(noise(t * .9 + 4, seed)), y = pl(z) + hy(x, z) + .007, b = B.k.n; B.v(x - w, y, z, 0, 1, 0, 0, t); B.v(x + w, y, z, 0, 1, 0, .1, t); if (last >= 0) { B.tri(last, b, last + 1); B.tri(last + 1, b, b + 1); } last = b; }
}
/** Round and calm; nothing hangs from it. The top stands still, the body below turns by itself towards whoever comes near. l: width, turn: with a moving body. */
export function calm(B, l, seed, turn, o = {}) {
  const O = outline({ w: l, len: l * .97, seed, sq: 2.15, tear: .3 }), D = o.deep || l * .27, lean = l * .13, nu = o.nu || 28; pebble(B, O, () => 0, nu, seed, D);
  B.surf(EDGE, nu, 1, (u, v) => { const a = u * TAU, q = O(a) * 1.002; return [sin(a) * q, -.235 + .05 * v, cos(a) * q]; }, { wrap: true });
  const drop = (k, L) => (u, v) => { const a = u * TAU, q = Math.pow(max(0, 1 - Math.pow(v, 2.2)), .6) * O(a) * .985 * k; return [sin(a) * q, -.3 - D * k * v, cos(a) * q + L * Math.pow(v, 1.3)]; };
  const body = (k, L) => skin(B, SKIN, o.nu ? 34 : 22, 8, drop(k, L), { wu: 1, flip: true, su: l * 2, sv: l, col: (u, v) => { const f = L ? sstep(.45, .95, cos(u * TAU)) * sstep(.12, .4, v) * sstep(.98, .7, v) : 0; return mix(mix(STONE, STONE2, v), '#5a5470', f * .75); } });
  if (turn) { body(.92, 0); B.mover(0, 0, 0, { type: 'face', speed: 1, within: 45, far: 150 }, () => body(.97, lean)); } else body(1, lean * .6);
  B.disc(0, 0, l / 2 * .97, 0); B.post(0, 0, l / 2 * .93, D * .7, -D * .7 - .1);
}
/** A pebble longer than wide that rises along +z. It stands still. */
export function tongue(B, st) {
  const L = st.len, W = st.w, R = outline({ w: W, len: L, seed: st.seed, sq: 2.25, tear: .3 }), pl = (z) => st.rise * z / L, nu = 32, D = 1.35; pebble(B, R, pl, nu, st.seed, D);
  B.surf(EDGE, nu, 1, (u, v) => { const a = u * TAU, r = R(a) * 1.002, z = cos(a) * r; return [sin(a) * r, pl(z) - .235 + .05 * v, z]; }, { wrap: true });
  skin(B, SKIN, nu, 8, (u, v) => { const a = u * TAU, r = R(a) * Math.pow(max(0, 1 - Math.pow(v, 2)), .6) * .985, z = cos(a) * r; return [sin(a) * r, pl(z) - .3 - D * v * (1 + .1 * sin(a)), z - .7 * v * v]; }, { wu: 1, flip: true, su: W * 3, sv: W, col: (u, v) => mix(STONE, STONE2, v) });
  walk(B, R, st, pl, 1.1);
}
/** A rib: grown, not built, like the horn of an old animal. line(t) -> [x, y, z, half width] is the flat part one walks on. Rings of growth run across it, bent; below hangs a deep keel, and at both ends it goes on into a long tip that curls down and away. */
export function ribStone(B, line, seed, side, n = 46) {
  const m0 = 16, EX = 15, N = n + m0 * 2, Q = [], end = (o) => { // a tip: turns further and further away from the way and down
    const a = line(o ? 0 : 1), b = line(o ? .02 : .98), d = V.norm(V.sub(a, b)), out = []; let h = atan2(d[0], d[2]), p = [a[0], a[1], a[2]], pit = o ? -.5 : -.25; const ds = EX / m0, sd = o ? -side : side; for (let k = 1; k <= m0; k++) { const t = k / m0; h += sd * (.03 + .16 * t); pit -= .07 + .07 * t; p = [p[0] + sin(h) * cos(pit) * ds, p[1] + sin(pit) * ds, p[2] + cos(h) * cos(pit) * ds]; out.push({ p, w: a[3] * (.78 * Math.pow(1 - t, 1.7) + .22 * Math.sqrt(1 - t)) * (1 - .12 * (t > 0)), tip: t }); } return out; };
  for (const q of end(1).reverse()) Q.push(q); for (let i = 0; i <= n; i++) { const p = line(i / n); Q.push({ p: [p[0], p[1], p[2]], w: p[3], tip: 0 }); } for (const q of end(0)) Q.push(q);
  let s = 0; for (let i = 0; i <= N; i++) { const a = Q[max(0, i - 1)].p, b = Q[min(N, i + 1)].p, l = hypot(b[0] - a[0], b[2] - a[2]) || 1; Q[i].x = [(b[2] - a[2]) / l, -(b[0] - a[0]) / l]; if (i) s += V.len(V.sub(Q[i].p, Q[i - 1].p)); Q[i].s = s; }
  const TOPC = rgb('#35303f'), RING = rgb('#17131f'), PALE = rgb('#77708c'), BONE = rgb('#a9a3b2'), A = rgb('#332c46'), C = rgb('#1a1528'), sec = [[0, 0], [.42, 0], [.76, 0], [.94, -.02], [1.01, -.1], [1.04, -.22], [.97, -.42], [.74, -.68], [.38, -.9], [0, -1]], half = sec.length - 1, K = half * 4;
  const ring = (d) => { const g = d * .34 + 1.1 * noise(d * .11, seed) + .3 * noise(d * .5, seed + 4), i = Math.floor(g), f = g - i, k = abs(Math.sin(i * 12.9 + seed * 3.1)); return Math.pow(abs(f * 2 - 1), 7) * (k < .3 ? .12 : k); }; // 1 in the groove
  skin(B, SKIN, K, N * 2, (u, v) => { const g = v * N, i = min(N - 1, Math.floor(g)), f = g - i, a = Q[i], b = Q[i + 1], w = lerp(a.w, b.w, f), p = [0, 1, 2].map((k) => lerp(a.p[k], b.p[k], f)), xx = lerp(a.x[0], b.x[0], f), xz = lerp(a.x[1], b.x[1], f), j = u * half * 2, sg = j <= half ? 1 : -1, e = j <= half ? j : half * 2 - j, e0 = min(half - 1, Math.floor(e)), c = sec[e0], d = sec[e0 + 1], q0 = lerp(c[0], d[0], e - e0), d0 = lerp(a.s, b.s, f);
    const gr = ring(d0 + q0 * q0 * 1.9 + .25 * noise(d0 * .6, q0 * 2 + (u < .5 ? 3 : 8))), side0 = sstep(2.6, 4, e), k = 1 - .06 * gr * side0, belly = .3 * min(1, w) + w * (.95 + .22 * sin(d0 * .3 + seed)); return [p[0] + xx * q0 * w * sg * k, p[1] + lerp(c[1], d[1], e - e0) * belly * k, p[2] + xz * q0 * w * sg * k]; },
  { wu: 1, flip: true, su: 16, sv: s, col: (u, v, p) => { const g = v * N, i = min(N - 1, Math.floor(g)), f = g - i, d0 = lerp(Q[i].s, Q[i + 1].s, f), tip = lerp(Q[i].tip, Q[i + 1].tip, f), e = min(u, 1 - u) * half * 2, q0 = min(1, e / 4), gr = ring(d0 + q0 * q0 * 1.9 + .25 * noise(d0 * .6, q0 * 2 + (u < .5 ? 3 : 8))); let c = e < 4.6 ? mix(TOPC, PALE, sstep(2, 4, e) * .8) : mix(A, C, sstep(4.6, half, e)); c = mix(c, RING, gr * (e < 3 ? .8 : .85)); c = mix(c, BONE, sstep(.12, .95, tip) * (1 - .4 * gr)); const k = .95 + .1 * noise(p[0] * .6 + seed, p[2] * .6); return [c[0] * k, c[1] * k, c[2] * k]; } });
  const M = round(V.len(V.sub(line(1), line(0))) / .8); for (let i = 0; i < M; i++) { const a = line(i / M), b = line((i + 1) / M), c = line((i + .5) / M), yaw = atan2(b[0] - a[0], b[2] - a[2]), L = hypot(b[0] - a[0], b[2] - a[2]); B.floor(c[0], c[2], c[3] * 2 + .06, L + .16, a[1], { y1: b[1], yaw }); if (i % 2 === 0) B.block(c[0], c[2], c[3] * 2 - .3, L * 2, .9, min(a[1], b[1]) - 1, yaw); }
}
export { S, mix };
