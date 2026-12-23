// The morning after: a hatch cover on grey water, a woman in a rowing boat, and then the mountain.
import * as T from '../vendor/three.module.js';
import { Crew, pose } from './crew.js';
import { halfWidth } from './boat.js';
import { AIR, airU } from './air.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, Y = V(0, 1, 0), m4 = new T.Matrix4();
const frame = (u, f) => { const g = V().copy(f).addScaledVector(u, -f.dot(u)).normalize(), s = V().crossVectors(u, g); return new T.Quaternion().setFromRotationMatrix(m4.makeBasis(s, u, g)); };
const GREY = { day: .02, storm: 1, sky: .4, haze: 4.2, fog: 150, low: [.40, .43, .45], top: [.30, .33, .355], sun: [.24, .235, .21], dir: [.35, .55, .6], env: 1.0, expo: .98, key: .22 };
export { GREY };

// A belt of cloud halfway up, so that the top stands above it. Two long sheets of soft noise in front of the slopes.
function belt(sea) {
  const c = V(sea[0], 0, sea[1]), d = V(-160, 0, -280).sub(c).setY(0).normalize(), n = 2, g = new T.PlaneGeometry(1, 1), m = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...airU(), uK: { value: 0 } }, vertexShader: 'varying vec2 q; varying vec3 w; varying float i; void main() { q = uv; i = float(gl_InstanceID); vec4 p = instanceMatrix * vec4(position, 1.); w = p.xyz; gl_Position = projectionMatrix * viewMatrix * p; }',
    fragmentShader: `varying vec2 q; varying vec3 w; varying float i; uniform float uK; ${AIR}
float h2(vec2 p) { vec3 a = fract(vec3(p.xyx) * .1031); a += dot(a, a.yzx + 33.33); return fract((a.x + a.y) * a.z); } float vn(vec2 p) { vec2 a = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h2(a), h2(a + vec2(1, 0)), f.x), mix(h2(a + vec2(0, 1)), h2(a + vec2(1, 1)), f.x), f.y); }
float fb(vec2 p) { return vn(p) * .5 + vn(p * 2.1 + 7.) * .26 + vn(p * 4.3 + 3.) * .14 + vn(p * 9.1) * .07 + vn(p * 19.) * .03; }
void main() { vec2 p = vec2(q.x * 9. + i * 31. + uTime * .012, q.y * 2.1); p.y += fb(p * .8 + 4.) * .7; float n = fb(p), e = fb(p + vec2(.10, .16)); float y = q.y - .42 + (fb(vec2(p.x * .55, i)) - .5) * .42; float a = smoothstep(.30, .02, abs(y) - .02) * smoothstep(.30, .62, n + .16) * smoothstep(0., .14, q.x) * smoothstep(1., .86, q.x) * smoothstep(0., .16, q.y) * smoothstep(1., .82, q.y);
  vec3 c = skyLight(vec3(0., .8, .4)) * .62 + uSunCol * (.05 + .13 * clamp((n - e) * 5. + .55, 0., 1.)); gl_FragColor = vec4(inHaze(c, cameraPosition, w), a * .86 * uK); }` });
  const o = new T.InstancedMesh(g, m, n), M = new T.Matrix4(), Q = new T.Quaternion().setFromUnitVectors(V(0, 0, 1), V(-d.x, 0, -d.z)); for (let i = 0; i < n; i++) { const r = [880, 790][i], p = c.clone().addScaledVector(d, r); p.y = [176, 128][i]; M.compose(p, Q, V(1500, [118, 74][i], 1)); o.setMatrixAt(i, M); } o.frustumCulled = false; o.renderOrder = 4; return o;
}

