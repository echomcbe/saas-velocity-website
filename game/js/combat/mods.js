// Trinkets, tempering and recut moves: everything that bends how one ring fights. This file is the list the trinket designer builds on.
//
// WHERE COMBAT LOOKS       actor.mods (a list, used by js/arena and tests) or else rings.mods(uid) -> list.   Each entry is a plain object {type, ...values}; unknown types are ignored, several of one type add up.
//                          ring.temper 0..5 (or actor.temper): +4 % health, attack and defence per step.   ring.recuts {moveId: {fields that replace the old ones}} (or actor.recuts): name, kind, power, cost, cool, range, text ...
// WHEN IT LOOKS AGAIN      after the events 'ring:mods', 'ring:temper', 'ring:recut' {uid}, and whenever a creature steps into the world. Send one of them after rings.attach / detach / temper / recut.
//
// TYPES (k is a share: 0.1 = 10 %. The value after "try" is a fair one for a rare trinket; common about half, legendary about one and a half times)
//  plain numbers   hp {k}  atk {k}  def {k}  speed {k}                                                              try 0.04 .. 0.06, better hang something more interesting on a ring
//  attacks         power {k, kind | role}         one kind of move (KINDS in moves.js: bolt, slam ...) or 'basic', 'held', 'finisher' hits harder          try 0.15
//                  crit {k}  critPower {k}        chance of a critical hit, and its strength                                                               try 0.06 / 0.2
//                  counterPower {k}  punishPower {k}  strikes after a perfect dodge or guard; strikes into an open moment                                 try 0.2 / 0.2
//                  secondElement {cls, k}         basic strikes carry a second class: the better of both counts against the foe, and they build its status try k 0.6
//                  split {n, k}                   shots burst into n shards on a hit, each with k of the power, into the foes near by; a small part of that when there is only one foe                                     try n 2, k 0.25
//                  chain {n, k, range}            ability hits jump on to n more foes; with only one foe there, one small spark comes back to it          try n 2, k 0.35, range 7
//                  pierce {n}  homing {k}  shotSpeed {k}  wide {k}   shots pass through n foes, bend more, fly faster; areas and arcs grow                 try 1 / 0.4 / 0.2 / 0.15
//                  comboWave {power, radius}      the last strike of the combo sends out a ring of force                                                  try power 9, radius 4
//                  chargeFast {k}  chargeHold {}  held attacks and held abilities fill faster; light hits cannot break them                                try 0.25
//                  lifesteal {k}                  part of the damage comes back as life (at most 2.5 % of its life per hit)                                try 0.06
//  status          statusPower {k, cls}  statusLong {k}  reactionPower {k}   build up faster (all, or one class), last longer, stronger reactions between rings   try 0.25 / 0.25 / 0.3
//                  cleanse {k}  resist {cls, k}   bad effects on it end sooner; less damage from one class                                                 try 0.3 / 0.15
//  energy          energyOnHit {n}  cheap {k}  coolRefund {k, on}     on: 'crit' | 'counter' | 'reaction' | 'punish' | 'stagger' | 'faint'; takes that share off all waiting times       try 2 / 0.12 / 0.25
//                  swapFast {k}                   the pause between two swaps gets shorter                                                                 try 0.2
//  moving          dashTrap {power, rest}         a dodge leaves a small trap of its class behind                                                          try power 12, rest 5
//                  dodgeFar {k}  dodgeCheap {k}   longer dodge, less stamina                                                                               try 0.2 / 0.25
//  guarding        guardCounter {power, radius, rest}  a blocked hit is answered with a burst                                                              try power 12, radius 4, rest 3
//                  guardStrong {k}  thorns {k}    the guard lasts longer; half of that share of a close hit goes back to the attacker                                    try 0.25 / 0.15
//                  secondWind {hp, rest}          once per fight a last blow leaves it with this share of its life                                         try hp 0.2
//                  startShield {k}                steps into every fight with a shield worth k of its life                                                 try 0.1
//  conditions      whenLow {k}  whenFull {k}  atNight {k}  atDay {k}  inWater {k}  beside {k}    more attack below 35 % life, above 90 % life, at night, by day, standing in water, while it fights beside you   try 0.12
//  awakened        awakenLonger {k}  awakenSooner {k}    battle stage 4 and 5 last longer; the rings charge faster                                          try 0.25 / 0.2
//  body            trickPower {k}                 the special skill of its body works better                                                              try 0.3
//  answers         onSwap, onPerfectDodge, onPerfectGuard, onReaction, onStagger, onCounter, onCrit, onFaint (its last gift to the next ring), onLow (first time below 35 % life), onWin   {do, rest}
//                  do is one or more of:  heal: share of life   energy: n   shield: share of life   atk: share, spd: share, time: seconds   burst: power, radius   status: cls (put on the foe)   cool: share off all waiting times
//                  for example {type:'onPerfectDodge', do:{energy:12, spd:0.2, time:3}, rest:6}
//
// Everything works for both sides of a team battle: nothing here knows who is steering.
import * as THREE from 'three';
export const MOD_TYPES = ['hp', 'atk', 'def', 'speed', 'power', 'crit', 'critPower', 'counterPower', 'punishPower', 'secondElement', 'split', 'chain', 'pierce', 'homing', 'shotSpeed', 'wide', 'comboWave', 'chargeFast', 'chargeHold', 'lifesteal', 'statusPower', 'statusLong', 'reactionPower', 'cleanse', 'resist', 'energyOnHit', 'cheap', 'coolRefund', 'swapFast', 'dashTrap', 'dodgeFar', 'dodgeCheap', 'guardCounter', 'guardStrong', 'thorns', 'secondWind', 'startShield', 'whenLow', 'whenFull', 'atNight', 'atDay', 'inWater', 'beside', 'awakenLonger', 'awakenSooner', 'trickPower', 'onSwap', 'onPerfectDodge', 'onPerfectGuard', 'onReaction', 'onStagger', 'onCounter', 'onCrit', 'onFaint', 'onLow', 'onWin'];
export const TEMPER = 0.04; // per step, 0..5

