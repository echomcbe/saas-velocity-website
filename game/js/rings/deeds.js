// The nine small things that the mythical beings wait for (Kairoth: time, Vastaryn: space, Twelvane: the balance). None is marked, the book gives half a sentence, and each has a rule of its own that you find by trying.
// Same shape as the ways in relics.js, which takes them in. Words are in data/relics.json, models in designs/deeds.js.
//   patience  a drop that only falls while nobody looks          minute  a stopped clock that is right once a night       forget  an acorn that grows when nobody comes to see
//   mapped    a place that is only on the map                    leap    one step past the last step                      count   the stars, all of them, one whole night
//   table     all twelve classes fed on one day                  seasons four patches of ground, four times of one day    scales  nothing, put on a pair of scales
import * as THREE from 'three';
import { ISLES } from '../world/layout.js';
import { MINUTE } from './designs/deeds.js';

const { sin, cos, min, max, hypot, abs, floor, atan2, PI } = Math, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), T = V(), F = V(), DAY = 1;
const take = (S, s, o = {}) => ({ pos: s.pos, text: o.text || s.D.do, r: o.r, high: o.high, fn: o.fn || (() => S.find(s)) });
const outside = (S) => { const g = S.g, p = g.player.pos, w = g.world; return !w.inCave?.(p.x, p.y, p.z) && !w.places?.indoor?.cur; };
const drop = (m) => { if (!m) return; m.userData.release?.(); m.removeFromParent(); };
const calm = (S) => !S.g.ui?.current && S.g.player.controlled !== false;

