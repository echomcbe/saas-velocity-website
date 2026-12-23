// How rings grow (ARCHITECTURE.md, "Stages and growth"). Every normal ring fills a circle from four sides: training, battles, tasks and finds.
//
//   growth.state(uid)            {stage, need, have, parts: [{kind, have, cap, tip}], ready, why}, or null for legendaries, the First Ring and grown rings
//   growth.add(uid, kind, points, {why, from, cls, pos})  -> {added, left, full}      kind: train | battle | task | find
//   growth.room(uid, kind)       points of this kind that still count in this circle (0 = this side is full)
//   growth.feed(uid, itemId)     one class find (data/growth.json: g_fire ...) from the bag into the ring -> points added, 0 when it was refused
//   growth.finds / growth.of(itemId)   the twelve finds {id, cls, name, text};  growth.local(pos | regionId)  the one that belongs to a land. They lie in the world by scatter.js.
// Events: grow {uid, id, kind, add, was, have, need} once per gain · grow:ready {uid, id} when the circle is full and the ring is old enough. Then the player chooses the moment: rings.evolve(uid).
// Points live in the ring entry: grow {train, battle, task, find}, whole numbers, back to 0 after each change.
import { loadJSON } from '../core/core.js';
import { clamp } from '../util.js';

export const KINDS = ['train', 'battle', 'task', 'find'];
export const NEED = [0, 100, 260], FLOOR = [0, 10, 24]; // by stage: points of the circle, and the least level for the change
const SHARE = 0.4, OTHERS = 0.4, OWN = 12, FAR = 5, JOB = 5, STEP = 10, HELP = 4, FIGHT = 6, BOSS = 20;
const DONE = { train: 'It has learned what a yard can teach for now.', battle: 'It has learned what fights can teach for now.', task: 'It has done its share of the work for now.', find: 'It has had enough of these for now.' };

export class Growth {
  constructor(game, rings) { this.g = game; this.R = rings; this.finds = []; this.byItem = {}; this.byCls = {}; this.helped = new Map(); this.off = []; }
  async init() {
    const g = this.g, D = g.data.growth?.finds ? g.data.growth : await loadJSON('data/growth.json'); g.data.growth = D;
    for (const [cls, f] of Object.entries(D.finds)) { const q = { ...f, cls }; this.finds.push(q); this.byItem[f.id] = this.byCls[cls] = q; if (g.data.items && !g.data.items[f.id]) g.data.items[f.id] = { name: f.name, kind: 'grow', cls, text: f.text, price: 60 }; }
    const on = (n, f) => this.off.push(g.bus.on(n, f)), hand = () => this.R.out || this.R.current;
    on('quest:step', (e) => { if (e?.step > 0) this.add(hand()?.uid, 'task', STEP, { why: 'quest' }); }); on('quest:done', () => this.add(hand()?.uid, 'task', STEP, { why: 'quest' }));
    on('faint', (e) => this.fought(e)); on('level', (e) => this.look(this.R.get(e?.uid)));
    // now and then one lies in a backpack or in a keepbox (powers.js digs one up, merchant.js sells them)
    on('backpack', () => { if (Math.random() < 0.5) this.gift(g.player?.pos); }); on('secret:done', (e) => { if (Math.random() < 0.4) this.gift(e?.region); });
  }
  dispose() { for (const f of this.off) f?.(); this.off.length = 0; this.song?.(); this.song = null; }
  /** The find that belongs to the land at a place: the class of its village, or any one where no class is at home. */
  local(p) { const id = typeof p === 'string' ? p : p && this.g.world?.regionId?.(p.x, p.z), L = Object.values(this.g.data.villages || {}), v = L.find((q) => q.id === id); return (v && this.byCls[v.cls]) || this.finds[Math.floor(Math.random() * this.finds.length)] || null; }

  gift(where) { const f = this.local(where); if (f) this.g.story?.give?.(f.id, 1); return f; }

  // ---- questions ---------------------------------------------------------------------------------------------
  of(itemId) { return this.byItem[itemId] || null; }
  /** Rings that grow this way: everything but legendaries, the First Ring, forged specials and rings that are grown already. */
  grows(r) { if (!r || r.stage >= 3) return false; const d = this.R.data(r); return !d.legendary && !d.bonus && d.multiplayer !== false; }
  points(r) { const p = (r.grow ||= {}); for (const k of KINDS) p[k] = Math.max(0, Math.round(p[k] || 0)); return p; }
  cap(r) { return Math.round(NEED[r.stage] * SHARE); }
  sum(r) { const p = this.points(r), c = this.cap(r); let n = 0; for (const k of KINDS) n += Math.min(c, p[k]); return Math.min(NEED[r.stage], n); }
  full(r) { return this.grows(r) && this.sum(r) >= NEED[r.stage]; }
  /** The circle is full and the ring is old enough. */
  ready(r) { return this.full(r) && r.level >= FLOOR[r.stage]; }
  room(uid, kind) { const r = this.R.get(uid); return !this.grows(r) || !KINDS.includes(kind) ? 0 : Math.max(0, Math.min(this.cap(r) - this.points(r)[kind], NEED[r.stage] - this.sum(r))); }
  state(uid) {
    const r = typeof uid === 'object' ? uid : this.R.get(uid); if (!this.grows(r)) return null; const p = this.points(r), cap = this.cap(r), need = NEED[r.stage], have = this.sum(r), full = have >= need, old = r.level >= FLOOR[r.stage];
    return { stage: r.stage, need, have, parts: KINDS.map((kind) => ({ kind, have: Math.min(cap, p[kind]), cap, tip: p[kind] >= cap ? DONE[kind] : this.tip(r, kind) })), ready: full && old, why: full && !old ? `The circle is full. ${this.R.name(r)} has to reach level ${FLOOR[r.stage]} first, it is level ${r.level}.` : '' };
  }
  tip(r, kind) {
    const cls = this.R.data(r).cls, v = this.g.data.villages?.[cls], f = this.byCls[cls];
    if (kind === 'train') return `Do a short drill in the yard of any class village${v ? `. ${v.village} teaches this ring a quarter more` : ''}.`;
    if (kind === 'battle') return 'Fight with this ring in your hand. Stronger enemies teach more.';
    if (kind === 'task') return 'Give it a job at your base, help people with its power, or finish quest steps with it in your hand.';
    return f ? `Look for a ${f.name}${v ? ` in ${v.region}` : ''} and feed it to the ring. Finds of other classes help a little.` : 'Feed it something that glows.';
  }

