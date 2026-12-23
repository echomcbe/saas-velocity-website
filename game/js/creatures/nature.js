// How each animal lives: body plan, true size, speeds, waking hours, company, home ground and habits. Taken from the real animal; the creature's own record in data wins where it says more.
// id | plan | size in metres at stage 3 (its longest side, height or length; the record's own size wins) | walk (cruise) speed | run (top) speed | awake: d day, n night, u dusk and dawn, a always | company: s alone, y family with young, h herd, f flock, p pod or pack, k colony, plus how many | wants: s near water, c steep ground, o open flat ground, d deep water, b sea or lake bed | home regions | habits (named twice = done more) | temper
import { isFlightless } from './grounded.js';
const TABLE = `
fire_01|winged|4.4|2.2|17|a|s1|c|CI SU|soar perch bask roar hunt|curious
fire_02|biped|1.9|1.3|6.5|d|k3-6|s|CI FR|wallow wallow groom play watch|calm
fire_03|raptor|2|1|15|d|s1-2|o|CI SU GO|soar soar hunt perch|fierce
fire_04|snail|1.9|0.5|1.2|a|k2-4|db|DE CI|forage rest|calm
fire_05|lizard|1.8|1.1|5|n|s1-2|s|CI EL|bask forage drink|curious
fire_06|quad|2|1.6|10|d|y2-5|o|CI SU GO|dig graze wallow spar|fierce
fire_07|biped|2|1.4|9|d|s1-2|o|SU CI|bask display hunt|proud
fire_08|crab|2|0.8|3|a|k2-5|db|DE CI|dance forage|calm
fire_09|wader|2.5|1.2|13|d|f5-9|s|CI SU|dance graze groom drink|proud
fire_10|lizard|2|0.9|5.5|d|k2-5|c|CI|bask bask graze display|proud
fire_11|crawler|1.8|1|4|n|s1-2|o|CI SU|forage dig|fierce
fire_12|biped|1.8|2.4|15|d|s1-2|o|SU|roam hunt watch|curious
fire_L1|winged|5|2|20|d|s1|c|CI|soar soar perch|proud
fire_L2|quad|3.4|1.8|12|a|s1|c|CI|patrol roar bask|fierce
water_01|whale|4.6|2.6|11|a|y1-3|d|DE CS|surface dive breach|curious
water_02|whale|4.6|3.4|15|a|p3-5|d|DE LA|breach surface hunt play|fierce
water_03|squid|2.4|1.2|7|n|s1|b|CS DE|hide forage rest|shy
water_04|crab|1.9|0.7|3|a|k2-4|sb|CS LA|forage hide|shy
water_05|seal|1.7|2|9|d|y2-4|s|MI LA CS|play play float hunt groom|curious
water_06|fish|1.8|0.9|4|d|s1-2|b|CS|dance rest|proud
water_07|ray|3|2.4|9|a|f2-5|d|CS DE|glide breach glide|calm
water_08|lizard|3|1.2|10|a|s1-2|s|MI SU|bask bask ambush float|fierce
water_09|brute|3.4|1.3|8|n|h3-5|s|MI GO|wallow wallow graze yawn|fierce
water_10|bird|2|1.2|13|d|f3-6|s|LA CS|fish glide perch float|curious
water_11|lizard|1.6|0.8|4.5|n|s1-2|s|MI HO|rest forage play|curious
water_12|fish|3|4|21|d|s1-3|d|DE CS|breach hunt dive|fierce
water_L1|whale|13|2.4|9|a|s1|d|DE|surface breach sing|calm
water_L2|eel|8|3|13|a|s1|d|DE|surface dive|proud
ice_01|cat|2|1.6|14|u|s1-2|c|FR|patrol hunt perchrock groom|shy
ice_02|brute|4.6|1.5|8|d|y3-5|o|FR|graze graze drink play spar|calm
ice_03|bird|2|0.9|9|d|k5-9|s|FR|huddle groom fish sing|calm
ice_04|brute|3|1.7|11|a|y1-3|s|FR|patrol hunt rest|fierce
ice_05|whale|3.4|2.6|11|a|p2-5|d|FR DE|surface spar dive|curious
ice_06|weasel|1.5|1.8|11|d|s1-2|o|FR|play hunt dance dig|curious
ice_07|brute|2.8|1.3|8|d|h3-6|o|FR|graze graze rest|calm
ice_08|raptor|1.9|0.9|13|u|s1-2|o|FR|perch glide hunt|calm
ice_09|seal|3|1.2|7|d|k3-6|s|FR|bask bask sing spar float|proud
ice_10|bird|1.6|1|13|d|k3-7|cs|FR ST|fish groom perch|curious
ice_11|brute|3.4|1.5|9|d|h3-5|o|FR|graze spar roam|proud
ice_12|jelly|1.6|0.7|3|a|f3-6|d|FR|drift dance|shy
ice_L1|spirit|6|2.5|16|n|s1|c|FR|soar soar rest|proud
ice_L2|biped|4.6|1.7|9|n|s1|c|FR|patrol watch roar|shy
earth_01|brute|3|1.5|11|d|y1-3|o|GO SU|graze wallow patrol drink|fierce
earth_02|brute|2.8|1.2|6|d|s1-2|o|SU GO|graze rest dig|calm
earth_03|biped|1.8|1.2|5|n|y1-2|o|GO SU|dig forage dig|shy
earth_04|weasel|1.5|1|5|a|s1-2|o|HO GO|dig dig forage|shy
earth_05|hoof|3.4|1.5|10|d|h3-6|o|SU|roam graze drink rest|calm
earth_06|turtle|3|0.5|1.6|d|s1-2|o|SU GO|graze bask rest|calm
earth_07|weasel|1.6|1.8|9|n|s1-2|o|GO SU|dig hunt patrol|fierce
earth_08|brute|4.8|1.6|10|d|y3-6|o|GO SU|graze drink wallow play dig|calm
earth_09|hoof|2.6|1.5|12|d|h3-5|c|SU ST|graze spar perchrock|proud
earth_10|crab|1.8|0.7|3|n|k2-5|sb|CS DE|dig forage|calm
earth_11|bird|2|1.3|11|d|y2-4|o|GO|forage forage hunt sing|curious
earth_12|hopper|2.6|2|14|u|h3-6|o|SU GO|graze spar rest play|curious
earth_L1|biped|6|1.6|7|a|s1|c|HO|rest patrol|calm
earth_L2|brute|11|1.7|7|d|s1|o|GO|browse roam|calm
leaf_01|hoof|3|1.6|14|u|h2-5|o|EL GO|graze watch drink spar|proud
leaf_02|brute|3.4|0.7|3|d|y1-2|o|EL|browse browse rest|calm
leaf_03|lizard|1.7|0.5|3|d|s1|o|EL MI|hide rest hunt|shy
leaf_04|knuckle|2.4|1.1|6|d|y1-3|o|EL|browse groom play watch|calm
leaf_05|crawler|1.6|1.4|5|a|k4-7|o|EL|march march forage|proud
leaf_06|brute|3.8|1.3|7|d|h2-4|o|EL|browse graze drink|calm
leaf_07|bird|1.7|0.9|11|d|f3-5|o|EL MI|perch play sing|curious
leaf_08|whale|3|1.2|5|d|y1-3|s|MI CS|graze surface float|calm
leaf_09|biped|2.4|1|6.5|d|y1-3|o|EL|graze graze play rest|calm
leaf_10|hopper|1.6|1.8|11|d|s1-3|o|EL BL|dig play forage watch|curious
leaf_11|seal|1.8|1.2|6|u|y2-4|s|EL MI|forage float groom|calm
leaf_12|biped|1.6|0.7|4|n|y1-2|o|EL|rest browse rest|calm
leaf_L1|biped|8|1|4|a|s1|o|EL|rest roam|calm
leaf_L2|brute|4.6|0.9|6|d|s1|s|EL MI|bask ambush|fierce
magic_01|cat|1.8|1.3|11|u|s1-2|o|OE SU|groom bask watch patrol|proud
magic_02|hoof|2.4|1.4|13|u|s1-2|o|OE EL|graze watch drink|shy
magic_03|bird|1.7|1|12|d|f2-5|o|OE DU|perch forage play glide|curious
magic_04|quad|2.2|1.2|8|n|y1-2|s|OE EL|forage wallow drink|shy
magic_05|squid|2|0.9|4|n|s1-3|d|DE|drift dive|calm
magic_06|insect|1.7|1|8|d|s1-3|o|OE SU|roll hover forage|proud
magic_07|lizard|1.6|1|7|n|s1-2|c|OE HO|hide hunt rest|curious
magic_08|hopper|1.5|0.9|8|n|y1-3|o|OE EL|watch hunt rest|shy
magic_09|airfish|1.9|1|6|d|f3-5|s|OE BL|glide dance drift|calm
magic_10|frog|1.6|0.8|5|n|k2-4|s|OE MI|sing rest hunt|calm
magic_11|wader|2.1|1.1|11|d|f2-5|s|OE|fish groom perch|calm
magic_12|squid|1.9|1.3|8|a|s1-3|b|CS DE|dance hide forage|curious
magic_L1|spirit|8|3|17|n|s1|c|SK OE|soar soar|proud
magic_L2|float|6|1.4|6|n|s1|o|SK OE|drift watch|calm
sky_01|raptor|2.6|1.1|18|d|s1-2|c|ST FR|soar soar hunt perch|proud
sky_02|insect|1.4|0.8|14|d|s1-3|o|ST BL SK|hover hover spar|fierce
sky_03|wader|2.6|1.2|14|d|f2-6|s|ST OE|dance dance fish groom|proud
sky_04|airfish|1.8|1.5|14|d|f4-7|s|ST CS|breach glide glide|curious
sky_05|bird|1.8|1|11|d|s1-3|o|ST EL SK|dance dance sing groom|proud
sky_06|insect|1.9|1|15|d|s1-3|s|ST MI SK|hover hunt perch|fierce
sky_07|bird|2.8|1|17|a|s1-3|s|ST DE CS|soar soar fish float|calm
sky_08|bird|1.5|1.2|10|n|y2-3|o|ST EL SK|glide perch play|shy
sky_09|winged|4.6|1.6|17|d|s1-2|c|ST SK|soar soar fish perch|proud
sky_10|bird|1.8|1|12|d|f3-6|o|ST LA SK|play glide sing groom|curious
sky_11|bird|1.6|1|9|d|s1-3|c|ST EL SK|glide bask perch|curious
sky_12|bird|1.6|0.8|17|d|f4-8|o|ST LA SK|glide glide groom|curious
sky_L1|winged|4.8|2|18|d|s1|c|SK ST|soar perch patrol|proud
sky_L2|spirit|9|3|17|d|s1|c|SK ST|soar soar|calm
electric_01|knuckle|3|1.3|9|d|y2-5|o|CO ST|browse drum rest groom|proud
electric_02|eel|2.6|1.2|7|n|s1-2|s|CO MI|ambush rest surface|shy
electric_03|insect|2|0.9|7|u|s1-2|o|CO EL|spar hover forage|fierce
electric_04|quad|1.6|0.9|4|u|s1-2|o|CO GO|dig forage dig|shy
electric_05|quad|1.7|1.4|8|n|y2-4|o|CO LA|forage play dig|curious
electric_06|insect|1.7|0.8|13|d|k3-5|o|CO GO|hover patrol|fierce
electric_07|hoof|2.6|1.8|14|d|h5-9|o|GO|graze graze roam drink spar|calm
electric_08|fish|4|3|13|n|s1-3|d|DE CO|dive hunt|fierce
electric_09|bird|1.6|0.9|14|a|f3-6|s|ST DE CO|fish glide|curious
electric_10|crawler|2|1.2|6|n|s1|c|CO HO|rest ambush|calm
electric_11|seal|1.6|1|5|u|s1-2|s|CO MI|forage float dig|shy
electric_12|hoof|2.6|1.5|13|d|h3-5|c|CO ST GO|spar spar graze perchrock|fierce
electric_L1|winged|6|2|21|a|s1|c|ST CO|soar soar roar|fierce
electric_L2|hoof|3.6|2.2|21|n|s1|o|GO CO|roam roam graze|proud
fairy_01|hopper|1.8|1.6|13|u|k2-5|o|BL GO|graze dance play watch|shy
fairy_02|insect|1.8|0.8|7|d|f3-6|o|BL|hover hover bask|curious
fairy_03|insect|1.6|0.8|8|d|f2-5|o|BL GO|hover forage hover|calm
fairy_04|bird|1.4|1|10|d|y2-4|o|BL|sing dance forage|curious
fairy_05|hopper|1.4|1|6|n|y1-3|o|BL EL|forage rest rest|shy
fairy_06|quad|1.9|1.2|8|d|h4-7|o|BL GO|graze graze play rest|calm
fairy_07|seal|2.2|1.6|10|d|k2-5|s|ST BL LA|bask float play sing|curious
fairy_08|insect|1.4|0.7|6|d|s1-3|o|BL|hover forage bask|calm
fairy_09|snail|1.6|0.6|2.4|d|s1-3|b|CS|forage dance|calm
fairy_10|bird|2.2|1|10|d|y2-4|s|BL OE|float float groom|proud
fairy_11|quad|1.5|1|4.5|n|y1-3|o|BL|forage rest|shy
fairy_12|fish|1.7|1|5|d|s1-2|s|BL MI|dance display|proud
fairy_L1|winged|3.8|1.6|15|u|s1|o|BL|soar hover|curious
fairy_L2|hoof|3.2|1.8|17|u|s1|s|BL EL|graze drink watch|shy
dark_01|dog|2.1|1.8|13|n|p2-5|o|DU EL|patrol sing hunt play|proud
dark_02|bird|1.8|0.8|12|n|k2-5|c|DU HO|glide hover perch|shy
dark_03|bird|1.7|0.8|10|n|s1-2|o|DU EL|perch perch hunt|shy
dark_04|insect|1.8|0.8|8|n|s1-3|o|DU OE|hover perch|calm
dark_05|fish|2.6|0.8|6|a|s1|d|DE HO|ambush drift|fierce
dark_06|dog|1.6|1.5|9|n|s1-3|o|DU|hunt spar forage|fierce
dark_07|quad|1.5|1.1|6|n|y1-3|o|DU CO|forage playdead|shy
dark_08|squid|2|0.9|5|a|s1-2|d|DE HO|drift dive|shy
dark_09|quad|1.6|1.4|8|n|k3-5|o|HO LA CO|forage groom|curious
dark_10|knuckle|1.6|1|7|n|s1|o|DU EL|forage dig watch|shy
dark_11|cat|2.1|1.6|15|n|s1|o|EL DU MI|patrol hunt rest groom|calm
dark_12|dog|2.1|1.7|13|n|p3-5|o|DU GO SU|sing hunt play rest|curious
dark_L1|spirit|7|2.5|14|n|s1|c|DU HO|soar drift|proud
dark_L2|biped|8|1.4|6|n|s1|o|DU|roam watch|calm
light_01|cat|2.4|1.5|14|d|p2-5|o|GO|rest bask patrol roar hunt|proud
light_02|insect|1.5|0.7|7|n|f3-7|s|GO BL MI|hover hover dance|curious
light_03|bird|1.8|1.1|8|d|y2-5|o|GO BL|forage sing patrol|proud
light_04|insect|1.5|0.8|12|d|s1-3|o|GO SU SK|hover perch sing|curious
light_05|jelly|2.4|0.6|2.5|a|f3-6|d|CS DE|drift drift|calm
light_06|biped|1.5|1.4|8|d|k3-7|o|GO SU|watch watch dig play|curious
light_07|snail|1.6|0.3|1|d|s1-3|b|CS|rest forage|calm
light_08|dog|1.6|1.5|11|n|y2-4|o|SU|dig play hunt watch|curious
light_09|hopper|1.5|1.3|8|d|k2-5|s|CS LA GO|graze play rest|curious
light_10|fish|2|1.3|7|d|f3-6|b|CS|glide dance|calm
light_11|hoof|2.6|1.6|15|d|h4-7|o|SU GO|graze roam watch|shy
light_12|hoof|2.4|1.2|10|d|h3-5|c|OE GO ST|graze rest groom|calm
light_L1|float|5|2|15|d|s1|c|SK GO|soar hover|calm
light_L2|hoof|3.4|1.8|17|d|s1|o|GO|roam graze|calm
poison_01|snake|2.6|1.2|7|d|s1|s|MI EL|bask display hunt|proud
poison_02|crawler|2|1|5|n|s1|o|SU MI|patrol dig dance|fierce
poison_03|frog|1.5|0.9|6|d|k2-5|s|MI EL|sing play rest|proud
poison_04|quad|1.6|1.1|5|n|y1-4|o|MI BL|forage dig|calm
poison_05|fish|1.6|0.8|4|d|s1-3|b|CS LA|glide forage|shy
poison_06|fish|2|0.8|5|u|s1-2|b|CS|drift hunt|calm
poison_07|lizard|2.6|1.2|8|d|s1-2|o|MI SU|patrol bask hunt|fierce
poison_08|insect|1.7|0.8|8|u|k2-4|s|MI|hover hover|curious
poison_09|knuckle|1.4|0.5|2.5|n|s1-2|o|MI EL|rest browse|shy
poison_10|raptor|2.4|1|15|d|k2-5|o|SU MI|soar soar perch groom|calm
poison_11|crawler|2.2|1.6|7|n|s1|o|MI HO|hunt patrol|fierce
poison_12|jelly|2.4|0.7|2.5|a|f2-5|d|DE LA|float float|calm
poison_L1|snake|5|1.2|7|n|s1|s|MI|patrol rest|fierce
poison_L2|winged|5|1.8|17|n|s1|c|MI DU|soar perch|fierce`;

