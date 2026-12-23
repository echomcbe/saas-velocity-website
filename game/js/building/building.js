// Houses and bases. game.building
//   enter(), leave(), active                build mode                        place(part, pos, yaw, o) / remove(part)    for scripts and stories
//   bases [{id, name, x, y, z, radius, parts, stock, light, food, guard}]    parts, canUse(id), stock.count/give
//   assign(uid, job|null), jobsFor(uid), settle(uid, baseId), release(uid), store(baseId), collect(baseId)      ring creatures that live and work here
//   raids.risk(pos), raids.nightsIn(village)     target(pos, base)   where an attacker goes      inside(pos)   true under your own roof      rested(pos)  comfort of a bed
// Events: build:place|remove|done, job {uid, job, made}, raid:warn|start|end, base:raid, base:safe
import * as THREE from 'three';
import { loadJSON, report } from '../core/core.js';
import { Book, Stock, WALLS, DECKS } from './rules.js';
import { Base } from './base.js';
import { Baker } from './bake.js';
import { materials, light } from './view.js';
import { Mode } from './mode.js';
import { HOMES } from './homes.js';
import { Crew } from './crew.js';
import { Raids } from './raids.js';
import { Use } from './use.js';
import { Hud } from './hud.js';
import { clamp } from '../util.js';

const v = new THREE.Vector3(), START = { wood: 34, stone: 16, fibre: 12, clay: 10, ore: 4, crystal: 1 }, LAMPS = { low: 0, medium: 2, high: 3 };
export class Building {
  constructor(g) { this.g = g; this.bases = []; this.active = false; this.ownKeys = true; this.book = new Book(g.data.buildparts || {}); this.stock = new Stock(g); this.stock.bases = () => this.bases; this.mode = new Mode(this); this.crew = new Crew(this); this.raids = new Raids(this); this.use = new Use(this); this.plans = {}; this.t = 0; this.pick = 0; this.lamps = []; this.nid = 1; this.flags = {}; }
  get parts() { return this.book.list; } get ghost() { return this.mode.state; } get part() { return this.mode.id; } get tool() { return this.mode.tool; }
  async init() {
    const g = this.g; try { this.jobData = await loadJSON('data/jobs.json'); } catch (e) { this.jobData = { jobs: {}, creatures: {} }; } this.crew.data(this.jobData);
    this.M = await materials(g); this.baker = new Baker(); for (const [id, h] of Object.entries(HOMES)) this.plans[id] = { id, name: h.name, say: h.say, get parts() { return (this._p ||= h.make().parts); }, get size() { return (this._s ||= Math.ceil(Math.max(...this.parts.filter((p) => p.p === 'foundation').map((p) => Math.hypot(p.x, p.z))) / 3) * 2 + 1); } };
    for (let i = 0; i < (LAMPS[g.quality?.name] ?? 2); i++) { const l = new THREE.PointLight(0xffb060, 0, 12, 1.5); g.scene.add(l); this.lamps.push({ l, k: 0, to: null, next: null }); }
    this.hud = new Hud(this); this.weeds = []; g.save.slice('building', () => ({ v: 1, nid: this.nid, bases: this.bases.map((b) => b.save()), own: this.stock.own, flags: this.flags, crew: this.crew.save(), raids: this.raids.save(), mode: { id: this.mode.id, s: this.mode.style, c: this.mode.pal, r: this.mode.recent }, when: Date.now() }), (s) => this.restore(s)); this.raids.init(); this.use.init(); this.off = [g.bus.on('terrain', (e) => { this.mode.land.clear(); void e; })];
  }
  restore(s) { this.nid = s.nid || 1; for (const q of s.bases || []) this.bases.push(Base.load(this, q)); this.stock.own = s.own || {}; this.flags = s.flags || {}; this.crew.load(s.crew || {}); this.raids.load(s.raids || {}); if (s.mode) { if (this.book.get(s.mode.id)) this.mode.id = s.mode.id; this.mode.style = s.mode.s || 'timber'; this.mode.pal = s.mode.c || 0; this.mode.recent = (s.mode.r || []).filter((q) => this.book.get(q)); } this.away = Math.max(0, (Date.now() - (s.when || Date.now())) / 1000); for (const b of this.bases) b.loading = true; }
  itemName(k) { return (this.g.data.items?.[k]?.name || this.book.names[k] || k).toLowerCase(); } edible(k) { const i = this.g.data.items?.[k]; return !!i && (i.food > 0 || i.kind === 'food' || i.kind === 'fish' || i.kind === 'meal'); }
  canUse(id) { return !!this.book.get(id); } planCost(id) { const p = this.plans[id]; return p ? (p.cost ||= this.book.sum(p.parts)) : {}; }

