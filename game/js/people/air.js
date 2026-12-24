// Thin air: over the stair of free stones above Starisle nothing flies. From FROM metres on wings and glider carry less and less, at TO nothing at all:
// whoever is up there on wings sinks back gently (never faster than SINK), the wings beat harder, the wind goes quiet and you hear yourself breathe. On foot nothing changes.
//   carry(x, y, z) -> 1 = the air carries as everywhere else, 0 = not at all.      There is no ceiling anywhere else.
// Middle and radii of the circle come from world/deep.js, the same file that makes the sky black up there.
import { STAIR } from '../world/deep.js';
import { clamp, lerp, smooth, damp } from '../util.js';

export const FROM = 470, TO = 500, SINK = 6; // metres above the sea; SINK in metres a second
export const carry = (x, y, z) => { if (y <= FROM) return 1; const d = Math.hypot(x - STAIR.x, z - STAIR.z); if (d >= STAIR.gone) return 1; return 1 - smooth(FROM, TO, y) * (1 - smooth(lerp(STAIR.full, STAIR.gone - 25, clamp((y - TO) / 40)), STAIR.gone, d)); }; // above TO the edge gets steep, or one could climb round the outside
/** What is left of a wish to climb or sink (metres a second) in this air: climbing fades, sinking comes. A dive on purpose stays a dive. */
export const inAir = (vy, k) => (k >= 1 ? vy : vy > 0 ? vy * k - SINK * (1 - k) : Math.min(vy, -SINK * (1 - k)));

export class Air {
  constructor(g, p) { this.g = g; this.p = p; this.k = 1; this.thin = 0; this.told = false; this.next = 0; this.quiet = 1; this.breaths = 0; }
  /** Before the body moves: how much the air carries here. */
  look() { const P = this.p.pos; return (this.k = carry(P.x, P.y, P.z)); }
  /** After it moved: what you see and hear of it. */
  feel(dt) {
    const p = this.p, g = this.g, up = p.state === 'fly' || p.state === 'glide'; this.thin = damp(this.thin, up ? 1 - this.k : 0, up ? 3 : 2, dt); if (this.thin < 0.004) this.thin = 0; const n = this.thin;
    const b = p.mode === 'creature' ? p.body : null, w = b?.view?.anim?.wings; if (n && w?.need !== undefined && p.state === 'fly') w.need = Math.max(w.need, lerp(0.6, 1.35, n)); // deeper and faster strokes that find nothing to push against
    const q = Math.round(lerp(1, 0.22, n) * 20) / 20; if (q !== this.quiet) { this.quiet = q; if (g.audio?.on) g.audio.mixer?.hold?.('amb', q); }
    if (n < 0.3) { this.next = 0.4; return; } if (up && !this.told) { this.told = true; g.ui?.toast?.('The air is too thin for wings', { icon: 'c-sky' }); }
    if (g.paused || (this.next -= dt) > 0) return; const size = b?.size || 1.7; this.next = lerp(2.9, 1.7, n) * clamp(Math.pow(size / 1.7, 0.3), 0.8, 1.9); this.breaths++; this.breath(n, size);
  }
  /** One breath, in and out: drawn once, played low for the big and high for the small. */
  breath(n, size) {
    const S = this.g.audio, c = S?.ctx, to = S?.mixer?.bus?.sfx; if (!S?.on || !c || !to) return;
    if (!this.buf) {
      const R = c.sampleRate, L = Math.floor(R * 1.5), B = (this.buf = c.createBuffer(1, L, R)), d = B.getChannelData(0); let a = 0, z = 0;
      for (let i = 0; i < L; i++) { const t = i / R, out = t >= 0.55, u = out ? (t - 0.68) / 0.82 : t / 0.55, e = u < 0 ? 0 : Math.sin(Math.PI * Math.pow(u, out ? 0.55 : 1.5)) * (out ? 1 : 0.75); a += (out ? lerp(0.2, 0.09, clamp(u)) : 0.24) * (Math.random() * 2 - 1 - a); z += 0.035 * (a - z); d[i] = (a - z) * e; }
    }
    const s = c.createBufferSource(), v = c.createGain(); s.buffer = this.buf; s.playbackRate.value = clamp(Math.pow(1.7 / size, 0.35), 0.55, 1.35) * (0.95 + Math.random() * 0.1); v.gain.value = 0.85 * n; s.connect(v); v.connect(to); s.onended = () => { s.disconnect(); v.disconnect(); }; s.start();
  }
}
