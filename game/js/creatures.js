import * as THREE from 'three';
import { Sculpt, cap, ell } from './sculpt.js';
import { patch } from './gfx.js';
import { clamp, lerp, smooth, damp, rng } from './util.js';

// ---- Body plans --------------------------------------------------------------------------
function quad(p) {
  const s = new Sculpt(), { L, H, R, W, head: h } = p, zc = L / 2, neckY = H + p.neckUp, neckZ = zc + p.neckF; s.p = p;
  s.bone('root', null, [0, 0, 0]); s.bone('hips', 'root', [0, H, -zc]); s.bone('spine', 'hips', [0, H * 1.02, 0]); s.bone('chest', 'spine', [0, H, zc]);
  s.bone('neck', 'chest', [0, H + R * 0.35, zc + R * 0.4]); s.bone('head', 'neck', [0, neckY, neckZ]); s.bone('jaw', 'head', [0, neckY - h * 0.35, neckZ + h * 0.25]);
  s.add(0, ell('hips', [0, H, -zc], [R * p.hip, R * p.hip * 1.02, R * p.hip * 1.1]), cap('spine', [0, H + R * 0.02, -zc * 0.6], [0, H + R * 0.04, zc * 0.6], R * p.waist), ell('chest', [0, H, zc], [R * 0.98, R * 1.12, R * 1.12]));
  s.add(0, cap('neck', [0, H + R * 0.3, zc + R * 0.35], [0, neckY - h * 0.12, neckZ - h * 0.2], p.neckR, p.neckR * 0.78));
  const sn = p.snout * h, hy = neckY, hz = neckZ;
  s.add(0, ell('head', [0, hy, hz], [h * 0.82, h * 0.8, h * 0.95]), cap('head', [0, hy - h * 0.12, hz + h * 0.45], [0, hy - h * (0.22 + p.droop), hz + h * 0.5 + sn], h * 0.46, h * p.nose));
  s.add(0, cap('head', [-h * 0.42, hy + h * 0.42, hz + h * 0.28], [-h * 0.3, hy + h * 0.2, hz + h * 0.78], h * 0.2, h * 0.12), cap('head', [h * 0.42, hy + h * 0.42, hz + h * 0.28], [h * 0.3, hy + h * 0.2, hz + h * 0.78], h * 0.2, h * 0.12));
  s.add(0, cap('jaw', [0, hy - h * 0.48, hz + h * 0.2], [0, hy - h * (0.52 + p.droop), hz + h * 0.42 + sn * 0.92], h * 0.27, h * p.nose * 0.7));
  let pb = 'hips', py = H + R * 0.2, pz = -zc - R * 0.7; const tn = 5;
  for (let i = 0; i < tn; i++) {
    const nb = 'tail' + i, l = p.tail / tn, ny = py + (i < 2 ? -0.05 : p.tailUp) * l * 2.2, nz = pz - l * 0.95, r0 = p.tailR * (1 - i / tn * p.tailT), r1 = p.tailR * (1 - (i + 1) / tn * p.tailT);
    s.bone(nb, pb, [0, py, pz]); s.add(0, cap(nb, [0, py, pz], [0, ny, nz], r0, r1)); pb = nb; py = ny; pz = nz;
  }
  s.tip = [0, py, pz];
  for (const d of [-1, 1]) {
    const c = d < 0 ? 'L' : 'R', x = d * W, r = p.legR;
    s.bone('fa' + c, 'chest', [x * 0.8, H * 0.98, zc]); s.bone('fb' + c, 'fa' + c, [x, H * 0.5, zc - 0.05]); s.bone('fc' + c, 'fb' + c, [x, 0.09, zc + 0.03]);
    s.bone('ba' + c, 'hips', [x * 0.8, H * 0.98, -zc]); s.bone('bb' + c, 'ba' + c, [x, H * 0.52, -zc + 0.08]); s.bone('bc' + c, 'bb' + c, [x, 0.09, -zc - 0.04]);
    s.add(0, cap('fa' + c, [x * 0.78, H * 0.98, zc], [x, H * 0.5, zc - 0.05], r * 1.75, r * 1.05), cap('fb' + c, [x, H * 0.5, zc - 0.05], [x, 0.1, zc + 0.02], r * 1.05, r * 0.85), cap('fc' + c, [x, r * 0.75, zc], [x, r * 0.62, zc + r * 1.7], r * 0.98, r * 0.8));
    s.add(0, cap('ba' + c, [x * 0.78, H * 0.98, -zc], [x, H * 0.52, -zc + 0.1], r * 2.1, r * 1.12), cap('bb' + c, [x, H * 0.52, -zc + 0.1], [x, H * 0.24, -zc - 0.09], r * 1.05, r * 0.8), cap('bb' + c, [x, H * 0.24, -zc - 0.09], [x, 0.1, -zc - 0.03], r * 0.8, r * 0.82), cap('bc' + c, [x, r * 0.75, -zc], [x, r * 0.62, -zc + r * 1.5], r * 0.98, r * 0.8));
    if (p.claw) for (const k of [-1, 0, 1]) for (const [b, z] of [['fc', zc + r * 2.2], ['bc', -zc + r * 2]]) s.horn(1, b + c, [[x + k * r * 0.55, r * 0.7, z], [x + k * r * 0.62, r * 0.55, z + r * p.claw * 0.6], [x + k * r * 0.66, r * 0.12, z + r * p.claw]], r * 0.26, 0.004, 5);
    const ex = d * h * 0.62, ey = hy + h * 0.16, ez = hz + h * 0.6, er = h * p.eye; s.ball(4, 'head', [ex, ey, ez], er, 0.72, 1, 1); s.ball(7, 'head', [ex + d * er * 0.5, ey, ez + er * 0.38], er * 0.62, 0.6, p.slit ? 1.2 : 1, p.slit ? 0.45 : 0.9);
  }
  if (p.fang) for (const d of [-1, 1]) for (const [z, l] of [[0.85, 1], [0.45, 0.6]]) s.horn(1, 'head', [[d * h * p.nose * 0.75, hy - h * (0.4 + p.droop), hz + h * 0.5 + sn * z], [d * h * p.nose * 0.7, hy - h * (0.4 + p.droop) - h * p.fang * l, hz + h * 0.5 + sn * z - 0.01]], h * 0.075, 0.003, 5);
  s.hd = { h, y: hy, z: hz, sn }; return s;
}
const earsOf = (s, len, out, slot = 0, inner = 3) => { const { h, y, z } = s.hd; for (const d of [-1, 1]) { const b = [d * h * 0.5, y + h * 0.5, z - h * 0.12], t = [d * h * (0.55 + out), y + h * (0.5 + len), z - h * 0.35]; s.sheet(slot, [[[b[0] - d * h * 0.28, b[1] + h * 0.1, b[2] + h * 0.12], 'head'], [[b[0] + d * h * 0.26, b[1] - h * 0.15, b[2] + h * 0.05], 'head'], [t, 'head'], [[b[0], b[1], b[2] - h * 0.32], 'head']], d > 0 ? [[1, 2, 0], [1, 3, 2], [0, 2, 3]] : [[0, 2, 1], [2, 3, 1], [3, 2, 0]]); s.sheet(inner, [[[b[0] - d * h * 0.16, b[1] + h * 0.12, b[2] + h * 0.14], 'head'], [[b[0] + d * h * 0.18, b[1] - h * 0.02, b[2] + h * 0.09], 'head'], [[t[0] - d * h * 0.02, t[1] - h * len * 0.2, t[2] + h * 0.06], 'head']], d > 0 ? [[1, 2, 0]] : [[0, 2, 1]]); } };
function batWings(s, span, slot = 3) {
  const { L, H, R } = s.p, z = L * 0.32, y = H + R * 0.85;
  for (const d of [-1, 1]) {
    const c = d < 0 ? 'L' : 'R', a = [d * R * 0.55, y, z], e = [d * (R * 0.5 + span * 0.42), y + span * 0.34, z - span * 0.06], w = [d * (R * 0.5 + span * 0.62), y + span * 0.36, z + span * 0.12];
    s.bone('wa' + c, 'chest', a); s.bone('wb' + c, 'wa' + c, e); s.bone('wc' + c, 'wb' + c, w);
    s.add(0, cap('wa' + c, a, e, R * 0.2, R * 0.11), cap('wb' + c, e, w, R * 0.11, R * 0.08)); s.horn(1, 'wb' + c, [w, [w[0], w[1] + span * 0.07, w[2] + span * 0.1]], R * 0.08, 0.004, 5);
    const f = [[d * span * 1.32, y + span * 0.30, z - span * 0.10], [d * span * 1.18, y + span * 0.04, z - span * 0.55], [d * span * 0.80, y - span * 0.10, z - span * 0.80], [d * span * 0.36, y - span * 0.16, z - span * 0.82]], root = [d * R * 0.6, y - R * 0.35, z - L * 0.75];
    for (const q of f) s.horn(0, 'wc' + c, [w, [(w[0] + q[0]) / 2, (w[1] + q[1]) / 2 + span * 0.05, (w[2] + q[2]) / 2], q], R * 0.06, 0.006, 5);
    const V = [[a, 'wa' + c], [e, 'wb' + c], [w, 'wc' + c], ...f.map((q) => [q, 'wc' + c]), [root, 'chest']]; for (let i = 0; i < 3; i++) { const q = f[i], n = f[i + 1]; V.push([[(q[0] + n[0]) * 0.47, (q[1] + n[1]) / 2 + span * 0.03, (q[2] + n[2]) / 2 + span * 0.10], 'wc' + c]); } V.push([[(f[3][0] + root[0]) / 2, (f[3][1] + root[1]) / 2 + 0.03, (f[3][2] + root[2]) / 2 + span * 0.08], 'wb' + c]);
    s.sheet(slot, V, [[2, 3, 8], [2, 8, 4], [2, 4, 9], [2, 9, 5], [2, 5, 10], [2, 10, 6], [1, 2, 6], [1, 6, 11], [1, 11, 7], [0, 1, 7]]);
  }
}
function leaf(s, slot, b, at, dir, len, w, bend = 0.25) { const d = new THREE.Vector3(...dir).normalize(), sd = new THREE.Vector3().crossVectors(d, Math.abs(d.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0)).normalize(), n = new THREE.Vector3().crossVectors(sd, d), P = (l, x, k) => [at[0] + d.x * l + sd.x * x + n.x * k, at[1] + d.y * l + sd.y * x + n.y * k, at[2] + d.z * l + sd.z * x + n.z * k]; s.sheet(slot, [[P(0, 0, 0), b], [P(len * 0.4, w, -w * 0.3), b], [P(len * 0.45, 0, len * bend * 0.3), b], [P(len * 0.4, -w, -w * 0.3), b], [P(len, 0, -len * bend * 0.4), b]], [[0, 1, 2], [0, 2, 3], [1, 4, 2], [2, 4, 3]]); }

