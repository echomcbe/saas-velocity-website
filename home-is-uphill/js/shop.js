// The shop. It is only ever there when a real store is behind it, and it only sells looks, thanks and (one day) more islands.
//
// A store is any object with these four functions:
//   available()   true when something can be bought here and now
//   products()    a promise of [{ id, price }]: price is the store's own words, like "$3.99", or null when only the store may say it
//   buy(id)       a promise of { ok: true } or { ok: false, why: 'cancel' | 'wait' | 'away' | 'fail' }
//   restore()     a promise of the ids already paid for on this account
// and, if it can: owned(), the same as restore() but silent, and changed(f), which calls f when a purchase arrives late.
import W from './words-shop.js';
import { PACKS, unpack } from './stone.js';
import { pic } from './pics.js';
import { soft } from './fit.js';
import { WARDROBE, PACK, OUTFITS, showPack } from './wardrobe.js';
const KEY = 'homeisuphill.shop', KEEPS = ['supporter'], SELLS = ['supporter', 'stones', 'sack', 'parcel', 'tip'], USED = ['stones', 'sack', 'parcel'];
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };

// The web page has no store, so it has no shop.
export const nothing = { available: () => false, products: async () => [], buy: async () => ({ ok: false, why: 'fail' }), restore: async () => [] };

// Which store is this copy of the game sold in?
export async function findStore() {
  try {
    const cap = window.Capacitor;
    if (cap && cap.isNativePlatform && cap.isNativePlatform()) return (await import('./shop-phone.js')).open(cap);
    if (window.desk && window.desk.steam) return (await import('./shop-steam.js')).open(window.desk.steam);
    // Only while making the game, on this very computer. The build script leaves the file out of every copy that is sold.
    if (/^(localhost|127\.0\.0\.1)$/.test(location.hostname) && new URLSearchParams(location.search).has('teststore')) return (await import('./shop-test.js')).open();
  } catch (e) { /* no store, no shop */ }
  return nothing;
}

export function readOwned() { try { const q = JSON.parse(localStorage.getItem(KEY)); return Array.isArray(q && q.have) ? KEEPS.filter(k => q.have.includes(k)) : []; } catch (e) { return []; } }
function writeOwned(have) { try { localStorage.setItem(KEY, JSON.stringify({ have })); return true; } catch (e) { return false; } }

export class Shop {
  // g: { save, keep, snd, show, wear (the wardrobe), closet }
  constructor(g, store) {
    this.g = g; this.have = readOwned(); if (!this.owns('supporter') && Object.keys(PACK).some(k => g.save.own.includes(k))) { this.have.push('supporter'); writeOwned(this.have); } // the save game and the shop agree
    this.store = nothing; this.goods = {}; this.on = false; this.busy = false; this.tried = null; g.closet.g.shop = this; this.fair(); this.grant();
    this.ready = this.start(store);
  }
  style() { if (this.css) return; const l = this.css = el('link'); l.rel = 'stylesheet'; l.href = 'css/shop.css'; document.head.append(l); }
  get open() { return this.store.available() && SELLS.some(k => this.goods[k]); }
  owns(id) { return this.have.includes(id); }

