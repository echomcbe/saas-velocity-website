// The Stray from the first pebble to the last turn of the lamp.
import { Journey } from '../journey.js';
export class Stray extends Journey {
  begin() { const t = this.trip; super.begin(); if (t.step === 0 && t.x === null) { const a = this.land.trail[0]; this.w.place(a[0][0], a[0][1], Math.atan2(a[4][0] - a[0][0], a[4][1] - a[0][1])); } }
}
