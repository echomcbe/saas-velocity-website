// Body arts: what every creature can do besides its six moves. Three things for each body:
//   the held attack (hold the attack key, let go): one strong signature strike per fighting style,   the drop (attack in the air),   and one trick per kind of animal that rewards playing it the way that animal would fight.
// trickOf(creature) -> {id, name, text} for menus. Event 'trick {actor, name}' when it works.
import { clamp, angDiff } from '../util.js';
import { styleOf, planOf, reach } from './moves.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const TRICK = {
  winged: ['dive', 'Folded Wings', 'Attack in the air to drop like a stone. The higher you start, the harder you land.'], raptor: ['dive', 'Talon Drop', 'Attack in the air to strike straight down. The higher you start, the harder it hits.'], hopper: ['dive', 'Spring Kick', 'Jump, then attack: you land with both feet, and harder from higher up.'], whale: ['dive', 'Breach', 'Jump, then attack: the whole weight comes down and shakes the ground.'],
  bird: ['through', 'Feather Cut', 'Dodge straight through an enemy to cut it. You can dodge again at once.'], fish: ['through', 'Slipstream', 'Dodge straight through an enemy to cut it. You can dodge again at once.'], ray: ['through', 'Blade Glide', 'Glide straight through an enemy with a dodge to cut it, then dodge again.'], airfish: ['through', 'Cloud Slip', 'Slip straight through an enemy with a dodge to cut it, then dodge again.'],
  biped: ['step', 'Cross Step', 'Attack right after a dodge: the first strike lands twice.'], lizard: ['step', 'Side Winder', 'Attack right after a dodge: the first strike lands twice.'], seal: ['step', 'Belly Slide', 'Attack right after a dodge: you slide in and hit twice.'],
  quad: ['run', 'Full Gallop', 'Keep running to build up speed. The next hit takes all of it.'], hoof: ['run', 'Thunder Hooves', 'Keep running to build up speed. The next hit takes all of it.'],
  cat: ['behind', 'Soft Paws', 'Strikes from behind always hurt much more.'], insect: ['behind', 'Blind Side', 'Strikes from behind always hurt much more.'],
  weasel: ['flow', 'Quicksilver', 'Every hit you land without being hit makes you faster and stronger.'], squid: ['beat', 'Eight Beats', 'Press attack just as a strike lands. On the beat, every hit grows.'], eel: ['beat', 'Coil Rhythm', 'Press attack just as a strike lands. On the beat, every hit grows.'],
  brute: ['fury', 'Old Anger', 'Every blow you take makes your next ones heavier. It fades when you rest.'], knuckle: ['fury', 'Chest Drum', 'Every blow you take makes your next ones heavier. It fades when you rest.'],
  snail: ['riposte', 'Shell Bell', 'A perfect guard is easier for you, and it rings out and hits everyone close.'], turtle: ['riposte', 'Mirror Shell', 'A perfect guard is easier for you, and it throws the blow back around you.'], crab: ['riposte', 'Pincer Reply', 'A perfect guard is easier for you, and your claws answer at once.'],
  crawler: ['still', 'Ambush', 'Stand still for a moment. Your next strike is far stronger.'], wader: ['still', 'Patient Spear', 'Stand still for a moment. Your next strike is far stronger.'], frog: ['still', 'Long Wait', 'Stand still for a moment. Your next strike is far stronger.'],
  jelly: ['echo', 'Drifting Echo', 'After a perfect dodge or guard, your next move strikes a second time.'], spirit: ['echo', 'Second Self', 'After a perfect dodge or guard, your next move strikes a second time.'], float: ['echo', 'Soft Echo', 'After a perfect dodge or guard, your next move strikes a second time.'],
};
const BYSTYLE = { claws: 'cat', hooves: 'quad', mass: 'brute', wings: 'bird', tide: 'fish', arms: 'squid', drift: 'spirit' };
const cache = new Map();
export function trickOf(c) { const p = planOf(c), k = TRICK[p] ? p : BYSTYLE[styleOf(c)]; if (!cache.has(k)) { const t = TRICK[k]; cache.set(k, { id: t[0], name: t[1], text: t[2] }); } return cache.get(k); }

