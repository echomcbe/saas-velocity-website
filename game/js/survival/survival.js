// Life outdoors: hunger and rest, the bag, tools, picking, fishing, hunting, cooking, camps and sleep.
//
// For other systems:
//   survival.food / rest 0..100      survival.band {food:'full|fine|peckish|hungry', rest:'fresh|fine|tired|worn out'}      survival.clock  game hours lived so far
//   survival.mod(name) -> multiplier, 1 = nothing.  hp stamina speed heal energy learn attack attack_<class> bond noise sway line luck bite strike tire sight keep dream yield.   survival.buffs is the same as a plain object (only what differs from 1)
//   survival.meals [{id, slot, name, text, left, total, power, from}]  the effects of food that run now      survival.perk {name, text, mods} what the creature beside you is good for
//   survival.tool 'gauntlet|bow|rod|axe|pick|hammer'   setTool(t) -> bool   wheel [{id, name, text, level, owned, active}]   toolLevel(t) 0 = first level, -1 = none   upgrade(t) -> bool   craft(itemId) -> bool   arrow, bait (ids), setArrow(id), setBait(id)
//   survival.bow {aiming, draw 0..1, steady 0..1, arrow}      survival.fishing {state 'idle|power|wait|bite|fight|land|show', power, tension, zone, progress, text, strain, slack, side, fish, cm}
//   survival.eat(id) -> bool   canUse(way) -> true or why not   cook(recipeId, {items, quality 0..1}) -> id of the dish or false   known Set of dish ids   records {id: {n, best, at}}
//   survival.camp()  makes a camp here, or opens the menu of the one you stand in   survival.campAt Vector3|null   survival.camps {pos, fire, tent, bedroll, bells, hedge, safety 0..1}|null
//   survival.risk / riskAt(pos) -> {level 0..1, word, why[]}   await survival.sleep(hours, {place}) -> {hours, rest, raid, dream} or false.   survival.asleep
//   survival.noise 0..1 how loud you are now   survival.noticed(pos, keen = 1) -> 0..1 how much an animal there knows of you (noise, sight, your smell on the wind)
//   survival.gather(node, creature) -> {id, n}|false   nearestNode(pos, r)   nearestItem(pos, r)      survival.item(id)  facts about an item, also for ids that items.json does not know
// Events: food, rest {value}; buff {id, name, text, time}; buff:end {id}; eat {id, quality}; tool {tool, level}; gather {id, n, how, by}; catch {kind, size, record, first, giant}; release {kind}; fish:hook, fish:away {kind}; shot {arrow, draw}; hunt {kind, size, record};
//   cook {id, quality 0..3, first}; camp {pos}; camp:pack; sleep {hours, place, raid}; dream {lines, about}; tracks {kind}; feat {id, name, text}; ignite {pos, power} for things that fire can light
import * as THREE from 'three';
import { clamp, smooth } from '../util.js';
import { Needs } from './needs.js';
import { Bag } from './bag.js';
import { Hands } from './hands.js';
import { Knack } from './knack.js';
import { Bits, Ripples } from './marks.js';
import { FLAME } from './props.js';
import { Fishing } from './fishing.js';
import { Bow } from './bow.js';
import { Tracks } from './tracks.js';
import { Forage } from './forage.js';
import { Camp } from './camp.js';
import { Kitchen } from './kitchen.js';
import { Awards } from './awards.js';

