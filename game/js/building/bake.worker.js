// Bakes bases off the main thread, one after the other.
import { bake, transfers } from './bake.js';
onmessage = (e) => { const { n, job } = e.data; try { const r = bake(job); postMessage({ n, r }, [...new Set(transfers(r))]); } catch (err) { postMessage({ n, err: String(err?.stack || err) }); } };
postMessage({ ready: 1 });
