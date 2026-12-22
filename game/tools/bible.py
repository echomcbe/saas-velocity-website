"""Turns data/creatures_*.txt into data/creatures.json and checks that nothing repeats. bible.py [folder with poke.json moves.json pals.json]"""
import json, os, re, sys, itertools, collections as C
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'); REF = sys.argv[1] if len(sys.argv) > 1 else None
BODY = [('Prowler', 'land'), ('Runner', 'land'), ('Brute', 'land'), ('Crawler', 'land'), ('Serpent', 'water'), ('Glider', 'water'), ('Deep one', 'water'), ('Ambusher', 'water'), ('Dragon', 'air'), ('Great bird', 'air'), ('Silk wing', 'air'), ('Spirit', 'air')]
S = dict(Be='Beast', St='Storm')
R = dict(CI='Cinderhorn', SU='Sunscar Desert', GO='Goldgrass Plains', EL='Elderwood', MI='Mirefen', FR='Frostmantle', ST='Stormbreak Cliffs', CO='Coral Shallows', DE='The Deep', HO='Hollowdeep', SK='The Skyshards', LA='Lanternport', CG='Cogspire', RU='The Old Empire', BL='Bloomvale', DU='Duskmoor')
bad = []; out = []; classes = {}
PAIRS = [(0, 1), (2, 3), (4, 5), (0, 2), (1, 3), (0, 4), (1, 5), (2, 4), (3, 5), (0, 3), (1, 4), (2, 5), (0, 5), (1, 2)]
att = lambda s: dict(zip(('name', 'does'), (q.strip() for q in s.split(':', 1))))
for fn in ('creatures_1.txt', 'creatures_2.txt', 'creatures_3.txt'):
    for l in open(os.path.join(D, fn), encoding='utf8').read().splitlines():
        if not l or l[0] == '#': continue
        if l[0] == '@': cl, st, mk = l[1:].split('|'); st, mk = st.split(), mk.split(';'); classes[cl] = dict(shared=[]); n = 0; [bad.append(f'{cl}: repeated {w}') for w, q in (('style', st), ('marking', mk)) if len(set(q)) != 12 or len(q) != 12]; continue
        if l[0] == '$': classes[cl]['shared'] = [att(q) for q in l[1:].split('|')]; continue
        f = l.split('|'); leg = n >= 12
        if len(f) != (11 if leg else 10): bad.append(f'{f[0]}: {len(f)} fields'); n += 1; continue
        c = dict(name=f[0], title=f[1], cls=cl, legendary=leg, region=R[f[2]], home=f[3], when=f[4], personality=f[5], story=f[6], shared=[classes[cl]['shared'][q] for q in PAIRS[n]], own=[att(f[7]), att(f[8])], finisher=att(f[9]))
        c.update(dict(body=f[10]) if leg else dict(body=BODY[n][0], lives=BODY[n][1], style=st[n], marking=mk[n])); out.append(c); n += 1
for cl in classes:
    q = [c for c in out if c['cls'] == cl]
    if len(q) != 14: bad.append(f'{cl}: {len(q)} creatures')
    r = C.Counter(c['region'] for c in q); bad += [f'{cl}: {v} in {k}' for k, v in r.items() if v > 2]; classes[cl]['regions'] = len(r)
def uniq(what, L):
    for k, v in C.Counter(x.lower() for x in L).items():
        if v > 1: bad.append(f'repeated {what}: {k} x{v}')
uniq('name', [c['name'] for c in out]); uniq('title', [c['title'] for c in out]); uniq('home', [c['home'] for c in out]); uniq('story', [c['story'] for c in out]); uniq('attack', [a['name'] for c in out for a in c['own'] + [c['finisher']]] + [a['name'] for q in classes.values() for a in q['shared']]); uniq('personality', [c['personality'] for c in out])
uniq('look', ['/'.join((c['body'], c['style'], c['marking'])) for c in out if not c['legendary']])
if REF:
    key = lambda s: re.sub('[^a-z]', '', s.lower()); J = lambda f: json.load(open(os.path.join(REF, f)))
    known = {key(q['name']): 'Pokemon' for q in J('poke.json')['results']}; known.update({key(q['title']): 'Pal' for q in J('pals.json')['query']['categorymembers']}); mv = {key(q['name']) for q in J('moves.json')['results']}
    import difflib
    for c in out:
        k = key(c['name'].split()[0])
        if k in known: bad.append(f"name taken: {c['name']} ({known[k]})")
        else:
            m = difflib.get_close_matches(k, known, 1, .86)
            if m: bad.append(f"name very close: {c['name']} ~ {m[0]} ({known[m[0]]})")
    for a in {a['name'] for c in out for a in c['own'] + [c['finisher']]} | {a['name'] for q in classes.values() for a in q['shared']}:
        if key(a) in mv: bad.append(f'attack name is a Pokemon move: {a}')
print(len(out), 'creatures', len(classes), 'classes', {k: v['regions'] for k, v in classes.items()}); print('per region', dict(C.Counter(c['region'] for c in out).most_common())); print('own attacks', sum(3 for _ in out), 'shared', sum(len(q['shared']) for q in classes.values())); print(len(bad), 'problems'); print('\n'.join(bad))
json.dump(dict(classes=classes, creatures=out), open(os.path.join(D, 'creatures.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