const IDLE = { state: 'idle', active: false }, KEY = { interact: 'E', attack: 'left mouse', guard: 'right mouse', dodge: 'C', camp: 'G', tool: 'X', jump: 'Space', sprint: 'Shift' };
// what the creature beside you is good for, by class
const PERK = {
  fire: { name: 'Warm hands', text: 'Its fire cooks better: meals last longer.', mods: { meal: 1.25 } }, water: { name: 'Knows the water', text: 'Fish bite sooner and tire faster.', mods: { bite: 1.35, tire: 1.2 } }, ice: { name: 'Keeps things cool', text: 'You get hungry more slowly.', mods: { keep: 0.8 } }, earth: { name: 'Good digger', text: 'You find more when you dig and break stone.', mods: { dig: 1.4 } },
  leaf: { name: 'Knows the plants', text: 'You pick more.', mods: { yield: 1.35 } }, magic: { name: 'Odd dreams', text: 'You dream more often.', mods: { dream: 2 } }, sky: { name: 'Eyes above', text: 'Tracks and plants show from further away.', mods: { sight: 1.5 } }, electric: { name: 'Quick nerves', text: 'More time to answer a bite.', mods: { strike: 1.3 } },
  fairy: { name: 'A little luck', text: 'Better fish, better finds.', mods: { luck: 1.25 } }, poison: { name: 'Knows what is good', text: 'It sniffs out the best mushrooms and roots.', mods: { yield: 1.2, dig: 1.2 } }, dark: { name: 'Quiet company', text: 'Animals hear you later.', mods: { noise: 0.7 } }, light: { name: 'Steady light', text: 'The bow lies calmer in your hand.', mods: { sway: 0.75 } },
};

