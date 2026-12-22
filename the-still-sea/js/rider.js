// The hero: a child in a red oilskin coat, on a board made from a boat plank, carrying the harbour flame.
import * as THREE from '../vendor/three.module.js';
import { solid, join, at } from './gfx.js';

const { PI, sin, cos, max, min } = Math, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const lathe = (p, n = 20) => new THREE.LatheGeometry(p.map(q => new THREE.Vector2(q[0], q[1])), n);
const cap = (r, l) => new THREE.CapsuleGeometry(r, l, 5, 12);

export class Rider {
  constructor(scene) {
    const g = (this.root = new THREE.Group()), M = solid({ snow: 0.12, frost: 0.05 }), coatM = solid({ snow: 0.10, frost: 0.03, wind: 0.028, roughness: 0.55, side: THREE.DoubleSide });
    scene.add(g); this.tilt = new THREE.Group(); g.add(this.tilt);
    // Board
    const b = new THREE.BoxGeometry(0.62, 0.075, 2.5, 6, 1, 26), a = b.attributes.position;
    for (let i = 0; i < a.count; i++) { const z = a.getZ(i), t = z / 1.25; a.setX(i, a.getX(i) * (t < -0.5 ? 1 - ((-t - 0.5) / 0.5) ** 2 * 0.72 : 1 - Math.max(0, t - 0.7) * 0.9)); a.setY(i, a.getY(i) + (t < -0.45 ? ((-t - 0.45) / 0.55) ** 2 * 0.42 : t > 0.8 ? (t - 0.8) * 0.5 : 0)); }
    b.computeVertexNormals();
    const steel = (x) => [new THREE.BoxGeometry(0.03, 0.08, 1.9), '#aab6c2', at(x, -0.05, 0.05)];
    const board = new THREE.Mesh(join([[b, '#8a5a36'], [new THREE.BoxGeometry(0.16, 0.09, 1.7), '#d9b36c', at(0, 0.005, 0.05)], [new THREE.BoxGeometry(0.6, 0.02, 0.16), '#efe6d0', at(0, 0.05, 0.75)], steel(-0.24), steel(0.24)]), M); board.position.y = 0.1; board.castShadow = true; this.tilt.add(board); this.board = board;
    // Body, turned a little sideways
    this.body = new THREE.Group(); this.body.position.y = 0.14; this.body.rotation.y = -0.45; this.tilt.add(this.body);
    this.legs = [-0.19, 0.19].map((x, i) => { const l = new THREE.Mesh(join([[cap(0.10, 0.34), '#26324a', at(0, 0.36, 0)], [new THREE.BoxGeometry(0.2, 0.17, 0.36), '#4a2f22', at(0, 0.08, -0.05)]]), M); l.position.set(x, 0, i ? 0.16 : -0.16); l.castShadow = true; this.body.add(l); return l; });
    this.torso = new THREE.Group(); this.torso.position.y = 0.42; this.body.add(this.torso);
    const coat = lathe([[0.47, -0.06], [0.43, 0.10], [0.345, 0.34], [0.275, 0.58], [0.235, 0.74], [0.13, 0.84]], 26);
    const hood = new THREE.SphereGeometry(0.265, 22, 16), h = hood.attributes.position; for (let i = 0; i < h.count; i++) { const z = h.getZ(i), y = h.getY(i); if (z > 0.03) { h.setZ(i, z * 1.28); h.setY(i, y + z * 0.28); } if (z < -0.17) h.setZ(i, -0.155); } hood.computeVertexNormals();
    const red = '#cf2f24', skin = '#e8b08c';
    this.coat = new THREE.Mesh(join([[coat, red], [new THREE.TorusGeometry(0.455, 0.022, 6, 28), '#f0d9a8', at(0, -0.05, 0, PI / 2)]]), coatM); this.coat.castShadow = true; this.torso.add(this.coat);
    this.head = new THREE.Group(); this.head.position.y = 0.98; this.torso.add(this.head);
    const head = new THREE.Mesh(join([[hood, red], [new THREE.SphereGeometry(0.19, 18, 14), skin, at(0, -0.015, -0.055)], [new THREE.TorusGeometry(0.205, 0.038, 8, 24), '#f3ead6', at(0, 0, -0.165)], [new THREE.SphereGeometry(0.025, 8, 8), '#1b1613', at(-0.07, 0.01, -0.236)], [new THREE.SphereGeometry(0.025, 8, 8), '#1b1613', at(0.07, 0.01, -0.236)], [new THREE.SphereGeometry(0.12, 10, 8), '#5b341e', at(0, 0.115, -0.14, 0, 0, 0, 1.2, 0.55, 0.7)], [new THREE.SphereGeometry(0.022, 6, 6), '#d98f72', at(0, -0.035, -0.245)]]), M); head.castShadow = true; this.head.add(head);
    const arm = () => { const p = new THREE.Group(), m = new THREE.Mesh(join([[cap(0.075, 0.42), red, at(0, -0.26, 0)], [new THREE.SphereGeometry(0.085, 10, 8), '#f3ead6', at(0, -0.54, 0)]]), M); m.castShadow = true; p.add(m); this.torso.add(p); return p; };
    this.armL = arm(); this.armL.position.set(-0.25, 0.70, 0); this.armR = arm(); this.armR.position.set(0.25, 0.70, 0);
    // Lantern on a short staff
    const staff = new THREE.Group(); staff.position.set(0, -0.54, 0); this.armR.add(staff); this.staff = staff;
    staff.add(new THREE.Mesh(join([[new THREE.CylinderGeometry(0.022, 0.028, 1.5, 7), '#6d4a30', at(0, 0.35, 0)], [new THREE.TorusGeometry(0.12, 0.018, 6, 12, PI), '#3a3f4a', at(0, 1.1, -0.12, 0, PI / 2)]]), M));
    this.lantern = new THREE.Group(); this.lantern.position.set(0, 1.08, -0.24); staff.add(this.lantern);
    const cage = [[new THREE.CylinderGeometry(0.12, 0.12, 0.03, 10), '#2b2f38', at(0, -0.38, 0)], [new THREE.ConeGeometry(0.14, 0.11, 10), '#2b2f38', at(0, -0.06, 0)]]; for (let k = 0; k < 5; k++) cage.push([new THREE.CylinderGeometry(0.009, 0.009, 0.28, 4), '#2b2f38', at(cos(k * 1.257) * 0.108, -0.24, sin(k * 1.257) * 0.108)]);
    this.lantern.add(new THREE.Mesh(join(cage), M));
    this.flameMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(20, 8, 2) }); this.flame = new THREE.Mesh(lathe([[0.001, -0.10], [0.058, -0.05], [0.05, 0.02], [0.02, 0.10], [0.001, 0.15]], 10), this.flameMat); this.flame.position.y = -0.26; this.lantern.add(this.flame);
    this.fire = V();
    this.wing(coatM); this.makeScarf(scene);
  }

  // The coat tails: a cape when riding, a wing when gliding
  wing(m) {
    const nx = 14, ny = 9, g = new THREE.BufferGeometry(), ix = []; this.wn = [nx, ny]; const c = new Float32Array((nx + 1) * (ny + 1) * 3), A = new THREE.Color('#cf2f24'), B = new THREE.Color('#f0d9a8');
    for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) { const k = (j === ny ? B : A), o = (j * (nx + 1) + i) * 3; c[o] = k.r; c[o + 1] = k.g; c[o + 2] = k.b; if (i < nx && j < ny) { const a = j * (nx + 1) + i, b = a + nx + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); } }
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(c.length), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(c.length), 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setIndex(ix);
    this.cape = new THREE.Mesh(g, solid({ snow: 0.05, frost: 0, roughness: 0.55, side: THREE.DoubleSide })); this.cape.castShadow = true; this.cape.frustumCulled = false; this.torso.add(this.cape);
  }

  makeScarf(scene) {
    const n = (this.sn = 18); this.sp = Array.from({ length: n }, () => V()); this.so = this.sp.map(p => p.clone()); const g = new THREE.BufferGeometry(), ix = [], c = [];
    for (let i = 0; i < n; i++) { const k = new THREE.Color(i > n - 4 && i % 2 ? '#d9802f' : '#f6ecd4'); c.push(k.r, k.g, k.b, k.r, k.g, k.b); if (i < n - 1) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 6), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(n * 6).map((_, i) => (i % 3 === 1 ? 1 : 0)), 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix);
    this.scarf = new THREE.Mesh(g, solid({ snow: 0, frost: 0, side: THREE.DoubleSide })); this.scarf.frustumCulled = false; this.scarf.castShadow = true; scene.add(this.scarf); this.sreset = true;
  }

  update(dt, t, s, flame) {
    const { root, tilt, torso, body } = this, sp = s.speed, up = V(s.n.x, s.n.y, s.n.z), fwd = V(sin(s.head), 0, -cos(s.head));
    if (!s.ground) { const vy = s.v.y / max(8, sp); up.set(0, 1, 0).addScaledVector(fwd, -vy * 0.7).normalize(); }
    this.up = (this.up || up.clone()).lerp(up, min(1, dt * (s.ground ? 16 : 4))).normalize();
    const right = fwd.clone().cross(this.up).normalize(), f = this.up.clone().cross(right).normalize();
    root.position.set(s.p.x, s.p.y, s.p.z); root.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(right, this.up, f.clone().negate()));
    const w = s.spread, k = s.tuck, bob = s.ground ? sin(t * 9) * 0.012 * min(1, sp / 20) : 0;
    this.crouch = (this.crouch || 0) + ((k * 0.24 + s.hard * 0.3 + (s.ground ? 0.05 : 0.12)) - (this.crouch || 0)) * min(1, dt * 12); const c = this.crouch;
    tilt.rotation.z = -s.lean * (s.ground ? 0.52 : 0.72); tilt.rotation.x = s.ground ? 0 : -0.10 * w;
    torso.position.y = 0.42 - c + bob; torso.rotation.x = -(0.16 + c * 1.7 + w * 0.35 + min(0.2, sp * 0.004)); torso.rotation.z = s.lean * 0.22;
    this.legs.forEach((l, i) => { l.scale.y = max(0.45, 1 - c * 1.35); l.rotation.x = (i ? 1 : -1) * 0.10; });
    this.head.rotation.x = c * 1.2 + w * 0.3 + 0.10; this.head.rotation.y = 0.40 - s.lean * 0.5;
    const ez = min(1, dt * 9), L = this.armL.rotation, R = this.armR.rotation, to = (o, x, y, z) => { o.x += (x - o.x) * ez; o.y += (y - o.y) * ez; o.z += (z - o.z) * ez; };
    to(L, -0.25 - k * 0.5 + w * 0.2, 0, -(0.55 + 0.95 * w + 0.35 * Math.abs(s.lean)) + k * 0.35); to(R, 0.85 - w * 0.5 - k * 0.2, 0, 0.42 + 0.85 * w);
    this.staff.rotation.set(-R.x * 0.85 + c * 1.4 + 0.12, 0, -R.z * 0.92 - s.lean * 0.2);
    this.lantern.rotation.set(min(0.8, sp * 0.012) + sin(t * 5.1) * 0.08, 0, sin(t * 4.3) * 0.10 + s.lean * 0.3);
    const fl = 0.86 + 0.14 * sin(t * 23) * sin(t * 17.3), lv = 0.25 + 0.75 * flame; this.flame.scale.set(lv * fl * 1.1, lv * (1.05 + 0.2 * sin(t * 19)), lv * fl * 1.1); this.flameMat.color.setRGB(26 * lv * fl, 10.5 * lv * fl, 2.6 * lv);
    this.drape(t, w, k, sp); root.updateMatrixWorld(true); this.flame.getWorldPosition(this.fire); this.sway(dt, t, s, fwd);
  }

  drape(t, w, k, sp) {
    const [nx, ny] = this.wn, a = this.cape.geometry.attributes.position, fl = min(1, sp / 40);
    for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
      const u = (i / nx) * 2 - 1, v = j / ny, q = t * 10 - v * 5 + u * 2;
      const cx = u * (0.24 + 0.17 * v), cy = 0.70 - v * (0.62 - 0.30 * fl), cz = 0.17 + v * (0.16 + 0.50 * fl) - Math.abs(u) * 0.12 + sin(q) * 0.055 * v * (0.4 + fl);
      const e = 1 - Math.abs(u) ** 2.2 * 0.5, wx = u * 1.62, wy = 0.74 + 0.10 * sin((1 - Math.abs(u)) * 1.6) - v * 0.12 + sin(q * 1.3 + Math.abs(u) * 3) * 0.035 * (v + Math.abs(u)), wz = 0.10 + v * 1.12 * e;
      a.setXYZ(j * (nx + 1) + i, cx + (wx - cx) * w, cy + (wy - cy) * w, cz + (wz - cz) * w);
    }
    a.needsUpdate = true; this.cape.geometry.computeVertexNormals();
  }

  sway(dt, t, s, fwd) {
    const n = this.sn, P = this.sp, O = this.so, seg = 0.135, A = V(0, 0.83, 0.12); this.torso.localToWorld(A);
    if (this.sreset || A.distanceTo(P[0]) > 12) { for (let i = 0; i < n; i++) { P[i].copy(A).addScaledVector(fwd, -i * seg); O[i].copy(P[i]); } this.sreset = false; }
    const h = min(dt, 1 / 30), wind = V(-s.v.x, -s.v.y * 0.7, -s.v.z).multiplyScalar(3.2), d = V(), move = V(s.v.x, s.v.y, s.v.z).multiplyScalar(h);
    for (let i = 1; i < n; i++) { const p = P[i]; d.copy(p).sub(O[i]); O[i].copy(p).add(move); p.add(move); d.sub(move).multiplyScalar(0.9); const q = t * 13 - i * 0.75; p.add(d); p.x += (wind.x + sin(q) * 7 * -fwd.z) * h * h * 3; p.y += (wind.y - 7 + cos(q * 0.8) * 9) * h * h * 3; p.z += (wind.z + sin(q) * 7 * fwd.x) * h * h * 3; }
    P[0].copy(A); O[0].copy(A);
    for (let k = 0; k < 5; k++) for (let i = 1; i < n; i++) { d.copy(P[i]).sub(P[i - 1]); const l = d.length() || 1e-3; d.multiplyScalar((l - seg) / l); if (i > 1) { P[i - 1].addScaledVector(d, 0.5); P[i].addScaledVector(d, -0.5); } else P[i].sub(d); }
    const a = this.scarf.geometry.attributes.position, side = V(), up = V(0, 1, 0); for (let i = 0; i < n; i++) { d.copy(P[min(n - 1, i + 1)]).sub(P[max(0, i - 1)]); side.copy(d).cross(up).normalize(); const w = 0.075 + 0.05 * (i / n), y = sin(t * 9 - i * 0.6) * 0.03; a.setXYZ(i * 2, P[i].x + side.x * w, P[i].y + y, P[i].z + side.z * w); a.setXYZ(i * 2 + 1, P[i].x - side.x * w, P[i].y - y, P[i].z - side.z * w); }
    a.needsUpdate = true;
  }
}
