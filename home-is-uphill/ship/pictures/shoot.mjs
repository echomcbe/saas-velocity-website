// Takes every store picture and app icon out of the game itself, so they can be made again whenever the game changes.
//   node ship/pictures/shoot.mjs [art] [icons] [pc] [phone] [iphone] [ipad] [--only=forest,ski] [--q=3] [--soft]
// It needs Playwright and its Chromium (npm install playwright, npx playwright install chromium). --soft is for a computer without a
// graphics card: it is slow, and --q=1 helps. Pictures go to ship/pictures/out, icons to ship/icons.
import { createServer } from 'node:http'; import { crc32, deflateSync } from 'node:zlib'; import { createRequire } from 'node:module'; import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'; import { dirname, extname, join, resolve } from 'node:path'; import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), game = resolve(here, '../..'), OUT = join(here, 'out'), ICONS = join(here, '../icons'), args = process.argv.slice(2), opt = k => (args.find(a => a.startsWith('--' + k + '=')) || '').split('=')[1], only = opt('only') ? opt('only').split(',') : null, q = opt('q') || '3', soft = args.includes('--soft');
let want = args.filter(a => !a.startsWith('--')); if (!want.length) want = ['art', 'icons', 'pc', 'phone', 'iphone', 'ipad'];
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch (e) { try { ({ chromium } = await import('playwright')); } catch (x) { console.error('Install Playwright first: npm install playwright && npx playwright install chromium'); process.exit(1); } }

// ---------- a tiny web server for the game, which also asks it to draw every pixel of the picture instead of saving effort
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const srv = createServer((a, r) => { try { const p = decodeURIComponent(a.url.split('?')[0]), f = resolve(game, '.' + (p === '/' ? '/index.html' : p)); if (!f.startsWith(game)) throw 0; let d = readFileSync(f); if (p === '/js/main.js') { const s = d.toString(), t = s.replace('Math.min(devicePixelRatio || 1, Q.px)', '(devicePixelRatio || 1)'); if (s === t) console.warn('The picture size line in js/main.js has changed; phone pictures may be soft.'); d = t; } r.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); r.end(d); } catch (e) { r.writeHead(404); r.end(); } });
await new Promise(ok => srv.listen(0, '127.0.0.1', ok)); const URL0 = `http://127.0.0.1:${srv.address().port}/?test&q=${q}`;
const b = await chromium.launch({ args: soft ? ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : ['--ignore-gpu-blocklist'] });

async function page(width, height, dpr, touch) {
  const c = await b.newContext({ viewport: { width, height }, deviceScaleFactor: dpr, hasTouch: !!touch, isMobile: !!touch }), p = await c.newPage(); p.setDefaultTimeout(300000); p.on('pageerror', e => console.warn('page:', String(e).slice(0, 200)));
  await p.goto(URL0); await p.waitForFunction(() => window.game && game.s.mode === 'title'); const ev = (f, a) => p.evaluate(f, a), go = async s => { for (let n = Math.round(s * 30); n > 0; n -= 15) { await ev(n => game.step(Math.min(n, 15), 1 / 30, false), n); await p.waitForTimeout(3); } };
  return { c, p, ev, go, ui: on => ev(on => { document.getElementById('ui').style.display = on ? '' : 'none'; }, on), size: async (w, h) => { await p.setViewportSize({ width: w, height: h }); await p.waitForTimeout(400); }, draw: async () => { await ev(() => game.draw()); await p.waitForTimeout(soft ? 1200 : 300); await ev(() => game.draw()); } };
}
const save = async (P, file, o = {}) => { mkdirSync(dirname(file), { recursive: true }); await P.draw(); const jpg = file.endsWith('.jpg'); await P.p.screenshot({ path: file, scale: o.full ? 'device' : 'css', ...(jpg ? { type: 'jpeg', quality: o.quality || 88 } : {}) }); console.log(file.replace(resolve(game) + '/', '')); };

