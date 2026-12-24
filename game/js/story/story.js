// The story: quests, people, places, the bag of things, and what has happened so far.
//
// For other systems (game.story):
//   flags{}            what happened: 'gate:<class>' lit · 'legend:<id>' that hidden legendary may appear · 'beaten:<id>' legendary won · act 1..4 · ending come|stay|ask · slept, slept_out …
//   bag                {itemId: number} with bag.give(id,n), bag.take(id,n), bag.count(id).  The same functions exist on story:  give, take, count.   'washer' is the money.
//   quests[id]         {state:'on'|'done', step, p:[counts]}      done(id) -> true|false      start(id)      track(id)      tracked      is('gate:fire time:night') asks anything (see when.js)
//   objective          {id, name, text, hint, pos} of the quest you follow      objectives()  the same for every running quest      offers()  people who have a request [{id, npc, name, pos}]
//   placeOf(npcId)     where a person is now      focus  the person or thing the interact key belongs to right now, or null      busy  true while a scene plays
//   boss(creature, place)  asked by creatures before a guardian fight starts; true = the story does it      tier(cls)  difficulty row 1..12 for the next guardian
//   unrest  0..1 how cross the wild ones are in the whole world (0 after the ending), unrestAt(regionId or position) the same for one place: lower round a village whose gate is lit      calmed  true after the ending
//   pages  the torn pages of the masters' book (see pages.js), for the creature book      cine.play('prologue'|'finale')  shows the opening or the ending (used if game.cinema is missing)
//   nights.count(regionId)  nights in a row slept in that village
//   name  what is written on your label (also game.player.name)      rename(name)  changes it, for the menu; sends name {name, was}
//   Events sent: page {id,n,of,cls,creatures} · cine:start|end {id} · quest:start|step|progress|done {id} · gate:lit {cls,n} · act {n} · ending {id} · story:flag {id,value} · item {id,n} · item:use {id}
// Address options: ?story=1 plays the opening even with ?skip=1 · ?quest=m05 jumps there (tests)
import * as stubs from '../core/stubs.js';
import { check, fill } from './when.js';
import { Places } from './places.js';
import { Scenes } from './scene.js';
import { Cast } from './cast.js';
import { Things } from './things.js';
import { Nights, HOME } from './nights.js';
import { Goals, need, goalsOf } from './goals.js';
import { Pages } from './pages.js';
import { Cine } from './cine.js';
import { Bloom } from './bloom.js';
import { cleanName } from './name.js';

const RANK = { main: 0, gate: 1, legend: 2, life: 3, match: 4, forge: 5, side: 6, care: 7 };
export class Story {
  constructor(g) {
    this.g = g; this.flags = {}; this.quests = {}; this.running = new Set(); this.byId = {}; this.list = []; this.tracked = null; this.objective = null; this.focus = null; this.talks = {}; this.timers = []; this.calm = 0; this.began = false; this.version = 0;
    this.bag = {}; const hide = (n, f) => Object.defineProperty(this.bag, n, { value: f, enumerable: false }); hide('give', (id, n) => this.give(id, n)); hide('take', (id, n) => this.take(id, n)); hide('count', (id) => this.count(id));
  }
  get items() { return this.bag; }
  async init() {
    const g = this.g, Q = g.data.quests || {}; this.list = Array.isArray(Q) ? Q : Q.quests || []; for (const q of this.list) this.byId[q.id] = q; this.gives = {}; for (const q of this.list) if (q.giver && !q.auto) (this.gives[q.giver] ||= []).push(q);
    this.places = new Places(g, Q.anchors); this.scenes = new Scenes(this); this.cast = new Cast(this); this.goals = new Goals(this); this.things = new Things(this); this.nights = new Nights(this); this.pages = new Pages(this); this.pages.init(Q.pages); this.cine = new Cine(this); this.bloom = new Bloom(this); this.things.init(); await this.cast.init();
    this.strict = !!g.query?.get('strict'); g.save.slice('story', () => (this.scenes.busy && this.snap ? this.snap : this.pack()), (s) => this.unpack(s));
    g.bus.on('game:start', () => { this.canBegin = true; }); g.bus.on('region', (e) => { this.regionId = e?.region?.id || this.regionId; }); g.bus.on('win', (e) => { if (e?.creature && g.data.byId[e.creature.id]?.legendary) this.won(e.creature); }); g.bus.on('ring:add', () => this.touch());
    this.free0 = g.query?.get('skip') && !g.query.get('story') && !(g.query.get('only') || '').includes('story'); const j = g.query?.get('quest'); if (j) this.jump(j);
  }

