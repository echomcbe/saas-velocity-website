// Watches over camps, bases and villages at night. It plans nothing and sends nobody: js/creatures decides who grows bold after dark and walks over.
// Here: how likely that is (risk), how many nights in a row you have slept in one village (nightsIn), the warning when somebody really comes, what your defences do, what breaks, and what you find afterwards.
//   risk(pos) -> {level 0..1, why [{text, good}]} for the coming night     nightsIn(village id)     now {attackers, left, total, place, kind}     mend(base, amount)
// Events: raid:warn {place, kind, who}, raid:start {place, kind}, raid:end {won, place, kind, reward, broken}; base:raid {level}, base:safe
import * as THREE from 'three';
import { clamp } from '../util.js';
import { WALLS } from './rules.js';

const v = new THREE.Vector3(), w2 = new THREE.Vector3(), flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), DUSK = 21, FIRST = new Set(['palisade', 'palisadegate', 'fence', 'fencegate', 'lowwall', 'hedge', 'thorns', 'door', 'gate', 'field', 'planter', 'trellis', 'storage', 'larder', 'chest', 'trough', 'fishrack', 'beehive', 'scarecrow', 'launcher', 'ringbell', 'coldbox', 'crate', 'barrel', 'sacks', 'kitchen']), SMELL = new Set(['storage', 'larder', 'field', 'fishrack', 'beehive', 'sacks', 'trough']), ARMOUR = { stone: 1.6, living: 1.15, timber: 1, canvas: .8 };
export class Raids {
  constructor(B) { this.B = B; this.g = B.g; this.now = null; this.place = null; this.row = 0; this.night = null; this.wins = 0; this.cool = new Map(); this.bags = []; this.t = 0; this.memo = { t: -9 }; }
  init() { const on = (n, f) => this.offs.push(this.g.bus.on(n, f)); this.offs = []; on('raiders:come', (e) => this.come(e)); on('raiders:noticed', (e) => this.warn(this.of(e), true)); on('raiders:attack', (e) => this.start(this.of(e))); on('raiders:hit', (e) => this.hit(e)); on('raiders:gone', (e) => this.gone(e)); on('sleep', (e) => { const h = this.g.world.hour ?? 12; if ((e?.hours || 0) >= 3.5 && (h < 12 || h > 20)) this.slept(e.village || null); }); }
  get on() { return !!this.now?.hot; } get active() { return this.on; } get current() { return this.now; } get state() { return this.now; }

  // ---------- nights in one place
  village(p) { return this.g.creatures?.villageAt?.(p)?.id || null; }
  count(id) { if (id && id === this.place) this.row++; else { this.place = id; this.row = id ? 1 : 0; } }
  slept(id) { const n = Math.floor((this.B.hours() - DUSK) / 24); if (this.night === n && id === this.place) return; this.night = n; this.count(id); }
  nightsIn(id) { return id && id === this.place ? this.row : 0; }
  dusk() { const n = Math.floor((this.B.hours() - DUSK) / 24); if (this.night === null) { this.night = n; return; } if (n > this.night) { this.night = n; this.count(this.village(this.g.player.pos)); } }

