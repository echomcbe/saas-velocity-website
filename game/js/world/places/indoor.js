// The insides of the houses. Watches the doors near you: they swing open when you come close and fall shut behind you. Builds a room in the worker when you are near its door,
// shows it only through the open door or when you are in it, and tells the world what is solid in there.
//   places.indoor.cur        the room you are in, or null        {place, i, owner, name, x, y, z, yaw, spots, dark}         bus: 'indoors' {room} when you go in, {room: null} when you leave
//   indoor.free(o, d, max)   how far the camera can go back in here          indoor.hold(place, i, seconds)   opens a door for somebody else
//   indoor.at(x, y, z)       the house this point lies in, or null           indoor.list(place)               all houses of a place, with their door and floor in world coordinates
import * as THREE from 'three';
import { meshOf, GEO } from './view.js';
import { Solids } from './solids.js';
import { ceilAt } from './kit/rooms.js';
import { Household } from './household.js';
import { Street } from './street.js';

const T = .34, L = new THREE.Vector3(), M1 = new THREE.Matrix4(), M2 = new THREE.Matrix4(), S = new THREE.Vector3();
const hypot = Math.hypot, clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
const WARM = [255, 255, 255], COOL = [196, 222, 255];
export class Indoor {
  constructor(P) { this.P = P; this.g = P.g; this.homes = new Map(); this.near = []; this.cur = null; this.act = null; this.pick = 0; this.sunT = 0; this.queue = 0; this.rainOff = false; }
  init() {
    const M = this.P.M, U = (this.U = M.U); this.mats = { solid: M.room, leaf: M.roomLeaf, glow: M.roomGlow, water: M.water, depth: M.depth }; const n = 60, g = (this.beam = new THREE.BufferGeometry()); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 12), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(n * 16), 4, true)); g.setAttribute('aCol', new THREE.BufferAttribute(new Uint8Array(n * 16).fill(255), 4, true)); g.setAttribute('aMat', new THREE.BufferAttribute(new Uint8Array(n * 16), 4)); const uv = new Float32Array(n * 8), ix = []; for (let i = 0; i < n; i++) { uv.set([0, 0, 1, 0, 1, 1, 0, 1], i * 8); ix.push(i * 4, i * 4 + 1, i * 4 + 2, i * 4, i * 4 + 2, i * 4 + 3); } g.setAttribute('aUv', new THREE.BufferAttribute(uv, 2)); g.setIndex(ix); g.setDrawRange(0, 0); this.cap = n;
    this.beams = new THREE.Mesh(g, M.roomGlow); this.beams.frustumCulled = false; this.beams.renderOrder = 21; this.beams.visible = false; this.beams.matrixAutoUpdate = false; this.P.root.add(this.beams); this.warm = [M.room, M.roomLeaf, M.door].map((m) => { const q = new THREE.Mesh(g, m); q.visible = false; q.frustumCulled = false; this.P.root.add(q); return q; }); void U; this.home = new Household(this); this.home.init(); this.street = new Street(this);
  }
  // ---------- houses come and go with their place
  attach(s, r) {
    if (!r.rooms?.length && !r.doors) return; const p = s.p, H = { s, rooms: [], mesh: null }; if (r.doors) { const m = new THREE.Mesh(GEO(r.doors), this.P.M.door); m.castShadow = m.receiveShadow = true; m.matrixAutoUpdate = false; m.position.set(p.x, p.y, p.z); m.updateMatrix(); m.updateMatrixWorld(true); this.P.root.add(m); H.mesh = m; H.I = r.doors.I; }
    for (const R of r.rooms) { const q = { place: p.id, i: R.i, R, x: p.x + R.x, y: p.y + R.y, z: p.z + R.z, yaw: R.yaw, c: Math.cos(R.yaw), s: Math.sin(R.yaw), k: R.open ? 1 : 0, goal: 0, holdT: 0, state: '', block: null, leaves: [], H }; for (const i of R.lv) { const f = r.leaves[i]; if (f && H.mesh) q.leaves.push(this.leaf(H, f)); } H.rooms.push(q); }
    if (s.solid) for (const b of s.solid.blocks) if (b[8] !== undefined) { const q = H.rooms.find((o) => o.i === b[8]); if (q) { q.block = b; b.off = q.R.open; } }
    this.homes.set(p.id, H);
  }
  leaf(H, f) { const set = new Set(); for (let i = f.i0; i < f.i1; i++) set.add(H.I[i]); const v = [...set].sort((a, b) => a - b), A = H.mesh.geometry.attributes, P = new Float32Array(v.length * 3), N = new Float32Array(v.length * 3); v.forEach((n, i) => { for (let k = 0; k < 3; k++) { P[i * 3 + k] = A.position.array[n * 3 + k]; N[i * 3 + k] = A.normal.array[n * 4 + k]; } }); return { x: f.x, z: f.z, hand: f.hand, v, P, N }; }
  detach(s) { const H = this.homes.get(s.p.id); if (!H) return; this.homes.delete(s.p.id); for (const q of H.rooms) { if (this.cur === q) this.leave(); if (this.act === q) this.act = null; this.unload(q); } if (H.mesh) { H.mesh.geometry.dispose(); H.mesh.removeFromParent(); } this.near.length = 0; }
  list(id) { return this.homes.get(id)?.rooms || []; }
  at(x, y, z) { for (const H of this.homes.values()) if (hypot(x - H.s.p.x, z - H.s.p.z) < H.s.p.r + 20) for (const q of H.rooms) { if (Math.abs(x - q.x) > 24 || Math.abs(z - q.z) > 24) continue; const l = this.local(q, x, y, z); if (l.y > -1 && l.y < (q === this.cur ? q.R.top : Math.min(q.R.top, q.R.wall + .8)) && this.within(q.R.poly, l.x, l.z, .15)) return q; } return null; }
  local(q, x, y, z, out = L) { const dx = x - q.x, dz = z - q.z; return out.set(dx * q.c - dz * q.s, y - q.y, dx * q.s + dz * q.c); }
  world(q, x, y, z, out) { return out.set(q.x + x * q.c + z * q.s, q.y + y, q.z - x * q.s + z * q.c); }
  /** Is a point inside a wall ring by at least g metres? */
  within(P, x, z, g) { for (let i = 0, n = P.length; i < n; i++) { const a = P[i], b = P[(i + 1) % n], ex = b[0] - a[0], ez = b[1] - a[1], l = hypot(ex, ez); if (l > .01 && ((x - a[0]) * ez - (z - a[1]) * ex) / l < g) return false; } return true; }
  // ---------- one room
  load(q) {
    if (q.state) return q.wait; q.state = 'asked'; return (q.wait = this.P.job({ room: q.R }).then((r) => { if (q.state !== 'asked') return; if (!r) { q.state = 'broken'; return; } const G = new THREE.Group(); G.position.set(q.x, q.y, q.z); G.rotation.y = q.yaw; G.updateMatrix(); G.matrixAutoUpdate = false; G.visible = false; G.updateMatrixWorld(true); for (const c of r.chunks) { const m = meshOf(c, this.mats); m.castShadow = m.receiveShadow = false; m.frustumCulled = false; G.add(m); } q.eye = r.eye; q.movers = r.movers.map((d) => { const o = new THREE.Group(), n = new THREE.Group(); o.position.set(...d.pos); o.rotation.y = d.yaw; o.scale.setScalar(d.scale || 1); o.add(n); for (const c of d.parts) { const m = meshOf(c, this.mats); m.castShadow = m.receiveShadow = false; m.matrixAutoUpdate = false; n.add(m); } G.add(o); return { ...d, parts: null, inner: n, t: d.id * 1.7, ax: new THREE.Vector3(...(d.axis || [0, 1, 0])).normalize() }; }); G.updateMatrixWorld(true); this.P.root.add(G); q.root = G; q.solid = new Solids(r, { x: 0, y: 0, z: 0 }); q.win = r.win; q.look = r.look; q.lamps = r.lamps.map((l) => { this.world(q, l[0], l[1], l[2], S); return [S.x, S.y, S.z, ...l.slice(3)]; }); q.spots = r.spots.map((o) => { this.world(q, o.x, o.y, o.z, S); const r = { ...o, x: S.x, y: S.y, z: S.z, yaw: (o.yaw || 0) + q.yaw }; if (o.lie) r.lie = this.world(q, ...o.lie, S).toArray(); return r; }); q.tris = r.tris; q.state = 'on'; }));
  }
  unload(q) { if (q.root) { q.root.traverse((o) => o.geometry?.dispose()); q.root.removeFromParent(); } q.root = q.solid = q.win = q.lamps = q.spots = q.movers = q.wait = null; q.state = ''; }
  hold(place, i, sec = 2) { const q = this.homes.get(place)?.rooms[i]; if (q) q.holdT = Math.max(q.holdT, sec); return q; }
  /** Rooms this point needs at once: after a jump into a house. */
  async ready(pos) { const q = this.at(pos.x, pos.y + .5, pos.z); if (q) { await this.load(q); if (q.state === 'on') this.enter(q); } else if (this.cur) this.leave(); }
  // ---------- what is solid. The player in a room is held by the room alone; everybody else by the walls of the house.
  mine(pos) { const p = this.g.player; if (!p) return false; if (pos === p.pos || pos === p.body?.pos) return true; const c = this.g.rings?.companion, q = this.cur; if (!q || !c || pos !== c.pos) return false; const l = this.local(q, pos.x, pos.y, pos.z); return l.z < .3 && l.z > -20 && this.within(q.R.in, l.x, l.z, -.5) || Math.abs(l.x) < q.R.dw / 2 && Math.abs(l.z) < .4; }
  push(pos, r, h) {
    const q = this.cur; if (!q || !q.solid || (this.home.sat && pos === this.g.player.pos)) return false; const l = this.local(q, pos.x, pos.y, pos.z), R = q.R, x0 = l.x, z0 = l.z, g = R.dw / 2; if (l.z > -T - r && Math.abs(l.x) < g + .02) { const m = Math.max(.05, g - r * .9); l.x = clamp(l.x, -m, m); }
    else { q.solid.push(l, r, h); const P = R.in; for (let k = 0; k < 2; k++) for (let i = 0, n = P.length; i < n; i++) { const a = P[i], b = P[(i + 1) % n], ex = b[0] - a[0], ez = b[1] - a[1], e = hypot(ex, ez); if (e < .01) continue; const d = ((l.x - a[0]) * ez - (l.z - a[1]) * ex) / e; if (d < r) { if (!i && Math.abs(l.x) < g - r * .5) continue; l.x += ez / e * (r - d); l.z -= ex / e * (r - d); } } }
    if (Math.abs(l.x - x0) + Math.abs(l.z - z0) < 1e-6) return false; const y = pos.y; this.world(q, l.x, 0, l.z, S); pos.x = S.x; pos.z = S.z; pos.y = y; return true;
  }
  /** Inside this room only its own floor and furniture count. */
  covers(x, top, z) { const q = this.cur; if (!q || !q.solid || Math.abs(x - q.x) > 24 || Math.abs(z - q.z) > 24) return false; const l = this.local(q, x, top, z); return l.y > -.05 && l.y < q.R.top + 1 && this.within(q.R.in, l.x, l.z, -.02); }
  floorAt(x, top, z) { const q = this.cur || this.act; if (!q || !q.solid) return -Infinity; const sat = this.home.sat; if (sat && Math.abs(x - sat.x) + Math.abs(z - sat.z) < .02) return sat.y; const l = this.local(q, x, top, z); if (l.y < -.05 || !this.within(q.R.in, l.x, l.z, -.02) && !(l.z > -T - .1 && l.z < .05 && Math.abs(l.x) < q.R.dw / 2)) return -Infinity; return q.y + Math.max(0, q.solid.floorAt(l.x, l.y, l.z)); }
  /** How far a camera can go from o along d: walls, ceiling, tall furniture, and out through the open door. */
  free(o, d, max) {
    const q = this.cur, R = q.R, st = .1; let last = 0; for (let t = 0; t <= max + st; t += st) { const k = Math.min(t, max), l = this.local(q, o.x + d.x * k, o.y + d.y * k, o.z + d.z * k); let ok; if (l.z > -T - .16) ok = Math.abs(l.x) < R.dw / 2 - .13 && l.y < R.dh - .14 - (R.ar ? R.ar * (Math.abs(l.x) / R.dw * 2) ** 2 : 0) && q.k > .5 && l.y > .2; else ok = l.y > .22 && l.y < ceilAt(R, l.x, l.z) - (R.ceil === 'flat' ? .16 : .3) && this.within(R.in, l.x, l.z, .17) && !(k > .35 && q.solid.inside(l.x, l.y, l.z, .1)); if (!ok) return Math.max(.2, last); last = k; } return max;
  }
  // ---------- going in and out
  enter(q) { if (this.cur === q) return; this.cur = q; this.act = q; this.off?.(); const w = this.g.world; this.off = w.addSolid?.({ x: q.x, z: q.z, r: 30, floorAt: (x, top, z) => this.floorAt(x, top, z), push: (pos, r, h) => (this.mine(pos) ? this.push(pos, r, h) : false), inside: () => false }); this.g.bus?.emit('indoors', { room: q }); }
  leave() { if (!this.cur) return; this.cur = null; this.off?.(); this.off = null; this.g.bus?.emit('indoors', { room: null }); }
  small() { const p = this.g.player, b = p?.body; return !(p?.mode === 'creature' && b && ((b.radius || .5) > .62 || (b.height || 1) > 2.3)); }
  update(dt) {
    const g = this.g, p = g.player, pos = p?.pos; if (!pos || !this.U) return;
    if ((this.pick -= dt) <= 0) { this.pick = .2; this.scan(pos); }
    // the door you walk towards
    let best = null, bd = 1e9; for (const q of this.near) { const l = this.local(q, pos.x, pos.y, pos.z), w = q.R.dw / 2; q.goal = 0; q.holdT -= dt; if (q.state === 'on' && Math.abs(l.y) < 2.2 && Math.abs(l.x) < w + 1.1 && l.z < 2.5 && l.z > -2.5 && this.small()) { const d = hypot(l.x, l.z + .2), vx = p.vel?.x || 0, vz = p.vel?.z || 0, to = -((vx * q.c - vz * q.s) * l.x + (vx * q.s + vz * q.c) * l.z) / (d + .01); if (d < 1.75 || (to > .4 && d < 2.6) || (q.goal0 && d < 2.6)) if (d < bd) { bd = d; best = q; } } }
    if (best) best.goal = 1; for (const q of this.near) { if (q.holdT > 0 && q.state === 'on') q.goal = 1; q.goal0 = q.goal; if (q.R.open) q.goal = 1; const k0 = q.k; if (q.goal > q.k) { if (!k0) this.say('door', q, 1); q.k = Math.min(1, q.k + dt * 2.4); } else if (q.goal < q.k) { q.k = Math.max(0, q.k - dt * (best && best !== q ? 5 : 1.7)); if (!q.k) this.say('door', q, .8); } if (q.k !== k0) this.swing(q); if (q.block) q.block.off = q.goal > 0 || q.k > .6; }
    // inside or outside
    const c = this.cur; if (c) { const l = this.local(c, pos.x, pos.y, pos.z); if (l.z > -.06 || l.y < -3 || l.y > c.R.top + 2 || !this.within(c.R.in, l.x, l.z, -2)) this.leave(); else { if (!this.small()) this.out(c); const top = ceilAt(c.R, l.x, l.z) - 1.78; if (l.y > top && top > 0) { pos.y = c.y + top; if (p.vel?.y > 0) p.vel.y = 0; } } }
    if (!this.cur) for (const q of this.near) { if (q.k < .3 || !q.solid) continue; const l = this.local(q, pos.x, pos.y, pos.z); if (l.z < -.16 && l.z > -3 && Math.abs(l.y) < 1.4 && this.within(q.R.in, l.x, l.z, -T)) { this.enter(q); break; } }
    const a = this.cur || (best?.root ? best : null) || this.near.reduce((m, q) => (q.k > 0 && q.root && (!m || q.k > m.k) ? q : m), null); if (a !== this.act) { if (this.act?.root) this.act.root.visible = false; this.act = a; this.sunT = 0; } this.show(a, dt); this.home.update(dt); this.street.update(dt);
  }
  scan(pos) {
    const L0 = []; for (const H of this.homes.values()) { if (hypot(pos.x - H.s.p.x, pos.z - H.s.p.z) > H.s.p.r + 40) continue; for (const q of H.rooms) { const d = hypot(pos.x - q.x, pos.z - q.z) + Math.abs(pos.y - q.y) * .5; q.d = d; if (d < 30 || q === this.cur) L0.push(q); else if (q.state) this.unload(q); } } L0.sort((a, b) => a.d - b.d); this.near = L0; let on = 0; for (const q of L0) { if (q === this.cur || (q.d < 15 && on < 3)) { on++; if (!q.state) { this.load(q); return; } } else if (q.state === 'on' && q.d > 20 && !q.k) this.unload(q); }
  }
  swing(q) { if (!q.leaves.length) return; const e = q.k * q.k * (3 - 2 * q.k), A = q.H.mesh.geometry.attributes, X = A.position, Nn = A.normal; for (const f of q.leaves) { const a = f.hand * e * 1.95, c = Math.cos(a), s = Math.sin(a), v = f.v; for (let i = 0; i < v.length; i++) { const n = v[i], x = f.P[i * 3] - f.x, z = f.P[i * 3 + 2] - f.z, u = f.N[i * 3], w = f.N[i * 3 + 2]; X.array[n * 3] = f.x + x * c + z * s; X.array[n * 3 + 2] = f.z - x * s + z * c; Nn.array[n * 4] = u * c + w * s; Nn.array[n * 4 + 2] = -u * s + w * c; } const n0 = v[0], n1 = v[v.length - 1]; X.addUpdateRange(n0 * 3, (n1 - n0 + 1) * 3); Nn.addUpdateRange(n0 * 4, (n1 - n0 + 1) * 4); } X.needsUpdate = Nn.needsUpdate = true; }
  say(n, q, k) { this.g.audio?.play?.(n, { pos: S.set(q.x, q.y + 1, q.z).clone(), gain: .5 * k, rate: k }); }
  /** A beast too big for a house finds itself in front of the door. */
  out(q) { const p = this.g.player; this.world(q, 0, 0, 3.2, S); p.pos.set(S.x, this.g.world.groundAt(S.x, S.y + 1, S.z), S.z); if (p.body) p.body.pos.copy(p.pos); this.leave(); this.g.ui?.toast?.('That was too narrow. You are outside again.'); }
  show(q, dt) {
    const U = this.U, d = U.uRd.value, cam = this.g.camera.position, f = this.g.world.fall?.group; let inside = false; if (!q?.root) { d.z = 0; this.beams.visible = false; if (this.rainOff && f) { f.visible = true; this.rainOff = false; } return; }
    const R = q.R, V = R.vol, l = this.local(q, cam.x, cam.y, cam.z); inside = q === this.cur ? l.z < .02 : l.z < -.1 && this.within(R.in, l.x, l.z, 0) && l.y < R.top; q.root.visible = inside || l.z > 0; M1.makeRotationY(-q.yaw); U.uRm.value.copy(M1).multiply(M2.makeTranslation(-q.x, -q.y, -q.z)); d.set(R.dw / 2, R.dh, inside ? 2 : 1, R.ar); U.uRb.value.set(V.cx, V.cz, V.hx + .03, V.hz + .03); const W = this.P.world, nt = U.uPNight.value; U.uRc.value.set(V.r + .001, -.03, R.top + .4, W.expBase ? (1.22 + .63 * nt) * (1 + (W.wx?.dark || 0) * .45) / W.expBase : 1); if (q.eye) U.uRc.value.w *= q.eye[0] + (q.eye[1] - q.eye[0]) * nt; this.camIn = inside; /* the last number takes back what the eye does outside (shade of mountains, caves): a room is always equally bright */
    if (f && inside !== this.rainOff) { f.visible = !inside; this.rainOff = inside; }
    this.beams.visible = true; if ((this.sunT -= dt) <= 0) { this.sunT = .5; this.sun(q); } const still = !!this.g.settings?.v?.reducedMotion; for (const m of q.movers) { m.t += dt * (still ? .3 : 1); const a = m.amp ?? .2, s = m.speed ?? 1, n = m.inner; if (m.type === 'spin') n.quaternion.setFromAxisAngle(m.ax, m.t * s); else if (m.type === 'swing') n.quaternion.setFromAxisAngle(m.ax, Math.sin(m.t * s) * a); else { n.position.y = Math.sin(m.t * s) * a; } n.parent.updateMatrixWorld(true); }
  }
  /** Light through the windows. The side that faces the sun throws a sharp warm patch with the shadow of its bars and a shaft in the air; the other windows a soft cool one; at night the moon does it in blue. The sun never stands steeper than 40 degrees here: a patch right under the sill is a patch nobody sees. */
  sun(q) {
    const g = this.beam, A = g.attributes, P = A.position.array, Mt = A.aMat.array, C = A.aCol.array, U = this.U; S.copy(U.uPSun.value); const sx = S.x * q.c - S.z * q.s, sz = S.x * q.s + S.z * q.c, sy = S.y, sh = hypot(sx, sz) || 1e-3, night = U.uPNight.value; let n = 0;
    const put = (a, b, c, d, md, pw, z, col) => { if (n >= this.cap || pw < .02) return; P.set([...a, ...b, ...c, ...d], n * 12); for (let k = 0; k < 4; k++) { const i = n * 16 + k * 4; Mt[i] = md; Mt[i + 1] = 1; Mt[i + 2] = z; Mt[i + 3] = pw * 32; C[i] = col[0]; C[i + 1] = col[1]; C[i + 2] = col[2]; C[i + 3] = 255; } n++; };
    for (const w of q.win) {
      const ox = Math.sin(w.yaw), oz = Math.cos(w.yaw), f = (sx * ox + sz * oz) / sh, warm = sy > .04 && night < .5 && f > .17, ty = warm ? Math.min(.84, sy / sh) : .8, dx = warm ? sx / sh : ox, dz = warm ? sz / sh : oz, rx = oz, rz = -ox, hw = w.w / 2 * .94, y0 = w.y - w.h / 2, y1 = w.y + w.h / 2; let fy = .04;
      const at = (u, y) => { const t = (y - fy) / ty; return [w.x + rx * u - dx * t, fy, w.z + rz * u - dz * t]; }, up = (u) => { const m = at(u * hw, w.y), h = q.solid.floorAt(m[0], .8, m[2]); return h; }, h0 = up(0); if (h0 > .1 && Math.abs(up(-.8) - h0) < .03 && Math.abs(up(.8) - h0) < .03) fy = h0 + .03;
      if (y0 < fy + .1) continue; const c = at(hw, y1), far = hypot(c[0] - w.x, c[2] - w.z), pw = warm ? .74 * Math.min(1, (f - .17) * 3) * Math.min(1, sy * 6) : night > .5 ? .8 * night : .27 * (1 - night), col = warm ? WARM : night > .5 ? WARM : COOL; if (far > 9) continue;
      put(at(-hw, y0), at(hw, y0), c, at(-hw, y1), 8, pw, warm ? 0 : 1, col); const m = warm ? [-.36, -.12, .12, .36] : [-.25, .25]; for (const u of m) put([w.x + rx * u * w.w, y0, w.z + rz * u * w.w], [w.x + rx * u * w.w, y1, w.z + rz * u * w.w], at(u * w.w, y1), at(u * w.w, y0), 7, warm ? .5 * pw : .4 * pw, 0, col);
    }
    g.setDrawRange(0, n * 6); A.position.needsUpdate = A.aMat.needsUpdate = A.aCol.needsUpdate = true; this.beams.matrix.copy(q.root.matrix); this.beams.matrixWorld.copy(q.root.matrixWorld);
  }
  dispose() { this.street?.dispose(); this.home?.dispose(); for (const H of [...this.homes.values()]) this.detach(H.s); this.beam?.dispose(); this.beams?.removeFromParent(); this.off?.(); }
}
