// Everything there is to wear. No drawing here, so it can be tested on its own.
import X from './words-more.js';
import C from './words-camps.js';
const W = X.wear, H = C.craft.items;
export const SLOTS = [['hat', 'Hats'], ['eyes', 'Glasses'], ['top', 'Jackets and jumpers'], ['back', 'Around the neck'], ['legs', 'Trousers'], ['feet', 'Boots']];
// mesh: which part to show. c: its colour. p: the pattern. have: owned from the start.
const it = (slot, mesh, c, o = {}) => ({ slot, mesh, c, p: 0, c2: [0, 0, 0], ...o });
export const WARDROBE = {
  red: it('hat', 'hat_beanie', [.246, .035, .032], { have: 1, name: 'Dad\u2019s red hat', text: 'It still smells of peppermint and boat.' }), helmet: it('hat', '*helmet', [.309, .265, .184]), straw: it('hat', 'hat_fedora', [.538, .401, .215], { p: 4 }), beret: it('hat', 'hat_flat', [.115, .046, .052], { name: 'Flat cap' }), earflap: it('hat', 'hat_sherpa', null, { name: 'Ear-flap hat' }), knit: it('hat', 'hat_knit', [.630, .572, .472], { name: 'Bobble hat', text: 'Knitted by somebody who ran out of patience near the top.' }), bucket: it('hat', 'hat_fish', [.147, .172, .110], { name: 'Fishing hat', text: 'Has never once caught a fish.' }), hidehat: it('hat', 'hat_sherpa', [.40, .215, .092], { p: 8, ...H.hidehat }),
  specs: it('eyes', 'eye_round', [.610, .467, .287]), dark: it('eyes', 'eye_dark', null), goggles: it('eyes', '*goggles', [.147, .084, .047]),
  mustard: it('top', 'top_hood', [.420, .245, .087], { have: 1, name: 'Mustard jacket', text: 'The one you were wearing when the boat went over.' }), gansey: it('top', 'top_gansey', [.036, .068, .139]), check: it('top', 'top_shirt', [.290, .056, .049], { p: 1, c2: [.025, .028, .037] }), green: it('top', 'top_hood', [.048, .098, .052]), black: it('top', 'top_coat', [.029, .032, .038], { p: 6 }), cream: it('top', 'top_gansey', [.538, .480, .380], { name: 'Cream jumper', text: 'Ona says it is not cream, it is sheep.' }), hidecoat: it('top', 'top_coat', [.40, .215, .092], { p: 8, plus: 'fr_top', ...H.hidecoat }),
  scarf: it('back', '*scarf', [.393, .054, .050]), cloak: it('back', '*cloak', [.023, .040, .096]), blue: it('back', '*scarf', [.051, .126, .250], { name: 'Sea-blue scarf', text: 'Long enough to share.' }), cow: it('back', '*scarf', [.62, .56, .46], { p: 9, name: 'The scarf with Blossom on it', text: 'A bandit\u2019s disguise. Knitted by a bandit\u2019s mother. There is a cow on it all the way round.' }), sail: it('back', '*scarf', [.596, .553, .459], { name: 'The village scarf', text: 'Old sail, seven rocks, one green dot. Everybody had a hand in it.', p: 7 }), hidecloak: it('back', '*cloak', [.40, .215, .092], { p: 8, ...H.hidecloak }),
  work: it('legs', 'leg_cargo', [.090, .084, .068], { have: 1, name: 'Work trousers', text: 'Six pockets. A goat has been in four of them.' }), cord: it('legs', 'leg_wool', [.147, .084, .047], { p: 2 }), patch: it('legs', 'leg_cargo', [.077, .095, .127], { p: 3, c2: [.315, .221, .127] }), night: it('legs', 'leg_wool', [.023, .024, .034]), wool: it('legs', 'leg_wool', [.330, .290, .225], { name: 'Tobba\u2019s wool trousers', text: 'Her sheep, her needles. They can stand up without you.' }), hidelegs: it('legs', 'leg_wool', [.40, .215, .092], { p: 8, plus: 'fr_leg', ...H.hidelegs }),
  brown: it('feet', 'foot_ankle', [.109, .059, .036], { have: 1, name: 'Old brown boots', text: 'They know the way home better than you do.' }), hobnail: it('feet', 'foot_tall', [.056, .037, .027]), redlace: it('feet', 'foot_ankle', [.078, .069, .062], { p: 5, c2: [.431, .050, .047] }), felt: it('feet', 'foot_winter', [.233, .201, .164]), hideboots: it('feet', 'foot_mocc', [.40, .215, .092], { p: 8, ...H.hideboots }) };
