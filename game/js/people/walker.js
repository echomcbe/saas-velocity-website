// How the human gets around: run, sprint, jump, climb, vault, slide, swim, dive and glide. It moves player.pos and player.vel and names what the body is doing in player.state.
import * as THREE from 'three';
import { clamp, lerp, smooth, damp, dampAng, angDiff } from '../util.js';
import { Glider } from './glider.js';
import { inAir } from './air.js';

export const MOVE = { walk: 1.9, run: 5.6, sprint: 8.8, aim: 2.2, lock: 4.9, accel: 34, stop: 40, jump: 8.2, up: 21, down: 29, fall: 44, coyote: 0.12, buffer: 0.15, airAccel: 14, step: 0.52, climb: 2.1, swim: 3.1, swimFast: 5, float: 1.28, slopeMax: 1.12, glideSpeed: 9.5, glideFast: 15, sink: 1.7, breath: 45, hardFall: 17, hurtFall: 17 };
const N = new THREE.Vector3(), T = new THREE.Vector3(), O = new THREE.Vector3(), W = new THREE.Vector3();

export function slopeAt(w, x, z, out) { // unit normal of the land; returns steepness (rise over run)
  if (w.normalAt) { w.normalAt(x, z, out); if (!(out.y > 0.001)) out.y = 0.001; } else { const e = 0.35; out.set(w.heightAt(x - e, z) - w.heightAt(x + e, z), 2 * e, w.heightAt(x, z - e) - w.heightAt(x, z + e)).normalize(); }
  return Math.hypot(out.x, out.z) / out.y;
}

export class Walker {
  constructor(g, p) { this.g = g; this.p = p; this.since = 0; this.airT = 0; this.jumpBuf = 0; this.jumped = false; this.lockMove = 0; this.top = 0; this.skid = 0; this.push = 0; this.path = null; this.glider = new Glider(g); this.glider.addTo(g.scene); this.climbN = new THREE.Vector3(0, 0, 1); this.leap = 0; this.blocked = 0; this.stepUp = 0; this.wetT = 0; this.calmT = 0; this.wall = new THREE.Vector3(); }
  reset() { const p = this.p; p.state = 'ground'; this.path = null; this.airT = this.since = this.jumpBuf = this.skid = this.lockMove = 0; this.glider.open(false); p.dive = 0; p.visY = 0; this.top = p.pos.y; }

  update(dt) {
    const p = this.p, I = this.g.input, free = p.canMove; this.wx = p.wish.x; this.wz = p.wish.z; this.wl = free && this.lockMove <= 0 ? p.wishLen : 0; if (this.lockMove > 0) this.lockMove -= dt; if (this.jumpBuf > 0) this.jumpBuf -= dt; if (free && I.hit('jump')) this.jumpBuf = MOVE.buffer; p.sprinting = false; p.crouch = damp(p.crouch, 0, 12, dt); this.stepUp = 0;
    if (p.dive > 0 && p.state !== 'swim') p.dive = damp(p.dive, 0, 8, dt); if (p.state !== 'swim') p.breath = Math.min(1, p.breath + dt / 3);
    const f = STEP[p.state] || 'ground'; this[f](dt);
    this.glider.update(dt, p); p.visY = damp(p.visY, 0, 15, dt); if (Math.abs(p.visY) < 0.002) p.visY = 0;
  }
  tired(n, dt = 1) { this.p.useStamina(n * dt); }
  faceTo(yaw, rate, dt) { const p = this.p; p.yaw = dampAng(p.yaw, yaw, rate, dt); }

