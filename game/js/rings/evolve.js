// Growing for good: a ring creature becomes its next self (stage 2, stage 3) or a legendary rises. transform.js runs it as run('evolve', o).
//
// The old body turns to light and breaks apart the way its class does it (stagings.js), the light gathers into a new shape, and then comes the reveal, the greatest moment of a ring:
//   land   the new body stands there black against the glow of its class, everything falls silent
//   eyes   it opens its eyes      marks   the marks of its class begin to burn      cry   colour, light, one great wave and its own cry, then its own gesture
//   name   only now the picture says who it is and what it can do, and the new ring shows itself in the corner       free   you may move again
// Before all that the old ring gets a picture of its own (prelude): full and glowing it floats over your open hand, then its light leaves the crest and flies to the creature.
// The lens stands at knee height, 44 degrees beside its nose (54 for long bodies on four legs, whose head and tail stand free only from there), and far enough away that the body fills 60 to 70 % of the picture: frameShot() measures that from the real points of the body, so it is right for 0.8 m and for 26 m.
//
// o: {from, to, cls, ring, old: () => model of the ring as it was, twin, rings, skip, appear (the creature comes out of that light), grand, card: {name, stage, news, line}}   grand = a legendary rises: slower and bigger.   After the scene o.placed tells whether the player was moved to the edge of the picture.
import * as THREE from 'three';
import { clamp, lerp, TAU, angDiff } from '../util.js';
import { Disc, HALO, RingActor, ease, seg } from './stagecraft.js';
import { STAGINGS, TIME } from './stagings.js';

const { io, in2, in3, out2, out3, back, bump } = ease, { sin, cos, tan, atan, atan2, abs, max, min, hypot, PI } = Math, D2R = PI / 180;
const V = new THREE.Vector3(), W = new THREE.Vector3(), X = new THREE.Vector3(), Q = new THREE.Quaternion(), M = new THREE.Matrix4(), UP = new THREE.Vector3(0, 1, 0);
const MARKS = ['cast', 'grow', 'light', 'flow', 'close', 'land'], POINTS = { fire: 9, water: 12, ice: 6, earth: 8, leaf: 10, magic: 7, sky: 10, electric: 7, fairy: 9, poison: 8, dark: 9, light: 12 }, FOOT = 0.74, FULL = 0.655, WIDE = 0.86;

/** Where the lens has to stand so that a body fills the picture. pts: points of the body in the world, base: its place on the ground, yaw: where it looks.
 *  Gives {a, D, fov, eye, look, share, half, phi, side}: a the direction from the body to the lens, side 1 or -1. */
export function frameShot(w, pts, base, yaw, { aspect = 1.78, from = null, knee = 0.5, height = 2, phi: want = 44 } = {}) {
  const n = pts.length / 3, q = new Float32Array(n), x = new Float32Array(n), h = new Float32Array(n), eye = new THREE.Vector3(), mid = height / 2, fov0 = lerp(38, 60, clamp(Math.log2(max(1, height)) / 4)); let best = null;
  const ground = (px, pz) => { const g = w.groundAt(px, base.y + 2.5, pz), s = w.waterAt?.(px, pz); return max(isFinite(g) ? g : base.y, isFinite(s) ? s + 0.1 : -1e9); };
  for (const plus of [0, 12, 22]) {
    for (const side of [1, -1]) for (const phi of [want, want - 7, want + 7, want - 14]) {
      const a = yaw + side * phi * D2R, sa = sin(a), ca = cos(a), T = tan((fov0 + plus) * D2R / 2); for (let i = 0; i < n; i++) { const dx = pts[i * 3] - base.x, dz = pts[i * 3 + 2] - base.z; q[i] = dx * sa + dz * ca; x[i] = dx * ca - dz * sa; h[i] = pts[i * 3 + 1] - base.y; }
      const see = (D) => { const ey = max(ground(base.x + sa * D, base.z + ca * D) - base.y + knee, -3); let lo = 9, hi = -9, l = 9, r = -9; for (let i = 0; i < n; i++) { const z = D - q[i]; if (z < 0.6) return null; const e = (h[i] - ey) / z, s = x[i] / z; if (e < lo) lo = e; if (e > hi) hi = e; if (s < l) l = s; if (s > r) r = s; } const pitch = atan(lo) + atan(FOOT * T); return { ey, pitch, m: (atan(l) + atan(r)) / 2, share: (tan(atan(hi) - pitch) / T + FOOT) / 2, half: tan((atan(r) - atan(l)) / 2) / (T * aspect) }; };
      let lo = 0.9, hi = 120; for (let i = 0; i < 22; i++) { const D = (lo + hi) / 2, s = see(D); if (!s || s.share > FULL || s.half > WIDE) lo = D; else hi = D; } const s = see(hi); if (!s) continue;
      // nothing may stand between the lens and the body
      let shut = 0; eye.set(base.x + sa * hi, base.y + s.ey, base.z + ca * hi); for (const top of [0.85, 0.5]) for (let i = 0; i < 8; i++) { const k = i / 8, d = hi * (1 - k); if (d < 0.6) break; V.set(eye.x + (base.x - eye.x) * k, lerp(eye.y, base.y + height * top, k), eye.z + (base.z - eye.z) * k); if ((w.heightAt?.(V.x, V.z) ?? -1e9) > V.y - 0.1) shut += 1; else if (w.collide) { W.copy(V); w.collide(W, 0.3); if (hypot(W.x - V.x, W.z - V.z) > 0.12) shut += 1; } }
      const bad = min(shut, 4) * 2 + abs(phi - want) * 0.02 + max(0, 0.6 - s.share) * 5 + plus * 0.05 + (from === null ? 0 : abs(angDiff(from, a)) * 0.12); if (!best || bad < best.bad) best = { ...s, bad, shut, a, side, phi, D: hi, fov: fov0 + plus, T, aspect };
    }
    if (best && best.shut === 0) break;
  }
  if (!best) best = { ey: knee, pitch: 0, m: 0, share: 0, half: 0, a: yaw + want * D2R, side: 1, phi: want, D: max(2, height * 2), fov: fov0, T: tan(fov0 * D2R / 2), aspect, shut: 9 };
  const B = best, sa = sin(B.a), ca = cos(B.a), T = B.T, aim = tan(B.m - B.side * atan(clamp(0.94 - B.half, 0, 0.09) * T * B.aspect)); B.m = aim; /* a little room on the side it looks to: there the player stands */ B.eye = new THREE.Vector3(base.x + sa * B.D, base.y + B.ey, base.z + ca * B.D); B.look = new THREE.Vector3(B.eye.x + (-sa + ca * aim) * B.D, B.eye.y + tan(B.pitch) * B.D * hypot(1, aim), B.eye.z + (-ca - sa * aim) * B.D); B.mid = mid; return B;
}
/** A place for the player at the edge of that picture, on the side the creature looks to, clear of its body, on firm ground. null = there is none. */
export function edgeSpot(w, B, pts, base, height, room = 0.9) {
  const n = pts.length / 3, sa = sin(B.a), ca = cos(B.a); for (const s of [-B.side, B.side]) for (const far of height < 3 ? [B.D + lerp(3.8, 1.8, clamp((height - 0.6) / 1.8)), B.D + 3, B.D * 1.1 + 4.5] : [B.D * 0.86, B.D, B.D * 0.72, B.D * 1.2]) for (const e of [0.8, 0.72, 0.86]) {
    const t = B.m + s * e * B.T * B.aspect, x = B.eye.x + (-sa + ca * t) * far, z = B.eye.z + (-ca - sa * t) * far, y = w.groundAt(x, base.y + 2, z); if (!isFinite(y) || abs(y - base.y) > 1.6) continue; const s2 = w.waterAt?.(x, z); if (isFinite(s2) && s2 > y + 0.5) continue; let ok = true; for (let i = 0; i < n && ok; i++) if (pts[i * 3 + 1] < base.y + 2.4 && hypot(pts[i * 3] - x, pts[i * 3 + 2] - z) < room) ok = false; if (!ok) continue; V.set(x, y, z); w.collide?.(V, 0.4); if (hypot(V.x - x, V.z - z) > 0.15) continue; return new THREE.Vector3(x, y, z);
  } return null;
}

