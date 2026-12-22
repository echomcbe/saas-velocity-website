// The camera's lens: glow, light shafts, speed blur, colour and grain.
import * as THREE from '../vendor/three.module.js';
import { U } from './air.js';
export const look = { expo: .62, warm: new THREE.Vector3(1.05, 1, .93), cool: new THREE.Vector3(.93, 1, 1.09), glow: 1 };

const VS = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';

export class Post {
  constructor(renderer, quality) {
    this.r = renderer; this.q = quality;
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.quad.frustumCulled = false;
    this.scene = new THREE.Scene(); this.scene.add(this.quad);
    const mat = (fs, u) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false, toneMapped: false });
    this.down = mat(`varying vec2 vUv; uniform sampler2D t; uniform vec2 px; uniform float first;
      vec3 s(vec2 o) { vec3 c = texture2D(t, vUv + o * px).rgb; if (first > 0.5) { float m = max(c.r, max(c.g, c.b)); c *= smoothstep(0.75, 1.9, m); c = min(c, vec3(14.0)); c /= 1.0 + 0.05 * m; } return c; }
      void main() { vec3 c = s(vec2(0.0)) * 0.25 + (s(vec2(-1.0, -1.0)) + s(vec2(1.0, -1.0)) + s(vec2(-1.0, 1.0)) + s(vec2(1.0, 1.0))) * 0.125 + (s(vec2(-2.0, 0.0)) + s(vec2(2.0, 0.0)) + s(vec2(0.0, 2.0)) + s(vec2(0.0, -2.0))) * 0.0625; gl_FragColor = vec4(c, 1.0); }`,
      { t: { value: null }, px: { value: new THREE.Vector2() }, first: { value: 0 } });
    this.up = mat(`varying vec2 vUv; uniform sampler2D t, u; uniform vec2 px; uniform float k;
      void main() { vec3 c = vec3(0.0); for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) c += texture2D(t, vUv + vec2(float(i), float(j)) * px).rgb * (i == 0 ? 2.0 : 1.0) * (j == 0 ? 2.0 : 1.0);
        gl_FragColor = vec4(texture2D(u, vUv).rgb + c / 16.0 * k, 1.0); }`,
      { t: { value: null }, u: { value: null }, px: { value: new THREE.Vector2() }, k: { value: 1 } });
    this.rays = mat(`varying vec2 vUv; uniform sampler2D t; uniform vec2 sun; uniform float k;
      void main() { vec2 d = (sun - vUv) / 26.0 * 0.92; vec2 p = vUv + d * fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453); vec3 c = vec3(0.0); float w = 1.0;
        for (int i = 0; i < 26; i++) { c += min(texture2D(t, clamp(p, 0.002, 0.998)).rgb, vec3(5.0)) * w; w *= 0.945; p += d; } gl_FragColor = vec4(c / 26.0 * k, 1.0); }`,
      { t: { value: null }, sun: { value: new THREE.Vector2() }, k: { value: 1 } });
    this.final = mat(`varying vec2 vUv; uniform sampler2D t, b, g, soft, dep; uniform float focus, dof, near, far; uniform float expo, time, speed, fade, white, flash, aspect; uniform vec3 warm, cool, fadeCol; uniform vec2 px;
      vec3 aces(vec3 v) { v = mat3(0.59719, 0.07600, 0.02840, 0.35458, 0.90834, 0.13383, 0.04823, 0.01566, 0.83777) * v; vec3 a = v * (v + 0.0245786) - 0.000090537, q = v * (0.983729 * v + 0.4329510) + 0.238081;
        return clamp(mat3(1.60475, -0.10208, -0.00327, -0.53108, 1.10813, -0.07276, -0.07367, -0.00605, 1.07602) * (a / q), 0.0, 1.0); }
      void main() {
        vec2 c = vUv - 0.5; float r2 = dot(c, c); vec3 col = vec3(0.0);
        float blur = speed * smoothstep(0.03, 0.42, r2);
        if (blur > 0.002) { float j = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233)) + time) * 43758.5453); for (int i = 0; i < 8; i++) { col += texture2D(t, vUv - c * blur * 0.11 * ((float(i) + j) / 8.0)).rgb; } col /= 8.0; }
        else col = texture2D(t, vUv).rgb;
        if (dof > 0.001) { float z = texture2D(dep, vUv).r; z = near * far / max(far - z * (far - near), 0.0001); float co = clamp(abs(z - focus) / (focus * 0.55 + 0.6) - 0.25, 0.0, 1.0) * dof; col = mix(col, texture2D(soft, vUv).rgb, co); }
        float ca = 0.0016 + 0.004 * speed; col.r = mix(col.r, texture2D(t, vUv - c * ca * r2 * 4.0).r, 0.6); col.b = mix(col.b, texture2D(t, vUv + c * ca * r2 * 4.0).b, 0.6);
        col += texture2D(b, vUv).rgb * 0.16 + texture2D(g, vUv).rgb;
        col *= expo * (1.0 + flash);
        float l = dot(col, vec3(0.2126, 0.7152, 0.0722)); col *= mix(cool, warm, smoothstep(0.02, 0.75, l));
        col = aces(col * 1.12);
        l = dot(col, vec3(0.2126, 0.7152, 0.0722)); col = mix(vec3(l), col, 1.12);
        col *= 1.0 - 0.42 * smoothstep(0.14, 0.66, r2);
        col = pow(max(col, 0.0), vec3(1.0 / 2.2));
        float n = fract(sin(dot(gl_FragCoord.xy + fract(time) * 91.0, vec2(12.9898, 78.233))) * 43758.5453) - 0.5; col += n * 0.022;
        col = mix(col, fadeCol, fade);
        gl_FragColor = vec4(col, 1.0);
      }`,
      { t: { value: null }, b: { value: null }, g: { value: null }, soft: { value: null }, dep: { value: null }, focus: { value: 5 }, dof: { value: 0 }, near: { value: 0.1 }, far: { value: 100 }, expo: { value: 1 }, time: { value: 0 }, speed: { value: 0 }, fade: { value: 0 }, white: { value: 0 }, flash: { value: 0 }, aspect: { value: 1 }, warm: { value: look.warm }, cool: { value: look.cool }, fadeCol: { value: new THREE.Color(0, 0, 0) }, px: { value: new THREE.Vector2() } });
    this.sun = new THREE.Vector3();
  }

  size(w, h) {
    const rt = (W, H, o = {}) => new THREE.WebGLRenderTarget(Math.max(2, W | 0), Math.max(2, H | 0), { type: THREE.HalfFloatType, depthBuffer: false, ...o });
    if (this.main && this.main.depthTexture) this.main.depthTexture.dispose();
    for (const t of [this.main, this.ray, this.s1, this.s2, this.s3, ...(this.d || []), ...(this.u || [])]) if (t) t.dispose();
    this.main = rt(w, h, { depthBuffer: true, samples: this.q.msaa, depthTexture: new THREE.DepthTexture(w | 0, h | 0, THREE.UnsignedIntType) });
    this.s1 = rt(w / 2, h / 2); this.s2 = rt(w / 4, h / 4); this.s3 = rt(w / 4, h / 4);
    this.d = []; this.u = [];
    for (let i = 0; i < this.q.bloom; i++) { const s = 2 ** (i + 1); this.d.push(rt(w / s, h / s)); if (i < this.q.bloom - 1) this.u.push(rt(w / s, h / s)); }
    this.ray = rt(w / 4, h / 4); this.w = w; this.h = h;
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
    this.rays.uniforms.t.value = d[1].texture; this.rays.uniforms.sun.value.set(this.sun.x * 0.5 + 0.5, this.sun.y * 0.5 + 0.5); this.rays.uniforms.k.value = 0.30 * ahead * look.glow;
    this.pass(this.rays, this.ray);
    const f = this.final.uniforms; f.dof.value = o.dof || 0;
    if (o.dof) { const q = this.down.uniforms; q.first.value = 0; q.t.value = this.main.texture; q.px.value.set(1 / this.w, 1 / this.h); this.pass(this.down, this.s1); q.t.value = this.s1.texture; q.px.value.set(2 / this.w, 2 / this.h); this.pass(this.down, this.s2); q.t.value = this.s2.texture; q.px.value.set(4 / this.w, 4 / this.h); this.pass(this.down, this.s3); f.soft.value = this.s3.texture; f.dep.value = this.main.depthTexture; f.focus.value = o.focus || 5; f.near.value = camera.near; f.far.value = camera.far; }
    f.t.value = this.main.texture; f.b.value = src; f.g.value = this.ray.texture; f.expo.value = look.expo; f.time.value = U.uTime.value % 100;
    f.speed.value = o.speed || 0; f.fade.value = o.fade || 0; f.flash.value = o.flash || 0; if (o.fadeCol) f.fadeCol.value.copy(o.fadeCol);
    this.pass(this.final, null);
  }
}
