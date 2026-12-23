// The third person camera: follows softly, never clips into the ground or walls, frames both fighters when locked on, sits over the shoulder to aim, and plays camera moves for scenes.
//
// player.cam            this rig
//   .shot = {dist, height, side, fov, yaw, pitch}   optional extra framing other systems may set (null to clear)
//   .kick(power)        a short push back, for heavy hits and launches (the shaking itself belongs to fx)
//   .behind(quick)      swing round to look where the body looks
//   .snap()             no easing this frame (after a teleport)
// Inside player.cutscene(async (cam) => {...}) every call returns a promise:
//   cam.cut({pos, look, fov, roll})                 jump there now
//   cam.to({pos, look, fov, roll, time, ease})      glide there
//   cam.path([{pos, look, fov}, ...], {time, look, ease})   smooth curve through the points
//   cam.orbit(target, {from, to, dist, dist2, height, height2, lookY, time})   angles in degrees from the front of the target
//   cam.follow(target, {side, dist, height, time})  walk along with somebody
//   cam.wait(seconds)     cam.home(seconds)  glide back to the play camera
// `look` and `target` may be a Vector3, an actor (its head is used), or a function that returns a Vector3.
import * as THREE from 'three';
import { clamp, lerp, smooth, damp, dampAng, angDiff } from '../util.js';

const P = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), F = new THREE.Vector3(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), M = new THREE.Matrix4(), HALF = Math.PI / 2;
const EASE = { linear: (t) => t, inout: (t) => t * t * (3 - 2 * t), in: (t) => t * t, out: (t) => 1 - (1 - t) * (1 - t) };

export class CameraRig {
  constructor(g, p) {
    this.g = g; this.p = p; this.pivot = new THREE.Vector3(); this.pv = new THREE.Vector3(); this.dist = 4.6; this.want = 4.6; this.safe = 1e9; this.fov = 58; this.side = 0.3; this.rise = 0; this.focus = new THREE.Vector3(); this.lockW = 0; this.lockYaw = 0; this.lockPitch = 0; this.idle = 9; this.lx = 0; this.ly = 0; this.aimW = 0; this.roll = 0; this.bobT = 0; this.kickV = 0; this.kickX = 0; this.fresh = true; this.zoom = 1; this.shot = null; this.scene = null; this.scenes = []; this.out = 0; this.outPos = new THREE.Vector3(); this.outQ = new THREE.Quaternion(); this.outFov = 58; this.tPos = new THREE.Vector3(); this.baseFov = 58; this.home = new THREE.Vector3(); this.headY = 1.5;
  }
  snap() { this.fresh = true; }
  kick(n = 1) { this.kickV += n * 1.6; }
  behind(quick) { const p = this.p; this.turnTo = { yaw: p.yaw + Math.PI, t: quick ? 0.01 : 0.45 }; }

  // ---------- looking around
  look(dt) {
    const p = this.p, I = this.g.input, S = this.g.settings.v, aim = this.aimW, k = (S.sensitivity || 1) * lerp(1, 0.55, aim) * (this.fov / 58), dx = I.look.x * 0.0024 * k, dy = I.look.y * 0.0021 * k * (S.invertY ? -1 : 1); const e = 1 - Math.exp(-38 * dt); this.lx += dx; this.ly += dy; const mx = this.lx * e, my = this.ly * e; this.lx -= mx; this.ly -= my; const moved = Math.abs(dx) + Math.abs(dy) > 0.0004; this.idle = moved ? 0 : this.idle + dt; if (moved) this.turnTo = null; return [mx, my, moved];
  }

