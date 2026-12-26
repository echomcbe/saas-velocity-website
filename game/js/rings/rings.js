// Rings: everything the player owns, wears, throws, feeds and raises.
//
// How other systems use it (also see ARCHITECTURE.md):
//   rings.owned[]      {uid,id,level,xp,stage,risen,grow,copies,bond,hunger,rest,mood,skin,hp,energy,stored,moves,job,base,home,trinkets,temper,recuts,tired,drills}   bond, hunger, rest 0..100. hunger 0 = full, 100 = starving. rest 100 = wide awake. hp 0..1 = life kept inside the ring.
//   Growing: rings.growth (growth.js) keeps the circle of every normal ring: train, battle, task, find. When it is full and the ring is old enough, rings.canEvolve(r) is true, the ring glows, and the player says when: rings.evolve(uid). Nothing ever changes shape by itself.
//   Rising: a legendary has r.risen after the great ceremony: rings.canRise(uid), rings.rise(uid) (rise.js, relics.js). Inside, its stage stays 3.
//   rings.active       which of the three equipped slots is in the hand;  rings.current  the owned entry in it
//   rings.worn         the owned entry the player has become, or null;  rings.companion  the Creature walking with the player, or null
//   rings.busy         true while a transformation plays (nobody should move or hurt the player);  rings.scene  name of that scene or null
//   rings.form         0, or 4 / 5 while a battle transformation lasts;  rings.formLeft / rings.formTime  seconds;  rings.charge 0..1  how full the transformation meter is
//   rings.canTransform(stage)  -> '' when it can, or a short sentence that says why not
//   Wearing: rings sets player.body = creature and player.mode = 'creature' at the landing, hides the human (player.root) and gives control back. Unwearing sets body = null, mode = 'human'.
//   While a scene plays, player.controlled is false and game.camera belongs to the scene (rings updates after player, so it simply overrides the camera and blends back).
//   rings.movesOf(uid)  the four moves it fights with (records);  rings.setMoves(uid,[ids])  pick up to four of its six;  rings.setJob(uid, job|null, baseId)
//   rings.careOf(r)     {score 0..1, strength 1..1.1, speed 0.88..1.04, learn 0.9..1.1, word}   how well it is looked after. creature.care = strength, creature.pace = speed.
//   rings.swapTo(slot)  in a fight: the body flows straight into the next creature (about 0.6 s). Resolves with the new Creature at the moment it can strike, or null.
//   rings.standin(uid, pos, {base, radius, nest, food, yaw}) -> Creature   the ring creature lives at a base; it no longer fills the bag. rings.standins Map uid -> Creature; rings.bringHome(uid) takes the ring back into the bag.
//   rings.attach(uid, trinketId, slot) / detach(uid, slot) / mods(uid) -> list / slots(r)   trinkets.js decides what they do;  rings.temper(uid) / recut(uid, moveId, choice)   temper.js decides what it costs. combat reads ring.temper (4 percent a step), ring.recuts and rings.mods(uid), and looks again after 'ring:mods', 'ring:temper', 'ring:recut' {uid}, which this file sends.
//   Three rings in every fight: rings.standing = equipped rings that can still fight. When one falls in a fight the next one takes its place by itself; 'ring:down {uid,id,left}' and, when all are down, 'rings:down' (combat/team.js leads this in a real fight). They recover outside fights, and fully after sleep.
//   rings.forMatches(r)  false for a ring that is not allowed in battles between players (Aeonyx, multiplayer:false)
//   A creature in form 4 or 5 has creature.form = 4|5 and creature.boost = 1.35|1.7 (multiply its damage by boost), and its finisher is open.
import * as THREE from 'three';
import { clamp, smooth } from '../util.js';
import { report } from '../core/core.js';
import { Transform } from './transform.js';

export const EVOLVE_AT = [0, 10, 24];               // the least level for stage 2 and stage 3 (growth.js decides the rest)
export const MAX_LEVEL = 60;
export const FORM = { 4: { time: 30, boost: 1.35, grow: 1.22 }, 5: { time: 24, boost: 1.7, grow: 1.48 } };
const BASE_ROOM = 12, PACK_ROOM = 4;                // rings you can carry, and how many more each backpack adds
const V = new THREE.Vector3(), W = new THREE.Vector3();
export const xpNeed = (level) => Math.round(24 + level * 9 + level * level * 0.9);

/** Plain gold band, used until the unique ring models are there. */
function plainRing(d, classes) {
  const c = classes[d.cls] || { color: '#ddbb66', color2: '#ffffff' }, g = new THREE.Group();
  const band = new THREE.Mesh(new THREE.TorusGeometry(1, 0.11, 14, 72), new THREE.MeshStandardMaterial({ color: 0x3b2f3a, metalness: 0.75, roughness: 0.3, emissive: c.color, emissiveIntensity: 0.25 }));
  const line = new THREE.Mesh(new THREE.TorusGeometry(1, 0.045, 10, 72), new THREE.MeshBasicMaterial({ color: c.color2 })); line.scale.setScalar(1.09);
  const gem = new THREE.Mesh(new THREE.OctahedronGeometry(0.19, 1), new THREE.MeshStandardMaterial({ color: c.color, emissive: c.color, emissiveIntensity: 1.2, roughness: 0.2 })); gem.position.y = 1.08; g.add(band, line, gem); return g;
}

export class Rings {
  constructor(game) {
    this.g = game; this.owned = []; this.equipped = [null, null, null]; this.active = 0; this.companion = null; this.worn = null; this.form = 0; this.formLeft = 0; this.formTime = 0; this.charge = 0; this.formRest = 0;
    this.seen = {}; this.dex = {}; this.packs = 0; this.extraRoom = 0; this.next = 1; this.cool = 0; this.regen = 0; this.icons = new Map(); this.timers = []; this.models = null; this.smith = null; this.off = []; this.standins = new Map(); this.asking = new Set();
    this.anim = new Transform(game, this);
  }

  async init() {
    const g = this.g;
    try { this.models = await import('./ringmodel.js'); } catch (e) { if (!missing(e)) report(e, 'ringmodel'); }
    try { this.smith = await import('./forge.js'); } catch (e) { if (!missing(e)) report(e, 'forge'); }
    try { this.fetchBody = (await import('../creatures/model.js')).preload; } catch (e) { if (!missing(e)) report(e, 'creature models'); }
    try { const M = await import('../combat/moves.js'); this.loadout = M.loadoutFor; this.kitOf = M.movesOf; } catch (e) { if (!missing(e)) report(e, 'moves'); }
    for (const [key, file, cls] of [['growth', './growth.js', 'Growth'], ['scatter', './scatter.js', 'Scatter'], ['relics', './relics.js', 'Relics'], ['riser', './rise.js', 'Rise'], ['charms', './trinkets.js', 'Trinkets'], ['anvil', './temper.js', 'Temper']]) try { const m = await import(file); this[key] = m[cls] ? new m[cls](g, this) : m; await this[key].init?.(g, this); } catch (e) { if (!missing(e)) report(e, file); }
    const F = this.smith?.Forge; if (F) { this.smithy = new F(g, this); await this.smithy.init?.(); }
    g.save.slice('rings', () => this.pack(), (s) => this.unpack(s));
    const on = (n, f) => this.off.push(g.bus.on(n, f));
    on('sleep', (e) => this.slept(e?.hours ?? 8)); on('settler:eat', (e) => { const r = this.get(e?.uid); if (r) { r.hunger = clamp(r.hunger - 45, 0, 100); r.mood = this.moodOf(r); } });
    on('hit', (e) => this.onHit(e)); on('faint', (e) => this.onFaint(e));
    on('backpack', () => { this.packs++; g.ui?.toast?.(`You can now carry ${this.capacity} rings`, { icon: 'bag', kind: 'good' }); });
    on('player:down', () => { this.unwear({ quick: true }); this.recall({ quick: true }); });
    await this.anim.init();
  }