  // ---------- saving ----------
  pack() { const quests = {}; for (const [id, q] of Object.entries(this.quests)) quests[id] = q.state === 'done' ? { state: 'done' } : { state: 'on', step: q.step, p: q.p, f: q.f, open: q.open && !q.closing }; return { v: 1, flags: { ...this.flags }, quests, bag: { ...this.bag }, tracked: this.tracked, talks: { ...this.talks }, heard: JSON.parse(JSON.stringify(this.heard || {})), nights: this.nights.pack() }; }
  unpack(s) { Object.assign(this.flags, s.flags); for (const [k, n] of Object.entries(s.bag || {})) if (n > 0) this.bag[k] = n; for (const [id, q] of Object.entries(s.quests || {})) if (this.byId[id]) { this.quests[id] = { p: [], step: 0, ...q }; if (q.state === 'on') { if (this.quests[id].step >= this.byId[id].steps.length) this.quests[id].state = 'done'; else this.running.add(id); } } this.tracked = s.tracked || null; this.talks = s.talks || {}; this.heard = s.heard || {}; this.nights.unpack(s.nights || {}); this.began = !!this.quests.m01; if (this.flags.name) this.g.player.name = this.flags.name; }
  touch() { this.version++; this.dirty = true; }
  get name() { return this.flags.name || 'Ringbearer'; }
  rename(n) { n = cleanName(n); if (!n) return false; const was = this.flags.name || null; this.g.player.name = n; if (was !== n) { this.set('name=' + n); this.g.bus.emit('name', { name: n, was }); } return true; }

  // ---------- small questions ----------
  get gates() { let n = 0; for (const k in this.g.data.classes) if (this.flags['gate:' + k]) n++; return n; }
  get champions() { let n = 0; for (const id in this.quests) if (this.quests[id].state === 'done' && this.byId[id]?.kind === 'match') n++; return n; }
  get day() { return this.nights.day; }
  nightsHere() { const v = this.nights.village(); return v ? this.nights.count(v.id) : 0; }
  get level() { return this.fairLevel(0); }
  /** Middle level of your best three rings, plus d. */
  fairLevel(d = 0) { const L = (this.g.rings?.owned || []).map((r) => r.level || 1).sort((a, b) => b - a).slice(0, 3); return Math.max(2, Math.round((L.length ? L.reduce((a, b) => a + b, 0) / L.length : 3) + d)); }
  /** True once the story is over: nobody has to be afraid of the wild ones any more. */
  get calmed() { return +this.flags.act >= 4 || !!this.flags.ending; }
  /** How cross the wild ones are, 0..1. It rises slowly from act to act and with the days, and it is gone after the ending. */
  get unrest() { if (this.calmed) return 0; const a = +this.flags.act || 1, d = Math.min(0.05, (this.day - 1) * 0.004), n = this.gates; if (a <= 1) { let k = 0; for (const id of ['m02', 'm03', 'm04', 'm05', 'm06']) if (this.done(id)) k++; return 0.12 + k * 0.03 + d; } if (a === 2) return 0.3 + Math.min(11, n) * 0.04 + d; return Math.min(1, 0.85 + (this.done('m22') ? 0.07 : 0) + (this.done('m23') ? 0.08 : 0)); }
  /** The same for one place. Round the village of a lit gate it is a good deal quieter. */
  unrestAt(at) { const u = this.unrest; if (!u) return 0; let k = 0; for (const c in this.g.data.villages || {}) { if (!this.flags['gate:' + c]) continue; const v = this.g.data.villages[c]; if (typeof at === 'string') { if (v.id === at || v.region === at) k = 1; continue; } if (!at) continue; const p = this.places.at(HOME[v.id]); if (p) k = Math.max(k, Math.min(1, Math.max(0, 1.2 - Math.hypot(p.x - at.x, p.z - at.z) / 900))); } return Math.max(0, u - 0.3 * k); }
  tier() { return Math.min(12, this.gates + 1); }
  has(id) { return !!(this.g.rings?.has?.(id) || this.g.rings?.owned?.some?.((r) => r.id === id)); }
  done(id) { return this.quests[id]?.state === 'done'; }
  is(cond) { return check(this, cond); }
  get busy() { return this.scenes.busy; }
  /** True when a scene may start: no fight, no menu, no change of shape. */
  get free() { const g = this.g; return !this.scenes.busy && !g.combat?.boss && !g.combat?.inFight && !g.rings?.busy && g.player.alive !== false && !(g.ui.current && g.ui.current !== 'hud') && !g.arena?.match && !this.goals.fight && !this.goals.raid; }

  // ---------- the bag ----------
  count(id) { return this.bag[id] || 0; }
  give(id, n = 1) { if (!this.g.data.items?.[id]) console.warn('unknown item ' + id); this.bag[id] = (this.bag[id] || 0) + n; this.g.bus.emit('item', { id, n }); if (this.g.data.items?.[id]?.kind === 'trinket') { this.g.rings?.addTrinket?.(id, n); this.g.bus.emit('trinket:get', { id, n }); } this.touch(); return this.bag[id]; }
  take(id, n = 1) { const h = this.bag[id] || 0; if (h < n) { if (h) delete this.bag[id]; return false; } if (h === n) delete this.bag[id]; else this.bag[id] = h - n; this.touch(); return true; }
  useItem(id, n = 1) { const ok = this.take(id, n); if (ok) this.g.bus.emit('item:use', { id, n }); return ok; }
  takeItem(id, n = 1) { return this.take(id, n); }
  /** How many legendary rings can take their fourth stage (all = count every legendary ring). The First Ring itself does not count. */
  /** Legendary rings that have risen to their second stage (js/rings/rise.js); all = every legendary you own. */
  awake(all) { const R = this.g.rings, D = this.g.data.byId; let n = 0; for (const r of R?.owned || []) if (D[r.id]?.legendary && !D[r.id].mythic && (all || r.risen || !R.canRise)) n++; return n; }
  /** Relics found so far; sets = legendaries of which you have all three. */
  relics(sets) { const R = this.g.rings?.relics, D = this.g.data.byId; if (!R?.of) return 0; let n = 0; for (const id in D) if (D[id].legendary && !D[id].mythic && D[id].risen) { const L = R.of(id), k = L.filter((q) => q.have).length; n += sets ? (L.length && k === L.length ? 1 : 0) : k; } return n; }
  /** A ring smith's anvil. The ring system or the menus show it; without them the hammer simply does its work on the ring in your hand. */
  smith(id, n) { const g = this.g, R = g.rings, cls = n.smith; g.bus.emit('smith', { npc: id, cls }); if (g.ui?.pages?.has?.('temper')) return g.ui.open('temper', { npc: id, cls }); const r = R?.current; if (r && R.temper) return R.temper(r.uid, { npc: id, cls }); g.ui?.toast?.('The anvil is still cold today.', { icon: 'info' }); }

