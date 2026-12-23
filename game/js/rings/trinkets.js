// Trinkets: small things that hang from a ring and from the creature that lives in it, and bend how it plays. The list with every effect is data/trinkets.json, the shapes are in designs/charms.js.
//   rings.charms  have(id) free(id) canCraft(id) craft(id) icon(id) attach(uid,id,slot) detach(uid,slot) mods(uid) -> list for js/combat/mods.js   life(uid) -> small helps outside fights
//   Every trinket and every material is a normal item in the story's bag, so quests, chests and shops give them like anything else. Class materials (m_fire ...) fall from wild creatures of that class.
import * as THREE from 'three';
import { buildCharm, charmIcon, warmRing } from './ringmodel.js';
import { Jewel, S, materials, lerp, clamp, TAU } from './designs/kit.js';
import { rope } from './designs/parts.js';
import { M } from './designs/kit.js';

const NONE = Object.freeze([]), RANK = { common: 0, fine: 1, rare: 2, legendary: 3 }, LIFE = ['jump', 'glide', 'swim', 'hunger', 'rest', 'bond', 'mend'];
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), _a = V(), _b = V(), _c = V(), _q = new THREE.Quaternion(), _r = new THREE.Quaternion(), DOWN = V(0, -1, 0);


export class Trinkets {
  constructor(g, rings) { this.g = g; this.rings = rings; this.stock = {}; this.byId = {}; this.list = []; this.cache = new Map(); this.bodies = new Map(); this.fits = new Map(); this.counted = new WeakSet(); this.care = new Map(); this.drop = 0; }
  async init() {
    const g = this.g; let D = g.data.trinkets; if (!D) { try { D = await (await fetch(new URL('../../data/trinkets.json', import.meta.url))).json(); g.data.trinkets = D; } catch (e) { D = { trinkets: [], materials: {} }; } } this.list = Array.isArray(D) ? D : D.trinkets || []; this.mats = D.materials || {}; this.list.forEach((t) => (this.byId[t.id] = t));
    // everything here is also a thing in the bag
    const I = (g.data.items ||= {}); for (const [id, m] of Object.entries(this.mats)) I[id] ||= { ...m }; for (const t of this.list) { const old = I[t.id] || {}; I[t.id] = { ...old, name: t.name, kind: 'trinket', one: true, text: t.tale || old.text, rarity: t.rarity, trinket: t.id, cls: t.cls }; }
    const on = (n, f) => g.bus.on(n, f); on('ring:mods', () => this.cache.clear()); on('ring:equip', () => this.cache.clear()); on('win', (e) => this.spoils(e?.creature, e?.boss)); on('faint', (e) => { if (e?.match || !e?.actor?.wild) return; this.spoils(e.actor, e.actor.boss); }); on('ring:stage', () => this.cache.clear());
    // three that nobody gives you by the book
    on('quest:done', (e) => { if (e?.id === 'l_smith') this.gift('t_odd_washer'); }); on('page', (e) => { if (e?.of && e.n >= e.of) this.gift('t_left_sock'); });
    this.timer = setInterval(() => { try { this.tick(); } catch (e) { if (!this.warned) { this.warned = 1; console.error('trinkets: ' + (e?.stack || e)); } } }, 380);
  }
  dispose() { clearInterval(this.timer); for (const b of this.bodies.values()) this.undress(b); this.bodies.clear(); }

