// Self-check of all creature motion: node tools/motion_check.mjs [id,id|all] [action,action|all]      no browser; ends with code 1 when something is wrong
// Every creature (also those that still borrow a relative's body) does every action, every gait, flight, dives, swimming and turns on a hill. It fails on:
//   a bone that is not a number, a bone far outside the body, a body that leaves its place, an action without a length, the rescue in Animator.update having to step in.
// Then it feeds bad numbers on purpose (speed, look, place, a poisoned spring) and checks that the creature is whole again in the next frame.
import fs from 'node:fs'; import path from 'node:path'; import { registerHooks } from 'node:module'; import { fileURLToPath, pathToFileURL } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), V3 = path.join(ROOT, 'vendor/three/'), url = (x) => ({ url: pathToFileURL(x).href, shortCircuit: true }), here = pathToFileURL(ROOT).href;
registerHooks({ resolve: (s, c, n) => (s === 'three' ? url(V3 + 'three.module.min.js') : s.startsWith('three/addons/') ? url(V3 + 'addons/' + s.slice(13)) : n(s, c)), load: (u, c, n) => (u.endsWith('.js') && u.startsWith(here) ? n(u, { ...c, format: 'module' }) : n(u, c)) });
globalThis.self ??= globalThis; globalThis.ProgressEvent ??= class {}; globalThis.fetch = async (r) => { const f = fileURLToPath(r.url || String(r)); return fs.existsSync(f) ? new Response(fs.readFileSync(f)) : new Response('', { status: 404 }); };
const said = [], warn = console.warn, err = console.error; console.warn = (...a) => { const t = a.join(' '); if (/^motion:/.test(t)) said.push(t); }; console.error = (...a) => { const t = a.join(' '); if (!/texture/i.test(t)) err(t); };
const { Vector3 } = await import('three'), { loadCreature, creatureTables } = await import(pathToFileURL(path.join(ROOT, 'js/creatures/model.js'))), { Animator } = await import(pathToFileURL(path.join(ROOT, 'js/creatures/anim.js')));
const ACTS = 'bite slash slam charge cast roar tail guard hit stagger dodge special faint sleep wake eat happy sad evolve wear jump land takeoff tagin work_dig work_chop work_carry work_water work_blow work_craft patrol'.split(' ');
const MOVES = [['stand', {}], ['walk', { speed: 1.4 }], ['run', { speed: 7 }], ['turn', { yaw: 3 }], ['fly', { speed: 8, mode: 'air', y: 0 }], ['dive', { speed: 9, mode: 'air', y: -18 }], ['drop', { mode: 'ground', air: true, y: -34 }], ['swim', { speed: 3, mode: 'water' }]];
const T = await creatureTables(), [, , who = 'all', what = 'all'] = process.argv, ids = who === 'all' ? Object.keys(T.byId) : who.split(','), acts = what === 'all' ? ACTS : what.split(','), DT = 1 / 30, p = new Vector3(), mid = new Vector3(), hill = (x) => 0.18 * x; let bad = 0, frames = 0; const t0 = Date.now(), bodies = new Set();
globalThis.game = { world: { groundAt: (x) => hill(x) } }; let seed = 7; Math.random = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
for (const id of ids) {
  const faults = [], m = await loadCreature(id, { far: true }); if (!m.root) { console.log(id, 'has no body at all'); bad++; continue; } bodies.add(m.info.key); const an = new Animator(m.root, T.byId[id] || {}, { ...m.info, far: false }), R = an.rig, root = m.root;
  R.p.forEach((q) => mid.add(q)); mid.set(0, 0, 0); for (const q of R.p) mid.add(q); mid.divideScalar(R.n); let size = 0.2; for (const q of R.p) size = Math.max(size, q.distanceTo(mid)); const far = 3.2 * size + 0.3; let label = '', loco = {}, yaw = 0; const seen = said.length;
  const step = () => { // one frame of a small world with a hill
    frames++; const v = loco.speed || 0; yaw += (loco.yaw || 0) * DT; root.position.x += Math.sin(yaw) * v * DT; root.position.z += Math.cos(yaw) * v * DT; root.position.y = loco.mode === 'air' || loco.air ? Math.max(hill(root.position.x) + 1, root.position.y + (loco.y || 0) * DT) : hill(root.position.x) + (loco.mode === 'water' || an.floats ? size : 0); root.rotation.y = yaw;
    an.setLocomotion({ speed: v, turn: loco.yaw || 0, mode: loco.mode || (an.floats ? 'water' : 'ground'), climb: loco.y || 0, air: !!loco.air }); an.update(DT); root.updateMatrixWorld(true);
    for (let i = 0; i < R.n; i++) { const b = an.bones[i]; if (!b) continue; b.getWorldPosition(p).sub(root.position); const d = p.length(); if (!(d < far)) { faults.push(`${label}: ${R.names[i]} ${Number.isFinite(d) ? (d / size).toFixed(1) + ' body lengths away' : 'not a number'}`); return false; } } return true;
  };
  const run = (name, sec) => { label = name; for (let i = 0; i < sec / DT; i++) if (!step()) return; };
  for (const [name, o] of what === 'all' ? MOVES : MOVES.slice(0, 1)) { loco = o; if (o.y < 0) root.position.y += 40; run(name, 1.2); } loco = {};
  for (const a of acts) { let sec; try { sec = an.play(a, { quick: a.length % 2 === 0, dir: p.set(1, 0, 0.4) }); } catch (e) { faults.push(a + ': ' + e.message); continue; } if (!(sec > 0 && sec < 20)) faults.push(`${a}: length ${sec}`); run(a, Math.min(3.2, (sec || 1) + 0.2)); an.release(0.1); an.cancel(0.1); run(a + ' end', 0.25); }
  if (said.length > seen) faults.push('rescued: ' + said.slice(seen).join('; '));
  // bad numbers on purpose
  const hurt = [['speed', () => an.setLocomotion({ speed: NaN, turn: Infinity, climb: NaN })], ['look', () => an.lookAt(new Vector3(NaN, 0, 0))], ['place', () => { root.position.x = NaN; an.update(DT); root.position.x = 0; }], ['inside', () => { an.ly.x = NaN; an.pitchS.v = NaN; an.vel.x = NaN; an.baseY = NaN; }]];
  if (!bodies['t' + m.info.key]) { bodies['t' + m.info.key] = 1; for (const [n, f] of hurt) { f(); an.update(DT); label = 'bad ' + n; loco = {}; for (let i = 0; i < 20; i++) if (!step()) break; an.lookAt(null); } if (said.length > seen + 1) faults.push('told more than once'); }
  if (faults.length) { bad++; console.log(id.padEnd(13), (m.info.placeholder ? 'as ' + m.info.key : '').padEnd(14), faults.slice(0, 5).join(' | ')); } an.dispose(); m.info.dispose?.();
}
console.log(`${ids.length} creatures on ${bodies.size} bodies, ${acts.length} actions and ${MOVES.length} ways to move, ${frames} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s: ${bad ? bad + ' WRONG' : 'all sound'}`); process.exit(bad ? 1 : 0);
