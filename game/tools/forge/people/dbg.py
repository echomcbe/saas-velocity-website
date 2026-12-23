import sys, os; os.environ['DRAFT'] = '1'
from cast import *
s = Cast.make(sys.argv[1], .0026)
for i, p in enumerate(s.parts):
    if p['mat'] == 'cloth' and len(p['f']): q = p['v'][p['f']].reshape(-1, 3); print(i, len(p['f']), getattr(p['paint'], '__qualname__', '')[:20], q.min(0).round(2), q.max(0).round(2))
