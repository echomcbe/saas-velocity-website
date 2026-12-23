// Which island is being played. Every island has its own land, people, fires and saved place, and the game is loaded again to change over.
import { STRAY } from './stray/data.js';
// lee: where the sea lies calm behind something (middle, half sizes). sand: beaches (a point on it, half its length, from where to where it runs west to east).
const KEY = 'homeisuphill.isle', KETTLE = { id: 'kettle', main: true, dir: '', size: 3072, lee: [-455, 846, 27, 15], sand: [[-448, 803, 24, -490, -438], [-450, 884, 20, -490, -438]] }, ALL = { kettle: KETTLE, stray: STRAY };
const asked = () => { try { const q = new URLSearchParams(location.search).get('isle'); if (q in ALL) return q; } catch (e) { /* no address here */ } try { const q = localStorage.getItem(KEY); if (q in ALL) return q; } catch (e) { /* nothing kept */ } try { const m = /isle=(\w+)/.exec(window.name); if (m && m[1] in ALL) return m[1]; } catch (e) { /* no window */ } return 'kettle'; };
export const ISLE = ALL[asked()];
// Go to another island: remember which one, and load the game again.
export function sailTo(id) { if (!(id in ALL)) return; try { localStorage.setItem(KEY, id); } catch (e) { /* the window's name will do */ } try { window.name = 'isle=' + id; } catch (e) { /* no window */ } const u = new URL(location.href); if (u.searchParams.has('isle')) { u.searchParams.set('isle', id); location.replace(u.href); } else location.reload(); }
// Something that belongs to the other island: it can be asked anything and never does or shows anything.
export function idle(C, o = {}) { const q = {}; for (let p = C.prototype; p && p !== Object.prototype; p = Object.getPrototypeOf(p)) for (const k of Object.getOwnPropertyNames(p)) if (k !== 'constructor' && !(k in q) && typeof Object.getOwnPropertyDescriptor(p, k).value === 'function') q[k] = () => undefined; return Object.assign(q, o); }
