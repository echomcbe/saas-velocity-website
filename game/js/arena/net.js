// Who steers a side, and how two far-away copies of one match stay the same.
// A controller answers `poll(tick, match)` with one whole number (see IN in engine.js) or null when the input of that step has not arrived yet; then the match waits.
//   Hands      this machine: arena.js fills .now from keys, pad or touch          Ai      a TeamBrain
//   Tape       plays back a recording                                             Remote  a friend: inputs come over a line
// A line is anything with send(text) and an onmessage function: a WebRTC data channel, a WebSocket, or the bad pretend line of the test. Only inputs travel, a few bytes a step. Every second both sides compare a fingerprint of the match.
import { TeamBrain } from './brain.js';
import { unpack } from './code.js';
import { crc16 } from './fixed.js';

export class Hands { constructor() { this.kind = 'human'; this.now = 0; this.tap = 0; } poll() { const v = this.now | this.tap; this.tap = 0; return v; } }
export class Ai { constructor(side, o) { this.kind = 'ai'; this.brain = new TeamBrain(side, o); } poll(t, m) { return this.brain.input(m); } }
export class Tape { constructor(text) { this.kind = 'tape'; this.list = unroll(text); } poll(t) { return this.list[t] || 0; } }

/** Recordings are short because hands rest a lot: "value*count" in base 36. */
export const roll = (list) => { let out = '', i = 0; while (i < list.length) { let n = 1; while (list[i + n] === list[i]) n++; out += (out ? ' ' : '') + list[i].toString(36) + (n > 1 ? '*' + n.toString(36) : ''); i += n; } return out; };
export const unroll = (text) => { const out = []; for (const q of String(text || '').split(' ')) { if (!q) continue; const [v, n] = q.split('*'), k = Math.min(20000, parseInt(n || '1', 36) || 0), w = parseInt(v, 36); if (!(w >= 0 && w < 524288)) continue; for (let i = 0; i < k && out.length < 40000; i++) out.push(w); } return out; };

/** Runs one match. sides: two controllers. Keeps a recording of both, so every match can be watched again or checked. */
export class Session {
  constructor(match, sides) { this.m = match; this.sides = sides; this.tape = [[], []]; this.waiting = 0; for (const c of sides) c.join?.(this); }
  /** One step, or false when somebody's input is still on its way. */
  step() { const m = this.m; if (m.phase === 'over') return false; const t = m.tick, a = this.sides[0].poll(t, m), b = a === null ? null : this.sides[1].poll(t, m); if (a === null || b === null) { if (a !== null) this.sides[0].undo?.(t); this.waiting++; return false; } this.waiting = 0; this.tape[0].push(a); this.tape[1].push(b); m.step(a, b); for (const c of this.sides) c.after?.(m); return true; }
}

