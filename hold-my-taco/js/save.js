// What the game remembers on this device.
const KEY = 'holdmytaco.v1', fresh = () => ({ coins: 0, order: 1, up: { grip: 0, reach: 0, tips: 0 }, shell: 'classic', shells: ['classic'], fed: {}, best: 0, sound: true, tips: {}, day: { on: 0, best: 0, stars: 0 }, runs: 0 });
export const MAXUP = 15; const num = (v, d, lo = 0, hi = 1e9) => (Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : d), int = (...a) => Math.floor(num(...a));
export function load() {
  const d = fresh(); let q; try { q = JSON.parse(localStorage.getItem(KEY)); } catch (e) { /* start fresh */ } if (!q || typeof q !== 'object') return d;
  d.coins = int(q.coins, 0); d.order = int(q.order, 1, 1, 9999); d.best = int(q.best, 0); d.runs = int(q.runs, 0); d.sound = q.sound !== false; for (const k in d.up) d.up[k] = int(q.up && q.up[k], 0, 0, MAXUP);
  if (Array.isArray(q.shells)) d.shells = [...new Set(['classic', ...q.shells.filter(s => typeof s === 'string')])]; if (d.shells.includes(q.shell)) d.shell = q.shell; if (q.tips && typeof q.tips === 'object') d.tips = q.tips; if (q.fed && typeof q.fed === 'object') for (const k in q.fed) d.fed[k] = int(q.fed[k], 0, 0, 3); if (q.day && typeof q.day === 'object') d.day = { on: int(q.day.on, 0), best: int(q.day.best, 0), stars: int(q.day.stars, 0, 0, 3) }; return d;
}
export function store(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) { /* private mode: play on without saving */ } }
