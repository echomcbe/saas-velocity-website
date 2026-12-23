// First Coats: the colours the first creatures wore, before the world was painted. About one wild creature in a hundred and fifty still has one.
// Every class has its own first colours. Win such a creature and its ring remembers: whenever it comes out, it wears them.
//   coats.of(ring | creature | uid)  coats.colors(id) -> [css x4]   coats.book {id: {seen, owned}}   coats.dress(creature)   coats.name(id)   coats.toggle(uid) wear the everyday colours instead
import * as THREE from 'three';
import { clamp } from '../util.js';

const V = THREE.Vector3, p = new V(), q = new V(), ONE = 150;
/** [shadow, body, light, the bright parts], how much of the everyday colours stays, name. */
const COAT = {
  fire: ['#1d2a5c', '#3f78d8', '#c9ecff', '#7ff0ff', .16, 'Blue Flame'], water: ['#53264a', '#e0798c', '#ffe9dc', '#ffc36b', .14, 'Coral Dawn'], ice: ['#1f4a52', '#74d3bd', '#f2fff6', '#ff9fcb', .16, 'Northern Light'], earth: ['#574a3e', '#d3c6b2', '#fffaf0', '#e2a72e', .16, 'White Marble'],
  leaf: ['#4a2018', '#c4602c', '#ffd98a', '#d93b2c', .14, 'Last Week of Autumn'], magic: ['#0f3440', '#2a9a94', '#e2fff0', '#ffcb52', .14, 'Old Star Map'], sky: ['#5b2f63', '#ee8f6c', '#fff0d0', '#ff5f8c', .16, 'Evening Wind'], electric: ['#2a2150', '#7258cc', '#e8deff', '#54efff', .16, 'Violet Storm'],
  fairy: ['#1a2650', '#5570bb', '#e9f1ff', '#ffd3ef', .16, 'Midnight Garden'], poison: ['#35504c', '#a9d0bd', '#fbfff0', '#ff6f43', .16, 'Sweet Milk'], dark: ['#4b4b60', '#bdbdd2', '#ffffff', '#e4485c', .12, 'White Night'], light: ['#1a1622', '#51445c', '#ecdcb4', '#ffb429', .14, 'Gold on Black'],
};
const GLSL = 'uniform vec3 xcA,xcB,xcC,xcD; uniform vec2 xcK;';
const PAINT = `{ vec3 o=diffuseColor.rgb; float l=clamp(sqrt(dot(o,vec3(.3,.59,.11)))*1.12,0.,1.), hi=max(o.r,max(o.g,o.b)), lo=min(o.r,min(o.g,o.b)), sa=(hi-lo)/(hi+.03); vec3 g=l<.5?mix(xcA*.55,xcB,smoothstep(0.,.5,l)):mix(xcB,xcC,smoothstep(.45,1.,l)); float br=smoothstep(.55,.95,sa)*smoothstep(.12,.4,hi); g=mix(g,xcD*(.35+.95*l),br*.72); g*=.82+.36*l; diffuseColor.rgb=mix(o,mix(g,o,xcK.y),xcK.x); }`;
export class Coats {
  constructor(g, x) { this.g = g; this.x = x; this.book = {}; this.rings = {}; this.off = {}; this.live = new Set(); this.count = 0; this.t = 0; this.told = false; }
  init() {
    const g = this.g, C = g.creatures; if (C?.spawn) { const old = C.spawn.bind(C); C.spawn = async (id, o = {}) => { const c = await old(id, o); if (c) try { this.born(c, o); } catch (e) { console.error('coats: ' + (e?.stack || e)); } return c; }; }
    g.bus.on('win', (e) => { const c = e?.creature; if (!c?.coat || c.uid) return; const r = e.uid || g.rings?.owned?.find((r) => r.id === c.id)?.uid; if (r) this.keep(r, c.id); });
  }
  pack() { return { book: this.book, rings: this.rings, off: this.off, n: this.count, told: this.told }; }
  unpack(s) { this.book = s.book || {}; this.rings = s.rings || {}; this.off = s.off || {}; this.count = s.n || 0; this.told = !!s.told; }
  of(x) { if (!x) return false; if (typeof x === 'string') return !!this.rings[x]; if (x.coat !== undefined) return !!x.coat; return !!this.rings[x.uid]; }
  name(id) { return COAT[this.g.data.byId?.[id]?.cls]?.[5] || 'First Coat'; }
  colors(id) { return (COAT[this.g.data.byId?.[id]?.cls] || COAT.fire).slice(0, 4); }
  keep(uid, id) { this.rings[uid] = 1; (this.book[id] ||= {}).owned = 1; this.book[id].seen = 1; this.g.bus.emit('coat:own', { id, uid }); setTimeout(() => this.g.ui?.toast?.(`${this.name(id)}: this ring remembers the first colours`, { icon: 'ring', id, kind: 'great' }), 4200); const c = this.g.rings?.companion; if (c?.uid === uid) this.dress(c); }
  /** Everyday colours or first colours, for a ring that has both. Returns what it wears now. */
  toggle(uid) { if (!this.rings[uid]) return false; if (this.off[uid]) delete this.off[uid]; else this.off[uid] = 1; for (const c of [this.g.rings?.companion, this.g.player?.body]) if (c?.uid === uid) this.off[uid] ? this.bare(c) : this.dress(c); return !this.off[uid]; }
  born(c, o) {
    if (c.uid || o.uid) { if (this.rings[c.uid || o.uid] && !this.off[c.uid || o.uid]) this.dress(c); return; } if (o.coat === false || (!o.coat && (o.team === 'player' || o.wild === false))) return; const d = c.data; if (!o.coat && (c.boss || o.boss || c.rare || !d || d.legendary || d.bonus || !this.g.ready)) return; this.count++;
    if (!o.coat && !(Math.random() < 1 / ONE || this.count > 420)) return; this.count = 0; this.dress(c); }
  /** Puts the first colours on a creature. */
  dress(c) { const P = COAT[c.cls || c.data?.cls]; if (!P) return; c.coat = true; if (!this.live.has(c)) this.live.add(c); this.paint(c, P); }
  bare(c) { c.coat = false; if (c.coatU) c.coatU.xcK.value.x = 0; }
  paint(c, P = COAT[c.cls || c.data?.cls]) {
    const I = c.view?.info; if (!I?.materials || c.coatOn === I) { if (c.coatU) c.coatU.xcK.value.x = 1; return; } c.coatOn = I; const U = (c.coatU ||= { xcA: { value: new THREE.Color(P[0]) }, xcB: { value: new THREE.Color(P[1]) }, xcC: { value: new THREE.Color(P[2]) }, xcD: { value: new THREE.Color(P[3]) }, xcK: { value: new THREE.Vector2(1, P[4]) } }); U.xcK.value.x = 1;
    for (const m of I.materials) { if (m.userData.eye || m.userData.coat) continue; m.userData.coat = true; const was = m.onBeforeCompile, key = m.customProgramCacheKey?.bind(m); m.onBeforeCompile = (s, r) => { was?.call(m, s, r); Object.assign(s.uniforms, U); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + GLSL).replace('#include <color_fragment>', '#include <color_fragment>\n' + PAINT); }; m.customProgramCacheKey = () => 'coat' + (key ? key() : ''); m.needsUpdate = true; }
  }
  update(dt) {
    const g = this.g, me = g.player?.pos; for (const c of this.live) {
      if (c.gone || c.disposed || !c.root) { this.live.delete(c); continue; } if (!c.coat) continue; if (c.view?.info && c.view.info !== c.coatOn) this.paint(c); if (!me || c.root.visible === false) continue; const d = c.pos.distanceTo(me); if (d > 70) continue;
      c.coatT = (c.coatT ?? .6) - dt; if (c.coatT < 0) { c.coatT = d < 30 ? 1.1 + Math.random() * 1.2 : 2.6; const h = c.height || 1.5; p.set(c.pos.x + (Math.random() - .5) * (c.radius || .6) * 2, c.pos.y + h * (.3 + Math.random() * .8), c.pos.z + (Math.random() - .5) * (c.radius || .6) * 2); this.glint(p, COAT[c.cls || c.data.cls]?.[3]); }
      if (!c.uid && !c.coatSeen && c.wild !== false && d < 26 && g.player.canMove !== false) { q.copy(c.pos).sub(g.camera.position).normalize(); if (g.camera.getWorldDirection(p).dot(q) > .72) this.meet(c); }
    }
    for (let i = this.gl?.length - 1 || -1; i >= 0; i--) { const s = this.gl[i]; if (s.t <= 0) continue; s.t -= dt; const u = clamp(1 - s.t / .75), k = Math.sin(u * Math.PI); s.m.visible = s.t > 0; s.m.scale.setScalar(.62 * k); s.m.material.rotation = u * 1.3 + i; }
  }
  /** A four-pointed star of light that opens and closes. */
  glint(at, color) { if (!this.gl) { const c = document.createElement('canvas'); c.width = c.height = 96; const x = c.getContext('2d'); x.translate(48, 48); const G = x.createRadialGradient(0, 0, 0, 0, 0, 46); G.addColorStop(0, 'rgba(255,255,255,1)'); G.addColorStop(.18, 'rgba(255,255,255,.8)'); G.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = G; x.beginPath(); for (let i = 0; i < 8; i++) { const an = i * Math.PI / 4, r = i % 2 ? 7 : 46; x.lineTo(Math.cos(an) * r, Math.sin(an) * r); } x.fill(); x.globalAlpha = .5; x.beginPath(); x.arc(0, 0, 14, 0, 7); x.fill(); const map = new THREE.CanvasTexture(c); this.gl = [...Array(8)].map(() => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); m.visible = false; m.renderOrder = 8; this.g.scene.add(m); return { m, t: 0 }; }); }
    const s = this.gl.find((s) => s.t <= 0); if (!s) return; s.t = .75; s.m.position.copy(at); s.m.material.color.set(color || '#fff2c8').multiplyScalar(1.7); }
  /** It has seen you, you have seen it. */
  meet(c) {
    const g = this.g; c.coatSeen = true; const B = (this.book[c.id] ||= {}), first = !B.seen; B.seen = 1; for (let i = 0; i < 6; i++) { p.set(c.pos.x + (Math.random() - .5) * 1.6 * (c.radius || .7), c.pos.y + (c.height || 1.5) * (.35 + Math.random() * .8), c.pos.z + (Math.random() - .5) * 1.6 * (c.radius || .7)); const at = p.clone(); setTimeout(() => this.glint(at, COAT[c.cls || c.data.cls]?.[3]), i * 110); }
    g.audio?.play?.('rare', { pos: c.pos, gain: .9 }); c.lookAt?.(g.player); if (c.wild) c.play?.('happy'); g.ui?.toast?.(`${c.name || c.data.name} in ${this.name(c.id)}`, { icon: 'star', id: c.id, cls: c.cls, kind: 'great', time: 5 }); if (first && !this.told) { this.told = true; setTimeout(() => g.ui?.lore?.('Before the world was painted, the first creatures wore other colours. Very few still do. Win one, and its ring remembers.', 'First Coat'), 1800); } g.bus.emit('coat:seen', { id: c.id, creature: c, first });
  }
}
