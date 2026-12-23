// syntax.mjs: finds broken brackets and missing imports in all game code within seconds. Plain "node --check file.js" misses errors in module files, so use this one.
//   node tools/syntax.mjs            all of js/ and tools/        node tools/syntax.mjs FILE ...   only these
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import vm from 'vm';
if (!vm.SourceTextModule) { const { spawnSync } = await import('child_process'); process.exit(spawnSync(process.execPath, ['--experimental-vm-modules', '--no-warnings', ...process.argv.slice(1)], { stdio: 'inherit' }).status); }
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), all = [];
const walk = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); if (e.isDirectory()) { if (!/node_modules|archive|vendor/.test(e.name)) walk(p); } else if (/\.m?js$/.test(e.name)) all.push(p); } };
const pick = process.argv.slice(2); if (pick.length) all.push(...pick.map((f) => path.resolve(f))); else { walk(path.join(ROOT, 'js')); walk(path.join(ROOT, 'tools')); }
let bad = 0; const names = new Map(), say = (f, t) => { bad++; console.log('BAD ' + path.relative(ROOT, f) + ': ' + t); };
const parse = (f) => { if (names.has(f)) return names.get(f); let r = null; try { const src = fs.readFileSync(f, 'utf8').replace(/^#!.*/, ''); if (/^\s*(import|export)\b/m.test(src) || f.endsWith('.mjs')) { const m = new vm.SourceTextModule(src, { identifier: f }); r = { m, src }; } else new vm.Script(src, { filename: f }); } catch (e) { say(f, String(e.stack).split('\n').slice(0, 2).join(' ').slice(0, 260)); } names.set(f, r); return r; };
const exportsOf = (f, seen = new Set()) => { if (seen.has(f)) return new Set(); seen.add(f); const r = parse(f), s = new Set(); if (!r) return null; const t = r.src;
  for (const m of t.matchAll(/^\s*export\s+(?:async\s+)?(?:function\*?|class)\s+([\w$]+)/gm)) s.add(m[1]);
  for (const m of t.matchAll(/^\s*export\s*\{([^}]*)\}/gm)) for (const n of m[1].split(',')) { const q = n.trim().split(/\s+as\s+/).pop(); if (q) s.add(q); }
  if (/^\s*export\s+default\b/m.test(t)) s.add('default'); if (/^\s*export\s+(const|let|var)\b/m.test(t) || /^\s*export\s*\*/m.test(t)) s.open = t; return s; };
for (const f of all) { const r = parse(f); if (!r) continue;
  for (const m of r.src.matchAll(/^\s*(?:import|export)\s+([^'"();]*?)\s*from\s*['"](\.[^'"]+)['"]/gm)) { const to = path.resolve(path.dirname(f), m[2].split('?')[0]); if (!fs.existsSync(to)) { say(f, 'imports a file that does not exist: ' + m[2]); continue; } if (!/\.m?js$/.test(to)) continue;
    const ex = exportsOf(to), br = m[1].match(/\{([^}]*)\}/); if (!ex || !br) continue; for (const n of br[1].split(',')) { const q = n.trim().split(/\s+as\s+/)[0]; if (q && !ex.has(q) && !(ex.open && new RegExp('(?<![\\w$])' + q.replace(/\$/g, '\\$&') + '(?![\\w$])').test(ex.open))) say(f, `imports ${q}, which ${path.relative(ROOT, to)} does not have`); } } }
console.log(`${all.length} files, ${bad} problems`); process.exit(bad ? 1 : 0);
