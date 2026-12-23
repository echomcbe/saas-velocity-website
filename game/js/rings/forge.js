// The Ring Forge under Cinderhorn: broken rings that lie about in the world become twelve creatures that live nowhere in the wild.
//   rings.smithy  recipes []   pieces {recipe: [piece numbers]}   forged {recipe: true}   near true while you stand in the hall and the hearth is lit
//                 canForge(id) -> {ok, why, got, of, parents: [{id, have}], items: [{id, need, have}]}   forge(id) -> true, false (not at the forge), null (something is missing, or the player walked away)
//                 addPiece(id, n) for pieces that come from somewhere else (a quest, a chest)   paint(body) gives a forged creature its own colours
//   Everything about the rings is in data/recipes.json. The pieces that lie in the world are handed to world/places/finds.js, which shows them and lets you pick them up.
import * as THREE from 'three';
import { forgeScene, running } from './forgescene.js';
import { SPOTS } from '../world/layout.js';

const HALL = SPOTS.find((s) => s.id === 'forge') || null, RAD = Math.PI / 180;
export class Forge {
  constructor(g, rings) { this.g = g; this.rings = rings; this.recipes = []; this.byId = {}; this.pieces = {}; this.forged = {}; this.busy = false; this.nudged = new Set(); this.painted = new WeakSet(); this.scene = { play: (o) => forgeScene(g, o), get running() { return running(); } }; }
  async init() {
    const g = this.g; let R = g.data.recipes; if (!R?.recipes) { try { R = g.data.recipes = await (await fetch(new URL('../../data/recipes.json', import.meta.url))).json(); } catch (e) { R = { recipes: [] }; } } this.recipes = R.recipes; const by = (g.data.byId ||= {});
    for (const r of this.recipes) { this.byId[r.id] = r; this.pieces[r.id] ||= []; if (!by[r.ring]) by[r.ring] = r.creature; }
    try { const T = await (await import('../creatures/model.js')).creatureTables(); for (const r of this.recipes) { const c = r.creature; T.byId[c.id] ||= c; for (const x of ['', '_s1', '_s2']) if (!T.models[c.id + x] && T.models[c.model + x]) T.models[c.id + x] = T.models[c.model + x]; if (!T.motion[c.id] && T.motion[c.model]) T.motion[c.id] = T.motion[c.model]; } } catch (e) { /* no creatures here, as on a test page */ }
    if (g.world?.land) this.scatter(); g.bus.on('piece', (e) => { const r = this.byId[e?.id]; if (r && this.have(r.id) >= r.of && !this.forged[r.id]) setTimeout(() => g.ui?.toast?.(`All the pieces of a broken ring! The Ring Forge can make it whole.`, { icon: 'forge', kind: 'great' }), 2600); }); this.loop();
  }
  dispose() { clearTimeout(this.timer); this.offSpot?.(); }
  pack() { return { v: 1, pieces: this.pieces, forged: this.forged }; }
  unpack(s) { for (const [k, v] of Object.entries(s?.pieces || {})) if (this.byId[k]) this.pieces[k] = Array.isArray(v) ? [...new Set(v)] : Array.from({ length: +v || 0 }, (_, i) => i); this.forged = { ...(s?.forged || {}) }; }