  // ---------- how safe is it here tonight
  risk(pos = this.g.player.pos) {
    const g = this.g, m = this.memo; if (g.time - m.t < 1.2 && m.p && flat(m.p, pos) < 2) return m.r; const why = [], W = g.creatures, w = g.world, hour = w.hour ?? 12, vil = this.village(pos); let level = 0; const say = (text, good) => why.push({ text, good: !!good }), done = (l) => { m.t = g.time; m.p = { x: pos.x, z: pos.z }; return (m.r = { level: clamp(l, 0, 1), why }); };
    if (vil) { const n = this.nightsIn(vil), late = hour > DUSK || hour < 6 ? n : n + 1; if (late < 3) { say('The village keeps watch for you.', true); if (late === 2) say('One more night here is fine. After that the wild ones notice you.'); return done(0); } say(`This is night ${late} here in a row. Wild rings have noticed.`); say('One night somewhere else and they forget about it.', true); level = .22 + .1 * (late - 3); }
    let near = null, h = 0; const old = w.hour; if (W?.around) { try { if (hour > 6 && hour < 21) w.hour = 22; const L = W.around(pos, 130); near = L[0] || null; h = near ? near.hostility : (W.hostility?.(pos) || 0) * .5; } finally { w.hour = old; } } else { const r = w.regionAt?.(pos.x, pos.z); h = .3 + clamp((r?.level || 10) / 120, 0, .3); }
    const base = this.B.near(pos, 14), camp = g.survival?.camps, inCamp = camp?.pos && flat(camp.pos, pos) < 12, guard = base ? base.guard : inCamp ? clamp(+camp.safety || 0, 0, 1) : 0; level = Math.max(level, clamp((h - .2) / .6, 0, 1)); if (near) { const n = near.leader?.name || near.leader?.data?.name || 'A wild ring'; say(near.hostility > .45 ? `${n} lives ${Math.round(near.distance / 10) * 10 || 10} m from here and gets bold after dark.` : `${n} lives nearby, but seldom comes close.`, near.hostility < .3); } else if (!vil) say('Nobody dangerous lives close by.', true);
    if (base) { if (base.light > .45) say('Your lights keep many of them away.', true); else say('It is dark here at night. Lamps and fires help.'); if (guard > .35) say('Fences, bells and guards make them think twice.', true); else say('Nothing stops them at the edge. A palisade, a bell or a guard would.'); if (base.food > .7 && guard < .5) say('They can smell the food in your storage.'); if (this.broken(base).length) say('Some parts are broken. Mend them.'); } else if (!vil && !inCamp) say('You would sleep in the open here.'); if (/storm|thunder/i.test(w.weather || '')) say('Storms make them restless.');
    return done(level * (1 - guard * .65) * (base || inCamp ? 1 : 1.15));
  }

  // ---------- somebody is really coming
  of(e) { return this.now && this.now.raid === e?.raid ? this.now : null; }
  come(e) { const r = e?.raid; if (!r || (this.now && this.now.raid !== r && !this.now.done)) return; const base = e.kind === 'base' ? this.B.bases.find((b) => b === r.base || b.id === r.base?.id || b === r.ref) || this.B.near(r.place.pos, 30) : null; this.now = { raid: r, kind: e.kind, base, place: e.kind === 'base' ? base?.name || 'Your base' : e.kind === 'camp' ? 'camp' : this.village(r.place.pos) || 'village', total: r.size || e.count || 1, who: e.leader, attackers: r.members, hits: 0, broke: 0, warned: false, hot: false, t: 0, get left() { let n = 0; for (const c of this.attackers) if (c.alive && !c.quit) n++; return n; } }; }
  /** How far away your people hear them. */
  ears(n) { const S = n.base?.stats; return S ? 24 + (S.kinds?.ringbell ? 22 : 0) + (S.kinds?.watchtower ? 26 : 0) + (n.base.crewGuard ? 24 : 0) : n.kind === 'camp' ? 16 + (this.g.survival?.camps?.bells ? 16 : 0) : 34; }
  warn(n, heard) {
    if (!n || n.warned || n.done) return; n.warned = true; const g = this.g, d = n.who; g.bus.emit('raid:warn', { place: n.place, kind: n.kind, who: d?.id, creature: d, count: n.total }); g.audio?.play?.('raid_warn', { pos: d?.pos }); void heard;
    if (n.base) { const bell = n.base.parts.find((p) => p.p === 'ringbell' && !(p.h <= 0)); if (bell && n.base.crewGuard) setTimeout(() => this.now === n && this.ring(n.base, bell, true), 900); }
  }
  start(n) { if (!n || n.hot || n.done) return; this.warn(n); n.hot = true; this.g.bus.emit('raid:start', { place: n.place, kind: n.kind, count: n.total }); if (n.base) this.g.bus.emit('base:raid', { level: n.raid.level, base: n.base.id }); this.g.audio?.play?.('raid_horn'); }

