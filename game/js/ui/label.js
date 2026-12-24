// The paper label on the bag: the place where the player gets a name. A name is already written on it, so one key is enough.
//   ui.label({ suggest }) -> Promise<name>     1 to 14 letters, never empty; it resolves when the paper is gone. Also bus 'label' { suggest, done(name) }.
// The name lives in story.flags.name (saved with the story) and is told to everybody with the event 'name' { name, was }.
import { icon } from './icons.js';
import { $, el, esc } from './dom.js';

export const NAMES = ['Rowan', 'Wren', 'Linden', 'Juniper', 'Ash', 'Perry', 'Marlow', 'Robin', 'Bay', 'Emery'], MAX = 14;
/** Letters, a space, an apostrophe or a hyphen in between, nothing else. */
export const clean = (t) => { t = String(t || '').normalize('NFC').replace(/[^\p{L}\p{M}' -]/gu, '').replace(/\s+/g, ' ').replace(/^[ '-]+|[ '-]+$/g, ''); t = [...t].slice(0, MAX).join('').trim(); return t && t[0].toLocaleUpperCase() + t.slice(1); };
export const heroName = (g) => g.story?.flags?.name || g.player?.called || '';

const PAPER = `<svg class="tg-p" viewBox="0 0 640 300" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="tgp" x1="0" y1="0" x2=".9" y2="1"><stop offset="0" stop-color="#f7ecd0"/><stop offset=".55" stop-color="#efdfba"/><stop offset="1" stop-color="#dcc592"/></linearGradient></defs>
  <path d="M74 6L632 3C636 100 634 200 637 293L72 297C48 276 24 248 5 219C3 172 4 126 7 82C27 54 50 28 74 6Z" fill="url(#tgp)"/><path d="M84 20L618 17C621 110 619 200 622 280L82 283C60 264 38 240 20 213C18 172 19 130 22 88C40 62 62 38 84 20Z" fill="none" stroke="#a8743a" stroke-width="2.2" opacity=".5"/>
  <path d="M420 3C428 60 415 120 430 170S418 260 426 296" fill="none" stroke="#b99a62" stroke-width="1.6" opacity=".42"/><path d="M590 240C606 236 622 246 634 262L637 293L560 294C566 268 574 246 590 240Z" fill="#b98b4a" opacity=".16"/><g fill="#8a6430" opacity=".28"><circle cx="150" cy="40" r="2"/><circle cx="520" cy="66" r="1.500"/><circle cx="344" cy="262" r="2.200"/><circle cx="596" cy="140" r="1.600"/><circle cx="214" cy="246" r="1.400"/></g></svg>`;
const STRING = '<svg class="tg-s" viewBox="0 0 200 260" aria-hidden="true"><g fill="none" stroke-linecap="round"><path d="M101 214C78 176 92 118 64 74C52 54 34 34 22 -30" stroke="#5d4022" stroke-width="8.500"/><path d="M101 214C78 176 92 118 64 74C52 54 34 34 22 -30" stroke="#c99b5c" stroke-width="5.500"/><path d="M101 214C112 170 104 120 74 78C64 62 52 40 48 -30" stroke="#5d4022" stroke-width="8.500"/><path d="M101 214C112 170 104 120 74 78C64 62 52 40 48 -30" stroke="#dcb272" stroke-width="5.500"/><path d="M54 66C60 86 82 88 88 70C84 58 62 54 54 66Z" fill="#c99b5c" stroke="#5d4022" stroke-width="3"/><path d="M58 76C44 88 40 100 30 104M84 76C96 84 106 82 116 90" stroke="#5d4022" stroke-width="7"/><path d="M58 76C44 88 40 100 30 104M84 76C96 84 106 82 116 90" stroke="#dcb272" stroke-width="4.200"/></g></svg>';

export class Label {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.on = false; }
  build(root) {
    this.el = el(`<div class="tagbox" role="dialog" aria-modal="true" aria-label="Your name"><div class="tg-w"><div class="tg">${PAPER}<i class="tg-o"></i><p class="tg-a">This bag belongs to</p><label class="tg-n"><input type="text" maxlength="${MAX}" autocomplete="off" autocapitalize="words" spellcheck="false" enterkeyhint="done" aria-label="Your name"><svg viewBox="0 0 400 14" preserveAspectRatio="none" aria-hidden="true"><path pathLength="100" d="M4 9C80 3 170 12 262 6S372 4 397 7"/></svg></label><p class="tg-b">If you find it, please bring it home.</p></div>${STRING}</div>
      <div class="tg-r"><button class="btn gold big" data-ok data-first>${icon('check')}<span></span></button><button class="btn" data-other>${icon('swap')}Another name</button></div><p class="tg-h">Write a name of your own, or keep this one.</p></div>`); root.append(this.el);
    this.in = $(this.el, 'input'); this.ok = $(this.el, '[data-ok]'); this.in.addEventListener('input', () => this.says()); this.in.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); e.stopPropagation(); this.done(); } }); this.ok.addEventListener('click', () => this.done()); $(this.el, '[data-other]').addEventListener('click', () => this.other());
    this.g.bus.on('label', (e) => { const p = this.ask(e || {}); if (typeof e?.done === 'function') p.then(e.done); });
  }
  box() { return this.on ? this.el : null; }
  first() { return this.ui.keys.dev === 'keys' ? this.in : this.ok; }
  says() { const n = clean(this.in.value); this.ok.setAttribute('aria-disabled', !n); $(this.ok, 'span').textContent = n ? `I am ${n}` : 'Write a name'; this.in.style.setProperty('--z', Math.min(1, 9.5 / Math.max(9.5, [...this.in.value].length)).toFixed(3)); }
  other() { const L = NAMES.filter((n) => n !== clean(this.in.value)); this.i = ((this.i ?? Math.random() * L.length | 0) + 1) % L.length; this.in.value = L[this.i]; this.says(); this.ui.sound('ui_move'); }
  ask({ suggest = '', again = false } = {}) {
    if (this.on) return this.job; const was = heroName(this.g), ui = this.ui; this.before = ui.current; this.back = document.activeElement; this.again = again; this.was = was; this.on = true; this.ending = false; this.in.value = clean(again ? was || suggest : suggest || was) || NAMES[Math.random() * NAMES.length | 0]; this.says();
    if (!this.before) ui.setOpen('label'); this.el.classList.remove('off', 'signed'); this.el.classList.add('on'); this.g.audio?.play?.('page', { gain: 0.7 }); this.says(); const f = this.first(); ui.keys.focus(f, true); if (f === this.in) this.in.select(); return (this.job = new Promise((ok) => (this.end = ok)));
  }
  /** Ink dries, the paper swings back to the bag. */
  done() {
    if (!this.on || this.ending) return; const n = clean(this.in.value); if (!n) { this.ui.sound('denied'); this.in.value = ''; this.ui.keys.focus(this.in, true); return; }
    this.ending = true; this.in.value = n; this.says(); this.in.blur(); this.el.classList.add('signed'); this.ui.sound('craft'); const g = this.g, was = this.was, still = g.settings.v.reducedMotion; if (n !== was) { if (g.story?.set) g.story.set('name=' + n); else if (g.story?.flags) g.story.flags.name = n; if (g.player) g.player.called = n; g.bus.emit('name', { name: n, was }); }
    setTimeout(() => { this.el.classList.add('off'); setTimeout(() => this.gone(n), still ? 60 : 460); }, still ? 350 : 950);
  }
  gone(n) { this.on = false; this.el.classList.remove('on', 'off', 'signed'); if (!this.before && this.ui.current === 'label') this.ui.setOpen(null); if (this.back?.isConnected) this.back.focus?.({ preventScroll: true }); this.end?.(n); }
  /** Escape or B: in the story there is no way round a name, from the settings it just goes away. */
  leave() { if (!this.on || this.ending) return; if (this.again && this.was) { this.ending = true; this.el.classList.add('off'); setTimeout(() => this.gone(this.was), 300); } else { const f = this.ok; if (document.activeElement !== f) this.ui.keys.focus(f, true); else this.done(); } }
  update() {}
}
export { esc };
