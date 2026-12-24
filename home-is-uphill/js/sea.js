// The sea round the island: a swell from several sides, waves that turn towards the beach, break and run up it, and the sheet of water that slides back.
// Every wave is worked out twice from the same numbers: in the shaders for the eye, and here for boats, floats and feet.
import * as T from '../vendor/three.module.js';
import { AIR, LAND, airU, U, texture } from './air.js';
import { DIR } from './wind.js';
import { Mirror, mirrored } from './mirror.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, k) => a + (b - a) * k, sm = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); }, TAU = Math.PI * 2, G = 9.81;
// length in metres, height in a light breeze, height in a gale, how far off the wind, start
const SET = [[88, .30, .90, .10, .4], [57, .24, .66, -.34, 1.9], [38, .17, .47, .42, 4.1], [25, .11, .32, -.62, .7], [16.5, .075, .21, .22, 2.6], [10.6, .05, .13, -.2, 5.2], [6.9, .033, .075, .75, 3.3]], N = SET.length;
export const PERIOD = 7.6;                      // seconds between two waves on the beach
const TT = PERIOD, FAR = 10500;
// ---------- the beach beside the pier: two shallow bays of sand, with the deep channel for boats left between them
const BAY = [[0, 2.1], [5, 1.5], [11, .92], [18, .34], [22.5, 0], [30, -.5], [41, -1.1], [54, -1.85], [66, -3], [80, -6.6], [96, -12]];
const bay = s => { for (let i = 0; i < BAY.length - 1; i++) if (s < BAY[i + 1][0]) return lerp(BAY[i][1], BAY[i + 1][1], (s - BAY[i][0]) / (BAY[i + 1][0] - BAY[i][0])); return -12; };
export const SAND = [[-448, 803, 24], [-450, 884, 20]]; // where the sand is: middle and half length
export function dig(L) { const n = L.n, c = L.cell, bell = (z, a, b) => z <= a || z >= b ? 0 : Math.pow(Math.sin((z - a) / (b - a) * Math.PI), .8); for (let j = Math.floor(752 / c + n / 2); j <= 930 / c + n / 2; j++) for (let i = Math.floor(-560 / c + n / 2); i <= -436 / c + n / 2; i++) { const x = (i - n / 2) * c, z = (j - n / 2) * c + Math.sin(x * .09) * 2.2, w = Math.max(bell(z, 762, 838), bell(z, 852, 924)), s = -441 - x + Math.sin(z * .11) * 1.1 + Math.sin(z * .043 + 1) * 1.6; if (w <= 0 || s <= 0) continue; const k = j * n + i, q = s / (.5 + .5 * w), y = bay(q) + Math.sin(z * .52 + x * .1) * .05 * sm(0, 8, s) + Math.sin(x * .13 + z * .07) * Math.sin(z * .12 - x * .05) * .35 * sm(24, 50, q); L.h[k] = lerp(L.h[k], y, sm(0, .42, w) * sm(0, 7, s) * sm(100, 70, q)); } }

// ---------- the same smooth noise in both languages
const n2 = (x, y) => .5 + .25 * (Math.sin(x + 1.3 * Math.sin(y * .73 + 1)) + Math.sin(y * 1.17 + 1.1 * Math.sin(x * .61 + 2)));
export const SURF = `
uniform sampler2D uMap; uniform vec4 uSf; // uSf: time, height of the waves on the beach, how far they run up, storm
float lee(vec2 p) { vec2 e = (p - vec2(-455., 846.)) / vec2(27., 15.); return 1. - .66 * exp(-dot(e, e)) * (.45 + .55 * uSf.w); } // the pier lies in calmer water
float n2(vec2 p) { return .5 + .25 * (sin(p.x + 1.3 * sin(p.y * .73 + 1.)) + sin(p.y * 1.17 + 1.1 * sin(p.x * .61 + 2.))); }
// x: how deep the still water is, y: seconds a wave needs from here to the beach, zw: the way to the beach, longer where the sea is open
vec4 mapAt(vec2 p) { vec2 u = p / ${(3072).toFixed(1)} + .50048828; return max(abs(u.x - .5), abs(u.y - .5)) > .4985 ? vec4(40., 60., 0., 0.) : textureLod(uMap, u, 0.); }
float big(float k, vec2 p) { return (.56 + .44 * sin(k * .9) * sin(k * .37 + 2.)) * (.5 + .95 * n2(p / 41. + k * vec2(7.3, 3.1))); }
float runs(float k, vec2 p) { return (.62 + .38 * sin(k * .9) * sin(k * .37 + 2.)) * (.42 + 1.05 * n2(p / 7.5 + k * vec2(5.1, 8.7))) * (.7 + .5 * n2(p / 2.6 + k * 3.7)); }
// Height of the sheet on the beach, u seconds after a wave has come in.
float sheet(float u) { return u < 0. ? 0. : u < 1.9 ? 1. - (1. - u / 1.9) * (1. - u / 1.9) : max(0., 1. - (u - 1.9) * (u - 1.9) / 16.8); }
float beat(vec4 M, vec2 p) { return (uSf.x + max(M.y, 0.) + (n2(p / 33.) - .5) * 2.4 + (n2(p / 4.3 + 3.) - .5) * .42) / ${TT.toFixed(2)}; }
float level(vec4 M, vec2 p, float ph) { float E = length(M.zw) * uSf.z, k = floor(ph), u = (ph - k) * ${TT.toFixed(2)}; return max(E * runs(mod(k, 256.), p) * sheet(u), E * runs(mod(k - 1., 256.), p) * sheet(u + ${TT.toFixed(2)})) * 1.06 - .07; }`;
const WAVE = `#define NW ${N}
uniform vec4 uW[NW]; uniform vec2 uWp[NW]; uniform float uPx;
float env(int i, vec2 q) { float f = float(i); return lee(q) * (.82 + .34 * sin(q.x * uW[i].z * .21 + q.y * uW[i].z * .13 + f * 1.7) * sin(q.y * uW[i].z * .17 - q.x * uW[i].z * .08 + f * 2.3)); }
// One wave rolling in. y: height, z: how far it is pushed forward, w: how much of it is breaking, x: metres behind the top
vec4 surf(vec2 q, vec4 M, out vec2 way, out float lip) { way = vec2(0.); lip = 0.; float E = length(M.zw); if (M.x < -1.5 || M.y > 19. || E < .02) return vec4(99., 0., 0., 0.); way = M.zw / E; E *= lee(q); float ph = beat(M, q), k = floor(ph + .5), u = (ph - k) * ${TT.toFixed(2)}, d = max(M.x, .02), c = sqrt(9.81 * clamp(d, .3, 9.)), x = u * c;
 float H = E * uSf.y * big(mod(k, 256.), q) * pow(clamp(d / 3., .12, 4.), -.22) * smoothstep(19., 9., M.y), g = H / d, br = smoothstep(.5, .92, g); H = min(H, .78 * d + .07); float st = smoothstep(.18, .62, g), Lf = mix(c * .95, max(.84 - .42 * smoothstep(.10, .45, H), H * .95), st), Lb = mix(c * .95, c * .62 + .35, st), e = 1. / cosh(clamp(x / (x < 0. ? Lf : Lb), -9., 9.)); e *= e; float w = smoothstep(${(TT / 2).toFixed(2)}, ${(TT / 2 - .9).toFixed(2)}, abs(u)); lip = e * smoothstep(.46, .72, g) * smoothstep(1.7, 1.0, g) * w; return vec4(x, H * (e - .16) * w, H * e * (.35 * st * e + 1.25 * smoothstep(.5, .74, g) * smoothstep(1.35, .95, g) * e), br * w); }`;
