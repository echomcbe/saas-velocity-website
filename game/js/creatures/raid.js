// How hostile wild creatures behave once a camp, a base or (after three nights) a village has drawn them: night.js decides who and when, this file is what they do.
// They come over the land from where they live, creep and listen, circle outside the light, make a mock rush, call a warning, attack in turns, and give up when their courage is gone or the sun comes up. Then they go home.
import * as THREE from 'three';
import { clamp, rand } from '../util.js';
import { natureOf, dark } from './nature.js';
import { Group, Mind, awake } from './life.js';
import { stageFor } from './spawn.js';

const a = new THREE.Vector3(), b = new THREE.Vector3(), R = Math.random, flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z);
const KIND = { // start: how far away they appear; ring: distance of the circle from the edge; wait: seconds of circling; tests: mock attacks; turns: how many fight at once; nerve: courage of the group; time: seconds of attack until they lose interest
  camp: { start: [36, 50], radius: 5, ring: 6, wait: [9, 16], tests: 1, turns: 1, nerve: 0.55, time: 90, pace: 1, min: 1.7 }, base: { start: [55, 75], radius: 14, ring: 9, wait: [7, 12], tests: 2, turns: 2, nerve: 1, time: 200, pace: 2, min: 3 }, village: { start: [70, 95], radius: 34, ring: 8, wait: [6, 10], tests: 2, turns: 3, nerve: 1.35, time: 240, pace: 2.1, min: 3.2 },
};

/** A real group that lives here goes for a place: its bold grown members come, somebody stays with the young. bold(c) -> 0..1. Returns the visit, or null. */
export function drawPack(sys, G2, q, bold = () => 1) {
  const g = sys.g, w = g.world, kind = KIND[q.kind] ? q.kind : 'camp', K = KIND[kind], max = kind === 'camp' ? 3 : kind === 'base' ? 4 : 5, young = G2.members.some((c) => c.young); if (G2.raid) return null;
  const L = G2.members.filter((c) => c.alive && !c.young && !c.brain && !c.hold && !c.raider && c.nature.lives !== 'water' && c.nature.walks !== false).map((c) => [bold(c) + (c === G2.leader ? 0.05 : 0), c]).filter((x) => x[0] > 0.24).sort((x, y) => y[0] - x[0]).map((x) => x[1]).slice(0, max); if (young && L.length === G2.members.filter((c) => !c.young && c.alive).length) L.pop(); if (!L.length) return null;
  const P = q.pos, pos = new THREE.Vector3(P.x, P.y ?? w.groundAt(P.x, g.player.pos.y + 20, P.z), P.z), raid = begin(sys, { kind, K, pos, radius: q.radius || K.radius, ref: q.ref || q, food: q.foodPos, cls: q.cls, level: L[0].level, light: q.light }, G2, L); raid.natural = true; raid.oldLeader = G2.leader; G2.raid = raid; if (L.includes(G2.leader)) G2.leader = G2.members.find((c) => !L.includes(c)) || G2.leader; G2.mood = 'rest'; G2.spot.copy(G2.home);
  const angle = Math.atan2(L[0].pos.x - pos.x, L[0].pos.z - pos.z); L.forEach((c, i) => enlist(c, raid, G2, i, angle, L.length)); raid.leader = L[0]; raid.size = L.length; g.bus.emit('raiders:come', { raid, kind, level: raid.level, from: L[0].pos.clone(), count: raid.size, leader: raid.leader, natural: true }); return raid;
}
function enlist(c, raid, G2, i, angle, n) { c.stop(); c.calm(); c.raider = raid; c.counted = c.quit = false; c.turns = 0; c.rested = 0; c.row = i; c.mind = new Raider(c, G2, raid); c.slot = angle + (i % 2 ? 1 : -1) * Math.ceil(i / 2) * (raid.kind === 'camp' ? 1.5 : 5.2 / n); }

