import sys, os; os.environ['DRAFT'] = '1'
from cast import *
import folk
n = NPC['oda']; s = Cast('oda', build='medium', H=.268, face=face_of('oda', n['look'], 'she'), body={}); s.hsz = 1.; s.hand_frame(); s.skin = {}; s.tint('#a9683f', '#ffffff', '#5a3a20')
for bare in (0, 1.):
    s.hands(tris=1000, slim=1.04, bare=bare); v = s.parts[-2]['v']; print(bare, len(s.parts[-2]['f']), v.min(0).round(3), v.max(0).round(3))
s.outer('#3b332e', '#a8712e', .965, s.opening([(.9, .050), (1.05, .036), (1.2, .044), (1.33, .078), (1.40, .078)]), sleeve=0, thick=.007, tris=1300, piping=.0055, back=True)
for p in s.parts[2:4]: v = p['v'][p['f']].reshape(-1, 3); print(len(p['f']), v.min(0).round(3), v.max(0).round(3))