  // ---------- what scenes may change ----------
  set(s) { const i = s.indexOf('='), k = i < 0 ? s : s.slice(0, i), v = i < 0 ? true : s.slice(i + 1); this.flags[k] = k !== 'name' && /^\d+$/.test(v) ? +v : v; this.touch(); this.g.bus.emit('story:flag', { id: k, value: this.flags[k] }); if (k === 'act') this.g.bus.emit('act', { n: this.flags.act }); if (k === 'ending') this.g.bus.emit('ending', { id: v }); }
  bump(k, n = 1) { this.flags[k] = (+this.flags[k] || 0) + n; this.touch(); }
  choose(c) { if (c.set) for (const s of [].concat(c.set)) this.set(s); for (const [k, n] of Object.entries(c.take || {})) this.take(k, n); for (const [k, n] of Object.entries(c.give || {})) this.give(k, n); if (c.ring) this.giveRing(c.ring.id, c.ring.level); if (c.track) this.track(c.track); }
  giveRing(id, level) { const R = this.g.rings; if (!this.g.data.byId[id] && id === 'aeonyx') this.goals.standIn(id); const lv = level || Math.max(5, this.level); if (R instanceof stubs.Rings) { R.owned.push({ uid: 'r' + (R.owned.length + 1), id, level: lv, stage: 1, copies: 1 }); const i = R.equipped.indexOf(null); if (i >= 0) R.equipped[i] = R.owned[R.owned.length - 1].uid; } else R.add?.(id, { level: lv, from: 'story' }); this.touch(); }
  won(c) { if (!this.flags['beaten:' + c.id]) { this.flags['beaten:' + c.id] = true; this.touch(); this.g.bus.emit('story:flag', { id: 'beaten:' + c.id, value: true }); } }
  light(cls) {
    if (this.flags['gate:' + cls]) return; this.flags['gate:' + cls] = true; const g = this.g, n = this.gates, v = g.data.villages?.[cls], p = this.places.at('gate_' + cls); if (v?.second) this.flags['legend:' + v.second] = true; this.touch(); g.bus.emit('gate:lit', { cls, n }); g.world.lightGate?.(cls); if (n > 1) g.bus.emit('halo:turn', { n });
    if (p) { g.fx?.burst?.(p, { cls, size: 4, power: 1.8 }); g.fx?.shockwave?.(p, { cls, radius: 9 }); } g.audio?.play?.('gate_open', { gain: 1 }); g.ui.toast?.(`The gate of ${cls} is lit. ${n} of 12`, { icon: 'crown', kind: 'great', cls });
  }

  // ---------- quests ----------
  start(id, o = {}) {
    const d = this.byId[id]; if (!d || this.quests[id]) return false; this.quests[id] = { state: 'on', step: 0, p: [], open: false }; this.running.add(id); for (const [k, n] of Object.entries(d.give || {})) this.give(k, n); if (!o.quiet) this.g.bus.emit('quest:start', { id }); if (d.quiet && !o.track) { this.touch(); return true; } const t = this.byId[this.tracked]; if (!this.tracked || !this.running.has(this.tracked) || d.kind === 'main' || o.track || (t && t.kind !== 'main' && RANK[d.kind] < RANK[t.kind] && d.kind !== 'gate')) if (!(o.quiet && this.running.has(this.tracked))) this.tracked = id; this.touch(); return true;
  }
  track(id) { if (id && !this.running.has(id)) { if (!this.byId[id] || this.quests[id]) return false; this.start(id); } this.tracked = id; this.dirty = true; this.g.bus.emit('quest:track', { id }); return true; }
  /** For tests and other systems: finishes the goals of the running step, or jumps to a step. */
  advance(id = this.tracked, step) { const q = this.quests[id]; if (!q || q.state === 'done') return false; if (step !== undefined) { q.step = step; q.p = []; q.open = false; } else { const G = goalsOf(this.byId[id].steps[q.step]); q.p = G.map(need); } this.touch(); return true; }
  /** Makes everything before a quest true (tests). */
  jump(id) { const want = [id], seen = new Set(); while (want.length) { const d = this.byId[want.pop()]; if (!d || seen.has(d.id)) continue; seen.add(d.id); for (const m of (d.when || '').matchAll(/(^|\s)done:(\w+)/g)) want.push(m[2]); const n = /gates>=(\d+)/.exec(d.when || ''); if (n) Object.keys(this.g.data.classes).slice(0, 12).filter((c) => c !== 'dark' || +n[1] > 11).slice(0, +n[1]).forEach((c) => { this.flags['gate:' + c] = true; const Q = this.list.find((q) => q.kind === 'gate' && q.cls === c); if (Q) seen.add(Q.id); }); } seen.delete(id); if (seen.has('m06')) this.give('ring_book', 1); for (const s of seen) { this.quests[s] = { state: 'done' }; for (const f of this.byId[s].set || []) this.set(f); } this.began = true; this.canBegin = true; this.free0 = false; if (!this.quests[id]) this.start(id); return [...seen]; }

