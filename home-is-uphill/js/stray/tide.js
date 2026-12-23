// The tide: the sea goes over the Neck twice a day, and back.
export class Tide {
  constructor(J) { this.J = J; this.h = 0; }
  get low() { return this.h < .35; } get high() { return this.h > .9; }
  update() { }
}
