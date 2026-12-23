// How wild ones speak to you before anything happens: a mark over a creature that fills while it threatens, a soft sign at the edge of the screen when they call each other at night, and the warm side: friendly matches.
import { icon } from './icons.js';
import { arc, setArc, medal } from './art.js';
import { $, $$, el, esc, cls, clamp, restart, cap } from './dom.js';

const TAU = Math.PI * 2, flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), LONG = 4.6; // seconds from the last call of one that followed you to its first strike
const wave = (r, i) => `<path style="--i:${i}" d="M${(-r * 0.78).toFixed(1)} ${(16 - r * 0.62).toFixed(1)}A${r} ${r} 0 0 1 ${(r * 0.78).toFixed(1)} ${(16 - r * 0.62).toFixed(1)}"/>`;

export class Wild {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; this.marks = []; this.at = null; this.end = 0; this.o = { x: 0, y: 0, z: 0, a: 0 }; }
  build(root) {
    const one = `<div class="beware">${arc('w', { w: 9, r: 43 })}<span>${icon('attack')}</span></div>`;
    this.el = el(`<div class="wild" aria-hidden="true">${one.repeat(4)}<div class="far-call"><svg viewBox="-50 -50 100 100">${[14, 26, 38].map(wave).join('')}</svg></div></div>`); root.append(this.el);
    this.marks = $$(this.el, '.beware').map((e) => ({ e, arc: $(e, '.arc'), c: null, k: 0, t: 0, full: 0, step: 0 })); this.call = $(this.el, '.far-call');
    const b = this.g.bus; b.on('creature:warn', (e) => this.warn(e?.creature, e?.step | 0)); b.on('raiders:call', (e) => this.far(e?.creature)); b.on('friendly:start', (e) => this.meet(e?.creature)); b.on('friendly:end', (e) => this.part(e?.creature, !!e?.won));
  }

  // ---------- it threatens you ----------
  warn(c, step) {
    const p = this.g.player; if (!c?.pos || !p?.pos || c.team === 'player' || flat(c.pos, p.pos) > 60) return;
    const m = this.marks.find((q) => q.c === c) || this.marks.find((q) => !q.c); if (!m) return;
    if (m.c !== c) { m.c = c; m.k = 0; m.t = 0; m.full = 0; m.step = 0; }
    if (step > 1 && m.step < 2) m.t = 0;
    m.step = Math.max(m.step, step || 1);
    const T = this.ui.teach; if (T && !T.done.warned) { T.done.warned = 1; this.ui.after(0.5, () => this.ui.toast('It is warning you. Step back and it calms down', { icon: 'attack', kind: 'warn', time: 6 })); }
  }
  /** 0..1 how close it is to striking: the creature's own suspicion where it has one, the clock for those that have already made up their mind. */
  anger(m, dt) { const s = m.c.mind?.suspicion; m.t += dt; return clamp(m.step > 1 || typeof s !== 'number' ? m.t / LONG : (s - 0.02) / 1.05); }
  leave(m) { m.c = null; cls(m.e, 'on', false); }

  // ---------- they call each other ----------
  far(c) { const p = this.g.player; if (!c?.pos || !p?.pos || flat(c.pos, p.pos) > 160) return; this.at = c; this.end = 2.8; restart(this.call, 'on'); }
  /** Where a place outside the picture belongs on a ring just inside the edge. */
  edge(pos, o) {
    const p = (this.S.body || this.g.player).pos, a = this.g.camera.matrixWorld.elements, yaw = Math.atan2(-a[8], -a[10]);
    let q = (yaw - Math.atan2(pos.x - p.x, pos.z - p.z)) % TAU; if (q > Math.PI) q -= TAU; if (q < -Math.PI) q += TAU;
    o.a = q; o.x = innerWidth * (0.5 + Math.sin(q) * 0.44); o.y = innerHeight * (0.47 - Math.cos(q) * 0.29); return o;
  }

  update(dt) {
    const o = this.o, B = this.ui.battle, W = innerWidth, H = innerHeight, r = this.ui.rem, p = this.g.player;
    for (const m of this.marks) {
      const c = m.c; if (!c) continue;
      const d = c.pos && p?.pos ? flat(c.pos, p.pos) : 1e9; m.k += (this.anger(m, dt) - m.k) * Math.min(1, dt * 6); m.full = m.k > 0.96 ? m.full + dt : 0;
      const calm = m.t > 1 && m.step < 2 && m.k < 0.03, past = m.full > 1.6 || !!this.g.creatures.fighting?.(c);
      if (c.gone || c.alive === false || c.friendly || c.brain || calm || past || d > 34 + (c.size || 1)) { this.leave(m); continue; }
      const seen = B.spot(c, o, 'head', 0.7 + (c.height || 2) * 0.16) && o.x > r && o.x < W - r && o.y > 0 && o.y < H;
      if (seen) { let plate = false; for (const q of B.bars) if (q.who === c) plate = true; o.y = clamp(o.y - r * (plate ? 3 : 0.6), r * 2.2, H - r * 9); } else this.edge(c.pos, o);
      setArc(m.arc, m.k); cls(m.e, 'hot', m.k > 0.7); cls(m.e, 'on', true); m.e.style.transform = `translate3d(${o.x.toFixed(1)}px,${o.y.toFixed(1)}px,0)`;
    }
    if (this.end <= 0) return;
    this.end -= dt; const c = this.at; if (this.end <= 0 || !c?.pos || c.gone) { this.end = 0; this.at = null; cls(this.call, 'on', false); return; }
    cls(this.call, 'seen', B.spot(c, o, 'chest') && o.x > 0 && o.x < W && o.y > 0 && o.y < H); this.edge(c.pos, o);
    this.call.style.transform = `translate3d(${o.x.toFixed(1)}px,${o.y.toFixed(1)}px,0) rotate(${(o.a * 57.3).toFixed(1)}deg)`;
  }

  // ---------- a friendly match ----------
  meet(c) { for (const m of this.marks) if (m.c === c) this.leave(m); if (c?.id) this.ui.saw(c.id); }
  /** A short card at the end. The creature gives its ring only when you do not have it yet; the big card for the ring comes a moment later. */
  part(c, won) {
    if (!c?.id) return;
    const H = this.ui.hud, R = this.g.rings, gives = won && !c.gone && !!R?.has && !R.has(c.id), n = this.ui.field?.n?.catch, k = this.S.cls(c.id);
    for (const q of [...H.toasts]) if (/^(Well fought|Enough for now)/.test(q.t)) H.drop(q); // the card says the same
    if (this.ui.current || !n) return;
    this.ui.field.n.omen.classList.remove('on'); n.innerHTML = `<span class="c-pal" data-cls="${k}">${medal(k, this.ui.face(c.id, this.S.look(c)))}</span><div><p>${gives ? 'A new friend' : won ? 'Well fought' : 'Enough for now'}</p><h2>${esc(cap(this.S.bodyName(c)))}</h2><b>${gives ? 'gives you its ring' : won ? 'bows to you' : 'was in good form'}</b></div>`;
    cls(n, 'best', gives); restart(n, 'on'); this.ui.sound(gives ? 'happy' : 'hint_ok'); this.ui.cancel(this.palT); this.palT = this.ui.after(3.6, () => n.classList.remove('on'));
  }
}