  // ---- save -------------------------------------------------------------------------------------------------
  pack() { return { v: 1, owned: this.owned, equipped: this.equipped, active: this.active, packs: this.packs, extraRoom: this.extraRoom, next: this.next, seen: this.seen, dex: this.dex, charge: this.charge, smith: this.smithy?.pack?.(), charms: this.charms?.pack?.(), anvil: this.anvil?.pack?.(), scatter: this.scatter?.pack?.(), relics: this.relics?.pack?.() }; }
  unpack(s) {
    this.owned = (s.owned || []).filter((r) => r && r.id).map((r) => ({ ...fresh(r.id, r.uid), ...r })); for (const r of s.owned || []) if (r && !r.grow) this.growth?.old(this.get(r.uid)); this.packs = s.packs || 0; this.extraRoom = s.extraRoom || 0; this.next = s.next || this.owned.length + 1; this.seen = s.seen || {}; this.dex = s.dex || {}; this.charge = s.charge || 0;
    this.equipped = [0, 1, 2].map((i) => (this.get(s.equipped?.[i]) ? s.equipped[i] : null)); this.active = clamp(s.active | 0, 0, 2); if (s.smith) this.smithy?.unpack?.(s.smith); if (s.charms) this.charms?.unpack?.(s.charms); if (s.anvil) this.anvil?.unpack?.(s.anvil); if (s.scatter) this.scatter?.unpack?.(s.scatter); if (s.relics) this.relics?.unpack?.(s.relics);
  }

  // ---- owning ------------------------------------------------------------------------------------------------
  get(uid) { return uid == null ? null : this.owned.find((r) => r.uid === uid) || null; }
  has(id) { return this.owned.some((r) => r.id === id); }
  get current() { return this.get(this.equipped[this.active]); }
  get capacity() { return BASE_ROOM + this.packs * PACK_ROOM + this.extraRoom; }
  get carried() { return this.owned.reduce((n, r) => n + (r.stored || r.home ? 0 : 1), 0); }
  get pieces() { return this.smithy?.pieces || (this._pieces ||= {}); }
  get recipes() { return this.smithy?.recipes || []; }
  forge(recipeId) { return this.smithy?.forge?.(recipeId) ?? null; }
  data(r) { return this.g.data.byId[r?.id ?? r] || { id: r?.id ?? r, cls: 'fire', name: 'Ring', colors: [], stages: [], moves: [] }; }
  /** Which of the staged transformations it uses: its class, or 'first' for the mythical beings, who belong to none of the twelve. */
  look(r) { const d = this.data(r); return d.mythic || d.multiplayer === false ? 'first' : d.cls; }
  name(r) { const d = this.data(r); return (d.legendary ? r.risen && (d.risen?.name || d.stages?.[1]?.name) : d.stages?.[(r.stage || 1) - 1]?.name) || d.name; }

  /** Win a ring. The same creature again becomes a copy: two copies open stage 4, three open stage 5, more give experience. */
  add(id, o = {}) {
    const d = this.data(id), old = this.owned.find((r) => r.id === id), first = !old; let r = old;
    if (d.mythic) { if (o.from === 'forge' || o.from === 'shop' || o.from === 'raid') return null; if (old) { this.bondUp(old, 5); return old; } } // there is only one of each, and no hammer and no money brings it
    if (old) { if (old.copies < 3) { old.copies++; this.g.ui?.toast?.(old.copies === 2 ? `${this.name(old)}: stage 4 is open` : `${this.name(old)}: stage 5 is open`, { icon: 'ring', kind: 'good' }); } else this.gainXp(old.uid, xpNeed(old.level)); this.bondUp(old, 5); } else {
      r = fresh(id, 'r' + this.next++); r.level = clamp(o.level || 1, 1, MAX_LEVEL); r.stage = d.legendary || d.bonus || d.multiplayer === false ? 3 : o.from === 'forge' && o.stage ? o.stage : newborn(r.level, o.stage); r.copies = o.copies || 1; r.skin = o.skin || null; this.owned.push(r); this.dex[id] = 1;
      const slot = this.equipped.indexOf(null); if (slot >= 0) this.equipped[slot] = r.uid; else if (this.carried > this.capacity) { r.stored = true; this.g.ui?.toast?.('Your bag is full. The ring waits in your ring chest.', { icon: 'bag' }); }
    }
    this.g.bus.emit('ring:add', { id, uid: r.uid, first, copies: r.copies }); return r;
  }

  equip(uid, slot = this.active) {
    const r = this.get(uid); if (!r || slot < 0 || slot > 2 || this.busy) return false; if ((r.stored || r.home) && !this.take(uid)) return false;
    if (this.out && (this.equipped[slot] === this.out.uid)) { this.g.ui?.toast?.('Call this creature back first'); return false; }
    const from = this.equipped.indexOf(uid); if (from >= 0) this.equipped[from] = this.equipped[slot]; this.equipped[slot] = uid; return true;
  }
  unequip(slot) { if (this.busy || (this.out && this.equipped[slot] === this.out.uid)) return false; this.equipped[slot] = null; return true; }
  store(uid) { const r = this.get(uid), s = this.equipped.indexOf(uid); if (!r || (s >= 0 && !this.unequip(s))) return false; r.stored = true; return true; }
  take(uid) { const r = this.get(uid); if (!r) return false; if ((r.stored || r.home) && this.carried >= this.capacity) { this.g.ui?.toast?.('Your bag is full. Find more backpacks to carry more rings.', { icon: 'bag' }); return false; } r.stored = false; if (r.home) this.leaveBase(r); return true; }
  select(i) { if (this.busy) return; const n = ((i % 3) + 3) % 3; if (n === this.active) return; this.active = n; this.g.audio?.play?.('ring_select'); this.g.bus.emit('ring:select', { slot: n, uid: this.equipped[n] }); }
  nextRing() { for (let k = 1; k <= 3; k++) { const n = (this.active + k) % 3; if (this.equipped[n]) return this.select(n); } }
  /** The entry that is outside its ring right now, worn or walking along. */
  get out() { return this.worn || (this.companion ? this.companionRing : null); }

