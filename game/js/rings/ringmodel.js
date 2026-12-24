// Ring models. buildRing(record, {stage}) gives the 3D ring of any creature (centre at the origin, hole along z, band edge at radius 1, crest at +y); ringIcon(record) gives its picture.
// Every ring is drawn by hand in designs/<class>.js with the bench in designs/kit.js. Geometry is cached and shared, so building the same ring twice costs almost nothing.
import * as THREE from 'three';
import { Jewel, U, S, M, at, arc, mix, PI, TAU, materials } from './designs/kit.js';
import { DESIGNS } from './designs/index.js';
import { firstRing, blankRing } from './designs/first.js';
import { hang } from './designs/charms.js';
import { secondCut, readyGlow } from './designs/risen.js';
import { FINDS } from './designs/finds.js';
import { RELICS, soft } from './designs/relics.js';
import { PROPS } from './designs/props.js';
import { DEED_RELICS, DEED_PROPS } from './designs/deeds.js';
Object.assign(RELICS, DEED_RELICS); Object.assign(PROPS, DEED_PROPS); // what the mythical beings wait for

const SPECIAL = { first: firstRing, aeonyx: firstRing, blank: blankRing, blank_ring: blankRing };

const cache = new Map(), MAX = 60;
const seedOf = (id) => { let h = 7; for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };
const G = () => globalThis.game;
const detailNow = () => (G()?.quality?.name === 'low' ? 0.75 : 1);

function shapes(id, cls, stage, detail, record, risen) {
  const key = `${id}|${stage}${risen ? 'r' : ''}|${detail}`; let e = cache.get(key); if (e) { cache.delete(key); cache.set(key, e); return e; }
  const j = new Jewel({ stage, detail, seed: seedOf(id) }), fn = DESIGNS[id] || SPECIAL[id] || DESIGNS[record?.ringLike] || (cls === 'myth' ? firstRing : Object.entries(DESIGNS).find(([k]) => k.startsWith(cls + '_'))?.[1]);
  if (fn) fn(j); else j.band({}); if (risen) secondCut(j, id, cls); e = j.finish(); e.key = key; e.users = 0; cache.set(key, e);
  if (cache.size > MAX) for (const [k, q] of cache) { if (q.users > 0 || k === key) continue; q.solid?.dispose(); q.veil?.dispose(); cache.delete(k); if (cache.size <= MAX) break; }
  return e;
}
/** Makes the shape of a ring ready while nothing happens, so that the first throw does not stutter. True when there was something to do. */
export function warmRing(record, stage = 3, risen = false) { const st = Math.min(3, Math.max(1, stage || 3)), d = detailNow(); if (!record?.id || cache.has(`${record.id}|${st}${risen ? 'r' : ''}|${d}`)) return false; shapes(record.id, record.cls || record.id.split('_')[0], st, d, record, risen); return true; }
const tick = () => { const g = G(); U.uT.value = g ? g.time || performance.now() / 1000 : performance.now() / 1000; U.uStill.value = g?.settings?.v?.reducedMotion ? 0.15 : 1; };

const put = (root, e, m, shadow, cull) => { for (const [geo, mat, order] of [[e.solid, m.solid, 0], [e.veil, m.veil, 1]]) { if (!geo) continue; const q = new THREE.Mesh(geo, mat); q.onBeforeRender = tick; q.renderOrder = order; q.castShadow = !order && shadow; q.frustumCulled = cull; root.add(q); } e.users++; };
/** One cached shape that is not a creature's ring: the smith's marks, a trinket. */
function piece(key, make, detail = 1) { let e = cache.get(key); if (e) { cache.delete(key); cache.set(key, e); return e; } const j = new Jewel({ stage: 3, detail, seed: seedOf(key) }); make(j); e = j.finish(); e.key = key; e.users = 0; cache.set(key, e); return e; }

