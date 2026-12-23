// Things to pick, trees to fell and stones to break. What was taken is remembered in the save and grows back after a while.
import * as THREE from 'three';
import { clamp, lerp, smooth } from '../../util.js';
import { KINDS, def, mixC, mulC, foot, roots } from './kinds.js';
import { BIG } from './place.js';
import { SURF } from './cells.js';

// Trees without wood: giants, glowing and soft ones, corals, cacti.
const NO_WOOD = /^(elder_giant|elder_shroom|elder_fern|bloom_tulip|cinder_vent|cinder_ember|mire_pitcher|sun_spire|coral_(table|tower|fan)|deep_|hollow_|sky_cloud|dusk_moonpod|frost_bell|cog_filament)/;
export const wood = (id) => (KINDS[id].type !== 'tree' || NO_WOOD.test(id) ? null : 'wood');
/** Names come from data/food.json or data/items.json. */
const nameOf = (g, id) => g.data?.food?.goods?.[id]?.name || g.data?.items?.[id]?.name || id.replace(/_/g, ' ').replace(/^./, (c) => c.toUpperCase());
def('timber', { type: 'plant', h: 0.7, bend: 0, sway: 0, near: true, build(b) { b.tube([[0, 0.24, -0.62], [0, 0.25, 0], [0, 0.24, 0.62]], 0.24, { a: '#7a5c40', a1: '#8a6a4a', uv: 1, sides: 11, pow: 0 }); for (const s of [-1, 1]) b.lathe([0, 0.24, s * 0.62], [[0.24, 0], [0.2, 0.012], [0.12, 0.02], [0.02, 0.016]], { dir: [0, 0, s], a: '#8a6440', a1: '#e8c890', surf: 'grain', sides: 11 }); } });

const GROW_TREE = 2700, m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), v3 = new THREE.Vector3(), ax = new THREE.Vector3(), at = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1);
/** A standing tree without its foot: everything below the cut goes, and the cut shows its rings (taken from the stump). */
function sawn(geo, stump, cut) {
  const A = geo.attributes, P = A.position.array.slice(), K = A.aK.array, I = geo.index.array, n = A.position.count, low = (i) => K[i * 4] < 32 && P[i * 3 + 1] < cut, idx = []; for (let t = 0; t < I.length; t += 3) if (!low(I[t]) || !low(I[t + 1]) || !low(I[t + 2])) idx.push(I[t], I[t + 1], I[t + 2]);
  const B = stump.attributes, SK = B.aK.array, SI = stump.index.array, to = new Map(); for (let t = 0; t < SI.length; t += 3) { const q = [SI[t], SI[t + 2], SI[t + 1]]; if (q.every((i) => SK[i * 4] === SURF.grain)) for (const i of q) { if (!to.has(i)) to.set(i, n + to.size); idx.push(to.get(i)); } }
  for (let i = 0; i < n; i++) if (low(i)) P[i * 3 + 1] = cut; const g = new THREE.BufferGeometry(), all = n + to.size; g.setIndex(new THREE.BufferAttribute(all > 65535 ? new Uint32Array(idx) : new Uint16Array(idx), 1));
  for (const k in A) { if (!B[k] || A[k].isInstancedBufferAttribute) continue; const s = A[k].itemSize, arr = new A[k].array.constructor(all * s); arr.set(k === 'position' ? P : A[k].array); for (const [i, j] of to) { for (let q = 0; q < s; q++) arr[j * s + q] = B[k].array[i * s + q]; if (k === 'position') arr[j * s + 1] = cut; if (k === 'normal') { arr[j * s] = arr[j * s + 2] = 0; arr[j * s + 1] = -127; } } g.setAttribute(k, new THREE.BufferAttribute(arr, s, A[k].normalized)); }
  return g;
}

