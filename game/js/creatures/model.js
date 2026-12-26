// Creature models: loads each GLB once, hands out cheap copies, near and far versions, and the look controls every copy has.
//   const { root, info } = await loadCreature('fire_01', { stage: 3, risen: false, far: false })   which file: <id>_s1, <id>_s2, <id>, risen legendaries <id>_r; without a young model the grown one is rebuilt with the shape of a child (anim/child.js)
//        perch: true keeps the branch or stump of the studio picture (bones named perch or prop); the game leaves it out
// root is a Group in metres as built (feet at y 0, looking along +z). fine: true loads the near model (ID_near.glb) when there is one. info: id, stage, far, fine, placeholder, box, height, length, radius, headHeight, lift, plan, rig, bones, motion,
//   setTint(color, amount), setGlow(amount, color), flash(color, seconds), setLight(0..1, color) body turns to light, setDissolve(0..1, color), setBlink(0..1), update(dt) only for flash, dispose().
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { RigDef, PROP } from './anim/rig.js';
import { reseat } from './anim/seat.js';
import { childOf } from './anim/child.js';
import { applyVariant } from '../rings/variant.js';
import { attachWonder } from '../combat/fx/wonder.js';
import { finish } from './look.js';

const ROOT = new URL('../../', import.meta.url), KEEP = 10, KEEP_NEAR = 3, cache = new Map(); let loader = null, tables = null, clock = 0;
const getLoader = () => loader || ((loader = new GLTFLoader()), loader.setMeshoptDecoder(MeshoptDecoder), loader);
const json = async (p, fallback) => { try { const r = await fetch(new URL(p, ROOT)); return r.ok ? await r.json() : fallback; } catch (e) { return fallback; } };
/** Model list, creature facts and motion data, read once. */
export function creatureTables() {
  return (tables ||= (async () => { const d = globalThis.game?.data; const [models, motion] = await Promise.all([json('data/models.json', {}), json('data/motion.json', { creatures: {} })]); let byId = d?.byId, classes = d?.classes; if (!byId) { const x = await json('data/dex.json', { creatures: [], classes: {} }); byId = Object.fromEntries((x.creatures || []).map((c) => [c.id, c])); classes = x.classes; } return { models, motion: motion.creatures || motion, byId, classes: classes || {} }; })());
}
/** True when the artists have finished this creature. */
export async function hasModel(id) { return !!(await creatureTables()).models[id]; }

// ---------------------------------------------------------------- which finished body can stand in for an unfinished one
const KIN = [
  [/snake|cobra|eel|serpent|wyrm|centipede|ouroboros|celestial|hydra|snail|slug/, ['poison_01', 'dark_01']], [/whale|orca|dolphin|narwhal|shark|fish|koi|marlin|manatee|axolotl|seahorse|ray|angler/, ['water_02']], [/plesiosaur|octopus|squid|jelly|nautilus|sea angel|man o|starfish|walrus|seal|cuttle|seraph/, ['water_01', 'water_02']],
  [/beetle|ant\b|crab|scorpion|spider|hornet|bee|mosquito|dragonfly|moth|butterfly|firefly|ladybug/, ['electric_03']], [/eagle|hawk|phoenix|flamingo|roadrunner|pelican|penguin|owl|puffin|hornbill|toucan|raven|ibis|hummingbird|crane|bird|albatross|macaw|swallow|petrel|wren|swan|rooster|vulture|potoo|bat|glider|pterosaur/, ['sky_01']],
  [/gorilla|monkey|orangutan|yeti|sloth|panda|colossus|titan|treant|koala|loris|tarsier|aye/, ['electric_01', 'fairy_01']], [/rabbit|kangaroo|quokka|squirrel|otter|meerkat|dormouse|ermine|frog|toad|rat|pangolin/, ['fairy_01', 'dark_01']],
  [/dragon|wyvern|griffin|chimera|lizard|iguana|gecko|salamander|crocodile|komodo|chameleon|draco|dinosaur|brachio/, ['fire_01', 'earth_01']], [/stag|deer|ibex|saola|oryx|ram|wildebeest|unicorn|horse|qilin|alpaca|camel|sheep|yak/, ['leaf_01', 'light_01']], [/rhino|hippo|elephant|mammoth|anky|stego|pachy|tortoise|beaver|tapir|warthog/, ['earth_01', 'light_01']], [/fox|hyena|badger|devil|raccoon|skunk|opossum/, ['dark_01', 'ice_01']], [/cat|leopard|panther|lion/, ['ice_01', 'light_01', 'magic_01']],
];
function standIn(rec, models) { const an = String(rec?.animal || '').toLowerCase(); for (const [re, ids] of KIN) if (re.test(an)) for (const id of ids) if (models[id]) return id; for (const id of ['dark_01', 'light_01', 'fire_01', ...Object.keys(models)]) if (models[id] && !/_(s\d|r)$/.test(id)) return id; return null; }

