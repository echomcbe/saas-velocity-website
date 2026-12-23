// Everything a fighter can do, as data plus a few small functions: numbers and level scaling, class effects, basic combos per body, and the 18 move kinds.
// An action runs wind-up (readable, tracks the target, then locks) -> active (hits) -> recovery (open to punishment). combat.js drives the clock and the hit rules.
import { clamp, angDiff } from '../util.js';

// ---------- numbers ----------
export const growth = (L) => Math.pow(1.035, (L || 1) - 1);
const STAGE_HP = [0.7, 0.74, 0.87, 1, 1.18, 1.35], STAGE_ATK = [0.7, 0.8, 0.9, 1, 1.3, 1.6];
export const TUNE = { // the balance sheet: change the feel of the whole game here
  hp: { own: 1.25, wild: 9.6, boss: 27 }, // times the dex hp value
  dmg: { human: 1.45, worn: 0.98, companion: 0.36, wild: 0.62, boss: 0.74 },
  shield: { human: 1, worn: 1.15, companion: 1.15, wild: 2.2, boss: 4 }, heal: { human: 1, worn: 1.1, companion: 1.1, wild: 1.7, boss: 3 }, // support power is worth more on bodies with far more life
  strong: 1.6, weak: 0.5, humanSoft: 0.45, // the ring blades only carry part of a class advantage
  crit: 1.6, counter: 1.7, staggered: 1.45, guard: 0.22, mercy: 0.55,
};
export function statsFor(d, level = 1, stage = 3, role = 'own') {
  const s = d?.stats || { hp: 110, atk: 26, def: 15, spd: 7 }, g = growth(level), base = role === 'boss' ? 70 + s.hp * 0.42 : 34 + s.hp * 0.7;
  return { maxHp: Math.max(1, Math.round(base * TUNE.hp[role] * g * (STAGE_HP[stage] || 1))), atk: (1 + (clamp(s.atk, 10, 60) - 26) * 0.015) * g * (STAGE_ATK[stage] || 1), def: 1 + (clamp(s.def, 5, 34) - 14) * 0.02, spd: clamp(s.spd, 3, 15), help: g * (STAGE_ATK[stage] || 1) }; // help = what one point of shield or healing power is worth: it grows exactly like damage
}
export const humanStats = (level = 1) => ({ maxHp: Math.round(120 * growth(level)), atk: growth(level), def: 0.96, spd: 7, help: growth(level) });

// ---------- what each class leaves behind ----------
// need = how much build-up before it triggers, time in seconds. The effects themselves are applied in combat.js.
export const STATUS = {
  fire: { name: 'burn', word: 'Burning', need: 70, time: 4.5 }, water: { name: 'soak', word: 'Soaked', need: 60, time: 7 }, ice: { name: 'chill', word: 'Chilled', need: 42, time: 5 }, earth: { name: 'crush', word: 'Crushed', need: 70, time: 5 },
  leaf: { name: 'root', word: 'Rooted', need: 78, time: 1.9 }, magic: { name: 'hex', word: 'Hexed', need: 70, time: 6 }, sky: { name: 'lift', word: 'Lifted', need: 74, time: 0.95 }, electric: { name: 'shock', word: 'Shocked', need: 66, time: 4 },
  fairy: { name: 'charm', word: 'Charmed', need: 72, time: 4.5 }, poison: { name: 'venom', word: 'Venom', need: 50, time: 8 }, dark: { name: 'shade', word: 'Shaded', need: 66, time: 6 }, light: { name: 'dazzle', word: 'Dazzled', need: 72, time: 3 },
  freeze: { name: 'freeze', word: 'Frozen', time: 1.7 },
};
export const STATUS_CLASS = Object.fromEntries(Object.entries(STATUS).map(([c, s]) => [s.name, c === 'freeze' ? 'ice' : c]));

