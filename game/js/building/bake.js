// Turns the parts of a base into finished geometry: shape, soft shade, lamp light, and daylight that comes in through the windows. Runs in the worker, or here when workers are not allowed.
import { finish, transfers } from '../world/places/kit/pack.js';
import { compose, rooms, Plan } from './compose.js';

const { hypot, sqrt, min, max } = Math;
/** Writes how much daylight reaches each point inside a room into the spare fourth channel of the lamp colour. */
function daylight(c, R, off) {
  const L = (c.L ||= new Uint8Array(c.n * 4)), P = c.P, N = c.N, ox = off ? off.pos[0] : 0, oy = off ? off.pos[1] : 0, oz = off ? off.pos[2] : 0, cs = off ? Math.cos(off.yaw) : 1, sn = off ? Math.sin(off.yaw) : 0;
  for (let i = 0; i < c.n; i++) {
    const lx = P[i * 3], lz = P[i * 3 + 2], x = ox + lx * cs + lz * sn, y = oy + P[i * 3 + 1], z = oz - lx * sn + lz * cs, mx = N[i * 4] / 127, ny = N[i * 4 + 1] / 127, mz = N[i * 4 + 2] / 127, nx = mx * cs + mz * sn, nz = -mx * sn + mz * cs, r = R.find(x + nx * .3, y + ny * .3, z + nz * .3); if (!r) { L[i * 4 + 3] = 0; continue; }
    let v = r.open ? .05 : .13; if (!r.open) for (const w of r.lights) { const dx = w.x - x, dy = w.y - y, dz = w.z - z, d = hypot(dx, dy, dz) + .01; if (d > 11) continue; const front = max(0, (w.nx * dx + w.nz * dz) / d), face = max(.18, (nx * dx + ny * dy + nz * dz) / d * .75 + .25); v += w.s * (.25 + .75 * front) * face * .85 / (1 + d * d * .16); }
    L[i * 4 + 3] = 255 * sqrt(min(1, v * .8));
  }
}
const hash = (c) => { let h = 2166136261 ^ c.n; for (const k of ['P', 'C', 'L', 'I', 'T']) { const a = c[k]; if (!a) continue; const b = a instanceof Uint8Array ? a : new Uint8Array(a.buffer, a.byteOffset, a.byteLength), s = b.length > 20000 ? 3 : 1; for (let i = 0; i < b.length; i += s) h = Math.imul(h ^ b[i], 16777619); } return `${c.kind}${c.lod}:${c.n}:${h >>> 0}`; };
/** job: {parts, have: names of the pieces the game already shows, o: finish options}. Pieces that did not change come back as a name only. */
export function bake(job) {
  const B = compose(job.parts), r = finish(B, { cell: .45, chunk: 12, floorY: null, ao: .82, ...job.o }), R = rooms(new Plan(job.parts)), have = new Set(job.have || []);
  const each = (c, off) => { if (c.kind === 'solid' || c.kind === 'leaf') daylight(c, R, off); const id = hash(c); return have.has(id) ? { id, lo: c.lo, hi: c.hi, lod: c.lod, kind: c.kind } : Object.assign(c, { id }); };
  r.chunks = r.chunks.map((c) => each(c)); r.movers = r.movers.map((m) => ({ ...m, parts: m.parts.map((c) => each(c, m)) })); r.n = job.n; return { chunks: r.chunks, movers: r.movers, lamps: r.lamps, tris: r.tris, n: r.n };
}
export { transfers };

/** Queue in front of the worker. */
export class Baker {
  constructor() { this.jobs = new Map(); this.n = 0; try { this.w = new Worker(new URL('./bake.worker.js', import.meta.url), { type: 'module' }); this.w.onmessage = (e) => { const d = e.data; if (d.ready) { this.ok = true; return; } const j = this.jobs.get(d.n); if (!j) return; this.jobs.delete(d.n); if (d.err) { console.warn(d.err); this.here(j); } else j.done(d.r); }; this.w.onerror = (e) => { e.preventDefault?.(); this.alone(); }; } catch (e) { this.w = null; } }
  here(j) { setTimeout(() => { try { j.done(bake(j.job)); } catch (e) { console.error(e); j.done(null); } }, 0); }
  alone() { this.w = null; for (const j of this.jobs.values()) this.here(j); this.jobs.clear(); }
  ask(job) { return new Promise((done) => { const j = { job, done }; if (!this.w) { this.here(j); return; } const n = ++this.n; this.jobs.set(n, j); this.w.postMessage({ n, job }); }); }
  dispose() { this.w?.terminate(); this.jobs.clear(); }
}
