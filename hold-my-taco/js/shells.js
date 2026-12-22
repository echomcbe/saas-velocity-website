// Taco shells to collect. Each is painted by code onto a canvas that wraps the shell.
const TAU = Math.PI * 2;
export const SHELLS = [
  { id: 'classic', name: 'Classic', cost: 0, rim: '#c9822a' }, { id: 'waffle', name: 'Waffle', cost: 300, rim: '#a8641f' }, { id: 'berry', name: 'Berry', cost: 600, rim: '#c23a86' }, { id: 'pizza', name: 'Pizza', cost: 1000, rim: '#c98436' },
  { id: 'croc', name: 'Croc', cost: 1500, rim: '#2c7a3c' }, { id: 'rainbow', name: 'Rainbow', cost: 2200, rim: '#7b4bd8' }, { id: 'choc', name: 'Choc', cost: 3000, rim: '#4a2716' }, { id: 'space', name: 'Space', cost: 4200, rim: '#6f63ff' }, { id: 'gold', name: 'Solid gold', cost: 6000, rim: '#d98f00' },
];
export const shellOf = id => SHELLS.find(s => s.id === id) || SHELLS[0];
export function paintShell(cv, id) {
  const c = cv.getContext('2d'), w = cv.width, h = cv.height; let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647, bg = f => { c.fillStyle = f; c.fillRect(0, 0, w, h); }, dot = (x, y, a, f) => { c.fillStyle = f; c.beginPath(); c.arc(x * w, y * h, a * w, 0, TAU); c.fill(); }, some = (n, a, b, f) => { for (let i = 0; i < n; i++) dot(r(), r(), a + r() * (b - a), Array.isArray(f) ? f[i % f.length] : f); };
  c.setTransform(1, 0, 0, 1, 0, 0);
  if (id === 'waffle') { bg('#e6a044'); c.lineWidth = w * .035; for (const [k, f] of [[0, '#b8701f'], [w * .012, '#ffd083']]) { c.strokeStyle = f; for (let i = -8; i < 17; i++) { c.beginPath(); c.moveTo(i * w / 8 + k, 0); c.lineTo(i * w / 8 + h + k, h); c.moveTo(i * w / 8 + k, h); c.lineTo(i * w / 8 + h + k, 0); c.stroke(); } } }
  else if (id === 'berry') { bg('#ff86c0'); some(60, .012, .03, ['#ffb6dc', '#e0529c', '#ffd9ec']); some(26, .02, .035, '#c23a86'); }
  else if (id === 'pizza') { bg('#ffc94a'); some(80, .02, .06, ['#ffdd7a', '#ffb52e']); for (let i = 0; i < 16; i++) { const x = (i % 4 + .2 + r() * .6) / 4, y = (Math.floor(i / 4) + .2 + r() * .6) / 4; dot(x, y, .075, '#b82a1c'); dot(x, y, .064, '#e8452f'); dot(x - .02, y - .02, .014, '#f2806a'); dot(x + .025, y + .018, .01, '#b82a1c'); } some(26, .01, .016, '#4fa53a'); }
  else if (id === 'croc') { bg('#57b45c'); for (let y = 0; y < 9; y++) for (let x = 0; x < 9; x++) { const X = (x + (y % 2) * .5) / 8, Y = y / 8; dot(X, Y, .062, '#2f8a41'); dot(X, Y - .008, .05, '#74cf6c'); } }
  else if (id === 'rainbow') { const l = ['#ff4b4b', '#ff9a2e', '#ffe03d', '#4fd15f', '#3aa8ff', '#8f5bff']; for (let i = 0; i < 12; i++) { c.fillStyle = l[i % 6]; c.fillRect(0, i * h / 12, w, h / 12 + 1); } }
  else if (id === 'choc') { bg('#7a452a'); some(40, .03, .08, ['#8b5234', '#6b3a22']); for (let i = 0; i < 70; i++) { c.save(); c.translate(r() * w, r() * h); c.rotate(r() * TAU); c.fillStyle = ['#ff6fae', '#ffe14d', '#5fd0ff', '#fff', '#7be07b'][i % 5]; c.fillRect(-w * .022, -w * .007, w * .044, w * .014); c.restore(); } }
  else if (id === 'space') { bg('#2a1f73'); some(14, .1, .22, ['rgba(140,80,255,.35)', 'rgba(60,150,255,.3)', 'rgba(255,90,190,.28)']); some(110, .003, .009, ['#fff', '#ffe9a8', '#a9d4ff']); }
  else if (id === 'gold') { const g = c.createLinearGradient(0, 0, w, h); for (let i = 0; i <= 8; i++) g.addColorStop(i / 8, i % 2 ? '#ffb800' : '#ffef9e'); c.fillStyle = g; c.fillRect(0, 0, w, h); some(26, .006, .014, '#fff'); }
  else { bg('#ffc254'); some(90, .02, .07, ['#ffd077', '#f7b03c', '#ffcb69']); some(46, .008, .022, ['#d98a2a', '#c9731d', '#e39c3b']); some(60, .003, .006, '#8f4f14'); }
}
