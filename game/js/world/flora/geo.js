// Turns the plain lists of build.js into geometry. Most meshes are made by worker.js, so that walking into a new land never stops the game.
import * as THREE from 'three';
import { buildData } from './kinds.js';
import { paintLeaves, paintSurfaces } from './paint.js';

const FORM = { position: [3], normal: [4, true], uv: [2], aA: [4, true], aB: [4, true], aK: [4], aX: [3], aD: [4], aW: [4] };
export function toGeometry(d) { const g = new THREE.BufferGeometry(); for (const k in FORM) if (d[k]) g.setAttribute(k, new THREE.BufferAttribute(d[k], FORM[k][0], !!FORM[k][1])); g.setIndex(new THREE.BufferAttribute(d.index, 1)); const u = d.info; g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, (u.y0 + u.y1) / 2, 0), Math.hypot(u.rad, (u.y1 - u.y0) / 2)); g.userData = u; return g; }
export const buildKind = (id, lod = 0) => toGeometry(buildData(id, lod));

/** Asks the worker for a mesh. Without a worker the mesh is made here. */
export class Smith {
  constructor() { this.wait = new Map(); this.n = 0; try { this.w = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' }); this.w.onmessage = (e) => { const f = this.wait.get(e.data.n); this.wait.delete(e.data.n); f?.(e.data.d ? toGeometry(e.data.d) : null); }; this.w.onerror = () => this.fail(); } catch (e) { this.w = null; } }
  fail() { this.w = null; const l = [...this.wait.values()]; this.wait.clear(); for (const f of l) f(null); }
  /** done(geometry), or done(null) when the worker can not do it. */
  ask(id, lod, done) { if (!this.w) return done(null); this.wait.set(++this.n, done); this.w.postMessage({ n: this.n, id, lod }); }
  dispose() { this.w?.terminate(); this.w = null; this.wait.clear(); }
}

const SOFT = { format: THREE.RGBAFormat, type: THREE.UnsignedByteType, magFilter: THREE.LinearFilter, minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true, anisotropy: 4, needsUpdate: true };
export const leafAtlas = (px = 2048, d = paintLeaves(px)) => Object.assign(new THREE.DataTexture(d, px, px), SOFT);
export const surfaces = (d = paintSurfaces()) => Object.assign(new THREE.DataArrayTexture(d, 256, 256, d.length / 262144), SOFT, { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping });
/** Both textures, painted beside the game. */
export function paintAll(px) {
  return new Promise((done) => {
    const here = () => done([leafAtlas(px), surfaces()]); let w = null; try { w = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' }); } catch (e) { here(); return; }
    w.onmessage = (e) => { w.terminate(); if (e.data.leaves) done([leafAtlas(px, e.data.leaves), surfaces(e.data.stone)]); else here(); }; w.onerror = () => { w.terminate(); here(); }; w.postMessage({ paint: px });
  });
}