const base = (t, o) => ({ L: lerp(0.5, 1.02, t), H: lerp(0.42, 0.86, t), R: lerp(0.25, 0.31, t), W: lerp(0.15, 0.22, t), hip: 0.86, waist: 0.8, neckUp: lerp(0.32, 0.5, t), neckF: lerp(0.22, 0.42, t), neckR: lerp(0.15, 0.17, t), head: lerp(0.27, 0.225, t), snout: lerp(0.35, 0.85, t), nose: 0.28, droop: 0, tail: lerp(0.5, 1.2, t), tailR: 0.09, tailT: 0.85, tailUp: 0.25, legR: lerp(0.07, 0.085, t), claw: lerp(0.8, 1.5, t), eye: lerp(0.33, 0.17, t), fang: lerp(0, 0.4, t), ...o });
const spineRow = (s, n, fn) => { const { L, H, R } = s.p; for (let i = 0; i < n; i++) { const t = i / (n - 1), z = lerp(L * 0.62, -L * 0.62, t); fn(t, [0, H + R * (0.86 + 0.18 * Math.sin(t * 3.14)) * lerp(1.02, 0.85, t), z], t < 0.35 ? 'chest' : t < 0.7 ? 'spine' : 'hips', i); } };

const LINES = {
  fire(t, st) { // drake: grows wings and learns to fly at stage 3
    const s = quad(base(t, { tail: lerp(0.6, 1.7, t), tailR: lerp(0.1, 0.13, t), neckUp: lerp(0.34, 0.66, t), neckF: lerp(0.22, 0.5, t), R: lerp(0.25, 0.34, t), slit: 1, tailUp: 0.1 })), { h, y, z } = s.hd;
    for (const d of [-1, 1]) { const l = lerp(0.5, 2.1, t) * h; s.horn(1, 'head', [[d * h * 0.42, y + h * 0.5, z - h * 0.2], [d * h * 0.7, y + h * 0.7 + l * 0.2, z - h * 0.4 - l * 0.4], [d * h * 0.75, y + h * 0.7 + l * 0.55, z - h * 0.4 - l * 0.8]], h * 0.17, 0.005, 7); if (st > 3) s.horn(1, 'head', [[d * h * 0.66, y, z - h * 0.2], [d * h * 1.15, y - h * 0.1, z - h * 0.75], [d * h * 1.3, y + h * 0.2, z - h * 1.35]], h * 0.12, 0.005, 6); }
    spineRow(s, 6 + st, (q, a, b) => s.horn(q < 0.5 && st > 2 ? 2 : 1, b, [a, [0, a[1] + lerp(0.08, 0.24, t) * (1.2 - q * 0.5), a[2] - 0.08]], 0.05, 0.004, 5, 0.5));
    for (let i = 0; i < 4 + st * 2; i++) { const a = i * 2.4, r = 0.06; leaf(s, 2, 'tail4', [s.tip[0], s.tip[1], s.tip[2] + 0.04], [Math.cos(a) * 0.5, 0.35 + Math.sin(a) * 0.5, -1], lerp(0.22, 0.42, t), r); }
    for (let i = 0; i < 5 + st; i++) { const a = -0.9 + 1.8 * i / (4 + st); leaf(s, 2, 'neck', [Math.sin(a) * s.p.neckR * 0.8, s.p.H + s.p.R * 0.6 + Math.cos(a) * 0.12, s.p.L / 2 + 0.1], [Math.sin(a) * 0.9, 0.8, -0.8], lerp(0.16, 0.36, t), 0.05); }
    if (st >= 2) batWings(s, [0, 0, 0.62, 1.25, 1.6, 1.95][st]); return s;
  },
  water(t, st) { // sea dragon: flippers, sail and fluke
    const s = quad(base(t, { L: lerp(0.62, 1.3, t), H: lerp(0.32, 0.5, t), tail: lerp(0.8, 2.3, t), tailR: lerp(0.13, 0.19, t), tailT: 0.75, neckUp: lerp(0.36, 0.85, t), neckF: lerp(0.24, 0.55, t), neckR: lerp(0.15, 0.17, t), W: lerp(0.2, 0.3, t), legR: 0.075, claw: 0.7, tailUp: 0.02, waist: 0.9, snout: lerp(0.3, 0.95, t) })), { h, y, z } = s.hd, { L, H, R } = s.p;
    for (const d of [-1, 1]) { const c = d < 0 ? 'L' : 'R', f = lerp(0.32, 0.72, t); for (const [b, zz, k] of [['fb', L / 2, 1], ['bb', -L / 2, 0.75]]) s.sheet(3, [[[d * (s.p.W + 0.03), H * 0.62, zz + 0.05], b + c], [[d * (s.p.W + f * k), H * 0.42, zz - f * 0.2 * k], b + c], [[d * (s.p.W + f * 0.8 * k), H * 0.24, zz - f * 0.65 * k], b + c], [[d * (s.p.W + 0.05), H * 0.3, zz - f * 0.35], b + c]], [[0, 1, 2], [0, 2, 3]]);
      const fr = lerp(0.6, 1.7, t) * h; for (let i = 0; i < 3; i++) leaf(s, 3, 'head', [d * h * 0.62, y + h * (0.25 - i * 0.28), z - h * 0.2], [d * 0.8, 0.55 - i * 0.55, -0.8], fr * (1 - i * 0.18), h * 0.3); }
    const sail = []; const tr = []; spineRow(s, 9, (q, a, b, i) => { const hh = Math.sin(Math.min(1, q * 1.15 + 0.12) * 3.14) * lerp(0.14, 0.42, t); sail.push([[0, a[1] - 0.06, a[2]], b], [[0, a[1] + hh, a[2] - 0.12], b]); if (i) tr.push([i * 2 - 2, i * 2, i * 2 - 1], [i * 2 - 1, i * 2, i * 2 + 1]); s.horn(2, b, [a, [0, a[1] + hh, a[2] - 0.12]], 0.018, 0.006, 4); }); s.sheet(3, sail, tr);
    const [, ty, tz] = s.tip, fl = lerp(0.3, 0.75, t); s.sheet(3, [[[0, ty, tz + 0.1], 'tail4'], [[fl, ty + 0.05, tz - fl * 0.75], 'tail4'], [[0, ty, tz - fl * 0.3], 'tail4'], [[-fl, ty + 0.05, tz - fl * 0.75], 'tail4']], [[0, 1, 2], [0, 2, 3]]);
    if (st > 2) for (const d of [-1, 1]) s.horn(1, 'head', [[d * h * 0.3, y + h * 0.6, z], [d * h * 0.42, y + h * 1.3, z - h * 0.5], [d * h * 0.3, y + h * 1.7, z - h * 1.2]], h * 0.13, 0.005, 6); return s;
  },
  earth(t, st) { // tuatara-inspired stone back
    const s = quad(base(t, { R: lerp(0.29, 0.46, t), W: lerp(0.19, 0.34, t), H: lerp(0.4, 0.72, t), legR: lerp(0.095, 0.155, t), neckUp: lerp(0.2, 0.22, t), neckF: lerp(0.28, 0.52, t), neckR: 0.22, head: lerp(0.27, 0.29, t), snout: lerp(0.35, 0.6, t), nose: 0.36, tail: lerp(0.55, 1.2, t), tailR: lerp(0.13, 0.2, t), tailUp: -0.02, claw: 1.1, eye: lerp(0.28, 0.14, t), waist: 0.96, hip: 0.95 })), { h, y, z } = s.hd, { L, H, R } = s.p, r = rng(st + 4);
    for (let i = 0; i < 7 + st * 7; i++) { const q = r(), a = (r() - 0.5) * 2.1, zz = lerp(L * 0.62, -L * 0.62, q), k = lerp(0.12, 0.27, t) * (0.6 + r() * 0.7) * (1.2 - Math.abs(a) * 0.35), at = [Math.sin(a) * R * 0.86, H + Math.cos(a) * R * 0.86, zz]; s.shard(i % 5 === 0 && st > 1 ? 2 : 1, q < 0.35 ? 'chest' : q < 0.65 ? 'spine' : 'hips', at, [Math.sin(a) * 1.1, Math.cos(a), -0.35 + r() * 0.3], k * 1.5, k * 0.62, 5); }
    for (let i = 0; i < 4; i++) s.shard(1, 'tail' + i, [0, H + R * 0.1 - i * 0.02 + s.p.tailR * 0.6, -L / 2 - R * 0.8 - i * s.p.tail * 0.19], [0, 1, -0.4], lerp(0.1, 0.26, t) * (1 - i * 0.15), lerp(0.06, 0.1, t), 4);
    if (st > 2) s.geo(1, 'tail4', new THREE.DodecahedronGeometry(lerp(0.1, 0.27, t)), new THREE.Matrix4().makeTranslation(...s.tip));
    for (const d of [-1, 1]) { s.horn(1, 'head', [[d * h * 0.5, y - h * 0.3, z + h * 0.6], [d * h * 0.85, y - h * 0.4, z + h * 1.1], [d * h * 0.75, y + h * 0.1, z + h * lerp(1.3, 2, t)]], h * lerp(0.1, 0.18, t), 0.006, 6); s.geo(1, 'head', new THREE.DodecahedronGeometry(h * 0.36), new THREE.Matrix4().makeScale(1, 0.6, 1.1).setPosition(d * h * 0.4, y + h * 0.62, z)); } return s;
  },
  grass(t, st) { // forest stag with living antlers
    const s = quad(base(t, { H: lerp(0.5, 1.12, t), L: lerp(0.46, 0.98, t), R: lerp(0.23, 0.29, t), legR: lerp(0.055, 0.068, t), neckUp: lerp(0.38, 0.72, t), neckF: lerp(0.18, 0.38, t), neckR: 0.13, snout: lerp(0.45, 0.95, t), nose: 0.25, tail: 0.3, tailR: 0.06, claw: 0, fang: 0, tailUp: 0.5, eye: lerp(0.34, 0.19, t) })), { h, y, z } = s.hd, { L, H, R } = s.p, r = rng(st * 7);
    earsOf(s, 0.55, 0.65);
    for (const d of [-1, 1]) { const A = lerp(0.8, 3.6, t) * h, a = [d * h * 0.3, y + h * 0.65, z - h * 0.1], b = [d * (h * 0.4 + A * 0.4), y + h * 0.6 + A * 0.45, z - h * 0.3 - A * 0.12], c = [d * (h * 0.4 + A * 0.52), y + h * 0.6 + A * 0.95, z - h * 0.2 + A * 0.08], m = [(a[0] + b[0]) / 2 + d * A * 0.08, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2]; s.horn(1, 'head', [a, m, b, c], h * 0.14, 0.01, 6);
      for (let i = 0; i < st + 1; i++) { const q = (i + 0.6) / (st + 1), P = q < 0.5 ? m.map((v, k) => lerp(v, b[k], q * 2)) : b.map((v, k) => lerp(v, c[k], q * 2 - 1)), T = [P[0] + d * A * (0.05 + 0.1 * (i % 2)), P[1] + A * 0.3, P[2] + A * (i % 2 ? 0.24 : -0.16)]; s.horn(1, 'head', [P, T], h * 0.08, 0.006, 5); for (let k = 0; k < 3 + st; k++) leaf(s, k % 4 === 0 ? 2 : 3, 'head', T.map((v, j) => lerp(v, P[j], r() * 0.6)), [r() - 0.5, r() * 0.9, r() - 0.5], h * lerp(0.35, 0.75, r()), h * 0.17); } }
    for (let i = 0; i < 16 + st * 9; i++) { const a = (r() - 0.5) * 3.6, q = r(), yy = lerp(H + R * 0.5, y - h * 0.5, q), zz = lerp(L / 2 + R * 0.35, z - h * 0.4, q); leaf(s, i % 7 === 0 ? 2 : 3, q > 0.3 ? 'neck' : 'chest', [Math.sin(a) * 0.13, yy, zz + Math.cos(a) * 0.05], [Math.sin(a), -0.45, -0.5 + Math.cos(a) * 0.3], lerp(0.14, 0.3, t), 0.05); }
    for (let i = 0; i < 6; i++) leaf(s, 3, 'tail4', s.tip, [Math.cos(i) * 0.5, 0.5, -0.8], 0.22, 0.05); return s;
  },
  ice(t, st) { // alpine wolf with glacier spines
    const s = quad(base(t, { H: lerp(0.48, 0.98, t), R: lerp(0.25, 0.33, t), neckR: lerp(0.17, 0.22, t), hip: 0.76, waist: 0.66, snout: lerp(0.5, 0.95, t), tail: lerp(0.5, 0.95, t), tailR: lerp(0.12, 0.15, t), tailT: 0.5, tailUp: 0.4, fang: lerp(0.15, 0.6, t), eye: lerp(0.3, 0.15, t), neckUp: lerp(0.3, 0.36, t), neckF: lerp(0.24, 0.46, t) })), { h, y, z } = s.hd, { L, H, R } = s.p, r = rng(st + 40);
    earsOf(s, 0.85, 0.2);
    for (let i = 0; i < 5 + st * 6; i++) { const q = r() * 0.55, a = (r() - 0.5) * (1.2 + t), zz = lerp(L * 0.66, -L * 0.4, q), k = lerp(0.14, 0.5, t) * (0.5 + r() * 0.7) * (1 - Math.abs(a) * 0.35); s.shard(i % 3 ? 2 : 1, q < 0.3 ? 'chest' : 'spine', [Math.sin(a) * R * 0.8, H + Math.cos(a) * R * 0.88, zz], [Math.sin(a) * 0.9, 1, -0.75], k, k * 0.17, 5); }
    for (let i = 0; i < 12 + st * 4; i++) { const a = -1.7 + 3.4 * r(); leaf(s, 0, 'neck', [Math.sin(a) * s.p.neckR * 0.85, H + R * 0.55 + Math.cos(a) * 0.1, L / 2 + 0.12 + r() * 0.1], [Math.sin(a) * 0.9, 0.25 + Math.cos(a) * 0.4, -0.8], lerp(0.16, 0.3, t), 0.06); }
    for (const d of [-1, 1]) for (let i = 0; i < 3; i++) s.shard(2, d < 0 ? 'faL' : 'faR', [d * (s.p.W + 0.06), H * (0.95 - i * 0.12), L / 2 - i * 0.04], [d, 0.6, -0.6], lerp(0.08, 0.28, t), 0.03 + t * 0.02, 4);
    if (st > 3) for (const d of [-1, 1]) s.shard(2, 'head', [d * h * 0.35, y + h * 0.6, z], [d * 0.35, 1, -0.9], h * 1.6, h * 0.17, 5);
    for (let i = 0; i < 3 + st; i++) s.shard(2, 'tail4', s.tip, [r() - 0.5, 0.3 + r() * 0.4, -1], lerp(0.15, 0.36, t), 0.03, 4); return s;
  },
  magic(t, st) { // moth-lynx: hovers, many tails, ring halo
    const s = quad(base(t, { H: lerp(0.46, 0.86, t), R: lerp(0.23, 0.26, t), waist: 0.68, hip: 0.8, legR: lerp(0.058, 0.066, t), snout: lerp(0.22, 0.42, t), nose: 0.3, head: lerp(0.29, 0.25, t), tail: lerp(0.7, 1.5, t), tailR: 0.075, tailT: 0.3, tailUp: 0.5, eye: lerp(0.36, 0.26, t), fang: 0.12, neckR: 0.12 })), { h, y, z } = s.hd, { L, H, R } = s.p;
    earsOf(s, lerp(1.1, 1.9, t), 0.5, 0, 2);
    for (const d of [-1, 1]) { s.horn(2, 'head', [[d * h * 0.2, y + h * 0.7, z + h * 0.3], [d * h * 0.6, y + h * 1.4, z + h * 0.6], [d * h * 1.1, y + h * 1.65, z + h * 0.3]], h * 0.05, 0.012, 5); 
      if (st > 1) { const c = d < 0 ? 'L' : 'R', w = [0, 0, 0.55, 0.95, 1.3, 1.65][st], a = [d * R * 0.5, H + R * 0.8, L * 0.25]; s.bone('wa' + c, 'chest', a); s.bone('wb' + c, 'wa' + c, [d * w * 0.5, H + R + w * 0.3, L * 0.2]); s.bone('wc' + c, 'wb' + c, [d * w * 0.8, H + R + w * 0.45, L * 0.15]); const V = [[a, 'wa' + c], [[d * w * 0.55, H + R + w * 0.72, L * 0.35], 'wb' + c], [[d * w * 1.05, H + R + w * 0.78, L * 0.2], 'wc' + c], [[d * w * 1.1, H + R + w * 0.35, -L * 0.05], 'wc' + c], [[d * w * 0.62, H + R + w * 0.1, -L * 0.1], 'wb' + c], [[d * w * 0.85, H + R - w * 0.25, -L * 0.35], 'wb' + c], [[d * w * 0.45, H + R - w * 0.5, -L * 0.45], 'wa' + c]]; s.sheet(3, V, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [0, 4, 6], [4, 5, 6]]); s.ball(2, 'wc' + c, [d * w * 0.9, H + R + w * 0.55, L * 0.13], w * 0.075, 1, 1, 0.35); s.ball(2, 'wb' + c, [d * w * 0.62, H + R - w * 0.18, -L * 0.24], w * 0.05, 1, 1, 0.35); for (const [i, j] of [[0, 1], [1, 2], [2, 3], [4, 5], [5, 6]]) s.horn(2, [V[i][1], V[j][1]], [V[i][0], V[j][0]], 0.014, 0.01, 4); } }
    const n = [0, 1, 1, 2, 3, 4][st]; for (let i = 1; i < n + 1; i++) for (const d of [-1, 1]) { const a = d * i * 0.3, pts = []; for (let k = 0; k < 7; k++) { const q = k / 6; pts.push([Math.sin(a) * q * s.p.tail * 0.95, H + R * 0.2 + Math.sin(q * 2.6) * s.p.tail * 0.42 - i * 0.03, -L / 2 - R * 0.5 - q * s.p.tail * 0.85 * Math.cos(a)]); } s.horn(0, ['tail0', 'tail1', 'tail1', 'tail2', 'tail3', 'tail4', 'tail4'], pts, 0.055, 0.045, 7); s.ball(2, 'tail4', pts[6], 0.075); }
    s.ball(2, 'tail4', s.tip, 0.09); s.bone('halo', 'chest', [0, H + R + lerp(0.42, 0.72, t), L * 0.1]); const hr = lerp(0.2, 0.62, t), hc = new THREE.Matrix4().makeRotationX(1.25).setPosition(0, H + R + lerp(0.42, 0.72, t), L * 0.1); s.geo(2, 'halo', new THREE.TorusGeometry(hr, 0.018, 5, 40), hc); for (let i = 0; i < 3 + st; i++) { const a = i / (3 + st) * 6.283; s.geo(2, 'halo', new THREE.OctahedronGeometry(0.045 + t * 0.03), new THREE.Matrix4().makeTranslation(Math.cos(a) * hr, Math.sin(a) * hr, 0).premultiply(hc)); } return s;
  },
  sky(t, st, o = {}) { // giant eagle
    const s = new Sculpt(), H = lerp(0.42, 0.78, t), R = lerp(0.27, 0.32, t), h = lerp(0.24, 0.2, t), span = lerp(0.75, 2.3, t), hy = H + R * lerp(1.1, 1.75, t), hz = R * lerp(0.6, 1.15, t), r = rng(9 + st); s.p = { H, R, L: 0.6 };
    s.bone('root', null, [0, 0, 0]); s.bone('hips', 'root', [0, H, -0.1]); s.bone('chest', 'hips', [0, H + R * 0.25, R * 0.35]); s.bone('neck', 'chest', [0, H + R * 0.7, R * 0.7]); s.bone('head', 'neck', [0, hy, hz]); s.bone('jaw', 'head', [0, hy - h * 0.3, hz + h * 0.5]);
    s.add(0, ell('hips', [0, H, -R * 0.35], [R * 0.78, R * 0.76, R * 1.15]), ell('chest', [0, H + R * 0.22, R * 0.3], [R * 0.98, R * 1.0, R * 1.05]), cap('neck', [0, H + R * 0.6, R * 0.62], [0, hy - h * 0.2, hz - h * 0.25], R * 0.58, h * 0.72), ell('head', [0, hy, hz], [h * 0.76, h * 0.74, h * 0.94]));
    const bl = o.beak || 1; s.horn(1, 'head', [[0, hy - h * 0.02, hz + h * 0.62], [0, hy - h * 0.0, hz + h * (0.8 + 0.5 * bl)], [0, hy - h * 0.2 * (bl > 2 ? 2.5 : 1), hz + h * (0.9 + 0.85 * bl)], [0, hy - h * (bl > 2 ? 1.1 : 0.62), hz + h * (0.85 + 0.95 * bl)]], h * (bl > 2 ? 0.14 : 0.36), 0.01, 8); s.horn(1, 'jaw', [[0, hy - h * 0.3, hz + h * 0.55], [0, hy - h * 0.36, hz + h * (0.7 + 0.72 * bl)]], h * (bl > 2 ? 0.08 : 0.2), 0.01, 6);
    for (const d of [-1, 1]) {
      const c = d < 0 ? 'L' : 'R', er = h * lerp(0.28, 0.19, t); s.ball(4, 'head', [d * h * 0.58, hy + h * 0.12, hz + h * 0.5], er, 0.7, 1, 1); s.ball(7, 'head', [d * h * (0.58 + er / h * 0.42), hy + h * 0.12, hz + h * 0.5 + er * 0.4], er * 0.62, 0.6, 1, 0.9);
      if (!o.plain) { s.add(0, cap('head', [d * h * 0.35, hy + h * 0.42, hz + h * 0.2], [d * h * 0.5, hy + h * 0.32, hz + h * 0.72], h * 0.16, h * 0.08)); for (let i = 0; i < 2 + st; i++) leaf(s, i % 2 ? 2 : 0, 'head', [d * h * 0.35, hy + h * 0.55, hz - h * 0.25], [d * (0.25 + i * 0.12), 0.75 - i * 0.12, -1], h * lerp(0.7, 2.1, t) * (1 - i * 0.08), h * 0.16); }
      const lx = d * R * 0.5; s.bone('ba' + c, 'hips', [lx, H - R * 0.3, -0.05]); s.bone('bb' + c, 'ba' + c, [lx, H * 0.42, -0.1]); s.bone('bc' + c, 'bb' + c, [lx, 0.06, -0.02]); s.add(0, cap('ba' + c, [lx, H - R * 0.35, -0.05], [lx, H * 0.46, -0.08], R * 0.36, R * 0.17)); s.horn(1, 'bb' + c, [[lx, H * 0.46, -0.08], [lx, 0.07, -0.02]], 0.04, 0.034, 6);
      for (const a of [-0.5, 0, 0.5, 3.14]) s.horn(1, 'bc' + c, [[lx, 0.07, -0.02], [lx + Math.sin(a) * 0.12, 0.06, -0.02 + Math.cos(a) * 0.13], [lx + Math.sin(a) * 0.17, 0.0, -0.02 + Math.cos(a) * 0.2]], 0.033, 0.004, 5);
      if (o.plain) continue;
      const y = H + R * 0.75, z = R * 0.45, a = [d * R * 0.7, y, z], e = [d * (R * 0.7 + span * 0.34), y + span * 0.05, z + span * 0.05], w = [d * (R * 0.7 + span * 0.66), y + span * 0.07, z + span * 0.02]; s.bone('wa' + c, 'chest', a); s.bone('wb' + c, 'wa' + c, e); s.bone('wc' + c, 'wb' + c, w); s.add(0, cap('wa' + c, a, e, R * 0.27, R * 0.15), cap('wb' + c, e, w, R * 0.15, R * 0.09));
      const F = 9 + st * 2; for (let i = 0; i < F; i++) { const q = i / (F - 1), P = q < 0.45 ? a.map((v, k) => lerp(v, e[k], q / 0.45)) : e.map((v, k) => lerp(v, w[k], Math.min(1, (q - 0.45) / 0.42))), b = q < 0.4 ? 'wa' + c : q < 0.72 ? 'wb' + c : 'wc' + c, fan = smooth(0.6, 1, q) * 1.35, l = span * lerp(0.4, 0.62, smooth(0.3, 0.95, q)); for (const [k, m, sl] of [[1, 0, q > 0.7 ? 2 : 3], [0.6, 0.02, 0]]) leaf(s, sl === 2 && i % 2 ? 3 : sl, b, [P[0], P[1] + m, P[2] - m], [d * Math.sin(fan), 0, -Math.cos(fan)], l * k, span * 0.058, 0.18); }
    }
    s.bone('tail0', 'hips', [0, H + R * 0.05, -R * 1.2]); if (!o.plain) for (let i = 0; i < 7; i++) { const a = (i - 3) * 0.2; leaf(s, i % 2 ? 2 : 3, 'tail0', [0, H + R * 0.02, -R * 1.2], [Math.sin(a), 0.02, -Math.cos(a)], lerp(0.36, 0.85, t), 0.075, 0.1); } s.hd = { h, y: hy, z: hz, sn: h }; return s;
  },
};