  async openStep(id) {
    const q = this.quests[id], st = this.byId[id].steps[q.step]; this.snap = this.pack(); if (q.step === 0 && q.late) { q.late = false; this.tracked ||= id; } if (st.give && !q.gave) { q.gave = true; for (const [k, n] of Object.entries(st.give)) this.give(k, n); }
    this.castUp(id, st); if (st.open) await this.scenes.run(st.open, { who: this.whoNear(st.open) }); q.open = true; q.gave = false; this.snap = null; this.calm = 1; this.touch(); this.g.bus.emit('quest:step', { id, step: q.step }); if (st.hint && id === this.tracked) this.g.ui.toast?.(fill(this, st.hint), { icon: 'info', kind: 'lore' });
  }
  whoNear(l) { const s = l.find((x) => typeof x === 'string' && /^\w+:/.test(x)), w = s?.split(':')[0], n = w && this.cast.get(w); return n && n.pos.distanceTo(this.g.player.pos) < 7 ? w : null; }
  async closeStep(id) {
    const q = this.quests[id], d = this.byId[id], st = d.steps[q.step]; q.closing = true; this.snap = this.pack(); const G = goalsOf(st); if (st.say && !q.said) await this.scenes.run(st.say, { who: this.whoNear(st.say) }); q.said = false; void G; q.step++; q.p = []; q.f = undefined; q.open = false; this.castUp(id, null); if (q.step >= d.steps.length) await this.finish(id); q.closing = false; this.snap = null; this.calm = 1.2; this.touch();
  }
  async finish(id) {
    const d = this.byId[id], q = this.quests[id]; if (d.end?.length) await this.scenes.run(d.end, { who: this.whoNear(d.end) }); q.state = 'done'; this.running.delete(id); for (const f of d.set || []) this.set(f); const R = d.reward || {}, g = this.g; if (R.washer) this.give('washer', R.washer); for (const [k, n] of Object.entries(R.items || {})) this.give(k, n); if (R.ring) this.giveRing(R.ring.id || R.ring, R.ring.level); if (R.xp) { for (const u of g.rings?.equipped || []) if (u != null) g.rings.gainXp?.(u, R.xp); g.player.gainXp?.(R.xp); }
    g.bus.emit('quest:done', { id, reward: R }); if (this.tracked === id) this.tracked = null; this.touch(); this.pickNext();
  }
  pickNext() { if (this.tracked && this.running.has(this.tracked)) return; let b = null; const me = this.g.player.pos; for (const id of this.running) { const d = this.byId[id], p = this.posOf(id), s = (d.quiet ? 1e6 : 0) + (RANK[d.kind] ?? 9) * 4000 + (p ? Math.min(3900, p.distanceTo(me)) : 0); if (!b || s < b.s) b = { id, s }; } this.tracked = b?.id || null; }
  castUp(id, st) { this.casts ||= {}; if (st?.cast) this.casts[id] = st.cast; else delete this.casts[id]; const S = (this.cast.step = {}); for (const [q, c] of Object.entries(this.casts).sort(([a], [b]) => (a === this.tracked) - (b === this.tracked) || (RANK[this.byId[b]?.kind] ?? 9) - (RANK[this.byId[a]?.kind] ?? 9))) if (this.running.has(q)) Object.assign(S, c); }
  /** Does anybody need this person right now? Then they get out of bed. */
  wants(id) { if (this.cast.step[id]) return true; for (const a of this.goals.active()) if ((a.goal.do === 'talk' || a.goal.do === 'match') && a.goal.who === id) return true; const t = this.tracked && this.byId[this.tracked]; return !!t && t.giver === id && !this.quests[t.id]; }
  /** A talking goal whose person is nowhere to be found brings that person back to the usual spot. */
  needPerson(who) { if (this.cast.step[who] || this.cast.placeOf(who)) return; const n = this.g.data.npcs[who]; if (n) this.cast.step[who] = Array.isArray(n.at) ? n.at : [n.at, ...(n.spot || [0, 0])]; }

