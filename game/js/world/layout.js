// Where everything is in the world. Plain data, no three.js, so the map baker (tools/worldbake.mjs) and the game share it.
// Metres. x grows east, z grows south, centre (0, 0). The sea surface is y = 0.
//
// For the builders of plants and places:
//   REGIONS.<id>  { id, name, x, z, r, h, kind, site }   site = the flat ground of its city or landmark {x, z, r, h}
//   SITES[]       every big flat place (cities, landmarks)        {id, region, x, z, r, h, kind}
//   ARENAS.<cls>  one boss arena for each class, plus `halo`      {x, z, r, h, region}   (magic stands on a floating island)
//   SPOTS[]       small flat places for camps, shrines, ruins      {id, region, x, z, r, h, kind}
//   ROADS[]       {id, w, kind, pts:[[x, z], ..]} smooth points about 12 m apart, ready to walk along
//   RIVERS[]      {id, kind:'water|lava', pts:[[x, z], ..], widths:[m, ..], levels:[y, ..]}   levels is the height of the surface at each point
//   LAKES[]       {id, x, z, rx, rz, level, kind:'water|hot|salt|ice|lava'}   POOLS[] cloud pools on the floating islands
//   BRIDGES[]     where a road crosses a river: {id, x, z, yaw, len, w, h}   yaw = direction of the road, h = height of the deck
//   ISLES[]       floating islands: {id, x, z, r, y}   y = height of the grass on top
//   DAM, HALO, CRATER, SKYLIGHT, CAVE_MOUTHS   anchors for the big landmarks
// Heights h that are null here are filled in by World.init() from the finished land; world.heightAt(x, z) always has the truth.
export const WORLD = 8192, SEA = 0;
const U = WORLD / 80; // data/world.json places things on a grid from 0 to 80
/** Map position from data/world.json (0..80, east and south) to metres. Returns [x, z]. */
export const toWorld = (px, py) => [(px - 40) * U, (py - 40) * U];
/** Metres to 0..1 across the map picture. */
export const toMap = (x, z) => [x / WORLD + 0.5, z / WORLD + 0.5];
const at = (px, py, o) => { const [x, z] = toWorld(px, py); return { x: Math.round(x), z: Math.round(z), ...o }; };

const region = (id, name, px, py, r, h, kind, site) => ({ id, name, ...at(px, py, {}), r, h, kind, site: site && at(site[0], site[1], { r: site[2], h: site[3] }) });
// id, name, centre, radius, usual ground height, kind, site (centre, flat radius, height)
export const REGIONS = Object.fromEntries([
  region('halo', 'The Halo', 40, 39, 660, 90, 'land', [40, 39, 390, 90]),
  region('cinderhorn', 'Cinderhorn', 19, 21, 1150, 150, 'land', [24.6, 28.2, 120, 104]),
  region('frostmantle', 'Frostmantle', 39, 10, 1050, 330, 'land', [38, 13.4, 110, 238]),
  region('stormbreak', 'Stormbreak Cliffs', 63, 21, 950, 180, 'land', [61.6, 23.2, 110, 172]),
  region('empire', 'The Old Empire', 43, 25, 780, 66, 'land', [43, 25, 190, 66]),
  region('elderwood', 'Elderwood', 24, 37, 880, 90, 'land', [24, 37, 110, 88]),
  region('duskmoor', 'Duskmoor', 11, 45, 850, 60, 'land', [12, 45, 100, 60]),
  region('goldgrass', 'Goldgrass Plains', 54, 37, 900, 46, 'land', [54, 37.6, 115, 46]),
  region('cogspire', 'Cogspire', 68, 43, 820, 36, 'land', [68.6, 44.4, 240, 34]),
  region('bloomvale', 'Bloomvale', 39, 53, 880, 44, 'land', [39, 53.4, 115, 44]),
  region('mirefen', 'Mirefen', 22, 55, 800, 2, 'land', [22.6, 55, 80, 2.4]),
  region('sunscar', 'Sunscar Desert', 60, 56, 1020, 34, 'land', [59.4, 55, 115, 30]),
  region('lanternport', 'Lanternport', 43, 66, 660, 6, 'land', [43.4, 65.8, 240, 4.2]),
  region('coral', 'Coral Shallows', 20, 71, 1050, -5, 'sea', [21, 70.4, 72, 2.6]),
  region('deep', 'The Deep', 67, 72, 1050, -90, 'sea', [66.2, 70.6, 40, 13]),
  region('hollowdeep', 'Hollowdeep', 29, 24, 640, 210, 'under', [29.4, 24.6, 90, 46]),
  region('skyshards', 'The Skyshards', 70, 8, 900, 340, 'sky', [70, 7.4, 90, 340]),
].map((q) => [q.id, q]));
export const REGION_LIST = Object.values(REGIONS);
/** The region with this name or id. */
export const regionByName = (n) => REGIONS[n] || REGION_LIST.find((q) => q.name === n) || null;