const CRITTERS = {
  sheep() { const s = quad(base(0.35, { R: 0.3, hip: 0.95, waist: 0.95, claw: 0, fang: 0, tail: 0.12, tailR: 0.07, H: 0.5, L: 0.5, neckUp: 0.22, neckF: 0.26, neckR: 0.13, head: 0.16, snout: 0.7, eye: 0.16, legR: 0.045 })), r = rng(3); const w = []; for (let i = 0; i < 26; i++) { const a = r() * 6.28, b = r() * 1.9 - 0.4, z = (r() - 0.5) * 0.66; w.push(ell(z > 0.1 ? 'chest' : z > -0.1 ? 'spine' : 'hips', [Math.cos(a) * Math.cos(b) * 0.21, 0.55 + Math.sin(b) * 0.2, z], [0.15, 0.14, 0.15])); } s.add(5, ...w); earsOf(s, 0.1, 1.1, 0, 0); return s; },
  kiwi() { return LINES.sky(0, 1, { plain: 1, beak: 3.4 }); },
  weta() { const s = new Sculpt(); s.p = { H: 0.4, R: 0.2, L: 0.6 }; s.bone('root', null, [0, 0, 0]); s.bone('hips', 'root', [0, 0.4, -0.2]); s.bone('chest', 'hips', [0, 0.42, 0.15]); s.bone('head', 'chest', [0, 0.42, 0.42]); s.bone('jaw', 'head', [0, 0.36, 0.56]);
    s.add(0, ell('hips', [0, 0.42, -0.3], [0.19, 0.18, 0.38]), ell('chest', [0, 0.44, 0.14], [0.2, 0.18, 0.2]), ell('head', [0, 0.42, 0.42], [0.16, 0.17, 0.15])); for (let i = 0; i < 6; i++) s.geo(1, 'hips', new THREE.TorusGeometry(0.175 - Math.abs(i - 2) * 0.012, 0.022, 5, 18, 3.4), new THREE.Matrix4().makeRotationZ(-0.13).setPosition(0, 0.43, -0.08 - i * 0.1));
    for (const d of [-1, 1]) { const c = d < 0 ? 'L' : 'R'; s.ball(4, 'head', [d * 0.12, 0.47, 0.5], 0.045); s.horn(1, 'jaw', [[d * 0.08, 0.36, 0.52], [d * 0.12, 0.3, 0.68], [d * 0.02, 0.26, 0.74]], 0.03, 0.005, 5); s.horn(1, 'head', [[d * 0.05, 0.55, 0.5], [d * 0.2, 0.85, 0.8], [d * 0.45, 0.8, 1.15]], 0.012, 0.004, 4); [['fa', 0.25, 0.4], ['ma', 0.05, 0.02], ['ba', -0.15, -0.55]].forEach(([b, z, f], i) => { const k = i === 2 ? 1.5 : 1; s.bone(b + c, 'chest', [d * 0.14, 0.4, z]); s.horn(1, b + c, [[d * 0.14, 0.4, z], [d * 0.42 * (k * 0.8), 0.62 * k, lerp(z, z + f, 0.45)], [d * 0.55, 0.02, z + f]], i === 2 ? 0.055 : 0.032, 0.012, 6); }); } return s; },
};