  // ---- growing -----------------------------------------------------------------------------------------------
  add(uid, kind, points, o = {}) {
    const r = this.R.get(uid), n = Math.round(points || 0); if (!r || n <= 0 || !KINDS.includes(kind) || !this.grows(r)) return { added: 0, left: 0, full: false };
    const was = this.sum(r), add = Math.min(n, this.room(uid, kind)); if (add > 0) this.points(r)[kind] += add; const have = was + add, left = this.room(uid, kind), full = have >= NEED[r.stage];
    if (add > 0) { this.g.bus.emit('grow', { uid, id: r.id, kind, add, was, have, need: NEED[r.stage], why: o.why || '' }); this.look(r); } return { added: add, left, full };
  }
  /** Tells everybody once when a ring may change. */
  look(r) { if (!r || r.told || !this.ready(r)) return; r.told = true; this.R.dress(r); this.g.bus.emit('grow:ready', { uid: r.uid, id: r.id }); this.g.audio?.play?.('ring_full'); }
  /** A full ring in your hand hums, very softly, until you let it grow. */
  hum(dt) {
    if ((this.ht = (this.ht || 0) - dt) > 0) return; this.ht = 0.5; const g = this.g, r = this.R.current, on = !!r && g.player?.mode === 'human' && !g.combat?.inFight && !this.R.companion && !g.paused && this.ready(r); if (on === !!this.song) return; if (on) this.song = g.audio?.loop?.('crystal', { gain: 0.16, rate: 1.12 }) || null; else { this.song?.(); this.song = null; }
  }
  /** After a change: a new circle, empty. */
  clear(r) { r.grow = { train: 0, battle: 0, task: 0, find: 0 }; r.told = false; }
  /** Rings from saves that are older than the circle get half of it, so nobody starts from nothing. */
  old(r) { if (!this.grows(r)) return; const n = NEED[r.stage] / 2; r.grow = { train: 0, battle: Math.round(n * 0.6), task: Math.round(n * 0.4), find: 0 }; }

  /** A won fight. The ring that fought gets all of it, the two others in your hand 40 percent. */
  fought(e) {
    const a = e?.actor; if (!a || a.grown || a.team === 'player' || a.uid) return; if (e.won === false || !(a.wild || a.boss || e.duel)) return; if (e.won === undefined && !(a.wild || a.boss)) return; a.grown = true;
    const main = this.R.get(e.uid) || this.R.out || this.R.current, lv = e.level || a.level || 1; for (const u of this.R.equipped) { const r = this.R.get(u); if (!r) continue; const n = (a.boss ? BOSS : FIGHT) * clamp(1 + (lv - r.level) * 0.08, a.boss ? 0.75 : 0.34, a.boss ? 1.25 : 2); this.add(u, 'battle', Math.max(1, n * (r === main ? 1 : OTHERS)), { why: a.boss ? 'boss' : 'fight' }); }
    if (main && !this.R.equipped.includes(main.uid)) this.add(main.uid, 'battle', a.boss ? BOSS : FIGHT, { why: 'fight' });
  }
  /** A finished job at a base. */
  worked(uid) { return this.add(uid, 'task', JOB, { why: 'job' }); }
  /** Its power helped somebody or opened something. The same place counts once a day. */
  help(uid, pos) { const day = this.g.world?.day || 1, key = pos ? Math.round(pos.x / 8) + ':' + Math.round(pos.z / 8) : 'x'; if (this.helped.get(key) === day) return null; if (this.helped.size > 200) this.helped.clear(); this.helped.set(key, day); return this.add(uid, 'task', HELP, { why: 'help' }); }

  feed(uid, itemId) {
    const g = this.g, R = this.R, r = R.get(uid), f = this.byItem[itemId]; if (!r || !f || !(g.story?.count?.(itemId) > 0)) return 0; const no = (t) => { g.ui?.toast?.(t, { icon: 'ring' }); g.audio?.play?.('denied', { gain: 0.6 }); return 0; };
    if (!this.grows(r)) return no(`${R.name(r)} is grown. It only likes the smell.`); if (!this.room(uid, 'find')) return no(this.full(r) ? `The circle of ${R.name(r)} is full.` : `${R.name(r)} has had enough of these for now. Train it, fight with it, let it help.`);
    if (!g.story.take(itemId, 1)) return 0; const own = R.data(r).cls === f.cls, q = this.add(uid, 'find', own ? OWN : FAR, { why: itemId }); R.bondUp(r, own ? 4 : 1.5); r.mood = R.moodOf(r); const c = R.bodyOf(r); c?.play?.('eat'); if (c?.pos) g.fx?.burst?.(c.pos.clone().setY(c.pos.y + (c.height || 1) * 0.6), { cls: f.cls, size: 1.2, power: 0.8 });
    g.audio?.play?.('ring_feed', { gain: 0.9 }); g.bus.emit('care', { uid, kind: 'find', loved: own }); return q.added;
  }
}
