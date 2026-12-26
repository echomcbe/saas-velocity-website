// What touches the whole picture: shake, flashes, slow motion, moving lights, damage numbers and after-images.
import * as THREE from 'three';
import { Pool, material, quad, U, VERT, FRAG, rehearse } from './gpu.js';

// ---------- numbers
const CHARS = '0123456789+-!?.,:%×/ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz\' '; const COL = 10, ROW = 8;
const KIND = { hit: ['#fff6e6', 0.5, 0], crit: ['#ffd23f', 0.78, 1], hurt: ['#ff6a5c', 0.55, 0], heal: ['#8dff9a', 0.55, 2], miss: ['#c9d2dc', 0.42, 2], weak: ['#b9c3cf', 0.44, 0], strong: ['#ff9a3d', 0.66, 1], block: ['#6fc0ff', 0.52, 2], xp: ['#ffe58a', 0.42, 2], text: ['#ffffff', 0.5, 2], word: ['#ffffff', 0.5, 2], perfect: ['#ffe9a8', 0.62, 1], stagger: ['#ffb84a', 0.68, 1], dot: ['#ffd9b0', 0.34, 2], react: ['#ffffff', 0.7, 1],
  'status-burn': ['#ff8a3c', 0.44, 2], 'status-soak': ['#58c4ff', 0.44, 2], 'status-chill': ['#a5ecff', 0.44, 2], 'status-freeze': ['#c9f6ff', 0.5, 2], 'status-crush': ['#e0a86a', 0.44, 2], 'status-root': ['#8fe06a', 0.44, 2], 'status-hex': ['#c99bff', 0.44, 2], 'status-lift': ['#dff1ff', 0.44, 2], 'status-shock': ['#ffe95c', 0.44, 2], 'status-charm': ['#ff9ed0', 0.44, 2], 'status-venom': ['#9ce04a', 0.44, 2], 'status-shade': ['#a79bff', 0.44, 2], 'status-dazzle': ['#fff0a0', 0.44, 2] };
const NVS = /* glsl */`
attribute vec4 i0,i1,i2,i3; // pos birth | char offset size life | col style | seedx seedy 0 0
varying vec2 vUv; varying vec4 vC; varying float vE;
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } float st=i2.w; vec4 mv=viewMatrix*vec4(i0.xyz,1.); float dist=max(-mv.z,1.); float k=i1.z*(.5+dist*.052); float pop=age<.09?mix(.35,1.45,age/.09):mix(1.45,1.,smoothstep(.09,.24,age)); if(st>1.5) pop=smoothstep(0.,.12,age); float shr=1.-smoothstep(.78,1.,u)*.35;
  float up=st>1.5?age*.75:(1.-exp(-age*5.))*.62+(st<.5?-.5*age*age*.55:age*.12); vec2 off=vec2(i3.x*(1.-exp(-age*4.))*1.1,up+i3.y*.3)*k*1.7; float wob=st>.5&&st<1.5?sin(age*42.)*exp(-age*9.)*.16:0.; vec2 q=position.xy*.5; q.x+=i1.y; q=rot(wob)*q*k*pop*shr; mv.xy+=off+q; mv.z+=min(dist*.25,1.2); gl_Position=projectionMatrix*mv; gl_Position.z=.8*gl_Position.w; float c=i1.x; vUv=(vec2(mod(c,${COL}.),${ROW - 1}.-floor(c/${COL}.))+position.xy*.5+.5)/vec2(${COL}.,${ROW}.); vC=vec4(i2.rgb,1.-smoothstep(.72,1.,u)); vE=smoothstep(.16,.0,age)*step(.5,st)*step(st,1.5); }`;
