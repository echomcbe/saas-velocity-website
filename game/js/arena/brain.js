// The computer's head for team battles. It sees the match, waits as long as a person would need to react, and then answers with the same inputs a person has:
// nothing here can touch the match itself, so it cannot cheat. A style (how someone likes to fight) bends every choice; that is what makes a friend's echo feel like them.
import { IN, DT, M, THING, dirBits, reactionOn } from './engine.js';
import { KINDS } from '../combat/moves.js';
import { Dice, yawOf, len, clamp, wrap, sin, cos } from './fixed.js';

// react = seconds before it can answer something new, see = how often it notices, perfect = how often the timing is spot on, gap = pause between attacks, noise = how random its choices are,
// team = how often it thinks about swapping well, save = patience with energy, hold = waits for the right moment with the great strike
export const SKILLS = {
  1: { name: 'Learner', react: 0.42, see: 0.32, perfect: 0.04, gap: [0.65, 1.5], noise: 0.5, team: 0.25, save: 0.1, hold: 0.1, combo: 0.6 },
  2: { name: 'Fighter', react: 0.29, see: 0.55, perfect: 0.13, gap: [0.28, 0.85], noise: 0.28, team: 0.6, save: 0.5, hold: 0.5, combo: 0.8 },
  3: { name: 'Champion', react: 0.2, see: 0.8, perfect: 0.32, gap: [0.08, 0.36], noise: 0.12, team: 0.95, save: 0.9, hold: 0.85, combo: 0.95 },
};
/** Every value 0..1, 0.5 is the middle. moves: how much each of the four chosen moves is liked, per ring. */
export const EVEN = { push: 0.5, guard: 0.5, jump: 0.35, far: 0.5, swap: 0.5, power: 0.5, hold: 0.5, circle: 0.5, moves: null };
const ABIL = [IN.A1, IN.A2, IN.A3, IN.A4], SWAP = [IN.S1, IN.S2, IN.S3];
// what works against each kind: d dodge, g guard, j jump over it, o out of the way
const ANSWER = { bite: 'dg', slash: 'gd', slam: 'dj', charge: 'dd', beam: 'gd', wave: 'jg', burst: 'jd', grab: 'dd', dash: 'dg', basic: 'gg' };
const WORTH = { bite: 1.05, slash: 1, slam: 0.95, charge: 0.9, bolt: 1, volley: 0.95, beam: 0.95, wave: 0.9, rain: 0.8, burst: 0.95, trap: 0.75, pool: 0.75, grab: 1.05, dash: 0.8, summon: 0.95 };

