// The third person camera: follows softly, never clips into the ground or walls, frames both fighters when locked on, sits over the shoulder to aim, and plays camera moves for scenes.
//
// Fights: frame() finds the nearest place from which your own creature stands whole above the buttons and the locked foe whole below the bars, for every screen size. It goes back instead of tilting up.
//
// Sizes: against a giant a small creature never shrinks to a dot, the view goes low behind it and looks up. Inside a giant the view sits beside its head and looks down at the small foe; two giants are seen from far away.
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

const D = new THREE.Vector3(), P = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), F = new THREE.Vector3(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), M = new THREE.Matrix4(), HALF = Math.PI / 2;
const EASE = { linear: (t) => t, inout: (t) => t * t * (3 - 2 * t), in: (t) => t * t, out: (t) => 1 - (1 - t) * (1 - t) };

export class CameraRig {
  constructor(g, p) {
    this.g = g; this.p = p; this.pivot = new THREE.Vector3(); this.pv = new THREE.Vector3(); this.dist = 4.6; this.want = 4.6; this.safe = 1e9; this.fov = 58; this.side = 0.3; this.rise = 0; this.focus = new THREE.Vector3(); this.lockW = 0; this.lockYaw = 0; this.lockPitch = 0; this.idle = 9; this.lx = 0; this.ly = 0; this.aimW = 0; this.roll = 0; this.bobT = 0; this.kickV = 0; this.kickX = 0; this.fresh = true; this.zoom = 1; this.shot = null; this.scene = null; this.scenes = []; this.out = 0; this.outPos = new THREE.Vector3(); this.outQ = new THREE.Quaternion(); this.outFov = 58; this.tPos = new THREE.Vector3(); this.baseFov = 58; this.home = new THREE.Vector3(); this.headY = 1.5; this.frameW = 0; this.foeP = new THREE.Vector3(); this.foeR = 0.7; this.back = 6; this.lift = 0; this.slide = 0; this.off = new THREE.Vector3(); this.low = -0.58; this.high = 0.68; this.seeT = 0; this.over = 0; this.turn = 0.6; this.sideV = 1; this.half = [0, 0]; this.hill = 0; this.hillTo = 0; this.lookT = 0; this.flipT = 0; this.tight = 0; this.huge = 0; this.most = 40;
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
    const [mx, my, moved] = this.look(dt), st = p.state, sp = Math.hypot(p.vel.x, p.vel.z), K = g.combat, mount = big ? me.fight?.ride?.on || null : null, /* on the back of a giant: a free view from behind and above */ lock = !mount && p.lockTarget && p.lockTarget.alive !== false ? p.lockTarget : null, boss = g.combat?.boss?.creature, fight = !!g.combat?.inFight, soft = !lock && !mount && big && fight && this.idle > 1.1 && !p.aiming ? this.nearest(dt, p) : null, /* nobody turns the view: it frames the nearest foe by itself */ foe = lock || (soft && soft.alive !== false && (K?.edge ? K.edge(soft, p.pos.x, p.pos.z) < 25 : soft.pos.distanceToSquared(p.pos) < 700) ? soft : null), calm = g.settings.v.reducedMotion, h = me.height || 1.75, air = st === 'fly' || st === 'glide';
    this.huge = this.fresh ? 0 : damp(this.huge, foe && big ? smooth(4, 8.5, h) * smooth(0.6, 0.25, (foe.height || 1.6) / h) : 0, 2.2, dt); if (this.huge < 0.004) this.huge = 0; const ahead = this.huge ? (K?.front?.(me) || 0) * 0.62 * this.huge : 0, myaw = me.yaw ?? p.yaw; // a giant against somebody small: everything is seen from its head
    // where the camera looks at: near the head, steady sideways, softer up and down so steps and hops do not shake the picture
    const top = big ? h * 0.72 + 0.35 : p.headUp ?? 1.52, duck = st === 'swim' ? (big ? 0 : 0.1) : 0; this.headY = damp(this.headY, top + duck, 6, dt); A.set(p.pos.x + Math.sin(myaw) * ahead, p.pos.y + this.headY, p.pos.z + Math.cos(myaw) * ahead); if (this.fresh || this.pivot.distanceToSquared(A) > 900) this.pivot.copy(A);
    const hx = 1 - Math.exp(-(sp > 11 ? 26 : 20) * dt); this.pivot.x += (A.x - this.pivot.x) * hx; this.pivot.z += (A.z - this.pivot.z) * hx; const gap = Math.abs(A.y - this.pivot.y); this.pivot.y = damp(this.pivot.y, A.y, (st === 'air' && p.vel.y > 0 ? 4.5 : st === 'ground' ? 9 : 11) + gap * 5, dt);
    // turning
    if (foe && !this.aimW) {
      const dx = foe.pos.x - A.x, dz = foe.pos.z - A.z, sep = Math.max(0.1, Math.hypot(dx, dz)), fr = K?.girth?.(foe) || foe.radius || 0.7, mg = K?.girth?.(me) || me.radius || 0.5, fh = foe.height || 1.6, y = Math.atan2(-dx, -dz), near = smooth(1.2 + fr, 5 + fr, sep), n1 = big ? (K?.nose?.(me) || 0) * (1 - this.huge) : 0, n2 = K?.nose?.(foe) || 0; this.lockW = damp(this.lockW, 1, 5, dt); this.lockYaw = clamp(this.lockYaw - mx, -1.6, 1.6); this.lockPitch = clamp(this.lockPitch + my, -0.6, 0.75); if (this.idle > 0.7) { this.lockYaw = damp(this.lockYaw, 0, 1.4, dt); this.lockPitch = damp(this.lockPitch, 0, 1.4, dt); }
      // over the shoulder: you on one third of the picture, the foe on the other. The closer the two stand, the more the view comes from the side, so that nobody hides behind a head
      if (this.sideSign === undefined) { this.sideSign = angDiff(y, p.camYaw) >= -0.2 ? 1 : -1; this.sideV = this.sideSign; this.turn = Math.min(0.9, Math.abs(angDiff(y, p.camYaw))); } if (this.lockYaw * this.sideSign < -this.turn - 0.3 && this.idle < 0.2) { this.sideSign = -this.sideSign; this.lockYaw += (this.sideV - this.sideSign) * this.turn; this.sideV = this.sideSign; } // pushed round to the other side: it stays there
      if (this.huge > 0.4 && this.flipT <= 0) { const tail = myaw + Math.PI, q = Math.abs(angDiff(y + this.sideSign * this.turn, tail)) - Math.abs(angDiff(y - this.sideSign * this.turn, tail)); if (q < -0.35) { this.sideSign = -this.sideSign; this.flipT = 2.5; } } /* your own long back never lies between the view and the foe */ this.sideV = damp(this.sideV, this.sideSign, 2.4, dt); const asp = cam.aspect || 1.6, X = Math.tan(this.fov * Math.PI / 360) * asp, D1 = clamp(this.back, 2, 70), D2 = D1 + sep * Math.cos(this.turn), third = 0.3 * X * (D1 + D2) / sep, clear = this.huge > 0.3 ? 0.9 : (mg + Math.min(mg, fr)) * 1.1 / Math.max(0.4, sep - n1 - n2) /* a mouse hides no mammoth */; this.turn = damp(this.turn, clamp(Math.asin(Math.min(1, Math.max(third, clear))), boss === foe && fh > h && asp >= 1 ? 0.95 : 0.3, asp < 1 ? lerp(0.5, 0.98, Math.max(this.huge, smooth(1.2, 2.5, mg / fr))) : boss === foe ? 1.12 : 1.05), 2.6, dt); const off = this.sideV * this.turn; this.half[0] = n1 * Math.abs(Math.sin(off)); this.half[1] = n2 * Math.abs(Math.sin(off));
      const up2 = Math.atan2(foe.pos.y + fh * 0.5 - (p.pos.y + h * 0.5), sep + 2.5), down = Math.atan2(p.pos.y - foe.pos.y - fh * 0.5, sep + 2.5), tilt = up2 > 0 ? -Math.min(0.09, up2 * 0.16) : down > 0 ? Math.min(0.5, down * 0.6) : 0, /* a high foe: a little lower and further back, never up into the empty sky */ low = (boss === foe ? 0.15 : 0.165) + 0.08 * Math.max(smooth(0.6, 0.2, fh / h), smooth(2.2, 1, fh) * 0.7) /* over the grass */, rate = (lock ? 5.2 : 2.4) * near + 0.6 + smooth(0.75, 1.6, Math.abs(angDiff(p.camYaw, y))) * (lock ? 4.5 : 1.5) * smooth(0.3, 1.6, sep - fr);
      let tip = 0; if (fh > h * 1.6) { // a foe far taller than you: when going back any further would make you a dot, the view sinks and looks up
        const T = Math.tan(this.fov * Math.PI / 360), D0 = this.most, a0 = Math.atan(-this.low * T), a1 = Math.atan(this.high * T), top = foe.pos.y - p.pos.y + fh * 1.03, far = D0 + sep * Math.cos(this.turn); let q = low; for (let i = 0; i < 4; i++) q = Math.min(low, a1 - Math.atan2(top - D0 * Math.tan(Math.max(0.05, a0 + q)), far)); tip = Math.max(q, -0.3, Math.atan2(0.9, D0) - a0) - low; if (tip > 0) tip = 0; }
      { const to = dampAng(p.camYaw, y + off * 0.15 + this.lockYaw, rate, dt); p.camYaw += clamp(to - p.camYaw, -4.6 * dt, 4.6 * dt); } /* a foe that runs through you never whips the view round */ this.over = damp(this.over, off * 0.85, 4, dt); this.watch(dt, foe, me, h); p.camPitch = damp(p.camPitch, low + tilt * (tip ? 0 : 1) + tip + this.huge * (0.27 + 0.06 * smooth(9, 15, h)) + this.hill * (tip < -0.1 ? 0.4 : 1) + this.lockPitch, 4.5, dt);
      this.sep = damp(this.sep ?? sep, sep, 5, dt); this.foeH = damp(this.foeH ?? fh, fh, 4, dt); this.foeR = damp(this.foeR, fr, 4, dt); if (this.foe !== foe && this.frameW < 0.05) this.foeP.copy(foe.pos); this.foe = foe; const q = foe.pos.distanceToSquared(this.foeP) > 1600 ? 60 : 7; this.foeP.x = damp(this.foeP.x, foe.pos.x, q, dt); this.foeP.y = damp(this.foeP.y, foe.pos.y, q * 0.7, dt); this.foeP.z = damp(this.foeP.z, foe.pos.z, q, dt);
    } else {
      if (this.over) { p.camYaw += this.over; this.over = 0; } this.hill = damp(this.hill, 0, 2, dt); this.sideSign = undefined; this.lockW = damp(this.lockW, 0, 4.5, dt); if (this.lockW < 0.01) { this.lockW = 0; this.sep = undefined; } this.lockYaw = this.lockPitch = 0; p.camYaw -= mx; p.camPitch += my;
      if (this.turnTo) { const T = this.turnTo; p.camYaw = dampAng(p.camYaw, T.yaw, T.t < 0.02 ? 60 : 9, dt); p.camPitch = damp(p.camPitch, 0.24, 6, dt); T.t -= dt; if (T.t <= 0) this.turnTo = null; }
      else if (this.idle > (g.input.touch || g.input.pad.size ? 0.9 : 2.4) && sp > 2.2 && p.controlled !== false && !this.aimW) { // drifts round behind you when you run and leave the camera alone
        const back = Math.atan2(-p.vel.x, -p.vel.z), d = angDiff(p.camYaw, back), k = Math.min(1, (this.idle - 0.9) / 2) * smooth(2.7, 1.9, Math.abs(d)); p.camYaw += clamp(d, -1, 1) * k * (air ? 1.5 : 0.95) * dt; if (st === 'ground') { const sl = clamp(p.slopeAhead || 0, -0.6, 0.6); p.camPitch = damp(p.camPitch, 0.24 + sl * -0.45, 0.7 * k, dt); } }
    }
    const loP = this.aimW > 0.5 ? -1.05 : air || st === 'swim' ? -1.15 : -0.62; p.camPitch = clamp(p.camPitch, loP, 1.25); if (Math.abs(p.camYaw) > 1e4) p.camYaw %= Math.PI * 2;
    // how far
    this.aimW = damp(this.aimW, p.aiming ? 1 : 0, p.aiming ? 13 : 9, dt); if (this.aimW < 0.004 && !p.aiming) this.aimW = 0; const wheel = g.input.wheel; if (wheel && !p.aiming && !g.ui?.current && p.controlled !== false) this.zoom = clamp(this.zoom + wheel * 0.09, 0.62, 1.55);
    let d = big ? 2.75 + h * 0.95 + (pw?.size || 2) * 0.55 : 4.3, fv = this.baseFov, sd = big ? 0.12 * h : 0.34, up = 0; const fast = smooth(big ? (pw?.run || 8) : 6, big ? (pw?.sprint || 13) : 8.6, sp);
    if (!foe) { d += fast * (big ? 1.4 : 0.55); if (!calm) fv += fast * 6; } if (st === 'fly') { d *= 1.1; if (!calm) fv += smooth(pw?.flySpeed || 14, pw?.flyFast || 24, sp) * 7 + 2; sd = 0; } if (st === 'glide') { d = 6.4; fv += calm ? 0 : 5; sd = 0; } if (st === 'climb') { d = 4.7; sd = 0; } if (st === 'swim' && !big) d = 4.6; if (mount) d += (mount.height || 6) * 0.55 + (mount.size || 12) * 0.22; if (st === 'slide') { d += 0.6; if (!calm) fv += 5; }
    if (fight && !foe) { d *= 1.16; } if (boss && boss.alive !== false) { if (!foe) d = Math.max(d, d * 0.9 + Math.min(boss.height || 3, 8) * 0.55); fv += 3; }
    d *= this.zoom; if (this.lockW > 0) { sd = lerp(sd, 0, this.lockW); fv -= 2 * this.lockW; }
    this.roomW = damp(this.roomW || 0, g.world.places?.indoor?.cur ? 1 : 0, 3.5, dt); if (this.roomW > 0.01) { d = lerp(d, Math.min(d, 2.75), this.roomW); fv += 9 * this.roomW; sd = lerp(sd, 0.3, this.roomW); up += 0.1 * this.roomW; } // indoors: closer and wider
    const s = this.shot; if (s) { if (s.dist) d = s.dist; if (s.fov) fv = s.fov; if (s.side !== undefined) sd = s.side; up += s.height || 0; if (s.yaw !== undefined) p.camYaw = dampAng(p.camYaw, s.yaw, 5, dt); if (s.pitch !== undefined) p.camPitch = damp(p.camPitch, s.pitch, 5, dt); }
    const aw = this.aimW * this.aimW * (3 - 2 * this.aimW); if (aw > 0) { d = lerp(d, big ? d * 0.7 : 2.05, aw); sd = lerp(sd, big ? h * 0.5 : 0.62, aw); up = lerp(up, 0.1, aw); fv = lerp(fv, p.aimFov || 46, aw); }
    this.want = damp(this.want, d, 4.5 + aw * 9, dt); this.side = damp(this.side, sd, 6 + aw * 6, dt); this.rise = damp(this.rise, up, 6, dt); this.fov = damp(this.fov, fv, 5 + aw * 6, dt); this.kickV += (-this.kickX * 190 - this.kickV * 17) * dt; this.kickX += this.kickV * dt;
    // put it there
    const vy = p.camYaw + this.over, sy = Math.sin(vy), cy = Math.cos(vy), cp = Math.cos(p.camPitch), spn = Math.sin(p.camPitch); B.set(sy * cp, spn, cy * cp); /* from the body to the camera */
    P.copy(this.pivot); P.y += this.rise; const w = this.want + this.kickX * 0.35; // shoulder offset goes to the right of the view
    const fr = (foe || (fight && (big || boss))) && !p.aiming && !this.shot && st !== 'climb' && st !== 'glide' ? 1 : 0; this.frameW = this.fresh ? fr : damp(this.frameW, fr, fr ? 5 : 3.2, dt); if (this.frameW < 0.004 && !fr) this.frameW = 0;
    let sx = cy * this.side, sz = -sy * this.side; if (Math.abs(this.side) > 0.05) { const f = this.free(P, F.set(sx, 0, sz).normalize(), Math.abs(this.side) + 0.25) - 0.25; const q = clamp(f / Math.abs(this.side)); sx *= q; sz *= q; } P.x += sx; P.z += sz;
    let W = w, L = B; if (this.frameW > 0) { // the framed place, as a way from the middle of the body to the camera
      const O = this.frame(dt, foe, me, h, this.want, sy, cy, spn, cp); C.copy(P).sub(this.pivot).addScaledVector(B, w).lerp(O, this.frameW * this.frameW * (3 - 2 * this.frameW)); W = C.length() || 1; L = D.copy(C).multiplyScalar(1 / W); P.copy(this.pivot);
    }
    const roof = this.skin(P, L, this.free(P, L, W), me); if (roof < this.safe) this.safe = damp(this.safe > W ? W : this.safe, roof, 30, dt); else this.safe = damp(Math.min(this.safe, W), roof, this.frameW > 0.5 ? 7 : 3.2, dt); this.wide = W; this.dist = Math.max(0.35, Math.min(W, this.safe)); if (this.dist > roof + 0.25) this.dist = roof + 0.25;
    if (this.fresh) { this.safe = roof; this.dist = roof; this.want = d; this.fov = fv; this.side = sd; this.fresh = false; }
    cam.position.copy(P).addScaledVector(L, this.dist); const wy = g.world, lift = 0.3 + smooth(0, 1.2, this.dist) * 0.1, ground = wy.heightAt(cam.position.x, cam.position.z) + lift; if (st !== 'cave' && cam.position.y < ground && ground - cam.position.y < 3) { this.under = damp(this.under || 0, ground - cam.position.y, 40, dt); } else this.under = damp(this.under || 0, 0, 8, dt); cam.position.y = Math.max(cam.position.y + this.under, ground - cam.position.y < 3 ? ground : -1e9);
    const ws = wy.waterAt(cam.position.x, cam.position.z); if (ws > -1e6) { const u = p.dive > 0.5 || (big && st === 'swim' && p.pos.y + h < ws), dy = cam.position.y - ws; if (Math.abs(dy) < 0.25) cam.position.y = ws + (u ? -0.25 : 0.25); } // never cut by the water line
    if (!calm && st === 'ground' && sp > 1) { this.bobT += dt * sp * 0.62; const k = Math.min(1, sp / 6) * 0.012 * (1 - aw); cam.position.y += Math.sin(this.bobT * 2) * k; cam.position.x += cy * Math.sin(this.bobT) * k * 0.7; cam.position.z -= sy * Math.sin(this.bobT) * k * 0.7; }
    F.copy(cam.position).addScaledVector(B, -4); M.lookAt(cam.position, F, UP); cam.quaternion.setFromRotationMatrix(M);
    const lean = calm ? 0 : clamp((big ? p.bank || 0 : 0) * 0.22 + (st === 'glide' ? (p.turnRate || 0) * -0.03 : 0), -0.16, 0.16); this.roll = damp(this.roll, lean, 4, dt); if (Math.abs(this.roll) > 0.001) cam.quaternion.multiply(Q.setFromAxisAngle(C.set(0, 0, 1), this.roll));
    if (this.out > 0) { this.out = Math.max(0, this.out - real / this.outTime); const e = this.out * this.out * (3 - 2 * this.out); this.home.copy(cam.position); cam.position.lerp(this.outPos, e); cam.quaternion.slerp(this.outQ, e); }
    this.lens(this.out > 0 ? lerp(this.fov, this.outFov, this.out) : this.fov); cam.updateMatrixWorld(); cam.getWorldDirection(p.aim);
    if (p.fade3d) p.fade3d(this.dist < (big ? Math.min(h * 0.6, 4.5) : 0.95)); // too close to a wall: hide the own body instead of showing its inside
  }
  lens(f) { const c = this.g.camera, a = c.aspect, w = a < 1.2 ? f + (1.2 - a) * 22 : f; if (Math.abs(c.fov - w) > 0.02) { c.fov = w; c.updateProjectionMatrix(); } }

