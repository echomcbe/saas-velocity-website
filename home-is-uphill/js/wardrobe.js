// Everything there is to wear. No drawing here, so it can be tested on its own.
import X from './words-more.js';
const W = X.wear;
export const SLOTS = [['hat', 'Hats'], ['eyes', 'Glasses'], ['top', 'Jackets and jumpers'], ['back', 'Around the neck'], ['legs', 'Trousers'], ['feet', 'Boots']];
// mesh: which part to show. c: its colour. p: the pattern. have: owned from the start.
const it = (slot, mesh, c, o = {}) => ({ slot, mesh, c, p: 0, c2: [0, 0, 0], ...o });
export const WARDROBE = {
  red: it('hat', 'hat_beanie', [.246, .035, .032], { have: 1, name: 'Dad\u2019s red hat', text: 'It still smells of peppermint and boat.' }), helmet: it('hat', '*helmet', [.309, .265, .184]), straw: it('hat', 'hat_fedora', [.538, .401, .215], { p: 4 }), beret: it('hat', 'hat_flat', [.115, .046, .052], { name: 'Flat cap' }), earflap: it('hat', 'hat_sherpa', null, { name: 'Ear-flap hat' }), knit: it('hat', 'hat_knit', [.630, .572, .472], { name: 'Bobble hat', text: 'Knitted by somebody who ran out of patience near the top.' }), bucket: it('hat', 'hat_fish', [.147, .172, .110], { name: 'Fishing hat', text: 'Has never once caught a fish.' }),
  specs: it('eyes', 'eye_round', [.610, .467, .287]), dark: it('eyes', 'eye_dark', null), goggles: it('eyes', '*goggles', [.147, .084, .047]),
  mustard: it('top', 'top_hood', [.420, .245, .087], { have: 1, name: 'Mustard jacket', text: 'The one you were wearing when the boat went over.' }), gansey: it('top', 'top_gansey', [.036, .068, .139]), check: it('top', 'top_shirt', [.290, .056, .049], { p: 1, c2: [.025, .028, .037] }), green: it('top', 'top_hood', [.048, .098, .052]), black: it('top', 'top_coat', [.029, .032, .038], { p: 6 }), cream: it('top', 'top_gansey', [.538, .480, .380], { name: 'Cream jumper', text: 'Ona says it is not cream, it is sheep.' }),
  scarf: it('back', '*scarf', [.393, .054, .050]), cloak: it('back', '*cloak', [.023, .040, .096]), blue: it('back', '*scarf', [.051, .126, .250], { name: 'Sea-blue scarf', text: 'Long enough to share.' }), sail: it('back', '*scarf', [.596, .553, .459], { name: 'The village scarf', text: 'Old sail, seven rocks, one green dot. Everybody had a hand in it.', p: 7 }),
  work: it('legs', 'leg_cargo', [.090, .084, .068], { have: 1, name: 'Work trousers', text: 'Six pockets. A goat has been in four of them.' }), cord: it('legs', 'leg_wool', [.147, .084, .047], { p: 2 }), patch: it('legs', 'leg_cargo', [.077, .095, .127], { p: 3, c2: [.315, .221, .127] }), night: it('legs', 'leg_wool', [.023, .024, .034]),
  brown: it('feet', 'foot_ankle', [.109, .059, .036], { have: 1, name: 'Old brown boots', text: 'They know the way home better than you do.' }), hobnail: it('feet', 'foot_tall', [.056, .037, .027]), redlace: it('feet', 'foot_ankle', [.078, .069, .062], { p: 5, c2: [.431, .050, .047] }), felt: it('feet', 'foot_winter', [.233, .201, .164]) };
for (const k in WARDROBE) { const w = WARDROBE[k]; if (W[k]) { w.name = w.name || W[k].name; w.text = w.text || W[k].text; } }
export const START = { hat: 'red', eyes: null, top: 'mustard', back: null, legs: 'work', feet: 'brown' };
export const owned0 = () => Object.keys(WARDROBE).filter(k => WARDROBE[k].have);
// Whatever was saved, make it something that can be worn.
export function fit(on, own) { const o = { ...START }; for (const [s] of SLOTS) if (on && on[s] !== undefined) { const k = on[s]; o[s] = k === null ? (s === 'top' || s === 'legs' || s === 'feet' ? START[s] : null) : WARDROBE[k] && WARDROBE[k].slot === s && own.includes(k) ? k : START[s]; } return o; }

// ---------- the supporter pack: three outfits you can buy where the game is sold. They are looks and nothing else.
// They stay out of Object.keys(WARDROBE), so nobody is ever told there are more pieces to find, until they are owned.
const extra = (slot, mesh, c, name, text, o = {}) => it(slot, mesh, c, { pack: 1, name, text, ...o });
export const PACK = {
  oilhat: extra('hat', 'hat_fish', [.60, .30, .018], 'Yellow rain hat', 'The brim keeps my neck dry. My nose is on its own.'), oilcoat: extra('top', 'top_hood', [.56, .275, .014], 'Yellow oilskin', 'You can see me from the next island. That\u2019s the idea.', { p: 10 }),
  oillegs: extra('legs', 'leg_cargo', [.50, .245, .013], 'Oilskin trousers', 'They squeak. The fish hear me coming.', { p: 10 }), oilboots: extra('feet', 'foot_winter', [.045, .055, .06], 'Sea boots', 'Dry inside, up to the first wave that is taller than they are.'),
  marketcap: extra('hat', 'hat_flat', [.16, .13, .095], 'Market cap', 'I take it off to talk about prices.', { p: 1, c2: [.05, .035, .03] }), waistcoat: extra('top', 'top_shirt', [.56, .51, .42], 'Market-day waistcoat', 'For selling cheese to people who would like it cheaper.', { p: 8, c2: [.045, .085, .075] }),
  marketlegs: extra('legs', 'leg_wool', [.085, .062, .05], 'Good trousers', 'My other pair. No goat has been in these.', { p: 2 }), marketboots: extra('feet', 'foot_ankle', [.085, .022, .016], 'Polished boots', 'Polished once. It was a big day.'),
  wronghat: extra('hat', 'hat_knit', [.07, .16, .15], 'Hat from the leftover wool', 'Warm on one side. Warmer on the other.'), wrongjumper: extra('top', 'top_gansey', [.42, .13, .06], 'Jumper knitted wrong', 'Mum lost count at the left arm and pressed on.', { p: 9, c2: [.07, .16, .15] }),
  wronglegs: extra('legs', 'leg_wool', [.115, .10, .075], 'Barley trousers', 'Named for the colour. And for the barley.'), wrongscarf: extra('back', '*scarf', [.50, .33, .09], 'Scarf with no end', 'She was told to stop when it was long enough. Nobody said how long.') };
export const OUTFITS = [['oilskins', 'Yellow oilskins', { hat: 'oilhat', eyes: null, top: 'oilcoat', back: null, legs: 'oillegs', feet: 'oilboots' }], ['market', 'Market day', { hat: 'marketcap', eyes: null, top: 'waistcoat', back: null, legs: 'marketlegs', feet: 'marketboots' }], ['wrong', 'Knitted wrong', { hat: 'wronghat', eyes: null, top: 'wrongjumper', back: 'wrongscarf', legs: 'wronglegs', feet: 'brown' }]];
export function showPack(on) { for (const k in PACK) Object.defineProperty(WARDROBE, k, { value: PACK[k], enumerable: !!on, configurable: true, writable: true }); }
showPack(false);
