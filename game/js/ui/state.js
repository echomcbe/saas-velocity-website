// Reads the game for the interface. Every other system may be missing, half built or a stand-in: nothing here may throw.
import { clamp, num, share, cap } from './dom.js';

const EMPTY = [], NONE = {};
/** What an attack does, in two or three words. */
export const KIND = { bite: 'close bite', slash: 'close slash', slam: 'ground slam', charge: 'charge', bolt: 'single shot', volley: 'many shots', beam: 'beam', wave: 'wave', rain: 'rain from above', burst: 'burst all round', trap: 'trap', pool: 'pool on the ground', shield: 'shield', heal: 'healing', buff: 'strength', dash: 'dash', grab: 'grab', summon: 'helpers' };
export class State {
  constructor(g) { this.g = g; }
  cls(id) { return this.g.data.byId?.[id]?.cls || 'none'; }
  classOf(c) { return this.g.data.classes?.[c] || { name: cap(c), color: '#c8a060', color2: '#fff2d0', strong: EMPTY, weak: EMPTY }; }
  creature(id) { return this.g.data.byId?.[id] || null; }
  // Stages. Inside the game a legendary keeps stage 3 and gets `risen`; on the screen it has a stage 1 and a stage 2. A "look" says which body is meant: 1, 2, 3, or 'r' for a legendary that has risen.
  two(d) { return !!(d?.legendary && d.risen); }
  look(r, d = r?.data || this.creature(r?.id)) { return this.two(d) ? (r?.risen ? 'r' : 3) : clamp(Math.round(num(r?.stage, 1)), 1, 3); }
  /** The stage of a ring or a creature the way people say it. */
  stageOf(r) { const d = r?.data || this.creature(r?.id); return this.two(d) ? (r?.risen ? 2 : 1) : clamp(Math.round(num(r?.stage, 1)), 1, 3); }
  /** All stages of a creature: {n: number to read, look, name, text}. */
  stagesOf(d) { const L = d?.stages || EMPTY, one = (q, i, look) => ({ n: i + 1, look, name: this.stageName(d, look), text: (typeof q === 'object' && (q?.look || q?.text)) || '' }); return this.two(d) ? [one(L[0], 0, 3), one(L[1] || d.risen, 1, 'r')] : [0, 1, 2].map((i) => one(L[i], i, i + 1)); }
  /** The look as options for models, icons and spawning. */
  opt(look) { return look === 'r' ? { stage: 3, risen: true } : { stage: clamp(num(look, 3), 1, 3), risen: false }; }
  /** What stands on an attack or a slot that is still closed. */
  opens(m, d) { return m?.risen ? 'Opens when it has risen' : `Opens at stage ${num(m?.stage, 1)}`; }
  shut(m, r, d = this.creature(r?.id)) { return m?.risen ? !r?.risen : !this.two(d) && num(m?.stage, 1) > num(r?.stage, 1); }
  /** Every attack of a creature; the seventh belongs to risen legendaries. */
  allMoves(d) { const L = d?.moves || EMPTY, x = this.two(d) ? d.risen.move : null; if (!x || L.includes(x)) return L; const M = (this.sm ||= new Map()); let l = M.get(d.id); if (!l) M.set(d.id, (l = [...L, x])); return l; }
  ringName(r) { const d = this.creature(r?.id); return d ? this.stageName(d, this.look(r, d)) : 'Ring'; }
  stageName(d, s) { return cap((this.two(d) ? (s === 'r' ? d.risen.name || d.stages?.[1]?.name : d.stages?.[0]?.name) : d?.stages?.[clamp(num(s, 3), 1, 3) - 1]?.name) || d?.name || ''); }
  bodyName(c) { return (c?.name && c.name !== c.data?.name ? c.name : c?.data && this.stageName(c.data, this.look(c, c.data))) || c?.name || 'Creature'; }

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
  stats(d, level, stage) { const s = d?.stats || { hp: 100, atk: 25, def: 14, spd: 7 }, k = 1.035 ** ((level || 1) - 1), q = stage === 'r' ? 1.25 : [0.7, 0.74, 0.87, 1][clamp(stage || 3, 1, 3)]; return { hp: Math.round(s.hp * k * q), atk: Math.round(s.atk * k * q), def: Math.round(s.def * k * q), spd: Math.round(s.spd * 10) / 10 }; }
  effect(a, b) { const v = this.g.combat?.effect?.(a, b); if (typeof v === 'number') return v; const c = this.classOf(a); return c.strong?.includes(b) ? 1.6 : c.weak?.includes(b) ? 0.6 : 1; }

