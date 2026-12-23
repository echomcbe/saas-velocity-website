// What you carry: things you find, gear you trade for, and food. No drawing here, so it can be tested on its own.
export const ITEMS = {
  glass: { name: 'Sea glass', one: 'piece of sea glass', many: 'pieces of sea glass' }, feather: { name: 'Feathers', one: 'feather', many: 'feathers' }, wood: { name: 'Firewood', one: 'piece of firewood', many: 'pieces of firewood' }, quartz: { name: 'Quartz', one: 'piece of quartz', many: 'pieces of quartz' },
  berry: { name: 'Cloudberries', one: 'cloudberry', many: 'cloudberries', food: 7 }, mush: { name: 'Mushrooms', one: 'mushroom', many: 'mushrooms' }, fish: { name: 'Fish', one: 'fish', many: 'fish' }, meat: { name: 'Game', one: 'piece of game', many: 'pieces of game' },
  peg: { name: 'Rope pegs', one: 'rope peg', many: 'rope pegs' }, acorn: { name: 'Acorns', one: 'acorn', many: 'acorns' }, rowan: { name: 'Rowan berries', one: 'bunch of rowan', many: 'bunches of rowan' }, hide: { name: 'Leather', one: 'piece of leather', many: 'pieces of leather' }, shot: { name: 'Cartridges', one: 'cartridge', many: 'cartridges' }, coin: { name: 'Wicks', one: 'wick', many: 'wicks' }, letter: { name: 'A letter for Bram', one: 'letter', many: 'letters' }, bell: { name: 'Small brass bell', one: 'small brass bell', many: 'bells' } };
export const GEAR = {
  rod: { name: 'Marta\u2019s fishing rod', text: 'Fish from the jetty and from the rocks by the sea.' }, bow: { name: 'Ash bow and arrows', text: 'For hunting. Quiet, and you always find your arrows again.' }, rifle: { name: 'Dad\u2019s old rifle', text: 'For hunting from far away. Loud, and it needs cartridges.' }, lantern: { name: 'Hand lantern', text: 'Lights the trail around you after dark.' }, chalk: { name: 'Chalk bag', text: 'One more small hold between ledges.' }, flask: { name: 'Tea flask', text: 'Three warm drinks. It is filled again at every fire.' },
  ribbon: { name: 'Red ribbon', text: 'Tied to your pack. It lifts before a gust of wind arrives.' }, gloves: { name: 'Wool gloves', text: 'They keep the cold out, and your hands stay warm for longer on ice.' }, spikes: { name: 'Boot spikes', text: 'Walk on snow as easily as on grass.' }, axe: { name: 'Jonas\u2019s ice axe', text: 'Hold on to ice with cold hands.' }, goatbell: { name: 'Goat bell', text: 'It jingles on your pack. Wolves hang back when they hear it.' }, mitts: { name: 'Stiff leather mitts', text: 'Warmer than wool. Both thumbs are on the right side.' } };
export const MEALS = [
  { id: 'fish', name: 'Fish baked on a stone', need: { fish: 1 }, food: 42, warm: 15 }, { id: 'soup', name: 'Mushroom soup', need: { mush: 3 }, food: 34, warm: 30 }, { id: 'stew', name: 'Hunter\u2019s stew', need: { meat: 1, mush: 1 }, food: 85, warm: 40, strong: true }, { id: 'jam', name: 'Warm cloudberries', need: { berry: 4 }, food: 34, warm: 10 },
  { id: 'bread', name: 'Acorn bread', need: { acorn: 5 }, food: 44, warm: 12 }, { id: 'roast', name: 'Game with rowan jelly', need: { meat: 1, rowan: 2 }, food: 90, warm: 35, strong: true } ];
// The island's own money, brass coins called wicks. What gear costs, and a third less once somebody knows you.
export const PRICE = { bow: 14, lantern: 12, flask: 10, chalk: 14, ribbon: 12, gloves: 15, spikes: 15 };
export const price = (k, friend) => PRICE[k] ? Math.round(PRICE[k] * (friend ? .68 : 1)) : 0;
export const emptyBag = () => ({ glass: 0, feather: 0, wood: 0, quartz: 0, berry: 0, mush: 0, fish: 0, meat: 0, acorn: 0, rowan: 0, coin: 0, peg: 2, hide: 0, shot: 6, letter: 0, bell: 0 });
export const has = (bag, need) => Object.entries(need).every(([k, n]) => (bag[k] || 0) >= n);
export const take = (bag, need) => { if (!has(bag, need)) return false; for (const [k, n] of Object.entries(need)) bag[k] -= n; return true; };
export const give = (bag, what) => { for (const [k, n] of Object.entries(what)) bag[k] = Math.min(99, (bag[k] || 0) + n); };
export const words = what => Object.entries(what).map(([k, n]) => n + ' ' + (n === 1 ? ITEMS[k].one : ITEMS[k].many)).join(' and ');
export const missing = (bag, need) => { const o = {}; for (const [k, n] of Object.entries(need)) if ((bag[k] || 0) < n) o[k] = n - (bag[k] || 0); return o; };
// Cooking fills you up. A hunter's stew also makes you stronger the next day.
export function cook(trip, m) { if (!take(trip.bag, m.need)) return false; trip.food = Math.min(100, trip.food + m.food); trip.warm = Math.min(100, trip.warm + m.warm); if (m.strong) trip.strong = trip.nights + 1; return true; }
export const strong = t => t.strong !== undefined && t.strong !== null && t.nights <= t.strong;
export const topStamina = t => (t.food < 1 ? 50 : t.food < 19 ? 72 : 100) + (strong(t) ? 25 : 0);
// What the gear does on the wall.
export const climbStats = (st, gear) => ({ ...st, breath: st.breath + (gear.includes('chalk') ? 1 : 0), warmth: st.warmth + (gear.includes('mitts') ? 3 : gear.includes('gloves') ? 2 : 0), axe: gear.includes('axe') });
