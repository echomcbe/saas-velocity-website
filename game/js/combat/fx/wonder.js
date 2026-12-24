// The wonder layer: what makes a creature more than an animal. Light travels along its glowing lines and follows its mood, marked parts of the skin open into another sky, marked ends dissolve,
// orbs circle, a soft rim in the class colour shows it at dusk, and its steps leave something behind for a moment.
//   attachWonder(info, root, template, cls)   called once by creatures/model.js for every loaded copy. The artists' marks come from the file (tools/forge/wonder.py, MAGIC.md "How to mark magic for the game").
//   info.wonder.mood = 'calm' | 'angry' | 'hurt' | 'sleep' | 'faint'     set by the game loop below; films may set it themselves (info.wonder.hold = true keeps it)
//   new Wonders(fx).update(dt)                moods, drifting motes and traces of all living copies
import * as THREE from 'three';
import { SKYLIB, SKIES } from './wonder_sky.js';
import { Pool, material, U, footOf } from './gpu.js';
import { T } from './atlas.js';
import { ownPal, pal, CLASSES } from './palette.js';
import { Doubles } from './double.js';
import { Bringers } from './bring.js';
import { Powers } from './power.js';
import { moveOf, prepare, moving, Slosh, carrier, slips } from './matter.js';

const LIVE = new Set(), DUSK = { value: 0 }, SOFT = { mist: 1, smoke: 1, light: 1 };
const MOOD = { calm: [0.30, 0.45, 1, 0], angry: [1.15, 1, 1.3, 0], hurt: [0.7, 0.7, 0.8, 0.75], sleep: [0.12, 0.3, 0.38, 0], faint: [0.05, 0, 0.12, 0] }; // speed, how deep the wave is, brightness, flicker
const v = new THREE.Vector3(), w = new THREE.Vector3(), c = new THREE.Color(), m4 = new THREE.Matrix4(), m5 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0);
const hash = (s) => { let h = 7; for (const k of String(s)) h = (h * 31 + k.charCodeAt(0)) % 9973; return h / 9973; };

// ---------------------------------------------------------------- the skin
const FHEAD = /* glsl */`uniform vec4 uWM,uWZ,uWR; varying vec2 vWo;
`, WINDOW = /* glsl */`uniform vec4 uWH,uWE; uniform vec3 uWA,uWB,uWC; float wK=1.;
#define WK wK
float wat(float y,float x){ return atan(y,x); }
`;
function dress(m, u, o, move = '') {
  const old = m.onBeforeCompile, key = m.customProgramCacheKey?.() || '', win = o.sky && m.metalnessMap, id = 'W' + (win ? o.sky : '') + (o.ends ? (o.soft ? 's' : 'h') : '') + (o.flow ? 'f' : '') + (move ? 'M' + move : ''); if (o.ends) m.side = THREE.DoubleSide;
  m.onBeforeCompile = function (s, R) {
    old?.call(m, s, R); Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 _wonder; varying vec2 vWo; uniform vec4 uWM,uWZ;').replace('#include <skinning_vertex>', `#include <skinning_vertex>\nvWo=_wonder;${o.flow ? ' if(_wonder.y>.002){ float wq=dot(transformed-uWZ.xyz,vec3(2.1,3.7,2.9))*uWZ.w; float wk=_wonder.y*_wonder.y/uWZ.w*.030*(.8+.5*uWM.y); transformed+=vec3(-.810,0.,.587)*(sin(uWM.w*2.1-wq*3.1)+.5*sin(uWM.w*3.7-wq*5.3+1.7))*wk+vec3(-.425,.690,-.586)*wk*.6*sin(uWM.w*1.6-wq*2.3); }' : ''}`);
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FHEAD + (win || o.ends ? (win ? WINDOW : 'uniform vec3 uWB,uWC;\n#define WK 1.\nfloat wat(float y,float x){ return atan(y,x); }\n') + SKYLIB : '') + (win ? SKIES[o.sky] : ''));
    if (o.ends) f = f.replace('#include <color_fragment>', `#include <color_fragment>\n float wBurn=0.; if(vWo.x>.002){ vec3 wq=(vCr-uWZ.xyz)*uWZ.w*11.; float wa=wend(wq.x,wq.y,-wq.z,vWo.x,uWM.w*.4,${o.soft ? '0.' : '1.'}); ${o.soft ? 'float wd=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); if(wa<=wd*.96+.02) discard; wBurn=vWo.x*ss(1.,.35,wa)*.5;' : 'if(wa<.5) discard; wBurn=vWo.x*ss(1.,.2,wend(wq.x,wq.y,-wq.z,min(1.,vWo.x+.07),uWM.w*.4,1.));'} }`);
    f = f.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n { float wl=distance(vCr,uWZ.xyz)*uWZ.w; float wv=.5+.5*cos(6.2832*(wl*1.5-uWM.x)); totalEmissiveRadiance*=uWM.z*(1.-.30*uWM.y+uWM.y*.95*wv*wv*wv); }');
    f = f.replace('vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;', `vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance; { vec3 wn3=normalize(vNormal); float wf3=1.-saturate(abs(dot(normalize(vViewPosition),wn3)));
${o.ends ? 'if(!gl_FrontFacing&&vWo.x>.002) outgoingLight=mix(uWB,uWC,.35+.5*vWo.x)*(.75+.35*wf3); outgoingLight+=mix(uWB,uWC,.65)*wBurn;' : ''}
${win ? `float ww=wcover(texture2D(metalnessMap,vMetalnessMapUv).b); if(ww>.002){ vec2 wd=(-vViewPosition-uWH.xyz).xy*uWH.w+wn3.xy*.07; vec2 wp=fwidth(vViewPosition.xy)*uWH.w; wK=smoothstep(.0085,.0025,max(wp.x,wp.y)); vec3 wq=wsky(wd.x,wd.y,uWE.x,uWE.y,uWE.z,uWA,uWB,uWC); wq=mix(mix(uWA,uWB,.42),wq,.30+.70*wK); outgoingLight=mix(outgoingLight,wpane(wq,texture2D(metalnessMap,vMetalnessMapUv).b,wf3*wf3,uWC)*uWE.w,ww); }` : ''}
 outgoingLight+=uWR.rgb*uWR.a*wf3*wf3*wf3*(.6+.4*wn3.y); }`);
    s.fragmentShader = f; if (move) moving(s, move);
  };
  m.userData.bare = [old, key]; m.customProgramCacheKey = () => key + id; m.needsUpdate = true;
}
/** the shadow of a creature must not show the ends that have dissolved */
let shade = null, empty = null; const AIR = { light: 1, mist: 1, smoke: 1, wind: 1, air: 1, water: 1, stars: 1 };
/** half-faded parts throw a dotted shadow that the soft edges of the shadow map turn into a pale one; what is only light, wind, water or mist throws none (aAir) */
function thinShadow() { if (shade) return shade; shade = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }); shade.onBeforeCompile = (s) => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 _wonder; attribute float aAir; varying float vWd;').replace('#include <skinning_vertex>', '#include <skinning_vertex>\nvWd=_wonder.x+aAir*2.;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vWd;').replace('#include <map_fragment>', '#include <map_fragment>\nif(vWd>.02&&smoothstep(.0,.42,vWd)>=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))) discard;'); }; shade.customProgramCacheKey = () => 'wonder-shadow2'; return shade; }
/** for shadows, wisps and halos that are a mesh of their own */
function noShadow() { if (empty) return empty; empty = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, colorWrite: false, depthWrite: false }); return empty; }
/** rings and veils that mostly dissolve are made of air: every point that hangs on such a bone gets aAir = 1. Once for each geometry */
function airy(m) { const g = m.geometry, W = g.attributes._wonder, J = g.attributes.skinIndex, K = g.attributes.skinWeight; if (g.attributes.aAir || !W || !J) return; const names = m.skeleton.bones.map((b) => (/^(ring|veil|halo|wisp|ribbon|trail|mist|flow)/i.exec(b.name) || [])[1]?.toLowerCase()), F = {}, main = new Uint16Array(W.count), out = new Uint8Array(W.count); for (let i = 0; i < W.count; i++) { let k = 0; for (let c = 1; c < 4; c++) if (K.getComponent(i, c) > K.getComponent(i, k)) k = c; const n = names[(main[i] = J.getComponent(i, k))]; if (n) { const e = (F[n] ||= [0, 0]); e[0]++; if (W.getX(i) > 0.02) e[1]++; } } for (let i = 0; i < W.count; i++) { const e = F[names[main[i]]]; if (e && e[1] > e[0] * 0.5) out[i] = 255; } g.setAttribute('aAir', new THREE.BufferAttribute(out, 1, true)); }