// How much cold each piece keeps out.
const WARM = { red: 1.6, helmet: .5, straw: .3, beret: .9, earflap: 2.8, knit: 2.2, bucket: .5, hidehat: 2.9, goggles: .8, mustard: 3, gansey: 3.3, check: 1.6, green: 3, black: 4.4, cream: 3.6, hidecoat: 6, scarf: 1.6, cloak: 2.4, blue: 2, sail: 1.8, hidecloak: 3.3, work: 1.4, cord: 2, patch: 1.5, night: 2.3, cow: 2.6, wool: 2.8, hidelegs: 3.2, brown: 1.5, hobnail: 1.7, redlace: 1.6, felt: 3.1, hideboots: 2.9 };
for (const k in WARDROBE) { const w = WARDROBE[k]; w.warm = WARM[k] || 0; if (W[k]) { w.name = w.name || W[k].name; w.text = w.text || W[k].text; } }
// Nothing on: long wool underwear, knitted by somebody who worried.
export const NONE = { top: it('top', 'top_under', [.60, .54, .43], { p: -1, name: 'Long wool vest', warm: .9 }), legs: it('legs', 'leg_under', [.60, .54, .43], { p: -1, name: 'Long johns', warm: .7 }), feet: it('feet', 'foot_under', [.34, .30, .26], { p: -1, name: 'Wool socks', warm: .5 }) };
// What the pedlar on the trail carries. Every piece helps you with something. gift: what it does, looked up with has().
const ped = (slot, mesh, c, gift, warm, cost, name, text, o = {}) => it(slot, mesh, c, { ped: 1, gift, warm, cost, life: 9000, name, text, ...o });
Object.assign(WARDROBE, {
  swift: ped('feet', 'foot_tall', [.150, .060, .030], 'swift', 2.4, 20, 'Post runner\u2019s boots', 'Made for somebody who carried letters over the mountain in one day. Running costs you a third less stamina.'),
  hush: ped('feet', 'foot_ankle', [.120, .110, .075], 'hush', 1.9, 16, 'Felt-soled shoes', 'You cannot hear yourself walk. Neither can the deer: animals notice you much later.'),
  storm: ped('back', '*cloak', [.055, .075, .060], 'storm', 3.4, 26, 'Lighthouse keeper\u2019s cloak', 'Waxed until water gives up. Rain and wind no longer make you cold.'),
  owl: ped('eyes', '*goggles', [.050, .058, .078], 'owl', .4, 18, 'Owl glasses', 'Ground by a clockmaker who hated candles. You see much more in the dark.'),
  otter: ped('top', 'top_coat', [.075, .050, .036], 'otter', 4.8, 28, 'Otter coat', 'Sleek on the outside, dry on the inside. Cold water hardly bothers you.', { p: 8, c2: [.05, .036, .028] }),
  cliff: ped('legs', 'leg_cargo', [.095, .105, .115], 'cliff', 1.9, 22, 'Cliff trousers', 'Double knees and a very quiet pocket. Your grip lasts longer on the wall.', { p: 3, c2: [.20, .16, .11] }),
  magpie: ped('hat', 'hat_fedora', [.034, .036, .048], 'magpie', .9, 18, 'Magpie hat', 'Shiny things wink at whoever wears it. You find one more of everything you pick up.'),
  steady: ped('hat', 'hat_flat', [.075, .092, .055], 'steady', 1.2, 16, 'Stalker\u2019s cap', 'The brim keeps the sun and the doubt out of your eyes. Your aim settles faster.') });