export const HUMAN_LOOKS = {}; // filled by callers when they want named looks
function human(o = {}) {
  const s = new Sculpt(); s.p = { H: 0.9, R: 0.2, L: 0.2 }; const B = (n, p, a) => s.bone(n, p, a), f = o.fem ? 1 : 0, big = o.big || 0;
  B('root', null, [0, 0, 0]); B('hips', 'root', [0, 0.93, 0]); B('spine', 'hips', [0, 1.08, 0]); B('chest', 'spine', [0, 1.26, 0]); B('neck', 'chest', [0, 1.45, 0]); B('head', 'neck', [0, 1.54, 0.01]);
  s.add(5, cap('chest', [-0.1 - big * 0.04, 1.33, 0], [0.1 + big * 0.04, 1.33, 0], 0.115 + big * 0.03), cap('spine', [0, 1.24, 0], [0, 1.05, 0], 0.13 + big * 0.05, 0.115 + big * 0.06), cap('hips', [-0.06, 0.95, 0], [0.06, 0.95, 0], 0.125 + big * 0.04));
  s.add(5, cap('hips', [0, 0.98, 0], [0, 0.78, 0], 0.13, 0.17 + (o.robe ? 0.06 : 0))); if (o.robe) s.add(5, cap('hips', [0, 0.8, 0], [0, 0.34, 0], 0.17, 0.23));
  s.add(8, ell('head', [0, 1.7, -0.02], [0.125, 0.125, 0.135]), cap('head', [0, 1.66, -0.08], [0, f ? 1.36 : 1.58, -0.11], 0.1, 0.05)); for (const d of [-1, 1]) s.add(8, cap('head', [d * 0.05, 1.79, 0.07], [d * 0.1, 1.68, 0.09], 0.05, 0.026)); if (o.bun) s.add(8, ell('head', [0, 1.8, -0.13], [0.065, 0.065, 0.065]));
  if (o.beard) s.add(8, cap('head', [0, 1.57, 0.085], [0, 1.47, 0.09], 0.055, 0.03));
  s.add(0, ell('head', [0, 1.645, 0.018], [0.103, 0.125, 0.115]), cap('neck', [0, 1.42, 0], [0, 1.56, 0], 0.05), ell('head', [0, 1.62, 0.128], [0.016, 0.022, 0.022]), ell('head', [0, 1.57, 0.05], [0.07, 0.05, 0.07]));
  for (const d of [-1, 1]) { const c = d < 0 ? 'L' : 'R'; s.ball(9, 'head', [d * 0.043, 1.655, 0.112], 0.021, 1, 0.85, 0.6); s.ball(7, 'head', [d * 0.043, 1.655, 0.121], 0.012, 1, 1.1, 0.6);
    B('ua' + c, 'chest', [d * 0.17, 1.36, 0]); B('la' + c, 'ua' + c, [d * 0.23, 1.1, 0]); B('ha' + c, 'la' + c, [d * 0.26, 0.86, 0.02]); s.add(6, cap('ua' + c, [d * 0.16, 1.36, 0], [d * 0.23, 1.1, 0], 0.064, 0.05), cap('la' + c, [d * 0.23, 1.1, 0], [d * 0.255, 0.92, 0.015], 0.052, 0.042)); s.add(0, ell('ha' + c, [d * 0.265, 0.83, 0.025], [0.034, 0.052, 0.042]));
    B('ul' + c, 'hips', [d * 0.085, 0.9, 0]); B('ll' + c, 'ul' + c, [d * 0.095, 0.49, 0.01]); B('fo' + c, 'll' + c, [d * 0.1, 0.08, 0]); s.add(6, cap('ul' + c, [d * 0.085, 0.88, 0], [d * 0.095, 0.49, 0.01], 0.088, 0.062), cap('ll' + c, [d * 0.095, 0.49, 0.01], [d * 0.1, 0.24, 0], 0.062, 0.05)); s.add(1, cap('ll' + c, [d * 0.1, 0.3, 0], [d * 0.1, 0.1, 0], 0.066, 0.056), cap('fo' + c, [d * 0.1, 0.055, -0.02], [d * 0.105, 0.045, 0.13], 0.058, 0.045)); }
  s.res = { 0: 64, 8: 26, 5: 34, 6: 48, 1: 34 };
  s.geo(1, 'hips', new THREE.TorusGeometry(0.135 + big * 0.05, 0.022, 6, 20), new THREE.Matrix4().makeRotationX(Math.PI / 2).setPosition(0, 1.0, 0)); s.geo(5, 'neck', new THREE.TorusGeometry(0.085, 0.036, 7, 18), new THREE.Matrix4().makeRotationX(1.45).setPosition(0, 1.44, 0.005));
  if (o.hat) { s.geo(6, 'head', new THREE.CylinderGeometry(0.21, 0.23, 0.018, 20), new THREE.Matrix4().makeTranslation(0, 1.755, 0)); s.geo(6, 'head', new THREE.CylinderGeometry(0.1, 0.13, 0.11, 16), new THREE.Matrix4().makeTranslation(0, 1.81, 0)); }
  if (o.pack) { s.geo(1, 'chest', new THREE.CapsuleGeometry(0.125, 0.16, 5, 12), new THREE.Matrix4().makeScale(1, 1, 0.72).setPosition(0, 1.22, -0.19)); s.geo(6, 'chest', new THREE.CapsuleGeometry(0.055, 0.26, 4, 10), new THREE.Matrix4().makeRotationZ(Math.PI / 2).setPosition(0, 1.42, -0.19)); }
  if (o.cloak) { const V = [], T = []; for (let j = 0; j < 7; j++) for (let i = 0; i < 9; i++) { const a = (i / 8 - 0.5) * lerp(2.5, 2.2, j / 6), y = lerp(1.44, 0.42, j / 6), r = lerp(0.13, 0.33, Math.pow(j / 6, 0.8)); V.push([[Math.sin(a) * r * 1.05, y, -Math.cos(a) * r - 0.0], j < 2 ? 'chest' : j < 4 ? 'spine' : 'hips']); if (i && j) { const k = j * 9 + i; T.push([k - 10, k - 1, k - 9], [k - 9, k - 1, k]); } } s.sheet(6, V, T); }
  return s;
}

