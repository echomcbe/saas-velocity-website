// Plays the scenes written in data/quests.json: talk, choices, small camera work, people acting, gifts. One scene at a time.
//   "who: words"   "- the storyteller"   "> command"   {ask:[{t, say, set, take, ring, track}]}   {if, then, else}
// Commands: fade black|in s|out s · hour h · wait s · sound name [far] · music mood · cinema on|off · title [end|nights|act n] · play prologue|finale · piece recipe number · place player anchor · anim who name
//   cam close|two|low|wide|pan|boss|over|hold target [target] [seconds] · give item [n] · take item [n] · ring id [level] · gate cls · fx cls target · fx quake · fx release · walk who anchor · come who [anchor] (steps out of there and up to you, at a cut) · face who target · name (asks for your name) · hear rumour (somebody has told you about it: flag heard:<rumour>)
import * as THREE from 'three';
import { check, fill } from './when.js';
import { askName } from './name.js';

const V = () => new THREE.Vector3(), A = V(), B = V(), C = V(), D = V(), UP = new THREE.Vector3(0, 1, 0), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), smooth = (t) => t * t * (3 - 2 * t), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

const ACTS = { 2: ['Part Two', 'Twelve Doors'], 3: ['Part Three', 'Both Hands'] };

export class Scenes {
  constructor(S) { this.S = S; this.g = S.g; this.on = 0; this.waits = []; this.shot = null; this.out = 0; this.pos = V(); this.quat = new THREE.Quaternion(); this.fov = 50; this.lastWho = null; this.auto = false; this.token = 0; S.g.bus.on('dialogue:line', (e) => this.line(e)); }
  get busy() { return this.on > 0; }

  /** Plays a list of scene lines. o.who = person you are talking to, for the picture. */
  async run(list, o = {}) {
    if (!list?.length) return; const g = this.g, p = g.player, S = this.S; this.on++; const first = this.on === 1;
    if (first) { this.had = p.controlled; p.controlled = false; p.vel?.set?.(0, 0, 0); S.unfocus(); this.manual = JSON.stringify(list).includes('"> cam'); this.auto = !!o.who; this.partner = o.who || null; this.lastWho = null; this.lines = 0; this.staged = new Set(); this.speakers = this.named(list); if (o.who) this.greet(o.who); }
    try { if (first) await this.summon(); await this.list(list); } catch (e) { console.error('scene: ' + (e?.stack || e)); }
    this.on--; if (first) this.end();
  }
  end() { const p = this.g.player; p.controlled = this.had === undefined ? true : true; if (this.shot) { this.out = 1; this.shot = null; } this.auto = false; if (this.cine) this.cinema(false); this.S.cast.released(this.partner); this.partner = null; this.speakers = null; if (this.black) this.fade(false, 0.6); p.cam?.snap?.(); p.humanoid?.lookAt?.(null); }
  /** Everybody of the town who has a line in this scene. */
  named(list, out = new Set()) { const N = this.g.data.npcs || {}; for (const e of [].concat(list || [])) { if (typeof e === 'string') { const i = e.indexOf(':'); if (i > 0 && e[0] !== '>' && e[0] !== '-' && N[e.slice(0, i)]) out.add(e.slice(0, i)); } else if (e?.ask) for (const c of e.ask) this.named(c.say, out); else if (e) { this.named(e.then, out); this.named(e.else, out); } } return out; }
  /** Nobody speaks who is not there: whoever has a line and lives round here is brought before the first word, at whatever hour. */
  async summon() { const C = this.S.cast, me = this.g.player.pos, L = []; for (const id of this.speakers || []) if (!C.get(id) && !C.pending.has(id)) { const w = C.placeOf(id); if (w && w.pos.distanceTo(me) < 60) L.push(C.bring(id, w)); } if (L.length) await Promise.race([Promise.all(L), this.wait(3), new Promise((k) => setTimeout(k, 8000))]); }
  async list(L) {
    let buf = []; const S = this.S, flush = async (choices) => { if (!buf.length && !choices) return 0; const b = buf; buf = []; const i = await this.g.ui.dialogue(b, choices ? { choices } : {}); return Number.isInteger(i) ? i : S.autoPick ? S.autoPick(choices) : 0; };
    const go = async (list) => { for (const e of list) {
      if (typeof e === 'string') { if (e[0] === '>') { await flush(); await this.cmd(e.slice(1).trim().split(/\s+/)); } else if (e[0] === '-') buf.push({ who: '', text: fill(S, e.slice(1).trim()) }); else { const i = e.indexOf(':'); let who = e.slice(0, i); if (who === 'first') who = 'aeonyx'; buf.push({ who, text: fill(S, e.slice(i + 1).trim()) }); } }
      else if (e.ask) { const T = e.ask.map((c) => fill(S, c.t)), i = clamp(await flush(T), 0, e.ask.length - 1), c = e.ask[i]; S.choose(c); if (c.say) await go(c.say); }
      else if (e.if !== undefined) await go((check(S, e.if) ? e.then : e.else) || []);
    } };
    await go(L); await flush();
  }
  wait(s) { return new Promise((done) => this.waits.push({ t: s, done })); }
  cinema(on) { this.cine = on; this.g.ui.cinematic?.(on); }

