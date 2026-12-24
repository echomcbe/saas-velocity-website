// Talking: the speech plate with a face, choices, and the small question that asks "are you sure".
import { icon } from './icons.js';
import { medal } from './art.js';
import { $, $$, el, esc, cls, cap } from './dom.js';

export class Talk {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.on = false; this.queue = []; }
  build(root) {
    this.el = el(`<div class="talk" role="dialog" aria-live="polite"><div class="t-face"></div><div class="t-plate plaque"><p class="t-name"><b></b><span></span></p><p class="t-text"></p><button class="t-next" tabindex="-1" aria-label="Next"><span class="key" data-key="interact">${this.ui.keys.cap('interact')}</span></button></div><div class="t-pick"></div></div>`);
    this.askEl = el('<div class="ask-box" role="alertdialog" aria-modal="true"><div class="ab plaque"><p></p><div class="row"></div></div></div>'); root.append(this.el, this.askEl); const q = (s) => $(this.el, s); this.n = { face: q('.t-face'), name: q('.t-name b'), job: q('.t-name span'), text: q('.t-text'), pick: q('.t-pick'), next: q('.t-next') };
    this.el.addEventListener('click', (e) => { const b = e.target.closest('[data-i]'); if (b) this.choose(+b.dataset.i); else this.next(); });
  }
  box() { return this.asking ? this.askEl : this.on ? this.el : null; }

  /** lines: [{who, text, face}] or strings. who can be a person's id, a creature's id or a plain name. Gives back the number of the chosen answer (0 without choices). */
  say(lines, o = {}) { lines = (Array.isArray(lines) ? lines : [lines]).filter(Boolean).map((l) => (typeof l === 'string' ? { text: l } : l)); if (!lines.length && !o.choices?.length) return Promise.resolve(0); return new Promise((done) => { this.queue.push({ lines, o, done }); if (!this.on) this.start(); }); }
  start() {
    const J = this.queue[0]; if (!J) return; if (this.ui.pages?.box?.()) this.ui.pages.hide(); this.job = J; this.i = -1; if (!this.on) { this.on = true; this.ui.setOpen('dialogue'); this.g.bus.emit('dialogue:open', { who: J.lines[0]?.who }); this.el.classList.add('on'); this.g.audio?.duck?.(true); } this.openAt = performance.now(); this.next();
  }
  who(l) { const g = this.g, id = l.who, n = g.data.npcs?.[id], c = g.data.byId?.[id]; if (n) return { name: n.name, job: n.job || '', pic: medal('none', this.ui.person(id)), id }; if (c) return { name: cap(c.name), job: c.title || '', pic: medal(c.cls, this.ui.face(id)), id, cls: c.cls }; if (!id || id === 'narrator') return { name: '', job: '', pic: '', id: '' }; if (id === 'you' || id === 'player' || id === 'me') return { name: g.player?.name || 'You', job: '', pic: medal('none', this.ui.person('you')), id }; const f = Object.entries(g.data.npcs || {}).find(([, p]) => p.name === id); return f ? this.who({ who: f[0] }) : { name: id, job: l.job || '', pic: medal(l.cls || 'none', l.icon ? icon(l.icon) : icon('person')), id }; }
  next() {
    if (!this.job || this.pop) return; if (this.typing) { this.finish(); return; } if (this.choosing) return; const L = this.job.lines; this.i++; if (this.i >= L.length) { if (this.job.o.choices?.length) { if (!L.length) this.offer(); return; } this.end(0); return; }
    const l = L[this.i], w = this.who(l), n = this.n; if (this.last !== w.id + w.name) { this.last = w.id + w.name; n.face.innerHTML = w.pic; n.name.textContent = w.name; n.job.textContent = w.job && !w.name.includes(w.job) ? w.job : ''; cls(this.el, 'plain', !w.name); this.el.dataset.cls = w.cls || 'none'; this.el.classList.remove('new'); void this.el.offsetWidth; this.el.classList.add('new'); }
    this.full = String(l.text || ''); const w0 = Math.max(1, this.full.indexOf(' ')); this.shown = w0; this.n.text.innerHTML = `<span>${esc(this.full.slice(0, w0))}</span><i>${esc(this.full.slice(w0))}</i>`; // the first word stands at once: never an empty plate
    this.typing = !this.g.settings.v.reducedMotion && this.full.length > 0; if (!this.typing) this.n.text.textContent = this.full; cls(this.el, 'wait', !this.typing); this.voice = this.g.data.npcs?.[l.who]?.voice || {}; this.g.bus.emit('dialogue:line', { who: l.who, text: this.full, face: l.face }); if (l.voice) this.ui.sound(l.voice); if (!this.typing) this.done();
  }
  finish() { this.typing = false; this.n.text.textContent = this.full; cls(this.el, 'wait', true); this.done(); }
  done() { if (this.i >= this.job.lines.length - 1 && this.job.o.choices?.length) this.offer(); }
  offer() { this.choosing = true; cls(this.el, 'choose', true); this.n.pick.innerHTML = this.job.o.choices.map((c, i) => `<button class="btn" data-i="${i}" ${i ? '' : 'data-first'}>${esc(typeof c === 'string' ? c : c.text)}</button>`).join(''); this.ui.keys.focus($(this.n.pick, 'button'), true); }
  choose(i) { if (!this.choosing) return; this.end(i); }
  end(i) { const J = this.queue.shift(); this.choosing = false; cls(this.el, 'choose', false); this.n.pick.innerHTML = ''; this.job = null; J.done(i); // the next words may come right away: wait one breath before the plate leaves
    setTimeout(() => { if (this.queue.length) this.start(); else if (!this.job) this.close(); }, 60); }
  close() { if (!this.on) return; this.on = false; this.last = null; this.el.classList.remove('on', 'new'); this.g.audio?.duck?.(false); this.ui.setOpen(this.ui.front?.on ? 'title' : null); this.g.bus.emit('dialogue:close', {}); }
  back() { if (this.asking) { this.answer(false); return; } if (this.choosing) { const o = this.job.o, i = o.cancel ?? -1; if (i >= 0) this.choose(i); return; } this.next(); }
  enter() { if (this.asking) { const f = $(this.askEl, '[data-first]'); if (f) this.ui.keys.focus(f, true); } else if (!this.choosing) this.next(); }
  update(dt) {
    if (!this.on || this.asking) return; const I = this.g.input; if (!this.choosing && performance.now() - this.openAt > 180 && (I.hitAny('interact') || I.hitAny('attack') || I.hitAny('jump'))) { if (!(this.ui.keys.dev === 'pad' && !I.hitAny('interact')) && document.activeElement?.tagName !== 'BUTTON') this.next(); }
    if (this.typing) { const s0 = this.shown | 0; this.shown += dt * 52 * (this.voice.speed || 1); const k = Math.min(this.full.length, this.shown | 0); if (k !== s0) { const t = this.n.text; if (t.firstChild && t.lastChild !== t.firstChild) { t.firstChild.textContent = this.full.slice(0, k); t.lastChild.textContent = this.full.slice(k); } if ((k / 3 | 0) !== (s0 / 3 | 0) && /\w/.test(this.full[k - 1] || '')) this.g.audio?.play?.('talk', { rate: this.voice.pitch || 1, gain: 0.35, voice: this.voice.sound }); } if (k >= this.full.length) this.finish(); }
  }

  // ---------- a question over anything ----------
  ask(text, { yes = 'Yes', no = 'No', bad = false, more = '' } = {}) {
    if (this.asking) this.answer(false); const A = this.askEl; $(A, 'p').innerHTML = `<b>${esc(text)}</b>${more ? `<span>${esc(more)}</span>` : ''}`; $(A, '.row').innerHTML = `${no ? `<button class="btn" data-a="0" ${bad ? 'data-first' : ''}>${esc(no)}</button>` : ''}<button class="btn ${bad ? 'warn' : 'gold'}" data-a="1" ${bad ? '' : 'data-first'}>${esc(yes)}</button>`; A.classList.add('on'); this.ui.sound('ui_open'); const was = document.activeElement, open = this.ui.current; if (!open) this.ui.setOpen('ask');
    return new Promise((ok) => { this.asking = (v) => { this.asking = null; A.classList.remove('on'); if (!open && this.ui.current === 'ask') this.ui.setOpen(null); if (was?.isConnected) was.focus?.({ preventScroll: true }); ok(v); }; $$(A, '[data-a]').forEach((b) => b.addEventListener('click', (e) => { e.stopPropagation(); this.answer(b.dataset.a === '1'); })); this.ui.keys.focus($(A, '[data-first]'), true); });
  }
  answer(v) { this.asking?.(v); }
}