// ---------- scenes with the game's own buttons on, the way a player sees them
const quiet = P => P.ev(() => { for (const k of ['tell', 'tell2', 'got']) { document.getElementById(k).classList.remove('on'); } });
const walk = async (P, x, z, day, sec) => { await P.ev(() => { game.go.goWalk(); }); await P.go(2.5); await P.ev(([x, z, day]) => { const t = game.trek; t.w.place(x, z, t.w.yaw); game.setDay(day); t.cam.snap(t.w); }, [x, z, day]); await P.go(.5); if (sec) { await P.ev(() => game.trek.auto()); await P.go(sec); } await quiet(P); };
const SCENES = {
  forest: P => walk(P, -64, 859, .3, 4),
  climb: async P => { await P.ev(() => { game.go.toWall(0, 1); }); for (let i = 0; i < 60 && !await P.ev(() => !!(game.climb && game.climb.ready)); i++) { await P.go(.5); await P.p.waitForTimeout(150); } await P.ev(() => game.setDay(.34)); for (let i = 0; i < 4; i++) { await P.ev(() => { game.climb.hint(); game.climb.tap(game.climb.hintId); }); await P.go(2.6); } await P.ev(() => game.climb.hint()); await P.go(.4); await quiet(P); },
  ridge: P => walk(P, -114, 60, .72, 4),
  fire: async P => { await walk(P, -413.3, 852.3, .74); await P.ev(() => { const t = game.trek, s = t.spots.find(s => s.id === 'talk-marta'); t.w.place(s.x + 1.7, s.z + 1.3, Math.atan2(-1.7, -1.3)); t.cam.snap(t.w); }); await P.go(.6); await P.p.keyboard.down('e'); await P.go(.2); await P.p.keyboard.up('e'); await P.go(1.5); await quiet(P); },
  ski: async P => { await P.ev(() => { game.go.goSki(); }); await P.go(9); await quiet(P); },
  harbour: P => walk(P, -404, 868, .3)
};
async function scenes(P, dir, ext) { await P.ui(true); for (const [k, f] of Object.entries(SCENES)) { if (only && !only.includes(k)) continue; await f(P); await P.p.waitForTimeout(500); await save(P, join(OUT, dir, k + '.' + ext), { full: true }); } }

