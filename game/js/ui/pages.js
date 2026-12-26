// Full pages: one frame with the chain of tabs on top, and the simple pages (pause, settings, shop, credits). The big ones have their own files.
import { icon } from './icons.js';
import { medal, twelve } from './art.js';
import { $, $$, el, esc, cls, css, num, clamp, cap } from './dom.js';
import { ACTIONS, codeName } from './keys.js';
import { BagPage, CarePage } from './bag.js';
import { BookPage } from './book.js';
import { QuestPage, ForgePage } from './log.js';
import { MapPage } from './map.js';
import { heroName } from './label.js';
import { PackPage } from './pack.js';
import { CookPage } from './cook.js';
import { BasePage, SleepPage } from './base.js';
import { TeamPage } from './team.js';
import { CharmPage, SmithPage } from './charms.js';
import { FindsPage } from './finds.js';
import { YardPage } from './yard.js';

export const TABS = [['map', 'Map'], ['bag', 'Rings'], ['care', 'Care'], ['pack', 'Bag'], ['dex', 'Creatures'], ['quests', 'Quests'], ['finds', 'Finds'], ['forge', 'Ring Forge'], ['base', 'Base'], ['team', 'Teams']], SIGN = { base: 'build', team: 'versus', finds: 'star' };

/** Everything you can do out here, for hands that have no free button left. */
const DO = [['tool', 'bow', 'Other tool'], ['camp', 'fire', 'Make a camp'], ['build', 'build', 'Build'], ['power', 'spark', 'Its talent'], ['photo', 'camera', 'Take a picture']];
class Pause {
  html() {
    const S = this.ui.S, g = this.ui.g, own = S.owned.length, seen = Object.keys(this.ui.seen).filter((id) => !S.creature(id)?.mythic).length, all = g.data.creatures?.filter((d) => !d.mythic).length || 168, q = this.ui.questName(), o = g.story?.objective;
    return `<div class="pz"><h1>Paused</h1><nav class="list">${[['go', 'Continue'], ...(g.training?.now ? [['drill', 'Stop the drill']] : []), ['save', 'Save the game'], ['settings', 'Settings'], ['shop', 'Shop'], ['credits', 'Credits'], ['quit', 'Back to the title']].map(([k, t], i) => `<button data-do="${k}" ${i ? '' : 'data-first'}><i class="ro"></i><span>${t}</span></button>`).join('')}</nav><p class="note" role="status"></p></div>
      <aside class="pz-now"><div class="pz-do">${DO.map(([k, ic, t]) => `<button data-tap="${k}"><i class="ro">${icon(ic)}</i>${t}<span class="key" data-key="${k}">${this.ui.keys.cap(k)}</span></button>`).join('')}</div>${g.combat?.boss && this.ui.battle.rules.length ? `<h3>This fight</h3><ul class="pz-rules">${this.ui.battle.rules.map((r) => `<li>${esc(r.full)}</li>`).join('')}</ul>` : o?.text ? `<h3>${esc(o.name || q || 'Your path')}</h3><p>${esc(o.text)}</p>` : ''}<ul><li>${icon('bag')}<b>${own}</b> ${own === 1 ? 'ring' : 'rings'}</li><li>${icon('dex')}<b>${seen}</b> of ${all} creatures met</li><li>${icon('pin')}${esc(this.ui.regionNow || g.world?.regionAt?.(g.player.pos.x, g.player.pos.z)?.name || '')}</li></ul></aside>`;
  }
  mount(root) { const u = this.ui; root.addEventListener('click', async (e) => { const k = e.target.closest('[data-do]')?.dataset.do; const T = e.target.closest('[data-tap]')?.dataset.tap; if (T) { u.close(); setTimeout(() => (T === 'power' ? u.g.extras?.power?.() : u.tap(T)), 120); return; } if (k === 'go') u.close(); else if (k === 'drill') { u.close(); u.g.training?.stop?.(); } else if (k === 'save') $(root, '.note').textContent = u.g.combat?.boss ? 'You cannot save in the middle of a boss fight.' : u.g.save.write() ? 'Saved. The game also saves by itself every half minute.' : 'This browser does not allow saving. Check the privacy settings.'; else if (k === 'settings' || k === 'credits' || k === 'shop') u.pages.show(k); else if (k === 'quit' && await u.confirm('Go back to the title? Your game is saved first.', { yes: 'Save and go back', no: 'Keep playing' })) { u.g.save.write(); location.search = ''; } }); }
}

