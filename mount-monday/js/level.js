// The mountain. Every piece sits on a path that winds up around it. A piece's own directions: X along the path, Y up, Z away from the mountain.
import { box, can, ball } from './sim.js';
const { sin, cos, PI, max, min, floor } = Math;
export const MIN_PER_M = 2, START_MIN = 360;                  // height is the time: two minutes a metre, from 6:00 AM
export const clock = (y, sec) => { let m = START_MIN + max(0, y) * MIN_PER_M, h = floor(m / 60), q = floor(m % 60); return `${((h + 11) % 12) + 1}:${String(q).padStart(2, '0')}${sec ? '' : h % 24 < 12 ? ' AM' : ' PM'}`; };
export const span = y => { const m = Math.round(y * MIN_PER_M), h = floor(m / 60); return h ? `${h} h ${m % 60} min` : `${m} min`; };
export const RAD = y => 25 - max(0, min(330, y)) * .06, CORE = y => RAD(y) - 4.6;
export const rng = a => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };

// ---- what each kind of thing is made of. The origin is the middle of the top. half: how far it reaches along the path ----
const slab = (kind, l, h, w, o = {}) => ({ kind, l, h, w, half: l / 2, shapes: [box(0, -h / 2, 0, l / 2, h / 2, w / 2, { tag: o.tag })], ...o.more }), disc = (kind, r, h, o = {}) => ({ kind, r, h, half: r, shapes: [can(0, -h / 2, 0, r, h / 2, { tag: o.tag })], ...o.more }), T = (mat, o) => ({ tag: { mat, ...o } });
export const P = {
  bed: () => ({ kind: 'bed', half: 8, shapes: [box(0, -1.6, 0, 8, 1.6, 5, T('soft')), box(-8.4, .6, 0, .45, 4.2, 5.4, T('wood')), box(8.35, -1.5, 0, .35, 1.9, 5.3, T('wood')), box(-5.6, .45, -2.3, 1.7, .5, 1.9, T('soft')), box(-5.6, .45, 2.3, 1.7, .5, 1.9, T('soft'))] }),
  book: (l = 3.4, h = .7, w = 2.6) => slab('book', l, h, w, T('paper')),
  books: (n = 4, l = 3.2, w = 2.6) => ({ ...slab('books', l, n * .72, w, T('paper')), n }),
  pillow: (l = 3.2) => slab('pillow', l, .9, 2.8, T('soft', { bounce: 12.2 })),
  drawers: (l = 3.6, h = 5) => ({ kind: 'drawers', l, h, w: 3.2, half: l / 2, shapes: [box(0, -h / 2, 0, l / 2, h / 2, 1.6, T('wood')), box(0, -h * .42, 2, l * .42, .32, .9, T('wood'))] }),
  shelf: (l = 9, w = 6) => slab('shelf', l, .8, w, T('wood')),
  clockface: (r = 3.2) => disc('clockface', r, 1.1, T('metal')),
  hand: (r = 2.9) => ({ kind: 'hand', r, half: 0, shapes: [box(r / 2, .02, 0, r / 2, .2, .14, { tag: { mat: 'metal', shove: 7.5, nograb: 1 } })] }),
  pencil: (l = 6) => slab('pencil', l, .62, .62, T('wood')), ruler: (l = 6) => slab('ruler', l, .16, 1.1, T('wood')),
  lamp: (r = 1.25) => ({ kind: 'lamp', r, half: r, shapes: [can(0, -.9, 0, r, .9, T('metal')), can(0, -4, 0, .16, 2.4, T('metal'))] }),
  slipper: () => ({ kind: 'slipper', half: 1.9, shapes: [box(0, -.35, 0, 1.9, .35, .95, T('soft')), box(1, .32, 0, .85, .42, .9, T('soft'))] }),
  phone: () => slab('phone', 3, .36, 5, T('metal')), swing: (r = 1.7) => ({ ...disc('swing', r, .5, T('metal')) }),
  duvet: (l = 7) => slab('duvet', l, .7, 3.6, T('soft', { slip: .22 })),
  toast: (s = 3) => slab('toast', s, .55, s, T('crumb')), toaster: () => ({ kind: 'toaster', half: 2.4, shapes: [box(0, -1.8, 1.05, 2.4, 1.8, .55, T('metal')), box(0, -1.8, -1.05, 2.4, 1.8, .55, T('metal')), box(-2.1, -1.8, 0, .3, 1.8, .6, T('metal')), box(2.1, -1.8, 0, .3, 1.8, .6, T('metal'))] }), slice: () => slab('slice', 3.5, 3.2, .92, T('crumb')),
  butter: (l = 3.4) => slab('butter', l, .9, 1.9, T('soft', { slip: .13 })), plate: (r = 2.3) => disc('plate', r, .26, T('china')), mug: (r = 1.5, h = 3) => disc('mug', r, h, T('china')), spoon: (l = 5.4) => slab('spoon', l, .22, .7, T('metal')), knife: (l = 6.4) => slab('knife', l, .2, .56, T('metal', { slip: .5 })),
  hoop: (r = 1.25) => disc('hoop', r, .62, T('crumb')), pancakes: (r = 2, n = 4) => ({ ...disc('pancakes', r, n * .5, T('soft', { bounce: 10.2 })), n }), egg: (r = 1.35) => ({ kind: 'egg', r, half: r, shapes: [ball(0, -r, 0, r, T('china')), can(0, -r * 2.05, 0, r * .8, r * .5, T('china'))] }),
  cereal: (l = 3, h = 6) => slab('cereal', l, h, 1.7, T('paper')), milk: (l = 2.4, h = 5) => slab('milk', l, h, 2.4, T('paper')), pan: (r = 2.6) => ({ kind: 'pan', r, half: r, shapes: [can(0, -.3, 0, r, .3, T('metal')), box(r + 1.6, -.15, 0, 1.7, .14, .24, T('metal'))] }), kettle: () => ({ kind: 'kettle', half: 1.9, shapes: [can(0, -1.5, 0, 1.9, 1.5, T('metal'))] }),
  road: (l = 5, w = 4.2) => slab('road', l, .6, w, T('road')), car: (c = 0) => ({ kind: 'car', c, half: 2.3, shapes: [box(-.25, -.42, 0, 1.15, .42, .86, T('metal')), box(0, -1.25, 0, 2.3, .5, 1.02, T('metal'))] }), bus: (c = 0) => ({ kind: 'bus', c, half: 4.6, shapes: [box(0, -1.45, 0, 4.6, 1.45, 1.35, T('metal'))] }), van: (c = 0) => ({ kind: 'van', c, half: 2.7, shapes: [box(-.45, -1.2, 0, 2.25, 1.2, 1.15, T('metal')), box(2.2, -1.65, 0, .5, .72, 1.1, T('metal'))] }),
  cone: () => ({ kind: 'cone', half: .75, shapes: [can(0, -.9, 0, .34, .9, T('soft')), box(0, -1.75, 0, .75, .1, .75, T('soft'))] }), sign: (r = 1.35, s = 0) => ({ ...disc('sign', r, .16, T('metal')), s }), tyre: (r = 1.3) => disc('tyre', r, .8, T('soft', { bounce: 11.4 })), beam: (l = 7) => slab('beam', l, .5, .8, T('metal')), panel: (l = 3.2) => slab('panel', l, .4, 3, T('metal')), escalator: (l = 9, b = -2.6) => ({ ...slab('escalator', l, .7, 2.4, T('metal', { belt: b })), b }), briefcase: () => slab('briefcase', 3.2, 2.2, 1.5, T('wood')), umbrella: (r = 1.9) => ({ kind: 'umbrella', r, half: r, shapes: [can(0, -.25, 0, r * .62, .25, T('soft', { bounce: 10.8 })), can(0, -.75, 0, r, .22, T('soft', { bounce: 10.8 }))] }), office: () => ({ kind: 'office', l: 13, w: 8, half: 6.5, shapes: [box(0, -.5, 0, 6.5, .5, 4, T('road')), box(5.2, 3, -.4, .5, 3, 3.4, T('wood'))] }),
};

