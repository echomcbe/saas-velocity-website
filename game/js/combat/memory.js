// Memories. A legendary whose ring you wear is no longer out in the world, but its place remembers it. Step into the quiet light at its arena (or at the place where it used to hide) and call the memory:
// it stands before you once more, in its risen form, stronger than you are. Nothing is lost when you fail. The ring is yours already, so a win brings a trinket, or a handful of material when you have them all.
//   combat.memories.list() -> [{id, cls, name, x, y, z, r, kind, level, tier, wins, best}]      combat.memories.open(id) -> ''  or the reason why not      combat.memories.start(id) -> the same info object as combat.boss
// Events: 'memory:start {id, creature, level, tier}', 'memory:won {id, uid, creature, first, wins, time, best, trinket, material}', 'memory:lost {id}'.   combat.boss.memory is true during the fight.
import * as THREE from 'three';
import { clamp } from '../util.js';
import { tierFor } from './tiers.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const NEAR = 70, REST = 120, RANK = { common: 0, fine: 1, rare: 2, legendary: 3 };

export class Memories {
  constructor(C) { this.C = C; this.g = C.g; this.wins = {}; this.t = 1; this.at = null; this.busy = false; this.quiet = new Map(); }
  init() {
    const g = this.g; g.save?.slice?.('memories', () => this.wins, (v) => { if (v && typeof v === 'object') this.wins = v; });
    this.C.off.push(g.bus.on('boss:end', (e) => { const c = e?.creature; if (!c?.memory) return; this.quiet.set(c.id, this.C.time + (e.won ? REST : 6)); if (e.won) this.won(c, e.time); else { g.bus.emit('memory:lost', { id: c.id }); this.C.later(1.2, () => c.dispose?.()); } }));
  }
  name(d) { return d.risen?.name || d.name; }
  owned(id) { let b = null; for (const r of this.g.rings?.owned || []) if (r.id === id && (!b || r.level > b.level)) b = r; return b; }
  /** The place of a legendary in the world. */
  place(id) { for (const s of this.g.creatures?.spawner?.special?.values?.() || []) if (s.id === id) return s; return null; }
  /** Is the real one still there (never beaten, only its ring came another way)? Then there is nothing to remember yet. */
  living(s) { return !!(s && this.g.creatures?.spawner?.allowed?.(s)); }
  /** How hard it will be: always a step above the strongest of your rings, and never easier than it was the first time. */
  weight(id, s = this.place(id)) { let top = 1; for (const r of this.g.rings?.owned || []) if (r.level > top) top = r.level; const first = (s && this.g.creatures?.spawner?.bossLevel?.(s)) || 20, level = clamp(Math.max(first, top + 2), 10, 62); return { level, tier: clamp(tierFor(level) + 1, 3, 14) }; }
  open(id) { const d = this.g.data.byId[id]; if (!d?.legendary || id === 'aeonyx') return 'No memory sleeps here'; if (!this.owned(id)) return 'You do not wear its ring yet'; const s = this.place(id); if (!s) return 'Its place is not known'; if (this.living(s)) return 'It still walks here in the flesh'; if (this.C.boss || this.C.match || this.C.inFight || this.busy) return 'Not in the middle of a fight'; if ((this.quiet.get(id) || 0) > this.C.time) return 'The light has to gather first'; return ''; }
  list() { const out = []; for (const s of this.g.creatures?.spawner?.special?.values?.() || []) { const d = this.g.data.byId[s.id]; if (!d || !this.owned(s.id) || this.living(s)) continue; const w = this.wins[s.id]; out.push({ id: s.id, cls: d.cls, name: this.name(d), x: s.x, y: s.y, z: s.z, r: s.r, kind: s.kind, ...this.weight(s.id, s), wins: w?.n || 0, best: w?.best || 0 }); } return out; }

  /** The quiet light on the ground, only where you are near. */
  update(dt) {
    if ((this.t -= dt) > 0) return; this.t = 0.6; const p = this.g.player; let s = null; if (!this.C.boss && !this.C.match && !this.busy && p?.pos && p.alive !== false) for (const q of this.g.creatures?.spawner?.special?.values?.() || []) { if (q.c && !q.c.gone && q.c.alive) continue; if (hyp(q.x - p.pos.x, q.z - p.pos.z) < NEAR && this.owned(q.id) && !this.living(q) && (this.quiet.get(q.id) || 0) <= this.C.time) { s = q; break; } }
    if (this.at?.s === s) { if (s && (this.at.again -= 0.6) <= 0) this.glow(this.at); return; } this.fade(); if (!s) return; const d = this.g.data.byId[s.id], y = this.g.world.groundAt(s.x, (s.y ?? p.pos.y) + 6, s.z), A = (this.at = { s, cls: d.cls, pos: new THREE.Vector3(s.x, y, s.z), again: 0, stop: null, off: null }); this.glow(A);
    A.off = p.addInteract?.({ pos: A.pos, r: 3.4, high: 5, human: false, beast: true, text: 'Call the memory of ' + this.name(d), when: () => !this.C.inFight, fn: () => this.ask(s.id) }) || null;
  }
  glow(A) { A.again = 28; const f = this.g.fx, old = A.stop; A.stop = f?.decal?.(A.pos, { cls: A.cls, radius: 3, time: 30, kind: 'ring', alpha: 0.6 }) || null; if (typeof old === 'function') old(1); f?.light?.(new THREE.Vector3(A.pos.x, A.pos.y + 1.6, A.pos.z), A.cls, 0.8, 29); }
  fade() { const A = this.at; if (!A) return; this.at = null; if (typeof A.stop === 'function') A.stop(0.6); if (typeof A.off === 'function') A.off(); }

