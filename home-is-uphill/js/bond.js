// How the three people you keep meeting feel about you. Only the rules; what they say is in words-mates.js.
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const MATES = ['ivar', 'gro', 'kaja'];
export const LAST = { ivar: 4, gro: 4, kaja: 3 };
// d: how much they like you. n: how many evenings are behind you. f: what they remember. e: the ending you gave the song. at: the night a bet was made. g: the last evening whose present has been handed over.
export const bond = (t, id) => (t && t.bond || {})[id];
export const mood = b => !b || !b.n ? '' : b.d > 1 ? 'friend' : b.d < -1 ? 'rival' : b.d < 0 ? 'sore' : 'known';
export const kept = (t, id, f) => { const b = bond(t, id); return !!b && b.f.includes(f); };
// For the save file: only what the game itself could have written.
export function clean(v) {
  const o = {}, int = (q, lo, hi) => Number.isFinite(q) ? clamp(Math.floor(q), lo, hi) : 0; if (!v || typeof v !== 'object') return o;
  for (const id of MATES) { const b = v[id]; if (!b || typeof b !== 'object') continue; o[id] = { n: int(b.n, 0, LAST[id]), d: int(b.d, -9, 9), at: int(b.at, 0, 99999), g: int(b.g, 0, LAST[id]), f: Array.isArray(b.f) ? [...new Set(b.f.filter(q => ['bet', 'bet2', 'quiet', 'dare', 'tune', 'wax', 'shot'].includes(q)))] : [], e: ['lamp', 'goat', 'open'].includes(b.e) ? b.e : '' }; } return o;
}
