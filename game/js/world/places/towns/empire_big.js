// Tumbledown, what the giants left: the lent hand, the throne, the long table, the stairs, the bath, the front door with its keyhole. Quiet, pale and very large. Every form also draws itself coarsely for the far view.
import { S, TAU, PI, sin, cos, abs, min, max, hypot, round, lerp, clamp, noise, P, W, D, K, ST, BIG, CL, old, pl, guard } from './empire_parts.js';

/** Body of soft cross sections. at(v) -> [x, y, z, rx, rz]; p: 2 is an ellipse, 4 a soft box. */
export function loft(B, s, nu, nv, at, o = {}) { const p = o.p || 2; B.surf(s, nu, nv, (u, v) => { const [x, y, z, rx, rz] = at(v), a = u * TAU, sx = sin(a), cz = cos(a), k = p === 2 ? 1 : (abs(sx) ** p + abs(cz) ** p) ** (-1 / p), q = o.dent ? o.dent(u, v) : 1; return [x + sx * rx * k * q, y, z + cz * rz * k * q]; }, { wrap: true, su: o.su || 40, sv: o.sv || 20, ...o.o }); }
/** A block with soft edges that lies on y. */
export const slabBox = (B, s, x, y, z, w, h, d, o = {}) => B.box(s, x, y, z, w, h, d, { bev: B.o.far ? 0 : o.bev ?? min(.35, h * .2, w * .2, d * .2), ...o });
export const brass = (B, s, x, y, z, r, t, n = 40) => W.hoop(B, s, x, y, z, r, t, B.o.far ? 16 : n);

// ---- the hand that was held out -----------------------------------------------------------------------------------------
export const HAND = { x: 0, z: -4, y: 15, f: [[-5.5, 11.2, -.07], [-1.85, 14.6, -.02], [1.85, 13.8, .03], [5.5, 10, .08]] };
/** Middle and thickness of finger i, t from 0 (knuckle) to 1 (tip). */
export function finger(i, t) { const [x, l, f] = HAND.f[i], y = t * l; return [x + f * y * (1 + t * .5), HAND.y - .6 + y - max(0, t - .6) * .6, -.1 - .3 * t + 3.4 * max(0, t - .45) ** 2 * (1 + (i % 2) * .4), 1.98 * (1 - .2 * t) * (1 + .05 * cos(t * TAU * 1.5) - .025) * (t > .9 ? Math.sqrt(max(.0, 1 - ((t - .9) / .101) ** 2)) * .82 + .18 : 1)]; }
export function hand(B) { const far = B.o.far, s = ST.smooth, n = far ? 10 : 30;
  B.at(HAND.x, 0, HAND.z, 0, () => { old(B, 28, () => {
    loft(B, s, far ? 14 : 48, far ? 8 : 26, (v) => { const y = lerp(-1.5, HAND.y + .9, v), t = clamp(y / HAND.y), w = lerp(5.1, 7.5, Math.pow(clamp(t * 1.25), .8)); return [0, y, 0, v > .97 ? w * .9 : w, lerp(2.9, 1.95, t) * (v > .97 ? .8 : 1)]; }, { p: 2.7, dent: far ? 0 : (u, v) => { const f = max(0, cos(u * TAU)); return 1 - .13 * f * f * sin(clamp(v * 1.1 - .1) * PI) + .012 * sin(v * 40) * f * (v > .3 && v < .8 ? 1 : 0); } });
    for (let i = 0; i < 4; i++) { B.surf(s, far ? 8 : 22, far ? 6 : 22, (u, v) => { const [x, y, z, r] = finger(i, v), a = u * TAU; return [x + sin(a) * r, y, z + cos(a) * r]; }, { wrap: true, su: 12, sv: 14 }); if (!far) { const [x, y, z, r] = finger(i, .84); B.surf(ST.pale, 6, 6, (u, v) => { const a = PI + (u - .5) * 1.25, k = r * (1.0 + .05 * sin(u * PI) * sin(v * PI)) + .05; return [x + sin(a) * k, y - 1 + v * 2.1 - .5 * abs(u - .5) ** 2 * 2, z - .1 + cos(a) * k]; }, { both: true }); } }
    const T = [[6.2, 4.6, .2], [8.4, 7.4, .9], [10, 10, 1.5], [10.7, 12.6, 1.8], [10.8, 14.6, 1.7]]; loft(B, s, far ? 8 : 24, far ? 6 : 20, (v) => { const q = v * 3.999, i = Math.floor(q), f = q - i, a = T[i], b = T[i + 1], r = lerp(2.75, 1.8, v) * (v > .85 ? Math.sqrt(max(.03, 1 - ((v - .85) / .152) ** 2)) : 1); return [lerp(a[0], b[0], f), lerp(a[1], b[1], f), lerp(a[2], b[2], f), r, r]; });
  }, { foot: '#7f8a50', fh: 5, blot: .12 });
    const [x, y, z, r] = finger(2, .34); B.at(x, y, z, 0, () => { B.lathe(BIG.brass, 0, 0, 0, [[r * 1.02, -.75], [r * 1.12, -.7], [r * 1.14, 0], [r * 1.12, .7], [r * 1.02, .75]], far ? 10 : 30); if (!far) for (const q of [-.5, .5]) brass(B, BIG.brass, 0, q, 0, 0, .01, 3); });
    if (!far) { B.block(0, 0, 13.4, 4.8, 15.4); HAND.f.forEach((f, i) => { for (const t of [.1, .4, .7]) { const p = finger(i, t); B.post(p[0], p[2], p[3], 5, p[1] - 1); } }); for (const p of [[8, 6.5, 1.8], [10.2, 10, 1.9]]) B.post(p[0], p[2], 2.2, 4.2, p[1] - 1.4); }
  }); }

