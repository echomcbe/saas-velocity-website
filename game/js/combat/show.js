// What a fight looks and sounds like, and its clock: every call into fx and audio, hit-stop, slow moments and short camera moves. Mixed into class Combat. Nothing here changes who wins.
import * as THREE from 'three';
import { clamp, smooth } from '../util.js';
import { FEEL, reach } from './moves.js';
const hyp = (x, y = 0, z = 0) => Math.sqrt(x * x + y * y + z * z); // Math.hypot is slow and leaves garbage

const V = new THREE.Vector3(), W = new THREE.Vector3(), U = new THREE.Vector3(), Q = new THREE.Quaternion(), M4 = new THREE.Matrix4(), UP = new THREE.Vector3(0, 1, 0), PLAIN = { stop: 1, shake: 1, walk: 0.4 };
const stopper = (s) => (typeof s === 'function' ? s : typeof s?.stop === 'function' ? () => s.stop() : null);

export const Show = {
  /** Attacks of the other side are drawn on the ground; those of your own side are not. */
  shows(a) { return a.team !== 'player' && !!a.fight?.r.tell; },
  warn(A) {
    const t = A.K.tele?.(A, this); if (!t) return; const left = Math.max(0.12, (A.w - A.t) / A.rate / A.f.rage), yaw = Math.atan2(A.dir.x, A.dir.z), fwd = t.fwd || 0, p = t.at ? t.at.clone() : new THREE.Vector3(A.actor.pos.x + A.dir.x * fwd, this.foot(A.actor), A.actor.pos.z + A.dir.z * fwd);
    A.zone = this.zone(A.actor.team, { shape: t.shape, x: p.x, z: p.z, y: p.y, yaw, radius: t.radius, length: t.length || 0, angle: t.angle || 0, inner: t.inner || 0, left: left + (A.K.moving || A.move.kind === 'beam' ? A.act : 0.08), by: A.actor, hard: A.K.hard }); if (!this.shows(A.actor)) return;
    A.warnStop = stopper(this.g.fx?.telegraph?.(t.shape, { pos: p, yaw, radius: t.radius, length: t.length, width: t.shape === 'line' ? t.radius * 2 : 0, angle: t.angle, inner: t.inner || 0, time: left, cls: A.cls, soft: A.K.soft, hard: A.K.hard, actor: A.actor })); this.g.bus.emit('warn', { actor: A.actor, move: A.move, hard: !!A.K.hard, time: left }); if (A.K.hard) this.sound('warn_hard', A.actor);
  },
  windLook(A) { if (A.basic || A.K.quiet) return; A.windStop = stopper(this.g.fx?.windup?.(A.actor, { cls: A.cls, kind: A.move.kind, time: A.w / A.rate / (A.f.rage || 1), lock: Math.min(A.lockAt, A.w) / A.rate / (A.f.rage || 1), power: A.move.power, finisher: A.finisher, tell: this.shows(A.actor) })); /* the power swells for exactly this long: it is the warning you read */ },
  /** The charge is complete: a clear flash and sound, the best moment to let go. */
  full(a) { this.sound('charge_full', a); this.g.fx?.burst?.(this.chest(a, W), { cls: this.clsOf(a), size: 0.9, power: 0.5, ground: false }); this.g.fx?.shockwave?.(a.pos, { cls: this.clsOf(a), radius: 2 + this.girth(a), wall: false }); },
  castLook(A) { const s = A.step; if (A.K.quiet) return; if (s) { this.look(s.ring ? 'slam' : s.gust ? 'wave' : s.shot ? 'bolt' : s.anim === 'bite' ? 'bite' : 'slash', A, { side: s.side, small: true, radius: s.ring ? s.ring * (A.s || 1) + A.radius * 0.6 : reach(A, s.len) }); return; } this.sound('cast_' + A.move.kind, A.actor); this.sound('cast_' + A.cls, A.actor, 0.7); this.look(A.move.kind, A, {}); },
  look(kind, A, x) { const K = A.K, a = A.actor; this.g.fx?.cast?.(kind, A.cls, { actor: a, target: A.target, dir: A.dir, power: A.move.power, range: A.move.range, radius: K.R?.(A) || (kind === 'bite' || kind === 'slash' ? reach(A, kind === 'bite' ? 2.4 : 3) : 0), length: K.len?.(A), angle: (K.half || 0.9) * 2, time: A.act, speed: kind === 'wave' ? (A.wild ? 13 : 19) : 0, finisher: A.finisher, from: A.step ? undefined : this.source(a, new THREE.Vector3(), true), scale: A.big && !A.finisher ? 1.3 : 1, combat: true, ...x }); },
  flyLook(P, o) { return this.driven(this.g.fx?.projectile?.({ from: P.pos, dir: P.dir, speed: P.speed, cls: P.cls, size: o.size || 1, look: o.look, driven: true, body: P })); },
  orbLook(A, X) { X.pos.copy(A.actor.pos); return this.driven(this.g.fx?.projectile?.({ from: X.pos, dir: A.dir, speed: 0, cls: A.cls, size: 0.6, look: 'orb', driven: true, body: X })); },
  /** A flying light that combat moves itself. */
  driven(v) { if (!v || typeof v !== 'object') return null; if (v.set && v.stop) return v; return { set: (p, d) => { v.pos?.copy(p); if (d) v.dir?.copy(d); }, stop: (hit) => (hit ? v.hit?.() : v.kill?.()) }; },
  dropLook(A, p, o) { this.g.fx?.drop?.(p, { cls: A.cls, time: o.delay, radius: o.r }); },
  landLook(A, p, o) { this.g.fx?.burst?.(W.set(p.x, p.y + 0.4, p.z), { cls: A.cls, size: o.r * 0.8, power: 0.9 }); this.g.fx?.shockwave?.(p, { cls: A.cls, radius: o.r }); this.sound('impact_' + A.cls, { pos: p }, 0.6); },
  crack(A, p, r) { this.g.fx?.shockwave?.(p, { cls: A.cls, radius: r }); this.g.fx?.decal?.(p, { cls: A.cls, radius: r * 0.8, time: 4 }); this.shake(0.3, 0.25); this.sound('slam', A.actor); },
  trapLook(A, p, o) { return stopper(this.g.fx?.decal?.(p, { cls: A.cls, radius: o.r, time: o.life, kind: 'trap' })); },
  poolLook(A, p, o) { return stopper(this.g.fx?.decal?.(p, { cls: A.cls, radius: o.r, time: o.life, kind: 'pool' })); },
  trail(a, cls, width, time) { return a.root ? stopper(this.g.fx?.trail?.(a.root, { cls, width: width * 0.42, time })) : null; },
  reactLook(re, from, to) { const f = this.g.fx, a = MARK[re.on], b = re.by === 'heavy' ? this.clsOf(from) : re.by; if (f?.reaction) f.reaction(a, b, to, { name: re.name }); else { f?.burst?.(this.chest(to, W), { cls: b, size: 2.2, power: 1.3 }); f?.shockwave?.(to.pos, { cls: a, radius: 3.5 }); } this.sound('reaction', to); this.sound('reaction_' + re.id, to, 0.8); if (from?.team === 'player' || to.team === 'player') { this.hitstop(0.11); this.slow(0.5, 0.22); this.shake(0.35, 0.3); } },
  /** Where a blow is seen to land. On somebody huge that is the place it touched, not the middle of the body. */
  point(to, kx = 0, kz = 0, out, from = null, spot = null) { if ((to.size || 0) > 3.4) { if (spot) return out.copy(spot); if (from?.pos && from !== to && this.room(from, to) < 6) return from.fight?.ride?.on === to ? out.copy(from.pos) : this.contact(from, to, out); } this.chest(to, out); const r = (to.radius || 0.5) * 0.7; out.x -= kx * r; out.z -= kz * r; return out; },
  number(a, text, kind, at = null) {
    if (!this.g.fx?.number) return; const word = typeof text === 'string' && !(+text >= 0), S = (this._said ||= { t: -9, k: 0, p: new THREE.Vector3() }); if (word && a.fight) { const T = a.fight, last = T.saidW === text ? T.saidT : -9; if (this.time - last < 1.5) return; T.saidW = text; T.saidT = this.time; this.words?.see(text, a); } /* the same word over the same head once, not five times */ if (at) W.copy(at); else this.chest(a, W); const near = clamp(this.g.camera.position.distanceTo(W) / 11, 0.5, 1);
    if (word || a === this.g.player) W.y += at ? 1.1 * near : (a.height || 1.6) * 0.45 + 0.55 * near; /* words float above */ else { const e = this.g.camera.matrixWorld.elements, me = this.me, o = a === me ? this.foe : me, x = e[0], z = e[2], k = o ? ((a.pos.x - o.pos.x) * x + (a.pos.z - o.pos.z) * z >= 0 ? 1 : -1) : 1, w = (at ? 0.5 : this.ext(a, x, z) * 0.85) + 0.55 * near; W.x += x * w * k; W.z += z * w * k; W.y += at ? 0.6 * near : (a.height || 1.6) * 0.12; } /* figures rise beside the body, on the side away from the other one, so the face stays free */ if (word) { S.k = this.time - S.t < 0.7 && S.p.distanceToSquared(W) < 12 ? (S.k + 1) % 4 : 0; S.t = this.time; S.p.copy(W); W.y += S.k * 0.62 * near; } // several words at once stand above each other; close to the eye they stay small
    this.g.fx.number(W, text, { kind, actor: a, size: near });
  },
  /** High grass lies low round the two who fight, so that you always see your own feet. */
  mown(dt) { const F = this.g.world?.flora; if (!F?.clearing) return; const me = this.me, on = this.inFight && me && this.alive(me); if (!on) { if (this._mown) { this._mown = false; F.clearing(null); } return; } this._mown = true; const f = this.foe && this.alive(this.foe) ? this.foe : null, d = f ? Math.min(14, hyp(f.pos.x - me.pos.x, f.pos.z - me.pos.z)) : 0; F.clearing(me.pos, clamp(3.5 + this.girth(me) * 1.5 + d * 0.8, 4, 16)); },
  sound(name, a, gain = 1) { this.g.audio?.play?.(name, a?.pos ? { pos: a.pos, gain } : { gain }); },
  play(a, name, o) { if (name !== 'faint' && name !== 'reach' && name !== 'point' && this.bodyFree(a) < 2) return 0; /* better no motion than a standing one in the water */ try { return a.play?.(name, o) || 0; } catch (e) { return 0; } },
  shake(n, t) { this.g.fx?.shake?.(n, t); },
  feel(a) { return FEEL[a?.fight?.style] || PLAIN; },
  showHit(to, o, n, mine, hurts) {
    const S = this._sp ||= new THREE.Vector3(), p = S.copy(this.point(to, o.kx, o.kz, W, o.from, o.spot || null)), at = (to.size || 0) > 3.4 ? S : null, k = o.finisher ? 2.2 : o.heavy || o.crit ? 1.35 : 0.85; if (!o.dot) this.g.fx?.burst?.(p, { cls: o.cls || 'light', size: k * (o.tick ? 0.5 : 1), power: o.tick ? 0.4 : o.heavy ? 1.2 : 0.8 });
    if (n > 0) this.number(to, n, hurts ? 'hurt' : o.crit ? 'crit' : o.eff > 1.2 ? 'strong' : o.eff < 0.8 ? 'weak' : o.dot ? 'dot' : 'hit', o.dot ? null : at); if (o.word && !o.react && (mine || hurts)) this.number(to, o.word, o.word === 'Counter' ? 'perfect' : 'react', at);
    if (o.dot) return; this.sound(o.tick ? 'hit_tick' : o.heavy || o.crit ? 'hit_heavy' : 'hit', to, hurts || mine ? 1 : 0.5); if (o.cls && !o.tick) this.sound('impact_' + o.cls, to, 0.5); if (o.tick) return;
    if (mine) { const f = this.feel(o.from); this.hitstop((o.finisher ? 0.14 : o.crit ? 0.085 : o.heavy ? 0.072 : 0.042) * f.stop); if (o.heavy || o.crit || f.shake > 1.5) this.shake((o.finisher ? 0.7 : o.heavy ? 0.24 : 0.16) * f.shake, 0.2); } else if (hurts) { this.hitstop(o.heavy ? 0.08 : 0.05); this.shake(o.heavy ? 0.5 : 0.25, 0.25); }
  },

  /** A blow slides off a shell: a pale spark, a dull ring, no number, and the one who struck is pushed back a little. */
  bounce(to, o, from) { if (o.tick || o.dot) return; const p = this.point(to, o.kx, o.kz, W); this.g.fx?.burst?.(p, { cls: 'light', size: 0.55, power: 0.35, ground: false }); if (!(this._bounceT > this.time)) { this._bounceT = this.time + 0.35; this.sound('shell_hold', to, 0.5); } if (from?.fight?.r.mercy && hyp(from.pos.x - to.pos.x, from.pos.z - to.pos.z) < 99 && this.room(from, to) < 4) { from.fight.push.x -= o.kx * 5; from.fight.push.z -= o.kz * 5; } },

  // ======== time: hit-stop and slow moments ========
  hitstop(t) { this.stopT = Math.max(this.stopT, Math.min(0.15, t)); },
  slow(k, t) { if (this.g.settings?.v.reducedMotion) t *= 0.5; if (this.slowT <= 0 || k <= this.slowK) { this.slowK = k; this.slowT = Math.max(this.slowT, t); } },
  clock() { const g = this.g, raw = Math.min(0.05, g.dt || 0); if (this.stopT > 0) this.stopT -= raw; else if (this.slowT > 0) this.slowT -= raw; const want = this.stopT > 0 ? 0.03 : this.slowT > 0 ? this.slowK + (1 - this.slowK) * smooth(0.14, 0, this.slowT) : 1; if (want < 1) { g.timeScale = want; this.mine = true; } else if (this.mine) { g.timeScale = 1; this.mine = false; } },
  /** A short camera moment over the normal camera. fn(k 0..1, posOut, lookOut); blends in and out. o.lock keeps the player from acting. */
  camera(time, fn, o = {}) { this.showAll(); if (this.g.settings?.v.reducedMotion && !o.always) { this.cine = { t: 0, time, fn: null, lock: o.lock, in: 0.01, out: 0.01 }; return; } this.cine = { t: 0, time, fn, lock: o.lock, clear: o.clear, in: o.in ?? 0.35, out: o.out ?? 0.55 }; },
  /** The greatest attack: the camera goes low to the side of your creature while its power swells, and is back before the blow lands. */
  showPower(A) {
    const a = A.actor, h = this.tall(a), y9 = this.foot(a), r = (a.radius || 0.5) * 2 + h * 0.9 + 1.5, c0 = this.g.camera.position, y0 = Math.atan2(c0.x - a.pos.x, c0.z - a.pos.z), f = Math.atan2(A.dir.x, A.dir.z), d = Math.atan2(Math.sin(f - y0), Math.cos(f - y0)), y1 = y0 + Math.sign(d || 1) * Math.min(Math.abs(d), 1.35), eye = new THREE.Vector3(), S = new THREE.Vector3();
    this.camera(A.w + 0.62, (k, p, l) => { const e = smooth(0, 0.75, k), y = y0 + (y1 - y0) * (0.45 + 0.55 * e), q = r * (1.12 - 0.2 * e); this.source(a, S, true); eye.set(a.pos.x, y9 + h * 0.6, a.pos.z); p.set(a.pos.x + Math.sin(y) * q, y9 + 0.5 + h * (0.42 - 0.12 * e), a.pos.z + Math.cos(y) * q); l.copy(eye).lerp(S, 0.6); }, { in: 0.22, out: 0.42, clear: true });
  },
  /** Whoever stands in the way of a camera moment is not drawn until it is over. */
  clearView(eye, look) { const H = (this._hid ||= new Set()), b = this.bossRun?.c, p = this.g.player; for (const c of [...this.fighters, p.body || p]) { if (!c || c === b || c.boss) continue; const o = c === p ? p.root : c.body; if (H.has(c)) { if (o) o.visible = false; /* other systems may have shown it again */ continue; } if (!o?.visible || c === this.me && !this.cine?.lock) continue; const lx = look.x - eye.x, lz = look.z - eye.z, r = this.ext(c, -lz, lx) * 1.15 + 0.6, L = hyp(lx, lz) || 1, x = c.pos.x - eye.x, z = c.pos.z - eye.z, s = (x * lx + z * lz) / L, q = Math.abs(x * lz - z * lx) / L; if (s > -r && s < L * 0.8 && q < r + s * (this.cine?.clear === 'all' ? 0.9 : 0.12) && Math.abs(c.pos.y - eye.y) < 9 + (c.height || 1)) { o.visible = false; H.add(c); } } },
  showAll() { if (!this._hid?.size) return; const p = this.g.player; for (const c of this._hid) { const o = c === p ? p.root : c.body; if (o) o.visible = true; } this._hid.clear(); },
  cinema() { const c = this.cine; if (!c) return; c.t += Math.min(0.05, this.g.dt); if (c.t >= c.time) { this.cine = null; this.showAll(); return; } if (!c.fn) return; const cam = this.g.camera; c.fn(clamp(c.t / c.time), V, U); if (c.clear) { if (c.t > c.time - c.out) this.showAll(); else if (c.t > c.in * 0.6) this.clearView(V, U); } const w = smooth(0, c.in, c.t) * smooth(0, c.out, c.time - c.t); V.y = Math.max(V.y, this.g.world.heightAt(V.x, V.z) + 0.6); M4.lookAt(V, U, UP); Q.setFromRotationMatrix(M4); cam.position.lerp(V, w); cam.quaternion.slerp(Q, w); },
};
const MARK = { burn: 'fire', soak: 'water', chill: 'ice', freeze: 'ice', crush: 'earth', root: 'leaf', hex: 'magic', lift: 'sky', shock: 'electric', charm: 'fairy', venom: 'poison', shade: 'dark', dazzle: 'light' };
