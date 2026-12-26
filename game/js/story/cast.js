// The townsfolk: where everybody is at this hour, what they are doing there, and bringing them into the world near the player.
// `day` place 'indoors' = at home asleep, unless a quest needs them: then they stand at their usual spot.
// Order: the step of a running quest > `moves` (after something happened) > `day` (daily routine) > the usual spot.
// If the people system can build them (people.spawn) it does; otherwise they are built here from the shared human body.
import * as THREE from 'three';
import * as stubs from '../core/stubs.js';
import { check } from './when.js';

const NEAR = 78, FAR = 98, V = new THREE.Vector3(), MOODY = /\b(no|not|never|sorry|sad|gone|quiet)\b/i;
const ACT = { fish: { item: 'rod' }, sweep: {}, hammer: {}, stir: {}, sit: {}, sitground: {}, sleep: {}, read: {}, carry: {}, dig: {} }; void ACT;
const dang = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };

class Person { // simple walking townsfolk on the shared body
  constructor(g, id, data, H) { this.g = g; this.id = id; this.data = data; this.pos = new THREE.Vector3(); this.vel = new THREE.Vector3(); this.yaw = 0; this.want = 0; this.goal = null; this.height = data.look?.height || 1.75; this.radius = 0.35; this.alive = true; this.team = 'folk'; this.h = new H(g, { look: data.look || {} }); this.root = this.h.root; this.h.m.auto = true; g.scene.add(this.root); this.doing = null; this.look = null; }
  play(n, o) { return this.h.play(n, o); }
  do(n) { if (n === this.doing) return; if (this.doing) this.h.stop(this.doing); this.doing = n || null; if (n && !this.goal) this.h.play(n, { loop: true, hold: true }); }
  bonePos(n, v) { return this.h.bonePos ? this.h.bonePos(n, v) : v.set(this.pos.x, this.pos.y + this.height * 0.85, this.pos.z); }
  update(dt, near) {
    const w = this.g.world; if (this.goal) { const dx = this.goal.x - this.pos.x, dz = this.goal.z - this.pos.z, d = Math.hypot(dx, dz), sp = this.fast ? 3.4 : 1.35; if (d < 0.5) { this.goal = null; this.arrive?.(); if (this.doing) this.h.play(this.doing, { loop: true, hold: true }); } else { this.want = Math.atan2(dx, dz); this.pos.x += dx / d * Math.min(d, sp * dt); this.pos.z += dz / d * Math.min(d, sp * dt); w.collide?.(this.pos, 0.3); } }
    this.yaw += dang(this.yaw, this.want) * Math.min(1, dt * 6); const y = w.groundAt(this.pos.x, this.pos.y + 0.6, this.pos.z); this.pos.y += (y - this.pos.y) * Math.min(1, dt * 12); this.root.position.copy(this.pos); this.root.rotation.y = this.yaw; this.h.lookAt(this.look, 1); this.h.lod = near ? 0 : 1; this.h.update(dt);
  }
  dispose() { this.alive = false; this.h.dispose(); }
}

export class Cast {
  constructor(S) { this.S = S; this.g = S.g; this.live = new Map(); this.step = {}; this.t = 0; this.pending = new Set(); this.sent = null; this.v = new THREE.Vector3(); }
  async init() { this.real = this.g.people && !(this.g.people instanceof stubs.People) && typeof this.g.people.spawn === 'function'; try { this.H = (await import('../people/humanoid.js')).Humanoid; } catch (e) { console.warn('no human body yet'); } this.ids = Object.keys(this.g.data.npcs || {}); }
  data(id) { return this.g.data.npcs?.[id]; }
  get(id) { return this.live.get(id) || null; }
  yawOf(n) { return n.yaw ?? n.root?.rotation?.y ?? 0; }

