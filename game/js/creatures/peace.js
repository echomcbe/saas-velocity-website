// The mood of the whole land. story.unrest (0..1) makes every wild creature bolder or calmer; around a village whose gate is lit it is already a little quieter, and after the ending it is gone.
// Then nobody attacks you, your base or a village unless you start it: herds graze beside the roads, curious ones stand at the village edge, some sleep near your camp, some walk along with you, and those who like it accept a friendly match.
import * as THREE from 'three';
import { clamp, rand, angDiff } from '../util.js';
import { dark } from './nature.js';
import { awake } from './life.js';

const flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z), a = new THREE.Vector3(), R = Math.random;

export class Peace {
  constructor(sys) { this.sys = sys; this.g = sys.g; this.was = false; this.match = null; this.friend = null; this.told = false; this.at = new THREE.Vector3(); }
  /** True after the ending. */
  get on() { const S = this.g.story, F = S?.flags; return S?.calmed ?? (S?.unrest === 0 && (F?.act >= 4 || !!F?.ending)); }
  /** A legendary that no longer guards anything: it waits calmly until you ask it (or hit it). */
  gentle(s) { return this.on || (s.kind === 'arena' && !!this.g.story?.flags?.['gate:' + s.cls]); }
  /** How much bolder (above 1) or calmer (below 1) creatures are at this place because of the story. 0 after the ending. */
  factor(pos) {
    if (this.on) return 0; const S = this.g.story; if (S?.unrestAt) return 0.5 + clamp(S.unrestAt(pos) ?? 0.5, 0, 1); const u = S?.unrest, F = this.g.story?.flags; let k = typeof u === 'number' ? 0.5 + clamp(u, 0, 1) : 1; if (!F) return k; let low = 0; const H = this.sys.spawner.homes; for (const n in H) { const h = H[n]; if (!F['gate:' + h.cls]) continue; const d = Math.hypot(pos.x - h.x, pos.z - h.z); if (d < 900) low = Math.max(low, 0.4 * clamp(1.15 - d / 900, 0, 1)); } return k * (1 - low);
  }
  /** A group that was attacked, or whose young were threatened, defends itself for a while. */
  provoke(group, t = 35) { if (group && this.match?.c.group !== group) group.provoked = Math.max(group.provoked || 0, this.g.time + t); }
  angry(c) { return !!c && (c.group?.provoked || 0) > this.g.time; }

  // ---- what a calm group likes to do -------------------------------------------------------------------------
  /** A wish for the next minute: {mood, spot, time} or null. */
  wish(G2) {
    const n = G2.n, w = this.g.world, h = w.hour ?? 12; if (!this.on || n.legendary || n.lives === 'water' || !G2.members.length) return null; const N = this.sys.night;
    if (dark(h) > 0.4) { for (const q of N.list) { if (q.kind === 'village' || flat(q.pos, G2.home) > q.radius + 95 || n.temper === 'shy') continue; const an = Math.atan2(G2.home.x - q.pos.x, G2.home.z - q.pos.z) + rand(-0.5, 0.5), r = q.radius + 3.5 + n.size; if (G2.fits(q.pos.x + Math.sin(an) * r, q.pos.z + Math.cos(an) * r, a)) return { mood: awake(n.when, h) > 0.6 ? 'rest' : 'sleep', spot: a.clone(), time: 90 }; } return null; }
    const v = n.temper !== 'shy' && R() < 0.5 && this.edge(G2.home); if (v) { const an = Math.atan2(G2.home.x - v.x, G2.home.z - v.z) + rand(-0.25, 0.25); if (G2.fits(v.x + Math.sin(an) * (v.r + 3), v.z + Math.cos(an) * (v.r + 3), a)) return { mood: 'visit', spot: a.clone(), time: 60, village: v }; }
    if (R() < 0.75 && w.land?.roadAt) for (let i = 0, a0 = R() * 6.28; i < 26; i++) { const an = a0 + i * 2.4, r = 6 + i * 3.6, x = G2.home.x + Math.sin(an) * r, z = G2.home.z + Math.cos(an) * r, d = w.land.roadAt(x, z); if (d > 2.5 && d < 11 && G2.fits(x, z, a)) return { mood: n.grazer ? 'graze' : 'rest', spot: a.clone(), time: 70 }; } return null;
  }
  edge(p) { this.sys.night.village(p); for (const v of this.sys.night.villages || []) { const d = flat(v, p); if (d > v.r && d < v.r + 170) return v; } return null; }

