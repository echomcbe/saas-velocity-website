// The ring glider: your ring grown wide above your head, with a sail of its own light stretched inside. Drawn in code, coloured by the class of the ring in your hand.
import * as THREE from 'three';
import { clamp, damp } from '../util.js';

const VERT = `varying vec2 vP; varying vec3 vN; varying vec3 vV; uniform float uT, uOpen; void main(){ vP = position.xy; vec3 p = position; float r = length(p.xy); float belly = (1. - r*r) * .34; p.z = belly * (.85 + .15*sin(uT*7. + p.x*5.)) + sin(uT*9. + r*8. + atan(p.y,p.x)*3.)*.012*r; vec3 n = normalize(vec3(p.x*.7, p.y*.7, 1.)); vN = normalize(normalMatrix * n); vec4 m = modelViewMatrix * vec4(p,1.); vV = normalize(-m.xyz); gl_Position = projectionMatrix * m; }`;
const FRAG = `varying vec2 vP; varying vec3 vN; varying vec3 vV; uniform vec3 uA, uB; uniform float uT, uOpen;
void main(){ float r = length(vP), a = atan(vP.y, vP.x); float rib = abs(fract(a / 6.2831853 * 12. + .5) - .5) * r; float w = fwidth(rib) ; float line = 1. - smoothstep(.006, .006 + w*1.5, rib); float hoop = 1. - smoothstep(.0, .02, abs(r - .52)); float fres = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.); float flow = .5 + .5*sin(r*14. - uT*3. + sin(a*3.)*1.2); vec3 c = mix(uA, uB, smoothstep(.1, 1., r) * .8 + flow*.12); c += (line*.55 + hoop*.4) * uB; float al = (.5 + .22*flow*.5 + fres*.3 + line*.35 + hoop*.25) * smoothstep(1.01, .97, r) * uOpen; gl_FragColor = vec4(c, clamp(al, 0., .92));
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;

export class Glider {
  constructor(g) {
    this.g = g; this.k = 0; this.v = 0; this.want = 0; this.root = new THREE.Group(); this.root.visible = false; this.spin = new THREE.Group(); this.root.add(this.spin); this.bank = 0;
    const gold = new THREE.MeshStandardMaterial({ color: 0xd9a441, metalness: 0.9, roughness: 0.28, emissive: 0x5a3408, emissiveIntensity: 0.6 }); this.u = { uT: { value: 0 }, uOpen: { value: 0 }, uA: { value: new THREE.Color('#ffd27a') }, uB: { value: new THREE.Color('#fff4d8') } };
    const ring = new THREE.Mesh(new THREE.TorusGeometry(1, 0.035, 12, 96), gold), inner = new THREE.Mesh(new THREE.TorusGeometry(0.955, 0.012, 8, 96), new THREE.MeshBasicMaterial({ color: '#fff1cf' })); this.glow = inner.material; const sail = new THREE.Mesh(disc(24, 72), new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: this.u, transparent: true, side: THREE.DoubleSide, depthWrite: false })); this.spin.add(ring, inner, sail); this.spin.rotation.x = -Math.PI / 2;
    const studs = new THREE.InstancedMesh(new THREE.OctahedronGeometry(0.05, 0), gold, 12), m = new THREE.Matrix4(); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; m.makeRotationZ(a).setPosition(Math.cos(a) * 1.035, Math.sin(a) * 1.035, 0); studs.setMatrixAt(i, m); } this.spin.add(studs);
    const cord = new THREE.CylinderGeometry(0.009, 0.009, 1, 5).translate(0, 0.5, 0), cm = new THREE.MeshStandardMaterial({ color: 0x6b4a2c, roughness: 0.8 }); this.cords = []; for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(cord, cm); this.root.add(c); this.cords.push(c); } this.bar = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.62, 8).rotateZ(Math.PI / 2), gold); this.root.add(this.bar); for (const o of [ring, studs, this.bar]) o.castShadow = true; this.R = 1.55; this.h = 1.1;
  }
  addTo(s) { s.add(this.root); }
  open(on, ring) { this.want = on ? 1 : 0; if (on) { const c = this.g.data.classes?.[this.g.data.byId?.[ring?.id]?.cls]; this.u.uA.value.set(c?.color || '#f0b24e'); this.u.uB.value.set(c?.color2 || '#fff1cf').lerp(WHITE, 0.25); this.glow.color.set(c?.color2 || '#fff1cf'); if (this.k < 0.05) this.v = 7; } }
  update(dt, p) {
    this.v += ((this.want - this.k) * 170 - this.v * 17) * dt; this.k = clamp(this.k + this.v * dt, 0, 1.2); if (!this.want && this.k < 0.03) { this.k = 0; this.v = 0; this.root.visible = false; return; } this.root.visible = true; this.u.uT.value += dt; this.u.uOpen.value = clamp(this.k);
    const h = p.human, y = p.yaw; this.bank = damp(this.bank, clamp(-(p.turnRate || 0) * 0.28, -0.6, 0.6), 5, dt); const s = Math.max(0.02, this.k) * this.R, r = this.root, hy = p.pos.y + p.visY + 1.95 * h.scale; r.position.set(p.pos.x + Math.sin(y) * 0.1, hy, p.pos.z + Math.cos(y) * 0.1); r.rotation.set(0.1 + clamp(p.vel.y * 0.02, -0.25, 0.12), y, this.bank, 'YXZ'); this.spin.position.y = this.h * Math.min(1, this.k); this.spin.scale.set(s, s * 0.86, s); this.spin.rotation.z += dt * 0.35;
    for (let i = 0; i < 4; i++) { const c = this.cords[i], sx = i < 2 ? -1 : 1, sz = i % 2 ? 1 : -1; A.set(sx * 0.27, 0, 0); B.set(sx * s * 0.68, this.spin.position.y, sz * s * 0.6); c.position.copy(A); B.sub(A); const l = B.length(); c.scale.y = l; c.quaternion.setFromUnitVectors(UP, B.divideScalar(l || 1)); }
  }
  dispose() { this.root.removeFromParent(); this.root.traverse((o) => { o.geometry?.dispose(); o.material?.dispose?.(); }); }
}
const A = new THREE.Vector3(), B = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), WHITE = new THREE.Color('#ffffff');
function disc(rings, segs) { const p = [], ix = []; for (let i = 0; i <= rings; i++) for (let j = 0; j <= segs; j++) { const r = i / rings, a = j / segs * Math.PI * 2; p.push(Math.cos(a) * r, Math.sin(a) * r, 0); } for (let i = 0; i < rings; i++) for (let j = 0; j < segs; j++) { const a = i * (segs + 1) + j, b = a + segs + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); return g; }