  // ---------- where the pieces lie ----------
  /** finds flat dry ground near a small place; always the same for the same piece */
  ground(p) {
    const w = this.g.world, s = SPOTS.find((q) => q.id === p.spot); if (p.pos) return p.pos; if (!s) return null; let best = null, bs = 1e9; const n = new THREE.Vector3();
    for (let i = 0; i < 46; i++) { const a = (p.a + i * 47) * RAD, d = p.d + (i % 6) * 2.2 + i * 0.45, x = s.x + Math.sin(a) * d, z = s.z + Math.cos(a) * d, y = w.heightAt(x, z), wet = w.waterInfo?.(x, z, y), up = w.normalAt ? w.normalAt(x, z, n).y : 1; if (wet && wet.depth > -0.15) continue; if (w.lavaAt?.(x, z) > y - 0.3) continue; const k = (1 - up) * 60 + i * 0.12; if (k < bs) { bs = k; best = [x, y, z]; } if (up > 0.94) break; }
    return best;
  }
  scatter() {
    const g = this.g, F = g.world.places?.finds, all = ((g.data.places ||= {}).pieces ||= []); for (const r of this.recipes) for (const p of r.pieces) {
      if (all.some((q) => q.ring === r.id && q.n === p.n)) continue; const pos = this.ground(p); if (!pos) continue; const q = { id: `${r.id}_${p.n}`, pos: pos.map((v) => +v.toFixed(2)), ring: r.id, n: p.n, of: r.of, cls: r.cls, yaw: (p.a * RAD) % 6.28, spot: p.spot }; all.push(q); if (F?.list && !F.byId.has(q.id)) { F.byId.set(q.id, q); F.list.push({ kind: 'piece', q, x: q.pos[0], y: q.pos[1], z: q.pos[2], r: 2.1 }); }
    }
  }
  /** once the houses around it are built, a piece moves out from under them */
  nudge() { const g = this.g, L = g.world?.places?.finds?.list, p = g.player?.pos; if (!L || !p || !g.world.collide) return; for (const f of L) { if (f.kind !== 'piece' || this.nudged.has(f.q.id) || Math.hypot(f.x - p.x, f.z - p.z) > 60) continue; this.nudged.add(f.q.id); const v = new THREE.Vector3(f.x, g.world.heightAt(f.x, f.z) + 0.1, f.z), x = v.x, z = v.z; for (let i = 0; i < 4; i++) g.world.collide(v, 0.9, 1.2); if (Math.hypot(v.x - x, v.z - z) < 0.05) continue; f.x = v.x; f.z = v.z; f.y = g.world.groundAt?.(v.x, v.y + 1, v.z) ?? v.y; const w = g.world.places.finds.shown?.get(f); if (w) w.root.position.set(f.x, f.y, f.z); } }

  // ---------- what you have ----------
  have(id) { const p = this.pieces[id]; return Array.isArray(p) ? new Set(p).size : +p || 0; }
  addPiece(id, n) { const r = this.byId[id]; if (!r) return false; const L = (this.pieces[id] ||= []); if (n === undefined) n = [0, 1, 2, 3, 4, 5].find((i) => i < r.of && !L.includes(i)); if (n === undefined || L.includes(n)) return false; L.push(n); this.g.bus.emit('piece', { id, n: L.length, of: r.of }); return true; }
  bag() { const C = this.rings.charms, S = this.g.story; return C?.bag || (S?.count ? S : null); }
  canForge(id) {
    const r = this.byId[id]; if (!r) return { ok: false, why: 'Nobody knows this ring.' }; const bag = this.bag(), got = this.have(id), parents = r.parents.map((p) => ({ id: p, name: this.g.data.byId[p]?.name || p, have: this.rings.owned.some((o) => o.id === p) })), items = Object.entries(r.needs || {}).map(([k, n]) => ({ id: k, need: n, have: bag ? bag.count(k) : n })), lack = parents.filter((p) => !p.have), poor = items.filter((i) => i.have < i.need);
    const why = this.forged[id] ? 'This ring is whole again.' : got < r.of ? `${r.of - got} ${r.of - got === 1 ? 'piece is' : 'pieces are'} still missing.` : lack.length ? `It needs to see the ${lack.length > 1 ? 'rings' : 'ring'} of ${lack.map((p) => p.name).join(' and ')} to remember its shape.` : poor.length ? `You need ${poor.map((i) => `${i.need - i.have} more ${this.g.data.items?.[i.id]?.name || i.id}`).join(' and ')}.` : ''; return { ok: !why, why, got, of: r.of, parents, items };
  }
  get lit() { const S = this.g.story; return !S?.flags || !S.byId?.f_cold || !!S.flags['forge:open']; }
  inside(r = 25) { const p = this.g.player?.pos; if (!this.g.world?.land || !HALL || !p) return !this.g.world?.land; return Math.hypot(p.x - HALL.x, p.z - HALL.z) < r; }
  get near() { return this.lit && this.inside(); }
  atForge() { return this.near; }

