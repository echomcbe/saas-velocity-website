// Light and small things: hanging snow, embers, warm air, the carved trail, ice spray.
import * as THREE from '../vendor/three.module.js';
import { AIR, airUniforms, U } from './gfx.js';
import { rng } from './route.js';

const pts = (g, m) => { const p = new THREE.Points(g, m); p.frustumCulled = false; return p; };
const buf = (o) => { const g = new THREE.BufferGeometry(); for (const k in o) g.setAttribute(k, new THREE.BufferAttribute(o[k][0], o[k][1])); return g; };
export const view = { h: { value: 540 }, rain: { value: 0 } };       // pixels per unit at distance 1

// Snowflakes that stopped in mid-air. They stay put while you fly past them.
export function hangingSnow(n) {
  const r = rng(9), p = new Float32Array(n * 3), s = new Float32Array(n); for (let i = 0; i < n; i++) { p[i * 3] = r(); p[i * 3 + 1] = r(); p[i * 3 + 2] = r(); s[i] = r(); }
  return pts(buf({ position: [p, 3], seed: [s, 1] }), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...airUniforms(), uH: view.h, uRain: view.rain },
    vertexShader: `attribute float seed; uniform float uH, uFall, uRain, uMove, uTime; varying float vS; varying vec3 vP;
      void main() { vec3 b = vec3(120.0, 60.0, 120.0); vec3 w = position * b; w.y -= uFall * (0.7 + 0.6 * seed); w.x += uMove * sin(uTime + seed * 40.0); w = mod(w - cameraPosition + b * 0.5, b) - b * 0.5 + cameraPosition; vP = w; vS = seed;
        vec4 m = viewMatrix * vec4(w, 1.0); gl_Position = projectionMatrix * m; float d = -m.z; gl_PointSize = clamp((0.05 + 0.07 * seed * seed) * (1.0 + 1.8 * uRain) * uH / max(d, 0.1), 0.0, 26.0) * smoothstep(0.4, 2.5, d); if (d > 58.0) gl_PointSize = 0.0; }`,
    fragmentShader: `${AIR} varying float vS; varying vec3 vP; uniform float uRain; void main() { vec2 q = gl_PointCoord - 0.5; q.x *= 1.0 + 4.0 * uRain; float a = smoothstep(0.5, 0.08, length(q)); if (a < 0.02) discard;
      vec3 V = normalize(vP - cameraPosition); float f = pow(max(dot(V, uSun), 0.0), 5.0); vec3 c = mix(uHorizon, uZenith, 0.4) * 0.9 + uSunCol * (0.16 + 0.9 * f) + fires(vP, normalize(uLamp - vP)) * 1.3; gl_FragColor = vec4(c, a * (0.5 + 0.4 * vS) * mix(1.0, 0.6, uRain)); }` }));
}

// Soft round lights: embers, letters, lamps, lantern halo. alive 0 hides one.
export function glows(list, o = {}) {
  const n = list.length, p = new Float32Array(n * 3), c = new Float32Array(n * 3), s = new Float32Array(n), a = new Float32Array(n).fill(1), C = new THREE.Color();
  list.forEach((e, i) => { p.set([e.x, e.y, e.z], i * 3); C.set(e.color || o.color || '#ff8a2a'); c.set([C.r, C.g, C.b], i * 3); s[i] = e.size || o.size || 1; if (e.alive === 0) a[i] = 0; });
  const m = pts(buf({ position: [p, 3], tint: [c, 3], size: [s, 1], alive: [a, 1] }), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uH: view.h, uTime: U.uTime, k: { value: o.k || 1 }, core: { value: o.core ?? 1 }, reach: { value: o.reach || 700 } },
    vertexShader: `attribute vec3 tint; attribute float size, alive; uniform float uH, uTime, reach; varying vec3 vC; varying float vA;
      void main() { float ph = position.x * 3.1 + position.z * 1.7; vec3 w = position; w.y += ${o.bob ? 'sin(uTime * 2.2 + ph) * 0.14' : '0.0'}; vec4 m = viewMatrix * vec4(w, 1.0); float d = -m.z; gl_Position = projectionMatrix * m; vC = tint; vA = alive * smoothstep(reach, reach * 0.55, d) * (0.85 + 0.15 * sin(uTime * 9.0 + ph * 5.0)); gl_PointSize = alive > 0.0 && d > 0.2 ? clamp(size * uH / d, 2.5, 512.0) : 0.0; }`,
    fragmentShader: `varying vec3 vC; varying float vA; uniform float k, core; void main() { float d = length(gl_PointCoord - 0.5) * 2.0; float h = pow(max(1.0 - d, 0.0), 2.6); float c = smoothstep(0.24, 0.05, d) * core; gl_FragColor = vec4((vC * h * 1.5 + mix(vC, vec3(1.0, 0.9, 0.7), 0.6) * c * 7.0) * vA * k, 1.0); }` }));
  m.hide = i => { m.geometry.attributes.alive.array[i] = 0; m.geometry.attributes.alive.needsUpdate = true; };
  m.show = () => { m.geometry.attributes.alive.array.fill(1); m.geometry.attributes.alive.needsUpdate = true; };
  m.move = (i, x, y, z) => { const q = m.geometry.attributes.position; q.setXYZ(i, x, y, z); q.needsUpdate = true; };
  m.set = (i, v) => { m.geometry.attributes.alive.array[i] = v; m.geometry.attributes.alive.needsUpdate = true; };
  return m;
}

