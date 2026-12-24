// Glide courses: jump from a platform, ride the rising winds, fly through rings and land in the middle of a net.
// A village only sets spots (B.spot in its file):  glide_start {yaw, name}   glide_wind {h, r}   glide_ring {r}   glide_net {r}
//   glide.list()  [{id, name, place, best (points), medal 0..3}]      glide.live  the course that runs, or null      glide.start(id)  glide.stop(why)
// Events: 'glide:start' {id, name}   'glide:ring' {id, n, of}   'glide:end' {id, name, points, medal, best, rings, missed}
import * as THREE from 'three';
import { clamp } from '../util.js';

const V = THREE.Vector3, a = new V(), MEDAL = ['', 'Bronze', 'Silver', 'Gold'], PAY = [null, [['washer', 30]], [['washer', 50], ['ring_oil', 1]], [['washer', 80], ['ring_polish', 1]]], WAIT = 45, LONG = 150;
const flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z);

export class Glide {
  constructor(g, x) { this.g = g; this.x = x; this.courses = new Map(); this.best = {}; this.live = null; this.look = 0; this.fall = 0; this.was = 'ground'; }
  init() { const on = (n, f) => this.g.bus.on(n, f); on('boss:start', () => this.stop('A bigger fight wants you now')); on('player:down', () => this.stop('')); }
  pack() { return this.best; } unpack(s) { this.best = s || {}; }
  list() { return [...this.courses.values()].map((c) => ({ id: c.id, name: c.name, place: c.place, best: this.best[c.id]?.p || 0, medal: this.best[c.id]?.m || 0 })); }
  /** Which villages near you have a course: read from their spots, once a second. */
  scan() {
    const P = this.g.world?.places, seen = new Set(); if (!P?.spots) return;
    for (const s of P.spots('glide_start')) {
      const at = s.place ?? s.id ?? 'here', nets = P.spots('glide_net').filter((q) => (q.place ?? q.id ?? 'here') === at); if (!nets.length) continue; const id = 'glide_' + at; seen.add(id); if (this.courses.has(id)) continue; const mine = (k) => P.spots(k).filter((q) => (q.place ?? q.id ?? 'here') === at), pos = new V(s.x, s.y, s.z);
      const c = { id, place: at, name: s.name || 'The Long Drop', pos, yaw: s.yaw || 0, net: { ...nets[0], r: nets[0].r || 7 }, winds: mine('glide_wind'), rings: mine('glide_ring') };
      c.off = this.g.player?.addInteract?.({ pos, r: 2.6, high: 3, human: false, when: () => !this.live && !this.x.races?.live, text: () => (this.g.player.mode === 'creature' ? `${c.name}: take the ring off to glide` : `${c.name}: glide`), fn: () => this.start(id) }); this.courses.set(id, c);
    }
    for (const [id, c] of this.courses) if (!seen.has(id) && this.live?.c !== c) { c.off?.(); this.courses.delete(id); }
  }
  /** While a course runs only its own winds carry you: the natural lift over cliffs is weak, and it is still around the net. */
  calm(x, y, z) { const L = this.live; if (!L) return 1; if (typeof x === 'object') { z = x.z; x = x.x; } const n = L.c.net, d = Math.hypot(x - n.x, z - n.z); return d < n.r + 18 ? 0 : 0.25; }
  start(id) {
    const c = this.courses.get(id), g = this.g, p = g.player; if (!c || this.live) return false; if (p.mode === 'creature') { g.audio?.play?.('denied'); return false; }
    p.pos.copy(c.pos); p.yaw = c.yaw; p.camYaw = c.yaw + Math.PI; p.vel.set(0, 0, 0); const L = (this.live = { c, t: 0, air: 0, got: 0, runs: [], gates: [] });
    for (const w of c.winds) { const run = this.x.powers?.column?.(w.x, w.y, w.z, { h: w.h || 36, r: w.r || 4 }); if (run) L.runs.push(run); }
    for (const q of c.rings) { const G = this.x.kit.make('gate', { cls: 'sky', r: q.r || 3 }).at(q.x, q.y, q.z, q.yaw ?? c.yaw); L.gates.push({ G, P: new V(q.x, q.y, q.z), r: q.r || 3 }); }
    const B = this.best[id]; g.ui?.toast?.(`${c.name}. Jump, then jump again to open your glider. Land in the middle of the net.${B ? ` Your best: ${B.p} points.` : ''}`, { icon: 'c-sky' }); g.audio?.play?.('gust', { gain: .6 }); g.bus.emit('glide:start', { id, name: c.name }); return true;
  }
  update(dt) {
    if ((this.look -= dt) < 0) { this.look = 1; this.scan(); } const p = this.g.player; if (!p) return; const me = p.mode === 'creature' && p.body ? p.body : p, down = p.state === 'ground', hit = down && this.was !== 'ground' ? this.fall : 0;
    for (const c of this.courses.values()) { const over = flat(me.pos, c.net) < c.net.r && me.pos.y > c.net.y - 1.5 && me.pos.y < c.net.y + 14; if (!over) continue; if (p.walker && !down) p.walker.top = Math.min(p.walker.top ?? 1e9, me.pos.y); /* nobody gets hurt in a net */ if (hit < -5) { p.launch?.(clamp(-hit * .4, 2.5, 6)); this.g.audio?.play?.('land', { gain: .5, rate: 1.4 }); } }
    this.fall = down ? 0 : me.vel?.y || 0; this.was = p.state; const L = this.live; if (!L) return; L.t += dt; for (const r of L.runs) r.tick?.(dt); if (p.mode === 'creature') return this.stop('You put a ring on'); if (!down) L.air += dt;
    for (const q of L.gates) if (!q.done && me.pos.distanceTo(q.P) < q.r) { q.done = true; L.got++; q.G.show?.(false); this.g.fx?.burst?.(q.P, { cls: 'sky', size: 1.3, power: .6, ground: false }); this.g.audio?.play?.('item', { gain: .7, rate: 1 + L.got * .12 }); this.g.bus.emit('glide:ring', { id: L.c.id, n: L.got, of: L.gates.length }); }
    if (down && L.air > .8) return this.land(me.pos); if (down) L.air = 0; if ((L.air === 0 && L.t > WAIT) || L.t > LONG) this.stop('The wind has dropped');
  }
  land(P) {
    const L = this.live, c = L.c, g = this.g, d = flat(P, c.net), inNet = d < c.net.r && Math.abs(P.y - c.net.y) < 3; if (!inNet) { if (flat(P, c.pos) < 4 && Math.abs(P.y - c.pos.y) < 2) { L.air = 0; return; } /* only hopped on the platform */ this.end(); g.bus.emit('glide:end', { id: c.id, name: c.name, points: 0, medal: 0, best: false, rings: L.got, missed: true }); g.ui?.toast?.(`Missed the net by ${Math.max(1, Math.round(d - c.net.r))} m. The wind is patient.`, { icon: 'c-sky' }); return; }
    const k = d / c.net.r, all = L.gates.length, m = Math.min(k < 1 / 3 ? 3 : k < 2 / 3 ? 2 : 1, !all || L.got === all ? 3 : L.got * 2 >= all ? 2 : 1), /* gold: the middle of the net AND every ring; silver: half of the rings */ pts = Math.round(100 - 60 * k) + L.got * 20, old = this.best[c.id], best = !old || pts > old.p, was = old?.m || 0; if (best || m > was) this.best[c.id] = { p: Math.max(pts, old?.p || 0), m: Math.max(m, was) };
    for (let i = was + 1; i <= m; i++) for (const [id, n] of PAY[i]) g.story?.give?.(id, n); this.end(); a.set(P.x, c.net.y, P.z); g.fx?.shockwave?.(a, { cls: 'sky', radius: m * 2.2, wall: false, mark: false, soft: true }); g.audio?.play?.(best ? 'record' : 'item', { gain: .8 });
    g.ui?.toast?.(`${MEDAL[m]}! ${pts} points${L.gates.length ? `, ${L.got} of ${L.gates.length} rings` : ''}.${best && old ? ' A new best.' : ''}`, { icon: 'c-sky' }); g.bus.emit('glide:end', { id: c.id, name: c.name, points: pts, medal: m, best, rings: L.got, missed: false }); if (best) g.save?.write?.();
  }
  end() { const L = this.live; this.live = null; if (!L) return; for (const r of L.runs) r.stop?.(); for (const q of L.gates) q.G.dispose?.(); }
  stop(why = '') { if (!this.live) return false; const c = this.live.c; this.end(); this.g.bus.emit('glide:end', { id: c.id, name: c.name, points: 0, medal: 0, best: false, rings: 0, missed: true }); if (why) this.g.ui?.toast?.(why, { icon: 'c-sky' }); return true; }
}
