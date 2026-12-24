// The weather calendar: every land has its own spells of weather, and they all come up. Plain data and one small chooser, no three.js.
//   SPELL[name] = { kind, ... }   kind = the plain word the rest of the game asks for (world.weather: rain, storm, snow ..), the rest changes WEATHER[kind] (regions.js).
//   CAL[land]   = [[spell, share, from hour, to hour], ..]   the first one is the sign of the land; share = how often in one round; hours only if it belongs to a time of day.
// Extras of a spell, all optional: fall and rate = what comes down (weather.js), veil = [colour, thickness] thin air to the horizon, white = snow that lies, film = [colour, how much, 0 dust | 1 petals | 2 grains] what lies on land and leaves,
//   bank = [how much, height in metres, size in metres, colour] banks of fog that drift by, wall = [how much, 1 = streaks 0 = billows, height in metres] curtains of rain or sand far off, bow = rainbow, halo = ring round the sun or moon,
//   heat = shimmering air, ceil = ceiling of rolling ash lit from below, tower = a towering storm cloud with light inside, gale = sheets of sand or snow that fly past, gift = how often the sun comes out with a rainbow after this rain,
//   beam = light you can see in the air, gust = waves of wind in the grass, hue = [colour, how much] tint of light and air, vale = more mist in the valleys, mote = other small things in the air, secs = [shortest, longest].
export const SPELL = {
  // Cinderhorn
  ashfall: { kind: 'ash', fall: 'ash', rate: 0.9, cover: 0.34, dark: 0.3, fog: 1.25, wind: 0.8, ceil: 0.9, veil: ['#3e3436', 0.0010], film: ['#8f8785', 0.75, 0] },
  emberrain: { kind: 'embers', fall: 'emberfall', rate: 1, cover: 0.36, dark: 0.36, fog: 1.1, wind: 1.9, ceil: 1, film: ['#4c4244', 0.35, 0] },
  redsky: { kind: 'cloudy', cover: 0.24, dark: 0.1, fog: 1.2, wind: 1.1, ceil: 0.45, hue: ['#ff4a2a', 0.4], beam: 1.2, mote: 'ember' },
  drystorm: { kind: 'ash', fall: 'ash', rate: 0.6, cover: 0.5, dark: 0.45, fog: 1.4, wind: 2.6, bolt: 8, ceil: 0.75, tower: 0.9, veil: ['#4a3a38', 0.0012], wall: [0.55, 0, 260], film: ['#8d8480', 0.5, 0] },
  // Frostmantle
  diamonddust: { kind: 'clear', fall: 'diamond', rate: 0.6, cover: -0.2, dark: 0, fog: 0.9, wind: 0.4, halo: 1, white: 0.35, mote: 'none' },
  lightsnow: { kind: 'snow', fall: 'flake', rate: 0.5, cover: 0.3, dark: 0.1, fog: 1.4, wind: 0.8, veil: ['#dbe5ef', 0.0012], white: 0.7 },
  bigflakes: { kind: 'snow', fall: 'bigflake', rate: 1, cover: 0.5, dark: 0.2, fog: 1.8, wind: 0.35, veil: ['#e2eaf2', 0.0032], white: 1 },
  whiteout: { kind: 'blizzard', fall: 'blizz', rate: 1, cover: 0.55, dark: 0.3, fog: 2.2, wind: 3.6, gale: 0.9, veil: ['#d3dfec', 0.0145], white: 1, bank: [0.35, 9, 60, '#eef4fa'], gust: 0.6, secs: [70, 120] },
  // Stormbreak
  rainwalls: { kind: 'rain', fall: 'rain', rate: 0.55, cover: 0.4, dark: 0.34, bolt: 1.2, tower: 0.9, fog: 1.5, wet: 1, wind: 2.2, veil: ['#93a2ad', 0.0007], wall: [1, 1, 620] },
  thunder: { kind: 'storm', fall: 'rain', rate: 1, cover: 0.58, dark: 0.62, tower: 1, fog: 1.9, wet: 1, wind: 3, bolt: 12, veil: ['#71808c', 0.0014], wall: [0.7, 1, 620] },
  hail: { kind: 'storm', fall: 'hail', rate: 0.8, cover: 0.55, dark: 0.5, tower: 1, fog: 1.5, wet: 0.5, wind: 2.2, bolt: 3, veil: ['#8d9aa8', 0.0012], film: ['#eef6fc', 0.75, 2], secs: [70, 120] },
  scud: { kind: 'cloudy', cover: 0.3, dark: 0.12, fog: 1.2, wet: 0, wind: 2.6, bank: [0.8, 46, 150, '#d6e2ea'], gust: 0.9 },
  // Sunscar
  heat: { kind: 'clear', cover: -0.1, dark: 0, fog: 1.1, wind: 0.5, heat: 1 },
  sandstorm: { kind: 'sandstorm', fall: 'sand', rate: 1, cover: 0.1, dark: 0.14, fog: 1.8, wind: 4, gale: 1, veil: ['#d29a5c', 0.0105], wall: [1, 0, 230], film: ['#e8bd84', 0.9, 0], hue: ['#ffb060', 0.2], secs: [90, 160] },
  sandsnakes: { kind: 'clear', fall: 'sandlow', rate: 0.6, cover: 0, dark: 0, fog: 1.3, wind: 2.5, bank: [0.75, 2.4, 34, '#eec48c'], film: ['#e8bd84', 0.4, 0], heat: 0.3 },
  desertrain: { kind: 'rain', fall: 'bigdrop', rate: 0.6, cover: 0.34, dark: 0.16, fog: 1.2, wet: 1, wind: 1.2, veil: ['#9db0bc', 0.0003], wall: [0.7, 1, 700], bow: 1, secs: [80, 130] },
  // Elderwood
  lightshafts: { kind: 'clear', cover: 0.02, dark: 0, fog: 1.35, wind: 0.5, beam: 2.4, vale: 0.6 },
  spores: { kind: 'clear', fall: 'spore', rate: 0.75, cover: 0.06, dark: 0.04, fog: 1.3, wind: 0.5, beam: 0.8, hue: ['#c8ff9a', 0.25] },
  leafdrip: { kind: 'rain', fall: 'drip', rate: 0.8, cover: 0.3, dark: 0.26, fog: 1.8, wet: 1, wind: 0.7, veil: ['#9ab8a4', 0.0012], beam: 0.6, vale: 0.8 },
  morningmist: { kind: 'mist', cover: 0.04, dark: 0.02, fog: 1.9, wet: 0.15, wind: 0.4, beam: 1.4, vale: 1.4, bank: [0.45, 4, 80, '#f0ecd8'] },
  leaffall: { kind: 'cloudy', fall: 'leaf', rate: 0.55, cover: 0.12, dark: 0.05, fog: 1.1, wind: 1.9, film: ['#b07a34', 0.45, 1], gust: 0.4 },
  // Goldgrass
  windwaves: { kind: 'clear', fall: 'fluff', rate: 0.4, cover: 0.1, dark: 0, fog: 1, wind: 2.6, gust: 1 },
  summerrain: { kind: 'rain', fall: 'bigdrop', rate: 0.75, cover: 0.3, dark: 0.18, fog: 1.2, wet: 1, wind: 1.3, veil: ['#9db0bc', 0.0003], wall: [0.75, 1, 700], gift: 0.25, secs: [90, 150] },
  cloudshadows: { kind: 'cloudy', cover: 0.24, dark: 0.04, fog: 1, wind: 1.9, gust: 0.5 },
  farthunder: { kind: 'cloudy', cover: 0.4, dark: 0.36, tower: 0.95, fog: 1.3, wind: 2.2, bolt: 5, veil: ['#9db0bc', 0.0003], wall: [0.9, 1, 700], gust: 0.8, hue: ['#ffd070', 0.3] },
  // Mirefen
  groundfog: { kind: 'mist', cover: 0.05, dark: 0.04, fog: 1.8, wet: 0.2, wind: 0.3, bank: [1.1, 3.2, 70, '#dfe8c0'], vale: 1 },
  warmrain: { kind: 'rain', fall: 'warmdrop', rate: 0.9, cover: 0.36, dark: 0.28, fog: 1.9, wet: 1, wind: 0.5, veil: ['#a8b488', 0.0016], bank: [0.4, 2.2, 46, '#dbe6bc'], hue: ['#e8f0a0', 0.3] },
  willolights: { kind: 'mist', fall: 'willo', rate: 0.5, cover: 0, dark: 0.06, fog: 1.6, wind: 0.3, bank: [0.6, 2.6, 60, '#c6dcae'], mote: 'firefly' },
  // Duskmoor
  fogbanks: { kind: 'mist', cover: 0.16, dark: 0.1, fog: 1.7, wet: 0.2, wind: 0.7, bank: [1.25, 9, 95, '#cfc8e2'], vale: 0.8 },
  drizzle: { kind: 'rain', fall: 'drizzle', rate: 1, cover: 0.4, dark: 0.3, fog: 1.8, wet: 0.9, wind: 0.9, veil: ['#a9a4bc', 0.0034] },
  moonring: { kind: 'clear', cover: -0.1, dark: 0, fog: 1.2, wind: 0.5, halo: 1, vale: 1.2, bank: [0.45, 2.4, 80, '#c4c0e4'] },
  // Coral coast and the open sea
  seaspray: { kind: 'cloudy', fall: 'spray', rate: 0.7, cover: 0.1, dark: 0, fog: 1.3, wet: 0.45, wind: 2.8, veil: ['#e2f4f4', 0.0012] },
  squall: { kind: 'storm', fall: 'squallrain', rate: 1, cover: 0.5, dark: 0.45, tower: 1, fog: 1.7, wet: 1, wind: 3.4, bolt: 3, veil: ['#7f98a4', 0.0024], wall: [1, 1, 560], secs: [60, 100] },
  searain: { kind: 'rain', fall: 'warmdrop', rate: 0.6, cover: 0.2, dark: 0.08, fog: 1.1, wet: 1, wind: 1, veil: ['#9db0bc', 0.0003], wall: [0.6, 1, 700], gift: 0.25, secs: [80, 130] },
  seafog: { kind: 'mist', cover: 0.1, dark: 0.08, fog: 1.8, wet: 0.2, wind: 0.8, bank: [1, 16, 130, '#dfe9ec'] },
  // Bloomvale
  petalstorm: { kind: 'petals', fall: 'petal', rate: 1, cover: 0.05, dark: 0, fog: 1, wind: 2.7, film: ['#f8a8c8', 0.85, 1], gust: 0.6, mote: 'none' },
  sunshower: { kind: 'rain', fall: 'sundrop', rate: 0.7, cover: 0.12, dark: 0.04, fog: 1.1, wet: 1, wind: 0.8, gift: 0.35, beam: 0.8, secs: [90, 150] },
  goldair: { kind: 'clear', fall: 'pollen', rate: 0.6, cover: 0, dark: 0, fog: 1.25, wind: 0.6, beam: 1.4, hue: ['#ffe28a', 0.35] },
  // Skyshards
  cloudpass: { kind: 'mist', cover: 0.12, dark: 0, fog: 1.3, wind: 1.7, bank: [1.3, 400, 120, '#ffffff'] },
  lightfall: { kind: 'clear', fall: 'light', rate: 0.6, cover: 0.05, dark: 0.12, fog: 1, wind: 0.4, hue: ['#d8c0ff', 0.4], mote: 'none' },
  runewind: { kind: 'cloudy', fall: 'fluff', rate: 0.35, cover: 0.2, dark: 0, fog: 1, wind: 2.4, gust: 0.9, halo: 0.7 },
  // Old Empire and Lanternport
  springrain: { kind: 'rain', fall: 'rain', rate: 0.5, cover: 0.3, dark: 0.18, fog: 1.4, wet: 1, wind: 1, veil: ['#b4bcb4', 0.0009], gift: 0.25 },
  lanternsparks: { kind: 'clear', fall: 'lantern', rate: 0.55, cover: 0, dark: 0, fog: 1.1, wind: 0.6, vale: 0.4, mote: 'none' },
  blossomair: { kind: 'petals', fall: 'whitepetal', rate: 0.45, cover: 0.05, dark: 0, fog: 1, wind: 1.3, film: ['#fff0e8', 0.4, 1] },
  // Cogspire
  staticrain: { kind: 'storm', fall: 'rain', rate: 0.8, cover: 0.5, dark: 0.45, tower: 0.8, fog: 1.7, wet: 1, wind: 2, bolt: 16, veil: ['#80789c', 0.0014], hue: ['#c8a0ff', 0.4] },
  coalhaze: { kind: 'mist', cover: 0.25, dark: 0.14, fog: 2.2, wind: 0.6, veil: ['#c49a78', 0.0020], hue: ['#ff9a50', 0.45], beam: 1 },
};
export const CAL = {
  cinderhorn: [['ashfall', 2], ['redsky', 1, 15, 21], ['emberrain', 2], ['drystorm', 1]],
  frostmantle: [['bigflakes', 1], ['diamonddust', 2, 6.5, 18], ['lightsnow', 2], ['whiteout', 1]],
  sunscar: [['heat', 2, 8, 18], ['sandstorm', 1], ['sandsnakes', 2], ['desertrain', 1]],
  stormbreak: [['rainwalls', 2], ['scud', 2], ['thunder', 2], ['hail', 1]],
  elderwood: [['lightshafts', 2, 6, 19], ['leafdrip', 1], ['spores', 2], ['leaffall', 1], ['morningmist', 1, 3, 9]],
  goldgrass: [['windwaves', 2], ['summerrain', 1], ['cloudshadows', 1], ['farthunder', 1]],
  mirefen: [['groundfog', 2], ['warmrain', 2], ['willolights', 2, 18.5, 6]],
  coral: [['seaspray', 2], ['squall', 1], ['searain', 1]],
  bloomvale: [['petalstorm', 2], ['sunshower', 1], ['goldair', 1]],
  duskmoor: [['fogbanks', 2], ['drizzle', 1], ['moonring', 1, 18, 7]],
  skyshards: [['cloudpass', 2], ['lightfall', 2], ['runewind', 1]],
  empire: [['springrain', 1], ['blossomair', 1, 6, 19], ['lanternsparks', 2, 16.5, 7], ['cloudshadows', 1], ['morningmist', 1, 3, 10]],
  lanternport: [['lanternsparks', 2, 16.5, 7], ['springrain', 1], ['seafog', 1], ['blossomair', 1, 6, 19]],
  cogspire: [['staticrain', 1], ['coalhaze', 2], ['cloudshadows', 1], ['drizzle', 1]],
  halo: [['goldair', 1], ['morningmist', 1, 3, 10], ['sunshower', 1], ['cloudshadows', 1]],
  deep: [['seafog', 1], ['squall', 2], ['seaspray', 1], ['thunder', 1]],
  hollowdeep: [['fogbanks', 1], ['spores', 1], ['springrain', 1]],
};
const within = (h, a, b) => a === undefined || (a < b ? h >= a && h < b : h >= a || h < b);
/** Chooses the next weather of a land. Special weather and quiet hours take turns, and in one round every spell of the land comes up as often as its share says. bags = memory (one object, kept by the world). */
export class Calendar {
  constructor(random = Math.random) { this.random = random; this.bags = {}; this.first = {}; this.event = false; }
  /** { name, secs }. arrive = the player has just come into this land: then its own weather begins at once. */
  next(land, hour, arrive) {
    const L = CAL[land] || CAL.empire, r = this.random; if (this.event && !arrive) { this.event = false; return { name: r() < 0.3 ? 'cloudy' : 'clear', secs: 60 + 80 * r() }; }
    let bag = this.bags[land]; const fits = (q) => within(hour, q[2], q[3]); if (!bag || !bag.some(fits)) { bag = this.bags[land] = []; for (const q of L) for (let i = 0; i < q[1]; i++) bag.push(q); }
    const now = bag.filter(fits); if (!now.length) return { name: 'clear', secs: 90 }; let q = now[Math.floor(r() * now.length)]; if (!this.first[land]) { this.first[land] = true; q = now[0]; } else if (now.length > 1 && q[0] === this.last) q = now.find((p) => p[0] !== this.last) || q;
    bag.splice(bag.indexOf(q), 1); this.last = q[0]; this.event = true; const [a, b] = SPELL[q[0]].secs || [120, 210]; return { name: q[0], secs: a + (b - a) * r() };
  }
}
