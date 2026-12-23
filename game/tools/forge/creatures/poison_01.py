"""POISON 1. King cobra: the garden's crown. His hood is one enormous flower with lime veins and venom dew. Vain, patient, polite before he bites."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
K = Beast('poison_01'); GLOW = '#6a4aa8'
K.pal('petal', ['#3a0f5c', '#a01f9c', '#ff5fc0', '#ffd0ee'], rib='#b8ff3a', rim='#c8ff4a', glow=(.05, .15)); K.pal('petal2', ['#2a0a48', '#6a1a8c', '#d23fb0'], rib='#b8ff3a', glow=.05); K.pal('fang', ['#fff8e6', '#e8ffd0', '#b8ff3a'], glow=(0, .5)); K.pal('dew', ['#7dff1f', '#d8ff8a'], glow=.7); K.pal('plate', ['#e2ff7a', '#9fd62a', '#4f7a1a'], rim='#2a4a10'); K.pal('horn', ['#3a1a5c', '#8a4ad0', '#d8ff6a'], glow=(0, .3)); K.pal('tongue', ['#7a0f4a', '#ff4fa0'], glow=.2); K.pal('leaf', ['#1f4a1a', '#4f9a2a', '#b8f04a'], rib='#d8ff8a')
Y = .13; K.serpent([(0, .06, -4.6), (0, .09, -3.6), (0, Y, -2.6), (0, Y, -1.6), (0, .15, -.75), (0, .34, -.18), (0, .80, .06), (0, 1.30, .04), (0, 1.72, .02)], [.012, .055, .105, .150, .180, .185, .165, .140, .120], H=.72, head=(0, 1.84, .16), bones=20)
K.reptile(ml=.95, mw=1.12, flat=.95, brow=1.5); K.look('fierce', at=(.112, .020, .170), look=(.72, .10, .68), size=.095, top='#ff3fae', low='#ffe0a0', slit=.16, tall=.85, tilt=10); h = K.h; K.freeze()
c = V(0, 1.42, -.04)  # the flower hood: two rings of petals behind the head
for ring, (n_, L_, w_, z, pal, off) in enumerate(((9, .86, .215, -.10, 'petal2', .5), (8, .70, .205, -.05, 'petal', 0.))):
    for i in range(n_):
        a = np.radians(-150 + 300 * (i + off * 0) / (n_ - 1)); d = V(np.sin(a), np.cos(a) * 1.0, -.10 + .08 * ring)
        if d[0] > -.02: K.leaf(c + V(0, .10, z) + d * .05, d, (0, .05, 1), L_ * (1. - .16 * (np.cos(a) < -.3)), w_, pal, 's16', 'petal', .14, mirror=d[0] > .02, m=14, fold=.22)
for i in range(6): a = np.radians(12 + 27 * i); K.ball(c + V(np.sin(a) * .52, np.cos(a) * .52 + .10, .055), .022, 'dew', 's16')
for x, d in ((.032, 1),): K.hard2([h(x, -.070, .44), h(x, -.13, .455), h(x, -.19, .43)], np.array([.018, .013, .001]) * K.H, 'fang', 'head', n=12, seg=9)
K.horn([(.085, .080, .03), (.150, .190, -.12), (.170, .330, -.20)], (.030, .026, .002), 'horn'); K.blade([h(.03, .07, .32), h(.11, .105, .16), h(.17, .125, -.03)], [.012, .026, .002], (-.2, 1, .2), .6, 'head', 'horn')
K.hard2([h(0, -.092, .25), h(0, -.09, .50), h(0, -.10, .60)], np.array([.018, .014, .010]) * K.H, 'tongue', 'jaw', False, flat=.5); K.hard2([h(0, -.10, .59), h(.030, -.10, .68), h(.045, -.085, .74)], np.array([.010, .007, .001]) * K.H, 'tongue', 'jaw')
P = K.path
for i in range(15): t = .16 + i * .040; j = int(t * (len(P) - 1)); p, n = K.hit(P[j], (0, 1, 0), .4); K.leaf(p - n * .01, unit(P[j - 1] - P[j]) * 1. + n * .75, n, .20 + .10 * np.sin(np.pi * i / 14), .06, 'leaf', f's{min(19, j // 3)}', 'leaf', .2, mirror=False)
vent = lambda A, N: np.where(A[:, 1] > K.hc[1] - .10, smooth(.45, .7, -N[:, 1]), np.where(A[:, 1] > .45, smooth(.35, .6, N[:, 2]), smooth(.35, .6, -N[:, 1])))
K.coat('#3a1260', '#25093f', '#b8e83a', 'scales', .052, under=vent, mouthc='#8a1f6a', mouthglow=.25, flow=lambda p, n: np.where((p[:, 1] > .45)[:, None], V(0, -1, .05), V(0, .02, -1)), marks=[
    lambda A, N, q, P_: (smooth(.05, .0, np.abs(((np.where(A[:, 1] > .45, A[:, 1], -A[:, 2]) / .085) % 1) - .5) - .42 + .42 * 0) * vent(A, N) * 0 + vent(A, N) * smooth(.12, .02, (np.where(A[:, 1] > .45, A[:, 1], -A[:, 2]) / .085) % 1), '#5a7a14', 0.),
    K.m_stripes('#b8ff3a', 2.2, .16, (0, 0, 1), .15, lambda A, N: (A[:, 1] < .5) * smooth(.2, .5, N[:, 1] + .6) * (1 - vent(A, N)), .35), K.m_line('#b8ff3a', [(.05, .07, .36), (.14, .02, .20), (.17, -.02, -.06), (.13, -.02, -.24)], .016, .5, head=True)])
K.coil(2, 14, -6.0); K.pose.update(s15=[.0, .25, 0], s17=[.10, .2, 0], s18=[.05, .2, 0], head=[.12, .30, .05], jaw=[.34, 0, 0])
K.save()
