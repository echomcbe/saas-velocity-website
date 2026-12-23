// Keeps the built animals: asks the workers for a shape when somebody needs it, turns the answer into GPU data, and forgets shapes nobody has seen for a while.
import * as THREE from 'three';
import { measure } from './moves.js';
const SIZE = { low: [256, 128, 64], medium: [512, 256, 64], high: [512, 256, 64] };
export class Shapes {
  constructor(g) { this.g = g; this.map = new Map(); this.queue = []; this.n = 0; this.wait = new Map(); this.sizes = SIZE[g.quality?.name] || SIZE.medium; this.hands = []; this.dead = false; this.built = 0; this.ms = 0; this.count = g.quality?.name === 'low' ? 1 : 2; }
  start() { if (this.hands.length || this.local) return; try { for (let i = 0; i < this.count; i++) { const w = new Worker(new URL('./forge/worker.js', import.meta.url), { type: 'module' }), h = { w, busy: null }; w.onmessage = (e) => this.done(h, e.data); w.onerror = (e) => { e.preventDefault?.(); this.fail(h); }; this.hands.push(h); } } catch (e) { this.local = true; } }
  fail(h) { const j = h.busy; h.w.terminate(); this.hands = this.hands.filter((q) => q !== h); if (j) this.queue.unshift(j); if (!this.hands.length) this.local = true; this.next(); } // no workers here: build on the main thread, one now and then
  entry(id) { let s = this.map.get(id); if (!s) this.map.set(id, (s = { id, lods: [null, null, null], asked: [false, false, false], info: null, used: this.g.time || 0 })); return s; }
  /** The best version we have of a shape at this level of detail, or null. Asks for the right one if it is missing. */
  get(id, lod) { const s = this.entry(id); s.used = this.g.time; if (!s.lods[lod] && !s.asked[lod]) this.ask(s, lod); return s.lods[lod] || (lod === 0 ? s.lods[1] || s.lods[2] : lod === 1 ? s.lods[2] || s.lods[0] : s.lods[1] || s.lods[0]); }
  info(id) { const s = this.entry(id); if (!s.info && !s.asked[1] && !s.asked[2]) this.ask(s, 1); return s.info; }
  ask(s, lod) { s.asked[lod] = true; this.queue.push({ s, lod }); this.queue.sort((a, b) => (a.s.info ? 1 : 0) - (b.s.info ? 1 : 0) || b.lod - a.lod); this.start(); this.next(); }
  next() { if (this.dead) return; for (const h of this.hands) if (!h.busy && this.queue.length) { h.busy = this.queue.shift(); h.w.postMessage({ n: ++this.n, id: h.busy.s.id, lod: h.busy.lod, size: this.sizes[h.busy.lod] }); } }
  done(h, d) { if (d.up || this.dead) return; const j = h.busy; h.busy = null; if (d.error) { console.warn('wildlife shape', j?.s.id, d.error); this.next(); return; } this.accept(j.s, j.lod, d.m); this.next(); }
  async slow() { // stand-in for the workers
    if (this.building || !this.queue.length) return; this.building = true; try { this.make ||= (await import('./forge/pack.js')).build; const j = this.queue.shift(); if (j && !this.dead) this.accept(j.s, j.lod, this.make(j.s.id, j.lod, this.sizes[j.lod])[0]); } finally { this.building = false; } }
  accept(s, lod, m) {
    const at = (a, n, k) => new THREE.BufferAttribute(a, n, k), t = new THREE.DataTexture(m.tex, m.size, m.size, THREE.RGBAFormat); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = lod ? 2 : 4; t.needsUpdate = true;
    s.lods[lod] = { id: s.id, lod, attr: { position: at(m.pos, 3), normal: at(m.nor, 3), uv: at(m.uv, 2), aB: at(m.bone, 4), aW: at(m.weight, 4, true) }, index: at(m.index, 1), tex: t, tris: m.index.length / 3 }; this.built++; if (!s.info) s.info = Object.assign(measure(m), { unit: m.unit, len: m.box.z1 - m.box.z0, mean: m.mean });
  }
  update() { if (this.local) this.slow(); }
  /** Drops shapes that nobody used for a while. */
  tidy(old, free) { const t = this.g.time; for (const s of this.map.values()) if (t - s.used > old && s.info) for (let l = 0; l < 3; l++) if (s.lods[l]) { free(s.lods[l]); s.lods[l].tex.dispose(); s.lods[l] = null; s.asked[l] = false; } }
  dispose() { this.dead = true; for (const h of this.hands) h.w.terminate(); this.hands.length = 0; for (const s of this.map.values()) for (const l of s.lods) l?.tex.dispose(); this.map.clear(); }
}
