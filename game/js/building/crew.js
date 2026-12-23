// Ring creatures that live at a base: where they sleep, what they eat, what they do all day and what comes out of it.
// Everything runs on game hours, so a night you sleep through counts, and so does the time you were away from the game.
import { clamp } from '../util.js';
import { Settle } from './settle.js';

const SKILL = [0, .75, 1, 1.4], NIGHT = new Set(['guard', 'light', 'fire', 'build']), WHEEL = new Set(['wind', 'forge', 'craft', 'mine', 'chop']), HEAT = new Set(['cook', 'forge', 'brew']);
// what goes in for one piece that comes out
const NEED = { grilled_fish: { raw_fish: 1 }, roast_meat: { raw_meat: 1 }, berry_pot: { meadow_berries: 3 }, nails: { ore: 1 }, brass_part: { ore: 2 }, rope: { fibre: 2 }, arrow: { wood: 1 }, wool: { fibre: 3 }, flour: { wild_barley: 1 } };
const PERHOUR = 1 / 5; // "mins" in jobs.json / 5 = game hours for one round

export class Crew {
  constructor(B) { this.B = B; this.g = B.g; this.J = {}; this.C = {}; this.prog = {}; this.run = new Map(); this.t = 0; this.last = null; this.news = null; this.home = new Settle(this); }
  data(d) { this.J = d?.jobs || {}; this.C = d?.creatures || {}; }
  get R() { return this.g.rings; }
  ring(uid) { return (this.R?.owned || []).find((r) => r.uid === uid) || null; }
  of(id) { return (this.R?.owned || []).filter((r) => r.base === id && (r.home || r.job)); }
  skill(r, job) { const q = this.C[r?.id]?.jobs?.find((j) => j[0] === job); return q ? q[1] : 0; }
  named(r) { return this.R?.name?.(r) || this.g.data.byId?.[r.id]?.name || 'Your creature'; }
  words(L) { const n = L.map((id) => this.B.book.get(id)?.name || id); return (/^[AEIOU]/.test(n[0]) ? 'an ' : 'a ') + (n.length > 1 ? n.slice(0, -1).join(', ') + ' or ' + n[n.length - 1] : n[0]); }
  baseOf(r) { return this.B.base(r?.base) || null; }

  // ---------- who can do what
  jobsFor(uid) {
    const r = this.ring(uid), mine = this.C[r?.id]?.jobs || [], b = this.baseOf(r) || this.B.near(this.g.player.pos, 60) || this.B.bases[0]; return mine.map(([id, k]) => { const j = this.J[id]; if (!j) return null; const at = b?.stats.stations.get(id)?.length; return { id, name: j.name, text: j.text + (r.job === id && this.why(r) ? ' ' + this.why(r) : ''), icon: j.icon, good: k / 3, can: !!at, why: b ? `Build ${this.words(j.at)} first` : 'You need a base first' }; }).filter(Boolean);
  }
  why(r) { return this.prog[r.uid]?.why || ''; }
  assign(uid, job) {
    const r = this.ring(uid); if (!r) return false; if (!job) { this.R.setJob?.(uid, null, r.base); this.stop(uid); return true; } if (!this.skill(r, job)) return false; const b = this.baseOf(r) || this.B.near(this.g.player.pos, 60) || this.B.bases.find((q) => q.stats.stations.get(job)); if (!b || !b.stats.stations.get(job)?.length) return false;
    if (!r.home) this.settle(uid, b.id, job); else { this.R.setJob?.(uid, job, b.id); this.stop(uid); } return true;
  }
  stop(uid) { const w = this.run.get(uid); if (w) w.wait = 0; const c = this.R?.standins?.get?.(uid); if (c?.working) c.mind?.finish?.(false); delete this.prog[uid]?.why; }
  /** A ring creature moves in. It gets the best free nest and starts with the work it likes most. */
  async settle(uid, id, job) {
    const r = this.ring(uid), b = this.B.base(id) || this.B.near(this.g.player.pos, 60) || this.B.bases[0]; if (!r || !b || !this.R.standin) return false; const best = job || (this.C[r.id]?.jobs || []).filter(([j]) => b.stats.stations.get(j)).sort((p, q) => q[1] - p[1])[0]?.[0] || null; const p = this.home.place(b, r); await this.R.standin(uid, p.pos, { base: b.id, radius: clamp(b.stats.radius, 7, 18), nest: p.nest, food: this.home.food(b), yaw: p.yaw }); if (!r.home) return false; r.base = b.id; if (best) this.R.setJob?.(uid, best, b.id);
    this.g.ui?.toast?.(best ? `${this.named(r)} lives here now. First job: ${this.J[best].name.toLowerCase()}.` : `${this.named(r)} lives here now`, { id: r.id, kind: 'good' }); return true;
  }
  release(uid) { this.stop(uid); this.home.of.delete(uid); this.run.delete(uid); return this.R?.bringHome?.(uid); }
  homeless(b) { for (const r of this.of(b.id)) this.release(r.uid); }
  changed(b) { b.recrew = .8; }

