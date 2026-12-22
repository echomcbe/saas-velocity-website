// Graphics tiers. rt = steps in the ray-traced water reflections, rays = steps in the volumetric light.
export const TIERS = {
  low: { name: 'low', height: 1024, clip: 64, clipS: 1.1, seaClip: 48, seaS: 1.6, seaLevels: 6, sky: 768, clouds: 10, shadow: 1024, shadowExt: 46, trace: 384, rt: 0, ao: 0, rays: 0, msaa: 0, sharp: 0, grass: 9000, grassR: 26, trees: 0.5, treeDist: 380, dpr: 1.0, minDpr: 0.55, parts: 1200 },
  medium: { name: 'medium', height: 1024, clip: 96, clipS: 0.8, seaClip: 64, seaS: 1.2, seaLevels: 7, sky: 1152, clouds: 16, shadow: 2048, shadowExt: 60, trace: 512, rt: 22, ao: 5, rays: 8, msaa: 2, sharp: 1, grass: 34000, grassR: 42, trees: 0.8, treeDist: 620, dpr: 1.25, minDpr: 0.6, parts: 2400 },
  high: { name: 'high', height: 2048, clip: 128, clipS: 0.62, seaClip: 96, seaS: 0.9, seaLevels: 7, sky: 1536, clouds: 26, shadow: 4096, shadowExt: 78, trace: 1024, rt: 48, ao: 9, rays: 18, msaa: 4, sharp: 1, grass: 90000, grassR: 62, trees: 1, treeDist: 950, dpr: 1.5, minDpr: 0.7, parts: 4000 },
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