const CODE = { HA: 'The Halo', CI: 'Cinderhorn', FR: 'Frostmantle', ST: 'Stormbreak Cliffs', OE: 'The Old Empire', EL: 'Elderwood', DU: 'Duskmoor', GO: 'Goldgrass Plains', CO: 'Cogspire', BL: 'Bloomvale', MI: 'Mirefen', SU: 'Sunscar Desert', LA: 'Lanternport', CS: 'Coral Shallows', DE: 'The Deep', HO: 'Hollowdeep', SK: 'The Skyshards' };

// What a body plan can do. acc how fast it reaches speed, turn radians per second for a 2 m animal, slope steepest walk, jump speed, hop bounds instead of steps, lean how far it rolls into a turn, hover can stand still in the air, amph walks on land and swims, bed walks on the sea floor.
export const PLANS = {
  quad: { acc: 9, turn: 3.4, slope: 0.9, jump: 8 }, cat: { acc: 13, turn: 4, slope: 1.3, jump: 11, legs: 4 }, dog: { acc: 11, turn: 3.6, slope: 1, jump: 9 }, weasel: { acc: 14, turn: 5, slope: 1.1, jump: 9 }, hoof: { acc: 9, turn: 2.8, slope: 1.1, jump: 11 }, brute: { acc: 4.5, turn: 1.9, slope: 0.7, jump: 5 }, turtle: { acc: 2, turn: 1.1, slope: 0.7, jump: 3 },
  biped: { acc: 9, turn: 4, slope: 0.9, jump: 9, legs: 2 }, knuckle: { acc: 8, turn: 3.2, slope: 1.2, jump: 9 }, hopper: { acc: 11, turn: 4.6, slope: 1, jump: 12, hop: true }, frog: { acc: 9, turn: 4, slope: 1, jump: 12, hop: true, amph: true }, lizard: { acc: 8, turn: 3, slope: 1.3, jump: 6 }, snake: { acc: 7, turn: 2.8, slope: 1, jump: 5, flat: true }, crawler: { acc: 8, turn: 3.6, slope: 1.7, jump: 5, flat: true },
  winged: { acc: 6, turn: 1.7, slope: 1, jump: 10, lean: 0.75, alt: [16, 42] }, raptor: { acc: 7, turn: 2.2, slope: 1, jump: 8, legs: 2, lean: 0.85, alt: [14, 40] }, bird: { acc: 9, turn: 3, slope: 1, jump: 8, legs: 2, lean: 0.7, alt: [6, 22] }, wader: { acc: 7, turn: 2.6, slope: 0.7, jump: 7, legs: 2, lean: 0.6, alt: [9, 26] }, insect: { acc: 12, turn: 5, slope: 1.6, jump: 6, lean: 0.4, hover: true, alt: [1.6, 6] }, spirit: { acc: 6, turn: 1.6, slope: 1.5, jump: 6, lean: 0.35, hover: true, alt: [10, 34] }, float: { acc: 4, turn: 1.8, slope: 1.5, jump: 6, lean: 0.15, hover: true, alt: [1.2, 5] }, airfish: { acc: 7, turn: 3, slope: 1, jump: 8, lean: 0.4, hover: true, alt: [1.6, 6] },
  fish: { acc: 9, turn: 3.6, lean: 0.4, jump: 9, sea: true }, whale: { acc: 4, turn: 1.4, lean: 0.4, jump: 11, sea: true }, ray: { acc: 5, turn: 1.9, lean: 0.65, jump: 9, sea: true }, eel: { acc: 7, turn: 2.8, lean: 0.2, jump: 7, sea: true }, jelly: { acc: 1.6, turn: 1.2, lean: 0.05, jump: 4, sea: true, still: true }, squid: { acc: 7, turn: 2.8, lean: 0.2, jump: 6, sea: true },
  seal: { acc: 8, turn: 3.6, slope: 0.7, jump: 8, lean: 0.5, amph: true, landSlow: 0.42 }, crab: { acc: 6, turn: 3, slope: 1.5, jump: 5, amph: true, bed: true, flat: true }, snail: { acc: 1.4, turn: 1.2, slope: 2, jump: 2, amph: true, bed: true, flat: true },
};
const WHEN = { d: 'day', n: 'night', u: 'dusk', a: 'any' };
const HERBIVORE = new Set(['hoof', 'turtle', 'hopper']);

