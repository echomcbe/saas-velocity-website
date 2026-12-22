import * as THREE from 'three';
import { noise, fbm, eroded, tileNoise, smooth, clamp, lerp, nextFrame } from './util.js';
import { WORLD, LOBES, ALPS, VOLCANO, LAKE, LAGOON, RIVERS, BAY, CITY, WILD, ROADS, SKYGATE } from './layout.js';
import { G, patch, Pass, clipGeometry, CLIP_GLSL } from './gfx.js';

let N = 1024, H = null;
export const flats = [];
for (const k in CITY) flats.push({ ...CITY[k], b: CITY[k].deck ? 50 : 46, skip: k === 'magic' });
for (const k in WILD) for (const w of WILD[k]) if (!w.deck) flats.push({ ...w, b: w.h > 120 ? 30 : 22 });
flats.push({ ...SKYGATE, b: 22 });

const segDist = (x, z, pts) => {
  let best = 1e9;
  for (let i = 0; i < pts.length - 1; i++) {
    const [ax, az] = pts[i], [bx, bz] = pts[i + 1], dx = bx - ax, dz = bz - az;
    const t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz));
    const d = Math.hypot(x - ax - dx * t, z - az - dz * t); if (d < best) best = d;
  }
  return best;
};
export function coast(x, z) {
  let d = 1e9; const k = 130;
  for (const [a, b, r] of LOBES) {
    const e = Math.hypot(x - a, z - b) - r, h = clamp(0.5 + 0.5 * (d - e) / k);
    d = d > 1e8 ? e : lerp(d, e, h) - k * h * (1 - h);
  }
  return d + fbm(x * 0.0032, z * 0.0032, 4) * 95;
}
function rawHeight(x, z) {
  const d = coast(x, z);
  if (d > 260) return -36;
  const inland = smooth(36, -170, d);
  let h = lerp(-36, 2.4, smooth(175, -14, d));
  h += inland * (9 + 17 * fbm(x * 0.0042 + 5, z * 0.0042, 5) + 9);
  if (inland > 0) {
    // Southern-Alps style spine down the west coast, eroded into ridges and gullies
    const wx = x + 60 * noise(x * 0.004, z * 0.004 + 9), wz = z + 60 * noise(x * 0.004 + 7, z * 0.004);
    const dm = segDist(wx, wz, ALPS), mm = Math.exp(-(dm * dm) / 38000);
    if (mm > 0.01) h += smooth(20, -120, d) * mm * (26 + 225 * eroded(x * 0.0047 + 3, z * 0.0047, 9));
    // Mesa country in the south-east
    const ms = smooth(330, 190, Math.hypot(x - 640, z - 520) + 50 * noise(x * 0.01, z * 0.01));
    if (ms > 0) {
      const b = 16 + 92 * clamp(0.5 + 0.9 * fbm(x * 0.0058 + 20, z * 0.0058, 4)), st = 15, q = b / st, fq = q - Math.floor(q);
      h = lerp(h, (Math.floor(q) + smooth(0.72, 0.98, fq)) * st + fq * 2, ms * inland);
    }
    // Northern sea-cliff plateau
    const sp = smooth(230, 185, Math.hypot(x + 10, z + 880) + 46 * fbm(x * 0.012, z * 0.012, 3));
    h += sp * smooth(20, -10, d) * 78;
  }
  // Volcano cone with crater
  const vx = x - VOLCANO[0], vz = z - VOLCANO[1], vr = Math.hypot(vx, vz), va = Math.atan2(vz, vx);
  if (vr < 420) {
    const gully = (noise(va * 5, vr * 0.004) + 0.5 * noise(va * 11, vr * 0.01)) * 16 * smooth(80, 200, vr);
    const cone = 236 * Math.exp(-Math.max(vr - 84, 0) / 128) + gully - 18 * smooth(300, 420, vr);
    let c = Math.max(h, cone);
    if (vr < 84) c = lerp(190, 236 + 6 * noise(va * 4, 2), smooth(56, 82, vr));
    h = lerp(h, c, smooth(420, 330, vr));
  }
  // Water bodies carved to below sea level
  const lr = Math.hypot(x - LAKE[0], z - LAKE[1]) / (LAKE[2] * (1 + 0.16 * noise(x * 0.012, z * 0.012)));
  h = lerp(h, -17, smooth(1.32, 0.72, lr));
  const gr = Math.hypot(x - LAGOON[0], z - LAGOON[1]) / LAGOON[2];
  h = lerp(h, -4.5 + 1.6 * noise(x * 0.03, z * 0.03), smooth(1.25, 0.95, gr + 0.1 * noise(x * 0.015, z * 0.015)));
  h = lerp(h, -9, smooth(BAY[2] + 20, BAY[2] - 40, Math.hypot(x - BAY[0], z - BAY[1])));
  for (const r of RIVERS) {
    const rd = segDist(x + 22 * noise(x * 0.012, z * 0.012), z + 22 * noise(x * 0.012 + 4, z * 0.012), r);
    if (rd < 90) h = lerp(h, -4, smooth(62, 9, rd) * (0.35 + 0.65 * smooth(30, 11, rd)));
  }
  return h;
}

