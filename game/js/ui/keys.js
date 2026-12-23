// Which device is in the hand, how its buttons look, and moving the highlight around menus with keys, a gamepad or a finger.
import { KEYS as BASE } from '../core/core.js';
import { icon } from './icons.js';
import { $$, clamp, esc } from './dom.js';

// two buttons that only the interface uses
const KEYS = { ...BASE, pack: ['KeyP'], orders: ['KeyV'] };
const PAD = { jump: 'A', dodge: 'B', attack: 'X', interact: 'Y', throw: 'LB', guard: 'RB', nextRing: 'LT', ability1: 'RT', map: 'View', menu: 'Menu', sprint: 'L3', lock: 'R3', ability2: '↑', transform: '↓', ability3: '←', ability4: '→', orders: 'View', wear: 'Y', power: 'Hold Y', swap1: 'LT', swap2: 'LT', swap3: 'LT', tool: '↑', camp: '←', build: '→', forward: 'L', move: 'L', ok: 'A', cancel: 'B', tabs: 'LB RB', look: 'R' };
const NAMES = { Space: 'Space', ShiftLeft: 'Shift', ShiftRight: 'Shift', ControlLeft: 'Ctrl', ControlRight: 'Ctrl', AltLeft: 'Alt', AltRight: 'Alt', Escape: 'Esc', Tab: 'Tab', Enter: 'Enter', Backspace: 'Back', CapsLock: 'Caps', ArrowUp: '↑', ArrowDown: '↓', ArrowLeft: '←', ArrowRight: '→', Comma: ',', Period: '.', Slash: '/', Semicolon: ';', Quote: "'", Minus: '-', Equal: '=', Backquote: '`', BracketLeft: '[', BracketRight: ']', Backslash: '\\' };
export const ACTIONS = [['Moving', [['forward', 'Walk forward'], ['back', 'Walk back'], ['left', 'Walk left'], ['right', 'Walk right'], ['jump', 'Jump, climb, fly up'], ['sprint', 'Run'], ['dodge', 'Dodge']]], ['Fighting', [['attack', 'Attack'], ['guard', 'Guard'], ['lock', 'Lock on'], ['ability1', 'Attack 1'], ['ability2', 'Attack 2'], ['ability3', 'Attack 3'], ['ability4', 'Attack 4']]], ['Rings', [['throw', 'Call or call back'], ['wear', 'Wear or take off'], ['nextRing', 'Next ring'], ['transform', 'Transform, then finisher']]], ['Everything else', [['interact', 'Talk, open, pick up'], ['map', 'Map'], ['bag', 'Rings'], ['quests', 'Quests'], ['dex', 'Creature book'], ['care', 'Care'], ['pack', 'Bag'], ['menu', 'Pause']]], ['Living in the world', [['tool', 'Next tool'], ['build', 'Build'], ['camp', 'Make a camp'], ['power', 'What your creature can do here'], ['photo', 'Take pictures'], ['orders', 'Give an order (hold)'], ['swap1', 'Swap to ring 1'], ['swap2', 'Swap to ring 2'], ['swap3', 'Swap to ring 3']]]];
export const codeName = (c) => (!c ? 'None' : NAMES[c] || (c.startsWith('Key') ? c.slice(3) : c.startsWith('Digit') ? c.slice(5) : c.startsWith('Numpad') ? 'Num ' + c.slice(6) : c.startsWith('Mouse') ? 'Mouse ' + (+c.slice(5) + 1) : c));

