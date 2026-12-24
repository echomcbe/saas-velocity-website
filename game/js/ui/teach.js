// Learning by doing: one small card at a time, only when it is useful, gone as soon as you have done it once.
import { icon } from './icons.js';
import { arc, setArc, medal } from './art.js';
import { $, el, cls, clamp, num, esc } from './dom.js';

// id, sign, buttons, words, when(t) may it appear, how much is done 0..1. `t` is this Teach; t.n(event) counts events since the card came up.
const L = [
  ['look', 'camera', ['look'], 'Look around', (t) => t.fresh, (t) => t.turned / 260, 1],
  ['walk', 'run', ['move'], 'Walk', (t) => t.done.look && t.fresh, (t) => t.walked / 7, 1],
  ['run', 'run', ['sprint'], 'Hold to run', (t) => t.done.walk && t.fresh, (t) => t.ran / 1.1, 1],
  ['jump', 'jump', ['jump'], 'Jump. Near a wall it climbs', (t) => t.done.run && t.fresh, (t) => t.jumps, 1],
  ['hit', 'attack', ['attack'], 'Strike. Three in a row is a combo', (t) => t.foe, (t) => Math.max(t.n('strike'), t.n('press')) / 3],
  ['dodge', 'dodge', ['dodge'], 'Dodge just before the blow lands', (t) => t.foe && t.done.hit, (t) => t.n('dodge')],
  ['guard', 'guard', ['guard'], 'Hold to guard. At the last moment it throws the blow back', (t) => t.foe && t.done.dodge, (t) => t.n('guard')],
  ['lock', 'aim', ['lock'], 'Keep your eyes on one enemy', (t) => t.foe && t.done.guard && !t.g.player.lockTarget?.faced, (t) => (t.g.player.lockTarget && !t.g.player.lockTarget.faced ? 1 : 0)],
  ['call', 'throw', ['throw'], 'Throw the ring and the creature steps out', (t) => t.ring && !t.g.rings.out && !t.g.rings.companion, (t) => t.n('ring:throw')],
  ['wear', 'wear', ['wear'], 'Wear the ring and become the creature', (t) => t.ring && t.done.call, (t) => t.n('ring:wear')],
  ['power', 'spark', ['ability1', 'ability2', 'ability3', 'ability4'], 'Use an attack of your creature', (t) => t.foe && !!t.ui.S.partner, (t) => t.n('power')],
  ['swap', 'swap', ['swap1', 'swap2', 'swap3'], 'Change rings in the middle of a fight', (t) => t.foe && t.ui.S.body && t.ui.S.slot(0) && t.ui.S.slot(1) && t.done.power, (t) => t.n('swap')],
  ['form', 'transform', ['transform'], 'Your ring is full of light. Transform', (t) => t.g.rings?.charge >= 1 && (t.g.rings?.bestForm?.() || 0) > 0 && !t.g.rings.form, (t) => t.n('ring:transform')],
  ['map', 'map', ['map'], 'Open the map. The gold diamond is where you are wanted', (t) => t.calm && !!t.g.story?.objective?.pos && t.done.walk, (t) => t.n('open:map')],
  ['care', 'care', ['care'], 'Feed your creature, let it rest, play with it', (t) => t.calm && t.ui.S.owned.some((r) => num(r.hunger) > 55), (t) => t.n('open:care')],
  ['order', 'follow', ['orders'], 'Hold to give your creature an order', (t) => t.calm && !!t.g.rings?.companion && t.done.call && t.playing > 90, (t) => t.n('orders')],
  ['tool', 'bow', ['tool'], 'Take another tool in your hand', (t) => t.calm && t.tools > 1, (t) => t.n('tool')],
  ['bow', 'bow', ['guard', 'attack'], 'Aim, draw the bow, let go', (t) => t.g.survival?.tool === 'bow' && !t.foe, (t) => t.n('shot') + t.n('hunt')],
  ['rod', 'rod', ['attack'], 'Hold to cast far, let go. Pull when the float goes down', (t) => t.g.survival?.tool === 'rod' && !t.foe, (t) => t.n('catch')],
  ['eat', 'hunger', ['pack'], 'You are getting hungry. Eat something from your bag', (t) => t.calm && num(t.g.survival?.food, 100) < 38, (t) => t.n('eat')],
  ['camp', 'fire', ['camp'], 'Make a camp to cook and sleep', (t) => t.calm && t.done.walk && t.playing > 60 && (num(t.g.world?.hour, 12) > 19 || num(t.g.survival?.rest, 100) < 35) && !t.inTown, (t) => t.n('camp') + t.n('sleep')],
  ['build', 'build', ['build'], 'Build something of your own here', (t) => t.calm && t.canBuild && t.playing > 120, (t) => t.n('build')],
];
const FIGHT = new Set(['hit', 'dodge', 'guard', 'lock', 'call', 'wear', 'power', 'swap', 'form']);
export class Teach {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.done = {}; this.tries = {}; this.count = {}; this.turned = this.walked = this.ran = this.jumps = 0; this.wait = 2; this.playing = 0; this.tools = 1; }
  build(root) {
    this.el = el(`<div class="teach" role="status"><span class="te-ring">${arc('t', { w: 7, r: 43 })}<span class="te-i"></span></span><div><span class="te-k"></span><p></p></div></div>`); root.append(this.el); this.n = { ring: $(this.el, '.arc'), i: $(this.el, '.te-i'), k: $(this.el, '.te-k'), p: $(this.el, 'p') };
    const b = this.g.bus, me = (a) => a && (a === this.g.player || a === this.ui.S.partner), add = (n) => { this.count[n] = (this.count[n] || 0) + 1; }; b.on('*', (n, e) => { switch (n) { case 'hit': if (me(e?.from)) add('strike'); break; case 'dodge': case 'guard': if (me(e?.actor)) add(n); break; case 'cast': if (me(e?.actor)) add('power'); break; case 'menu:open': add('open:' + e?.name); break; case 'tool': this.tools++; add('tool'); break; case 'ring:throw': case 'ring:wear': case 'ring:transform': case 'catch': case 'hunt': case 'eat': case 'camp': case 'sleep': case 'shot': case 'swap': case 'orders': add(n); break; case 'ring:swap': case 'ring:select': if (this.g.combat?.inFight) add('swap'); break; case 'build:place': case 'build:open': this.canBuild = true; add('build'); break; case 'item': if (/bow|rod|axe|pick|hammer/.test(e?.id || '')) { this.tools++; if (/hammer|axe/.test(e.id)) this.canBuild = true; } break; case 'device': this.keys(); break; case 'fight:start': if (!this.done.hit || !this.done.dodge) { if (this.now && !FIGHT.has(this.now[0])) { this.now = null; this.el.classList.remove('on'); } this.wait = Math.min(this.wait, 0.2); } break; } });
  }
  n(e) { return (this.count[e] || 0) - (this.from?.[e] || 0); }
  start(fresh) { this.fresh = !!fresh || !this.done.jump; this.wait = fresh ? 3.5 : 6; this.old = null; this.playing = 0; }
  again(id) { delete this.done[id]; delete this.tries[id]; this.show(L.find((l) => l[0] === id)); }
  keys() { if (this.now) this.n2 && (this.n.k.innerHTML = [...new Set(this.now[2].map((k) => this.ui.keys.cap(k)))].map((k) => `<span class="key">${k}</span>`).join('')); }
  show(l) { if (!l) return; this.now = l; this.n2 = true; this.from = { ...this.count }; this.turned = this.walked = this.ran = this.jumps = 0; this.old = null; this.up = 0; this.n.i.innerHTML = icon(l[1]); this.keys(); this.n.p.textContent = l[3]; setArc(this.n.ring, 0); this.el.classList.remove('ok'); this.el.classList.add('on'); this.ui.sound('hint'); }
  hide(ok) { const l = this.now; if (!l) return; this.now = null; if (ok) { this.done[l[0]] = 1; setArc(this.n.ring, 1); this.el.classList.add('ok'); this.ui.sound('hint_ok'); this.ui.after(0.75, () => { if (!this.now) this.el.classList.remove('on'); }); this.wait = l[6] ? 1.3 : l[0] === 'hit' ? 0.7 : 2.2; } else { this.el.classList.remove('on'); this.tries[l[0]] = (this.tries[l[0]] || 0) + 1; if (this.tries[l[0]] > 2) this.done[l[0]] = 1; this.wait = 14; } }
  update(dt) {
    const g = this.g, p = g.player, I = g.input, H = g.settings.v.hints !== false; if (!p?.pos || this.ui.root.hasAttribute('data-cine')) return; this.playing += dt; this.foe = !!(g.combat?.inFight || g.combat?.foe); this.calm = !this.foe; this.ring = !!this.ui.S.slot(g.rings?.active | 0); this.inTown = /city|village/.test(this.ui.wmap?.all?.find((q) => (q.kind === 'city' || q.kind === 'village') && Math.hypot(q.x - p.pos.x, q.z - p.pos.z) < q.r)?.kind || '');
    this.turned += Math.abs(I.look.x) + Math.abs(I.look.y) * 0.6; if (I.hit('jump')) this.jumps++; if (I.hit('attack')) this.count.press = (this.count.press || 0) + 1; if (this.old) { const d = Math.hypot(p.pos.x - this.old[0], p.pos.z - this.old[1]); if (d < 3) this.walked += d; if (I.is('sprint') && d > 0.02) this.ran += dt; this.old[0] = p.pos.x; this.old[1] = p.pos.z; } else this.old = [p.pos.x, p.pos.z];
    if (this.foe && this.now && !FIGHT.has(this.now[0])) { this.now = null; this.el.classList.remove('on'); this.wait = this.done.hit && this.done.dodge ? 1 : 0.2; return; } // a walk lesson can wait until the fight is over
    if (this.g.combat?.boss || this.g.training?.now || this.g.arena?.match) { if (this.now) { this.now = null; this.el.classList.remove('on'); } this.wait = 3; return; }
    if (this.now) { this.up += dt; const l = this.now; let k = 0; try { k = clamp(num(+l[5](this))); } catch (e) { k = 0; } setArc(this.n.ring, k); if (k >= 1) this.hide(true); else if (this.up > (l[6] ? 60 : FIGHT.has(l[0]) ? 7 : 16) || (!l[6] && this.up > 3 && !l[4](this))) this.hide(false); return; }
    if ((this.wait -= dt) > 0 || !H) return; this.wait = 0.4; if (this.ui.hud.toasts.length > 2 && !this.foe) return; for (const l of L) { if (this.done[l[0]] || (this.foe && !FIGHT.has(l[0]))) continue; let ok = false; try { ok = l[4](this); } catch (e) { ok = false; } if (ok) { this.show(l); return; } }
  }
}
export { esc, medal, cls };
