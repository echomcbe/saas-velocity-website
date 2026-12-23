// Nights in the same place. Rings knock for whoever sits near them: two nights in a village you are a guest, from the third night on lonely wild rings come for you.
// Whether and when they come is decided by building.raids; this file counts for the story, lets people warn you in time, and says thank you afterwards.
import { REGIONS } from '../world/layout.js';

export class Nights {
  constructor(S) { this.S = S; this.g = S.g; this.day = 1; this.place = null; this.row = 0; this.said = {}; this.hello = {}; this.wait = 3; this.last = null; const on = (n, f) => S.g.bus.on(n, f);
    on('sleep', (e) => this.slept(e)); on('raid:warn', (e) => this.warned(e)); on('raid:start', (e) => { if (!e?.story) this.now = { kind: e?.kind || this.last?.kind, at: this.village(1.7)?.id || null }; }); on('raid:end', (e) => { if (!e?.story) this.over(e); }); }
  get list() { return Object.values(this.g.data.villages || {}); }
  /** The village the player stands in, or null. */
  village(k = 1.35) { const p = this.g.player.pos; for (const v of this.list) { const c = this.S.places.at(v.id === 'goldgrass' ? 'barleymow' : v.id === 'cogspire' ? 'cogspire' : HOME[v.id]), s = REGIONS[v.id]?.site; if (!c || !s) continue; const r = (this.S.places.flat ? Math.min(28, s.r * 0.3) : s.r * k); if ((c.x - p.x) ** 2 + (c.z - p.z) ** 2 < r * r && Math.abs(c.y - p.y) < 60) return v; } return null; }
  count(id) { const own = this.place === id ? this.row : 0, r = this.g.building?.raids?.nightsIn?.(id); return Math.max(own, Number.isFinite(r) ? r : 0); }
  slept(e) { this.day++; const v = this.village(), id = v?.id || null; if (id && this.place === id) this.row++; else { this.row = id ? 1 : 0; this.said = {}; } this.place = id; this.S.flags.slept = true; if (!id) this.S.flags.slept_out = true; this.S.touch(); if (v && !this.S.calmed && this.count(id) === 2 && !this.said[2]) { this.said[2] = 1; this.queue = { v, l: v.nights?.[2] }; } void e; }
  warned(e) { this.last = e; const v = e?.kind === 'village' ? this.village(1.7) : null; if (v && !this.said[3]) { this.said[3] = 1; this.queue = { v, l: v.nights?.[3] }; } else if (e?.kind === 'camp' && !this.S.flags.camp_warned) { this.S.flags.camp_warned = true; this.queue = { l: ['- The birds have stopped. Something out there is standing still so that you will not hear it.', '- A fire on the side you cannot see. A bell on a string. Somebody of yours awake outside. That is how you keep a camp.'] }; } }
  over(e) { const n = this.now; this.now = null; if (!n?.at && n?.kind !== 'village') return; const v = this.list.find((q) => q.id === n.at); if (!v) return; const won = e?.won !== false; this.queue = { v, l: won ? v.thanks : v.hurt, gift: won ? v : null, late: 3 }; if (won) this.S.bump('defended'); }
  update(dt) {
    if ((this.wait -= dt) > 0) return; this.wait = 0.8; const S = this.S, g = this.g; if (!S.free) return; const q = this.queue;
    if (q) { if (q.late) { q.late = 0; this.wait = 2.5; return; } this.queue = null; if (q.l) S.scenes.run(q.l, {}).then(() => { if (q.gift) { S.give('washer', 60); S.give('mending_salve', 1); S.give(g.data.creatures.find((c) => c.cls === q.gift.cls)?.food || 'heal_tea', 2); } }); return; }
    const v = this.village(); if (!v) return; const h = g.world.hour ?? 12;
    if (!S.calmed && this.place === v.id && this.count(v.id) >= 2 && !this.said[3] && (h >= 18.5 || h < 3)) { this.said[3] = 1; S.scenes.run(v.nights?.[3] || []); return; }
    if (!this.hello[v.id] && v.hello?.length && S.done('m06')) { const who = v.hello[0].split(':')[0], n = S.cast.get(who), p = g.player.pos; if (n && n.pos.distanceTo(p) < 4.2) { this.hello[v.id] = 1; S.touch(); S.scenes.run(v.hello, { who }); } else if (!S.cast.sent && !S.cast.step[who] && !this.tried?.[v.id]) { (this.tried ||= {})[v.id] = 1; S.cast.send(who); } }
  }
  pack() { return { day: this.day, place: this.place, row: this.row, said: this.said, hello: this.hello }; }
  unpack(s) { this.day = s.day || 1; this.place = s.place || null; this.row = s.row || 0; this.said = s.said || {}; this.hello = s.hello || {}; }
}
export const HOME = { goldgrass: 'barleymow', cinderhorn: 'kilnfoot', coral: 'seven_masts', frostmantle: 'warmwater', sunscar: 'saltwell', elderwood: 'underleaf', skyshards: 'upper_tether', stormbreak: 'hangnest', cogspire: 'cogspire', bloomvale: 'sweetwick', duskmoor: 'lastlight', mirefen: 'stiltham' };