/** The real body, but black: only its own glowing eyes and marks are left. Colours come back by themselves in free(). */
class Ink {
  constructor(c) {
    this.root = c.root; this.info = c.view?.info; this.anim = c.view?.anim; this.L = []; this.off = []; const own = new Set(this.info?.materials || []); if (!own.size) return; for (const m of own) this.L.push({ m, c: m.color?.clone(), e: m.emissiveIntensity ?? 1, env: m.envMapIntensity ?? 1, eye: !!m.userData.eye });
    c.root.traverse((o) => { if (!(o.isMesh || o.isPoints || o.isSprite || o.isLine) || o.userData.lightShell) return; if (!(Array.isArray(o.material) ? o.material : [o.material]).some((m) => own.has(m) && !/^steam_/.test(m.name || ''))) { this.off.push([o, o.layers.mask]); o.layers.set(31); } });
  }
  get lost() { return !!this.L.length && this.info?.materials && !this.info.materials.includes(this.L[0].m); }
  set(colour, marks, eyes, lid) { for (const q of this.L) { if (q.c) q.m.color.copy(q.c).multiplyScalar(colour); if ('emissiveIntensity' in q.m) q.m.emissiveIntensity = q.e * (q.eye ? eyes : marks); if ('envMapIntensity' in q.m) q.m.envMapIntensity = q.env * colour; } if (this.anim) this.anim.lidMin = lid > 0.001 ? lid : undefined; }
  /** The parts that are not skin: flames, breath, orbs, windows into another sky. */
  light() { for (const [o, m] of this.off) o.layers.mask = m; this.off.length = 0; }
  free() { this.set(1, 1, 1, 0); this.light(); this.L.length = 0; }
}

const CSS = `.rgrow{position:absolute;top:13vh;width:min(46rem,44vw);pointer-events:none;color:var(--iv,#f8f1e2);z-index:40;text-shadow:0 .1rem .5rem rgba(10,6,14,.95),0 0 1.8rem rgba(10,6,14,.85);animation:rgrow 5.2s cubic-bezier(.2,.8,.2,1) both}.rgrow.l{left:5vw}.rgrow.r{right:5vw;text-align:right}.rgrow h1{font-family:var(--disp,Georgia,serif);font-weight:400;font-size:min(6.4rem,11vw);line-height:1;margin:0}.rgrow small{display:block;font-size:1.8rem;color:var(--gold,#e8d6ae);margin:0 0 .5rem}.rgrow p{margin:.8rem 0 0;font-size:1.8rem;line-height:1.4}.rgrow p b{color:var(--gold,#e8d6ae);font-weight:600}@keyframes rgrow{0%{opacity:0;transform:translateY(1.2rem)}10%{opacity:1;transform:none}86%{opacity:1}100%{opacity:0}}.calm .rgrow{animation-timing-function:linear}`;
/** Who it is now and what it can do. */
function card(o, right) {
  const root = document.getElementById('ui') || document.body, box = document.createElement('div'), add = (tag, text, to = box) => { const n = document.createElement(tag); n.textContent = text; to.appendChild(n); return n; }; if (!document.getElementById('rgrow-css')) { const s = document.createElement('style'); s.id = 'rgrow-css'; s.textContent = CSS; document.head.appendChild(s); }
  box.className = 'rgrow ' + (right ? 'r' : 'l'); box.setAttribute('role', 'status'); if (o.stage) add('small', o.stage); add('h1', o.name); if (o.line) add('p', o.line); if (o.news?.length) { const p = add('p', o.news.length > 1 ? 'New moves: ' : 'New move: '); add('b', o.news.join(' and '), p); } root.appendChild(box); box.addEventListener('animationend', () => box.remove()); setTimeout(() => box.remove(), 9000); return box;
}

const LAID = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -PI / 2), V2 = new THREE.Vector3(), WHITE = new THREE.Color(1, 1, 1), SEEN = new Map(), RIM = new THREE.Color();
const eyeLights = (rig) => { const u = { ...rig.u, uC1: { value: new THREE.Color() }, uHot: { value: new THREE.Color() } }, discs = [0, 1, 2, 3].map(() => new Disc(u, 10)); for (const d of discs) { d.mesh.renderOrder = 8; rig.node.add(d.mesh); } return { u, discs, on: false }; };
/** The colour of its own eyes, read once from the painted iris; other = the class light, if there is nothing to read. */
function eyeColour(info, other) {
  const key = info?.key || ''; if (SEEN.has(key)) return SEEN.get(key); const col = new THREE.Color().copy(other), m = info?.meshes?.find((o) => o.userData.eye)?.material, img = (m?.emissiveMap || m?.map)?.image;
  try { if (img?.width) { const c = document.createElement('canvas'); c.width = 24; c.height = 48; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(img, 0, 0, 24, 48); const d = x.getImageData(0, 0, 24, 48).data; let r = 0, g = 0, b = 0, n = 0; for (let i = 0; i < d.length; i += 4) { const hi = max(d[i], d[i + 1], d[i + 2]), lo = min(d[i], d[i + 1], d[i + 2]), w = ((hi / 255) * (0.15 + (hi - lo) / max(1, hi))) ** 4; r += d[i] * w; g += d[i + 1] * w; b += d[i + 2] * w; n += w * 255; } const top = max(r, g, b) / max(1e-6, n); if (top > 0.12) col.setRGB(r / n / top, g / n / top, b / n / top, THREE.SRGBColorSpace); } } catch (e) { /* the class light will do */ }
  if (key) SEEN.set(key, col); return col;
}

