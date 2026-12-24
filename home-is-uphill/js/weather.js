// Wind, rain, mist and snow that come and go through the day, the rainbow after rain and the northern lights.
import { ISLE } from './isle.js';
import * as T from '../vendor/three.module.js';
import { AIR, airU, U } from './air.js';
import { COVER, coverU } from './cover.js';
import { rng } from './world.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
// What this day brings. Sunset is always left alone. a, b: from and to, in the same units as the time of day.
export function plan(nights) {
  if (ISLE.plan) return ISLE.plan(nights, rng);
  if (nights === 0) return [{ k: 'wind', a: .4, b: .62, v: .6 }, { k: 'rain', a: 1.3, b: 1.68, v: .85 }];
  const r = rng(77 + nights * 131), out = [], add = (k, a, len, v) => out.push({ k, a, b: a + len, v }); if (r() < .5) add('mist', -.2, .34 + r() * .1, .7 + r() * .3); const n = r(); if (n < .5) add('rain', .3 + r() * .12, .26, .6 + r() * .4); else if (n < .85) add('wind', .3 + r() * .1, .36, .6 + r() * .4); if (r() < .62) add(r() < .55 ? 'rain' : 'wind', 1.32, .34, .7 + r() * .3); return out;
}
export function sky(list, day) { const o = { rain: 0, wind: 0, mist: 0, bow: 0, next: null }; for (const e of list) { const k = sm(e.a, e.a + .035, day) * (1 - sm(e.b - .04, e.b, day)); o[e.k] = Math.max(o[e.k], k * e.v); if (e.k === 'rain') { o.wind = Math.max(o.wind, k * e.v * .55); if (day < 1.2) o.bow = Math.max(o.bow, sm(e.b - .03, e.b + .01, day) * (1 - sm(e.b + .1, e.b + .16, day))); } if (day > e.a - .05 && day < e.a) o.next = e; } return o; }
const SAY = { rain: 'Dark clouds are coming in from the sea. It is going to rain.', snow: 'The clouds are low and grey. It is going to snow.', wind: 'The treetops are starting to move. Wind is on the way.', mist: '' };
const FALL = 10.5; // metres a second
export class Weather {
  constructor(scene, n = 1500) {
    this.rain = this.wind = this.mist = this.bow = this.wet = this.gust = this.gone = 0; this.g = { t: 8, st: 'calm' }; this.yaw = 1.19; this.n = -1; this.list = []; this.cover = null; const q = new T.InstancedBufferGeometry(), s = new Float32Array(n * 4); for (let i = 0; i < s.length; i++) s[i] = Math.random(); q.setAttribute('position', new T.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); q.setIndex([0, 1, 2, 0, 2, 3]); q.setAttribute('s', new T.InstancedBufferAttribute(s, 4)); q.instanceCount = n; this.u = { uC: { value: new T.Vector3() }, uK: { value: 0 }, uV: { value: new T.Vector3(3, -FALL, 1) }, uPx: { value: .001 }, uOff: { value: new T.Vector3() } };
    // Every drop is a short thin streak, as long as it falls while a picture is taken. s: where it is in the box, and a number of its own. Its light comes from the sky behind it, and from a fire close by.
    this.m = new T.Mesh(q, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { ...airU(), ...coverU, ...this.u }, vertexShader: '#define NODERIV\n' + AIR + COVER + `attribute vec4 s; uniform vec3 uC, uV, uOff; uniform float uK, uPx; varying vec2 vU; varying vec4 vC;
void main() { vec3 S = vec3(21., 13., 21.); float r1 = fract(s.w * 57.31), r2 = fract(s.w * 91.73), r3 = fract(s.w * 23.17); vec3 q = mod(s.xyz * S + uOff * (.86 + .28 * r1) - uC, S) - S * .5 + uC; vec3 e = q - cameraPosition; float l = length(e), a = step(s.w, uK) * smoothstep(10.4, 6.5, l) * smoothstep(.45, 1.7, l); e /= l;
 if (a > .003) { vec2 c = covOn(q, uV); if (c.x > .05) a = 0.; else if (c.y > .2) a *= step(r3, .3); }
 vU = position.xy; if (a <= .003) { gl_Position = vec4(2., 2., 2., 1.); vC = vec4(0.); return; }
 vec3 d = normalize(uV), r = normalize(cross(d, e)); float w = max(.0011, l * uPx * .85); q += d * (position.y - .5) * (.15 + .3 * r1) * (.8 + .35 * uK) + r * position.x * w;
 vec3 c = skyAt(normalize(vec3(e.x, max(e.y, 0.) * .5 + .3, e.z)), 5.) * .8 + skyLight(vec3(0., 1., 0.)) * .4 + uSunCol * (.05 + .3 * pow(max(dot(e, uSun), 0.), 6.)) + fireAt(q, -e) * .4; vC = vec4(c, a * (.3 + .7 * r2 * r2) * .62 * pow(min(1., .0024 / w), .3)); gl_Position = projectionMatrix * viewMatrix * vec4(q, 1.); }`, fragmentShader: 'varying vec2 vU; varying vec4 vC; void main() { float a = (1. - abs(vU.x)) * smoothstep(0., .35, vU.y) * smoothstep(1., .5, vU.y) * vC.a; if (a < .004) discard; gl_FragColor = vec4(vC.rgb, a); }' })); this.m.frustumCulled = false; this.m.renderOrder = 8; this.m.visible = false; scene.add(this.m);
  }
  // hold: 0 for scenes that need a clear sky. force: weather a wall asks for, { rain, wind }.
  update(dt, day, nights, y, hold, force) {
    if (nights !== this.n) { this.n = nights; this.list = plan(nights); this.said = null; } const o = force ? { rain: force.rain || 0, wind: force.wind || 0, mist: 0, bow: 0 } : hold ? { rain: 0, wind: 0, mist: 0, bow: 0 } : sky(this.list, day), k = 1 - Math.exp(-dt * (hold ? 2.2 : .7)); for (const f of ['rain', 'wind', 'mist', 'bow']) this[f] += ((o[f] || 0) - this[f]) * k; this.white = sm(285, 335, y); const wetTo = this.rain * (1 - this.white); this.wet += (wetTo - this.wet) * (1 - Math.exp(-dt * (wetTo > this.wet ? .25 : .05))); this.t = (this.t || 0) + dt; this.yaw = 1.19 + Math.sin(this.t * .05) * .3;
    let say = null; if (!hold && !force && o.next && this.said !== o.next) { this.said = o.next; say = SAY[o.next.k === 'rain' && this.white > .5 ? 'snow' : o.next.k]; }
    const g = this.g; g.t -= dt; if (this.wind < .3) { g.st = 'calm'; g.t = Math.max(g.t, 3); } else if (g.t <= 0) { if (g.st === 'calm') { g.st = 'warn'; g.t = this.early ? 3.4 : 1.7; } else if (g.st === 'warn') { g.st = 'blow'; g.t = 2.8; } else { g.st = 'calm'; g.t = 7 + Math.random() * 6; } } const to = g.st === 'blow' ? 1 : 0; this.gust += (to - this.gust) * (1 - Math.exp(-dt * (to ? 3.2 : 1.6))); this.aurora = (hold ? 0 : 1) * sm(1.98, 2.15, day) * (1 - Math.max(this.rain, this.mist)); return say || null;
  }
  clear() { this.rain = this.wind = this.gust = this.wet = this.mist = 0; }
  strike() { }
  get cloud() { return clamp(this.rain * 1.05 + this.mist * .35 + this.wind * .12, 0, 1); }
  // How fast the rain is blown sideways, and how far it leans because of that.
  get side() { return 1 + this.wind * 3.4 + this.gust * this.wind * 5.5; }
  get lean() { return this.side / FALL; }
  // After the light for this hour has been set.
  light(world, cam, dt, px) { const c = this.cloud, k = 1 - .93 * c; U.uAmb.value *= 1 + .22 * c; U.uSunCol.value.multiplyScalar(k); world.sun.color.multiplyScalar(k); U.uStorm.value = c; U.uHaze.value.z = 1 + this.rain * (2.6 + 5 * this.white) + this.mist * 30; U.uWind.value = 1 + this.wind * 1.5 + this.gust * this.wind * 3.2; U.uWet.value = this.wet; U.uBow.value = this.bow; U.uAur.value = this.aurora; const f = this.rain * (1 - this.white), u = this.u, w = this.side; if (this.cover && this.rain > .02) this.cover.update(cam.position); this.m.visible = f > .02 && U.uSub.value.x < .5; if (this.m.visible) { u.uK.value = f; u.uV.value.set(Math.sin(this.yaw) * w, -FALL, Math.cos(this.yaw) * w); u.uOff.value.addScaledVector(u.uV.value, dt); u.uC.value.copy(cam.position); u.uPx.value = px; } }
}
