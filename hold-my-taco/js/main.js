// The game itself: screens, touch, and what happens when.
import { GIANTS, THINGS, count } from './things.js';
import { makeOrder, dayOrder } from './order.js';
import { Shift } from './shift.js';
import { SHELLS, paintShell } from './shells.js';
import { Sound } from './sound.js';
import { Ads } from './ads.js';
import { load, store, MAXUP } from './save.js';
const $ = id => document.getElementById(id), body = document.body, STEP = 1 / 120, { min, max, floor, round, abs } = Math;
const S = load(), snd = new Sound(), ads = new Ads(); snd.on = S.sound; let view, game, order, state = 'home', day = false, held = new Set(), rest = 0, last = 0, slow = 1, slowTo = 1, photo = null, paidOut = 0, saved = false, sawReward = false, shareText = '', demoHold = true, dare = null;
const today = () => { const d = new Date(); return floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }, keep = () => store(S), txt = (el, v) => { if (el.textContent !== v) el.textContent = v; };
const UPS = [['grip', 'Sticky'], ['reach', 'Big shell'], ['tips', 'Tips']], price = l => round(50 * 1.3 ** l / 10) * 10, buzz = n => { try { if (navigator.vibrate && S.sound) navigator.vibrate(n); } catch (e) { /* no buzz */ } };
const SCREENS = ['won', 'lost', 'paused', 'shells', 'giants', 'day'], show = id => { for (const s of SCREENS) $(s).hidden = s !== id; };
const img = (id, alt = '') => { const i = new Image(); i.src = view.icon(id); i.alt = alt; i.draggable = false; return i; };

// Screens
function setState(s) { state = s; body.className = s; ads.play(s === 'run'); snd.play(s === 'run'); if (s !== 'run') { snd.roll(0, 1); held.clear(); } }
function home() {
  day = false; dare = dare && !dare.used ? dare : null; order = makeOrder(dare ? dare.n : S.order); attract(true); setState('home'); show(''); clearTip(); shout(''); view.setMode('home', true); view.setShell(S.shell);
  txt($('sign'), dare ? `Order ${dare.n}: beat ${dare.bites} bites` : `Order ${S.order}: ${order.giant.name}`); refresh();
}
function attract(first) { game = new Shift(order, { grip: 5, reach: 3, tips: 0 }); game.demo = true; view.load(order, game); if (first) view.gap = undefined; }
function refresh() {
  txt($('bank'), S.coins.toLocaleString('en')); $('sound').setAttribute('aria-pressed', S.sound); $('toDay').classList.toggle('new', S.day.on !== today());
  $('ups').replaceChildren(...UPS.map(([k, name]) => { const b = document.createElement('button'), l = S.up[k], full = l >= MAXUP, c = price(l); b.type = 'button'; b.className = full ? 'max' : S.coins < c ? 'no' : ''; b.innerHTML = `${name}<small>Level ${l + 1}</small><span class="cost">${full ? 'Max' : c}</span>`; b.setAttribute('aria-label', full ? `${name}, fully upgraded` : `Upgrade ${name} for ${c} coins`); b.onclick = () => { if (full || S.coins < c) { snd.fx('nope'); nudge(b); return; } S.coins -= c; S.up[k]++; keep(); snd.fx('buy'); refresh(); $('ups').children[UPS.findIndex(u => u[0] === k)].focus({ preventScroll: true }); }; return b; }));
}
const nudge = b => { b.classList.remove('shake'); void b.offsetWidth; b.classList.add('shake'); };
function start(fold) {
  photo = null; saved = false; sawReward = false; S.runs++; if (dare) dare.used = true; order = day ? dayOrder(today()) : makeOrder(dare ? dare.n : S.order); game = new Shift(order, day ? { grip: 0, reach: 0, tips: 0 } : S.up); view.load(order, game); view.setMode('run'); setState('run'); show(''); rest = 0; slow = slowTo = 1; teach = {}; if (!fold) held.clear();
  $('yum').replaceChildren(...order.wants.map(i => img(i))); $('yuck').replaceChildren(...order.hates.map(i => img(i))); const c = $('card'); c.classList.remove('in'); void c.offsetWidth; c.classList.add('in'); const top = order.good; [order.need, top * .62, top * .82].forEach((v, i) => { document.querySelectorAll('#bar u')[i].style.left = 100 * min(1, v / top) + '%'; }); hud(true); shout(''); clearTip();
  if (!S.tips.hold) tip('Hold to fold. Let go to shake.');
}