  update(dt) {
    const g = this.g, p = this.p, me = p.body && p.mode === 'creature' ? p.body : p, big = p.mode === 'creature', pw = big ? p.powers : null, cam = g.camera; const real = Math.min(0.05, g.dt || dt), cur = this.scene; if (cur) { this.play(real); return; }
    const [mx, my, moved] = this.look(dt), st = p.state, sp = Math.hypot(p.vel.x, p.vel.z), foe = p.lockTarget && p.lockTarget.alive !== false ? p.lockTarget : null, boss = g.combat?.boss?.creature, fight = !!g.combat?.inFight, calm = g.settings.v.reducedMotion, h = me.height || 1.75, air = st === 'fly' || st === 'glide';
    // where the camera looks at: near the head, steady sideways, softer up and down so steps and hops do not shake the picture
    const top = big ? h * 0.72 + 0.35 : p.headUp ?? 1.52, duck = st === 'swim' ? (big ? 0 : 0.1) : 0; this.headY = damp(this.headY, top + duck, 6, dt); A.set(p.pos.x, p.pos.y + this.headY, p.pos.z); if (this.fresh || this.pivot.distanceToSquared(A) > 900) this.pivot.copy(A);
    const hx = 1 - Math.exp(-(sp > 11 ? 26 : 20) * dt); this.pivot.x += (A.x - this.pivot.x) * hx; this.pivot.z += (A.z - this.pivot.z) * hx; const gap = Math.abs(A.y - this.pivot.y); this.pivot.y = damp(this.pivot.y, A.y, (st === 'air' && p.vel.y > 0 ? 4.5 : st === 'ground' ? 9 : 11) + gap * 5, dt);
    // turning
    if (foe && !this.aimW) {
      const dx = foe.pos.x - p.pos.x, dz = foe.pos.z - p.pos.z, sep = Math.max(0.1, Math.hypot(dx, dz)), fr = foe.radius || 0.7, fh = foe.height || 1.6, y = Math.atan2(-dx, -dz), near = smooth(1.2 + fr, 5 + fr, sep); this.lockW = damp(this.lockW, 1, 5, dt); this.lockYaw = clamp(this.lockYaw - mx, -1.25, 1.25); this.lockPitch = clamp(this.lockPitch + my, -0.6, 0.75); if (this.idle > 0.7) { this.lockYaw = damp(this.lockYaw, 0, 1.4, dt); this.lockPitch = damp(this.lockPitch, 0, 1.4, dt); }
      if (this.sideSign === undefined) this.sideSign = angDiff(y, p.camYaw) >= 0 ? 1 : -1; const off = this.sideSign * lerp(0.62, 0.26, smooth(3, 11, sep)), hy = foe.pos.y + fh * 0.5 - (p.pos.y + h * 0.6), tilt = clamp(-Math.atan2(hy, sep + 2.5) * 0.55, -0.5, 0.45), rate = 5.2 * near + 0.6 + smooth(0.75, 1.6, Math.abs(angDiff(p.camYaw, y))) * 4.5 * smooth(0.3, 1.6, sep - fr); p.camYaw = dampAng(p.camYaw, y + off + this.lockYaw, rate, dt); p.camPitch = damp(p.camPitch, 0.2 + tilt + this.lockPitch + (big ? 0.04 : 0), 4.5, dt);
      this.sep = damp(this.sep ?? sep, sep, 5, dt); C.set(lerp(p.pos.x, foe.pos.x, 0.5), 0, lerp(p.pos.z, foe.pos.z, 0.5)); C.y = lerp(p.pos.y + h * 0.75, foe.pos.y + Math.min(fh, h * 2.5 + 2) * 0.55, 0.5); this.foeH = damp(this.foeH ?? fh, fh, 4, dt); if (this.lockW < 0.05) this.focus.copy(this.pivot); this.focus.x = damp(this.focus.x, C.x, 9, dt); this.focus.y = damp(this.focus.y, C.y, 7, dt); this.focus.z = damp(this.focus.z, C.z, 9, dt);
    } else {
      this.sideSign = undefined; this.lockW = damp(this.lockW, 0, 4.5, dt); if (this.lockW < 0.01) { this.lockW = 0; this.sep = undefined; } this.lockYaw = this.lockPitch = 0; p.camYaw -= mx; p.camPitch += my;
      if (this.turnTo) { const T = this.turnTo; p.camYaw = dampAng(p.camYaw, T.yaw, T.t < 0.02 ? 60 : 9, dt); p.camPitch = damp(p.camPitch, 0.24, 6, dt); T.t -= dt; if (T.t <= 0) this.turnTo = null; }
      else if (this.idle > (g.input.touch || g.input.pad.size ? 0.9 : 2.4) && sp > 2.2 && p.controlled !== false && !this.aimW) { // drifts round behind you when you run and leave the camera alone
        const back = Math.atan2(-p.vel.x, -p.vel.z), d = angDiff(p.camYaw, back), k = Math.min(1, (this.idle - 0.9) / 2) * smooth(2.7, 1.9, Math.abs(d)); p.camYaw += clamp(d, -1, 1) * k * (air ? 1.5 : 0.95) * dt; if (st === 'ground') { const sl = clamp(p.slopeAhead || 0, -0.6, 0.6); p.camPitch = damp(p.camPitch, 0.24 + sl * -0.45, 0.7 * k, dt); } }
    }
    const loP = this.aimW > 0.5 ? -1.05 : air || st === 'swim' ? -1.15 : -0.62; p.camPitch = clamp(p.camPitch, loP, 1.25); if (Math.abs(p.camYaw) > 1e4) p.camYaw %= Math.PI * 2;
    // how far
    this.aimW = damp(this.aimW, p.aiming ? 1 : 0, p.aiming ? 13 : 9, dt); if (this.aimW < 0.004 && !p.aiming) this.aimW = 0; const wheel = g.input.wheel; if (wheel && !p.aiming && !g.ui?.current && p.controlled !== false) this.zoom = clamp(this.zoom + wheel * 0.09, 0.62, 1.55);
    let d = big ? 2.75 + h * 0.95 + (pw?.size || 2) * 0.55 : 4.3, fv = this.baseFov, sd = big ? 0.12 * h : 0.34, up = 0; const fast = smooth(big ? (pw?.run || 8) : 6, big ? (pw?.sprint || 13) : 8.6, sp);
    if (!foe) { d += fast * (big ? 1.4 : 0.55); if (!calm) fv += fast * 6; } if (st === 'fly') { d *= 1.1; if (!calm) fv += smooth(pw?.flySpeed || 14, pw?.flyFast || 24, sp) * 7 + 2; sd = 0; } if (st === 'glide') { d = 6.4; fv += calm ? 0 : 5; sd = 0; } if (st === 'climb') { d = 4.7; sd = 0; } if (st === 'swim' && !big) d = 4.6; if (st === 'slide') { d += 0.6; if (!calm) fv += 5; }
    if (fight && !foe) { d *= 1.16; } if (boss && boss.alive !== false) { d = Math.max(d, d * 0.9 + (boss.height || 3) * 0.55); fv += 3; }
    d *= this.zoom; if (this.lockW > 0) { const s2 = this.sep ?? 4, need = (big ? d * 1.02 : 3.9) + s2 * 0.3 + Math.max(0, (this.foeH || 1.6) - 1.8) * 0.55; d = lerp(d, Math.min(need, 26), this.lockW); sd = lerp(sd, (this.sideSign || 0) * -0.1, this.lockW); fv -= 2 * this.lockW; }
    const s = this.shot; if (s) { if (s.dist) d = s.dist; if (s.fov) fv = s.fov; if (s.side !== undefined) sd = s.side; up += s.height || 0; if (s.yaw !== undefined) p.camYaw = dampAng(p.camYaw, s.yaw, 5, dt); if (s.pitch !== undefined) p.camPitch = damp(p.camPitch, s.pitch, 5, dt); }
    const aw = this.aimW * this.aimW * (3 - 2 * this.aimW); if (aw > 0) { d = lerp(d, big ? d * 0.7 : 2.05, aw); sd = lerp(sd, big ? h * 0.5 : 0.62, aw); up = lerp(up, 0.1, aw); fv = lerp(fv, p.aimFov || 46, aw); }
    this.want = damp(this.want, d, 4.5 + aw * 9, dt); this.side = damp(this.side, sd, 6 + aw * 6, dt); this.rise = damp(this.rise, up, 6, dt); this.fov = damp(this.fov, fv, 5 + aw * 6, dt); this.kickV += (-this.kickX * 190 - this.kickV * 17) * dt; this.kickX += this.kickV * dt;
    // put it there
    const sy = Math.sin(p.camYaw), cy = Math.cos(p.camYaw), cp = Math.cos(p.camPitch), spn = Math.sin(p.camPitch); B.set(sy * cp, spn, cy * cp); /* from the body to the camera */
    P.copy(this.pivot); P.y += this.rise; if (this.lockW > 0) P.lerp(this.focus, this.lockW * 0.52 * (big ? 0.8 : 1)); const w = this.want + this.kickX * 0.35; // shoulder offset goes to the right of the view
    let sx = cy * this.side, sz = -sy * this.side; if (Math.abs(this.side) > 0.05) { const f = this.free(P, F.set(sx, 0, sz).normalize(), Math.abs(this.side) + 0.25) - 0.25; const q = clamp(f / Math.abs(this.side)); sx *= q; sz *= q; } P.x += sx; P.z += sz;
    const roof = this.free(P, B, w); if (roof < this.safe) this.safe = damp(this.safe > w ? w : this.safe, roof, 30, dt); else this.safe = damp(Math.min(this.safe, w), roof, 3.2, dt); this.dist = Math.max(0.35, Math.min(w, this.safe + (roof > this.safe ? 0 : 0))); if (this.dist > roof + 0.25) this.dist = roof + 0.25;
    if (this.fresh) { this.safe = roof; this.dist = roof; this.want = d; this.fov = fv; this.side = sd; this.fresh = false; }
    cam.position.copy(P).addScaledVector(B, this.dist); const wy = g.world, lift = 0.3 + smooth(0, 1.2, this.dist) * 0.1, ground = wy.heightAt(cam.position.x, cam.position.z) + lift; if (st !== 'cave' && cam.position.y < ground && ground - cam.position.y < 3) { this.under = damp(this.under || 0, ground - cam.position.y, 40, dt); } else this.under = damp(this.under || 0, 0, 8, dt); cam.position.y = Math.max(cam.position.y + this.under, ground - cam.position.y < 3 ? ground : -1e9);
    const ws = wy.waterAt(cam.position.x, cam.position.z); if (ws > -1e6) { const u = p.dive > 0.5 || (big && st === 'swim' && p.pos.y + h < ws), dy = cam.position.y - ws; if (Math.abs(dy) < 0.25) cam.position.y = ws + (u ? -0.25 : 0.25); } // never cut by the water line
    if (!calm && st === 'ground' && sp > 1) { this.bobT += dt * sp * 0.62; const k = Math.min(1, sp / 6) * 0.012 * (1 - aw); cam.position.y += Math.sin(this.bobT * 2) * k; cam.position.x += cy * Math.sin(this.bobT) * k * 0.7; cam.position.z -= sy * Math.sin(this.bobT) * k * 0.7; }
    F.copy(P).addScaledVector(B, -2); M.lookAt(cam.position, F, UP); cam.quaternion.setFromRotationMatrix(M);
    const lean = calm ? 0 : clamp((big ? p.bank || 0 : 0) * 0.22 + (st === 'glide' ? (p.turnRate || 0) * -0.03 : 0), -0.16, 0.16); this.roll = damp(this.roll, lean, 4, dt); if (Math.abs(this.roll) > 0.001) cam.quaternion.multiply(Q.setFromAxisAngle(C.set(0, 0, 1), this.roll));
    if (this.out > 0) { this.out = Math.max(0, this.out - real / this.outTime); const e = this.out * this.out * (3 - 2 * this.out); this.home.copy(cam.position); cam.position.lerp(this.outPos, e); cam.quaternion.slerp(this.outQ, e); }
    this.lens(this.out > 0 ? lerp(this.fov, this.outFov, this.out) : this.fov); cam.updateMatrixWorld(); cam.getWorldDirection(p.aim);
    if (p.fade3d) p.fade3d(this.dist < (big ? h * 0.6 : 0.95)); // too close to a wall: hide the own body instead of showing its inside
  }
  lens(f) { const c = this.g.camera, a = c.aspect, w = a < 1.2 ? f + (1.2 - a) * 22 : f; if (Math.abs(c.fov - w) > 0.02) { c.fov = w; c.updateProjectionMatrix(); } }