// ---- Skin material -------------------------------------------------------------------------
const PAT = /* glsl */`
uniform vec3 uA,uB,uC,uH,uGl,uE; uniform float uPat,uPS,uGlow,uFlash,uDis,uRimA; varying vec3 vRest; varying float vSl; float gS; vec3 gEm; float gRo;
float n3(vec3 p){ return texture2D(uNoise,p.xy*.5+p.z*.31).r*.5+texture2D(uNoise,p.zy*.5-p.x*.27).r*.5; }
float pat(vec3 p,out float g){ g=0.; p*=uPS; float n=n3(p*.6);
  if(uPat<.5) return smoothstep(.5,.6,n)*.35;
  if(uPat<1.5){ float s=sin((p.z*1.0+abs(p.x)*.5)*15.+n*9.); return smoothstep(.25,.5,s)*smoothstep(-.1,.25,p.y-.35); }
  if(uPat<2.5){ float c=texture2D(uNoise,p.zy*.23+p.x*.05).b; return smoothstep(.36,.26,c); }
  if(uPat<3.5){ vec2 q=vec2(p.z*11.+p.x*3.,p.y*13.); q.x+=step(1.,mod(q.y,2.))*.5; vec2 f=fract(q)-.5; float d=length(f*vec2(1.,.8)+vec2(0.,.2)); return smoothstep(.36,.52,d)*.8; }
  if(uPat<4.5){ float v=abs(n3(p*.9+4.)-.5); g=smoothstep(.035,.0,v); return smoothstep(.12,.03,v)*.8; }
  if(uPat<5.5){ float s=texture2D(uNoise,p.zy*.8).a; g=smoothstep(.70,.80,s)*1.3; return smoothstep(.38,.62,n); }
  float w=sin(length(p.zy-vec2(.2,.7))*24.+n*8.); g=smoothstep(.86,.99,w)*.6; return smoothstep(.1,.5,w)*.9; }`;