  // ---------- what they go for, what breaks
  target(pos, ref) {
    const b = this.B.bases.find((q) => q === ref || q === ref?.ref || q.id === ref?.id) || this.B.near(pos, 60); if (!b) return null; const x = b.solid.lx(pos.x, pos.z), z = b.solid.lz(pos.x, pos.z); let best = null, bs = 1e9; for (const p of b.parts) { if (!FIRST.has(p.p) || p.y > 1.6 || p.h <= 0) continue; const s = Math.hypot(p.x - x, p.z - z) - (SMELL.has(p.p) ? 9 : 0) + (p.p === 'thorns' ? 5 : 0) + ((p.h ?? 1) - 1) * 3; if (s < bs) { bs = s; best = p; } } if (!best) return null;
    const dx = best.x - x, dz = best.z - z, L = Math.hypot(dx, dz); if (L > 2) { const y = Math.max(best.y, b.ground(x, z)) + .7, hit = b.solid.ray(x, y, z, dx / L, (best.y + .7 - y) / L, dz / L, L - 1), q = hit?.part && b.part(hit.part); if (q && !(q.h <= 0) && (WALLS.has(q.p) || FIRST.has(q.p))) best = q; } const at = b.world(best); return { pos: { x: at.x, y: at.y, z: at.z }, part: best, base: b };
  }
  hit(e) {
    const n = this.of(e); if (!n) return; this.start(n); n.hits++; const g = this.g; if (e.steal) { const b = n.base; if (b) { const k = Object.keys(b.stock).find((q) => this.B.edible(q)); if (k) this.B.crew.take(b, k, 1); } return; } const t = e.part?.part ? e.part : e.part?.p ? { part: e.part } : null, b = t?.base || n.base, p = t?.part; if (!b || !p || !b.parts.includes(p)) return; this.hurt(b, p, (e.power || 10) * (1 - Math.min(.35, b.guard * .35)), e.creature, n);
    void g;
  }
  hurt(b, p, power, by, n) { const e = this.B.book.get(p.p), was = p.h ?? 1; if (was <= 0) return; p.h = Math.max(0, was - power / ((e.hp || 80) * (ARMOUR[p.s] || 1))); p.h = Math.round(p.h * 100) / 100; const at = b.world(p); v.set(at.x, at.y + Math.min(1.2, e.size[2] / 2), at.z); this.g.fx?.simple?.('dust', v, { n: 7, size: 1 }); this.g.audio?.play?.(p.s === 'stone' ? 'rock_break' : 'knock', { pos: v, gain: .8 }); if (p.p === 'thorns' && by?.alive) this.g.combat?.damage?.(by, { amount: 8 + (by.maxHp || 100) * .04, cls: 'leaf', kind: 'trap', from: { pos: v.clone() } }); if (p.h <= 0) { if (n) n.broke++; this.g.fx?.simple?.('chop', v, {}); this.g.audio?.play?.('break', { pos: v }); if (p.d?.c) p.d = { c: p.d.c, g: 0, t: 0 }; b.touch(); } }
  broken(b) { return b.parts.filter((p) => p.h !== undefined && p.h < 1); }
  /** amount 1 = one whole part. */
  mend(b, amount) { for (const p of b.parts) { if (p.h === undefined || p.h >= 1) continue; const was = p.h; p.h = Math.min(1, p.h + amount); if (was <= 0 && p.h > 0) b.touch(); if (p.h >= 1) delete p.h; return true; } return false; }
  mendCost(b, L = this.broken(b)) { const c = {}; for (const p of L) if (p.h <= 0) for (const [k, n] of Object.entries(this.B.book.cost(p.p))) c[k] = (c[k] || 0) + n / 2; for (const k in c) c[k] = Math.ceil(c[k]); return c; }
  mendAll(b, L = this.broken(b)) { if (!L.length) return false; if (!this.B.stock.pay(this.mendCost(b, L))) return false; for (const p of L) delete p.h; b.touch(); b.pop(L, .04); const at = b.world(L[0]); this.g.audio?.play?.('hammer', { pos: at }); this.g.player.play?.('build'); return true; }

