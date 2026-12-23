// Turns the names of places used by the quests into points in the world. Uses data/places.json when the map gives a better point of the same name.
import * as THREE from 'three';
import { SPOTS, REGIONS, ARENAS, ISLES, toWorld } from '../world/layout.js';

const spots = Object.fromEntries(SPOTS.map((s) => [s.id, s])), HOME = spots.windmill;
export class Places {
  constructor(g, anchors) { this.g = g; this.A = anchors || {}; this.flat = !!g.query?.get('flat'); this.memo = new Map(); this.extra = {}; }
  /** x, z, r and a guess for the height of the floor (islands in the sky, caves). */
  raw(name) {
    const P = this.g.data.places || {}, own = P.points?.[name] || P.anchors?.[name]; if (own) { const a = Array.isArray(own) ? { x: own[0], y: own.length > 2 ? own[1] : null, z: own[own.length - 1] } : own, base = this.A[name]; return { x: a.x, y: a.y ?? null, z: a.z, r: a.r || base?.[3] || 8, exact: true }; }
    const q = this.A[name]; if (!q || q[0] === 'none') return null; const [w, a, b, r] = q, i = w.indexOf(':'), kind = i < 0 ? w : w.slice(0, i), id = w.slice(i + 1);
    if (kind === 'map') { const [x, z] = toWorld(a, b), isle = ISLES.find((s) => Math.hypot(s.x - x, s.z - z) < s.r); return { x, z, r, y: isle ? isle.y : null }; }
    const s = kind === 'site' ? REGIONS[id]?.site : kind === 'arena' ? ARENAS[id] : spots[id]; if (!s) return null; let x = s.x + a, z = s.z + b, y = s.h ?? null;
    if (kind === 'arena' && b === 26) { const out = Math.max(26, s.r - 10); z = s.z + out; } // the lamp of a gate stands at the edge of the ring, not in the fight
    return { x, z, r: r || s.r || 8, y };
  }
  /** Point for a place name, a person's id or {x,z}. Null when unknown. The same object comes back every time, so do not change it. */
  at(name) {
    if (!name) return null; if (typeof name === 'object') return name; const m = this.memo.get(name); if (m) { if (this.g.time - m.t > 4 || m.t > this.g.time) this.floor(m); return m; }
    const q = this.extra[name] || this.raw(name); if (!q) return null; const p = new THREE.Vector3(q.x, 0, q.z); if (this.flat && !this.extra[name]) this.squeeze(p); p.r = q.r; p.hint = this.flat ? null : q.y; p.name = name; if (!this.flat && !q.exact) this.free(p); this.floor(p); this.memo.set(name, p); return p;
  }
  /** On the plain test field everything moves close together round the mill, in the right directions. */
  squeeze(p) { p.x -= HOME.x; p.z -= HOME.z; const d = Math.hypot(p.x, p.z); if (d > 300) { const k = (300 + (d - 300) * 0.06) / d; p.x *= k; p.z *= k; } return p; }
  floor(p) { const w = this.g.world; p.t = this.g.time; const h = w.heightAt?.(p.x, p.z) ?? 0; p.y = p.hint != null ? w.groundAt(p.x, p.hint + 3, p.z) : w.groundAt ? w.groundAt(p.x, h + 1.5, p.z) : h; if (!Number.isFinite(p.y) || (p.hint != null && Math.abs(p.y - p.hint) > 40)) p.y = Number.isFinite(h) ? h : 0; return p; }
  /** Moves a point out of walls and deep water. */
  free(p, r = 1.2) {
    const w = this.g.world, wet = (x, z) => { const h = w.heightAt?.(x, z) ?? 0, l = w.waterAt?.(x, z) ?? -Infinity; return p.hint == null && l - h > 0.9; };
    if (wet(p.x, p.z)) for (let i = 1; i < 60; i++) { const a = i * 2.4, d = 3 + i * 1.6, x = p.x + Math.cos(a) * d, z = p.z + Math.sin(a) * d; if (!wet(x, z)) { p.x = x; p.z = z; break; } }
    const y = p.y; this.floor(p); w.collide?.(p, r); p.y = y; return p;
  }
  near(name, pos, r) { const p = this.at(name); if (!p) return false; const dx = p.x - pos.x, dz = p.z - pos.z; return dx * dx + dz * dz < (r || p.r) ** 2 && Math.abs(p.y - pos.y) < 45; }
  regionId(pos) { const w = this.g.world, r = w.regionAt?.(pos.x, pos.z); return r?.id || (r?.name && Object.values(REGIONS).find((q) => q.name === r.name)?.id) || 'goldgrass'; }
  regionName(id) { return REGIONS[id]?.name || this.g.data.world?.regions?.find?.((r) => r.id === id)?.name || id; }
  reset() { this.memo.clear(); }
}