  // ---------- commands ----------
  async cmd([k, a, b, c]) {
    const g = this.g, S = this.S, num = (x, d) => (Number.isFinite(+x) && x !== undefined ? +x : d);
    switch (k) {
      case 'fade': { if (a === 'black') { this.fade(true, 0.01); break; } const s = num(b, 1); this.fade(a === 'out', s); await this.wait(s); break; }
      case 'hour': { const h = num(a, 12); if (g.world.setHour) g.world.setHour(h); else g.world.hour = h; break; }
      case 'wait': await this.wait(num(a, 1)); break;
      case 'sound': g.audio?.play?.(a, b === 'far' ? { gain: 0.3 } : { gain: 0.9 }); break;
      case 'music': g.audio?.music?.(a); break;
      case 'cinema': this.cinema(a === 'on'); break;
      case 'play': this.fade(true, 0.01); /* black before and after, `fade in` opens the world again */ await S.cine.play(a); break;
      case 'title': if (a === 'nights') await this.card(['One night.', 'Two nights.', 'Three.']); else if (a === 'act') await this.card([ACTS[b]?.[0] || '', ACTS[b]?.[1] || '']); else await this.title(a === 'end'); break;
      case 'place': { const at = S.places.at(b), p = g.player; if (at) { if (p.teleport) await p.teleport(at); else { p.pos.set(at.x, at.y, at.z); p.vel?.set?.(0, 0, 0); p.cam?.snap?.(); } this.staged = new Set(); await this.summon(); } break; }
      case 'anim': { const who = this.actor(a); who?.play?.(b, b === 'sleep' ? { loop: true, hold: true } : {}); break; }
      case 'walk': S.cast.walk(a, S.places.at(b)); break;
      case 'come': { const n = S.cast.get(a), at = S.places.at(b), P = g.player.pos; if (n) { const d = at ? Math.hypot(at.x - P.x, at.z - P.z) : 0, y = d > 0.4 ? Math.atan2(at.x - P.x, at.z - P.z) : Math.atan2(n.pos.x - P.x, n.pos.z - P.z), q = V().set(P.x + Math.sin(y) * 2.8, P.y, P.z + Math.cos(y) * 2.8); q.y = g.world.groundAt?.(q.x, P.y + 0.8, q.z) ?? P.y; S.cast.put(n, q); S.cast.busy(a, true); S.cast.turn(n, P); this.staged?.delete(a); this.stage(n); } break; }
      case 'face': { const x = this.actor(a), t = this.spot(b, A); if (x && t) S.cast.turn(x, t); break; }
      case 'cam': this.cam(a, b, c, arguments[0][4]); break;
      case 'give': S.give(a, num(b, 1)); break;
      case 'take': S.take(a, num(b, 1)); break;
      case 'ring': S.giveRing(a, num(b, 0)); break;
      case 'piece': S.piece(a, num(b, 0)); break;
      case 'gate': S.light(a); break;
      case 'name': S.rename(await askName(S)); break;
      case 'hear': if (!S.flags['heard:' + a]) S.set('heard:' + a); break;
      case 'fx': this.fx(a, b); break;
      default: console.warn('unknown scene command: ' + k);
    }
  }
  fade(on, s) { this.black = !!on; const ui = this.g.ui; if (typeof ui.fade === 'function') { ui.fade(on, s); return; } if (!this.veil) { this.veil = document.createElement('div'); this.veil.style.cssText = 'position:fixed;inset:0;background:#07090d;opacity:0;pointer-events:none;z-index:5'; document.body.append(this.veil); } this.veil.style.transition = `opacity ${s}s`; this.veil.style.opacity = on ? 1 : 0; }
  /** A few words in the middle of the picture, one after the other: a new part of the story, or nights that pass. */
  async card(L) {
    const d = document.createElement('div'); d.setAttribute('aria-live', 'polite'); d.style.cssText = 'position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:.5em;pointer-events:none;z-index:6;color:#fff6e0;font-family:var(--display,Georgia,serif);text-align:center;text-shadow:0 .06em .5em rgba(10,14,26,.8),0 0 1.4em rgba(10,14,26,.55)';
    const row = L.map((t, i) => { const e = document.createElement('div'); e.textContent = t; e.style.cssText = `opacity:0;transition:opacity 1s;letter-spacing:.06em;font-size:${L.length === 2 && i ? 'clamp(1.9rem,6vw,4.2rem)' : 'clamp(1.2rem,3vw,2.1rem)'}`; d.append(e); return e; }); document.body.append(d); d.getBoundingClientRect();
    for (const e of row) { e.style.opacity = 1; await this.wait(1.15); } await this.wait(1.5); d.style.transition = 'opacity 1s'; d.style.opacity = 0; setTimeout(() => d.remove(), 1100);
  }
  async title(end) {
    const d = document.createElement('div'), still = this.g.settings.v.reducedMotion; d.className = 'story-title'; d.setAttribute('role', 'img'); d.setAttribute('aria-label', 'Ringbound');
    d.style.cssText = 'position:fixed;inset:0;display:grid;place-content:center;justify-items:center;pointer-events:none;z-index:6;opacity:0;transition:opacity 1.6s;color:#fff6e0;font-family:var(--display,Georgia,serif);text-align:center;text-shadow:0 .06em .5em rgba(10,14,26,.75),0 0 1.4em rgba(10,14,26,.5)';
    d.innerHTML = `<svg viewBox="0 0 120 120" width="${end ? 74 : 92}" height="${end ? 74 : 92}" aria-hidden="true" style="margin-bottom:.6rem;filter:drop-shadow(0 2px 10px rgba(10,14,26,.6))"><path d="M74 14A48 48 0 1 0 104 42" fill="none" stroke="#fff6e0" stroke-width="7" stroke-linecap="round"/><circle cx="92" cy="25" r="4.6" fill="#ffcf6a"/></svg><div style="font-size:clamp(2.6rem,9vw,6.6rem);letter-spacing:.16em;margin-right:-.16em;line-height:1">Ringbound</div>${end ? '<div style="font-size:clamp(1rem,2.2vw,1.6rem);margin-top:1.2rem;letter-spacing:.04em">Thank you for knocking.</div>' : ''}`;
    document.body.append(d); d.getBoundingClientRect(); d.style.opacity = 1; if (end) d.querySelector('path').setAttribute('d', 'M60 12A48 48 0 1 0 60.01 12'); await this.wait(still ? 2.6 : end ? 6 : 4.2); d.style.opacity = 0; setTimeout(() => d.remove(), 1800);
  }
  fx(a, b) {
    const g = this.g, f = g.fx; if (a === 'quake') { f?.shake?.(1.1 * (g.settings.v.shake ?? 1), 2.2); g.audio?.play?.('quake', { gain: 0.9 }); return; }
    if (a === 'release') { const p = this.spot('arena_halo', V()); if (!p) return; const all = Object.keys(g.data.classes); for (let i = 0; i < 24; i++) this.later(i * 0.12, () => { const t = i * 2.39; f?.burst?.(new THREE.Vector3(p.x + Math.cos(t) * (4 + i * 0.7), p.y + 2 + i * 0.5, p.z + Math.sin(t) * (4 + i * 0.7)), { cls: all[i % 12] || 'light', size: 3, power: 1.4 }); }); f?.flash?.('#fff6e0', 0.6, 1.4); g.audio?.play?.('evolve', { gain: 1 }); return; }
    const p = this.spot(b, V()); if (p) { f?.burst?.(p, { cls: a, size: 2.4, power: 1.3 }); f?.shockwave?.(p, { cls: a, radius: 3 }); g.audio?.play?.('ring_open', { pos: p, gain: 0.9 }); }
  }
  later(s, f) { this.waits.push({ t: s, done: f }); }