// Messages
let tipT = 0, teach = {}; const tip = (t, secs = 0) => { txt($('tip'), t); $('tip').classList.add('go'); tipT = secs; }, clearTip = () => { $('tip').classList.remove('go'); tipT = 0; };
function shout(t, kind = '') { const e = $('shout'); e.className = ''; if (!t) return; txt(e, t); void e.offsetWidth; e.className = 'go ' + kind; }
let hudOld = ''; function hud(force) {
  const b = game.bites, k = b + '|' + game.junk; if (!force && k === hudOld) return; hudOld = k; $('fill').style.transform = `scaleX(${min(1, b / order.good)})`; const n = b >= order.good * .82 ? 3 : b >= order.good * .62 ? 2 : b >= order.need ? 1 : 0; document.querySelectorAll('#bar u').forEach((u, i) => u.classList.toggle('on', i < n)); document.querySelectorAll('#card .yuck i').forEach((u, i) => u.classList.toggle('on', i < game.junk)); $('card').classList.toggle('warn', game.junk > 0);
}

// What the player hears and sees for each event
const YUM = ['Yum!', 'Tasty!', 'Stuffed!', 'Delicious!', 'Unreal!'];
function hear(e) {
  view.hear(e); if (game.demo) return;
  switch (e.k) {
    case 'catch': snd.fx('catch', e.chain); if (e.chain % 8 === 0) shout(YUM[min(4, e.chain / 8 - 1)], 'gold'); break;
    case 'star': snd.fx('star'); shout('Golden! +5', 'gold'); break; case 'sauce': snd.fx('sauce'); shout('Sticky!', 'gold'); break;
    case 'yuck': snd.fx('yuck'); buzz(30); shout(game.junk >= 1 ? 'Shake it off!' : 'Yuck!', 'bad'); break; case 'fuse': snd.fx('fuse'); shout('Hot! Let go!', 'bad'); break; case 'boom': snd.fx('boom'); buzz(60); shout('Boom!', 'bad'); break;
    case 'plop': if (e.q.d < 40) snd.fx('plop', e.q.u); break; case 'ruin': snd.fx('ruin'); buzz(80); break; case 'coin': case 'fold': case 'drop': case 'shed': case 'close': snd.fx(e.k);
  }
}
// The first order explains itself: time slows until the player does the thing
function lesson() {
  if (!S.tips.hold) { if (game.time > 1.5 && held.size) { S.tips.hold = 1; clearTip(); } }
  slowTo = 1; if (S.tips.shake || day) return; const g = game; if (teach.t === undefined) { for (const q of g.things) if (q.kind === 'hate' && q.state === 'road' && q.d < 13) { teach.t = g.time; teach.q = q; tip(`${cap(THINGS[q.id].many)} are yucky. Let go!`); break; } return; }
  if (teach.q.state === 'fall' || teach.q.state === 'gone' || teach.q.state === 'pass') { S.tips.shake = 1; keep(); clearTip(); if (teach.q.state !== 'pass') shout('Nice!', 'gold'); return; } if (held.size && g.time - teach.t < 1.4) slowTo = .22; else if (g.time - teach.t > 4) { S.tips.shake = 1; clearTip(); }
}
const cap = s => s[0].toUpperCase() + s.slice(1);

