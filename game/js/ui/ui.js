// The interface. One class, `UI`, that every other system talks to; the parts live in their own files next to this one.
//
//   ui.toast(text, {icon, kind, id, cls})   small message; kind good|great|warn|lore; id shows that creature, icon is a sign from icons.js
//   ui.dialogue([{who, text, face}], {choices}) -> index     ui.confirm(text, {yes, no}) -> bool     ui.prompt(text, 'interact') and ui.prompt() to hide
//   ui.open('map'|'bag'|'care'|'dex'|'quests'|'forge'|'shop'|'settings'|'credits'|'pause', arg)      ui.close()      ui.current = name of what is open, or null
//   ui.cinematic(true|false)  hides the play screen      ui.title()  back to the title      ui.lesson(id)  shows one of the lessons again
//   ui.discover(name, line)  big place name      ui.lore(text, title)      ui.victory({id, uid, name, title, boss})      ui.fade(on, seconds)
//   Extra events sent by the interface: 'game:start {fresh}', 'title:on', 'title:off', 'device', 'photo', 'travel {place}'
import { loadType } from './font.js';
import { icon, has } from './icons.js';
import { dress, medal, twelve } from './art.js';
import { $, $$, el, esc, css, cls, clamp, restart, num, cap } from './dom.js';
import { State } from './state.js';
import { Keys } from './keys.js';
import { Hud } from './hud.js';
import { Battle } from './battle.js';

const PARTS = [['tag', './label.js', 'Label'], ['talk', './talk.js', 'Talk'], ['stage', './stage.js', 'Stage'], ['wmap', './map.js', 'WorldMap'], ['teach', './teach.js', 'Teach'], ['touch', './touch.js', 'Touch'], ['field', './field.js', 'Field'], ['wild', './wild.js', 'Wild'], ['builder', './builder.js', 'Builder'], ['match', './match.js', 'Match'], ['grown', './grow.js', 'Grown'], ['yard', './yard.js', 'Yard'], ['pages', './pages.js', 'Pages'], ['front', './title.js', 'Title']];

export class UI {
  constructor(game) { this.g = game; this.S = new State(game); this.forms = {}; this.time = 0; this.rem = 16; this.current = null; this.timers = []; this.bigs = new Map(); this.seen = {}; this.known = {}; this.cine = 0; this.lowT = 0; this.caught = {}; this.teams = []; this.S.ui = this; }

  async init() {
    const g = this.g, root = (this.root = document.getElementById('ui')); root.textContent = ''; this.scale();
    await Promise.all([loadType(), dress(root, g.data.classes || {})]);
    this.keys = new Keys(this); root.dataset.dev = this.keys.dev; this.hud = new Hud(this); this.battle = new Battle(this); root.append((this.pain = el('<div class="pain"></div>'))); this.battle.build(root); this.hud.build(root);
    root.append((this.where = el('<div class="place" aria-live="polite"></div>')));
    for (const [k, f, c] of PARTS) { try { const m = await import(f); this[k] = new m[c](this); } catch (e) { if (!/Failed to fetch|404|Cannot find|error loading/i.test(String(e))) console.error('ui part ' + k + ': ' + (e?.stack || e)); } }
    for (const [k] of PARTS) await this[k]?.build?.(root);
    root.append((this.veil = el('<div class="veil"></div>')));
    g.save.slice('ui', () => ({ seen: this.seen, known: this.known, forms: this.forms, taught: this.teach?.done, places: this.wmap?.data(), caught: this.caught, cooked: this.cooked, played: Math.round(this.played || 0), teams: this.teams }), (s) => { this.seen = s.seen || {}; this.known = s.known || {}; this.forms = s.forms || {}; this.caught = s.caught || {}; this.cooked = s.cooked || {}; this.played = s.played || 0; this.teams = s.teams || []; if (this.teach) this.teach.done = s.taught || {}; this.wmap?.load(s.places); });
    this.listen(); this.apply();
    g.bus.on('ready', () => { this.hud.size(); if (!g.query.get('skip')) this.title(); else this.begin(false); });
  }

