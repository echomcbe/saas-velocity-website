// The match engine: three rings against three, in fixed steps, with seeded dice and one whole number of input per side and step.
// It draws nothing and knows no player: people, the computer and (later) a friend far away are all just streams of inputs, so two copies that get
// the same seed and the same inputs end exactly the same (tools/balance.mjs --check proves it). stage.js shows a match, brain.js plays one.
// The numbers of attacks, statuses, stats and classes are the ones of js/combat/moves.js; only what a duel between equals needs differs, and that is all in M.
import * as MV from '../combat/moves.js';
import { REACTIONS } from '../combat/reactions.js';
import { natureOf } from '../creatures/nature.js';
import { refusal, duelOf, TEMPER } from './fair.js';
import { sin, cos, yawOf, wrap, len, clamp, settle, Dice, mixIn, TAU } from './fixed.js';

const { KINDS, TUNE, ROLE, STATUS, STATUS_CLASS, statsFor, comboFor, loadoutFor } = MV, kindOf = MV.kindOf || ((m) => KINDS[m?.kind] || KINDS.bolt);
export const RATE = 30, DT = 1 / RATE;
/** What makes a duel between equals different from a fight against something wild. */
export const M = {
  radius: 14.5,                                 // of the round floor
  hp: 2.15, dmg: 1, basic: 0.72, edge: 0.1,                  // life of a duelist, damage, how much of a class advantage counts (the wheel must matter, not decide)
  wind: { melee: 1.08, close: 1.12, mid: 1.3, far: 1.35, any: 1.4, self: 1.15 }, basicWind: 1.12, rec: 1.08, // everything can be read by both sides; who strikes from afar shows it longer
  kinds: { slash: 1.3, bite: 1.3, slam: 1.25, charge: 1.2, grab: 1.3, burst: 1.1, trap: 0.72, rain: 0.72, pool: 0.75, shield: 0.72, bolt: 0.85, volley: 0.88, beam: 0.88, wave: 0.82, summon: 0.8 }, // up close is where the risk is, so that is where the reward is
  home: 0.42, shot: 0.86, track: 0.42,          // shots and beams follow less, so side steps work
  poise: 32, stag: 104, stagTime: 2.1,
  regen: 6, benchEnergy: 5.5, gray: 0.42, benchHeal: 0.03, // of the damage taken, 42% can be won back by resting, 3% of all life each second
  swap: 8, tag: 18, reactRest: 1.4, build: 1, assist: 0.36, finisher: 0.8,
  last: { atk: 1.1, energy: 1.5, meter: 35 },   // the last one standing
};
export const RULES = { size: 3, level: 'match', at: 50, time: 240, items: false, legends: 1, finisher: true, intro: 3.2, temper: 0, trinkets: true, rise: true }; // rise = legendaries that have risen may show it (see liftOf); items = food and salves from the bag; temper = the step everybody's rings are set to; legends = how many legendary rings a team may hold
/** The bits of one input. The low six are the direction walked: 0 none, 1..32 round the compass. */
export const IN = { MOVE: 63, ATTACK: 64, GUARD: 128, JUMP: 256, DODGE: 512, A1: 1024, A2: 2048, A3: 4096, A4: 8192, FIN: 16384, S1: 32768, S2: 65536, S3: 131072, READY: 262144 };
export const dirBits = (yaw) => ((Math.round((yaw / TAU) * 32) % 32) + 32) % 32 + 1;
const DIRX = [0], DIRZ = [0]; for (let i = 0; i < 32; i++) { DIRX.push(sin((i / 32) * TAU)); DIRZ.push(cos((i / 32) * TAU)); }
const ABIL = [IN.A1, IN.A2, IN.A3, IN.A4], SWAP = [IN.S1, IN.S2, IN.S3], BUFFERED = IN.ATTACK | IN.DODGE | IN.A1 | IN.A2 | IN.A3 | IN.A4 | IN.FIN | IN.S1 | IN.S2 | IN.S3;
// Element reactions are the ones of the whole game (js/combat/reactions.js): one ring leaves a mark, the next one sets it off.
const REACT = {}; for (const q of REACTIONS) (REACT[q.on] ||= []).push(q); const MARKS = Object.keys(REACT);
/** The reaction a hit of this class would set off on that fighter, or null. */
export function reactionOn(to, cls, heavy) { if (!to.marks) return null; for (let i = 0; i < MARKS.length; i++) if (to.status[MARKS[i]].t > 0) for (const q of REACT[MARKS[i]]) if (q.by === cls || (heavy && q.by === 'heavy')) return q; return null; }
const NAMES = Object.keys(STATUS).map((k) => STATUS[k].name), HARD = { freeze: 1, root: 1, lift: 1 };

/** Risen legendaries (spec.risen, second stage): a quarter more life, attack and defence, and the seventh attack. So that a match stays fair both sides are brought to the same total: what the risen ring has more is taken from the whole team, itself included.
 *  Three rings with a risen one: it stands there with +13 %, its two friends with -9 %. Alone against one it keeps the new attack and the looks, but not the strength. `price` is what a risen ring counts in the total: the seventh attack is a part of it. */
export const RISE = { stat: 1.25, price: 1.27 };
export const isRisen = (data, r) => !!(r?.risen && data.byId?.[r.id]?.legendary && data.byId[r.id].risen?.move);
/** The factors on life, attack and defence for every ring of one team. */
export function liftOf(data, rings, on = true) { const n = rings.length, up = rings.map((r) => on && isRisen(data, r)), sum = up.reduce((q, u) => q + (u ? (n > 1 ? RISE.price : RISE.stat) : 1), 0); return up.map((u) => settle((u ? RISE.stat : 1) * n / sum)); }

/** How big a creature is inside the ring: 0.7 m stands there as 1.3 m, 26 m as 6.5 m, and big stays clearly bigger. What size does to a fight is little and goes both ways: a longer arm, but an easier mark. */
export function duelSize(d) { const n = natureOf(d), s = clamp(n.size || d.size || 2, 0.7, 26); return settle(clamp(1.3 * Math.pow(s / 0.7, 0.445), 1.3, 6.5)); }
export const stageAt = (level) => (level >= 34 ? 3 : level >= 16 ? 2 : 1);

class Seen { constructor() { this.m = 0; } has(b) { return (this.m & b.bit) !== 0; } add(b) { this.m |= b.bit; } clear() { this.m = 0; } }

