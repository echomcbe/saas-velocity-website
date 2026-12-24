// The goals of quest steps: counts events, watches places and times, brings the creatures a quest needs, runs its fights.
// A goal is finished when its count reaches need(goal). Counts live in the saved quest state: S.quests[id].p[i].
import * as THREE from 'three';
import * as stubs from '../core/stubs.js';
import { check } from './when.js';

const NEEDS = { cook: ['survival', 'Survival'], eat: ['survival', 'Survival'], sleep: ['survival', 'Survival'], gather: ['survival', 'Survival'], catch: ['wildlife', 'Wildlife'], hunt: ['wildlife', 'Wildlife'], build: ['building', 'Building'], job: ['building', 'Building'] };
// These belong to the ring system. When it cannot do them yet, the goal counts by itself.
const RINGS = { temper: 'temper', trinket: 'attach', piece: 'forge', forge: 'forge', swap: 'nextRing', evolve: 'gainXp', awake: 'canRise', relic: 'canRise', relicset: 'canRise' };
export const need = (g) => (g.do === 'time' || g.do === 'talk' || g.do === 'use' || g.do === 'go' || g.do === 'run' || g.do === 'stay' || g.do === 'beat' || g.do === 'match' || g.do === 'raid' || g.do === 'level' || g.do === 'nights' || g.do === 'flag' ? 1 : g.n || 1);
export const goalsOf = (st) => st?.goals || (st?.goal ? [st.goal] : []);

export class Goals {
  constructor(S) {
    this.S = S; this.g = S.g; this.foes = new Map(); this.fight = null; this.foe = null; const on = (n, f) => S.g.bus.on(n, f);
    const cls = (id) => S.g.data.byId?.[id]?.cls;
    on('fight:start', () => this.face());
    on('ring:throw', () => this.count('throw')); on('ring:wear', () => this.count('wear')); on('ring:transform', () => this.count('form'));
    on('care', (e) => this.count('care', (q) => !q.kind || q.kind === e.kind)); on('cook', (e) => this.count('cook', (q) => !q.id || [].concat(q.id).includes(e?.id))); on('eat', (e) => this.count('eat', (q) => !q.id || q.id === e?.id));
    on('catch', (e) => this.count('catch', (q) => !q.kind || q.kind === e?.kind)); on('hunt', (e) => this.count('hunt', (q) => !q.kind || q.kind === e?.kind)); on('gather', (e) => this.count('gather', (q) => !q.id || [].concat(q.id).some((k) => String(e?.id).includes(k)), e?.n || 1));
    on('build:place', (e) => { const id = String(e?.part || e?.id || e?.piece || e?.kind || ''); this.count('build', (q) => !q.part || [].concat(q.part).some((k) => id.includes(k) || !this.knows(k))); }); on('job', () => this.count('job')); on('forge:done', (e) => this.count('forge', (q) => !q.id || q.id === e?.id)); on('piece', (e) => this.count('piece', (q) => !q.id || (q.id === e?.id && !this.g.rings?.smithy?.byId?.[q.id]))); on('sleep', () => this.count('sleep'));
    for (const n of ['swap', 'ring:select']) on(n, () => this.count('swap')); for (const n of ['temper', 'ring:temper', 'ring:recut']) on(n, () => this.count('temper')); on('ring:trinket', (e) => { if (e?.on !== false) this.count('trinket'); }); on('evolve', () => this.count('evolve'));
    on('win', (e) => { const c = e?.creature; if (!c) return; this.beaten(c); this.count('win', (q) => (!q.id || [].concat(q.id).includes(c.id)) && (!q.cls || q.cls === cls(c.id))); });
    on('friendly:end', (e) => { const c = e?.creature; if (c && e.won) this.count('win', (q) => (!q.id || [].concat(q.id).includes(c.id)) && (!q.cls || q.cls === cls(c.id))); }); // after the ending wild ones only fight as friends
    on('faint', (e) => { const c = e?.actor; if (c) for (const f of this.foes.values()) if (f.c === c && (f.goal.keep || c.noPrize)) { f.down = true; S.after(2.2, () => this.beaten(c)); } if (this.raid?.members?.includes(c)) this.raid.left--; });
    on('raid:end', (e) => { if (e?.won !== false) this.count('raid', (q) => !q.foes || e?.goal === q); });
    on('champion', (e) => { if (e?.npc) this.count('match', (q) => q.who === e.npc && !this.playing); }); // beaten from the arena page instead of in a talk
    on('boss:end', (e) => this.bossEnd(e)); on('player:respawn', () => { this.S.after(0.6, () => this.afterFall()); }); on('boss:phase', (e) => this.phase(e));
  }
  knows(part) { const b = this.g.data.buildparts; return JSON.stringify(b || '').includes(part); }
  missing(kind) { const f = RINGS[kind]; if (f && !this.S.strict) return typeof this.g.rings?.[f] !== 'function' || ((kind === 'piece' || kind === 'forge') && !this.g.data.recipes); const n = NEEDS[kind]; return !!n && (!this.g[n[0]] || this.g[n[0]] instanceof stubs[n[1]]) && !this.S.strict; }

