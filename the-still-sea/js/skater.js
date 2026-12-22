// How riding feels. No graphics in here, so tools/ride.js can test-drive it.
import { HALF_WIDTH, LAMPS, ROCK } from './route.js';

export const FEEL = {
  gravity: 16,
  dive: 2.3,            // how much heavier you are while diving
  glide: 0.2,           // how much lighter with the coat spread
  sink: 5.5,            // fastest fall while gliding
  drag: 0.00078,
  scrape: 0.16,         // steady ice friction
  push: 4.2, pushTo: 15,
  turn: 1.75, turnFast: 1.05, turnAir: 0.95,
  grip: 3.4,
  hop: 7.5,
  top: 92,
};
const STEP = 1 / 120;

export class Skater {
  constructor(sea) {
    this.sea = sea;
    this.p = { x: 0, y: 0, z: 0 };
    this.v = { x: 0, y: 0, z: 0 };
    this.n = { x: 0, y: 1, z: 0 };
    this.drafts = [];
    this.free = false;         // the finale lets you ride past the usual edges
    this.reset(0, 20);
  }

  reset(x, z, speed = 0, heading = 0) {
    this.p.x = x; this.p.z = z; this.p.y = this.sea.height(x, z);
    this.head = heading;       // 0 looks along -z
    this.v.x = Math.sin(heading) * speed; this.v.z = -Math.cos(heading) * speed; this.v.y = 0;
    this.ground = true; this.air = 0; this.lean = 0; this.left = 0; this.hopWait = 0;
    this.land = 0; this.hard = 0; this.gliding = false; this.diving = false; this.spread = 0; this.tuck = 0;
    this.lift = false; this.events = [];
  }

  get speed() { return Math.hypot(this.v.x, this.v.y, this.v.z); }

  // input: steer -1..1, dive, glide, brake (booleans), hop (true on the frame it is pressed)
  update(dt, input, aim) {
    this.left += Math.min(dt, 0.1);
    while (this.left >= STEP) { this.left -= STEP; this.step(STEP, input, aim); input.hop = false; }
  }

