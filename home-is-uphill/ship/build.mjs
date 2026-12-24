// Makes a clean copy of the game that needs no internet: node ship/build.mjs web | desktop | mobile
// The copy lands in ship/dist/<kind>. Only what the game loads goes in. Sources, tools, notes and the pretend shop stay behind.
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), game = resolve(here, '..'), kind = process.argv[2] || 'web', KINDS = ['web', 'desktop', 'mobile'];
if (!KINDS.includes(kind)) { console.error('Say which copy to make: ' + KINDS.join(', ')); process.exit(1); }
const out = join(here, 'dist', kind), LEAVE = ['js/shop-test.js'], walk = d => readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]);
rmSync(out, { recursive: true, force: true }); mkdirSync(out, { recursive: true });
for (const d of ['css', 'js', 'assets', 'fonts', 'vendor']) cpSync(join(game, d), join(out, d), { recursive: true, filter: f => !LEAVE.includes(relative(game, f).replaceAll('\\', '/')) && !/(^|[\\/])\.[^\\/]+$|\.(blend|psd|xcf|py|md|map)$/.test(f) });

// The page. The apps get a small helper that runs first, and a rule that nothing may be fetched from anywhere else.
let page = readFileSync(join(game, 'index.html'), 'utf8').replace(/<meta name="[a-z]+:[^>]*>\n?/g, '');
const here2 = kind === 'mobile' ? "'self' capacitor:" : "'self'", rule = `default-src ${here2}; script-src ${here2} 'wasm-unsafe-eval'; style-src ${here2} 'unsafe-inline'; img-src ${here2} data: blob:; media-src ${here2} data: blob:; font-src ${here2}; connect-src ${here2} data: blob:; worker-src ${here2} blob:; object-src 'none'; base-uri 'none'; form-action 'none'`;
page = page.replace('<meta charset="utf-8">', `<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="${rule}">`);
if (kind !== 'web') {
  mkdirSync(join(out, 'app')); cpSync(join(here, 'shell', kind + '.js'), join(out, 'app/start.js')); cpSync(join(here, 'shell/again.js'), join(out, 'app/again.js'));
  if (kind === 'mobile') { const cap = join(here, 'mobile/node_modules/@capacitor/core'); if (!existsSync(cap)) { console.error('Run "npm install" in ship/mobile first.'); process.exit(1); } writeFileSync(join(out, 'app/capacitor.js'), readFileSync(join(cap, 'dist/index.js'), 'utf8').replace(/\n?\/\/# sourceMappingURL=.*$/m, '')); cpSync(join(cap, 'LICENSE'), join(out, 'app/capacitor-LICENSE.txt')); }
  page = page.replace('<script type="module" id="mainjs" src="js/main.js">', '<script type="module" src="app/start.js"></script>\n<script type="module" id="mainjs" src="js/main.js">');
}
writeFileSync(join(out, 'index.html'), page);

// Checks. Everything a script imports or names must be here, and nothing may point outside.
const files = walk(out).map(f => relative(out, f).replaceAll('\\', '/')), has = new Set(files), bad = [];
const bare = s => s.replace(/\/\*[\s\S]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '').replace(/([\s;{}(])\/\/ .*$/gm, '$1');
for (const f of files.filter(f => /\.(js|css|html)$/.test(f))) {
  const s = bare(readFileSync(join(out, f), 'utf8')), at = p => join(dirname(f), p).replaceAll('\\', '/');
  if (f.endsWith('.js')) for (const m of s.matchAll(/(?:\bfrom\s*|\bimport\s*\(\s*|\bimport\s+)(['"])(\.{1,2}\/[^'"]+)\1/g)) if (!has.has(at(m[2])) && !LEAVE.includes(at(m[2]))) bad.push(f + ' wants ' + at(m[2]));
  if (f.endsWith('.js') && !f.startsWith('vendor/') && !f.startsWith('app/cap')) for (const m of s.matchAll(/(['"`])((?:assets|css|fonts)\/[\w./-]+\.\w{2,5})\1/g)) if (!has.has(m[2])) bad.push(f + ' names ' + m[2]);
  if (f.endsWith('.css')) for (const m of s.matchAll(/url\((['"]?)(?!data:|#|%23)([^'")]+)\1\)/g)) if (!has.has(at(m[2]))) bad.push(f + ' wants ' + at(m[2]));
  if (f.endsWith('.html')) for (const m of s.matchAll(/(?:src|href)="([^"#]+)"/g)) if (!has.has(m[1])) bad.push(f + ' wants ' + m[1]);
  if (!f.startsWith('vendor/')) for (const m of s.matchAll(/(?:https?:)?\/\/(?!www\.w3\.org)[a-z0-9-]+\.[a-z]{2,}[^\s'"`)]*/gi)) bad.push(f + ' points outside: ' + m[0]);
}
if (bad.length) { console.error('Not good enough to ship:\n  ' + [...new Set(bad)].join('\n  ')); process.exit(1); }
const mb = l => (l.reduce((n, f) => n + statSync(join(out, f)).size, 0) / 1048576).toFixed(1) + ' MB';
console.log(`${kind}: ${files.length} files, ${mb(files)} (pictures and models ${mb(files.filter(f => f.startsWith('assets/')))}) in ${relative(process.cwd(), out) || '.'}`);