/** What the smith leaves behind: a bright seam round the inside that grows with every step, a fine engraved lip, one gold nail for every step, a set stone at 3 and at 5. */
const SEAM = ['#ffd9a0', '#ffd9a0', '#ffd27a', '#ffc85a', '#ffdc8a', '#fff0c0'];
function smithMarks(j, n, col) {
  const R = 0.795, z = 0.062 + n * 0.004, W = 0.142; j.tube(arc(R - 0.004, 0, TAU), { closed: true, r: 0.008 + n * 0.002, n: 120, k: 5, s: S.lamp, c: mix(col, SEAM[n], 0.5), g: 0.4 + n * 0.24 });
  for (const s of [-1, 1]) { // a gold lining that opens a little at both ends, so that it can be seen from the front
    j.sheet(96, 5, (u, v) => { const a = u * TAU, k = v * v; return [(R + 0.034 * k) * Math.cos(a), (R + 0.034 * k) * Math.sin(a), s * (z + (W - z) * v)]; }, { s: S.gold, wrapU: true, e: n > 1 ? 14 : 0 });
    j.tube(arc(R + 0.034, 0, TAU, s * W), { closed: true, r: 0.0105 + n * 0.0008, n: 120, k: 6, s: S.gold }); if (n > 2) j.tube((t) => { const a = t * TAU; return [(R + 0.02) * Math.cos(a), (R + 0.02) * Math.sin(a), s * (W - 0.03 + 0.009 * Math.sin(a * (10 + n * 6)))]; }, { closed: true, r: 0.0045, n: 60 * n + 130, k: 4, s: S.gold, c: '#fff0c0' }); if (n > 3) j.tube(arc(R + 0.006, 0, TAU, s * (z + 0.012)), { closed: true, r: 0.006, n: 110, k: 5, s: S.lamp, c: mix(col, SEAM[n], 0.5), g: 0.5 + (n - 3) * 0.3 });
  }
  for (const s of [1, -1]) for (let i = 0; i < n; i++) { const a = -PI / 2 + (i - (n - 1) / 2) * 0.21 * s, big = i === 2 || i === 4; j.in(M().t(Math.cos(a) * (R + 0.03), Math.sin(a) * (R + 0.03), s * (W + 0.014)).ry(s > 0 ? 0 : PI), () => { if (big) j.set(0.046, { c: col, claws: 5, g: 0.5 }); else j.ball([0.031, 0.031, 0.022], { s: S.gold, c: '#ffd98a', n: 6, k: 10 }); }); }
}
/** Where trinkets hang on a ring: at the very bottom, then left and right of it. */
const HOOKS = [-PI / 2, -PI / 2 - 0.5, -PI / 2 + 0.5], RANK = { common: 0, fine: 1, rare: 2, legendary: 3 };
const charmShape = (id, rank) => piece(`charm|${id}|${rank}`, (j) => hang(j, id, rank), 0.6);
/** A trinket on its hoop, held at the origin and hanging down to about y -0.52. The same shape is shared by all copies. */
export function buildCharm(t, o = {}) {
  const id = typeof t === 'string' ? t : t.id, rank = typeof t === 'object' ? RANK[t.rarity] ?? 0 : o.rank ?? RANK[(G()?.data?.trinkets?.trinkets || []).find?.((q) => q.id === id)?.rarity] ?? 1, e = charmShape(id, rank), root = new THREE.Group(); root.name = 'charm:' + id; put(root, e, materials(o.renderer || G()?.renderer), o.shadow !== false, o.cull !== false);
  root.userData = { charm: id, tris: e.tris, release() { if (!this.gone) { this.gone = true; e.users--; root.removeFromParent(); } } }; return root;
}