const STEP = { quality: ['auto', 'low', 'medium', 'high'] };
class Settings {
  html(arg) {
    const v = this.ui.g.settings.v, range = (k, t, a, b, s, f, help) => `<label class="set"><span>${t}${help ? `<small>${help}</small>` : ''}</span><input type="range" data-k="${k}" min="${a}" max="${b}" step="${s}" value="${num(v[k], 1)}" aria-label="${t}"><output>${f(num(v[k], 1))}</output></label>`, sw = (k, t, help, inv) => { const on = inv ? v[k] !== false : !!v[k]; return `<button class="set sw" role="switch" aria-checked="${on}" data-sw="${k}" data-inv="${inv ? 1 : ''}"><span>${t}${help ? `<small>${help}</small>` : ''}</span><i class="tog"></i></button>`; }, pc = (x) => Math.round(x * 100) + '%'; this.fmt = pc;
    const G = [['look', 'Picture', 'look', `<div class="set"><span>Detail<small>Automatic picks what your computer can handle</small></span><div class="pick" data-k="quality">${STEP.quality.map((q) => `<button data-v="${q}" aria-pressed="${v.quality === q}">${cap(q === 'auto' ? 'automatic' : q)}</button>`).join('')}</div></div><p class="note re" hidden>The new detail shows after a restart. <button class="btn small" data-re>Save and restart</button></p>${range('textSize', 'Text size', 0.85, 1.4, 0.05, pc)}${sw('reducedMotion', 'Less motion', 'Calmer camera, shorter flashes, no spinning ornaments')}${range('shake', 'Camera shake', 0, 1, 0.1, pc)}${sw('colorHelp', 'Colour help', 'Adds words and shapes wherever colour alone tells you something')}${sw('hints', 'Button hints', 'Shows which button does what while you play', true)}`],
      ['sound', 'Sound', 'sound', `${range('volume', 'Everything', 0, 1, 0.05, pc)}${range('music', 'Music', 0, 1, 0.05, pc)}${sw('subtitles', 'Written speech', 'Shows the words when somebody speaks')}`],
      ['camera', 'Camera', 'camera', `${range('sensitivity', 'Look speed', 0.3, 2.5, 0.1, (x) => num(x).toFixed(1))}${sw('invertY', 'Turn up and down around')}`],
      ['keys', 'Controls', 'controls', this.keysHtml()], ['save', 'Your game', 'save', `<div class="set"><span>Your name<small>It stands on the label of your bag</small></span><button class="btn nm" data-name>${esc(heroName(this.ui.g) || 'Write it down')}</button></div><div class="set"><span>Your game is saved in this browser, by itself, every half minute.<small class="when"></small></span><button class="btn" data-save>Save now</button></div><div class="set"><span>Start from nothing<small>This deletes your rings, quests and map. It cannot be undone.</small></span><button class="btn warn" data-wipe>Delete the save</button></div>`]];
    this.at = G.some((q) => q[0] === arg) ? arg : this.at || 'look'; return `<div class="st"><nav class="list side">${G.map(([k, t, ic]) => `<button data-g="${k}" ${k === this.at ? 'data-first aria-current="true"' : ''}>${icon(ic)}<span>${t}</span></button>`).join('')}</nav><div class="st-main plaque">${G.map(([k, t, , h]) => `<section data-s="${k}" ${k === this.at ? '' : 'hidden'}><h2>${t}</h2><div class="sets">${h}</div></section>`).join('')}</div></div>`;
  }
  keysHtml() { const K = this.ui.keys; return `<div class="keylist">${ACTIONS.map(([t, l]) => `<div><h3>${t}</h3>${l.map(([a, n]) => `<button class="bind" data-a="${a}"><span>${n}</span><em>${(K.map[a] || []).map((c) => `<kbd>${esc(codeName(c))}</kbd>`).join('') || '<kbd>None</kbd>'}</em></button>`).join('')}</div>`).join('')}</div><div class="row"><p class="note">Choose a line, then press the new key or mouse button. A gamepad works at once; its buttons cannot be changed yet.</p><button class="btn" data-stock>Back to the usual keys</button></div>`; }
  mount(root) {
    const u = this.ui, g = u.g, set = (k, x) => { g.settings.set(k, x); g.bus.emit('settings', { key: k, value: x }); u.apply(); }, w = $(root, '.when'); if (w) w.textContent = g.save.data?.when ? 'Last saved ' + new Date(g.save.data.when).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' }) : 'Not saved yet';
    root.addEventListener('input', (e) => { const k = e.target.dataset.k; if (!k) return; const x = +e.target.value; e.target.nextElementSibling.textContent = k === 'sensitivity' ? x.toFixed(1) : this.fmt(x); this.fill(e.target); if (k === 'textSize') { clearTimeout(this.tt); this.tt = setTimeout(() => set(k, x), 220); } else set(k, x); }); $$(root, 'input[type=range]').forEach((n) => { n.dataset.jump = n.max > 1.5 ? 1 : 1; this.fill(n); });
    root.addEventListener('click', async (e) => {
      const t = e.target, tab = t.closest('[data-g]'); if (tab) { this.at = tab.dataset.g; $$(root, '[data-g]').forEach((n) => (n === tab ? n.setAttribute('aria-current', 'true') : n.removeAttribute('aria-current'))); $$(root, '[data-s]').forEach((n) => (n.hidden = n.dataset.s !== this.at)); return; }
      const s = t.closest('[data-sw]'); if (s) { const on = s.getAttribute('aria-checked') !== 'true'; s.setAttribute('aria-checked', on); set(s.dataset.sw, on); return; } const p = t.closest('.pick button'); if (p) { $$(p.parentNode, 'button').forEach((n) => n.setAttribute('aria-pressed', n === p)); set('quality', p.dataset.v); $(root, '.re').hidden = false; return; }
      if (t.closest('[data-name]')) { const b = t.closest('[data-name]'); b.textContent = (await u.label({ again: true })) || 'Write it down'; return; }
      if (t.closest('[data-re]')) { g.save.write(); location.reload(); } if (t.closest('[data-save]')) { w.textContent = g.save.write() ? 'Saved just now' : 'This browser does not allow saving'; } if (t.closest('[data-wipe]') && await u.confirm('Delete everything and start from nothing?', { yes: 'Delete it all', no: 'Keep my game', bad: true })) u.restart?.();
      if (t.closest('[data-stock]')) { u.keys.reset(); this.redraw(root); } const b = t.closest('[data-a]'); if (b) { b.classList.add('wait'); $(b, 'em').innerHTML = '<kbd>Press a key</kbd>'; u.keys.bind(b.dataset.a, () => { this.redraw(root); u.keys.focus($(root, `[data-a="${b.dataset.a}"]`), true); }); }
    });
  }
  fill(n) { css(n, '--f', ((n.value - n.min) / (n.max - n.min) * 100).toFixed(1) + '%'); }
  redraw(root) { $(root, '[data-s=keys] .sets').innerHTML = this.keysHtml(); }
}

