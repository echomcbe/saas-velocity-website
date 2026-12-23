// The twelve ways to become a creature. Each class has its own idea, its own timing, its own road for the body, its own set pieces and its own camera.
//   fire      a furnace: a whirl of flame climbs, the creature drops through it and blows the fire open
//   water     a tide: the sea rises round you into a sphere, you float, the sphere breaks into a crown of spray
//   ice       a freeze: crystal grows inwards and locks you in, one held breath, a crack, and it shatters
//   earth     a mountain: slabs heave up and lean together, the creature pushes up from below and throws them off
//   leaf      a bud: roots climb, great leaves fold shut around you, and the flower opens with the creature inside
//   magic     a fold: three circles turn round you, you are cut into slices and drawn again from the top down
//   sky       a dive: the wind carries you high above the camera, and the creature falls like a star
//   electric  a strike: three bolts, three jumps, the body flickers between two shapes and the last bolt lands it
//   fairy     a dance: a turn on the toes, silk and petals, great wings of light that fold into the body
//   poison    a brew: a shining bubble swells round you, the shape wobbles, and it pops
//   dark      an eclipse: you sink into your own shadow, and something rises out of it under a black sun
//   light     a dawn: a sun climbs behind you, you turn to gold and the rays draw the creature in the air
//   first     the whole (Aeonyx only): twelve gates light up round you like the hours of a clock, each class sends its thread into the body, and the twelve run together into one ring of white gold
// GRAND is laid over the stage 4 and 5 scene of the legendaries and of the First Ring: a pillar of the element up into the sky, a crown of light opening above the clouds, a halo behind the body.
// Times are seconds from the start: cast (ring leaves the hand), grow (ring drops round you), light (it rises and turns you to light), flow (body streams into the new shape), close (new shape complete), land, free (control comes back), end.
import * as THREE from 'three';
import { TAU, clamp, lerp } from '../util.js';
import { ease, seg, Matter, Curtain, Disc, Ribbons, SHAPES, SWARM, SPIKE, PANEL, PETAL, FLAME, WATER, WIND, MIST, SHAFTS, SMOKE, BUBBLE, SILK, CROWN, PILLAR, WHEEL, HALO, RUNE, SUN, ECLIPSE, CLOUD, WINGS, FLASHRING, STRIKE, BOLT, VINE, SASH } from './stagecraft.js';

const V = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler(), ZED = new THREE.Vector3(0, 0, 1);
const { io, in2, in3, out2, out3, out5, back, bump } = ease;
export const TIME = { cast: 0, grow: 0.26, light: 0.58, flow: 1.02, close: 1.68, land: 1.96, free: 2.55, end: 2.95 };

// A kit owns its parts, places them once (start) and moves them every frame. S holds the stage: C centre of the body, base point on the ground, R and H radius and height of the new body, B 0..1 from human size to creature size.
class Kit {
  constructor(rig) { this.rig = rig; this.u = rig.u; this.parts = []; this.few = rig.few; }
  add(p) { this.parts.push(p); this.rig.node.add(p.mesh); return p; }
  matter(geo, n, mode, layout) { return this.add(new Matter(this.u, geo, Math.max(4, Math.round(n * (mode === SWARM ? this.few : 1))), mode, layout)); }
  curtain(m) { return this.add(new Curtain(this.u, m)); } disc(m, s) { return this.add(new Disc(this.u, m, s)); } ribbons(n, p, m) { return this.add(new Ribbons(this.u, n, p, m)); }
  start(S) { for (const p of this.parts) { p.seat?.(S.ground, S.base, S.R); if (p instanceof Matter || p instanceof Curtain) p.u.uGround.value = S.base.y; if (p.mesh) p.mesh.visible = false; } }
  hide() { for (const p of this.parts) p.mesh.visible = false; }
  dispose() { for (const p of this.parts) { p.mesh.removeFromParent(); p.dispose(); } }
  /** Lets the body be seen through crowded scenes: all light planes and curtains at a part of their strength. Call it right after frame(). */
  thin(k) { for (const p of this.parts) if (p instanceof Curtain || p instanceof Disc) { const a = p.u.uA; if (a.value !== p.thinned) p.full = a.value; p.thinned = a.value = p.full * k; } }
  // shared moves
  swarm(m, S, t, o = {}) { const T = S.T, u = m.u; u.uIn.value = seg(t, T.grow, T.flow); u.uSuck.value = in2(seg(t, T.close - 0.22, T.land - 0.02)) * (o.suck ?? 1); u.uOut.value = seg(t, T.land, T.land + (o.out ?? 0.95)) * 1.15; u.uR.value = lerp(0.95, S.R * (o.r ?? 1.05), S.B); u.uH.value = lerp(2, S.H * (o.h ?? 1.1), S.B); u.uSpinT.value = S.spin * (o.spin ?? 1); u.uScale.value = (o.size ?? 0.07) * lerp(1, S.size, 0.5); u.uGlowIn.value = S.glow; m.mesh.visible = t > T.grow && t < T.land + (o.out ?? 0.95) + 0.1; }
  face(d, S, x, y, z, s) { d.mesh.position.set(S.base.x + x, S.base.y + y, S.base.z + z); d.mesh.quaternion.copy(S.cam.quaternion); d.mesh.scale.setScalar(s); }
}
const rings = (inner, outer, h, s) => (i, n, r) => { const k = i / n; return { a: k * TAU * 2 + r() * 0.35, r: lerp(outer, inner, i % 2) + r() * 0.18, h: h * (0.55 + r() * 0.75) * (i % 2 ? 1.2 : 0.8), d: i % 2 ? 0.55 + r() * 0.45 : r() * 0.4, s: s * (0.7 + r() * 0.6) }; };

const C = {};

C.fire = {
  T: { land: 1.98 }, dirA: 1, dirB: -1, ragB: 0.3, shake: 0.55, slow: 0.35,
  cam: [[0.3, 34, 8, 1.05, 0.62], [0.8, 62, 6, 1.02, 0.55], [1.4, 84, 6, 1.16, 0.6], [1.98, 104, -3, 1.04, 0.5], [2.45, 118, 0, 0.96, 0.54]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = 0.45 * io(seg(t, T.light, T.flow + 0.3)); B.uSc.value = lerp(0.62, 1, out3(seg(t, T.flow, T.close))); B.uLift.value = S.H * 0.42 * (1 - in3(seg(t, T.close - 0.12, T.land))) * out2(seg(t, T.flow, T.flow + 0.2)); A.uHeat.value = seg(t, T.light, T.flow) * 0.2; },
  build(k) { const wall = k.curtain(FLAME), low = k.curtain(FLAME), chip = k.matter(SHAPES.chip(), 64, SWARM); return { frame(S, t) { const T = S.T, g = out2(seg(t, T.light - 0.16, T.flow + 0.25)), o = seg(t, T.land, T.land + 0.42), d = seg(t, T.close - 0.1, T.land); wall.u.uR.value = lerp(0.95, S.R * 1.12, S.B); wall.u.uH.value = lerp(2.6, S.H * 1.7, S.B); wall.u.uSpinT.value = -S.spin * 1.35; wall.u.uOpen.value = out2(o); wall.set(g, 1 - io(o)); low.u.uR.value = lerp(1.25, S.R * 1.5, S.B); low.u.uH.value = 0.55 + S.H * 0.22; low.u.uSpinT.value = S.spin * 0.8; low.u.uOpen.value = out3(seg(t, T.land, T.land + 0.7)) * 0.95; low.set(out2(seg(t, T.grow, T.flow)) * (1 + d * 0.4), 1 - io(seg(t, T.land + 0.05, T.land + 0.6))); k.swarm(chip, S, t, { size: 0.032, spin: -1.4 }); } }; },
};

