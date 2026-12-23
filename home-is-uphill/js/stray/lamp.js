// The lamp room: the lens goes in, the wick is lit, and you turn the light yourself.
import W from './words.js';
import * as T from '../../vendor/three.module.js';
const V = (x, y, z) => new T.Vector3(x, y, z);
export class Lamp {
  constructor(J) { this.J = J; }
  async run(tale) { const st = tale.st, L = list => list.flatMap(a => a.think ? a.think.map(line => ({ line })) : [{ line: a.text, top: a.who === 'aren' ? '' : a.who[0].toUpperCase() + a.who.slice(1) }]); st.clear(); await st.play([...L(W.story.lampTop), ...L(W.story.lit), ...L(W.story.beam.rocks), ...L(W.story.shout)].map((s, i) => ({ ...s, s: 4.5, day: 1.9, p: [V(398 + 40 * Math.sin(i * .12), 100, -152 + 40 * Math.cos(i * .12))], t: [V(398, 102, -152)], fov: 42 }))); }
  async morning(tale) { const st = tale.st, L = list => list.flatMap(a => a.think ? a.think.map(line => ({ line })) : [{ line: a.text, top: a.who === 'aren' ? '' : a.who[0].toUpperCase() + a.who.slice(1) }]); await st.play([...L(W.story.dawn), ...L(W.story.marta), ...L(W.story.after)].map((s, i) => ({ ...s, s: 4.5, day: .06, p: [V(398 + 40 * Math.sin(3 + i * .1), 96, -152 + 40 * Math.cos(3 + i * .1))], t: [V(398, 98, -152)], fov: 42 }))); }
  update() { }
}
