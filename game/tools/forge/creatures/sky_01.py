"""SKY 1. Eagle: king of the high wind. Feather armour, a collar of cloud, crown feathers and a long ribbon tail. Proud, fair, never blinks first."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
K = Beast('sky_01'); GLOW = '#8fc4ff'
K.pal('beak', ['#ffcf4a', '#f2a01e', '#6a3a12'], glow=0); K.pal('claw', ['#4a3418', '#1c140c']); K.pal('prim', ['#e9f3ff', '#7fb6ee', '#1f4f9e'], rib='#ffffff', barbs=.8); K.pal('sec', ['#ffffff', '#bfe0ff', '#5a9be0'], rib='#ffffff', barbs=.8); K.pal('cov', ['#d9ecff', '#ffffff'], rim='#ffd36a', barbs=.5); K.pal('crown', ['#ffffff', '#ffe08a', '#ffb52e'], rib='#fff6d8', barbs=.5, glow=(.0, .25)); K.pal('cloud', ['#c5dcf6', '#ffffff', '#ffffff']); K.pal('tail', ['#ffffff', '#8cc6ff', '#2f6cc4'], rim='#ffd36a', rib='#ffffff', barbs=.8); K.pal('feat', ['#a8ccf2', '#ffffff'], rib='#e8f3ff')
K.bird(ht=1.05, body=(.25, .27, .40), pitch=42, H=.62, legr=1.5, foot=1.9, stance=1.15, neck=[(0, 1.42, .34), (0, 1.62, .40)], head=(0, 1.76, .48), nr=(.20, .15, .125))
K.beak([(.055, .13), (.060, .24), (.020, .36), (-.075, .415), (-.140, .395)], width=.066); K.look('fierce', at=(.115, .035, .120), look=(.80, .02, .60), size=.066, top='#ff8a00', low='#ffe66a', slit=.42, tall=.62, tilt=6, lid=.020); h = K.h; K.freeze()
K.blade([h(.045, .070, .19), h(.115, .110, .10), h(.170, .135, -.06)], [.012, .022, .002], (-.2, 1, .2), .6, 'head', 'feat')
for i, (z, x, L_) in enumerate(((.02, 0, .50), (-.05, .05, .46), (-.10, .09, .40), (-.12, .13, .30))): p, n = K.hit(h(x, .03, z), V(x * 3, 1, -.2)); K.leaf(p, (x * 3.2, .75, -1.), V(0, 1, .4), L_, .050, 'crown', 'head', 'feather', .20, mirror=x > 0)
K.around(K.nline, [.25, .42, .59, .76, .90], np.linspace(0, 3.14, 7), .22, .060, lambda t: 'chest' if t < .3 else 'neck' if t < .8 else 'head', 'feat', lift=.08, tip=.12)
for i in range(11): a = np.pi * i / 10; o = K.nk[0] + V(0, .06, .02); q = o + V(np.sin(a) * .30, -np.cos(a) * .10 * -1 * .9, np.cos(a) * .27); K.b.ell('chest', q, V(.105, .085, .105) * (1 + .18 * (i % 2)), .03)
K.locks.append((catmull([K.nk[0] + V(np.sin(a) * .31, np.cos(a) * .09 + .06, np.cos(a) * .28) for a in np.linspace(0, np.pi, 9)], 26), np.full(26, .115), V(0, 1, 0), K.T('cloud')))
c, f, u = K.bc, K.bf, K.bu
for r, (t, L_) in enumerate(((.55, .26), (.30, .27), (.02, .27), (-.28, .26))):
    for a in np.linspace(.25, 1.9, 5): o = c + f * K.br[2] * t; p, n = K.hit(o, u * np.cos(a) + V(np.sin(a), 0, 0), .6); K.leaf(p, -f + n * .05, n, L_, .095, 'cov', 'spine', 'feather', .02, thick=.004, m=7)
K.wing(c + V(.20, .20, .06), c + V(.62, .62, -.12), c + V(1.10, 1.02, .02), c + V(1.52, 1.34, -.06), Lp=1.05, Ls=.70, w=.100, back=(.12, -.75, -.62), out=(.80, .60, -.12), face=(-.15, .15, 1), arm=.070)
T = K.tail[0]
for i, x in enumerate((0, .28, .56, .84)): K.leaf(T + V(x * .06, .01 * i, 0), (x * .75, -.18, -1.), V(0, 1, .1), [1.25, .95, .85, .75][i], .085, 'tail', 'tail0', 'feather', -.10, .10 * (i > 0), mirror=x > 0)
for d in (.9, 1.2): K.leaf(T + V(.03, 0, 0), (.30 * d, .10, -1), V(0, 1, 0), 1.5 * d, .045, 'crown', 'tail0', 'feather', .22, .2, m=16)
hip = K.bleg
for i, t in enumerate((.1, .5, .85)):
    for a in (-1.4, -.4, .6, 1.6): p, n = K.hit(lerp(hip[0], hip[1], t), V(np.cos(a), 0, np.sin(a)), .3); K.tuft(p, (.08, -1, -.12), n, .20, .055, 'baR', 'feat', .08, .08)
K.claw(1.8)
K.coat('#bcdcff', '#dcecff', '#ffffff', 'feather', .070, marks=[K.m_below('#ffb52e', .30, .02), K.m_head('#1f4f9e', (.13, .035, .10), (.085, .050, .12)), K.m_line('#2f6cc4', [(.16, .02, .06), (.17, -.04, -.10), (.13, -.12, -.24)], .022, head=True)])
K.pose = dict(neck=[.05, .15, 0], head=[.10, .22, .05], waR=[0, .05, .12], waL=[0, -.05, -.12], baR=[-.10, 0, 0])
K.save()