  /** All goals that are waiting right now: {q, id, quest, st, i, goal}. */
  active() { const S = this.S, out = (this.buf ||= []); out.length = 0; for (const id of S.running) { const q = S.quests[id], quest = S.byId[id], st = quest?.steps[q.step]; if (!st || !q.open || q.closing) continue; const G = goalsOf(st); for (let i = 0; i < G.length; i++) if ((q.p[i] || 0) < need(G[i])) out.push({ q, id, quest, st, i, goal: G[i] }); } return out; }
  count(kind, ok, n = 1) { for (const a of [...this.active()]) if (a.goal.do === kind && (!ok || ok(a.goal))) this.add(a, n); }
  add(a, n = 1) { const t = need(a.goal), was = a.q.p[a.i] || 0, now = Math.min(t, was + n); if (now === was) return; a.q.p[a.i] = now; this.S.touch(); if (now < t && t > 1) this.g.audio?.play?.('ui_ok', { gain: 0.5 }); this.g.bus.emit('quest:progress', { id: a.id, i: a.i, n: now, of: t }); }

  /** The first handshakes: the view turns to the quest's creature by itself, once for each; F lets go of it as always. */
  face() { const p = this.g.player, c = this.foe, f = c && [...this.foes.values()].find((q) => q.c === c); if (!f || f.goal.boss || (f.goal.level || 99) > 3 || c.faced || c.alive === false || p.lockTarget || p.ownsLock || Math.hypot(c.pos.x - p.pos.x, c.pos.z - p.pos.z) > 24) return; c.faced = true; p.lockTarget = c; }
  /** A small one that somebody is meant to find never drowns in the grass: it has trodden a round place for itself. */
  trodden() { const g = this.g, c = this.foe; if (!c || c.gone || c.alive === false || g.combat?.inFight || (c.height || 9) > 1.3) return; const p = g.player.pos; if (Math.hypot(c.pos.x - p.x, c.pos.z - p.z) < 34 && Math.abs(c.pos.y - p.y) < 12) g.world.flora?.clearing?.(c.pos, 3.4); }

