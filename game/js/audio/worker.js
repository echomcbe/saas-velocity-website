// Draws sounds away from the game's own thread so that no frame ever waits for them.
import { make } from './make.js';
import { setSizes } from './voice.js';
import { plan } from './plan.js';
onmessage = (e) => {
  const q = e.data; if (q.sizes) { setSizes(q.sizes); return; } if (q.plan) { let r = null; try { r = plan(q.plan, q.alt); } catch (x) { r = { err: String(x?.stack || x) }; } postMessage({ plan: q.plan, alt: q.alt, r }); return; }
  let s = null, err = ''; try { s = make(q.key); } catch (x) { err = String(x?.stack || x); } const ch = s?.ch || []; postMessage({ key: q.key, err, sr: s?.sr, loop: s?.loop, info: s?.info, ch }, ch.map((c) => c.buffer));
};