// Held attacks. They are actions like the 18 kinds (see KINDS in moves.js); A.k carries the charge.
const wide = (A, r) => r * (1 + 0.25 * (A.charge || 0));
export const HELD = {
  claws: { name: 'Pounce', power: 26, anim: 'charge', wind: 0.08, act: 0.34, rec: 0.34, lock: 1, stag: 22, kb: 8, heavy: true, moving: true, reachy: 11,
    fire(C, A) { const g = A.target ? C.gap(A) : 7; A.speed = clamp(g, 2, 11 * (A.s || 1)) / A.act; A.trail = C.trail(A.actor, A.cls, 0.8 + A.radius, 0.4); }, tick(C, A, dt) { if (A.done) return; C.drive(A.actor, A.dir, A.speed * dt, A.target); if (A.at > A.act - 0.04 || (A.target && C.gap(A) < 0.35)) { A.done = true; A.act = A.at + 0.03; C.play(A.actor, 'bite'); C.look('bite', A, {}); C.arc(A, { r: reach(A, wide(A, 2.8)), half: 1.3, power: A.move.power }); } }, end(C, A) { A.trail?.(); } },
  hooves: { name: 'Horn Rush', power: 24, anim: 'charge', wind: 0.1, act: 0.62, rec: 0.36, lock: 1, stag: 26, kb: 12, heavy: true, moving: true, reachy: 14,
    fire(C, A) { A.act = 0.42 + 0.24 * (A.charge || 0); A.trail = C.trail(A.actor, A.cls, 1 + A.radius, A.act); }, tick(C, A, dt) { C.turn(A, 1.8 * dt); const wall = C.drive(A.actor, A.dir, 21 * dt); C.touch(A, 1 + A.radius, { power: A.move.power }); if (wall && A.at > 0.1) A.act = A.at; }, end(C, A) { A.trail?.(); } },
  mass: { name: 'Quake', power: 31, anim: 'slam', wind: 0.16, act: 0.14, rec: 0.48, lock: 1, stag: 38, kb: 10, heavy: true, reachy: 5, fire(C, A) { const r = Math.max(wide(A, 4.6) + A.radius * 0.6, (A.of || 0) + (A.fr || 0) + 1.5); C.circle(A, A.actor.pos, r, { power: A.move.power, ground: true, tall: 2.6 }); C.crack(A, A.actor.pos, r); } },
  wings: { name: 'Swoop', power: 24, anim: 'charge', wind: 0.08, act: 0.42, rec: 0.26, lock: 1, stag: 18, kb: 7, heavy: true, moving: true, reachy: 13,
    fire(C, A) { A.speed = clamp(!A.target ? 11 : C.gap(A) + (C.girth?.(A.target) > 2.2 ? 1 : 5 + A.radius), 5, 16 * (A.s || 1)) / A.act; /* through a small one, up against a big one */ A.f.iT = Math.max(A.f.iT, 0.2); A.trail = C.trail(A.actor, A.cls, 1 + A.radius, 0.5); }, tick(C, A, dt) { C.drive(A.actor, A.dir, A.speed * dt); C.touch(A, 1 + A.radius, { power: A.move.power }); }, end(C, A) { A.trail?.(); C.faceTarget(A); } },
  tide: { name: 'Rolling Tide', power: 27, anim: 'tail', wind: 0.1, act: 0.56, rec: 0.32, lock: 1, stag: 9, kb: 3, heavy: true, moving: true, reachy: 9,
    fire(C, A) { A.next = 0.02; A.trail = C.trail(A.actor, A.cls, 1 + A.radius, 0.6); }, tick(C, A, dt) { C.turn(A, 2.6 * dt); C.drive(A.actor, A.dir, 12 * dt, A.target); if (A.at >= A.next) { A.next += 0.17; A.hits.clear(); C.touch(A, 1.3 + A.radius, { power: A.move.power / 2.6 }); } }, end(C, A) { A.trail?.(); } },
  arms: { name: 'Whirl', power: 27, anim: 'tail', wind: 0.08, act: 0.6, rec: 0.3, lock: 1, stag: 7, kb: 2, heavy: true, reachy: 4, walk: 0.7,
    fire(C, A) { A.next = 0; }, tick(C, A, dt) { C.drag(A, 6.5, 9 * dt); if (A.at >= A.next) { A.next += 0.15; A.hits.clear(); C.arc(A, { r: reach(A, wide(A, 3.1)), half: 3.2, power: A.move.power / 3 }); } } },
  drift: { name: 'Great Wisp', power: 26, anim: 'cast', wind: 0.1, act: 0.06, rec: 0.34, lock: 1, stag: 20, kb: 8, heavy: true, reachy: 20, fire(C, A) { C.shoot(A, { power: A.move.power, speed: 21, r: 1, home: 3.6, size: 1.5 + 0.5 * (A.charge || 0), look: 'orb', pierce: A.charge >= 1 ? 2 : 0, stag: 20, kb: 8, heavy: true }); } },
};
export const heldOf = (c) => HELD[styleOf(c)];

