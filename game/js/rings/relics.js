// The 72 relics of the legendaries, three for each, in places that belong to its story, and nine for the three mythical beings (deeds.js). With all three the ring can rise at the Ring Forge (rise.js).
// They show themselves only when you own that legendary or have met it. Names, regions and hints are in data/dex.json (risen.relics), places, words and rules in data/relics.json, models in designs/relics.js and designs/props.js.
//   relics.has(id)   relics.of(creatureId) -> [{id, name, region, hint, have}]   relics.open(creatureId)   relics.talk(npcId) -> [[question, fn]] for the talk menu of the story
//   relics.find(spot) plays the moment: the camera leans in, two seconds of quiet, its line, then it flies into the ring and the ring answers.   event: relic {id, creature, name, n, of}
import * as THREE from 'three';
import { clamp, lerp } from '../util.js';
import { loadJSON, report } from '../core/core.js';
import { Finder, hash } from './ground.js';
import { DEEDS } from './deeds.js';

const { sin, cos, min, max, hypot, abs, floor, PI } = Math, TAU = PI * 2, SHOW = 130, HIDE = 155;
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), T1 = V(), ease = (t) => t * t * (3 - 2 * t), out = (t) => 1 - (1 - t) ** 3;
const DRY = { bed: 1, float: 1, air: 1, top: 1, isle: 1, cave: 1, bridge: 1 };

export class Relics {
  constructor(g, rings) { this.g = g; this.R = rings; this.list = []; this.byId = {}; this.got = {}; this.st = {}; this.ask = null; this.t = 0; this.v = 0; this.still = 0; this.tweens = []; this.off = []; this.busy = false; }

  // ---- questions ---------------------------------------------------------------------------------------------
  has(id) { return this.got[id] !== undefined; }
  open(c) { const R = this.R; return R.has(c) || !!R.dex?.[c] || !!this.g.ui?.seen?.[c]; }
  of(c) { return (this.g.data.byId?.[c]?.risen?.relics || []).map((q) => ({ ...q, have: this.has(q.id) })); }
  get now() { const w = this.g.world; return (w?.day || 1) + (w?.hour || 0) / 24; }
  get hour() { return this.g.world?.hour ?? 12; }
  state(id) { return (this.st[id] ||= {}); }
  pack() { return { got: this.got, st: this.st }; }
  unpack(s) { this.got = { ...(s?.got || {}) }; this.st = { ...(s?.st || {}) }; }
  toast(t, icon = 'ring') { this.g.ui?.toast?.(t, { icon, time: 5 }); }
  sound(n, o) { this.g.audio?.play?.(n, o); }

  // ---- places ------------------------------------------------------------------------------------------------
  async begin() {
    const g = this.g, w = g.world; let D = null; try { D = (g.data.relics = await loadJSON('data/relics.json')).relics; } catch (e) { report(e, 'relics'); return; }
    this.F = new Finder(g); for (const c of Object.values(g.data.byId || {})) for (const q of c.risen?.relics || []) { const d = D[q.id]; if (!d) continue; const s = { id: q.id, q, c: c.id, cls: c.cls, D: d, H: HOW[d.how] || HOW.lie, near: [], home: V(), pos: V() }; this.list.push(s); this.byId[q.id] = s; }
    if (w?.land) for (let i = 0; i < this.list.length; i++) { const s = this.list[i], d = s.D; if (d.at) { s.p = null; for (let k = 0; k < 6 && !s.p; k++) s.p = this.F.place({ ...d, a: (d.a ?? 0) + k * 25 }, s.id + k); if (!s.p) (this.lost ||= []).push(s.id); else { const c = this.F.where(d.at); if (c) s.p.yaw = Math.atan2(c.x - s.p.x, c.z - s.p.z) + (d.turn || 0); } } if (s.H.lay) s.H.lay(this, s); if (i % 12 === 11) await new Promise((r) => setTimeout(r, 0)); if (this.gone) return; }
    const on = (n, f) => this.off.push(g.bus.on(n, f)); for (const n of ['faint', 'care']) on(n, (e) => { for (const s of this.list) if (s.H[n] && this.live(s)) s.H[n](this, s, e); });
    const off = g.player?.addInteract?.({ r: 9, high: 60, human: false, first: 0.3, pos: () => this.ask && T1.copy(this.ask.pos), when: () => !!this.ask && !this.busy, text: () => this.ask?.text || 'Look closer', fn: () => { const a = this.ask; this.ask = null; a?.fn(); } }); if (off) this.off.push(off); this.here = true;
  }
  /** Still to be found, and the player knows whom it belongs to. */
  live(s) { return !this.has(s.id) && this.open(s.c); }
  hourOk(s) { const h = s.D.hour, t = this.hour; return !h || (h[0] < h[1] ? t >= h[0] && t < h[1] : t >= h[0] || t < h[1]); }

