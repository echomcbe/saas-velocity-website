// One new wall a day, the same for everybody. The date decides everything.
import { stretch, rng } from './rules.js';
const MIX = [{ jug: 3, small: 4 }, { jug: 3, small: 3, left: 2, right: 2 }, { jug: 3, small: 3, loose: 3 }, { jug: 2, small: 4, left: 2, right: 2 }, { jug: 2, small: 3, warm: 2, ice: 4 }, { jug: 2, small: 4, loose: 3, left: 1, right: 1 }, { jug: 2, small: 3, warm: 2, ice: 3, left: 1, right: 1 }], Y = [1.55, 6.9, 12.2];
export const today = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
export const yesterday = k => { const [y, m, d] = k.split('-').map(Number); return today(new Date(y, m - 1, d - 1)); };
export const long = k => { const [y, m, d] = k.split('-').map(Number); return d + ' ' + ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m - 1]; };
export async function daily(key, rest = () => new Promise(r => setTimeout(r))) {
  const n = [...key].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7), r = rng(n), wall = Math.floor(r() * 3), xs = [0, 1, 2].map(() => Math.round((r() * 4.4 - 2.2) * 100) / 100), holds = xs.map((x, i) => ({ x, y: Y[i], t: 'rest' })), parts = []; let best = 0, mix = Math.floor(r() * MIX.length); if (wall === 2 && mix < 4) mix += 3;
  for (let j = 0; j < 2; j++) { let top = null; for (let k = 0; k < 400 && !(top && k >= 14); k++) { const loose = k > 60; const b = stretch(holds[j], holds[j + 1], { mix: k > 200 ? { jug: 3, small: 2 } : MIX[mix], count: 22 + j * 3, min: loose ? 6 : 8, max: 18, tries: 14, deep: 9000, seed: n + j * 5000 + k }); if (b && (!top || b.score > top.score)) top = b; if (k % 4 === 3) await rest(); } if (!top) return null; const at = holds.length; holds.push(...top.holds); parts.push([at, holds.length]); best += top.sol; mix = (mix + 1) % MIX.length; }
  return { name: 'daily', key, wall, holds, ledges: [0, 1, 2], parts, best };
}