C.water = {
  T: { flow: 1.04, close: 1.72, land: 2.02 }, dirA: 0, dirB: 0, shake: 0.4, slow: 0.3,
  cam: [[0.3, 30, 14, 1.05, 0.6], [0.85, 58, 9, 1.05, 0.62], [1.45, 92, 3, 1.16, 0.62], [2.02, 116, -5, 1.04, 0.5], [2.5, 122, -2, 0.96, 0.56]],
  move(t, S, A, B) { const T = S.T, bob = Math.sin(t * 5) * 0.05; A.uLift.value = 0.75 * io(seg(t, T.light - 0.1, T.flow)) + bob; A.uWob.value = 0.03 * seg(t, T.light, T.flow); A.uSpin.value = 0.5 * io(seg(t, T.light, T.flow + 0.4)); B.uSc.value = lerp(0.5, 1, io(seg(t, T.flow, T.close + 0.05))); B.uWob.value = 0.09 * S.size * (1 - io(seg(t, T.flow, T.land - 0.04))); B.uLift.value = (S.H * 0.2 + bob) * (1 - in2(seg(t, T.land - 0.14, T.land))) * io(seg(t, T.flow, T.flow + 0.3)); },
  build(k) {
    const ball = k.curtain(WATER), drops = k.matter(SHAPES.drop(), 60, SWARM), crown = k.curtain(CROWN), spray = k.matter(SHAPES.drop(), 44, SWARM), wash = k.curtain(MIST);
    return { frame(S, t) { const T = S.T, g = io(seg(t, T.grow + 0.05, T.flow + 0.02)), o = seg(t, T.land, T.land + 0.2); ball.u.uR.value = lerp(1.15, S.R * 1.22, S.B); ball.u.uH.value = lerp(2.65, S.H * 1.42, S.B); ball.u.uSpinT.value = S.spin * 0.5; ball.u.uOpen.value = out2(o) * 0.55; ball.set(g, 1 - out2(o)); k.swarm(drops, S, t, { size: 0.042, r: 1.35, spin: 0.7, suck: 0 }); const c = seg(t, T.land - 0.02, T.land + 0.6); crown.u.uR.value = S.R * (0.95 + out3(c) * 0.8); crown.u.uH.value = S.H * 0.66 * Math.sin(Math.min(1, c * 1.02) * Math.PI) ** 0.75; crown.u.uOpen.value = seg(c, 0.45, 1); crown.set(c > 0 && c < 1 ? 1 : 0, 1); spray.u.uIn.value = 1; spray.u.uR.value = S.R * 0.95; spray.u.uH.value = S.H * 0.5; spray.u.uOut.value = seg(t, T.land - 0.02, T.land + 0.8) * 1.15; spray.u.uScale.value = 0.05 * S.size; spray.u.uSpinT.value = 0; spray.mesh.visible = c > 0 && t < T.land + 0.85; wash.u.uR.value = S.R * (1.2 + out3(c) * 1.1); wash.u.uH.value = S.H * 0.35; wash.u.uSpinT.value = S.spin * 0.2; wash.set(c > 0 ? 1 : 0, (1 - c) * 0.8); } };
  },
};

C.ice = {
  T: { flow: 0.98, close: 1.5, land: 1.98 }, dirA: 0, dirB: 0, ragA: 1, shake: 0.5, slow: 0.12, land: 'still',
  cam: [[0.3, 40, 10, 1.04, 0.6], [0.8, 70, 4, 0.98, 0.58], [1.35, 86, 1, 1.12, 0.55], [1.9, 90, 0, 0.98, 0.54], [2.02, 102, -4, 1.1, 0.5], [2.5, 112, -1, 0.98, 0.56]],
  move(t, S, A, B) { const T = S.T; B.uSc.value = lerp(0.7, 1, out5(seg(t, T.flow, T.close))); A.uLift.value = B.uLift.value = 0; B.uGlow.value = 1 - 0.45 * seg(t, T.close, T.land - 0.12) + 0.6 * seg(t, T.land - 0.1, T.land); },
  build(k) {
    const field = k.matter(SHAPES.crystal(), 30, SPIKE, rings(0.92, 1.42, 0.42, 1)), cage = k.matter(SHAPES.crystal(), 9, SPIKE, (i, n, r) => ({ a: i / n * TAU + r() * 0.3, r: 0.66 + (i % 3) * 0.12, h: 0.8 + r() * 0.42, d: 0.1 + (i % 3) * 0.35, s: 1.5 + r() * 0.8 })), dust = k.matter(SHAPES.shard(), 60, SWARM), fog = k.curtain(MIST);
    return { frame(S, t) { const T = S.T, crack = seg(t, T.land - 0.3, T.land), o = seg(t, T.land, T.land + 0.85); for (const [m, a, b, h, sc] of [[field, T.grow, T.flow + 0.2, S.H * 0.95, 0.11], [cage, T.flow - 0.1, T.close - 0.06, S.H * 1.05, 0.2]]) { m.u.uR.value = lerp(1.15, S.R * 1.08, m === cage ? 1 : S.B); m.u.uH.value = h; m.u.uIn.value = seg(t, a, b); m.u.uOut.value = o * 1.12; m.u.uScale.value = sc * S.size; m.u.uCrack.value = crack; m.u.uGlowIn.value = S.glow; m.mesh.visible = t > a && o < 1; } field.u.uLean.value = -0.42; field.u.uClear.value = 0.78; field.u.uGlowIn.value = S.glow * 0.55; cage.u.uLean.value = 0.3; cage.u.uClear.value = 0.6; cage.u.uThin.value = 1 - seg(t, T.land - 0.02, T.land + 0.06); cage.u.uGlowIn.value = S.glow * 0.2; k.swarm(dust, S, t, { size: 0.05, r: 1.2, spin: 0.3, suck: 0 }); dust.u.uSpinT.value = S.spin * 0.3; fog.u.uR.value = S.R * (1.3 + o); fog.u.uH.value = S.H * 0.3; fog.u.uSpinT.value = t * 0.4; fog.set(seg(t, T.light, T.close), 0.8 * (1 - o)); } };
  },
};