export class TeamBrain {
  constructor(side, o = {}) {
    this.side = side; this.skill = typeof o.skill === 'object' ? o.skill : SKILLS[o.skill || 2]; this.style = { ...EVEN, ...o.style }; this.dice = new Dice(((o.seed ?? 1) * 2654435761 + side * 977 + 13) >>> 0);
    this.gap = 0.4; this.plan = null; this.seen = null; this.seenT = 0; this.ans = null; this.ansT = 0; this.fly = 0; this.turnT = 0; this.way = 1; this.thinkT = 0.6; this.guardT = 0; this.pickT = 0; this.combo = false; this.who = null; this.wish = -1; this.kick = 0; this.jumpT = 0;
  }
  input(m) {
    const s = m.sides[this.side], a = s.active, o = m.sides[1 - this.side].active, D = this.dice, K = this.skill; if (m.phase === 'intro') return m.phaseT < m.rules.intro - 1 ? IN.READY : 0; if (m.phase === 'ko') return this.next(m, s, a, o); if (m.phase !== 'fight' || !a.alive) return 0; this.pickT = 0;
    if (this.who !== a) { this.who = a; this.plan = null; this.ans = null; this.combo = false; this.gap = D.in(0.1, 0.4); this.home = this.comfort(a); } if (a.enterT > 0) return 0; if (a.heldBy) return m.tick % 5 === 0 && D.next() < K.see ? IN.DODGE : 0;
    const dx = o.pos.x - a.pos.x, dz = o.pos.z - a.pos.z, dd = len(dx, dz), d = Math.max(0, dd - a.radius - o.radius), to = yawOf(dx, dz); this.gap -= DT; if (this.guardT > 0) this.guardT -= DT;
    if ((this.turnT -= DT) <= 0) { this.turnT = D.in(0.7, 2.2); if (D.next() < 0.35 + this.style.circle * 0.4) this.way = -this.way; } let bits = 0; const def = this.defend(m, a, o, d, to); if (def >= 0) return def; if (a.stunned) return 0;
    if (this.guardT > 0 && !a.act) return IN.GUARD;
    if ((this.thinkT -= DT) <= 0) { this.thinkT = D.in(0.3, 0.7); const w = this.teamwork(m, s, a, o, d); if (w) return w | this.step(m, a, o, d, to, 0); if (s.meter >= 100 && this.great(m, s, a, o, d)) return IN.FIN; }
    const A = a.act; if (A) { if (A.basic && this.combo && o.alive) { if (A.phase === 'rec' && A.last) this.rollCombo(); if (this.combo && d < A.step.len + 1.6 + (A.step.shot ? 6 : 0)) bits |= IN.ATTACK; else this.combo = false; } return bits | this.step(m, a, o, d, to, A.basic ? 1.2 : 0); }
    if (!o.alive || o.enterT > 0) return this.step(m, a, o, d, to, 0); const open = o.stagT > 0.3 || o.flinchT > 0.2 || o.status.freeze.t > 0.2 || (o.act && o.act.phase === 'rec' && !o.act.basic && o.act.rec - o.act.rt > 0.2); if (open && this.gap > 0.1 && D.next() < K.see * 0.3) this.gap = 0.05;
    if (this.gap <= 0) { if (!this.plan) this.plan = this.choose(m, a, o, d, open); const p = this.plan; p.t -= DT; if (p.i === -2) { this.plan = null; this.gap = 0.25; } else if (p.t <= 0) { this.plan = null; this.gap = 0.05; } else if (d <= p.far && (d >= p.near || p.t < 0.6)) { this.plan = null; this.gap = this.pause(); if (p.i < 0) { this.rollCombo(true); return IN.ATTACK | (p.self ? 0 : dirBits(to)); } return ABIL[p.i] | this.step(m, a, o, d, to, 0); } else return this.step(m, a, o, d, to, p.far * 0.82, true) | bits; }
    return this.step(m, a, o, d, to, 0) | bits;
  }
  pause() { const g = this.skill.gap; return this.dice.in(g[0], g[1]) * (1.45 - this.style.push * 0.9); }
  rollCombo(sure) { this.combo = sure || this.dice.next() < this.skill.combo * 0.5; }
  comfort(a) { let far = 0, n = 0; for (const m of a.kit) { const r = KINDS[m.kind]?.role; if (r === 'self') continue; n++; if (r === 'far' || r === 'mid' || r === 'any') far++; } return clamp(2.6 + (n ? far / n : 0.5) * 5 * (0.55 + this.style.far * 0.9), 2.2, 8.5); }

