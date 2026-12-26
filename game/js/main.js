// Starts everything and runs the frame loop. Address options: ?flat=1 plain test field, ?only=fx,combat real versions of only these, ?q=low|medium|high, ?new=1 fresh save, ?skip=1 no title screen
import * as THREE from 'three';
import { Bus, Input, Save, Settings, loadJSON, report } from './core/core.js';
import * as stubs from './core/stubs.js';
import { TIERS, detect } from './quality.js';

const Q = new URLSearchParams(location.search);
const SYSTEMS = [ // name on `game`, stand-in class, module, exported class
  ['world', 'World', './world/world.js'], ['fx', 'FX', './combat/fx.js'], ['audio', 'Sound', './audio/audio.js'], ['people', 'People', './people/people.js'],
  ['creatures', 'Creatures', './creatures/creatures.js'], ['player', 'Player', './people/player.js'], ['rings', 'Rings', './rings/rings.js'], ['combat', 'Combat', './combat/combat.js'],
  ['wildlife', 'Wildlife', './wildlife/wildlife.js'], ['survival', 'Survival', './survival/survival.js'], ['building', 'Building', './building/building.js'], ['arena', 'Arena', './arena/arena.js'], ['extras', 'Extras', './extras/extras.js'], ['story', 'Story', './story/story.js'], ['ui', 'UI', './ui/ui.js'],
];

async function boot() {
  const canvas = document.getElementById('view'), settings = new Settings(), tier = TIERS[Q.get('q') || (settings.v.quality === 'auto' ? detect() : settings.v.quality)] || TIERS.medium;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: !tier.msaa, powerPreference: 'high-performance' }); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.setPixelRatio(Math.min(devicePixelRatio, tier.name === 'high' ? 2 : tier.name === 'medium' ? 1.5 : 1));
  const g = (window.game = { THREE, renderer, scene: new THREE.Scene(), camera: new THREE.PerspectiveCamera(58, 1, 0.12, 9000), quality: tier, bus: new Bus(), input: new Input(canvas), save: new Save(), settings, query: Q, time: 0, dt: 0, timeScale: 1, paused: false, post: null, data: {}, ready: false, frame: 0 });
  if (Q.get('new')) g.save.wipe();
  const text = document.querySelector('.boot-text'), say = (t) => { if (text) text.textContent = t; g.bus.emit('boot', t); };
  await loadData(g);
  const flat = Q.get('flat'), only = Q.get('only')?.split(',');
  for (const [key, cls, path] of SYSTEMS) {
    const wantStub = (key === 'world' && flat) || (only && !only.includes(key)); let C = stubs[cls];
    if (!wantStub) { try { const m = await import(path); if (m[cls]) C = m[cls]; } catch (e) { if (!/Failed to fetch|404|Cannot find|error loading/i.test(String(e))) report(e, 'import ' + key); else console.warn('stand-in used for ' + key); } }
    g[key] = new C(g);
  }
  for (const [key, cls] of SYSTEMS) { say({ world: 'Shaping the land', creatures: 'Calling the creatures', rings: 'Cutting the rings', ui: 'Opening your eyes' }[key] || 'Waking the world'); try { await g[key].init(); } catch (e) { report(e, 'init ' + key); g[key] = new stubs[cls](g); await g[key].init?.(); } }
  const size = () => { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); g.camera.aspect = w / h; g.camera.updateProjectionMatrix(); g.post?.size(renderer.domElement.width, renderer.domElement.height); g.bus.emit('resize', { w, h }); }; addEventListener('resize', size); size();
  if (!flat && g.world.start && Math.hypot(g.player.pos.x, g.player.pos.z) < 2) { g.player.pos.copy(g.world.start); g.player.setSpawn?.(g.world.start.clone(), 0); } // no saved place: begin where the story begins
  if (!flat && g.world.teleport) { say('Opening your eyes'); try { await g.world.teleport(g.player.pos); } catch (e) { report(e, 'first view'); } } // everything around the player stands before the curtain rises
  let begun = false; g.bus.on('game:start', () => { begun = true; }); /* whoever only looks at the title has nothing to save */
  g.ready = true; g.bus.emit('ready'); document.getElementById('boot').classList.add('done');
  let last = performance.now(); const failed = {};
  g.step = (dt) => { // one frame of game time; the test robot calls this directly to fast-forward
    g.dt = dt; g.input.begin(); const t = g.paused ? 0 : dt * g.timeScale; g.time += t; g.frame++;
    for (const [key] of SYSTEMS) { if (failed[key] > 30) continue; try { if (key === 'ui' || key === 'audio') g[key].update(dt); else if (t > 0) g[key].update(t); } catch (e) { failed[key] = (failed[key] || 0) + 1; if (failed[key] < 3) report(e, 'update ' + key); } }
    g.input.end();
  };
  g.draw = () => { if (g.post) g.post.render(g.scene, g.camera); else { renderer.setRenderTarget(null); renderer.render(g.scene, g.camera); } };
  renderer.setAnimationLoop((now) => { const dt = Math.min(0.05, Math.max(0.001, (now - last) / 1000 || 0.016)); /* the first picture can begin before `last`: never let time run backwards */ last = now; if (g.manual) return; g.step(dt); try { g.draw(); } catch (e) { failed.draw = (failed.draw || 0) + 1; if (failed.draw < 3) report(e, 'draw'); } });
  setInterval(() => { if (begun && g.ready && !g.paused && !g.combat.boss) g.save.write(); }, 30000); addEventListener('pagehide', () => { if (begun) g.save.write(); });
}

async function loadData(g) {
  const get = async (n, d) => { try { return await loadJSON(`data/${n}.json`); } catch (e) { console.warn('no data/' + n); return d; } };
  const [world, dex, places, quests, npcs, items, motion, models, villages, recipes, wildlife, food, pieces, trinkets, balance] = await Promise.all(['world', 'dex', 'places', 'quests', 'npcs', 'items', 'motion', 'models', 'villages', 'recipes', 'wildlife', 'food', 'buildparts', 'trinkets', 'balance'].map((n) => get(n, {})));
  Object.assign(g.data, { world, places, quests, npcs, items, motion, models, villages, recipes, wildlife, food, buildparts: pieces, trinkets, balance, classes: dex.classes || {}, creatures: dex.creatures || [], byId: {} }); for (const c of g.data.creatures) g.data.byId[c.id] = c;
  for (const k in dex.beyond || {}) Object.defineProperty(g.data.classes, k, { value: dex.beyond[k], configurable: true }); // 'myth': the word for a being without a class. It can be looked up, but nobody who counts the classes ever meets it: there are twelve
}
boot().catch((e) => { report(e, 'boot'); const t = document.querySelector('.boot-text'); if (t) t.textContent = 'Something went wrong while starting. Please reload the page.'; });
