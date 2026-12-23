// Small shared services: events, input, saving, settings.
export class Bus {
  constructor() { this.m = new Map(); }
  on(name, fn) { if (!this.m.has(name)) this.m.set(name, new Set()); this.m.get(name).add(fn); return () => this.m.get(name)?.delete(fn); }
  emit(name, data) { for (const fn of this.m.get(name) || []) { try { fn(data); } catch (e) { report(e, 'event ' + name); } } for (const fn of this.m.get('*') || []) fn(name, data); }
}

export const errors = (window.__errors = []);
export function report(e, where = '') { const t = `${where}: ${e?.stack || e}`; if (errors.length < 60) errors.push(t); console.error(t); }
addEventListener('error', (e) => report(e.error || e.message, 'window'));
addEventListener('unhandledrejection', (e) => report(e.reason, 'promise'));

// Every action the game knows. Keyboard, mouse, gamepad and touch all end up here.
export const KEYS = {
  forward: ['KeyW', 'ArrowUp'], back: ['KeyS', 'ArrowDown'], left: ['KeyA', 'ArrowLeft'], right: ['KeyD', 'ArrowRight'],
  jump: ['Space'], sprint: ['ShiftLeft', 'ShiftRight'], dodge: ['KeyC', 'ControlLeft'], attack: ['Mouse0'], guard: ['Mouse2'],
  ability1: ['Digit1'], ability2: ['Digit2'], ability3: ['Digit3'], ability4: ['Digit4'],
  throw: ['KeyQ'], wear: ['KeyR'], nextRing: ['Tab'], transform: ['KeyT'], lock: ['KeyF', 'Mouse1'], interact: ['KeyE'],
  map: ['KeyM'], bag: ['KeyI'], quests: ['KeyJ'], dex: ['KeyK'], care: ['KeyH'], menu: ['Escape'],
  build: ['KeyB'], tool: ['KeyX'], camp: ['KeyG'], swap1: ['Digit5'], swap2: ['Digit6'], swap3: ['Digit7'],
};
const PAD = { 0: 'jump', 1: 'dodge', 2: 'attack', 3: 'interact', 4: 'throw', 5: 'guard', 6: 'nextRing', 7: 'ability1', 8: 'map', 9: 'menu', 10: 'sprint', 11: 'lock', 12: 'ability2', 13: 'transform', 14: 'ability3', 15: 'ability4' };

export class Input {
  constructor(el) {
    this.el = el; this.down = new Set(); this.pressed = new Set(); this.released = new Set(); this.look = { x: 0, y: 0 }; this.move = { x: 0, y: 0 }; this.wheel = 0; this.enabled = true; this.touch = matchMedia('(pointer: coarse)').matches; this.stick = { x: 0, y: 0 }; this.pad = new Set(); this.sensitivity = 1;
    this.by = {}; for (const [a, l] of Object.entries(KEYS)) for (const k of l) (this.by[k] ||= []).push(a);
    addEventListener('keydown', (e) => { if (e.target.tagName === 'INPUT') return; if (this.by[e.code]) e.preventDefault(); if (!e.repeat) this.press(e.code); });
    addEventListener('keyup', (e) => this.release(e.code)); addEventListener('blur', () => { for (const a of [...this.down]) this.setAction(a, false); });
    el.addEventListener('mousedown', (e) => { if (!this.touch && this.enabled && document.pointerLockElement !== el) { el.requestPointerLock?.()?.catch?.(() => {}); } this.press('Mouse' + e.button); });
    addEventListener('mouseup', (e) => this.release('Mouse' + e.button)); el.addEventListener('contextmenu', (e) => e.preventDefault());
    addEventListener('mousemove', (e) => { if (document.pointerLockElement === el) { this.look.x += e.movementX; this.look.y += e.movementY; } }); addEventListener('wheel', (e) => { this.wheel += Math.sign(e.deltaY); }, { passive: true });
  }
  press(code) { for (const a of this.by[code] || []) this.setAction(a, true); }
  release(code) { for (const a of this.by[code] || []) this.setAction(a, false); }
  setAction(a, on) { if (on && !this.down.has(a)) { this.down.add(a); this.pressed.add(a); } else if (!on && this.down.has(a)) { this.down.delete(a); this.released.add(a); } }
  is(a) { return this.enabled && this.down.has(a); }
  hit(a) { return this.enabled && this.pressed.has(a); }        // true only in the frame it went down
  hitAny(a) { return this.pressed.has(a); }                       // also while menus are open
  up(a) { return this.enabled && this.released.has(a); }
  unlock() { document.exitPointerLock?.(); }
  begin() { // called once per frame before the systems
    const m = this.move; m.x = (this.down.has('right') ? 1 : 0) - (this.down.has('left') ? 1 : 0) + this.stick.x; m.y = (this.down.has('forward') ? 1 : 0) - (this.down.has('back') ? 1 : 0) + this.stick.y;
    const p = navigator.getGamepads?.()[0]; if (p) { const d = (v) => (Math.abs(v) < 0.16 ? 0 : v); m.x += d(p.axes[0]); m.y -= d(p.axes[1]); this.look.x += d(p.axes[2]) * 17; this.look.y += d(p.axes[3]) * 12; p.buttons.forEach((b, i) => { const a = PAD[i]; if (!a) return; if (b.pressed && !this.pad.has(i)) { this.pad.add(i); this.setAction(a, true); } else if (!b.pressed && this.pad.has(i)) { this.pad.delete(i); this.setAction(a, false); } }); }
    const l = Math.hypot(m.x, m.y); if (l > 1) { m.x /= l; m.y /= l; } if (!this.enabled) { m.x = m.y = 0; this.look.x = this.look.y = 0; }
  }
  end() { this.pressed.clear(); this.released.clear(); this.look.x = this.look.y = 0; this.wheel = 0; }
}

// Systems register a slice: save.slice('rings', () => state, (state) => restore)
export class Save {
  constructor(slot = 'ringbound-1') { this.slot = slot; this.slices = {}; this.data = {}; try { this.data = JSON.parse(localStorage.getItem(slot) || '{}'); } catch (e) { this.data = {}; } }
  get exists() { return !!this.data.when; }
  slice(name, get, set) { this.slices[name] = get; if (this.data[name] !== undefined && set) { try { set(this.data[name]); } catch (e) { report(e, 'load ' + name); } } }
  write() { for (const [k, f] of Object.entries(this.slices)) { try { this.data[k] = f(); } catch (e) { report(e, 'save ' + k); } } this.data.when = Date.now(); this.data.version = 1; try { localStorage.setItem(this.slot, JSON.stringify(this.data)); return true; } catch (e) { return false; } }
  wipe() { this.data = {}; this.slices = {}; try { localStorage.removeItem(this.slot); } catch (e) { /* blocked */ } }
}

export class Settings {
  constructor() { this.v = { quality: 'auto', volume: 0.8, music: 0.6, sensitivity: 1, invertY: false, shake: 1, textSize: 1, subtitles: true, reducedMotion: matchMedia('(prefers-reduced-motion: reduce)').matches }; try { Object.assign(this.v, JSON.parse(localStorage.getItem('ringbound-settings') || '{}')); } catch (e) { /* default */ } }
  set(k, x) { this.v[k] = x; try { localStorage.setItem('ringbound-settings', JSON.stringify(this.v)); } catch (e) { /* blocked */ } }
}

export async function loadJSON(path) { const r = await fetch(path); if (!r.ok) throw new Error(`${path} ${r.status}`); return r.json(); }