const SUMS = { hp: 0.3, atk: 0.3, def: 0.3, speed: 0.25, crit: 0.25, critPower: 0.6, counterPower: 0.6, punishPower: 0.6, homing: 1.5, shotSpeed: 0.6, wide: 0.4, chargeFast: 0.6, lifesteal: 0.15, statusLong: 0.6, reactionPower: 0.8, cleanse: 0.6, cheap: 0.4, swapFast: 0.5, dodgeFar: 0.5, dodgeCheap: 0.6, guardStrong: 0.6, thorns: 0.4, startShield: 0.3, whenLow: 0.35, whenFull: 0.3, atNight: 0.3, atDay: 0.3, inWater: 0.3, beside: 0.5, awakenLonger: 0.8, awakenSooner: 0.8, trickPower: 0.8 }; // the most a few trinkets together may give
/** Turns a list of modifiers into one flat sheet that is quick to read in the middle of a fight. */
export function foldMods(list, temper = 0) {
  const M = { any: false, power: null, cls: null, status: null, resist: null, refund: null, on: null, pierce: 0, energyOnHit: 0, chargeHold: false, second: null, split: null, chain: null, wave: null, dashTrap: null, guardCounter: null, secondWind: null, temper: Math.max(0, Math.min(5, Math.round(temper || 0))) }; for (const k in SUMS) M[k] = 0;
  for (const m of list || []) {
    if (!m || !MOD_TYPES.includes(m.type)) continue; M.any = true; const t = m.type, k = +m.k || 0; if (t in SUMS) { M[t] = Math.min(SUMS[t], M[t] + k); continue; }
    if (t === 'power') { const n = m.role || m.kind || 'all'; (M.power ||= {})[n] = Math.min(0.5, ((M.power || {})[n] || 0) + k); } else if (t === 'statusPower') { const n = m.cls || 'all'; (M.status ||= {})[n] = Math.min(0.8, ((M.status || {})[n] || 0) + k); } else if (t === 'resist') (M.resist ||= {})[m.cls] = Math.min(0.4, ((M.resist || {})[m.cls] || 0) + k); else if (t === 'coolRefund') (M.refund ||= {})[m.on || 'crit'] = Math.min(0.6, ((M.refund || {})[m.on || 'crit'] || 0) + k);
    else if (t === 'pierce') M.pierce += m.n || 1; else if (t === 'energyOnHit') M.energyOnHit += m.n || 0; else if (t === 'chargeHold') M.chargeHold = true; else if (t === 'secondElement') M.second = { cls: m.cls, k: k || 0.6 }; else if (t === 'split') M.split = { n: Math.min(5, (M.split?.n || 0) + (m.n || 2)), k: Math.max(M.split?.k || 0, k || 0.25) }; else if (t === 'chain') M.chain = { n: Math.min(5, (M.chain?.n || 0) + (m.n || 2)), k: Math.max(M.chain?.k || 0, k || 0.35), range: Math.max(M.chain?.range || 0, m.range || 7) };
    else if (t === 'comboWave') M.wave = { power: (M.wave?.power || 0) + (m.power || 9), radius: Math.max(M.wave?.radius || 0, m.radius || 4) }; else if (t === 'dashTrap') M.dashTrap = { power: (M.dashTrap?.power || 0) + (m.power || 12), rest: m.rest || 5 }; else if (t === 'guardCounter') M.guardCounter = { power: (M.guardCounter?.power || 0) + (m.power || 12), radius: m.radius || 4, rest: m.rest || 3 }; else if (t === 'secondWind') M.secondWind = { hp: Math.min(0.5, m.hp || 0.2) };
    else if (t.startsWith('on')) ((M.on ||= {})[t] ||= []).push({ do: m.do || {}, rest: m.rest || 0, last: -99, name: m.name || null });
  }
  return M;
}
export const NO_MODS = foldMods([]);
/** A move after its recut at a ring smith. */
export const recut = (m, recuts) => { const r = m && recuts?.[m.id]; return r ? { ...m, ...r, id: m.id, recut: true } : m; };

