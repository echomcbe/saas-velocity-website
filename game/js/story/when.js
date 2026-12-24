// Small questions the story asks about the world, written as text in the data files, and the names that are filled into lines.
//   done:m05  quest:m05 (running)  gate:fire  flag:name  !anything  key=value  gates>=3  act:2 (or later)  ending:come  time:night|day|morning|evening
//   weather:rain  with:light_08 (that creature is out beside you or worn)  withcls:fire  owns:dark_07  has:item_id  region:coral  nights>=2 (in a row in this village)  awake>=3 (legendary rings that have risen to their second stage)  legends>=1 (legendary rings you own)  relics>=1 (relics found)  hungry  hurt  piece:r_dentelion.0 (you have that broken piece, or the whole ring)
// a|b = one of them is enough. Words with a space between them must all be true. An empty text is always true.
const RAIN = /rain|storm|shower|thunder|drizzle/;
export function check(S, cond) {
  if (!cond) return true;
  for (const w of cond.trim().split(/\s+/)) if (!(w.includes('|') ? w.split('|').some((x) => one(S, x)) : one(S, w))) return false;
  return true;
}
function one(S, w) {
  if (w[0] === '!') return !one(S, w.slice(1));
  let m = /^(\w+)(>=|<=|<|>)(-?[\d.]+)$/.exec(w); if (m) { const v = number(S, m[1]), n = +m[3]; return m[2] === '>=' ? v >= n : m[2] === '<=' ? v <= n : m[2] === '>' ? v > n : v < n; }
  m = /^([\w:]+)=(.*)$/.exec(w); if (m && m[1] === 'awake') return S.awake() === +m[2]; if (m) return String(S.flags[m[1]] ?? '') === m[2];
  const i = w.indexOf(':'), k = i < 0 ? w : w.slice(0, i), v = i < 0 ? '' : w.slice(i + 1), g = S.g;
  switch (k) {
    case 'done': return S.done(v);
    case 'quest': return !!S.quests[v] && S.quests[v].state === 'on';
    case 'gate': return !!S.flags['gate:' + v];
    case 'flag': return !!S.flags[v];
    case 'act': return (+S.flags.act || 1) >= +v;
    case 'ending': return S.flags.ending === v;
    case 'time': { const h = g.world?.hour ?? 12; return v === 'night' ? h >= 20.5 || h < 5 : v === 'morning' ? h >= 5 && h < 10 : v === 'evening' ? h >= 17 && h < 20.5 : v === 'day' ? h >= 6 && h < 20 : false; }
    case 'weather': return v === 'rain' ? RAIN.test(g.world?.weather || '') : (g.world?.weather || 'clear') === v;
    case 'with': return near(S).some((c) => c.id === v);
    case 'withcls': return near(S).some((c) => (c.cls || c.data?.cls || g.data.byId[c.id]?.cls) === v);
    case 'owns': return S.has(v);
    case 'has': return S.count(v) > 0;
    case 'region': return S.regionId === v;
    case 'piece': { const [id, n] = v.split('.'), F = g.rings?.smithy; return !!F && (!!F.forged?.[id] || [].concat(F.pieces?.[id] || []).includes(+n)); }
    case 'hungry': return (g.survival?.food ?? 100) < 30;
    case 'hurt': return g.player.hp < g.player.maxHp * 0.4;
    default: return !!S.flags[w];
  }
}
function near(S) { const g = S.g, o = []; if (g.player?.body?.id) o.push(g.player.body); const c = g.creatures?.companion || g.rings?.companion; if (c?.id && !o.includes(c)) o.push(c); for (const q of g.creatures?.list || []) if (q.team === 'player' && !q.settler && q.alive && !o.includes(q)) o.push(q); return o; }
function number(S, k) { if (k === 'gates') return S.gates; if (k === 'act') return +S.flags.act || 1; if (k === 'nights') return S.nightsHere?.() || 0; if (k === 'day') return S.day || 1; if (k === 'owned') return S.g.rings?.owned?.length || 0; if (k === 'level') return S.level; if (k === 'champions') return S.champions; if (k === 'awake') return S.awake(); if (k === 'legends') return S.awake(true); if (k === 'relics') return S.relics(); return +S.flags[k] || 0; }

/** {c:id} a creature's name, {s1:id} its young name, {a:id} the animal, {n:person}, {i:item}, {me} your own name, {ring} the name of your first ring. */
export function fill(S, text) {
  if (text.indexOf('{') < 0) return text; const d = S.g.data;
  return text.replace(/\{(\w+)(?::(\w+))?\}/g, (all, k, id) => {
    const c = d.byId?.[id]; if (k === 'c') return c?.name || id; if (k === 's1') return c?.stages?.[0]?.name || c?.name || id; if (k === 'a') return (c?.animal || id).toLowerCase(); if (k === 'n') return d.npcs?.[id]?.name || id; if (k === 'i') return d.items?.[id]?.name || id; if (k === 'me') return S.flags.name || S.g.player?.name || 'Ringbearer'; if (k === 'gates') return String(S.gates); if (k === 'left') return String(12 - S.gates);
    if (k === 'ring') { const r = S.g.rings?.companion || S.g.rings?.owned?.[0]; return d.byId?.[r?.id]?.name || 'Your ring'; } return all;
  });
}
