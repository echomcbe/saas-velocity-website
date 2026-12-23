// Things of the story that you can see and touch: a soft ring of light on the ground where something can be done, small finds, and the little golden ring that floats above somebody who has a request.
import * as THREE from 'three';

const TINT = { main: '#ffd27a', gate: '#ffd27a', side: '#9fe0ff', life: '#b9f0a0', care: '#ffb3cf', forge: '#ffb27a', legend: '#e2c0ff', match: '#ffe08a', page: '#ffe9b8' };
/** A torn sheet of paper, a little curled. */
function sheet() { const g = new THREE.PlaneGeometry(0.34, 0.46, 8, 8), p = g.attributes.position; for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i); if (x < -0.16) x += Math.abs(Math.sin(y * 31)) * 0.045; if (y < -0.22) y += Math.abs(Math.sin(x * 43)) * 0.03; p.setXYZ(i, x, y, Math.sin(x * 9 + 0.6) * 0.035 + y * y * 0.35); } g.computeVertexNormals(); return g; }
export class Things {
  constructor(S) { this.S = S; this.g = S.g; this.list = new Map(); this.marks = new Map(); this.pool = []; this.t = 0; }
  init() {
    const add = { blending: THREE.AdditiveBlending, transparent: true, depthWrite: false };
    this.geo = { ring: new THREE.RingGeometry(0.62, 0.8, 40).rotateX(-Math.PI / 2), beam: new THREE.CylinderGeometry(0.72, 0.78, 1.7, 28, 1, true).translate(0, 0.85, 0), torus: new THREE.TorusGeometry(0.17, 0.045, 10, 28), gem: new THREE.OctahedronGeometry(0.14, 0), glow: new THREE.PlaneGeometry(0.9, 0.9), page: sheet() };
    const c = document.createElement('canvas'); c.width = 4; c.height = 64; const x = c.getContext('2d'), gr = x.createLinearGradient(0, 0, 0, 64); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(255,255,255,.85)'); x.fillStyle = gr; x.fillRect(0, 0, 4, 64); this.fade = new THREE.CanvasTexture(c);
    const d = document.createElement('canvas'); d.width = d.height = 64; const y = d.getContext('2d'), rg = y.createRadialGradient(32, 32, 1, 32, 32, 32); rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(0.25, 'rgba(255,255,255,.55)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); y.fillStyle = rg; y.fillRect(0, 0, 64, 64); this.dot = new THREE.CanvasTexture(d);
    this.mat = {}; for (const [k, col] of Object.entries(TINT)) this.mat[k] = { ring: new THREE.MeshBasicMaterial({ color: col, ...add, opacity: 0.7, side: THREE.DoubleSide }), beam: new THREE.MeshBasicMaterial({ color: col, map: this.fade, ...add, opacity: 0.32, side: THREE.DoubleSide }), glow: new THREE.MeshBasicMaterial({ color: col, map: this.dot, ...add, opacity: 0.75 }), paper: k === 'page' ? new THREE.MeshStandardMaterial({ color: '#f3e6c8', roughness: 0.95, side: THREE.DoubleSide, emissive: '#6b5530', emissiveIntensity: 0.35 }) : null, gem: new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9, roughness: 0.3, metalness: 0.5 }) };
  }
  /** Keeps exactly the wanted things in the world. want: [{key, kind:'use'|'find', pos, tone}] */
  sync(want) {
    const seen = new Set(), me = this.g.player.pos; for (const w of want) { seen.add(w.key); let t = this.list.get(w.key); if (!t && w.pos.distanceTo(me) < 90) { t = this.make(w); this.list.set(w.key, t); } if (t) t.w = w; }
    for (const [k, t] of this.list) if (!seen.has(k) || t.w.pos.distanceTo(me) > 110) { this.g.scene.remove(t.o); this.list.delete(k); }
  }
  make(w) {
    const M = this.mat[w.tone] || this.mat.side, o = new THREE.Group(); if (w.kind === 'use') { const a = new THREE.Mesh(this.geo.ring, M.ring), b = new THREE.Mesh(this.geo.beam, M.beam); a.position.y = 0.06; b.renderOrder = 3; o.add(a, b); } else { const paper = w.kind === 'page', a = new THREE.Mesh(paper ? this.geo.page : this.geo.gem, paper ? M.paper : M.gem), b = new THREE.Mesh(this.geo.glow, M.glow); if (paper) { a.castShadow = true; a.rotation.x = 0.5; } a.position.y = 0.45; b.position.y = 0.45; b.renderOrder = 3; o.add(a, b); o.userData.gem = a; o.userData.glow = b; }
    o.position.copy(w.pos); this.g.scene.add(o); return { o, w, born: this.t };
  }
  /** Golden ring above a person. tone null takes it away. */
  mark(id, tone) { const m = this.marks.get(id); if (!tone) { if (m) { this.g.scene.remove(m.o); this.marks.delete(id); } return; } if (m) { if (m.tone !== tone) { m.tone = tone; m.a.material = this.mat[tone].gem; m.b.material = this.mat[tone].glow; } return; } const o = new THREE.Group(), a = new THREE.Mesh(this.geo.torus, this.mat[tone].gem), b = new THREE.Mesh(this.geo.glow, this.mat[tone].glow); b.scale.setScalar(0.9); o.add(a, b); this.g.scene.add(o); this.marks.set(id, { o, a, b, tone }); }
  update(dt) {
    this.t += dt; const cam = this.g.camera, still = this.g.settings.v.reducedMotion, t = still ? 0 : this.t; for (const q of this.list.values()) { const k = Math.min(1, (this.t - q.born) * 2.5); q.o.position.copy(q.w.pos); if (q.w.kind === 'use') { q.o.children[0].scale.setScalar(k * (1 + Math.sin(t * 2.4) * 0.06)); q.o.children[1].scale.set(k, k * (0.92 + Math.sin(t * 1.7) * 0.08), k); } else { q.o.userData.gem.rotation.y = t * 1.6; q.o.userData.gem.position.y = q.o.userData.glow.position.y = 0.45 + Math.sin(t * 2.2 + q.o.id) * 0.06; q.o.userData.glow.quaternion.copy(cam.quaternion); q.o.scale.setScalar(k); } }
    for (const [id, m] of this.marks) { const n = this.S.cast.get(id); if (!n || this.S.scenes.busy) { m.o.visible = false; continue; } const d = n.pos.distanceTo(cam.position); m.o.visible = d < 60; m.o.position.set(n.pos.x, n.pos.y + (n.height || 1.75) + 0.42 + Math.sin(t * 2 + m.o.id) * 0.05, n.pos.z); m.o.scale.setScalar(Math.min(2.4, Math.max(1, d / 11))); m.a.rotation.y = t * 1.4; m.b.quaternion.copy(cam.quaternion); }
  }
  clear() { for (const t of this.list.values()) this.g.scene.remove(t.o); this.list.clear(); for (const id of [...this.marks.keys()]) this.mark(id, null); }
}
