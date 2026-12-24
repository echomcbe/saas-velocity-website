// How one creature moves: starts from its size, body and temper, then takes what data/motion.json says about it.
import { isFlightless } from '../grounded.js';
import { clamp, lerp } from './math.js';

const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0; };
const HEART = { fierce: 0.85, curious: 0.78, proud: 0.52, shy: 0.5, calm: 0.28 };
/** Small habits every animal of a plan may show between its own signature idle. */
const IDLES = {
  quad: { fierce: 'look snort paw tailflick shake', proud: 'proud look tailflick stretch', calm: 'look yawn sniff stretch chew', curious: 'sniff tilt look earlisten shake', shy: 'look earlisten sniff tilt' },
  bird: { fierce: 'look ruffle tilt wings', proud: 'proud preen ruffle wings', calm: 'look preen ruffle', curious: 'tilt look hop preen', shy: 'look tilt ruffle' },
  biped: { fierce: 'look snort shake', proud: 'proud look bow', calm: 'look yawn stretch', curious: 'tilt look hop nodding', shy: 'look tilt earlisten' },
  bug: { fierce: 'pincers look wings', proud: 'pincers wings look', calm: 'look pincers', curious: 'look pincers tilt', shy: 'look pincers' },
  serpent: { fierce: 'sway look tongue', proud: 'sway tongue', calm: 'sway tongue yawn', curious: 'sway look tongue', shy: 'look sway' },
  swim: { fierce: 'drift look', proud: 'drift', calm: 'drift', curious: 'drift look rollover', shy: 'drift look' },
};
/** Birds that cannot fly. Those that row under water with their wings have stiff blades that never fold. motion.json may say it for one creature: "flightless": true or false, "stiff": true or false. */
const BLADES = /penguin|great auk/;
export { isFlightless };
const list = (x) => (Array.isArray(x) ? x : String(x || '').split(/\s+/).filter(Boolean));
export const DEFAULTS = Object.freeze({ spin: 0,
  weight: 0.4, energy: 0.5, tempo: 1, stride: 1, maxStep: 2.9, lift: 1, gallopAt: 1.55, noGallop: false, hop: 0, bound: 0, sway: 1, bounce: 1, roll: 1, steady: 0.7, bob: 0, look: 1,
  flapHz: 2, flapAmp: 0.62, flapFold: 1, glide: 0.8, foldMove: 1, foldIdle: 0.75, feather: false, breath: 0.3, wave: 'lateral', tailAmp: 1, soft: 1, gape: 1, pose: 1, hands: false,
});

/** Real size in the motion: a body four times as long steps, breathes and beats its wings about half as fast. metres: its true length now, was: the length that the hand-made numbers in motion.json were tuned for. */
function trueSize(S, m, metres, was) {
  S.weight0 = S.weight; S.tempo0 = S.tempo; S.slack = 1; if (!(metres > 0)) return S; const q = clamp(metres / (was > 0 ? was : metres), 0.25, 8), big = Math.max(1, metres / 10); if (m.weight !== undefined) S.weight = clamp(m.weight + 0.3 * Math.log(q), 0.03, 1);
  S.tempo = clamp(S.tempo * (m.tempo !== undefined ? clamp(Math.pow(q, -0.25), 0.6, 1.25) : Math.pow(big, -0.25)), 0.36, 1.8); S.flapHz *= m.flapHz !== undefined ? clamp(Math.pow(q, -0.5), 0.42, 1.6) : Math.pow(big, -0.4); S.breath *= m.breath !== undefined || m.weight !== undefined ? clamp(Math.pow(q, -0.3), 0.55, 1.4) : Math.pow(big, -0.3); S.slack = clamp(Math.pow(metres / 2.4, 0.25), 0.78, 1.7); return S;
}

