// Scenes: people talk, the camera finds them, and the words stand underneath. Tap to go on.
import * as T from '../../vendor/three.module.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), $ = id => document.getElementById(id), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const NAMES = { hesper: 'Hesper', corwin: 'Corwin', pell: 'Pell', marta: 'Marta', aren: 'Aren' };
const el = (t, id, c) => { const e = document.createElement(t); if (id) e.id = id; if (c) e.className = c; return e; };
// What is written on a slate, and what the writer does meanwhile.
export function chalk(l) { const f = document.createDocumentFragment(), s = el('span', '', 'slate'), a = el('span', '', 'act'); s.textContent = l.slate; f.append(s); if (l.act) { a.textContent = l.act; f.append(a); } return f; }
// One list of lines from the script: {think: [...]} and {who, text}. slates: who writes instead of speaking.
export const lines = list => list.flatMap(l => typeof l === 'string' ? [{ text: l }] : l.think ? l.think.map(text => ({ text })) : l.slate ? [{ who: 'corwin', slate: l.slate, act: l.act }] : l.who === 'corwin' && !l.spoken ? [{ who: 'corwin', slate: l.text, act: l.act || '' }] : [{ who: l.who === 'none' ? '' : l.who, text: l.text, loud: l.spoken }]);
export class Scenes {
  constructor(J) {
    this.J = J; this.g = J.g; this.on = null; if (!$('tale')) { const s = el('section', 'tale', 'screen'), go = el('button', 'talego'), who = el('span', 'talewho'), say = el('span', 'talesay'), pick = el('div', 'talepick'), skip = el('button', 'taleskip', 'ghost'); go.type = 'button'; go.setAttribute('aria-live', 'polite'); skip.textContent = 'Skip'; go.append(who, say); s.append(skip, go, pick); document.body.append(s); }
    $('talego').onclick = () => { this.g.snd.wake(); this.next(); }; $('taleskip').onclick = () => { this.g.snd.wake(); this.skip(); };
    const tap = e => { if (this.on && !this.on.pick && e.target === $('view')) { this.g.snd.wake(); this.next(); } }; $('view').addEventListener('pointerup', tap);
    addEventListener('keydown', e => { if (!this.on || e.repeat || this.g.held) return; if (['Enter', ' ', 'e'].includes(e.key) && !this.on.pick && !(e.target.closest && e.target.closest('button'))) { e.preventDefault(); this.next(); } });
  }
  next() { const o = this.on; if (o && o.go && (o.lt > .28 || o.fast)) { this.g.snd.fx('tap'); const f = o.go; o.go = null; f(); } }
  skip() { const o = this.on; if (!o || o.pick) return; o.fast = true; if (o.go) { const f = o.go; o.go = null; f(); } }
  // cast: who stands where, {id: {face(): point, yaw}}. cam(line, index): your own camera for a line, [from, to, look from, look to, lens].
  async play(list, { cast = {}, cam = null, keep = false, wide = 0, hold = 0, side } = {}) {
    const g = this.g, J = this.J, L = lines(list); if (!this.on) { J.w.auto = null; J.w.v = 0; J.still2(); g.tell(''); } const o = this.on = { cast, cam, wide, side: side || (this.on && this.on.side) || 1, lt: 0, t: 0, i: -1, fast: false, last: '', n: 0 }; g.mode('rest'); g.show('tale'); $('tale').classList.remove('pick'); $('talepick').replaceChildren(); $('taleskip').hidden = L.length < 3;
    for (let i = 0; i < L.length; i++) { if (this.on !== o) return false; if (o.fast) break; const l = L[i]; o.line = l; o.i = i; o.lt = 0; o.s = 1.5 + (l.text || l.slate + (l.act || '')).length * .062 + (l.slate ? .8 : 0) + (i === L.length - 1 ? hold : 0); this.frame(o, l); this.words(l); await new Promise(ok => { o.go = ok; }); }
    if (this.on !== o) return false; if (!keep) this.end(); return true;
  }
  words(l) { const s = $('talesay'), w = $('talewho'); s.classList.add('off'); this.g.wait(.12).then(() => { if (!this.on || this.on.line !== l) return; w.textContent = l.who ? NAMES[l.who] || l.who : ''; if (l.slate) s.replaceChildren(chalk(l)); else s.textContent = l.text; s.classList.toggle('think', !l.who); s.classList.remove('off'); this.g.snd.fx(l.slate ? 'stick' : l.who && l.who !== 'aren' ? 'talk' : l.who ? 'talk' : 'page', l.who === 'hesper' ? 2 : l.who === 'pell' || l.who === 'marta' ? 1 : 1); }); }
  // Pick one: buttons under the scene. Answers with the number of the one you pick.
  choose(list) { const o = this.on; if (!o) return Promise.resolve(0); o.pick = 1; $('tale').classList.add('pick'); $('taleskip').hidden = true; return new Promise(ok => { $('talepick').replaceChildren(...list.map((t, i) => { const b = el('button', '', i ? '' : 'big'); b.textContent = t; b.onclick = () => { this.g.snd.fx('tap'); o.pick = 0; $('tale').classList.remove('pick'); $('talepick').replaceChildren(); ok(i); }; return b; })); $('talesay').textContent = ''; $('talewho').textContent = ''; const f = $('talepick').firstElementChild; if (f) f.focus({ preventScroll: true }); }); }
  end() { this.on = null; const g = this.g; $('talesay').textContent = $('talewho').textContent = ''; this.J.cam.snap(this.J.w); g.mode('walk'); g.show('walk'); this.J.hud(true); }
  stop() { if (!this.on) return; const o = this.on; this.on = null; if (o.go) o.go(); }
  // Where the camera goes for this line: close on whoever speaks, over a shoulder, or wide on everybody. It never crosses the line between the two.
  frame(o, l) {
    const me = o.cast.aren, tall = this.g.W / this.g.H < .8, others = Object.keys(o.cast).filter(k => k !== 'aren'), who = l.who && o.cast[l.who] ? l.who : '', X = who ? o.cast[who] : null, Y = who === 'aren' || !who ? o.cast[o.last && o.last !== 'aren' && o.cast[o.last] ? o.last : others[0]] : me; o.n = who && who === o.last ? o.n + 1 : 0; if (who) o.last = who;
    if (o.cam) { const c = o.cam(l, o.i, o); if (c) { o.shot = { a: c[0], b: c[1] || c[0], p: c[2], q: c[3] || c[2], fov: c[4] || 40, fix: 1 }; return; } } if (!me) return;
    if (!who) { const A = me.face(), B = Y ? Y.face() : A.clone().add(V(Math.sin(me.yaw), 0, Math.cos(me.yaw)).multiplyScalar(2)), d = B.clone().sub(A).setY(0), n = Math.max(1.2, d.length()); d.normalize(); const r = V(-d.z, 0, d.x).multiplyScalar(o.side), m = A.clone().lerp(B, .5), k = (n * .9 + 2.3 + o.wide) * (tall ? 1.5 : 1); o.shot = { a: m.clone().addScaledVector(r, k).addScaledVector(d, -.7).add(V(0, .55, 0)), b: m.clone().addScaledVector(r, k * .92).addScaledVector(d, .5).add(V(0, .4, 0)), p: m.clone().add(V(0, -.35, 0)), q: m.clone().add(V(0, -.3, 0)), fov: 38 }; return; }
    const F = () => X.face(), G = Y ? Y.face() : F().add(V(Math.sin(X.yaw), 0, Math.cos(X.yaw)).multiplyScalar(2)), d = G.clone().sub(F()).setY(0).normalize(), r = V(-d.z, 0, d.x).multiplyScalar(o.side * (who === 'aren' ? 1 : -1) * -1), f = F(), dist = G.distanceTo(f), over = o.n % 2 === 1 && dist < 6; const down = V(0, tall ? -.16 : -.08, 0);
    o.shot = over ? { a: G.clone().addScaledVector(d, .85).addScaledVector(r, .62).add(V(0, .12, 0)), b: G.clone().addScaledVector(d, .75).addScaledVector(r, .5).add(V(0, .1, 0)), p: f.clone().add(down), q: f.clone().add(down), fov: tall ? 42 : 33, of: X } : { a: f.clone().addScaledVector(d, tall ? 1.75 : 1.5).addScaledVector(r, .82).add(V(0, .05, 0)), b: f.clone().addScaledVector(d, tall ? 1.6 : 1.34).addScaledVector(r, .74).add(V(0, .03, 0)), p: f.clone().add(down), q: f.clone().add(down), fov: tall ? 36 : 30, of: X };
  }
  // Every frame of a scene. Returns who is speaking.
  update(dt, eye) {
    const o = this.on, g = this.g; if (!o) return null; o.lt += dt; o.t += dt; const s = o.shot; if (s) { const k = clamp(o.lt / (o.s || 5), 0, 1), q = g.calm ? .5 : k * .7 + k * k * (3 - 2 * k) * .3; eye.p.lerpVectors(s.a, s.b, q); eye.t.lerpVectors(s.p, s.q, q); if (s.of) { const f = s.of.face(); eye.t.x += (f.x - s.p.x) * .8; eye.t.z += (f.z - s.p.z) * .8; } if (!s.fix) eye.p.y = Math.max(eye.p.y, this.J.w.ground(eye.p.x, eye.p.z) + .45); eye.fov = s.fov; }
    if (o.go && !o.pick && (o.fast || o.lt > o.s + 1.6)) { const f = o.go; o.go = null; f(); } return o.line && o.lt < (o.s || 3) * .8 ? o.line.who || null : null;
  }
}
