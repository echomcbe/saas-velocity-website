// The album at the end: pictures of the way up and of the ride down, laid on a table one by one.
import * as T from '../vendor/three.module.js';
import { stand, sit } from './scenes.js';
import { shot, snap, pictures } from './ski-keep.js';
import W from './words-ski.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), $ = id => document.getElementById(id), el = (t, c, s) => { const e = document.createElement(t); if (c) e.className = c; if (s !== undefined) e.textContent = s; return e; };
export const ORDER = ['wake', 'climb0', 'camp', 'climb1', 'climb2', 'top', 'book', 'lip', 'fly', 'deer', 'drop', 'home', 'friends'];
// Pictures of places he has been, taken again now if there is none from the day itself. eye and look are metres from where he is: to his right, up, forward.
const AGAIN = {
  wake: { x: -444.6, z: 861, yaw: 2.2, day: .34, act: 'sit', eye: [1.9, 1.25, 3.4], look: [-.5, .75, -.6], fov: 46 },
  climb0: { x: -149.6, z: 1166.6, yaw: Math.PI, day: .42, act: 'reach', eye: [1.7, .7, -2.7], look: [-.15, 2.1, 1.5], fov: 56 },
  camp: { fire: 'ferncamp', day: 1.35, act: 'sit', eye: [2.2, 1.3, 3.6], look: [-.4, .8, .3], fov: 48 },
  climb1: { x: -39.6, z: 211, yaw: Math.PI, day: .72, act: 'reach', eye: [-2.6, .6, -3.4], look: [.3, 3, 2], fov: 62 },
  climb2: { x: 139.4, z: -94, yaw: Math.PI, day: .98, snow: 1, act: 'reach', eye: [2.6, .8, -4.2], look: [-.4, 3.6, 2], fov: 62 },
  top: { x: 127.2, z: -108.5, yaw: Math.atan2(-1, .5), day: 1.16, snow: 1, act: 'stand', lamp: 1, eye: [1.5, 1.95, -3.6], look: [-.5, 1.3, 3], fov: 52 }
};
export class Album {
  constructor(g) { this.gm = g; this.x = g.x; this.now = {}; }
  clear() { this.now = {}; }
  // Keep the next picture on the screen as id. better: only if it beats the one we have.
  take(id, better = 1) { const q = this.now[id]; if (q && q.k >= better) return; this.now[id] = { k: better }; snap(c => { this.now[id] = { k: better, c }; }); }
  has(id) { return !!(this.now[id] && this.now[id].c); }
  // ---- the ones from before: from the day itself, or staged again behind the paper
  async old(list, on0, alive) {
    const kept = pictures(), x = this.x, need = []; for (const id of list) { if (kept[id]) { const i = new Image(); i.src = kept[id]; try { await i.decode(); const c = el('canvas'); c.width = c.height = 440; c.getContext('2d').drawImage(i, 0, 0, 440, 440); this.now[id] = { c }; continue; } catch (e) { /* take it again */ } } if (id === 'book') { this.now.book = { c: this.page() }; continue; } if (AGAIN[id]) need.push(id); }
    if (!need.length || !alive()) return; const s = { on: { ...x.save.on } }; if (on0) x.wear.put(on0); for (const id of need) { if (!alive()) break; try { this.stage(id, AGAIN[id]); } catch (e) { console.warn('album', id, e); } await new Promise(r => setTimeout(r, 40)); } if (on0) x.wear.put(s.on); if (alive()) this.back();
  }
  stage(id, q) {
    const x = this.x, g = this.gm, land = x.world.land, h = x.hero, e = x.eye; g.stage(false); x.winter(!!q.snow); x.U.uSnow.value = q.snow ? -60 : 330; x.day = q.day; x.flakes(q.snow ? .3 : 0); let px = q.x, pz = q.z, yaw = q.yaw, up = 0; if (q.fire) { const s = x.village.spots[q.fire], a = s && s.seats && s.seats[1]; if (!a) return; px = a.x; pz = a.z; yaw = Math.atan2(s.x - a.x, s.z - a.z); up = a.h; }
    const f = V(Math.sin(yaw), 0, Math.cos(yaw)), r = V(-f.z, 0, f.x), P = V(px, land.at(px, pz) + up, pz), G = (a, b) => land.at(a, b), to = ([a, b, c]) => P.clone().addScaledVector(r, a).addScaledVector(f, c).add(V(0, b, 0)); h.root.visible = true; x.seat0.copy(P); x.pose = 'base'; e.p.copy(to(q.eye)); e.p.y = Math.max(e.p.y, land.at(e.p.x, e.p.z) + .45); e.t.copy(to(q.look)); e.fov = q.fov; if (q.lamp) x.lamp = 1;
    const act = () => { if (q.act === 'sit') sit(h, P, yaw, 3, G, false, { look: f.clone().addScaledVector(r, .3).add(V(0, .12, 0)) }); else stand(h, P, yaw, 3, G, 0, { look: q.act === 'reach' ? f.clone().add(V(0, 1.15, 0)).normalize() : f.clone().add(V(0, .02, 0)), hands: q.act === 'reach' ? H => { for (const i of [0, 1]) { const s = i ? 1 : -1; H[i].p.copy(P).addScaledVector(r, s * .24).addScaledVector(f, .36).add(V(0, i ? 1.86 : 1.5, 0)); H[i].dir = V(0, 1, 0).addScaledVector(f, .25).normalize(); H[i].palm = f.clone(); H[i].pole = r.clone().multiplyScalar(s).add(V(0, -.6, 0)); H[i].curl = .5; } } : null }); h.root.updateMatrixWorld(true); x.wear.update(.016, { wind: .1, yaw: 1 }); };
    act(); x.draw(); act(); x.draw(); this.now[id] = { c: shot(x.r) }; x.pose = null; if (q.lamp) x.lamp = 0;
  }
  back() { const x = this.x; x.pose = null; x.lamp = 0; x.winter(true); x.U.uSnow.value = -60; }
  // The page in the summit book.
  page() { const c = el('canvas'), g = c.getContext('2d'); c.width = c.height = 440; g.fillStyle = '#6b4a30'; g.fillRect(0, 0, 440, 440); g.save(); g.translate(220, 225); g.rotate(-.05); g.fillStyle = '#e9dcc0'; g.fillRect(-186, -206, 372, 430); g.fillStyle = 'rgba(90,60,30,.10)'; for (let i = 0; i < 40; i++) g.fillRect(-186 + (i * 97) % 372, -206 + (i * 61) % 430, 22, 1); g.strokeStyle = 'rgba(80,90,130,.25)'; for (let y = -150; y < 215; y += 34) { g.beginPath(); g.moveTo(-170, y + 9); g.lineTo(170, y + 9); g.stroke(); } g.fillStyle = '#26252a'; g.font = '600 19px Figtree, sans-serif'; g.textBaseline = 'alphabetic'; W.book.mum.forEach((t, i) => { [...t.toUpperCase()].reduce((x, l, j) => { g.save(); g.translate(x, -146 + i * 34 + ((j * 7) % 3) * .7); g.rotate(((j * 5) % 7 - 3) * .012); g.fillText(l, 0, 0); g.restore(); return x + g.measureText(l).width + 1.4; }, -166); }); g.fillStyle = '#1d3a5c'; g.font = '30px Hand, cursive'; W.book.me.forEach((t, i) => g.fillText(t, -162, 58 + i * 43)); g.restore(); return c; }
  // ---- on the table. pics: ids in order. Resolves when the last one lies there.
  list() { return ORDER.filter(id => this.has(id)); }
  open(box) { this.box = box; if (!this.fits) { this.fits = 1; addEventListener('resize', () => (this.figs || []).forEach((f, k) => this.lay(f, k, this.total || 13))); } box.replaceChildren(el('h2', '', W.album.title)); box.className = 'on'; this.figs = []; this.i = -1; }
  size() { const w = innerWidth, h = innerHeight, tall = w / h < .8, n = Math.max(6, this.total || 13), cols = tall ? 3 : w / h > 1.9 ? 7 : 5, rows = Math.ceil(n / cols), big = Math.min(w * .8, h * .6, 460); return { w, h, cols, rows, big, n }; }
  lay(f, k, n) { const { w, h, cols, big } = this.size(), rows = Math.ceil(n / cols), top = Math.min(96, h * .15), cw = (w - 24) / cols, ch = (h - top - 74) / rows, last = n - (rows - 1) * cols, row = Math.floor(k / cols), col = k % cols, inRow = row === rows - 1 ? last : cols, s = Math.min(cw * .9, ch * .84) / (big * 1.16), x = (col - (inRow - 1) / 2) * cw, y = top + (row + .5) * ch - h / 2; f.style.setProperty('--x', x.toFixed(1) + 'px'); f.style.setProperty('--y', y.toFixed(1) + 'px'); f.style.setProperty('--s', s.toFixed(3)); f.style.setProperty('--r', (((k * 37) % 11) - 5) * .9 + 'deg'); f.style.setProperty('--big', big + 'px'); }
  // Puts the next picture down; the one before slides to its place.
  next(id, n) { this.total = n; if (this.cur) this.cur.className = 'laid'; const q = this.now[id], f = el('figure', 'new'), c = el('canvas'); c.width = c.height = 440; c.getContext('2d').drawImage(q.c, 0, 0, 440, 440); f.append(c, el('figcaption', '', W.album[id])); this.box.append(f); this.lay(f, this.figs.length, n); this.figs.push(f); void f.offsetWidth; f.className = 'now'; this.cur = f; }
  spread() { if (this.cur) this.cur.className = 'laid'; this.cur = null; this.box.classList.add('all'); }
  // All of them on one sheet, to save.
  sheet() { const ids = this.list(), cols = 4, rows = Math.ceil(ids.length / cols), S = 380, c = el('canvas'), g = c.getContext('2d'); c.width = cols * S + 60; c.height = rows * (S + 62) + 150; g.fillStyle = '#efe5d0'; g.fillRect(0, 0, c.width, c.height); g.fillStyle = '#33271d'; g.textAlign = 'center'; g.font = '66px Hand, cursive'; g.fillText(W.album.title, c.width / 2, 88); ids.forEach((id, i) => { const row = Math.floor(i / cols), left = row === rows - 1 ? (c.width - (ids.length - row * cols) * S) / 2 : 30, x = left + (i % cols) * S + S / 2, y = 130 + row * (S + 62) + S / 2; g.save(); g.translate(x, y); g.rotate((((i * 37) % 11) - 5) * .006); g.fillStyle = '#fffdf6'; g.shadowColor = 'rgba(60,40,20,.35)'; g.shadowBlur = 14; g.fillRect(-S * .45, -S * .45, S * .9, S * 1.0); g.shadowBlur = 0; g.drawImage(this.now[id].c, -S * .42, -S * .42, S * .84, S * .84); g.fillStyle = '#33271d'; let z = 25; do { g.font = z + 'px Hand, cursive'; z--; } while (g.measureText(W.album[id]).width > S * .86 && z > 12); g.fillText(W.album[id], 0, S * .505); g.restore(); }); return c; }
}
