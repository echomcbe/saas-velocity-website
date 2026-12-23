"""WATER 2. Orca: the war admiral. Plated head, blade fin, a ring of tide round the body. Strategic, dry humour, protects its pod to the last."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
K = Beast('water_02'); GLOW = '#3f8fb8'; K.lift = .55
K.pal('fin', ['#0e2348', '#1d4b86', '#4fe0f0'], rim='#c8fbff', glow=(0, .25)); K.pal('ring', ['#4fd8f0', '#e8ffff', '#4fd8f0'], glow=.45); K.pal('tooth', ['#e0d8c0', '#fffdf4']); K.pal('armor', ['#f4fbff', '#bfe2f2', '#5fb8d8'], rib='#ffffff', rim='#2f7fae'); K.pal('foam', ['#7fe8f8', '#ffffff'], glow=.3); K.pal('coral', ['#0f3a66', '#3fd0e8'], glow=(0, .5))
K.swimmer([(1.30, 1.00, .10, .10), (1.08, 1.02, .25, .23), (.70, 1.05, .36, .36), (.15, 1.07, .42, .43), (-.45, 1.07, .36, .37), (-1.05, 1.05, .21, .23), (-1.50, 1.04, .10, .12), (-1.72, 1.04, .055, .07)], H=1.0, head=(0, 1.06, .82))
K._e('head', (0, .03, .38), (.21, .16, .17), .12); K.fish(y=-.085, z0=-.02, z1=.58, up=-3, open_=.012); K.look('fierce', at=(.26, .030, .26), look=(.86, .10, .50), size=.070, top='#1f9fd0', low='#c8ffff', slit=.42, tall=.7, tilt=10, lid=.014); h = K.h; K.freeze()
K.teeth('tooth', 11, .052, .017, True, 6, 92, None); K.teeth('tooth', 11, .046, .016, False, 11, 90, None)
B = K.bline
K.blade([(0, 1.38, .10), (0, 1.70, -.10), (0, 2.02, -.34), (0, 2.26, -.62)], [.26, .20, .10, .004], (1, 0, 0), .15, 'body2', 'fin', 12, .06)
for x, z, y in ((.0, -.55, 1.40), (0, -.85, 1.27), (0, -1.10, 1.18)): K.blade([(0, y - .02, z), (0, y + .14, z - .12), (0, y + .22, z - .28)], [.09, .06, .003], (1, 0, 0), .22, 'body3' if z > -.8 else 'body4', 'fin')
K.pair('pf', 'body1', (.30, .92, .55)); K.blade([(.26, .92, .55), (.62, .74, .42), (.98, .58, .12), (1.16, .52, -.20)], [.13, .17, .11, .004], (-.4, 1, .1), .20, 'pfR', 'fin', 11, .05)
K.pair('fl', 'body5', (.04, 1.04, -1.72)); K.blade([(.0, 1.04, -1.66), (.28, 1.06, -1.86), (.58, 1.10, -2.06), (.80, 1.14, -2.30)], [.12, .15, .09, .004], (0, 1, 0), .20, 'flR', 'fin', 11, .04)
for i, (z, a, L_) in enumerate(((.66, .12, .42), (.62, .62, .40), (.36, .30, .44), (.32, .86, .42), (.06, .10, .46), (.04, .58, .44))): o = V(0, 1.06, z); p, n = K.hit(o, V(np.sin(a), np.cos(a), .1), .7); K.lock(p, V(.02, .05, -1), n, L_, .125, 'head' if z > .8 else 'body0' if z > .5 else 'body1', .06, .05, flat=.22, tint=K.T('armor'))
K.ringof((0, 1.06, -.20), .74, .030, 'ring', 'body2', axis=(0, .16, 1), wave=.05, waves=9, thick=[1, 1.5, .8, 1.6, 1.]); K.ringof((0, 1.06, -.26), .84, .012, 'foam', 'body2', axis=(0, .16, 1), wave=.07, waves=7)
for i in range(9): a = np.radians(8 + i * 20); K.ball(V(np.sin(a) * .80, 1.06 + np.cos(a) * .80, -.12 - .1 * (i % 3)), .020 + .012 * (i % 2), 'foam', 'body2')
K.coat('#0f2347', '#0b1a38', '#f2fbff', 'slick', .05, bellyw=.35, mouthc='#7a2a3a', marks=[K.m_head('#f2fbff', (.30, .13, .06), (.12, .060, .15)), K.m_region('#f2fbff', (.36, .92, -.62), (.14, .13, .34), .1), K.m_line('#4fe0f0', [(.30, 1.30, .60), (.44, 1.12, .20), (.42, 1.22, -.25), (.36, 1.02, -.60), (.22, 1.14, -1.05), (.10, 1.06, -1.45)], .020, .6), K.m_line('#4fe0f0', [(.20, 1.40, .45), (.36, 1.28, .05), (.34, 1.34, -.40), (.22, 1.22, -.85)], .012, .5)])
K.pose = dict(body0=[-.10, .22, 0], body1=[-.16, 0, .0], head=[.05, .10, 0], jaw=[.30, 0, 0], body3=[-.10, -.18, 0], body4=[-.18, -.22, 0], body5=[-.22, -.2, 0], pfR=[0, .1, .25], pfL=[.0, -.1, .15])
K.save()