/** Test helper: puts strangers into the world out of sight and sends them. The game itself uses drawPack.
 *  o: kind 'camp|base|village', pos or place/base {pos, radius}, level, from (angle or place), count, id (a certain species), food (what hungry ones go for), cls of the village.
 *  Resolves to the raid: {kind, members, leader, state 'come|circle|attack|flee|over', nerve 0..1, scare(k), retreat(), dispose(), done: Promise<{won, stolen, hits, beaten}>}.
 *  Events: raiders:come, raiders:noticed {creature}, raiders:circle, raiders:attack, raiders:hit {creature, pos, part, power, cls, steal}, raiders:call {creature} (the warning before the first strike), raiders:flee, raiders:gone {won, ...}. */
export async function raidParty(sys, o = {}) {
  const g = sys.g, w = g.world, ref = o.base || o.place || o.camp || null, kind = KIND[o.kind] ? o.kind : 'base', K = KIND[kind], P0 = o.pos || ref?.pos || (ref?.x !== undefined ? ref : g.player.pos), bp = new THREE.Vector3(P0.x, P0.y ?? w.groundAt(P0.x, g.player.pos.y + 20, P0.z), P0.z), br = o.radius || ref?.radius || ref?.r || K.radius, level = Math.max(2, Math.round(o.level || sys.levelAt(bp.x, bp.z))), hour = w.hour ?? 12, low = g.quality?.name === 'low';
  // who: awake now, brave enough, at home in this region. A camp draws the curious and hungry, a base the proud and fierce.
  const region = w.regionAt?.(bp.x, bp.z), taste = kind === 'camp' ? { curious: 2.4, fierce: 1.6, proud: 0.8, calm: 0.7, shy: 0 } : { fierce: 3, proud: 1.8, curious: 0.9, calm: 0.4, shy: 0 }, score = (c) => { const n = natureOf(c); return taste[n.temper] * (0.15 + awake(n.when, hour)) * (kind !== 'camp' && /[phk]/.test(n.company) ? 1.7 : 1) * (n.size > 3.4 && kind === 'camp' ? 0.3 : 1) * (0.5 + R()); };
  const pool = sys.spawner.pool(region?.name || region || '').filter((c) => { const n = natureOf(c); return n.lives !== 'water' && n.walks && n.temper !== 'shy' && n.size < 6; }).map((c) => [score(c), c]).sort((p, q) => q[0] - p[0]), lead = g.data.byId[o.id] || pool[0]?.[1] || g.data.creatures[0], other = kind === 'camp' ? lead : pool.find((q) => q[1] !== lead)?.[1] || lead, n0 = natureOf(lead);
  const n = clamp(o.count || (kind === 'camp' ? 1 + (level > 8 ? 1 : 0) + (R() < 0.45 ? 1 : 0) : kind === 'base' ? 3 + Math.floor(level / 11) + (R() < 0.4 ? 1 : 0) : 5 + Math.floor(level / 12)), 1, kind === 'camp' ? 3 : (kind === 'base' ? 7 : 9) - (low ? 2 : 0));
  // from where: the easiest wild way in that you cannot see, near the asked side
  const from = typeof o.from === 'number' ? o.from : o.from ? Math.atan2((o.from.pos || o.from).x - bp.x, (o.from.pos || o.from).z - bp.z) : null, at = new THREE.Vector3(); let best = 1e9, angle = from ?? R() * 6.283; const turn = angle;
  for (let i = 0; i < 14; i++) { const an = turn + (i % 2 ? 1 : -1) * Math.ceil(i / 2) * 0.45, d = br + rand(K.start[0], K.start[1]), x = bp.x + Math.sin(an) * d, z = bp.z + Math.cos(an) * d, y = w.groundAt(x, bp.y + 30, z); let bad = Math.ceil(i / 2) * (from === null ? 0.1 : 0.7), last = y; if (w.waterAt(x, z) > y + 0.3) bad += 20; if (Math.abs(y - bp.y) > 25) bad += 8; if (!sys.spawner.hidden(x, y, z, 4, 30)) bad += 9; if (!n0.flies) for (let k = 1; k < 10; k++) { const t = k / 10, qx = x + (bp.x - x) * t, qz = z + (bp.z - z) * t, f = w.groundAt(qx, last + 3, qz); if (w.waterAt(qx, qz) > f + 0.5) bad += 2; if (Math.abs(f - last) > d * 0.09) bad += 1.5; last = f; } if (bad < best) { best = bad; at.set(x, y, z); angle = an; } }
  const G2 = new Group(sys, lead, n0, at, { range: 20 }); G2.choose = () => {}; G2.scare = () => {}; G2.mood = 'raid';
  const raid = begin(sys, { kind, K, pos: bp, radius: br, ref, food: o.food, cls: o.cls || sys.spawner.homes?.[region?.name || region]?.cls, level }, G2, G2.members);
  sys.groups.add(G2);
  for (let i = 0; i < n; i++) { const rec = g.data.byId[o.ids?.[i % o.ids.length]] || (i && i % 3 === 0 ? other : lead), side = (i % 2 ? 1 : -1) * Math.ceil(i / 2) * (1.6 + natureOf(rec).size * 0.5), lv = i ? Math.max(1, level - 1 + Math.round(R() * 2)) : level + 2; a.set(at.x + Math.cos(angle) * side + Math.sin(angle) * i, at.y, at.z - Math.sin(angle) * side + Math.cos(angle) * i); a.y = w.groundAt(a.x, at.y + 5, a.z); const c = await sys.spawn(rec.id, { wild: true, level: lv, stage: Math.min(3, stageFor(lv) + (i || kind === 'camp' ? 0 : 1)), pos: a.clone(), yaw: angle + Math.PI, scale: i ? 0.94 + R() * 0.1 : 1.12 }); if (!c) continue; if (raid.state === 'over') { c.dispose(); continue; } G2.add(c); enlist(c, raid, G2, i, angle, n); }
  raid.leader = G2.leader; raid.size = G2.members.length; g.bus.emit('raiders:come', { raid, kind, level, from: at.clone(), count: raid.size, leader: raid.leader }); return raid;
}

