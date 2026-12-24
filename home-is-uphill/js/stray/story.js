// The Stray from the first pebble to the last turn of the lamp: the same walking and climbing as on Kettle Island, with its own story on top.
import * as T from '../../vendor/three.module.js';
import { Journey } from '../journey.js';
import { walkPose } from '../walk.js';
import { Tale, STAGES } from './flow.js';
import { Natter } from './natter.js';
import { Tide } from './tide.js';
import { Goat } from './goat.js';
import { Birds } from './birds.js';
import { Hole } from './hole.js';
import { Chair } from './chair.js';
import { Cellar } from './cellar.js';
import { Lamp } from './lamp.js';
import { Museum } from './museum.js';
import { Strand } from './strand.js';
import { Yards } from './yards.js';
import { sailTo } from '../isle.js';
export class Stray extends Journey {
  constructor(g) {
    super(g); const L = this.land, R = L.trail, fork = R[4].findIndex(p => Math.hypot(p[0] - R[7][0][0], p[1] - R[7][0][1]) < 7), rest = [[...R[6]].reverse(), [...R[5]].reverse(), [...R[4].slice(0, Math.max(1, fork)), ...R[7]]]; for (const t of rest) { R.push(t); const o = [0]; for (let i = 1; i < t.length; i++) o.push(o[i - 1] + Math.hypot(t[i][0] - t[i - 1][0], t[i][1] - t[i - 1][1])); this.len.push(o); }
    const V0 = g.village.solids, had = V0.length, m = this.m = { tide: new Tide(this), goat: new Goat(this), birds: new Birds(this), hole: new Hole(this), chair: new Chair(this), cellar: new Cellar(this), lamp: new Lamp(this), museum: new Museum(this), strand: new Strand(this), yards: new Yards(this) }; { const add = V0.slice(had).filter(s => !s.bare), w = this.w, g0 = w.ground.bind(w); w.addSolids(add); w.walls.push(...add.filter(s => s.box)); w.ground = (x, z) => m.lamp.ground(x, z, m.chair.ground(x, z, m.strand.ground(x, z, g0(x, z)))); } this.mods = Object.values(m); this.tale = new Tale(this); const old = this.talk; this.talk = new Natter(g, () => this.bye(), this.tale); for (const k of ['pocket', 'hill', 'hum', 'sits', 'more']) if (old[k] !== undefined && Object.prototype.hasOwnProperty.call(old, k)) this.talk[k] = old[k];
  }
  // The film, the curtain and the ways in and out of a climb, from main.js.
  get st() { return this.g.stage; }
  arrive() { return this.tale.arrive(); }
  topped(n, line) { return this.tale.topped(n, line); }
  goal() { return this.tale.goal(); }
  sail(id) { this.keep(); sailTo(id); }
  get step() { return this.tale ? this.tale.stage : STAGES[0]; }
  begin() { const t = this.trip, fresh = t.x === null || !Number.isFinite(t.x); super.begin(); if (fresh) { const id = this.tale.stage.id, a = this.land.trail[this.step.trail], w = this.w; if (id === 'free' || id === 'light') { const p = this.tale.P('tower'); w.place(p.x - 5.4, p.z + 5.4, -2.4); } else if (id === 'head') { const e = a[a.length - 6]; w.place(e[0], e[1], Math.atan2(a[a.length - 1][0] - e[0], a[a.length - 1][1] - e[1])); } else { const i = id === 'cove' ? 0 : 2; w.place(a[i][0], a[i][1], Math.atan2(a[i + 3][0] - a[i][0], a[i + 3][1] - a[i][1])); } this.cam.snap(w); } this.loadMods(); this.tale.begin(); for (const m of this.mods) if (m.show) m.show(true); this.hud(true); }
  loadMods() { if (this.lm) return; this.lm = 1; for (const m of this.mods) if (m.load) Promise.resolve(m.load(this.g.loader)).catch(e => console.warn('module', e)); }
  hide() { if (this.tale) { this.tale.sc.stop(); this.tale.busy = false; } super.hide(); if (this.mods) for (const m of this.mods) if (m.show) m.show(false); }
  way() { const k = this.step.trail, a = this.along(k), t = this.land.trail[k], G = this.tale.goal(); if (G && Math.hypot(G.x - this.w.x, G.z - this.w.z) < 30) return [[this.w.x, this.w.z], [G.x, G.z]]; return t.slice(Math.max(0, a.i - 1)); }
  lieBack() { walkPose(this.g.hero, this.w, this.t); this.g.hero.root.visible = true; }
  // The rocks do not move here, nobody is chased, and nothing hums in a wood that is not there.
  perils() { } haunt() { } hail() { } muse() { }
  update(dt, inp, eye) {
    const g = this.g, w = this.w, sc = this.tale.sc; for (const m of this.mods) if (m.update) m.update(dt, eye);
    for (const m of this.mods) if (m.holds && m.holds(dt, inp, eye)) return;        // the chair, the cave and the blowhole take over completely
    if (sc.on) { this.t += dt; const who = sc.update(dt, eye); const at = this.at0 || (this.at0 = new T.Vector3()); at.set(w.x, w.y, w.z); this.folk.chat = null; this.folk.update(dt, at, g.loader, who === 'aren' ? null : who); w.v = 0; if (this.m.lamp.sat) this.m.lamp.seatPose(g.hero, this.t, who === 'aren'); else if (this.m.chair.sat) this.m.chair.pose(); else walkPose(g.hero, w, this.t, { talk: who === 'aren' }); g.hero.root.visible = true; this.finds.update(dt, at, g.H * .9); return; }
    super.update(dt, inp, eye); if (g.mode() === 'walk') this.tale.update(dt);
  }
}
