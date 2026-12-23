import os; os.environ['DRAFT'] = '1'
import cProfile, pstats, sys
from hair import *
K = Hair('t'); K.head(tris=2900, res=.0026); K.tint_hair('#6b3f26')
P = cProfile.Profile(); P.enable(); K.hair(sys.argv[1], 'hair_0', tris=2900, **eval('dict(' + (sys.argv[2] if len(sys.argv) > 2 else '') + ')')); P.disable(); pstats.Stats(P).sort_stats('cumtime').print_stats(22)