  // ---- looks -------------------------------------------------------------------------------------------------
  /** The 3D ring of an owned entry, with everything the player did to it (trinkets, temper nails), or the plain ring of a creature when only its id is given. o: {stage, trinkets, temper} win over the entry. */
  model(q, o = {}) { const r = typeof q === 'object' ? q : this.get(q), d = this.data(r?.id || q); try { const f = this.models?.buildRing; if (f) return f(d, { stage: o.stage || r?.stage || 3, skin: o.skin ?? r?.skin, trinkets: (o.trinkets || r?.trinkets || NONE).map((t) => t?.id || t || null), temper: o.temper ?? r?.temper ?? 0, risen: o.risen ?? !!r?.risen, ready: o.ready ?? (!!r?.grow && !!this.growth?.ready(r)), game: this.g }); } catch (e) { if (!this.warned) { this.warned = 1; report(e, 'buildRing'); } } return plainRing(d, this.g.data.classes); }
  icon(id, o = {}) {
    const key = id + (o.stage || '') + (o.risen ? 'r' : ''); if (this.icons.has(key)) return this.icons.get(key); let url = null; const M = this.models, f = M?.ringIcon || M?.icon || M?.buildIcon; try { url = f?.(this.data(id), { ...o, game: this.g }); } catch (e) { report(e, 'ring icon'); }
    if (!url || typeof url !== 'string') url = drawIcon(this.g.data.classes[this.data(id).cls]); this.icons.set(key, url); return url;
  }

  /** Draws the pictures of the player's rings one at a time while the game runs, so that the bag opens without a hitch. */
  warmIcons(dt) {
    this.warmT = (this.warmT || 0) - dt; if (this.warmT > 0 || this.g.combat?.active || this.busy) return; this.warmT = 0.6;
    for (const r of this.owned) { const o = r.risen ? { stage: 3, risen: true } : { stage: r.stage || 1 }; if (this.icons.has(r.id + o.stage + (o.risen ? 'r' : ''))) continue; const go = () => this.icon(r.id, o); if (globalThis.requestIdleCallback) requestIdleCallback(go, { timeout: 1500 }); else go(); return; }
  }

  // ---- care --------------------------------------------------------------------------------------------------
  feed(uid, itemId) {
    const r = this.get(uid); if (!r) return false; if (this.growth?.of(itemId)) return this.growth.feed(uid, itemId) > 0; const it = this.g.data.items?.[itemId] || {}, d = this.data(r), loved = d.food === itemId || d.food === it.name || (it.loved || []).includes?.(r.id); if (r.hunger < 5 && !loved) { this.g.ui?.toast?.(`${this.name(r)} is full`); return false; }
    r.hunger = clamp(r.hunger - (it.food || 35) * (loved ? 1.4 : 1), 0, 100); r.hp = clamp(r.hp + (it.heal || 0.12), 0, 1); this.bondUp(r, loved ? 6 : 2.5); if (it.xp) this.gainXp(uid, it.xp); r.mood = this.moodOf(r); this.bodyOf(r)?.play?.('eat'); this.g.bus.emit('care', { uid, kind: 'feed', loved }); return true;
  }
  rest(uid) { const r = this.get(uid); if (!r) return false; r.rest = 100; r.hp = 1; r.drills = 0; this.bondUp(r, 1.5); r.mood = this.moodOf(r); this.g.bus.emit('care', { uid, kind: 'rest' }); return true; }
  restAll() { for (const r of this.owned) this.rest(r.uid); }
  pet(uid) { const r = this.get(uid); if (!r) return false; const now = this.g.time; if (now - (r._pet || -99) < 40) { this.bodyOf(r)?.play?.('happy'); return false; } Object.defineProperty(r, '_pet', { value: now, writable: true, configurable: true, enumerable: false }); this.bondUp(r, 2); this.bodyOf(r)?.play?.('happy'); this.g.bus.emit('care', { uid, kind: 'pet' }); return true; }
  bondUp(r, n) { const a = r.bond; r.bond = clamp(r.bond + n, 0, 100); for (const m of [25, 50, 75, 100]) if (a < m && r.bond >= m) { this.g.bus.emit('bond', { uid: r.uid, level: m / 25 }); this.g.ui?.toast?.(m === 100 ? `${this.name(r)} would follow you anywhere` : `${this.name(r)} trusts you more`, { icon: 'heart', kind: 'good' }); } }
  moodOf(r) { return r.hp <= 0 ? 'hurt' : r.hunger > 78 ? 'hungry' : r.rest < 20 ? 'tired' : r.bond > 70 && r.hunger < 45 ? 'joyful' : r.hunger > 55 || r.rest < 40 ? 'restless' : 'happy'; }
  /** How well you look after it. It matters a little: up to 10 percent stronger and faster learning when it is fed, rested and fond of you, slower when it is hungry or tired. It never gets weaker than normal and never dies of it. */
  careOf(r) {
    const o = CARE; if (!r) { o.score = 0.5; o.strength = o.speed = o.learn = 1; o.word = ''; return o; } const fed = 1 - smooth(25, 85, r.hunger), awake = smooth(10, 65, r.rest), fond = r.bond / 100, low = Math.min(fed, awake); o.score = clamp(fed * 0.35 + awake * 0.25 + fond * 0.4);
    const good = smooth(0.5, 0.92, o.score); o.strength = 1 + 0.1 * good; o.learn = 0.9 + 0.1 * smooth(0, 0.35, low) + 0.1 * good; o.speed = 0.88 + 0.12 * smooth(0, 0.35, low) + 0.04 * good; o.word = good > 0.75 ? 'thriving' : good > 0.25 ? 'well' : low < 0.12 ? 'neglected' : 'fine'; return o;
  }
  careFactor(r) { return this.careOf(r).strength; }
  tend(r, c) { const o = this.careOf(r); c.care = o.strength; c.pace = o.speed; }
  bodyOf(r) { return !r ? null : this.worn === r ? this.g.player.body : this.companion && this.companionRing === r ? this.companion : this.standins.get(r.uid) || null; }
  /** A night's sleep: everyone rests with you and wakes a little hungry. */
  slept(hours) { const k = clamp(hours / 8, 0, 1.5); for (const r of this.owned) { r.rest = clamp(r.rest + 100 * k, 0, 100); if (hours >= 3) r.drills = 0; r.hp = hours >= 5 ? 1 : clamp(r.hp + k, 0, 1); r.energy = hours >= 5 ? 100 : clamp(r.energy + 100 * k, 0, 100); r.tired = hours >= 5 ? 0 : Math.max(0, r.tired - hours * 180); r.hunger = clamp(r.hunger + 10 * k, 0, Math.max(70, r.hunger)); r.mood = this.moodOf(r); const b = this.bodyOf(r); if (b?.maxHp && b.alive !== false) b.hp = Math.max(b.hp, b.maxHp * r.hp); } }

  // ---- moves and jobs ---------------------------------------------------------------------------------------
  /** The four moves it fights with: the chosen ones, or the best four that are open at its stage. */
  movesOf(uid) { const r = typeof uid === 'object' ? uid : this.get(uid); if (!r) return []; const L = this.loadout, all = this.knows(r).filter((m) => (m.stage || 1) <= Math.min(3, r.stage)), pick = (r.moves || []).map((id) => all.find((m) => m.id === id)).filter(Boolean); if (pick.length) return pick.slice(0, 4); return L ? L(this.data(r), Math.min(3, r.stage), r.moves, !!r.risen) : all.length <= 4 ? all : [...all].sort((a, b) => (b.power || 22) - (a.power || 22)).slice(0, 4).sort((a, b) => all.indexOf(a) - all.indexOf(b)); }
  /** Everything it can learn: six moves, and the seventh of a risen legendary. */
  knows(r) { const d = this.data(r); return (this.kitOf ? this.kitOf(d, !!r.risen) : d.moves) || []; }
  /** Choose up to four of its moves, in the order of the keys. An empty list goes back to the best four. */
  setMoves(uid, ids) {
    const r = this.get(uid); if (!r) return false; const all = this.knows(r), list = [...new Set(ids || [])].filter((id) => all.some((m) => m.id === id && (m.stage || 1) <= Math.min(3, r.stage))).slice(0, 4); if ((ids || []).length && !list.length) return false; r.moves = list.length ? list : null; this.g.bus.emit('ring:moves', { uid, moves: r.moves }); return true;
  }
  setJob(uid, job, base) { const r = this.get(uid); if (!r) return false; r.job = job || null; r.base = job ? base ?? r.base ?? null : r.home ? r.base : null; this.g.bus.emit('ring:job', { uid, job: r.job, base: r.base }); return true; }