// The end of an order
function finish() {
  setState('end'); clearTip(); view.setMode('end'); keep(); if (!game.ruined) snd.play(false);
}
const slip = (ul, rows) => { const n = rows.length, l = rows.slice(0, 5).map(([id, k]) => { const li = document.createElement('li'); li.append(img(id), Object.assign(document.createElement('b'), { textContent: k }), Object.assign(document.createElement('span'), { textContent: k === 1 ? THINGS[id].one : THINGS[id].many })); if (order.hates.includes(id)) li.className = 'bad'; return li; }); ul.replaceChildren(...l); ul.hidden = !n; };
const listing = rows => { const w = rows.slice(0, 4).map(([id, n]) => count(id, n)); return w.length > 1 ? w.slice(0, -1).join(', ') + ' and ' + w[w.length - 1] : w[0] || 'nothing at all'; };
function results() {
  if (saved) return; saved = true; const g = game, G = order.giant, rows = g.receipt(); 
  if (g.fed) {
    paidOut = g.prize; S.coins += paidOut; S.best = max(S.best, g.bites); const i = GIANTS.indexOf(G); let extra = '';
    if (day) { S.day = S.day.on === today() ? { on: S.day.on, best: max(S.day.best, g.bites), stars: max(S.day.stars, g.stars) } : { on: today(), best: g.bites, stars: g.stars }; } else { S.fed[i] = max(S.fed[i] || 0, g.stars); if (!dare || dare.n === S.order) S.order = order.n + 1; }
    if (dare) { extra = g.bites > dare.bites ? ` You beat ${dare.bites} bites!` : ` ${dare.bites} bites still wins.`; dare = null; }
    txt($('wonTitle'), `${g.bites} bites!${extra}`); txt($('wonSay'), `“${G.yum}”`); document.querySelectorAll('#wonStars i').forEach((s, k) => { s.className = k < g.stars ? 'on' : ''; s.style.animationDelay = .15 + k * .16 + 's'; }); $('wonStars').setAttribute('aria-label', `${g.stars} of 3 stars`); slip($('wonSlip'), rows); txt($('wonCoins'), '+' + paidOut); txt($('next'), day ? 'Done' : 'Next order'); $('double').hidden = !ads.ready;
    shareText = `I fed ${G.name} a taco with ${listing(rows)}. ${g.bites} bites on ${day ? "today's special" : 'order ' + order.n} in Hold My Taco.`; keep(); show('won'); snd.fx('win'); if (g.stars === 3) ads.happy(); focus('next');
  } else {
    const d = order.need - g.bites; txt($('lostTitle'), g.ruined ? 'Taco ruined!' : 'Still hungry!'); txt($('lostSay'), g.ruined ? `“${G.yuck}”` : `${G.name} needed ${d} more ${d === 1 ? 'bite' : 'bites'}.`); slip($('lostSlip'), rows);
    const free = ads.ready, can = g.ruined && !g.saved && (free || S.coins >= 100); $('keep').hidden = !can; $('keep').querySelector('svg').style.display = free ? '' : 'none'; txt($('keep').querySelector('span'), free ? 'Shake it all off' : 'Shake it off: 100'); keep(); show('lost'); focus(can ? 'keep' : 'retry');
  }
}
const focus = id => { if (matchMedia('(hover: hover)').matches) $(id).focus({ preventScroll: true }); };
async function onward(go) { snd.fx('tap'); if (!sawReward && S.order > 4) { busy(true); await ads.pause(); busy(false); } go(); }
let isBusy = false; const busy = b => { isBusy = b; body.toggleAttribute('data-busy', b); };
const tap = (id, f) => { $(id).onclick = async e => { if (isBusy) return; snd.wake(); await f(e); }; };
tap('next', () => onward(() => (day ? home() : (home(), start(false))))); tap('retry', () => onward(() => start(false))); tap('lostHome', () => { snd.fx('tap'); home(); });
tap('double', async () => { busy(true); const ok = await ads.rewarded(); busy(false); if (ok) { sawReward = true; S.coins += paidOut; keep(); $('double').hidden = true; txt($('wonCoins'), '+' + paidOut * 2); snd.fx('buy'); } else toast('No ad right now. Try again soon.'); });
tap('keep', async () => { if (ads.ready) { busy(true); const ok = await ads.rewarded(); busy(false); if (!ok) { toast('No ad right now. Try again soon.'); return; } sawReward = true; } else { if (S.coins < 100) return; S.coins -= 100; } saved = false; game.rescue(); game.saved = true; for (const q of game.taco) q.out = null; keep(); view.mood = 1; view.sickTo = 0; view.setMode('run', true); setState('run'); show(''); slow = .15; slowTo = 1; hud(true); shout('Go!', 'gold'); snd.fx('buy'); });
const pause = () => { if (state !== 'run') return; setState('paused'); body.classList.add('run'); show('paused'); focus('resume'); }; tap('pause', () => { snd.fx('tap'); pause(); });
tap('resume', () => { snd.fx('tap'); show(''); setState('run'); slow = .15; }); tap('restart', () => { snd.fx('tap'); start(false); }); tap('quit', () => { snd.fx('tap'); home(); });
tap('sound', () => { S.sound = !S.sound; snd.set(S.sound); keep(); refresh(); snd.fx('tap'); });
for (const b of document.querySelectorAll('.back')) b.onclick = () => { snd.fx('tap'); show(''); refresh(); };

