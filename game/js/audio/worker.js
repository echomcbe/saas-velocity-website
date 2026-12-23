// Draws sounds away from the game's own thread so that no frame ever waits for them.
import { make } from './make.js';
onmessage = (e) => { const { id, key } = e.data; let s = null, err = ''; try { s = make(key); } catch (x) { err = String(x?.stack || x); } const ch = s?.ch || []; postMessage({ id, key, err, sr: s?.sr, loop: s?.loop, info: s?.info, ch }, ch.map((c) => c.buffer)); };
