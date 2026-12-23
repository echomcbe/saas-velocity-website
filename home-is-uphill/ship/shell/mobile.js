// Runs before the game in the phone app: the back button, the sleeping screen, the sound and saving a picture.
import { Capacitor, registerPlugin } from './capacitor.js';
import { stepBack } from '../js/menus.js';
import './again.js'; // phones take the picture away from an app that slept for long
const App = registerPlugin('App'), Awake = registerPlugin('KeepAwake'), Files = registerPlugin('Filesystem'), Share = registerPlugin('Share'), quiet = p => Promise.resolve(p).catch(() => {}), native = Capacitor.isNativePlatform();

// Every sound the game makes stops with the app. The game turns itself down when it is hidden, this turns it off.
const ears = new Set(), slept = new Set();
for (const k of ['AudioContext', 'webkitAudioContext']) { const A = window[k]; if (A) window[k] = class extends A { constructor(...a) { super(...a); ears.add(this); } }; }
let away = false; const hush = () => { if (away) return; away = true; for (const c of ears) if (c.state === 'running') { slept.add(c); quiet(c.suspend()); } }, wake = () => { away = false; for (const c of slept) quiet(c.resume()); slept.clear(); };
document.addEventListener('visibilitychange', () => document.hidden ? hush() : wake());

if (native) {
  quiet(App.addListener('pause', hush)); quiet(App.addListener('resume', wake));
  // Back goes one step back: out of a menu, or to the pause screen while walking or climbing. On the title it puts the app away.
  quiet(App.addListener('backButton', () => { if (!stepBack()) quiet(App.minimizeApp()); }));
  // The screen stays on only while there is something to watch or steer.
  let lit = false; const busy = () => !document.hidden && !document.body.classList.contains('held') && ['walk', 'hud', 'skihud', 'film-text', 'fishing'].some(id => document.getElementById(id).classList.contains('on'));
  setInterval(() => { const b = busy(); if (b !== lit) { lit = b; quiet(b ? Awake.keepAwake() : Awake.allowSleep()); } }, 1500);
  // A web page saves a picture by downloading it. A phone app hands it to the phone's own share sheet instead.
  const click = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () {
    if (!this.download || !this.href.startsWith('blob:')) return click.call(this); const name = this.download;
    quiet((async () => { const b = await (await fetch(this.href)).blob(), data = await new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(String(r.result).split(',')[1]); r.onerror = no; r.readAsDataURL(b); }); const { uri } = await Files.writeFile({ path: name, data, directory: 'CACHE' }); await Share.share({ files: [uri] }); })());
  };
}