  // ---------- owning ----------
  get bag() { const s = this.g.story; return typeof s?.count === 'function' && typeof s?.give === 'function' && s.bag ? s : this; }
  count(id) { return this.stock[id] || 0; } give(id, n = 1) { this.stock[id] = (this.stock[id] || 0) + n; this.g.bus.emit('item', { id, n }); } take(id, n = 1) { if ((this.stock[id] || 0) < n) return false; this.stock[id] -= n; return true; }
  have(id) { return this.bag.count(id); }
  gift(id, line) { const t = this.byId[id]; if (!t || this.have(id)) return false; this.bag.give(id, 1); this.g.ui?.toast?.(line || `${t.name}: a trinket for one of your rings.`, { icon: 'trinket', kind: 'good' }); return true; }
  /** Winnie cannot sleep when it thunders, and she knows what helps. */
  winnie() { const w = this.g.world, p = this.g.player?.pos, n = p && w?.night > 0.6 && /rain|storm|thunder/.test(String(w.weather)) && !this.have('t_ear_plugs') && this.g.people?.get?.('winnie'); if (n?.pos && Math.hypot(n.pos.x - p.x, n.pos.z - p.z) < 5) this.gift('t_ear_plugs', 'Winnie puts two bits of candle wax into your hand. "For the thunder, dear."'); }
  hung(id) { let n = 0; for (const r of this.rings.owned) for (const t of r.trinkets || []) if ((t?.id || t) === id) n++; return n; }
  free(id) { return Math.max(0, this.have(id) - this.hung(id)); }
  canCraft(id) { const t = this.byId[id]; return !!t?.make && !this.have(id) && Object.entries(t.make).every(([k, n]) => this.bag.count(k) >= n); }
  craft(id) { const t = this.byId[id]; if (!this.canCraft(id)) return false; for (const [k, n] of Object.entries(t.make)) this.bag.take(k, n); this.bag.give(id, 1); this.g.bus.emit('craft', { id, kind: 'trinket' }); return true; }
  icon(id, o) { return this.byId[id] ? charmIcon(this.byId[id], { size: 96, game: this.g, ...o }) : null; }
  model(id, o = {}) { return buildCharm(this.byId[id] || id, { ...o, game: this.g }); }
  pack() { return { v: 1, stock: this.stock, drop: this.drop }; }
  unpack(s) { this.stock = s?.stock || {}; this.drop = s?.drop || 0; this.cache.clear(); }

  // ---------- hanging them on ----------
  attach(uid, id, slot) {
    const r = this.rings.get(uid), t = this.byId[id]; if (!r || !t) return false; const n = this.rings.slots(r), L = (r.trinkets ||= []); while (L.length < 3) L.push(null); if (L.some((q) => (q?.id || q) === id)) return 'It hangs on this ring already'; if (!this.free(id)) return this.have(id) ? 'It hangs on another ring' : 'You do not have this one yet';
    let s = slot ?? L.findIndex((q, i) => i < n && !q); if (s < 0) s = n - 1; if (s >= n) return `This place opens at stage ${s + 1}`; if (L[s]) this.detach(uid, s); L[s] = id; this.cache.clear(); this.g.bus.emit('ring:trinket', { uid, id, slot: s, on: true }); return true;
  }
  detach(uid, slot) { const r = this.rings.get(uid), id = r?.trinkets?.[slot]; if (!id) return false; r.trinkets[slot] = null; this.cache.clear(); this.g.bus.emit('ring:trinket', { uid, id: id.id || id, slot, on: false }); return id; }

  // ---------- what they do ----------
  worn(r) { const n = this.rings.slots(r), out = []; (r?.trinkets || []).forEach((q, i) => { const t = q && i < n && this.byId[q.id || q]; if (t) out.push(t); }); return out; }
  /** The list that combat reads. 'hour' means light by day and dark by night; 'classes' counts how many different classes stand together in the three equipped rings. */
  mods(uid) {
    const r = this.rings.get(uid); if (!r?.trinkets?.length) return NONE; const h = this.g.world?.hour ?? 12, night = h < 6 || h > 19.5, key = uid + (night ? 'n' : 'd') + this.rings.equipped.join(); let L = this.cache.get(key); if (L) return L; L = [];
    for (const t of this.worn(r)) for (const m of t.mods || []) { if (m.cls === 'hour') L.push({ ...m, cls: night ? 'dark' : 'light', from: t.id }); else if (m.per === 'classes') { const c = new Set(); for (const u of this.rings.equipped) { const q = this.rings.get(u); if (q) c.add(this.rings.data(q).cls); } L.push({ ...m, k: m.k * Math.max(1, c.size), from: t.id }); } else L.push({ ...m, from: t.id }); }
    this.cache.set(key, L); return L;
  }
  life(uid) { const r = this.rings.get(uid), o = {}; if (r) for (const t of this.worn(r)) if (t.life) for (const k of LIFE) if (t.life[k]) o[k] = (o[k] || 0) + t.life[k]; return o; }

  /** Class materials: one now and then from a wild creature, a handful from a guardian. */
  spoils(c, boss) {
    if (!c || this.counted.has(c)) return; this.counted.add(c); if (c.match || c.noPrize || c.team === 'player') return; const id = 'm_' + (c.data?.cls || c.cls); if (!this.mats[id]) return; let n = 0; if (boss || c.boss) n = 4; else { this.drop += 0.55 + Math.min(0.25, (c.level || 1) * 0.004); if (this.drop >= 1 || Math.random() < 0.3) { n = 1 + (Math.random() < 0.12 ? 1 : 0); this.drop = Math.max(0, this.drop - 1); } } if (n) this.bag.give(id, n);
  }

