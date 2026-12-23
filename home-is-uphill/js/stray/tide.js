// The tide: the sea really rises over the Neck and falls again, stone by stone. The water swells around the bar only, and is back at sea level long before the cliffs.
import * as T from '../../vendor/three.module.js';
import { many, weed, cobble } from './strand.js';
import { rng } from '../world.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const X = 24, Z = 50, R0 = 150, R1 = 330, TOP = 1.24;
const GL = `uniform float uTide; float tideAt(vec2 p) { return uTide * (1. - smoothstep(${R0.toFixed(1)}, ${R1.toFixed(1)}, length(p - vec2(${X.toFixed(1)}, ${Z.toFixed(1)})))); }\n`;
export class Tide {
  constructor(J) { this.J = J; this.k = 1; this.to = 1; this.u = { value: TOP }; this.t = 0; this.sat = 0; }
  // How full the sea is, 0 to 1, and the height of the water at a place.
  get h() { return this.k; }
  get low() { return this.k < .3; } get high() { return this.k > .55; }
  at(x, z) { return this.u.value * (1 - sm(R0, R1, Math.hypot(x - X, z - Z))); }
  // The sea and the ground under it learn about the tide.
  load() {
    const J = this.J, C = J.g.coast, me = this; if (!C || this.on) return; this.on = true; const s = C.sea, M = s.mat, G = J.g.world.groundMat, put = (t, a, b) => { if (!t.includes(a)) console.warn('tide: the sea has changed', a.slice(0, 50)); return t.replace(a, () => b); }, sea = t => { t = t.replace(/vec4 mapAt\(vec2 p\) \{([^\n]*)textureLod\(uMap, u, 0\.\); \}/, (q, a) => GL + 'vec4 mapAt(vec2 p) {' + a.replace('return max', 'vec4 r = max') + 'textureLod(uMap, u, 0.); r.x += tideAt(p); return r; }'); if (!t.includes('r.x += tideAt')) console.warn('tide: no map'); return t; };
    M.uniforms.uTide = this.u; M.vertexShader = put(sea(M.vertexShader), 'p = vec3(q.x, 0., q.y)', 'p = vec3(q.x, tideAt(q), q.y)'); M.fragmentShader = put(sea(M.fragmentShader), 'float th = vP.y + M.x;', 'float th = vP.y - tideAt(vP.xz) + M.x;'); M.fragmentShader = put(M.fragmentShader, 'vec3 fc = vec3(', 'foam *= 1. - .96 * smoothstep(.06, .3, tideAt(vP.xz)) * smoothstep(.9, .1, M.x - tideAt(vP.xz)); vec3 fc = vec3('); M.needsUpdate = true;
    // the ground: whatever asks how high it is above the sea now asks how high above the water
    G.uniforms.uTide = this.u; let f = G.fragmentShader; const i = f.indexOf('void main()'); f = GL + 'float seaY, landY, wetY;\n' + f.slice(0, i) + f.slice(i).replace(/h0 = vP\.y/, 'h0 = landY').replace(/smoothstep\(\.3, 2\.2, vP\.y/, 'smoothstep(.3, 2.2, wetY').replace(/vP\.y/g, 'seaY').replace(/void main\(\) \{/, 'void main() { landY = vP.y; seaY = vP.y - tideAt(vP.xz); wetY = seaY + tideAt(vP.xz) * .45;'); G.fragmentShader = f; G.needsUpdate = true;
    const map = s.map, at = s.at; s.map = function (x, z, o) { const r = map.call(this, x, z, o); r[0] += me.at(x, z); return r; }; s.at = function (x, z, o) { me.inside = 1; const r = at.call(this, x, z, o); me.inside = 0; o[1] += me.at(x, z); return r; };
    const lvl = s.level; s.level = function (x, z, m) { const l = lvl.call(this, x, z, m); if (me.inside) return l; const a = me.at(x, z); return a > .03 ? Math.max(l, this.height(x, z)) : l; };
    // nobody walks off dry stones into deep water, but whoever is in it may always walk on
    const w = J.w, was = w.shut; w.shut = function (x, z) { if (was && was.call(this, x, z)) return true; const a = me.at(x, z); if (a < .4) return false; const d = a - J.land.at(x, z); return d > .34 && d > a - J.land.at(w.x, w.z) + .004 && a - J.land.at(w.x, w.z) < .34; };
  }
  // The bar itself: round stones, thousands of them, big flat ones where feet have gone, and the weed the last tide left on them.
  dress(peb, kelp) {
    const J = this.J, L = J.land, t = L.trail[2], r = rng(77), lv = J.g.q ? J.g.q.level : 2, N = [1500, 2600, 4600, 6000][lv], q = new T.Quaternion(), e = new T.Euler(), M = (x, y, z, a, b, c, X, Y, Z) => new T.Matrix4().compose(new T.Vector3(x, y, z), q.setFromEuler(e.set(a, b, c, 'YXZ')), new T.Vector3(X, Y, Z)), G = this.G = new T.Group(), parts = [[-47, -4], [8, 50], [50, 96]]; const line = x => { let i = 90; while (i < t.length - 2 && t[i + 1][0] < x) i++; const a = t[i], b = t[i + 1], u = (x - a[0]) / (b[0] - a[0] || 1); return a[1] + (b[1] - a[1]) * u; };
    const tone = () => { const k = .45 + r() * .7, w = r(); return new T.Color(k * (1 + w * .16), k, k * (1.03 - w * .14)); };
    parts.forEach(([x0, x1], p) => { const small = [[], []], big = [], W = [], n = N * (x1 - x0) / 131; for (let i = 0; i < n * 2.4 && small[0].length + small[1].length < n; i++) { const x = x0 + r() * (x1 - x0), v = (r() + r() + r() - 1.5) * 9, z = line(x) + v, h = L.at(x, z); if (h < -.5 || h > 2.05) continue; const on = Math.abs(v) < 1.1, s = on ? .06 + r() * .13 : .07 + r() ** 3 * .42; small[i % 2].push({ m: M(x, h + s * (on ? -.02 : .1), z, (r() - .5) * .5, r() * 6.28, (r() - .5) * .5, s * (1 + r() * .6), s, s * (1 + r() * .3)), c: tone() }); }
      for (let x = x0 + .3; x < x1; x += .42 + r() * .2) for (const v of [-.55, .1, .7]) { const X = x + (r() - .5) * .3, z = line(x) + v + (r() - .5) * .35, h = L.at(X, z), s = .42 + r() * .26; if (h > 1.9) continue; big.push({ m: M(X, h - s * .16, z, (r() - .5) * .1, r() * 6.28, (r() - .5) * .1, s * (1.05 + r() * .3), s * .62, s), c: tone() }); }
      for (let i = 0; i < 90 * [.4, .6, 1, 1][lv]; i++) { const x = x0 + r() * (x1 - x0), z = line(x) + (r() < .5 ? -1 : 1) * (1.5 + r() * 6), h = L.at(x, z); if (h < .1 || h > 1.6) continue; const s = .6 + r() * .9; W.push(M(x, h + .02, z, (r() - .5) * .1, r() * 6.28, 0, s * 1.15, s, s)); }
      small.forEach((l, i) => l.length && G.add(many(cobble(61 + i + p, 1), peb, l, { cast: lv > 1 }))); if (big.length) G.add(many(cobble(71 + p, 2), peb, big)); if (W.length) G.add(many(weed(81 + p), kelp, W, { cast: false })); });
    J.g.scene.add(G);
  }
  show(on) { if (this.G) this.G.visible = on; }
  // Where the story wants the water. Afterwards it comes and goes by itself, and the rope chair is the way across.
  update(dt) {
    const J = this.J, q = J.tale, w = J.w; if (!q || !q.stage) return; const id = q.stage.id, x = w.x;
    if (this.G) this.G.visible = Math.abs(x) < 210;
    let to = this.to, v = 1 / 38; if (id === 'cove' || id === 'organ' || id === 'west') { to = 1; if (!this.set) this.k = 1; }
    else if (id === 'neck' && !q.has('neckCross')) { if (!q.has('neckWait')) { to = 1; if (!this.set) this.k = 1; } else { this.sat += dt; to = this.sat > 7 ? 0 : 1; v = 1 / 30; } }
    else if (id === 'neck') { to = 0; v = 1 / 20; }
    // half way over, with Pell's hull behind you, it comes back in
    else if (id === 'hole' && !this.over) { if (x > 92) { this.over = 1; this.t = 262; } to = x > 24 ? 1 : 0; v = to ? 1 / 32 : 1 / 14; }
    else { this.t += dt; const c = this.t % 420; to = c < 250 ? 0 : c < 262 ? .4 : 1; v = 1 / 60; if (to && x > -40 && x < 90 && Math.abs(w.z - Z) < 60 && w.y < 2.4 && this.k < .2) { this.t -= dt; to = 0; } }
    if (!this.set) { this.set = 1; if (id !== 'cove' && id !== 'organ' && id !== 'west' && id !== 'neck') this.k = 0; } this.to = to; const d = to - this.k; this.k += clamp(d, -dt * v, dt * v); const lv = sm(0, 1, this.k) * TOP; this.u.value = lv; this.going = Math.abs(d) < .001 ? 0 : Math.sign(d);

  }
}
