// Screens, controls, saving, and the loop that ties the rules, drawing and sound together.
(function () {
  'use strict';
  const { Sim, Bot, TPS } = window.DejaSim;
  const { Painter, poster, parade, INK, RED } = window.DejaPaint;
  const $ = id => document.getElementById(id);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const paint = new Painter($('game'), calm);
  const sound = new window.DejaSound();
  const DESKS = ['#ffc61a', '#ff8fb8', '#4fc3ff', '#ff8a3d', '#b69cff', '#3ed0b4'];
  const num = n => Math.round(n).toLocaleString('en-US');

  const store = {
    get(k, d) { try { const v = localStorage.getItem('dejayou.' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('dejayou.' + k, JSON.stringify(v)); } catch (e) { /* private mode: play on without saving */ } },
  };

  let state = 'title', sim, bot, mode = 'free', shown = 0, slow = 0, freeze = 0, wait = 0, lesson = -1, lessonAt = 0, endedAt = 0;

  // ---- Clock and names ----
  const dayName = d => (d === 1 ? 'Monday' : d === 2 ? 'Monday again' : d === 3 ? 'Still Monday' : d === 4 ? 'Yep, Monday' : 'Monday no. ' + d);
  function clockAt(tick) {
    const m = 540 + Math.floor(((tick % sim.cfg.day) / sim.cfg.day) * 48) * 10, h = Math.floor(m / 60);
    return `${((h + 11) % 12) + 1}:${String(m % 60).padStart(2, '0')} ${h < 12 ? 'am' : 'pm'}`;
  }
  const today = () => { const d = new Date(); return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate(); };
  const todayText = () => new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });

  // ---- Layout ----
  const shape = () => { const b = $('page').getBoundingClientRect(); return Math.max(0.5, Math.min(2, b.width / Math.max(1, b.height))); };
  function fit() {
    const b = $('page').getBoundingClientRect();
    if (!b.width || !b.height) return;
    if (state === 'title' && Math.abs(shape() - sim.w / sim.h) > 0.02) demo();
    const k = Math.min(b.width / sim.w, b.height / sim.h), w = Math.round(sim.w * k), h = Math.round(sim.h * k);
    $('game').style.width = w + 'px'; $('game').style.height = h + 'px';
    paint.size(w, h);
  }

  function show(id) { for (const s of ['title', 'paused', 'over']) $(s).hidden = s !== id; $('pause').hidden = state !== 'play'; document.body.classList.toggle('playing', state === 'play'); }

  function demo() {
    sim = new Sim({ aspect: shape(), seed: 1 + Math.floor(Math.random() * 1e6) });
    bot = new Bot({ greed: 3, seed: sim.seed });
    while (!sim.dead && sim.tick < 14 * TPS) sim.step(bot.think(sim));   // open mid-run
    sim.events.length = 0;
    paint.reset();
  }

  function home() {
    state = 'title'; demo(); show('title'); hint(''); fit();
    document.body.style.setProperty('--desk', DESKS[0]);
    $('day').textContent = 'Monday'; $('clock').textContent = '9:00 am'; $('bar').style.transform = 'scaleX(0)'; $('score').textContent = '';
    const best = store.get('best', 0), d = store.get('daily', {});
    $('bests').textContent = best || d.day === today()
      ? [best && `Best ${num(best)}`, d.day === today() && `Today's run ${num(d.score)}`].filter(Boolean).join(', ')
      : "Today's run: one set of coffees a day, the same for everyone.";
  }

  function start(m) {
    mode = m || mode;
    sound.start(); sound.fx('cup');
    paint.reset();
    state = 'play'; show(null);
    lesson = store.get('taught', false) ? -1 : 0; lessonAt = 0;
    hint(lesson === 0 ? (touchy ? 'Drag anywhere to steer. Get the coffee.' : 'Steer with the mouse or arrow keys. Get the coffee.') : '');
    sim = new Sim({ aspect: shape(), seed: mode === 'daily' ? today() : 1 + Math.floor(Math.random() * 1e9) });
    fit();
    shown = 0; slow = freeze = 0; want = null; stick = null;
    sound.day = 1; sound.play(true);
    document.body.style.setProperty('--desk', DESKS[0]);
    $('day').textContent = dayName(1);
    if (document.activeElement) document.activeElement.blur();
  }

  function hint(t) { $('hint').textContent = t; $('hint').hidden = !t; }
  function teach(ev) {
    if (lesson < 0) return;
    if (lesson === 0 && ev === 'echo') { lesson = 1; lessonAt = sim.tick; hint("That's you, a few seconds ago. Don't touch."); }
    else if (lesson === 1 && ev === 'tick' && sim.tick - lessonAt > 4.5 * TPS) { lesson = 2; hint('Cross your own trail to draw a loop around them.'); }
    else if ((lesson === 1 || lesson === 2) && ev === 'caught') { lesson = 3; lessonAt = sim.tick; hint('Two in one loop pays 4 times one. Four pays 16.'); }
    else if (lesson === 3 && ev === 'tick' && sim.tick - lessonAt > 5 * TPS) { lesson = -1; hint('The darker they get, the faster they walk and the more they pay.'); store.set('taught', true); }
  }

  function pause() { if (state !== 'play') return; state = 'pause'; sound.play(false); show('paused'); $('resume').focus({ preventScroll: true }); }
  function resume() { if (state !== 'pause') return; state = 'play'; show(null); sound.start(); sound.play(true); document.activeElement.blur(); }

  function tear() {
    const src = $('game'), old = document.createElement('canvas');
    old.width = src.width; old.height = src.height; old.className = 'torn';
    old.style.width = src.style.width; old.style.height = src.style.height;
    old.getContext('2d').drawImage(src, 0, 0);
    $('page').append(old);
    setTimeout(() => old.remove(), 800);
  }

  // ---- What the rules report each tick ----
  function handle(live) {
    for (const ev of sim.events) {
      if (ev.type === 'loop') {
        paint.loop(ev, sim, i => live && sound.fx('pop', i));
        if (!live) continue;
        const n = ev.got.length;
        if (n) { slow = Math.min(0.7, 0.12 + n * 0.07); teach('caught'); if (n >= 4) sound.fx('big'); } else sound.fx('miss');
      }
      if (ev.type === 'cup') { paint.burst(ev.x, ev.y, '#c9803f', 9, 150); if (live) { sound.fx('cup'); paint.say('+10', ev.x, ev.y - 20, 22); } }
      if (ev.type === 'cold') { paint.burst(ev.x, ev.y, '#b9b3cf', 7, 90); if (live) { sound.fx('cold'); paint.say('went cold', ev.x, ev.y - 14, 21); } }
      if (!live) continue;
      if (ev.type === 'echo') teach('echo');
      if (ev.type === 'close') { sound.fx('close'); paint.say('close! +5', sim.x, sim.y - 34, 19, RED, 0.7); }
      if (ev.type === 'dayoff') { sound.fx('dayoff'); paint.say('Day off earned', sim.w / 2, sim.h * 0.2, 38, '#e07b00', 1.8, 0.5); }
      if (ev.type === 'dayoffused') { sound.fx('dead'); paint.shake = 14; paint.burst(ev.e.x, ev.e.y, '#ff9d00', 26); paint.say('Used your day off', sim.w / 2, sim.h * 0.2, 36, '#e07b00', 1.6); slow = 0.5; }
      if (ev.type === 'monday') {
        tear(); freeze = 0.85; sound.day = ev.day; sound.fx('monday');
        $('day').textContent = dayName(ev.day);
        document.body.style.setProperty('--desk', DESKS[(ev.day - 1) % DESKS.length]);
        paint.say(dayName(ev.day), sim.w / 2, sim.h * 0.3, Math.min(64, sim.w / 8), INK, 1);
      }
      if (ev.type === 'dead') die();
    }
    sim.events.length = 0;
  }

  function die() {
    state = 'dying'; wait = calm ? 0.5 : 1.15; $('pause').hidden = true;
    sound.sink(); sound.fx('dead');
    paint.focus = { x: (sim.x + sim.dead.e.x) / 2, y: (sim.y + sim.dead.e.y) / 2 };
    paint.shake = calm ? 0 : 22;
    paint.burst(sim.x, sim.y, RED, 24, 320);
  }

  function agoText() { const s = Math.max(1, Math.round(sim.dead.ago)); return s === 1 ? '1 second' : s + ' seconds'; }

  function finish() {
    state = 'over'; endedAt = performance.now(); sound.play(false);
    const { e } = sim.dead, key = mode === 'daily' ? 'daily' : 'best';
    let before = store.get(key, mode === 'daily' ? {} : 0);
    if (mode === 'daily') before = before.day === today() ? before.score : 0;
    const top = sim.score > before;
    if (top) store.set(key, mode === 'daily' ? { day: today(), score: sim.score } : sim.score);
    $('cause').textContent = `Taken out by yourself from ${agoText()} ago`;
    const born = clockAt(e.b) + (Math.floor(e.b / sim.cfg.day) < sim.day - 1 ? ' last Monday' : '');
    $('detail').textContent = e.tier === 2 ? `They had been pacing since ${born} and were not in the mood.`
      : e.tier === 1 ? `They had been doing laps since ${born}.`
      : sim.dead.ago < 4 ? 'You hardly had time to become a different person.'
      : `They had only popped out for coffee at ${born}.`;
    $('total').textContent = num(sim.score);
    $('record').textContent = top ? (before ? 'New best' : mode === 'daily' ? "Today's first score" : 'First score') : `Best ${num(before)}`;
    const mondays = sim.day - 1;
    $('stats').textContent = `${mondays} ${mondays === 1 ? 'Monday' : 'Mondays'} survived, ${sim.caught} of you caught, ${sim.bestLoop} in your best loop.`;
    $('copy').textContent = 'Copy result';
    const pic = $('print'), wide = innerWidth > 620;
    pic.height = 1; hint(''); show('over');
    poster(pic, sim, 330, wide ? 400 : 330 * pic.clientHeight / pic.clientWidth, 2);
    $('over').scrollTop = 0;
  }

  // ---- Sharing ----
  function resultText() {
    const rows = sim.perDay.map((n, i) => 'MON ' + '🔵'.repeat(Math.min(10, n)) + (n > 10 ? '+' + (n - 10) : '') + (i === sim.perDay.length - 1 ? '💥' : ''));
    const cut = rows.length > 8 ? [...rows.slice(0, 3), `(${rows.length - 6} more Mondays)`, ...rows.slice(-3)] : rows;
    let link = '';
    try { if (window.top === window && /^https?:$/.test(location.protocol)) link = '\n' + location.origin + location.pathname; } catch (e) { /* framed */ }
    return `Déjà You${mode === 'daily' ? ', ' + todayText() : ''}: ${num(sim.score)}\n${cut.join('\n')}\nTaken out by myself from ${agoText()} ago${link}`;
  }
  async function copy() {
    const text = resultText();
    try { await navigator.clipboard.writeText(text); $('copy').textContent = 'Copied'; }
    catch (e) {
      const t = document.createElement('textarea');
      t.value = text; t.style.cssText = 'position:fixed;opacity:0'; document.body.append(t); t.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch (x) { /* blocked */ }
      t.remove(); $('copy').textContent = ok ? 'Copied' : "Couldn't copy";
    }
  }
  let saver = null;
  const fileSave = async (name, blob) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); };
  if (window.claude && window.claude.use) window.claude.use('downloads').then(d => { if (d) { saver = (filename, data) => d.save({ filename, data }); $('save').hidden = false; } }).catch(() => {});
  else { saver = fileSave; $('save').hidden = false; }
  function save() {
    const W = 1080, H = 1350, cv = document.createElement('canvas'), art = document.createElement('canvas');
    cv.width = W; cv.height = H;
    poster(art, sim, 960, 900, 1);
    const c = cv.getContext('2d'), fat = s => (c.font = `${s}px "Bagel Fat One", sans-serif`);
    c.fillStyle = DESKS[(sim.day - 1) % DESKS.length]; c.fillRect(0, 0, W, H);
    c.fillStyle = '#fff'; c.strokeStyle = INK; c.lineWidth = 8; c.fillRect(56, 56, 968, 908); c.drawImage(art, 60, 60); c.strokeRect(56, 56, 968, 908);
    c.fillStyle = INK; c.textBaseline = 'alphabetic';
    fat(170); c.fillText(num(sim.score), 52, 1140);
    fat(48); c.fillText('Taken out by myself', 56, 1220); c.fillText(`from ${agoText()} ago`, 56, 1276);
    c.textAlign = 'right'; fat(60); c.fillText('Déjà You', 1024, 1276);
    cv.toBlob(b => b && saver(`deja-you-${sim.score}.png`, b).catch(() => {}), 'image/png');
  }

  // ---- Controls: mouse aims, a finger drags like a stick, keys point ----
  let want = null, mouse = null, stick = null, touchy = matchMedia('(pointer: coarse)').matches;
  const keys = new Set(), DIRS = { ArrowUp: [0, -1], KeyW: [0, -1], ArrowDown: [0, 1], KeyS: [0, 1], ArrowLeft: [-1, 0], KeyA: [-1, 0], ArrowRight: [1, 0], KeyD: [1, 0] };
  const world = e => { const b = $('game').getBoundingClientRect(); return { x: ((e.clientX - b.left) / b.width) * sim.w, y: ((e.clientY - b.top) / b.height) * sim.h }; };
  addEventListener('pointerdown', e => {
    if (state !== 'play' || e.target.closest('button')) return;
    if (e.pointerType === 'mouse') { mouse = world(e); return; }
    touchy = true; mouse = null; stick = { id: e.pointerId, x: e.clientX, y: e.clientY };
  });
  addEventListener('pointermove', e => {
    if (state !== 'play') return;
    if (e.pointerType === 'mouse') { mouse = world(e); keys.clear(); return; }
    if (!stick || stick.id !== e.pointerId) return;
    const dx = e.clientX - stick.x, dy = e.clientY - stick.y, d = Math.hypot(dx, dy), far = 42;
    if (d > 7) want = { x: dx, y: dy };
    if (d > far) { stick.x += dx * (1 - far / d); stick.y += dy * (1 - far / d); }
  });
  for (const t of ['pointerup', 'pointercancel']) addEventListener(t, e => { if (stick && stick.id === e.pointerId) stick = null; });
  addEventListener('keydown', e => {
    if (DIRS[e.code] && state === 'play') { keys.add(e.code); mouse = null; e.preventDefault(); return; }
    if (e.repeat) return;
    if (e.code === 'Escape' || e.code === 'KeyP') { if (state === 'play') pause(); else if (state === 'pause') resume(); }
    const onButton = document.activeElement && document.activeElement.tagName === 'BUTTON';
    if ((e.code === 'Space' || e.code === 'Enter') && !onButton) {
      if (state === 'title') { e.preventDefault(); start('free'); }
      else if (state === 'over' && performance.now() - endedAt > 350) { e.preventDefault(); start(); }
    }
    if (e.code === 'KeyR' && state === 'over') start();
  });
  addEventListener('keyup', e => keys.delete(e.code));
  function steer() {
    if (keys.size) { let x = 0, y = 0; for (const k of keys) { x += DIRS[k][0]; y += DIRS[k][1]; } return { x, y }; }
    if (mouse) { const x = mouse.x - sim.x, y = mouse.y - sim.y; return Math.hypot(x, y) > 12 ? { x, y } : null; }
    return want;
  }
  addEventListener('blur', () => { keys.clear(); pause(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });

  $('play').onclick = () => start('free');
  $('daily').onclick = () => start('daily');
  $('again').onclick = () => start();
  $('home').onclick = $('quit').onclick = home;
  $('pause').onclick = pause;
  $('resume').onclick = resume;
  $('copy').onclick = copy;
  $('save').onclick = save;
  const setSound = on => { sound.setOn(on); $('sound').setAttribute('aria-pressed', on); $('sound').setAttribute('aria-label', on ? 'Sound on' : 'Sound off'); store.set('sound', on); };
  $('sound').onclick = () => { setSound(!sound.on); sound.start(); $('sound').blur(); };
  setSound(store.get('sound', true));

  // ---- The loop ----
  let last = 0, bank = 0;
  function frame(ms) {
    requestAnimationFrame(frame);
    const dt = Math.min(0.05, (ms - last) / 1000 || 0); last = ms;
    if (state === 'pause') return;
    let rate = 1;
    if (freeze > 0) { freeze -= dt; rate = 0; }
    else if (slow > 0) { slow -= dt; rate = calm ? 0.6 : 0.22; }
    if (state === 'play' || state === 'title') {
      bank += dt * rate * TPS;
      while (bank >= 1) {
        bank--;
        if (state === 'title') { sim.step(bot.think(sim)); handle(false); if (sim.dead || sim.tick > 90 * TPS) { demo(); bank = 0; break; } }
        else { sim.step(steer()); teach('tick'); handle(true); if (state !== 'play' || freeze > 0) { bank = 0; break; } }
      }
    }
    if (state === 'dying' && (wait -= dt) <= 0) finish();
    if (state === 'title') parade($('hero'), ms / 1000, calm);
    else {
      shown += (sim.score - shown) * Math.min(1, dt * 12);
      const s = num(sim.score - shown < 1 ? sim.score : shown);
      if ($('score').textContent !== s) $('score').textContent = s;
      const c = clockAt(sim.tick);
      if ($('clock').textContent !== c) $('clock').textContent = c;
      $('bar').style.transform = `scaleX(${(sim.tick % sim.cfg.day) / sim.cfg.day})`;
      sound.voices = sim.echoes;
    }
    paint.draw(sim, dt * (slow > 0 ? 0.75 : 1), ms / 1000);
  }

  demo(); home();
  const ro = new ResizeObserver(fit);
  ro.observe($('page'));
  requestAnimationFrame(frame);
  // For tests and curious people in the console.
  window.dejaYou = { get sim() { return sim; }, get state() { return state; }, resultText, Bot, press: d => { want = d; mouse = null; } };
})();
