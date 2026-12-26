// The cinema of the game: plays the opening and the ending as films made of the game's own creatures, people and rings.
//   new Cinema(game): play(id, data, {ending, shots}) is what cine.js calls; playPrologue(game), playFinale(game, ending) start a film from anywhere
//   cinema.shot = the shot on screen now ({id, ...}) or null (the music listens to it)      cinema.peek(id, shot, times, columns) draws moments of one shot side by side, for checking
import * as THREE from 'three';
import { FilmPost } from './film/post.js';
import { CLOCK } from './film/stone.js';
import { Set3 } from './film/stage.js';
import { Screen } from './film/screen.js';

const FILMS = { prologue: () => import('./film/prologue.js'), finale: () => import('./film/finale.js') };
const now = () => performance.now();

export class Cinema {
  constructor(g) { this.g = g; this.on = false; this.shot = null; this.clock = CLOCK; }
  get low() { return this.g.quality?.name === 'low'; }
  get calm() { return !!this.g.settings?.v?.reducedMotion; }
  async data(id) { if (this.g.story?.cine?.load) return this.g.story.cine.load(id); return (this.files ||= {})[id] ||= await (await fetch(new URL(`./${id}.json`, import.meta.url))).json(); }
  async play(id, data, o = {}) {
    if (this.on) return; const D = data || (await this.data(id)), e = o.ending || this.g.story?.flags?.ending || 'come', shots = [...(o.shots || D.shots.filter((s) => !s.when || s.when === e))]; this.on = true; this.id = id; this.ending = e; const kit = (await FILMS[id]()).default; this.enter(D);
    try { await this.reel(shots, kit); } catch (err) { console.error('cinema: ' + (err?.stack || err)); } finally { await this.leave(); }
  }
  // ---- the hall: take the picture away from the game, and give everything back afterwards ----
  enter(D) {
    this.after = []; const g = this.g, U = g.ui, r = g.renderer; this.was = { post: g.post, paused: g.paused, enabled: g.input?.enabled, step: g.step, shadow: r.shadowMap.autoUpdate, manual: g.manual }; g.input?.unlock?.(); if (g.input) g.input.enabled = false; U?.cinematic?.(true); g.paused = true; const s = r.domElement; this.aspect = s.width / s.height; this.post = new FilmPost(r, g.quality); const me = this; this.hook = { size(w, h) { me.was.post?.size?.(w, h); me.post?.size(w, h); me.aspect = w / h; me.screen?.size(); }, render() { me.draw(); } }; g.post = this.hook;
    const old = g.step; this.wrap = (dt) => { old(dt); this.tick(dt); }; g.step = this.wrap; this.screen = new Screen(g, D, () => this.stop()); this.skip = false; this.sets = new Map(); this.now = null;
    this.draw(); if (U?.veil) U.veil.style.visibility = 'hidden'; // the black veil of the scene before lies over the picture: put it aside, the film is black by itself until it opens
  }
  async leave() {
    const g = this.g, w = this.was; for (const s of this.sets.values()) s.then?.((q) => q !== this.now && q?.dispose(), () => {}); this.hush(false); this.sets.clear(); const last = this.now; this.now = null; last?.dispose(); for (const f of this.after || []) f(); this.after = null; this.shot = null; try { await this.goHome?.(); } catch (e) { console.warn('cinema: ' + e.message); } this.goHome = null; if (g.post === this.hook) g.post = w.post; if (g.step === this.wrap) g.step = w.step; this.post.dispose(); this.post = null; this.tiny?.dispose(); this.tiny = null; this.screen.close(); this.screen = null; g.renderer.shadowMap.autoUpdate = w.shadow; g.renderer.setRenderTarget(null); g.paused = w.paused; if (g.input) g.input.enabled = w.enabled; g.ui?.cinematic?.(false); if (g.ui?.veil) g.ui.veil.style.visibility = ''; try { g.audio?.music?.(null); } catch (e) { /* no sound */ } this.on = false; this.was = null; this.wait?.(); this.wait = null;
  }
  stop() { this.skip = true; this.wait?.(); }
  /** Builds a shot on its own stage, once. */
  make(s, kit) {
    let p = this.sets.get(s.id); if (p) return p; const S = new Set3(this); S.shot = s; const f = kit[s.id] || kit.fallback; const t0 = now();
    p = (async () => { await f(S, s, this); if (!this.on) { S.dispose(); return null; } S.update(1 / 60); S.t = 0; const r = this.g.renderer, tm = r.toneMapping, rt = r.getRenderTarget(); if (!S.world) { r.toneMapping = THREE.NoToneMapping; r.setRenderTarget(this.post.raw); const c = r.compileAsync(S.scene, S.cam); r.setRenderTarget(rt); r.toneMapping = tm; await Promise.race([c, new Promise((k) => setTimeout(k, 4000))]); if (this.on) await this.warm(S); } S.ready = true; S.took = now() - t0; return S; })(); p.catch((e) => console.error('film ' + s.id + ': ' + (e?.stack || e))); this.sets.set(s.id, p); return p;
  }
  /** Shows a finished stage to the graphics card before anybody sees it, a few pieces per frame, so that no picture ever stumbles. */
  async warm(S) {
    const r = this.g.renderer, L = [], T = (this.tiny ||= new THREE.WebGLRenderTarget(16, 16, { type: THREE.HalfFloatType })), seen = new Set(); S.scene.traverse((o) => { if (o.isMesh || o.isPoints) L.push(o); }); S.scene.updateMatrixWorld(true); let i = 0; while (i < L.length && this.on && !S.dead) {
      if (this.now) await new Promise((k) => { const q = setTimeout(k, 120); requestAnimationFrame(() => { clearTimeout(q); k(); }); }); if (!this.on || S.dead) return; let n = 0; const from = i; while (i < L.length && (n < (this.now ? 30000 : 1e9) || i === from)) { const o = L[i++]; n += o.geometry.attributes.position?.count || 0; for (const m of [].concat(o.material)) for (const k of ['map', 'normalMap', 'emissiveMap', 'roughnessMap']) { const t = m[k]; if (t && !seen.has(t)) { seen.add(t); if (t.image) { r.initTexture(t); n += 9000; } } } }
      const hid = [], mask = L.map((o) => o.layers.mask), cull = L.map((o) => o.frustumCulled); S.scene.traverse((o) => { if (!o.visible) { o.visible = true; hid.push(o); } }); L.forEach((o, k) => { o.frustumCulled = false; if (k < from || k >= i) o.layers.mask = 0; }); const tm = r.toneMapping, rt = r.getRenderTarget(), ac = r.autoClear, sa = r.shadowMap.autoUpdate; r.toneMapping = THREE.NoToneMapping; r.autoClear = true; r.shadowMap.autoUpdate = true; r.setRenderTarget(T); try { r.render(S.scene, S.cam); } finally { r.setRenderTarget(rt); r.toneMapping = tm; r.autoClear = ac; r.shadowMap.autoUpdate = sa; L.forEach((o, k) => { o.layers.mask = mask[k]; o.frustumCulled = cull[k]; }); for (const o of hid) o.visible = false; }
    }
  }
  async reel(shots, kit) {
    const g = this.g; this.shots = shots; this.kit = kit; this.all = 0; g.audio?.music?.(this.id); await kit.before?.(this, shots); this.screen.title(null);
    for (let i = 0; i < shots.length && !this.skip; i++) {
      const s = shots[i]; let S = null; const p = this.make(s, kit); p.then(() => { for (const k of [1, 2]) if (shots[i + k] && this.on && !this.skip) this.make(shots[i + k], kit); }, () => {}); this.linger = true; try { S = await p; if (!i && shots[1] && !this.skip) await this.make(shots[1], kit).catch(() => {}); /* the first two pictures are ready before the curtain opens */ } catch (e) { continue; } if (!S || this.skip) break; let old = this.now; if (kit.between && old?.travel && S.travel) { await kit.between(this, old, S, s); old = null; } else { await this.open(S); if (old?.travel && kit.keep) kit.keep(this, old); } if (this.skip) break; this.linger = false;
      this.show(S, s, i); if (old) { this.sets.delete(old.shot.id); if (!old.stays) old.dispose(); } if (!S.travel && shots[i + 1]) this.make(shots[i + 1], kit).then((N) => N && this.on && !this.skip && this.now === S && this.open(N), () => {}); await new Promise((k) => { this.wait = k; }); this.wait = null;
    }
    if (this.skip) await this.fade(0.45); else if (this.now?.lastFade !== 0) await this.fade(this.now?.lastFade ?? 1.2);
  }
  /** The last things a shot needs before it can be seen (going to a place in the world, for example). Once. */
  open(S) { return (S.opened ||= Promise.resolve(S.begin?.()).catch((e) => console.error('film ' + S.shot?.id + ': ' + (e?.stack || e)))); }
  fade(sec) { this.dark = { t: 0, sec }; this.screen?.quiet(sec); return new Promise((k) => { this.wait = k; }); }
  show(S, s, i) {
    const x = S.in || {}; this.post.keep(this.now ? x.kind || 'melt' : 'none', x); this.cross = { t: 0, sec: this.calm ? Math.max(0.8, x.secs || 1) : x.secs || 1.1, kind: x.kind }; if (this.calm && x.kind && x.kind !== 'cut') this.post.mix.kind.value = 3; this.now = S; this.shot = s; this.i = i; this.t = 0; this.said = 0; this.rung = 0; this.post.look(S.lookO); this.post.sun = S.sunAt || null; this.told = false; this.hush(false); tell(this.g, s.tune || s.id);
  }
  /** Real silence: the music goes down to nothing until the next picture. */
  hush(on) { if (this.peeking || !!this.still === !!on) return; this.still = on; try { this.g.audio?.mixer?.hold?.('music', on ? 0.0001 : 1); } catch (e) { /* no sound */ } }
  /** Changes the picture inside one shot, through a ring: call it, then change the stage. */
  flip(kind, x = {}) { if (this.peeking || !this.post) return; this.post.keep(kind, x); if (this.calm && kind !== 'cut') this.post.mix.kind.value = 3; this.cross = { t: 0, sec: x.secs || 1, kind }; }
  // ---- one frame ----
  tick(dt) {
    if (!this.on) return; this.screen.update(dt); const S = this.now; if (!S) return; CLOCK.value += dt; this.all += dt; const s = this.shot; this.t += dt; try { S.update(dt); } catch (e) { if (!S.broken) console.error('film ' + s.id + ': ' + (e?.stack || e)); S.broken = true; }
    const L = s.say || []; while (this.said < L.length && L[this.said].at <= this.t) { this.screen.say(L[this.said].text, L[this.said + 1] ? L[this.said + 1].at - L[this.said].at : s.secs - L[this.said].at + 0.4, S.sayAt); S.spoke = this.t; this.said++; } const R = s.sound || []; while (this.rung < R.length && R[this.rung].at <= this.t) { const q = R[this.rung++]; try { this.g.audio?.play?.(q.name, { gain: q.gain ?? 0.7 }); } catch (e) { /* no sound */ } }
    const X = this.cross; if (X) { X.t += dt; const k = Math.min(1, X.t / X.sec); this.post.mix.k.value = k; if (k >= 1) this.cross = null; } const nx = this.shots?.[this.i + 1]; if (nx && !this.told && this.t > (S.secs || s.secs) - AHEAD) { this.told = true; tell(this.g, nx.tune || nx.id); } const D = this.dark; if (D) { D.t += dt; const k = Math.min(1, D.t / D.sec); this.post.o.dark.value = k; if (k >= 1) { this.dark = null; this.wait?.(); } } else if (this.t >= (S.secs || s.secs) && !this.linger) { this.wait?.(); }
  }
  draw() { const S = this.now, r = this.g.renderer; if (!S) { r.setRenderTarget(null); r.setClearColor(0x000000, 1); r.clear(); return; } r.shadowMap.autoUpdate = true; S.fit?.(); this.post.render(S.scene, S.cam, S.own); }