  // ---------- the bag of things ----------
  get items() {
    const g = this.g; let b = g.story?.bag || g.story?.items || g.people?.bag || g.rings?.items; if (!b) return NONE; b = b.items || b.things || b.all || b; if (typeof b === 'function') b = b.call(g.story.bag); if (b instanceof Map) return Object.fromEntries(b); if (Array.isArray(b)) return Object.fromEntries(b.map((i) => [i.id, i.n ?? i.count ?? 1])); return b;
  }
  count(id) { const B = this.g.story?.bag; const v = B?.count?.(id) ?? this.items[id]; return num(typeof v === 'object' ? v?.n : v); }
  /** Everything in the bag as a list, without money. */
  carried() { const out = []; for (const id of Object.keys(this.items)) { const n = this.count(id); if (n > 0) { const it = this.item(id); if (it && it.kind !== 'money') out.push({ id, n, it }); } } return out; }
  item(id) {
    const M = (this.im ||= new Map()); let it = M.get(id); if (it) return it; const D = this.g.data, F = D.food || EMPTY, B = D.buildparts || EMPTY, W = D.wildlife || EMPTY, a = D.items?.[id], dish = F.dishes?.[id], fish = F.fish?.[id] || F.giants?.[id], b = F.goods?.[id] || F.items?.[id] || dish || fish || B.materials?.[id] || W.items?.[id] || W.loot?.[id]; if (!a && !(b?.name)) return this.g.survival?.item?.(id) || null;
    it = { ...a, ...b }; if (!it.kind || dish || fish) it.kind = dish ? 'meal' : fish ? 'fish' : it.kind || 'thing'; M.set(id, it); return it;
  }
  itemName(id) { return this.item(id)?.name || cap(String(id).replace(/_/g, ' ')); }
  eatable(it) { return !!it && (it.kind === 'food' || it.kind === 'meal' || it.kind === 'drink' || num(it.food) > 0); }
  /** Words for how something tastes. */
  tastes(it) { const T = this.g.data.food?.tastes || EMPTY; return [].concat(it?.taste || []).map((c) => ({ cls: c, word: Array.isArray(T[c]) ? T[c][0] : T[c]?.name || '' })).filter((q) => q.word); }
  buff(b) { if (!b) return null; const id = typeof b === 'string' ? b : b.id, d = this.g.data.food?.buffs?.[id]; return d ? { id, name: d.name, text: d.text, mins: num(b.mins), power: num(b.power, 1) } : null; }
  /** What the bag has for one line of a recipe: an item, or anything that belongs to a group such as fish. */
  forNeed(q) { const it = this.item(q); if (it && !this.g.data.food?.groups?.[q]) return this.count(q) > 0 ? [q] : []; const out = []; for (const id of Object.keys(this.items)) if (this.count(id) > 0) { const k = this.item(id), is = k?.is || (k?.kind === 'fish' ? ['fish'] : []); if (is.includes(q)) out.push(id); } return out.sort((a, b) => num(this.item(a).price) - num(this.item(b).price)); }
  needName(q) { return this.g.data.food?.groups?.[q] || this.itemName(q); }
  pairs(o) { return Array.isArray(o) ? o.map((q) => (typeof q === 'string' ? [q, 1] : Array.isArray(q) ? q : [q.id || q.item, num(q.n ?? q.count, 1)])) : Object.entries(o || {}).map(([k, v]) => [k, num(typeof v === 'object' ? v?.n : v, 1)]); }