  // ---- trinkets and tempering (what they do and cost lives in trinkets.js and temper.js) ------------------------
  slots(r) { r = typeof r === 'object' ? r : this.get(r); return !r ? 0 : this.data(r).legendary || this.data(r).multiplayer === false ? 3 : clamp(r.stage, 1, 3); }
  attach(uid, id, slot) {
    const r = this.get(uid); if (!r) return false; if (this.charms?.attach) { const ok = this.charms.attach(uid, id, slot); this.dress(r); return ok; }
    const n = this.slots(r), s = slot ?? [0, 1, 2].findIndex((i) => i < n && !r.trinkets[i]); if (s < 0 || s >= n || !id) return false; while (r.trinkets.length < n) r.trinkets.push(null); r.trinkets[s] = id; this.dress(r); this.g.bus.emit('ring:trinket', { uid, id, slot: s, on: true }); return true;
  }
  detach(uid, slot) { const r = this.get(uid); if (!r) return false; if (this.charms?.detach) { const ok = this.charms.detach(uid, slot); this.dress(r); return ok; } const id = r.trinkets[slot]; if (!id) return false; r.trinkets[slot] = null; this.dress(r); this.g.bus.emit('ring:trinket', { uid, id, slot, on: false }); return id; }
  mods(uid) { const r = this.get(uid); return (r && this.charms?.mods?.(uid)) || NONE; }
  async temper(uid, o) { const r = this.get(uid), was = r?.temper; if (!r || !this.anvil?.temper) return false; const ok = await this.anvil.temper(uid, o); if (r.temper !== was) { this.dress(r); this.g.bus.emit('ring:temper', { uid, step: r.temper }); } return ok; }
  recut(uid, moveId, choice) { const r = this.get(uid); if (!r || !this.anvil?.recut) return false; const ok = this.anvil.recut(uid, moveId, choice); if (ok !== false) this.g.bus.emit('ring:recut', { uid, moveId, choice }); return ok; }
  /** Everything a body in the world needs to know about its ring. */
  dress(r) { const c = this.bodyOf(r); if (c) { this.tend(r, c); c.trinkets = r.trinkets; } this.g.bus.emit('ring:mods', { uid: r.uid }); return true; }
  forMatches(r) { r = typeof r === 'object' ? r : this.get(r); return !!r && this.data(r).multiplayer !== false; }
  /** Equipped rings that can still fight. */
  get standing() { return this.equipped.map((u) => this.get(u)).filter((r) => r && r.hp > 0.02 && !(r.tired > 0)); }
  nextStanding() { for (let k = 1; k <= 3; k++) { const i = (this.active + k) % 3, r = this.get(this.equipped[i]); if (r && r !== this.out && r.hp > 0.02 && !(r.tired > 0)) return i; } return -1; }
  /** Put the state of a body back into its ring. */
  keep(r, c) { r.hp = clamp((c.hp || 0) / (c.maxHp || 1), 0, 1); r.energy = clamp(c.energy ?? r.energy, 0, 100); if (this.data(r).multiplayer === false && this.outTime > 4) r.tired = clamp(this.outTime * 3, 60, 900); this.outTime = 0; }

  // ---- living at a base -------------------------------------------------------------------------------------
  /** Let a ring creature live at a base while you carry others. Asking again moves its home. */
  async standin(uid, pos, o = {}) {
    const r = this.get(uid); if (!r || !pos) return null; if (r === this.out) { this.g.ui?.toast?.('Call this creature back first'); return null; } const slot = this.equipped.indexOf(uid); if (slot >= 0) { if (this.busy) return null; this.equipped[slot] = null; }
    r.stored = false; r.base = o.base ?? r.base ?? null; r.home = { x: pos.x, y: pos.y ?? this.g.world.groundAt(pos.x, 1e3, pos.z), z: pos.z, r: o.radius || r.home?.r || 10 }; const live = { home: new THREE.Vector3(r.home.x, r.home.y, r.home.z), radius: r.home.r, nest: o.nest, food: o.food, base: r.base };
    const old = this.standins.get(uid); if (old && !old.gone) { this.g.creatures.settle?.(old, live); return old; } if (this.asking.has(uid)) return null; this.asking.add(uid);
    try { const c = await this.spawn(r, live.home); if (!c) return null; if (!r.home || this.get(uid) !== r) { c.dispose?.(); return null; } if (o.yaw !== undefined) c.yaw = o.yaw; c.standin = true; this.standins.set(uid, c); this.g.creatures.settle?.(c, live); this.g.bus.emit('ring:standin', { uid, creature: c, base: r.base }); return c; } catch (e) { report(e, 'standin'); return null; } finally { this.asking.delete(uid); }
  }
  leaveBase(r) { r.home = null; r.job = null; r.base = null; const c = this.standins.get(r.uid); this.standins.delete(r.uid); if (!c || c.gone) return Promise.resolve(); this.keep(r, c); c.hold = true; c.stop?.(); const far = c.pos.distanceTo(this.g.player.pos) > 60; return (far ? Promise.resolve() : this.anim.run('recall', { from: c, cls: this.look(r), ring: this.model(r, { stage: r.stage }), size: this.handSize })).then(() => { c.dispose?.(); this.g.bus.emit('ring:home', { uid: r.uid }); }); }
  /** Take a ring that lives at a base back into the bag. */
  bringHome(uid) { const r = this.get(uid); return !!r?.home && this.take(uid); }
  /** Creatures at far bases are not kept in the world; they step out again when you come near. */
  bases(s) {
    const p = this.g.player.pos; for (const r of this.owned) { if (!r.home) continue; const c = this.standins.get(r.uid), d = Math.hypot(r.home.x - p.x, r.home.z - p.z);
      r.hunger = clamp(r.hunger + s * (r.job ? 0.035 : 0.015), 0, r.job ? 72 : 60); r.rest = clamp(r.rest + s * (r.job ? 0.01 : 0.1), 0, 100); r.mood = this.moodOf(r);
      if (!c || c.gone) { this.standins.delete(r.uid); r.hp = clamp(r.hp + s * 0.012, 0, 1); if (d < 110 && r.hp > 0.35 && !this.busy) this.standin(r.uid, r.home); } else { if (c.maxHp && c.alive !== false) { r.hp = clamp(c.hp / c.maxHp, 0, 1); if (!this.g.combat?.inFight) c.hp = Math.min(c.maxHp, c.hp + c.maxHp * 0.01 * s); } this.tend(r, c); if (d > 170) { this.standins.delete(r.uid); c.dispose?.(); } } }
  }

