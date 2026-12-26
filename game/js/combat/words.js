// The words that jump out of a fight, explained once: the first time you see one, a small card says what it means and what to do now. One card at a time, never in a boss fight or a match, and never the same one again (saved with the memories).
import { REACTIONS } from './reactions.js';
import { SHORT } from '../ui/hints.js';

export const WORDS = {
  'Perfect dodge': 'Perfect dodge! Strike now: the next hit counts much more.', 'Perfect guard': 'Perfect guard! Strike now: the next hit counts much more.', Counter: 'Counter: the hard hit after a perfect dodge or guard.', Punish: 'Punish: after a big attack it stands open. Hit it then.',
  Interrupted: 'Interrupted: a heavy hit stops an attack before it lands.', Staggered: 'Staggered: the thin bar was full. Now give it all you have!', 'Guard broken': 'Guard broken: hit it before it stands again.', 'Weak place': 'Weak place: the shining spots hurt it more.', 'Seen it': 'It knows your strikes now. Use an ability, hold the strike, or change rings.', Unseen: 'Unseen: a small one behind a big one hits harder.', 'Second wind': 'Second wind: it stands up one more time.', 'Perfect release': 'Perfect release: you let go at the right moment. More power!', Fresh: 'Fresh: a rested ring hits harder at first. Change rings often!',
  Burning: 'Burning: it loses life for a while.', Venom: 'Venom: it loses life, more with every dose.', Soaked: 'Soaked: slower, and electric or ice does something special now.', Chilled: 'Chilled: slower. Keep going and it freezes.', Frozen: 'Frozen! One heavy hit breaks the ice.', Crushed: 'Crushed: easier to knock off its feet.', Rooted: 'Rooted: it cannot walk for a moment.', Hexed: 'Hexed: every hit on it counts more.', Lifted: 'Lifted: it hangs in the air and can do nothing.', Shocked: 'Shocked: it takes more from every hit.', Charmed: 'Charmed: its own hits are weaker.', Shaded: 'Shaded: who hits it gets life back.', Dazzled: 'Dazzled: it turns slowly and hits weaker.',
  ...Object.fromEntries(REACTIONS.map((r) => [r.name, r.name + '! ' + r.text])),
};
export class Words {
  constructor(C) { this.C = C; this.next = 0; }
  /** Called for every word over a head. a = whose head. */
  see(text, a) {
    const C = this.C; if (C.time < this.next || C.boss || C.match || !WORDS[text] || C.g.settings?.v?.hints === false) return; const me = C.me; if (a !== me && a !== C.foe) return; const seen = (C.memories.wins.words ||= {}); if (seen[text]) return;
    if (a === me && !/^Perfect|Fresh/.test(text)) return; /* what happens to you is told by the bars */ seen[text] = 1; this.next = C.time + 9; C.g.ui?.line?.(SHORT[text] || text + '!', 'info');
  }
}