// ---- the throne ---------------------------------------------------------------------------------------------------------------
export const THR = { x: -88, z: -62, yaw: .95, w: 36, d: 30, seat: 13, cush: 14.25, back: 46 };
/** Local frame of the throne: +z looks over the town. */
export const atThrone = (B, fn) => B.at(THR.x, 0, THR.z, THR.yaw, fn);
export function throne(B) { const far = B.o.far, { w, d, seat, back } = THR, b = far ? 0 : .5; atThrone(B, () => {
  old(B, back, () => {
    for (const q of [-1, 1]) { slabBox(B, ST.pale, q * (w / 2 - 2.6), -1, d / 2 - 2.8, 5.4, seat - 1.5, 5.4, { bev: b }); slabBox(B, ST.pale, q * (w / 2 - 2.6), -1, d / 2 - 2.8, 6.4, 2.4, 6.4, { bev: b }); slabBox(B, ST.pale, q * (w / 2 - 2.6), -1, -d / 2 + 1.2, 5.6, back - 4, 5.4, { bev: b });
      slabBox(B, ST.pale, q * (w / 2 - 2.2), seat - 1, d / 2 - 2.4, 3.6, 7, 3.6, { bev: b }); slabBox(B, ST.pale, q * (w / 2 - 2.2), seat + 5.6, 1, 5, 2, d - 1.5, { bev: b }); B.at(q * (w / 2 - 2.2), seat + 6.6, d / 2 + .4, 0, () => B.at(0, 0, 0, PI / 2, () => B.lathe(ST.pale, 0, -2.5, 0, [[0, 0], [1.7, 0], [1.9, .3], [1.9, 4.7], [1.7, 5], [0, 5]], far ? 8 : 24), 1, 0, PI / 2)); }
    slabBox(B, ST.pale, 0, seat - 3, 0, w - 1, 3, d, { bev: b }); if (!far) for (let i = 0; i < 9; i++) slabBox(B, ST.relief, -14 + i * 3.5, seat - 2.4, d / 2 + .05, 2.7, 1.7, .3);
    slabBox(B, ST.smooth, 0, seat - 2, -d / 2 - .4, w - 9, back - seat - 1.2, 2.6, { bev: b });
    // the crest: a low wave, worn like a pillow
    B.surf(ST.pale, far ? 10 : 36, 3, (u, v) => { const x = (u - .5) * (w + 2.4), y = back - 4.4 + 6.4 * cos((u - .5) * PI * .82) ** 1.4 - .3 * noise(x * .5, 3); return [x, [back - 6, y, y, back - 6][v * 3 + .01 | 0], -d / 2 + [3, 2.6, -2.2, -2.6][v * 3 + .01 | 0]]; }, { both: true, wrap: false, nrm: undefined }); for (const q of [-1, 1]) B.surf(ST.pale, 1, 1, (u, v) => [q * (w / 2 + 1.2), back - 6 + v * 3.3, -d / 2 + lerp(-2.6, 3, u)], { both: true });
  }, { fh: 9 });
  // the great ring: gold gone soft, still the first thing the sun finds
  B.at(0, 33.2, -d / 2 + 1.25, 0, () => { brass(B, BIG.brass, 0, 0, 0, 6.6, 1.1, 56); if (!far) { brass(B, ST.relief, 0, 0, -.2, 8.6, .45, 56); for (let i = 0; i < 12; i++) { const a = TAU * i / 12; B.ball(BIG.brass, sin(a) * 8.6, cos(a) * 8.6 - .5, -.1, .5, 10, { sz: .5 }); } } });
  cushion(B, 0, seat, .6, 27.4, 24, THR.cush - seat, BIG.velvet); if (far) return;
  B.at(0, seat, -d / 2 + 2, 0, () => cushionBack(B));
  for (const q of [-1, 1]) { B.block(q * (w / 2 - 2.6), d / 2 - 2.8, 6, 6, seat - 2.5); B.block(q * (w / 2 - 2.6), -d / 2 + 1.2, 5.6, 5.4, back); B.block(q * (w / 2 - 2.2), 1, 5, d - 1.5, 7.6, seat); B.floor(q * (w / 2 - 2.2), 1, 5, d - 1.5, seat + 7.6); }
  B.block(0, -d / 2 - .4, w - 9, 2.6, back - 6, seat - 2); B.block(0, 0, w - 1, d, 2.8, seat - 3); B.floor(0, 0, w - 1, d, seat);
  const c = 13.7; B.floor(0, .6, 25.6, 22.2, THR.cush); B.block(0, .6, 26.4, 23, THR.cush - seat - .1, seat); void c;
}); }
/** Cushion: full in the middle, a cord along the seam, a button now and then. */
export function cushion(B, x, y, z, w, d, h, s, o = {}) { const n = B.o.far ? 8 : 26, H = (u, v) => { const a = abs(u * 2 - 1), b = abs(v * 2 - 1); return h * Math.pow(max(0, 1 - a ** 9), .5) * Math.pow(max(0, 1 - b ** 9), .5); }; B.surf(s, n, n, (u, v) => { const pu = .04 * sin(u * PI * 2), pv = .04 * sin(v * PI * 2); return [x + (u - .5 - pu * .2) * w * (1 - .02 * cos((v - .5) * PI)), y + H(u, v), z + (.5 - v + pv * .2) * d]; }, { su: w, sv: d, tint: (u, v) => .84 + .2 * noise(u * 5, v * 5) + .1 * H(u, v) / h, ...o }); if (!B.o.far) { const Q = []; for (let i = 0; i <= 48; i++) { const a = i / 48 * TAU, k = (abs(sin(a)) ** 9 + abs(cos(a)) ** 9) ** (-1 / 9); Q.push([x + sin(a) * k * w * .5, y + .12, z + cos(a) * k * d * .5]); } B.tube(BIG.brass, Q, .2, 6, { closed: true }); for (const a of [-1, 1]) for (const b of [-1, 1]) B.at(x + a * w * .5, y + .2, z + b * d * .5, 0, () => { B.ball(BIG.brass, 0, -.3, 0, .5, 10); B.lathe(BIG.linen, 0, -1.8, 0, [[.62, 0], [.3, 1.3], [.2, 1.6]], 12, { flute: (q) => 1 + .1 * sin(q * 9) }); }); } }
function cushionBack(B) { B.surf(BIG.velvet, 24, 16, (u, v) => { const a = abs(u * 2 - 1), b = abs(v * 2 - 1), e = Math.sqrt(max(0, 1 - a ** 8)) * Math.sqrt(max(0, 1 - b ** 8)); return [(u - .5) * 25, 1 + v * 9.6, -.6 + 1.3 * e - .5 * Math.exp(-(((u * 4) % 1 - .5) ** 2 + ((v * 3) % 1 - .5) ** 2) * 40)]; }, { su: 25, sv: 15, tint: (u, v) => .82 + .22 * v }); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) B.ball(BIG.brass, -12.5 + (i + .5) * 6.25, 1 + (j + .5) * 3.2 - .35, .25, .35, 10, { sz: .5 }); B.tube(BIG.brass, [[-12.6, 1, 0], [-12.6, 10.6, 0], [12.6, 10.6, 0], [12.6, 1, 0]], .2, 6); }