// ---------------------------------------------------------------- one copy
/** three or more bones called orb0, orb1 ... that share a parent circle round their common middle; one or two hover where they are */
function orbits(tpl) {
  if (tpl.userData.orbits) return tpl.userData.orbits; const by = new Map(), out = []; tpl.updateMatrixWorld(true); tpl.traverse((o) => { if (o.isBone && /^orb\d*$/.test(o.name)) { const l = by.get(o.parent) || []; l.push(o); by.set(o.parent, l); } });
  for (const [p, l] of by) { const P = l.map((o) => o.position.clone()), mid = new THREE.Vector3(); for (const a of P) mid.add(a); mid.divideScalar(P.length); let ax = null; if (P.length > 2) { ax = new THREE.Vector3(); for (let i = 0; i < P.length; i++) ax.add(v.subVectors(P[i], mid).cross(w.subVectors(P[(i + 1) % P.length], mid)).clone()); if (ax.length() < 1e-6) ax.set(0, 1, 0); ax.normalize(); } out.push({ parent: p.name, names: l.map((o) => o.name), mid, ax }); } return (tpl.userData.orbits = out);
}
export function attachWonder(info, root, tpl, cls = 'light') {
  if (!root || !info?.materials || info.far) return null; let W = null; tpl.traverse((o) => { W ||= o.userData?.wonder; }); const P = ownPal(info.id) || pal(cls), size = W?.size || Math.max(info.height, info.length), own = W?.colors && !info.placeholder, V = info.rec?.variant || info.variant;
  const col = (i, d) => { c.set(own && !V ? W.colors[i] : '#000'); return own && !V ? new THREE.Vector3(c.r, c.g, c.b) : new THREE.Vector3(...d); }, A = col(0, P.deep), B = col(1, P.main), C = col(2, P.hot); if (V?.tones) [A, B, C].forEach((q, i) => { c.set(V.tones[i]); q.set(c.r, c.g, c.b); }); if (V?.glow) { c.set(V.glow); C.set(c.r, c.g, c.b).lerp(w.set(1, 1, 1), 0.25); }
  const bones = info.meshes[0].skeleton.bones, bone = (n) => bones.find((b) => b.name === n), h = W?.heart, H = (h && bone(h[0])) || bone('chest') || bone('spine') || bones[0], off = h && H.name === h[0] ? new THREE.Vector3(h[1], h[2], h[3]) : new THREE.Vector3(), seed = hash(info.id) * 40; root.updateWorldMatrix(true, true);
  const rest = v.copy(off).applyMatrix4(H.matrixWorld).applyMatrix4(m4.copy(root.matrixWorld).invert()).clone();
  const u = { uWM: { value: new THREE.Vector4(seed, 0.45, 1, seed) }, uWZ: { value: new THREE.Vector4(rest.x, rest.y, rest.z, 1 / size) }, uWR: { value: new THREE.Vector4(P.main[0] * 0.55 + P.hot[0] * 0.45, P.main[1] * 0.55 + P.hot[1] * 0.45, P.main[2] * 0.55 + P.hot[2] * 0.45, 0) }, uWH: { value: new THREE.Vector4(0, 0, 0, 1) }, uWE: { value: new THREE.Vector4(0, 0, seed, 1) }, uWA: { value: A }, uWB: { value: B }, uWC: { value: C }, uMv: { value: new THREE.Vector4() } };
  const o = { sky: W?.sky && SKIES[W.sky] ? W.sky : null, ends: !!W?.ends, soft: !!SOFT[W?.into], flow: !!W?.flow }; { const sk = info.meshes[0].skeleton, A = new THREE.Matrix4().copy(root.matrixWorld).invert().multiply(sk.bones[0].matrixWorld).multiply(sk.boneInverses[0]); /* from the packed numbers of the file to metres, in the pose the artist built */ info.unfit = A.clone().invert(); if (info.materials.some((m) => moveOf(info.id, m.name) === 'page')) { const e = A.elements; u.uPg = { value: [0, 1, 2].map(() => new THREE.Vector4(0, 0, 0, 0)) }; u.uPgA = { value: new THREE.Vector4(e[12], e[13], e[14], A.getMaxScaleOnAxis()) }; } } for (const m of info.materials) if (!m.userData.eye) dress(m, u, o, moveOf(info.id, m.name)); let slosh = null; for (const m of info.meshes) if (!m.userData.eye) { const mv = moveOf(info.id, m.material.name); if (mv) prepare(m, mv); if (mv === 'slosh' && !slosh) slosh = new Slosh(carrier(m), root, size, u.uMv.value); if (/shade|wisp|corona|halo|mist|glow/i.test(m.material.name || '')) m.customDepthMaterial = noShadow(); else if (o.ends) { if (AIR[W.into]) airy(m); m.customDepthMaterial = thinShadow(); } }
  const rings = orbits(tpl).map((r) => ({ ...r, on: bone(r.names[0])?.parent, list: r.names.map((n) => { const b = bone(n); return bones.map((q, k) => { while (q && q !== b && q.isBone) q = q.parent; return q === b ? k : -1; }).filter((k) => k >= 0); }) })), S = { info, root, W, u, cls, size, seed, mood: 'calm', hold: false, rim: 0, now: MOOD.calm.slice(), last: performance.now() / 1000, ex: 0, spots: (W?.spots || []).map((s) => [bone(s[0]), new THREE.Vector3(s[1], s[2], s[3])]).filter((s) => s[0]), pulse: W?.pulse ?? 1, src: null, heart: [H, off], head: bone('head'), breast: bone('chest') || bone('spine') || H, slot: -1, show: 0, lift: 0, charge: null, at: new THREE.Vector3(), was: new THREE.Vector3(), vel: new THREE.Vector3(), seen: 0, next: Math.random(), foot: null };
  { const q = W?.power, b = q && bone(q[0]); if (b) S.src = { b, o: new THREE.Vector3(q[1], q[2], q[3]), r: (q[4] || 0.13) * size }; }
  for (const [n, k] of [['setDissolve', 'gone'], ['setLight', 'lit']]) { const f = info[n]; S[k] = 0; if (f) info[n] = (a, col_) => { S[k] = a; return f(a, col_); }; } // a body that dissolves or turns to light lets its element go
  // orbs: turned on the graphics side only, so the animator's bones stay as they are
  if (rings.length) for (const sk of new Set(info.meshes.map((m) => m.skeleton))) { const base = sk.update; sk.update = function () { base.call(this); const D = this.boneMatrices; for (const r of rings) if (r.on) r.list.forEach((own_, i) => { const t = S.u.uWM.value.w; if (r.ax) { m4.makeTranslation(r.mid.x, r.mid.y, r.mid.z).multiply(m5.makeRotationFromQuaternion(q4.setFromAxisAngle(r.ax, t * 0.55))).multiply(m5.makeTranslation(-r.mid.x, -r.mid.y, -r.mid.z)); } else m4.identity(); const y = Math.sin(t * 1.3 + i * 2.1) * size * 0.012; m4.premultiply(m5.makeTranslation(0, y, 0)); m4.premultiply(r.on.matrixWorld).multiply(m5.copy(r.on.matrixWorld).invert()); for (const k of own_) m5.fromArray(D, k * 16).premultiply(m4).toArray(D, k * 16); }); if (this.boneTexture) this.boneTexture.needsUpdate = true; }; }
  S.slip = slips(info, root, bones);
  const see = (ren, scene, cam) => {
    const now = performance.now() / 1000, dt = Math.min(0.1, now - S.last), M = u.uWM.value; if (dt > 0) { S.last = now; slosh?.step(dt); S.slip?.step(dt); const to = MOOD[S.mood] || MOOD.calm, k = 1 - Math.exp(-dt * 3); for (let i = 0; i < 4; i++) S.now[i] += (to[i] - S.now[i]) * k; M.x = (M.x + dt * S.now[0]) % 1000; M.w += dt; M.y = S.now[1] * S.pulse; const fl = S.now[3] > 0.02 ? 1 - S.now[3] * Math.max(0, Math.sin(M.w * 23) * Math.sin(M.w * 7.3 + 1) - 0.1) : 1; M.z = S.now[2] * fl; u.uWR.value.w = S.rim; u.uWE.value.z += dt * (0.7 + 0.5 * S.now[0]); u.uWE.value.w = (0.5 + 0.5 * Math.min(1.15, S.now[2])) * (0.4 + 0.6 * fl); }
    S.seen = now; if (!o.sky) return; const e = v.copy(off).applyMatrix4(H.matrixWorld), sc = root.matrixWorld.getMaxScaleOnAxis() || 1; w.setFromMatrixPosition(cam.matrixWorld).sub(e); let a = Math.atan2(w.x, w.z); a += Math.round((S.ex - a) / (Math.PI * 2)) * Math.PI * 2; S.ex = a; u.uWE.value.x = a; u.uWE.value.y = Math.atan2(w.y, Math.hypot(w.x, w.z)); e.applyMatrix4(cam.matrixWorldInverse); u.uWH.value.set(e.x, e.y, e.z, 1 / (sc * (W.span || size)));
  };
  for (const m of info.meshes) if (!m.userData.eye) m.onBeforeRender = see; const end = info.dispose; info.dispose = () => { LIVE.delete(S); S.leaves?.(); end?.(); }; LIVE.add(S); return (info.wonder = S);
}

