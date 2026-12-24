// Why a wild ring creature is friendly or not. By day most ignore you, watch, warn or run; after dark the bold ones grow bolder and see you from further away.
// Whoever is hostile and near a camp or a base is drawn to it, alone or with its own family group. Nothing appears out of thin air and nothing runs on a timer: they are the animals that live around you.
import { clamp } from '../util.js';
import { natureOf, dark } from './nature.js';
import { awake } from './life.js';
import { drawPack } from './raid.js';

const BASE = { fierce: 0.62, proud: 0.42, curious: 0.34, calm: 0.17, shy: 0.03 }, flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z), R = Math.random;
const CALL = { ice: 1, fire: 1, light: 1, electric: 1 }; // light does not trouble these
export { dark };

export class Night {
  constructor(sys) { this.sys = sys; this.g = sys.g; this.own = new Set(); this.list = []; this.t = 0; this.pause = new Map(); this.villages = null; }

  // ---- places people care about ------------------------------------------------------------------------------
  /** Tells the animals about a camp or a base. place: {kind:'camp|base', pos, radius, light 0..1, food 0..1, guard 0..1, id}; every value may also be a function. Returns a function that ends it. Bases of game.building are known already. */
  care(place) { const q = { kind: 'camp', radius: 5, light: 0, food: 0.4, guard: 0, ...place }; this.own.add(q); this.t = 0; return () => { this.own.delete(q); this.t = 0; }; }
  find() { // all places worth a visit right now, refreshed every few seconds
    const L = this.list; L.length = 0; for (const q of this.own) if (q.pos) L.push(q); const B = this.g.building?.bases; if (Array.isArray(B)) for (const b of B) { const p = b?.pos || b; if (!p || !Number.isFinite(p.x) || L.some((q) => q.ref === b || flat(q.pos, p) < 6)) continue; L.push({ kind: 'base', ref: b, pos: p, radius: b.radius || b.r || 14, light: b.light ?? 0.3, food: b.food ?? 0.6, guard: b.guard ?? 0, id: b.id }); }
    const m = this.g.survival?.camps, mp = m && !Array.isArray(m) && (m.pos || this.g.survival.campAt); if (mp && Number.isFinite(mp.x) && !L.some((q) => flat(q.pos, mp) < 8)) L.push({ kind: 'camp', ref: m, pos: mp, radius: 4.5, light: m.fire ? 0.7 : 0, food: 0.5, guard: m.safety ?? 0, id: 'camp' });
    const p = this.g.player?.pos, v = p && this.village(p); if (v && this.nights(v) >= 3) L.push({ kind: 'village', pos: v, radius: v.r, light: 0.35, food: 0.7, guard: 0, id: v.id, cls: v.cls, village: v }); return L;
  }
  num(q, k) { const x = q[k]; return clamp(+(typeof x === 'function' ? x() : x) || 0, 0, 1); }

  // ---- villages ----------------------------------------------------------------------------------------------
  /** The village around this point, or null: {id, cls, x, y, z, r}. */
  village(p) {
    if (!this.villages) { const S = this.sys.spawner, lay = S.lay; this.villages = []; for (const [name, h] of Object.entries(S.homes || {})) { if (!Number.isFinite(h.x)) continue; const s = lay?.regionByName?.(name)?.site; this.villages.push({ id: lay?.regionByName?.(name)?.id || name, name, cls: h.cls, x: h.x, z: h.z, y: s?.h ?? this.g.world.heightAt(h.x, h.z), r: s?.r ? Math.min(150, s.r) : 60 }); } }
    for (const v of this.villages) if (flat(v, p) < v.r + 12 && Math.abs((p.y ?? v.y) - v.y) < 70) return v; return null;
  }
  /** Nights in a row in this village: the first two are always quiet. */
  nights(v) { const n = this.g.building?.raids?.nightsIn?.(v.id) ?? this.g.story?.nights?.count?.(v.id); return Number.isFinite(n) ? n : 0; }