export class Harvest {
  constructor(f) { this.f = f; this.t = 0; this.gone = new Map(); this.hits = new Map(); this.shakes = []; this.falls = []; this.tick = 0; f.site.cleared = []; f.g.save?.slice?.('flora', () => ({ t: Math.round(this.t), gone: [...this.gone].map(([k, v]) => [k, Math.round(v)]), clear: f.site.cleared }), (d) => { this.t = d.t || 0; this.gone = new Map(d.gone || []); f.site.cleared = d.clear || []; }); }
  /** Marks what was taken earlier in a freshly planted square. */
  apply(c) { if (!c.n) return; const st = this.f.site, some = c.layer === 'g' && st.gather(c.x, c.z, c.size / 2); for (let i = 0; i < c.n; i++) { if (this.gone.size) { const u = this.gone.get(c.key(i)); if (u !== undefined && u > this.t) c.bare[i] = 1; } if (some && st.isClear(c.M[i * 16 + 12], c.M[i * 16 + 14])) c.hide[i] = 1; } }
  /** The picked plant, the broken stone or the stump that takes the place of a kind. */
  bareOf(m) { const id = m.id + '~'; if (m.k.type === 'tree' && !KINDS[id]) this.stump(m); const P = this.f.place; if (KINDS[id]) return P.meta(id); const n = { ...m, id, n: P.metas.length, slot: -1, cols: undefined }; P.metas.push(n); P.byId.set(id, n); return n; }
  stump(m) { // a cut trunk in the colours of its tree
    const g = this.f.batches.get(m.n * 2)?.geo || this.f.batches.get(m.n * 2 + 1)?.geo, a = g ? [0, 1, 2].map((i) => g.attributes.aA.array[i]) : [120, 92, 65], r = clamp(m.cols?.[0]?.r ?? m.k.h * 0.03, 0.14, 0.9); m.trunk = r; m.bark = a; const seed = m.n * 13 + 5;
    KINDS[m.id + '~'] = { id: m.id + '~', type: 'plant', h: 0.7, size: [1, 1], seed, sway: 0, bend: 0, stump: true, build(b) { const y = 0.34 + r * 0.3; b.tube([[0, -0.2, 0], [0, y * 0.5, 0], [0.01, y, 0]], [r * 1.12, r * 0.94], { a, a1: mixC(a, '#ffffff', 0.12), sides: 12, uv: 1.2, lobe: foot(5, 0.6, 3), ground: 0.4 }); b.lathe([0.01, y, 0], [[r * 0.95, -0.005], [r * 0.82, 0.02], [r * 0.4, 0.03], [0.01, 0.03]], { a: mulC(a, 0.9), a1: '#ecd0a0', surf: 'grain', sides: 12, flip: true }); roots(b, 4, r * 0.9, r * 2, { a }); b.col(0, 0, r, y); } };
  }
  info(c, i) { // what one plant gives
    const m = this.f.place.metas[c.K[i]], k = m.k, s = c.S[i]; if (k.gather) return { m, k, item: k.gather.item, group: k.type === 'rock' ? 'mine' : 'pick', tool: k.gather.tool || null, hits: k.gather.hits || 1, n: k.gather.n, grow: k.gather.grow, also: k.gather.also || k.also || (k.gather.item === 'stone' ? { clay: [0, 1] } : null) }; const w = wood(m.id); if (!w) return null; const h = k.h * s; if (h < 2.6 || h > 26) return null; return { m, k, item: w, group: 'fell', tool: 'axe', hits: clamp(Math.round(1.5 + h * 0.22), 2, 6), n: [clamp(Math.round(h * 0.4), 2, 7), clamp(Math.round(h * 0.55), 3, 9)], grow: GROW_TREE, also: { resin: [0, /pine|cypress/.test(m.id) ? 2 : 1] } };
  }
  /** The mesh of the stump, made at once: it has to stand there when the tree tips. */
  stumpOf(m) { const b = this.f.batch(this.bareOf(m), 0); if (!b.mesh) { b.build(); this.f.dirty = true; } return b; }
  /** Everything that can be picked, felled or broken within r metres, nearest first. */
  nodes(pos, r) {
    const out = []; for (const c of this.f.cells.values()) { if (!c.n || Math.hypot(c.x - pos.x, c.z - pos.z) > c.size * 0.71 + r) continue; const M = c.M; for (let i = 0; i < c.n; i++) { const o = i * 16, dx = M[o + 12] - pos.x, dz = M[o + 14] - pos.z, d = dx * dx + dz * dz; if (d > r * r || c.hide[i] || Math.abs(M[o + 13] - pos.y) > 6) continue; const I = this.info(c, i); if (!I) continue; const id = c.key(i); if (I.group === 'fell' && c.bare[i]) continue;
      out.push({ id, kind: I.m.id, group: I.group, item: I.item, name: nameOf(this.f.g, I.item), tool: I.tool, hits: I.hits - (this.hits.get(id) || 0), pos: new THREE.Vector3(M[o + 12], M[o + 13], M[o + 14]), top: I.k.h * c.S[i], ready: !c.bare[i], back: c.bare[i] ? Math.max(0, (this.gone.get(id) || 0) - this.t) : 0, d: Math.sqrt(d) }); } } return out.sort((a, b) => a.d - b.d);
  }
  find(id) { for (const c of this.f.cells.values()) if (c.n && id.startsWith(`${c.layer}${c.size === BIG ? 'b' : 's'}${c.cx}.${c.cz}.`)) { for (let i = 0; i < c.n; i++) if (c.key(i) === id) return [c, i]; } return null; }
  /** One pick, one chop or one strike. Returns { item, n, left, also }: n stays 0 until the last hit; left = hits still needed; also = { id: n } of small extras. o.from = who does it, o.all = in one go. */
  take(node, o = {}) {
    const id = typeof node === 'string' ? node : node?.id, w = id && this.find(id); if (!w) return { item: null, n: 0, left: 0 }; const [c, i] = w, I = this.info(c, i); if (!I || c.bare[i] || c.hide[i]) return { item: null, n: 0, left: 0 };
    const h = (this.hits.get(id) || 0) + (o.all ? 99 : o.power || 1), left = Math.max(0, I.hits - h), p = at.set(c.M[i * 16 + 12], c.M[i * 16 + 13], c.M[i * 16 + 14]), tall = I.k.h * c.S[i], from = o.from?.pos || this.f.g.player?.pos; this.shake(c, i, from, I.group === 'fell' ? 0.035 : 0.12); this.chips(I, p, tall, left === 0);
    if (left > 0) { this.hits.set(id, h); if (I.group === 'fell') this.stumpOf(I.m); return { item: I.item, n: 0, left }; } this.hits.delete(id); this.gone.set(id, this.t + I.grow * (0.85 + 0.3 * Math.random())); if (I.group === 'fell') this.fell(c, i, I, from); this.bareOf(I.m); c.bare[i] = 1; this.f.dirty = true; if (I.group === 'fell') this.f.farDirty = true; this.f.colT = 0; if (node && typeof node === 'object') node.ready = false; const some = ([a, b]) => a + Math.floor(Math.random() * (b - a + 1)), r = { item: I.item, n: some(I.n), left: 0 }; if (I.also) for (const k in I.also) { const n = some(I.also[k]); if (n) (r.also ||= {})[k] = n; } return r;
  }
  chips(I, p, h, last) { const L = this.f.life, y = I.group === 'fell' ? 1 : Math.min(1.1, h * 0.6); v3.copy(p); v3.y += y; if (!L) return; if (I.group === 'fell') { L.puff(v3, '#e8c890', '#8a6440', last ? 16 : 9, 1.5); v3.y = p.y + h * 0.72; L.puff(v3, '#9cc04e', '#4a7a34', last ? 26 : 10, h * 0.28, 'leaf1'); } else if (I.group === 'mine') L.puff(v3, '#e8e2d2', '#8a8478', last ? 26 : 12, 2.4, 'shard'); else L.puff(v3, '#a9cf5e', '#5a8a3a', 9, 1.1, 'leaf1'); this.f.g.audio?.play?.({ fell: last ? 'tree_crack' : 'chop', mine: last ? 'rock_break' : 'pick_hit', pick: 'rustle' }[I.group], { pos: p }); }
  shake(c, i, from, amp) { let s = this.shakes.find((q) => q.c === c && q.i === i); if (!s) { s = { c, i, base: c.M.slice(i * 16, i * 16 + 16) }; this.shakes.push(s); } s.t = 0; s.amp = amp; const dx = s.base[12] - (from?.x ?? s.base[12] - 1), dz = s.base[14] - (from?.z ?? s.base[14]), l = Math.hypot(dx, dz) || 1; s.x = dx / l; s.z = dz / l; }