  build(s) {
    const g = this.g, M = this.R.models, p = s.p; if (!M?.buildRelic) return; if (s.H.settle) s.H.settle(this, s); else this.F.settle(p); s.on = true; s.G = new THREE.Group(); s.G.position.set(p.x, p.y, p.z); s.G.rotation.y = p.yaw || 0; g.scene.add(s.G);
    const P = s.D.prop && s.D.prop !== 'none' ? M.buildProp(s.D.prop) : null; s.prop = P; if (P) s.G.add(P); const a = P?.userData.prop, k = s.D.s || 2, at = a ? V(...a.at) : V(0, 0.2 * k * 0.95, 0); s.G.updateMatrixWorld(true); s.home.copy(at).applyMatrix4(s.G.matrixWorld); s.pos.copy(s.home); s.anim = a || {};
    if (P && !p.isle && !DRY[p.style] && this.g.world.addCollider && !s.H.soft) s.wall = this.g.world.addCollider({ x: p.x, z: p.z, r: 0.35, y: p.y - 0.5, h: 2 }); s.H.show?.(this, s);
  }
  /** the relic itself, with its small light */
  raise(s) {
    const M = this.R.models, m = M.buildRelic(s.id); if (!m) return; const k = s.D.s || 2, a = s.anim || {}; m.scale.setScalar(k); s.O = new THREE.Group(); s.O.add(m); s.m = m; s.O.position.copy(s.pos); s.O.rotation.set(0, s.p?.yaw || 0, 0); if (a.rot) m.rotation.set(...a.rot); this.g.scene.add(s.O);
    const c = new THREE.Color(this.g.data.classes?.[s.cls]?.color || '#ffd890').lerp(T2.set('#fff0c0'), 0.45); s.b = this.R.scatter?.light?.add({ x: s.pos.x, y: s.pos.y - 0.2, z: s.pos.z, color: c, size: 0.35 + 0.16 * k, tall: 2.6 }) ?? -1; s.H.raised?.(this, s);
  }
  lower(s) { if (!s.O) return; s.m.userData.release(); s.O.removeFromParent(); s.O = s.m = null; if (s.b >= 0) this.R.scatter?.light?.remove(s.b); s.b = -1; }
  clear(s) { if (!s.on) return; s.on = false; this.lower(s); s.H.hide?.(this, s); s.prop?.userData.release(); s.wall?.(); s.wall = null; s.G.removeFromParent(); s.G = s.prop = null; }
  move(s, p) { s.pos.copy(p); if (s.O) s.O.position.copy(p); if (s.b >= 0) this.R.scatter?.light?.move(s.b, p.x, p.y - 0.2, p.z); }

  // ---- every frame -------------------------------------------------------------------------------------------
  update(dt) {
    for (let i = this.tweens.length - 1; i >= 0; i--) { const w = this.tweens[i]; w.t += dt; const k = clamp(w.t / w.sec); w.fn(k); if (k >= 1) { this.tweens.splice(i, 1); w.ok(); } }
    const g = this.g, P = g.player; if (!this.here || !P) return; const p = P.pos, L = (this.last ||= p.clone()), step = hypot(p.x - L.x, p.z - L.z); this.v += ((step > 20 ? 0 : step / max(dt, 1e-3)) - this.v) * min(1, dt * 8); this.still = this.v < 0.35 && P.state === 'ground' ? this.still + dt : 0; L.copy(p);
    if ((this.t -= dt) <= 0) {
      this.t = 0.2; this.ask = null; let bd = 1e9; const quiet = this.busy || g.combat?.inFight || g.combat?.boss || g.rings?.busy; for (const s of this.list) {
        if (s.p && s.H.placed !== false) { const d = hypot(s.p.x - p.x, s.p.z - p.z), up = abs(s.p.y - p.y), far = d > (s.on ? HIDE : SHOW) || (up > 200 && !s.p.isle); if (far) { if (s.on) this.clear(s); } else if (!s.on && !this.busy && this.F.firm(s.p)) this.build(s); s.d = d; }
        const ok = this.live(s); if (s.on) { s.H.mark?.(this, s, ok); const want = ok && this.hourOk(s) && s.H.want?.(this, s) !== false; if (want && !s.O) this.raise(s); else if (!want && s.O && s !== this.hero) this.lower(s); }
        if (!ok || quiet) continue; if (s.H.slow) s.H.slow(this, s, 0.2); const a = (s.on || s.H.placed === false) && s.H.ask(this, s); if (a) { const d = hypot(a.pos.x - p.x, a.pos.z - p.z); if (d < (a.r || 2.3) && abs(a.pos.y - p.y) < (a.high || 3) && d + (a.last || 0) < bd) { bd = d + (a.last || 0); this.ask = a; } /* last: something you can do anywhere waits behind a thing that stands here */ }
      }
    }
    const T = g.time || 0, still = g.settings?.v?.reducedMotion; for (const s of this.list) if (s.on && !this.busy) { if (s.O && s.anim) { if (s.anim.spin && !still) s.m.rotation[s.anim.spin] -= dt * 0.7; if (s.anim.bob) { const y = s.anim.bob * sin(T * 0.9); s.O.position.y = s.pos.y + y; if (s.prop) s.prop.position.y = y; } } s.H.tick?.(this, s, dt, T); }
  }
  tween(sec, fn) { return new Promise((ok) => this.tweens.push({ t: 0, sec: max(0.01, sec), fn, ok })); }
  /** the ground under somebody who may be high up or inside the mountain */
  floor(x, y, z) { return this.g.world.groundAt(x, y + 1.2, z); }

  // ---- people ------------------------------------------------------------------------------------------------
  talk(npc) {
    const L = []; for (const s of this.list) if (s.D.who === npc && this.live(s)) L.push([s.D.ask, async () => {
      const S = this.g.story?.scenes; if (!S) return; await S.run(s.D.say, { who: npc }); if (s.D.choose && !(await this.choose(s.D.choose, npc))) return; await this.find(s);
    }]); return L;
  }
  /** true when the answer was a good one */
  async choose(L, who) { const S = this.g.story, k = S.scenes; delete S.flags._rel; await k.run([{ ask: L.map((c, i) => ({ t: c.t, say: c.say, set: '_rel=' + (c.ok ? 1 : 0) + i })) }], who ? { who } : {}); const v = String(S.flags._rel ?? ''); delete S.flags._rel; return v[0] === '1'; }