  // ---------- size, settings ----------
  scale() { const w = innerWidth, h = innerHeight, v = this.g.settings.v, k = Math.min(w / 1280, h / 720), small = h < 520 || w < 760; this.compact = small; this.rem = clamp(16 * Math.pow(k, 0.82), small ? 11.6 : 14, 30) * clamp(num(v.textSize, 1), 0.85, small ? 1.15 : 1.4); document.documentElement.style.fontSize = this.rem.toFixed(2) + 'px'; if (this.root) { this.root.toggleAttribute('data-small', small); this.root.toggleAttribute('data-tall', w < h); const wide = w / this.rem; this.root.toggleAttribute('data-narrow', !small && wide < 78); this.root.toggleAttribute('data-tight', !small && wide < 61); } }
  apply() { const v = this.g.settings.v, r = this.root; r.toggleAttribute('data-still', !!v.reducedMotion); r.toggleAttribute('data-assist', !!v.colorHelp); r.toggleAttribute('data-nohints', v.hints === false); this.g.input.sensitivity = num(v.sensitivity, 1); this.scale(); this.hud.size(); }

  // ---------- events ----------
  listen() {
    const b = this.g.bus, on = (n, f) => b.on(n, f), B = this.battle, H = this.hud, S = this.S;
    on('resize', () => { this.scale(); H.size(); this.pages?.resize?.(); this.wmap?.resize?.(); }); on('hit', (e) => { B.touched(e?.target); B.touched(e?.from); if (e?.target && (e.target === this.g.player || e.target === S.body) && !e.blocked) this.pained(num(e.amount) / (e.target.maxHp || 100)); });
    on('boss:start', (e) => { this.root.toggleAttribute('data-boss', true); B.intro(e?.creature); this.saw(e?.creature?.id, e?.creature); }); on('boss:phase', (e) => B.phase(num(e?.index), e?.name)); on('memory:won', (e) => this.after(0.6, () => B.memory(e))); on('boss:end', (e) => { this.root.toggleAttribute('data-boss', false); this.bossOver = { won: !!e?.won, c: e?.creature, t: this.time }; if (e && !e.won && this.g.player?.alive !== false) B.loss('It got away'); });
    on('win', (e) => { const c = e?.creature; if (c) { const r = S.ring(e.uid); this.after(0.5, () => B.victory({ id: c.id, uid: e.uid, boss: !!(e.boss || c.boss), first: r ? r.copies < 2 : true, name: r ? null : S.bodyName(c) })); this.wonAt = this.time; } }); on('ring:add', (e) => { if (!e?.id) return; this.known[e.id] = this.seen[e.id] = 1; this.form(e.id, S.ring(e.uid)); this.after(1.1, () => { if (this.time - (this.wonAt ?? -9) > 3 && !this.quietRings) B.victory({ id: e.id, uid: e.uid, first: e.first }); }); });
    on('cast', (e) => { const p = this.g.player, a = e?.actor; if (e?.move?.name && a && a !== p && a === S.partner) H.say(e.move.name, a.cls || S.cls(a.id)); }); on('warn', (e) => B.warn(e?.actor, e?.time, e?.hard)); on('call', (e) => B.reached(e?.state)); on('dull', (e) => { if (e?.actor && e.actor !== S.partner) return; const k = H.n.kit; restart(k, 'other'); this.cancel(this.otherT); this.otherT = this.after(2.7, () => k.classList.remove('other')); }); on('ability:no', (e) => { const o = H.moves.find((m) => m.key?.endsWith(e?.move?.id)); if (o) restart(o.m, 'no'); });
    on('region', (e) => this.region(e?.region)); on('lore', (e) => this.lore(e?.text, e?.title)); on('level', (e) => { const r = S.ring(e?.uid); if (r) H.toast(`${S.ringName(r)} reached level ${e.level}`, { id: r.id, kind: 'good' }); });
    on('item', (e) => { const it = S.item(e?.id), n = num(e?.n, 1); if (it && n > 0 && !e.quiet) H.got(e.id, n, it); }); on('piece', (e) => H.toast(e?.of ? `Ring piece found. ${e.n} of ${e.of}` : 'Ring piece found', { icon: 'piece', kind: 'good', id: S.creature(e?.id) ? e.id : null }));
    on('quest:start', (e) => H.toast('New quest: ' + this.questName(e?.id), { icon: 'quests', kind: 'good' })); on('quest:done', (e) => H.toast('Quest done: ' + this.questName(e?.id), { icon: 'crown', kind: 'great' })); on('player:down', () => this.down()); on('player:respawn', () => this.rise());
    on('ring:scene', (e) => this.root.toggleAttribute('data-cine', !!e?.on && /wear|form|evolve|rise|awaken/.test(e?.name || ''))); on('menu:open', () => H.prompt(''));
    const lock = () => { const had = this.locked; this.locked = document.pointerLockElement === this.g.renderer.domElement; if (had && !this.locked && !this.current && !this.letGo && this.g.ready && document.hasFocus()) this.open('pause'); this.letGo = false; }; document.addEventListener('pointerlockchange', lock);
    this.root.addEventListener('pointerover', (e) => { if (e.pointerType === 'touch') return; const n = e.target.closest?.('button,input'); const l = this.layer(); if (n && l?.contains(n) && n.tabIndex >= 0 && document.activeElement !== n && document.activeElement?.type !== 'text') { n.focus({ preventScroll: true }); } });
    this.root.addEventListener('click', (e) => { if (e.target.closest?.('button')) this.sound('ui_ok'); });
  }
  sound(n) { this.g.audio?.play?.(n); }
  cancel(t) { if (t) t.f = () => {}; return null; }
  after(s, f) { const t = { end: this.time + s, f }; this.timers.push(t); return t; }
  /** Remembers which bodies of a creature you have seen: `c` is a creature or a ring. The book shows the others as shadows. */
  form(id, c) { if (!id || !c) return; const k = this.S.look(c, this.S.creature(id)); if (!this.forms[id]?.[k]) (this.forms[id] ||= {})[k] = 1; }
  hasForm(id, look) { const F = this.forms[id]; if (F?.[look]) return true; if (this.S.owned.some((r) => { if (r.id !== id) return false; const k = this.S.look(r); return k === look || (typeof look === 'number' && typeof k === 'number' && look < k) || (k === 'r' && look === 3); })) return true; return !F && !!(this.seen[id] || this.known[id]) && look === 3; }
  saw(id, c) { this.form(id, c); if (id && this.S.creature(id) && !this.seen[id]) { this.seen[id] = 1; this.hud.toast(`New in your book: ${cap(this.S.creature(id).name)}`, { id }); } }
  questName(id) { const L = this.S.quests(), t = id || this.S.tracked(); return L.find((q) => q.id === t)?.name || (id ? cap(String(id).replace(/_/g, ' ')) : ''); }
  region(r) { if (!r) return; const name = typeof r === 'string' ? r : r.name, id = r.id || name; if (!name || this.regionNow === name) return; this.regionNow = name; const d = (this.g.data.world?.regions || []).find((q) => q.name === name) || {}, first = !this.wmap?.found?.(name); this.wmap?.find?.(name); this.discover(name, first ? d.look : ''); void id; }
  discover(name, line = '') { if (this.current === 'title' || this.g.combat?.boss) return; if (this.g.cinema?.on || this.veil.classList.contains('on')) { this.after(1, () => this.discover(name, line)); return; } /* never over a film or over black */ if (this.current) { this.later = [name, line]; return; } if (this.g.combat?.inFight) { this.after(3, () => this.discover(name, line)); return; } this.where.innerHTML = `<h1>${esc(name)}</h1><svg class="rule" viewBox="0 0 400 20" aria-hidden="true"><path d="M8 10H176M224 10H392" stroke="currentColor" stroke-width="1.4"/><circle cx="200" cy="10" r="7.4" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="184" cy="10" r="2" fill="currentColor"/><circle cx="216" cy="10" r="2" fill="currentColor"/></svg>${line ? `<p>${esc(line)}</p>` : ''}`; restart(this.where, 'on'); this.sound('region'); const n = (this.told = (this.told || 0) + 1); this.after(4.7, () => { if (n === this.told) this.where.classList.remove('on'); }); }
  pained(k) { css(this.pain, '--k', 1); this.painT = Math.min(1, 0.35 + k * 3); }
  danger(k) { this.lowK = k; }