  // ---------- who and where ----------
  actor(n) { const g = this.g; if (!n) return null; if (n === 'player' || n === 'you') return g.player; if (n === 'boss') return g.combat?.boss?.creature || this.S.goals.foe || null; if (n === 'ring') return (g.player.mode === 'creature' && g.player.body) || g.creatures?.companion || g.rings?.companion || g.player; return this.S.cast.get(n); }
  spot(n, out) { const a = this.actor(n); if (a) { const p = a.pos; return out.set(p.x, p.y + (a.height || 1.7) * 0.82, p.z); } if (n === 'halo') { const h = this.S.places.at('arena_halo'); return h ? out.set(h.x, h.y + 70, h.z) : null; } const q = this.S.places.at(n); return q ? out.set(q.x, q.y + 1.3, q.z) : null; }
  greet(id) { const n = this.S.cast.get(id), p = this.g.player; if (!n) return; this.S.cast.turn(n, p.pos); this.S.cast.busy(id, true); const dx = n.pos.x - p.pos.x, dz = n.pos.z - p.pos.z, d = Math.hypot(dx, dz); if (d > 0.01) { p.yaw = Math.atan2(dx, dz); if (p.walker) p.walker.yaw = p.yaw; } if (d < 1.15 && d > 0.01) { p.pos.x -= dx / d * (1.3 - d); p.pos.z -= dz / d * (1.3 - d); } p.humanoid?.lookAt?.(this.spot(id, V())); }

