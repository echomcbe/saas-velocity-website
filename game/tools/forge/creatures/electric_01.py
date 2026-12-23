"""ELECTRIC 1. Gorilla: the thunder drummer. Storm-cloud silverback, forearms cased in bolts, a ring of nine thunder drums behind his back. Calm until the beat starts."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
K = Beast('electric_01'); GLOW = '#6a78d8'
K.pal('bolt', ['#ff9a1a', '#ffd21f', '#fff07a'], rim='#fffbd0', glow=(.25, .6)); K.pal('fur', ['#232a5c', '#34407f', '#8fa4e8'], rib='#4a5aa8'); K.pal('silver', ['#5b6a9c', '#aebbe0', '#f2f6ff']); K.pal('drum', ['#1c1f4a', '#2b3170', '#ffd21f', '#fff2a0', '#ffd21f'], glow=(.0, .35)); K.pal('ring', ['#ffc21a', '#fff07a', '#ffc21a'], glow=.45); K.pal('claw', ['#1a1c33', '#3a4066']); K.pal('tooth', ['#d8cfb8', '#fffdf2'])
K.upright(ht=1.75, W=1.45, chest=1.18, belly=1.0, hunch=.13, H=.80, legl=.72, legr=1.45, arml=1.36, armr=1.75, stance=1.25, foot='paw', paw=2.0, hand='hand', fist=2.1, neck=.02, armout=.42, armz=.16)
K.primate(brow=1.45, muz=1.0, cheek=1.0, crest=1.3, nose=1.25, bow=.055); K.look('fierce', at=(.078, .020, .205), look=(.34, -.02, .94), size=.056, top='#ff9a10', low='#fff27a', tilt=14, slit=.34, tall=.7, lid=.016); h = K.h; K.freeze()
# head: swept storm crest and side whiskers
for i, (z, L_) in enumerate(((.10, .22), (.0, .30), (-.10, .36), (-.20, .38))):
    for x in (0, .07, .13): p, n = K.hit(h(x, .05, z), V(x * 2.2, 1, -.1)); K.tuft(p, (x * 2.4, .55, -1.), n, L_ * (1 - x), .050, 'head', 'silver' if x == 0 else 'fur', .14, .24)
for y, L_ in ((.02, .20), (-.08, .26), (-.17, .24)): p, n = K.hit(h(.02, y, -.02), V(1, 0, -.2)); K.tuft(p, (.55, -.35, -.8), n, L_, .050, 'head', 'silver', .10, .14)
K.teeth('tooth', 4, .036, .013, True, 8, 50, 2, 1.7); K.teeth('tooth', 3, .040, .016, False, 14, 46, 2, 2.2)
# mantle: long shaggy locks over shoulders, back and arms
C = catmull([V(0, K.hy + .1, -.10), V(0, K.cy - .05, -.05), V(0, K.cy + .12, .06), K.hc], 40)
K.around(C, [.12, .28, .44, .60, .76], np.linspace(0, 1.9, 6), lambda t, a: .30 + .06 * np.cos(a), .085, lambda t: 'hips' if t < .15 else 'spine' if t < .4 else 'chest' if t < .72 else 'neck', lambda t, a: 'silver' if a < .75 and t < .7 else 'fur', lift=.12, tip=.12, sag=.15)
A = K.arm
for i, t in enumerate((.05, .30, .55, .80)):
    for a in (-1.0, 0., 1.0): o = lerp(A[0], A[1], t); p, n = K.hit(o, V(np.cos(a), .1, np.sin(a)), .4); K.tuft(p, (.25, -1, -.15), n, .26, .070, 'faR', 'fur', .10, .10)
# forearm bolts: layered bracers of lightning
for i, t in enumerate((.12, .36, .60)):
    for a in (-1.3, -.45, .45, 1.3): o = lerp(A[1], A[2], t); p, n = K.hit(o, V(np.cos(a), 0, np.sin(a)), .3); K.leaf(p - n * .01, V(np.cos(a) * .5, .55 + .1 * i, np.sin(a) * .5), n, .34 - .04 * i, .058, 'bolt', 'fbR', 'bolt', .10, thick=.010)
K.claw(.55)
# his ring: nine thunder drums on a hoop of lightning behind the back
c = V(0, K.cy + .30, -.42); K.ringof(c, .80, .020, 'ring', 'chest', axis=(0, .12, 1), wave=.03, waves=18)
for i in range(st(3, 6, 9)):
    a = np.radians(90 - 40 * i); q = c + V(np.cos(a), np.sin(a), 0) * .80; d = unit(V(np.cos(a), np.sin(a), .5))
    if q[0] > -.01: K.ball(q, .125, 'drum', 'chest', q[0] > .01, sq=(1, .62, 1), R=align(V(0, .05, 1)))
    if q[0] > -.01: K.leaf(q + V(np.cos(a), np.sin(a), 0) * .08, (np.cos(a), np.sin(a), -.1), (0, 0, 1), .30, .050, 'bolt', 'chest', 'bolt', .0, mirror=q[0] > .01, thick=.010)
K.coat('#39458f', '#262f6b', '#5c69a6', 'fur', .060, 1.5, tone=.34, gap=.6, legs='#171b3d', nose=None, under=lambda A, N: smooth(.2, .7, N[:, 2]) * smooth(.24, .16, A[:, 0]) * (A[:, 1] < K.cy + .12), marks=[
    K.m_head('#565f86', (0, -.05, .22), (.150, .17, .14)), K.m_line('#ffd21f', [(0, K.cy + .12, .4), (.09, K.cy + .03, .4), (.03, K.cy + .01, .4), (.10, K.cy - .14, .4)], .022, .6), K.m_line('#ffd21f', [(.05, .10, .25), (.13, .15, .14), (.17, .13, .02)], .014, .5, head=True), K.m_cracks('#7fd8ff', .16, .035, lambda A, N: smooth(K.hy * .9, K.hy * .3, A[:, 1]), .5)])
K.pose = dict(spine=[.10, 0, 0], chest=[.08, .10, 0], neck=[-.05, .08, 0], head=[-.10, .14, .05], faR=[-.40, 0, -.05], fbR=[-.75, 0, 0], faL=[-.10, 0, .15], fbL=[-.25, 0, 0], baR=[-.18, .1, 0], bbR=[.22, 0, 0], baL=[.10, -.1, 0], jaw=[.10, 0, 0])
K.save()