/** Lockstep over a line. Use it as a pair: `link.local(controller)` for the own side and `link.remote` for the friend's. Own inputs are sent a few steps ahead (delay), so nobody has to wait on a normal line. */
export class Link {
  constructor(line, o = {}) {
    this.line = line; this.delay = o.delay ?? 4; this.mine = []; this.theirs = []; this.have = 0; this.ack = 0; this.sums = new Map(); this.theirSums = new Map(); this.broken = null; this.sent = 0; for (let i = 0; i < this.delay; i++) { this.mine.push(0); this.theirs.push(0); } this.have = this.delay; line.onmessage = (e) => this.hear(typeof e === 'string' ? e : e?.data);
    const L = this; this.remote = { kind: 'remote', poll(t) { if (t < L.have) return L.theirs[t]; L.send(); return null; }, after(m) { if (m.tick % 30 === 0) { L.sums.set(m.tick, m.hash()); L.compare(m.tick); L.send(); } } };
  }
  local(inner) { const L = this; return { kind: inner.kind, inner, poll(t, m) { while (L.mine.length <= t + L.delay) L.mine.push(inner.poll(t, m) | 0); if (t !== L.lastT) { L.lastT = t; L.send(); } return L.mine[t]; } }; }
  /** Everything the friend has not confirmed yet goes out again, so lost and swapped messages do not matter. */
  send() { const from = this.ack, part = this.mine.slice(from, from + 120); let s = 0; for (const [t] of this.sums) if (t > s) s = t; this.sent++; this.line.send(JSON.stringify({ f: from, i: roll(part), a: this.have, s: s ? [s, this.sums.get(s)] : 0 })); }
  hear(text) {
    let q; try { q = JSON.parse(String(text).slice(0, 4000)); } catch (e) { return; } if (!q || typeof q !== 'object' || !Number.isInteger(q.f) || q.f < 0 || q.f > 40000) return; const l = unroll(q.i); for (let k = 0; k < l.length; k++) { const t = q.f + k; if (t === this.have) { this.theirs[t] = l[k]; this.have++; } } if (Number.isInteger(q.a) && q.a > this.ack && q.a <= this.mine.length) this.ack = q.a; if (Array.isArray(q.s) && Number.isInteger(q.s[0])) { this.theirSums.set(q.s[0], q.s[1]); this.compare(q.s[0]); }
  }
  compare(t) { const a = this.sums.get(t), b = this.theirSums.get(t); if (a === undefined || b === undefined) return; if (a !== b && !this.broken) this.broken = t; for (const M of [this.sums, this.theirSums]) for (const k of M.keys()) if (k < t) M.delete(k); }
}

/** A short print of everything that decides numbers. Two games with different prints would drift apart, so they do not start. */
export function print(data, balance) { const t = JSON.stringify([balance?.kinds, balance?.creatures, balance?.moves, Object.values(data.byId).map((d) => [d.id, d.stats, (d.risen?.move ? [...(d.moves || []), d.risen.move] : d.moves || []).map((m) => [m.id, m.power, m.cost, m.cool])]), data.trinkets || 0]), b = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) b[i] = t.charCodeAt(i) & 255; return crc16(b); }
/** The handshake before a friend match. Both send their team code; both read BOTH codes with their own book and the same strict rules, so it does not help to change only one of the two games.
    Resolves {ok:true, side, seed, teams} (pass them to Match and Link) or {ok:false, why}. dice: 0..1 numbers for the seed. */
export function meet(line, { data, balance, code, dice = Math.random, wait = 20000 }) {
  return new Promise((done) => {
    const own = unpack(data, code), n = Math.floor(dice() * 4294967295) >>> 0, p = print(data, balance), was = line.onmessage; let timer = 0, over = false; const fin = (r) => { if (over) return; over = true; clearInterval(timer); if (!r.ok) line.onmessage = was; done(r); }; if (!own.ok) return fin(own);
    const hello = JSON.stringify({ hi: 1, code: own.code, n, p }), t0 = Date.now(); line.onmessage = (e) => {
      let q; try { q = JSON.parse(String(typeof e === 'string' ? e : e?.data).slice(0, 2000)); } catch (x) { return; } if (over || !q || typeof q !== 'object') return; if (q.no) return fin({ ok: false, why: 'Your friend\'s game did not accept the match.' }); if (q.hi !== 1 || !Number.isInteger(q.n)) return;
      const say = (why) => { line.send(JSON.stringify({ no: 1 })); fin({ ok: false, why }); }; if (q.p !== p) return say('Both games need the same version.'); const their = unpack(data, q.code); if (!their.ok) return say(their.why); if (q.n === n) return; line.send(hello); const side = n < q.n ? 0 : 1, a = { rings: own.rings, name: own.name }, b = { rings: their.rings, name: their.name }; fin({ ok: true, side, seed: (Math.imul(n, 2654435761) ^ Math.imul(q.n, 2654435761)) >>> 0, teams: side ? [b, a] : [a, b] });
    }; line.send(hello); timer = setInterval(() => { if (Date.now() - t0 > wait) return fin({ ok: false, why: 'Nobody answered.' }); line.send(hello); }, 500);
  });
}