  // ---- a tree comes down ----
  fell(c, i, I, from) {
    const f = this.f, b = f.batch(I.m, 0), src = b.mesh ? b : f.batch(I.m, 1); if (!src.mesh) return; const s = this.shakes.findIndex((q) => q.c === c && q.i === i); let M = c.M.slice(i * 16, i * 16 + 16); if (s >= 0) { M = this.shakes[s].base.slice(); c.M.set(M, i * 16); this.shakes.splice(s, 1); }
    const st = this.stumpOf(I.m), cut = 0.34 + (I.m.trunk || 0.25) * 0.3, g = sawn(src.geo, st.geo, cut); const V = new THREE.InstancedBufferAttribute(c.V.slice(i * 4, i * 4 + 4), 4), L = new THREE.InstancedBufferAttribute(new Float32Array([0, 1e5]), 2); V.array[3] = 0; g.setAttribute('iVar', V); g.setAttribute('iLod', L); const m = new THREE.InstancedMesh(g, f.mat, 1); m.customDepthMaterial = f.depth; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.matrixAutoUpdate = false; f.group.add(m);
    const x = M[12], y = M[13], z = M[14], S = f.site, h = I.k.h * c.S[i]; let dx = x - (from?.x ?? x - 1), dz = z - (from?.z ?? z), l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; const a = S.height(x + 3, z) - S.height(x - 3, z), d = S.height(x, z + 3) - S.height(x, z - 3); if (c.layer === 'g') { dx -= a * 0.35; dz -= d * 0.35; l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; }
    const ey = c.layer === 'g' ? S.height(x + dx * h * 0.75, z + dz * h * 0.75) : y, lie = Math.PI / 2 - clamp(Math.atan2(ey - y - 0.5, h * 0.75), -0.6, 0.6); this.falls.push({ m, M, L, x, y, z, cut: cut * c.S[i], dx, dz, h, a: 0.015, v: 0.05, lie: Math.max(0.6, lie - 0.05), t: 0, state: 0, s: c.S[i], r: I.m.trunk || 0.25, logs: null, layer: c.layer }); f.g.bus?.emit?.('flora:fall', { kind: I.m.id, pos: new THREE.Vector3(x, y, z) });
  }
  turn(F, a) { // tip the whole tree over the cut
    ax.set(F.dz, 0, -F.dx); q4.setFromAxisAngle(ax, a); const py = F.y + F.cut, D = F.m.instanceMatrix.array, B = F.M; m4.makeRotationFromQuaternion(q4); const e = m4.elements; for (let k = 0; k < 3; k++) { const X = B[k * 4], Y = B[k * 4 + 1], Z = B[k * 4 + 2]; D[k * 4] = e[0] * X + e[4] * Y + e[8] * Z; D[k * 4 + 1] = e[1] * X + e[5] * Y + e[9] * Z; D[k * 4 + 2] = e[2] * X + e[6] * Y + e[10] * Z; } const X = 0, Y = B[13] - py, Z = 0; D[12] = F.x + e[4] * Y + X; D[13] = py + e[5] * Y; D[14] = F.z + e[6] * Y + Z; D[15] = 1; F.m.instanceMatrix.needsUpdate = true;
  }
  falling(dt) {
    const g = this.f.g, L = this.f.life; for (let n = this.falls.length - 1; n >= 0; n--) { const F = this.falls[n]; F.t += dt;
      if (F.state === 0) { F.v += (9.8 / Math.max(3, F.h * 0.72)) * Math.sin(F.a + 0.03) * dt * 1.5; F.v *= 1 - 0.12 * dt; F.a += F.v * dt; if (F.a >= F.lie) { F.a = F.lie; const hit = F.v; F.v = -hit * 0.2; F.state = 1; F.t = 0; F.t0 = 0; F.jolt = Math.min(0.12, hit * 0.06); const px = F.x + F.dx * F.h * 0.6, pz = F.z + F.dz * F.h * 0.6; for (let k = 1; k <= 4; k++) { v3.set(F.x + F.dx * F.h * k * 0.22, 0, F.z + F.dz * F.h * k * 0.22); v3.y = F.layer === 'g' ? this.f.site.height(v3.x, v3.z) + 0.3 : F.y + 0.3; L?.puff(v3, '#d8c8a4', '#a8946c', 9, 2.2, 'puff'); if (k > 2) L?.puff(v3, '#a9cf5e', '#4a7a34', 16, 2.6, 'leaf1'); } g.audio?.play?.('tree_fall', { pos: v3 }); const near = g.player?.pos ? Math.hypot(px - g.player.pos.x, pz - g.player.pos.z) : 99; if (near < 30 && !g.settings?.v?.reducedMotion) g.fx?.shake?.(0.3 * (1 - near / 30) * (g.settings?.v?.shake ?? 1), 0.35); } this.turn(F, F.a); }
      else if (F.state === 1) { const k = F.t; this.turn(F, F.lie - F.jolt * Math.abs(Math.sin(k * 9)) * Math.exp(-k * 5)); if (k > 1.1 && !F.logs) this.split(F); if (k > 1.1) { const u = clamp((k - 1.1) / 0.8), ed = Math.hypot(this.f.eye.x - F.m.instanceMatrix.array[12], this.f.eye.y - F.m.instanceMatrix.array[13], this.f.eye.z - F.m.instanceMatrix.array[14]); F.L.array[1] = -ed / lerp(0.84, 1.001, u); F.L.needsUpdate = true; } if (F.logs) this.roll(F, k - 1.1); if (k > 4) { this.drop(F); this.falls.splice(n, 1); } }
    }
  }
  split(F) { // the trunk lies there as neat logs for a moment, then hops into the bag
    const f = this.f, b = f.batch(f.place.meta('timber'), 0); if (!b.mesh) b.build(); f.jobs = f.jobs.filter((j) => j[1] !== b); const n = (F.n = clamp(Math.round(F.h * 0.3), 2, 5)), g = new THREE.BufferGeometry(); g.setIndex(b.geo.index); for (const k in b.geo.attributes) g.setAttribute(k, b.geo.attributes[k]); g.setAttribute('iVar', new THREE.InstancedBufferAttribute(new Float32Array(n * 4).map((_, i) => (i % 4 === 1 ? 1 : 0)), 4)); g.setAttribute('iLod', new THREE.InstancedBufferAttribute(new Float32Array(n * 2).map((_, i) => (i & 1 ? 1e5 : 0)), 2)); const m = new THREE.InstancedMesh(g, f.mat, n); m.customDepthMaterial = f.depth; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; f.group.add(m); F.logs = m; v3.set(F.x + F.dx * F.h * 0.4, F.y + 1, F.z + F.dz * F.h * 0.4); f.life?.puff(v3, '#e8c890', '#8a6440', 18, 2.4);
  }
  roll(F, t) { const k = clamp(F.r / 0.24, 0.8, 2.2), P = this.f.g.player?.pos; for (let i = 0; i < F.n; i++) { const d = 0.9 + (i + 0.5) * 1.42 * Math.min(k, 1.3), out = clamp((t - 1.7 - i * 0.12) / 0.6), pop = smooth(0, 0.18, t); v3.set(F.x + F.dx * d, 0, F.z + F.dz * d); v3.y = F.layer === 'g' ? this.f.site.height(v3.x, v3.z) : F.y; if (out > 0 && P) { const e = out * out; v3.x = lerp(v3.x, P.x, e); v3.z = lerp(v3.z, P.z, e); v3.y = lerp(v3.y, P.y + 0.9, e) + Math.sin(out * Math.PI) * 1.3; } q4.setFromAxisAngle(ax.set(0, 1, 0), Math.atan2(F.dx, F.dz) + (i % 2 ? 0.08 : -0.06) + out * 3); one.setScalar(Math.max(0.001, k * pop * (1 - out * 0.9))); m4.compose(v3, q4, one); F.logs.setMatrixAt(i, m4); } F.logs.instanceMatrix.needsUpdate = true; }
  drop(F) { this.f.group.remove(F.m); F.m.dispose(); F.m.geometry.dispose(); for (const m of [F.logs]) if (m) { this.f.group.remove(m); m.dispose(); const g = m.geometry; for (const k of Object.keys(g.attributes)) if (k !== 'iVar' && k !== 'iLod') g.deleteAttribute(k); g.setIndex(null); g.dispose(); } }

