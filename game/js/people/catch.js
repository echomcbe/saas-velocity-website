// Fall and stand again: on stairs in the sky, courses over an abyss and the like nobody dies and nobody starts from the beginning.
// Whoever falls gets a short fade and stands on the last rest stone again, unhurt, looking up the way. A companion comes too.
//   A PLACE needs no code at all: B.spot('rest', {n: 1}), n counts up the way. Optional on any of them: r (2.6, metres round the spot that count as standing on it), drop (25), floor, yaw, wings
//   A SYSTEM with its own course: const off = player.catch.watch({ id, spots: [{x, y, z, n, yaw}] or a function, drop, floor, wings, when() }) ... off()
//     drop   metres below the ground you last stood on after which a fall ends. With wings or a glider out in thin air: metres below the stone
//     floor  nobody who has a stone falls below this height; without it: 20 m below the lowest stone of the way
//     wings  true = also those who glide or fly are caught. Normally a glider or wings that carry mean that you leave because you want to
//   NOBODY IS SHUT IN: a place with B.spot('start', ...) sets everybody down there softly who stands for 6 s where no way leads out (wayout.js looks for one). Not in a boss fight.
//   HOLLOW: the solid part of such a place is only a skin that carries from above (the Breaking Wave). Whoever flies in through it is washed out to the start spot at once, with a splash. Ids in the list below
//   player.catch.last = the stone you would come back to, or null.  player.catch.now() brings you back at once.  Event: 'player:caught' {place, n}
import * as THREE from 'three';
import { clamp } from '../util.js';
import { WayOut } from './wayout.js';

const OUT = 0.24, HOLD = 0.12, BACK = 0.24, A = new THREE.Vector3(), B = new THREE.Vector3(); // together 0.6 s
const HOLLOW = new Set(['still_wave']), WAIT = 6;
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);

