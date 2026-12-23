// Things to find and touch: lost backpacks, ring pieces, travel shrines, lookouts, small secrets. The list is data/places.json.
import * as THREE from 'three';
import { View } from './view.js';
import { build } from './build.js';

const V = new THREE.Vector3(), WORD = { backpack: 'Open the backpack', piece: 'Pick up the ring piece', shrine: 'Touch the shrine', secret: 'Look closer' };
export class Finds {
  constructor(P) { this.P = P; this.g = P.g; this.byId = new Map(); this.list = []; this.got = {}; this.shown = new Map(); this.t = 0; this.ask = null; }
  async init() {
    const g = this.g, D = g.data.places || {}; for (const k of ['cities', 'arenas', 'gates', 'shrines', 'backpacks', 'pieces', 'npcSpots', 'lookouts', 'secrets', 'landmarks']) for (const q of Array.isArray(D[k]) ? D[k] : Object.values(D[k] || {})) if (q?.id) { if (!this.byId.has(q.id)) this.byId.set(q.id, q); }
    for (const [k, kind] of [['backpacks', 'backpack'], ['pieces', 'piece'], ['shrines', 'shrine'], ['lookouts', 'lookout'], ['secrets', 'secret']]) for (const q of D[k] || []) this.list.push({ kind, q, x: q.pos[0], y: q.pos[1], z: q.pos[2], r: kind === 'lookout' ? 7 : kind === 'shrine' ? 3 : 2.1 });
    g.save?.slice?.('places', () => ({ got: this.got }), (s) => { this.got = s?.got || {}; }); this.kinds = {}; for (const k of ['backpack', 'piece']) this.kinds[k] = await build({ file: 'things', key: k });
  }
  /** Height that fits the finished ground, once it is known. */
  settle(f) { if (f.done) return; const w = this.P.world, y = w.groundAt(f.x, f.y + 1, f.z); if (Math.abs(y - f.y) < 6) f.y = y; f.done = true; }
  update(dt) {
    const g = this.g, p = g.player?.pos; if (!p) return; const sys = g.settings?.v?.reducedMotion; if ((this.t -= dt) <= 0) { this.t = .25; let near = null, nd = 1e9; for (const f of this.list) { const d = Math.hypot(f.x - p.x, f.z - p.z), have = this.got[f.q.id], thing = this.kinds[f.kind]; if (thing && !have && d < 90) { if (!this.shown.has(f)) { this.settle(f); const v = new View(thing, V.set(f.x, f.y, f.z), this.P.M, [200, 60, 40]); while (!v.feed(9)); v.root.rotation.y = f.q.yaw || 0; this.P.root.add(v.root); this.shown.set(f, v); } } else if (this.shown.has(f)) { this.shown.get(f).dispose(); this.shown.delete(f); }
      if (d < f.r && Math.abs(p.y - f.y) < 3 && !(have && f.kind !== 'shrine')) { if (f.kind === 'lookout') this.take(f); else if (f.kind === 'shrine' && !have) this.take(f); else if (f.kind !== 'shrine' && d < nd) { nd = d; near = f; } } } if (near !== this.ask) { this.ask = near; g.ui?.prompt?.(near ? near.q.prompt || WORD[near.kind] : undefined, 'interact'); } }
    for (const v of this.shown.values()) v.update(dt, g.camera.position, this.P.night, sys); if (this.ask && g.player?.controlled !== false && !g.ui?.current && g.input.hit('interact')) { const f = this.ask; this.ask = null; g.ui?.prompt?.(); this.take(f); }
  }
  take(f) {
    const g = this.g, q = f.q; if (this.got[q.id]) return; this.got[q.id] = 1; const v = this.shown.get(f); if (v) { v.dispose(); this.shown.delete(f); } V.set(f.x, f.y + .8, f.z);
    if (f.kind === 'backpack') { if (g.rings && Number.isFinite(g.rings.capacity)) { try { g.rings.capacity += q.room || 2; } catch (e) { /* the bag counts for itself */ } } g.bus.emit('backpack', { id: q.id, room: q.room || 2 }); for (const [id, n] of Object.entries(q.items || {})) g.story?.give?.(id, n); g.ui?.toast?.(q.text || 'You found a backpack. There is room for more rings now.', { icon: 'backpack', kind: 'great' }); }
    else if (f.kind === 'piece') { const P = g.rings?.pieces; let n = 0; for (const o of this.list) if (o.kind === 'piece' && o.q.ring === q.ring && this.got[o.q.id]) n++; if (P && typeof P === 'object') P[q.ring] = Array.isArray(P[q.ring]) ? [...P[q.ring], q.n] : n; g.bus.emit('piece', { id: q.ring, n, of: q.of || 4 }); }
    else if (f.kind === 'shrine') { g.bus.emit('shrine', { id: q.id, name: q.name, first: true }); g.ui?.toast?.(`${q.name}. You can travel here now.`, { icon: 'shrine', kind: 'good' }); }
    else if (f.kind === 'lookout') { g.bus.emit('lookout', { id: q.id, name: q.name }); g.ui?.discover?.(q.name, q.text || ''); }
    else { g.bus.emit('lore', { id: q.id, title: q.name, text: q.text }); for (const [id, n] of Object.entries(q.items || {})) g.story?.give?.(id, n); }
    g.fx?.burst?.(V.clone(), { cls: q.cls || 'light', size: 1, power: .6 }); g.audio?.play?.(f.kind === 'shrine' ? 'shrine' : 'pickup', { pos: V });
  }
  dispose() { for (const v of this.shown.values()) v.dispose(); this.shown.clear(); }
}