  // ---- growing -----------------------------------------------------------------------------------------------
  gainXp(uid, n) {
    const r = this.get(uid); if (!r || r.level >= MAX_LEVEL || !(n > 0)) return; r.xp += Math.max(1, Math.round(n * this.careOf(r).learn));
    while (r.level < MAX_LEVEL && r.xp >= xpNeed(r.level)) { r.xp -= xpNeed(r.level); r.level++; r.hp = 1; const b = this.bodyOf(r); if (b) { b.level = r.level; b.levelUp?.(r.level); } this.g.bus.emit('level', { uid, level: r.level, id: r.id }); this.g.audio?.play?.('level_up'); if (b) this.anim.levelUp(b); }
    if (r.level >= MAX_LEVEL) r.xp = 0;
  }
  xpNeed(level) { return xpNeed(level); }
  /** Can this legendary have its second stage? Always an answer: {ok, why, relics, needs, bond, near} (rise.js). */
  canRise(uid) { return this.riser?.can(uid) || { ok: false, why: 'The great fire is not lit yet.', relics: [], needs: [], bond: { have: 0, need: 60 }, near: false }; }
  /** The great ceremony at the Ring Forge: true = risen, false = not at the forge, null = the player left or something is missing. */
  rise(uid) { return this.riser ? this.riser.go(uid) : Promise.resolve(null); }
  canEvolve(r) { r = typeof r === 'object' ? r : this.get(r); return !!r && !!this.growth?.ready(r); }

  /** The permanent change from stage 1 to 2 or 2 to 3, with its own scene. Only the player starts it. */
  async evolve(uid) {
    const r = this.get(uid), g = this.g; if (!r || !this.canEvolve(r) || this.busy || this.loading || this.recalling || !g.player.alive) return false; if (this.form || g.combat?.boss || g.combat?.inFight) { g.ui?.toast?.('Not in the middle of a fight', { icon: 'ring' }); return false; } this.lock('evolve');
    try {
      let c = this.bodyOf(r); const from = this.name(r), worn = this.worn === r, guest = !c; const p = g.player; const half = g.creatures.halfAt?.(r.id, Math.min(3, r.stage + 1), p.pos, false) || 1, far = Math.max(4.4, half + 3); let at = c ? c.pos : this.spot(far); if (!c && half > 3) for (const a of [-0.5, 0.5, -1.2, 1.2, 3.1]) { if (at.distanceTo(p.pos) > half + 1) break; at = this.spot(far, a); } // room for the new body, it stays beside you afterwards
      if (guest) { c = await this.spawn(r, at); if (!c) return false; c.yaw = Math.atan2(p.pos.x - at.x, p.pos.z - at.z); hide(c, false); }
      const stage = r.stage + 1, big = await this.spawn({ ...r, stage }, c.pos); if (!big) return false; big.yaw = c.yaw; hide(big, false); r.stage = stage; r.hp = 1; this.growth.clear(r); g.audio?.play?.('evolve_start');
      const show = { from: c, to: big, cls: this.look(r), ring: this.model(r, { stage }), twin: () => this.model(r, { stage }), old: () => this.model({ ...r, stage: stage - 1 }, { stage: stage - 1, ready: true }), rings: stage, skip: true, appear: guest, card: { name: this.name(r), stage: `Stage ${stage}`, news: (this.data(r).moves || []).filter((m) => m.stage === stage).map((m) => m.name) } }; await this.anim.run('evolve', show); /* name and new moves appear in the scene itself, after the cry */
      if (worn) { p.body = big; } else if (this.companion === c) { this.companion = big; }
      c.dispose?.(); g.bus.emit('evolve', { uid, id: r.id, stage, from, to: this.name(r) });
      if (guest && !this.companion && !worn && !this.worn && (show.placed || big.pos.distanceTo(p.pos) > half + 0.5)) { big.hold = false; big.follow = p; this.companion = big; this.companionRing = r; const slot = this.equipped.indexOf(uid); if (slot >= 0) this.active = slot; r.rest = clamp(r.rest - 1, 0, 100); big.play?.('happy'); p.play?.('cheer'); } // it stays beside you, so you can walk round your new creature
      else if (guest) { await this.anim.run('recall', { from: big, cls: this.look(r), ring: this.model(r, { stage }), size: this.handSize }); big.dispose?.(); }
      return true;
    } catch (e) { report(e, 'evolve'); return false; } finally { this.unlock(); }
  }

  // ---- calling and wearing ----------------------------------------------------------------------------------
  get busy() { return !!this.scene; }
  lock(name) { this.scene = name; const p = this.g.player; this.float = name === 'wear' && p.pos.y - Math.max(this.g.world.groundAt(p.pos.x, p.pos.y + 0.5, p.pos.z), this.g.world.waterAt?.(p.pos.x, p.pos.z) ?? -Infinity) > 1.6; // the ring carries you when you put it on in the air
    p.controlled = false; p.vel?.set(0, 0, 0); if (this.float && p.state === 'glide') { p.walker?.glider?.open?.(false); p.state = 'air'; } this.hold = p.pos.clone(); this.g.bus.emit('ring:scene', { name, on: true }); }
  unlock() { const n = this.scene; this.scene = null; this.hold = null; this.float = false; this.g.player.controlled = true; this.g.bus.emit('ring:scene', { name: n, on: false }); }
  spot(d, a = 0) { const p = this.g.player, y = Math.atan2(p.aim.x, p.aim.z) + a, v = new THREE.Vector3(p.pos.x + Math.sin(y) * d, p.pos.y, p.pos.z + Math.cos(y) * d); this.g.world.collide?.(v, 1.2); v.y = this.g.world.groundAt(v.x, p.pos.y + 2, v.z); if (Math.abs(v.y - p.pos.y) > 4) { v.copy(p.pos); } return v; }
  async spawn(r, pos) {
    const L = this.g.creatures.list, n = L.length, coming = this.g.creatures.spawn(r.id, { stage: Math.min(3, r.stage), level: r.level, pos: pos.clone ? pos.clone() : pos, team: 'player', wild: false, uid: r.uid, skin: r.skin, risen: !!r.risen });
    const fresh = L.length > n ? L[L.length - 1] : null; hide(fresh, false); const c = await coming; hide(fresh, true); if (!c) return null; // out of sight while it loads, the scenes decide when it is seen
    c.uid = r.uid; c.owner = 'player'; if (r.risen) c.risen = true; c.maxHp ||= 100; c.hp = Math.max(1, c.maxHp * clamp(r.hp ?? 1, 0.02, 1)); this.tend(r, c); c.trinkets = r.trinkets; c.energy = clamp(r.energy ?? 60, 0, 100); return c;
  }
  blocked() { const p = this.g.player; if (this.busy || this.loading) return ' '; if (!p.alive) return ' '; if (this.g.ui?.current) return ' '; return ''; }
  ready(slot) { const r = this.get(this.equipped[slot]); if (!r) { this.g.ui?.toast?.('No ring in this slot yet'); return null; } if (r.hp <= 0.02) { this.g.ui?.toast?.(`${this.name(r)} needs a rest first`, { icon: 'ring' }); this.g.audio?.play?.('denied'); return null; } if (r.tired > 0) { const m = Math.ceil(r.tired / 60); this.g.ui?.toast?.(`${this.name(r)} is resting. Ready in ${m} minute${m > 1 ? 's' : ''}, or after a night's sleep.`, { icon: 'ring' }); this.g.audio?.play?.('denied'); return null; } return r; }

