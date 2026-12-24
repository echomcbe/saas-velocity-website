"""Throw-away grey form for the redesign of earth_12 (boxing kangaroo): one strong, compact animal. Delete after the lead's answer."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
H = .76; K = Rock('earth_12_grey'); b = K.b; B = b.bone
eyes_with(iris=(.02, -.04, .72), pupil=(.50, .56), edge=.075)
K.S, K.L, K.H = 1.3, .3, H; K.hc = V(0, 1.82, .30); hc = K.hc; h = K.h; N_ = [V(0, 1.44, .08), V(0, 1.62, .14)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .80, -.14]); B('spine', 'hips', [0, 1.00, -.06]); B('chest', 'spine', [0, 1.20, .0]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.10, -.14)); B('jaw', 'head', h(0, -.12, .02))
T = K.tail = [V(0, .72, -.34), V(0, .46, -.62), V(0, .24, -.90), V(0, .13, -1.20), V(0, .12, -1.52), V(0, .20, -1.80)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('hips', [0, .80, -.14], [.27, .28, .30], .10); b.cap('spine', [0, .90, -.08], [0, 1.14, .02], .250, .240, .12); b.ell('chest', [0, 1.26, .06], [.300, .250, .225], .12, rot(8)); b.chain(['neck', 'neck', 'head'], [V(0, 1.34, .05)] + N_ + [h(0, -.04, -.08)], [.215, .160, .135, .12], .10)
b.chain([f'tail{i}' for i in range(5)], T, [.235, .180, .140, .110, .085, .030], .09)
L_ = [V(.19, .84, -.12), V(.30, .56, .22), V(.27, .17, -.22), V(.28, .065, .14)]; A_ = [V(.27, 1.36, .05), V(.46, 1.07, .06), V(.27, 1.22, .38)]
for n, P, par in (('b', L_, 'hips'), ('f', A_, 'chest')): K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2])
b.cap('baR', L_[0], L_[1], .235, .135, .08); b.ell('baR', lerp(L_[0], L_[1], .3), [.19, .24, .25], .09); b.cap('bbR', L_[1], L_[2], .135, .082, .05); b.cap('bcR', L_[2], L_[3], .086, .078, .05); b.cap('bcR', L_[3], L_[3] + V(.01, -.012, .24), .076, .042, .035)
for dx, l in ((-.035, .30), (.045, .27)): b.cap('bcR', L_[3] + V(dx, -.01, .06), L_[3] + V(dx * 1.6, -.035, l), .050, .022, .02)
b.ell('chest', A_[0], [.155, .135, .135], .08); b.cap('faR', A_[0], A_[1], .128, .085, .05); b.cap('fbR', A_[1], A_[2], .090, .098, .04)
F_ = A_[2] + V(-.015, .045, .045); b.ell('fcR', F_, [.135, .125, .130], .035)      # one great round fist, held low under the chin
for k_ in range(4): b.ell('fcR', F_ + V(-.075 + .05 * k_, .055, .095), [.036, .046, .046], .022)
b.cap('fcR', F_ + V(-.105, -.02, .03), F_ + V(-.085, .04, .12), .040, .030, .02)
K._e('head', (0, .03, -.04), (.165, .160, .185), .06); K._e('head', (.085, -.05, .03), (.085, .095, .115), .06); K._c('head', (0, .02, .08), (0, -.045, .34), .122, .078, .05); K._e('head', (0, -.050, .35), (.086, .074, .072), .035); K._e('head', (.042, -.085, .31), (.054, .048, .075), .03); K._c('head', (.09, .085, -.02), (.045, .075, .17), .034, .022, .035)
K._e('jaw', (0, -.120, .06), (.095, .055, .140), .05); K._c('jaw', (0, -.125, .14), (0, -.118, .29), .062, .044, .03); K.nz = .42; K.nos = []; K.mouth(-.098, .06, .42, .0030, .12, -3.)
b.cut('head', h(.040, -.020, .420), V(.018, .012, .022) * H, .007 * H, rot(-10, 35, 30))
K.freeze(); ED = unit(V(.70, .08, .72)); p, n = K.hit(h(0, .030, .06), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.070, .058, .028) * H, .012 * H, R_); b.ell('head', h(*(EO - ED * .038)), V(.064, .054, .042) * H, .008 * H)
EYES['champ'] = [(-1.05, -.12), (-.62, .34), (-.02, .50), (.56, .44), (1.06, .14), (.80, -.30), (.30, -.56), (-.26, -.58), (-.76, -.40)]
K.look('champ', at=tuple(EO - ED * .002), look=tuple(ED), size=.078, top='#2a1408', low='#8a6a40', tilt=4, lid=.016, glow=.1, lash='#202020', pupil='#080808')
K.ear((.095, .120, -.08), (.205, .485, -.17), .080, face=(.2, -.1, 1), mid=.02)
K.freeze()
K.pal('claw', ['#606060', '#909090', '#c8c8c8'], rough=.7)
K.coat('#9a9a9a', '#8e8e8e', '#a8a8a8', tex='hide', size=.05, relief=.2, tone=.05, gap=.2, mouthc='#505050', rough=.85, nose='#4a4a4a')
K.pose = {}
K.save(res=.008, tris=30000)
