// Team codes: three rings, their chosen moves and a rough idea of how somebody fights, in one short line that can be sent to a friend.
//   RB2-7K2QX-0MWD4-...   Only creature numbers, levels, moves, trinkets and habits are inside. No name, no place, no date, nothing about the person.
// Reading one is strict: length, letters, checksum, version, and then every single value is checked against the creature book. Whatever comes in, the answer is a clean team or a plain reason.
import { loadoutFor } from '../combat/moves.js';
import { crc16, clamp } from './fixed.js';
import { refusal, trinketsOf, barred, polite, SLOTS } from './fair.js';
import { isRisen } from './engine.js';

const LETTERS = '0123456789ABCDEFGHJKMNPQRSTVWXYZ', SAME = { I: '1', L: '1', O: '0', U: 'V' }, HEAD = 'RB2', BYTES = 24, VERSION = 2, TAIL = 185; // from bit TAIL on: for each ring, has it risen, and does it use its seventh attack. Older codes hold zeros there
const CLASSES = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'poison', 'dark', 'light'];
export const HABITS = ['push', 'guard', 'jump', 'far', 'swap', 'power', 'hold', 'circle'];
const FIRST = ['Quiet', 'Copper', 'Seven', 'Northern', 'Patient', 'Salt', 'Morning', 'Hidden', 'Little', 'Wandering', 'Hollow', 'Bright', 'Stubborn', 'Paper', 'Second', 'Velvet'], LAST = ['Lanterns', 'Otters', 'Bells', 'Millers', 'Comets', 'Foxgloves', 'Anchors', 'Magpies', 'Kettles', 'Pilgrims', 'Thistles', 'Drums', 'Ferrymen', 'Embers', 'Mirrors', 'Sparrows'];

class Bits { constructor(b) { this.b = b || new Uint8Array(BYTES); this.p = 0; } put(v, n) { for (let i = n - 1; i >= 0; i--, this.p++) if ((v >> i) & 1) this.b[this.p >> 3] |= 128 >> (this.p & 7); } get(n) { let v = 0; for (let i = 0; i < n; i++, this.p++) v = (v << 1) | ((this.b[this.p >> 3] >> (7 - (this.p & 7))) & 1); return v; } }
const split = (id) => { const [c, n] = String(id).split('_'); return [CLASSES.indexOf(c), n?.[0] === 'L' ? 12 + +n.slice(1) : +n]; }, join = (c, n) => `${CLASSES[c]}_${n > 12 ? 'L' + (n - 12) : String(n).padStart(2, '0')}`;
const nib = (v) => clamp(Math.round((v ?? 0.5) * 15), 0, 15);

/** rings: [{id, level, moves:[ids], risen?}], style: {push, guard, ... 0..1, moves:[[4 x 0..1] per ring]} */
export function pack(data, rings, style = {}) {
  const B = new Bits(), list = rings.slice(0, 3), kits = []; const why = refusal(data, list), T = trinketsOf(data); if (why) throw new Error(why); B.put(VERSION, 4); B.put(list.length, 2);
  for (let i = 0; i < 3; i++) { const r = list[i]; if (!r) { B.put(0, 28); B.put(0, 21); continue; } const d = data.byId[r.id], [c, n] = split(r.id); if (!d || c < 0) throw new Error('Unknown ring ' + r.id); const kit = kits[i] = loadoutFor(d, 3, r.moves, isRisen(data, r)), like = style.moves?.[i] || []; B.put(c, 4); B.put(n, 4); B.put(clamp(Math.round(r.level || 1), 1, 60), 6); let mask = 0; d.moves.forEach((m, k) => { if (kit.some((q) => q.id === m.id)) mask |= 1 << k; }); B.put(mask, 6); for (let k = 0; k < 4; k++) B.put(clamp(Math.round((like[k] ?? 0.5) * 3), 0, 3), 2); for (let k = 0; k < SLOTS; k++) { const n = r.trinkets?.[k] ? T.findIndex((t) => t.id === r.trinkets[k]) + 1 : 0; B.put(n > 127 ? 0 : n, 7); } }
  for (const h of HABITS) B.put(nib(style[h]), 4); for (let i = 0; i < 3; i++) { const up = !!list[i] && isRisen(data, list[i]); B.put(up ? 1 : 0, 1); B.put(up && kits[i].some((m) => m.id === data.byId[list[i].id].risen.move.id) ? 1 : 0, 1); } const all = new Uint8Array(BYTES + 2); all.set(B.b); const c = crc16(B.b); all[BYTES] = c >> 8; all[BYTES + 1] = c & 255; const w = new Bits(all); let s = ''; while (w.p < all.length * 8) { const left = all.length * 8 - w.p; s += LETTERS[left >= 5 ? w.get(5) : w.get(left) << (5 - left)]; } return HEAD + '-' + s.match(/.{1,5}/g).join('-');
}
/** Never throws. {ok:true, name, code, rings, style} or {ok:false, why} */
export function unpack(data, code) {
  const no = (why) => ({ ok: false, why }); if (typeof code !== 'string') return no('That is not a team code.'); let s = code.slice(0, 400).toUpperCase().replace(/[\s\-_.–—]+/g, ''); if (!s) return no('Paste a team code first.'); if (!/^RB/.test(s)) return no('A team code starts with RB2.'); if (!s.startsWith(HEAD)) return no('This code comes from another version of the game.'); s = s.slice(3).replace(/[ILOU]/g, (q) => SAME[q]);
  const need = Math.ceil((BYTES + 2) * 8 / 5); if (s.length !== need) return no(s.length < need ? 'The code is too short. A piece is missing.' : 'The code is too long. Copy only the code itself.'); const w = new Bits(new Uint8Array(BYTES + 4)); for (const q of s) { const v = LETTERS.indexOf(q); if (v < 0) return no(`The sign "${q.replace(/[<>&"]/g, '')}" cannot be part of a code.`); w.put(v, 5); }
  const body = w.b.slice(0, BYTES), c = crc16(body); if (w.b[BYTES] !== c >> 8 || w.b[BYTES + 1] !== (c & 255)) return no('One of the letters is wrong. Please copy it again.');
  const B = new Bits(body), E = new Bits(body); E.p = TAIL; if (B.get(4) !== VERSION) return no('This code comes from another version of the game.'); const n = B.get(2); if (!n) return no('There is no ring in this team.'); const rings = [], likes = [], T = trinketsOf(data);
  for (let i = 0; i < 3; i++) { const cl = B.get(4), num = B.get(4), level = B.get(6), mask = B.get(6), like = [0, 1, 2, 3].map(() => B.get(2) / 3), hung = [0, 1, 2].map(() => B.get(7)).filter(Boolean); if (i >= n) continue; if (cl > 11) return no('This team holds a creature nobody knows.'); const id = join(cl, num), d = data.byId[id]; if (barred(d, id)) return no(polite(d, id)); if (!d) return no('This team holds a creature nobody knows.'); if (level < 1 || level > 60) return no('One of the levels cannot be right.'); const moves = d.moves.filter((m, k) => mask & (1 << k)).map((m) => m.id), up = E.get(1) === 1, seven = E.get(1) === 1; if ((up || seven) && !isRisen(data, { id, risen: true }) || (seven && !up)) return no('One of the rings has moves that cannot be right.'); if (seven) moves.push(d.risen.move.id); if (!moves.length || moves.length > 4) return no('One of the rings has moves that cannot be right.'); if (hung.some((q) => !T[q - 1])) return no('One of the trinkets is unknown here. Both games need the same version.'); rings.push({ id, level, moves, ...(up ? { risen: true } : null), trinkets: hung.map((q) => T[q - 1].id) }); likes.push(like); }
  const why = refusal(data, rings); if (why) return no(why);
  const style = { moves: likes }; for (const h of HABITS) style[h] = B.get(4) / 15; return { ok: true, name: `The ${FIRST[c & 15]} ${LAST[(c >> 5) & 15]}`, code: HEAD + '-' + s.match(/.{1,5}/g).join('-'), rings, style };
}