// ---------- the poster: Aren from behind, and the mountain. Eye, target, view angle, then where Aren stands: ahead, to the side, hips below the eye, turned
const E = [819, 150, 1830];
async function poster(P, { day = .8, t = [119.8, 128, 330], fov = 34, hero = null }) {
  await P.ui(false); await P.ev(day => { game.trek.g.mode('rest'); game.setDay(day); }, day); await P.go(.4);
  await P.ev(([p, t, fov, q]) => {
    const g = game.trek.g, e = game.eye, r = g.hero.root, at = b => b.getWorldPosition(g.cam.position.clone()); e.p.set(...p); e.t.set(...t); e.fov = fov; r.visible = !!q; if (!q) return;
    r.position.set(0, 0, 0); r.rotation.y = 0; r.updateMatrixWorld(true); const B = g.hero.B, h = at(B.Hips), a = at(B.RightArm).sub(at(B.LeftArm)), yaw = Math.atan2(a.z, -a.x), dx = t[0] - p[0], dz = t[2] - p[2], l = Math.hypot(dx, dz), fx = dx / l, fz = dz / l, th = Math.atan2(fx, fz) + q[3] - yaw, c = Math.cos(th), n = Math.sin(th);
    r.rotation.y = th; r.position.set(p[0] + fx * q[0] - fz * q[1] - (c * h.x + n * h.z), p[1] - q[2] - h.y, p[2] + fz * q[0] + fx * q[1] - (-n * h.x + c * h.z)); r.updateMatrixWorld(true);
  }, [E, t, fov, hero]);
}
const title = (P, o) => P.ev(o => { let d = document.getElementById('poster'); if (!d) { d = document.createElement('div'); d.id = 'poster'; document.body.append(d); } d.innerHTML = ''; if (!o) return; d.style.cssText = `position:fixed;z-index:99;color:#f6f2ea;font:400 ${o.size}px/1.02 'Young Serif',serif;text-shadow:0 ${o.size * .03}px ${o.size * .4}px rgba(10,14,22,.6),0 0 ${o.size * .07}px rgba(10,14,22,.35);white-space:pre;${o.css}`; d.textContent = o.text; }, o);
const LINE = 'Home Is Uphill', TWO = 'Home Is\nUphill';
const ART = [
  ['steam/header_920x430', 920, 430, { t: [119.8, 175, 330], fov: 25, hero: [3.2, .62, .74, .3] }, { text: TWO, size: 104, css: 'left:44px;bottom:36px' }],
  ['steam/small_462x174', 462, 174, { t: [170, 215, 330], fov: 15, hero: [3.2, .62, .4, .3] }, { text: TWO, size: 72, css: 'left:18px;top:12px' }],
  ['steam/main_1232x706', 1232, 706, { t: [119.8, 205, 330], fov: 31, hero: [3.2, .7, .82, .3] }, { text: LINE, size: 124, css: 'left:0;right:0;top:44px;text-align:center' }],
  ['steam/vertical_748x896', 748, 896, { t: [119.8, 262, 330], fov: 35, hero: [3.2, 0, .8, .25] }, { text: TWO, size: 150, css: 'left:0;right:0;top:48px;text-align:center' }],
  ['steam/library_600x900', 600, 900, { t: [119.8, 262, 330], fov: 37, hero: [3.2, 0, .8, .25] }, { text: TWO, size: 126, css: 'left:0;right:0;top:56px;text-align:center' }],
  ['steam/hero_3840x1240', 3840, 1240, { t: [119.8, 178, 330], fov: 21, hero: [3.2, .34, .56, .25] }, null],
  ['google/feature_1024x500', 1024, 500, { t: [119.8, 172, 330], fov: 26, hero: [3.2, .66, .76, .3] }, { text: TWO, size: 112, css: 'left:56px;bottom:52px' }]
];
async function art() {
  const P = await page(920, 430, 2); await P.p.addStyleTag({ content: '#view { filter: saturate(1.14) brightness(1.07) contrast(1.03); }' });
  await P.ev(() => { game.go.goWalk(); }); await P.go(3);
  for (const [name, w, h, o, text] of ART) { if (only && !only.some(k => name.includes(k))) continue; await P.size(w > 2000 ? w / 2 : w, w > 2000 ? h / 2 : h); await poster(P, o); await title(P, text); await save(P, join(OUT, name + '.jpg'), { full: w > 2000, quality: w > 2000 ? 84 : 92 }); }
  await P.c.close(); const c = await b.newContext({ viewport: { width: 1280, height: 400 } }), p = await c.newPage(), font = readFileSync(join(game, 'fonts/serif.woff2')).toString('base64');
  await p.setContent(`<style>@font-face{font-family:Y;src:url(data:font/woff2;base64,${font})}body{margin:0;display:grid;place-items:center;height:400px;color:#f6f2ea;font:180px/1 Y;white-space:nowrap;text-shadow:0 5px 26px rgba(10,14,22,.55)}</style>Home Is Uphill`); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: join(OUT, 'steam/logo_1280x400.png'), omitBackground: true }); await c.close();
}

// Apple turns away an icon that has a see-through layer, even an empty one, so this one is written without it.
function png(n, rgba) {
  const row = n * 3, raw = Buffer.alloc((row + 1) * n); for (let y = 0; y < n; y++) { raw[y * (row + 1)] = 1; for (let x = 0; x < n; x++) for (let k = 0; k < 3; k++) { const i = (y * n + x) * 4 + k; raw[y * (row + 1) + 1 + x * 3 + k] = rgba[i] - (x ? rgba[i - 4] : 0) & 255; } }
  const part = (t, d) => { const h = Buffer.alloc(8), c = Buffer.alloc(4), b = Buffer.concat([Buffer.from(t), d]); h.writeUInt32BE(d.length, 0); c.writeUInt32BE(crc32(b), 0); return Buffer.concat([h.subarray(0, 4), b, c]); }, head = Buffer.alloc(13); head.writeUInt32BE(n, 0); head.writeUInt32BE(n, 4); head[8] = 8; head[9] = 2;
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), part('IHDR', head), part('IDAT', deflateSync(raw, { level: 9 })), part('IEND', Buffer.alloc(0))]);
}