  // ---- building sites ----
  /** Takes away everything inside a circle and keeps it empty. Returns how many plants and what they would give. */
  clear(x, z, r) {
    const f = this.f, items = {}; let removed = 0; f.site.cleared.push([Math.round(x * 10) / 10, Math.round(z * 10) / 10, r]); for (const c of f.cells.values()) { if (!c.n || c.layer !== 'g' || Math.abs(c.x - x) > c.size / 2 + r || Math.abs(c.z - z) > c.size / 2 + r) continue; for (let i = 0; i < c.n; i++) { if (c.hide[i]) continue; const dx = c.M[i * 16 + 12] - x, dz = c.M[i * 16 + 14] - z; if (dx * dx + dz * dz >= r * r) continue; const I = this.info(c, i); if (I && !c.bare[i]) items[I.item] = (items[I.item] || 0) + I.n[0]; c.hide[i] = 1; removed++; if (removed < 14) { v3.set(c.M[i * 16 + 12], c.M[i * 16 + 13] + 0.6, c.M[i * 16 + 14]); f.life?.puff(v3, '#a9cf5e', '#5a8a3a', 7, 1.6, 'leaf1'); } } } f.grass.refresh(x, z, r); f.dirty = f.farDirty = true; f.colT = 0; return { removed, items };
  }
  restore(x, z, r = 0) { const f = this.f, n = f.site.cleared.length; f.site.cleared = f.site.cleared.filter((c) => Math.hypot(c[0] - x, c[1] - z) > r + 0.5); if (f.site.cleared.length !== n) f.refresh(x, z, r + 20); return n - f.site.cleared.length; }