  // ---------- where to go ----------
  goalPos(id, goal) { const q = goal; if (q.do === 'talk' || (q.do === 'match' && q.who)) { this.needPerson(q.who); return this.cast.where(q.who); } if (q.do === 'beat') { const f = this.goals.foes.get(id + ':' + goalsOf(this.byId[id].steps[this.quests[id].step]).indexOf(q)); if (f?.c && !f.c.gone) return f.c.pos; } if (q.do === 'run' && !(this.quests[id].race > 0)) return this.places.at(q.from); if ((q.do === 'own' || q.do === 'win') && !q.at) { const t = this.g.time || 0, F = this.fairMark ||= { t: -9, pos: null }; if (t - F.t > 4 || t < F.t || !F.pos) { F.t = t; const s = this.g.creatures?.spawner?.fair?.(this.g.player.pos, this.g.player.level || 1, q.cls); F.pos = s ? (s.isVector3 ? s : this.g.player.pos.clone().set(s.x, s.y, s.z)) : null; } return F.pos; } return q.at ? this.places.at(q.at) : null; }
  /** Where the running step is. Quiet quests (rumours) have no mark on the map: null, unless all is true. */
  posOf(id, all) { const q = this.quests[id], st = this.byId[id]?.steps[q?.step]; if (!st || (this.byId[id].quiet && !all)) return null; const G = goalsOf(st); let b = null, bd = 1e9; const me = this.g.player.pos; for (let i = 0; i < G.length; i++) { if ((q.p[i] || 0) >= need(G[i])) continue; const p = this.goalPos(id, G[i]); if (p) { const d = p.distanceTo?.(me) ?? 0; if (d < bd) { b = p; bd = d; } } } if (b) return b; return st.at ? (this.g.data.npcs?.[st.at] ? this.cast.where(st.at) : this.places.at(st.at)) : null; }
  textOf(id) { const q = this.quests[id], st = this.byId[id].steps[q.step]; if (!st) return ''; let t = fill(this, st.text); const G = goalsOf(st), c = []; if (G.length > 3 && G.every((x) => need(x) === 1)) c.push(`${G.filter((x, i) => q.p[i]).length} of ${G.length}`); for (let i = 0; i < G.length; i++) { const n = need(G[i]); if (n > 1) c.push(`${G.length > 1 ? (WORD[G[i].do] || '') + ' ' : ''}${q.p[i] || 0} of ${n}`); } if (c.length) t += ` (${c.join(', ')})`; if (q.race > 0) t += ` ${Math.ceil(q.race)} s`; return t; }
  objectiveOf(id) { const d = this.byId[id], q = this.quests[id]; if (!d || !q || q.state === 'done') return null; const st = d.steps[q.step]; return { id, name: d.name, text: this.textOf(id), hint: fill(this, st?.hint || ''), pos: this.posOf(id), kind: d.kind, cls: d.cls }; }
  objectives() { return [...this.running].map((id) => this.objectiveOf(id)).filter(Boolean); }
  offers() { const o = []; for (const n in this.gives) { const q = this.offerOf(n); if (q) { const p = this.cast.where(n); if (p) o.push({ id: q.id, npc: n, name: q.name, kind: q.kind, cls: q.cls, pos: p }); } } return o; }
  offerOf(npc) { for (const q of this.gives[npc] || []) if (!this.quests[q.id] && check(this, q.when)) return q; return null; }
  placeOf(id) { return this.cast.placeOf(id); }
  /** Everything for a quest list. */
  log() { return this.list.filter((q) => this.quests[q.id]).map((q) => ({ id: q.id, name: q.name, kind: q.kind, region: q.region, text: fill(this, q.text), done: this.done(q.id), step: this.quests[q.id].step || 0, steps: q.steps.map((s) => fill(this, s.text)) })); }

  /** creatures ask before a guardian or hidden legendary starts to fight. */
  boss(c, place) { const a = this.goals.active().find((x) => x.goal.do === 'beat' && x.goal.boss && [].concat(x.goal.id).includes(c.id)); if (!a) { if (this.scenes.busy) { return true; } return false; } const k = a.id + ':' + a.i; let f = this.goals.foes.get(k); if (f && f.c !== c) { if (f.mine && f.c) f.c.dispose?.(); f = null; } if (!f) { f = { goal: a.goal, key: k, a, c, mine: false }; this.goals.foes.set(k, f); } if (!this.goals.fight && !this.scenes.busy && !(this.fallen > this.g.time)) this.goals.begin(f, a); void place; return true; }