class Fighter {
  constructor(m, side, slot, spec, lift = 1) {
    const d = m.data.byId[spec.id], bal = m.balance, bc = bal.creatures?.[spec.id] || {}, R = m.rules, level = R.level === 'match' ? R.at : clamp(Math.round(spec.level || 1), 1, 60), stage = R.level === 'match' ? 3 : d.legendary ? 3 : clamp(spec.stage || stageAt(level), 1, 3), s = statsFor(d, level, stage, 'own');
    this.m = m; this.side = side; this.slot = slot; this.bit = 1 << (side * 3 + slot); this.spec = spec; this.data = d; this.id = d.id; this.cls = d.cls; this.name = (R.rise !== false && isRisen(m.data, spec) && d.risen.name) || d.stages?.[stage - 1]?.name || d.name; this.level = level; this.stage = stage;
    const x = (this.duel = duelOf(m.data, R.trinkets === false ? null : spec.trinkets)), z = (1 + TEMPER * clamp(R.temper || 0, 0, 5)) * lift; this.risen = R.rise !== false && isRisen(m.data, spec); this.lift = lift; this.maxHp = Math.round(s.maxHp * M.hp * (bc.hp || 1) * x.hp * z); this.atk = settle(s.atk * (bc.atk || 1) * x.atk * z); this.def = settle(s.def * x.def * z); this.help = settle(s.help ?? 1); this.walk = settle(clamp(3.5 + (d.stats?.spd || 7) * 0.32, 4.6, 7.8) * x.walk);
    this.size = duelSize(d) * [0, 0.72, 0.86, 1][stage] * (this.risen ? 1.06 : 1); this.radius = settle(clamp(0.28 + this.size * 0.18, 0.45, 1.45)); this.mass = settle(0.42 + (this.radius - 0.45) * 0.3); /* how hard it is to push, small differences only */ this.height = settle(this.size * 0.66); const n = natureOf(d); this.plan = n.plan; this.combo3 = comboFor({ data: d, plan: n.plan });
    const tune = (q) => { const f = bal.moves?.[q.id], g = bal.kinds?.[q.kind]; return { ...q, power: settle(q.power * (f?.power || 1) * (g?.power || 1) * (M.kinds[q.kind] || 1)), cost: Math.round(q.cost * (f?.cost || 1) * (g?.cost || 1) * x.cost), cool: settle(q.cool * (f?.cool || 1) * (g?.cool || 1) * x.cool) }; };
    this.kit = loadoutFor(d, stage, spec.moves?.length ? spec.moves : null, this.risen).map(tune); this.fin = tune(d.finisher || this.kit[this.kit.length - 1]); this.cds = [0, 0, 0, 0]; this.cdMax = [1, 1, 1, 1]; this.poke = clamp((d.moves?.[0]?.power ?? 14) / 14, 0.75, 1.4) * M.basic * (bal.moves?.[d.moves?.[0]?.id]?.power || 1) * x.basic;
    this.fight = this; this.role = 'worn'; this.hp = this.maxHp; this.gray = 0; this.energy = 60; this.maxEnergy = 100; this.alive = true; this.status = {}; for (const q of NAMES) this.status[q] = { name: q, t: 0, dur: 0, stacks: 0, power: 0, next: 0, by: null }; this.build = {}; this.resist = {}; for (const q of NAMES) { this.build[q] = 0; this.resist[q] = 1; }
    this.pos = { x: 0, y: 0, z: 0 }; this.vx = 0; this.vz = 0; this.vy = 0; this.yaw = 0; this.px = 0; this.pz = 0; this.boost = 1; this.clear();
  }
  clear() { this.act = null; this.stag = 0; this.stagT = 0; this.stagRest = 0; this.poise = 0; this.flinchT = 0; this.iT = 0; this.dodgeT = 9; this.dodgeLen = 0; this.dodgeX = 0; this.dodgeZ = 1; this.dodgeCool = 0; this.stamina = 100; this.wasPerfect = false; this.counterT = 0; this.guard = false; this.guardT = 0; this.guardLeft = 1; this.shieldHp = 0; this.shieldMax = 0; this.shieldT = 0; this.shieldCls = ''; this.buffT = 0; this.buffAtk = 1; this.buffSpd = 1; this.dragT = 0; this.slowT = 0; this.heldBy = null; this.heldT = 0; this.combo = 0; this.comboT = 0; this.hurtT = 9; this.dealtT = 9; this.enterT = 0; this.enterLen = 0; this.ex = 0; this.ez = 0; this.fx = 0; this.fz = 0; this.strikeOnLand = false; this.freshT = 0; this.reactT = 0; this.px = this.pz = 0; this.pos.y = 0; this.vy = 0; this.marks = 0; for (const q of NAMES) this.status[q].t = 0; }
  has(q) { return this.status[q].t > 0; }
  /** Really caught. A light blow (flinch) does not keep anybody from changing rings. */
  get pinned() { return this.stagT > 0 || this.heldBy !== null || this.status.freeze.t > 0 || this.status.lift.t > 0; }
  get stunned() { return this.stagT > 0 || this.flinchT > 0 || this.heldBy !== null || this.status.freeze.t > 0 || this.status.lift.t > 0; }
  get air() { return this.pos.y; }
}

class Act {
  constructor(a, move, K, w, act, rec) {
    this.actor = a; this.f = a; this.role = 'worn'; this.cls = a.cls; this.wild = false; this.boss = false; this.big = false; this.finisher = false; this.radius = a.radius; this.move = move; this.K = K; this.w = w; this.act = act; this.rec = rec; this.phase = 'wind'; this.t = 0; this.at = 0; this.rt = 0; this.next = 0; this.n = 0; this.off = 0; this.speed = 0; this.trail = null; this.blink = false; this.held = null; this.fixed = false; this.target = null; this.basic = false; this.step = null; this.last = false; this.lockAt = w * (K.lock ?? 0.8); this.hits = new Seen(); this.dir = { x: sin(a.yaw), z: cos(a.yaw) }; this.dead = false; this.slot = -1; this.power = 1; this.serial = 0; this.link = 0;
  }
}

const CLAW = { lock: 1, stag: 6, kb: 3, fire(C, A) {
  const s = A.step, k = A.actor.poke, a = A.actor; if (s.shot) { C.shoot(A, { power: s.p * k, speed: 28, r: 0.5, home: 4, look: 'orb', light: true }); return; }
  if (s.ring) C.circle(A, s.go > 0 || s.len > 1.5 ? C.ahead(A, A.radius + 0.9) : a.pos, s.ring + A.radius * 0.6, { power: s.p * k, kb: s.kb, tall: 3 }); else C.arc(A, { r: s.len + A.radius, half: s.ang, power: s.p * k, kb: s.kb }); } };
const P_FLY = 1, P_FRONT = 2, P_FALL = 3, P_TRAP = 4, P_POOL = 5, P_ORB = 6, P_RAIN = 7;
export const THING = { fly: P_FLY, front: P_FRONT, fall: P_FALL, trap: P_TRAP, pool: P_POOL, orb: P_ORB, rain: P_RAIN };

export class Match {
  /** o: data {classes, byId}, teams [{rings:[{id, level, moves}]}, ..], rules, seed, balance, watch (true = collect events for the screen) */
  constructor(o) {
    this.data = o.data; this.balance = o.balance || {}; this.rules = { ...RULES, ...o.rules }; for (const t of o.teams) { const why = refusal(o.data, t.rings, this.rules.legends); if (why) throw new Error(why); } this.seed = (o.seed ?? 1) >>> 0; this.dice = new Dice(this.seed); this.watch = !!o.watch; this.events = []; this.tick = 0; this.time = 0; this.clock = this.rules.time; this.phase = 'intro'; this.phaseT = this.rules.intro; this.stop = 0; this.hush = 0; this.hushBy = null; this.things = []; this.serial = 0; this.result = null; this.wheel = {};
    this.sides = o.teams.map((t, i) => { const s = { i, team: t.rings.slice(0, this.rules.size).map((r, k, l) => new Fighter(this, i, k, r, liftOf(o.data, l, this.rules.rise !== false)[k])), slot: 0, meter: 0, cool: 0, prev: 0, inp: 0, buf: 0, bufT: 0, pick: -1, last: false, tally: { dealt: 0, taken: 0, perfect: 0, swaps: 0, links: 0, finishers: 0, kos: 0 } }; s.active = s.team[0]; return s; });
    for (const s of this.sides) { for (const f of s.team) f.team = s; this.place(s, 5); } this.uses = o.uses || null;
  }
  // ---- small helpers -----------------------------------------------------------------------------------------
  say(t, o) { o.t = t; this.events.push(o); }
  foe(a) { const b = this.sides[1 - a.side].active; return b.alive && b.enterT <= 0 ? b : null; }
  place(s, d) { const a = s.active, k = s.i ? 1 : -1; a.pos.x = 0; a.pos.z = k * d; a.pos.y = 0; a.yaw = s.i ? Math.PI : 0; a.vx = a.vz = 0; }
  effect(cls, b) { const key = cls + b.id, w = this.wheel[key]; if (w !== undefined) return w; const c = this.data.classes[cls]; let e = c?.strong?.includes(b.cls) ? TUNE.strong ?? 1.6 : c?.weak?.includes(b.cls) ? TUNE.weak ?? 0.6 : 1; if (b.data.soft === cls) e *= 1.3; else if (b.data.tough === cls) e *= 0.75; return (this.wheel[key] = settle(1 + (e - 1) * M.edge)); }
  aliveOf(s) { let n = 0; for (const f of s.team) if (f.alive) n++; return n; }
  share(A, fn) { /* only one ring of a side is on the floor at a time */ }
  help(a, kind) { return a.help * (ROLE?.worn?.[kind] ?? 1); }

