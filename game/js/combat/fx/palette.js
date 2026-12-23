// Colours of the twelve classes as used by effects. main = body colour, hot = bright heart, deep = shaded side, ink = smoke / dust / mist, acc = second accent.
import * as THREE from 'three';
export const CLASSES = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'dark', 'light', 'poison'];
export const IDX = Object.fromEntries(CLASSES.map((c, i) => [c, i]));
const RAW = {
  fire: { main: '#ff4a0c', hot: '#ffb03a', deep: '#a3160a', ink: '#33120e', acc: '#ff8a1e' },
  water: { main: '#1d8fd6', hot: '#c4f4ff', deep: '#0a4690', ink: '#9fd3e8', acc: '#3fdbe4' },
  ice: { main: '#7ccbf7', hot: '#f0fbff', deep: '#3b7fd0', ink: '#cfe8f7', acc: '#b7acff' },
  earth: { main: '#b0733a', hot: '#ffd592', deep: '#5d4028', ink: '#a98c68', acc: '#e2a45a' },
  leaf: { main: '#4cae35', hot: '#dcff86', deep: '#1d6330', ink: '#8fc06a', acc: '#ffd658' },
  magic: { main: '#8a4aff', hot: '#ffd873', deep: '#3c1aa8', ink: '#6d4fc0', acc: '#e0a6ff' },
  sky: { main: '#78b6ff', hot: '#f7fbff', deep: '#3d78cf', ink: '#dfeaf6', acc: '#ffeeb0' },
  electric: { main: '#ffbf12', hot: '#fff3b4', deep: '#3a6cff', ink: '#5a6cb0', acc: '#7fd8ff' },
  fairy: { main: '#ff78b8', hot: '#fff0c4', deep: '#c43c8e', ink: '#ffc4e0', acc: '#c8a2ff' },
  dark: { main: '#4433a6', hot: '#d3dcff', deep: '#0b0820', ink: '#151033', acc: '#957cff' },
  light: { main: '#ffb52e', hot: '#fff3cf', deep: '#e07f14', ink: '#fff0c8', acc: '#ffe39a' },
  poison: { main: '#8fcf16', hot: '#e8ff8c', deep: '#521a94', ink: '#7a4fa8', acc: '#b25aff' },
};
/** creatures whose power has its own light inside the class: the wolf cool moonlight, the bat ruby */
const OWN = {
  dark_01: { main: '#3a39a0', hot: '#d2f3ff', deep: '#080a22', acc: '#7f86ff' },
  dark_02: { main: '#8c1238', hot: '#ff8d86', deep: '#19040f', acc: '#ff2e55', echo: true }, // no moon: her heart and her voice
};
const c = new THREE.Color();
export const PAL = {};
for (const k of CLASSES) { PAL[k] = {}; for (const [n, h] of Object.entries(RAW[k])) { c.set(h); PAL[k][n] = [c.r, c.g, c.b]; } }
for (const k in OWN) for (const n in OWN[k]) { if (typeof OWN[k][n] !== 'string') continue; c.set(OWN[k][n]); OWN[k][n] = [c.r, c.g, c.b]; }
export const ownPal = (id) => OWN[id] || null;
export const pal = (cls) => PAL[cls] || PAL.light;
/** colour by name times a brightness, as a fresh array: used when presets are built, never per frame */
export const tint = (cls, name, m = 1) => { const p = pal(cls)[name] || pal(cls).main; return [p[0] * m, p[1] * m, p[2] * m]; };