export class Survival {
  constructor(g) {
    this.g = g; this.tool = 'gauntlet'; this.known = new Set(); this.records = {}; this.counts = {}; this.told = {}; this.perk = null; this.perks = null; this.noise = 0; this.needs = new Needs(this); this.bag = new Bag(this); this.hands = new Hands(this); this.saveT = 0;
  }
  get data() { return this.g.data.food; }
  async init() {
    const g = this.g; if (!g.data.food?.goods) g.data.food = { goods: {}, dishes: {}, fish: {}, giants: {}, buffs: {}, tools: {}, forage: [], dreams: [], loot: {}, gift: {}, ways: {}, groups: {}, tastes: {}, ...g.data.food };
    this.bits = new Bits(g); this.ripples = new Ripples(g); this.knack = new Knack(this); this.bow = new Bow(this); this.line = new Fishing(this); this.tracks = new Tracks(this); this.forage = new Forage(this); this.home = new Camp(this); this.kitchen = new Kitchen(this); this.awards = new Awards(this);
    this.bag.init(); this.needs.init(); this.hands.init(); this.line.init(); this.bow.init(); this.tracks.init(); this.forage.init(); this.home.init(); this.kitchen.init(); this.awards.init();
    g.save?.slice?.('survival', () => this.save(), (s) => this.load(s)); g.bus.on('ready', () => this.ready());
    if (g.query?.get('test') === 'survival') { const { Test } = await import('./test.js'); this.test = new Test(this); await this.test.init(); }
  }
  ready() { const h = this.hands; this.home.wake(); if (h.wantTool && h.wantTool !== 'gauntlet' && h.has(h.wantTool)) h.set(h.wantTool, true); this.awards.check('all'); }
  // ---------- what others read
  get food() { return this.needs.food; } set food(v) { this.needs.food = clamp(v, 0, 100); }
  get rest() { return this.needs.rest; } set rest(v) { this.needs.rest = clamp(v, 0, 100); }
  get clock() { return this.needs.clock; } get meals() { return this.needs.meals; } get band() { return this.needs.band; } get wheel() { return this.hands.wheel; } get healing() { return this.mod('heal'); }
  get fishing() { return this.line?.state || IDLE; } get arrow() { return this.bow?.arrow || null; } get bait() { return this.line?.bait || null; } get asleep() { return !!this.home?.asleep; } get campAt() { return this.home?.at || null; } get campPos() { return this.campAt; } get camps() { return this.home?.info || null; } get risk() { return this.home?.risk || null; }
  mod(k) { return this.buffs?.[k] ?? 1; }
  item(id) { return this.bag.item(id); }
  setTool(t) { return this.hands.set(t); } toolLevel(t) { return this.hands.has(t) - 1; } setArrow(id) { this.bow.want = id; } setBait(id) { this.line.want = id; }
  eat(id) { return this.bag.eat(id); }
  canUse(way) { return this.kitchen.canUse(way); } cook(id, o) { return this.kitchen.cook(id, o); }
  camp() { return this.home.call(); } riskAt(pos) { return this.home.riskAt(pos); } sleep(h, o) { return this.home.sleep(h, o); }
  gather(node, who) { return this.forage.fetch(node, who); } nearestNode(pos, r) { return this.forage.nearest(pos, r); } nearestItem(pos, r) { return this.bow.loose(pos, r) || this.forage.loose(pos, r); } nearest(pos, r) { return this.nearestItem(pos, r) || this.nearestNode(pos, r); }
  learn(id) { if (this.known.has(id)) return false; this.known.add(id); return true; }
  // ---------- making things
  afford(cost) { return Object.entries(cost || {}).every(([id, n]) => this.bag.count(id) >= n); }
  pay(cost) { if (!this.afford(cost)) return false; for (const [id, n] of Object.entries(cost)) this.bag.take(id, n); return true; }
  craft(id) { const it = this.item(id); if (!it.make || !this.pay(it.make)) return false; this.bag.give(id, it.get || 1); this.g.audio?.play?.('craft'); this.g.bus.emit('craft', { id, n: it.get || 1 }); this.saveSoon(); return true; }
  upgrade(t) { const L = this.data.tools[t]?.levels, l = this.hands.has(t), n = L?.[l]; if (!l || !n?.make || !this.pay(n.make)) return false; this.hands.level[t] = l + 1; if (this.tool === t) this.hands.build(); this.g.audio?.play?.('forge_done'); this.say(`${n.name}. Much better.`, t); this.g.bus.emit('tool', { tool: this.tool, level: this.hands.has(this.tool), better: t }); this.saveSoon(); return true; }
  // ---------- small helpers for the parts
  say(text, icon, o) { this.g.ui?.toast?.(text, { ...(icon ? { icon } : {}), ...o }); this.lastSaid = text; }
  ask(text, key) { const k = text ? text + key : null; if (k === this.asked) return; this.asked = k; this.g.ui?.prompt?.(text || null, key || 'interact'); }
  key(a) { const m = (this.g.ui?.keys?.map || this.g.input?.map)?.[a]?.[0]; return m ? ({ Mouse0: 'left mouse', Mouse2: 'right mouse', ShiftLeft: 'Shift', ControlLeft: 'Ctrl' }[m] || m.replace(/^Key|^Digit/, '')) : KEY[a] || a; }
  pressed(a) { return this.g.input.hit(a) && !this.g.ui?.current; }
  get canAct() { const g = this.g, p = g.player; return !!p && p.mode !== 'creature' && p.alive !== false && p.controlled !== false && p.canMove !== false && !g.ui?.current && !g.rings?.busy && !g.building?.active && !this.asleep; }
  get busy() { return !!(this.line?.busy || this.asleep || this.kitchen?.open || this.knack?.on || this.forage?.working); }
  region(x, z) { if (this.forceRegion) return this.forceRegion; const r = this.g.world.regionAt?.(x, z); return r?.id || String(r?.name || 'goldgrass').toLowerCase().replace(/[^a-z]/g, ''); }
  bump(k) { const v = this.g.settings?.v; if (v?.reducedMotion || !(k > 0.004)) return; this.g.fx?.shake?.(k * (v?.shake ?? 1), 0.18); }
  count(k, n = 1) { return (this.counts[k] = (this.counts[k] || 0) + n); }
  saveSoon() { this.saveT = 1.2; }
  shot(o) { const c = this.g.player?.cam; if (c) c.shot = o; }
  sit(o) { this.shot(o); }
  // ---------- being quiet
  hear(dt) { const g = this.g, p = g.player; if (!p?.vel) return; const v = Math.hypot(p.vel.x, p.vel.z), rain = /rain|storm/.test(g.world.weather || '') ? 0.6 : 1; let n = p.mode === 'creature' ? 0.55 + v * 0.05 : v < 0.3 ? 0.03 : v < 1.9 ? 0.12 : v < 4.2 ? 0.34 : v < 6 ? 0.62 : 1; if (p.state === 'swim') n = 0.4; if (p.doing) n = Math.max(n, /chop|mine/.test(p.doing.name) ? 1 : 0.2); n = clamp(n * this.mod('noise') * rain); this.noise += (n - this.noise) * Math.min(1, dt * (n > this.noise ? 9 : 2.2)); }
  noticed(pos, keen = 1) { const g = this.g, p = g.player, dx = pos.x - p.pos.x, dz = pos.z - p.pos.z, d = Math.hypot(dx, dz) || 1, w = g.world.wind, wl = w ? Math.hypot(w.x, w.z) : 0, down = wl > 0.05 ? (dx * w.x + dz * w.z) / (d * wl) : 0, low = (p.crouch || 0) > 0.4 ? 0.6 : 1, h = g.world.hour ?? 12, night = h > 20.5 || h < 5 ? 0.6 : 1; const ear = smooth(46 * keen, 6, d) * this.noise * 1.5, eye = smooth(34 * keen * low * night, 7, d) * (0.25 + 0.75 * clamp(this.noise * 1.6)), nose = down > 0.25 ? smooth(40 * keen, 8, d) * (down - 0.25) * 0.9 * clamp(wl) : 0; return clamp(Math.max(ear, eye, nose) + 0.25 * Math.min(ear, eye)); }
  // ---------- every frame
  update(dt) {
    const g = this.g; if (!this.home) return; FLAME.uniforms.uT.value += dt; this.needs.update(dt); this.hands.update(dt); this.hear(dt); this.company(); const I = g.input; if (this.canAct && !g.combat?.inFight && !this.busy) { if (I.hit('tool')) this.hands.next(); else if (I.hit('camp')) this.camp(); }
    this.knack.update(dt); this.bow.update(dt); this.line.update(dt); this.tracks.update(dt); this.forage.update(dt); this.home.update(dt); this.kitchen.update(dt); this.awards.update(dt); this.bits.update(dt); this.ripples.update(dt); this.test?.update(dt); this.still(this.busy); if (this.saveT > 0 && (this.saveT -= dt) <= 0 && !g.combat?.boss) g.save?.write?.();
  }
  /** Feet stay where they are while the hands are busy. */
  still(on) { const p = this.g.player; if (!p || (!on && !this.rooted)) return; this.rooted = on; p.moveScale = on ? 0 : 1; }
  company() { const c = this.g.rings?.companion, k = c && c.alive !== false ? c.cls || c.data?.cls : null; if (k === this.with) return; this.with = k; this.perk = k ? PERK[k] || null : null; this.perks = this.perk?.mods || null; this.needs.calcT = 0; if (this.perk && !this.told['perk_' + k] && this.tool !== 'gauntlet') { this.told['perk_' + k] = true; this.say(`${this.perk.name}. ${this.perk.text}`, 'c-' + k); } }
  save() { return { v: 1, needs: this.needs.save(), bag: this.bag.save(), hands: this.hands.save(), camp: this.home.save(), known: [...this.known], records: this.records, counts: this.counts, told: this.told, arrow: this.bow.want || null, bait: this.line.want || null, feats: this.awards.save(), finds: this.forage.save() }; }
  load(s) { if (!s) return; this.needs.load(s.needs); this.bag.load(s.bag); this.hands.load(s.hands); this.home.load(s.camp); this.known = new Set(s.known || []); this.records = s.records || {}; this.counts = s.counts || {}; this.told = s.told || {}; this.bow.want = s.arrow; this.line.want = s.bait; this.awards.load(s.feats); this.forage.load(s.finds); }
  dispose() { for (const k of ['line', 'bow', 'tracks', 'forage', 'home', 'kitchen', 'hands', 'knack', 'bits', 'ripples']) this[k]?.dispose?.(); }
}
void THREE;
