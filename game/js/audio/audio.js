// The ears of the game. Sound is drawn in code by a helper thread (worker.js), kept in a bank, and played here: near or far, left or right, in the echo of the place.
// Others may call: play(name, {pos, gain, rate, cls, id, stage}), loop(name, {pos, gain}) -> stop, music(mood, {phase}), section(name) for the story pieces. Most of it happens by itself from the events on game.bus (listen.js).
import { Mixer } from './mixer.js';
import { Bank } from './bank.js';
import { Music } from './music.js';
import { Conductor } from './conductor.js';
import { Around } from './around.js';
import { listen } from './listen.js';
import { resolve, loopOf, REACH } from './names.js';
import { BOOKED } from './voicebook.js';
import { clamp, hash } from './dsp.js';
const TONES = /^s:(ring_win|ring_won|ring_get|level_up|quest_|item|piece|backpack|lore|region|save|catch|record|build_done|cook_done|sleep|wake|safe|evolve|forge_done|bond|happy|great_ring|swap_in|ui_ok|ui_back|ui_open|ui_close|perfect_dodge|form|start|shrine|gate_open|rare|whistle|trick|hint)/;
const STAGE = [1.5, 1.42, 1.2, 1, 0.92, 0.85];
const SAID = { idle: 0, sleep: 0, call: 1, happy: 1, hit: 2, attack: 3, roar: 4, faint: 5 };

export class Sound {
  constructor(game) { this.g = game; this.on = false; this.ctx = null; this.live = []; this.loops = new Set(); this.due = []; this.soon = []; this.when = new Map(); this.done = new Map(); this.said = new Map(); this.ear = { x: 0, y: 0, z: 0, rx: 1, rz: 0, fx: 0, fz: -1 }; this.offs = []; this.unknown = new Set(); this.wantMusic = null; this.t = 0; this.lastCast = null; this.heavyAt = -1; this.frame = 0; }

  async init() {
    const g = this.g; this.low = g.quality?.name === 'low'; this.max = this.low ? 22 : 40; this.conductor = new Conductor(this); this.around = new Around(this); this.offs.push(...listen(this));
    const go = () => { if (!this.on) this.start(); else if (this.ctx.state === 'suspended' && !document.hidden) this.ctx.resume(); }; const E = ['pointerdown', 'pointerup', 'keydown', 'touchend']; for (const e of E) addEventListener(e, go, { capture: true, passive: true }); this.offs.push(() => { for (const e of E) removeEventListener(e, go, { capture: true }); });
    const hide = () => { if (!this.ctx) return; if (document.hidden) this.ctx.suspend(); else this.ctx.resume(); }; document.addEventListener('visibilitychange', hide); this.offs.push(() => document.removeEventListener('visibilitychange', hide));
  }
  /** The browser allows sound only after a first key or click; until then everything here stays quiet and costs nothing. */
  start(ctx = null, sync = null) {
    if (this.on) return; try { this.ctx = ctx || new (window.AudioContext || window.webkitAudioContext)({ latencyHint: 'interactive' }); } catch (e) { return; } this.on = true; if (this.ctx.state === 'suspended' && !ctx) this.ctx.resume?.();
    this.bank = new Bank(this.ctx, { limit: this.low ? 100e6 : 130e6, workers: this.low ? 1 : 2, sync }); this.mixer = new Mixer(this.ctx, { bank: this.bank }); this.bank.keep = new Set(); this.score = new Music(this.mixer, this.bank, { maxVoices: this.low ? 34 : 60 }); this.sizes(); this.mixer.settings(this.g.settings?.v || {});
    const first = ['ui_ok', 'ui_back', 'ui_open', 'ui_close', 'ui_move', 'ui_tab', 'item', 'denied'].map((n) => 's:' + n); for (const k of first) this.bank.keep.add(k); this.bank.want(first, 7); const body = []; for (let v = 0; v < 3; v++) body.push(`s:hit:${v}`, `s:swing:${v}`); for (let v = 0; v < 4; v++) body.push(`s:step:${this.ground()}:0:${v}`); body.push('s:hit_heavy:0', 's:hit_heavy:1', 's:jump', 's:land', 's:dodge', 's:guard_up', 's:guard:0', 's:perfect_dodge', 's:perfect', 's:ring_throw', 's:ring_catch', 's:ring_select', 's:faint', 's:stagger'); this.bank.want(body, 2); for (const L of this.loops) L.open?.(); this.conductor.wake(); this.ready();
  }
  /** Draws what the three rings at hand will need, so that nothing is late in the first fight. */
  ready() { if (!this.on) return; const R = this.g.rings, seen = new Set(); for (const uid of R?.equipped || []) { const r = R.owned?.find?.((q) => q.uid === uid), d = r && this.g.data.byId[r.id]; if (d) this.prepare(d, 1, seen, true); } }
  prepare(d, prio = 2, seen = new Set(), mine = false) { // everything one creature can sound like in a fight
    if (!d || !this.on) return; const c = d.cls, K = [`v:${d.id}:attack`, `v:${d.id}:hit`, `v:${d.id}:call`, `v:${d.id}:roar`, `v:${d.id}:faint`]; if (!seen.has(c)) { seen.add(c); K.push(`s:hit:${c}:0:0`, `s:hit:${c}:0:1`, `s:hit:${c}:0:2`, `s:hit:${c}:1:0`, `s:hit:${c}:2:0`); if (mine) K.push(`s:tf:swell:${c}`, `s:tf:land:${c}`, `s:tf:flow:${c}`, `s:tf:back:${c}`, `s:open:${c}`); } for (const m of [...(d.moves || []), d.finisher]) if (m?.kind) K.push(`s:cast:${m.kind}:${c}`); this.bank.want(K, prio);
  }
  sizes() { const m = {}; for (const c of this.g.data?.creatures || []) m[c.id] = c.size; this.bank.tell?.(m); }

