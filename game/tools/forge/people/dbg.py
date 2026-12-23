import sys, os; os.environ['DRAFT'] = '1'
from cast import *
import wardrobe
n = NPC['yara']; L = n['look']; s = Cast('yara', build='medium', H=.268, face=face_of('yara', L, 'she'), body={}); s.hsz = 1.; s.hand_frame(); s.skin = {}; s.kid = 0; s.R_ = {}; s.name = 'yara'; s.motif = 'wave'; s.tint('#a9683f', '#ffffff', '#5a3a20')
def rep(t):
    for i, p in enumerate(s.parts):
        v = p['v'][p['f']].reshape(-1, 3); c = v[np.abs(v[:, 0]) > .08]; print(t, i, p['mat'], len(p['f']), 'y', v[:, 1].min().round(3), v[:, 1].max().round(3), 'side top', c[:, 1].max().round(3) if len(c) else None)
s.base(L); rep('base')
s.shirt('#3f5f7a', '#f2e6cf', y0=.95, sleeve=0, cuffh=0, belt=1, under=.002); rep('shirt')
s.outer('#c9402f', '#f2e6cf', .945, s.opening([(.9, .010), (1.2, .02), (1.4, .06)]), sleeve=.95, thick=.012); rep('outer')