// ---- the long table -------------------------------------------------------------------------------------------------------------
export const TAB = { x: 84, z: 28.4, yaw: -.35, L: 78, w: 27, y: 9, t: 1.2 };
/** Local frame of the table: x runs along it (outwards), z to the south, y 0 is the ground. */
export const atTable = (B, fn) => B.at(TAB.x, 0, TAB.z, TAB.yaw, fn);
export function table(B) { const far = B.o.far, { L, w, y, t } = TAB; atTable(B, () => { old(B, y, () => {
  const n = 6; for (let i = 0; i < n; i++) { B.shade = [1, .93, 1.04, .96, 1.02, .9][i]; const z = -w / 2 + w * (i + .5) / n, l = L + [0, .8, -.6, .5, -.3, .6][i]; slabBox(B, i % 2 ? BIG.top : BIG.top2, 0, y - t, z, l, t, w / n - .04, { bev: far ? 0 : .22 }); } B.shade = 1;
  for (const e of [-1, 1]) { slabBox(B, BIG.oak2, e * (L / 2 - 5), y - t - 1.5, 0, 2, 1.5, w - 3); for (const q of [-1, 1]) B.at(e * (L / 2 - 5), 0, q * (w / 2 - 3.2), 0, () => B.lathe(BIG.oak2, 0, -.6, 0, [[1.7, 0], [2, .8], [1.8, 1.7], [1.1, 2.2], [1.5, 3], [1.75, 4.2], [1.3, 5.4], [1.1, 5.9], [1.7, 6.3], [1.7, y - t - .8]], far ? 8 : 22)); }
  for (const q of [-1, 1]) slabBox(B, BIG.oak, 0, y - t - 2, q * (w / 2 - 1.6), L - 10, 2, .8);
}, { fh: 3, f: .3, x: { top: ['#efe6cf', .1] } });
  if (far) return; for (const e of [-1, 1]) for (const q of [-1, 1]) B.post(e * (L / 2 - 5), q * (w / 2 - 3.2), 1.9, y - t); B.block(0, 0, L, w, t - .05, y - t); B.floor(0, 0, L, w, y);
}); }
export const clothY = 9.08;