  // ---- not getting hit ---------------------------------------------------------------------------------------
  defend(m, a, o, d, to) { // returns an input, or -1 when there is nothing to answer
    const D = this.dice, K = this.skill, A = o.act;
    if (this.ans) { if ((this.ansT -= DT) <= 0) { const q = this.ans; this.ans = null; return this.act(q, a, o, to); } }
    else if (A && A.phase === 'wind' && A.serial !== this.seen) { // someone is winding up: notice it late, like a person
      if (A.basic) { if (d < A.step.len + 1.6) { this.seen = A.serial; if (D.next() < K.see * 0.42 * (0.4 + this.style.guard * 1.2) && !a.act) { this.guardT = D.in(0.35, 0.8); return IN.GUARD; } } }
      else if (A.t >= K.react * 0.8) { this.seen = A.serial; const kind = A.move.kind, L = ANSWER[kind]; if (L && D.next() < K.see * (A.finisher ? 1.25 : 1) && d < this.reach(A)) { const q = this.pickAnswer(L, a), fly = kind === 'charge' ? d / 21 : kind === 'dash' ? d / 26 : kind === 'wave' ? d / 16 : 0, slack = q === 'g' ? 0.1 : q === 'j' ? 0.22 : 0.1, off = D.next() < K.perfect ? 0 : D.in(-0.1, 0.16) * (1.3 - K.see); this.ans = q; this.ansT = Math.max(0, A.w - A.t + fly - slack - off); } }
    }
    let ax = 0, az = 0; for (const t of m.things) { if (t.side === this.side || t.dead) continue; if (t.k === THING.fly) { if (this.ans || t.id <= this.fly) continue; const x = a.pos.x - t.x, z = a.pos.z - t.z, q = len(x, z), eta = (q - a.radius) / t.speed; if (eta < 0.24 && (x * t.vx + z * t.vz) > 0.8 * q * t.speed) { this.fly = t.id; if (t.age > K.react * 0.5 && D.next() < K.see * 0.8) { this.ans = D.next() < 0.35 + this.style.guard * 0.5 ? 'g' : 'd'; this.ansT = Math.max(0, eta - (D.next() < K.perfect ? 0.08 : D.in(0.04, 0.2))); } } }
      else if (t.k === THING.front) { if (this.ans || t.id <= this.fly) continue; const eta = (len(a.pos.x - t.x, a.pos.z - t.z) - t.r) / t.speed; if (eta > 0 && eta < 0.3 && Math.abs(wrap(yawOf(a.pos.x - t.x, a.pos.z - t.z) - t.yaw)) < t.half + 0.1) { this.fly = t.id; if (D.next() < K.see) { this.ans = this.pickAnswer('jg', a); this.ansT = Math.max(0, eta - 0.18); } } }
      else if (t.k === THING.fall || t.k === THING.pool || t.k === THING.trap) { if (t.seek || t.age < K.react * 0.7) continue; const x = a.pos.x - t.x, z = a.pos.z - t.z, q = len(x, z), r = t.r + a.radius + (t.k === THING.trap ? 0.8 : 0.35); if (q < r) { const w = (r - q) / r + 0.4; ax += (q > 0.05 ? x / q : 1) * w; az += (q > 0.05 ? z / q : 0) * w; if (t.k === THING.fall && t.t < 0.13 && t.kind === 'assist' && D.next() < K.see * 0.5) return this.act('d', a, o, to); } } }
    if ((ax || az) && !a.act && !a.stunned && ((m.tick * 7 + this.side * 3) % 10) / 10 < K.see + 0.1) return dirBits(yawOf(ax, az)); return -1;
  }
  reach(A) { const k = A.move.kind; return k === 'charge' || k === 'beam' || k === 'wave' ? 17 : k === 'burst' ? 9 : k === 'dash' ? 12 : 6.2; }
  pickAnswer(L, a) { const D = this.dice, S = this.style, can = L.includes('j') && a.pos.y <= 0 && a.status.root.t <= 0; if (can && D.next() < S.jump * 1.3) return 'j'; const g = L.includes('g') && a.guardLeft > 0.3, tired = a.stamina < 22; return g && (tired || D.next() < 0.15 + S.guard * 0.7) ? 'g' : tired && g ? 'g' : 'd'; }
  act(q, a, o, to) { if (q === 'g') { this.guardT = 0.42; return a.act && !a.act.basic ? -1 : IN.GUARD; } if (q === 'j') return a.act ? -1 : IN.JUMP; const side = this.way * (o.act && (o.act.move.kind === 'burst' || o.act.move.kind === 'slam') ? 2.4 : 1.6); if (this.gap > 0.1) this.gap = 0.05; return IN.DODGE | dirBits(to + side); }

  // ---- walking -----------------------------------------------------------------------------------------------
  step(m, a, o, d, to, want, close) {
    if (!o.alive) return 0; const h = want || this.home || 4; let y; if (close && d > h) y = to + this.way * 0.18; else if (d > h * 1.35) y = to + this.way * 0.35; else if (d < h * 0.62 && !close) y = to + Math.PI - this.way * 0.6; else y = to + this.way * 1.45; const x = a.pos.x + sin(y) * 1.6, z = a.pos.z + cos(y) * 1.6; if (len(x, z) > M.radius - a.radius - 0.4) { this.way = -this.way; y = yawOf(-a.pos.x, -a.pos.z) + this.way * 0.7; } return dirBits(y);
  }