export function height(x, z) {
  const px = clamp(x / WORLD + 0.5, 0, 0.9995) * N - 0.5, pz = clamp(z / WORLD + 0.5, 0, 0.9995) * N - 0.5;
  let i = Math.floor(px), j = Math.floor(pz); const fx = px - i, fz = pz - j;
  i = i < 0 ? 0 : i; j = j < 0 ? 0 : j; const i1 = Math.min(i + 1, N - 1), j1 = Math.min(j + 1, N - 1);
  const a = H[j * N + i], b = H[j * N + i1], c = H[j1 * N + i], d = H[j1 * N + i1];
  return (a + (b - a) * fx) * (1 - fz) + (c + (d - c) * fx) * fz;
}
export function normalAt(x, z, out = new THREE.Vector3()) {
  const e = 1.5; return out.set(height(x - e, z) - height(x + e, z), 2 * e, height(x, z - e) - height(x, z + e)).normalize();
}
export const roadPts = [];

const CN = 1024, c1 = new Uint8Array(CN * CN * 4), c2 = new Uint8Array(CN * CN * 4);
export function ctrl(x, z) {
  const i = clamp(Math.floor((x / WORLD + 0.5) * CN), 0, CN - 1), j = clamp(Math.floor((z / WORLD + 0.5) * CN), 0, CN - 1), k = (j * CN + i) * 4;
  return { forest: c1[k] / 255, volc: c1[k + 1] / 255, mesa: c1[k + 2] / 255, snow: c1[k + 3] / 255, path: c2[k] / 255, magic: c2[k + 1] / 255, dry: c2[k + 2] / 255, sea: c2[k + 3] / 255 };
}

