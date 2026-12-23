// Reads the game for the interface. Every other system may be missing, half built or a stand-in: nothing here may throw.
import { clamp, num, share, cap } from './dom.js';

const EMPTY = [];
export class State {
  constructor(g) { this.g = g; }
  cls(id) { return this.g.data.byId?.[id]?.cls || 'none'; }
  classOf(c) { return this.g.data.classes?.[c] || { name: cap(c), color: '#c8a060', color2: '#fff2d0', strong: EMPTY, weak: EMPTY }; }
  creature(id) { return this.g.data.byId?.[id] || null; }
  ringName(r) { const d = this.creature(r?.id); return d ? cap(d.stages?.[clamp((r.stage || 1), 1, 3) - 1]?.name || d.name) : 'Ring'; }
  stageName(d, s) { return cap(d?.stages?.[clamp(s, 1, 3) - 1]?.name || d?.name || ''); }
  bodyName(c) { return c?.name || this.stageName(c?.data, c?.stage || 3) || 'Creature'; }

  // ---------- the player ----------
  get body() { const p = this.g.player; return p?.mode === 'creature' && p.body ? p.body : null; }
  /** The creature that fights: worn, or walking along. */
  get partner() { return this.body || this.g.rings?.companion || null; }
  ringOut() { const R = this.g.rings; return R?.out || R?.worn || null; }
  life(a) { return a ? share(a.hp, a.maxHp) : 1; }
  energy(a) { return a ? share(a.energy ?? 100, a.maxEnergy || 100) : 1; }
  get stamina() { const p = this.g.player || {}; return share(p.stamina ?? 100, p.maxStamina || 100); }

  // ---------- the four attacks and the finisher ----------
  moves(actor) {
    const C = this.g.combat, d = actor?.data; let l = C?.abilities?.(actor) || C?.movesOf?.(actor) || C?.kit?.(actor); if (Array.isArray(l?.moves)) l = l.moves; if (Array.isArray(l) && l.length) return l;
    if (!d?.moves) return EMPTY; if (d === this.md && actor.stage === this.ms) return this.ml; this.md = d; this.ms = actor.stage; const open = d.moves.filter((m) => m.cost > 0); return (this.ml = open.slice(0, 4));
  }
  finisher(actor) { return actor ? this.g.combat?.finisherOf?.(actor) || actor.data?.finisher || null : null; }
  /** Seconds left before a move can be used again. */
  wait(actor, m) { const C = this.g.combat; if (!m || !actor) return 0; const v = C?.cooldown?.(actor, m) ?? actor.cools?.[m.id] ?? actor.cooldowns?.[m.id] ?? actor.cool?.[m.id] ?? 0; return typeof v === 'number' ? Math.max(0, v) : Math.max(0, num(v?.left)); }
  form() { const R = this.g.rings || {}; return { stage: R.form || 0, left: num(R.formLeft), time: num(R.formTime, 1) || 1, charge: num(R.charge) }; }

  // ---------- rings ----------
  get owned() { return this.g.rings?.owned || EMPTY; }
  ring(uid) { return uid == null ? null : this.owned.find((r) => r.uid === uid) || null; }
  slot(i) { return this.ring(this.g.rings?.equipped?.[i]); }
  need(r) { return Math.max(1, num(this.g.rings?.xpNeed?.(r.level), 40 + r.level * 12)); }
  get capacity() { return num(this.g.rings?.capacity, 12) || 12; }
  full(r) { return 1 - clamp(num(r.hunger, 0) / 100); }
  awake(r) { return clamp(num(r.rest, 100) / 100); }
  mood(r) { return typeof r.mood === 'string' ? r.mood : num(r.mood, 80) > 60 ? 'happy' : num(r.mood) > 30 ? 'restless' : 'sad'; }
  stats(d, level, stage) { const s = d?.stats || { hp: 100, atk: 25, def: 14, spd: 7 }, k = 1.035 ** ((level || 1) - 1), q = [0.7, 0.74, 0.87, 1][clamp(stage || 3, 1, 3)]; return { hp: Math.round(s.hp * k * q), atk: Math.round(s.atk * k * q), def: Math.round(s.def * k * q), spd: Math.round(s.spd * 10) / 10 }; }
  effect(a, b) { const v = this.g.combat?.effect?.(a, b); if (typeof v === 'number') return v; const c = this.classOf(a); return c.strong?.includes(b) ? 1.6 : c.weak?.includes(b) ? 0.5 : 1; }

  // ---------- the bag of things ----------
  get items() { const g = this.g, b = g.story?.items || g.story?.bag || g.people?.bag || g.rings?.items || {}; return Array.isArray(b) ? Object.fromEntries(b.map((i) => [i.id, i.n ?? i.count ?? 1])) : b; }
  item(id) { return this.g.data.items?.[id] || null; }

  // ---------- quests ----------
  quests() {
    const Q = this.g.data.quests || {}, st = this.g.story?.quests || {}, list = Array.isArray(Q) ? Q : Array.isArray(Q.quests) ? Q.quests : Object.entries(Q).filter(([, q]) => q && typeof q === 'object' && (q.name || q.title)).map(([id, q]) => ({ id, ...q }));
    return list.map((q) => { const s = st[q.id], done = this.g.story?.done?.(q.id) === true || s === 'done' || s?.done || s?.state === 'done' || false, step = num(typeof s === 'number' ? s : s?.step, 0); return { id: q.id, name: q.name || q.title, text: q.text || q.intro || q.summary || '', from: q.giver || q.from || '', kind: q.kind || q.type || (q.main ? 'main' : 'side'), steps: (q.steps || []).map((p) => (typeof p === 'string' ? { text: p } : p)), step, open: !!s || done, done, reward: q.reward || q.rewards || null, raw: q, state: s }; });
  }
  tracked() { const s = this.g.story; return s?.tracked?.id || s?.tracked || s?.tracking || s?.trackedId || null; }
}