export class Catch {
  constructor(g, p) { this.g = g; this.p = p; this.ways = new Map(); this.extra = new Map(); this.last = null; this.way = null; this.stood = 0; this.t = -1; this.look = 0; this.count = 0; this.still = 0; this.homes = []; this.home = null; this.out = new WayOut(); this.from = new THREE.Vector3(0, -1e4, 0); this.stay = 0; this.shut = null; }
  /** While this is true no key moves you: during the fade, and after it until the key that made you fall is let go (0.6 s at most). */
  get busy() { return this.t >= 0 || this.still > 0; }
  watch(o) { const id = o.id || 'way' + this.count++; this.extra.set(id, { ...o, id }); this.look = 0; return () => { this.extra.delete(id); this.ways.delete(id); if (this.way === id) this.forget(); }; }
  forget() { this.last = this.way = null; }
  /** Once a second: which rest stones are there. The way you are on is kept even if its place is gone for a moment. */
  scan() {
    const W = new Map(), put = (id, L, o) => {
      if (!L?.length) return; const S = L.map((s, i) => ({ x: s.x, y: s.y, z: s.z, n: s.n ?? i + 1, yaw: s.yaw, r: s.r || 2.6, drop: s.drop ?? o.drop ?? 25, wings: s.wings ?? o.wings, floor: s.floor })).sort((a, b) => a.n - b.n);
      let lo = Infinity, gap = 0; S.forEach((s, i) => { lo = Math.min(lo, s.y); if (i) gap = Math.max(gap, flat(s, S[i - 1])); }); W.set(id, { id, S, far: Math.max(90, gap * 0.75 + 30), floor: o.floor ?? S.find((s) => s.floor !== undefined)?.floor ?? lo - 20, when: o.when });
    };
    const L = this.g.world?.places?.spots?.('rest'); if (L?.length) { const by = {}; for (const s of L) (by[s.place ?? 'here'] ||= []).push(s); for (const id in by) put(id, by[id], {}); }
    for (const o of this.extra.values()) put(o.id, typeof o.spots === 'function' ? o.spots() : o.spots, o); if (this.way && !W.has(this.way) && this.ways.has(this.way)) W.set(this.way, this.ways.get(this.way)); this.ways = W;
    const Q = this.g.world?.places?.spots?.('start'), P = this.p.pos; this.home = null; if (Q) for (const s of Q) { const q = this.g.world.places.all?.find((a) => a.id === s.place); if (q && Math.hypot(P.x - q.x, P.z - q.z) < q.r) { this.home = { id: q.id, x: s.x, y: s.y, z: s.z, yaw: s.yaw, cx: q.x, cz: q.z, far: q.r, hollow: HOLLOW.has(q.id) }; break; } }
  }
  update(dt) {
    if ((this.look -= dt) <= 0) { this.look = 1; this.scan(); } if (this.t >= 0) { this.run(dt); return; } if (this.still > 0) { const m = this.g.input.move; this.still = Math.hypot(m.x, m.y) < 0.12 ? 0 : this.still - dt; } if (this.home && this.free()) { if (this.home.hollow && this.within()) { this.p.splash(1.6, this.p.pos.y + 0.6); this.now(this.home); return; } this.caged(dt); } if (!this.ways.size) { this.last = null; return; } const p = this.p, P = p.pos, st = p.state;
    if (st === 'ground' || st === 'climb' || st === 'slide' || st === 'path') { this.stood = P.y; if (st === 'ground') this.stand(P); return; } if (st === 'swim') { this.forget(); return; }
    const s = this.last, w = s && this.ways.get(this.way); if (!w || !p.alive || p.controlled === false || p.script || this.g.rings?.busy || (w.when && !w.when())) return;
    if (!s.wings && this.carried(st)) return; if (P.y < (st === 'air' ? this.stood : Math.min(s.y, this.stood)) - s.drop || (P.y < w.floor && this.stood >= w.floor)) this.now();
  }
  free() { const p = this.p, g = this.g; return p.alive && p.controlled !== false && !p.script && !g.rings?.busy && !g.combat?.boss && !g.world.places?.indoor?.cur; }
  /** Inside a hollow place: its outer floor is over my head and its filling under my feet. Below an overhang there is bare land under the feet, on top there is no floor above. */
  within() { const w = this.g.world, { x, y, z } = this.p.pos; if (w.groundAt(x, y + 99, z) < y + 1.5) return false; const f = w.groundAt(x, y, z); return f > w.heightAt(x, z) + 0.3 && w.inside(x, f - 0.2, z); }
  /** Standing, swimming or walking about in a place that nothing leads out of. A new look begins where you come to rest, a found cage counts until you are out of it. */
  caged(dt) {
    const p = this.p, P = p.pos, st = p.state, q = this.out; if (st !== 'ground' && st !== 'swim' && st !== 'slide') return; if (this.shut) { if (!q.box.containsPoint(P)) { this.shut = null; this.stay = 0; return; } this.stay += dt; if (this.stay >= WAIT) { this.shut = null; this.stay = 0; this.now(this.home); } return; }
    if (this.from.distanceTo(P) > 2.5) { this.from.copy(P); this.stay = 0; this.shut = null; return; } this.stay += dt; if (this.stay < 1 || this.shut === false) return; if (this.shut === null) { this.shut = undefined; q.begin(P, this.home, this.g.world); }
    const r = q.work(12); if (r === true) this.shut = false; else if (r === false) { this.shut = true; q.box.expandByScalar(1.5); }
  }
  /** Wings, glider or the skin of a gliding animal hold you, and the air is good enough for them. */
  carried(st) { return this.p.air.k > 0.5 && (st === 'fly' || st === 'glide' || !!(this.p.mode === 'creature' && this.p.beast.soar)); }
  stand(P) {
    let near = null, way = null, bd = 45; for (const w of this.ways.values()) for (const s of w.S) { const d = flat(s, P), dy = P.y - s.y; if (d < s.r && Math.abs(dy) < 1.8) { this.last = s; this.way = w.id; return; } if (!this.last && dy > -1 && dy < 40 && d < bd) { bd = d; near = s; way = w.id; } }
    if (near) { this.last = near; this.way = way; } /* a saved game that starts between two stones */ else if (this.last) { const w = this.ways.get(this.way); if (!w || P.y < w.floor || w.S.every((s) => flat(s, P) > w.far)) this.forget(); }
  }
  now(to = this.last) { if (!to || this.t >= 0) return false; this.t = 0; this.moved = this.open = false; this.to = to; this.p.aimMode(false); this.g.ui?.fade?.(true, OUT); this.p.sound('gust', 0.45); return true; }
  run(dt) {
    const p = this.p; this.t += Math.min(dt, 0.05); if (!this.moved) { if (this.t < OUT) return; this.moved = true; this.back(); } if (this.t > OUT + HOLD && !this.open) { this.open = true; this.g.ui?.fade?.(false, BACK); } if (this.t >= OUT + HOLD + BACK) { this.t = -1; this.still = 0.6; }
  }
  back() {
    const p = this.p, g = this.g, s = this.to, home = s.hollow !== undefined, up = home ? null : this.ways.get(this.way)?.S.find((q) => q.n > s.n); let yaw = s.yaw ?? p.yaw, tilt = 0.2; if (up) { const d = flat(s, up); if (d > 0.5) { yaw = Math.atan2(up.x - s.x, up.z - s.z); tilt = clamp(0.16 - Math.atan2(up.y - s.y, d) * 0.7, -0.3, 0.2); } }
    p.put(A.set(s.x, s.y, s.z), yaw); p.camPitch = tilt; p.cam.snap(); p.mercy = Math.max(p.mercy, 1); this.stood = p.pos.y;
    const c = g.rings?.companion || g.creatures?.companion; if (c && !c.gone && c.alive && !c.worn && !c.hold && c !== p.body) this.bring(c, yaw); p.sound('land', 0.25); g.bus.emit('player:caught', { place: home ? s.id : this.way, n: s.n });
  }
  /** Your companion stands beside you, on the same stone. */
  bring(c, yaw) {
    const w = this.g.world, P = this.p.pos, r = (c.radius || 0.6) + 0.55; let ok = false; for (const k of [1, 0.7, 1.4]) for (const a of [1.9, -1.9, 2.7, -2.7, 1.2, -1.2, Math.PI]) { if (ok) break; B.set(P.x + Math.sin(yaw + a) * r * k, P.y, P.z + Math.cos(yaw + a) * r * k); const h = w.groundAt(B.x, P.y + 0.6, B.z); if (Math.abs(h - P.y) < 0.9) { B.y = h; ok = true; } } if (!ok) B.copy(P);
    c.mind?.drop?.(); c.stop?.(); c.pos.copy(B); c.vel?.set(0, 0, 0); c.air = false; c.arc = 0; c.yaw = yaw; if (c.heading !== undefined) c.heading = yaw; c.settle?.(); if (c.mind && 'lost' in c.mind) { c.mind.lost = 0; if (c.mind.trail) c.mind.trail.length = 0; }
  }
}