export async function buildTerrain(quality, progress) {
  N = quality.height; H = new Float32Array(N * N);
  const cell = WORLD / N;
  for (let j = 0; j < N; j++) {
    const z = (j + 0.5) * cell - WORLD / 2;
    for (let i = 0; i < N; i++) H[j * N + i] = rawHeight((i + 0.5) * cell - WORLD / 2, z);
    if (j % 48 === 0) { progress(j / N * 0.75, 'Raising the mountains'); await nextFrame(); }
  }
  // Roads: smooth a height profile along each route, then cut or fill the land to match
  const RD = new Float32Array(N * N).fill(1e6), RH = new Float32Array(N * N);
  for (const r of ROADS) {
    const p = r.map((q) => (typeof q === 'string' ? [CITY[q].x, CITY[q].z] : q));
    const curve = new THREE.CatmullRomCurve3(p.map((q) => new THREE.Vector3(q[0], 0, q[1])), false, 'centripetal');
    const len = curve.getLength(), n = Math.ceil(len / 5), pts = curve.getSpacedPoints(n), ph = pts.map((q) => Math.max(1.6, height(q.x, q.z)));
    const end = (q) => { for (const f of flats) if (!f.skip && Math.hypot(q.x - f.x, q.z - f.z) < f.r + 4) return f.h; return null; };
    const fix = pts.map(end); for (let i = 0; i <= n; i++) if (fix[i] !== null) ph[i] = Math.max(1.6, fix[i]);
    const s = Math.max(0.36, Math.abs(ph[n] - ph[0]) / len * 1.3) * len / n;
    for (let k = 0; k < 60; k++) for (let i = 1; i < n; i++) if (fix[i] === null) ph[i] = (ph[i - 1] + ph[i] + ph[i + 1]) / 3;
    for (let k = 0; k < 3; k++) {
      for (let i = 1; i <= n; i++) if (fix[i] === null) ph[i] = clamp(ph[i], ph[i - 1] - s, ph[i - 1] + s);
      for (let i = n - 1; i >= 0; i--) if (fix[i] === null) ph[i] = clamp(ph[i], ph[i + 1] - s, ph[i + 1] + s);
    }
    roadPts.push(pts.map((q, i) => [q.x, q.z, ph[i]]));
    const R = 46;
    for (let q = 0; q < n; q++) {
      const a = pts[q], b = pts[q + 1], dx = b.x - a.x, dz = b.z - a.z, L2 = dx * dx + dz * dz || 1;
      const i0 = Math.max(0, Math.floor((Math.min(a.x, b.x) - R + WORLD / 2) / cell)), i1 = Math.min(N - 1, Math.ceil((Math.max(a.x, b.x) + R + WORLD / 2) / cell));
      const j0 = Math.max(0, Math.floor((Math.min(a.z, b.z) - R + WORLD / 2) / cell)), j1 = Math.min(N - 1, Math.ceil((Math.max(a.z, b.z) + R + WORLD / 2) / cell));
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
        const x = (i + 0.5) * cell - WORLD / 2 - a.x, z = (j + 0.5) * cell - WORLD / 2 - a.z, t = clamp((x * dx + z * dz) / L2), d = Math.hypot(x - dx * t, z - dz * t), k = j * N + i;
        if (d < RD[k]) { RD[k] = d; RH[k] = lerp(ph[q], ph[q + 1], t); }
      }
    }
  }
  progress(0.8, 'Cutting the roads'); await nextFrame();
  for (let k = 0; k < N * N; k++) if (RD[k] < 46) {
    const w = clamp(7 + Math.abs(H[k] - RH[k]) * 0.85, 7, 40); H[k] = lerp(RH[k], H[k], smooth(4.2, 4.2 + w, RD[k]));
  }
  for (const f of flats) {
    if (f.skip) continue; const R = f.r + f.b;
    for (let j = Math.max(0, Math.floor((f.z - R + WORLD / 2) / cell)); j <= Math.min(N - 1, (f.z + R + WORLD / 2) / cell); j++)
      for (let i = Math.max(0, Math.floor((f.x - R + WORLD / 2) / cell)); i <= Math.min(N - 1, (f.x + R + WORLD / 2) / cell); i++) {
        const d = Math.hypot((i + 0.5) * cell - WORLD / 2 - f.x, (j + 0.5) * cell - WORLD / 2 - f.z), k = j * N + i;
        const road = smooth(4, 14, RD[k]); H[k] = lerp(f.h, H[k], smooth(f.r, f.r + f.b * lerp(0.45, 1, road), d) * (d > f.r ? 1 : 0));
      }
  }
  // Fine surface detail away from flats and roads
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const k = j * N + i; if (RD[k] > 7) H[k] += 0.55 * noise(i * cell * 0.09, j * cell * 0.09) * smooth(5, 14, RD[k]); }
  for (const f of flats) if (!f.skip) for (let j = Math.max(0, Math.floor((f.z - f.r + WORLD / 2) / cell)); j <= (f.z + f.r + WORLD / 2) / cell; j++)
    for (let i = Math.max(0, Math.floor((f.x - f.r + WORLD / 2) / cell)); i <= (f.x + f.r + WORLD / 2) / cell; i++)
      if (Math.hypot((i + 0.5) * cell - WORLD / 2 - f.x, (j + 0.5) * cell - WORLD / 2 - f.z) < f.r) H[j * N + i] = f.h;
  // Lava moat round the crater arena
  for (let j = 0; j < N; j++) { const z = (j + 0.5) * cell - WORLD / 2; if (Math.abs(z - VOLCANO[1]) > 60) continue;
    for (let i = 0; i < N; i++) { const x = (i + 0.5) * cell - WORLD / 2, r = Math.hypot(x - VOLCANO[0], z - VOLCANO[1]), k = j * N + i;
      if (r > 37 && r < 58 && RD[k] > 6) H[k] = Math.min(H[k], 192); } }
  progress(0.88, 'Mixing the ground'); await nextFrame();

  const F = Math.min(1024, N), fs = N / F, fh = new Float32Array(F * F);
  for (let j = 0; j < F; j++) for (let i = 0; i < F; i++) {
    if (fs === 1) fh[j * F + i] = H[j * N + i];
    else { const a = j * fs * N + i * fs; fh[j * F + i] = (H[a] + H[a + 1] + H[a + N] + H[a + N + 1]) / 4; }
  }
  const blur = new Float32Array(F * F), tmp = new Float32Array(F * F), B = 5;
  for (let j = 0; j < F; j++) { let s = 0; for (let i = -B; i < F; i++) { s += fh[j * F + Math.min(F - 1, i + B)]; if (i > B) s -= fh[j * F + i - B - 1]; if (i >= 0) tmp[j * F + i] = s / (2 * B + 1); } }
  for (let i = 0; i < F; i++) { let s = 0; for (let j = -B; j < F; j++) { s += tmp[Math.min(F - 1, j + B) * F + i]; if (j > B) s -= tmp[(j - B - 1) * F + i]; if (j >= 0) blur[j * F + i] = s / (2 * B + 1); } }
  const hf = THREE.DataUtils.toHalfFloat, fd = new Uint16Array(F * F * 4), fc = WORLD / F;
  for (let j = 0; j < F; j++) for (let i = 0; i < F; i++) {
    const k = j * F + i, l = fh[j * F + Math.max(0, i - 1)], r = fh[j * F + Math.min(F - 1, i + 1)], u = fh[Math.max(0, j - 1) * F + i], d = fh[Math.min(F - 1, j + 1) * F + i];
    fd[k * 4] = hf(fh[k]); fd[k * 4 + 1] = hf((l - r) / (2 * fc)); fd[k * 4 + 2] = hf((u - d) / (2 * fc)); fd[k * 4 + 3] = hf(clamp(1 - Math.max(0, blur[k] - fh[k]) * 0.09, 0.35, 1));
  }
  // What grows where
  const cc = WORLD / CN;
  for (let j = 0; j < CN; j++) for (let i = 0; i < CN; i++) {
    const x = (i + 0.5) * cc - WORLD / 2, z = (j + 0.5) * cc - WORLD / 2, k = (j * CN + i) * 4, h = height(x, z);
    const n = fbm(x * 0.008, z * 0.008, 3), rd = RD[Math.floor((j + 0.5) / CN * N) * N + Math.floor((i + 0.5) / CN * N)];
    const near = (a, b, r0, r1) => smooth(r1, r0, Math.hypot(x - a, z - b) + n * 70);
    const volc = near(VOLCANO[0], VOLCANO[1], 230, 400), mesa = near(640, 520, 210, 330);
    const snow = Math.max(smooth(120, 175, h + n * 40) * near(-560, -200, 300, 520), smooth(0.2, 0.7, near(-700, -330, 120, 260)) * smooth(40, 110, h));
    const forest = clamp(Math.max(near(-420, 540, 230, 360), near(-150, 330, 60, 200) * 0.8, near(-330, 160, 60, 190) * 0.7, near(220, 330, 40, 140) * 0.7, near(120, -480, 80, 230) * 0.75) - volc - mesa) * (1 - snow);
    let city = 0; for (const c in CITY) if (!CITY[c].deck) city = Math.max(city, smooth(CITY[c].r * 0.72, CITY[c].r * 0.5, Math.hypot(x - CITY[c].x, z - CITY[c].z) + n * 14));
    c1[k] = forest * 255; c1[k + 1] = volc * 255; c1[k + 2] = mesa * 255; c1[k + 3] = snow * 255;
    c2[k] = Math.max(smooth(4.6, 2.2, rd), city * 0.85) * 255;
    c2[k + 1] = near(0, -90, 190, 300) * 255; c2[k + 2] = clamp(near(100, -560, 160, 330) + near(300, 100, 120, 300) + 0.3 * n) * 255;
    c2[k + 3] = smooth(-30, 90, coast(x, z)) * 255;
  }
  progress(0.95, 'Filling the sea'); await nextFrame();
  const T = 256, nd = new Uint8Array(T * T * 4);
  const tf = (x, y, per, o, oct) => { let s = 0, a = 0.5, m = 0; for (let q = 0; q < oct; q++) { s += a * tileNoise(x * per + o, y * per + o, per); m += a; a *= 0.55; per *= 2; } return s / m; };
  const cells = 12, wp = []; for (let q = 0; q < cells * cells; q++) wp.push([tileNoise(q * 3.7 + 0.5, 1.5, 251), tileNoise(q * 5.3 + 0.5, 7.5, 251)]);
  for (let j = 0; j < T; j++) for (let i = 0; i < T; i++) {
    const x = i / T, y = j / T, k = (j * T + i) * 4; let w = 9; const cx = Math.floor(x * cells), cy = Math.floor(y * cells);
    for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const q = wp[((cy + b + cells) % cells) * cells + ((cx + a + cells) % cells)], d = Math.hypot(cx + a + q[0] - x * cells, cy + b + q[1] - y * cells); if (d < w) w = d; }
    nd[k] = tf(x, y, 4, 0, 5) * 255; nd[k + 1] = tf(x, y, 8, 40, 5) * 255; nd[k + 2] = clamp(w) * 255; nd[k + 3] = tf(x, y, 32, 90, 3) * 255;
  }
  const tex = (d, n, fmt, type, o = {}) => { const t = new THREE.DataTexture(d, n, n, fmt, type); Object.assign(t, { magFilter: THREE.LinearFilter, minFilter: THREE.LinearFilter, needsUpdate: true }, o); return t; };
  G.uHeight.value = tex(H, N, THREE.RedFormat, THREE.FloatType, { magFilter: THREE.NearestFilter, minFilter: THREE.NearestFilter }); G.uHeightN.value = N;
  G.uField.value = tex(fd, F, THREE.RGBAFormat, THREE.HalfFloatType);
  G.uCtrl1.value = tex(c1, CN, THREE.RGBAFormat, THREE.UnsignedByteType); G.uCtrl2.value = tex(c2, CN, THREE.RGBAFormat, THREE.UnsignedByteType);
  G.uNoise.value = tex(nd, T, THREE.RGBAFormat, THREE.UnsignedByteType, { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping, minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true, anisotropy: 4 });
}

