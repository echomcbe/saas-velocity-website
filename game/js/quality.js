// Graphics tiers. rt = steps in the ray-traced water reflections, rays = steps in the volumetric light, ao = looks for contact shade.
// boxes = the three shadow boxes, near, middle and far: [pixels, half width in metres]; taps = looks at the shadow sheet per pixel; shadowExt = how far from the eye plants keep throwing sharp shadows.
export const TIERS = {
  low: { name: 'low', patch: 24, lodK: 1.7, tex: 256, envSize: 0, boxes: [[1024, 24], [1024, 92], [1024, 340]], taps: 4, seaClip: 48, seaS: 1.6, seaLevels: 10, sky: 1024, clouds: 10, shadowExt: 26, trace: 512, rt: 0, ao: 3, rays: 5, msaa: 0, sharp: 0, grass: 9000, grassR: 26, trees: 0.5, treeDist: 420, dpr: 1.0, minDpr: 0.55, parts: 700 },
  medium: { name: 'medium', patch: 32, lodK: 2.2, tex: 512, envSize: 64, boxes: [[2048, 32], [1536, 120], [1536, 440]], taps: 8, seaClip: 64, seaS: 1.2, seaLevels: 10, sky: 1536, clouds: 16, shadowExt: 34, trace: 1024, rt: 20, ao: 6, rays: 8, msaa: 2, sharp: 1, grass: 34000, grassR: 42, trees: 0.8, treeDist: 700, dpr: 1.25, minDpr: 0.6, parts: 1500 },
  high: { name: 'high', patch: 48, lodK: 2.3, tex: 512, envSize: 128, boxes: [[3072, 42], [2048, 150], [2048, 520]], taps: 12, seaClip: 96, seaS: 0.9, seaLevels: 10, sky: 2048, clouds: 26, shadowExt: 44, trace: 1536, rt: 40, ao: 9, rays: 16, msaa: 4, sharp: 1, grass: 90000, grassR: 62, trees: 1, treeDist: 1000, dpr: 1.5, minDpr: 0.7, parts: 2800 },
};
export function detect() {
  let s = null; try { s = localStorage.getItem('rw-quality'); } catch (e) { /* storage blocked */ }
  if (s && TIERS[s]) return s;
  const touch = matchMedia('(pointer: coarse)').matches;
  let gpu = ''; try { const g = document.createElement('canvas').getContext('webgl2'), x = g.getExtension('WEBGL_debug_renderer_info'); gpu = String(x ? g.getParameter(x.UNMASKED_RENDERER_WEBGL) : g.getParameter(g.RENDERER)); g.getExtension('WEBGL_lose_context')?.loseContext(); } catch (e) { /* ignore */ }
  if (/swiftshader|llvmpipe|software/i.test(gpu)) return 'low';
  if (touch) return /Apple GPU|Adreno \(TM\) [78]|Mali-G7/.test(gpu) ? 'medium' : 'low';
  return /RTX|Radeon RX|Apple M|GTX 1[06]|Arc/i.test(gpu) ? 'high' : 'medium';
}
