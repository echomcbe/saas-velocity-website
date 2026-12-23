// Who lives where. The land is cut into squares; each square remembers the family that lives in it, so the same herd is there when you come back. Squares wake up out of sight and go to sleep out of sight.
import * as THREE from 'three';
import { clamp, rng, rand } from '../util.js';
import { NATURE, natureOf, sizeAt } from './nature.js';
import { Group, awake } from './life.js';

const CELL = 104, LIMIT = { low: { radius: 165, count: 16 }, medium: { radius: 215, count: 28 }, high: { radius: 270, count: 44 } }, v = new THREE.Vector3(), nrm = new THREE.Vector3(), START = { x: 1434, z: -246 };
export const stageFor = (level) => (level >= 34 ? 3 : level >= 16 ? 2 : 1);
const hash = (x, z, s = 0) => (Math.imul(x * 374761393 + z * 668265263 + s * 2246822519, 1274126177) ^ (x << 13)) >>> 0;

export class Spawner {
  constructor(sys) { this.sys = sys; this.g = sys.g; this.cells = new Map(); this.live = new Set(); this.pools = {}; this.t = 0; this.busy = 0; this.special = new Map(); this.quiet = 0; this.start = START; this.places = null; this.enabled = true; }
  async init() {
    const L = LIMIT[this.g.quality?.name] || LIMIT.medium; this.radius = L.radius; this.count = L.count; try { this.lay = await import('../world/layout.js'); } catch (e) { this.lay = null; }
    const lay = this.lay, P = this.g.data.places || {}; if (lay?.REGIONS?.goldgrass?.site) this.start = lay.REGIONS.goldgrass.site; if (P.start) this.start = Array.isArray(P.start) ? { x: P.start[0], z: P.start[P.start.length - 1] } : P.start.pos ? { x: P.start.pos[0], z: P.start.pos[2] ?? P.start.pos[1] } : P.start;
    if (this.g.query?.get('flat')) this.start = { x: 0, z: 0 }; this.keep = []; if (lay && !this.g.query?.get('flat')) { for (const s of lay.SITES || []) this.keep.push([s.x, s.z, s.r + 14]); for (const s of lay.SPOTS || []) this.keep.push([s.x, s.z, s.r]); for (const a of Object.values(lay.ARENAS || {})) this.keep.push([a.x, a.z, a.r + 12]); }
    this.plan();
  }

  // ---- how strong ------------------------------------------------------------------------------------------
  levelAt(x, z) { return clamp(Math.round(2 + Math.hypot(x - this.start.x, z - this.start.z) / 88), 2, 52); }