// ---- the stairs ------------------------------------------------------------------------------------------------------------------
export const STR = { x0: 3, x1: 57, z0: -51, dz: 11.6, h: 3.8, n: 5 };
export const stepY = (i) => (i + 1) * STR.h, stepZ = (i) => STR.z0 - i * STR.dz;
/** Giants' stairs: five steps, each as high as a house. Broken at the east end, where the ivy is. */
export function stairway(B) { const far = B.o.far, { x0, x1, dz, h, n } = STR, w = x1 - x0; old(B, 9, () => { for (let i = 0; i < n; i++) { const z = stepZ(i), y = stepY(i), D0 = (n - i) * dz, m = far ? 1 : 6; for (let k = 0; k < m; k++) { const xa = lerp(x0, x1, k / m), xb = lerp(x0, x1, (k + 1) / m) - (k === m - 1 ? [0, 1.6, .4, 2.2, .8][i] : 0); B.shade = far ? 1 : .94 + .1 * noise(k * 2.3, i * 1.7); slabBox(B, k % 2 ? ST.pale : ST.cool, (xa + xb) / 2, y - h - (i ? .3 : 1), z - dz / 2 + .2, xb - xa - .05, h + (i ? .3 : 1), dz + .4, { bev: far ? 0 : .28 }); } B.shade = 1; if (!far) { slabBox(B, ST.warm, (x0 + x1) / 2, y - .55, z + .45, w - 2.6, .5, .5); B.block((x0 + x1) / 2, z - D0 / 2, w, D0, h, y - h); B.floor((x0 + x1) / 2, z - dz / 2, w, dz, y); } } }, { fh: 4, blot: .12 }); if (far) return; }

