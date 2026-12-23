// Life outside: the bow, the fishing line, orders for your creature, names of elemental reactions, wild ones near your camp, and the card for a good catch.
import { icon } from './icons.js';
import { arc, setArc, medal, CLASSES } from './art.js';
import { thing } from './things.js';
import { $, $$, el, esc, text, html, css, cls, data, clamp, restart, num, cap } from './dom.js';

const ORDERS = [['follow', 'follow', 'Come with me', 'It walks beside you'], ['guard', 'shield', 'Guard this place', 'It watches here and drives wild rings away'], ['hunt', 'hunt', 'Go hunting', 'It brings you ordinary game'], ['gather', 'gather', 'Gather', 'Berries, herbs, wood and stone nearby'], ['stay', 'stay', 'Wait here', 'It stays until you call'], ['fetch', 'fetch', 'Fetch that', 'It brings what you are looking at'], ['scout', 'scout', 'Look around', 'It runs ahead and tells you what is there'], ['recall', 'ring', 'Back into the ring', 'It rests and gets stronger']];
const NONE = { gather: 'Nothing to gather here', hunt: 'No animals near enough', fetch: 'Nothing to fetch here', scout: 'It would rather stay', guard: 'Not here' }, SAY = { follow: 'comes with you', stay: 'waits here', guard: 'is on guard', gather: 'goes gathering', hunt: 'goes hunting', fetch: 'fetches it', scout: 'runs ahead', recall: 'goes back into its ring' };
const PLACE = { camp: 'your camp', base: 'your base', village: 'the village' };

