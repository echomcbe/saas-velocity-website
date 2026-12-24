// The page of the First Ring in the book: a circle of horn with twelve signs, and the 168 rings inside. (The body that slowly shows in it is still to come.)
import { icon } from './icons.js';

/** Once round the great circle. Fourteen rings each. */
export const ROUND = ['fire', 'earth', 'light', 'electric', 'poison', 'leaf', 'water', 'ice', 'sky', 'dark', 'magic', 'fairy'];

const O = [205, 190, 165], N = [192, 186, 118], TAU = Math.PI * 2, at = (c, a, r = c[2]) => [c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r], n1 = (v) => v.toFixed(1), pt = (p) => `${n1(p[0])} ${n1(p[1])}`;
let art = null;
function draw(classes) {
  let q = 7; const rnd = () => (q = (q * 1103 + 12345) % 99991) / 99991, color = (k) => classes?.[k]?.color || '#e9dcc0', grain = [], cuts = [], signs = [], rings = [];
  for (let i = 0; i < 190; i++) { // growth lines: it was grown, not made
    const a = i / 190 * TAU, k = rnd(), from = rnd() < 0.6 ? 0 : 0.35 * rnd(), to = 0.55 + 0.45 * k, p = at(N, a), o = at(O, a + 0.035), mix = (t) => [p[0] + (o[0] - p[0]) * t, p[1] + (o[1] - p[1]) * t], m = at([(O[0] + N[0]) / 2, (O[1] + N[1]) / 2, 0], a + 0.05, (O[2] + N[2]) / 2); grain.push(`M${pt(mix(from))}Q${pt(m)} ${pt(mix(to))}`);
  }
  ROUND.forEach((k, i) => {
    const a = i / 12 * TAU - TAU / 4, b = a + TAU / 24, p = at([198, 188, 0], a, 142); cuts.push(`M${pt(at(N, b))}L${pt(at(O, b + 0.03))}M${pt(at(N, b + 0.022))}L${pt(at(O, b + 0.05))}`);
    signs.push(`<g style="color:${color(k)};--i:${i}"><circle cx="${n1(p[0])}" cy="${n1(p[1])}" r="17" fill="#171022" opacity=".82"/><svg x="${n1(p[0] - 12)}" y="${n1(p[1] - 12)}" width="24" height="24" viewBox="0 0 48 48"><use href="#i-c-${k}"/></svg></g>`);
    for (let j = 0; j < 14; j++) { const c = a - TAU / 24 + (j + 0.5) / 14 * TAU / 12, w = at(N, c, 102); rings.push(`<ellipse cx="${n1(w[0])}" cy="${n1(w[1])}" rx="2.300" ry="6" transform="rotate(${n1(c * 360 / TAU + 90)} ${pt(w)})" stroke="${color(k)}"/>`); }
  });
  const stone = [[30, 40, 11, 20], [424, 210, 9, -30], [8, 250, 14, 8], [392, 34, 8, 60], [60, 392, 9, -12], [250, 432, 7, 34], [6, 128, 6, 44]].map(([x, y, r, t]) => `<path transform="translate(${x} ${y}) rotate(${t})" d="M${-r} ${r * 0.5}L${-r * 0.7} ${-r * 0.7}L${r * 0.3} ${-r}L${r} ${-r * 0.2}L${r * 0.6} ${r * 0.8}Z"/>`).join('');
  return `<svg class="lr" viewBox="-10 0 460 470" aria-hidden="true"><defs><radialGradient id="lrh" cx=".32" cy=".24" r=".95"><stop offset="0" stop-color="#f2e8d0"/><stop offset=".5" stop-color="#b9ab95"/><stop offset="1" stop-color="#4a4058"/></radialGradient><linearGradient id="lrl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9bca6"/><stop offset=".34" stop-color="#6b5f7c"/><stop offset="1" stop-color="#2a2140"/></linearGradient></defs>
    <g class="lr-st" fill="#6d6280">${stone}</g>
    <path d="M${O[0] - O[2]} ${O[1]}A${O[2]} ${O[2]} 0 1 1 ${O[0] + O[2]} ${O[1]}A${O[2]} ${O[2]} 0 1 1 ${O[0] - O[2]} ${O[1]}ZM${N[0] - N[2]} ${N[1]}A${N[2]} ${N[2]} 0 1 0 ${N[0] + N[2]} ${N[1]}A${N[2]} ${N[2]} 0 1 0 ${N[0] - N[2]} ${N[1]}Z" fill="url(#lrh)" fill-rule="evenodd"/>
    <path d="${grain.join('')}" fill="none" stroke="#2a2036" stroke-width="1" opacity=".34"/><path d="${cuts.join('')}" fill="none" stroke="#2a2036" stroke-width="1.500" opacity=".6"/><g class="lr-r" fill="none" stroke-width="1.700">${rings.join('')}</g><g class="lr-s">${signs.join('')}</g></svg>`;
}
/** `over` = it lies over the living picture for a moment and then lets it through. */
export const livingRing = (classes, over = false) => `<div class="first ${over ? 'over' : ''}">${(art ||= draw(classes))}</div>`;
/** The twelve parts for the boss bar. */
export const parts = () => ROUND.map((k, i) => `<i data-cls="${k}" style="--a:${i * 30}deg">${icon('c-' + k)}</i>`).join('');
