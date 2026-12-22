// Light, sky and haze shared by everything in the world.
import * as T from '../vendor/three.module.js';
export const SUN_AZ = Math.atan2(-1, .55);          // the sun always sets over the sea in the west
const v3 = (r, g, b) => new T.Vector3(r, g, b);
export const U = { uSkyA: { value: null }, uSkyB: { value: null }, uSkyMix: { value: 0 }, uGain: { value: new T.Vector2(1, 1) }, uSunAz: { value: SUN_AZ }, uSun: { value: v3(0, 1, 0) }, uSunCol: { value: v3(1, 1, 1) }, uSunEl: { value: 8 }, uAmb: { value: 1 }, uHaze: { value: v3(.00016, .004, 1) }, uTime: { value: 0 }, uFace: { value: null }, uLandS: { value: 3072 }, uWind: { value: 1 }, uSnow: { value: 330 }, uNight: { value: 0 }, uFire: { value: [new T.Vector4(0, -999, 0, 1), new T.Vector4(0, -999, 0, 1)] }, uFireC: { value: [v3(0, 0, 0), v3(0, 0, 0)] } };
// How the world looks through the day. sky: which two photos, mix between them; el: sun height in degrees.
export const DAY = [
  { t: 0, a: 0, b: 0, mix: 0, el: 13, sun: [4.6, 3.6, 2.5], amb: 1.3, gain: [1.15, 1.15], haze: .00012 },
  { t: .45, a: 0, b: 1, mix: .25, el: 8.5, sun: [4.8, 3.2, 1.85], amb: 1.5, gain: [1.05, .5], haze: .00013 },
  { t: .8, a: 0, b: 1, mix: .85, el: 5, sun: [4.6, 2.65, 1.35], amb: 2.1, gain: [.9, .5], haze: .00013 },
  { t: 1, a: 1, b: 2, mix: .12, el: 3, sun: [3.9, 1.95, .95], amb: 2.4, gain: [.46, .45], haze: .00013 },
  { t: 1.35, a: 1, b: 2, mix: .8, el: .8, sun: [1.5, .7, .55], amb: 2.2, gain: [.42, .42], haze: .00014 },
  { t: 2, a: 1, b: 2, mix: 1, el: -1.5, sun: [.12, .09, .16], amb: 1.8, gain: [.6, .42], haze: .0002 },
  { t: 2.18, a: 1, b: 2, mix: 1, el: -1.6, sun: [0, 0, 0], amb: 1.9, gain: [.3, .2], haze: .00019 },
  { t: 2.22, a: 1, b: 2, mix: 1, el: 27, sun: [0, 0, 0], amb: 1.9, gain: [.26, .17], haze: .00018 },
  { t: 2.6, a: 1, b: 2, mix: 1, el: 31, sun: [.2, .29, .46], amb: 2, gain: [.06, .05], haze: .00015 } ];      // from 2.2 on, the "sun" is the moon
