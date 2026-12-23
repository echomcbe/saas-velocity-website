// Training: a yard with a trainer in each of the twelve class villages, and the post at your own base. You wear the creature and do a drill of about 35 seconds with the real keys and the real attacks.
//
// FOR OTHER BUILDERS (game.training; made and updated by js/arena/arena.js)
//   yard(yardId, uid?)       {id, name, cls, village, trainer, line, drills: [{id, name, text, kind 'beat'|'slip'|'power', secs, best 0..3, score, locked '' or the reason}]}      yardId = class, or 'post'
//   start(yardId, drillId, uid)   -> Promise(true) or a plain sentence that says why not. It puts the ring on and brings you into the yard.       stop()  breaks off, nothing is counted
//   left(uid) 0..3 drills before this ring needs a rest      bonus(yardId, uid) true = a quarter more      active  the running drill or null
//   now   null, or always the same object: {id, name, kind, cls, phase 'ready'|'go'|'done', count 3..0, t, time, score 0..1, medals [.4, .65, .85], streak, beats [{at, act, got}], left, goal, word, hint}
//   Events: drill:start {id, name, kind, cls, yard} · drill:hit {got 2|1|-1, streak} · drill:end {id, name, uid, yard, cls, medal 0..3, score, points, best, left, tired, full, record, line}
// What it gives: 8 to 14 points for the growth circle (growth.js, 'train'), a quarter more in the village of the ring's own class, and a little trust. Grown rings and legendaries get trust and medals. After three drills a ring needs rest.
// A drill never costs life. The machines are marks (training/parts.js): combat sees fighters that never strike, so no fight starts and the music stays calm.
import * as THREE from 'three';
import { clamp } from '../util.js';
import { MEDALS, READY } from './training/drill.js';
import { Strike } from './training/strike.js';
import { Slip } from './training/slip.js';
import { TASKS, POWERS } from './training/power.js';
import { TRAINERS } from './training/lines.js';

const NEAR = 75, FAR = 115, V = new THREE.Vector3(), cap = (s) => s[0].toUpperCase() + s.slice(1), pick = (l, n) => l[n % l.length];
const INFO = { strike: ['Strike', 'Rings rise in the rhythm of your combo. End each round with the heavy blow.', 'beat', 36], slip: ['Slip', 'Things come at you. Dodge in the last moment: that counts double.', 'slip', 38], power: ['Power', '', 'power', 40] };

export class Training {
  constructor(g) { this.g = g; this.yards = new Map(); this.best = {}; this.drill = null; this.offs = []; this.lookT = 0; this.greeted = {}; this.view = { id: '', name: '', kind: '', cls: '', phase: '', count: 0, t: 0, time: 0, score: 0, medals: MEDALS, streak: 0, beats: [], left: 0, goal: 0, word: '', hint: '' }; this.now = null; this.away = 0; this.begin = null; }

  init() {
    const g = this.g, on = (n, f) => this.offs.push(g.bus.on(n, f)); for (const t of Object.values(TRAINERS)) if (g.data.npcs && !g.data.npcs[t.id]) g.data.npcs[t.id] = { ...t, lines: [] };
    g.save?.slice?.('training', () => ({ best: this.best }), (s) => { this.best = s?.best || {}; }); const off = (why) => { if (this.drill && this.drill.phase !== 'done') this.stop(why); }; for (const n of ['fight:start', 'player:down', 'ring:unwear', 'match:start', 'boss:start']) on(n, () => off(n));
  }