export const TERRAIN_GLSL = /* glsl */`
float gRough; vec3 gEmis; float gDet;
vec3 terrainAlbedo(vec3 p, vec3 n){
  vec2 xz=p.xz; float h=p.y;
  vec4 a=texture2D(uNoise,xz*.0061), b=texture2D(uNoise,xz*.047), c=texture2D(uNoise,xz*.41);
  vec2 ju=wuv(xz+(b.rg-.5)*9.); vec4 c1=texture2D(uCtrl1,ju), c2=texture2D(uCtrl2,wuv(xz+(b.rg-.5)*2.2));
  float slope=1.-n.y; vec3 an=abs(n)+.001; float side=an.x/(an.x+an.z);
  vec4 rk=mix(texture2D(uNoise,p.xy*.055),texture2D(uNoise,p.zy*.055),side), rk2=mix(texture2D(uNoise,p.xy*.31),texture2D(uNoise,p.zy*.31),side);
  vec3 grass=mix(vec3(.058,.125,.018),vec3(.15,.215,.035),smoothstep(.3,.7,a.r*.7+b.g*.35)); grass=mix(grass,vec3(.17,.16,.045),smoothstep(.52,.75,a.g)*.55);
  grass=mix(grass,vec3(.27,.205,.075)*(.7+.6*b.r),c2.b*.75); grass=mix(grass,vec3(.028,.052,.013)+vec3(.05,.03,.01)*b.r,c1.r*.72);
  grass=mix(grass,vec3(.05,.14,.10),c2.g*.4); grass*=.72+.56*c.a;
  vec3 rock=mix(vec3(.085,.08,.075),vec3(.25,.235,.215),rk.r*.75+rk2.a*.35-.05); rock=mix(rock,rock*vec3(.75,.95,.68),c1.r*.7);
  float band=sin(h*.85+rk.r*5.)*.5+.5; vec3 red=mix(vec3(.34,.115,.042),vec3(.56,.265,.115),band*.75+rk2.a*.3); red=mix(red,vec3(.62,.46,.31),smoothstep(.86,.98,sin(h*.29+rk.g*2.)*.5+.5));
  vec3 bas=mix(vec3(.024,.022,.024),vec3(.075,.062,.058),rk2.a*.8+b.a*.2); bas=mix(bas,vec3(.15,.052,.022),smoothstep(.55,.8,a.g+rk.r*.2)*.55);
  vec3 sand=mix(vec3(.47,.375,.245),vec3(.60,.50,.35),c.a*.6+b.r*.4);
  float rm=smoothstep(.17,.36,slope+(b.g-.5)*.16);
  vec3 col=mix(grass,rock,rm); gRough=mix(.95,.86,rm); gDet=mix(.5,1.6,rm);
  col=mix(col,mix(sand*vec3(.95,.62,.42),red,smoothstep(.06,.2,slope+(b.g-.5)*.1)),c1.b);
  col=mix(col,bas,c1.g*smoothstep(.2,.65,c1.g+b.r*.3)); 
  float beach=smoothstep(3.6,1.7,h+(b.r-.5)*2.4)*(1.-c1.g*.85)*smoothstep(.3,.12,slope); col=mix(col,sand,beach);
  float path=smoothstep(.35,.7,c2.r+(b.a-.5)*.35)*(1.-smoothstep(.2,.4,slope)); vec3 pc=mix(vec3(.24,.19,.125),vec3(.40,.34,.25),c.a); pc=mix(pc,vec3(.09,.08,.08),c1.g); pc=mix(pc,vec3(.5,.24,.12),c1.b*.8); pc=mix(pc,vec3(.62,.66,.72),c1.a*.8); col=mix(col,pc,path*.9);
  float snow=c1.a*smoothstep(.70,.42,slope+(rk2.a-.5)*.3)*(1.-path*.75); snow=max(snow,smoothstep(150.,205.,h+b.r*50.-25.)*smoothstep(.68,.42,slope+(rk2.a-.5)*.3)*(1.-c1.g)); vec3 sn=vec3(.80,.86,.95); col=mix(col,sn,clamp(snow,0.,1.)); gRough=mix(gRough,.62,snow); gDet=mix(gDet,.35,snow);
  float wet=smoothstep(1.1,.15,h); col*=mix(1.,.55,wet*(1.-snow)); gRough=mix(gRough,.35,wet*smoothstep(-.6,.1,h));
  gEmis=vec3(0.); float cr=smoothstep(.045,.0,abs(texture2D(uNoise,xz*.015).r-.5))*smoothstep(.45,.9,c1.g)*smoothstep(.5,.66,a.r)*(1.-path); gEmis=vec3(2.6,.42,.035)*cr*cr*(.7+.5*sin(uTime*1.7+xz.x*.2))*smoothstep(60.,120.,h);
  return col;
}`;

