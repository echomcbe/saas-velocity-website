// How a ring grows, for the eyes: the circle of four colours (training, battles, tasks, finds), its page in the ring bag, the quiet arc beside the medallions while you play,
// and the three relics of a legendary. The numbers come from rings.growth and rings.canRise; everything here also survives without them.
import { icon } from './icons.js';
import { medal } from './art.js';
import { thing } from './things.js';
import { $, el, esc, num, clamp, cls, css, restart } from './dom.js';

export const SIDES = { train: { name: 'Training', icon: 'aim', color: '#f6b23c', word: 'training' }, battle: { name: 'Battles', icon: 'attack', color: '#f2635f', word: 'battles' }, task: { name: 'Tasks', icon: 'hammer', color: '#58b9ec', word: 'tasks' }, find: { name: 'Finds', icon: 'star', color: '#b793f5', word: 'finds' } };
const KIND = Object.keys(SIDES), R = 50, LEN = 1000, turn = (k) => (k * 360 - 90).toFixed(2);

/** One circle: its whole length is what the ring needs, the four colours lie one behind the other. `fine` = the thin one round a picture. */
export function circle(fine) {
  return `<svg class="gc ${fine ? 'fine' : ''}" viewBox="0 0 120 120" aria-hidden="true"><circle class="gc-b" cx="60" cy="60" r="${R}"/><g class="gc-s">${KIND.map((k) => `<circle data-k="${k}" cx="60" cy="60" r="${R}" pathLength="${LEN}" stroke="${SIDES[k].color}"/>`).join('')}</g>${fine ? '' : `<circle class="gc-r" cx="60" cy="60" r="57" pathLength="${LEN}"/><path class="gc-n" d="M60 -0.6L62.6 5.8H57.4Z"/><g class="gc-e">${KIND.map((k) => `<circle data-e="${k}" cx="60" cy="${60 - R}" r="2.7"/>`).join('')}</g>`}</svg>`;
}
/** Puts the numbers of growth.state into a circle. pick = the colour whose limit is shown on the outside. */
export function setCircle(svg, G, pick) {
  if (!svg) return; const need = Math.max(1, num(G?.need, 1)); let at = 0; for (const p of G?.parts || []) {
    const s = svg.querySelector(`[data-k="${p.kind}"]`); if (!s) continue; const l = num(p.have) / need; s.style.strokeDasharray = `${(l * LEN).toFixed(1)} ${LEN * 2}`; s.style.transform = `rotate(${turn(at)}deg)`; s.style.opacity = l > 0.001 ? 1 : 0; s.classList.toggle('pick', pick === p.kind);
    const e = svg.querySelector(`[data-e="${p.kind}"]`); if (e) { e.style.transform = `rotate(${((at + l) * 360).toFixed(2)}deg)`; e.classList.toggle('on', num(p.have) >= num(p.cap, 1e9)); }
    const r = svg.querySelector('.gc-r'); if (r && pick === p.kind) { const w = Math.min(num(p.cap) / need, 1 - at); r.style.strokeDasharray = `${(w * LEN).toFixed(1)} ${LEN * 2}`; r.style.transform = `rotate(${turn(at)}deg)`; r.style.stroke = SIDES[pick].color; svg.querySelector('.gc-n').style.transform = `rotate(${((at + w) * 360).toFixed(2)}deg)`; }
    at += l;
  }
  svg.classList.toggle('full', !!G && num(G.have) >= need);
}
export const growth = (g, r) => { if (!r) return null; try { const s = g.rings?.growth?.state?.(r.uid); return s?.parts ? s : null; } catch (e) { return null; } };
/** The class finds in the bag that this ring can eat: own class first. */
export function finds(ui, r) { const G = ui.g.rings?.growth, S = ui.S, c = S.cls(r.id), L = G?.finds || Object.entries(ui.g.data.growth?.finds || {}).map(([k, f]) => ({ ...f, cls: k })); return L.map((f) => ({ ...f, own: f.cls === c, n: S.count(f.id) })).filter((f) => f.own || f.n > 0).sort((a, b) => b.own - a.own); }
/** What would help most right now: something in the bag, then the side with the most room left. */
export function best(ui, r, G) {
  const open = G.parts.filter((p) => num(p.have) < num(p.cap)), f = open.find((p) => p.kind === 'find'), own = f && finds(ui, r).find((q) => q.own && q.n > 0); if (own) return { kind: 'find', text: `You carry a ${own.name}. Feed it to ${ui.S.ringName(r)} now.` };
  const T = ui.g.training, tired = typeof T?.left === 'function' && !T.left(r.uid), left = (p) => (num(p.cap) - num(p.have)) * (p.kind === 'train' && tired ? 0.2 : p.kind === 'find' ? 0.7 : 1); open.sort((a, b) => left(b) - left(a)); return open.length ? { kind: open[0].kind, text: open[0].tip || '' } : { kind: null, text: '' };
}