// Marta's boat: the same kind of boat as Dad's, green, with oars and no mast.
export function rowboat(o) { const B = o.b; B.hue.set(.115, .20, .135); B.mast.visible = B.lamp.g.visible = false; B.furled = true; B.rest = B.held = null; B.lamp.lit = 0; B.lampLit = 0; B.steer = 0; B.bilge = -.2; B.wet = .30; for (const c of o.cargo) c.visible = false; o.oars = [1, -1].map(s => { const g = new T.Group(), m = B.make('oar'); m.position.z = .70; g.add(m); g.rotation.order = 'YXZ'; B.g.add(g); return { g, s, p: V(s * (halfWidth(-.45, .72) + .015), .83, -.45), hand: V() }; }); o.stroke = 0; }
// One pull is 2.9 seconds: blades in, lean back, blades out, forward again. k: 0 oars resting, 1 rowing.
export function row(o, dt, k = 1) {
  const c = o.stroke = (o.stroke + dt / 2.9 * (.15 + .85 * k)) % 1, pull = c < .42, q = pull ? sm(0, .42, c) : 1 - sm(.47, .98, c), wetB = pull ? sm(0, .05, c) * (1 - sm(.37, .42, c)) : 0, sweep = lerp(.52, -.50, q) * lerp(.4, 1, k), dip = lerp(.19, .405, wetB) + .02 * Math.sin(o.t * 2); if (wetB > .5 && !o.inWater) { o.inWater = true; o.snd.slap(.35); o.snd.creak(.7); } if (wetB < .1) o.inWater = false;
  for (const a of o.oars) { a.g.position.copy(a.p); a.g.rotation.set(dip, a.s * (Math.PI / 2 - sweep), 0); a.g.children[0].rotation.z = pull ? 0 : a.s * 1.2 * sm(.42, .5, c) * (1 - sm(.9, 1, c)); a.hand.set(0, 0, -.80).applyEuler(a.g.rotation).add(a.p); }
  const h = i => { const a = o.oars[i ? 0 : 1], p = a.hand; return { p: [p.x, p.y - .02, p.z - .01], d: [a.s * -.35, .12, -.92], palm: [0, -1, -.15], pole: [a.s * .85, -.7, .35], curl: 1.2 }; };
  // she faces the stern, so her left hand is on the boat's right side
  const lean = lerp(.42, -.26, q); return pose({ hip: [0, .56, .10], yaw: Math.PI, lean, look: o.martaLook || [0, 1.1, -4], L: h(0), R: h(1), l: { p: [-.16, .06, -.52], pole: [-.12, .9, -.4] }, r: { p: [.16, .06, -.52], pole: [.12, .9, -.4] } });
}
const HD = V(.92, 0, .39).normalize(); // where the head points, lying on the boards
export function wakeIn(o) {
  const S = this.st, B = this.b, x = this.x; this.under = false; x.snd.under = false; this.fade = 1; S.scene.add(x.hero.root, B.g); this.dad.root.visible = false; this.hat.o.visible = true; this.hatIn = 'none'; S.scene.add(this.hat.o); if (!this.hatch) { this.hatch = B.make('hatch'); S.scene.add(this.hatch); this.drift = B.make('oar'); S.scene.add(this.drift); this.drift.visible = false; } S.spray.clear(); S.strikes.length = 0; S.flash = 0; S.bolt.m.visible = false; S.rainK = 0; S.homeK = 0; this.isles = 0; S.r.H = 0; S.set(-.22, 2.6); S.wyaw = 2.6; this.hue(GREY, 1); this.bake = true; this.windy = .12; this.shake = 0; if (!this.oars) rowboat(this); const m = this.marta; if (m && !this.mc) { S.scene.add(m.root); m.root.visible = true; this.mc = new Crew(m, B); this.mc.up = .5; } B.p.set(-7.6, 0, -8.4); B.yaw = 1.02; this.a.settle(); this.a.go = 1.5; this.a.v = 1.5; this.stroke = .30; if (this.mc) this.mc.snap(); this.lift = 0; x.hero.root.visible = true; for (let i = 0; i < 6; i++) S.tick(.1);
}
export function wakeUp(o, t, dt) {
  const S = this.st, B = this.b, x = this.x, h = x.hero; S.tick(dt); this.t += 0; this.fade = Math.max(1 - sm(.15, 2.2, t), sm(5.35, 5.8, t)); const up = this.in.up || this.in.hold; if (up || t > 3.6) o.got = o.got || t; const L = this.lift = lerp(this.lift, o.got ? 1 : 0, 1 - Math.exp(-dt * 1.7));
  // the boards and the body on them
  const y = S.height(0, 0), gx = (S.height(.5, 0) - S.height(-.5, 0)), gz = (S.height(0, .4) - S.height(0, -.4)) / .8, H = this.hatch; H.position.set(0, y + .015 - L * .02, 0); H.rotation.set(gz * .8 + .03 * Math.sin(this.t * .9), .1, -gx * .8 - .05 + .03 * Math.sin(this.t * .7)); H.updateMatrixWorld(); const q = H.quaternion, P = (a, b, c) => V(a, b, c).applyMatrix4(H.matrixWorld), D = (a, b, c) => V(a, b, c).applyQuaternion(q); const br = Math.sin(this.t * 1.7) * .008, u = D(HD.x, .10, HD.z).normalize(), side = V().crossVectors(Y, u).normalize(), at = (f, h_, s) => P(-.12 + HD.x * f, h_, HD.z * f - .05).addScaledVector(side, s);
  const cu = V().copy(u).applyAxisAngle(side, -.16 - .40 * L - br), down = V(0, -1, 0), look = V().copy(side).multiplyScalar(-1 + L * .55).addScaledVector(u, .16 + L * .9).addScaledVector(Y, .06 + L * .30); const fist = at(.52, .085, -.36), far = at(.40, .055 + L * .02, .40);
  h.pose({ hip: at(-.30, .055 + br, 0), hipQ: frame(V().copy(u).addScaledVector(Y, .10).normalize(), down), chestQ: frame(cu, down), head: look, hands: [{ p: far, dir: V().copy(u).addScaledVector(side, .3).normalize(), palm: down, pole: V().copy(side).addScaledVector(Y, .35), curl: .55, grip: .62 }, { p: fist, dir: V().copy(u).addScaledVector(side, .10).addScaledVector(Y, -.10).normalize(), palm: down, pole: V().copy(side).multiplyScalar(-1).addScaledVector(Y, .30), curl: 1.35, grip: .62 }], feet: [-1, 1].map(s => ({ p: at(-1.16, -.30 - .04 * Math.sin(this.t * .8 + s), s * .12), toe: V().copy(u).multiplyScalar(-1).addScaledVector(Y, -.35), up: V().copy(u).multiplyScalar(-.3).addScaledVector(Y, .9), pole: V(0, -1, 0) })).reverse() });
  this.hat.o.position.copy(fist).addScaledVector(u, .075).addScaledVector(Y, -.005); this.hat.o.quaternion.setFromEuler(new T.Euler(1.1, .4, .5)).premultiply(q); this.hat.o.scale.set(1, .8, 1);
  // she comes out of the fog
  const slow = sm(3.4, 5.2, t); this.a.go = lerp(1.5, .5, slow); B.yaw += dt * .10 * sm(1.5, 4, t); this.a.step(dt); B.t += dt; B.g.updateMatrixWorld(true); this.martaLook = [-1.5, .7, 1.6]; if (this.mc) { this.mc.go(row(this, dt, 1 - slow * .8), 14); this.mc.update(dt); } B.rig(dt); B.furl.visible = false; B.lamp.g.visible = false; this.snd.update(dt, .04, .12, 0, 0); this.ask(t > 2.2 && !o.got && t < 5 ? 'shore' : null, 0, 'up');
  const e = this.e, n = this.t, m = this.calm ? .3 : 1; e.u.set(.10 * (1 - L) + .02 * Math.sin(n * .7) * m, 1, 0).normalize(); e.p.set(1.18 - .10 * t * .12, .36 + .05 * L + y + .02 * Math.sin(n * .8) * m, 1.62 - .03 * t); e.p.y = Math.max(e.p.y, S.height(e.p.x, e.p.z) + .16); e.t.set(-.06 - .08 * L, .22 + y * .8 + .10 * L, -.5); this.fov = 40; this.lum = 1;
  if (t >= 5.85) { this.in2 = true; o.up = roadUp; o.t0 = t; roadIn.call(this, o); }
}
// In Marta's boat, in the real world, under the real mountain.
function roadIn(o) {
  const { x } = this, B = this.b, S = x.scene; this.world = true; this.cut = true; x.cam.up.set(0, 1, 0); S.add(x.hero.root, this.hat.o, B.g); if (this.marta) S.add(this.marta.root); this.wearIn(S, true); B.scene = S; B.ride = false; B.at(this.sea[0], this.sea[1], Math.atan2(-160 - this.sea[0], -280 - this.sea[1]), .10); this.hatch.visible = false; this.hat.o.scale.set(1, 1, 1); this.me.b = B; this.me.snap(); this.me.up = .6; this.me.rate = 5; if (this.mc) this.mc.snap(); this.martaLook = [.05, 1.15, -1.9]; x.trees(true); x.day(.035); this.mist = .62; this.free = true; S.add(this.belt = belt(this.sea)); look0.call(this);
}
function look0() { const e = this.x.eye; e.fov = 40; }
export function roadUp(o, t, dt) { road.call(this, t - (o.t0 || 0), dt); this.fade = 1 - sm(.1, 1.1, t - o.t0); }
export function titleUp(o, t, dt) { road.call(this, t + 5.2, dt); this.fade = 0; if (t > 2.3) this.name.classList.add('on'); }
function road(t, dt) {
  const { x } = this, B = this.b, n = this.t; B.update(dt, .75 + .35 * Math.cos((this.stroke - .2) * 6.28)); B.furl.visible = false; B.lamp.g.visible = false; if (this.mc) { this.mc.go(row(this, dt, .9), 14); this.mc.update(dt); } this.snd.update(dt, .03, .15, 0, 0);
  const up = sm(3.6, 8.0, t), sh = Math.sin(n * 23) * .003 * Math.max(0, Math.sin(n * .9)); const hold = (s) => ({ p: [.0 + s * .055 + sh, .80, -1.60], d: [-s * .75, .30, .45], palm: [-s * .5, .55, -.4], pole: [s * .8, -.9, -.1], curl: 1.05 }); this.me.go(pose({ hip: [0, .56, -1.90], yaw: 0, lean: lerp(.46, .20, up), twist: .06 * Math.sin(n * .4), look: [lerp(-.1, 0, up), lerp(.75, 2.6, up), lerp(-.7, 6, up)], L: hold(1), R: hold(-1), l: { p: [.13, .035, -1.38] }, r: { p: [-.13, .035, -1.42] } }), 3); this.me.update(dt);
  this.hat.o.position.copy(this.me.hand[0]).add(this.me.hand[1]).multiplyScalar(.5).addScaledVector(Y, .03); this.hat.o.quaternion.copy(B.g.quaternion).multiply(new T.Quaternion().setFromEuler(new T.Euler(.5, .5 + .1 * Math.sin(n), .1)));
  this.mist = lerp(.62, .07, sm(3.4, 9.5, t)); this.belt.material.uniforms.uK.value = sm(3.6, 6, t); const k = sm(3.4, 10.2, t), g = B.g, q0 = new T.Quaternion().setFromAxisAngle(Y, B.yaw), q = q0.clone().slerp(g.quaternion, .45), at = (a, b, c) => V(a, b, c).applyQuaternion(q).add(g.position), e = x.eye, m = this.calm ? .3 : 1; e.p.copy(at(.62 - .25 * k + .012 * Math.sin(n * 1.3) * m, 1.62 + .30 * k, -3.05 - .25 * k)); const a = at(-.02, 1.02, -.6), far = V(-160, 0, -280).sub(e.p).setY(0).normalize(), f = V().copy(a).sub(e.p).normalize(), hi = V().copy(far).addScaledVector(Y, lerp(.10, .292, k)).normalize(); f.lerp(hi, sm(3.2, 9.4, t)).normalize(); e.t.copy(e.p).addScaledVector(f, 20); e.fov = this.lens(lerp(44, 34, k));
}
