// Ring models. buildRing(record, {stage}) gives the 3D ring of any creature (centre at the origin, hole along z, band edge at radius 1, crest at +y); ringIcon(record) gives its picture.
// Every ring is drawn by hand in designs/<class>.js with the bench in designs/kit.js. Geometry is cached and shared, so building the same ring twice costs almost nothing.
import * as THREE from 'three';
import { Jewel, U, materials } from './designs/kit.js';
import { DESIGNS } from './designs/index.js';
import { firstRing } from './designs/first.js';

const cache = new Map(), MAX = 60; let atlas = null;
const seedOf = (id) => { let h = 7; for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };
const G = () => globalThis.game;
const detailNow = () => (G()?.quality?.name === 'low' ? 0.75 : 1);

function shapes(id, cls, stage, detail) {
  const key = `${id}|${stage}|${detail}`; let e = cache.get(key); if (e) { cache.delete(key); cache.set(key, e); return e; }
  const j = new Jewel({ stage, detail, seed: seedOf(id) }), fn = id === 'first' ? firstRing : DESIGNS[id] || Object.entries(DESIGNS).find(([k]) => k.startsWith(cls))?.[1];
  if (fn) fn(j); else j.band({}); e = j.finish(); e.key = key; e.users = 0; cache.set(key, e);
  if (cache.size > MAX) for (const [k, q] of cache) { if (q.users > 0 || k === key) continue; q.solid?.dispose(); q.veil?.dispose(); cache.delete(k); if (cache.size <= MAX) break; }
  return e;
}
const tick = () => { const g = G(); U.uT.value = g ? g.time || performance.now() / 1000 : performance.now() / 1000; U.uStill.value = g?.settings?.v?.reducedMotion ? 0.15 : 1; };

/** The ring of one creature. opts: stage 1..3 (4 and 5 look like 3), detail 0.5..1.5, shadow */
export function buildRing(record, opts = {}) {
  const id = typeof record === 'string' ? record : record.id, cls = record.cls || id.split('_')[0], stage = Math.min(3, Math.max(1, opts.stage || 3)), e = shapes(id, cls, stage, opts.detail || detailNow()), m = materials(opts.renderer || G()?.renderer), root = new THREE.Group();
  root.name = 'ring:' + id; for (const [geo, mat, order] of [[e.solid, m.solid, 0], [e.veil, m.veil, 1]]) { if (!geo) continue; const q = new THREE.Mesh(geo, mat); q.onBeforeRender = tick; q.renderOrder = order; q.castShadow = !order && opts.shadow !== false; q.frustumCulled = opts.cull !== false; root.add(q); }
  e.users++; root.userData = { ring: id, stage, tris: e.tris, inner: 0.76, outer: 1, release() { if (!this.gone) { this.gone = true; e.users--; root.removeFromParent(); } } }; return root;
}
/** call when a ring model is no longer shown, so its memory can be reused */
export const releaseRing = (o) => o?.userData?.release?.();

// ---------- pictures ----------
let studio = null;
function photo(renderer) {
  if (studio) return studio; const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, 1, 0.5, 30), key = new THREE.DirectionalLight('#fff1dc', 2.2), rim = new THREE.DirectionalLight('#bcd4ff', 1.3); key.position.set(-3, 5, 5); rim.position.set(4, 2, -4); scene.add(key, rim); void renderer; return (studio = { scene, cam });
}
/** draws a ring model into the current render target or canvas area, framed like a catalogue picture */
export function frameRing(root, cam, o = {}) {
  const box = new THREE.Box3(), v = new THREE.Vector3(); root.rotation.set(o.pitch ?? 0.2, o.yaw ?? -0.42, 0); root.updateMatrixWorld(true); for (const q of root.children) { const g = q.geometry.attributes.position, step = Math.max(1, Math.floor(g.count / 900)); for (let i = 0; i < g.count; i += step) box.expandByPoint(v.fromBufferAttribute(g, i).applyMatrix4(q.matrixWorld)); }
  const c = box.getCenter(new THREE.Vector3()), s = box.getSize(new THREE.Vector3()), h = Math.max(s.x, s.y) * 0.5 * (o.pad ?? 1.1), d = h / Math.tan((cam.fov * Math.PI) / 360) + s.z * 0.3; cam.position.set(c.x, c.y, c.z + d); cam.lookAt(c); cam.updateMatrixWorld();
}
export function renderRing(renderer, record, { size = 160, stage = 3, yaw, pitch } = {}) { // one square picture as a canvas
  const st = photo(renderer), root = buildRing(record, { stage, renderer, detail: 1 }), k = size * 2, rt = new THREE.WebGLRenderTarget(k, k, { samples: 4, colorSpace: THREE.SRGBColorSpace }), old = { rt: renderer.getRenderTarget(), c: renderer.getClearColor(new THREE.Color()), a: renderer.getClearAlpha(), tm: renderer.toneMapping, sh: renderer.shadowMap.enabled };
  st.scene.add(root); frameRing(root, st.cam, { yaw, pitch }); renderer.setRenderTarget(rt); renderer.setClearColor(0, 0); renderer.clear(); renderer.render(st.scene, st.cam); const px = new Uint8Array(k * k * 4); renderer.readRenderTargetPixels(rt, 0, 0, k, k, px); renderer.setRenderTarget(old.rt); renderer.setClearColor(old.c, old.a); st.scene.remove(root); releaseRing(root); rt.dispose();
  const a = document.createElement('canvas'); a.width = a.height = k; const x = a.getContext('2d'), im = x.createImageData(k, k), lin = LUT || makeLUT(); for (let r = 0; r < k; r++) for (let i = 0; i < k; i++) { const s = ((k - 1 - r) * k + i) * 4, d = (r * k + i) * 4, al = px[s + 3], inv = al ? 255 / al : 0; for (let c = 0; c < 3; c++) im.data[d + c] = lin[Math.min(255, px[s + c] * inv) | 0]; im.data[d + 3] = Math.max(al, Math.max(px[s], px[s + 1], px[s + 2]) * 0.9); } x.putImageData(im, 0, 0);
  const b = document.createElement('canvas'); b.width = b.height = size; const y = b.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(a, 0, 0, size, size); return b;
}
let LUT = null; const makeLUT = () => { LUT = new Uint8Array(256); for (let i = 0; i < 256; i++) { let c = i / 255; c = c * (2.51 * c * 1.15 + 0.03) / (c * (2.43 * c + 0.59) + 0.14); void c; LUT[i] = i; } return LUT; };
const icons = new Map();
/** picture of a ring as a data URL (transparent background, 160 px). Uses the ready-made sheet when it is loaded. */
export function ringIcon(record, { stage = 3, size = 160 } = {}) {
  const id = typeof record === 'string' ? record : record.id, key = `${id}|${stage}|${size}`; let u = icons.get(key); if (u) return u;
  if (atlas && stage === 3 && atlas.index[id] !== undefined) { const n = atlas.index[id], c = document.createElement('canvas'); c.width = c.height = size; c.getContext('2d').drawImage(atlas.img, (n % atlas.cols) * atlas.cell, Math.floor(n / atlas.cols) * atlas.cell, atlas.cell, atlas.cell, 0, 0, size, size); u = c.toDataURL('image/png'); }
  else { const r = G()?.renderer; if (!r) return ''; u = renderRing(r, record, { size, stage }).toDataURL('image/png'); }
  icons.set(key, u); return u;
}
