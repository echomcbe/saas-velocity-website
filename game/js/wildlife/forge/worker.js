// Builds the animals away from the main thread, so that nothing ever stops while a new kind walks into view.
import { build } from './pack.js';
onmessage = (e) => { const { n, id, lod, size } = e.data; try { const [m, list] = build(id, lod, size); postMessage({ n, m }, list); } catch (err) { postMessage({ n, error: String(err?.stack || err) }); } };
postMessage({ up: true });