// Shells, giants and today's special
tap('toShells', () => { snd.fx('tap'); shells(); show('shells'); });
function shells() {
  $('shellList').replaceChildren(...SHELLS.map(s => { const own = S.shells.includes(s.id), on = S.shell === s.id, b = document.createElement('button'), c = document.createElement('canvas'); b.type = 'button'; c.width = c.height = 128; paintShell(c, s.id); b.className = on ? 'on' : own ? '' : S.coins < s.cost ? 'no' : ''; b.append(c, s.name, Object.assign(document.createElement('span'), { textContent: on ? 'Using' : own ? 'Use' : s.cost.toLocaleString('en'), className: own ? '' : 'cost' })); b.onclick = () => { if (!own) { if (S.coins < s.cost) { snd.fx('nope'); nudge(b); return; } S.coins -= s.cost; S.shells.push(s.id); snd.fx('buy'); } else snd.fx('tap'); S.shell = s.id; view.setShell(s.id); keep(); const y = $('shellList').scrollTop; shells(); $('shellList').scrollTop = y; }; return b; }));
}
tap('toGiants', async () => { snd.fx('tap'); show('giants'); const l = GIANTS.map((g, i) => { const li = document.createElement('li'), n = S.fed[i], im = new Image(); im.alt = ''; li.className = n === undefined ? 'no' : ''; li.append(im, Object.assign(document.createElement('b'), { textContent: n === undefined ? `Order ${i + 1}` : g.name }), Object.assign(document.createElement('p'), { className: 'stars small', innerHTML: [1, 2, 3].map(k => `<i class="${(n || 0) >= k ? 'on' : ''}"></i>`).join('') })); li.im = im; return li; }); $('giantList').replaceChildren(...l); for (let i = 0; i < l.length; i++) { await new Promise(r => setTimeout(r, 0)); if ($('giants').hidden) return; l[i].im.src = view.face(GIANTS[i], i); } });
tap('toDay', () => { snd.fx('tap'); const o = dayOrder(today()), t = S.day.on === today(); $('dayFace').src = view.face(o.giant, GIANTS.indexOf(o.giant)); txt($('dayText'), `${o.giant.name} wants ${o.wants.map(i => THINGS[i].many).join(' and ')}. Everyone gets the same order, and upgrades are off.${t ? ` Your best today is ${S.day.best} bites.` : ''}`); show('day'); focus('dayGo'); });
tap('dayGo', () => { snd.fx('tap'); day = true; dare = null; start(false); });

