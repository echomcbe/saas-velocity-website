"""hero_out.py OUTDIR masc|fem : builds a preset with every hair style and pack stage once and writes hero[_fem].glb (body, its own hair, first pack) and hero[_fem]_kit.glb (all hair styles and pack stages, same bones)."""
import sys, os, json, pickle
from ringbearer import *
STYLES = ('tousled', 'short', 'bob', 'ponytail', 'braid', 'bun', 'long', 'curly')
if __name__ == '__main__':
    d, who = sys.argv[1:3]; os.makedirs(d, exist_ok=True); own = dict(masc='tousled', fem='bob')[who]; K = hero(who, None, (0, 1, 2), STYLES); K.mats['gear'] = dict(K.mats['cloth'], size=1024)
    for p in K.parts: p['mat'] = 'gear' if p['node'].startswith(('pack_', 'hair_')) and p['mat'] == 'cloth' else p['mat']
    K.census(); K.build(); al = K.prims; nm = 'hero' if who == 'masc' else 'hero_fem'; info = {**K.info, 'pose': K.pose}
    for f, k in ((nm, lambda n: not n.startswith(('hair_', 'pack_')) or n in ('hair_' + own, 'pack_0')), (nm + '_kit', lambda n: n.startswith(('hair_', 'pack_')))):
        K.prims = [p for p in al if k(p['node'])]; K.write(f'{d}/{f}.glb'); json.dump(info, open(f'{d}/{f}.json', 'w')); K.say(f, sum(len(p['f']) for p in K.prims), 'tris', os.path.getsize(f'{d}/{f}.glb') // 1024, 'KB')
        o = d + '/' + f; os.makedirs(o, exist_ok=True); pickle.dump((K.prims, K.mats, K.bones, K.info, K.pose), open(o + '/K.pkl', 'wb'))
    K.prims = al; o = d + '/' + nm + '_all'; os.makedirs(o, exist_ok=True); pickle.dump((K.prims, K.mats, K.bones, K.info, K.pose), open(o + '/K.pkl', 'wb'))
