// Looking after yourself on the trail: clothes that wear thin, feet that freeze, and hurts that slow you down until they heal.
import { WARDROBE } from './wardrobe.js';
import { GEAR, words } from './bag.js';
import { wearDown, patch, cond, state, dressed } from './tatter.js';
import { pic, el, left } from './board.js';
import { gifted } from './wardrobe.js';
import { kept } from './bond.js';
const $ = id => document.getElementById(id), clamp = (v, a, b) => Math.min(b, Math.max(a, v));
// How fast you meet the ground, in metres a second, before it hurts. A normal jump lands at 4.5.
export const SAFE = 7.4;
export const fallHurt = v => v <= SAFE ? 0 : Math.min(90, 6 + (v - SAFE) * 11);
// Slower when hurt, slower on numb feet, a little slower without boots. 1 is full speed.
export const pace = (life, feet, bare) => (1 - .5 * clamp((72 - life) / 72, 0, 1)) * (1 - .38 * clamp((55 - feet) / 55, 0, 1)) * (bare ? .92 : 1);
// Feet get cold without boots, on snow quickest. Per second.
export const feetChange = (bare, snow, T, fire) => fire ? 22 : bare ? (snow ? -2.1 : T < 4 ? -1.1 : T < 9 ? -.35 : 1.5) : 4;
const nameOf = k => (WARDROBE[k] || GEAR[k]).name;
export class Care {
  constructor(J) { this.J = J; this.g = J.g; this.far = 0; this.q = []; this.t = 0; this.show = 0; this.told = {}; this.paint(); }
  get S() { return this.g.save; }
  // Every moment on the trail, before the step: how fast can he go?
  before(w) { const t = this.S.trip, bare = !this.S.on.feet; this.J.wild.hush = (gifted(this.S.on, 'hush') ? .5 : 1) * (kept(t, 'gro', 'quiet') ? .78 : 1); w.pace = pace(t.life, t.feet ?? 100, bare); w.limp = clamp((74 - t.life) / 50, 0, 1) * .8 + clamp((45 - (t.feet ?? 100)) / 45, 0, 1) * .5; }
  after(dt, w, gone, T) {
    const t = this.S.trip, bare = !this.S.on.feet, snow = w.y > 335, was = t.feet ?? 100, g = this.g; this.time(dt); t.feet = clamp(was + dt * feetChange(bare, snow, T, w.rest), 0, 100);
    if (was >= 55 && t.feet < 55) this.note('feet', 'Your feet are going numb', bare ? 'You walk slower on numb feet. Put on boots, or warm them at a fire.' : 'You walk slower until they are warm.', 'none_feet'); if (t.feet <= 0 && bare && t.life > 22) { t.life = Math.max(22, t.life - dt * .9); if (!this.frost) { this.frost = 1; this.note('frost', 'Frostbite', 'Your bare feet are hurting you. Get to a fire.', 'none_feet'); } } if (t.feet > 40) this.frost = 0;
    if (was < 90 && t.feet >= 90 && this.cold) { this.cold = 0; g.tell('Your feet are warm again.', { s: 3 }); } if (t.feet < 55) this.cold = 1;
    this.far += gone; if (this.far > 3) { const A = g.air; this.wear(this.far, { rain: clamp(A.rain * (1 - A.white), 0, 1), run: w.v > 3.4 }); this.far = 0; }
    if (this.low !== undefined && t.life >= 99 && this.low < 72) { g.tell('You feel strong again.', { s: 3 }); this.low = undefined; } if (t.life < 72) this.low = Math.min(this.low === undefined ? 100 : this.low, t.life);
  }
  // Wear on everything he has on. Says so before anything breaks.
  wear(metres, o) { const S = this.S, gear = S.trip.gear, on0 = JSON.stringify(S.on), news = wearDown(S, gear, metres, o); if (JSON.stringify(S.on) !== on0) this.g.wear.dress(); else if (this.g.wear.rag) this.g.wear.rag(S.worn); for (const n of news) this.tell(n); if (news.length) { this.J.keep(); this.icons(); } return news; }
  tell({ k, slot, stage }) {
    const name = nameOf(k), need = words(patch(this.S, k)); if (stage === 1) this.note(k + 1, name + ': worn thin', 'Mend with ' + need + ' at a campfire.', k); if (stage === 2) this.note(k + 2, name + ': about to break!', 'Mend with ' + need + ' at a campfire.', k, 1);
    if (stage === 3) { const own = this.S.own.includes(k); this.note(k + 3, name + ': broken!', (own ? 'It is in your bag. Mend with ' + need + ' at a campfire.' : 'Sew a new one from leather at a campfire.') + (slot === 'feet' ? ' Bare feet get cold and slow you down.' : slot === 'top' || slot === 'legs' ? ' Only wool underwear is left between you and the weather.' : ''), k, 1); this.g.snd.fx('snap'); }
  }
  // Something hurt him. n: how much of 100. floor: it never takes him lower than this.
  hurt(n, why, floor = 0) {
    const t = this.S.trip, g = this.g; if (n < 1) return; const was = t.life; t.life = Math.max(Math.min(was, floor), was - n); g.snd.fx(n > 24 ? 'tumble' : 'landed'); g.snd.fx('gasp'); if (g.buzz) g.buzz(n > 24 ? 90 : 40); const e = $('hurt'); e.classList.remove('on'); void e.offsetWidth; e.style.setProperty('--n', clamp(.25 + n / 60, .3, 1).toFixed(2)); e.classList.add('on');
    if (t.life < 72 && t.life > 0) { const first = !this.S.told.includes('hurt'); if (first) this.S.told.push('hurt'); this.note('hurt', why === 'fall' ? 'That was a hard fall' : why === 'wall' ? 'You hit the rock' : 'You are hurt', first ? 'You walk slower until you heal. Eat until your food bar is full, or rest at a fire.' : t.food < 80 ? 'Fill your food bar to heal.' : 'You are healing.', '', n > 24 ? 1 : 0); } this.J.hud(true); return t.life;
  }
  // He came down hard. v: speed against the ground.
  landed(v) { const n = fallHurt(v) * (this.S.trip.guard ? .55 : 1), w = this.J.w; if (!n) return 0; this.wear(30 + n * 3, { flat: 1, only: ['feet', 'legs'] }); if (n > 12) { w.trip = .9; w.v *= .35; } return this.hurt(n, 'fall') <= 0 ? 'fall' : 0; }
  // A small torn card with a picture. One at a time.
  note(id, title, text, k, loud) { if (this.told[id] && this.t - this.told[id] < 25) return; this.told[id] = this.t || .01; this.q.push({ title, text, k, loud }); if (this.q.length > 4) this.q.shift(); }
  time(dt) { this.t += dt; const e = $('warnc'), busy = $('tell').classList.contains('on'); if (this.show > 0) { this.show -= dt; if (this.show <= 0 || busy) { if (this.show > 3 && this.n) this.q.unshift(this.n); this.show = 0; e.classList.remove('on'); this.gap = .5; } return; } if ((this.gap = (this.gap || 0) - dt) > 0 || !this.q.length || this.J.talking || busy) return; const n = this.n = this.q.shift(); e.replaceChildren(...(n.k ? [pic(n.k)] : []), (() => { const d = el('div'); d.append(el('b', '', n.title), el('p', '', n.text)); return d; })()); e.classList.toggle('loud', !!n.loud); e.classList.add('on'); this.show = n.loud ? 7 : 5.5; this.g.snd.fx(n.loud ? 'snap' : 'stick'); }
  // What to watch, always on the screen: arrows and cartridges, and clothes that are nearly gone.
  paint() { this.sig = ''; }
  icons() {
    const S = this.S, t = S.trip, b = t.bag, hunt = this.J.bow ? t.tool : '', bad = dressed(S, t.gear).filter(([, k]) => cond(S, k) < .2), bare = ['feet', 'legs', 'top'].filter(s => !S.on[s]), sig = [b.arrow, b.shot, hunt, t.gear.length, bad.map(q => q[1] + Math.round(cond(S, q[1]) * 25)), bare, (t.feet ?? 100) < 55].join(); if (sig === this.sig) return; this.sig = sig; const A = $('ammo'), R = $('ragged');
    A.replaceChildren(...[['bow', 'arrow'], ['rifle', 'shot']].filter(([g]) => t.gear.includes(g)).map(([g, k]) => { const s = el('span', (hunt === g ? 'on' : '') + (b[k] < 1 ? ' out' : b[k] < 3 ? ' few' : '')); s.append(pic(k), el('b', '', String(b[k] || 0))); s.setAttribute('aria-label', words({ [k]: b[k] || 0 }) + ' left'); s.setAttribute('role', 'img'); return s; }));
    R.replaceChildren(...bad.map(([, k]) => { const s = el('span'); s.append(pic(k), left(cond(S, k), '')); s.setAttribute('role', 'img'); s.setAttribute('aria-label', nameOf(k) + ', ' + state(cond(S, k)).toLowerCase()); return s; }), ...bare.map(q => { const s = el('span', 'bare' + (q === 'feet' && (t.feet ?? 100) < 55 ? ' cold' : '')); s.append(pic('none_' + q)); s.setAttribute('role', 'img'); s.setAttribute('aria-label', { feet: 'No boots', legs: 'No trousers', top: 'No jacket' }[q]); return s; }));
  }
  stop() { this.q = []; this.show = 0; $('warnc').classList.remove('on'); $('hurt').classList.remove('on'); }
}
