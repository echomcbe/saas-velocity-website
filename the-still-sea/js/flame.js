// The one rule: the flame is fed by wind. Ride fast and it grows; stop and it fades.
export class Flame {
  constructor() { this.level = 1; this.safe = 0; }
  update(dt, speed) {
    if (this.safe > 0) { this.safe -= dt; return; }
    const rate = Math.max(-0.04, Math.min(0.03, (speed - 23) * 0.0042));
    this.level = Math.max(0, Math.min(1, this.level + rate * dt));
  }
  feed(n = 0.035) { this.level = Math.min(1, this.level + n); }
}
