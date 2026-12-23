// Reads a whole piece ahead of time, in the helper thread: which drawn notes it needs, and how its chords are set.
import { THEMES } from './themes.js';
import { SONGS } from './songs.js';
import { BATTLES } from './battle.js';
import { TALES } from './tales.js';
import { needs, known } from './score.js';
const ALL = new Map([...THEMES, ...SONGS, ...BATTLES, ...TALES].map((p) => [p.id, p]));
export function plan(id, alt = -1) { const P = ALL.get(id); if (!P) return null; const before = new Set(known.list().map((k) => k[0])), notes = needs(P, alt); return { notes, first: notes.first, marks: notes.marks, chords: known.list().filter((k) => !before.has(k[0])) }; }