export const NATURE = {};
for (const line of TABLE.trim().split('\n')) {
  const [id, plan, size, walk, run, when, group, want, homes, likes, temper] = line.split('|'), g = group.slice(1).split('-').map(Number), P = PLANS[plan];
  NATURE[id] = { id, plan, P, size: +size, walk: +walk, run: +run, when: WHEN[when], company: group[0], min: g[0], max: g[1] || g[0], want, homes: homes.split(' ').map((c) => CODE[c]), likes: likes.split(' '), temper, hunter: /hunt|ambush/.test(likes), grazer: /graze|browse/.test(likes) || HERBIVORE.has(plan) };
}
const FALL = { land: 'quad', air: 'bird', water: 'fish' }, made = {};
// The nature of any record, also unknown ids. Written records may change waking time, temper and regions.
export function natureOf(rec) {
  if (made[rec.id]) return made[rec.id]; const b = NATURE[rec.id] || { id: rec.id, plan: FALL[rec.lives] || 'quad', P: PLANS[FALL[rec.lives] || 'quad'], size: 2, walk: 1.4, run: 9, when: 'any', company: 's', min: 1, max: 2, want: 'o', homes: rec.regions || [], likes: ['roam', 'rest'], temper: 'calm', hunter: false, grazer: true };
  const n = { ...b, was: b.size }; if (!rec.draft) { if (rec.time && rec.time !== 'any') n.when = rec.time; if (rec.temper) n.temper = rec.temper; if (rec.regions?.length) n.homes = rec.regions; if (rec.size > 0) n.size = bodySize(rec.size); if (rec.risen?.size > 0 && rec.size > 0) n.rise = Math.max(1, rec.risen.size / rec.size); }
  if (n.P.alt && n.size > 4) n.P = { ...n.P, alt: [n.P.alt[0] + (n.size - 4) * 0.8, n.P.alt[1] + (n.size - 4) * 1.6] }; // wide wings need more air under them
  n.lives = rec.lives || (n.P.sea ? 'water' : n.P.alt ? 'air' : 'land'); n.flies = !!n.P.alt && !isFlightless(rec); // penguins fly under water only
   n.swims = n.lives === 'water' || !!n.P.amph; n.walks = !n.P.sea; n.amph = !!n.P.amph || (n.lives === 'water' && !n.P.sea); n.floats = n.swims || (n.plan === 'bird' && /float|fish/.test(n.likes.join())); n.legendary = !!rec.legendary; return (made[rec.id] = n);
}
// Every creature has its own true size (the record's `size`: longest side at stage 3 in metres), from a wren of 0.7 m to a whale of 26 m. Only the very smallest are drawn a touch larger, so that a face can be read.
export const bodySize = (m) => (m < 1 ? 0.35 + m * 0.65 : m);
// Animals grow in jumps: young, half grown, grown, then the two awakened stages. Giants start out small too and grow enormously; little ones stay little.
const GROW = [[0, 0.6, 0.8, 1, 1.18, 1.35], [0, 0.2, 0.5, 1, 1.1, 1.2]];
export const stageSize = (size, stage) => { const k = Math.max(0, Math.min(1, (size - 1) / 13)), t = Math.sqrt(k); return GROW[0][stage] === undefined ? 1 : GROW[0][stage] * (1 - t) + GROW[1][stage] * t || 1; };
export const sizeAt = (n, stage, risen = false) => n.size * stageSize(n.size, stage) * (risen && n.legendary ? n.rise || 1.2 : 1); // risen: a legendary in its second stage