  // ---------- places ----------
  /** The yards of the villages that are loaded right now. Until a village has its own yard, its practice ring does the job. */
  scan() {
    const g = this.g, W = g.data.villages || {}, P = g.world?.places, me = g.player.pos, seen = new Set(); if (P?.spots) for (const v of Object.values(W)) {
      if (!v?.cls || !v.id) continue; const s = P.spots('yard', v.id)[0] || P.spots('ring', v.id)[0]; if (!s) continue; const small = s.kind === 'ring', d = Math.hypot(s.x - me.x, s.z - me.z), old = this.yards.get(v.cls); if (d > (old ? FAR : NEAR)) continue; seen.add(v.cls); if (old) continue; const yaw = s.yaw || 0, t = P.spots('trainer', v.id)[0], w = s.w || (small ? 14 : 26), h = s.d || (small ? 13 : 18);
      const Y = { id: v.cls, cls: v.cls, village: v.village, x: s.x, y: s.y, z: s.z, yaw, w, d: h, off: null, npc: null, at: new THREE.Vector3() }; if (t) { Y.at.set(t.x, t.y, t.z); Y.face = t.yaw; } else { Y.at.set(s.x - Math.sin(yaw) * (h / 2 + 1.6) + Math.cos(yaw) * 3, s.y, s.z - Math.cos(yaw) * (h / 2 + 1.6) - Math.sin(yaw) * 3); Y.at.y = g.world.groundAt(Y.at.x, s.y + 1.5, Y.at.z); Y.face = yaw + Math.PI; } this.yards.set(v.cls, Y); this.open(Y);
    }
    for (const [k, Y] of this.yards) if (!seen.has(k) && k !== 'post' && this.drill?.yard !== Y) { this.close(Y); this.yards.delete(k); }
  }
  open(Y) {
    const g = this.g, T = TRAINERS[Y.cls], who = g.data.npcs?.[T.id]; Y.off = g.player.addInteract?.({ pos: Y.at, r: 2.8, human: false, text: `Train with ${T.name.split(' ')[0]}`, when: () => !this.drill && !this.begin && !g.combat?.inFight && !g.arena?.match, fn: () => this.talk(Y) }); if (!who || !g.people?.spawn) return;
    g.people.spawn(T.id, Y.at, { yaw: Y.face, doing: 'akimbo' }).then((n) => { if (!n) return; if (this.yards.get(Y.id) !== Y) { g.people.remove?.(n); return; } Y.npc = n; n.roam = 0; });
  }
  close(Y) { Y.off?.(); Y.off = null; if (Y.npc) this.g.people?.remove?.(Y.npc); Y.npc = null; }
  /** The post of a base (js/building/use.js): {x, y, z, yaw} in the world. */
  post(p) { let Y = this.yards.get('post'); if (!Y) this.yards.set('post', (Y = { id: 'post', cls: null, village: 'home', at: new THREE.Vector3() })); Y.post = { x: p.x, y: p.y, z: p.z, yaw: p.yaw || 0 }; Y.at.set(p.x, p.y, p.z); this.fit(Y, 2); this.show(Y); }
  /** At home nobody folds: the free place in front of the post grows with the body, from 14 x 13 m to 34 x 30 m. */
  fit(Y, size) { const p = Y.post; if (!p) return; Y.d = clamp(size * 1.9, 13, 30); Y.w = clamp(size * 2.1, 14, 34); Y.yaw = p.yaw; Y.x = p.x + Math.sin(p.yaw) * (Y.d / 2 - 1.9); Y.z = p.z + Math.cos(p.yaw) * (Y.d / 2 - 1.9); Y.y = this.g.world.groundAt(Y.x, p.y + 1.5, Y.z); }

