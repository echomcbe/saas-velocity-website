// The sea cave and the old oil cellar: blue water, a nest where the air should come in, and a page from the watch book.
import W from './words.js';
export class Cellar {
  constructor(J) { this.J = J; }
  async run(first) { const J = this.J; if (first) await J.tale.scene([...W.story.cellarIn, ...W.story.cellarSwim, ...W.story.pipe, ...W.story.page, ...W.story.understand]); }
  update() { }
}