  /** Throw the ring: it flies in an arc, opens on the ground and the creature rises out of it. */
  async throwRing(slot = this.active) {
    if (this.blocked()) return null; const r = this.ready(slot); if (!r) return null; if (this.worn) { this.g.ui?.toast?.('You are wearing a ring. Take it off first.'); return null; } if (this.companion) { const same = this.companionRing === r; await this.recall(); if (same) return null; }
    const g = this.g, p = g.player, foe = p.lockTarget; this.active = slot; this.loading = true; this.cool = 0.4;
    try {
      const half = g.creatures.halfAt?.(r.id, Math.min(3, r.stage), p.pos, !!r.risen) || 1, far = Math.max(5, half + 3); let at = this.spot(far, -0.36); /* a little to the right, so you do not stand in front of your own creature; a giant needs its own length */ if (half > 3) for (const a of [0.36, -1, 1, -1.8, 1.8, 3.1]) { if (at.distanceTo(p.pos) > half + 1) break; at = this.spot(far, a); } if (foe?.pos && foe.pos.distanceTo(p.pos) < 26 + half) { V.subVectors(foe.pos, p.pos).setY(0); const l = V.length(), k = Math.max(3, half + 1.5, l - (foe.radius || 1) - Math.max(4, half + 2)); at = new THREE.Vector3().copy(p.pos).addScaledVector(V.normalize(), k); at.y = g.world.groundAt(at.x, p.pos.y + 2, at.z); }
      p.play?.('throw'); g.bus.emit('ring:throw', { id: r.id, uid: r.uid, pos: at }); g.audio?.play?.('ring_throw', { pos: p.pos }); const coming = this.spawn(r, at).then((c) => { if (c) { hide(c, false); c.yaw = Math.atan2(at.x - p.pos.x, at.z - p.pos.z); c.hold = true; } return c; });
      const c = await this.anim.run('throw', { from: p, at, coming, cls: this.look(r), ring: this.model(r, { stage: r.stage }), size: this.handSize }); if (!c) return null;
      c.hold = false; c.follow = p; this.companion = c; this.companionRing = r; r.rest = clamp(r.rest - 1, 0, 100); return c;
    } catch (e) { report(e, 'throwRing'); return null; } finally { this.loading = false; }
  }

  async recall(o = {}) {
    const c = this.companion, r = this.companionRing; if (!c || this.recalling) return false; this.recalling = true; if (this.form) this.endForm(true);
    try { this.keep(r, c); c.hold = true; c.follow = null; c.stop?.(); this.g.bus.emit('ring:recall', { id: r.id, uid: r.uid }); this.g.audio?.play?.('ring_recall', { pos: c.pos }); await this.anim.run('recall', { from: c, cls: this.look(r), ring: this.model(r, { stage: r.stage }), size: this.handSize, quick: o.quick }); } catch (e) { report(e, 'recall'); } finally { this.companion = null; this.companionRing = null; c.dispose?.(); this.recalling = false; } return true;
  }

  /** Become the creature. */
  async wear(slot = this.active) {
    if (this.blocked()) return false; const g = this.g, p = g.player, r = this.ready(slot); if (!r) return false; if (this.worn === r) return this.unwear();
    this.lock('wear'); this.active = slot;
    try {
      if (this.worn) { this.scene = null; await this.unwear({ quick: true }); this.lock('wear'); } if (this.companion) await this.recall({ quick: true });
      let c = null; const air = this.float ? this.hold.y : 0, id = r.id, first = !this.seen[id], coming = this.spawn(r, p.pos).then((q) => { if (q) { c = q; hide(q, false); q.yaw = p.yaw; q.hold = true; q.worn = true; if (air) { q.pos.y = air; if (q.root && q.root.position !== q.pos) q.root.position.copy(q.pos); } } return q; }); this.seen[id] = 1; r.rest = clamp(r.rest - 1.5, 0, 100); p.play?.('wear'); g.bus.emit('ring:wear', { id, uid: r.uid });
      await this.anim.run('wear', { from: p, coming, cls: this.look(r), legend: !!this.data(r).legendary || this.look(r) === 'first', ring: this.model(r, { stage: r.stage }), size: this.handSize, skip: !first, flat: !!air, control: () => { if (!c || this.worn === r) return; c.hold = false; if (air) this.wings = 3; this.worn = r; p.body = c; p.mode = 'creature'; p.onBody?.(c); if (this.scene === 'wear') this.unlock(); } }); return !!c;
    } catch (e) { report(e, 'wear'); this.humanBack(); return false; } finally { if (this.scene === 'wear') this.unlock(); }
  }

  /** Swap in the middle of a fight: a ring sweeps up the body and the next creature stands below it. Resolves when the new one can strike (combat adds the tag-in strike). */
  async swapTo(slot, how = {}) {
    if (this.blocked() || this.recalling) return null; const g = this.g, p = g.player, worn = !!this.worn && p.body, old = worn ? p.body : this.companion, was = worn ? this.worn : this.companionRing; if (!old) return this.throwRing(slot);
    const r = this.ready(slot); if (!r || r === was || (old.alive === false && !how.fallen)) return null; this.loading = true; if (this.form) this.endForm(true); const C = g.combat, safe = old.invulnerable, held = old.hold;
    try {
      if (old.fight?.act) C?.endAction?.(old.fight.act); C?.clearStatus?.(old); old.invulnerable = true; old.hold = true; old.stop?.(); g.audio?.play?.('ring_swap', { pos: old.pos }); g.bus.emit('ring:recall', { id: was.id, uid: was.uid, quick: true, swap: true });
      const coming = this.spawn(r, old.pos).then((c) => { if (c) { hide(c, false); c.yaw = old.yaw; if (c.heading !== undefined) c.heading = old.yaw; c.hold = true; if (worn) c.worn = true; } return c; });
      const done = await new Promise((ok) => { this.anim.run('swap', { from: old, coming, cls: this.look(r), ring: this.model(r, { stage: r.stage }), control: (c) => { // the new one is there
        if (!c) { ok(null); return; } this.keep(was, old); c.hold = false; if (worn) { this.worn = r; p.body = c; p.mode = 'creature'; p.onBody?.(c); } else { c.follow = p; this.companion = c; this.companionRing = r; } this.active = slot; r.rest = clamp(r.rest - 0.5, 0, 100); old.dispose?.(); g.bus.emit(worn ? 'ring:wear' : 'ring:throw', { id: r.id, uid: r.uid, pos: c.pos, quick: true, swap: true }); g.bus.emit('ring:select', { slot, uid: r.uid }); ok(c); } }).then(() => ok(null)); });
      if (!done) { old.invulnerable = safe; old.hold = held; } return done;
    } catch (e) { report(e, 'swapTo'); old.invulnerable = safe; old.hold = held; return null; } finally { this.loading = false; }
  }

