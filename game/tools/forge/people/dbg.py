from hair import *; from quick import quick
K = Hair('t', face=dict(jaw=.9)); K.head(tris=9000, res=.00125); K.iris(); K.mats['skin'] = dict(size=1024, tint=hexc('#e8b896'), bake=dict(shade=(.74, .52, .48))); K.mats['eye'] = dict(size=512); K.build()
D = '/tmp/claude-0/s/398885315569/scratchpad/work/humans/t_head/'
def crop(n, tag): quick(K, D + n, 'front', 1500); Image.open(D + n).crop((760, 420, 1160, 820)).resize((640, 640)).save(D + tag)
crop('a.png', 'a1.png')
c = K.mats['skin'].copy(); K._tx = {}; K.mats['skin'] = {**c, 'color': Image.new('RGB', (8, 8), (230, 225, 222)), 'orm': Image.new('RGB', (8, 8), (255, 180, 0))}; K.mats['skin'].pop('normal'); crop('a.png', 'a2.png')
for p in K.prims:
    if p['mat'] == 'skin': p['n'] = normals(p['v'], p['f'])
crop('a.png', 'a3.png')
o = Image.new('RGB', (1920, 640)); [o.paste(Image.open(D + f'a{i + 1}.png'), (640 * i, 0)) for i in range(3)]; o.save(D + 'd.png')