C.earth = {
  T: { grow: 0.28, light: 0.62, flow: 1.08, close: 1.74, land: 2.04, end: 3 }, dirA: -1, dirB: 1, shake: 0.8, slow: 0.4,
  cam: [[0.3, 36, 12, 1.1, 0.55], [0.85, 60, 14, 1.12, 0.5], [1.45, 78, 8, 1.24, 0.5], [2.04, 98, -4, 1.1, 0.46], [2.5, 112, -2, 0.96, 0.54]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = -0.12 * seg(t, T.light, T.flow); B.uLift.value = -S.H * 1.02 * (1 - ease.back(seg(t, T.flow + 0.1, T.land)) * 0.999); B.uFloor.value = S.base.y - 0.02; B.uSc.value = lerp(0.86, 1, seg(t, T.flow, T.close)); },
  build(k) {
    const slab = k.matter(SHAPES.slab(), 13, SPIKE, (i, n, r) => ({ a: i / n * TAU + (r() - 0.5) * 0.25, r: 0.98 + (i % 2) * 0.24, h: 0.62 + r() * 0.42 + (i % 2) * 0.12, d: (i * 5 % n) / n * 0.95, s: 1.1 + r() * 0.6 })), rock = k.matter(SHAPES.rock(), 40, SWARM), dust = k.curtain(MIST);
    return { frame(S, t) { const T = S.T, o = seg(t, T.land - 0.02, T.land + 0.95); slab.u.uIn.value = seg(t, T.grow + 0.05, T.close - 0.1); slab.u.uR.value = lerp(1.3, S.R * 1.14, S.B); slab.u.uH.value = lerp(1.9, S.H * 1.05, S.B); slab.u.uLean.value = lerp(-0.12, 0.62, io(seg(t, T.flow, T.close))); slab.u.uScale.value = 0.27 * S.size; slab.u.uOut.value = o * 1.12; slab.u.uGlowIn.value = S.glow * 1.3; slab.u.uCrack.value = seg(t, T.close - 0.1, T.land); slab.u.uClear.value = 0.86; slab.mesh.visible = t > T.grow && o < 1; k.swarm(rock, S, t, { size: 0.075, r: 1.15, spin: 0.35, suck: 0.3 }); dust.u.uR.value = lerp(1.4, S.R * 1.5, S.B) * (1 + out3(o) * 0.9); dust.u.uH.value = 0.7 + S.H * 0.3; dust.u.uSpinT.value = t * 0.5; dust.set(io(seg(t, T.grow, T.flow)), 0.95 * (1 - o)); } };
  },
};

C.leaf = {
  T: { flow: 1.06, close: 1.66, land: 2.0 }, dirA: 1, dirB: 2, shake: 0.28, slow: 0.35,
  cam: [[0.3, 28, 24, 1.08, 0.5], [0.85, 58, 17, 1.34, 0.52], [1.45, 88, 11, 1.34, 0.5], [2.0, 106, 5, 1.12, 0.5], [2.5, 116, -1, 0.98, 0.55]],
  move(t, S, A, B) { const T = S.T; A.uSpin.value = -1.4 * io(seg(t, T.light, T.flow + 0.4)); A.uLift.value = 0.2 * seg(t, T.light, T.flow); B.uSc.value = lerp(0.3, 0.66, out3(seg(t, T.flow + 0.08, T.close))) + 0.34 * back(seg(t, T.close - 0.04, T.land + 0.06)); B.uLift.value = 0.18 * S.H * bump(seg(t, T.close, T.land)); },
  build(k) {
    const bud = k.matter(SHAPES.petalBig(), 13, PETAL, (i, n, r) => ({ a: (i < 6 ? i / 6 : (i - 6 + 0.5) / 7) * TAU, r: i < 6 ? 0 : 1, h: i < 6 ? 1.02 : 0.9 + r() * 0.1, d: (i % 6) / 6, s: i < 6 ? 1.05 : 1.25 })), vine = k.ribbons(6, 26, VINE), leaf = k.matter(SHAPES.leaf(), 56, SWARM);
    return { frame(S, t) { const T = S.T, gone = seg(t, T.land + 0.45, T.end); bud.u.uIn.value = io(seg(t, T.light, T.flow + 0.22)); /* a creature that grows is never locked in: the bud is a cup it rises from */ bud.u.uOpen.value = Math.max(S.whole ? 0.5 : 0, io(seg(t, T.close - 0.08, T.land + 0.32))); bud.u.uR.value = lerp(1.1, S.R * 1.1, S.B); bud.u.uH.value = lerp(2.2, S.H * (S.whole ? 0.8 : 1.25), S.B); bud.u.uScale.value = lerp(0.85, S.R * (S.whole ? 0.6 : 0.78), S.B); bud.u.uGlowIn.value = S.glow * 1.5; bud.u.uOut.value = gone; bud.mesh.visible = t > T.light && gone < 1; const g = io(seg(t, T.grow, T.flow + 0.3)), n = vine.pts, R = lerp(1.05, S.R * 1.2, S.B), H = lerp(1.8, S.H * 0.95, S.B); for (let c = 0; c < vine.count; c++) for (let i = 0; i < n; i++) { const q = i / (n - 1), a = c / vine.count * TAU + q * 4.4 + S.spin * 0.12, r = R * (1.25 - 0.45 * q + 0.35 * out2(seg(t, T.close, T.land + 0.3)) * q); vine.point(c, i, S.base.x + Math.cos(a) * r, S.base.y - 0.1 + q * H * (0.75 + 0.25 * Math.sin(c * 2.3)), S.base.z + Math.sin(a) * r); } vine.done(); vine.u.uW.value = 0.05 * S.size; vine.u.uHead.value = g * 1.04; vine.u.uA.value = 1 - gone; vine.mesh.visible = g > 0 && gone < 1; k.swarm(leaf, S, t, { size: 0.24, r: 1.25, spin: -1, suck: 0 }); } };
  },
};

