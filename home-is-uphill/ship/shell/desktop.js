// Runs before the game in the PC and Mac app. Adds a way to fill the screen and a way out, which a full-screen game needs.
import './again.js'; // a driver restart or a laptop waking up can take the picture away
const D = window.desk, $ = id => document.getElementById(id);
if (D) {
  const btn = (t, c) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; if (c) b.className = c; return b; };
  const quit = btn('Quit', 'ghost'); quit.id = 'quit'; quit.addEventListener('click', () => D.quit()); $('title').querySelector('.row').append(quit);
  const sheet = $('menu').querySelector('.sheet'), lab = document.createElement('label'), box = document.createElement('input'), say = document.createElement('span'); lab.className = 'tog'; say.textContent = 'Full screen'; box.type = 'checkbox'; box.id = 'full'; lab.append(say, box);
  sheet.insertBefore(lab, $('mus').closest('label')); box.addEventListener('change', () => D.full(box.checked)); D.onFull(v => { box.checked = v; });
  const out = btn('Quit the game'); out.id = 'quit2'; out.addEventListener('click', () => D.quit()); sheet.append(out);
}
