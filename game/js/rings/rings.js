// Rings: everything the player owns, wears, throws, feeds and raises.
//
// How other systems use it (also see ARCHITECTURE.md):
//   rings.owned[]      {uid,id,level,xp,stage,copies,bond,hunger,rest,mood,skin,hp,stored}   bond, hunger, rest 0..100. hunger 0 = full, 100 = starving. rest 100 = wide awake. hp 0..1 = life kept inside the ring.
//   rings.active       which of the three equipped slots is in the hand;  rings.current  the owned entry in it
//   rings.worn         the owned entry the player has become, or null;  rings.companion  the Creature walking with the player, or null
//   rings.busy         true while a transformation plays (nobody should move or hurt the player);  rings.scene  name of that scene or null
//   rings.form         0, or 4 / 5 while a battle transformation lasts;  rings.formLeft / rings.formTime  seconds;  rings.charge 0..1  how full the transformation meter is
//   rings.canTransform(stage)  -> '' when it can, or a short sentence that says why not
//   Wearing: rings sets player.body = creature and player.mode = 'creature' at the landing, hides the human (player.root) and gives control back. Unwearing sets body = null, mode = 'human'.
//   While a scene plays, player.controlled is false and game.camera belongs to the scene (rings updates after player, so it simply overrides the camera and blends back).
//   A creature in form 4 or 5 has creature.form = 4|5 and creature.boost = 1.35|1.7 (multiply its damage by boost), and its finisher is open.
import * as THREE from 'three';
import { clamp } from '../util.js';
import { report } from '../core/core.js';
import { Transform } from './transform.js';

