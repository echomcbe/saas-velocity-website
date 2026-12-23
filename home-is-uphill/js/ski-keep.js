// What you keep after the run: the knitted jumper, a lantern on the pack that stays lit, a stamp on the map, and the best run.
// Also the camera that takes pictures of the way up, for the album at the end.
import * as T from '../vendor/three.module.js';
import { WARDROBE } from './wardrobe.js';
import { handLamp } from './ski-folk.js';
import W from './words-ski.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), KEY = 'homeisuphill.album';
export const JUMPER = 'harbour';
export const clock = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
// ---------- pictures: a square out of the middle of what is on the screen
const wants = [];
export const shot = (r, size = 440, down = 0) => { const c = document.createElement('canvas'), a = r.domElement, s = Math.min(a.width, a.height); c.width = c.height = size; c.getContext('2d').drawImage(a, (a.width - s) / 2, (a.height - s) / 2 + down * (a.height - s) / 2, s, s, 0, 0, size, size); return c; };
// Takes a picture as soon as the next one has been drawn. f gets it.
export const snap = (f, size) => wants.push([f, size]);
export function pictures() { try { const q = JSON.parse(localStorage.getItem(KEY)); return q && typeof q === 'object' ? q : {}; } catch (e) { return {}; } }
export function keepPicture(id) { snap(c => { try { const q = pictures(); q[id] = c.toDataURL('image/webp', .8); localStorage.setItem(KEY, JSON.stringify(q)); } catch (e) { /* no room: the album manages without it */ } }, 400); }
// ---------- the stamp Eskil cut from a cork
export function stamp(g, x, y, R, a = -.22) {
  const c = document.createElement('canvas'), n = c.width = c.height = Math.ceil(R * 2.2), q = c.getContext('2d'); q.translate(n / 2, n / 2); q.strokeStyle = q.fillStyle = '#a3331d'; q.lineCap = q.lineJoin = 'round'; q.lineWidth = R * .055; q.beginPath(); q.arc(0, 0, R * .97, 0, 7); q.stroke(); q.lineWidth = R * .025; q.beginPath(); q.arc(0, 0, R * .66, 0, 7); q.stroke();
  q.font = `600 ${R * .215}px Figtree, sans-serif`; q.textAlign = 'center'; q.textBaseline = 'middle'; const ring = (t, a0, a1, flip) => [...t].forEach((l, i) => { const k = a0 + (a1 - a0) * (i + .5) / t.length; q.save(); q.rotate(k); q.translate(0, flip ? R * .815 : -R * .815); if (flip) q.rotate(0); q.fillText(l, 0, 0); q.restore(); }); ring('I GOT UP', -1.05, 1.05); ring('I GOT DOWN', 1.22, -1.22, 1); for (const s of [-1, 1]) { q.beginPath(); q.arc(s * R * .815, R * .02, R * .035, 0, 7); q.fill(); }
  q.beginPath(); q.moveTo(-R * .5, R * .3); q.lineTo(-R * .2, -R * .16); q.lineTo(-R * .08, -R * .02); q.lineTo(R * .1, -R * .46); q.lineTo(R * .5, R * .3); q.closePath(); q.lineWidth = R * .05; q.stroke(); q.lineWidth = R * .035; q.setLineDash([0, R * .085]); q.beginPath(); q.moveTo(R * .1, -R * .34); q.bezierCurveTo(R * .34, -R * .1, -R * .24, -R * .02, 0, R * .1); q.bezierCurveTo(R * .22, R * .2, -R * .1, R * .22, -R * .2, R * .26); q.lineWidth = R * .055; q.stroke(); q.setLineDash([]);
  q.globalCompositeOperation = 'destination-out'; let s = 11; const r = () => (s = s * 16807 % 2147483647) / 2147483647; for (let i = 0; i < 150; i++) { q.globalAlpha = .25 + r() * .6; q.beginPath(); q.arc((r() - .5) * n, (r() - .5) * n, r() * R * .035, 0, 7); q.fill(); } g.save(); g.translate(x, y); g.rotate(a); g.globalAlpha = .84; g.globalCompositeOperation = 'multiply'; g.drawImage(c, -n / 2, -n / 2); g.restore();
}
// ---------- the lantern on the pack
class PackLamp {
  constructor(x) {
    this.x = x; const mat = new T.MeshStandardMaterial({ vertexColors: true, roughness: .55, metalness: .4 }), c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), k = g.createRadialGradient(32, 32, 0, 32, 32, 32); k.addColorStop(0, 'rgba(255,235,200,1)'); k.addColorStop(.18, 'rgba(255,190,110,.55)'); k.addColorStop(.5, 'rgba(255,150,60,.14)'); k.addColorStop(1, 'rgba(255,140,40,0)'); g.fillStyle = k; g.fillRect(0, 0, 64, 64);
    this.g = new T.Group(); this.sw = new T.Group(); this.body = new T.Mesh(handLamp(), mat); this.body.castShadow = true; this.glass = new T.Mesh(new T.BoxGeometry(.095, .19, .095), new T.MeshBasicMaterial({ color: new T.Color(4.6, 2.3, .8) })); this.glass.position.y = -.275; this.halo = new T.Sprite(new T.SpriteMaterial({ map: new T.CanvasTexture(c), blending: T.AdditiveBlending, depthWrite: false, transparent: true, color: new T.Color(2.4, 1.6, 1) })); this.halo.position.y = -.275; this.halo.renderOrder = 14; this.sw.add(this.body, this.glass, this.halo); this.sw.scale.setScalar(.78); this.g.add(this.sw); this.at = V(0, -999, 0); this.on = 0; this.off = false; this.a = 0; this.b = 0; this.last = V();
  }
  has() { return this.x.save.own.includes(JUMPER) && !this.off; }
  // Hung again every time the clothes change, because the body may be a new one.
  hang() { const w = this.x.wear, N = w && w.h && w.h.bind.neck.p; if (!N || !w.h.parts.pack) return; if (this.hook) this.hook.removeFromParent(); this.hook = null; if (!this.has() || !w.h.parts.pack.visible) { this.dark(); return; } const b = w.h.parts.pack.geometry; if (!b.boundingBox) b.computeBoundingBox(); const q = b.boundingBox; this.g.position.set(q.max.x * .93, N.y - .035, q.min.z * .62 + N.z * .2); this.hook = w.bone('Spine', this.g); this.on = 1; }
  dark() { this.on = 0; const L = this.x.village && this.x.village.lamps, i = L ? L.indexOf(this.at) : -1; if (i >= 0) L.splice(i, 1); }
  update(dt) {
    const w = this.x.wear, v = this.x.village; if (!this.on || !this.hook || !v) return; const seen = w.h.root.visible && w.h.root.parent && !this.x.inside; if (!seen) { const i = v.lamps.indexOf(this.at); if (i >= 0) v.lamps.splice(i, 1); return; } if (!v.lamps.includes(this.at)) v.lamps.push(this.at);
    this.glass.getWorldPosition(this.at); const h = this.at, vx = h.x - this.last.x, vz = h.z - this.last.z; this.last.copy(h); const k = Math.min(1, Math.hypot(vx, vz) / Math.max(.001, dt) / 9); this.a += dt * (2.2 + k * 5); this.b += (k - this.b) * Math.min(1, dt * 4); this.sw.rotation.set(Math.sin(this.a) * (.04 + this.b * .16), 0, Math.cos(this.a * .8) * (.03 + this.b * .12)); const n = Math.min(1, Math.max(0, (this.x.day - .75) / .8)); this.halo.scale.setScalar(.55 + n * .75); this.halo.material.opacity = .3 + .7 * n;
  }
}
// ---------- put together once, when the game has been loaded
export function keepsakes(x) {
  if (x.kept) return; x.kept = 1; const w = x.wear, P = x.post, f = P.render, lamp = x.packLamp = new PackLamp(x); P.render = (s, c, o) => { const q = f.call(P, s, c, o); if (wants.length) for (const [g, n] of wants.splice(0)) g(shot(x.r, n)); return q; };
  const put = w.put; w.put = on => { put.call(w, on); lamp.hang(); }; const up = w.update; w.update = (dt, o) => { up.call(w, dt, o); lamp.update(dt); }; lamp.hang();
  const t = x.trek, map = t.map; t.map = on => { map.call(t, on); if (on && t.mapOn && x.save.done) { const c = document.getElementById('mapc'); stamp(c.getContext('2d'), c.width * .815, c.height * .12, 84); } };
}
// The jumper goes into the cupboard. Its pattern is in js/wear.js: a mountain, a string of lanterns and thirty-one goats.
if (!WARDROBE[JUMPER]) console.warn('no jumper');
// ---------- the best run, and where to ski from: for the camp screen
export function bestText(save) { return save.lanterns ? save.lanterns + ' of 43 lanterns' + (save.bestRun ? ' in ' + clock(save.bestRun) : '') : ''; }
export function skiGroup(x, go) { const g = document.createElement('div'), h = document.createElement('h3'), p = document.createElement('p'); g.className = 'group'; h.textContent = W.keep.down; p.textContent = x.save.lanterns ? W.keep.best + ': ' + bestText(x.save) + '.' : W.keep.where; g.append(h, p, skiMenu(x, go)); return g; }
export function skiMenu(x, go) {
  const e = document.createElement('div'); e.className = 'skifrom'; for (const s of ['top', 'hut', 'high', 'wall', 'fern', 'tea']) { const b = document.createElement('button'); b.textContent = W.starts[s]; b.onclick = () => go(s); e.append(b); } return e;
}
