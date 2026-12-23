// Who lives where. The land is cut into squares; each square remembers the family that lives in it, so the same herd is there when you come back. Squares wake up out of sight and go to sleep out of sight.
import * as THREE from 'three';
import { clamp, rng, rand } from '../util.js';
import { NATURE, stageSize, natureOf, sizeAt } from './nature.js';
import { Group, awake } from './life.js';

const CELL = 104, LIMIT = { low: { radius: 165, count: 16 }, medium: { radius: 215, count: 28 }, high: { radius: 270, count: 44 } }, v = new THREE.Vector3(), nrm = new THREE.Vector3(), START = { x: 1434, z: -246 };
const GREAT = { low: 2, medium: 3, high: 5 }; // how many homes of giants may be awake at once, on top of all others
/** From how far away a body of this many metres is there to be seen: 270 m for the usual ones, 500 m for giants. */
export const reachOf = (size) => clamp(120 + size * 28, 270, 500);
const BIGGEST = 7.5; // metres: whoever is longer lives on one of the great open places (world/layout.js STAGES), not in an ordinary square
export const stageFor = (level) => (level >= 34 ? 3 : level >= 16 ? 2 : 1);
const hash = (x, z, s = 0) => (Math.imul(x * 374761393 + z * 668265263 + s * 2246822519, 1274126177) ^ (x << 13)) >>> 0;