  // ---- one step ----------------------------------------------------------------------------------------------
  step(i0 = 0, i1 = 0) {
    if (this.phase === 'over') return; this.tick++; const S = this.sides; this.listen(S[0], i0); this.listen(S[1], i1);
    if (this.stop > 0) { this.stop--; return; } if (this.hush > 0) { this.hush--; return; } this.time += DT;
    if (this.phase === 'intro') { this.phaseT -= DT; if ((S[0].inp & IN.READY) && (S[1].inp & IN.READY)) this.phaseT = Math.min(this.phaseT, 0.3); if (this.phaseT <= 0) { this.phase = 'fight'; this.watch && this.say('go', {}); } return; }
    if (this.phase === 'ko') return this.between();
    const f = this.tick & 1, one = S[f], two = S[1 - f]; // the sides take turns in going first, so nobody wins ties by standing on the left
    this.clock -= DT; if (one.cool > 0) one.cool -= DT; if (two.cool > 0) two.cool -= DT; this.control(one); this.control(two); this.bench(one); this.bench(two); this.body(one.active); this.body(two.active); this.fly(); this.apart(S[0].active, S[1].active); this.fallen();
    if (this.phase === 'fight' && this.clock <= 0) this.finish('time');
  }
  listen(s, inp) { const hit = inp & ~s.prev & BUFFERED; s.prev = s.inp; s.inp = inp | 0; s.prev = inp | 0; if (hit) { s.buf = hit & -hit; s.bufT = s.buf >= IN.FIN ? 0.5 : 0.26; } }
  bench(s) { for (const f of s.team) if (f !== s.active && f.alive) this.rest(f); }
  rest(f) { f.energy = Math.min(f.maxEnergy, f.energy + M.benchEnergy * f.duel.energy * DT); if (f.gray > 0) { const n = Math.min(f.gray, f.maxHp * M.benchHeal * DT); f.gray -= n; f.hp = Math.min(f.maxHp, f.hp + n); } for (let i = 0; i < 4; i++) if (f.cds[i] > 0) f.cds[i] -= DT; if (f.freshT > 0) f.freshT -= DT; }
  /** A ring has fallen: a breath, a choice, then the next one comes in. */
  between() {
    this.phaseT -= DT; for (const s of this.sides) { if (s.active.alive) { this.settleDown(s.active); continue; } for (let i = 0; i < s.team.length; i++) if ((s.inp & SWAP[i]) && s.team[i].alive) s.pick = i; }
    const wait = this.sides.some((s) => !s.active.alive && s.pick < 0); if (this.phaseT > (wait ? 0 : 1.6)) return;
    for (const s of this.sides) if (!s.active.alive) { if (s.pick < 0) s.pick = s.team.findIndex((f) => f.alive); const from = s.active; s.slot = s.pick; s.pick = -1; s.active = s.team[s.slot]; const a = s.active, o = this.sides[1 - s.i].active; a.clear(); let ux = -o.pos.x, uz = -o.pos.z, l = len(ux, uz); if (l < 1) { ux = 0; uz = s.i ? 1 : -1; l = 1; } a.pos.x = clamp(o.pos.x + (ux / l) * 9, -M.radius * 0.7, M.radius * 0.7); a.pos.z = clamp(o.pos.z + (uz / l) * 9, -M.radius * 0.7, M.radius * 0.7); a.yaw = yawOf(o.pos.x - a.pos.x, o.pos.z - a.pos.z); a.iT = 1; a.freshT = 3; s.cool = 2; this.watch && this.say('enter', { side: s.i, a, from, forced: true }); if (this.aliveOf(s) === 1 && !s.last) this.lastOne(s); }
    this.phase = 'fight'; for (const s of this.sides) s.buf = 0;
  }
  settleDown(a) { a.vx = a.vz = 0; if (a.pos.y > 0) { a.vy -= 22 * DT; a.pos.y = Math.max(0, a.pos.y + a.vy * DT); } a.px = a.pz = 0; if (a.gray > 0) this.rest(a); }
  lastOne(s) { if (this.rules.size < 2) return; s.last = true; s.meter = Math.min(100, s.meter + M.last.meter); this.watch && this.say('last', { side: s.i, a: s.active }); }

  // ---- hands: what one side wants ----------------------------------------------------------------------------
  control(s) {
    const a = s.active, inp = s.inp; if (s.bufT > 0) { s.bufT -= DT; if (s.bufT <= 0) s.buf = 0; } if (!a.alive || a.enterT > 0) return; const T = a, d = inp & IN.MOVE;
    if (T.heldBy) { if (s.buf & (IN.DODGE | IN.ATTACK)) { T.heldT -= 0.055; s.buf = 0; } T.guard = false; return; }
    if (s.buf === IN.DODGE && !(T.stagT > 0 || a.status.freeze.t > 0 || a.status.lift.t > 0) && T.flinchT < 0.12) { const o = this.foe(a); let x = DIRX[d] || 0, z = DIRZ[d] || 0; if (!d) { if (o) { x = a.pos.x - o.pos.x; z = a.pos.z - o.pos.z; } else { x = -sin(a.yaw); z = -cos(a.yaw); } } if (this.dodge(a, x, z)) s.buf = 0; return; }
    if (s.buf >= IN.S1 && this.swap(s, s.buf === IN.S1 ? 0 : s.buf === IN.S2 ? 1 : 2)) { s.buf = 0; return; }
    if (a.stunned) { T.guard = false; return; }
    const A = T.act, free = !A || (A.phase === 'rec' && A.rt >= A.rec * (A.basic ? 0.3 : 0.7)), was = T.guard; T.guard = (inp & IN.GUARD) !== 0 && (!A || (A.basic && A.phase === 'rec')) && T.guardLeft > 0.02 && T.dodgeT > T.dodgeLen; if (T.guard && !was) { T.guardT = 0; if (A) this.endAct(A); this.watch && this.say('guard', { a }); }
    if (s.buf === IN.FIN) { if (this.finisher(s)) { s.buf = 0; return; } }
    else if (s.buf >= IN.A1 && s.buf <= IN.A4) { const i = s.buf === IN.A1 ? 0 : s.buf === IN.A2 ? 1 : s.buf === IN.A3 ? 2 : 3, m = a.kit[i]; if (m && (free || A.basic) && a.cds[i] <= 0 && a.energy >= m.cost) { s.buf = 0; if (A) this.endAct(A); this.cast(a, i, d); return; } }
    else if ((s.buf === IN.ATTACK || (inp & IN.ATTACK)) && !T.guard && (!A || (A.basic && A.phase === 'rec' && A.rt >= A.rec * 0.3) || free)) { s.buf = 0; if (A) this.endAct(A); this.basic(a); return; }
    if ((inp & IN.JUMP) && a.pos.y <= 0 && !T.act && !T.guard && a.status.root.t <= 0) { a.vy = 8; a.pos.y = 0.01; this.watch && this.say('jump', { a }); }
  }
  dodge(a, x, z) {
    if (a.dodgeCool > 0 || a.stamina < 12 || a.status.root.t > 0) return false; a.stamina -= 22; if (a.act) this.endAct(a.act); const l = len(x, z) || 1; a.dodgeX = x / l; a.dodgeZ = z / l; a.flinchT = 0; a.guard = false; a.dodgeT = 0; a.dodgeLen = 0.4; a.dodgeCool = 0.55; a.iT = Math.max(a.iT, 0.3); a.wasPerfect = false; a.combo = 0; this.watch && this.say('dodge', { a }); return true;
  }
  basic(a) { const L = a.combo3, i = a.combo % L.length, s = L[i], A = new Act(a, BASIC, CLAW, s.w * M.basicWind, s.a, s.r); A.basic = true; A.step = s; A.last = i === L.length - 1; a.combo = (i + 1) % L.length; a.comboT = 0.95; this.begin(a, A); this.count(a, 'basic'); return A; }
  cast(a, i, d) {
    const m = a.kit[i], K = kindOf(m); a.energy -= m.cost || 0; a.cds[i] = a.cdMax[i] = Math.max(0.4, (m.cool || 1) * 0.85); a.combo = 0; const A = new Act(a, m, K, K.wind * (M.wind[K.role] || 1.2), K.act, K.rec * M.rec); A.slot = i;
    if (m.kind === 'dash' && !(m.power > 0) && d) { A.dir.x = DIRX[d]; A.dir.z = DIRZ[d]; A.fixed = true; a.yaw = yawOf(A.dir.x, A.dir.z); } this.begin(a, A); this.count(a, m.kind, m); this.watch && this.say('cast', { a, move: m, A }); return A;
  }
  begin(a, A) { A.target = this.foe(a); A.serial = ++this.serial; a.act = A; a.guard = false; if (A.target && !A.fixed) this.aim(A); A.K.begin?.(this, A); this.watch && this.say('wind', { a, A }); }
  count(a, kind, m) { if (this.uses) { const k = m ? m.id : a.id + '_basic'; (this.uses[k] ||= { kind, n: 0, dmg: 0, id: a.id }).n++; } }
  /** All three rings of a side strike together. */
  finisher(s) {
    const a = s.active; if (!this.rules.finisher || s.meter < 100 || a.stunned || a.enterT > 0) return false; if (a.act) this.endAct(a.act); const m = a.fin, K = kindOf(m), A = new Act(a, m, K, Math.max(K.wind * 1.45, 0.62), K.act, K.rec * 1.2); A.finisher = true; A.big = true; s.meter = 0; s.tally.finishers++; a.iT = Math.max(a.iT, A.w + 0.2); this.hush = Math.round(0.8 * RATE); this.hushBy = a; this.begin(a, A); this.count(a, m.kind, m);
    let k = 0; const allies = []; for (const f of s.team) if (f !== a && f.alive) { allies.push(f); this.add({ k: P_FALL, side: s.i, a: f, cls: f.cls, x: 0, z: 0, r: 2.7, t: A.w + 0.3 + 0.42 * k++, warn: 0.5, power: f.fin.power * M.assist, kind: 'assist', heavy: true, stag: 14, kb: 8, seek: true, name: f.fin.name, A: null, build: 30 }); }
    this.watch && this.say('finisher', { a, move: m, A, allies }); return true;
  }
  /** The next ring jumps in with a strike; the old one goes to the bench to rest. */
  swap(s, i) {
    const a = s.active, b = s.team[i]; if (!b || b === a || !b.alive || s.cool > 0 || a.pinned || (a.act && a.act.phase === 'on')) return false; if (a.act) this.endAct(a.act); const o = this.foe(a); this.dropBody(a); s.slot = i; s.active = b; s.cool = M.swap; s.tally.swaps++; const x = a.pos.x, z = a.pos.z; b.clear(); b.pos.x = b.fx = x; b.pos.z = b.fz = z; b.yaw = a.yaw; let tx = x, tz = z; if (o) { const dx = o.pos.x - x, dz = o.pos.z - z, d = len(dx, dz) || 1, go = clamp(d - o.radius - b.radius - 0.9, 0, 7.5); tx = x + (dx / d) * go; tz = z + (dz / d) * go; b.yaw = yawOf(dx, dz); }
    b.ex = tx; b.ez = tz; b.enterT = b.enterLen = 0.44; b.iT = 0.62; b.strikeOnLand = true; b.freshT = 3; this.watch && this.say('swap', { side: s.i, a: b, from: a, x: tx, z: tz }); return true;
  }
  dropBody(a) { if (a.act) this.endAct(a.act); a.guard = false; a.shieldHp = 0; a.shieldT = 0; a.buffT = 0; a.buffAtk = a.buffSpd = 1; const o = this.sides[1 - a.side].active; if (o.heldBy === a) o.heldBy = null; for (const q of NAMES) if (a.status[q].t > 0) this.endStatus(a, q); a.vx = a.vz = a.px = a.pz = 0; }