const GROUND = `uniform highp sampler2D uH;
float ground(vec2 p) { vec2 c = p / 3. + 512., i = floor(c), f = c - i; vec4 a = vec4(((-.5 * f.x + 1.) * f.x - .5) * f.x, (1.5 * f.x - 2.5) * f.x * f.x + 1., ((-1.5 * f.x + 2.) * f.x + .5) * f.x, (.5 * f.x - .5) * f.x * f.x), b = vec4(((-.5 * f.y + 1.) * f.y - .5) * f.y, (1.5 * f.y - 2.5) * f.y * f.y + 1., ((-1.5 * f.y + 2.) * f.y + .5) * f.y, (.5 * f.y - .5) * f.y * f.y); float h = 0.; ivec2 o = ivec2(i) - 1; for (int y = 0; y < 4; y++) for (int x = 0; x < 4; x++) h += texelFetch(uH, clamp(o + ivec2(x, y), ivec2(0), ivec2(1023)), 0).r * a[x] * b[y]; return h; }`;
const VERT = `${SURF}
${WAVE}
${GROUND}
uniform vec3 uEye; uniform float uYaw; uniform vec3 uRing; attribute vec2 polar; varying vec2 vQ; varying vec3 vP; varying float vLift;
#ifdef SOFT
varying vec3 vN; varying float vJ;
#endif
vec3 rise(vec2 q, vec4 M) { vec2 w; float l; vec4 S = surf(q, M, w, l); return vec3(w.x * S.z, S.y + level(M, q, beat(M, q)) * smoothstep(1.5, .05, M.x), w.y * S.z); }
void main() { float a = uYaw + polar.y, r = uRing.x * (exp(polar.x * uRing.y) - 1.); vec2 q = uEye.xz + r * vec2(sin(a), cos(a)); vec4 M = mapAt(q); float E = length(M.zw);
 if (E > .02 && M.y < 14. && M.x > -1. && r < 420.) { float ph = beat(M, q), x = (ph - floor(ph + .5)) * ${TT.toFixed(2)} * sqrt(9.81 * clamp(M.x, .3, 9.)), z = x / 3.6; q += M.zw / E * x * .74 * exp(-z * z) * smoothstep(420., 200., r); M = mapAt(q); }
 vQ = q; vec3 p = vec3(q.x, 0., q.y), X = vec3(1., 0., 0.), Z = vec3(0., 0., 1.); float gap = max(r * uRing.y / uRing.z, .3);
 for (int i = 0; i < NW; i++) { vec4 w = uW[i]; float L = 6.2832 / w.z, A = w.w * env(i, q) * smoothstep(L * .32, L * .13, gap) * smoothstep(0., .15, M.x / L), t = w.z * dot(w.xy, q) + uWp[i].x, c = cos(t), s = sin(t), Q = uWp[i].y; p += vec3(-Q * A * w.x * s, A * c, -Q * A * w.y * s);
#ifdef SOFT
  float ak = A * w.z; X += vec3(-Q * ak * w.x * w.x * c, -ak * w.x * s, -Q * ak * w.x * w.y * c); Z += vec3(-Q * ak * w.x * w.y * c, -ak * w.y * s, -Q * ak * w.y * w.y * c);
#endif
 }
 vec3 R = rise(q, M); p += R;
#ifdef SOFT
 vJ = X.x * Z.z - X.z * Z.x; if (M.y < 19. && r < 300.) { X += (rise(q + vec2(.6, 0.), mapAt(q + vec2(.6, 0.))) - R) / .6; Z += (rise(q + vec2(0., .6), mapAt(q + vec2(0., .6))) - R) / .6; } vN = normalize(cross(Z, X));
#endif
 // on the beach the sheet of water lies on the sand, but only as high as the waves run up. Far away the sand itself shines
 vLift = 0.; if (M.x < .5 && M.x > -(E * uSf.z * 1.3 + .15) && r < 150.) { float g = ground(p.xz) + .012 + r * .0006; if (g > p.y) { vLift = g - p.y; p.y = g; } }
 vP = p; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`;
// What the sheet of water leaves on the beach. y: height of the ground. Gives x: water on it now, y: foam, z: still shining, w: wet sand
export const SWASH = `
vec4 swash(vec2 p, vec4 M, float y, float lace, float froth) { float ph = beat(M, p), k = floor(ph), u = (ph - k) * ${TT.toFixed(2)}, E = length(M.zw) * uSf.z, film = 0., foam = 0., shine = 0., wet = 0.; y += .07;
 for (int i = 0; i < 3; i++) { float R = E * runs(mod(k - float(i), 256.), p) * 1.06, a = u + float(i) * ${TT.toFixed(2)}, l = R * sheet(a); if (R > y) { float up = 1.9 * (1. - sqrt(max(0., 1. - max(y, 0.) / R))), dn = 1.9 + 4.1 * sqrt(max(0., 1. - max(y, 0.) / R)); float over = l - y; if (over > 0.) { film = max(film, smoothstep(0., .03, over)); float edge = over / R, old = clamp(a / 6.5, 0., 1.); float band = exp(-edge * (a < 1.9 ? 7. : 15.)) * (a < 1.9 ? .98 : .75) + (a < 1.9 ? .17 : .30 * exp(-(a - 1.9) * .5)); foam = max(foam, smoothstep(1. - band, 1.22 - band, lace) * (.72 + .28 * froth)); } if (a > dn) { float t = a - dn; shine = max(shine, exp(-t * .55)); wet = max(wet, exp(-t * .045)); foam = max(foam, exp(-t * .34) * smoothstep(.62, .92, lace) * .5 * smoothstep(.55, .95, y / R)); } else if (a > up) { shine = 1.; wet = 1.; } } else { float gap2 = y - R; if (a > 1.7) foam = max(foam, smoothstep(.022, .0, gap2) * smoothstep(.35, .8, lace) * exp(-(a - 1.7) * .3) * .8); wet = max(wet, smoothstep(.16, 0., gap2) * .8); } }
 return vec4(film, foam, shine, wet); }`;