export class Spawner {
  constructor(sys) { this.sys = sys; this.g = sys.g; this.cells = new Map(); this.live = new Set(); this.pools = {}; this.t = 0; this.busy = 0; this.special = new Map(); this.quiet = 0; this.start = START; this.places = null; this.enabled = true; this.known = {}; this.homes = {}; }
  async init() {
    const L = LIMIT[this.g.quality?.name] || LIMIT.medium; this.radius = L.radius; this.count = L.count; try { this.tiers = (await import('../combat/tiers.js')).TIERS; } catch (e) { this.tiers = null; } try { this.lay = await import('../world/layout.js'); } catch (e) { this.lay = null; }
    const lay = this.lay, P = this.g.data.places || {}; if (lay?.REGIONS?.goldgrass?.site) this.start = lay.REGIONS.goldgrass.site; if (P.start) this.start = Array.isArray(P.start) ? { x: P.start[0], z: P.start[P.start.length - 1] } : P.start.pos ? { x: P.start.pos[0], z: P.start.pos[2] ?? P.start.pos[1] } : P.start;
    if (this.g.query?.get('flat')) this.start = { x: 0, z: 0 }; this.keep = []; if (lay && !this.g.query?.get('flat')) { for (const s of lay.SITES || []) this.keep.push([s.x, s.z, s.r + 14]); for (const s of lay.SPOTS || []) this.keep.push([s.x, s.z, s.r]); for (const a of Object.values(lay.ARENAS || {})) this.keep.push([a.x, a.z, a.r + 12]); }
    this.plan(); this.greatest = GREAT[this.g.quality?.name] || GREAT.medium;
  }
  /** Homes of the giants: one family on each of the wide places that the land keeps free for them. The same giant lives there every time you come. */
  planGreat() {
    this.greats = []; const lay = this.lay, D = this.g.data; if (!lay?.STAGES || this.g.query?.get('flat')) return; const used = {}, lairs = [...this.special.values()].filter((s) => s.kind === 'lair');
    for (const st of lay.STAGES) {
      if (lairs.some((s) => Math.hypot(s.x - st.x, s.z - st.z) < 260)) continue; const name = lay.REGIONS[st.region]?.name || st.region, cls = this.homes[name]?.cls, bay = st.kind === 'bay', close = Math.hypot(st.x - this.start.x, st.z - this.start.z) < 900, r = rng(hash(Math.round(st.x), Math.round(st.z), 5)); let sum = 0; const W = [];
      const L = D.creatures.filter((c) => { if (c.legendary) return false; const n = natureOf(c); return (n.homes.includes(name) || c.cls === cls) && n.size >= 6.5 && (n.P.sea ? bay : bay ? n.flies || n.amph : n.lives !== 'water') && !(close && n.temper === 'fierce'); }); if (!L.length) continue;
      for (const c of L) { const n = natureOf(c), k = Math.pow(n.size, 1.5) * (c.cls === cls ? 1.4 : 1) * (n.homes.includes(name) ? 1 : 0.4) * Math.pow(0.12, used[c.id] || 0); W.push(k); sum += k; } let t = r() * sum, i = 0; while (i < W.length - 1 && (t -= W[i]) > 0) i++; const c = L[i], n = natureOf(c); used[c.id] = (used[c.id] || 0) + 1;
      this.greats.push({ great: st, id: c.id, x: st.x, z: st.z, reach: reachOf(n.size), size: n.size, day: -1, plan: undefined, group: null, sleep: 0, seed: Math.floor(r() * 1e6), k: 'great:' + st.id });
    }
  }
  /** Who is at home there today. */
  family(cell, p) {
    const st = cell.great, n = natureOf(this.g.data.byId[cell.id]), S = {}, day = Math.floor((this.g.time || 0) / 900), r = rng(cell.seed + day * 977); let best = null, score = 0; for (let i = 0; i < 14; i++) { const an = i * 2.4, d = st.r * 0.5 * Math.sqrt(i / 14); this.sample(st.x + Math.sin(an) * d, st.z + Math.cos(an) * d, p, S); const deep = n.P.sea ? S.deep > n.size * 0.42 + 0.9 : n.lives === 'water' ? S.deep > -6 : S.deep < 0.2 || n.floats || n.flies; if (!deep) continue; const k = (1 - S.steep) * (n.P.sea ? Math.min(1, S.deep / (n.size * 0.8)) : this.level4(S.x, S.y, S.z, n.size)) + r() * 0.1; if (k > score) { score = k; best = { ...S }; } } if (!best) return null;
    const base = this.levelAt(st.x, st.z), level = Math.min(58, Math.max(base + 5, 16)), members = [{ stage: 3, level, young: false, scale: 0.97 + r() * 0.1 }], more = n.company === 's' ? 0 : r() < 0.7 ? 1 + (r() < 0.35 ? 1 : 0) : 0; for (let i = 0; i < more; i++) members.push({ stage: 1, level: Math.max(2, Math.round(level * 0.55)), young: true, scale: 0.94 + r() * 0.13 });
    return { id: cell.id, x: best.x, y: best.y, z: best.z, wet: best.deep > 0.3, surface: best.surface, members, rare: false, range: st.r * 0.7 };
  }
  /** 1 = even ground under a body of this length, 0 = far too steep or broken. */
  level4(x, y, z, size) { const w = this.g.world, r = size * 0.5; let k = 1; for (let i = 0; i < 6; i++) { const a = i * 1.0472, h = w.groundAt(x + Math.sin(a) * r, y + r, z + Math.cos(a) * r); k = Math.min(k, 1 - Math.abs(h - y) / (r * 0.9)); } return Math.max(0, k); }
  /** Is there room for a body of this length: away from villages, bosses and roads, on ground that is even enough? */
  room(x, y, z, size, sea) { if (this.keep.some((k) => Math.hypot(x - k[0], z - k[1]) < k[2] + size * 0.6)) return false; const L = this.g.world.land; if (!sea && size > 3.5 && L?.roadAt && L.roadAt(x, z) < size * 0.8 + 2) return false; return sea || size < 3.5 || this.level4(x, y, z, size) > 0.25; }

  // ---- how strong ------------------------------------------------------------------------------------------
  levelAt(x, z) { return clamp(Math.round(2 + Math.hypot(x - this.start.x, z - this.start.z) / 108), 2, 46); }

