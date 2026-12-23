// Everything in the open world that nobody has to do.  Each part is a file of its own and the game goes on without any of them.
//
//   extras.power(cls?)          uses the world power of the creature you wear, or of the one that walks with you (key Z). Every class has one, see powers.js
//   extras.photo(on?)           photo mode on or off (key O)
//   extras.race(id)             takes you to the start question of a race;  extras.race() stops the race that runs
//   extras.event(name)          starts a sky event now: 'fallingrings' 'aurora' 'migration' 'moonfog' 'warmtide' 'bigstorm'
//
// State for the screens (all plain data, read it whenever you like):
//   extras.powers.now           {cls, id, name, text, icon, ready 0..1, on 0..1, uid} or null
//   extras.secrets.list()       [{id, name, region (its name), regionId, kind, state 0 unseen | 1 seen | 2 open | 3 done, x, z, hint, cls (who can help), by, note}]      extras.secrets.count(regionId?) -> {done, seen, of}
//   extras.secrets.letters()    [{id, name, region, by 'Maud' | 'Osric', note}]  the notes found so far
//   extras.races.list()         [{id, name, region (its name), regionId, kind 'fly'|'swim'|'run'|'climb', best (seconds) , medal 0..3, times [gold, silver, bronze], x, z, text}]      extras.races.live  the race that runs, or null
//   extras.glide.list()         [{id, name, place, best (points), medal 0..3}]      extras.glide.live  the glide course that runs, or null (platform, winds, landing net; see glide.js)
//   extras.coats.book           {creatureId: {seen: 1, owned: 1}} and extras.coats.of(ring | creature) -> true: first coats, the rare colours. extras.coats.colors(id) -> [css, css, css], extras.coats.name(id), extras.coats.toggle(uid) wears or puts away the first coat
//   extras.skies.now            {id, name, text, left 0..1} or null      extras.skies.calendar(days) -> [{day (0 = today), id, name, region (in words), sure}]
//   extras.album.list()         [{id, title, place, day, hour, url, wish, frame}]      extras.album.wishes()  [{id, who, title, text, state 0 open | 1 done, reward}]      extras.album.browse(id?) opens the large album, .save(id) gives the file to the player, .remove(id)
//   extras.maps.list()          [{id, name, state 0 not yet | 1 have | 2 found, url (a drawn picture), line}]      extras.maps.show(id) unrolls it at the edge of the screen
//   extras.merchant.where       {x, z, name, to, open} or null      extras.merchant.stock  [{id, name, price, left, text, kind}]
// Events: 'power' {cls, id, actor}   'secret:seen' {id}   'secret:open' {id}   'secret:done' {id, name, region, done, of}   'race:start' {id}   'race:gate' {id, n, of, time, gap}   'race:end' {id, time, medal, best, won}
//         'coat:seen' {id, creature}   'coat:own' {id, uid}   'sky:start' {id, name, text, region}   'sky:end' {id}   'photo:mode' {on} (ui.current is 'photo' then)   'photo:taken' {id, url, subjects}   'photo:wish' {id}   'map:have' {id}   'map:found' {id}   'merchant' {region, near}   'merchant:sold' {id, price}
import { loadJSON, report } from '../core/core.js';
import { Kit } from './kit.js';

const PARTS = [['powers', './powers.js', 'Powers'], ['coats', './coats.js', 'Coats'], ['secrets', './secrets.js', 'Secrets'], ['races', './races.js', 'Races'], ['glide', './glide.js', 'Glide'], ['skies', './skies.js', 'Skies'], ['album', './photo.js', 'Photo'], ['maps', './maps.js', 'Maps'], ['merchant', './merchant.js', 'Merchant']];
export class Extras {
  constructor(g) { this.g = g; this.parts = []; this.data = {}; this.kept = {}; this.bad = {}; }
  async init() {
    const g = this.g, only = g.query?.get('extra')?.split(','); try { this.data = await loadJSON('data/extras.json'); } catch (e) { console.warn('no data/extras.json'); }
    this.kit = new Kit(g); await this.kit.init(); this.keys();
    for (const [key, file, cls] of PARTS) { if (only && !only.includes(key)) continue; try { const m = await import(file), p = new m[cls](g, this); await p.init?.(); this[key] = p; this.parts.push([key, p]); } catch (e) { if (/Failed to fetch|404|error loading/i.test(String(e))) console.warn('extras: no ' + key + ' yet'); else report(e, 'extras ' + key); } }
    g.save?.slice?.('extras', () => { const o = {}; for (const [k, p] of this.parts) if (p.pack) o[k] = p.pack(); return o; }, (s) => { for (const [k, p] of this.parts) if (s?.[k] && p.unpack) p.unpack(s[k]); });
    g.bus.on('ready', () => { for (const [k, p] of this.parts) try { p.ready?.(); } catch (e) { report(e, 'extras ' + k); } });
  }
  /** Two buttons that only the extras use. The player can change them like all others once the interface knows them. */
  keys() { const I = this.g.input, add = () => { const K = this.g.ui?.keys, L = { power: ['KeyZ'], photo: ['KeyO'] }; if (K?.map && K.apply) { let n = 0; for (const a in L) { if (K.stock) K.stock[a] ||= [...L[a]]; if (!K.map[a]) { K.map[a] = [...(this.g.settings?.v?.keys?.[a] || L[a])]; n = 1; } } if (n) { K.apply(); K.redraw?.(); } } else if (I?.by) for (const a in L) for (const k of L[a]) { const l = (I.by[k] ||= []); if (!l.includes(a)) l.push(a); } }; add(); this.g.bus.on('ready', add); this.g.bus.on('settings', add); }
  update(dt) { this.kit?.update(dt); for (const [k, p] of this.parts) { if (this.bad[k] > 20) continue; try { p.update?.(dt); } catch (e) { this.bad[k] = (this.bad[k] || 0) + 1; if (this.bad[k] < 3) report(e, 'extras ' + k); } } }
  /** The name of a region for people. */
  land(id) { return this.g.world?.layout?.REGIONS?.[id]?.name || (this.g.data.world?.regions || []).find((r) => r.id === id)?.name || id; }
  power(cls) { return this.powers?.use(cls) ?? false; }
  photo(on) { return this.album?.mode(on) ?? null; }
  race(id) { return id === undefined ? this.races?.stop() : this.races?.ask(id) ?? null; }
  event(name) { return this.skies?.start(name) ?? null; }
}
