// How each region looks and feels: ground colours and textures, light, air, weather. Positions are in layout.js.
// Ground texture layers, painted by terrain.js
export const L = { grass: 0, straw: 1, litter: 2, soil: 3, gravel: 4, rock: 5, strata: 6, sand: 7, snow: 8, basalt: 9, cracked: 10, cobble: 11, ash: 12, moss: 13, slab: 14, mud: 15 };
const g = (hex, layer) => [hex, layer];
// a = main ground, b = second ground in patches, rock = steep faces, path = roads, sand = shore, flower = colours of far flower fields,
// steep = slope where rock begins, band = strength of rock layers, canopy = colour of far tree tops.
// green = how much grows here (grass on ledges, in the middle of the road, lush hollows), cliff = [thickness of a bed of rock in metres, strength of ledges, wet shine, cracks]
// air: fog = thickness of the haze, low = how much of it lies in the valleys, tint = colour of the haze, sun and amb = colour of the light, cover = usual clouds, sat = colour strength, gain = film tint
// weather: chances of each kind. motes = small things in the air.
export const LOOK = {
  halo: { a: g('#a9a55c', L.straw), b: g('#cbb98e', L.slab), rock: g('#c9b78e', L.rock), path: g('#d9c79c', L.cobble), sand: '#e2d0a2', flower: ['#f3dc84', '#fff3cf'], steep: 0.30, band: 0.35, green: 0.7, far: ['#cdb564', 0.55], cliff: [6, 0.7, 0, 0.6], canopy: '#6d8a45',
    air: { fog: 0.8, low: 0.8, tint: '#fff0d2', sun: '#fff3dc', amb: '#f4f0ff', cover: 0.30, sat: 1.06, gain: '#fffaf0' }, weather: { clear: 6, cloudy: 2, mist: 1 }, motes: 'gold' },
  cinderhorn: { a: g('#7b6a61', L.ash), b: g('#51474b', L.basalt), rock: g('#64534f', L.rock), path: g('#94796a', L.ash), extra: ['#b98444', L.ash, 0.8], sand: '#4a4244', flower: ['#a5623a', '#7f4a3a'], steep: 0.27, band: 0.3, green: 0, cliff: [9, 0.75, 0, 0.8], canopy: '#3c4630',
    air: { fog: 1.5, low: 1.5, tint: '#e6b79a', sun: '#ffd2a8', amb: '#e9c9bd', cover: 0.62, sat: 1.02, gain: '#fff2e8' }, weather: { ash: 4, cloudy: 3, clear: 3, embers: 2 }, motes: 'ember' },
  frostmantle: { a: g('#7f8672', L.moss), b: g('#8c939b', L.gravel), rock: g('#74808f', L.rock), path: g('#8f9298', L.gravel), sand: '#8b9197', flower: ['#d9e6f5', '#b9c9e6'], steep: 0.24, band: 0.12, green: 0, cliff: [16, 0.62, 0.15, 0.6], canopy: '#3b5148',
    air: { fog: 0.95, low: 1.1, tint: '#dcebff', sun: '#fff6ea', amb: '#dbe8ff', cover: 0.38, sat: 1.0, gain: '#f4f8ff' }, weather: { clear: 5, snow: 4, blizzard: 1.2, cloudy: 2 }, motes: 'glitter' },
  stormbreak: { a: g('#64874c', L.grass), b: g('#6f7a55', L.moss), rock: g('#5f6a70', L.rock), path: g('#8f8a78', L.gravel), sand: '#9c9a8e', flower: ['#d8c9ee', '#f1e6b8'], steep: 0.25, band: 0.3, green: 1, cliff: [9.5, 0.95, 0.75, 0.9], canopy: '#3a5a3c',
    air: { fog: 1.25, low: 1.2, tint: '#cddbe2', sun: '#f3f1e6', amb: '#dbe6ee', cover: 0.72, sat: 0.98, gain: '#f3f8fa' }, weather: { storm: 4, rain: 3, cloudy: 4, clear: 2 }, motes: 'spray' },
  empire: { a: g('#97a35a', L.grass), b: g('#c0ae80', L.slab), rock: g('#c4b083', L.strata), path: g('#cfbd92', L.cobble), sand: '#dfcb98', flower: ['#e8c25c', '#e9e2c4'], steep: 0.30, band: 0.5, green: 0.9, far: ['#bdb35a', 0.4], cliff: [4.6, 0.7, 0, 0.6], canopy: '#6f8440',
    air: { fog: 1.05, low: 1.2, tint: '#ffe9c4', sun: '#fff0cf', amb: '#f3efe6', cover: 0.34, sat: 1.05, gain: '#fff8ec' }, weather: { clear: 6, mist: 2, cloudy: 2, rain: 1 }, motes: 'pollen' },
  elderwood: { a: g('#567634', L.moss), b: g('#6d5736', L.litter), rock: g('#6d705f', L.rock), path: g('#7d6340', L.soil), sand: '#ac9d76', flower: ['#d8ecc0', '#8fc7a0'], steep: 0.30, band: 0.15, green: 1, cliff: [6, 0.8, 0.3, 0.6], canopy: '#35602c',
    air: { fog: 1.7, low: 2.4, tint: '#d5ecc8', sun: '#fff2c8', amb: '#d4ead0', cover: 0.46, sat: 1.06, gain: '#f7fff0' }, weather: { clear: 4, mist: 4, rain: 2, cloudy: 2 }, motes: 'spore' },
  duskmoor: { a: g('#8f886c', L.straw), b: g('#715d76', L.moss), rock: g('#76758d', L.rock), path: g('#9b8f82', L.soil), extra: ['#a3b0a2', L.moss, 0.75], sand: '#8f8a97', flower: ['#a06fae', '#7f69b4'], steep: 0.28, band: 0.1, green: 0.8, cliff: [7.5, 0.42, 0.25, 0.8], canopy: '#434d4c',
    air: { fog: 2.1, low: 2.6, tint: '#cdc9ea', sun: '#f1e6ee', amb: '#d6d6f4', cover: 0.56, sat: 0.97, gain: '#f6f4ff' }, weather: { mist: 5, cloudy: 3, clear: 2, rain: 1.5 }, motes: 'wisp' },
  goldgrass: { a: g('#c4a24c', L.straw), b: g('#b3a24a', L.grass), rock: g('#a88f6c', L.rock), path: g('#ad8755', L.soil), sand: '#e5cb93', flower: ['#f0b63a', '#e4683a'], steep: 0.32, band: 0.25, green: 0.4, far: ['#d8b557', 0.92], cliff: [4.4, 0.85, 0, 0.7], canopy: '#7d8a3e',
    air: { fog: 0.8, low: 0.9, tint: '#ffe9bd', sun: '#ffefcb', amb: '#f1f0ec', cover: 0.32, sat: 1.08, gain: '#fffaed' }, weather: { clear: 7, cloudy: 3, rain: 1 }, motes: 'seed' },
  cogspire: { a: g('#939a4e', L.grass), b: g('#a08468', L.gravel), rock: g('#9b7660', L.strata), path: g('#99908a', L.cobble), extra: ['#b4683c', L.soil, 0.85], sand: '#b9aa94', flower: ['#d9b45a', '#c98a5a'], steep: 0.28, band: 0.75, green: 0.8, cliff: [6.2, 1, 0, 0.9], canopy: '#5c6b40',
    air: { fog: 1.6, low: 1.5, tint: '#efdcc4', sun: '#ffeccd', amb: '#e8e6ea', cover: 0.5, sat: 1.0, gain: '#fff8f0' }, weather: { cloudy: 4, clear: 3, storm: 2, rain: 2 }, motes: 'spark' },
  bloomvale: { a: g('#83ab48', L.grass), b: g('#a7b557', L.straw), rock: g('#bcab93', L.rock), path: g('#c9aa7c', L.soil), sand: '#edd9ad', flower: ['#ee8fb4', '#b991e2', '#f7e08a', '#f6f1ea'], steep: 0.34, band: 0.2, green: 1, cliff: [4.6, 0.75, 0, 0.6], canopy: '#5f8f42',
    air: { fog: 0.95, low: 1.3, tint: '#ffe6e2', sun: '#fff2d6', amb: '#f2ecf4', cover: 0.34, sat: 1.12, gain: '#fff9f6' }, weather: { clear: 7, petals: 3, rain: 1, cloudy: 1.5 }, motes: 'petal' },
  mirefen: { a: g('#63753a', L.moss), b: g('#6a583e', L.mud), rock: g('#6d6d54', L.rock), path: g('#75624a', L.mud), sand: '#8d7b57', flower: ['#d48ad0', '#efe08c'], steep: 0.34, band: 0.1, green: 1, cliff: [4, 0.6, 0.4, 0.4], canopy: '#456331',
    air: { fog: 2.2, low: 2.8, tint: '#dde2b4', sun: '#fbeec0', amb: '#dbe4cc', cover: 0.5, sat: 1.02, gain: '#fbfff0' }, weather: { mist: 5, rain: 3, clear: 3, cloudy: 1.5 }, motes: 'firefly' },
  sunscar: { a: g('#e3b377', L.sand), b: g('#dcc096', L.cracked), rock: g('#bd7650', L.strata), path: g('#d8ae72', L.sand), sand: '#efd4a0', flower: ['#e8c890', '#e0a870'], steep: 0.22, band: 1.0, green: 0, cliff: [7, 1, 0, 0.8], canopy: '#8a8a48',
    air: { fog: 1.0, low: 0.6, tint: '#ffe0b4', sun: '#fff0cf', amb: '#f7e8dc', cover: 0.12, sat: 1.0, gain: '#fff8ee' }, weather: { clear: 8, sandstorm: 1.6, cloudy: 0.7 }, motes: 'dust' },
  lanternport: { a: g('#9aa55a', L.grass), b: g('#b58f60', L.soil), rock: g('#bd9270', L.rock), path: g('#bba892', L.cobble), sand: '#efdaa8', flower: ['#f09a5a', '#f3d06a'], steep: 0.32, band: 0.3, green: 1, cliff: [5.4, 0.85, 0.1, 0.7], canopy: '#6b8240',
    air: { fog: 1.1, low: 1.3, tint: '#ffdcc0', sun: '#ffeccb', amb: '#f0e8ee', cover: 0.4, sat: 1.1, gain: '#fff8f2' }, weather: { clear: 6, cloudy: 2, rain: 2, mist: 1 }, motes: 'lantern' },
  coral: { a: g('#e4d09a', L.sand), b: g('#88a552', L.grass), rock: g('#d6c6ac', L.rock), path: g('#e9d5a4', L.sand), sand: '#f6e9c9', flower: ['#f08a7a', '#f6d27a'], steep: 0.4, band: 0.1, green: 0.25, cliff: [4, 0.7, 0.2, 0.6], canopy: '#5c9148',
    air: { fog: 0.7, low: 0.8, tint: '#e2f6f4', sun: '#fff6de', amb: '#e6f4fa', cover: 0.28, sat: 1.12, gain: '#f8fffc' }, weather: { clear: 8, cloudy: 2, rain: 1.4 }, motes: 'none' },
  deep: { a: g('#7f8d72', L.moss), b: g('#7b7b73', L.gravel), rock: g('#59626a', L.rock), path: g('#98938a', L.gravel), sand: '#b9af9b', flower: ['#dfe6ea', '#c9d6da'], steep: 0.3, band: 0.2, green: 1, cliff: [8, 0.8, 0.5, 0.8], canopy: '#43584a',
    air: { fog: 1.6, low: 1.6, tint: '#cfdfe8', sun: '#f2f2ea', amb: '#d8e4ee', cover: 0.62, sat: 0.98, gain: '#f2f8ff' }, weather: { cloudy: 4, storm: 2, mist: 2, clear: 3 }, motes: 'spray' },
  hollowdeep: { a: g('#83895f', L.grass), b: g('#958f9e', L.slab), rock: g('#837b90', L.rock), path: g('#a0969c', L.gravel), sand: '#b5adb0', flower: ['#c7a6ea', '#a9d6e8'], steep: 0.28, band: 0.45, green: 0.8, cliff: [6, 0.9, 0.1, 0.8], canopy: '#4c6348',
    air: { fog: 1.3, low: 1.6, tint: '#dcd6f0', sun: '#fbf0e2', amb: '#e0dff2', cover: 0.45, sat: 1.0, gain: '#f9f7ff' }, weather: { clear: 4, mist: 3, cloudy: 3, rain: 1 }, motes: 'spore' },
  skyshards: { a: g('#8cba68', L.grass), b: g('#a99ac4', L.slab), rock: g('#8b7ba4', L.rock), path: g('#c9bfe0', L.slab), sand: '#d9cfe6', flower: ['#c89af0', '#fbe9a0'], steep: 0.3, band: 0.2, green: 1, cliff: [7, 0.8, 0, 0.7], canopy: '#6a9a62',
    air: { fog: 0.55, low: 0.4, tint: '#e6ddff', sun: '#fff3e2', amb: '#e8e4ff', cover: 0.5, sat: 1.12, gain: '#fbf8ff' }, weather: { clear: 7, cloudy: 2 }, motes: 'rune' },
};
/** What each weather does. cover = clouds, dark = grey light, fog = thicker air, wet = wet ground, wind, fall = what comes down and how much, bolt = lightning per minute. */
export const WEATHER = {
  clear: { cover: 0, dark: 0, fog: 1, wet: 0, wind: 1 }, cloudy: { cover: 0.28, dark: 0.16, fog: 1.15, wet: 0, wind: 1.3 },
  mist: { cover: 0.12, dark: 0.08, fog: 3, wet: 0.12, wind: 0.5, veil: ['#cfd8dc', 0.0010] }, rain: { cover: 0.42, dark: 0.38, fog: 1.7, wet: 1, wind: 1.6, veil: ['#93a2ad', 0.0009], fall: 'rain', rate: 0.7 },
  storm: { cover: 0.55, dark: 0.6, veil: ['#71808c', 0.0014], fog: 1.9, wet: 1, wind: 3, fall: 'rain', rate: 1, bolt: 7 }, snow: { cover: 0.5, dark: 0.2, veil: ['#dbe5ef', 0.0017], fog: 1.7, wet: 0, wind: 0.8, fall: 'snow', rate: 0.6 },
  blizzard: { cover: 0.5, dark: 0.3, veil: ['#e2eaf2', 0.011], fog: 3, wet: 0, wind: 3.4, fall: 'snow', rate: 1 }, ash: { cover: 0.34, dark: 0.3, veil: ['#8a736a', 0.0017], fog: 2, wet: 0, wind: 0.9, fall: 'ash', rate: 0.7 },
  embers: { cover: 0.2, dark: 0.18, fog: 1.5, wet: 0, wind: 1.4, fall: 'ember', rate: 0.6 }, sandstorm: { cover: 0.1, dark: 0.12, veil: ['#dca35c', 0.0095], fog: 3, wet: 0, wind: 4, fall: 'sand', rate: 1 },
  petals: { cover: 0.05, dark: 0, fog: 1, wet: 0, wind: 1.8, fall: 'petal', rate: 0.6 },
};
