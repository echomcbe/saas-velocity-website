// People came to Lanternport from everywhere and brought the house they knew. The harbour made them build it narrow, with a floor over the street, a lamp on a rod and one of the four colours of the town.
// sand (dunes), frost (ice), grove (woods), marsh (swamp), crag (cliffs): added to FORM of lanternport_parts.js, called the same way.
import { S } from '../kit/layers.js';
import { TAU, PI, sin, cos, abs, min, max, lerp, clamp, noise } from '../kit/mesh.js';
import * as P from '../kit/parts.js';
import * as D from '../kit/deco_a.js';
import * as W from '../kit/village.js';
import * as L from './lanternport_parts.js';
const { FORM, LAMPS, hang, pl, pk, wd, cl, paper, glass, sheet } = L;
const base = (o, h) => ({ w: o.w, d: o.d, h, floors: o.f || 2, front: o.front || ['dw', 'ww', 'ww'], back: o.back || ['.w', 'w.', '.w'], side: o.side || ['.', 'w', '.'], win: o.win, door: o.door, room: o.room, shutters: o.shutters, flowers: o.flowers });
const rod = (B, k, x, y, z, l, kind, c, s = 1.4) => { B.tube(k.beam, [[x, y - .5, z - .1], [x, y + .5, z + l * .35], [x, y + .75, z + l * .8], [x, y + .6, z + l]], .055, 5); const q = hang(B, kind, x, y + .2, z + l, s, c); B.lamp(x, y, z + l + .1, q, 11, .8); };