  // ---------- pictures ----------
  ringPic(id, stage) { let u = null; try { u = this.g.rings?.icon?.(id, stage ? this.S.opt(stage) : undefined); } catch (e) { /* not ready */ } return u ? `<img class="pic" alt="" draggable="false" src="${u}">` : icon('ring'); }
  /** The face of a creature: a portrait when its model is there, its ring until then. */
  face(id, stage) { const p = this.stage?.portrait?.(id, stage); return p ? `<img class="pic pt" alt="" draggable="false" src="${p}">` : `<span data-face="${esc(id)}/${stage || 3}" style="display:contents">${this.ringPic(id, stage)}</span>`; }
  /** A whole creature, cut out, for shadows and stage pictures. `more` = extra classes; dark ones show only their shape. */
  figure(id, stage, more = '') { const p = this.stage?.portrait?.(id, stage, true); return `<span class="fig ${more}" data-face="${esc(id)}/${stage || 3}/f">${p ? `<img class="pic" alt="" draggable="false" src="${p}">` : this.ringPic(id, stage)}</span>`; }
  /** The face of a person from the story, or 'you'. */
  person(id) { const p = this.stage?.portrait?.('@' + id); return p ? `<img class="pic pt" alt="" draggable="false" src="${p}">` : `<span data-face="@${esc(id)}" style="display:contents">${icon('person')}</span>`; }
  /** The ring itself, large and sharp. */
  bigRing(id, stage) { const k = id + '/' + (stage || 3); let u = this.bigs.get(k); if (u === undefined) { try { u = this.g.rings?.models?.ringIcon?.(this.S.creature(id), { ...this.S.opt(stage), size: 384, game: this.g }) || null; } catch (e) { u = null; } if (this.bigs.size > 40) this.bigs.clear(); this.bigs.set(k, u); } return typeof u === 'string' ? `<img class="pic" alt="" draggable="false" src="${u}">` : this.ringPic(id, stage); }
  gotFace(id, url) { for (const n of $$(this.root, `[data-face="${id}"]`)) n.innerHTML = `<img class="pic ${id.endsWith('/f') ? '' : 'pt'}" alt="" draggable="false" src="${url}">`; }

