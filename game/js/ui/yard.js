// Training in the yard: the page where you choose a ring and a drill, what you see during a drill (clock, medals, the line of beats), and the card at the end.
// Reads game.training: yard(id, uid), left(uid), bonus(id, uid), start(...), stop(), now. Events: drill:start, drill:hit, drill:end.
import { icon } from './icons.js';
import { arc, setArc, medal } from './art.js';
import { SIDES, growth } from './grow.js';
import { $, $$, el, esc, text, html, css, cls, num, clamp, restart } from './dom.js';

const WON = ['No medal yet', 'Bronze', 'Silver', 'Gold'], SEE = 2.6, HIT = 14; // seconds of beats you can see coming; where they are due, in percent of the line
/** A medal: colour, word and number of stars say the same thing. */
const prize = (n, more = '') => `<span class="prize p${n} ${more}" title="${WON[n]}"><i></i>${n ? `<em>${icon('star').repeat(n)}</em>` : ''}</span>`;
const SIGN = { beat: 'attack', slip: 'dodge' };

export class YardPage {
  hints() { return [['ok', 'Start'], ['cancel', 'Leave']]; }
  keep() { return { id: this.id }; }
  get rings() { const S = this.ui.S; return [0, 1, 2].map((i) => S.slot(i)).filter(Boolean); }
  html(arg) {
    const S = this.ui.S, T = this.g.training; this.id = (typeof arg === 'string' ? arg : arg?.id) || this.id || 'post'; const L = this.rings; if (!L.some((r) => r.uid === this.uid)) this.uid = (S.slot(this.g.rings?.active | 0) || L[0])?.uid || null; const r = S.ring(this.uid); let Y = null; try { Y = T?.yard?.(this.id, this.uid) || null; } catch (e) { Y = null; } this.Y = Y; this.hue = Y?.cls || (r ? S.cls(r.id) : 'none');
    if (!Y || !r) return `<div class="empty">${medal('none', icon('aim'))}<h2>${r ? 'Nobody is here right now' : 'Bring a ring'}</h2><p>${r ? 'Come back when the trainer is in the yard.' : 'A yard is for training a ring. Put one in your hand, then come back.'}</p></div>`;
    const left = this.left(r), G = growth(this.g, r), side = G?.parts.find((p) => p.kind === 'train'), full = side && side.have >= side.cap, more = !!G && !full && !!T.bonus?.(this.id, r.uid);
    const say = !left ? `${S.ringName(r)} has done three drills. It needs a rest before the next one.` : !G ? `${S.ringName(r)} is fully grown. Drills still win medals and a little trust.` : full ? 'It has learned what a yard can teach for now. Drills still win medals and a little trust.' : more ? 'This is the home of its own class. Every drill here teaches a quarter more.' : 'A drill fills its growth circle by 8 to 14 points, more when you do it well.';
    return `<div class="yd" data-cls="${this.hue}"><header>${Y.trainer ? medal(this.hue, this.ui.person(Y.trainer), 'who') : medal(this.hue, icon(Y.cls ? 'c-' + Y.cls : 'hammer'), 'who')}<div><h1>${esc(Y.name)}</h1><p>${esc(Y.line || 'A post, a rope and a bit of time. That is all a good strike needs.')}</p></div></header>
      <div class="yd-r" role="group" aria-label="Which ring">${L.map((q) => { const n = this.left(q); return `<button data-uid="${esc(q.uid)}" class="${q === r ? 'sel' : ''}" aria-pressed="${q === r}">${medal(S.cls(q.id), this.ui.face(q.id, S.look(q)))}<span><b>${esc(S.ringName(q))}</b><small>${n ? `<i class="dots">${[0, 1, 2].map((i) => `<i class="${i < n ? 'on' : ''}"></i>`).join('')}</i>${n === 1 ? '1 drill left' : n + ' drills left'}` : 'Needs a rest'}</small></span></button>`; }).join('')}</div>
      <div class="yd-d">${Y.drills.map((d, i) => { const shut = d.locked || (!left ? 'It needs a rest first' : ''); return `<button class="drill plaque ${shut ? 'shut' : ''}" data-drill="${esc(d.id)}" aria-disabled="${!!shut}" ${!shut && !Y.drills.slice(0, i).some((q) => !q.locked) ? 'data-first' : ''}>${medal(shut ? 'none' : this.hue, icon(d.kind === 'power' && Y.cls ? 'c-' + Y.cls : SIGN[d.kind] || 'aim'))}<h2>${esc(d.name)}</h2><p>${esc(d.text || '')}</p><span class="yd-b">${prize(clamp(num(d.best), 0, 3))}<span>${shut ? esc(shut) : `${d.best ? 'Best: ' + WON[d.best].toLowerCase() : WON[0]}<small>${Math.round(num(d.secs, 35))} seconds</small>`}</span></span></button>`; }).join('')}</div>
      <p class="yd-s ${more ? 'more' : ''}" role="status">${more && left ? icon('up') : icon(left ? 'info' : 'rest')}<span>${esc(say)}</span></p></div>`;
  }
  left(r) { return clamp(num(this.g.training?.left?.(r.uid), 3), 0, 3); }
  mount(root) {
    this.root = root; const u = this.ui; root.addEventListener('click', async (e) => {
      const w = e.target.closest('[data-uid]'), d = e.target.closest('[data-drill]'); if (w) { if (w.dataset.uid === this.uid) return; this.uid = w.dataset.uid; u.pages.show('yard', { id: this.id }, true); u.keys.focus($(u.pages.body, `[data-uid="${this.uid}"]`), true); return; } if (!d) return; if (d.getAttribute('aria-disabled') === 'true') { u.sound('denied'); restart(d, 'no'); return; }
      let why; try { why = await this.g.training.start(this.id, d.dataset.drill, this.uid); } catch (x) { why = 'The yard is closed right now'; console.error('yard: ' + (x?.message || x)); } if (typeof why === 'string' && why) { u.sound('denied'); u.toast(why, { icon: 'info' }); }
    });
  }
}