  // ---------- cooking, wildlife, building ----------
  recipes() {
    const F = this.g.data.food || EMPTY, V = this.g.survival || EMPTY, src = V.dishes || F.dishes || V.recipes || F.recipes || EMPTY, L = Array.isArray(src) ? src : Object.entries(src).map(([id, r]) => ({ id, ...r })), K = V.known || V.knows || V.book || null, count = {};
    return L.filter((r) => r && (r.name || r.makes)).map((r) => { const kn = typeof K === 'function' ? K.call(V, r.id) : K instanceof Set || K instanceof Map ? K.has(r.id) : Array.isArray(K) ? K.includes(r.id) : K ? K[r.id] : r.known ?? !!this.ui?.cooked?.[r.id], needs = {}; for (const q of [].concat(r.need || r.needs || r.ingredients || [])) if (typeof q === 'string') needs[q] = (needs[q] || 0) + 1; const list = Object.keys(needs).length ? Object.entries(needs) : this.pairs(r.needs || r.ingredients), W = F.ways?.[r.way] || EMPTY; void count;
      return { id: r.id, name: r.name, made: r.makes || r.id, it: { ...(this.item(r.makes || r.id) || r) }, needs: list, text: r.text || '', region: r.region || '', known: !!kn, food: num(r.food), rest: num(r.rest), heal: num(r.heal), buff: this.buff(r.buff), way: r.way || 'pot', verb: W.verb || 'Stir', beats: num(W.beats, 3), at: W.name || '', wants: W.needs || '', drink: !!r.drink, raw: r }; });
  }
  /** Which of these can be made with what is in the bag, and with what: null or a list of item ids. */
  canCook(r) { const used = {}, out = []; for (const [q, n] of r.needs) for (let i = 0; i < n; i++) { const id = this.forNeed(q).find((k) => this.count(k) - (used[k] || 0) > 0); if (!id) return null; used[id] = (used[id] || 0) + 1; out.push(id); } return out; }
  wild() {
    if (this.wl && this.wg === this.g.data.wildlife) return this.wl; const F = this.g.data.food || EMPTY, W = (this.wg = this.g.data.wildlife) || {}, L = (this.wl = []); for (const [id, k] of Object.entries(F.fish || EMPTY)) L.push({ id, name: k.name, fish: true, text: k.text, where: k.regions, waters: k.swims, hours: k.hours, weather: k.weather, size: k.cm, unit: 'cm', bait: k.bait, look: k.look, rare: num(k.rare, 1), raw: k });
    for (const [id, k] of Object.entries(F.giants || EMPTY)) L.push({ id, name: k.name, fish: true, giant: true, text: k.text, hint: k.hint, where: [].concat(k.region || []), hours: k.hours, size: k.cm, unit: 'cm', bait: [].concat(k.bait || []), look: F.fish?.[k.of]?.look, raw: k });
    const src = W.kinds || W.animals || W.game || W, list = Array.isArray(src) ? src : Object.entries(src).map(([id, k]) => (k && typeof k === 'object' ? { id, ...k } : null)); for (const k of list) if (k?.name && k.id) L.push({ id: k.id, name: k.name, fish: false, text: k.text || k.story || k.about || '', where: Array.isArray(k.regions || k.where) ? k.regions || k.where : Object.keys(k.regions || k.where || {}), hours: k.hours, size: k.kg || k.size || k.weight, unit: k.kg || k.weight ? 'kg' : 'cm', tint: k.color || k.colors?.[0] || k.tint, loot: k.loot, tip: k.hint || k.tip || k.how || '', hint: '', raw: k }); return L;
  }
  caught(id) { const V = this.g.survival || {}, R = V.records?.[id] || this.g.wildlife?.records?.[id] || this.ui?.caught?.[id]; return R ? { n: num(R.n ?? R.count, 1), best: num(R.best ?? R.size ?? R.max) } : null; }
  parts() {
    const B = this.g.data.buildparts || {}, src = B.parts || this.g.building?.parts || B, L = Array.isArray(src) ? src : Object.entries(src).map(([id, p]) => ({ id, ...p })); return L.filter((p) => p && p.name && (p.cost || p.needs || p.cat || p.group)).map((p) => ({ id: p.id, name: p.name, cat: p.cat || p.category || p.group || p.kind || 'other', cost: this.pairs(p.cost || p.needs), text: p.text || '', icon: p.icon, locked: p.locked || (this.g.building?.canUse ? !this.g.building.canUse(p.id) : false), raw: p }));
  }

  // ---------- quests ----------
  quests() {
    const Q = this.g.data.quests || {}, st = this.g.story?.quests || {}, list = Array.isArray(Q) ? Q : Array.isArray(Q.quests) ? Q.quests : Object.entries(Q).filter(([, q]) => q && typeof q === 'object' && (q.name || q.title)).map(([id, q]) => ({ id, ...q }));
    return list.map((q) => { const s = st[q.id], done = this.g.story?.done?.(q.id) === true || s === 'done' || s?.done || s?.state === 'done' || false, step = num(typeof s === 'number' ? s : s?.step, 0); return { id: q.id, name: q.name || q.title, text: q.text || q.intro || q.summary || '', from: q.giver || q.from || '', kind: q.kind || q.type || (q.main ? 'main' : 'side'), steps: (q.steps || []).map((p) => (typeof p === 'string' ? { text: p } : p)), step, open: !!s || done, done, reward: q.reward || q.rewards || null, raw: q, state: s }; });
  }
  tracked() { const s = this.g.story; return s?.tracked?.id || s?.tracked || s?.tracking || s?.trackedId || null; }
}
