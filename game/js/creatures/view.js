// The visible side of a creature: loads near and far models, swaps them by distance, runs the animator, and stands in a simple shape while a model is missing.
import * as THREE from 'three';

let modelJs, animJs; // the animation team's modules; null when they are not there yet
const tools = (async () => { const get = async (p) => { try { return await import(p); } catch (e) { if (!/Failed to fetch|404|Cannot find|error loading/i.test(String(e))) console.error('creature view ' + p + ': ' + (e?.stack || e)); return null; } }; [modelJs, animJs] = await Promise.all([get('./model.js'), get('./anim.js')]); })();
export const viewReady = () => tools;
export const modelTools = () => modelJs;

const LENGTH = { idle: 2, bite: 0.7, slash: 0.7, slam: 1, charge: 0.9, cast: 0.9, roar: 1.6, tail: 0.9, hit: 0.4, stagger: 1.1, dodge: 0.5, faint: 1.6, wake: 1.2, eat: 1.6, happy: 1.4, sad: 1.4, evolve: 2.4, wear: 1, special: 1.6, jump: 0.6, land: 0.5, sleep: 3, guard: 1 };
export const LOOPS = new Set(['idle', 'walk', 'run', 'fall', 'swim', 'fly', 'glide', 'guard', 'sleep', 'eat']);
const KEEP = ['flying', 'flyW', 'floatW', 'swim', 'move', 'tuck', 'trail', 'gliding', 'gp', 'alert', 'bank'];
const box = new THREE.Box3(), vec = new THREE.Vector3();