  async unwear(o = {}) {
    const g = this.g, p = g.player, r = this.worn, c = p.body; if (!r || !c || this.busy) return false; if (this.form) this.endForm(true); this.lock('unwear'); let high = false;
    try { this.keep(r, c); c.hold = true; const W = g.world, gy = W.groundAt(c.pos.x, c.pos.y + 0.5, c.pos.z), wy = W.waterAt?.(c.pos.x, c.pos.z) ?? -Infinity, low = Math.max(gy, wy - 0.95), up = c.pos.y - low, wet = !o.quick && wy - gy > 1.15 && wy - c.pos.y < 3 && up <= 5; high = up > 5; // out of deep water you rise until you stand on the ring of light, then you drop in and swim; high in the air you come out there and open your glider, under water you stay where you are
      p.pos.copy(c.pos); p.pos.y = high ? c.pos.y - 1.5 : wet ? wy + 0.03 : up < 0 ? Math.max(gy, c.pos.y) : low; this.hold.copy(p.pos); this.float = high || wet; p.yaw = c.yaw; p.root?.position.copy(p.pos); if (p.root) p.root.rotation.y = p.yaw; g.bus.emit('ring:unwear', { id: r.id, uid: r.uid });
      await this.anim.run('unwear', { from: c, to: p, cls: this.look(r), ring: this.model(r, { stage: r.stage }), size: this.handSize, skip: true, quick: o.quick, wet, control: () => { this.humanBack(); if (this.scene === 'unwear') this.unlock(); if (!o.quick) p.cam?.snap?.(); /* the picture of the scene hides this jump */ if (high) { high = false; this.wings = 3; } } });
    } catch (e) { report(e, 'unwear'); } finally { this.humanBack(); c.dispose?.(); if (this.scene === 'unwear') this.unlock(); } return true;
  }
  humanBack() { const p = this.g.player; if (p.mode === 'creature' || p.body) { p.body = null; p.mode = 'human'; p.onBody?.(null); } this.worn = null; if (p.root) p.root.visible = true; }
  /** The creature is out of life: the ring closes and comes back. */
  async faintBack(c) {
    const g = this.g, p = g.player, worn = p.body === c, r = worn ? this.worn : this.companion === c ? this.companionRing : null; if (!r || r === this.falling) return; this.falling = r; c.hp = 0; r.hp = 0; r.energy = 0; if (this.form) this.endForm(); const left = this.standing.length, team = !!g.combat?.team; if (!team) g.bus.emit('ring:down', { uid: r.uid, id: r.id, left }); // with the real combat its team (combat/team.js) says so and brings in the next ring before a body ever faints if (left) g.ui?.toast?.(`${this.name(r)} is down`, { icon: 'ring' });
    try {
      await this.wait(0.75); if (p.body !== c && this.companion !== c) return; c.hp = 0; const fight = g.combat?.inFight || g.combat?.boss, i = fight && !team ? this.nextStanding() : -1; if (i >= 0 && p.alive && (await this.swapTo(i, { fallen: true }))) return; // the next ring takes over
      c.hp = 0; if (worn && p.body === c) await this.unwear({ quick: true }); else if (this.companion === c) await this.recall({ quick: true }); r.hp = 0; if (!this.standing.length) { g.bus.emit('rings:down', {}); g.ui?.toast?.('All your rings are down. They need a rest.', { icon: 'ring' }); }
    } finally { this.falling = null; }
  }

  // ---- stages 4 and 5 ---------------------------------------------------------------------------------------
  get fighter() { return this.g.player.body || this.companion; }
  /** The highest battle stage that is open. Legendaries come only once, so theirs also open through trust: 4 at half the bond, 5 with full trust at level 50. */
  bestForm(r = this.out) { if (!r || r.stage < 3) return 0; const d = this.data(r), L = d.legendary || d.multiplayer === false; return r.copies >= 3 || (L && r.bond >= 90 && r.level >= 50) ? 5 : r.copies >= 2 || (L && r.bond >= 50) ? 4 : 0; }
  canTransform(stage) {
    const r = this.out; if (!r) return 'Wear a ring or call a creature first'; if (r.stage < 3) return `${this.name(r)} must reach stage 3 first`; const need = stage === 5 ? 3 : 2, d = this.data(r); if (this.bestForm(r) < stage) return d.legendary || d.multiplayer === false ? (stage === 5 ? `${this.name(r)} awakens fully at level 50 with 90 trust` : `${this.name(r)} awakens when it trusts you: 50 of 100`) : `Win ${need - r.copies === 1 ? 'one more ring' : need - r.copies + ' more rings'} of this creature`;
    if (this.form >= stage) return 'Already transformed'; if (this.charge < 1 && !this.form) return 'The rings are not charged yet. Fight to charge them.'; return '';
  }
  async transform(stage = this.bestForm() || 4) {
    if (this.blocked()) return false; const why = this.canTransform(stage); if (why) { this.g.ui?.toast?.(why, { icon: 'ring' }); this.g.audio?.play?.('denied'); return false; }
    const g = this.g, c = this.fighter, r = this.out, d = this.data(r), cls = this.look(r), grand = !!d.legendary || cls === 'first', F = FORM[stage], key = `${r.id}/${stage}`, first = !this.seen[key]; this.seen[key] = 1; this.lock('form'); this.charge = 0; /* trinkets that make it last longer are added by combat.awaken() */
    try {
      c.invulnerable = true; c.hold = true; g.bus.emit('ring:transform', { stage, id: r.id, uid: r.uid, time: F.time }); const model = this.model(r, { stage: 3 });
      await this.anim.run('form', { from: c, to: c, stage, cls, grand, ring: model, twin: () => this.model(r, { stage: 3 }), grow: F.grow, skip: !first, control: () => { c.hold = false; if (this.scene === 'form') this.unlock(); } });
      this.form = stage; this.formLeft = this.formTime = F.time; this.formBody = c; c.form = stage; c.boost = F.boost; if (c.maxHp && !c._hp3) { c._hp3 = c.maxHp; c.maxHp = Math.round(c.maxHp * (stage === 5 ? 1.4 : 1.2)); c.hp = Math.min(c.maxHp, c.hp + c._hp3 * 0.3); } return true;
    } catch (e) { report(e, 'transform'); return false; } finally { c.invulnerable = false; c.hold = false; if (this.scene === 'form') this.unlock(); }
  }
  endForm(quick) {
    const c = this.formBody, s = this.form; if (!s) return; this.form = 0; this.formLeft = 0; this.formRest = 12; this.formBody = null;
    if (c) { c.form = 0; c.boost = 1; if (c._hp3) { c.hp = Math.min(c.hp, c._hp3); c.maxHp = c._hp3; c._hp3 = 0; } } this.anim.endForm(c, quick); this.g.bus.emit('ring:transform:end', { stage: s }); this.g.audio?.play?.('transform_end');
  }

  // ---- things that happen in the world ----------------------------------------------------------------------
  onHit(e) { if (!e) return; const c = this.fighter, r = this.out; if (!c || !r) return; if (e.from === c) { this.charge = clamp(this.charge + (this.form ? 0 : 0.035) + (e.crit ? 0.015 : 0)); } else if (e.target === c && !this.form) this.charge = clamp(this.charge + 0.05); }
  onFaint(e) {
    const a = e?.actor; if (!a) return; if (a === this.g.player.body || a === this.companion) { this.faintBack(a); return; } if (a.standin) { const r = this.get(a.uid); if (r) r.hp = 0.02; this.wait(1.4).then(() => { if (this.standins.get(a.uid) !== a) return; this.standins.delete(a.uid); this.g.ui?.toast?.(`${r ? this.name(r) : 'Your creature'} has gone back into its ring to rest`); this.anim.run('recall', { from: a, cls: this.look(r), ring: this.model(r || a.id, { stage: r?.stage || 3 }), size: this.handSize, stay: true }).then(() => a.dispose?.()); }); return; }
    if ((a.wild || a.boss) && !a.xpGiven) { a.xpGiven = true; const n = (14 + (a.level || 5) * 7) * (a.boss ? 5 : 1) * (a.data?.legendary ? 1.6 : 1), main = this.out || this.current; for (const u of this.equipped) { const r = this.get(u); if (!r) continue; this.gainXp(u, r === main ? n : n * 0.4); if (r === main) this.bondUp(r, a.boss ? 4 : 1.2); } }
  }

