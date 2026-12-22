// What the game remembers on this device.
import { PJS, HATS, FEET, START } from './hero.js';
const KEY = 'mountmonday.v1', num = (v, d, lo = 0, hi = 1e9) => (Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : d), int = (...a) => Math.floor(num(...a));
export const SHELF = { pj: PJS, hat: HATS, feet: FEET };
export const fresh = () => ({ beans: 0, snooze: 1, best: 0, falls: 0, far: 0, wins: 0, fast: 0, time: 0, rung: [], own: { pj: ['classic'], hat: ['cap', 'none'], feet: ['slip'] }, wear: { ...START }, music: true, sound: true, sens: 1, flip: false, calm: false, film: false, tips: {}, run: null, q: -1 });
export function load() {
  const d = fresh(); let q; try { q = JSON.parse(localStorage.getItem(KEY)); } catch (e) { /* start fresh */ } if (!q || typeof q !== 'object') return d;
  for (const k of ['beans', 'snooze', 'falls', 'wins']) d[k] = int(q[k], d[k]); for (const k of ['best', 'far', 'fast', 'time']) d[k] = num(q[k], 0); for (const k of ['music', 'sound']) d[k] = q[k] !== false; for (const k of ['flip', 'calm', 'film']) d[k] = !!q[k]; d.sens = num(q.sens, 1, .3, 2.5); d.q = int(q.q, -1, -1, 4); if (Array.isArray(q.rung)) d.rung = q.rung.filter(s => typeof s === 'string'); if (q.tips && typeof q.tips === 'object') d.tips = q.tips;
  for (const k in SHELF) { if (q.own && Array.isArray(q.own[k])) d.own[k] = [...new Set([...d.own[k], ...q.own[k].filter(s => SHELF[k][s])])]; if (q.wear && d.own[k].includes(q.wear[k])) d.wear[k] = q.wear[k]; }
  const r = q.run; if (r && Array.isArray(r.p) && r.p.length === 4 && r.p.every(Number.isFinite)) d.run = { p: r.p, t: num(r.t, 0), falls: int(r.falls, 0), beans: Array.isArray(r.beans) ? r.beans.filter(Number.isInteger) : [], bells: Array.isArray(r.bells) ? r.bells.filter(s => typeof s === 'string') : [], best: num(r.best, 0), ghosts: Array.isArray(r.ghosts) ? r.ghosts.map(unpack).filter(Boolean) : [] }; return d;
}
export function store(d) { try { const c = { ...d }; if (d.run) c.run = { ...d.run, ghosts: d.run.ghosts.map(pack) }; localStorage.setItem(KEY, JSON.stringify(c)); return true; } catch (e) { return false; } }       // private windows: play on without saving
// A past self is about 200 moments. Whole numbers keep it small.
const S = [50, 50, 50, 100, 1, 20, 100]; export const pack = g => ({ f: Math.round(g.fallen * 10) / 10, t: g.tape.flatMap(r => S.map((s, i) => Math.round(r[i] * s))) });
export function unpack(q) { if (!q || !Array.isArray(q.t) || q.t.length < 7 * 40 || q.t.length > 7 * 400 || !q.t.every(Number.isFinite)) return null; const tape = []; for (let i = 0; i + 6 < q.t.length; i += 7) tape.push([...S.map((s, k) => q.t[i + k] / s), i / 140]); return { tape, fallen: num(q.f, 10) }; }
