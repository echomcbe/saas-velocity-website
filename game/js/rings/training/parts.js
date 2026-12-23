// The things that stand in a training yard. Everything is one mesh with few triangles and colours in its corners, so a drill costs a handful of draws.
// Kit   makes meshes and throws all of them away again (dispose).      build([[geometry, colour, x, y, z, rx, ry, rz, sx, sy, sz], ...]) joins simple shapes into one geometry
// Mark  a thing that real attacks can hit: combat sees a fighter (role 'mark') that never strikes, never falls and never starts a fight. onHurt(o, from) tells what hit it: o.heavy, o.basic, o.knock, o.kx, o.kz, o.tick, o.kind
import * as THREE from 'three';
import { ROLE } from '../../combat/moves.js';
import { damp } from '../../util.js';

ROLE.mark ||= { own: true, dmg: 0, meter: 1e9, poise: 1e9, breath: 0, cool: 1, crit: 0, weapon: 0, build: 0, stag: 0, plain: true, fixed: true, hot: true };
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3(), COL = new THREE.Color();

export function build(list) {
  const pos = [], nor = [], col = []; for (const [geo, color, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx] of list) {
    const g = geo.index ? geo.toNonIndexed() : geo; M.compose(P.set(x, y, z), Q.setFromEuler(E.set(rx, ry, rz)), S.set(sx, sy, sz)); g.applyMatrix4(M); COL.set(color); const a = g.attributes.position.array, n = g.attributes.normal.array; for (let i = 0; i < a.length; i++) { pos.push(a[i]); nor.push(n[i]); } for (let i = 0; i < a.length / 3; i++) col.push(COL.r, COL.g, COL.b); if (g !== geo) g.dispose(); geo.dispose();
  }
  const out = new THREE.BufferGeometry(); out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); out.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); out.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); return out;
}
export const box = (x, y, z) => new THREE.BoxGeometry(x, y, z), cyl = (a, b, h, n = 10, open = false) => new THREE.CylinderGeometry(a, b, h, n, 1, open), hoop = (r, t, n = 22, k = 6) => new THREE.TorusGeometry(r, t, k, n), ball = (r, d = 1) => new THREE.IcosahedronGeometry(r, d), cone = (r, h, n = 8) => new THREE.ConeGeometry(r, h, n);

export class Kit {
  constructor(g, cls) { this.g = g; this.cls = cls; const c = g.data.classes?.[cls] || {}; this.color = c.color || '#e8c05a'; this.glow = c.glow || c.color || '#ffe08a'; this.geos = new Map(); this.mats = new Map(); this.root = new THREE.Group(); this.root.name = 'training'; g.scene.add(this.root); }
  geo(key, make) { let q = this.geos.get(key); if (!q) this.geos.set(key, (q = make())); return q; }
  mat(key, make) { let q = this.mats.get(key); if (!q) this.mats.set(key, (q = make())); return q; }
  get solid() { return this.mat('solid', () => new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.78, metalness: 0.04, flatShading: true })); }
  /** Glowing, see-through, seen from both sides. key keeps materials apart that change their strength on their own. */
  light(key, color = this.glow, opacity = 0.8) { return this.mat('light:' + key, () => new THREE.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false, side: THREE.DoubleSide, toneMapped: false })); }
  mesh(geo, mat, parent = this.root) { const m = new THREE.Mesh(geo, mat); m.castShadow = mat === this.mats.get('solid') && this.g.quality?.name !== 'low'; m.receiveShadow = false; parent.add(m); return m; }
  group() { const q = new THREE.Group(); this.root.add(q); return q; }
  dispose() { this.root.removeFromParent(); for (const q of this.geos.values()) q.dispose(); for (const q of this.mats.values()) q.dispose(); this.geos.clear(); this.mats.clear(); this.root.clear(); }
}

export class Mark {
  /** o {x, z (inside the yard), r, h, up (stands from the start), root (mesh), hurt(o, from, mark), sink (metres it goes into the ground)} */
  constructor(D, o) {
    this.D = D; this.o = o; this.name = 'mark'; this.id = 'mark'; this.pos = new THREE.Vector3(); this.yaw = o.yaw ?? D.yard.yaw; this.radius = o.r || 0.45; this.height = o.h || 1.5; this.hp = this.maxHp = 1e7; this.team = 'yard'; this.alive = true; this.status = {}; this.cls = D.kit.cls; this.root = o.root || null; this.k = o.up ? 1 : 0; this.up = !!o.up; this.hold = !this.up; this.jolt = 0; this.jx = this.jz = 0; this.lx = 0; this.lz = 0; this.ly = 0; this.put(o.x || 0, o.z || 0);
    const T = D.C.addFighter(this, { team: 'yard', role: 'mark' }), me = this; T.brain = { mode: 'yard', update() {}, relax() {}, provoke() {}, flinched() {}, rise() {}, hurt(from, n, q) { me.hp = me.maxHp; if (!D.C.inFight) D.C.calmT = 99; /* a blow against a post is no fight: no battle music, no fresh meters */ if (from !== D.body || D.phase !== 'go') return; me.jolt = 1; me.jx = q.kx; me.jz = q.kz; o.hurt?.(q, from, me); } }; D.marks.push(this);
  }
  put(x, z, y = 0) { this.lx = x; this.lz = z; this.ly = y; this.D.at(x, z, this.pos); this.pos.y += y; }
  rise() { this.up = true; this.hold = false; } fall() { this.up = false; this.hold = true; }
  play() { return 0.2; }
  update(dt) { const r = this.root; if (!r) return; this.k = damp(this.k, this.up ? 1 : 0, this.up ? 16 : 11, dt); this.jolt = Math.max(0, this.jolt - dt * 4.5); const j = this.jolt * this.jolt * 0.42 * Math.sin(this.jolt * 9), s = this.o.sink ?? this.height + 0.1; r.position.set(this.pos.x, this.pos.y - (1 - this.k) * s, this.pos.z); r.rotation.set(this.jz * j, this.yaw, -this.jx * j, 'XYZ'); r.visible = this.k > 0.02; }
  free() { this.D.C.removeFighter(this); this.root?.removeFromParent(); }
}