/** The shared record of one visit. */
function begin(sys, q, G2, members) {
  const g = sys.g; let settle; const done = new Promise((r) => { settle = r; });
  const raid = { kind: q.kind, K: q.K, group: G2, ref: q.ref, place: { pos: q.pos, radius: q.radius }, base: q.ref, food: q.food ? new THREE.Vector3().copy(q.food.pos || q.food) : null, cls: q.cls, light: q.light, members, leader: null, level: q.level, state: 'come', nerve: q.K.nerve, hits: 0, stolen: 0, beaten: 0, tests: q.K.tests, tester: null, start: g.time, t: g.time, noticed: false, called: false, done, settle,
    /** Bells, fire, a roar: every fright costs courage. */
    scare(k = 0.2) { raid.nerve -= k; if (raid.nerve <= 0) raid.retreat(); else for (const c of members) if (!c.brain && c.alive && c.mind.name !== 'startled') c.mind.run('startled', c.mind.startled(), 1); }, retreat() { if (raid.state === 'flee' || raid.state === 'over') return; raid.state = 'flee'; raid.t = g.time; for (const c of members) if (c.alive && c.mind.give) c.mind.give(); g.bus.emit('raiders:flee', { raid }); }, dispose() { finish(raid, sys); if (!raid.natural) for (const c of [...members]) c.dispose(); } };
  (sys.raids ||= new Set()).add(raid); return raid;
}

function finish(raid, sys) { if (raid.state === 'over') return; const won = !raid.lost && (raid.nerve <= 0 || raid.beaten >= raid.size || !!raid.won), out = { raid, kind: raid.kind, won, hits: raid.hits, stolen: raid.stolen, beaten: raid.beaten }; raid.state = 'over'; sys.raids?.delete(raid); if (raid.natural) home(raid, sys); if (raid.helper) leave(raid.helper, sys); raid.settle(out); sys.g.bus.emit('raiders:gone', out); }