  // ---------- on the ground
  ground(dt) {
    const p = this.p, I = this.g.input, v = p.vel, w = this.g.world, wl = this.wl, busy = p.acting, ms = p.moveScale ?? 1, foe = p.lockTarget, aim = p.aiming; let sp = Math.hypot(v.x, v.z);
    const sprint = wl > 0.4 && I.is('sprint') && !p.spent && !aim && !p.burden && ms > 0.7 && !busy; p.sprinting = sprint; let top = aim ? MOVE.aim : p.burden ? 2.6 : sprint ? MOVE.sprint : wl < 0.6 ? lerp(0.9, 2.4, wl / 0.6) : lerp(3.2, foe ? MOVE.lock : MOVE.run, (wl - 0.6) / 0.4); if (sprint) this.tired(p.g.combat?.inFight ? 12 : 8, dt); top *= Math.min(ms, 1.2) * p.vigour;
    if (wl < 0.05) top = 0; const ax = Math.sin(p.yaw), az = Math.cos(p.yaw), px = p.pos.x, pz = p.pos.z; const dirx = wl > 0.05 ? this.wx / wl : ax, dirz = wl > 0.05 ? this.wz / wl : az, h0 = p.pos.y, ah = w.groundAt(px + dirx * 0.7, h0, pz + dirz * 0.7), sl = clamp((ah - h0) / 0.7, -1.2, 1.2); p.slopeAhead = damp(p.slopeAhead, sl, 8, dt); if (sl > 0) top *= 1 - Math.min(0.42, sl * 0.4); else top *= 1 + Math.min(0.08, -sl * 0.12);
    // speeding up, slowing down and turning
    let tx = dirx * top, tz = dirz * top; const wantYaw = Math.atan2(dirx, dirz), vy = Math.atan2(v.x, v.z), turn = sp > 0.5 ? angDiff(vy, wantYaw) : 0;
    if (this.skid > 0) { this.skid -= dt; const k = Math.exp(-13 * dt); v.x *= k; v.z *= k; if (this.skid < 0.09) this.faceTo(wantYaw, 26, dt); if (this.skid <= 0 && top > 0) { v.x = dirx * 3; v.z = dirz * 3; } }
    else if (top > 0 && sp > 7 && Math.abs(turn) > 2.1 && !foe && !this.g.combat?.inFight) { this.skid = 0.2; p.sound('skid', 0.5); p.puff(0.8); }
    else if (sp > 6.2 && top > 6 && Math.abs(turn) < 2.1) { const r = lerp(8.5, 5.2, clamp((sp - 6.2) / 2.6)) * dt, a = vy + clamp(turn, -r, r), s2 = damp(sp, top, sp < top ? 3.4 : 7, dt); v.x = Math.sin(a) * s2; v.z = Math.cos(a) * s2; }
    else { if (top > 0 && sp < 1.2 && this.wl > 0.5) { const k = Math.min(top, 1.7); if (v.x * dirx + v.z * dirz < k) { v.x = dirx * k; v.z = dirz * k; } } const dx = tx - v.x, dz = tz - v.z, l = Math.hypot(dx, dz), a = (top > 0 ? (sprint && sp > 5 ? 11 : MOVE.accel) : MOVE.stop) * dt; if (l <= a || l < 1e-4) { v.x = tx; v.z = tz; } else { v.x += dx / l * a; v.z += dz / l * a; } }
    // where the body looks
    if (!busy && this.skid <= 0) {
      if (aim) this.faceTo(p.camYaw + Math.PI, 16, dt); else if (foe && !sprint) { if (p.rolling <= 0) this.faceTo(Math.atan2(foe.pos.x - px, foe.pos.z - pz), 15, dt); } else if (wl > 0.1 && p.rolling <= 0) this.faceTo(wantYaw, lerp(15, 9, clamp((sp - 5) / 4)), dt); else if (p.faceYaw !== null) this.faceTo(p.faceYaw, 9, dt); }
    // go
    this.go(v.x * dt, v.z * dt, true); sp = Math.hypot(v.x, v.z); const P = p.pos, h = w.groundAt(P.x, P.y, P.z), land = w.heightAt(P.x, P.z), drop = P.y - h, flatFloor = h > land + 0.04; const steep = flatFloor ? 0 : slopeAt(w, P.x, P.z, N); p.steep = steep;
    if (p.vel.y > 0.5) { this.takeoff(); return; } // thrown up by something else
    if (drop > Math.max(0.45, sp * dt * 1.6)) { p.state = 'air'; this.since = 0; this.airT = 0; this.jumped = false; this.top = P.y; v.y = 0; p.human.air.lead = p.human.foot[0].z > p.human.foot[1].z ? 0 : 1; this.air(dt); return; }
    const before = P.y; P.y = h; if (Math.abs(before - h) > 0.07 && (flatFloor || this.wasFlat)) p.visY = clamp(p.visY + before - h, -0.55, 0.55); this.wasFlat = flatFloor; v.y = 0; this.top = P.y; p.safeStand(dt, steep);
    const wt = w.waterAt(P.x, P.z) - h; p.wade = clamp(wt, 0, 1.2); if (wt > 1.12) { this.toSwim(0); return; } if (wt > 0.25 && sp > 0.4) { const k = 1 - Math.min(0.5, wt * 0.45); P.x -= v.x * dt * (1 - k); P.z -= v.z * dt * (1 - k); }
    if (steep > 1.25) { const up = -(this.wx * N.x + this.wz * N.z); if (up > 0.35 * Math.max(0.2, wl) && wl > 0.3 && p.stamina > 4) { if ((this.push += dt) > 0.06) { this.toClimb(); return; } } else if (steep > 1.35 && !busy) { if ((this.slip = (this.slip || 0) + dt) > 0.12) { this.slip = 0; p.state = 'slide'; p.sound('slide', 0.5); return; } } } else { this.slip = 0; if (!this.blocked) this.push = 0; }
    if (this.blocked > 0 && wl > 0.3) { if (!this.obstacle(dt, sprint) && this.push > 0.2 && !busy && p.state === 'ground' && p.stamina > 4 && this.sheer()) return; } else if (this.blocked <= 0) this.push = Math.max(0, this.push - dt * 3); this.blocked = Math.max(0, this.blocked - dt);
    if (this.jumpBuf > 0 && !busy && !aim) this.jump();
  }
  jump() { // a hop over, up onto, or simply up
    const p = this.p; this.jumpBuf = 0; if (p.burden) return; if (this.wl > 0.3 && this.obstacle(0, true)) return; const sp = Math.hypot(p.vel.x, p.vel.z); p.vel.y = MOVE.jump * (p.tired ? 0.93 : 1); if (this.wl > 0.1 && sp < 4) { p.vel.x = this.wx * 4; p.vel.z = this.wz * 4; } p.stop(); p.sound('jump', 0.5); this.takeoff(true);
  }
  takeoff(own) { const p = this.p; p.state = 'air'; this.airT = 0; this.since = 9; this.jumped = !!own; this.top = p.pos.y; this.carry = Math.max(MOVE.run * 0.9, Math.hypot(p.vel.x, p.vel.z)); const h = p.human; h.air.lead = h.phase < 0.5 ? 1 : 0; p.crouch = 0; }