// ---------- basic combos ----------
// w wind-up, a active, r recovery, p power, ang half angle, len reach past the body, go lunge distance, stag stagger, kb knock-back, ring = circle hit of that radius
const S = (anim, w, a, r, p, ang, len, go, stag, kb, more) => ({ anim, w, a, r, p, ang, len, go, stag, kb, ...more });
const COMBO = {
  claws: [S('slash', 0.15, 0.08, 0.2, 8, 1.15, 2.1, 2.0, 5, 2, { side: 1 }), S('slash', 0.13, 0.08, 0.2, 8, 1.15, 2.1, 1.6, 5, 2, { side: -1 }), S('bite', 0.25, 0.1, 0.34, 17, 0.9, 2.5, 3.4, 13, 7, { heavy: true })],
  hooves: [S('charge', 0.17, 0.09, 0.2, 9, 0.9, 2.2, 2.6, 6, 3), S('slash', 0.17, 0.09, 0.22, 9, 1.2, 2.2, 1.4, 6, 3, { side: -1 }), S('slam', 0.32, 0.1, 0.36, 19, 1, 2.4, 1.6, 15, 6, { heavy: true, ring: 2.9 })],
  mass: [S('slash', 0.24, 0.1, 0.26, 12, 1.3, 2.3, 1.6, 8, 4, { side: 1 }), S('tail', 0.26, 0.12, 0.28, 13, 2.1, 2.7, 0.8, 9, 6), S('slam', 0.42, 0.12, 0.44, 27, 1.2, 2.4, 1.4, 20, 8, { heavy: true, ring: 3.6 })],
  wings: [S('slash', 0.15, 0.08, 0.2, 8, 1.1, 2.2, 3.0, 5, 2, { side: 1 }), S('bite', 0.15, 0.08, 0.2, 9, 0.9, 2.3, 2.4, 5, 2), S('special', 0.28, 0.12, 0.34, 16, 0.8, 5.0, -1.4, 12, 11, { heavy: true, gust: true })],
  tide: [S('bite', 0.18, 0.09, 0.2, 9, 0.9, 2.3, 2.6, 5, 2), S('tail', 0.2, 0.1, 0.24, 10, 2.3, 2.7, 0.8, 7, 5), S('slam', 0.32, 0.12, 0.38, 20, 1.3, 2.2, 1.8, 14, 7, { heavy: true, ring: 3.1 })],
  arms: [S('slash', 0.13, 0.08, 0.16, 6, 1.2, 2.9, 1.4, 4, 1, { side: 1 }), S('slash', 0.11, 0.08, 0.16, 6, 1.2, 2.9, 1.0, 4, 1, { side: -1 }), S('slash', 0.11, 0.08, 0.18, 7, 1.2, 2.9, 1.0, 4, 1, { side: 1 }), S('tail', 0.26, 0.14, 0.34, 15, 3.1, 2.9, 0.4, 13, 7, { heavy: true })],
  drift: [S('cast', 0.18, 0.06, 0.2, 7, 0.6, 9, 0, 4, 1, { shot: true }), S('cast', 0.16, 0.06, 0.2, 7, 0.6, 9, 0, 4, 1, { shot: true }), S('special', 0.3, 0.12, 0.34, 17, 3.1, 1.2, 0, 13, 8, { heavy: true, ring: 3.6 })],
};
const PLAN = { winged: 'claws', biped: 'claws', raptor: 'wings', snail: 'mass', lizard: 'tide', quad: 'hooves', crab: 'mass', wader: 'wings', crawler: 'mass', whale: 'tide', squid: 'arms', seal: 'tide', fish: 'tide', ray: 'tide', bird: 'wings', eel: 'tide', cat: 'claws', brute: 'mass', weasel: 'claws', jelly: 'drift', spirit: 'drift', hoof: 'hooves', turtle: 'mass', hopper: 'hooves', knuckle: 'mass', airfish: 'tide', insect: 'wings', float: 'drift', frog: 'tide' };
export function comboFor(creature) {
  const d = creature?.data || creature || {}, plan = creature?.plan || creature?.nature?.plan || d.plan; if (COMBO[PLAN[plan]]) return COMBO[PLAN[plan]];
  return COMBO[d.lives === 'air' ? 'wings' : d.lives === 'water' ? 'tide' : (d.stats?.def > 15 || d.size > 1.2) ? 'mass' : 'claws'];
}
// The gauntlet: blades of ring light. Two quick throws that curve in from the sides, then a crossing pair. Hold to charge the great ring.
export const HUMAN = [
  { anim: 'slash', w: 0.12, a: 0.05, r: 0.2, p: 7.5, stag: 5, kb: 1.5, side: 1, name: 'Ring Blade' }, { anim: 'slash', w: 0.1, a: 0.05, r: 0.2, p: 7.5, stag: 5, kb: 1.5, side: -1, name: 'Ring Blade' }, { anim: 'cast', w: 0.22, a: 0.06, r: 0.34, p: 8.5, stag: 7, kb: 4, side: 0, pair: true, heavy: true, name: 'Crossing Blades' },
];
export const GREAT_RING = { id: 'human_great', name: 'Great Ring', kind: 'bolt', power: 27, cost: 0, cool: 0, range: 26, stage: 1 };