export function makeEvolve(Stage) {
  return class Evolve extends Stage {
    constructor(T, kind, o) {
      super(T, kind, o); const S = this.S, F = (this.F = { ...TIME, ...this.spec.T }), G = (this.grand = o.grand ? 1 : 0), k = 1.55 * (G ? 1.3 : 1); // F: the clock of the class pieces, S.T: the clock of this scene
      const L = 0.7 + F.land * k, t = this.calm ? { cast: 0, grow: 0.3, light: 0.4, flow: 0.8, close: 1.3, land: 1.45, eyes: 1.65, marks: 1.85, cry: 2.1 } : { cast: 0, grow: 0.7, light: 0.95, flow: 0.7 + F.flow * k * 0.75, close: 0.7 + F.close * k, land: L, eyes: L + (G ? 0.85 : 0.55), marks: L + (G ? 1.4 : 1.05), cry: L + (G ? 2.1 : 1.6) }; t.name = t.cry + (this.calm ? 1.2 : G ? 2.4 : 1.8); t.free = t.name + (this.calm ? 1.2 : G ? 2.3 : 1.7); t.end = t.free + 0.8; S.T = t;
      this.show(o.from, true); this.cover(this.A, o.from); this.fa = this.wideFit(this.A.box); o.to.pos.copy(o.from.pos); o.to.root.position.copy(o.from.pos); o.to.yaw = o.from.yaw; o.to.root.rotation.y = o.from.yaw; o.to.root.updateWorldMatrix(true, true); this.cover(this.Bd, o.to); this.show(o.to, false); this.fb = this.wideFit(this.Bd.box); S.whole = true; S.R = this.fb.R; S.H = this.fb.H; S.size = clamp(S.R / 1.4, 0.6, 4); S.C.set(S.base.x, this.fa.mid, S.base.z);
      this.frame(); this.cam0 = { ...this.cam0, yaw: o.from.yaw }; this.side = this.shotB.side; // from here on angles count from the nose of the creature, not from the back of the player
      this.layR = clamp(max(S.R * 2.4 + 1.6, (this.shotB.D + 1) * 1.2), 4, 30); /* its ground reaches behind the lens */ { const c = this.rig.u.uC2.value; this.mild = 1 - 0.42 * io(seg(0.21 * c.r + 0.72 * c.g + 0.07 * c.b, 0.55, 0.95)); } /* pale classes (ice, fairy) shine less, or the body drowns in white */ this.rig.flood.lay(S.ground, S.base, this.layR); this.kit.start(S); this.streamsSet(); this.crew = this.rig.more(max(0, (o.rings || 2) - 1), () => o.twin?.() || T.rings.model(o.from.id, { stage: o.to.stage })); o.from.hold = o.to.hold = true; this.g.ui?.cinematic?.(true); this.cin = true;
      const r = this.rig; if (!r.crownOf) { r.crownOf = { glow: new Disc(r.u, 10), halo: new Disc(r.u, HALO, 9) }; r.node.add(r.crownOf.glow.mesh, r.crownOf.halo.mesh); } this.glow = r.crownOf.glow; this.halo = r.crownOf.halo; this.halo.u.uSeed.value = POINTS[this.cls] || 9; try { this.g.renderer.compileAsync?.(o.to.root, this.g.camera, this.g.scene)?.catch?.(() => {}); } catch (e) { /* then it is built when it is first seen */ }
      this.veils = []; for (const c of [o.from, o.to]) for (const m of c.view?.info?.meshes || []) if (m.material?.transparent) { this.veils.push([m, m.renderOrder]); m.renderOrder = 6; } // flames and veils of a body belong in front of the sun behind it
      this.wait = this.stand(); this.t = -this.wait; this.late = !!o.appear && this.wait > 0; if (this.late) this.show(o.from, false);
    }
    /** Is there room for the picture of the old ring? Gives its length in seconds, 0 = leave it out. */
    stand() {
      const P = this.g.player, o = this.o, S = this.S; if (this.grand || this.calm || !o.old || this.fromHuman || P.mode !== 'human' || P.pos.distanceTo(S.base) > 40) return 0; const yaw = atan2(S.base.x - P.pos.x, S.base.z - P.pos.z), h = (this.palm = new THREE.Vector3(P.pos.x + sin(yaw) * 0.54, P.pos.y + 1.33, P.pos.z + cos(yaw) * 0.54)); let best = null;
      for (const s of [0.5, -0.5, 0.85, -0.85, 1.2, -1.2]) { const a = yaw + s * this.side; V.set(h.x + sin(a) * 1.1, h.y, h.z + cos(a) * 1.1); if (hypot(V.x - S.base.x, V.z - S.base.z) < this.fa.R * 1.6 + 0.35) continue; W.copy(V); this.g.world.collide?.(W, 0.2); if (hypot(W.x - V.x, W.z - V.z) > 0.05 || (this.g.world.heightAt?.(V.x, V.z) ?? -1e9) > V.y - 0.2) continue; best = a; break; } if (best === null) return 0;
      const r = this.rig; if (!r.held) { r.held = new RingActor(r.u); r.node.add(r.held.node); } r.held.set(o.old()); this.lens = best; this.hand = new THREE.Vector3().copy(h); P.yaw = yaw; P.act?.('give', { time: 3.4 }); return 1.5;
    }
    /** The old ring, full of light, over your open hand. */
    prelude(t) {
      const g = this.g, cam = g.camera, S = this.S, r = this.rig.held, h = this.palm, a = this.lens, k = seg(t, -this.wait, 0), go = seg(t, -0.5, 0), s = Math.sign(angDiff(g.player.yaw, a)) || 1; this.once('hum', -this.wait, () => this.T.sound('crystal', h, { gain: 0.3, rate: 0.55 })); this.once('go', -0.5, () => this.T.sound('ring_throw', h, { gain: 0.5 }));
      this.handOf(g.player, W); W.y += 0.17; this.hand.lerpVectors(W, h, io(seg(k, 0.1, 0.5))); this.hand.y += sin(this.T.time * 2.6) * 0.006 + 0.03 * in2(go); r.place(this.hand, 0.085 * out3(seg(k, 0, 0.22)) * (1 + 0.12 * bump(go)), 0, PI / 2 + 0.2, 0, a - 0.42 * s + 0.12 * s * k, 0.12 + 0.75 * go, 0.3 * go); this.beam(t);
      if (this.fov0 === undefined || cam.fov !== this.myFov) this.fov0 = cam.fov; const D = lerp(1.14, 1.0, out2(k)); V.set(h.x + sin(a) * D, h.y + 0.02, h.z + cos(a) * D); X.set(h.x, h.y + 0.07, h.z); M.lookAt(V, X, UP); cam.quaternion.setFromRotationMatrix(M); cam.position.copy(V); cam.fov = this.myFov = 30; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); S.cam.position.copy(V); S.cam.quaternion.copy(cam.quaternion);
      { const c = this.rig.gate, q = 0.085 * out3(seg(k, 0.05, 0.28)); r.tilt.updateWorldMatrix(true, false); r.tilt.getWorldQuaternion(c.mesh.quaternion); c.mesh.quaternion.multiply(LAID); c.mesh.position.copy(r.node.position); c.mesh.scale.setScalar(q * 0.98); c.set(1, 1); this.glow.mesh.position.copy(r.node.position); this.glow.mesh.quaternion.copy(c.mesh.quaternion); this.glow.mesh.scale.setScalar(q * (1.25 + 0.5 * go)); this.glow.set(1, 0.55 + 0.25 * sin(this.T.time * 3.1) + 0.9 * go); } // in the hole of a full ring its class is awake: embers, water, leaves
      this.T.dark = max(this.T.dark, 0.3 * io(k)); W.copy(this.hand); W.x += sin(a) * 0.35; W.z += cos(a) * 0.35; W.y += 0.15; this.T.shine(W, this.rig.u.uC2.value, 0.5 + 1.6 * go);
    }
    /** Its light leaves the crest and flies in a bow to the heart of the creature. */
    beam(t) {
      const q = this.rig.trail, k = seg(t, -0.42, 0.34), S = this.S, c = V.copy(this.hand); c.y += 0.12; if (k <= 0) { q.fill(0, c); return; } if (t > 0.75) { if (this.beaming) q.mesh.visible = false; this.beaming = false; return; } this.beaming = true; const d = c.distanceTo(S.base), e = in2(k); X.set(S.base.x, this.fa.mid, S.base.z); c.lerp(X, e); c.y += bump(e) * (0.25 + d * 0.1); q.push(0, c); q.u.uW.value = lerp(0.012, 0.05 + 0.14 * S.size, e * e); q.u.uA.value = 1 - seg(t, 0.34, 0.72); q.mesh.visible = true; q.done();
    }
    /** The new ring in the corner, sharp and near. Then it flies into your hand. */
    coda(t) {
      const T = this.S.T, r = this.rig.ring; if (t < T.name + 0.1 || !this.rig.ring.model) return; const cam = this.g.camera, P = this.g.player, k = seg(t, T.name + 0.1, T.name + 0.6), out = io(seg(t, T.free + 0.02, T.free + 0.55)), tn = tan(cam.fov * D2R / 2), ar = cam.aspect || 1.78, big = 0.24 * min(1, ar / 1.3) / r.span; let g = this.g.world.groundAt(cam.position.x, cam.position.y + 1, cam.position.z); if (!isFinite(g)) g = cam.position.y - 1; const D = clamp((cam.position.y - g - 0.04) / (0.97 * tn), 0.4, 1.6), at = (this.nook ||= this.freeCorner(cam, big * r.span * 1.1, ar)), size = big * tn * D;
      V.set(at.x * tn * D, at.y * tn * D, -D).applyQuaternion(cam.quaternion).add(cam.position); let z = size * back(k); if (out > 0) { if (this.o.placed) { this.handOf(P, W); V.lerp(W, out); } z *= 1 - in2(out); } r.light(false); r.place(V, out >= 1 ? 0 : z, 0, PI / 2 + 0.2, 0, atan2(cam.position.x - V.x, cam.position.z - V.z) - 0.42 + 0.25 * (t - T.name - 0.6) * 0.5, 0.9 * (1 - seg(k, 0.4, 1)) + 0.1, 0); this.once('ring', T.name + 0.12, () => this.T.sound('ring_get', this.pos, { gain: 0.45 }));
    }
    /** The corner that the body leaves free: below or above, across from you if it can be. In units of half the picture height. */
    freeCorner(cam, r, ar) {
      const s = this.corner || 1, B = this.o.to.view?.anim?.bones || [], y = 0.95 - r; let best = null; for (const [x, h, cost] of [[s, -1, 0], [s, 0.05, 0.5], [-s, -1, 1.4], [s, 0.95, 1.2]]) { const cx = x * (ar - r - 0.07), cy = h < 0 ? -y : h > 0.5 ? y : 0; let n = 0; for (const b of B) { if (!b) continue; X.setFromMatrixPosition(b.matrixWorld).project(cam); const d = hypot(X.x * ar - cx, X.y - cy); n += 1.5 * max(0, 1 - max(0, d - r) / 0.3); } if (this.o.placed) { X.copy(this.g.player.pos).y += 1; X.project(cam); if (hypot(X.x * ar - cx, X.y - cy) < r + 0.25) n += 3; } const bad = cost + n; if (!best || bad < best.bad) best = { x: cx, y: cy, bad }; } return best;
    }
    wideFit(b) { const x = b.max.x - b.min.x, y = b.max.y - b.min.y, z = b.max.z - b.min.z; return { R: clamp(hypot(x, z) * 0.36, 0.5, 9), H: clamp(y, 0.6, 20), rad: hypot(x, y, z) / 2, mid: (b.min.y + b.max.y) / 2, tall: y }; }
    streamsSet() { const s = this.rig.streams; s.set(this.A.points(s.max, 3), this.Bd.points(s.max, 5)); const n = s.u; n.uR.value = this.S.R; n.uH.value = this.S.H; n.uGround.value = this.S.base.y; n.uSize.value = 0.026 * Math.sqrt(max(1, this.S.size)); }
    /** Bodies with wings are held in the moment they land, wings wide open; the others stand up into their own stance. A mane is at its best while the wind of the landing is still in it. */
    get wings() { return !!this.o.to.view?.anim?.rig?.wings?.length; }
    get held() { return this.wings || this.o.to.id === 'light_01'; }
    frame() { const S = this.S, g = this.g, b = this.Bd.box; this.pts = this.Bd.points(420, 11); this.high = max(0.4, b.max.y - S.base.y); this.shotB = frameShot(g.world, this.pts, S.base, this.o.to.yaw || 0, { aspect: g.camera.aspect || 1.78, from: this.cam0.yaw, knee: min(0.5, 0.12 + this.high * 0.3), height: this.high, phi: this.o.to.view?.anim?.rig && !this.wings && this.o.to.view.info?.plan === 'quad' ? 54 : 44 }); let r = 0, q = 0; for (let i = 0; i < this.pts.length; i += 3) { const dx = this.pts[i] - S.base.x, dz = this.pts[i + 2] - S.base.z; q = max(q, -(dx * sin(this.shotB.a) + dz * cos(this.shotB.a))); r = max(r, abs(dx * cos(this.shotB.a) - dz * sin(this.shotB.a))); } this.deep = q; this.broad = r; }

    /** The player steps to the edge of the picture and looks up. Nobody sees it: it happens while the light is at its brightest. */
    seat() {
      this.aside(); const P = this.g.player, o = this.o, S = this.S; if (this.fromHuman || P.mode !== 'human' || o.stay) return; const at = edgeSpot(this.g.world, this.shotB, this.pts, S.base, this.high, this.high < 3 ? 1 : 1.3); if (!at) return; P.pos.copy(at); P.vel?.set?.(0, 0, 0); P.yaw = atan2(S.base.x - at.x, S.base.z - at.z); P.walker?.reset?.(); P.last?.copy?.(P.pos); P.camYaw = P.yaw + PI; if (P.human) P.human.planted = false; o.placed = true;
    }
    /** Whoever else would stand in the picture is left out of it until it is over: this moment belongs to the two of you. */
    aside() {
      const g = this.g, o = this.o, B = this.shotB, sa = sin(B.a), ca = cos(B.a), reach = B.D + this.layR * 2.9, L = (this.out2 = []); for (const q of [...(g.people?.list || []), ...(g.creatures?.list || [])]) {
        if (!q.root || !q.pos || q === o.from || q === o.to || q === g.player.body) continue; const x = q.pos.x - B.eye.x, z = q.pos.z - B.eye.z, far = -(x * sa + z * ca), wide = abs(x * ca - z * sa - B.m * far), r = q.radius || 0.5; if (far < -r || far > reach || wide > far * B.T * B.aspect * 1.25 + r + 1) continue; const M = []; q.root.traverse((m) => { if (m.isMesh || m.isPoints || m.isSprite || m.isLine) { M.push([m, m.layers.mask]); m.layers.set(31); } }); L.push([q, M]);
      }
    }
    /** They are back as soon as the lens looks elsewhere, at the latest when the scene ends. */
    allBack(all) {
      const L = this.out2; if (!L?.length) return; const cam = this.g.camera; for (let i = L.length - 1; i >= 0; i--) { const [q, M] = L[i]; if (!all) { V.set(q.pos.x, q.pos.y + 1, q.pos.z).project(cam); if (abs(V.x) < 1.3 && abs(V.y) < 1.4 && V.z < 1) continue; } for (const [m, k] of M) m.layers.mask = k; L.splice(i, 1); }
    }
    step(dt) {
      const S = this.S, T = S.T, o = this.o, g = this.g, A = this.A, B = this.Bd, a = A.u, b = B.u, sp = this.spec, rig = this.rig; const press = o.skip && ((this.t > 0.5 && this.t < T.cry) || (this.t < -0.1 && this.t > 0.35 - this.wait) || (this.t > T.name + 0.5 && this.t < T.free)) && ['interact', 'attack', 'jump', 'menu'].some((k) => g.input.hitAny(k)); if (press) { if (this.t < 0) this.t = -0.02; else if (this.t > T.name) this.t = T.free; else this.skipped = true; }
      const t = (this.t += dt * (this.skipped && this.t < T.cry - 0.1 ? 5 : 1)); rig.u.uTime.value += dt * (t > T.land + 0.2 && t < T.cry ? 0.3 : 1); /* the world holds its breath */ if (A.lost && t < T.close) this.cover(A, o.from); if (B.lost && t < T.land + 0.6) this.cover(B, o.to); if (t < 0) { this.prelude(t); return false; } if (this.wait) { this.beam(t); if (rig.held.node.visible && t > 0.05) { rig.held.clear(); rig.gate.set(0, 0); g.player.act?.(null); } }
      const m = io(seg(t, T.flow, T.close)), up = max(1, this.fa.H / 2.2); S.B = lerp(clamp(this.fa.R / S.R, 0.25, 1), 1, m); S.spin += dt * lerp(1.2, 8, io(seg(t, T.grow, T.flow))) * (this.calm ? 0.25 : 1); S.glow = 0.2 + 0.8 * seg(t, T.light, T.flow) - 0.7 * seg(t, T.land, T.land + 0.3);

      // the two bodies of light, on the road of their class
      const cov = seg(t, T.light, T.light + 0.6); a.uDirIn.value = 1; a.uIn.value = lerp(-0.12, 1.2, cov); a.uRag.value = t < T.flow ? 0.16 : a.uDirOut.value === 0 ? 1 : sp.ragA ?? 0.34; a.uDirOut.value = sp.dirA ?? 1; a.uOut.value = lerp(-0.1, 1.15, io(seg(t, T.flow, lerp(T.flow, T.close, 0.72)))); a.uGlow.value = 0.8 + 0.4 * bump(seg(t, T.light, T.close));
      const vb = seg(t, T.flow + 0.15, T.close); b.uDirIn.value = sp.dirB ?? 2; b.uRag.value = b.uDirIn.value === 0 ? 1 : sp.ragB ?? 0.3; b.uIn.value = t >= T.land ? 2 : lerp(-0.1, 1.2, out2(vb)); b.uGlow.value = 0.85 + 0.5 * bump(seg(t, T.close, T.land + 0.3)); b.uOut.value = -1;
      if (t < T.land) { const c = this.clock(t); if (this.calm) b.uSc.value = lerp(clamp(this.fa.H / this.fb.H, 0.35, 0.95), 1, back(seg(t, T.flow + 0.2, T.close + 0.1))); else { S.T = this.F; try { sp.move(c, S, a, b); } finally { S.T = T; } a.uLift.value *= up; } }
      else { b.uSc.value = 1; b.uLift.value = b.uWob.value = b.uTwist.value = b.uSpin.value = b.uSqueeze.value = b.uHeat.value = 0; b.uShift.value.set(0, 0, 0); b.uFloor.value = -1e6; b.uDirOut.value = sp.dirC ?? 1; b.uRag.value = 0.16; b.uOut.value = lerp(-0.12, 1.16, seg(t, T.land + 0.02, T.land + 0.34)); } // the light runs off it and leaves it dark
      { const born = this.late && t < 0.75; if (born) { a.uIn.value = 2; a.uDirOut.value = 1; a.uRag.value = 0.2; a.uOut.value = lerp(-0.12, 1.16, seg(t, 0.32, 0.72)); a.uSc.value = lerp(0.35, 1, back(seg(t, 0.2, 0.5))); } else if (this.late) { this.late = false; a.uSc.value = 1; } A.show(born ? t > 0.2 : cov > 0 && t < T.close + 0.2); this.show(o.from, cov < 1 && (!born || t > 0.32)); } B.show(vb > 0 && t < T.land + 0.34); this.show(o.to, t >= T.land);
      const s = rig.streams; s.k(seg(t, T.flow - 0.05, T.close + 0.15), 0.7); s.u.uDA.value.set(a.uShift.value.x, a.uLift.value * 0.7, a.uShift.value.z); s.u.uDB.value.set(b.uShift.value.x, b.uLift.value, b.uShift.value.z); const midA = this.fa.mid + a.uLift.value, midB = S.base.y + (this.fb.mid - S.base.y) * b.uSc.value + b.uLift.value; S.C.set(S.base.x + lerp(a.uShift.value.x, b.uShift.value.x, m), max(S.base.y + 0.3, lerp(midA, midB, m)), S.base.z + lerp(a.uShift.value.z, b.uShift.value.z, m));
      { S.T = this.F; try { this.kit.frame(S, this.clock(t)); } finally { S.T = T; } this.kit.thin(lerp(1, 0.55, io(seg(t, T.light, T.flow)) * (1 - seg(t, T.land - 0.1, T.land)))); }

      // the rings of its life turn round it and close into its heart
      const all = this.all || (this.all = [rig.ring, ...this.crew]), n = all.length; for (let i = 0; i < n; i++) { const r = all[i], born = io(seg(t, 0.15 + i * 0.16, 0.75 + i * 0.16)), cl = seg(t, T.close + 0.05 + i * 0.05, T.land), an = i / n * TAU + S.spin * 0.22, wide = io(seg(t, T.light - 0.1, T.flow)), ro = lerp(this.fa.R + 0.7, 0, wide); W.set(S.base.x + cos(an) * ro, lerp(S.base.y - 0.3, S.C.y, max(born * 0.92, wide)), S.base.z + sin(an) * ro); W.lerp(S.C, cl); const size = lerp(0.34 * born, S.R * (1.08 + i * 0.13) * lerp(S.B, 1, 0.4), wide) * lerp(1, 0.2, in3(cl)); r.place(W, cl >= 1 || born <= 0 ? 0 : size, S.spin * 1.2, lerp(PI / 2, 0.75 * cos(i * 2.1) + 0.25 * sin(S.spin * 0.3), wide), 0.6 * sin(i * 2.1) * wide, lerp(-an + PI / 2, S.spin * 0.2, wide), born * (0.5 + 0.6 * wide + 0.8 * bump(wide)) * (wide > 0.5 ? (i ? 0.16 : 0.26) : 1) * (1 - seg(cl, 0.8, 1)), wide > 0.5 ? 0.25 : wide * 0.8, lerp(1, 0.6, wide)); r.light(wide > 0.5); }

      this.reveal(t, dt); this.beats(t); this.pose(t);
      const w = min(seg(t, 0, 0.7), 1 - seg(t, T.free, T.end)); this.follow = 0.9 * io(seg(t, T.light, T.flow)) * (1 - io(seg(t, T.land - 0.15, T.land + 0.35))); this.reachY = S.C.y; this.tall = this.follow > 0 ? (lerp(this.fa.H, this.fb.H * b.uSc.value, m) * 0.5 + 0.35) * this.follow : 0;
      this.film([[0.4, 30, 9, 1.05, 0.5], [T.light, 48, 5, 1.02, 0.52], [T.flow + 0.3, 64, 0, 1.18, 0.52], [T.close, 50, -3, 1.12, 0.5], [T.land, this.shotB.phi, -6, 1.06, 0.5]], w, max(0.9, lerp(this.fa.rad, this.fb.rad, m) * 1.05), dt); this.hero(t, w, dt); this.coda(t); if (t > T.free) this.allBack(false); if (this.cin && t > T.free) { this.cin = false; g.ui?.cinematic?.(false); } return t >= T.end;
    }
    /** The time of the class pieces: stretched before the landing, a short breath behind it, so the last sparks are gone before the silence. */
    clock(t) { const T = this.S.T, F = this.F; if (t >= T.land) return F.land + (t - T.land) * 2.6; let i = 0; while (i < MARKS.length - 2 && t >= T[MARKS[i + 1]]) i++; const a = MARKS[i], b = MARKS[i + 1]; return lerp(F[a], F[b], seg(t, T[a], T[b])); }

    /** Dark, glow, ground, eyes, marks, colour. */
    reveal(t, dt) {
      const S = this.S, T = S.T, rig = this.rig, B = this.shotB, cry = seg(t, T.cry, T.cry + 0.4), gone = io(seg(t, T.name, T.free + 0.35)), hush = io(seg(t, T.land - 0.1, T.land + 0.3)) * (1 - cry), low = this.calm ? 1 : 1 - 0.6 * io(seg(t, T.eyes - 0.15, T.eyes + 0.05)) * (1 - io(seg(t, T.marks - 0.1, T.marks + 0.25))) /* the sun of the class sinks while the eyes open */, veil = lerp(0.82 * io(seg(t, 0.1, T.light)), 1, io(seg(t, T.close, T.land))) * lerp(1, 0.8, cry) * (1 - gone), dark = lerp(veil, 0.12 * (1 - gone), io(cry)); // after the cry the body stands in full light while the world behind it stays dim
      const f = rig.flood, q = rig.back; f.u.uK.value = out2(seg(t, 0.3, T.flow + 0.2)); f.u.uShock.value = seg(t, T.cry, T.cry + (this.grand ? 1.5 : 1)); f.u.uGlow2.value = (lerp(0.9 + 0.3 * bump(seg(t, T.flow, T.land)), 0.3, hush) + 0.8 * bump(seg(t, T.cry, T.cry + 1.1))) * lerp(1, this.mild, cry); f.u.uA.value = 1 - io(seg(t, T.name + 0.2, T.end)); f.mesh.visible = t < T.end; f.u.uDim.value = veil * 0.86;
      q.u.uFocus.value.copy(S.C); q.mesh.position.copy(S.base); q.mesh.scale.setScalar(max(this.layR * 2.96, B.D * 1.7)); q.set(veil * 1.08, veil * (0.7 + 0.5 * S.glow + 0.7 * hush * low + 0.8 * bump(cry)));
      if (this.sea && f.mesh.visible) f.ride(this.sea, S.base, S.base.y); this.T.dark = max(this.T.dark, dark); // the lamp: from the light itself before the landing, from the side of the lens after the cry
      { const on = t < T.land ? dark * (10 + 10 * S.size) : min(26 * S.size, 7 * (S.R * 0.9 + 0.6) ** 1.4) * this.mild ** 1.6 * cry * (1 - gone); W.copy(S.C); W.y += S.H * 0.35; W.addScaledVector(V.set(sin(B.a), 0, cos(B.a)), S.R * 0.9 + 0.6); this.T.shine(W, rig.u.uC2.value, on);
        const P = this.g.player, edge = io(seg(t, T.land - 0.05, T.land + 0.35)) * (1 - seg(t, T.cry - 0.04, T.cry + 0.02)); if (edge > 0 && t >= T.land && t < T.cry + 0.02 && !this.fromHuman && P.mode === 'human') { V.subVectors(P.pos, S.cam.position).setY(0).normalize(); W.subVectors(S.base, P.pos).setY(0).normalize(); W.multiplyScalar(0.5).addScaledVector(V, 0.8).add(P.pos); W.y += 2.15; this.T.shine(W, RIM.copy(rig.u.uC1.value).lerp(rig.u.uC2.value, 0.45), 15 * edge); } } // in the dark the lamp stands behind you: a thin line of light on hair and shoulders
      // a sun in the colours of its class rises behind the body; its points light up one after another while everything is silent
      const rise = io(seg(t, T.close + 0.1, T.land + 0.25)), away = seg(t, T.cry, T.cry + 0.75), rad = max(this.high * 0.78, this.broad * 0.82, 0.7) * (1 + (this.deep + 0.5) / B.D), sa = sin(B.a), ca = cos(B.a), d = this.deep * 1.03 + 0.35; X.set(S.base.x - sa * d, S.base.y + this.high * lerp(0.32, 0.56, rise), S.base.z - ca * d);
      this.glow.mesh.position.copy(X); this.glow.mesh.quaternion.copy(S.cam.quaternion); this.glow.mesh.scale.setScalar(rad * (2.1 + 0.9 * out2(away))); this.glow.set(1, rise * (0.95 + 0.9 * this.mild ** 2 * bump(seg(t, T.cry - 0.05, T.cry + 0.5))) * lerp(1, this.mild, cry) * low * lerp(1, 0.34, io(seg(t, T.cry + 0.2, T.cry + 1.2))) * (1 - gone)); X.x += sa * 0.05; X.z += ca * 0.05; this.halo.mesh.position.copy(X); this.halo.mesh.quaternion.copy(S.cam.quaternion); if (!this.calm) this.halo.mesh.rotateZ(rig.u.uTime.value * 0.04); this.halo.mesh.scale.setScalar(rad * (1.06 + out3(away) * 1.5)); this.halo.set(max(0.02, seg(t, T.land + 0.1, T.cry - 0.05) * 1.02), rise * 0.8 * (1 - in2(away)) * low);
      const sh = rig.shock, sk = seg(t, T.cry, T.cry + (this.grand ? 1.3 : 0.9)); sh.mesh.position.set(S.base.x, S.base.y + 0.25, S.base.z); sh.mesh.rotation.set(-PI / 2, 0, 0); sh.mesh.scale.setScalar(this.layR * 1.5); sh.set(sk > 0 && sk < 1 ? out2(sk) : 0, 1); this.bow(out2(seg(t, 0, T.flow)) * (1 - io(seg(t, T.free, T.end))));
      // the body itself
      if (t >= T.land - 0.02 && !this.ink && !this.said.lit) this.ink = new Ink(this.o.to); if (this.ink?.lost) { this.ink.light(); this.ink = new Ink(this.o.to); } if (this.ink) { const e = seg(t, T.eyes, T.eyes + 0.22), k = io(seg(t, T.marks, T.cry)), c = out2(seg(t, T.cry, T.cry + 0.45)), up = 1 / max(0.28, 1 - 0.72 * this.T.dark) * 0.8 + 0.2; this.flare((out2(e) * 0.55 + 1.05 * bump(seg(t, T.eyes, T.eyes + 0.55))) * (1 - c)); this.ink.set(c, lerp(k * up * 1.25 + 0.9 * bump(seg(t, T.cry - 0.1, T.cry + 0.7)), 1, c), lerp(e * up * 1.2, 1, c), t < T.eyes ? 1 : 1 - out2(e)); if (t > T.cry) this.ink.light(); if (c >= 1 && t > T.cry + 0.75) { this.ink.free(); this.ink = null; this.said.lit = 1; } }
    }
    /** From the landing to the cry the outline stands still and strong, only the breath moves. */
    pose(t) {
      const T = this.S.T, A = this.o.to.view?.anim; if (!A?.lay || t < T.land + 0.25 || t > T.cry - 0.28) return; A.nextHabit = max(A.nextHabit || 0, A.time + 1); if (!this.held) return; let L = null; for (const l of A.lay) if (l.name === 'land' && !l.out) L = l; if (!L) return; if (this.heldAt === undefined) this.heldAt = L.t; L.t = this.heldAt;
    }
    /** Both eyes flare up in their own colour: for half a second they are the brightest thing there is. k 0..1, the smaller the body the bigger the flare. */
    flare(k) {
      const c = this.o.to, v = c.view, F = (this.rig.eyes ||= eyeLights(this.rig)); if (k <= 0.004 || !v) { if (F.on) { F.on = false; v?.eyes?.(0); for (const d of F.discs) d.set(0, 0); } return; } if (!F.on) { F.on = true; F.u.uC1.value.copy(eyeColour(v.info, this.rig.u.uC2.value)); F.u.uHot.value.copy(F.u.uC1.value).lerp(WHITE, 0.65); } v.eyes?.(min(1, k)); const q = v.glint?.dots; if (!q) return;
      const P = q.geometry.attributes.position, size = this.high * lerp(0.12, 0.05, clamp(Math.log2(max(1, this.high / 0.8)) / 4)), cam = this.S.cam.position; W.set(0, 0, 0); const n = min(2, P.count); for (let i = 0; i < n; i++) W.add(X.fromBufferAttribute(P, i).applyMatrix4(q.matrixWorld)); W.multiplyScalar(1 / n); // between the eyes
      for (let i = 0; i < n; i++) { X.fromBufferAttribute(P, i).applyMatrix4(q.matrixWorld); V.subVectors(X, W); const to = V2.subVectors(cam, X).normalize(), near = n < 2 || V.lengthSq() < 1e-8 ? 1 : clamp(0.55 + V.normalize().dot(to) * 0.9); X.addScaledVector(to, size * 0.5); for (const [j, w] of [[i * 2, 1], [i * 2 + 1, 0.34]]) { const d = F.discs[j]; d.mesh.position.copy(X); d.mesh.quaternion.copy(this.S.cam.quaternion); d.mesh.scale.setScalar(size * w * (0.8 + 0.5 * min(1.6, k))); d.set(1, k * near * (j % 2 ? 1.6 : 0.9)); } }
    }
    /** Sounds, blows, gestures. */
    beats(t) {
      const S = this.S, T = S.T, o = this.o, c = o.to, g = this.g, mix = g.audio?.mixer, big = 1 + 0.5 * this.grand; this.once('start', 0, () => { o.from.play?.('evolve'); this.T.sound('evolve', this.pos); }); this.once('seat', T.flow + 0.3, () => this.seat());
      this.once('land', T.land, () => { this.thump(0.55 * big); this.T.sound('transform_land', this.pos, { cls: this.cls }); c.play?.('land'); const s = T.cry - T.land; mix?.duck?.('music', 0.04, s + 0.1, 1.4); mix?.duck?.('amb', 0.05, s + 0.3, 1.6); });
      this.once('still', T.land + 0.3, () => { if (!this.held) c.play?.('idle'); const P = g.player; if (o.placed && P.mode === 'human') { P.act?.('surprise', { stay: true }); P.lookAt?.(c, T.end - t); } });
      this.once('eyes', T.eyes, () => this.T.sound('crystal', this.pos, { gain: 0.35, rate: 0.7 }));
      this.once('cry', T.cry - 0.28, () => { c.play?.('roar', { wind: 0.32 }); }); // it draws its breath, then the voice comes
      this.once('wave', T.cry, () => { this.thump(1.15 * big); this.T.sound('evolve_land', this.pos); this.T.sound('roar', this.pos, { id: c.id, rate: 1 / Math.sqrt(clamp(S.size, 0.8, 2.2)) }); g.bus.emit('ring:roar', { id: c.id }); g.fx?.shake?.(this.grand ? 0.8 : 0.22, this.grand ? 2.6 : 0.8, S.H); g.input.rumble?.(0.8, 0.6); });
      this.once('own', T.cry + 1.75, () => { const own = c.view?.anim?.style?.sig; c.play?.(own || 'happy'); if (o.placed) g.player.act?.('cheer'); });
      this.once('name', T.name, () => { let x = -this.shotB.side, top = -1; if (o.placed) { const P = g.player.pos; V.set(P.x, P.y + 1.8, P.z).project(g.camera); x = Math.sign(V.x) || x; top = V.y; } this.corner = -x; if (o.card) card(o.card, (top > 0.2 ? -x : x) > 0); }); // the name over you, the new ring in the corner across; if you stand taller than your creature the name moves over
    }
    /** The still, exact picture of the reveal, laid over the moving camera of the change. */
    hero(t, w, dt) {
      const S = this.S, T = S.T, k = io(seg(t, T.close - 0.25, T.land - 0.02)) * io(w); if (k <= 0) return; const g = this.g, cam = g.camera, B = this.shotB, slow = this.calm ? 0 : seg(t, T.land, T.free), near = lerp(1.05, 0.985, out2(slow)), a = B.a - B.side * 3.5 * D2R * slow, D = B.D * near; V.set(S.base.x + sin(a) * D, 0, S.base.z + cos(a) * D); let y = this.g.world.groundAt(V.x, S.base.y + 2.5, V.z); if (!isFinite(y)) y = S.base.y; V.y = max(B.eye.y, y + 0.3); const sea = g.world.waterAt?.(V.x, V.z); if (isFinite(sea) && V.y < sea + 0.3) V.y = sea + 0.3;
      if (this.kick > 0.001 && !this.calm) { const s = this.kick * (g.settings.v.shake ?? 1) * 0.05 * min(3, B.D * 0.2), q = this.t * 46; V.x += sin(q) * s; V.y += sin(q * 1.31 + 1) * s; V.z += sin(q * 0.87 + 2) * s; } M.lookAt(V, B.look, UP); Q.setFromRotationMatrix(M); cam.position.lerp(V, k); cam.quaternion.slerp(Q, k); cam.fov = this.myFov = lerp(cam.fov, 2 * atan(B.T * (this.room || 1)) / D2R, k); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); if (t > T.land) this.widen(cam, dt); S.cam.position.copy(cam.position); S.cam.quaternion.copy(cam.quaternion); this.clearing(cam.position, k);
    }
    /** Spread wings and a raised head stay in the picture: the lens opens a little as long as a gesture needs the room. */
    widen(cam, dt) {
      const B = this.shotB, L = this.o.to.view?.anim?.bones; let n = 0; if (L) for (const b of L) { if (!b) continue; V.setFromMatrixPosition(b.matrixWorld).applyMatrix4(cam.matrixWorldInverse); if (V.z > -0.4) continue; n = max(n, V.y / -V.z / B.T, abs(V.x) / -V.z / (B.T * B.aspect)); } const want = clamp(n / 0.82, 1, 1.4), now = this.room || 1; this.room = now + (want - now) * (1 - Math.exp(-dt * (want > now ? 7 : 1.6)));
    }
    finish() { this.allBack(true); for (const [m, k] of this.veils) m.renderOrder = k; this.flare(0); if (this.cin) this.g.ui?.cinematic?.(false); this.ink?.free(); this.ink = null; this.glow?.set(0, 0); this.halo?.set(0, 0); this.rig.held?.clear(); this.rig.trail.mesh.visible = false; if (this.o.placed) this.g.player.act?.(null); this.show(this.o.from, false); this.show(this.o.to, true); this.o.to.hold = false; super.finish(); }
  };
}
