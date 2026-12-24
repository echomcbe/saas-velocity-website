// Shadows near and far, the open sky above every spot, and the light of many lamps. One set of maps for every lit material of the game (read in gfx.js).
//   near box: everything that throws a shadow, drawn each frame. Middle and far box: houses and trees only, drawn again when you have moved or the sun has.
//   giant box: the biggest creature near you that does not fit into the near box, drawn each frame, so that something 26 m long has a true moving shadow from 400 m away.
//   sky map: how high the things around a spot rise above it, seen from straight above. Lanes, walls near the ground and the floor under trees get less sky.
//   lamp map: the light of all lamps around you, laid on the ground like a carpet. A hundred lamps cost as much as one.
import * as THREE from 'three';
import { G, Pass, SHARED } from './gfx.js';
import { U as P } from './flora/material.js';

const v0 = new THREE.Vector3(), f = new THREE.Vector3(), R = new THREE.Vector3(), Q = new THREE.Vector3(), m4 = new THREE.Matrix4();

/** One square of the shadow sheet with its own sun camera. */
class Box {
  constructor(sheet, x, y, size, ext, deep, at) {
    this.ext = this.ext0 = ext; const row = (this.row = at < 3 ? 12 + at * 12 : 88); this.deep = deep; this.size = size; this.at = at; this.age = 1e9; this.eye = new THREE.Vector3(1e9, 0, 0); this.dir = new THREE.Vector3(); this.sheet = sheet; const W = sheet.width, H = sheet.height;
    const l = (this.light = new THREE.DirectionalLight()), s = l.shadow, c = s.camera; s.map = sheet; s.mapSize.set(size, size); s._frameExtents.set(W / size, H / size); s._viewports[0].set(x / size, y / size, 1, 1); c.left = c.bottom = -ext; c.right = c.top = ext; c.near = 1; c.far = deep * 2; c.updateProjectionMatrix();
    this.cut = new THREE.Vector4(x, y, size, size); const o = at < 3 ? 48 + at * 4 : 100, k = size / 2; SHARED[o] = (x + k) / W; SHARED[o + 1] = (y + k) / H; SHARED[o + 2] = k / W; SHARED[o + 3] = k / H; SHARED[at < 3 ? 60 + at : 104] = 1 / ext;
  }
  /** Wider or narrower, for giants. */
  wide(e) { if (Math.abs(e / this.ext - 1) < 0.08) return; this.ext = e; const c = this.light.shadow.camera; c.left = c.bottom = -e; c.right = c.top = e; c.updateProjectionMatrix(); SHARED[this.at < 3 ? 60 + this.at : 104] = 1 / e; }
  /** Puts the box round a point, in whole steps of the sheet so that edges do not crawl. */
  aim(p, L) { const l = this.light, q = this.ext * 2 / this.size, t = l.target.position; R.set(0, 1, 0).cross(L).normalize(); Q.copy(L).cross(R); t.set(0, 0, 0).addScaledVector(R, Math.round(p.dot(R) / q) * q).addScaledVector(Q, Math.round(p.dot(Q) / q) * q).addScaledVector(L, p.dot(L)); l.position.copy(t).addScaledVector(L, this.deep); l.updateMatrixWorld(); l.target.updateMatrixWorld(); this.eye.copy(p); this.dir.copy(L); this.age = 0; }
  /** Tells the materials where this box now is. */
  tell() { const c = this.light.shadow.camera, e = m4.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse).elements, o = this.row; for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) SHARED[o + i * 4 + j] = e[j * 4 + i] * (i === 2 ? 0.5 : 1) + (i === 2 && j === 3 ? 0.5 : 0); }
}

