// The bag as survival sees it: the story's bag when there is one, a small own one until then. Also eating, and how well each dish was cooked.
const LUCK = ['A little burnt', 'Good', 'Very good', 'Perfect'];
export class Bag {
  constructor(S) { this.S = S; this.g = S.g; this.own = {}; this.fine = {}; } // fine[dish] = [quality, quality, ...] best last
  init() { // everything edible becomes known to the whole game; words already written by the story writer stay
    const I = (this.g.data.items ||= {}), F = this.S.data, put = (id, d, kind) => { const o = I[id]; I[id] = { ...d, ...o, kind: o?.kind || d.kind || kind, is: d.is || o?.is, look: d.look, loved: d.loved || [], food: d.food ?? o?.food, heal: d.heal ?? o?.heal ?? 0, taste: d.taste || o?.taste, price: o?.price ?? d.price ?? 2 }; };
    for (const [id, d] of Object.entries(F.goods)) put(id, d, 'food'); for (const [id, d] of Object.entries(F.dishes)) if (id !== 'none') put(id, { ...d, cooked: true }, 'food'); for (const [id, d] of Object.entries(F.fish)) { const m = (d.cm[0] + d.cm[1]) / 2; put(id, { ...d, raw: true, food: Math.round(6 + Math.min(14, m / 8)), price: Math.round((3 + m / 9) * d.rare) }, 'fish'); } for (const [id, d] of Object.entries(F.giants)) { const b = F.fish[d.of]; put(id, { ...d, raw: true, is: b.is, taste: b.taste, look: b.look, loved: b.loved, food: 30, price: 120 }, 'fish'); }
  }
  get real() { const b = this.g.story?.bag; return b && b !== this && typeof b.give === 'function' && typeof b.take === 'function' ? b : null; }
  id(i) { return this.S.data.alias?.[i] && !this.g.data.items[i] ? this.S.data.alias[i] : i; }
  item(id) { id = this.id(id); return this.g.data.items[id] || this.S.data.goods[id] || this.shard(id) || (this.g.data.items[id] = { name: String(id).replace(/_/g, ' ').replace(/^./, (c) => c.toUpperCase()), kind: 'thing', look: ['sack', '#c9b48a', '#8a6a44'], price: 1, text: '' }); }
  /** The class materials for trinkets and tempering (data/trinkets.json), until somebody adds them to the items. */
  shard(id) { const m = this.g.data.trinkets?.materials?.[id]; if (!m) return null; const L = m.look || [], SH = { glass: 'crystal', stone: 'rock', wood: 'log', ore: 'rock', metal: 'crystal' }; return (this.g.data.items[id] = { ...m, look: [SH[L[0]] || L[0] || 'crystal', L[1], L[2]] }); }
  name(id) { return this.item(id).name; }
  count(id) { id = this.id(id); const b = this.real, v = b ? b.count?.(id) : this.own[id]; return typeof v === 'object' ? v?.n || 0 : v || 0; }
  give(id, n = 1, o = {}) { id = this.id(id); if (n <= 0) return 0; this.item(id); const b = this.real; if (b && o.quiet && this.g.story.touch && b === this.g.story.bag) { b[id] = (b[id] || 0) + n; this.g.bus.emit('item', { id, n, quiet: true }); this.g.story.touch(); } else if (b) b.give(id, n, o); else { this.own[id] = (this.own[id] || 0) + n; this.g.bus.emit('item', { id, n, quiet: o.quiet }); } return n; }
  take(id, n = 1) { id = this.id(id); if (this.count(id) < n) return false; const b = this.real; if (b) return b.take(id, n) !== false; if ((this.own[id] -= n) <= 0) delete this.own[id]; return true; }
  get items() { const b = this.real; if (!b) return this.own; const m = b.items || b.things || b.all || b.list || b; const v = typeof m === 'function' ? m.call(b) : m; // the story's bag is a plain {id: number}
    if (v instanceof Map) return Object.fromEntries(v); if (Array.isArray(v)) return Object.fromEntries(v.map((q) => [q.id, q.n ?? q.count ?? 1])); return v || {}; }
  /** All ids in the bag that pass a test, as [id, count]. */
  all(f) { const out = [], I = this.items; for (const id in I) { const n = this.count(id); if (n > 0 && (!f || f(this.item(id), id))) out.push([id, n]); } return out; }
  fits(q, id) { const it = this.item(id); return this.S.data.groups[q] ? !!it.is?.includes(q) : q === id; }
  /** The best thing in the bag for a line of a recipe. */
  forNeed(q, used = {}) { return this.all((it, id) => this.fits(q, id) && this.count(id) - (used[id] || 0) > 0).map(([id]) => id).sort((a, b) => (this.item(a).price || 0) - (this.item(b).price || 0))[0] || null; }