  // ---- the moment --------------------------------------------------------------------------------------------
  async find(s, o = {}) {
    if (this.busy || this.has(s.id)) return false; this.busy = true; this.hero = s; this.ask = null; const g = this.g, P = g.player, R = this.R, own = R.owned.find((r) => r.id === s.c), k = s.D.s || 2, calm = !!g.settings?.v?.reducedMotion, H = P.mode === 'creature' ? P.body?.height || 2 : 1.7, me = P.pos, fx = g.fx; const junk = [];
    try {
      const f = V(sin(P.yaw), 0, cos(P.yaw)), from = s.O && !o.hand ? s.O.position.clone() : V(me.x + f.x * (0.75 + (P.mode === 'creature' ? P.body?.radius || 1 : 0)), me.y + 1.15, me.z + f.z * (0.75 + (P.mode === 'creature' ? P.body?.radius || 1 : 0)));
      if (!s.O || o.hand) { this.lower(s); s.pos.copy(from); s.anim = {}; this.raise(s); } const O = s.O, m = s.m; if (!O) return false; const way = V(from.x - me.x, 0, from.z - me.z); if (way.lengthSq() < 0.04) way.copy(f); way.normalize(); const mid = from.clone(), big = 0.2 * k;
      await P.cutscene(async (cam) => {
        const D = min(4.2, 1.15 + big * 2.6), side = V(way.z, 0, -way.x); let eye = null; for (const q of [1, -1]) { const e = mid.clone().addScaledVector(side, q * D * 0.82).addScaledVector(way, D * 0.42); e.y += 0.35 + big * 0.5; if (!eye || this.clearAt(e)) { eye = e; if (this.clearAt(e)) break; } }
        P.face?.(from); P.lookAt?.(from, 9); if (P.mode === 'human' && P.state === 'ground') P.act?.('reach', { face: from }); const mx = g.audio?.mixer; try { mx?.duck?.('music', 0.18, 4.4, 2); mx?.duck?.('amb', 0.3, 4, 2); } catch (e) { /* no sound */ } this.sound('relic_hush');
        if (s.b >= 0) R.scatter.light.dim(s.b, 0.5); const r0 = O.rotation.y, y0 = O.position.y, rx = m.rotation.x, rz = m.rotation.z, ry = Math.atan2(eye.x - O.position.x, eye.z - O.position.z) - 0.35 - r0, turn = Math.atan2(sin(ry), cos(ry)); /* it turns its face to the lens */ this.tween(2.4, (t) => { const e = ease(t); O.position.y = y0 + 0.16 * e; O.rotation.y = r0 + turn * e + (calm ? 0 : 0.12 * sin(t * 3)); m.rotation.x = rx * (1 - e) + 0.08 * e; m.rotation.z = rz * (1 - e); });
        await cam.to({ pos: eye, look: mid.clone().setY(mid.y + 0.1), fov: 36, time: 1.5 }); await cam.wait(2);
        this.sound('relic_get'); const line = s.D.text; if (g.ui?.dialogue) await g.ui.dialogue([{ who: '', text: line }]); else await cam.wait(3);
        // and now it goes home
        const goal = P.mode === 'human' ? V(me.x + way.x * 0.42, me.y + 1.32, me.z + way.z * 0.42) : mid.clone().setY(mid.y + 0.75 + big), a0 = O.position.clone(), s0 = O.scale.x; let ring = null; if (own) { ring = R.model(own, { ready: false }); ring.scale.setScalar(0.001); ring.position.copy(goal); ring.lookAt(eye); g.scene.add(ring); junk.push(() => { this.R.models.releaseRing(ring); ring.removeFromParent(); }); this.sound('ring_equip'); this.tween(0.7, (t) => { ring.scale.setScalar(0.001 + 0.27 * out(t)); if (!calm) ring.rotation.z = (1 - t) * 2.4; }); }
        const e2 = goal.clone().lerp(mid, 0.35).addScaledVector(eye.clone().sub(mid).normalize(), max(1.75, D * 0.95)); await cam.to({ pos: e2, look: goal.clone().lerp(mid, 0.3), fov: 38, time: 0.95 });
        const w = V(way.z, 0, -way.x), th = own ? goal : V(me.x - way.x * 0.1, me.y + H * 0.62, me.z - way.z * 0.1); if (s.b >= 0) R.scatter.light.dim(s.b, 1); await this.tween(calm ? 0.7 : 1.05, (t) => { const e = t * t * (2.2 - 1.2 * t), c = sin(e * PI); O.position.lerpVectors(a0, th, e); if (!calm) { O.position.addScaledVector(w, sin(e * TAU) * 0.28 * (1 - e)); O.position.y += c * 0.34; } O.rotation.y += calm ? 0 : 0.18 + e * 0.3; O.scale.setScalar(s0 * (1 - 0.93 * e * e)); if (s.b >= 0) R.scatter.light.move(s.b, O.position.x, O.position.y - 0.25, O.position.z); });
        this.got[s.id] = +this.now.toFixed(2); this.lower(s); fx?.tend?.melt ? fx.tend.melt({ pos: th.clone(), cls: s.cls }) : fx?.light?.(th.clone(), s.cls, 5, 0.8); if (own) { this.sound('relic_in'); this.sound('call', { id: s.c, gain: 0.5 }); this.tween(1.2, (t) => { const q = 0.271 * (1 + 0.32 * sin(t * PI) * (1 - t)); ring.scale.setScalar(q); if (!calm) ring.rotateY(0.34 * (1 - t) ** 2); }); await cam.wait(1.25); await this.tween(0.4, (t) => { ring.scale.setScalar(0.27 * (1 - out(t)) + 0.0005); ring.position.lerpVectors(goal, T1.set(me.x, me.y + H * 0.6, me.z), ease(t)); }); } else { this.sound('find_get'); await cam.wait(0.9); }
      });
      if (!this.has(s.id)) this.got[s.id] = +this.now.toFixed(2);
    } catch (e) { report(e, 'relic'); this.got[s.id] ??= +this.now.toFixed(2); } finally { for (const f of junk) f(); this.lower(s); this.hero = null; this.busy = false; }
    s.H.done?.(this, s); delete this.st[s.id]; const L = this.of(s.c), n = L.filter((q) => q.have).length; g.bus.emit('relic', { id: s.id, creature: s.c, name: s.q.name, n, of: L.length }); g.save?.write?.();
    if (n === L.length) setTimeout(() => { const nm = g.data.byId[s.c].name; this.toast(this.R.has(s.c) ? `All three belong to ${nm}. Take the ring to the great fire of the Ring Forge under Cinderhorn.` : `All three belong to ${nm}. Win its ring, then take it to the Ring Forge under Cinderhorn.`); }, 5200); return true;
  }
  clearAt(e) { const w = this.g.world; if (w.heightAt(e.x, e.z) > e.y - 0.15 && !w.inCave?.(e.x, e.y, e.z)) return false; T1.copy(e); w.collide?.(T1, 0.3); return hypot(T1.x - e.x, T1.z - e.z) < 0.02; }
  dispose() { this.gone = true; for (const s of this.list) this.clear(s); for (const f of this.off) f?.(); }
}
const T2 = new THREE.Color();
const take = (S, s, o = {}) => ({ pos: s.pos, text: o.text || s.D.do || `Take the ${s.q.name}`, r: o.r, high: o.high, fn: o.fn || (() => S.find(s)) });

