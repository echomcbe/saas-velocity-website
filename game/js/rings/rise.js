// A legendary rises: its second stage. Three relics from its own story (relics.js), a little of its class, a few crystals and its trust, brought to the great fire of the Ring Forge.
//   rings.canRise(uid) -> {ok, why, relics: [{id, name, region, hint, have}], needs: [{id, need, have}], bond: {have, need}, near}   always an answer, also for rings that cannot rise
//   rings.rise(uid)    -> true (it has risen) · false (not at the Ring Forge) · null (the player left, or something is missing)
// Sets ring.risen = true; its stage stays 3 inside, the texts say stage 1 and stage 2. Event: rise {uid, id, from, to}
import * as THREE from 'three';
import { report } from '../core/core.js';
import { forgeScene } from './forgescene.js';

export const COST = { material: 8, crystal: 4, bond: 60 };
/** The mythical beings have no class: day and night for the one that is time, the sky and the ground for the one that is distance, a little of all twelve for the one that keeps the balance. */
const TWELVE = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'poison', 'dark', 'light'], MYTH = { myth_time: [['m_light', 8], ['m_dark', 8], ['crystal', 12]], myth_space: [['m_sky', 8], ['m_earth', 8], ['crystal', 12]], myth_nature: TWELVE.map((c) => ['m_' + c, 2]) };
const price = (d) => (d.mythic ? MYTH[d.id] || [['crystal', 12]] : [['m_' + d.cls, COST.material], ['crystal', COST.crystal]]);
const { sin, cos, max, atan2, PI } = Math, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), hide = (c, on) => { if (c?.root) c.root.visible = on; }, list = (L) => (L.length < 2 ? L.join('') : `${L.slice(0, -1).join(', ')} and ${L.at(-1)}`);

export class Rise {
  constructor(g, rings) { this.g = g; this.R = rings; }
  can(uid) {
    const g = this.g, R = this.R, r = typeof uid === 'object' ? uid : R.get(uid), d = r && R.data(r), S = R.smithy, near = !!S?.near, no = (why) => ({ ok: false, why, relics: [], needs: [], bond: { have: Math.round(r?.bond || 0), need: COST.bond }, near }); if (!r) return no('This ring is not in your bag.'); if (!d.risen) return no(d.mythic ? 'It has always been whole. There is nothing to add.' : 'Only a legendary has a second stage. Other rings grow through training, battles, tasks and finds.'); if (!d.legendary && !d.mythic) return no('Only a legendary has a second stage.');
    const bag = S?.bag?.(), count = (id) => +(bag?.count?.(id) || 0), relics = R.relics?.of?.(r.id) || (d.risen.relics || []).map((q) => ({ ...q, have: !!r.risen })), needs = price(d).map(([id, need]) => ({ id, need, have: count(id) })), bond = { have: Math.round(r.bond || 0), need: COST.bond };
    const lack = relics.filter((q) => !q.have), poor = needs.filter((q) => q.have < q.need), name = R.name(r), P = []; if (lack.length) P.push(d.mythic ? ['', 'one more thing, and nobody can tell you its name', 'two more things, and nobody can tell you their names', 'three things, and nobody can tell you their names'][lack.length] : lack.length === relics.length ? `its three relics` : list(lack.map((q) => q.name))); if (poor.length > 3) P.push(`a little of ${poor.length === needs.length ? 'every class' : `${poor.length} more classes`}`); else for (const q of poor) P.push(`${q.need - q.have} more ${g.data.items?.[q.id]?.name || (q.id === 'crystal' ? 'Cave Crystal' : q.id)}`);
    const why = r.risen ? `${name} has risen already.` : P.length ? `${name} still needs ${list(P)}.${bond.have < bond.need ? ' It must also trust you more.' : ''}` : bond.have < bond.need ? `${name} does not trust you enough yet. Feed it, pet it and fight beside it.` : ''; return { ok: !why, why, relics, needs, bond, near };
  }

