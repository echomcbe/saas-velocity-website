// Everything that can land on the tortilla. r: size in metres. roll: how freely it rolls. one / many: how it reads on the receipt.
const list = [
  ['tomato', .5, 1, 'tomato', 'tomatoes'], ['cheese', .52, .3, 'cheese wedge', 'cheese wedges'], ['lettuce', .58, .6, 'lettuce', 'lettuces'], ['avocado', .5, .7, 'avocado', 'avocados'], ['corn', .52, .8, 'corn cob', 'corn cobs'], ['mushroom', .5, .3, 'mushroom', 'mushrooms'],
  ['egg', .45, .9, 'egg', 'eggs'], ['shrimp', .5, .4, 'shrimp', 'shrimps'], ['broccoli', .55, .4, 'broccoli', 'broccolis'], ['donut', .52, .9, 'doughnut', 'doughnuts'], ['icecream', .55, .3, 'ice cream', 'ice creams'], ['burger', .58, .5, 'burger', 'burgers'], ['pineapple', .6, .6, 'pineapple', 'pineapples'], ['fish', .58, .3, 'fish', 'fish'],
  ['boot', .55, .2, 'old boot', 'old boots'], ['sock', .5, .2, 'stinky sock', 'stinky socks'], ['clock', .52, .7, 'alarm clock', 'alarm clocks'], ['duck', .52, .3, 'rubber duck', 'rubber ducks'], ['tyre', .58, 1, 'tyre', 'tyres'], ['cactus', .55, .3, 'cactus', 'cactuses'], ['teapot', .55, .4, 'teapot', 'teapots'], ['paper', .48, 1, 'toilet roll', 'toilet rolls'], ['guitar', .66, .2, 'guitar', 'guitars'], ['gnome', .58, .2, 'garden gnome', 'garden gnomes'], ['bowling', .52, 1, 'bowling ball', 'bowling balls'], ['trophy', .55, .3, 'trophy', 'trophies'],
  ['coin', .42, 1, 'coin', 'coins'], ['chilli', .55, .3, 'exploding chilli', 'exploding chillies'], ['sauce', .58, .3, 'cheese sauce', 'cheese sauces'], ['star', .55, .4, 'golden avocado', 'golden avocados'],
];
export const THINGS = {}; for (const [id, r, roll, one, many] of list) THINGS[id] = { id, r, roll, one, many };
export const FOOD = ['tomato', 'cheese', 'lettuce', 'avocado', 'corn', 'mushroom', 'egg', 'shrimp', 'broccoli', 'donut', 'icecream', 'burger', 'pineapple', 'fish'], JUNK = ['boot', 'sock', 'clock', 'duck', 'tyre', 'cactus', 'teapot', 'paper', 'guitar', 'gnome', 'bowling', 'trophy'];
export const count = (id, n) => `${n} ${n === 1 ? THINGS[id].one : THINGS[id].many}`;

// The giants. look: colours and features. yum / yuck: what they say.
export const GIANTS = [
  { name: 'Blob', wants: ['tomato', 'cheese', 'lettuce'], hates: ['boot'], look: { skin: '#4da3ff', dark: '#2b7ddf', eyes: 1, horns: 0, teeth: 2 }, yum: 'Blob is so full. Blob is so happy.', yuck: 'Blob found a boot.', sky: 0 },
  { name: 'Gertrude', wants: ['avocado', 'corn', 'cheese'], hates: ['sock', 'clock'], look: { skin: '#ff86b8', dark: '#e35a95', eyes: 2, horns: 2, teeth: 4, bow: 1 }, yum: 'Simply divine, darling.', yuck: 'Gertrude would like the manager.', sky: 1 },
  { name: 'Stinky Steve', wants: ['sock', 'boot'], hates: ['broccoli', 'tomato'], look: { skin: '#8fce4c', dark: '#64a52c', eyes: 3, horns: 1, teeth: 3 }, yum: 'Mmm. Aged like fine sock.', yuck: 'Vegetables? In MY taco?', sky: 2 },
  { name: 'Sprinkles', wants: ['donut', 'icecream'], hates: ['broccoli', 'fish'], look: { skin: '#c48bff', dark: '#9a5fe0', eyes: 2, horns: 1, teeth: 2 }, yum: 'Pudding taco! PUDDING TACO!', yuck: 'Sprinkles tasted something healthy.', sky: 3 },
  { name: 'Bathtime Barb', wants: ['duck', 'paper'], hates: ['cactus', 'tyre'], look: { skin: '#34cdbd', dark: '#17a195', eyes: 2, horns: 0, teeth: 1, bow: 1 }, yum: 'Squeaky clean. Burp.', yuck: 'Something prickly went down.', sky: 1 },
  { name: 'Captain Gulp', wants: ['fish', 'shrimp'], hates: ['burger', 'clock', 'boot'], look: { skin: '#ff8f45', dark: '#dc6a22', eyes: 1, horns: 2, teeth: 5 }, yum: 'Arr. Tastes like the sea.', yuck: 'The captain walks away from the table.', sky: 0 },
  { name: 'Professor Munch', wants: ['clock', 'teapot'], hates: ['donut', 'egg'], look: { skin: '#6f7cf0', dark: '#4a56c8', eyes: 4, horns: 0, teeth: 2 }, yum: 'Fascinating. A little ticky.', yuck: 'The professor gives it an F.', sky: 4 },
  { name: 'Rocky', wants: ['guitar', 'trophy'], hates: ['paper', 'duck', 'sock'], look: { skin: '#f2575f', dark: '#c93540', eyes: 2, horns: 3, teeth: 4 }, yum: 'That taco ROCKS.', yuck: 'Rocky wants an encore. A better one.', sky: 2 },
  { name: 'Granny Grumble', wants: ['gnome', 'cactus', 'mushroom'], hates: ['burger', 'icecream'], look: { skin: '#b7a0e8', dark: '#8d73c9', eyes: 2, horns: 1, teeth: 1, bow: 1 }, yum: 'Just like the garden used to taste.', yuck: 'Granny is not angry. Just disappointed.', sky: 3 },
  { name: 'Big Lou', wants: ['bowling', 'tyre', 'burger'], hates: ['lettuce', 'broccoli', 'egg'], look: { skin: '#ffc23d', dark: '#e09a10', eyes: 3, horns: 2, teeth: 3 }, yum: 'STRIKE!', yuck: 'Big Lou does not do salad.', sky: 4 },
];
