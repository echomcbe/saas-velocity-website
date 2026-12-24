// When something goes wrong the picture must never just stand still.
const $ = id => document.getElementById(id), rest = ms => new Promise(ok => setTimeout(ok, ms));
// A weak signal: ask for the same file a few times before giving up.
if (window.fetch && !window.fetch.again) { const get = window.fetch.bind(window); window.fetch = async (u, o) => { for (let i = 0; ; i++) { try { const a = await get(u, o); if (a.ok || i > 2 || a.status < 500 && a.status !== 429 && a.status !== 408) return a; } catch (e) { if (i > 2 || o && o.signal && o.signal.aborted) throw e; } await rest(500 * 3 ** i); } }; window.fetch.again = true; }
// The game could not be fetched: say it, with a button to try once more. (index.html has the same words for when not even this file arrives.)
export function stuck(text) { $('loadtext').textContent = text; if ($('retry')) return; const b = document.createElement('button'); b.id = 'retry'; b.className = 'big'; b.textContent = 'Try again'; b.onclick = () => location.reload(); $('load').append(b); b.focus({ preventScroll: true }); }
export class Safe {
  // o.again(n): put the player back where things work, the first time (n 1) where they are, then (n 2) at the last fire. Says whether it could.
  constructor(o) { this.o = o; this.bad = 0; this.n = 0; this.last = ''; this.off = false; }
  // One step of the game. A single hiccup is let go; the same trouble frame after frame is mended.
  run(f, a) {
    if (this.off) return; try { f(a); if (this.bad) this.bad = Math.max(0, this.bad - .2); return; } catch (e) { const m = String(e && e.message); if (m !== this.last) { this.last = m; console.error(e); } }
    if (++this.bad < 20) return; this.bad = 0; let ok = false; try { ok = ++this.n < 3 && this.o.again(this.n); } catch (e) { console.error(e); } if (!ok) this.stop('Something went wrong in the game. Your journey is saved.');
  }
  // Nothing more can be drawn: say so, and load the game again when the player is ready.
  stop(text) {
    if (this.off) return; this.off = true; try { this.o.keep(); } catch (e) { /* what was saved last still counts */ } const s = document.createElement('section'), c = document.createElement('div'), p = document.createElement('p'), b = document.createElement('button'); s.id = 'mend'; s.className = 'screen on'; s.setAttribute('role', 'alertdialog'); s.setAttribute('aria-labelledby', 'mendt'); c.className = 'sheet small'; p.id = 'mendt'; p.textContent = text; b.className = 'big'; b.textContent = 'Carry on'; b.onclick = () => location.reload(); c.append(p, b); s.append(c); for (const e of document.querySelectorAll('.screen.on')) e.classList.remove('on'); $('ui').append(s); $('veil').classList.add('off'); b.focus({ preventScroll: true });
  }
}