/** The page of the circle inside the ring bag. */
export class GrowView {
  constructor(page) { this.page = page; this.ui = page.ui; this.g = page.g; }
  html(r, c) {
    const S = this.ui.S, G = (this.G = growth(this.g, r)), d = S.creature(r.id), nx = clamp(num(r.stage, 1) + 1, 2, 3); this.uid = r.uid; this.pick = null; if (!G) return '';
    return `<div class="r-card gw" data-cls="${c}"><header><div><h2>${esc(S.ringName(r))}</h2><p>Stage ${r.stage}. When this circle is full it can grow to stage ${nx}.</p></div><button class="btn small" data-act="ring">${icon('back')}Back</button></header>
      <div class="gw-m"><div class="gw-c" role="img" aria-label="${Math.round(G.have)} of ${G.need} points">${circle()}<div class="gw-in"><i class="halo"></i>${this.ui.figure(d.id, nx, 'shade')}</div><p class="gw-n"><b>${Math.round(G.have)}</b> of ${G.need}</p></div>
      <div class="gw-rows" role="group" aria-label="Four ways to grow">${G.parts.map((p) => { const q = SIDES[p.kind]; return `<button data-side="${p.kind}" style="--k:${q.color}">${icon(q.icon)}<span><b>${q.name}</b><small></small></span><i class="gw-l"></i></button>`; }).join('')}</div></div>
      <p class="gw-t" role="status"></p><div class="gw-f"></div><div class="row gw-a"></div></div>`;
  }
  mount(box) { this.box = box; if (this.G) this.draw(); }
  draw() {
    const S = this.ui.S, r = S.ring(this.uid), G = (this.G = growth(this.g, r)), box = this.box; if (!r || !G) return; const B = best(this.ui, r, G), full = G.have >= G.need, pick = full ? null : this.pick || B.kind, svg = $(box, '.gc'); setCircle(svg, G, pick); cls(svg, 'aim', !!pick); const k = clamp(G.have / G.need); css($(box, '.gw-in'), '--k', k.toFixed(3)); $(box, '.gw').classList.toggle('full', full); $(box, '.gw').classList.toggle('ready', !!G.ready); $(box, '.gw-n b').textContent = Math.round(G.have);
    for (const p of G.parts) { const n = $(box, `[data-side="${p.kind}"]`), top = p.have >= p.cap; $(n, 'small').textContent = top ? 'Full' : `${Math.round(p.have)} of ${p.cap}`; css($(n, '.gw-l'), '--f', (clamp(p.have / p.cap) * 100).toFixed(1) + '%'); n.classList.toggle('top', top); n.classList.toggle('sel', pick === p.kind); }
    const own = G.parts.find((p) => p.kind === this.pick); $(box, '.gw-t').textContent = G.ready ? 'The circle is full. You choose the moment.' : full ? G.why || 'The circle is full.' : own && this.pick !== B.kind ? own.tip : B.text;
    const room = G.parts.find((p) => p.kind === 'find'), F = full || !room || room.have >= room.cap ? [] : finds(this.ui, r).slice(0, 4); $(box, '.gw-f').innerHTML = F.map((f) => `<button data-find="${esc(f.id)}" class="${f.own ? 'mine' : ''} ${f.n ? '' : 'none'}" aria-disabled="${!f.n}">${thing(f.id, { ...S.item(f.id), name: f.name })}<span><b>${esc(f.name)}</b><small>${f.n ? `${f.own ? 'Its own class, 12 points' : '5 points'}. You have ${f.n}` : 'None in your bag'}</small></span></button>`).join('');
    $(box, '.gw-a').innerHTML = `${G.ready ? `<button class="btn gold big" data-act="evolve">${icon('stages')}Let it grow</button>` : ''}`; $(box, '[data-lead]')?.removeAttribute('data-lead'); ($(box, '[data-act=evolve]') || $(box, '[data-find]:not(.none)') || $(box, '[data-side].sel') || $(box, '[data-side]'))?.setAttribute('data-lead', '');
  }
  side(k) { if (this.pick === k) return; this.pick = k; this.draw(); }
  feed(id) { const f = this.g.rings?.growth; if (this.ui.S.count(id) < 1) { this.ui.sound('denied'); this.pick = 'find'; this.draw(); return; } const n = num(f?.feed?.(this.uid, id)); if (n > 0) { this.pick = 'find'; restart($(this.box, '.gw-c'), 'fed'); } this.draw(); this.ui.keys.focus($(this.box, `[data-find="${id}"]`) || $(this.box, '[data-act]'), true); }
}

// ---------- the relics of a legendary ----------
/** [{id, name, region, hint, have}] whatever the ring system knows so far. */
export function relics(ui, d, r) { const q = r ? rises(ui.g, r) : null, L = q?.relics?.length ? q.relics : d?.risen?.relics || [], K = ui.g.rings; return L.map((x) => ({ ...x, veil: !!d?.mythic, have: x.have ?? !!(K?.relics?.has?.(x.id) ?? (ui.S.count(x.id) > 0 || r?.risen)) })); }
export const rises = (g, r) => { try { return g.rings?.canRise?.(r.uid) || null; } catch (e) { return null; } };
/* what the mythical beings are waiting for has no name until you hold it: only half a sentence that somebody once said */
export const relicRows = (L) => `<ul class="rel">${L.map((x) => x.veil && !x.have ? `<li class="veil"><span class="seat"></span><div><p>${esc(x.hint || '')}</p></div></li>` : `<li class="${x.have ? 'got' : ''}"><span class="seat">${thing(x.id, { name: x.name, relic: true })}</span><div><b>${esc(x.name)}</b><p>${x.have ? 'Found.' : `${x.region ? `<em>${esc(x.region)}.</em> ` : ''}${esc(x.hint || '')}`}</p></div></li>`).join('')}</ul>`;

