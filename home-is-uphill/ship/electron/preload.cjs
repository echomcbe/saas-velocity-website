// The only door between the game and the computer. It hands over four small things and nothing else.
const { contextBridge, ipcRenderer, webFrame } = require('electron'), KEYS = ['homeisuphill.v1', 'homeisuphill.shop'];
const now = () => Object.fromEntries(KEYS.map(k => [k, localStorage.getItem(k)]).filter(q => q[1] !== null)), start = ipcRenderer.sendSync('start') || {};
// The file is the real saved game. It is put back before the game reads it, and written again within a second of any change.
if (start.save) for (const k of KEYS) if (start.save[k]) localStorage.setItem(k, start.save[k]);
let last = JSON.stringify(start.save || {}); const keep = () => { const o = now(), s = JSON.stringify(o); if (s !== last && ipcRenderer.sendSync('save', o)) last = s; };
setInterval(keep, 1000); addEventListener('pagehide', keep); document.addEventListener('visibilitychange', keep); webFrame.setVisualZoomLevelLimits(1, 1);
// Words and buttons grow with the screen, so they can be read from a sofa.
const fit = () => { const z = webFrame.getZoomFactor(), want = Math.max(1, Math.min(3, Math.round(Math.min(innerHeight * z / 740, innerWidth * z / 1200) * 20) / 20)); if (Math.abs(want - z) > .04) webFrame.setZoomFactor(want); }; addEventListener('resize', fit); addEventListener('DOMContentLoaded', fit);
const desk = { quit() { keep(); ipcRenderer.send('quit'); }, full(v) { ipcRenderer.send('full', !!v); }, onFull(f) { ipcRenderer.on('full', (e, v) => f(!!v)); } };
if (start.steam) desk.steam = { owns: id => ipcRenderer.invoke('owns', String(id)), page: id => ipcRenderer.invoke('page', String(id)) };
contextBridge.exposeInMainWorld('desk', desk);
