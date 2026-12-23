// The twelve class finds in the world (data/growth.json): twelve in the homeland of a class, four beyond it. Some lie beside the path, some behind a waterfall, on a roof, on a tiny island or on the highest rock.
// Rings of that class grow with them (growth.js). A find comes back three days after you took it. Its place is a rule (ground.js), so it is the same place in every game and follows the land when that changes.
// From far away you see a slow pulse of light, stronger at dusk and at night; close by you hear it. A creature of its class that walks with you looks over at it.
//   scatter.list [{id, cls, item, x, y, z, style, home}]   scatter.back(id) days until it is there again (0 = there)   scatter.near(pos, r, cls)   events: find {id, cls, item, pos, first}
import * as THREE from 'three';
import { clamp, smooth } from '../util.js';
import { Finder, hash } from './ground.js';
import { Beacon } from './beacon.js';

export const BACK = 3; // days
// place, how it lies there (see ground.js), and metres from the place. The last four are beyond the homeland.
const WHERE = {
  fire: 'ashcamp flat 30, geysers flat 30, glasspoint flat 26, forge flat 46, crater lava, kilnwater shore 70, geyserpool shore 60, cinderhorn1 high 60, cinderhorn roof 40, glasspool islet, cinderhorn3 shore 70, cinderhorn flat 130 / hollowdeep cave 70, saltflat flat 60, icecave flat 44, scrapyard flat 46',
  water: 'turtlebeach shore 40, wreck shore 30, coral shore 70, coral3 bed 40, arena_water shore 60, turtlebeach bed 60, wreck bed 50, coral bed 90, coral1 bed 40, coral islet, wreck islet, coral roof 30 / longpier shore 50, lilypond shore 90, moorpool shore 90, stormbreak fall',
  ice: 'highpass flat 34, northcape flat 34, icecave flat 30, frostmantle1 flat 60, mirrorice flat 90, glasstarn shore 90, frostpool shore 80, highpass high 110, icecave high 90, frostmantle roof 36, frostmantle fall, northcape high 100 / hollowdeep cave 110, starisle isle 90, thunderlook high 60, arena_light high 60',
  earth: 'caravan flat 34, saltflat flat 34, redarch flat 36, sunscar3 flat 40, sunscar1 high 90, redarch high 80, arena_earth high 110, oasis shore 90, smalloasis shore 50, rosewater shore 150, sunscar roof 36, sunscar flat 140 / kingsroad flat 40, hollowdeep cave 90, longstone flat 40, geysers high 60',
  leaf: 'mosscamp flat 30, rootgate flat 28, fallengiant flat 32, great_oak flat 9, elderwood1 flat 60, arena_leaf flat 90, elderpool shore 80, elderwood3 high 60, elderwood roof 34, elderwood fall, fallengiant high 110, elderwood flat 140 / orchard flat 46, hillgarden flat 40, mossisle isle 70, stilts islet',
  magic: 'heartisle isle 150, heartisle isle 230, starisle isle 100, starisle isle 60, mossisle isle 60, mossisle isle 110, northisle isle 60, windisle isle 50, gateisle isle 60, farisle isle 30, eastisle isle 34, skyshards roof 30 / library flat 60, barrows flat 44, cogspire roof 60, hollowdeep cave 60',
  sky: 'thunderlook flat 30, fallscamp flat 32, saltstair flat 32, stormbreak1 high 60, stormbreak2 high 60, arena_sky high 90, thunderlook high 80, stormtarn shore 70, arena_sky flat 60, fallscamp fall, stormbreak roof 34, stormbreak flat 150 / windisle isle 70, highpass high 60, windmill flat 44, look_sunbench high 40',
  electric: 'scrapyard flat 44, pylons flat 32, eastpier shore 60, cogspire2 flat 60, reservoir shore 180, arena_electric flat 80, cogspire1 high 60, cogspire3 high 60, cogspire roof 60, cogspire roof 120, scrapyard high 80, cogspire flat 280 / thunderlook high 110, caravan flat 70, windmill high 60, northcape high 60',
  fairy: 'orchard flat 40, petalshrine flat 30, beehill flat 32, bloomvale1 flat 60, bloomvale3 flat 50, arena_fairy flat 80, lilypond shore 100, swanpond shore 80, lilypond islet, bloomvale2 high 60, bloomvale roof 34, bloomvale flat 140 / mosscamp flat 60, heartisle isle 110, hillgarden flat 60, herders flat 50',
  dark: 'barrows flat 40, lantern flat 32, westlight flat 30, duskmoor2 flat 60, blacktarn shore 170, moorpool shore 70, sleepwater shore 90, barrows high 100, duskmoor3 high 60, duskmoor roof 32, blacktarn islet, duskmoor flat 130 / candlemine cave 60, hollowdeep cave 130, fallengiant flat 60, library flat 70',
  light: 'windmill flat 36, herders flat 34, longstone flat 32, goldgrass3 flat 50, sunmere shore 100, sunmere islet, goldgrass1 high 60, goldgrass2 high 60, arena_light high 90, look_sunbench flat 30, goldgrass roof 34, goldgrass flat 150 / ringfoot flat 70, gateisle isle 80, redarch high 50, eastpier shore 90',
  poison: 'stilts shore 40, orchids shore 40, sunkboat shore 40, mirefen shore 130, arena_poison shore 70, mirefen3 flat 60, mirefen flat 110, orchids islet, stilts islet, mirefen2 islet, mirefen roof 30, orchids flat 60 / moorpool shore 90, fallengiant flat 46, kiln flat 44, glasspool shore 80',
};
const V = new THREE.Vector3(), SHOW = 105, HIDE = 125;
export class Scatter {
  constructor(g, rings) { this.g = g; this.R = rings; this.list = []; this.taken = {}; this.shown = new Map(); this.t = 0; this.met = {}; this.ask = null; }
  /** Works out all places when the game has started. It takes a few frames, nothing waits for it. */
  async begin() {
    const g = this.g, w = g.world; if (g.scene) this.light = new Beacon(g.scene); /* the relics share it (relics.js) */ if (!w?.land) return; this.F = new Finder(g); const nap = () => new Promise((r) => setTimeout(r, 0));
    for (const [cls, text] of Object.entries(WHERE)) {
      const item = this.R.growth?.byCls?.[cls]?.id || 'g_' + cls; text.split('/').forEach((part, far) => part.split(',').forEach((q, i) => {
        const [at, style, d] = q.trim().split(/\s+/), id = `${cls}${far ? 'x' : ''}${i}`; let p = null; for (let k = 0; k < 5 && !p; k++) { const s = this.F.place({ at, style, d: d ? +d : undefined }, `${id}:${k}`); if (s && !this.list.some((o) => Math.hypot(o.x - s.x, o.z - s.z) < 24 && Math.abs(o.y - s.y) < 40)) p = s; }
        if (p) this.list.push({ id, cls, item, home: !far, at, ...p }); else (this.lost ||= []).push(id + ' ' + q.trim());
      })); await nap(); if (this.gone) return;
    }
    if (g.scene) { this.off = g.player?.addInteract?.({ r: 2.3, high: 2.8, human: false, pos: () => this.ask && V.set(this.ask.x, this.ask.y, this.ask.z), when: () => !!this.ask, text: () => `Pick up the ${this.g.data.items?.[this.ask?.item]?.name || 'glowing thing'}`, fn: () => this.take(this.ask) }); }
    this.here = true;
  }
  get now() { const w = this.g.world; return (w?.day || 1) + (w?.hour || 0) / 24; }
  back(id) { const t = this.taken[id]; return t === undefined ? 0 : Math.max(0, t + BACK - this.now); }
  pack() { const o = {}; for (const [k, t] of Object.entries(this.taken)) if (t + BACK > this.now) o[k] = +t.toFixed(2); return { t: o, met: this.met }; }
  unpack(s) { this.taken = { ...(s?.t || {}) }; this.met = { ...(s?.met || {}) }; }
  near(pos, r = 60, cls = null) { let b = null, bd = r; for (const f of this.list) { if ((cls && f.cls !== cls) || this.back(f.id) > 0) continue; const d = Math.hypot(f.x - pos.x, f.z - pos.z); if (d < bd) { bd = d; b = f; } } return b; }
  show(f) {
    this.F.settle(f); const m = this.R.models?.buildFind?.(f.cls); if (!m) return; const s = 1.55, G = new THREE.Group(); m.scale.setScalar(s); m.position.y = 0.2 * s; G.add(m); G.position.set(f.x, f.y, f.z); G.rotation.y = f.yaw || 0; this.g.scene.add(G); const c = this.g.data.classes?.[f.cls]?.color || '#ffe0a0'; this.shown.set(f, { G, m, y: f.y, h: hash(f.id) % 7, b: this.light.add({ x: f.x, y: f.y + 0.3, z: f.z, color: c, size: 0.95, tall: 4.2 }), said: 0 });
  }
  hide(f) { const s = this.shown.get(f); if (!s) return; this.shown.delete(f); s.m.userData.release(); s.G.removeFromParent(); this.light.remove(s.b); }
  /** 0 by day, 1 in the night, soft between. */
  static night(h) { return Math.max(smooth(17.2, 20, h), 1 - smooth(4.6, 7, h)); }
  update(dt) {
    const g = this.g, p = g.player?.pos, w = g.world; if (!p || !this.light) return; const still = !!g.settings?.v?.reducedMotion, T = g.time || 0; this.light.update(T, Scatter.night(w.hour ?? 12), still); if (!this.here) return;
    if ((this.t -= dt) <= 0) {
      this.t = 0.3; let ask = null, bd = 2.6; for (const f of this.list) { const d = Math.hypot(f.x - p.x, f.z - p.z), up = Math.abs(f.y - p.y), on = this.shown.has(f); if (d > HIDE || (up > 160 && !f.isle)) { if (on) this.hide(f); continue; } if (this.taken[f.id] !== undefined && this.back(f.id) > 0) { if (on) this.hide(f); continue; } if (!on && d < SHOW && this.shown.size < 24) this.show(f); if (this.shown.has(f) && d < bd && Math.abs(f.y - p.y) < 2.8) { bd = d; ask = f; } } this.ask = ask; this.sniff(p);
    }
    for (const [f, s] of this.shown) { const k = Math.sin(T * 0.9 + s.h); s.G.position.y = s.y + (f.style === 'float' ? 0.05 * k : still ? 0.02 : 0.04 + 0.04 * k); if (!still) s.G.rotation.y += dt * 0.25; const d = Math.hypot(f.x - p.x, f.z - p.z); if (d < 17) { const u = this.light.pulse(s.b, T); if (u > 0.93 && !s.rang) { s.rang = 1; if (Math.abs(f.y - p.y) < 14) g.audio?.play?.('find_near', { pos: s.G.position, cls: f.cls, gain: 0.25 + 0.55 * (1 - d / 17) }); } else if (u < 0.3) s.rang = 0; } }
  }
  /** A friend of the same class notices it first. */
  sniff(p) {
    const g = this.g, c = this.R.companion, T = g.time || 0; if (this.look && T > this.look.till) { const k = this.look.c; if (k && !k.gone && k.lookTo === this.look.at) k.lookAt(null); this.look = null; } if (!c || this.look || T < (this.sniffed || 0) || c.alive === false || c.hold || g.combat?.inFight || !c.lookAt) return; const cls = c.data?.cls || c.cls, f = this.near(c.pos, 34, cls); if (!f || !this.shown.has(f)) return;
    const at = new THREE.Vector3(f.x, f.y + 0.4, f.z); c.lookAt(at); this.look = { c, at, till: T + 2.6 }; this.sniffed = T + 8 + Math.random() * 5; if (this.told !== f) { this.told = f; g.audio?.play?.('call', { pos: c.pos, id: c.id || c.data?.id, gain: 0.4 }); if (!this.met.nose) { this.met.nose = 1; g.ui?.toast?.(`${c.name || 'Your friend'} has noticed something. Look where it looks.`, { icon: 'ring' }); } }
  }
  take(f) {
    const g = this.g; if (!f || this.back(f.id) > 0) return; this.taken[f.id] = this.now; this.ask = null; V.set(f.x, f.y + 0.5, f.z); const pos = V.clone(), P = g.player; if (P.mode === 'human' && P.state === 'ground') P.act?.('pickup', { face: pos }); this.hide(f); g.fx?.burst?.(pos.clone(), { cls: f.cls, size: 0.9, power: 0.5, ground: false }); g.audio?.play?.('find_get', { pos, cls: f.cls }); g.story?.give?.(f.item, 1);
    const first = !this.met[f.cls]; this.met[f.cls] = (this.met[f.cls] || 0) + 1; g.bus.emit('find', { id: f.id, cls: f.cls, item: f.item, pos, first }); const it = g.data.items?.[f.item], G = this.R.growth, L = this.R.equipped.map((u) => this.R.get(u)).filter((r) => r && G?.room(r.uid, 'find') > 0 && this.R.data(r).cls === f.cls);
    if (first && it) g.ui?.toast?.(`${it.name}. ${it.text}`, { icon: 'c-' + f.cls, kind: 'good' }); if (L.length) g.ui?.toast?.(`${this.R.name(L[0])} would love to eat this. Feed it in the ring bag.`, { icon: 'ring' });
  }
  dispose() { this.gone = true; for (const f of [...this.shown.keys()]) this.hide(f); this.off?.(); this.light?.dispose(); }
}
