// Hunger and rest: gentle, readable, never deadly. Good care gives real bonuses; meals give one named effect at a time (one dish and one drink).
// Everything ends up in `survival.buffs`, a plain object of multipliers (hp, stamina, speed, heal, energy, learn, attack, attack_fire, bond, noise, sway, line, luck, bite, sight, keep, dream).
import { clamp, smooth } from '../util.js';

const DAY_FOOD = 72, DAY_REST = 4.3; // food used in one day, rest used in one hour
const SAY = [['food', 45, ['Your stomach asks a polite question.', 'You think about bread. For quite a while.']], ['food', 20, ['Your stomach stops being polite. Something from your bag would help.', 'You are hungry. Nothing bad will happen, but everything is a bit heavier.']], ['rest', 40, ['You yawn. A bird yawns back.', 'You read the same signpost twice.']], ['rest', 18, ['Your feet file a complaint. A camp or a bed would do.', 'You are very tired. Press camp anywhere safe and lie down.']]];

export class Needs {
  constructor(S) { this.S = S; this.g = S.g; this.food = 82; this.rest = 92; this.clock = 0; this.meals = []; this.told = {}; this.quietT = 20; this.calcT = 0; this.sum = 0; S.buffs = { stamina: 1, speed: 1 }; }
  init() { const R = this.g.rings, S = this.S; for (const [fn, mod, at] of [['gainXp', 'learn', 1], ['bondUp', 'bond', 1]]) { const f = R?.[fn]; if (typeof f !== 'function' || f.sv) continue; const w = (...a) => { if (a[at] > 0) a[at] *= S.mod(mod); if (fn === 'gainXp') a[at] = Math.round(a[at]); return f.apply(R, a); }; w.sv = true; R[fn] = w; } this.recount(); }
  get band() { const f = this.food, r = this.rest; return { food: f >= 75 ? 'full' : f >= 45 ? 'fine' : f >= 20 ? 'peckish' : 'hungry', rest: r >= 75 ? 'fresh' : r >= 40 ? 'fine' : r >= 18 ? 'tired' : 'worn out' }; }
  // ---------- time
  update(dt) {
    const g = this.g, h = g.world?.hour ?? 0; let dh = h - (this.h0 ?? h); if (dh < -12) dh += 24; this.h0 = h; if (dh < 0 || dh > 0.2) dh = 0; if (!('hour' in (g.world || {})) || g.world.hour === this.still) dh = dt / 60; this.still = h; this.clock += dh; const keep = this.S.mod('keep'), p = g.player, busy = g.combat?.inFight || p?.sprinting ? 1.35 : 1;
    if (dh > 0 && !this.S.asleep) { this.food = clamp(this.food - DAY_FOOD / 24 * dh * keep * (busy > 1 ? 1.2 : 1), 0, 100); this.rest = clamp(this.S.home?.sitting ? Math.min(72, Math.max(this.rest, this.rest + 7 * dh)) : this.rest - DAY_REST * dh * keep * busy, 0, 100); }
    for (let i = this.meals.length - 1; i >= 0; i--) { const m = this.meals[i]; m.left -= dt; if (m.left <= 0) { this.meals.splice(i, 1); this.recount(); this.g.bus.emit('buff:end', { id: m.id }); } }
    if ((this.calcT -= dt) < 0) { this.calcT = 0.5; this.recount(); this.speak(); g.bus.emit('food', { value: this.food }); g.bus.emit('rest', { value: this.rest }); } this.quietT -= dt; this.bridge(dt);
  }
  pass(hours, cost = 2.5) { this.clock += hours; this.food = clamp(this.food - hours * cost, Math.min(this.food, 12), 100); for (const m of this.meals) if (!m.keep) m.left -= hours * 20; this.h0 = this.g.world?.hour; } // asleep you need less, and you never wake up starving
  feed(n) { this.food = clamp(this.food + n, 0, 100); this.told.food45 = this.told.food20 = this.food < 20; this.calcT = 0; }
  relax(n, cap = 100) { this.rest = clamp(Math.max(this.rest, Math.min(cap, this.rest + n)), 0, 100); this.calcT = 0; }
  // ---------- meals
  buff(id, mins, power = 1, o = {}) { const d = this.S.data.buffs[id]; if (!d) return null; const slot = o.slot || 'dish', m = { id, slot, name: d.name, text: d.text, cls: d.cls || null, power, left: mins * 60, total: mins * 60, mods: d.mods, from: o.from || '', keep: !!o.keep }, i = this.meals.findIndex((q) => q.slot === slot); if (i >= 0) this.meals.splice(i, 1); this.meals.push(m); this.recount(); this.g.bus.emit('buff', { id, name: d.name, text: d.text, time: m.left, from: m.from }); return m; }
  recount() {
    const o = {}, add = (mods, p) => { for (const k in mods) { const v = mods[k]; o[k] = (o[k] ?? 1) * (v >= 1 ? 1 + (v - 1) * p : 1 / (1 + (1 / v - 1) * p)); } }, f = this.food, r = this.rest;
    o.hp = 1 + 0.1 * smooth(45, 80, Math.min(f, r)) - 0.08 * smooth(20, 4, f); o.energy = 1 + 0.12 * smooth(45, 80, r) - 0.1 * smooth(20, 4, r); o.heal = 1 - 0.35 * smooth(22, 5, f); this.good = f >= 75 && r >= 75; if (this.good) add(this.S.data.buffs.good_shape?.mods, 1); for (const m of this.meals) add(m.mods, m.power);
    const P = this.S.perks; if (P) add(P, 1); o.stamina ??= 1; o.speed ??= 1; const b = this.S.buffs; for (const k in b) if (!(k in o)) delete b[k]; Object.assign(b, o);
  }
  speak() { // one friendly line on the way down, never in a fight, never twice
    const g = this.g; for (const [k, at, words] of SAY) { const key = k + at, v = this[k]; if (v > at + 8) this.told[key] = false; else if (v < at && !this.told[key] && this.quietT < 0 && !g.combat?.inFight && !g.ui?.current && !this.S.busy && g.player?.controlled !== false) { this.told[key] = true; this.quietT = 75; this.S.say(words[Math.floor(this.clock * 7) % words.length], k === 'food' ? 'food' : 'rest'); return; } }
  }
  // ---------- carries the numbers to the systems that do not ask for them
  bridge(dt) {
    const p = this.g.player, S = this.S; if (!p) return; const b = p.mode === 'creature' && p.body ? p.body : p, F = b.fight;
    if (b === p && p.maxHp > 0) { if (p.maxHp !== this.setHp) this.baseHp = p.maxHp; const w = Math.round(this.baseHp * S.mod('hp')); if (w !== p.maxHp) { const k = p.hp / p.maxHp; p.maxHp = w; p.hp = p.alive === false ? p.hp : Math.max(1, Math.min(w, Math.round(w * k * 10) / 10)); } this.setHp = p.maxHp; }
    if (F) { if (F !== this.F || F.atk !== this.setAtk) this.baseAtk = F.atk; const k = S.mod('attack') * (b.cls ? S.mod('attack_' + b.cls) : 1); F.atk = this.baseAtk * k; this.F = F; this.setAtk = F.atk; } const calm = !this.g.combat?.inFight, e = S.mod('energy') - 1; if (e > 0 && b.energy < (b.maxEnergy || 100)) b.energy = Math.min(b.maxEnergy || 100, b.energy + e * (calm ? 14 : 6) * dt);
  }
  save() { return { food: +this.food.toFixed(1), rest: +this.rest.toFixed(1), clock: +this.clock.toFixed(2), meals: this.meals.map((m) => [m.id, m.slot, Math.round(m.left), Math.round(m.total), +m.power.toFixed(2), m.from, m.keep ? 1 : 0]) }; }
  load(s) { if (!s) return; this.food = clamp(s.food ?? 82, 0, 100); this.rest = clamp(s.rest ?? 92, 0, 100); this.clock = s.clock || 0; this.meals = (s.meals || []).filter((m) => this.S.data.buffs[m[0]]).map(([id, slot, left, total, power, from, keep]) => { const d = this.S.data.buffs[id]; return { id, slot, name: d.name, text: d.text, cls: d.cls || null, power, left, total, mods: d.mods, from, keep: !!keep }; }); this.recount(); }
}