  /** Somebody speaks: they move their hands, and in a talk without camera orders the picture follows the speaker. */
  line(e) {
    if (!this.busy) return; const n = this.S.cast.get(e.who), who = n ? e.who : null; this.lines++; if (n) { this.S.cast.speak(n, e.text, this.partner === e.who || this.near(n)); }
    if (!n || this.cine) return; const s = this.shot; if (s && this.manual) { if (s.still || !s.near && s.t < s.secs || this.near(n) && this.inFrame(n)) return; } else if (!this.auto && !this.near(n)) return; // orders of the writer come first, but nobody speaks from outside the picture
    if (this.lastWho === who && s) { if (e.text.length > 84 && this.kind !== 'close') this.cam('close', who); return; } this.cam(this.lastWho ? 'close' : 'over', who); this.lastWho = who;
  }
  near(n) { return n.pos.distanceTo(this.g.player.pos) < 14; }
  /** Is this person inside the picture that is running, and near enough to be the one who speaks? */
  inFrame(n) { const s = this.shot, f = s.fov * Math.PI / 360 * 1.25, a = Math.atan2(s.look.x - s.from.x, s.look.z - s.from.z), dx = n.pos.x - s.from.x, dz = n.pos.z - s.from.z, d = Math.hypot(dx, dz); let b = Math.atan2(dx, dz) - a; b = Math.atan2(Math.sin(b), Math.cos(b)); return d < 7.5 && Math.abs(b) < f; }
  /** Somebody who speaks from far away or from behind a wall comes up to you. It happens in the moment of a cut, afterwards they walk home by themselves. */
  stage(n) {
    const S = this.S, W = this.g.world, me = this.g.player.pos; if (!n?.pos || !n.id || !S.cast.get(n.id) || (this.staged ||= new Set()).has(n.id) || this.cine || /sit|sleep|lie|bed/.test(n.doing || '')) return; this.staged.add(n.id); const dx = n.pos.x - me.x, dz = n.pos.z - me.z, d = Math.hypot(dx, dz); if (d > (this.speakers?.has(n.id) ? 60 : 14) || d < 0.3) return;
    const open = (x, z) => { if (!W.collide) return true; const L = Math.hypot(x - me.x, z - me.z), k = Math.ceil(L / 0.3); for (let i = 2; i <= k; i++) { A.set(me.x + (x - me.x) * i / k, me.y + 0.3, me.z + (z - me.z) * i / k); B.copy(A); W.collide(B, 0.2, 1.1); if (Math.hypot(A.x - B.x, A.z - B.z) > 0.02) return false; } return true; };
    if (d < 3.6 && open(n.pos.x, n.pos.z) || d < 2.4) return; const y0 = Math.atan2(dx, dz), others = [...S.cast.live.values()].filter((q) => q !== n && q.pos.distanceTo(me) < 5);
    for (const a of [0, 0.5, -0.5, 1, -1, 1.6, -1.6, 2.3, -2.3, 3.1]) { const x = me.x + Math.sin(y0 + a) * 2.1, z = me.z + Math.cos(y0 + a) * 2.1; if (others.some((q) => Math.hypot(q.pos.x - x, q.pos.z - z) < 1)) continue; const y = W.groundAt(x, me.y + 0.8, z); if (Math.abs(y - me.y) > 0.45 || !open(x, z)) continue; S.cast.put(n, V().set(x, y, z)); S.cast.busy(n.id, true); S.cast.turn(n, me); if (typeof n.yaw === 'number') n.yaw = Math.atan2(me.x - x, me.z - z); return; }
  }