  // ---- bodies ------------------------------------------------------------------------------------------------
  body(a) {
    if (!a.alive) return; const T = a, dt = DT; if (T.iT > 0) T.iT -= dt; T.hurtT += dt; T.dealtT += dt;
    if (T.enterT > 0) { T.enterT -= dt; const k = clamp(1 - T.enterT / T.enterLen); a.pos.x = T.fx + (T.ex - T.fx) * k; a.pos.z = T.fz + (T.ez - T.fz) * k; a.pos.y = 4 * k * (1 - k) * 2.2; if (T.enterT <= 0) { a.pos.y = 0; this.land(a); } return; }
    T.dodgeT += dt; if (T.dodgeCool > 0) T.dodgeCool -= dt; if (T.counterT > 0) T.counterT -= dt; if (T.freshT > 0) T.freshT -= dt; if (T.reactT > 0) T.reactT -= dt; if (T.comboT > 0 && (T.comboT -= dt) <= 0) T.combo = 0; if (T.flinchT > 0) T.flinchT -= dt; if (T.dragT > 0) T.dragT -= dt; if (T.slowT > 0) T.slowT -= dt; for (let i = 0; i < 4; i++) if (T.cds[i] > 0) T.cds[i] -= dt;
    a.energy = Math.min(100, a.energy + dt * M.regen * a.duel.energy * (a.team.last ? M.last.energy : 1)); T.stamina = Math.min(100, T.stamina + dt * (T.guard ? 10 : 24)); if (T.poise > 0) T.poise = Math.max(0, T.poise - dt * 9); else if (T.poise < 0) T.poise = Math.min(0, T.poise + dt * 14);
    if (T.stagT > 0) { T.stagT -= dt; if (T.stagT <= 0) { T.stag = 0; T.stagRest = 3; this.watch && this.say('stagger', { a, on: false }); } } else if (T.stagRest > 0) T.stagRest -= dt; else if (T.stag > 0 && T.hurtT > 3) T.stag = Math.max(0, T.stag - dt * 6);
    if (T.guard) T.guardT += dt; else T.guardLeft = Math.min(1, T.guardLeft + dt * 0.28); if (T.shieldT > 0 && (T.shieldT -= dt) <= 0) { if (T.shieldHp > 0) a.energy = Math.min(100, a.energy + 8); T.shieldHp = 0; this.watch && this.say('shield', { a, on: false }); } if (T.buffT > 0 && (T.buffT -= dt) <= 0) { T.buffAtk = T.buffSpd = 1; this.watch && this.say('buff', { a, on: false }); }
    this.tickStatus(a); if (!a.alive) return; if (T.heldBy && ((T.heldT -= dt) <= 0 || !T.heldBy.alive || !T.heldBy.act || T.heldBy.act.held !== a)) T.heldBy = null;
    if (T.dodgeT < T.dodgeLen) { const k = 1 - T.dodgeT / T.dodgeLen; this.drive(a, { x: T.dodgeX, z: T.dodgeZ }, ((4.2 + a.radius) / 0.4 / 0.78) * (0.35 + 1.3 * k * k) * dt); }
    const l = len(T.px, T.pz); if (l > 0.15) { this.shove(a, T.px * dt, T.pz * dt); T.px *= DAMP; T.pz *= DAMP; } else T.px = T.pz = 0;
    if (a.pos.y > 0 || a.vy > 0) { a.vy -= 22 * dt; a.pos.y += a.vy * dt; if (a.pos.y <= 0) { a.pos.y = 0; a.vy = 0; } }
    const s = a.team, d = s.inp & IN.MOVE, k = this.moveScale(a), want = d ? a.walk * k : 0, tx = (DIRX[d] || 0) * want, tz = (DIRZ[d] || 0) * want; a.vx += (tx - a.vx) * 0.34; a.vz += (tz - a.vz) * 0.34; if (a.vx * a.vx + a.vz * a.vz > 1e-4) this.shove(a, a.vx * dt, a.vz * dt);
    const o = this.foe(a); if (o && !T.act && !a.stunned && T.dodgeT > T.dodgeLen) this.turnBody(a, o, 13 * dt); if (T.act) this.run(T.act, dt * (T.dragT > 0 ? 0.45 : 1));
  }
  moveScale(a) { const s = a.status; if (a.stunned || s.root.t > 0 || a.dodgeT < a.dodgeLen) return 0; let k = a.buffSpd; const A = a.act; if (A) k *= A.K.moving ? 0 : A.basic ? 0.4 : A.phase === 'rec' ? 0.5 : 0.16; else if (a.guard) k *= 0.42; if (s.soak.t > 0) k *= 0.84; if (s.chill.t > 0) k *= 0.76; if (s.crush.t > 0) k *= 0.9; if (a.slowT > 0) k *= 0.8; return k; }
  turnBody(a, o, max) { a.yaw = wrap(a.yaw + clamp(wrap(yawOf(o.pos.x - a.pos.x, o.pos.z - a.pos.z) - a.yaw), -max, max)); }
  shove(a, x, z) { const p = a.pos, ox = p.x, oz = p.z; p.x += x; p.z += z; const m = M.radius - a.radius, d = len(p.x, p.z); if (d > m) { p.x *= m / d; p.z *= m / d; } return len(p.x - ox, p.z - oz); }
  drive(a, dir, dist, target) { if (dist <= 0) return false; if (target) { const gap = len(target.pos.x - a.pos.x, target.pos.z - a.pos.z) - a.radius - target.radius - 0.2; if (gap < dist) dist = Math.max(0, gap); } if (dist < 1e-4) return false; return this.shove(a, dir.x * dist, dir.z * dist) < dist * 0.45; }
  apart(a, b) { if (!a.alive || !b.alive || a.enterT > 0 || b.enterT > 0 || a.dodgeT < a.dodgeLen || b.dodgeT < b.dodgeLen || Math.abs(a.pos.y - b.pos.y) > 1.2) return; let dx = b.pos.x - a.pos.x, dz = b.pos.z - a.pos.z, d = len(dx, dz); const m = (a.radius + b.radius) * 0.95; if (d >= m) return; if (d < 1e-3) { dx = 1; dz = 0; d = 1; } const k = (m - d) * 0.5 / d; this.shove(a, -dx * k, -dz * k); this.shove(b, dx * k, dz * k); }
  land(a) { // the tag-in strike
    this.watch && this.say('land', { a }); if (!a.strikeOnLand) return; a.strikeOnLand = false; const o = this.foe(a), A = new Act(a, TAG, TAGK, 0, 0, 0); A.target = o; if (o) o.reactT = 0; this.count(a, 'tag', TAG); this.circle(A, a.pos, 3.4, { power: M.tag, kb: 6 });
  }

