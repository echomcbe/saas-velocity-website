// Talking to Hesper, Corwin and Pell: questions you can ask, what each of them wants, and messages carried between two people who do not speak.
import { Talk } from '../talk.js';
import { PEOPLE } from '../folk.js';
import { el, card, cards } from '../board.js';
import { face } from '../pics.js';
import { chalk } from './scene.js';
import W from './words.js';
const $ = id => document.getElementById(id);
// The two answers about the spoon are not in the script; Pell only reports them.
const SPOON = { hesper: ['M.Q. That’s Mam’s. She stirred everything with that.', 'He threw it. Nine years back. It missed.', 'I threw it back. That’s different.'], corwin: [{ slate: 'MAM’S.', act: 'He turns it over, very gently.' }, { slate: 'SHE THREW IT.', act: 'He feels the back of his head.' }] };
const HINT = { hesper: 'Has lost a gull called Dorothy.', corwin: 'Is trying to finish a letter.', pell: 'Wants to know whose spoon this is.' }, DONE = { hesper: 'Knows where Dorothy lives now.', corwin: 'Has finished his letter.', pell: 'Knows whose spoon it is.' };
export class Natter extends Talk {
  constructor(g, end, tale) { super(g, end); this.tale = tale; }
  get q() { return this.tale.t; }
  // People speak, Corwin writes.
  say(l) { if (typeof l === 'string') { $('talktext').classList.remove('chalk'); super.say(l); return; } super.say(' '); const e = $('talktext'); e.classList.add('chalk'); e.replaceChildren(chalk(l)); this.saying = 0; this.g.snd.fx('stick'); }
  open(id) { this.id = id; const P = PEOPLE[id], t = this.trip; $('talkname').textContent = P.name; $('talkjob').textContent = P.job; this.g.show('talk'); if (!t.met.includes(id)) this.lines(P.first, () => { t.met.push(id); this.g.keep(); this.menu(true); }); else this.menu(); }
  menu(quiet) {
    const P = PEOPLE[this.id], t = this.trip, id = this.id, T = this.tale, n = this.n++; if (!quiet) { const after = T.over && W.after[id], news = !after && P.heard && t.told.includes('seen2') && !t.told.includes('hd-' + id); if (news) { t.told.push('hd-' + id); this.say(P.heard[t.nights % P.heard.length]); } else this.say(after ? after[(t.nights + n) % after.length] : P.again[(t.nights + n) % P.again.length]); }
    const fresh = P.ask.map((q, i) => [q, i]).filter(([, i]) => !t.told.includes('q-' + id + i)), B = [], M = T.message(id); if (M) B.push([M.label, () => this.pass(M), true]);
    B.push(...this.goal(id, P)); if (fresh.length) B.push([fresh[0][0].q, () => this.ask(...fresh[0]), !B.length]); B.push(['Ask about something else', () => this.more_()], ['Trade', () => this.trade()], ['Say goodbye', () => { const b = P.bye[(t.nights + n) % P.bye.length]; this.say(b); this.buttons([['Go', () => this.close(), true]]); }]); this.buttons(B);
  }
  ask(q, i) { const t = this.trip, k = 'q-' + this.id + i; this.lines(this.tale.bend(this.id, q), () => { if (!t.told.includes(k)) { t.told.push(k); if (!t.heard.includes(this.id) && PEOPLE[this.id].ask.filter((_, j) => t.told.includes('q-' + this.id + j)).length > 2) { t.heard.push(this.id); this.g.got(PEOPLE[this.id].name + ' trades with you for less now'); } this.tale.asked(this.id, q.q); this.g.keep(); } this.menu(true); }); }
  more_() { const P = PEOPLE[this.id], t = this.trip, all = P.ask.map((q, i) => [q.q, () => this.ask(q, i), !t.told.includes('q-' + this.id + i)]), per = 5, pages = Math.ceil(all.length / per), p = this.page = (this.page || 0) % pages; this.buttons([...all.slice(p * per, p * per + per), ...(pages > 1 ? [['More', () => { this.page = p + 1; this.more_(); }]] : []), ['Ask about fires', () => { this.say(this.g.fires() || 'You have found every old fire pit on the island.'); this.menu(true); }], ['Back', () => { this.page = 0; this.menu(true); }]]); }
  // A message from the other side: say it straight, say it kindly, or keep it to yourself.
  pass(M) { this.say(M.lead); this.buttons(M.m.choices.map((c, i) => [c.q, () => { this.q.msgs[M.m.id] = c.how; this.g.keep(); this.lines([...c.pass.map(x => '“' + x + '”'), ...c.answer], () => this.menu(true)); }, !i])); }
  goal(id, P) {
    const t = this.trip, G = P.goal, did = k => t.did.includes('q-' + k), asked = t.told.includes('ask-' + id); if (did(id)) return []; const end = lines => () => this.lines(lines, () => { t.did.push('q-' + id); this.g.keep(); this.g.snd.sting('win'); this.tale.thanks(id); this.menu(true); }), out = [];
    if (id !== 'pell' && t.told.includes('ask-pell') && !did('pell') && !t.told.includes('spoon-' + id)) out.push(['Show the wooden spoon', () => this.lines(SPOON[id], () => { t.told.push('spoon-' + id); this.g.keep(); this.menu(true); })]);
    if (!asked) return [...out, ['Is there anything you need?', () => this.lines(G.ask, () => { t.told.push('ask-' + id); this.g.keep(); this.menu(true); })]];
    if (id === 'hesper') out.push(t.told.includes('dorothy') ? ['Tell her where Dorothy is', end(G.done), true] : ['Ask about Dorothy', () => this.lines([G.during[t.nights % 3]], () => this.menu(true))]);
    if (id === 'corwin') out.push(this.tale.t.n > 8 || this.tale.over ? ['“Try it shorter.”', end(G.done), true] : ['Look at his letter', () => this.lines([G.during[t.nights % 3]], () => this.menu(true))]);
    if (id === 'pell') out.push(['hesper', 'corwin'].every(k => t.told.includes('spoon-' + k)) ? ['Tell Pell about the spoon', end(G.done), true] : ['Ask about the spoon', () => this.lines([G.during[t.nights % 3]], () => this.menu(true))]); return out;
  }
  trade(note) { super.trade(this.id === 'corwin' ? '' : note); const P = PEOPLE[this.id]; this.back = () => { this.g.show('talk'); this.say(P.again[(this.trip.nights + this.n++) % P.again.length]); this.menu(true); }; }
  known() { const t = this.trip, ids = Object.keys(PEOPLE).filter(k => t.met.includes(k)), left = Object.keys(PEOPLE).length - ids.length; return [el('h3', '', 'People you know'), cards(ids.map(k => card({ pics: [face(k)], name: PEOPLE[k].name, text: PEOPLE[k].job.replace(/^./, c => c.toUpperCase()) + '. ' + (t.did.includes('q-' + k) ? DONE[k] : t.told.includes('ask-' + k) ? HINT[k] : '') }))), el('p', 'tip', !ids.length ? 'You have not met anybody yet.' : left ? 'There ' + (left > 1 ? 'are ' + left + ' more people' : 'is one more person') + ' on this island.' : 'You have met everybody on this island. It did not take long.'), ...this.tale.kept()]; }
}