/** The parts of combat that read the sheet. Mixed into class Combat. */
export const Mods = {
  /** The sheet of one actor. Always there; people and ordinary animals have an empty one. */
  sheet(a) {
    const T = a.fight, R = this.g.rings, r = a.uid ? R?.get?.(a.uid) : null; let list = a.mods; if (!Array.isArray(list)) { try { list = a.uid && a !== this.g.player ? R?.mods?.(a.uid) : null; } catch (e) { list = null; } } const temper = a.temper ?? r?.temper ?? 0; T.recuts = a.recuts || r?.recuts || null; T.m = Array.isArray(list) && list.length || temper ? foldMods(Array.isArray(list) ? list : [], temper) : NO_MODS; return T.m;
  },
  /** Attack that depends on the moment: life, hour, water, side by side. */
  moment(a, T) { const m = T.m; let k = 1; if (!m.any) return 1; if (m.whenLow && a.hp < a.maxHp * 0.35) k += m.whenLow; if (m.whenFull && a.hp > a.maxHp * 0.9) k += m.whenFull; if (m.atNight || m.atDay) { const h = this.g.world?.hour ?? 12; k += h < 6 || h >= 19.5 ? m.atNight : m.atDay; } if (m.inWater && a.pos.y < (this.g.world?.waterAt?.(a.pos.x, a.pos.z) ?? -1e9)) k += m.inWater; if (m.beside && T.r.polite) k += m.beside; return k; },
  /** Something happened that a trinket may answer. */
  answer(a, name, foe) {
    const T = a?.fight, l = T?.m?.on?.[name]; if (T?.m?.refund) { const k = T.m.refund[REFUND[name]]; if (k) this.refund(a, k); } if (!l || !this.alive(a)) return;
    for (const q of l) { if (this.time - q.last < q.rest) continue; q.last = this.time; this.give(a, q.do, foe, q.name); this.g.bus.emit('trinket', { actor: a, on: name, name: q.name }); }
  },
  give(a, d, foe, name) {
    if (d.heal) this.heal(a, a.maxHp * d.heal); if (d.energy) a.energy = Math.min(a.maxEnergy, a.energy + d.energy); if (d.cool) this.refund(a, d.cool); if (d.shield) this.shield(a, this.clsOf(a), a.maxHp * d.shield, d.time || 6); if (d.atk || d.spd) this.buff(a, this.clsOf(a), { time: d.time || 4, atk: 1 + (d.atk || 0), spd: 1 + (d.spd || 0), quiet: true }); if (d.burst) this.blast(a, a, d.radius || 4, d.burst, this.clsOf(a)); if (d.status && foe && this.alive(foe)) this.addBuild(foe, d.status, d.build || 90, a); if (name) this.number(a, name, 'word');
  },
  refund(a, k) { const c = a.fight.cds; for (const n in c) if (c[n] > 0) c[n] *= 1 - k; },
  /** After a hit landed: sparks that jump on, shards, life and energy that come back. */
  echoHit(from, to, o, n) {
    const T = from.fight, m = T.m; if (!m.any || o.tick || o.mod || n <= 0) return; if (m.awakenSooner && this.g.rings?.formBody !== from && this.g.rings?.charge !== undefined && a0(this, from)) this.g.rings.charge = Math.min(1, this.g.rings.charge + 0.035 * m.awakenSooner); if (m.energyOnHit) from.energy = Math.min(from.maxEnergy, from.energy + m.energyOnHit); if (m.lifesteal) this.heal(from, Math.min(n * m.lifesteal, from.maxHp * 0.025), { quiet: true });
    if (m.chain && !o.basic) { const l = []; for (const b of this.fighters) if (b !== to && !this.same(b, from) && this.alive(b) && Math.hypot(b.pos.x - to.pos.x, b.pos.z - to.pos.z) < m.chain.range) l.push(b); if (!l.length) this.later(0.18, () => { if (this.alive(to) && this.alive(from)) this.hit(from, to, { power: o.power * m.chain.k * ALONE, cls: o.cls, kind: 'chain', stag: 2, kb: 0, mod: true, noReact: true, build: 0, name: 'Spark' }); }); else for (let i = 0; i < Math.min(m.chain.n, l.length); i++) this.later(0.1 + i * 0.08, () => { if (!this.alive(l[i]) || !this.alive(from)) return; this.g.fx?.beam?.(this.chest(to, V0()), this.chest(l[i], V0()), { cls: o.cls, width: 0.25, time: 0.2 }); this.hit(from, l[i], { power: o.power * m.chain.k, cls: o.cls, kind: 'chain', stag: 3, kb: 1, mod: true, at: to.pos, name: 'Spark' }); }); }
    if (m.split && o.proj && !o.basic) { const l = []; for (const b of this.fighters) if (b !== to && !this.same(b, from) && this.alive(b) && Math.hypot(b.pos.x - to.pos.x, b.pos.z - to.pos.z) < 7) l.push(b); for (let i = 0; i < m.split.n; i++) this.later(0.12 + i * 0.07, () => { const b = l[i] || to; if (!this.alive(b) || !this.alive(from)) return; this.g.fx?.burst?.(this.chest(b, V0()), { cls: o.cls, size: 0.6, power: 0.4 }); this.hit(from, b, { power: o.power * m.split.k * (b === to ? ALONE : 1), cls: o.cls, kind: 'split', stag: 2, kb: 0, mod: true, noReact: b === to, build: b === to ? 0 : undefined, at: to.pos, name: 'Shard' }); }); }
  },
};
const ALONE = 0.13; // sparks and shards are made for groups: with one foe only, a small part of them comes back to it
const a0 = (C, a) => a === C.g.player.body || a === C.g.rings?.companion;
const REFUND = { onCrit: 'crit', onCounter: 'counter', onReaction: 'reaction', onPunish: 'punish', onStagger: 'stagger', onWin: 'faint' };
const pool = Array.from({ length: 6 }, () => new THREE.Vector3()); let at = 0; const V0 = () => pool[at = (at + 1) % 6];
