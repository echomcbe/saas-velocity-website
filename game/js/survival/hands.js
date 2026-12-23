// Which tool you hold, its model in the hand, and the small things you do with your hands (eating, holding up a find).
import * as THREE from 'three';
import { makeBow, makeRod, makeAxe, makePick, itemModel } from './props.js';
const ORDER = ['gauntlet', 'bow', 'rod'], ALL = ['gauntlet', 'bow', 'rod', 'axe', 'pick', 'hammer'], AWAY = new Set(['swim', 'climb', 'glide', 'path', 'fly']);
export class Hands {
  constructor(S) { this.S = S; this.g = S.g; this.tool = 'gauntlet'; this.level = {}; this.obj = null; this.off = null; this.stowed = false; this.loot = []; }
  init() { const on = (n, f) => this.g.bus.on(n, f); for (const n of ['ring:wear', 'ring:throw', 'player:down']) on(n, () => { if (this.tool !== 'gauntlet') this.set('gauntlet', true); }); }
  /** Best level you own: 0 = none. Upgrades made at a fire are remembered in `level`. */
  has(t) { if (t === 'gauntlet') return 1; const D = this.S.data.tools[t]; if (!D?.levels) return 0; let l = this.level[t] || 0; D.levels.forEach((q, i) => { if (q.item && this.S.bag.count(q.item) > 0) l = Math.max(l, i + 1); }); return l; }
  info(t) { const D = this.S.data.tools[t], l = this.has(t); return l && D.levels ? { ...D.levels[l - 1], level: l } : null; }
  get wheel() { return ALL.map((t) => ({ id: t, name: this.info(t)?.name || this.S.data.tools[t].name, text: this.S.data.tools[t].text, level: this.has(t), owned: this.has(t) > 0, active: t === this.tool })); }
  next() { const L = ORDER.filter((t) => this.has(t)); if (L.length < 2) { this.S.say('No tools yet. Somebody in every village has a rod or a bow too many.'); return; } this.set(L[(L.indexOf(this.tool) + 1) % L.length]); }
  set(t, quiet) {
    if (!ALL.includes(t)) return false; const p = this.g.player; if (t !== 'gauntlet' && (!this.has(t) || p.mode === 'creature')) { if (!quiet) this.S.say(p.mode === 'creature' ? 'Paws are not made for this. Take the ring off first.' : `You do not have a ${this.S.data.tools[t].name.toLowerCase()} yet.`); return false; }
    if (t === this.tool) return true; this.S.bow.cancel(); this.S.line.stop(true); this.tool = t; this.S.tool = t; this.build(); this.g.bus.emit('tool', { tool: t, level: this.has(t) }); if (!quiet) this.g.audio?.play?.(t === 'gauntlet' ? 'ui_move' : 'tool_out', { pos: p.pos, gain: 0.6 }); return true;
  }
  build() { this.off?.(); this.off = null; this.obj?.userData.free?.(); this.obj = null; const l = this.has(this.tool), t = this.tool; this.stowed = false; if (t === 'gauntlet' || t === 'hammer') return; this.obj = t === 'bow' ? makeBow(l) : t === 'rod' ? makeRod(l) : t === 'axe' ? makeAxe(Math.min(3, l)) : makePick(Math.min(3, l)); this.obj.frustumCulled = false; this.hold(); }
  hold() { const h = { bow: 'left', rod: 'right', axe: 'both', pick: 'both' }[this.tool]; if (this.g.player.hold) this.off = this.g.player.hold(this.obj, h); else { this.g.scene.add(this.obj); this.loose = true; this.off = () => this.obj?.removeFromParent(); } }
  /** For a moment, another tool: axe and pick come out by themselves and go away again. */
  borrow(t) { if (!this.has(t) || this.tool === t) return () => {}; const was = this.tool; this.set(t, true); return () => { if (this.tool === t) this.set(this.has(was) ? was : 'gauntlet', true); }; }
  update(dt) {
    const p = this.g.player; if (!p) return; if (this.tool !== 'gauntlet' && p.mode === 'creature') this.set('gauntlet', true); const away = AWAY.has(p.state) || p.alive === false; if (this.obj && away !== this.stowed) { this.stowed = away; if (away) { this.off?.(); this.off = null; this.S.bow.cancel(); this.S.line.stop(true); } else this.hold(); }
    if (this.loose && this.obj && !this.stowed) { const s = Math.sin(p.yaw), c = Math.cos(p.yaw); this.obj.position.set(p.pos.x + s * 0.35 - c * 0.3, p.pos.y + 1.1, p.pos.z + c * 0.35 + s * 0.3); this.obj.rotation.set(this.tool === 'rod' ? 0.8 : 0, p.yaw, 0, 'YXZ'); }
    for (let i = this.loot.length - 1; i >= 0; i--) { const q = this.loot[i]; q.t += dt; const k = q.t / q.T; if (k < 0) { q.m.visible = false; continue; } q.m.visible = true; if (k >= 1) { q.m.removeFromParent(); this.loot.splice(i, 1); q.done?.(); continue; } const e = k * k * (3 - 2 * k); p.bonePos?.('chest', TO) || TO.copy(p.pos).setY(p.pos.y + 1.1); TO.y -= 0.15; q.m.position.lerpVectors(q.from, TO, e); q.m.position.y += Math.sin(Math.PI * k) * q.up; q.m.rotation.y += dt * 5; q.m.scale.setScalar(q.s * (k > 0.8 ? 1 - (k - 0.8) * 4 : 1)); }
  }
  /** An item hops from the world into your bag. */
  fly(id, from, delay = 0, done = null, up = 0.55) { if (this.loot.length > 24) { done?.(); return; } const m = itemModel(id, this.S.bag.item(id)); m.castShadow = false; m.visible = false; this.g.scene.add(m); this.loot.push({ m, from: from.clone(), t: -delay * 0.55, T: 0.55, up: up + Math.random() * 0.25, s: 1.25, done }); }
  /** Eat or drink something you can see. */
  async consume(id, it) { const p = this.g.player, a = this.g.audio; if (!p.act || p.doing || this.S.busy) { a?.play?.(it.drink ? 'drink' : 'eat', { pos: p.pos }); return; } const had = this.tool; if (had !== 'gauntlet') { this.off?.(); this.off = null; } const m = itemModel(id, it); m.scale.setScalar(1.1); const off = p.hold(m, 'right'); a?.play?.(it.drink ? 'drink' : 'eat', { pos: p.pos }); await p.act(it.drink ? 'drink' : 'eat', { time: 1.5 }); off(); if (had !== 'gauntlet' && this.tool === had && !this.stowed) this.hold(); }
  save() { return { tool: this.tool === 'bow' || this.tool === 'rod' ? this.tool : 'gauntlet', level: this.level }; }
  load(s) { if (!s) return; this.level = { ...s.level }; this.wantTool = s.tool; }
  dispose() { this.off?.(); this.obj?.userData.free?.(); for (const q of this.loot) q.m.removeFromParent(); this.loot.length = 0; }
}
const TO = new THREE.Vector3();