// ---------------------------------------------------------------- traces: small pictures that lie on the slope where a foot came down
const KINDS = ['blossoms', 'leaves', 'frost', 'embers', 'ripples', 'light', 'stars', 'dust', 'bubbles', 'sparks', 'shadow', 'mist', 'cracks', 'swirl', 'puddle'];
const TVS = /* glsl */`
attribute vec4 i0,i1,i2,i3; // centre birth | slope x z radius life | colour kind | colour2 seed
varying vec2 vP,vLow; varying vec4 vA,vB; varying vec2 vT;
void main(){ float age=uT-i0.w,u=age/i1.w; if(age<0.||u>=1.){ gl_Position=GONE; return; } vP=position.xy; vec2 d=position.xy*i1.z; vec4 mv=viewMatrix*vec4(i0.x+d.x,i0.y+dot(d,i1.xy)+.035,i0.z+d.y,1.); mv.xyz*=1.-.010/max(1.,1.+length(mv.xyz)*.05); gl_Position=projectionMatrix*mv; vA=i2; vB=i3; vT=vec2(u,age); vLow=gl_Position.yw; }`;
const TFS = /* glsl */`
float back(float x){ float y=clamp(x,0.,1.)-1.; return 1.+y*y*(2.9*y+1.9); }
float outc(float x){ x=1.-clamp(x,0.,1.); return 1.-x*x*x; }
varying vec2 vP,vLow; varying vec4 vA,vB; varying vec2 vT;
void main(){ float r=length(vP); if(r>1.) discard; int k=int(vA.w+.5); float u=vT.x,t=vT.y,sd=vB.w; float out_=smoothstep(1.,.45,u)*mix(.22,1.,smoothstep(-.98,-.52,vLow.x/max(vLow.y,.001))); vec3 A=vA.rgb,B=vB.rgb,c=A; float a=0.,add=0.; vec2 p=rot(sd*6.283)*vP;
  if(k<=1||k==6){ for(int i=0;i<5;i++){ float f=float(i),h=h1(f*3.1+sd*17.),g=h1(f*7.7+sd*5.); if(i==4&&h<.5) break; float an=f*2.4+h; vec2 o=vec2(cos(an),sin(an))*(.18+.52*g); float open=back(clamp((t-f*.07)*3.2,0.,1.)); vec2 q=rot(h*6.28)*(p-o); float R=(.17+.09*h)*open; if(R<.01) continue; float l=length(q)/R;
      if(k==0){ float an5=atan(q.y,q.x); float pe=.62+.38*abs(cos(an5*2.5)); float s=smoothstep(pe,pe-.12,l); c=mix(c,mix(A,B,.25+.75*l),s); c=mix(c,vec3(1.,.72,.28),smoothstep(.30,.20,l)); a=max(a,s); }
      else if(k==1){ q/=R; float w_=.42*(1.-q.x*q.x); float s=smoothstep(.0,.08,w_-abs(q.y)); c=mix(c,mix(A,B,.3+.6*step(0.,q.y))*(.75+.4*smoothstep(.05,.0,abs(q.y))),s); a=max(a,s); }
      else { q/=R; float s=exp(-l*l*7.)+smoothstep(1.,.0,abs(q.x)+abs(q.y)*9.)+smoothstep(1.,.0,abs(q.y)+abs(q.x)*9.); s*=.6+.4*sin(t*4.+f*2.); c=B; a=max(a,s*.9); add=.9; } } if(k<2) c*=lit(); }
  else if(k==2){ float an=atan(p.y,p.x),s6=abs(mod(an,PI/3.)-PI/6.); vec2 q=vec2(cos(s6),sin(s6))*r; float gr=outc(t*1.6); float arm=smoothstep(.03,.008,q.y)*step(r,.95*gr); float br=0.; for(int i=1;i<5;i++){ float x=float(i)*.2; vec2 b=q-vec2(x,0.); float d=abs(b.y-b.x*1.5)/1.8; br=max(br,smoothstep(.026,.006,d)*step(0.,b.y)*step(b.y,.24*(1.-x*.7))*step(x+.1,gr)); } float ha=smoothstep(.95*gr,.1,r)*.30; c=mix(A,B,.75); a=max(max(arm,br)*.95,ha); add=.12; }
  else if(k==3){ float n=nz(p*.23+sd).g; float s=smoothstep(.95,.35,r+n*.3); float cr=smoothstep(.13,.0,abs(n-.5)); float hot=smoothstep(.75,.0,u); c=mix(vec3(.02,.010,.008),mix(A,B,hot*cr)*1.6,cr*hot); a=s*mix(.55,.95,cr*hot); add=cr*hot*.6; }
  else if(k==4){ float e=0.; for(int i=0;i<3;i++){ float R=outc((t-float(i)*.22)/1.7)*.95; e=max(e,step(.02,R)*smoothstep(.055,.0,abs(r-R))*(1.-R)); } c=mix(A,B,.7); a=e*1.3; add=.35; }
  else if(k==5){ float g=exp(-r*r*5.); float ri=smoothstep(.05,.0,abs(r-.30-.45*outc(t*.9)))*(1.-u); c=mix(A,B,.5+.5*g); a=g*.60+ri*.5; add=.85; }
  else if(k==7){ float n=nz(p*.2+sd+t*.02).r; a=smoothstep(1.,.2,r+n*.4)*.40; c=A*lit(); }
  else if(k==8){ for(int i=0;i<5;i++){ float f=float(i),h=h1(f*3.1+sd*17.); float an=f*2.4+h; vec2 q=p-vec2(cos(an),sin(an))*(.2+.5*h1(f*7.7+sd)); float R=(.08+.10*h)*step(t,1.+h*2.); float l=length(q); a=max(a,smoothstep(.02,.0,abs(l-R))*step(.02,R)+smoothstep(R,R*.6,l)*.15); } c=mix(A,B,.8); add=.3; }
  else if(k==9){ float s=floor(t*11.); float n=nz(p*.35+vec2(h1(s+sd),h1(s+3.))).g; a=smoothstep(.05,.0,abs(n-.55))*smoothstep(1.,.3,r)*step(.35,h1(s*1.7+sd)); c=mix(A,B,.6); add=.9; }
  else if(k==10){ float gr=outc(t*2.); float mo=smoothstep(.02,-.02,r-.62*gr)*smoothstep(-.02,.03,length(p-vec2(.21,.08)*gr)-.52*gr); float sh=exp(-r*r*4.5)*.26; c=mix(A*.22,mix(A,B,.8),mo); a=max(sh,mo*.80); add=mo*.30; } // a moon on the ground, only a breath of shade round it
  else if(k==12){ float n=nz(p*.22+sd).g,an=atan(p.y,p.x)+(n-.5)*2.2*(.3+r); float s=TAU/5.; float d=abs(mod(an+sd*6.,s)-s*.5)*r; float gr=outc(t*2.2); float w_=.075*(1.-r)*step(r,gr); float rim=smoothstep(w_*2.+.012,w_*1.1,d)*smoothstep(1.,.75,r),co=smoothstep(w_*.9,w_*.2,d); c=mix(A*.16*lit(),mix(A,B,.30)*1.15,co); a=max(rim*.7,co*.95)*step(.004,w_); add=co*.12; }
  else if(k==13){ float an=atan(p.y,p.x)/TAU; float n=nz(p*.2+sd).g; float sp=fract(an*3.+r*1.7+t*1.5+n*.25); float ri=smoothstep(.0,.55,sp)*smoothstep(1.,.80,sp); a=ri*smoothstep(1.,.6,r)*smoothstep(.12,.42,r)*.62; c=mix(A,B,.75)*mix(lit(),vec3(1.),.5); add=.15; }
  else if(k==14){ float n=nz(p*.20+sd).g; float R=(.62+.45*(n-.5))*outc(t*2.6); float s=smoothstep(R,R-.05,r),ri=smoothstep(.10,.0,abs(r-R+.06)); c=mix(A*.55,A,smoothstep(.0,R,r))*(lit()*.7+.4)+B*ri*.6; float hl=smoothstep(.10,.03,length(p-vec2(-.18,.20))); c+=hl; for(int i=0;i<3;i++){ float f=float(i),h=h1(f*3.1+sd*17.); float q=fract(t*(.8+h*.6)+h); vec2 o=vec2(cos(f*2.1+h*5.),sin(f*2.1+h*5.))*.34*R; float l=length(p-o),b=.13*q; c=mix(c,B,smoothstep(.03,.0,abs(l-b))*(1.-q*.5)); } a=s*.92; }
  else { float n=nz(p*.14+sd+t*.03).r; a=smoothstep(1.,.0,r+(n-.5)*.7)*.42; c=mix(A,B,n); add=.2; }
  a*=out_*smoothstep(0.,.03,u); if(a<.004) discard; put(c,a,add); }`;
