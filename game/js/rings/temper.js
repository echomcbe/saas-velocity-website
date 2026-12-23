// Tempering: what a village ring smith does. Five steps, each a little stronger (combat adds 4 % life, attack and defence for every step). At step 3 one attack can be cut anew, at step 5 a second one.
// Nothing is ever lost here: a poor strike still tempers the ring, good strikes give a piece of the material back.
//   rings.anvil  next(uid) -> {step, cost, can, why}   temper(uid, {quality, npc, cls}) -> true/false (plays the hammer scene when no quality is given)   options(uid) -> [{moveId, choices}]   recut(uid, moveId, 0|1)
//   The rules for cutting are in data/recuts.json.
import { forgeScene } from './forgescene.js';

const NEED = [2, 3, 5, 7, 10], COINS = [20, 45, 90, 160, 260], round = (v, s = 1) => Math.round(v / s) * s, NEAR = 26;
export class Temper {
  constructor(g, rings) { this.g = g; this.rings = rings; this.R = null; this.at = null; this.smiths = {}; this.made = new Map(); this.ownScene = true; }
  async init() {
    const g = this.g; if (g.data.recuts) this.R = g.data.recuts; else try { this.R = g.data.recuts = await (await fetch(new URL('../../data/recuts.json', import.meta.url))).json(); } catch (e) { this.R = { kinds: {}, classes: {}, moves: {} }; }
    g.bus.on('smith', (e) => { this.at = { cls: e?.cls, npc: e?.npc, x: g.player?.pos?.x ?? 0, z: g.player?.pos?.z ?? 0 }; });
  }
  pack() { return { v: 1, smiths: this.smiths }; }
  unpack(s) { this.smiths = s?.smiths || {}; }
  /** The class of the smith you are standing with, or null. Without a story there is always one. */
  smith() { const g = this.g, a = this.at, p = g.player?.pos; if (a?.cls && (!p || Math.hypot(p.x - a.x, p.z - a.z) < NEAR)) return a.cls; const v = g.story?.nights?.village?.(); if (v) return v.cls || Object.entries(g.data.classes || {}).find(([, c]) => c.village === v.name)?.[0] || null; return null; }
  item(cls) { return this.g.data.items?.['m_' + cls] ? 'm_' + cls : 'ore'; }
  cost(uid) { const r = this.rings.get(uid), n = r?.temper | 0; if (!r || n >= 5) return null; const own = this.rings.data(r).cls, here = this.smith() || own, k = NEED[n] - (here === own ? 1 : 0), c = { [this.item(here)]: k }; if (n >= 2) c.ore = n; if (n === 4) c.crystal = 2; c.washer = COINS[n]; return c; }
  next(uid) {
    const r = this.rings.get(uid); if (!r) return null; const n = r.temper | 0; if (n >= 5) return null; const cost = this.cost(uid), bag = this.bag(), at = this.smith(), rich = Object.entries(cost).every(([k, q]) => bag.count(k) >= q), here = !!at || !this.g.story?.count, own = this.rings.data(r).cls;
    return { step: n + 1, cost, can: rich && here, why: !here ? 'Only a ring smith can do this. Every village has one.' : at === own ? 'This smith grew up with rings like yours. It takes one piece less.' : rich ? '' : `${this.g.data.items?.[this.item(at || own)]?.name || 'This material'} comes from the ${this.g.data.classes?.[at || own]?.name.toLowerCase() || ''} creatures around here.` };
  }
  bag() { const C = this.rings.charms, S = this.g.story; return C?.bag || (S?.count ? S : { count: () => 99, take: () => true, give() {} }); }

  /** One step up. Resolves when the ring lies in your hand again. */
  async temper(uid, o = {}) {
    const g = this.g, r = this.rings.get(uid); if (!r || this.busy) return false; if (o.cls) this.at = { cls: o.cls, npc: o.npc, x: g.player?.pos?.x ?? 0, z: g.player?.pos?.z ?? 0 }; const q = this.next(uid); if (!q || (!q.can && !o.free)) return false; this.busy = true;
    try {
      let quality = o.quality; const own = this.rings.data(r).cls, here = this.smith() || own; if (quality === undefined) { const res = await forgeScene(g, { mode: 'temper', id: r.id, stage: r.stage, cls: own, smith: here, from: r.temper | 0, trinkets: r.trinkets, name: this.rings.name(r) }); if (!res || res.left) return false; quality = res.quality; }
      const bag = this.bag(); if (!o.free) for (const [k, n] of Object.entries(q.cost)) bag.take(k, n); r.temper = q.step; this.smiths[here] = (this.smiths[here] || 0) + 1; this.made.delete(uid); if (quality > 0.85 && !o.free) bag.give(this.item(here), 1); if (quality > 0.6) this.rings.bondUp?.(r, 2); g.save?.write?.();
      if (o.quality === undefined && g.ui?.open) setTimeout(() => { if (!g.ui.current) g.ui.open('temper', { uid, cls: here, npc: this.at?.npc }); }, 260); return true;
    } finally { this.busy = false; }
  }

  // ---------- cutting attacks anew ----------
  allowed(r) { const n = r?.temper | 0; return n >= 5 ? 2 : n >= 3 ? 1 : 0; }
  /** The two cuts of one attack, ready to be laid over the old one. */
  cuts(d, m) {
    const key = m.id; let c = this.made.get(key); if (c) return c; const R = this.R || {}, C = R.classes?.[d.cls] || {}, hand = R.moves?.[m.id], kind = m.kind === 'dash' && !m.power ? 'dash0' : ['shield', 'heal', 'buff'].includes(m.kind) && m.range > 0 ? m.kind + '+' : m.kind, L = hand || R.kinds?.[kind] || []; const word = (s) => s.replace(/\{stuff\}/g, C.stuff || 'force').replace(/\{Stuff\}/g, (C.stuff || 'force').replace(/^./, (q) => q.toUpperCase())).replace(/\{bits\}/g, C.bits || 'pieces');
    c = L.map((q) => { const x = { ...(q.x || {}) }, o = { name: q.name || `${m.name}, ${q.cut}`, kind: m.kind, power: m.power, cost: m.cost, cool: m.cool, range: m.range, ...(q.set || {}), text: word(q.text) }; if (!hand) for (const [k, v] of Object.entries(C.x || {})) x[k] = (x[k] || 1) * v; for (const k of ['power', 'cost', 'range']) if (x[k]) o[k] = Math.round(o[k] * x[k]); if (x.cool) o.cool = round(o.cool * x.cool, 0.1); o.cool = +o.cool.toFixed(1); return o; }); this.made.set(key, c); return c;
  }
  options(uid) {
    const r = this.rings.get(uid), n = this.allowed(r); if (!n) return []; const d = this.rings.data(r), done = Object.keys(r.recuts || {}), full = done.length >= n, top = Math.min(3, r.stage || 1); return (d.moves || []).filter((m) => m.cost > 0 && (m.stage || 1) <= top && (!full || done.includes(m.id))).map((m) => ({ moveId: m.id, choices: this.cuts(d, m) })).filter((q) => q.choices.length === 2);
  }
  /** choice 0 or 1. The same choice again gives the old attack back, and the place is free for another one. */
  recut(uid, moveId, choice) {
    const r = this.rings.get(uid), q = this.options(uid).find((o) => o.moveId === moveId), c = q?.choices[choice]; if (!c) return false; const L = (r.recuts ||= {}); if (L[moveId]?.name === c.name) delete L[moveId]; else L[moveId] = { ...c, choice }; this.rings.dress?.(r); return true;
  }
}