  async go(uid) {
    const g = this.g, R = this.R, r = R.get(uid), S = R.smithy, c = this.can(uid); if (!r || this.on || S?.busy || R.busy || R.loading || R.recalling || !g.player.alive) return null; if (!c.ok) { g.ui?.toast?.(c.why, { icon: 'forge' }); return null; } if (!c.near) return false; if (g.combat?.inFight || g.combat?.boss) { g.ui?.toast?.('Not in the middle of a fight', { icon: 'ring' }); return null; }
    this.on = true; if (S) S.busy = true; const d = R.data(r), from = R.name(r), to = d.risen.name; let risen = false;
    try {
      if (R.worn) await R.unwear({ quick: true }); if (R.companion) await R.recall({ quick: true });
      const T = g.data.relics?.relics || {}, res = await forgeScene(g, { mode: 'rise', record: d, cls: d.cls, from, name: to, line: d.risen.line, temper: r.temper || 0, trinkets: (r.trinkets || []).map((t) => t?.id || t || null), relics: c.relics.slice(0, 3).map((q) => ({ id: q.id, name: q.name, line: T[q.id]?.melt || '' })), last: () => g.ui?.fade?.(true, 0) }); if (!res || res.left) { g.ui?.fade?.(false, 0.4); return null; }
      const bag = S?.bag?.(); for (const q of c.needs) bag?.take?.(q.id, q.need); r.risen = true; r.stage = 3; r.hp = 1; r.energy = 100; r.tired = 0; risen = true; R.icons.clear(); R.bondUp?.(r, res.quality > 0.85 ? 12 : 6); R.dress?.(r); g.bus.emit('rise', { uid: r.uid, id: r.id, from, to }); g.save?.write?.(); await this.stand(r); return true;
    } catch (e) { report(e, 'rise'); return risen || null; } finally { this.on = false; if (S) S.busy = false; g.ui?.fade?.(false, 0.6); }
  }

  /** In front of the great door, with the leaning tower behind it: the ring opens, the legendary comes out as you know it, and there, under the open sky, it rises (evolve.js, the great version). */
  async stand(r) {
    const g = this.g, R = this.R, P = g.player, w = g.world, F = R.relics?.F, hall = F?.where?.('forge_hall'), door = F?.where?.('forge_door'), size = g.creatures.sizeOf?.(r.id, 3, true) || 12, half = size / 2, dir = hall && door ? V(door.x - hall.x, 0, door.z - hall.z).normalize() : V(sin(P.yaw + PI), 0, cos(P.yaw + PI)), base = door && w.land ? V(door.x, door.y, door.z) : P.pos.clone().addScaledVector(dir, 2); let old = null, c = null;
    const spot = (d) => { const p = base.clone().addScaledVector(dir, d); p.y = w.groundAt(p.x, base.y + 6, p.z); return p; }, at = spot(half + 5), me = spot(half + 5 + max(8, size * 0.72)); w.collide?.(me, 0.4); const yaw = atan2(at.x - me.x, at.z - me.z); if (P.teleport) await P.teleport(me, yaw); else { P.pos.copy(me); P.yaw = yaw; } R.lock('rise');
    const body = (ring) => R.spawn(ring, at).then((q) => { if (q) { hide(q, false); q.yaw = yaw + PI; q.hold = true; } return q; }), look = { cls: R.look(r), size: R.handSize };
    try {
      const was = { ...r, risen: false }; [old, c] = await Promise.all([body(was), body(r)]); const side = V(cos(yaw), 0, -sin(yaw)), H = size * 0.5, eye = me.clone().addScaledVector(dir, 3.4).addScaledVector(side, -1.7); eye.y = max(w.groundAt(eye.x, eye.y + 4, eye.z) + 1, me.y + 1.25); const see = at.clone().setY(at.y + H * 0.55);
      if (old) await P.cutscene(async (cam) => {
        cam.cut?.({ pos: eye, look: me.clone().lerp(see, 0.25).setY(me.y + 1.6), fov: 46 }); await cam.wait(0.3); g.ui?.fade?.(false, 0.9); await cam.wait(0.5); P.play?.('throw'); g.audio?.play?.('ring_throw', { pos: P.pos });
        cam.to({ pos: eye.clone().addScaledVector(side, -0.4), look: see, fov: 56, time: 1.9 }); await R.anim.run('throw', { from: P, at, coming: Promise.resolve(old), ring: R.model(was, { stage: 3 }), ...look }); await cam.wait(0.7);
      }); else g.ui?.fade?.(false, 0.6);
      const d = R.data(r), move = d.risen?.move?.name; if (old && c) await R.anim.run('evolve', { from: old, to: c, cls: look.cls, ring: R.model(r, { stage: 3, risen: true }), twin: () => R.model(r, { stage: 3, risen: true }), rings: 3, grand: true, card: { name: R.name(r), stage: 'Stage 2', news: move ? [move] : [] } });
    } catch (e) { report(e, 'rise: stand'); } finally { old?.dispose?.(); R.unlock(); if (c && !c.gone) { hide(c, true); c.hold = false; c.follow = P; R.companion = c; R.companionRing = r; } }
  }
}
