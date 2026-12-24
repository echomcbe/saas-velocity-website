// The world: ground, water, sky, weather, time, and every question about a place. See ARCHITECTURE.md for the short API; the extras are:
//   waterInfo(x,z[,y]) -> {level, depth, kind:'sea|lake|river|hot|swamp|cloud'} or null    lavaAt(x,z) -> height of lava or -Infinity
//   buildable(x,z,r) -> {ok, why}    flatten(id,{x,z,r,y}) / unflatten(id)    land (baked maps)    inCave(x,y,z)    ceilingAt(x,y,z)
//   addSolid({x,z,r, floorAt(x,top,z), push(pos,r,h), inside(x,y,z)}) -> remove    a whole village answers for itself
//   surfaceAt(x,y,z) -> {y, normal, kind, built} the exact floor under a point, houses and bridges included (one shared object: copy what you keep)
//   floorKind(x,z[,y]) -> 'grass|sand|snow|rock|mud|wood|stone|ash|ice|shallow'    caveAt(x,y,z) -> bool    updraft(x,y,z) or updraft(vector) -> upward speed of the air in m/s
//   heightAt, waterAt and regionAt describe the open land. Where a cave or a floating island lies over or under it, waterAt and regionAt take a height
//   as third number; without it they use the player's height when the player is close.
import * as THREE from 'three';
import { clamp, lerp, damp, smooth, noise, nextFrame } from '../util.js';
import * as Y from './layout.js';
import { LOOK, WEATHER } from './regions.js';
import { G, SHARED, installLight } from './gfx.js';
import { Land, makeFields, TerrainMesh, SunTrace } from './terrain.js';
import { paintGround, paintNoise } from './ground.js';
import { makeOcean, makeInland, Vapour, waveY, sea, setSwell } from './water.js';
import { lakeR } from './shape.js';
import { Sky } from './sky.js';
import { Shade } from './shade.js';
import { Post } from './post.js';
import { airOf, AIR, CAVEAIR, AIR0, NUM, COL, moodAt, mist, grade } from './mood.js';
import { Weather } from './weather.js';
import { SPELL, CAL, Calendar } from './calendar.js';
import { Hollow } from './hollow.js';

const W = Y.WORLD, CELL = 24, v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), cv = [0, 0], cv2 = [0, 0], KIND = { water: 'lake', hot: 'hot', salt: 'lake', cloud: 'cloud' };
const LAYER = ['grass', 'grass', 'leaves', 'dirt', 'gravel', 'rock', 'rock', 'sand', 'snow', 'ash', 'dirt', 'stone', 'ash', 'grass', 'stone', 'mud'], WOODEN = { coral: 1, mirefen: 1, stormbreak: 1, elderwood: 1 };
const PLAIN = { grass: 'grass', leaves: 'grass', dirt: 'sand', gravel: 'rock', rock: 'rock', sand: 'sand', snow: 'snow', ash: 'ash', stone: 'stone', mud: 'mud', wood: 'wood', ice: 'ice', water: 'shallow' };
const vcol = new THREE.Color(), hcol = new THREE.Color(), WET = ['cover', 'dark', 'fog', 'wet', 'wind', 'bolt', 'white', 'beam', 'vale', 'gust', 'bow', 'halo', 'heat', 'ceil', 'tower'], START = 7.8; // a new game begins with long morning shadows across the land
const RATE = 24 / (24 * 60); // game hours per second: one day lasts 24 minutes