/** Attack in the air: straight down, a circle where it lands. */
export const DROP = { name: 'Drop', anim: 'slam', wind: 0.05, act: 1.1, rec: 0.3, lock: 1, stag: 16, kb: 8, heavy: true, moving: true, quiet: true,
  fire(C, A) { A.high = C.height(A.actor); A.trail = C.trail(A.actor, A.cls, 0.8 + A.radius, 0.5); }, tick(C, A, dt) { if (A.done) return; const a = A.actor; C.sink(a, 34 * dt); if (A.target) C.drive(a, A.dir, 6 * dt, A.target); if (C.height(a) > 0.15) return; A.done = true; A.act = A.at + 0.04; const T = A.f, best = T.trick?.id === 'dive', p = (12 + Math.min(9, A.high) * 1.7) * (best ? 1.5 : 1), r = (2.6 + Math.min(9, A.high) * 0.16) * (best ? 1.25 : 1) * (A.s || 1) + A.radius * 0.6; if (best) C.tricked(a); C.circle(A, a.pos, r, { power: p, tall: 2.4 }); C.crack(A, a.pos, r); }, end(C, A) { A.trail?.(); } };

// What a trick does to one hit. Returns a factor for its damage. T = fighting state, o = the hit.
export function trickHit(C, from, to, T, o) {
  const k = T.trick, w = T.tv; if (!k || o.tick || o.plain) return 1;
  if (k.id === 'behind') { if (Math.abs(angDiff(to.yaw, Math.atan2(from.pos.x - to.pos.x, from.pos.z - to.pos.z))) > 1.9 && (C.edge ? C.edge(to, from.pos.x, from.pos.z) : hyp(from.pos.x - to.pos.x, from.pos.z - to.pos.z) - (to.radius || 1)) < 7) { C.tricked(from); return 1.45; } return 1; }
  if ((k.id === 'run' || k.id === 'still') && w > 0.35) { T.tv = 0; C.tricked(from); return 1 + (k.id === 'run' ? 0.7 : 0.75) * w; }
  if (k.id === 'fury') { if (w > 0.6 && !T.tShown) { T.tShown = true; C.tricked(from); } return 1 + 0.42 * w; }
  if (k.id === 'flow') { T.tv = Math.min(1, w + 0.1); if (T.tv >= 0.5 && w < 0.5) C.tricked(from); return 1 + 0.3 * w; }
  return 1;
}
/** Runs every frame for the one who has the trick. */
export function trickTick(T, a, dt) {
  const k = T.trick; if (!k) return; const v = T.act || T.dodgeT < T.dodgeLen; if (k.id === 'run') { const s = T.pace; T.tv = clamp(T.tv + (s > 5.2 && !T.act ? dt / 1.5 : s > 3 || v ? -dt * 0.15 : -dt / 0.8)); }
  else if (k.id === 'still') T.tv = clamp(T.tv + (T.pace < 0.8 && !v && T.flinchT <= 0 ? dt / 1.1 : v ? 0 : -dt / 0.9)); else if (k.id === 'fury') { T.tv = clamp(T.tv - dt * 0.045); if (T.tv < 0.3) T.tShown = false; } else if (k.id === 'flow') { if (T.dealtT > 3.5) T.tv = clamp(T.tv - dt * 0.25); }
}
