// Little lights that rise from things you can pick up, so that they are easy to see from far down the trail.
// The glow lies flat towards you and is drawn a little in front of the ground, or the ground would cut it off in a straight line.
import * as T from '../vendor/three.module.js';
export const TINT = { glass: [.35, 1, .86], feather: [.85, .93, 1], quartz: [.8, .72, 1], wood: [1, .74, .4], berry: [1, .66, .3], mush: [1, .78, .5], acorn: [1, .8, .42], coin: [1, .82, .36], peg: [1, .68, .38], meat: [1, .7, .45], rare: [1, .9, .62] };
const PER = 15, MAX = 40; // the first two are the soft glow on the ground and the star, the others are sparks
export class Motes {
  constructor(scene) {
    const n = MAX * PER, g = new T.BufferGeometry(), s = new Float32Array(n * 4); for (let i = 0; i < n; i++) s.set([i % PER, Math.random(), Math.random(), Math.random()], i * 4);
    this.P = new T.BufferAttribute(new Float32Array(n * 3), 3); this.C = new T.BufferAttribute(new Float32Array(n * 4), 4); g.setAttribute('position', this.P); g.setAttribute('s', new T.BufferAttribute(s, 4)); g.setAttribute('c', this.C); this.u = { t: { value: 0 }, px: { value: 600 }, k: { value: 1 } };
    this.o = new T.Points(g, new T.ShaderMaterial({ uniforms: this.u, transparent: true, depthWrite: false, blending: T.AdditiveBlending, vertexShader: `uniform float t, px, k; attribute vec4 s, c; varying vec4 vC; varying float vK; void main() { vec3 p = position; float size, a, big = c.a; if (s.x < .5) { p.y += .24 * big; size = 1.3 * big; a = .5 + .12 * sin(t * 1.7 + position.x); vK = 0.; } else if (s.x < 1.5) { p.y += .24 * big; size = .95 * big; a = pow(.5 + .5 * sin(t * 1.9 + position.x * 3.7 + position.z), 3.) * 1. + .4; vK = 1.; }
      else { float f = fract(t * (.13 + .12 * s.y) + s.z), w = s.w * 6.283 + t * (s.y - .5) * 1.7 + f * 2.2, r = (.14 + .4 * s.y) * big * (.6 + f * .7); p += vec3(sin(w) * r, .04 + f * (.95 + .85 * s.w) * (.5 + .5 * big), cos(w) * r); size = .1 + .1 * s.y; a = sin(f * 3.1416) * (.55 + .45 * sin(t * (3. + 5. * s.w) + s.z * 40.)); vK = 2.; }
      vec4 v = modelViewMatrix * vec4(p, 1.); float d = -v.z; a *= smoothstep(64., 42., d) * smoothstep(.5, 1.6, d) * k; size = size * px / max(d, .1); if (vK > 1.5) size = clamp(size, 5.5 * px / 900., 15. * px / 900.); else if (vK > .5) size = max(size, 24. * px / 900.); vC = vec4(c.rgb, a); gl_PointSize = min(size, 260.); gl_Position = projectionMatrix * v; if (vK < 1.5) { vec4 n = projectionMatrix * vec4(v.xyz * (1. - min(.6, .16 + .5 * big / max(d, .1))), 1.); gl_Position.z = n.z / n.w * gl_Position.w; } if (a < .004) gl_Position = vec4(2., 2., 2., 1.); }`,
      fragmentShader: 'varying vec4 vC; varying float vK; void main() { vec2 p = gl_PointCoord * 2. - 1.; if (vK < .5 && p.y > 0.) p.y *= 2.1; float r = length(p), b = max(0., 1. - r), s; vec3 c = vC.rgb; if (vK < .5) s = b * b * (.35 + .65 * b) * smoothstep(.75, -.1, p.y); else if (vK < 1.5) { s = max(0., 1. - abs(p.x) * abs(p.y) * 30. - r) * .8 + exp(-r * r * 14.) * b; c = mix(c, vec3(1.), .35); } else { s = exp(-r * r * 5.) * b * 3.4; c = mix(c, vec3(1.), .5 * b * b); } gl_FragColor = vec4(c * s * vC.a * 1.7, 1.); }' }));
    this.o.frustumCulled = false; this.o.renderOrder = 6; scene.add(this.o); g.setDrawRange(0, 0);
  }
  // list: { x, y, z, tint, big }, the closest ones first when there are too many
  put(list) { let n = 0; for (const q of list) { if (n >= MAX) break; const c = TINT[q.tint] || TINT.rare; for (let i = 0; i < PER; i++) { const j = n * PER + i; this.P.setXYZ(j, q.x, q.y, q.z); this.C.setXYZW(j, c[0], c[1], c[2], q.big || 1); } n++; } this.P.needsUpdate = this.C.needsUpdate = true; this.o.geometry.setDrawRange(0, n * PER); }
  update(dt, px) { this.u.t.value += dt; this.u.px.value = px; }
  set visible(v) { this.o.visible = v; }
}