  async start(store) {
    this.store = store || await findStore(); if (this.store === nothing) return;
    if (this.store.changed) this.store.changed(e => { if (e && e.id) this.deliver(e.id, e.tx, true); this.check(); });
    await this.look(); await this.check(); if (this.open && this.g.closet.on && !this.on) this.g.closet.draw();
  }
  // Ask for the goods and their prices. Asked again later if the phone was offline.
  async look() { this.asked = Date.now(); try { const l = await this.store.products(); this.goods = {}; for (const p of l) if (SELLS.includes(p.id)) this.goods[p.id] = p; if (this.open) this.style(); } catch (e) { this.goods = {}; } if (this.on && !this.paying) this.draw(); }
  // What does the store say is already paid for? This only ever adds: a store that is slow or signed out never takes clothes away.
  async check() { if (this.store.late) try { for (const e of await this.store.late()) this.deliver(e.id, e.tx, true); } catch (e) { /* asked again next time */ } if (!this.store.owned) return; try { this.add(await this.store.owned()); } catch (e) { /* asked again next time */ } }
  add(ids) { const fresh = ids.filter(k => KEEPS.includes(k) && !this.owns(k)); if (!fresh.length) return 0; this.have.push(...fresh); writeOwned(this.have); this.grant(); if (this.on && !this.paying) this.draw(); return fresh.length; }
  // Bought clothes are looks and nothing else: each is exactly as warm as the warmest piece you have found for the same place. Never warmer, never a cold night for having paid.
  fair() { const save = this.g.save; for (const k in PACK) Object.defineProperty(PACK[k], 'warm', { configurable: true, get: () => { let n = 0; for (const o of save.own) { const w = WARDROBE[o]; if (w && !w.pack && w.slot === PACK[k].slot && w.warm > n) n = w.warm; } return n; } }); }
  // Things that are used up: warm stones go in the pocket, a parcel in the bag. late: the store sent it by itself, so it must bring a receipt.
  deliver(id, tx, late) { if (!USED.includes(id) || late && !tx) return false; const P = this.g.pocket(); if (!P.fresh(tx)) return false; if (PACKS[id]) P.add(PACKS[id]); else { unpack(this.g.save.trip); this.g.keep(); } if (late && this.on && !this.paying) { this.note = W.thanks[id]; this.draw(); } return true; }
  sells(id) { return this.open && !!this.goods[id]; }
  price(id) { return this.goods[id] && this.goods[id].price; }
  get canAd() { return !!(this.store.ad && this.store.canAd && this.store.canAd()); }
  async watch() { try { return await this.store.ad() === true; } catch (e) { return false; } }
  // Puts the pack in the bag.
  grant() { if (!this.owns('supporter')) return; showPack(true); const own = this.g.save.own; for (const k in PACK) if (!own.includes(k)) own.push(k); this.g.keep(); }

  // ---------- the two quiet ways in
  door(text, sub, f) { const b = el('button', 'stovedoor'); b.append(el('b', '', text)); if (sub) b.append(el('small', '', sub)); b.onclick = () => { this.g.snd.fx('tap'); f(); }; return b; }
  // On the Clothes screen, under what you own.
  mention(rack) {
    if (this.store !== nothing && !this.open && Date.now() - (this.asked || 0) > 45000) this.look().then(() => { if (this.open && this.g.closet.on && !this.on) this.g.closet.draw(); });
    if (!this.open || this.owns('supporter') || !this.goods.supporter) return;
    rack.append(this.door(W.door.closet, W.title, () => this.enter(() => { this.g.show('closet'); this.g.closet.draw(); }, true)));
  }
  // At the end of the credits.
  thanks(body) { if (!this.open) return; const d = el('div', 'group'); d.append(this.door(W.door.camp, W.door.campText, () => this.enter(() => this.g.show('camp'), false))); body.append(d); }