// ---------------------------------------------------------------- loading once, keeping a few
function fetchModel(file) {
  let e = cache.get(file); if (!e) { e = { file, users: 0, used: 0, tpl: null }; e.ready = getLoader().loadAsync(new URL(file, ROOT).href).then((g) => { e.tpl = prepare(g); return e.tpl; }); e.ready.catch(() => cache.delete(file)); cache.set(file, e); } e.used = ++clock; return e;
}
/** The near model: only a finer shape. It wears the pictures of the middle model, which therefore stays in memory as long as it lives. */
function fetchNear(line) {
  const id = line.near; let e = cache.get(id); if (!e) { const from = fetchModel(line.file); from.users++; e = { file: id, users: 0, used: 0, tpl: null, from }; e.ready = Promise.all([getLoader().loadAsync(new URL(id, ROOT).href), from.ready]).then(([g, mid]) => { const by = new Map(mid.meshes.map((m) => [m.material.name, m.material])); g.scene.traverse((o) => { if (!o.isMesh) return; const t = by.get(o.material.name); if (!t) throw new Error('the middle model has no part ' + o.material.name); o.material.dispose(); o.material = t; }); const y = prepare(g); y.lid = mid.lid || y.lid; e.tpl = y; return y; }); e.ready.catch(() => { cache.delete(id); from.users--; }); cache.set(id, e); } e.used = ++clock; return e;
}
/** A young body made out of a grown one. It keeps the grown file in memory as long as it lives (they share the pictures). */
function fetchYoung(file, line, stage, key, animal) {
  const id = `${file}@${stage}`; let e = cache.get(id); if (!e) { const from = fetchModel(file); from.users++; e = { file: id, users: 0, used: 0, tpl: null, from, rec: null }; e.ready = from.ready.then((tpl) => { const y = childOf(tpl, line, stage, rigs.get(key), animal); e.rec = y.rec; e.tpl = y.tpl; return e.tpl; }); e.ready.catch(() => { cache.delete(id); from.users--; }); cache.set(id, e); } e.used = ++clock; return e;
}
function tidy() { const all = [...cache.values()].filter((e) => e.users <= 0 && e.tpl).sort((a, b) => a.used - b.used), big = all.filter((e) => /_near\.glb$/.test(e.file)), idle = all.filter((e) => !big.includes(e)), out = big.slice(0, Math.max(0, big.length - KEEP_NEAR)); /* near models are large */ while (out.length || idle.length > KEEP) { const e = out.shift() || idle.shift(); cache.delete(e.file); for (const s of e.tpl.shade || []) { s.geometry.dispose(); if (!e.from) { s.material.map?.dispose(); s.material.emissiveMap?.dispose(); } } if (e.from) { for (const m of e.tpl.meshes) m.geometry.dispose(); e.from.users--; continue; } for (const m of e.tpl.meshes) { m.geometry.dispose(); const t = m.material; for (const k of ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'emissiveMap', 'aoMap']) if (t[k]) { t[k].dispose(); t[k].source?.data?.close?.(); } t.dispose(); } } }
/** Thin blades whose front and back share their points can have a normal of length zero; the shader divides by it and draws black and white blocks. Such a point takes the normal of a neighbour. */
function mendNormals(meshes) {
  for (const m of meshes) {
    const g = m.geometry, n = g.attributes.normal, ix = g.index; if (!n || !ix || g.userData.mended) continue; g.userData.mended = true; const bad = new Uint8Array(n.count); let left = 0; for (let i = 0; i < n.count; i++) { const l = n.getX(i) ** 2 + n.getY(i) ** 2 + n.getZ(i) ** 2; if (!(l > 0.01)) { bad[i] = 1; left++; } } if (!left) continue;
    for (let round = 0; round < 3 && left; round++) for (let t = 0; t < ix.count; t += 3) for (let k = 0; k < 3; k++) { const i = ix.getX(t + k); if (!bad[i]) continue; for (let b = 1; b < 3; b++) { const j = ix.getX(t + (k + b) % 3); if (!bad[j]) { n.setXYZ(i, n.getX(j), n.getY(j), n.getZ(j)); bad[i] = 0; left--; break; } } }
    if (left) for (let i = 0; i < n.count; i++) if (bad[i]) n.setXYZ(i, 0, 1, 0); n.needsUpdate = true;
  }
}
/** A great shadow that stands behind the animal in its picture (dark_01, material `shade…`, packed on the bone `perch`): it is not a stump. It leaves the skeleton and becomes a card of its own that turns so that it is always behind him. */
function shades(scene, meshes) {
  const out = []; for (let n = meshes.length - 1; n >= 0; n--) { const m = meshes[n]; if (!/^shade/.test(m.material.name)) continue; const g = m.geometry.clone(), j = m.geometry.attributes.skinIndex.getX(0), bone = m.skeleton.bones[j], M = bone.matrixWorld.clone().multiply(m.skeleton.boneInverses[j]).multiply(m.bindMatrix), N = new THREE.Matrix3().getNormalMatrix(M), v = new THREE.Vector3();
    for (const [k, T] of [['position', M], ['normal', N]]) { const a = g.getAttribute(k), f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) { v.fromBufferAttribute(a, i); if (k === 'normal') v.applyMatrix3(T).normalize(); else v.applyMatrix4(T); v.toArray(f, i * 3); } g.setAttribute(k, new THREE.BufferAttribute(f, 3)); }
    g.deleteAttribute('skinIndex'); g.deleteAttribute('skinWeight'); g.computeBoundingSphere(); const q = g.attributes.normal; out.push({ geometry: g, material: m.material, az: Math.atan2(q.getX(0), q.getZ(0)), name: m.material.name }); meshes.splice(n, 1); m.removeFromParent(); }
  return out;
}
const eyeAt = new THREE.Vector3();
/** How much warm light of its own the skin carries (mean of its glow picture): from about 0.05 on the creature is lit from inside (look.js). */
function warmth(m) {
  try { const img = m?.material.emissiveMap?.image; if (!img) return false; const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(img, 0, 0, 32, 32); const d = x.getImageData(0, 0, 32, 32).data; let r = 0, g = 0, b = 0; for (let i = 0; i < d.length; i += 4) { r += (d[i] / 255) ** 2.2; g += (d[i + 1] / 255) ** 2.2; b += (d[i + 2] / 255) ** 2.2; } return r / 1024 > 0.05 && g < 0.8 * r && b < 0.6 * r; } catch (e) { return false; }
}
function prepare(g) {
  const scene = g.scene, meshes = []; scene.updateMatrixWorld(true); scene.traverse((o) => { if (o.isSkinnedMesh) meshes.push(o); }); const shade = shades(scene, meshes); stump(meshes); mendNormals(meshes); try { scene.userData.moved = reseat(meshes); } catch (e) { /* an unusual skeleton keeps its skin as it is */ } let lid = null;
  for (const m of meshes) { const t = m.material; if (t.map) t.map.anisotropy = 4; if (/eye/.test(t.name)) { t.userData.eye = true; t.userData.rows = t.map?.image ? Math.max(1, Math.round(t.map.image.height / t.map.image.width)) : 1; } }
  const eye = meshes.find((m) => m.material.userData.eye), skin = meshes.find((m) => !m.material.userData.eye); if (eye && skin) lid = lidColor(eye, skin); return { scene, meshes, lid, shade, inner: warmth(meshes.find((m) => m.material.name === 'skin')) };
}
/** Skin that hangs on nothing but the root of an animal with hips is not the animal: it is the stump or stone it was painted on. It gets a bone of its own, `perch`, so the game can take it away. */
function stump(meshes) {
  const sks = [...new Set(meshes.map((m) => m.skeleton))]; if (!sks[0]?.bones.some((b) => b.name === 'hips') || sks[0].bones.some((b) => PROP.test(b.name) || /^s\d+$/.test(b.name))) return; const hits = [];
  for (const m of meshes) { const ri = m.skeleton.bones.findIndex((b) => b.name === 'root'), g = m.geometry.attributes; if (ri < 0) return; for (let i = 0; i < g.position.count; i++) for (let c = 0; c < 4; c++) if (g.skinWeight.getComponent(i, c) > 0.9 && g.skinIndex.getComponent(i, c) === ri) hits.push([m, i, c]); } if (hits.length < 30) return;
  const root = sks[0].bones.find((b) => b.name === 'root'), bone = new THREE.Bone(); bone.name = 'perch'; root.add(bone); for (const s of sks) { s.boneInverses.push(s.boneInverses[s.bones.findIndex((b) => b.name === 'root')].clone()); s.bones.push(bone); } for (const [m, i, c] of hits) m.geometry.attributes.skinIndex.setComponent(i, c, m.skeleton.bones.length - 1);
}
/** Colour of the skin right above the eye: that is what the eyelid is made of. */
function lidColor(eye, skin) {
  const col = new THREE.Color('#2a2024'); try {
    const e = eye.geometry.attributes, s = skin.geometry.attributes, img = skin.material.map?.image, v = new THREE.Vector3(), w = new THREE.Vector3(), B = new THREE.Box3(); const world = (m, i, out) => out.fromBufferAttribute(m.geometry.attributes.position, i).applyMatrix4(m.skeleton.boneInverses[m.geometry.attributes.skinIndex.getX(i)]); if (!img || !s.uv) return col;
    let side = 0; for (let i = 0; i < e.position.count; i++) { world(eye, i, v); if (!side) side = Math.sign(v.x) || 1; if (Math.sign(v.x) === side) B.expandByPoint(v); } const size = B.getSize(new THREE.Vector3()), c = B.getCenter(new THREE.Vector3()); c.y = B.max.y + size.y * 0.35; const head = eye.geometry.attributes.skinIndex.getX(0), hits = [];
    for (let i = 0; i < s.position.count; i++) { if (s.skinIndex.getX(i) !== head) continue; world(skin, i, w); const d = w.distanceToSquared(c); if (hits.length < 24 || d < hits[hits.length - 1][0]) { hits.push([d, i]); hits.sort((a, b) => a[0] - b[0]); if (hits.length > 24) hits.pop(); } } if (!hits.length) return col;
    const cv = document.createElement('canvas'); cv.width = 24; cv.height = 1; const x = cv.getContext('2d', { willReadFrequently: true }); const f = (t) => t - Math.floor(t), T = skin.material.map; hits.forEach(([, i], j) => { let u = s.uv.getX(i), vv = s.uv.getY(i); if (T.matrixAutoUpdate) T.updateMatrix(); const q = new THREE.Vector2(u, vv).applyMatrix3(T.matrix); u = f(q.x); vv = f(q.y); x.drawImage(img, Math.min(img.width - 2, u * img.width), Math.min(img.height - 2, vv * img.height), 2, 2, j, 0, 1, 1); });
    const d = x.getImageData(0, 0, 24, 1).data, px = []; for (let j = 0; j < hits.length; j++) px.push([d[j * 4], d[j * 4 + 1], d[j * 4 + 2]]); px.sort((a, b) => a[0] + a[1] + a[2] - b[0] - b[1] - b[2]); const mid = px.slice(Math.floor(px.length * 0.3), Math.ceil(px.length * 0.75)), m = [0, 1, 2].map((k) => mid.reduce((q, p) => q + p[k], 0) / mid.length / 255); col.setRGB(m[0], m[1], m[2], THREE.SRGBColorSpace);
  } catch (e) { /* a plain dark lid will do */ } return col;
}