export const COLS = ['uA', 'uB', 'uC', 'uH', 'uGl', 'uE'];
export function skinMaterial(c) {
  const u = { uPat: { value: c.pat || 0 }, uPS: { value: c.ps || 1 }, uGlow: { value: c.glow ?? 1 }, uFlash: { value: 0 }, uDis: { value: 0 }, uRimA: { value: 0.35 } }; for (const k of COLS) u[k] = { value: new THREE.Color(c[k] || '#888') };
  const m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.6, envMapIntensity: 0.7 }); m.userData.u = u;
  return patch(m, {
    key: 'skin', uniforms: u, vHead: 'attribute float aSlot; varying vec3 vRest; varying float vSl;', fHead: PAT,
    afterBegin: 'vRest=position; vSl=aSlot; if(aSlot>1.5&&aSlot<3.5) transformed+=vec3(sin(uTime*5.+position.y*9.),cos(uTime*4.3+position.z*8.),sin(uTime*4.7+position.x*7.))*.011;',
    color: `gS=floor(vSl+.5); gEm=vec3(0.); gRo=.62; float dn=n3(vRest*3.1); if(uDis>0.&&n3(vRest*1.7)*.8+dn*.2<uDis*1.05-.02) discard;
      if(gS<.5){ float g; float p=pat(vRest,g); vec3 col=mix(uA,uB,p); vec3 nr=normalize(cross(dFdx(vRest),dFdy(vRest))); float up=nr.y*(gl_FrontFacing?1.:1.); col=mix(col,uC,smoothstep(-.05,-.75,-abs(up)*sign(.42-vRest.y))*0.+smoothstep(.55,.25,vRest.y)*.0); diffuseColor.rgb=col*(.80+.42*dn); gEm=uGl*g*uGlow*1.6; }
      else if(gS<1.5){ diffuseColor.rgb=uH*(.7+.6*dn); gRo=.42; } else if(gS<2.5){ diffuseColor.rgb=uGl*.55; gEm=uGl*uGlow*(1.25+.45*sin(uTime*3.+vRest.y*7.+vRest.z*5.)); gRo=.2; }
      else if(gS<3.5){ diffuseColor.rgb=mix(uB,uGl,.22)*(.75+.5*dn); gEm=uB*uSunCol*.05+uGl*uGlow*.12; gRo=.5; } else if(gS<4.5){ diffuseColor.rgb=uE; gEm=uE*.55; gRo=.15; } else if(gS<5.5) { diffuseColor.rgb=uB*(.78+.44*dn); gRo=.85; } else if(gS<6.5){ diffuseColor.rgb=uC*(.78+.44*dn); gRo=.85; } else if(gS<7.5){ diffuseColor.rgb=vec3(.004); gRo=.08; } else if(gS<8.5){ diffuseColor.rgb=uE*(.6+.8*dn); gRo=.7; } else diffuseColor.rgb=vec3(.85);`,
    rough: 'roughnessFactor=gRo;',
    emissive: 'if(gS<.5){ vec3 wn=inverseTransformDirection(normal,viewMatrix); diffuseColor.rgb=mix(diffuseColor.rgb,uC,smoothstep(-.05,-.7,wn.y)*.75); } totalEmissiveRadiance+=gEm; if(uDis>0.) totalEmissiveRadiance+=uGl*6.*smoothstep(.10,.0,n3(vRest*1.7)*.8+dn*.2-uDis*1.05+.02);',
    end: 'float fr=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.); outgoingLight+=(uAmb*1.1+uSunCol*.10*terrainSun(vWPos))*fr*uRimA*(gS<.5?1.:.6); outgoingLight=mix(outgoingLight,vec3(3.2)+uGl*2.,uFlash);',
  });
}

const cache = new Map();
/** kind is an element line, a critter, or 'human'. Geometry is built once and shared. */
export function sculpted(kind, stage = 1, opt = {}) {
  const key = kind + stage + JSON.stringify(opt); if (cache.has(key)) return cache.get(key);
  const s = kind === 'human' ? human(opt) : CRITTERS[kind] ? CRITTERS[kind]() : LINES[kind]((stage - 1) / 4, stage); const k = kind === 'human' ? 0.05 : 0.13;
  const g = s.build(k, kind === 'human' ? 48 : 60); g.meta = { p: s.p, hd: s.hd, kind, stage }; cache.set(key, g); return g;
}

