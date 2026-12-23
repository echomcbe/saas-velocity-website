// One control for each hand: two thumbs on a phone, W A S D and the arrow keys on a computer, or the two sticks of a gamepad.
const KEYS = [[['w', 0, 1], ['s', 0, -1], ['a', -1, 0], ['d', 1, 0]], [['ArrowUp', 0, 1], ['ArrowDown', 0, -1], ['ArrowLeft', -1, 0], ['ArrowRight', 1, 0]]];
export class Hands {
  constructor(held, wake) {
    this.held = held; this.st = [null, null]; this.els = ['lh', 'rh'].map(id => document.getElementById(id)); this.els.forEach((el, i) => {
      const put = e => { const s = this.st[i]; if (!s) return; let x = e.clientX - s.x, y = s.y - e.clientY; const l = Math.hypot(x, y), R = 46; if (l > R) { x *= R / l; y *= R / l; } s.v = [x / R, y / R]; el.firstElementChild.style.transform = `translate(${x}px, ${-y}px)`; };
      const end = e => { if (this.st[i] && this.st[i].id === e.pointerId) { this.st[i] = null; el.firstElementChild.style.transform = 'none'; el.classList.remove('on'); } };
      el.addEventListener('pointerdown', e => { e.preventDefault(); wake(); try { el.setPointerCapture(e.pointerId); } catch (x) { /* fine */ } const b = el.getBoundingClientRect(); this.st[i] = { id: e.pointerId, x: b.left + b.width / 2, y: b.top + b.height / 2, v: [0, 0] }; el.classList.add('on'); put(e); });
      el.addEventListener('pointermove', e => { if (this.st[i] && this.st[i].id === e.pointerId) put(e); }); el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end); el.addEventListener('lostpointercapture', end); });
  }
  drop() { this.st = [null, null]; for (const el of this.els) { el.firstElementChild.style.transform = 'none'; el.classList.remove('on'); } }
  // What each hand is asked to do: { x, y, kind } with y up, or null when it is left alone.
  read(pad) { return [0, 1].map(i => { if (this.st[i]) return { x: this.st[i].v[0], y: this.st[i].v[1], kind: 'stick' }; let x = 0, y = 0; for (const [k, a, b] of KEYS[i]) if (this.held.has(k)) { x += a; y += b; } if (x || y) { const l = Math.hypot(x, y); return { x: x / l, y: y / l, kind: 'key' }; } if (pad) { const [a, b] = pad.sticks[i]; if (Math.hypot(a, b) > .25) return { x: a, y: -b, kind: 'stick' }; } return null; }); }
}
// A gamepad, if there is one. go: buttons that were pressed since the last look.
const was = []; const B = { a: 0, b: 1, x: 2, y: 3, lb: 4, rb: 5, back: 8, start: 9, up: 12, down: 13 };
export function gamepad() { let g = null; try { for (const q of navigator.getGamepads ? navigator.getGamepads() : []) if (q && q.connected && q.axes.length > 3) { g = q; break; } } catch (e) { return null; } if (!g) return null; const go = {}, down = {}; for (const k in B) { const d = !!(g.buttons[B[k]] && g.buttons[B[k]].pressed); go[k] = d && !was[B[k]]; down[k] = d; was[B[k]] = d; } const dz = v => Math.abs(v) < .14 ? 0 : v; return { sticks: [[dz(g.axes[0]), dz(g.axes[1])], [dz(g.axes[2]), dz(g.axes[3])]], go, down, lt: g.buttons[6] ? g.buttons[6].value : 0, rt: g.buttons[7] ? g.buttons[7].value : 0 }; }
