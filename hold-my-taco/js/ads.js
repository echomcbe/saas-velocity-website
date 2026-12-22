// Ads, in one place. The game only ever asks three things: is there an ad service, show a rewarded ad, take an ad break.
// On CrazyGames it uses their service. Anywhere else there are no ads and every ad button stays hidden.
// Add ?ads=demo to the address to see where ads would appear, with a stand-in that earns nothing.
const wait = ms => new Promise(r => setTimeout(r, ms)), limit = (p, ms) => Promise.race([p, wait(ms).then(() => { throw new Error('slow'); })]);
const GAP = 180;                                       // seconds between ad breaks, which is CrazyGames' own limit
export class Ads {
  constructor() { this.kind = 'none'; this.sdk = null; this.last = performance.now(); this.busy = false; this.onSound = () => {}; this.playing = false; this.blocked = false; }
  async start() {
    const q = new URLSearchParams(location.search).get('ads'); if (q === 'demo') { this.kind = 'demo'; return; }
    if (!/(^|\.)crazygames\.[a-z.]+$/.test(location.hostname) && q !== 'crazygames') return;
    try { await limit(new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://sdk.crazygames.com/crazygames-sdk-v3.js'; s.onload = ok; s.onerror = no; document.head.append(s); }), 9000); const k = window.CrazyGames.SDK; await limit(k.init(), 9000); if (k.environment === 'disabled') return; this.sdk = k; this.kind = 'crazygames'; try { this.blocked = await limit(k.ad.hasAdblock(), 3000); } catch (e) { /* carry on */ } } catch (e) { this.kind = 'none'; }
  }
  get ready() { return this.kind !== 'none' && !this.blocked; }
  tell(what) { try { if (this.sdk) this.sdk.game[what](); } catch (e) { /* only a notice */ } }
  play(on) { if (on === this.playing) return; this.playing = on; this.tell(on ? 'gameplayStart' : 'gameplayStop'); }
  happy() { this.tell('happytime'); }
  // Shows one ad. Resolves true only if it really played to the end.
  async show(type) {
    if (!this.ready || this.busy) return false; this.busy = true; let loud = true; const hush = q => { if (q === loud) { loud = !q; this.onSound(!q); } };
    try {
      const ok = this.kind === 'demo' ? await demo(type, () => hush(true)) : await limit(new Promise(r => this.sdk.ad.requestAd(type, { adStarted: () => hush(true), adFinished: () => r(true), adError: () => r(false) })), 90000);
      if (ok) this.last = performance.now(); return ok;
    } catch (e) { return false; } finally { hush(false); this.busy = false; }
  }
  rewarded() { return this.show('rewarded'); }
  pause() { return performance.now() - this.last < GAP * 1000 ? Promise.resolve(false) : this.show('midgame'); }
}
async function demo(type, started) { const d = document.createElement('div'); d.className = 'demo-ad'; d.innerHTML = '<b></b><p>A real ad would play here.</p><i></i>'; d.firstChild.textContent = type === 'rewarded' ? 'Reward ad' : 'Ad break'; document.body.append(d); started(); await wait(1800); d.remove(); return true; }
