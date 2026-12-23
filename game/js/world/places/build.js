// Builds one place from its module. Runs in the worker, or on the main thread when workers are not allowed.
import { Builder } from './kit/mesh.js';
import { finish, transfers } from './kit/pack.js';
/** job: {file, key, far, seed, env:{...}, grid:{r, n, h}}  grid = ground heights around the place, relative to its own y */
export async function build(job) {
  const mod = await import('./' + job.file + '.js'), m = (job.key && mod[job.key]) || mod.default, g = job.grid, o = { far: !!job.far };
  if (g) o.ground = (x, z) => { const c = 2 * g.r / (g.n - 1), u = Math.min(g.n - 1.001, Math.max(0, (x + g.r) / c)), v = Math.min(g.n - 1.001, Math.max(0, (z + g.r) / c)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * g.n + i, h = g.h; return (h[k] * (1 - a) + h[k + 1] * a) * (1 - b) + (h[k + g.n] * (1 - a) + h[k + g.n + 1] * a) * b; };
  const B = new Builder(m.seed || 1, o); if (job.far) m.far(B, job.env || {}); else m.build(B, job.env || {});
  return finish(B, job.far ? { ao: m.farAo ?? .7, chunk: 0, cell: 3, ...m.farFinish } : m.finish || {});
}
export { transfers };
