// What you see while playing: life and stamina, the attacks, the three rings, the compass, the goal, prompts and small messages.
import { icon, has, iconImage } from './icons.js';
import { arc, setArc, medal, emblem } from './art.js';
import { $, $$, el, esc, text, html, css, cls, data, clamp, restart, meters, share, num, cap } from './dom.js';

const TAU = Math.PI * 2, wrap = (a) => { a %= TAU; return a > Math.PI ? a - TAU : a < -Math.PI ? a + TAU : a; };
const STATUS = { burn: ['c-fire', 'Burning', 'fire'], soak: ['c-water', 'Soaked', 'water'], chill: ['c-ice', 'Chilled', 'ice'], freeze: ['c-ice', 'Frozen', 'ice'], crush: ['c-earth', 'Crushed', 'earth'], root: ['c-leaf', 'Rooted', 'leaf'], hex: ['c-magic', 'Hexed', 'magic'], lift: ['c-sky', 'Lifted', 'sky'], shock: ['c-electric', 'Shocked', 'electric'], charm: ['c-fairy', 'Charmed', 'fairy'], venom: ['c-poison', 'Poisoned', 'poison'], shade: ['c-dark', 'Shaded', 'dark'], dazzle: ['c-light', 'Dazzled', 'light'], shield: ['shield', 'Shielded', 'none'], buff: ['buff', 'Stronger', 'light'] };
const LETTERS = [['N', 0], ['E', 90], ['S', 180], ['W', 270]];

export class Hud {
  constructor(ui) { this.ui = ui; this.g = ui.g; this.S = ui.S; this.t = 0; this.marks = []; this.toasts = []; this.imgs = new Map(); this.shown = null; this.goalKey = ''; }