  // ---------- eating
  eatable(it) { return !!it && it.human !== false && it.food > 0 && (it.kind === 'food' || it.kind === 'fish' || it.kind === 'meal' || it.kind === 'drink'); }
  /** Plasters, oils and tonics from items.json. */
  heal(id, it) { const g = this.g, p = g.player, r = g.rings?.owned?.find?.((q) => q.uid === g.rings.equipped?.[g.rings.active]), a = it.hp && p.hp < p.maxHp - 1, b = it.energy && (p.energy ?? 100) < (p.maxEnergy || 100) - 1, c = it.ringHp && r && r.hp < 0.98; if (!a && !b && !c) return false; if (!this.take(id, 1)) return false; if (it.hp) { if (g.combat?.heal && g.combat.tick) g.combat.heal(p, it.hp); else p.hp = Math.min(p.maxHp, p.hp + it.hp); } if (it.energy) p.energy = Math.min(p.maxEnergy || 100, (p.energy ?? 0) + it.energy); if (c) { r.hp = Math.min(1, r.hp + it.ringHp); const body = g.rings.bodyOf?.(r); if (body?.maxHp) body.hp = Math.max(body.hp, body.maxHp * r.hp); } g.audio?.play?.('heal', { pos: p.pos }); g.bus.emit('eat', { id, quality: 1, heal: true }); return true; }
  eat(id) {
    const S = this.S, g = this.g, it = this.item(id), p = g.player, N = S.needs; id = this.id(id); if (this.count(id) < 1) return false; if (it.kind === 'heal') return this.heal(id, it); if (!this.eatable(it)) { S.say(it.human === false ? 'That is for creatures. You are not that hungry.' : 'You cannot eat that. You have thought about it, and no.'); return false; } if (N.food > 97 && !it.buff && p.hp >= p.maxHp) { S.say('You are full. Keep it for later.'); return false; }
    const q = this.best(id, true), big = [0.85, 1, 1.12, 1.25][q], raw = it.raw && !it.is?.includes('fruit'); this.take(id, 1); N.feed(it.food * big * (raw ? 0.6 : 1)); if (it.heal && p.alive !== false) p.hp = Math.min(p.maxHp, p.hp + p.maxHp * it.heal * big);
    const b = it.buff && it.buff.id ? it.buff : null; if (b) { const k = [0.6, 1, 1.25, 1.6][q]; N.buff(b.id, b.mins * k * (S.perks?.meal || 1), b.power * [0.7, 1, 1.12, 1.3][q], { slot: it.drink ? 'drink' : 'dish', from: id }); } if (it.taste?.length && it.cooked && q >= 2) N.buff('taste_' + it.taste[0], 4 + q * 2, 1, { slot: 'taste', from: id });
    if (S.canAct && !g.ui?.current) S.hands.consume(id, it); else g.audio?.play?.(it.drink ? 'drink' : 'eat', { pos: p.pos }); g.bus.emit('eat', { id, quality: q }); if (raw && !S.told.raw) { S.told.raw = true; S.say('It would like to be cooked. So would your stomach.'); } return true;
  }
  /** Quality 0..3 of the best portion; use = take that portion out. */
  best(id, use) { const f = this.fine[id]; if (!f?.length) return 1; while (f.length > this.count(id)) f.shift(); if (!f.length) return 1; const q = f[f.length - 1]; if (use) f.pop(); return q; }
  cooked(id, q, n = 1) { const f = (this.fine[id] ||= []); for (let i = 0; i < n; i++) f.push(q); f.sort(); this.give(id, n, { quiet: true, quality: q }); }
  word(q) { return LUCK[q]; }
  save() { const s = { fine: Object.fromEntries(Object.entries(this.fine).filter(([, v]) => v.length)) }; if (!this.real) s.own = this.own; return s; }
  load(s) { if (!s) return; this.fine = s.fine || {}; if (s.own) this.own = { ...s.own }; }
}
