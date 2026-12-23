// The fiddler, the hunter and the ski runner turn up at your fires. What you say to them is remembered, and in the end each of them is for you or against you.
import * as T from '../vendor/three.module.js';
import { PEOPLE } from './folk.js';
import { ROPE } from './meet.js';
import { HIDDEN } from './embers.js';
import { give, take, has, words } from './bag.js';
import { MATES, bond, mood, kept } from './bond.js';
import W from './words-mates.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), $ = id => document.getElementById(id);
// Who, which evening with them, which part of the journey, which fire, which log there. Without a fire they stand and play.
const SEATS = [
  ['ivar', 0, 0, 'cove', 1], ['gro', 0, 0, 'shorecamp', 2], ['ivar', 1, 1, 'forest', 1], ['gro', 1, 2, 'rock', 1], ['gro', 2, 2, 'kettle', 1], ['kaja', 0, 2, 'birches', 1],
  ['ivar', 2, 3, 'highcamp', 2], ['kaja', 1, 3, 'windwall', 1], ['kaja', 2, 4, 'door', 1], ['gro', 3, 4, 'snowhollow', 1], ['ivar', 3, 4, 'ropecamp'] ];
// The log for a guest at a fire: the one that leaves the first for you, and nobody sits on the lap of whoever lives there.
const S0 = camp => /^(shore|fern|high)camp$/.test(camp) ? 2 : 1;
const FOOD = [['meat', 1], ['fish', 1], ['mush', 2], ['berry', 3], ['rowan', 1]];
export class Mates {
  constructor(J) { this.J = J; this.g = J.g; this.F = J.folk; this.F.held = {}; this.tick = 0; this.seen = {}; this.spite = 0; this.pts = {}; }
  get trip() { return this.g.save.trip; }
  b(id) { const t = this.trip, o = t.bond || (t.bond = {}); return o[id] || (o[id] = { n: 0, d: 0, at: 0, g: 0, f: [], e: '' }); }
  mood(id) { return mood(bond(this.trip, id)); }
  // Where a fire is along the trail of this step: the number of the nearest point.
  point(camp, k) { const key = camp + k; if (this.pts[key] === undefined) { const s = camp === 'ropecamp' ? ROPE : this.g.village.spots[camp]; let b = 0, d = 1e9; this.J.land.trail[k].forEach((p, i) => { const q = (p[0] - s.x) ** 2 + (p[1] - s.z) ** 2; if (q < d) { d = q; b = i; } }); this.pts[key] = b; } return this.pts[key]; }
  // ---------- who sits where
  // The evening that is still to come on this part of the journey, or nothing.
  due(id) {
    const t = this.trip, n = (bond(t, id) || { n: 0 }).n; if (!t || t.roam || t.step > 4) return null; const me = this.J.along(), k = this.J.step.trail;
    const L = SEATS.filter(q => q[0] === id && q[2] === t.step && q[1] >= n && !(id === 'kaja' && q[1] > 1 && !n) && !(q[3] === 'ropecamp' && !n)); return L.find(q => this.point(q[3], k) > me.i - 8) || L[L.length - 1] || null;
  }
  // On an evening with nothing planned one of them may stop at the next fire that is burning.
  visit(id, taken) {
    const t = this.trip, J = this.J, i = MATES.indexOf(id); if (this.g.day < 1.2 || !(bond(t, id) || {}).n || (t.nights + t.step) % 3 !== i) return null; const me = J.along(), k = J.step.trail; let b = null;
    for (const s of J.spots) { const S = this.g.village.spots[s.camp]; if (!s.camp || !J.burns(s) || !S || !S.seats || !S.seats.length || taken.includes(s.camp) || !J.reachable(s)) continue; if (this.J.tam.at && this.J.tam.at.camp === s.camp) continue; const p = this.point(s.camp, k), T0 = J.land.trail[k][p]; if (Math.hypot(T0[0] - s.x, T0[1] - s.z) > 45 || p < me.i - 4) continue; if (!b || p < b[0]) b = [p, s.camp]; }
    return b ? [id, -1, t.step, b[1], S0(b[1])] : null;
  }
  place(q) {
    const v = this.g.village, L = this.J.land; if (q[3] === 'ropecamp') { const x = ROPE.x - .35, z = ROPE.z - 2.3, [a, b] = L.trail[4][122]; return { x, z, yaw: Math.atan2(a - x, b - z), t: 1e6, camp: q[3] }; }
    const s = v.spots[q[3]].seats[q[4]]; return { x: s.x, z: s.z, yaw: s.yaw, h: s.h, seat: 1, camp: q[3] };
  }
  // Puts people at their fires and lets them go again, never while you are looking.
  set(now) {
    const J = this.J, F = this.F, w = J.w, far = q => now || Math.hypot(q.x - w.x, q.z - w.z) > 46, taken = []; if (!this.trip || J.cave) return;
    const want = MATES.map(id => { const q = this.due(id); if (q) taken.push(q[3]); return q; });
    MATES.forEach((id, i) => {
      const h = F.held[id], p = F.all[id]; let q = want[i]; if (!q) { q = h && h.i < 0 && this.trip.nights === h.night ? h.q : this.visit(id, taken); if (q) taken.push(q[3]); }
      const key = q ? q[3] : ''; if (h ? h.camp === key : !key) { if (h && q) { h.i = q[1]; h.q = q; } return; } if (p && p.mate) return;
      const at = q && this.place(q), seen = p && (p.w || p.p) && F.spot(id); if (!now && (J.sat && J.sat.mate === id || J.chat && J.chat.id === id || at && !far(at) || seen && p.g.visible && !far(seen))) return;
      if (!q) { delete F.held[id]; const n = F.usual(id); F.settle(id, n); return; }
      F.held[id] = { camp: q[3], i: q[1], q, night: this.trip.nights }; F.settle(id, [at]); this.seen[id] = 0;
    });
  }
  // Who sits with you at this fire?
  at(camp) { return MATES.find(id => { const h = this.F.held[id]; return h && h.camp === camp && this.F.all[id] && camp !== 'ropecamp'; }); }
  seat(camp) { const id = this.at(camp); return id ? this.F.held[id].q[4] : -1; }
  // The evening they are waiting to have with you: which one, and its words.
  now(id) {
    const h = this.F.held[id], b = bond(this.trip, id), n = b ? b.n : 0; if (!h || h.i < 0 || h.i < n) return null; const i = n || id === 'kaja' ? h.i : 0; return { i, to: h.i + 1, S: W[id][i], cool: !!b && b.d < 0 };
  }
  // Where to look from when two of you sit at one fire: side on, or over your shoulder on a tall screen, with nothing in the way. Gives an angle around the fire and a distance.
  frame(p, id, f) {
    const g = this.g, m = this.F.all[id].p, me = Math.atan2(p.x - f.x, p.z - f.z), him = Math.atan2(m.x - f.x, m.z - f.z), tall = g.W / g.H < .8, k = 1 - this.left; if (tall) return this.clear(f, [me], Array.from({ length: 24 }, (_, i) => i * Math.PI / 12), 8.2, this.g.village.spots[this.F.held[id].camp], 0, b => { const u = 2 * Math.sin(me - b), v = 2 * Math.sin(him - b); return Math.max(0, Math.abs(u) - 1.2) * 9 + Math.max(0, Math.abs(v) - 1.2) * 9 + Math.max(0, .9 - Math.abs(u - v)) * 5 + Math.max(0, Math.cos(him - b)) * .5; });
    let mid = Math.atan2(Math.sin(me) + Math.sin(him), Math.cos(me) + Math.cos(him)); if (Math.abs(Math.sin((me - him) / 2)) > .97) mid = me + 1.57; return this.clear(f, [mid, mid + Math.PI], [0, .3, -.3, .6, -.6], clamp(2.75 / (k * .424 * g.W / g.H), 5.6, 9), this.g.village.spots[this.F.held[id].camp]);
  }
  // How much of the picture the menu covers on the left.
  get left() { const g = this.g; return g.W / g.H < .8 ? 0 : clamp(430 / g.W, 0, .52); }
  clear(f, base, off, d, S, best0 = 0, cost = null) {
    const w = this.J.w, y = this.J.land.at(f.x, f.z), grid = this.g.world.grid; let best = null; base.forEach((a, n) => { for (const o of off) {
      const b = a + o, sx = Math.sin(b), sz = Math.cos(b), x = f.x + sx * d, z = f.z + sz * d; let c = (cost ? cost(b) : Math.abs(Math.abs(o) - best0) * .5 + n * .1) + Math.max(0, w.ground(x, z) - y - .7) * 3 + Math.max(0, y - 2.5 - w.ground(x, z)) * .3; const hit = (X, Z, r) => { const t = clamp((X - f.x) * sx + (Z - f.z) * sz, 1.5, d + .8); if (Math.hypot(f.x + sx * t - X, f.z + sz * t - Z) < r) c += 4; };
      for (let s = 3; s < d + .9; s += .45) if (!w.free(f.x + sx * s, f.z + sz * s)) c += 1.4; for (const q of S && S.rocks || []) hit(q.x, q.z, q.r + .4); for (const q of [S && S.flag, S && S.strip]) if (q) hit(q.x, q.z, .8); for (const q of [...(S && S.tents || []), ...(S && S.stall ? [S.stall] : [])]) hit(q.x, q.z, 2.1); for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (const q of grid.get((Math.floor(x / 32) + i) + ',' + (Math.floor(z / 32) + j)) || []) hit(q.x, q.z, 1.5 * (q.s || 1)); if (!best || c < best.c) best = { c, a: b, d }; } }); return best;
  }
  // What they call out when you sit down.
  hail(id) { const q = this.now(id), P = PEOPLE[id]; if (!q) return !this.trip.met.includes(id) ? P.first[0] : P.again[(this.trip.nights + id.length) % P.again.length]; return q.cool && q.S.cool && q.S.cool.hail || q.S.hail; }
  // ---------- every moment
  update(dt) {
    const J = this.J, g = this.g, w = J.w, t = this.trip; if ((this.tick -= dt) < 0) { this.tick = .5; this.set(); }
    w.lilt = kept(t, 'ivar', 'tune') ? 1.6 : 1; if (g.mode() !== 'walk' || J.busy || J.sat || J.chat) return;
    if (w.lilt > 1 && !t.told.includes('lilt') && w.st < 45 && w.v > .5 && w.v < 3 && !J.talking) { t.told.push('lilt'); g.tell(W.lilt, { story: true, s: 5 }); }
    for (const id of MATES) { const h = this.F.held[id], p = this.F.all[id]; if (!h || !p || !p.p) continue; const d = Math.hypot(p.p.x - w.x, p.p.z - w.z); if (h.i >= 0 && h.camp !== 'ropecamp' && d < 120 && this.kindle(h.camp)) J.keep(); if (!p.g.visible || this.seen[id] || J.talking || J.bow || h.i < 0) continue; const q = this.now(id); if (q && d < 34 && d > 5) this.spot(id, p, q); }
    this.foe(dt);
  }
  // They have lit the fire themselves.
  kindle(camp) { const t = this.trip, J = this.J; if (!HIDDEN.some(q => q.id === camp) || t.lit.includes(camp)) return false; t.lit.push(camp); J.trial.embers.set(t); return true; }
  // A few moments of film: somebody is sitting there already.
  spot(id, p, q) {
    const J = this.J, g = this.g, h = this.F.held[id], S = g.village.spots[h.camp]; this.seen[id] = 1; if (!q.S.near) return; const m = p.p, f = S ? { x: S.x, z: S.z } : { x: m.x + Math.sin(p.yaw) * 1.6, z: m.z + Math.cos(p.yaw) * 1.6 }, him = Math.atan2(m.x - f.x, m.z - f.z), tall = g.W / g.H < .8, B = this.clear(f, [him + Math.PI], [.8, -.8, 1.05, -1.05, .6, -.6, 1.4, -1.4, 1.8, -1.8], tall ? 5 : 4.4, S, .85), y0 = J.w.ground(f.x, f.z);
    J.glance(V(m.x, m.y + .8, m.z), 4.2, { cut: (t, eye) => { const a = B.a + (g.calm ? 0 : (t - 2) * .03), d = B.d + 1.1 - (g.calm ? .5 : t * .16), x = f.x + Math.sin(a) * d, z = f.z + Math.cos(a) * d; eye.p.set(x, Math.max(y0 + 1.15, J.w.ground(x, z) + .6), z); eye.t.set((m.x * 1.6 + f.x) / 2.6, y0 + (tall ? .35 : .62) + (p.w ? .45 : 0), (m.z * 1.6 + f.z) / 2.6); eye.fov = tall ? 52 : 40; } }); g.tell(q.S.near, { story: true, s: 6.5 });
  }
  // Somebody who is against you makes a noise at the wrong moment. Once a day, and never twice in a row.
  foe(dt) {
    const J = this.J, g = this.g, t = this.trip, b = bond(t, 'gro'), B = J.beast; if (!b || mood(b) !== 'rival' || !J.bow || !B || B.d < 10 || B.d > 60 || this.spite === t.nights + t.step * 100 + 1) { this.wait = 0; return; } if ((this.wait = (this.wait || 0) + dt) < 2.2) return; this.wait = 0; const last = this.spite; this.spite = t.nights + t.step * 100 + 1; if (last && (t.nights + t.step) % 2) return;
    const i = (t.nights + t.step) % 4 < 2 ? 0 : 1; g.snd.out(i ? 'clank' : 'shot', .8, .6); if (i) g.snd.out('clank', .7, .5); J.bang(); g.tell(W.spite[i], { story: true, s: 6 });
  }
  // Does somebody on the ridge have a rifle and a good opinion of you?
  get helper() { const b = bond(this.trip, 'gro'); return !!b && b.n > 1 && mood(b) === 'friend' && !b.f.includes('shot'); }
  helped() { this.b('gro').f.push('shot'); this.g.tell(W.wolves, { story: true, s: 5 }); }
  // ---------- talking. K: the talk screens. Says whether this meeting has its own words.
  talk(K, id) {
    const q = this.now(id); if (!q) return false; const J = this.J, g = this.g, t = this.trip, P = PEOPLE[id], b = this.b(id), S = q.S, C = q.cool && S.cool || {}, bag = t.bag, was = mood(b), L = [], fx = [], paid = b.g === q.to; // whatever changes hands does so once, even if you leave in the middle
    $('talkname').textContent = P.name; $('talkjob').textContent = P.job; if (!t.met.includes(id)) { L.push(...P.first); t.met.push(id); } else if (!J.sat) L.push(C.hail || S.hail);
    const bet = id === 'kaja' && (q.i === 1 ? 'bet' : q.i === 2 ? 'bet2' : ''), on = bet && b.f.includes(bet);
    if (on) { const won = t.nights - b.at < 2; L.push(...(won ? S.win : S.lose)); if (S.none && !paid) { if (won) { give(bag, { meat: 1 }); fx.push(P.name + ' gives you ' + words({ meat: 1 }) + '.'); } else { const f = FOOD.find(([k, n]) => (bag[k] || 0) >= n); if (f) { take(bag, { [f[0]]: f[1] }); fx.push('You hand over ' + words({ [f[0]]: f[1] }) + '.'); } else L.push(S.none); } } if (q.i === 2) L.push(...(C.lines || S.lines).slice(-1)); }
    else { if (q.i === 2 && id === 'gro' && b.f.includes('shot')) L.push(S.shot); if (C.dare && b.f.includes('dare')) L.push(C.dare); L.push(...(C.lines || S.lines)); }
    const text = L.map(s => s === '$end' ? W.end[b.e || 'open'] : s), gift = q.cool && 'gift' in C ? C.gift : S.gift, thing = q.cool && 'give' in C ? C.give : S.give; if (gift && !paid) { give(bag, gift); fx.push(P.name + ' gives you ' + words(gift) + '.'); } if (thing && !b.f.includes(thing)) { b.f.push(thing); fx.push(W.things[thing] + '.'); }
    const say = S.say.filter(s => (!s.cool || q.cool) && (!s.warm || !q.cool) && (!s.need || has(bag, s.need)));
    const finish = s => {
      b.d = clamp(b.d + s.d, -9, 9); b.n = q.to; b.at = t.nights; if (s.f && !b.f.includes(s.f)) b.f.push(s.f); if (s.e) b.e = s.e; if (s.need) take(bag, s.need); if (s.give) give(bag, s.give); g.snd.fx(s.need ? 'pick' : 'tap'); J.keep();
      K.lines(s.a, () => { const now = mood(b), news = []; if (s.give) news.push(P.name + ' gives you ' + words(s.give) + '.'); if (s.f && W.things[s.f]) news.push(W.things[s.f] + '.'); if (now !== was) { if (was === 'rival' || was === 'sore') { if (b.d >= 0) news.push(P.name + ' ' + W.now.mended); } else if (now === 'friend' || now === 'rival') news.push(P.name + ' ' + W.now[now]); if (was === 'sore' && now === 'rival') news.push(P.name + ' ' + W.now.rival); }
        if (now === 'friend' && was !== 'friend') g.snd.sting('win'); if (!news.length) { K.menu(true); return; } K.id = null; K.say(news.join(' ')); K.id = id; K.saying = 0; K.buttons([['Continue', () => K.menu(true), true]]); });
    };
    const ask = () => K.buttons(say.map(s => [s.free && !on ? s.free : s.t, () => finish(s), true]));
    const shown = () => { if (fx.length) { b.g = q.to; J.keep(); g.snd.fx('pick'); K.id = null; K.say(fx.join(' ')); K.id = id; K.saying = 0; } ask(); };
    K.lines(text, shown, !fx.length); return true;
  }
  // Somebody else has heard the song.
  hum(id) { const t = this.trip, b = bond(t, 'ivar'), L = W.hum[id]; if (!b || b.n < 2 || !L || t.told.includes('hum-' + id)) return null; t.told.push('hum-' + id); return L[b.d < 0 ? 1 : 0]; }
  // The morning after: they were up first.
  left0(id) { const b = bond(this.trip, id); return W.gone[id][b && b.n && b.d < 0 ? 1 : 0]; }
  hide() { for (const id of MATES) if (this.F.held[id]) { delete this.F.held[id]; this.F.settle(id, this.F.usual(id)); } this.seen = {}; }
}
// For the list of people you know.
export function tag(t, id) { const b = bond(t, id), m = mood(b); if (!m) return null; const got = Object.keys(W.things).filter(k => b.f.includes(k) && ({ tune: 'ivar', wax: 'kaja', quiet: 'gro' })[k] === id); return { m, text: W.tag[m], more: got.map(k => W.things[k] + '.').join(' ') }; }
