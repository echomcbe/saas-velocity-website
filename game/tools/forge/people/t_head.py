from hair import *
from quick import quick
A = dict(fem=dict(jaw=.90, chin=.90, lip=1.12, neck=.90, lash=1.15, browt=.85, brow=.8, brow_a=.5, tilt=6., nosew=.92, eye=1.04), masc=dict(jaw=1.10, chin=1.18, lip=.90, neck=1.10, lash=.6, browt=1.25, brow=1.5, au=24., crease=6., tilt=4., eye=.97, bridge=1.4))
ims = []
for spec in os.environ.get('W', 'fem:bob masc:tousled').split():
    who, st = spec.split(':'); K = Hair('t', face=A[who]); K.head(tris=9000, res=.00125); K.iris('#3f86a0', ring='#ffc24a'); K.tint_hair(os.environ.get('HC', '#6b3f26')); K.brows('eye', lambda P, N, a: (np.tile(hexc(os.environ.get("HC", "#6b3f26")) * .75, (len(P), 1)), np.zeros(len(P)), np.full(len(P), .7)))
    K.hair(st, 'hair_0'); K.mats['skin'] = dict(size=1024, tint=hexc('#e8b896'), bake=dict(shade=(.74, .52, .48))); K.mats['eye'] = dict(size=512); K.build(); p = os.path.dirname(sys.argv[1]) + f'/q_{who}_{st}.png'; quick(K, p, os.environ.get('V', 'front face prof'), int(os.environ.get('Z', 500))); ims.append(Image.open(p)); K.say('quick')
    K.write(sys.argv[1]); json.dump({**K.info, 'pose': K.pose}, open(sys.argv[1] + '.json', 'w'))
w = max(i.width for i in ims); o = Image.new('RGB', (w, sum(i.height for i in ims))); y = 0
for i in ims: o.paste(i, (0, y)); y += i.height
o.save(os.path.dirname(sys.argv[1]) + '/q.png')
