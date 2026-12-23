// The small things the townsfolk hold. Grip at (0,0,0), shaft along +y, working side +z. userData.hang: hangs straight down from the hand. userData.between: carried in both hands in front. userData.chin: held between chin and left hand.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
let MAT = null, GLOW = null; const mat = () => (MAT ||= new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.72, metalness: 0.05, side: THREE.DoubleSide })), glow = () => (GLOW ||= new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffc46a').multiplyScalar(1.7) }));
const C = new THREE.Color(); let G = null;
const put = (g, c, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => { g = g.index ? g.toNonIndexed() : g; g.deleteAttribute('uv'); g.rotateX(rx).rotateY(ry).rotateZ(rz).translate(x, y, z); C.set(c); const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = C.r; a[i * 3 + 1] = C.g; a[i * 3 + 2] = C.b; } g.setAttribute('color', new THREE.BufferAttribute(a, 3)); G.push(g); };
const cyl = (r0, r1, h, s = 8) => new THREE.CylinderGeometry(r1, r0, h, s), box = (x, y, z) => new THREE.BoxGeometry(x, y, z), ball = (r, s = 10) => new THREE.SphereGeometry(r, s, Math.ceil(s * 0.7)), ring = (r, t, a = Math.PI * 2, s = 14) => new THREE.TorusGeometry(r, t, 5, s, a);
const WOOD = '#8a5f38', DARK = '#4d3524', IRON = '#8f969d', BRASS = '#cf9f4c', PAPER = '#f1e6cd', H = Math.PI / 2;
const MAKE = {
  hammer: () => { put(cyl(0.014, 0.017, 0.4), WOOD, 0, 0.1); put(box(0.055, 0.06, 0.13), IRON, 0, 0.3, 0.01); put(cyl(0.032, 0.032, 0.03, 10), '#aab1b7', 0, 0.3, 0.085, H); },
  broom: () => { put(cyl(0.014, 0.014, 1.25), WOOD, 0, -0.15); put(cyl(0.085, 0.032, 0.34, 9), '#c9a257', 0, -0.92); put(cyl(0.036, 0.036, 0.05, 9), '#8c3b2c', 0, -0.76); },
  book: () => { for (const s of [-1, 1]) { put(box(0.15, 0.012, 0.2), '#7a3040', s * 0.076, 0, 0, 0, 0, s * 0.22); put(box(0.138, 0.018, 0.186), PAPER, s * 0.074, 0.014, 0, 0, 0, s * 0.22); } return { between: true }; },
  clipboard: () => { put(box(0.2, 0.01, 0.27), WOOD); put(box(0.18, 0.006, 0.23), PAPER, 0, 0.007, 0.012); put(box(0.08, 0.02, 0.03), BRASS, 0, 0.01, -0.125); return { page: true }; },
  pencil: () => { put(cyl(0.005, 0.005, 0.15, 6), '#d9a02e', 0, -0.03); put(cyl(0.001, 0.005, 0.02, 6), DARK, 0, -0.115); },
  crate: () => { put(box(0.42, 0.26, 0.32), WOOD); for (const y of [-0.09, 0, 0.09]) for (const z of [-0.165, 0.165]) put(box(0.43, 0.06, 0.012), '#a87848', 0, y, z); for (const [x, c] of [[-0.12, '#c8452f'], [0, '#d9772e'], [0.12, '#b53a30'], [-0.05, '#e0a13a'], [0.08, '#c8452f']]) put(ball(0.062, 8), c, x, 0.14, x * 0.6); return { between: true }; },
  ladle: () => { put(cyl(0.009, 0.009, 0.36), IRON, 0, -0.08); put(new THREE.SphereGeometry(0.045, 10, 6, 0, Math.PI * 2, H, H), IRON, 0, -0.26, 0.03); },
  spade: () => { put(cyl(0.015, 0.015, 0.85), WOOD, 0, 0.1); put(box(0.17, 0.26, 0.012), IRON, 0, 0.62, 0.0); put(box(0.13, 0.026, 0.026), DARK, 0, -0.33); },
  rod: () => { put(cyl(0.014, 0.004, 2.2, 6), DARK, 0, 1.0); put(cyl(0.017, 0.017, 0.24), '#b98a4a', 0, 0); put(cyl(0.032, 0.032, 0.03, 12), BRASS, 0, 0.16, 0.03, 0, 0, H); },
  cane: () => { put(cyl(0.011, 0.014, 0.92), DARK, 0, -0.5); put(ball(0.024, 9), BRASS, 0, -0.02); put(cyl(0.013, 0.013, 0.03), IRON, 0, -0.96); },
  staff: () => { put(cyl(0.017, 0.02, 1.9), WOOD, 0, -0.03); put(ball(0.03, 9), WOOD, 0, 0.92); put(ring(0.05, 0.007), BRASS, 0, 0.8, 0, H); },
  lantern: () => { put(ring(0.055, 0.005, Math.PI), IRON, 0, -0.07); put(cyl(0.06, 0.02, 0.05, 6), IRON, 0, -0.09); put(cyl(0.062, 0.062, 0.02, 6), IRON, 0, -0.27); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283; put(cyl(0.004, 0.004, 0.16, 5), IRON, Math.sin(a) * 0.054, -0.19, Math.cos(a) * 0.054); } return { hang: true, glow: [0.042, -0.19] }; },
  kettle: () => { put(ring(0.075, 0.007, Math.PI), IRON, 0, -0.075); put(ball(0.1, 12), '#a8603c', 0, -0.17); put(cyl(0.03, 0.045, 0.02), '#7a3f25', 0, -0.08); put(cyl(0.022, 0.01, 0.13, 7), '#a8603c', 0, -0.13, 0.12, 0.9); return { hang: true }; },
  bucket: () => { put(ring(0.12, 0.006, Math.PI), IRON, 0, -0.14); put(new THREE.CylinderGeometry(0.13, 0.1, 0.24, 14, 1, true), '#6f8a93', 0, -0.26); put(cyl(0.1, 0.1, 0.012, 14), '#59707a', 0, -0.38); put(cyl(0.118, 0.118, 0.006, 14), '#79b6c9', 0, -0.17); return { hang: true }; },
  can: () => { put(ring(0.09, 0.007, Math.PI), '#4e7a5a', 0, -0.09); put(cyl(0.1, 0.085, 0.2, 14), '#5d9068', 0, -0.2); put(cyl(0.018, 0.012, 0.28, 7), '#5d9068', 0, -0.17, 0.2, 0.95); put(cyl(0.012, 0.04, 0.04, 9), BRASS, 0, -0.085, 0.32, 0.95); return { hang: true }; },
  basket: () => { put(ring(0.15, 0.008, Math.PI), '#a87f43', 0, -0.15); put(cyl(0.12, 0.17, 0.16, 14), '#b98d4c', 0, -0.23); put(cyl(0.174, 0.174, 0.02, 14), '#94692f', 0, -0.15); for (let i = 0; i < 8; i++) put(ball(0.045, 8), ['#c8452f', '#d97ea0', '#e0b040', '#7b9d46'][i % 4], Math.sin(i * 2.1) * 0.09, -0.13, Math.cos(i * 2.1) * 0.09); return { hang: true }; },
  scope: () => { put(cyl(0.026, 0.026, 0.2, 12), BRASS, 0, 0.0); put(cyl(0.032, 0.032, 0.2, 12), '#5b3a26', 0, 0.18); put(cyl(0.036, 0.036, 0.02, 12), BRASS, 0, 0.29); put(cyl(0.03, 0.03, 0.015, 12), BRASS, 0, -0.1); return { along: true }; },
  fiddle: () => { put(ball(0.09, 12).scale(1, 1.1, 0.36), '#9c5227', 0, 0.1); put(ball(0.075, 12).scale(1, 1.1, 0.4), '#9c5227', 0, 0.25); put(box(0.026, 0.3, 0.02), DARK, 0, 0.4, 0.028); put(box(0.02, 0.09, 0.035), DARK, 0, 0.57, 0.01); put(box(0.05, 0.008, 0.03), PAPER, 0, 0.17, 0.045); return { chin: true }; },
  bowstick: () => { put(cyl(0.005, 0.004, 0.66, 6), DARK, 0, 0.26); put(box(0.004, 0.62, 0.004), PAPER, 0, 0.26, 0.022); put(box(0.014, 0.05, 0.026), DARK, 0, -0.04, 0.012); },
  needle: () => { put(cyl(0.008, 0.003, 0.5, 6), '#d8c39a', 0, 0.12); put(ball(0.017, 8), '#a3312f', 0, -0.14); },
  knitting: () => { put(cyl(0.008, 0.003, 0.5, 6), '#d8c39a', 0.12, 0, 0, 0, 0, -H); put(ball(0.017, 8), '#a3312f', -0.14, 0, 0); for (let i = 0; i < 9; i++) put(box(0.3, 0.062, 0.018), ['#b0413a', '#efe1c4', '#3f6f8a'][i % 3], 0.1, -0.03 - i * 0.06, 0.01 + Math.sin(i * 0.8) * 0.012); return { hang: true }; },
  brush: () => { put(cyl(0.006, 0.008, 0.24, 6), '#b5793f', 0, 0.02); put(cyl(0.009, 0.009, 0.03, 7), IRON, 0, 0.15); put(cyl(0.01, 0.002, 0.045, 7), '#3f7aa0', 0, 0.187); },
  palette: () => { put(cyl(0.14, 0.14, 0.012, 16).scale(1, 1, 0.75), '#c79660'); ['#c8452f', '#e0b040', '#3f7aa0', '#7b9d46', '#efe6d3'].forEach((c, i) => put(ball(0.02, 7).scale(1, 0.5, 1), c, Math.sin(i * 0.8 - 1.6) * 0.09, 0.01, Math.cos(i * 0.8 - 1.6) * 0.06)); return { tray: true }; },
  wrench: () => { put(box(0.022, 0.24, 0.012), IRON, 0, 0.05); put(ring(0.024, 0.01, 4.6, 10), IRON, 0, 0.19, 0, 0, H, 0.9); },
  ringpiece: () => { put(ring(0.05, 0.012, 6.283, 22), BRASS); put(ball(0.016, 8), '#6fc7d9', 0, 0.055); return { tray: true }; },
  chisel: () => { put(cyl(0.014, 0.014, 0.12), WOOD, 0, -0.02); put(box(0.02, 0.13, 0.008), IRON, 0, -0.14); },
  letter: () => { put(box(0.2, 0.006, 0.13), PAPER); put(cyl(0.016, 0.016, 0.006, 10), '#b0342e', 0, 0.006); return { between: true }; },
  cup: () => { put(cyl(0.032, 0.04, 0.085, 12), '#e6d9be', 0, 0.02); put(ring(0.024, 0.006, Math.PI), '#e6d9be', 0, 0.02, -0.04, 0, H, H); put(cyl(0.036, 0.036, 0.004, 12), '#6b4226', 0, 0.056); return { level: true }; },
  jar: () => { put(cyl(0.045, 0.045, 0.11, 12), '#9fc7b4', 0, 0.0); put(cyl(0.047, 0.047, 0.02, 12), BRASS, 0, 0.065); put(cyl(0.04, 0.04, 0.06, 10), '#c5763a', 0, -0.02); return { tray: true }; },
  megaphone: () => { put(new THREE.CylinderGeometry(0.1, 0.022, 0.3, 14, 1, true), '#e07a3a', 0, 0.16); put(ring(0.1, 0.006), PAPER, 0, 0.31, 0, H); return { along: true }; },
  kite: () => { put(new THREE.OctahedronGeometry(0.3, 0).scale(0.8, 1.2, 0.05), '#d6533a', 0, 0.1); put(cyl(0.006, 0.006, 0.72, 5), WOOD, 0, 0.1, 0.02); put(cyl(0.006, 0.006, 0.48, 5), WOOD, 0, 0.1, 0.02, 0, 0, H); for (let i = 0; i < 3; i++) put(box(0.09, 0.03, 0.008), ['#e8c22e', '#3f8fa0', '#efe1c4'][i], 0.02 * (i % 2), -0.36 - i * 0.1); },
  rope: () => { for (let i = 0; i < 4; i++) put(ring(0.15 + (i % 2) * 0.012, 0.016, 6.283, 20), i % 2 ? '#b99a63' : '#a5854f', 0, 0, i * 0.026 - 0.04); },
  hen: () => { put(ball(0.11, 12).scale(1, 0.9, 1.35), '#d9b98a', 0, 0); put(ball(0.05, 10), '#e6cda3', 0, 0.12, 0.12); put(cyl(0.05, 0.035, 0.12, 9), '#e0c294', 0, 0.06, 0.1, 0.4); put(cyl(0.014, 0.002, 0.04, 6), '#e0912e', 0, 0.115, 0.185, H); put(box(0.012, 0.045, 0.05), '#c23b30', 0, 0.175, 0.115); for (const s of [-1, 1]) put(ball(0.007, 6), '#191512', s * 0.04, 0.13, 0.15); put(ball(0.07, 8).scale(0.35, 1.1, 1), '#b98f5c', 0, 0.07, -0.17); return { between: true }; },
};
const CACHE = new Map();
/** A new object that shares its geometry with all others of the same kind. */
export function prop(name) {
  if (!MAKE[name]) return null; let c = CACHE.get(name); if (!c) { G = []; const data = MAKE[name]() || {}; c = { geo: mergeGeometries(G), data }; G = null; if (!c.geo) return null; c.geo.computeVertexNormals(); CACHE.set(name, c); }
  const o = new THREE.Group(), m = new THREE.Mesh(c.geo, mat()); m.castShadow = true; o.add(m); o.name = 'prop:' + name; Object.assign(o.userData, c.data); if (c.data.glow) { const l = new THREE.Mesh(CACHE.glow ||= new THREE.SphereGeometry(1, 10, 8), glow()); l.scale.set(c.data.glow[0], 0.065, c.data.glow[0]); l.position.y = c.data.glow[1]; o.add(l); } return o;
}
export const PROPS = Object.keys(MAKE);
