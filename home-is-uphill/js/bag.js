// What you carry: things you find, gear you trade for, and food. No drawing here, so it can be tested on its own.
export const ITEMS = {
  glass: { name: 'Sea glass', text: 'Smoothed by the sea. Nearly everybody will trade for it.', one: 'piece of sea glass', many: 'pieces of sea glass' }, feather: { name: 'Feathers', text: 'For arrows, for sewing, and for trading.', one: 'feather', many: 'feathers' }, wood: { name: 'Firewood', text: 'Two pieces light a cold campfire. One makes three arrows.', one: 'piece of firewood', many: 'pieces of firewood' }, quartz: { name: 'Quartz', text: 'It grows high on the mountain. The people up there want it.', one: 'piece of quartz', many: 'pieces of quartz' },
  berry: { name: 'Cloudberries', text: 'Eat them as you walk, or warm four over a fire.', one: 'cloudberry', many: 'cloudberries', food: 7 }, mush: { name: 'Mushrooms', text: 'Three make a soup. One goes into a stew.', one: 'mushroom', many: 'mushrooms' }, fish: { name: 'Fish', text: 'Bake it on a stone by the fire.', one: 'fish', many: 'fish' }, meat: { name: 'Meat', text: 'From hunting. It makes the best stew.', one: 'piece of meat', many: 'pieces of meat' },
  arrow: { name: 'Arrows', text: 'For the bow. Pick up the ones that miss, and make new ones from firewood and feathers.', one: 'arrow', many: 'arrows' }, peg: { name: 'Rope pegs', text: 'Clip your rope to the wall, and a fall is a short one.', one: 'rope peg', many: 'rope pegs' }, acorn: { name: 'Acorns', text: 'Five make a loaf of bread. People buy them too.', one: 'acorn', many: 'acorns' }, rowan: { name: 'Rowan berries', text: 'Too bitter alone, very good with roast meat.', one: 'bunch of rowan', many: 'bunches of rowan' }, hide: { name: 'Leather', text: 'From hunting. Sew warm clothes with it, and mend torn ones.', one: 'piece of leather', many: 'pieces of leather' }, shot: { name: 'Cartridges', text: 'For Dad\u2019s rifle. One for each shot. You cannot make them, only trade for them.', one: 'cartridge', many: 'cartridges' }, coin: { name: 'Wicks', text: '', one: 'wick', many: 'wicks' }, letter: { name: 'A letter for Bram', text: 'Bram is at High Camp.', one: 'letter', many: 'letters' }, bell: { name: 'Small brass bell', text: 'Somebody on the mountain has lost this.', one: 'small brass bell', many: 'bells' } };
export const GEAR = {
  rod: { name: 'Marta\u2019s fishing rod', text: 'Fish from the jetty and from the rocks by the sea.' }, bow: { name: 'Ash bow and arrows', text: 'For hunting. Quiet. Pick your arrows up again when you can.' }, rifle: { name: 'Dad\u2019s old rifle', text: 'For hunting from far away. Loud, and cartridges are hard to come by.' }, lantern: { name: 'Hand lantern', text: 'Lights the trail around you after dark.' }, chalk: { name: 'Chalk bag', text: 'One more small hold between ledges.' }, flask: { name: 'Tea flask', text: 'Three warm drinks. It is filled again at every fire.' },
  ribbon: { name: 'Red ribbon', text: 'Tied to your pack. It lifts before a gust of wind arrives.' }, gloves: { name: 'Wool gloves', text: 'They keep the cold out, and your hands stay warm for longer on ice.' }, spikes: { name: 'Boot spikes', text: 'Walk on snow as easily as on grass.' }, axe: { name: 'Jonas\u2019s ice axe', text: 'Hold on to ice with cold hands.' }, goatbell: { name: 'Goat bell', text: 'It jingles on your pack. Wolves hang back when they hear it.' }, mitts: { name: 'Stiff leather mitts', text: 'Warmer than wool. Both thumbs are on the right side.' },
  skis: { name: 'Old wooden skis', text: 'Red tips, leather straps. They ride on your back until there is snow. They pull to the left.' }, crank: { name: 'Iron handle', text: 'It fits the winch of the goat lift, down at Glass Lake.' }, toy: { name: 'Mina\u2019s toy boat', text: 'From the bottom of the sea. The mast is snapped. You can mend a boat.' } };