  // ---------- the ceremony ----------
  async forge(id, o = {}) {
    const g = this.g, r = this.byId[id]; if (!r || this.busy) return null; if (!o.free && !this.near) return false; const c = this.canForge(id); if (!c.ok && !o.free) { g.ui?.toast?.(c.why, { icon: 'forge' }); return null; } this.busy = true;
    try {
      const d = g.data.byId[r.ring] || r.creature, res = o.quality !== undefined ? { quality: o.quality } : await forgeScene(g, { mode: 'forge', record: d, cls: r.cls, parents: r.parents, pieces: r.of, name: d.name, title: 'Three pieces, and the shapes of two rings', line: `${d.title}. ${d.ring.look}` }); if (!res || res.left) return null;
      const bag = this.bag(); if (bag && !o.free) for (const i of c.items) bag.take(i.id, i.need); this.forged[id] = true; const kin = this.rings.owned.filter((q) => r.parents.includes(q.id)), lv = Math.max(5, Math.round(kin.reduce((a, q) => a + q.level, 0) / (kin.length || 1))) + (res.quality > 0.85 ? 2 : res.quality > 0.6 ? 1 : 0); if (g.ui) { g.ui.quietRings = true; setTimeout(() => { g.ui.quietRings = false; }, 2600); }
      const ring = this.rings.add(r.ring, { level: lv, stage: 3, from: 'forge' }); if (ring) { ring.forged = true; if (res.quality > 0.6) this.rings.bondUp?.(ring, 10); } g.bus.emit('forge:done', { id, ring: r.ring, uid: ring?.uid, quality: res.quality }); g.save?.write?.(); setTimeout(() => g.ui?.toast?.(res.quality > 0.85 ? `Three true blows. ${d.name} begins at level ${lv}.` : `${d.name} has moved in. It begins at level ${lv}.`, { id: r.ring, kind: 'great' }), 700); return true;
    } finally { this.busy = false; }
  }

  // ---------- standing at the great anvil ----------
  loop() {
    const step = () => { let wait = 900; try { const g = this.g; if (g.ready !== false && !g.paused) { this.nudge(); if (!this.offSpot && HALL && g.world?.land && g.player?.addInteract) { const at = new THREE.Vector3(HALL.x, 0, HALL.z); this.offSpot = g.player.addInteract({ r: 15, pos: () => { at.y = g.player.pos.y; return at; }, text: () => (this.lit ? 'Look at the broken rings' : 'Touch the cold hearth'), turn: false, when: () => !this.rings.busy && !this.busy, fn: () => (this.lit ? g.ui?.open?.('forge', this.best()) : g.ui?.toast?.('The great hearth is cold. Somebody on this mountain must know how to wake it.', { icon: 'forge' })) }); } } } catch (e) { if (!this.warned) { this.warned = 1; console.error('forge: ' + (e?.stack || e)); } } this.timer = setTimeout(step, wait); }; this.timer = setTimeout(step, 800);
  }
  best() { return (this.recipes.find((r) => this.canForge(r.id).ok) || this.recipes.find((r) => this.have(r.id) >= r.of && !this.forged[r.id]) || this.recipes.find((r) => this.have(r.id) > 0 && !this.forged[r.id]))?.id; }

  /** A forged creature borrows the body of a relative and wears its own colours. */
  paint(c) { const v = c?.data?.variant, i = c?.view?.info; if (!v || !i?.setTint || this.painted.has(i)) return; this.painted.add(i); i.setTint(v.tint, v.amount); if (v.glow) i.setGlow?.(v.shine ?? 0.4, v.glow); }
}
export const forgePieces = (g) => g.data.places?.pieces || [];
