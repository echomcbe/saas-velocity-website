// Folding: a ring can hold back a part of a giant. In villages, houses, caves and other narrow places a creature of over 3.4 m that walks with you, or that you are, shrinks softly to 3.4 m and grows again outside.
// One rule for both: foldTick(creature, dt) every frame, foldNow(creature) when it steps out of its ring. The body then has creature.size (now) and creature.grown (all of it); radius, height, hull and powers follow by themselves.
// Wild creatures and bosses never fold. While a fight is going on nothing changes, except that a giant takes its full size in a boss ring. creature.noFold = true keeps it at its true size.
import * as THREE from 'three';
import { clamp } from '../util.js';

export const FOLDED = 3.4;
export const foldSize = (grown, k) => (grown <= FOLDED || k >= 1 ? grown : FOLDED * Math.pow(grown / FOLDED, k)); // even steps in proportion, so it never seems to jump
const v = new THREE.Vector3(), TIME = 0.85, soft = (k) => k * k * (3 - 2 * k);

/** Is there too little room here for this creature at its true size? '' or 'village', 'house', 'cave', 'narrow'. */
export function narrow(c) {
  const g = c.game, w = g.world, p = c.pos, in_ = c.foldTo === 0, vil = c.sys.night?.village?.(p); if (vil && Math.hypot(vil.x - p.x, vil.z - p.z) < vil.r + (in_ ? 10 : 2)) return 'village';
  if (w.places?.indoor?.at?.(p.x, p.y + 0.5, p.z)) return 'house';
  const tall = c.grown * c.tall, roof = w.ceilingAt ? w.ceilingAt(p.x, p.y + 0.5, p.z) : Infinity; if (roof - p.y < tall * (in_ ? 1.6 : 1.3)) return 'cave';
  if (c.medium === 'air' || c.air || (c.medium === 'water' && c.water - p.y > 3)) return ''; // over the roofs and in deep water there is always room
  // eight looks around at the width it would have: walls, trunks and rock on both sides mean a narrow place
  const r = clamp(c.grown * 0.3, 1.6, 6); let bits = 0, n = 0; for (let i = 0; i < 8; i++) { const a = i * 0.7854, x = p.x + Math.sin(a) * r, z = p.z + Math.cos(a) * r; v.set(x, p.y, z); w.collide(v, 0.5, 2); if ((v.x - x) ** 2 + (v.z - z) ** 2 > 0.01 || w.groundAt(x, p.y + 1, z) - p.y > r * 1.5) { bits |= 1 << i; n++; } }
  const both = (bits & (bits >> 4) & 15) !== 0; return n >= (in_ ? 4 : 5) && both ? 'narrow' : '';
}
const wants = (c) => { const K = c.game.combat; if (c.noFold || c.grown <= FOLDED || c.boss || (c.wild && !c.worn)) return 1; if (K?.boss) return c.foldTo === 0 && narrow(c) === 'cave' ? 0 : 1; if (K?.inFight || c.fight?.act) return c.foldTo; return narrow(c) ? 0 : 1; };
const put = (c, k) => { c.foldK = k; c.fold = soft(k); c.resize(); };

/** At once, without a show: for a creature that has just come out of its ring. */
export function foldNow(c) { c.foldTo ??= 1; const K = c.game.combat, was = c.foldTo; c.foldTo = K?.inFight && !K.boss ? (narrow(c) ? 0 : 1) : wants(c); c.foldK ??= 1; if (c.foldTo !== was || c.foldK !== c.foldTo) put(c, c.foldTo); c.foldT = 0.4; c.foldWait = 0; }
export function foldTick(c, dt) {
  if (c.grown <= FOLDED) { if (c.fold !== 1) { c.foldTo = c.foldK = c.fold = 1; c.resize(); } return; } c.foldTo ??= 1; c.foldK ??= 1;
  if ((c.foldT = (c.foldT || 0) - dt) <= 0) { c.foldT = 0.3; const to = wants(c); if (to === c.foldTo) c.foldWait = 0; else if (to < c.foldTo || (c.foldWait = (c.foldWait || 0) + 0.3) > 0.8) { c.foldTo = to; c.foldWait = 0; turn(c, to); } } // small at once, great again only when there is room for a moment
  if (c.foldK !== c.foldTo) { const d = dt / TIME; put(c, c.foldTo > c.foldK ? Math.min(1, c.foldK + d) : Math.max(0, c.foldK - d)); if (c.foldK === c.foldTo && c.foldTo === 1 && c.grown > 7 && c.medium === 'ground') c.sys.tread?.(c, 1.2); }
}
function turn(c, to) { const g = c.game; if (c.body.visible && c.root.visible) { c.bonePos('chest', v); g.fx?.burst?.(v, { cls: c.cls, size: Math.min(3, c.size * 0.4), power: 0.5, ground: false }); g.audio?.play?.('call_' + c.cls, { pos: c.pos, gain: 0.35, rate: to ? 0.75 : 1.25 }); } g.bus?.emit?.('creature:fold', { creature: c, small: !to }); }
