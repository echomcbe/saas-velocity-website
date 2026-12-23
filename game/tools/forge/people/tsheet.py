"""tsheet.py [names] : pictures of the tools, two sides each."""
import sys, pickle; from people import Person; from quick import quick; from PIL import Image
D = '/tmp/claude-0/s/398885315569/scratchpad/work/humans/tools/'; ims = []
for n in sys.argv[1:]:
    K = Person('x'); K.prims, K.mats, K.bones, K.info, K.pose = pickle.load(open(D + n + '.pkl', 'rb')); K.bi = {'root': 0, 'head': 1}; K.bones.append(['head', 'root', K.bones[0][2]]) if len(K.bones) == 1 else 0; [p.update(w=__import__('numpy').c_[p['w'][:, :1], p['w'][:, :1] * 0]) for p in K.prims]
    quick(K, D + n + '.png', 'side hero', 460); ims.append(Image.open(D + n + '.png').convert('RGB'))
w = max(i.width for i in ims); h = ims[0].height; c = 2; r = -(-len(ims) // c); o = Image.new('RGB', (w * c, h * r)); [o.paste(m, ((i % c) * w, i // c * h)) for i, m in enumerate(ims)]; o.save(D + 'sheet.png')