// What wearing a creature lets the player do. Speeds in metres per second, jump as take-off speed (gravity 22).
// Size is in all of them: long legs go a little faster, start and turn slower and jump further in metres but not in body lengths; the little ones answer at once and can walk up walls.
export function bodyPowers(rec, stage = 3, size = 0) {
  const n = natureOf(rec), P = n.P, s = size || sizeAt(n, stage), long = Math.pow(Math.max(0.6, s / 2.4), 0.1), mass = Math.max(1, s / 5), quick = 0.9 + (rec.stats?.spd || 7) * 0.02, sea = n.lives === 'water', leaf = rec.cls === 'leaf', land = P.sea ? 5.5 : Math.max(6.5, Math.min(10.5, (P.landSlow ? 7.5 : n.run) * 0.75)) * quick * long;
  const w = { plan: n.plan, size: s, walk: Math.max(2.4, Math.min(4.5, n.walk * 1.8)), run: land, sprint: Math.min(18, land * (n.run > 12 && !n.flies ? 1.75 : 1.5)), accel: P.acc * 1.6 / Math.pow(mass, 0.4), turn: Math.max(3 / Math.pow(Math.max(1, s / 7), 0.75), P.turn * 2.4 / Math.pow(Math.max(0.7, s / 2), 0.4)), jump: (Math.max(8, Math.min(15, P.jump * 1.15)) + (leaf ? 1 : 0)) * Math.pow(Math.max(1, s / 5), 0.16), jumps: P.hop || leaf ? 2 : 1, gravity: 22,
    swim: (sea ? Math.max(9, n.run * 0.95) * quick : n.amph ? 8 : 3.4) * long, dive: sea || n.amph, breath: sea || n.amph ? Infinity : 14 + Math.min(20, s), hoverSwim: !!P.sea, fly: n.flies, flySpeed: n.flies ? Math.max(12, n.run) * quick * long : 0, flyFast: n.flies ? Math.max(18, n.run * 1.55) * quick * long : 0, climbRate: n.flies ? 7 + P.acc * 0.4 : 0, hover: !!P.hover, bank: P.lean || 0, maxHeight: n.flies ? 170 : 0,
    glide: n.flies || rec.id === 'sky_08' || leaf ? 2.2 : 0, climb: !!(P.slope >= 1.3) && s < 9, slope: Math.max(1, P.slope || 0.8), dash: leaf ? { kind: 'leaf', length: 9, cost: 14, cool: 1.1 } : { kind: 'step', length: 4.5, cost: 10, cool: 0.7 }, radius: Math.max(0.2, Math.min(3.2, s * 0.24)), height: Math.max(0.5, s * 0.66), camera: 3.2 + s * 1.2, heavy: s > 3.4, float: s * 0.36 + 0.25, wade: wadeOf(P, s, s * 0.66), step: Math.max(0.45, Math.min(2.4, s * 0.3)) };
  return w;
}
/** How deep a body of this height can walk before it has to swim: up to the belly; giants wade far out. */
export const wadeOf = (P, s, height) => (P.sea ? Math.max(0.6, s * 0.3) : Math.min(height * 0.4, 1.1 + height * 0.2));
/** 0 in daylight, 1 in the dark. */
export const dark = (h) => Math.max(0, Math.min(1, h > 12 ? (h - 18.6) / 2 : (6.4 - h) / 1.6));