const FRAG = `#ifdef SOFT
#define DEEP 1.2
#else
#define DEEP 2.5
#endif
${AIR}${LAND}
${SURF}
${WAVE}
${SWASH}
${GROUND}
uniform sampler2D uSea, tFoam, tRip; uniform vec4 uLook, uLp[4], uPier; uniform vec3 uLpC; uniform vec2 uWd; uniform float uRainy; uniform vec4 uRip[8]; uniform sampler2D tMir; uniform mat4 uMir; uniform float uMirK; uniform vec4 uSee; varying vec2 vQ; varying vec3 vP; varying float vLift;
#ifdef SOFT
varying vec3 vN; varying float vJ;
#endif
// Wavelets that run with the wind: S metres of them in one tile, turned by a, n tiles in the time after which the clock starts again.
vec2 rip(vec2 p, vec2 a, float S, float n) { vec2 D = vec2(uWd.x * a.x - uWd.y * a.y, uWd.x * a.y + uWd.y * a.x), P = vec2(-D.y, D.x), s = texture2D(tRip, vec2(dot(p, D) / S - n * uSf.x / ${(TT * 256).toFixed(2)}, dot(p, P) / S)).rg * 5.2 - 2.6; return D * s.x + P * s.y; }
float seen1(float foot, float S) { float q = foot / (S * .055); return 1. / (1. + q * q); } // how much of the wavelets one dot can still show
float h1(vec2 p) { vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
vec2 ring(vec2 p) { vec2 i = floor(p), f = fract(p) - .5; float a = h1(i), t = fract(uSf.x * 1.7 + a * 7.); f -= (vec2(h1(i + 3.), h1(i + 9.)) - .5) * .5; float r = length(f), w = sin((r - t * .42) * 62.) * exp(-abs(r - t * .42) * 26.) * (1. - t); return f / (r + .01) * w; }
vec3 rise(vec2 q, vec4 M) { vec2 w; float l; vec4 S = surf(q, M, w, l); return vec3(w.x * S.z, S.y + level(M, q, beat(M, q)) * smoothstep(1.5, .05, M.x), w.y * S.z); }
uniform vec4 uBodA, uBodB; // the head and the feet of somebody in the water: you see them just under it
float bodyIn(vec3 p, vec3 rd, float path) { if (uBodA.w < .5) return path; vec3 u = uBodB.xyz - uBodA.xyz, w0 = p - uBodA.xyz; float a = dot(u, u) + 1e-4, b = dot(u, rd), d0 = dot(u, w0), e = dot(rd, w0), D = a - b * b, s = clamp(D < 1e-4 ? 0. : (d0 - b * e) / D, 0., 1.), t = max(b * s - e, 0.); float r = length(w0 + rd * t - u * s); return mix(path, min(path, max(t * 2.7 - .05, .22)), smoothstep(.46, .20, r)); }
vec3 low(vec3 d) { return skyAt(normalize(vec3(d.x, max(d.y, .02), d.z)), 5.); }
void main() { vec3 V = cameraPosition - vP; float d = length(V); V /= d; vec2 q = vQ; vec4 M = mapAt(q); float dep = max(M.x, 0.), foot = d * uPx / max(V.y, .05), lost = 0., J;
 float th = vP.y + M.x;
 if (M.x < DEEP && d < 260.) th = vP.y - ground(vP.xz);
 if (th < -.4 && d < 200. || vLift > .02 && th - vLift < -.06 && d > 110.) discard;
 vec3 n;
#ifdef SOFT
 n = normalize(vN); J = vJ; lost = .02 * uLook.x + smoothstep(100., 900., d) * .012;
#else
 vec3 X = vec3(1., 0., 0.), Z = vec3(0., 0., 1.); float J2 = 0.; for (int i = 0; i < NW; i++) { vec4 w = uW[i]; float L = 6.2832 / w.z, A = w.w * env(i, q) * smoothstep(0., .15, M.x / L), f = smoothstep(.62, .16, foot / L), t = w.z * dot(w.xy, q) + uWp[i].x, ak = A * w.z, c = cos(t), s = sin(t), Q = uWp[i].y; lost += ak * ak * .5 * (1. - f * f); ak *= f; X += vec3(-Q * ak * w.x * w.x * c, -ak * w.x * s, -Q * ak * w.x * w.y * c); Z += vec3(-Q * ak * w.x * w.y * c, -ak * w.y * s, -Q * ak * w.y * w.y * c); J2 += ak * cos(t + .8); } J = X.x * Z.z - X.z * Z.x; J = min(J, 1.12 - J2 * 1.05);
 if (M.y < 19. && d < 420.) { float e = max(.1, foot * .7); vec3 R = rise(q, M); X += (rise(q + vec2(e, 0.), mapAt(q + vec2(e, 0.))) - R) / e; Z += (rise(q + vec2(0., e), mapAt(q + vec2(0., e))) - R) / e; } n = normalize(cross(Z, X));
#endif
 vec2 way; float lip; vec4 S = surf(q, M, way, lip); vec2 wd = uWd, wp = vec2(-wd.y, wd.x), lq = vec2(dot(q, wd), dot(q, wp));
 // ripples: small ones near the eye, broad ones further out, more of them where a gust lies on the water
 float gu = n2(lq / vec2(190., 104.) - vec2(uTime * .016, 0.)) * .40 + n2(lq / vec2(43., 81.) - vec2(uTime * .05, 9.)) * .28 + n2(lq / vec2(870., 510.) + 7.) * .40; gu = smoothstep(.36, .74, gu);
 // The broad ones are laid out in patches with a start of their own, so that no pattern repeats when you look down from the mountain. Even patches in one hand, odd ones in the other: they only change where they are not seen.
 float pk = n2(q / 610. + 3.) * 9., p0 = floor(pk), pf = smoothstep(.25, .75, pk - p0), odd = mod(p0, 2.); pf = mix(pf, 1. - pf, odd); vec2 oA = sin(vec2(3.1, 7.3) * (p0 + odd)) * 977., oB = sin(vec2(3.1, 7.3) * (p0 + 1. - odd)) * 977.; vec2 pw = vec2(1. - pf, pf) / sqrt(pf * pf + (1. - pf) * (1. - pf));
 float w0 = uLook.x, still = mix(.35, 1., smoothstep(.0, 1.6, dep)), fine = max(d * uPx, foot * .16); vec4 am = vec4(.078, .064, .058, .046) * mix(vec4(.92), vec4(1.05, 1.2, 1.45, 1.75), w0) * (.45 + .95 * gu) * still, vis = vec4(seen1(fine, 2.3), seen1(fine, 6.1), seen1(fine, 17.3), seen1(fine, 53.)); float am5 = .030 * (.7 + .6 * w0) * (.6 + .7 * gu), vis5 = seen1(fine, 171.) * smoothstep(20., 120., d);
#ifdef SOFT
 vec2 s = rip(q, vec2(.80, -.60), 2.3, 610.) * am.x * vis.x + rip(q, vec2(.94, .34), 6.1, 372.) * am.y * vis.y + rip(q, vec2(.87, -.49), 17.3, 214.) * am.z * 1.2 * vis.z + (rip(q + oA, vec2(.97, .24), 71., 104.) * pw.x + rip(q + oB, vec2(.97, .24), 71., 104.) * pw.y) * am.w * 1.1 * vis.w;
#else
 vec2 s = rip(q, vec2(.94, .34), 6.1, 372.) * am.y * vis.y + rip(q, vec2(.87, -.49), 17.3, 214.) * am.z * vis.z + (rip(q + oA, vec2(.97, .24), 53., 121.) * pw.x + rip(q + oB, vec2(.97, .24), 53., 121.) * pw.y) * am.w * vis.w + (rip(q + oA, vec2(.90, -.43), 171., 66.) * pw.x + rip(q + oB, vec2(.90, -.43), 171., 66.) * pw.y) * am5 * vis5;
 if (vis.x > .03) s += rip(q, vec2(.80, -.60), 2.3, 610.) * am.x * vis.x; s += rip(q, vec2(.64, .77), 9.7, 262.) * am.y * .42 * seen1(fine, 9.7);
#endif
 if (uRainy > .03 && d < 22.) s += (ring(q * 2.1) + ring(q * 3.7 + 5.)) * .5 * uRainy * smoothstep(22., 5., d);
 if (d < 45.) for (int i = 0; i < 8; i++) { vec4 R = uRip[i]; if (R.w < .01) continue; vec2 e = vP.xz - R.xy; float r = length(e), fr = r - R.z * (.55 + .1 * R.w); if (abs(fr) > 1.6 || r > 5.) continue; s += e / (r + .02) * sin(fr * 17.) * exp(-abs(fr) * 3.2) * R.w * .55 / (1. + r * .55) * smoothstep(3.4, .4, R.z) * smoothstep(45., 25., d); }
 n = normalize(n + vec3(-s.x, 0., -s.y)); if (S.w > .2) n = normalize(vec3(n.x, max(n.y, .28 * S.w), n.z)); if (M.x < .6) n = normalize(mix(n, vec3(0., 1., 0.), smoothstep(.45, .06, th) * .85)); float nv = dot(n, V); if (nv < .03) { n = normalize(n + V * (.04 - nv)); nv = .04; }
 lost += dot(am * am, 1. - vis * vis) + am5 * am5 * (1. - vis5 * vis5); float rg = sqrt(clamp(.00012 + .0034 * w0 * w0 + lost, .00015, .12)); // how rough, as a slope
 // foam. cov is how much of the water is covered; the picture of the lace decides where
 float jit = (n2(q / 1.9) - .5); vec2 fq = q + way * .55 * uSf.x * step(M.x, 3.) * .0; vec3 f1 = texture2D(tFoam, fq / 5.2 + uSf.x * vec2(.004, .003)).rgb, f2 = texture2D(tFoam, fq.yx / 1.75 + .37).rgb; float str = texture2D(tFoam, lq / vec2(74., 31.) + uSf.x * vec2(-.004, 0.)).b, f0 = texture2D(tFoam, fq / 15.7 - uSf.x * vec2(.0011, .0016) + .21).r, lace = mix(mix(f1.r, f2.r, .30), f0, .46); lace = smoothstep(.18, .82, lace); float fb = 1.;
#ifndef SOFT
 { float fnr = smoothstep(22., 5., d); if (fnr > 0.) { vec2 f4 = texture2D(tFoam, fq.yx / .63 + .13).rg; float f5 = texture2D(tFoam, fq.yx / .63 + .13 + normalize(uSun.zx + 1e-4) * .022).r; lace = clamp(lace + (f4.x * .6 + f4.y * .4 - .42) * .55 * fnr, 0., 1.); fb = 1. + clamp((f4.x - f5) * .9, -.26, .30) * fnr * (1. - .82 * uStorm); } }
#endif

 float cap = smoothstep(mix(.40, .72, w0), mix(.06, .36, w0), J) * smoothstep(.0, 3., dep), tail = smoothstep(.98, .42, J) * w0; float cov = cap * 1.02 + tail * .46 * smoothstep(.35, .95, str) + smoothstep(.42, 1., w0) * .36 * smoothstep(.62, .99, str) * (.5 + gu);
 float near = 0.; if (M.y < 19. && length(M.zw) > .02) { float E = length(M.zw) * lee(q), ph = beat(M, q), k = floor(ph), u = (ph - k) * ${TT.toFixed(2)}, dd = max(M.x, .05), sh = pow(clamp(dd / 3., .12, 4.), -.22) * smoothstep(19., 9., M.y); for (int i = 0; i < 2; i++) { float g = E * uSf.y * big(mod(k - float(i), 256.), q) * sh / dd, a = u + float(i) * ${TT.toFixed(2)}, b = smoothstep(.62, 1.0, g); near = max(near, b * (exp(-a * .75) * .40 + exp(-a * .17) * .47)); }
  float face = S.w * smoothstep(-1.6 - S.y * 1.8, -.1, S.x) * smoothstep(1.5, .2, S.x) * smoothstep(.55, 1.05, S.w * 1.15 + jit * .3); cov = max(cov, max(near, face * 1.3) * (1. + jit * .5)); cov += lip * .75 * smoothstep(.55, .95, lip + jit * .3); lace = mix(lace, max(lace, f2.g * .5 + .4), face * .8); }
 float shore = smoothstep(.5, .0, th); vec4 W = vec4(0.); float gy = 0.; if (M.x < 1.5 && d < 260.) { gy = vP.y - th; vec3 f3 = texture2D(tFoam, vP.xz / 3.1 + .11).rgb; W = swash(vP.xz, M, gy, mix(f3.r, f2.r, .3), f2.g); if (th < .03 + d * .001) cov = 0.; }
 { vec2 e = vP.xz - uPier.xy; if (abs(e.x) < uPier.z + 1. && abs(abs(e.y) - 1.12) < 1.) { e.x = vP.x + 440.9; e.x -= floor(e.x / 5. + .5) * 5.; float r = length(vec2(e.x, abs(e.y) - 1.12)); cov = max(cov, smoothstep(.62, .12, r) * (.55 + .4 * jit + .5 * smoothstep(-.1, .3, vP.y))); } }
 cov = clamp(cov, 0., 1.25); float foam = smoothstep(1.0 - cov, 1.24 - cov, lace) * smoothstep(.03, .2, cov); foam = mix(foam, cov * cov * .8, smoothstep(60., 320., d)); if (w0 > .3 && d > 40.) { float wn = texture2D(tFoam, lq / vec2(61., 97.) + uSf.x * vec2(-.021, .0)).b * .5 + texture2D(tFoam, lq / vec2(23., 17.) + uSf.x * vec2(-.05, 0.)).r * .5; foam = max(foam, smoothstep(mix(1.02, .74, w0), mix(1.12, .86, w0), wn + (1. - J) * .55) * .85 * smoothstep(40., 160., d) * smoothstep(1., 6., dep)); } foam = max(foam, W.y * shore); foam = clamp(foam, 0., 1.);
 // light
 float lit = max(abs(q.x), abs(q.y)) < 1530. ? sunOn(faceAt(q).b) : 1.; vec3 sun = uSunCol * lit * smoothstep(-1.2, 1., uSunEl), up = low(vec3(0., 1., 0.)); vec3 amb = up * .62 + low(vec3(n.x, .3, n.z)) * .38;
 float sg = sqrt(rg * rg + .0006), fr = .02 + .98 * pow(1. - nv, 5. * exp(-2.69 * sg)) / (1. + 22.7 * pow(sg, 1.5)); vec3 r = reflect(-V, n); r.y = sqrt(r.y * r.y + .009 + sg * sg * .5) + sg * .35 * (1. - V.y); r = normalize(r); float bl0 = clamp(log2(max(rg, length(fwidth(r)) * .5) * float(textureSize(uSkyA, 0).x) * .2), .4, 7.); vec3 refl = skyAt(r, bl0) + glowAt(r) * .7;
 if (uMirK > .01) { vec3 a = vec3(vP.x, vP.y * .25, vP.z), rm = reflect(-V, normalize(vec3(n.x, n.y * 1.6, n.z))); rm.y = sqrt(rm.y * rm.y + sg * sg * .5 + .0004); vec4 mp = uMir * vec4(a + rm * min(d * .7 + 3., 60.) - reflect(-V, vec3(0., 1., 0.)) * min(d * .7 + 3., 60.), 1.); vec2 mu = mp.xy / mp.w; float bl2 = .003 + rg * .05; float ml = clamp(log2(max(bl2, length(fwidth(mu)) * .45) * float(textureSize(tMir, 0).x) * .8), 0., 5.5); vec4 mc = textureLod(tMir, mu, ml) * .42 + (textureLod(tMir, mu + vec2(0., bl2 * 1.4), ml) + textureLod(tMir, mu - vec2(0., bl2 * 1.1), ml)) * .29; float e = smoothstep(0., .03, mu.x) * smoothstep(1., .97, mu.x) * smoothstep(1., .95, mu.y); refl = refl * (1. - mc.a * e * uMirK) + min(mc.rgb, vec3(6.)) * e * uMirK; }
 vec3 deep = mix(vec3(.0068, .034, .043), vec3(.0045, .026, .037), smoothstep(6., 28., dep)), shal = vec3(.016, .098, .082); vec3 body = mix(deep, shal, exp(-dep * .34)) * (up * 1.05 + sun * (.16 + .5 * max(uSun.y, 0.)));
 // light through the thin top of a wave, seen against the sun
 float top = clamp((vP.y - uLook.z) / uLook.w, 0., 1.4), bl = max(dot(V, -normalize(vec3(uSun.x, uSun.y * .3, uSun.z))), 0.), thin = clamp(top * top * .5 + lip * 1.35 + S.y * smoothstep(-2.5, -.2, S.x) * smoothstep(7., 1., S.x) * .5, 0., 1.7), side = pow(1. - abs(n.y), .5); body += (sun * (.10 + bl * bl * .9) * vec3(.034, .142, .110) + low(vec3(-V.x, .2, -V.z)) * vec3(.034, .118, .100)) * thin * side * .56;
 vec3 H = normalize(V + uSun); float a2 = max(rg * rg * 2., .0011), nh = max(dot(n, H), 0.), t2 = (1. - nh * nh) / max(nh * nh, 1e-3), D = exp(-t2 / a2) / (3.1416 * a2 * nh * nh * nh * nh + 1e-5), F = .02 + .98 * pow(1. - max(dot(V, H), 0.), 5.); vec3 gl = sun * (1. - .72 * uStorm) * min(D * F * .25 / max(nv, .12) * .62, 24.); { vec2 gp = q * 1.0 / exp2(floor(log2(max(fine * 5., .12)))), gc = floor(gp); float gh = h1(gc), gt = uSf.x * (2.2 + 2.6 * gh) + gh * 57.; float sp = pow(.5 + .5 * sin(gt), 7.) * smoothstep(.62, .12, length(gp - gc - .5 - (vec2(h1(gc + 5.), h1(gc + 11.)) - .5) * .5)); gl *= mix(1., .30 + 7. * sp, .75 * smoothstep(1600., 60., d)); } gl /= 1. + max(gl.r, max(gl.g, gl.b)) * .17; gl *= (1. + uNight * .8) * (1. - .85 * max(S.w, lip));
 for (int i = 0; i < 4; i++) { vec3 l = uLp[i].xyz - vP; float l2 = dot(l, l); if (l2 > 3600. || uLp[i].w < .01) continue; l /= sqrt(l2); vec3 lh = normalize(l + V); float q2 = max(dot(n, lh), 0.), tt = (1. - q2 * q2) / max(q2 * q2, 1e-3), aa = a2 + .004; gl += uLpC * uLp[i].w / (l2 + 2.) * (exp(-tt / aa) / (3.14 * aa) * (.03 + .97 * pow(1. - max(dot(V, lh), 0.), 5.)) * 1.2 + max(dot(n, l), 0.) * vec3(.01, .03, .026)); }
 vec3 pr = vec3(0.); { vec2 e = abs(vP.xz - uPier.xy) - uPier.zw; float o = smoothstep(1.4, -.6, max(e.x, e.y)); refl *= 1. - o * .75; gl *= 1. - o; sun *= 1. - o * .8; }
 if (uSee.w > .01) { float e = smoothstep(1., .35, length(vP.xz - uSee.xy) / uSee.z) * uSee.w; fr *= 1. - .40 * e; gl *= 1. - .6 * e; body *= 1. + .9 * e; body += up * vec3(.004, .018, .019) * e; }
 // how much of the bottom you see
 // a wave as high as the eye is not a window onto the land behind it
 float pth = max(th, 0.) / max(.35 + .65 * V.y, .35), path = bodyIn(vP, -V, pth), aB = 1. - exp(-path * mix(.30, .50, uSf.w)) * smoothstep(8.5, 3., path); aB = max(aB, smoothstep(9., 24., max(th, 0.) / max(V.y, .001)) * step(pth - .02, path)); aB = d > 260. ? smoothstep(-.2, 1.6, M.x) * max(aB, .8) : aB; vec3 col = refl * fr + gl + body * (1. - fr) * aB; float al = 1. - (1. - fr) * (1. - aB); float rim = smoothstep(-.02 - d * .0016, .05, th); col *= rim; al *= rim;
 vec3 fc = vec3(.80, .835, .83) * (amb * (.92 + .20 * uStorm) + sun * (max(dot(n, uSun), 0.) * .62 + .16) * .42) * mix(.62, 1.04, smoothstep(.15, .8, f1.g * .45 + f2.g * .3 + lace * .3)) ; fc = fc * fb + min(body, amb * .16) * .35; if (M.x < 1.5 && d < 260. && uSf.x > 0.) { float dr = max(smoothstep(.05 + d * .001, .018 + d * .0007, th), smoothstep(.005, .03, vLift) * smoothstep(.02, -.04, th - vLift)); foam = mix(foam, W.y, dr); aB *= 1. - dr; col *= 1. - dr; al *= 1. - dr; } col = mix(col, fc, foam); al = mix(al, 1., foam);
 float hz = hazeAt(cameraPosition, vP); hz = max(hz, smoothstep(5200., 9800., d) * mix(.84, .97, min(uStorm + max(uHaze.z - 1., 0.) * .2, 1.))); vec3 hc = skyAt(normalize(vec3(-V.x, .03, -V.z)), 5.); hc = mix(hc, low(vec3(-V.x, .9, -V.z)) * .8, smoothstep(.03, .42, V.y)); float mx = max(hc.r, max(hc.g, hc.b)); hc /= 1. + max(0., mx - .9) * .42; col = mix(col, hc * al, hz); if (uGloom > 0.) col = gloomy(col, .3 + .62 * smoothstep(15., 240., d)); if (uFog.x > 0.) col = mix(fogCol(-V) * al, col, fogThrough(cameraPosition, vP)); gl_FragColor = vec4(col, al); }`;