// ---------------------------------------------------------------- the look of one copy
const HEAD = `uniform vec4 uTint; uniform vec4 uGlow; uniform vec4 uFlash; uniform vec4 uLit; uniform vec4 uGone; uniform vec3 uFade; uniform vec4 uHole; uniform float uHoleK; varying vec3 vCr;
float crH(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float crN(vec3 x){ vec3 i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(crH(i),crH(i+vec3(1,0,0)),f.x),mix(crH(i+vec3(0,1,0)),crH(i+vec3(1,1,0)),f.x),f.y),mix(mix(crH(i+vec3(0,0,1)),crH(i+vec3(1,0,1)),f.x),mix(crH(i+vec3(0,1,1)),crH(i+vec3(1,1,1)),f.x),f.y),f.z); }`;
const EYE = `uniform float uLid; uniform vec3 uLidC; uniform float uRows; uniform vec2 uGaze;`;
// A living eye: the iris lies a little below the wet surface, so it shifts as you walk round it, and it makes tiny quick movements (uGaze: right, up).
const DEEP = `vec2 eyO=vec2(0.); { vec2 e0=dFdx(vMapUv),e1=dFdy(vMapUv); vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition); vec3 eN=normalize(cross(q0,q1)); vec3 eV=normalize(vViewPosition); if(dot(eN,eV)<0.) eN=-eN;
 vec3 a1=cross(q1,eN),a0=cross(eN,q0); vec3 eT=a1*e0.x+a0*e1.x,eB=a1*e0.y+a0*e1.y; float dt=dot(q0,a1); float sg=dt<0.?-1.:1.; eT=normalize(eT+1e-12)*sg; eB=normalize(eB+1e-12)*sg; float eF=max(.45,dot(eN,eV));
 vec2 eC=vec2((vMapUv.x-.5)*3.,(.5-fract(vMapUv.y*uRows))*2.2); float eM=1.-smoothstep(.45,1.,length(eC/vec2(1.25,.72))); float hand=dot(cross(eT,eB),eN)<0.?1.:-1.;
 eyO=-vec2(dot(eT,eV),dot(eB,eV)*1.364/uRows)/eF*.045; eyO-=vec2(uGaze.x*hand,-uGaze.y*1.364/uRows)*.022; eyO*=eM; }`;