// Sharing. The picture is taken as the taco reaches the giant's mouth.
let toastT; const toast = t => { tip(t); clearTimeout(toastT); toastT = setTimeout(clearTip, 2200); };
const openWeb = /^https?:$/.test(location.protocol) && !/claude|localhost|127\.0\.0\.1/.test(location.hostname), link = () => (openWeb ? `${location.origin}${location.pathname}${day ? '' : `#o${order.n}-${game.bites}`}` : '');
tap('share', async () => { snd.fx('tap'); const u = link(), text = shareText + (u && !day ? ' Beat that:' : ''); try { if (navigator.share && matchMedia('(pointer: coarse)').matches) { await navigator.share(u ? { text, url: u } : { text }); return; } } catch (e) { if (e && e.name === 'AbortError') return; } toast((await copy(u ? `${text} ${u}` : text)) ? 'Copied. Paste it to a friend.' : 'Sharing is blocked here. Try Picture.'); });
async function copy(t) { try { await navigator.clipboard.writeText(t); return true; } catch (e) { const a = document.createElement('textarea'); a.value = t; a.style.cssText = 'position:fixed;opacity:0'; body.append(a); a.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (x) { /* blocked */ } a.remove(); return ok; } }
function poster() {
  const W = 1080, H = 1350, c = document.createElement('canvas'), x = c.getContext('2d'), F = '"Titan One", "Arial Black", sans-serif', rows = game.receipt().slice(0, 4), top = H - 400; c.width = W; c.height = H; if (photo) x.drawImage(photo, 0, 0, W, top + 60); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(0, top + 26); for (let i = 0; i <= 30; i++) x.lineTo(i * W / 30, top + (i % 2 ? 0 : 26)); x.lineTo(W, H); x.lineTo(0, H); x.fill(); const fit = (t, y, s, col, w = W - 90) => { x.fillStyle = col; do x.font = `${s}px ${F}`; while (x.measureText(t).width > w && (s -= 2) > 20); x.fillText(t, W / 2, y); }; x.textAlign = 'center'; fit(`${game.bites} bites for ${order.giant.name}`, top + 105, 66, '#2a1c3f');
  const cw = (W - 80) / max(1, rows.length); rows.forEach(([id, n], i) => { const k = 40 + cw * (i + .5), m = pics[id]; if (m) x.drawImage(m, k - 105, top + 120, 110, 110); x.textAlign = 'left'; x.font = `60px ${F}`; x.fillStyle = order.hates.includes(id) ? '#e8372a' : '#2a1c3f'; x.fillText('×' + n, k + 8, top + 198); }); x.textAlign = 'center'; fit('Hold My Taco', H - 62, 86, '#ff5a2c'); return c;
}
const pics = {}; async function gather() { await Promise.all(game.receipt().slice(0, 4).map(([id]) => new Promise(r => { if (pics[id]) return r(); const i = new Image(); i.onload = () => { pics[id] = i; r(); }; i.onerror = r; i.src = view.icon(id); }))); }
tap('picture', async () => { snd.fx('tap'); busy(true); try { await gather(); const c = poster(), blob = await new Promise(r => c.toBlob(r, 'image/png')), name = 'hold-my-taco.png'; if (window.claude && window.claude.use) { const d = await window.claude.use('downloads'); await d.save({ filename: name, data: blob }); toast('Picture saved.'); return; } const f = new File([blob], name, { type: 'image/png' }); if (navigator.canShare && navigator.canShare({ files: [f] }) && matchMedia('(pointer: coarse)').matches) { try { await navigator.share({ files: [f], text: shareText }); } catch (e) { if (!e || e.name !== 'AbortError') throw e; } return; } const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); toast('Picture saved.'); } catch (e) { toast('Could not save the picture here.'); } finally { busy(false); } });