/** The Halo: a round bowl on top of a plateau. The standing stone ring goes on `ringR`; four gates open north, east, south and west. */
export const HALO = { ...at(40, 39, {}), r: 390, h: 90, ringR: 470, rim: 560, gates: ['n', 'e', 's', 'w'].map((side, i) => ({ side, x: Math.round([0, 470, 0, -470][i]), z: Math.round(toWorld(0, 39)[1] + [-470, 0, 470, 0][i]), yaw: [Math.PI, Math.PI / 2, 0, -Math.PI / 2][i] })) };
/** Cinderhorn is a broken cone: the crater wall is open to the south, the lava lake shines through the gap. */
export const CRATER = { ...at(19, 20.4, {}), r: 240, rim: 335, top: 610, lava: 330, open: 1.35 };

export const ARENAS = {
  fire: at(19, 20.4, { r: 62, h: 338, region: 'cinderhorn' }),        // black glass island in the lava lake, a causeway leads south
  water: at(16.4, 72.6, { r: 58, h: 1.8, region: 'coral' }),          // sand ring of an atoll
  ice: at(42, 9.2, { r: 60, h: 332, region: 'frostmantle' }),           // frozen lake in a high bowl
  earth: at(65.4, 57.4, { r: 58, h: 30, region: 'sunscar' }),         // round end of a red canyon
  leaf: at(20.6, 33.6, { r: 52, h: 122, region: 'elderwood' }),       // deep glade
  magic: at(75.2, 11.4, { r: 60, h: 402, region: 'skyshards', isle: true }), // on a floating island
  sky: at(66.6, 16.4, { r: 54, h: 206, region: 'stormbreak' }),       // headland over the sea
  electric: at(72.9, 37.4, { r: 54, h: 112, region: 'cogspire' }),    // hill beside the great dam
  fairy: at(35.2, 55.8, { r: 52, h: 66, region: 'bloomvale' }),       // flower ring on a rise
  poison: at(19.2, 57.6, { r: 50, h: 2.2, region: 'mirefen' }),       // orchid pool
  dark: at(8.4, 46.6, { r: 54, h: 45, region: 'duskmoor' }),          // island in a black lake
  light: at(57.4, 33.2, { r: 52, h: 126, region: 'goldgrass' }),      // the hill that sees the first sun
  halo: { x: HALO.x, z: HALO.z, r: 390, h: 90, region: 'halo' },
};
export const SITES = REGION_LIST.filter((r) => r.site).map((r) => ({ id: r.id, region: r.id, ...r.site, kind: { halo: 'arena', hollowdeep: 'cave', skyshards: 'isle', coral: 'isle', deep: 'isle' }[r.id] || 'city' }));

