// The four building styles and their colours. A style is a set of surfaces from the places kit, so a house and a village share one material.
import { S, mix } from '../world/places/kit/layers.js';

const leaf = (c, j = .16, l = 'leaves') => S(l, c, { kind: 'leaf', jit: j });
// Window panes that are always lit in the evening (the shader leaves some windows dark for cities; a home should glow).
const LIT = [0, 1, 2, 5, 7];
export const paneOf = (K, i) => ({ ...K.glass, ph: LIT[i % LIT.length] });

const base = (o) => ({
  metal: S('metal', '#5d5a58'), brass: S('gold', '#d9a94a'), gold: S('gold', '#e8b84a'), rope: S('cloth', '#c9ac7c'), light: '#ffb35c', lampGlass: S('plaster', '#ffd58a', { glow: 'lamp', power: 1.5 }), ember: S('basalt', '#ff8a3a', { glow: 'flame', power: 1.6 }),
  glass: S('window', '#8fb0c6', { glow: 'window', power: .85, raw: true }), inGlass: S('window', '#5a7286', { raw: true }), dirt: S('dirt', '#6b4d36'), rock: S('rock', '#a39a8c'), leaf: leaf('#86a84a'), flower: leaf('#ffb0c4', .1, 'blossom'), moss: S('moss', '#7f9a4c'), hay: S('thatch', '#dcb964'), linen: S('cloth', '#f3ead6'), water: S('ice', '#6fc3dc'), ...o,
});
const T = (wall, beam, roof, o = {}) => base({ wall: S('plaster', wall), inner: S('plaster', mix(wall, '#fff6e4', .35)), beam: S('wood', beam), wood: S('plank', mix(beam, '#c08a58', .45)), floor: S('deck', mix(beam, '#d09a62', .6)), under: S('plank', mix(beam, '#b98557', .4)), foot: S('cobble', '#b3a794'), step: S('ashlar', '#c4b8a2'), trim: S('wood', mix(beam, '#a5764c', .35)), roof: S(o.roofLayer || 'tile', roof), ridge: S(o.roofLayer || 'tile', mix(roof, '#3a2620', .22)), fascia: S('wood', mix(beam, '#2e2019', .1)), door: S('plank', o.door || '#4f7f78'), shutter: S('plank', o.shutter || o.door || '#4f7f78'), shutter2: S('wood', mix(o.shutter || o.door || '#4f7f78', '#1d2a28', .3)), cloth: S('cloth', o.cloth || '#c9523c'), cloth2: S('cloth', '#f1e4c8'), rail: 'wood', ...o.x });
const ST = (wall, trim, roof, o = {}) => base({ wall: S(o.wl || 'ashlar', wall), inner: S('plaster', mix(wall, '#fff4e0', .6)), beam: S('wood', '#6a4c36'), wood: S('plank', '#94683f'), floor: S('paving', mix(wall, '#d8c6a4', .5)), under: S('plank', '#8d6844'), foot: S('cobble', mix(wall, '#8c8378', .5)), step: S('ashlar', trim), trim: S('plaster', trim, { scale: 1.3 }), roof: S('slate', roof), ridge: S('metal', mix(roof, '#4a4c52', .4)), fascia: S('plaster', trim, { scale: 1.3 }), door: S('plank', o.door || '#3f5f86'), shutter: S('plank', o.shutter || '#47688c'), shutter2: S('metal', '#4a4846'), cloth: S('cloth', o.cloth || '#355a8c'), cloth2: S('cloth', '#efe3c8'), rail: 'stone', ...o.x });
const L = (bark, moss, flower, o = {}) => base({ wall: S('bark', bark), inner: S('wood', mix(bark, '#e0ac74', .55)), beam: S('bark', mix(bark, '#3c2a1e', .12)), wood: S('wood', mix(bark, '#c08a58', .5)), floor: S('wood', mix(bark, '#cf9a66', .6), { scale: 1.4 }), under: S('wood', mix(bark, '#a87850', .4)), foot: S('moss', moss), step: S('rock', '#a69a86', { scale: .35 }), trim: S('bark', mix(bark, '#d9b48a', .25)), roof: S('moss', moss, { scale: .8 }), ridge: S('bark', bark), fascia: S('bark', mix(bark, '#2c1f16', .15)), door: S('wood', o.door || '#a96a3c'), shutter: S('wood', mix(bark, '#c08a58', .4)), shutter2: S('bark', bark), leaf: leaf(o.leaf || '#8db04a'), flower: leaf(flower, .1, 'blossom'), cloth: S('cloth', o.cloth || '#7da24a'), cloth2: S('cloth', '#f0e6c4'), light: '#ffc65a', lampGlass: S('plaster', '#ffe08a', { glow: 'lamp', power: 1.7 }), rail: 'root', ...o.x });
const N = (canvas, band, band2, o = {}) => base({ wall: S('cloth', canvas, { scale: 1.3, glow: 'lamp', power: .08 }), inner: S('cloth', mix(canvas, '#fff0d0', .25), { scale: 1.3, glow: 'lamp', power: .06 }), beam: S('wood', '#8a6240'), wood: S('plank', '#a97b4e'), floor: S('deck', '#b98d5c'), under: S('cloth', mix(canvas, '#e8c998', .3), { scale: 1.3, glow: 'lamp', power: .07 }), foot: S('plank', '#8f6a45'), step: S('plank', '#a07a50'), trim: S('wood', '#9a7048'), roof: S('cloth', o.roof || canvas, { scale: 1.6, glow: 'lamp', power: .06 }), ridge: S('cloth', band), fascia: S('cloth', band), door: S('cloth', band, { scale: 1.2 }), shutter: S('cloth', band), shutter2: S('cloth', band2), cloth: S('cloth', band), cloth2: S('cloth', band2), cloth3: S('cloth', o.third || '#e2a93b'), rail: 'rope', ...o.x });

