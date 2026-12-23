// The PC, Mac and Linux app: one window around the copy of the game in ship/dist/desktop. Nothing in it goes to the internet.
const { app, BrowserWindow, Menu, ipcMain, powerSaveBlocker, protocol, screen, session } = require('electron'), fs = require('node:fs'), path = require('node:path');
const inside = path.join(__dirname, 'game'), GAME = app.isPackaged || fs.existsSync(inside) ? inside : path.join(__dirname, '../dist/desktop'), HOME = 'home://game/', KEYS = ['homeisuphill.v1', 'homeisuphill.shop'];
const TYPES = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', css: 'text/css; charset=utf-8', json: 'application/json', png: 'image/png', webp: 'image/webp', jpg: 'image/jpeg', svg: 'image/svg+xml', woff2: 'font/woff2', glb: 'model/gltf-binary', wasm: 'application/wasm', mp3: 'audio/mpeg', ogg: 'audio/ogg', txt: 'text/plain; charset=utf-8' };

app.setPath('userData', path.join(app.getPath('appData'), 'Home Is Uphill')); if (!app.requestSingleInstanceLock()) app.quit();
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required'); app.commandLine.appendSwitch('force_high_performance_gpu');
app.commandLine.appendSwitch('host-resolver-rules', 'MAP * ~NOTFOUND'); // no address on the internet can be looked up at all
protocol.registerSchemesAsPrivileged([{ scheme: 'home', privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true } }]);

// ---------- the saved game: one small file in the player's own folder, so a backup or Steam Cloud can carry it to another computer
const saves = path.join(app.getPath('userData'), 'saves'), file = path.join(saves, 'home-is-uphill.json'), good = s => { try { return typeof s === 'string' && s.length < 2e6 && !!JSON.parse(s); } catch (e) { return false; } };
const clean = o => Object.fromEntries(KEYS.filter(k => o && good(o[k])).map(k => [k, o[k]]));
function readSave() { for (const f of [file, file + '.old']) { try { const o = clean(JSON.parse(fs.readFileSync(f, 'utf8'))); if (Object.keys(o).length) return o; } catch (e) { /* try the older one */ } } return null; }
function writeSave(o) { o = clean(o); if (!Object.keys(o).length) return false; try { fs.mkdirSync(saves, { recursive: true }); fs.writeFileSync(file + '.new', JSON.stringify(o)); if (fs.existsSync(file)) fs.copyFileSync(file, file + '.old'); fs.renameSync(file + '.new', file); return true; } catch (e) { console.error('Could not save:', e.message); return false; } }

// ---------- Steam, only when its library was added and the numbers in steam.json are filled in (see ship/STORES.md)
let steam = null; const ids = JSON.parse(fs.readFileSync(path.join(__dirname, 'steam.json'), 'utf8'));
if (ids.app) { try { const S = require('steamworks.js'); if (S.restartAppIfNecessary(ids.app)) app.quit(); steam = S.init(ids.app); S.electronEnableSteamOverlay(); } catch (e) { steam = null; console.error('Steam is not here:', e.message); } }
const pack = id => Object.hasOwn(ids.packs, id) && ids.packs[id];