  /** One move over the ground with walls, steps and steep land. */
  go(dx, dz, ground) {
    const p = this.p, P = p.pos, w = this.g.world, len = Math.hypot(dx, dz); if (len < 1e-6) { w.collide(P, p.radius); return; } const n = Math.min(12, Math.ceil(len / 0.24)), sx = dx / n, sz = dz / n; let hit = false;
    for (let i = 0; i < n; i++) {
      const ox = P.x, oz = P.z; P.x += sx; P.z += sz; w.collide(P, p.radius); const cx = P.x - ox - sx, cz = P.z - oz - sz; if (cx * cx + cz * cz > sx * sx * 0.02 + sz * sz * 0.02 + 1e-7) { hit = true; this.wall.set(cx, 0, cz).normalize(); }
      const h = w.groundAt(P.x, P.y, P.z), rise = h - P.y, land = w.heightAt(P.x, P.z), isLand = h <= land + 0.04;
      if (isLand && rise > 0) { const s = slopeAt(w, P.x, P.z, N); if (s > MOVE.slopeMax && ground) { const nl = Math.hypot(N.x, N.z) || 1, ux = N.x / nl, uz = N.z / nl, into = -((P.x - ox) * ux + (P.z - oz) * uz); if (into > 0) { const k = into * clamp((s - MOVE.slopeMax) * 4, 0, 1); P.x += ux * k; P.z += uz * k; hit = hit || k > into * 0.5; if (k > into * 0.5) this.wall.set(ux, 0, uz); } } if (ground) P.y = w.groundAt(P.x, P.y, P.z); }
      else if (rise > (ground ? MOVE.step : 0.34)) { hit = true; const h1 = w.groundAt(P.x, P.y, oz) - P.y, h2 = w.groundAt(ox, P.y, P.z) - P.y, lim = ground ? MOVE.step : 0.34; if (h1 <= lim) { P.z = oz; this.wall.set(0, 0, -Math.sign(sz || 1)); } else if (h2 <= lim) { P.x = ox; this.wall.set(-Math.sign(sx || 1), 0, 0); } else { P.x = ox; P.z = oz; this.wall.set(-sx, 0, -sz).normalize(); } }
      else if (rise > 0.02 && ground && !isLand) { p.visY = clamp(p.visY - rise, -0.55, 0.55); P.y = h; }
    }
    if (hit) { const into = -(p.vel.x * this.wall.x + p.vel.z * this.wall.z); if (into > 0) { p.vel.x += this.wall.x * into * 0.9; p.vel.z += this.wall.z * into * 0.9; } this.blocked = 0.1; }
  }