/** What you see while a drill runs. */
export class Yard {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.on = false; }
  build(root) {
    this.el = el(`<div class="dr"><div class="dr-top"><span class="dr-c">${arc('clock', { w: 7, r: 44 })}<b></b></span><div class="dr-m"><p><b></b><em></em></p><div class="dr-b"><i class="fill"></i>${[1, 2, 3].map((n) => `<span data-n="${n}">${prize(n)}</span>`).join('')}</div></div></div>
      <div class="dr-3"></div><p class="dr-h"></p><div class="dr-l" aria-hidden="true"><i class="rail"></i><i class="due"></i>${'<span class="bt"></span>'.repeat(12)}<b class="dr-x"></b></div>
      <button class="btn small hit dr-q" tabindex="-1">Stop</button></div>`); this.card = el('<div class="dr-end plaque" role="status"></div>'); root.append(this.el, this.card); const q = (s) => $(this.el, s);
    this.n = { clock: q('.a-clock'), sec: q('.dr-c b'), name: q('.dr-m p b'), many: q('.dr-m em'), bar: q('.dr-b'), marks: $$(this.el, '.dr-b span[data-n]'), three: q('.dr-3'), hint: q('.dr-h'), line: q('.dr-l'), due: q('.due'), streak: q('.dr-x') }; this.pool = $$(this.el, '.bt').map((e) => ({ e, b: null, act: '', out: 0 }));
    q('.dr-q').addEventListener('pointerdown', (e) => { e.preventDefault(); this.g.training?.stop?.(); }); const b = this.g.bus; b.on('drill:start', () => { this.card.classList.remove('on'); }); b.on('drill:hit', (e) => this.beat(e)); b.on('drill:end', (e) => this.end(e)); b.on('device', () => { for (const o of this.pool) o.act = ''; });
  }
  sign(a) { const K = this.ui.keys; return K.dev === 'touch' ? icon({ attack: 'attack', dodge: 'dodge', guard: 'guard', jump: 'jump' }[a] || 'spark') : K.cap(a) || icon('spark'); }
  beat(e) { const g = num(e?.got), n = this.n.due; n.dataset.got = g > 1 ? 'best' : g > 0 ? 'ok' : 'miss'; restart(n, 'go'); const s = num(e?.streak); text(this.n.streak, s > 2 ? `${s} in a row` : ''); if (s > 2) restart(this.n.streak, 'up'); if (g > 0) this.g.input.rumble?.(g > 1 ? 0.35 : 0.2, 0.05); }
  update() {
    const N = this.g.training?.now || null, on = !!N && this.ui.current !== 'title'; if (on !== this.on) { this.on = on; cls(this.el, 'on', on); this.ui.root.toggleAttribute('data-drill', on); if (on) { this.at = 0; for (const o of this.pool) { o.b = null; cls(o.e, 'on', false); } text(this.n.streak, ''); this.el.dataset.cls = N.cls || 'light'; css(this.n.bar, '--v', 0); this.n.marks.forEach((m, i) => css(m, 'left', (num(N.medals?.[i], [0.4, 0.65, 0.85][i]) * 100) + '%')); this.hintT = 0; } } if (!on) return;
    const n = this.n, t = num(N.t), T = Math.max(1, num(N.time, 35)), go = N.phase === 'go', rest = go ? Math.max(0, T - t) : N.phase === 'done' ? 0 : T; text(n.name, N.name); setArc(n.clock, rest / T); text(n.sec, String(Math.ceil(rest))); cls(n.clock, 'late', go && rest < 6); const v = clamp(num(N.score)); css(n.bar, '--v', Math.round(v * 1000) / 10); for (let i = 0; i < 3; i++) cls(n.marks[i], 'on', v >= num(N.medals?.[i], 1)); text(n.many, N.goal > 0 ? `${Math.max(0, N.goal - num(N.left))} / ${N.goal}${N.word ? ' ' + N.word : ''}` : N.word || '');
    const c = N.phase === 'ready' ? N.count : go && t < 0.7 ? 0 : -1; if (this.cn !== c) { this.cn = c; text(n.three, c > 0 ? String(c) : c === 0 ? 'Go' : ''); if (c >= 0) restart(n.three, 'pop'); } const h = N.hint && (N.phase === 'ready' || t < 5) ? N.hint : ''; if (h) text(n.hint, h); cls(n.hint, 'on', !!h); this.beats(N, t);
  }
  /** Beats run along the line and are due inside the ring on its left end. */
  beats(N, t) {
    const L = N.beats || [], now = performance.now(); cls(this.n.line, 'on', L.length > 0 && N.phase !== 'done'); if (!L.length) return; while (this.at < L.length && L[this.at].at < t + SEE) { const o = this.pool.find(free); if (!o) break; const b = L[this.at++]; o.b = b; o.out = 0; if (o.act !== b.act) { o.act = b.act; html(o.e, this.sign(b.act)); o.e._h = null; } o.e.className = 'bt'; o.e._c = null; cls(o.e, 'on', true); }
    for (const o of this.pool) { const b = o.b; if (!b) continue; if (b.got && !o.out) { o.out = now + 320; cls(o.e, b.got > 1 ? 'b2' : b.got > 0 ? 'b1' : 'b0', true); } if ((o.out && now > o.out) || b.at < t - 0.9) { o.b = null; cls(o.e, 'on', false); continue; } if (!o.out) css(o.e, 'left', (HIT + clamp((b.at - t) / SEE, -0.13, 1) * (100 - HIT)).toFixed(2) + '%'); }
  }
  end(e) {
    if (!e || e.broken || e.left === true) { if (e) this.ui.toast('Drill stopped. Nothing is counted', { icon: 'info' }); return; } const S = this.ui.S, r = S.ring(e.uid), m = clamp(num(e.medal), 0, 3), k = SIDES.train, left = typeof e.left === 'number' ? e.left : this.g.training?.left?.(e.uid), n = this.card; n.dataset.cls = e.cls || (r ? S.cls(r.id) : 'none');
    n.innerHTML = `${prize(m, 'big')}<div><p class="over">${esc(e.name || 'Drill')}</p><h2>${m ? WON[m] : 'Not quite a medal'}</h2><p class="nums">${num(e.points) ? `<span class="pt" style="--k:${k.color}">${icon(k.icon)}+${Math.round(e.points)} growth</span>` : ''}${e.record ? `<span>${icon('trophy')}Your best so far</span>` : ''}</p><p class="note">${e.full ? 'Its circle is full.' : left ? `${left === 1 ? 'One more drill' : left + ' more drills'} before it needs a rest.` : 'It is tired now. Let it rest.'}</p></div>`; restart(n, 'on'); this.ui.root.toggleAttribute('data-prize', true); this.ui.sound(m ? 'medal' : 'ui_ok'); this.ui.cancel(this.endT); this.endT = this.ui.after(5.2, () => { n.classList.remove('on'); this.ui.root.removeAttribute('data-prize'); });
  }
}
const free = (o) => !o.b;