export class Keys {
  constructor(ui) {
    this.ui = ui; this.g = ui.g; const I = this.g.input; this.map = {}; for (const [a, l] of Object.entries(KEYS)) this.map[a] = [...l]; this.stock = JSON.parse(JSON.stringify(this.map));
    const mine = this.g.settings.v.keys; if (mine) for (const a in mine) if (this.map[a] && Array.isArray(mine[a])) this.map[a] = [...mine[a]]; this.apply();
    this.dev = I.touch ? 'touch' : 'keys'; this.held = {}; this.stickAt = 0;
    addEventListener('keydown', (e) => { this.device('keys'); this.key(e); }, true); addEventListener('mousemove', (e) => { if (e.movementX || e.movementY) { if (this.dev !== 'touch' || !this.touched || performance.now() - this.touched > 1200) this.device('keys'); this.mouse = performance.now(); } }, { passive: true });
    addEventListener('touchstart', () => { this.touched = performance.now(); this.device('touch'); }, { passive: true, capture: true });
    addEventListener('mousedown', (e) => { if (this.binding) { e.preventDefault(); e.stopPropagation(); this.bound('Mouse' + e.button); } }, true);
  }
  apply() { const by = {}; for (const [a, l] of Object.entries(this.map)) for (const k of l) (by[k] ||= []).push(a); this.g.input.by = by; }
  save() { this.g.settings.set('keys', this.map); this.apply(); this.redraw(); }
  reset() { this.map = JSON.parse(JSON.stringify(this.stock)); this.g.settings.set('keys', null); this.apply(); this.redraw(); }
  bind(a, done) { this.binding = { a, done }; }
  bound(code) { const { a, done } = this.binding; this.binding = null; if (code !== 'Escape') { for (const k in this.map) if (k !== a) this.map[k] = this.map[k].filter((c) => c !== code); this.map[a] = [code, ...this.map[a].filter((c) => c !== code).slice(0, 1)].slice(0, 2); this.save(); } this.g.input.pressed?.clear?.(); done?.(code !== 'Escape'); }
  device(d) { if (this.dev === d) return; this.dev = d; if (this.ui.root) this.ui.root.dataset.dev = d; this.redraw(); this.g.bus.emit('device', d); }
  redraw() { if (this.ui.root) for (const n of $$(this.ui.root, '[data-key]')) { n.innerHTML = this.cap(n.dataset.key); n.classList.toggle('unset', n.textContent.trim() === 'None'); } }
  /** The picture of the button for an action. */
  cap(a) {
    if (this.dev === 'pad') { const v = PAD[a] || PAD[{ close: 'cancel', back2: 'cancel' }[a]] || ''; return v && `<kbd class="p p-${/^[ABXY]$/.test(v) ? v : 'o'}">${esc(v)}</kbd>`; } if (this.dev === 'touch') return `<kbd class="t">${icon({ interact: 'hand', attack: 'attack', guard: 'guard', dodge: 'dodge', jump: 'jump', throw: 'throw', wear: 'wear', nextRing: 'swap', transform: 'transform', lock: 'aim', tool: 'swap', build: 'build', camp: 'fire', orders: 'follow', pack: 'pack', map: 'map', care: 'care' }[a] || 'hand')}</kbd>`;
    if (a === 'move') return ['forward', 'left', 'back', 'right'].map((k) => `<kbd>${esc(codeName(this.map[k][0]))}</kbd>`).join(''); if (a === 'look') return `<kbd class="m">${icon('mouse')}</kbd>`; const c = { ok: 'Enter', cancel: 'Escape', tabs: 'Tab' }[a] || this.map[a]?.[0]; if (!c) return ''; const m = { Mouse0: 'mouse0', Mouse1: 'mouse1', Mouse2: 'mouse2' }[c]; return m ? `<kbd class="m">${icon(m)}</kbd>` : `<kbd>${esc(codeName(c))}</kbd>`;
  }

