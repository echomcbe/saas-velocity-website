// Every apostrophe and quotation mark in the story, drawn the way a printer draws it. Runs once, before anything is said,
// so that the word files can be typed on any keyboard.
import * as w0 from './words.js'; import * as w1 from './words-camps.js'; import * as w2 from './words-hill.js'; import * as w3 from './words-lift.js'; import * as w4 from './words-lives.js'; import * as w5 from './words-mates.js'; import * as w6 from './words-more.js'; import * as w7 from './words-open.js'; import * as w8 from './words-raft.js'; import * as w9 from './words-sea.js'; import * as w10 from './words-shop.js'; import * as w11 from './words-ski.js'; import * as w12 from './words-sky.js'; import * as w13 from './words-swim.js'; import * as w14 from './words-tam.js'; import * as w15 from './words-way.js'; import * as w16 from './words-wild.js';
export const curl = s => s.replace(/(^|[\s([\u2014-])"/g, '$1\u201c').replace(/"/g, '\u201d').replace(/(^|[\s([\u201c\u2014-])'(?=\S)/g, '$1\u2018').replace(/'/g, '\u2019');
const seen = new Set();
function walk(o) { if (!o || typeof o !== 'object' || seen.has(o)) return; seen.add(o); for (const k of Object.keys(o)) { const v = o[k]; if (typeof v === 'string') { if (/['"]/.test(v)) o[k] = curl(v); } else walk(v); } }
for (const m of [w0, w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16]) for (const k of Object.keys(m)) walk(m[k]);