  /** Where a person belongs right now: {pos, yaw?, doing, why}. Null = nowhere to be seen. */
  placeOf(id) {
    const n = this.data(id); if (!n) return null; const S = this.S, own = this.step[id]; let at, off = null, doing = null, why = 'usual';
    if (own) { [at, ...off] = own; if (!off.length) off = null; why = 'quest'; } else if (this.sent?.id === id) return { pos: this.sent.pos, doing: null, why: 'sent' };
    else { const m = (n.moves || []).find((q) => check(S, q.when)); if (m && !(n.after && +S.flags.act >= 4)) { at = m.at; why = 'moved'; } else if (n.day?.length) { const h = this.g.world.hour ?? 12, day = (n.after && +S.flags.act >= 4 && n.after) || n.day; let best = day[day.length - 1]; for (const d of day) if (d.hour <= h) best = d; at = best.place || n.at; doing = best.doing || null; off = best.spot || (at === n.at ? n.spot : null); why = 'day'; } else at = n.at; if (at === n.at && !off) off = n.spot; if (Array.isArray(at)) { [at, ...off] = at; } }
    if (at === 'indoors') { if (!S.wants(id) && !S.scenes?.speakers?.has(id)) return null; at = n.at; off = n.spot; doing = null; } if (!at || at === 'nowhere') return null; const p = S.places.at(at); if (!p) return null; const key = `${at}|${off ? off.join() : ''}`; let q = (this.memo ||= new Map()).get(key + id); if (!q || q.base !== p) { let x = p.x + (off?.[0] || 0), z = p.z + (off?.[1] || 0); if (!off || why === 'moved') { let k = 0; for (const c of id) k = (k * 31 + c.charCodeAt(0)) % 997; x += Math.cos(k) * 2.4; z += Math.sin(k) * 2.4; } const v = new THREE.Vector3(x, p.y, z); v.hint = p.hint; if (!S.places.flat) S.places.free(v, 0.6); else S.places.floor(v); q = { base: p, pos: v, at }; this.memo.set(key + id, q); }
    return { pos: q.pos, at: q.at, doing, why };
  }
  where(id) { const l = this.live.get(id); return l ? l.pos : this.placeOf(id)?.pos || null; }

  // ---------- into the world and out again ----------
  update(dt) {
    this.t -= dt; const me = this.g.player.pos; if (this.t <= 0) { this.t = 0.4; const i0 = this.at || 0, n = Math.min(this.ids?.length || 0, 30); for (let i = 0; i < n; i++) this.tend(this.ids[(i0 + i) % this.ids.length], me); this.at = this.ids?.length ? (i0 + n) % this.ids.length : 0; for (const id in this.step) this.tend(id, me); }
    if (!this.real) for (const n of this.live.values()) { const d = n.pos.distanceTo(me); if (!n.busy) { const p = this.g.player; n.look = d < 5 ? V.set(p.pos.x, p.pos.y + 1.55, p.pos.z).clone() : null; } n.root.visible = d < NEAR; n.update(dt, d < 26); }
    else if (this.g.people.list && !this.g.people.updatesSelf) { /* the people system moves them */ }
    if (this.sent) { const n = this.get(this.sent.id); this.sent.left -= dt; if (this.sent.left < 0 || (n && n.pos.distanceTo(me) > 60)) this.sent = null; }
  }
  tend(id, me) {
    const w = this.placeOf(id), n = this.live.get(id), d = w ? w.pos.distanceTo(me) : 1e9; if (!n) { if (d < NEAR && !this.pending.has(id)) this.bring(id, w); return; }
    if (n.busy) return; const dn = n.pos.distanceTo(me); if (!w && dn < 24 && !((n.leaves ??= 24) <= 0)) { // nobody dissolves before your eyes: they walk off first
      if (n.leaves === 24) { const x = n.pos.x - me.x, z = n.pos.z - me.z, l = Math.hypot(x, z) || 1, p = new THREE.Vector3(n.pos.x + x / l * 30, n.pos.y, n.pos.z + z / l * 30); p.y = this.g.world.groundAt?.(p.x, p.y + 2, p.z) ?? p.y; this.S.places.free?.(p, 0.6); this.go(n, p, false); } n.leaves -= 0.4; return; }
    if (w) n.leaves = undefined; if (!w || (d > FAR && dn > FAR) || (dn > FAR)) { if (dn > 24 || !w) this.drop(id); return; }
    const gap = Math.hypot(w.pos.x - n.pos.x, w.pos.z - n.pos.z); if (gap > 1.6) { if (dn > 45 || gap > 90) { this.put(n, w.pos); } else if (!n.goal || n.goal !== w.pos) this.go(n, w.pos, w.why !== 'day'); } else if (w.doing !== undefined && this.doingOf(n) !== w.doing && !n.goal) this.setDoing(n, w.doing);
  }
  async bring(id, w) {
    this.pending.add(id); try { const d = this.data(id); let n = null; if (this.real) { n = this.g.people.list?.find?.((q) => q.id === id) || (await this.g.people.spawn(id, w.pos.clone(), { doing: w.doing })); if (n && !n.pos) n.pos = n.root?.position; } if (!n && this.H) { n = new Person(this.g, id, d, this.H); n.pos.copy(w.pos); n.own = true; } if (!n) return; n.id = id; n.data ||= d; this.live.set(id, n); if (d?.look) this.g.ui?.stage?.portrait?.('@' + id); /* the medallion is ready before the first word */ const c = this.v.copy(this.S.places.at(w.at)?.isVector3 ? this.S.places.at(w.at) : w.pos), yaw = Math.hypot(c.x - w.pos.x, c.z - w.pos.z) > 1.4 ? Math.atan2(c.x - w.pos.x, c.z - w.pos.z) : (id.charCodeAt(0) * 1.7) % 6; if (n.own) { n.yaw = n.want = yaw; n.home = yaw; } if (w.doing) this.setDoing(n, w.doing); }
    catch (e) { console.error('person ' + id + ': ' + (e?.stack || e)); } finally { this.pending.delete(id); }
  }
  drop(id) { const n = this.live.get(id); if (!n) return; this.live.delete(id); if (n.dispose) n.dispose(); else this.g.people.remove?.(n); }
  put(n, p) { if (n.teleport) n.teleport(p); else n.pos.copy(p); n.goal = null; }
  go(n, p, fast) { if (n.own) { n.goal = p; n.fast = fast; n.h.stop(); } else if (n.walkTo) n.walkTo(p, { fast }); else if (n.moveTo) n.moveTo(p, fast ? 3.2 : 1.4); else n.pos.copy(p); }
  walk(id, p) { const n = this.get(id); if (n && p) { this.step[id] = [p.name || 'x']; this.go(n, p, false); } }
  doingOf(n) { return n.doing ?? null; }
  setDoing(n, d) { if (n.own) n.do(d); else if (n.do) n.do(d); else { n.doing = d; if (d) n.play?.(d, { loop: true, hold: true }); else n.play?.('idle'); } }