  // ---------- the screen
  build() {
    const s = this.sec = el('section', 'screen'); s.id = 'stove'; const v = el('div', 'spin'); v.setAttribute('aria-hidden', 'true'); this.sheet = soft(el('div', 'sheet')); s.append(v, this.sheet); document.getElementById('ui').append(s);
    let x0 = null; v.addEventListener('pointerdown', e => { x0 = e.clientX; try { v.setPointerCapture(e.pointerId); } catch (q) { /* gone already */ } }); v.addEventListener('pointermove', e => { if (x0 === null) return; this.g.closet.spin += (e.clientX - x0) * .011; x0 = e.clientX; }); for (const k of ['pointerup', 'pointercancel']) v.addEventListener(k, () => { x0 = null; });
    addEventListener('keydown', e => { if (!this.on || e.ctrlKey || e.metaKey || e.altKey) return; if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); if (this.busy) return; if (this.paying) this.back(); else this.leave(); } else if (this.paying && !this.busy && (/^\d$/.test(e.key) || e.key === 'Backspace')) { e.preventDefault(); e.stopImmediatePropagation(); this.type(e.key); } }, true);
  }
  // live: Aren is standing there, so clothes can be tried on.
  enter(back, live, want) { if (!this.open || this.on) return; if (!this.sec) this.build(); this.on = true; this.leaveTo = back; this.live = live; this.paying = null; this.note = ''; this.tried = null; this.sec.classList.toggle('live', live); this.draw(); this.g.show('stove'); if (want && this.goods[want]) this.ask(want); this.sheet.scrollTop = 0; this.sec.querySelector('.close').focus({ preventScroll: true }); }
  leave() { if (!this.on || this.busy) return; this.on = false; this.paying = null; if (this.tried) { this.tried = null; this.g.wear.dress(); } this.g.snd.fx('back'); this.leaveTo(); }
  head(title) { const h = el('div', 'head'), x = el('button', 'round close'); x.setAttribute('aria-label', W.close); x.innerHTML = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'; x.onclick = () => this.leave(); h.append(el('h2', '', title), x); return h; }
  say() { const p = el('p', 'note', this.note); p.setAttribute('role', 'status'); return p; }

  draw() {
    this.sec.classList.remove('paying'); const kids = [this.head(W.title)], G = W.goods; if (this.store.test) kids.push(el('p', 'test', W.test)); kids.push(el('p', 'soft', W.intro)); if (this.note) kids.push(this.say());
    const card = (id, ...more) => { const c = el('div', 'good ' + id), t = el('div', 'gtop'); const P0 = { stones: 'warmstone', sack: 'warmsack', parcel: 'parcel' }[id]; if (P0) t.append(pic(P0)); t.append(el('h3', '', G[id].name)); c.append(t, el('p', '', G[id].text), ...more); return c; };
    const buy = (id, text) => { const p = this.goods[id], b = el('button', id === 'supporter' ? 'big' : 'mid', p.price ? text(p.price) : W.see); b.onclick = () => this.ask(id); return b; };
    if (this.goods.supporter || this.owns('supporter')) { const mine = this.owns('supporter'), row = el('div', 'fits'); for (const [id, name, on] of OUTFITS) { const b = el('button', 'fit' + (this.tried === id ? ' on' : '')), i = el('img'); i.src = 'assets/shop/' + id + '.webp'; i.alt = ''; i.width = 240; i.height = 320; b.append(i, el('span', '', name)); b.disabled = !this.live; if (this.live) { b.setAttribute('aria-pressed', String(this.tried === id)); b.onclick = () => this.try(id, on, mine); } row.append(b); } kids.push(card('supporter', row, el('p', 'tiny', mine ? this.live ? W.wear : W.owned : this.live ? W.tryOn : ''), ...(mine ? [] : [buy('supporter', W.buy)]))); }
    for (const id of USED) if (this.goods[id]) kids.push(card(id, buy(id, W.buy)));
    if (this.goods.tip) kids.push(card('tip', buy('tip', W.give)));
    kids.push(card('isle', el('p', 'soon', G.isle.soon))); const r = el('button', 'mid', W.restore); r.onclick = () => this.fetch(); kids.push(el('p', 'tiny', W.plain), r); const y = this.sheet.scrollTop; this.sheet.replaceChildren(...kids); this.sheet.scrollTop = y;
  }
  try(id, on, mine) { const g = this.g; g.snd.fx('stick'); if (mine) { this.tried = id; g.save.on = { ...g.save.on, ...on }; g.keep(); g.wear.dress(); } else if (this.tried === id) { this.tried = null; g.wear.dress(); } else { this.tried = id; g.wear.show(on); } this.draw(); const b = this.sheet.querySelector('.fit.on'); if (b) b.focus({ preventScroll: true }); }

  // ---------- paying: what it is, what it costs, a small sum, one yes
  ask(id) { this.g.snd.fx('tap'); this.paying = id; this.miss = 0; this.note = ''; this.sum(); this.bill(); this.sheet.scrollTop = 0; }
  sum() { const a = 12 + Math.floor(Math.random() * 18), b = 13 + Math.floor(Math.random() * 26); this.q = [a, b]; this.typed = ''; }
  get right() { return this.grown || this.typed === String(this.q[0] + this.q[1]); }
  type(k) { if (k === 'Backspace') this.typed = this.typed.slice(0, -1); else if (this.right || this.typed.length > 1) return; else this.typed += k; this.note = ''; this.g.snd.fx('tap'); if (this.typed.length === 2 && !this.right) { if (++this.miss > 2) { this.paying = null; this.note = W.pay.shut; this.draw(); return; } this.sum(); this.note = W.pay.wrong; } this.bill(); const y = this.sheet.querySelector(this.right ? '.big' : '.sum b'); if (this.right && y) y.focus({ preventScroll: false }); }
  bill() {
    const id = this.paying, p = this.goods[id], P = W.pay, kids = [this.head(P.head[id])], pad = el('div', 'pad'), box = el('div', 'gate'), sum = el('p', 'sum', P.gate + ' '), q = el('span', 'q', P.ask + this.q[0] + ' + ' + this.q[1] + '? '), ans = el('b', this.right ? 'ok' : '', this.typed.padEnd(2, '\u2007')); if (this.store.test) kids.push(el('p', 'test', W.test)); kids.push(el('p', '', P.text[id] + ' ' + (p.price ? P.price(p.price) : P.noPrice)));
    q.append(ans); sum.append(q); for (const k of ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'Backspace', '0']) { const b = el('button', 'mid', k === 'Backspace' ? '\u232b' : k); if (k === 'Backspace') b.setAttribute('aria-label', P.rub); b.disabled = this.busy || (this.right && k !== 'Backspace'); b.dataset.k = k; b.onclick = () => { this.type(k); const n = this.paying && !this.right && this.sheet.querySelector(`[data-k="${k}"]`); if (n) n.focus({ preventScroll: true }); }; pad.append(b); }
    if (this.grown) box.classList.add('known'); const yes = el('button', 'big', P.yes[id] ? P.yes[id](p.price) : P.pay(p.price)), no = el('button', 'mid', P.no); yes.disabled = this.busy || !this.right; no.disabled = this.busy; yes.onclick = () => this.pay(); no.onclick = () => this.back(); const say = this.say(); const end = el('div', 'ends'); end.append(say, yes, no); box.append(...(this.grown ? [] : [sum, pad]), end); kids.push(box); this.sec.classList.add('paying'); this.sheet.replaceChildren(...kids);
  }
  back() { if (this.busy) return; this.paying = null; this.note = ''; this.g.snd.fx('back'); this.draw(); }
  async pay() {
    const id = this.paying; if (this.busy || !id || !this.right) return; this.grown = this.busy = true; this.note = W.busy; this.bill(); let r; try { r = await this.store.buy(id); } catch (e) { r = { ok: false, why: 'fail' }; } this.busy = false; if (this.paying !== id) return;
    this.paying = null; if (r && r.ok) { this.note = W.thanks[id]; this.g.snd.fx('photo'); const t = this.tried; if (KEEPS.includes(id)) this.add([id]); else this.deliver(id, r.tx); if (t && this.owns('supporter')) { const o = OUTFITS.find(q => q[0] === t); this.g.save.on = { ...this.g.save.on, ...o[2] }; this.g.keep(); this.g.wear.dress(); } } else this.note = (r && r.why === 'wait' && USED.includes(id) ? W.waitUsed : W[(r && r.why) || 'fail']) || W.fail; this.draw(); this.sheet.scrollTop = 0; const n = this.sheet.querySelector('.close'); if (n) n.focus({ preventScroll: true });
  }
  async fetch() { if (this.busy) return; this.g.snd.fx('tap'); this.busy = true; this.note = W.busy; this.draw(); let n = null; try { const ids = await this.store.restore(); this.add(ids); n = ids.filter(k => KEEPS.includes(k)).length; } catch (e) { /* said below */ } this.busy = false; this.note = n === null ? W.noBack : W.back(n); this.draw(); this.sheet.scrollTop = 0; }
}
export { WARDROBE };