export const EVOLVE_AT = [0, 16, 34];               // level that opens stage 2 and stage 3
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
    this.seen = {}; this.dex = {}; this.packs = 0; this.extraRoom = 0; this.next = 1; this.queue = []; this.cool = 0; this.regen = 0; this.icons = new Map(); this.timers = []; this.models = null; this.smith = null; this.off = [];
    this.anim = new Transform(game, this);
  }

  async init() {
    const g = this.g;
    try { this.models = await import('./ringmodel.js'); } catch (e) { if (!missing(e)) report(e, 'ringmodel'); }
    try { this.smith = await import('./forge.js'); } catch (e) { if (!missing(e)) report(e, 'forge'); }
    const F = this.smith?.Forge; if (F) { this.smithy = new F(g, this); await this.smithy.init?.(); }
    g.save.slice('rings', () => this.pack(), (s) => this.unpack(s));
    const on = (n, f) => this.off.push(g.bus.on(n, f));
    on('hit', (e) => this.onHit(e)); on('faint', (e) => this.onFaint(e));
    on('backpack', () => { this.packs++; g.ui?.toast?.(`You can now carry ${this.capacity} rings`, { icon: 'bag', kind: 'good' }); });
    on('player:down', () => { this.unwear({ quick: true }); this.recall({ quick: true }); });
    await this.anim.init();
  }

  // ---- save -------------------------------------------------------------------------------------------------
  pack() { return { v: 1, owned: this.owned, equipped: this.equipped, active: this.active, packs: this.packs, extraRoom: this.extraRoom, next: this.next, seen: this.seen, dex: this.dex, charge: this.charge, smith: this.smithy?.pack?.() }; }
  unpack(s) {
    this.owned = (s.owned || []).filter((r) => r && r.id).map((r) => ({ ...fresh(r.id, r.uid), ...r })); this.packs = s.packs || 0; this.extraRoom = s.extraRoom || 0; this.next = s.next || this.owned.length + 1; this.seen = s.seen || {}; this.dex = s.dex || {}; this.charge = s.charge || 0;
    this.equipped = [0, 1, 2].map((i) => (this.get(s.equipped?.[i]) ? s.equipped[i] : null)); this.active = clamp(s.active | 0, 0, 2); if (s.smith) this.smithy?.unpack?.(s.smith);
  }

  // ---- owning ------------------------------------------------------------------------------------------------
  get(uid) { return uid == null ? null : this.owned.find((r) => r.uid === uid) || null; }
  has(id) { return this.owned.some((r) => r.id === id); }
  get current() { return this.get(this.equipped[this.active]); }
  get capacity() { return BASE_ROOM + this.packs * PACK_ROOM + this.extraRoom; }
  get carried() { return this.owned.reduce((n, r) => n + (r.stored ? 0 : 1), 0); }
  get pieces() { return this.smithy?.pieces || (this._pieces ||= {}); }
  get recipes() { return this.smithy?.recipes || []; }
  forge(recipeId) { return this.smithy?.forge?.(recipeId) ?? null; }
  data(r) { return this.g.data.byId[r?.id ?? r] || { id: r?.id ?? r, cls: 'fire', name: 'Ring', colors: [], stages: [], moves: [] }; }
  name(r) { const d = this.data(r); return d.stages?.[(r.stage || 1) - 1]?.name || d.name; }

  /** Win a ring. The same creature again becomes a copy: two copies open stage 4, three open stage 5, more give experience. */
  add(id, o = {}) {
    const d = this.data(id), old = this.owned.find((r) => r.id === id), first = !old; let r = old;
    if (old) { if (old.copies < 3) { old.copies++; this.g.ui?.toast?.(old.copies === 2 ? `${this.name(old)}: stage 4 is open` : `${this.name(old)}: stage 5 is open`, { icon: 'ring', kind: 'good' }); } else this.gainXp(old.uid, xpNeed(old.level)); this.bondUp(old, 5); } else {
      r = fresh(id, 'r' + this.next++); r.level = clamp(o.level || 1, 1, MAX_LEVEL); r.stage = d.legendary || d.bonus ? 3 : o.stage || stageFor(r.level); r.copies = o.copies || 1; r.skin = o.skin || null; this.owned.push(r); this.dex[id] = 1;
      const slot = this.equipped.indexOf(null); if (slot >= 0) this.equipped[slot] = r.uid; else if (this.carried > this.capacity) { r.stored = true; this.g.ui?.toast?.('Your bag is full. The ring waits in your ring chest.', { icon: 'bag' }); }
    }
    this.g.bus.emit('ring:add', { id, uid: r.uid, first, copies: r.copies }); return r;
  }

  equip(uid, slot = this.active) {
    const r = this.get(uid); if (!r || slot < 0 || slot > 2 || this.busy) return false; if (r.stored && !this.take(uid)) return false;
    if (this.out && (this.equipped[slot] === this.out.uid)) { this.g.ui?.toast?.('Call this creature back first'); return false; }
    const from = this.equipped.indexOf(uid); if (from >= 0) this.equipped[from] = this.equipped[slot]; this.equipped[slot] = uid; return true;
  }
  unequip(slot) { if (this.busy || (this.out && this.equipped[slot] === this.out.uid)) return false; this.equipped[slot] = null; return true; }
  store(uid) { const r = this.get(uid), s = this.equipped.indexOf(uid); if (!r || (s >= 0 && !this.unequip(s))) return false; r.stored = true; return true; }
  take(uid) { const r = this.get(uid); if (!r) return false; if (r.stored && this.carried >= this.capacity) { this.g.ui?.toast?.('Your bag is full. Find more backpacks to carry more rings.', { icon: 'bag' }); return false; } r.stored = false; return true; }
  select(i) { if (this.busy) return; const n = ((i % 3) + 3) % 3; if (n === this.active) return; this.active = n; this.g.audio?.play?.('ring_select'); this.g.bus.emit('ring:select', { slot: n, uid: this.equipped[n] }); }
  nextRing() { for (let k = 1; k <= 3; k++) { const n = (this.active + k) % 3; if (this.equipped[n]) return this.select(n); } }
  /** The entry that is outside its ring right now, worn or walking along. */
  get out() { return this.worn || (this.companion ? this.companionRing : null); }

  // ---- looks -------------------------------------------------------------------------------------------------
  model(id, o = {}) { const d = this.data(id); try { const f = this.models?.buildRing; if (f) return f(d, { stage: o.stage || 3, skin: o.skin, game: this.g }); } catch (e) { if (!this.warned) { this.warned = 1; report(e, 'buildRing'); } } return plainRing(d, this.g.data.classes); }
  icon(id, o = {}) {
    const key = id + (o.stage || ''); if (this.icons.has(key)) return this.icons.get(key); let url = null; const M = this.models, f = M?.ringIcon || M?.icon || M?.buildIcon; try { url = f?.(this.data(id), { ...o, game: this.g }); } catch (e) { report(e, 'ring icon'); }
    if (!url || typeof url !== 'string') url = drawIcon(this.g.data.classes[this.data(id).cls]); this.icons.set(key, url); return url;
  }

  // ---- care --------------------------------------------------------------------------------------------------
  feed(uid, itemId) {
    const r = this.get(uid); if (!r) return false; const it = this.g.data.items?.[itemId] || {}, d = this.data(r), loved = d.food === itemId || d.food === it.name || (it.loved || []).includes?.(r.id); if (r.hunger < 5 && !loved) { this.g.ui?.toast?.(`${this.name(r)} is full`); return false; }
    r.hunger = clamp(r.hunger - (it.food || 35) * (loved ? 1.4 : 1), 0, 100); r.hp = clamp(r.hp + (it.heal || 0.12), 0, 1); this.bondUp(r, loved ? 6 : 2.5); if (it.xp) this.gainXp(uid, it.xp); r.mood = this.moodOf(r); this.bodyOf(r)?.play?.('eat'); this.g.bus.emit('care', { uid, kind: 'feed', loved }); return true;
  }
  rest(uid) { const r = this.get(uid); if (!r) return false; r.rest = 100; r.hp = 1; this.bondUp(r, 1.5); r.mood = this.moodOf(r); this.g.bus.emit('care', { uid, kind: 'rest' }); return true; }
  restAll() { for (const r of this.owned) this.rest(r.uid); }
  pet(uid) { const r = this.get(uid); if (!r) return false; const now = this.g.time; if (now - (r._pet || -99) < 40) { this.bodyOf(r)?.play?.('happy'); return false; } Object.defineProperty(r, '_pet', { value: now, writable: true, configurable: true, enumerable: false }); this.bondUp(r, 2); this.bodyOf(r)?.play?.('happy'); this.g.bus.emit('care', { uid, kind: 'pet' }); return true; }
  bondUp(r, n) { const a = r.bond; r.bond = clamp(r.bond + n, 0, 100); for (const m of [25, 50, 75, 100]) if (a < m && r.bond >= m) { this.g.bus.emit('bond', { uid: r.uid, level: m / 25 }); this.g.ui?.toast?.(m === 100 ? `${this.name(r)} would follow you anywhere` : `${this.name(r)} trusts you more`, { icon: 'heart', kind: 'good' }); } }
  moodOf(r) { return r.hp <= 0 ? 'hurt' : r.hunger > 78 ? 'hungry' : r.rest < 20 ? 'tired' : r.bond > 70 && r.hunger < 45 ? 'joyful' : r.hunger > 55 || r.rest < 40 ? 'restless' : 'happy'; }
  /** Small bonus or loss on damage and speed from how well you look after it: 0.88 to 1.15 */
  careFactor(r) { if (!r) return 1; return clamp(1 + r.bond * 0.0015 - Math.max(0, r.hunger - 60) * 0.002 - Math.max(0, 25 - r.rest) * 0.002, 0.88, 1.15); }
  bodyOf(r) { return this.worn === r ? this.g.player.body : this.companion && this.companionRing === r ? this.companion : null; }

  // ---- growing -----------------------------------------------------------------------------------------------
  gainXp(uid, n) {
    const r = this.get(uid); if (!r || r.level >= MAX_LEVEL || !(n > 0)) return; r.xp += Math.round(n * (1 + r.bond * 0.002));
    while (r.level < MAX_LEVEL && r.xp >= xpNeed(r.level)) { r.xp -= xpNeed(r.level); r.level++; r.hp = 1; const b = this.bodyOf(r); if (b) { b.level = r.level; b.levelUp?.(r.level); } this.g.bus.emit('level', { uid, level: r.level, id: r.id }); this.g.audio?.play?.('level_up'); if (b) this.anim.levelUp(b); }
    if (r.level >= MAX_LEVEL) r.xp = 0; if (this.canEvolve(r) && !this.queue.includes(uid)) { this.queue.push(uid); }
  }
  xpNeed(level) { return xpNeed(level); }
  canEvolve(r) { const d = this.data(r); return !!r && !d.legendary && !d.bonus && r.stage < 3 && r.level >= EVOLVE_AT[r.stage]; }

  /** The permanent change from stage 1 to 2 or 2 to 3, with its own scene. */
  async evolve(uid) {
    const r = this.get(uid), g = this.g; if (!r || !this.canEvolve(r) || this.busy) return false; this.queue = this.queue.filter((u) => u !== uid); this.lock('evolve');
    try {
      let c = this.bodyOf(r); const from = this.name(r), worn = this.worn === r, guest = !c; const p = g.player; const at = c ? c.pos : this.spot(4.4);
      if (guest) { c = await this.spawn(r, at); if (!c) return false; c.yaw = Math.atan2(p.pos.x - at.x, p.pos.z - at.z); hide(c, false); }
      const stage = r.stage + 1, big = await this.spawn({ ...r, stage }, c.pos); if (!big) return false; big.yaw = c.yaw; hide(big, false); r.stage = stage; r.hp = 1; g.audio?.play?.('evolve_start');
      await this.anim.run('evolve', { from: c, to: big, cls: this.data(r).cls, ring: this.model(r.id, { stage }), rings: stage, skip: true, name: this.name(r), was: from, appear: guest });
      if (worn) { p.body = big; } else if (this.companion === c) { this.companion = big; }
      c.dispose?.(); g.bus.emit('evolve', { uid, id: r.id, stage, from, to: this.name(r) }); g.ui?.toast?.(`${from} became ${this.name(r)}`, { icon: 'ring', kind: 'great' });
      if (guest) { await this.anim.run('recall', { from: big, cls: this.data(r).cls, ring: this.model(r.id, { stage }), size: this.handSize }); big.dispose?.(); }
      return true;
    } catch (e) { report(e, 'evolve'); return false; } finally { this.unlock(); }
  }

  // ---- calling and wearing ----------------------------------------------------------------------------------
  get busy() { return !!this.scene; }
  lock(name) { this.scene = name; const p = this.g.player; p.controlled = false; p.vel?.set(0, 0, 0); this.hold = p.pos.clone(); this.g.bus.emit('ring:scene', { name, on: true }); }
  unlock() { const n = this.scene; this.scene = null; this.hold = null; this.g.player.controlled = true; this.g.bus.emit('ring:scene', { name: n, on: false }); }
  spot(d, a = 0) { const p = this.g.player, y = Math.atan2(p.aim.x, p.aim.z) + a, v = new THREE.Vector3(p.pos.x + Math.sin(y) * d, p.pos.y, p.pos.z + Math.cos(y) * d); this.g.world.collide?.(v, 1.2); v.y = this.g.world.groundAt(v.x, p.pos.y + 2, v.z); if (Math.abs(v.y - p.pos.y) > 4) { v.copy(p.pos); } return v; }
  async spawn(r, pos) {
    const c = await this.g.creatures.spawn(r.id, { stage: Math.min(3, r.stage), level: r.level, pos: pos.clone ? pos.clone() : pos, team: 'player', wild: false, uid: r.uid, skin: r.skin }); if (!c) return null;
    c.uid = r.uid; c.owner = 'player'; c.maxHp ||= 100; c.hp = Math.max(1, c.maxHp * clamp(r.hp ?? 1, 0.02, 1)); c.care = this.careFactor(r); return c;
  }
  blocked() { const p = this.g.player; if (this.busy || this.loading) return ' '; if (!p.alive) return ' '; if (this.g.ui?.current) return ' '; return ''; }
  ready(slot) { const r = this.get(this.equipped[slot]); if (!r) { this.g.ui?.toast?.('No ring in this slot yet'); return null; } if (r.hp <= 0.02) { this.g.ui?.toast?.(`${this.name(r)} needs a rest first`, { icon: 'ring' }); this.g.audio?.play?.('denied'); return null; } return r; }

  /** Throw the ring: it flies in an arc, opens on the ground and the creature rises out of it. */
  async throwRing(slot = this.active) {
    if (this.blocked()) return null; const r = this.ready(slot); if (!r) return null; if (this.worn) { this.g.ui?.toast?.('You are wearing a ring. Take it off first.'); return null; } if (this.companion) { const same = this.companionRing === r; await this.recall(); if (same) return null; }
    const g = this.g, p = g.player, foe = p.lockTarget; this.active = slot; this.loading = true; this.cool = 0.4;
    try {
      let at = this.spot(5); if (foe?.pos && foe.pos.distanceTo(p.pos) < 26) { V.subVectors(foe.pos, p.pos).setY(0); const l = V.length(), k = Math.max(3, l - (foe.radius || 1) - 4); at = new THREE.Vector3().copy(p.pos).addScaledVector(V.normalize(), k); at.y = g.world.groundAt(at.x, p.pos.y + 2, at.z); }
      p.play?.('throw'); g.bus.emit('ring:throw', { id: r.id, uid: r.uid, pos: at }); g.audio?.play?.('ring_throw', { pos: p.pos }); const coming = this.spawn(r, at).then((c) => { if (c) { hide(c, false); c.yaw = Math.atan2(at.x - p.pos.x, at.z - p.pos.z); c.hold = true; } return c; });
      const c = await this.anim.run('throw', { from: p, at, coming, cls: this.data(r).cls, ring: this.model(r.id, { stage: r.stage }), size: this.handSize }); if (!c) return null;
      c.hold = false; c.follow = p; this.companion = c; this.companionRing = r; r.rest = clamp(r.rest - 1, 0, 100); return c;
    } catch (e) { report(e, 'throwRing'); return null; } finally { this.loading = false; }
  }

  async recall(o = {}) {
    const c = this.companion, r = this.companionRing; if (!c || this.recalling) return false; this.recalling = true; if (this.form) this.endForm(true);
    try { r.hp = clamp((c.hp || 0) / (c.maxHp || 1), 0, 1); c.hold = true; c.follow = null; c.stop?.(); this.g.bus.emit('ring:recall', { id: r.id, uid: r.uid }); this.g.audio?.play?.('ring_recall', { pos: c.pos }); await this.anim.run('recall', { from: c, cls: this.data(r).cls, ring: this.model(r.id, { stage: r.stage }), size: this.handSize, quick: o.quick }); } catch (e) { report(e, 'recall'); } finally { this.companion = null; this.companionRing = null; c.dispose?.(); this.recalling = false; } return true;
  }

  /** Become the creature. */
  async wear(slot = this.active) {
    if (this.blocked()) return false; const g = this.g, p = g.player, r = this.ready(slot); if (!r) return false; if (this.worn === r) return this.unwear();
    this.lock('wear'); this.active = slot;
    try {
      if (this.worn) { this.scene = null; await this.unwear({ quick: true }); this.lock('wear'); } if (this.companion) await this.recall({ quick: true });
      let c = null; const id = r.id, first = !this.seen[id], coming = this.spawn(r, p.pos).then((q) => { if (q) { c = q; hide(q, false); q.yaw = p.yaw; q.hold = true; q.worn = true; } return q; }); this.seen[id] = 1; r.rest = clamp(r.rest - 1.5, 0, 100); p.play?.('wear'); g.bus.emit('ring:wear', { id, uid: r.uid });
      await this.anim.run('wear', { from: p, coming, cls: this.data(r).cls, ring: this.model(id, { stage: r.stage }), size: this.handSize, skip: !first, control: () => { if (!c || this.worn === r) return; c.hold = false; this.worn = r; p.body = c; p.mode = 'creature'; p.onBody?.(c); if (this.scene === 'wear') this.unlock(); } }); return !!c;
    } catch (e) { report(e, 'wear'); this.humanBack(); return false; } finally { if (this.scene === 'wear') this.unlock(); }
  }

  async unwear(o = {}) {
    const g = this.g, p = g.player, r = this.worn, c = p.body; if (!r || !c || this.busy) return false; if (this.form) this.endForm(true); this.lock('unwear');
    try { r.hp = clamp((c.hp || 0) / (c.maxHp || 1), 0, 1); c.hold = true; p.pos.copy(c.pos); p.pos.y = g.world.groundAt(p.pos.x, p.pos.y + 0.5, p.pos.z); this.hold.copy(p.pos); p.yaw = c.yaw; p.root?.position.copy(p.pos); if (p.root) p.root.rotation.y = p.yaw; g.bus.emit('ring:unwear', { id: r.id, uid: r.uid });
      await this.anim.run('unwear', { from: c, to: p, cls: this.data(r).cls, ring: this.model(r.id, { stage: r.stage }), size: this.handSize, skip: true, quick: o.quick, control: () => { this.humanBack(); if (this.scene === 'unwear') this.unlock(); } });
    } catch (e) { report(e, 'unwear'); } finally { this.humanBack(); c.dispose?.(); if (this.scene === 'unwear') this.unlock(); } return true;
  }
  humanBack() { const p = this.g.player; if (p.mode === 'creature' || p.body) { p.body = null; p.mode = 'human'; p.onBody?.(null); } this.worn = null; if (p.root) p.root.visible = true; }
  /** The creature is out of life: the ring closes and comes back. */
  async faintBack(c) { const p = this.g.player; if (p.body === c) { this.worn.hp = 0; await this.wait(0.7); c.hp = 0; await this.unwear({ quick: true }); this.g.ui?.toast?.('Your creature needs a rest'); } else if (this.companion === c) { this.companionRing.hp = 0; await this.wait(1); c.hp = 0; await this.recall({ quick: true }); } }

  // ---- stages 4 and 5 ---------------------------------------------------------------------------------------
  get fighter() { return this.g.player.body || this.companion; }
  bestForm(r = this.out) { return !r || r.stage < 3 ? 0 : r.copies >= 3 ? 5 : r.copies >= 2 ? 4 : 0; }
  canTransform(stage) {
    const r = this.out; if (!r) return 'Wear a ring or call a creature first'; if (r.stage < 3) return `${this.name(r)} must reach stage 3 first`; const need = stage === 5 ? 3 : 2; if (r.copies < need) return `Win ${need - r.copies === 1 ? 'one more ring' : need - r.copies + ' more rings'} of this creature`;
    if (this.form >= stage) return 'Already transformed'; if (this.charge < 1 && !this.form) return 'The rings are not charged yet. Fight to charge them.'; return '';
  }
  async transform(stage = this.bestForm() || 4) {
    if (this.blocked()) return false; const why = this.canTransform(stage); if (why) { this.g.ui?.toast?.(why, { icon: 'ring' }); this.g.audio?.play?.('denied'); return false; }
    const g = this.g, c = this.fighter, r = this.out, cls = this.data(r).cls, F = FORM[stage], key = `${r.id}/${stage}`, first = !this.seen[key]; this.seen[key] = 1; this.lock('form'); this.charge = 0;
    try {
      c.invulnerable = true; c.hold = true; g.bus.emit('ring:transform', { stage, id: r.id, uid: r.uid, time: F.time }); const model = this.model(r.id, { stage: 3 });
      await this.anim.run('form', { from: c, to: c, stage, cls, ring: model, grow: F.grow, skip: !first, control: () => { c.hold = false; if (this.scene === 'form') this.unlock(); } });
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
    const a = e?.actor; if (!a) return; if (a === this.g.player.body || a === this.companion) { this.faintBack(a); return; }
    if ((a.wild || a.boss) && !a.xpGiven) { a.xpGiven = true; const n = (14 + (a.level || 5) * 7) * (a.boss ? 5 : 1) * (a.data?.legendary ? 1.6 : 1), main = this.out || this.current; for (const u of this.equipped) { const r = this.get(u); if (!r) continue; this.gainXp(u, r === main ? n : n * 0.4); if (r === main) this.bondUp(r, a.boss ? 4 : 1.2); } }
  }

  update(dt) {
    const g = this.g, I = g.input, p = g.player; if (this.hold && (this.scene === 'wear' || this.scene === 'unwear')) { p.pos.x = this.hold.x; p.pos.z = this.hold.z; p.vel?.set(0, Math.min(0, p.vel.y), 0); }
    if (this.cool > 0) this.cool -= dt; for (let i = this.timers.length - 1; i >= 0; i--) { const q = this.timers[i]; if ((q.s -= dt) <= 0) { this.timers.splice(i, 1); q.ok(); } }
    if (!p.ownsRingKeys && !this.busy && this.cool <= 0 && !g.ui?.current) {
      if (I.hit('nextRing')) this.nextRing(); else if (I.hit('throw')) { if (this.companion && this.companionRing === this.current) this.recall(); else this.throwRing(); } else if (I.hit('wear')) { if (this.worn && this.worn === this.current) this.unwear(); else this.wear(); } else if (I.hit('transform') && !(this.form && this.bestForm() <= this.form)) this.transform(); // once transformed, the same key is the finisher (combat)
    }
    if (this.form) { this.formLeft -= dt; this.anim.formTick(clamp(this.formLeft / this.formTime)); if (this.formLeft <= 0 && !this.busy) this.endForm(); } else if (this.formRest > 0) this.formRest -= dt;
    this.anim.update(dt); this.tick(dt);
    if (this.queue.length && !this.busy && !this.loading && !this.recalling && !g.combat?.boss && !g.combat?.inFight && !g.ui?.current && !this.form && p.alive && p.controlled !== false) { this.calm = (this.calm || 0) + dt; if (this.calm > 2.2) { this.calm = 0; this.evolve(this.queue[0]); } } else this.calm = 0;
  }
  /** Slow needs: about 45 minutes of play from full to hungry, faster when out. Life comes back inside the ring. */
  tick(dt) {
    this.slow = (this.slow || 0) + dt; if (this.slow < 1) return; const s = this.slow; this.slow = 0; const out = this.out;
    for (const r of this.owned) { const b = r === out, eq = this.equipped.includes(r.uid); if (!eq && !b) { r.hp = clamp(r.hp + s * 0.01, 0, 1); continue; } r.hunger = clamp(r.hunger + s * (b ? 0.055 : 0.02), 0, 100); if (b) { r.rest = clamp(r.rest - s * 0.05, 0, 100); r.bond = clamp(r.bond + s * 0.006 * (r.hunger < 60 ? 1 : 0), 0, 100); const c = this.bodyOf(r); if (c) { c.care = this.careFactor(r); if (c.maxHp) r.hp = clamp(c.hp / c.maxHp, 0, 1); } } else { r.rest = clamp(r.rest + s * 0.12, 0, 100); r.hp = clamp(r.hp + s * (r.hp < 0.3 ? 0.006 : 0.01), 0, 1); } r.mood = this.moodOf(r); }
    if (!this.g.combat?.inFight && this.charge < 0.35) this.charge = clamp(this.charge + s * 0.002);
  }
  wait(s) { return new Promise((ok) => this.timers.push({ s, ok })); }
  get handSize() { return 0.085; }
}

