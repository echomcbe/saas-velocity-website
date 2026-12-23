// The ring bag (all rings, compare, choose three) and the care page (feed, rest, play with a creature you can see).
import { icon } from './icons.js';
import { arc, setArc, medal, emblem, CLASSES } from './art.js';
import { $, $$, esc, clamp, num, cap, share } from './dom.js';

const MOOD = { joyful: 'Joyful', happy: 'Happy', restless: 'Restless', hungry: 'Hungry', tired: 'Tired', hurt: 'Needs a rest', sad: 'Sad' };
const STAT = [['hp', 'Health', 'hp'], ['atk', 'Attack', 'atk'], ['def', 'Defence', 'def'], ['spd', 'Speed', 'spd']];
const bondWord = (b) => (b >= 100 ? 'Inseparable' : b >= 75 ? 'Devoted' : b >= 50 ? 'Trusting' : b >= 25 ? 'Friendly' : 'Getting to know you');
const pips = (r, S) => { const d = S.creature(r.id), top = d?.legendary ? 3 : num(r.stage, 1), extra = Math.min(3, num(r.copies, 1)) - 1; return `<span class="pips" title="Stage ${top}">${[1, 2, 3].map((i) => `<i class="${i <= top ? 'on' : ''}"></i>`).join('')}${[4, 5].map((i) => `<i class="x ${extra >= i - 3 ? 'on' : ''}"></i>`).join('')}</span>`; };

