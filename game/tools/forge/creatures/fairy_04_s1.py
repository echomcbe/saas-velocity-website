"""FAIRY 4, stage 1. WRENLET, the pom-pom that is always calling.
ONE IDEA: a ball of blue down on two toothpicks, and nearly all of it is open beak. It knows one note, and its whole tail is that note, still shut like a bud on a short stalk.
CLEAR MARK of the family: the petal of song (here the bud) and the jewel mask (here three bright feathers behind the eye). In Wrenelle three petals have opened, in Wrenaria the whole fan.
Power: a single hoop of sound leaves the beak, and three petals that somebody else once sang float about and wait to be answered.
SHAPE MOTIF: one ball. COLOUR: azure and cobalt down, pale violet belly."""
import os; os.environ['STAGE'] = '1'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from eyes import alive
from fairykit import borrow, stretch, pelt, gleam
G_ = globals(); F4 = 'fairy_04'; M_ = '# ================================================================ '
stretch(G_, F4, 'TAU = 2 * np.pi', "K = Singer('fairy_04')"); K = Singer('fairy_04_s1'); b = K.b; B = b.bone; stretch(G_, F4, "[K.pal(q_, c_p", M_ + 'the body', change=[("['#262c70', '#39439a', '#6f82d8'], glow=(.04, .10)", "['#ffb25e', '#5a62b8', '#8494e4'], glow=(.20, .10)")])
K.pal('bud', ['#4f8cf0', '#a98cf4', '#ff9ccc', '#fff0f8'], glow=(.30, .75)); K.pal('stalk', ['#2a3184', '#5a68c4'], glow=.06)
# ================================================================ the body: one ball, the head is simply its upper half
K.S, K.L, K.H = .42, .2, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (.84, .86, 1.); HC = K.hc = V(0, .372, .050); TC = V(0, .248, -.012); K.nb = V(0, .31, .02); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.09, -.05)); B('jaw', 'head', h(0, -.030, .100)); TB = V(0, .262, -.168); B('tail0', 'chest', TB); FU = unit(V(0, 1, -.42)); FN = unit(V(0, .42, 1)); B('tail1', 'tail0', TB + FU * .16)
b.ell('chest', TC, [.166, .152, .172], .07); b.ell('chest', TC + V(0, -.010, .050), [.136, .126, .118], .06)
LG = [[V(.060, .165, .004), V(.076, .118, .044), V(.070, .078, -.008), V(.078, .015, .018)]]; l = LG[0]; K.pair('l0a', 'chest', l[0]); K.pair('l0b', 'l0a', l[2]); K.pair('l0c', 'l0b', l[3])
b.cap('l0aR', l[0], l[1], .038, .020, .03); b.cap('l0aR', l[1], l[2], .0150, .0090, .012); b.cap('l0bR', l[2], l[3], .0085, .0080, .006); b.ell('l0bR', l[2], [.0110, .0110, .0110], .005)
for a, L in ((-28, .046), (4, .054), (34, .045), (182, .036)): d = V(np.sin(D(a)), 0, np.cos(D(a))); q = l[3] + V(0, -.003, 0); b.cap('l0cR', q, q + d * L, .0085, .0074, .005); K.hard2([q + d * (L - .002), q + d * (L + .008) + V(0, .001, 0), q + d * (L + .016) - V(0, .004, 0)], [.0056, .0038, .0007], 'claw', 'l0cR', n=7, seg=7)
K.claws = []; K.nos = []
# ================================================================ the head: a short wide beak, open; very large eyes
stretch(G_, F4, 'c_, e_ = K._c, K._e', 'hero_.eye_paint = song_eye', change=[('[(.010, .128), (.014, .192), (.006, .252), (-.012, .304)], r=(.166, .158, .160), width=.036, low=[(-.018, .128), (-.022, .182), (-.022, .232), (-.020, .270)]', '[(.000, .138), (.002, .180), (-.006, .212), (-.018, .234)], r=(.176, .164, .164), width=.050, low=[(-.026, .132), (-.032, .172), (-.032, .202), (-.030, .222)]'),
    ('EA, EL = (.112, .022, .082), (.84, .05, .54)', 'EA, EL = (.112, .020, .092), (.76, .05, .65)'), ('V(.056, .053, .017)', 'V(.080, .075, .022)'), ('.0350 * H, V(.0510, .0485, .0380)', '.0500 * H, V(.0745, .0705, .0535)'), ('size=.0460', 'size=.0670')])