  // ---------- how good life is here
  happy(b) { const L = this.of(b.id); if (!L.length) return 0; let fed = 0; for (const r of L) fed += 1 - clamp((r.hunger - 30) / 50, 0, 1); return clamp(clamp(b.stats.comfort / 70, 0, 1) * .4 + fed / L.length * .3 + clamp(b.stats.beds / L.length, 0, 1) * .2 + (L.length > 1 ? .1 : 0), 0, 1); }
  working(b, job) { let k = 0; for (const r of this.of(b.id)) if (r.job === job && b.stats.stations.get(job)) k += this.skill(r, job); return k; }
  pace(b, r, k) { const j = r.job; let v = SKILL[k] * (.85 + .4 * (b.happy || 0)) * (r.hunger > 68 ? .5 : 1) * (1 + Math.min(.45, this.working(b, 'carry') * .1)); if (WHEEL.has(j)) v *= 1 + Math.min(.4, this.working(b, 'power') * .12); if (HEAT.has(j)) v *= 1 + Math.min(.4, this.working(b, 'fire') * .1); return v; }

  // ---------- the work itself, h = game hours that went by
  hours(b, h, quiet) {
    const L = this.of(b.id), J = this.J, hour = this.g.world.hour ?? 12; b.happy = this.happy(b); b.crewLight = Math.min(.45, this.working(b, 'light') * .12); b.crewGuard = Math.min(.5, this.working(b, 'guard') * .11);
    const farm = this.working(b, 'farm'), wet = this.working(b, 'water'); this.B.use.grow(b, h * (1 + Math.min(.6, farm * .12) + Math.min(.5, wet * .12) + (b.stats.kinds?.waterwheel ? .15 : 0)), farm > 0); const mend = this.working(b, 'build'); if (mend) this.B.raids.mend(b, h * .1 * mend); const heal = this.working(b, 'heal');
    for (const r of L) {
      if (heal && r.hp < 1) r.hp = clamp(r.hp + h * .08 * heal, 0, 1); if (r.hunger > 46) this.eat(b, r); const k = this.skill(r, r.job); if (!k) continue; const j = J[r.job]; if (!b.stats.stations.get(r.job)) { this.tell(r, `It needs ${this.words(j.at)}.`); continue; } if (!quiet && !NIGHT.has(r.job) && !this.up(r, hour) && h < 1) continue; const P = (this.prog[r.uid] ||= { v: 0, i: 0 });
      if (!j.makes?.length) { delete P.why; P.xp = (P.xp || 0) + h; if (P.xp >= 3) { P.xp -= 3; this.grown(b, r, k); } continue; } P.v += h * this.pace(b, r, k) / (j.mins * PERHOUR); let guard = 24; while (P.v >= 1 && guard--) { P.v -= 1; if (!this.make(b, r, j, P, k)) { P.v = .6; break; } }
    }
  }
  grown(b, r, k) { this.R.growth?.worked?.(r.uid); this.R.gainXp?.(r.uid, Math.round((5 + 3 * k) * (1 + Math.min(.6, this.working(b, 'study') * .15)))); }
  room(b) { let n = 0; for (const k in b.stock) n += b.stock[k]; return b.stats.store - n; }
  tell(r, why) { (this.prog[r.uid] ||= { v: 0, i: 0 }).why = why; }
  make(b, r, j, P, k) {
    if (this.room(b) <= 0) { this.tell(r, 'The storage is full.'); b.full = true; return false; } const M = j.makes; for (let q = 0; q < M.length; q++) { const [id, n] = M[P.i++ % M.length], cost = NEED[id]; if (cost) { let ok = true; for (const c in cost) if ((b.stock[c] || 0) < cost[c]) ok = false; if (!ok) continue; for (const c in cost) this.take(b, c, cost[c]); } const m = Math.max(1, Math.round(n * (k === 3 ? 1.25 : 1))); this.put(b, id, m); delete P.why; this.grown(b, r, k); this.g.bus.emit('job', { uid: r.uid, job: r.job, made: id, n: m, base: b.id }); this.pop(b, r, id, m); return true; }
    const id = M[0][0]; this.tell(r, `Nothing to work with. Put ${this.B.itemName(Object.keys(NEED[id] || { wood: 1 })[0])} into the storage.`); return false;
  }
  put(b, id, n) { b.stock[id] = (b.stock[id] || 0) + n; if (this.news) this.news[id] = (this.news[id] || 0) + n; } take(b, id, n) { b.stock[id] -= n; if (b.stock[id] <= 0) delete b.stock[id]; }
  pop(b, r, id, n) { const c = this.R.standins?.get?.(r.uid); if (!c?.pos || this.news || c.pos.distanceTo(this.g.player.pos) > 26) return; const w = { x: c.pos.x, y: c.pos.y + (c.height || 1.6) + .3, z: c.pos.z }; this.g.fx?.simple?.('gather', w, { n: 6 }); this.g.audio?.play?.('item', { pos: c.pos, gain: .4 }); c.play?.('happy'); void id; void n; }
  /** Takes the simplest food from the storage. With an empty storage it goes hungry, works slower, and that is all. */
  eat(b, r) { const d = this.g.data.byId?.[r.id]?.food; let id = b.stock[d] > 0 ? d : null, low = 1e9; if (!id) for (const k in b.stock) if (this.B.edible(k)) { const f = this.g.data.items?.[k]?.food || 20; if (f < low) { low = f; id = k; } } if (!id) { b.hungry = true; return false; } this.take(b, id, 1); b.hungry = false; const f = this.g.data.items?.[id]?.food || 25; r.hunger = clamp(r.hunger - f * (id === d ? 1.5 : 1) - 12, 0, 100); if (id === d) r.bond = clamp((r.bond || 0) + 1, 0, 100); return true; }
  up(r, h) { const c = this.R.standins?.get?.(r.uid), u = c?.mind?.up; return Number.isFinite(u) ? u > .4 : h > 6 && h < 21.5; }