  // ---------- the three doors ----------
  play(name, o = {}) {
    if (!this.on || typeof name !== 'string') return null; this.seen(name); const L = resolve(name, o || {}, this); if (!L) { this.unknown.add(name); return null; }
    for (const [key, kind, gain = 1, rate = 1, own] of L) this.fire(key, kind, { pos: o.pos, gain: gain * (own ? 1 : clamp(o.gain ?? 1, 0, 2)), rate: rate * (own ? 1 : clamp(o.rate ?? 1, 0.3, 3)) }); this.special(name); return true;
  }
  loop(name, o = {}) {
    const d = loopOf(String(name)); if (!d) { this.unknown.add('loop ' + name); return () => {}; } const [key, bus, base, far] = d, L = { key, pos: o.pos, gain: o.gain ?? 1, rate: o.rate ?? 1, src: null }; const self = this;
    L.open = () => {}; L.tick = (now) => { const [g, pan] = self.place(L.pos, o.far || far), w = g * base * L.gain; if (!L.src) { if (w < 0.02) return; const e = self.bank.get(key, 3); if (!e) return; const c = self.ctx, s = c.createBufferSource(); s.buffer = e.buffer; s.loop = true; if (e.loop) { s.loopStart = e.loop[0]; s.loopEnd = e.loop[1]; } s.playbackRate.value = L.rate; L.g = c.createGain(); L.g.gain.value = 0; L.p = c.createStereoPanner(); s.connect(L.g); L.g.connect(L.p); L.p.connect(self.mixer.bus[bus]); s.start(now, Math.random() * (e.loop ? e.loop[1] : 1)); L.src = s; } if (Math.abs(w - (L.w ?? -1)) > 0.004) { L.w = w; L.g.gain.setTargetAtTime(w, now, 0.12); } if (Math.abs(pan - (L.pan ?? 9)) > 0.02) { L.pan = pan; L.p.pan.setTargetAtTime(pan, now, 0.08); } if (w < 0.004) { if ((L.quiet = (L.quiet || 0) + 1) > 240) L.close(0.1); } else L.quiet = 0; };
    L.close = (f = 0.35) => { const s = L.src; if (!s) return; L.src = null; L.w = L.pan = undefined; L.quiet = 0; const t = self.ctx.currentTime; L.g.gain.cancelScheduledValues(t); L.g.gain.setTargetAtTime(0, t, f / 3); s.stop(t + f + 0.1); const a = L.g, b = L.p; s.onended = () => { s.disconnect(); a.disconnect(); b.disconnect(); }; };
    this.loops.add(L); const stop = () => { L.close(); this.loops.delete(L); }; stop.set = (q) => { if (q.gain !== undefined) L.gain = q.gain; if (q.pos) L.pos = q.pos; if (q.rate !== undefined && q.rate !== L.rate) { L.rate = q.rate; L.src?.playbackRate.setTargetAtTime(q.rate, self.ctx.currentTime, 0.1); } }; return stop;
  }
  music(mood, o = {}) { this.conductor?.ask(mood, o); }
  /** The scenes of the two story pieces: music('prologue') then section('golden'); music('finale') then section('home'). Gives the seconds until the change is heard. */
  section(name) { return this.conductor?.section(name) || 0; }
  /** Someone is talking: everything else steps back a little. */
  duck(on) { if (this.on) this.mixer.hold('amb', on ? 0.7 : 1); if (this.conductor) { this.conductor.state.talk = !!on; this.conductor.clock = 0; } }
  stop() { this.conductor?.ask('silence'); }

