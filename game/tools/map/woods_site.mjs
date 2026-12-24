// The land without a browser, with everything the plants ask about it (same start as js/world/flora/bake_built.mjs).
import fs from 'node:fs'; import zlib from 'node:zlib'; import { registerHooks } from 'node:module';
export async function open(R) {
  const three = 'file://' + R + 'vendor/three/three.module.min.js';
  registerHooks({ resolve: (s, c, n) => (s === 'three' ? { url: three, format: 'module', shortCircuit: true } : n(s, c)), load: (u, c, n) => n(u, u.endsWith('.js') ? { ...c, format: 'module' } : c) });
  globalThis.fetch = async (p) => new Response(fs.readFileSync(R + String(p).replace(/^\.?\//, ''))); globalThis.requestAnimationFrame = (f) => setTimeout(f, 0); globalThis.window ??= globalThis; globalThis.document ??= { createElement: () => ({ getContext: () => new Proxy({}, { get: () => () => ({ data: new Uint8ClampedArray(4) }) }) }) };
  const { World } = await import(R + 'js/world/world.js'), { Land } = await import(R + 'js/world/terrain.js'), Y = await import(R + 'js/world/layout.js'), { Site } = await import(R + 'js/world/flora/site.js'), { ground } = await import(R + 'js/world/places/isles.js');
  const land = new Land(); await land.load(() => {}); const w = Object.create(World.prototype); Object.assign(w, { land, solids: [...ground], platforms: new Map(), cells: new Map(), g: {} }); const site = new Site({ quality: { name: 'medium' }, query: new URLSearchParams('') }, w); site.setBuilt(zlib.inflateRawSync(fs.readFileSync(R + 'js/world/flora/built.bin'))); return { land, site, w, Y };
}