export const STYLES = {
  timber: { name: 'Timber', say: 'Oak frame, lime plaster, warm tiles', pal: [
    T('#f0e2c4', '#6e4a30', '#b96b4a'), T('#dfe0c4', '#4f392a', '#d0ab62', { roofLayer: 'thatch', door: '#7d4a34', shutter: '#5f7f4c', cloth: '#5f7f4c' }), T('#efcdb4', '#5a3b2c', '#76828c', { roofLayer: 'slate', door: '#3f5a78', shutter: '#4a6888', cloth: '#d08a3c' })] },
  stone: { name: 'Stone', say: 'Cut stone, arches and slate', pal: [
    ST('#dccfb2', '#efe6d0', '#737c86'), ST('#b1ada2', '#d8d2c2', '#7c6a58', { wl: 'cobble', door: '#7a3f32', shutter: '#7a4a38', cloth: '#a5402f' }), ST('#8d8a92', '#cfcad0', '#5f8078', { wl: 'basalt', door: '#c08a3c', shutter: '#5a7d76', cloth: '#d0a13c' })] },
  living: { name: 'Living wood', say: 'Grown, not sawn: trunks, roots and moss', pal: [
    L('#a9835c', '#8aa550', '#ffe09a'), L('#b7a68b', '#8fae72', '#ffb3cf', { door: '#c98a5c', leaf: '#a9bf6a', cloth: '#d987a8' }), L('#8a6850', '#b98a48', '#f2a03c', { door: '#7c4a30', leaf: '#d9822e', cloth: '#c9682c' })] },
  canvas: { name: 'Nomad canvas', say: 'Bright cloth on tall poles, quick to raise', pal: [
    N('#efdcb0', '#b5483a', '#e6b45a'), N('#ead6b4', '#3a5f8c', '#e2a548', { third: '#c65a3a' }), N('#e6cfa2', '#1f7f7c', '#f3e6c6', { third: '#d8703c' })] },
};
export const STYLE_IDS = Object.keys(STYLES);
export const kOf = (style, pal = 0) => { const s = STYLES[style] || STYLES.timber; return s.pal[pal % s.pal.length]; };
export { S, mix, leaf };