  // ---------- things in the way: hop over low ones, pull up onto high ones
  obstacle(dt, eager) {
    const p = this.p, w = this.g.world, P = p.pos, l = this.wl || 1, fx = this.wl > 0.1 ? this.wx / l : Math.sin(p.yaw), fz = this.wl > 0.1 ? this.wz / l : Math.cos(p.yaw); this.push += dt; const ready = eager || this.push > 0.16; if (!ready) return false; const r = p.radius;
    // a floor to stand on, up to 2.7 m above the feet
    for (const d of [r + 0.3, r + 0.6]) {
      const x = P.x + fx * d, z = P.z + fz * d, land = w.heightAt(x, z); let h = Math.max(w.groundAt(x, P.y, z), w.groundAt(x, P.y + 1.45, z)); const up = h - P.y; if (up < 0.5 || up > 2.7) continue; if (h <= land + 0.04) { const e = w.heightAt(P.x + fx * (d - 0.35), P.z + fz * (d - 0.35)); if ((h - e) / 0.35 < 1.6) continue; }
      const tx = x + fx * 0.25, tz = z + fz * 0.25, th = w.groundAt(tx, h, tz); if (Math.abs(th - h) > 0.35) { if (h - th > 0.35 && up < 1.3 && eager) return this.vault(fx, fz, h, d); continue; } O.set(tx, h + 0.05, tz); w.collide(O, r * 0.8); if (Math.hypot(O.x - tx, O.z - tz) > 0.2) continue; if (up > 1.3 && p.stamina < 5) return false; return this.mantle(tx, h, tz, up);
    }
    // a low fence, rock or wall that is only a solid thing
    if (eager && this.blocked > 0 || dt === 0) { const a = r + 0.35; O.set(P.x + fx * a, P.y + 0.15, P.z + fz * a); const x0 = O.x, z0 = O.z; w.collide(O, r * 0.6); const low = Math.hypot(O.x - x0, O.z - z0) > 0.03; if (low) { O.set(x0, P.y + 1.15, z0); w.collide(O, r * 0.6); if (Math.hypot(O.x - x0, O.z - z0) < 0.03) return this.vault(fx, fz, P.y + 0.95, a); } }
    return false;
  }
  vault(fx, fz, top, d) {
    const p = this.p, w = this.g.world, P = p.pos; for (const far of [d + 1.15, d + 1.7, d + 2.3]) { const x = P.x + fx * far, z = P.z + fz * far, h = w.groundAt(x, P.y + 0.4, z); if (h > P.y + 0.7 || h < P.y - 2.4) continue; O.set(x, h + 0.1, z); w.collide(O, p.radius); if (Math.hypot(O.x - x, O.z - z) > 0.08) continue; const sp = Math.max(4.2, Math.hypot(p.vel.x, p.vel.z)), t = clamp(far / sp, 0.36, 0.55); this.start(x, h, z, t, 'vault', Math.max(top, P.y + 0.6) - 0.35, sp); p.human.play('vault', { time: t + 0.06 }); p.sound('vault', 0.5); this.tired(3); return true; } return false;
  }
  mantle(x, h, z, up) { const p = this.p, low = up < 1.35, t = low ? 0.42 : 0.5 + up * 0.09; this.start(x, h, z, t, low ? 'hop' : 'mantle', h + 0.05, low ? 3 : 1.2); p.human.play(low ? 'vault' : 'mantle', { time: t + 0.08 }); p.sound(low ? 'vault' : 'climb', 0.5); this.tired(low ? 3 : 9); return true; }
  start(x, y, z, T0, kind, top, out) { const p = this.p, a = p.pos; this.path = { x0: a.x, y0: a.y, z0: a.z, x, y, z, T: T0, t: 0, kind, top, out }; p.state = 'path'; p.vel.set(0, 0, 0); this.jumpBuf = 0; this.push = 0; this.blocked = 0; this.path.yaw = Math.atan2(x - a.x, z - a.z); }
  pathStep(dt) {
    const p = this.p, q = this.path; if (!q) { p.state = 'ground'; return; } q.t += dt; const u = clamp(q.t / q.T); this.faceTo(q.yaw, 20, dt); let e, y; if (q.kind === 'vault') { e = u; const k = Math.sin(Math.PI * Math.min(1, u * 1.05)); y = lerp(q.y0, q.y, smooth(0.35, 1, u)) + Math.max(0, q.top - Math.max(q.y0, q.y)) * k; } else { e = smooth(q.kind === 'hop' ? 0.3 : 0.46, 1, u); y = lerp(q.y0, q.y, smooth(0, q.kind === 'hop' ? 0.7 : 0.72, u)); }
    p.pos.set(lerp(q.x0, q.x, e), y, lerp(q.z0, q.z, e)); if (u >= 1) { this.path = null; p.state = 'ground'; p.pos.y = this.g.world.groundAt(q.x, q.y + 0.3, q.z); if (p.pos.y < q.y - 0.5) { p.pos.y = q.y; this.takeoff(); } const o = this.wl > 0.2 ? q.out : 0; p.vel.set(Math.sin(q.yaw) * o, 0, Math.cos(q.yaw) * o); this.top = p.pos.y; if (q.kind === 'vault') p.human.landed(3); }
  }