export class Field {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; this.pops = []; this.mx = this.my = 0; }
  build(root) {
    const K = this.ui.keys, seg = ORDERS.map((o, i) => { const a0 = (i * 45 - 90 - 22.5 + 1.6) * Math.PI / 180, a1 = (i * 45 - 90 + 22.5 - 1.6) * Math.PI / 180, p = (a, k) => `${(100 + Math.cos(a) * k).toFixed(1)} ${(100 + Math.sin(a) * k).toFixed(1)}`; return `<path data-i="${i}" d="M${p(a0, 97)}A97 97 0 0 1 ${p(a1, 97)}L${p(a1, 54)}A54 54 0 0 0 ${p(a0, 54)}Z"/>`; }).join('');
    this.el = el(`<div class="field">
      <div class="bow"><svg viewBox="-50 -50 100 100" aria-hidden="true"><g class="bw">${[0, 1, 2, 3].map((i) => `<path transform="rotate(${i * 90})" d="M-9 -30A31 31 0 0 1 9 -30"/>`).join('')}</g><circle r="1.9"/></svg>${arc('draw', { w: 3.6, r: 46 })}</div>
      <div class="line"><div class="li-ring"><svg viewBox="0 0 200 200" aria-hidden="true"><path class="tr" d=""/><path class="ok" d=""/><path class="hi" d=""/><g class="needle"><path d="M100 8L107 26L100 21L93 26Z"/></g></svg><div class="li-in">${arc('land', { w: 5, r: 45 })}<span class="li-pic">${icon('fish')}</span></div></div><p class="li-say"></p></div>
      <div class="catch"></div>
      <div class="pops">${[0, 1, 2, 3].map(() => '<b class="burst"></b>').join('')}</div>
      <div class="omen" role="status"></div>
      <div class="orders"><div class="o-wheel"><svg viewBox="0 0 200 200" aria-hidden="true">${seg}</svg>${ORDERS.map((o, i) => { const a = (i * 45 - 90) * Math.PI / 180; return `<button class="o-i hit" data-i="${i}" tabindex="-1" aria-label="${o[2]}" style="left:${(50 + Math.cos(a) * 37.8).toFixed(2)}%;top:${(50 + Math.sin(a) * 37.8).toFixed(2)}%">${icon(o[1])}</button>`; }).join('')}<div class="o-mid"><span class="o-face"></span></div></div><div class="o-text"><b></b><p></p></div></div></div>`); root.append(this.el); void K;
    const q = (s) => $(this.el, s); this.n = { bow: q('.bow'), bw: q('.bw'), draw: q('.a-draw'), line: q('.line'), tr: q('.tr'), ok: q('.ok'), hi: q('.hi'), needle: q('.needle'), land: q('.a-land'), liPic: q('.li-pic'), say: q('.li-say'), catch: q('.catch'), omen: q('.omen'), ord: q('.orders'), face: q('.o-face'), ob: q('.o-text b'), op: q('.o-text p') }; this.pop = $$(this.el, '.burst').map((e) => ({ e, end: 0 })); this.segs = $$(this.el, '.orders path'); this.ics = $$(this.el, '.o-i'); this.ark(this.n.tr, 0, 1);
    this.ics.forEach((n) => { n.addEventListener('pointerdown', (e) => { e.preventDefault(); this.pick(+n.dataset.i); if (this.ui.keys.dev === 'touch') this.shut(true); }); n.addEventListener('pointerover', () => this.pick(+n.dataset.i)); }); addEventListener('mousemove', (e) => { if (!this.wheel || !document.pointerLockElement) return; this.mx += e.movementX; this.my += e.movementY; const l = Math.hypot(this.mx, this.my); if (l > 90) { this.mx *= 90 / l; this.my *= 90 / l; } if (l > 26) this.pick(this.dir(this.mx, this.my)); }); addEventListener('keydown', (e) => { if (!this.wheel) return; const k = /^(?:Digit|Numpad)([1-8])$/.exec(e.code)?.[1], d = { ArrowUp: 0, ArrowRight: 2, ArrowDown: 4, ArrowLeft: 6 }[e.code]; if (k) { this.pick(k - 1); this.shut(true); } else if (d !== undefined) this.pick(d); else if (e.code === 'Escape') this.shut(false); });
    const b = this.g.bus; b.on('catch', (e) => this.caught(e, true)); b.on('hunt', (e) => this.caught(e, false)); b.on('reaction', (e) => this.react(e)); b.on('raid:warn', (e) => this.warn(e)); b.on('raid:start', (e) => this.raid(e)); b.on('raid:end', (e) => this.over(e)); b.on('base:raid', (e) => this.raid({ kind: 'base', ...e })); b.on('fish:away', () => this.away()); b.on('companion:done', (e) => { if (e?.order === 'scout' && e.found) this.told(e); });
    b.on('cook', (e) => { const r = this.S.recipes().find((k) => k.id === e?.id); if (r && this.ui.current !== 'cook') this.ui.toast(`${r.name} is ready`, { pic: thing(r.made, r.it), kind: 'good' }); }); b.on('job', (e) => { const r = this.S.ring(e?.uid); if (r && e.made && !this.ui.current) { const m = Array.isArray(e.made) ? e.made : typeof e.made === 'object' ? Object.entries(e.made) : [[e.made, 1]]; void m; } });
  }

  // ---------- a gauge that is a piece of a ring ----------
  ark(path, a, b) { const A = 216, S = 288, p = (t, k) => { const q = (A + S * t - 90) * Math.PI / 180; return `${(100 + Math.cos(q) * k).toFixed(1)} ${(100 + Math.sin(q) * k).toFixed(1)}`; }, big = (b - a) * S > 180 ? 1 : 0, d = b - a < 0.004 ? '' : `M${p(a, 88)}A88 88 0 ${big} 1 ${p(b, 88)}`; if (path._k !== d) { path._k = d; path.setAttribute('d', d); } }
  update(dt) {
    const g = this.g, V = g.survival || {}, n = this.n, human = !this.S.body, I = g.input;
    // ---- the bow
    const B = V.bow && typeof V.bow === 'object' ? V.bow : V, aim = human && V.tool === 'bow' && !!(B.aiming ?? B.aim ?? (I.is('guard') || I.is('attack'))), draw = clamp(num(B.draw ?? B.pull ?? B.power)); cls(n.bow, 'on', aim); if (aim) { css(n.bw, 'transform', `scale(${(1.34 - draw * 0.72).toFixed(3)})`); setArc(n.draw, draw); cls(n.bow, 'full', draw >= 0.98); }
    // ---- the fishing line
    const F = V.fishing || V.fish || null, st = F && (F.state || F.phase || (F.active === false ? '' : 'wait')), on = human && !!F && !!st && !['idle', 'off', 'none', 'done'].includes(st); cls(n.line, 'on', on);
    if (on) {
      const s = /cast|power|throw|charge/.test(st) ? 'cast' : /bite|strike|nibble/.test(st) ? 'bite' : /fight|reel|pull|hook/.test(st) ? 'fight' : 'wait'; if (this.fs !== s) { this.fs = s; data(n.line, 's', s); if (s === 'bite') { restart(n.line, 'snap'); this.ui.sound('fish_bite'); } } const ten = clamp(num(s === 'cast' ? F.power ?? F.charge : F.tension)), z = F.zone || F.safe || [0.3, 0.72]; this.ark(n.ok, s === 'fight' ? clamp(z[0]) : 0, s === 'fight' ? clamp(z[1]) : s === 'cast' ? ten : 0); this.ark(n.hi, s === 'fight' ? 0.88 : 0, s === 'fight' ? 1 : 0); css(n.needle, 'transform', `rotate(${(216 + 288 * ten).toFixed(1)}deg)`); const prog = clamp(num(F.progress ?? (F.dist !== undefined ? 1 - F.dist / Math.max(1, num(F.far, 20)) : 0))); setArc(n.land, s === 'fight' ? prog : 0); cls(n.line, 'hot', s === 'fight' && ten > 0.85); cls(n.line, 'slack', s === 'fight' && ten < z[0]);
      const K = this.ui.keys, words = { cast: 'Let go to throw', wait: F.text || 'Watch the float', bite: `<span class="key big">${K.cap('attack')}</span> Now!`, fight: ten > 0.85 ? 'Let it run!' : ten < z[0] ? `<span class="key">${K.cap('attack')}</span> Hold to reel in` : 'Good, keep it there' }[s]; html(n.say, words);
    } else this.fs = '';
    // ---- names of reactions float up from the target
    for (const p of this.pop) if (p.end) { p.end -= dt; if (p.end <= 0) { p.end = 0; p.e.classList.remove('on'); } else if (p.at && this.ui.battle.spot(p.at, this.o ||= { x: 0, y: 0, z: 0 }, 'chest')) p.e.style.transform = `translate3d(${this.o.x.toFixed(0)}px,${this.o.y.toFixed(0)}px,0)`; }
    this.wheeling(dt);
  }

  // ---------- a good catch ----------
  caught(e, fish) {
    if (!e?.kind) return; const k = this.S.wild().find((w) => w.id === e.kind), nm = k?.name || cap(String(e.kind).replace(/_/g, ' ')), R = (this.ui.caught[e.kind] ||= { n: 0, best: 0 }); R.n++; const size = num(e.size), rec = e.record ?? (size > R.best && R.n > 1); if (size > R.best) R.best = size; const first = R.n === 1, u = k?.unit || (fish ? 'cm' : 'kg'); if (this.ui.current) return;
    if (!fish && !first && !rec) { return; } this.n.omen.classList.remove('on'); const n = this.n.catch; n.innerHTML = `<span class="c-pic">${this.wildPic(k, e.kind)}</span><div><p>${first ? 'New in your record book' : rec ? 'Your biggest yet' : fish ? 'Caught' : 'Good shot'}</p><h2>${esc(nm)}</h2>${size ? `<b>${size < 10 ? size.toFixed(1) : Math.round(size)} ${u}</b>` : ''}</div>`; restart(n, 'on'); cls(n, 'best', !!rec || first); this.ui.after(4.2, () => n.classList.remove('on')); this.ui.sound(rec || first ? 'record' : 'catch');
  }
  wildPic(k, id) { let u = null; try { u = this.g.wildlife?.icon?.(id); } catch (e) { /* none yet */ } return typeof u === 'string' ? `<img class="pic" alt="" src="${u}">` : thing(id, { name: k?.name || id, tint: k?.tint, kind: k?.fish ? 'fish' : 'food' }); }
  away() { const n = this.n.say; html(n, 'It got away'); }
  told(e) { const L = (e.found || []).slice(0, 2).map((f) => f.text || f.word || '').filter(Boolean); if (L.length) this.ui.toast(`${this.S.bodyName(e.creature)} saw ${L.join(' and ')}`, { id: e.creature?.id, time: 6 }); }
  react(e) { const p = this.pop.find((q) => !q.end) || this.pop[0]; if (!e?.name) return; const c = e.cls ? [].concat(e.cls) : [e.a, e.b].filter(Boolean), A = CLASSES.includes(c[0]) ? this.S.classOf(c[0]) : null, B = CLASSES.includes(c[1]) ? this.S.classOf(c[1]) : A; p.e.innerHTML = `<span>${esc(e.name)}</span>`; p.e.style.setProperty('--a', A?.color2 || '#fff3cf'); p.e.style.setProperty('--b', B?.color || '#ffd36b'); p.at = e.target; p.end = 1.5; restart(p.e, 'on'); }

  // ---------- wild ones that come for a place you care about (events raid:*, never called that on the screen) ----------
  name(e) { const p = e?.place; const n = typeof p === 'string' ? this.ui.wmap?.all?.find((q) => q.id === p || q.id === 'village:' + p || q.name === p)?.name || (p.includes('_') || p === e.kind ? '' : cap(p)) : p?.name; return n || cap(PLACE[e?.kind] || 'this place'); }
  /** One quiet line at the top: something hostile is near a place you care about, or it is over. */
  omen(ic, t, more, good, s = 5) { if (this.ui.hot) { this.ui.toast(t, { icon: ic, kind: good ? 'good' : '' }); return; } this.n.catch.classList.remove('on'); const n = this.n.omen; n.innerHTML = `${icon(ic)}<div>${esc(t)}${more ? `<small>${more}</small>` : ''}</div>`; n.className = 'omen' + (good ? ' good' : ''); restart(n, 'on'); this.ui.cancel(this.omT); this.omT = this.ui.after(s, () => n.classList.remove('on')); }
  warn(e) { const k = this.name(e), at = this.ui.time; if (at - (this.warned ?? -99) < 12) return; this.warned = at; const V = e?.kind === 'village', w = e?.who || e?.id || e?.creature, d = this.S.creature(w?.id || w); this.omen('horn', e?.text || (d ? `${cap(d.name)} is coming closer to ${k.replace(/^Your/, 'your').replace(/^The /, 'the ')}` : 'Something is coming closer'), V && !e?.text ? esc('You have stayed here for a long time. The wild ones have noticed.') : ''); this.ui.sound('horn'); }
  raid(e) {
    const at = this.ui.time; if (at - (this.struck ?? -99) < 12) return; this.struck = this.warned = at; const w = e?.who || e?.id || e?.creature, d = this.S.creature(w?.id || w), k = this.name(e).replace(/^Your/, 'your').replace(/^The /, 'the ');
    this.omen('horn', d ? `${cap(d.name)} attacks ${k}` : num(e?.count) > 1 ? `Wild ones attack ${k}` : `Something attacks ${k}`); this.ui.sound('horn');
  }
  over(e) { const won = e?.won !== false, lost = e?.lost || e?.damage, gifts = this.S.pairs(e?.reward || e?.rewards || e?.gifts); this.warned = this.struck = -99; this.omen(won ? 'shield' : 'home', won ? 'It is quiet again' : 'They got in this time', e?.text ? esc(e.text) : gifts.length ? `<ul class="gifts">${gifts.slice(0, 4).map(([id, k]) => `<li>${thing(id, this.S.item(id) || {})}${esc(this.S.itemName(id))}${k > 1 ? ` × ${k}` : ''}</li>`).join('')}</ul>` : won ? '' : esc(typeof lost === 'string' ? lost : 'Things can be mended. Nobody was lost.'), won, 5.5); this.ui.sound(won ? 'safe' : 'loss'); }

  // ---------- orders ----------
  get can() { return !!this.g.rings?.companion && !this.ui.current && !this.g.rings.busy && !this.g.building?.active && !this.g.arena?.match; }
  wheeling(dt) {
    const I = this.g.input, held = I.down.has('orders'), pad = this.ui.keys.dev === 'pad' && I.down.has('map'); if (this.wheel) { if (!held && !pad && this.ui.keys.dev !== 'touch') this.shut(true); else if (pad) { const p = navigator.getGamepads?.()[0], x = p?.axes[2] || p?.axes[0] || 0, y = p?.axes[3] || p?.axes[1] || 0; if (Math.hypot(x, y) > 0.5) this.pick(this.dir(x, y)); } if (!this.g.rings?.companion) this.shut(false); return; }
    if (pad) { this.mapT = (this.mapT || 0) + dt; if (this.mapT > 0.28 && this.can) this.openWheel(); } else { if (this.mapT > 0 && this.mapT <= 0.28 && !this.ui.current) this.ui.open('map'); this.mapT = 0; } if (held && this.can && !this.was) this.openWheel(); else if (held && !this.was && !this.ui.current && !this.g.rings?.companion && !this.g.rings?.worn && this.ui.S.slot(this.g.rings?.active | 0)) this.ui.toast('Call your creature first, then give it an order', { icon: 'throw' }); this.was = held;
  }
  dir(x, y) { return Math.round(((Math.atan2(x, -y) * 180 / Math.PI + 360) % 360) / 45) % 8; }
  openWheel() { this.wheel = true; this.mapT = 0; this.mx = this.my = 0; this.sel = -1; this.g.input.enabled = false; const c = this.g.rings.companion; html(this.n.face, medal(c.cls || this.S.cls(c.id), this.ui.face(c.id))); text(this.n.ob, this.S.bodyName(c)); const now = c.mind?.order || c.order; text(this.n.op, now && SAY[now] ? `It ${SAY[now].replace('comes', 'walks')} right now` : 'What should it do?'); this.segs.forEach((s) => s.classList.remove('on')); this.ics.forEach((s) => s.classList.remove('on')); this.n.ord.classList.add('on'); this.ui.sound('ui_open'); }
  pick(i) { if (i === this.sel || !this.wheel) return; this.sel = i; this.segs.forEach((s, k) => s.classList.toggle('on', k === i)); this.ics.forEach((s, k) => s.classList.toggle('on', k === i)); text(this.n.ob, ORDERS[i][2]); text(this.n.op, ORDERS[i][3]); this.ui.sound('ui_move'); }
  shut(go) {
    if (!this.wheel) return; this.wheel = false; this.was = true; this.n.ord.classList.remove('on'); if (!this.ui.current) this.g.input.enabled = true; if (!go || this.sel < 0) return; const [k] = ORDERS[this.sel], g = this.g, c = g.rings?.companion; if (!c) return; g.bus.emit('orders', { order: k, creature: c }); if (k === 'recall') { g.rings.recall?.(); return; } const t = k === 'fetch' ? g.player.target || g.story?.nearest || null : null, ok = g.rings.order?.(k, t) ?? g.creatures?.order?.(c, k, t) ?? c.mind?.command?.(k, t); this.ui.toast(ok === false ? NONE[k] || 'It cannot do that here' : `${this.S.bodyName(c)} ${SAY[k]}`, { id: c.id });
  }
}