// Touch, mouse and keys: anything held down folds the tortilla
const skip = () => { if (state === 'end' && !saved && view.endT > .9) results(); };
addEventListener('pointerdown', e => { snd.wake(); if (e.button > 0 || (e.target.closest && e.target.closest('button, section, .deck'))) return; if (state === 'home' && !isBusy && SCREENS.every(s => $(s).hidden)) { held.add(e.pointerId); start(true); return; } if (state === 'run') held.add(e.pointerId); else skip(); });
for (const k of ['pointerup', 'pointercancel']) addEventListener(k, e => held.delete(e.pointerId)); addEventListener('contextmenu', e => e.preventDefault()); addEventListener('touchmove', e => { if (!e.target.closest || !e.target.closest('.scroll')) e.preventDefault(); }, { passive: false }); addEventListener('gesturestart', e => e.preventDefault()); addEventListener('dragstart', e => e.preventDefault());
const FOLDS = [' ', 'ArrowUp', 'ArrowDown', 'w', 's']; addEventListener('keydown', e => { if (e.metaKey || e.ctrlKey || e.altKey) return; const k = e.key.length === 1 ? e.key.toLowerCase() : e.key, open = SCREENS.find(s => !$(s).hidden); snd.wake(); if (k === 'Escape' || k === 'p') { if (state === 'run') pause(); else if (state === 'paused') $('resume').click(); else if (state === 'home' && open) { show(''); refresh(); } return; } if (!FOLDS.includes(k) || open || (k === ' ' && e.target.tagName === 'BUTTON' && state === 'home')) return; e.preventDefault(); if (e.repeat) return; if (state === 'home') { held.add('key'); start(true); } else if (state === 'run') held.add('key'); else skip(); });
addEventListener('keyup', e => { if (FOLDS.includes(e.key.length === 1 ? e.key.toLowerCase() : e.key)) held.delete('key'); }); addEventListener('blur', () => { held.clear(); pause(); });
let away = false; document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); if (document.hidden !== away) { away = document.hidden; snd.hold(away); } }); ads.onSound = on => snd.hold(!on);

// Every frame
const fit = () => { const w = innerWidth, h = innerHeight; if (w && h) view.resize(w, h); }; addEventListener('resize', fit);
function autoHold(g) { for (const q of g.things) if ((q.kind === 'hate' || q.kind === 'bomb') && (q.state === 'taco' || (q.state === 'road' && q.d < 10))) return false; return true; }
function tick(now) {
  requestAnimationFrame(tick); const real = min(.1, (now - last) / 1000 || 0); last = now; if (document.hidden || view.lost) return; let dt = real;
  if (state === 'paused') return;
  if (state === 'run' || state === 'home') {
    if (state === 'run') { lesson(); slow += (slowTo - slow) * min(1, real * (slowTo < slow ? 12 : 1.9)); dt = real * slow; } else { dt = real * .8; demoHold = autoHold(game); }
    rest += dt; const h = state === 'home' ? demoHold : held.size > 0; while (rest >= STEP) { rest -= STEP; game.step(STEP, h); if (game.done) break; } for (const e of game.events) hear(e); game.events.length = 0;
    if (state === 'home') { txt($('hintText'), demoHold ? 'Hold to fold' : 'Let go to shake'); $('thumb').classList.toggle('down', demoHold); if (game.time > 24 || game.done) attract(); } else { hud(); snd.roll(min(1, game.v / 20), 2); if (tipT > 0 && (tipT -= real) <= 0) clearTip(); if (game.done) finish(); }
  } else if (state === 'end' && !saved && view.endT > (game.ruined ? 1.15 : 3)) results();
  view.frame(dt); if (state === 'end' && !photo && !game.ruined && view.endT > 1.02 && view.endT < 1.28) photo = view.photo(720, 673);
}
async function boot() {
  try { const [{ View }] = await Promise.all([import('./view.js'), document.fonts.load('20px "Titan One"').catch(() => {}), ads.start()]); view = new View($('game')); } catch (e) { console.error(e); txt($('bootText'), 'This game needs 3D graphics, and this browser has them turned off.'); return; }
  view.cue = k => { snd.fx(k); if (k === 'chomp') buzz(50); }; $('game').addEventListener('webglcontextlost', e => { e.preventDefault(); view.lost = true; pause(); }); $('game').addEventListener('webglcontextrestored', () => { view.lost = false; });
  const m = /^#o(\d{1,4})-(\d{1,4})$/.exec(location.hash); if (m && +m[1] > 0) dare = { n: +m[1], bites: +m[2] }; fit(); home(); view.frame(.016); for (const id of new Set([...order.wants, ...order.hates])) view.icon(id); body.classList.remove('loading'); body.classList.add('home'); requestAnimationFrame(tick);
}
if (/[?&]test\b/.test(location.search)) window.TACO = { S, held, get state() { return state; }, get game() { return game; }, get view() { return view; }, get order() { return order; }, get photo() { return photo; }, start, home, finish, results, autoHold, snd, ads, setDay(d) { day = d; } };
boot();