/** Watches one side of a match and remembers habits, not moments. */
export class Habits {
  constructor(side) { this.side = side; this.n = 0; this.far = 0; this.close = 0; this.push = 0; this.guard = 0; this.answers = 0; this.dodges = 0; this.jumps = 0; this.swaps = 0; this.round = 0; this.walk = 0; this.wait = 0; this.waits = 0; this.full = 0; this.basic = 0; this.great = 0; this.use = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]; this.act = 0; this.was = 0; this.slot = 0; }
  see(m, inp) {
    if (m.phase !== 'fight') return; const s = m.sides[this.side], a = s.active, o = m.sides[1 - this.side].active; if (!a.alive || !o.alive) return; this.n++; const dx = o.pos.x - a.pos.x, dz = o.pos.z - a.pos.z, d = Math.sqrt(dx * dx + dz * dz); this.far += d; const down = inp & ~this.was; this.was = inp; if (inp & 128) this.guard++; if (down & 512) this.dodges++; if (down & 256) this.jumps++; if (s.slot !== this.slot) { this.slot = s.slot; this.swaps++; }
    if (inp & 63) { this.walk++; const side = Math.abs(a.vx * dz - a.vz * dx) / Math.max(0.1, d * Math.sqrt(a.vx * a.vx + a.vz * a.vz)); this.round += side || 0; } const A = a.act; if (A && A.serial !== this.act) { this.act = A.serial; this.push++; if (A.basic) this.basic++; else if (A.slot >= 0) { this.great++; this.use[s.slot][A.slot]++; } } if (s.meter >= 100) this.full++; else if (this.full) { this.wait += this.full; this.waits++; this.full = 0; }
  }
  /** Mix of what was known and what was seen. */
  style(old = {}, keep = 0.6) { if (this.n < 300) return old; const t = this.n / 30, k = { push: clamp(this.push / t / 1.7), guard: clamp((this.guard / 30) / (this.guard / 30 + this.dodges * 0.7 + 0.5)), jump: clamp(this.jumps / (this.jumps + this.dodges + 1)), far: clamp((this.far / this.n - 2.5) / 8), swap: clamp(this.swaps / t * 9), power: clamp(this.great * 2.6 / Math.max(1, this.great * 2.6 + this.basic)), hold: this.waits ? clamp(this.wait / this.waits / 30 / 9) : old.hold ?? 0.5, circle: clamp(this.walk ? this.round / this.walk : 0.5) }, out = {}; for (const h of HABITS) out[h] = Math.round(((old[h] ?? 0.5) * keep + k[h] * (1 - keep)) * 1000) / 1000; return out; }
  likes(slot) { const u = this.use[slot], top = Math.max(1, ...u); return u.map((q) => Math.round(q / top * 100) / 100); }
}