  // ---------- what depends on the moment ----------
  who(pos, r = 2.2) { if (!pos) return null; const L = this.g.creatures?.list || [], b = this.g.player?.body; if (b && b.pos === pos) return b; let n = null, d = r * r; for (const c of L) { if (c.pos === pos) return c; const q = (c.pos.x - pos.x) ** 2 + (c.pos.y - pos.y) ** 2 + (c.pos.z - pos.z) ** 2; if (q < d) { d = q; n = c; } } if (n) return n; const p = this.g.player; if (b && p && (pos === p.pos || (b.pos.x - pos.x) ** 2 + (b.pos.z - pos.z) ** 2 < 4)) return b; return null; }
  clsAt(pos) { const c = this.who(pos); return c?.data?.cls || c?.cls || null; }
  cls() { const R = this.g.rings, b = this.g.player?.body, r = R?.owned?.find?.((q) => q.uid === R.equipped?.[R.active]); return b?.data?.cls || (r && this.g.data.byId[r.id]?.cls) || 'light'; }
  weight(o) { return this.t - this.heavyAt < 0.12 ? 2 : o.gain && o.gain < 0.55 ? 0 : 1; }
  ground(given, pos) { const G = { snow: 'snow', ice: 'ice', sand: 'sand', dune: 'sand', salt: 'sand', grass: 'grass', moss: 'grass', meadow: 'grass', leaves: 'leaves', litter: 'leaves', forest: 'leaves', mud: 'mud', swamp: 'mud', wet: 'mud', water: 'water', stone: 'stone', rock: 'stone', cobble: 'stone', road: 'stone', tile: 'stone', brick: 'stone', wood: 'wood', plank: 'wood', deck: 'wood', metal: 'metal', iron: 'metal', ash: 'ash', lava: 'ash', cinder: 'ash', dirt: 'dirt', path: 'dirt', earth: 'dirt', gravel: 'dirt', cloud: 'snow', glass: 'ice', crystal: 'ice', bridge: 'wood', roof: 'stone' }; let k = given; const w = this.g.world, p = pos || this.g.player?.pos; if (!k && p) { if (w?.waterAt && w.waterAt(p.x, p.z) > p.y + 0.12) return 'water'; k = w?.surfaceAt?.(p.x, p.z); } return G[k] || { Frostmantle: 'snow', Cinderhorn: 'ash', 'Sunscar Desert': 'sand', Mirefen: 'mud', Elderwood: 'leaves', Cogspire: 'metal', Lanternport: 'stone', 'The Old Empire': 'stone', Hollowdeep: 'stone' }[this.around?.region] || 'grass'; }
  /** The gesture of an attack in the matter of its class. combat asks for the kind first and the class right after, so the kind waits a moment for its class. */
  cast(kind, cls, o) { const c = cls || (this.lastCast && this.t - this.lastCast.t < 4 && this.lastCast.kind === kind ? this.lastCast.cls : null) || this.clsAt(o.pos); if (!c) return null; this.castT = this.t; return [[`s:cast:${kind}:${c}`, 'cast', 1, 0.96 + Math.random() * 0.08]]; }
  castClass(cls, o) { return this.t - (this.castT ?? -9) < 0.12 ? [] : [[`s:cast:bolt:${cls}`, 'cast', 1, 1]]; }
  voiceFor(o, call, rate = 1) { // [[key, kind, gain, rate]] for the creature meant by an id or standing at that place
    const c = this.who(o.pos), id = o.id && BOOKED[o.id] ? o.id : c?.id || (o.cls ? `${o.cls}_01` : null); if (!id || !BOOKED[id]) return []; if (!this.may(c || id, call)) return []; const k = STAGE[clamp(o.stage || c?.stage || 3, 0, 5)] * (0.98 + Math.random() * 0.04) * (0.96 + 0.08 * ((hash(String(c?.uid || c?.serial || id)) >>> 0) % 100) / 100); return [[`v:${id}:${call}`, call === 'roar' ? 'roar' : 'voice', 1, rate * k * clamp(o.rate && o.rate !== 1 ? Math.pow(o.rate, 0.35) : 1, 0.7, 1.4)]];
  }
  /** One throat, one call at a time: a stronger feeling may cut in, a weaker one waits. */
  may(who, call) { const s = this.said.get(who), k = SAID[call] ?? 1; if (s && this.t < s.until && k <= s.k) return false; this.said.set(who, { k, until: this.t + (call === 'hit' ? 0.5 : call === 'attack' ? 0.7 : 1.4) }); if (this.said.size > 80) for (const [w, q] of this.said) if (q.until < this.t - 4) this.said.delete(w); return true; }
  say(c, call, o = {}) { if (!this.on || !c) return; const id = c.id || c.data?.id; if (!BOOKED[id]) return; const L = this.voiceFor({ id, pos: c.pos, stage: c.stage, ...o }, call, o.pitch || 1); for (const [key, kind, g, r] of L) this.fire(key, kind, { pos: c.pos, gain: g * (o.gain ?? 1), rate: r }); }
  animal(kind, o) { const w = this.g.data.wildlife?.[kind] || this.g.data.wildlife?.kinds?.[kind] || {}, t = `${kind} ${w.voice || ''} ${w.like || ''} ${w.plan || ''} ${w.group || ''} ${w.body || ''} ${w.move || ''}`.toLowerCase(), id = BOOKED[w.voice] ? w.voice : /frog|toad|croak/.test(t) ? 'frog' : /fish|eel|carp|trout|crab|snail|shell/.test(t) ? null : /duck|goose|water ?bird|swim/.test(t) ? 'duck' : /fowl|hen|bird|quail|grouse|peck/.test(t) ? 'fowl' : /hare|hop|rabbit/.test(t) ? 'hare' : /hog|boar|pig|root/.test(t) ? 'hog' : /goat|climb|sheep/.test(t) ? 'goat' : 'deer'; if (id === 'frog') return [[`a:croak:${Math.floor(Math.random() * 3)}`, 'voice', 1.6, 0.9 + Math.random() * 0.2]]; if (!id) return [[`s:fish_splash:${Math.random() < 0.5 ? 0 : 1}`, 'work', 0.8, 1]]; return [[`v:${id}:${o.call || 'idle'}`, 'voice', 0.8, (o.rate || 1) * (0.9 + ((hash(kind) >>> 0) % 40) / 100)]]; }
  special(name) { // a few sounds move the whole desk
    if (name === 'victory') { this.conductor.ask('victory'); return; } if (name === 'loss') { this.conductor.lose(); return; }
    const m = this.mixer; if (/^transform_(land|form)/.test(name)) { this.hush('tf:swell', 0.05); m.duck('music', 0.32, 1.3, 1.4); m.duck('amb', 0.4, 1, 1.5); } else if (/^transform_(?!start|end|flow|back)/.test(name)) m.duck('music', 0.5, 1.6, 0.8); else if (/^(boss_roar|boss_rage|great_ring|gate_open|raid_horn|horn|night_fall)/.test(name)) m.duck('music', 0.42, 1.1, 1.2); else if (/^perfect|^reaction_/.test(name)) m.duck('music', 0.6, 0.25, 0.7); else if (/^(level_up|ring_wo?n|quest_done|quest_start|piece|evolve_land|evolve|safe|sleep|wake|catch|record)$/.test(name)) m.duck('music', 0.45, 1.3, 1.6);
  }
  hush(part, f = 0.2) { const t = this.ctx.currentTime; for (const v of this.live) if (v.key.includes(part) && !v.dying) this.kill(v, t, f); }