  // ---------- every moment ----------
  update(dt) {
    this.trodden();
    const S = this.S, g = this.g, me = g.player.pos, P = S.places; this.tick = (this.tick || 0) - dt; const slow = this.tick <= 0; if (slow) this.tick = 0.25; const L = this.active(); let foeKeys = null;
    for (const a of L) {
      const q = a.goal; switch (q.do) {
        case 'go': if (slow && !S.scenes.busy && P.near(q.at, me, q.r)) this.add(a); break;
        case 'own': if (slow) { const n = Math.min(q.n, g.rings?.owned?.length || 0); if (n !== (a.q.p[a.i] || 0)) { a.q.p[a.i] = n; S.touch(); } } break;
        case 'relic': case 'relicset': case 'awake': if (slow) { if (this.missing(q.do)) this.add(a); else { const n = Math.min(q.n, q.do === 'awake' ? S.awake() : S.relics(q.do === 'relicset')); if (n !== (a.q.p[a.i] || 0)) { a.q.p[a.i] = n; S.touch(); } } } break;
        case 'piece': case 'forge': if (slow) this.mend(a); break;
        case 'level': if (slow && S.level >= q.n) this.add(a); break;
        case 'time': if (slow && (!q.at || P.near(q.at, me, q.r || 30))) { const h = g.world.hour ?? 12; if (q.from <= q.to ? h >= q.from && h < q.to : h >= q.from || h < q.to) this.add(a); } break;
        case 'flag': if (slow && check(S, q.when)) this.add(a); break;
        case 'nights': if (slow && S.nights.count(q.place) >= q.n) this.add(a); break;
        case 'stay': { if (P.near(q.at, me, q.r || 8)) { a.q.t = (a.q.t || 0) + dt; if (a.q.t >= q.secs) { a.q.t = 0; this.add(a); } } else a.q.t = Math.max(0, (a.q.t || 0) - dt); break; }
        case 'run': this.race(a, dt); break;
        case 'beat': if (slow) { const key = a.id + ':' + a.i; (foeKeys ||= new Set()).add(key); this.tend(key, a); } break;
        case 'raid': if (slow && q.foes && !this.raid && !S.scenes.busy && !(S.raidWait > g.time) && P.near(q.at, me, 60)) this.startRaid(a); break;
        default: if (slow && this.missing(q.do)) { a.q.skip = (a.q.skip || 0) + 0.25; if (a.q.skip > 0.6) { a.q.skip = 0; this.add(a, need(q)); } }
      }
    }
    if (slow) for (const [k, f] of this.foes) if (!foeKeys?.has(k) && !this.isFighting(f.c) && !f.down) { this.foes.delete(k); if (f.mine && f.c && !f.c.gone) f.c.dispose?.(); }
    if (this.raid?.mine && slow) { this.raid.members = this.raid.members.filter((c) => c.alive !== false && !c.gone); if (!this.raid.members.length) { const goal = this.raid.goal; this.raid = null; g.bus.emit('raid:end', { won: true, story: true, goal }); } }
  }
  /** Pieces and forged rings with a name are looked up, so it does not matter when you found them. */
  mend(a) {
    const q = a.goal, S = this.S, g = this.g, F = g.rings?.smithy; if (this.missing(q.do)) { a.q.skip = (a.q.skip || 0) + 0.25; if (a.q.skip > 0.6) { a.q.skip = 0; this.add(a, need(q)); } return; } if (!q.id || !F?.byId?.[q.id]) return; const r = F.byId[q.id];
    if (F.forged[q.id] || (q.do === 'piece' && F.have(q.id) >= r.of)) { this.add(a, need(q)); return; } if (q.do !== 'piece' || !q.at || !S.places.near(q.at, g.player.pos, 12)) { a.q.near = 0; return; }
    const L = g.world?.places?.finds?.list; if (!L?.some((f) => f.kind === 'piece' && f.q.ring === q.id && f.q.n === q.piece) && (a.q.near = (a.q.near || 0) + 0.25) > 2) S.piece(q.id, q.piece || 0); // no such piece lies in this world: it turns up by itself
  }
  isFighting(c) { return !!c && (this.g.combat?.boss?.creature === c || this.fight?.c === c); }