  // ---------- defences
  ring(b, p, alone) { const g = this.g, at = b.world(p), m = b.view?.mover(p.id, 'bell'); if (m) { m.ring = 1; m.t = 0; } g.audio?.play?.('raid_bell', { pos: at }); g.fx?.shockwave?.({ x: at.x, y: at.y + .3, z: at.z }, { cls: 'light', radius: 9, soft: true, mark: false }); if (!alone) g.player.act?.('place'); if (this.ready('bell' + p.id, 16)) { const n = this.now; if (n?.raid?.scare && !n.done && flat(n.raid.place.pos, at) < 90) n.raid.scare(alone ? .12 : .2); } }
  ready(k, s) { const t = this.cool.get(k) ?? -99; if (this.g.time - t < s) return false; this.cool.set(k, this.g.time); return true; }
  foe(b, p, far) { const at = b.world(p); let best = null, bd = far; const n = this.now; for (const c of n?.attackers || []) { if (!c.alive || c.quit) continue; const d = flat(c.pos, at); if (d > 6 && d < bd) { bd = d; best = c; } } return best; }
  /** A sandbag in a high arc. By hand every 3 seconds, or by a guard creature that lends its strength. */
  fire(b, p, hand) {
    if (!this.ready('bag' + p.id, hand ? 3 : 6.5)) return false; const at = b.world(p), c = this.foe(b, p, 55), g = this.g, from = new THREE.Vector3(at.x, at.y + 2.7, at.z), to = new THREE.Vector3(); if (c) to.copy(c.pos).addScaledVector(c.vel || w2.set(0, 0, 0), .9); else { const y = hand ? Math.atan2(-Math.sin(g.player.camYaw ?? 0), -Math.cos(g.player.camYaw ?? 0)) : at.yaw; to.set(at.x + Math.sin(y) * 24, 0, at.z + Math.cos(y) * 24); to.y = g.world.heightAt(to.x, to.z); }
    const t = b.view?.mover(p.id, 'turret'), a = b.view?.mover(p.id, 'arm'), yaw = Math.atan2(to.x - at.x, to.z - at.z) - b.yaw; for (const m of [t, a]) if (m) { m.aim = yaw; m.kick = m.type === 'arm' ? 1 : 0; m.drive ||= (q, dt) => { let d = q.aim - (q.now ?? q.yaw); d = Math.atan2(Math.sin(d), Math.cos(d)); q.now = (q.now ?? q.yaw) + d * Math.min(1, dt * 9); q.kick = Math.max(0, (q.kick || 0) - dt * .9); q.g.rotation.y = q.now; if (q.type === 'arm') { const k = q.kick; q.inner.rotation.x = k > .7 ? (1 - k) / .3 * 1.9 : k / .7 * 1.9; } }; }
    g.audio?.play?.('hammer', { pos: at, rate: .7 }); this.bag ||= new THREE.Mesh(new THREE.SphereGeometry(.28, 10, 8).scale(1, .8, 1.15), new THREE.MeshStandardMaterial({ color: '#b99a6b', roughness: 1 })); const m = this.bag.clone(); m.position.copy(from); g.scene.add(m); this.bags.push({ m, from, to, t: 0, T: .75 + from.distanceTo(to) * .022, lv: 5 + (this.now?.raid.level || 5), b }); return true;
  }
  fly(dt) { for (let i = this.bags.length - 1; i >= 0; i--) { const q = this.bags[i]; q.t += dt / q.T; const k = Math.min(1, q.t); q.m.position.lerpVectors(q.from, q.to, k); q.m.position.y += Math.sin(k * Math.PI) * (3 + q.from.distanceTo(q.to) * .22); q.m.rotation.x += dt * 5; if (k < 1) continue; q.m.removeFromParent(); this.bags.splice(i, 1); const g = this.g; g.fx?.shockwave?.(q.to, { cls: 'earth', radius: 3.2, soft: true }); g.fx?.simple?.('dust', q.to, { n: 18, size: 2.2 }); g.audio?.play?.('slam', { pos: q.to }); for (const c of this.now?.attackers || []) if (c.alive && flat(c.pos, q.to) < 3.2 + (c.radius || .6)) { g.combat?.damage?.(c, { amount: 14 + q.lv * 2.2, cls: 'earth', kind: 'slam', knock: 5, from: { pos: q.from } }); this.now.raid.scare?.(.08); } } }
  stand(n) { // twice a second while they are there
    const b = n.base; if (!b) return; for (const p of b.parts) { if (p.h <= 0) continue; if (p.p === 'thorns') { const at = b.world(p); for (const c of n.attackers) if (c.alive && flat(c.pos, at) < 1.7 + (c.radius || .5) && this.ready('th' + (c.uid || c.id) + p.id, 1.6)) { this.g.combat?.damage?.(c, { amount: 4 + (c.maxHp || 100) * .025, cls: 'leaf', kind: 'trap', from: { pos: v.set(at.x, at.y, at.z).clone() } }); n.raid.scare?.(.03); } } else if (p.p === 'launcher' && b.crewGuard && n.hot) { if (this.foe(b, p, 48)) this.fire(b, p, false); } }
  }