  // ---- bosses and legendaries ------------------------------------------------------------------------------
  plan() {
    const g = this.g, P = g.data.places || {}, lay = this.lay, flat = !!g.query?.get('flat'), A = Array.isArray(P.arenas) ? P.arenas : Object.entries(P.arenas || {}).map(([cls, q]) => ({ cls, ...q })); this.special.clear(); const has = new Set();
    const xyz = (q) => { const p = q.pos || q.at || q; return Array.isArray(p) ? { x: p[0], y: p.length > 2 ? p[1] : null, z: p[p.length - 1] } : { x: p.x, y: p.y ?? p.h ?? null, z: p.z }; };
    for (const q of A) { const cls = q.cls || q.class || q.id, id = q.boss?.id || (typeof q.boss === 'string' ? q.boss : null) || q.creature || (g.data.byId[`${cls}_L1`] ? `${cls}_L1` : null); if (!id || !g.data.byId[id]) continue; const p = xyz(q); if (!Number.isFinite(p.x)) continue; has.add(id); this.special.set('arena:' + (q.id || cls), { kind: 'arena', key: q.id || cls, cls, id, ...p, r: q.r || q.radius || 50, level: q.level || q.boss?.level || Math.min(56, this.levelAt(p.x, p.z) + 8), needs: q.needs || q.requires || null, done: q.done || q.flag || null, hour: null }); }
    if (!A.length && lay?.ARENAS && !flat) for (const [cls, q] of Object.entries(lay.ARENAS)) { const id = `${cls}_L1`; if (!g.data.byId[id]) continue; has.add(id); this.special.set('arena:' + cls, { kind: 'arena', key: cls, cls, id, x: q.x, y: q.h, z: q.z, r: q.r, level: Math.min(56, this.levelAt(q.x, q.z) + 8), needs: null, done: null }); }
    if (!flat && lay) for (const c of g.data.creatures) { // the second legendary of a class has no arena: it wanders near one hidden place of its home
      if (!c.legendary || has.has(c.id)) continue; const n = natureOf(c), reg = n.homes.map((h) => lay.regionByName(h)).find((r) => r && r.kind !== 'under') || lay.regionByName(n.homes[0]); if (!reg) continue; const r = rng(hash(c.n, c.id.charCodeAt(0) * 7 + c.id.charCodeAt(1))), an = r() * 6.283, d = reg.r * (0.45 + r() * 0.3); this.special.set('lair:' + c.id, { kind: 'lair', key: c.id, cls: c.cls, id: c.id, x: reg.x + Math.sin(an) * d, y: null, z: reg.z + Math.cos(an) * d, r: 40, level: Math.min(56, this.levelAt(reg.x, reg.z) + 9), when: n.when });
    }
  }
  allowed(s) { const S = this.g.story?.flags || {}, F = (q) => (!q ? true : Array.isArray(q) ? q.every(F) : typeof q === 'string' ? (q[0] === '!' ? !S[q.slice(1)] : !!S[q]) : true); if (S['beaten:' + s.id] || S['boss:' + s.key] || (s.done && S[s.done])) return false; if (this.beaten?.has(s.id)) return false; return F(s.needs); }
  async specials(p) {
    for (const s of this.special.values()) {
      const d = Math.hypot(s.x - p.x, s.z - p.z), near = s.y == null || Math.abs(s.y - p.y) < 160; if (s.c?.gone) s.c = null;
      if (s.c) { const c = s.c, up = !s.when || awake(s.when, this.g.world.hour ?? 12) > 0.35; if (!c.brain && c.alive && this.g.combat?.boss?.creature !== c && (d > 330 || (s.kind === 'lair' && !up && !c.seen)) && !(c.seen && d < 420)) { c.dispose(); s.c = null; } continue; }
      if (s.loading || d > 270 || !near || !this.allowed(s)) continue; if (s.when && awake(s.when, this.g.world.hour ?? 12) < 0.5) continue; s.loading = true;
      try {
        const y = s.y ?? this.g.world.groundAt(s.x, p.y + 80, s.z), c = await this.sys.spawn(s.id, { stage: 3, level: s.level, pos: v.set(s.x, y, s.z).clone(), boss: s.kind === 'arena', wild: true, legendary: true }); if (!c) continue; s.c = c; c.arena = s.kind === 'arena' ? s : null; c.lair = s; const n = c.nature, G2 = new Group(this.sys, c.data, n, c.pos, { range: s.r * 0.7 }); G2.add(c); G2.mood = s.kind === 'arena' ? 'rest' : 'roam'; if (s.kind === 'arena') G2.choose = () => { G2.mood = 'rest'; G2.until = this.g.time + 60; }; this.sys.groups.add(G2); this.g.bus.emit('creature:legendary', { creature: c, arena: c.arena });
      } finally { s.loading = false; }
    }
  }