// ---- the bath -----------------------------------------------------------------------------------------------------------------------
export const TUB = { x: 99, z: -75, yaw: -.93, a: 20, b: 12.5, rim: 4.4, water: 3.35, floor: 2.95 };
/** Local frame of the bath: +z points back to the town square, x along the tub. */
export const atTub = (B, fn) => B.at(TUB.x, 0, TUB.z, TUB.yaw, fn);
export const oval = (a, r = 0) => { const p = 2.6, s = sin(a), c = cos(a), k = (abs(s) ** p + abs(c) ** p) ** (-1 / p); return [s * k * (TUB.a + r), c * k * (TUB.b + r)]; };
export function bath(B) { const far = B.o.far, n = far ? 20 : 72, { rim } = TUB, E = BIG.china; atTub(B, () => {
  old(B, 5, () => { const pr = [[-1.6, .2], [-1.1, .9], [.1, 2.4], [.5, 3.4], [.6, rim - .5], [1.35, rim - .42], [1.5, rim - .15], [1.3, rim], [-1.4, rim], [-1.6, rim - .2], [-1.9, 2.4], [-3, 1.9]], m = pr.length - 1; B.surf(E, n, m, (u, v) => { const [r, y] = pr[round(v * m)], q = oval(u * TAU, r); return [q[0], y, q[1]]; }, { wrap: true, su: 100, sv: 12 }); }, { f: .2, fh: 1.6 });
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) { B.at(sx * 14, 0, sz * 8, Math.atan2(sx, sz), () => { B.lathe(BIG.brass, 0, -.2, 0, [[1.9, 0], [1.6, .5], [1, 1], [1.3, 2]], far ? 6 : 14); if (!far) for (let i = -1; i < 2; i++) B.ball(BIG.brass, i * 1.1, -.4, 1.5, .8, 8, { sz: 1.4 }); }); }
  B.at(0, 0, 0, 0, () => { const s = far ? S('ice', '#8fd0cc') : W.LIQ(0, '#6fc7c4'); B.surf(s, n, 8, (u, v) => { const q = oval(u * TAU, -1.75); return [q[0] * v, TUB.water, q[1] * v]; }, { wrap: true, nrm: () => [0, 1, 0], flip: true, su: 60, sv: 12 }); });
  // the tap on the far side; it still runs, a little
  B.at(-6, 0, -TUB.b - 1.4, 0, () => { const s = BIG.brass; for (const q of [-1, 1]) { B.cyl(s, q * 4.2, 0, 0, 1, .9, 9, far ? 6 : 16); if (!far) { B.at(q * 4.2, 9.6, 0, q * .4, () => { B.ball(s, 0, -.6, 0, 1, 14); for (let i = 0; i < 4; i++) B.at(0, .4, 0, i * PI / 2, () => { B.beam(s, [0, 0, 0], [0, 0, 2.1], .5); B.ball(q > 0 ? BIG.blue : BIG.rose, 0, -.45, 2.3, .5, 10); }); }); } } B.tube(s, [[-4.2, 7, 0], [0, 7, 0], [4.2, 7, 0]], .7, far ? 5 : 12); B.tube(s, [[0, 7, 0], [0, 10.6, .3], [0, 12.4, 2], [0, 12.2, 4.4], [0, 10.4, 5.4]], (t) => 1.05 - .2 * t, far ? 6 : 16); if (!far) { B.surf(W.LIQ(2, '#a6e4e0'), 8, 8, (u, v) => { const r = .42 * (1 + .25 * sin(v * 9)); return [sin(u * TAU) * r, 10.4 - v * 7.1, 5.4 + cos(u * TAU) * r]; }, { wrap: true, su: 3, sv: 7 }); for (const q of [-4.2, 4.2]) B.post(q, 0, 1.1, 10); } });
  if (far) return; const q0 = 64; for (let i = 0; i < q0; i++) { const a = TAU * (i + .5) / q0, p = oval(a, 0), b = oval(a + .05, 0), yaw = Math.atan2(b[0] - p[0], b[1] - p[1]); if (!(BATHGAP(a))) { B.block(p[0], p[1], 2.9, 2.9, rim - .1, 0, yaw); } B.floor(p[0], p[1], 3, 2.95, rim, { yaw }); } B.floor(0, 0, 23, 19, TUB.floor); B.floor(0, 0, 33, 9, TUB.floor);
}); }
export const BATHGAP = () => 0;

