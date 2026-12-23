// Extra acting on top of actions.js: moves that only some animals have, jobs at the base, stepping into a fight, and the small
// language in which data/motion.json writes the two moves that belong to one creature alone (its idle and its attack).
//
// Key text: steps split by "/". A step is: seconds, then body channels with values ("!.12 np.4 jw1" = reach this pose .12 s later; "!" marks the hit).
// A channel keeps its value until it changes; the last step always brings everything home (in a loop: back to the first pose, so it runs on without a break). "( ... )x3" repeats.
import { clamp } from './math.js';

const LAG = { ty: 0.05, tp: 0.05, tc: 0.07, er: 0.04, hr: 0.03, wr: 0.02, wo: 0.01, gl: 0 };
const cache = new Map();
/** Reads key text into the {channel: [t, v, ...]} form of actions.js. Tails, ears and wings arrive a moment later than the body by themselves. */
export function keysOf(text, loop = false) {
  const id = loop ? '~' + text : text; let k = cache.get(id); if (k) return k; let src = text; for (let i = 0; i < 4 && /\(/.test(src); i++) src = src.replace(/\(([^()]*)\)\s*x(\d+)/g, (_, a, n) => new Array(+n).fill(a).join(' / '));
  const steps = src.split('/').map((s) => s.trim().split(/\s+/)).filter((s) => s[0]); let t = 0, strike = 0, begin = null; const val = {}, at = [], used = new Set();
  for (const s of steps) { let d = s[0], hit = false; if (d[0] === '!') { hit = true; d = d.slice(1); } if (!Number.isFinite(+d)) throw new Error('motion text: ' + s.join(' ')); t += +d; if (hit) strike = t; for (const w of s.slice(1)) { const m = /^([A-Za-z]+?)(-?[\d.]+)$/.exec(w); if (!m) throw new Error('motion text: ' + w); val[m[1]] = +m[2]; used.add(m[1]); } if (+d === 0 && !at.length) begin = { ...val }; else at.push([t, { ...val }]); }
  const last = at[at.length - 1]; for (const c of used) last[1][c] = loop ? begin?.[c] || 0 : c === 'Y' || c === 'R' || c === 'P' ? Math.round((last[1][c] || 0) / (Math.PI * 2)) * Math.PI * 2 : 0; const dur = last[0], keys = {}; let spin = false;
  for (const c of used) { const a = [0, begin?.[c] || 0]; let p = 0; for (const [time, v] of at) { const q = time >= dur - 1e-6 ? dur : Math.min(dur - 0.02, Math.max(p + 0.02, time + (LAG[c] || 0))); a.push(q, v[c] || 0); p = q; } keys[c] = a; if (Math.abs(a[a.length - 1]) > 6) spin = true; }
  k = { dur, strike: loop ? 0 : strike || (at.length > 1 ? at[Math.floor(at.length / 2)][0] : dur / 2), keys, spin }; cache.set(id, k); return k;
}
const T = (text, o = {}) => () => { const k = keysOf(text, !!o.loop); return { ...k, spin: k.spin || o.spin, ...o }; };

/** Attacks and habits shared by families of animals. motion.json picks them by name ("acts", "idles"). */
export const EXTRA = {
  // horns: drop the head, step in, hook upwards
  gore: T('.2 y-.12 P.06 z-.12 np.42 hp.5 er1 tp.2 / !.17 z.3 y-.04 P-.08 np-.12 hp-.55 hr.22 jw.2 / .14 np-.24 hp-.4 hr-.1 z.2 / .34'),
  // rise on the back legs and fall onto the forehead (ibex, bighorn)
  ram: T('.16 y-.16 P.05 np.2 / .3 y.06 P-.62 lf1 tf.6 np.15 hp.3 / .1 P-.68 np.3 hp.6 / !.14 P.12 y-.18 z.3 lf0 tf0 np.5 hp.6 / .14 z.24 np.42 / .4'),
  // both hind feet
  buck: T('.16 P.02 y-.12 Y0 np.15 hy.5 / .14 P.3 y.08 kw1 ky.5 kz.1 lb.0 np.3 / !.1 P.36 ky.75 kz-1.05 tp.5 / .16 P.2 ky.4 kz-.4 / .34'),
  // up on two legs and boxing
  box: T('.18 P-.7 y.02 lf1 tf.5 np.35 hp.3 / .1 rw1 ry1 rz.1 lw1 ly1 lz.2 / !.09 rz1.05 ry1.1 sy-.3 rp-.4 / .1 rz.2 lz1.05 sy.3 lp-.4 / .1 rz1.0 lz.2 sy-.25 / .12 rw0 lw0 / .26'),
  pounce: T('.2 y-.3 z-.16 P.03 np.18 sp.2 er.6 ty.2 / .06 y-.32 z-.2 ty-.2 / .16 y.4 z.2 P-.25 lf1 lb1 zf.6 zb-.6 np-.1 jw.6 tp.3 / !.12 y-.16 z.42 P.16 lf0 lb0 zf0 zb0 jw.4 np.3 / .12 y-.2 z.36 jw0 / .36'),
  // jaws like a door
  pinch: T('.15 P-.1 z-.14 y.04 aR.6 sR.75 bR.35 aL.25 sL.4 hp-.15 / !.1 z.36 P.05 y-.08 aR-.1 sR-.65 bR-.35 aL.05 sL-.2 jw.5 / .1 z.3 aR0 sR-.5 aL.4 sL.55 / .1 z.4 aL-.1 sL-.6 bL-.3 sR-.1 jw0 / .34'),
  gape: T('.24 y-.06 P-.1 np-.4 jw1.15 er.6 / .06 jw1.25 np-.46 / !.12 z.28 P.1 y-.12 np.34 jw-.05 / .14 np.24 hr.2 / .12 hr-.2 / .3'),
  // bite, hold and roll the whole body
  deathroll: T('.2 y-.12 np-.2 jw.9 z-.12 / !.12 z.36 jw0 np.18 / .1 lf1 lb1 tf.6 tb.6 y-.2 / .46 R6.283 ty.6 / .1 lf0 lb0 tf0 tb0 / .3 ty0'),
  // curl up and roll
  ball: T('.2 y-.34 np.8 hp.9 sp.5 lf1 lb1 tf1 tb1 tc.8 ey.8 / .1 y.1 P.8 / !.34 P7 z.5 y.16 / .16 P12.566 z.34 y-.2 / .14 np.2 hp.2 sp.1 lf0 lb0 tf0 tb0 tc0 ey0 / .3'),
  tongue: T('.18 np-.16 nx.5 hp.1 y-.06 / .1 hp-.05 jw.1 / !.07 jw.7 nx-.9 np.1 / .09 jw.6 / .1 jw0 nx-.2 / .26'),
  peckdown: T('.14 np-.5 nx1 hp.5 P-.12 wo.3 / !.1 np1 nx-1 hp-.1 P.4 y-.1 / .1 np-.1 P0 nx.5 / .1 np1 nx-1 P.36 / .3'),
  buffet: T('.24 wo1 wu1 P-.35 y.08 np.1 er.5 / !.12 wu0 wb-.7 P.22 z.1 np.3 jw.6 / .14 wb.1 wu.6 P-.1 / .12 wu0 wb-.7 P.18 / .36'),
  stomp: T('.2 y.04 rw1 ry.75 rz.3 R.08 np-.15 / .08 ry.8 / !.1 ry0 rz.36 R-.05 y-.14 P.1 np.2 / .1 rw0 / .3'),
  tailslam: T('.22 tp.9 tc.3 y-.12 P.08 hy.5 ny.4 / .08 tp1 / !.12 tp-.35 tc-.1 P-.08 y-.02 / .12 tp-.2 / .32'),
  handstand: T('.2 y-.2 P.1 np-.2 / .3 P1.5 y.1 lb1 tb-.1 zb-.3 np-1.2 tp-.5 / .3 P1.55 tp-.7 xb.4 ty.4 / !.12 ty-.5 zb-.8 gl1 / .2 ty.3 / .26 P.3 lb0 zb0 xb0 / .24'),
  swipe2: T('.16 P-.2 y-.05 rw1 ry.7 rx.6 sy.28 np-.1 / !.1 ry.4 rz.9 rx-.5 sy-.3 P.04 z.14 jw.5 / .1 rw0 lw1 ly.75 lx.6 sy-.3 / .1 ly.35 lz.9 lx-.5 sy.3 z.22 / .12 lw0 jw0 / .3'),
  hug: T('.24 P-.6 lf1 y.04 rw1 lw1 rx.8 lx.8 ry.9 ly.9 np-.1 jw.6 / .1 / !.12 P-.1 rx-.3 lx-.3 rz1 lz1 z.24 np.3 / .16 rw0 lw0 / .36'),
  spinkick: T('.16 Y-.4 y-.14 / .12 Y1.6 y.2 lb.0 kw0 ty.4 / !.12 Y4 y.24 kw1 kz-1 ky.5 sy.3 wo1 / .14 Y6.283 kw0 y-.12 ty-.4 / .3'),
  // small habits
  sit: T('.5 P-.42 y-.32 lb0 np.16 hp.24 / 2.4 / .5', { }),
  chew: T('.3 np-.05 hr.04 / (.16 jw.16 hr.05 / .16 jw.02 hr-.03)x7 / .4'),
  clapbeak: T('.4 np-.7 hp-.4 / (.09 jw.5 / .08 jw0)x6 / .5'),
  earlisten: T('.25 hy.35 er-.5 ey.2 / 1 hy.4 / .3 hy-.35 hr.12 / .9 / .4'),
  nodding: T('.3 np-.1 / (.16 hp.3 np.06 / .16 hp-.1 np-.08)x3 / .4'),
  scratch: T('.35 P-.12 y-.14 ny.5 hr.3 kw1 ky.6 kz.5 ey.6 / (.07 ky.72 / .07 ky.55)x7 / .35 kw0'),
  waggle: T('.2 y-.1 P.08 tp.4 / (.1 ty.5 sr.06 / .1 ty-.5 sr-.06)x5 / .3'),
  blowout: T('.6 np-.12 nx.4 sp-.08 / .15 nx-.4 np.1 jw.3 hp-.1 gl.5 / .7 jw.25 / .4'),
};

// ---------------------------------------------------------------- jobs at the base: each loops cleanly; which body part works depends on the body
const LOOP = { loop: 1 };
const WORK = {
  work_dig: {
    quad: T('0 nd.5 y-.14 P.1 np.1 / .16 rw1 ry.42 rz.42 rp.6 lw0 / .15 ry.04 rz.1 rp-.2 / .13 ry.04 rz-.42 rp.4 y-.17 / .12 rw0 lw1 ly.42 lz.42 lp.6 / .15 ly.04 lz.1 lp-.2 / .13 ly.04 lz-.42 lp.4 / .12 lw0', LOOP),
    bird: T('0 / .22 np-.3 nx.6 P-.1 / .12 np1 nx-1 P.42 y-.08 / .14 hy.4 / .14 hy-.3 np.8 / .3', LOOP),
    biped: T('0 P.3 y-.16 hp.2 / .22 aR1.1 aL.7 bR.9 bL.6 / .16 aR.2 aL1.1 bR.2 bL.9 P.36 / .22 aR1.1 aL.7 bR.9 bL.6 P.3 / .16 aR.2 aL1.1 bR.2 bL.9 P.36 / .1', LOOP),
    bug: T('0 P.12 y-.08 / .12 rw1 ry.3 rz.5 / .12 ry0 rz-.1 / .12 rw0 lw1 ly.3 lz.5 / .12 ly0 lz-.1 / .12 lw0', LOOP),
    line: T('0 / .4 nd.9 np.1 / .3 ny.4 / .4 ny-.4 / .3 ny0 / .3', LOOP), swim: T('0 / .3 P.5 y-.1 / .2 z.14 ty.4 / .2 z0 ty-.4 / .2 z.14 ty.3 / .4', LOOP) },
  work_chop: {
    ape: T('0 P-.5 y-.02 hp.2 rw1 lw1 ry.55 ly.55 rz.2 lz.2 / .34 P-.72 y.05 ry1.12 ly1.08 rz.3 lz.3 np-.15 / .06 / .14 P-.3 y-.12 ry.34 ly.32 rz.6 lz.6 np.3 hp.3 / .12 / .4 P-.5 ry.55 ly.55 rz.2 lz.2 np0', LOOP),
    quad: T('0 / .34 P-.12 y-.05 np-.3 hp.35 er.5 / .14 P.1 z.16 np.5 hp.1 y-.1 / .12 z.1 np.4 hr.12 / .5', LOOP),
    bird: T('0 / .3 np-.5 nx1 P-.15 hp.4 / .1 np.75 nx-1 P.24 hp-.3 z.14 / .1 np.6 / .45', LOOP),
    biped: T('0 / .36 sy.5 aR2.3 aL2 bR.8 bL.8 P-.12 y-.03 / .14 sy-.2 aR.7 aL.7 bR.1 bL.1 P.34 y-.16 / .14 / .46', LOOP),
    bug: T('0 / .3 P-.3 hp.4 jw.8 rw1 lw1 ry.7 ly.7 / .12 P.12 hp-.3 jw0 ry.05 ly.05 rz.4 lz.4 z.14 / .12 rw0 lw0 / .4', LOOP),
    line: T('0 / .36 nx1 np-.3 hp.3 / .12 nx-1 np.5 hp-.3 / .14 / .5', LOOP), swim: T('0 / .3 Y.4 ty.6 R.2 / .16 Y-.4 ty-.7 R-.2 z.1 / .5', LOOP) },
  work_carry: { ape: T('0 P-.58 y-.05 rw1 lw1 ry.62 ly.62 rz.42 lz.42 rx-.12 lx-.12 hp.25 / .6 R.03 / .6 R-.03 / .3', LOOP), quad: T('0 np-.14 hp.16 jw.22 y-.05 er.2 / .6 R.02 / .6 R-.02 / .3', LOOP), bird: T('0 np-.1 jw.2 hp.1 / .6 / .6', LOOP), biped: T('0 aR1.2 aL1.2 bR.7 bL.7 sR-.1 sL-.1 P-.06 y-.05 / .6 sr.03 / .6 sr-.03 / .3', LOOP), bug: T('0 P-.12 rw0 hp-.2 jw.3 y.03 / .6 / .6', LOOP), line: T('0 jw.25 np-.1 / .8 ny.1 / .8 ny-.1 / .4', LOOP), swim: T('0 jw.25 P-.08 / .8 / .8', LOOP) },
  work_water: { quad: T('0 / .5 np-.35 hp.1 nx.3 / .3 jw.4 np-.1 hp-.15 gl.5 / .5 ny.35 hy.2 / .7 ny-.35 hy-.2 / .4 ny0 hy0 / .3 jw0 gl0 / .3', LOOP), biped: T('0 / .4 aR.6 aL.6 bR1 bL1 / .3 aR1.4 aL1.4 bR.2 bL.2 gl.5 / .5 sy.35 / .7 sy-.35 / .4 sy0 / .4', LOOP), swim: T('0 / .4 P-.25 / .3 P.05 jw.4 gl.5 / .5 Y.3 / .7 Y-.3 / .4 Y0 / .4', LOOP), line: T('0 / .4 nx.7 / .3 nx-.3 jw.5 gl.5 / .5 ny.4 / .7 ny-.4 / .4 ny0 / .4 jw0', LOOP) },
  work_blow: { quad: T('0 / .7 np-.2 nx.6 sp-.1 y.03 hp.15 / .18 nx-.5 np.14 hp-.12 jw.34 y-.04 gl.6 / .9 jw.3 / .3 jw0 gl0 / .4', LOOP), biped: T('0 / .7 P-.12 np-.12 aR.3 aL.3 bR.8 bL.8 / .18 P.16 np.16 jw.34 gl.6 / .9 / .3 jw0 gl0 / .4', LOOP), bird: T('0 wo1 / .3 wu.9 P-.2 / .16 wu0 wb-.6 P.1 / .3 wu.9 wb0 P-.2 / .16 wu0 wb-.6 P.1 / .3 wb0', LOOP), swim: T('0 / .6 P-.2 / .2 P.08 jw.4 gl.5 / .8 / .4', LOOP), line: T('0 / .6 nx.8 / .18 nx-.5 jw.6 gl.6 / .9 / .4', LOOP) },
  work_craft: {
    ape: T('0 P-.5 y-.3 hp.45 np.15 rw1 lw1 ry.5 ly.55 rz.42 lz.45 rx-.1 lx-.15 / .2 ry.85 rz.35 / .1 ry.52 rz.45 / .2 ry.85 hr.1 / .1 ry.52 / .24 ly.75 lx-.25 hr-.12 / .2 ly.55 lx-.15 ny.15 / .24 ny0 hr0', LOOP),
    quad: T('0 nd.3 hp.1 / .2 rw1 ry.4 rz.5 rp.4 / .14 ry.24 / .14 ry.42 hr.12 / .14 ry.24 / .16 ry.42 / .12 ry.24 hr-.1 / .3 rw0 hy.15 / .4', LOOP),
    bird: T('0 nd.35 / .15 np.2 / .1 np0 hr.2 / .15 np.2 / .1 np0 hr-.15 / .2 jw.3 / .1 jw0 / .3 hr0', LOOP),
    biped: T('0 P.12 aR.9 aL.9 bR1.1 bL1.1 sR-.25 sL-.25 hp.25 / .22 aR1.25 bR.7 / .1 aR.85 / .22 aR1.25 hr.1 / .1 aR.85 / .3 aL1.1 hr-.1 / .3', LOOP),
    bug: T('0 P.06 / .12 rw1 ry.35 rz.4 lw1 ly.2 lz.4 / .12 ry.2 ly.35 / .12 ry.35 ly.2 / .12 ry.2 ly.35 jw.4 / .12 ry.35 ly.2 jw0 / .2 rw0 lw0 / .2', LOOP),
    line: T('0 nd.4 / .3 ny.2 hr.15 / .2 jw.3 / .1 jw0 / .3 ny-.2 hr-.15 / .3', LOOP), swim: T('0 P.2 / .3 hr.15 R.1 / .2 jw.3 / .1 jw0 / .3 R-.1 / .3', LOOP) },
  patrol: { quad: T('0 np-.16 hp.14 er-.4 / .7 hy.4 ny.2 / 1 / .6 hy-.4 ny-.2 / 1 / .5 hy0 ny0 / .4 hr.14 / .5 hr0', LOOP) },
  // stepping into a fight: land heavy, shake it off, show size, ready. The first tenth of a second already moves, any action may cut it short
  tagin: {
    quad: T('0 y-.4 np.4 hp.3 gl1.6 sp.16 / .1 y-.44 / .16 y.05 P-.12 np-.26 hp-.05 sp-.1 jw.8 wo1 wu.7 tp.4 er1 gl.8 / .22 y0 P-.06 jw.7 / .3 np.1 y-.1 jw0 wo.3 wu0 gl0'),
    bird: T('0 y.35 wo1 wu1 P-.35 lb1 lf1 zb.4 gl1.6 / .16 y-.24 wu0 P.1 lb0 lf0 zb0 / .16 y.02 P-.2 np-.3 jw.7 wo1 wu.7 / .2 / .3 wo.2 jw0 wu0 gl0'),
    biped: T('0 y-.4 P.35 aR.2 aL.8 bR.4 bL1.2 gl1.6 / .1 y-.44 / .18 y.03 P-.14 aR.3 aL.3 sR.7 sL.7 bR1 bL1 jw.7 np-.2 / .2 / .3 y-.1 P.06 aR.6 aL.8 sR0 sL0 jw0 gl0'),
    bug: T('0 y-.3 P.1 gl1.6 / .1 y-.36 / .16 y.08 P-.4 rw1 lw1 ry.8 ly.8 rz.4 lz.4 jw.8 wo1 / .24 / .28 rw0 lw0 P0 gl0'),
    line: T('0 nd.7 gl1.6 / .1 nd.8 / .24 nd0 np-.35 nx.7 jw1 y.2 / .2 / .3 nx.5 jw0 gl0 np0'), swim: T('0 y-.4 P-.4 gl1.6 / .22 y.3 P-.3 jw.7 wo1 tp-.4 / .22 y0 P.05 R.25 / .3 jw0 gl0 R0') },
};
const FAM = { quad: 'quad', bird: 'bird', blade: 'bird', biped: 'biped', bug: 'bug', serpent: 'line', swimmer: 'swim', flipper: 'swim', tentacle: 'swim', float: 'swim' };
/** Finds an action of this file: shared, job, or a creature's own key text ("=..."). */
export function extra(name, plan) { if (name[0] === '=') return T(name.slice(1)); if (EXTRA[name]) return EXTRA[name]; const w = WORK[name]; return w ? w[FAM[plan] || plan] || w.quad : null; }
export const WORKS = Object.keys(WORK), EXTRA_NAMES = Object.keys(EXTRA);

/** Fight timing in seconds for a middle-sized creature: how long the wind-up, the part that hits and the recovery last. */
const FIGHT = { bite: [0.14, 0.1, 0.24], slash: [0.15, 0.1, 0.22], slam: [0.34, 0.14, 0.42], charge: [0.24, 0.4, 0.32], cast: [0.26, 0.12, 0.32], roar: [0.3, 0.6, 0.4], tail: [0.24, 0.16, 0.32], special: [0.62, 0.22, 0.62], dodge: [0.02, 0.32, 0.12], guard: [0.07, 0.6, 0.14], tagin: [0.1, 0.4, 0.28], jump: [0.08, 0.3, 0.1] };
export function fightTiming(name, weight = 0.4, tempo = 1) { const f = FIGHT[name] || [0.2, 0.14, 0.3], k = (0.86 + 0.34 * clamp(weight)) / clamp(tempo, 0.8, 1.25); return { windup: +(f[0] * k).toFixed(3), active: +(f[1] * k).toFixed(3), recover: +(f[2] * k).toFixed(3) }; }