export function warmAir(drafts) {
  const per = 240, n = drafts.length * per, r = rng(4), p = new Float32Array(n * 3), s = new Float32Array(n * 4); let k = 0;
  for (const d of drafts) for (let i = 0; i < per; i++, k++) { p.set([d.x, d.base, d.z], k * 3); s.set([r(), r(), d.r * (0.25 + 0.75 * Math.sqrt(r())), d.top], k * 4); }
  return pts(buf({ position: [p, 3], s: [s, 4] }), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uH: view.h, uTime: U.uTime },
    vertexShader: 'attribute vec4 s; uniform float uH, uTime; varying float a; void main() { float h = fract(s.x + uTime * (0.10 + 0.08 * s.y)); float t = s.y * 6.283 + uTime * 0.9 + h * 5.0; vec3 w = position + vec3(cos(t) * s.z, h * s.w, sin(t) * s.z); a = sin(h * 3.1416); vec4 m = viewMatrix * vec4(w, 1.0); gl_Position = projectionMatrix * m; gl_PointSize = clamp((0.3 + 0.5 * s.y) * uH / max(-m.z, 0.5), 1.5, 40.0) * step(-600.0, m.z); }',
    fragmentShader: 'varying float a; void main() { float d = length(gl_PointCoord - 0.5) * 2.0; gl_FragColor = vec4(vec3(1.0, 0.52, 0.20) * pow(max(1.0 - d, 0.0), 2.0) * a * 1.5, 1.0); }' }));
}

// The line the board leaves: glowing where fresh, a white scratch after.
export class Trail {
  constructor(scene, n = 420) {
    this.n = n; this.i = 0; const g = new THREE.BufferGeometry(), ix = []; this.p = new Float32Array(n * 6); this.t = new Float32Array(n * 4).fill(-99);
    for (let i = 0; i < n; i++) { const a = i * 2, b = ((i + 1) % n) * 2; ix.push(a, a + 1, b, a + 1, b + 1, b); }
    g.setAttribute('position', new THREE.BufferAttribute(this.p, 3)); g.setAttribute('t', new THREE.BufferAttribute(this.t, 2)); g.setIndex(ix);
    this.m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, uniforms: { ...airUniforms(), heat: { value: 1 } },
      vertexShader: 'attribute vec2 t; uniform float uTime; varying float a, e; varying vec3 vP; void main() { a = uTime - abs(t.x); e = t.y; vP = position; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.0); }',
      fragmentShader: `${AIR} varying float a, e; varying vec3 vP; uniform float heat; void main() { if (a > 9.0 || a < 0.0) discard; float w = 1.0 - abs(e); if (abs(e) > 1.01) discard; float line = smoothstep(0.0, 0.5, w); vec3 c = mix(uHorizon, uZenith, 0.4) * 0.9 + uSunCol * 0.32; vec3 h = vec3(1.0, 0.40, 0.10) * exp(-a * 2.4) * 5.0 * heat; gl_FragColor = vec4(haze(c + h, vP, cameraPosition), line * (0.65 * smoothstep(9.0, 3.0, a) + 0.35 * exp(-a * 2.0))); }` }));
    this.m.frustumCulled = false; this.m.renderOrder = 5; scene.add(this.m); this.last = null;
  }
  add(x, y, z, n, dirx, dirz, wide, time, on) {
    if (this.last && Math.hypot(this.last[0] - x, this.last[1] - z) < 0.7) return; this.last = [x, z];
    const i = this.i, sx = -dirz * wide, sz = dirx * wide, up = 0.05, e = on ? 1 : 9;
    this.p.set([x + sx, y + up - (sx * n.x + sz * n.z) / n.y, z + sz, x - sx, y + up + (sx * n.x + sz * n.z) / n.y, z - sz], i * 6); this.t.set([time, e, time, -e], i * 4);
    const j = (i + 1) % this.n; this.t.set([-999, 9, -999, -9], j * 4);
    this.i = j; this.m.geometry.attributes.position.needsUpdate = this.m.geometry.attributes.t.needsUpdate = true;
  }
}