  // ---------- talking ----------
  async talk(Y) { const g = this.g, T = TRAINERS[Y.cls], first = !this.greeted[Y.cls]; this.greeted[Y.cls] = (this.greeted[Y.cls] || 0) + 1; Y.npc?.face?.(g.player.pos); Y.npc?.play?.('talk'); if (first && g.ui?.dialogue) await g.ui.dialogue([{ who: T.id, text: T.hello[0] }]); this.show(Y); }
  /** The page of the interface, or a plain question while that page does not exist. */
  async show(Y) {
    const g = this.g, U = g.ui; if (!U) return; const r = g.rings?.current; if (!r) { U.toast?.('Wear a ring first', { icon: 'ring' }); return; } if (U.pages?.make?.yard) { U.open('yard', { id: Y.id }); return; } if (!U.dialogue) return; const D = this.yard(Y.id, r.uid), L = D.drills.filter((d) => !d.locked), left = this.left(r.uid), T = TRAINERS[Y.cls];
    const i = await U.dialogue([{ who: T?.id, text: left ? `${g.rings.name(r)}, then. ${left === 1 ? 'One more drill today.' : left + ' drills before it needs a rest.'}` : T?.tired || 'It needs a rest first.' }], { choices: left ? [...L.map((d) => d.name + (d.best ? ', ' + ['', 'bronze', 'silver', 'gold'][d.best] : '')), 'Not now'] : ['All right'] }); if (!left || !(i >= 0 && i < L.length)) return; const why = await this.start(Y.id, L[i].id, r.uid); if (typeof why === 'string') U.toast?.(why, { icon: 'ring' });
  }
  line(Y, text, clip = 'talk') { const T = TRAINERS[Y.cls]; if (!T || !text) return; const n = Y.npc; if (n) { n.play?.(clip); n.say?.(text); } this.g.fx?.number?.(V.copy(n?.pos || Y.at).setY((n?.pos || Y.at).y + 2.15), text, { kind: 'word', size: 0.8, time: 3.2 }); }

  // ---------- for the display ----------
  cls(uid) { const r = this.g.rings?.get?.(uid) || this.g.rings?.current; return this.g.data.byId[r?.id]?.cls || null; }
  yard(id, uid = this.g.rings?.current?.uid) {
    const Y = this.yards.get(id), cls = id === 'post' ? null : id, v = this.g.data.villages?.[cls], T = TRAINERS[cls], mine = this.cls(uid), kinds = id === 'post' ? ['strike'] : ['strike', 'slip', 'power']; if (!Y && id !== 'post' && !v) return null;
    return { id, cls, name: id === 'post' ? 'Training Post' : `The yard of ${v?.village}`, village: v?.village || '', trainer: T?.id || null, line: T ? pick(T.hello, this.greeted[cls] || 0) : '', drills: kinds.map((k) => { const I = INFO[k], P = k === 'power' ? POWERS[cls] : null, b = this.best[id + ':' + k] || {}; return { id: k, name: P ? P[0] : I[0], text: P ? P[1] : I[1], kind: I[2], secs: I[3], best: b.medal || 0, score: b.score || 0, locked: k === 'power' && mine !== cls ? `Only ${cls} rings can do this one` : '' }; }) };
  }
  left(uid) { return Math.max(0, 3 - (this.g.rings?.get?.(uid)?.drills || 0)); }
  bonus(id, uid) { return id !== 'post' && this.cls(uid) === id; }
  get active() { return this.drill; }