  build(root) {
    const K = this.ui.keys;
    this.el = el(`<div class="hud">
      <div class="shade-t"></div><div class="shade-b"></div>
      <section class="vitals" aria-label="Your health">
        <div class="face">${medal('none', icon('person'), 'big')}${arc('charge', { from: 215, span: 290, w: 4.6 })}<b class="lv"></b></div>
        <div class="gauges"><div class="who"><span class="name"></span><span class="states"></span></div>
          <div class="bar hp"><i class="lag"></i><i class="fill"></i><b class="n"></b></div><div class="bar st"><i class="fill"></i></div><div class="bar en"><i class="fill"></i></div></div>
      </section>
      <section class="kit" aria-label="Attacks">${[0, 1, 4, 2, 3].map((i) => `<button class="move hit m${i}${i === 4 ? ' fin' : ''}" data-i="${i}" tabindex="-1"><span class="plate">${medal('none', '')}<span class="cd"></span><b class="sec"></b>${arc('ready', { w: 4 })}</span><span class="cost"></span><span class="key" data-key="${i === 4 ? 'transform' : 'ability' + (i + 1)}">${K.cap(i === 4 ? 'transform' : 'ability' + (i + 1))}</span></button>`).join('')}<div class="said"></div></section>
      <section class="chain" aria-label="Your rings">${[0, 1, 2].map((i) => `<button class="slot hit" data-i="${i}" tabindex="-1">${medal('none', '')}${arc('life', { w: 5 })}${arc('fuel', { w: 3.4, r: 41 })}<span class="need"></span></button>`).join('<i class="link"></i>')}<div class="does"><span data-do="throw"><span class="key" data-key="throw">${K.cap('throw')}</span><em>Call</em></span><span data-do="wear"><span class="key" data-key="wear">${K.cap('wear')}</span><em>Wear</em></span><span data-do="nextRing"><span class="key" data-key="nextRing">${K.cap('nextRing')}</span><em>Next</em></span></div></section>
      <div class="compass"><canvas></canvas></div>
      <section class="goal" aria-label="Goal"><span class="gi">${icon('mark')}</span><div><b></b><p></p><span class="far"></span></div></section>
      <div class="ask" role="status"></div><div class="tell" aria-live="polite"></div><div class="lore"></div>
    </div>`);
    root.append(this.el); const q = (s) => $(this.el, s); this.n = { vit: q('.vitals'), face: q('.face .medal'), faceIn: q('.face .in'), charge: q('.a-charge'), lv: q('.lv'), name: q('.who .name'), states: q('.states'), hp: q('.bar.hp'), hpN: q('.bar.hp .n'), st: q('.bar.st'), en: q('.bar.en'), kit: q('.kit'), said: q('.said'), chain: q('.chain'), goal: q('.goal'), goalB: q('.goal b'), goalP: q('.goal p'), goalF: q('.goal .far'), ask: q('.ask'), tell: q('.tell'), lore: q('.lore'), comp: q('.compass'), does: q('.does') };
    this.moves = [0, 1, 2, 3, 4].map((i) => { const m = q('.m' + i); return { m, med: $(m, '.medal'), in: $(m, '.in'), cd: $(m, '.cd'), sec: $(m, '.sec'), ready: $(m, '.a-ready'), cost: $(m, '.cost') }; });
    this.slots = $$(this.el, '.slot').map((m) => ({ m, med: $(m, '.medal'), in: $(m, '.in'), life: $(m, '.a-life'), fuel: $(m, '.a-fuel'), need: $(m, '.need') }));
    this.cv = q('.compass canvas'); this.x = this.cv.getContext('2d');
    this.off = this.moves.map((o, i) => o.m.addEventListener('pointerdown', (e) => { e.preventDefault(); this.ui.tap(i === 4 ? 'transform' : 'ability' + (i + 1)); })); this.slots.forEach((o, i) => o.m.addEventListener('pointerdown', (e) => { e.preventDefault(); this.g.rings?.select?.(i); }));
    this.size();
  }
  size() { const r = this.n.comp.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); this.cw = Math.max(200, r.width || 560); this.ch = Math.max(40, r.height || 64); this.cv.width = this.cw * d; this.cv.height = this.ch * d; this.x.setTransform(d, 0, 0, d, 0, 0); this.rem = this.ui.rem; this.last = null; }
  img(name, color, edge) { const k = name + color; let i = this.imgs.get(k); if (!i) { i = iconImage(name, color, edge); this.imgs.set(k, i); } return i; }

  update(dt) {
    this.t += dt; const { g, S, n } = this, p = g.player; if (!p) return; const b = S.body, act = b || p, ring = S.ringOut(), R = g.rings || {};
    // ---- who you are
    const c = b ? b.cls || S.cls(b.id) : 'none', key = b ? b.id + '/' + b.stage : 'me'; if (key !== this.shown) { this.shown = key; n.face.dataset.cls = c; n.vit.dataset.cls = c; html(n.faceIn, b ? this.ui.face(b.id) : icon('person')); restart(n.vit, 'swap'); }
    text(n.name, b ? S.bodyName(b) : p.name || 'Ringbearer'); text(n.lv, String(b ? b.level || ring?.level || 1 : p.level || 1)); const f = S.form(); cls(n.vit, 'form', f.stage > 0); setArc(n.charge, f.stage ? f.left / f.time : f.charge); cls(n.vit, 'charged', !f.stage && f.charge >= 1 && (R.bestForm?.() || 0) > 0);
    const hp = S.life(act), low = hp < 0.3; css(n.hp, '--v', tenth(hp)); text(n.hpN, `${Math.ceil(num(act.hp, 100))}`); cls(n.vit, 'low', low && hp > 0); this.ui.danger(hp > 0 ? clamp((0.32 - hp) / 0.32) : 0);
    const st = S.stamina; css(n.st, '--v', tenth(st)); cls(n.st, 'full', st > 0.995); cls(n.st, 'out', st < 0.12); cls(n.en, 'none', !b && !S.partner); css(n.en, '--v', tenth(S.energy(S.partner || p)));
    this.states(act);
    this.kit(S.partner); this.chain(dt);
    if ((this.tc = (this.tc || 0) + dt) > 0.033) { this.tc = 0; this.compass(); this.goal(); }
  }
  states(a) {
    let k = ''; const s = a.status || {}; for (const i in s) if (s[i] && STATUS[i]) k += i + ','; if (k === this.sk) return; this.sk = k; html(this.n.states, k.split(',').filter(Boolean).slice(0, 4).map((i) => `<span class="state" data-cls="${STATUS[i][2]}">${icon(STATUS[i][0])}<em>${STATUS[i][1]}</em></span>`).join(''));
  }

  // ---------- attacks ----------
  kit(a) {
    const { S, n, g } = this, H = g.combat?.hud, use = H?.actor && H.who !== 'human' ? H : null; if (use) a = use.actor; const l = use ? null : S.moves(a), on = !!a && (use ? !!use.abilities.some((q) => q.move) : l.length > 0); cls(n.kit, 'off', !on); if (!on) return;
    const c = a.cls || S.cls(a.id), en = num(a.energy, 100), F = S.form(), form = F.stage || a.form || 0, best = g.rings?.bestForm?.() || 0, next = best > form; cls(n.kit, 'helper', a !== S.body);
    for (let i = 0; i < 5; i++) {
      const o = this.moves[i], fin = i === 4, q = use ? (fin ? use.finisher : use.abilities[i]) : null, m = fin ? (form >= 4 && !next ? S.finisher(a) : null) : use ? q.move : l[i], k = m ? c + m.id : fin ? c + 'form' + best : ''; if (o.key !== k) { o.key = k; o.med.dataset.cls = m || (fin && best) ? c : 'none'; html(o.in, m ? icon(has(m.kind) ? m.kind : 'spark') : fin ? icon('transform') : ''); text(o.cost, m?.cost ? String(m.cost) : ''); o.m.setAttribute('aria-label', m?.name || (fin ? 'Transform' : 'Empty')); }
      const left = !m ? 0 : q && !fin ? q.cd : S.wait(a, m), whole = q?.cdMax || m?.cool || 1, shut = fin ? !m && !best : !m; if (left > (o.max || 0)) o.max = left; if (left <= 0) o.max = 0; const go = fin ? (m ? left <= 0.05 && en >= (m.cost || 0) : best > 0 && F.charge >= 1) : false;
      cls(o.m, 'shut', shut); cls(o.m, 'wait', left > 0.05); cls(o.m, 'poor', !shut && !!m && en < (m.cost || 0)); css(o.cd, '--k', left > 0.05 ? Math.round(clamp(left / Math.max(o.max, Math.min(whole, 0.5))) * 360) + 'deg' : '0deg'); text(o.sec, left > 0.95 ? String(Math.ceil(left)) : '');
      if (o.was > 0.05 && left <= 0.05) restart(o.m, 'back'); o.was = left; cls(o.m, 'live', go); setArc(o.ready, fin ? (m ? share(en, m.cost || 1) : best ? F.charge : 0) : 0);
    }
  }
  /** Says the name of an attack above the row for a moment. */
  say(name, c) { const n = this.n.said; n.textContent = name; n.dataset.cls = c || 'none'; restart(n, 'on'); }

  // ---------- the three rings ----------
  chain() {
    const { S, g, n } = this, R = g.rings || {}, any = S.slot(0) || S.slot(1) || S.slot(2); cls(n.chain, 'off', !any); if (!any) return;
    for (let i = 0; i < 3; i++) {
      const o = this.slots[i], r = S.slot(i), k = r ? `${r.id}/${r.stage}` : ''; if (o.key !== k) { o.key = k; o.med.dataset.cls = r ? S.cls(r.id) : 'none'; html(o.in, r ? this.ui.face(r.id, r.stage) : ''); o.m.setAttribute('aria-label', r ? S.ringName(r) : 'Empty slot'); restart(o.m, 'pop'); }
      cls(o.m, 'none', !r); cls(o.m, 'active', (R.active | 0) === i); if (!r) { setArc(o.life, 0); setArc(o.fuel, 0); html(o.need, ''); continue; } const a = S.ringOut() === r ? S.partner : null, hp = a ? S.life(a) : num(r.hp, 1); setArc(o.life, hp); setArc(o.fuel, a ? S.energy(a) : 1); cls(o.m, 'out', !!a); cls(o.m, 'tired', hp <= 0.02); cls(o.life, 'low', hp < 0.3);
      const m = S.mood(r), s = hp <= 0.02 ? 'rest' : num(r.hunger) > 60 ? 'hunger' : num(r.rest, 100) < 25 ? 'rest' : m === 'joyful' ? 'heart' : ''; if (o.need._m !== s) { o.need._m = s; html(o.need, s ? icon(s) : ''); data(o.need, 'm', s || null); }
    }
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
  prompt(t, key = 'interact') { const n = this.n.ask; if (!t) { if (this.asked) { this.asked = null; n.classList.remove('on'); } return; } const k = t + key; if (this.asked === k) return; this.asked = k; n.innerHTML = `<span class="key big" data-key="${esc(key)}">${this.ui.keys.cap(key)}</span><span>${esc(t)}</span>`; restart(n, 'on'); }
  toast(t, o = {}) {
    if (!t) return; t = String(t); const box = this.n.tell, same = this.toasts.find((q) => q.t === t); if (same) { same.end = this.ui.time + 3.6; same.n++; html($(same.el, '.x'), same.n > 1 ? `× ${same.n}` : ''); restart(same.el, 'again'); return; }
    const c = o.cls || (o.id && this.S.cls(o.id)) || 'none', pic = o.id ? medal(c, this.ui.face(o.id)) : medal(c, o.icon && has(o.icon) ? icon(o.icon) : typeof o.icon === 'string' && o.icon.startsWith('data:') ? `<img alt="" src="${o.icon}">` : icon({ good: 'check', great: 'crown', warn: 'info', lore: 'story' }[o.kind] || 'spark'));
    const e = el(`<div class="toast k-${o.kind || 'info'}">${pic}<p>${esc(t)}<span class="x"></span></p></div>`); box.append(e); const q = { t, el: e, n: 1, end: this.ui.time + (o.time || Math.min(6.5, 2.8 + t.length * 0.035)) }; this.toasts.push(q); while (this.toasts.length > 4) this.drop(this.toasts[0]); requestAnimationFrame(() => e.classList.add('on'));
  }
  drop(q) { const i = this.toasts.indexOf(q); if (i < 0) return; this.toasts.splice(i, 1); q.el.classList.add('gone'); setTimeout(() => q.el.remove(), 420); }
  age() { const t = this.ui.time; for (let i = this.toasts.length - 1; i >= 0; i--) if (t > this.toasts[i].end) this.drop(this.toasts[i]); if (this.loreEnd && t > this.loreEnd) { this.loreEnd = 0; this.n.lore.classList.remove('on'); } }
  loreCard(t, title) { const n = this.n.lore; n.innerHTML = `${title ? `<b>${esc(title)}</b>` : ''}<p>${esc(t)}</p>`; restart(n, 'on'); this.loreEnd = this.ui.time + 4 + String(t).length * 0.055; }
}
const tenth = (v) => Math.round(clamp(v) * 1000) / 10;
export { STATUS, cap, emblem };