// ---------- which four abilities ----------
export function loadoutFor(d, stage = 3, chosen = null) {
  const all = (d?.moves || []).filter((m) => (m.stage || 1) <= stage); if (Array.isArray(chosen) && chosen.length) { const c = chosen.map((id) => all.find((m) => m.id === id)).filter(Boolean); if (c.length) return c.slice(0, 4); }
  let l = all.filter((m) => m.cost > 0); if (!l.length) l = all.slice(1); if (l.length <= 4) return l.length ? l : all.slice(0, 4);
  const cut = [...l].sort((a, b) => worth(a) - worth(b)); while (l.length > 4) { const x = cut.shift(); l = l.filter((m) => m !== x); } return l;
}
const worth = (m) => (m.power > 0 ? m.power : 22) + (m.stage || 1) * 3; // moves that do no harm (shields, heals, buffs, leaf steps) count as much as a middling attack

// ---------- the 18 kinds ----------
// wind/act/rec in seconds. near..far = where a fighting brain wants to stand to use it. lock = part of the wind-up that still turns with the target. hold = other systems keep the actor in place.
const reach = (A, base) => base + A.radius * 0.9;
const LINE = (len, wide) => ({ shape: 'line', length: len, radius: wide }), CONE = (r, ang) => ({ shape: 'cone', radius: r, angle: ang * 2 }), DISC = (r, fwd = 0) => ({ shape: 'circle', radius: r, fwd });
export const KINDS = {
  bite: { anim: 'bite', wind: 0.24, act: 0.12, rec: 0.32, role: 'melee', near: 0, far: 3.6, lock: 0.7, stag: 11, kb: 5, lunge: 3.2,
    tele: (A) => CONE(reach(A, 2.4) + 1.6, 0.75), fire(C, A) { C.arc(A, { r: reach(A, 2.4), half: 0.95, power: A.move.power }); } },
  slash: { anim: 'slash', wind: 0.24, act: 0.34, rec: 0.32, role: 'melee', near: 0, far: 3.8, lock: 0.7, stag: 8, kb: 3, lunge: 2.6,
    tele: (A) => CONE(reach(A, 3) + 1.2, 1.25), fire(C, A) { A.next = 0.2; A.n = 0; C.arc(A, { r: reach(A, 3), half: 1.35, power: A.move.power * 0.5, side: 1 }); }, tick(C, A) { if (A.n === 0 && A.at >= A.next) { A.n = 1; A.hits.clear(); C.play(A.actor, 'slash'); C.look('slash', A, { side: -1, second: true }); C.arc(A, { r: reach(A, 3), half: 1.35, power: A.move.power * 0.62, side: -1, kb: 7 }); } } },
  slam: { anim: 'slam', wind: 0.55, act: 0.14, rec: 0.5, role: 'melee', near: 0, far: 5, lock: 0.6, stag: 26, kb: 9, lunge: 3.4, leap: 5.2, heavy: true,
    R: (A) => clamp(2.6 + (A.move.range || 4) * 0.22, 3, 5.4) * (A.big ? 1.5 : 1) + A.radius * 0.5, tele: (A) => DISC(A.K.R(A), 1.6 + A.radius * 0.6), fire(C, A) { const p = C.ahead(A, 1.6 + A.radius * 0.6); C.circle(A, p, A.K.R(A), { power: A.move.power, ground: true }); C.crack(A, p, A.K.R(A)); } },
  charge: { anim: 'charge', wind: 0.45, act: 0.6, rec: 0.5, role: 'close', near: 5, far: 15, lock: 0.75, stag: 18, kb: 11, heavy: true, moving: true,
    len: (A) => clamp(A.move.range || 12, 8, 18) * (A.role === 'human' ? 0.7 : 1), tele: (A) => LINE(A.K.len(A), 1 + A.radius), begin(C, A) { A.act = A.K.len(A) / 21; }, fire(C, A) { A.speed = 21; A.trail = C.trail(A.actor, A.cls, 1 + A.radius, A.act + 0.15); },
    tick(C, A, dt) { const wall = C.drive(A.actor, A.dir, A.speed * dt); C.touch(A, 0.9 + A.radius, { power: A.move.power }); if (wall && A.at > 0.08) { A.act = A.at; A.rec += 0.9; C.bonk(A.actor); } }, end(C, A) { A.trail?.(); } },
  bolt: { anim: 'cast', wind: 0.3, act: 0.06, rec: 0.32, role: 'far', near: 5, far: 24, lock: 0.95, stag: 9, kb: 5, tele: (A) => LINE(Math.min(A.move.range || 24, 26), 0.55), soft: true,
    fire(C, A) { C.shoot(A, { power: A.move.power, speed: A.wild ? 19 : 30, r: 0.5, home: A.wild ? 0.9 : 3.2, size: 1, look: 'bolt' }); } },
  volley: { anim: 'cast', wind: 0.36, act: 0.62, rec: 0.36, role: 'far', near: 4, far: 20, lock: 0.8, stag: 4, kb: 2, tele: (A) => CONE(Math.min(A.move.range || 18, 20), 0.42), soft: true,
    fire(C, A) { A.n = 0; }, tick(C, A) { const N = A.big ? 11 : 5, m = (N - 1) / 2; while (A.n < N && A.at >= A.n * 0.65 / N) { const k = A.n++ - m; A.off = k * (A.big ? 0.09 : 0.15) * (A.n % 2 ? 1 : -1); C.shoot(A, { power: A.move.power / (N * 0.84), speed: A.wild ? 18 : 27, r: 0.42, home: A.wild ? 0.5 : 3.4, size: 0.6, look: 'shard', spread: A.off, light: true }); } } },
  beam: { anim: 'cast', wind: 0.6, act: 1.15, rec: 0.42, role: 'far', near: 4, far: 18, lock: 0.8, stag: 3, kb: 0.8, tele: (A) => LINE(A.K.len(A), 0.8), len: (A) => clamp(A.move.range || 16, 10, 24),
    fire(C, A) { A.next = 0; }, tick(C, A, dt) { C.turn(A, (A.wild ? 0.75 : 2.6) * dt); if (A.at >= A.next) { A.next += 0.16; A.hits.clear(); C.line(A, A.K.len(A), 0.75 + A.radius * 0.2, { power: A.move.power / 5.6, tick: true, beam: true }); } } },
  wave: { anim: 'slam', wind: 0.5, act: 0.12, rec: 0.42, role: 'mid', near: 2, far: 13, lock: 0.8, stag: 15, kb: 9, half: 0.68, heavy: true, tele: (A) => CONE(clamp(A.move.range || 14, 8, 20), 0.68),
    fire(C, A) { C.front(A, { range: clamp(A.move.range || 14, 8, 20), half: 0.68, speed: A.wild ? 13 : 19, power: A.move.power }); } },
  rain: { anim: 'roar', wind: 0.6, act: 0.5, rec: 0.4, role: 'far', near: 3, far: 22, lock: 1, stag: 8, kb: 4, soft: true,
    fire(C, A) { C.rain(A, { n: A.big ? 14 : 7, gap: A.big ? 0.13 : 0.2, delay: A.wild ? 0.95 : 0.5, r: 1.9 + A.radius * 0.15, power: A.move.power / (A.big ? 3.6 : 2.6) }); } },
  burst: { anim: 'special', wind: 0.62, act: 0.14, rec: 0.55, role: 'melee', near: 0, far: 5, lock: 0, stag: 22, kb: 13, heavy: true, R: (A) => clamp(A.move.range || 7, 4.5, 15) * 0.8 + A.radius * 0.6, tele: (A) => DISC(A.K.R(A)),
    fire(C, A) { C.circle(A, A.actor.pos, A.K.R(A), { power: A.move.power, ground: true, tall: 3 }); } },
  trap: { anim: 'cast', wind: 0.36, act: 0.06, rec: 0.3, role: 'any', near: 3, far: 14, lock: 1, stag: 12, kb: 1, soft: true, fire(C, A) { C.trap(A, { n: A.big ? 5 : 3, r: 1.7, power: (A.move.power ?? 24) * 0.75, life: 14 }); } },
  pool: { anim: 'cast', wind: 0.42, act: 0.06, rec: 0.32, role: 'any', near: 2, far: 16, lock: 1, stag: 2, kb: 0, soft: true, fire(C, A) { C.pool(A, { r: clamp((A.move.range || 8) * 0.3, 3, 4.6) * (A.big ? 1.6 : 1), life: 6.5, power: (A.move.power ?? 24) / 6 }); } },
  shield: { anim: 'guard', wind: 0.16, act: 0.06, rec: 0.2, role: 'self', near: 0, far: 99, lock: 1, stag: 0, kb: 0, fire(C, A) { C.shield(A.actor, A.cls, A.move.power * C.help(A.actor, 'shield'), 7); if (A.move.range > 0) C.share(A, (b) => C.shield(b, A.cls, A.move.power * 0.5 * C.help(A.actor, 'shield'), 7)); } },
  heal: { anim: 'happy', wind: 0.4, act: 1.2, rec: 0.25, role: 'self', near: 0, far: 99, lock: 1, stag: 0, kb: 0, fire(C, A) { A.next = 0; A.n = 0; }, tick(C, A) { while (A.n < 4 && A.at >= A.next) { A.n++; A.next += 0.32; C.mend(A, A.move.power / 4 * C.help(A.actor, 'heal')); } } },
  buff: { anim: 'roar', wind: 0.35, act: 0.06, rec: 0.4, role: 'self', near: 0, far: 99, lock: 1, stag: 0, kb: 0, fire(C, A) { const o = { atk: 1.28, spd: 1.18, time: 10 }; C.buff(A.actor, A.cls, o); if (A.move.range > 0) C.share(A, (b) => C.buff(b, A.cls, { ...o, atk: 1.16 })); } },
  dash: { anim: 'dodge', wind: 0.14, act: 0.24, rec: 0.24, role: 'close', near: 3, far: 11, lock: 0.9, stag: 9, kb: 3, moving: true, len: (A) => clamp(A.move.range || 8, 5, 13), tele: (A) => LINE(A.K.len(A), 0.8 + A.radius),
    begin(C, A) { if (!(A.move.power > 0)) { A.blink = true; A.act = 0.16; } }, // power 0 = a step through leaves, light or shadow: no harm, very fast, cannot be hit
    fire(C, A) { A.f.iT = Math.max(A.f.iT, A.blink ? 0.42 : 0.3); if (A.blink) C.blink(A, true); A.trail = C.trail(A.actor, A.cls, 0.9 + A.radius, 0.4); }, tick(C, A, dt) { C.drive(A.actor, A.dir, A.K.len(A) / A.act * dt); if (A.blink) C.unseen(A.actor, true); else C.touch(A, 0.8 + A.radius, { power: A.move.power }); }, end(C, A) { A.trail?.(); if (A.blink) C.blink(A, false); C.faceTarget(A); } },
  grab: { anim: 'bite', wind: 0.46, act: 0.24, rec: 0.6, role: 'melee', near: 0, far: 5, lock: 0.75, stag: 16, kb: 13, lunge: 4.4, hard: true, tele: (A) => LINE(reach(A, 5), 0.9 + A.radius * 0.7),
    fire() {}, tick(C, A, dt) { if (A.held) return; C.drive(A.actor, A.dir, 15 * dt, A.target); C.seize(A, reach(A, 1.7)); } },
  summon: { anim: 'roar', wind: 0.5, act: 0.06, rec: 0.32, role: 'far', near: 2, far: 20, lock: 1, stag: 5, kb: 2, soft: true, fire(C, A) { C.summon(A, { n: A.big ? 8 : 4, power: A.move.power / (A.big ? 6.8 : 3.4) }); } },
};
export const kindOf = (m) => KINDS[m?.kind] || KINDS.bolt;

// Is a flat point inside a warned shape? Used by helpers, by enemies and by the test player to step out of the way.
export function inside(d, x, z, pad = 0) {
  if (d.wave || d.ripple) return false; if (d.safe) for (const s of d.safe) if (Math.hypot(x - s.x, z - s.z) < s.r - pad * 0.5) return false;
  const dx = x - d.x, dz = z - d.z, r = Math.hypot(dx, dz); if (d.shape === 'circle') return r < d.radius + pad;
  if (d.shape === 'cone') return r < d.radius + pad && (Math.abs(angDiff(d.yaw, Math.atan2(dx, dz))) < d.angle / 2 + pad / Math.max(1, r));
  const s = Math.sin(d.yaw), c = Math.cos(d.yaw), f = dx * s + dz * c, q = Math.abs(dx * c - dz * s); return f > -pad && f < d.length + pad && q < d.radius + pad;
}