/** While you play: a thin arc fills beside the medallion for two seconds. A full circle glows quietly until you let the ring grow. */
export class Grown {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.wait = []; this.done = []; this.ready = [false, false, false]; this.t = 0; this.last = -99; }
  build() {
    const H = this.ui.hud, b = this.g.bus, mk = (into) => { const e = el(`<span class="gl" aria-hidden="true"><svg viewBox="0 0 100 100"><circle class="b" cx="50" cy="50" r="47"/><circle class="f" cx="50" cy="50" r="47" pathLength="${LEN}"/></svg><em></em></span>`); into.append(e); return { e, f: $(e, '.f'), n: $(e, 'em'), end: 0 }; };
    this.at = H.slots.map((o) => mk(o.m)); this.chip = el(`<div class="gchip" aria-hidden="true">${medal('none', '')}</div>`); H.n.chain.append(this.chip); this.side = mk(this.chip); this.side.med = $(this.chip, '.medal'); this.side.in = $(this.chip, '.in');
    b.on('grow', (e) => { if (!e?.uid || this.ui.current) return; const q = this.wait.find((w) => w.uid === e.uid); if (q) { q.have = num(e.have); q.add += num(e.add); q.kind = e.kind; } else this.wait.push({ uid: e.uid, id: e.id, kind: e.kind, add: num(e.add), was: num(e.was), have: num(e.have), need: num(e.need, 100) }); if (this.wait.length > 12) this.wait.shift(); });
    b.on('grow:ready', (e) => { if (e?.uid && !this.done.includes(e.uid)) this.done.push(e.uid); }); for (const n of ['evolve', 'rise']) b.on(n, (e) => { const r = this.ui.S.ring(e?.uid); if (r) this.ui.form(r.id, r); this.t = 0; });
    b.on('relic', (e) => this.ui.toast(`${e?.name || 'A relic'}. ${num(e?.n, 1)} of ${num(e?.of, 3)} for ${this.ui.S.stageName(this.ui.S.creature(e?.creature), 3) || 'a legendary'}`, { pic: thing(e?.id, { name: e?.name, relic: true }), kind: 'great', time: 6 }));
  }
  get busy() { const g = this.g; return !!(g.combat?.inFight || g.combat?.boss || g.training?.now || g.rings?.busy || g.arena?.match || this.ui.battle?.n?.won?.classList.contains('on') || this.ui.yard?.card?.classList.contains('on') || this.ui.current || this.ui.root.hasAttribute('data-cine')); }
  show(o, q) { const k = SIDES[q.kind] || SIDES.battle, u = this.ui, set = (v) => { o.f.style.strokeDasharray = `${(clamp(v / q.need) * LEN).toFixed(1)} ${LEN * 2}`; }; o.e.style.setProperty('--k', k.color); o.n.innerHTML = `${icon(k.icon)}+${q.add}`; o.f.style.transition = 'none'; set(q.was); void o.e.offsetWidth; o.f.style.transition = ''; set(q.have); o.e.classList.add('on'); o.end = u.time + 2.3; }
  update(dt) {
    const u = this.ui, S = u.S, R = this.g.rings; if (!this.at || !R) return; for (const o of this.at) if (o.end && u.time > o.end) { o.end = 0; o.e.classList.remove('on'); } if (this.side.end && u.time > this.side.end) { this.side.end = 0; this.side.e.classList.remove('on'); this.chip.classList.remove('on'); }
    if ((this.t -= dt) <= 0) { this.t = 0.5; for (let i = 0; i < 3; i++) { const r = S.slot(i), on = !!r && !!R.canEvolve?.(r); this.ready[i] = on; cls(u.hud.slots[i].m, 'grown', on); } }
    if ((!this.wait.length && !this.done.length) || this.busy) return; while (this.wait.length) { const q = this.wait.shift(), i = (R.equipped || []).indexOf(q.uid); if (i >= 0 && i < 3) this.show(this.at[i], q); else if (u.time - this.last > 8) { const r = S.ring(q.uid); if (!r) continue; this.last = u.time; this.side.med.dataset.cls = S.cls(r.id); this.side.in.innerHTML = u.face(r.id, S.look(r)); this.chip.classList.add('on'); this.show(this.side, q); } }
    if (this.done.length) { const r = S.ring(this.done.shift()); if (r) u.toast(`${S.ringName(r)} is ready to grow. Open your rings`, { id: r.id, kind: 'great', time: 6 }); }
  }
}
