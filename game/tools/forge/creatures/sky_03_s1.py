"""SKY 3, stage 1. CRANOTE, a handful of warm fluff on two stalks, and the first line of a letter.
One idea: among all its down one single feather is folded paper, much too long, straight as a ruler, and the chick stands to attention beside it because it wants to be just as straight.
Clear mark of the family: the kite fold (now one), the ink stroke behind the eye, the bill like a pen, a warm lamp behind the breast that will light the paper one day.
Power: the paper feather; a breath of wind comes off its tip and in it flies the very first small crane, folded a little crooked.
Child: a ball with a face, knees like knots, feet that do not trust the ground."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#8cc6f2'
G_ = globals(); Plume = Bird; X_ = V(1, 0, 0); WHITE = '#ffffff'; borrow(G_, 'sky_03', 'INKPX', 'writing', 'WR', 'ink', 'inked', 'SKY', 'Letter')
K = Letter('sky_03_s1'); b, B, pal, AIR = start(K, ('#ffffff', '#f3f8ff', '#cfe2ff', '#b0c8fa'), .22); rg = np.random.default_rng(4)
pal('fz', ['#a0603e', '#dca064', '#f8d29a', '#ffeac4'], rough=.9, fluff=.10); pal('fz_b', ['#7c4232', '#bb764a', '#e4a668', '#f6cc94'], rough=.9, fluff=.08); pal('fz_u', ['#cc9e80', '#f4dabb', '#fff5e2'], rough=.9, fluff=.10); pal('fz_f', ['#cf9264', '#f6d2a2', '#fff3da'], rough=.9, fluff=.10)
pal('beak', ['#ffb9a4', '#c98ab8', '#5a62c4', '#2b3288', '#1d2166'], horn=.7, rough=.6); pal('claw', ['#2b3288', '#12143f'], rough=.5); pal('mini', [WHITE, '#f3f1fd', '#cfe0ff'], glow=.20, rough=.6)
pal('inkf', ['#1d2166', '#2b3288', '#5a74d8'], rough=.7); pal('sky', [WHITE], rough=.62); K.pals['sky'].update(art='sky', r0=.04)
# ---- body
K.H = H = 1.62; K.hc = hc = V(0, 1.150, .060); K.S, K.L = .5, .3; h = K.h; N0 = V(0, .90, .02); K.nk = [N0, hc]; K.nb = N0; K.tail = [V(0, .74, -.24), V(0, .76, -.38)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .69, -.04]); B('spine', 'hips', [0, .74, 0]); B('chest', 'spine', [0, .82, .01]); B('neck', 'chest', [0, .92, .03]); B('head', 'neck', [0, 1.03, .04]); B('jaw', 'head', h(0, -.035, .08)); B('tail0', 'hips', [0, .74, -.22])
b.ell('hips', [0, .715, -.045], [.200, .168, .215], .08); b.ell('spine', [0, .765, .000], [.212, .190, .222], .08); b.ell('chest', [0, .865, .025], [.172, .150, .172], .09); b.ell('neck', [0, .955, .035], [.140, .110, .140], .08)
e, cc = K._e, K._c; K.nz = .45
e('head', (0, .008, -.018), (.132, .124, .138), .05); e('head', (.048, -.034, .036), (.084, .074, .090), .05); cc('head', (0, -.004, .098), (0, -.012, .156), .050, .028, .035); e('jaw', (0, -.034, .100), (.034, .020, .050), .025)
K.eyeball((.100, .004, .084), (.76, .02, .64), 4, .0620, 1.38, [(-1.02, -.14), (-.80, .34), (-.32, .62), (.24, .66), (.76, .46), (1.05, .04), (.86, -.46), (.38, -.79), (-.20, -.83), (-.74, -.58)], sink=.0, hollow=(1.52, 1.42, .74), lift=.40, rim=(.0046, .0080), deep=1., paint=iris(['#fff0b0', '#ffc24a', '#ff8a5a', '#c86aa8', '#5a62d0', '#23267e'], rim='#141650', dark='#0b0c2c', pupil=.50, top=.44, window=.62))
# ---- stalks, with knees like knots
SH = V(.165, .880, .010); [B('wa' + s_, 'chest', SH * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))]
b.cap('waR', SH - X_ * .03, SH + V(.075, -.120, -.010), .062, .046, .05)
LEG = [V(.085, .640, -.010), V(.096, .520, .055), V(.092, .300, -.020), V(.104, .040, .020)]
claws = legs(K, LEG, [.070, .036, .0215, .0180], ((-34, .108, .0135), (3, .128, .0145), (38, .108, .0135), (180, .058, .0120)), foot=.0250, thigh=([.085, .640, -.005], [.082, .080, .086], .05)); b.ell('bcR', LEG[2] + V(0, .004, .004), [.036, .042, .038], .016)
K.freeze(); claws(.8)
# ---- bill: a short pen
K.loft([(.026, .118), (.024, .170), (.012, .230), (-.010, .290), (-.026, .322)], [(-.014, .118), (-.016, .170), (-.020, .230), (-.027, .290), (-.030, .321)], [.036, .029, .020, .010, .0015], 'beak', 'head', n=26, ridge=.30, seg=18); K.loft([(-.012, .110), (-.016, .170), (-.021, .230), (-.030, .300)], [(-.036, .110), (-.037, .170), (-.035, .230), (-.0325, .301)], [.032, .026, .017, .0015], 'beak', 'jaw', n=20, seg=16, ridge=-.26)
# ---- the one feather that is paper: a long kite, one crease, straight as a ruler
WR0 = SH + V(.050, .010, -.030); WD = unit(V(.16, 1, -.10)); WN = unit(V(.40, .05, .92)); WC = WR0.copy(); PL = .640
K.kite(WR0 - WD * .03, WD, WN, PL, .080, 'sky', 'waR', cam=.022, wide=.60, root=.30, tipb=-.2); [K.kite(WR0 + V(.022 * sg, -.01, .012), WD + V(.42 * sg, 0, 0), WN, .150, .034, 'sky', 'waR', cam=.012, wide=.55, root=.4, mirror=False) for sg in (-1, 1)]
EB = SH + V(.080, -.135, -.012)
for i, a in enumerate((-24, 6, 36)): d = unit(V(.30 + .3 * np.sin(rad(a)), -1, -.35 + .5 * np.sin(rad(a)))); K.quill(EB + d * .01, d, (1, .2, .3), (.100, .120, .100)[i], .024, 'fz_b', 'waR', 'petal', bend=-.05, camber=.30, m=8, nx=5)
for i, a in enumerate((-30, 0, 30)): d = unit(V(np.sin(rad(a)), .30, -np.cos(rad(a)))); K.quill(V(0, .755, -.235), d, (0, 1, .4), (.090, .115, .090)[i], .027, 'fz_b', 'tail0', 'petal', bend=.10, camber=.30, mirror=False, m=8, nx=5)
SK = catmull([K.hit(h(0, y, z), X_, .5)[0] for y, z in ((-.040, .022), (-.058, .008), (-.078, -.010), (-.100, -.034))], 60); ST = cKDTree(SK)
for i in range(9): p = SK[int(6 + i * 5.6)]; q, n = K.hit(p - X_ * .10, X_, .4); K.hug(q, SK[min(59, int(12 + i * 5.6))] - p, n, .046, .0135 * (1 - .05 * i), 'inkf', 'head', 'lance', .010, .006, .10, m=6, nx=3)
K.lay()
# ---- a breath of wind off its tip, and the first crane in it, a little crooked
borrow(G_, 'sky_03', 'crane'); TP = WR0 + WD * (PL - .05); P_ = catmull([TP + V(-.02, -.20, .05), TP + V(.03, .0, .05), TP + V(.02, .13, .0), TP + V(-.12, .20, -.05), TP + V(-.30, .15, -.04), TP + V(-.42, .04, .03), TP + V(-.40, -.09, .10), TP + V(-.28, -.12, .13)], 80)
BE = AIR.bone('veil1', 'waR', TP); AIR.band(P_, V(.15, .35, 1), [.012, .036, .052, .060, .060, .052, .036, .010], BE, e0=.06, e1=.42, arc=.30, streaks=2.4, ends=(.14, .20), nx=9, m=64)
o1, o2 = P_[46] + V(0, .055, .03), P_[70] + V(-.02, .02, .05); crane(o1, P_[52] - P_[40] + V(0, .10, 0), V(.25, 1, .5), .105, BE); crane(o2, P_[74] - P_[64], V(-.5, 1, .4), .066, BE)
# ---- fluff
eb = K.ball; EC, EO = eb['c'], eb['c'] + eb['d'] * eb['R']; hd = lambda P: P[:, 1] > .985
el = lambda P: (np.hypot(((P - EO) @ eb['u'] / eb['z'] - .02) / 1.10, ((P - EO) @ eb['v'] / eb['z'] + .02) / np.where((P - EO) @ eb['v'] > 0, .98, .92)) - 1.) * eb['z']; bk = lambda P: np.linalg.norm(P - h(0, -.004, .160), axis=1) - .040 * H; near = lambda P: np.maximum(0, np.minimum(el(P), bk(P)))
def keep(P, N): return (el(P) > .012) & (bk(P) > .008) & (P[:, 1] > .575) & (np.linalg.norm(P - WR0, axis=1) > .035) & ~((P[:, 1] < .66) & (N[:, 1] < -.80))
def flow(P, N): return np.where(hd(P)[:, None], unit3(P - h(0, .0, .17)) + V(0, -.12, -.60), V(0, -1., -.35) + N * V(.4, 0, .2))
down(K, keep, lambda P, N: np.where(hd(P), lerp(.024, .060, smooth(.01, .16, near(P))), .082), lambda P, N: np.where(hd(P), lerp(.0125, .0230, smooth(.01, .14, near(P))), .0275), lambda P, N: np.where(hd(P) & (near(P) < .06), 'fz_f', np.where(P[:, 1] < .66, 'fz_u', np.where((N[:, 2] > .55) & (P[:, 1] < .95), 'fz_u', np.where((N[:, 2] < -.2) | (N[:, 1] > .62), 'fz_b', 'fz')))),
     lambda P, N: np.where((P[:, 0] > .175) & (P[:, 1] > .72) & (P[:, 1] < .95), 'waR', np.where(P[:, 1] > .99, 'head', np.where(P[:, 1] > .92, 'neck', np.where(P[:, 1] > .80, 'chest', np.where(P[:, 1] > .72, 'spine', np.where((P[:, 0] > .045) & (P[:, 1] < .66), 'baR', 'hips')))))), (0, .52, -.40), (.40, 1.46, .36), flow=flow, lift=lambda P, N: np.where(near(P) < .05, .12, .36), width=.40)
# ---- skin: a lamp behind the breast, ink on the stalks
def lamp(A, N, q, P): d = np.linalg.norm((A - V(0, .845, .20)) / V(1.1, 1, 1), axis=1); return smooth(.17, .03, d) * .9, '#ffb070', .55
def shanks(A, N, q, P): y = A[:, 1]; return smooth(.585, .52, y), ramp(['#141650', '#232a86', '#4a68d0', '#b48ac0', '#e8a47c'], np.clip(y / .52, 0, 1)), 0.
def stroke(A, N, q, P): d, j = ST.query(np.c_[np.abs(P[:, 0]), P[:, 1:]]); return smooth(1.2, .8, d / (.022 * np.sin(PI * np.clip(j / 59. * .9 + .08, 0, 1)) + .004)), '#2b3288', 0.
K.coat('#c98a58', '#e8b47c', '#f6dcb8', 'slick', .05, marks=[lamp, shanks, stroke, K.m_lid('#141650', .0015, .0036, .6)], tone=.10, gap=.2)
K.shade = (.80, .74, .92); K.lift = .0; K.pose = dict(spine=[-.05, 0, .0], neck=[-.05, .05, .02], head=[-.03, .14, .07], waR=[0, 0, .02], waL=[0, 0, -.06], baL=[-.06, 0, .05], bbL=[.05, 0, 0]); K.alive = .05
from wonder import wonder
wonder(K, ends=[AIR.fade], into='mist', trace='mist', colors=['#2c62b0', '#c2d8fb', '#ffffff'], power=(0, .86, .20), reach=.30)
from solid import solid
solid(K)
K.save(tris=16000)
