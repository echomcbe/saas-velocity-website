// Building: a row of parts at the bottom, what each one costs, and a few quiet hints. The building system places things; this only chooses.
import { icon, has } from './icons.js';
import { medal } from './art.js';
import { thing } from './things.js';
import { $, $$, el, esc, text, html, cls, data, num, cap, clamp, restart } from './dom.js';

const CATS = { base: ['floor', 'Floors'], floor: ['floor', 'Floors'], floors: ['floor', 'Floors'], wall: ['wall', 'Walls'], walls: ['wall', 'Walls'], roof: ['roof', 'Roofs'], roofs: ['roof', 'Roofs'], door: ['door', 'Doors'], doors: ['door', 'Doors'], stairs: ['stairs', 'Stairs'], fence: ['fence', 'Fences'], fences: ['fence', 'Fences'], defence: ['tower', 'Defence'], defense: ['tower', 'Defence'], furniture: ['chair', 'Furniture'], home: ['chair', 'Furniture'], kitchen: ['pot', 'Kitchen'], work: ['hammer', 'Work'], farm: ['field', 'Fields'], field: ['field', 'Fields'], garden: ['field', 'Garden'], nest: ['nest', 'Nests'], nests: ['nest', 'Nests'], rings: ['nest', 'For your rings'], light: ['light', 'Lights'], lights: ['light', 'Lights'], plans: ['log', 'Plans'], other: ['build', 'More'] };
const PART = [['found|floor|deck|platform', 'floor'], ['window|wall|half|arch|bay', 'wall'], ['door|gate', 'door'], ['roof|dormer|chimney', 'roof'], ['stair|ladder|spiral|ramp', 'stairs'], ['fence|rail|hedge|palisade', 'fence'], ['tower|watch|bell', 'tower'], ['bed|bedroll', 'bed'], ['chair|table|bench|stool|shelf', 'chair'], ['oven|kitchen|stove', 'oven'], ['pot|cauldron', 'pot'], ['fire|hearth', 'fire'], ['field|garden|bush|plant', 'field'], ['nest|perch|den|pool', 'nest'], ['lamp|lantern|light|torch', 'light'], ['chest|store|barrel', 'pack']].map(([q, i]) => [new RegExp(q, 'i'), i]);
export class Builder {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; this.i = 0; this.c = 0; }
  get B() { return this.g.building; }
  build(root) {
    const K = this.ui.keys; this.el = el(`<div class="builder"><div class="bu-top"><h2></h2><p></p></div><div class="bu-bad" role="status"></div><div class="bu-bar"><nav class="bu-cats"></nav><div class="bu-row"></div><div class="bu-info"><ul class="cost-l"></ul></div></div><p class="bu-keys">${[['attack', 'Place'], ['guard', 'Remove'], ['nextRing', 'Next group'], ['wear', 'Rotate'], ['build', 'Done']].map(([k, t]) => `<button class="hit" data-b="${k}" tabindex="-1"><span class="key" data-key="${k}">${K.cap(k)}</span>${t}</button>`).join('')}</p></div>`); root.append(this.el); const q = (s) => $(this.el, s); this.n = { name: q('.bu-top h2'), say: q('.bu-top p'), bad: q('.bu-bad'), cats: q('.bu-cats'), row: q('.bu-row'), cost: q('.cost-l') };
    this.el.addEventListener('pointerdown', (e) => { const p = e.target.closest('[data-p]'), c = e.target.closest('[data-c]'), b = e.target.closest('[data-b]'); if (p) { e.preventDefault(); this.pick(+p.dataset.p); } else if (c) { e.preventDefault(); this.cat(+c.dataset.c); } else if (b) { e.preventDefault(); this.ui.tap(b.dataset.b); } }); this.g.bus.on('build:place', () => { this.kc = null; this.ui.sound('build_place'); });
    this.g.bus.on('build:remove', () => { this.kc = null; });
  }
  load() { const L = this.S.parts(), M = new Map(); for (const p of L) { const k = CATS[p.cat] ? p.cat : 'other', key = CATS[k][1]; if (!M.has(key)) M.set(key, { name: CATS[k][1], icon: CATS[k][0], list: [] }); if (!M.has(key)) continue; M.get(key).list.push(p); } this.cats = [...M.values()]; }
  sign(p) { if (p.icon && has(p.icon)) return icon(p.icon); for (const [q, i] of PART) if (q.test(p.id) || q.test(p.name)) return icon(i); return icon('build'); }
  open() { this.load(); this.on = true; this.el.classList.add('on'); this.ui.root.toggleAttribute('data-build', true); this.draw(); const now = this.B.part, id = now?.id || now; if (id) { this.cats.forEach((c, i) => c.list.forEach((p, j) => { if (p.id === id) { this.c = i; this.i = j; } })); this.draw(); } this.send(); this.ui.sound('ui_open'); }
  shut() { this.on = false; this.el.classList.remove('on'); this.ui.root.toggleAttribute('data-build', false); }
  draw() {
    const C = this.cats, n = this.n; if (!C?.length) { html(n.cats, ''); html(n.row, '<p class="note">Your building book is empty.</p>'); return; } this.c = (this.c + C.length) % C.length; const L = C[this.c].list; this.i = clamp(this.i, 0, L.length - 1); n.cats.innerHTML = C.map((c, i) => `<button class="hit ${i === this.c ? 'on' : ''}" data-c="${i}" tabindex="-1" aria-label="${esc(c.name)}">${icon(c.icon)}<span>${esc(c.name)}</span></button>`).join(''); const from = clamp(this.i - 4, 0, Math.max(0, L.length - 9));
    n.row.innerHTML = L.slice(from, from + 9).map((p, k) => { const i = from + k, ok = this.can(p); return `<button class="hit bp ${i === this.i ? 'on' : ''} ${ok ? '' : 'poor'}" data-p="${i}" tabindex="-1" aria-label="${esc(p.name)}">${medal(i === this.i ? 'light' : 'none', this.sign(p))}</button>`; }).join(''); data(n.row, 'l', from > 0 ? 1 : null); data(n.row, 'r', from + 9 < L.length ? 1 : null); this.info();
  }
  can(p) { return !p.locked && p.cost.every(([k, n]) => this.S.count(k) >= n); }
  info() { const p = this.part; if (!p) return; text(this.n.name, p.name); text(this.n.say, p.locked ? 'You have not learned this yet' : p.text); html(this.n.cost, p.cost.map(([k, n]) => `<li class="${this.S.count(k) >= n ? '' : 'miss'}">${thing(k, this.S.item(k) || {})}<span>${esc(this.S.itemName(k))}</span><b>${this.S.count(k)} / ${n}</b></li>`).join('') || '<li><span>Costs nothing</span></li>'); }
  get part() { return this.cats?.[this.c]?.list[this.i]; }
  send() { const p = this.part, B = this.B; if (!p || !B) return; if (B.select) B.select(p.id); else B.part = p.id; }
  pick(i) { const n = this.cats?.[this.c]?.list.length || 0; if (!n) return; this.i = (i + n) % n; this.draw(); this.send(); this.ui.sound('ui_move'); }
  cat(c) { this.c = c; this.i = 0; this.draw(); this.send(); this.ui.sound('ui_tab'); }
  update() {
    const B = this.B, on = !!B?.active; if (on !== !!this.on) on ? this.open() : this.shut(); if (!on) return; const I = this.g.input, own = B.ownKeys; // the building system may choose parts itself; then we only follow
    if (!own) { if (I.wheel) this.pick(this.i + Math.sign(I.wheel)); if (I.hit('nextRing')) this.cat(this.c + (I.is('sprint') ? -1 : 1)); if (I.hit('ability2')) this.pick(this.i + 1); if (I.hit('ability1')) this.pick(this.i - 1); }
    const id = B.part?.id || B.part; if (id && id !== this.part?.id && !own) { this.cats?.forEach((c, i) => c.list.forEach((p, j) => { if (p.id === id) { this.c = i; this.i = j; } })); this.draw(); } const k = Object.values(this.S.items).join(); if (k !== this.kc) { this.kc = k; this.draw(); }
    const G = B.ghost || {}, why = G.ok === false ? G.why || 'It does not fit here' : B.mode === 'remove' ? 'Point at a part to take it away' : ''; text(this.n.bad, why); cls(this.n.bad, 'on', !!why); cls(this.el, 'snap', !!(G.snap ?? B.snapped)); void num; void cap; void $$; void restart;
  }
}