  // ---------- every frame
  update(dt) {
    if (!this.B.bases.length) return; for (const b of this.B.bases) { if (b.recrew > 0 && (b.recrew -= dt) <= 0) this.home.again(b); if (b.loading) { b.loading = false; this.back(b); } } if ((this.t -= dt) > 0) return; this.t = .5; const now = this.B.hours(), h = this.last === null ? 0 : clamp(now - this.last, 0, 30); this.last = now;
    for (const b of this.B.bases) { b.full = false; if (h > 0) this.hours(b, h); this.tick(b, now); }
  }
  /** What they do in front of your eyes. */
  tick(b, now) {
    const P = this.g.player.pos, d = Math.hypot(b.x - P.x, b.z - P.z) - b.stats.radius, L = this.of(b.id), W = this.g.creatures, hour = this.g.world.hour ?? 12; b.who ||= []; b.who.length = 0; const near = d < 95; if (near) for (const r of L) { const c = this.R.standins?.get?.(r.uid); if (!c || c.gone || c.alive === false) continue; b.solid.friends.add(c.pos); b.who.push(c.pos); if (!r.job || !W?.workAt || c.working || c.hold) continue; let w = this.run.get(r.uid); if (!w) this.run.set(r.uid, w = { wait: 0, n: Math.floor(Math.random() * 9) }); if (w.wait > this.g.time || W.raids?.size || (!NIGHT.has(r.job) && !this.up(r, hour))) continue;
      const S = b.stats.stations.get(r.job); if (!S?.length) continue; let s = S[w.n++ % S.length]; for (let i = 0; i < S.length && this.taken(s, r.uid); i++) s = S[w.n++ % S.length]; w.at = s; w.wait = this.g.time + 999; const q = b.world(s), sec = 14 + Math.random() * 16; b.solid.friends.add(c.pos); W.workAt(c, { job: r.job, pos: { x: q.x, y: q.y, z: q.z }, yaw: q.yaw, near: .5, seconds: sec, start: () => this.show(b, s, r, true) })?.then?.((ok) => { w.at = null; w.wait = this.g.time + (ok ? 6 + Math.random() * 16 : 10); this.show(b, s, r, false); }); }
    const c = this.R?.companion; if (c?.pos && near) { b.solid.friends.add(c.pos); b.who.push(c.pos); } if (near && d < 3 && !this.B.active) this.greet(b, now);
  }
  taken(s, uid) { for (const [k, w] of this.run) if (k !== uid && w.at === s) return true; return false; }
  show(b, s, r, on) { if (r.job === 'power' && b.view) b.view.spin = on ? 2.4 : 1; if (r.job === 'water' && on) this.B.use.wet(b, s); }
  bodies(b) { return b.who || (b.who = []); }
  /** Coming home: one friendly line about what is ready, never more than one an hour. */
  greet(b, now) { if (now - (b.told ?? -99) < 5) return; const N = b.away; b.told = now; if (N) { b.away = null; const L = Object.entries(N).sort((p, q) => q[1] - p[1]).slice(0, 4).map(([k, n]) => `${n} ${this.B.itemName(k)}`); if (L.length) { this.g.ui?.toast?.(`While you were away: ${L.join(', ')}`, { icon: 'pack', kind: 'good' }); return; } } if (b.full) this.g.ui?.toast?.('The storage is full. Empty it, or build a bigger one.', { icon: 'pack' }); else if (b.hungry && this.of(b.id).length) this.g.ui?.toast?.('There is nothing to eat in the storage for your creatures', { icon: 'food' }); }
  /** The game was closed: twelve game hours for one real hour, at most two and a half days. */
  back(b) { const h = clamp((this.B.away || 0) / 300, 0, 60); if (h < .5) return; this.news = {}; for (let i = 0; i < h; i += 2) this.hours(b, Math.min(2, h - i), true); if (Object.keys(this.news).length) b.away = this.news; this.news = null; }
  save() { return { prog: this.prog, nests: this.home.save() }; }
  load(s) { this.prog = s.prog || {}; this.home.load(s.nests); }
}
