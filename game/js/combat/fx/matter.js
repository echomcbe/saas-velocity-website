// Parts of a creature that are fire or water themselves and move by themselves. The artist only names the material; the name says how it moves (or the table OWN below, for a file that is already packed):
//   flare…   every separate piece rises and falls, one after the other round the ring, faster and higher in anger, low in sleep (the collar of Frillare)
//   fall…    water that falls: white threads run down
//   run…     collars of foam run down, one below the other
//   film…    a thin skin of water: ripples go over it, a breath of rainbow in the edges
//   page     signs painted on the skin can leave it for a moment (Corvellum): info.wonder.u.uPg, up to three places: x, y, z in the rest pose, how empty (1 empty, on the way to 0 the sign writes itself back from top to bottom)
//   slosh…   lags behind when the creature moves and swings back (water in a pouch, soup in a pot); the lowest edge of each piece stays where it is
// All of it is done on the graphics side; only slosh… costs a few numbers per creature. The far model has none of it.
import * as THREE from 'three';
const OWN = { fire_07: { steam_fire: 'flare' }, magic_03: { skin: 'page' } }, KIND = /^(flare|fall|run|film|slosh)(?=[_\d.]|$)/i;
/** how the matter of this material moves, or '' */
export const moveOf = (id, name) => { const n = name || ''; return OWN[String(id).split('@')[0]]?.[n] || (KIND.exec(n) || [''])[0].toLowerCase(); };

/** every separate piece gets its foot (aMv.xyz), its place round the ring (aMv.w) and how far along it each point is (aMl: 0 foot, 1 tip). Once for each geometry */
export function prepare(mesh, kind) {
  const g = mesh.geometry, P = g.attributes.position, I = g.index; if (g.attributes.aMv || (kind !== 'flare' && kind !== 'slosh') || !I) return; const n = P.count, up = new Int32Array(n), key = new Map(), a = new THREE.Vector3(), mid = new THREE.Vector3(), all = new Map();
  for (let i = 0; i < n; i++) { const q = `${P.getX(i).toFixed(4)},${P.getY(i).toFixed(4)},${P.getZ(i).toFixed(4)}`, o = key.get(q); up[i] = o === undefined ? (key.set(q, i), i) : o; }
  const top = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }; for (let i = 0; i < I.count; i += 3) { const x = top(I.getX(i)); up[top(I.getX(i + 1))] = x; up[top(I.getX(i + 2))] = x; }
  for (let i = 0; i < n; i++) mid.add(a.fromBufferAttribute(P, i)); mid.divideScalar(n); const low = kind === 'slosh', far = (q) => (low ? q.y : q.distanceTo(mid));
  for (let i = 0; i < n; i++) { const d = far(a.fromBufferAttribute(P, i)), k = top(i), o = all.get(k) || { lo: Infinity, hi: -Infinity, base: new THREE.Vector3() }; if (d < o.lo) { o.lo = d; o.base.copy(a); } if (d > o.hi) o.hi = d; all.set(k, o); }
  const M = new Float32Array(n * 4), L = new Float32Array(n); for (let i = 0; i < n; i++) { const o = all.get(top(i)), d = far(a.fromBufferAttribute(P, i)); o.base.toArray(M, i * 4); M[i * 4 + 3] = Math.atan2(o.base.x - mid.x, o.base.y - mid.y); L[i] = o.hi - o.lo > 1e-6 ? (d - o.lo) / (o.hi - o.lo) : 0; } g.setAttribute('aMv', new THREE.BufferAttribute(M, 4)); g.setAttribute('aMl', new THREE.BufferAttribute(L, 1));
}