  // ---------- one sound into the air ----------
  seen(name) { this.done.set(name, this.t); const f = name.split('_')[0]; if (f !== name) this.done.set(f + '_', this.t); }
  /** For events that some system may already have given a sound of its own: waits two frames and plays only if nobody did. */
  later(names, name, o) { if (this.on) this.soon.push({ names, name, o: o?.pos ? { ...o, pos: { x: o.pos.x, y: o.pos.y, z: o.pos.z } } : o, t: this.t, n: 2 }); }
  place(pos, far) { // -> [loudness, left-right, how dull, metres]
    if (!pos) return [1, 0, 0, 0]; const e = this.ear, x = pos.x - e.x, y = pos.y - e.y, z = pos.z - e.z, d = Math.sqrt(x * x + y * y + z * z), q = d / far; const g = q > 14 ? 0 : 1 / (1 + Math.pow(q, 1.7)) * clamp((14 - q) / 5), side = (x * e.rx + z * e.rz) / (d + 0.001), P = this.P || (this.P = [0, 0, 0, 0]); P[0] = g; P[1] = clamp(side * Math.min(1, d / 5) * 0.82, -1, 1); P[2] = clamp((q - 0.8) / 7); P[3] = d; return P;
  }
  fire(key, kind = 'small', o = {}, late) {
    if (!this.on) return null; const R = REACH[kind] || REACH.small, P = this.place(o.pos, R[0]), near = P[0], pan = P[1], dull = P[2], d = P[3], g = near * (o.gain ?? 1) * R[3], c = this.ctx, now = c.currentTime; if (g < 0.012) return null;
    const last = this.when.get(key) || -1; if (now - last < 0.03) return null; const e = this.bank.get(key, 4 + R[1]); if (!e) { if (this.due.length < 24) this.due.push({ key, kind, o: { ...o, pos: o.pos && { x: o.pos.x, y: o.pos.y, z: o.pos.z } }, until: this.t + (late ?? (kind === 'sting' ? 1.6 : kind === 'ui' ? 0.35 : kind === 'step' ? 0 : kind === 'voice' || kind === 'roar' ? 0.4 : 0.22)) }); return null; } this.when.set(key, now); if (this.when.size > 600) this.when.clear();
    let n = 0, weak = null; for (const v of this.live) { if (v.kind === kind && !v.dying) n++; if (!v.dying && (!weak || v.prio + v.g < weak.prio + weak.g)) weak = v; } if (n >= R[2]) { let old = null; for (const v of this.live) if (v.kind === kind && !v.dying && (!old || v.at < old.at)) old = v; if (old) this.kill(old, now, 0.04); } else if (this.live.length >= this.max) { if (!weak || weak.prio + weak.g > R[1] + g) return null; this.kill(weak, now, 0.03); }
    const s = c.createBufferSource(), a = c.createGain(), p = c.createStereoPanner(), v = { key, kind, prio: R[1], g, at: now, s, a, p }; s.buffer = e.buffer; let rate = o.rate || 1; if (TONES.test(key)) rate *= this.tuneTo(); s.playbackRate.value = clamp(rate, 0.25, 4); if (o.loop && e.loop) { s.loop = true; s.loopStart = e.loop[0]; s.loopEnd = e.loop[1]; } a.gain.value = g; p.pan.value = pan; let head = s; if (dull > 0.04) { const f = (v.f = c.createBiquadFilter()); f.type = 'lowpass'; f.Q.value = 0.4; f.frequency.value = 18000 * Math.pow(0.035, dull); s.connect(f); head = f; }
    const voice = kind === 'voice' || kind === 'roar', bus = kind === 'ui' || kind === 'talk' || kind === 'sting' ? 'ui' : voice ? 'voice' : kind === 'far' ? 'amb' : 'sfx'; head.connect(a); a.connect(p); p.connect(this.mixer.bus[bus]); if (o.pos) { const w = (0.16 + 0.55 * d / (d + 26)) * (this.wet ?? 1) * (kind === 'step' ? 0.5 : 1); if (w > 0.03) { v.r = c.createGain(); v.r.gain.value = w; p.connect(v.r); v.r.connect(this.mixer.roomIn); } } else if (kind === 'sting') { v.r = c.createGain(); v.r.gain.value = 0.22; p.connect(v.r); v.r.connect(this.mixer.hall); }
    s.onended = () => { const i = this.live.indexOf(v); if (i >= 0) this.live.splice(i, 1); s.disconnect(); a.disconnect(); p.disconnect(); v.f?.disconnect(); v.r?.disconnect(); }; s.start(o.at || now); this.live.push(v); return v;
  }
  kill(v, t, f) { v.dying = true; v.a.gain.cancelScheduledValues(t); v.a.gain.setTargetAtTime(0, t, f / 3); try { v.s.stop(t + f + 0.02); } catch (e) { /* ended */ } }
  /** Small tunes are drawn on D, G or A without a third, and are shifted to sit in the key that is playing. */
  tuneTo() { const d = this.score?.deck; if (!d || d.stopAt) return 1; const pc = (d.R?.S?.P?.tonic ?? d.P.tonic ?? 62) + (d.up || 0); let b = 9; for (const h of [2, 7]) { const s = ((((pc - h) % 12) + 18) % 12) - 6; if (Math.abs(s) < Math.abs(b)) b = s; } return Math.pow(2, b / 12); }