  race(a, dt) {
    const S = this.S, q = a.goal, me = this.g.player.pos, s = a.q; if (s.race === undefined) s.race = -1; if (S.scenes.busy) return; if (s.race < 0) { if (S.places.near(q.from, me, 9)) { if (!s.ready) { s.ready = true; this.g.ui.toast?.('Ready when you are. The time starts when you leave.', { icon: 'info' }); } } else if (s.ready) { s.race = q.secs; s.ready = false; this.g.audio?.play?.('whistle', { gain: 0.7 }); } return; }
    s.race -= dt; if (S.places.near(q.at, me, q.r || 9)) { s.race = -1; this.add(a); return; } if (s.race <= 0) { s.race = -1; s.ready = false; this.g.ui.toast?.('Too slow this time. Go back to the start and try again.', { kind: 'warn', icon: 'info' }); }
  }

  // ---------- creatures of a quest ----------
  async tend(key, a) {
    const S = this.S, g = this.g, q = a.goal, at = S.places.at(q.at); if (!at) return; const ids = [].concat(q.id), d = at.distanceTo(g.player.pos), R = q.boss ? 140 : 60; let f = this.foes.get(key);
    if (q.boss && ids.some((id) => S.flags['beaten:' + id])) { this.add(a); return; }
    if (f && (f.loading || f.down)) return; if (f && (!f.c || f.c.gone || (f.c.alive === false && !this.isFighting(f.c)))) { this.foes.delete(key); f = null; }
    if (!f) {
      if (d > R) return; const lv = q.level || (q.boss ? this.bossLevel(q) : S.fairLevel(-1)); this.foes.set(key, (f = { goal: q, key, loading: true, a }));
      let c = g.creatures.list?.find?.((c) => ids.includes(c.id) && c.alive !== false && c.team !== 'player' && c.pos.distanceTo(at) < (q.boss ? 150 : 34)); if (c) { f.mine = false; } else { const id = ids.find((i) => g.data.byId[i]) || this.standIn(ids[0]); try { c = await g.creatures.spawn(id, { pos: this.stand(at, q, id), level: lv, stage: q.stage || (q.boss ? 3 : undefined), wild: !q.boss, boss: !!q.boss, team: 'wild', yaw: Math.PI, hold: !!q.boss }); f.mine = true; } catch (e) { console.error('quest creature ' + id + ': ' + (e?.stack || e)); } }
      if (this.foes.get(key) !== f) { if (f.mine) c?.dispose?.(); return; } f.loading = false; f.c = c; if (!c) { this.foes.delete(key); return; } if (q.boss) c.hold = true; if (q.keep) c.noPrize = true; if (q.name) c.name = q.name; c.quest = a.id; this.foe = c; return;
    }
    const c = f.c; this.foe = c; if (q.boss && !this.fight && !S.scenes.busy && g.player.alive !== false && !(S.fallen > g.time)) { const r = Math.max(14, (this.arenaOf(q).radius || 40) * 0.62); if (Math.hypot(c.pos.x - g.player.pos.x, c.pos.z - g.player.pos.z) < Math.min(r, 16 + (c.size || 3) * 2) || S.places.near(q.at, g.player.pos, r)) this.begin(f, a); }
  }
  standIn(id) { const g = this.g, w = g.data.world, b = (w?.boss || w?.final || Object.values(w || {}).find((x) => x?.name === 'Aeonyx')) || {}; if (g.data.byId[id]) return id; const base = g.data.byId.light_L1; g.data.byId[id] = { ...base, ...b, id, cls: b.cls || 'light', multiplayer: false, name: b.name || 'Aeonyx', title: b.title || 'the First Ring', legendary: true, model: base?.id, moves: b.moves?.length >= 4 ? b.moves : base.moves, stats: b.stats || base.stats, stages: b.stages || base.stages }; return id; }
  stand(at, q, id) { const p = new THREE.Vector3(at.x, at.y, at.z); if (q.boss) return p; const a = (id.charCodeAt(id.length - 1) * 1.3) % 6.28; p.x += Math.cos(a) * 4; p.z += Math.sin(a) * 4; p.hint = at.hint; return this.S.places.flat ? this.S.places.floor(p) : this.S.places.free(p, 1.4); }
  arenaOf(q) { const p = this.S.places.at(q.at); return { pos: new THREE.Vector3(p.x, p.y, p.z), radius: q.at.startsWith('arena_') ? Math.min(p.r || 40, 60) : q.radius || 26 }; }
  bossLevel(q) { if (q.final) return 60; if (q.mythic) return 56; if (q.second) return 52; return Math.round(6 + this.S.gates * 3.9); }

