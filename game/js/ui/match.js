// Three against three: both teams on top of the screen, the rings that can come in, the clock, and the result.
// Reads arena.match: the engine's Match itself, or anything that wraps it as {engine} with `me` = 0 or 1 for our side.
import { icon } from './icons.js';
import { arc, setArc, medal } from './art.js';
import { thing } from './things.js';
import { $, $$, el, esc, text, html, css, cls, clamp, num, cap, restart, share } from './dom.js';

const tenth = (v) => Math.round(clamp(v) * 1000) / 10;
export class MatchHud {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; }
  build(root) {
    const side = (s) => `<div class="mt-side s${s}"><div class="mt-act">${medal('none', '')}<div class="mt-main"><div class="mt-name"><b></b><span class="mt-e"></span></div><div class="bar hp"><i class="lag"></i><i class="gray"></i><i class="fill"></i></div><div class="mt-two"><div class="bar en"><i class="fill"></i></div></div></div></div><div class="mt-team">${[0, 1, 2].map((i) => `<span class="mt-r" data-i="${i}">${medal('none', '')}${arc('life', { w: 7 })}</span>`).join('')}</div></div>`;
    this.el = el(`<div class="mt">${side(0)}<div class="mt-mid">${arc('clock', { w: 5, r: 45 })}<b></b></div>${side(1)}<div class="mt-say"></div></div>`); root.append(this.el); this.sides = [0, 1].map((s) => { const e = $(this.el, '.s' + s), q = (k) => $(e, k); return { e, med: q('.mt-act .medal'), in: q('.mt-act .in'), name: q('.mt-name b'), eff: q('.mt-e'), hp: q('.bar.hp'), gray: q('.gray'), en: q('.bar.en'), team: $$(e, '.mt-r').map((m) => ({ m, med: $(m, '.medal'), in: $(m, '.in'), life: $(m, '.a-life') })) }; }); this.time = $(this.el, '.mt-mid b'); this.clock = $(this.el, '.a-clock'); this.say = $(this.el, '.mt-say');
    const b = this.g.bus; b.on('match:start', (e) => this.start(e)); b.on('match:end', (e) => this.end(e)); b.on('match:swap', (e) => { const s = this.sides[(e?.side ?? 0) ^ (this.me || 0)]; if (s) restart(s.e, 'swap'); }); b.on('match:say', (e) => this.word(e?.text, e?.cls));
  }
  get M() { const m = this.g.arena?.match; return m ? m.engine || m.match || m : null; }
  start(e) { this.me = this.g.arena?.match?.me ?? e?.me ?? 0; this.word(e?.title || 'Three against three', 'light'); }
  word(t, c) { if (!t) return; this.say.textContent = t; this.say.dataset.cls = c || 'none'; restart(this.say, 'on'); }
  update() {
    const M = this.M, on = !!M?.sides && M.phase !== 'over' && this.ui.current !== 'title'; if (on !== this.on) { this.on = on; cls(this.el, 'on', on); this.ui.root.toggleAttribute('data-match', on); if (on) { this.me = this.g.arena?.match?.me ?? 0; for (const s of this.sides) { s.k = null; s.hp.classList.add('still'); } } } if (!on) return;
    for (let i = 0; i < 2; i++) {
      const v = this.sides[i], s = M.sides[i ? 1 - this.me : this.me], a = s?.active; if (!a) continue; const k = a.id + a.slot; if (v.k !== k) { v.k = k; v.med.dataset.cls = v.e.dataset.cls = a.cls; html(v.in, this.ui.face(a.id, this.ui.S.look(a))); text(v.name, cap(a.name)); v.hp.classList.add('still'); css(v.hp, '--v', tenth(a.hp / a.maxHp)); void v.hp.offsetWidth; v.hp.classList.remove('still'); restart(v.e, 'swap'); const foe = M.sides[i ? this.me : 1 - this.me]?.active, q = foe ? this.S.effect(a.cls, foe.cls) : 1; html(v.eff, q > 1.2 ? icon('up') + 'Hits harder' : q < 0.8 ? icon('down') + 'Hits softer' : ''); v.eff.className = 'mt-e ' + (q > 1.2 ? 'up' : q < 0.8 ? 'down' : ''); if (this.last !== foe?.cls) { this.last = foe?.cls; } }
      css(v.hp, '--v', tenth(a.hp / a.maxHp)); css(v.gray, '--g', tenth((a.hp + num(a.gray)) / a.maxHp)); css(v.en, '--v', tenth(a.energy / (a.maxEnergy || 100))); for (let j = 0; j < 3; j++) { const o = v.team[j], f = s.team?.[j]; cls(o.m, 'none', !f); if (!f) continue; const fk = f.id + f.stage + (f.risen ? 'r' : ''); if (o.k !== fk) { o.k = fk; o.med.dataset.cls = f.cls; html(o.in, this.ui.face(f.id, this.ui.S.look(f))); } setArc(o.life, f.hp / f.maxHp); cls(o.m, 'on', f === a); cls(o.m, 'out', !f.alive); }
    }
    const T = num(M.rules?.time, 240), t = Math.max(0, num(M.clock)); text(this.time, M.phase === 'intro' ? String(Math.max(1, Math.ceil(num(M.phaseT)))) : t >= 60 ? `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}` : String(Math.ceil(t))); setArc(this.clock, t / T); cls(this.el, 'late', t < 20 && M.phase !== 'intro'); void share; void clamp;
  }
  end(e) {
    const won = e?.won, u = this.ui, r = e?.result || e || {}, tie = won === null || r.draw; const T = r.tally || this.M?.sides?.[this.me || 0]?.tally || {}, gifts = this.S.pairs(r.reward || r.rewards), P = u.battle.n.won; P.className = 'won mtw'; P.dataset.cls = won ? 'light' : 'dark'; P.innerHTML = `<div class="w-ros"></div><div class="w-body"><p class="w-over">${esc(r.foe ? 'Against ' + (r.foe.name || r.foe) : 'Team battle')}</p><h1>${tie ? 'A draw' : won ? 'You win' : 'They win this one'}</h1><p class="w-sub">${tie ? 'Nobody gave up a single step.' : won ? 'Three rings, one team.' : 'Look at what beat you, then change one ring and try again.'}</p><p class="w-line">${[['perfect', 'perfect dodges and guards'], ['swaps', 'swaps'], ['links', 'chain hits']].filter(([k]) => T[k] !== undefined).map(([k, t]) => `<span>${T[k]} ${t}</span>`).join('')}</p>${gifts.length ? `<ul class="gifts">${gifts.map(([id, n]) => `<li>${thing(id, this.S.item(id) || {})}${esc(this.S.itemName(id))}${n > 1 ? ` × ${n}` : ''}</li>`).join('')}</ul>` : ''}</div>`; restart(P, 'on'); u.sound(won ? 'victory' : 'loss'); u.after(5, () => P.classList.remove('on'));
  }
}
export { MatchHud as Match };
