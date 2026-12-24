// All ring designs, one file for each class.
import { fire } from './fire.js';
import { water } from './water.js';
import { ice } from './ice.js';
import { earth } from './earth.js';
import { leaf } from './leaf.js';
import { magic } from './magic.js';
import { sky } from './sky.js';
import { electric } from './electric.js';
import { fairy } from './fairy.js';
import { dark } from './dark.js';
import { light } from './light.js';
import { poison } from './poison.js';
import { bonus } from './bonus.js';
import { myth } from './myth.js';
import { signed } from './mark.js';
const ALL = { ...fire, ...water, ...ice, ...earth, ...leaf, ...magic, ...sky, ...electric, ...fairy, ...dark, ...light, ...poison, ...bonus, ...myth };
/** every ring of the Ringmaker, with his thumb in it (mark.js) */
export const DESIGNS = { ...Object.fromEntries(Object.entries(ALL).map(([id, fn]) => [id, signed(fn)])) };