  async ask(id) {
    const g = this.g, d = g.data.byId[id], w = this.weight(id), n = this.wins[id]?.n || 0; if (this.busy || this.open(id)) return; this.busy = true; let yes = true;
    try { if (typeof g.ui?.confirm === 'function') yes = await g.ui.confirm(`${this.name(d)} sleeps in this place, risen, and as strong as level ${w.level}. ${n ? `You have won ${n === 1 ? 'once' : n + ' times'}.` : 'Nobody has ever fought it like this.'} You lose nothing if you fall.`, { yes: 'Wake it', no: 'Let it sleep' }); } finally { this.busy = false; } if (yes) await this.start(id);
  }
  async start(id) {
    const g = this.g, C = this.C, d = g.data.byId[id]; if (this.open(id)) return null; const s = this.place(id), w = this.weight(id, s), p = g.player.pos; this.busy = true; this.fade(); let c = null;
    try {
      const y = g.world.groundAt(s.x, (s.y ?? p.y) + 6, s.z), pos = new THREE.Vector3(s.x, y, s.z), half = (d.risen?.size || d.size || 3) / 2, dx = p.x - pos.x, dz = p.z - pos.z, l = hyp(dx, dz) || 1, back = half * 1.25 + 7; pos.x = p.x - (l > 0.5 ? dx / l : Math.sin(g.player.yaw)) * back; pos.z = p.z - (l > 0.5 ? dz / l : Math.cos(g.player.yaw)) * back; // it rises across from you, never on top of you
      const away = hyp(pos.x - s.x, pos.z - s.z), lim = Math.max(6, (s.r || 30) * 0.6); if (away > lim) { pos.x = s.x + (pos.x - s.x) * lim / away; pos.z = s.z + (pos.z - s.z) * lim / away; } pos.y = g.world.groundAt(pos.x, y + 6, pos.z);
      c = await g.creatures.spawn(id, { stage: 3, risen: true, level: w.level, pos, boss: true, wild: true, legendary: true }); if (!c) return null; c.risen = true; c.memory = true; c.noPrize = true; c.hold = true; g.bus.emit('memory:start', { id, creature: c, ...w });
      const info = await C.startBoss(c, { tier: w.tier, memory: true, arena: { pos: new THREE.Vector3(s.x, y, s.z), radius: s.r, id: s.key, cls: d.cls } }); if (!info) { c.dispose?.(); return null; } return info;
    } catch (e) { console.error('memory: ' + (e?.stack || e)); c?.dispose?.(); return null; } finally { this.busy = false; }
  }
  won(c, time) {
    const g = this.g, w = (this.wins[c.id] ||= { n: 0, best: 0 }), first = !w.n, record = !w.best || time < w.best; w.n++; if (record) w.best = Math.round(time * 10) / 10; const X = g.rings?.charms, S = g.story, cls = c.data?.cls || c.cls; let trinket = null, material = null;
    if (X?.list) { const L = X.list.filter((t) => !t.from && !X.have?.(t.id)); let b = -1; for (const t of L) { const v = (RANK[t.rarity] || 0) + (t.cls === cls ? 4 : 0) + Math.random() * 0.9; if (v > b) { b = v; trinket = t; } } } const bag = X?.bag || S; if (trinket) bag?.give?.(trinket.id, 1); else if (bag?.give) { material = 'm_' + cls; bag.give(material, first ? 8 : 5); }
    g.bus.emit('memory:won', { id: c.id, uid: this.owned(c.id)?.uid || null, creature: c, first, wins: w.n, time, best: w.best, record, trinket: trinket?.id || null, material }); g.ui?.toast?.(trinket ? `The memory leaves you ${trinket.name}` : 'The memory leaves you a handful of its light', { icon: cls, kind: 'good' }); if (!first && record) g.ui?.toast?.(`Your fastest win here: ${Math.floor(time / 60)}:${String(Math.floor(time % 60)).padStart(2, '0')}`, { icon: cls });
  }
  dispose() { this.fade(); }
}