  // ---- villages, bosses and legendaries --------------------------------------------------------------------
  // Every class has a home village. One of its two legendaries guards that village in the arena of the class; the other one hides far off and only shows itself once the story sets `legend:<id>`.
  plan() {
    const g = this.g, P = g.data.places || {}, lay = this.lay, flat = !!g.query?.get('flat'), V = g.data.villages || {}, villages = {}, C = g.data.classes || {}; for (const q of Array.isArray(V) ? V : V.villages || Object.values(V)) if (q?.cls) villages[q.cls] = q;
    const A = Array.isArray(P.arenas) ? P.arenas : Object.entries(P.arenas || {}).map(([cls, q]) => ({ cls, ...q })), xyz = (q) => { const p = q.pos || q.at || q; return Array.isArray(p) ? { x: p[0], y: p.length > 2 ? p[1] : null, z: p[p.length - 1] } : { x: p.x, y: p.y ?? p.h ?? null, z: p.z }; }; this.special.clear(); this.homes = {}; this.pools = {};
    for (const cls of new Set(g.data.creatures.map((c) => c.cls))) {
      const vil = villages[cls] || {}, home = vil.region || C[cls]?.home, reg = lay?.regionByName(home), site = reg?.site || reg, guard = vil.guardian || `${cls}_L1`, second = vil.second || (guard.endsWith('_L1') ? `${cls}_L2` : `${cls}_L1`); if (home) this.homes[reg?.name || home] = { cls, x: vil.pos ? xyz(vil).x : site?.x, z: vil.pos ? xyz(vil).z : site?.z };
      const q = A.find((a) => (a.cls || a.class || a.id) === cls) || (!A.length && !flat ? lay?.ARENAS?.[cls] : null);
      if (q && g.data.byId[guard]) { const p = xyz(q); if (Number.isFinite(p.x)) this.special.set('arena:' + cls, { kind: 'arena', key: q.id || cls, cls, id: guard, x: p.x, y: p.y, z: p.z, r: q.r || q.radius || 50, level: q.level || q.boss?.level || Math.min(56, this.levelAt(p.x, p.z) + 8), needs: q.needs || q.requires || null, done: q.done || q.flag || null }); }
      if (flat || !g.data.byId[second]) continue; const n = natureOf(g.data.byId[second]), hide = vil.hide || vil.hidden || P.lairs?.[second]; let at = hide ? xyz(hide) : null;
      if (!at || !Number.isFinite(at.x)) { if (!lay) continue; const L = n.homes.map((h) => lay.regionByName(h)).filter((r) => r && r.kind !== 'under'), rr = L.find((r) => r.name !== home) || L[0] || reg; if (!rr) continue; const r = rng(hash(g.data.byId[second].n, cls.charCodeAt(0) * 7 + cls.charCodeAt(1))); if (rr.kind === 'sky' && lay.ISLES?.length) { const I = lay.ISLES.filter((q) => q.r > 60 && !Object.values(lay.ARENAS).some((a) => Math.hypot(a.x - q.x, a.z - q.z) < q.r) && Math.hypot(q.x - rr.site.x, q.z - rr.site.z) > 200), q = I[Math.floor(r() * I.length)] || lay.ISLES[0]; at = { x: q.x, y: q.y, z: q.z }; } else { const an = r() * 6.283, d = rr.r * (0.45 + r() * 0.25); at = { x: rr.x + Math.sin(an) * d, y: null, z: rr.z + Math.cos(an) * d }; } }
      this.special.set('lair:' + second, { kind: 'lair', key: second, cls, id: second, x: at.x, y: at.y, z: at.z, r: clamp(n.size * (n.rise || 1.2) * 1.5 + 8, 36, 60), level: vil.secondLevel || Math.min(60, Math.max(48, this.levelAt(at.x, at.z) + 9)), needs: 'legend:' + second, when: n.when, find: !hide, even: n.size > 7 && at.y == null && !n.P.sea });
    }
    this.planGreat();
  }
  /** Boss steps: gates already lit + 1 for guardians, 13 for the hidden ones. The level of the boss comes from its step, so no guardian is ever a wall. */
  tier(s) { if (s.kind === 'lair') return 13; const S = this.g.story, F = S?.flags || {}; let lit = S?.gates; if (typeof lit !== 'number') { lit = 0; for (const n in F) if (F[n] && n.startsWith('gate:')) lit++; } return clamp(lit + 1, 1, 12); }
  bossLevel(s) { return this.tiers?.[this.tier(s)]?.level || s.level; }
  allowed(s) { const S = this.g.story?.flags || {}, F = (q) => (!q ? true : Array.isArray(q) ? q.every(F) : typeof q === 'string' ? (q[0] === '!' ? !S[q.slice(1)] : !!S[q]) : true); if (S['beaten:' + s.id] || S['boss:' + s.key] || (s.done && S[s.done])) return false; if (this.beaten?.has(s.id)) return false; return F(s.needs); }
  /** A hidden place was only guessed from the map: move it to ground (or water) where this animal can really live. */
  settle(s, n, p) { s.find = false; const S = {}, x0 = s.x, z0 = s.z; let best = 0; for (let i = 0; i < 48; i++) { const an = i * 2.4, d = 22 * Math.sqrt(i), k = this.fits(n, this.sample(x0 + Math.sin(an) * d, z0 + Math.cos(an) * d, p, S)) * (S.steep > 0.3 ? 0.1 : 1) * (this.keep.some((q) => Math.hypot(S.x - q[0], S.z - q[1]) < q[2]) ? 0.05 : 1); if (k > best * 1.15) { best = k; s.x = S.x; s.z = S.z; s.y = S.deep > 1 && n.P.sea ? S.surface - 1.5 - n.size * 0.5 : S.y; } } }
  /** A giant among the hidden ones needs even ground: the best spot within 90 m of its place. */
  flatten(s, n) { s.even = false; const w = this.g.world, x0 = s.x, z0 = s.z; let best = -1; for (let i = 0; i < 30; i++) { const an = i * 2.4, d = 16.5 * Math.sqrt(i), x = x0 + Math.sin(an) * d, z = z0 + Math.cos(an) * d, y = w.heightAt(x, z); if (w.waterAt(x, z) > y + 0.3 && !n.flies) continue; const k = this.level4(x, y, z, n.size) - d / 400 + (w.land?.roadAt && w.land.roadAt(x, z) < n.size * 0.8 + 2 ? -0.6 : 0); if (k > best) { best = k; s.x = x; s.z = z; } } }
  async specials(p) {
    for (const s of this.special.values()) {
      const far = (s.reach ||= reachOf(natureOf(this.g.data.byId[s.id]).size));
      const d = Math.hypot(s.x - p.x, s.z - p.z), near = s.y == null || Math.abs(s.y - p.y) < 160; if (s.c?.gone) s.c = null;
      if (s.c) { const c = s.c, up = !s.when || awake(s.when, this.g.world.hour ?? 12) > 0.35; if (!c.brain && c.alive && this.g.combat?.boss?.creature !== c && (d > far + 60 || (s.kind === 'lair' && !up && !c.seen)) && !(c.seen && d < far + 140)) { c.dispose(); s.c = null; } continue; }
      if (s.loading || s.away || d > far || !near || !this.allowed(s)) continue; if (s.find && p) { this.settle(s, natureOf(this.g.data.byId[s.id]), p); continue; } if (s.even) { this.flatten(s, natureOf(this.g.data.byId[s.id])); continue; } if (s.when && awake(s.when, this.g.world.hour ?? 12) < 0.5) continue; s.loading = true;
      try {
        const y = s.y ?? this.g.world.groundAt(s.x, p.y + 80, s.z), c = await this.sys.spawn(s.id, { stage: 3, level: this.bossLevel(s), pos: v.set(s.x, y, s.z).clone(), boss: true, wild: true, legendary: true }); if (!c) continue; s.c = c; c.arena = s.kind === 'arena' ? s : null; c.lair = s; const n = c.nature, G2 = new Group(this.sys, c.data, n, c.pos, { range: s.r * 0.7 }); G2.add(c); G2.mood = s.kind === 'arena' ? 'rest' : 'roam'; if (s.kind === 'arena') G2.choose = () => { G2.mood = 'rest'; G2.until = this.g.time + 60; }; this.sys.groups.add(G2); this.g.bus.emit('creature:legendary', { creature: c, arena: c.arena });
      } finally { s.loading = false; }
    }
  }