  // ---------- talking ----------
  busy(id, on) { const n = this.get(id); if (!n) return; n.busy = on; if (on) { n.goal = null; n.stop?.(); if (n.own) { n.h.stop(); const p = this.g.player; n.look = new THREE.Vector3(p.pos.x, p.pos.y + 1.55, p.pos.z); } } else if (n.own) { n.look = null; const d = n.doing; n.doing = null; if (d) n.do(d); } }
  released(id) { for (const [k, n] of this.live) if (n.busy) this.busy(k, false); void id; }
  turn(n, p) { const y = Math.atan2(p.x - n.pos.x, p.z - n.pos.z); if (n.own) n.want = y; else if (n.face) n.face(p); else if (n.want !== undefined) n.want = y; else n.yaw = y; }
  speak(n, text, facing) { if (!n) return; if (facing && !n.busy) this.busy(n.id, true); if (facing) this.turn(n, this.g.player.pos); if (n.own) n.h.talkT = Math.min(5, 0.8 + text.length * 0.03); const q = text.trim(), a = /^(Ha|Hee)/.test(q) ? 'laugh' : /!$/.test(q) && q.length < 60 ? 'cheer' : /\?$/.test(q) ? 'talk' : MOODY.test(q) && q.length < 40 ? 'shake' : q.length < 14 ? 'nod' : 'talk'; n.play?.(a === 'cheer' && !/yes|won|did|hello|there/i.test(q) ? 'talk' : a); }
  /** Somebody comes to meet you. */
  send(id) { const me = this.g.player, p = me.pos, home = this.placeOf(id)?.pos || p, y = Math.atan2(home.x - p.x, home.z - p.z), at = new THREE.Vector3(p.x + Math.sin(y) * 13, p.y, p.z + Math.cos(y) * 13); at.y = this.g.world.groundAt(at.x, p.y + 2, at.z); this.S.places.free(at, 0.6); this.sent = { id, pos: at, left: 45 }; const n = this.get(id); if (n) this.put(n, at); return at; }
  clear() { for (const id of [...this.live.keys()]) this.drop(id); this.memo?.clear(); }
}
