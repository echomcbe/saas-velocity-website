// Everything that belongs to a fight: the lock-on ring, bars over heads, warnings from behind, the boss bar and its cards.
import * as THREE from 'three';
import { icon, has } from './icons.js';
import { parts } from './livingring.js';
import { arc, setArc, medal, emblem } from './art.js';
import { thing } from './things.js';
import { charmPic, trinkets } from './charms.js';
import { HINTS } from './hints.js';
import { $, el, esc, text, html, css, cls, clamp, restart, num, share } from './dom.js';

const V = new THREE.Vector3(), W = new THREE.Vector3(), TAU = Math.PI * 2, tenth = (v) => Math.round(clamp(v) * 1000) / 10;
export class Battle {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; this.recent = new Map(); this.bars = []; this.threats = []; this.lockT = 0; this.rules = []; this.one = null; this.said = new Map(); }
  build(root) {
    this.el = el(`<div class="battle"><div class="heads"></div>
      <div class="lock"><svg viewBox="0 0 100 100" aria-hidden="true"><g class="l1">${[0, 1, 2].map((i) => `<path transform="rotate(${i * 120} 50 50)" d="M22.6 18.8A41 41 0 0 1 77.4 18.8"/>`).join('')}</g><g class="l2">${[0, 1, 2].map((i) => `<path transform="rotate(${60 + i * 120} 50 50)" d="M50 21L54.4 12.6L50 8L45.6 12.6Z"/>`).join('')}</g></svg></div>
      <svg class="threat" viewBox="-100 -100 200 200" aria-hidden="true">${[0, 1, 2, 3].map(() => '<path d="M-27 -82.7A87 87 0 0 1 27 -82.7A128 128 0 0 0 4.6 -90L0 -96L-4.6 -90A128 128 0 0 0 -27 -82.7Z"/>').join('')}</svg>
      <section class="boss" aria-label="Boss"><div class="b-face"><span class="b-ring" aria-hidden="true"></span>${medal('none', '')}</div><div class="b-main"><p class="b-mem">A memory</p><div class="b-top"><h2></h2><span class="b-title"></span><span class="b-wheel" aria-hidden="true"></span><span class="b-rage">Enraged</span></div><div class="b-bar"><i class="lag"></i><i class="fill"></i><i class="glint"></i><div class="b-marks"></div></div><div class="b-shell"><i></i></div><p class="b-key">${icon('crown')}<span></span></p><div class="b-stag"><i></i><em>Open to attack</em></div></div></section>
      <div class="rider" role="status"><span class="dr-c">${arc('hold', { w: 8, r: 43 })}<span class="key"></span></span><b></b></div>
      <div class="reach" role="status"><div class="rc-r"><button class="rc-c" tabindex="-1" aria-label="Hold to call it back">${arc('gone', { w: 2.6, r: 48 })}${arc('hold', { w: 9, r: 40 })}<svg class="rc-b" viewBox="0 0 100 100" aria-hidden="true"><path d="M46 10A40 40 0 0 0 53 90L48 76L55 62L45 50L54 36L45 24Z"/><path d="M54 10A40 40 0 0 1 57 89.500L52 76L59 62L49 50L58 36L49 24Z"/></svg><span class="key"></span></button></div><b></b></div><div class="away" aria-hidden="true"><svg viewBox="0 0 100 100"><path d="M92 50L30 10L44 50L30 90Z"/></svg></div><div class="hint" role="status"><span class="hi"></span><b></b></div><div class="bclock" role="status"><span class="dr-c">${arc('t', { w: 9, r: 43 })}<span class="bk-i"></span></span><b></b></div><div class="card-in" aria-live="assertive"></div><div class="banner"></div><div class="won"></div></div>`); root.append(this.el);
    const q = (s) => $(this.el, s); this.n = { ride: q('.rider'), rideA: q('.a-hold'), rideK: q('.rider .key'), rideB: q('.rider b'), rc: q('.reach'), rcC: q('.rc-c'), rcK: q('.rc-c .a-hold'), rcL: q('.a-gone'), rcKey: q('.rc-c .key'), rcB: q('.reach b'), heads: q('.heads'), lock: q('.lock'), boss: q('.boss'), face: q('.b-face .medal'), faceIn: q('.b-face .in'), name: q('.boss h2'), title: q('.b-title'), wheel: q('.b-wheel'), ring: q('.b-ring'), rcR: q('.rc-r'), bar: q('.b-bar'), marks: q('.b-marks'), stag: q('.b-stag'), shell: q('.b-shell'), key: q('.b-key span'), card: q('.card-in'), banner: q('.banner'), won: q('.won') }; this.threatEls = [...this.el.querySelectorAll('.threat path')];
    for (let i = 0; i < 8; i++) { const e = el(`<div class="head"><div class="h-top">${emblem('fire')}<b></b><span class="h-lv"></span><span class="h-eff"></span></div><p class="h-pal">Friendly match</p><div class="h-bar"><i class="lag"></i><i class="fill"></i></div><div class="h-stag"><i></i></div></div>`); this.n.heads.append(e); this.bars.push({ e, em: $(e, '.emblem'), name: $(e, 'b'), lv: $(e, '.h-lv'), eff: $(e, '.h-eff'), bar: $(e, '.h-bar'), stag: $(e, '.h-stag'), who: null }); }
    this.hands(); const n = this.n; n.clock = q('.bclock'); n.clockA = q('.bclock .a-t'); n.clockI = q('.bk-i'); n.clockB = q('.bclock b'); n.away = q('.away'); n.hint = q('.hint'); n.hintI = q('.hint .hi'); n.hintB = q('.hint b'); const b = this.g.bus, did = (k) => { if (this.one?.done === k) this.met(); };
    b.on('swap', () => did('swap')); b.on('ring:swap', () => did('swap')); b.on('hit', (e) => { const a = e?.from; if (a && !e.blocked && (a === this.g.player || a === this.S.body || a === this.S.partner)) did('hit'); }); b.on('boss:start', () => { this.rules = []; this.said.clear(); this.unline(); }); b.on('boss:end', () => this.unline());
  }
  /** A tell of a fight: its short words come up (ui/hints.js), the whole rule is kept for the pause page. */
  hint(ns, key, full, o = {}) {
    const H = HINTS[ns]?.[key] || (key === 'stray' ? HINTS.call.stray : null), words = o.short || H?.[0]; if (full && !this.rules.some((r) => r.full === full)) { this.rules.push({ full, cls: o.cls || null }); if (this.rules.length > 14) this.rules.shift(); } if (words) this.line(words, H?.[1] || 'info', o.cls, H?.[2]);
  }
  /** One line near where you look. A new one takes the place of the old; it goes as soon as you have done it. */
  line(words, sign = 'info', c = null, done = null) {
    const n = this.n, now = this.ui.time; if (!n.hint || now - (this.said.get(words) ?? -99) < 9) return; this.said.set(words, now); const p = this.g.player.pos;
    this.one = { done, x: p.x, z: p.z, end: now + 4.8, min: now + 1.2 }; html(n.hintI, icon(has(sign) ? sign : 'info')); text(n.hintB, words); n.hint.dataset.cls = c || 'none'; n.hint.classList.remove('ok'); restart(n.hint, 'on'); this.ui.sound('hint');
  }
  met() { const q = this.one; if (!q || q.ok) return; q.ok = true; q.end = Math.max(q.min, this.ui.time + 0.45); this.n.hint.classList.add('ok'); }
  unline() { this.one = null; this.n.hint?.classList.remove('on', 'ok'); }
  hints() { const q = this.one; if (!q) return; const p = this.g.player.pos; if (q.done === 'move' && Math.hypot(p.x - q.x, p.z - q.z) > 3.5) this.met(); if (this.ui.time > q.end) this.unline(); }
  /** A finger on the call holds it as long as it stays down. */
  hands() {
    const c = this.n.rcC; c.addEventListener('pointerdown', (e) => { e.preventDefault(); if (!this.rcU || this.rcF != null) return; this.rcF = e.pointerId; try { c.setPointerCapture(e.pointerId); } catch (_) { /* the finger is gone already */ } c.classList.add('in'); this.g.input.setAction('interact', true); });
    const up = (e) => { if (this.rcF === e.pointerId) this.letGo(); }; for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) c.addEventListener(t, up); this.g.bus.on('menu:open', () => this.letGo());
  }
  /** On the back of a giant: how long you can hold on, and when to jump. */
  rides(R) {
    const n = this.n, on = !!R && num(R.left, 1) > 0; cls(n.ride, 'on', on); if (!on) return; const len = Math.max(1, num(R.len, 3.4)); setArc(n.rideA, num(R.left, len) / len); cls(n.ride, 'now', !!R.warned); text(n.rideB, R.warned ? 'Jump now' : 'Hold on and strike'); const K = this.ui.keys, d = K.dev + (R.warned ? 1 : 0); if (this.rideD !== d) { this.rideD = d; html(n.rideK, K.cap(R.warned ? 'jump' : 'attack')); }
  }
  /** The First Ring reaches for one of your rings: hold the button and the creature hears you. q = combat.call */
  reach(q) {
    const n = this.n, live = !!q && q.state !== 'kept' && q.state !== 'lost', id = live ? q.uid || 's' + q.slot : null, r = this.ui.root;
    if (live) {
      if (this.rcU !== id) { this.rcU = id; this.rcMax = 0; this.rcEnd = 0; n.rc.classList.remove('kept', 'lost'); this.trio(q); const x = this.S.ring(q.uid) || this.S.slot(q.slot); this.rcN = q.name || (x ? this.S.ringName(x) : 'your creature'); n.rc.dataset.cls = x ? this.S.cls(x.id) : 'none'; text(n.rcB, `Hold: call ${this.rcN} back`); if (!this.rcT || !n.rc.classList.contains('on')) { restart(n.rc, 'on'); this.ui.sound('horn'); } r.toggleAttribute('data-reach', true); }
      const left = num(q.left, 1), k = clamp(num(q.k)); this.rcMax = Math.max(this.rcMax, left, 0.01); setArc(n.rcK, k); setArc(n.rcL, left / this.rcMax); cls(n.rc, 'pull', !q.soon); cls(n.rc, 'held', k > 0.01 && k >= (this.rcWas || 0)); cls(n.rc, 'hurry', !q.soon && left < 1); this.rcWas = k; const K = this.ui.keys; if (this.rcD !== K.dev) { this.rcD = K.dev; html(n.rcKey, K.cap('interact')); }
    } else if (this.rcU) { if (q) this.reached(q.state); else this.unreach(); }
    if (this.rcEnd && this.ui.time > this.rcEnd) this.unreach();
  }
  /** His last command goes to all of your rings: three circles in a row, the one he is pulling at is the button. */
  trio(q) {
    const n = this.n; if (q && !this.rcT && q.queue?.length) { this.rcT = [q.slot, ...q.queue].slice(0, 3).map((slot, i) => { const r = this.S.slot(slot), e = el(`<span class="rc-s" style="order:${i * 2}">${medal(r ? this.S.cls(r.id) : 'none', r ? this.ui.face(r.id, this.S.look(r)) : '')}<span class="eyes"><i></i><i></i></span>${icon('check')}</span>`); n.rcR.append(e); return { slot, e, i, now: false, end: '' }; }); n.rc.classList.add('trio'); }
    if (!this.rcT) return; const at = q && this.rcT.find((t) => t.slot === q.slot); if (!at) { for (const t of this.rcT) t.e.replaceWith(); this.rcT = null; n.rc.classList.remove('trio'); n.rcC.style.order = ''; return; }
    for (const t of this.rcT) { t.now = t === at; t.e.classList.toggle('now', t.now); } n.rcC.style.order = at.i * 2 + 1;
  }
  /** How it ended: it stayed with you, or he has it for a while. */
  reached(state) { if (!this.rcU || (state !== 'kept' && state !== 'lost')) return; const n = this.n, ok = state === 'kept', T = this.rcT?.find((t) => t.now); this.rcU = null; this.letGo(); if (T) { T.now = false; T.end = ok ? 'ok' : 'bad'; T.e.classList.add(T.end); } if (ok) setArc(n.rcK, 1); text(n.rcB, ok ? `${this.rcN} heard you` : `${this.rcN} is under his spell`); n.rc.classList.remove('pull', 'held', 'hurry'); restart(n.rc, state); this.rcEnd = this.ui.time + (ok ? 1 : 1.9); this.ui.sound(ok ? 'hint_ok' : 'denied'); }
  unreach() { this.rcU = null; this.trio(null); this.rcEnd = 0; this.letGo(); this.n.rc.classList.remove('on', 'pull', 'held', 'hurry'); this.ui.root.toggleAttribute('data-reach', false); }
  letGo() { if (this.rcF == null) return; this.rcF = null; this.n.rcC.classList.remove('in'); this.g.input.setAction('interact', false); }
  touched(c) { if (c && c !== this.g.player && c.team !== 'player') this.recent.set(c, this.ui.time); }
  warn(a, time, hard) { if (!a?.pos) return; this.threats.push({ a, end: this.ui.time + (time || 1) + 0.2, hard }); if (this.threats.length > 6) this.threats.shift(); }

  /** Where something is on the screen, in pixels. Returns false when it is behind the camera. */
  spot(c, out, name = 'head', up = 0) { const a = this.g.camera; if (c.bonePos) c.bonePos(name, V); else V.set(c.pos.x, c.pos.y + (c.height || 2), c.pos.z); V.y += up; W.copy(V).applyMatrix4(a.matrixWorldInverse); if (W.z > -0.2) return false; V.project(a); out.x = (V.x * 0.5 + 0.5) * innerWidth; out.y = (0.5 - V.y * 0.5) * innerHeight; out.z = -W.z; return true; }

  update(dt) {
    const { g, S, n } = this, p = g.player; if (!p?.pos) return; const me = S.body || p, boss = g.combat?.boss, now = this.ui.time, lock = p.lockTarget && p.lockTarget.alive !== false ? p.lockTarget : null, foe = g.combat?.foe, my = S.partner?.cls || null;
    g.camera.updateMatrixWorld(); g.camera.matrixWorldInverse.copy(g.camera.matrixWorld).invert();
    this.dt = dt; this.pn = 0; if ((this.zt = (this.zt || 0) - dt) <= 0) { this.zt = 0.3; this.zones(); }
    this.rides(g.combat?.me?.fight?.ride || null); this.reach(g.combat?.call || null);
    // ---- bars over heads
    let k = 0, look = null, ld = 1e9; const o = this.o || (this.o = { x: 0, y: 0, z: 0 }), W2 = innerWidth, H2 = innerHeight;
    for (const c of g.creatures?.list || []) {
      if (!c?.alive || c.team === 'player' || c.boss || k >= 8 || !c.pos) continue; const d = c.pos.distanceTo(me.pos), hot = c === lock || c === foe || c.friendly || now - (this.recent.get(c) || -99) < 6 || c.fight?.brain?.mode === 'fight'; if (d > (hot ? 48 : 17)) continue; if (!this.spot(c, o, 'head', 0.55 + (c.height || 2) * 0.12) || o.x < -40 || o.x > W2 + 40 || o.y > H2) continue;
      if (!hot) { const off = Math.hypot(o.x - W2 / 2, o.y - H2 / 2); if (off < H2 * 0.34 && off < ld) { ld = off; look = c; } continue; } this.bar(this.bars[k++], c, o, d, c === lock, my, true);
    }
    if (look && k < 8 && this.spot(look, o, 'head', 0.55 + (look.height || 2) * 0.12)) { this.bar(this.bars[k++], look, o, look.pos.distanceTo(me.pos), false, my, false); this.ui.saw(look.id, look); }
    for (; k < 8; k++) { cls(this.bars[k].e, 'on', false); this.bars[k].who = null; if (this.bars[k].at) this.bars[k].at.c = null; }
    // ---- lock-on ring
    if (lock && this.spot(lock, o, 'chest')) { if (this.locked !== lock) { this.locked = lock; restart(n.lock, 'snap'); n.lock.dataset.cls = lock.cls || S.cls(lock.id); this.ui.sound('ui_lock'); } const lh = lock.height || 2, wee = clamp((1.1 - lh) / 0.6, 0, 1), z = clamp((lh * 0.62 + 0.5 + 0.42 * wee) * H2 / (o.z * 1.1), 46, H2 * 0.2); css(n.lock, '--lw', Math.round(clamp(250 / z, 1.3, 3.4 - 1.3 * wee) * 10) / 10); /* round a small one the ring is wider and thinner: it frames, it does not cover */ n.lock.style.transform = `translate3d(${o.x.toFixed(1)}px,${o.y.toFixed(1)}px,0) scale(${(z / 100).toFixed(3)})`; cls(n.lock, 'on', true); } else { cls(n.lock, 'on', false); this.locked = null; }
    this.threat(me, now); this.boss(boss, dt); this.hints(); this.clock(boss); this.away(boss?.door ? { pos: { x: boss.door.x, y: me.pos.y, z: boss.door.z }, height: 2, cls: 'light' } : lock || (g.combat?.inFight ? foe : null));
  }
  bar(b, c, o, d, locked, my, full) {
    if (b.who !== c) { b.who = c; const cl = c.cls || this.S.cls(c.id); b.e.dataset.cls = cl; b.em.dataset.cls = cl; html(b.em, icon('c-' + cl)); text(b.name, this.S.bodyName(c)); b.bar.classList.add('still'); css(b.bar, '--v', tenth(this.S.life(c))); void b.bar.offsetWidth; b.bar.classList.remove('still'); }
    text(b.lv, String(c.level || 1)); const e = my ? this.S.effect(my, c.cls || this.S.cls(c.id)) : 1, w = e > 1.2 ? 'up' : e < 0.8 ? 'down' : ''; if (b.eff._w !== w) { b.eff._w = w; html(b.eff, w ? icon(w) + `<em>${w === 'up' ? 'You hit harder' : 'You hit softer'}</em>` : ''); b.eff.className = 'h-eff ' + w; }
    css(b.bar, '--v', tenth(this.S.life(c))); const f = c.fight, s = f ? share(f.stag, f.stagMax) : 0; css(b.stag, '--v', tenth(s)); cls(b.stag, 'open', f?.stagT > 0); cls(b.e, 'full', full); cls(b.e, 'locked', locked); cls(b.e, 'pal', !!c.friendly); cls(b.e, 'on', true);
    const k = clamp(1.15 - d / 70, 0.72, 1), s1 = this.keep(b, o, k); b.e.style.transform = `translate3d(${s1.x.toFixed(1)}px,${s1.y.toFixed(1)}px,0) translate(-50%,-100%) scale(${k.toFixed(2)})`;
  }
  /** The parts of the screen that belong to the rest of the display. Looked up a few times a second. */
  zones() {
    for (const b of this.bars) if (b.who) b.half = (b.em.offsetWidth + b.name.offsetWidth + b.lv.offsetWidth + b.eff.offsetWidth) / 2 + this.ui.rem * 0.7;
    const Z = this.Z || (this.Z = []), R = this.ui.root, H = this.zoneEls || (this.zoneEls = ['.vitals', '.kit', '.chain', '.tool', '.goal', '.compass', '.boss', '.tell', '.omen', '.teach', '.catch'].map((s) => $(R, s)).filter(Boolean)); let i = 0;
    for (const e of H) { const c = getComputedStyle(e); if (+c.opacity < 0.2 || c.display === 'none' || e.classList.contains('off') || (e.classList.contains('tell') && !e.childElementCount)) continue; const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue; const z = Z[i] || (Z[i] = { l: 0, t: 0, r: 0, b: 0 }); i++; z.l = r.left; z.t = r.top; z.r = r.right; z.b = r.bottom; } this.zn = i;
  }
  /** Moves a name plate out of the way: inside the screen, clear of the display and of the plates that already stand. */
  keep(b, o, k) {
    const u = this.ui.rem, W2 = innerWidth, H2 = innerHeight, m = u * 0.7, w = Math.max(u * 4.9, b.half || 0) * k, h = u * 3.1 * k, P = this.plates || (this.plates = Array.from({ length: 8 }, () => ({ l: 0, t: 0, r: 0, b: 0 }))), n = this.pn; let x = clamp(o.x, m + w, W2 - m - w), y = clamp(o.y, m + h, H2 - m);
    let way = 0; for (let pass = 0; pass < 5; pass++) for (let i = 0; i < this.zn + n; i++) {
      const z = i < this.zn ? this.Z[i] : P[i - this.zn], g = i < this.zn ? u * 0.5 : u * 0.15; if (x + w <= z.l - g || x - w >= z.r + g || y <= z.t - g || y - h >= z.b + g) continue; let best = 1e9, bx = x, by = y; const up = z.t - g, down = z.b + g + h, left = z.l - g - w, right = z.r + g + w;
      let go = 0; if (way <= 0 && up >= m + h && y - up < best) { best = y - up; bx = x; by = up; go = -1; } if (way >= 0 && down <= H2 - m && down - y < best) { best = down - y; bx = x; by = down; go = 1; } if (i < this.zn) { if (left >= m + w && x - left < best) { best = x - left; bx = left; by = y; go = 0; } if (right <= W2 - m - w && right - x < best) { bx = right; by = y; go = 0; } } x = bx; y = by; way ||= go;
    }
    const q = P[n]; if (q) { q.l = x - w; q.r = x + w; q.t = y - h; q.b = y; this.pn++; } const S1 = b.at || (b.at = { x: 0, y: 0, dx: 0, dy: 0, c: null }), dx = x - o.x, dy = y - o.y, f = S1.c === b.who ? Math.min(1, this.dt * 12) : 1; S1.c = b.who; S1.dx += (dx - S1.dx) * f; S1.dy += (dy - S1.dy) * f; S1.x = clamp(o.x + S1.dx, m + w, W2 - m - w); S1.y = clamp(o.y + S1.dy, m + h, H2 - m); return S1;
  }
  /** What runs on a clock in a fight, in one place under the name of the foe: a sign, a ring that fills or empties, two words. */
  clock(B) {
    const n = this.n; let q = null;
    if (B) { if (B.waits) q = ['clock', B.waits.left / B.waits.of, `Be still ${Math.ceil(B.waits.left)}`]; else if (B.eye) q = ['guard', 1 - B.eye.k, 'Save your blows']; else if (B.one?.on) q = ['swap', 1 - B.one.k, 'Only one moves']; else if (B.point) q = ['run', 1 - B.point.k, 'Run from it']; else if (B.flip) q = ['jump', 1 - B.flip.k, B.flip.beat ? `Hold on ${B.flip.beat}` : 'Hold on']; }
    cls(n.clock, 'on', !!q && !this.hush); if (!q) { this.ck = null; return; } if (this.ck !== q[0]) { this.ck = q[0]; html(n.clockI, icon(has(q[0]) ? q[0] : 'info')); } setArc(n.clockA, clamp(q[1])); text(n.clockB, q[2]); if (B.door && !this.doorSaid) { this.doorSaid = true; this.line('Walk into the ring.', 'door'); }
  }
  /** The one you watch has left the picture: an arrow at the edge shows the way. */
  away(t) {
    const n = this.n.away; if (!t || t.alive === false || !t.pos) { cls(n, 'on', false); return; } const a = this.g.camera; V.set(t.pos.x, t.pos.y + (t.height || 1.5) * 0.5, t.pos.z).applyMatrix4(a.matrixWorldInverse); const behind = V.z > -0.2; if (!behind) V.applyMatrix4(a.projectionMatrix); let x = V.x, y = V.y; if (!behind && Math.abs(x) < 0.99 && Math.abs(y) < 0.99) { cls(n, 'on', false); return; }
    const W2 = innerWidth, H2 = innerHeight; if (behind) y = Math.min(y, 0) - 0.4 * Math.abs(x); const dx = x * W2 / 2, dy = -y * H2 / 2, k = Math.min((W2 / 2 - this.ui.rem * 3) / (Math.abs(dx) || 1), (H2 * 0.3) / (Math.abs(dy) || 1)); n.style.transform = `translate3d(${(W2 / 2 + dx * k).toFixed(1)}px,${(H2 / 2 + dy * k).toFixed(1)}px,0) rotate(${(Math.atan2(dy, dx) * 57.3).toFixed(1)}deg)`; n.dataset.cls = t.cls || this.S.cls(t.id); cls(n, 'on', true);
  }
  threat(me, now) { // an arc round the middle of the screen points at attackers you cannot see
    const L = this.threats, a = this.g.camera.matrixWorld.elements, yaw = Math.atan2(-a[8], -a[10]); let i = 0; for (let j = L.length - 1; j >= 0; j--) if (now > L[j].end || L[j].a.alive === false) L.splice(j, 1);
    for (const t of L) { if (i >= 4) break; const h = Math.atan2(t.a.pos.x - me.pos.x, t.a.pos.z - me.pos.z); let q = (yaw - h) % TAU; if (q > Math.PI) q -= TAU; if (q < -Math.PI) q += TAU; if (Math.abs(q) < 0.62) continue; const o = this.o2 || (this.o2 = { x: 0, y: 0, z: 0 }); if (this.spot(t.a, o, 'chest') && o.x > innerWidth * 0.05 && o.x < innerWidth * 0.95 && o.y > 0 && o.y < innerHeight) continue; const e = this.threatEls[i++]; e.setAttribute('transform', `rotate(${(q * 57.3).toFixed(1)})`); cls(e, 'on', true); cls(e, 'hard', t.hard); }
    for (; i < 4; i++) cls(this.threatEls[i], 'on', false);
  }

  // ---------- the boss ----------
  boss(B, dt) {
    const n = this.n, c = B?.creature || (B && B.pos ? B : null); cls(n.boss, 'on', !!c && !this.hush && B.state !== 'sink'); if (!c) { this.bc = null; return; } cls(n.boss, 'memory', !!B.memory);
    if (this.bc !== c) { this.bc = c; const cl = B.cls || c.cls || this.S.cls(c.id); const my = this.mythic(c); n.boss.dataset.cls = cl; n.face.dataset.cls = my ? 'myth' : cl; html(n.faceIn, icon(my || 'c-' + cl)); cls(n.boss, 'mythic', !!my); text(n.name, B.name || this.S.bodyName(c)); text(n.title, B.title || c.data?.title || ''); this.marks(B); n.bar.classList.add('still'); css(n.bar, '--v', 100); requestAnimationFrame(() => n.bar.classList.remove('still')); }
    const hp = share(B.hp ?? c.hp, B.max ?? c.maxHp); css(n.bar, '--v', tenth(hp)); const f = c.fight, st = typeof B.stagger === 'number' ? B.stagger : f ? share(f.stag, f.stagMax) : 0, open = f?.stagT > 0 || B.state === 'staggered'; css(n.stag, '--v', tenth(st)); cls(n.stag, 'open', open);
    const w = B.wheel, cl = B.cls || c.cls; if (cl && cl !== n.boss.dataset.cls && B.cls) { n.boss.dataset.cls = cl; if (!this.mythic(c)) { n.face.dataset.cls = cl; html(n.faceIn, icon('c-' + cl)); } }
    cls(n.boss, 'wheeled', !!w); if (w) { // twelve lights round his sign: the class that is awake shines, the next one flickers, the ones that came home stay lit. The words beside his name say it without colour.
      if (!this.gems) { n.ring.innerHTML = parts(); this.gems = [...n.ring.children]; }
      const all = (w.lit?.length || 0) >= 12, now = B.phase === 1 && !all && w.now?.length !== 1 ? '' : (w.now || []).filter(Boolean).join(); if (this.wNow !== now) { this.wNow = now; html(n.wheel, now ? now.split(',').map((k) => `<span data-cls="${k}">${icon('c-' + k)}${esc(this.S.classOf(k).name)}</span>`).join('') : ''); if (now) restart(n.wheel, 'new'); }
      const free = B.phase === 1 && w.now?.length !== 1, soon = !free && num(w.k) > 0.88; for (const e of this.gems) { const k = e.dataset.cls; cls(e, 'on', !free && !!w.now?.includes(k)); cls(e, 'soon', soon && !!w.next?.includes(k)); cls(e, 'home', !!w.lit?.includes(k)); cls(e, 'gone', !!(w.broken || w.out)?.includes?.(k)); }
    }
    const rage = B.state !== 'sink' && hp > 0 && !!(B.enraged || B.rage === true || /rage/.test(B.state || '') || c.enraged || (B.phases?.length > 1 && B.phase >= B.phases.length - 1 && hp < 0.25)); cls(n.boss, 'rage', rage); if (rage && !this.raged) { this.raged = true; this.ui.sound('boss_rage'); } if (!rage) this.raged = false;
    const sh = B.shell && !B.shell.broken ? B.shell : null; cls(n.boss, 'shell', !!sh); if (sh) { css(n.shell, '--v', tenth(share(sh.hp, sh.max))); const me = this.S.partner, can = !!me && (typeof B.opens === 'function' ? !!B.opens(me) : sh.needs === 'risenLegendary' ? !!me.risen : num(me.form) >= 4); cls(n.boss, 'can', can && !sh.wait); text(n.key, sh.wait ? String(sh.wait) : can ? 'Now! This one can crack the shell' : sh.needs === 'risenLegendary' && this.S.owned.some((r) => r.risen) ? 'Call your risen legendary to crack this shell' : sh.text || 'Only a risen legendary can crack this shell'); }
    const ph = B.phase | 0; if (this.ph !== ph) { this.ph = ph; [...n.marks.children].forEach((m, i) => m.classList.toggle('past', i < ph)); }
  }
  /** The sign of a being without a class, or null. */
  mythic(c) { const d = c?.data || this.S.creature(c?.id); return d?.mythic ? (has('m-' + d.id) ? 'm-' + d.id : 'c-myth') : null; }
  marks(B) { const P = Array.isArray(B.phases) ? B.phases : [], out = []; P.forEach((p, i) => { if (!i) return; let at = typeof p === 'object' ? p.at : p; if (typeof at !== 'number') at = 1 - i / P.length; if (at > 1) at /= 100; out.push(`<span style="left:${(at * 100).toFixed(1)}%" title="${esc(p.name || '')}"></span>`); }); this.n.marks.innerHTML = out.join(''); this.ph = -1; }
  /** The name card at the start of a boss fight. */
  intro(c) {
    const B = this.g.combat?.boss || {}, d = c?.data || {}, cl = c && this.mythic(c) ? 'myth' : B.cls || c?.cls || d.cls || 'fire', n = this.n.card; if (!c) return; this.hush = true; for (const k of ['won', 'banner']) this.n[k].classList.remove('on'); this.ui.root.toggleAttribute('data-intro', true); this.ui.cancel(this.inT); n.innerHTML = `<div class="ci-line"></div><div class="ci-ros" data-cls="${cl}"></div><div class="ci" data-cls="${cl}">${medal(this.mythic(c) ? 'myth' : cl, icon(this.mythic(c) || 'c-' + cl))}<div>${B.memory ? '<small>A memory</small>' : ''}<h1>${esc(B.name || this.S.bodyName(c))}</h1><p>${esc(B.title || d.title || '')}</p></div></div>`; n.dataset.cls = cl; restart(n, 'on'); this.inT = this.ui.after(3.1, () => { n.classList.remove('on'); this.hush = false; this.ui.root.toggleAttribute('data-intro', false); });
  }
  phase(i, name) { const B = this.g.combat?.boss, n = this.n.banner; if (!name) name = B?.phases?.[i]?.name; if (i < 1 && !name) return; n.dataset.cls = B?.cls || this.n.boss.dataset.cls || 'none'; n.innerHTML = `<i></i><b>${esc(name || 'Phase ' + (i + 1))}</b><i></i>`; restart(n, 'on'); this.ui.cancel(this.banT); this.banT = this.ui.after(2.6, () => n.classList.remove('on')); }
  /** The ring you won, held up to the light. */
  victory({ id, uid, first, boss, name, title } = {}) {
    const d = this.S.creature(id), r = this.S.ring(uid), cl = d?.cls || 'light', n = this.n.won; if (!d && !name) return; const lines = r ? [r.copies > 1 ? `Ring ${Math.min(3, r.copies)} of 3. ${r.copies === 2 ? 'Its first transformation is open.' : r.copies >= 3 ? 'Its full transformation is open.' : ''}` : d?.mythic ? 'There is only one.' : 'A new ring for your bag.', `Level ${r.level}`] : [];
    n.innerHTML = `<div class="w-ros" data-cls="${cl}"></div><div class="w-body" data-cls="${cl}"><div class="w-ring">${this.ui.ringPic(id, r ? this.S.look(r) : 3)}</div><p class="w-over">${boss ? 'Victory' : first ? 'New ring' : 'Ring won'}</p><h1>${esc(name || this.S.stageName(d, r ? this.S.look(r) : 3))}</h1><p class="w-sub">${esc(title || d?.title || '')}</p>${lines.length ? `<p class="w-line">${lines.map((q) => `<span>${esc(q)}</span>`).join('')}</p>` : ''}</div>`; restart(n, 'on'); n.classList.toggle('small', !boss && !first); this.ui.sound(boss ? 'victory' : 'ring_won'); this.ui.cancel(this.wonT); this.wonT = this.ui.after(boss ? 6 : first ? 4.4 : 3, () => n.classList.remove('on'));
  }
  /** A legendary met again for pride: its time, and what it left for you. */
  memory({ id, first, wins, time, best, record, trinket, material } = {}) {
    const S = this.S, d = S.creature(id), n = this.n.won; if (!d) return; const mm = (t) => `${Math.floor(num(t) / 60)}:${String(Math.floor(num(t) % 60)).padStart(2, '0')}`, gift = [].concat(trinket || material || []).map((q) => { const k = q?.id || q, t = trinket ? trinkets(this.g).find((x) => x.id === k) : null; return k ? `<li>${t ? charmPic(t, this.g) : thing(k, S.item(k) || {})}<span>${esc(t?.name || S.itemName(k))}${num(q?.n) > 1 ? ` × ${q.n}` : ''}</span></li>` : ''; }).join('');
    n.innerHTML = `<div class="w-ros" data-cls="${d.cls}"></div><div class="w-body mem" data-cls="${d.cls}"><div class="w-ring">${this.ui.ringPic(id, S.two(d) ? 'r' : 3)}</div><p class="w-over">${first ? 'A memory won' : `Won ${num(wins, 1)} times`}</p><h1>${esc(S.stageName(d, 'r'))}</h1><p class="w-line"><span>Your time <b>${mm(time)}</b></span><span>${record ? 'Your best so far' : `Best ${mm(best || time)}`}</span></p>${gift ? `<ul class="gifts">${gift}</ul>` : ''}</div>`; restart(n, 'on'); n.classList.remove('small'); this.ui.sound('victory'); this.ui.cancel(this.wonT); this.wonT = this.ui.after(6.5, () => n.classList.remove('on'));
  }
  loss(name) { const n = this.n.banner; n.dataset.cls = 'none'; n.innerHTML = `<i></i><b>${esc(name)}</b><i></i>`; restart(n, 'on'); this.ui.cancel(this.banT); this.banT = this.ui.after(2.6, () => n.classList.remove('on')); }
}
