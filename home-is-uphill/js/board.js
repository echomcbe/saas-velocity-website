// The pieces every rugged screen is made of: pictures, prices, torn paper cards, bag slots, and bars that show how worn something is.
import { pic } from './pics.js';
import { ITEMS } from './bag.js';
import { soft } from './fit.js';
export { pic };
export const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined && x !== '') e.textContent = x; return e; };
// 3 feathers as a picture and a number. have: what is in the bag, so that what you lack turns red.
export const lump = (k, n, have) => { const s = el('span', 'lump' + (have !== undefined && have < n ? ' lack' : '')); s.append(pic(k), el('b', '', n)); s.title = ITEMS[k] ? ITEMS[k].name : ''; return s; };
export const price = (need, bag) => { const s = el('span', 'cost'); for (const [k, n] of Object.entries(need)) s.append(lump(k, n, bag ? bag[k] || 0 : undefined)); return s; };
// A button that says what it does and shows what it takes.
export function deal(label, need, bag, ok, f, say) { const b = el('button', 'deal', label); if (need) b.append(price(need, bag)); if (say) b.setAttribute('aria-label', say); b.disabled = !ok; b.onclick = f; return b; }
// How much of a piece of clothing is left. c: 1 new, 0 worn out.
export function left(c, word) { const d = el('span', 'left' + (c < .18 ? ' bad' : c < .48 ? ' thin' : '')), i = el('i'); i.append(el('s')); i.firstChild.style.width = Math.round(Math.max(.03, c) * 100) + '%'; d.append(i, el('em', '', word)); return d; }
export const flames = n => { const s = el('span', 'warm'); s.append(el('i', 'flame'), el('b', '', 'Warmth ' + n)); return s; };
// A torn paper card. o: { pic, count, name, text, extra: [nodes], btns: [nodes], on, dim }
export function card(o) { const c = el('article', 'card' + (o.on ? ' on' : '') + (o.dim ? ' dim' : '') + (o.wide ? ' wide' : '')), p = el('div', 'pict'), d = el('div', 'txt'); if (o.pics) p.append(...o.pics); else p.append(pic(o.pic, 'xl')); if (o.count) p.append(el('b', 'n', '\u00d7' + o.count)); d.append(el('h4', '', o.name)); if (o.text) d.append(el('p', '', o.text)); if (o.extra) d.append(...o.extra); if (o.btns && o.btns.length) { const q = el('div', 'btns'); q.append(...o.btns); d.append(q); } c.append(p, d); return c; }
export const cards = list => { const g = el('div', 'cards'); g.append(...list); return g; };
// One pocket of the bag.
export function slot(k, n, on, f, name) { const b = el('button', 'slot' + (on ? ' on' : '') + (n ? '' : ' empty')); if (k) b.append(pic(k)); if (n > 1) b.append(el('b', '', n)); b.setAttribute('aria-pressed', String(!!on)); b.setAttribute('aria-label', name + (n > 1 ? ', ' + n : '')); b.onclick = f; return b; }
export function tabs(list, now, pickIt) { const t = el('div', 'tabs'); for (const [id, name, k] of list) { const b = el('button', id === now ? 'on' : ''); if (k) b.append(pic(k)); b.append(el('span', '', name)); b.setAttribute('aria-pressed', String(id === now)); b.onclick = () => pickIt(id); t.append(b); } return t; }
// Everything you carry, in one row at the foot of the board.
export function strip(bag, skip = ['coin', 'letter']) { const d = soft(el('div', 'strip')); let n = 0; for (const k in ITEMS) if (bag[k] && !skip.includes(k)) { n++; d.append(lump(k, bag[k])); } if (!n) d.append(el('span', 'none', 'Your bag is empty. Look for a glint beside the trail.')); return d; }
