// The special look of a forged creature: it has the body of a relative, painted anew in three tones and one accent, with its own light.
//   applyVariant(info, {tones: [dark, middle, light], accent, sat: [from, to], hue, glow, shine, amount, lift})   info = what creatures/model.js gives for a loaded body
// The painted shadows, scales and hairs of the skin stay; only the colours are new. The accent goes where the old skin was colourful (sat says how colourful); hue: ['#3a9a30', .35, .7] keeps it to the parts that had about this colour.
import * as THREE from 'three';

const HEAD = 'uniform vec3 vtA,vtB,vtC,vtS,vtG; uniform vec4 vtK; uniform vec2 vtR; uniform vec4 vtH; uniform float vtN;\n';
const SKIN = `{ vec3 o=diffuseColor.rgb; float hi=max(o.r,max(o.g,o.b)), lo=min(o.r,min(o.g,o.b)), sa=(hi-lo)/max(hi,.02), l=pow(clamp(dot(o,vec3(.3,.59,.11)),0.,1.),vtK.y); float ac=smoothstep(vtR.x,vtR.y,sa)*smoothstep(.02,.1,hi); vec3 hq=o-(o.r+o.g+o.b)/3.; ac*=mix(1.,smoothstep(vtH.w,vtN,dot(hq/max(length(hq),1e-4),vtH.xyz)),step(.01,vtN));
  vec3 c=l<.42?mix(vtA,vtB,smoothstep(0.,.42,l)):mix(vtB,vtC,smoothstep(.42,.95,l)); c*=.72+.5*l; vec3 s=vtS*(.3+1.25*l); s=mix(s,vec3(1.),smoothstep(.75,1.,l)*.35); c=mix(c,s,ac*vtK.z); diffuseColor.rgb=mix(o,c,vtK.x); }\n`;
export function applyVariant(info, v) {
  if (!v?.tones || !info?.materials || info.variant) return false; info.variant = v; const c = (x, d) => ({ value: new THREE.Color(x || d) }), r = v.sat || [0.45, 0.75], h = new THREE.Color(v.hue?.[0] || '#000000'), hm = (h.r + h.g + h.b) / 3, hv = new THREE.Vector3(h.r - hm, h.g - hm, h.b - hm).normalize();
  const u = { vtA: c(v.tones[0]), vtB: c(v.tones[1]), vtC: c(v.tones[2]), vtS: c(v.accent, v.tones[1]), vtG: c(v.glow, '#ffffff'), vtK: { value: new THREE.Vector4(v.amount ?? 0.92, v.lift ?? 0.6, v.accent ? 1 : 0, v.glow ? 0.9 : 0) }, vtR: { value: new THREE.Vector2(r[0], r[1]) }, vtH: { value: new THREE.Vector4(hv.x, hv.y, hv.z, v.hue?.[1] ?? 0) }, vtN: { value: v.hue ? v.hue[2] ?? 0.9 : 0 } };
  for (const m of info.materials) {
    if (m.userData.eye || /E$/.test(m.customProgramCacheKey?.() || '')) continue; const old = m.onBeforeCompile, key = m.customProgramCacheKey?.() || '';
    m.onBeforeCompile = function (s, R) { old?.call(m, s, R); Object.assign(s.uniforms, u); let f = HEAD + s.fragmentShader; f = f.includes('uTint.a);') ? f.replace('diffuseColor.rgb=mix(diffuseColor.rgb, uTint.rgb', SKIN + 'diffuseColor.rgb=mix(diffuseColor.rgb, uTint.rgb') : f.replace('#include <color_fragment>', '#include <color_fragment>\n' + SKIN); s.fragmentShader = f.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n{ float e=max(totalEmissiveRadiance.r,max(totalEmissiveRadiance.g,totalEmissiveRadiance.b)); totalEmissiveRadiance=mix(totalEmissiveRadiance,vtG*e,vtK.w); }'); };
    m.customProgramCacheKey = () => key + 'V'; m.needsUpdate = true;
  }
  info.setGlow?.(v.shine ?? 0.3, v.glow); return true;
}
