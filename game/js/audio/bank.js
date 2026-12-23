// Keeps drawn sounds. Ask with get(key): you have it now or it is being drawn and will be there soon. The least used are thrown away when memory runs over.
import { known } from './score.js';
export class Bank {
  constructor(ctx, { limit = 120e6, sync = null, workers = 1 } = {}) { this.ctx = ctx; this.limit = limit; this.sync = sync; this.have = new Map(); this.queue = new Map(); this.flying = 0; this.bytes = 0; this.clock = 0; this.waits = []; this.failed = new Map(); this.pool = []; this.drawn = 0; if (!sync) { for (let i = 0; i < workers; i++) this.spawn(); } }
  spawn() {
    let w; try { w = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' }); } catch (e) { this.local(); return; } w.load = 0;
    w.onmessage = (e) => { if (e.data.plan) { this.planned(e.data); return; } w.load--; this.flying--; this.store(e.data.key, e.data); this.pump(); }; w.onerror = () => { this.pool = this.pool.filter((q) => q !== w); w.terminate(); this.flying = this.pool.reduce((s, q) => s + q.load, 0); for (const k of w.keys || []) if (!this.have.has(k)) this.queue.set(k, 9); if (!this.pool.length) this.local(); }; this.pool.push(w);
  }
  tell(sizes) { this.told = { ...this.told, ...sizes }; for (const w of this.pool) w.postMessage({ sizes: this.told }); if (this.sync || !this.pool.length) import('./voice.js').then((m) => m.setSizes(this.told)); } // the true sizes of the creatures, for their throats
  /** Has a piece of music read ahead: gives its notes now if known, else null, and calls onPlan when they are there. */
  plan(id, alt) { const k = id + ':' + alt, P = (this.plans ||= new Map()); if (P.has(k)) return P.get(k); if (this.sync || !this.pool.length) { P.set(k, null); import('./plan.js').then((m) => this.planned({ plan: id, alt, r: m.plan(id, alt) })); return null; } P.set(k, null); this.pool.reduce((a, b) => (a.load <= b.load ? a : b)).postMessage({ plan: id, alt }); return null; }
  planned({ plan, alt, r }) { if (!r || r.err) { console.warn('music', plan, r?.err); r = { notes: [], chords: [] }; } known.add(r.chords); r.notes.first = r.first; r.notes.marks = r.marks; this.plans.set(plan + ':' + alt, r.notes); this.onPlan?.(plan, alt); }
  local() { if (this.localMake) return; this.localMake = true; import('./make.js').then((m) => { this.sync1 = m.make; }); } // no worker allowed: draw one small thing per frame here
  store(key, s) {
    if (!s || !s.ch?.length) { this.failed.set(key, s?.err || 'nothing drawn'); if (s?.err) console.warn('sound', key, s.err.slice(0, 200)); this.waits = this.waits.filter((w) => !w()); return null; }
    const b = this.ctx.createBuffer(s.ch.length, s.ch[0].length, s.sr); s.ch.forEach((c, i) => b.copyToChannel(c, i)); const e = { key, buffer: b, loop: s.loop ? [s.loop[0] / s.sr, s.loop[1] / s.sr] : null, info: s.info, bytes: s.ch.length * s.ch[0].length * 4, used: ++this.clock }; this.have.set(key, e); this.bytes += e.bytes; this.drawn++; if (this.bytes > this.limit) this.trim(); this.waits = this.waits.filter((w) => !w()); return e;
  }
  trim() { const L = [...this.have.values()].sort((a, b) => a.used - b.used); for (const e of L) { if (this.bytes < this.limit * 0.82) break; if (this.keep?.has(e.key)) continue; this.have.delete(e.key); this.bytes -= e.bytes; } }
  get(key, prio = 5) { const e = this.have.get(key); if (e) { e.used = ++this.clock; return e; } if (this.failed.has(key)) return null; if (this.sync) return this.store(key, this.sync(key)); if (!this.queue.has(key) || this.queue.get(key) < prio) this.queue.set(key, prio); this.pump(); return null; }
  want(keys, prio = 3) { for (const k of keys) { const e = this.have.get(k); if (e) e.used = ++this.clock; else if (!this.failed.has(k) && (!this.queue.has(k) || this.queue.get(k) < prio)) this.queue.set(k, prio); } if (this.sync) { for (const k of keys) this.get(k); } else this.pump(); }
  ready(keys) { let n = 0; for (const k of keys) if (this.have.has(k) || this.failed.has(k)) n++; return keys.length ? n / keys.length : 1; }
  when(keys, prio, ms = 4000) { this.want(keys, prio); return new Promise((ok) => { const t = setTimeout(() => ok(false), ms); const f = () => { if (this.ready(keys) < 1) return false; clearTimeout(t); ok(true); return true; }; if (!f()) this.waits.push(f); }); }
  next() { let k = null, p = -1; for (const [key, q] of this.queue) if (q > p) { k = key; p = q; } if (k) this.queue.delete(k); return k; }
  pump() { if (!this.pool.length) return; while (this.queue.size) { const w = this.pool.reduce((a, b) => (a.load <= b.load ? a : b)); if (w.load >= 2) return; const k = this.next(); if (!k) return; if (this.have.has(k)) continue; w.load++; this.flying++; (w.keys ||= new Set()).add(k); w.postMessage({ id: 0, key: k }); } }
  update() { if (this.sync1 && this.queue.size) { const k = this.next(); try { this.store(k, this.sync1(k)); } catch (e) { this.failed.set(k, String(e)); } } }
  dispose() { this.pool.forEach((w) => w.terminate()); this.pool = []; this.have.clear(); this.queue.clear(); }
}
