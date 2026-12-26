// What you see while playing: life and stamina, the attacks, the three rings, the compass, the goal, prompts and small messages.
import { icon, has, iconImage } from './icons.js';
import { arc, setArc, medal, emblem } from './art.js';
import { thing } from './things.js';
import { KIND } from './state.js';
import { heroName } from './label.js';
import { $, $$, el, esc, text, html, css, cls, data, clamp, restart, meters, share, num, cap } from './dom.js';

const TAU = Math.PI * 2, wrap = (a) => { a %= TAU; return a > Math.PI ? a - TAU : a < -Math.PI ? a + TAU : a; };
const STATUS = { burn: ['c-fire', 'Burning', 'fire'], soak: ['c-water', 'Soaked', 'water'], chill: ['c-ice', 'Chilled', 'ice'], freeze: ['c-ice', 'Frozen', 'ice'], crush: ['c-earth', 'Crushed', 'earth'], root: ['c-leaf', 'Rooted', 'leaf'], hex: ['c-magic', 'Hexed', 'magic'], lift: ['c-sky', 'Lifted', 'sky'], shock: ['c-electric', 'Shocked', 'electric'], charm: ['c-fairy', 'Charmed', 'fairy'], venom: ['c-poison', 'Poisoned', 'poison'], shade: ['c-dark', 'Shaded', 'dark'], dazzle: ['c-light', 'Dazzled', 'light'], shield: ['shield', 'Shielded', 'none'], buff: ['buff', 'Stronger', 'light'] };
const TOOL = { gauntlet: ['gauntlet', 'Gauntlet'], bow: ['bow', 'Bow'], rod: ['rod', 'Fishing rod'], axe: ['axe', 'Axe'], pick: ['pick', 'Pickaxe'], hammer: ['hammer', 'Hammer'] };
const LETTERS = [['N', 0], ['E', 90], ['S', 180], ['W', 270]];