export class BagPage {
  constructor() { this.filter = null; this.sort = 'level'; }
  hints() { return [['ok', 'Choose'], ['cancel', 'Back']]; }
  keep() { return this.sel; }
  list() { const S = this.ui.S, k = { level: (a, b) => b.level - a.level, name: (a, b) => S.ringName(a).localeCompare(S.ringName(b)), bond: (a, b) => b.bond - a.bond }[this.sort]; return S.owned.filter((r) => !this.filter || S.cls(r.id) === this.filter).sort(k); }
  html(arg) {
    const S = this.ui.S; if (arg && S.ring(arg)) this.sel = arg; if (!S.ring(this.sel)) this.sel = S.slot(this.g.rings?.active | 0)?.uid || S.owned[0]?.uid || null; const have = new Set(S.owned.map((r) => S.cls(r.id)));
    if (!S.owned.length) return `<div class="empty">${medal('none', icon('bag'))}<h2>No rings yet</h2><p>Beat a wild creature and its ring is yours. The first one is not far away.</p></div>`;
    const carried = S.owned.filter((r) => !r.stored).length; return `<div class="bag"><section class="b-left"><div class="b-bar2"><p><b>${carried}</b> of ${S.capacity} carried${S.owned.length > carried ? `, ${S.owned.length - carried} in the chest` : ''}</p><div class="pick" data-sort>${[['level', 'Level'], ['bond', 'Bond'], ['name', 'Name']].map(([k, t]) => `<button data-v="${k}" aria-pressed="${k === this.sort}">${t}</button>`).join('')}</div></div>
      <div class="sieve"><button data-f="" aria-pressed="${!this.filter}">All</button>${CLASSES.filter((c) => have.has(c)).map((c) => `<button data-f="${c}" data-cls="${c}" aria-pressed="${this.filter === c}" aria-label="${S.classOf(c).name}" title="${S.classOf(c).name}">${icon('c-' + c)}</button>`).join('')}</div>
      <div class="tray scroll"></div></section><section class="b-right"></section></div>`;
  }
  mount(root) {
    if (!this.ui.S.owned.length) return; this.root = root; this.tray(); this.detail(); const u = this.ui, R = u.g.rings;
    root.addEventListener('focusin', (e) => { const c = e.target.closest('[data-uid]'); if (c && c.dataset.uid !== this.sel) { this.sel = c.dataset.uid; this.detail(); this.mark(); } });
    root.addEventListener('click', (e) => {
      const t = e.target, c = t.closest('[data-uid]'); if (c) { this.sel = c.dataset.uid; this.detail(); this.mark(); if (u.keys.dev !== 'touch' && e.detail === 0) u.keys.focus($(root, '.hand [data-slot]'), true); return; }
      const f = t.closest('[data-f]'); if (f) { this.filter = f.dataset.f || null; $$(root, '[data-f]').forEach((n) => n.setAttribute('aria-pressed', n === f)); this.tray(); return; } const s = t.closest('[data-sort] button'); if (s) { this.sort = s.dataset.v; $$(root, '[data-sort] button').forEach((n) => n.setAttribute('aria-pressed', n === s)); this.tray(); return; }
      const sl = t.closest('[data-slot]'); if (sl) { const i = +sl.dataset.slot, had = u.S.slot(i); if (had?.uid === this.sel) { R.unequip?.(i); } else if (R.equip) R.equip(this.sel, i); else R.equipped[i] = this.sel; u.sound('ring_equip'); this.detail(); this.tray(); u.keys.focus($(root, `[data-slot="${i}"]`), true); return; }
      const a = t.closest('[data-act]')?.dataset.act; if (a === 'care') u.pages.show('care', this.sel); else if (a === 'book') u.pages.show('dex', u.S.ring(this.sel)?.id); else if (a === 'store') { const r = u.S.ring(this.sel); (r.stored ? R.take?.(r.uid) : R.store?.(r.uid)); this.ui.pages.show('bag', this.sel, true); }
    });
  }
  mark() { $$(this.root, '[data-uid]').forEach((n) => n.classList.toggle('sel', n.dataset.uid === this.sel)); }
  tray() { const S = this.ui.S, eq = this.g.rings?.equipped || [], box = $(this.root, '.tray'), L = this.list(); box.innerHTML = L.map((r) => `<button class="cell ${r.uid === this.sel ? 'sel' : ''} ${r.stored ? 'kept' : ''}" data-uid="${esc(r.uid)}" data-cls="${S.cls(r.id)}" ${r.uid === this.sel ? 'data-first' : ''}>${medal(S.cls(r.id), this.ui.face(r.id, r.stage))}<em class="lv">${r.level}</em>${eq.includes(r.uid) ? `<em class="worn" aria-label="In your hand">${eq.indexOf(r.uid) + 1}</em>` : ''}${num(r.hunger) > 60 ? `<em class="want">${icon('hunger')}</em>` : num(r.rest, 100) < 25 ? `<em class="want">${icon('rest')}</em>` : ''}<span>${esc(S.ringName(r))}</span></button>`).join('') || '<p class="note">No rings of this class yet.</p>'; }
  detail() {
    const S = this.ui.S, r = S.ring(this.sel), box = $(this.root, '.b-right'); if (!r) { box.innerHTML = ''; return; } const d = S.creature(r.id) || {}, c = S.cls(r.id), cur = S.slot(this.g.rings?.active | 0), other = cur && cur !== r ? cur : null, a = S.stats(d, r.level, r.stage), b = other ? S.stats(S.creature(other.id), other.level, other.stage) : null, need = S.need(r), K = S.classOf(c); this.ui.pages.hue(c);
    const top = { hp: Math.max(a.hp, b?.hp || 0, 120), atk: Math.max(a.atk, b?.atk || 0, 40), def: Math.max(a.def, b?.def || 0, 30), spd: 12 };
    box.innerHTML = `<div class="r-card" data-cls="${c}"><div class="r-top"><div class="r-pic"><i class="ros"></i>${this.ui.bigRing(r.id, r.stage)}</div><div class="r-who"><h2>${esc(S.ringName(r))}</h2><p>${esc(d.title || '')}</p><p class="r-cls">${emblem(c)}${esc(K.name)}${pips(r, S)}</p><p class="r-lv"><b>Level ${r.level}</b><span class="line" style="--f:${(share(r.xp, need) * 100).toFixed(1)}%"></span><small>${Math.max(0, Math.round(need - num(r.xp)))} to go</small></p></div></div>
      <div class="r-care">${[['hunger', 'Food', S.full(r)], ['rest', 'Rest', S.awake(r)], ['heart', 'Bond', num(r.bond) / 100]].map(([i, t, v]) => `<div>${icon(i)}<span>${t}</span><span class="line" style="--f:${(clamp(v) * 100).toFixed(0)}%"></span></div>`).join('')}</div>
      <div class="r-stats">${other ? `<p class="vs">Compared with ${esc(S.ringName(other))}</p>` : ''}${STAT.map(([k, t, i]) => { const x = a[k], y = b?.[k], df = b ? Math.round((x - y) * 10) / 10 : 0; return `<div>${icon(i)}<span>${t}</span><span class="line s" style="--f:${(x / top[k] * 100).toFixed(1)}%">${b ? `<i style="left:${(y / top[k] * 100).toFixed(1)}%"></i>` : ''}</span><b>${x}</b><em class="${df > 0 ? 'up' : df < 0 ? 'down' : ''}">${df ? (df > 0 ? '+' : '−') + Math.abs(df) : ''}</em></div>`; }).join('')}</div>
      <p class="r-beats">Strong against ${K.strong?.map((q) => S.classOf(q).name).join(', ') || 'nothing yet'}. Weak against ${K.weak?.map((q) => S.classOf(q).name).join(', ') || 'nothing yet'}.</p>
      <div class="hand"><p>Put it in your hand</p>${[0, 1, 2].map((i) => { const q = S.slot(i); return `<button data-slot="${i}" class="${q === r ? 'sel' : ''}" aria-label="Place ${i + 1}${q ? ', now ' + esc(S.ringName(q)) : ', empty'}">${medal(q ? S.cls(q.id) : 'none', q ? this.ui.face(q.id, q.stage) : icon('plus'))}</button>`; }).join('<i class="link"></i>')}</div>
      <div class="row"><button class="btn" data-act="care">${icon('care')}Care</button><button class="btn" data-act="book">${icon('dex')}In the book</button>${this.g.rings?.store ? `<button class="btn" data-act="store">${icon('backpack')}${r.stored ? 'Carry it' : 'Leave in chest'}</button>` : ''}</div></div>`;
  }
}