  // ---------- camera ----------
  cam(kind, a, b, c) {
    if (kind === 'hold') { if (this.shot) this.shot.still = true; return; } const S = this.S, g = this.g, W = g.world; let secs = 0, p2 = null; for (const x of [b, c]) if (x !== undefined) { if (Number.isFinite(+x)) secs = +x; else p2 = x; } if (Number.isFinite(+a) && a !== undefined) { secs = +a; a = null; }
    const act = this.actor(a); if (['two', 'over', 'close', 'low'].includes(kind) && act && act !== g.player) { this.stage(act); if (kind !== 'close' && kind !== 'low') { const y = Math.atan2(act.pos.x - g.player.pos.x, act.pos.z - g.player.pos.z); if (act.pos.distanceTo(g.player.pos) < 9) { g.player.yaw = y; if (g.player.walker) g.player.walker.yaw = y; } } }
    const look = V(), from = V(), look2 = V(), from2 = V(), P = g.player.pos; let fov = 42; const dir = (yaw, side) => A.set(Math.sin(yaw + side), 0, Math.cos(yaw + side)); this.kind = kind; let axis = null;
    if (kind === 'boss') { const t = this.actor('boss') || act; if (!t) return; const h = t.height || 4, r = (t.radius || 1.5) + h * 1.1 + 3, y = Math.atan2(P.x - t.pos.x, P.z - t.pos.z); look.set(t.pos.x, t.pos.y + h * 0.25, t.pos.z); look2.set(t.pos.x, t.pos.y + h * 0.72, t.pos.z); from.set(t.pos.x + Math.sin(y - 0.7) * r * 0.8, t.pos.y + 0.9, t.pos.z + Math.cos(y - 0.7) * r * 0.8); from2.set(t.pos.x + Math.sin(y + 0.35) * r, t.pos.y + h * 0.55, t.pos.z + Math.cos(y + 0.35) * r); fov = 50; secs = secs || 4; }
    else if (kind === 'pan') { const s = S.places.at(a) || P; from.set(P.distanceTo(s) < 30 ? P.x : s.x, 0, P.distanceTo(s) < 30 ? P.z : s.z); from.y = (W.groundAt?.(from.x, (s.y ?? 0) + 3, from.z) ?? s.y) + 3.4; this.spot(p2 || 'halo', look2); const y = Math.atan2(look2.x - from.x, look2.z - from.z), d = Math.max(60, Math.hypot(look2.x - from.x, look2.z - from.z)); look.set(from.x + Math.sin(y + 1.35) * d, look2.y * 0.6 + from.y * 0.4, from.z + Math.cos(y + 1.35) * d); from2.copy(from).add(A.set(Math.sin(y), 0.22, Math.cos(y)).multiplyScalar(4)); fov = 54; secs = secs || 7; }
    else if (kind === 'wide') { if (!this.spot(a, look)) return; const s = S.places.at(a), r = a === 'halo' ? 0 : Math.min(26, (s?.r || 8) * 0.8 + 9); if (a === 'halo') { const y = Math.atan2(look.x - P.x, look.z - P.z); from.set(P.x - Math.sin(y + 0.5) * 6, P.y + 4.5, P.z - Math.cos(y + 0.5) * 6); from2.set(P.x - Math.sin(y + 0.2) * 2, P.y + 9, P.z - Math.cos(y + 0.2) * 2); fov = 40; } else { const y = Math.atan2(P.x - look.x, P.z - look.z) + 0.6; from.set(look.x + Math.sin(y) * r, look.y + r * 0.34, look.z + Math.cos(y) * r); from2.set(look.x + Math.sin(y - 0.25) * r * 0.86, look.y + r * 0.28, look.z + Math.cos(y - 0.25) * r * 0.86); fov = 48; } look2.copy(look); secs = secs || 4; }
    else { // one or two people
      const t = act || null; if (!t) { if (!this.spot(a, look)) return; const y = Math.atan2(P.x - look.x, P.z - look.z) + 0.5; from.set(look.x + Math.sin(y) * 2.3, look.y + 0.55, look.z + Math.cos(y) * 2.3); look2.copy(look); from2.copy(from).lerp(look, 0.18); secs = secs || 6; fov = 40; }
      else { const h = t.height || 1.75, head = this.spot(a, V()), yaw = t === g.player ? t.yaw : this.S.cast.yawOf?.(t) ?? t.yaw ?? 0; axis = V().set(Math.sin(yaw), 0, Math.cos(yaw));
        if (kind === 'low') { from.copy(head).add(dir(yaw, 0.6).multiplyScalar(2.6)); from.y = t.pos.y + 0.45; look.copy(head); look.y = t.pos.y + 0.7; from2.copy(from).add(A.set(0.3, 0.15, 0)); look2.copy(look); fov = 44; secs = secs || 5; }
        else if (kind === 'close' || t === g.player) { const k = Math.max(1, h / 1.75), side = this.flip ? -0.5 : 0.5; this.flip = !this.flip; from.copy(head).add(dir(yaw, side).multiplyScalar(1.75 * k)); from.y = head.y + 0.03; look.copy(head).add(A.set(Math.cos(yaw), 0, -Math.sin(yaw)).multiplyScalar(side * -0.24 * k)); look.y -= 0.05; from2.copy(from).lerp(head, 0.09); look2.copy(look); fov = 34; secs = secs || 9; }
        else { // 'two' shows both of you, 'over' looks past your shoulder
          C.set(t.pos.x - P.x, 0, t.pos.z - P.z); const d = Math.max(1.2, Math.min(8, C.length())); C.normalize(); axis.copy(C); const s = this.side ||= 1; B.set(C.z * s, 0, -C.x * s); const me = V().set(t.pos.x - C.x * d, t.pos.y, t.pos.z - C.z * d);
          if (kind === 'over') { from.copy(me).addScaledVector(C, -1.15).addScaledVector(B, 0.78); from.y = Math.max(me.y, P.y) + 1.72; look.copy(head).addScaledVector(B, 0.12); look.y -= 0.1; from2.copy(from).addScaledVector(C, 0.22); fov = 40; } else { D.lerpVectors(me, t.pos, 0.52); from.copy(D).addScaledVector(B, 1.7 + d * 0.72).addScaledVector(C, -0.5); from.y = D.y + 1.5; look.copy(D); look.y = D.y + 1.22; from2.copy(from).addScaledVector(B, -0.25); fov = 42; } look2.copy(look); secs = secs || 9; } } }
    if (axis && axis.lengthSq() > 0.5) this.side2(axis, look, from, look2, from2, fov);
    for (const [f, l] of [[from, look], [from2, look2]]) { if (kind !== 'wide' && kind !== 'pan') this.clear(l, f); const y = W.heightAt?.(f.x, f.z) ?? -1e9, fl = y + 0.35; if (f.y < fl && fl - f.y < 12) f.y = fl; }
    if (g.settings.v.reducedMotion) { from.lerp(from2, 0.6); look.lerp(look2, 0.6); from2.copy(from); look2.copy(look); }
    const glide = this.shot && (kind === 'close' || kind === 'over') ? 0 : 0; this.out = 0; this.shot = { from, look, from2, look2, fov, secs, t: 0, glide, near: !['wide', 'pan', 'boss'].includes(kind) }; void smooth;
  }
  /** A wall or a shelf that fills a part of the picture: the camera goes to the other side of the two if there is more room. */
  side2(u, look, from, look2, from2, fov) {
    const rate = (l, f) => { const q = f.clone(), L = f.distanceTo(l); this.clear(l, q); return this.room(l, q, fov) * (0.4 + 0.6 * Math.min(1, q.distanceTo(l) / Math.max(0.1, L))); }, turn = (f, l) => { const x = f.x - l.x, z = f.z - l.z, k = 2 * (x * u.x + z * u.z); return V().set(l.x + k * u.x - x, f.y, l.z + k * u.z - z); };
    const now = rate(look, from); if (now > 0.94) return; const other = turn(from, look); if (rate(look, other) > now + 0.08) { from2.copy(turn(from2, look2)); from.copy(other); }
  }
  /** 0..1: how much of the first metres in front of the lens is free, the edges of the picture too. */
  room(look, from, fov) {
    const W = this.g.world; if (!W.collide) return 1; const F = V().copy(look).sub(from), L = F.length(); if (L < 0.3) return 0; F.divideScalar(L); const h = Math.hypot(F.x, F.z) || 1, rx = -F.z / h, rz = F.x / h, wide = Math.tan(fov * Math.PI / 360) * Math.min(1.8, this.g.camera.aspect || 1.6), P = V(), Q = V(); let bad = 0, n = 0;
    for (const d of [0.3, 0.8, 1.4, 2.1]) { if (d > L - 0.45) break; for (const s of [-1, -0.55, 0, 0.55, 1]) { const w = s ? 1 : 1.6; P.copy(from).addScaledVector(F, d); P.x += rx * s * wide * d; P.z += rz * s * wide * d; P.y -= 0.1; Q.copy(P); W.collide(Q, 0.12, 0.35); n += w; if (Math.hypot(Q.x - P.x, Q.z - P.z) > 0.015) bad += w; } } return n ? 1 - bad / n : 1;
  }
  /** Pulls the camera in until nothing solid stands between it and the face it looks at. */
  clear(look, from) { const W = this.g.world; if (!W.collide) return; A.copy(from).sub(look); const L = A.length(); if (L < 0.1) return; A.divideScalar(L); let ok = 0.6; for (let t = 0.6; t <= L; t += 0.35) { B.copy(look).addScaledVector(A, t); B.y -= 0.1; C.copy(B); W.collide(C, 0.18, 0.5); if (Math.hypot(C.x - B.x, C.z - B.z) > 0.02) break; ok = t; } if (ok < L - 0.36) from.copy(look).addScaledVector(A, Math.max(0.7, ok - 0.1)); }
  update(dt) {
    for (let i = this.waits.length - 1; i >= 0; i--) { const w = this.waits[i]; w.t -= dt; if (w.t <= 0) { this.waits.splice(i, 1); w.done(); } }
    const s = this.shot, cam = this.g.camera; if (s) {
      if (!s.still) s.t += dt; const k = smooth(clamp(s.t / s.secs)); A.lerpVectors(s.from, s.from2, k); B.lerpVectors(s.look, s.look2, k); M.lookAt(A, B, UP); Q.setFromRotationMatrix(M); this.pos.copy(A); this.quat.copy(Q); this.fov = s.fov; this.set(cam, A, Q, s.fov);
    } else if (this.out > 0) { this.out = Math.max(0, this.out - dt / 0.7); const e = smooth(this.out); A.copy(cam.position).lerp(this.pos, e); Q.copy(cam.quaternion).slerp(this.quat, e); this.set(cam, A, Q, cam.fov + (this.fov - cam.fov) * e); }
  }
  set(cam, p, q, fov) { cam.position.copy(p); cam.quaternion.copy(q); const w = cam.aspect < 1.2 ? fov + (1.2 - cam.aspect) * 22 : fov; if (Math.abs(cam.fov - w) > 0.02) { cam.fov = w; cam.updateProjectionMatrix(); } cam.updateMatrixWorld(); }
}