  /** How far the way from o along d is free, up to max. Checks ground, platforms and solid things. */
  free(o, d, max) {
    const w = this.g.world, r = 0.24, step = Math.max(0.3, max / 22); let last = 0; if (max <= 0) return 0;
    for (let t = step; t < max + step; t += step) {
      const k = Math.min(t, max); C.copy(o).addScaledVector(d, k); const h = w.heightAt(C.x, C.z); if (h > C.y + 0.75 && !(w.caveAt?.(C.x, C.y, C.z))) return Math.max(0.2, last); const x = C.x, z = C.z; A.copy(C); w.collide(A, r); if ((A.x - x) ** 2 + (A.z - z) ** 2 > 1e-5) { let lo = last, hi = k; for (let i = 0; i < 4; i++) { const m = (lo + hi) / 2; A.copy(o).addScaledVector(d, m); const ax = A.x, az = A.z; w.collide(A, r); if ((A.x - ax) ** 2 + (A.z - az) ** 2 > 1e-5) hi = m; else lo = m; } return Math.max(0.2, lo); }
      const f = w.groundAt(C.x, C.y - 1.1, C.z), pf = w.groundAt(C.x, C.y, C.z); if (pf > h + 0.05 && pf > f + 0.02 && pf - C.y > 0 && pf - C.y < 0.5) return Math.max(0.2, last); last = k; }
    return max;
  }