  // ---------- in the air
  air(dt) {
    const p = this.p, I = this.g.input, v = p.vel, P = p.pos, w = this.g.world, wl = this.wl; this.airT += dt; this.since += dt; if (this.jumped && v.y > 3 && !I.is('jump')) v.y = Math.max(3, v.y - 60 * dt); const near = Math.abs(v.y) < 1.6 && this.jumped ? 0.72 : 1; v.y = Math.max(-MOVE.fall, v.y - (v.y > 0 ? MOVE.up : MOVE.down) * near * dt);
    if (wl > 0.05) { const top = Math.max(this.carry || MOVE.run, 4.4) * wl, dx = this.wx / wl * top - v.x, dz = this.wz / wl * top - v.z, l = Math.hypot(dx, dz), a = Math.min(l, MOVE.airAccel * dt); if (l > 1e-4) { v.x += dx / l * a; v.z += dz / l * a; } if (!p.acting) { if (p.lockTarget && !I.is('sprint')) this.faceTo(Math.atan2(p.lockTarget.pos.x - P.x, p.lockTarget.pos.z - P.z), 10, dt); else this.faceTo(Math.atan2(this.wx, this.wz), 6, dt); } } else { const k = Math.exp(-1.1 * dt); v.x *= k; v.z *= k; }
    if (this.jumpBuf > 0) { if (!this.jumped && this.airT < MOVE.coyote) { this.jump(); if (p.state !== 'air') return; } else if (this.airT > 0.16 && v.y < 5 && p.stamina > 4 && !p.burden && P.y - w.groundAt(P.x, P.y, P.z) > 1.5) { this.toGlide(); return; } }
    const y0 = P.y; this.go(v.x * dt, v.z * dt, false); if (this.blocked > 0 && wl > 0.25 && v.y < 5 && !p.acting) { if (this.obstacle(0, true)) return; } this.blocked = Math.max(0, this.blocked - dt);
    P.y += v.y * dt; if (P.y > this.top) this.top = P.y; const h = w.groundAt(P.x, Math.max(y0, P.y), P.z), wt = w.waterAt(P.x, P.z); if (wt - h > 1.12 && P.y < wt - 0.9) { this.toSwim(-v.y); return; }
    if (P.y <= h && (v.y <= 0 || h - P.y > 0.05)) { if (h <= w.heightAt(P.x, P.z) + 0.04 && slopeAt(w, P.x, P.z, N) > 1.3) { const up = -(this.wx * N.x + this.wz * N.z); if (up > 0.3 && wl > 0.3 && p.stamina > 6) { P.y = h; this.toClimb(); return; } if (v.y < -4) { const into = v.dot(N); v.addScaledVector(N, -into); } P.y = h; p.state = 'slide'; this.falls(0.6); return; } P.y = h; this.landing(-v.y); }
  }
  falls(k = 1) { const p = this.p, d = (this.top - p.pos.y) * k; this.top = p.pos.y; if (d > MOVE.hurtFall && !p.invulnerable) { const n = Math.round(Math.min(p.maxHp * 0.85, (d - MOVE.hurtFall + 2) * p.maxHp * 0.028)); p.hurtSelf(n, 'fall'); } return d; }
  landing(sp) {
    const p = this.p, v = p.vel; v.y = 0; p.state = 'ground'; const d = this.falls(); this.since = 0; p.human.landed(sp); p.puff(clamp(sp / 14, 0.2, 1.4)); p.sound(sp > 13 ? 'land_hard' : 'land', clamp(sp / 16, 0.15, 0.9)); const run = this.wl > 0.4;
    if (sp > MOVE.hardFall && this.jumpBuf <= 0) { if (run && d < MOVE.hurtFall + 6) { p.roll(this.wx, this.wz, true); } else { p.human.play('landhard'); this.lockMove = 0.42; v.x *= 0.2; v.z *= 0.2; p.g.fx?.shake?.(0.12, 0.2); } } else if (!run) { v.x *= 0.35; v.z *= 0.35; } if (this.jumpBuf > 0) this.jump();
  }

