// Builds places off the main thread, one after the other.
import { build, transfers } from './build.js';
let line = Promise.resolve();
onmessage = (e) => { const { n, job } = e.data; line = line.then(async () => { try { const r = await build(job); postMessage({ n, r }, transfers(r)); } catch (err) { postMessage({ n, err: String(err?.stack || err) }); } }); };
postMessage({ ready: 1 });