/** It is over: they are ordinary animals again, walk back to where they live and leave people alone for the rest of the night. */
function home(raid, sys) {
  const G2 = raid.group, g = sys.g; G2.raid = null; if (G2.members.includes(raid.oldLeader) && raid.oldLeader.alive) G2.leader = raid.oldLeader; else if (!G2.leader?.alive) G2.leader = G2.members.find((c) => c.alive && !c.young) || G2.members[0] || null; G2.sated = g.time + (raid.nerve <= 0 || raid.beaten ? 900 : 420); G2.alarm = 0;
  for (const c of raid.members) { c.raider = null; if (c.gone || !c.alive) continue; c.anger = 0; if (!c.brain) { c.stop(); c.calm(); } c.mind = new Mind(c, G2); } G2.mood = 'rest'; G2.spot.copy(G2.home); G2.until = g.time + 25;
}

/** Runs about once a second for every raid: notice, circle, attack in turns, lose courage, leave. */
export function raidTick(raid, sys) {
  const g = sys.g, M = raid.members.filter((c) => c.alive), L = raid.leader, P = raid.place, T = g.time - raid.t; if (!raid.size) { if (g.time - raid.start > 30) finish(raid, sys); return; }
  if (!M.length) { for (const c of raid.members) if (!c.counted && c.faintAt) raid.beaten++; raid.won = raid.beaten > 0 && raid.stolen < raid.size; finish(raid, sys); return; } // beaten, or you went far away
  if (raid.state === 'flee') { let far = true; for (const c of M) if (flat(c.pos, P.pos) < P.radius + 60 && (c.seen || T < 9)) far = false; if (far || T > 30) { finish(raid, sys); if (!raid.natural) for (const c of M) c.dispose(); } return; }
  if (raid.natural && T > 12 && dark(g.world.hour ?? 12) < 0.12 && !raid.up) { raid.dawn = true; raid.retreat(); return; } // the sun comes up and the courage is gone
  if (!raid.noticed) notice(raid, sys, M);
  if (g.player.alive === false && !raid.lost && raid.state !== 'come') { raid.lost = g.time; if (raid.kind === 'camp') raid.stolen++; } // you fell: they take what they came for and leave
  if (raid.lost && g.time - raid.lost > (raid.kind === 'camp' ? 5 : 22)) { raid.retreat(); return; }
  if (raid.state === 'come' && (!L || flat(L.pos, P.pos) < P.radius + raid.K.ring + 5 || T > 60)) { raid.state = 'circle'; raid.t = g.time; raid.wait = rand(...raid.K.wait); g.bus.emit('raiders:circle', { raid }); }
  else if (raid.state === 'circle') { if (raid.tests > 0 && !raid.tester && T > raid.wait * 0.3) { raid.tests--; const c = M[Math.floor(R() * M.length)]; if (!c.brain) { raid.tester = c; c.mind.run('test', c.mind.test(), 1); } } if (T > raid.wait && !raid.tester) { raid.state = 'attack'; raid.t = g.time; const c = L?.alive && !L.brain && !L.quit ? L : M.find((q) => !q.brain && !q.quit); if (c) { raid.caller = c; c.mind.run('warning', c.mind.call(), 1); } else raid.called = true; } }
  if (raid.state === 'attack' && !raid.called && (T > 7 || !raid.caller?.alive || raid.caller.brain)) raid.called = true; if (raid.called && !raid.told) { raid.told = true; g.bus.emit('raiders:attack', { raid }); }
  // courage: every one that falls or runs costs some, the leader most
  let up = 0; for (const c of raid.members) { if (!c.alive && !c.counted) { c.counted = true; raid.beaten++; raid.nerve -= c === L ? 0.5 : 0.9 / raid.size; } if (c.alive && sys.fighting(c)) { up++; c.turns += 0.7; if (c.hp < c.maxHp * 0.24 && !c.boldest) { if (R() < (c.nature.temper === 'fierce' ? 0.12 : 0.3)) { raid.nerve -= 0.5 / raid.size; c.mind.give(); } } } else if (c.alive) c.turns = Math.max(0, c.turns - 0.35); }
  if (raid.nerve <= 0 || (raid.state === 'attack' && T > raid.K.time)) { raid.won = raid.nerve <= 0 || raid.beaten > 0; raid.retreat(); return; }
  if (raid.state === 'attack' && up > raid.K.turns) { let c = null; for (const m of M) if (sys.fighting(m) && m.turns > 11 && (!c || m.turns > c.turns)) c = m; if (c) { g.combat?.calm?.(c); c.brain = null; c.rested = g.time + 6; } } // a tired one falls back, the next steps in
  raid.up = up; if (raid.kind === 'village' && !raid.asked && raid.state === 'attack' && T > 14 && M.length > 1) { raid.asked = true; help(raid, sys).catch((e) => console.error('guardian: ' + (e?.stack || e))); }
  if (raid.helper && !raid.helper.gone && !sys.fighting(raid.helper)) { const foe = near(M, raid.helper.pos, 60); if (foe) sys.engage(raid.helper, foe); }
}
const near = (L, p, r) => { let q = null, bd = r; for (const c of L) { const d = c.alive ? flat(c.pos, p) : 1e9; if (d < bd) { bd = d; q = c; } } return q; };