export const MEALS = [
  { id: 'fish', name: 'Fish baked on a stone', need: { fish: 1 }, food: 42, warm: 15 }, { id: 'soup', name: 'Mushroom soup', need: { mush: 3 }, food: 34, warm: 30 }, { id: 'stew', name: 'Hunter\u2019s stew', need: { meat: 1, mush: 1 }, food: 85, warm: 40, strong: true }, { id: 'jam', name: 'Warm cloudberries', need: { berry: 4 }, food: 34, warm: 10 },
  { id: 'bread', name: 'Acorn bread', need: { acorn: 5 }, food: 44, warm: 12 }, { id: 'roast', name: 'Roast with rowan jelly', need: { meat: 1, rowan: 2 }, food: 90, warm: 35, strong: true } ];
// The island's own money, brass coins called wicks. What gear costs, and a third less once somebody knows you.
export const PRICE = { bow: 14, lantern: 12, flask: 10, chalk: 14, ribbon: 12, gloves: 15, spikes: 15 };
export const price = (k, friend) => PRICE[k] ? Math.round(PRICE[k] * (friend ? .68 : 1)) : 0;
export const emptyBag = () => ({ glass: 0, feather: 0, wood: 0, quartz: 0, berry: 0, mush: 0, fish: 0, meat: 0, acorn: 0, rowan: 0, coin: 0, peg: 2, hide: 0, shot: 6, arrow: 8, letter: 0, bell: 0 });
export const has = (bag, need) => Object.entries(need).every(([k, n]) => (bag[k] || 0) >= n);
export const take = (bag, need) => { if (!has(bag, need)) return false; for (const [k, n] of Object.entries(need)) bag[k] -= n; return true; };
// You can only carry so much to shoot with: what fits in the quiver, and one small box.
export const MAX = { arrow: 16, shot: 12 };
export const room = (bag, what) => Object.keys(what).some(k => (bag[k] || 0) < (MAX[k] || 99));
export const give = (bag, what) => { for (const [k, n] of Object.entries(what)) bag[k] = Math.max(bag[k] || 0, Math.min(MAX[k] || 99, (bag[k] || 0) + n)); };
// Something to shoot with, from somebody at a fire. Each of them has only two lots a day.
export const LOTS = 2;
export const lots = (t, id) => { const s = t.stock && t.stock.night === t.nights ? t.stock : { night: t.nights }; return LOTS - (s[id] || 0); };
export const sold = (t, id) => { if (!t.stock || t.stock.night !== t.nights) t.stock = { night: t.nights }; t.stock[id] = (t.stock[id] || 0) + 1; };
// Made by the fire: three arrows.
export const FLETCH = { need: { wood: 1, feather: 2 }, get: { arrow: 3 } };
export const words = what => Object.entries(what).map(([k, n]) => n + ' ' + (n === 1 ? ITEMS[k].one : ITEMS[k].many)).join(' and ');
export const missing = (bag, need) => { const o = {}; for (const [k, n] of Object.entries(need)) if ((bag[k] || 0) < n) o[k] = n - (bag[k] || 0); return o; };
// Cooking fills you up. A hunter's stew also makes you stronger the next day.
export function cook(trip, m) { if (!take(trip.bag, m.need)) return false; trip.food = Math.min(100, trip.food + m.food); trip.warm = Math.min(100, trip.warm + m.warm); if (m.strong) trip.strong = trip.nights + 1; return true; }
export const strong = t => t.strong !== undefined && t.strong !== null && t.nights <= t.strong;
export const topStamina = t => (t.food < 1 ? 50 : t.food < 19 ? 72 : 100) + (strong(t) ? 25 : 0);
// What the gear does on the wall.
export const climbStats = (st, gear, cliff) => ({ ...st, breath: st.breath + (gear.includes('chalk') ? 1 : 0) + (cliff ? 1 : 0), warmth: st.warmth + (gear.includes('mitts') ? 3 : gear.includes('gloves') ? 2 : 0), axe: gear.includes('axe') });
