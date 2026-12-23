// The quiet moments of growing (js/rings/growth.js, scatter.js): a class find is taken, a ring is ready to change, a legendary stands before the forge in its new shape.
// Nobody calls this: it listens to the events find, grow:ready and rise, and looks now and then whether the ring in your hand or its creature is ready.
import * as THREE from 'three';
import { T } from './atlas.js';

const V = () => new THREE.Vector3(), a = V(), b = V(), c = V(), d = V(), h = V(), UP = new THREE.Vector3(0, 1, 0);
export class Tend {
  constructor(fx) { this.fx = fx; this.t = 2; this.next = 0; const B = fx.g.bus, on = (n, f) => B?.on?.(n, (e) => { try { f(e || {}); } catch (x) { console.error('growing ' + n + ': ' + (x?.stack || x)); } }); this.off = [on('find', (e) => this.find(e)), on('grow:ready', (e) => { this.next = 0; this.t = 0; this.big = e.uid; }), on('rise', (e) => fx.after(0.5, () => this.risen(e)))]; }
  hand(out) { const p = this.fx.g.player; (p?.handPos || p?.bonePos)?.call(p, p.handPos ? out : 'handR', out); if (!Number.isFinite(out.x)) out.copy(p?.pos || UP).y += 1; return out; }
  /** the element of the class opens round the find, then it runs as a ribbon into the ring hand */
  find({ pos, cls, first }) {
    const f = this.fx, k = f.kit(cls), s = first ? 1.25 : 1; if (!pos || !k) return; const x = pos.x, y = pos.y, z = pos.z, g = f.floorAt(x, y, z), from = pos.clone();
    f.decals.add(k.hoop.tile, x, g, z, 0.15, 1.35 * s, 1.5, { ...k.hoop, alpha: 0.85, grow: 0.3, fadeIn: 0.04, fadeOut: 0.5, inner: 1 }); f.hoops.add({ ...k.hoopLit, fade: 0.35 }, x, y, z, UP, 0.12, 0.95 * s, 0.7); k.erupt(f, x, g, z, 0.75 * s, 0.6 * s, 0.9, 0.02); f.sprites.spray({ tile: T.glint, life: [0.35, 0.35], size: [0.7, 0.7], grow: 0.4, a: k.c('hot', 1.5), b: [1.7, 1.7, 1.7], add: 1, fade: 0.05, over: 0 }, x, y, z, 1, s); f.sprites.spray(k.bits, x, y, z, 8, 0.5 * s); f.lights.add(from, k.light, 0.45, 0.8);
    const side = Math.random() < 0.5 ? 1 : -1, T0 = 0.85, H = [null, null]; f.after(0.38, () => { f.drive(T0, (u, dt) => {
      this.hand(h); d.copy(h).sub(from); const L = d.length() || 1; d.divideScalar(L); b.set(-d.z, 0.4, d.x).multiplyScalar(side * L * 0.32); const at = (t, out) => { const m = 1 - t; return out.set(from.x * m + h.x * t, from.y * m + h.y * t + 0.5 * Math.sin(t * Math.PI), from.z * m + h.z * t).addScaledVector(b, Math.sin(t * Math.PI)); };
      const e1 = Math.min(1, u * 1.35), e0 = Math.max(0, u * 1.5 - 0.5), q = [V(), V(), V(), V()]; for (let i = 0; i < 4; i++) at(e0 + (e1 - e0) * i / 3, q[i]); /* the ribbon passes through these four points */ c.copy(q[1]).multiplyScalar(3).addScaledVector(q[0], -5 / 6).addScaledVector(q[2], -1.5).addScaledVector(q[3], 1 / 3); a.copy(q[2]).multiplyScalar(3).addScaledVector(q[3], -5 / 6).addScaledVector(q[1], -1.5).addScaledVector(q[0], 1 / 3);
      for (const j of [0, 1]) H[j] = f.strands.hold(H[j], { ...(j ? k.line2 : k.line), taper: 2, grow: 0, tail: 1, alpha: 0.95 }, q[0], c, a, q[3], (j ? 0.05 : 0.13) * s * (k.thick || 1)); if (Math.random() < dt * 40) f.sprites.spray(k.mote, q[3].x, q[3].y, q[3].z, 1, 0.6, null, 0.06);
    }, () => { this.hand(h); for (const q of H) if (q) f.strands.finish(q[0], q[1], 0.12); f.hoops.add({ ...k.hoopLit, fade: 0.35 }, h.x, h.y, h.z, null, 0.06, 0.42 * s, 0.4); f.sprites.spray(k.spark, h.x, h.y, h.z, 9, 0.35); f.lights.add(h, k.light, 0.3, 0.4); }); });
  }
  /** a quiet pulse in the class colour, over the creature or in the hand */
  pulse(r, body, big) {
    const f = this.fx, cls = r.id.split('_')[0], k = f.kitOf(r.id, cls) || f.kits[cls]; if (!k) return; const m = big ? 1.5 : 1;
    if (body?.pos) { const p = body.pos, R = (body.radius || 0.6), H = body.height || 1.4, s = f.scale(body), y = body.medium === 'air' ? p.y : f.floorAt(p.x, p.y, p.z); if (body.medium !== 'air') f.decals.add(k.hoop.tile, p.x, y, p.z, R * 0.7, R * 1.5 + 0.45 * s, 2.1, { ...k.hoop, alpha: 0.42 * m, grow: 0.7, fadeIn: 0.18, fadeOut: 0.5, inner: 0.7 }); for (let i = 0; i < (big ? 3 : 1); i++) f.hoops.add({ ...k.hoop, alpha: 0.45 * m, fade: 0.45 }, p.x, y + 0.05 * H, p.z, UP, R * 1.25 + 0.2, R * 0.95 + 0.1, 1.7, i * 0.22, a.set(0, H * 0.62, 0)); f.sprites.spray({ ...k.moteCol, up: [H * 0.3, H * 0.6] }, p.x, y, p.z, big ? 16 : 5, Math.min(1.6, s), null, R * 1.1); if (big) f.lights.add(p, k.light, 0.5, 1.4, true); return; }
    this.hand(h); f.hoops.add({ ...k.hoopLit, alpha: 0.5 * m, fade: 0.4 }, h.x, h.y, h.z, null, 0.05, 0.26 * m, 0.9); f.sprites.spray({ ...k.mote, up: [0.1, 0.3] }, h.x, h.y, h.z, big ? 9 : 3, 0.5, null, 0.07); if (big) f.lights.add(h, k.light, 0.3, 0.9);
  }
  /** the legendary in its new shape, out in the world */
  risen(e) { const f = this.fx, R = f.g.rings, r = R?.get?.(e.uid), B = r && R.bodyOf(r); if (!B?.pos) return; const cls = r.id.split('_')[0]; f.tagIn(B, cls); f.cast('burst', cls, { actor: B, radius: Math.max(6, (B.radius || 1) * 3) }); f.shake(0.5, 0.6, f.scale(B)); }
  update(dt) {
    if ((this.t -= dt) > 0) return; this.t = 0.5; const g = this.fx.g, R = g.rings, G = R?.growth; if (!G?.ready || g.combat?.inFight || g.paused) return; const now = this.fx.time; if (now < this.next) return; let r = R.out || R.current; if (this.big && R.get?.(this.big) && this.big !== r?.uid) { const q = R.get(this.big); if (R.bodyOf(q)) r = q; } if (!r || !G.ready(r)) { this.big = null; return; } const big = this.big === r.uid; this.big = null; this.next = now + 4.2; this.pulse(r, R.bodyOf(r), big);
  }
  dispose() { for (const q of this.off) q?.(); }
}