  // ---------- the small helps outside fights, and dressing the bodies in the world ----------
  tick() {
    const g = this.g, R = this.rings, now = g.time || 0, dt = clamp(now - (this.last ?? now), 0, 2); this.last = now;
    for (const r of R.owned) { if (!r.trinkets?.some?.(Boolean)) { if (this.care.has(r.uid)) this.care.delete(r.uid); continue; } const L = this.life(r.uid), was = this.care.get(r.uid);
      if (was && dt > 0) { const dh = r.hunger - was.h, dr = was.r - r.rest, db = r.bond - was.b; if (L.hunger && dh > 0 && dh < 3) r.hunger -= dh * Math.min(0.7, L.hunger); if (L.rest && dr > 0 && dr < 3) r.rest += dr * Math.min(0.7, L.rest); if (L.bond && db > 0 && db < 12) r.bond = clamp(r.bond + db * L.bond, 0, 100); if (L.mend && !g.combat?.active && !R.bodyOf(r)) this.mend(L.mend * dt * 0.0022); }
      this.care.set(r.uid, { h: r.hunger, r: r.rest, b: r.bond }); }
    this.warm(); if (this.byId.t_ear_plugs) this.winnie(); const seen = this.seen ||= new Set(); seen.clear(); for (const r of R.owned) { const c = R.bodyOf(r); if (c && c.view) { seen.add(c); this.dress(c, r.trinkets, r); } }
    for (const c of g.creatures?.list || []) { if (c.data?.variant) R.smithy?.paint(c); if (c.trinkets && !seen.has(c) && c.view && c.alive !== false) { seen.add(c); this.dress(c, c.trinkets, null); } } for (const [c, b] of this.bodies) if (!seen.has(c)) { this.undress(b); this.bodies.delete(c); }
  }
  /** The three rings at your belt are cut before you need them: one at a time, in a quiet moment. */
  warm() { const g = this.g, R = this.rings; if (this.warming || g.combat?.active || g.paused) return; for (const u of R.equipped || NONE) { const r = u && R.get?.(u), d = r && g.data.byId[r.id]; if (!d) continue; const k = r.id + '|' + (r.stage || 1); if (this.warmed === undefined) this.warmed = new Set(); if (this.warmed.has(k)) continue; this.warmed.add(k); this.warming = true; const go = () => { this.warming = false; try { warmRing(d, r.stage || 1); } catch (e) { /* it is built when it is thrown */ } }; if (globalThis.requestIdleCallback) requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 200); return; } }
  mend(k) { let low = null; for (const r of this.rings.owned) if (r.hp > 0 && r.hp < 1 && !this.rings.bodyOf(r) && (!low || r.hp < low.hp)) low = r; if (low) low.hp = Math.min(1, low.hp + k); }
  dress(c, list, r) {
    const root = c.view.root, info = c.view.info, sig = (list || NONE).map((q) => q?.id || q || '').join('|'); let b = this.bodies.get(c); if (!b) this.bodies.set(c, (b = { c, root: null, sig: '', parts: [], pw: null }));
    if (r) { const p = c.powers, key = sig; if (p && (b.pw !== p || b.pk !== key)) { if (b.pw === p && b.was) Object.assign(p, b.was); b.pw = p; b.pk = key; const L = this.life(r.uid); b.was = { jump: p.jump, swim: p.swim, glide: p.glide }; if (L.jump) p.jump *= 1 + L.jump; if (L.swim) p.swim *= 1 + L.swim; if (L.glide && p.glide) p.glide *= 1 - Math.min(0.5, L.glide * 0.6); } }
    if (!root || !info?.rig?.pts || (b.root === root && b.sig === sig)) return; this.undress(b); b.root = root; b.sig = sig; if (!sig.replace(/\|/g, '')) return; const n = r ? this.rings.slots(r) : 3, count = {}; (list || NONE).forEach((q, i) => { const t = q && i < n && this.byId[q.id || q]; if (!t) return; try { const p = this.hangOn(c, info, t, count); if (p) b.parts.push(p); } catch (e) { if (!this.warned) { this.warned = 1; console.error('trinket on ' + c.id + ': ' + (e?.stack || e)); } } });
  }
  undress(b) { for (const p of b.parts) p.off(); b.parts.length = 0; b.root = null; b.sig = ''; }

  /** Finds the neck, ankle, tail or ear of any animal from its skin and lays a cord round it that fits. */
  fit(rig, key, anchor) {
    const k = key + '|' + anchor; if (this.fits.has(k)) return this.fits.get(k); const p = rig.p, H = Math.max(rig.H, rig.length * 0.6), seg = (a, b, t, ok) => ({ bone: a, A: p[a], B: p[b], t, ok }), core = (i) => rig.role[i] === 'core'; let s = null; const last = rig.snake.at(-1), sn = rig.snake.length > 6 ? (rig.head >= 0 && (rig.parent[rig.head] === last || (rig.parent[rig.head] !== rig.snake[0] && p[last].distanceTo(p[rig.head]) < p[rig.snake[0]].distanceTo(p[rig.head]))) ? [...rig.snake].reverse() : rig.snake) : NONE; // a snake from its head to its tail
    if (anchor === 'horn' && rig.head >= 0) {
      const ear = rig.ears?.find((e) => e.side >= 0) || rig.ears?.[0]; let at = null, bone = rig.head; if (ear && ear.tip) { bone = ear.b[0]; at = p[bone].clone().lerp(ear.tip, 0.5); let d = 1e9, q = null; for (const b of ear.b) for (const i of rig.of[b]) { _a.set(rig.pts[i * 3], rig.pts[i * 3 + 1], rig.pts[i * 3 + 2]); const e = _a.distanceToSquared(at) - _a.x * Math.sign(at.x) * H * 0.02; if (e < d) { d = e; q = _a.clone(); } } if (q) at = q; }
      else { let best = -1e9; for (const i of rig.of[rig.head]) { const x = rig.pts[i * 3], y = rig.pts[i * 3 + 1] - p[rig.head].y, z = rig.pts[i * 3 + 2] - p[rig.head].z, v = x + Math.min(y, H * 0.1) * 0.35 - Math.abs(z) * 0.3; if (v > best) { best = v; at = V(x, rig.pts[i * 3 + 1], rig.pts[i * 3 + 2]); } } }
      if (at) { const f = { bone, ear: true, at: at.sub(p[bone]), H, r: H * 0.09 }; this.fits.set(k, f); return f; }
    }
    if (anchor === 'ankle') { const L = [...(rig.legs.length ? rig.legs : rig.arms.length ? rig.arms : rig.flippers)].sort((a, b) => p[b.b[0]].z - p[a.b[0]].z || b.side - a.side)[0]; if (L) { const n = L.b.length, a = L.b[Math.max(0, n - 2)], set = new Set(L.b); s = n > 1 ? seg(a, L.b[n - 1], 0.55, (i) => set.has(i)) : { bone: a, A: p[a], B: L.tip, t: 0.5, ok: (i) => set.has(i) }; } }
    if (anchor === 'tail') { const T = rig.tail.length > 1 ? rig.tail : sn.length ? sn.slice(-4) : rig.fish.length > 2 ? rig.fish.slice(-2) : null; if (T) { const i = Math.min(T.length - 2, Math.floor(T.length * 0.3)), set = new Set(T); s = seg(T[i], T[i + 1], 0.5, (q) => set.has(q)); } }
    if (!s && anchor !== 'neck') { this.fits.set(k, null); return null; }
    const neck = !s, T0 = []; if (s) T0.push(s); else {
      const h = rig.head >= 0 ? rig.head : rig.core, a = rig.parent[h] >= 0 ? rig.parent[h] : h, b = rig.parent[a], q = b >= 0 ? rig.parent[b] : -1; const add = (x, y, t, L) => { const set = new Set(L), k = seg(x, y, t, (i) => core(i) && set.has(i)); if (x === y) k.B = p[x].clone().add(V(0, H * 0.2, 0)); T0.push(k); };
      if (sn.length) for (let i = Math.max(1, Math.round(sn.length * 0.11)), e = Math.min(sn.length - 3, Math.max(i + 1, Math.round(sn.length * 0.22))); i <= e; i++) add(sn[i + 1], sn[i], 0.5, [sn[i - 1], sn[i], sn[i + 1], sn[i + 2]]); // below the hood
      else if (rig.plan !== 'bug') { add(a, h, 0.45, [a, b]); if (rig.parent[a] >= 0 && p[a].distanceTo(p[b]) > H * 0.05) add(b, a, 0.7, [a, b, q]); } add(a, h, 0.6, [a, h, b]);
    }
    let best = null, u, len, e1, e2; const N = 18; for (const s1 of T0) { if (best && s1 === T0[T0.length - 1] && T0.length > 1) break; s = s1; const got = this.measure(rig, s, H, N, neck); if (got && (!best || got.cost < best.cost * (sn.length ? 1 : 0.8))) { best = got; } }
    if (!best) { this.fits.set(k, null); return null; } ({ s, u, len, e1, e2 } = best); const cap = best.mid * 1.75; for (let i = 0; i < N; i++) if (!best.r[i]) { let a = i, b = i; while (!best.r[(a + N) % N]) a--; while (!best.r[b % N]) b++; best.r[i] = -lerp(Math.abs(best.r[(a + N) % N]), Math.abs(best.r[b % N]), (i - a) / (b - a)); } const rr = best.r.map((v) => Math.min(cap, Math.abs(v))), sm = rr.map((v, i) => Math.max(v * 0.9, (rr[(i + N - 1) % N] + v * 2 + rr[(i + 1) % N]) / 4) * 1.02);
    const want = V(0, -0.8, anchor === 'neck' ? 0.6 : anchor === 'tail' ? -0.1 : 0.4), wx = want.dot(e1), wy = want.dot(e2), aim = Math.round(((Math.atan2(wy, wx) + TAU) % TAU) / TAU * N) % N, off = s.A.clone().addScaledVector(u, best.t0 * len).sub(p[s.bone]), pts = sm.map((v, i) => { const a = (i + 0.5) / N * TAU; return off.clone().addScaledVector(e1, Math.cos(a) * v).addScaledVector(e2, Math.sin(a) * v); });
    const f = { bone: s.bone, pts, off, u, aim, H, r: best.mid }; this.fits.set(k, f); return f;
  }
  /** One slice through the body near a place on a bone: how far the skin is in 18 directions. The thinnest slice near the wished one holds a cord best. */
  measure(rig, s, H, N, neck) {
    const u = s.B.clone().sub(s.A), len = Math.max(1e-4, u.length()); u.normalize(); if (!isFinite(u.x) || len < 1e-3) u.set(0, 1, 0); const e1 = V().crossVectors(u, Math.abs(u.y) < 0.9 ? V(0, 1, 0) : V(0, 0, 1)).normalize(), e2 = V().crossVectors(u, e1); let best = null;
    const take = (t0, w) => { const bins = Array.from({ length: N }, () => []); let n = 0; for (let i = 0; i < rig.np; i++) { if (!s.ok(rig.pj[i * 4])) continue; _a.set(rig.pts[i * 3], rig.pts[i * 3 + 1], rig.pts[i * 3 + 2]).sub(s.A); const d = _a.dot(u); if (Math.abs(d - t0 * len) > w) continue; const x = _a.dot(e1), y = _a.dot(e2); bins[Math.floor(((Math.atan2(y, x) + TAU) % TAU) / TAU * N) % N].push(Math.hypot(x, y)); n++; } return { bins, n, t0 }; };
    for (const dt of neck ? [0, -0.2, 0.15, -0.4] : [0, -0.2, 0.2, -0.4]) for (const w of [0.03, 0.06, 0.12]) { const q = take(s.t + dt, w * H); if (q.n < 24 || q.bins.filter((b) => b.length).length < N * 0.6) continue; q.r = q.bins.map((b) => (b.length ? b.sort((a, c) => a - c)[Math.floor(b.length * 0.8)] : 0)); const f = q.r.filter(Boolean).sort((a, c) => a - c); q.mid = f[Math.floor(f.length / 2)]; q.cost = q.mid * (1 + Math.abs(dt) * 0.8) * (f[f.length - 1] / q.mid > 2.4 ? 1.6 : 1); if (!best || q.cost < best.cost) best = q; break; }
    return best && Object.assign(best, { s, u, len, e1, e2 });
  }
  /** the place it wishes for, or the next best one this body has */
  place(rig, key, anchor) { for (const a of { tail: ['tail', 'ankle', 'neck'], ankle: ['ankle', 'tail', 'neck'], horn: ['horn', 'neck'], neck: ['neck', 'horn'] }[anchor] || ['neck']) { const f = this.fit(rig, key, a); if (f) { f.where = a; return f; } } return null; }
  hangOn(c, info, t, count) {
    const rig = info.rig, f = this.place(rig, info.key, t.anchor); if (!f) return null; const nth = (count[f.where] = (count[f.where] || 0) + 1) - 1; const bone = c.view.bone(rig.names[f.bone]) || c.view.root.getObjectByName(rig.names[f.bone]); if (!bone) return null; const rank = RANK[t.rarity] ?? 0, g = this.g, k = this.model(t.id, { cull: false, shadow: false }), H = f.H;
    const size = clamp(f.ear ? H * 0.15 : Math.min(H * 0.2, f.r * 1.5), H * 0.085, H * 0.22) / 0.5, pivot = new THREE.Group(); k.scale.setScalar(size); pivot.add(k); let cord = null, out = V(0, 0, 1);
    if (f.ear) { pivot.position.copy(f.at); out.set(Math.sign(f.at.x) || 1, 0, 0); } else {
      const n = f.pts.length, lift = nth * f.r * 0.3, i0 = (f.aim + (nth === 1 ? 2 : nth === 2 ? n - 2 : 0)) % n, w = clamp(f.r * 0.07, H * 0.006, H * 0.018), col = g.data.classes?.[t.cls]?.color || '#a5583a', C = new THREE.CatmullRomCurve3(f.pts.map((q) => q.clone().addScaledVector(f.u, lift).sub(f.off).multiplyScalar(1 + (w * 0.8) / f.r).add(f.off)), true), path = (x) => { C.getPoint(((x % 1) + 1) % 1, _b); return [_b.x, _b.y, _b.z]; }, j = new Jewel({ stage: 3, detail: 0.7, seed: 3 });
      if (rank >= 2) rope(j, path, { strands: 2, turns: 26, R: w * 0.55, r: w * 0.62, closed: true, n: 150, k: 5, s: rank === 3 ? S.gold : S.silver }); else j.tube(path, { closed: true, r: w, flat: rank ? 1 : 0.6, n: 60, k: 6, s: rank ? S.silk : S.wood, v: 0, c: rank ? col : '#7a4a30' });
      const p0 = path((i0 + 0.0) / n); j.in(M().t(...p0), () => j.ball(w * 1.7, { s: [S.copper, S.silver, S.gold, S.gold][rank], n: 5, k: 8 })); const e = j.finish(); cord = new THREE.Mesh(e.solid, materials(g.renderer).solid); cord.frustumCulled = false; cord.castShadow = false; cord.receiveShadow = false; bone.add(cord); pivot.position.set(...p0); out.copy(pivot.position).sub(f.off).normalize(); pivot.position.addScaledVector(out, w);
    }
    // it hangs from its hoop: straight down, a little away from the fur, swinging when the body moves
    const yaw = new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), V(out.x, 0, out.z).lengthSq() > 0.02 ? V(out.x, 0, out.z).normalize() : V(0, 0, 1)), sw = { v: V(), d: V(0, -1, 0), p: V(), t: 0, on: false }; pivot.quaternion.copy(yaw); bone.add(pivot); const face = k.children[0];
    const old = face.onBeforeRender; face.onBeforeRender = (...a) => {
      old?.apply(face, a); const now = g.time || 0, dt = Math.min(0.05, now - sw.t); if (dt <= 0) return; sw.t = now; pivot.getWorldPosition(_a); if (!sw.on) { sw.on = true; sw.p.copy(_a); } _b.copy(_a).sub(sw.p); sw.p.copy(_a); bone.getWorldQuaternion(_q); bone.getWorldScale(_c); const L = Math.max(0.05, 0.5 * size * _c.y), still = g.settings?.v?.reducedMotion ? 0.2 : 1;
      _c.copy(out).applyQuaternion(_q); sw.v.addScaledVector(_b, -still * 1.1 / L); _b.copy(DOWN).addScaledVector(_c, 0.22).sub(sw.d); sw.v.addScaledVector(_b, 70 * dt).multiplyScalar(Math.exp(-5 * dt)); if (sw.v.lengthSq() > 64) sw.v.setLength(8); sw.d.addScaledVector(sw.v, dt).normalize(); const deep = sw.d.dot(_c); if (deep < 0.03) sw.d.addScaledVector(_c, 0.03 - deep).normalize();
      _b.copy(sw.d).applyQuaternion(_q.invert()); _r.setFromUnitVectors(DOWN, _b); pivot.quaternion.copy(_r).multiply(yaw);
    };
    return { off: () => { face.onBeforeRender = old; k.userData.release(); pivot.removeFromParent(); if (cord) { cord.removeFromParent(); cord.geometry.dispose(); } } };
  }
}