function fresh(id, uid) { return { uid, id, level: 1, xp: 0, stage: 1, copies: 1, bond: 10, hunger: 15, rest: 100, mood: 'happy', skin: null, hp: 1, stored: false }; }
function stageFor(level) { return level >= EVOLVE_AT[2] ? 3 : level >= EVOLVE_AT[1] ? 2 : 1; }
function hide(c, on) { if (c?.root) c.root.visible = on; }
function missing(e) { return /Failed to fetch|404|Cannot find|error loading/i.test(String(e)); }
function drawIcon(c = { color: '#c9a24a', color2: '#fff' }) {
  const s = 96, k = document.createElement('canvas'); k.width = k.height = s; const x = k.getContext('2d'); x.translate(s / 2, s / 2); const gr = x.createLinearGradient(-34, -34, 34, 34); gr.addColorStop(0, c.color2); gr.addColorStop(0.45, c.color); gr.addColorStop(1, '#2b2130');
  x.lineWidth = 12; x.strokeStyle = gr; x.beginPath(); x.arc(0, 0, 30, 0, 7); x.stroke(); x.lineWidth = 2; x.strokeStyle = c.color2; x.beginPath(); x.arc(0, 0, 30, 3.6, 5.6); x.stroke(); x.fillStyle = c.color; x.beginPath(); x.moveTo(0, -42); x.lineTo(9, -30); x.lineTo(0, -18); x.lineTo(-9, -30); x.fill(); return k.toDataURL();
}