  // ---------- moving the highlight ----------
  get layer() { return this.ui.layer(); }
  list() { const l = this.layer; return l ? $$(l, 'button,input,[tabindex="0"]').filter((n) => !n.disabled && n.tabIndex >= 0 && n.offsetParent !== null && !n.closest('[inert]')) : []; }
  key(e) {
    if (this.binding) { e.preventDefault(); e.stopPropagation(); if (!e.repeat) this.bound(e.code); return; } const l = this.layer; if (!l) return; const typing = e.target.tagName === 'INPUT' && e.target.type !== 'range'; if (e.code === 'Escape' && e.target.tagName === 'INPUT') { e.preventDefault(); if (typing) this.focus(this.ui.first(), true); else this.ui.back(); return; } const d = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.code] || (!typing && { KeyW: [0, -1], KeyS: [0, 1], KeyA: [-1, 0], KeyD: [1, 0] }[e.code]);
    if (d && !(typing && d[0])) { e.preventDefault(); this.go(d[0], d[1]); } else if (e.code === 'Tab') { e.preventDefault(); if (!this.ui.tab(e.shiftKey ? -1 : 1)) this.go(0, e.shiftKey ? -1 : 1); } else if (e.code === 'Enter' || (e.code === 'Space' && !typing)) { if (e.repeat) { e.preventDefault(); return; } const a = document.activeElement; if (a && l.contains(a) && a !== l) { if (a.tagName !== 'INPUT') { e.preventDefault(); a.click(); } } else { e.preventDefault(); this.ui.enter(); } }
  }
  focus(n, quiet) { if (!n) return; n.focus({ preventScroll: true }); n.scrollIntoView?.({ block: 'nearest', inline: 'nearest' }); if (!quiet) this.ui.sound('ui_move'); }
  go(dx, dy) {
    const L = this.list(), a = document.activeElement; if (!L.length) return; if (!L.includes(a)) return this.focus(this.ui.first() || L[0]); if (a.tagName === 'INPUT' && a.type === 'range' && dx) { a.value = +a.value + dx * (+a.step || 1) * (a.dataset.jump || 1); a.dispatchEvent(new Event('input', { bubbles: true })); return; } if (dx && a.dataset.turn !== undefined) { a.dispatchEvent(new CustomEvent('turn', { detail: dx })); return; }
    const r = a.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2; let best = null, bs = 1e9; for (const n of L) { if (n === a) continue; const q = n.getBoundingClientRect(), x = q.left + q.width / 2 - cx, y = q.top + q.height / 2 - cy, along = dx ? x * dx : y * dy, side = dx ? Math.max(0, Math.abs(y) - (q.height + r.height) * 0.25) : Math.max(0, Math.abs(x) - (q.width + r.width) * 0.25); if (along < (dx ? r.width : r.height) * 0.28) continue; const s = along + side * 2.6 + (dx ? Math.abs(y) : Math.abs(x)) * 0.12; if (s < bs) { bs = s; best = n; } }
    if (best) { const box = best.closest('.tray,.pick,.yd-r,.list'), on = box && !box.contains(a) && $$(box, '.sel,[aria-pressed=true],[aria-current=true]').find((n) => L.includes(n)); this.focus(on || best); } // coming back to a group means coming back to what is chosen there
  }
  /** Things the controller has no button of its own for. Y wears the ring when nothing on the screen asks for it, held it uses what the creature can do out here; LT changes the creature in a fight; the cross takes a tool, makes a camp or builds while no creature is out. */
  play(dt, tap, held, next, cross) {
    const g = this.g, u = this.ui, h = u.hud, p = g.player; if (u.current || g.building?.active || g.arena?.match || p?.controlled === false || p?.alive === false || g.rings?.busy) { this.yT = -1; return; }
    const hot = !!g.combat?.inFight, send = (a) => setTimeout(() => u.tap(a), 0); if (tap) this.yT = h.asked ? -1 : 0;
    if (this.yT >= 0) { if (!held) { this.yT = -1; send('wear'); } else if ((this.yT += dt) > 0.4 && !hot && g.extras?.powers?.now) { this.yT = -1; g.extras.power?.(); } }
    if (next && hot && h.nx >= 0) send('swap' + (h.nx + 1)); if (cross && !hot && h.n.kit.classList.contains('off')) send(cross);
  }
  pad(dt) { // menus read the gamepad directly because the game's own input sleeps while a menu is open
    const p = navigator.getGamepads?.()[0]; if (!p) return; if (!this.padSeen) this.padSeen = true; const down = (i) => !!p.buttons[i]?.pressed, ax = p.axes[0] || 0, ay = p.axes[1] || 0; if (p.buttons.some((b) => b.pressed) || Math.hypot(ax, ay) > 0.5 || Math.hypot(p.axes[2] || 0, p.axes[3] || 0) > 0.5) this.device('pad'); const l = this.layer, H = this.held, now = (i) => { const d = down(i), was = H[i]; H[i] = d; return d && !was; };
    const A = now(0), B = now(1), LB = now(4), RB = now(5), Y = now(3), LT = now(6), U = now(12), L = now(14), R = now(15); if (!l) { this.play(dt, Y, down(3), LT, U ? 'tool' : L ? 'camp' : R ? 'build' : ''); return; } if (A) { const a = document.activeElement; if (a && l.contains(a) && a !== l) a.click(); else this.ui.enter(); } if (B) this.ui.back(); if (LB) this.ui.tab(-1); if (RB) this.ui.tab(1); if (Y) this.ui.alt?.();
    const dx = (down(15) ? 1 : 0) - (down(14) ? 1 : 0) || (Math.abs(ax) > 0.55 && Math.abs(ax) > Math.abs(ay) ? Math.sign(ax) : 0), dy = (down(13) ? 1 : 0) - (down(12) ? 1 : 0) || (Math.abs(ay) > 0.55 && Math.abs(ay) >= Math.abs(ax) ? Math.sign(ay) : 0); this.stickAt -= dt; if (!dx && !dy) { this.stickAt = 0; this.first = true; } else if (this.stickAt <= 0) { this.go(dx, dx ? 0 : dy); this.stickAt = this.first ? 0.36 : 0.12; this.first = false; } this.ui.stick(p.axes[2] || 0, p.axes[3] || 0, dt, p);
  }
}
export { clamp };