class Traces {
  constructor(fx, parent, cap) { this.fx = fx; this.base = new THREE.PlaneGeometry(2, 2); this.pool = new Pool(parent, this.base, 4, cap, material(TVS, TFS, { offset: -2, side: THREE.DoubleSide }), { order: 9, name: 'traces', ring: true }); }
  add(kind, x, y, z, r, life, a, b, wait = 0) { const g = this.fx.ground, f = (X, Z) => { const h = g.at(X, y + 0.5, Z); return Math.abs(h - y) < r * 1.4 ? h : y; }, at = this.fx.time, now = at + wait, i = this.pool.slot(at, now + life), k = i * this.pool.F, D = this.pool.data, wet = kind === 4 || kind === 8; D[k] = x; D[k + 1] = y; D[k + 2] = z; D[k + 3] = now; D[k + 4] = wet ? 0 : (f(x + r * 0.7, z) - f(x - r * 0.7, z)) / (1.4 * r); D[k + 5] = wet ? 0 : (f(x, z + r * 0.7) - f(x, z - r * 0.7)) / (1.4 * r); D[k + 6] = r; D[k + 7] = life; D[k + 8] = a.x; D[k + 9] = a.y; D[k + 10] = a.z; D[k + 11] = kind; D[k + 12] = b.x; D[k + 13] = b.y; D[k + 14] = b.z; D[k + 15] = Math.random(); }
  dispose() { this.pool.dispose(); this.base.dispose(); }
}

