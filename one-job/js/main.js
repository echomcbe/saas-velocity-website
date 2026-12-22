// One Job: menus, the flow of a run, promotions, warnings and the letter.
(function () {
  'use strict';
  const { Pen, C, SIGN } = window.OneDraw, { JOBS, Shift, W, H, clamp } = window.OneJobs, $ = id => document.getElementById(id);
  const cv = $('game'), pen = new Pen(cv.getContext('2d')), sound = new window.OneSound(), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const PAGE = '';                                    // public address to share when this page cannot tell its own
  const store = { get(k, d) { try { const v = localStorage.getItem('onejob.' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem('onejob.' + k, JSON.stringify(v)); } catch (e) { /* not saved */ } } };
  const rng = a => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const RANKS = [[0, 'Intern'], [4, 'Trainee'], [8, 'Assistant'], [12, 'Assistant to the Assistant'], [17, 'Supervisor'], [22, 'Regional Manager'], [28, 'Vice President of Things'], [35, 'Chief Everything Officer'], [45, 'Legend of the Office']];
  const rank = n => RANKS.filter(r => n >= r[0]).pop()[1], a = t => (/^[aeiou]/i.test(t) ? 'an ' : 'a ') + t;
  const day = () => { const d = new Date(); return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate(); };
  const PCOL = ['r', 'b', 'g', 'y', 'w', 'r'];

  let state = 'menu', run = null, job = null, t = 0, len = 1, card = null, view = { k: 1, x: 0, y: 0 }, vw = 0, vh = 0, shake = 0, demo = null, demoR = rng(Date.now() | 0), sign = 'y', bits = [], practise = null;
  const p = { x: 180, y: 300, down: false }, q = { x: 180, y: 300, down: false };

  // ---- A run ----
  function start(mode, heads = 1) {
    sound.start(); const seed = mode === 'daily' ? day() : (Math.random() * 1e9) | 0, r = rng(seed);
    run = { mode, r, n: 0, sins: [], bag: [], people: Array.from({ length: heads }, (_, i) => ({ no: i + 1, sins: [], n: 0 })), who: 0, last: null };
    if (mode === 'free' && !store.get('best', 0)) run.bag = ['cat', 'reply', 'bags', 'door', 'baby', 'button'].map(id => JOBS.find(j => j.id === id)).reverse();     // a friendly first morning
    state = 'card'; screen(null); heads > 1 ? pass() : next();
  }
  const pace = () => Math.min(2, 1 + run.n * 0.02), level = () => Math.min(5, Math.floor(run.n / (run.people.length > 1 ? 5 : 7)));

  function draw1() {
    if (!run.bag.length) { const l = JOBS.slice(); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(run.r() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } if (l[l.length - 1] === run.last) l.reverse(); run.bag = l; }
    return run.bag.pop();
  }
  function next() {
    const j = practise || draw1(); run.last = j; job = new Shift(j, rng((run.r() * 1e9) | 0), practise ? Math.min(5, run.n) : level(), k => sound.fx(k));
    sound.pace = pace(); state = 'card'; t = 0; len = Math.max(0.78, 1.25 / pace()); colour(j.c); sound.fx('card'); sound.play(true); p.down = false; 
  }
  function pass() { state = 'pass'; t = 0; const m = run.people[run.who]; colour(PCOL[m.no - 1]); sound.play(false); }
  function colour(c) { sign = c; const g = SIGN[c]; document.body.style.setProperty('--bg', g.bg); document.body.classList.toggle('light', g.ink === C.w); }

  function done() {
    const win = job.s.done > 0, id = job.job.id, seen = store.get('seen', {}), e = seen[id] || { p: 0, w: 0 }, m = run.people[run.who];
    e.p++; if (win) e.w++; seen[id] = e; store.set('seen', seen);
    run.n++; state = 'result'; t = 0;
    if (win) { m.n++; sound.fx('win'); len = 0.62 / Math.sqrt(pace()); burst(180, 200, SIGN[sign].ink === C.w ? [C.w, C.y] : [C.k, C.r, C.w], 16); }
    else { m.sins.push(job.sin); sound.play(false); sound.fx('stamp'); setTimeout(() => sound.fx('lose'), 160); len = 1.75; shake = calm ? 0 : 14; if (navigator.vibrate) try { navigator.vibrate(90); } catch (x) { /* no */ } }
  }
  function after() {
    const win = job.s.done > 0, solo = run.people.length === 1, m = run.people[run.who];
    if (practise) return run.n >= 5 ? file() : next();
    if (solo) { if (m.sins.length >= 3) return fired(); if (win && RANKS.some(r => r[0] && r[0] === m.n)) { state = 'promo'; t = 0; len = 1.7; colour('g'); sound.play(false); sound.fx('promo'); burst(180, 150, [C.y, C.w, C.o], 40); return; } return next(); }
    const live = run.people.filter(o => o.sins.length < 2); if (live.length === 1) return won(live[0]);
    do run.who = (run.who + 1) % run.people.length; while (run.people[run.who].sins.length >= 2); pass();
  }

  // ---- The letter ----
  function fired() {
    const m = run.people[0], n = m.n, key = run.mode === 'daily' ? 'daily' : 'best', old = run.mode === 'daily' ? (store.get('daily', {}).day === day() ? store.get('daily', {}).n : -1) : store.get('best', 0);
    if (n > old) store.set(key, run.mode === 'daily' ? { day: day(), n } : n);
    if (run.mode === 'daily') { const s = store.get('streak', { day: 0, n: 0 }), y = new Date(); y.setDate(y.getDate() - 1); const yd = y.getFullYear() * 10000 + (y.getMonth() + 1) * 100 + y.getDate(); if (s.day !== day()) store.set('streak', { day: day(), n: s.day === yd ? s.n + 1 : 1 }); }
    run.rank = rank(n); run.days = n;
    $('body').textContent = `After ${n} ${n === 1 ? 'job' : 'jobs'} as ${a(run.rank)}, we are letting you go. You:`;
    fillSins(m.sins); $('close').textContent = n < 4 ? 'Please return the lanyard.' : n < 12 ? 'Your mug has been given to Greg.' : n < 22 ? 'The office will be quieter. That is good.' : 'Security is honestly quite sad about this.';
    $('to').hidden = false; $('stamp').textContent = 'Fired';
    const st = store.get('streak', { n: 0 }).n;
    $('best').textContent = dare && n > dare.n ? `You outlasted ${dare.who} by ${n - dare.n}.` : dare && run.mode === 'free' ? `${dare.who} still leads, ${dare.n} to ${n}.` : run.mode === 'daily' ? `Today's shift: ${Math.max(n, old)} jobs.${st > 1 ? ` ${st} days in a row.` : ''}` : n > old ? (old > 0 ? `New best: ${n} jobs` : `${n} jobs. That's your record to beat.`) : `Best: ${old} jobs`;
    $('again').textContent = 'Get rehired'; end('fired');
  }
  function won(w) {
    run.rank = null; $('to').hidden = true; $('body').textContent = `Player ${w.no} is the last one employed. Everyone else:`;
    fillSins(run.people.filter(o => o !== w).map(o => `Player ${o.no}: ${o.sins[o.sins.length - 1]}`)); $('close').textContent = 'The winner may now buy the snacks.'; $('stamp').textContent = 'Hired'; $('best').textContent = `Player ${w.no} wins`; $('again').textContent = 'Same again'; end('promo');
  }
  function fillSins(l) { $('sins').replaceChildren(...l.map(s => { const li = document.createElement('li'); li.textContent = s; return li; })); }
  function end(fx) { state = 'over'; colour('y'); sound.play(false); sound.fx(fx); $('date').textContent = new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }); $('name').value = store.get('name', ''); $('copy').textContent = run.people.length > 1 ? 'Copy result' : 'Copy and dare a friend'; $('save').hidden = !saver; screen('over'); $('over').scrollTop = 0; endAt = performance.now(); }
  let endAt = 0;
  $('name').oninput = () => store.set('name', $('name').value.trim());

  // ---- Dares: the link carries a name and a score, nothing else ----
  let dare = null;
  function readDare() { const m = /^#beat-(\d{1,3})-([a-z0-9]{1,14})$/i.exec(location.hash); dare = m ? { n: +m[1], who: m[2][0].toUpperCase() + m[2].slice(1) } : null; $('dare').hidden = !dare; if (dare) $('dare').textContent = `${dare.who} got fired after ${dare.n} jobs. Last longer.`; }
  function link() { const who = ($('name').value.trim().normalize('NFD').replace(/[^a-z0-9]/gi, '').slice(0, 14) || 'yourfriend').toLowerCase(); let base = PAGE; try { if (window.top === window && /^https?:$/.test(location.protocol)) base = location.origin + location.pathname; } catch (e) { /* framed */ } return base ? `${base}#beat-${run.days}-${who}` : ''; }
  function text() {
    if (run.people.length > 1) return `One Job\n${$('best').textContent}\n${[...$('sins').children].map(l => l.textContent).join('\n')}`;
    const l = link(); return `I got FIRED.\nPosition: ${run.rank} (${run.days} ${run.days === 1 ? 'job' : 'jobs'})\nReasons:\n${run.people[0].sins.map((s, i) => `${i + 1}. ${s}`).join('\n')}\nThink you'd last longer?${l ? '\n' + l : ''}`;
  }
  $('copy').onclick = async () => { const s = text(); let ok = true; try { await navigator.clipboard.writeText(s); } catch (e) { const x = document.createElement('textarea'); x.value = s; x.style.cssText = 'position:fixed;opacity:0'; document.body.append(x); x.select(); try { ok = document.execCommand('copy'); } catch (y) { ok = false; } x.remove(); } $('copy').textContent = ok ? 'Copied. Now send it.' : "Couldn't copy"; };
  let saver = null;
  if (window.claude && window.claude.use) window.claude.use('downloads').then(d => { if (d) { saver = (filename, data) => d.save({ filename, data }); $('save').hidden = false; } }).catch(() => {});
  else saver = async (n, b) => { const l = document.createElement('a'); l.href = URL.createObjectURL(b); l.download = n; l.click(); setTimeout(() => URL.revokeObjectURL(l.href), 5000); };
  $('save').onclick = () => {
    const k = document.createElement('canvas'); k.width = 1080; k.height = 1350; const c = k.getContext('2d'), g = new Pen(c).use('y'); c.fillStyle = C.y; c.fillRect(0, 0, 1080, 1350);
    c.save(); c.translate(540, 640); c.rotate(-0.02); g.box(-448, -548, 920, 1100, 0, C.k); g.box(-470, -570, 920, 1100, 0, C.w, C.k, 10); c.translate(-420, -510);
    const wrap = (s, x, y, z, w, wt) => { c.font = `${wt} ${z}px Overpass, sans-serif`; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.fillStyle = C.k; let line = ''; for (const o of s.split(' ')) { if (c.measureText(line + o).width > w) { c.fillText(line, x, y); y += z * 1.2; line = ''; } line += o + ' '; } c.fillText(line, x, y); return y + z * 1.2; };
    let y = wrap('Human Resources', 0, 50, 34, 800, 800); c.fillRect(0, 78, 820, 8); y = wrap('Notice of termination', 0, 175, 74, 820, 900);
    const who = $('name').value.trim(); if (!$('to').hidden) y = wrap(`Dear ${who || 'former employee'},`, 0, y + 22, 40, 820, 800); y = wrap($('body').textContent, 0, y + 14, 40, 820, 600) + 14;
    [...$('sins').children].forEach((l, i) => { wrap(i + 1 + '.', 0, y, 48, 90, 900); y = wrap(l.textContent, 62, y, 48, 750, 900) + 8; }); wrap($('close').textContent, 0, Math.max(y + 24, 940), 36, 470, 600);
    c.translate(660, 960); c.rotate(-0.2); c.globalAlpha = 0.9; g.box(-150, -62, 300, 124, 16, null, C.r, 14); g.text($('stamp').textContent, 0, 2, 92, C.r); c.restore(); g.text('One Job', 540, 1282, 74, C.k);
    k.toBlob(b => b && saver('fired.png', b).catch(() => {}), 'image/png');
  };

  // ---- Screens ----
  function screen(id) { for (const s of ['count', 'file', 'over']) $(s).hidden = s !== id; if (id) colour('y'); document.body.classList.toggle('menu', state === 'menu' && !id); }
  function menu() { state = 'menu'; practise = null; run = null; colour('y'); sound.play(false); newDemo(); screen(null); $('daily').textContent = store.get('daily', {}).day === day() ? `Today: ${store.get('daily', {}).n}` : "Today's shift"; const n = store.get('best', 0); $('record').textContent = n ? `Employee record (best ${n})` : 'Employee record'; }
  function file() {
    menu(); const seen = store.get('seen', {}), k = JOBS.filter(j => seen[j.id]).length, m = JOBS.filter(j => seen[j.id] && seen[j.id].w >= 5).length;
    $('totals').textContent = `${k} of ${JOBS.length} jobs seen, ${m} mastered. Win a job 5 times to master it. Tap one to practise.`;
    $('jobs').replaceChildren(...JOBS.map(j => { const b = document.createElement('button'), s = seen[j.id]; b.type = 'button'; b.disabled = !s; b.className = s ? j.c : ''; b.textContent = s ? j.say || (j.id === 'wires' ? 'Cut the right wire' : j.id === 'door' ? 'Open the door' : 'The button') : 'Not seen yet'; if (s) { const x = document.createElement('small'); x.textContent = s.w >= 5 ? 'Mastered' : `${s.w} of 5`; b.append(x); b.onclick = () => { practise = j; start('practise'); }; } return b; })); screen('file');
  }
  $('play').onclick = () => start('free'); $('daily').onclick = () => start('daily'); $('party').onclick = () => screen('count'); $('record').onclick = file; $('home').onclick = menu;
  $('again').onclick = () => start(run.mode, run.people.length); document.querySelectorAll('.back').forEach(b => (b.onclick = menu));
  $('heads').replaceChildren(...[2, 3, 4, 5, 6].map(n => { const b = document.createElement('button'); b.type = 'button'; b.textContent = n; b.onclick = () => start('party', n); return b; }));
  const mute = on => { sound.set(on); $('mute').setAttribute('aria-pressed', on); $('mute').setAttribute('aria-label', on ? 'Sound on' : 'Sound off'); store.set('sound', on); }; $('mute').onclick = () => { sound.start(); mute(!sound.on); }; mute(store.get('sound', true));

  // ---- Pointer: a tap quicker than one frame still counts ----
  let touch = false, fresh = false, let_go = false;
  const used = () => { fresh = false; if (let_go) { p.down = false; let_go = false; } };
  const move = e => { p.x = clamp((e.clientX - view.x) / view.k, -30, W + 30); p.y = clamp((e.clientY - view.y) / view.k, -60, H + 80); };
  addEventListener('pointerdown', e => { if (e.target.closest('button,input,section')) return; move(e); touch = e.pointerType === 'touch'; p.down = fresh = true; let_go = false; if (job) job.was = false; if (state === 'pass' && t > 0.35) { sound.start(); next(); } });
  addEventListener('pointermove', move); for (const n of ['pointerup', 'pointercancel', 'blur']) addEventListener(n, () => { if (fresh) let_go = true; else p.down = false; });
  addEventListener('contextmenu', e => { if (state !== 'over') e.preventDefault(); });
  addEventListener('keydown', e => { if (e.target.tagName === 'INPUT' || e.target.tagName === 'BUTTON') return; if (e.code === 'Space' || e.code === 'Enter') { if (state === 'menu') start('free'); else if (state === 'over' && performance.now() - endAt > 500) start(run.mode, run.people.length); else if (state === 'pass') next(); } if (e.code === 'Escape' && state !== 'menu') menu(); });
  addEventListener('hashchange', readDare);

  // ---- Drawing ----
  function burst(x, y, cols, n) { if (calm) return; for (let i = 0; i < n; i++) { const g = Math.random() * 6.283, v = 120 + Math.random() * 260; bits.push({ x, y, vx: Math.cos(g) * v, vy: Math.sin(g) * v - 90, c: cols[i % cols.length], t: 0, r: 4 + Math.random() * 7, a: g }); } }
  function newDemo() { const l = JOBS.filter(j => !demo || j !== demo.job); demo = new Shift(l[Math.floor(demoR() * l.length)], rng((demoR() * 1e9) | 0), 0); demo.end = 0; if (state === 'menu' && $('file').hidden && $('count').hidden) colour(demo.job.c === 'w' ? 'y' : demo.job.c); }
  function layout() {
    vw = innerWidth; vh = innerHeight; const d = Math.min(2.5, devicePixelRatio || 1); if (cv.width !== Math.round(vw * d) || cv.height !== Math.round(vh * d)) { cv.width = Math.round(vw * d); cv.height = Math.round(vh * d); } view.d = d;
    const wide = vw / vh > 1.1; if (state === 'menu') { const need = wide ? 612 : 612 + 0; const room = wide ? vh : vh - ($('menu').offsetHeight + 16); view.k = Math.min(vw / (wide ? 860 : 384), room / need); view.x = wide ? vw * 0.30 - 180 * view.k : (vw - W * view.k) / 2; view.y = (room - need * view.k) / 2 + 116 * view.k; }
    else { view.k = Math.min(vw / 384, vh / 590); view.x = (vw - W * view.k) / 2; view.y = (vh - 590 * view.k) / 2 + 84 * view.k; }
  }
  function stage(s, shift, hideSay) {       // the sign itself
    const c = pen.c, G = SIGN[s]; pen.use(shift.job.c); c.save(); pen.box(0, 0, W, H, 22, pen.bg); c.clip(); shift.job.draw(shift.s, pen); c.restore(); pen.use(s); pen.box(0, 0, W, H, 22, null, G.ink, 9);
    if (!hideSay) { const dk = G.ink === C.w; pen.box(-4.5, H + 14, W + 9, 62, 14, dk ? C.w : C.k); pen.text(shift.say, W / 2, H + 45, 33, dk ? G.bg : C.w, { max: W - 26 }); }
  }
  const pop = (x, s = 1.7) => (calm ? 1 : x <= 0 ? 0 : x >= 1 ? 1 : 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2);
  function hud(m) {
    const c = pen, ink = c.ink, lives = run.people.length > 1 ? 2 : 3; if (practise) c.text(`Practice ${Math.min(5, run.n + 1)} of 5`, 0, -40, 24, ink, { a: 'left' });
    else { c.text(run.people.length > 1 ? `Player ${m.no}` : String(m.n), 0, -46, 46, ink, { a: 'left', max: 150 }); const x0 = run.people.length > 1 ? 160 : 18 + String(m.n).length * 27; c.text(run.people.length > 1 ? '' : m.n === 1 ? 'job done' : 'jobs done', x0, -56, 15, ink, { a: 'left', w: 700 }); if (run.people.length < 2) c.text(rank(m.n), x0, -37, 19, ink, { a: 'left', w: 900, max: 206 - x0 });
      for (let i = 0; i < lives; i++) { const on = i < m.sins.length, x = 214 + i * 34; c.box(x, -62, 27, 32, 5, on ? (ink === C.w ? C.y : C.r) : null, ink, 4); if (on) c.text('!', x + 13.5, -46, 25, ink === C.w ? C.k : C.w); } }
    if (state === 'play') { const f = job.left, w = W + 9; c.box(-4.5, H + 86, w, 16, 8, ink === C.w ? 'rgba(255,255,255,.25)' : 'rgba(20,19,15,.18)'); c.box(-4.5, H + 86, w * f, 16, 8, f < 0.3 ? (ink === C.w ? C.y : C.r) : ink); }
  }
  let last = 0;
  function frame(ms) {
    requestAnimationFrame(frame); const dt = Math.min(0.05, (ms - last) / 1000 || 0); last = ms; layout(); t += dt;
    const c = pen.c; c.setTransform(view.d, 0, 0, view.d, 0, 0); c.fillStyle = SIGN[sign].bg; c.fillRect(0, 0, vw, vh); if (state === 'over') return;
    shake *= Math.exp(-9 * dt); c.translate(view.x + (Math.random() - 0.5) * shake, view.y + (Math.random() - 0.5) * shake); c.scale(view.k, view.k); pen.use(sign);
    if (state === 'menu') {
      demo.auto(dt, q); demo.step(dt, q); if (demo.s.done && (demo.end += dt) > 0.9) newDemo(); pen.use(sign);
      pen.text('One Job', W / 2 - 14, -58, 80, pen.ink, { max: W - 60 }); stage(sign, demo);
    } else if (state === 'pass') {
      const m = run.people[run.who], s = pop(t / 0.3); pen.at(W / 2, 150, 0, s, () => { pen.circle(0, 0, 118, pen.ink); pen.text(String(m.no), 0, 0, 170, pen.bg); }); pen.text('Pass to', W / 2, -20, 44); pen.text(`Player ${m.no}`, W / 2, 316, 62); pen.text('Tap when you have the phone', W / 2, 372, 21); if (m.sins.length) pen.text('One mistake left', W / 2, 410, 21);
    } else if (state === 'promo') {
      pen.at(W / 2, 150, 0, pop(t / 0.35), () => { pen.person(0, -40, 1.7, { hands: [[-38, -46], [38, -46]], elbow: [[-36, 0], [36, 0]], look: 0, eye: pen.bg, mouth: 1 }); }); pen.text('Promoted', W / 2, -24, 66, null, { max: W }); pen.text('You are now', W / 2, 318, 22); pen.text(rank(run.people[0].n), W / 2, 362, 48, C.y, { max: W });  if (t > len) next();
    } else {
      const m = run.people[run.who];
      if (state === 'card') {
        const g = SIGN[job.job.c], s = pop(t / 0.26); hud(m); stage(sign, job, true); pen.box(0, 0, W, H, 22, g.bg, g.ink, 9);
        pen.at(W / 2, H / 2, (1 - Math.min(1, t / 0.26)) * -0.25, s, () => { const w = job.say.toUpperCase().split(' '), L = []; let l = ''; for (const o of w) { if ((l + o).length > 10 && l) { L.push(l.trim()); l = ''; } l += o + ' '; } L.push(l.trim()); const z = Math.min(74, 300 / L.length, 520 / Math.max(...L.map(x => x.length))); L.forEach((x, i) => pen.text(x, 0, (i - (L.length - 1) / 2) * z * 0.98, z, g.ink, { max: W - 34 })); });
        if (t > len) { state = 'play'; t = 0; p.down = false; job.was = false; if (touch) { p.x = 180; p.y = 300; } }
      } else if (state === 'play') { job.step(dt * pace(), p); used(); hud(m); stage(sign, job); if (job.s.done) done(); }
      else if (state === 'result') {
        job.step(dt * pace(), p); hud(m); stage(sign, job); const win = job.s.done > 0;
        if (win) pen.at(W / 2, H / 2, 0, pop(t / 0.22), () => { pen.circle(0, 0, 74, C.g, C.w, 9); pen.line([[-32, 2], [-9, 26], [35, -24]], C.w, 19); });
        else { const s = pop(t / 0.24), z = Math.max(1, 2.4 - t * 8); pen.at(W / 2, H / 2 + 6, -0.06, s * z, () => { pen.box(-172, -72, 344, 144, 14, C.r, C.w, 8); const w = job.sin.split(' '), L = ['']; for (const o of w) { if ((L[L.length - 1] + o).length > 19) L.push(''); L[L.length - 1] += o + ' '; } const y = L.length > 2 ? 24 : 30; L.slice(0, 3).forEach((x, i) => pen.text(x.trim(), 0, -20 + (i - (Math.min(3, L.length) - 1) / 2) * y, y - 1, C.w, { max: 316 })); const k = m.sins.length, of = run.people.length > 1 ? 2 : 3; pen.text(practise ? 'Try again' : k >= of ? 'That was the last one' : k === of - 1 ? 'Final warning' : 'First warning', 0, 48, 19, C.y); }); }
        if (t > len) after();
      }
    }
    for (const b of bits) { b.t += dt; b.vy += 620 * dt; b.x += b.vx * dt; b.y += b.vy * dt; pen.at(b.x, b.y, b.a + b.t * 8, 1, () => pen.box(-b.r, -b.r * 0.5, b.r * 2, b.r, 1, b.c)); } bits = bits.filter(b => b.t < 1.1);
  }
  readDare(); menu(); requestAnimationFrame(frame);
  window.oneJob = { get state() { return state; }, get job() { return job; }, get run() { return run; }, get view() { return view; }, p, text, JOBS, auto: on => (window.oneJob.bot = on) };
  // Self-play, for tests
  const bot = () => { if (window.oneJob.bot && state === 'play') job.auto(1 / 60, p); requestAnimationFrame(bot); }; bot();
})();
