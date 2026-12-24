"""VASTARYN, the head alone (face draft). A skull of its own: one still plane like a shield, broad at the brow, a short blunt point below, a fine keel down the middle. The brow does not end: it is the horns, two scythes whose points never touch.
Four eyes in one gaze: two large and near, in which the other land is mirrored; two small and far. No lips, no nostrils."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_skull import *
K = begin('myth_space_head', 2.0, (0, 4.45, 1.0)); K.L = K.S = 2.; W, b, B, h, e, c = K.W, K.b, K.b.bone, K.h, K._e, K._c; H = K.H; K.shade = (.50, .46, .68)
K.nb = V(0, 1.6, -1.6); K.nk = [V(0, 2.6, -1.7)]
NK = [(0, -.10, -.35), (0, .75, -1.00), (0, 1.75, -1.50), (0, 2.80, -1.55), (0, 3.70, -1.12), (0, 4.32, -.36), (0, 4.52, .34), h(0, .03, -.13)]; NR = [.52, .40, .30, .235, .195, .175, .175, .19]
B('neck0', 'root', NK[0]); B('neck1', 'neck0', NK[1]); B('neck2', 'neck1', NK[2]); B('neck3', 'neck2', NK[3]); B('head', 'neck3', h(0, .02, -.16)); B('jaw', 'head', h(0, -.10, .02))
tube(K, NK, NR, ['neck0', 'neck1', 'neck2', 'neck3', 'head'], .10)
bones(K); skull(K); gaze(K); nap = velvet_nap(K); K.relief_ = relief(K)
T = catmull(np.array(NK), 70); tg = unit3(np.gradient(T, axis=0)); bk = np.stack([0 * tg[:, 0], tg[:, 2], -tg[:, 1]], 1)
def fold(t, q, P): c = mix(mix(np.tile(mf.DEEP, (len(t), 1)), mf.VELV, smooth(0, .5, t)), EDGE, smooth(.70, .98, t) * .85); c = c * (1 + .35 * (noise3(P * 70, 1., 2) - .5))[:, None]; return c, 1., c * .04
if GREY: fold = lambda t, q, P: (np.tile(X('#a9a6a2'), (len(t), 1)), 1., np.zeros((len(t), 3)))
u = np.linspace(0, 1, 70); hv = .07 * smooth(.95, .75, u) * smooth(-.02, .25, u) + .002; R_ = np.interp(u, np.linspace(0, 1, 8), NR)
W.sheet(np.stack([T + bk * (R_ * .92 + hv * a_)[:, None] - tg * (.45 * hv * a_ ** 1.5)[:, None] + V(1, 0, 0) * (.018 * a_ ** 1.6 * np.sin(u * 23 + a_ * 1.2) * smooth(1., .85, u))[:, None] for a_ in np.linspace(0, 1, 9)]), fold, ['neck0', 'neck1', 'neck2', 'neck3', 'head'], 'fold', 160)
velvet(K, extra=nap); K.pose = dict(neck2=[0, .06, 0], head=[.10, -.06, .07], hornR=[-.05, .03, -.045], hornL=[.02, 0, 0], lidR=[.10, 0, 0], lidL=[.0, 0, 0]); W.rough = {}; W.done(); K.save(res=.012, tris=70000)