// ---- Rig and procedural animation ------------------------------------------------------------
const bell = (t, a, b, c) => smooth(a, b, t) * (1 - smooth(b, c, t));
export class Rig {
  constructor(kind, stage, colours, scale = 1, opt) {
    const g = sculpted(kind, stage, opt); this.kind = kind; this.stage = stage; this.meta = g.meta; this.mat = skinMaterial(colours); this.b = {}; const bones = [];
    for (const q of g.bones) { const b = new THREE.Bone(); b.name = q.n; const p = q.parent && g.bones.find((e) => e.n === q.parent); b.position.set(...(p ? q.at.map((v, i) => v - p.at[i]) : q.at)); b.userData.y = b.position.y; if (q.parent) this.b[q.parent].add(b); this.b[q.n] = b; bones.push(b); }
    this.mesh = new THREE.SkinnedMesh(g.geo, this.mat); this.mesh.add(bones[0]); this.mesh.bind(new THREE.Skeleton(bones)); this.mesh.castShadow = this.mesh.receiveShadow = true; this.mesh.frustumCulled = false;
    this.obj = new THREE.Group(); this.obj.add(this.mesh); this.scale = scale; this.mesh.scale.setScalar(scale); this.ph = Math.random() * 6; this.t = Math.random() * 9; this.k = { air: 0, fly: 0, swim: 0, sleep: 0, run: 0, sit: 0 }; this.wings = !!this.b.waL;
    const h = g.meta.hd; this.height = (h ? h.y + h.h : 1.8) * scale; this.radius = Math.max(0.35, (g.meta.p.L * 0.5 + 0.3) * scale * 0.8);
  }
  set(n, x = 0, y = 0, z = 0) { const b = this.b[n]; if (b) b.rotation.set(x, y, z); }
  headPos(v) { return this.b.head.getWorldPosition(v); }
  setColours(c) { const u = this.mat.userData.u; for (const k of COLS) if (c[k]) u[k].value.set(c[k]); if (c.pat !== undefined) u.uPat.value = c.pat; if (c.ps) u.uPS.value = c.ps; if (c.glow !== undefined) u.uGlow.value = c.glow; }
  /** st: speed, air, fly, swim, sleep, turn, vy, atk{type,t,side}, stun */
  update(dt, st) {
    this.t += dt; const k = this.k, T = this.t, sp = st.speed || 0, sc = this.scale; for (const n of ['air', 'fly', 'swim', 'sleep', 'sit']) k[n] = damp(k[n], st[n] ? 1 : 0, 8, dt); k.run = damp(k.run, clamp(sp / (6.5 * Math.sqrt(sc))), 9, dt);
    this.ph += dt * (sp / Math.max(0.45, sc) * (this.kind === 'human' ? 1.45 : 2.0)) + dt * 0.001; if (this.kind === 'human') return this._human(dt, st); if (this.kind === 'weta') return this._weta(st); if (this.b.halo) this.b.halo.rotation.set(Math.sin(T) * 0.12, 0, T * 0.7);
    const bird = this.kind === 'sky' || this.kind === 'kiwi', mv = clamp(sp / 1.2) * (1 - k.air) * (1 - k.swim), P = this.ph, run = k.run, br = Math.sin(T * 1.9) * 0.02, sl = k.sleep, hop = this.kind === 'magic' ? 0.12 + Math.sin(T * 1.6) * 0.05 : 0, H = this.meta.p.H;
    let ry = 0, rx = 0, rz = clamp(-(st.turn || 0) * 0.07, -0.3, 0.3) * (0.4 + k.fly), oy = hop * (1 - sl), oz = 0, neck = 0, head = 0, jaw = 0, spine = 0, legF = [0, 0], legB = [0, 0], foreAdd = 0; const a = st.atk;
    oy += Math.abs(Math.sin(P * (run > 0.6 ? 0.5 : 1))) * 0.06 * mv * (1 + run); spine += Math.sin(P) * 0.10 * mv * run; rx += Math.sin(P + 0.6) * 0.05 * mv * run;
    rx += k.fly * clamp(-(st.vy || 0) * 0.03, -0.5, 0.6) + k.air * (1 - k.fly) * clamp(-(st.vy || 0) * 0.022, -0.35, 0.4); if (k.swim > 0.01) { rx += k.swim * clamp(-(st.vy || 0) * 0.05, -0.8, 0.8); }
    if (a) { const t = a.t, s = a.side || 0; switch (a.type) {
      case 'claw': { const w = bell(t, 0, 0.22, 0.42), q = bell(t, 0.24, 0.45, 0.9); rx += -0.28 * w + 0.16 * q; legF[s] += -1.5 * bell(t, 0, 0.3, 0.7) + 0.7 * q; ry += (s ? 1 : -1) * (0.35 * w - 0.5 * q); oz += 0.3 * q; neck += 0.2 * q; jaw += 0.4 * q; break; }
      case 'bite': { const w = bell(t, 0, 0.25, 0.4), q = bell(t, 0.28, 0.42, 0.85); neck += -0.5 * w + 0.5 * q; head += -0.2 * w + 0.1 * q; jaw += 0.9 * bell(t, 0.05, 0.3, 0.5); oz += -0.12 * w + 0.4 * q; break; }
      case 'slam': { const w = bell(t, 0, 0.35, 0.55), q = bell(t, 0.42, 0.55, 1); rx += -0.75 * w + 0.12 * q; oy += 0.35 * w; legF[0] += -0.9 * w; legF[1] += -0.9 * w; neck += -0.3 * w + 0.4 * q; jaw += 0.5 * q; break; }
      case 'spin': { ry += smooth(0.1, 0.8, t) * Math.PI * 2; rz += 0.25 * bell(t, 0, 0.4, 0.9); oy += 0.25 * bell(t, 0, 0.4, 0.8); jaw += 0.3; break; }
      case 'cast': { const w = bell(t, 0, 0.4, 1); neck += -0.45 * w; head += -0.35 * w; jaw += 0.8 * w; rx += -0.12 * w; break; }
      case 'roar': { const w = smooth(0, 0.18, t) * (1 - smooth(0.82, 1, t)); neck += -0.25 * w; head += (-0.35 + Math.sin(T * 38) * 0.03) * w; jaw += 0.95 * w; rx += -0.1 * w; foreAdd = 0.2 * w; break; }
      case 'dash': { const w = bell(t, 0, 0.3, 1); neck += 0.35 * w; rx += 0.1 * w; legF[0] -= 0.9 * w; legF[1] -= 0.9 * w; legB[0] += 0.8 * w; legB[1] += 0.8 * w; break; } } }
    if (st.stun) { neck += 0.4; head += 0.25 + Math.sin(T * 3) * 0.1; oy -= 0.1; }
    const root = this.b.root; root.position.set(0, oy - sl * (bird ? H * 0.42 : H * 0.62), oz); root.rotation.set(rx, ry, rz + sl * 0.12); this.set('spine', spine, 0, 0); this.set('chest', br - spine * 0.6, clamp((st.turn || 0) * 0.05, -0.25, 0.25), 0);
    this.set('neck', neck + br + sl * 0.95 + mv * 0.12 * run - Math.sin(P) * 0.05 * mv + k.fly * 0.15 + k.swim * 0.35, clamp((st.turn || 0) * 0.08, -0.4, 0.4) + (st.look || 0) * 0.5 + sl * 0.5, 0); this.set('head', head - neck * 0.35 + sl * 0.2 - k.swim * 0.2 + Math.sin(T * 0.7) * 0.05, (st.look || 0) * 0.5 + Math.sin(T * 0.43) * 0.1 * (1 - mv), Math.sin(T * 0.31) * 0.06); this.set('jaw', jaw * 0.55 + 0.03);
    for (let i = 0; i < 5; i++) this.set('tail' + i, (bird ? -k.fly * 0.1 : Math.sin(T * 1.3 - i * 0.6) * 0.05 - sl * 0.12) + (k.air * 0.05), Math.sin(T * (1.4 + run * 4 + k.swim * 3) - i * 0.75) * (0.10 + 0.1 * run + 0.24 * k.swim) - clamp((st.turn || 0) * 0.06, -0.3, 0.3) + sl * 0.5, 0);
    const gal = smooth(0.55, 0.85, run), of = [0, Math.PI * (1 - gal * 0.86)], ob = [Math.PI * (1 - gal * 0.1), Math.PI * gal * 1.05], A = 0.5 + run * 0.35, tuck = Math.max(k.air * 0.8, k.swim), hang = k.fly;
    ['L', 'R'].forEach((c, i) => { const w = clamp(sp / 1.2) * (1 - tuck), f = P + of[i], b = P + ob[i]; this.set('fa' + c, legF[i] - Math.sin(f) * A * w + tuck * (0.55 + hang * 0.5) - sl * 1.25 + foreAdd * 0, 0, (i ? 1 : -1) * k.swim * 0.3); this.set('fb' + c, Math.max(0, Math.cos(f)) * A * 1.2 * w + tuck * (0.4 - k.swim * 0.6) + sl * 0.3 - legF[i] * 0.4); this.set('fc' + c, -Math.max(0, Math.cos(f)) * 0.3 * w + tuck * 0.5 + sl * 0.9);
      this.set('ba' + c, legB[i] - Math.sin(b) * A * w + tuck * (bird ? 1.05 : 0.6) - sl * 1.0, 0, 0); this.set('bb' + c, bird ? Math.max(0, Math.cos(b)) * w + tuck * 0.4 + sl * 1.7 : Math.max(0, Math.cos(b)) * A * w + tuck * 0.35 + sl * 0.2); this.set('bc' + c, -Math.max(0, Math.cos(b)) * 0.25 * w + tuck * 0.7 + sl * 0.75); });
    if (this.wings) { const flapRate = lerp(5.2, 3.1, clamp(sc / 3)) * (st.boost ? 1.7 : 1), glide = st.glide ? 0.25 : 1, fl = Math.sin(T * flapRate), fl2 = Math.sin(T * flapRate - 0.9), open = Math.max(k.fly, k.air * 0.55, a && (a.type === 'roar' || a.type === 'slam' || a.type === 'spin') ? bell(a.t, 0, 0.35, 1) : 0, st.stun ? 0.3 : 0); this.open = open; const moth = this.kind === 'magic', rest = moth ? 0.35 : 1;
      ['L', 'R'].forEach((c, i) => { const d = i ? 1 : -1, f = 1 - open; this.set('wa' + c, 0, d * f * (bird ? 1.15 : 0.95) * rest, d * (open * (fl * 0.62 * glide + 0.12) + f * (bird ? -0.35 : 0.35) * rest + br * 2)); this.set('wb' + c, 0, d * f * (bird ? -2.25 : 0.55) * rest, d * (open * fl2 * 0.42 * glide - f * (bird ? 0.05 : 0.7) * rest)); this.set('wc' + c, 0, d * f * (bird ? 2.0 : 0.85) * rest, d * (open * fl2 * 0.3 * glide - f * 0.15 * rest)); }); }
  }
  _weta(st) { const P = this.ph * 1.4, w = clamp((st.speed || 0) / 1), a = st.atk; this.b.root.position.y = Math.abs(Math.sin(P)) * 0.04 * w; this.b.root.rotation.x = a ? -0.5 * bell(a.t, 0, 0.35, 0.6) + 0.2 * bell(a.t, 0.4, 0.6, 1) : 0; ['fa', 'ma', 'ba'].forEach((n, i) => ['L', 'R'].forEach((c, j) => this.set(n + c, -Math.sin(P + (i + j) * Math.PI) * 0.35 * w, 0, (j ? 1 : -1) * Math.max(0, Math.cos(P + (i + j) * Math.PI)) * 0.25 * w))); this.set('head', Math.sin(this.t * 2) * 0.08); this.set('jaw', a ? 0.4 : 0); }
  _human(dt, st) {
    const k = this.k, T = this.t, P = this.ph, sp = st.speed || 0, mv = clamp(sp / 1.4) * (1 - k.air) * (1 - k.swim), run = clamp((sp - 2.5) / 5), A = lerp(0.45, 0.95, run), br = Math.sin(T * 1.7) * 0.018, a = st.atk; let lx = 0, cy = 0, aR = [0, 0, 0.12], aL = [0, 0, -0.12], eR = -0.2, eL = -0.2, oy = Math.abs(Math.sin(P)) * 0.05 * mv * (1 + run) - 0.02 * mv, hy = 0;
    lx = 0.05 * mv + run * 0.2 * mv; aR[0] = Math.sin(P) * A * 0.9 * mv; aL[0] = -Math.sin(P) * A * 0.9 * mv; eR -= run * 1.1 * mv; eL -= run * 1.1 * mv; const s0 = -Math.sin(P) * A * mv, s1 = Math.sin(P) * A * mv; let l0 = s0, l1 = s1, n0 = Math.max(0, Math.cos(P)) * lerp(0.5, 1.5, run) * mv, n1 = Math.max(0, -Math.cos(P)) * lerp(0.5, 1.5, run) * mv;
    if (k.air > 0.01) { l0 -= 0.5 * k.air; l1 += 0.25 * k.air; n0 += 0.9 * k.air; n1 += 0.6 * k.air; aR[2] += 0.7 * k.air; aL[2] -= 0.7 * k.air; } if (st.glide) { aR = [0, 0, 1.45]; aL = [0, 0, -1.45]; eR = eL = 0; } if (k.swim > 0.01) { lx += 1.1 * k.swim; aR[0] -= (2 + Math.sin(T * 4) * 0.9) * k.swim; aL[0] -= (2 - Math.sin(T * 4) * 0.9) * k.swim; l0 += Math.sin(T * 7) * 0.35 * k.swim; l1 -= Math.sin(T * 7) * 0.35 * k.swim; }
    if (k.sit > 0.01) { oy -= 0.52 * k.sit; l0 -= 1.45 * k.sit; l1 -= 1.35 * k.sit; n0 += 1.3 * k.sit; n1 += 1.2 * k.sit; aR[0] -= 0.6 * k.sit; aL[0] -= 0.6 * k.sit; }
    if (st.talk) { aR[0] -= 0.5 + Math.sin(T * 2.3) * 0.25; eR -= 0.7 + Math.sin(T * 3.1) * 0.3; } if (st.armed && !a) { aR[0] -= 0.35; eR -= 0.55; }
    if (a) { const t = a.t; switch (a.type) { case 'swingR': { const q = smooth(0.15, 0.5, t); cy = lerp(0.7, -0.9, q) * (1 - smooth(0.75, 1, t)); aR = [-1.35, 0, lerp(1.4, -0.7, q)]; eR = -0.25; l0 -= 0.4; n1 += 0.3; break; } case 'swingL': { const q = smooth(0.15, 0.5, t); cy = lerp(-0.8, 0.9, q) * (1 - smooth(0.75, 1, t)); aR = [-1.35, 0, lerp(-0.8, 1.4, q)]; eR = -0.25; l1 -= 0.4; break; } case 'over': { const q = smooth(0.3, 0.55, t); aR = [lerp(-3.0, -0.5, q), 0, -0.1]; aL = [lerp(-2.9, -0.5, q), 0, 0.25]; eR = eL = -0.3; lx += lerp(-0.25, 0.4, q); l0 -= 0.5; n0 += 0.5; break; } case 'thrust': { const q = bell(t, 0.1, 0.4, 0.9); aR = [-1.5, 0, 0]; eR = lerp(-1.6, 0, q); cy = -0.5 * q; l0 -= 0.7 * q; n0 += 0.5 * q; break; } case 'throw': { const q = smooth(0.25, 0.5, t); aR = [lerp(-3.1, -0.6, q), 0, 0.1]; eR = lerp(-1.2, -0.1, q); cy = lerp(0.5, -0.5, q); break; } case 'bow': { aL = [-1.55, 0, 0.1]; aR = [-1.5, 0, 0.35]; eR = -2.0; eL = 0; cy = 0.35; break; } case 'raise': { const q = bell(t, 0, 0.4, 1); aR = [-2.9 * q, 0, 0.1]; eR = -0.1; hy = -0.3 * q; break; } } }
    this.b.root.position.y = oy; this.b.root.rotation.set(0, 0, clamp(-(st.turn || 0) * 0.04, -0.2, 0.2)); this.set('spine', lx * 0.5 + br, cy * 0.4); this.set('chest', lx * 0.5, cy * 0.6 - Math.sin(P) * 0.12 * mv); this.set('head', hy - lx * 0.75 + Math.sin(T * 0.6) * 0.03, -cy * 0.7 + Math.sin(T * 0.37) * 0.15 * (1 - mv) + (st.look || 0));
    this.b.uaR.rotation.set(...aR); this.b.uaL.rotation.set(...aL); this.set('laR', eR); this.set('laL', eL); this.set('ulL', l0); this.set('ulR', l1); this.set('llL', n0); this.set('llR', n1); this.set('foL', -(l0 + n0) * 0.35); this.set('foR', -(l1 + n1) * 0.35);
  }
}