  /** A guardian or legendary: a short scene, then the fight. */
  async begin(f, a) {
    const S = this.S, g = this.g, q = f.goal, c = f.c; this.fight = f; f.a = a; f.won = null; const st = a.st, again = a.q.lost > 0; const intro = q.intro || st.intro; if (intro && !again) await S.scenes.run(intro); else if (again) { S.scenes.on++; S.scenes.cam('boss', '2.2'); await S.scenes.wait(2.2); S.scenes.on--; S.scenes.end(); }
    if (c.gone) { this.fight = null; return; } c.hold = false; const cls = g.data.byId[c.id]?.cls, tier = q.final ? 15 : q.mythic ? 14 : q.second ? 13 : S.tier(cls); let ok = null; try { ok = await g.combat.startBoss?.(c, { tier, arena: { ...this.arenaOf(q), id: q.at.replace('arena_', ''), cls }, quest: a.id }); } catch (e) { console.error('boss: ' + (e?.stack || e)); }
    if (!ok && (!g.combat || g.combat instanceof stubs.Combat)) { S.after(1, () => { g.bus.emit('boss:end', { won: true, creature: c }); g.bus.emit('win', { creature: c, boss: true }); c.dispose?.(); }); } else if (!ok && !g.combat.boss) { c.hold = true; this.fight = null; S.fallen = g.time + 3; }
  }
  bossEnd(e) {
    const f = this.fight, S = this.S; if (!f || (e?.creature && e.creature !== f.c)) { if (e?.won && e.creature?.id) S.won(e.creature); return; } this.fight = null; if (e.won) { S.won(f.c); const a = f.a, has = this.g.rings?.has?.(f.c.id); f.down = true; S.after(4.2, () => { if (this.foes.get(f.key) !== f) return; if (!this.g.rings?.has?.(f.c.id) && !has && !f.goal.final) S.giveRing(f.c.id, f.c.level); this.foes.delete(f.key); this.add(a); }); }
    else { f.a.q.lost = (f.a.q.lost || 0) + 1; this.lost = f; f.c.hold = true; S.fallen = this.g.time + 6; if (this.g.player.alive !== false) S.after(2.5, () => this.afterFall()); }
  }
  async afterFall() { const f = this.lost; if (!f || this.S.scenes.busy) return; this.lost = null; this.S.fallen = this.g.time + 8; const l = f.goal.lose || f.a.st.lose; if (l && f.a.q.lost < 3) await this.S.scenes.run(l); this.S.fallen = this.g.time + 3; }
  async phase(e) { const f = this.fight, l = f?.a.st.phases?.[(e?.index ?? 0) + (e?.index >= 2 ? 0 : 1)] || f?.a.st.phases?.[e?.phase]; if (l && !f['said' + e?.index]) { f['said' + e?.index] = 1; for (const s of l) { const i = s.indexOf(':'); this.g.ui.toast?.(s.slice(i + 1).trim(), { kind: 'lore', id: f.c.id }); } } }
  beaten(c) { for (const [k, f] of this.foes) if (f.c === c || (f.goal.do === 'beat' && !f.goal.boss && [].concat(f.goal.id).includes(c.id) && !f.goal.keep)) { if (f.goal.boss) return; this.foes.delete(k); const a = this.active().find((x) => x.id + ':' + x.i === k); if (a) this.add(a); } }