C.magic = {
  T: { light: 0.6, flow: 1.04, close: 1.72, land: 1.98 }, dirA: 1, dirB: -1, ragA: 0.14, ragB: 0.08, shake: 0.3, slow: 0.25,
  cam: [[0.3, 30, 10, 1.04, 0.6, -4], [0.85, 58, 6, 1.02, 0.6, -9], [1.45, 90, 2, 1.2, 0.56, 5], [1.98, 108, -5, 1.06, 0.5, 2], [2.5, 118, -1, 0.96, 0.56, 0]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = 0.9 * io(seg(t, T.light - 0.05, T.flow + 0.2)); A.uTwist.value = 2.6 * in2(seg(t, T.flow - 0.1, T.close)); B.uTwist.value = -2.4 * (1 - out3(seg(t, T.flow, T.close + 0.05))); B.uLift.value = S.H * 0.2 * (1 - in2(seg(t, T.close, T.land))); B.uSc.value = lerp(0.85, 1, seg(t, T.flow, T.close)); },
  build(k) {
    const d = [k.disc(RUNE, 0), k.disc(RUNE, 1), k.disc(RUNE, 2)], top = k.disc(RUNE, 3), cube = k.matter(SHAPES.rune(), 34, SWARM);
    return { frame(S, t) { const T = S.T, f = io(seg(t, T.close - 0.12, T.land)), o = seg(t, T.land, T.land + 0.6), R = lerp(1.2, Math.max(S.R * 1.2, S.H * 0.62), S.B) * (1 + out3(o) * 0.8); for (let i = 0; i < 3; i++) { const m = d[i].mesh, g = out3(seg(t, T.light - 0.1 + i * 0.1, T.flow + i * 0.1)); m.position.copy(S.C); m.position.y = lerp(S.C.y, S.base.y + 0.12, f); m.scale.setScalar(R * (1 - i * 0.14)); E.set(lerp(-Math.PI / 2 + (i === 1 ? 1.1 : i === 2 ? -1.1 : 0.25) + S.spin * (i - 1) * 0.1, -Math.PI / 2, f), 0, S.spin * 0.25 * (i % 2 ? -1 : 1) * (1 - f), 'YXZ'); E.y = (i * 1.05 + S.spin * 0.22) * (1 - f); m.quaternion.setFromEuler(E); d[i].set(g, (1 - io(o)) * 0.95); } const q = seg(t, T.flow + 0.02, T.close + 0.06); top.mesh.position.set(S.base.x, S.base.y + S.H * (1.42 - 1.3 * q), S.base.z); E.set(-Math.PI / 2, 0, -S.spin * 0.5); top.mesh.quaternion.setFromEuler(E); top.mesh.scale.setScalar(S.R * 1.15); top.set(out3(seg(t, T.flow - 0.2, T.flow + 0.05)), 1 - seg(t, T.close, T.land)); k.swarm(cube, S, t, { size: 0.05, r: 1.3, spin: 0.8, suck: 1 }); } };
  },
};

C.sky = {
  T: { light: 0.52, flow: 1.0, close: 1.6, land: 2.0 }, dirA: 1, dirB: 1, shake: 0.6, slow: 0.4, soar: 1,
  cam: [[0.3, 32, 4, 1.12, 0.6], [0.8, 52, -14, 1.25, 1.0], [1.35, 74, -22, 1.55, 1.35], [1.75, 92, -16, 1.4, 0.95], [2.0, 102, -4, 1.16, 0.52], [2.5, 116, -2, 0.98, 0.56]],
  move(t, S, A, B) { const T = S.T, up = S.H * 0.95 + 1.6; A.uLift.value = up * io(seg(t, T.light, T.flow + 0.35)); A.uSpin.value = 5 * io(seg(t, T.light, T.flow + 0.4)); const f = seg(t, T.close - 0.06, T.land); B.uLift.value = up * (1 - in2(f)); B.uSc.value = lerp(0.55, 1, out3(seg(t, T.flow, T.close))); const s = (1 - f) * bump(f * 0.5 + 0.5) * S.R * 1.3; B.uShift.value.set(-Math.sin(S.yaw) * s, 0, -Math.cos(S.yaw) * s); },
  build(k) {
    const wind = k.curtain(WIND), wind2 = k.curtain(WIND), cloud = k.disc(CLOUD), fe = k.matter(SHAPES.feather(), 54, SWARM), puff = k.curtain(MIST);
    return { frame(S, t) { const T = S.T, g = io(seg(t, T.grow + 0.05, T.flow + 0.1)), o = seg(t, T.land, T.land + 0.75), top = S.H * 1.6 + 1.6; for (const [w, s, r] of [[wind, 1.8, 1], [wind2, 2.5, 0.72]]) { w.u.uR.value = lerp(0.95, S.R * 1.15, S.B) * r; w.u.uH.value = lerp(2.6, top * 1.15, io(seg(t, T.light, T.flow + 0.2))); w.u.uSpinT.value = -S.spin * s; w.u.uOpen.value = out2(o) * 0.9; w.set(g, (1 - o) * 1.25); } cloud.mesh.position.set(S.base.x, S.base.y + top * 0.98, S.base.z); E.set(-Math.PI / 2, 0, 0); cloud.mesh.quaternion.setFromEuler(E); cloud.mesh.scale.setScalar(S.R * 2.4); cloud.set(io(seg(t, T.light, T.flow + 0.2)) * (1 - seg(t, T.land, T.land + 0.5)), 0.9); k.swarm(fe, S, t, { size: 0.42, r: 1.2, h: 1.7, spin: -1.3, suck: 0 }); puff.u.uR.value = S.R * (0.8 + out3(o) * 2.2); puff.u.uH.value = S.H * 0.42; puff.u.uSpinT.value = S.spin * 0.3; puff.set(o > 0 ? 1 : 0, 1 - o); } };
  },
};