  // ---------- build mode
  enter() { const g = this.g; if (this.active || !this.M || g.player.mode === 'creature' && false) return; if (g.combat?.inFight || g.combat?.boss || g.arena?.match) { g.ui?.toast?.('Not in the middle of a fight', { icon: 'build' }); return; } this.active = true; if (!this.flags.start) { this.flags.start = 1; for (const k in START) this.stock.give(k, START[k]); g.ui?.toast?.('An old crate stands here: wood, stone, reed and clay for a first hut', { icon: 'pack', kind: 'good' }); } this.mode.enter(); this.hud.open(); g.audio?.play?.('build_open'); g.bus.emit('build:open', {}); }
  leave() { if (!this.active) return; this.active = false; this.mode.leave(); this.hud.shut(); this.g.audio?.play?.('ui_close'); this.g.bus.emit('build:close', {}); }
  select(id) { this.mode.select(id); }
  make(o) { return new Base(this, { id: 0, ...o }); }
  found(b) { b.id = this.nid++; b.fresh = false; const r = this.g.world.regionAt?.(b.x, b.z); b.name = this.bases.length ? `Base ${this.bases.length + 1}` : 'Your base'; b.region = r?.id || r?.name; b.seen = this.hours(); this.bases.push(b); b.load(this.M); this.g.bus.emit('base:new', { base: b }); return b; }
  drop(b) { b.dispose(); this.bases = this.bases.filter((q) => q !== b); this.crew.homeless(b); }
  hours() { const w = this.g.world; return (w.day || 0) * 24 + (w.hour || 0); }
  base(id) { return this.bases.find((b) => b.id === id) || null; }
  near(pos, r = 8) { let best = null, bd = r; for (const b of this.bases) { const d = Math.hypot(b.x - pos.x, b.z - pos.z) - b.stats.radius; if (d < bd && Math.abs(b.y - pos.y) < 30) { bd = d; best = b; } } return best; }
  changed(b) { if (this.bases.includes(b)) this.crew.changed(b); }
  /** After parts were set by hand or by a script. */
  placed(b, parts, d, op) {
    const g = this.g, big = d?.snap === 'plan'; b.pop(parts, big ? .035 : parts.length > 1 ? .03 : 0); const p = parts[Math.floor(parts.length / 2)], at = b.world(p); v.set(at.x, at.y, at.z); const st = p.s, soft = d?.cat === 'living' && !/wood/.test(''), snd = d?.id === 'field' ? 'dig' : st === 'canvas' || /rug|bed|sofa|banner|hammock/.test(p.p) ? 'place_cloth' : st === 'stone' && !soft ? 'place_stone' : /stove|coil|ringbell|brazier/.test(p.p) ? 'place_metal' : 'place_wood';
    g.audio?.play?.(snd, { pos: v }); if (d?.size && !big) g.fx?.simple?.('place', v, { w: d.size[0], d: Math.max(.6, d.size[1]), yaw: at.yaw }); g.player?.play?.('build'); if (big) for (let i = 0; i < 6; i++) setTimeout(() => g.audio?.play?.(i % 2 ? 'hammer' : 'place_wood', { pos: { ...at } }), i * 420);
    const L = []; for (const q of parts) if (!q.on && q.y < 3 && (DECKS.has(q.p) || this.book.get(q.p)?.snap !== 'run')) { const w = b.world(q), e = this.book.get(q.p); L.push([w.x, w.z, DECKS.has(q.p) || q.p === 'path' ? (big && q.p !== 'path' ? 3.2 : 2.3) : Math.max(e.size[0], e.size[1]) * .55 + .3]); }
    this.mow(L);
    if (d?.id === 'field' || d?.id === 'planter' || d?.id === 'trellis') this.use.sowNew(b, parts[0]); this.did('build:place', { base: b, part: d?.id, parts: parts.length, op }); this.home(b); if (this.mode.on) this.unstick(b);
  }
  /** Takes the plants away under new parts: what a bigger circle already covers is left out, and the rest goes a few at a time so that nothing stutters. */
  mow(L) { const Q = this.weeds; L.sort((p, q) => q[2] - p[2]); for (const c of L) if (!Q.some((o) => Math.hypot(o[0] - c[0], o[1] - c[1]) + c[2] * .6 <= o[2])) Q.push(c); if (Q.length === 1) this.mown(1); }
  mown(n) { while (n-- > 0 && this.weeds.length) { const [x, z, r] = this.weeds.shift(); this.g.world.flora?.clear?.(x, z, r); } }
  did(name, e) { this.g.bus.emit(name, e); }
  cleared(b, p, moving) { const g = this.g; if (p.fl) { g.world.unflatten?.(p.fl); if (!moving) delete p.fl; } if (!p.on && p.y < 3) { const w = b.world(p); if (this.weeds.length) this.mown(99); g.world.flora?.restore?.(w.x, w.z, 2.4); } if (p.d?.uid) p.d = undefined; }
  /** Four walls, a door, a roof and a bed: that is a home. */
  home(b) { if (b.life.home) return; const R = b.rooms.filter((r) => !r.open && r.doors)[0]; if (!R || !b.parts.some((p) => this.book.get(p.p)?.use?.includes('sleep'))) return; b.life.home = this.hours(); const w = b.world({ x: R.cells[0].x, y: R.y, z: R.cells[0].z }); v.set(w.x, w.y, w.z); this.g.fx?.simple?.('build', v, { radius: 5, height: 6 }); this.g.audio?.play?.('build_done', { pos: v }); this.g.ui?.toast?.('A home of your own. Rings can move in now.', { icon: 'home', kind: 'great' }); this.did('build:done', { base: b }); }
  // ---------- never stuck
  unstick(b) { const p = this.g.player, r = p.radius || .4; b.solid.friends.add(p.pos); const x = p.pos.x, z = p.pos.z; for (let i = 0; i < 6; i++) { v.copy(p.pos); if (!b.solid.push(v, r, 1.7)) break; p.pos.x = v.x; p.pos.z = v.z; } if (Math.hypot(p.pos.x - x, p.pos.z - z) > 3) { p.pos.x = x; p.pos.z = z; } const y = b.solid.floorAt(p.pos.x, p.pos.y + 1, p.pos.z); if (y > p.pos.y && y - p.pos.y < 1.05) p.pos.y = y + .02; }
  freeMe() { const p = this.g.player, b = p && this.near(p.pos, 2); if (!b) return; const [x, z] = b.toLocal(p.pos.x, p.pos.z), R = b.rooms.find(x, p.pos.y - b.y + .2, z); if (!R || R.open || R.doors) return; if (b.plan.stairAt(Math.round(x / 3) * 3, Math.round(z / 3) * 3, R.y) || R.cells.some((c) => b.plan.stairAt(c.x, c.z, R.y) || b.plan.stairAt(c.x, c.z, R.y - 3))) return; const c = R.cells[0]; for (let k = 3; k < 40; k += 1) { for (let a = 0; a < 8; a++) { const X = c.x + Math.cos(a * .785) * k, Z = c.z + Math.sin(a * .785) * k; if (b.rooms.find(X, R.y + .3, Z)) continue; const [wx, wz] = b.toWorld(X, Z), y = this.g.world.groundAt(wx, p.pos.y + 2, wz); if (b.solid.inside(wx, y + 1, wz, .5)) continue; p.pos.set(wx, y + .05, wz); this.g.ui?.toast?.('You forgot the door. Nobody saw it.', { icon: 'door' }); return; } } }