export function makeTerrain(quality) {
  const n = quality.clip, geo = clipGeometry(n, 7), uS0 = { value: quality.clipS }, uHalf = { value: n / 2 };
  const mat = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, envMapIntensity: 0.55 });
  patch(mat, {
    key: 'terrain', uniforms: { uS0, uHalf }, vHead: CLIP_GLSL, fHead: TERRAIN_GLSL + 'vec3 gN;',
    normal: 'vec3 objectNormal = vec3(0.,1.,0.);', begin: 'vec2 cw=clipXZ(position); vec3 transformed=vec3(cw.x,Hx(cw),cw.y);',
    color: `vec4 fl=texture2D(uField,wuv(vWPos.xz)); gN=normalize(vec3(fl.g,1.,fl.b)); diffuseColor.rgb=terrainAlbedo(vWPos,gN)*mix(.45,1.,fl.a);`,
    rough: 'roughnessFactor=gRough;',
    fNormal: `{ float dc=length(vWPos-uCam), fd=smoothstep(170.,8.,dc); vec3 an=abs(gN); float sd=an.x/(an.x+an.z+.001); vec2 e=vec2(.0045,0.);
      vec2 q1=vWPos.xz*.16; float t0=texture2D(uNoise,q1).a+texture2D(uNoise,q1*.31).r; vec2 g1=vec2(texture2D(uNoise,q1+e).a+texture2D(uNoise,(q1+e)*.31).r-t0,texture2D(uNoise,q1+e.yx).a+texture2D(uNoise,(q1+e.yx)*.31).r-t0)*3.2;
      vec2 q2=mix(vWPos.xy,vWPos.zy,step(.5,sd))*.09; float s0=texture2D(uNoise,q2).r+.5*texture2D(uNoise,q2*3.1).a; vec2 g2=vec2(texture2D(uNoise,q2+e).r+.5*texture2D(uNoise,(q2+e)*3.1).a-s0,texture2D(uNoise,q2+e.yx).r+.5*texture2D(uNoise,(q2+e.yx)*3.1).a-s0)*7.;
      float st=smoothstep(.75,.45,gN.y); vec3 dn=mix(vec3(-g1.x,0.,-g1.y),(sd>.5?vec3(0.,-g2.y,-g2.x):vec3(-g2.x,-g2.y,0.)),st)*gDet*(.25+.75*fd);
      normal=normalize((viewMatrix*vec4(normalize(gN+dn),0.)).xyz); }`,
    emissive: `totalEmissiveRadiance+=gEmis; if(vWPos.y<0.){ vec2 q=vWPos.xz*.13; float k1=texture2D(uNoise,q+uTime*.013).b,k2=texture2D(uNoise,q*1.3-uTime*.017).b; totalEmissiveRadiance+=diffuseColor.rgb*uSunCol*pow(1.-min(k1,k2)*.8,6.)*.0+diffuseColor.rgb*uSunCol*smoothstep(.55,.95,k1*k2*2.2)*.8*exp(vWPos.y*.12)*terrainSun(vWPos); }`,
  });
  const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.receiveShadow = true; m.matrixAutoUpdate = false; return m;
}

/** Ray-marches the heightfield towards the sun for every map texel; the result shadows everything. */
export class SunTrace {
  constructor(size) {
    this.rt = new THREE.WebGLRenderTarget(size, size, { type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false });
    this.pass = new Pass(/* glsl */`void main(){ vec2 xz=(vUv-.5)*uWorld; vec3 L=uSunDir; float hl=max(length(L.xz),.02); vec2 d=L.xz/hl; float tn=max(L.y,.015)/hl; float s=-200.,t=5.; 
      for(int i=0;i<46;i++){ s=max(s,Hf(xz+d*t)-t*tn); t*=1.115; t+=1.2; if(t>1700.) break; } gl_FragColor=vec4(s,0.,0.,1.); }`);
    this.next = 0;
  }
  update(r, t, force) { if (!force && t < this.next) return; this.next = t + 1.2; G.uShade.value = null; this.pass.render(r, this.rt); G.uShade.value = this.rt.texture; }
}