// What will be for sale one day. Prices are placeholders; nothing can be bought in this build.
const SHOP = [
  ['Looks', 'Only for the eye. They change nothing in a fight.', [['skin', 'magic', 'Moonstone finish', 'Any three of your rings get a pale stone setting that glows at night.', 'Also yours for 100 creatures in your book.', '$2.99'], ['skin', 'fairy', 'Rose gold finish', 'Any three of your rings are recast in warm rose gold.', 'Also yours when five creatures fully trust you.', '$2.99'], ['look', 'sky', 'Traveller’s cloaks', 'Four cloaks in the colours of the four winds.', 'Also sold for washers in Lanternport.', '$3.99']]],
  ['Faster levelling', 'Saves time. The level limit stays the same for everyone.', [['star', 'light', 'Whetstone, one hour', 'All your rings earn twice the experience for one hour of play.', 'You also find one in every shrine.', '$0.99'], ['star', 'electric', 'Whetstones, pack of ten', 'Ten of the same, to use whenever you like.', 'You also find one in every shrine.', '$6.99']]],
  ['More room', 'Carry more rings at once. Your ring chest at home has no limit anyway.', [['backpack', 'earth', 'Second satchel', 'Room for four more rings.', 'Every backpack hidden in the world gives the same.', '$1.99']]],
  ['More to explore', 'A new map, when it is finished and good.', [['map', 'water', 'The second map', 'A new land with its own creatures, story and bosses. It is not made yet, so you cannot order it yet.', 'The whole first world is included in the game.', 'Not set']]],
];
class Shop {
  html() { return `<div class="shop"><div class="promise"><h2>A shop with nothing up its sleeve</h2><p>You never need it to finish the game. Everything here that helps you play can also be earned by playing. You always see exactly what you get: no random boxes, no timers, no second currency. The First Ring is never for sale.</p><p class="soon">${icon('info')}<span>The shop is not open yet. Prices are examples and nothing can be bought.</span></p></div><div class="shelves" tabindex="-1">${SHOP.map(([t, s, l]) => `<section><h2>${esc(t)}</h2><p class="sub">${esc(s)}</p><div class="goods">${l.map(([ic, c, n, d, free, p], i) => `<article class="plaque" data-cls="${c}">${medal(c, icon(ic))}<div><h3>${esc(n)}</h3><p>${esc(d)}</p><p class="free">${icon('check')}<span>${esc(free)}</span></p></div><div class="buy"><b>${esc(p)}</b><button class="btn" aria-disabled="true" ${t === 'Looks' && !i ? 'data-first' : ''}>Coming soon</button></div></article>`).join('')}</div></section>`).join('')}</div></div>`; }
  mount(root) { root.addEventListener('click', (e) => { if (e.target.closest('.buy button')) this.ui.toast('The shop opens later. Nothing was bought.', { icon: 'shop' }); }); }
}
class Credits {
  html() { return `<div class="cr">${twelve(this.ui.g.data.classes, { lines: 1, w: 7 })}<div class="cr-t"><h1>Ringbound</h1><p>Every creature, ring, place, sound and letter in this game was made with code, for this game.</p><h3>Idea and direction</h3><p>The person who asked for it, and kept asking until it was right</p><h3>Creatures, world, battles, story, music and interface</h3><p>Built by a team of Claude agents</p><h3>Drawn with</h3><p>three.js, by the three.js authors, MIT licence</p><h3>Thank you</h3><p>To the 168 real and imaginary animals who sat still for their portraits, and to you for playing.</p><button class="btn" data-back data-first>Back</button></div></div>`; }
  mount(root) { $(root, '[data-back]').addEventListener('click', () => this.ui.back()); }
}