// ---------- things that help a ring to grow ----------
const single = (key, make, detail, o) => { const e = piece(key, make, detail), root = new THREE.Group(); root.name = key; put(root, e, materials(o.renderer || G()?.renderer), o.shadow !== false, o.cull !== false); root.userData = { tris: e.tris, release() { if (!this.gone) { this.gone = true; e.users--; root.removeFromParent(); } } }; return root; };
/** The class find that lies about in the homeland of a class (fire, water ...). About 0.4 wide, the ground is at y -0.2. */
export const buildFind = (cls, o = {}) => (FINDS['g_' + cls] || FINDS[cls] ? single('find|' + cls, FINDS['g_' + cls] || FINDS[cls], 0.9, o) : null);
/** One relic of a legendary (fire_L1_r2), the same size. */
export const buildRelic = (id, o = {}) => (RELICS[id] ? single('relic|' + id, (j) => RELICS[id](soft(j)), 0.9, o) : null);
/** What stands round a relic, in metres. userData.prop = {at, rot, spin, bob}: where the relic goes. */
export const buildProp = (name, o = {}) => { const p = PROPS[name]; if (!p) return null; const g = name === 'none' ? Object.assign(new THREE.Group(), { userData: { release() { g0(this); } } }) : single('prop|' + name, p.make, 0.85, o); g.userData.prop = p; g.userData.root = g; return g; };
const g0 = (u) => u.root?.removeFromParent();

/** The ring of one creature. opts: stage 1..3 (4 and 5 look like 3), detail 0.5..1.5, shadow, temper 0..5, trinkets [ids], risen (the second cut of a legendary), ready (the soft light of a full circle) */
export function buildRing(record, opts = {}) {
  const id = typeof record === 'string' ? record : record.id, cls = record.cls || id.split('_')[0], stage = Math.min(3, Math.max(1, opts.stage || 3)), risen = !!opts.risen && /_L[12]$/.test(id), e = shapes(id, cls, stage, opts.detail || detailNow(), record, risen), m = materials(opts.renderer || opts.game?.renderer || G()?.renderer), root = new THREE.Group(), used = [e], kids = [], sh = opts.shadow !== false, cull = opts.cull !== false;
  root.name = 'ring:' + id; put(root, e, m, sh, cull); let tris = e.tris; const T = Math.min(5, opts.temper | 0);
  if (T > 0) { const c = G()?.data?.classes?.[cls]?.color || TINT[cls] || '#ffd27a', q = piece(`temper|${T}|${c}`, (j) => smithMarks(j, T, c)); put(root, q, m, false, cull); used.push(q); tris += q.tris; }
  (opts.trinkets || []).slice(0, 3).forEach((t, i) => { if (!t) return; const k = buildCharm(t, { ...opts, shadow: sh, cull }), a = HOOKS[i]; k.scale.setScalar(0.82); k.position.set(Math.cos(a) * 0.985, Math.sin(a) * 0.985, 0.03 + i * 0.01); root.add(k); kids.push(k); tris += k.userData.tris; });
  if (opts.ready) { const c = G()?.data?.classes?.[cls]?.color || TINT[cls] || '#ffd27a', q = piece('ready|' + c, (j) => readyGlow(j, c)); put(root, q, m, false, cull); used.push(q); }
  root.userData = { ring: id, stage, risen, tris, inner: 0.76, outer: 1, release() { if (this.gone) return; this.gone = true; for (const q of used) q.users--; for (const k of kids) k.userData.release(); root.removeFromParent(); } }; return root;
}
const TINT = { fire: '#ff6a2b', water: '#2fb6d8', ice: '#bfeaff', earth: '#c98a4b', leaf: '#7fc84a', magic: '#9a5cff', sky: '#8fc4ff', electric: '#ffd21f', fairy: '#ff8fc0', dark: '#7a6ad0', light: '#ffe08a', poison: '#a6f02f' };
/** call when a ring model is no longer shown, so its memory can be reused */
export const releaseRing = (o) => o?.userData?.release?.();