  // ---------- steep land: climb it or slide down it
  toClimb() { const p = this.p; if (p.burden) return; p.state = 'climb'; p.stop(); this.push = 0; this.leap = 0; slopeAt(this.g.world, p.pos.x, p.pos.z, this.climbN); p.vel.set(0, 0, 0); this.top = p.pos.y; p.sound('climb', 0.4); }
  /** The foot of a wall of rock that begins at once: take hold of it. */
  sheer() {
    const p = this.p, w = this.g.world, P = p.pos, l = this.wl || 1, fx = this.wx / l, fz = this.wz / l; for (const d of [0.06, 0.13, 0.22, 0.32, 0.45]) {
      const x = P.x + fx * d, z = P.z + fz * d, h = w.heightAt(x, z), up = h - P.y; if (up < 0.06 || w.groundAt(x, P.y + 0.4, z) > h + 0.04 || slopeAt(w, x, z, N) < 1.25 || -(fx * N.x + fz * N.z) < 0.35) continue; if (up > 1.4) return false; P.x = x; P.z = z; P.y = h; p.visY = clamp(p.visY - up, -1.2, 0.55); this.toClimb(); return true;
    } return false;
  }
  climb(dt) {
    const p = this.p, w = this.g.world, P = p.pos, I = this.g.input, s0 = slopeAt(w, P.x, P.z, N); this.climbN.lerp(N, 1 - Math.exp(-9 * dt)).normalize(); const n = this.climbN, nl = Math.hypot(n.x, n.z) || 1, ux = -n.x / nl, uz = -n.z / nl, steep = nl / Math.max(0.05, n.y); this.top = P.y; const wx = this.wx, wz = this.wz, up = wx * ux + wz * uz, side = wx * uz - wz * ux; this.leap = Math.max(0, this.leap - dt);
    const sp = (this.leap > 0 ? 5.4 : MOVE.climb) * p.vigour; p.climbUp = up * (this.leap > 0 ? 2 : 1); p.climbSide = side; const cos = 1 / Math.hypot(1, steep), mx = (ux * up * cos + uz * side) * sp, mz = (uz * up * cos - ux * side) * sp; const ox = P.x, oz = P.z, oy = P.y; P.x += mx * dt; P.z += mz * dt; w.collide(P, p.radius); P.y = w.groundAt(P.x, P.y, P.z); if (Math.abs(P.y - oy) > 1) P.y = lerp(oy, P.y, 0.5); p.vel.set((P.x - ox) / dt, (P.y - oy) / dt, (P.z - oz) / dt); p.climbPitch = Math.PI / 2 - Math.atan(steep); this.faceTo(Math.atan2(ux, uz), 12, dt); const moving = Math.abs(up) + Math.abs(side) > 0.15; this.tired(moving ? 7.5 : 1.5, dt); if (moving) p.climbStep(dt);
    if (this.jumpBuf > 0) { this.jumpBuf = 0; if (up > 0.2 && p.stamina > 12) { this.leap = 0.3; this.tired(12); p.sound('jump', 0.4); } else { p.vel.set(n.x / nl * 5.5, 6, n.z / nl * 5.5); p.yaw = Math.atan2(n.x, n.z); this.takeoff(true); return; } }
    if (p.stamina <= 0) { p.state = 'slide'; return; } if (s0 < 0.95 && steep < 1.15 || w.groundAt(P.x, P.y, P.z) > w.heightAt(P.x, P.z) + 0.05) { p.state = 'ground'; p.vel.multiplyScalar(0.8); p.vel.y = 0; if (up > 0.2) { p.vel.x = ux * 2.4; p.vel.z = uz * 2.4; } return; } if (up < -0.2 && steep < 1.4) { p.state = 'ground'; return; } if (I.hit('dodge') && p.canMove) { p.vel.set(n.x / nl * 1.5, 0, n.z / nl * 1.5); p.state = 'slide'; return; }
    const wt = w.waterAt(P.x, P.z); if (wt - P.y > 1.2 && up <= 0) this.toSwim(0);
  }
  slide(dt) {
    const p = this.p, w = this.g.world, P = p.pos, v = p.vel, s = slopeAt(w, P.x, P.z, N), nl = Math.hypot(N.x, N.z) || 1, ux = N.x / nl, uz = N.z / nl, g = 20 * s / Math.hypot(1, s), fr = 5.5 + (s < 0.7 ? 9 : 0); v.y = 0; let sp = Math.hypot(v.x, v.z); v.x += ux * g * dt; v.z += uz * g * dt; if (this.wl > 0.1) { const sd = this.wx * uz - this.wz * ux; v.x += uz * sd * 9 * dt; v.z -= ux * sd * 9 * dt; } sp = Math.hypot(v.x, v.z); const f = Math.max(0, sp - (fr + Math.max(0, sp - 9) * 2) * dt) / Math.max(sp, 1e-4), m = Math.min(1, 14 / Math.max(14, sp)); v.x *= f * m; v.z *= f * m; sp *= f * m;
    if (sp > 0.6) this.faceTo(Math.atan2(v.x, v.z), 9, dt); this.go(v.x * dt, v.z * dt, true); const h = w.groundAt(P.x, P.y, P.z); if (P.y - h > Math.max(0.6, sp * dt * 3)) { v.y = -sp * 0.4; p.state = 'air'; this.airT = 0; this.since = 9; this.jumped = false; return; } P.y = h; p.slidePitch = Math.atan(s); this.top = Math.min(this.top, P.y + 3); if ((this.dust = (this.dust || 0) - dt) < 0) { this.dust = 0.14; p.puff(0.5); p.sound('slide', clamp(sp / 14, 0.1, 0.5)); }
    const wt = w.waterAt(P.x, P.z) - P.y; if (wt > 1.12) { this.toSwim(sp * 0.4); return; } if (this.jumpBuf > 0) { this.jumpBuf = 0; v.x += N.x * 3; v.z += N.z * 3; v.y = 7.4; this.takeoff(true); p.sound('jump', 0.5); return; } const up = -(this.wx * N.x + this.wz * N.z); if (up > 0.35 && this.wl > 0.4 && s > 1.25 && p.stamina > 15 && sp < 7) { this.toClimb(); return; } if (s < 0.75 && sp < 5.4 || s < 0.45 && sp < 9 || h > w.heightAt(P.x, P.z) + 0.05) p.state = 'ground';
  }