export class View {
  constructor(c) { this.c = c; this.level = -1; this.root = null; this.anim = null; this.info = null; this.base = 1; this.loop = null; this.ticket = 0; this.shadow = null; this.look = null; this.pending = false; this.half = new THREE.Vector3(0.5, 0.5, 0.5); }
  // level 0 near, 1 far. Keeps the old shape on screen until the new one is ready.
  async want(level) {
    if (this.level === level || this.dead) return; this.level = level; const t = ++this.ticket, c = this.c; this.pending = true; let m = null;
    await tools; try { m = modelJs?.loadCreature ? await modelJs.loadCreature(c.id, { stage: c.stage, risen: !!c.risen, far: level === 1 }) : null; } catch (e) { if (!View.warned) { View.warned = true; console.warn('creature model: ' + (e?.message || e)); } }
    if (t !== this.ticket || this.dead) { if (m) release(m); return; }
    if (!m?.root) m = stand(c); this.set(m); this.pending = false;
  }
  set(m) {
    const was = this.anim, keep = was && KEEP.map((k) => was[k]); this.drop(); const c = this.c, r = m.root; this.model = m; this.root = r; this.info = m.info || {}; r.position.set(0, 0, 0); r.rotation.set(0, 0, 0); r.scale.setScalar(1); r.updateMatrixWorld(true);
    const bx = this.info.box?.isBox3 ? this.info.box : box.setFromObject(r), hy = bx.max.y - Math.min(0, bx.min.y), lz = bx.max.z - bx.min.z; this.native = Math.max(0.2, hy, lz); this.half.set((bx.max.x - bx.min.x) / 2, hy / 2, lz / 2).divideScalar(this.native);
    c.fit?.(hy / this.native, lz / this.native, trunk(this.info, bx) / this.native); this.base = 1 / this.native; r.scale.setScalar(this.base); r.position.y = -Math.min(0, bx.min.y) * this.base * (c.nature.P.sea ? 0 : 1) + 0; (c.body || c.root).add(r); this.shadow = null; this.meshes = []; r.traverse((o) => { if (o.isMesh) { o.receiveShadow = true; o.castShadow = false; o.frustumCulled = false; this.meshes.push(o); } });
    this.info.metres = c.grown || c.size || 0; this.info.was = (c.nature.was || 0) * ([0, 0.45, 0.7][c.stage] || 1); this.anim = m.anim || null; this.leans = !m.anim; if (!this.anim && animJs?.Animator) { try { this.anim = new animJs.Animator(r, c.data, this.info); } catch (e) { console.error('animator ' + c.id + ': ' + (e?.stack || e)); } }
    if (c.nature.P.sea) { this.anim?.float?.(); const q = swimFit(this.info, r, this.anim, bx); r.position.y = -q.core * this.base; c.fitSwim?.(q.low * this.base, q.high * this.base); } // the place of a sea body is the middle of its trunk
    if (this.anim?.feet) this.anim.onFoot = (i, at, power) => c.sys?.foot?.(c, at, power);
    if (this.shine) { const k = this.shine; this.shine = 0; this.pending = false; this.eyes(k); }
    if (this.last && this.anim) { this.move(this.last); if (keep) KEEP.forEach((k, i) => { if (keep[i] !== undefined && k in this.anim) this.anim[k] = keep[i]; }); } // the new model goes on in the middle of the same wing beat
    if (this.loop) this.play(this.loop, { loop: true, fade: 0 });
  }
  play(name, o) { this.loop = o?.loop || LOOPS.has(name) ? (name === 'idle' ? null : name) : null; let s; try { s = this.anim?.play?.(name, o); } catch (e) { this.oops(e); } return typeof s === 'number' && s > 0 && isFinite(s) ? s : LENGTH[name] || 0.8; }
  /** Back in sight after moving unseen: the feet start fresh where the body is now. */
  sync() { if (this.anim && 'first' in this.anim) this.anim.first = true; }
  move(o) { this.last = o; try { this.anim?.setLocomotion?.(o); } catch (e) { this.oops(e); } }
  lookAt(v) { try { this.anim?.lookAt?.(v); } catch (e) { this.oops(e); } }
  update(dt) { try { this.anim?.update?.(dt); } catch (e) { this.oops(e); } }
  bone(name) { try { return this.anim?.bone?.(name) || null; } catch (e) { return null; } }
  /** Hostile eyes: a cold shine that you see from far in the dark. k 0..1. */
  eyes(k) {
    if (Math.abs(k - (this.shine || 0)) < 0.015 && (k || !this.shine)) return; this.shine = k; if (!k && !this.glint) return; if (!this.glint && !this.pending && this.root) this.glint = glint(this); const q = this.glint; if (!q) return;
    if (q.dots) { q.dots.visible = k > 0.01; const c = q.dots.geometry.attributes.color, f = k * k; for (let i = 0; i < c.count; i++) c.setXYZ(i, q.color.r * f, q.color.g * f, q.color.b * f); c.needsUpdate = true; } for (const m of q.mats) { m[0].emissive.copy(m[1]); m[0].emissive.r += q.color.r * k * 0.5; m[0].emissive.g += q.color.g * k * 0.5; m[0].emissive.b += q.color.b * k * 0.5; }
  }
  shadows(on) { if (this.shadow === on || !this.meshes) return; this.shadow = on; for (const m of this.meshes) m.castShadow = on && !m.material.transparent; } // ribbons of light and veils throw no hard shadow
  oops(e) { if ((this.fails = (this.fails || 0) + 1) < 2) console.error('animation ' + this.c.id + ': ' + (e?.stack || e)); }
  drop() { if (this.glint) { this.glint.dots?.geometry.dispose(); this.glint = null; } if (!this.root) return; this.root.removeFromParent(); this.anim?.dispose?.(); release(this.model); this.root = this.anim = this.model = null; }
  dispose() { this.dead = true; this.ticket++; this.drop(); }
}