// ---------- pictures ----------
let studio = null;
function photo(renderer) {
  if (studio) return studio; const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, 1, 0.5, 30), key = new THREE.DirectionalLight('#fff1dc', 2.2), rim = new THREE.DirectionalLight('#bcd4ff', 1.3); key.position.set(-3, 5, 5); rim.position.set(4, 2, -4); scene.add(key, rim); void renderer; return (studio = { scene, cam });
}
/** draws a ring model into the current render target or canvas area, framed like a catalogue picture */
export function frameRing(root, cam, o = {}) {
  const box = new THREE.Box3(), v = new THREE.Vector3(); root.rotation.set(o.pitch ?? 0.2, o.yaw ?? -0.42, 0); root.updateMatrixWorld(true); root.traverse((q) => { if (!q.geometry) return; const g = q.geometry.attributes.position, step = Math.max(1, Math.floor(g.count / 40000)); /* every tip counts, or the crest is cut off */ for (let i = 0; i < g.count; i += step) box.expandByPoint(v.fromBufferAttribute(g, i).applyMatrix4(q.matrixWorld)); });
  const c = box.getCenter(new THREE.Vector3()), s = box.getSize(new THREE.Vector3()), h = Math.max(s.x, s.y) * 0.5 * (o.pad ?? 1.07), d = h / Math.tan((cam.fov * Math.PI) / 360) + s.z * 0.5; cam.position.set(c.x, c.y, c.z + d); cam.lookAt(c); cam.updateMatrixWorld();
}
const DEV = {}; // the darkroom: a sharp picture with real highlights, then film curve and screen colours
function darkroom(k) {
  if (DEV.k !== k) { DEV.raw?.dispose(); DEV.out?.dispose(); DEV.k = k; DEV.raw = new THREE.WebGLRenderTarget(k, k, { samples: 4, type: THREE.HalfFloatType }); DEV.out = new THREE.WebGLRenderTarget(k, k); DEV.px = new Uint8Array(k * k * 4); }
  if (!DEV.cam) { DEV.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); DEV.mat = new THREE.ShaderMaterial({ uniforms: { t: { value: null } }, depthTest: false, depthWrite: false, blending: THREE.NoBlending, toneMapped: false, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
    fragmentShader: `uniform sampler2D t;varying vec2 u;vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}void main(){vec4 c=max(texture2D(t,u),0.);float a=clamp(c.a,0.,1.);vec3 q=aces(c.rgb*.78);q=mix(q*12.92,1.055*pow(max(q,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,q));a=max(a,max(q.r,max(q.g,q.b))*.96);gl_FragColor=vec4(a>0.?min(q/a,1.):vec3(0.),a);}` }); DEV.scene = new THREE.Scene(); DEV.scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), DEV.mat)); }
  return DEV;
}
/** takes a square picture of a model that is already standing in front of the camera; gives a canvas with a clear background */
function snap(renderer, scene, cam, size) {
  const k = Math.min(1024, size * 2), D = darkroom(k), old = { rt: renderer.getRenderTarget(), c: renderer.getClearColor(new THREE.Color()), a: renderer.getClearAlpha(), au: renderer.autoClear, x: renderer.xr.enabled, sh: renderer.shadowMap.autoUpdate };
  renderer.xr.enabled = false; renderer.shadowMap.autoUpdate = false; renderer.autoClear = true; renderer.setClearColor(0, 0); renderer.setRenderTarget(D.raw); renderer.clear(); renderer.render(scene, cam); D.mat.uniforms.t.value = D.raw.texture; renderer.setRenderTarget(D.out); renderer.render(D.scene, D.cam); renderer.readRenderTargetPixels(D.out, 0, 0, k, k, D.px);
  renderer.setRenderTarget(old.rt); renderer.setClearColor(old.c, old.a); renderer.autoClear = old.au; renderer.xr.enabled = old.x; renderer.shadowMap.autoUpdate = old.sh;
  const a = document.createElement('canvas'); a.width = a.height = k; const x = a.getContext('2d'), im = x.createImageData(k, k); for (let r = 0; r < k; r++) im.data.set(D.px.subarray((k - 1 - r) * k * 4, (k - r) * k * 4), r * k * 4); x.putImageData(im, 0, 0);
  if (k === size) return a; const b = document.createElement('canvas'); b.width = b.height = size; const y = b.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(a, 0, 0, size, size); return b;
}
/** one square picture of a ring as a canvas */
export function renderRing(renderer, record, { size = 160, stage = 3, yaw, pitch, temper, trinkets, pad, risen } = {}) {
  const st = photo(renderer), root = buildRing(record, { stage, renderer, detail: 1, temper, trinkets, risen }); st.scene.add(root); frameRing(root, st.cam, { yaw, pitch, pad }); const c = snap(renderer, st.scene, st.cam, size); releaseRing(root); return c;
}
export function renderCharm(renderer, t, { size = 96 } = {}) { const st = photo(renderer), root = buildCharm(t, { renderer }); st.scene.add(root); frameRing(root, st.cam, { yaw: -0.4, pitch: 0.16, pad: 1.06 }); const c = snap(renderer, st.scene, st.cam, size); root.userData.release(); return c; }