  // ---------- for everybody else
  /** Puts a part down without asking for material. pos in the world; o: {style, pal, v, base}. Returns the part. */
  place(id, pos, yaw = 0, o = {}) { if (this.plans[id]) return this.raise(id, pos, yaw); const d = this.book.get(id); if (!d) return null; let b = o.base || this.near(pos, 20); if (!b) { b = this.make({ x: pos.x, y: pos.y ?? this.g.world.heightAt(pos.x, pos.z), z: pos.z, yaw }); this.found(b); } const [x, z] = b.toLocal(pos.x, pos.z), y = (pos.y ?? this.g.world.groundAt(pos.x, 1e4, pos.z)) - b.y, r = ((Math.round((yaw - b.yaw) / (Math.PI / 12)) % 24) + 24) % 24, cell = d.snap === 'cell' || d.snap === 'roof' || d.snap === 'stair', q = { p: id, s: o.style || this.mode.style, c: o.pal || 0, x: cell ? Math.round(x / 3) * 3 : Math.round(x * 20) / 20, y: Math.round(y * 100) / 100, z: cell ? Math.round(z / 3) * 3 : Math.round(z * 20) / 20, r: cell && id !== 'stairs' ? 0 : r }; if (o.v !== undefined) q.v = o.v; b.add([q]); this.placed(b, [q], d); return q; }
  /** A whole ready home at a place. */
  raise(id, pos, yaw = 0) { const P = this.plans[id], g = this.g, b = this.make({ x: pos.x, y: g.world.heightAt(pos.x, pos.z), z: pos.z, yaw }); const m = this.mode, keep = [m.base, m.id, m.rot]; m.base = b; m.hit = { x: 0, y: 0, z: 0 }; let hi = -1e9; for (const p of P.parts) if (p.p === 'foundation' && !p.y) for (const a of [-1.4, 1.4]) for (const c of [-1.4, 1.4]) hi = Math.max(hi, b.ground(p.x + a, p.z + c)); const L = m.make({ snap: 'plan' }, { parts: P.parts, x: 0, z: 0, y: Math.round((hi + .12) * 100) / 100 }); [m.base, m.id, m.rot] = keep; this.found(b); b.name = P.name; b.add(L); this.placed(b, L, { snap: 'plan', id: 'plan:' + id }); return b; }
  remove(part) { for (const b of this.bases) if (b.parts.includes(part)) { this.mode.base = b; this.mode.take(part, true); this.mode.undos.pop(); return true; } return false; }
  inside(pos) { const b = this.near(pos, 1); if (!b) return false; const [x, z] = b.toLocal(pos.x, pos.z), R = b.rooms.find(x, pos.y - b.y + .3, z); return !!R && !R.open; }
  /** 0..1 how cosy it is where you are: for sleep and rest. */
  rested(pos = this.g.player.pos) { const b = this.near(pos, 3); return b ? clamp((this.inside(pos) ? .35 : .1) + b.stats.comfort / 90, 0, 1) : 0; }
  target(pos, ref) { return this.raids.target(pos, ref); }
  raid(level) { return this.raids.test(level); }
  get jobs() { return this.crew.J; } jobsFor(uid) { return this.crew.jobsFor(uid); } assign(uid, job) { return this.crew.assign(uid, job); } settle(uid, id) { return this.crew.settle(uid, id); } release(uid) { return this.crew.release(uid); } crewOf(id) { return this.crew.of(id); }
  store(id) { return this.base(id)?.stock || {}; } kitchenAt(pos) { return this.use.kitchenAt(pos); } water(pos, r) { this.use.water(pos, r); }
  collect(id) { const b = this.base(id); if (!b) return {}; const out = {}; for (const k in b.stock) { const n = b.stock[k]; if (!(n > 0)) continue; this.stock.give(k, n); this.g.bus.emit('item', { id: k, n }); out[k] = n; delete b.stock[k]; } this.g.audio?.play?.('ui_take'); return out; }