const spot = (id, reg, kind, px, py, r, h = null) => ({ id, region: reg, kind, ...at(px, py, { r, h }) });
/** A place that was built a little away from its levelled ground, where the water or the edge really is. x, z, floor and r are the built place; bed keeps the levelled ground for the bake. */
const moved = (s, x, z, floor, r = s.r) => ({ ...s, x, z, floor, r, bed: { x: s.x, z: s.z, r: s.r } });
export const SPOTS = [
  spot('forge', 'cinderhorn', 'forge', 21.9, 25.6, 52, 142),
  spot('ashcamp', 'cinderhorn', 'camp', 14.6, 25.6, 22), spot('glasspoint', 'cinderhorn', 'shrine', 13.4, 15.4, 18), spot('geysers', 'cinderhorn', 'ruin', 24.6, 17.6, 26),
  spot('icecave', 'frostmantle', 'camp', 35.4, 9.4, 20), spot('highpass', 'frostmantle', 'shrine', 43.4, 14.8, 18), spot('northcape', 'frostmantle', 'ruin', 39.6, 5.4, 22),
  spot('thunderlook', 'stormbreak', 'shrine', 69.6, 21, 18), spot('fallscamp', 'stormbreak', 'camp', 60.4, 18.6, 20), spot('saltstair', 'stormbreak', 'ruin', 57.6, 25.2, 22),
  spot('library', 'empire', 'ruin', 44.6, 21.6, 46), spot('aqueduct', 'empire', 'ruin', 39.2, 22.4, 24), spot('kingsroad', 'empire', 'camp', 41.2, 29.4, 22),
  spot('mosscamp', 'elderwood', 'camp', 27.4, 34.4, 20), spot('rootgate', 'elderwood', 'shrine', 21.4, 40.4, 18), spot('fallengiant', 'elderwood', 'ruin', 27.6, 41, 22),
  spot('barrows', 'duskmoor', 'ruin', 13.8, 41.6, 26), spot('lantern', 'duskmoor', 'camp', 15, 47.8, 20), spot('westlight', 'duskmoor', 'shrine', 5.2, 43.6, 18),
  spot('windmill', 'goldgrass', 'camp', 53.4, 34.4, 24), spot('herders', 'goldgrass', 'camp', 57.2, 42.4, 22), spot('longstone', 'goldgrass', 'shrine', 49.8, 41.6, 18),
  spot('scrapyard', 'cogspire', 'ruin', 73.6, 45.6, 30), spot('pylons', 'cogspire', 'camp', 64, 39.6, 22), moved(spot('eastpier', 'cogspire', 'shrine', 75.6, 41.4, 18), 3645, 156, 49.2),
  spot('orchard', 'bloomvale', 'camp', 42.6, 49.6, 28), spot('petalshrine', 'bloomvale', 'shrine', 36.2, 50.2, 18), spot('beehill', 'bloomvale', 'ruin', 42.4, 57, 22),
  moved(spot('stilts', 'mirefen', 'camp', 24.8, 58.6, 20), -1528, 1940, 1.6), spot('orchids', 'mirefen', 'shrine', 18.6, 53.4, 18), moved(spot('sunkboat', 'mirefen', 'dock', 23.2, 61.6, 18), -1697, 2235, 1.6),
  spot('saltflat', 'sunscar', 'camp', 56.2, 57, 26), spot('redarch', 'sunscar', 'shrine', 67.8, 53, 18), spot('caravan', 'sunscar', 'ruin', 61.4, 62.2, 26),
  spot('hillgarden', 'lanternport', 'shrine', 39.4, 63.4, 20), moved(spot('longpier', 'lanternport', 'dock', 44.2, 70.4, 20), 490, 3113, 5, 40), spot('kiln', 'lanternport', 'camp', 46.2, 61.6, 22),
  spot('turtlebeach', 'coral', 'camp', 25.2, 73.4, 18), spot('wreck', 'coral', 'shrine', 13.6, 68.4, 16),
];

// ---- Smooth lines ------------------------------------------------------------------------
/** Points along a smooth curve through p, `step` metres apart. Extra numbers in each point are blended too. */
export function curve(p, step = 12) {
  const out = [], n = p.length, m = p[0].length, K = 24; let last = null, carry = 0;
  const get = (i, k) => (i < 0 ? 2 * p[0][k] - p[1][k] : i >= n ? 2 * p[n - 1][k] - p[n - 2][k] : p[i][k]);
  for (let i = 0; i < n - 1; i++) for (let s = 0; s < K; s++) {
    const t = s / K, q = []; for (let k = 0; k < m; k++) { const a = get(i - 1, k), b = get(i, k), c = get(i + 1, k), d = get(i + 2, k); q.push(k < 2 ? 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t) : b + (c - b) * t); }
    if (last) { let l = Math.hypot(q[0] - last[0], q[1] - last[1]); const from = last; let used = 0; while (carry + l - used >= step) { used += step - carry; carry = 0; const f = used / l; out.push(from.map((v, k) => v + (q[k] - v) * f)); } carry += l - used; } else out.push(q);
    last = q;
  }
  const end = p[n - 1].slice(), e = out[out.length - 1]; if (Math.hypot(e[0] - end[0], e[1] - end[1]) < step * 0.5 && out.length > 1) out[out.length - 1] = end; else out.push(end);
  return out;
}
const S = (id) => (REGIONS[id] ? [REGIONS[id].site.x, REGIONS[id].site.z] : ARENAS[id] ? [ARENAS[id].x, ARENAS[id].z] : (({ x, z }) => [x, z])(SPOTS.find((q) => q.id === id)));
const line = (...p) => p.map((q) => (typeof q === 'string' ? S(q) : q.length > 2 ? [...toWorld(q[0], q[1]), ...q.slice(2)] : toWorld(q[0], q[1])));
const G = Object.fromEntries(HALO.gates.map((g) => [g.side, [g.x / U + 40, g.z / U + 40]]));
const inHalo = (s) => [40 + (G[s][0] - 40) * 0.8, 39 + (G[s][1] - 39) * 0.8];

