// Warm stones. One in your pocket, and when the mountain gets the better of you, you get up again where you are, not at the last fire.
// A few are yours from the start and new fires give more. They can also be bought. They are kept outside the journey, so a new game never eats one.
import { MAX } from './bag.js';
import { pic } from './pics.js';
const KEY = 'homeisuphill.pocket', START = 3, FREE = 5, FULL = 99;
export const PARCEL = { hide: 4, meat: 3, berry: 10, arrow: 10, shot: 6, wood: 4 };
// What each thing in the shop is worth in stones.
export const PACKS = { stones: 5, sack: 20 };
export const L = {
  up: 'Get up right here', use: n => n === 1 ? 'Uses your last warm stone' : 'Uses a warm stone. You have ' + n + '.', ad: 'Watch a short ad', shop: p => p ? 'Warm stones, five for ' + p : 'Look at warm stones',
  fire: 'Wake up at the last fire', free: 'Always free',
  woke: ['The stone in my pocket is still warm. Up. Come on. Up.', 'Something warm against my ribs. The stone. I can feel my hands again.', 'Not here. Not today. The stone says so, and it is a stubborn stone.', 'I lie there until the stone gets bored of waiting. Then I get up.'],
  tip: 'The stone keeps the worst of the cold and the hunger off you until the next fire.', given: n => 'A warm stone from the fire. You have ' + n + '.', first: 'You carry three warm stones. If you fall or freeze, one of them gets you up again where you are.' };

export class Pocket {
  constructor() { let q = null; try { q = JSON.parse(localStorage.getItem(KEY)); } catch (e) { /* a new pocket */ } const n = q && Number.isInteger(q.n) ? q.n : START; this.n = Math.max(0, Math.min(FULL, n)); this.seen = q && Array.isArray(q.seen) ? q.seen.filter(s => typeof s === 'string').slice(-200) : []; }
  keep() { try { localStorage.setItem(KEY, JSON.stringify({ n: this.n, seen: this.seen })); } catch (e) { /* only for today then */ } }
  add(k) { this.n = Math.min(FULL, this.n + k); this.keep(); return this.n; }
  take() { if (this.n < 1) return false; this.n--; this.keep(); return true; }
  // A receipt is good once, however often the store sends it.
  fresh(tx) { if (!tx) return true; const s = String(tx).slice(0, 120); if (this.seen.includes(s)) return false; this.seen.push(s); if (this.seen.length > 200) this.seen.shift(); this.keep(); return true; }
  // The first rest at every fire. Nobody needs more than five for nothing.
  gift(t, id) { const W = t.warmed || (t.warmed = []); if (W.includes(id)) return 0; W.push(id); if (this.n >= FREE) return 0; return this.add(1); }
}
// What was paid for always arrives, even when the quiver is already full, and a fall does not take it away again.
export function unpack(t) { for (const k in PARCEL) { t.bag[k] = Math.min(99, (t.bag[k] || 0) + PARCEL[k]); if (t.safe) t.safe[k] = Math.min(99, (t.safe[k] || 0) + PARCEL[k]); } void MAX; }
// A place to stand near here: where you fell if it will hold you, or the nearest bit of path.
export function near(w, land, k) { const ok = (x, z) => { if (!w.free(x, z)) return false; const y = w.ground(x, z); for (const [a, b] of [[.9, 0], [-.9, 0], [0, .9], [0, -.9]]) if (Math.abs(w.ground(x + a, z + b) - y) > .8) return false; return y > .4; }; if (ok(w.x, w.z)) return [w.x, w.z, w.yaw]; for (let r = 1; r < 9; r += 1) for (let i = 0; i < 12; i++) { const a = i / 12 * 6.2832, x = w.x + Math.sin(a) * r, z = w.z + Math.cos(a) * r; if (ok(x, z)) return [x, z, w.yaw]; } const T = land.trail[k]; let b = 0, bd = 1e9; T.forEach((p, i) => { const d = Math.hypot(p[0] - w.x, p[1] - w.z); if (d < bd) { bd = d; b = i; } }); const q = T[Math.min(T.length - 1, b + 1)]; return [T[b][0], T[b][1], Math.atan2(q[0] - T[b][0], q[1] - T[b][1])]; }

const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
// The question in the dark. Gives 'stone', 'ad' or 'fire'.
export function ask(g, P, shop) {
  return new Promise(done => {
    let s = document.getElementById('again'); if (!s) { s = el('section', 'screen'); s.id = 'again'; document.getElementById('ui').append(s); } const dark = document.getElementById('dark'), end = k => { s.replaceChildren(); g.show('walk'); done(k); };
    const draw = () => {
      const row = el('div', 'two'), b = (c, t, sub, f) => { const e = el('button', c, ''); e.append(el('b', '', t), el('small', '', sub)); e.onclick = () => { g.snd.fx('tap'); f(); }; row.append(e); return e; }, S = shop && shop();
      if (P.n > 0) b('big', L.up, L.use(P.n), () => end('stone')).prepend(pic('warmstone')); else if (S && S.canAd) b('big', L.up, L.ad, async () => { for (const q of row.children) q.disabled = true; if (await S.watch()) end('ad'); else draw(); }); else if (S && S.sells('stones')) b('mid', L.up, L.shop(S.price('stones')), () => { dark.classList.remove('on'); S.enter(() => { dark.classList.add('on'); draw(); g.show('again'); }, false, 'stones'); });
      b(P.n > 0 ? 'mid' : 'big', L.fire, L.free, () => end('fire')); s.replaceChildren(row); setTimeout(() => { const b = row.querySelector('.big'); if (b && b.isConnected && s.classList.contains('on')) b.focus({ preventScroll: true }); }, 60);
    }; draw(); if (P.n < 1 && !(shop && shop() && (shop().canAd || shop().sells('stones')))) { done('fire'); return; } g.show('again');
  });
}