// ---- the front door ---------------------------------------------------------------------------------------------------------------------
export const DOOR = { x: 0, z: 118, yaw: -.35, w: 48, h: 34 };
export const atDoor = (B, fn) => B.at(DOOR.x, 0, DOOR.z, DOOR.yaw, fn);
/** Half width of the keyhole at height y. */
export const holeAt = (y) => (y < 5.2 ? lerp(3.7, 2.3, y / 5.2) : y < 11.6 ? Math.sqrt(max(0, 3.35 ** 2 - (y - 8.25) ** 2)) : 0);
/** The giants' own front door. It has sunk into the ground until its keyhole became a gate. */
export function door(B) { const far = B.o.far, { w, h } = DOOR, T = 2.6; atDoor(B, () => { old(B, h, () => {
  const hole = [], N = far ? 6 : 22; for (let i = 0; i <= N; i++) { const a = -2.38 + 4.76 * i / N; hole.push([-sin(a) * 3.35 * -1, 8.25 + cos(a) * 3.35]); } const H = [[-3.7, -1], ...hole, [3.7, -1]].map((p) => p); const left = H[1][0] < 0 ? H : H.reverse(); const out = [[-w / 2, -1], ...left.map((p) => p), [w / 2, -1], [w / 2, h - 5], [w / 4, h - 1], [0, h + .4], [-w / 4, h - 1], [-w / 2, h - 5]]; for (const [z0, sg] of [[-T / 2, 1]]) B.at(0, 0, z0, 0, () => B.slab(BIG.oak2, out, T)); void 0;
  for (let i = 0; i < 8; i++) { const x = -w / 2 + w * (i + .5) / 8, e = h - 1 - (abs(x) > w / 4 ? (abs(x) - w / 4) / (w / 4) * 4 : -1.2 + abs(x) / (w / 4) * 1.4); for (const z of [-T / 2 - .12, T / 2 + .12]) { if (abs(x) < 7) slabBox(B, i % 2 ? BIG.oak : BIG.oak2, x, 14, z, w / 8 - .12, e - 14, .5); else slabBox(B, i % 2 ? BIG.oak : BIG.oak2, x, -1, z, w / 8 - .12, e + 1, .5); } }
  for (const y of [20.5, 28]) for (const z of [-T / 2 - .5, T / 2 + .5]) { slabBox(B, BIG.iron, -2, y, z, w - 5, 1.7, .5); if (!far) for (let i = 0; i < 9; i++) B.ball(BIG.iron, -w / 2 + 3.5 + i * 4.8, y + .35, z + Math.sign(z) * .1, .55, 8, { sz: .6 }); }
}, { fh: 6 });
  // lock plate of worn brass with the hole in it
  for (const z of [-1, 1]) B.at(0, 0, z * (T / 2 + .25), z < 0 ? PI : 0, () => { const seg = far ? 8 : 40, R = (a) => 6.4 + .4 * cos(a * 4); const F = (u, v) => { const a = (u - .5) * 5.05, r = R(a), ox = sin(a) * r, oy = 8.6 + cos(a) * r; const q = clamp((abs(a) - 2.2) / .325), ix = q > 0 ? Math.sign(a) * lerp(sin(2.2) * 3.35, 3.7, q) : sin(a) * 3.35, iy = q > 0 ? lerp(8.25 + cos(2.2) * 3.35, 0, q) : 8.25 + cos(a) * 3.35; const X = q > 0 ? Math.sign(a) * lerp(abs(ox), 5.6, q) : ox, Y = q > 0 ? lerp(oy, 0, q) : oy; return [lerp(ix, X, v), lerp(iy, Y, v), .55 - .18 * (v > .9 ? 1 : 0)]; }; B.surf(BIG.brass, seg, 4, F, { both: true, su: 30, sv: 4 }); if (!far) for (const a of [-1.9, -.65, .65, 1.9]) B.at(sin(a) * 5.4, 8.6 + cos(a) * 5.4, .5, 0, () => { B.ball(BIG.brass, 0, -.5, 0, .5, 10, { sz: .5 }); }); });
  // frame, sunk askew, and the ring to knock with
  B.at(0, 0, 0, 0, () => { for (const q of [-1, 1]) { slabBox(B, ST.pale, q * (w / 2 + 2.4), -1.5, 0, 5, h + 1.5, 5, { bev: far ? 0 : .5 }); slabBox(B, ST.relief, q * (w / 2 + 2.4), h - 1, 0, 6, 2.2, 6); if (!far) B.block(q * (w / 2 + 2.4), 0, 5, 5, h); } }); B.at(-12.5, 17.5, T / 2 + 1, 0, () => { B.ball(BIG.iron, 0, -1, -.2, 1.1, 12, { sz: .6 }); brass(B, BIG.iron, 0, -3.3, .3, 3, .42, 32); });
  if (far) return; for (const q of [-1, 1]) { for (let i = 0; i < 3; i++) B.block(q * lerp(3.6, w / 2, (i + .5) / 3), 0, (w / 2 - 3.6) / 3 + .02, T + .8, h - 4); } B.block(0, 0, 8, T + .6, 20, 11.6);
}); }

