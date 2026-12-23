// Ground fog with banks that drift, for everything in the world at once. js/air.js puts this into the light that all things share.
import * as T from '../vendor/three.module.js';
export const fogU = {
  uFog: { value: new T.Vector4(0, 90, 9, .8) },      // how thick (per metre), how high the top is, how soft the top is, how strong the banks are
  uFogB: { value: new T.Vector4(0, 0, 4, 0) },       // how far it has drifted (x, z), how many steps along each line of sight, how much of it is around the camera
  uFogC: { value: new T.Vector3() },                 // the sun, before the fog swallowed it
  uGloom: { value: 0 },                              // the green-grey light under a whirlwind
  uTwist: { value: new T.Vector4(0, 0, 60, 0) } };   // a whirlwind: where (x, z), how wide, how strong. js/wind.js bends the trees round it
export const FOG = `uniform vec4 uFog, uFogB; uniform vec3 uFogC; uniform float uGloom;
float fgH(vec2 p) { vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
float fgN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(fgH(i), fgH(i + vec2(1, 0)), f.x), mix(fgH(i + vec2(0, 1)), fgH(i + vec2(1, 1)), f.x), f.y); }
float fogTop(vec2 p) { return uFog.y + ((fgN((p + uFogB.xy) * .011) - .5) * 1.7 + (fgN((p + uFogB.xy * 1.5) * .043) - .5) * .7) * uFog.z; }
// How thick it is right here. 1 is the thickness in uFog.x.
float fogAt(vec3 p) { float h = smoothstep(uFog.z * .7, -uFog.z * .7, p.y - fogTop(p.xz)); if (h < .003) return 0.; vec2 q = p.xz + uFogB.xy; float b = fgN(q * .033 + p.y * .05) * .66 + fgN(q * .101 + vec2(-p.y * .15, uFogB.x * .02)) * .34; return h * mix(1., .1 + 2. * smoothstep(.3, .74, b), uFog.w); }
// How much light gets through between two places.
float fogThrough(vec3 cam, vec3 p) { vec3 v = p - cam; float L = length(v), a = 0., b = 1., hi = uFog.y + uFog.z * 1.9; if (cam.y > hi) { if (p.y > hi) return 1.; a = (cam.y - hi) / (cam.y - p.y); } else if (p.y > hi) b = (hi - cam.y) / (p.y - cam.y); a = max(a, min(b, 2.6 / L)); float len = (b - a) * L, R = min(len, 7. / uFog.x), o = 0., t0 = 0.; vec3 d = v / L, s = cam + v * a; for (int i = 0; i < 6; i++) { if (float(i) >= uFogB.z) break; float t1 = R * pow((float(i) + 1.) / uFogB.z, 1.6); o += fogAt(s + d * (t0 + t1) * .5) * (t1 - t0); t0 = t1; } return exp(-o * uFog.x); }
vec3 fogCol(vec3 d) { vec3 c = skyAt(normalize(vec3(d.x, .55, d.z)), 7.); c = mix(c, vec3(dot(c, vec3(.3, .45, .25))), .55); float s = max(dot(d, uSun), 0.); return c * mix(.95, 1.35, smoothstep(-.6, .5, d.y)) + uFogC * (.1 + .17 * pow(s, 4.) + .4 * pow(s, 36.)); }
vec3 clearHaze(vec3 c, vec3 cam, vec3 p) { return inHaze(c, cam, p); }
vec3 gloomy(vec3 c, float k) { return mix(c, dot(c, vec3(.3, .5, .2)) * vec3(.8, .96, .82) * .82, uGloom * k); }
vec3 foggy(vec3 c, vec3 cam, vec3 p) { c = inHaze(c, cam, p); if (uGloom > 0.) c = gloomy(c, .3 + .62 * smoothstep(15., 240., distance(p, cam))); if (uFog.x <= 0.) return c; return mix(fogCol(normalize(p - cam)), c, fogThrough(cam, p)); }
// For things that work out their haze per corner instead of per pixel: colour and share in one.
vec4 fogMix(vec4 h, vec3 cam, vec3 p) { if (uGloom > 0.) h.rgb = gloomy(h.rgb, .9); if (uFog.x <= 0.) return h; float t = fogThrough(cam, p), a = 1. - (1. - h.a) * t; return vec4((h.rgb * h.a * t + fogCol(normalize(p - cam)) * (1. - t)) / max(a, .0001), a); }
#define inHaze foggy
`;