export class Pages {
  constructor(ui) { this.ui = ui; this.make = { pause: Pause, settings: Settings, shop: Shop, credits: Credits, bag: BagPage, care: CarePage, dex: BookPage, quests: QuestPage, forge: ForgePage, map: MapPage, pack: PackPage, cook: CookPage, base: BasePage, sleep: SleepPage, team: TeamPage, charms: CharmPage, smith: SmithPage, temper: SmithPage, finds: FindsPage, yard: YardPage }; this.all = {}; this.name = null; this.stack = []; }
  build(root) {
    this.el = el(`<div class="page" role="dialog" aria-modal="true"><div class="p-bg"><i></i></div><header class="p-head"><nav class="tabs" aria-label="Pages">${TABS.map(([k, t]) => `<button data-tab="${k}" tabindex="-1" aria-label="${t}"><span class="bead">${icon(SIGN[k] || k)}</span><b>${t}</b></button>`).join('')}</nav><button class="p-x" data-shut tabindex="-1" aria-label="Close">${icon('close')}</button></header><main class="p-body"></main><footer class="p-foot"></footer></div>`); root.append(this.el); this.body = $(this.el, '.p-body'); this.foot = $(this.el, '.p-foot'); this.bg = $(this.el, '.p-bg i');
    this.el.addEventListener('click', (e) => { const t = e.target.closest('[data-tab]'); if (t) this.show(t.dataset.tab, null, true); else if (e.target.closest('[data-shut]')) this.hide(); });
  }
  box() { return this.name ? this.el : null; }
  page(name) { if (!this.all[name]) { const C = this.make[name]; if (!C) return null; const p = (this.all[name] = new C()); p.ui = this.ui; p.g = this.ui.g; p.name = name; } return this.all[name]; }
  show(name, arg, swap) {
    const p = this.page(name); if (!p) return; const u = this.ui, was = this.name; if (was) { this.now?.leave?.(); if (!swap && was !== name && ['pause', 'dex', 'bag', 'map', 'quests', 'pack', 'base', 'smith'].includes(was)) this.stack.push([was, this.now?.keep?.()]); else if (swap) this.stack.length = 0; } else this.stack.length = 0;
    this.name = name; this.now = p; if (!was) u.sound('ui_open'); u.setOpen(name); const front = u.front?.on; cls(this.el, 'front', !!front || this.loose); this.el.dataset.page = name; this.el.children[1].dataset.title = { settings: 'Settings', shop: 'Shop', cook: arg?.at === 'kitchen' ? 'The kitchen' : 'Cooking over the fire', sleep: 'Sleep', charms: 'Trinkets on a ring', smith: 'At the ring smith', temper: 'At the ring smith', yard: 'Training' }[name] || ''; const main = this.body.cloneNode(false); this.body.replaceWith(main); this.body = main; this.hue(p.hue || 'none'); main.innerHTML = p.html(arg) || ''; p.root = main; p.mount?.(main, arg); u.solid = name !== 'pause'; u.stage?.hook(); this.el.toggleAttribute('data-view3d', !!p.view3d);
    $$(this.el, '[data-tab]').forEach((t) => t.toggleAttribute('aria-current', t.dataset.tab === name)); this.hints(p.hints?.() || [['ok', 'Choose'], ['cancel', 'Back']]); this.el.classList.add('on'); this.el.classList.remove('in'); void this.el.offsetWidth; this.el.classList.add('in'); const f = $(main, '[data-lead]') || $(main, '[data-first]'); if (f) u.keys.focus(f, true); else { document.activeElement?.blur?.(); }
  }
  hue(c) { this.bg.dataset.cls = c; }
  hints(l) { this.foot.innerHTML = l.concat(this.loose || this.ui.front?.on ? [] : [['tabs', 'Next page']]).map(([k, t]) => `<span>${`<span class="key" data-key="${k}">${this.ui.keys.cap(k)}</span>`}${esc(t)}</span>`).join(''); }
  back() { if (this.now?.back?.()) return; const s = this.stack.pop(); this.ui.sound('ui_back'); if (s) { const [n, a] = s; const keep = this.stack.slice(); this.show(n, a, true); this.stack = keep; } else this.hide(); }
  hide() { if (!this.name) return; this.now?.leave?.(); this.ui.stage?.hide?.(); this.name = null; this.now = null; this.stack.length = 0; this.ui.solid = false; this.el.classList.remove('on'); this.ui.sound('ui_close'); this.ui.setOpen(this.ui.front?.on ? 'title' : null); if (this.ui.front?.on) this.ui.front.enter?.(); }
  get loose() { return ['pause', 'settings', 'shop', 'credits', 'cook', 'sleep', 'charms', 'smith', 'temper', 'yard'].includes(this.name); }
  has(n) { return !!this.make[n]; }
  tab(d) { if (this.ui.front?.on || this.loose) return false; const L = TABS.map((t) => t[0]), i = L.indexOf(this.name); this.show(L[(i + d + (i < 0 && d < 0 ? 1 : 0) + L.length) % L.length], null, true); this.ui.sound('ui_tab'); return true; }
  alt() { this.now?.alt?.(); }
  stick(x, y, dt, p) { this.now?.stick?.(x, y, dt, p); }
  resize() { this.now?.resize?.(); }
  update(dt) { this.now?.update?.(dt); }
}
export { clamp };