hero_.eye_paint = song_eye; WR = V(.140, .285, .010); K.pair('wa', 'chest', WR); b.ell('waR', WR + V(.012, -.030, -.040), [.026, .052, .068], .03, rot(-20)); K.freeze()
stretch(G_, F4, 'SHEETS = []', M_ + 'the fan')
# ================================================================ the tail: a short stalk, and at its end the one note it knows, shut
TT_ = TB + FU * .210; rope(catmull([TB - FU * .02, TB + FU * .10 + V(.012, 0, 0), TT_], 9), np.linspace(.0085, .0060, 9), np.linspace(0, 1, 9), 'stalk', 'tail0', FN, 7); K.hard2([TT_ - FU * .010, TT_ + FU * .020, TT_ + FU * .062, TT_ + FU * .105, TT_ + FU * .150], [.0060, .0250, .0330, .0190, .0010], 'bud', 'tail1', mirror=False, n=18, seg=14)
for g, nm in ((.4, 'noteb'), (2.5, 'notea'), (4.6, 'notec')): e = V(np.cos(g), 0, 0) + FN * np.sin(g); quill(nm, [TT_ - FU * .006 + e * .010, TT_ + FU * .050 + e * .038, TT_ + FU * .105 + e * .026, TT_ + FU * .150 + e * .010], e, .030, 'tail1', cup=-.45, m=9, q=5)
sprite(TT_ + FU * .07, .115, 'tail1', 'light')
# ================================================================ down: long, loose and never flat
stretch(G_, F4, "KU, KV, KZ", M_ + 'the jewel mask', change=[('V(.150, .024, .000), V(.128, .010, -.090), V(.060, -.004, -.150)]', 'V(.150, .022, .020)]'), ('* (P[:, 1] - .42)', '* (P[:, 1] - .25)'), ('ty > .585 + w', 'ty > 1.90 + w'), ('(dh < .285)', '(dh < .185)'), ('P[:, 1] > .48', 'P[:, 1] > .27'), ('(j > 14)', '(j > 16)'), ('~((z == 3) & (j > 33))', '~((z == 3) & (j > 33)) & (P[:, 1] > .075)'), ('lerp(.017, .034, smooth(.02, .16, ht(P)))', 'lerp(.018, .052, smooth(.02, .18, ht(P)))'), ('.024, .046))', '.022, .060))'), ('lerp(.0052, .0102, smooth(.02, .16, ht(P)))', 'lerp(.0058, .0135, smooth(.02, .18, ht(P)))'), ('.0090, .0130))', '.0090, .0165))'), ('zz < -.13', 'zz < -.150'), ('lift=lambda P, N: np.where(z_(P) == 2, .10, .16)', 'lift=lambda P, N: np.where(z_(P) == 2, .26, .40)'), ('width=.20, sway=.08', 'width=.15, sway=.22'), ('(0, .10, -.30), (.24, .90, .36)', '(0, .05, -.30), (.26, .66, .36)')])
stretch(G_, F4, 'for row, (rr, As, L, w)', M_ + 'the cape', change=[('((1.26, np.linspace(-78, 118, 11), .048, .0130), (1.86, np.linspace(-58, 92, 8), .064, .0170))', '((1.30, (-32, 4, 40), .088, .0215),)'), ("'head', .10, True", "'head', .42, True"), ('((0, .060, .100), (.022, .040, .092), (.020, .085, .080), (.046, .010, .080))', '((0, .040, .090), (.018, .020, .076))')])
for k in range(4): a = k / 3.; d = unit(lerp(V(.50, .02, -.86), V(.46, -.70, -.50), a)); o = WR + V(.030, -.022, -.050) + V(0, -.012, .014) * k; NW = unit(V(.86, .40, .10)); quill(('quill', 'quillb')[k % 2], [o, o + d * .050 + NW * .010, o + d * lerp(.105, .080, a)], NW, .024, 'waR', cup=.25, m=6, q=3, mirror=True)      # wings that are good for nothing but waving
# ================================================================ the voice: one hoop, and three petals that wait for an answer
K.hard2([h(0, -.018, .150), h(0, -.021, .178), h(0, -.021, .198), h(0, -.016, .212)], [.0100, .0115, .0080, .0010], 'tongue', 'jaw', mirror=False, n=12, seg=8)
K.ball(h(0, -.022, .140), .034, 'tongue', 'head', mirror=False, sq=(1.25, .62, 1.0)); BD = unit(V(0, .06, 1)); BT = h(0, -.022, .245); B('note', 'head', BT + BD * .07); disc('wave', BT + BD * .074, unit(BD + CAM * .75), .066, [('note', np.ones(1))], k=3, seg=20); sprite(BT + BD * .045, .044, 'note', 'light')
for i, (p, L, nm) in enumerate(((V(-.150, .470, .300), .058, 'notea'), (V(-.270, .580, .120), .074, 'noteb'), (V(.300, .500, .050), .062, 'notec'))): d = unit(V(.4 - .5 * i, .7, .2)); n_ = unit(CAM + V(.2 * i, .1, 0)); B(f'orb{i}', 'root', p); quill(nm, [p - d * L * .5, p + n_ * L * .12, p + d * L * .5], n_, L * .27, f'orb{i}', cup=.35, m=7, q=5, twist=.3 - .3 * i)
stretch(G_, F4, 'def paint():', M_ + 'the pose')
# ================================================================ the pose: all of it is one call, up on its toes, wings away from the body
K.pose = dict(chest=[D(-12), D(2), D(-3)], head=[D(-2), D(-16), D(-8)], jaw=[D(20), 0, 0], waR=[0, D(-20), D(30)], waL=[0, D(16), D(-38)], tail0=[D(4), 0, D(-32)], l0aR=[D(12), 0, 0], l0aL=[D(12), 0, 0])
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='ripples', power='note', reach=.10)
K.save(tris=20000)