  /** Keeps the bodies of the three equipped rings in memory, one after the other, so that a transformation never waits for a file. */
  foresee() { if (!this.fetchBody || this.scene || this.fetching) return; let r = null; for (let i = 0; i < 3 && !r; i++) { this.look3 = this.look3 === undefined ? this.active : (this.look3 + 1) % 3; r = this.get(this.equipped[this.look3]); } if (!r) { this.look3 = undefined; return; } this.fetching = true; this.fetchBody(r.id, Math.min(3, r.stage), !!r.risen).catch(() => null).finally(() => { this.fetching = false; }); }
  /** A change high in the air ends in the air: people open the glider, creatures with wings beat them. It waits until the player has taken over the new body. */
  spread() { const p = this.g.player; try { if (p.mode === 'creature') { const b = p.beast, pw = b?.pw; if (pw?.fly && b.state !== 'fly' && b.state !== 'swim') b.takeWing?.(pw); } else if (p.state !== 'swim' && p.pos.y - this.g.world.groundAt(p.pos.x, p.pos.y, p.pos.z) > 2) p.walker?.toGlide?.(); } catch (e) { report(e, 'wings'); } }
  update(dt) {
    const g = this.g, I = g.input, p = g.player; if (this.wings > 0 && --this.wings === 0) this.spread(); if (this.hold && (this.scene === 'wear' || this.scene === 'unwear')) { p.pos.x = this.hold.x; p.pos.z = this.hold.z; p.vel?.set(0, this.float ? 0 : Math.min(0, p.vel.y), 0); if (this.float) p.pos.y = this.hold.y; }
    if (this.cool > 0) this.cool -= dt; for (let i = this.timers.length - 1; i >= 0; i--) { const q = this.timers[i]; if ((q.s -= dt) <= 0) { this.timers.splice(i, 1); q.ok(); } }
    if (!p.ownsRingKeys && !this.busy && this.cool <= 0 && !g.ui?.current) {
      if (I.hit('nextRing')) this.nextRing(); else if (I.hit('throw')) { if (this.companion && this.companionRing === this.current) this.recall(); else this.throwRing(); } else if (I.hit('wear')) { if (this.worn && this.worn === this.current) this.unwear(); else this.wear(); } else if (I.hit('transform') && !(this.form && this.bestForm() <= this.form)) this.transform(); // once transformed, the same key is the finisher (combat)
    }
    if (this.form) { this.formLeft -= dt; this.anim.formTick(clamp(this.formLeft / this.formTime)); if (this.formLeft <= 0 && !this.busy) this.endForm(); } else if (this.formRest > 0) this.formRest -= dt;
    if (!this.begun) { this.begun = true; this.scatter?.begin?.(); this.relics?.begin?.(); } this.scatter?.update?.(dt); this.relics?.update?.(dt); this.warmIcons(dt); this.growth?.hum?.(dt); this.anim.update(dt); this.tick(dt); if ((this.soon = (this.soon ?? 0.5) - dt) <= 0) { this.soon = 0.4; this.foresee(); }
  }
  /** Slow needs: about 45 minutes of play from full to hungry, faster when out. Life comes back inside the ring. */
  tick(dt) {
    this.slow = (this.slow || 0) + dt; if (this.slow < 1) return; const s = this.slow; this.slow = 0; const out = this.out, calm = !this.g.combat?.inFight && !this.g.combat?.boss; if (out) this.outTime = (this.outTime || 0) + s;
    this.bases(s); for (const r of this.owned) { if (r.tired > 0 && r !== out) r.tired = Math.max(0, r.tired - s); if (r.home) continue; const b = r === out, eq = this.equipped.includes(r.uid); if (!eq && !b) { if (calm) r.hp = clamp(r.hp + s * 0.01, 0, 1); r.energy = clamp(r.energy + s * 3, 0, 100); continue; } r.hunger = clamp(r.hunger + s * (b ? 0.055 : 0.02), 0, 100); if (b) { r.rest = clamp(r.rest - s * 0.05, 0, 100); r.bond = clamp(r.bond + s * 0.006 * (r.hunger < 60 ? 1 : 0), 0, 100); const c = this.bodyOf(r); if (c) { this.tend(r, c); if (c.maxHp && r !== this.falling) r.hp = clamp(c.hp / c.maxHp, 0, 1); r.energy = clamp(c.energy ?? r.energy, 0, 100); } } else { r.rest = clamp(r.rest + s * 0.12, 0, 100); r.energy = clamp(r.energy + s * (calm ? 3 : 1.2), 0, 100); if (calm && r !== this.falling) r.hp = clamp(r.hp + s * (r.hp < 0.3 ? 0.006 : 0.01), 0, 1); } r.mood = this.moodOf(r); }
    if (!this.g.combat?.inFight && this.charge < 0.35) this.charge = clamp(this.charge + s * 0.002);
  }
  wait(s) { return new Promise((ok) => this.timers.push({ s, ok })); }
  get handSize() { return 0.085; }
}

function fresh(id, uid) { return { uid, id, level: 1, xp: 0, stage: 1, copies: 1, bond: 10, hunger: 15, rest: 100, mood: 'happy', skin: null, hp: 1, stored: false, moves: null, job: null, base: null, home: null, energy: 60, trinkets: [], temper: 0, recuts: {}, tired: 0, drills: 0, risen: false, grow: { train: 0, battle: 0, task: 0, find: 0 } }; }
const NONE = Object.freeze([]);
const CARE = { score: 0.5, strength: 1, speed: 1, learn: 1, word: '' };
/** The stage of a ring you have just won. It always starts smaller than the wild one you met: the last step is yours to do together. */
function newborn(level, wild) { return wild ? clamp(wild - 1, 1, 2) : level >= EVOLVE_AT[2] ? 2 : 1; }
function hide(c, on) { if (c?.root) c.root.visible = on; }
function missing(e) { return /Failed to fetch|404|Cannot find|error loading/i.test(String(e)); }
function drawIcon(c = { color: '#c9a24a', color2: '#fff' }) {
  const s = 96, k = document.createElement('canvas'); k.width = k.height = s; const x = k.getContext('2d'); x.translate(s / 2, s / 2); const gr = x.createLinearGradient(-34, -34, 34, 34); gr.addColorStop(0, c.color2); gr.addColorStop(0.45, c.color); gr.addColorStop(1, '#2b2130');
  x.lineWidth = 12; x.strokeStyle = gr; x.beginPath(); x.arc(0, 0, 30, 0, 7); x.stroke(); x.lineWidth = 2; x.strokeStyle = c.color2; x.beginPath(); x.arc(0, 0, 30, 3.6, 5.6); x.stroke(); x.fillStyle = c.color; x.beginPath(); x.moveTo(0, -42); x.lineTo(9, -30); x.lineTo(0, -18); x.lineTo(-9, -30); x.fill(); return k.toDataURL();
}