const NFS = /* glsl */`uniform sampler2D uFont; varying vec2 vUv; varying vec4 vC; varying float vE;
void main(){ vec4 t=texture2D(uFont,vUv); vec3 c=mix(vec3(.035,.02,.05),vC.rgb*(.72+.38*t.g)+vE*.5,t.r); if(t.a*vC.a<.08) discard; c=linearToOutputTexel(vec4(c,1.)).rgb; gl_FragColor=vec4(c*t.a*vC.a,t.a*vC.a); }`;
export class Numbers {
  constructor(fx, parent, cap = 90) {
    this.fx = fx; this.w = {}; this.tex = new THREE.DataTexture(new Uint8Array(COL * 64 * ROW * 64 * 4), COL * 64, ROW * 64); this.tex.magFilter = THREE.LinearFilter; this.tex.minFilter = THREE.LinearMipmapLinearFilter; this.tex.generateMipmaps = true; this.letters();
    this.pool = new Pool(parent, quad(), 4, cap, material(NVS, NFS, { depthTest: false, uniforms: { uFont: { value: this.tex } } }), { order: 60, name: 'numbers' }); const M = this.pool.mat; M.toneMapped = false; M.depthTest = M.depthWrite = true; M.depthFunc = THREE.AlwaysDepth; this.col = {}; const c = new THREE.Color(); for (const k in KIND) { c.set(KIND[k][0]); this.col[k] = [c.r, c.g, c.b]; } this.side = 1;
  }
  /** draws the letters: red = letter, green = its shading, alpha = letter with dark outline. Called again once the game's own typeface is there */
  letters() {
    const s = 64, own = (() => { try { return document.fonts.check('700 40px Ringcut') && [...document.fonts].some((f) => f.family.replace(/"/g, '') === 'Ringcut'); } catch { return false; } })(), cv = document.createElement('canvas'); cv.width = COL * s; cv.height = ROW * s; const x = cv.getContext('2d', { willReadFrequently: true }); x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.lineJoin = 'round'; const px = s * (own ? 0.78 : 0.7); x.font = `${own ? 700 : 900} ${px}px Ringcut,"Nunito","Trebuchet MS",system-ui,sans-serif`;
    for (let i = 0; i < CHARS.length; i++) { const c = CHARS[i], cx = (i % COL + 0.5) * s, cy = (Math.floor(i / COL) + 0.76) * s; this.w[c] = x.measureText(c).width / s + (own ? 0.035 : 0.02); x.strokeStyle = '#000'; x.lineWidth = s * 0.19; x.strokeText(c, cx, cy + s * 0.02); const g = x.createLinearGradient(0, cy - s * 0.55, 0, cy); g.addColorStop(0, '#ffff00'); g.addColorStop(1, '#ff0000'); x.fillStyle = g; x.fillText(c, cx, cy); if (own) { x.strokeStyle = g; x.lineWidth = s * 0.028; x.strokeText(c, cx, cy); } }
    const W = cv.width, H = cv.height, d = x.getImageData(0, 0, W, H).data, out = this.tex.image.data; for (let y = 0; y < H; y++) out.set(d.subarray(y * W * 4, (y + 1) * W * 4), (H - 1 - y) * W * 4); this.tex.needsUpdate = true;
  }
  /** One lane for each: words above the head (two at most, one over the other), figures beside the body (three at most, small ones on the same body added up). Nothing lies on anything. */
  add(pos, text, o = {}) {
    const now = this.fx.time, num = /^-?\d+$/.test(String(text)) && KIND[o.kind]?.[2] < 2, L = (this.live ||= []); for (let i = L.length - 1; i >= 0; i--) if (L[i].end < now) L.splice(i, 1);
    const same = L.filter((q) => q.num === num), near = (q) => (q.x - pos.x) ** 2 + (q.y - pos.y) ** 2 + (q.z - pos.z) ** 2 < 9, drop = (q) => { for (const [i, g] of q.slots) this.pool.kill(i, g); L.splice(L.indexOf(q), 1); };
    let lane = 0;
    if (num) { let q = same.find((q) => q.hurt === (o.kind === 'hurt') && near(q) && now - q.born < 0.7); if (!q && same.length >= 3) q = same.find((q) => q.hurt === (o.kind === 'hurt')) || null; if (q) { text = String(+text + q.sum); if (KIND[q.kind][1] > KIND[o.kind][1]) o = { ...o, kind: q.kind }; drop(q); } else if (same.length >= 3) drop(same[0]); }
    else { const over = same.filter(near); if (over.length >= 2) drop(over[0]); lane = same.filter(near).some((q) => q.lane === 0) ? 1 : 0; }
    const e = { num, lane, x: pos.x, y: pos.y, z: pos.z, born: now, sum: +text, kind: o.kind, hurt: o.kind === 'hurt' }; e.slots = this.draw(pos, text, o, num ? 0 : lane * 2.3); e.end = this.until - (num ? 0.25 : 0.2); L.push(e);
  }
  draw(pos, text, o, rise) {
    text = String(text); const K = KIND[o.kind] || KIND.hit, col = o.color || this.col[o.kind] || this.col.hit, now = this.fx.time, size = K[1] * (o.size || 1); let W = 0; for (const c of text) W += this.w[c] ?? 0.5; let cx = -W / 2; this.side = -this.side; const sx = K[2] < 2 ? this.side * (0.35 + Math.random() * 0.4) : 0, sy = K[2] === 2 || K[2] === 1 && rise ? rise : rise + Math.random() * 0.3, life = o.time || (K[2] === 1 ? 1.25 : K[2] === 2 ? 1.4 : 0.95), D = this.pool.data, made = []; this.until = now + life;
    for (const c of text) { const w = this.w[c] ?? 0.5, ci = CHARS.indexOf(c); if (ci >= 0 && c !== ' ') { const i = this.pool.slot(now, now + life), k = i * this.pool.F; made.push([i, this.pool.gen[i]]); D[k] = pos.x; D[k + 1] = pos.y; D[k + 2] = pos.z; D[k + 3] = now; D[k + 4] = ci; D[k + 5] = cx + w / 2; D[k + 6] = size; D[k + 7] = life; D[k + 8] = col[0]; D[k + 9] = col[1]; D[k + 10] = col[2]; D[k + 11] = K[2]; D[k + 12] = sx; D[k + 13] = sy; D[k + 14] = 0; D[k + 15] = 0; } cx += w; }
    return made;
  }
  dispose() { this.pool.dispose(); this.tex.dispose(); }
}

// ---------- lights: a fixed number, always in the scene, so nothing has to be recompiled when one goes on
export class Lights {
  constructor(fx, parent, n) { this.fx = fx; this.l = []; for (let i = 0; i < n; i++) { const p = new THREE.PointLight(0xffffff, 0, 14, 1.7); p.castShadow = false; p.position.set(0, -500, 0); parent.add(p); this.l.push({ p, t0: 0, t: 0, on: false, pow: 0, src: null }); } }
  add(pos, color, power = 1, time = 0.4, follow = false) { if (!this.l.length) return () => {}; let L = this.l.find((q) => !q.on); if (!L) { L = this.l.reduce((a, b) => (a.now < b.now ? a : b)); if (L.now > power * 30) return () => {}; } L.on = true; L.t0 = this.fx.time; L.t = time; L.pow = power * 30; L.now = L.pow; L.src = follow ? pos : null; L.p.color.setRGB(color[0], color[1], color[2]); const m = Math.max(color[0], color[1], color[2], 0.01); L.p.color.multiplyScalar(1 / m); L.p.position.copy(pos); L.p.distance = 7 + power * 6; const id = (L.id = (L.id || 0) + 1); return () => { if (L.id === id) { L.t0 = this.fx.time - L.t * 0.7; } }; }
  /** one lamp for as long as somebody needs it: {set(pos, r, g, b, strength, reach), free()} */
  hold() { if (this.l.length < 2 || this.l.some((q) => q.held)) return null; const L = this.l.find((q) => !q.on) || this.l[this.l.length - 1]; L.on = L.held = true; L.now = 1e9; L.src = null; L.id = (L.id || 0) + 1; return { set: (p, r, g, b, k, d) => { if (!L.held) return; L.p.position.copy(p); L.p.color.setRGB(r, g, b); L.p.intensity = k; L.p.distance = d; }, free: () => { if (!L.held) return; L.held = L.on = false; L.now = 0; L.p.intensity = 0; L.p.position.y = -500; } }; }
  update() { const now = this.fx.time; for (const L of this.l) { if (!L.on || L.held) continue; const u = (now - L.t0) / L.t; if (u >= 1) { L.on = false; L.p.intensity = 0; L.p.position.y = -500; L.src = null; continue; } if (L.src) L.p.position.copy(L.src); L.now = L.p.intensity = L.pow * Math.min(1, (now - L.t0) / 0.05 + 0.3) * Math.pow(1 - u, 1.6) * (0.92 + 0.08 * Math.sin(now * 40)); } }
  dispose() { for (const L of this.l) { L.p.removeFromParent(); L.p.dispose(); } }
}

// ---------- flash over the picture, heavier at the edges so the middle stays readable
export class Flash {
  constructor(parent) { this.u = { uC: { value: new THREE.Color() }, uA: { value: new THREE.Vector2() } }; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3)); const m = material('', '', { uniforms: this.u, depthTest: false }); m.vertexShader = VERT + 'varying vec2 vP; void main(){ vP=position.xy; gl_Position=vec4(position.xy,0.,1.); }'; m.fragmentShader = FRAG + 'uniform vec3 uC; uniform vec2 uA; varying vec2 vP; void main(){ float r=length(vP)*.72; float a=uA.x*mix(.35,1.,smoothstep(.1,1.,r)); put(uC,a,uA.y); }'; this.mesh = new THREE.Mesh(g, m); this.mesh.frustumCulled = false; this.mesh.renderOrder = 90; this.warm = 0; this.mesh.onAfterRender = () => { this.warm++; }; this.mesh.name = 'fx-flash'; parent.add(this.mesh); this.t = 0; this.T = 1; this.a = 0; }
  add(col, amount, time, light) { if (this.t > 0 && this.a * (this.t / this.T) > amount) return; this.u.uC.value.setRGB(col[0], col[1], col[2]); this.a = amount; this.t = this.T = Math.max(0.03, time); this.u.uA.value.y = light; }
  update(dt) { if (this.t <= 0) { this.u.uA.value.x = 0; this.mesh.visible = this.warm < 4; return; } this.t -= dt; const k = Math.max(0, this.t / this.T); this.u.uA.value.x = this.a * k * k; this.mesh.visible = k > 0; }
  dispose() { this.mesh.removeFromParent(); this.mesh.geometry.dispose(); this.mesh.material.dispose(); }
}

// ---------- the light goes for a moment. Drawn behind the effects and in front of the world, so what glows stays bright
export class Dim {
  constructor(parent) { this.u = { uC: { value: new THREE.Color() }, uA: { value: 0 } }; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3)); const m = material('', '', { uniforms: this.u, depthTest: false }); m.vertexShader = VERT + 'varying vec2 vP; void main(){ vP=position.xy; gl_Position=vec4(position.xy,0.,1.); }'; m.fragmentShader = FRAG + 'uniform vec3 uC; uniform float uA; varying vec2 vP; void main(){ float r=length(vP)*.72; put(uC,uA*mix(.72,1.,smoothstep(.1,1.,r)),0.); }'; this.mesh = new THREE.Mesh(g, m); this.mesh.frustumCulled = false; this.mesh.renderOrder = 8; this.mesh.name = 'fx-dim'; this.warm = 0; this.mesh.onAfterRender = () => { this.warm++; }; this.mesh.matrixAutoUpdate = false; parent.add(this.mesh); this.t = this.T = this.a = this.now = 0; }
  add(col, amount, time) { this.u.uC.value.setRGB(col[0], col[1], col[2]); this.a = Math.max(this.now, amount); this.t = 0; this.T = Math.max(0.3, time); }
  update(dt) { if (!this.T) { this.mesh.visible = this.warm < 4; return; } this.t += dt; const u = this.t / this.T, to = u >= 1 ? 0 : this.a * (u < 0.45 ? 1 : 1 - (u - 0.45) / 0.55); this.now += (to - this.now) * Math.min(1, dt * 16); this.u.uA.value = this.now; if (u >= 1 && this.now < 0.004) this.T = this.now = 0; this.mesh.visible = this.now > 0.003; }
  dispose() { this.mesh.removeFromParent(); this.mesh.geometry.dispose(); this.mesh.material.dispose(); }
}

// ---------- after-images: the creature's own shape, frozen in its element, fading behind it
const GVS = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
uniform float uAge; attribute vec2 _wonder; varying float vGo; varying vec3 vN2,vV2,vW2;
void main(){ vGo=_wonder.x; // ends that have dissolved leave no after-image
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 w=modelMatrix*vec4(transformed,1.); vN2=normalize(mat3(modelMatrix)*objectNormal); vV2=cameraPosition-w.xyz; vW2=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`;
const GFS = /* glsl */`uniform vec3 uA_,uB_; uniform float uAge,uK,uAdd; varying float vGo; varying vec3 vN2,vV2,vW2;
void main(){ if(vGo>.55) discard; float f=1.-abs(dot(normalize(vN2),normalize(vV2))); float n=nz(vW2.xz*.13+vW2.y*.09).r; float a=(.34+.66*pow(f,1.2))*(1.-uAge*uAge)*smoothstep(uAge*1.1-.12,uAge*1.1+.1,n+.12)*uK; put(mix(uA_,uB_,pow(f,2.5)),a,uAdd); }`;
const BALL = new THREE.Sphere(new THREE.Vector3(), 3), BOX = new THREE.Box3(new THREE.Vector3(-3, -3, -3), new THREE.Vector3(3, 3, 3)); // a frozen picture needs no real bounds: only the drawing order asks for them
export class Ghosts {
  constructor(fx, parent, max) { this.fx = fx; this.parent = parent; this.list = []; for (let i = 0; i < max; i++) { const u = { uA_: { value: new THREE.Color() }, uB_: { value: new THREE.Color() }, uAge: { value: 0 }, uK: { value: 1 }, uAdd: { value: 0.6 } }; const m = material('', '', { uniforms: u, side: THREE.FrontSide }); m.vertexShader = 'uniform float uT;\n' + GVS; m.fragmentShader = FRAG + GFS; u.uK.value = 0; this.list.push({ u, m, on: false, meshes: [], t0: 0, time: 1 }); } if (max) this.warm = rehearse(parent, [this.list[0].m]); }
  add(root, A, B, time, add, k = 1) {
    if (!root?.isObject3D || !this.list.length) return; let G = this.list.find((q) => !q.on); if (!G) G = this.list.reduce((a, b) => (a.t0 < b.t0 ? a : b)); this._clear(G); let n = 0; root.updateWorldMatrix(true, true);
    root.traverseVisible((o) => { if (!o.isMesh || n > 5 || o.name.startsWith('fx-') || !o.geometry.attributes.normal || o.material?.userData?.noGhost) return; n++; let c; if (o.isSkinnedMesh) { c = new THREE.SkinnedMesh(o.geometry, G.m); const s = o.skeleton; s.update(); const bm = new Float32Array(s.boneMatrices); c.skeleton = { bones: s.bones, boneInverses: s.boneInverses, boneMatrices: bm, boneTexture: null, update() {}, computeBoneTexture() { THREE.Skeleton.prototype.computeBoneTexture.call(this); return this; }, dispose() { this.boneTexture?.dispose(); this.boneTexture = null; } }; c.boundingSphere = (o.boundingSphere || o.geometry.boundingSphere || BALL).clone(); c.boundingBox = BOX; c.computeBoundingSphere = c.computeBoundingBox = () => {}; c.bindMode = o.bindMode; c.bindMatrix.copy(o.bindMatrix); c.bindMatrixInverse.copy(o.bindMatrixInverse); c.updateMatrixWorld = function () { this.matrixWorldNeedsUpdate = false; }; } else c = new THREE.Mesh(o.geometry, G.m); c.matrixAutoUpdate = false; c.matrixWorldAutoUpdate = false; c.matrixWorld.copy(o.matrixWorld); c.frustumCulled = false; c.renderOrder = 17; c.name = 'fx-ghost'; this.parent.add(c); G.meshes.push(c); });
    if (!n) return; G.on = true; G.t0 = this.fx.time; G.time = time; G.u.uA_.value.setRGB(A[0], A[1], A[2]); G.u.uB_.value.setRGB(B[0], B[1], B[2]); G.u.uAdd.value = add; G.u.uK.value = k; G.u.uAge.value = 0;
  }
  _clear(G) { for (const m of G.meshes) { m.removeFromParent(); m.skeleton?.dispose?.(); } G.meshes.length = 0; G.on = false; }
  update() { for (const G of this.list) if (G.on) { const u = (this.fx.time - G.t0) / G.time; if (u >= 1) this._clear(G); else G.u.uAge.value = u; } }
  dispose() { this.warm?.(); for (const G of this.list) { this._clear(G); G.m.dispose(); } }
}

// ---------- shake and slow motion. The offset is put on the camera just before drawing and taken off after, so nobody's camera code notices.
export class Shake {
  constructor(game) { this.g = game; this.tr = 0; this.list = []; this.p = new THREE.Vector3(); this.q = new THREE.Quaternion(); this.e = new THREE.Euler(); this.dq = new THREE.Quaternion(); this.o = new THREE.Vector3(); this.seed = 0; this.amt = 0; this.T = 0; }
  add(amount, time, heavy = 0) { const v = this.g.settings?.v || {}; if (v.reducedMotion) return; const k = amount * (v.shake ?? 1); if (k <= 0) return; for (const s of this.list) if (s.a <= 0) { s.a = Math.min(1.5, k); s.t = s.T = time; s.h = heavy; return; } if (this.list.length < 6) this.list.push({ a: Math.min(1.5, k), t: time, T: time, h: heavy }); }
  update(dt) { let a = 0, h = 0; for (const s of this.list) { if (s.a <= 0) continue; s.t -= dt; if (s.t <= 0) { s.a = 0; continue; } const k = s.t / s.T; if (s.a * k * k > a) { a = s.a * k * k; h = s.h || 0; } } this.amt = a; this.heavy = (this.heavy || 0) + (h - (this.heavy || 0)) * Math.min(1, dt * 12); this.T += dt * (1 - 0.6 * this.heavy); } // a giant shakes the ground slowly and deep
  n(k) { const t = this.T * 19; return Math.sin(t * 1.0 + k * 17.3) * 0.6 + Math.sin(t * 2.17 + k * 5.1) * 0.4; }
  apply(cam) { if (this.amt < 0.002) return false; this.p.copy(cam.position); this.q.copy(cam.quaternion); const a = this.amt; this.e.set(this.n(1) * a * 0.022, this.n(2) * a * 0.022, this.n(3) * a * 0.03); this.dq.setFromEuler(this.e); this.o.set(this.n(4), this.n(5) * (1 + this.heavy), this.n(6) * 0.5).multiplyScalar(a * 0.11 * (1 + 0.9 * this.heavy)).applyQuaternion(cam.quaternion); cam.position.add(this.o); cam.quaternion.multiply(this.dq); cam.updateMatrixWorld(); return true; }
  undo(cam) { cam.position.copy(this.p); cam.quaternion.copy(this.q); cam.updateMatrixWorld(); }
}