  update(dt) {
    this.t += dt; for (let n = this.shakes.length - 1; n >= 0; n--) { const s = this.shakes[n], D = s.c.M, o = s.i * 16; s.t += dt; if (s.t > 0.55) { D.set(s.base, o); this.shakes.splice(n, 1); this.f.dirty = true; continue; } const k = s.amp * Math.sin(s.t * 24) * Math.exp(-s.t * 7), B = s.base; for (let c = 0; c < 3; c++) { const y = B[c * 4 + 1]; D[o + c * 4] = B[c * 4] + s.x * k * y; D[o + c * 4 + 2] = B[c * 4 + 2] + s.z * k * y; } this.f.dirty = true; }
    if (this.falls.length) this.falling(dt); this.tick -= dt; if (this.tick <= 0) { this.tick = 2; if (this.gone.size) { const p = this.f.g.player?.pos; for (const [k, u] of this.gone) { if (u > this.t) continue; const w = this.find(k); if (w && p) { const [c, i] = w; if (c.K[i] !== undefined && KINDS[this.f.place.metas[c.K[i]].id].type === 'tree' && Math.hypot(c.M[i * 16 + 12] - p.x, c.M[i * 16 + 14] - p.z) < 25) continue; c.bare[i] = 0; this.f.dirty = this.f.farDirty = true; this.f.colT = 0; } this.gone.delete(k); } } }
  }
  dispose() { for (const F of this.falls) this.drop(F); this.falls = []; }
}
