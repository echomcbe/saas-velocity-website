// All plants, trees, rocks and small life of the world. Called by world.js: `new Flora(game, world)`, `init()`, `update(dt)`.
// For other systems: nodes(pos, r) = things to pick, fell or break nearby; take(node) = one go at it, returns { item, n, left };
// clearing(pos, r) = grass and low plants sink around a fight, clearing(null) = they rise again;
// garden(id, items) = plants for a village or a camp, planting(kinds, x, z, R) = one round bed for it; press(pos, r, k) = a heavy foot;
// clear(x, z, r) = empty ground for building; restore(x, z, r) = let it grow back; prewarm(pos) = plant everything around a place at once.
import * as THREE from 'three';
import { clamp, lerp, smooth, damp } from '../util.js';
import { U, plantMaterial, plantDepth } from './flora/material.js';
import { KINDS } from './flora/kinds.js';
import { buildKind, Smith, paintAll } from './flora/geo.js';
import './flora/trees_wood.js'; import './flora/trees_wild.js'; import './flora/trees_strange.js'; import './flora/plants.js'; import './flora/plants_food.js'; import './flora/rocks.js'; import './flora/wonders.js'; import './flora/giants.js'; import './flora/trees_old.js'; import './flora/trees_forest.js'; import './flora/trees_forest2.js'; import './flora/forms.js'; import './flora/rocks_land.js'; import './flora/bushes.js'; import './flora/trees_five.js'; import './flora/edge_kinds.js'; import './flora/trees_forest3.js'; import './flora/trees_forest4.js';
import { Site, LOOK, Y, newSpot } from './flora/site.js';
import { Placer, Cell, tint, BIG, SMALL } from './flora/place.js';
import { Grass } from './flora/grass.js';
import { Far } from './flora/far.js';
import { Harvest } from './flora/harvest.js';
import { Life } from './flora/life.js';
import { Magic, REACT } from './flora/magic.js';
import { Shade } from './flora/shade.js';
import { Shafts } from './flora/shafts.js';
import { Acts } from './flora/acts.js';
import { Giants } from './flora/giants_show.js';
const TAU = Math.PI * 2;

/** Every copy of one kind at one level of detail. */
class Batch {
  constructor(f, m, lod) { this.f = f; this.m = m; this.lod = lod; this.cap = 0; this.n = 0; this.geo = null; this.mesh = null; }
  build() { if (!this.mesh) this.ready(buildKind(this.m.id, this.lod)); }
  /** Have it made by the worker. */
  order() { if (this.asked || this.mesh) return; this.asked = true; this.f.smith.ask(this.m.id, this.lod, (g) => { if (this.mesh || !this.f.ok) { g?.dispose(); return; } if (g) { this.ready(g); this.f.dirty = true; } else this.f.jobs.push([this.lod ? 1 : 0, this]); }); }
  ready(g) { this.geo = g; if (!this.lod) this.m.cols = g.userData.cols; this.grow(this.lod ? 128 : 48); }
  grow(cap) {
    const g = new THREE.BufferGeometry(), s = this.geo, old = this.mesh; g.setIndex(s.index); for (const k in s.attributes) if (k !== 'iVar' && k !== 'iLod') g.setAttribute(k, s.attributes[k]); g.boundingSphere = s.boundingSphere; g.userData = s.userData;
    const V = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4), L = new THREE.InstancedBufferAttribute(new Float32Array(cap * 2), 2); V.setUsage(THREE.DynamicDrawUsage); L.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iVar', V); g.setAttribute('iLod', L);
    const m = new THREE.InstancedMesh(g, this.m.k.wonder || this.m.k.live ? this.f.matW : this.f.mat, cap), k = this.m.k; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); if (old) { m.instanceMatrix.array.set(old.instanceMatrix.array); V.array.set(old.geometry.attributes.iVar.array); L.array.set(old.geometry.attributes.iLod.array); this.f.group.remove(old); old.dispose(); old.geometry.dispose(); }
    m.customDepthMaterial = k.wonder || k.live ? this.f.depthW : this.f.depth; m.castShadow = k.type !== 'plant' || k.h > 0.9; m.receiveShadow = true; m.frustumCulled = false; m.matrixAutoUpdate = false; m.count = 0; m.visible = false; m.name = this.m.id + (this.lod ? ' far' : ''); this.f.group.add(m); this.cap = cap; this.mesh = m; this.V = V; this.L = L; this.g2 = g;
  }
  add(M, o, V, vo, a, b) { let n = this.n; if (n >= this.cap) this.grow(this.cap * 2); this.n = n + 1; const D = this.mesh.instanceMatrix.array, q = n * 16; for (let i = 0; i < 16; i++) D[q + i] = M[o + i]; const v = this.V.array; n *= 4; v[n] = V[vo]; v[n + 1] = V[vo + 1]; v[n + 2] = V[vo + 2]; v[n + 3] = V[vo + 3]; const l = this.L.array; l[n / 2] = a; l[n / 2 + 1] = b; }
  flush() { const m = this.mesh, n = this.n; m.count = n; m.visible = n > 0; if (n) for (const [a, s] of [[m.instanceMatrix, 16], [this.V, 4], [this.L, 2]]) { a.clearUpdateRanges(); a.addUpdateRange(0, n * s); a.needsUpdate = true; } }
  dispose() { if (this.mesh) { this.f.group.remove(this.mesh); this.mesh.dispose(); this.g2.dispose(); this.geo.dispose(); } }
}

