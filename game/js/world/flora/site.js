// Answers every question the plants ask about a place: height, slope, region, forest, snow, wetness, flowers, roads, water, free or built on.
// Uses the baked maps of the land when they are there and falls back to the simple world functions when they are not.
import { clamp, noise, smooth, lerp } from '../../util.js';
import * as Y from '../layout.js';
import { LOOK } from '../regions.js';
import { lakeR } from '../shape.js';
import { isleTop } from '../places/isles.js';

const FROZEN = Y.LAKES.filter((l) => l.kind === 'ice');

const W = Y.WORLD, IDS = Y.REGION_LIST.map((r) => r.id), B = 128;
export const newSpot = () => ({ y: 0, nx: 0, ny: 1, nz: 0, st: 0, reg: 'goldgrass', reg2: 'goldgrass', mix: 0, forest: 0, snow: 0, wet: 0, bare: 0, patch: 0, heat: 0, flower: 0, sea: 0, road: 28, free: 28, water: -Infinity, depth: 0, top: 0 });
export class Site {
  constructor(game, world) {
    this.g = game; this.w = world; this.land = null; for (const v of [world.land, world.terrain, ...Object.values(world)]) if (v && v.c1 && v.c2 && typeof v.height === 'function') { this.land = v; break; }
    const f = game.query?.get?.('flora'); this.force = f && LOOK[f] ? f : null; this.cleared = []; this.cv = [0, 0]; this.grid = new Map();
    const put = (x, z, r, kind) => { const c = { x, z, r, kind }, R = r + 34; for (let j = Math.floor((z - R) / B); j <= Math.floor((z + R) / B); j++) for (let i = Math.floor((x - R) / B); i <= Math.floor((x + R) / B); i++) { const k = i * 4096 + j; let l = this.grid.get(k); if (!l) this.grid.set(k, (l = [])); l.push(c); } };
    if (this.land) { for (const s of Y.SITES) if (s.kind !== 'cave' && s.kind !== 'isle') put(s.x, s.z, s.r, s.kind); for (const s of Y.SPOTS) put(s.x, s.z, s.r, 'spot'); for (const a of Object.values(Y.ARENAS)) if (!a.isle) put(a.x, a.z, a.r + 3, 'arena'); for (const b of Y.BRIDGES) put(b.x, b.z, b.w / 2 + 5, 'bridge'); for (const m of Y.CAVE_MOUTHS) put(m.x, m.z, m.w * 0.7, 'mouth'); put(Y.DAM.x, Y.DAM.z, 40, 'dam'); }
  }
  /** Metres to the nearest built place, negative inside it. `soft`: villages and camps let grass and flowers grow at their edge. */
  freeAt(x, z, soft = false) { let d = 34; const l = this.grid.get(Math.floor(x / B) * 4096 + Math.floor(z / B)); if (l) for (const c of l) { const r = soft ? (c.kind === 'city' ? c.r * 0.72 : c.kind === 'spot' ? c.r * 0.45 : c.kind === 'arena' && c.r > 300 ? c.r * 0.55 : c.r) : c.r, q = Math.hypot(x - c.x, z - c.z) - r; if (q < d) d = q; } return d; }
  /** Collects the emptied circles and levelled pieces of land that touch a square. Then isClear asks only those. */
  gather(x, z, R) { const l = this.local || (this.local = []), f = this.flat || (this.flat = []), P = this.land?.patches; l.length = f.length = 0; for (const c of this.cleared) if (Math.abs(c[0] - x) < R + c[2] && Math.abs(c[1] - z) < R + c[2]) l.push(c); if (P) for (const p of P.values()) if (Math.abs(p.x - x) < R + p.r && Math.abs(p.z - z) < R + p.r) f.push(p); return l.length + f.length; }
  /** Inside a circle that was emptied for building, or (plants only) on ground that was levelled. */
  isClear(x, z, grass = false) { for (const c of this.local) if ((x - c[0]) * (x - c[0]) + (z - c[1]) * (z - c[1]) < c[2] * c[2]) return true; if (!grass) for (const p of this.flat) if ((x - p.x) * (x - p.x) + (z - p.z) * (z - p.z) < p.r * p.r) return true; return false; }
  /** Reads built.bin (made by bake_built.mjs): for every square metre with floors, walls or doorways the lowest built thing above the ground (low half byte, half metres, 15 = free) and the highest (high half byte, metres). */
  setBuilt(u8) { const d = new DataView(u8.buffer, u8.byteOffset), n = d.getUint32(0, true), m = (this.built = new Map()); for (let i = 0; i < n; i++) m.set((u8[4 + i * 5] * 2048 + d.getInt16(5 + i * 5, true) + 1024) * 2048 + d.getInt16(7 + i * 5, true) + 1024, u8.subarray(4 + n * 5 + i * 256, 260 + n * 5 + i * 256)); }
  tile(l, i, j) { return this.built?.get((l * 2048 + i + 1024) * 2048 + j + 1024); }
  builtAt(l, x, z) { x = Math.floor(x); z = Math.floor(z); const t = this.tile(l, x >> 4, z >> 4); return t ? t[(z & 15) * 16 + (x & 15)] : 15; }
  /** Is anything built inside this circle, lower than `h` metres and reaching higher than `from`? */
  hits(l, x, z, r, h, from = -1) {
    if (!this.built) return false; const x0 = Math.floor(x - r), x1 = Math.floor(x + r), z0 = Math.floor(z - r), z1 = Math.floor(z + r), r2 = r * r;
    for (let tj = z0 >> 4; tj <= z1 >> 4; tj++) for (let ti = x0 >> 4; ti <= x1 >> 4; ti++) { const t = this.tile(l, ti, tj); if (!t) continue; const a = Math.max(x0, ti * 16), b = Math.min(x1, ti * 16 + 15), c = Math.max(z0, tj * 16), d = Math.min(z1, tj * 16 + 15); for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) { const v = t[(j & 15) * 16 + (i & 15)], lo = v & 15; if (lo === 15 || lo * 0.5 >= h || v >> 4 <= from) continue; const dx = Math.max(i - x, 0, x - i - 1), dz = Math.max(j - z, 0, z - j - 1); if (dx * dx + dz * dz <= r2) return true; } } return false;
  }
  /** Metres from here to the edge of the nearest road, measured on its true line. */
  line(l, x, z) {
    if (!this.land) return 99; if (!this.lines) { this.lines = new Map(); for (const r of Y.ROADS) for (let i = 0; i < r.pts.length - 1; i++) { const [ax, az] = r.pts[i], [bx, bz] = r.pts[i + 1], cave = r.cave > 0 && i >= r.cave ? 2 : 0, s = [ax, az, bx - ax, bz - az, r.w / 2], R = r.w / 2 + 12; for (let b = Math.floor((Math.min(az, bz) - R) / 32); b <= Math.floor((Math.max(az, bz) + R) / 32); b++) for (let a = Math.floor((Math.min(ax, bx) - R) / 32); a <= Math.floor((Math.max(ax, bx) + R) / 32); a++) { const k = (cave * 1024 + a + 512) * 1024 + b + 512; let q = this.lines.get(k); if (!q) this.lines.set(k, (q = [])); q.push(s); } } }
    const q = this.lines.get((l * 1024 + Math.floor(x / 32) + 512) * 1024 + Math.floor(z / 32) + 512); let d = 12; if (q) for (const s of q) { const t = clamp(((x - s[0]) * s[2] + (z - s[1]) * s[3]) / (s[2] * s[2] + s[3] * s[3] || 1)), e = Math.hypot(x - s[0] - s[2] * t, z - s[1] - s[3] * t) - s[4]; if (e < d) d = e; } return d;
  }
  /** May this plant stand here? Never on floors, paving, roads, bridges, in walls and doorways; crowns do not grow into roofs. R = crown or body radius, h = height. */
  fits(l, type, x, z, R, h) {
    const tree = type === 'tree', body = tree ? clamp(0.25 * R + 0.5, 0.8, 3.2) : type === 'rock' ? 0.9 * R + 0.3 : Math.min(1.6, 0.8 * R) + 0.1; if (this.hits(l, x, z, body, h)) return false; if (tree && this.hits(l, x, z, 0.8 * R, h * 0.95, h * 0.32)) return false;
    return l === 1 || this.line(l, x, z) > (tree ? 0.12 * R + 0.8 : type === 'rock' ? 0.8 * R + 0.3 : h > 0.7 ? Math.min(1.4, R) : 0.12);
  }
  height(x, z) { return this.land ? this.land.height(x, z) : this.w.heightAt(x, z); }
  slope(x, z, o, e = 1.6) { const a = this.height(x - e, z), b = this.height(x + e, z), c = this.height(x, z - e), d = this.height(x, z + e), nx = (a - b) / (2 * e), nz = (c - d) / (2 * e), l = 1 / Math.sqrt(nx * nx + nz * nz + 1); o.nx = nx * l; o.ny = l; o.nz = nz * l; o.st = 1 - l; }
  /** Everything about a point on the open land. */
  at(x, z, o, water = true) {
    o.y = this.height(x, z); this.slope(x, z, o); o.top = 1e4; const L = this.land;
    if (L) {
      const M = L.M, wx = x + 16 * noise(x * 0.03, z * 0.03) + 5 * noise(x * 0.11 + 7, z * 0.11), wz = z + 16 * noise(x * 0.03 + 31, z * 0.03) + 5 * noise(x * 0.11 + 40, z * 0.11), a = clamp(((wx / W + 0.5) * M) | 0, 0, M - 1), b = clamp(((wz / W + 0.5) * M) | 0, 0, M - 1), q = (b * M + a) * 3;
      o.reg = IDS[L.id[q]]; o.reg2 = IDS[L.id[q + 1]]; o.mix = L.id[q + 2] / 255;
      const u = clamp((x / W + 0.5) * M - 0.5, 0, M - 1.01), v = clamp((z / W + 0.5) * M - 0.5, 0, M - 1.01), i = u | 0, j = v | 0, p = u - i, s = v - j, k = (j * M + i) * 4, r = M * 4, w0 = (1 - p) * (1 - s) / 255, w1 = p * (1 - s) / 255, w2 = (1 - p) * s / 255, w3 = p * s / 255, A = L.c1, C = L.c2;
      o.forest = A[k] * w0 + A[k + 4] * w1 + A[k + r] * w2 + A[k + r + 4] * w3; o.snow = A[k + 1] * w0 + A[k + 5] * w1 + A[k + r + 1] * w2 + A[k + r + 5] * w3; o.wet = A[k + 2] * w0 + A[k + 6] * w1 + A[k + r + 2] * w2 + A[k + r + 6] * w3; o.bare = A[k + 3] * w0 + A[k + 7] * w1 + A[k + r + 3] * w2 + A[k + r + 7] * w3;
      o.patch = C[k] * w0 + C[k + 4] * w1 + C[k + r] * w2 + C[k + r + 4] * w3; o.heat = C[k + 1] * w0 + C[k + 5] * w1 + C[k + r + 1] * w2 + C[k + r + 5] * w3; o.flower = C[k + 2] * w0 + C[k + 6] * w1 + C[k + r + 2] * w2 + C[k + r + 6] * w3; o.road = L.roadAt(x, z);
    } else {
      const g = this.w.regionAt?.(x, z), id = this.force || Y.regionByName(g?.id || g?.name || '')?.id || 'goldgrass'; o.reg = o.reg2 = id; o.mix = 0; const f = noise(x / 90 + 3, z / 90); o.forest = smooth(0.05, 0.4, f); o.snow = id === 'frostmantle' ? 0.8 : 0; o.wet = 0; o.bare = 0; o.patch = smooth(-0.1, 0.3, noise(x / 60, z / 60)); o.heat = 0; o.flower = smooth(0.1, 0.4, noise(x / 50 + 9, z / 50)) * (1 - o.forest); o.road = 28;
    }
    for (const l of FROZEN) if (Math.abs(x - l.x) < l.rx * 1.2 && Math.abs(z - l.z) < l.rz * 1.2 && lakeR(l, x, z) < 1.03) { o.road = Math.min(o.road, 0); o.forest = o.flower = 0; } // nothing takes root on a frozen lake
    o.water = -Infinity; if (water) o.water = this.level(x, z, o.y); o.depth = o.water - o.y; return o;
  }
  /** Still water level; the sea counts as 0 so that waves do not move the plants. */
  level(x, z, y) { return this.w.probe ? this.w.probe(x, z, y).level : this.w.waterAt ? this.w.waterAt(x, z, y) : -Infinity; }
  /** The floor of Hollowdeep, or false. */
  under(x, z, o) {
    const L = this.land; if (!L || !L.hollow || !L.hollow(x, z, this.cv)) return false; const f = this.cv[0], c = this.cv[1], e = 1.6, q = this.c2 || (this.c2 = [0, 0]), g = (a, b) => (L.hollow(a, b, q) ? q[0] : f), nx = (g(x - e, z) - g(x + e, z)) / (2 * e), nz = (g(x, z - e) - g(x, z + e)) / (2 * e), l = 1 / Math.sqrt(nx * nx + nz * nz + 1);
    o.y = f; o.top = c; o.nx = nx * l; o.ny = l; o.nz = nz * l; o.st = 1 - l; o.reg = o.reg2 = 'hollowdeep'; o.mix = 0; o.forest = smooth(-0.1, 0.4, noise(x / 60, z / 60)); o.snow = o.bare = o.heat = o.flower = 0; o.wet = 0.4; o.patch = smooth(-0.1, 0.3, noise(x / 40 + 4, z / 40)); const s = Y.REGIONS.hollowdeep.site; o.free = Math.hypot(x - s.x, z - s.z) - s.r; o.road = 28; for (const r of Y.ROADS) if (r.id.startsWith('hollow')) for (const [a, b] of r.pts) { const d = Math.hypot(x - a, z - b) - 6; if (d < o.road) o.road = d; }
    o.water = this.level(x, z, f); if (o.water > c || o.water < f - 40) o.water = -Infinity; o.depth = o.water - f; return true;
  }
  /** Grass on top of a floating island, or false. */
  isle(I, x, z, o) {
    const d = Math.hypot(x - I.x, z - I.z); if (d > I.r * 0.96) return false; const h = (a, b) => isleTop(I, a, b), y = h(x, z), low = this.height(x, z); /* the island's own grass, never a stone that hangs beside or above it */ if (y < I.y - 45 || y < low + 25) return false; const e = 1.6, a = h(x - e, z), b = h(x + e, z), c = h(x, z - e), f = h(x, z + e); if (Math.min(a, b, c, f) < y - 6) return false;
    const nx = (a - b) / (2 * e), nz = (c - f) / (2 * e), l = 1 / Math.sqrt(nx * nx + nz * nz + 1); o.y = y; o.top = 1e4; o.nx = nx * l; o.ny = l; o.nz = nz * l; o.st = 1 - l; o.reg = o.reg2 = 'skyshards'; o.mix = 0; o.forest = smooth(0, 0.4, noise(x / 60, z / 60 + 5)); o.snow = o.wet = o.bare = o.heat = 0; o.patch = smooth(-0.1, 0.3, noise(x / 40, z / 40)); o.flower = smooth(0, 0.35, noise(x / 38 + 9, z / 38)); o.road = 28;
    o.free = 34; for (const s of [Y.REGIONS.skyshards.site, Y.ARENAS.magic]) o.free = Math.min(o.free, Math.hypot(x - s.x, z - s.z) - s.r - 2); o.water = this.level(x, z, y); if (o.water < y - 60) o.water = -Infinity; o.depth = o.water - y; return true;
  }
}
export { LOOK, clamp, lerp, smooth, noise, Y };