export const DEEDS = {
  /** It hangs in the air. It sinks while you stand near it and look somewhere else; one look, and it climbs back. */
  patience: {
    top: 3.4, near: 17, secs: 36,
    show(S, s) { s.k = S.has(s.id) || S.state(s.id).fell ? 1 : 0; s.look = 0; s.plink = 0; if (s.k < 1) { s.bead = S.R.models.buildProp('hangdrop'); if (s.bead) S.g.scene.add(s.bead); } DEEDS.patience.hang(S, s, 0); },
    hide(S, s) { drop(s.bead); s.bead = null; },
    want: (S, s) => !!S.state(s.id).fell,
    hang(S, s, T0) { if (!s.bead) return; const e = s.k * s.k; s.bead.position.set(s.home.x, s.home.y + (DEEDS.patience.top - 0.1) * (1 - e) + (S.g.settings?.v?.reducedMotion ? 0 : 0.04 * sin(T0 * 0.8) * (1 - e)), s.home.z); s.bead.rotation.y = T0 * 0.25; },
    seen(S, s) { const c = S.g.camera; if (!c || !s.bead) return true; F.set(0, 0, -1).applyQuaternion(c.quaternion); T.copy(s.bead.position).sub(c.position); const a = hypot(F.x, F.z) || 1, b = hypot(T.x, T.z) || 1; return (F.x * T.x + F.z * T.z) / (a * b) > 0.55; },
    tick(S, s, dt, T0) {
      const H = DEEDS.patience, q = S.state(s.id); if (!s.bead || q.fell) return; const live = S.live(s), p = S.g.player.pos, d = hypot(s.home.x - p.x, s.home.z - p.z), look = H.seen(S, s);
      if (live && d < H.near && !look && !S.g.ui?.current) { s.k += dt / H.secs; const n = floor(s.k * 7); if (n > s.plink) { s.plink = n; S.sound('plop', { pos: s.bead.position, gain: 0.16 + 0.05 * n, rate: 1.5 + n * 0.1 }); } } else if (s.k > 0) { s.k = max(0, s.k - dt / (look ? 7 : 20)); s.plink = floor(s.k * 7); }
      H.hang(S, s, T0); if (live && look && d < 11) { s.look += dt; if (!q.told) { q.told = 1; S.toast(s.D.first, 'c-water'); } else if (s.look > 14 && !s.sulk) { s.sulk = 1; S.toast(s.D.watch, 'c-water'); } }
      if (s.k >= 1) { q.fell = 1; const at = s.home.clone(); drop(s.bead); s.bead = null; S.sound('plop', { pos: at, gain: 0.8, rate: 1.9 }); S.sound('find_get', { gain: 0.5 }); S.g.fx?.burst?.(at, { cls: 'water', size: 0.7, power: 0.4, ground: false }); S.toast(s.D.fell, 'c-water'); }
    },
    ask: (S, s) => s.O && take(S, s),
  },

  /** It stopped at thirteen minutes past four, and is right twice a day. By day everybody needs that minute. */
  minute: {
    width: 0.115, at: (S, h) => abs(S.hour - h) < DEEDS.minute.width,
    want: (S) => DEEDS.minute.at(S, MINUTE),
    raised(S, s) { S.sound('bell', { pos: s.home, gain: 0.32, rate: 1.7 }); S.toast(s.D.now, 'c-light'); },
    slow(S, s) { if (s.d < 16 && DEEDS.minute.at(S, MINUTE + 12)) { if (!s.noon) { s.noon = 1; S.sound('bell', { pos: s.home, gain: 0.25, rate: 1.7 }); S.toast(s.D.day, 'c-electric'); } } else s.noon = 0; },
    ask: (S, s) => (s.O ? take(S, s, { r: 3 }) : { pos: s.home, r: 2.6, text: 'Look at the clock', fn: () => S.toast(s.D.first, 'c-electric') }),
  },

  /** Put it into the ground and stay away. Whoever comes to look has to start again. */
  forget: {
    days: 5, shy: 46,
    ripe: (S, s) => { const q = S.state(s.id); return q.at !== undefined && S.now - q.at >= DEEDS.forget.days * DAY; },
    settle(S, s) { S.F.settle(s.p); const base = s.D0 || (s.D0 = s.D); s.grown = S.has(s.id) || DEEDS.forget.ripe(S, s); s.D = { ...base, prop: s.grown ? 'sapling' : 'hole' }; },
    want: (S, s) => !!s.grown,
    slow(S, s) {
      const q = S.state(s.id); if (q.at === undefined || s.grown && s.on) return; if (DEEDS.forget.ripe(S, s)) { if (s.on && !s.grown && s.d > 30) S.clear(s); return; }
      if (s.d > 75) q.left = 1; else if (q.left && s.d < DEEDS.forget.shy) { q.left = 0; q.at = +S.now.toFixed(3); q.n = (q.n || 0) + 1; S.sound('leaves', { pos: s.pos, gain: 0.3 }); S.toast(q.n > 1 ? s.D.again2 : s.D.again, 'c-leaf'); }
    },
    ask(S, s) { const q = S.state(s.id); if (s.O) return take(S, s); if (q.at !== undefined) return { pos: s.home, r: 1.9, text: 'Look into the hole', fn: () => S.toast(s.D.wait, 'c-leaf') }; return { pos: s.home, r: 1.9, text: s.D.put, fn: () => { S.g.player.act?.('pickup', { face: s.home }); S.sound('place_soft', { pos: s.home }); q.at = +S.now.toFixed(3); q.left = 0; S.toast(s.D.first, 'c-leaf'); } }; },
  },

  /** A stone map with one pin too many. Walk there and wait until the land agrees. */
  mapped: {
    step: 0.78, far: 118,
    lay(S, s) { if (!s.p) return; const q = S.F.place({ at: [s.p.x - DEEDS.mapped.far, s.p.z], a: 0, d: 0, style: 'flat' }, s.id + 'spot') || { x: s.p.x - DEEDS.mapped.far, z: s.p.z }; s.spot = V(q.x, 0, q.z); },
    show(S, s) { const q = s.spot; q.y = S.g.world.groundAt(q.x, S.g.world.heightAt(q.x, q.z) + 1, q.z) + 0.19 * s.D.s; s.m0 = 0; if (S.state(s.id).out) s.pos.copy(q); s.anim = {}; },
    want: (S, s) => !!S.state(s.id).out,
    slow(S, s) {
      const q = S.state(s.id), H = DEEDS.mapped; if (!q.read || q.out || !s.on) return; const p = S.g.player.pos, ax = s.spot.x - s.p.x, az = s.spot.z - s.p.z, L = hypot(ax, az), dx = p.x - s.p.x, dz = p.z - s.p.z, along = (dx * ax + dz * az) / L, side = abs(dx * az - dz * ax) / L, d = hypot(p.x - s.spot.x, p.z - s.spot.z), n = floor(along / H.step / 50);
      if (along < 4) { s.m0 = 0; s.lost = 0; } if (side < 14 && n > s.m0 && n < 3 && d > 9) { s.m0 = n; S.toast(['', 'Fifty steps.', 'A hundred steps.'][n], 'c-earth'); } if (side > 24 && along > 12 && s.m0 && !s.lost) { s.lost = 1; S.toast(s.D.lost, 'c-earth'); }
      if (d < 9 && !s.near) { s.near = 1; S.toast(s.D.there, 'c-magic'); } else if (d > 26) s.near = 0;
      if (d < 9 && S.still > 2.6 && calm(S)) { q.out = 1; s.pos.copy(s.spot); S.sound('blink_in', { pos: s.spot }); S.g.fx?.burst?.(s.spot.clone(), { cls: 'magic', size: 1.1, power: 0.6 }); S.toast(s.D.fell, 'c-magic'); }
    },
    ask: (S, s) => { if (s.O) { const p = S.g.player.pos; if (hypot(p.x - s.pos.x, p.z - s.pos.z) < 5) return take(S, s); } return { pos: s.home, r: 2.4, text: s.D.read, fn: async () => { await S.g.ui?.dialogue?.([{ who: '', text: s.D.first }]); S.state(s.id).read = 1; } }; },
  },

  /** Three stones lead to the edge of the highest island, and the fourth one hangs below it, in the empty air. You must jump, with nothing on your back. */
  leap: {
    out: 5.2, under: 8.5,
    settle(S, s) {
      const p = s.p, w = S.g.world, I = ISLES.find((q) => q.id === p.isle); if (!I) { S.F.settle(p); return; } const top = (x, z) => w.groundAt(x, I.y + 34, z), a0 = atan2(p.x - I.x, p.z - I.z); let best = null, bs = 1e9;
      for (let i = 0; i < 14; i++) { const a = a0 + (i % 2 ? 1 : -1) * ((i + 1) >> 1) * 0.075, ux = sin(a), uz = cos(a); let r = 0; for (let d = I.r * 0.45; d < I.r * 1.3; d += 1.2) { const y = top(I.x + ux * d, I.z + uz * d); if (y > I.y - 26 && !S.F.wet(I.x + ux * d, I.z + uz * d, y)) r = d; } if (!r) continue; const y1 = top(I.x + ux * (r - 1.8), I.z + uz * (r - 1.8)), y2 = top(I.x + ux * (r - 4.5), I.z + uz * (r - 4.5)), y3 = top(I.x + ux * (r + 6), I.z + uz * (r + 6)), k = abs(y1 - y2) * 2 + (y3 > y1 - 30 ? 40 : 0) + i * 0.12; if (k < bs) { bs = k; best = [a, r, y1]; } }
      p.done = true; if (!best) { p.y = top(p.x, p.z); return; } const [a, r, y] = best; p.x = I.x + sin(a) * (r - 1.9); p.z = I.z + cos(a) * (r - 1.9); p.y = y; p.yaw = a;
    },
    show(S, s) { const q = s.p, H = DEEDS.leap; s.edge = V(q.x - sin(q.yaw) * 1.4, q.y, q.z - cos(q.yaw) * 1.4); s.pos.set(q.x + sin(q.yaw) * (1.9 + H.out), q.y - H.under, q.z + cos(q.yaw) * (1.9 + H.out)); s.anim = {}; },
    ask: (S, s) => s.O && !s.hold && { pos: s.home, r: 2.2, text: s.D.do, fn: () => { S.g.player.lookAt?.(s.pos, 3); S.toast(s.D.first, 'c-sky'); } },
    tick(S, s, dt) {
      if (!s.O || s.hold) return; if (!S.g.settings?.v?.reducedMotion) s.O.rotation.y += dt * 0.35; const P = S.g.player, d = hypot(P.pos.x - s.pos.x, P.pos.z - s.pos.z), y = P.pos.y + 1 - s.pos.y; if (d > 4.4 || abs(y) > 3.4 || !S.live(s)) return;
      if (P.mode === 'human' && P.state === 'air') DEEDS.leap.caught(S, s); else if (!(s.shy > S.g.time)) { s.shy = S.g.time + 9; S.toast(s.D.wings, 'c-sky'); }
    },
    async caught(S, s) {
      s.hold = true; const g = S.g, P = g.player; try { S.sound('blink_out', { pos: s.pos }); g.ui?.fade?.(true, 0.18); await S.tween(0.24, () => {}); P.vel?.set?.(0, 0, 0); await P.teleport(s.edge.clone(), s.p.yaw + PI); P.vel?.set?.(0, 0, 0); S.sound('blink_in', { pos: s.edge }); g.ui?.fade?.(false, 0.5); await S.tween(0.6, () => {}); await S.find(s, { hand: true }); } finally { s.hold = false; g.ui?.fade?.(false, 0.3); }
    },
  },

  /** Lie awake under a clear sky and count them, all of them, without losing your place. */
  count: {
    placed: false, hours: 4, all: 710, marks: [40, 120, 230, 350, 470, 590, 680, 709, 710],
    slow(S, s) {
      const H = DEEDS.count, g = S.g, h = S.hour, night = h > 20.9 || h < 5, clear = (g.world.wx?.dark || 0) < 0.35; if (s.from === undefined) { if (S.still > 16 && (h > 20.9 || h < 0.9) && clear && g.player.mode === 'human' && calm(S) && outside(S)) { s.from = S.now; s.i = 0; S.toast(s.D.first, 'c-magic'); S.sound('lore', { gain: 0.3 }); } return; }
      const n = min(H.all, floor((S.now - s.from) * 24 / H.hours * H.all)); if (S.still <= 0 || !night || !clear) { s.from = undefined; if (n > 25) S.toast(!clear && S.still > 0 ? s.D.cloud : s.D.lost.replace('{n}', n), 'c-magic'); return; }
      while (s.i < H.marks.length && n >= H.marks[s.i]) { const m = H.marks[s.i++]; S.sound('plop', { gain: 0.16, rate: 1.6 + s.i * 0.06 }); S.toast(H.say(m), 'c-magic'); } if (n >= H.all && !s.done) { s.done = 1; S.tween(3.2, () => {}).then(() => { s.done = 0; s.from = undefined; S.find(s, { hand: true }); }); }
    },
    say: (n) => ({ 40: 'Thirty-eight. Thirty-nine. Forty.', 120: 'A hundred and twenty.', 230: 'Two hundred and thirty. That one you have not counted yet. Or have you?', 350: 'Three hundred and fifty. Half of them.', 470: 'Four hundred and seventy.', 590: 'Five hundred and ninety. Your lips move by themselves.', 680: 'Six hundred and eighty.', 709: 'Seven hundred and nine.', 710: 'Seven hundred and ten.' }[n] || `${n}.`),
    ask: () => null,
  },

  /** One of every class has eaten out of your hand, all on one day. */
  table: {
    placed: false,
    care(S, s, e) {
      if (e?.kind !== 'feed') return; const r = S.R.get(e.uid), cls = r && S.R.data(r)?.cls, C = S.g.data.classes; if (!cls || cls === 'myth' || !C?.[cls]) return; const q = S.state(s.id), day = S.g.world?.day || 1; if (q.full) return; if (q.day !== day) { q.day = day; q.set = []; } if (q.set.includes(cls)) return; q.set.push(cls); const n = q.set.length;
      if (n === 12) { q.full = 1; S.toast(s.D.all, 'c-light'); S.sound('find_get', { gain: 0.5 }); } else if (s.D.at_[n]) S.toast(s.D.at_[n], 'c-light');
    },
    slow(S, s) { if (S.state(s.id).full && S.still > 1.2 && calm(S)) S.find(s, { hand: true }); },
    ask: () => null,
  },

  /** Four patches of ground, one for every season. Touch each in its own hour, one after the other, in one day. */
  seasons: {
    of: [['spring', 5, 9, 'fairy'], ['summer', 11, 15, 'light'], ['autumn', 17, 20.6, 'fire'], ['winter', 22, 4, 'ice']],
    want: () => false,
    show(S, s) { s.bits = DEEDS.seasons.of.map(([name], i) => { const a = PI / 2 * i + 0.4, x = s.p.x + cos(a) * 1.55, z = s.p.z + sin(a) * 1.55, m = S.R.models.buildProp(name); if (!m) return null; m.position.set(x, S.floor(x, s.p.y, z), z); m.rotation.y = i * 1.3; S.g.scene.add(m); return m; }); },
    hide(S, s) { for (const m of s.bits || []) drop(m); s.bits = null; },
    ask(S, s) {
      const p = S.g.player.pos; let b = -1, bd = 1.5; (s.bits || []).forEach((m, i) => { const d = m ? hypot(m.position.x - p.x, m.position.z - p.z) : 9; if (d < bd) { bd = d; b = i; } }); if (b < 0) return null; const m = s.bits[b]; return { pos: m.position, r: 1.6, text: s.D.touch[b], fn: () => DEEDS.seasons.touch(S, s, b, m) };
    },
    touch(S, s, i, m) {
      const q = S.state(s.id), [, a, b, cls] = DEEDS.seasons.of[i], h = S.hour, ok = a < b ? h >= a && h < b : h >= a || h < b; S.g.player.act?.('pickup', { face: m.position }); if (q.n && S.now - q.t0 > DAY) { q.n = 0; if (i) { S.toast(s.D.whole, 'c-leaf'); return; } }
      const n = q.n || 0; if (i < n) { S.toast(s.D.was, 'c-' + cls); return; } if (i > n) { S.toast(s.D.turn[n], 'c-' + cls); return; } if (!ok) { S.toast(s.D.early[i], 'c-' + cls); return; }
      if (!n) q.t0 = +S.now.toFixed(3); q.n = n + 1; S.sound('find_get', { gain: 0.45 }); S.g.fx?.burst?.(T.copy(m.position).setY(m.position.y + 0.35).clone(), { cls, size: 0.8, power: 0.4, ground: false }); if (!S.g.settings?.v?.reducedMotion) S.tween(0.8, (t) => m.scale.setScalar(1 + 0.16 * sin(t * PI))); if (q.n < 4) S.toast(s.D.good[i], 'c-' + cls); else S.tween(1, () => {}).then(() => S.find(s, { hand: true }));
    },
  },

  /** The scales weigh whoever stands before them. Only nothing is heavy enough, and only from somebody who favours none of their three. */
  scales: {
    want: () => false,
    ask: (S, s) => !s.asking && { pos: s.G.position, r: 2.7, text: s.D.do, fn: () => DEEDS.scales.weigh(S, s) },
    /** why the bowls do not stay level, or '' */
    why(S, s) {
      const R = S.R, L = R.equipped.map((u) => R.get(u)).filter(Boolean), D = s.D; if (S.g.player.mode !== 'human' || R.worn || R.companion) return D.hands; if (L.length < 3) return D.three; const cls = new Set(L.map((r) => R.data(r)?.cls)); if (cls.size < 3) return D.same; L.sort((a, b) => a.bond - b.bond); const lo = L[0], hi = L[2];
      return hi.bond - lo.bond > 10 ? D.love.replaceAll('{a}', R.name(hi)).replaceAll('{b}', R.name(lo)) : lo.bond < 50 ? D.cold : '';
    },
    async weigh(S, s) {
      s.asking = true; try { await S.g.story?.scenes?.run?.(s.D.say); if (!(await S.choose(s.D.choose))) return; const why = DEEDS.scales.why(S, s); if (why) { S.sound('place_metal', { pos: s.home, gain: 0.5 }); await S.g.ui?.dialogue?.([{ who: '', text: why }]); return; } S.sound('ring_equip', { pos: s.home }); s.pos.copy(s.home); await S.find(s); } finally { s.asking = false; }
    },
  },
};