/** Every tree and tall rock as one upright picture that faces the sun. Two triangles each. */
class Cards {
  constructor(max) {
    const g = (this.geo = new THREE.InstancedBufferGeometry()); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); this.max = max; this.n = 0; g.instanceCount = 0; g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
    this.at = [['iPos', 3], ['iSize', 4], ['iTurn', 2]].map(([k, n]) => { const a = new THREE.InstancedBufferAttribute(new Float32Array(max * n), n); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a); return a; }); this.uL = { value: new THREE.Vector3(0, 1, 0) };
    this.depth = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uL: this.uL, uFar: P.uFar, uFarG: P.uFarG },
      vertexShader: `attribute vec3 iPos; attribute vec4 iSize; attribute vec2 iTurn; uniform vec3 uL; uniform vec3 uFarG; varying vec2 vU; varying vec2 vQ; varying float vS;
        void main(){ float e=clamp(uL.y,0.,1.); vec2 f=normalize(uL.xz+vec2(1e-5,0.)); vec3 rt=vec3(f.y,0.,-f.x),up=e>.999?vec3(-f.x,0.,-f.y):normalize(vec3(0.,1.,0.)-uL*uL.y); float s=iTurn.y; vQ=vec2(position.x,position.y*2.-1.);
          vec3 w=iPos+rt*position.x*iSize.x*s+vec3(0.,(position.y*iSize.y+iSize.z)*s,0.)+up*vQ.y*iSize.x*s*.72*e; float v0=mod(floor(fract((atan(f.x,f.y)-iTurn.x)/6.2831853+1.)*8.+.5),8.);
          vS=e>.999?1.:0.; vU=(vec2(mod(iSize.w,2.)*8.+v0,floor(iSize.w/2.))+vec2(position.x*.49+.5,position.y*.98+.01))/uFarG.xz; gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }`,
      fragmentShader: `#include <packing>
        uniform sampler2D uFar; varying vec2 vU; varying vec2 vQ; varying float vS; void main(){ if(vS>.5?dot(vQ,vQ)>.72:texture2D(uFar,vU).a<.38) discard; gl_FragColor=packDepthToRGBA(gl_FragCoord.z); }` });
    this.mesh = new THREE.Mesh(g, this.depth); this.mesh.customDepthMaterial = this.depth; this.mesh.castShadow = true; this.mesh.frustumCulled = false; this.mesh.matrixAutoUpdate = false; this.eye = new THREE.Vector3(1e9, 0, 0); this.age = 1e9; this.cells = 0;
  }
  /** Collects what stands within r metres. The pictures are the ones the distant trees use. */
  list(flora, eye, r) {
    this.n = 0; this.eye.copy(eye); this.age = 0; this.wait = false; if (!flora?.ok || !flora.cells) return; const MT = flora.place.metas, [A, B, C] = this.at.map((q) => q.array); this.cells = flora.cells.size; let n = 0;
    for (const c of flora.cells.values()) { if (!c.n || c.layer === 'c' || Math.hypot(c.x - eye.x, c.z - eye.z) > r + c.rad || c.size < 40) continue; const M = c.M, S = c.S; for (let i = 0; i < c.n && n < this.max; i++) { if (c.hide[i]) continue; const m = MT[c.K[i]], k = m.k; if (k.type === 'plant' || k.h * S[i] < 1.8) continue; if (m.slot < 0) { if (!m.want) { m.want = 1; flora.jobs.push([2, m]); } this.wait = true; continue; } if (c.bare[i]) continue; m.used = flora.far.now; const o = i * 16, x = M[o + 12], z = M[o + 14]; if ((x - eye.x) ** 2 + (z - eye.z) ** 2 > r * r) continue;
      A[n * 3] = x; A[n * 3 + 1] = M[o + 13]; A[n * 3 + 2] = z; B[n * 4] = m.half; B[n * 4 + 1] = m.tall; B[n * 4 + 2] = m.foot; B[n * 4 + 3] = m.slot; C[n * 2] = Math.atan2(M[o + 8], M[o + 10]); C[n * 2 + 1] = S[i]; n++; } }
    this.n = n; for (const a of this.at) { a.clearUpdateRanges(); a.addUpdateRange(0, n * a.itemSize); a.needsUpdate = true; } this.geo.instanceCount = n; this.mesh.visible = n > 0;
  }
}