export class CarePage {
  constructor() { this.view3d = true; }
  hints() { return [['ok', 'Give'], ['cancel', 'Back']]; }
  keep() { return this.sel; }
  html(arg) {
    const S = this.ui.S; if (arg && S.ring(arg)) this.sel = arg; if (!S.ring(this.sel)) this.sel = (S.ringOut() || S.slot(this.g.rings?.active | 0) || S.owned[0])?.uid || null; const r = S.ring(this.sel); if (!r) return `<div class="empty">${medal('none', icon('care'))}<h2>Nobody to look after yet</h2><p>Creatures live in their rings. Win one, then come back with something to eat.</p></div>`; this.hue = S.cls(r.id);
    const first = [0, 1, 2].map((i) => S.slot(i)).filter(Boolean), rest = S.owned.filter((q) => !first.includes(q) && !q.stored); return `<div class="care"><nav class="c-who scroll">${first.concat(rest).map((q) => `<button data-uid="${esc(q.uid)}" class="${q === r ? 'sel' : ''}" aria-label="${esc(S.ringName(q))}">${medal(S.cls(q.id), this.ui.face(q.id, q.stage))}</button>`).join('')}</nav><div class="c-view" data-view></div><section class="c-side"></section></div>`;
  }
  mount(root) {
    this.root = root; const u = this.ui; if (!u.S.ring(this.sel)) return; this.side(); this.view();
    root.addEventListener('click', (e) => {
      const t = e.target, w = t.closest('[data-uid]'); if (w) { this.sel = w.dataset.uid; $$(root, '[data-uid]').forEach((n) => n.classList.toggle('sel', n === w)); this.side(); this.view(); return; } const r = u.S.ring(this.sel), R = u.g.rings, f = t.closest('[data-food]');
      if (f) { const id = f.dataset.food, had = num(r.hunger); if (num(u.S.items[id]) <= 0) return; const ok = R.feed?.(r.uid, id); if (ok !== false) { this.use(id); u.stage?.play('eat'); this.say(this.loves(r, id) ? 'It loves this!' : had < 15 ? 'It eats it to be polite.' : 'That hit the spot.'); u.sound('eat'); } else this.say('It is full right now.'); this.side(id); return; }
      const a = t.closest('[data-act]')?.dataset.act; if (a === 'rest') { R.rest?.(r.uid); u.stage?.play('sleep'); clearTimeout(this.z); this.z = setTimeout(() => u.stage?.play('wake'), 2600); this.say('It curls up and sleeps like a stone.'); this.side(null, 'rest'); } else if (a === 'play') { const ok = R.pet ? R.pet(r.uid) : true; u.stage?.play('happy'); this.say(ok === false ? 'It is still happy from the last time.' : 'It leans into your hand.'); u.sound('happy'); this.side(null, 'play'); } else if (a === 'evolve') { u.close(); R.evolve?.(r.uid); }
    });
    const v = $(root, '[data-view]'); drag(v, (x, y) => u.stage?.drag(x, y));
  }
  use(id) { const S = this.ui.S, st = this.g.story; if (st?.useItem) st.useItem(id, 1); else if (st?.takeItem) st.takeItem(id, 1); else if (S.items[id] > 0 && !Object.isFrozen(S.items)) S.items[id]--; }
  loves(r, id) { const d = this.ui.S.creature(r.id) || {}, it = this.ui.S.item(id) || {}; return d.food === id || d.food === it.name || it.taste?.includes(d.cls) || it.loved?.includes?.(r.id); }
  say(t) { const n = $(this.root, '.c-say'); if (n) { n.textContent = t; n.classList.remove('on'); void n.offsetWidth; n.classList.add('on'); } }
  view() { const r = this.ui.S.ring(this.sel); this.ui.stage?.show($(this.root, '[data-view]'), { id: r.id, stage: r.stage }); }
  side(focus, act) {
    const S = this.ui.S, r = S.ring(this.sel), d = S.creature(r.id) || {}, box = $(this.root, '.c-side'), c = S.cls(r.id), it = S.items, foods = Object.keys(it).filter((k) => num(it[k]) > 0 && S.item(k)?.kind === 'food').sort((a, b) => this.loves(r, b) - this.loves(r, a)), said = $(this.root, '.c-say')?.textContent || ''; this.hue = c;
    box.dataset.cls = c; box.innerHTML = `<h2>${esc(S.ringName(r))}</h2><p class="mood">${esc(MOOD[S.mood(r)] || cap(S.mood(r)))}. ${esc(bondWord(num(r.bond)))}.</p><div class="dials">${[['hunger', 'Food', S.full(r)], ['rest', 'Rest', S.awake(r)], ['heart', 'Bond', num(r.bond) / 100], ['hp', 'Health', num(r.hp, 1)]].map(([i, t, v]) => `<div class="dial ${v < 0.3 ? 'low' : ''}" data-v="${v}">${arc('d', { w: 8, r: 42 })}${icon(i)}<span>${t}</span></div>`).join('')}</div><p class="c-say on" role="status">${esc(said)}</p>
      <h3>Food in your bag</h3><div class="foods scroll">${foods.map((k) => `<button data-food="${esc(k)}" class="${this.loves(r, k) ? 'love' : ''}" title="${esc(S.item(k).text || '')}">${icon('food')}<span>${esc(S.item(k).name)}${this.loves(r, k) ? '<small>Favourite</small>' : ''}</span><b>${it[k]}</b></button>`).join('') || `<p class="note">Your bag is empty. ${d.food ? `It likes ${esc(String(S.item(d.food)?.name || d.food).toLowerCase())}. ` : ''}Pick food up on your way or buy it in any city.</p>`}</div><div class="row"><button class="btn" data-act="rest" ${foods.length ? '' : 'data-first'}>${icon('rest')}Rest</button><button class="btn" data-act="play">${icon('toy')}Play</button>${this.g.rings?.canEvolve?.(r) ? `<button class="btn gold" data-act="evolve">${icon('stages')}Evolve</button>` : ''}</div>`;
    $$(box, '.dial').forEach((n) => setArc($(n, '.arc'), +n.dataset.v)); const f = focus ? $(box, `[data-food="${focus}"]`) || $(box, '[data-food]') || $(box, '[data-act]') : act ? $(box, `[data-act="${act}"]`) : $(box, '[data-food]') || $(box, '[data-act]'); if (f) { f.dataset.first = ''; this.ui.keys.focus(f, true); }
  }
  stick(x, y, dt) { if (Math.abs(x) + Math.abs(y) > 0.2) this.ui.stage?.drag(x * dt * 260, y * dt * 200); }
  leave() { clearTimeout(this.z); this.ui.stage?.hide(); }
}
export function drag(n, move, tap) { let on = null, far = 0; n.addEventListener('pointerdown', (e) => { on = [e.clientX, e.clientY]; far = 0; n.setPointerCapture?.(e.pointerId); }); n.addEventListener('pointermove', (e) => { if (!on) return; const x = e.clientX - on[0], y = e.clientY - on[1]; far += Math.abs(x) + Math.abs(y); on = [e.clientX, e.clientY]; move(x, y, e); }); const up = (e) => { if (on && far < 8) tap?.(e); on = null; }; n.addEventListener('pointerup', up); n.addEventListener('pointercancel', () => { on = null; }); }
export { pips };