export function build() {
  const pieces = [], beans = [], bells = [], winds = [], way = [], signs = []; let th = 0, y = 0, half = 0, out = 0, last = null, zone = 0;
  const put = (q, a, r, yy, o = {}) => { const z = { ...q, at: [sin(a) * r, yy, cos(a) * r], th: a, rad: r, yaw: a + (o.yaw || 0), pitch: o.pitch || 0, roll: o.roll || 0, move: o.move || null, zone, id: pieces.length, tint: o.tint, ghostly: o.ghostly }; pieces.push(z); return z; };
  // Next piece: how wide the gap is, how much higher it is, and how far it leans out from the mountain
  const WIDE = [1.4, 1.62, 1.72], add = (q, gap, rise, o = {}) => { if (gap > 1.15 && !o.exact) gap = .35 + gap * WIDE[zone]; const h = q.half * Math.abs(cos(o.yaw || 0)) * cos(o.pitch || 0) + (o.half || 0), R0 = RAD(y) + (out + (o.out || 0)) / 2; th += (half + gap + h) / R0; y += rise; half = h; out = o.out || 0; last = put(q, th, RAD(y) + out, y, o); if (!o.skip) way.push({ id: last.id, dx: o.aim || 0, hint: o.hint }); if (o.ends) y += o.ends; if (o.after !== undefined) half = o.after; return last; };
  const local = (q, x, yy, z) => [q.at[0] + cos(q.th) * x + sin(q.th) * z, q.at[1] + yy, q.at[2] - sin(q.th) * x + cos(q.th) * z], bean = (x = 0, h = 1.1, z = 0, q = last) => beans.push(local(q, x, h, z)), arc = (n, x0, x1, h, up) => { for (let i = 0; i < n; i++) { const u = n > 1 ? i / (n - 1) : .5; bean(x0 + (x1 - x0) * u, h + up * 4 * u * (1 - u)); } }, bell = (id, name, line) => bells.push({ id, on: last.id, name, line, at: local(last, 0, 0, 0), y: last.at[1], th: last.th });

  // ---- 6 AM, the bedroom ----
  zone = 0; add(P.bed(), 0, 0, { out: .6 }); const bed = last, start = [...local(bed, -3.2, 0, 0), bed.th + PI / 2]; way.pop(); way.push({ id: bed.id, dx: 6 }); { const a = local(bed, -5.7, 3.42, -2.3); put({ kind: 'alarm', half: 1.2, own: 1, shapes: [box(0, -1.25, 0, 1.1, 1.25, .45, T('metal'))] }, 0, 0, 0); const q = pieces[pieces.length - 1]; q.at = a; q.th = q.yaw = bed.th; }
  add(P.book(3.6, .8, 3), .5, 1); bean(); add(P.book(3.2, .7, 2.6), 1.3, 1, { yaw: .2, out: .4 }); bean(); add(P.books(3), 1.7, 1.1, { yaw: -.15 });
  add(P.pillow(3.2), 1.5, -.5, { hint: 'bounce' }); arc(3, 0, 2.4, 2, .6); add(P.drawers(3.8, 5.4), 1.1, 3.5, { out: -.3 }); bean(0, 1.1, .6);
  add(P.clockface(3.3), 1.6, .7, { out: .3 }); { const c = last; put(P.hand(3.05), c.th, c.rad, c.at[1] + .42, { move: { k: 'spin', v: -1.05 } }); } bean(0, 1.6);
  add(P.pencil(6.4), 1.2, .8, { yaw: .06 }); arc(3, -2, 2, 1.1, 0); add(P.lamp(1.3), 1.9, 1.1, { out: .4 }); bean();
  add(P.slipper(), 2, .3, { yaw: PI, out: -.2 }); add(P.phone(), 1.1, .5, { move: { k: 'slide', d: [0, 3.6, 0], p: 6, w: .14 }, hint: 'lift' }); bean(0, 1.2);
  add(P.books(6, 3, 2.6), 1.1, 4.4, { out: .2 }); bean(0, 1.1, -.4); add(P.swing(1.75), 2.7, .4, { move: { k: 'swing', a: .55, l: 3.4, p: 4.4 }, out: .2, hint: 'swing' }); add(P.books(4, 3), 2.8, .7, { yaw: .1 }); bean();
  add(P.ruler(6.4), 1, 1.1, { pitch: .2, roll: 0, ends: .6 }); add(P.pillow(3), 1.6, .1, { out: .3 }); arc(3, 0, 2.2, 2.2, .7); add(P.drawers(3.4, 6), 1.2, 3.8, { out: -.4 }); bean(0, 1.1, 2.1);
  add(P.lamp(1.15), 2.3, .9, { out: .5 }); add(P.pencil(5), 1.6, .6, { yaw: -.12 }); add(P.lamp(1.1), 2.2, 1, { out: 0 }); bean();
  add(P.duvet(7.4), 1.2, 1.5, { pitch: .24, ends: .8, hint: 'slippery' }); arc(3, -2, 2.2, 1.3, 0); add(P.books(5, 2.8), 1.3, .7); bean();
  add(P.phone(), 1.8, .6, { move: { k: 'slide', d: [0, 0, -3.4], p: 5, w: .1 }, out: 1.4, hint: 'slide' }); bean(); add(P.lamp(1.1), 1.8, 1, { out: .3 }); add(P.book(2.8, .7, 2.2), 1.8, .8, { yaw: .3, out: -.4 });
  add(P.shelf(11, 7), 1.6, 30 - y, { out: .8 }); bell('seven', '7:00 AM', 'Breakfast'); bean(-2, 1.1, 2.4); bean(2, 1.1, -2.4);

  // ---- 7 AM, breakfast ----
  zone = 1; add(P.toast(3.2), 1.6, 1.1, { yaw: .15 }); bean(); add(P.plate(2.2), 2, .9, { move: { k: 'spin', v: .9 }, out: .3 }); add(P.mug(1.5, 3.2), 2.1, 1.1); bean();
  add(P.butter(4), 1.7, .5, { out: .2, hint: 'slippery' }); bean(1.2); add(P.toaster(), 1.8, .7); way.pop(); { const t = last; put(P.slice(), t.th, t.rad, t.at[1] + .02, { move: { k: 'pop', h: 2.6, p: 3.4 } }); pieces[pieces.length - 1].launch = 1; pieces[pieces.length - 1].shapes[0].pop = 1; way.push({ id: pieces.length - 1, dx: 0, hint: 'pop' }); arc(3, .2, 2.6, 4, .8); }
  add(P.cereal(3, 7), 1.3, 4.7, { out: -.3 }); bean(); add(P.knife(6.6), 1.5, .5, { yaw: -.05 }); arc(3, -2, 2, 1.1, 0); add(P.egg(1.35), 2.1, .9, { out: .1, exact: 1 }); bean(0, 1.2);
  for (let i = 0; i < 4; i++) { add(P.hoop(1.25), i ? 1.7 : 1.9, i ? .55 : .3, { out: [.5, -.5, .6, -.2][i], move: { k: 'sink', d: 5, v: 1.15 }, hint: 'sink' }); if (i % 2) bean(); }
  add(P.milk(2.6, 5.6), 1.7, 1.2); bean(); add(P.spoon(5.6), 1.6, .4, { move: { k: 'wobble', a: .16, p: 3.4 } }); arc(2, -1.4, 1.4, 1.1, 0); add(P.pancakes(2.1, 5), 1.7, .3, { out: .3, hint: 'bounce' }); arc(3, .2, 2.6, 2.4, .6);
  add(P.kettle(), 1, 2.8, { out: -.1 }); { const k = last; winds.push({ ...(([x, yy, z]) => ({ x, y: yy, z }))(local(k, 4.1, -2.4, 0)), r: 1.8, h: 11, v: 7.4 }); bean(4.1, 2, 0); bean(4.1, 4, 0); }
  add(P.plate(2.4), 4.6, 5.6, { out: .1, hint: 'steam', exact: 1 }); bean(); add(P.pan(2.4), 2, .7, { yaw: PI, half: 0 }); add(P.toast(2.8), 2.2, 1.2, { yaw: .3, out: .5 }); bean(); add(P.butter(3.6), 2, .7, { pitch: -.1 }); add(P.toast(2.4), 1.8, .9, { yaw: -.2, out: -.4 }); bean(); add(P.plate(1.8), 2, .8, { move: { k: 'spin', v: -1.3 }, out: .5 }); add(P.mug(1.4, 4), 2, 1.1); add(P.shelf(11, 7), 1.8, 60 - y, { out: .8 }); bell('eight', '8:00 AM', 'Traffic'); bean(-2, 1.1, -2.4); bean(2, 1.1, 2.4);

  // ---- 8 AM, traffic ----
  zone = 2; add(P.road(5, 4.4), 1.6, .8); bean(); add(P.car(0), 1.7, 1.7, { out: .2 }); bean(); add(P.car(1), 2, .9, { yaw: .25, out: -.4 }); add(P.sign(1.35, 0), 2.9, .9, { out: .1, exact: 1 }); bean();
  add(P.bus(0), 2.2, .9, { move: { k: 'slide', d: [4.6, 0, 0], p: 7, w: .1 }, out: .4, after: 9.2, hint: 'ride' }); arc(4, -3, 3, 1.1, 0); add(P.tyre(1.3), 1.6, .1, { out: 0, hint: 'bounce' }); add(P.van(1), 1.5, 3, { out: -.2 }); bean();
  add(P.panel(3.2), 2, .4, { move: { k: 'light', p: 6, g: 3.4, d: 4.2 }, hint: 'light' }); signs.push({ at: local(last, 0, 3.2, -2.6), th: last.th, on: last.id }); add(P.panel(3.2), 1.4, .7, { move: { k: 'light', p: 6, g: 3.4, d: 4.2, t: -1.2 }, hint: 'light' }); signs.push({ at: local(last, 0, 3.2, -2.6), th: last.th, on: last.id }); bean(); add(P.road(3.6, 3.6), 1.5, .8);
  add(P.beam(7.4), 1.2, 1, { yaw: .04, out: .3 }); { const c = last; put(P.van(2), c.th, c.rad, c.at[1] + 2.75, { yaw: PI / 2, move: { k: 'slide', d: [0, 0, 5.6], p: 4.2, w: .1 } }); const v = pieces[pieces.length - 1]; v.at = [c.at[0] - sin(c.th) * 5.4, c.at[1] + 2.75, c.at[2] - cos(c.th) * 5.4]; for (const s of v.shapes) { s.shove = 8; s.nograb = 1; } } add(P.briefcase(), 2.8, .8, { exact: 1 }); bean();
  add(P.escalator(10, -2.7), 1.5, 1.7, { pitch: .27, ends: 1.3, hint: 'belt' }); arc(4, -3, 3.4, 1.2, 0); add(P.umbrella(1.9), 1.8, .5, { out: .3, hint: 'bounce' }); arc(3, .2, 2.4, 2.3, .6); add(P.bus(1), 1.6, 3.2, { out: -.2 }); bean(2, 1.1); bean(-2, 1.1);
  add(P.cone(), 2.2, 1, { out: .3 }); add(P.sign(1.2, 1), 2.1, .7, { out: -.4 }); bean(); add(P.cone(), 2, .9, { out: .2 }); add(P.car(3), 1.9, .6, { move: { k: 'slide', d: [0, 3.4, 0], p: 6, w: .15 }, hint: 'lift' }); bean(0, 1.2); add(P.van(0), 1.4, 4.1, { out: .1 }); bean();
  add(P.sign(1.25, 2), 2.7, .6, { move: { k: 'swing', a: .5, l: 3.6, p: 4 }, hint: 'swing' }); add(P.car(4), 2.7, .7); bean(); add(P.tyre(1.25), 1.7, .8, { hint: 'bounce' }); add(P.office(), 1.6, 90 - y, { out: 1, aim: -3 }); bell('nine', '9:00 AM', 'Work');
  // Quilts hang under the whole first hour. They catch you there, and later they catch you when you fall from high up.
  { const q = way.map(w => pieces[w.id]).filter(z => z.zone === 0 && z.kind !== 'bed'); for (let i = 0; i < q.length - 1; i++) { const A = q[i], B = q[i + 1], a = (A.th + B.th) / 2, yy = min(A.at[1], B.at[1]) - 2.35, l = (B.th - A.th) * 24 + .5; if (yy < .4) continue; const R = CORE(yy) + 4.3; zone = 0; put({ ...slab('quilt', l, .5, 9.6, T('soft')), half: l / 2, n: i }, a, R, yy, { roll: -.07 }); } }
  return { pieces, beans, bells, winds, way, signs, start, core: CORE, top: 90, finish: last.id, end: th };
}