/** Your own creatures hear them first: one on guard from far, the others later, sleepers last. */
function notice(raid, sys, M) {
  const g = sys.g; if (raid.state === 'attack') { raid.noticed = true; return; } for (const c of sys.list) { if (c.team !== 'player' || !c.alive || c.worn || c.hold || c.helper) continue; const guard = c.mind?.order === 'guard' || c.mind?.job?.job === 'guard', r = guard ? 85 : c.view.loop === 'sleep' ? 26 : 44, foe = near(M, c.pos, r); if (!foe) continue; raid.noticed = true; raid.guarded = guard; c.mind?.notice?.(foe); g.audio?.play?.('growl', { pos: c.pos, rate: clamp(2.4 / c.size, 0.6, 1.6) }); g.bus.emit('raiders:noticed', { raid, creature: c, guard, threat: foe, kind: raid.kind }); g.ui?.toast?.(`${c.name} hears something out there`, { icon: 'eye', kind: 'warn' }); if (guard && raid.kind === 'camp') raid.nerve -= 0.12; return; }
}

/** The guardian of the village comes to help, if it is still free. */
async function help(raid, sys) {
  const s = sys.spawner.special.get('arena:' + raid.cls), g = sys.g, P = raid.place; if (!s || !sys.spawner.allowed(s) || g.combat?.boss || s.c?.brain) return; s.away = true; if (s.c) { s.c.dispose(); s.c = null; } const L = raid.leader?.alive ? raid.leader.pos : P.pos, an = Math.atan2(L.x - P.pos.x, L.z - P.pos.z); a.set(P.pos.x + Math.sin(an) * P.radius * 0.4, 0, P.pos.z + Math.cos(an) * P.radius * 0.4); a.y = g.world.groundAt(a.x, P.pos.y + 4, a.z);
  const c = await sys.spawn(s.id, { stage: 3, level: raid.level + 4, pos: a.clone(), yaw: an, team: 'player', wild: false }); if (!c) { s.away = false; return; } c.helper = true; c.place = s; raid.helper = c; if (raid.state === 'over') { leave(c, sys); return; } g.fx?.shockwave?.(c.pos, { cls: c.cls, radius: 9 }); g.fx?.burst?.(c.bonePos('chest', b), { cls: c.cls, size: c.size, power: 0.9 }); c.play('roar'); g.audio?.play?.('roar_' + c.cls, { pos: c.pos }); g.bus.emit('raiders:guardian', { raid, creature: c });
}
function leave(c, sys) { const g = sys.g; g.combat?.calm?.(c); if (c.place) c.place.away = false; if (c.gone) return; c.play('roar'); const gone = g.time + 3.2; c.leaving = gone; }