// ---------- icons, all cut from one large drawing
async function icons() {
  const P = await page(768, 768, 2); await P.ev(() => { game.go.goWalk(); }); await P.go(3); await poster(P, { day: .3, t: [140, 196, 330], fov: 30, hero: [3.2, 0, .465, .32] }); await P.draw(); const wide = (await P.p.screenshot({ scale: 'device' })).toString('base64'); await P.c.close();
  const c = await b.newContext(), p = await c.newPage(); await p.setContent('<canvas></canvas>'); mkdirSync(join(ICONS, 'android'), { recursive: true });
  // crop: the part of the drawing to use, 1 for all of it. pad: empty edge. round: corner radius. All as a share of the side.
  const cut = async (file, size, { crop = 2 / 3, pad = 0, round = 0, type = 'image/png', quality = .92 } = {}) => {
    const d = await p.evaluate(async ([src, size, crop, pad, round, type, quality]) => { const im = window.im || (window.im = await createImageBitmap(await (await fetch('data:image/png;base64,' + src)).blob())); let s = im.width * crop, big = document.createElement('canvas'); const inner = Math.round(size * (1 - pad * 2)); big.width = big.height = Math.round(s); const y = big.getContext('2d'); y.filter = 'saturate(1.16) brightness(1.1) contrast(1.04)'; y.drawImage(im, (im.width - s) / 2, (im.height - s) / 2, s, s, 0, 0, big.width, big.height);
      while (big.width / 2 >= inner) { const h = document.createElement('canvas'); h.width = h.height = Math.round(big.width / 2); const x = h.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(big, 0, 0, h.width, h.height); big = h; } const o = document.createElement('canvas'); o.width = o.height = size; const x = o.getContext('2d', { alpha: !!(pad || round) }); x.imageSmoothingQuality = 'high'; const at = size * pad; if (round) { x.beginPath(); x.roundRect(at, at, inner, inner, inner * round); x.clip(); } x.drawImage(big, at, at, inner, inner); if (type === 'raw') { const u = x.getImageData(0, 0, size, size).data; let t = ''; for (let i = 0; i < u.length; i += 32768) t += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(t); } return o.toDataURL(type, quality).split(',')[1]; }, [wide, size, crop, pad, round, type, quality]);
    const buf = type === 'raw' ? png(size, Buffer.from(d, 'base64')) : Buffer.from(d, 'base64'); if (file) { writeFileSync(join(ICONS, file), buf); } return buf;
  };
  await cut('apple-1024.png', 1024, { type: 'raw' }); await cut('google-512.png', 512); await cut('steam-community-184.jpg', 184, { type: 'image/jpeg' }); await cut('icon.png', 512, { round: .18 }); await cut('mac.png', 1024, { pad: .098, round: .225 });
  const S = [16, 24, 32, 48, 64, 128, 256], P2 = []; for (const s of S) P2.push(await cut(null, s, { round: .14, crop: s < 40 ? .5 : 2 / 3 })); const head = Buffer.alloc(6 + 16 * S.length); head.writeUInt16LE(1, 2); head.writeUInt16LE(S.length, 4); let at = head.length; S.forEach((s, i) => { const o = 6 + i * 16; head[o] = head[o + 1] = s % 256; head.writeUInt16LE(1, o + 4); head.writeUInt16LE(32, o + 6); head.writeUInt32LE(P2[i].length, o + 8); head.writeUInt32LE(at, o + 12); at += P2[i].length; }); writeFileSync(join(ICONS, 'icon.ico'), Buffer.concat([head, ...P2]));
  for (const [d, k] of [['mdpi', 1], ['hdpi', 1.5], ['xhdpi', 2], ['xxhdpi', 3], ['xxxhdpi', 4]]) { const w = { type: 'image/webp' }; await cut(`android/${d}-back.webp`, 108 * k, { ...w, crop: 1 }); await cut(`android/${d}-square.webp`, 48 * k, { ...w, round: .16, pad: .04 }); await cut(`android/${d}-round.webp`, 48 * k, { ...w, round: .5, pad: .02 }); }
  await c.close(); console.log('icons in ship/icons');
}

if (want.includes('icons')) await icons(); if (want.includes('art')) await art();
for (const [k, w, h, d, touch, ext] of [['pc', 1280, 720, 1.5, 0, 'jpg'], ['phone', 360, 640, 3, 1, 'jpg'], ['iphone', 402, 874, 3, 1, 'jpg'], ['ipad', 1376, 1032, 2, 1, 'jpg']]) if (want.includes(k)) { const P = await page(w, h, d, touch); await scenes(P, { pc: 'steam/screenshots_1920x1080', phone: 'google/phone_1080x1920', iphone: 'apple/iphone_1206x2622', ipad: 'apple/ipad_2752x2064' }[k], ext); await P.c.close(); }
await b.close(); srv.close();
