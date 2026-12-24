// The Stray's story, step by step: what happens where, who says what, and what comes next.
import * as T from '../../vendor/three.module.js';
import W from './words.js';
import { Scenes } from './scene.js';
import { give } from '../bag.js';
import { el } from '../board.js';
import { STRAY } from './data.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), hyp = Math.hypot, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), $ = id => document.getElementById(id), S = W.story, ALL = 254;
// s: the same step as the rest of the game counts it. trail: the way to follow (8 and 9 are the two chair paths walked back, 10 leads to the sea cave). open: where you may walk.
export const STAGES = [
  { id: 'cove', s: 0, trail: 0, open: 1, name: 'The arch' },
  { id: 'organ', s: 0, trail: 0, open: 1, name: 'The Organ', wall: 0 },
  { id: 'west', s: 1, trail: 1, open: 2, name: 'Quill West' },
  { id: 'neck', s: 2, trail: 2, open: 70, name: 'The Museum' },
  { id: 'hole', s: 2, trail: 2, open: 70, name: 'The Blowhole' },
  { id: 'east', s: 3, trail: 3, open: 8, name: 'Quill East' },
  { id: 'out', s: 3, trail: 5, open: ALL, name: 'The rope chair' },
  { id: 'ask', s: 1, trail: 6, open: ALL, name: 'Quill West' },
  { id: 'back', s: 1, trail: 8, open: ALL, name: 'The rope chair' },
  { id: 'lens', s: 3, trail: 9, open: ALL, name: 'Quill East' },
  { id: 'cellar', s: 3, trail: 10, open: ALL, name: 'The sea cave' },
  { id: 'head', s: 4, trail: 4, open: 144, name: 'The Head', wall: 2 },
  { id: 'light', s: 5, trail: 4, open: 255, name: 'The lamp' },
  { id: 'free', s: 5, trail: 2, open: 255, name: 'The lamp', roam: true }];
