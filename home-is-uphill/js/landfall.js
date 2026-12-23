// Stepping ashore for the first time: the name of the island, and why you are here. It goes away by itself, or at the first tap on it.
import { ISLE } from './isle.js';
import { why } from './why.js';
const NAME = { kettle: 'Kettle Island', stray: 'The Stray' };
export function landfall(J, save, keep) {
  const id = 'land-' + ISLE.id; if (save.told.includes(id) || J.trip.step > 1) return Promise.resolve(); save.told.push(id); keep();
  const e = document.createElement('section'), h = document.createElement('h1'), p = document.createElement('p'); e.id = 'landfall'; e.setAttribute('role', 'status'); h.textContent = NAME[ISLE.id] || ''; p.className = 'sub'; p.textContent = why(J); e.append(h, p); document.body.append(e);
  return new Promise(ok => { let gone = false; const end = () => { if (gone) return; gone = true; e.classList.remove('on'); setTimeout(() => e.remove(), 1400); ok(); }; e.onclick = end; e.offsetWidth; e.classList.add('on'); setTimeout(end, 8500); });
}