  // ---- actions -----------------------------------------------------------------------------------------------
  aim(A) { const t = A.target, a = A.actor; if (!t) return; a.yaw = yawOf(t.pos.x - a.pos.x, t.pos.z - a.pos.z); A.dir.x = sin(a.yaw); A.dir.z = cos(a.yaw); }
  faceTarget(A) { if (A.target && !A.target.alive) A.target = this.foe(A.actor); this.aim(A); }
  turn(A, max) { const t = A.target, a = A.actor; if (!t) return; if (A.phase === 'on') max *= M.track; this.turnBody(a, t, max); A.dir.x = sin(a.yaw); A.dir.z = cos(a.yaw); }
  ahead(A, d) { return { x: A.actor.pos.x + A.dir.x * d, y: A.actor.pos.y, z: A.actor.pos.z + A.dir.z * d }; }
  run(A, dt) {
    const a = A.actor; if (A.phase === 'wind') {
      A.t += dt; if (A.target !== this.sides[1 - a.side].active) A.target = this.foe(a); if (A.t < A.lockAt && !A.fixed && A.target) this.turn(A, dt * 16); if (A.t < A.w) return; A.phase = 'on'; A.at = 0;
      const go = (A.step ? A.step.go : A.K.lunge) || 0; if (go && a.status.root.t <= 0) { const t = A.target, gap = t ? len(t.pos.x - a.pos.x, t.pos.z - a.pos.z) - A.radius - t.radius - 0.5 : 99, l = (go < 0 ? go : clamp(Math.min(go * 1.15, gap), 0, 9)) * 6.5; a.px += A.dir.x * l; a.pz += A.dir.z * l; }
      this.watch && this.say('fire', { a, A }); A.K.fire?.(this, A);
    }
    if (A.phase === 'on') { A.at += dt; if (!A.dead) A.K.tick?.(this, A, dt); if (A.held) this.hold(A); if (A.at < A.act || a.act !== A) return; A.phase = 'rec'; A.rt = 0; A.K.end?.(this, A); return; }
    A.rt += dt; if (A.rt >= A.rec) this.endAct(A);
  }
  endAct(A) { if (A.phase === 'on') A.K.end?.(this, A); A.dead = true; if (A.actor.act === A) A.actor.act = null; if (A.held) { A.held.heldBy = null; A.held = null; } this.watch && this.say('end', { a: A.actor, A }); }

  // ---- hit shapes (called by the shared move kinds) ----------------------------------------------------------
  arc(A, o) { const a = A.actor, b = this.foe(a); if (!b) return; const dx = b.pos.x - a.pos.x, dz = b.pos.z - a.pos.z, d = len(dx, dz); if (d - b.radius > o.r || Math.abs(b.pos.y - a.pos.y) > 2.4) return; if (d > b.radius + 0.3 && Math.abs(wrap(yawOf(dx, dz) - yawOf(A.dir.x, A.dir.z))) > o.half + b.radius / d) return; this.strike(A, b, o); }
  circle(A, p, r, o) { const b = this.foe(A.actor); if (!b || len(b.pos.x - p.x, b.pos.z - p.z) - b.radius * 0.8 > r || (o.ground && this.hop(b))) return; this.strike(A, b, o, p); }
  line(A, l, w, o) { const a = A.actor, b = this.foe(a); if (!b) return; const dx = b.pos.x - a.pos.x, dz = b.pos.z - a.pos.z, f = dx * A.dir.x + dz * A.dir.z, s = Math.abs(dx * A.dir.z - dz * A.dir.x); if (f < -0.3 || f > l + b.radius || s > w + b.radius * 0.85) return; this.strike(A, b, o); }
  touch(A, r, o) { const a = A.actor, b = this.foe(a); if (b && len(b.pos.x - a.pos.x, b.pos.z - a.pos.z) < r + b.radius && b.pos.y < 2.2) this.strike(A, b, o); }
  hop(b) { return b.pos.y > 0.7; }
  strike(A, b, o, at) { if (!(o.power > 0) || A.hits.has(b)) return 0; A.hits.add(b); const K = A.K, s = A.step; return this.hit(A.actor, b, { power: o.power * (A.finisher ? M.finisher : 1), cls: A.cls, stag: (s ? s.stag : K.stag) * (o.tick ? 0.6 : 1), kb: o.kb ?? (s ? s.kb : K.kb), heavy: s ? !!s.heavy : !!K.heavy || A.finisher, hard: !!K.hard, tick: !!o.tick, beam: !!o.beam, at: at || null, basic: A.basic, finisher: A.finisher, move: A.move, proj: null }); }