C.electric = {
  T: { grow: 0.2, light: 0.46, flow: 0.88, close: 1.5, land: 1.78, free: 2.35, end: 2.75 }, dirA: 0, dirB: 0, ragA: 1, ragB: 1, shake: 0.6, slow: 0.3,
  cam: [[0.25, 40, 6, 1.02, 0.6], [0.46, 58, 2, 0.98, 0.58], [0.9, 66, 0, 1.12, 0.56], [1.3, 90, -4, 1.12, 0.55], [1.78, 98, -8, 1.06, 0.5], [2.25, 116, -2, 0.95, 0.56]],
  move(t, S, A, B) { const T = S.T, q = Math.floor(seg(t, T.flow, T.close) * 4.99) / 5; A.uLift.value = 0.35 * (seg(t, T.light, T.flow) > 0.4 ? 1 : 0); B.uSc.value = [0.55, 0.78, 0.7, 0.94, 1][Math.round(q * 5) % 5 | 0] ?? 1; if (t > T.close) B.uSc.value = 1; const j = t > T.flow && t < T.close ? 1 : 0, h = Math.floor(t * 12); A.uShift.value.set(Math.sin(h * 12.9) * 0.12 * j, 0, Math.sin(h * 7.7) * 0.12 * j); B.uShift.value.set(Math.sin(h * 5.1) * 0.22 * j * S.size, 0, Math.sin(h * 9.3) * 0.22 * j * S.size); B.uLift.value = S.H * 0.3 * (t < T.land - 0.09 ? 1 : 1 - seg(t, T.land - 0.09, T.land)) * seg(t, T.flow, T.flow + 0.1); },
  build(k) {
    const sky = k.ribbons(4, 18, BOLT), arc = k.ribbons(7, 9, BOLT), hit = k.disc(STRIKE), chip = k.matter(SHAPES.bolt(), 30, SWARM); let last = -1;
    return { frame(S, t) { const T = S.T, beats = [T.light, T.flow + 0.02, T.land]; let a = 0, w = 0; for (let i = 0; i < 3; i++) { const q = t - beats[i]; if (q >= 0 && q < 0.34) { a = Math.max(a, (1 - q / 0.34) ** 1.5); w = i; } } const tick = Math.floor(t * 18); if (tick !== last) { last = tick; const rnd = (q) => { const x = Math.sin(q * 127.1 + tick * 311.7) * 43758.5453; return x - Math.floor(x) - 0.5; }; const top = S.H * 3.2 + 4; for (let c = 0; c < 4; c++) { const main = c === 0, ox = rnd(c + 1) * 3, oz = rnd(c + 5) * 3; let x = main ? 0 : rnd(c + 9) * S.R * 2.4, z = main ? 0 : rnd(c + 13) * S.R * 2.4; for (let i = 0; i < 18; i++) { const q = i / 17, j = (1 - Math.abs(q * 2 - 1)) * 1.7; sky.point(c, i, S.base.x + ox * q + x * (1 - q) + rnd(c * 31 + i) * j, S.base.y + 0.05 + q * top, S.base.z + oz * q + z * (1 - q) + rnd(c * 37 + i + 99) * j, (main ? 1.5 : 0.7) * (w === 2 ? 1.4 : 1)); } } sky.done(); const R = lerp(0.95, S.R * 1.15, S.B), H = lerp(1.8, S.H, S.B); for (let c = 0; c < 7; c++) { const a0 = rnd(c + 40) * TAU, a1 = a0 + rnd(c + 50) * 2.6, y0 = S.base.y + (rnd(c + 60) + 0.5) * H, y1 = S.base.y + (rnd(c + 70) + 0.5) * H; for (let i = 0; i < 9; i++) { const q = i / 8, an = lerp(a0, a1, q), r = R * lerp(1.05, 0.5 + rnd(c + 80) * 0.5, q), j = 0.24 * S.size * (i % 8 ? 1 : 0); arc.point(c, i, S.base.x + Math.cos(an) * r + rnd(i + c * 11) * j, lerp(y0, y1, q) + rnd(i + c * 17 + 3) * j, S.base.z + Math.sin(an) * r + rnd(i + c * 13 + 7) * j); } } arc.done(); }
      sky.u.uW.value = 0.13 * lerp(1, S.size, 0.6); sky.u.uA.value = a; sky.mesh.visible = a > 0.02; const b = seg(t, T.grow, T.light) * (1 - seg(t, T.land + 0.1, T.land + 0.5)); arc.u.uW.value = 0.045 * S.size; arc.u.uA.value = b * 0.95; arc.mesh.visible = b > 0; hit.mesh.position.set(S.base.x, S.base.y + 0.1, S.base.z); E.set(-Math.PI / 2, 0, 0); hit.mesh.quaternion.setFromEuler(E); hit.mesh.scale.setScalar(S.R * 1.9); hit.set(a, 0.75); k.swarm(chip, S, t, { size: 0.075, r: 1.2, spin: 1.6 }); } };
  },
};

C.fairy = {
  T: { light: 0.62, flow: 1.08, close: 1.72, land: 2.04, end: 3 }, dirA: 1, dirB: 2, shake: 0.06, slow: 0.4, soft: 1,
  cam: [[0.3, 28, 10, 1.04, 0.62], [0.85, 54, 8, 1.02, 0.62], [1.45, 84, 6, 1.24, 0.62], [2.04, 106, 0, 1.08, 0.54], [2.5, 118, 0, 0.98, 0.56]],
  move(t, S, A, B) { const T = S.T; A.uSpin.value = 12.6 * io(seg(t, T.grow, T.flow + 0.45)); A.uLift.value = 0.6 * io(seg(t, T.light, T.flow + 0.2)); B.uSpin.value = -3.2 * (1 - out3(seg(t, T.flow, T.land))); B.uSc.value = lerp(0.4, 1, out3(seg(t, T.flow, T.close + 0.1))); B.uLift.value = S.H * 0.22 * (1 - io(seg(t, T.close - 0.1, T.land + 0.05))) * io(seg(t, T.flow, T.flow + 0.3)); },
  build(k) {
    const wing = k.disc(WINGS), silk = k.ribbons(3, 40, SASH), pet = k.matter(SHAPES.petal(), 64, SWARM), bloom = k.matter(SHAPES.petal(), 40, PETAL, (i, n, r) => ({ a: i / n * TAU + r() * 0.1, r: 6.2 + (i % 2) * 1.3, h: 0.11 + r() * 0.05, d: r(), s: 0.12 }));
    return { frame(S, t) { const T = S.T, g = io(seg(t, T.light + 0.05, T.flow + 0.2)), f = io(seg(t, T.land - 0.05, T.land + 0.35)), H = lerp(1.8, S.H, S.B); wing.mesh.position.set(S.C.x, S.C.y + H * 0.12, S.C.z); V.set(S.cam.position.x - S.C.x, 0, S.cam.position.z - S.C.z).normalize(); wing.mesh.position.addScaledVector(V, -lerp(0.45, S.R * 0.85, S.B)); wing.mesh.quaternion.copy(S.cam.quaternion); const flap = (1 - 0.16 * Math.sin(t * 11)) * (1 - f * 0.94); wing.mesh.scale.set(lerp(1.5, Math.max(S.H, S.R) * 1.15, S.B) * flap, lerp(1.5, Math.max(S.H, S.R) * 1.15, S.B) * (1 - f * 0.3), 1); wing.set(g, 0.95 * (1 - f)); const n = silk.pts, R = lerp(0.8, S.R * 1.05, S.B); for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) { const q = i / (n - 1), a = c / 3 * TAU + q * 5.6 - S.spin * 0.85, r = R * (1.05 + 0.22 * Math.sin(q * 6 + t * 3 + c)); silk.point(c, i, S.base.x + Math.cos(a) * r, S.base.y + 0.15 + q * H * 1.1 + Math.sin(q * 9 + t * 4 + c * 2) * 0.08, S.base.z + Math.sin(a) * r, 0.35 + Math.sin(q * Math.PI) * 0.8); } silk.done(); silk.u.uW.value = 0.075 * S.size; silk.u.uHead.value = io(seg(t, T.grow, T.flow)) * 1.04; silk.u.uTail.value = seg(t, T.close, T.land + 0.35) * 1.04; silk.mesh.visible = t > T.grow && t < T.land + 0.35; k.swarm(pet, S, t, { size: 0.15, r: 1.2, spin: -0.9, suck: 0, out: 1 }); bloom.u.uR.value = S.R * 0.62; bloom.u.uH.value = S.H; bloom.u.uScale.value = S.H * 0.5; bloom.u.uIn.value = out3(seg(t, T.land - 0.05, T.land + 0.25)); bloom.u.uOpen.value = io(seg(t, T.land, T.land + 0.5)) * 0.8; bloom.u.uOut.value = seg(t, T.free, T.end); bloom.mesh.visible = t > T.land - 0.05 && t < T.end; } };
  },
};