  // ---------- afterwards
  gone(e) {
    const n = this.of(e); if (!n || n.done) return; n.done = true; this.now = null; if (!n.warned && !n.hits) return; const g = this.g, won = e.won !== false, reward = {}; if (won && n.hot && n.kind !== 'village') { const lv = n.raid.level || 5, L = n.who, food = L?.data?.food, k = 1 + Math.floor(lv / 14); reward.washer = 10 + lv * 2; if (n.kind === 'base') { reward.crystal = k; if (Math.random() < .5) reward[['feather', 'horn', 'hide', 'resin'][Math.floor(Math.random() * 4)]] = k; } if (food && g.data.items?.[food]) reward[food] = 1; for (const id in reward) this.B.stock.give(id, reward[id]); this.wins++; if (n.base) for (const r of this.B.crew.of(n.base.id)) { g.rings?.gainXp?.(r.uid, 12 + lv * 3); r.bond = clamp((r.bond || 0) + 1.5, 0, 100); } }
    const text = n.broke ? `${n.broke} part${n.broke > 1 ? 's are' : ' is'} broken. Mend ${n.broke > 1 ? 'them' : 'it'} in build mode, or give a creature the job Building.` : undefined; g.bus.emit('raid:end', { won, place: n.place, kind: n.kind, reward, broken: n.broke, text, creature: n.who }); if (n.base) g.bus.emit('base:safe', { won, base: n.base.id }); if (won) this.friend(n);
  }
  /** Sometimes the boldest one stands there next morning and simply wants to stay. */
  friend(n) { const c = n.who, g = this.g, R = g.rings; if (!n.base || !c?.id || !R?.add || c.data?.legendary || (R.owned || []).some((r) => r.id === c.id) || this.wins < 2 || Math.random() > .1) return; setTimeout(() => { R.add(c.id, { level: Math.max(1, (c.level || 5) - 2) }); g.ui?.toast?.(`${c.data?.name || c.name} liked your home so much that it left its ring at the door`, { id: c.id, kind: 'great' }); }, 6000); }
  test(level = 5) { const b = this.B.near(this.g.player.pos, 60) || this.B.bases[0]; return this.g.creatures?.raidParty?.({ kind: 'base', base: b, level }) || null; }
  update(dt) {
    this.fly(dt); if ((this.t -= dt) > 0) return; this.t = .5; this.dusk(); const n = this.now; if (!n) return; n.t += .5; if (n.raid.state === 'over' && !n.done) { this.gone({ raid: n.raid, won: true }); return; } if (!n.warned) { const c = n.who?.alive ? n.who : n.attackers.find((q) => q.alive); if (c && flat(c.pos, n.raid.place.pos) - (n.raid.place.radius || 5) < this.ears(n)) this.warn(n); } this.stand(n);
  }
  save() { return { place: this.place, row: this.row, night: this.night, wins: this.wins }; } load(s) { this.place = s.place || null; this.row = s.row || 0; this.night = s.night ?? null; this.wins = s.wins || 0; }
  dispose() { for (const o of this.offs || []) o?.(); for (const q of this.bags) q.m.removeFromParent(); this.bag?.geometry.dispose(); this.bag?.material.dispose(); }
}
