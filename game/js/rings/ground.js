// Where to lay something down. Everything is a rule ("40 m north of the ash camp, on the highest rock there"), never a fixed height, so it stays right when the land is made anew.
//   const F = new Finder(game);  F.place({at, a, d, style, wide, up, deep}, seed) -> {x, y, z, style, yaw} or null
//   F.settle(spot)   once more when somebody is near and the houses stand: out of walls, up on roofs, onto the finished floor
//   at: a spot, village, arena_<class>, island, lake, stage (goldgrass2), a point of data/places.json, or "@px,py" on the map. a: degrees, d: metres from there.
//   style: flat (dry, level) · high (the highest rock around) · shore (just above the water) · bed (on the ground under water, deep: [least, most]) · float (on the water) · islet (small land with water round it) · fall (at the foot of the nearest waterfall)
//          lava (dry stone beside lava) · cave (on the floor of Hollowdeep) · isle (on a floating island) · roof (on a house) · bridge (on the deck) · air (up: metres above the ground) · top (on whatever is built there)
import * as THREE from 'three';
import { SPOTS, SITES, ARENAS, ISLES, LAKES, STAGES, REGIONS, toWorld } from '../world/layout.js';
import { rng } from '../util.js';

export const hash = (s) => { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0; return h >>> 1; };