const VERT = {
  flare: ['#include <begin_vertex>', '{ float ma=aMv.w,mp=.5+.5*cos(ma-6.2832*uWM.x*.55),mq=.5+.5*cos(ma*2.+uWM.w*1.9+1.); mp*=mp*mp; float mk=(.70+.42*mp+.12*mq+.05*sin(uWM.w*13.+ma*9.))*mix(.55,1.,min(1.,uWM.z)); transformed=aMv.xyz+(transformed-aMv.xyz)*mix(1.,mk,smoothstep(0.,.35,aMl)); }'],
  slosh: ['#include <skinning_vertex>', 'transformed+=uMv.xyz*aMl*aMl;'],
  film: ['#include <skinning_vertex>', '{ vec3 mq=(transformed-uWZ.xyz)*uWZ.w; transformed+=normalize(objectNormal)*(sin(mq.y*31.-uWM.w*2.3)+sin(mq.x*27.+mq.z*19.+uWM.w*1.7))*.0022/uWZ.w; }'],
};
const PAGE = { r: 0.078, paper: 'vec3(.939,.840,.631)' };
const FRAG = {
  fall: 'float m1=crN(vec3(mq.x*34.,mq.y*4.+uWM.w*1.5,mq.z*34.)),m2=crN(vec3(mq.x*71.,mq.y*9.+uWM.w*2.3,mq.z*71.)); float mf=smoothstep(.52,.80,m1*.62+m2*.46);',
  run: 'float mb=fract(mq.y*5.+uWM.w*.32+crN(mq*8.)*.35),m2=crN(vec3(mq.x*48.,mq.y*20.+uWM.w*1.4,mq.z*48.)); float mf=smoothstep(.0,.05,mb)*smoothstep(.34,.05,mb)*smoothstep(.22,.62,m2+.25*smoothstep(.16,.04,mb));',
  film: 'float m1=.5+.5*sin(mq.y*31.-uWM.w*2.3+crN(mq*7.)*4.),m2=.5+.5*sin(mq.x*27.+mq.z*19.+uWM.w*1.7); float mf=pow(m1,9.)*.55+pow(m1*m2,5.)*.5; float me=1.-saturate(abs(dot(normalize(vViewPosition),normalize(vNormal)))); outgoingLight*=mix(vec3(1.),.75+.5*cos(6.2832*(vec3(0.,.33,.67)+me*1.3+m1*.25)),me*.8);',
};
FRAG.slosh = FRAG.film;
/** writes the movement into the shader of a creature (called by dress in wonder.js, after its own lines) */
export function moving(s, kind) {
  if (kind === 'page') {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPg; uniform vec4 uPgA;').replace('#include <skinning_vertex>', '#include <skinning_vertex>\nvPg=(bindMatrix*vec4(position,1.)).xyz*uPgA.w+uPgA.xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vPg; uniform vec4 uPg[3];').replace('#include <color_fragment>', `#include <color_fragment>
 float pgK=0.,pgL=0.; for(int i=0;i<3;i++){ vec4 g=uPg[i]; if(g.w<=0.) continue; vec3 d=(vPg-g.xyz)/${PAGE.r}; float in_=smoothstep(1.,.86,length(d)),line=g.w*2.5-1.25; pgK=max(pgK,in_*smoothstep(-.06,.06,line-d.y)); pgL=max(pgL,in_*exp(-abs(d.y-line)*9.)*step(g.w,.999)); } diffuseColor.rgb=mix(diffuseColor.rgb,${PAGE.paper},pgK);`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance=totalEmissiveRadiance*(1.-pgK)+vec3(1.,.72,.36)*pgL*1.4;');
    return;
  }
  const V = VERT[kind], f = FRAG[kind]; if (V) s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + (kind === 'film' ? '' : 'attribute vec4 aMv; attribute float aMl;\n') + 'uniform vec4 uMv;').replace(V[0], V[0] + '\n' + V[1]);
  if (f) s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `{ vec3 mq=(vCr-uWZ.xyz)*uWZ.w; ${f} outgoingLight=mix(outgoingLight,outgoingLight*1.7+vec3(.9,1.,1.05)*dot(outgoingLight,vec3(.33))*.8,clamp(mf,0.,1.)); diffuseColor.a=max(diffuseColor.a,min(1.,mf)*.92*step(.02,diffuseColor.a)); }\n#include <opaque_fragment>`);
}

const p = new THREE.Vector3(), q = new THREE.Vector3(), m = new THREE.Matrix4();
/** water that lags behind: a weight on a spring, pulled by the bone that carries it. out: where the tips are, in the space of the creature */
export class Slosh {
  constructor(bone, root, size, out) { this.b = bone; this.root = root; this.size = size; this.out = out; this.x = new THREE.Vector3(); this.v = new THREE.Vector3(); this.at = null; this.sp = new THREE.Vector3(); }
  step(dt) {
    if (dt <= 0) return; p.setFromMatrixPosition(this.b.matrixWorld); if (!this.at || p.distanceTo(this.at) > this.size * 2) { this.at = (this.at || p.clone()).copy(p); this.sp.set(0, 0, 0); this.x.set(0, 0, 0); this.v.set(0, 0, 0); return; }
    q.subVectors(p, this.at).divideScalar(dt); this.at.copy(p); const pull = q.clone().sub(this.sp); this.sp.copy(q); const lim = this.size * 6; if (pull.length() > lim) pull.setLength(lim); this.v.addScaledVector(pull, -0.35); for (let n = Math.ceil(dt / 0.02), h = dt / n; n > 0; n--) { this.v.addScaledVector(this.x, -46 * h).multiplyScalar(Math.exp(-2.6 * h)); this.x.addScaledVector(this.v, h); }
    const top = this.size * 0.09; if (this.x.length() > top) { this.x.setLength(top); this.v.multiplyScalar(0.7); } p.copy(this.x).transformDirection(m.copy(this.root.matrixWorld).invert()).multiplyScalar(this.x.length() / (this.root.matrixWorld.getMaxScaleOnAxis() || 1)); this.out.set(p.x, p.y * 0.4, p.z, 0);
  }
}
/** Parts that jump one step when their owner strikes and creep back: the wave of rock over Ratelgar. way: metres, in the space of the creature (x right, y up, z forward) */
const SLIP = { earth_07: { bone: 'veil0', way: [0, -0.07, 0.19] } };
export function slips(info, root, bones) {
  const L = SLIP[info.key], b = L && bones.find((q) => q.name === L.bone); if (!b) return null; const own = bones.map((q, k) => { while (q && q !== b && q.isBone) q = q.parent; return q === b ? k : -1; }).filter((k) => k >= 0), o = { x: 0, from: 0, t: 99, way: L.way, go() { this.from = this.x; this.t = 0; }, step(dt) { if (this.t > 4) return; this.t += dt; const u = this.t; this.x = u < 0.1 ? this.from + (1.12 - this.from) * (u / 0.1) : u < 0.22 ? 1.12 - 0.12 * (u - 0.1) / 0.12 : u < 1 ? 1 : Math.max(0, 1 - (u - 1) / 2.4); if (u >= 1) this.x *= this.x * (3 - 2 * this.x); } };
  for (const sk of new Set(info.meshes.map((q) => q.skeleton))) { const base = sk.update; sk.update = function () { base.call(this); if (o.x < 1e-3) return; p.set(o.way[0], o.way[1], o.way[2]).multiplyScalar(o.x).applyMatrix4(root.matrixWorld).sub(q.setFromMatrixPosition(root.matrixWorld)); const D = this.boneMatrices; for (const k of own) { D[k * 16 + 12] += p.x; D[k * 16 + 13] += p.y; D[k * 16 + 14] += p.z; } if (this.boneTexture) this.boneTexture.needsUpdate = true; }; }
  return o;
}
/** the bone that carries most of a mesh */
export function carrier(mesh) { const J = mesh.geometry.attributes.skinIndex, W = mesh.geometry.attributes.skinWeight, n = new Map(); if (!J) return null; for (let i = 0; i < J.count; i += 3) { let k = 0; for (let c = 1; c < 4; c++) if (W.getComponent(i, c) > W.getComponent(i, k)) k = c; const j = J.getComponent(i, k); n.set(j, (n.get(j) || 0) + 1); } return mesh.skeleton.bones[[...n].sort((a, b) => b[1] - a[1])[0]?.[0] ?? 0]; }
