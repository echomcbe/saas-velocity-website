// Takes finished creatures of another session's branch into this folder:  node tools/take.mjs origin/claude/ringbound-creatures-a leaf_07 fire_07 [--dry]
// Copies only files whose names begin with the id (model, far model, young and risen ones, script, review pictures without _wip) and joins their entries into data/models.json and data/motion.json. Nothing else is touched.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), args = process.argv.slice(2), dry = args.includes('--dry'), [ref, ...ids] = args.filter((a) => a !== '--dry');
if (!ref || !ids.length) { console.log('node tools/take.mjs BRANCH id [id...] [--dry]'); process.exit(2); }
const git = (...a) => execFileSync('git', a, { cwd: ROOT, maxBuffer: 1 << 28 }), show = (f) => git('show', `${ref}:game/${f}`), mine = (n, id) => n === id || n.startsWith(id + '_') || n.startsWith(id + '.');
const all = git('ls-tree', '-r', '--name-only', ref, 'assets/creatures', 'tools/forge/creatures', 'review/new').toString().split('\n').filter(Boolean).map((f) => f.replace(/^game\//, ''));
const put = (f, data) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f + '.new', data); fs.renameSync(f + '.new', f); };
const models = JSON.parse(show('data/models.json')), motion = JSON.parse(show('data/motion.json')).creatures; let bad = 0;
for (const id of ids) {
  const files = all.filter((f) => mine(path.basename(f), id) && !/_wip/.test(f)), glb = files.filter((f) => f.endsWith('.glb')); if (!glb.length || !models[id]) { console.log(`${id}: no packed model on ${ref}, left out`); bad++; continue; }
  for (const f of files) { const to = path.join(ROOT, f), data = show(f), old = fs.existsSync(to) ? fs.readFileSync(to) : null; if (old?.equals(data)) continue; console.log(`${old ? 'replaces' : 'new     '} ${f}  ${data.length} bytes`); if (!dry) put(to, data); }
}
const good = ids.filter((id) => models[id]); if (dry) process.exit(bad ? 1 : 0);
const mj = path.join(ROOT, 'data/models.json'), lock = mj + '.lock'; let held = false; for (let i = 0; i < 400 && !held; i++) { try { fs.closeSync(fs.openSync(lock, 'wx')); held = true; } catch (e) { await new Promise((r) => setTimeout(r, 50)); } } if (!held) { console.log('data/models.json is locked by somebody else (models.json.lock), nothing joined'); process.exit(1); }
try { const M = JSON.parse(fs.readFileSync(mj)); for (const id of good) for (const k in models) if (mine(k, id)) M[k] = models[k]; put(mj, JSON.stringify(M, null, 1) + '\n'); } finally { fs.unlinkSync(lock); }
// motion.json has one line for every creature, so only the lines that change are written anew
const mo = path.join(ROOT, 'data/motion.json'); let t = fs.readFileSync(mo, 'utf8'); for (const id of good) for (const k in motion) { if (!mine(k, id)) continue; const re = new RegExp(`^(\\s*"${k}": )\\{.*\\}(,?)$`, 'm'), s = JSON.stringify(motion[k]).replace(/":/g, '": ').replace(/,"/g, ', "'); if (!re.test(t)) { console.log(`${k}: has no line in data/motion.json here, please add it by hand`); continue; } t = t.replace(re, (_, a, c) => a + s + c); }
const seen = JSON.parse(t).creatures; for (const id of good) if (JSON.stringify(seen[id]) !== JSON.stringify(motion[id])) { console.log(`${id}: motion entry did not come over cleanly, motion.json left as it was`); process.exit(1); } put(mo, t); console.log('joined: ' + good.join(', ')); process.exit(bad ? 1 : 0);