  // ---------- scenes
  spot(l, out) { if (typeof l === 'function') l = l(); if (!l) return out.copy(this.pivot); if (l.isVector3) return out.copy(l); if (l.bonePos) { l.bonePos('head', out); if (isFinite(out.x) && out.distanceToSquared(l.pos) < 900) return out; } const q = l.pos || l.position || l; return out.set(q.x, (q.y || 0) + (l.height || 1.6) * 0.85, q.z); }
  start(o) { return new Promise((res) => { const s = { t: 0, time: 1, ease: EASE[o.ease] || o.ease || EASE.inout, done: res, p0: this.g.camera.position.clone(), q0: this.g.camera.quaternion.clone(), f0: this.g.camera.fov, ...o }; if (typeof s.ease === 'string') s.ease = EASE.inout; s.ease = EASE[o.ease] || (typeof o.ease === 'function' ? o.ease : EASE.inout); const old = this.scene; this.scene = s; old?.done?.(false); if (s.time <= 0) this.play(0); }); }
  aimAt(pos, look, roll = 0) { M.lookAt(pos, look, UP); Q.setFromRotationMatrix(M); if (roll) Q.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), roll)); return Q; }
  play(dt) { const s = this.scene, c = this.g.camera; s.t += dt; const u = s.time > 0 ? clamp(s.t / s.time) : 1; s.run?.(s.ease(u), dt, s); c.updateMatrixWorld(); c.getWorldDirection(this.p.aim); if (u >= 1 && !s.over) { s.over = true; s.done(true); if (this.scene === s && s.keep !== true) s.run && (s.hold = true); } }
  api() {
    const R = this, cam = this.g.camera, V = (v, d) => (v ? (v.isVector3 ? v : R.spot(v, new THREE.Vector3())) : d), S = { skipped: false, camera: cam };
    S.wait = (t) => R.start({ time: t, run: R.scene?.run ? ((run, s0) => (u, dt, s) => { s0.t += dt; run(s0.ease(clamp(s0.t / Math.max(0.001, s0.time))), dt, s0); })(R.scene.run, R.scene) : null });
    S.cut = (o) => { const p = V(o.pos, cam.position.clone()), l = new THREE.Vector3(); return R.start({ time: 0, run: () => { cam.position.copy(p); if (o.look) cam.quaternion.copy(R.aimAt(p, R.spot(o.look, l), o.roll)); if (o.fov) R.lens(o.fov); } }); };
    S.to = (o) => { const p = V(o.pos, cam.position.clone()).clone(), l = new THREE.Vector3(); return R.start({ time: o.time ?? 1.5, ease: o.ease, run: (e, dt, s) => { cam.position.lerpVectors(s.p0, p, e); R.keepOut(cam.position); if (o.look) { R.aimAt(cam.position, R.spot(o.look, l), o.roll); cam.quaternion.copy(s.q0).slerp(Q, smooth(0, 0.6, e)); } if (o.fov) R.lens(lerp(s.f0, o.fov, e)); } }); };
    S.path = (pts, o = {}) => { const P2 = pts.map((q) => V(q.pos || q)), curve = new THREE.CatmullRomCurve3(P2.length > 1 ? P2 : [P2[0], P2[0]], false, 'centripetal'), l = new THREE.Vector3(), l2 = new THREE.Vector3(); return R.start({ time: o.time ?? pts.length * 1.4, ease: o.ease, run: (e, dt, s) => { curve.getPoint(e, cam.position); R.keepOut(cam.position); const i = Math.min(pts.length - 2, Math.floor(e * (pts.length - 1))), f = e * (pts.length - 1) - i, a = pts[Math.max(0, i)], b = pts[Math.min(pts.length - 1, i + 1)]; if (o.look) R.spot(o.look, l); else if (a.look) { R.spot(a.look, l); l.lerp(R.spot(b.look || a.look, l2), f * f * (3 - 2 * f)); } else curve.getPoint(Math.min(1, e + 0.05), l); cam.quaternion.copy(R.aimAt(cam.position, l)); if (a.fov || b.fov) R.lens(lerp(a.fov || s.f0, b.fov || a.fov || s.f0, f)); } }); };
    S.orbit = (t, o = {}) => { const l = new THREE.Vector3(), q = () => t.pos || t.position || t; return R.start({ time: o.time ?? 3, ease: o.ease, run: (e) => { const c = q(), y = (typeof t.yaw === 'number' ? t.yaw : 0) + lerp(o.from ?? 30, o.to ?? -30, e) * Math.PI / 180, d = lerp(o.dist ?? 4, o.dist2 ?? o.dist ?? 4, e), h = lerp(o.height ?? 1.4, o.height2 ?? o.height ?? 1.4, e); cam.position.set(c.x + Math.sin(y) * d, (c.y || 0) + h, c.z + Math.cos(y) * d); R.keepOut(cam.position); l.set(c.x, (c.y || 0) + (o.lookY ?? (t.height || 1.7) * 0.75), c.z); cam.quaternion.copy(R.aimAt(cam.position, l, o.roll)); if (o.fov) R.lens(o.fov); } }); };
    S.follow = (t, o = {}) => { const l = new THREE.Vector3(), n = new THREE.Vector3(); let first = true; return R.start({ time: o.time ?? 3, run: (e, dt) => { const a = (o.side ?? 60) * Math.PI / 180 + (t.yaw || 0), d = o.dist ?? 3.4; n.set(t.pos.x + Math.sin(a) * d, t.pos.y + (o.height ?? 1.5), t.pos.z + Math.cos(a) * d); if (first && o.cut) cam.position.copy(n); first = false; cam.position.lerp(n, 1 - Math.exp(-3.5 * dt)); R.keepOut(cam.position); R.aimAt(cam.position, R.spot(t, l)); cam.quaternion.slerp(Q, 1 - Math.exp(-7 * dt)); if (o.fov) R.lens(o.fov); } }); };
    S.home = (t = 0.9) => { R.release(t); return new Promise((r) => { const end = R.g.time + t, f = () => (R.g.time >= end ? r() : requestAnimationFrame(f)); f(); }); };
    return S;
  }
  keepOut(p) { const h = this.g.world.heightAt(p.x, p.z) + 0.3; if (p.y < h && h - p.y < 6) p.y = h; }
  release(t = 0.9) { const s = this.scene; this.scene = null; s?.done?.(false); const c = this.g.camera; this.outPos.copy(c.position); this.outQ.copy(c.quaternion); this.outFov = c.fov; this.out = t > 0.01 ? 1 : 0; this.outTime = Math.max(0.01, t); this.pivot.set(1e9, 0, 0); }
}