  // ---- for checking: moments of one shot side by side ----
  async peek(id, shot, times, cols = 3, o = {}) {
    this.peeking = true; const D = await this.data(id), s = D.shots.find((q) => q.id === shot) || { id: shot, secs: 10 }; this.on = true; this.id = id; this.ending = o.ending || s.when || 'come'; const kit = (await FILMS[id]()).default; this.enter(D); const t0 = now(), S = await this.make(s, kit); await this.open(S); const made = Math.round(now() - t0), c = this.g.renderer.domElement, W = o.w || Math.round(1200 / cols), H = Math.round((W * c.height) / c.width), rows = Math.ceil(times.length / cols), cv = document.createElement('canvas'); cv.width = W * cols; cv.height = H * rows; const x = cv.getContext('2d'); this.show(S, s, 0); this.cross = null; this.post.mix.kind.value = 0; let t = 0; const info = []; times.forEach(() => 0);
    for (let n = 0; n < times.length; n++) { while (t < times[n]) { const d = Math.min(1 / 24, times[n] - t + 1e-4); this.g.step(d); t += d; } const a = now(); this.draw(); x.drawImage(c, (n % cols) * W, Math.floor(n / cols) * H, W, H); info.push(Math.round(now() - a)); await new Promise((k) => setTimeout(k, 0)); } const mem = this.g.renderer.info; const out = { made, draw: info, calls: mem.render.calls, tris: mem.render.triangles }; await this.leave(); this.peeking = false; cv.style.cssText = 'position:fixed;left:0;top:0;z-index:99999;width:100vw'; document.body.append(cv); return out;
  }
}
const AHEAD = 1.5; // the music needs this long to turn the page, so it hears about the next picture before the cut
const tell = (g, id) => { try { g.audio?.section?.(id); } catch (e) { /* no sound */ } };
const of = (g) => (g.cinema instanceof Cinema ? g.cinema : (g.cinema = new Cinema(g)));
export const playPrologue = (game) => of(game).play('prologue');
export const playFinale = (game, ending) => of(game).play('finale', null, { ending });
