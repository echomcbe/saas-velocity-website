// The shape of the sea. One description, used twice: here in JavaScript for the surfing,
// and written out as GLSL for the graphics card, so what you see is what you ride.
// Distances are metres. The journey runs from the harbour (z = 0) toward -z; u = -z.

const rad = d => (d * Math.PI) / 180;

// Long swells. share = part of the local wave size; pow > 1 sharpens crests and flattens troughs.
const SWELL = [
  { len: 185, dir: 8, share: 0.5, pow: 1.55 },
  { len: 118, dir: -24, share: 0.26, pow: 1.4 },
  { len: 71, dir: 33, share: 0.14, pow: 1.3 },
  { len: 43, dir: -50, share: 0.07, pow: 1.2 },
];
// Small fixed chop.
const CHOP = [
  { len: 19, dir: 15, amp: 0.15 },
  { len: 11.3, dir: -62, amp: 0.06 },
];
const prep = w => {
  const k = (2 * Math.PI) / w.len;
  return { ...w, kx: k * Math.sin(rad(w.dir)), kz: k * Math.cos(rad(w.dir)), om: Math.sqrt(9.81 * k) * 0.8 };
};
export const swell = SWELL.map(prep), chop = CHOP.map(prep);

// How big the waves are along the way: [u, metres]. They ease off around each lighthouse.
export const SIZE = [
  [-500, 0.4], [40, 0.8], [260, 8], [1000, 10.5], [1440, 5], [1620, 6], [2000, 13], [2900, 14], [3240, 6],
  [3440, 7], [3900, 17], [4900, 18], [5240, 7], [5460, 8], [5950, 23], [6900, 27], [7260, 9], [7480, 10],
  [7900, 19], [8700, 17], [9150, 6], [9900, 5],
];

// The great wave. In the finale it moves; until then it stands behind the last lighthouse.
export const GREAT = { u: 9600, height: 148, front: 112, back: 380 };

const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

export class Sea {
  constructor() {
    this.t = 40;                 // sea time. It does not move unless something moves it.
    this.greatZ = -GREAT.u;
    this.greatH = GREAT.height;
    this.scale = 1;              // the finale calms the swell with this
  }

  size(z) {
    const u = -z;
    let a = SIZE[0][1];
    for (let i = 1; i < SIZE.length; i++) {
      if (u <= SIZE[i - 1][0]) break;
      a += (SIZE[i][1] - SIZE[i - 1][1]) * smooth(SIZE[i - 1][0], SIZE[i][0], u);
    }
    return a * this.scale;
  }

  height(x, z, t = this.t) {
    const a = this.size(z);
    let h = 0;
    for (const w of swell) h += a * w.share * (2 * Math.pow(0.5 + 0.5 * Math.sin(w.kx * x + w.kz * z - w.om * t), w.pow) - 0.85);
    for (const w of chop) h += w.amp * Math.sin(w.kx * x + w.kz * z - w.om * t);
    return h + this.great(z, x);
  }

  great(z, x) {
    if (this.greatH <= 0) return 0;
    const bow = x * x * 0.00012;                         // the crest bends away at the sides
    const d = z - (this.greatZ - bow);
    const w = d > 0 ? GREAT.front : GREAT.back;
    return this.greatH * Math.exp(-(d * d) / (w * w));
  }

  // Unit surface normal, by small differences.
  normal(x, z, out = {}) {
    const e = 0.4;
    const dx = (this.height(x + e, z) - this.height(x - e, z)) / (2 * e);
    const dz = (this.height(x, z + e) - this.height(x, z - e)) / (2 * e);
    const l = 1 / Math.hypot(dx, 1, dz);
    out.x = -dx * l; out.y = l; out.z = -dz * l;
    return out;
  }
}

// ---- The same thing for the graphics card ----
const f = n => { const s = Number(n.toPrecision(9)).toString(); return /[.e]/.test(s) ? s : s + '.0'; };
export const seaGLSL = `
uniform float uSeaT, uGreatZ, uGreatH, uSeaScale;
float seaSize(float z) {
  float u = -z, a = ${f(SIZE[0][1])};
${SIZE.slice(1).map((p, i) => `  a += ${f(p[1] - SIZE[i][1])} * smoothstep(${f(SIZE[i][0])}, ${f(p[0])}, u);`).join('\n')}
  return a * uSeaScale;
}
// x: height, yz: slope along x and z
vec3 seaAt(vec2 p, float a) {
  vec3 r = vec3(0.0); float ph, s, b;
${swell.map(w => `  ph = ${f(w.kx)} * p.x + ${f(w.kz)} * p.y - ${f(w.om)} * uSeaT; b = max(0.5 + 0.5 * sin(ph), 1e-4);
  s = pow(b, ${f(w.pow - 1)});
  r += a * ${f(w.share)} * vec3(2.0 * s * b - 0.85, vec2(${f(w.kx)}, ${f(w.kz)}) * ${f(w.pow)} * s * cos(ph));`).join('\n')}
${chop.map(w => `  ph = ${f(w.kx)} * p.x + ${f(w.kz)} * p.y - ${f(w.om)} * uSeaT;
  r += ${f(w.amp)} * vec3(sin(ph), vec2(${f(w.kx)}, ${f(w.kz)}) * cos(ph));`).join('\n')}
  if (uGreatH > 0.0) {
    float d = p.y - (uGreatZ - p.x * p.x * 0.00012), w = d > 0.0 ? ${f(GREAT.front)} : ${f(GREAT.back)};
    float g = uGreatH * exp(-d * d / (w * w)), gd = -2.0 * d / (w * w) * g;
    r += vec3(g, gd * p.x * 0.00024, gd);
  }
  return r;
}
`;