  // ---------- a drill ----------
  why(Y, id, r) { const g = this.g, R = g.rings; if (this.drill || this.begin) return 'One drill at a time'; if (!Y) return 'There is no yard here'; if (!r) return 'Wear a ring first'; if (!R.equipped.includes(r.uid)) return 'Put this ring on your hand first'; if (g.combat?.inFight || g.combat?.boss || g.arena?.match) return 'Not in the middle of a fight'; if (!this.left(r.uid)) return `${R.name(r)} has trained enough. It needs a rest`; if (r.hp <= 0.05) return `${R.name(r)} is hurt. Let it rest first`; const d = this.yard(Y.id, r.uid)?.drills.find((q) => q.id === id); if (!d) return 'Not here'; return d.locked || ''; }
  async start(yardId, id, uid) {
    const g = this.g, R = g.rings, p = g.player, r = R?.get?.(uid) || R?.current, Y = this.yards.get(yardId), no = this.why(Y, id, r); if (no) return no; this.begin = { Y, id, r }; g.ui?.close?.();
    try {
      this.fit(Y, g.creatures?.sizeOf?.(r.id, Math.min(3, r.stage || 1), !!r.risen) || 2); const calm = g.settings?.v.reducedMotion, veil = Math.hypot(p.pos.x - Y.x, p.pos.z - Y.z) > 1.5; if (veil) await g.ui?.fade?.(true, calm ? 0.05 : 0.28); if (R.companion) await R.recall?.({ quick: true }); this.stand(Y); if (veil) g.ui?.fade?.(false, 0.35);
      if (R.worn !== r) { await until(g, () => !g.ui?.current && !R.busy, 3); if (!(await R.wear(R.equipped.indexOf(r.uid)))) { if (!(R.worn === r)) return 'The ring did not answer. Try again'; } } await until(g, () => p.mode === 'creature' && p.body && !R.busy, 8); if (R.worn !== r || !p.body) return 'The ring did not answer. Try again'; this.stand(Y);
      const K = id === 'strike' ? Strike : id === 'slip' ? Slip : TASKS[Y.cls], hard = clamp((r.level - 1) / 49 * 0.65 + (Math.min(3, r.stage || 1) - 1) / 2 * 0.25 + (r.risen ? 0.1 : 0)); const D = new K(this, Y, p.body, r, hard); D.id = id; this.drill = D; this.hp = p.body.hp; this.charge = R.charge || 0; this.away = 0; this.counted = -1; p.lockTarget = null; p.body.energy = p.body.maxEnergy || 100; p.body.fight.combo = 0;
      const N = this.view, info = this.yard(Y.id, r.uid).drills.find((q) => q.id === id); N.id = id; N.name = info.name; N.kind = info.kind; N.cls = D.kit.cls; N.beats = D.beats; N.time = D.secs; N.word = D.word || ''; N.hint = D.hint || INFO[id][1]; N.goal = D.goal || 0; N.streak = 0; this.now = N; this.fill(D); g.bus.emit('drill:start', { id, name: N.name, kind: N.kind, cls: N.cls, yard: Y.id }); if (Y.npc) Y.npc.face?.(p.body.pos); this.line(Y, TRAINERS[Y.cls]?.go[id], 'point'); return true;
    } catch (e) { console.error('training: ' + (e?.stack || e)); this.stop(); return 'Something went wrong in the yard'; } finally { this.begin = null; if (g.ui?.fade) g.ui.fade(false, 0.2); }
  }
  /** On the mark by the opening, looking into the yard. */
  stand(Y) { const p = this.g.player, b = p.mode === 'creature' ? p.body : null, z = -Y.d / 2 + 2.6 + Math.min(2, (b ? this.g.combat.front(b) : 0.3) * 0.6), x = Y.x + z * Math.sin(Y.yaw), q = Y.z + z * Math.cos(Y.yaw), y = this.g.world.groundAt(x, Y.y + 1, q); p.pos.set(x, y, q); p.vel?.set(0, 0, 0); p.yaw = Y.yaw; if (b) { b.pos.set(x, y, q); b.yaw = b.heading = Y.yaw; b.vel?.set(0, 0, 0); } else p.walker?.reset?.(); p.last?.copy?.(p.pos); p.camYaw = Y.yaw + Math.PI; p.cam?.snap?.(); }
  hitSaid(got, streak) { this.view.streak = streak; this.g.bus.emit('drill:hit', { got, streak }); }
  fill(D) { const N = this.view; N.phase = D.phase; N.count = D.phase === 'ready' ? Math.max(0, Math.ceil(-D.t)) : 0; N.t = D.t; N.score = D.phase === 'ready' ? 0 : D.result(); N.streak = D.streak; N.left = D.left ?? 0; if (D.phase === 'ready' && N.count !== this.counted) { this.counted = N.count; this.g.audio?.play?.('count', { gain: 0.5 }); } }

