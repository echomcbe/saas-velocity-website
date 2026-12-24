// The creature itself as a figure of light: in the rising of a legendary it stands up behind its new ring, larger than life, looks up, calls, and flies apart into sparks. Its own model, its own way to move; only the skin is light (for the dark class: night with a pale edge).
//   const H = new Herald(parent, {id, camera, low, kit})   loads by itself, nothing is seen
//   H.place(ringPosition)   sets it behind the ring (call it a second or more before it is needed: feet and shaders get ready)
//   H.show(life)   H.update(dt)   H.dispose()
// Without a model of its own a creature has no figure: better none than a wrong one.
import * as THREE from 'three';
import { material, FRAG } from './gpu.js';

const VS = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
invariant gl_Position;
uniform vec4 uP; uniform vec3 uM,uH; attribute vec2 _wonder; varying vec3 vN2,vV2,vR2; varying float vGo; varying vec2 vU2; // uP: where its feet are, 1 / height. uM: how far it still has to rise
void main(){ vGo=_wonder.x; vU2=uv;
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 w=modelMatrix*vec4(transformed,1.); vR2=(w.xyz-uP.xyz)*uP.w; w.xyz+=uM; vN2=normalize(mat3(modelMatrix)*objectNormal); vV2=cameraPosition-w.xyz; vec4 e=viewMatrix*w; gl_Position=projectionMatrix*e; float zr=(viewMatrix*vec4(uH,1.)).z,zz=zr+min(e.z-zr,0.)*.10; vec4 d=projectionMatrix*vec4(0.,0.,zz,1.); gl_Position.z=d.z/d.w*gl_Position.w; }`; // for the eye of the camera it is as large and deep as it is, but in the order of things it stands right behind the ring: flames, stones and waves are its background
const FS = /* glsl */`
uniform vec3 uD_,uA_,uB_; uniform vec4 uS; varying vec3 vN2,vV2,vR2; varying float vGo; varying vec2 vU2; // uS: how much has risen, how much is gone, night 0..1, strength
#ifdef CUT
uniform sampler2D uCut;
#endif
void main(){ if(vGo>.55||uS.w<.01) discard;
  #ifdef CUT
  if(texture2D(uCut,vU2).a<.4) discard;
  #endif
  float n=nz(vec2(vR2.x*.62+vR2.z*.47,vR2.y*.50-uT*.10)).r,up=uS.x*1.30-vR2.y-(n-.5)*.30,go=n*.75+vR2.y*.45-uS.y*1.30; if(up<0.||go<0.) discard; // it builds up from the feet, and flies apart from the feet
  #ifdef DEEP
  gl_FragColor=vec4(0.);
  #else
  float e=max(smoothstep(.16,.0,up)*step(uS.x,.999),smoothstep(.13,.0,go)*step(.001,uS.y));
  #ifdef EYE
  put(uB_*1.8,1.,.75);
  #else
  float f=1.-abs(dot(normalize(vN2),normalize(vV2))); float s=nz(vec2(vR2.x*1.7+vR2.z*1.3,vR2.y*.95-uT*.34)).g; s=smoothstep(.45,.85,s);
  vec3 c=mix(uD_,uA_,clamp(.18+.42*vR2.y+.45*s*(1.-.6*uS.z)+.35*f,0.,1.)); c=mix(c,uB_,smoothstep(.42,.95,f)*.92); c+=uB_*e*1.1; put(c,mix(.80,.96,max(uS.z,f)),mix(.30,.04,uS.z)+.5*e);
  #endif
  #endif
}`;
const v = new THREE.Vector3(), out = (x) => 1 - (1 - Math.min(1, Math.max(0, x))) ** 3, soft = THREE.MathUtils.smoothstep;

export class Herald {
  constructor(parent, o) {
    this.parent = parent; this.o = o; const k = o.kit, dark = k.cls === 'dark', C = (c) => ({ value: new THREE.Color(c[0], c[1], c[2]) }); this.t = -1; this.life = 2.6; this.home = null; this.mats = []; this.ready = false;
    this.u = { uP: { value: new THREE.Vector4(0, 0, 0, 1) }, uM: { value: new THREE.Vector3() }, uH: { value: new THREE.Vector3() }, uS: { value: new THREE.Vector4(0, 0, dark ? 1 : 0, 0) }, uD_: C(dark ? [0.0146, 0.0106, 0.0554] : k.c('deep', 0.6)), uA_: C(dark ? [0.0572, 0.0337, 0.2337] : k.c('main', 1.15)), uB_: C(k.c('hot', dark ? 1.2 : 1.6)) };
    this.load().catch((e) => { this.dispose(); console.warn('figure of ' + o.id + ': ' + (e?.message || e)); });
  }
  async load() {
    const [M, N] = await Promise.all([import('../../creatures/model.js'), import('../../creatures/anim.js')]), m = await M.loadCreature(this.o.id, { stage: 3, risen: true, far: !!this.o.low }); if (this.dead || !m.root || m.info.placeholder) { m.dispose?.(); return; }
    this.m = m; const { root, info } = m, rec = (await M.creatureTables()).byId[this.o.id] || { id: this.o.id }; if (this.dead) { m.dispose?.(); return; }
    const make = (d, x, u) => { const q = material('', '', { uniforms: u ? { ...this.u, ...u } : this.u, side: THREE.DoubleSide, defines: d }); q.vertexShader = VS; q.fragmentShader = FRAG + FS; Object.assign(q, x); this.mats.push(q); return q; }, deep = make({ DEEP: 1 }, { colorWrite: false, depthWrite: true }), skin = make({}, { depthFunc: THREE.LessEqualDepth }), eye = make({ EYE: 1 }, { depthFunc: THREE.LessEqualDepth });
    for (const s of info.meshes) { const q = s.material, cut = q.map && (q.alphaTest > 0 || q.transparent) ? { uCut: { value: q.map } } : null, L = s.userData.eye ? [eye] : cut ? [make({ DEEP: 1, CUT: 1 }, { colorWrite: false, depthWrite: true }, cut), make({ CUT: 1 }, { depthFunc: THREE.LessEqualDepth }, cut)] : [deep, skin]; L.forEach((mat, i) => { let c; if (s.isSkinnedMesh) { c = new THREE.SkinnedMesh(s.geometry, mat); c.bindMode = s.bindMode; c.bind(s.skeleton, s.bindMatrix); c.boundingSphere = s.boundingSphere; c.boundingBox = s.boundingBox; } else c = new THREE.Mesh(s.geometry, mat); c.position.copy(s.position); c.quaternion.copy(s.quaternion); c.scale.copy(s.scale); c.frustumCulled = false; c.renderOrder = s.userData.eye ? 9.2 : 9 + i * 0.1; c.name = 'fx-herald'; s.parent.add(c); }); s.visible = false; }
    // how large is it when it calls? Its own call is played once unseen and measured
    this.yaw = info.length > 1.25 * info.height ? -0.80 : -0.42; root.rotation.y = this.yaw; this.parent.add(root); root.updateMatrixWorld(true); const an = new N.Animator(root, rec, info); an.ground = null; an.setLocomotion({ speed: 0, turn: 0 }); an.play('roar'); for (let i = 0; i < 22; i++) an.update(1 / 30); root.updateMatrixWorld(true);
    const B = (this.box = new THREE.Box3()); for (const s of info.meshes) if (!s.userData.eye) { const n = s.geometry.attributes.position.count, w = s.geometry.attributes._wonder; for (let i = 0; i < n; i += Math.max(1, Math.floor(n / 260))) { if (w && w.getX(i) > 0.5) continue; s.getVertexPosition(i, v); B.expandByPoint(v.applyMatrix4(s.matrixWorld)); } } if (B.isEmpty()) throw new Error('no body');
    an.cancel(0.05); this.an_ = an; this.ready = true; if (this.home) this.place(this.home);
  }
  /** as large as the picture allows: head and shoulders over the ring, the rest behind it. The lens of the forge stands 7.6 m before the ring with 34 degrees */
  place(p) {
    this.home = p.clone(); this.u.uH.value.copy(p); this.u.uH.value.z -= 0.45; if (!this.ready) return; const c = this.o.camera, B = this.box, w = B.max.x - B.min.x, h = B.max.y - B.min.y, d = B.max.z - B.min.z, see = 2 * Math.tan((c?.fov || 34) * Math.PI / 360), a = Math.min(2, c?.aspect || 1.78); let far = 11.7, s = 1; for (let i = 0; i < 3; i++) { s = Math.min(see * far * a * 0.80 / w, see * far * 0.86 / h); far = 7.6 + Math.max(2.6, 0.7 + s * d * 0.5); }
    const R = this.m.root, top = p.y + 0.44 * see * far - 0.10 + 0.55; R.scale.setScalar(s); R.position.set(p.x - s * (B.min.x + B.max.x) / 2, Math.min(top - s * B.max.y, p.y + 1.2 - s * B.min.y), p.z - (far - 7.6) - s * (B.min.z + B.max.z) / 2); R.updateMatrixWorld(true); this.u.uP.value.set(R.position.x, R.position.y + s * B.min.y, R.position.z, 1 / (s * h)); this.size = s * h; const an = (this.an = this.an_); an.first = true; an.feet.reset = an.springs.reset = true; if (an.snake) an.snake.trail.length = 0; an.update(1 / 60);
  }
  show(life = 2.6) { if (!this.home || this.t >= 0) return; this.life = life; this.t = 0; this.called = false; }
  /** a point on it, for sparks. false: nothing there */
  spot(out_) { if (this.t < 0 || !this.ready) return false; const B = this.box, R = this.m.root, s = R.scale.x; out_.set(R.position.x + s * THREE.MathUtils.lerp(B.min.x, B.max.x, 0.15 + 0.7 * Math.random()), R.position.y + s * THREE.MathUtils.lerp(B.min.y, B.max.y, 0.1 + 0.85 * Math.random()), R.position.z + s * B.max.z * 0.5); return true; }
  update(dt) {
    if (!this.an) return; const S = this.u.uS.value; if (this.t < 0) { S.w = 0; this.an.update(dt); return; } if (this.over) return; this.t += dt; const t = this.t, u = t / this.life; if (u >= 1) { this.over = true; this.m.root.visible = false; return; }
    if (!this.called && t > 0.05) { this.called = true; this.an.play('roar'); } this.an.update(dt); S.w = 1; S.x = out(t / 0.65); S.y = soft(u, 0.70, 1); this.u.uM.value.y = this.size * (-0.16 * (1 - out(t / 1.0)) + 0.02 * u);
  }
  dispose() { if (this.dead) return; this.dead = true; this.an_?.dispose(); for (const q of this.mats) q.dispose(); this.m?.dispose?.(); this.an = null; this.ready = false; }
}
