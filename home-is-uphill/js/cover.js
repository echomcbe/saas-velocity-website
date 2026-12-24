// What keeps the rain off: roofs, awnings, big stones and thick trees near the camera, seen from straight above.
// It is a small picture of heights that is only taken again after some steps. Rain, snow and splashes look into it.
import * as T from '../vendor/three.module.js';
export const coverU = { uCov: { value: null }, uCovA: { value: new T.Vector4(0, 0, 0, 0) } }; // the middle (x, z), one over its width, the height that counts as nought
const S = 44, BASE = 200;
// x: how far below a roof a spot is, y: the same under a tree. Not above nought: open sky.
export const COVER = `uniform sampler2D uCov; uniform vec4 uCovA;
vec2 covAt(vec3 p) { vec2 u = (p.xz - uCovA.xy) * uCovA.z; if (uCovA.z <= 0. || max(abs(u.x), abs(u.y)) > .5) return vec2(-99.); vec2 h = textureLod(uCov, vec2(u.x + .5, .5 - u.y), 0.).rg; return mix(vec2(-99.), h - ${BASE.toFixed(1)} + uCovA.w - p.y, step(.5, h)); }
// The same for something that comes down slanting: v is the way it falls. Wind drives it in under the edge of a roof.
vec2 covOn(vec3 p, vec3 v) { vec2 c = covAt(p); if (c.x > .05) { vec3 q = p - v / min(v.y, -.5) * -1. * c.x * vec3(1., 0., 1.); if (covAt(vec3(q.x, p.y, q.z)).x < c.x * .5) c.x = -99.; } return c; }
`;
export class Cover {
  // roots: groups of things that stand still. trees: the map of the forest.
  constructor(world, scene, trees, info, level) {
    const n = this.n = [128, 160, 224, 256][level], half = S / 2; this.scene = scene; this.trees = trees; this.r = world.r; this.info = info; this.roots = []; this.at = null; this.k = 0;
    this.rt = new T.WebGLRenderTarget(n, n, { type: T.HalfFloatType, depthBuffer: false, minFilter: T.NearestFilter, magFilter: T.NearestFilter }); this.cam = new T.OrthographicCamera(-half, half, half, -half, 1, 1400); this.cam.up.set(0, 0, -1); this.cam.layers.set(5); this.b = { value: 0 };
    const o = { side: T.DoubleSide, depthTest: false, depthWrite: false, blending: T.CustomBlending, blendEquation: T.MaxEquation, blendSrc: T.OneFactor, blendDst: T.OneFactor, transparent: true };
    this.m = new T.ShaderMaterial({ ...o, uniforms: { uB: this.b }, vertexShader: 'varying float vY; void main() { vec4 q = vec4(position, 1.);\n#ifdef USE_INSTANCING\n q = instanceMatrix * q;\n#endif\n q = modelMatrix * q; vY = q.y; gl_Position = projectionMatrix * viewMatrix * q; }', fragmentShader: `uniform float uB; varying float vY; void main() { gl_FragColor = vec4(vY - uB + ${BASE.toFixed(1)}, 0., 0., 1.); }` });
    // a fir is a cone here
    const N = this.max = 90, g = new T.InstancedBufferGeometry(), p = [0, 1, 0], id = []; for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; p.push(Math.sin(a), .14, Math.cos(a)); id.push(0, i + 1, (i + 1) % 9 + 1); } g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setIndex(id); this.a = new T.InstancedBufferAttribute(new Float32Array(N * 4), 4); this.w = new T.InstancedBufferAttribute(new Float32Array(N), 1); g.setAttribute('at', this.a); g.setAttribute('wide', this.w); g.instanceCount = 0; this.g = g;
    const t = new T.Mesh(g, new T.ShaderMaterial({ ...o, uniforms: { uB: this.b }, vertexShader: 'attribute vec4 at; attribute float wide; varying float vY; void main() { vec3 q = at.xyz + position * vec3(wide, at.w, wide); vY = q.y; gl_Position = projectionMatrix * viewMatrix * vec4(q, 1.); }', fragmentShader: `uniform float uB; varying float vY; void main() { gl_FragColor = vec4(0., vY - uB + ${BASE.toFixed(1)}, 0., 1.); }` })); t.frustumCulled = false; this.forest = new T.Scene(); this.forest.add(t); t.layers.enable(5);
  }
  add(o) { if (o && !this.roots.includes(o)) { this.roots.push(o); this.at = null; } }
  // Something was built or fell down: look again.
  again() { this.at = null; }
  update(p) {
    if (this.at && Math.hypot(this.at.x - p.x, this.at.z - p.z) < 5 && Math.abs(this.at.y - p.y) < 60) return; const at = this.at = { x: Math.round(p.x), y: p.y, z: Math.round(p.z) }; this.b.value = Math.round(p.y); const c = this.cam; c.position.set(at.x, 1200, at.z); c.lookAt(at.x, 0, at.z); c.updateMatrixWorld();
    for (const o of this.roots) if (!o.userData.cov) { let n = 0; o.traverse(q => { if (q.isMesh && !q.isSkinnedMesh && q.castShadow && q.material && q.material.isMeshStandardMaterial) { q.layers.enable(5); n++; } }); if (n) o.userData.cov = 1; }
    const L = []; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) for (const t of this.trees.get((Math.floor(at.x / 32) + i) + ',' + (Math.floor(at.z / 32) + j)) || []) { const d = Math.max(Math.abs(t.x - at.x), Math.abs(t.z - at.z)); if (d < S / 2 + 3) L.push([d, t]); } L.sort((a, b) => a[0] - b[0]); const n = Math.min(L.length, this.max); for (let i = 0; i < n; i++) { const t = L[i][1], q = this.info[t.k] || this.info[0]; this.a.setXYZW(i, t.x, t.y, t.z, q.h * t.s); this.w.setX(i, q.w * t.s * .4); } this.a.needsUpdate = this.w.needsUpdate = true; this.g.instanceCount = n;
    const r = this.r, S0 = this.scene, was = r.getRenderTarget(), au = r.shadowMap.autoUpdate, ov = S0.overrideMaterial, ac = r.autoClear, col = r.getClearColor(this.c0 || (this.c0 = new T.Color())), al = r.getClearAlpha(); r.shadowMap.autoUpdate = false; r.autoClear = false; r.setRenderTarget(this.rt); r.setClearColor(0, 0); r.clear(); const bg = S0.background; S0.background = null; S0.overrideMaterial = this.m; r.render(S0, c); S0.overrideMaterial = ov; S0.background = bg; if (n) r.render(this.forest, c); r.setRenderTarget(was); r.setClearColor(col, al); r.autoClear = ac; r.shadowMap.autoUpdate = au;
    coverU.uCov.value = this.rt.texture; coverU.uCovA.value.set(at.x, at.z, 1 / S, this.b.value);
  }
}