function dress(src, u, eye, ao, inner) {
  const m = src.clone(); m.userData = { ...src.userData }; if (m.isMeshStandardMaterial) { m.envMapIntensity = eye ? 0.45 : 0.9; if (eye) m.roughness = Math.max(m.roughness, 0.85); } // the light in the eye is painted; a glossy surface on top looks like plastic
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vCr;').replace('#include <skinning_vertex>', '#include <skinning_vertex>\nvCr=transformed;');
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + HEAD + (eye ? EYE : '')); let gone = `float crE=0.; if(uGone.a>.001){ float crQ=crN(vCr*uFade.x)*.65+crN(vCr*uFade.x*2.7)*.35; float crD=crQ-uGone.a*1.12+.06; if(crD<0.) discard; crE=1.-smoothstep(0.,.10,crD); }
if(uHoleK>.004){ float hl=length(vViewPosition), tl=length(uHole.xyz); if(hl<tl-uHole.w*.5){ float hw=uHoleK*(1.-smoothstep(.7,1.15,length(cross(vViewPosition/hl,uHole.xyz/tl))*tl/uHole.w)); if(hw>0. && fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))<hw*.84) discard; } }`; // see-through where this body stands before the foe (people/camera.js)
    let blink = ''; if (eye) blink = `
      { float crY=(.5-fract(vMapUv.y*uRows))*2.2, crX=(vMapUv.x-.5)*3.; float line=mix(1.35,-1.02,uLid)+.10*crX*crX*(1.-uLid*.6); float lid=smoothstep(line-.05,line+.05,crY)*step(.004,uLid); float shade=mix(.62,1.,smoothstep(line,line+.75,crY)); float rim=1.-smoothstep(.0,.16,abs(crY-line)); if(lid>.0){ diffuseColor.a=max(diffuseColor.a,0.); } crLid=lid; diffuseColor.rgb=mix(diffuseColor.rgb,uLidC*shade*(1.-.55*rim),lid); }`;
    f = f.replace('#include <map_fragment>', eye ? `${DEEP}\n#ifdef USE_MAP\n diffuseColor*=texture2D(map,vMapUv+eyO);\n#endif\nfloat crLid=0.;${blink}` : '#include <map_fragment>').replace('#include <color_fragment>', '#include <color_fragment>\n diffuseColor.rgb=mix(diffuseColor.rgb, uTint.rgb*(.25+1.5*dot(diffuseColor.rgb,vec3(.3,.59,.11))), uTint.a);\n' + gone);
    f = f.replace('#include <emissivemap_fragment>', `${eye ? '#ifdef USE_EMISSIVEMAP\n totalEmissiveRadiance*=texture2D(emissiveMap,vEmissiveMapUv+eyO).rgb;\n#endif\n totalEmissiveRadiance*=1.-crLid;' : '#include <emissivemap_fragment>'}\n { float crF=pow(1.-saturate(abs(dot(normalize(vViewPosition),normal))),2.2); totalEmissiveRadiance*=1.+uGlow.a*1.6; totalEmissiveRadiance+=uGlow.rgb*uGlow.a*(.05+.75*crF); totalEmissiveRadiance+=uGone.rgb*crE*3.2; }`);
    f = f.replace('#include <opaque_fragment>', `{ float crF=pow(1.-saturate(abs(dot(normalize(vViewPosition),normal))),1.6); float crS=.5+.5*sin(vCr.y*uFade.y*9.-uFade.z*7.+crN(vCr*uFade.x*.8+uFade.z)*5.); vec3 crL=mix(uLit.rgb,vec3(1.),.45+.4*crF)*(1.15+1.1*crF+.35*crS); outgoingLight=mix(outgoingLight,crL,uLit.a); outgoingLight=mix(outgoingLight,uFlash.rgb*1.25,uFlash.a*(.55+.45*crF)); }\n#include <opaque_fragment>`); s.fragmentShader = f;
  };
  m.customProgramCacheKey = () => 'creature' + (eye ? 'E' : 'S'); return finish(m, { eye, ao, inner });
}