// ---------------------------------------------------------------- what drifts off a creature
const DRIFT = { // tile, life, size (share of the creature), and how it moves
  mist: { tile: [T.dust, T.puff, 5], life: [1.6, 2.8], size: [0.05, 0.09], grow: [1.8, 2.6], speed: [0.02, 0.12], up: [0.02, 0.12], turb: 0.12, erode: 0.7, alpha: 0.30, fade: 0.35, spin: [0.1, 0.4], add: 0.2, k: 0.9 },
  smoke: { tile: [T.dust, 5, 6], life: [1.2, 2], size: [0.025, 0.05], grow: [1.5, 2], speed: [0.02, 0.08], up: [0.1, 0.3], turb: 0.15, erode: 0.9, alpha: 0.26, fade: 0.3, spin: [0.1, 0.5], add: 0, k: 0.35 },
  snow: { tile: T.flake, life: [1.6, 3], size: [0.010, 0.022], speed: [0.03, 0.15], up: [-0.3, -0.1], turb: 0.3, spin: [0.4, 1.6], add: 0.4, fade: 0.25, k: 1.2 },
  embers: { tile: [T.spark, T.glow], life: [0.9, 1.9], size: [0.007, 0.014], grow: 0.4, speed: [0.05, 0.25], up: [0.3, 0.9], turb: 0.4, add: 1, stretch: 0.06, fade: 0.1, k: 2 },
  sparks: { tile: [T.zig, T.spark, T.zig + 1], life: [0.14, 0.32], size: [0.018, 0.045], speed: [0.1, 0.8], add: 0.95, fade: 0.02, k: 2 },
  petals: { tile: T.petal, life: [2, 3.4], size: [0.014, 0.026], speed: [0.05, 0.25], up: [-0.1, 0.15], g: -0.25, turb: 0.4, spin: [0.6, 2.4], fade: 0.15, vary: 0.2, k: 1 },
  leaves: { tile: [T.leaf, T.leaf, T.maple], life: [2, 3.4], size: [0.014, 0.028], speed: [0.05, 0.25], up: [-0.1, 0.15], g: -0.3, turb: 0.45, spin: [0.6, 2.6], fade: 0.12, vary: 0.35, k: 1 },
  bubbles: { tile: T.bubble, life: [1.4, 2.8], size: [0.010, 0.026], grow: 1.25, speed: [0.03, 0.15], up: [0.2, 0.5], turb: 0.25, add: 0.3, fade: 0.1, k: 1.1 },
  paper: { tile: T.chip, life: [1.8, 3], size: [0.014, 0.026], speed: [0.05, 0.25], up: [0, 0.25], g: -0.12, turb: 0.4, spin: [0.8, 3], fade: 0.12, vary: 0.15, k: 1 },
  stars: { tile: [T.star4, T.star4, T.glint], life: [1.1, 2.4], size: [0.012, 0.030], grow: 0.5, speed: [0.02, 0.14], up: [0.02, 0.2], turb: 0.12, spin: [0.2, 0.8], add: 0.9, fade: 0.3, k: 1.7 },
  feathers: { tile: T.feather, life: [2.2, 3.6], size: [0.018, 0.034], speed: [0.04, 0.2], up: [-0.1, 0.1], g: -0.2, turb: 0.45, spin: [0.3, 1.4], fade: 0.12, k: 1 },
  light: { tile: [T.glow, T.spark], life: [1, 2.2], size: [0.008, 0.018], grow: 0.4, speed: [0.02, 0.14], up: [0.08, 0.35], turb: 0.25, add: 1, fade: 0.3, k: 1.7 },
};
const LEAVE = { fire: 'embers', water: 'ripples', ice: 'frost', earth: 'dust', leaf: 'leaves', magic: 'stars', sky: 'mist', electric: 'sparks', fairy: 'blossoms', dark: 'shadow', light: 'light', poison: 'bubbles' }, LAST = { blossoms: 4.5, leaves: 4.5, frost: 4, embers: 3, ripples: 2.2, light: 2.4, stars: 2.6, dust: 1.6, bubbles: 2.6, sparks: 0.7, shadow: 2.6, mist: 2.4 };
// the ground answers when the power swells: two kinds of marks per class (see the table in tools/forge/MAGIC.md)
const ANSWER = { fire: ['embers', 'embers'], water: ['ripples', 'ripples'], ice: ['frost', 'frost'], earth: ['cracks', 'cracks'], leaf: ['blossoms', 'leaves'], magic: ['stars', 'stars'], sky: ['swirl', 'swirl'], electric: ['sparks', 'sparks'], fairy: ['blossoms', 'stars'], dark: ['shadow', 'shadow'], light: ['light', 'light'], poison: ['puddle', 'puddle'] };
const GROWN = [1, 0.62, 0.82, 1, 1.18, 1.38], ease = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
export class Wonders {
  constructor(fx, parent, low) { this.fx = fx; this.low = low; this.traces = new Traces(fx, parent, low ? 32 : 64); this.powers = new Powers(fx, parent, low ? 4 : fx.tier === 'high' ? 10 : 7); this.doubles = new Doubles(fx, parent); this.bring = new Bringers(fx, parent); this.who = new Map(); this.steps = 0; this.puffs = 0; this.tick = 0; this.cam = new THREE.Vector3(); }
  get pool() { return this.traces.pool; }
  preset(S) { if (S.pre) return S.pre; const D = DRIFT[S.W.into], B = S.u.uWB.value, C = S.u.uWC.value, k = D.k, up = (a) => (Array.isArray(a) ? a.map((q) => q * S.size) : (a || 0) * S.size); return (S.pre = { ...D, size: up(D.size), speed: up(D.speed), up: up(D.up), g: D.g ? D.g * S.size : 0, turb: D.turb * S.size * 0.5, shape: 'sphere', soft: true, a: [B.x * k, B.y * k, B.z * k], b: [C.x * k, C.y * k, C.z * k] }); }
  of(actor) { return actor?.view?.info?.wonder || null; }
  /** where the power of a creature gathers (only when its model has the mark `power`) */
  source(actor, out) { const S = this.of(actor), q = S?.src; if (!q || !S.root.parent) return null; q.b.updateWorldMatrix(true, false); out.copy(q.o).applyMatrix4(q.b.matrixWorld); return Number.isFinite(out.x) ? out : null; }
  // the place of the power now. F: where an unmarked creature gathers it for this move
  place(S, F, out) {
    if (S.src) return out.copy(S.src.o).applyMatrix4(S.src.b.matrixWorld); const sc = S.root.matrixWorld.getMaxScaleOnAxis(), r = S.info.radius * sc;
    if ((F === 'mouth' || F === 'claw') && S.head) { out.setFromMatrixPosition(S.head.matrixWorld); w.setFromMatrixColumn(S.root.matrixWorld, 2).normalize(); return out.addScaledVector(w, r * 0.9 + 0.3); }
    if (S.W?.heart) out.copy(S.heart[1]).applyMatrix4(S.heart[0].matrixWorld); else out.setFromMatrixPosition(S.breast.matrixWorld); if (F === 'calm') out.y += r * 0.35; return out; // calm: circles the shoulders, higher than the middle of the chest
  }
  /** the power swells for T seconds, flashes once at `lock` and is brightest at the end. returns stop() */
  charge(actor, { T, lock = 0, tell = false, finisher = false, F = 'body' }) {
    const S = this.of(actor); if (!S) return null; const c = (S.charge = { t0: this.fx.time, T, lock, tell, F, end: Infinity, top: finisher ? 1.25 : tell ? 1 : 0.7, now: 0, glint: false }); if (tell || finisher || T > 0.3) this.answer(S, actor, T, finisher); return () => { c.end = Math.min(c.end, this.fx.time); };
  }
  /** what a creature that is taken away leaves behind closes and sinks */
  gone(S) { this.bring.drop(S); }
  /** a living shadow steps forward and strikes with its creature */
  strike(actor, o) { const S = this.of(actor); if (S && this.doubles.has(S)) this.doubles.strike(S, o); }
  tone(S) { return S.tone === undefined ? (S.tone = ownPal(S.info.id)) : S.tone; }
  answer(S, o, T, big, only = 0) {
    w.setFromMatrixPosition(S.root.matrixWorld); const sc = S.root.matrixWorld.getMaxScaleOnAxis(), long = S.size * sc; if (w.distanceTo(this.cam) > 42 * Math.max(1, long / 5) || o.medium === 'air') return; const R = S.info.radius * sc, n = only || Math.round((this.low ? 5 : 7) * (big ? 1.5 : 1) * Math.min(1.7, Math.max(0.8, Math.pow(long / 4, 0.4)))), E = this.tone(S)?.echo, K = ANSWER[S.cls] || ANSWER.light, B = S.u.uWB.value, C = S.u.uWC.value, x0 = w.x, y0 = w.y, z0 = w.z, a0 = Math.random() * 6.28; if (E) { if (!only) this.fx.decals.add(29, x0, y0, z0, R * 0.7 + 0.3, R * 2.4 + 0.6, T + 0.5, { a: [S.tone.acc[0] * 0.8, S.tone.acc[1] * 0.8, S.tone.acc[2] * 0.8], b: S.tone.hot, alpha: 0.75, add: 0.1, grow: 0.6, fadeIn: 0.12, fadeOut: 0.6 }); return; }
    for (let i = 0; i < n; i++) { const a = a0 + i * 2.39996, q = only ? Math.random() : (i + 0.6) / n, d = R * (0.45 + (big ? 1.7 : 1.15) * Math.sqrt(q)) + 0.25, x = x0 + Math.cos(a) * d, z = z0 + Math.sin(a) * d, y = this.fx.floorAt(x, y0, z); if (Math.abs(y - y0) > Math.max(1, long * 0.12)) continue; const wet = (this.fx.g.world?.waterAt?.(x, z) ?? -1e9) >= y - 0.02, k = wet ? 'ripples' : K[i % 2], r = Math.min(4.6, Math.max(0.16, (long < 7 ? long : 7 * Math.pow(long / 7, 0.8)) * (0.15 + 0.08 * Math.random()))) * (k === 'swirl' || k === 'ripples' || k === 'cracks' ? 1.35 : 1); this.traces.add(KINDS.indexOf(k), x, y, z, r, Math.max(LAST[k] || 2.4, T + 0.6) * 0.8, B, C, T * 0.55 * q); }
  }
  // which creatures show their power: the nearest ones, a warning always comes first
  choose() {
    const L = (this.near ||= []), now = performance.now() / 1000; L.length = 0; for (const S of LIVE) { if (now - S.seen > 0.5 || !S.root.parent || S.info.placeholder && !this.who.has(S.info)) { S.rank = 1e9; continue; } const d = p1.setFromMatrixPosition(S.root.matrixWorld).distanceTo(this.cam) / Math.max(1, S.size * S.root.matrixWorld.getMaxScaleOnAxis() / 5); /* a giant is near for longer */ S.rank = S.charge ? d - 100 : d; if (d < (S.charge?.tell ? 48 : 26)) L.push(S); else S.rank = 1e9; }
    L.sort((a, b) => a.rank - b.rank); L.length = Math.min(L.length, this.powers.cap); for (const S of this.powers.who) if (S && !L.includes(S)) S.show = Math.min(S.show, 0.98), (S.leave = true); for (const S of L) { S.leave = false; if (S.slot < 0) { if ((S.slot = this.powers.take(S)) >= 0) { this.place(S, 'calm', S.at); S.was.copy(S.at); S.vel.set(0, 0, 0); S.show = 0; } } }
  }
  power(S, dt, o) {
    const t = this.fx.time, c = S.charge, sc = S.root.matrixWorld.getMaxScaleOnAxis(); let sw = 0, fl = 0, go = 0;
    if (c) { const u = (t - c.t0) / c.T, over = Math.max(0, t - Math.min(c.end, c.t0 + c.T + 0.12)); if (over <= 0) { c.now = c.top * (0.25 * ease(u * 5) + 0.75 * Math.pow(Math.min(1, u), 1.6)); go = ease(u * 3); } else { go = 1; } sw = c.now * Math.max(0, 1 - over / 0.15); if (c.lock > 0 && t - c.t0 > c.lock) { fl = Math.max(0, 1 - (t - c.t0 - c.lock) / 0.13); if (!c.glint && c.tell) { c.glint = true; this.glint(S, sc); } } if (u > 0.86 && over <= 0) fl = Math.max(fl, (u - 0.86) / 0.14); if (over > 0.15) S.charge = null; }
    const E = this.tone(S)?.echo; this.place(S, E ? 'heart' : 'calm', p1); if (c && !S.src && !E) { this.place(S, c.F, p2); p1.lerp(p2, go * Math.min(1, sw * 2 + 0.2)); } S.at.copy(p1);
    if (dt > 0) { p2.copy(p1).sub(S.was).divideScalar(dt); if (p2.lengthSq() > 400) p2.set(0, 0, 0); else if (p2.lengthSq() > 64 * Math.max(1, S.size * sc / 5)) p2.setLength(8 * Math.sqrt(Math.max(1, S.size * sc / 5))); S.vel.lerp(p2, Math.min(1, dt * 8)); S.was.copy(p1); }
    const st = Math.max(S.info.stage || 3, o?.form || 0), aw = st > 4 ? 1 : st > 3 ? 0.6 : 0, mood = S.mood; if (aw && o && !c && (S.over = (S.over || 0) - dt) < 0) { S.over = 1.7 - aw + Math.random() * 0.3; if (mood !== 'sleep' && mood !== 'faint') this.answer(S, o, 0.4, true, 2); } // awakened: the ground answers all the time
    const still = mood === 'faint' ? 0 : mood === 'sleep' ? 0.35 : mood === 'hurt' ? 0.55 + 0.25 * Math.sin(t * 19) * Math.sin(t * 5.3) : 0.8, up = S.leave ? 0 : Math.max(still, Math.min(1, sw * 1.6)) * Math.max(0, 1 - 2 * Math.max(S.gone, S.lit)); S.show += (up - S.show) * Math.min(1, dt * (sw > 0.1 ? 14 : 3)); S.lift += ((mood === 'angry' ? 0.22 + 0.08 * Math.sin(t * 4) : 0) + aw * 0.4 - S.lift) * Math.min(1, dt * 3);
    if (S.leave && S.show < 0.02) { this.powers.free(S.slot); S.slot = -1; S.leave = false; return; }
    let R = (S.src ? S.src.r * sc : Math.max(0.18 * S.size, Math.min(0.34 * S.size, S.info.radius * 1.4)) * sc * (c && !S.src && !E ? 1 - 0.5 * go : 1)) * (GROWN[st] || 1); if (R > 1.3) R = 1.3 * Math.pow(R / 1.3, 0.82); /* a giant's power is large, but it does not hide its head */ const B = S.u.uWB.value, C = S.u.uWC.value; TA[0] = B.x * 1.1; TA[1] = B.y * 1.1; TA[2] = B.z * 1.1; TB[0] = C.x * 1.15; TB[1] = C.y * 1.15; TB[2] = C.z * 1.15; if (S.tone) for (let i = 0; i < 3; i++) { TA[i] = S.tone.acc[i] * 1.1; TB[i] = S.tone.hot[i] * 1.2; }
    this.powers.set(S.slot, p1, R, S.vel, E ? 12 : Math.max(0, CLASSES.indexOf(S.cls)), S.show, Math.max(sw, S.lift), S.seed % 7, o && o.medium !== 'air' ? footOf(o) - 0.02 : -1e4, TA, TB, aw, fl);
  }
  /** dark creatures: one living shadow streams out of mane, back and hips (a bat: out of its wings) in two or three tails that thin into wisps. Calm short and thin, long and full before a strike and when awakened. Always backwards, never across the face */
  shadow(S, o, dt, far, sc, twin = false) {
    if (S.mood === 'faint' || S.gone > 0.4 || S.lit > 0.4) return; const f = this.fx, c = S.charge, st = Math.max(S.info.stage || 3, o?.form || 0), aw = st > 4 ? 1 : st > 3 ? 0.5 : 0, k = (S.kit ||= f.kitOf(S.info.id, S.cls) || f.kits[S.cls]), go = c ? Math.min(1, (f.time - c.t0) / c.T) : 0;
    if (!S.tails) { const B = S.info.meshes[0].skeleton.bones.filter((b) => b.isBone), by = (re) => B.find((b) => re.test(b.name)), wing = B.filter((b) => /^wb/.test(b.name)); S.tails = (wing.length ? [by(/^(chest|spine)/), by(/^hips/)] : [by(/^neck/), by(/^(tail0|hips)/), by(/^(chest|spine)/)]).filter(Boolean).slice(0, 3).map((b, i) => ({ b, ph: S.seed + i * 2.1, up: wing.length ? 0.55 : [1, 0.6, 0.85][i], h: [null, null, null] })); S.inkP = { ...k.line, taper: 2, grow: 0, tail: 0.12, amp: 0, alpha: 0.94 }; S.flow = 0; }
    const R = S.info.radius * sc, H = S.size * sc, want = twin ? (c ? 0.45 : 0.22 + 0.15 * aw) : S.mood === 'sleep' ? 0.2 : c ? 0.75 + 0.45 * go : Math.min(1, 0.36 + 0.5 * aw + (S.mood === 'angry' ? 0.2 : 0)); S.flow += (want - S.flow) * Math.min(1, dt * (c ? 9 : 2.5));
    if (S.slot >= 0 && this.tails > 0 && !(this.tone(S)?.echo && S.flow < 0.55)) { this.tails--; const t = f.time, fl = S.flow, l0 = H * (0.20 + 0.62 * fl), w0 = H * (0.026 + 0.058 * fl), n = 2, m = fl > 0.5 ? 3 : 2; w.setFromMatrixColumn(S.root.matrixWorld, 2).setY(0).normalize(); const sx = w.z, sz = -w.x;
      for (let i = 0; i < Math.min(n, S.tails.length); i++) { const q = S.tails[i]; p1.setFromMatrixPosition(q.b.matrixWorld); if (!Number.isFinite(p1.x)) break; p1.y += H * 0.03; const s1 = Math.sin(t * 1.7 + q.ph), s2 = Math.sin(t * 1.7 + q.ph - 1.2), s3 = Math.sin(t * 1.15 + q.ph * 1.7);
        for (let j = 0; j < m; j++) { const e = j ? (j > 1 ? -1 : 1) : 0, l = l0 * (j ? (j > 1 ? 0.84 : 0.70) : 1), u = q.up; v.set(p1.x - w.x * l0 * 0.10, p1.y + l0 * 0.46 * u, p1.z - w.z * l0 * 0.10); // all leave the body as one, then the shadow swings like a flame in the wind: up, down, and the tip curls up again
          const a2 = l * (0.20 * s1 + 0.07 * e), a3 = l * (0.30 * s2 + 0.16 * e); p2.set(p1.x - w.x * l * 0.72 + sx * a2 - S.vel.x * 0.05, p1.y + l * u * (0.02 + 0.16 * s3 + 0.10 * e) - S.vel.y * 0.04, p1.z - w.z * l * 0.72 + sz * a2 - S.vel.z * 0.05); p3.set(p1.x - w.x * l * (0.98 - 0.10 * e) + sx * a3 - S.vel.x * 0.12, p1.y + l * u * (0.62 + 0.18 * s2 + 0.26 * e) - S.vel.y * 0.08, p1.z - w.z * l * (0.98 - 0.10 * e) + sz * a3 - S.vel.z * 0.12);
          q.h[j] = f.strands.hold(q.h[j], S.inkP, p1, v, p2, p3, w0 * (j ? 0.55 : 1)); } } }
    if ((c && !c.pool) || (aw > 0.6 && (S.pool = (S.pool || 0) - dt) < 0)) { if (c) c.pool = true; S.pool = 0.9; w.setFromMatrixPosition(S.root.matrixWorld); if (o?.medium !== 'air' && far < 26) f.decals.add(28, w.x, w.y, w.z, R * 0.8, R * (c ? 2.6 : 2.1) + 0.3, c ? c.T + 0.5 : 1.7, { a: k.c('main', 0.8), b: k.c('hot', 0.9), alpha: c ? 0.8 : 0.42, grow: 0.3, fadeIn: 0.3, fadeOut: 0.6 }); }
  }
  glint(S, sc) { const C = S.u.uWC.value; this.fx.sprites.spray({ tile: T.glint, life: [0.2, 0.2], size: [1, 1], grow: 0.3, a: [C.x * 2.2 + 0.4, C.y * 2.2 + 0.4, C.z * 2.2 + 0.4], b: [2.4, 2.4, 2.4], add: 1, fade: 0.02, over: 0 }, S.at.x, S.at.y, S.at.z, 1, Math.min(7, Math.max(0.55, S.size * sc * 0.42))); }
  update(dt) {
    const g = this.fx.g, h = g.world?.hour ?? 12, day = Math.min(1, Math.max(0, (h - 5.6) / 1.6)) * Math.min(1, Math.max(0, (19.6 - h) / 1.8)); DUSK.value = (1 - day) * 0.85 + 0.10; if (g.camera) this.cam.setFromMatrixPosition(g.camera.matrixWorld);
    if (--this.tick < 0) { this.tick = 12; this.who.clear(); for (const o of g.creatures?.list || []) if (o.view?.info) this.who.set(o.view.info, o); } const most = this.low ? 14 : 30; this.steps = Math.min(4, this.steps + dt * (this.low ? 5 : 10)); this.puffs = Math.min(6, this.puffs + dt * most * this.fx.density); this.tails = this.low ? 1 : 3; const now = performance.now() / 1000; if (this.tick === 12 || this.tick === 6) this.choose();
    for (const S of this.powers.who) if (S) { if (!LIVE.has(S) || !S.root.parent) { this.powers.free(S.slot); S.slot = -1; } else this.power(S, dt, this.who.get(S.info)); }
    for (const S of LIVE) {
      if (S.charge && S.slot < 0 && this.fx.time - S.charge.t0 > S.charge.T + 0.3) S.charge = null; if (now - S.seen > 0.5) { S.foot = null; if (S.bed && (!S.root.parent || !this.who.has(S.info) && !S.hold)) this.bring.drop(S); continue; } const o = this.who.get(S.info); S.rim = o ? DUSK.value : 0.1; if (!S.hold && o) S.mood = o.alive === false || o.hp <= 0 ? 'faint' : o.view.loop === 'sleep' ? 'sleep' : o.hp < o.maxHp * 0.3 ? 'hurt' : o.brain || o.anger > 0.5 || o.view.shine > 0.4 ? 'angry' : 'calm';
      w.setFromMatrixPosition(S.root.matrixWorld); const sc = S.root.matrixWorld.getMaxScaleOnAxis(), far = w.distanceTo(this.cam) / Math.max(1, S.size * sc / 5); if (far > 45 || !S.root.parent) { if (S.bed) this.bring.drop(S); continue; }
      const B0 = o || S.hold ? this.bring.of(S) : null; if (B0) { if (far < 34) this.bring.hold(S, B0, o, dt, S.size * sc, far); else if (S.bed) this.bring.drop(S); const act = o?.view.anim?.playing || ''; if (act !== S.act) { S.act = act; if (/roar|special/.test(act)) this.bring.cry(S, B0, o, S.size * sc); } }
      if (S.cls === 'dark') { const twin = this.doubles.has(S); if (twin && far < 42) this.doubles.hold(S, dt, o, far); if (far < 26) this.shadow(S, o, dt, far, sc, twin); }
      if (S.W?.into && S.spots.length && far < 28 && (S.next -= dt) < 0) { const hot = S.mood === 'angry' ? 2.2 : S.mood === 'sleep' ? 0.35 : 1; S.next = (0.32 + Math.random() * 0.34) / hot * (far > 14 ? 1.7 : 1); if (this.puffs >= 1 && S.mood !== 'faint') { this.puffs -= 1; const s = S.spots[(Math.random() * S.spots.length) | 0]; v.copy(s[1]).applyMatrix4(s[0].matrixWorld); this.fx.sprites.spray(this.preset(S), v.x, v.y, v.z, 1, sc, null, S.size * sc * 0.02); } }
      if (!o || o.worn && !o.pos) continue; const kind = this.tone(S)?.echo ? 'none' : S.W?.trace || LEAVE[S.cls]; if (kind === 'none' || far > 32) continue; const step = Math.max(0.4, S.size * sc * 0.42); if (!S.foot) { S.foot = w.clone(); continue; }
      if (S.foot.distanceToSquared(w) < step * step) continue; const side = (S.side = -(S.side || 1)), dx = w.x - S.foot.x, dz = w.z - S.foot.z, L = Math.hypot(dx, dz) || 1; S.foot.copy(w); if (L > step * 2.2 || this.steps < 1 || o.medium === 'air') continue; const x = w.x - dz / L * side * S.info.radius * sc * 0.45, z = w.z + dx / L * side * S.info.radius * sc * 0.45, y = this.fx.floorAt(x, w.y, z); if (Math.abs(y - w.y) > Math.max(0.7, S.size * sc * 0.1)) continue; this.steps -= 1; const B1 = B0?.find((e) => e.where === 'steps'); if (B1) { this.bring.step(S, B1, x, y, z, S.size * sc); continue; } const wet = (g.world.waterAt?.(x, z) ?? -1e9) >= y - 0.02, r = Math.min(3.6, Math.max(0.13, S.size * sc * 0.17)), n = wet ? 'ripples' : kind, B = S.u.uWB.value, C = S.u.uWC.value; this.traces.add(KINDS.indexOf(n), x, y, z, n === 'ripples' ? r * 1.5 : r, LAST[n] * (this.low ? 0.7 : 1), B, C);
    }
    this.doubles.update();
  }
  dispose() { this.traces.dispose(); this.powers.dispose(); this.doubles.dispose(); this.bring.dispose(); for (const S of LIVE) S.slot = -1; }
}
const p1 = new THREE.Vector3(), p2 = new THREE.Vector3(), p3 = new THREE.Vector3(), TA = [0, 0, 0], TB = [0, 0, 0];
export const living = () => LIVE;
