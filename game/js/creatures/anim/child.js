// Young bodies out of a grown one, for as long as the artists have no model of their own for stage 1 or 2 (<id>_s1.glb, <id>_s2.glb always win).
// The skin is really built anew, bone by bone, once per model: so feet, wings, looks and all motion fit without any special case. Stage 1 = a child: big head, big eyes, short nose, small horns, short thick legs, short neck,
// tail and wings, round belly. Stage 2 = half grown: a little big in the head, legs too long and too thin, horns, wings and tail not finished.
import * as THREE from 'three';
import { RigDef } from './rig.js';

const YOUNG = {
  1: { head: 1.36, eye: 1.3, nose: 0.5, horn: 0.5, ear: 1.04, neck: 0.64, leg: 0.7, legW: 1.16, foot: 1.2, arm: 0.76, wing: 0.6, fin: 0.74, tail: 0.68, tailW: 0.92, soft: 0.72, wave: 0.7, coilW: 1.18, belly: [1.12, 1.07, 0.88], fish: 0.82 },
  2: { head: 1.13, eye: 1.1, nose: 0.82, horn: 0.76, ear: 1.05, neck: 0.95, leg: 1.07, legW: 0.92, foot: 1.12, arm: 1.05, wing: 0.82, fin: 0.9, tail: 0.88, tailW: 0.9, soft: 0.88, wave: 0.88, coilW: 0.98, belly: [0.93, 0.96, 0.96], fish: 0.94 },
};
const v = new THREE.Vector3(), o = new THREE.Vector3(), t = new THREE.Vector3(), HORN = /horn|antler|crest|crown|spike|tusk/i;
const HORNED = /dragon|wyrm|wyvern|goat|saola|stag\b|beetle|ibex|\bram\b|oryx|rhino|wildebeest|unicorn|qilin|narwhal|mammoth|elephant|yak|walrus|warthog|chimera|seraph|titan|colossus/i;
const TUSKS = /mammoth|elephant|walrus|warthog/i;
const line = (u, along, across) => { const k = along - across; return [across + k * u.x * u.x, k * u.x * u.y, k * u.x * u.z, k * u.x * u.y, across + k * u.y * u.y, k * u.y * u.z, k * u.x * u.z, k * u.y * u.z, across + k * u.z * u.z]; }; // longer or shorter along a bone, thicker or thinner around it
const even = (k) => [k, 0, 0, 0, k, 0, 0, 0, k], box = (b) => [b[0], 0, 0, 0, b[1], 0, 0, 0, b[2]];
const turn = (m, a, out) => out.set(m[0] * a.x + m[1] * a.y + m[2] * a.z, m[3] * a.x + m[4] * a.y + m[5] * a.z, m[6] * a.x + m[7] * a.y + m[8] * a.z);