  // ---- the one number ----------------------------------------------------------------------------------------
  /** How hostile this creature is at this place now, 0..1. Below 0.3 it leaves you alone, above 0.45 it may follow you in the dark. Without a creature: the boldest kinds that live here. */
  of(pos, c) {
    if (!pos) return 0; const g = this.g, w = g.world, hour = w.hour ?? 12, d = dark(hour); let base = 0, up = 1, cls = '', young = false;
    if (c) { const n = c.nature || natureOf(c.data || c); if (n.legendary || c.boss || c.lair || c.team === 'player' || c.alive === false) return 0; young = !!c.young; base = BASE[n.temper] ?? 0.2; up = awake(n.when, hour); if (c.group?.restless && d > 0.2) up = Math.max(up, 0.75 * d); cls = c.cls || n.id?.split('_')[0]; if (c.mind?.boldness !== undefined) base *= 0.85 + c.mind.boldness * 0.3; }
    else { const reg = w.regionAt?.(pos.x, pos.z), L = this.sys.spawner.pool(reg?.name || reg || ''), S = L.map((q) => { const n = natureOf(q); return n.lives === 'water' ? 0 : (BASE[n.temper] ?? 0.2) * (0.2 + 0.8 * awake(n.when, hour)); }).sort((p, q) => q - p); base = ((S[0] || 0) + (S[1] || 0) + (S[2] || 0)) / 3; }
    const calm = this.sys.peace.factor(pos); if (c?.group?.provoked > g.time) return 0.85; if (young || !calm) return 0; let h = base * (0.2 + 1.05 * d) * (0.2 + 0.8 * up) * calm; /* the story: unrest grows, falls near lit gates, is gone after the ending */ const v = this.village(pos); if (v) { const n = this.nights(v); if (n < 3 || d < 0.2) return 0; h *= clamp(0.5 + 0.18 * (n - 3), 0, 1.1); }
    const sky = String(w.weather || ''); if (/storm|thunder/i.test(sky)) h *= 1.2; else if (/fog|mist|ash|sand/i.test(sky)) h *= 1.14; else if (/rain|snow/i.test(sky)) h *= 1.05;
    h *= 0.86 + 0.34 * clamp(this.sys.levelAt(pos.x, pos.z) / 46, 0, 1); const st = this.sys.spawner.start; if (flat(st, pos) < 260) h *= 0.55; // wild land is bolder, the first meadow is gentle
    const p = g.player; if (p?.pos && flat(p.pos, pos) < 45) { const sp = p.vel ? Math.hypot(p.vel.x, p.vel.z) : 0; if (g.combat?.inFight) h += 0.09 * (0.3 + d); else h += 0.07 * clamp(g.survival?.noise ?? (sp > 6 ? 0.8 : 0), 0, 1); if (g.building?.active) h += 0.05; if (p.level && c?.level && p.level > c.level + 14) h *= 0.6; }
    const l = this.light(pos); if (l) h *= 1 - l * (CALL[cls] ? 0.12 : 0.5); const f = this.food(pos); if (f && base > 0.1) h += 0.14 * f * (0.25 + 0.75 * d) * (base < 0.2 ? 0.4 : 1); return clamp(h, 0, 1);
  }
  light(pos) { let k = 0; for (const q of this.list) { const d = flat(q.pos, pos) - q.radius; if (d < 14) k = Math.max(k, this.num(q, 'light') * clamp(1 - d / 14, 0, 1)); } return k; }
  food(pos) { let k = 0; for (const q of this.list) { const d = flat(q.pos, pos) - q.radius; if (d < 60) k = Math.max(k, this.num(q, 'food') * clamp(1 - d / 60, 0, 1)); } return k; }