const vbow = new THREE.Vector3(), HUED = [['tint', 0.8], ['sky', 0.45], ['dusk', 0.6], ['sun', 0.4], ['cloud', 0.45], ['amb', 0.12]]; // which colours of the air a spell with a hue of its own changes, and how far
export class World {
  constructor(g) {
    this.g = g; this.hour = START; this.day = 1; this.weather = 'clear'; this.wind = new THREE.Vector3(1, 0, 0.5); this.region = null; this.cells = new Map(); this.platforms = new Map(); this.solids = []; this.patches = {}; this.left = 90; this.pinned = false; this.layout = Y;
    this.air = { ...airOf({ fog: 1, low: 1, cover: 0.4, sat: 1, tint: '#ffffff', sun: '#ffffff', amb: '#ffffff', gain: '#ffffff' }), dark: 0, cave: 0, flash: 0, lava: 0 }; this.wx = { cover: 0, dark: 0, fog: 1, wet: 0, wind: 1, fall: null, rate: 0, bolt: 0 }; this.wetness = 0; this.white = 0; this.style = {}; this.spell = null; this.calendar = new Calendar();
  }
  async init() {
    const g = this.g, r = g.renderer, q = g.quality, say = (p) => g.bus.emit('boot:progress', { part: 'world', at: p }), T0 = performance.now(), log = (this.times = {}), mark = (n) => { log[n] = Math.round(performance.now() - T0); };
    g.camera.near = 0.2; g.camera.far = 15000; g.camera.updateProjectionMatrix();
    const land = (this.land = new Land()); await land.load(say); mark('land'); this.names = {}; for (const e of g.data.world?.regions || []) { const y = Y.regionByName(e.name); if (y) { e.id = y.id; this.names[y.id] = e; } } for (const y of Y.REGION_LIST) this.names[y.id] ||= { id: y.id, name: y.name };
    this.restore(); G.uNoise.value = paintNoise(); mark('noise'); makeFields(r, land); mark('fields');
    this.trace = new SunTrace(q.trace); G.uShade.value = this.trace.rt.texture; this.shade = new Shade(r, q); installLight(this.trace.rt.texture, G.uNoise.value, this.shade, q); const tex = await paintGround(q.tex, (p) => say(0.4 + p * 0.4)); tex.anisotropy = q.name === 'low' ? 1 : Math.min(8, r.capabilities.getMaxAnisotropy()); mark('paint');
    this.sky = new Sky(q); this.sun = this.sky.sun; g.scene.add(this.sky.dome, this.sun, this.sun.target, this.sky.hemi); g.scene.background = null; g.scene.fog = null;
    this.ground = new TerrainMesh(q, land, tex); this.ocean = makeOcean(q); this.inland = makeInland(q, Y.POOLS.concat(land.meta.cavePools.slice(1).map((p, i) => ({ id: 'cave' + i, x: p[0], z: p[1], rx: p[2], rz: p[2], level: p[3], kind: 'water' })))); this.vapour = new Vapour(this.inland.falls, this.inland.steam, q.name === 'low' ? 48 : 120); g.scene.add(this.ground.mesh, this.ocean, this.inland.group, this.vapour.mesh);
    this.hollow = new Hollow(land, tex, land.meta.cavePools); g.scene.add(this.hollow.group); this.fall = new Weather(q); g.scene.add(this.fall.group); mark('meshes'); this.post = g.post = new Post(r, q); this.post.shade = this.shade;
    if (q.envSize) { this.pm = new THREE.PMREMGenerator(r); this.envScene = new THREE.Scene(); this.envScene.add(new THREE.Mesh(this.sky.dome.geometry, this.sky.dome.material)); }
    g.save.slice('world', () => ({ hour: +this.hour.toFixed(3), day: this.day, weather: this.weather, spell: this.spell, patches: this.patches }), (s) => { this.hour = s.hour ?? START; this.day = s.day || 1; if (WEATHER[s.weather]) this.weather = s.weather; this.spell = SPELL[s.spell]?.kind === this.weather ? s.spell : null; for (const [k, p] of Object.entries(s.patches || {})) this.flatten(k, p, true); });
    const kr = Y.SPOTS.find((s) => s.id === 'kingsroad') || Y.SITES[0], ps = g.data?.places?.start, st = ps?.length === 3 ? { x: ps[0], y: ps[1], z: ps[2] } : { x: kr.x, y: this.heightAt(kr.x, kr.z), z: kr.z }; // where the story begins
    this.start = new THREE.Vector3(st.x, this.groundAt(st.x, st.y + 0.5, st.z), st.z); this.region = this.regionAt(st.x, st.z); G.uCam.value.copy(this.start); this.settle(); mark('sky');
    for (const [key, cls, path] of [['places', 'Places', './places/places.js'], ['flora', 'Flora', './flora.js']]) { try { const m = await import(path); this[key] = new m[cls](g, this); await this[key].init(); } catch (e) { if (/Failed to fetch|404|error loading/i.test(String(e))) console.info('world: no ' + key + ' yet'); else { this[key] = null; g.bus.emit('error', e); console.error('world ' + key, e); } } mark(key); }
    { const draw = this.post.render.bind(this.post); this.post.render = (s, cam) => { this.before(cam); draw(s, cam); }; this.hooked = true; } // from the very first picture on: the first frame may be drawn before the first update
    for (const m of [this.places?.M?.solid, this.places?.M?.leaf]) if (m) m.defines = { ...m.defines, RW_BAKED: 1 }; // houses have their lamp light painted in already
    for (const [m, o] of [[this.flora?.mat, '(vM.x>31.5?.5:.05)'], [this.flora?.matW, '(vM.x>31.5?.5:.05)'], [this.flora?.far?.mat, '1.6']]) if (m) m.defines = { ...m.defines, RW_LEAF: o }; // leaves do not shade the crown they belong to
    // build the shaders now, in parallel where the browser can, so the first picture does not stutter
    r.setRenderTarget(this.post.scene); try { await Promise.race([r.compileAsync(g.scene, g.camera), new Promise((f) => setTimeout(f, 3500))]); } catch (e) { /* they compile on first use then */ } r.setRenderTarget(null); mark('shaders'); await nextFrame();
  }
  // ---- Heights ----
  heightAt(x, z) { return this.land.height(x, z); }
  /** Highest floor at or below a step above y: land, cave floor, houses, bridges, floating islands. */
  groundAt(x, y, z) {
    let h = this.land.height(x, z); if (this.land.hollow(x, z, cv)) { if (h <= cv[1]) h = Math.min(h, cv[0]); else if (y < (cv[1] + h) / 2) h = cv[0]; } const top = y + 1.2;
    for (const s of this.solids) { const dx = x - s.x, dz = z - s.z; if (dx * dx + dz * dz > s.r * s.r) continue; const f = s.floorAt(x, top, z); if (f > h) h = f; }
    const L = this.platforms.get(Math.floor(x / CELL) * 8192 + Math.floor(z / CELL)); if (L) for (const p of L) { const f = this.onPlatform(p, x, z); if (f !== null && f <= top && f > h) h = f; } return h;
  }
  onPlatform(p, x, z) { const dx = x - p.x, dz = z - p.z; if (p.r) { if (dx * dx + dz * dz > p.r * p.r) return null; return p.heightAt ? p.heightAt(x, z) : p.y; } const u = dx * p.c - dz * p.s, v = dx * p.s + dz * p.c; if (Math.abs(u) > p.w / 2 || Math.abs(v) > p.d / 2) return null; return p.heightAt ? p.heightAt(x, z) : p.y + (p.rise ? p.rise * (v / p.d + 0.5) : 0); }
  normalAt(x, z, out = new THREE.Vector3()) { const e = 1.2, L = this.land; return out.set(L.height(x - e, z) - L.height(x + e, z), 2 * e, L.height(x, z - e) - L.height(x, z + e)).normalize(); }
  inCave(x, y, z) { return this.land.hollow(x, z, cv2) && y < cv2[1] + 0.5 && y > cv2[0] - 6 && this.land.height(x, z) > cv2[1]; }
  /** Rock above your head inside Hollowdeep, otherwise Infinity. */
  ceilingAt(x, y, z) { return this.inCave(x, y, z) ? cv2[1] : Infinity; }
  // ---- Water ----
  near(x, z) { const p = this.g.player?.pos; return p && Math.abs(p.x - x) < 160 && Math.abs(p.z - z) < 160 ? p.y : undefined; }
  probe(x, z, y) { // fills this.w0 = {level, kind, bed}
    const o = this.w0 || (this.w0 = { level: -Infinity, kind: '', bed: 0 }); o.level = -Infinity; o.kind = ''; if (y === undefined) y = this.near(x, z); const h = this.land.height(x, z);
    if (y !== undefined && y > 150 && y > h + 40) { for (const l of Y.POOLS) if (y > l.level - l.depth - 12 && y < l.level + 60) { const d = Math.hypot(x - l.x, z - l.z) / l.rx; if (d < 1) { o.level = l.level; o.kind = 'cloud'; o.bed = l.level - l.depth * (1 - d * d); return o; } } if (this.onIsle(x, y, z)) return o; }
    if (this.land.hollow(x, z, cv2) && (h <= cv2[1] || (y !== undefined && y < cv2[1] + 1))) { const f = h <= cv2[1] ? Math.min(h, cv2[0]) : cv2[0]; for (const p of this.land.meta.cavePools) if (Math.hypot(x - p[0], z - p[1]) < p[2] * 1.05 && p[3] > f) { o.level = p[3]; o.kind = 'lake'; o.bed = f; return o; } if (h > cv2[1]) return o; }
    o.bed = h; for (const l of Y.LAKES) { if (l.kind === 'ice' || l.kind === 'lava' || l.level <= h || Math.abs(x - l.x) > l.rx * 1.3 || Math.abs(z - l.z) > l.rz * 1.3 || l.id === 'skylight') continue; if (lakeR(l, x, z) < 1.04) { o.level = l.level; o.kind = KIND[l.kind]; return o; } }
    const L = this.land.water.get(Math.floor(x / 32) * 4096 + Math.floor(z / 32)); if (L) { const c = this.stream(L, x, z, 'water'); if (c > h && c > 0.05) { o.level = c; o.kind = 'river'; return o; } }
    if (h < 0) { o.level = 0; o.kind = this.land.regionId(x, z) === 'mirefen' ? 'swamp' : 'sea'; } return o;
  }
  stream(L, x, z, kind) { let best = 1e9, lv = -Infinity; for (const [v, i] of L) { if (v.kind !== kind) continue; const [ax, az] = v.pts[i], [bx, bz] = v.pts[i + 1], dx = bx - ax, dz = bz - az, t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz || 1)), d = Math.hypot(x - ax - dx * t, z - az - dz * t) - lerp(v.widths[i], v.widths[i + 1], t) / 2; if (d < 3 && d < best) { best = d; lv = lerp(v.levels[i], v.levels[i + 1], t); } } return lv; }
  onIsle(x, y, z) { for (const I of Y.ISLES) if (Math.abs(y - I.y) < I.r * 0.6 + 60 && Math.hypot(x - I.x, z - I.z) < I.r * 1.05) return I; return null; }
  /** Water surface here, or -Infinity. The sea moves a little with its waves. */
  waterAt(x, z, y) { const o = this.probe(x, z, y); return o.kind === 'sea' && this.g.camera && Math.abs(x - G.uCam.value.x) < 80 && Math.abs(z - G.uCam.value.z) < 80 ? waveY(x, z, -o.bed, this.land.ctrl(this.land.c2, 3, x, z)) : o.level; }
  waterInfo(x, z, y) { const o = this.probe(x, z, y); return o.level === -Infinity ? null : { level: o.level, depth: o.level - o.bed, kind: o.kind }; }
  lavaAt(x, z) { for (const l of Y.LAKES) if (l.kind === 'lava' && lakeR(l, x, z) < 1 && l.level > this.land.height(x, z)) return l.level; const L = this.land.water.get(Math.floor(x / 32) * 4096 + Math.floor(z / 32)); if (!L) return -Infinity; const c = this.stream(L, x, z, 'lava'); return c > this.land.height(x, z) ? c : -Infinity; }
  // ---- Regions ----
  regionId(x, z, y) { if (y === undefined) y = this.near(x, z); if (y !== undefined) { if (y > 170 && this.onIsle(x, y, z) && y > this.land.height(x, z) + 30) return 'skyshards'; if (this.inCave(x, y, z)) return 'hollowdeep'; } return this.land.regionId(x, z); }
  /** The entry of data/world.json, with `id`. */
  regionAt(x, z, y) { return this.names[this.regionId(x, z, y)]; }
  biomeAt(x, z) { const L = this.land, n = this.normalAt(x, z, v0), id = this.regionId(x, z); return { region: id, height: L.height(x, z), slope: 1 - n.y, forest: L.ctrl(L.c1, 0, x, z), snow: L.ctrl(L.c1, 1, x, z), wet: L.ctrl(L.c1, 2, x, z), bare: L.ctrl(L.c1, 3, x, z), patch: L.ctrl(L.c2, 0, x, z), heat: L.ctrl(L.c2, 1, x, z), flower: L.ctrl(L.c2, 2, x, z), road: L.roadAt(x, z), water: this.probe(x, z).kind }; }
  /** What the open land is made of here, by the same rules the picture is painted with. */
  soil(x, z) {
    const L = this.land, h = L.height(x, z), id = L.regionId(x, z), K = LOOK[id], n = this.normalAt(x, z, v0), st = 1 - n.y, w = this.probe(x, z, h); if (w.level > h + 0.06) return 'water'; for (const l of Y.LAKES) if (l.kind === 'ice' && lakeR(l, x, z) < 1) return 'ice';
    const road = L.roadAt(x, z) < 0.2; if (!road && st > K.steep + 0.02) return 'rock'; if (L.ctrl(L.c1, 1, x, z) * smooth(0.66, 0.36, st) * (road ? 0.4 : 1) > 0.45 || (this.white > 0.6 && !road && st < 0.2)) return 'snow'; if (road) return LAYER[K.path[1]]; if (L.ctrl(L.c2, 1, x, z) > 0.45) return 'ash';
    if (h < 2.8 && id !== 'mirefen') return 'sand'; if (L.ctrl(L.c1, 2, x, z) > 0.7) return 'mud'; return LAYER[L.ctrl(L.c2, 0, x, z) > 0.55 ? K.b[1] : K.a[1]];
  }
  /** Exact floor at or below a step above y, with its slope and what it is made of. The same object is returned every time. */
  surfaceAt(x, y, z) {
    const o = (this.surf ||= { y: 0, normal: new THREE.Vector3(0, 1, 0), kind: 'grass', built: false, toString() { return this.kind; } }); if (z === undefined) { z = y; y = this.near(x, z) ?? this.land.height(x, z); }
    const g = (o.y = this.groundAt(x, y, z)), e = 0.35, land = this.land.height(x, z), cave = this.land.hollow(x, z, cv2), f0 = cave && land > cv2[1] ? cv2[0] : cave ? Math.min(land, cv2[0]) : land; o.built = g > Math.max(land, f0) + 0.04 || (cave && g > f0 + 0.04 && g < land - 1);
    if (!o.built && !cave) this.normalAt(x, z, o.normal); else { const d = (a, b) => { const q = this.groundAt(a, g, b) - g; return Math.abs(q) > 0.6 ? 0 : q; }; o.normal.set(d(x - e, z) - d(x + e, z), 2 * e, d(x, z - e) - d(x, z + e)).normalize(); }
    if (o.built) { o.kind = ''; for (const s of this.solids) if (!o.kind && s.kindAt && Math.hypot(x - s.x, z - s.z) < s.r) o.kind = s.kindAt(x, g, z) || ''; if (!o.kind) { const L = this.platforms.get(Math.floor(x / CELL) * 8192 + Math.floor(z / CELL)); if (L) for (const p of L) if (p.kind && this.onPlatform(p, x, z) === g) o.kind = p.kind; } if (!o.kind) { const I = this.onIsle(x, g, z); o.kind = I && g > 170 ? 'grass' : WOODEN[this.regionId(x, z, g)] ? 'wood' : 'stone'; } }
    else o.kind = cave && land > cv2[1] ? 'stone' : this.soil(x, z); return o;
  }
  floorKind(x, z, y) { return PLAIN[this.surfaceAt(x, y ?? this.near(x, z) ?? this.land.height(x, z), z).kind] || 'grass'; }
  caveAt(x, y, z) { return this.inCave(x, y, z); }
  /** How fast the air carries you up: hot air over lava, springs and sunny sand, wind that climbs cliffs and dunes, and the pull under the floating islands. */
  updraft(x, y, z) {
    if (typeof x === 'object') { z = x.z; y = x.y; x = x.x; } const L = this.land, h = L.height(x, z); if (this.inCave(x, y, z)) return 0; const up = y - Math.max(h, 0); let v = 0;
    for (const l of Y.LAKES) { if (l.kind !== 'lava' && l.kind !== 'hot') continue; const d = Math.hypot((x - l.x) / l.rx, (z - l.z) / l.rz); if (d > 1.15) continue; const a = y - l.level; if (a > -2) v = Math.max(v, (l.kind === 'lava' ? 11 * smooth(420, 160, a) : 5 * smooth(130, 40, a)) * smooth(1.15, 0.85, d)); }
    const S = L.water.get(Math.floor(x / 32) * 4096 + Math.floor(z / 32)); if (S && S.some((q) => q[0].kind === 'lava')) v = Math.max(v, 7 * smooth(150, 50, up));
    if (up < 160) { const e = 16, gx = (L.height(x + e, z) - L.height(x - e, z)) / (2 * e), gz = (L.height(x, z + e) - L.height(x, z - e)) / (2 * e), g = Math.hypot(gx, gz); if (g > 0.18) { const face = (gx * G.uWind.value.x + gz * G.uWind.value.y) / g; v = Math.max(v, Math.min(7, g * 6.5) * lerp(0.55, 1.15, clamp(face * 0.5 + 0.5)) * smooth(160, 45, up)); } }
    if (this.hour > 8 && this.hour < 18.5 && up > 3 && up < 320 && this.wx.dark < 0.3) { const id = L.regionId(x, z), k = { sunscar: 5.5, goldgrass: 4.2, cinderhorn: 4.5, halo: 3.5, empire: 3 }[id]; if (k) v = Math.max(v, k * smooth(0.18, 0.42, noise(x / 210 + 7, z / 210)) * smooth(320, 200, up) * smooth(3, 14, up)); }
    if (y > 120) for (const I of Y.ISLES) { const d = Math.hypot(x - I.x, z - I.z) - I.r; if (d < 45 && d > -I.r && y < I.y + 10 && y > I.y - 190) v = Math.max(v, 7.5 * smooth(45, 12, d) * smooth(I.y + 10, I.y - 4, y)); } return v;
  }
  // ---- Solid things ----
  addCollider(c) { const R = c.r, ks = []; for (let i = Math.floor((c.x - R) / CELL); i <= Math.floor((c.x + R) / CELL); i++) for (let j = Math.floor((c.z - R) / CELL); j <= Math.floor((c.z + R) / CELL); j++) { const k = i * 8192 + j; let s = this.cells.get(k); if (!s) this.cells.set(k, (s = new Set())); s.add(c); ks.push(k); } return () => { for (const k of ks) { const s = this.cells.get(k); if (s) { s.delete(c); if (!s.size) this.cells.delete(k); } } }; }
  addPlatform(p) { p.c = Math.cos(p.yaw || 0); p.s = Math.sin(p.yaw || 0); const R = p.r || Math.hypot(p.w, p.d) / 2, ks = []; for (let i = Math.floor((p.x - R) / CELL); i <= Math.floor((p.x + R) / CELL); i++) for (let j = Math.floor((p.z - R) / CELL); j <= Math.floor((p.z + R) / CELL); j++) { const k = i * 8192 + j; if (!this.platforms.has(k)) this.platforms.set(k, new Set()); this.platforms.get(k).add(p); ks.push(k); } return () => { for (const k of ks) this.platforms.get(k)?.delete(p); }; }
  addSolid(s) { this.solids.push(s); return () => { const i = this.solids.indexOf(s); if (i >= 0) this.solids.splice(i, 1); }; }
  /** Pushes pos out of trunks, walls, low cave roofs and back from the edge of the map. */
  collide(pos, r = 0.4, h = 1.7) {
    const i0 = Math.floor((pos.x - r) / CELL), i1 = Math.floor((pos.x + r) / CELL), j0 = Math.floor((pos.z - r) / CELL), j1 = Math.floor((pos.z + r) / CELL);
    for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) { const s = this.cells.get(i * 8192 + j); if (s) for (const c of s) { const dx = pos.x - c.x, dz = pos.z - c.z, m = r + c.r, d2 = dx * dx + dz * dz; if (d2 >= m * m || pos.y > (c.y || 0) + c.h - 0.3 || pos.y + h < (c.y || 0)) continue; const d = Math.sqrt(d2); if (d < 1e-4) { pos.x += m; continue; } pos.x = c.x + dx / d * m; pos.z = c.z + dz / d * m; } }
    for (const s of this.solids) s.push?.(pos, r, h);
    if (this.inCave(pos.x, pos.y + 0.5, pos.z)) { const need = Math.max(2, h + 0.3), gap = (x, z) => (this.land.hollow(x, z, cv2) ? (this.land.height(x, z) <= cv2[1] ? 99 : cv2[1] - cv2[0]) : -4); for (let k = 0; k < 3; k++) { const a = gap(pos.x, pos.z); if (a >= need) break; const e = 1.5, gx = gap(pos.x + e, pos.z) - gap(pos.x - e, pos.z), gz = gap(pos.x, pos.z + e) - gap(pos.x, pos.z - e), l = Math.hypot(gx, gz); if (l < 1e-3) break; const m = Math.min(1.2, ((need - a) / l) * 2 * e + 0.02); pos.x += gx / l * m; pos.z += gz / l * m; } }
    const E = W / 2 - 60; pos.x = clamp(pos.x, -E, E); pos.z = clamp(pos.z, -E, E); return pos;
  }
  /** Is this point inside rock, a wall or a trunk? For cameras and arrows. */
  inside(x, y, z) { const h = this.land.height(x, z); if (y < h && !(this.land.hollow(x, z, cv2) && y > Math.min(cv2[0], h) && y < cv2[1])) return true; for (const s of this.solids) if (s.inside?.(x, y, z)) return true; const c = this.cells.get(Math.floor(x / CELL) * 8192 + Math.floor(z / CELL)); if (c) for (const q of c) if (Math.hypot(x - q.x, z - q.z) < q.r && y > (q.y || 0) && y < (q.y || 0) + q.h) return true; return false; }
  /** First ground on a ray. Returns a Vector3 with .point, .dist and .normal, or null. */
  rayGround(o, d, max = 400) {
    let t = 0, pt = 0; const f = (s) => { const y = o.y + d.y * s; return y - this.groundAt(o.x + d.x * s, y, o.z + d.z * s); }; let g = f(0); if (g < 0) return null;
    while (t < max) { pt = t; t += clamp(g * 0.45, 0.25, 24); if (t > max) t = max; g = f(t); if (g <= 0) { let a = pt, b = t; for (let i = 0; i < 9; i++) { const m = (a + b) / 2; if (f(m) <= 0) b = m; else a = m; } const p = new THREE.Vector3(o.x + d.x * b, 0, o.z + d.z * b); p.y = this.groundAt(p.x, o.y + d.y * a, p.z); p.point = p; p.dist = b; p.normal = Math.abs(p.y - this.land.height(p.x, p.z)) < 0.2 ? this.normalAt(p.x, p.z) : new THREE.Vector3(0, 1, 0); return p; } if (t >= max) break; } return null;
  }
  // ---- Building ----
  buildable(x, z, r = 3) {
    const no = (why) => ({ ok: false, why }), L = this.land; if (Math.max(Math.abs(x), Math.abs(z)) + r > W / 2 - 80) return no('Too close to the edge of the world.');
    for (const s of Y.SITES) if (s.kind !== 'cave' && s.kind !== 'isle' && Math.hypot(x - s.x, z - s.z) < s.r + r + 14) return no('This land belongs to ' + (this.names[s.region]?.name || 'the town') + '.'); for (const a of Object.values(Y.ARENAS)) if (!a.isle && Math.hypot(x - a.x, z - a.z) < a.r + r + 12) return no('An arena stands here.'); for (const s of Y.SPOTS) if (Math.hypot(x - s.x, z - s.z) < s.r + r + 6) return no('Something already stands here.');
    for (const b of Y.BRIDGES) if (Math.hypot(x - b.x, z - b.z) < b.len / 2 + r + 6) return no('Too close to a bridge.'); if (Math.hypot(x - Y.DAM.x, z - Y.DAM.z) < 60 + r) return no('Too close to the dam.');
    let lo = 1e9, hi = -1e9; for (let k = 0; k <= 16; k++) { const a = k * 0.785, q = k === 0 ? 0 : k <= 8 ? r * 0.55 : r, X = x + Math.cos(a) * q, Z = z + Math.sin(a) * q, y = L.height(X, Z); if (L.roadAt(X, Z) < 2.5) return no('A road runs here.'); if (this.probe(X, Z, y).level > y - 0.4) return no('The ground is too wet here.'); if (this.lavaAt(X, Z) > -1e3 || L.ctrl(L.c2, 1, X, Z) > 0.7) return no('The ground is too hot here.'); if (L.hollow(X, Z, cv2) && y < cv2[1] + 4) return no('The ground is hollow here.'); lo = Math.min(lo, y); hi = Math.max(hi, y); }
    if (hi - lo > 1.2 + r * 0.55) return no('The slope is too steep here.'); if (lo < 0.6) return no('The tide comes up to here.'); return { ok: true, why: '' };
  }
  /** Levels a round piece of land. y defaults to the middle height there. */
  flatten(id, p, quiet) { const L = this.land, y = p.y ?? L.height(p.x, p.z); this.patches[id] = { x: +p.x.toFixed(2), z: +p.z.toFixed(2), r: p.r, y: +y.toFixed(3) }; if (p.blend) this.patches[id].blend = p.blend; const b = L.setPatch(id, this.patches[id]); if (!quiet) this.reshaped(id, p); return b ? y : null; }
  reshaped(id, p) { const r = p.r + (p.blend ?? Math.max(8, p.r * 0.6)) + 4; this.flora?.refresh?.(p.x, p.z, r); this.g.bus.emit('terrain', { id, x: p.x, z: p.z, r }); }
  unflatten(id) { const p = this.patches[id]; if (!p) return; delete this.patches[id]; this.land.setPatch(id, null); this.reshaped(id, p); }
  restore() { this.land.patches.clear(); }
  // ---- Time and weather ----
  get night() { return G.uNight.value; }
  /** The weather as numbers: the plain kind (regions.js), changed by the spell of the land (calendar.js). world.weather is always a plain word (rain, storm, snow ..), world.spell the land's own name for it or null. */
  now() { const s = SPELL[this.spell]; if (!s) return WEATHER[this.weather]; const M = (this.specs ||= {}); return (M[this.spell] ||= { ...WEATHER[s.kind], veil: null, ...s }); }
  /** name = a plain weather or a spell of calendar.js. pin = it stays until freeWeather(). */
  setWeather(name, pin = true) { const s = SPELL[name], kind = s ? s.kind : name; if (!WEATHER[kind]) return false; this.pinned = pin; this.left = 150 + Math.random() * 220; const spell = s ? name : null; if (kind !== this.weather || spell !== this.spell) { this.weather = kind; this.spell = spell; this.g.bus.emit('weather', { name: kind, spell }); } return true; }
  /** Lets the weather follow the region again after setWeather. */
  freeWeather() { this.pinned = false; this.left = 5; }
  pickWeather() { return this.calendar.next(this.region?.id, this.hour).name; }
  /** The next weather of the calendar. arrive = the player has just come into this land and sees its own weather draw up. */
  turnWeather(arrive) { const was = SPELL[this.spell], q = this.calendar.next(this.region?.id, this.hour, arrive); if (was?.gift && !arrive && this.hour > 7 && this.hour < 18 && Math.random() < was.gift) { this.giftT = 80; if (!SPELL[q.name]) { q.name = 'clear'; q.secs = Math.max(q.secs, 95); } } this.setWeather(q.name, false); this.left = q.secs; this.turnedAt = this.g.time; }
  async teleport(pos) {
    G.uCam.value.copy(pos); const tasks = []; for (const k of ['places', 'flora']) { const s = this[k]; const f = s?.loadAround || s?.ready; if (f) tasks.push(Promise.resolve(f.call(s, pos)).catch((e) => console.error('loadAround ' + k, e))); } await Promise.race([Promise.all(tasks), new Promise((f) => setTimeout(f, 6000))]); this.snap = 2; const id = this.regionId(pos.x, pos.z, pos.y); if (!this.pinned && this.region?.id !== id) { this.region = this.names[id]; this.setWeather('clear', false); this.calendar.event = false; this.giftT = this.gift = 0; this.left = 18 + 14 * Math.random(); } return pos;
  }
  /** Brings light, air and shadows to their final state at once. */
  settle() { const r = this.g.renderer; this.ambience(1e6); this.sky.hour = this.hour; this.sky.apply(this.air); this.trace.full(r); this.sky.full(r); this.makeEnv(); this.shade.jump(); }
  makeEnv() { if (!this.pm) return; const r = this.g.renderer, d = this.sky.dome, old = this.envRT; void d; this.envRT = this.pm.fromScene(this.envScene, 0, 0.1, 100, { size: this.g.quality.envSize }); this.g.scene.environment = this.envRT.texture; old?.dispose(); this.envAt = this.g.time + 9; this.envHour = this.hour; void r; }
  ambience(dt) {
    const c = G.uCam.value, A = this.air, w = this.wx, T = this.now(), L = this.land, k = dt > 100 ? 1 : 1 - Math.exp(-dt * 0.8), k2 = dt > 100 ? 1 : 1 - Math.exp(-dt * (this.pinned ? 0.45 : 0.075)); let n = 0; const S = (this.mix ||= AIR0());
    for (const q of NUM) S[q] = 0; for (const q of COL) S[q].setRGB(0, 0, 0); const add = (a, m) => { n += m; for (const q of NUM) S[q] += a[q] * m; for (const q of COL) { S[q].r += a[q].r * m; S[q].g += a[q].g * m; S[q].b += a[q].b * m; } };
    const up = this.onIsle(c.x, c.y, c.z) && c.y > L.height(c.x, c.z) + 60; if (up) add(AIR.skyshards, 6); for (let i = 0; i < 9; i++) { const a = i * 2.4, R = i ? 60 + i * 26 : 0; add(AIR[L.regionId(c.x + Math.cos(a) * R, c.z + Math.sin(a) * R)] || AIR.empire, i ? 1 : 2); }
    const ground = L.height(c.x, c.z), cave = this.inCave(c.x, c.y, c.z) ? smooth(2, 26, ground - c.y) * (1 - 0.35 * smooth(150, 60, Math.hypot(c.x - Y.SKYLIGHT.x, c.z - Y.SKYLIGHT.z))) : 0; A.cave = damp(A.cave, cave, 2.4, Math.min(dt, 9)); const pp = this.g.player?.pos || c, lv = Math.hypot(pp.x - Y.CRATER.x, pp.z - Y.CRATER.z); A.lava = damp(A.lava, smooth(330, 200, lv) * smooth(150, 20, Math.abs(pp.y - Y.CRATER.lava)), 2, Math.min(dt, 9)); for (const q of COL) S[q].multiplyScalar(1 / n); if (T.hue) hcol.set(T.hue[0]); w.hueK = (w.hueK || 0) + ((T.hue ? T.hue[1] : 0) - (w.hueK || 0)) * k2; if (w.hueK > 0.004 && w.hueC) for (const [q, m] of HUED) S[q].lerp(w.hueC, w.hueK * m); if (T.hue) (w.hueC ||= hcol.clone()).lerp(hcol, w.hueK < 0.02 ? 1 : k2);
    for (const q of NUM) A[q] += (S[q] / n - A[q]) * k; for (const q of COL) A[q].lerp(S[q], k);
    for (const q of WET) w[q] = (w[q] || 0) + ((T[q] || 0) - (w[q] || 0)) * k2; this.fallen(T, w, dt, A); { const v = T.veil, u = G.uVeil.value; w.veil = (w.veil || 0) + ((v ? v[1] : 0) - (w.veil || 0)) * k2; if (v) { vcol.set(v[0]); const j = u.w < 1e-5 ? 1 : k2; u.x += (vcol.r - u.x) * j; u.y += (vcol.g - u.y) * j; u.z += (vcol.b - u.z) * j; } u.w = lerp(w.veil, Math.min(w.veil, 0.0042), this.open || 0) * (1 - A.cave); } A.dark = w.dark; this.wetness += (w.wet - this.wetness) * (dt > 100 ? 1 : 1 - Math.exp(-dt * (w.wet > this.wetness ? 0.12 : 0.022))); this.white += (w.white - this.white) * (dt > 100 ? 1 : 1 - Math.exp(-dt * (w.white > this.white ? 0.05 : 0.02)));
    const h = this.hour, dawn = Math.exp(-((h - 6.6) ** 2) / 2.2) * 1.5 + Math.exp(-((h - 19.6) ** 2) / 3) * 0.5, nightF = G.uNight.value * 0.4; G.uCover.value = clamp(A.cover + w.cover, 0.08, 1); G.uWet.value = this.wetness; G.uSnowfall.value = this.white; G.uCave.value = A.cave; this.g.scene.environmentIntensity = lerp(0.5, 0.16, A.cave); const x = lerp(1, 0, A.cave), base = this.landLow === undefined ? ground : this.landLow; this.landLow = dt > 100 ? ground : damp(base, Math.max(0, Math.min(ground, c.y)), 0.35, dt); G.uFog.value.set(lerp(A.fog * lerp(w.fog, Math.min(w.fog, 1.4), this.open || 0), CAVEAIR.fog, A.cave), lerp(A.low * (0.55 + 0.45 * w.fog + dawn + nightF), CAVEAIR.low, A.cave), lerp(this.landLow * 0.75, c.y, A.cave), 0); void x; const M = moodAt(h); mist(A, w, M); G.uFogTint.value.copy(A.tint).lerp(CAVEAIR.tint, A.cave);
    const wp = this.windPower = w.wind * (0.8 + 0.2 * Math.sin(G.uTime.value * 0.13)); this.windAng = (this.windAng ?? 0.5) + 0.0006 * Math.min(dt, 1); const wx = Math.cos(this.windAng), wz = Math.sin(this.windAng); this.wind.set(wx * wp, 0, wz * wp); G.uWind.value.set(wx, wz, wp); setSwell(lerp(sea.swell, clamp(0.6 + wp * 0.32, 0.6, 1.7), k2));
    const o = this.post?.o; if (o) { grade(o, A, w.dark, M); this.expBase = lerp(1.22, 1.85, G.uNight.value) * (1 + A.cave * 0.35) * (1 + w.dark * 0.45) * (1 + 0.8 * this.adapt(dt)); if (this.expSet === undefined || Math.abs(o.uExp.value - this.expSet) < 1e-3) { o.uExp.value = this.expBase; } this.expSet = this.expBase; }
  }
  /** What comes down, what lies on the land, and the big things in the sky. One kind of falling thing thins out before the next begins. */
  fallen(T, w, dt, A) {
    const jump = dt > 100, e = (r) => (jump ? 1 : 1 - Math.exp(-dt * r)), f = T.fall || null, pin = this.pinned; if (f !== w.fall) { w.rate += (0 - w.rate) * e(pin ? 1.4 : 0.22); if (jump || w.rate < 0.03 || !w.fall) { w.fall = f; if (!jump) w.rate = 0; } } if (f === w.fall) w.rate += ((T.rate || 0) - w.rate) * e(pin ? 0.9 : 0.12);
    const F = G.uFilm.value, fl = T.film, k = e(fl ? 0.045 : 0.02), open = 1 - A.cave; if (fl && (F.w < 0.03 || jump)) { vcol.set(fl[0]); F.x = vcol.r; F.y = vcol.g; F.z = vcol.b; G.uFilmK.value = fl[2] || 0; this.filmOf = fl[0]; } const same = !fl || this.filmOf === fl[0]; F.w += ((fl && same ? fl[1] : 0) - F.w) * (same ? k : e(0.25));
    // in a fight, a talk or a film and between houses the air clears softly: nobody and no mark on the ground is hidden within 60 m
    const g = this.g, at = g.player?.pos, site = this.region?.site, C = g.combat, must = !!(C?.inFight || C?.boss || g.arena?.match || g.training?.now || g.ui?.current === 'dialogue' || g.ui?.root?.hasAttribute?.('data-cine')); this.open = damp(this.open || 0, must ? 1 : at && site && Math.hypot(at.x - site.x, at.z - site.z) < (site.r || 90) + 12 ? 0.7 : 0, 0.7, Math.min(dt, 9)); const see = this.open;
    // sheets of sand and snow come after the wall: first it stands far off, then it comes nearer, then you are inside
    w.gale = (w.gale || 0) + ((T.gale || 0) - (w.gale || 0)) * e(pin ? 0.35 : T.gale ? 0.03 : 0.06); G.uGale.value = w.gale * open * (1 - 0.6 * see);
    { const f = G.uFront.value, K = T.ceil > 0 || !(w.tower > 0.02); if (K) f.z = Math.atan2(Y.CRATER.x - G.uCam.value.x, Y.CRATER.z - G.uCam.value.z); else if (this.towerOf !== this.spell && T.tower) { this.towerOf = this.spell; f.z = this.windAng !== undefined ? Math.PI / 2 - this.windAng + (Math.random() - 0.5) * 1.6 : 0; } f.x = w.ceil * open; f.y = w.tower * open; f.w = lerp(lerp(1, 0.20, clamp(w.gale * 1.1)), 1, see);
      const m = G.uGlim.value, soft = g.settings?.v?.reducedMotion; if (!(this.glimT > 0)) { this.glimT = 1.6 + 5 * Math.random(); if (w.tower > 0.3 && w.bolt > 0.5) { m.x = f.z + (Math.random() - 0.5) * 1.3; m.y = 0.10 + 0.30 * Math.random(); this.glimS = 1; } } this.glimT -= dt; this.glimS = Math.max(0, (this.glimS || 0) - dt * 1.9); m.z = this.glimS * (soft ? 0.18 : 0.45 + 0.55 * Math.abs(Math.sin(this.glimS * 17))); }
    const B = G.uBank.value, b = T.bank, k3 = e(pin ? 0.5 : 0.07); if (b) { if (B.x < 0.02 || jump) { B.y = b[1]; B.z = b[2]; G.uBankC.value.set(b[3]); } else { B.y += (b[1] - B.y) * k3; G.uBankC.value.lerp(vcol.set(b[3]), k3); } } B.x += ((b ? b[0] : 0) * open * (1 - 0.6 * see) - B.x) * Math.max(k3, see * e(0.5)); B.w += Math.min(dt, 1) * (1.5 + 3.2 * w.wind);
    this.giftT = Math.max(0, (this.giftT || 0) - dt); this.gift = damp(this.gift || 0, this.giftT > 0 ? 1 : 0, 0.18, Math.min(dt, 9)); // now and then the sun comes out after the rain
    const W = G.uWall.value, q = T.wall; if (q) { if (W.x < 0.02 || jump) { W.y = q[1]; W.w = q[2]; W.z = Math.random() * 6.28; } } W.x += ((q ? q[0] : 0) * open - W.x) * k3; W.z += Math.min(dt, 1) * 0.004 * w.wind;
    G.uGust.value = w.gust; G.uHeat.value = w.heat * open * (1 - G.uNight.value) * smooth(0.12, 0.45, G.uTrueSun.value.y); const s = G.uTrueSun.value, day = smooth(0.0, 0.14, s.y) * (1 - G.uNight.value), v = vbow.set(-s.x, -Math.min(s.y, 0.34), -s.z).normalize(); G.uBow.value.set(v.x, v.y, v.z, Math.max(w.bow, this.gift || 0) * day * clamp(this.wetness * 1.6 + (this.gift || 0)) * (1 - w.dark * 0.8) * open); G.uHalo.value = w.halo * open * (1 - w.dark);
  }
  /** Eyes get used to the shade of a mountain: 0 = the land in view lies in the sun, 1 = all of it in the shadow of other land. Looked up a few times a second, changed slowly. */
  adapt(dt) {
    const c = G.uCam.value, L = G.uSunDir.value, H = this.land; if ((this.eyeT = (this.eyeT ?? 0) - dt) < 0) {
      this.eyeT = 0.3; let s = 0; if (G.uNight.value < 0.9 && L.y > 0.02) { const d = this.g.camera.getWorldDirection(v1), n = Math.hypot(d.x, d.z) || 1, up = d.y / n + 0.6; let m = 0; for (let i = 0; i < 6; i++) { const q = i * i * 6 + 5, x = c.x + d.x / n * q, z = c.z + d.z / n * q, y = H.height(x, z) + 1.5; if (i > 1 && y > c.y + q * up) break; /* above the picture */ m++; for (let t = 14; t < 900; t *= 1.5) if (H.height(x + L.x * t, z + L.z * t) > y + L.y * t) { s += 1; break; } } s /= m || 1; }
      this.eyeGoal = smooth(0.35, 1, s) * (1 - G.uNight.value) * (1 - this.air.cave); }
    this.eye = dt > 100 ? this.eyeGoal : damp(this.eye ?? 0, this.eyeGoal, 0.9, dt); return this.eye;
  }
  bolt(dt) { const w = this.wx, A = this.air; if (this.flashT > 0) { this.flashT -= dt; const t = this.flashT; A.flash = this.g.settings.v.reducedMotion ? 0.12 * smooth(0, 0.4, t) : t > 0.26 ? 1 : t > 0.2 ? 0.25 : smooth(0, 0.2, t) * 0.8; } else A.flash = 0; G.uFlash.value = A.flash * (1 - A.cave); if (w.bolt > 1 && Math.random() < w.bolt / 60 * dt) { const c = G.uCam.value, a = Math.random() * 6.28, d = 260 + Math.random() * 1500, x = c.x + Math.cos(a) * d, z = c.z + Math.sin(a) * d; this.flashT = 0.36; this.fall.strike(x, Math.max(0, this.heightAt(x, z)), z, c); this.g.bus.emit('thunder', { x, z, dist: d, delay: d / 340 }); } }
  update(dt) {
    const g = this.g, r = g.renderer, c = g.camera, p = g.player?.pos; G.uTime.value += dt; sea.time = G.uTime.value; const h0 = Math.floor(this.hour); this.hour += dt * RATE; if (this.hour >= 24) { this.hour -= 24; this.day++; } if (Math.floor(this.hour) !== h0) g.bus.emit('time', { hour: this.hour });
    const at = p || c.position, id = this.regionId(at.x, at.z, at.y); if (id !== this.region?.id) { this.regT = (this.regT || 0) + dt; if (this.regT > 1.2 || !this.region) { this.regT = 0; this.region = this.names[id]; g.bus.emit('region', { region: this.region }); if (!this.pinned) { if (this.spell && CAL[id]?.some((q) => q[0] === this.spell)) this.arrive = false; else { this.calendar.event = false; this.left = Math.max(5, 45 - (g.time - (this.turnedAt ?? -99))); this.arrive = true; } } } } else this.regT = 0;
    if (!this.pinned) { this.left -= dt; if (this.left < 0) { this.turnWeather(this.arrive); this.arrive = false; } }
    G.uCam.value.setFromMatrixPosition(c.matrixWorld); if (this.lastHour !== undefined && Math.abs(this.hour - this.lastHour) > 0.05 && Math.abs(this.hour - this.lastHour) < 23.9) this.snap = 1; this.lastHour = this.hour;
    if (this.snap) { this.snap--; if (!this.snap || this.snap === 1) this.settle(); }
    this.ambience(dt); this.bolt(dt); this.sky.hour = this.hour; this.sky.apply(this.air); this.land.flush(r); this.trace.update(r, g.time); this.sky.slices(r); c.getWorldDirection(v0); const f = p && p.distanceTo(c.position) < 60 ? p : v1.copy(c.position).addScaledVector(v0, 8); this.sky.follow(f); this.shade.update(dt, this, G.uCam.value, v0, f);
    if (p) { const wl = this.waterAt(p.x, p.z), wet = wl > p.y - 0.2 && wl < p.y + 2.2, sp = Math.hypot(g.player.vel?.x || 0, g.player.vel?.z || 0); G.uPlayer.value.set(p.x, wet ? wl : -999, p.z, wet ? clamp(0.25 + sp * 0.2) : 0); }
    this.vapour.update(dt, c.position); this.fall.update(dt, this.wx, this.wind, this.now().mote || LOOK[this.region?.id || 'empire'].motes, 1 - this.air.cave, g.settings.v.reducedMotion); if (this.pm && g.time > this.envAt && Math.abs(this.hour - this.envHour) > 0.12) this.makeEnv(); for (const k of ['places', 'flora']) this[k]?.update(dt);
    this.post.adapt(g.dt, g.quality.minDpr);
  }
  /** Last things before a picture is drawn, when the camera has its final place. */
  before(cam) {
    cam.updateMatrixWorld(); const c = G.uCam.value.setFromMatrixPosition(cam.matrixWorld); this.ground.update(cam); const cave = this.land.cave, m = 60; this.hollow.group.visible = c.x > cave.x - m && c.x < cave.x + cave.n * cave.cell + m && c.z > cave.z - m && c.z < cave.z + cave.n * cave.cell + m && c.y < 420; const deep = this.air.cave > 0.97 && this.land.height(c.x, c.z) > c.y + 20; this.ground.mesh.visible = true; this.ocean.visible = !deep; void deep;
    const o = this.probe(c.x, c.z, c.y), lv = o.kind === 'sea' || o.kind === 'swamp' ? waveY(c.x, c.z, -o.bed, this.land.ctrl(this.land.c2, 3, c.x, c.z)) : o.level, U = this.post.under, wet = c.y < lv && c.y > o.bed - 1; U.w = wet ? 1 : 0; if (wet) { const k = o.kind; if (k === 'swamp') U.setX(0.05).setY(0.06).setZ(0.02); else if (k === 'hot') U.setX(0.02).setY(0.30).setZ(0.33); else if (k === 'cloud') U.setX(0.5).setY(0.6).setZ(0.85); else if (k === 'sea') U.setX(0.012).setY(0.17).setZ(0.21); else U.setX(0.02).setY(0.13).setZ(0.12); } this.underwater = wet; G.uSub.value = wet ? 1 : 0;
    SHARED[8] = this.air.cave; SHARED[9] = G.uNight.value * (1 - 0.5 * this.air.cave);
  }
}