  // ---- friendly matches --------------------------------------------------------------------------------------
  /** Asks a wild creature for a friendly match. It accepts when it is grown, awake, healthy and not shy. Nobody is hurt: it ends when one side is tired. Events: friendly:start {creature}, friendly:end {creature, won}. */
  invite(c) {
    const g = this.g; if (!c || !c.alive || !c.wild || c.boss || c.lair || c.young || this.match || this.sys.fighting(c) || !c.mind?.run || c.mind.name === 'sleep' || c.medium === 'water') return false; if (c.nature.temper === 'shy' || c.hp < c.maxHp * 0.6) { c.mind.run('watch', no(c, g.player), 2); g.ui?.toast?.(`${c.name} would rather not`, { kind: 'info' }); return false; }
    this.match = { c, t: g.time, on: false }; c.friendly = true; /* its family only watches */ for (const m of c.group?.members || []) if (m !== c && m.mind?.run && !m.brain && !m.young && m.state !== 'sleep') m.mind.run('watch', m.mind.freeze(g.player), 1); c.mind.run('accept', yes(c, g.player, this), 3); g.ui?.toast?.(`${c.name} accepts. A friendly match!`, { kind: 'good' }); g.bus.emit('friendly:start', { creature: c }); return true;
  }
  spot(c, p) { const d = flat(c.pos, p.pos) || 1, k = Math.min(1, (c.radius * 0.9) / d); return this.at.set(c.pos.x + (p.pos.x - c.pos.x) * k, Math.abs(c.pos.y - p.pos.y) < 9 ? p.pos.y : c.pos.y, c.pos.z + (p.pos.z - c.pos.z) * k); } // the near side of a big body
  finish(won, quiet) {
    const m = this.match, g = this.g; if (!m) return; this.match = null; const c = m.c; c.friendly = false; if (c.group) c.group.provoked = 0; g.combat?.calm?.(c); if (c.gone) return; c.brain = null;
    if (c.faintAt) { c.faintAt = 0; c.alive = true; c.hp = c.maxHp * 0.35; c.view.loop = null; c.play('wake'); } if (c.mind?.run) c.mind.run('greet', bow(c, g.player), 3); const joins = won && g.rings?.has && !g.rings.has(c.id) && g.combat?.prize; if (joins) g.combat.prize(c, { wait: 4.4 }); // a new friend gives you its ring of its own will
    if (!quiet) g.ui?.toast?.(joins ? `Well fought. ${c.name} wants to come with you` : won ? `Well fought. ${c.name} bows to you` : `Enough for now. ${c.name} was in good form`, { kind: 'good' }); g.bus.emit('friendly:end', { creature: c, won });
  }
  tick() { // about once a second
    const g = this.g, on = this.on, p = g.player, m = this.match; if (on !== this.was) { this.was = on; if (on) { for (const cell of this.sys.spawner.cells.values()) if (!cell.group) cell.plan = undefined; if (this.sys.raids) for (const r of [...this.sys.raids]) r.retreat(); for (const G2 of this.sys.groups) { G2.provoked = 0; for (const c of G2.members) if (c.wild && !c.boss && this.sys.fighting(c)) { g.combat?.calm?.(c); c.brain = null; } G2.until = 0; } } }
    if (m) { const c = m.c, f = this.sys.fighting(c); if (f) m.on = true; if (c.gone) { this.match = null; g.bus.emit('friendly:end', { creature: c, won: !!c.faintAt }); return; } if (!c.alive) { if (g.time - (c.faintAt || 0) > 2.6) this.finish(true); } else if (p.hp < p.maxHp * 0.25 || p.alive === false) this.finish(false); else if (c.hp < c.maxHp * 0.12) this.finish(true); else if (flat(c.pos, p.pos) > 48 || g.time - m.t > 240 || (m.on && !f && g.time - m.t > 12)) this.finish(false, !m.on); }
    let L = null; if (!m && p?.pos) for (const s of this.sys.spawner.special.values()) if (s.c?.alive && !s.c.brain && !s.c.hold && this.gentle(s) && flat(s.c.pos, p.pos) - s.c.radius < 6 && Math.abs(s.c.pos.y - p.pos.y) < 12 && !g.combat?.boss) L = s.c;
    if (!on) { this.friend = L; if (!L) return; } else for (const c of this.sys.list) if (c.wild && !c.boss && !c.friendly && !this.angry(c) && this.sys.fighting(c)) { g.combat?.calm?.(c); c.brain = null; } // the provoked ones calm down again
    let b = L, bd = 9; if (on && !L && p?.pos && p.mode !== undefined && !m) for (const c of this.sys.list) { if (!c.wild || !c.alive || c.young || c.boss || c.nature.temper === 'shy' || c.mind?.name === 'sleep' || c.medium === 'water') continue; const d = flat(c.pos, p.pos) - c.radius; if (d < bd) { bd = d; b = c; } } this.friend = b;
    if (!this.told && p?.addInteract) { this.told = true; p.addInteract({ r: 3.4, pos: () => (!this.match && this.friend?.alive ? this.spot(this.friend, p) : null), human: false, high: 9, when: () => !!this.friend && !this.match, text: () => (this.friend?.lair ? `Challenge ${this.friend.name}` : `Ask ${this.friend?.name || 'it'} for a friendly match`), fn: () => (this.friend?.lair ? this.sys.challenge(this.friend) : this.invite(this.friend)) }); }
  }
}
// ---- small scripts for one mind --------------------------------------------------------------------------------
function* no(c, p) { c.stop(); c.calm(); c.lookAt(p); c.turnTo(p.pos); yield 0.6; yield c.play('sad'); const an = Math.atan2(c.pos.x - p.pos.x, c.pos.z - p.pos.z); c.moveTo(a.set(c.pos.x + Math.sin(an) * 5, c.pos.y, c.pos.z + Math.cos(an) * 5), c.cruise); yield 2.5; c.stop(); c.lookAt(null); }
function* yes(c, p, P) { c.stop(); c.calm(); if (c.medium === 'air') c.landNow(); c.lookAt(p); c.turnTo(p.pos); yield 0.5; yield c.play('happy') * 0.8; const an = Math.atan2(c.pos.x - p.pos.x, c.pos.z - p.pos.z); c.moveTo(a.set(p.pos.x + Math.sin(an) * (8 + c.size), p.pos.y, p.pos.z + Math.cos(an) * (8 + c.size)), c.cruise * 1.8); yield 1.6; c.stop(); c.turnTo(p.pos); yield 0.4; yield c.play('roar'); if (P.match?.c === c && !c.sys.engage(c, p)) P.finish(false, true); yield 0.5; }
function* bow(c, p) { c.stop(); c.calm(); c.lookAt(p); yield 1.2; c.turnTo(p.pos); yield 0.7; yield c.play('eat') * 0.6; c.calm(); yield c.play('happy'); yield 1; c.lookAt(null); }
/** It walks along with you for a while, beside you like an old friend, and then goes its own way. */
export function* stroll(M, p) {
  const c = M.c, g = M.g, end = g.time + rand(18, 46); let still = 0; if (c.top < 4) { c.lookAt(p); yield 2.5; c.lookAt(null); return; } c.calm(); if (c.nature.flies || c.medium === 'air') c.fly(1.8 + c.size * 0.4); c.lookAt(p); yield c.play('happy') * 0.6; c.lookAt(null);
  while (g.time < end && still < 6) { const sp = p.vel ? Math.hypot(p.vel.x, p.vel.z) : 0, d = flat(c.pos, p.pos); if (d > 36 || p.alive === false || g.combat?.inFight) break; if (sp < 0.4) { still += 0.8; if (d < 5 + c.size) { c.stop(); c.turnTo(p.pos); c.lookAt(p); } yield 0.8; continue; } still = 0; c.lookAt(null); const y = Math.atan2(p.vel.x, p.vel.z), s = c.bias * (2.4 + c.radius * 1.7); a.set(p.pos.x + Math.cos(y) * s + Math.sin(y) * 1.4 + p.vel.x * 0.7, p.pos.y, p.pos.z - Math.sin(y) * s + Math.cos(y) * 1.4 + p.vel.z * 0.7); const q = flat(a, c.pos); if (q > 0.8) c.moveTo(a, clamp(sp + (q - 1) * 0.8, c.cruise * 0.7, c.top * 0.9), { near: 0.5 }); yield 0.45; }
  c.stop(); c.turnTo(p.pos); c.lookAt(p); yield 0.7; g.audio?.play?.('call_' + c.cls, { pos: c.pos, gain: 0.5 }); yield c.play('happy'); c.lookAt(null); M.group?.place(c, a, M.group.spot); c.moveTo(a, c.cruise * (c.medium === 'air' ? 2.5 : 1.2)); yield -1; if (c.medium === 'air') c.landNow();
}
/** At the edge of a village: they stand and look at people, and people look back. */
export function* visit(M) {
  const c = M.c, G2 = M.group, v = G2.wished?.village, at = { pos: new THREE.Vector3() }; yield* M.settle(); yield* M.go(1, 0.9); c.stop(); if (v) { at.pos.set(v.x, c.pos.y + 1, v.z); c.turnTo(at.pos); } yield 1.4;
  for (;;) { const q = M.g.people?.nearest?.(c.pos, 16); if (q?.pos && Math.abs(angDiff(c.yaw, Math.atan2(q.pos.x - c.pos.x, q.pos.z - c.pos.z))) < 1.9) { c.lookAt(q); if (R() < 0.5) c.turnTo(q.pos); yield rand(3, 6); if (R() < 0.35) yield c.play('happy'); } else { if (v) { c.lookAt(at); yield rand(2, 4); } } c.lookAt(null); if (R() < 0.4) { c.play('eat', { loop: true }); yield rand(2, 5); c.calm(); } yield rand(1, 3); }
}