const road = (id, w, kind, ...p) => ({ id, w, kind, key: line(...p), pts: curve(line(...p)) });
export const ROADS = [
  road('sunrise', 6, 'dirt', 'goldgrass', [51.4, 38], [48.4, 38.9], G.e, inHalo('e')),
  road('kings', 7, 'paved', inHalo('n'), G.n, [40.3, 31.6], [41.8, 28.2], 'empire'),
  road('greenway', 5, 'dirt', inHalo('w'), G.w, [32, 39.6], [28.6, 38.6], 'elderwood'),
  road('petal', 6, 'dirt', inHalo('s'), G.s, [40, 47], [39.2, 50.4], 'bloomvale'),
  road('harbour', 7, 'paved', 'bloomvale', [40.4, 57], [41.6, 60.6], 'lanternport'),
  road('wire', 7, 'paved', 'goldgrass', [57.6, 39], [61.4, 40.6], [64.8, 42.6], 'cogspire'),
  road('cliff', 5, 'dirt', 'goldgrass', [55.2, 34], [56.4, 30.4], [58.2, 27.2], 'stormbreak'),
  road('caravans', 6, 'sand', 'goldgrass', [55, 42], [56, 46.4], [57.4, 51], 'sunscar'),
  road('brass', 6, 'dirt', 'cogspire', [67, 48.6], [64.8, 50.4], [62.4, 51.1], [60.2, 51.6], [59.2, 52.9], 'sunscar'),
  road('bay', 5, 'dirt', 'sunscar', [57.2, 56.4], [54.8, 56.8], [52, 59], [48.8, 60.6], [46.2, 62.4], 'lanternport'),
  road('hedge', 5, 'dirt', 'bloomvale', [35.8, 54], [32, 54.8], [27.6, 55.4], 'mirefen'),
  road('causeway', 4, 'board', 'mirefen', [19.8, 52.4], [17, 49.8], [14.4, 47], 'duskmoor'),
  road('dusk', 4, 'dirt', 'elderwood', [20.6, 39.2], [17.4, 41.8], [14.6, 44], 'duskmoor'),
  road('ember', 5, 'dirt', 'elderwood', [24.4, 33.2], [23.6, 30.4], 'cinderhorn'),
  road('forge', 5, 'ash', 'cinderhorn', 'forge', [20.2, 26.3], [18.7, 25.8], [20.4, 24.9], [18.9, 24.1], [20, 23.3], [19.4, 22.5], [19.1, 21.6], 'fire'),
  road('hollowwest', 4, 'dirt', 'cinderhorn', [26.2, 26.9], [27.2, 26.2], [28, 25.6], 'hollowdeep'),
  road('holloweast', 4, 'dirt', 'empire', [39.6, 26.2], [36.4, 26.6], [33.8, 26], [31.8, 25.2], 'hollowdeep'),
  road('frost', 5, 'snow', 'empire', [42, 21.4], [40.6, 18.6], [38.6, 16.4], 'frostmantle'),
  road('mirror', 4, 'snow', 'frostmantle', [39.6, 13.2], [41.2, 13], [43, 12.4], [43.6, 11.2], [42.6, 10.4], 'ice'),
  road('headland', 4, 'dirt', 'stormbreak', [63.4, 21.4], [64.6, 19.4], 'sky'),
  road('northcoast', 4, 'dirt', 'empire', [47.6, 26.6], [52, 28.4], [55, 28.4], [57.4, 26.6], 'stormbreak'),
  road('dam', 6, 'paved', 'cogspire', [70, 41.4], [71.6, 39.4], 'electric'),
  road('canyon', 5, 'sand', 'sunscar', [62, 57], 'earth'),
  road('hush', 4, 'dirt', 'elderwood', [22.4, 35.2], 'leaf'),
  road('stones', 4, 'dirt', 'duskmoor', [10.2, 46.2], 'dark'),
  road('orchid', 3.5, 'board', 'mirefen', [20.8, 56.4], 'poison'),
  road('dance', 4, 'dirt', 'bloomvale', [37, 54.8], 'fairy'),
  road('firstlight', 4, 'dirt', 'goldgrass', [55.6, 35.6], [57.4, 35.8], [59, 34.4], [58.8, 32.6], [57.8, 32], 'light'),
  road('ferry', 4, 'board', 'mirefen', [23.4, 58], [23.2, 61.6]),
];
// Rivers. Each key point is [map x, map y, width of the water, height of the water]. They run downhill and bend a little on their own.
const river = (id, kind, ...p) => {
  const key = line(...p), c = curve(key, 10), n = c.length, seed = [...id].reduce((a, q) => a * 31 + q.charCodeAt(0), 7) % 97, amp = kind === 'lava' ? 0.5 : 1;
  const pts = c.map((q, i) => { const a = c[Math.max(0, i - 1)], b = c[Math.min(n - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, d = i * 10, e = Math.min(1, i / 9, (n - 1 - i) / 9), A = Math.min(34, 9 + q[2] * 1.3) * amp * e, o = A * (Math.sin(d / 71 + seed) + 0.55 * Math.sin(d / 37 + seed * 2.3)); return [q[0] - (b[1] - a[1]) / l * o, q[1] + (b[0] - a[0]) / l * o]; });
  const levels = c.map((q) => q[3]); for (let i = 1; i < n; i++) levels[i] = Math.min(levels[i], levels[i - 1]);
  return { id, kind, key, pts, widths: c.map((q) => q[2]), w: Math.max(...p.map((q) => q[2])), levels };
};
export const RIVERS = [
  river('silverrun', 'water', [36.6, 14.8, 7, 226], [36.8, 17.8, 10, 160], [36.4, 21, 12, 104], [35.4, 24.8, 14, 70], [34.8, 28.2, 16, 62], [34.8, 30, 16, 62], [33.6, 32.6, 18, 55], [32, 35.8, 20, 49], [32.6, 39.8, 22, 43], [31, 44.4, 24, 35], [30.6, 48, 26, 27], [28.4, 53, 28, 12], [27.4, 57.4, 32, 3], [27.6, 60.4, 40, 0], [27.6, 62.6, 54, 0]),
  river('longwater', 'water', [42.6, 13.8, 7, 236], [44.2, 17.6, 10, 134], [46, 21.6, 13, 80], [47.6, 26.4, 16, 60], [46.8, 31.4, 18, 52], [47.6, 36.6, 20, 44], [47, 42, 22, 37], [47.8, 47, 24, 31], [45.6, 52.6, 26, 22], [47, 57.4, 30, 11], [47.4, 61.6, 38, 2], [48.8, 64.4, 50, 0], [49.6, 67, 64, 0]),
  river('thunder', 'water', [64.2, 23.2, 8, 198], [65.2, 25.4, 12, 158], [66.4, 28.4, 14, 118], [67.6, 32, 18, 96], [68.6, 34.4, 22, 92], [69.2, 36, 22, 92]),
  river('tailrace', 'water', [70.2, 39.4, 20, 26], [72, 41.4, 22, 15], [74.4, 42.8, 26, 4], [76.4, 43.4, 34, 0], [78.4, 43.6, 44, 0]),
  river('northfall', 'water', [62.6, 20, 6, 168], [61.8, 17.4, 9, 146], [62, 15.4, 11, 138], [62.1, 14.4, 12, 126], [62.2, 13.9, 14, 0], [62.2, 12.9, 18, 0]),
  river('eastfall', 'water', [66.4, 22, 6, 186], [68.6, 23, 9, 150], [71, 23.2, 11, 128], [72.4, 23.4, 12, 112], [72.9, 23.5, 14, 0], [73.8, 23.6, 18, 0]),
  river('mossbrook', 'water', [23, 31.4, 4, 90], [25.6, 33.2, 6, 72], [26.4, 36.4, 8, 62], [28.2, 39.8, 9, 52], [29.6, 42.4, 10, 42], [31.2, 44.2, 12, 35]),
  river('blackbeck', 'water', [20.2, 39.6, 4, 76], [18, 42.6, 6, 50], [16.6, 45.4, 8, 32], [15.6, 49, 10, 10], [14.6, 51.2, 16, 0], [13.6, 53, 24, 0]),
  river('redwater', 'water', [56.8, 39.8, 5, 42], [59.8, 43.8, 8, 36], [62.4, 47.2, 10, 31], [64.8, 51.4, 12, 26], [67, 55, 13, 21], [67, 59, 14, 15], [65.8, 62.4, 18, 6], [65.2, 65.4, 24, 0], [65, 67, 34, 0]),
  river('firebreach', 'lava', [18.4, 22, 26, 330], [17.9, 23.6, 24, 296], [16.6, 25.8, 20, 158], [14.2, 27.6, 22, 58], [11.8, 28.8, 30, 14], [10, 29.4, 44, 0.6], [8.6, 29.6, 60, 0]),
  river('firewest', 'lava', [14.4, 19.8, 7, 236], [13.4, 19.2, 12, 176], [11.4, 18.8, 15, 92], [9.2, 18.4, 22, 20], [7.6, 18.2, 34, 0]),
];
const lake = (id, px, py, rx, rz, level, kind = 'water') => ({ id, ...at(px, py, {}), rx, rz, level, kind });
export const LAKES = [ // kind: water, hot (steaming springs), salt, ice (frozen hard, you walk on it), lava
  lake('mirrormere', 34.8, 29.2, 170, 210, 62), lake('reservoir', 69.2, 36, 270, 200, 92), lake('blacktarn', 8.4, 46.6, 190, 165, 41), lake('moorpool', 13.2, 49.2, 96, 66, 30), lake('sleepwater', 9.8, 41.4, 110, 78, 47),
  lake('frostpool', 36.6, 14.4, 100, 80, 230, 'hot'), lake('mirrorice', 42, 9.2, 150, 130, 330.6, 'ice'), lake('glasstarn', 45, 12.4, 110, 84, 300), lake('stormtarn', 64.2, 23.2, 92, 70, 198),
  lake('kilnwater', 22.2, 29, 100, 66, 92, 'hot'), lake('geyserpool', 25.6, 19.2, 92, 74, 120, 'hot'), lake('glasspool', 14.4, 13.6, 84, 66, 110, 'hot'),
  lake('oasis', 60.9, 53.5, 118, 84, 26.5), lake('smalloasis', 57.2, 60.6, 52, 40, 15), lake('rosewater', 54.6, 59.3, 150, 96, 13.4, 'salt'), lake('sunmere', 51.4, 36, 128, 92, 43),
  lake('lilypond', 42.8, 52.4, 122, 86, 36), lake('swanpond', 36.8, 57.6, 80, 100, 34), lake('elderpool', 25.4, 39.4, 104, 80, 68), lake('kingspool', 40.4, 24, 92, 62, 62),
  lake('crater', 19, 20.4, 246, 246, 330, 'lava'), lake('skylight', 29.8, 22.4, 48, 40, 40.2),
];
/** Pools of soft cloud water on the floating islands: a bowl `depth` deep in the grass, the surface is at `level`. World draws the water, the island needs the bowl. */
export const POOLS = [['heartpool', 71.2, 6.2, 74, 339.2, 7, 'heartisle'], ['starpool', 76.1, 12.3, 40, 401.2, 5, 'starisle'], ['mosspool', 63.7, 9.1, 46, 299.2, 6, 'mossisle'], ['northpool', 74.8, 3.3, 34, 371.2, 5, 'northisle']].map(([id, px, py, r, level, depth, isle]) => ({ id, ...at(px, py, {}), rx: r, rz: r, level, depth, isle, kind: 'cloud' }));
/** Canals of Lanternport: sea water (level 0) cut 3 m deep through the flat city ground (4.2 m). Build quays and bridges over them. */
export const CANALS = [
  { id: 'grand', w: 18, pts: [[-190, 40], [-60, 22], [60, 34], [330, 30]].map(([x, z]) => [348 + x, 2642 + z]) },
  { id: 'lantern', w: 13, pts: [[-70, -170], [-62, -60], [-60, 22], [-74, 120], [-40, 215]].map(([x, z]) => [348 + x, 2642 + z]) },
  { id: 'theatre', w: 13, pts: [[110, -175], [104, -70], [112, 34]].map(([x, z]) => [348 + x, 2642 + z]) },
];
/** The dam across the Thunder river north of the city: the wall runs across `yaw`, water on the north side. */
export const DAM = { x: Math.round((69.9 - 40) * U), z: Math.round((38.3 - 40) * U), yaw: 0.18, len: 250, top: 97, foot: 38, water: 92 };
// Hollowdeep is a second land under the Hollow Range. `world.groundAt` knows both floors.
export const CAVE = { ...at(29, 24, {}), half: 720 };
export const CAVE_MOUTHS = [at(26.2, 26.9, { yaw: Math.PI * 0.62, h: 86, w: 34 }), at(34, 26.1, { yaw: -Math.PI * 0.6, h: 66, w: 40 }), at(28.4, 29.4, { yaw: Math.PI, h: 70, w: 30 })];
export const SKYLIGHT = at(29.8, 22.4, { r: 62 });

export const ISLES = [
  ['heartisle', 70, 7.4, 320, 340], ['starisle', 75.2, 11.4, 185, 402], ['mossisle', 64.2, 9.6, 165, 300], ['northisle', 74.6, 3.6, 135, 372], ['windisle', 66, 3.6, 115, 330], ['gateisle', 70.6, 13.6, 120, 288], ['farisle', 60.8, 5.6, 80, 268], ['eastisle', 78, 7.2, 82, 356],
  ['step1', 67.7, 15.4, 26, 222], ['step2', 68.6, 14.7, 24, 244], ['step3', 69.2, 14, 22, 264], ['step4', 70.4, 11.6, 30, 304], ['step5', 70.2, 10.9, 24, 322], ['step6', 73, 9.4, 34, 362], ['step7', 73.9, 10.2, 26, 384],
].map(([id, px, py, r, y]) => ({ id, ...at(px, py, {}), r, y }));

// Bridges: every place where a road crosses a river
export const BRIDGES = [];
for (const r of ROADS) for (const v of RIVERS) for (let i = 0; i < r.pts.length - 1; i++) for (let j = 0; j < v.pts.length - 1; j++) {
  const [ax, az] = r.pts[i], [bx, bz] = r.pts[i + 1], [cx, cz] = v.pts[j], [dx, dz] = v.pts[j + 1], ex = bx - ax, ez = bz - az, fx = dx - cx, fz = dz - cz, d = ex * fz - ez * fx; if (Math.abs(d) < 1e-6) continue;
  const t = ((cx - ax) * fz - (cz - az) * fx) / d, s = ((cx - ax) * ez - (cz - az) * ex) / d; if (t < 0 || t >= 1 || s < 0 || s >= 1) continue;
  const cross = Math.abs(d) / (Math.hypot(ex, ez) * Math.hypot(fx, fz)), w = v.widths[j]; BRIDGES.push({ id: `${r.id}-${v.id}`, road: r.id, river: v.id, x: ax + ex * t, z: az + ez * t, yaw: Math.atan2(ex, ez), len: Math.round((w + 16) / Math.max(cross, 0.5)), w: r.w + 1, h: null, at: j });
}

// Room for giants: STAGES[] {id, region, x, z, r, kind, open}. Natural stages with a view, never built on, 140 m or more from a road.
//   r = metres of free, almost level ground (or deep water) round the middle; open = yaw towards the view, where the rim is lowest.
//   kind: bowl = grass or snow floor with a rising rim behind, terrace = level shelf that falls away in front, canyon = stepped rock walls with a way in at both ends, bay = 12 to 20 m of water.
//   Heights come from land.height(x, z). The shapes are made in tools/sculpt.mjs (`--find-stages` looks for more).
const TO = { halo: [0, -102], crater: [CRATER.x, CRATER.z], frost: [200, -3200], sky: [2600, -3200], coral: [-2000, 3000], sea: null };
const stage = (region, n, kind, x, z, r, to) => ({ id: `${region}_stage${n}`, region, kind, x, z, r, open: Array.isArray(TO[to]) ? Math.atan2(TO[to][0] - x, TO[to][1] - z) : to });
export const STAGES = [
  stage('goldgrass', 1, 'bowl', 1948, -308, 88, 'halo'), stage('goldgrass', 2, 'terrace', 1012, -1052, 84, 'halo'), stage('goldgrass', 3, 'bowl', 868, 76, 80, 'halo'),
  stage('bloomvale', 1, 'bowl', -188, 676, 84, 'halo'), stage('bloomvale', 2, 'bowl', 172, 1540, 86, 0.2), stage('bloomvale', 3, 'terrace', -764, 1708, 84, 'coral'),
  stage('frostmantle', 1, 'bowl', 4, -2540, 86, 'halo'), stage('frostmantle', 2, 'bay', 1180, -3236, 80, 1.8), stage('frostmantle', 3, 'bay', -1388, -3620, 80, -2.6),
  stage('cinderhorn', 1, 'canyon', -2036, -1172, 86, 'crater'), stage('cinderhorn', 2, 'bay', -3308, -1076, 80, -1.6), stage('cinderhorn', 3, 'bay', -3500, -1532, 80, -1.6),
  stage('stormbreak', 1, 'terrace', 2404, -2300, 86, 'sky'), stage('stormbreak', 2, 'bowl', 2884, -2588, 86, 'sky'), stage('stormbreak', 3, 'bay', 1852, -2516, 80, 3.1),
  stage('empire', 1, 'bowl', 940, -1532, 86, 'halo'), stage('empire', 2, 'terrace', -164, -1580, 84, 'halo'), stage('empire', 3, 'bowl', 220, -836, 82, 'halo'),
  stage('elderwood', 1, 'bowl', -1412, -764, 84, 'halo'), stage('elderwood', 2, 'terrace', -1988, -380, 84, 'crater'), stage('elderwood', 3, 'bowl', -1844, 220, 84, 'halo'),
  stage('duskmoor', 1, 'bowl', -2924, 796, 86, -1.2), stage('duskmoor', 2, 'bowl', -2492, 100, 84, 'halo'), stage('duskmoor', 3, 'terrace', -3332, 940, 84, -1.6),
  stage('cogspire', 1, 'canyon', 2980, 868, 84, 1.4), stage('cogspire', 2, 'bowl', 2284, -116, 86, 'halo'), stage('cogspire', 3, 'terrace', 3460, -44, 84, 1.5),
  stage('mirefen', 1, 'bay', -2636, 1372, 80, -1.6), stage('mirefen', 2, 'bay', -2612, 2068, 80, -1.4), stage('mirefen', 3, 'bowl', -1172, 820, 80, 'halo'),
  stage('sunscar', 1, 'canyon', 1540, 1516, 88, 'halo'), stage('sunscar', 2, 'bowl', 2236, 1948, 86, 0.4), stage('sunscar', 3, 'canyon', 2236, 964, 84, 'halo'),
  stage('lanternport', 1, 'bowl', 364, 2116, 84, 0), stage('lanternport', 2, 'bay', 892, 2692, 80, 0.4), stage('lanternport', 3, 'terrace', -44, 2788, 84, 0),
  stage('coral', 1, 'bay', -2852, 3868, 80, 0), stage('coral', 2, 'bay', -860, 2548, 80, 'coral'), stage('coral', 3, 'bay', -3212, 2860, 80, 'coral'),
  stage('hollowdeep', 1, 'canyon', -1340, -1628, 80, 'crater'), stage('hollowdeep', 2, 'bowl', -764, -1652, 84, 'halo'),
  stage('halo', 1, 'bowl', -692, 244, 84, 'halo'), stage('halo', 2, 'bowl', -332, -788, 84, 'halo'), stage('deep', 1, 'bay', 3532, 2620, 88, 0.6), stage('skyshards', 1, 'bay', 3628, -2204, 80, 'sky'),
];