export class Shade {
  constructor(renderer, q) {
    this.r = renderer; this.q = q; const [n, m, l] = q.boxes, G0 = q.name === 'high' ? 1024 : 512, up = n[0] - Math.max(m[0], l[0]) >= G0, W = n[0] + m[0] + l[0] + (up ? 0 : G0), H = n[0]; const D = new THREE.DepthTexture(W, H, THREE.UnsignedIntType); D.compareFunction = THREE.LessEqualCompare; D.minFilter = D.magFilter = THREE.LinearFilter;
    this.sheet = new THREE.WebGLRenderTarget(W, H, { depthTexture: D, format: THREE.RedFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false }); this.sheet.scissorTest = true; this.map = D;
    this.boxes = [new Box(this.sheet, 0, 0, n[0], n[1], 170, 0), new Box(this.sheet, n[0], 0, m[0], m[1], 420, 1), new Box(this.sheet, n[0] + m[0], 0, l[0], l[1], 900, 2)]; this.big = new Box(this.sheet, up ? n[0] : n[0] + m[0] + l[0], up ? H - G0 : 0, G0, 16, 260, 3); this.bigRoot = new THREE.Group(); this.bigRoot.children = []; this.giant = null; this.cards = new Cards(q.name === 'low' ? 6000 : 14000); this.still = new THREE.Group(); this.still.children = [];
    // straight from above
    const S = (this.topN = q.name === 'low' ? 256 : 512); this.half = 112; this.top = new THREE.WebGLRenderTarget(S, S, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); const T = (this.topLight = new THREE.DirectionalLight()), s = T.shadow, c = s.camera; s.map = this.top; s.mapSize.set(S, S); c.left = c.bottom = -this.half; c.right = c.top = this.half; c.near = 0; c.far = 220; c.updateProjectionMatrix();
    const rt = (a, o) => new THREE.WebGLRenderTarget(a, a, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, ...o }); this.sky = rt(S / 2); this.sky1 = rt(S / 2); this.lamp = rt(256); this.topAge = 1e9; this.topEye = new THREE.Vector3(1e9, 0, 0); this.lampAge = 1e9; this.lampEye = new THREE.Vector3(1e9, 0, 0); this.lampHalf = 72; this.lamps = 0;
    const blur = (first) => new Pass(`${first ? '#include <packing>\nuniform sampler2D tT; uniform vec4 uAt; float top(vec2 u){ vec2 xz=uAt.xy+(u*2.-1.)*uAt.z; float g=textureLod(uField,wuv(xz),0.).r; float d=unpackRGBAToDepth(textureLod(tT,vec2(u.x,1.-u.y),0.)); return max(d<.9999?uAt.w+110.-d*220.:-1e4,g)-uAt.w; } vec2 S(vec2 u){ return vec2(top(clamp(u,0.,1.))); }' : 'uniform sampler2D tT; vec2 S(vec2 u){ return textureLod(tT,u,0.).rg; }'}
      void main(){ vec2 a=vec2(0.); float wa=0.,wb=0.; for(int i=-9;i<=9;i++){ float t=float(i)*1.75; vec2 h=S(vUv+vec2(${first ? 't,0.' : '0.,t'})/${(this.half * 2).toFixed(1)}); float u=exp(-t*t*.115),w=exp(-t*t*.0085); a+=h*vec2(u,w); wa+=u; wb+=w; } gl_FragColor=vec4(a/vec2(wa,wb),0.,1.); }`, { tT: { value: first ? this.top.texture : this.sky1.texture }, uAt: { value: new THREE.Vector4() } }); this.b1 = blur(true); this.b2 = blur(false);
    const lg = (this.lg = new THREE.InstancedBufferGeometry()); lg.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); lg.setIndex([0, 1, 2, 0, 2, 3]); this.maxL = 900; this.la = [new THREE.InstancedBufferAttribute(new Float32Array(this.maxL * 4), 4), new THREE.InstancedBufferAttribute(new Float32Array(this.maxL * 3), 3)]; lg.setAttribute('iL', this.la[0]); lg.setAttribute('iC', this.la[1]); lg.instanceCount = 0;
    this.lu = { uAt: { value: new THREE.Vector4() } }; const lm = new THREE.Mesh(lg, new THREE.ShaderMaterial({ uniforms: this.lu, depthTest: false, depthWrite: false, transparent: true, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, toneMapped: false, vertexShader: 'attribute vec4 iL; attribute vec3 iC; uniform vec4 uAt; varying vec2 q; varying vec4 c; void main(){ q=position.xy*iL.w; c=vec4(iC,iL.y-uAt.w); vec2 u=(iL.xz+q-uAt.xy)*uAt.z; gl_Position=vec4(u,0.,1.); q/=iL.w; }', fragmentShader: 'varying vec2 q; varying vec4 c; void main(){ float d=dot(q,q); if(d>1.) discard; float k=(1.-d)*(1.-d)/(1.+d*7.); vec3 e=c.rgb*k; gl_FragColor=vec4(e,(e.r+e.g+e.b)/3.*c.a); }' })); lm.frustumCulled = false; this.ls = new THREE.Scene(); this.ls.add(lm); this.lc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    for (const t of [this.sheet, this.top, this.sky, this.sky1, this.lamp]) renderer.initRenderTarget?.(t); const o = renderer.getRenderTarget(), cc = renderer.getClearColor(new THREE.Color()), ca = renderer.getClearAlpha(); renderer.setClearColor(0, 0); for (const t of [this.sky, this.lamp]) { renderer.setRenderTarget(t); renderer.clear(); } renderer.setRenderTarget(o); renderer.setClearColor(cc, ca);
    const vale = new THREE.WebGLRenderTarget(256, 256, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }), vp = new Pass('void main(){ vec2 xz=(vUv-.5)*uWorld; float s=0.,w=0.; for(int i=0;i<28;i++){ float a=float(i)*2.399963,r=sqrt((float(i)+.5)/28.); float h=max(Hb(xz+vec2(cos(a),sin(a))*r*330.,3),0.),k=(1.-r*r*.7)*exp(-h*.010); s+=h*k; w+=k; } gl_FragColor=vec4(s/max(w,1e-9),0.,0.,1.); }'); vp.render(renderer, vale); vp.dispose(); G.uVale.value = vale.texture; // how high the valley floors lie
    // the shadow step of three.js draws our boxes instead, inside the picture of the world only
    const sm = renderer.shadowMap, draw = sm.render.bind(sm); this.draw = draw; sm.render = (lights, scene, cam) => { if (this.arm && scene === this.arm) { this.arm = null; this.paint(scene, cam); } else draw(lights, scene, cam); };
    G.rwFar = { value: D }; G.rwLamp = { value: this.lamp.texture }; G.rwW = { value: SHARED }; this.t = 0; this.turn = 0;
  }
  /** Where the maps go this frame. focus = the player, look = way the camera faces. */
  update(dt, w, eye, look, focus) {
    const L = G.uSunDir.value, B = this.boxes, g = w.g; this.w = w; f.set(look.x, 0, look.z); const l = f.length(); if (l > 1e-3) f.multiplyScalar(1 / l); B[0].want = (B[0].want || new THREE.Vector3()).copy(focus).addScaledVector(f, B[0].ext * 0.42 * Math.min(1, l * 1.4));
    B[0].want.y = focus.y; for (let i = 1; i < 3; i++) { const b = B[i]; (b.want ||= new THREE.Vector3()).copy(eye).addScaledVector(f, b.ext * 0.3); b.age += dt; } const C = this.cards; C.age += dt; this.topAge += dt; this.lampAge += dt; const S = this.still.children; S.length = 0; for (const o of [w.places?.root, g.building?.root, C.mesh]) if (o?.isObject3D) S.push(o);
    // creatures: the near box grows with the one you wear, and the biggest one outside it gets a box of its own
    let big = null, bv = 0, near = B[0].ext0; for (const c of g.creatures?.list || []) { if (!(c.size > 4) || !c.body || c.gone) continue; if (c.worn) { near = Math.max(near, Math.min(46, c.size * 1.7)); continue; } const d = Math.hypot(c.pos.x - eye.x, c.pos.z - eye.z), v = c.size / (30 + d); if (d > 60 + c.size * 14 || v < bv || d + c.size * 0.6 < B[0].ext * 0.55) continue; bv = v; big = c; } B[0].wide(near); this.giant = big; this.shines = false; if (G.uNight.value > 0.01) for (const c of g.creatures?.list || []) if (SHINE[c.cls] && c.body && !c.gone && Math.abs(c.pos.x - eye.x) < 60 && Math.abs(c.pos.z - eye.z) < 60) { this.shines = true; break; }
    let on = 0; for (const s of w.places?.on?.values() || []) if (s.state === 'on') on++; if (on !== this.on) { this.on = on; this.fresh = 1; } this.all = this.all || dt > 100;
  }
  jump() { this.all = true; }
  /** Runs inside the main picture, when all places in the scene are up to date. */
  paint(scene, cam) {
    const w = this.w, sm = this.r.shadowMap; if (!w || !sm.enabled || !sm.autoUpdate) return; const L = G.uSunDir.value, B = this.boxes, C = this.cards, all = this.all, eye = G.uCam.value, dark = w.air.cave > 0.97; this.all = false;
    B[0].aim(B[0].want, L); this.one(B[0], scene, cam); const c = this.giant; SHARED[105] = 0; if (c?.body && !c.gone) { const b = c.body, was = b.visible; b.visible = true; this.big.wide(Math.max(6, c.size * 0.85)); v0.set(c.pos.x, c.pos.y + c.size * 0.3, c.pos.z); this.big.aim(v0, L); this.bigRoot.children[0] = b; this.one(this.big, this.bigRoot, cam); b.visible = was; SHARED[105] = 1; } if (dark) { SHARED[63] = 1; return; }
    if (all || C.age > 9 || (C.age > 0.6 && (C.eye.distanceToSquared(eye) > 900 || C.wait || w.flora?.cells?.size !== C.cells))) C.list(w.flora, eye, B[2].ext * 1.3);
    let todo = all ? 9 : 1; const go = (b, move, secs) => { if (todo <= 0) return; const turn = b.dir.dot(L); if (all || this.fresh > 0 && b.age > 0.3 || b.age > secs || b.eye.distanceToSquared(b.want) > move * move || turn < 0.99985) { b.aim(b.want, L); C.uL.value.copy(L); C.depth.uniformsNeedUpdate = true; this.one(b, this.still, cam); todo--; } };
    go(B[1], B[1].ext * 0.05, 1.5); go(B[2], B[2].ext * 0.08, 6); if (todo > 0 && (all || this.fresh > 0 || this.topAge > 7 || this.topEye.distanceToSquared(eye) > 260)) { this.above(cam); todo--; this.fresh = 0; } if (todo > 0 && (all || this.lampAge > (this.shines ? 0.12 : 3) || this.lampEye.distanceToSquared(eye) > 140)) this.glow(); SHARED[63] = 1;
  }
  one(b, root, cam) { this.sheet.scissor.copy(b.cut); b.light.shadow.needsUpdate = true; this.draw([b.light], root, cam); b.tell(); }
  above(cam) {
    const e = G.uCam.value, T = this.topLight, t = T.target.position, st = this.half * 2 / this.topN * 2, C = this.cards, r = this.r; const y = Math.round(this.w.landLow ?? e.y); t.set(Math.round(e.x / st) * st, y - 100, Math.round(e.z / st) * st); const yy = Math.max(y, Math.round(e.y) - 60); t.y = yy - 110; T.position.set(t.x, yy + 110, t.z); T.updateMatrixWorld(); T.target.updateMatrixWorld(); C.uL.value.set(0, 1, 0); C.depth.uniformsNeedUpdate = true; this.draw([T], this.still, cam);
    this.b1.u.uAt.value.set(t.x, t.z, this.half, yy); this.b1.render(r, this.sky1); this.b2.render(r, this.sky); SHARED[64] = t.x; SHARED[65] = t.z; SHARED[66] = 1 / this.half; SHARED[67] = yy; this.topAge = 0; this.topEye.copy(e);
  }
  /** All lamps around the eye, laid on the ground; creatures that shine by themselves are lamps too. */
  glow() {
    const e = G.uCam.value, w = this.w, H = this.lampHalf, A = this.la[0].array, C = this.la[1].array, y0 = Math.round(e.y), st = H * 2 / 256; let n = 0; this.lampAge = 0; this.lampEye.copy(e); const cx = Math.round(e.x / st) * st, cz = Math.round(e.z / st) * st, r = this.r;
    if (G.uNight.value > 0.01) { const add = (l, x, y, z) => { const R = l[6] * 1.15; if (n >= this.maxL || Math.abs(x - cx) > H + R || Math.abs(z - cz) > H + R || Math.abs(y - e.y) > 90) return; A[n * 4] = x; A[n * 4 + 1] = y; A[n * 4 + 2] = z; A[n * 4 + 3] = R; const k = l[7] * 6; C[n * 3] = l[3] * l[3] * k; C[n * 3 + 1] = l[4] * l[4] * k; C[n * 3 + 2] = l[5] * l[5] * k; n++; };
      for (const s of w.places?.on?.values() || []) if (s.view) for (const l of s.view.lamps) add(l, l[0] + s.p.x, l[1] + s.p.y, l[2] + s.p.z);
      for (const b of w.g.building?.bases || []) if (b.view && Math.hypot(b.x - cx, b.z - cz) < 160) for (const l of b.view.lamps) { const q = b.world({ x: l[0], y: l[1], z: l[2] }); add(l, q.x, q.y, q.z); } }
    if (G.uNight.value > 0.01) for (const c of w.g.creatures?.list || []) { const k = SHINE[c.cls]; if (!k || !c.body || c.gone || !c.body.visible) continue; const R = 3 + c.size * 2.6; if (n >= this.maxL || Math.abs(c.pos.x - cx) > H + R || Math.abs(c.pos.z - cz) > H + R) continue; A[n * 4] = c.pos.x; A[n * 4 + 1] = c.pos.y + c.size * 0.45; A[n * 4 + 2] = c.pos.z; A[n * 4 + 3] = R; C[n * 3] = k[0]; C[n * 3 + 1] = k[1]; C[n * 3 + 2] = k[2]; n++; }
    this.lamps = n; for (const a of this.la) { a.clearUpdateRanges(); a.addUpdateRange(0, n * a.itemSize); a.needsUpdate = true; } this.lg.instanceCount = n; this.lu.uAt.value.set(cx, cz, 1 / H, y0); const o = r.getRenderTarget(), ac = r.autoClear, cc = r.getClearColor(v2), ca = r.getClearAlpha(); r.setClearColor(0, 0); r.setRenderTarget(this.lamp); r.clear(); r.autoClear = false; if (n) r.render(this.ls, this.lc); r.setRenderTarget(o); r.autoClear = ac; r.setClearColor(cc, ca); SHARED[68] = cx; SHARED[69] = cz; SHARED[70] = 1 / H; SHARED[71] = y0;
  }
}
const v2 = new THREE.Color();
// how strongly a creature lights the ground round it at night, by class: red, green, blue
const SHINE = { light: [2.6, 1.75, 0.75], fire: [2.5, 1.05, 0.28], electric: [1.5, 1.45, 0.55], fairy: [0.95, 0.5, 0.85], magic: [0.6, 0.4, 1.1], poison: [0.35, 0.75, 0.2] };
