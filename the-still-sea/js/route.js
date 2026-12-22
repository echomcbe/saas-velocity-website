// Where everything is. Built from a fixed seed, so the world is the same every time.
import { Sea } from './sea.js';

export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export const HALF_WIDTH = 620;

// The harbour light, then the five you have to light.
export const LAMPS = [
  { name: 'Harbour Light', x: 46, z: 70, tall: 30, lit: true },
  { name: 'Gull Rock', x: 60, z: -1520, tall: 34 },
  { name: 'Shipwright Light', x: -150, z: -3330, tall: 40 },
  { name: 'Whale Point', x: 130, z: -5340, tall: 36 },
  { name: 'Storm Light', x: -110, z: -7360, tall: 48 },
  { name: 'Last Light', x: 30, z: -9280, tall: 42 },
];
export const ROCK = 17;          // radius you cannot ride through
export const LIGHT_AT = 62;      // ride this close and the flame jumps across

const ease = t => t * t * (3 - 2 * t);
// The natural line from lamp to lamp, with a lazy weave in it.
export function pathX(z) {
  let i = 0;
  while (i < LAMPS.length - 2 && z < LAMPS[i + 1].z) i++;
  const a = LAMPS[i], b = LAMPS[i + 1];
  const t = Math.min(1, Math.max(0, (a.z - z) / (a.z - b.z)));
  const ax = i === 0 ? 0 : a.x - 40, bx = b.x - 40;
  return ax + (bx - ax) * ease(t) + 58 * Math.sin(z / 175) * Math.sin(Math.PI * t);
}

export function buildRoute(sea = new Sea()) {
  const r = rng(11), embers = [], letters = [], buoys = [], drafts = [];
  const nearLamp = z => LAMPS.some(l => Math.abs(l.z - z) < 90);

  // Strings of embers: some lie along the ice, some hang in the air past a crest.
  for (let z = -130; z > -9160; z -= 74 + r() * 50) {
    if (nearLamp(z)) continue;
    const x0 = pathX(z) + (r() - 0.5) * 44, swing = (r() - 0.5) * 22;
    // Find the next crest ahead.
    let cz = z, best = -1e9;
    for (let q = z; q > z - 110; q -= 3) { const h = sea.height(x0, q); if (h > best) { best = h; cz = q; } }
    const air = r() < 0.45 && z < -500;
    if (air) {
      for (let i = 0; i < 7; i++) {
        const q = cz - 6 - i * 8.5, k = i / 6;
        embers.push({ x: x0 + swing * k, z: q, y: Math.max(sea.height(x0 + swing * k, q) + 1.6, best + 1.5 + 5 * Math.sin(k * 2.4) - k * k * 5) });
      }
      z = Math.min(z, cz - 40);
    } else {
      for (let i = 0; i < 6; i++) {
        const q = z - i * 9, x = x0 + swing * Math.sin(i * 0.8);
        embers.push({ x, z: q, y: sea.height(x, q) + 1.3 });
      }
    }
  }

  // Warm air rising: spread the coat here and it lifts you.
  const draft = (x, z, r0, top) => drafts.push({ x, z, r: r0, top, base: sea.height(x, z) });
  draft(-40, -4560, 26, 62); draft(35, -4700, 26, 78);
  draft(-60, -6350, 28, 80); draft(10, -6720, 28, 80);
  draft(-30, -8250, 28, 70); draft(20, -8560, 28, 74);
  for (const d of drafts) for (let i = 0; i < 9; i++) {
    const a = i * 0.9;
    embers.push({ x: d.x + Math.cos(a) * 9, z: d.z + Math.sin(a) * 9, y: d.base + 9 + i * ((d.top - 14) / 9) });
  }

  // Bell buoys: where you wake up if the flame goes out.
  for (let z = -620; z > -9100; z -= 620) {
    if (LAMPS.some(l => Math.abs(l.z - z) < 260)) continue;
    const x = pathX(z) + (r() < 0.5 ? -13 : 13);
    buoys.push({ x, z, y: sea.height(x, z) });
  }

  // Paper boats with letters in them, a little off the easy line.
  for (const [z, off, up] of [[-430, 80, 0], [-1130, -120, 0], [-1880, 130, 0], [-2700, -150, 0], [-3050, 60, 9], [-3820, 160, 0],
    [-4705, 0, 40], [-5060, -170, 0], [-6010, 140, 0], [-6725, 0, 46], [-7900, -160, 0], [-8565, 0, 44]]) {
    const x = pathX(z) + off;
    letters.push({ x: up > 30 ? drafts.reduce((a, b) => (Math.abs(b.z - z) < Math.abs(a.z - z) ? b : a)).x : x, z, y: 0, up });
    const l = letters[letters.length - 1];
    l.y = sea.height(l.x, l.z) + 1.5 + up;
  }
  return { embers, letters, buoys, drafts };
}
