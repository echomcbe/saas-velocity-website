// Draws the calendar page: you in red ink, your past selves in blue, loops in yellow.
(function (root) {
  'use strict';
  const { inside } = root.DejaSim;
  const INK = '#17123b', RED = '#ff2e4d', YELLOW = '#ffd91a', PAPER = '#ffffff';
  const BLUE = ['#86b4ff', '#3a6bff', '#2a1fa8'];
  const TAU = Math.PI * 2;
  const FONT = '"Bagel Fat One", "Arial Rounded MT Bold", system-ui, sans-serif';

  // One office worker. Everyone in the game is this same person.
  function guy(c, x, y, r, o) {
    const { ink, tier = 0, lx = 0, ly = 0, t = 0, wary = false, alpha = 1, you = false, blink = false, flat = false } = o;
    const hop = Math.abs(Math.sin(t)) * r * 0.22, lean = Math.max(-0.22, Math.min(0.22, lx * 0.22));
    c.save();
    c.translate(x, y);
    c.globalAlpha = alpha * 0.16;
    c.fillStyle = INK;
    c.beginPath(); c.ellipse(0, r * 1.12, r * 0.85, r * 0.24, 0, 0, TAU); c.fill();
    c.globalAlpha = alpha;
    c.strokeStyle = INK; c.lineWidth = r * 0.24; c.lineCap = 'round';
    const step = Math.sin(t) * r * 0.3;
    c.beginPath();
    c.moveTo(-r * 0.35, r * 0.7 - hop); c.lineTo(-r * 0.35 + step, r * 1.08 - Math.max(0, Math.cos(t)) * r * 0.2);
    c.moveTo(r * 0.35, r * 0.7 - hop); c.lineTo(r * 0.35 - step, r * 1.08 - Math.max(0, -Math.cos(t)) * r * 0.2);
    c.stroke();
    c.translate(0, -hop);
    c.transform(1, 0, -lean, 1, 0, 0);
    // Ink sits slightly off its outline, like a cheap two-colour print.
    c.fillStyle = PAPER; body(c, 0, 0, r); c.fill();
    if (!flat) c.globalCompositeOperation = 'multiply';
    c.fillStyle = ink; body(c, r * 0.12, r * 0.1, r); c.fill();
    c.globalCompositeOperation = 'source-over';
    c.lineWidth = r * 0.13; c.strokeStyle = INK; body(c, 0, 0, r); c.stroke();
    // Tie
    c.fillStyle = you ? YELLOW : PAPER; c.lineWidth = r * 0.08;
    const s = -lx * r * 0.18;
    c.beginPath(); c.moveTo(-r * 0.16, r * 0.2); c.lineTo(r * 0.16, r * 0.2); c.lineTo(r * 0.2 + s, r * 0.72);
    c.lineTo(s, r * 0.9); c.lineTo(-r * 0.2 + s, r * 0.72); c.closePath(); c.fill(); c.stroke();
    // Face
    const ex = lx * r * 0.22, ey = -r * 0.32 + ly * r * 0.16, er = r * (wary ? 0.36 : 0.29);
    for (const k of [-1, 1]) {
      const px = ex + k * r * 0.36;
      c.fillStyle = PAPER;
      c.beginPath(); c.ellipse(px, ey, er, blink ? er * 0.12 : er * 1.12, 0, 0, TAU); c.fill(); c.stroke();
      if (blink) continue;
      c.fillStyle = INK;
      c.beginPath(); c.arc(px + lx * er * 0.4, ey + ly * er * 0.45, er * (wary ? 0.32 : 0.5), 0, TAU); c.fill();
      if (tier > 0 && !wary) {
        c.lineWidth = r * 0.17;
        c.beginPath();
        c.moveTo(px - k * r * 0.28, ey - er * (tier > 1 ? 0.45 : 0.85));
        c.lineTo(px + k * r * 0.28, ey - er * (tier > 1 ? 1.5 : 1.1));
        c.stroke(); c.lineWidth = r * 0.08;
      }
    }
    c.restore();
  }
  function body(c, x, y, r) {
    c.beginPath();
    c.moveTo(x - r * 0.9, y + r * 0.45);
    c.bezierCurveTo(x - r * 0.95, y - r * 1.45, x + r * 0.95, y - r * 1.45, x + r * 0.9, y + r * 0.45);
    c.bezierCurveTo(x + r * 0.88, y + r * 1.0, x - r * 0.88, y + r * 1.0, x - r * 0.9, y + r * 0.45);
    c.closePath();
  }

  function cup(c, x, y, r, left, t) {
    c.save();
    c.translate(x, y);
    const low = left > 0 && left < 0.33, jig = low ? Math.sin(t * 26) * 1.6 : 0;
    c.lineWidth = 5; c.lineCap = 'round';
    if (left > 0) {
    c.strokeStyle = 'rgba(23,18,59,.1)'; c.beginPath(); c.arc(0, 0, r * 1.75, 0, TAU); c.stroke();
    c.strokeStyle = low ? RED : INK;
    c.beginPath(); c.arc(0, 0, r * 1.75, -Math.PI / 2, -Math.PI / 2 + TAU * left); c.stroke();
    }
    c.translate(jig, Math.sin(t * 3) * 1.5);
    c.lineWidth = 2.4; c.strokeStyle = INK; c.lineJoin = 'round';
    c.fillStyle = PAPER;
    c.beginPath(); c.moveTo(-r * 0.62, -r * 0.5); c.lineTo(r * 0.62, -r * 0.5); c.lineTo(r * 0.44, r); c.lineTo(-r * 0.44, r); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#c9803f';
    c.beginPath(); c.moveTo(-r * 0.57, -r * 0.1); c.lineTo(r * 0.57, -r * 0.1); c.lineTo(r * 0.5, r * 0.55); c.lineTo(-r * 0.5, r * 0.55); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = INK;
    c.beginPath(); c.roundRect(-r * 0.74, -r * 0.78, r * 1.48, r * 0.32, 3); c.fill();
    c.beginPath(); c.roundRect(-r * 0.5, -r * 1.0, r, r * 0.3, 3); c.fill();
    c.restore();
  }

  class Painter {
    constructor(canvas, calm) {
      this.cv = canvas; this.c = canvas.getContext('2d');
      this.calm = calm; this.reset();
    }

    reset() { this.bits = []; this.floods = []; this.words = []; this.pops = []; this.shake = 0; this.zoom = 0; this.focus = null; this.flash = 0; }

    size(w, h) {
      this.dpr = Math.min(2, root.devicePixelRatio || 1);
      this.pw = w; this.ph = h;
      this.cv.width = Math.round(w * this.dpr); this.cv.height = Math.round(h * this.dpr);
    }

    burst(x, y, color, n, v = 220) {
      if (this.calm) n = Math.ceil(n / 3);
      for (let i = 0; i < n; i++) {
        const a = Math.random() * TAU, s = v * (0.3 + Math.random());
        this.bits.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s - 60, r: 3 + Math.random() * 5, a, w: (Math.random() - 0.5) * 14, life: 0.5 + Math.random() * 0.5, t: 0, color });
      }
      if (this.bits.length > 420) this.bits.splice(0, this.bits.length - 420);
    }

    say(text, x, y, size, color = INK, life = 1.1, delay = 0) { this.words.push({ text, x, y, size, color, life, t: -delay }); }

    loop(ev, sim, onPop) {
      const { poly, got, gain } = ev;
      this.floods.push({ poly, t: 0, big: got.length });
      if (!got.length) return;
      let cx = 0, cy = 0;
      for (const p of poly) { cx += p[0]; cy += p[1]; }
      cx /= poly.length; cy /= poly.length;
      const gap = Math.min(0.09, 0.6 / got.length);
      got.forEach((e, i) => this.pops.push({ e, t: -0.05 - i * gap, i, onPop }));
      const n = got.length, end = 0.05 + n * gap;
      const lx = Math.max(90, Math.min(sim.w - 90, cx)), ly = Math.max(70, Math.min(sim.h - 40, cy));
      this.say('+' + gain.toLocaleString('en-US'), lx, ly, Math.min(84, 34 + n * 7), INK, 1.3, end * 0.6);
      if (n > 1) this.say(n + ' of you', lx, ly + Math.min(56, 26 + n * 4), Math.min(34, 18 + n * 2), RED, 1.3, end * 0.6);
      if (!this.calm) this.shake = Math.min(16, 2 + n * 2);
    }

    draw(sim, dt, now, opt = {}) {
      const c = this.c, k = (this.pw / sim.w) * this.dpr;
      c.setTransform(1, 0, 0, 1, 0, 0);
      c.fillStyle = PAPER; c.fillRect(0, 0, this.cv.width, this.cv.height);
      this.shake *= Math.exp(-dt * 9);
      const sx = (Math.random() - 0.5) * this.shake, sy = (Math.random() - 0.5) * this.shake;
      c.setTransform(k, 0, 0, k, sx * this.dpr, sy * this.dpr);
      if (this.focus) {
        this.zoom += ((this.calm ? 0.1 : 0.9) - this.zoom) * (1 - Math.exp(-dt * 5));
        const z = 1 + this.zoom, f = this.focus;
        c.translate(sim.w / 2, sim.h / 2); c.scale(z, z);
        const u = this.zoom / 0.9;
        c.translate(-(sim.w / 2 + (f.x - sim.w / 2) * u), -(sim.h / 2 + (f.y - sim.h / 2) * u));
      }

      // The calendar page
      c.fillStyle = '#ffe1e5'; c.textAlign = 'center'; c.textBaseline = 'middle';
      const big = Math.min(sim.h * 0.86, sim.w * 0.95);
      c.font = `${big}px ${FONT}`;
      c.fillText(String(sim.day), sim.w / 2, sim.h * 0.52, sim.w * 0.95);

      // Closed loops
      for (const f of this.floods) {
        f.t += dt;
        const u = Math.min(1, f.t / (f.big ? 0.75 : 0.3));
        c.globalCompositeOperation = 'multiply';
        c.globalAlpha = 1 - u * u; c.fillStyle = f.big ? YELLOW : '#e9e6f2';
        c.beginPath(); f.poly.forEach((p, i) => c[i ? 'lineTo' : 'moveTo'](p[0], p[1])); c.closePath(); c.fill();
        c.globalCompositeOperation = 'source-over';
        c.strokeStyle = f.big ? INK : '#b9b3cf'; c.lineWidth = f.big ? 5 * (1 - u) + 1 : 2; c.lineJoin = 'round'; c.stroke();
        c.globalAlpha = 1;
      }
      this.floods = this.floods.filter(f => f.t < (f.big ? 0.75 : 0.3));

      // Your trail: fat near you, thin at the end that is about to fade
      if (!sim.dead || this.focus) {
        const from = Math.max(sim.trailFrom, sim.tick - sim.cfg.trail), n = sim.tick - from;
        c.strokeStyle = '#ff5f76'; c.lineCap = 'round'; c.lineJoin = 'round';
        for (let i = from; i < sim.tick; i += 6) {
          const u = (i - from) / Math.max(1, sim.cfg.trail);
          c.lineWidth = 2.5 + 7 * u + (n < 30 ? 2 : 0);
          c.beginPath(); c.moveTo(sim.px[i], sim.py[i]);
          for (let j = i + 1; j <= Math.min(i + 6, sim.tick); j++) c.lineTo(sim.px[j], sim.py[j]);
          c.stroke();
        }
      }

      // Where each past self is about to walk
      for (const e of sim.echoes) {
        c.fillStyle = BLUE[e.tier];
        for (let j = 1; j <= 5; j++) {
          const p = sim.echoAt(e, j * 13);
          c.globalAlpha = 0.6 - j * 0.09;
          c.beginPath(); c.arc(p.x, p.y + 8, 3.1 - j * 0.3, 0, TAU); c.fill();
        }
      }
      c.globalAlpha = 1;

      for (const q of sim.cups) cup(c, q.x, q.y, 15, Math.max(0, q.life / q.full), now);

      // People, back to front
      const all = sim.echoes.map(e => ({ y: e.y, e }));
      for (const p of this.pops) all.push({ y: p.e.y, e: p.e, pop: p });
      all.push({ y: sim.y, you: true });
      all.sort((a, b) => a.y - b.y);
      for (const o of all) {
        if (o.you) {
          if (opt.hideYou) continue;
          if (sim.safe > 24 && Math.floor(now * 14) % 2) continue;
          if (sim.dayOff) {
            c.strokeStyle = '#ff9d00'; c.lineWidth = 4; c.setLineDash([9, 7]); c.lineDashOffset = -now * 40;
            c.beginPath(); c.arc(sim.x, sim.y, 29, 0, TAU); c.stroke(); c.setLineDash([]);
          }
          guy(c, sim.x, sim.y, 17, { ink: RED, you: true, lx: Math.cos(sim.a), ly: Math.sin(sim.a), t: sim.tick * 0.26, wary: !!sim.dead, blink: !sim.dead && now % 3.1 < 0.12 });
          continue;
        }
        const e = o.e, v = Math.hypot(e.vx, e.vy) || 1, fresh = e.age < sim.cfg.grace;
        const swell = o.pop ? 1 + Math.max(0, o.pop.t + 0.05) * 5 : fresh ? 0.5 + 0.5 * (e.age / sim.cfg.grace) : 1;
        guy(c, e.x, e.y, (15.5 + e.tier * 1.2) * swell, {
          ink: BLUE[e.tier], tier: e.tier, lx: e.vx / v, ly: e.vy / v, t: e.q * 0.26 + e.id,
          wary: e.wary || !!o.pop, alpha: fresh && !o.pop ? 0.35 + 0.25 * Math.sin(now * 24) : 1,
        });
      }

      for (const p of this.pops) {
        p.t += dt;
        if (p.t >= 0) { this.burst(p.e.x, p.e.y, BLUE[p.e.tier], 12); this.burst(p.e.x, p.e.y, YELLOW, 4); p.onPop(p.i); }
      }
      this.pops = this.pops.filter(p => p.t < 0);

      for (const b of this.bits) {
        b.t += dt; b.x += b.vx * dt; b.y += b.vy * dt; b.vx *= 1 - 2.5 * dt; b.vy += 420 * dt; b.a += b.w * dt;
        const s = b.r * Math.max(0, 1 - b.t / b.life);
        c.save(); c.translate(b.x, b.y); c.rotate(b.a); c.fillStyle = b.color; c.fillRect(-s, -s * 0.6, s * 2, s * 1.2); c.restore();
      }
      this.bits = this.bits.filter(b => b.t < b.life);

      for (const w of this.words) {
        w.t += dt;
        if (w.t < 0) continue;
        const u = w.t / w.life, pop = this.calm ? 1 : 1 + 0.5 * Math.exp(-w.t * 14) * Math.cos(w.t * 24);
        c.save(); c.translate(w.x, w.y - u * 26); c.scale(pop, pop);
        c.globalAlpha = Math.min(1, (1 - u) * 3);
        c.font = `${w.size}px ${FONT}`; c.lineJoin = 'round'; c.lineWidth = w.size * 0.2; c.strokeStyle = PAPER;
        c.strokeText(w.text, 0, 0); c.fillStyle = w.color; c.fillText(w.text, 0, 0);
        c.restore();
      }
      this.words = this.words.filter(w => w.t < w.life);
    }
  }

  // The whole run as a little poster: everywhere you walked, one ink per Monday.
  function poster(canvas, sim, w, h, scale) {
    const c = canvas.getContext('2d');
    canvas.width = w * scale; canvas.height = h * scale;
    c.setTransform(scale, 0, 0, scale, 0, 0);
    c.fillStyle = PAPER; c.fillRect(0, 0, w, h);
    const flip = (sim.h > sim.w) !== (h > w);       // lay a tall run down to fill a wide frame
    const X = flip ? sim.py : sim.px, Y = flip ? sim.px : sim.py;
    let x0 = 1e9, y0 = 1e9, x1 = 0, y1 = 0;
    for (let i = 0; i < X.length; i++) { x0 = Math.min(x0, X[i]); x1 = Math.max(x1, X[i]); y0 = Math.min(y0, Y[i]); y1 = Math.max(y1, Y[i]); }
    const pad = Math.min(w, h) * 0.09, bw = Math.max(80, x1 - x0), bh = Math.max(80, y1 - y0);
    const k = Math.min((w - pad * 2) / bw, (h - pad * 2) / bh);
    c.translate(w / 2 - ((x0 + x1) / 2) * k, h / 2 - ((y0 + y1) / 2) * k); c.scale(k, k);
    const inks = [RED, BLUE[1], '#ffc400', '#12b5a6', '#ff7a1a', '#8b4dff'];
    c.globalCompositeOperation = 'multiply'; c.lineCap = c.lineJoin = 'round';
    c.lineWidth = (Math.min(w, h) / k) * Math.max(0.014, 0.034 - sim.day * 0.003); c.globalAlpha = 0.85;
    const day = sim.cfg.day;
    for (let d = 0; d * day < sim.tick; d++) {
      c.strokeStyle = inks[d % inks.length];
      c.beginPath();
      for (let i = d * day; i <= Math.min(sim.tick, (d + 1) * day); i += 2) c[i === d * day ? 'moveTo' : 'lineTo'](X[i], Y[i]);
      c.stroke();
    }
    c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
    if (sim.dead) guy(c, X[X.length - 1], Y[Y.length - 1], (Math.min(w, h) / k) * 0.07, { ink: RED, you: true, wary: true, ly: -0.3 });
  }

  // Title picture: you, with coffee, and everyone you have been this morning behind you.
  function parade(canvas, now, calm) {
    const w = canvas.clientWidth, h = canvas.clientHeight, d = Math.min(2, root.devicePixelRatio || 1);
    if (!w) return;
    if (canvas.width !== Math.round(w * d)) { canvas.width = Math.round(w * d); canvas.height = Math.round(h * d); }
    const c = canvas.getContext('2d'), r = h * 0.34, n = 5, gap = (w - r * 3.1) / (n - 1), t = calm ? 0.6 : now * 8;
    c.setTransform(d, 0, 0, d, 0, 0); c.clearRect(0, 0, w, h);
    for (let i = 0; i < n - 1; i++) guy(c, r * 1.15 + gap * i, h - r * 1.28, r, { ink: BLUE[2 - Math.min(2, i)], tier: 2 - Math.min(2, i), lx: 0.9, ly: 0.05, t: t - (n - i) * 0.9 });
    const x = w - r * 1.95, y = h - r * 1.28;
    guy(c, x, y, r, { ink: RED, you: true, lx: Math.sin(now * 0.9) > 0.3 && !calm ? -0.9 : 0.9, ly: 0, t, blink: now % 3.3 < 0.12 });
    cup(c, x + r * 1.25, y + r * 0.1 - Math.abs(Math.sin(t)) * r * 0.2, r * 0.42, 0, now);
  }

  root.DejaPaint = { Painter, guy, poster, parade, INK, RED, BLUE, YELLOW, inside };
})(window);