// ---- the ways to get one -------------------------------------------------------------------------------------
// ask() gives the prompt that is possible now; want() false = the relic is not there yet; slow() five times a second; tick() every frame; show / hide = the thing itself appears and leaves
const HOW = {
  /** It is simply there. Some have a word to say first. */
  lie: { ask: (S, s) => s.O && take(S, s, { r: s.p.style === 'air' ? 4.5 : 2.5, high: s.p.style === 'air' ? 5 : 3.2, fn: async () => { if (s.D.say) await S.g.story?.scenes?.run(s.D.say); return S.find(s); } }) },
  /** Somebody has it: talk(). */
  who: { placed: false, ask: () => null },
  /** Blow the horn, wait an hour of the day, and something far away answers. */
  horn: {
    ask(S, s) { const q = S.state(s.id), h = (S.now - (q.at ?? -9)) * 24; if (!s.O) return null; return h < 1 ? take(S, s, { text: 'Listen', fn: () => S.toast(s.D.wait) }) : q.at ? take(S, s, { text: 'Take the horn' }) : take(S, s, { fn: () => { q.at = +S.now.toFixed(3); S.g.player.act?.('reach', { face: s.pos }); S.sound('horn', { pos: s.pos, rate: 0.82 }); setTimeout(() => S.toast(s.D.again), 1600); } }); },
    slow(S, s) { const q = S.state(s.id); if (q.at && !q.heard && (S.now - q.at) * 24 >= 1) { q.heard = 1; if (s.d < 160) { S.sound('roar', { id: s.c, gain: 0.5, rate: 0.8 }); S.g.fx?.shake?.(0.25, 1.2); S.toast('Far above the clouds something answers. Slowly, and very friendly.'); } } },
  },
  /** Seven shells. One of them holds its breath. */
  shells: {
    want: () => false, right: (s) => hash(s.id + 'x') % 7,
    show(S, s) { s.bits = []; for (let i = 0; i < 7; i++) { const a = i / 7 * TAU + sin(i * 5) * 0.3, r = 1.5 + 0.9 * ((i * 3) % 4) / 3, x = s.p.x + cos(a) * r, z = s.p.z + sin(a) * r, m = S.R.models.buildRelic(s.id); m.scale.setScalar(s.D.s * (0.62 + 0.3 * ((i * 5) % 7) / 6)); m.position.set(x, S.floor(x, s.p.y, z) + 0.17 * m.scale.x, z); m.rotation.set(0.2 * sin(i * 3), i * 2.4, 0.25 * cos(i * 7)); S.g.scene.add(m); s.bits.push(m); } },
    hide(S, s) { for (const m of s.bits || []) { m.userData.release(); m.removeFromParent(); } s.bits = null; },
    mark(S, s, on) { for (const m of s.bits || []) m.visible = on; },
    ask(S, s) { let b = -1, bd = 1.7; const p = S.g.player.pos; (s.bits || []).forEach((m, i) => { const d = hypot(m.position.x - p.x, m.position.z - p.z); if (d < bd) { bd = d; b = i; } }); if (b < 0) return null; const m = s.bits[b]; return { pos: m.position, text: s.D.do, fn: () => { S.g.player.act?.('pickup', { face: m.position }); if (b === this.right(s)) { s.pos.copy(m.position).y += 0.5; m.visible = false; S.lower(s); s.anim = {}; S.raise(s); S.find(s); } else { const L = s.D.wrong; S.sound('wave_far', { gain: 0.18 }); S.toast(L[b < this.right(s) ? b : b - 1], 'c-water'); S.tween(0.5, (t) => { m.rotation.z = 0.25 * cos(b * 7) + sin(t * PI) * 0.5; }); } } }; },
  },
  /** It rolls away from loud feet and comes to those who stand still. */
  roll: {
    raised(S, s) { s.vel = V(); },
    ask: (S, s) => s.O && (S.still > 0.4 || S.v < 2.6) && take(S, s, { r: 1.9 }),
    tick(S, s, dt) {
      if (!s.O) return; const p = S.g.player.pos, dx = s.pos.x - p.x, dz = s.pos.z - p.z, d = max(0.01, hypot(dx, dz)), v = s.vel; if (abs(p.y - s.pos.y) > 9) return; let ax = 0, az = 0; if (S.v > 2.9 && d < 13) { const k = 9 * (1 - d / 15); ax = dx / d * k; az = dz / d * k; } else if (S.still > 1.4 && d < 24 && d > 1.3) { ax = -dx / d * 2.2; az = -dz / d * 2.2; }
      const hx = s.home.x - s.pos.x, hz = s.home.z - s.pos.z, hd = hypot(hx, hz); if (hd > 22) { ax += hx / hd * 9 + hz / hd * 5; az += hz / hd * 9 - hx / hd * 5; } v.x += ax * dt; v.z += az * dt; const f = Math.exp(-dt * (S.still > 1 ? 1.4 : 0.9)); v.x *= f; v.z *= f; const sp = hypot(v.x, v.z), m = min(1, 5 / max(sp, 0.01)); v.x *= m; v.z *= m; const nx = s.pos.x + v.x * dt, nz = s.pos.z + v.z * dt, y = S.g.world.groundAt(nx, s.pos.y + 1, nz) + 0.19 * s.D.s; if (abs(y - s.pos.y) > 1.1 || S.F.wet(nx, nz, y)) { v.x *= -0.6; v.z *= -0.6; return; } s.pos.set(nx, lerp(s.pos.y, y, min(1, dt * 12)), nz); S.move(s, s.pos); s.m.rotation.z -= sp * dt / (0.2 * s.D.s); if (sp > 0.05) s.O.rotation.y = Math.atan2(-v.z, v.x); if (sp > 1 && (s.tick = (s.tick || 0) - dt * sp) < 0) { s.tick = 2.4; S.sound('ring_hop', { pos: s.pos, gain: 0.25, rate: 0.7 }); }
    },
  },
  /** A dream goes for a walk. Follow it, not too close and not too far, until it lies down. */
  dream: {
    raised(S, s) { s.sum = 0; s.a = 0; s.near = 0; },
    ask: (S, s) => s.O && s.sum >= 34 && take(S, s, { r: 2.6 }),
    tick(S, s, dt, T) {
      if (!s.O) return; const p = S.g.player.pos, d = hypot(s.pos.x - p.x, s.pos.z - p.z), sleep = s.sum >= 34; if (!sleep) { if (d > 6 && d < 23) s.sum += dt; if (d < 4.2 && (s.near += dt) > 0.35) { s.near = 0; s.sum = max(0, s.sum - 9); s.a += 1.1; S.toast(s.D.near, 'c-dark'); S.sound('blink_out', { pos: s.pos, gain: 0.4 }); S.g.fx?.burst?.(s.pos.clone(), { cls: s.cls, size: 0.5, power: 0.4, ground: false }); } if (d < 30) s.a += dt * 0.058; }
      const r = 26 + 9 * sin(s.a * 2.3), x = s.home.x + cos(s.a) * r - 26, z = s.home.z + sin(s.a) * r, y = S.g.world.groundAt(x, s.pos.y + 3, z) + (sleep ? 0.42 : 1.35 + 0.25 * sin(T * 1.1)), k = 1 - Math.exp(-dt * 1.7); T1.set(lerp(s.pos.x, x, k), lerp(s.pos.y, y, k), lerp(s.pos.z, z, k)); S.move(s, T1); s.O.rotation.y += dt * 0.5; if (sleep && !s.told) { s.told = 1; S.toast('It has lain down in the grass. Now you may come closer.', 'c-dark'); }
    },
  },
  /** Always one step too high. The third time it stays. */
  hover: {
    raised(S, s) { s.try = 0; s.up = 0; s.to = 0; },
    ask: (S, s) => s.O && (s.try >= 3 || s.up < 0.4) && { pos: T3.copy(s.pos).setY(S.g.player.pos.y), r: 2.1, text: s.D.do, fn: () => HOW.hover.reach(S, s) },
    reach(S, s) { S.g.player.act?.('reach', { face: s.pos }); s.try++; if (s.try >= 3) { S.find(s); return; } s.to = 3.2; S.sound('gust', { pos: s.pos, gain: 0.7 }); S.toast(s.try === 1 ? 'Nearly. It waits until your fingers are quite close.' : 'Nearly again. It seems to like this.', 'c-' + s.cls); },
    tick(S, s, dt, T) { if (!s.O) return; const P = S.g.player, d = hypot(s.pos.x - P.pos.x, s.pos.z - P.pos.z); if (P.state === 'air' && d < 1.9 && s.up < 0.4 && P.pos.y > s.p.y + 0.5 && !(s.wait > T)) { s.wait = T + 1.2; HOW.hover.reach(S, s); } s.up += (s.to - s.up) * min(1, dt * 2.4); if (s.up > 3) s.to = 0; T1.set(s.home.x + 0.5 * sin(T * 0.7), s.p.y + 2.55 + s.up + 0.22 * sin(T * 1.3), s.home.z + 0.5 * cos(T * 0.55)); S.move(s, T1); s.m.rotation.set(0.5 * sin(T * 1.1), 0, 0.6 + 0.4 * sin(T * 0.8)); },
  },
  /** The smallest bird in the world. She moves on when you run. */
  shy: {
    want: () => false,
    show(S, s) { s.bird = S.R.models.buildProp('wren'); s.bird.scale.setScalar(1.5); s.n = 0; s.spots = []; for (let i = 0; i < 9; i++) { const a = i * 1.35, r = 5 + 2 * (i % 3), x = s.p.x + cos(a) * r, z = s.p.z + sin(a) * r; s.spots.push(V(x, S.floor(x, s.p.y, z) + 0.72, z)); } s.pos.copy(s.spots[0]); s.bird.position.copy(s.pos); s.stalk = new THREE.Group(); for (const q of s.spots) { const f = S.R.models.buildFind('fairy'); if (!f) break; f.scale.set(1.5, 2.4, 1.5); f.position.set(q.x, q.y - 0.42, q.z); s.stalk.add(f); } S.g.scene.add(s.bird, s.stalk); },
    hide(S, s) { s.bird?.userData.release(); s.bird?.removeFromParent(); for (const f of [...(s.stalk?.children || [])]) f.userData.release(); s.stalk?.removeFromParent(); s.bird = s.stalk = null; },
    mark(S, s, on) { if (s.bird) s.bird.visible = s.stalk.visible = on; },
    ask: (S, s) => s.bird && !s.fly && S.v < 2.7 && { pos: s.pos, text: s.D.do, r: 2.4, fn: () => { S.sound('birds_up', { pos: s.pos, gain: 0.3 }); S.find(s, { hand: true }); } },
    tick(S, s, dt, T) {
      const b = s.bird; if (!b) return; const p = S.g.player.pos, d = hypot(s.pos.x - p.x, s.pos.z - p.z); if (s.fly) return; b.position.set(s.pos.x, s.pos.y + 0.03 * abs(sin(T * 5)) * (sin(T * 0.8) > 0.6 ? 1 : 0), s.pos.z); b.rotation.y = Math.atan2(p.x - s.pos.x, p.z - s.pos.z) + 0.6 * sin(floor(T * 0.9) * 7);
      if (d < 7.5 && S.v > 3 && S.live(s)) { s.fly = true; const a = s.pos.clone(); s.n = (s.n + 1 + (hypot(s.spots[(s.n + 1) % 9].x - p.x, s.spots[(s.n + 1) % 9].z - p.z) < 5 ? 2 : 0)) % 9; const q = s.spots[s.n]; S.sound('birds_up', { pos: a, gain: 0.5 }); if (!(s.said > T)) { s.said = T + 7; S.toast(s.D.loud, 'c-fairy'); } S.tween(0.9, (t) => { if (!s.bird) return; T1.lerpVectors(a, q, ease(t)); T1.y += sin(t * PI) * 1.5; s.bird.position.copy(T1); s.bird.rotation.y = Math.atan2(q.x - a.x, q.z - a.z); }).then(() => { s.pos.copy(q); s.fly = false; }); }
    },
  },
  /** Stuck. A creature with the right power gets it out. */
  verb: {
    ask(S, s) { if (!s.O) return null; const P = S.g.powers || S.g.extras?.powers, w = P?.words?.(s.D.verb), q = { pos: s.home, r: 3.6, high: 4 }; return !w || P.busy ? { ...q, text: 'Look closer', fn: () => S.toast(s.D.needs, 'c-' + s.cls) } : { ...q, text: w, fn: async () => { if (await P.act(s.D.verb, s.home.clone())) { S.sound(s.D.verb === 'break' ? 'rock_break' : 'blink_in', { pos: s.home }); S.g.fx?.burst?.(s.home.clone(), { cls: s.D.verb === 'break' ? 'earth' : s.cls, size: 1.4, power: 0.8 }); if (s.D.verb === 'break') { S.g.fx?.shake?.(0.3, 0.4); if (s.prop) await S.tween(0.6, (t) => { s.prop.position.y = -1.1 * t * t; s.prop.rotation.x = -0.25 * t; }); } await S.tween(0.5, () => {}); S.find(s); } } }; },
  },
  /** Sixteen footprints as long as a sledge, and what somebody dropped at the end of them. */
  trail: {
    lay(S, s) { const w = S.g.world, F = S.F, q = s.p; if (!q) return; s.path = []; let x = q.x, z = q.z, a = (s.D.a || 0) * PI / 180 + 0.6; for (let i = 0; i < s.D.steps; i++) { s.path.push([x, z, a]); let best = null, bs = 1e9; for (let k = 0; k < 15; k++) { const b = a + (k - 7) * 0.2, X = x + sin(b) * 6.4, Z = z + cos(b) * 6.4, Y = w.land.height(X, Z); if (!F.dry(X, Z, Y)) continue; const c = (1 - F.up(X, Z)) * 30 + abs(b - a - 0.5 * sin(i * 0.8)) * 1.2 + abs(Y - w.land.height(x, z)) * 0.5; if (c < bs) { bs = c; best = [X, Z, b]; } } if (!best) break; [x, z, a] = best; } s.end = s.path.pop(); },
    settle(S, s) { S.F.settle(s.p); },
    show(S, s) { const e = s.end, st = S.state(s.id); st.seen ||= []; s.feet = s.path.map(([x, z, a], i) => { const m = S.R.models.buildProp('foot'), sd = i % 2 ? 0.45 : -0.45, X = x + cos(a) * sd, Z = z - sin(a) * sd; m.scale.setScalar(1.7); m.position.set(X, S.g.world.groundAt(X, S.g.world.heightAt(X, Z) + 1, Z) + 0.02, Z); S.g.world.normalAt(X, Z, T1); m.up.copy(T1); m.quaternion.setFromUnitVectors(V(0, 1, 0), T1).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), a)); S.g.scene.add(m); return m; }); s.pos.set(e[0], S.g.world.groundAt(e[0], S.g.world.heightAt(e[0], e[1]) + 1, e[1]) + 0.19 * s.D.s, e[1]); s.home.copy(s.pos); },
    hide(S, s) { for (const m of s.feet || []) { m.userData.release(); m.removeFromParent(); } s.feet = null; },
    want: (S, s) => (S.state(s.id).seen?.length || 0) >= s.path.length - 3,
    slow(S, s) { const st = S.state(s.id), p = S.g.player.pos; if (!s.feet) return; s.feet.forEach((m, i) => { if (!st.seen.includes(i) && hypot(m.position.x - p.x, m.position.z - p.z) < 3.4) { st.seen.push(i); S.sound('step', { pos: m.position, gain: 0.5, rate: 0.6, surface: 'snow' }); } }); const n = st.seen.length; if (n >= 4 && !st.told) { st.told = 1; S.toast('Footprints as long as a sledge. They go on.', 'c-ice'); } if (!s.O && n < s.path.length - 3 && !(s.hinted > S.g.time) && hypot(s.pos.x - p.x, s.pos.z - p.z) < 6) { s.hinted = S.g.time + 40; S.toast('The footprints end here. You have the feeling that you left some of them out.', 'c-ice'); } },
    ask: (S, s) => s.O && take(S, s),
  },
  /** Count the stars. Then count again. */
  star: {
    want: (S, s) => !!s.fell,
    ask(S, s) { if (s.O) return take(S, s, { text: 'Pick up the extra star' }); if (!S.hourOk(s) || s.fell || s.count) return null; const q = S.state(s.id); return { pos: s.home, r: 7, high: 6, text: q.n ? s.D.do : 'Count the stars', fn: () => HOW.star.count(S, s, q) }; },
    async count(S, s, q) {
      s.count = true; const P = S.g.player, y = P.yaw, up = V(P.pos.x + sin(y) * 20, P.pos.y + 32, P.pos.z + cos(y) * 20); try { await P.cutscene(async (cam) => { P.lookAt?.(up, 6); const h = V(P.pos.x - sin(y) * 2.2, P.pos.y + 1.1, P.pos.z - cos(y) * 2.2); await cam.to({ pos: h, look: up, fov: 58, time: 1.6 }); await cam.wait(2.6); await S.g.ui?.dialogue?.([{ who: '', text: q.n ? s.D.then : s.D.first }]); if (!q.n) { q.n = 1; return; }
        S.sound('find_get'); s.fell = true; S.raise(s); const to = s.home.clone(), from = up.clone(); if (s.O) { cam.to({ pos: h, look: () => s.O?.position || to, fov: 50, time: 1.3 }); await S.tween(1.7, (t) => { const e = t * t; T1.lerpVectors(from, to, e); S.move(s, T1); if (s.m) s.m.rotation.z = t * 9; }); S.sound('relic_in', { gain: 0.5 }); S.g.fx?.burst?.(to.clone(), { cls: 'magic', size: 0.8, power: 0.6 }); await cam.wait(0.8); } }); } catch (e) { report(e, 'stars'); } s.count = false;
    },
  },
  /** Any stone that you like the shape of, carried for three days. */
  stone: {
    placed: false, where: ['windmill', 'mosscamp', 'turtlebeach', 'caravan', 'longpier', 'highpass', 'hillgarden', 'herders'],
    lay(S, s) { s.beds = this.where.map((at, i) => S.F.place({ at, a: i * 70 + 20, d: 24 + i * 2 }, 'stone' + i)).filter(Boolean); s.bits = []; },
    slow(S, s) {
      s.bits ||= []; const q = S.state(s.id), p = S.g.player.pos; if (q.at === undefined) { const b = s.beds?.find((k) => hypot(k.x - p.x, k.z - p.z) < 70 && abs(k.y - p.y) < 60) || null; if (b !== s.bed) { this.bare(s); s.bed = b; if (b) { S.F.settle(b); for (let i = 0; i < 4; i++) { const x = b.x + cos(i * 1.7) * 0.9, z = b.z + sin(i * 1.7) * 0.9, m = S.R.models.buildRelic(s.id); m.scale.set([1.5, 1.1, 1.9, 1.3][i], [1.2, 1.4, 1.1, 1.8][i], [1.3, 1.1, 1.6, 1]?.[i]); m.rotation.y = i * 2.1; m.position.set(x, S.floor(x, b.y, z) + 0.15 * m.scale.y, z); S.g.scene.add(m); s.bits.push(m); } } } return; }
      if (s.bits.length) this.bare(s); if (S.now - q.at >= 3 && S.still > 0.8 && !S.g.ui?.current && S.g.player.controlled !== false) { S.toast('The stone in your pocket is as warm as your hand now. You cannot say who warmed whom.', 'c-earth'); S.find(s, { hand: true }); } else if (S.now - q.at >= 1.5 && !q.half) { q.half = 1; S.toast('You keep finding your hand in your pocket, round the stone.', 'c-earth'); }
    },
    bare(s) { s.bits ||= []; for (const m of s.bits) { m.userData.release(); m.removeFromParent(); } s.bits.length = 0; s.bed = null; }, hide() {},
    ask(S, s) { if (S.state(s.id).at !== undefined || !s.bits?.length) return null; const p = S.g.player.pos; let b = null, bd = 1.6; for (const m of s.bits) { const d = hypot(m.position.x - p.x, m.position.z - p.z); if (d < bd) { bd = d; b = m; } } return b && { pos: b.position, text: s.D.do, r: 1.7, fn: () => { S.g.player.act?.('pickup', { face: b.position }); S.state(s.id).at = +S.now.toFixed(2); S.sound('item'); S.toast('It fits into your hand as if it had waited for one. Carry it for three days.', 'c-earth'); } }; },
    done(S, s) { this.bare(s); },
  },
  /** The gatekeeper asks everyone the same thing. */
  love: {
    want: () => false, settle(S, s) { const p = s.p; p.y = S.g.world.groundAt(p.x, S.g.world.heightAt(p.x, p.z) + 1, p.z); },
    ask: (S, s) => s.on && !s.asking && { pos: s.G.position, text: s.D.do, r: 3, fn: () => HOW.love.talk(S, s) },
    async talk(S, s) {
      s.asking = true; const g = S.g, R = S.R, top = [...R.owned].sort((a, b) => b.bond - a.bond)[0], ok = { ring: top && top.bond >= 25, home: g.building?.bases?.length > 0 }, L = s.D.choose.filter((c) => !c.when || ok[c.when]).map((c) => ({ ...c, t: c.t.replace('{ring}', top ? R.name(top) : '') })); try { await g.story.scenes.run(s.D.say); if (await S.choose(L)) { s.pos.copy(V(0, 1.35, 0.9).applyMatrix4(s.G.matrixWorld)); await S.find(s); } } finally { s.asking = false; }
    },
  },
  /** Send the wild rings of the valley home, by day, and let somebody hear the silence. */
  quiet: {
    placed: false, region: 'bloomvale', of: 4,
    faint(S, s, e) { const a = e?.actor, h = S.hour; if (!a?.wild || a.team === 'player' || h < 6 || h > 20 || S.g.world.regionId?.(a.pos.x, a.pos.z) !== this.region) return; const q = S.state(s.id), d = S.g.world.day || 1; if (q.day !== d) { q.day = d; q.n = 0; } if (++q.n === 2) S.toast('Two less. The valley is listening already.', 'c-fairy'); if (q.n === this.of) S.toast(s.D.start, 'c-fairy'); },
    slow(S, s) { const q = S.state(s.id), p = S.g.player.pos; if (!(q.n >= this.of) || q.day !== (S.g.world.day || 1) || S.g.world.regionId?.(p.x, p.z) !== this.region) return; if (S.still > 7 && !S.g.ui?.current && S.hour > 6 && S.hour < 20.5) S.find(s, { hand: true }); }, ask: () => null,
  },
  /** On a clear night, stand still and hold out your hands. */
  sky: {
    placed: false,
    ask(S, s) { const g = S.g, P = g.player, w = g.world, h = S.hour; if (S.still < 9 || s.hold || !(h > 20.5 || h < 4.6) || P.mode !== 'human' || (w.wx?.dark || 0) > 0.35 || w.inCave?.(P.pos.x, P.pos.y, P.pos.z) || w.places?.indoor?.cur) return null; return { pos: V(P.pos.x + sin(P.yaw) * 0.6, P.pos.y, P.pos.z + cos(P.yaw) * 0.6), text: s.D.do, r: 2, last: 9, fn: () => HOW.sky.catch(S, s) }; },
    async catch(S, s) {
      s.hold = true; const g = S.g, P = g.player, y = P.yaw; try { await P.cutscene(async (cam) => {
        const up = V(P.pos.x + sin(y) * 26, P.pos.y + 40, P.pos.z + cos(y) * 26), hand = V(P.pos.x + sin(y) * 0.62, P.pos.y + 1.12, P.pos.z + cos(y) * 0.62), eye = V(P.pos.x - sin(y - 0.5) * 2.4, P.pos.y + 0.7, P.pos.z - cos(y - 0.5) * 2.4); P.act?.('give', { stay: true, move: false }); P.lookAt?.(up, 14); await cam.to({ pos: eye, look: hand.clone().lerp(up, 0.35), fov: 56, time: 2 }); await g.ui?.dialogue?.([{ who: '', text: s.D.wait }]); await cam.wait(3);
        s.anim = {}; s.pos.copy(up); s.p = null; S.hero = s; S.raise(s); S.sound('find_get'); cam.to({ pos: eye, look: () => s.O?.position || hand, fov: 46, time: 1.2 }); await S.tween(2.2, (t) => { const e = t < 0.8 ? 0.94 * (t / 0.8) ** 1.6 : 0.94 + 0.06 * out((t - 0.8) / 0.2); T1.lerpVectors(up, hand, e); S.move(s, T1); if (s.m) s.m.rotation.z = t * 11; }); S.sound('relic_in', { gain: 0.5 }); g.fx?.burst?.(hand.clone(), { cls: 'light', size: 0.6, power: 0.5, ground: false }); P.act?.(null);
      }); await S.find(s); } catch (e) { report(e, 'star'); } s.hold = false;
    },
  },
  /** It has been knocking for a long time. */
  knock: { ask: (S, s) => s.O && take(S, s, { r: 3, high: 3.4 }), tick(S, s, dt, T) { if (!s.O) return; s.O.position.y = s.pos.y - 0.12 + 0.06 * sin(T * 1.4); s.m.rotation.z = 0.12 * sin(T * 0.9); if ((s.kn = (s.kn ?? 2) - dt) < 0) { s.kn = 4.6; if (s.d < 40) for (let i = 0; i < 3; i++) setTimeout(() => { if (s.O) S.sound('knock', { pos: s.pos, gain: 0.8, rate: 1.15 }); }, i * 240); s.jolt = 0.5; } if (s.jolt > 0) { s.jolt -= dt; s.m.rotation.x = 0.14 * sin(s.jolt * 40) * s.jolt; } } },
};
Object.assign(HOW, DEEDS); // the nine of the mythical beings
const T3 = V();