  // ---------- friendly matches ----------
  /** The rings you carry, filled up with your best others. */
  team(n) { const g = this.g, mine = [], no = (u) => !!g.data.byId[g.rings?.get?.(u)?.id]?.mythic; for (const u of g.rings?.equipped || []) if (u != null && !no(u) && mine.length < n) mine.push(u); for (const r of [...(g.rings?.owned || [])].sort((a, b) => b.level - a.level)) if (mine.length < n && r.id !== 'aeonyx' && !mine.includes(r.uid)) mine.push(r.uid); return mine; }
  /** goal {do:'match', who, foe:{name, rings:[{id, level?}]}, size, win?:true}. Resolves true when won. */
  async match(goal) {
    const g = this.g, S = this.S, n = goal.size || goal.foe.rings.length, mine = this.team(n); if (!mine.length) return false;
    const lv = S.fairLevel(goal.hard || 0), rings = goal.foe.rings.map((r) => ({ level: Math.max(goal.min || 3, lv + (r.up || 0)), ...r, id: r.id || r })), who = goal.foe.who || goal.who, A = g.arena; if (A && !(A instanceof stubs.Arena) && A.startTeam) { try { const at = S.places.at(goal.at), r = await A.startTeam({ mine, foe: { name: goal.foe.name || g.data.npcs[who]?.name, npc: who, rings }, rules: { size: n, friendly: true, pos: at, ...(goal.rules || {}) } }); if (r) return !!r.won; } catch (e) { console.error('match: ' + (e?.stack || e)); } }
    if (g.combat instanceof stubs.Combat || g.creatures instanceof stubs.Creatures) { await S.scenes.wait(0.5); return true; } // no fights in this test world
    for (const r of rings) { const at = S.places.at(goal.at) || g.player.pos, c = await g.creatures.spawn(r.id, { pos: this.stand(at, goal, r.id), level: r.level, wild: true }); if (!c) continue; c.noPrize = true; const end = await new Promise((done) => { const off = [g.bus.on('faint', (e) => { if (e.actor === c) fin(true); }), g.bus.on('player:down', () => fin(false))], fin = (w) => { off.forEach((f) => f?.()); done(w); }; }); if (!end) { c.dispose?.(); return false; } await S.scenes.wait(2.4); }
    return true;
  }

  // ---------- a raid written by the story ----------
  async startRaid(a) {
    const S = this.S, g = this.g, q = a.goal, at = S.places.at(q.at), R = (this.raid = { goal: q, members: [], a }); if (S.calmed) { await S.scenes.run([...(q.warn || []), '- They come out of the dark, one after the other. They look at the light. They look at you.', '- And then they lie down along the edge of it, and go to sleep.']); this.raid = null; this.add(a); return; } if (q.warn) await S.scenes.run(q.warn); const lv = S.fairLevel(-2), base = { pos: new THREE.Vector3(at.x, at.y, at.z), radius: q.r || 14 }; g.bus.emit('raid:start', { kind: q.kind || 'camp', level: lv, story: true, base });
    if (g.creatures.raidParty) { try { const r = await g.creatures.raidParty({ base, level: lv, count: q.foes.length, id: q.foes[0], ids: q.foes, kind: q.kind || 'camp' }); if (r) { const done = r.done ? await r.done : null; if (done) { this.raid = null; if (done.won !== false) this.add(a); else { S.raidWait = g.time + 12; g.ui.toast?.('They will be back in a moment. Get your breath.', { kind: 'warn', icon: 'info' }); } return; } R.members = r.members || []; return; } } catch (e) { console.error('raid: ' + (e?.stack || e)); } }
    for (const [i, id] of q.foes.entries()) { const t = (i / q.foes.length) * 6.28 + 0.6, p = new THREE.Vector3(at.x + Math.cos(t) * 24, at.y, at.z + Math.sin(t) * 24); const c = await g.creatures.spawn(id, { pos: S.places.floor(p), level: lv, wild: true }); if (c) R.members.push(c); } R.mine = true;
    if (g.combat instanceof stubs.Combat) S.after(1, () => { for (const c of R.members) c.dispose?.(); R.members = []; });
  }
}
