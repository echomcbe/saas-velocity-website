// The rules of the game, with no drawing, sound or DOM in here.
// Runs at a fixed 60 ticks a second, in the browser and in Node (tools/balance.js).
(function (root) {
  'use strict';

  const TPS = 60;
  const CFG = {
    area: 370000,        // world size in square units, whatever the screen shape
    speed: 250,          // you, units per second
    turn: 9,             // you, radians per second
    hitR: 11,            // body radius used for bumps (smaller than drawn, to be kind)
    grabR: 30,
    trail: 3.6 * TPS,    // how much of your path can close a loop
    minLoop: 1800,
    minSeg: 2 * TPS,     // a past self replays at least this much
    grace: 0.9 * TPS,    // a new past self cannot hurt you yet
    day: 30 * TPS,       // one Monday, 9 to 5
    tierAt: [0, 10 * TPS, 22 * TPS],
    tierPts: [10, 25, 60],
    tierSpeed: [0.5, 0.66, 0.84],
    speedPerDay: 0.1,
    maxSpeed: 1.3,
    cupPts: 10,
    dayOffAt: 4,         // catch this many at once to earn a day off
    maxEchoes: 45,
  };

  function rng(seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Where segments ab and cd cross, or null.
  function cross(ax, ay, bx, by, cx, cy, dx, dy) {
    const rx = bx - ax, ry = by - ay, sx = dx - cx, sy = dy - cy;
    const den = rx * sy - ry * sx;
    if (Math.abs(den) < 1e-9) return null;
    const t = ((cx - ax) * sy - (cy - ay) * sx) / den;
    const u = ((cx - ax) * ry - (cy - ay) * rx) / den;
    return t >= 0 && t <= 1 && u >= 0 && u <= 1 ? [ax + t * rx, ay + t * ry] : null;
  }

  function inside(poly, x, y) {
    let hit = false;
    for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      const [xi, yi] = poly[i], [xj, yj] = poly[j];
      if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) hit = !hit;
    }
    return hit;
  }

  function areaOf(poly) {
    let s = 0;
    for (let i = 0, j = poly.length - 1; i < poly.length; j = i++)
      s += poly[j][0] * poly[i][1] - poly[i][0] * poly[j][1];
    return Math.abs(s / 2);
  }

  class Sim {
    constructor({ aspect = 1.3, seed = 1, cfg } = {}) {
      this.cfg = Object.assign({}, CFG, cfg);
      this.w = Math.sqrt(this.cfg.area * aspect);
      this.h = this.cfg.area / this.w;
      this.seed = seed;
      this.tick = 0;
      this.x = this.w / 2;
      this.y = this.h * 0.62;
      this.a = -Math.PI / 2;
      this.px = [this.x];          // every place you have been, one entry a tick
      this.py = [this.y];
      this.trailFrom = 0;
      this.segFrom = 0;
      this.echoes = [];
      this.cups = [];
      this.cupNo = 0;
      this.score = 0;
      this.day = 1;
      this.caught = 0;
      this.bestLoop = 0;
      this.perDay = [0];
      this.dayOff = false;
      this.safe = 0;
      this.dead = null;
      this.events = [];
      this.ids = 0;
      this.addCup();
    }

    emit(type, data) { this.events.push(Object.assign({ type }, data)); }

    cupsWanted() { return Math.min(3, 1 + Math.floor(this.day / 2)); }
    cupLife() { return Math.max(5.5, 9.5 - this.day * 0.5) * TPS; }

    // The spot depends on the seed and the cup's number, so a daily run is the same for everyone.
    addCup() {
      const r = rng(this.seed * 7919 + this.cupNo++ * 104729);
      const m = 44;
      let x, y;
      for (let i = 0; i < 12; i++) {
        x = m + r() * (this.w - 2 * m);
        y = m + r() * (this.h - 2 * m);
        const far = Math.hypot(x - this.x, y - this.y) > 150;
        if (far && this.cups.every(c => Math.hypot(c.x - x, c.y - y) > 140)) break;
      }
      this.cups.push({ x, y, life: this.cupLife(), full: this.cupLife() });
    }

    // Position of a past self k ticks from now. It walks its stretch of path back and forth.
    echoAt(e, k) {
      const len = e.b - e.a, two = 2 * len;
      let q = e.q + (k || 0) * this.echoSpeed(e);
      q = ((q % two) + two) % two;
      const back = q > len;
      const i = e.a + (back ? two - q : q);
      const f = Math.floor(i), g = Math.min(f + 1, e.b), u = i - f;
      return {
        x: this.px[f] + (this.px[g] - this.px[f]) * u,
        y: this.py[f] + (this.py[g] - this.py[f]) * u,
        i, back,
      };
    }

    echoSpeed(e) {
      const c = this.cfg;
      return Math.min(c.maxSpeed, c.tierSpeed[e.tier] * (1 + c.speedPerDay * (this.day - 1)));
    }

    addEcho() {
      if (this.echoes.length >= this.cfg.maxEchoes) return;
      const b = this.tick;
      const a = Math.max(0, Math.min(this.segFrom, b - this.cfg.minSeg));
      this.segFrom = b;
      if (b - a < 20) return;
      const e = { id: this.ids++, a, b, q: 0, age: 0, tier: 0, near: 0, wary: false, vx: 0, vy: 0 };
      const p = this.echoAt(e);
      e.x = p.x; e.y = p.y; e.i = p.i;
      this.echoes.push(e);
      this.emit('echo', { e });
    }

    trailPoly(from, start) {
      const poly = start ? [start] : [];
      for (let i = from; i <= this.tick; i++) poly.push([this.px[i], this.py[i]]);
      return poly;
    }

    checkLoop() {
      const { px, py, tick: n } = this;
      if (n - this.trailFrom < 16) return;
      for (let i = n - 14; i > this.trailFrom; i--) {
        const p = cross(px[n - 1], py[n - 1], px[n], py[n], px[i - 1], py[i - 1], px[i], py[i]);
        if (p) return this.closeLoop(this.trailPoly(i, p));
      }
      // Forgiving end: reaching the very tail of the trail counts too.
      if (n - this.trailFrom > 45) {
        const t = this.trailFrom + 2;
        if (Math.hypot(px[t] - px[n], py[t] - py[n]) < 20) this.closeLoop(this.trailPoly(t));
      }
    }

    closeLoop(poly) {
      if (areaOf(poly) < this.cfg.minLoop) return;
      const got = this.echoes.filter(e => inside(poly, e.x, e.y));
      this.trailFrom = this.tick;
      let gain = 0;
      if (got.length) {
        gain = got.reduce((s, e) => s + this.cfg.tierPts[e.tier], 0) * got.length;
        this.score += gain;
        this.caught += got.length;
        this.perDay[this.day - 1] += got.length;
        this.bestLoop = Math.max(this.bestLoop, got.length);
        this.echoes = this.echoes.filter(e => !got.includes(e));
        this.safe = Math.max(this.safe, 24);
        if (got.length >= this.cfg.dayOffAt && !this.dayOff) {
          this.dayOff = true;
          this.emit('dayoff', {});
        }
      }
      this.emit('loop', { poly, got, gain });
    }

    // want: direction to head in, {x, y}, or null to keep going straight.
    step(want) {
      if (this.dead) return;
      const c = this.cfg;
      this.tick++;
      if (this.safe > 0) this.safe--;

      if (want && (want.x || want.y)) {
        let d = Math.atan2(want.y, want.x) - this.a;
        d = Math.atan2(Math.sin(d), Math.cos(d));
        const m = c.turn / TPS;
        this.a += Math.max(-m, Math.min(m, d));
      }
      const v = c.speed / TPS, r = 15;
      this.x = Math.max(r, Math.min(this.w - r, this.x + Math.cos(this.a) * v));
      this.y = Math.max(r, Math.min(this.h - r, this.y + Math.sin(this.a) * v));
      this.px.push(this.x);
      this.py.push(this.y);
      this.trailFrom = Math.max(this.trailFrom, this.tick - c.trail);

      for (const e of this.echoes) {
        e.age++;
        const tier = e.age >= c.tierAt[2] ? 2 : e.age >= c.tierAt[1] ? 1 : 0;
        if (tier !== e.tier) { e.tier = tier; this.emit('older', { e }); }
        e.q += this.echoSpeed(e);
        const p = this.echoAt(e);
        e.vx = p.x - e.x; e.vy = p.y - e.y;
        e.x = p.x; e.y = p.y; e.i = p.i;
        if (e.near > 0) e.near--;
      }

      this.checkLoop();

      if (this.tick % 4 === 0) {
        const n = this.tick - this.trailFrom;
        const poly = n > 50 ? this.trailPoly(this.trailFrom) : null;
        for (const e of this.echoes) e.wary = !!poly && inside(poly, e.x, e.y);
      }

      for (const e of this.echoes) {
        if (e.age < c.grace) continue;
        const d = Math.hypot(e.x - this.x, e.y - this.y);
        if (d < c.hitR * 2) {
          if (this.safe) continue;
          if (this.dayOff) {
            this.dayOff = false;
            this.safe = 100;
            this.echoes = this.echoes.filter(o => o !== e);
            this.emit('dayoffused', { e });
            break;
          }
          this.dead = { e, ago: (this.tick - e.i) / TPS };
          this.emit('dead', this.dead);
          return;
        }
        if (d < c.hitR * 2 + 12 && !e.near && !this.safe) {
          e.near = 90;
          this.score += 5;
          this.emit('close', { e });
        }
      }

      for (const cup of this.cups.slice()) {
        cup.life--;
        const got = Math.hypot(cup.x - this.x, cup.y - this.y) < c.grabR;
        if (!got && cup.life > 0) continue;
        this.cups.splice(this.cups.indexOf(cup), 1);
        if (got) this.score += c.cupPts;
        this.emit(got ? 'cup' : 'cold', { x: cup.x, y: cup.y });
        this.addEcho();
      }
      while (this.cups.length < this.cupsWanted()) this.addCup();

      if (this.tick % c.day === 0) {
        this.day++;
        this.perDay.push(0);
        this.emit('monday', { day: this.day });
      }
    }
  }

  // A simple player: used for the title screen and for balance runs.
  // care: how far it stays from trouble. greed: how many past selves it wants before looping.
  class Bot {
    constructor({ care = 1, greed = 2, every = 4, blunder = 0, seed = 5 } = {}) {
      Object.assign(this, { care, greed, every, blunder });
      this.r = rng(seed);
      this.want = { x: 0, y: -1 };
      this.plan = null;
    }

    think(s) {
      if (s.tick % this.every) return this.want;
      if (this.blunder && this.r() < this.blunder) return this.want;
      const v = s.cfg.speed / TPS;
      if (this.plan && (s.tick > this.plan.until || !s.echoes.some(e => this.plan.ids.has(e.id)))) this.plan = null;
      if (!this.plan && s.echoes.length >= this.greed) this.plan = this.findPlan(s);

      let goal, gw = 1;
      if (this.plan) {
        const c = this.plan;
        let gx = 0, gy = 0, n = 0;
        for (const e of s.echoes) if (c.ids.has(e.id)) { const p = s.echoAt(e, 30); gx += p.x; gy += p.y; n++; }
        c.x += (gx / n - c.x) * 0.08; c.y += (gy / n - c.y) * 0.08;
        const dx = s.x - c.x, dy = s.y - c.y, d = Math.hypot(dx, dy) || 1;
        if (d < c.r * 1.7) {
          const k = (c.r - d) / c.r;
          goal = { x: -dy / d * c.dir + (dx / d) * k * 1.6, y: dx / d * c.dir + (dy / d) * k * 1.6 };
          gw = 1.5;
        } else goal = { x: -dx / d, y: -dy / d };
      } else {
        const cup = s.cups.slice().sort((a, b) => Math.hypot(a.x - s.x, a.y - s.y) - Math.hypot(b.x - s.x, b.y - s.y))[0];
        goal = cup ? { x: cup.x - s.x, y: cup.y - s.y } : { x: s.w / 2 - s.x, y: s.h / 2 - s.y };
      }
      const gl = Math.hypot(goal.x, goal.y) || 1;

      const steps = [5, 10, 15, 20, 26, 32, 40];
      const ahead = s.echoes.map(e => steps.map(k => (e.age + k < s.cfg.grace ? null : s.echoAt(e, k))));
      let best = -1e9;
      for (let i = 0; i < 20; i++) {
        const t = (i / 20) * Math.PI * 2;
        const cx = Math.cos(t), cy = Math.sin(t);
        let a = s.a, x = s.x, y = s.y, k0 = 0, sc = gw * (cx * goal.x + cy * goal.y) / gl;
        for (let j = 0; j < steps.length; j++) {
          for (; k0 < steps[j]; k0++) {
            let d = t - a; d = Math.atan2(Math.sin(d), Math.cos(d));
            const m = s.cfg.turn / TPS; a += Math.max(-m, Math.min(m, d));
            x += Math.cos(a) * v; y += Math.sin(a) * v;
          }
          if (x < 20 || y < 20 || x > s.w - 20 || y > s.h - 20) sc -= 0.25;
          for (const p of ahead) {
            if (!p[j]) continue;
            const d = Math.hypot(p[j].x - x, p[j].y - y), lim = 26 + 22 * this.care;
            if (d < lim) sc -= ((lim - d) / lim) * (9 - j) * 0.9;
          }
        }
        if (sc > best) { best = sc; this.want = { x: cx, y: cy }; }
      }
      return this.want;
    }

    findPlan(s) {
      let pick = null;
      for (const e of s.echoes) {
        const p = s.echoAt(e, 60);
        if (Math.hypot(p.x - s.x, p.y - s.y) > 330) continue;
        const near = s.echoes.filter(o => [30, 75, 110].every(k => {
          const q = s.echoAt(o, k); return Math.hypot(q.x - p.x, q.y - p.y) < 85;
        }));
        if (near.length && (!pick || near.length > pick.near.length)) pick = { near, p };
      }
      if (!pick) return null;
      const m = 85;
      const x = Math.max(m, Math.min(s.w - m, pick.p.x)), y = Math.max(m, Math.min(s.h - m, pick.p.y));
      const side = Math.cos(s.a) * (y - s.y) - Math.sin(s.a) * (x - s.x);
      return { x, y, r: 72, dir: side > 0 ? 1 : -1, until: s.tick + 330, ids: new Set(pick.near.map(e => e.id)) };
    }
  }

  const api = { Sim, Bot, CFG, TPS, rng, inside, areaOf, cross };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.DejaSim = api;
})(typeof window !== 'undefined' ? window : globalThis);