  // ---- the hit itself ----------------------------------------------------------------------------------------
  hit(from, to, o) {
    if (!to.alive || !(o.power > 0) || to.enterT > 0) return 0; if (to.iT > 0 && !o.sure) { this.missed(to, from, o); return 0; }
    const sx = o.at ? o.at.x : from.pos.x, sz = o.at ? o.at.z : from.pos.z; let kx = to.pos.x - sx, kz = to.pos.z - sz, kl = len(kx, kz); if (kl < 0.05) { kx = sin(from.yaw); kz = cos(from.yaw); kl = 1; } kx /= kl; kz /= kl;
    const eff = this.effect(o.cls, to), st = to.status, sf = from.status; let n = o.power * from.atk * from.buffAtk * (from.team.last ? M.last.atk : 1) * M.dmg / to.def * eff * this.dice.in(0.95, 1.05), crit = false, word = '', punish = false;
    if (st.hex.t > 0) n *= 1.18; if (st.shock.t > 0) n *= 1.1; if (sf.charm.t > 0) n *= 0.68; if (sf.dazzle.t > 0) n *= 0.82;
    if (from.counterT > 0 && !o.tick) { n *= TUNE.counter; crit = true; word = 'Counter'; from.counterT = 0; } else if (to.stagT > 0) { n *= TUNE.staggered; crit = !o.tick; } else if (!o.tick && this.dice.next() < 0.05) { n *= TUNE.crit; crit = true; }
    const P = to.act; if (P && P.phase === 'rec' && !P.basic && to.stagT <= 0 && !o.tick) { punish = true; n *= TUNE.punish; word ||= 'Punish'; }
    if (to.guard && !o.hard && !o.sure && Math.abs(wrap(yawOf(-kx, -kz) - to.yaw)) < 1.75) { if (to.guardT < TUNE.timing && !o.tick) return this.perfectGuard(to, from, o); return this.blocked(to, from, n, o, kx, kz); }
    let re = null, mark = null; if (to.marks > 0 && to.reactT <= 0 && !o.noReact && (!o.tick || o.beam) && (re = reactionOn(to, o.cls, o.heavy && !o.tick))) { mark = { stacks: to.status[re.on].stacks }; to.reactT = M.reactRest; n *= re.mult; crit ||= !!re.crit; word = re.name; this.endStatus(to, re.on); }
    const out = this.apply(to, n, { cls: o.cls, from, crit, word, eff, stag: o.stag * (crit ? 1.25 : 1) * (punish ? 1.4 : 1) * (st.crush.t > 0 ? 1.5 : 1) * (o.cls === 'earth' ? 1.25 : 1) * (eff > 1 ? 1.1 : eff < 1 ? 0.92 : 1), kb: o.kb || 0, kx, kz, tick: o.tick, heavy: o.heavy, build: re ? 0 : o.build ?? o.power * (o.basic ? 0.55 : o.finisher ? 0.6 : 1.15) * M.build, basic: o.basic, finisher: o.finisher, move: o.move, dot: false });
    if (P && to.act === P && P.phase === 'wind' && !P.basic && !P.K.heavy && !P.finisher && !o.tick && (o.heavy || word === 'Counter') && to.alive) { this.endAct(P); to.flinchT = Math.max(to.flinchT, 0.5); this.watch && this.say('flinch', { a: to, word: 'Interrupted' }); }
    if (re) { from.team.tally.links++; this.watch && this.say('reaction', { a: to, from, id: re.id, name: re.name, text: re.text, cls: o.cls }); re.run(this, from, to, clamp(o.power / 25, 0.6, 1.6), mark); } return out;
  }
  apply(to, n, o) {
    const T = to, from = o.from; if (n < 1) n = 1; if (T.shieldHp > 0) { const k = Math.min(T.shieldHp, n); T.shieldHp -= k; n -= k; T.hurtT = 0; if (T.shieldHp <= 0) { T.shieldT = 0; this.watch && this.say('shield', { a: to, on: false, broken: true }); T.stag += T.shieldMax > 0 ? 8 : 0; } else this.watch && this.say('shieldhit', { a: to, kx: o.kx, kz: o.kz }); if (n < 1) { this.credit(from, o, 0, k); return 0; } }
    n = Math.round(n); const dealt = Math.min(to.hp, n); to.hp -= dealt; to.gray = Math.min(to.maxHp - to.hp, to.gray + dealt * M.gray); T.hurtT = 0;
    if (from) { from.dealtT = 0; this.credit(from, o, dealt, 0); if (to.status.shade.t > 0 && dealt > 0 && from.alive) this.mendUp(from, dealt * 0.12, true); if (!o.tick) from.energy = Math.min(100, from.energy + (o.basic ? 5.5 : 1.5)); const a = from.team, b = to.team, k = dealt / to.maxHp; if (!o.finisher) a.meter = Math.min(100, a.meter + k * 42); b.meter = Math.min(100, b.meter + k * 52); a.tally.dealt += dealt; b.tally.taken += dealt; }
    if (!o.tick) to.energy = Math.min(100, to.energy + 2.5); this.watch && this.say('hit', { a: to, from, n, cls: o.cls, crit: o.crit, word: o.word, eff: o.eff, tick: o.tick, heavy: o.heavy, dot: o.dot, kx: o.kx, kz: o.kz, finisher: o.finisher }); if (to.hp <= 0) { to.hp = 0; to.alive = false; to.gray = 0; this.lastHit = { by: from, move: o.move }; return n; }
    if (o.stag && T.stagT <= 0 && T.stagRest <= 0) { T.stag += o.stag * 0.62; if (T.stag >= M.stag + to.mass * 14) this.stagger(to, M.stagTime); }
    if (o.build && o.cls) this.addBuild(to, o.cls, o.build, from); const kb = o.kb / Math.max(0.7, to.mass * 1.3) * (T.act && T.act.K.heavy ? 0.3 : 1); if (kb > 0.2 && to.status.root.t <= 0) { T.px += o.kx * kb * 1.5; T.pz += o.kz * kb * 1.5; }
    if (!o.tick && T.stagT <= 0) { T.poise += (o.stag || 0) * (o.crit ? 1.4 : 1); if (T.poise >= M.poise + to.mass * 8 && !(T.act && (T.act.K.heavy || T.act.finisher))) { T.poise = -M.poise * 1.1; if (T.act) this.endAct(T.act); T.guard = false; T.flinchT = Math.max(T.flinchT, 0.38); this.watch && this.say('flinch', { a: to }); } }
    if (!o.tick && (o.heavy || o.crit)) this.stop = Math.max(this.stop, o.finisher ? 3 : 2); return n;
  }
  // what the reactions of js/combat/reactions.js ask for
  pressure(a, n) { if (!a.alive || a.stagT > 0 || a.stagRest > 0) return; a.stag += n * 0.7; if (a.stag >= M.stag + a.mass * 14) this.stagger(a, M.stagTime); }
  blast(f, t, r, power, cls, o = {}) { this.watch && this.say('blast', { a: t, r, cls }); if (t.alive) this.apply(t, power * (o.self ? 0.8 : 0.4) * f.atk * M.dmg / t.def, { cls, from: f, crit: false, word: '', eff: 1, stag: 4, kb: 0, kx: 0, kz: 0, tick: true, heavy: false, build: 0, basic: false, finisher: false, move: REACTION, dot: false }); }
  chainTo(f, t, r, n, power, cls) { this.blast(f, t, 3, power, cls); }
  toGround(a) { if (a.pos.y > 0) { a.pos.y = 0; a.vy = 0; } if (a.status.lift.t > 0) this.endStatus(a, 'lift'); }
  strip(a) { if (a.shieldHp > 0) { a.shieldHp = 0; a.shieldT = 0; this.watch && this.say('shield', { a, on: false, broken: true }); } if (a.buffT > 0) { a.buffT = 0; a.buffAtk = a.buffSpd = 1; this.watch && this.say('buff', { a, on: false }); } }
  mendSide(f, n) { for (const b of f.team.team) if (b.alive) this.mendUp(b, n * b.help * (b === f ? 1 : 0.5), b !== f); }
  mud(f, t, r, time, power) { this.add({ k: P_POOL, side: f.side, a: f, A: { finisher: false }, cls: 'water', x: t.pos.x, z: t.pos.z, r: Math.min(r, 3.6), power, life: time, t: 0.6, move: REACTION }); }
  credit(from, o, dealt, soaked) { if (this.uses && o.move) { const k = o.basic ? from.id + '_basic' : o.move.id, u = (this.uses[k] ||= { kind: o.move.kind || 'dot', n: 0, dmg: 0, id: from.id }); u.dmg += dealt + soaked; } }
  stagger(a, t) { if (a.act) this.endAct(a.act); a.guard = false; a.stagT = t; a.poise = 0; a.flinchT = 0; this.stop = Math.max(this.stop, 3); this.watch && this.say('stagger', { a, on: true, time: t }); }
  blocked(to, from, n, o, kx, kz) { const k = Math.max(1, Math.round(n * (TUNE.guard ?? 0.22))), cost = clamp((n / to.maxHp) * 1.9 * M.hp, 0.02, 0.6) * (o.heavy ? 1.3 : 1); to.guardLeft -= cost; to.hp = Math.max(1, to.hp - k); to.hurtT = 0; to.px += kx * (o.kb || 2) * 0.6; to.pz += kz * (o.kb || 2) * 0.6; this.watch && this.say('block', { a: to, from, n: k, kx, kz }); if (to.guardLeft <= 0) { to.guardLeft = 0; to.guard = false; to.flinchT = 0.95; this.watch && this.say('broken', { a: to }); } return k; }
  perfectGuard(to, from, o) { to.counterT = 2.2; to.guardLeft = Math.min(1, to.guardLeft + 0.25); to.energy = Math.min(100, to.energy + 12); to.iT = Math.max(to.iT, 0.25); to.team.tally.perfect++; to.team.meter = Math.min(100, to.team.meter + 5); this.stop = Math.max(this.stop, 3); this.watch && this.say('perfect', { a: to, from, guard: true }); if (!o.proj && from.alive && from.stagT <= 0 && !o.finisher) { from.stag += 24; if (from.stag >= M.stag + from.radius * 14 && from.stagRest <= 0) this.stagger(from, M.stagTime); else { if (from.act && !from.act.K.moving) this.endAct(from.act); from.flinchT = Math.max(from.flinchT, 0.62); this.watch && this.say('flinch', { a: from }); } } return -1; }
  missed(to, from, o) { if (o.tick || to.wasPerfect || to.dodgeT > 0.26 || to.dodgeT >= to.dodgeLen) return; to.wasPerfect = true; to.counterT = 2.2; to.iT = Math.max(to.iT, 0.36); to.dodgeCool = 0; to.energy = Math.min(100, to.energy + 12); to.stamina = Math.min(100, to.stamina + 18); to.team.tally.perfect++; to.team.meter = Math.min(100, to.team.meter + 5); if (from.alive) from.dragT = 0.6; this.watch && this.say('perfect', { a: to, from, guard: false }); }
  mendUp(a, n, quiet) { if (!a.alive) return 0; if (a.status.venom.t > 0) n *= 0.6; n = Math.round(Math.min(a.maxHp - a.hp, n)); if (n <= 0) return 0; a.hp += n; a.gray = Math.min(a.gray, a.maxHp - a.hp); if (!quiet) this.watch && this.say('heal', { a, n }); return n; }

  // ---- statuses ----------------------------------------------------------------------------------------------
  addBuild(a, cls, n, by) { const S = STATUS[cls]; if (!S) return; const q = S.name, s = a.status[q]; if (s.t > 0 && q !== 'chill' && q !== 'venom') return; const b = (a.build[q] += n / a.resist[q]); if (b < S.need) return; a.build[q] = 0; a.resist[q] = Math.min(3.2, a.resist[q] * 1.15); if (q === 'chill' && s.t > 0) { this.endStatus(a, 'chill'); this.setStatus(a, 'freeze', by); } else this.setStatus(a, q, by); }
  setStatus(a, q, by, time) {
    if (!a.alive || a.enterT > 0) return;
    const S = q === 'freeze' ? STATUS.freeze : STATUS[STATUS_CLASS[q]], dur = (time || S.time) * (HARD[q] ? 0.6 : 0.8), s = a.status[q]; if (s.t > 0) { s.t = Math.max(s.t, dur); s.stacks = Math.min(4, s.stacks + 1); s.by = by; return; } s.t = s.dur = dur; a.marks++; s.stacks = 1; s.by = by; s.next = 0.5; s.power = by ? by.atk * M.dmg : 1;
    if (q === 'freeze' || q === 'lift') { if (a.act) this.endAct(a.act); a.guard = false; } if (q === 'lift') a.vy = 7; if (q === 'shock' && !(a.act && a.act.K.heavy)) { if (a.act) this.endAct(a.act); a.flinchT = Math.max(a.flinchT, 0.25); } this.watch && this.say('status', { a, name: q, word: S.word, on: true, time: dur });
  }
  endStatus(a, q) { a.status[q].t = 0; a.marks--; this.watch && this.say('status', { a, name: q, on: false }); }
  tickStatus(a) {
    if (!a.marks) return; const st = a.status; for (let i = 0; i < NAMES.length; i++) { const q = NAMES[i], s = st[q]; if (s.t <= 0) continue; s.t -= DT; if (s.t <= 0) { this.endStatus(a, q); continue; } if (q === 'hex') { a.energy = Math.max(0, a.energy - 4 * DT); continue; } if (q !== 'burn' && q !== 'venom' && q !== 'shock') continue; s.next -= DT; if (s.next > 0) continue;
      if (q === 'shock') { s.next = 1.3; if (!(a.act && a.act.K.heavy) && this.dice.next() < 0.4) { if (a.act) this.endAct(a.act); a.flinchT = Math.max(a.flinchT, 0.18); } continue; } s.next = q === 'burn' ? 0.5 : 0.8; const n = ((q === 'burn' ? 2.4 : 1.5 * s.stacks) * s.power) / a.def; this.apply(a, n, { cls: STATUS_CLASS[q], from: s.by, crit: false, word: '', eff: 1, stag: 0, kb: 0, kx: 0, kz: 0, tick: true, heavy: false, build: 0, basic: false, finisher: false, move: DOT, dot: true }); if (!a.alive) return; }
  }

