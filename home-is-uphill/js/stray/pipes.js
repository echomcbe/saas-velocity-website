// Basalt: stone that cooled into columns, like organ pipes. The climbing walls of The Stray are built from them, and they stand in the sea and lie about on the shore.
import * as T from '../../vendor/three.module.js';
import { Wall } from '../wall.js';
import { real, texture } from '../air.js';
import { rng } from '../world.js';
const A = new URL('../../assets/isles/stray/', import.meta.url).href, V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
export const PITCH = .84;
let stuff = null;
// One drum: a column of five to seven sides between two joints, with worn edges. One metre high before it is stretched, foot at 0.
function drum(seed, open) {
  const r = rng(seed), n = [6, 6, 5, 6, 7][seed % 5], P = [], N = [], U = [], I = [], R = PITCH * .5774 * 1.03, turn = Math.PI / 6 + (r() - .5) * .16, ring = [], e = .045; for (let i = 0; i < n; i++) { const a = turn + (i + (n === 6 ? 0 : (r() - .5) * .3)) / n * 6.2832, q = R * (.95 + r() * .1); ring.push([Math.sin(a) * q, Math.cos(a) * q]); }
  const at = (x, y, z, a, b, c, u, v) => { P.push(x, y, z); const l = Math.hypot(a, b, c) || 1; N.push(a / l, b / l, c / l); U.push(u, v); return P.length / 3 - 1; }, tri = (a, b, c) => I.push(a, b, c), off = r() * 3; let walk = 0;
  for (let i = 0; i < n; i++) { const a = ring[i], b = ring[(i + 1) % n], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz), nx = dz / l, nz = -dx / l, s = Math.sign(nx * (a[0] + b[0]) + nz * (a[1] + b[1])) || 1, X = nx * s, Z = nz * s, p = t => [a[0] + dx * t, a[1] + dz * t], w = e / l, rows = [[0, -.02], [.05, 0], [.5, .006], [.95, 0], [1, -.03]], cols = [[w * .15, -.012, -.55], [w, 0, -.12], [1 - w, 0, .12], [1 - w * .15, -.012, .55]], k = [];
    // a point of the flat side: worn back a little at both long edges and at both joints
    for (const [y, out] of rows) for (const [t, back, lean] of cols) { const [x, z] = p(t), tx = dx / l, tz = dz / l; k.push(at(x + X * (out + back), y, z + Z * (out + back), X + tx * lean, y < .02 ? -.45 : y > .98 ? .6 : 0, Z + tz * lean, (walk + t * l) / 2.6 + off, y)); }
    for (let j = 0; j < 4; j++) for (let c = 0; c < 3; c++) { const o = j * 4 + c, q = [k[o], k[o + 1], k[o + 5], k[o + 4]]; if (s > 0) { tri(q[0], q[2], q[1]); tri(q[0], q[3], q[2]); } else { tri(q[0], q[1], q[2]); tri(q[0], q[2], q[3]); } } walk += l; }
  // the end of it: a shallow dish, or a low cushion
  const dish = r() < .5 ? -.03 : .025, end = (y, up) => { const c = at(0, y + dish * up, 0, 0, up, 0, off, off), m = ring.map(([x, z]) => at(x * .55, y + dish * .55 * up, z * .55, x * .3 * dish * -9, up, z * .3 * dish * -9, x * .55 / 2.6 + off, z * .55 / 2.6 + off)), o = ring.map(([x, z]) => at(x * .985, y - .028 * up, z * .985, x * .9, up, z * .9, x / 2.6 + off, z / 2.6 + off)); for (let i = 0; i < n; i++) { const j = (i + 1) % n, f = up > 0 ? tri : (a, b, d) => tri(a, d, b); f(c, m[i], m[j]); f(m[i], o[i], o[j]); f(m[i], o[j], m[j]); } }; end(1, 1); if (open) end(0, -1);
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(U, 2)); g.setIndex(I); return g;
}
export async function quarry(aniso = 4) {
  if (stuff) return stuff; const [map, normalMap] = await Promise.all([texture(A + 'stone.webp', { srgb: true, aniso }), texture(A + 'stone_n.webp', { aniso })]);
  const mat = (tint, key) => real(new T.MeshStandardMaterial({ map, normalMap, roughness: .88, metalness: 0, color: new T.Color(...tint) }), { key: 'pipe' + key, wet: .55, noMountainShade: true, head: 'float ph3(vec3 p) { p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); } float pn3(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mix(ph3(i), ph3(i + vec3(1, 0, 0)), f.x), mix(ph3(i + vec3(0, 1, 0)), ph3(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(ph3(i + vec3(0, 0, 1)), ph3(i + vec3(1, 0, 1)), f.x), mix(ph3(i + vec3(0, 1, 1)), ph3(i + 1.), f.x), f.y), f.z); }',
    // crusts of lichen, moss on what lies flat, wet black at the foot where the sea reaches
    color: 'diffuseColor.rgb = mix(vec3(.105, .098, .09) * (diffuse / .85), diffuseColor.rgb, .58); float pa = pn3(vWp * .8), pb = pn3(vWp * 3.7 + 9.), pc = pn3(vWp * 14.); float li = smoothstep(.56, .7, pb * .65 + pc * .3 + (pa - .5) * .5); vec3 lc = mix(vec3(.36, .37, .31), vec3(.42, .22, .035), step(.7, pn3(vWp * .45 + 4.))); diffuseColor.rgb = mix(diffuseColor.rgb * (.8 + .45 * pa), lc * (.7 + .5 * pc), li * .26 * smoothstep(3.5, 6., vWp.y)); float ms = smoothstep(.55, .9, vWn.y) * smoothstep(.3, .62, pa * .6 + pb * .5) * smoothstep(5., 9., vWp.y); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.045, .06, .018) * (.7 + pc), ms * .85); float sea = smoothstep(3.4, 1.6, vWp.y + pb * .8); diffuseColor.rgb *= 1. - .45 * sea; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.03, .035, .012) * (.6 + pc), smoothstep(1.5, .5, vWp.y + pb) * .7);' });
  const S = stuff = { mats: [mat([.84, .8, .74], 0), mat([.7, .67, .64], 1), mat([.96, .88, .78], 2)], drums: Array.from({ length: 10 }, (_, i) => drum(31 + i, i > 4)) }; return S;
}
export class Pipes extends Wall {
  pile(r, list, parts) {
    if (!parts.pipe0) { parts.pipeN = 15; for (let i = 0; i < 15; i++) { const g = stuff.drums[i % 5], q = parts['pipe' + i] = [{ g }]; q.mat = stuff.mats[Math.floor(i / 5)]; parts.low['pipe' + i] = g; } }
    const H = this.H, put = (x, y, z, h, yaw, s = 1, tx = 0, tz = 0) => list.push({ n: 'pipe' + Math.floor(r() * 15), m: new T.Matrix4().compose(V(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(tx, yaw, tz, 'YXZ')), V(s, h, s)), flip: false }), wave = (x, k) => Math.sin(x * .55 + k) * .5 + Math.sin(x * 1.3 + k * 2.1) * .3, row = PITCH * .866, back = x => -(Math.max(0, Math.abs(x) - 7.5) ** 1.25) * .36;
    // The front: every column is broken into drums, and each drum stands a little further out or in than the one below it.
    for (let j = 0; j < 3; j++) for (let i = -19; i <= 19; i++) { const x = (i + (j & 1) * .5) * PITCH, z0 = back(x) - j * row - .42; if (Math.abs(x) > 15.6) continue; const top = H + (j ? .15 : -.35) + wave(x, 3) * .5 - (Math.abs(x) > 9 ? (Math.abs(x) - 9) * .22 : 0); let y = -2.2 - r(), out = 0; if (j === 2) { while (y < top) { const h = Math.min(top - y + .01, 2.6 + r() * 2); put(x, y, z0, h, 0); y += h; } continue; }
      while (y < top - .12) { let h = .7 + r() * r() * 3.4; if (top - y - h < .5) h = top - y; if (j === 0) out = Math.max(-.62, Math.min(.3, out * .35 + (r() - .5) * .62 - (r() < .16 ? .5 : 0))); else out = (r() - .5) * .12; put(x + (r() - .5) * .03, y, z0 + out, h, (r() - .5) * .05); y += h; } }
    // At the foot: whole drums that came down, and splinters between them.
    for (let i = 0; i < 26; i++) { const s = i % 2 ? 1 : -1, x = s * (2.6 + r() * 11), lying = r() < .7, h = .8 + r() * 1.7; if (lying) put(x, .28, .75 + r() * 2.1, h, r() * 6.28, .7 + r() * .3, Math.PI / 2 + (r() - .5) * .2); else put(x, -.7, .35 + r() * .8, .9 + r() * 1.1, r(), .8 + r() * .2, (r() - .5) * .16, (r() - .5) * .16); }
  }
}