// ---- scissors for a gate, books, the boot: middle-sized things ----------------------------------------------------------------------------------
export function scissors(B, x, z, yaw, h = 24) { const far = B.o.far, a = .3; B.at(x, -1, z, yaw, () => { old(B, h, () => { for (const q of [-1, 1]) B.at(0, 0, q * .35, 0, () => { const px = q * sin(a) * h * .56, tx = -q * sin(a) * h * .34; B.surf(BIG.iron, far ? 2 : 6, far ? 4 : 14, (u, v) => { const y = v * h * .56, cx = lerp(px, 0, v), wd = lerp(.25, 2.1, Math.sqrt(v)); return [cx + (u - .5) * wd, y, (.35 - abs(u - .5) * .6) * q]; }, { both: true, su: 2, sv: 14 }); B.beam(BIG.iron, [0, h * .54, 0], [tx * .8, h * .74, 0], 1.5, .7); B.at(tx * 1.25, h * .87, 0, 0, () => { const Q = []; const n = far ? 10 : 30; for (let i = 0; i < n; i++) { const t = TAU * i / n; Q.push([sin(t) * 2.5, cos(t) * 3.3, 0]); } B.tube(q > 0 ? BIG.rose : BIG.blue, Q, .62, far ? 5 : 10, { closed: true }); }); if (!far) for (const y of [0, 4, 8]) B.post(lerp(px, 0, y / (h * .56)), 0, .8, 4.4, y); }); B.ball(BIG.brass, 0, h * .56 - .9, 0, .9, 14, { sz: 1.3 }); }, { fh: 5, foot: '#8a6a4c' }); }); }
/** A shut book lying down, its back towards -x. */
export function book(B, x, y, z, w, h, d, c, yaw = 0, o = {}) { const cv = S('cloth', c, { scale: 2.4, jit: .03 }), pg = pl('#e6dabb', { scale: 1 }); B.at(x, y, z, yaw, () => { slabBox(B, cv, 0, 0, 0, w, .22, d, { bev: .05 }); slabBox(B, cv, 0, h - .22, 0, w, .22, d, { bev: .05 }); B.box(pg, .12, .2, 0, w - .5, h - .4, d - .5); if (!B.o.far) { B.surf(cv, 8, 5, (u, v) => { const a = (v - .5) * PI; return [-w / 2 + .1 - .42 * cos(a), h / 2 + sin(a) * h * .5, (u - .5) * d]; }, { both: true, su: d, sv: h }); for (const q of [-.32, -.1, .24]) B.box(BIG.brass, -w / 2 - .3, .12, q * d, .1, h - .24, .24, { bev: .02 }); B.detail(1, () => { for (let i = 1; i < 5; i++) for (const e of [-1, 1]) { B.box(pl('#cdbf9b'), .12, .2 + (h - .4) * i / 5, e * (d / 2 - .25), w - .5, .03, .02); } for (let i = 1; i < 5; i++) B.box(pl('#cdbf9b'), w / 2 - .13, .2 + (h - .4) * i / 5, 0, .02, .03, d - .5); }); } else B.box(cv, -w / 2, 0, 0, .3, h, d); if (!B.o.far && o.solid !== 0) B.block(0, 0, w, d, h - .02); }); }