  // ---------- water
  toSwim(speed) { const p = this.p, w = this.g.world, s = w.waterAt(p.pos.x, p.pos.z); p.state = 'swim'; p.stop(); this.falls(0.35); this.under = false; this.path = null; this.glider.open(false); p.visY = 0; if (speed > 2) { p.splash(clamp(speed / 12, 0.3, 1.6), s); p.vel.y = -Math.min(7, speed * 0.55); } else p.vel.y = Math.min(p.vel.y, 0); const k = speed > 6 ? 0.4 : 0.8; p.vel.x *= k; p.vel.z *= k; }
  swim(dt) {
    const p = this.p, I = this.g.input, w = this.g.world, P = p.pos, v = p.vel, s = w.waterAt(P.x, P.z), f = w.groundAt(P.x, P.y, P.z), wl = this.wl, ms = p.moveScale ?? 1; this.top = P.y; if (s - f < 1.0 || s < -1e6) { p.state = P.y > f + 0.6 ? 'air' : 'ground'; if (p.state === 'ground') { p.visY = clamp(P.y - f, -0.5, 0.5); P.y = f; } p.dive = 0; this.airT = 0; this.since = 9; this.jumped = false; return; }
    const line = s - MOVE.float * (p.human.height / 1.75), fast = wl > 0.4 && I.is('sprint') && !p.spent; p.sprinting = fast; if (fast) this.tired(9, dt); const top = (fast ? MOVE.swimFast : MOVE.swim) * Math.min(1, ms) * p.vigour; const down = p.canMove && I.is('dodge'), upk = p.canMove && I.is('jump');
    if (!this.under) { // at the surface
      const dx = this.wx * top - v.x, dz = this.wz * top - v.z, l = Math.hypot(dx, dz), a = Math.min(l, 9 * dt); if (l > 1e-4) { v.x += dx / l * a; v.z += dz / l * a; } const off = line + Math.sin(this.g.time * 1.9) * 0.035 - P.y; v.y += (off * 26 - v.y * 5.2) * dt; if (down) { this.under = true; v.y = -3.2; p.sound('dive', 0.5); } p.breath = Math.min(1, p.breath + dt / 2.2); if (this.jumpBuf > 0 && off < 0.35) { this.jumpBuf = 0; if (this.wl > 0.2 && this.obstacle(0, true)) return; v.y = 6.6; P.y += 0.25; p.splash(0.4, s); this.takeoff(true); return; }
    } else { // under water you go where you look
      const mv = I.move, cp = p.camPitch - 0.24, pitch = Math.sin(cp), f1 = p.canMove ? clamp(mv.y, -1, 1) : 0, c = Math.cos(cp), ty = upk ? top * 1.15 : down ? -top : clamp(-pitch * f1 * 1.15, -1, 1) * top; const hk = Math.abs(f1) > 0.3 ? lerp(1, Math.max(0.25, c), Math.abs(f1)) : 1; v.x = damp(v.x, this.wx * top * hk, 3.4, dt); v.z = damp(v.z, this.wz * top * hk, 3.4, dt); v.y = damp(v.y, ty + (wl < 0.1 && !down && !upk ? 0.25 : 0), 3.4, dt); p.breath -= dt / MOVE.breath; if (p.breath <= 0) { p.breath = 0; v.y = damp(v.y, 3.2, 4, dt); this.gasp = (this.gasp || 0) + dt; if (this.gasp > 1) { this.gasp = 0; p.hurtSelf(Math.max(1, Math.round(p.maxHp * 0.05)), 'breath'); } }
      if (P.y > line - 0.06 && v.y > -0.2) { this.under = false; p.sound('surface', 0.5); p.splash(0.25, s); if (v.y > 4) { this.takeoff(true); return; } } }
    p.dive = damp(p.dive, this.under ? 1 : 0, 6, dt); if (Math.hypot(v.x, v.z) > 0.35) this.faceTo(Math.atan2(v.x, v.z), wl > 0.1 ? 6 : 2, dt); const y0 = P.y; this.go(v.x * dt, v.z * dt, false); P.y += v.y * dt; const fl = w.groundAt(P.x, Math.max(P.y, y0), P.z); if (P.y < fl + 0.05) { P.y = fl + 0.05; if (v.y < 0) v.y = 0; } p.swimStroke(dt, Math.hypot(v.x, v.z), s);
    if (this.blocked > 0 && wl > 0.4 && !this.under) { this.push += dt; if (this.push > 0.12) { this.push = 0; if (this.obstacle(0, true)) return; } } this.blocked = Math.max(0, this.blocked - dt); if (s - w.groundAt(P.x, P.y, P.z) < 1.02 && !this.under) { p.state = 'ground'; P.y = w.groundAt(P.x, P.y + 0.6, P.z); p.visY = clamp(line - P.y, -0.3, 0.3); p.dive = 0; }
  }