  update(dt) {
    this.t += dt; this.frame++; if (!this.on) { this.conductor?.update(dt); if (this.soon.length) this.soon.length = 0; return; } const g = this.g, now = this.ctx.currentTime;
    this.mixer.settings(g.settings?.v || {}); this.hear(); for (let i = 0; i < this.soon.length; i++) { const q = this.soon[i]; if (--q.n > 0) continue; this.soon.splice(i--, 1); let had = false; for (const n of q.names) if (q.t - (this.done.get(n) ?? -9) < 0.2) had = true; if (!had) this.play(q.name, q.o || {}); }
    for (let i = 0; i < this.due.length; i++) { const q = this.due[i], e = this.bank.have.has(q.key); if (e || this.t > q.until) { this.due.splice(i--, 1); if (e) this.fire(q.key, q.kind, q.o); } }
    this.conductor.update(dt); this.around.update(dt); this.score.update(); this.bank.update(); for (const L of this.loops) L.tick(now);
  }
  hear() { // the ear is between the camera and the player: you hear what you see, and what is near you
    const m = this.g.camera?.matrixWorld?.elements, p = this.g.player?.pos, e = this.ear; if (!m) return; const k = p && !this.around.title ? 0.62 : 0; e.x = m[12] + ((p?.x ?? 0) - m[12]) * k; e.y = m[13] + ((p ? p.y + 1.4 : 0) - m[13]) * k; e.z = m[14] + ((p?.z ?? 0) - m[14]) * k; const l = Math.hypot(m[0], m[2]) || 1; e.rx = m[0] / l; e.rz = m[2] / l; e.fx = -m[8]; e.fz = -m[10];
  }
  /** For tests and for the settings page. */
  get info() { return { on: this.on, state: this.ctx?.state, live: this.live.length, music: this.score?.playing, notes: this.score?.voices, bank: this.bank?.have.size, mb: +((this.bank?.bytes || 0) / 1e6).toFixed(1), waiting: this.bank?.queue.size, room: this.mixer?.room, unknown: [...this.unknown], beds: this.around?.names?.() }; }
  dispose() { for (const f of this.offs) f(); this.offs.length = 0; for (const L of this.loops) L.close(0.01); this.loops.clear(); this.around?.dispose(); this.score?.dispose(); this.bank?.dispose(); this.ctx?.close?.(); this.on = false; }
}
