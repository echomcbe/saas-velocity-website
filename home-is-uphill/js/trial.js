// The mountain against you: the cold, the hunger, the hidden fires that help, and what happens when they are too far away.
import { ISLE } from './isle.js';
import * as T from '../vendor/three.module.js';
import { HIDDEN, NOTES, Embers } from './embers.js';
import { Pocket, ask, near, L } from './stone.js';
import { degrees, warmth, loss, live, coldStage, foodStage, pack, wakeUp, COLD, HUNGER, deg } from './survive.js';
import { has, take, give, words } from './bag.js';
import { walkPose } from './walk.js';
import W from './words-camps.js';
import { Care } from './care.js';
import { gifted } from './wardrobe.js';
const $ = id => document.getElementById(id), V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, any = L => L[Math.floor(Math.random() * L.length)];
const WOOD = { wood: 2 }, DRY = { rain: 0, wind: 0 }, FALLEN = ['The ground comes up to meet me. It is in a hurry.', 'I look down too late. Then I look up for a long time.', 'It was further than it looked. It always is.'];
export class Trial {
  constructor(J) {
    this.J = J; this.g = J.g; this.out = 0; this.t = 0; this.cs = this.fs = 0; this.n = {}; this.T = 12; this.chill = 0; this.puff = 2; this.beat = 0; this.shake = 0; this.embers = new Embers(J.g.scene, J.g.village); const v = J.g.village;
    for (const q of HIDDEN) { const s = v.spots[q.id], lit = () => J.trip.lit.includes(q.id), f = V(q.x, 0, q.z); J.spots.push({ id: 'fire-' + q.id, camp: q.id, x: q.x, z: q.z, r: 3.4, say: 'Rest by the fire', on: lit, f, act: () => J.rest(q.id, f) }, { id: 'cold-' + q.id, x: q.x, z: q.z, r: 3.2, say: () => has(J.trip.bag, WOOD) ? 'Light a fire, 2 firewood' : 'Look at the cold fire', on: () => !lit(), act: () => this.light(q) }, { id: 'tin-' + q.id, x: s.box.x, z: s.box.z, r: 1.7, say: 'Open the tin box', on: () => !J.trip.told.includes('nt-' + q.id) || lit(), act: () => this.note(q) }); }
    this.care = new Care(J); this.pocket = new Pocket(); this.paint();
  }
  get trip() { return this.g.save.trip; }
  say(k, L) { this.n[k] = ((this.n[k] === undefined ? Math.floor(Math.random() * L.length) : this.n[k]) + 1) % L.length; return L[this.n[k]]; }
  // ---------- every moment on the trail
  before(w) { const g = this.g, t = this.trip; this.T = degrees(w.y, g.day, gifted(g.save.on, 'storm') ? DRY : g.air); this.cl = warmth(g.save.on, t.gear, g.save.worn); this.care.before(w); w.thrift = gifted(g.save.on, 'swift') ? .66 : 1; this.chill = w.loss = loss(this.T, this.cl, w.v > 3.4); if (t.guard && w.loss > 0) this.chill = w.loss *= .4; }
  after(dt, w, gone) {
    const g = this.g, t = this.trip, fire = w.rest; this.t += dt; if (this.out) { w.down = Math.min(1, w.down + dt * .5); w.v = Math.max(0, w.v - dt * 2); this.feel(dt, w); return; } const why = live(t, w, { gone, chill: this.chill, fire }, dt); if (why) { this.perish(why); return; } this.care.after(dt, w, gone, this.T);
    const c = w.warm > 99.5 || fire ? 0 : coldStage(w.warm), f = foodStage(t.food), told = g.save.told; if (!this.J.talking) {
      if (c > this.cs) { this.cs = c; const tip = !told.includes('tipcold'); if (tip) told.push('tipcold'); g.tell(tip ? 'You are getting cold. A fire, hot tea or warmer clothes will help.' : this.say('c' + c, W.cold[COLD[c]]), tip ? { s: 6 } : { story: true, s: 5.5 }); if (c > 1) g.snd.fx('breath'); }
      else if (this.cs > 1 && w.warm > 78) { this.cs = 0; g.tell(this.say('cw', W.cold.warmed), { story: true, s: 5 }); } else if (f > this.fs) { this.fs = f; const tip = !told.includes('tipfood'); if (tip) told.push('tipfood'); g.tell(tip ? 'You are getting hungry. Pick, fish or hunt something, and cook it at a fire.' : this.say('f' + f, W.hunger[HUNGER[f]]), tip ? { s: 6 } : { story: true, s: 5.5 }); }
    } if (w.warm > 78) this.cs = Math.min(this.cs, 0); if (f < this.fs) this.fs = f; this.feel(dt, w);
  }
  // Sitting at a fire.
  sit(dt, w) { const t = this.trip; t.feet = Math.min(100, (t.feet ?? 100) + dt * 22); w.warm = Math.min(100, w.warm + dt * 22); t.life = Math.min(100, t.life + dt * 14); if (w.warm > 60) this.cs = 0; this.feel(dt, w, true); }
  // What you see and hear of it: frost at the edges, breath in the air, shivering, and your own heart.
  feel(dt, w, still) {
    const g = this.g, t = this.trip, cold = clamp((58 - w.warm) / 58, 0, 1), weak = clamp((70 - t.life) / 70, 0, 1), fr = Math.max(cold * cold * .9 + (w.warm <= 0 ? .1 : 0), 0); this.shake += ((this.out ? 0 : clamp((46 - w.warm) / 40, 0, 1)) - this.shake) * (1 - Math.exp(-dt * 1.4)); const S = document.documentElement.style, a = fr.toFixed(2), b = weak.toFixed(2); if (a !== this.a) { if (fr > 0 && this.tall !== innerHeight > innerWidth) this.paint(); S.setProperty('--frost', this.a = a); } if (b !== this.b) S.setProperty('--weak', this.b = b);
    if (weak > .25 && (this.beat -= dt) < 0) { this.beat = 1.5 - weak * .75; g.snd.fx('heart'); }
    if (this.T < 5 && !g.calm && (this.puff -= dt) < 0) { this.puff = (w.v > 3 ? 1.5 : 3.1) + Math.random() * .5; const h = g.hero.B && g.hero.B.Head; if (h && g.bits) { const p = h.getWorldPosition(V()), y = w.yaw, f = [Math.sin(y), Math.cos(y)], n = clamp((5 - this.T) / 12, .25, 1); for (let i = 0; i < 16; i++) { const k = i / 16, r = () => Math.random() - .5, s = w.v + .95 * (1 - k * k) + .1; g.bits.add(p.x + f[0] * (.13 + k * .03), p.y + .03, p.z + f[1] * (.13 + k * .03), f[0] * s + r() * .2 * (1.3 - k), .02 + .16 * k + r() * .1, f[1] * s + r() * .2 * (1.3 - k), .03 + Math.random() * .06 * (1.4 - k), .7 + Math.random() * .9, [.6, .64, .7], .035 + .05 * n); } } }
  }
  still() { const S = document.documentElement.style; S.setProperty('--frost', this.a = '0'); S.setProperty('--weak', this.b = '0'); this.shake = 0; }
  // Ferns of ice growing in from the edges of the screen, drawn once.
  paint() {
    const c = $('frost'); if (!c) return; const tall = this.tall = innerHeight > innerWidth, w = c.width = tall ? 540 : 960, h = c.height = tall ? 960 : 600, x = c.getContext('2d'); let s = 11; const r = () => (s = s * 16807 % 2147483647) / 2147483647; const fern = (px, py, a, l, d) => { const n = Math.max(3, Math.floor(l / 6)); let X = px, Y = py; for (let i = 0; i < n; i++) { const X1 = X + Math.cos(a) * l / n, Y1 = Y + Math.sin(a) * l / n; x.globalAlpha = (.5 - .4 * i / n) * (d ? .75 : 1); x.lineWidth = (d ? .7 : 1.4) * (1 - i / n) + .35; x.beginPath(); x.moveTo(X, Y); x.lineTo(X1, Y1); x.stroke(); X = X1; Y = Y1; a += (r() - .5) * .16; if (d < 2 && i > 0) for (const g of [-1, 1]) if (r() < .8) fern(X, Y, a + g * (.95 + r() * .15), l * (1 - i / n) * (d ? .3 : .38), d + 1); } };
    x.save(); x.translate(w / 2, h / 2); x.scale(w / 2, h / 2); const E = x.createRadialGradient(0, 0, .66, 0, 0, 1.36); E.addColorStop(0, 'rgba(214,230,246,0)'); E.addColorStop(.55, 'rgba(214,230,246,.16)'); E.addColorStop(1, 'rgba(226,238,250,.78)'); x.fillStyle = E; x.fillRect(-1, -1, 2, 2); x.restore(); x.strokeStyle = '#f2f8ff'; x.lineCap = 'round'; for (let i = 0; i < 74; i++) { const q = r() * 2 * (w + h), l = 60 + r() * r() * 190; let px, py, a; if (q < w) { px = q; py = 0; a = 1.57; } else if (q < w + h) { px = w; py = q - w; a = 3.14; } else if (q < 2 * w + h) { px = q - w - h; py = h; a = -1.57; } else { px = 0; py = q - 2 * w - h; a = 0; } const m = Math.abs(px - w / 2) / w + Math.abs(py - h / 2) / h; fern(px, py, a + (r() - .5) * 1.1, l * (.5 + m * .7), 0); }
    for (let i = 0; i < 900; i++) { const a = r() * 6.283, d = .8 + r() * .5, px = w / 2 + Math.cos(a) * w * .5 * d, py = h / 2 + Math.sin(a) * h * .55 * d; x.globalAlpha = r() * .5; x.fillStyle = '#fff'; x.beginPath(); x.arc(px, py, .4 + r() * 1.3, 0, 7); x.fill(); }
  }
  // ---------- when it is too much
  async perish(why) { if (this.J.glide && this.J.glide.on) this.J.glide.off(true);
    if (this.out) return; const g = this.g, J = this.J, t = this.trip, w = J.w, me = this.turn = (this.turn || 0) + 1, on = () => this.turn === me; this.out = 1; this.why = why; if (J.danger && J.danger.stop) { J.danger.stop(); g.snd.scene = 'climb'; } J.still2(); g.tell(''); J.wide(true); g.snd.fx('gasp'); g.snd.fx('breath'); await g.wait(2.7); if (!on()) return; if (g.mode() !== 'walk') { this.back(); return; } await g.veil(true); if (!on()) return; J.swim.stop(); const d = $('dark'), L = why === 'fall' || why === 'beast' ? FALLEN : W[why === 'cold' ? 'cold' : 'hunger'].gone; d.textContent = this.say('g' + why, L); d.classList.add('on'); await g.wait(2.3); if (!on()) return; const how = await ask(g, this.pocket, () => g.shop && g.shop()); if (!on()) return; await g.wait(how === 'fire' ? .3 : .1); if (!on()) return; d.classList.remove('on'); await g.wait(.9); if (!on()) return; if (how !== 'fire' && this.up(how)) return;
    const lost = wakeUp(t); J.morning(true); t.food = Math.max(t.food, 48); w.warm = 100; t.life = t.feet = 100; this.cs = this.fs = 0; this.back(); const s = J.spots.find(s => s.camp === t.camp && J.burns(s)), at = s && J.reachable(s); if (at) { const f = s.f || g.village.fires.find(f => Math.hypot(f.x - s.x, f.z - s.z) < .5) || s; w.place(s.x + 2.2, s.z, -Math.PI / 2); J.cam.snap(w); J.rest(t.camp, f); } else { t.x = null; J.begin(); }
    J.keep(); await g.wait(.5); if (!on()) return; g.veil(false); g.tell(at ? this.say('wake', W.wake) : any(W.wake.filter(q => !/fire/i.test(q))), { story: true, s: 7 }); if (Object.keys(lost).length) g.got('Left on the trail: ' + words(lost));
  }
  // Up again, right here. Whatever was chasing you has lost interest.
  up(how) {
    const g = this.g, J = this.J, t = this.trip, w = J.w; if (how === 'stone' && !this.pocket.take()) return false; t.life = t.feet = 100; w.warm = t.warm = 100; t.food = Math.max(t.food, 55); w.st = w.max; t.guard = 1; this.cs = this.fs = 0; this.back(); const [x, z, a] = near(w, J.land, J.step.trail); w.place(x, z, a); w.vy = w.hop = w.trip = w.slid = 0; J.cam.snap(w); J.keep(); J.hud(true); g.snd.sting('safe'); g.veil(false); g.tell(this.say('woke', L.woke), { story: true, s: 6 }); if (!g.save.told.includes('tipstone')) { g.save.told.push('tipstone'); g.wait(6.5).then(() => { if (g.mode() === 'walk' && !J.talking) g.tell(L.tip, { s: 6.5 }); }); } return true;
  }
  // The first rest at a new fire puts a warm stone in your pocket, and the last one has done its work.
  rested(id) { const t = this.trip; t.guard = 0; if (id === 'harbour' && !(t.warmed || []).length) { t.warmed = [id]; return; } const n = this.pocket.gift(t, id); if (n) this.g.got(L.given(n)); }
  back() { const w = this.J.w; this.out = 0; w.down = w.kneel = 0; this.J.wide(false); this.still(); }
  // Called when the walk stops for another scene.
  stop() { this.care.stop(); this.turn = (this.turn || 0) + 1; if (this.out) { this.back(); $('dark').classList.remove('on'); const a = $('again'); if (a) { a.classList.remove('on'); a.replaceChildren(); } } this.still(); }
  // ---------- the hidden fires
  async light(q) {
    const g = this.g, J = this.J, t = this.trip, w = J.w; if (!has(t.bag, WOOD)) { g.tell(W.light.need, { story: true, s: 5 }); return; } take(t.bag, WOOD); const a = Math.atan2(w.x - q.x, w.z - q.z); w.auto = null; w.place(q.x + Math.sin(a) * 1.28, q.z + Math.cos(a) * 1.28, a + Math.PI); J.reach = { t: 0, len: 2.5, q: { x: q.x, y: J.land.at(q.x, q.z), z: q.z, kind: 'fire' }, on: 1, got: 1 }; await g.wait(.7); g.snd.fx('match'); await g.wait(1); if (g.mode() !== 'walk') { give(t.bag, WOOD); return; }
    t.lit.push(q.id); this.embers.set(t); t.camp = q.id; t.safe = pack(t.bag); g.snd.fx('light'); if (g.bits) for (let i = 0; i < 40; i++) { const b = Math.random() * 6.28, v = Math.random(); g.bits.add(q.x, J.land.at(q.x, q.z) + .35, q.z, Math.cos(b) * v * 1.1, 1.2 + Math.random() * 2, Math.sin(b) * v * 1.1, .02 + Math.random() * .03, .7 + Math.random() * .9, [3, 1.2, .25], .9, 1); } J.keep(); J.hud(true); g.tell(W.light.lit[(t.lit.length - 1) % 6], { story: true, s: 5.5 }); if (t.lit.length === 1) { await g.wait(6); if (g.mode() === 'walk') g.tell('This fire will keep burning. If the mountain gets the better of you, you wake up at the last fire where you rested.', { s: 7 }); }
  }
  note(q) {
    const g = this.g, J = this.J, t = this.trip, N = ISLE.notes ? ISLE.notes[q.id] : NOTES[q.id], first = !t.told.includes('nt-' + q.id), i = W.notes.findIndex(n => n.id === q.id); J.w.auto = null; J.w.v = 0; { const s = g.village.spots[q.id].box, S = g.village.spots[q.id]; let a = Math.atan2(J.w.x - s.x, J.w.z - s.z); J.w.place(s.x + Math.sin(a) * .8, s.z + Math.cos(a) * .8, a + Math.PI); this.shot = null; this.book = { s, S }; } this.embers.open(q.id, true); g.snd.fx('page'); g.snd.sting('clue'); g.tell(''); g.mode('rest'); this.reading = 1;
    J.talk.scrap(N.title || 'A scrap of paper', N.sub || 'Pencil, folded small. Number ' + ['one', 'two', 'three', 'four', 'five', 'six'][i] + ' of six.', N.note, () => { this.reading = 0; if (first) t.told.push('nt-' + q.id); J.keep(); J.cam.snap(J.w); g.mode('walk'); g.show('walk'); J.hud(true); g.tell(N.think, { story: true, s: 7 }); });
  }
  // 1: kneeling and reading, 2: kneeling with busy hands
  low() { return this.reading ? 1 : this.J.reach && this.J.reach.q.kind === 'fire' && this.J.reach.t < 2 ? 2 : 0; }
  // Reading a scrap of paper: on one knee by the box, seen from close by, on the side that is open to the fire and the sky.
  leaf(dt, eye) {
    const J = this.J, g = this.g, w = J.w, { s, S } = this.book, tall = g.W / g.H < .8; w.v = 0; J.under(dt); walkPose(g.hero, w, J.t, {}); g.hero.root.visible = true;
    if (!this.shot) { const f = Math.atan2(s.x - w.x, s.z - w.z); let best = null; for (const q of [1.25, -1.25, .8, -.8, 1.9, -1.9, 2.5, -2.5]) { const a = f + q, p = V(w.x + Math.sin(a) * 2.7, 0, w.z + Math.cos(a) * 2.7); let c = Math.abs(q) * .3; c += Math.max(0, w.ground(p.x, p.z) - w.y - .25) * 4; for (const b of S.rocks || []) { const dx = p.x - w.x, dz = p.z - w.z, l = Math.hypot(dx, dz), t = clamp(((b.x - w.x) * dx + (b.z - w.z) * dz) / (l * l), 0, 1.25); if (Math.hypot(w.x + dx * t - b.x, w.z + dz * t - b.z) < b.r + .35) c += 5; } if (!best || c < best.c) best = { a, c }; } this.shot = { a: best.a, t: 0 }; }
    const q = this.shot; q.t += dt; const d = tall ? 3.1 : 2.5, a = q.a + (g.calm ? 0 : Math.sin(q.t * .12) * .1), c = V(lerp(w.x, s.x, .45), w.y + .62, lerp(w.z, s.z, .45)); eye.p.set(c.x + Math.sin(a) * d, c.y + .5, c.z + Math.cos(a) * d); eye.p.y = Math.max(eye.p.y, w.ground(eye.p.x, eye.p.z) + .5); const rt = V(Math.cos(a), 0, -Math.sin(a)).multiplyScalar(tall ? 0 : -.62); eye.t.copy(c).add(rt).add(V(0, tall ? -.55 : -.02, 0)); eye.fov = tall ? 50 : 40; g.addDay(dt * .001);
  }
  temp() { return deg(this.T); }
}