const N = new THREE.Vector3(), V = new THREE.Vector3(), O = [0, 0], RAD = Math.PI / 180, { sin, cos, max, min, abs, hypot } = Math;
export class Finder {
  constructor(g) { this.g = g; this.names = new Map(); }
  get w() { return this.g.world; }
  /** The middle of a named place. */
  where(at) {
    if (Array.isArray(at)) return { x: at[0], z: at[1] }; if (this.names.has(at)) return this.names.get(at); let q = null, m; const A = /^arena_(\w+)$/.exec(at);
    if ((m = /^@(-?[\d.]+),(-?[\d.]+)$/.exec(at))) { const [x, z] = toWorld(+m[1], +m[2]); q = { x, z }; } else if (A && ARENAS[A[1]]) q = { ...ARENAS[A[1]] }; else if ((m = /^([a-z]+)(\d)$/.exec(at))) { const s = STAGES.find((t) => t.id === `${m[1]}_stage${m[2]}`); if (s) q = { ...s }; }
    q ||= [SPOTS, ISLES, LAKES, STAGES].reduce((a, L) => a || L.find((s) => s.id === at), null); if (!q) { const v = (this.g.data.places?.villages || []).find((s) => s.id === at) || (this.g.data.places?.cities || []).find((s) => s.id === at), s = SITES.find((r) => r.id === at) || REGIONS[at]?.site; q = v?.pos ? { x: v.pos[0], y: v.pos[1], z: v.pos[2] } : s ? { x: s.x, z: s.z } : null; }
    if (!q) { const D = this.g.data.places || {}; for (const k of ['points', 'landmarks', 'shrines', 'gates', 'lookouts', 'secrets', 'backpacks', 'npcSpots']) { const L = D[k], s = Array.isArray(L) ? L.find((r) => r?.id === at) : L?.[at], p = s?.pos || (Array.isArray(s) ? s : Number.isFinite(s?.x) ? [s.x, s.y, s.z] : null); if (p) { q = { x: p[0], y: p[1], z: p[2] }; break; } } }
    if (q) q = { ...q, isle: ISLES.find((I) => hypot(q.x - I.x, q.z - I.z) < I.r * 1.05) || null }; this.names.set(at, q || null); return q;
  }
  wet(x, z, y) { const q = this.w.waterInfo?.(x, z, y); return q && q.depth > -0.15 ? q : null; }
  up(x, z) { return this.w.normalAt(x, z, N).y; }
  dry(x, z, y) { return !this.wet(x, z, y) && !(this.w.lavaAt?.(x, z) > y - 0.3); }
  /** floor of the cave under a point, or null */
  cave(x, z) { const L = this.w.land; return L?.hollow?.(x, z, O) && L.height(x, z) > O[1] + 2 && O[1] - O[0] > 3.4 ? O[0] : null; }
  place(q, seed = 'x') {
    const c = this.where(q.at), w = this.w; if (!c || !w?.land) return null; const r = rng(typeof seed === 'number' ? seed : hash(seed)), st = q.style || 'flat', a0 = (q.a ?? r() * 360) * RAD, d0 = q.d ?? 34, L = w.land, h = (x, z) => L.height(x, z), out = (x, y, z, o) => ({ x, y, z, style: st, yaw: r() * 6.28, ...o }); let best = null, bs = 1e9; const isle = st === 'isle' || (c.isle && (c.y ?? c.isle.y) > h(c.x, c.z) + 60) ? c.isle : null;
    if (isle) { const G = w.solids?.length ? (x, z) => w.groundAt(x, isle.y + 34, z) : () => isle.y; for (let i = 0; i < 60; i++) { const a = a0 + i * 2.4 * (i ? 1 : 0) * 0.5, d = min(isle.r * 0.8, d0 + i * 1.4), cx = q.at === isle.id ? isle.x : c.x, cz = q.at === isle.id ? isle.z : c.z, x = cx + sin(a) * d, z = cz + cos(a) * d; if (hypot(x - isle.x, z - isle.z) > isle.r * 0.84) continue; const y = G(x, z); if (y < isle.y - 40 || this.wet(x, z, y)) continue; const e = 1.4, k = abs(G(x + e, z) - G(x - e, z)) + abs(G(x, z + e) - G(x, z - e)) + i * 0.03; if (k < bs) { bs = k; best = out(x, y, z, { isle: isle.id }); } if (k < 0.5) break; } return best; }
    if (st === 'cave') { for (let i = 0; i < 160; i++) { const a = a0 + i * 0.83, d = d0 * (0.6 + (i % 7) * 0.12) + i * 0.5, x = c.x + sin(a) * d, z = c.z + cos(a) * d, y = this.cave(x, z); if (y === null || this.wet(x, z, y + 0.5)) continue; const e = 1.2; let k = i * 0.02; for (const [p, s] of [[e, 0], [-e, 0], [0, e], [0, -e]]) { const f = this.cave(x + p, z + s); k += f === null ? 6 : abs(f - y); } if (k < bs) { bs = k; best = out(x, y, z); } if (k < 0.7 + i * 0.02) break; } return best; }
    if (st === 'air' || st === 'top' || st === 'bridge') { const x = c.x + sin(a0) * d0, z = c.z + cos(a0) * d0, y = h(x, z); return out(x, y + (st === 'air' ? q.up || 20 : 0), z, { lift: st === 'air' ? q.up || 20 : 0 }); }
    if (st === 'fall') { const F = (w.inland?.falls || []).filter((f) => f.top - f.y > 4).map((f) => [hypot(f.x - c.x, f.z - c.z), f]).sort((p, s) => p[0] - s[0])[q.n || 0]; if (F && F[0] < 900) { const f = F[1]; for (let i = 0; i < 90; i++) { const a = a0 + i * 2.4, d = 2 + i * 0.22, x = f.x + sin(a) * d, z = f.z + cos(a) * d, y = h(x, z); if (y > f.top - 1 || !this.dry(x, z, y)) continue; const k = d * 0.5 + max(0, 0.86 - this.up(x, z)) * 40 + abs(y - f.y) * 0.2; if (k < bs) { bs = k; best = out(x, y, z); } } if (best) return best; } }
    if (st === 'islet') { const R = q.wide || 420; for (let i = 0; i < 1400; i++) { const a = r() * 6.28, d = 30 + R * Math.sqrt(r()), x = c.x + sin(a) * d, z = c.z + cos(a) * d, y = h(x, z); if (!this.dry(x, z, y)) continue; let n = 0; const rr = 9 + (i % 4) * 5; for (let k = 0; k < 10; k++) { const X = x + cos(k * 0.628) * rr, Z = z + sin(k * 0.628) * rr; if (this.wet(X, Z, h(X, Z))) n++; } if (n < 6) continue; const k = (10 - n) * 1.4 + rr * 0.08 + max(0, 0.9 - this.up(x, z)) * 30; if (k < bs) { bs = k; best = out(x, y, z); } if (k < 1.6) break; } if (best) return best; }
    const wide = q.wide || (st === 'high' ? 42 : st === 'shore' || st === 'bed' || st === 'float' || st === 'lava' ? 150 : 24), T = st === 'flat' || st === 'roof' ? 70 : 260;
    for (let i = 0; i < T; i++) {
      const u = i / T, a = a0 + (st === 'flat' || st === 'roof' ? i * 0.82 : i * 2.39996), d = st === 'flat' || st === 'roof' ? d0 + (i % 6) * 2.2 + i * 0.4 : st === 'high' ? 0 : d0 + (u * wide) * (i % 3 ? 1 : 0.4); let x = c.x + sin(st === 'high' ? a0 : a) * (st === 'high' ? d0 : d), z = c.z + cos(st === 'high' ? a0 : a) * (st === 'high' ? d0 : d); if (st === 'high') { const m = wide * Math.sqrt(u); x += sin(a) * m; z += cos(a) * m; } const y = h(x, z); let k = 99;
      const W = this.wet(x, z, y), lava = w.lavaAt?.(x, z) ?? -1e9; if (st !== 'bed' && st !== 'float' && lava > y - 0.3) continue;
      if (st === 'bed') { if (!W || W.kind === 'cloud') continue; const [lo, hi] = q.deep || [2, 7]; k = max(0, lo - W.depth, W.depth - hi) * 2 + (1 - this.up(x, z)) * 12 + u * 0.8; if (k < bs) { bs = k; best = out(x, y, z, { depth: W.depth }); } continue; }
      if (st === 'float') { if (!W || W.depth < 0.5 || W.depth > 6) continue; k = u * 3 + abs(W.depth - 1.4) * 0.4; if (k < bs) { bs = k; best = out(x, W.level, z, { depth: W.depth }); } continue; }
      if (W) continue; const up = this.up(x, z), road = L.roadAt?.(x, z) ?? 99;
      if (st === 'shore' || st === 'lava') { let nd = 99; for (let s = 1; s < 5 && nd > 90; s++) for (let n = 0; n < 8; n++) { const X = x + cos(n * 0.785) * s * 3, Z = z + sin(n * 0.785) * s * 3; if (st === 'lava' ? w.lavaAt(X, Z) > h(X, Z) : this.wet(X, Z, h(X, Z))) { nd = s * 3; break; } } if (nd > 90) continue; k = abs(nd - 5) * 0.35 + max(0, 0.93 - up) * 30 + u * 2.4; } else if (st === 'high') { if (up < 0.8) continue; k = -y * 0.22 + max(0, 0.95 - up) * 16; } else { k = (1 - up) * 60 + u * 7 + (road < 3.5 ? 8 : 0); }
      if (k < bs) { bs = k; best = out(x, y, z); } if (st !== 'high' && k < (st === 'flat' ? 2.2 + u * 7 : 0.8)) break;
    }
    return best;
  }
  /** Do the houses, bridges and decks at this spot stand already? Before that nothing may be laid down there: it would fall through to the ground below. After 12 s it no longer waits. */
  firm(p) {
    const P = this.g?.world?.places || this.g?.places; if (p.done || !P?.all || !P.on?.get) return true; const now = performance.now(); if (!(now - p.asked < 2000)) p.since = now; p.asked = now; if (now - p.since > 12000) return true;
    for (const q of P.all) { if (q.only || hypot(q.x - p.x, q.z - p.z) > (q.r || 20) + 6) continue; const s = P.on.get(q.id); if (!s || (!s.solid && s.state !== 'broken')) return false; } return true;
  }
  /** Somebody is near and the houses stand now. */
  settle(p) {
    const w = this.w; if (!w?.groundAt || p.done) return p; p.done = true; const st = p.style;
    if (st === 'bed') { p.y = w.groundAt(p.x, p.y + 1, p.z); return p; } if (st === 'float') { p.y = w.waterInfo?.(p.x, p.z)?.level ?? p.y; return p; } if (st === 'cave') { p.y = w.groundAt(p.x, p.y + 1, p.z); return p; }
    if (st === 'air') { p.y = w.heightAt(p.x, p.z) + (p.lift || 20); return p; } if (st === 'top' || st === 'bridge') { p.y = w.groundAt(p.x, w.heightAt(p.x, p.z) + 60, p.z); return p; }
    if (p.isle) { const I = ISLES.find((q) => q.id === p.isle); p.y = w.groundAt(p.x, I.y + 34, p.z); if (p.y < I.y - 40) p.y = I.y; } else if (st === 'roof') { // the nearest roof you can stand on
      const r = rng(hash(p.x.toFixed(0) + p.z.toFixed(0))); let b = null, bs = 1e9; for (let i = 0; i < 260; i++) { const a = r() * 6.28, d = 34 * Math.sqrt(i / 260), x = p.x + sin(a) * d, z = p.z + cos(a) * d, h = max(w.heightAt(x, z), w.waterAt?.(x, z) ?? -99), y = w.groundAt(x, h + 24, z), up = y - h; if (up < 2.6 || up > 16) continue; let k = d * 0.05 + abs(up - 6) * 0.2; for (const [e, f] of [[0.7, 0], [-0.7, 0], [0, 0.7], [0, -0.7]]) { const q = w.groundAt(x + e, h + 24, z + f); k += min(4, abs(q - y) * 2.2); } if (k < bs) { bs = k; b = [x, y, z]; } } if (b && bs < 6) { [p.x, p.y, p.z] = b; p.roofed = true; return p; } p.y = w.groundAt(p.x, w.heightAt(p.x, p.z) + 1, p.z); } else p.y = w.groundAt(p.x, w.heightAt(p.x, p.z) + 1, p.z);
    if (w.collide) { V.set(p.x, p.y + 0.1, p.z); for (let i = 0; i < 4; i++) w.collide(V, 0.8, 1.2); if (hypot(V.x - p.x, V.z - p.z) > 0.05) { p.x = V.x; p.z = V.z; p.y = w.groundAt(V.x, p.y + 1.4, V.z); } } return p;
  }
}