C.poison = {
  T: { flow: 1.04, close: 1.72, land: 2.02 }, dirA: -1, dirB: 1, ragA: 0.4, ragB: 0.4, shake: 0.3, slow: 0.3,
  cam: [[0.3, 32, 12, 1.05, 0.6], [0.85, 60, 8, 1.06, 0.6], [1.45, 88, 2, 1.22, 0.58], [2.02, 108, -4, 1.08, 0.5], [2.5, 118, -1, 0.96, 0.56]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = 0.55 * io(seg(t, T.light, T.flow)); A.uWob.value = 0.07 * seg(t, T.light, T.flow); A.uSqueeze.value = 0.5 * in2(seg(t, T.flow, T.close)); B.uWob.value = 0.13 * S.size * (1 - io(seg(t, T.flow + 0.1, T.land))); const w = seg(t, T.flow, T.land); B.uSc.value = lerp(0.42, 1, io(w)) + 0.07 * Math.sin(t * 17) * (1 - w) * w * 3; B.uLift.value = S.H * 0.16 * (1 - in2(seg(t, T.land - 0.12, T.land))) * io(seg(t, T.flow, T.flow + 0.3)); },
  build(k) {
    const bub = k.curtain(BUBBLE), fog = k.curtain(MIST), ball = k.matter(SHAPES.ball(), 40, SWARM), drip = k.matter(SHAPES.jet(), 18, SPIKE, (i, n, r) => ({ a: i / n * TAU + r() * 0.2, r: 1.0 + r() * 0.12, h: 0.35 + r() * 0.5, d: r() * 0.3, s: 0.8 + r() * 0.6 }));
    return { frame(S, t) { const T = S.T, g = back(seg(t, T.grow + 0.05, T.flow)), o = seg(t, T.land, T.land + 0.2), c = seg(t, T.land, T.land + 0.55); bub.u.uR.value = lerp(1.2, S.R * 1.24, S.B) * Math.max(0.05, g); bub.u.uH.value = lerp(2.7, S.H * 1.4, S.B) * Math.max(0.05, g); bub.u.uWob2.value = 1.6 + bump(seg(t, T.close, T.land)) * 3; bub.u.uOpen.value = out2(o) * 0.35; bub.set(t > T.grow + 0.05 ? 1 : 0, (1 - o) * Math.min(1, g * 2)); fog.u.uR.value = lerp(1.2, S.R * 1.4, S.B) * (1 + out3(c) * 0.9); fog.u.uH.value = 0.5 + S.H * 0.3; fog.u.uSpinT.value = -t * 0.6; fog.set(io(seg(t, T.grow, T.flow)), 1 - seg(t, T.land + 0.1, T.land + 0.8)); k.swarm(ball, S, t, { size: 0.1, r: 1.3, spin: 0.25, suck: 0 }); drip.u.uR.value = S.R * (1.1 + out3(c) * 0.6); drip.u.uH.value = S.H * 0.45 * Math.sin(Math.min(1, c) * Math.PI) ** 0.8; drip.u.uIn.value = c > 0 ? 1 : 0; drip.u.uLean.value = -0.9; drip.u.uScale.value = 0.11 * S.size; drip.mesh.visible = c > 0 && c < 1; } };
  },
};

C.dark = {
  T: { light: 0.56, flow: 1.0, close: 1.74, land: 2.0 }, dirA: 0, dirB: 0, ragB: 0.5, dirC: -1, shake: 0.35, slow: 0.35, sink: 1,
  cam: [[0.3, 36, 12, 1.06, 0.55], [0.85, 62, 16, 1.14, 0.4], [1.4, 84, 4, 1.26, 0.5], [2.0, 102, -6, 1.08, 0.52], [2.5, 114, -2, 0.96, 0.56]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = -2.1 * in2(seg(t, T.light + 0.14, T.flow + 0.22)); A.uFloor.value = B.uFloor.value = S.base.y - 0.02; A.uGlow.value = 0.8; B.uLift.value = -S.H * 1.05 * (1 - out3(seg(t, T.flow + 0.16, T.land - 0.02))); B.uIn.value = t > T.flow ? 2 : 0; A.uOut.value = t > T.flow + 0.24 ? 2 : -1; B.uGlow.value = 0.75; },
  build(k) {
    const sun = k.disc(ECLIPSE), smoke = k.curtain(SMOKE), moon = k.matter(SHAPES.crescent(), 18, SWARM), claw = k.matter(SHAPES.thorn(), 15, SPIKE, (i, n, r) => ({ a: i / n * TAU + r() * 0.2, r: 1.05 + (i % 2) * 0.2, h: 0.5 + r() * 0.4 + (i % 2) * 0.15, d: r() * 0.8, s: 0.9 + r() * 0.5 }));
    return { frame(S, t) { const T = S.T, g = io(seg(t, T.grow + 0.1, T.flow + 0.1)), o = seg(t, T.land, T.land + 0.6); V.set(S.C.x - S.cam.position.x, 0, S.C.z - S.cam.position.z).normalize(); const s = lerp(1.6, Math.max(S.H, S.R) * 1.35, io(seg(t, T.light, T.flow + 0.3))); sun.mesh.position.set(S.base.x, S.base.y + S.H * lerp(0.3, 0.72, g), S.base.z).addScaledVector(V, S.R * 1.6); sun.mesh.quaternion.copy(S.cam.quaternion); sun.mesh.scale.setScalar(s); sun.set(g, 1 - seg(t, T.land + 0.25, T.end - 0.1)); smoke.u.uR.value = lerp(1.1, S.R * 1.35, S.B) * (1 + out3(o) * 0.8); smoke.u.uH.value = lerp(1.1, S.H * 0.62, S.B); smoke.u.uSpinT.value = S.spin * 0.5; smoke.u.uOpen.value = out2(o) * 0.4; smoke.set(io(seg(t, T.grow, T.flow)), 0.95 * (1 - o)); k.swarm(moon, S, t, { size: 0.13, r: 1.4, spin: 0.6, suck: 1 }); claw.u.uR.value = lerp(1.1, S.R * 1.12, S.B); claw.u.uH.value = lerp(1.2, S.H * 0.7, S.B) * (1 - in2(seg(t, T.land - 0.1, T.land + 0.35))); claw.u.uIn.value = seg(t, T.light, T.close); claw.u.uLean.value = 0.15; claw.u.uBend.value = 0.32 / Math.max(1, S.H * 0.5); claw.u.uScale.value = 0.1 * S.size; claw.mesh.visible = t > T.light && t < T.land + 0.35; } };
  },
};

