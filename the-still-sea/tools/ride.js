// node tools/ride.js : riders of different skill make the whole journey, to check it can be finished and how it paces.
import { Sea } from '../js/sea.js';
import { Skater } from '../js/skater.js';
import { buildRoute, pathX, LAMPS, LIGHT_AT } from '../js/route.js';
import { Flame } from '../js/flame.js';

function ride(style, limit = 1500) {
  const sea = new Sea(), route = buildRoute(sea), s = new Skater(sea), flame = new Flame();
  s.drafts = route.drafts;
  const left = route.embers.map(e => ({ ...e })), dt = 1 / 60;
  let t = 0, next = 1, got = 0, outs = 0, airT = 0, biggest = 0, sum = 0, max = 0, low = 1, save = { x: 0, z: 20 };
  const laps = []; let lapT = 0, clean = 0, lands = 0;
  while (next < LAMPS.length && t < limit) {
    const l = LAMPS[next], look = 30 + s.speed * 0.7, tz = Math.max(l.z, s.p.z - look);
    const near = Math.hypot(l.x - s.p.x, l.z - s.p.z) < 200;
    const lure = !near && left.filter(e => e.z < s.p.z - 6 && e.z > s.p.z - 25 - s.speed * 1.1 && Math.abs(e.x - s.p.x) < 45).sort((a, b) => b.z - a.z)[0];
    const tx = near ? l.x - 36 : lure ? lure.x : pathX(tz);
    let d = Math.atan2(tx - s.p.x, -((lure ? lure.z : tz) - 1 - s.p.z)) - s.head; d = Math.atan2(Math.sin(d), Math.cos(d));
    const hx = Math.sin(s.head), hz = -Math.cos(s.head), a = 5 + s.speed * 0.18;
    const slope = (sea.height(s.p.x + hx * a, s.p.z + hz * a) - sea.height(s.p.x, s.p.z)) / a;
    const input = { steer: style.steer === false ? 0 : Math.max(-1, Math.min(1, d * 2.5)), dive: false, glide: false };
    if (style.dive) input.dive = s.ground ? slope < -0.06 : style.dive > 1 ? slope < -0.1 && s.p.y - sea.height(s.p.x, s.p.z) > 2 : false;
    if (style.glide && !s.ground && !input.dive) input.glide = true;
    if (style.always) input.dive = true;
    s.update(dt, input, { x: l.x - 36, z: l.z });
    for (const e of s.events) if (e.type === 'land') { lands++; if (e.clean) clean++; biggest = Math.max(biggest, e.air); }
    s.events.length = 0;
    for (let i = left.length - 1; i >= 0; i--) { const e = left[i]; if (Math.abs(e.z - s.p.z) < 6 && Math.hypot(e.x - s.p.x, e.y - s.p.y - 1, e.z - s.p.z) < 7) { left.splice(i, 1); got++; flame.feed(); } }
    flame.update(dt, s.speed); low = Math.min(low, flame.level);
    for (const b of route.buoys) if (Math.hypot(b.x - s.p.x, b.z - s.p.z) < 40) save = { x: b.x, z: b.z };
    if (flame.level <= 0) { outs++; flame.level = 0.7; s.reset(save.x, save.z, 12); if (outs > 30) break; }
    if (Math.hypot(l.x - s.p.x, l.z - s.p.z) < LIGHT_AT) { laps.push((t - lapT).toFixed(0)); lapT = t; next++; flame.level = 1; save = { x: l.x - 36, z: l.z - 30 }; }
    if (!s.ground) airT += dt;
    if (![s.p.x, s.p.y, s.p.z, s.v.x].every(Number.isFinite)) return 'BROKEN: position is not a number';
    sum += s.speed; max = Math.max(max, s.speed); t += dt;
  }
  return `${next === LAMPS.length ? 'finished' : 'STUCK at lamp ' + next} in ${t.toFixed(0)}s  legs ${laps.join('/')}  avg ${(sum / (t * 60)).toFixed(0)} top ${max.toFixed(0)} m/s  air ${(100 * airT / t).toFixed(0)}% longest ${biggest.toFixed(1)}s  clean ${clean}/${lands}  embers ${got}/${route.embers.length}  flame low ${low.toFixed(2)} out ${outs}x`;
}
const riders = { 'hands off': { steer: false }, 'steers only': {}, 'steers and glides': { glide: true }, 'dives downhill': { dive: 1 }, 'dives and glides': { dive: 1, glide: true }, 'expert': { dive: 2 }, 'holds dive forever': { always: true } };
let bad = 0;
for (const [n, st] of Object.entries(riders)) { const r = ride(st); if (/STUCK|BROKEN/.test(r)) bad++; console.log(n.padEnd(20), r); }
process.exit(bad ? 1 : 0);