/** A swimmer in its swimming posture: how high its trunk lies above its own zero, and how far skin hangs below and stands above the trunk (in units of the model). Measured once for each model. */
const SWIM = new Map(), sp = new THREE.Vector3();
function swimFit(info, root, anim, bx) {
  const key = info.key || '', R = anim?.rig; if (!R || !info.meshes || !anim.bones) return { core: 0, low: Math.max(0, -bx.min.y), high: bx.max.y }; if (SWIM.has(key)) return SWIM.get(key); let lo = 1e9, hi = -1e9, core = 0;
  try {
    anim.setLocomotion({ speed: 0, turn: 0, mode: 'water', climb: 0, air: false }); anim.first = true; anim.update(1 / 30); const b = anim.floats ? anim.bones[R.core] : null; let n = 0; for (let i = 0; i < 48; i++) { anim.nextHabit = anim.time + 9; anim.update(1 / 20); if (i < 24 || i % 3) continue; root.updateWorldMatrix(true, false); root.updateMatrixWorld(true); /* skins need the second one */ if (b) core += root.worldToLocal(b.getWorldPosition(sp)).y; n++; } core /= n; /* the middle of its slow bobbing */
    for (const m of info.meshes) { if (m.userData.eye || m.material.transparent || !m.isSkinnedMesh) continue; const P = m.geometry.attributes.position, step = Math.max(1, Math.floor(P.count / 900)); for (let i = 0; i < P.count; i += step) { m.applyBoneTransform(i, sp.fromBufferAttribute(P, i)); const y = root.worldToLocal(sp.applyMatrix4(m.matrixWorld)).y; if (y < lo) lo = y; if (y > hi) hi = y; } }
    anim.first = true;
  } catch (e) { console.warn('swim fit ' + key + ': ' + (e?.message || e)); }
  const q = lo < hi && Number.isFinite(core + lo + hi) ? { core, low: Math.max(0, core - lo), high: Math.max(0, hi - core) } : { core: 0, low: 0, high: bx.max.y }; SWIM.set(key, q); return q;
}

/** How wide the body is without its wings, fins and manes: the trunk, or the feet where they stand wider (crabs, spiders). */
function trunk(info, bx) { const w = bx.max.x - bx.min.x, R = info.rig; if (!(R?.half > 0)) return Math.min(w, (bx.max.z - bx.min.z) * 0.5); let feet = 0; for (const l of R.legs || []) if (l.F) feet = Math.max(feet, Math.abs(l.F.x)); return Math.min(w, Math.max(2.5 * R.half, feet * 1.7, (bx.max.z - bx.min.z) * 0.15)); }

// ---- eyes in the dark: two soft points in front of the eyes, on the head bone ----
const EYES = new Map(); let dotMat = null;
function eyeSpots(info, root) { // where the eyes are, measured once per model on the posed body, in the space of the head bone
  let q = EYES.get(info.key); if (q) return q; const m = info.meshes?.find((o) => o.userData.eye); if (!m?.isSkinnedMesh) return null; root.updateWorldMatrix(true, true); const n = m.geometry.attributes.position.count, bone = m.skeleton.bones[m.geometry.attributes.skinIndex.getX(0)]; if (!bone) return null; const L = [], step = Math.max(1, Math.floor(n / 160)), mid = new THREE.Vector3(), up = new THREE.Vector3(), side = new THREE.Vector3(1, 0, 0).transformDirection(root.matrixWorld), fwd = new THREE.Vector3(0, 0, 1).transformDirection(root.matrixWorld);
  for (let i = 0; i < n; i += step) { const p = m.getVertexPosition(i, new THREE.Vector3()).applyMatrix4(m.matrixWorld); L.push(p); mid.add(p); } mid.divideScalar(L.length); const at = [new THREE.Vector3(), new THREE.Vector3()], k = [0, 0]; for (const p of L) { const s = up.subVectors(p, mid).dot(side) < 0 ? 0 : 1; at[s].add(p); k[s]++; }
  let r = 0; for (const s of [0, 1]) if (k[s]) at[s].divideScalar(k[s]); for (const p of L) { const s = up.subVectors(p, mid).dot(side) < 0 ? 0 : 1; r += p.distanceTo(at[s]); } r /= L.length; q = { name: bone.name, at: [] }; for (const s of [0, 1]) if (k[s]) { const c = at[s]; c.addScaledVector(side, (s ? 1 : -1) * r * 0.9).addScaledVector(fwd, r * 0.7); q.at.push(bone.worldToLocal(c)); } EYES.set(info.key, q); return q;
}
function glint(v) {
  const info = v.info, cl = v.c.game.data.classes[v.c.cls] || {}, color = new THREE.Color(cl.color2 || '#ffe9a0').lerp(new THREE.Color(cl.color || '#ffcc66'), 0.45), mats = [], q = info.bones && info.key ? eyeSpots(info, v.root) : null; for (const m of new Set((info.meshes || []).filter((o) => o.userData.eye).map((o) => o.material))) if (m.emissive) mats.push([m, m.emissive.clone()]); let dots = null, bone = null; if (q) v.root.traverse((o) => { if (o.isBone && o.name === q.name) bone ||= o; });
  if (bone) { if (!dotMat) { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'), g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.22, 'rgba(255,255,255,.75)'); g.addColorStop(0.5, 'rgba(255,255,255,.16)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 32, 32); dotMat = new THREE.PointsMaterial({ map: new THREE.CanvasTexture(c), size: 0.2, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexColors: true, fog: false }); dotMat.onBeforeCompile = (h) => { h.vertexShader = h.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n gl_Position = projectionMatrix * (mvPosition + vec4(0., 0., min(.16, -mvPosition.z * .1), 0.));'); }; } // a little towards you, so that fur and lids do not swallow it
    const g = new THREE.BufferGeometry().setFromPoints(q.at); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(q.at.length * 3), 3)); dots = new THREE.Points(g, dotMat); dots.frustumCulled = false; dots.renderOrder = 3; bone.add(dots); } return { dots, mats, color };
}
function release(m) { if (m.dispose) return m.dispose(); if (m.info?.dispose) return m.info.dispose(); m.root?.traverse((o) => { if (o.isSkinnedMesh) o.skeleton?.dispose(); }); }