C.light = {
  T: { light: 0.6, flow: 1.06, close: 1.72, land: 2.02, end: 3 }, dirA: 1, dirB: 2, shake: 0.22, slow: 0.35, soft: 0.5,
  cam: [[0.3, 32, 8, 1.06, 0.6], [0.85, 60, 0, 1.08, 0.6], [1.45, 86, -5, 1.26, 0.6], [2.02, 104, -6, 1.1, 0.52], [2.5, 116, -2, 0.98, 0.56]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = 0.65 * io(seg(t, T.light - 0.05, T.flow + 0.1)); A.uSqueeze.value = 0.65 * in2(seg(t, T.flow, T.close)); A.uHeat.value = 0.25; B.uHeat.value = 0.3 * (1 - seg(t, T.close, T.land)); B.uSc.value = lerp(0.72, 1, out3(seg(t, T.flow, T.close))); B.uLift.value = S.H * 0.24 * (1 - io(seg(t, T.close, T.land))) * io(seg(t, T.flow, T.flow + 0.3)); },
  build(k) {
    const sun = k.disc(SUN), beams = k.curtain(SHAFTS), glass = k.matter(SHAPES.shard(), 30, SWARM), halo = k.disc(FLASHRING);
    return { frame(S, t) { const T = S.T, g = io(seg(t, T.grow + 0.1, T.flow + 0.15)), o = seg(t, T.land, T.land + 0.55); V.set(S.C.x - S.cam.position.x, 0, S.C.z - S.cam.position.z).normalize(); const f = io(seg(t, T.close + 0.05, T.land + 0.12)), s = lerp(lerp(1.9, Math.max(S.H, S.R) * 2.0, S.B), S.R * 0.4, f); sun.mesh.position.set(S.C.x, lerp(S.base.y - 0.5, S.C.y + S.H * 0.08, g), S.C.z).addScaledVector(V, lerp(1.4, S.R * 1.5, S.B) * (1 - f)); sun.mesh.quaternion.copy(S.cam.quaternion); sun.mesh.scale.setScalar(s); sun.set(g, 0.95 * (1 - seg(t, T.land - 0.05, T.land + 0.14))); beams.u.uR.value = lerp(0.9, S.R * 1.15, S.B); beams.u.uH.value = S.H * 2.1; beams.u.uSpinT.value = S.spin * 0.2; beams.u.uOpen.value = out2(o) * 0.7; beams.set(io(seg(t, T.light, T.flow + 0.3)) * 1.25, 1 - o); k.swarm(glass, S, t, { size: 0.09, r: 1.35, spin: 0.5, suck: 1 }); halo.mesh.position.copy(S.C); halo.mesh.quaternion.copy(S.cam.quaternion); halo.mesh.scale.setScalar(S.R * 3); const h = seg(t, T.land - 0.02, T.land + 0.6); halo.set(h > 0 && h < 1 ? out2(h) : 0, 0.8); } };
  },
};

C.first = {
  T: { grow: 0.3, light: 0.72, flow: 1.24, close: 1.98, land: 2.3, free: 2.86, end: 3.35 }, dirA: 0, dirB: 2, ragA: 1, ragB: 0.45, dirC: 2, shake: 0.7, slow: 0.3,
  cam: [[0.3, 18, 8, 1.12, 0.62], [0.95, 38, 26, 1.42, 0.5], [1.55, 70, 17, 1.62, 0.52], [2.05, 92, -4, 1.4, 0.52], [2.32, 104, -10, 1.16, 0.5], [2.86, 120, -3, 0.98, 0.56]],
  move(t, S, A, B) { const T = S.T; A.uLift.value = 0.95 * io(seg(t, T.light - 0.1, T.flow)); A.uSpin.value = 3.6 * io(seg(t, T.light, T.flow + 0.5)); A.uHeat.value = 0.2 * seg(t, T.light, T.flow); B.uSpin.value = -1.2 * (1 - out3(seg(t, T.flow, T.land))); B.uSc.value = lerp(0.35, 1, out3(seg(t, T.flow, T.close + 0.05))); B.uLift.value = S.H * 0.2 * (1 - in2(seg(t, T.land - 0.16, T.land))) * io(seg(t, T.flow, T.flow + 0.3)); },
  build(k) {
    const wheel = k.disc(WHEEL), beams = k.curtain(SHAFTS), thread = k.ribbons(12, 26, SASH), glass = k.matter(SHAPES.shard(), 84, SWARM), halo = k.disc(FLASHRING), dais = k.matter(SHAPES.crystal(), 12, SPIKE, (i) => ({ a: (i + 0.5) / 12 * TAU, r: 1.5, h: 0.34 + (i % 2) * 0.14, d: i / 12, s: 0.8 }));
    return { frame(S, t) {
      const T = S.T, lit = seg(t, T.grow, T.flow + 0.12), one = io(seg(t, T.close - 0.34, T.land - 0.06)), o = seg(t, T.land, T.land + 0.6); V.set(S.C.x - S.cam.position.x, 0, S.C.z - S.cam.position.z).normalize(); const big = lerp(1.95, Math.max(S.H * 0.95, S.R * 1.55), S.B) * lerp(1, 0.34, io(seg(t, T.land - 0.14, T.land + 0.08)));
      wheel.mesh.position.copy(S.C).addScaledVector(V, lerp(0.7, S.R * 1.15, S.B) * (1 - 0.6 * o)); wheel.mesh.quaternion.copy(S.cam.quaternion); Q.setFromAxisAngle(ZED, -5.2 * io(seg(t, T.flow, T.land)) - 0.2 * t); wheel.mesh.quaternion.multiply(Q); wheel.mesh.scale.setScalar(big / 0.78); wheel.u.uM.value = one; wheel.set(Math.max(0.01, lit), (0.85 - 0.4 * seg(t, T.flow, T.close)) * out2(seg(t, T.grow, T.grow + 0.2)) * (1 - seg(t, T.land, T.land + 0.16)));
      beams.u.uR.value = lerp(1.5, S.R * 1.45, S.B); beams.u.uH.value = S.H * 2.3; beams.u.uSpinT.value = S.spin * 0.12; beams.u.uOpen.value = out2(o) * 0.9; beams.set(io(seg(t, T.light, T.flow + 0.3)) * 1.2, 0.34 * (1 - o));
      const n = thread.pts, R = lerp(1.7, S.R * 1.6, S.B), H = lerp(1.9, S.H, S.B), pull = io(seg(t, T.close - 0.25, T.land)); for (let c = 0; c < 12; c++) for (let i = 0; i < n; i++) { const q = i / (n - 1), a = c / 12 * TAU + q * 2.6 + S.spin * 0.16, r = R * (1 - q) ** 0.8 * (1 - 0.85 * pull) + 0.05; thread.point(c, i, S.base.x + Math.cos(a) * r, lerp(S.base.y + 0.12 + Math.sin(q * Math.PI) * H * (0.5 + 0.35 * (c % 3)) , S.C.y, q * q), S.base.z + Math.sin(a) * r, 0.25 + 0.9 * Math.sin(q * Math.PI)); } thread.done(); thread.u.uW.value = 0.034 * Math.sqrt(S.size); thread.u.uHead.value = io(seg(t, T.light - 0.2, T.flow + 0.15)) * 1.04; thread.u.uTail.value = io(seg(t, T.flow, T.flow + 0.42)) * 1.04; thread.mesh.visible = t > T.light - 0.2 && t < T.flow + 0.42;
      k.swarm(glass, S, t, { size: 0.075, r: 1.45, spin: 0.6, suck: 1 }); dais.u.uR.value = lerp(1.25, S.R * 1.05, S.B); dais.u.uH.value = S.H * 0.62; dais.u.uIn.value = seg(t, T.grow, T.flow + 0.1); dais.u.uOut.value = seg(t, T.land, T.land + 0.8) * 1.12; dais.u.uLean.value = -0.35; dais.u.uScale.value = 0.13 * S.size; dais.u.uClear.value = 0.72; dais.u.uGlowIn.value = S.glow * 0.4; dais.mesh.visible = t > T.grow && t < T.land + 0.8;
      halo.mesh.position.copy(S.C); halo.mesh.quaternion.copy(S.cam.quaternion); halo.mesh.scale.setScalar(S.R * 3.4); const h = seg(t, T.land - 0.02, T.land + 0.62); halo.set(h > 0 && h < 1 ? out2(h) : 0, 0.9);
    } };
  },
};

