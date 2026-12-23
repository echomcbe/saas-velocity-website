// One base: its place, its parts, its storage. Keeps drawing, walls and saved data in step with the list of parts.
import { Plan, solids, rooms, compose, Draw } from './compose.js';
import { STYLE_IDS } from './styles.js';
import { Solid, join } from './solid.js';
import { BaseView } from './view.js';

const r2 = (v) => Math.round(v * 100) / 100;
export class Base {
  constructor(B, o) { this.B = B; this.g = B.g; this.id = o.id; this.name = o.name || 'Your base'; this.x = r2(o.x); this.y = r2(o.y); this.z = r2(o.z); this.yaw = o.yaw || 0; this.parts = o.parts || []; this.stock = o.stock || {}; this.next = o.next || 1; this.seen = o.seen || 0; this.life = o.life || {}; this.solid = new Solid(this); this.view = null; this.n = 0; this.want = 0; this.busy = false; this.wait = 0; this.stats = {}; this.touch(); }
  // ---- places
  get pos() { return this; } get radius() { return this.stats.radius || 8; }
  toLocal(wx, wz) { const x = wx - this.x, z = wz - this.z, c = Math.cos(this.yaw), s = Math.sin(this.yaw); return [x * c - z * s, x * s + z * c]; }
  toWorld(x, z) { const c = Math.cos(this.yaw), s = Math.sin(this.yaw); return [this.x + x * c + z * s, this.z - x * s + z * c]; }
  /** A spot or part of this base as a world point. */
  world(p, o = {}) { const [x, z] = this.toWorld(p.x, p.z); o.x = x; o.y = this.y + p.y; o.z = z; o.yaw = this.yaw + (p.yaw ?? (p.r || 0) * Math.PI / 12); return o; }
  ground(x, z) { const [a, b] = this.toWorld(x, z); return this.g.world.heightAt(a, b) - this.y; }
  get plan() { return (this._plan ||= new Plan(this.parts)); } get rooms() { return (this._rooms ||= rooms(this.plan)); } part(id) { return this.plan.byId.get(id); }
  // ---- changes
  add(L) { for (const p of L) { if (!p.id || this.plan.byId.has(p.id)) p.id = this.next++; else this.next = Math.max(this.next, p.id + 1); this.parts.push(p); } this.touch(); }
  remove(ids) { const S = ids instanceof Set ? ids : new Set(ids), out = this.parts.filter((p) => S.has(p.id)); this.parts = this.parts.filter((p) => !S.has(p.id)); this.touch(); return out; }
  /** Something changed: new walls now, new picture very soon. */
  touch(look = true) {
    this._plan = this._rooms = null; if (look) { this.want = ++this.n; this.wait = .08; } const d = solids(this.parts); this.spots = d.spots; this.solid.set(d); let r = 6; for (const p of this.parts) r = Math.max(r, Math.hypot(p.x, p.z) + 2.5);
    const S = (this.stats = { radius: r, comfort: 0, beds: 0, nests: [], store: 60, guard: 0, light: 0, food: 0, stations: new Map(), hp: 0, max: 0 }), seen = {}; const B = this.B.book; for (const p of this.parts) { const e = B.get(p.p); if (!e) continue; const n = (seen[p.p] = (seen[p.p] || 0) + 1); if (e.comfort) S.comfort += e.comfort / n; S.store += e.store || 0; S.guard += (e.guard || 0) / Math.sqrt(n); const m = e.hp || 60; S.max += m; S.hp += p.h === undefined ? m : Math.max(0, p.h) * m; if (e.use?.includes('light') || e.use?.includes('fire')) S.light += 1 / Math.sqrt(n); }
    const J = this.B.crew?.J || {}, at = (j, s) => { let L = S.stations.get(j); if (!L) S.stations.set(j, L = []); if (!L.includes(s)) L.push(s); }; for (const s of this.spots) { if (s.kind === 'nest') S.nests.push(s); else if (s.kind === 'work' && !(this.plan.byId.get(s.part)?.h <= 0)) { at(s.job, s); for (const j in J) if (J[j].at?.includes(s.p)) at(j, s); } } S.beds = S.nests.length; S.roofs = this.plan.roof.size; S.kinds = seen; this.B.changed?.(this);
  }
  /** Only the picture changed (a plant grew, a new colour). */
  look() { this.want = ++this.n; this.wait = .4; }
  // ---- what the wild ones notice (see creatures/night.js)
  get light() { const S = this.stats; return Math.min(.95, .12 + S.light * .16 + (this.crewLight || 0)); } get food() { let n = 0; for (const k in this.stock) if (this.B.edible(k)) n += this.stock[k]; return Math.min(1, .2 + n / 60); } get guard() { return Math.min(.95, this.stats.guard * .05 + (this.crewGuard || 0)); }
  get defence() { return this.guard; } get beds() { return this.stats.beds; } get count() { return this.parts.length; } get store() { return this.stock; } get residents() { return this.B.crewOf(this.id).map((r) => r.uid); }
  // ---- near or far
  load(M) { if (this.view) return; this.view = new BaseView(this, M, this.g); this.g.scene.add(this.view.root); this.want = ++this.n; this.wait = 0; this.off ||= join(this.g.world, this.solid); }
  unload() { this.view?.dispose(); this.view = null; }
  tick(dt, cam, night, still) {
    const v = this.view; if (!v) return; if (this.want && !this.busy && (this.wait -= dt) <= 0) { const n = this.want; this.want = 0; this.busy = true; this.B.baker.ask({ parts: this.parts.map((p) => ({ ...p })), have: v.have, n }).then((r) => { this.busy = false; if (r && this.view === v) { v.take(r); this.tris = r.tris; } }); } v.update(dt, cam, night, still);
  }
  /** Shows new parts at once, one after the other. */
  /** New parts spring up one after another from the ground; the finished house replaces them when the last one stands. */
  pop(L, gap = 0) { if (!this.view || (gap && this.g.settings?.v?.reducedMotion)) return; let i = 0; for (const p of (gap ? [...L].sort((a, b) => a.y - b.y) : L).slice(0, 160)) if (p.p !== 'roof') this.view.pop(() => { const B = new Draw(1, {}); compose([p], { builder: B }); return B; }, p, this.n, i++ * gap); if (gap) this.wait = Math.max(this.wait, i * gap + .25); }
  dispose() { this.unload(); this.off?.(); }
  // ---- saved small
  save() { const T = [], ti = (n) => { let i = T.indexOf(n); if (i < 0) i = T.push(n) - 1; return i; }, P = this.parts.map((p) => { const a = [p.id, ti(p.p), STYLE_IDS.indexOf(p.s) * 4 + (p.c || 0), Math.round(p.x * 40), Math.round(p.y * 100), Math.round(p.z * 40), p.r || 0], e = {}; for (const k of ['v', 'k', 'q', 'd', 'h', 'on', 'g', 'fl']) if (p[k] !== undefined && p[k] !== null) e[k] = p[k]; if (Object.keys(e).length) a.push(e); return a; }); return { id: this.id, name: this.name, x: this.x, y: this.y, z: this.z, w: Math.round(this.yaw * 1e4) / 1e4, next: this.next, T, P, stock: this.stock, seen: this.seen, life: this.life }; }
  static load(B, s) { return new Base(B, { ...s, yaw: s.w, parts: (s.P || []).map((a) => ({ id: a[0], p: s.T[a[1]], s: STYLE_IDS[a[2] >> 2] || 'timber', c: a[2] & 3, x: a[3] / 40, y: a[4] / 100, z: a[5] / 40, r: a[6], ...(a[7] || {}) })).filter((p) => B.book.get(p.p)) }); }
}
