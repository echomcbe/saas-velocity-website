// Tiny helpers for building pages and for touching them only when something really changed.
export const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const cap = (t) => { t = String(t || ''); return t.charAt(0).toUpperCase() + t.slice(1); };
export function el(html) { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; }
export const $ = (root, q) => root.querySelector(q), $$ = (root, q) => [...root.querySelectorAll(q)];
export const text = (n, v) => { if (n && n._t !== v) { n._t = v; n.textContent = v; } };
export const html = (n, v) => { if (n && n._h !== v) { n._h = v; n.innerHTML = v; } };
export const css = (n, k, v) => { const m = n._s || (n._s = {}); if (m[k] !== v) { m[k] = v; n.style.setProperty(k, v); } };
export const cls = (n, name, on) => { const m = n._c || (n._c = {}); on = !!on; if (m[name] !== on) { m[name] = on; n.classList.toggle(name, on); } };
export const data = (n, k, v) => { const m = n._d || (n._d = {}); if (m[k] !== v) { m[k] = v; if (v == null) delete n.dataset[k]; else n.dataset[k] = v; } };
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const num = (v, d = 0) => (typeof v === 'number' && isFinite(v) ? v : d);
export const share = (v, m) => clamp(num(v) / Math.max(1e-6, num(m, 1)));
export const tenth = (v) => Math.round(v * 1000) / 10;
export const tick = () => new Promise((r) => requestAnimationFrame(() => r()));
export const wait = (s) => new Promise((r) => setTimeout(r, s * 1000));
export function restart(n, name) { n.classList.remove(name); void n.offsetWidth; n.classList.add(name); }
export const meters = (d) => (d < 950 ? `${Math.max(0, Math.round(d / 5) * 5)} m` : `${(d / 1000).toFixed(1)} km`);