  step(dt, input, aim) {
    const F = FEEL, { p, v, n, sea } = this;
    const steer = Math.max(-1, Math.min(1, input.steer || 0));
    let sp = Math.hypot(v.x, v.z);

    // Turn. With hands off, the board drifts gently toward the next light.
    const rate = this.ground ? F.turn + (F.turnFast - F.turn) * Math.min(1, sp / 55) : F.turnAir;
    this.head += steer * rate * dt;
    this.idle = Math.abs(steer) > 0.05 ? 0 : (this.idle || 0) + dt;
    if (aim && this.idle > 0.7) {
      let d = Math.atan2(aim.x - p.x, -(aim.z - p.z)) - this.head;
      d = Math.atan2(Math.sin(d), Math.cos(d));
      this.head += Math.max(-0.35, Math.min(0.35, d)) * dt;
    }
    this.lean += (steer - this.lean) * Math.min(1, dt * 7);

    this.diving = !!input.dive;
    this.gliding = !this.ground && !!input.glide && !input.dive;
    this.spread += ((this.gliding ? 1 : 0) - this.spread) * Math.min(1, dt * 8);
    this.tuck += ((this.diving ? 1 : 0) - this.tuck) * Math.min(1, dt * 10);

    // Gravity
    const slow = this.ground && sp < 11;               // no getting stuck in a trough, even holding dive
    const g = F.gravity * (this.diving && !slow ? F.dive : this.gliding && v.y < 2 ? F.glide : 1);
    v.y -= g * dt;

    const hx = Math.sin(this.head), hz = -Math.cos(this.head);
    if (this.ground) {
      sea.normal(p.x, p.z, n);
      // Slide: remove the part of the motion that goes into the ice (measured against moving water).
      const rise = this.seaRise(p.x, p.z);
      const into = v.x * n.x + (v.y - rise) * n.y + v.z * n.z;
      const touching = p.y - sea.height(p.x, p.z) < 0.02;
      if (into < 0 && touching) { v.x -= n.x * into; v.y -= n.y * into; v.z -= n.z * into; }
      // Push off when slow, brake when asked.
      sp = this.speed;
      if (input.brake) { const k = Math.max(0, 1 - 1.3 * dt); v.x *= k; v.z *= k; }
      else if (sp < F.pushTo && touching) {
        // Uphill the skater climbs: most of the slope's pull is cancelled at low speed.
        const up = -(hx * n.x + hz * n.z) / n.y, climb = up > 0 ? F.gravity * up * n.y * n.y * (1 - (sp / F.pushTo) * 0.35) : 0;
        const a = F.push * (1 - sp / F.pushTo) + 1.2 + climb;
        v.x += hx * a * dt; v.z += hz * a * dt;
      }
      const k = Math.max(0, 1 - (F.scrape * dt) / Math.max(1, sp));
      v.x *= k; v.y *= k; v.z *= k;
      if (input.hop && this.hopWait <= 0) {
        v.x += n.x * F.hop * 0.4; v.y += F.hop; v.z += n.z * F.hop * 0.4;
        this.ground = false; this.air = 0; this.hopWait = 0.25; this.events.push({ type: 'hop' });
      }
    }
    this.hopWait -= dt;

    // The board's edge turns sideways motion into forward motion.
    {
      const fwd = v.x * hx + v.z * hz, side = v.x * -hz + v.z * hx;
      const grip = this.ground ? F.grip : F.grip * 0.45;
      const keep = Math.exp(-grip * dt), s2 = side * keep;
      const f2 = Math.sign(fwd || 1) * Math.sqrt(Math.max(0, fwd * fwd + (side * side - s2 * s2) * 0.93));
      v.x = hx * f2 - hz * s2; v.z = hz * f2 + hx * s2;
    }

    // Rising warm air
    this.lift = false;
    for (const d of this.drafts) {
      const q = Math.hypot(p.x - d.x, p.z - d.z);
      if (q < d.r && p.y < d.base + d.top && !this.diving) {
        this.lift = true;
        if (!this.ground || input.glide) { v.y += (26 - v.y) * Math.min(1, dt * 2.6); if (this.ground) { this.ground = false; this.air = 0; } }
      }
    }
    if (this.gliding && !this.lift && v.y < -F.sink) v.y += (-F.sink - v.y) * Math.min(1, dt * 3);

    // Air
    sp = this.speed;
    const drag = F.drag * (this.diving ? 0.8 : this.gliding ? 0.9 : 1) * sp * sp + (sp > F.top ? (sp - F.top) * 2 : 0);
    if (sp > 0.01) { const k = Math.max(0, 1 - (drag * dt) / sp); v.x *= k; v.y *= k; v.z *= k; }

    p.x += v.x * dt; p.y += v.y * dt; p.z += v.z * dt;
    this.edges(dt);

    // Meet the ice, or leave it.
    const h = sea.height(p.x, p.z), gap = p.y - h;
    if (this.ground) {
      const hold = this.diving ? 0.9 : 0.3;            // diving keeps you on the ice; otherwise crests throw you
      if (gap > hold && this.hopWait <= 0) { this.ground = false; this.air = 0; this.events.push({ type: 'launch', speed: sp }); }
      else if (gap <= 0 || this.diving) p.y = h;
    } else {
      this.air += dt;
      if (gap <= 0 && this.hopWait <= 0) {
        sea.normal(p.x, p.z, n);
        const rise = this.seaRise(p.x, p.z), into = -(v.x * n.x + (v.y - rise) * n.y + v.z * n.z), before = this.speed;
        p.y = h; this.ground = true;
        const clean = into < 4 + before * 0.16;
        if (this.air > 0.35) {
          this.events.push({ type: 'land', air: this.air, clean, into });
          this.hard = Math.min(1, into / 22);
          if (clean && this.air > 0.7) {            // a good landing carries you on
            const b = Math.min(7, 2 + this.air * 1.5);
            v.x += hx * b; v.z += hz * b;
          }
        }
        if (into > 0) { v.x += n.x * into; v.y += n.y * into; v.z += n.z * into; }
        this.air = 0;
      }
    }
    this.hard *= Math.exp(-4 * dt);
  }

  seaRise(x, z) {
    if (!this.flow) return 0;
    return this.flow(x, z);
  }

  edges(dt) {
    const { p, v } = this;
    if (!this.free) {
      const over = Math.abs(p.x) - HALF_WIDTH;
      if (over > 0) { v.x -= Math.sign(p.x) * over * 0.9 * dt * 10; this.head += -Math.sign(p.x) * Math.cos(this.head) * dt * 1.2; }
      if (p.z > 30) { v.z -= (p.z - 30) * 4 * dt; }
      if (p.z < -9500) { v.z += (-9500 - p.z) * 3 * dt; }
    }
    for (const l of LAMPS) {
      const dx = p.x - l.x, dz = p.z - l.z, d = Math.hypot(dx, dz);
      if (d < ROCK && d > 0.01) {
        const nx = dx / d, nz = dz / d, into = v.x * nx + v.z * nz;
        p.x = l.x + nx * ROCK; p.z = l.z + nz * ROCK;
        if (into < 0) { v.x -= nx * into * 1.35; v.z -= nz * into * 1.35; this.head = Math.atan2(v.x, -v.z); this.events.push({ type: 'bump' }); }
      }
    }
  }
}