  // ---- the parts moves are made of ---------------------------------------------------------------------------
  add(t) { t.id = ++this.serial; t.age = 0; t.dead = false; this.things.push(t); this.watch && this.say('thing', { th: t }); return t; }
  spot(A, spread) { const t = A.target && A.target.alive ? A.target : this.foe(A.actor), a = A.actor; let x, z; if (t) { x = t.pos.x + t.vx * 0.3; z = t.pos.z + t.vz * 0.3; } else { x = a.pos.x + A.dir.x * 7; z = a.pos.z + A.dir.z * 7; } if (spread) { const y = this.dice.next() * TAU, r = Math.sqrt(this.dice.next()) * spread; x += sin(y) * r; z += cos(y) * r; } return { x, z }; }
  shoot(A, o) { const a = A.actor, yaw = yawOf(A.dir.x, A.dir.z) + (o.spread || 0), sp = o.speed * M.shot, f = o.from, x = f ? f.x : a.pos.x + sin(yaw) * a.radius, z = f ? f.z : a.pos.z + cos(yaw) * a.radius; return this.add({ k: P_FLY, side: a.side, a, A, cls: A.cls, x, y: f ? f.y : a.height * 0.7, z, vx: sin(yaw) * sp, vz: cos(yaw) * sp, speed: sp, r: o.r, home: (o.home || 0) * M.home, life: ((A.move.range || 24) * 1.35) / sp, power: o.power * (A.finisher ? M.finisher : 1), stag: o.stag ?? (A.step ? A.step.stag : A.K.stag), kb: o.kb ?? A.K.kb, light: !!o.light, heavy: !!o.heavy, basic: A.basic, finisher: A.finisher, move: A.move, look: o.look || 'bolt', size: o.size || 1 }); }
  front(A, o) { const p = A.actor.pos; return this.add({ k: P_FRONT, side: A.actor.side, a: A.actor, A, cls: A.cls, x: p.x, z: p.z, yaw: yawOf(A.dir.x, A.dir.z), r: 1, range: Math.min(o.range, 18), half: o.half, speed: o.speed * 0.86, power: o.power }); }
  rain(A, o) { this.add({ k: P_RAIN, side: A.actor.side, a: A.actor, A, cls: A.cls, x: 0, z: 0, n: o.n, i: 0, gap: o.gap, t: 0, o }); }
  trap(A, o) { for (let i = 0; i < o.n; i++) { const p = this.spot(A, 0), y = yawOf(A.dir.x, A.dir.z) + (i - 1) * 1.9, q = i === 0 ? 0 : 2.9; this.add({ k: P_TRAP, side: A.actor.side, a: A.actor, A, cls: A.cls, x: p.x + sin(y) * q, z: p.z + cos(y) * q, r: o.r, power: o.power, life: o.life, move: A.move }); } }
  pool(A, o) { const p = this.spot(A, 0); this.add({ k: P_POOL, side: A.actor.side, a: A.actor, A, cls: A.cls, x: p.x, z: p.z, r: o.r, power: o.power, life: o.life, t: 0.35, move: A.move }); }
  summon(A, o) { for (let i = 0; i < o.n; i++) this.add({ k: P_ORB, side: A.actor.side, a: A.actor, A, cls: A.cls, x: A.actor.pos.x, y: 1.5, z: A.actor.pos.z, i, n: o.n, power: o.power, home: 0 }); }
  shield(a, cls, n, t) { a.shieldHp = a.shieldMax = n; a.shieldT = t; a.shieldCls = cls; this.watch && this.say('shield', { a, on: true, time: t }); }
  mend(A, n) { this.mendUp(A.actor, n); }
  buff(a, cls, o) { a.buffT = o.time; a.buffAtk = o.atk; a.buffSpd = o.spd; this.watch && this.say('buff', { a, on: true, time: o.time }); }
  seize(A, r) {
    const a = A.actor, b = this.foe(a); if (!b || A.hits.has(b)) return; const dx = b.pos.x - a.pos.x, dz = b.pos.z - a.pos.z; if (len(dx, dz) - b.radius > r || b.pos.y > 1.6 || Math.abs(wrap(yawOf(dx, dz) - yawOf(A.dir.x, A.dir.z))) > 1) return; A.hits.add(b); if (b.iT > 0) { this.missed(b, a, NOTICK); return; } if (b.heldBy || (b.act && b.act.finisher)) return;
    if (b.act) this.endAct(b.act); b.guard = false; const t = clamp(0.45 + A.move.power / 42, 0.6, 1.2); b.heldBy = a; b.heldT = t + 0.25; A.held = b; A.act = A.at + t; A.next = A.at + 0.1; A.n = 0; this.watch && this.say('grab', { a, target: b, time: t });
  }
  hold(A) { const a = A.actor, b = A.held; if (b.heldBy !== a || !b.alive) { A.held = null; A.at = A.act; return; } const r = A.radius + b.radius + 0.15; b.pos.x += (a.pos.x + A.dir.x * r - b.pos.x) * 0.3; b.pos.z += (a.pos.z + A.dir.z * r - b.pos.z) * 0.3; const base = { cls: A.cls, at: null, basic: false, finisher: A.finisher, move: A.move, sure: true, proj: null }; if (A.at >= A.next) { A.next += 0.27; this.hit(a, b, { ...base, power: A.move.power / 6, stag: 3, kb: 0, tick: true, heavy: false, hard: false }); } if (A.at >= A.act - 0.035 && b.alive) { b.heldBy = null; A.held = null; this.hit(a, b, { ...base, power: A.move.power * 0.45, stag: 18, kb: A.K.kb, tick: false, heavy: true, hard: true }); this.watch && this.say('throw', { a, target: b }); } }
  bonk(a) { a.stag += M.stag * 0.22; this.watch && this.say('bonk', { a }); if (a.stag >= M.stag + a.mass * 14 && a.stagT <= 0) this.stagger(a, M.stagTime); }
  play() {} look() {} crack() {} trail() { return null; } blink(A, on) { this.watch && this.say('blink', { a: A.actor, on }); } unseen() {} sound() {} shake() {} later() {} number() {}