  // ---------- opening and closing ----------
  /** The part of the page that has the keyboard right now. */
  layer() { return this.tag?.box?.() || this.talk?.box?.() || this.pages?.box?.() || this.front?.box?.() || null; }
  first() { const l = this.layer(); return l?.querySelector('[data-lead]') || l?.querySelector('[data-first]') || null; }
  setOpen(name) { if (name) this.where.classList.remove('on'); else if (this.later) { const L = this.later; this.later = null; this.after(0.6, () => this.discover(...L)); }
    const was = this.current; if (was === name) return; this.current = name; const g = this.g, I = g.input, menu = !!name; I.enabled = !menu; if (menu) { I.stick.x = I.stick.y = 0; if (document.pointerLockElement) { this.letGo = true; this.relock = true; I.unlock?.(); } }
    g.paused = !!name && !['title', 'dialogue', 'label', 'down', 'build', 'orders'].includes(name); this.root.toggleAttribute('data-calm', menu); if (!menu && this.relock && this.keys.dev === 'keys') { this.relock = false; g.renderer.domElement.requestPointerLock?.()?.catch?.(() => {}); }
    if (was) g.bus.emit('menu:close', { name: was }); if (name) g.bus.emit('menu:open', { name });
  }
  open(name, arg) { if (!this.pages) return; if (this.current === 'dialogue' || this.current === 'down' || this.tag?.on) return; this.battle?.n?.won?.classList.remove('on'); this.pages.show(name, arg); }
  close() { if (this.pages?.box?.()) this.pages.hide(); }
  back() { if (this.tag?.box?.()) return this.tag.leave(); if (this.talk?.box?.()) return this.talk.back(); if (this.pages?.box?.()) return this.pages.back(); if (this.front?.box?.()) this.front.back?.(); }
  enter() { if (this.tag?.box?.()) return this.keys.focus(this.tag.first(), true); if (this.talk?.box?.()) return this.talk.enter(); if (this.pages?.box?.()) { const f = this.first(); if (f) this.keys.focus(f, true); } else this.front?.enter?.(); }
  tab(d) { return this.tag?.box?.() || this.talk?.box?.() ? false : this.pages?.box?.() ? this.pages.tab(d) : false; }
  alt() { this.pages?.alt?.(); }
  stick(x, y, dt, pad) { this.pages?.stick?.(x, y, dt, pad); }
  tap(a) { const I = this.g.input; I.setAction(a, true); (this.taps ||= []).push([a, this.g.frame + 2]); }