  // ---- who fits here ---------------------------------------------------------------------------------------
  /** The class village that this spot belongs to: that of its region, or a much closer one across the border. */
  homeOf(o) { let H = this.homes?.[o.region], d = H ? Math.hypot(o.x - H.x, o.z - H.z) : 1e9; for (const k in this.homes) { const q = this.homes[k], e = Math.hypot(o.x - q.x, o.z - q.z); if (q !== H && e < (H ? Math.min(480, d * 0.45) : 850) && e < d) { H = q; d = e; } } return H || null; }
  pool(region, cls = this.homes?.[region]?.cls) { // the twelve of the class at home here come first, then visitors that live there in nature too
    const key = region + '|' + (cls || ''); if (this.pools[key]) return this.pools[key]; const all = this.g.data.creatures.filter((c) => !c.legendary), home = cls; let L = all.filter((c) => c.cls === home || natureOf(c).homes.includes(region)); if (L.length < 10) L = L.concat(all.filter((c) => !L.includes(c) && NATURE[c.id]?.homes.includes(region))); if (L.length < 4) L = all; return (this.pools[key] = L);
  }
  /** What the ground is like at a spot. */
  sample(x, z, p, o = {}) {
    const w = this.g.world, deepCave = p.y < w.heightAt(p.x, p.z) - 18, y = w.groundAt(x, deepCave ? p.y + 8 : p.y + 70, z), s = w.waterAt(x, z, y + 1), deep = s - y; o.x = x; o.z = z; o.y = y; o.deep = deep; o.surface = s; const n = w.normalAt ? w.normalAt(x, z, nrm) || nrm : nrm.set(0, 1, 0); o.steep = 1 - n.y; o.lava = this.lava(x, z); o.near = deep > 0; if (!o.near) for (let i = 0; i < 6; i++) { const a = i * 1.047; if (w.waterAt(x + Math.sin(a) * 17, z + Math.cos(a) * 17) > w.heightAt(x + Math.sin(a) * 17, z + Math.cos(a) * 17) + 0.1) { o.near = true; break; } }
    const r = w.regionAt(x, z); o.cave = deepCave; o.region = deepCave ? 'Hollowdeep' : p.y > 215 && y > 200 && /Skyshards|Stormbreak/.test(r?.name || r) ? 'The Skyshards' : r?.name || r || ''; return o;
  }
  lava(x, z) { const w = this.g.world; if (w.liquidAt) return w.liquidAt(x, z) === 'lava'; if (!this.lay) return false; for (const l of this.lay.LAKES || []) if (l.kind === 'lava' && Math.hypot((x - l.x) / l.rx, (z - l.z) / l.rz) < 1) return true; return false; }
  fits(n, o, grown = 3, native = false) { // 0 cannot live here, more is better
    if (o.lava) return n.id.startsWith('fire') && n.lives === 'water' ? 3 : 0; const P = n.P; if (P.sea) { if (o.deep < n.size * stageSize(n.size, grown) * 0.42 + 0.9) return 0; if (native) return 2.4; if (n.want.includes('d') && o.deep < 6) return 0.15; if (n.want.includes('b') && o.deep > 22) return 0.2; return 1.4; }
    if (P.bed) return o.deep > 0.6 && o.deep < 16 ? 1.3 : 0; if (n.lives === 'water') return o.near && o.deep < 3 && o.deep > -9 ? 2.2 : 0; if (o.deep > 0.15) return n.flies && o.deep > 0.15 && n.want.includes('s') ? 0.7 : 0; let k = 1; if (n.want.includes('s')) k *= o.near ? 2.2 : 0.12; if (n.want.includes('c')) k *= o.steep > 0.1 ? 1.6 : 0.6; else if (o.steep > 0.2) k *= n.flies ? 0.6 : 0.1; return k;
  }
  choose(cell, p) {
    const r = rng(hash(cell.x, cell.z, cell.day)), hour = this.g.world.hour ?? 12, S = {}; let best = null; const dry = r() < 0.6, road = this.g.world.land?.roadAt && r() < 0.7 ? this.g.world.land : null;
    const isles = p.y > 170 && this.lay?.ISLES && p.y - this.g.world.heightAt(p.x, p.z) > 45 ? this.lay.ISLES.filter((q) => Math.abs(q.y - p.y) < 150 && Math.hypot(q.x - cell.x * CELL, q.z - cell.z * CELL) < q.r + CELL * 0.7) : null; if (isles && !isles.length) return null; // up here only the islands carry anybody
    const pool = isles && !dry ? (this.lay.POOLS || []).find((q) => Math.hypot(q.x - cell.x * CELL, q.z - cell.z * CELL) < CELL * 0.75 && Math.abs(q.level - p.y) < 150) : null;
    for (let i = 0; i < (isles ? 40 : 26) && !best; i++) { let x = cell.x * CELL + (r() - 0.5) * CELL * 0.9, z = cell.z * CELL + (r() - 0.5) * CELL * 0.9; if (pool && i < 14) { const an = r() * 6.283, d = Math.sqrt(r()) * 0.8; x = pool.x + Math.sin(an) * d * (pool.rx || pool.r); z = pool.z + Math.cos(an) * d * (pool.rz || pool.r); } if (isles && !isles.some((q) => Math.hypot(q.x - x, q.z - z) < q.r * 0.88)) continue; this.sample(x, z, p, S); if (isles && S.y < 170) continue; if (Math.abs(S.y - p.y) > 150 || S.region === 'The Halo') continue; if (this.keep.some((k) => Math.hypot(S.x - k[0], S.z - k[1]) < k[2])) continue; if (i < 8 && dry !== S.deep < 0.15) continue; if (i < 6 && road && !isles) { const d = road.roadAt(S.x, S.z); if (d > 27 || d < 11) continue; } /* where people walk there is more to see */ if (S.steep > (i < 14 ? 0.4 : 0.55)) continue; best = S; } if (!best) return null;
    const far = Math.hypot(best.x - this.start.x, best.z - this.start.z), H = best.cave ? null : this.homeOf(best), L = this.pool(best.region, H?.cls), W = [], close = H ? clamp(1.5 - Math.hypot(best.x - H.x, best.z - H.z) / 700, 0, 1) : 0, grown = Math.min(3, stageFor(this.levelAt(best.x, best.z)) + 1); let sum = 0, least = 1e9; if (H) for (const c of L) if (c.cls === H.cls && this.fits(natureOf(c), best, grown, true) > 0) least = Math.min(least, this.known[c.id] || 0); for (const c of L) { const n = natureOf(c), native = c.cls === H?.cls; let k = this.fits(n, best, grown, native) * (0.12 + awake(n.when, hour)) * (native ? 1.6 : H ? 0.26 - 0.18 * close : 1) / (1 + (native ? ((this.known[c.id] || 0) - least) * 0.8 : (this.known[c.id] || 0) * 0.3)); if (k > 0) { let same = 0; for (const q of this.live) if (q.id === c.id) same++; k *= Math.pow(0.18, same); if (far < 260 && n.temper === 'fierce') k = 0; if (far < 700 && n.size > 4) k *= 0.35; } W.push(k); sum += k; } if (sum <= 0) return null;
    let t = r() * sum, i = 0; while (i < W.length - 1 && (t -= W[i]) > 0) i++; const rec = L[i], n = natureOf(rec); this.known[rec.id] = (this.known[rec.id] || 0) + 1; const base = this.levelAt(best.x, best.z), rare = r() < 0.035, members = [], count = rare ? 1 : Math.round(n.min + r() * (n.max - n.min));
    for (let k = 0; k < count; k++) { // the first is the grown leader; families bring young, herds are mixed
      if (k && n.size > 6.5) break; // the great ones roam alone here, their families live on the wide open places
      const young = n.company === 'y' ? k >= Math.max(1, Math.min(2, count - 1)) : (n.company === 'h' || n.company === 'p' || n.company === 'k') && k > 2 && r() < 0.35, lead = k === 0 && count > 1; let level = Math.max(1, base + Math.round((r() - 0.5) * 4)); if (lead) level += 3; if (young) level = Math.max(1, Math.round(level * 0.6)); let stage = stageFor(level); if (rare) { level += 6; stage = 3; } else if (young) stage = 1; else if (n.company === 'y' && count > 1) { stage = Math.max(2, stage); level = Math.max(level, stage === 2 ? base + 4 : level); } else if (lead && r() < 0.6) { stage = Math.min(3, stage + 1); level += 3; } while (stage > 1 && sizeAt(n, stage) > BIGGEST) stage--; /* grown giants are not met in an ordinary place */ members.push({ stage, level: Math.min(58, level), young, scale: 0.94 + r() * 0.13 });
    }
    const longest = Math.max(...members.map((m) => sizeAt(n, m.stage))); if (longest > 3 && !isles && !best.cave && !this.room(best.x, best.y, best.z, longest, n.P.sea)) { this.known[rec.id]--; return null; }
    return { id: rec.id, x: best.x, y: best.y, z: best.z, wet: best.deep > 0.3, surface: best.surface, members, rare };
  }