export class Raider extends Mind {
  constructor(c, group, raid) { super(c, group); this.raid = raid; }
  get will() { return 'raid'; }
  sense() { /* it came for something: people do not distract it */ }
  fright() { this.raid.scare(0.1); }
  hurt(from) { const n = this.n; if (this.raid.kind === 'camp' && n.temper !== 'fierce' && this.c !== this.raid.leader && R() < 0.5) { this.raid.nerve -= 0.15; this.give(); return; } if (!this.c.sys.engage(this.c, from)) this.raid.scare(0.15); }
  do_raid() { return this.storm(); }
  /** Had enough: this one runs, the others think about it. */
  give() { const c = this.c; this.g.combat?.calm?.(c); c.brain = null; c.fought = false; c.quit = true; if (this.raid.tester === c) this.raid.tester = null; this.run('flee', this.away(), 6); }
  *startled() { const c = this.c, P = this.raid.place.pos; if (this.raid.tester === c) this.raid.tester = null; c.calm(); c.play('dodge'); const an = Math.atan2(c.pos.x - P.x, c.pos.z - P.z) + rand(-0.4, 0.4); c.moveTo(a.set(c.pos.x + Math.sin(an) * 9, c.pos.y, c.pos.z + Math.cos(an) * 9), c.top * 0.7); yield 1.4; c.stop(); c.turnTo(P); c.play('guard', { loop: true }); yield rand(1.5, 3); c.calm(); }
  *storm() {
    const c = this.c, raid = this.raid, K = raid.K, P = raid.place, g = this.g; if (this.n.flies && raid.state === 'come') c.fly(2.5 + c.size * 0.4); let i = 0;
    while (raid.state === 'come') { // a line of shadows behind the boldest; at a camp they creep, stop and listen
      const l = raid.leader || c; if (c === l) { c.moveTo(P.pos, Math.max(K.min, c.cruise * K.pace), { near: P.radius + K.ring }); if (raid.kind === 'camp' && ++i % 6 === 5) { c.stop(); c.play('guard', { loop: true }); yield rand(0.9, 1.8); c.calm(); } } else { const row = Math.ceil(c.row / 2), side = c.row % 2 ? 1 : -1, s = 1.4 + c.radius * 2, sx = Math.sin(l.yaw), sz = Math.cos(l.yaw); a.set(l.pos.x - sx * row * s + sz * side * row * s, l.pos.y, l.pos.z - sz * row * s - sx * side * row * s); const d = flat(a, c.pos); if (d > 1.5) c.moveTo(a, clamp(Math.max(K.min, l.cruise * K.pace) * (0.6 + d * 0.14), 0.5, c.top * 0.9)); else c.stop(); } if ((c.stuck > 1 || c.trapped > 2) && c.medium === 'ground' && !c.air) { c.stuck = 0; b.lerpVectors(c.pos, P.pos, Math.min(1, 7 / Math.max(1, flat(c.pos, P.pos)))); b.y = g.world.groundAt(b.x, c.pos.y + 6, b.z); if (b.y > g.world.waterAt(b.x, b.z) - c.wade) { c.arcTo(b, 1.8); yield 1; } } yield 0.6; }
    for (;;) { // round and round just outside the light, until it is this one's turn
      if (raid.state === 'attack' && raid.called && c.turnReady !== false && (raid.up || 0) < K.turns && !(c.rested > g.time)) { raid.up = (raid.up || 0) + 1; yield* this.strike(); continue; }
      c.slot += c.bias * rand(0.25, 0.6); const r = P.radius + K.ring + (c.row % 3) * 1.6 + this.shy(); a.set(P.pos.x + Math.sin(c.slot) * r, P.pos.y, P.pos.z + Math.cos(c.slot) * r); if (this.n.flies) c.fly(2 + c.size * 0.4); c.moveTo(a, Math.max(K.min * 0.8, c.cruise * (raid.kind === 'camp' ? 1 : 1.7))); for (let k = 0; k < 9 && c.goal && !c.arrived; k++) yield 0.35; if (c.stuck > 1) { c.bias = -c.bias; c.stuck = 0; } c.stop(); c.turnTo(P.pos); c.lookAt(this.foe(30) || null); yield 0.7;
      if (R() < 0.35) { if (raid.kind === 'camp') { c.play('eat'); yield 1; } else { g.audio?.play?.('growl', { pos: c.pos, rate: clamp(2.4 / c.size, 0.6, 1.6), gain: 0.6 }); yield c.play('roar') * 0.8; } } else { c.play('guard', { loop: true }); yield rand(0.8, 2.2); c.calm(); } if (R() < 0.2) c.bias = -c.bias; }
  }
  /** Firelight keeps most of them further out. */
  shy() { const l = this.raid.light, k = +(typeof l === 'function' ? l() : l) || 0; return /fire|light|electric/.test(this.c.cls) ? 0 : k * 4; }
  /** The warning before the first strike: it steps to the edge of the light, makes itself big and calls. Whoever hears it has a few seconds. */
  *call() {
    const c = this.c, raid = this.raid, P = raid.place, g = this.g, foe = this.foe(40), at = foe?.pos || P.pos, an = Math.atan2(c.pos.x - P.pos.x, c.pos.z - P.pos.z), r = P.radius + 3 + this.shy() * 0.6; c.landNow(); c.lookAt(foe); if (flat(c.pos, P.pos) > r + 2) { c.moveTo(a.set(P.pos.x + Math.sin(an) * r, P.pos.y, P.pos.z + Math.cos(an) * r), c.cruise * 1.5, { near: 1 }); for (let k = 0; k < 8 && c.goal && !c.arrived; k++) yield 0.3; } c.stop(); c.turnTo(at); yield 0.35;
    g.audio?.play?.('growl', { pos: c.pos, rate: clamp(2.4 / c.size, 0.6, 1.6) }); g.audio?.play?.('roar_' + c.cls, { pos: c.pos }); g.fx?.shockwave?.(c.pos, { cls: c.cls, radius: 3 + c.size, soft: true }); g.bus.emit('creature:warn', { creature: c, step: 2 }); g.bus.emit('raiders:call', { raid, creature: c }); yield c.play('roar') * 0.9; c.play('guard', { loop: true }); yield 1.1; c.calm(); raid.called = true; yield 0.2;
  }
  *test() { // a rush that stops short, to see who is awake and how brave
    const c = this.c, raid = this.raid, P = raid.place.pos, foe = this.foe(40), at = foe?.pos || P, d = flat(at, c.pos), an = Math.atan2(at.x - c.pos.x, at.z - c.pos.z), go = Math.max(1, d - 4.5 - c.radius); c.landNow(); c.lookAt(foe); c.moveTo(a.set(c.pos.x + Math.sin(an) * go, at.y, c.pos.z + Math.cos(an) * go), c.top * 0.7); c.play('charge'); for (let k = 0; k < 12 && c.goal && !c.arrived; k++) yield 0.3; c.stop(); c.turnTo(at); yield 0.3; yield c.play('roar'); yield 0.6;
    const me = foe && flat(foe.pos, c.pos) < 3.5 + c.radius + (foe.radius || 0.4); if (me && foe.vel && Math.hypot(foe.vel.x, foe.vel.z) > 3) { raid.nerve -= 0.06; c.play('dodge'); } const back = Math.atan2(c.pos.x - at.x, c.pos.z - at.z); c.moveTo(a.set(c.pos.x + Math.sin(back) * 10, c.pos.y, c.pos.z + Math.cos(back) * 10), c.top * 0.6); yield 1.6; c.stop(); c.turnTo(at); raid.tester = null; yield 0.6; c.lookAt(null);
  }
  *strike() { // the nearest defender first; nobody there: food at a camp, walls at a base
    const c = this.c, raid = this.raid, P = raid.place, g = this.g, foe = this.foe(raid.kind === 'camp' ? 9 : 26); c.landNow(); if (foe && (raid.kind !== 'camp' || foe.fight?.brain || this.n.temper === 'fierce' || g.combat?.inFight) && c.sys.engage(c, foe)) { yield 1.5; return; }
    const part = raid.kind === 'camp' ? null : g.building?.target?.(c.pos, raid.ref) || null, to = b.copy(part?.pos || part || raid.food || P.pos); if (!part && raid.kind !== 'camp') { to.x += rand(-0.5, 0.5) * P.radius; to.z += rand(-0.5, 0.5) * P.radius; } const x = to.x, z = to.z, y = to.y; c.moveTo(to, raid.kind === 'camp' ? Math.max(1.4, c.cruise * 1.1) : c.top * 0.75, { near: 0.8 + c.radius }); for (let i = 0; i < (raid.kind === 'camp' ? 30 : 14) && c.goal && !c.arrived; i++) { yield 0.4; const f = this.foe(4 + c.radius); if (f && c.sys.engage(c, f)) return; } c.stop(); this.aim ||= new THREE.Vector3(); this.aim.set(x, y, z); c.turnTo(this.aim); yield 0.5;
    if (raid.kind === 'camp') { c.play('eat', { loop: true }); yield rand(2, 3.4); c.calm(); raid.hits++; raid.stolen++; g.bus.emit('raiders:hit', { raid, creature: c, pos: this.aim.clone(), steal: true, power: 0, cls: c.cls }); yield c.play('happy') * 0.6; if (raid.stolen >= raid.size) raid.retreat(); else { c.quit = true; this.run('flee', this.away(), 6); } return; }
    for (let i = 0; i < 3 && raid.state === 'attack'; i++) { const s = c.play(i % 2 ? 'slam' : 'slash'); yield s * 0.5; raid.hits++; g.bus.emit('raiders:hit', { raid, creature: c, pos: c.bonePos('head', new THREE.Vector3()), part, power: Math.round(6 + c.level * 0.8), cls: c.cls, steal: false }); yield s * 0.5 + 0.7; } c.rested = g.time + rand(4, 8);
  }
  foe(r = 30) { let best = null, bd = r; const p = this.g.player, me = p.body || p; if (me.alive !== false && p.pos) { const d = flat(me.pos, this.c.pos); if (d < bd) { bd = d; best = me; } } for (const o of this.c.sys.list) if (o.team === 'player' && o.alive && !o.worn && !o.hold) { const d = flat(o.pos, this.c.pos); if (d < bd) { bd = d; best = o; } } return best; }
  *away() { const c = this.c, B = this.raid.place.pos, natural = this.raid.natural; c.calm(); c.lookAt(null); yield R() * 0.4; if (this.n.flies) c.fly(9); let back = false; for (;;) { const an = Math.atan2(c.pos.x - B.x, c.pos.z - B.z) + rand(-0.25, 0.25); c.moveTo(a.set(c.pos.x + Math.sin(an) * 20, c.pos.y, c.pos.z + Math.cos(an) * 20), c.top * 0.9, { near: 3 }); yield 1.2; const d = flat(c.pos, B); if (!back && d > this.raid.place.radius + 24 && !this.n.flies && R() < 0.5) { back = true; c.stop(); this.aim ||= new THREE.Vector3(); c.turnTo(this.aim.copy(B)); yield 0.9; c.play('sad'); yield 0.8; } if (d > this.raid.place.radius + 70 && !c.seen && !natural) { c.dispose(); return; } if (natural && d > this.raid.place.radius + 62) { c.stop(); yield 2; } } }
}
