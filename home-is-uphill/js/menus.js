// Menus without a mouse: a gamepad moves between the buttons on any screen, and one step back works the same from everywhere
// (B on a gamepad, the back button on an Android phone).
const $ = id => document.getElementById(id), ORDER = ['stove', 'again', 'menu', 'map', 'shop', 'closet', 'camp', 'who', 'fishing', 'talk', 'fire', 'letter', 'summit', 'title'], on = id => { const e = $(id); return !!e && e.classList.contains('on'); };
ORDER.push('skikeep');
const top = () => ORDER.find(on), key = (type, k) => dispatchEvent(new KeyboardEvent(type, { key: k, bubbles: true, cancelable: true }));
// Goes back one step. Returns false when there is nowhere to go back to (the title), so an app may close itself.
export function stepBack() {
  if (on('stove')) { key('keydown', 'Escape'); return true; } if (on('closet')) { $('closetx').click(); return true; } if (on('camp')) { $('closecamp').click(); return true; }
  if (on('who')) { $('whox').click(); return true; } if (on('title') || on('load')) return false; if (on('film-text') || on('letter') || on('summit')) return true; key('keydown', 'Escape'); return true;
}
// The ring around the chosen button is for people who use keys. It goes away at the first tap or click.
addEventListener('keydown', e => { if (e.isTrusted) document.documentElement.classList.add('keys'); }, true); addEventListener('pointerdown', () => document.documentElement.classList.remove('keys'), true);
let was = {}, lock = false, rep = 0, t0 = 0, lit = null, pulling = false;
const things = s => [...s.querySelectorAll('button, input, select')].filter(e => { const b = e.getBoundingClientRect(); return b.width > 4 && !e.disabled && getComputedStyle(e).visibility !== 'hidden'; });
function light(e) { if (lit && lit !== e) lit.style.outline = lit.style.outlineOffset = ''; lit = e; if (e) { e.focus({ preventScroll: true }); e.scrollIntoView({ block: 'nearest', inline: 'nearest' }); e.style.outline = '3px solid #ffcf7d'; e.style.outlineOffset = '3px'; } }
function move(s, dx, dy) {
  const all = things(s), cur = all.includes(document.activeElement) ? document.activeElement : null; if (!cur || lit !== cur) return light(cur || s.querySelector('.big:not(:disabled)') || all[0]);
  const a = cur.getBoundingClientRect(), ax = a.x + a.width / 2, ay = a.y + a.height / 2; let best = null, bd = 1e9; for (const e of all) { if (e === cur) continue; const b = e.getBoundingClientRect(), gx = Math.max(b.x - a.right, a.x - b.right, 0), gy = Math.max(b.y - a.bottom, a.y - b.bottom, 0), x = b.x + b.width / 2 - ax, y = b.y + b.height / 2 - ay, ahead = dx ? x * dx : y * dy, side = dx ? gy : gx, go = dx ? gx : gy; if (ahead < 4) continue; const d = go + ahead * .12 + side * 3 + (dx ? Math.abs(y) : Math.abs(x)) * .1; if (d < bd) { bd = d; best = e; } } if (best) light(best);
}
function press(e, wake) { if (!e) return; if (wake) wake(); if (e.tagName === 'SELECT') { e.selectedIndex = (e.selectedIndex + 1) % e.options.length; e.dispatchEvent(new Event('change', { bubbles: true })); } else e.click(); }
// Called every frame, before the game reads the gamepad. True: a menu is open and the gamepad belongs to it.
export function padMenu(wake) {
  let g = null; try { for (const q of navigator.getGamepads ? navigator.getGamepads() : []) if (q && q.connected && q.buttons.length > 9) { g = q; break; } } catch (e) { return false; } if (!g) return false;
  const b = i => !!(g.buttons[i] && g.buttons[i].pressed), now = { a: b(0), b: b(1), start: b(9), up: b(12), down: b(13), left: b(14), right: b(15) }, hit = k => now[k] && !was[k], x = g.axes[0] || 0, y = g.axes[1] || 0, id = top(), s = id && $(id), t = performance.now(), dt = Math.min(.1, (t - t0) / 1000); t0 = t;
  if (!s) { if (hit('down') && on('walk') && !$('bagb').disabled) { was = now; lock = true; if (wake) wake(); $('bagb').click(); return true; } was = now; if (pulling) { pulling = false; key('keyup', ' '); } if (lit) light(null); if (lock && (now.a || now.b || now.start || now.down)) return true; lock = false; return false; }
  lock = true; if (id === 'fishing' && document.activeElement !== $('fishx')) { if (now.a !== pulling) { pulling = now.a; key(pulling ? 'keydown' : 'keyup', ' '); } if (hit('b')) stepBack(); was = now; return true; }
  const dx = now.right || x > .6 ? 1 : now.left || x < -.6 ? -1 : 0, dy = now.down || y > .6 ? 1 : now.up || y < -.6 ? -1 : 0; if (dx || dy) { rep -= dt; if (rep <= 0) { rep = rep < -.5 || !was.go ? .34 : .13; move(s, dy ? 0 : dx, dy); } } else rep = 0; now.go = !!(dx || dy);
  const ry = g.axes[3] || 0; if (Math.abs(ry) > .2) { const sc = [...s.querySelectorAll('*')].find(e => e.scrollHeight > e.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(e).overflowY)); if (sc) sc.scrollTop += ry * dt * 900; }
  if (hit('a')) { const c = document.activeElement; press(things(s).includes(c) ? c : s.querySelector('.big:not(:disabled)') || things(s)[0], wake); } else if (hit('b') || (hit('start') && (id === 'menu' || id === 'map'))) stepBack(); was = now; return true;
}