function copy(tpl) { // own bones, shared geometry and textures; all meshes hang on one skeleton
  const root = new THREE.Group(), map = new Map(), twin = (o) => { const n = new o.constructor(); if (o.isBone) { n.name = o.name; n.position.copy(o.position); n.quaternion.copy(o.quaternion); n.scale.copy(o.scale); } map.set(o, n); for (const k of o.children) if (k.isBone) n.add(twin(k)); return n; };
  const tops = []; tpl.scene.traverse((o) => { if (o.isBone && !o.parent?.isBone) tops.push(o); }); for (const t of tops) root.add(twin(t)); const meshes = [], sks = [];
  for (const m of tpl.meshes) { const k = new THREE.SkinnedMesh(m.geometry, m.material); k.name = m.name || m.material.name; k.userData.eye = !!m.material.userData.eye; let sk = sks.find((x) => x.src.bones.length === m.skeleton.bones.length && x.src.bones.every((b, i) => b === m.skeleton.bones[i] && x.src.boneInverses[i].equals(m.skeleton.boneInverses[i]))); if (!sk) { sk = { src: m.skeleton, sk: new THREE.Skeleton(m.skeleton.bones.map((b) => map.get(b)), m.skeleton.boneInverses) }; sks.push(sk); } k.bindMode = m.bindMode; k.bind(sk.sk, m.bindMatrix); meshes.push(k); root.add(k); } return { root, meshes, skeletons: sks.map((x) => x.sk) };
}

