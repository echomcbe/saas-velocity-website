from hair import *
from quick import quick
A = dict(jaw=.92, chin=.95, neck=.92, brow_a=.4); ims = []
for st in os.environ.get('STY', 'short tousled ponytail braid bun long curly').split():
    K = Hair('t', face=A); K.head(tris=5000, res=.0017); K.iris('#6b4a2a'); K.tint_hair(os.environ.get('HC', '#6b3f26')); K.brows('eye', lambda P, N, a: (np.tile(hexc('#6b3f26') * .75, (len(P), 1)), np.zeros(len(P)), np.full(len(P), .7)))
    K.hair(st, 'hair_0'); K.mats['skin'] = dict(size=1024, tint=hexc('#e8b896'), bake=dict(shade=(.74, .52, .48))); K.mats['eye'] = dict(size=512); K.mats['cloth'] = dict(size=512); K.build(); p = os.path.dirname(sys.argv[1]) + f'/q_{st}.png'; quick(K, p, os.environ.get('VV', 'face prof'), 420); ims.append(Image.open(p)); K.say("quick")
c = 2 if len(ims) > 3 else 1; r = -(-len(ims) // c); o = Image.new('RGB', (ims[0].width * c, ims[0].height * r))
for i, m in enumerate(ims): o.paste(m, (i % c * m.width, i // c * m.height))
o.save(os.path.dirname(sys.argv[1]) + '/q.png')