  // ---------- every frame
  update(dt) {
    const g = this.g, I = g.input, cam = g.camera.position, P = g.player.pos, still = !!g.settings?.v?.reducedMotion; if (!this.M) return; this.t += dt; if (this.M.own) this.M.U.uPT.value += dt; light(this.M, g.world); const night = this.M.U.uPNight.value; this.night = night;
    if (this.active) { if (g.combat?.inFight && g.combat?.engaged !== false && this.mode.t > 1 && this.raids.now) { this.leave(); g.ui?.toast?.('Put the hammer away, something is coming', { icon: 'horn', kind: 'warn' }); } else this.mode.update(dt); } else if (I.hit('build') && !g.ui?.current && g.player.controlled !== false && g.player.mode !== 'creature' && g.player.alive !== false) this.enter();
    if ((this.pick -= dt) <= 0) { this.pick = .5; for (const b of this.bases) { const d = Math.hypot(b.x - P.x, b.z - P.z) - b.stats.radius; if (d < 720 && !b.view) { b.load(this.M); b.solid.friends.add(P); } else if (d > 860 && b.view) b.unload(); } this.lampPick(cam, night); }
    if (this.weeds.length) this.mown(1); for (const b of this.bases) { this.doors(b, dt); b.tick(dt, cam, night, still); } this.glow(dt, night); this.crew.update(dt); this.raids.update(dt); this.use.update(dt); this.hud?.update(dt);
  }
  doors(b, dt) { if (!b.view || !b.solid.doors.size) return; const P = this.g.player.pos; if (Math.hypot(P.x - b.x, P.z - b.z) > b.stats.radius + 60) return; const L = (this._who ||= []); L.length = 0; L.push(P); for (const c of this.crew.bodies(b)) L.push(c); const S = b.solid; for (const d of S.doors.values()) { let want = false; for (const q of L) { const x = S.lx(q.x, q.z) - d.x, z = S.lz(q.x, q.z) - d.z, y = q.y - b.y - d.y; if (x * x + z * z < (d.w > 1.5 ? 6.5 : 3.6) && y > -1.2 && y < 2.4) { want = true; if (d.open < .05) d.dir = x * Math.sin(d.yaw) + z * Math.cos(d.yaw) > 0 ? 1 : -1; break; } } if (want !== !!d.want) { d.want = want; if (this.g.audio && b.view) { const w = b.world({ x: d.x, y: d.y, z: d.z }); this.g.audio.play?.(want ? 'door_open' : 'door_close', { pos: w, gain: .6 }); } } d.open += ((want ? 1 : 0) - d.open) * Math.min(1, dt * 7); if (d.open < .002) d.open = 0; } }
  lampPick(cam, night) { if (!this.lamps.length) return; const L = []; if (night > .05 || true) for (const b of this.bases) if (b.view && Math.hypot(b.x - cam.x, b.z - cam.z) < b.stats.radius + 25) for (const l of b.view.lamps) { const w = b.world({ x: l[0], y: l[1], z: l[2] }), d = Math.hypot(w.x - cam.x, w.y - cam.y, w.z - cam.z); if (d < 22) L.push([d / l[6], w, l]); } L.sort((a, b) => a[0] - b[0]); this.lamps.forEach((q, i) => { q.next = L[i] || null; }); }
  glow(dt, night) { const inn = this.g.player && this.inTick(dt); for (const q of this.lamps) { const a = q.to, n = q.next, same = (a && n && a[2] === n[2]) || a === n; if (!same) { q.k -= dt * 3; if (q.k <= 0) { q.k = 0; q.to = n; if (n) { const l = n[2]; q.l.position.set(n[1].x, n[1].y, n[1].z); q.l.color.setRGB(l[3] * l[3], l[4] * l[4], l[5] * l[5]); q.l.distance = l[6] * 1.6; } } } else q.k = Math.min(1, q.k + dt * 3); q.l.intensity = q.to ? q.k * q.to[2][7] * 16 * Math.max(night, inn ? .25 : 0) : 0; } }
  inTick(dt) { if ((this._it = (this._it || 0) - dt) <= 0) { this._it = .4; this._in = this.inside(this.g.player.pos); } return this._in; }
  dispose() { for (const o of this.off || []) o?.(); this.use.dispose(); this.raids.dispose(); for (const b of this.bases) b.dispose(); this.mode.dispose(); this.hud?.dispose(); this.baker?.dispose(); this.M?.dispose(); for (const q of this.lamps) q.l.removeFromParent(); }
}
void report; void WALLS;