  // ---- drawn to a place --------------------------------------------------------------------------------------
  /** Wild groups around a place that might come, the boldest first: [{group, leader, hostility, distance}]. Good for risk(pos) and for a night that is slept through. */
  around(pos, r = 130) {
    const out = []; for (const G2 of this.sys.groups) { if (G2.raid || !G2.members.length || G2.n.legendary) continue; const L = G2.members.find((c) => c.alive && !c.young && c.wild && !c.boss && !c.brain); if (!L) continue; const d = flat(L.pos, pos); if (d > r) continue; const h = L.mind?.name === 'sleep' ? 0 : this.of(pos, L); if (h > 0.02) out.push({ group: G2, leader: L, hostility: h, distance: d }); } return out.sort((p, q) => q.hostility - p.hostility);
  }
  /** This group goes for this place now. Returns the visit (see raid.js) or null when nobody in it is bold enough. */
  draw(group, place) { const q = { kind: 'camp', radius: 5, ...place }; return drawPack(this.sys, group, q, (c) => this.of(q.pos, c)); }
  /** Who is out in the dark without a fire is noticed from far. Now and then the boldest one around leaves its place and follows you; it always warns before it strikes (life.js prowl). One at a time, with long quiet spells between, never in a village and hardly ever on the first meadow. */
  lure(dt, hour) {
    const g = this.g, p = g.player, sys = this.sys; if (dark(hour) < 0.45 || sys.peace.on || sys.spawner.peace || !p?.pos || p.alive === false || p.cutsceneOn || p.controlled === false || g.rings?.busy || g.combat?.boss || g.combat?.match) return; if (g.combat?.inFight) { this.lureAt = Math.max(this.lureAt || 0, g.time + 75); return; }
    if (g.time < (this.lureAt || 0) || this.village(p.pos) || sys.spawner.hush(p.pos.x, p.pos.z, p.pos.y, 20)) return; for (const q of this.list) if (flat(q.pos, p.pos) < q.radius + 12) return; /* a camp or a base has its own visitors, see tick */ let L = null, top = 0.33;
    for (const G2 of sys.groups) { if (G2.raid || G2.sated > g.time || G2.n.legendary || !G2.members.length || G2.n.lives === 'water' || !/fierce|proud/.test(G2.n.temper)) continue; const c = G2.leader; if (!c?.alive || !c.wild || c.young || c.boss || c.brain || !c.mind) continue; if (c.mind.name === 'prowl' || c.mind.name === 'attack') return; if (c.mind.name === 'sleep' || c.mind.rank > 1) continue; const d = flat(c.pos, p.pos); if (d > 110 || Math.abs(c.pos.y - p.pos.y) > 40) continue; const h = this.of(p.pos, c) * (1 - d / 330); if (h > top) { top = h; L = c; } }
    if (!L || R() > dt * 0.024 * clamp((top - 0.26) / 0.3, 0.2, 1.3)) return; this.lureAt = g.time + 70 + R() * 70; L.mind.stalk = 60 + R() * 50; L.mind.run('prowl', L.mind.prowl(p, true), 2);
  }
  tick(dt) { // about once a second
    this.lure(dt, this.g.world.hour ?? 12); this.t -= dt; if (this.t <= 0) { this.t = 3; this.find(); } if (!this.list.length || this.sys.spawner.peace) return; const g = this.g, hour = g.world.hour ?? 12; if (dark(hour) < 0.25 || this.sys.peace.on || g.player.cutsceneOn || g.combat?.boss || g.combat?.match) return;
    for (const q of this.list) {
      let here = 0; if (this.sys.raids) for (const r of this.sys.raids) if (flat(r.place.pos, q.pos) < 8) here++; if (here >= (q.kind === 'camp' ? 1 : 2)) { this.pause.set(q.pos, g.time + 50); continue; } if (this.pause.get(q.pos) > g.time) continue;
      const guard = this.num(q, 'guard'); for (const G2 of this.sys.groups) {
        if (G2.raid || G2.sated > g.time || G2.n.legendary || !G2.members.length || G2.n.lives === 'water') continue; const L = G2.leader; if (!L || !L.alive || !L.wild || L.boss || L.brain || L.mind?.name === 'sleep' || L.mind?.rank > 1) continue; const d = flat(L.pos, q.pos) - q.radius; if (d > 130 || Math.abs(L.pos.y - q.pos.y) > 45) continue;
        const h = this.of(q.pos, L); if (h < 0.3 || d > 25 + 130 * h) continue; if (R() < dt * 0.02 * Math.pow((h - 0.22) / 0.6, 1.5) * (1 - guard * 0.6)) { if (this.draw(G2, q)) break; G2.sated = g.time + 40; }
      }
    }
  }
}