// The two printed sheets hold a ready picture of every ring at its last stage and of every trinket, so that a full ring book opens at once. They are printed from these same models.
const SHEETS = { rings: null, charms: null };
if (typeof Image !== 'undefined') fetch(new URL('./sheets/index.json', import.meta.url)).then((r) => (r.ok ? r.json() : null)).then((ix) => { for (const k of ['rings', 'charms']) { if (!ix?.[k]) continue; const img = new Image(); img.onload = () => { SHEETS[k] = { img, cell: ix[k].cell, cols: ix[k].cols, at: Object.fromEntries(ix[k].ids.map((id, i) => [id, i])) }; }; img.src = new URL('./sheets/' + ix[k].file, import.meta.url).href; } }).catch(() => {});
const cutOut = (S, id, size) => { const n = S.at[id], c = document.createElement('canvas'); c.width = c.height = size; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(S.img, (n % S.cols) * S.cell, Math.floor(n / S.cols) * S.cell, S.cell, S.cell, 0, 0, size, size); return c; };
const icons = new Map(), url = (c) => c.toDataURL('image/webp', 0.92);
const keep = (key, u, max = 420) => { if (icons.size > max) icons.delete(icons.keys().next().value); icons.set(key, u); return u; };
/** picture of a ring as a data URL (clear background). opts: stage, size, temper, trinkets */
export function ringIcon(record, { stage = 3, size = 160, temper = 0, trinkets = null, game = null, risen = false } = {}) {
  const id = typeof record === 'string' ? record : record.id, tr = (trinkets || []).filter(Boolean), st = Math.min(3, Math.max(1, stage || 3)), key = `${id}|${st}${risen ? 'r' : ''}|${size}|${temper | 0}|${tr}`, u = icons.get(key); if (u) return u;
  const S1 = SHEETS.rings; if (S1 && st === 3 && !risen && !temper && !tr.length && size <= S1.cell * 1.3 && S1.at[id] !== undefined) return keep(key, url(cutOut(S1, id, size)));
  const r = game?.renderer || G()?.renderer; return r ? keep(key, url(renderRing(r, record, { size, stage: st, temper, trinkets, risen }))) : '';
}
/** picture of a find (g_fire) or a relic (fire_L1_r1) as a data URL */
export function findIcon(id, { size = 96, game = null } = {}) { const key = `f|${id}|${size}`, u = icons.get(key); if (u) return u; const r = game?.renderer || G()?.renderer, root = r && (id.startsWith('g_') ? buildFind(id.slice(2), { renderer: r }) : buildRelic(id, { renderer: r })); if (!root) return ''; const st = photo(r); st.scene.add(root); frameRing(root, st.cam, { yaw: -0.45, pitch: 0.2, pad: 1.06 }); const c = snap(r, st.scene, st.cam, size); root.userData.release(); return keep(key, url(c)); }
/** picture of a trinket as a data URL */
export function charmIcon(t, { size = 96, game = null } = {}) {
  const id = typeof t === 'string' ? t : t.id, key = `c|${id}|${size}`, u = icons.get(key); if (u) return u; const S1 = SHEETS.charms; if (S1 && size <= S1.cell * 1.3 && S1.at[id] !== undefined) return keep(key, url(cutOut(S1, id, size)));
  const r = game?.renderer || G()?.renderer; return r ? keep(key, url(renderCharm(r, t, { size }))) : '';
}