  // ---------- talking and touching ----------
  interact() { if (this.focus) { this.act(this.focus); return true; } return false; }
  unfocus() { if (this.focus) { this.focus = null; this.g.ui.prompt?.(); } }
  look() {
    const g = this.g, me = g.player.pos, y = g.player.yaw || 0; if (!this.free || g.building?.active || (g.player.controlled === false)) { this.unfocus(); return; } let b = null, bs = 1e9;
    for (const [k, t] of this.things.list) { const w = t.w, d = Math.hypot(w.pos.x - me.x, w.pos.z - me.z); if (d < w.reach && Math.abs(w.pos.y - me.y) < 4 && !(w.page && this.pages.found(w.page.id))) { const s = d - 1.2; if (s < bs) { bs = s; b = { type: 'thing', key: k, w, label: w.label }; } } }
    for (const [id, n] of this.cast.live) { const dx = n.pos.x - me.x, dz = n.pos.z - me.z, d = Math.hypot(dx, dz); if (d > 3.1 || Math.abs(n.pos.y - me.y) > 2.5) continue; const s = d + (1 - (dx * Math.sin(y) + dz * Math.cos(y)) / Math.max(0.2, d)) * 0.5; if (s < bs) { bs = s; b = { type: 'npc', key: id, label: `Talk to ${short(this.cast.data(id).name)}` }; } }
    if (b?.key !== this.focus?.key || b?.label !== this.focus?.label) { this.focus = b; if (b) g.ui.prompt?.(b.label, 'interact'); else g.ui.prompt?.(); }
  }
  async act(f) { if (this.scenes.busy) return; this.unfocus(); this.calm = 0.5; if (f.type === 'npc') await this.talkTo(f.key); else await this.touchThing(f.w); this.calm = 0.5; }
  async touchThing(w) {
    if (w.page) return this.pages.take(w.page);
    const { a, goal } = w; this.goals.active(); const q = a.q; if (goal.do === 'find') { (q.f ||= {})[a.i] = [...(q.f[a.i] || []), w.n]; this.g.player.play?.('pickup'); this.g.audio?.play?.('item_get', { gain: 0.7 }); this.give(goal.item, 1); if (goal.say?.[w.n]) await this.scenes.run([].concat(goal.say[w.n])); this.goals.add(a); return; }
    const st = a.st, one = goalsOf(st).length === 1; if (goal.anim !== false) { const t = this.places.at(goal.at); if (t) { const p = this.g.player, dx = t.x - p.pos.x, dz = t.z - p.pos.z; if (Math.hypot(dx, dz) > 0.4) p.yaw = Math.atan2(dx, dz); } this.g.player.play?.(goal.anim || 'reach'); }
    if (goal.gate) { if (one && st.say) { q.said = true; await this.scenes.run(st.say); } this.light(goal.gate); } else if (goal.say) await this.scenes.run(goal.say); else if (one && st.say) { q.said = true; await this.scenes.run(st.say); } this.goals.add(a, need(goal));
  }
  async talkTo(id) {
    const n = this.cast.data(id), S = this.scenes, rank = (x) => (x.id === this.tracked ? -1 : RANK[this.byId[x.id].kind] ?? 9);
    const v = this.nights.list.find((q) => q.hello?.[0]?.startsWith(id + ':')); if (v && !this.nights.hello[v.id] && this.done('m06') && this.nights.village(1.6) === v) { this.nights.hello[v.id] = 1; await S.run(v.hello, { who: id }); return; }
    const T = [...this.goals.active()].filter((x) => (x.goal.do === 'talk' || x.goal.do === 'match') && x.goal.who === id).sort((a, b) => rank(a) - rank(b))[0];
    if (T) { const one = goalsOf(T.st).length === 1; if (T.goal.do === 'match') return this.playMatch(T, id); const l = T.goal.say || (one ? T.st.say : null); if (one && !T.goal.say) T.q.said = true; await S.run(l || this.lineFor(id, n, 0), { who: id }); this.goals.add(T); return; }
    const o = this.offerOf(id), t = this.talks[id] || 0; if (o && !(this.later?.[o.id] > this.g.time)) { await S.run([...o.offer, { ask: [{ t: o.yes || 'I will do it.', say: o.yesSay, set: '_yes=1' }, { t: o.no || 'Not now.', say: o.noSay, set: '_yes=0' }] }], { who: id }); const i = +this.flags._yes; delete this.flags._yes; if (i) this.start(o.id, { track: true }); else (this.later ||= {})[o.id] = this.g.time + 90; return; }
    this.talks[id] = t + 1; const line = this.lineFor(id, n, t), more = []; if (n.shop?.length && this.done('m04')) more.push(['What do you sell?', () => this.trade(id, n)]); if (n.smith && this.done('m05')) more.push(['Can you make a ring stronger?', () => this.smith(id, n)]); if (n.likes && this.count(n.likes[0]) > 0 && this.flags['gift:' + id] !== this.day) more.push([`Here. ${this.g.data.items[n.likes[0]].name}.`, () => this.gift(id, n)]); for (const q of this.g.rings?.relics?.talk?.(id) || []) more.push(q); // somebody who keeps a relic of a legendary (js/rings/relics.js)
    const r = this.rematch(id); if (this.g.ui instanceof stubs.UI) more.length = 0; else if (r) more.push(['One more match?', () => this.playMatch({ goal: r.goal, st: r.st, again: true }, id)]); if (!more.length) { await S.run(line, { who: id }); return; } let pick = null; await S.run([...line, { ask: [...more.map(([t2], i) => ({ t: t2, set: '_pick=' + i })), { t: 'Goodbye.', set: '_pick=9' }] }], { who: id }); pick = more[+this.flags._pick]; delete this.flags._pick; if (pick) await pick[1]();
  }
  /** One broken piece of a forge ring, handed over by somebody. It no longer lies in the world then. */
  piece(id, n) { const g = this.g, F = g.rings?.smithy, W = g.world?.places?.finds; if (!F?.addPiece) return; if (W?.got) W.got[`${id}_${n}`] = 1; if (F.addPiece(id, n)) { const r = F.byId?.[id]; g.ui.toast?.(`A piece of a broken ring (${F.have(id)} of ${r?.of || 3})`, { icon: 'ring', kind: 'good' }); g.audio?.play?.('pickup', { gain: 0.7 }); } this.touch(); }
  /** First meeting: the first matching line. Later: news before everything else (each once), then the first matching line and what fits the weather, your company and your deeds, in turn. */
  lineFor(id, n, t) { const L = n.lines || [], main = L.find((l) => check(this, l.when)), E = n.extra || [], H = (this.heard ||= {})[id] || []; if (t > 0 || this.calmed) for (let i = 0; i < E.length; i++) if (/(^|\s)(act:4|done:|gate:|flag:|ending:|!has:)/.test(E[i].when || '') && !H.includes(i) && check(this, E[i].when)) { (this.heard[id] ||= []).push(i); return E[i].say; } const X = E.filter((l) => check(this, l.when)), k = X.length + 1, i = t % k; return ((i === 0 ? main : X[i - 1]) || main || { say: [`${id}: Good day.`] }).say; }
  async gift(id, n) { this.take(n.likes[0], 1); this.flags['gift:' + id] = this.day; const f = 'friend:' + id; this.bump(f); await this.scenes.run([`${id}: ${n.likes[1]}`], { who: id }); this.give('washer', 12 + Math.min(4, this.flags[f]) * 6); }
  async trade(id, n) {
    const I = this.g.data.items, S = this.scenes, L = n.shop.filter((k) => I[k]); let at = 0; for (;;) { const page = L.slice(at, at + 4), last = at + 4 >= L.length, opts = page.map((k) => ({ t: I[k].price ? `${I[k].name}, ${I[k].price} washers` : `${I[k].name}, for nothing`, set: '_buy=' + k })); if (L.length > 4) opts.push({ t: last ? 'Back to the start' : 'What else?', set: '_buy=>' }); opts.push({ t: 'That is all.', set: '_buy=.' });
      await S.run([`- You have ${this.count('washer')} washers.`, { ask: opts }], { who: id }); const b = this.flags._buy; delete this.flags._buy; if (b === '.' || !b) return; if (b === '>') { at = last ? 0 : at + 4; continue; } const it = I[b], have = this.count(b); if (((it.kind === 'cosmetic' || it.one) && have) || (!it.price && have > 2)) { await S.run([it.price ? `${id}: You have one of those already.` : `${id}: You have got enough for now. Leave some for the others.`], { who: id }); continue; } if (it.price && !this.take('washer', it.price)) { this.touch(); await S.run([`${id}: That is ${it.price}. Come back when your pocket rattles.`], { who: id }); continue; } this.give(b, 1); this.g.audio?.play?.('coin', { gain: 0.8 }); }
  }
  rematch(id) { const q = this.list.find((d) => d.kind === 'match' && d.steps.some((s) => s.goal?.who === id) && this.done(d.id)); return q ? { goal: q.steps.find((s) => s.goal?.do === 'match').goal, st: q.steps.find((s) => s.goal?.do === 'match') } : null; }
  async playMatch(T, id) {
    const G = T.goal, own = this.g.rings?.owned?.length || 0, size = G.size || G.foe.rings.length, S = this.scenes; if (own < size) { await S.run([`${id}: You need ${size === 1 ? 'a ring' : size + ' rings'} for this. Come back when you have company.`], { who: id }); return; }
    const cup = Object.values(this.g.data.villages || {}).find((v) => v.champion?.npc === id && G.foe.rings.length === 3), A = this.g.arena; if (cup && A?.champion && !(A instanceof stubs.Arena)) { // the arena knows the champions, their words and their prizes
      await S.run([`${id}: ${T.again ? 'Again? Good.' : 'Three rings each. Swap whenever you like.'} Are you ready?`, { ask: [{ t: 'Ready.', set: '_go=1' }, { t: 'Give me a moment.', set: '_go=0' }] }], { who: id }); const yes = !!this.flags._go; delete this.flags._go; if (!yes) return; this.goals.playing = true; let r = null; try { r = await A.champion(cup.cls, this.goals.team(3)); } catch (e) { console.error('champion: ' + (e?.stack || e)); } this.goals.playing = false; if (r?.won && !T.again) this.goals.add(T); return; }
    let go = true; if (!T.again) { await S.run([...(G.ask || []), { ask: [{ t: 'Ready.', set: '_go=1' }, { t: 'Give me a moment.', set: '_go=0' }] }], { who: id }); go = !!this.flags._go; delete this.flags._go; } if (!go) return; const won = await this.goals.match(G); if (won) { if (T.again) { await S.run(G.wonAgain || G.won || [], { who: id }); this.give('washer', 25); } else { await S.run(G.won || [], { who: id }); this.goals.add(T); } } else await S.run(G.lost || [`${id}: Good match. Come back whenever you like.`], { who: id });
  }