export const AT = Object.fromEntries(STAGES.map((q, i) => [q.id, i]));
export const freshTale = () => ({ n: 0, said: [], msgs: {}, got: [], pages: [] });
// What the sea took from the boat and has given back. Trail, point, how far to the side.
const LOST = [[0, 7, 8], [0, 17, 11], [0, 26, 9], [0, 36, 10], [2, 108, 5], [2, 121, -6], [2, 139, 6], [2, 160, 5], [2, 176, -6], [3, 6, 4], [1, 40, -7], [1, 150, 6]];
const WOODS = [[0, 5, 5.5], [0, 12, 7], [0, 20, 6]], BOW = [0, 2, 4.2];
const think = q => q.flatMap(a => a.think || []);
export class Tale {
  constructor(J) {
    this.J = J; this.g = J.g; this.sc = new Scenes(J); this.q = []; this.qt = 0; this.h = {}; this.busy = false; const L = J.land, off = ([k, i, d]) => { const t = L.trail[k], a = t[Math.max(0, i - 1)], b = t[Math.min(t.length - 1, i + 1)], l = hyp(b[0] - a[0], b[1] - a[1]) || 1; return [t[i][0] - (b[1] - a[1]) / l * d, t[i][1] + (b[0] - a[0]) / l * d]; };
    const spot = (id, [x, z], r, say, on, act, glow, o = {}) => { const s = { id, x, z, r, say, on, act, glow, ...o }; J.spots.push(s); return s; };
    this.bow = spot('bow', off(BOW), 2.4, 'Pick up the bow', () => this.at('cove') && !this.has('bow'), () => { this.note('bow'); const t = J.trip; for (const k of ['bow']) if (!t.gear.includes(k)) t.gear.push(k); give(t.bag, { arrow: 6 }); this.g.snd.fx('pick'); this.g.snd.sting('find'); this.g.got('Your satchel, your bow, 6 arrows'); J.near = null; J.keep(); J.hud(true); }, 'wood');
    this.woods = WOODS.map((q, i) => spot('drift' + i, off(q), 2.2, 'Pick up driftwood', () => this.at('cove') && !this.has('drift' + i), () => { this.note('drift' + i); give(J.trip.bag, { wood: 2 }); this.g.snd.fx('stick'); this.g.got('+2 firewood'); J.near = null; J.keep(); J.hud(true); }, 'wood'));
    this.lost = LOST.map((q, i) => spot('lost' + i, off(q), 2.3, 'Look at it', () => !this.t.got.includes(i), () => { this.t.got.push(i); const f = W.finds[i]; this.g.snd.fx('pick'); this.g.snd.sting('find'); this.g.got(f.name); this.think([f.line]); J.near = null; J.keep(); }, 'glass'));
    const P = n => L.places.find(p => p.name === n), at = (n, dx = 0, dz = 0) => { const p = P(n); return [p.x + dx, p.z + dz]; }; this.P = P;
    spot('chair-e', at('eastchair'), 3.6, () => this.at('out') ? 'Sit in the rope chair' : 'Ride the rope chair', () => J.w.x > 0 && this.t.n >= AT.out && !this.at('lens'), () => this.ride('west')); spot('chair-w', at('westchair'), 3.6, () => 'Ride the rope chair', () => J.w.x < 0 && this.t.n >= AT.back, () => this.ride('east'));
    spot('cellar', at('steps'), 4, 'Climb down to the sea cave', () => this.at('cellar') || this.over, () => this.down()); spot('gull', at('corwin', -4.4, -8.6), 3, 'Look at the gull', () => J.trip.told.includes('ask-hesper') && !J.trip.told.includes('dorothy') && this.t.n >= AT.east, () => { J.trip.told.push('dorothy'); this.g.snd.sting('clue'); this.think(['White feather over one eye. Fat as a cushion.', 'Dorothy. Hesper’s been waiting nine years on a Monday.']); J.keep(); }, 'feather', { gy: P('corwin').y + 1.3 });
  }
  get t() { return this.J.trip.tale; } get stage() { return STAGES[this.t.n] || STAGES[0]; } get over() { return this.stage.id === 'free'; } get st() { return this.J.st; }
  at(id) { return this.stage.id === id; }
  has(k) { return this.t.said.includes(k); } note(k) { if (!this.has(k)) this.t.said.push(k); }
  // The next step of the story.
  go(id) { const t = this.t, J = this.J; t.n = AT[id]; const q = this.stage; J.trip.step = q.s; if (q.roam) J.trip.roam = true; J.w.open = q.open; J.w.roam = !!q.roam; J.folk.again(); this.h = {}; J.near = J.near2 = null; this.each('stage', id); J.keep(); J.hud(true); }
  each(f, ...a) { for (const m of this.J.mods) if (m[f]) m[f](...a); }
  begin() { this.J.w.open = this.stage.open; this.J.w.roam = !!this.stage.roam; this.q = []; this.qt = 0; this.h = {}; this.busy = false; this.each('stage', this.stage.id); }
  // ---------- thoughts on the way, one after the other
  think(list, gap = .7) { for (const text of list) this.q.push({ text, gap }); }
  once(k, list) { if (this.has(k)) return false; this.note(k); this.think(list); return true; }
  talk(dt) { if (!this.q.length) return; if (this.g.mode() !== 'walk') return; this.J.quiet = 0; if ((this.qt -= dt) > 0) return; const l = this.q.shift(), s = clamp(l.text.length * .06 + 1.7, 2.6, 7.5); this.g.tell(l.text, { story: true, s }); this.qt = s + l.gap; }
  // ---------- who stands where in a scene
  me() { const w = this.J.w; return { face: () => V(w.x, w.y + 1.62, w.z), get yaw() { return w.yaw; } }; }
  cast(...ids) { const o = { aren: this.me() }; for (const id of ids) { const p = this.J.folk.all[id]; if (p && p.p) o[id] = p; } return o; }
  // Stand in front of somebody, as if you had walked up to them.
  meet(id, r = 2.05) { const J = this.J, w = J.w, p = J.folk.all[id]; if (!p || !p.p) return; const f = Math.atan2(w.x - p.p.x, w.z - p.p.z), a = p.yaw + clamp(Math.atan2(Math.sin(f - p.yaw), Math.cos(f - p.yaw)), -.7, .7); w.place(p.p.x + Math.sin(a) * r, p.p.z + Math.cos(a) * r, a + Math.PI); w.v = 0; J.still(); }
  near(name, r) { const p = this.P(name), w = this.J.w; return hyp(p.x - w.x, p.z - w.z) < r && Math.abs(p.y - w.y) < 9; }
  // Close enough to a person to begin, and the person has arrived from the disk (or never will).
  by(id, r) { if (!this.near(id, r)) { this.wt = 0; return false; } this.wt = (this.wt || 0) + .12; const p = this.J.folk.all[id]; return !!(p && p.p) || this.wt > 9; }
  // Runs one piece of the story from beginning to end; nothing else starts meanwhile.
  async act(f) { if (this.busy) return; this.busy = true; this.q = []; this.g.tell(''); try { await f(); } catch (e) { console.warn('tale', e); if (this.sc.on) this.sc.end(); } this.busy = false; }
  scene(list, o) { return this.sc.play(list, o); }
  // ---------- every frame while you walk
  update(dt) {
    this.talk(dt); if (this.busy || this.J.busy || this.J.talking && this.q.length) return; const J = this.J, w = J.w, id = this.stage.id, m = J.m; this.tick = (this.tick || 0) + dt; if (this.tick < .12) return; this.tick = 0;
    if (id === 'cove') { this.once('cove', think(S.cove).slice(2)); if (J.trip.lit.includes('arch') && !this.h.lit) { this.h.lit = 1; this.g.wait(3).then(() => { if (this.at('cove')) { this.think(think(S.fire).slice(1)); this.go('organ'); } }); } }
    if (id === 'organ' && !this.q.length && J.along().left < 40) this.once('organ', think(S.organ).slice(0, 2));
    if (id === 'west') { if (this.by('hesper', 13)) this.act(() => this.west()); }
    if (id === 'neck') { const at = J.along(), x = w.x; if (x > -68 && x < -38 && !m.tide.low) this.once('neckWait', think(S.neckWait)); if (x > -34 && x < 20 && this.once('neckCross', think(S.neckCross))) this.h.x = 1; if (this.by('pell', 9)) this.act(() => this.museum()); }
    if (id === 'hole' && w.x > 24 && w.x < 82 && w.y < 2.4 && m.tide.k > .1 && !this.has('neckLate')) { this.note('neckLate'); this.q = []; this.think(['“You’re going to want to run!”', ...think(S.neckLate), '“Lovely. Knees high. I’ve seen worse.”'], .2); this.g.snd.fx('gust'); }
    if (id === 'hole' && this.near('hole', 14)) { if (this.once('blow', think(S.blow))) m.goat.leap && m.goat.leap(); }
    if (id === 'east') { if (!this.has('blowUp') && this.once('blowUp', think(S.blowUp).slice(2))) this.h.up = 1; if (this.by('corwin', 13)) this.act(() => this.east()); }
    if (id === 'out' && this.near('eastchair', 11)) this.once('chairOut', think(S.chairOut).slice(0, 2));
    if (id === 'ask' && this.near('hesper', 13)) this.act(() => this.tellHer());
    if (id === 'back' && this.near('westchair', 20)) this.once('chairBack', think(S.chairBack).slice(1, 2));
    if (id === 'lens' && this.near('corwin', 13)) this.act(() => this.heavy());
    if (id === 'cellar' && this.near('steps', 16)) this.once('cellarIn', think(S.cellarIn).slice(1, 2));
    if (id === 'head') { this.once('storm', [...think(S.storm).slice(1, 3), ...think(S.boatSeen)]); } if (id === 'light') this.act(() => this.lamp()); if (this.over) this.once('free', [W.after.aren[0]]);
    this.muse(); }
  // Things you notice on the way, picked by where you are.
  muse() { const J = this.J, w = J.w, A = J.g.air; if (this.q.length || J.talking || J.bow || w.v < .6) { this.mt = J.t; return; } if (J.t - (this.mt || 0) < 9 || J.t - (this.ms || -40) < 34) return; const x = w.x, z = w.z, area = A.rain > .5 ? 'rain' : A.mist > .55 ? 'fog' : J.g.day > 1.9 ? 'night' : J.g.day < .13 && J.trip.nights ? 'dawn' : A.wind > .62 ? 'wind' : z > 205 && x < -200 ? 'cove' : x < -330 && z > -20 || x < -430 ? 'cliffs' : x < -112 ? 'west' : x < 130 && w.y < 12 ? 'neck' : z < -60 && x > 300 ? 'head' : 'east', L = W.thoughts[area] || [], i = L.findIndex((_, i) => !this.has(area + i)); if (i < 0) { this.ms = J.t; return; } this.note(area + i); this.ms = J.t; this.think([L[i]]); }
  // Where the marker floats when it is not simply the end of the trail.
  goal() { const id = this.stage.id, w = this.J.w; if (id === 'cove') { if (!this.has('bow')) return this.bow; if ((this.J.trip.bag.wood || 0) < 2) { const l = this.woods.filter(s => s.on()).sort((a, b) => hyp(a.x - w.x, a.z - w.z) - hyp(b.x - w.x, b.z - w.z)); if (l[0]) return l[0]; } return this.P('arch'); } if (id === 'neck') return w.x > -40 ? this.P('pell') : null; if (this.over) return null; return null; }
  // ---------- the scenes
  async west() { this.meet('hesper', 2.4); const c = this.cast('hesper'), J = this.J; await this.scene(S.west.slice(0, 5), { cast: c, keep: true, side: 1 }); this.meet('hesper'); await this.scene([...S.west.slice(5), ...S.lens, ...W.messages[0].said.map(text => ({ who: 'hesper', text }))], { cast: this.cast('hesper') }); if (!J.trip.met.includes('hesper')) J.trip.met.push('hesper'); J.trip.food = Math.min(100, J.trip.food + 40); J.w.warm = 100; J.trip.camp = 'hesper'; this.g.got('Hot soup'); this.go('neck'); }
  async museum() { this.meet('pell'); await this.scene(S.museum, { cast: this.cast('pell') }); const t = this.J.trip; if (!t.met.includes('pell')) t.met.push('pell'); this.note('tin'); this.g.got('A tin of peppermints'); this.go('hole'); }
  async east() { this.meet('corwin', 2.4); await this.scene(S.east.slice(0, 2), { cast: this.cast('corwin'), keep: true, wide: 1.2 }); this.meet('corwin'); await this.scene([...S.east.slice(2), ...S.slate, ...W.messages[1].wrote.map(l => ({ ...l, who: 'corwin' }))], { cast: this.cast('corwin') }); const t = this.J.trip; if (!t.met.includes('corwin')) t.met.push('corwin'); this.note('oil'); this.g.got('A can of oil and a new wick'); t.food = Math.min(100, t.food + 40); this.J.w.warm = 100; t.camp = 'corwin'; this.go('out'); }
  async pass(m, o) { const c = m.choices, i = await this.sc.choose(c.map(a => a.q)); this.t.msgs[m.id] = c[i].how; await this.scene([...c[i].pass.map(text => ({ who: 'aren', text })), ...c[i].answer.map(a => a.slate ? { slate: a.slate, act: a.act } : { who: o.to, text: a })], o); }
  async tellHer() { this.meet('hesper'); const o = { cast: this.cast('hesper'), keep: true }, m = W.messages[2]; this.J.trip.told.push('seen2'); await this.scene([...S.tellHer], o); await this.pass(m, { ...o, to: 'hesper' }); await this.scene(S.chairBack.slice(0, 3), { cast: o.cast }); this.note('lens'); this.g.got('The lens. Mind the socks.'); this.go('back'); }
  async heavy() { this.meet('corwin'); const o = { cast: this.cast('corwin'), keep: true }, m = W.messages[3]; await this.pass(m, { ...o, to: 'corwin' }); await this.scene([{ think: ['The door at the foot of the Head is under half a cliff.', 'He draws a wave, and a hole, and an arrow going up. Then he draws a small hat on the arrow.'] }], { cast: o.cast }); this.go('cellar'); }
  // A message still to be passed on, for the talk menu.
  message(id) { const n = this.t.n, m = id === 'corwin' && n >= AT.out ? W.messages[0] : id === 'hesper' && n >= AT.ask ? W.messages[1] : null; if (!m || this.t.msgs[m.id]) return null; return { m, label: id === 'corwin' ? 'Tell him what Hesper said' : 'Tell her what Corwin wrote', lead: id === 'corwin' ? { slate: 'DID SHE SAY ANYTHING?', act: 'He holds the slate as if it were hot.' } : 'Well? He wrote something. He always writes something.' }; }
  // Small changes to what people say, because of what you carry or have seen.
  bend(id, q) { if (id === 'hesper' && q.q === 'Ask about the bow') return [q.a[0], 'Go on, then. If one pays, don’t shoot that one.', 'Here. Six arrows. I want four of them back.']; return q.a; }
  asked(id, q) { const t = this.J.trip; if (id === 'hesper' && q === 'Ask about the bow' && !this.has('arrows')) { this.note('arrows'); give(t.bag, { arrow: 6 }); this.g.got('+6 arrows'); } }
  thanks(id) { const t = this.J.trip; if (id === 'hesper') { this.g.wear.find('mustard') || give(t.bag, { berry: 6 }); } if (id === 'corwin') { give(t.bag, { peg: 3, meat: 2 }); this.g.got('+3 rope, +2 meat'); } if (id === 'pell') { give(t.bag, { glass: 6, coin: 12 }); this.g.got('+6 sea glass, +12 coins'); } }
  // What you have picked up of his, and the pages of the watch book, for the notes in the bag.
  kept() { const t = this.t, o = []; if (t.got.length || this.has('tin')) { o.push(el('h3', '', 'From our boat')); if (this.has('tin')) o.push(el('p', 'tip', 'A tin of peppermints. I know the dent. He sat on it.')); for (const i of t.got) o.push(el('p', 'tip', W.finds[i].name + '. ' + W.finds[i].line)); } const n = this.J.trip.told.filter(k => k.startsWith('nt-')).length; if (n) o.push(el('h3', '', 'Pages of the watch book'), el('p', 'tip', 'You have found ' + n + ' of ' + STRAY.fires.length + '. They are in the tins beside the old fire pits.')); return o; }
  // ---------- the rope chair, the sea cave, the two climbs, the lamp
  ride(to) { return this.act(async () => { const J = this.J, id = this.stage.id, first = id === 'out' || id === 'back'; await J.m.chair.ride(to, { lens: id === 'back', first }); if (id === 'out' && to === 'west') this.go('ask'); if (id === 'back' && to === 'east') { this.note('over'); this.go('lens'); } J.keep(); }); }
  down() { return this.act(async () => { const first = this.at('cellar'); const read = await this.J.m.cellar.run(first); if (first && read) { this.note('page'); this.go('head'); } this.J.keep(); }); }
  // At the top of a climb. n: which wall.
  async topped(n, line) {
    const st = this.st, g = this.g, me = st.token(), save = g.save; save.at = null; if (save.open <= n) { save.open = n + 1; save.points++; } g.keep(); await g.wait(1.3); if (me !== st.run) return; const c = st.climb, q = c.world(c.cl.S.v), wide = st.wide; st.mode = 'film'; if (n === 2) { this.go('light'); this.J.trip.x = null; g.save.trip.day = 1.92; await g.veil(true); if (me !== st.run) return; st.goWalk(); return; }
    g.snd.sting('win'); const t = think(S.top), far = V(300, 60, -9000); await st.play([
      { s: 5, p: [q.clone().add(V(wide(4), .7, wide(4.6))), q.clone().add(V(wide(9), 3.4, wide(9)))], t: [q.clone(), q.clone().add(V(-1, -.6, -2))], line: t[0], fov: 42 },
      { s: 7, day: Math.max(.34, g.day), do: () => st.drop(), p: [V(-250, 46, 196), V(-300, 74, 170)], t: [V(-330, 42, 60), V(-300, 44, 0)], line: t[1], fov: 48 },
      { s: 7, p: [V(-150, 78, 150), V(-70, 86, 130)], t: [V(398, 82, -152), V(398, 84, -152)], line: t[2], fov: 26 },
      { s: 7.5, p: [V(-120, 66, -40), V(-60, 74, -90)], t: [far, far], line: t[3] + ' ' + t[4], fov: 24 },
      { s: 6, p: [V(-250, 72, 60), V(-272, 64, 20)], t: [V(-326, 55, -54), V(-326, 55, -54)], line: t[5], fov: 30 }]); if (me !== st.run) return; this.go('west'); this.J.trip.x = null; g.save.trip.day = Math.max(g.save.trip.day, .3); st.goWalk();
  }
  // At the tower: from the door in the storm to the boat on the beach.
  async lamp() { const l = this.J.m.lamp; if (!await l.night()) return; const me = l.run; await l.morning(); if (me !== l.run) return; await this.end(); }
  // Morning, and who was in the boat.
  async end() { const st = this.st, g = this.g, me = st.token(); g.save.done = Math.max(1, g.save.done); g.keep(); this.go('free'); this.J.trip.x = null; g.save.trip.nights++; g.save.trip.day = .08; const l = this.J.m.lamp; l.view = .01; g.setDay(1.32); g.veil(false); await this.card(); l.view = 0; g.setDay(.08); if (me !== st.run) return; st.goWalk(); }
  // The last card: the island is lit, and the next one is waiting. Shown once.
  card() { const g = this.g, [a, b, c] = S.endcard; if (!$('straycard')) { const s = el('section', 'screen'); s.id = 'straycard'; const h = el('h1', '', a.text), r = el('div', 'row'), go = el('button', 'big', b.text), no = el('button', 'ghost', c.text); go.id = 'cardgo'; no.id = 'cardno'; r.append(go, no); const low = el('div', 'low'); s.append(low); low.append(h, el('p', 'sub', 'The lamp turns every night from now on. Dad’s float washed up on Kettle Island, and from the top of its mountain you can see the way home.'), r); document.body.append(s); } return new Promise(ok => { $('cardgo').onclick = () => { g.snd.fx('tap'); this.J.sail('kettle'); }; $('cardno').onclick = () => { g.snd.fx('tap'); ok(); }; g.show('straycard'); g.veil(false); $('cardgo').focus({ preventScroll: true }); }); }
  // The very beginning: pebbles, a hat, and something chewing.
  async arrive() {
    const st = this.st, g = this.g, J = this.J, me = st.token(); await g.veil(true); if (me !== st.run) return; st.clear(); g.save.seen = true; g.keep(); st.mode = 'film'; const t = J.trip; t.tale = freshTale(); t.step = 0; t.x = null; t.bag.arrow = t.bag.shot = 0; const w = J.w; w.place(-405.5, 277.6, 2.75); w.down = 1; g.hero.root.visible = true; g.setDay(.05); const o = V(w.x, w.y, w.z), I = W.intro, wide = st.wide; this.each('show', true); this.each('stage', 'arrive'); st.pose = dt => { J.t += dt; w.down = 1; J.lieBack(); this.each('update', dt, st.eye); }; g.veil(false);
    await st.play([
      { s: 6, day: .05, p: [o.clone().add(V(-wide(1.1), .42, wide(1.5))), o.clone().add(V(-wide(.8), .5, wide(1.7)))], t: [o.clone().add(V(.1, .15, -.1)), o.clone().add(V(.1, .15, -.1))], line: I[0], fov: 34 },
      { s: 6.5, p: [o.clone().add(V(wide(3.4), .5, wide(5.4))), o.clone().add(V(wide(2.6), .7, wide(4.8)))], t: [o.clone().add(V(-.6, .3, 0)), o.clone().add(V(-.6, .5, 0))], line: I[1], fov: 40 },
      { s: 6, p: [o.clone().add(V(-1.2, 2.1, 1)), o.clone().add(V(-1, 1.8, .9))], t: [o.clone().add(V(.1, .1, -.2)), o.clone().add(V(.1, .1, -.2))], line: I[2], fov: 36 },
      { s: 5, p: [o.clone().add(V(-wide(2.6), .5, wide(1.6))), o.clone().add(V(-wide(2.3), .55, wide(1.4)))], t: [o.clone().add(V(.9, .5, -1.2)), o.clone().add(V(.9, .5, -1.2))], line: I[3], fov: 34 },
      { s: 5.5, p: [o.clone().add(V(-wide(2.3), .55, wide(1.4))), o.clone().add(V(-wide(3.6), 1.2, wide(3)))], t: [o.clone().add(V(.9, .5, -1.2)), o.clone().add(V(.6, .6, -1))], line: I[4], fov: 34 },
      { s: 7, p: [V(-430, 5.4, 292), V(-436, 8, 300)], t: [V(-360, 14, 214), V(-352, 16, 206)], line: think(S.cove)[0], fov: 46 }]); st.pose = null; w.down = 0; if (me !== st.run) return; st.goWalk();
  }
}