// ---------- the window
const seen = path.join(app.getPath('userData'), 'window.json'); let win = null;
const last = () => { try { const o = JSON.parse(fs.readFileSync(seen, 'utf8')), b = o.b; if (b && screen.getAllDisplays().some(d => b.x < d.bounds.x + d.bounds.width - 80 && b.x + b.width > d.bounds.x + 80 && b.y >= d.bounds.y - 10 && b.y < d.bounds.y + d.bounds.height - 80)) return o; return { full: !!o.full }; } catch (e) { return {}; } };
const full = v => { if (win) win.setFullScreen(v === undefined ? !win.isFullScreen() : !!v); };
function make() {
  const was = last(); win = new BrowserWindow({ width: 1280, height: 720, ...was.b, minWidth: 640, minHeight: 360, useContentSize: !was.b, fullscreen: !!was.full, backgroundColor: '#1d2430', title: 'Home Is Uphill', show: false, autoHideMenuBar: true, icon: process.platform === 'linux' ? path.join(__dirname, 'icon.png') : undefined,
    webPreferences: { preload: path.join(__dirname, 'preload.cjs'), contextIsolation: true, nodeIntegration: false, sandbox: true, webSecurity: true, spellcheck: false, devTools: !app.isPackaged } });
  const w = win.webContents, tell = () => { if (win) w.send('full', win.isFullScreen()); }; let awake = null;
  win.once('ready-to-show', () => win.show()); win.on('page-title-updated', e => e.preventDefault()); w.on('did-finish-load', tell); win.on('enter-full-screen', tell); win.on('leave-full-screen', tell);
  w.setWindowOpenHandler(() => ({ action: 'deny' })); w.on('will-navigate', (e, to) => { if (!to.startsWith(HOME)) e.preventDefault(); }); w.on('will-attach-webview', e => e.preventDefault());
  w.on('before-input-event', (e, k) => { if (k.type === 'keyDown' && !k.isAutoRepeat && (k.key === 'F11' || (k.key === 'Enter' && k.alt))) { full(); e.preventDefault(); } });
  const watch = () => { if (awake === null) awake = powerSaveBlocker.start('prevent-display-sleep'); }, rest = () => { if (awake !== null) powerSaveBlocker.stop(awake); awake = null; }; win.on('focus', watch); win.on('blur', rest); // a gamepad does not keep a screen awake by itself
  win.on('close', () => { try { fs.writeFileSync(seen, JSON.stringify({ b: win.getNormalBounds(), full: win.isFullScreen() })); } catch (e) { /* it opens in the middle next time */ } }); win.on('closed', () => { rest(); win = null; });
  w.on('render-process-gone', (e, d) => { console.error('The picture stopped:', d.reason); if (win && d.reason !== 'clean-exit') w.reload(); }); w.loadURL(HOME + 'index.html');
}

const ours = f => (e, ...a) => e.senderFrame && e.senderFrame.url.startsWith(HOME) ? f(...a) : null;
ipcMain.on('start', e => { e.returnValue = ours(() => ({ save: readSave(), steam: !!(steam && pack('supporter')) }))(e); }); ipcMain.on('save', (e, o) => { e.returnValue = ours(writeSave)(e, o); });
ipcMain.on('full', ours(v => full(v))); ipcMain.on('quit', ours(() => app.quit()));
ipcMain.handle('owns', ours(id => !!(steam && pack(id) && steam.apps.isDlcInstalled(pack(id))))); ipcMain.handle('page', ours(id => { if (!steam || !pack(id)) return false; steam.overlay.activateToStore(pack(id), 0); return true; }));

app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } }); app.on('window-all-closed', () => app.quit());
app.whenReady().then(() => {
  Menu.setApplicationMenu(process.platform === 'darwin' ? Menu.buildFromTemplate([{ role: 'appMenu' }, { label: 'Window', submenu: [{ role: 'minimize' }, { role: 'togglefullscreen' }] }]) : null);
  const s = session.defaultSession; const may = p => p === 'clipboard-sanitized-write'; s.setPermissionRequestHandler((w, p, ok) => ok(may(p))); s.setPermissionCheckHandler((w, p) => may(p)); s.setSpellCheckerDictionaryDownloadURL(HOME); s.setSpellCheckerLanguages([]); s.setSpellCheckerEnabled(false); // or it fetches a dictionary
  s.webRequest.onBeforeRequest({ urls: ['<all_urls>'] }, (d, ok) => ok({ cancel: !/^(home:|blob:|data:|devtools:|chrome-extension:)/.test(d.url) }));
  protocol.handle('home', async q => {
    const u = new URL(q.url), no = n => new Response('', { status: n }); if (u.host !== 'game') return no(404); let p; try { p = decodeURIComponent(u.pathname); } catch (e) { return no(400); }
    const f = path.normalize(path.join(GAME, p === '/' ? 'index.html' : p)); if (p.includes('\0') || !f.startsWith(GAME + path.sep)) return no(403);
    try { return new Response(await fs.promises.readFile(f), { headers: { 'content-type': TYPES[path.extname(f).slice(1)] || 'application/octet-stream', 'x-content-type-options': 'nosniff' } }); } catch (e) { return no(404); }
  });
  make(); app.on('activate', () => { if (!win) make(); });
});
