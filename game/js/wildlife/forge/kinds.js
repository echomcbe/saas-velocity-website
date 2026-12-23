// Every body shape by name, and how it moves. forge(shape, lod, size) gives plain arrays; no three.js here, so it also runs in a worker.
import { bird, BIRDS } from './birds.js';
import { beast, BEASTS } from './beasts.js';
import { fish, FISHES, COATS } from './fishes.js';
import { ODDS } from './odd.js';
import { PART } from './mesh.js';
import { hex } from './paint.js';
const MOVES = { hopper: 'dumple snowbun', frog: 'olivet', quad: 'rasher acornet cheesel dateling muffet', crawl: 'girkin pieback', paddle: 'tartlet', crab: 'crumbcrab', nip: 'nipper', snail: 'bunsnail', squid: 'fritterling', jelly: 'wobblet', ray: 'crepeling', upright: 'twistle', flat: 'naanet', eel: 'noodler noodlet lasagnel' };
const moveOf = {}; for (const m in MOVES) for (const k of MOVES[m].split(' ')) moveOf[k] = m;
const specOf = (id) => { if (BIRDS[id]) return [bird, BIRDS[id](), 'bird']; if (BEASTS[id]) return [beast, BEASTS[id](), moveOf[id] || 'quad']; if (FISHES[id]) return [fish, FISHES[id](), moveOf[id] || 'fish']; if (ODDS[id]) { const S = ODDS[id](); return [S.build, S, moveOf[id]]; } const c = COATS[id]; if (!c) throw new Error('no animal shape ' + id); const [f, S, m] = specOf(c.from); Object.assign(S, c.set || {}); if (c.set?.fat) S.prof = S.prof.map((p) => [p[0], ...p.slice(1).map((x) => x * c.set.fat)]);
  if (c.paint) S.paint = c.paint; if (c.grade) { const [h, sat, light] = c.grade, t = hex(h), was = S.paint; S.paint = (o, x) => { was(o, x); const l = (o.r * 0.35 + o.g * 0.5 + o.b * 0.15), k = light * 1.12; o.r = Math.min(1, (l + (o.r - l) * sat) * t[0] * k); o.g = Math.min(1, (l + (o.g - l) * sat) * t[1] * k); o.b = Math.min(1, (l + (o.b - l) * sat) * t[2] * k); }; } return [f, S, m]; };
export const SHAPES = [...Object.keys(BIRDS), ...Object.keys(BEASTS), ...Object.keys(FISHES), ...Object.keys(ODDS), ...Object.keys(COATS)];
export function forge(id, lod = 0, size = 512) { const [f, S, move] = specOf(id), m = f(S, lod, size); m.move = move; m.unit = S.size || S.L; let a = 1e9, b = -1e9, c = 1e9, d = -1e9, w = 0; for (let i = 0; i < m.pos.length; i += 3) { a = Math.min(a, m.pos[i + 2]); b = Math.max(b, m.pos[i + 2]); c = Math.min(c, m.pos[i + 1]); d = Math.max(d, m.pos[i + 1]); w = Math.max(w, Math.abs(m.pos[i])); } m.box = { z0: a, z1: b, y0: c, y1: d, x: w }; return m; }
export { PART };
