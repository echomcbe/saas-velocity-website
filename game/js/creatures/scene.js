// Something to look at. The land is full of ring creatures, yet a person who stands at a lake may not see one for minutes, because the herd grazes behind the hill.
// When nothing alive has been in view for a while, a calm group that really lives close by gets the wish to graze, drink, swim or circle where you are looking. It goes there on its own legs. Nothing appears out of thin air, nobody hostile is ever sent, and near a fight nothing happens at all.
import * as THREE from 'three';
import { clamp, angDiff } from '../util.js';
import { dark } from './nature.js';

const R = Math.random, f = new THREE.Vector3(), a = new THREE.Vector3(), eye = new THREE.Vector3(), flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z);
const SMALL = 0.034; // height by distance: about 22 lines of a picture with 675 lines

export class Scene {
  constructor(sys) { this.sys = sys; this.g = sys.g; this.last = 0; this.next = 0; this.sent = 0; this.now = null; }
  /** Can you see from the camera to this point, or is a hill in between? */
  clear(q, up = 0.8) { const w = this.g.world; for (let i = 1; i < 8; i++) { const k = i / 8; if (w.heightAt(eye.x + (q.x - eye.x) * k, eye.z + (q.z - eye.z) * k) > eye.y + (q.y + up - eye.y) * k + 0.15) return false; } return true; }
  busy() { const g = this.g, p = g.player, k = g.combat; return !p?.pos || p.alive === false || p.cutsceneOn || p.controlled === false || k?.inFight || k?.boss || k?.match || g.rings?.busy || this.sys.spawner.peace || this.sys.spawner.hush(p.pos.x, p.pos.z, p.pos.y) || g.world.places?.indoor?.at?.(p.pos.x, p.pos.y + 0.5, p.pos.z); }
  /** Is anybody in view and large enough to notice? */
  seen() { for (const c of this.sys.list) { if (!c.seen || !c.alive || c.team === 'player' || c.riding) continue; const d = c.pos.distanceTo(eye); if (d < 4 || (c.height || c.size * 0.6) / d < SMALL || Math.abs(angDiff(this.yaw, Math.atan2(c.pos.x - eye.x, c.pos.z - eye.z))) > 0.7) continue; if (this.clear(c.pos, c.height * 0.8)) return c; } return null; }
  tick() { // about once a second
    const g = this.g, t = g.time; if (this.busy()) { this.last = t; return; } g.camera.getWorldPosition(eye); g.camera.getWorldDirection(f); if (Math.hypot(f.x, f.z) < 0.3) return; this.yaw = Math.atan2(f.x, f.z);
    if (this.seen()) { this.last = t; return; } if (t - this.last < 14 || t < this.next) return; this.next = t + 9; const q = this.pick(); if (q) this.next = t + this.send(q) + 12;
  }
  /** The group that can be there soonest, and the place where you would see it. */
  pick() {
    const p = this.g.player, N = this.sys.night, night = dark(this.g.world.hour ?? 12) > 0.1; let best = null, top = 0; const v = N.village(p.pos);
    for (const G2 of this.sys.groups) {
      const L = G2.leader, n = G2.n; if (!L?.alive || !L.wild || L.boss || L.brain || L.hold || L.young || G2.raid || n.legendary || G2.alarm || G2.sip || G2.provoked > this.g.time || !L.mind || L.mind.rank || L.mind.name === 'sleep' || G2.mood === 'sleep') continue;
      const d = flat(L.pos, p.pos), air = n.flies && n.P.alt && !n.P.hover, reach = air ? 240 : 40 + L.cruise * 2 * 38; if (d > reach || Math.abs(L.pos.y - p.pos.y) > 45 || (night && n.temper !== 'calm' && n.temper !== 'shy' && N.of(p.pos, L) > 0.24)) continue;
      const k = (1.2 - d / reach) * (0.6 + R() * 0.8) * (0.7 + Math.min(1, L.size / 5)) * (G2 === this.now ? 0.35 : 1); if (k <= top) continue; const s = this.place(G2, L, v); if (s) { top = k; s.group = G2; best = s; }
    }
    return best;
  }
  place(G2, L, v) {
    const w = this.g.world, n = G2.n, wet = n.lives === 'water', sea = !!n.P.sea, air = n.flies && n.P.alt && !n.P.hover, h = w.hour ?? 12, near = ({ shy: 17, proud: 27, fierce: 32 }[n.temper] || 11) + L.size * 1.9, /* the touchy ones stay so far off that nobody has to warn anybody */ far = Math.min(75, L.height / SMALL * 0.85); if (far < near + 3) return null; let out = null, score = -1e9;
    for (let i = 0; i < 18; i++) {
      const an = this.yaw + ((i % 6) - 2.5) * 0.2 + (R() - 0.5) * 0.12, r = near + (far - near) * (Math.floor(i / 6) * 0.33 + R() * 0.3), x = eye.x + Math.sin(an) * r, z = eye.z + Math.cos(an) * r, y = w.heightAt(x, z), deep = w.waterAt(x, z) - y; if ((v && Math.hypot(x - v.x, z - v.z) < v.r + 8) || this.sys.spawner.hush(x, z, Math.max(y, y + deep), 25)) continue; let mood = '', dir = 0;
      if (deep > 0.3) { if (sea) { if (deep < n.size * 0.7 + 0.8) continue; mood = n.size > 5 ? 'surface' : 'float'; } else if (wet || n.floats) mood = 'float'; else if (air) mood = n.likes.includes('fish') && deep > 0.8 ? 'fish' : 'soar'; else continue; a.set(x, y + deep, z); } // on the water
      else { if (sea) continue; if (n.lives === 'water' && !n.amph) continue; if (!G2.fits(x, z, a)) continue; mood = n.grazer ? 'graze' : n.temper === 'curious' ? 'forage' : 'rest'; if ((h < 9 || h > 16) || n.likes.includes('drink')) { let sx = 0, sz = 0; for (let j = 0; j < 8; j++) { const b = j * 0.7854, u = x + Math.sin(b) * 7, q = z + Math.cos(b) * 7; if (w.waterAt(u, q) - w.heightAt(u, q) > 0.12) { sx += Math.sin(b); sz += Math.cos(b); } } if (sx || sz) { dir = Math.atan2(sx, sz); const dx = Math.sin(dir), dz = Math.cos(dir); let k = 0; while (k < 8 && w.waterAt(x + dx * k, z + dz * k) - w.heightAt(x + dx * k, z + dz * k) < 0.1) k += 0.5; if (k < 8) { mood = 'drink'; a.set(x + dx * (k - 0.5), 0, z + dz * (k - 0.5)); a.y = w.heightAt(a.x, a.z); } } } if (air && mood !== 'drink' && L.medium === 'air') mood = 'soar'; }
      if (mood !== 'soar' && !this.clear(a, L.height * 0.7)) continue; const k = (mood === 'drink' ? 25 : mood === 'float' || mood === 'surface' || mood === 'fish' ? 18 : 0) - flat(a, L.pos) * 0.5 - Math.abs(angDiff(this.yaw, an)) * 14 - r * 0.25; if (k > score) { score = k; out ||= { at: new THREE.Vector3() }; out.at.copy(a); out.mood = mood; out.dir = mood === 'float' ? Math.atan2(a.x - L.pos.x, a.z - L.pos.z) : mood === 'fish' ? an : dir; }
    }
    return out;
  }
  send(q) {
    const G2 = q.group, t = this.g.time, d = flat(G2.leader.pos, q.at); this.now = G2; this.sent++; const go = clamp(d / Math.max(0.6, G2.leader.cruise * 1.8), 4, 45); G2.hurry = t + go; G2.mood = q.mood; G2.until = t + go + 40; G2.spot.copy(q.at); if (q.mood === 'float' || q.mood === 'fish') { const k = q.mood === 'fish' ? 13 : G2.leader.medium === 'air' ? 14 : 6; G2.sip = { pos: q.at.clone(), dir: q.dir, until: G2.until }; G2.sip.pos.x -= Math.sin(q.dir) * k; G2.sip.pos.z -= Math.cos(q.dir) * k; } else if (q.mood === 'drink') G2.sip = { pos: q.at.clone(), dir: q.dir, until: G2.until };
    for (const c of G2.members) if (c.mind && !c.mind.rank) c.mind.mood = ''; /* everybody starts the new wish, also when the old one had the same name */ return go;
  }
}