  // ---- attacking ---------------------------------------------------------------------------------------------
  choose(m, a, o, d, open) {
    const D = this.dice, K = this.skill, S = this.style, hp = a.hp / a.maxHp; let best = null, bs = -1, hold = 0; const like = S.moves?.[a.slot];
    for (let i = 0; i < a.kit.length; i++) { const q = a.kit[i], k = KINDS[q.kind] || KINDS.bolt, wait = Math.max(a.cds[i], (q.cost - a.energy) / M.regen); let v;
      if (q.kind === 'heal') v = hp < 0.8 && a.gray + (1 - hp) * a.maxHp > q.power * a.help * 0.7 ? 17 + (1 - hp) * 22 : 0; else if (q.kind === 'shield') v = a.shieldT > 0 ? 0 : 15 + q.power * 0.28 + (d < 6 ? 4 : 0) - (open ? 14 : 0); else if (q.kind === 'buff') v = a.buffT > 0 ? 0 : 21 + (d > 4 ? 7 : 0) - (open ? 9 : 0); else if (!(q.power > 0)) v = d > 5 ? 8 : a.hurtT < 0.8 ? 11 : 3;
      else { v = q.power * (WORTH[q.kind] || 0.9); const far = k.far ?? 10, near = k.near ?? 0; if (k.role !== 'any' && d < near * 0.5) v *= 0.6; if (d > far) v *= Math.max(0.35, 1 - (d - far) * 0.12); if (open) v *= k.wind < 0.4 ? 1.25 : 1.05; if (o.guard) v *= k.hard || q.kind === 'grab' ? 1.7 : 0.75; if (o.stagT > 0) v *= k.heavy ? 1.35 : 1.15; if (o.status.freeze.t > 0.3 && k.heavy) v *= 1.5; }
      if (o.marks > 0 && q.power > 0 && reactionOn(o, a.cls, k.heavy) && D.next() < K.team) v *= 1.35; v *= (like ? 0.5 + like[i] : 1) * (0.7 + S.power * 0.6); if (wait > 0) { if (wait < 1.3 && v > hold) hold = v; continue; } v *= D.in(1 - K.noise, 1 + K.noise); if (v > bs) { bs = v; best = { i, t: 2.4, far: k.role === 'self' ? 99 : k.role === 'melee' ? 2.6 + (k.lunge ? 0.6 : 0) : Math.min(k.far * 0.92, 14), near: k.role === 'self' || k.role === 'any' ? 0 : (k.near || 0) * 0.45 }; } }
    const L = a.combo3, r = L[0].shot ? 8 : 1.6 + L[0].len * 0.5; let b = 17 * a.poke * (1.3 - S.power * 0.6) * (d > r + 5 ? 0.6 : 1) * (o.guard ? 0.6 : 1) * (a.energy < 25 ? 1.25 : 1) * D.in(1 - K.noise, 1 + K.noise); if (o.stagT > 0.5) b *= 1.2;
    if (hold > Math.max(bs, b) * 1.6 && D.next() < K.save * 0.6 && !open) b *= 1.3; if (b > bs) return { i: -1, t: 1.8, far: r, near: 0 }; return best || { i: -1, t: 1.8, far: r, near: 0 };
  }
  great(m, s, a, o, d) { const H = (this.skill.hold + this.style.hold) * 0.5, D = this.dice; if (!o.alive || o.enterT > 0) return false; const open = o.stagT > 0.7 || o.status.freeze.t > 0.5 || o.status.root.t > 0.6 || (o.act && o.act.phase === 'rec' && !o.act.basic) || o.stamina < 22, last = o.hp / o.maxHp < 0.4; const k = KINDS[a.fin.kind]; if (k?.role === 'melee' && d > 6) return false; if (open || (last && D.next() < 0.6)) return true; return D.next() > H * 1.1 || (a.hp / a.maxHp < 0.25 && D.next() < 0.6); }

  // ---- thinking as a team ------------------------------------------------------------------------------------
  /** How well f stands against o: class wheel both ways, personal weaknesses, life and energy. */
  odds(m, f, o) { const w = m.effect(f.cls, o) / m.effect(o.cls, f); return (w - 1) * 1.7 + (f.hp / f.maxHp) * 0.9 + f.energy * 0.0025; }
  teamwork(m, s, a, o, d) {
    if (s.team.length < 2 || s.cool > 0 || !o.alive || a.stunned) return 0; const D = this.dice, wise = D.next() < this.skill.team, eager = 0.5 + this.style.swap; const now = this.odds(m, a, o), hp = a.hp / a.maxHp; let best = -1, bv = 0;
    for (let i = 0; i < s.team.length; i++) { const f = s.team[i]; if (f === a || !f.alive) continue; let v = this.odds(m, f, o) - now; if (f.hp / f.maxHp < 0.3 && hp > 0.2) v -= 0.5; if (a.gray / a.maxHp > 0.12 && hp < 0.45) v += 0.35; if (wise && reactionOn(o, f.cls, true)) v += 0.42; if (a.energy < 18) v += 0.12; if (!wise) v = D.in(-0.8, 0.6); if (v > bv) { bv = v; best = i; } } return best >= 0 && bv > 0.78 - 0.4 * eager && D.next() < 0.55 ? SWAP[best] : 0;
  }
  next(m, s, a, o) { if (a.alive) return 0; if (this.pickT === 0) this.wish = -1; this.pickT += DT; if (this.pickT < 0.5) return 0; if (this.wish < 0) { let bv = -9; for (let i = 0; i < s.team.length; i++) { const f = s.team[i]; if (!f.alive) continue; const v = this.odds(m, f, o.alive ? o : a) + this.dice.in(0, 1.4 - this.skill.team * 1.3); if (v > bv) { bv = v; this.wish = i; } } } return m.tick & 1 ? SWAP[this.wish] || 0 : 0; }
}