export class Spray {
  constructor(scene, n = 900) {
    this.n = n; this.k = 0; this.v = new Float32Array(n * 3); this.life = new Float32Array(n); this.max = new Float32Array(n).fill(1);
    this.g = buf({ position: [new Float32Array(n * 3), 3], tint: [new Float32Array(n * 3), 3], a: [new Float32Array(n * 2), 2] });
    this.m = pts(this.g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...airUniforms(), uH: view.h },
      vertexShader: 'attribute vec3 tint; attribute vec2 a; uniform float uH; varying vec3 vC, vP; varying float vA; void main() { vC = tint; vP = position; vA = a.x; vec4 m = viewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * m; gl_PointSize = a.x > 0.0 ? clamp(a.y * uH / max(-m.z, 0.3), 1.0, 90.0) : 0.0; }',
      fragmentShader: `${AIR} varying vec3 vC, vP; varying float vA; void main() { float d = length(gl_PointCoord - 0.5) * 2.0; float s = smoothstep(1.0, 0.1, d); vec3 V = normalize(vP - cameraPosition); vec3 c = vC.r > 1.5 ? vC : vC * (mix(uHorizon, uZenith, 0.4) * 0.9 + uSunCol * (0.22 + 0.8 * pow(max(dot(V, uSun), 0.0), 4.0)) + fires(vP, vec3(0.0, 1.0, 0.0)) * 0.8); gl_FragColor = vec4(c, s * min(vA, 1.0) * (vC.r > 1.5 ? 1.0 : 0.55)); }` }));
    this.m.renderOrder = 60; scene.add(this.m);
  }
  add(x, y, z, vx, vy, vz, life, size, c) { const i = (this.k = (this.k + 1) % this.n); this.g.attributes.position.setXYZ(i, x, y, z); this.v.set([vx, vy, vz], i * 3); this.life[i] = this.max[i] = life; this.g.attributes.tint.setXYZ(i, c[0], c[1], c[2]); this.g.attributes.a.setXY(i, 1, size); }
  burst(x, y, z, n, v, c, size = 0.12, life = 0.9, up = 0.6) { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, s = v * (0.3 + Math.random()); this.add(x, y, z, Math.cos(a) * s, v * up * (0.3 + Math.random()), Math.sin(a) * s, life * (0.5 + Math.random()), size * (0.5 + Math.random()), c); } }
  update(dt) { const p = this.g.attributes.position.array, a = this.g.attributes.a.array, v = this.v; for (let i = 0; i < this.n; i++) { if (this.life[i] <= 0) { a[i * 2] = 0; continue; } this.life[i] -= dt; const j = i * 3; v[j + 1] -= 9 * dt; const k = 1 - 1.6 * dt; v[j] *= k; v[j + 1] *= k; v[j + 2] *= k; p[j] += v[j] * dt; p[j + 1] += v[j + 1] * dt; p[j + 2] += v[j + 2] * dt; a[i * 2] = Math.max(0, this.life[i] / this.max[i]); } this.g.attributes.position.needsUpdate = this.g.attributes.a.needsUpdate = this.g.attributes.tint.needsUpdate = true; }
}