// What lies over the awakening of a legendary. q = how far it has come: rise 0..1 pillar and sky crown, held 0..1 halo behind the body, gone 0..1 all leaves
const MOTE = { fire: 'chip', water: 'drop', ice: 'shard', earth: 'rock', leaf: 'leaf', magic: 'rune', sky: 'feather', electric: 'bolt', fairy: 'petal', poison: 'ball', dark: 'crescent', light: 'shard', first: 'shard' }, MSIZE = { leaf: 0.22, feather: 0.4, petal: 0.16, rock: 0.09, crescent: 0.12, ball: 0.1, bolt: 0.08, drop: 0.055, shard: 0.09 };
export const POINTS = { fire: 18, water: 20, ice: 24, earth: 16, leaf: 20, magic: 16, sky: 22, electric: 16, fairy: 16, poison: 18, dark: 16, light: 28, first: 24 };
const GRAND = {
  build(k, cls) {
    const pillar = k.curtain(PILLAR), sky = k.disc(HALO, POINTS[cls] || 18), sky2 = k.disc(FLASHRING), halo = k.disc(HALO, POINTS[cls] || 18), w1 = k.disc(FLASHRING), w2 = k.disc(FLASHRING), mote = k.matter(SHAPES[MOTE[cls] || 'shard'](), 70, SWARM);
    return { frame(S, t, q) {
      const R = S.R, top = Math.max(7.5, S.H * 2.1 + 2.5), up = q.rise, off = 1 - q.gone, thin = lerp(1, 0.55, q.land || 0); pillar.u.uR.value = R * 1.18 * thin * (1 + 0.5 * q.gone); pillar.u.uH.value = top * 1.9; pillar.u.uSpinT.value = S.spin * 0.35; pillar.set(io(up) * 1.12, off);
      sky.mesh.position.set(S.base.x, S.base.y + top, S.base.z); E.set(-Math.PI / 2, 0, S.spin * 0.12, 'YXZ'); sky.mesh.quaternion.setFromEuler(E); const o = out3(seg(up, 0.34, 0.86)); sky.mesh.scale.setScalar(Math.max(0.01, R * 3.6 * o * (1 + 0.5 * q.gone))); sky.set(o > 0 ? Math.max(0.02, seg(up, 0.4, 0.95)) : 0, off); sky2.mesh.position.copy(sky.mesh.position); sky2.mesh.quaternion.copy(sky.mesh.quaternion); sky2.mesh.scale.setScalar(R * 7); const f = seg(up, 0.36, 0.9); sky2.set(f > 0 && f < 1 ? out2(f) : 0, 0.8);
      V.set(S.C.x - S.cam.position.x, 0, S.C.z - S.cam.position.z).normalize(); halo.mesh.position.set(S.C.x, S.C.y + S.H * 0.1, S.C.z).addScaledVector(V, R * 1.05); halo.mesh.quaternion.copy(S.cam.quaternion); halo.mesh.quaternion.multiply(Q.setFromAxisAngle(ZED, 0.5 * (1 - out3(q.held)) + t * 0.05)); halo.mesh.scale.setScalar(Math.max(S.H * 0.95, R * 1.35) * lerp(0.4, 1, back(q.held)) * (1 + 0.15 * q.gone)); halo.set(q.held > 0 ? Math.max(0.02, q.held) * 1.02 : 0, off * Math.min(1, q.held * 2));
      for (const [w, d, s] of [[w1, 0.1, 3.4], [w2, 0.24, 4.6]]) { const h = seg(q.wave, d, d + 0.6); w.mesh.position.set(S.base.x, S.base.y + 0.3, S.base.z); w.mesh.rotation.set(-Math.PI / 2, 0, 0); w.mesh.scale.setScalar(R * s); w.set(h > 0 && h < 1 ? out2(h) : 0, 0.8); }
      const u = mote.u; u.uIn.value = 1; u.uOut.value = 0; u.uSuck.value = 0; u.uR.value = R * 1.15; u.uH.value = top * 0.95; u.uSpinT.value = S.spin * 0.4; u.uScale.value = (MSIZE[MOTE[cls]] || 0.06) * Math.sqrt(Math.max(1, S.size)) * io(up) * off; u.uGlowIn.value = S.glow; mote.mesh.visible = up > 0.02 && off > 0.02;
    } };
  },
};

export const STAGINGS = C;
export function buildKit(name, rig) { const [cls, grand] = name.split(':'), k = new Kit(rig), d = grand ? GRAND.build(k, cls) : (C[cls] || C.fire).build(k); k.frame = d.frame; return k; }
