// The camera's lens: glow, light shafts, speed blur, colour and grain.
import * as THREE from '../vendor/three.module.js';
import { U, AIR, LAND, airU } from './air.js';
export const look = { expo: .62, warm: new THREE.Vector3(1.05, 1, .93), cool: new THREE.Vector3(.93, 1, 1.09), glow: 1, beam: 1, key: .3 };

const VS = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';

export class Post {
  constructor(renderer, quality) {
    this.r = renderer; this.q = quality;
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.quad.frustumCulled = false;
    this.scene = new THREE.Scene(); this.scene.add(this.quad);
    const mat = (fs, u) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false, toneMapped: false });
    this.down = mat(`varying vec2 vUv; uniform sampler2D t; uniform vec2 px; uniform float first;
      vec3 s(vec2 o) { vec3 c = texture2D(t, vUv + o * px).rgb; if (first > 0.5) { float m = max(c.r, max(c.g, c.b)); c *= smoothstep(1.05, 2.6, m); c = min(c, vec3(14.0)); c /= 1.0 + 0.05 * m; } return c; }
      void main() { vec3 c = s(vec2(0.0)) * 0.25 + (s(vec2(-1.0, -1.0)) + s(vec2(1.0, -1.0)) + s(vec2(-1.0, 1.0)) + s(vec2(1.0, 1.0))) * 0.125 + (s(vec2(-2.0, 0.0)) + s(vec2(2.0, 0.0)) + s(vec2(0.0, 2.0)) + s(vec2(0.0, -2.0))) * 0.0625; gl_FragColor = vec4(c, 1.0); }`,
      { t: { value: null }, px: { value: new THREE.Vector2() }, first: { value: 0 } });
    this.up = mat(`varying vec2 vUv; uniform sampler2D t, u; uniform vec2 px; uniform float k;
      void main() { vec3 c = vec3(0.0); for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) c += texture2D(t, vUv + vec2(float(i), float(j)) * px).rgb * (i == 0 ? 2.0 : 1.0) * (j == 0 ? 2.0 : 1.0);
        gl_FragColor = vec4(texture2D(u, vUv).rgb + c / 16.0 * k, 1.0); }`,
      { t: { value: null }, u: { value: null }, px: { value: new THREE.Vector2() }, k: { value: 1 } });
    // Rays around the sun come from the sky alone: a glittering sea drew a pale column over the ground in front of it.
    this.rays = mat(`varying vec2 vUv; uniform sampler2D t, dep; uniform vec2 sun; uniform float k;
      void main() { vec2 d = (sun - vUv) / 26.0 * 0.92; vec2 p = vUv + d * fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453); vec3 c = vec3(0.0); float w = 1.0;
        for (int i = 0; i < 26; i++) { vec2 q = clamp(p, 0.002, 0.998); if (texture2D(dep, q).r > .99999) c += min(texture2D(t, q).rgb, vec3(5.0)) * w; w *= 0.945; p += d; } gl_FragColor = vec4(c / 26.0 * k, 1.0); }`,
      { t: { value: null }, dep: { value: null }, sun: { value: new THREE.Vector2() }, k: { value: 1 } });
    this.final = mat(`varying vec2 vUv; uniform sampler2D t, b, g, soft, dep, occ, beam; uniform sampler2D lum; uniform float key, fine, focus, dof, near, far; uniform float expo, time, speed, fade, white, flash, aspect; uniform vec3 warm, cool, fadeCol; uniform vec2 px;
      vec3 aces(vec3 v) { v = mat3(0.59719, 0.07600, 0.02840, 0.35458, 0.90834, 0.13383, 0.04823, 0.01566, 0.83777) * v; vec3 a = v * (v + 0.0245786) - 0.000090537, q = v * (0.983729 * v + 0.4329510) + 0.238081;
        return clamp(mat3(1.60475, -0.10208, -0.00327, -0.53108, 1.10813, -0.07276, -0.07367, -0.00605, 1.07602) * (a / q), 0.0, 1.0); }
      void main() {
        vec2 c = vUv - 0.5; float r2 = dot(c, c); vec3 col = vec3(0.0);
        float blur = speed * smoothstep(0.03, 0.42, r2);
        if (blur > 0.002) { float j = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233)) + time) * 43758.5453); for (int i = 0; i < 8; i++) { col += texture2D(t, vUv - c * blur * 0.11 * ((float(i) + j) / 8.0)).rgb; } col /= 8.0; }
        else col = texture2D(t, vUv).rgb;
        if (fine > .5 && blur < .01) { vec3 m = (texture2D(t, vUv + vec2(px.x, 0.)).rgb + texture2D(t, vUv - vec2(px.x, 0.)).rgb + texture2D(t, vUv + vec2(0., px.y)).rgb + texture2D(t, vUv - vec2(0., px.y)).rgb) * .25; float lc = dot(col, vec3(.2126, .7152, .0722)), lm = dot(m, vec3(.2126, .7152, .0722)), d = clamp((lc - lm) * .32, -.12 * (lm + .05), .3 * (lm + .05)); col *= max(1. + d / max(lc, .002), .5); }
        if (dof > 0.001) { float z = texture2D(dep, vUv).r; z = near * far / max(far - z * (far - near), 0.0001); float co = clamp(abs(z - focus) / (focus * 0.55 + 0.6) - 0.25, 0.0, 1.0) * dof; col = mix(col, texture2D(soft, vUv).rgb, co); }
        float ca = 0.004 * speed; if (ca > .0002) { col.r = mix(col.r, texture2D(t, vUv - c * ca * r2 * 4.0).r, 0.6); col.b = mix(col.b, texture2D(t, vUv + c * ca * r2 * 4.0).b, 0.6); }
        if (fine > .5) { float a = texture2D(occ, vUv).r; col *= mix(vec3(a), vec3(1.), clamp(dot(col, vec3(.3)) * .5, 0., .5)); col += texture2D(beam, vUv).rgb; }
        col += texture2D(b, vUv).rgb * 0.16 + texture2D(g, vUv).rgb;
        col *= expo * (1.0 + flash) * clamp(pow(key / max(texture2D(lum, vec2(.5)).r, .001), .5), .8, 2.25);
        float l = dot(col, vec3(0.2126, 0.7152, 0.0722)); col *= mix(cool, warm, smoothstep(0.02, 0.75, l));
        col = aces(col * 1.12);
        l = dot(col, vec3(0.2126, 0.7152, 0.0722)); col = mix(vec3(l), col, 1.12);
        col *= 1.0 - 0.42 * smoothstep(0.14, 0.66, r2);
        col = pow(max(col, 0.0), vec3(1.0 / 2.2));
        float n = fract(sin(dot(gl_FragCoord.xy + fract(time) * 91.0, vec2(12.9898, 78.233))) * 43758.5453) - 0.5; col += n * 0.022;
        col = mix(col, fadeCol, fade);
        gl_FragColor = vec4(col, 1.0);
      }`,
      { t: { value: null }, b: { value: null }, g: { value: null }, soft: { value: null }, dep: { value: null }, occ: { value: null }, beam: { value: null }, fine: { value: 0 }, lum: { value: null }, key: { value: .3 }, focus: { value: 5 }, dof: { value: 0 }, near: { value: 0.1 }, far: { value: 100 }, expo: { value: 1 }, time: { value: 0 }, speed: { value: 0 }, fade: { value: 0 }, white: { value: 0 }, flash: { value: 0 }, aspect: { value: 1 }, warm: { value: look.warm }, cool: { value: look.cool }, fadeCol: { value: new THREE.Color(0, 0, 0) }, px: { value: new THREE.Vector2() } });
    // The eye gets used to the dark: a single dot remembers how bright the view has been.
    this.eyeM = mat(`varying vec2 vUv; uniform sampler2D t, was; uniform float k; void main() { float s = 0., w = 0.; for (int j = 0; j < 9; j++) for (int i = 0; i < 12; i++) { vec2 u = (vec2(float(i), float(j)) + .5) / vec2(12., 9.); vec3 c = min(texture2D(t, u).rgb, vec3(4.)); float g = exp(-dot(u - .5, u - .5) * 3.); s += log(dot(c, vec3(.2126, .7152, .0722)) + .004) * g; w += g; } gl_FragColor = vec4(mix(texture2D(was, vec2(.5)).r, exp(s / w), k), 0., 0., 1.); }`, { t: { value: null }, was: { value: null }, k: { value: 1 } }); this.e1 = new THREE.WebGLRenderTarget(1, 1, { type: THREE.HalfFloatType, depthBuffer: false }); this.e2 = this.e1.clone(); this.first = true;
    this.sun = new THREE.Vector3(); this.inv = new THREE.Matrix4(); if (!quality.shade) return;
    // Soft shading where things touch: how much of the sky each point can see, read from the depth picture.
    this.occ = mat(`varying vec2 vUv; uniform sampler2D dep; uniform float near, far; uniform vec2 px, tan2;
      float zAt(vec2 u) { float z = texture2D(dep, u).r; return near * far / max(far - z * (far - near), 0.0001); }
      vec3 at(vec2 u) { float z = zAt(u); return vec3((u * 2. - 1.) * tan2 * z, -z); }
      void main() { vec3 p = at(vUv); float z = -p.z; if (z > 170.) { gl_FragColor = vec4(1., z, 0., 1.); return; } vec3 r = at(vUv + vec2(px.x, 0.)), l = at(vUv - vec2(px.x, 0.)), t = at(vUv + vec2(0., px.y)), b = at(vUv - vec2(0., px.y)); vec3 dx = abs(r.z - p.z) < abs(l.z - p.z) ? r - p : p - l, dy = abs(t.z - p.z) < abs(b.z - p.z) ? t - p : p - b; vec3 n = normalize(cross(dx, dy));
        float q = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), o = 0., w = 0.; float R = mix(.55, 2.6, smoothstep(3., 60., z)); vec2 rs = min(R / (tan2 * z) * .5, vec2(.16));
        for (int i = 0; i < 14; i++) { float a = (float(i) + q) * 2.39996, k = sqrt((float(i) + .5) / 14.); vec3 s = at(vUv + vec2(cos(a), sin(a)) * k * rs) - p; float d = length(s) + .0001, c = max(dot(n, s / d) - .1, 0.); o += c * smoothstep(R * 1.6, R * .4, d); w += 1.; }
        gl_FragColor = vec4(mix(clamp(1. - o / w * 1.75, 0., 1.), 1., smoothstep(90., 170., z)), z, 0., 1.); }`, { dep: { value: null }, near: { value: .1 }, far: { value: 100 }, px: { value: new THREE.Vector2() }, tan2: { value: new THREE.Vector2() } });
    this.even = mat(`varying vec2 vUv; uniform sampler2D t; uniform vec2 px; void main() { vec4 c = texture2D(t, vUv); float s = 0., w = 0.; for (int j = -2; j < 2; j++) for (int i = -2; i < 2; i++) { vec4 q = texture2D(t, vUv + (vec2(float(i), float(j)) + .5) * px); float k = exp(-abs(q.g - c.g) / (c.g * .04 + .05)); s += q.r * k; w += k; } gl_FragColor = vec4(s / max(w, .001), c.g, 0., 1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() } });
    // Read the depth in the middle of its own dot: on the border between two the rounding tilted flat water and floors in bands.
    this.occ.fragmentShader = this.occ.fragmentShader.replace('vec3 at(vec2 u) {', 'vec3 at(vec2 u) { vec2 S = vec2(textureSize(dep, 0)); u = (floor(u * S) + .5) / S;');
    // Where nothing around is equally far (a crest against the sky) keep the value: dividing by nothing drew black dashes along the horizon.
    this.even.fragmentShader = this.even.fragmentShader.replace('s / max(w, .001)', 'w < .01 ? c.r : s / w');
    // Sunbeams: walk along each line of sight and ask at every step whether the trees let the sun through.
    this.beam = mat(AIR + LAND + `varying vec2 vUv; uniform sampler2D dep; uniform mat4 inv; uniform vec3 eye; uniform float thick, clear; void main() { float z = texture2D(dep, vUv).r; vec4 q = inv * vec4(vUv * 2. - 1., z * 2. - 1., 1.); vec3 p = q.xyz / q.w, d = p - eye; float l = length(d); d /= l; l = min(l, 105.); float j = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), c = dot(d, uSun), ph = .06 + .94 * pow(max(.5 + .5 * c, 0.), 9.) * .62 + pow(max(c, 0.), 40.) * .5, s = 0., k = 0., g = 0., gw = 0.;
        for (int i = 0; i < 22; i++) { float a = (float(i) + j) / 22., t = l * a * a, dt = l * (2. * a) / 22.; vec3 w = eye + d * t; float h = exp(-max(w.y - eye.y + 1.5, -6.) * .055), v = sunOn(faceAt(w.xz).b); vec3 cq = (uCanM * vec4(w, 1.)).xyz; vec2 e = abs(cq.xy - .5); if (max(e.x, e.y) < .5) { v *= mix(1., textureLod(uCan, cq, 0.), uCanK); if ((i & 1) == 0) { float q2 = float(i) * 2.4 + j * 6.28, r2 = .012 + .05 * fract(float(i) * .618 + j), w2 = exp(-t * .03); g += (1. - textureLod(uCan, cq + vec3(cos(q2) * r2, sin(q2) * r2, 0.), 0.)) * w2 * uCanK; gw += w2; } } s += v * h * dt * exp(-t * .012); }
        // Beams need something that breaks the light. Over open water, meadows and snow there is only clear air.
        s *= mix(clear, 1., smoothstep(.02, .30, g / max(gw, .5))); gl_FragColor = vec4(min(uSunCol * s * ph * thick, vec3(3.)), 1.); }`, { ...airU(), dep: { value: null }, inv: { value: this.inv }, eye: { value: new THREE.Vector3() }, thick: { value: .01 }, clear: { value: .1 } });
    this.mist = mat(`varying vec2 vUv; uniform sampler2D t; uniform vec2 px; void main() { vec3 s = vec3(0.); float w = 0.; for (int j = -2; j <= 2; j++) for (int i = -2; i <= 2; i++) { float k = exp(-float(i * i + j * j) * .22); s += texture2D(t, vUv + vec2(float(i), float(j)) * px).rgb * k; w += k; } gl_FragColor = vec4(s / w, 1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() } });
  }

  size(w, h) {
    const rt = (W, H, o = {}) => new THREE.WebGLRenderTarget(Math.max(2, W | 0), Math.max(2, H | 0), { type: THREE.HalfFloatType, depthBuffer: false, ...o });
    if (this.main && this.main.depthTexture) this.main.depthTexture.dispose();
    for (const t of [this.main, this.ray, this.s1, this.s2, this.s3, this.o1, this.o2, this.b1, this.b2, ...(this.d || []), ...(this.u || [])]) if (t) t.dispose();
    this.main = rt(w, h, { depthBuffer: true, samples: this.q.msaa, depthTexture: new THREE.DepthTexture(w | 0, h | 0, THREE.UnsignedIntType) });
    this.s1 = rt(w / 2, h / 2); this.s2 = rt(w / 4, h / 4); this.s3 = rt(w / 4, h / 4);
    this.d = []; this.u = [];
    for (let i = 0; i < this.q.bloom; i++) { const s = 2 ** (i + 1); this.d.push(rt(w / s, h / s)); if (i < this.q.bloom - 1) this.u.push(rt(w / s, h / s)); }
    this.ray = rt(w / 4, h / 4); this.w = w; this.h = h; if (this.occ) { this.o1 = rt(w / 2, h / 2); this.o2 = rt(w / 2, h / 2); this.b1 = rt(w / 3, h / 3); this.b2 = rt(w / 3, h / 3); }
  }

  pass(mat, target) { this.quad.material = mat; this.r.setRenderTarget(target); this.r.render(this.scene, this.cam); }

  render(scene, camera, o = {}) {
    const { r, d, u } = this;
    r.setRenderTarget(this.main); r.clear(); r.render(scene, camera);
    let src = this.main.texture, w = this.w, h = this.h;
    d.forEach((t, i) => { this.down.uniforms.t.value = src; this.down.uniforms.px.value.set(1 / w, 1 / h); this.down.uniforms.first.value = i ? 0 : 1; this.pass(this.down, t); src = t.texture; w = t.width; h = t.height; });
    for (let i = d.length - 2; i >= 0; i--) { this.up.uniforms.t.value = src; this.up.uniforms.u.value = d[i].texture; this.up.uniforms.px.value.set(1 / w, 1 / h); this.up.uniforms.k.value = 1.0; this.pass(this.up, u[i]); src = u[i].texture; w = u[i].width; h = u[i].height; }
    this.sun.copy(U.uSun.value).multiplyScalar(1000).add(camera.position).project(camera);
    const ahead = this.sun.z < 1 ? Math.max(0, 1 - Math.max(0, Math.max(Math.abs(this.sun.x), Math.abs(this.sun.y)) - 0.8) / 0.7) : 0;
    this.rays.uniforms.t.value = d[1].texture; this.rays.uniforms.dep.value = this.main.depthTexture; this.rays.uniforms.sun.value.set(this.sun.x * 0.5 + 0.5, this.sun.y * 0.5 + 0.5); this.rays.uniforms.k.value = U.uSub.value.x > .5 ? 0 : 0.30 * ahead * look.glow;
    this.pass(this.rays, this.ray);
    { const q = this.eyeM.uniforms; q.t.value = this.main.texture; q.was.value = this.e1.texture; q.k.value = this.first || o.cut ? 1 : Math.min(1, (o.dt || 0) * 1.1); this.first = false; this.pass(this.eyeM, this.e2); [this.e1, this.e2] = [this.e2, this.e1]; this.final.uniforms.lum.value = this.e1.texture; this.final.uniforms.key.value = look.key; }
    const f = this.final.uniforms; f.dof.value = o.dof || 0; f.fine.value = this.occ ? 1 : 0;
    if (this.occ) { const a = this.occ.uniforms, ty = Math.tan(camera.fov * Math.PI / 360); a.dep.value = this.main.depthTexture; a.near.value = camera.near; a.far.value = camera.far; a.px.value.set(1 / this.w, 1 / this.h); a.tan2.value.set(ty * camera.aspect, ty); this.pass(this.occ, this.o1); this.even.uniforms.t.value = this.o1.texture; this.even.uniforms.px.value.set(1 / this.o1.width, 1 / this.o1.height); this.pass(this.even, this.o2); f.occ.value = this.o2.texture;
      const b = this.beam.uniforms; b.dep.value = this.main.depthTexture; this.inv.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse).invert(); b.eye.value.copy(camera.position); b.clear.value = Math.min(1, .07 + .5 * (o.air || 0)); b.thick.value = U.uSub.value.x > .5 ? 0 : .0085 * look.beam * (1 + (o.air || 0)); this.pass(this.beam, this.b1); const m = this.mist.uniforms; m.t.value = this.b1.texture; m.px.value.set(1.3 / this.b1.width, 1.3 / this.b1.height); this.pass(this.mist, this.b2); f.beam.value = this.b2.texture; f.px.value.set(1 / this.w, 1 / this.h); }
    if (o.dof) { const q = this.down.uniforms; q.first.value = 0; q.t.value = this.main.texture; q.px.value.set(1 / this.w, 1 / this.h); this.pass(this.down, this.s1); q.t.value = this.s1.texture; q.px.value.set(2 / this.w, 2 / this.h); this.pass(this.down, this.s2); q.t.value = this.s2.texture; q.px.value.set(4 / this.w, 4 / this.h); this.pass(this.down, this.s3); f.soft.value = this.s3.texture; f.dep.value = this.main.depthTexture; f.focus.value = o.focus || 5; f.near.value = camera.near; f.far.value = camera.far; }
    f.t.value = this.main.texture; f.b.value = src; f.g.value = this.ray.texture; f.expo.value = look.expo; f.time.value = U.uTime.value % 100;
    f.speed.value = o.speed || 0; f.fade.value = o.fade || 0; f.flash.value = o.flash || 0; if (o.fadeCol) f.fadeCol.value.copy(o.fadeCol);
    this.pass(this.final, null);
  }
}