// ---- stand-in shapes: a body, a head, legs, wings or fins in the colours of the class, all sharing geometry ----
const G = {}, M = new Map(), geo = (k, f) => (G[k] ||= f()), ball = () => geo('ball', () => new THREE.SphereGeometry(1, 14, 10)), rod = () => geo('rod', () => new THREE.CapsuleGeometry(1, 1.4, 3, 8).translate(0, -1.2, 0)), cone = () => geo('cone', () => new THREE.ConeGeometry(1, 2, 8).translate(0, 1, 0)), fan = () => geo('fan', () => { const g = new THREE.SphereGeometry(1, 12, 8); g.scale(1, 0.05, 0.42).translate(1, 0, 0); return g; });
const mat = (hex, dark = 1) => { const k = hex + dark; if (!M.has(k)) { const col = new THREE.Color(hex).multiplyScalar(dark); M.set(k, new THREE.MeshStandardMaterial({ color: col, roughness: 0.75 })); } return M.get(k); };
function stand(c) {
  const n = c.nature, P = n.P, cl = c.game.data.classes[c.cls] || { color: '#c96', color2: '#fff' }, A = mat(cl.color, 0.72), B = mat(cl.color2, 0.9), D = mat(cl.color, 0.3), root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  const add = (g, m, x, y, z, sx, sy, sz, p = body) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.scale.set(sx, sy ?? sx, sz ?? sx); p.add(o); return o; }, legs = [], wings = [], up = P.legs === 2 || n.plan === 'biped', sea = P.sea, low = P.flat || n.plan === 'lizard' || n.plan === 'turtle', H = low ? 0.42 : up ? 0.62 : 0.6, L = sea ? 0.85 : up ? 0.3 : 0.55;
  body.position.y = sea ? 0.35 : H; add(ball(), A, 0, 0, 0, 0.24, up ? 0.34 : 0.25, L); add(ball(), B, 0, -0.05, 0.02, 0.2, up ? 0.3 : 0.22, L * 0.92);
  const head = new THREE.Group(); head.position.set(0, sea ? 0.03 : up ? 0.4 : 0.2, sea ? L * 0.9 : up ? 0.12 : L * 0.95); body.add(head); add(ball(), A, 0, 0, 0.05, 0.17, 0.16, 0.2, head); for (const s of [-1, 1]) { add(ball(), D, s * 0.1, 0.05, 0.17, 0.035, 0.045, 0.03, head); add(cone(), D, s * 0.09, 0.1, 0, 0.04, 0.09, 0.04, head); }
  const tail = new THREE.Group(); tail.position.set(0, 0, -L * 0.9); body.add(tail); add(cone(), A, 0, 0, 0, 0.1, 0.22, 0.1, tail).rotation.x = -Math.PI / 2;
  if (!sea && !['snake', 'spirit', 'float', 'airfish'].includes(n.plan)) for (const [x, z] of up ? [[-0.13, 0], [0.13, 0]] : n.plan === 'crawler' || n.plan === 'crab' || n.plan === 'insect' ? [[-0.2, 0.3], [0.2, 0.3], [-0.24, 0], [0.24, 0], [-0.2, -0.3], [0.2, -0.3]] : [[-0.15, 0.36], [0.15, 0.36], [-0.15, -0.36], [0.15, -0.36]]) { const g = new THREE.Group(); g.position.set(x, 0, z); body.add(g); add(rod(), D, 0, 0, 0, 0.055, H / 2.7, 0.055, g); g.userData.f = Math.sign(x) * Math.sign(z || 1); legs.push(g); }
  if (P.alt || sea) for (const s of [-1, 1]) { const g = new THREE.Group(); g.position.set(s * 0.15, 0.08, 0.1); g.scale.set(s, 1, 1); body.add(g); add(fan(), B, 0, 0, 0, sea && n.plan !== 'ray' ? 0.25 : 0.55, 1, 0.7, g); g.userData.s = s; wings.push(g); }
  return { root, info: { placeholder: true }, anim: new Puppet(body, head, tail, legs, wings, P, H), dispose() {} };
}
class Puppet { // a few swinging parts, only for the stand-ins
  constructor(b, h, t, l, w, P, H) { Object.assign(this, { b, h, t, l, w, P, H, k: 0, time: Math.random() * 9, name: 'idle', left: 0, base: b.position.y, m: { speed: 0, mode: 'ground' } }); }
  play(n, o) { this.name = n; this.left = LOOPS.has(n) || o?.loop ? Infinity : LENGTH[n] || 0.8; if (n === 'idle') this.left = 0; return LENGTH[n] || 0.8; }
  setLocomotion(m) { this.m = m; } lookAt(v) { this.look = v; } bone() { return this.h; }
  update(dt) {
    this.time += dt; this.left -= dt; if (this.left <= 0) this.name = 'idle'; const s = this.m.speed || 0, air = this.m.mode === 'air' || this.m.mode === 'water', n = this.name, T = this.time; this.k += dt * (air ? 5 : Math.min(16, 3 + s * 1.7) * (s > 0.1 ? 1 : 0)); const sw = Math.min(0.75, s * 0.2);
    for (const g of this.l) g.rotation.x = air ? 0.9 : Math.sin(this.k + (g.userData.f > 0 ? 0 : Math.PI)) * sw; for (const g of this.w) g.rotation.z = (air ? Math.sin(this.k * (this.P.hover ? 3 : 1)) * (n === 'glide' ? 0.08 : 0.55) : 1.1) * g.userData.s;
    const down = n === 'sleep' || n === 'faint' ? 0.22 : this.base; this.b.position.y += (down + (n === 'happy' ? Math.abs(Math.sin(T * 9)) * 0.12 : 0) + (s > 0.1 && !air ? Math.abs(Math.sin(this.k)) * 0.03 : 0) - this.b.position.y) * Math.min(1, dt * 7);
    this.b.rotation.z = n === 'faint' ? 1.4 : 0; this.b.rotation.x += ((n === 'roar' ? -0.35 : n === 'charge' || n === 'slam' ? 0.3 : 0) - this.b.rotation.x) * Math.min(1, dt * 8); this.h.rotation.x += ((n === 'eat' ? 0.9 + Math.sin(T * 6) * 0.15 : n === 'sleep' ? 0.6 : n === 'roar' ? -0.5 : Math.sin(T * 1.3) * 0.06) - this.h.rotation.x) * Math.min(1, dt * 6); this.t.rotation.y = Math.sin(T * 2 + this.k) * 0.4;
  }
}