  fly() {
    const L = this.things; for (let i = 0; i < L.length; i++) { const t = L[i]; if (!t.dead) this.move(t); } let n = 0; for (let i = 0; i < L.length; i++) if (!L[i].dead) L[n++] = L[i]; L.length = n;
  }
  end(t, hit) { t.dead = true; this.watch && this.say('gone', { th: t, hit: !!hit }); }
  move(t) {
    const dt = DT, b = this.sides[1 - t.side].active, ok = b.alive && b.enterT <= 0; t.age += dt; switch (t.k) {
      case P_FLY: {
        if (t.age > t.life) return this.end(t); if (t.home && ok) { const y = yawOf(t.vx, t.vz), w = wrap(yawOf(b.pos.x - t.x, b.pos.z - t.z) - y); if (Math.abs(w) < 1.7) { const q = y + clamp(w, -t.home * dt, t.home * dt); t.vx = sin(q) * t.speed; t.vz = cos(q) * t.speed; } } t.x += t.vx * dt; t.z += t.vz * dt; t.y += (1 - t.y) * 0.08; if (len(t.x, t.z) > M.radius + 3) return this.end(t);
        if (!ok || b === t.last) return; const dx = b.pos.x - t.x, dz = b.pos.z - t.z, r = t.r + b.radius, vv = t.speed * dt; // the step is long next to the target, so look at the whole way of this step
        const along = clamp((dx * -t.vx + dz * -t.vz) / (t.speed || 1), 0, vv), ex = dx + (t.vx / t.speed) * along, ez = dz + (t.vz / t.speed) * along; if (len(ex, ez) > r) return;
        const g = this.hit(t.a, b, { power: t.power, cls: t.cls, stag: t.stag, kb: t.kb, heavy: t.heavy, hard: false, tick: false, at: { x: t.x - t.vx, z: t.z - t.vz }, basic: t.basic, finisher: t.finisher, move: t.move, proj: t }); if (g === -1) { t.side = b.side; t.a = b; t.last = null; t.vx *= -1.25; t.vz *= -1.25; t.speed *= 1.25; t.power *= 1.3; t.age = 0; this.watch && this.say('reflect', { th: t, a: b }); return; } if (g === 0 && b.iT > 0) { t.last = b; return; } return this.end(t, true); }
      case P_FRONT: { t.r += t.speed * dt; if (ok && !t.A.hits.has(b)) { const dx = b.pos.x - t.x, dz = b.pos.z - t.z, d = len(dx, dz); if (Math.abs(d - t.r) < 0.9 + b.radius * 0.7 && Math.abs(wrap(yawOf(dx, dz) - t.yaw)) < t.half + b.radius / Math.max(d, 1) && !this.hop(b)) this.strike(t.A, b, { power: t.power }, t); } if (t.r > t.range) this.end(t); return; }
      case P_FALL: { t.t -= dt; if (t.seek && t.t <= t.warn) { t.seek = false; t.x = b.pos.x + b.vx * 0.2; t.z = b.pos.z + b.vz * 0.2; this.watch && this.say('aim', { th: t }); } if (t.t > 0) return; if (ok && len(b.pos.x - t.x, b.pos.z - t.z) - b.radius * 0.8 < t.r) this.hit(t.a, b, { power: t.power, cls: t.cls, stag: t.stag, kb: t.kb, heavy: t.heavy, hard: false, tick: false, at: t, basic: false, finisher: t.kind === 'assist' || t.finisher, move: t.move || ASSIST, proj: t, build: t.build }); return this.end(t, true); }
      case P_RAIN: { if (!t.a.alive || this.sides[t.side].active !== t.a) return this.end(t); t.t -= dt; while (t.t <= 0 && t.i < t.n) { const p = this.spot(t.A, t.i % 2 ? 4.5 : 0.3); this.add({ k: P_FALL, side: t.side, a: t.a, cls: t.cls, x: p.x, z: p.z, r: t.o.r, t: t.o.delay, warn: t.o.delay, power: t.o.power * (t.A.finisher ? M.finisher : 1), kind: 'rain', heavy: false, stag: t.A.K.stag, kb: t.A.K.kb, seek: false, name: '', A: t.A, move: t.A.move, finisher: t.A.finisher, build: undefined }); t.i++; t.t += t.gap; } if (t.i >= t.n) this.end(t); return; }
      case P_TRAP: { if (t.age > t.life) return this.end(t); if (t.age < 0.6 || !ok || b.iT > 0 || this.hop(b) || len(b.pos.x - t.x, b.pos.z - t.z) > t.r + b.radius * 0.5) return; this.hit(t.a, b, { power: t.power, cls: t.cls, stag: 14, kb: 1, heavy: false, hard: true, tick: false, at: t, basic: false, finisher: t.A.finisher, move: t.move, proj: t, build: 45 }); return this.end(t, true); }
      case P_POOL: { if (t.age > t.life) return this.end(t); if ((t.t -= dt) > 0) return; t.t = 0.5; if (ok && !this.hop(b) && len(b.pos.x - t.x, b.pos.z - t.z) < t.r) { b.slowT = 0.6; this.hit(t.a, b, { power: t.power, cls: t.cls, stag: 2, kb: 0, heavy: false, hard: true, tick: true, at: t, basic: false, finisher: t.A.finisher, move: t.move, proj: t, build: 9 }); } return; }
      case P_ORB: { const a = t.a; if (!a.alive || this.sides[t.side].active !== a) return this.end(t); const w = (t.i / t.n) * TAU + t.age * 2.4, r = 1.3 + a.radius; t.x = a.pos.x + sin(w) * r; t.z = a.pos.z + cos(w) * r; t.y = a.height * 0.85; if (t.age < 0.9 + t.i * 0.6) return; if (!ok) { if (t.age > 8) this.end(t); return; } const dx = b.pos.x - t.x, dz = b.pos.z - t.z, d = len(dx, dz) || 1, A = { actor: a, cls: t.cls, dir: { x: dx / d, z: dz / d }, move: t.A.move, K: t.A.K, step: null, basic: false, finisher: t.A.finisher }; this.shoot(A, { from: t, power: t.power, speed: 24, r: 0.45, home: 4, look: 'orb', light: true }); return this.end(t, true); }
    }
  }

  // ---- falling, winning --------------------------------------------------------------------------------------
  fallen() {
    const S = this.sides; let any = false; for (const s of S) { const a = s.active; if (a.alive) continue; any = true; this.dropBody(a); S[1 - s.i].tally.kos++; this.watch && this.say('faint', { a, by: this.lastHit?.by, move: this.lastHit?.move }); } if (!any) return;
    const n0 = this.aliveOf(S[0]), n1 = this.aliveOf(S[1]); if (!n0 || !n1) return this.finish('ko'); this.phase = 'ko'; this.phaseT = 4.2; for (const s of S) { s.buf = 0; if (s.active.act) this.endAct(s.active.act); s.active.guard = false; } for (const t of this.things) if (t.side !== undefined) this.end(t); this.things.length = 0;
  }
  score(s) { let n = 0; for (const f of s.team) if (f.alive) n += 1 + f.hp / f.maxHp; return n; }
  finish(why) { const a = this.score(this.sides[0]), b = this.score(this.sides[1]), w = Math.abs(a - b) < 1e-9 ? -1 : a > b ? 0 : 1; this.phase = 'over'; this.result = { winner: w, why, time: settle(this.time), ticks: this.tick, score: [settle(a), settle(b)] }; this.watch && this.say('over', { result: this.result }); }
  giveUp(side) { if (this.phase === 'over') return; this.phase = 'over'; this.result = { winner: 1 - side, why: 'gave up', time: settle(this.time), ticks: this.tick, score: [this.score(this.sides[0]), this.score(this.sides[1])] }; this.watch && this.say('over', { result: this.result }); }

  /** Fingerprint of everything that can change the future of this match. */
  hash() {
    let h = 0x811c9dc5; h = mixIn(h, this.tick); h = mixIn(h, this.dice.s); h = mixIn(h, this.clock); h = mixIn(h, this.things.length);
    for (const s of this.sides) { h = mixIn(h, s.slot); h = mixIn(h, s.meter); h = mixIn(h, s.cool); for (const f of s.team) { h = mixIn(h, f.hp); h = mixIn(h, f.gray); h = mixIn(h, f.energy); h = mixIn(h, f.pos.x); h = mixIn(h, f.pos.y); h = mixIn(h, f.pos.z); h = mixIn(h, f.yaw); h = mixIn(h, f.stag); h = mixIn(h, f.poise); h = mixIn(h, f.guardLeft); h = mixIn(h, f.stamina); h = mixIn(h, f.act ? f.act.serial * 4 + f.act.t : 0); } } for (const t of this.things) { h = mixIn(h, t.x); h = mixIn(h, t.z); } return h >>> 0;
  }
}
const DAMP = 0.80516, BASIC = { id: 'basic', name: 'Strike', kind: 'basic', power: 0, cost: 0, cool: 0, range: 20, stage: 1 }, TAG = { id: 'tag', name: 'Tag-in strike', kind: 'tag', power: 0, cost: 0, cool: 0, range: 4, stage: 1 }, TAGK = { stag: 16, kb: 5, heavy: true, hard: false }, DOT = { id: 'dot', name: '', kind: 'status', power: 0 }, REACTION = { id: 'reaction', name: '', kind: 'reaction', power: 0 }, ASSIST = { id: 'assist', name: 'Assist', kind: 'assist', power: 0 }, NOTICK = { tick: false };

// The shared move kinds call their fighting system by name. If one asks for something this engine has never heard of, it is skipped with one line in the console instead of stopping a match.
{ const known = Match.prototype; for (const [k, K] of Object.entries(KINDS)) for (const f of ['begin', 'fire', 'tick', 'end']) if (typeof K[f] === 'function') for (const q of String(K[f]).matchAll(/\bC\.(\w+)\s*\(/g)) if (!(q[1] in known)) { known[q[1]] = () => null; (Match.unknown ||= []).push(`${k}.${f} uses ${q[1]}`); } }
