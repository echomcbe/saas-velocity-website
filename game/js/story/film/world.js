// The real places of the game as a film stage. The world keeps its own light, weather and grass; the film brings the camera and the actors.
import * as THREE from 'three';
import { Flare, Motes } from './motes.js';
import { ease, soft, span, mix } from './stage.js';

const A = new THREE.Vector3(), B = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0);
export const alive = (g) => !!(g.world?.sky && g.world.teleport && g.story?.places?.at && !g.query?.get('flat'));

/** Borrows the world for one shot and gives everything back. */
export class Place {
  /** Everything that is not the land itself steps aside for a while: townsfolk, wild ones, the player. Lamps stay, because taking one away would make the graphics card build every surface again. */
  static hide(film, player) { const g = film.g, W = g.world, H = (film.hidden ||= new Set()), keep = new Set([W.sky?.dome, W.ground?.mesh, W.ocean, W.inland?.group, W.vapour?.mesh, W.hollow?.group, W.fall?.group, W.places?.root, W.flora?.group]); for (const o of g.scene.children) { if (keep.has(o) || !o.visible || o.isLight || o.name === 'small life' || o.userData.film || (player && o === g.player?.root)) continue; let lamp = false; o.traverse((q) => { if (q.isLight) lamp = true; }); if (!lamp) { o.visible = false; H.add(o); } } }
  constructor(S, film, name, o = {}) { this.S = S; this.film = film; this.g = film.g; this.name = name; this.o = o; const p = this.g.story.places.at(name); if (!p) throw new Error('no place ' + name); this.at = new THREE.Vector3(p.x, p.y, p.z); this.at.y = this.g.world.groundAt?.(p.x, p.y + 3, p.z) ?? p.y; this.out = o.yaw ?? 0; }
  static keep(film) { const g = film.g, W = g.world, c = g.camera, p = g.player; film.goHome = () => Place.home(film); return (film.home ||= { hour: W.hour, day: W.day, weather: W.weather, pinned: W.pinned, cam: c.position.clone(), quat: c.quaternion.clone(), fov: c.fov, pos: p?.pos?.clone(), yaw: p?.yaw, seen: p?.root?.visible, far: false }); }
  static async home(film) { const h = film.home, g = film.g; if (!h) return; film.home = null; for (const o of film.hidden || []) o.visible = true; film.hidden = null; const W = g.world, c = g.camera, p = g.player; if (W.post?.o?.uExp && W.expSet !== undefined) W.post.o.uExp.value = W.expSet; W.hour = h.hour; W.day = h.day; W.setWeather?.(h.weather, h.pinned); if (!h.pinned) W.pinned = false; c.position.copy(h.cam); c.quaternion.copy(h.quat); c.fov = h.fov; c.updateProjectionMatrix(); c.updateMatrixWorld(); if (p && h.pos) { p.pos.copy(h.pos); p.root?.position.copy(h.pos); if (p.root) p.root.visible = h.seen !== false; p.human?.stop?.(); } W.snap = 2; if (h.far && h.pos) { try { await W.teleport(h.pos); } catch (e) { console.warn('film: ' + e.message); } } W.snap = 2; }
  /** Point near the place: right, up, towards the viewer (turned by the yaw of the place). */
  pt(x, y, z, out = new THREE.Vector3()) { const s = Math.sin(this.out), c = Math.cos(this.out); return out.set(this.at.x + x * c + z * s, this.at.y + y, this.at.z - x * s + z * c); }
  foot(x, z, out = new THREE.Vector3()) { this.pt(x, 0, z, out); out.y = this.g.world.groundAt?.(out.x, this.at.y + 4, out.z) ?? this.at.y; return out; }
  enter() {
    const g = this.g, W = g.world, o = this.o; Place.keep(this.film); if (o.hour !== undefined) W.hour = o.hour; if (o.weather) W.setWeather(o.weather, true); Place.hide(this.film, o.player); if (g.player?.root) g.player.root.visible = !!o.player; W.snap = 2; const S = this.S; S.world = true; S.own = (to) => { const r = g.renderer, set = r.setRenderTarget, p = this.film.was.post, tm = r.toneMapping; if (!p) { set.call(r, to); r.render(g.scene, g.camera); return; } r.setRenderTarget = (t, ...a) => set.call(r, t || to, ...a); try { p.render(g.scene, g.camera); } finally { r.setRenderTarget = set; r.toneMapping = tm; } }; S.update(0);
  }
  /** S.dim: how bright the lamps of the picture are allowed to be (nights are lit for playing, a film likes them darker). */
  live(dt) { const g = this.g, W = g.world, o = W.post?.o, d = this.S.dim ?? 1; if (dt > 0) { if (o?.uExp && W.expSet !== undefined) o.uExp.value = W.expSet; g.time += dt; W.update(dt); if (o?.uExp && W.expBase !== undefined) o.uExp.value = W.expBase * d; } }
  shoot(from, look, lens, y0 = 0.5) { const c = this.g.camera, a = this.film.aspect || 1.78; this.pt(...from, A); this.pt(...look, B); const h = (this.g.world.heightAt?.(A.x, A.z) ?? -1e9) + y0; if (A.y < h && h - A.y < 14) A.y = h; c.position.copy(A); c.up.copy(UP); c.lookAt(B); const f = (Math.atan(Math.tan((lens * Math.PI) / 360) * Math.max(1, 1.62 / a)) * 360) / Math.PI; if (Math.abs(c.fov - f) > 0.01) { c.fov = f; c.updateProjectionMatrix(); } c.updateMatrixWorld(); }
}