  toast(t, o) { this.hud?.toast(t, o); } hint(ns, key, full, o) { this.battle?.hint(ns, key, full, o); } line(words, sign, c, done) { this.battle?.line(words, sign, c, done); } prompt(t, k) { this.hud?.prompt(this.current ? '' : t, k); } lore(t, title) { if (!t) return; if (this.g.combat?.inFight) { this.heldLore = [t, title]; return; } this.hud?.loreCard(t, title); } /* never across a fight: it waits until the fight is over */ victory(o) { this.battle?.victory(o); }
  dialogue(lines, o) { return this.talk ? this.talk.say(lines, o) : Promise.resolve(0); }
  /** The paper label on the bag. Resolves with the name when the paper is gone. */
  label(o) { return this.tag ? this.tag.ask(o) : Promise.resolve(o?.suggest || 'Wren'); }
  confirm(t, o) { return this.talk ? this.talk.ask(t, o) : Promise.resolve(true); }
  cinematic(on) { this.root.toggleAttribute('data-cine', !!on); }
  bossBar() {} lesson(id) { this.teach?.again?.(id); }
  title() { this.front ? this.front.show() : this.begin(false); }
  /** Throws the saved game away and starts again from the first morning. */
  restart() { const g = this.g; g.save.wipe(); g.save.write = () => false; const q = new URLSearchParams(location.search); q.set('new', '1'); q.set('skip', '1'); q.set('story', '1'); location.search = q.toString(); }
  begin(fresh) { const q = new URLSearchParams(location.search); if (q.get('new') && (q.get('story') || !q.get('flat')) && !q.get('keep')) { fresh = true; for (const k of ['new', 'skip', 'story']) q.delete(k); history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '')); } this.setOpen(null); if (fresh) { this.fade(true, 0.01); this.after(0.3, () => { if (!this.g.story?.scenes?.black) this.fade(false, 1.2); }); } this.g.bus.emit('game:start', { fresh }); this.teach?.start?.(fresh); const r = this.g.world?.regionAt?.(this.g.player.pos.x, this.g.player.pos.z); if (r) this.after(1.4, () => this.region(r)); }
  /** The black veil. It opens only after three more turns of the game: the first picture of a new place draws every shadow at once, nobody has to see that hitch. */
  fade(on, s = 0.5) { this.veil.style.transitionDuration = s + 's'; this.root.toggleAttribute('data-dark', !!on); /* words spoken in the dark stand above the veil */ if (on) { this.lift = 0; this.veil.classList.add('on'); } else if (this.veil.classList.contains('on')) this.lift = 3; }

  /** Closes the eyes, sleeps, opens them again. */
  async sleepy(h, o) {
    const g = this.g, V = g.survival; if (V?.ownFade) { V.sleep(h, o); return; } this.setOpen('down'); this.fade(true, 1.1); this.sound('sleep'); await new Promise((r) => setTimeout(r, 1200)); let v; try { v = await V?.sleep?.(h, o); if (!V?.sleep && g.world) g.world.hour = (num(g.world.hour, 12) + h) % 24; } catch (e) { console.error('sleep: ' + (e?.message || e)); } this.setOpen(null); this.fade(false, 1.6); if (v !== false && !v?.raid) this.after(0.8, () => this.toast('You slept well', { icon: 'rest', kind: 'good' }));
  }

  // ---------- falling and getting up ----------
  down() { this.front?.down?.(); if (!this.front) this.fade(true, 2.4); }
  rise() { this.front?.rise?.(); this.fade(false, 1.2); }

  update(dt) {
    this.time += dt; if (this.lift && --this.lift === 0) this.veil.classList.remove('on'); const g = this.g, I = g.input; const Q = this.taps; if (Q?.length) for (let i = Q.length - 1; i >= 0; i--) if (g.frame >= Q[i][1]) { I.setAction(Q[i][0], false); Q.splice(i, 1); }
    for (let i = this.timers.length - 1; i >= 0; i--) if (this.time >= this.timers[i].end) { const t = this.timers.splice(i, 1)[0]; t.f(); }
    this.keys.pad(dt); this.hotkeys(I);
    if (!g.paused && this.current !== 'title') { this.hud.update(dt); this.battle.update(dt); this.teach?.update(dt); this.touch?.update?.(dt); this.field?.update(dt); this.wild?.update(dt); this.grown?.update(dt); this.yard?.update(dt); if (!this.g.building?.hud) this.builder?.update(dt); this.match?.update(dt); if (!this.current) this.played = (this.played || 0) + dt; } const hot = !!this.g.combat?.inFight || !!this.g.combat?.boss; if (hot !== this.hot) { this.hot = hot; this.root.toggleAttribute('data-fight', hot); if (!hot) this.hud.after(); } if (this.heldLore && !hot && !this.talk?.on && !this.current) { const q = this.heldLore; this.heldLore = null; this.lore(...q); } this.hud.age(); this.talk?.update?.(dt); this.pages?.update?.(dt); this.front?.update?.(dt); this.stage?.update?.(dt); this.wmap?.update?.(dt);
    this.painT = Math.max(0, (this.painT || 0) - dt * 1.7); css(this.pain, 'opacity', (Math.max(this.painT, (this.lowK || 0) * (0.5 + 0.18 * Math.sin(this.time * 4))) || 0).toFixed(2));
  }
  hotkeys(I) {
    if (this.keys.binding || this.current === 'title' || this.current === 'down') return; if (this.keys.dev === 'pad' && this.current) { if (I.hitAny('menu')) this.back(); return; } if (I.hitAny('menu')) { if (this.talk?.box?.()) this.talk.back(); else if (this.current) this.back(); else this.open('pause'); return; }
    if (this.current === 'dialogue' || this.talk?.box?.() || document.activeElement?.type === 'text' || g_busy(this.g)) return; if (this.g.building?.active || this.g.arena?.match) return; for (const n of ['map', 'bag', 'quests', 'dex', 'care', 'pack']) if (I.hitAny(n) && !(n === 'map' && this.keys.dev === 'pad')) { if (this.current === n) this.close(); else this.open(n); return; }
  }
}
const g_busy = (g) => !!g.rings?.busy; export { $, medal, twelve, has, clamp };