  // ---- who fits here ---------------------------------------------------------------------------------------
  pool(region) { // thin regions borrow visitors that would live there in nature
    if (this.pools[region]) return this.pools[region]; let L = this.g.data.creatures.filter((c) => !c.legendary && natureOf(c).homes.includes(region)); if (L.length < 10) L = L.concat(this.g.data.creatures.filter((c) => !c.legendary && !L.includes(c) && NATURE[c.id]?.homes.includes(region))); if (L.length < 4) L = this.g.data.creatures.filter((c) => !c.legendary);
    return (this.pools[region] = L);
  }
  /** What the ground is like at a spot. */
  sample(x, z, p, o = {}) {
    const w = this.g.world, deepCave = p.y < w.heightAt(p.x, p.z) - 18, y = w.groundAt(x, deepCave ? p.y + 8 : p.y + 70, z), s = w.waterAt(x, z), deep = s - y; o.x = x; o.z = z; o.y = y; o.deep = deep; o.surface = s; const n = w.normalAt ? w.normalAt(x, z, nrm) || nrm : nrm.set(0, 1, 0); o.steep = 1 - n.y; o.lava = this.lava(x, z); o.near = deep > 0; if (!o.near) for (let i = 0; i < 6; i++) { const a = i * 1.047; if (w.waterAt(x + Math.sin(a) * 17, z + Math.cos(a) * 17) > w.heightAt(x + Math.sin(a) * 17, z + Math.cos(a) * 17) + 0.1) { o.near = true; break; } }
    const r = w.regionAt(x, z); o.region = deepCave ? 'Hollowdeep' : p.y > 215 && y > 200 && /Skyshards|Stormbreak/.test(r?.name || r) ? 'The Skyshards' : r?.name || r || ''; return o;
  }
  lava(x, z) { const w = this.g.world; if (w.liquidAt) return w.liquidAt(x, z) === 'lava'; if (!this.lay) return false; for (const l of this.lay.LAKES || []) if (l.kind === 'lava' && Math.hypot((x - l.x) / l.rx, (z - l.z) / l.rz) < 1) return true; return false; }
  fits(n, o) { // 0 cannot live here, more is better
    if (o.lava) return n.id.startsWith('fire') && n.lives === 'water' ? 3 : 0; const P = n.P; if (P.sea) { if (o.deep < n.size * 0.75 + 0.9) return 0; if (n.want.includes('d') && o.deep < 6) return 0.15; if (n.want.includes('b') && o.deep > 22) return 0.2; return 1.4; }
    if (P.bed) return o.deep > 0.6 && o.deep < 16 ? 1.3 : 0; if (n.lives === 'water') return o.near && o.deep < 3 && o.deep > -9 ? 2.2 : 0; if (o.deep > 0.15) return n.flies && o.deep > 0.15 && n.want.includes('s') ? 0.7 : 0; let k = 1; if (n.want.includes('s')) k *= o.near ? 2.2 : 0.12; if (n.want.includes('c')) k *= o.steep > 0.1 ? 1.6 : 0.6; else if (o.steep > 0.2) k *= n.flies ? 0.6 : 0.1; return k;
  }
  choose(cell, p) {
    const r = rng(hash(cell.x, cell.z, cell.day)), hour = this.g.world.hour ?? 12, S = {}; let best = null; const dry = r() < 0.72;
    for (let i = 0; i < 9 && !best; i++) { this.sample(cell.x * CELL + (r() - 0.5) * CELL * 0.9, cell.z * CELL + (r() - 0.5) * CELL * 0.9, p, S); if (Math.abs(S.y - p.y) > 150 || S.region === 'The Halo') continue; if (this.keep.some((k) => Math.hypot(S.x - k[0], S.z - k[1]) < k[2])) continue; if (i < 5 && dry !== S.deep < 0.15) continue; if (S.steep > 0.45) continue; best = S; } if (!best) return null;
    const far = Math.hypot(best.x - this.start.x, best.z - this.start.z), L = this.pool(best.region), W = []; let sum = 0; for (const c of L) { const n = natureOf(c); let k = this.fits(n, best) * (0.12 + awake(n.when, hour)); if (k > 0) { let same = 0; for (const q of this.live) if (q.id === c.id) same++; k *= Math.pow(0.18, same); if (far < 260 && n.temper === 'fierce') k = 0; if (far < 700 && n.size > 4) k *= 0.35; } W.push(k); sum += k; } if (sum <= 0) return null;
    let t = r() * sum, i = 0; while (i < W.length - 1 && (t -= W[i]) > 0) i++; const rec = L[i], n = natureOf(rec), base = this.levelAt(best.x, best.z), rare = r() < 0.035, members = [], count = rare ? 1 : Math.round(n.min + r() * (n.max - n.min));
    for (let k = 0; k < count; k++) { // the first is the grown leader; families bring young, herds are mixed
      const young = n.company === 'y' ? k >= Math.max(1, Math.min(2, count - 1)) : (n.company === 'h' || n.company === 'p' || n.company === 'k') && k > 2 && r() < 0.35, lead = k === 0 && count > 1; let level = Math.max(1, base + Math.round((r() - 0.5) * 4)); if (lead) level += 3; if (young) level = Math.max(1, Math.round(level * 0.6)); let stage = stageFor(level); if (rare) { level += 6; stage = 3; } else if (young) stage = 1; else if (n.company === 'y' && count > 1) { stage = Math.max(2, stage); level = Math.max(level, stage === 2 ? base + 4 : level); } else if (lead && r() < 0.6) { stage = Math.min(3, stage + 1); level += 3; } members.push({ stage, level: Math.min(58, level), young, scale: 0.94 + r() * 0.13 });
    }
    return { id: rec.id, x: best.x, y: best.y, z: best.z, wet: best.deep > 0.3, surface: best.surface, members, rare };
  }