  // ---------- gliding under the big ring
  toGlide() { const p = this.p; this.jumpBuf = 0; p.state = 'glide'; this.glider.open(true, this.g.rings?.current); p.stop(); p.sound('glide_open', 0.7); this.tired(3); const sp = Math.hypot(p.vel.x, p.vel.z), y = sp > 1 ? Math.atan2(p.vel.x, p.vel.z) : p.yaw; this.gy = y; this.gs = Math.max(sp, 4); p.vel.y = Math.max(p.vel.y, -14); this.top = p.pos.y; }
  glide(dt) {
    const p = this.p, I = this.g.input, w = this.g.world, P = p.pos, v = p.vel, fast = I.is('sprint') && this.wl > 0.2, target = this.wl > 0.1 ? Math.atan2(this.wx, this.wz) : this.gy, d = angDiff(this.gy, target), hard = Math.abs(d) > 2.2; this.tired(3.2, dt); this.gyv = damp(this.gyv || 0, clamp(d * 2.4, -1.9, 1.9), 6, dt); this.gy += this.gyv * dt; this.gs = damp(this.gs, hard ? 3.5 : fast ? MOVE.glideFast : this.wl > 0.1 ? MOVE.glideSpeed : 6, 1.3, dt); const lift = w.updraft?.(P) || 0; v.y = damp(v.y, inAir((fast ? -5 : -MOVE.sink) + lift, p.air.k), v.y < -6 ? 5 : 3, dt); v.x = Math.sin(this.gy) * this.gs; v.z = Math.cos(this.gy) * this.gs; if (w.wind && w.wind.isVector3) { v.x += w.wind.x * 0.4; v.z += w.wind.z * 0.4; } this.faceTo(this.gy, 9, dt); this.top = P.y; const y0 = P.y; this.go(v.x * dt, v.z * dt, false); if (this.blocked > 0) { this.gs *= Math.exp(-6 * dt); if (this.wl > 0.3 && this.obstacle(0, true)) { this.glider.open(false); return; } } this.blocked = Math.max(0, this.blocked - dt); P.y += v.y * dt;
    const h = w.groundAt(P.x, Math.max(y0, P.y), P.z), wt = w.waterAt(P.x, P.z); if (wt - h > 1.12 && P.y < wt - 0.7) { this.toSwim(3); return; } if (P.y <= h) { P.y = h; this.glider.open(false); this.landing(Math.min(9, -v.y + 3)); return; } if (this.jumpBuf > 0 || p.stamina <= 0 || (p.canMove && I.hit('dodge'))) { this.jumpBuf = 0; this.glider.open(false); p.sound('glide_close', 0.5); p.state = 'air'; this.airT = 0.3; this.since = 9; this.jumped = false; this.carry = Math.max(5, this.gs); }
  }
  dispose() { this.glider.dispose(); }
}
const STEP = { ground: 'ground', air: 'air', glide: 'glide', swim: 'swim', climb: 'climb', slide: 'slide', path: 'pathStep' };
