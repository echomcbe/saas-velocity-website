// The look of the interface: enamel over engine-turned metal, plaques with scooped corners and beads, and the medallion every creature sits in.
// Everything is drawn once at the start and handed to the style sheet as pictures, so the page itself stays light.
import { sprite, icon } from './icons.js';

const TAU = Math.PI * 2, tri = (a) => (2 / Math.PI) * Math.asin(Math.sin(a));
export const CLASSES = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'poison', 'dark', 'light'];

// ---------- colour ----------
export const rgb = (h) => { const n = parseInt(String(h).slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
export const hex = (c) => '#' + c.map((v) => Math.round(Math.min(255, Math.max(0, v))).toString(16).padStart(2, '0')).join('');
export const mix = (a, b, t) => { const p = rgb(a), q = rgb(b); return hex(p.map((v, i) => v + (q[i] - v) * t)); };
const lum = (h) => { const [r, g, b] = rgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
export const contrast = (a, b) => { const x = lum(a) + 0.05, y = lum(b) + 0.05; return x > y ? x / y : y / x; };
const readable = (c, on, need = 5.2) => { let t = 0, k = c; while (contrast(k, on) < need && t < 1) { t += 0.06; k = mix(c, '#ffffff', t); } return k; };
export const VELVET = '#17131f';

// ---------- engine turning: one rosette for each class ----------
// Returns a list of closed curves as point functions of (angle) -> radius, or draws rays and tilted rings.
export function rosette(x, cls, cx, cy, R, o = {}) {
  const n = o.lines || 22, w = o.width || 1, step = o.step || 3; x.lineWidth = w;
  const curve = (fn, ox = 0, oy = 0) => { x.beginPath(); for (let d = 0; d <= 360; d += step) { const a = d / 360 * TAU - Math.PI / 2, r = fn(a + Math.PI / 2); d ? x.lineTo(cx + ox + Math.cos(a) * r, cy + oy + Math.sin(a) * r) : x.moveTo(cx + ox + Math.cos(a) * r, cy + oy + Math.sin(a) * r); } x.stroke(); };
  for (let i = 1; i <= n; i++) {
    const k = i / n, r = R * k, odd = i % 2 ? Math.PI : 0;
    switch (cls) {
      case 'fire': curve((a) => r * (1 + 0.10 * Math.sin(9 * a + k * 8))); break;
      case 'water': curve((a) => r + R * 0.026 * Math.sin(12 * a + odd)); break;
      case 'ice': curve((a) => { const m = ((a + (i % 2 ? Math.PI / 6 : 0)) % (Math.PI / 3)) - Math.PI / 6; return r * 0.88 / Math.cos(m); }); break;
      case 'earth': curve((a) => r * (1 + 0.055 * tri(8 * a + odd)) + 0.02 * R * tri(24 * a)); break;
      case 'leaf': curve((a) => r * (0.86 + 0.18 * Math.abs(Math.sin(3 * a + (i % 2 ? Math.PI / 2 : 0))))); break;
      case 'magic': { x.beginPath(); x.ellipse(cx, cy, R, R * 0.36, i / n * Math.PI, 0, TAU); x.stroke(); break; }
      case 'sky': curve((a) => r * (1 + 0.08 * Math.sin(6 * a + k * 15))); break;
      case 'electric': curve((a) => r * (1 + 0.075 * tri(15 * a + odd))); break;
      case 'fairy': curve((a) => r * (0.9 + 0.13 * Math.cos(5 * a) + 0.035 * Math.cos(10 * a + odd))); break;
      case 'dark': curve(() => r, (1 - k) * R * 0.34, -(1 - k) * R * 0.26); break;
      case 'light': { const a = i / n * TAU; for (let j = 0; j < 4; j++) { const b = a + j * TAU / n / 4, q = j ? 0.36 + j * 0.06 : 0.2; x.beginPath(); x.moveTo(cx + Math.cos(b) * R * q, cy + Math.sin(b) * R * q); x.lineTo(cx + Math.cos(b) * R, cy + Math.sin(b) * R); x.stroke(); } if (i % 4 === 0) curve(() => r); break; }
      case 'poison': curve((a) => r * (0.88 + 0.15 * Math.cos(3 * a) * k + 0.05 * Math.sin(12 * a + odd))); break;
      case 'myth': for (let j = 0; j < 12; j++) { const a = j * TAU / 12 - TAU / 4 + k * 0.5; x.beginPath(); x.arc(cx, cy, r, a + 0.07, a + TAU / 12 - 0.07); x.stroke(); } break;
      default: curve((a) => r * (1 + 0.05 * Math.sin(12 * a + odd)));
    }
  }
}
const canvas = (w, h = w) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const url = (c) => new Promise((ok) => c.toBlob((b) => ok(`url("${URL.createObjectURL(b)}")`), 'image/png'));

function enamel(cls, a, b, S = 256) { // glassy colour poured over turned metal
  const c = canvas(S), x = c.getContext('2d'), h = S / 2, deep = mix(a, '#0d0714', 0.72), mid = mix(a, '#1a0d24', 0.34); x.beginPath(); x.arc(h, h, h, 0, TAU); x.clip();
  let g = x.createRadialGradient(h, h * 0.92, S * 0.04, h, h, h); g.addColorStop(0, mix(a, b, 0.32)); g.addColorStop(0.42, mix(a, mid, 0.35)); g.addColorStop(0.8, mid); g.addColorStop(1, deep); x.fillStyle = g; x.fillRect(0, 0, S, S);
  x.strokeStyle = deep; x.globalAlpha = 0.34; rosette(x, cls, h + 0.8, h + 1.4, h * 1.06, { lines: 19, width: S / 190 }); x.strokeStyle = mix(a, '#ffffff', 0.72); x.globalAlpha = 0.30; rosette(x, cls, h, h, h * 1.06, { lines: 19, width: S / 230 });
  x.globalAlpha = 1; g = x.createRadialGradient(h, h, h * 0.62, h, h, h); g.addColorStop(0, 'rgba(10,5,16,0)'); g.addColorStop(1, 'rgba(10,5,16,.62)'); x.fillStyle = g; x.fillRect(0, 0, S, S);
  g = x.createLinearGradient(0, 0, 0, S * 0.56); g.addColorStop(0, 'rgba(255,255,255,.40)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.beginPath(); x.ellipse(h, S * 0.24, S * 0.36, S * 0.19, 0, 0, TAU); x.fill(); return c;
}
function backdrop(cls, col, S = 1100) { const c = canvas(S), x = c.getContext('2d'); x.strokeStyle = col; rosette(x, cls, S / 2, S / 2, S * 0.485, { lines: 34, width: 1.5, step: 1.5 }); x.globalCompositeOperation = 'destination-in'; const g = x.createRadialGradient(S / 2, S / 2, S * 0.05, S / 2, S / 2, S / 2); g.addColorStop(0, 'rgba(0,0,0,.5)'); g.addColorStop(0.55, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,.12)'); x.fillStyle = g; x.fillRect(0, 0, S, S); return c; }

// A plate with scooped corners, a fine double line and a bead in each corner; stretched as a nine-part border.
export function plaque({ fill, line, inner, bead, w = 1.3 }) {
  const r = 9, e = 2.5, p = (i, q) => `M${i + q} ${i}H${72 - i - q}A${q} ${q} 0 0 0 ${72 - i} ${i + q}V${72 - i - q}A${q} ${q} 0 0 0 ${72 - i - q} ${72 - i}H${i + q}A${q} ${q} 0 0 0 ${i} ${72 - i - q}V${i + q}A${q} ${q} 0 0 0 ${i + q} ${i}Z`, dots = [[e + 2, e + 2], [70 - e, e + 2], [e + 2, 70 - e], [70 - e, 70 - e]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="2.1" fill="${bead}"/>`).join('');
  return `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" viewBox="0 0 72 72"><path d="${p(e, r)}" fill="${fill}" stroke="${line}" stroke-width="${w}"/>${inner ? `<path d="${p(e + 3.4, r)}" fill="none" stroke="${inner}" stroke-width=".9"/>` : ''}${bead ? dots : ''}</svg>`)}")`;
}

// ---------- everything the style sheet needs ----------
export async function dress(root, classes) {
  root.append(sprite()); const v = [], rule = [], gold = '#e8d6ae', M = '#a8946a';
  v.push(['pl', plaque({ fill: 'rgba(35,28,46,.96)', line: M, inner: 'rgba(232,214,174,.16)', bead: gold })], ['pl-lit', plaque({ fill: '#33283f', line: '#fff1cf', inner: 'rgba(255,241,207,.34)', bead: '#fff6e0', w: 1.8 })], ['pl-ink', plaque({ fill: 'rgba(20,15,28,.86)', line: 'rgba(168,148,106,.75)', bead: gold })], ['pl-low', plaque({ fill: 'rgba(16,12,22,.72)', line: 'rgba(168,148,106,.38)', bead: '' })], ['pl-gold', plaque({ fill: '#e8d6ae', line: '#fff8e6', inner: 'rgba(60,40,20,.34)', bead: '#fff8e6', w: 1.6 })]);
  const jobs = []; for (const id of [...CLASSES, 'myth', 'none']) {
    const c = classes[id] || { color: id === 'none' ? '#9a8a78' : '#c8a060', color2: '#fff2d0' }, a = c.color, b = c.color2, text = readable(a, '#2a2136'), deep = mix(a, '#120c1a', 0.7);
    jobs.push(Promise.all([url(enamel(id, a, b)), url(backdrop(id, mix(a, '#ffffff', 0.25)))]).then(([m, d]) => { v.push([`en-${id}`, m], [`bk-${id}`, d]); }));
    v.push([`pl-${id}`, plaque({ fill: mix(a, '#17101f', 0.80), line: mix(a, '#fff0d0', 0.35), inner: mix(a, '#17101f', 0.5), bead: mix(a, '#ffffff', 0.5), w: 1.6 })]);
    rule.push(`[data-cls=${id}]{--c:${a};--c2:${b};--ct:${text};--cd:${deep};--cl:${mix(a, '#ffffff', 0.45)};--en:var(--en-${id});--bk:var(--bk-${id});--plc:var(--pl-${id})}`);
  }
  await Promise.all(jobs); const st = document.createElement('style'); st.textContent = `#ui{${v.map(([k, x]) => `--${k}:${x}`).join(';')}}${rule.join('')}`; document.head.append(st);
}

// ---------- pieces of page used everywhere ----------
const C = 2 * Math.PI * 46;
/** A gauge that runs round a medallion. from and span in degrees, clockwise from the top. */
export const arc = (name, { from = 0, span = 360, w = 5, r = 46 } = {}) => { const len = 2 * Math.PI * r * span / 360; return `<svg class="arc a-${name}" viewBox="0 0 100 100" aria-hidden="true"><g transform="rotate(${from - 90} 50 50)"><circle class="ab" cx="50" cy="50" r="${r}" stroke-width="${w}" stroke-dasharray="${len} 999"/><circle class="af" cx="50" cy="50" r="${r}" stroke-width="${w}" stroke-dasharray="${len} 999" data-len="${len}"/></g></svg>`; };
export const setArc = (node, t) => { const f = node._f || (node._f = node.querySelector('.af')), l = f._l || (f._l = +f.dataset.len), k = Math.round(Math.min(1, Math.max(0, t)) * 400) / 400; if (f._v !== k) { f._v = k; f.setAttribute('stroke-dasharray', `${(l * k).toFixed(2)} 999`); f.style.opacity = k > 0.002 ? 1 : 0; } };
/** The medallion: enamel in the colours of a class with a sign or a picture on it. */
export const medal = (cls, inner = '', more = '') => `<span class="medal ${more}" data-cls="${cls || 'none'}"><span class="en"></span><span class="in">${inner}</span><span class="rim"></span></span>`;
export const emblem = (cls, more = '') => `<span class="emblem ${more}" data-cls="${cls}">${icon('c-' + cls)}</span>`;
/** The great ring in twelve colours: the mark of the game, also used while waiting. */
export function twelve(classes, o = {}) {
  const r = o.r || 40, w = o.w || 9, gap = o.gap ?? 5, out = []; CLASSES.forEach((id, i) => { const a0 = (i * 30 - 90 + gap / 2) * Math.PI / 180, a1 = ((i + 1) * 30 - 90 - gap / 2) * Math.PI / 180, R = r + w / 2, q = r - w / 2, p = (a, k) => `${(50 + Math.cos(a) * k).toFixed(2)} ${(50 + Math.sin(a) * k).toFixed(2)}`; out.push(`<path class="seg" data-i="${i}" data-c="${id}" style="--i:${i}" fill="${classes[id]?.color || '#ccc'}" d="M${p(a0, R)}A${R} ${R} 0 0 1 ${p(a1, R)}L${p(a1, q)}A${q} ${q} 0 0 0 ${p(a0, q)}Z"/>`); });
  return `<svg class="twelve ${o.cls || ''}" viewBox="0 0 100 100" aria-hidden="true">${out.join('')}${o.lines ? `<circle cx="50" cy="50" r="${r + w / 2 + 1.6}" fill="none" stroke="#e8d6ae" stroke-width=".7"/><circle cx="50" cy="50" r="${r - w / 2 - 1.6}" fill="none" stroke="#e8d6ae" stroke-width=".7"/>` : ''}</svg>`;
}
export const TOP = C;
