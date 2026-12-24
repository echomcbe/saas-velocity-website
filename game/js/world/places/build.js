// Builds one place from its module. Runs in the worker, or on the main thread when workers are not allowed.
import { Builder } from './kit/mesh.js';
import { finish, thrift, transfers } from './kit/pack.js';
import { makeRooms, buildRoom } from './kit/rooms.js';
import { baked, farForm } from './kit/far.js';
import { MORE } from './far/more.js';
/** job: {file, key, far, seed, yaw, env:{...}, grid:{r, n, h}}  grid = ground heights around the place, relative to its own y */
export async function build(job) {
  if (job.room) { const own = job.room.o?.inside; return buildRoom(job.room, own ? (await import('./towns/' + own + '.js')).inside : null); } // a room with a shape of its own: see kit/rooms.js
  if (job.far) { const F = await baked(job.env?.id); if (F) { const B = new Builder(1, { far: true }); farForm(B, F); MORE[job.env.id]?.(B); return finish(B, { ao: 0, chunk: 0, cell: 3 }); } } // baked by tools/map/bake_far.mjs, already turned by the place's yaw; no file: the module's own far()
  const mod = await import('./' + job.file + '.js'), m = (job.key && mod[job.key]) || mod.default, g = job.grid, o = { far: !!job.far }, yaw = job.yaw || 0, cy = Math.cos(yaw), sy = Math.sin(yaw);
  if (g) o.ground = (lx, lz) => { const x = lx * cy + lz * sy, z = lz * cy - lx * sy, c = 2 * g.r / (g.n - 1), u = Math.min(g.n - 1.001, Math.max(0, (x + g.r) / c)), v = Math.min(g.n - 1.001, Math.max(0, (z + g.r) / c)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * g.n + i, h = g.h; return (h[k] * (1 - a) + h[k + 1] * a) * (1 - b) + (h[k + g.n] * (1 - a) + h[k + g.n + 1] * a) * b; };
  const B = new Builder(m.seed || 1, o); B.seed0 = m.seed || 1; B.env = job.env || {}; const go = () => (job.far ? m.far(B, job.env || {}) : m.build(B, job.env || {})); if (yaw) B.at(0, 0, 0, yaw, go); else go(); makeRooms(B);
  if (job.far) return finish(B, { ao: m.farAo ?? .7, chunk: 0, cell: 3, ...m.farFinish });
  const low = job.env?.quality === 'low', f = m.finish || {}, r = finish(B, low && (f.chunk ?? 64) === 64 ? { ...f, chunk: job.env.r > 150 ? 56 : 40 } : f); if (low) thrift(r.chunks); return r; // low quality: smaller pieces, ordered by size, see view.js
}
export { transfers };