/** The last picture of the opening: the real door of the mill, the real rain, and you. The game goes on from here. */
export async function doorstep(S, film) {
  const g = film.g; if (!alive(g)) return null; const P = new Place(S, film, 'mill_door', { hour: 5.1, weather: g.world.constructor && 'rain', player: true }), W = g.world, near = g.player?.pos?.distanceTo(P.at) ?? 1e9; if (near > 160) await W.teleport(P.at); const mill = g.story.places.at('mill_shelf'); void mill; const fake = { scene: g.scene, actors: S.actors, film, g }, wet = new Motes(fake, { n: film.low ? 900 : 2200, box: [14, 9, 14], at: [P.at.x, P.at.y + 4, P.at.z], size: 0.4, shape: 'streak', color: '#c4d4ec', solid: true, drift: [-1.2, -13, 0], sway: 0.02, twinkle: 0, glow: 0.9, k: 0 }); wet.obj.userData.film = 1; const gl = [0, 1].map((i) => { const f = new Flare(fake, { size: 1.1, color: i ? '#8fdcff' : '#ffc27a', k: 0 }); return f; });
  // which way is out? away from the mill
  const m = g.story.places.at('spot:windmill') || g.world.spot?.('windmill'); const dx = P.at.x - (m?.x ?? P.at.x), dz = P.at.z - (m?.z ?? P.at.z - 1); P.out = Math.atan2(dx, dz);
  return { enter() { film.home || Place.keep(film); const p = g.player; if (p) { p.pos.copy(P.at); p.root?.position.copy(P.at); p.yaw = P.out; if (p.root) { p.root.visible = true; p.root.rotation.y = P.out; } p.human?.play?.('sleep', { loop: true, hold: true }); } S.dim = 0.62; wet.k.value = 1; P.enter(); },
    run(t, dt) { P.live(dt); const p = g.player; if (p?.human) { p.root.position.copy(P.at); p.root.rotation.y = P.out; if (p.human.m) p.human.m.yaw = P.out; p.human.update?.(dt); } const k = soft(span(t, 0, 5.2)); P.shoot([mix(3.6, 1.15, k), mix(2.1, 1.0, k), mix(6.4, 2.5, k)], [mix(0, 0, k), mix(1.3, 0.55, k), 0], 40, 0.4); gl.forEach((f, i) => { P.pt(i ? 0.42 : -0.3, 0.16, -0.62, f.pos); const a = [3.7, 4.3][i]; f.k(0.9 * ease(span(t, a - 0.1, a)) * (1 - 0.5 * span(t, a + 0.1, a + 0.8))); }); },
    leave() { gl.forEach((f) => f.dispose()); wet.dispose(); Place.home(film); } };
}
