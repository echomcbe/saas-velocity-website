// The title over the living world, starting and continuing, and the dark moment when you fall.
import { icon } from './icons.js';
import { twelve } from './art.js';
import { $, $$, el, esc, clamp, num } from './dom.js';

const LINES = ['Every creature is a ring. Every ring is somebody.', 'Beat it, win it, wear it, become it.', 'The great ring has been asleep for a very long time.'];
export class Title {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.on = false; this.t = 0; }
  build(root) {
    this.el = el(`<div class="title"><div class="ti-side"><h1 class="mark" aria-label="Ringbound"><span>Ringb</span><span class="o">${twelve(this.g.data.classes, { r: 37, w: 15, gap: 4.5, lines: 1 })}</span><span>und</span></h1><p class="ti-line"></p><nav class="list"></nav></div><p class="ti-foot"><span class="key" data-key="ok">${this.ui.keys.cap('ok')}</span>Choose</p></div>`); root.append(this.el);
    this.fall = el('<div class="fall" aria-live="assertive"><div><svg class="f-broken" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 8A42 42 0 0 1 88 32"/><path d="M92 46A42 42 0 0 1 60 91"/><path d="M46 92A42 42 0 0 1 9 60"/><path d="M8 47A42 42 0 0 1 38 10"/></svg><h1></h1><p></p></div></div>'); root.append(this.fall);
    this.el.addEventListener('click', (e) => { const k = e.target.closest('[data-do]')?.dataset.do; if (k) this.pick(k); });
  }
  box() { return this.on ? this.el : null; }
  menu() {
    const s = this.g.save, has = s.exists, d = s.data || {}, S = this.ui.S, r = S.slot(num(d.rings?.active) | 0) || S.owned[0], where = this.g.world?.regionAt?.(this.g.player.pos.x, this.g.player.pos.z)?.name, h = num(d.ui?.played) / 3600, big = has ? `${r ? `${S.ringName(r)}, level ${r.level}. ` : ''}${where || ''}${h > 0.1 ? `. ${h < 1 ? Math.round(h * 60) + ' minutes' : h.toFixed(1) + ' hours'} played` : ''}` : '';
    const L = [has && ['go', 'Continue', big], ['new', has ? 'New game' : 'Begin', ''], ['settings', 'Settings', ''], ['shop', 'Shop', ''], ['credits', 'Credits', '']].filter(Boolean); $(this.el, '.list').innerHTML = L.map(([k, t, m], i) => `<button data-do="${k}" ${i ? '' : 'data-first'}><i class="ro"></i><span>${t}${m ? `<small>${esc(m)}</small>` : ''}</span></button>`).join(''); $(this.el, '.ti-line').textContent = LINES[Math.floor(Math.random() * LINES.length)];
  }
  show() {
    this.on = true; this.t = 0; this.menu(); this.el.classList.add('on'); this.ui.setOpen('title'); this.g.audio?.music?.('title'); this.g.bus.emit('title:on', {}); const P = this.g.player; this.home = P.pos.clone(); this.a = num(P.yaw) + 2.4; this.ui.after(0.1, () => { if (this.on && !this.ui.pages?.box?.()) this.ui.keys.focus($(this.el, '[data-first]'), true); }); this.wake = true;
  }
  enter() { if (this.on) this.ui.keys.focus($(this.el, '[data-first]'), true); }
  back() {}
  async pick(k) {
    const u = this.ui, g = this.g; if (this.leaving) return; if (k === 'settings' || k === 'credits' || k === 'shop') return u.pages.show(k); if (k === 'new' && g.save.exists) { if (!(await u.confirm('Start a new game?', { more: 'Your saved game will be replaced. This cannot be undone.', yes: 'Start new', no: 'Keep my game', bad: true }))) return; u.restart(); return; }
    this.leaving = true; u.sound('start'); this.el.classList.add('go'); u.fade(true, 0.7); setTimeout(() => { this.on = false; this.leaving = false; this.el.classList.remove('on', 'go'); g.bus.emit('title:off', {}); g.audio?.music?.('explore'); u.begin(k === 'new'); u.after(0.3, () => { if (!g.story?.scenes?.black) u.fade(false, 1.4); }); /* a story that opens in the dark lifts the veil itself */ }, 760);
  }
  update(dt) { // a slow walk round the place where you will start, looking out over the land
    if (!this.on) return; const g = this.g, C = g.camera, still = g.settings.v.reducedMotion; this.t += dt; const a = this.a + (still ? 0 : Math.sin(this.t * 0.035) * 0.5), H = this.home, r = 11, x = H.x + Math.sin(a) * r, z = H.z + Math.cos(a) * r, gy = Math.max(g.world.heightAt?.(x, z) ?? 0, g.world.waterAt?.(x, z) ?? -1e9, H.y - 3), y = gy + 3.1 + (still ? 0 : Math.sin(this.t * 0.11) * 0.7); C.position.set(x, y, z); const px = Math.cos(a) * 4.6, pz = -Math.sin(a) * 4.6; C.lookAt(H.x - Math.sin(a) * 9 - px, H.y + 1.9, H.z - Math.cos(a) * 9 - pz); C.updateMatrixWorld();
  }

  // ---------- falling and getting up ----------
  down(e) { const boss = this.g.combat?.boss, n = this.fall; $(n, 'h1').textContent = boss ? 'It was stronger this time' : 'You need a rest'; $(n, 'p').textContent = boss ? 'You wake outside the ring. Nothing is lost, and now you know its moves.' : 'Somebody carries you to the last safe place. Nothing is lost.'; this.ui.setOpen('down'); n.classList.add('on'); void e; void clamp; void icon; void $$; }
  rise() { this.fall.classList.remove('on'); if (this.ui.current === 'down') this.ui.setOpen(null); }
}
