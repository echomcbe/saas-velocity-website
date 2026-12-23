"""ELECTRIC 3. Stag beetle: the living switch. Giant pincers that close the circuit, thunder-cloud wing cases, four humming wings. Loud, honourable, loves a duel."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
K = Beast('electric_03'); GLOW = '#4a4fa0'; K.lift = .25
K.pal('horn', ['#1a1430', '#43307a', '#c89a3a', '#fff0a0'], rings=6, glow=(0, .3)); K.pal('arc', ['#7ff4ff', '#ffffff', '#7ff4ff'], glow=.9); K.pal('case', ['#2a1f58', '#4a3a94', '#8a78e0'], rib='#7ff4ff', rim='#d8a84a', glow=(.0, .06)); K.pal('wing', ['#5fe8ff', '#bff8ff', '#ffffff'], veins='#1f8fb8', glow=.18, rough=.3); K.pal('brass', ['#7a5418', '#d8a84a', '#fff0b0']); K.pal('claw', ['#c89a3a', '#fff0a0']); K.pal('knob', ['#c89a3a', '#bff8ff', '#ffffff'], glow=(0, .9))
K.bug(head=((0, 1.02, .62), (.20, .15, .20)), thorax=((0, 1.06, .28), (.30, .23, .26), 6), abdomen=[((0, 1.02, -.14), (.32, .24, .34), 6), ((0, .96, -.62), (.25, .19, .34), 14), ((0, .86, -.98), (.13, .11, .20), 24)],
      legs=[[(.20, .94, .46), (.48, 1.06, .72), (.60, .66, .92), (.54, .40, 1.10)], [(.24, .90, .24), (.62, 1.00, .26), (.80, .54, .22), (.78, .22, .30)], [(.22, .90, .02), (.58, .96, -.28), (.74, .46, -.50), (.80, .16, -.46)]], legr=(.075, .058, .040, .016), H=.62)
K.b.ell('head', K.h(.235, .055, .10), V(.105, .105, .120) * K.H, .02); K.look('fierce', at=(.30, .090, .165), look=(.72, .42, .55), size=.105, top='#1fb8e8', low='#e8ffff', slit=0, tilt=8, lid=.018, glow=1.); h = K.h; K.freeze()
K.horn([(.12, -.02, .22), (.30, .06, .55), (.42, .18, 1.00), (.33, .28, 1.42), (.10, .34, 1.62)], (.075, .080, .066, .046, .006), 'horn', 'head', n=60)
for a, b_ in (((.385, .14, .84), (.20, .16, .98)), ((.40, .23, 1.18), (.24, .24, 1.26)), ((.30, .05, .54), (.17, .06, .66))): K.horn([a, lerp(V(*a), V(*b_), .6), b_], (.042, .030, .003), 'horn', 'head', n=14)
for q, s_ in (((0, .20, .98), 1), ((0, .27, 1.30), .8)): K.ringof(h(*q), .115 * s_, .012, 'arc', 'head', axis=(0, 1, -.15), wave=.16, waves=11)
for i in range(st(0, 2, 4)): y = .16 + .035 * i; K.leaf(h(-.01, y, .90 + .13 * i), (1, .1, .25), (0, 1, 0), .20, .018, 'arc', 'head', 'bolt', 0, thick=.005)
K.horn([(.0, .10, .10), (.0, .26, .16), (.0, .42, .34)], (.045, .036, .004), 'horn', 'head', False)
for i in (0, 1): K.hard2([h(.10, .06, .24), h(.26, .20, .42 + .1 * i), h(.42 + .1 * i, .26 + .12 * i, .46)], np.array([.014, .010, .008]) * K.H, 'brass', 'head'); K.ball(h(.42 + .1 * i, .26 + .12 * i, .46), .022, 'knob', 'head')
# wing cases, raised, and four wings
K.pair('ec', 'chest', (.10, 1.26, .12)); K.leaf((.08, 1.24, .16), (.62, .62, -.52), (-.42, .75, .35), .92, .25, 'case', 'ecR', 'round', -.16, .10, -.35, thick=.022, m=14)
for i in range(3): K.leaf(V(.17, 1.30, .06) + V(.13, .13, -.11) * (i * 1.1), (.62, .62, -.52), (-.42, .75, .35), .26, .05, 'arc', 'ecR', 'bolt', 0, thick=.012)
K.bugwing((.10, 1.24, .02), [(1.30, 1.95, .05), (1.62, 1.78, -.18), (1.55, 1.50, -.40), (1.10, 1.32, -.42), (.45, 1.22, -.22)], 'wing', None, 'wa'); K.bugwing((.10, 1.18, -.10), [(1.18, 1.28, -.48), (1.30, 1.06, -.78), (1.02, .92, -.95), (.55, .98, -.70)], 'wing', None, 'wb')
for (o, d, L_, w_, bn) in (((0, 1.06, .34), (.75, .7, .1), .30, .13, 'chest'), ((0, 1.06, .34), (0, 1, .15), .32, .14, 'chest'), ((0, 1.02, -.20), (.9, .35, 0), .36, .13, 'tail0'), ((0, .98, -.55), (.9, .4, 0), .32, .11, 'tail1'), ((0, .98, -.45), (0, 1, 0), .34, .12, 'tail1')): p, n = K.hit(o, d, .6); K.lock(p, V(.05 * d[0], .0, -1), n, L_, w_, bn, .10, .06, flat=.25, tint=K.T('case'))
for i in range(3): j = [K.b.bones[K.b.names[f'l{i}{c}R']][2] for c in 'bc']; K.ball(j[0], .060, 'knob', f'l{i}bR'); K.spike(j[1], (.3, .6, -.2), .14, .026, 'horn', f'l{i}cR')
K.coat('#2f2464', '#1c1540', '#c89a3a', 'shell', .12, relief=.5, rough=.42, legs=None, marks=[K.m_cracks('#7ff4ff', .20, .030, None, .6), K.m_head('#120c26', (.235, .055, .10), (.16, .13, .15))])
K.pose = dict(chest=[.02, .10, 0], head=[.16, .18, 0], tail0=[.02, 0, 0], tail1=[.08, 0, 0], l0aR=[-.3, 0, .2], l0aL=[-.1, 0, -.1], ecR=[0, .1, .15], ecL=[0, -.1, -.15])
K.save()
