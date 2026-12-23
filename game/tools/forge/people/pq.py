"""pq.py NAME "views" SIZE POSE-json [OUT] : look at the last build again in another pose, without building."""
import sys, os, json, pickle; from people import Person; from quick import quick
D = '/tmp/claude-0/s/398885315569/scratchpad/work/humans/' + sys.argv[1]; K = Person('x'); K.prims, K.mats, K.bones, K.info, K.pose = pickle.load(open(D + ('/F.pkl' if os.path.exists(D + '/F.pkl') and os.path.getmtime(D + '/F.pkl') > os.path.getmtime(D + '/K.pkl') and not os.environ.get('RAW') else '/K.pkl'), 'rb')); K.bi = {b[0]: i for i, b in enumerate(K.bones)}
P = {'idle': dict(faR=(0, .1, -.27), faL=(0, -.1, .27), fbR=(-.30, 0, -.05), fbL=(-.30, 0, .05), baR=(-.06, .10, .03), bbR=(.08, 0, 0), baL=(.05, -.06, -.02), head=(0, -.12, .03)),
     'run': dict(hips=(.12, .1, 0), chest=(.08, -.3, 0), faR=(.8, 0, -.25), fbR=(-1.5, 0, 0), faL=(-.8, 0, .25), fbL=(-1.6, 0, 0), baR=(-1.1, 0, 0), bbR=(1.2, 0, 0), baL=(.6, 0, 0), bbL=(1.1, 0, 0), bcL=(.5, 0, 0), jaw=(.12, 0, 0)),
     'test': dict(faR=(0, 0, 1.35), fbR=(0, 0, .9), faL=(-1.4, 0, .3), fbL=(-1.2, 0, 0), baR=(-1.5, 0, 0), bbR=(1.6, 0, 0), baL=(0, 0, -.45), lids=(1.0, 0, 0), jaw=(.22, 0, 0), gripA=(0, 0, 1.6), gripB=(0, 0, -1.6)),
     'fist': dict(gripA=(0, 0, 1.6), gripB=(0, 0, -1.6)), 'blink': dict(lids=(1.0, 0, 0), jaw=(.2, 0, 0)), 'bind': {}}
a = sys.argv[4] if len(sys.argv) > 4 else 'idle'; pose = {**K.pose, **(P[a] if a in P else json.loads(a))}; quick(K, D + '/' + (sys.argv[5] if len(sys.argv) > 5 else 'p.png'), sys.argv[2], int(sys.argv[3]), pose=pose)
