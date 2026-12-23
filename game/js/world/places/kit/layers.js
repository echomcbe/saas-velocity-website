// The painted surfaces every building shares. One texture array, one material: a whole city is a handful of draw calls.
// name: [index, size in metres of one repeat, base roughness, metal 0..1, sky reflection 0..1]
export const LAYERS = {
  plaster: [0, 5, .92, 0, 0], ashlar: [1, 4, .86, 0, 0], cobble: [2, 3, .85, 0, .03], brick: [3, 2.4, .88, 0, 0],
  plank: [4, 2.4, .8, 0, 0], wood: [5, 2, .74, 0, .03], tile: [6, 2.4, .62, 0, .1], slate: [7, 3, .7, 0, .08],
  thatch: [8, 3, .97, 0, 0], plate: [9, 4, .5, .55, .22], metal: [10, 3, .42, .7, .35], marble: [11, 6, .3, 0, .16],
  paving: [12, 5, .82, 0, .04], ice: [13, 7, .16, 0, .5], cloth: [14, 1.2, .95, 0, 0], basalt: [15, 6, .68, 0, .1],
  adobe: [16, 6, .96, 0, 0], bark: [17, 3, .93, 0, 0], relief: [18, 4, .8, 0, 0], window: [19, 1, .16, 0, .7],
  shell: [20, 3, .34, 0, .3], snow: [21, 9, .78, 0, .05], moss: [22, 4, .98, 0, 0], gold: [23, 2.4, .32, .8, .45],
  leaves: [24, 1, .8, 0, 0], blossom: [25, 1, .85, 0, 0], frond: [26, 1, .75, 0, 0], tuft: [27, 1, .85, 0, 0],
  mosaic: [28, 2.4, .4, 0, .15], deck: [29, 2.8, .82, 0, .02], rock: [30, 11, .92, 0, 0], dirt: [31, 7, .97, 0, 0],
};
export const NLAYERS = 32;
// How a surface glows. Strength is a separate number.
export const GLOW = { none: 0, window: 1, lamp: 2, neon: 3, seam: 4, gate: 5, pulse: 6, flame: 7 };
const hex = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
/** A surface: S('brick', '#aa5540', {scale, glow:'neon', power:2, jit:.06, kind:'leaf'|'glow'|'water', sway}) */
export function S(layer, color, o = {}) {
  const L = LAYERS[layer]; if (!L) throw new Error('no surface ' + layer);
  return { layer, l: L[0], c: typeof color === 'string' ? hex(color) : color, us: 1 / (L[1] * (o.scale || 1)), k: GLOW[o.glow || 'none'], p: Math.min(255, Math.round((o.power ?? (o.glow ? 1 : 0)) * 32)), j: o.jit ?? .05, kind: o.kind || 'solid', sway: o.sway || 0, raw: !!o.raw, ph: o.ph ?? -1 };
}
export const mix = (a, b, t) => { const A = typeof a === 'string' ? hex(a) : a, C = typeof b === 'string' ? hex(b) : b; return [A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t, A[2] + (C[2] - A[2]) * t]; };