export class Flora {
  constructor(game, world) { this.g = game; this.world = world; this.cells = new Map(); this.batches = new Map(); this.jobs = []; this.frame = 0; this.dirty = this.farDirty = true; this.farEye = new THREE.Vector3(1e9, 0, 0); this.eye = new THREE.Vector3(); this.look = new THREE.Vector3(); this.lastEye = new THREE.Vector3(1e9, 0, 0); this.lastLook = new THREE.Vector3(); this.cols = new Map(); this.stats = { ms: 0, trees: 0, plants: 0, rocks: 0, far: 0, grass: 0, draws: 0, tris: 0 }; this.wind = 0.6; this.ok = false; this.push = []; this.gardens = new Map(); this.nearK = this.midK = 1; }
  async init() {
    const g = this.g, q = g.quality, px = q.name === 'low' ? 1024 : 2048, t0 = performance.now(), boot = (this.stats.boot = []), mark = () => boot.push(Math.round(performance.now() - t0)); U.uAtlasN.value = px; U.uCut.value = q.msaa ? 0.06 : 0.5; const paint = paintAll(px);
    this.site = new Site(g, this.world); this.place = new Placer(this.site, q); this.mat = plantMaterial(); this.depth = plantDepth(); this.matW = plantMaterial(true); this.depthW = plantDepth(true); this.group = new THREE.Group(); this.group.name = 'flora'; g.scene.add(this.group); this.magic = new Magic(this); this.acts = new Acts(this); this.far = new Far(g.renderer, q); this.group.add(this.far.mesh); this.grass = new Grass(g, this.site, q); this.grass.place = this.place; this.shade = new Shade(this, q); this.shafts = new Shafts(this, q); this.grass.shade = this.shade; this.group.add(this.grass.group);
    mark(); this.smith = new Smith(); this.harvest = new Harvest(this); this.life = new Life(this); this.gfx = null; try { this.gfx = (await import('./gfx.js')).G; } catch (e) { /* stand-in world */ }
    mark(); const built = this.site.land && this.readBuilt(); [U.uAtlas.value, U.uSurf.value] = await paint; await built; this.giants = new Giants(this); mark(); this.ok = true; for (const [id, it, la] of [...this.gardens.values()]) this.garden(id, it, la); if (this.world.start) await this.loadAround(this.world.start, 12000); mark();
  }
  /** Where people have built, so that nothing grows through floors and paving (made by flora/bake_built.mjs). The game also runs without it. */
  async readBuilt() { try { const a = await fetch(new URL('./flora/built.bin', import.meta.url)); if (!a.ok) return; this.site.setBuilt(new Uint8Array(await new Response(a.body.pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer())); } catch (e) { /* then only the circles around the places keep plants away */ } }
  // ---- for the other systems ----
  nodes(pos, r = 6) { return this.ok ? this.harvest.nodes(pos, r) : []; }
  take(node, o) { return this.ok ? this.harvest.take(node, o) : { item: null, n: 0 }; }
  clear(x, z, r) { return this.ok ? this.harvest.clear(x, z, r) : { removed: 0, items: {} }; }
  restore(x, z, r) { return this.ok && this.harvest.restore(x, z, r); }
  /** Plants everything near a place at once; for loading screens and long jumps. */
  prewarm(pos, ms = 1500) { if (!this.ok) return; const t = performance.now(); this.eye.set(pos.x, pos.y + 2, pos.z); this.stream(ms * 0.55, true); this.lists(); while (this.work(true) && performance.now() - t < ms); this.lists(); while (this.work(true) && performance.now() - t < ms); this.shade.update(this.eye, this.layer, true); this.grass.update(this.eye, this.layer, ms * 0.3); this.dirty = true; }

  /** Called by world.teleport: everything near the new place stands before the picture is shown. */
async loadAround(pos, max = 5000) { if (!this.ok) return; const t = performance.now(), rest = () => new Promise((r) => setTimeout(r, 0)), late = () => performance.now() - t > max; this.eye.set(pos.x, pos.y + 2, pos.z); (this.lastSeen || (this.lastSeen = new THREE.Vector3())).copy(this.eye); this.stream(0, true); while (this.need.length && !late()) { this.stream(24); await rest(); } this.look.set(0, -1, 0); this.lists(); while (!late() && (this.jobs.length || this.smith.wait.size)) { const s = performance.now(); while (this.work() && performance.now() - s < 24); await rest(); this.lists(); } do { this.grass.update(this.eye, this.layer, 30); if (this.grass.miss) await rest(); } while (this.grass.miss && !late()); this.fresh = 4; this.dirty = true; }

  /** Open land, floating island or cave: which floor the eye is on. */
  floor() { const e = this.eye, o = this.site.cv; if (this.site.land?.hollow?.(e.x, e.z, o) && e.y > o[0] - 2 && e.y < o[1] + 1) return 'c'; if (e.y > 200) for (const I of Y.ISLES) if (Math.abs(e.y - I.y) < 70 && Math.hypot(e.x - I.x, e.z - I.z) < I.r + 30) return 'i'; return 'g'; }
  want(layer, size, R, out) { const e = this.eye, x0 = Math.floor((e.x - R) / size), x1 = Math.floor((e.x + R) / size), z0 = Math.floor((e.z - R) / size), z1 = Math.floor((e.z + R) / size), W = Y.WORLD / 2; for (let j = z0; j <= z1; j++) for (let i = x0; i <= x1; i++) { const x = (i + 0.5) * size, z = (j + 0.5) * size, d = Math.hypot(x - e.x, z - e.z); if (d > R + size * 0.5 || (this.site.land && (Math.abs(x) > W || Math.abs(z) > W))) continue; if (layer === 'i' && !Y.ISLES.some((I) => Math.abs(I.x - x) < size / 2 + I.r && Math.abs(I.z - z) < size / 2 + I.r)) continue; if (layer === 'c' && (Math.abs(x - Y.CAVE.x) > Y.CAVE.half + 64 || Math.abs(z - Y.CAVE.z) > Y.CAVE.half + 64)) continue; const k = `${layer}${size === BIG ? 'b' : 's'}${i}.${j}`; out.push([k, layer, size, i, j, d]); } }
  /** Finds out which squares are needed and plants the missing ones, nearest first. */
  stream(ms, force) {
    const t0 = performance.now(), D = (this.g.quality.treeDist || 620) * 1.02, L = this.floor(); this.layer = L;
    if (force || !this.need || Math.hypot(this.eye.x - this.needX, this.eye.z - this.needZ) > 9 || this.needL !== L) {
      const n = (this.need = []); this.needX = this.eye.x; this.needZ = this.eye.z; this.needL = L; const P = this.place.plantR; if (L !== 'c') { this.want('g', BIG, D, n); if (L === 'g' || this.eye.y < 260) this.want('g', SMALL, P, n); if (this.site.land) { this.want('i', BIG, D, n); if (L === 'i') this.want('i', SMALL, P, n); } } if (this.site.land?.hollow) { this.want('c', BIG, L === 'c' ? 420 : 150, n); if (L === 'c') this.want('c', SMALL, P, n); }
      const keep = this.keep || (this.keep = new Set()); keep.clear(); for (const q of n) keep.add(q[0]); for (const k of this.cells.keys()) if (k[0] !== 'v' && !keep.has(k)) this.cells.delete(k); this.need = n.filter((q) => !this.cells.has(q[0])).sort((a, b) => a[5] * (a[2] === BIG ? 0.5 : 1) - b[5] * (b[2] === BIG ? 0.5 : 1)); this.dirty = this.farDirty = true;
    }
    let k = 0; while (this.need.length && (performance.now() - t0 < ms || !k)) { const [key, layer, size, i, j] = this.need.shift(); this.cells.set(key, this.plant(layer, size, i, j)); this.dirty = true; if (size === BIG) this.farDirty = true; k++; } return this.need.length;
  }
  plant(layer, size, i, j) { let c; try { c = size === BIG ? this.place.big(layer, i, j) : this.place.little(layer, i, j); } catch (e) { const m = String(e?.stack || e); if (!(this.broken ||= new Set()).has(m)) { this.broken.add(m); console.error(`plants ${layer}${size} ${i},${j}: ${m}`); } c = new Cell(layer, i, j, size); c.seal(this.place); } /* a square with a mistake stays empty: it never stops the world */ this.harvest.apply(c); this.shade?.note(`${layer}${size === BIG ? 'b' : 's'}${i}.${j}`, c); return c; }
  /** Builds again what stands around a place, after the ground there has changed. */
  refresh(x, z, r) { for (const [k, c] of this.cells) if (k[0] !== 'v' && c.layer === 'g' && Math.abs(c.x - x) < c.size / 2 + r && Math.abs(c.z - z) < c.size / 2 + r) this.cells.set(k, this.plant('g', c.size, c.cx, c.cz)); this.grass.refresh(x, z, r); this.colT = 0; this.dirty = this.farDirty = true; }
  /** Plants for a village, a garden or a camp, drawn together with the plants of the land (wind, shade, simple versions and pictures far away, no draw call of their own when the land already has the kind).
   *  items = [[kind, x, z, size = 1, turn, y = ground], ...] in world metres, at most 90 m from their middle; kinds = names in flora.kinds. Gives back a function that takes them away. Same id again = new content. */
  garden(id, items, layer = 'g') {
    const key = 'v' + id, off = () => { this.gardens.delete(key); this.cells.delete(key); this.dirty = this.farDirty = true; this.colT = 0; }; this.gardens.set(key, [id, items, layer]); if (!this.ok) return off; let x = 0, z = 0; for (const q of items) { x += q[1] / items.length; z += q[2] / items.length; } const c = new Cell(layer, 0, 0, BIG), st = this.site, o = newSpot(), all = this.kinds; let hs = 7; for (const ch of String(id)) hs = (hs * 31 + ch.charCodeAt(0)) % 9973; c.cx = 20000 + hs; c.cz = 0; c.x = x; c.z = z;
    items.forEach(([k, px, pz, s = 1, yaw, y], i) => { const K = all[k]; if (!K) { console.warn('flora.garden: no plant called ' + k); return; } if (layer === 'g') st.at(px, pz, o); else { o.nx = o.nz = 0; o.ny = 1; } const u = (((px * 12.9898 + pz * 78.233) % 1) + 1) % 1; c.list.push({ k, x: px, y: y ?? (layer === 'g' ? st.height(px, pz) : 0), z: pz, s: s * lerp(K.size[0], K.size[1], 0.5), yaw: yaw ?? u * TAU, id: i, nx: o.nx, ny: o.ny, nz: o.nz, tilt: K.type === 'plant' && y === undefined ? 0.75 : 0, warm: tint(K, k, o.reg, px, pz), bright: 0.9 + 0.2 * u }); });
    c.seal(this.place); this.harvest?.apply(c); this.cells.set(key, c); this.shade?.note(key, c); this.dirty = this.farDirty = true; this.colT = 0; return off;
  }
  /** A round bed for garden(): the first kind in the heart, the second in the body, the third along the edge. R = radius, gap = metres between plants. */
  planting([heart, body = heart, rim = body], x, z, R, gap = 0.95) { const out = [], n = Math.ceil((Math.PI * R * R) / (gap * gap)), h = (i, k) => ((Math.sin(i * k + x + z) * 43758.5) % 1 + 1) % 1; for (let i = 0; i < n; i++) { const t = Math.sqrt((i + 0.5) / n), a = i * 2.39996 + (h(i, 12.9) - 0.5) * 0.5; out.push([t < 0.42 ? heart : t < 0.78 ? body : rim, x + Math.sin(a) * R * t, z + Math.cos(a) * R * t, 1.1 - 0.24 * t + 0.16 * h(i, 7.3), h(i, 3.7) * 6.283]); } return out; }
  get kinds() { return KINDS; }
  batch(m, lod) { const k = m.n * 2 + lod; let b = this.batches.get(k); if (!b) { b = new Batch(this, m, lod); this.batches.set(k, b); b.order(); if (!lod && m.k.gather && !m.id.endsWith('~') && this.harvest) this.batch(this.harvest.bareOf(m), 0); } return b; }
  /** One piece of slow work: build a mesh or paint a far picture. Returns false when nothing is left. */
  work(now) { if (now) for (const b of this.batches.values()) if (!b.mesh) { b.build(); this.dirty = true; return true; } if (!this.jobs.length) return false; let bi = 0, bs = 1e9; for (let i = 0; i < this.jobs.length; i++) { const s = this.jobs[i][0]; if (s < bs) { bs = s; bi = i; } } const [kind, b] = this.jobs.splice(bi, 1)[0]; if (kind === 2) { const near = this.batches.get(b.n * 2), src = near?.geo ? near : this.batches.get(b.n * 2 + 1); if (src?.geo) { b.want = 0; this.far.bake(b, src.geo); } else if (now) { const g = buildKind(b.id, 1); b.want = 0; this.far.bake(b, g); g.dispose(); } else { this.batch(b, 1); this.jobs.push([kind, b]); return false; } } else b.build(); if (kind === 2) this.farDirty = true; this.dirty = true; return true; }

  /** Lists the distant pictures all round the eye. They need no sorting when you only turn, so this runs once every few metres. */
  farList() {
    const e = this.eye, MT = this.place.metas, slack = 10, hidden = this.layer === 'c', now = ++this.far.now; this.far.n = 0; const mk = (this.midAt = this.midK); for (const c of this.cells.values()) {
      if (!c.n || c.size !== BIG || (hidden && c.layer !== 'c')) continue; const M = c.M, L = c.L; for (let i = 0; i < c.n; i++) { const l = i * 3, l1 = L[l + 1] * (MT[c.K[i]].k.type === 'tree' ? mk : 1), l2 = L[l + 2]; if (l2 <= l1 || c.hide[i] || c.bare[i]) continue; const o = i * 16, x = M[o + 12] - e.x, y = M[o + 13] - e.y, z = M[o + 14] - e.z, r2 = x * x + y * y + z * z, a = l1 * 0.9 - slack, b = l2 + slack; if (r2 > b * b || (a > 0 && r2 < a * a)) continue; const m = MT[c.K[i]]; m.used = now; if (m.slot >= 0) this.far.add(m, M, o, c.V, i * 4, c.S[i], l1, -l2); else if (!m.want) { m.want = 1; this.jobs.push([2, m]); } }
    } this.far.flush(); this.stats.far = this.far.n; this.farEye.copy(e); this.farDirty = false;
  }
  /** Sorts what is near and in view into the lists for the full and the simple meshes. */
  lists() {
    this.magic.begin(); const t0 = performance.now(), e = this.eye, f = this.look, cam = this.g.camera, MT = this.place.metas, st = this.stats, slack = 3.2, SH = this.g.quality.shadowExt || 60; if (this.farDirty || e.distanceToSquared(this.farEye) > 64) this.farList(); for (const b of this.batches.values()) b.n = 0; st.trees = st.plants = st.rocks = 0; let nT = 0, mT = 0; const nk = this.nearK, mk = this.midAt ?? 1;
    const fl = Math.hypot(f.x, f.z), all = Math.abs(f.y) > 0.72 || fl < 0.01, fx = f.x / fl, fz = f.z / fl, half = Math.atan(Math.tan(cam.fov * 0.00872665) * cam.aspect) / Math.max(0.5, fl) * 1.02 + 0.3, hidden = this.layer === 'c';
    for (const c of this.cells.values()) {
      if (!c.n || (hidden && c.layer !== 'c')) continue; const dx = c.x - e.x, dz = c.z - e.z, d = Math.hypot(dx, dz); if (d > c.rad + c.near + slack) continue; const near = d < c.rad + SH + 8; if (!near && !all && d > c.rad) { const a = Math.acos(clamp((dx * fx + dz * fz) / d, -1, 1)); if (a - Math.asin(Math.min(1, c.rad / d)) > half) continue; }
      const M = c.M, V = c.V, L = c.L, big = c.size === BIG; for (let i = 0; i < c.n; i++) {
        if (c.hide[i]) continue; const o = i * 16, x = M[o + 12] - e.x, y = M[o + 13] - e.y, z = M[o + 14] - e.z, r = Math.sqrt(x * x + y * y + z * z), l = i * 3, wood = MT[c.K[i]].k.type === 'tree', l1 = L[l + 1] * (wood && L[l + 2] > L[l + 1] ? mk : 1); if (r > l1 + slack) continue; if (MT[c.K[i]].k.wonder) this.magic.see(MT[c.K[i]], M, o, V, i * 4, c.S[i], r); if (big && r > SH + 10 && !all && x * fx + z * fz < -12) continue; let m = MT[c.K[i]]; if (c.bare[i]) m = m.bare || (m.bare = this.harvest.bareOf(m)); const l0 = wood ? L[l] * nk : L[l], ty = m.k.type; if (wood) { if (r < l0) nT++; else mT++; } if (ty === 'tree') st.trees++; else if (ty === 'plant') st.plants++; else st.rocks++;
        if (r < l0 + slack) { const b = this.batch(m, 0); if (b.mesh) b.add(M, o, V, i * 4, 0, l0); else { const q = this.batch(m, 1); if (q.mesh) q.add(M, o, V, i * 4, 0, l0); } }
        if (r > l0 * 0.9 - slack) { const b = this.batch(m, 1); if (b.mesh) b.add(M, o, V, i * 4, l0, L[l + 2] > l1 && m.slot >= 0 ? l1 : -l1); }
      }
    }
    // a dense wood: the full trees come closer together round the eye, the simple ones behind them too, and pictures begin earlier, so that a forest costs no more than a meadow with trees
    { const n = this.g.quality.name, A = n === 'low' ? 30 : n === 'high' ? 80 : 48, B = n === 'low' ? 110 : n === 'high' ? 380 : 190, step = (k, have, cap, lo) => { const to = clamp(k * Math.sqrt(cap / Math.max(have, 1)), lo, 1); return have > cap * 1.25 || this.fresh ? to : k + clamp(to - k, -0.08, 0.04); }; this.nearK = step(nk, nT, A, 0.4); this.midK = step(this.midK, mT, B, 0.45); if (Math.abs(this.midK - mk) > 0.04) this.farDirty = true; st.nearTrees = nT; st.midTrees = mT; }
    this.giants?.list(e, fx, fz, half, all); this.magic.end(); let dr = 0, tr = 0; for (const b of this.batches.values()) if (b.mesh) { b.flush(); if (b.n) { dr++; tr += b.n * b.geo.userData.tris; } } if (this.shade.update(e, this.layer)) this.shadeT = 0.05; st.draws = dr + 1 + this.shade.draws; st.tris = tr + this.far.n * 2 + this.shade.tris; st.lists = performance.now() - t0; this.lastEye.copy(e); this.lastLook.copy(f); this.dirty = false;
  }

  /** Trunks and stones become solid only near the player. */
  solids(p) {
    const C = this.cols, W = this.world, seen = this.seen || (this.seen = new Set()); seen.clear(); if (!W.addCollider) return;
    for (const c of this.cells.values()) { if (!c.n || Math.hypot(c.x - p.x, c.z - p.z) > c.size * 0.71 + 34) continue; for (let i = 0; i < c.n; i++) { if (c.hide[i]) continue; const o = i * 16, M = c.M; if (Math.abs(M[o + 12] - p.x) > 30 || Math.abs(M[o + 14] - p.z) > 30) continue; let m = this.place.metas[c.K[i]]; if (m.k.type === 'plant' && !m.k.gather && !m.k.wonder) continue; if (c.bare[i]) m = m.bare || m; if (!m.cols || !m.cols.length) { if (m.cols === undefined) this.batch(m, 0); continue; } const k = c.key(i) + (c.bare[i] ? '~' : ''); seen.add(k); if (C.has(k)) continue; const s = c.S[i]; C.set(k, m.cols.map((q) => W.addCollider({ x: M[o + 12] + (M[o] * q.x + M[o + 8] * q.z), y: M[o + 13] - 1, z: M[o + 14] + (M[o + 2] * q.x + M[o + 10] * q.z), r: q.r * s, h: q.h * s + 1, kind: m.k.type }))); } }
    for (const [k, l] of C) if (!seen.has(k)) { for (const off of l) off?.(); C.delete(k); }
  }

  /** A heavy foot comes down: grass and low plants lie flat there and rise again after a few seconds, trees nearby tremble. pos, radius in metres, k = 0..1.3 how hard. */
  press(pos, radius = 1, k = 1) {
    if (!this.ok) return; const F = this.feet || (this.feet = Array.from({ length: 8 }, () => ({ x: 0, y: 0, z: 0, r: 0, k: 0, t: 99 }))); let f = null; for (const q of F) if (q.t < 8 && Math.hypot(q.x - pos.x, q.z - pos.z) < radius * 0.6) f = q; if (!f) for (const q of F) if (!f || q.t > f.t) f = q; f.x = pos.x; f.y = pos.y; f.z = pos.z; f.r = radius; f.k = Math.min(1, k); f.t = 0;
    if (radius > 0.75) { const s = U.uShake.value, v = Math.min(1, (radius - 0.5) * 0.7) * k * (this.g.settings?.v?.reducedMotion ? 0.3 : 1); if (v >= U.uShakeK.value * 0.7) { s.set(pos.x, pos.y, pos.z, 6 + radius * 9); U.uShakeK.value = Math.max(v, U.uShakeK.value); } }
  }
  /** A fight: inside this circle grass and low plants sink to the ankle, softly; trees and things to gather stay. Call it every frame with the place of the fight, and with null at the end. */
  clearing(pos, radius = 6) { const m = this.mow || (this.mow = { x: 0, y: -999, z: 0, r: 6, k: 0, t: 9 }); if (!pos) { m.t = 9; return; } if (m.k < 0.02) { m.r = radius; m.x = pos.x; m.z = pos.z; } m.tx = pos.x; m.y = pos.y; m.tz = pos.z; m.want = clamp(radius, 1, 24); m.t = 0; }
  mowing(dt) { const m = this.mow; if (!m) return; m.t += dt; const on = m.t < 0.6; m.k = clamp(m.k + (on ? dt / 0.4 : -dt / 2)); if (on) { m.r = damp(m.r, m.want, 3, dt); const far = Math.hypot(m.tx - m.x, m.tz - m.z) > 30; m.x = far ? m.tx : damp(m.x, m.tx, 7, dt); m.z = far ? m.tz : damp(m.z, m.tz, 7, dt); } U.uMowK.value = m.k * m.k * (3 - 2 * m.k); U.uMow.value.set(m.x, m.y, m.z, m.r); }
  prints(dt) { this.mowing(dt); const F = this.feet; U.uShakeK.value *= Math.exp(-2.6 * dt); if (!F) return; const A = U.uFeet.value, K = U.uFeetK.value; let n = 0; for (let i = 0; i < 8; i++) { const f = F[i]; f.t += dt; const hold = 1.2 + 2 * f.k, k = f.t < hold + 5 ? f.k * smooth(0, 0.12, f.t) * (1 - smooth(hold, hold + 5, f.t)) : 0; if (k <= 0.01 && f.t > 0.2) continue; A[n].set(f.x, f.y, f.z, f.r); K[n++] = k; } U.uFeetN.value = n; }

  /** The middle of the meadow: the eye, but the player when the camera stands far away from them (riding a giant, group pictures). */
  meadow() { const m = this.mid || (this.mid = new THREE.Vector3()), p = this.g.player?.pos; m.copy(this.eye); if (p) { const d = Math.hypot(p.x - m.x, p.z - m.z); if (d > 9 && d < 110 && Math.abs(p.y - m.y) < 80) m.lerp(p, smooth(9, 24, d)); } return m; }
  sky(dt) { // wind, night, sun and who is walking through the grass
    this.prints(dt);
    const g = this.g, w = this.world, G = this.gfx, calm = g.settings?.v?.reducedMotion ? 0.35 : 1, sun = w.sun; const p = g.player?.pos; const live = G && G.uTime.value > 0; let target = 0.7; if (live && G.uWind.value) { const v = G.uWind.value; const l = Math.hypot(v.x, v.z ?? v.y); target = clamp(v.y !== undefined && v.z !== undefined ? v.y * 1.5 : 0.7, 0.25, 2.6); if (l > 0.01) { U.uWind.value.x = v.x / l; U.uWind.value.y = v.z / l; } } else { const k = { storm: 2.2, blizzard: 2.4, sandstorm: 2.4, rain: 1.2, mist: 0.4, cloudy: 0.95 }[w.weather]; target = k ?? 0.7; }
    if (live && G.uFilm) { U.uFilm.value.copy(G.uFilm.value); if (G.uFilmK.value > 0.5) U.uFilm.value.w *= 0.3; const fr = w.region?.id === 'frostmantle' ? 0.45 : 1; U.uSnowfall.value = this.layer === 'c' ? 0 : G.uSnowfall.value * fr; U.uGust.value = G.uGust.value * calm; if (this.layer === 'c') U.uFilm.value.w = 0; }
    this.wind = damp(this.wind, target, 0.6, dt); U.uWind.value.z = this.wind * calm; U.uT.value += dt * (0.65 + 0.35 * this.wind) * (calm < 1 ? 0.6 : 1); const h = w.hour ?? 12; U.uNight.value = live ? G.uNight.value : 1 - smooth(5, 7, h) * (1 - smooth(18.6, 20.4, h)); if (this.layer === 'c') U.uNight.value = Math.max(U.uNight.value, 0.85); if (sun?.position) { const t = sun.target?.position; U.uSunW.value.set(sun.position.x - (t?.x || 0), sun.position.y - (t?.y || 0), sun.position.z - (t?.z || 0)).normalize(); }
    if (p) U.uMe.value.set(p.x, p.y + 1.2, p.z, REACT); const S = U.uSunAt.value; if (live && G.uTrueSun) S.copy(G.uTrueSun.value); else S.copy(U.uSunW.value); U.uMoonAt.value.set(-S.x * 0.7, 0.62, -0.35).normalize(); if (S.y < 0.05) S.setY(0.05); S.normalize();
    const P = U.uPush.value; let n = 0; if (p) { P[n++].set(p.x, p.y, p.z, Math.max(0.95, Math.min(2.8, (g.player.radius || 0.4) * 1.5 + 0.4))); } const L = g.creatures?.list; if (L && p) for (let i = 0; i < L.length && n < 4; i++) { const c = L[i]; if (c.pos && c !== g.player.body && Math.abs(c.pos.x - p.x) < 24 && Math.abs(c.pos.z - p.z) < 24) P[n++].set(c.pos.x, c.pos.y, c.pos.z, Math.min(2.8, (c.radius || 0.7) * 1.5 + 0.4)); } for (; n < 4; n++) P[n].set(0, -9999, 0, 0.01);
  }

  update(dt) {
    if (!this.ok) return; const t0 = performance.now(), g = this.g, cam = g.camera; this.frame++; this.eye.setFromMatrixPosition(cam.matrixWorld); cam.getWorldDirection(this.look); U.uEye.value.copy(this.eye);
    const jump = this.lastSeen ? this.eye.distanceTo(this.lastSeen) : 1e9; (this.lastSeen || (this.lastSeen = new THREE.Vector3())).copy(this.eye); const first = jump > 120, ms = first ? 260 : this.need?.length > 40 ? 5 : 2.2; if (this.site.xtra && !this.xtra) { this.xtra = true; this.cells.clear(); this.need = null; this.place.patches?.clear(); this.place.bedM?.clear(); this.place.forms?.clear(); this.grass.clear(); } this.sky(dt); this.watchGround(dt); this.stream(ms, first); if (first) this.lists(); if (this.jobs.length) { const t = performance.now(); while (this.work() && performance.now() - t < (first ? 60 : this.fresh ? 6 : 1.5)); }
    if (this.shadeT > 0 && (this.shadeT -= dt) <= 0 && this.shade.update(this.eye, this.layer)) this.shadeT = 0.05; // one square after the other
    this.fresh = Math.max(0, (this.fresh || 0) - dt); this.grass.update(this.meadow(), this.layer, first ? 200 : this.fresh && this.grass.miss ? 7 : 1.6); this.harvest.update(dt); if (this.dirty || this.eye.distanceToSquared(this.lastEye) > 5 || this.look.dot(this.lastLook) < 0.9945) this.lists();
    this.colT = (this.colT || 0) - dt; const p = g.player?.pos; if (p && this.colT <= 0) { this.colT = 0.25; this.solids(p); } this.life.update(dt); this.magic.update(dt, p); this.acts.update(dt, p); this.shafts.update(dt, this.eye, this.layer); this.giants.update(dt); this.stats.grass = this.grass.count; const t = performance.now() - t0; this.stats.ms = lerp(this.stats.ms, t, 0.05); this.stats.peak = Math.max((this.stats.peak || 0) * 0.995, first ? 0 : t);
  }
  /** Notices when the ground was levelled for a building and plants around it again. */
  watchGround(dt) { const P = this.site.land?.patches; if (!P || (this.gt = (this.gt || 0) - dt) > 0) return; this.gt = 0.4; const old = this.patches || (this.patches = new Map()); const sig = (p) => p.x + p.z * 3.1 + p.r * 7.7 + p.y * 13.3; for (const [k, p] of P) { const o = old.get(k); if (o && o[3] === sig(p)) continue; old.set(k, [p.x, p.z, p.r + (p.blend ?? Math.max(8, p.r * 0.6)), sig(p)]); this.refresh(p.x, p.z, old.get(k)[2]); } for (const [k, o] of old) if (!P.has(k)) { old.delete(k); this.refresh(o[0], o[1], o[2]); } }
  dispose() { for (const l of this.cols.values()) for (const off of l) off?.(); this.cols.clear(); for (const b of this.batches.values()) b.dispose(); this.smith.dispose(); this.far.dispose(); this.grass.dispose(); this.life.dispose(); this.harvest.dispose(); this.magic.dispose(); this.acts.dispose(); this.shade.dispose(); this.shafts.dispose(); this.giants?.dispose(); for (const m of [this.mat, this.depth, this.matW, this.depthW]) m.dispose(); U.uAtlas.value?.dispose(); U.uSurf.value?.dispose(); this.g.scene.remove(this.group); this.ok = false; }
}
export { KINDS, LOOK };