  // ---------- every frame ----------
  after(s, f) { this.timers.push({ t: s, f }); }
  update(dt) {
    const g = this.g; for (let i = this.timers.length - 1; i >= 0; i--) { const t = this.timers[i]; t.t -= dt; if (t.t <= 0) { this.timers.splice(i, 1); try { t.f(); } catch (e) { console.error('story timer: ' + (e?.stack || e)); } } }
    if (!this.regionId) this.regionId = this.places.regionId(g.player.pos); this.scenes.update(dt); this.cast.update(dt); this.goals.update(dt); this.nights.update(dt); this.pages.update(dt); this.cine.update(dt); this.things.update(dt); this.bloom.update(dt); this.calm -= dt; if (this.scenes.busy) return;
    this.look(); if (this.focus && this.calm <= 0 && g.input.hit?.('interact')) { this.act(this.focus); return; }
    this.slow = (this.slow || 0) - dt; if (this.slow > 0) return; this.slow = 0.35; this.think();
  }
  think() {
    const g = this.g; this.regionId = this.places.regionId(g.player.pos); if (!this.began) { if (this.free0) return; if (!(this.canBegin || g.ui instanceof stubs.UI) || g.ui.current === 'title') return; this.began = true; this.start('m01'); }
    if (this.calm <= 0 && this.free) this.next(); this.show(); const o = this.tracked && this.running.has(this.tracked) ? this.objectiveOf(this.tracked) : null; if (!o) { this.pickNext(); } this.objective = o && this.quests[this.tracked]?.open !== undefined ? o : null;
  }
  /** Moves one quest on: ends a finished step, begins the next one, or starts a new quest. One thing at a time. */
  next() {
    for (const id of this.order()) { const q = this.quests[id], st = this.byId[id].steps[q.step]; if (q.closing) continue; if (q.open) { const G = goalsOf(st); if (G.every((x, i) => (q.p[i] || 0) >= need(x))) { this.closeStep(id); return; } } }
    for (const id of this.order()) { const q = this.quests[id]; if (!q.open && !q.closing && this.near(id)) { this.openStep(id); return; } }
    if ((this.wait = (this.wait || 0) - 0.35) > 0) return; let quiet = 0; for (const d of this.list) { if (!d.auto || this.quests[d.id] || (d.start && !this.began) || !check(this, d.when)) continue; if (d.kind === 'gate') { this.start(d.id, { quiet: true }); quiet++; continue; } if (quiet) break; if (d.kind !== 'main' && this.fresh > g_time(this)) continue; this.start(d.id); this.wait = 1.4; if (d.kind !== 'main') this.fresh = g_time(this) + 75; return; } if (quiet) { this.g.ui.toast?.(`${quiet} new gates are marked on your map`, { icon: 'quests', kind: 'good' }); this.pickNext(); }
  }
  order() { return [...this.running].sort((a, b) => (b === this.tracked) - (a === this.tracked) || (RANK[this.byId[a].kind] ?? 9) - (RANK[this.byId[b].kind] ?? 9)); }
  /** Gates and hidden legendaries wait for you to come near before they begin to talk. */
  near(id) { const d = this.byId[id], q = this.quests[id], st = d.steps[q.step]; if (q.step > 0 || !/gate|legend|match/.test(d.kind) || !st.open) return true; if (this.regionId === d.region && !this.places.flat) return true; const p = this.posOf(id); return !p || p.distanceTo(this.g.player.pos) < 90; }
  show() { // markers in the world
    const want = [], me = this.g.player.pos; const A = this.goals.active(); for (const a of A) { const G = a.goal, tone = this.byId[a.id].kind; if (G.do === 'use') { const p = this.places.at(G.at); if (p && p.distanceTo(me) < 120) want.push({ key: `${a.id}:${a.q.step}:${a.i}`, kind: 'use', pos: p, tone, reach: G.r || 3.4, label: G.label || 'Look', a: { ...a }, goal: G }); } else if (G.do === 'find') { const p = this.places.at(G.at); if (!p || p.distanceTo(me) > 130) continue; for (let n = 0; n < (G.n || 1); n++) if (!(a.q.f?.[a.i] || []).includes(n)) want.push({ key: `${a.id}:${a.q.step}:${a.i}:${n}`, kind: 'find', pos: this.findSpot(p, G, n), tone, reach: 2.6, label: G.label || `Pick up ${this.g.data.items[G.item]?.name || 'it'}`, a: { ...a }, goal: G, n }); } }
    this.pages.want(want, me); this.things.sync(want); const on = {}; for (const a of A) if ((a.goal.do === 'talk' || a.goal.do === 'match') && !this.byId[a.id].quiet) on[a.goal.who] = this.byId[a.id].kind; for (const id of this.cast.live.keys()) this.things.mark(id, on[id] || (this.offerOf(id) ? this.offerOf(id).kind : null));
  }
  findSpot(p, G, n) { const k = `${G.at}|${G.item}|${n}`; this.spots ||= {}; let v = this.spots[k]; if (!v) { const N = G.n || 1, a = n * 2.4 + 0.7, r = N === 1 ? 0 : (G.r || p.r || 10) * (0.35 + 0.6 * (n / Math.max(1, N - 1))); v = p.clone(); v.hint = p.hint; v.x += Math.cos(a) * r; v.z += Math.sin(a) * r; if (this.places.flat) this.places.floor(v); else this.places.free(v, 0.5); this.spots[k] = v; } return v; }
}
const WORD = { own: 'rings', care: 'care', find: 'found', win: 'won', catch: 'caught', hunt: 'hunted', gather: 'picked', cook: 'cooked', build: 'built' }, short = (n) => (/^(The|Captain|Mayor|Constable|Granny|Baker|Doctor|Sister|Brother|Old|Mister|Miss)/.test(n) ? n.split(' ').slice(0, 2).join(' ') : n.split(' ')[0]), g_time = (S) => S.g.time;