  /** The foe the free view follows: the nearest one, but it stays with the old one until another has been clearly closer for a while. */
  nearest(dt, p) { const n = this.g.combat.foe, o = this.softFoe; if (!n || !o || o.alive === false || o === n || !this.g.combat.fighters.includes(o)) { this.softT = 0; return (this.softFoe = n); } const d = (c) => Math.hypot(c.pos.x - p.pos.x, c.pos.z - p.pos.z); this.softT = d(n) < d(o) * 0.7 - 0.5 ? this.softT + dt : 0; return this.softT > 0.9 ? (this.softFoe = n) : o; }
  /** Is the way from an eye to the middle of a fighter free of hills, walls, thick leaves and of other bodies? */
  sees(ex, ey, ez, t) {
    const w = this.g.world, x1 = t.pos.x, y1 = t.pos.y + (t.height || 1.6) * 0.5, z1 = t.pos.z; for (let i = 1; i < 7; i++) { const k = i / 7, x = lerp(ex, x1, k), z = lerp(ez, z1, k), y = lerp(ey, y1, k); if (w.heightAt(x, z) > y + 0.1 && !w.caveAt?.(x, y, z)) return false; if (i < 6) { A.set(x, y, z); w.collide(A, 0.25); if ((A.x - x) ** 2 + (A.z - z) ** 2 > 1e-4) return false; } }
    this.body = false; const K = this.g.combat; if (K?.fighters && K.ext) { const dx = x1 - ex, dz = z1 - ez, l = Math.hypot(dx, dz) || 1; for (const c of K.fighters) { if (c === t || c === this.foe || c === K.me || c === this.p) continue; const px = c.pos.x - ex, pz = c.pos.z - ez, s = (px * dx + pz * dz) / l, q = Math.abs(px * dz - pz * dx) / l, e = K.ext(c, dz, -dx) * 0.8; if (s > -e && s < l - K.ext(t, dx, dz) && q < e && c.pos.y + (c.height || 1.6) * 0.8 > lerp(ey, y1, clamp(s / l))) { this.body = true; return false; } } }
    const f = w.flora, metas = f?.place?.metas; if (!f?.cells || !metas) return true; const dx = x1 - ex, dy = y1 - ey, dz = z1 - ez, L2 = dx * dx + dy * dy + dz * dz || 1, L = Math.sqrt(L2);
    for (const c of f.cells.values()) { if (!c.n || Math.hypot(c.x - (ex + x1) / 2, c.z - (ez + z1) / 2) > c.size * 0.71 + L * 0.5 + 4) continue; const M = c.M;
      for (let i = 0; i < c.n; i++) { if (c.hide[i] || c.bare[i]) continue; const o = i * 16, px = M[o + 12] - ex, pz = M[o + 14] - ez; if (px * px + pz * pz > L2 + 60) continue; const q = metas[c.K[i]].k, H = (q.h || 0.5) * c.S[i]; if (H < 1.1 || q.type === 'rock') continue; const tree = q.type === 'tree', r = H * (tree ? 0.26 : 0.55), py = M[o + 13] + H * (tree ? 0.72 : 0.42) - ey, k = (px * dx + py * dy + pz * dz) / L2; if (k < -r / L || k > 0.9 - r * 0.5 / L) continue; const kk = clamp(k), a = px - dx * kk, b = py - dy * kk, d = pz - dz * kk; if (a * a + b * b + d * d < r * r * 0.7) return false; } }
    return true;
  }
  /** A few times a second: does something stand in the way? Then the view rises, or it changes to the other shoulder. */
  watch(dt, foe, me, h) {
    this.hill = damp(this.hill, this.hillTo, 2.6, dt); this.flipT -= dt; if ((this.lookT -= dt) > 0) return; this.lookT = 0.24; const c = this.g.camera.position, W = this.wide || 6, near = this.safe < W * 0.8, shut = !this.sees(c.x, c.y, c.z, me) || !this.sees(c.x, c.y, c.z, foe);
    this.tight = near || shut ? this.tight + 1 : 0; const top = near || (shut && !this.body) ? 0.46 : 0.12; /* only a little for another creature: it walks on */ this.hillTo = near || shut ? Math.min(Math.max(top, this.hillTo - 0.05), this.hillTo + 0.13) : Math.max(0, this.hillTo - 0.03);
    if (this.tight > 2 && this.flipT <= 0) { const y = Math.atan2(this.pivot.x - foe.pos.x, this.pivot.z - foe.pos.z) - this.sideSign * this.turn, cp = Math.cos(this.p.camPitch); D.set(Math.sin(y) * cp, Math.sin(this.p.camPitch), Math.cos(y) * cp); const x = this.pivot.x + D.x * W, ey = this.pivot.y + D.y * W, z = this.pivot.z + D.z * W; if (this.free(this.pivot, D, W) > Math.max(W * 0.75, this.safe) && this.sees(x, ey, z, me) && this.sees(x, ey, z, foe)) { this.sideSign = -this.sideSign; this.flipT = 3; this.tight = 0; } else this.flipT = 0.6; }
  }
  /** Reads how much of the picture the buttons and the bars take, a few times a second at most. */
  glass(boss) {
    if ((this.seeT -= this.g.dt || 0.016) > 0) return; this.seeT = 0.6; const H = innerHeight || 720, kit = (this.kitEl ||= document.querySelector('.kit')), bar = (this.barEl ||= document.querySelector('.boss')); let lo = 0.2, hi = 0.14;
    if (kit && !kit.classList.contains('off')) { const r = kit.getBoundingClientRect(); if (r.height > 4 && r.top > H * 0.45) lo = 1 - r.top / H; } if (boss && bar) { const r = bar.getBoundingClientRect(); if (r.height > 4 && r.bottom < H * 0.4) hi = Math.max(hi, r.bottom / H + 0.01); }
    this.lowTo = clamp(-1 + 2 * (lo + 0.015), -0.76, -0.3); this.highTo = clamp(1 - 2 * hi, 0.42, 0.76);
  }
  /** The nearest camera from which both fighters are seen whole: my feet stand on the line `low`, right above the buttons, everything else stays under the line `high`. Returns the way from the pivot to the camera.
   *  Every edge of a body gives a straight limit for the camera in view space, so the answer is exact and costs almost nothing. */
  frame(dt, foe, me, h, near, sy, cy, spn, cp) {
    const cam = this.g.camera, boss = this.g.combat?.boss?.creature; this.glass(boss); this.low = damp(this.low, this.lowTo ?? this.low, 5, dt); this.high = damp(this.high, this.highTo ?? this.high, 5, dt); const lo = this.low, hi = this.high;
    const a = cam.aspect || 1.6, T = Math.tan((a < 1.2 ? this.fov + (1.2 - a) * 22 : this.fov) * Math.PI / 360), X = T * a * 0.8, mr = Math.min((this.g.combat?.girth?.(me) || me.radius || 0.45) * 1.35, h * 0.9 + 0.3); let Lo = 1e9, Up = -1e9, Xl = 1e9, Xr = -1e9, mine = 1e9; const feet = -this.headY, H1 = this.huge;
    const put = (x, y, z, r, own, l) => { // a point of a body, relative to the pivot: x z along the ground, r = half its width, l = half its length as it is seen
      const rx = x * cy - z * sy, fz = -(x * sy + z * cy), v = y * cp + fz * spn, d = fz * cp - y * spn, n = d - r * 0.7; if (own) mine = Math.min(mine, v - r * 0.7 * spn - lo * T * n); Lo = Math.min(Lo, v - r * 0.7 * spn - lo * T * n); Up = Math.max(Up, v + r * 0.4 * spn - hi * T * d); Xl = Math.min(Xl, rx - l + X * d); Xr = Math.max(Xr, rx + l - X * d);
    };
    const ml = mr + (foe ? this.half[0] : 0); put(0, feet + h * 0.5 * H1, 0, mr * (1 - H1 * 0.5), true, ml); put(0, feet + h * (1 - 0.1 * H1), 0, mr * (1 - H1 * 0.5), false, ml * (1 - H1 * 0.4)); let cap = 15 + h * 2; /* of a giant in a fight with somebody small only the head and the shoulders have to be in view */
    if (foe) { const x = this.foeP.x - this.pivot.x, y = this.foeP.y - this.pivot.y, z = this.foeP.z - this.pivot.z, fh = this.foeH || 1.6, r = this.foeR * 1.45; { const d1 = this.back, d2 = Math.max(1, d1 - x * sy - z * cy); this.thirds = (x * cy - z * sy) * d1 / (d1 + d2); } /* you and the foe equally far from the middle */ put(x, y, z, r, false, r + this.half[1]); put(x, y + fh * 1.08 + 0.25, z, r, false, r + this.half[1]); this.most = Math.max(8.5, h / (2 * T * (me === this.p ? 0.105 : 0.08))); /* nobody gets smaller than that */ cap = Math.min(70, this.most, 17 + h + fh * 1.3 + Math.max(0, y) * 0.5); }
    // the closest place that still shows everything, but never nearer than the play distance
    const need = Math.max((Up - Lo) / (T * (hi - lo)), (Xr - Xl) / (2 * X)) * Math.max(1, this.zoom), own = h / (2 * T * lerp(boss ? 0.42 : me === this.p ? 0.34 : 0.38, 0.8, H1)) /* your own body takes 34 to 42 percent of the height at most */ * this.zoom, least = foe ? Math.max(own, 2.2) : Math.max(near, own), want = clamp(need, least, Math.max(cap, least)); this.back = this.fresh || !(this.frameW > 0.02) ? want : damp(this.back, want, want > this.back ? 5.5 : 2.2, dt); const c = -this.back + this.kickX * -0.35;
    const extra = Math.min(0, Lo - mine), both = foe ? this.thirds : 0, mid = foe ? clamp(both, Xr - X * this.back, Math.max(Xr - X * this.back, Xl + X * this.back)) : this.side; this.lift = this.fresh ? extra : damp(this.lift, extra, 5, dt); this.slide = this.fresh ? mid : damp(this.slide, mid, 6, dt); const u = mine + lo * T * c + this.lift, x = this.slide;
    return this.off.set(x * cy - u * sy * spn - c * sy * cp, u * cp - c * spn, -x * sy - u * cy * spn - c * cy * cp);
  }

  /** How far the way from o along d is free, up to max. Checks ground, platforms and solid things. */
  /** The skin of a huge creature stops the view like a wall, so that nobody ever looks out of a belly. Between its legs there is room. */
  skin(o, d, max, me) {
    const K = this.g.combat; if (!K?.edge || !K.fighters) return max; for (const c of K.fighters) { if (c === me || (c.size || 0) < 7 || c.gone) continue; const lo = c.pos.y + K.under(c), hi = c.pos.y + (c.height || 4) * 0.97, n = Math.min(14, Math.ceil(max / 1.2)); for (let i = 0; i <= n; i++) { const t = max * i / n, y = o.y + d.y * t; if (y < lo || y > hi || K.edge(c, o.x + d.x * t, o.z + d.z * t) > 0.35) continue; if (i > 0) max = Math.max(1.4, t - max / n); break; } } return max;
  }
  free(o, d, max) {
    const home = this.g.world.places?.indoor; if (home?.cur?.solid && max > 0) return home.free(o, d, max); // in a house the room itself says how far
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