const rigs = new Map();
/** Loads one creature. Never throws for a missing model: a relative stands in, tinted in the class colour (info.placeholder). Returns null root only when there is no model at all. */
export async function loadCreature(id, { stage = 3, risen = false, far = false, fine = false, perch = false } = {}) {
  const T = await creatureTables(), rec = T.byId[id] || { id }; let key = id, grown = true; const headScale = 1; if (stage < 3) { if (T.models[`${id}_s${stage}`]) key = `${id}_s${stage}`; else grown = false; } else if (risen && T.models[`${id}_r`]) key = `${id}_r`;
  let line = T.models[key], placeholder = false; if (!line) { const alt = standIn(rec, T.models); if (!alt) return { root: null, info: { id, placeholder: true } }; key = alt; line = T.models[alt]; placeholder = true; }
  fine = fine && !far && grown && !!line.near; const file = far && line.far ? line.far : line.file; let e = fine ? fetchNear(line) : grown ? fetchModel(file) : fetchYoung(file, line, Math.max(1, Math.round(stage)), key, T.byId[key]?.animal || ''), tpl; e.users++; try { tpl = await e.ready; } catch (err) { e.users--; if (fine) { console.warn('near model ' + key + ': ' + (err?.message || err)); return loadCreature(id, { stage, risen, far, perch }); } if (grown) throw err; console.warn('young body of ' + key + ': ' + (err?.message || err)); e = fetchModel(file); e.users++; grown = true; try { tpl = await e.ready; } catch (er2) { e.users--; throw er2; } } /* an unusual skeleton simply stays as it is */ if (!grown) { line = e.rec; key = `${key}@${stage}`; }
  let rig = rigs.get(key); if (!rig || (rig.rough && !far)) { rig = new RigDef(tpl.scene, line); rig.rough = far; rigs.set(key, rig); }
  const { root, meshes, skeletons } = copy(tpl); root.name = 'creature-' + id; if (!perch) root.traverse((o) => { if (o.isBone && PROP.test(o.name)) o.scale.setScalar(1e-4); }); const cls = T.classes[rec.cls || id.split('_')[0]] || {}, base = new THREE.Color(cls.color || '#ffffff'), size = Math.max(rig.H, rig.length);
  const u = { uTint: { value: new THREE.Vector4(1, 1, 1, 0) }, uGlow: { value: new THREE.Vector4(base.r, base.g, base.b, 0) }, uFlash: { value: new THREE.Vector4(1, 1, 1, 0) }, uLit: { value: new THREE.Vector4(1, 1, 1, 0) }, uGone: { value: new THREE.Vector4(1, 1, 1, 0) }, uFade: { value: new THREE.Vector3(9 / size, 1 / size, 0) }, uHole: { value: new THREE.Vector4(0, 0, -1, 1) }, uHoleK: { value: 0 } }, ue = { ...u, uGaze: { value: new THREE.Vector2() }, uLid: { value: 0 }, uLidC: { value: (line.lid && new THREE.Color(line.lid)) || tpl.lid || new THREE.Color('#2a2024') }, uRows: { value: 1 } };
  const inner = tpl.inner || (/^fire/.test(id) && meshes.some((q) => /^steam_/.test(q.material.name))); /* lit by its own fire or sun: throat, belly, mane */ const mats = [], own = new Map(); const reach = size * 1.1, ball = new THREE.Sphere(new THREE.Vector3(0, rig.H * 0.5, 0), reach);
  for (const m of meshes) { const s = m.material; if (!own.has(s)) { if (s.userData.eye) ue.uRows.value = s.userData.rows || 1; const n = dress(s, s.userData.eye ? ue : u, s.userData.eye, meshes.every((q) => q.material !== s || q.geometry.attributes._ao), inner); own.set(s, n); mats.push(n); } m.material = own.get(s); m.boundingSphere = ball; m.boundingBox = new THREE.Box3(new THREE.Vector3(-reach, -reach, -reach), new THREE.Vector3(reach, reach + rig.H, reach)); m.castShadow = !m.userData.eye; m.receiveShadow = !m.userData.eye; m.frustumCulled = false; }
  const box = new THREE.Box3(new THREE.Vector3(rig.lo.x, 0, rig.lo.z), new THREE.Vector3(rig.hi.x, Math.max(rig.top + rig.restY * 0, rig.hi.y + rig.neutY), rig.hi.z)), col = new THREE.Color(), set = (v, c, a) => { if (c !== undefined && c !== null) { col.set(c); v.x = col.r; v.y = col.g; v.z = col.b; } v.w = a; }; let gone = false, flashT = 0, flashD = 1, glow = 0, act = 0; const bright = () => (u.uGlow.value.w = Math.max(0, glow + Math.max(0, act) * 0.8));
  const info = {
    id, stage, risen: !!risen, far, fine, placeholder, key, grown, rig, rec: line, motion: placeholder ? T.motion[key.split('@')[0]] || {} : key !== id && T.motion[key] ? { ...T.motion[id], ...T.motion[key] } : T.motion[id] || {}, /* a young or risen body may have an entry of its own (leaf_01_s1): it lies over the grown one's */ headScale, box, height: box.max.y, length: rig.length, width: rig.width, radius: Math.max(rig.half, 0.22 * rig.length), headHeight: rig.head >= 0 ? rig.nP[rig.head].y : rig.H * 0.7, lift: rig.lift, plan: rig.plan, bones: rig.names, meshes, materials: mats, tris: fine ? line.nearTris : line.tris,
    /** Colours the skin; amount 0 brings the painted skin back. */ setTint(c, a = 0.5) { set(u.uTint.value, c, a); },
    /** Lights the glowing parts and the outline. */ setGlow(a, c) { if (c !== undefined) set(u.uGlow.value, c, 0); glow = a; bright(); }, setAct(a) { act = a; bright(); },
    /** Short blink of colour when hit. */ flash(c = '#ffffff', t = 0.12) { set(u.uFlash.value, c, 0.85); flashT = flashD = t; clearTimeout(info._f); const step = () => { if (gone) return; flashT -= 0.016; u.uFlash.value.w = Math.max(0, flashT / flashD) * 0.85; if (flashT > 0) info._f = setTimeout(step, 16); }; info._f = setTimeout(step, 16); },
    /** 0 = body, 1 = a body made of light. */ setLight(k, c) { set(u.uLit.value, c, THREE.MathUtils.clamp(k, 0, 1)); u.uFade.value.z = performance.now() * 0.001; },
    /** 0 = whole, 1 = gone; the edge burns in colour c. */ setDissolve(k, c) { set(u.uGone.value, c, THREE.MathUtils.clamp(k, 0, 1)); },
    /** See-through round a place in view space (x y z, r metres), only where this body is in front of it. k 0..1. */ setHole(v, r, k) { if (v) u.uHole.value.set(v.x, v.y, v.z, r); u.uHoleK.value = k; },
    setBlink(k) { ue.uLid.value = k; }, /** Where the eyes look, -1..1 to its left and up. */ setGaze(x, y) { ue.uGaze.value.set(x, y); },
    dispose() { if (gone) return; gone = true; clearTimeout(info._f); root.removeFromParent(); for (const m of mats) m.dispose(); for (const s of skeletons) s.dispose(); e.users--; e.used = ++clock; tidy(); },
  };
  if (rec.variant) applyVariant(info, rec.variant); /* forged creatures wear their own colours from the first frame */ else if (placeholder) info.setTint(cls.color, 0.62);
  try { attachWonder(info, root, tpl.scene, rec.cls || id.split('_')[0]); } catch (e) { console.error('wonder ' + id + ': ' + (e?.stack || e)); } // travelling light, windows into another sky, dissolving ends, circling orbs, rim light
  for (const s of tpl.shade || []) { const mat = dress(s.material, u, false, false), m = new THREE.Mesh(s.geometry, mat); mats.push(mat); m.name = s.name; m.frustumCulled = false; m.renderOrder = -1; m.onBeforeRender = (r, sc, cam) => { root.worldToLocal(eyeAt.setFromMatrixPosition(cam.matrixWorld)); m.rotation.y = Math.atan2(eyeAt.x, eyeAt.z) - s.az; m.updateMatrixWorld(); }; root.add(m); }
  return { root, info, dispose: info.dispose };
}
/** Reads a model into memory ahead of time (transformations, bosses). */
export async function preload(id, stage = 3, risen = false) { const T = await creatureTables(), l = T.models[stage < 3 ? `${id}_s${stage}` : risen ? `${id}_r` : id] || T.models[id]; if (l) await fetchModel(l.file).ready.catch(() => null); }
export function modelStats() { return { files: cache.size, inUse: [...cache.values()].reduce((s, e) => s + e.users, 0) }; }