/** From the dunes: thick clay with soft shoulders, a sail for shade on the roof and a scoop that swallows the sea wind. */
FORM.sand = (B, k, o) => {
  const r = P.house(B, k, { ...base(o, 2.9), corner: 'round', roof: { type: 'none', H: .8 } }), w = r.W, d = r.D, y = r.y, i = o.i;
  B.box(k.wall, 0, y - .05, 0, w + .1, .2, d + .1, { bev: .06 });
  for (const q of [-1, 1]) { B.box(k.wall, 0, y, q * (d / 2 - .14), w + .16, .62, .3, { bev: .12 }); B.box(k.wall, q * (w / 2 - .14), y, 0, .3, .62, d, { bev: .12 }); for (const e of [-1, 1]) B.box(k.wall, q * (w / 2 - .32), y + .1, e * (d / 2 - .32), .72, 1.05, .72, { bev: .2, top: .72 }); }
  B.block(0, 0, w, d, y + .6);
  B.detail(1, () => { for (let j = 0; j < 5; j++) B.cyl(k.beam, lerp(-w * .4, w * .4, j / 4), y - .55, d / 2 - .2, .075, .075, .62, 6, { pitch: PI / 2 }); });
  const sx = i % 2 ? -1 : 1; B.at(sx * w * .24, y + .1, -d * .22, .5 * sx, () => { const R = (t) => .55 + .75 * t ** 2.4; B.surf(k.wall2, 14, 10, (u, v) => { const a = u * TAU, q = R(v), b = v * v * 1.15; return [sin(a) * q * .8, v * 3.1 + cos(b) * 0 + sin(b) * -cos(a) * q, cos(a) * q * cos(b) + v * v * 1.1]; }, { both: true, su: 4, sv: 3 }); W.hoop(B, k.trim, 0, .35, .02, .6, .1, 14, { flat: 1 }); });
  const cc = cl(['#f3e3c0', '#e8a35c', '#3f8f92'][i % 3]), c2 = cl(['#c04438', '#4a5a9a', '#f3e3c0'][i % 3]), X = -sx * w * .22, C = [[X - w * .24, d * .36], [X + w * .24, d * .36], [X + w * .24, -d * .18], [X - w * .24, -d * .18]]; C.forEach(([a, b], j) => B.beam(k.beam, [a, y, b], [a, y + (j < 2 ? 2 : 2.6), b], .09));
  for (let j = 0; j < 4; j++) B.surf(j % 2 ? c2 : cc, 3, 5, (u, v) => { const t = (j + u) / 4; return [lerp(X - w * .27, X + w * .27, t), y + 1.95 + .62 * v - .28 * sin(v * PI) - .1 * sin(t * PI), lerp(d * .42, -d * .24, v)]; }, { both: true, su: 1, sv: 3, swayf: (u, v) => .15 * sin(v * PI) });
  hang(B, 5, X, y + 1.6, d * .1, 1.2, i); B.lamp(X, y + 1.4, d * .2, LAMPS[i % 6], 9, .7); rod(B, k, -sx * w * .3, y - .2, d / 2, 1.5, 0, i); return { ...r, H: .8 };
};
/** From the ice: thick lids over every edge, white as at home though it never snows here, rails of old sledges at the gables, glass icicles. */
FORM.frost = (B, k, o) => {
  const H1 = o.H || o.w * .5, r = P.house(B, k, { ...base(o, 2.85), corner: 'post', roof: { type: 'none', H: H1 } }), X = r.W / 2 + .5, Z = r.D / 2, SN = S('plaster', '#e4ecec', { scale: 1.2, jit: .02 }), y = r.y, i = o.i;
  B.at(0, y, 0, 0, () => {
    const pf = (u, v) => { const a = lerp(-1, 1, u), t = abs(a); return [a * X, H1 * (1 - t ** 1.55) - .1 + .06 * noise(a * 3 + i, v * 5) + (t > .93 ? -.1 : 0), lerp(Z + .75, -Z - .4, v)]; }; sheet(B, k, 16, 7, pf, { s: SN, th: .42, lip: SN, su: r.W * 1.3, sv: r.D });
    for (const q of [-1, 1]) for (const [z, a] of [[Z, 0], [-Z, PI]]) if (q > 0) B.at(0, 0, z, a, () => B.slab(k.gable, [[-r.W / 2, -.02], [r.W / 2, -.02], ...Array.from({ length: 9 }, (_, j) => { const t = 1 - j / 4; return [t * r.W / 2, H1 * (1 - abs(t * .92) ** 1.55) - .36]; }).filter((p) => p[1] > 0)], .1, { back: false }));
    for (const q of [-1, 1]) { const P0 = Array.from({ length: 12 }, (_, j) => { const t = j / 11; return [q * lerp(X + .15, -.55, t), H1 * (1 - abs(lerp(1.02, -.12, t)) ** 1.55) + .02 + .5 * max(0, t - .72) ** 1.2 * 3, Z + .82]; }); B.tube(k.beam, P0, .075, 6); W.hoop(B, k.beam, q * -.62, H1 + .82, Z + .82, .2, .06, 12); }
    B.at(0, H1 * .42, Z + .1, 0, () => { W.hoop(B, k.trim, 0, 0, .02, .5, .07, 18); B.surf(k.glass, 12, 1, (u, v) => [cos(u * TAU) * .46 * v, sin(u * TAU) * .46 * v, .02], { nrm: () => [0, 0, 1], su: 1, sv: 1 }); });
    B.detail(1, () => { for (const q of [-1, 1]) for (let j = 0; j < 9; j++) { const l = .22 + .3 * ((j * 5 + i) % 4) / 3; B.cyl(glass('#a8e4f0', .9), q * (X - .05), -.62 - l + .2, lerp(Z + .5, -Z, j / 8), .005, .06, l, 5); } });
  }); rod(B, k, 0, y + H1 * .72, Z + .55, 1.25, 1, i, 1.7);
  B.detail(1, () => B.at(r.W / 2 - .45, 0, Z + .3, 0, () => { for (const q of [-.22, .22]) B.tube(k.beam, [[q, .02, .3], [q, 1.5, .02], [q, 1.8, .06], [q, 1.95, .24]], .035, 5); for (let j = 0; j < 5; j++) B.box(k.wood, 0, .3 + j * .27, .25 - j * .05, .5, .09, .04); }));
  return { ...r, H: H1 };
};
/** From the woods: planks, posts with the bark on, a steep hat of shingles with the family tree still growing through it. */
FORM.grove = (B, k, o) => {
  const H1 = o.H || o.w * .82, r = P.house(B, k, { ...base(o, 2.85), timber: 'x', roof: { type: 'none', H: H1 } }), X = r.W / 2 + .6, Z = r.D / 2, y = r.y, i = o.i, SH = S('shell', ['#7a9a5a', '#5f8a6a', '#8a8f4e'][i % 3], { scale: .55 }), BK = S('bark', '#7a5a42');
  B.at(0, y, 0, 0, () => { for (const q of [-1, 1]) sheet(B, k, 6, 7, (u, v) => { const t = 1 - v; return [q * X * t * (1 + .06 * sin(v * 3)), H1 * (1 - t) ** 1.15 - .28 * t + .12 * sin(v * PI) * -1, lerp(Z + .55 + .55 * v, -Z - .4, u)]; }, { s: SH, flip: q < 0, su: r.D, sv: H1 * 1.3, lip: k.beam });
    for (const [z, a] of [[Z, 0], [-Z, PI]]) B.at(0, 0, z, a, () => L.tri3(B, k.gable, [-r.W / 2, 0, 0], [r.W / 2, 0, 0], [0, H1 * .92, 0]));
    B.at(0, H1 * .32, Z + .02, 0, () => { W.hoop(B, BK, 0, 0, .04, .46, .1, 14); B.surf(L.TAR, 10, 1, (u, v) => [cos(u * TAU) * .42 * v, sin(u * TAU) * .42 * v, .02], { nrm: () => [0, 0, 1], su: 1, sv: 1 }); B.box(k.wood, 0, -.52, .2, .8, .07, .4); }); for (const q of [-1, 1]) B.tube(BK, [[q * X, -.3, Z + .62], [q * X * .5, H1 * .42, Z + .9], [-q * .4, H1 * 1.12, Z + 1.15]], .1, 6); });
  for (const q of [-1, 1]) B.tube(BK, [[q * r.W * .5, 0, Z + .15], [q * (r.W * .5 + .06), y * .5, Z + .2], [q * r.W * .5, y + .2, Z + .25]], (t) => .2 - .05 * t, 7);
  const tx = (i % 2 ? -1 : 1) * r.W * .22; B.tube(BK, [[tx, y + .4, -.4], [tx * 1.15, y + H1 * .8, -.6], [tx * .8, y + H1 + 1.6, -.5]], (t) => .34 - .14 * t, 8); B.at(tx * .8, y + H1 + 2.3, -.5, 0, () => { for (const [a, b, c, q] of [[0, 0, 0, 1.5], [1.1, -.4, .3, 1], [-1, -.3, -.3, 1.05]]) P.bush(B, k, a, b, c, q, .08, 26, { leaf: S('leaves', ['#6a9a48', '#d8842e', '#8aa84a'][i % 3], { kind: 'leaf', jit: .14 }) }); });
  for (let j = 0; j < 3; j++) hang(B, 3, tx * .8 + sin(j * 2.1) * 1.2, y + H1 + 1.2 - j * .15, -.5 + cos(j * 2.1) * 1.2, 1, i + j); B.lamp(tx, y + H1 + 1, .8, LAMPS[i % 6], 9, .6); rod(B, k, 0, y + H1 * .75, Z + .7, 1.1, 3, i, 1.3); return { ...r, H: H1 };
};
/** From the swamp: a heavy hood of reed pulled down over the ears, eel baskets for lamps, moss where the sun does not come. */
FORM.marsh = (B, k, o) => {
  const H1 = o.H || 3.1, r = P.house(B, k, { ...base(o, 2.8), roof: { type: 'none', H: H1 } }), X = r.W / 2 + .75, Z = r.D / 2 + .75, y = r.y, i = o.i, TH = S('thatch', ['#c2a25a', '#a89a58', '#b88f54'][i % 3], { scale: .6 });
  B.at(0, y, 0, 0, () => { const f = (e) => (u, v) => { const a = u * TAU, c = cos(a), s = sin(a), q = (abs(c) ** 4 + abs(s) ** 4) ** -.25, t = v, g = cos(t * PI / 2) ** .62 * (1 + .03 * sin(a * 9 + i)), brow = .38 * clamp(s) ** 6 * (1 - t); return [c * q * X * g * e, -.62 + brow + (H1 + .62) * sin(t * PI / 2) ** 1.1 - (1 - e) * 1, s * q * Z * g * e + t * .35]; }; B.surf(TH, 36, 8, f(1), { wrap: true, flip: true, su: (X + Z) * 4, sv: 4, tint: (u, v) => .72 + .34 * v + .08 * sin(u * 90) }); B.surf(k.beam, 24, 2, (u, v) => { const p = f(1)(u, 0); return [p[0] * (1 - .16 * v), p[1] + .02 + .25 * v, p[2] * (1 - .16 * v)]; }, { wrap: true, both: true, su: 12, sv: 1 }); for (const t of [.3, .62]) B.tube(k.rope, Array.from({ length: 25 }, (_, j) => { const p = f(1.015)(j / 24, t); return p; }), .07, 5); B.lathe(TH, 0, H1 - .15, .35, [[.55, 0], [.36, .4], [.5, .75], [.2, .95], [0, .95]], 12); });
  B.detail(1, () => { for (let j = 0; j < 6; j++) { const a = j * 2.3; B.surf(S('moss', '#6f9448', { scale: .5 }), 7, 1, (u, v) => { const b = u * TAU, q = v * (.35 + .1 * sin(b * 3 + j)); return [sin(a) * X * .62 + cos(b) * q, y + H1 * .72 + sin(b) * q * .2, cos(a) * Z * .62 + sin(b) * q]; }, { both: true, su: 1, sv: 1 }); } });
  for (const q of [-1, 1]) { const x = q * r.W * .38; B.tube(k.rope, [[x, y - .5, r.D / 2 + .55], [x, y - .95, r.D / 2 + .55]], .02, 4); B.at(x, y - 1.55, r.D / 2 + .55, 0, () => { for (let j = 0; j < 4; j++) W.hoop(B, k.wood, 0, j * .2, 0, [.12, .23, .25, .14][j], .025, 12, { flat: 1 }); for (let j = 0; j < 7; j++) { const a = j * TAU / 7; B.tube(k.wood, [[.1, 0], [.24, .2], [.26, .4], [.12, .62]].map(([g, v]) => [sin(a) * g, v, cos(a) * g]), .016, 3); } B.ball(paper(['#a8f0c0', '#ffd070'][(i + (q > 0)) % 2], 1.7), 0, .3, 0, .15, 8); }); B.lamp(x, y - 1.4, r.D / 2 + .8, ['#a8f0c0', '#ffd070'][(i + (q > 0)) % 2], 8, .8); }
  return { ...r, H: H1 };
};
/** From the cliffs: one room on another, stone below, a single slope of roof turned to the storm, ledges full of clay nests and a basket instead of a stair. */
FORM.crag = (B, k, o) => {
  const f = max(3, o.f || 3), H1 = 1.8, r = P.house(B, { ...k, wall2: k.wall2 }, { ...base({ ...o, f }, 2.75), corner: 'quoin', roof: { type: 'none', H: H1 } }), w = r.W, Z = r.D / 2, y = r.y, i = o.i, q = i % 2 ? 1 : -1, CL = pl('#c89468', .4);
  B.at(0, y, 0, 0, () => { sheet(B, k, 5, 6, (u, v) => { const x = lerp(-w / 2 - .45, w / 2 + .45, u); return [q * x, .02 + H1 * u + .14 * u * u * 3 * u, lerp(Z + .6, -Z - .35, v)]; }, { s: k.roof, flip: q > 0, su: w, sv: r.D, th: .2 }); for (const [z, a] of [[Z, 0], [-Z, PI]]) L.tri3(B, k.wall2, ...(a ? [[w / 2, 0, z], [-w / 2, 0, z]] : [[-w / 2, 0, z], [w / 2, 0, z]]), [q * w / 2, H1 * .93, z]); B.quad(k.wall2, ...(q > 0 ? [[w / 2, 0, Z], [w / 2, 0, -Z], [w / 2, H1 * .93, -Z], [w / 2, H1 * .93, Z]] : [[-w / 2, 0, -Z], [-w / 2, 0, Z], [-w / 2, H1 * .93, Z], [-w / 2, H1 * .93, -Z]])); });
  for (let j = 1; j < f; j++) B.box(S('ashlar', '#c0ae90', { scale: .7 }), 0, .3 + j * 2.75, 0, w + .34, .2, r.D + .34, { bev: .06 });
  B.detail(1, () => { for (let j = 0; j < 7; j++) { const x = lerp(-w * .42, w * .42, j / 6), yy = .3 + (1 + j % (f - 1)) * 2.75 - .3; B.ball(CL, x, yy, Z + .1, .2, 8, { sy: .8 }); B.ball(L.TAR, x, yy + .05, Z + .26, .07, 6); } });
  B.at(-q * w * .34, y - .3, Z, 0, () => { B.beam(k.beam, [0, 0, -.2], [0, .25, 1.7], .13); B.beam(k.beam, [0, -1, .04], [0, .1, 1.1], .09); const l = 2.4 + (i % 3) * 1.3; B.tube(k.rope, [[0, .22, 1.6], [0, -l, 1.6]], .025, 4); B.mover(0, -l, 1.6, { type: 'swing', axis: [0, 0, 1], speed: .7, amp: .06, far: 90 }, () => { for (let j = 0; j < 4; j++) B.tube(k.rope, [[0, .1, 0], [sin(j * PI / 2 + .7) * .42, -.7, cos(j * PI / 2 + .7) * .42]], .014, 3); D.basket(B, k, 0, -1.1, 0, .42, pl(['#d88a3a', '#c04438', '#8fae5a'][i % 3])); }); });
  B.cyl(k.beam, q * w * .36, y + H1 * .8, -Z * .4, .06, .04, 2.2, 6); B.mover(q * w * .36, y + H1 * .8 + 2.2, -Z * .4, { type: 'swing', axis: [0, 1, 0], speed: .5, amp: .5, far: 160 }, () => { L.fish(B, 1.5, i); }); rod(B, k, q * w * .3, y + H1 * .3, Z + .1, 1.35, 2, i, 1.5); return { ...r, H: H1 };
};