  // ---- waking and sleeping squares -------------------------------------------------------------------------
  hidden(x, y, z, size, min, reach = this.radius) { // true when the player cannot see something appear there
    const cam = this.g.camera, d = Math.hypot(x - cam.position.x, z - cam.position.z); if (d < min) return false; if (d > reach * 0.78) return true; this.sys.ball.center.set(x, y + size * 0.5, z); this.sys.ball.radius = size + 5; return !this.sys.frustum.intersectsSphere(this.sys.ball);
  }
  update(dt) {
    if (!this.enabled || !this.g.player?.pos) return; this.t -= dt; if (this.t > 0) return; this.t = 0.4; const p = this.g.player.pos, cx = Math.round(p.x / CELL), cz = Math.round(p.z / CELL), R = Math.ceil(this.radius / CELL), day = Math.floor((this.g.time || 0) / 900); if (this.last && this.last.distanceTo(p) > 120) this.quiet = 3; (this.last ||= p.clone()).copy(p); this.quiet = Math.max(0, this.quiet - 0.4); this.specials(p).catch((e) => console.error('legendary: ' + (e?.stack || e)));
    let awake2 = 0; for (const cell of this.live) { const G2 = cell.group, R2 = cell.great ? cell.reach + 25 : this.radius; if (cell.great) awake2++; if (!G2 || G2.opening) continue; if (!G2.members.length) { this.live.delete(cell); this.sys.groups.delete(G2); cell.group = null; cell.plan = null; cell.sleep = (this.g.time || 0) + (cell.great ? 1800 : 420); continue; } let near = 1e9, seen = false, busy = false; for (const c of G2.members) { near = Math.min(near, c.pos.distanceTo(p)); if (c.seen) seen = true; if (c.brain) busy = true; } if (!busy && ((near > R2 + 35 && !seen) || near > R2 + 95)) this.close(cell); }
    if (this.busy > 1) return; if (this.greats?.length && awake2 < this.greatest) { let g2 = null, gd = 1e9; for (const q of this.greats) { if (q.group || q.sleep > this.g.time) continue; const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < q.reach && d < gd) { gd = d; g2 = q; } } if (g2) { if (!g2.plan || g2.day !== day) { g2.day = day; g2.plan = this.family(g2, p); } const q = g2.plan; if (!q || Math.abs(q.y - p.y) > 190) g2.sleep = (this.g.time || 0) + 25; else if (this.hidden(q.x, q.y, q.z, g2.size, 90, g2.reach)) { this.open(g2).catch((e) => console.error('giant: ' + (e?.stack || e))); return; } } }
    let count = 0; for (const c of this.sys.list) if (c.wild && !c.boss && !c.group?.cell?.great) count++; const V = this.g.player.vel, sp = V ? Math.hypot(V.x, V.z) : 0, fx = sp > 1.5 ? V.x / sp : 0, fz = sp > 1.5 ? V.z / sp : 0; if (count >= this.count && !(sp > 1.5 && this.leave(p, fx, fz))) return; let pickCell = null, best = 1e9, fresh = 0;
    for (let x = cx - R; x <= cx + R; x++) for (let z = cz - R; z <= cz + R; z++) { const k = (x + 4096) * 8192 + z + 4096, d = Math.hypot(x * CELL - p.x, z * CELL - p.z); if (d > this.radius) continue; let cell = this.cells.get(k); if (!cell) this.cells.set(k, (cell = { k, x, z, day, plan: undefined, group: null, sleep: 0, use: rng(hash(x, z, 77))() < 0.86 })); if (!cell.use || cell.group || cell.sleep > this.g.time) continue; const rank = d - ((x * CELL - p.x) * fx + (z * CELL - p.z) * fz) * 0.7; if (rank < best) { // squares ahead of you wake up first
        if (cell.plan === undefined || cell.day !== day) { if (fresh++ > 3) continue; cell.day = day; cell.plan = this.choose(cell, p); cell.id = cell.plan?.id; if (!cell.plan) { cell.sleep = (this.g.time || 0) + 60; continue; } } if (!cell.plan) { cell.plan = undefined; continue; } const q = cell.plan; if (Math.abs(q.y - p.y) > 170) { cell.sleep = (this.g.time || 0) + 15; continue; } if (!this.hidden(q.x, q.y, q.z, 5, this.quiet > 0 ? 26 : 46)) continue; best = rank; pickCell = cell; } }
    if (pickCell) this.open(pickCell).catch((e) => console.error('spawn: ' + (e?.stack || e)));
  }
  /** The land is full and you move on: the family furthest behind you, out of sight, goes to sleep so that somebody ahead can wake up. */
  leave(p, fx, fz) { let far = 62, out = null; for (const cell of this.live) { const G2 = cell.group; if (!G2 || cell.great || G2.opening || !G2.members.length || G2.raid) continue; let near = 1e9, ok = true; for (const c of G2.members) { if (c.seen || c.brain || c.raider || c.friendly) { ok = false; break; } near = Math.min(near, -((c.pos.x - p.x) * fx + (c.pos.z - p.z) * fz)); } if (ok && near > far) { far = near; out = cell; } } if (out) this.close(out); return !!out; }
  async open(cell) {
    const q = cell.plan, rec = this.g.data.byId[q.id], n = natureOf(rec), w = this.g.world; cell.id = q.id; this.live.add(cell); this.busy++; const G2 = new Group(this.sys, rec, n, v.set(q.x, q.y, q.z), { range: q.range }); cell.group = G2; G2.cell = cell; G2.opening = true; G2.choose(); // its shapes may still be loading: nobody may close this square before all are here
    try { let i = 0; for (const m of q.members) { const an = i * 2.4 + q.x, r = i ? (1.2 + (sizeAt(n, q.members[0].stage) + sizeAt(n, m.stage)) * 0.45) * Math.sqrt(i) : 0; let x = q.x + Math.sin(an) * r, z = q.z + Math.cos(an) * r; if (!G2.fits(x, z, v)) { x = q.x; z = q.z; } const air = n.flies && /soar|glide|hover|roam|fish/.test(G2.mood), y = q.wet ? w.waterAt(x, z) - 1.5 - sizeAt(n, m.stage) * 0.5 : w.groundAt(x, q.y + 3, z) + (air ? n.P.alt[0] : 0); const c = await this.sys.spawn(q.id, { stage: m.stage, level: m.level, wild: true, scale: m.scale * (q.rare ? 1.18 : 1), rare: q.rare, medium: air ? 'air' : undefined, pos: v.set(x, y, z).clone(), yaw: rand(0, 6.28) }); if (!c) continue; c.plan = m; G2.add(c, m.young); i++; } G2.think(1); this.sys.groups.add(G2); if (!i) { this.live.delete(cell); cell.group = null; } } finally { this.busy--; G2.opening = false; }
  }
  close(cell) { const G2 = cell.group; if (!G2) return; for (const c of [...G2.members]) c.dispose(); G2.end(); this.sys.groups.delete(G2); cell.group = null; this.live.delete(cell); if (cell.plan && !cell.great && Math.random() < 0.25) cell.plan = undefined; }
  lost(c) { const cell = c.group?.cell; if (cell?.plan && c.plan) { const i = cell.plan.members.indexOf(c.plan); if (i >= 0) cell.plan.members.splice(i, 1); } } // beaten: it is not there next time
  reset() { for (const cell of [...this.live]) this.close(cell); for (const q of this.greats || []) { q.sleep = 0; q.day = -1; } this.cells.clear(); this.known = {}; }
}
