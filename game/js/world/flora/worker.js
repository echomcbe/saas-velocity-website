// Makes plant meshes beside the game. Gets { n, id, lod }, answers { n, d } with the lists of build.js. { paint: px } asks for the painted textures.
import { KINDS, buildData } from './kinds.js';
import { paintLeaves, paintSurfaces } from './paint.js';
import './trees_wood.js'; import './trees_wild.js'; import './trees_strange.js'; import './plants.js'; import './plants_food.js'; import './rocks.js'; import './wonders.js'; import './giants.js'; import './trees_old.js'; import './trees_forest.js'; import './trees_forest2.js'; import './trees_forest3.js'; import './trees_forest4.js';

onmessage = (e) => { if (e.data.paint) { let a = null, b = null; try { a = paintLeaves(e.data.paint); b = paintSurfaces(); } catch (err) { a = null; } postMessage({ leaves: a, stone: b }, a ? [a.buffer, b.buffer] : []); return; } const { n, id, lod } = e.data; let d = null; try { if (KINDS[id] || (id.endsWith('~') && KINDS[id.slice(0, -1)]?.gather)) d = buildData(id, lod); } catch (err) { d = null; } postMessage({ n, d }, d ? [d.position, d.normal, d.uv, d.aA, d.aB, d.aK, d.aX, d.index, d.aD, d.aW].filter(Boolean).map((a) => a.buffer) : []); };