export const PEDLAR = ['swift', 'hush', 'storm', 'owl', 'otter', 'cliff', 'magpie', 'steady'];
// Does something you are wearing do this?
export const gifted = (on, g) => Object.values(on).some(k => k && WARDROBE[k] && WARDROBE[k].gift === g);
export const START = { hat: 'red', eyes: null, top: 'mustard', back: null, legs: 'work', feet: 'brown' };
export const owned0 = () => Object.keys(WARDROBE).filter(k => WARDROBE[k].have);
// Whatever was saved, make it something that can be worn.
export function fit(on, own) { const o = { ...START }; for (const [s] of SLOTS) if (on && on[s] !== undefined) { const k = on[s]; o[s] = k === null ? null : typeof k === 'string' && WARDROBE[k] && WARDROBE[k].slot === s && own.includes(k) ? k : START[s]; } return o; }

// ---------- the supporter pack: three outfits you can buy where the game is sold. They are looks and nothing else.
// They stay out of Object.keys(WARDROBE), so nobody is ever told there are more pieces to find, until they are owned.
const extra = (slot, mesh, c, name, text, o = {}) => it(slot, mesh, c, { pack: 1, name, text, ...o });
export const PACK = {
  oilhat: extra('hat', 'hat_fish', [.60, .30, .018], 'Yellow rain hat', 'The brim keeps my neck dry. My nose is on its own.'), oilcoat: extra('top', 'top_hood', [.56, .275, .014], 'Yellow oilskin', 'You can see me from the next island. That\u2019s the idea.', { p: 10 }),
  oillegs: extra('legs', 'leg_cargo', [.50, .245, .013], 'Oilskin trousers', 'They squeak. The fish hear me coming.', { p: 10 }), oilboots: extra('feet', 'foot_winter', [.045, .055, .06], 'Sea boots', 'Dry inside, up to the first wave that is taller than they are.'),
  marketcap: extra('hat', 'hat_flat', [.16, .13, .095], 'Market cap', 'I take it off to talk about prices.', { p: 1, c2: [.05, .035, .03] }), waistcoat: extra('top', 'top_shirt', [.56, .51, .42], 'Market-day waistcoat', 'For selling cheese to people who would like it cheaper.', { p: 14, c2: [.045, .085, .075] }),
  marketlegs: extra('legs', 'leg_wool', [.085, .062, .05], 'Good trousers', 'My other pair. No goat has been in these.', { p: 2 }), marketboots: extra('feet', 'foot_ankle', [.085, .022, .016], 'Polished boots', 'Polished once. It was a big day.'),
  wronghat: extra('hat', 'hat_knit', [.07, .16, .15], 'Hat from the leftover wool', 'Warm on one side. Warmer on the other.'), wrongjumper: extra('top', 'top_gansey', [.42, .13, .06], 'Jumper knitted wrong', 'Mum lost count at the left arm and pressed on.', { p: 13, c2: [.07, .16, .15] }),
  wronglegs: extra('legs', 'leg_wool', [.115, .10, .075], 'Barley trousers', 'Named for the colour. And for the barley.'), wrongscarf: extra('back', '*scarf', [.50, .33, .09], 'Scarf with no end', 'She was told to stop when it was long enough. Nobody said how long.') };
export const OUTFITS = [['oilskins', 'Yellow oilskins', { hat: 'oilhat', eyes: null, top: 'oilcoat', back: null, legs: 'oillegs', feet: 'oilboots' }], ['market', 'Market day', { hat: 'marketcap', eyes: null, top: 'waistcoat', back: null, legs: 'marketlegs', feet: 'marketboots' }], ['wrong', 'Knitted wrong', { hat: 'wronghat', eyes: null, top: 'wrongjumper', back: 'wrongscarf', legs: 'wronglegs', feet: 'brown' }]];
export function showPack(on) { for (const k in PACK) Object.defineProperty(WARDROBE, k, { value: PACK[k], enumerable: !!on, configurable: true, writable: true }); }
showPack(false);
// What the harbour knits for whoever comes down on skis: js/ski-keep.js. The pattern (11) is in js/wear.js.
WARDROBE.harbour = it('top', 'top_gansey', [.030, .058, .118], { p: 11, c2: [.58, .52, .42], warm: 4.6, name: 'The harbour jumper', text: 'One mountain, forty-three lanterns, thirty-one goats. Tobba counted them twice.' });
