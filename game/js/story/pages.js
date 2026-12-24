// The Book of Twelve: what the Ringmasters knew about the creatures. It was torn up on the last night of the war, and the pages lie all over the world.
// story.pages (for the creature book):  list [{id, title, text, pencil?, cls?, region?, where, tells:[creature ids], found}]   count, of   found(id)   byCls(cls)   tells(creatureId) -> pages about it   show(id) reads a page again
// Event: page {id, n, of, cls, creatures}
const INK = '#3b2f25';
export class Pages {
  constructor(S) { this.S = S; this.g = S.g; this.all = []; this.open = null; this.t = 0; }
  init(list) { this.all = list || []; this.g.bus.on('region', (e) => { if (e?.region?.id) this.enter(e.region.id); }); this.g.bus.on('item', (e) => { if (e?.id === 'ring_book') for (const p of this.all) if (!p.at) this.S.flags['page:' + p.id] = true; }); }
  get has() { return this.S.count('ring_book') > 0; }
  get list() { return this.all.map((p) => ({ ...p, found: this.found(p.id) })); }
  get of() { return this.all.length; }
  get count() { let n = 0; for (const p of this.all) if (this.found(p.id)) n++; return n; }
  found(id) { return !!this.S.flags['page:' + id]; }
  byCls(c) { return this.all.filter((p) => p.cls === c && this.found(p.id)); }
  tells(id) { return this.all.filter((p) => p.tells?.includes(id) && this.found(p.id)); }
  waiting(p) { return p.at && this.has && !this.found(p.id) && this.S.is(p.when); }
  /** The first time you come into a land you hear where one of its pages might be. */
  enter(region) { if (!this.has) return; const p = this.all.find((q) => q.region === region && this.waiting(q)); if (!p || this.S.flags['heard:' + p.id]) return; this.S.flags['heard:' + p.id] = true; this.S.after(7, () => { if (this.waiting(p)) this.g.ui.toast?.(`A page of the Book of Twelve? ${p.where}`, { icon: 'book', kind: 'lore' }); }); }
  /** Adds the pages near the player to the things that can be picked up. */
  want(out, me) { if (!this.has) return; for (const p of this.all) { if (!this.waiting(p)) continue; const a = this.S.places.at(p.at); if (!a || a.distanceTo(me) > 140) continue; out.push({ key: 'page:' + p.id, kind: 'page', pos: this.spot(p, a), tone: 'page', reach: 2.6, label: 'Pick up the page', page: p }); } }
  spot(p, a) { this.spots ||= {}; let v = this.spots[p.id]; if (!v) { v = a.clone(); v.hint = a.hint; v.x += p.off?.[0] || 0; v.z += p.off?.[1] || 0; if (this.S.places.flat) this.S.places.floor(v); else this.S.places.free(v, 0.6); this.spots[p.id] = v; } return v; }
  async take(p) {
    const S = this.S, g = this.g; if (this.found(p.id)) return; g.player.play?.('pickup'); S.flags['page:' + p.id] = true; S.touch(); g.audio?.play?.('page', { gain: 0.9 }); await this.show(p.id); const n = this.count;
    g.bus.emit('page', { id: p.id, n, of: this.of, cls: p.cls || null, creatures: p.tells || [] }); g.ui.toast?.(`The Book of Twelve: ${n} of ${this.of} pages`, { icon: 'book', kind: 'good', cls: p.cls }); S.give('washer', 20); for (const u of g.rings?.equipped || []) if (u != null) g.rings.gainXp?.(u, 60);
    if (n === this.of) { S.flags.book_whole = true; S.give('golden_apple', 3); }
  }
  /** Shows a page big enough to read. Ends when the reader puts it away. */
  show(id) {
    const p = this.all.find((q) => q.id === id), S = this.S, g = this.g; if (!p || this.open) return Promise.resolve(); const still = g.settings.v.reducedMotion, tint = g.data.classes?.[p.cls]?.color || '#b98a4a', back = document.activeElement;
    const d = document.createElement('div'); d.className = 'story-page'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', p.title);
    d.style.cssText = `position:fixed;inset:0;display:grid;place-items:center;padding:4vmin;z-index:40;background:rgba(10,14,22,.5);opacity:0;transition:opacity .35s;overflow:auto`;
    const seed = [...id].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 9973, 7), r = (i) => ((seed * (i + 3) * 7919) % 1000) / 1000, edge = []; for (let i = 0; i <= 14; i++) edge.push(`${(i / 14) * 100}% ${(r(i) * 1.6).toFixed(2)}%`); for (let i = 1; i <= 12; i++) edge.push(`${(100 - r(i + 20) * 1.8).toFixed(2)}% ${(i / 12) * 100}%`); for (let i = 13; i >= 0; i--) edge.push(`${(i / 14) * 100}% ${(100 - r(i + 40) * 1.6).toFixed(2)}%`); for (let i = 11; i >= 1; i--) edge.push(`${(r(i + 60) * 3.4).toFixed(2)}% ${(i / 12) * 100}%`);
    const sheet = document.createElement('article'); sheet.style.cssText = `position:relative;max-width:34rem;width:100%;box-sizing:border-box;padding:clamp(1.6rem,5vmin,3rem) clamp(1.5rem,5vmin,3rem) clamp(1.3rem,4vmin,2.2rem) clamp(1.9rem,6vmin,3.6rem);color:${INK};font-family:var(--display,Georgia,serif);font-size:clamp(1rem,2.3vmin,1.25rem);line-height:1.55;clip-path:polygon(${edge.join(',')});background:radial-gradient(120% 90% at 82% 88%,rgba(150,100,45,.28),transparent 55%),radial-gradient(70% 60% at 6% 10%,rgba(150,100,45,.22),transparent 60%),repeating-linear-gradient(0deg,rgba(120,85,45,.05) 0 1px,transparent 1px 4px),#f1e4c6;transform:rotate(${((r(1) - 0.5) * 2.2).toFixed(2)}deg)${still ? '' : ' translateY(18px)'};transition:transform .45s cubic-bezier(.2,.9,.3,1)`;
    const el = (tag, text, css) => { const e = document.createElement(tag); e.textContent = text; e.style.cssText = css; sheet.append(e); return e; };
    if (p.cls) el('div', '', `width:2.2rem;height:2.2rem;border-radius:50%;border:.28rem solid ${tint};margin:0 0 .7rem;opacity:.85;box-sizing:border-box`); el('h2', p.title, 'margin:0 0 .8rem;font-size:1.45em;font-weight:600;line-height:1.2;letter-spacing:.01em'); for (const line of p.text.split('\n')) el('p', line, `margin:0 0 ${p.text.includes('\n') ? '.15rem' : '.7rem'}`);
    if (p.pencil) el('p', p.pencil, `white-space:pre-line;margin:1.3rem 0 0 .4rem;font-family:Ringhand,"Segoe Print","Bradley Hand",cursive;font-size:1.32em;line-height:1.3;color:#5d6170;transform:rotate(${(-1.2 - r(9) * 1.4).toFixed(2)}deg);transform-origin:left`);
    const b = el('button', 'Put it in the book', `all:unset;box-sizing:border-box;cursor:pointer;display:block;margin:1.5rem 0 0 auto;padding:.55rem 1.1rem;min-height:44px;line-height:1.9;border-radius:.4rem;background:${INK};color:#f6ecd4;font-size:.95em`); b.type = 'button'; b.addEventListener('focus', () => { b.style.outline = `3px solid ${tint}`; b.style.outlineOffset = '3px'; }); b.addEventListener('blur', () => { b.style.outline = 'none'; });
    d.append(sheet); document.body.append(d); d.getBoundingClientRect(); d.style.opacity = 1; sheet.style.transform = sheet.style.transform.replace(' translateY(18px)', ''); S.scenes.on++; g.player.controlled = false; g.player.vel?.set?.(0, 0, 0); S.unfocus(); b.focus({ preventScroll: true });
    return new Promise((done) => { const close = () => { if (!this.open) return; this.open = null; d.style.opacity = 0; setTimeout(() => d.remove(), 380); S.scenes.on--; g.player.controlled = true; S.calm = 0.6; if (back?.isConnected) back.focus?.({ preventScroll: true }); g.audio?.play?.('page', { gain: 0.5 }); done(); }; this.open = { close, at: this.t }; b.addEventListener('click', close); d.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); } if (e.key === 'Tab') { e.preventDefault(); b.focus(); } }); });
  }
  update(dt) { this.t += dt; if (this.open && this.t - this.open.at > 0.5 && this.g.input.hit?.('interact')) this.open.close(); }
}