export class Sea {
  // world: the island. lamps: places of lamps that shine on the water.
  constructor(world, lamps = []) {
    this.w = world; const L = this.L = world.land, lv = this.lv = world.q.level; this.t = 40; this.k = 0; this.lamps = lamps; this.field(); this.phase = SET.map(s => s[4]);
    const u = this.u = { ...airU(), uMap: { value: this.tex }, uSf: { value: new T.Vector4(40, .7, .5, 0) }, uW: { value: SET.map(() => new T.Vector4()) }, uWp: { value: SET.map(() => new T.Vector2(0, .8)) }, uPx: { value: .001 }, uEye: { value: V() }, uYaw: { value: 0 }, uRing: { value: V(10, 6, 200) }, uSea: { value: world.tex.uSea ? world.tex.uSea.value : null }, tFoam: { value: null }, tRip: { value: null }, uH: { value: world.groundMat.uniforms.uH.value }, uLook: { value: new T.Vector4(0, 0, -1, 2) }, uLp: { value: [0, 1, 2, 3].map(() => new T.Vector4(0, -99, 0, 0)) }, uLpC: { value: V(5.2, 2.9, 1.1) }, uWd: { value: new T.Vector2(...DIR).normalize() }, uRainy: { value: 0 }, uBodA: { value: new T.Vector4() }, uBodB: { value: new T.Vector4() }, tMir: { value: null }, uMir: { value: new T.Matrix4() }, uMirK: { value: 0 }, uSee: { value: new T.Vector4(0, 0, 1, 0) }, uRip: { value: Array.from({ length: 8 }, () => new T.Vector4()) }, uPier: { value: new T.Vector4(0, 1e5, 1, 1) } };
    const R = this.R = [110, 150, 210, 270][lv], A = [110, 150, 220, 290][lv], P = new Float32Array(R * (A + 1) * 2), I = new Uint32Array((R - 1) * A * 6); let o = 0; for (let i = 0; i < R; i++) for (let j = 0; j <= A; j++) { const f = j / A * 2 - 1, n = i * (A + 1) + j; P[n * 2] = i / (R - 1); P[n * 2 + 1] = Math.PI * (f * .42 + .58 * f * f * f); if (i < R - 1 && j < A) { I[o++] = n; I[o++] = n + A + 1; I[o++] = n + 1; I[o++] = n + 1; I[o++] = n + A + 1; I[o++] = n + A + 2; } }
    const g = new T.BufferGeometry(); g.setAttribute('polar', new T.BufferAttribute(P, 2)); g.setAttribute('position', new T.BufferAttribute(new Float32Array(R * (A + 1) * 3), 3)); g.setIndex(new T.BufferAttribute(I, 1));
    const m = this.mat = new T.ShaderMaterial({ transparent: true, side: T.DoubleSide, uniforms: u, vertexShader: VERT, fragmentShader: FRAG, defines: lv < 1 ? { SOFT: 1 } : {}, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor });
    this.mesh = new T.Mesh(g, m); this.mesh.frustumCulled = false; this.mesh.renderOrder = 6; this.mesh.visible = false; world.scene.add(this.mesh); this.old = world.sea; this.fw = V(); this.wind(); this.step(0); this.patch();
    Promise.all([texture('assets/sea/foam.webp', { aniso: [1, 2, 4, 8][lv] }), texture('assets/sea/ripple.webp', { aniso: [2, 4, 8, 8][lv] })]).then(([t, rip]) => { u.tFoam.value = t; u.tRip.value = rip; this.old.visible = false; this.mesh.visible = true; this.old.geometry.dispose(); this.old.material.dispose(); world.scene.remove(this.old); world.sea = this.mesh; }).catch(e => console.warn('sea', e));
    this.mesh.onBeforeRender = (r, s, cam) => { if (this.mir && this.mir.busy) return; this.look(r, cam); this.shine(r, s, cam); };
    if (lv > 1) { this.mir = new Mirror(lv > 2 ? 768 : 384); u.tMir.value = this.mir.rt.texture; u.uMir.value = this.mir.m; mirrored([world.ground, world.sun]); mirrored(world.woods); if (world.firMat) Mirror.trees = world.firMat.uniforms.uNear; }
  }
  // For every place in the water: how deep, how long a wave still needs to the beach, and which way it runs.
  field() {
    const L = this.L, big = L.n, n = this.n = this.lv > 1 ? big : big / 2, f = big / n, c = this.c = L.cell * f, D = this.D = new Float32Array(n * n), X = this.X = new Float32Array(n * n), Z = this.Z = new Float32Array(n * n), S = this.S = new Float32Array(n * n).fill(60); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) D[j * n + i] = -L.h[Math.min(big - 1, j * f) * big + Math.min(big - 1, i * f)];
    // The waves, run backwards from the beach: each place takes the quickest way there.
    const Q = [], push = k => { let i = Q.length; Q.push(k); while (i) { const p = (i - 1) >> 1; if (S[Q[p]] <= S[k]) break; Q[i] = Q[p]; i = p; } Q[i] = k; }, pop = () => { const r = Q[0], k = Q.pop(); if (!Q.length) return r; let i = 0; for (;;) { let a = 2 * i + 1; if (a >= Q.length) break; if (a + 1 < Q.length && S[Q[a + 1]] < S[Q[a]]) a++; if (S[Q[a]] >= S[k]) break; Q[i] = Q[a]; i = a; } Q[i] = k; return r; }, done = new Uint8Array(n * n), slow = k => c / Math.sqrt(G * clamp(D[k], .35, 10));
    for (let j = 1; j < n - 1; j++) for (let i = 1; i < n - 1; i++) { const k = j * n + i; if (D[k] <= 0) { S[k] = 0; done[k] = 1; continue; } let m = 9; for (const o of [-1, 1, -n, n]) if (D[k + o] <= 0) m = Math.min(m, D[k] / (D[k] - D[k + o])); if (m < 9) { S[k] = m * slow(k); push(k); } }
    const calc = k => { const a = Math.min(S[k - 1], S[k + 1]), b = Math.min(S[k - n], S[k + n]), w = slow(k); return Math.abs(a - b) >= w ? Math.min(a, b) + w : (a + b + Math.sqrt(2 * w * w - (a - b) * (a - b))) / 2; };
    while (Q.length) { const k = pop(); if (done[k]) continue; done[k] = 1; if (S[k] > 26) continue; const i = k % n, j = (k / n) | 0; if (i < 2 || j < 2 || i > n - 3 || j > n - 3) continue; for (const o of [-1, 1, -n, n]) { const q = k + o; if (done[q]) continue; const v = calc(q); if (v < S[q] - 1e-4) { S[q] = v; push(q); } } }
    // smooth it a little, or the lines of the waves would have corners
    const B = new Float32Array(S); for (let p = 0; p < (f > 1 ? 2 : 4); p++) { for (let k = n + 1; k < n * n - n - 1; k++) if (D[k] > .2 && S[k] < 27) B[k] = (S[k] * 4 + S[k - 1] + S[k + 1] + S[k - n] + S[k + n]) / 8; else B[k] = S[k]; S.set(B); }
    // the way to the beach, and how open to the wind the place is
    const [wx, wz] = DIR, l0 = Math.hypot(wx, wz), at = [], put = new Uint8Array(n * n); for (let j = 2; j < n - 2; j++) for (let i = 2; i < n - 2; i++) { const k = j * n + i; if (D[k] <= 0 || S[k] > 24) continue; let gx = 0, gz = 0; for (const o of [1, 2]) { gx += S[k - o] - S[k + o]; gz += S[k - o * n] - S[k + o * n]; } const l = Math.hypot(gx, gz); if (l < 1e-5) continue; gx /= l; gz /= l; const e = .30 + .70 * sm(-.75, .75, (gx * wx + gz * wz) / l0); X[k] = gx * e; Z[k] = gz * e; put[k] = 1; at.push(k); }
    for (let p = 0; p < 6; p++) { const nx = []; for (const k of at) for (const o of [-1, 1, -n, n]) { const q = k + o; if (q < 0 || q >= n * n || put[q]) continue; put[q] = 2; X[q] = X[k]; Z[q] = Z[k]; nx.push(q); } at.length = 0; at.push(...nx); } // a few steps up the land, for the sheet of water
    for (let p = 0; p < 3; p++) { const x2 = X.slice(), z2 = Z.slice(); for (let k = n + 1; k < n * n - n - 1; k++) if (put[k]) { let a = X[k] * 2, b = Z[k] * 2, w = 2; for (const o of [-1, 1, -n, n]) if (put[k + o]) { a += X[k + o]; b += Z[k + o]; w++; } x2[k] = a / w; z2[k] = b / w; } X.set(x2); Z.set(z2); }
    const h = T.DataUtils.toHalfFloat, a = new Uint16Array(n * n * 4); for (let k = 0; k < n * n; k++) { a[k * 4] = h(clamp(D[k], -40, 60)); a[k * 4 + 1] = h(S[k]); a[k * 4 + 2] = h(X[k]); a[k * 4 + 3] = h(Z[k]); } const t = this.tex = new T.DataTexture(a, n, n, T.RGBAFormat, T.HalfFloatType); t.minFilter = t.magFilter = T.LinearFilter; t.needsUpdate = true;
  }
  // The same numbers for the game: [depth, seconds, x, z]
  map(x, z, o) { const n = this.n, a = x / this.c + n / 2, b = z / this.c + n / 2, i = Math.floor(a), j = Math.floor(b); if (i < 1 || j < 1 || i > n - 3 || j > n - 3) { o[0] = 40; o[1] = 60; o[2] = o[3] = 0; return o; } const u = a - i, v = b - j, k = j * n + i, q = A => (A[k] * (1 - u) + A[k + 1] * u) * (1 - v) + (A[k + n] * (1 - u) + A[k + n + 1] * u) * v; o[0] = q(this.D); o[1] = q(this.S); o[2] = q(this.X); o[3] = q(this.Z); return o; }
  // The wind makes the waves: from a light swell to a gale.
  wind(dt = 9) { const w = this.k += (clamp((U.uWind.value - 1) / 1.7, 0, 1) - this.k) * Math.min(1, dt * .3), s = U.uStorm.value, a0 = Math.atan2(DIR[0], DIR[1]), u = this.u; let top = 0; for (let i = 0; i < N; i++) { const q = SET[i], a = a0 + q[3], K = TAU / q[0], A = lerp(q[1], q[2], Math.max(w * .8, s)) * (1 + s * .25); u.uW.value[i].set(Math.sin(a), Math.cos(a), K, A); u.uWp.value[i].y = lerp(.78, .95, w); top += A; } u.uSf.value.y = lerp(.92, 1.25, w) + s * .3; u.uSf.value.z = lerp(.46, .68, w) + s * .3; u.uSf.value.w = Math.max(s, w * .5); u.uLook.value.set(Math.max(w, s), 0, -top * .2, top * 1.05); this.top = top; }
  step(dt) { this.t = (this.t + dt) % (TT * 256); const u = this.u; u.uSf.value.x = this.t; for (let i = 0; i < N; i++) { this.phase[i] = (this.phase[i] - Math.sqrt(G * u.uW.value[i].z) * dt) % TAU; u.uWp.value[i].x = this.phase[i]; } }
  // A ring that runs outwards on the water. k: how big the splash was.
  ring(x, z, k = .6) { const R = this.u.uRip.value; this.ri = ((this.ri || 0) + 1) % 8; R[this.ri].set(x, z, 0, Math.min(1.5, k)); }
  update(dt) { this.wind(dt); this.step(dt); for (const r of this.u.uRip.value) if (r.w > 0) { r.z += dt; if (r.z > 3.4) r.w = 0; } this.u.uRainy.value += (clamp(U.uWet.value * 1.4 - .2, 0, 1) - this.u.uRainy.value) * Math.min(1, dt); }
  beat(m, x, z) { return (this.t + Math.max(m[1], 0) + (n2(x / 33, z / 33) - .5) * 2.4 + (n2(x / 4.3 + 3, z / 4.3 + 3) - .5) * .42) / TT; }
  lee(x, z) { const a = (x + 455) / 27, b = (z - 846) / 15; return 1 - .66 * Math.exp(-a * a - b * b) * (.45 + .55 * this.u.uSf.value.w); }
  // The wave that rolls in at a place. Fills o: height, push, breaking, lip, metres behind the top, wave number
  surf(x, z, m, o) { const E = Math.hypot(m[2], m[3]); o[0] = o[1] = o[2] = o[3] = 0; o[4] = 99; o[5] = 0; if (m[0] < -1.5 || m[1] > 19 || E < .02) return o; const ph = this.beat(m, x, z), k = Math.floor(ph + .5), u = (ph - k) * TT, d = Math.max(m[0], .02), c = Math.sqrt(G * clamp(d, .3, 9)), X = u * c, s = this.u.uSf.value; let H = E * this.lee(x, z) * s.y * this.big(k & 255, x, z) * Math.pow(clamp(d / 3, .12, 4), -.22) * sm(19, 9, m[1]); const g = H / d, br = sm(.5, .92, g), st = sm(.18, .62, g); H = Math.min(H, .78 * d + .07); const Lf = lerp(c * .95, Math.max(.84 - .42 * sm(.10, .45, H), H * .95), st), Lb = lerp(c * .95, c * .62 + .35, st); let e = 1 / Math.cosh(clamp(X / (X < 0 ? Lf : Lb), -9, 9)); e *= e; const w = sm(TT / 2, TT / 2 - .9, Math.abs(u)); o[0] = H * (e - .16) * w; o[1] = H * e * (.35 * st * e + 1.25 * sm(.5, .74, g) * sm(1.35, .95, g) * e); o[2] = br * w; o[3] = e * sm(.46, .72, g) * sm(1.7, 1, g) * w; o[4] = X; o[5] = k; return o; }
  big(k, x, z) { return (.56 + .44 * Math.sin(k * .9) * Math.sin(k * .37 + 2)) * (.5 + .95 * n2(x / 41 + k * 7.3, z / 41 + k * 3.1)); }
  runs(k, x, z) { return (.62 + .38 * Math.sin(k * .9) * Math.sin(k * .37 + 2)) * (.42 + 1.05 * n2(x / 7.5 + k * 5.1, z / 7.5 + k * 8.7)) * (.7 + .5 * n2(x / 2.6 + k * 3.7, z / 2.6 + k * 3.7)); }
  // How high the sheet of water stands on the beach here.
  level(x, z, m) { const E = Math.hypot(m[2], m[3]) * this.u.uSf.value.z, ph = this.beat(m, x, z), k = Math.floor(ph), u = (ph - k) * TT, f = a => a < 0 ? 0 : a < 1.9 ? 1 - (1 - a / 1.9) ** 2 : Math.max(0, 1 - (a - 1.9) ** 2 / 16.8); return Math.max(E * this.runs(k & 255, x, z) * f(u), E * this.runs((k - 1) & 255, x, z) * f(u + TT)) * 1.06 - .07; }
  // Where the water that rests at (x, z) is now: o = [x, y, z, squeeze]
  at(x, z, o) { const m = this.map(x, z, this._m || (this._m = [0, 0, 0, 0])), W = this.u.uW.value, P = this.u.uWp.value; const le = this.lee(x, z); let X = x, Y = 0, Z = z, j = 0; for (let i = 0; i < N; i++) { const w = W[i], K = w.z, A = le * w.w * (.82 + .34 * Math.sin(x * K * .21 + z * K * .13 + i * 1.7) * Math.sin(z * K * .17 - x * K * .08 + i * 2.3)) * sm(0, .15, m[0] * K / TAU); if (A < 1e-4) continue; const t = K * (w.x * x + w.y * z) + P[i].x, c = Math.cos(t), s = Math.sin(t); X -= P[i].y * A * w.x * s; Z -= P[i].y * A * w.y * s; Y += A * c; j += A * K * c; } const S = this.surf(x, z, m, this._s || (this._s = [0, 0, 0, 0, 0, 0])), E = Math.hypot(m[2], m[3]) || 1; o[0] = X + m[2] / E * S[1]; o[1] = Y + S[0] + (m[0] < 1.5 ? this.level(x, z, m) * sm(1.5, .05, m[0]) : 0); o[2] = Z + m[3] / E * S[1]; o[3] = j; return o; }
  // How high the water stands above or below its rest at a place.
  height(x, z) { const o = this._o || (this._o = [0, 0, 0, 0]); let a = x, b = z; for (let i = 0; i < 3; i++) { this.at(a, b, o); a += (x - o[0]) * .8; b += (z - o[2]) * .8; } this.at(a, b, o); return o[1]; }
  // The highest water within reach of a place, also the top of a breaking wave that leans over it. The eye keeps out of that.
  over(x, z, r = .7) { const m = this.map(x, z, this._v || (this._v = [0, 0, 0, 0])), E = Math.hypot(m[2], m[3]); let y = this.height(x, z); if (m[0] < -1.5 || m[1] > 19 || E < .02) return y; const a = m[2] / E, b = m[3] / E, o = this._w || (this._w = [0, 0, 0, 0]); let u0 = 0, y0 = 0; for (let i = 0; i <= 15; i++) { const s = -4 + i * (r + 4) / 15; this.at(x + a * s, z + b * s, o); const u1 = (o[0] - x) * a + (o[2] - z) * b, y1 = o[1]; if (i && Math.min(u0, u1) < r && Math.max(u0, u1) > -r) { const l = u1 - u0 || 1e-6, p = clamp((-r - u0) / l, 0, 1), q = clamp((r - u0) / l, 0, 1); y = Math.max(y, y0 + (y1 - y0) * p, y0 + (y1 - y0) * q); } u0 = u1; y0 = y1; } return y; }
  // Lifts the eye over a wave that is about to roll through it, and lets it down again gently.
  lift(p, dt, gap = .3) { if (p.y > 4.5) { this.up = p.y; return; } const want = Math.max(p.y, this.over(p.x, p.z, 1.7) + gap), was = this.up === undefined || Math.abs(this.up - p.y) > 4 ? p.y : this.up; this.up = Math.max(p.y, was + (want - was) * Math.min(1, dt * (want > was ? 9 : 1.6))); p.y = this.up = Math.max(this.up, this.over(p.x, p.z, .45) + .16); }
  // Islands, cliffs and the pier in the water. From high up only the sky counts.
  shine(r, s, cam) { const m = this.mir; if (!m) return; if (!m.got && this.w.isles) { m.got = true; mirrored(this.w.isles); } const y = cam.position.y, k = sm(140, 60, y) * (this.w.isles ? 1 : 0); this.u.uMirK.value = k * (1 - this.k * .35); if (k > .01) m.draw(r, s, cam, 0, this.lv > 2 ? 1 : 2); }
  // Before drawing: turn the rings to the eye, and pick the lamps that count.
  look(r, cam) {
    const u = this.u, f = cam.getWorldDirection(this.fw), p = cam.position, H = Math.max(1.5, p.y); u.uEye.value.copy(p); u.uYaw.value = Math.atan2(f.x, f.z); const size = r.getDrawingBufferSize(this._z || (this._z = new T.Vector2())); u.uPx.value = 2 * Math.tan(cam.fov * Math.PI / 360) / Math.max(200, size.y);
    if (Math.abs(H - (this.H || 0)) > H * .04) { this.H = H; const first = Math.max(.26, H * .035), n = this.R - 1; let a = .5, b = 14; for (let i = 0; i < 30; i++) { const q = (a + b) / 2; if (FAR * q / (Math.exp(q) - 1) / n > first) a = q; else b = q; } u.uRing.value.set(FAR / (Math.exp(a) - 1), a, n); }
    const l = this.lamps; if (l.length && U.uNight.value + (U.uSunEl.value < 3 ? 1 : 0) > .02) { const k = clamp((3 - U.uSunEl.value) / 4, U.uNight.value > .02 ? 1 : 0, 1); for (const q of l) q.d2 = (q.x - p.x) ** 2 + (q.z - p.z) ** 2; l.sort((a, b) => a.d2 - b.d2); for (let i = 0; i < 4; i++) { const q = l[i]; if (q) u.uLp.value[i].set(q.x, q.y, q.z, k); } } else for (const q of u.uLp.value) q.w = 0;
  }
  // The ground under and beside the water: sand, the wet edge, the thin sheet with its foam, light dancing on the bottom.
  patch() {
    const m = this.w.groundMat, lv = this.lv; let v = m.vertexShader, f = m.fragmentShader, ok = 0; const sub = (s, a, b) => { if (!s.includes(a)) { console.warn('sea: the ground has changed', a.slice(0, 40)); return s; } ok++; return s.replace(a, () => b); };
    v = sub(v, 'uniform highp sampler2D uH;', 'uniform highp sampler2D uH; uniform sampler2D uMap; varying vec4 vSea;'); v = sub(v, '#include <shadowmap_vertex>', '#include <shadowmap_vertex>\n { vec2 su = vP.xz / 3072. + .50048828; vSea = textureLod(uMap, su, 0.); vSea.x = h; }');
    f = sub(f, 'uniform vec2 uGapY; varying vec3 vP, vG;', `uniform vec2 uGapY; varying vec3 vP, vG; varying vec4 vSea; ${SURF.replace('uniform sampler2D uMap; ', '').replace(/vec4 mapAt.*\n/, '')} ${SWASH}`);
    f = sub(f, 'float wet = 1. - smoothstep(.3, 2.2, vP.y + w3 * .6); alb *= mix(1., .45, wet);', `float wet = 0.; vec4 Sw = vec4(0.); float sandy = 0., seaN = 0.; if (vP.y < 3.6) { float E2 = length(vSea.zw), flat2 = smoothstep(.10, .03, steep), h0 = vP.y; sandy = beach * (1. - rocky) * smoothstep(3.1, 1.9, h0 + w2 * .9) * smoothstep(-30., -8., h0) * max(flat2, smoothstep(0., -2., h0) * smoothstep(.3, .12, steep)); vec2 rp = vP.xz; float gr = close > 0. ? vn(rp * 95.) * .45 + vn(rp * 41. + 3.) * .35 + hash(floor(rp * 420.)) * .2 : .5; vec3 sand = mix(vec3(.50, .43, .335), vec3(.38, .325, .26), smoothstep(.25, .8, vn(rp * .33) * .6 + w2 * .4)) * (.82 + .36 * mix(.5, gr, close)); float peb = smoothstep(.52, .78, vn(rp * .21 + 7.) * .55 + vn(rp * .9) * .35 + smoothstep(.7, 1.6, h0) * .3); sand = mix(sand, sh * 1.5, peb * .0); alb = mix(alb, sand, sandy);
  float splash = E2 * uSf.z * 1.15; wet = max(smoothstep(splash + .12, splash * .5, h0 + (w3 - .5) * .22), smoothstep(.12, -.05, h0)); wet *= mix(.85, 1., sandy); if (h0 < 1.7 && h0 > -.9 && dist < 380. && E2 > .02) { Sw = swash(rp, vec4(-h0, 0., vSea.zw), h0, 0., 0.); wet = max(wet, Sw.w); if (Sw.x > 0.) wet = 1.; }
  alb *= mix(1., mix(.42, .5, sandy), wet); if (rocky > .1 && h0 < 1.3) { float alg = smoothstep(splash * .8 + .15, -.1, h0 + (w3 - .5) * .5) * smoothstep(.3, .6, w2 + (w3 - .5) * .5); alb = mix(alb, vec3(.022, .032, .010), alg * rocky * .8); alb = mix(alb, vec3(.20, .19, .16), smoothstep(.62, .8, vn(rp * 5.)) * smoothstep(.0, .25, h0) * smoothstep(splash + .2, splash * .5, h0) * rocky * .35); } }`);
    f = sub(f, 'float sh1 = getShadowMask() *', `float shM = getShadowMask(); if (vP.y < 0. && uSub.x < .5) shM = mix(shM, 1., .74 * smoothstep(.05, 1.1, -vP.y)); float sh1 = shM *`); // water scatters the light: shadows on the bottom are faint
    f = sub(f, 'n = normalize(n + d * close * mix(.8, .5, sn));', `n = normalize(n + d * close * mix(.8, .5, sn) * (1. - sandy * .95)); if (sandy > .02) { vec2 q4 = vP.xz; float a4 = vn(q4 * 1.3) * 6. + (q4.x * .9 + q4.y * .25) * 9., rp4 = sin(a4) * .5 * smoothstep(.45, .75, vn(q4 * .4 + 9.)) + (vn(q4 * 13.) - .5) * .7; n = normalize(n + vec3(rp4 * .10, 0., (vn(q4.yx * 11. + 3.) - .5) * .09) * close * sandy * (1. - Sw.x)); }`);
    f = sub(f, 'if (vP.y < 0.) col *= exp(vP.y * vec3(.5, .22, .16));', `if (vP.y < 2.5) { float g2 = sandy * wet; if (Sw.z > 0. || g2 > .02) { vec3 nf = normalize(mix(n, normalize(vG), .85)); float nv2 = max(dot(nf, V), .02), fr2 = .02 + .98 * pow(1. - nv2, 5.), gloss = max(max(Sw.x, Sw.z * .85) * smoothstep(-.4, .1, vP.y), g2 * .22); vec3 rr = reflect(-V, nf); rr.y = abs(rr.y); vec3 mir = skyAt(normalize(rr), mix(5., 1.5, max(Sw.x, Sw.z))); vec3 hh = normalize(V + uSun); mir += uSunCol * sh1 * min(pow(max(dot(nf, hh), 0.), mix(90., 420., Sw.z)) * mix(4., 14., Sw.z), 9.); col = mix(col, mir, fr2 * gloss); } }
 if (vP.y < 0.) { if (dist < 70. && uNight < .5 && vP.y > -7.) { vec2 q3 = vP.xz + uSun.xz / max(uSun.y + .9, .5) * vP.y; float c1 = subNet(q3 * 7.1 + 3.), c2 = subNet(q3 * 3.9), c0 = c1 * c2 * 1.6 + mix(c1, c2, smoothstep(-.3, -1.6, vP.y)) * .30; c0 *= .22 + 1.15 * vn(q3 * 1.4 + vec2(uTime * .10, -uTime * .07)); col += alb * uSunCol * sh1 * (c0 * .80 - .08) * exp(vP.y * .30) * smoothstep(0., -.6, vP.y) * smoothstep(70., 18., dist) * (.3 + .7 * smoothstep(.35, .8, normalize(vG).y)); } col *= exp(vP.y * vec3(.62, .17, .20)); if (uSub.x < .5) col *= mix(1., .22, smoothstep(2.2, 6., -vP.y)); }`);
    Object.assign(m.uniforms, { uMap: { value: this.tex }, uSf: this.u.uSf }); m.vertexShader = v; m.fragmentShader = f; m.needsUpdate = true; this.patched = ok; void lv;
  }
}