  // ---- waking and sleeping squares -------------------------------------------------------------------------
  hidden(x, y, z, size, min) { // true when the player cannot see something appear there
    const cam = this.g.camera, d = Math.hypot(x - cam.position.x, z - cam.position.z); if (d < min) return false; if (d > this.radius * 0.78) return true; this.sys.ball.center.set(x, y + size * 0.5, z); this.sys.ball.radius = size + 5; return !this.sys.frustum.intersectsSphere(this.sys.ball);
  }
  update(dt) {
    if (!this.enabled || !this.g.player?.pos) return; this.t -= dt; if (this.t > 0) return; this.t = 0.4; const p = this.g.player.pos, cx = Math.round(p.x / CELL), cz = Math.round(p.z / CELL), R = Math.ceil(this.radius / CELL), day = Math.floor((this.g.time || 0) / 900); if (this.last && this.last.distanceTo(p) > 120) this.quiet = 3; (this.last ||= p.clone()).copy(p); this.quiet = Math.max(0, this.quiet - 0.4); this.specials(p).catch((e) => console.error('legendary: ' + (e?.stack || e)));
    for (const cell of this.live) { const G2 = cell.group; if (!G2) continue; if (!G2.members.length) { this.live.delete(cell); this.sys.groups.delete(G2); cell.group = null; cell.plan = null; cell.sleep = (this.g.time || 0) + 420; continue; } let near = 1e9, seen = false, busy = false; for (const c of G2.members) { near = Math.min(near, c.pos.distanceTo(p)); if (c.seen) seen = true; if (c.brain) busy = true; } if (!busy && ((near > this.radius + 35 && !seen) || near > this.radius + 95)) this.close(cell); }
    if (this.busy > 1) return; let count = 0; for (const c of this.sys.list) if (c.wild && !c.boss) count++; if (count >= this.count) return; let pickCell = null, best = 1e9;
    for (let x = cx - R; x <= cx + R; x++) for (let z = cz - R; z <= cz + R; z++) { const k = (x + 4096) * 8192 + z + 4096, d = Math.hypot(x * CELL - p.x, z * CELL - p.z); if (d > this.radius) continue; let cell = this.cells.get(k); if (!cell) this.cells.set(k, (cell = { k, x, z, day, plan: undefined, group: null, sleep: 0, use: rng(hash(x, z, 77))() < 0.86 })); if (!cell.use || cell.group || cell.sleep > this.g.time) continue; if (d < best) { if (cell.plan === undefined || cell.day !== day) { cell.day = day; cell.plan = this.choose(cell, p); cell.id = cell.plan?.id; if (!cell.plan) { cell.sleep = (this.g.time || 0) + 60; continue; } } if (!cell.plan) { cell.plan = undefined; continue; } const q = cell.plan; if (Math.abs(q.y - p.y) > 170) { cell.sleep = (this.g.time || 0) + 15; continue; } if (!this.hidden(q.x, q.y, q.z, 5, this.quiet > 0 ? 26 : 46)) continue; best = d; pickCell = cell; } }
    if (pickCell) this.open(pickCell).catch((e) => console.error('spawn: ' + (e?.stack || e)));
  }
  async open(cell) {
    const q = cell.plan, rec = this.g.data.byId[q.id], n = natureOf(rec), w = this.g.world; cell.id = q.id; this.live.add(cell); this.busy++; const G2 = new Group(this.sys, rec, n, v.set(q.x, q.y, q.z)); cell.group = G2; G2.cell = cell; G2.choose();
    try { let i = 0; for (const m of q.members) { const an = i * 2.4 + q.x, r = i ? (1.2 + n.size * 0.8) * Math.sqrt(i) : 0; let x = q.x + Math.sin(an) * r, z = q.z + Math.cos(an) * r; if (!G2.fits(x, z, v)) { x = q.x; z = q.z; } const air = n.flies && /soar|glide|hover|roam|fish/.test(G2.mood), y = q.wet ? w.waterAt(x, z) - 1.5 - sizeAt(n, m.stage) * 0.5 : w.groundAt(x, q.y + 3, z) + (air ? n.P.alt[0] : 0); const c = await this.sys.spawn(q.id, { stage: m.stage, level: m.level, wild: true, scale: m.scale * (q.rare ? 1.18 : 1), rare: q.rare, medium: air ? 'air' : undefined, pos: v.set(x, y, z).clone(), yaw: rand(0, 6.28) }); if (!c) continue; c.plan = m; G2.add(c, m.young); i++; } G2.think(1); this.sys.groups.add(G2); if (!i) { this.live.delete(cell); cell.group = null; } } finally { this.busy--; }
  }
  close(cell) { const G2 = cell.group; if (!G2) return; for (const c of [...G2.members]) c.dispose(); G2.end(); this.sys.groups.delete(G2); cell.group = null; this.live.delete(cell); if (cell.plan && Math.random() < 0.25) cell.plan = undefined; }
  lost(c) { const cell = c.group?.cell; if (cell?.plan && c.plan) { const i = cell.plan.members.indexOf(c.plan); if (i >= 0) cell.plan.members.splice(i, 1); } } // beaten: it is not there next time
  reset() { for (const cell of [...this.live]) this.close(cell); this.cells.clear(); }
}