/** rec: the creature's line in data/dex.json, m: its line in motion.json, stage 1..5; metres and was: see trueSize */
export function styleOf(rec, m = {}, rig, stage = 3, metres = 0, was = 0) {
  const id = rec?.id || 'x', h = hash(id), j = (k, a = 0.08) => 1 + ((((h >>> k) & 255) / 255) * 2 - 1) * a, size = metres || (rec?.size || 2) * (stage === 1 ? 0.45 : stage === 2 ? 0.7 : 1), temper = rec?.temper || 'calm', S = { ...DEFAULTS, id, temper, stage };
  S.weight = clamp((Math.log(size) + 0.25) / 2.33, 0.06, 1); S.energy = HEART[temper] ?? 0.5; Object.assign(S, pick(m)); if (m.weight !== undefined && stage < 3) S.weight = m.weight * (stage === 1 ? 0.45 : 0.75);
  const w = S.weight, e = S.energy, plan = rig.plan; S.tempo = (m.tempo ?? lerp(1.28, 0.74, w) * lerp(0.92, 1.1, e)) * j(0, 0.05) * (stage === 1 ? 1.15 : 1);
  if (m.breath === undefined) S.breath = lerp(0.62, 0.17, Math.pow(w, 0.7)) * lerp(0.85, 1.2, e); if (m.flapHz === undefined) S.flapHz = lerp(5.5, 0.75, Math.pow(w, 0.55)); if (rig.bugwings?.length && m.flapHz === undefined) S.flapHz = 13;
  if (m.stride === undefined) S.stride = lerp(1.06, 0.92, w) * j(8, 0.05); if (m.lift === undefined) S.lift = ({ proud: 1.2, shy: 0.9, calm: 0.92 }[temper] || 1) * j(12); if (m.noGallop === undefined) S.noGallop = w > 0.93; if (m.sway === undefined) S.sway = (rig.sprawl ? 1.5 : 1) * j(16, 0.12); if (m.bounce === undefined) S.bounce = lerp(1.15, 0.8, w) * j(20);
  if (stage < 3) { S.energy = Math.min(1, S.energy + 0.15); S.bounce *= 1.25; S.lift *= 1.15; }
  S.flightless = isFlightless(rec, m) && plan === 'bird'; S.stiff = plan === 'bird' && (m.stiff ?? BLADES.test(String(rec?.animal || '').toLowerCase())); S.slide = m.slide ?? (S.stiff ? 1.7 : 0); /* belly slide above this speed (Froude number) */ if (S.flightless) { S.glide = 0; S.foldIdle = Math.max(S.foldIdle, 0.9); }
  if (m.pose === undefined) S.pose = rig.rearing ? 0 : 1; S.feather = !!S.feather; S.slump = m.slump ?? /tortoise|turtle|snail|sloth|hermit/.test(String(rec?.animal || '').toLowerCase()); /* what carries a house or a garden sinks down flat, it does not roll over */ S.outstretched ??= plan === 'bird' && rig.neck.length > 2 && !foldsNeck(rec); /* crane, swan and flamingo fly with a long straight neck, pelicans and herons fold it */ S.leather = !S.feather && (plan !== 'bird' || /\bbats?\b|pterosaur|glider|wyvern|dragon|draco/.test(String(rec?.animal || '').toLowerCase())); // wings of skin close like an umbrella, wings of feathers like a fan
  const kind = ['swimmer', 'flipper', 'tentacle', 'float'].includes(plan) ? 'swim' : plan, bag = IDLES[kind] || IDLES.quad; S.idles = list(m.idles || bag[temper] || bag.calm).filter((n) => !(n === 'wings' || n === 'ruffle') || (rig.wings.length && !S.stiff)); if (m.idle) S.sig = '=' + m.idle; if (m.attack) S.attack = '=' + m.attack; S.acts = m.acts || {}; S.stand = keys(m.stand); S.carry = keys(m.carry); S.ready = keys(m.ready); return trueSize(S, m, metres, was);
}
/** "np.2 tp-.3" as a list of [channel, value]: a posture that is always held (stand), held while moving (carry) or held in a fight (ready). */
function keys(t) { return String(t || '').split(/\s+/).filter(Boolean).map((w) => { const q = /^([A-Za-z]+?)(-?[\d.]+)$/.exec(w); return [q[1], +q[2]]; }); }
function pick(m) { const o = {}; for (const k of Object.keys(DEFAULTS)) if (m[k] !== undefined) o[k] = m[k]; if (m.energy !== undefined) o.energy = m.energy; return o; }

const foldsNeck = (rec) => /pelican|heron|egret|bittern/.test(String(rec?.animal || '').toLowerCase());