  update(dt) {
    const g = this.g; if ((this.lookT -= dt) <= 0) { this.lookT = 0.7; if (!this.drill) this.scan(); } const D = this.drill; if (!D) return; const p = g.player, b = D.body; if (p.body !== b || p.mode !== 'creature' || b.alive === false) { this.stop('body'); return; }
    if (b.hp < this.hp) b.hp = this.hp; else this.hp = b.hp; if (g.rings.charge > this.charge) g.rings.charge = this.charge; /* posts do not fill the great move */ D.update(dt); if (!g.combat.inFight) g.combat.calmT = 99; /* nor is a drill a fight */ this.fill(D); const o = Math.max(Math.abs(D.mx) - D.W2, Math.abs(D.mz) - D.D2); const was = this.away; this.away = o > 5 ? was + dt : 0; if (was <= 0.6 && this.away > 0.6) g.fx?.number?.(g.combat.chest(b, V), 'Back to the yard', { kind: 'word' }); if (this.away > 2.5 && D.phase !== 'done') { this.stop('away'); return; } if (D.phase === 'done' && D.end <= 0) this.finish(D);
  }
  finish(D) {
    const g = this.g, R = g.rings, r = D.ring, score = D.result(), medal = score >= MEDALS[2] ? 3 : score >= MEDALS[1] ? 2 : score >= MEDALS[0] ? 1 : 0, Y = D.yard, key = Y.id + ':' + D.id, old = this.best[key] || {}, tried = score > 0.06, more = this.bonus(Y.id, r.uid); let points = 0, got = null; if (tried) { points = Math.round((8 + 6 * clamp((score - 0.12) / 0.76)) * (more ? 1.25 : 1)); r.drills = Math.min(3, (r.drills || 0) + 1); got = R.growth?.add?.(r.uid, 'train', points, { from: Y.id === 'post' ? 'post' : 'yard', cls: D.kit.cls }) || null; if (got) points = got.added; R.bondUp?.(r, [0.6, 1.1, 1.7, 2.4][medal]); r.rest = clamp((r.rest ?? 100) - 9, 0, 100); r.hunger = clamp((r.hunger ?? 0) + 4, 0, 100); r.mood = R.moodOf?.(r) || r.mood; }
    const record = tried && score > (old.score || 0) + 0.004; if (record) this.best[key] = { medal: Math.max(medal, old.medal || 0), score: Math.round(score * 1000) / 1000, id: r.id }; const left = this.left(r.uid), T = TRAINERS[Y.cls], line = T ? (left ? T.ends[medal] : medal === 3 ? T.ends[3] : T.tired) : ''; const e = { id: D.id, name: this.view.name, uid: r.uid, yard: Y.id, cls: D.kit.cls, medal, score, points, best: this.best[key]?.medal || 0, left, tired: !left, full: !!got?.full, record, line };
    if (medal && D.body.alive !== false) D.body.play?.('happy'); this.clear(); this.line(Y, line, medal > 1 ? 'clap' : 'talk'); g.audio?.play?.(medal ? 'match_win' : 'ring_select', { gain: 0.6 }); g.bus.emit('drill:end', e); g.save?.soon?.(); if (!g.ui?.pages?.make?.yard) g.ui?.toast?.(`${['No medal yet', 'Bronze', 'Silver', 'Gold'][medal]}${points ? `, ${points} points of growth` : ''}`, { icon: 'ring', kind: medal ? 'good' : undefined });
  }
  stop(why = 'asked') { const D = this.drill; if (!D) return; const id = D.id, uid = D.ring.uid; this.clear(); this.g.bus.emit('drill:end', { id, name: this.view.name, uid, medal: 0, score: 0, points: 0, best: 0, left: this.left(uid), tired: !this.left(uid), broken: true, why }); }
  clear() { const D = this.drill; this.drill = null; this.now = null; if (D) { const T = D.body.fight; if (T && !(T.mercy > 0.5)) T.mercy = 0.5; if (this.g.player.lockTarget?.team === 'yard') this.g.player.lockTarget = null; D.dispose(); } }
  dispose() { this.clear(); for (const Y of this.yards.values()) this.close(Y); this.yards.clear(); for (const f of this.offs) f?.(); this.offs.length = 0; }
}
/** Waits frame by frame, but never for ever. */
function until(g, ok, secs) { return new Promise((done) => { const t0 = performance.now(), look = () => { if (ok() || performance.now() - t0 > secs * 1000) done(); else setTimeout(look, 40); }; look(); }); }
export { MEDALS, READY, cap };
