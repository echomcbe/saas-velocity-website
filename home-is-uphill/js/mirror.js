// The world upside down in calm water. Only a few big things are drawn into it: far islands, the land, the harbour, the people.
import * as T from '../vendor/three.module.js';
export const LAYER = 5; // things on this layer are seen in the water
export const mirrored = (o, on = true) => { if (Array.isArray(o)) o.forEach(q => mirrored(q, on)); else if (o) o.traverse(q => { if (on) q.layers.enable(LAYER); else q.layers.disable(LAYER); }); };
const N = new T.Vector3(0, 1, 0), P = new T.Vector3(), L = new T.Vector3(), M = new T.Matrix4(), pl = new T.Plane(), cp = new T.Vector4(), q = new T.Vector4(), old = new T.Color();
export class Mirror {
  constructor(size = 512) { this.rt = new T.WebGLRenderTarget(size, size, { type: T.HalfFloatType, minFilter: T.LinearMipmapLinearFilter, generateMipmaps: true, magFilter: T.LinearFilter, depthBuffer: true, samples: 0 }); this.cam = new T.PerspectiveCamera(); this.cam.layers.set(LAYER); this.m = new T.Matrix4(); this.on = { value: 0 }; this.n = 0; }
  // y: how high the water stands. every: draw it once in so many frames.
  draw(r, scene, cam, y, every = 1) {
    if (this.busy) return; const e = cam.matrixWorld.elements, w = this.was || (this.was = new Float32Array(6)), cut = Math.hypot(e[12] - w[0], e[13] - w[1], e[14] - w[2]) > 1.2 || e[8] * w[3] + e[9] * w[4] + e[10] * w[5] < .985; // a cut to somewhere else must not show the last place
    if (this.on.value > 0 && ++this.n % every && !cut) return; w[0] = e[12]; w[1] = e[13]; w[2] = e[14]; w[3] = e[8]; w[4] = e[9]; w[5] = e[10]; this.busy = true; const c = this.cam; P.setFromMatrixPosition(cam.matrixWorld); if (P.y <= y + .05) { this.busy = false; this.on.value = 0; return; } cam.getWorldDirection(L); c.position.set(P.x, 2 * y - P.y, P.z); c.up.set(0, 1, 0); L.y *= -1; c.lookAt(P.set(c.position.x + L.x, c.position.y + L.y, c.position.z + L.z)); c.near = cam.near; c.far = cam.far; c.projectionMatrix.copy(cam.projectionMatrix); c.projectionMatrix.elements[0] *= .82; c.projectionMatrix.elements[5] *= .82; /* wider than the eye: a ripple near the edge of the screen looks past it */ c.updateMatrixWorld(); c.matrixWorldInverse.copy(c.matrixWorld).invert();
    this.m.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);
    // cut away what lies under the water
    pl.setFromNormalAndCoplanarPoint(N, P.set(0, y - .04, 0)).applyMatrix4(c.matrixWorldInverse); cp.set(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant); const p = c.projectionMatrix.elements; q.x = (Math.sign(cp.x) + p[8]) / p[0]; q.y = (Math.sign(cp.y) + p[9]) / p[5]; q.z = -1; q.w = (1 + p[10]) / p[14]; cp.multiplyScalar(2 / cp.dot(q)); p[2] = cp.x; p[6] = cp.y; p[10] = cp.z + 1; p[14] = cp.w; c.projectionMatrixInverse.copy(c.projectionMatrix).invert();
    const rt = r.getRenderTarget(), sh = r.shadowMap.autoUpdate, a = r.getClearAlpha(), ac = r.autoClear; r.getClearColor(old); r.shadowMap.autoUpdate = false; r.autoClear = true; r.setClearColor(0, 0); r.setRenderTarget(this.rt); r.state.buffers.depth.setMask(true); r.clear(); r.render(scene, c); r.setRenderTarget(rt); r.shadowMap.autoUpdate = sh; r.autoClear = ac; r.setClearColor(old, a); this.on.value = 1; this.busy = false;
  }
}