export const AIR = `
uniform sampler2D uSkyA, uSkyB; uniform float uSkyMix, uSunAz, uSunEl, uAmb, uTime; uniform vec2 uGain; uniform vec3 uSun, uSunCol, uHaze; uniform float uNight; uniform vec4 uFire[2]; uniform vec3 uFireC[2];
vec3 fireAt(vec3 p, vec3 n) { vec3 o = vec3(0.); for (int i = 0; i < 2; i++) { vec3 d = uFire[i].xyz - p; float r = uFire[i].w, l = length(d) + .001; o += uFireC[i] * (max(dot(n, d / l), 0.) * .82 + .18) / (1. + l * l / (r * r)) * smoothstep(r * 6., r * 1.5, l); } return o; }
vec3 skyDec(vec3 c) { c = min(pow(c, vec3(2.2)), vec3(.986)); return c / (1. - c); }
vec2 skyUV(vec3 d) { return vec2(.5 - (atan(d.x, d.z) - uSunAz) / 6.2831853, 1. - clamp((90. - degrees(asin(clamp(d.y, -1., 1.)))) / 95.4, .002, .985)); }
vec3 skyAt(vec3 d, float lod) { vec2 u = skyUV(d); vec3 c = mix(skyDec(textureLod(uSkyA, u, lod).rgb) * uGain.x, skyDec(textureLod(uSkyB, u, lod).rgb) * uGain.y, uSkyMix); return mix(c, dot(c, vec3(.34)) * vec3(.42, .66, 1.25) + vec3(.0016, .0032, .0075), uNight); }
vec3 skyLight(vec3 n) { vec3 d = normalize(vec3(n.x, max(n.y, 0.) * .8 + .22, n.z)); vec3 up = skyAt(d, 7.); vec3 low = skyAt(normalize(vec3(n.x, .12, n.z)), 7.) * vec3(.26, .25, .22); return mix(low, up, smoothstep(-.9, .55, n.y)) * uAmb; }
float hazeAt(vec3 cam, vec3 p) { vec3 v = p - cam; float l = length(v), k = uHaze.y, h = v.y * k; float f = abs(h) > .001 ? (1. - exp(-h)) / h : 1.; return 1. - exp(-l * uHaze.x * uHaze.z * (exp(-max(cam.y, 0.) * k) * f * 1.5 + .22)); }
vec3 inHaze(vec3 col, vec3 cam, vec3 p) { vec3 d = normalize(p - cam); float a = hazeAt(cam, p); vec3 h = skyAt(normalize(vec3(d.x, max(d.y, 0.) * .5 + .035, d.z)), 5.); float m = max(h.r, max(h.g, h.b)); h /= 1. + max(0., m - .9) * .42; return mix(col, h, a); }
`;
export const LAND = `uniform sampler2D uFace; uniform float uLandS; vec3 faceAt(vec2 p) { return texture2D(uFace, p / uLandS + .5).rgb; }
float sunOn(float b) { float h = b * b * 45.; return smoothstep(h - .9, h + 1.3, uSunEl + .4); }`;
export const pick = (...k) => Object.fromEntries(k.map(n => [n, U[n]])); export const airU = () => pick('uSkyA', 'uSkyB', 'uSkyMix', 'uSunAz', 'uSunEl', 'uAmb', 'uTime', 'uGain', 'uSun', 'uSunCol', 'uHaze', 'uFace', 'uLandS', 'uSnow', 'uWind', 'uNight', 'uFire', 'uFireC');
export const LIMIT = { size: 4096 };
export function smaller(t) { const i = t.image, w = i && i.width, k = w ? LIMIT.size / Math.max(w, i.height) : 1; if (k >= 1) return t; const c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(i.height * k); const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(i, 0, 0, c.width, c.height); if (i.close) i.close(); t.image = c; t.needsUpdate = true; return t; }
export function texture(url, o = {}) { return new Promise((ok, no) => new T.TextureLoader().load(url, t => { if (!o.alpha) smaller(t); t.wrapS = t.wrapT = o.clamp ? T.ClampToEdgeWrapping : T.RepeatWrapping; t.colorSpace = o.srgb ? T.SRGBColorSpace : T.NoColorSpace; t.anisotropy = o.aniso || 1; if (o.flip === false) t.flipY = false; if (o.nomip) { t.generateMipmaps = false; t.minFilter = T.LinearFilter; } t.needsUpdate = true; ok(t); }, undefined, no)); }
// Standard materials join the same haze and the same mountain shadow. snow and moss settle on ledges.
export function real(m, o = {}) {
  m.onBeforeCompile = s => { Object.assign(s.uniforms, airU(), o.uniforms || {}); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp; varying vec3 vWn;' + (o.vHead || '')).replace('#include <begin_vertex>', '#include <begin_vertex>\n' + (o.vert || '')).replace('#include <fog_vertex>', `vec4 wq = vec4(transformed, 1.); vec3 wn = objectNormal;\n#ifdef USE_INSTANCING\n wq = instanceMatrix * wq; wn = mat3(instanceMatrix) * wn;\n#endif\n vWp = (modelMatrix * wq).xyz; vWn = normalize(mat3(modelMatrix) * wn);`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp; varying vec3 vWn;' + AIR + LAND + (o.head || '')).replace('#include <map_fragment>', '#include <map_fragment>\n' + (o.color || '')).replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n vec3 nW = normalize((vec4(normal, 0.) * viewMatrix).xyz);\n' + (o.normal || '')).replace('#include <lights_fragment_end>', `#include <lights_fragment_end>\n float msh = ${o.noMountainShade ? '1.' : 'sunOn(faceAt(vWp.xz).b)'}; reflectedLight.directDiffuse *= msh; reflectedLight.directSpecular *= msh; if (uFireC[0].r + uFireC[1].r > .001) reflectedLight.directDiffuse += diffuseColor.rgb * fireAt(vWp, nW) * .6; ${o.light || ''}`).replace('#include <opaque_fragment>', `outgoingLight = inHaze(outgoingLight, cameraPosition, vWp);\n#include <opaque_fragment>`); if (o.after) o.after(s); };
  m.customProgramCacheKey = () => 'real' + (o.key || ''); return m;
}
