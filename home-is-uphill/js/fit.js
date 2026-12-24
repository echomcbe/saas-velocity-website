// Keeps words, bars and buttons out of each other's way on the walking screen, and shows where a list goes on.
const $ = id => document.getElementById(id), box = e => e.getBoundingClientRect();
// A box as wide as its longest line. Without this, evenly broken lines leave two empty sides.
export function snug(e) { e.style.width = ''; const r = document.createRange(); r.selectNodeContents(e); let a = 1e9, b = -1e9; for (const q of r.getClientRects()) { a = Math.min(a, q.left); b = Math.max(b, q.right); } if (b <= a) return; const c = getComputedStyle(e); e.style.width = Math.ceil(b - a + parseFloat(c.paddingLeft) + parseFloat(c.paddingRight)) + 2 + 'px'; }
// Measures what is on the walking screen and tells css/walk.css where there is room for words:
// under the bars, above the buttons, and beside both on a phone held sideways.
const was = {}; let fresh = false, calls = 0; const moved = () => { fresh = false; };
// Measuring makes the browser lay out the whole page, so it is only done after something changed its size or the screen its state, and now and then to be safe.
const eyes = new ResizeObserver(moved); let set = false; const watch = () => { set = true; for (const e of [$('bars'), $('bagb'), $('here'), document.querySelector('#walk .foot')]) if (e) eyes.observe(e); addEventListener('resize', moved); new MutationObserver(moved).observe(document.body, { attributes: true, attributeFilter: ['class'] }); };
export function place() {
  const b = document.body; if (!b.classList.contains('trail')) return; if (!set) watch(); if (fresh && ++calls < 12) return; fresh = true; calls = 0; const st = b.style, bars = box($('bars')), bag = box($('bagb')), low = box(document.querySelector('#walk .foot')), H = innerHeight, W = innerWidth, foot = low.height ? low.top : H - 20;
  const now = { lid: Math.max(76, bars.height ? bars.bottom + 12 : 0), floor: H - foot + 12, lead: bars.height ? bars.left + Math.max(178, $('here').scrollWidth) + 14 : 80, tail: bag.width ? W - bag.left + 14 : 80 };
  for (const k in now) { const v = Math.round(now[k]); if (v !== was[k]) { was[k] = v; st.setProperty('--' + k, v + 'px'); } }
}
// Soft edges on whatever can still be scrolled, so that nobody takes the cut for the end.
const edge = e => { if (e.classList.contains('sheet')) { const c = getComputedStyle(e); for (const [k, v] of [['--gap', c.rowGap === 'normal' ? '0px' : c.rowGap], ['--pad', c.paddingBottom], ['--padx', c.paddingLeft]]) if (e.style.getPropertyValue(k) !== v) e.style.setProperty(k, v); } const y = e.scrollHeight - e.clientHeight, x = e.scrollWidth - e.clientWidth, c = e.classList; c.toggle('up', y > 4 && e.scrollTop > 4); c.toggle('dn', y > 4 && e.scrollTop < y - 4); c.toggle('lt', x > 4 && e.scrollLeft > 4); c.toggle('rt', x > 4 && e.scrollLeft < x - 4); };
const sizes = new ResizeObserver(L => L.forEach(q => { const e = q.target; edge(e.dataset.soft !== undefined ? e : e.closest('[data-soft]') || e); }));
export function soft(e) { if (!e || e.dataset.soft !== undefined) return e; e.dataset.soft = ''; e.addEventListener('scroll', () => edge(e), { passive: true }); const all = () => { for (const k of e.children) sizes.observe(k); edge(e); }; sizes.observe(e); all(); new MutationObserver(all).observe(e, { childList: true }); return e; }