export class Hud {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; this.t = 0; this.marks = []; this.toasts = []; this.held = []; this.imgs = new Map(); this.shown = null; this.goalKey = ''; }

  build(root) {
    const K = this.ui.keys;
    this.el = el(`<div class="hud">
      <div class="shade-t"></div><div class="shade-b"></div>
      <section class="vitals" aria-label="Your health">
        <div class="face">${medal('none', icon('person'), 'big')}${arc('charge', { from: 215, span: 290, w: 4.6 })}<b class="lv"></b></div>
        <div class="gauges"><div class="who"><span class="name"></span><span class="states"></span></div>
          <div class="g-row r-hp">${icon('hp')}<div class="bar hp"><i class="lag"></i><i class="fill"></i><b class="n"></b></div></div><div class="g-row r-st">${icon('run')}<div class="bar st"><i class="fill"></i></div></div><div class="g-row r-en">${icon('spark')}<div class="bar en"><i class="fill"></i></div></div></div>
        <div class="ftime" role="status">${icon('transform')}<b></b></div>
        <div class="needs"><span class="nd nd-food">${arc('n', { w: 11, r: 42 })}${icon('hunger')}<em></em></span><span class="nd nd-rest">${arc('n', { w: 11, r: 42 })}${icon('rest')}<em></em></span></div>
      </section>
      <button class="tool hit" tabindex="-1" aria-label="Tool">${medal('none', '')}<b class="ammo"></b><span class="key" data-key="tool">${K.cap('tool')}</span><em class="t-word"></em></button>
      <button class="tool pow off hit" tabindex="-1" aria-label="What this creature can do out here">${medal('none', '')}${arc('left', { w: 5 })}<span class="key" data-key="power">${K.cap('power') || '<kbd>Z</kbd>'}</span><em class="t-word"></em></button>
      <section class="kit" aria-label="Attacks">${[0, 1, 4, 2, 3].map((i) => `<button class="move hit m${i}${i === 4 ? ' fin' : ''}" data-i="${i}" tabindex="-1"><span class="plate">${medal('none', '')}<span class="cd"></span><b class="sec"></b>${arc('ready', { w: 4 })}</span><span class="cost"></span><span class="key" data-key="${i === 4 ? 'transform' : 'ability' + (i + 1)}">${K.cap(i === 4 ? 'transform' : 'ability' + (i + 1))}</span></button>`).join('')}<div class="said"></div></section>
      <section class="chain" aria-label="Your rings">${[0, 1, 2].map((i) => `<button class="slot hit" data-i="${i}" tabindex="-1">${medal('none', '')}${arc('life', { w: 5 })}${arc('fuel', { w: 3.4, r: 41 })}${arc('turn', { w: 6, r: 38 })}${arc('fresh', { w: 3, r: 47 })}<span class="eyes"><i></i><i></i></span><span class="wants"></span><span class="rx"></span><span class="cs"></span><span class="pips"></span><span class="key sk" data-key="swap${i + 1}">${K.cap('swap' + (i + 1))}</span></button>`).join('<i class="link"></i>')}<div class="does"><span data-do="throw"><span class="key" data-key="throw">${K.cap('throw')}</span><em>Call</em></span><span data-do="wear"><span class="key" data-key="wear">${K.cap('wear')}</span><em>Wear</em></span><span data-do="nextRing"><span class="key" data-key="nextRing">${K.cap('nextRing')}</span><em>Next</em></span></div></section>
      <div class="compass"><canvas></canvas></div>
      <section class="goal" aria-label="Goal"><span class="gi">${icon('mark')}</span><div><b></b><p></p><span class="far"></span></div></section>
      <div class="ask" role="status"></div><div class="tell" aria-live="polite"></div><div class="lore"></div>
    </div>`);
    root.append(this.el); const q = (s) => $(this.el, s); this.n = { vit: q('.vitals'), face: q('.face .medal'), faceIn: q('.face .in'), charge: q('.a-charge'), lv: q('.lv'), name: q('.who .name'), states: q('.states'), hp: q('.bar.hp'), hpN: q('.bar.hp .n'), st: q('.bar.st'), en: q('.bar.en'), rowEn: q('.r-en'), ft: q('.ftime'), ftB: q('.ftime b'), kit: q('.kit'), said: q('.said'), chain: q('.chain'), goal: q('.goal'), goalB: q('.goal b'), goalP: q('.goal p'), goalF: q('.goal .far'), ask: q('.ask'), tell: q('.tell'), lore: q('.lore'), comp: q('.compass'), does: q('.does'), food: q('.nd-food'), rest: q('.nd-rest'), tool: q('.tool:not(.pow)'), toolIn: q('.tool:not(.pow) .in'), ammo: q('.ammo'), toolW: q('.tool:not(.pow) .t-word'), pow: q('.pow'), powM: q('.pow .medal'), powIn: q('.pow .in'), powA: q('.pow .a-left'), powW: q('.pow .t-word') }; this.n.pow.addEventListener('pointerdown', (e) => { e.preventDefault(); this.g.extras?.power?.(); }); this.n.tool.addEventListener('pointerdown', (e) => { e.preventDefault(); this.ui.tap('tool'); });
    this.kinds = []; this.moves = [0, 1, 2, 3, 4].map((i) => { const m = q('.m' + i); return { m, med: $(m, '.medal'), in: $(m, '.in'), cd: $(m, '.cd'), sec: $(m, '.sec'), ready: $(m, '.a-ready'), cost: $(m, '.cost') }; });
    this.slots = $$(this.el, '.slot').map((m) => ({ m, med: $(m, '.medal'), in: $(m, '.in'), life: $(m, '.a-life'), fuel: $(m, '.a-fuel'), turn: $(m, '.a-turn'), fresh: $(m, '.a-fresh'), need: $(m, '.wants'), rx: $(m, '.rx'), sign: $(m, '.cs'), pips: $(m, '.pips') }));
    this.cv = q('.compass canvas'); this.x = this.cv.getContext('2d');
    this.off = this.moves.map((o, i) => o.m.addEventListener('pointerdown', (e) => { e.preventDefault(); this.ui.tap(i === 4 ? 'transform' : 'ability' + (i + 1)); })); this.slots.forEach((o, i) => o.m.addEventListener('pointerdown', (e) => { e.preventDefault(); if (this.g.combat?.inFight) this.ui.tap('swap' + (i + 1)); else this.g.rings?.select?.(i); }));
    this.size();
  }
  size() { const r = this.n.comp.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); this.cw = Math.max(200, r.width || 560); this.ch = Math.max(40, r.height || 64); this.cv.width = this.cw * d; this.cv.height = this.ch * d; this.x.setTransform(d, 0, 0, d, 0, 0); this.rem = this.ui.rem; this.last = null; }
  img(name, color, edge) { const k = name + color; let i = this.imgs.get(k); if (!i) { i = iconImage(name, color, edge); this.imgs.set(k, i); } return i; }

  update(dt) {
    this.dt = dt;
    this.t += dt; const { g, S, n } = this, p = g.player; if (!p) return; const b = S.body, act = b || p, ring = S.ringOut(), R = g.rings || {};
    // ---- who you are
    const c = b ? b.cls || S.cls(b.id) : 'none', key = b ? b.id + '/' + S.look(b) : 'me'; if (key !== this.shown) { this.shown = key; n.face.dataset.cls = c; n.vit.dataset.cls = c; html(n.faceIn, b ? this.ui.face(b.id, S.look(b)) : this.ui.person('you')); restart(n.vit, 'swap'); }
    text(n.name, b ? S.bodyName(b) : heroName(g) || p.name || 'Ringbearer'); text(n.lv, String(b ? b.level || ring?.level || 1 : p.level || 1)); const f = S.form(); cls(n.vit, 'form', f.stage > 0); setArc(n.charge, f.stage ? f.left / f.time : f.charge); cls(n.ft, 'on', f.stage > 0); if (f.stage > 0) { text(n.ftB, Math.ceil(Math.max(0, f.left)) + 's'); cls(n.ft, 'low', f.left < 6); } /* how long you stay in it, in figures */ cls(n.vit, 'charged', !f.stage && f.charge >= 1 && (R.bestForm?.() || 0) > 0);
    const hp = S.life(act), low = hp < 0.3; css(n.hp, '--v', tenth(hp)); text(n.hpN, `${Math.ceil(num(act.hp, 100))}`); cls(n.vit, 'low', low && hp > 0); this.ui.danger(hp > 0 ? clamp((0.32 - hp) / 0.32) : 0);
    const st = S.stamina; css(n.st, '--v', tenth(st)); cls(n.st, 'full', st > 0.995); cls(n.st, 'out', st < 0.12); cls(n.en, 'none', !b && !S.partner); cls(n.rowEn, 'none', !b && !S.partner); css(n.en, '--v', tenth(S.energy(S.partner || p)));
    if (g.combat?.inFight && st < 0.3) this.once('bar:st', 'The yellow bar is your breath.', 'run'); if (this.poorNow) this.once('bar:en', 'The coloured bar powers your attacks.', 'spark');
    this.states(act); this.needs(dt, b); this.power(dt);
    this.kit(S.partner); this.chain(dt);
    if ((this.tc = (this.tc || 0) + dt) > 0.033) { this.tc = 0; this.compass(); this.goal(); }
  }
  /** A bar explains itself the first time it matters, then never again. */
  once(key, words, sign) { const d = this.ui.teach?.done; if (!d || d[key]) return; d[key] = 1; this.ui.line(words, sign); }
  states(a) {
    let k = ''; const s = a.status || {}; for (const i in s) if (s[i] && STATUS[i]) k += i + ','; if (k === this.sk) return; this.sk = k; html(this.n.states, k.split(',').filter(Boolean).slice(0, 4).map((i) => `<span class="state" data-cls="${STATUS[i][2]}">${icon(STATUS[i][0])}<em>${STATUS[i][1]}</em></span>`).join(''));
  }

  /** Food and rest: two quiet rings that only speak up when they are low. */
  needs(dt, b) {
    const V = this.g.survival || {}, n = this.n, one = (o, v, w1, w2) => { v = clamp(num(v, 100) / 100); setArc(o.firstElementChild, v); const l = v < 0.15 ? 2 : v < 0.35 ? 1 : 0; cls(o, 'low', l > 0); cls(o, 'bad', l > 1); text(o.lastElementChild, l > 1 ? w2 : l ? w1 : ''); }; one(n.food, V.food, 'Hungry', 'Very hungry'); one(n.rest, V.rest, 'Tired', 'Very tired');
    const T = b ? 'gauntlet' : V.tool || 'gauntlet', W = TOOL[T] || TOOL.gauntlet; if (T !== this.toolNow) { const first = this.toolNow === undefined; this.toolNow = T; html(n.toolIn, icon(W[0])); text(n.toolW, W[1]); this.toolT = first ? 0 : 3.2; if (!first) restart(n.tool, 'pop'); } this.toolT = Math.max(0, (this.toolT || 0) - dt); cls(n.tool, 'off', !!b || (T === 'gauntlet' && this.toolT <= 0)); cls(n.tool, 'said', this.toolT > 0);
    let a = ''; if (T === 'bow') a = V.arrow ? this.S.count(V.arrow) : V.arrows ?? V.ammo ?? this.sum(/arrow/); else if (T === 'rod') a = V.bait && typeof V.bait === 'string' ? this.S.count(V.bait) : typeof V.bait === 'number' ? V.bait : this.sum(/bait|worm|grub|lure/) || ''; if (a && typeof a === 'object') a = num(a.n ?? a.count); text(n.ammo, a === '' ? '' : String(a)); cls(n.tool, 'empty', a === 0);
  }
  /** What the class of your creature can do in the open world. */
  power(dt) { const { g, n } = this, w = g.combat?.inFight || g.arena?.match ? null : g.extras?.powers?.now; cls(n.pow, 'off', !w); if (!w) { this.pw = null; return; } if (this.pw !== w.id) { this.pw = w.id; this.pwT = 4; this.ui.keys.redraw(); n.powM.dataset.cls = w.cls; html(n.powIn, icon(has(w.icon) ? w.icon : 'c-' + w.cls)); text(n.powW, w.name); } this.pwT = Math.max(0, this.pwT - dt); cls(n.pow, 'said', this.pwT > 0); cls(n.pow, 'side', !n.tool._c?.off); const on = num(w.on), k = on > 0 ? on : num(w.ready, 1); cls(n.pow, 'busy', on <= 0 && k < 1); cls(n.pow, 'on', on > 0); setArc(n.powA, on > 0 || k < 1 ? k : 0); }
  sum(q) { const I = this.S.items; let n = 0; for (const k in I) if (q.test(k)) n += this.S.count(k); return n; }

  // ---------- attacks ----------
  kit(a) {
    const { S, n, g } = this, H = g.combat?.hud, use = H?.actor && H.who !== 'human' ? H : null; if (use) a = use.actor; const l = use ? null : S.moves(a), on = !!a && (use ? !!use.abilities.some((q) => q.move) : l.length > 0); cls(n.kit, 'off', !on); if (!on) { this.tour = null; return; } this.meet(a);
    const c = a.cls || S.cls(a.id), en = num(a.energy, 100), F = S.form(), form = F.stage || a.form || 0, best = g.rings?.bestForm?.() || 0, next = best > form; cls(n.kit, 'helper', a !== S.body);
    this.poorNow = false;
    for (let i = 0; i < 5; i++) {
      const o = this.moves[i], fin = i === 4, q = use ? (fin ? use.finisher : use.abilities[i]) : null, m = fin ? (form >= 4 && !next ? S.finisher(a) : null) : use ? q.move : l[i], k = m ? c + m.id : fin ? c + 'form' + best : ''; if (o.key !== k) { o.key = k; o.med.dataset.cls = m || (fin && best) ? c : 'none'; html(o.in, m ? icon(has(m.kind) ? m.kind : 'spark') : fin ? icon('transform') : ''); text(o.cost, m?.cost ? String(m.cost) : ''); this.kinds[i] = fin ? null : m; o.m.setAttribute('aria-label', m?.name || (fin ? 'Transform' : 'Empty')); }
      const left = !m ? 0 : q && !fin ? q.cd : S.wait(a, m), whole = q?.cdMax || m?.cool || 1, shut = fin ? !m && !best : !m; if (left > (o.max || 0)) o.max = left; if (left <= 0) o.max = 0; const go = fin ? (m ? left <= 0.05 && en >= (m.cost || 0) : best > 0 && F.charge >= 1) : false;
      cls(o.m, 'shut', shut); cls(o.m, 'wait', left > 0.05); const poor = !shut && !!m && en < (m.cost || 0); cls(o.m, 'poor', poor); if (poor && g.combat?.inFight) this.poorNow = true; /* a button that is not ready yet fills up; the transformation says how far it is */ const fill = fin && !m && best ? clamp(F.charge) : null; css(o.cd, '--k', fill !== null ? Math.round((1 - fill) * 360) + 'deg' : left > 0.05 ? Math.round(clamp(left / Math.max(o.max, Math.min(whole, 0.5))) * 360) + 'deg' : '0deg'); if (fin) { cls(o.m, 'gone', !m && !best); text(o.cost, fill !== null && fill < 1 ? Math.floor(fill * 100) + '%' : m?.cost ? String(m.cost) : ''); } text(o.sec, left > 0.95 ? String(Math.ceil(left)) : '');
      if (o.was > 0.05 && left <= 0.05) restart(o.m, 'back'); o.was = left; cls(o.m, 'live', go); setArc(o.ready, fin ? (m ? share(en, m.cost || 1) : best ? F.charge : 0) : 0);
    }
  }
  /** The first time you wear or call a creature its attacks introduce themselves, one after the other. Using one ends it. */
  meet(a) {
    const d = this.ui.teach?.done; if (!d || !a?.id) return; if (this.met !== a.id) { this.met = a.id; this.tour = d['kit:' + a.id] || a.team === 'wild' ? null : { i: -1, t: 1 }; }
    const T = this.tour; if (!T || this.ui.current || (T.t -= this.dt || 0.016) > 0) return; T.t = 1.55; const m = this.moves[++T.i], w = T.i < 4 ? this.kinds[T.i] : null; if (T.i > 3) { d['kit:' + a.id] = 1; this.tour = null; return; } if (!w) { T.t = 0; return; } this.say(w.name, this.moves[T.i].med.dataset.cls, KIND[w.kind] || 'special'); restart(m.m, 'here');
  }
  /** Says the name of an attack above the row for a moment. */
  say(name, c, kind) { if (!kind) this.tour = null; const n = this.n.said; n.innerHTML = esc(name) + (kind ? `<small>${esc(kind)}</small>` : ''); n.dataset.cls = c || 'none'; restart(n, 'on'); }

  // ---------- the three rings ----------
  chain() {
    const { S, g, n } = this, R = g.rings || {}, any = S.slot(0) || S.slot(1) || S.slot(2); cls(n.chain, 'off', !any); if (!any) return;
    for (let i = 0; i < 3; i++) {
      const o = this.slots[i], r = S.slot(i), k = r ? `${r.id}/${S.look(r)}` : ''; if (o.key !== k) { o.key = k; html(o.sign, r ? icon('c-' + S.cls(r.id)) : ''); o.sign.dataset.cls = r ? S.cls(r.id) : 'none'; o.med.dataset.cls = r ? S.cls(r.id) : 'none'; html(o.in, r ? this.ui.face(r.id, S.look(r)) : ''); o.m.setAttribute('aria-label', r ? S.ringName(r) : 'Empty slot'); restart(o.m, 'pop'); }
      cls(o.m, 'none', !r); cls(o.m, 'active', (R.active | 0) === i); if (!r) { setArc(o.life, 0); setArc(o.fuel, 0); html(o.need, ''); continue; } const a = S.ringOut() === r ? S.partner : null, hp = a ? S.life(a) : num(r.hp, 1); setArc(o.life, hp); setArc(o.fuel, a ? S.energy(a) : 1); cls(o.m, 'out', !!a); cls(o.m, 'tired', hp <= 0.02); cls(o.life, 'low', hp < 0.3);
      const m = S.mood(r), s = hp <= 0.02 ? 'rest' : num(r.hunger) > 60 ? 'hunger' : num(r.rest, 100) < 25 ? 'rest' : this.ui.grown?.ready[i] ? 'stages' : m === 'joyful' ? 'heart' : ''; if (o.need._m !== s) { o.need._m = s; html(o.need, s ? icon(s) : ''); data(o.need, 'm', s || null); }
    }
    const H = g.combat?.hud, T = H?.team, fight = !!g.combat?.inFight && !!any, B = g.combat?.boss, foe = g.player.lockTarget?.alive ? g.player.lockTarget : g.combat?.foe, fc = fight && foe ? foe.cls || S.cls(foe.id) : null; cls(n.chain, 'fight', fight); const wait = num(H?.swapWait ?? g.combat?.team?.cool), whole = this.sw = wait > (this.sw || 0) ? wait : wait <= 0 ? 0 : this.sw;
    for (let i = 0; i < 3; i++) { const o = this.slots[i], q = fight ? T?.[i] : null, own = q && q.uid; cls(o.m, 'down', !!own && !!q.down); cls(o.m, 'later', fight && !!own && !q.out && !q.down && wait > 0.05); setArc(o.turn, fight && own && !q.out && whole > 0 ? wait / whole : 0); if (own) { setArc(o.life, q.hp); setArc(o.fuel, num(q.energy) / 100); } /* rested: at 1 it comes in with more power */ const fr = own && !q.out && !q.down ? clamp(num(q.fresh)) : 0; setArc(o.fresh, fr); cls(o.m, 'fresh', fr >= 1); if (fr >= 1 && o.fr < 1 && o.fr > 0) restart(o.m, 'rested'); o.fr = fr; /* he reaches for it, or he has it */ const C = g.combat?.call, tk = own ? num(q.taken) : 0, pull = own && !!C && C.slot === i && (C.state === 'soon' || C.state === 'pull'); o.tk = tk > 0 ? Math.max(o.tk || 0, tk) : 0; if (tk > 0) setArc(o.turn, tk / o.tk); cls(o.m, 'taken', tk > 0); cls(o.m, 'pulled', pull); cls(o.m, 'soon', own && !pull && !(tk > 0) && !!C?.queue?.includes?.(i)); const hint = own && !(tk > 0) && !q.out && q.can && q.hint ? q.hint : ''; cls(o.m, 'hint', !!hint); if (hint) text(o.rx, hint);
      /* the good change glows: this ring beats the class of the foe and the one that is out does not */ const r = S.slot(i), mine = S.partner?.cls, good = !!own && !!fc && !q.out && !q.down && !(tk > 0) && !!r && S.effect(S.cls(r.id), fc) > 1.2 && !(mine && S.effect(mine, fc) > 1.2); cls(o.m, 'good', good);
      cls(o.m, 'one', !!B?.one && B.one.slot === i); const sc = fight ? B?.scales : null; cls(o.m, 'heavy', !!sc && sc.heavy === i); const won = sc ? sc.n[i] | 0 : 0; if (o.won !== won) { o.won = won; html(o.pips, '<i></i>'.repeat(Math.min(12, won))); } }
    let nx = -1; const at = fight && T ? T.findIndex((q) => q?.out) : R.active | 0; for (let k = 1; k < 3 && nx < 0; k++) { const j = ((at < 0 ? R.active | 0 : at) + k) % 3; if (S.slot(j) && !(fight && T?.[j]?.down)) nx = j; } if (nx !== this.nx) { this.nx = nx; this.slots.forEach((o, i) => o.m.classList.toggle('nx', i === nx)); } // the one LT brings
    const cur = S.slot(R.active | 0), worn = R.worn && R.worn === cur, out = R.companion && R.companionRing === cur, busy = !cur; const d = n.does.children; text(d[0].lastChild, out ? 'Call back' : 'Call'); text(d[1].lastChild, worn ? 'Take off' : 'Wear'); cls(d[0], 'dim', busy || !!worn); cls(d[1], 'dim', busy); cls(d[2], 'dim', !(S.slot(0) && (S.slot(1) || S.slot(2))) && !(S.slot(1) && S.slot(2)));
  }

  // ---------- compass: a piece of a very large ring ----------
  compass() {
    const { g, x, cw: W, ch: H } = this, p = g.player, a = g.camera, e = a.matrixWorld.elements, yaw = Math.atan2(-e[8], -e[10]), P = p.pos, o = g.story?.objective, k = `${yaw.toFixed(3)}|${(P.x / 3) | 0}|${(P.z / 3) | 0}|${o?.text}|${this.ui.wmap?.version}|${(num(g.world?.hour, 12) * 4) | 0}`; if (k === this.last) return; this.last = k;
    const F = 1.18, R = W * 1.15, cx = W / 2, top = H * 0.40, u = this.rem, at = (h) => { const d = wrap(h - yaw); return -d; }; // heading 0 = +z (south); turning right lowers yaw
    x.clearRect(0, 0, W, H); const fade = (q) => clamp((F - Math.abs(q)) / 0.32), put = (q) => { const s = q / F * (W / 2 / R); return [cx + Math.sin(s) * R, top + (1 - Math.cos(s)) * R, s]; };
    x.lineCap = 'round'; for (let pass = 0; pass < 2; pass++) { x.strokeStyle = pass ? '#f1dfb8' : 'rgba(14,9,20,.66)'; for (let i = 0; i < 72; i++) { const q = wrap(i / 72 * TAU - (Math.PI - yaw)); if (Math.abs(q) > F) continue; const big = i % 6 === 0, [px, py, s] = put(q); x.globalAlpha = fade(q) * (big ? 0.95 : 0.5); x.lineWidth = (big ? 0.13 : 0.085) * u + (pass ? 0 : 0.16 * u); const l = (big ? 0.62 : 0.34) * u; x.beginPath(); x.moveTo(px, py); x.lineTo(px - Math.sin(s) * l, py + Math.cos(s) * l); x.stroke(); }
      x.lineWidth = (pass ? 0.11 : 0.3) * u; const G = x.createLinearGradient(0, 0, W, 0), col = pass ? '241,223,184' : '14,9,20', al = pass ? 0.95 : 0.6; G.addColorStop(0, `rgba(${col},0)`); G.addColorStop(0.22, `rgba(${col},${al})`); G.addColorStop(0.78, `rgba(${col},${al})`); G.addColorStop(1, `rgba(${col},0)`); x.strokeStyle = G; x.globalAlpha = 1; x.beginPath(); const S = W / 2 / R; x.arc(cx, top + R, R, -Math.PI / 2 - S, -Math.PI / 2 + S); x.stroke(); }
    x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `700 ${1.12 * u}px Ringcut, serif`; x.lineJoin = 'round';
    for (const [l, d] of LETTERS) { const q = wrap(d / 360 * TAU - (Math.PI - yaw)); if (Math.abs(q) > F) continue; const [px, py, s] = put(q); x.globalAlpha = fade(q); x.save(); x.translate(px, py + 1.36 * u); x.rotate(s); x.lineWidth = 0.28 * u; x.strokeStyle = 'rgba(14,9,20,.7)'; x.strokeText(l, 0, 0); x.fillStyle = l === 'N' ? '#ffb68a' : '#f7ecd2'; x.fillText(l, 0, 0); x.restore(); }
    // landmarks sit on the ring
    for (const m of this.ui.wmap?.near(P) || []) { const dx = m.x - P.x, dz = m.z - P.z, D = Math.hypot(dx, dz); if (D < 6) continue; const q = at(Math.atan2(dx, dz)); if (Math.abs(q) > F * 0.98) continue; const [px, py] = put(q), z = (1.5 - 0.5 * clamp(D / m.see)) * u; x.globalAlpha = fade(q) * (0.95 - 0.35 * clamp(D / m.see)); x.drawImage(this.img(m.icon, m.color || '#fff3d6', '#17101f'), px - z / 2, py - z * 0.92, z, z); }
    if (o?.pos) { const dx = o.pos.x - P.x, dz = o.pos.z - P.z, D = Math.hypot(dx, dz); if (D > 5) { const q0 = at(Math.atan2(dx, dz)), q = clamp(q0, -F * 0.86, F * 0.86), [px, py] = put(q), z = 1.9 * u; x.globalAlpha = 1; x.drawImage(this.img('mark', '#ffd36b', '#17101f'), px - z / 2, py - z * 0.86, z, z); if (Math.abs(q0) > F * 0.86) { x.fillStyle = '#ffd36b'; x.beginPath(); const s = Math.sign(q0); x.moveTo(px + s * 1.7 * u, py - 0.0 * u); x.lineTo(px + s * 1.15 * u, py - 0.4 * u); x.lineTo(px + s * 1.15 * u, py + 0.4 * u); x.fill(); } } }
    x.globalAlpha = 1; x.fillStyle = '#fff6e0'; x.strokeStyle = 'rgba(14,9,20,.7)'; x.lineWidth = 0.14 * u; x.beginPath(); x.moveTo(cx, top + 0.86 * u); x.lineTo(cx - 0.36 * u, top + 1.42 * u); x.lineTo(cx + 0.36 * u, top + 1.42 * u); x.closePath(); const face = wrap(Math.PI - yaw); if (LETTERS.every(([, d]) => Math.abs(wrap(d / 360 * TAU - face)) > 0.07)) { x.stroke(); x.fill(); }
  }
  goal() {
    const { g, n } = this, o = g.story?.objective, on = !!o?.text && !g.combat?.boss; cls(n.goal, 'off', !on); if (!on) return; const k = (o.name || o.title || '') + o.text; if (k !== this.goalKey) { this.goalKey = k; text(n.goalB, o.name || o.title || this.ui.questName() || 'Your path'); text(n.goalP, o.text); restart(n.goal, 'new'); }
    const P = g.player.pos; text(n.goalF, o.pos ? meters(Math.hypot(o.pos.x - P.x, o.pos.z - P.z)) : '');
  }

  // ---------- prompts and messages ----------
  prompt(t, key = 'interact') { const n = this.n.ask; if (!t) { if (this.asked) { this.asked = null; n.classList.remove('on'); } return; } const k = t + key; if (this.asked === k) return; this.asked = k; this.askKey = key; n.innerHTML = `<span class="key big" data-key="${esc(key)}">${this.ui.keys.cap(key)}</span><span>${esc(t)}</span>`; restart(n, 'on'); }
  /** Something went into the bag. */
  got(id, n, it) { if (it.kind === 'money') { this.toast(n === 1 ? '1 washer' : `${n} washers`, { pic: thing(id, it) }); return; } const k = 'got:' + id, same = this.toasts.find((q) => q.k === k); if (same) { same.have += n; same.end = this.ui.time + 3; html($(same.el, '.x'), `× ${same.have}`); restart(same.el, 'again'); return; } this.toast(it.name, { pic: thing(id, it), k, have: n }); if (n > 1) html($(this.toasts[this.toasts.length - 1].el, '.x'), `× ${n}`); }
  toast(t, o = {}) {
    if (!t) return; t = String(t); if (this.g.combat?.inFight || this.g.combat?.boss) { /* in a fight there is one line, not a pile of cards: what can wait comes afterwards */ if (o.kind === 'warn' || o.kind === 'hint') this.ui.line(t, o.icon, o.cls); else if (!this.held.some((q) => q[0] === t)) { this.held.push([t, o]); if (this.held.length > 3) this.held.shift(); } return; } const box = this.n.tell, same = this.toasts.find((q) => q.t === t); if (same) { same.end = this.ui.time + 3.6; same.n++; html($(same.el, '.x'), same.n > 1 ? `× ${same.n}` : ''); restart(same.el, 'again'); return; }
    const c = o.cls || (o.id && this.S.cls(o.id)) || 'none', pic = o.id ? medal(c, this.ui.face(o.id, o.look || this.lookOf(o.id))) : medal(c, o.icon && has(o.icon) ? icon(o.icon) : typeof o.icon === 'string' && o.icon.startsWith('data:') ? `<img alt="" src="${o.icon}">` : icon({ good: 'check', great: 'crown', warn: 'info', lore: 'story' }[o.kind] || 'spark'));
    const e = el(`<div class="toast k-${o.kind || 'info'}">${o.pic ? `<span class="t-pic">${o.pic}</span>` : pic}<p>${esc(t)}<span class="x"></span></p></div>`); box.append(e); const q = { t, el: e, n: 1, k: o.k, have: o.have || 1, end: this.ui.time + (o.time || Math.min(6.5, 2.8 + t.length * 0.035)) }; this.toasts.push(q); while (this.toasts.length > 4) this.drop(this.toasts[0]); requestAnimationFrame(() => e.classList.add('on'));
  }
  after() { for (const q of this.held.splice(0)) this.toast(...q); }
  lookOf(id) { const r = this.S.owned.find((q) => q.id === id); return r ? this.S.look(r) : 3; }
  drop(q) { const i = this.toasts.indexOf(q); if (i < 0) return; this.toasts.splice(i, 1); q.el.classList.add('gone'); setTimeout(() => q.el.remove(), 420); }
  age() { const t = this.ui.time; for (let i = this.toasts.length - 1; i >= 0; i--) if (t > this.toasts[i].end) this.drop(this.toasts[i]); if (this.loreEnd && t > this.loreEnd) { this.loreEnd = 0; this.n.lore.classList.remove('on'); } }
  loreCard(t, title) { const n = this.n.lore; n.innerHTML = `${title ? `<b>${esc(title)}</b>` : ''}<p>${esc(t)}</p>`; restart(n, 'on'); this.loreEnd = this.ui.time + 4 + String(t).length * 0.055; }
}
const tenth = (v) => Math.round(clamp(v) * 1000) / 10;
export { STATUS, cap, emblem };
