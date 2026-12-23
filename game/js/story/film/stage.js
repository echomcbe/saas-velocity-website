// One stage for one shot: a scene, a camera, always the same set of lamps (so that nothing has to be built again between shots), and everything that lives on it.
import * as THREE from 'three';
import { noise } from '../../util.js';

const v = new THREE.Vector3(), w = new THREE.Vector3();
export const ease = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
export const soft = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * x * (x * (x * 6 - 15) + 10); };
export const span = (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a)));
export const mix = (a, b, k) => a + (b - a) * k;
export const pulse = (t, at, up, down) => (t < at ? 0 : t < at + up ? (t - at) / up : Math.max(0, 1 - (t - at - up) / down) ** 1.6);
export const N2 = (x, z, s = 0) => noise(x + s * 17.3, z - s * 9.1);

export class Set3 {
  constructor(film) {
    this.film = film; this.g = film.g; this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(40, 16 / 9, 0.1, 400); this.actors = []; this.junk = []; this.t = 0; this.groundFn = () => 0; this.lens = 40; this.lookO = {};
    const low = film.g.quality?.name === 'low', S = this.scene; S.fog = new THREE.FogExp2(0x0a0b12, 0.01); S.background = new THREE.Color(0x05060a);
    const K = (this.key = new THREE.DirectionalLight(0xffe2b8, 3)); K.castShadow = true; K.shadow.mapSize.setScalar(low ? 1024 : 2048); K.shadow.bias = -0.0006; K.shadow.normalBias = 0.03; K.shadow.radius = 3; S.add(K, K.target); this.rim = new THREE.DirectionalLight(0x7fa8ff, 1.2); S.add(this.rim, this.rim.target); this.hemi = new THREE.HemisphereLight(0x5a6a90, 0x2a2018, 0.5); S.add(this.hemi); this.pts = []; for (let i = 0; i < 4; i++) { const p = new THREE.PointLight(0xffffff, 0, 60, 1.6); S.add(p); this.pts.push(p); }
    this.light({});
  }
  ground(x, z) { return this.groundFn(x, z); }
  /** Heavy work waits for its own frame while a picture is on the screen, one piece after the other, so the film never stumbles. Before the film starts there is no waiting. */
  rest() { const f = this.film; if (!f.now || !f.on || f.peeking) return Promise.resolve(); return (f.queue = (f.queue || Promise.resolve()).then(() => new Promise((k) => { let q = 0; const go = () => { clearTimeout(q); setTimeout(k, 0); }; q = setTimeout(k, 90); if (globalThis.requestAnimationFrame) requestAnimationFrame(go); }))); }
  /** key: from [x,y,z], at, color, k, box (half size of the shadow area) */
  light({ key = {}, rim = {}, hemi = [], fog, back }) {
    const K = this.key, a = key.at || [0, 0, 0], f = key.from || [6, 12, 8]; K.target.position.set(...a); K.position.set(a[0] + f[0], a[1] + f[1], a[2] + f[2]); K.color.set(key.color || '#ffe2b8'); K.intensity = key.k ?? 3; const b = key.box || 14, c = K.shadow.camera, d = Math.hypot(...f); c.left = -b; c.right = b; c.top = b; c.bottom = -b; c.near = 0.5; c.far = d + b * 2.2; c.updateProjectionMatrix(); K.target.updateMatrixWorld(); K.updateMatrixWorld();
    const r = rim.from || [-8, 6, -10]; this.rim.position.set(...r); this.rim.color.set(rim.color || '#8fb2ff'); this.rim.intensity = rim.k ?? 1.2; this.hemi.color.set(hemi[0] || '#5a6a90'); this.hemi.groundColor.set(hemi[1] || '#2a2018'); this.hemi.intensity = hemi[2] ?? 0.5; if (fog) { this.scene.fog.color.set(fog[0]); this.scene.fog.density = fog[1]; } if (back) this.scene.background.set(back);
  }
  point(i, o) { const p = this.pts[i]; if (o.at) p.position.set(o.at.x ?? o.at[0], o.at.y ?? o.at[1], o.at.z ?? o.at[2]); if (o.color) p.color.set(o.color); if (o.k !== undefined) p.intensity = o.k; if (o.dist) p.distance = o.dist; if (o.decay) p.decay = o.decay; return p; }
  look(o) { Object.assign(this.lookO, o); }
  add(o, ...rest) { this.scene.add(o); for (const r of rest) this.junk.push(r); return o; }
  mesh(geo, mat, o = {}) { const m = new THREE.Mesh(geo, mat); m.castShadow = o.cast !== false; m.receiveShadow = true; if (o.at) m.position.set(...o.at); if (o.turn) m.rotation.set(...o.turn); if (o.order) m.renderOrder = o.order; (o.in || this.scene).add(m); this.junk.push(geo, mat); return m; }
  /** Puts the camera. Breathing by hand unless the player wants less movement. */
  shoot(from, at, lens, roll = 0, hand = 1) {
    const c = this.cam, t = this.t, h = this.film.calm ? 0 : 0.012 * hand; v.set(...from); w.set(...at); const d = v.distanceTo(w); v.x += (noise(t * 0.35, 3) - 0) * h * d * 0.5; v.y += noise(t * 0.31, 9) * h * d * 0.4; w.x += noise(t * 0.42, 21) * h * d * 0.35; w.y += noise(t * 0.38, 33) * h * d * 0.3; c.position.copy(v); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(w); this.lens = lens; this.fit(); c.updateMatrixWorld();
  }
  /** Tall and narrow screens see the same width of the picture. */
  fit() { const c = this.cam, a = this.film.aspect || 16 / 9, k = Math.tan((this.lens * Math.PI) / 360) * Math.max(1, 1.62 / a), f = (Math.atan(k) * 360) / Math.PI; if (Math.abs(c.fov - f) > 1e-3 || c.aspect !== a) { c.fov = f; c.aspect = a; c.updateProjectionMatrix(); } }
  update(dt) { this.t += dt; if (this.run) this.run(this.t, dt); for (const a of this.actors) a.update?.(dt); this.after?.(this.t, dt); }
  dispose() { this.dead = true; this.over?.(); for (const a of this.actors) { try { a.dispose?.(); } catch (e) { console.warn('film: ' + e.message); } } for (const j of this.junk) j.dispose?.(); this.key.shadow.map?.dispose(); this.key.dispose(); this.scene.clear(); this.actors.length = 0; this.junk.length = 0; }
}