/** tpl: { scene, meshes, lid } of the grown model, rec: its line in models.json, stage 1 or 2. Returns { tpl, rec } of the young one; textures are shared with the grown one. */
export function childOf(tpl, rec, stage, R = new RigDef(tpl.scene, rec), animal = '') {
  const Y = YOUNG[stage] || YOUNG[2], n = R.n, S = new Array(n).fill(null), inHead = new Uint8Array(n), kind = new Array(n).fill(''), mid = R.head;
  for (let i = 0; i < n; i++) inHead[i] = i === mid || (R.parent[i] >= 0 && inHead[R.parent[i]]) ? 1 : 0;
  const along = (L, k, w, last) => { for (let i = 0; i < L.length; i++) { const b = L[i], a = R.p[b], e = i < L.length - 1 ? R.p[L[i + 1]] : last; if (!e || a.distanceTo(e) < 1e-4) { S[b] = even(w); continue; } S[b] = line(v.subVectors(e, a).normalize(), k, w); } };
  // the trunk
  for (const b of [R.hips, R.spine, R.chest, R.core]) if (b >= 0) S[b] = box(Y.belly); for (const b of R.fish) S[b] = box([Y.belly[0], Y.belly[1], Y.fish]); if (R.snake.length > 6) along(R.snake, Y.wave, Y.coilW, mid >= 0 ? R.p[mid] : null); along(R.neck, Y.neck, stage === 1 ? 1.04 : 0.94, mid >= 0 ? R.p[mid] : null); along(R.tail, Y.tail, Y.tailW, null); along(R.trunk, stage === 1 ? 0.5 : 0.8, 0.95, null);
  // legs, wings and all that hangs on it
  for (const c of R.chains) {
    kind[c.b[0]] = c.kind; const tip = c.tip.clone(); if (c.kind === 'leg') { along(c.b, Y.leg, Y.legW, tip); const f = c.b[c.b.length - 1], low = Math.abs(tip.y - R.p[f].y) < 0.6 * tip.distanceTo(R.p[f]); if (low || c.b.length > 2) S[f] = even(Y.foot * (stage === 1 ? 0.86 : 1)); }
    else if (c.kind === 'arm') along(c.b, Y.arm, stage === 1 ? 1.08 : 0.95, tip); else if (c.kind === 'wing') for (const b of c.b) S[b] = even(Y.wing); else if (c.kind === 'fin' || c.kind === 'flipper') for (const b of c.b) S[b] = even(Y.fin); else if (c.kind === 'tentacle') along(c.b, Y.soft, 1, tip);
    else if (inHead[c.b[0]]) for (const b of c.b) S[b] = even(HORN.test(c.name) ? Y.horn : Y.ear); else for (const b of c.b) S[b] = even(Y.soft);
  }
  for (let i = 0; i < n; i++) if (!S[i]) S[i] = R.isProp[i] ? even(1) : R.parent[i] >= 0 && !inHead[i] ? S[R.parent[i]] : even(1); if (mid >= 0) for (let i = 0; i < n; i++) if (inHead[i]) S[i] = S[i].map((x) => x * Y.head);

  // the face: eyes grow, everything in front of them gets shorter, what stands out far from the skull (horns, antlers, crests of the head itself) is not grown yet
  const eyes = [], H = rec.H || R.hScale; for (const m of tpl.meshes) if (m.material.userData.eye) { const L = [[], []], map = m.skeleton.bones.map((b) => R.index[b.name]), g = m.geometry.attributes; let one = true; for (let i = 0; i < g.position.count; i++) { const j = strongest(g, i); v.fromBufferAttribute(g.position, i).applyMatrix4(m.skeleton.boneInverses[j]).add(R.p[map[j]]); if (Math.abs(v.x) > 1e-3 * H) L[v.x < 0 ? 0 : 1].push(v.clone()); } one = !L[0].length || !L[1].length; if (one) { L[0].push(...L[1]); L[1].length = 0; } for (const q of L) if (q.length > 3) { const c = new THREE.Vector3(); for (const a of q) c.add(a); c.divideScalar(q.length); let r = 0; for (const a of q) r = Math.max(r, a.distanceTo(c)); if (r < 0.8 * H) eyes.push({ c, r: Math.min(r, 0.17 * H) }); } }
  const E = eyes.length ? eyes.reduce((s, e) => s.add(e.c), new THREE.Vector3()).divideScalar(eyes.length) : rec.head && mid >= 0 ? new THREE.Vector3(...rec.head).multiplyScalar(2).sub(R.p[mid]) : null, /* far models have no eyes of their own: about there */ base = mid >= 0 ? R.p[mid] : null, skull = base && E ? new THREE.Vector3().addVectors(base, E).multiplyScalar(0.5) : null, horned = HORNED.test(animal), tusks = TUSKS.test(animal), D = (horned ? 0.38 : 0.62) * H, soft = horned ? 0.14 : 0.4, short = horned ? (stage === 1 ? 0.2 : 0.52) : (stage === 1 ? 0.92 : 1.08) / Y.head; // horns are knobs first, then half as long as those of a grown one; ears stay large
  const face = (p, w) => { // p: a point of the head as built; w: how much it belongs to the head
    if (!skull || !(w > 0)) return p; o.copy(p); const d = t.subVectors(p, skull).length(); if (d > D && short < 1) { const s = d - D, c = soft * D, up = Math.max(t.y, -t.z, Math.abs(t.x)) / d, u = Math.max(Math.min(1, Math.max(0, (up - 0.35) / 0.4)), tusks ? Math.min(1, Math.max(0, (Math.abs(p.x) / H - 0.1) / 0.14)) : 0), k = 1 - (1 - short) * u * u * (3 - 2 * u); p.copy(skull).addScaledVector(t, (D + s * k + (1 - k) * c * (1 - Math.exp(-s / c))) / d); }
    const z = p.z - E.z, z0 = 0.06 * H; if (z > z0) { const s = z - z0, c = 0.08 * H; p.z = E.z + z0 + s * Y.nose + (1 - Y.nose) * c * (1 - Math.exp(-s / c)); }
    for (const e of eyes) { t.subVectors(p, e.c); const q = t.length() / (e.r * 1.8); if (q < 1) { const f = 1 - q * q * (3 - 2 * q); p.addScaledVector(t, (Y.eye - 1) * f); } } if (w < 1) p.lerp(o, 1 - w); return p;
  };

  // new places of the bones
  const from = R.p.map((p, i) => (inHead[i] && i !== mid ? face(p.clone(), 1) : p.clone())), to = R.p.map(() => new THREE.Vector3()), place = () => { for (let i = 0; i < n; i++) { const q = R.parent[i]; if (q < 0) to[i].copy(from[i]); else turn(S[q], v.subVectors(from[i], from[q]), to[i]).add(to[q]); } }; place();
  if (R.legs.length > 2) { // front and hind legs shrink by different amounts, so that all of them still reach the same ground (apes and sloths have very different ones)
    const L = R.legs.map((c) => { const f = c.b[c.b.length - 1], foot = Math.max(0, R.p[f].y - c.low), all = R.p[c.b[0]].y - c.low; return { c, all, foot: c.b.length > 1 ? foot : 0, k: S[f][4], y: to[c.b[0]].y }; }).filter((q) => q.all > 1e-3), G = L.reduce((s, q) => s + q.y - (Y.leg * (q.all - q.foot) + q.k * q.foot), 0) / Math.max(1, L.length);
    for (const q of L) { const len = q.all - q.foot; if (len < 0.15 * q.all) continue; const k = Math.max(0.4 * Y.leg, Math.min(1.7 * Y.leg, (q.y - G - q.k * q.foot) / len)), b = q.c.b, keep = S[b[b.length - 1]]; along(b, k, Y.legW, q.c.tip); if (b.length > 1) S[b[b.length - 1]] = keep; } place();
  }
  const scene = new THREE.Group(), map = new Map(); scene.userData = { ...tpl.scene.userData }; delete scene.userData.orbits; const twin = (b) => { const k = new THREE.Bone(), i = R.index[b.name], q = R.parent[i] ?? -1; k.name = b.name; k.userData = b.userData; if (i !== undefined) k.position.copy(to[i]).sub(q >= 0 ? to[q] : new THREE.Vector3()); else k.position.copy(b.position); map.set(b, k); for (const c of b.children) if (c.isBone) k.add(twin(c)); return k; };
  const tops = []; tpl.scene.traverse((b) => { if (b.isBone && !b.parent?.isBone) tops.push(b); else if (!b.isBone && !b.isMesh && b.userData?.wonder) scene.userData.wonder = b.userData.wonder; }); for (const b of tops) scene.add(twin(b)); const sks = new Map(), meshes = [], one = new THREE.Vector3(); 
  // the skin follows its bones
  let low0 = 1e9, low1 = 1e9; const paw = new Uint8Array(n), legs = R.legs.length > 0; for (const c of R.legs) for (const b of c.b) paw[b] = 1; const skins = tpl.meshes.map((m) => {
    const a = m.geometry.attributes, N = a.position.count, P = new Float32Array(N * 3), idx = m.skeleton.bones.map((b) => R.index[b.name]), inv = m.skeleton.boneInverses.map((q) => q.elements), J = plain(a.skinIndex), W = plain(a.skinWeight), X = plain(a.position);
    for (let i = 0; i < N; i++) {
      const i3 = i * 3, i4 = i * 4; let k = 0, sum = 0, hw = 0; for (let c = 0; c < 4; c++) { const w = W[i4 + c]; if (w > W[i4 + k]) k = c; sum += w; if (w > 0 && inHead[idx[J[i4 + c]]]) hw += w; } sum ||= 1; const e = inv[J[i4 + k]], b0 = idx[J[i4 + k]], p0 = R.p[b0], x0 = X[i3], y0 = X[i3 + 1], z0 = X[i3 + 2];
      one.set(e[0] * x0 + e[4] * y0 + e[8] * z0 + e[12] + p0.x, e[1] * x0 + e[5] * y0 + e[9] * z0 + e[13] + p0.y, e[2] * x0 + e[6] * y0 + e[10] * z0 + e[14] + p0.z); const was = one.y; if (hw > 0) face(one, hw / sum); let x = 0, y = 0, z = 0;
      for (let c = 0; c < 4; c++) { const w = W[i4 + c]; if (!(w > 0)) continue; const b = idx[J[i4 + c]], s = S[b], f = from[b], q = to[b], dx = one.x - f.x, dy = one.y - f.y, dz = one.z - f.z; x += w * (s[0] * dx + s[1] * dy + s[2] * dz + q.x); y += w * (s[3] * dx + s[4] * dy + s[5] * dz + q.y); z += w * (s[6] * dx + s[7] * dy + s[8] * dz + q.z); }
      P[i3] = x / sum; P[i3 + 1] = y / sum; P[i3 + 2] = z / sum; if (legs ? paw[b0] : !R.isProp[b0]) { if (was < low0) low0 = was; if (P[i3 + 1] < low1) low1 = P[i3 + 1]; }
    } return { P, idx };
  });
  const down = low1 < 1e8 ? low0 - low1 : 0; for (const p of to) p.y += down; for (const b of tops) { const i = R.index[b.name]; if (i !== undefined) map.get(b).position.y += down; } // shorter legs: the whole body comes down until the feet touch again
  tpl.meshes.forEach((m, mi) => {
    const g = m.geometry, a = g.attributes, { P, idx } = skins[mi], G = new THREE.BufferGeometry(); for (let i = 1; i < P.length; i += 3) P[i] += down;
    G.setAttribute('position', new THREE.BufferAttribute(P, 3)); for (const k in a) if (k !== 'position') G.setAttribute(k, share(a[k])); if (g.index) G.setIndex(new THREE.BufferAttribute(g.index.array, 1)); G.userData = g.userData; for (const q of g.groups) G.addGroup(q.start, q.count, q.materialIndex);
    let sk = sks.get(m.skeleton); if (!sk) { sk = new THREE.Skeleton(m.skeleton.bones.map((b) => map.get(b)), idx.map((i) => new THREE.Matrix4().makeTranslation(-to[i].x, -to[i].y, -to[i].z))); sks.set(m.skeleton, sk); }
    const k = new THREE.SkinnedMesh(G, m.material); k.name = m.name; k.userData = m.userData; k.bindMode = m.bindMode; k.bind(sk, new THREE.Matrix4()); scene.add(k); meshes.push(k);
  });
  scene.updateMatrixWorld(true); const line2 = { ...rec }; if (rec.head && mid >= 0) { face(one.set(...rec.head), 1); turn(S[mid], v.subVectors(one, from[mid]), t).add(to[mid]); line2.head = [t.x, t.y, t.z]; } if (rec.H) line2.H = rec.H * Y.head; if (rec.lift) line2.lift = rec.lift * (stage === 1 ? 0.8 : 0.95);
  return { tpl: { scene, meshes, lid: tpl.lid }, rec: line2 };
}
/** The numbers of an attribute as a simple list. */
function plain(a) { const n = a.count, s = a.itemSize, O = new Float32Array(n * s); for (let i = 0; i < n; i++) for (let c = 0; c < s; c++) O[i * s + c] = a.getComponent(i, c); return O; }
function strongest(a, i) { let k = 0; for (let c = 1; c < 4; c++) if (a.skinWeight.getComponent(i, c) > a.skinWeight.getComponent(i, k)) k = c; return a.skinIndex.getComponent(i, k); }
/** Same numbers in memory, but a buffer of its own on the graphics card, so each body can be thrown away alone. */
function share(a) { if (!a.isInterleavedBufferAttribute) return new THREE.BufferAttribute(a.array, a.itemSize, a.normalized); const b = a.data; return new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(b.array, b.stride), a.itemSize, a.offset, a.normalized); }
