"""The young ones of LUCIOLANTERN: LUCILET (AGE 1) and LUCIOLIN (AGE 2). The tools come out of light_02.py, so parent and child keep the same hand.
Clear marks of the family, each growing by one step:
  the light at the tail     a match in a closed bud / a cloudy glass that has just closed round a small star / the lantern with a whole night in it
  the question in the air   short / short, short, and the long one falls to crumbs / short, short, long
  the rings in the eye      one / two / three, and as many signs in the pupil
  the body                  a bean / a comma / a question mark
Bronze at first; the night blue comes from behind and from above, year by year."""
import os, sys, struct; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE_, os.path.join(HERE_, '..')]
AGE = int(os.environ['AGE']); os.environ['STAGE'] = str(AGE)
from plans import *
from PIL import ImageFilter
import kit
from scipy.ndimage import gaussian_filter1d
from fairykit import borrow, stretch
from eyes import alive
A_ = lambda a, b: a if AGE == 1 else b
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); G_ = globals(); P2 = 'light_02'
borrow(G_, P2, 'NIGHT', 'Lamp', 'cells'); borrow(G_, P2, 'eyepaint', change=dict(eyepaint=A_([("((-.185, 0), (-.070, 0), (.045, .135))", "((-.005, 0),)"), ("/ .150 * 2 * PI", "/ .330 * 2 * PI"), ("dx / .385, dy / .400", "dx / .450, dy / .455")], [("((-.185, 0), (-.070, 0), (.045, .135))", "((-.085, 0), (.070, 0))"), ("/ .150 * 2 * PI", "/ .215 * 2 * PI")])))
K = Lamp(f'light_02_s{AGE}'); b = K.b; B = b.bone
for n_ in 'plate platein rays rim hood hoodin case casein ant bead claw husk moon spark ask shank hair mask palp hole'.split(): K.pal(n_, ['#ffd45c'])
K.pal('claw', A_(['#a5763a', '#fff0c4'], ['#5a8a78', '#fff0c4']))
# ================================================================ skeleton
if AGE == 1:
    H = .90; hc = V(0, .600, .235); c = V(0, .405, -.060); CY = .42; pts = [V(0, .470, -.270), V(0, .560, -.400), V(0, .680, -.455), V(0, .790, -.440), V(0, .870, -.390)]; NB = 3; SB = [0, .36, .66, 1.]; RP = pch([0, .12, .36, .66, .90, 1.], [.118, .128, .098, .066, .044, .030])
    LEG = dict(l0=[(.110, .345, .110), (.232, .330, .190), (.215, .130, .262), (.248, .022, .350)], l1=[(.150, .320, -.040), (.318, .318, -.030), (.318, .125, -.020), (.372, .022, .030)], l2=[(.140, .330, -.170), (.276, .336, -.240), (.292, .125, -.292), (.336, .022, -.372)]); FAT, HN = 1.28, .55
else:
    H = .76; hc = V(0, 1.480, .255); c = V(0, 1.395, -.045); CY = 1.42; pts = [V(0, 1.455, -.130), V(0, 1.420, -.330), V(0, 1.265, -.500), V(0, 1.050, -.500), V(0, .900, -.375), V(0, .815, -.255)]; NB = 5; SB = [0, .21, .39, .66, .85, 1.]; RP = pch([0, .08, .30, .55, .78, .92, 1.], [.112, .142, .150, .118, .080, .056, .038])
    LEG = dict(l0=[(.066, 1.300, .085), (.205, 1.330, .200), (.190, 1.120, .360), (.130, 1.085, .505)], l1=[(.094, 1.280, -.040), (.300, 1.270, .040), (.345, 1.020, -.030), (.300, .855, -.110)], l2=[(.090, 1.255, -.150), (.260, 1.180, -.110), (.315, .900, -.235), (.265, .745, -.320)]); FAT, HN = .96, .8
LP = catmull(pts, 400); q_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(LP, axis=0), axis=1))]; PLEN = q_[-1]; LP = np.stack([np.interp(np.linspace(0, PLEN, 400), q_, LP[:, k]) for k in range(3)], 1); LT = unit3(np.gradient(LP, axis=0)); at = lambda s_: LP[int(np.clip(s_, 0, 1) * 399)]
GR = A_(.075, .225); GC = A_(at(1.) + LT[-1] * .052, V(0, .560, -.120)); MC, MR = GC, A_(.030, .070); WL = -.5 * GR
K.H, K.hc, K.S, K.L = H, hc, A_(.45, 1.40), A_(.2, .35); h = K.h; K.nk, K.nb, K.tail = [hc], c, [at(.3), at(1.)]
B('root', None, [0, 0, 0]); B('chest', 'root', c); B('head', 'chest', hc + V(0, -.05, -.17) * A_(1.05, 1.)); B('jaw', 'head', h(0, -.13, .12)); [B(f'tail{i}', f'tail{i - 1}' if i else 'chest', at(SB[i] + .01)) for i in range(NB)]; B('orb0', f'tail{NB - 1}', at(1.))
# ================================================================ body
e, cc = K._e, K._c; K.nz = .25
if AGE == 1:   # the bean
    BR, BRo = V(.236, .200, .285), rot(8); b.ell('chest', c, BR, .06, BRo); b.ell('chest', c + V(0, -.02, .12), [.180, .150, .150], .08); b.cap('tail0', c + V(0, .04, -.16), at(.16), .130, .105, .07); b.cap('chest', c + V(0, .06, .14), hc + V(0, -.03, -.06), .140, .140, .06)
else:
    b.ell('chest', c, [.128, .118, .176], .06, rot(8)); b.ell('chest', V(0, 1.335, -.165), [.118, .108, .118], .06); b.cap('tail0', V(0, 1.44, -.11), at(.10), .108, .102, .05); b.cap('chest', c + V(0, .02, .09), hc + V(0, -.01, -.06), .092, .092, .05)
for P in LEG.values(): b.ell('chest', V(*P[0]) + V(-.006, .006, 0), np.array([.040, .036, .044]) * A_(1.15, .92), .03)
# ---------------------------------------------------------------- head: eyes take more than half of it
e('head', (0, .030, -.030), (.235, .190, .210), .05); e('head', (0, -.020, .055), (.180, .130, .110), .06); e('head', (0, -.080, .066), A_((.104, .064, .062), (.094, .066, .064)), .06); cc('head', (0, -.105, .080), A_((0, -.176, .112), (0, -.200, .116)), .046, .010, .045); e('head', (.100, .100, .066), (.112, .056, .078), .085)
K.eyeball((.158, .004, .100), (.66, .03, .75), A_(3, 7), A_(.156, .142), 1.18, A_([(-1.02, -.20), (-.82, .34), (-.30, .74), (.32, .80), (.86, .60), (1.08, .20), (.94, -.34), (.46, -.74), (-.18, -.82), (-.74, -.62)], [(-1.04, -.24), (-.76, .28), (-.22, .62), (.36, .66), (.88, .52), (1.12, .20), (.94, -.30), (.44, -.66), (-.18, -.75), (-.74, -.58)]), sink=-.006, hollow=(1.28, 1.08, .66), lift=.40, rim=(.0092, .0130), paint=eyepaint)
K.freeze()
# ================================================================ legs
borrow(G_, P2, 'shell', 'bristles', 'rh')
for n_, P in LEG.items():
    P = [V(*q) for q in P]; [K.pair(n_ + c_, 'chest' if i == 0 else n_ + 'abc'[i - 1], P[i]) for i, c_ in enumerate('abc')]; pl = unit(np.cross(P[1] - P[0], P[2] - P[1])); up = unit(np.cross(pl, P[2] - P[0])); up = up if up[0] > 0 else -up; f = FAT; d0, d1, d2 = [unit(P[i + 1] - P[i]) for i in range(3)]
    q0, T0_ = shell([P[0] - d0 * .034, lerp(P[0], P[1], .5) + up * .010, P[1] - d0 * .004], ([0, .10, .38, .78, 1], np.array([.0125, .0175, .0215, .0145, .0105]) * f), 'shank', n_ + 'aR', up, (0, .40)); K.globe(P[1], .0128 * f, 'rim', n_ + 'bR', True, 8, 12)
    q1, T1_ = shell([P[1] + d1 * .004, lerp(P[1], P[2], .5) - up * .006, P[2] - d1 * .003], ([0, .12, .5, .86, 1], np.array([.0100, .0125, .0100, .0108, .0122]) * f), 'shank', n_ + 'bR', up, (.40, .74)); bristles(q0, T0_, .0175 * f, int(9 * HN), .024, n_ + 'aR', up, t0=.35); bristles(q1, T1_, .0104 * f, int(16 * HN), .028, n_ + 'bR', up); ln = np.linalg.norm(P[3] - P[2]); e0 = 0.
    for i, w_ in enumerate(A_((.40, .30, .30), (.36, .24, .20, .20))): a0, a1 = P[2] + d2 * ln * e0, P[2] + d2 * ln * (e0 + w_ - .015); shell([a0, a1], ([0, .25, .85, 1], np.array([.0062, .0086 - .0005 * i, .0104 - .0006 * i, .0076]) * f), 'shank', n_ + 'cR', up, (.76 + .24 * e0, .76 + .24 * (e0 + w_)), 10); e0 += w_
    sd = unit(np.cross(d2, up)); [K.hard2([P[3] - d2 * .004, P[3] + d2 * .015 + sd * g * .011, P[3] + d2 * .027 + sd * g * .010 - up * .008], np.array([.0040, .0032, .0004]) * f, 'claw', n_ + 'cR', n=8, seg=7) for g in (1, -1)]
# ================================================================ the face: the small dark shield, two fine palps
k_ = A_(.82, .94); mv = np.linspace(0, 1, 24); mw = pch([0, .10, .30, .58, .80, .94, 1], np.array([.004, .018, .034, .060, .040, .014, .0008]) * A_(1.06, 1.))(mv); mu = np.linspace(-1, 1, 13); MY = lerp(.024, A_(-.178, -.202), mv); G = np.zeros((13, 24, 3))
for j in range(24): G[:, j] = K.drop(K.base, np.array([h(x_ * mw[j], MY[j], .24) for x_ in mu]), V(0, 0, 1)); G[:, j, 2] = gaussian_filter1d(G[:, j, 2], 1.2, mode='nearest')
G[:, :, 2] = gaussian_filter1d(G[:, :, 2], 1.0, axis=1, mode='nearest'); G = G + V(0, 0, 1) * (.0085 * (1 - .75 * mu[:, None] ** 2) * smooth(1.02, .85, mv)[None, :] + .0025)[..., None]; K.grid(G, mv, mu, V(0, .1, 1), 'mask', 'head', False, 'mask', .0035); K.tube(np.vstack([G[0], G[-1][::-1][1:]]), .0026, 'rim', 'head', False, 6)
PA = catmull([h(.034, -.130 * k_ - .01, .100), h(.056, -.182 * k_, .146), h(.058, -.226 * k_, .176), h(.040, -.262 * k_, .166)], 18); K.tube(PA, [.0056, .0050, .0040, .0034, .0012], 'palp', 'jaw', True, 8); K.globe(PA[7], .0060, 'rim', 'jaw', True, 6, 9)
# ================================================================ the leaf on the head: a cap that is too big and has slipped / a leaf that still curls at the edge
borrow(G_, P2, 'hoodpt')
if AGE == 1:
    HC = catmull([V(0, .720, -.040), V(0, .815, .080), V(0, .858, .230), V(0, .838, .370), V(0, .796, .470), V(0, .800, .550)], 70); HWp = pch([0, .08, .28, .48, .64, .78, .89, .96, 1], [.020, .110, .190, .206, .176, .116, .056, .020, .0]); HDp = pch([0, .15, .40, .54, .66, .78, 1], [.04, .120, .160, .140, .080, .030, .0]); SLIP = rot(0, 0, 13) @ rot(0, -10, 0); SO = V(0, .80, .20); slip = lambda G: (G - SO) @ SLIP.T + SO + V(.030, .012, .010)
else:
    HC = catmull([V(0, 1.480, -.270), V(0, 1.630, -.090), V(0, 1.706, .110), V(0, 1.694, .290), V(0, 1.640, .440), V(0, 1.668, .575)], 70); HWp = pch([0, .08, .28, .48, .64, .78, .89, .96, 1], [.026, .130, .216, .226, .190, .126, .062, .024, .0]); HDp = pch([0, .15, .40, .54, .66, .78, 1], [.05, .160, .205, .176, .092, .034, .0]); slip = lambda G: G + V(0, .016, 0) * np.sin(G[..., 2:3] * 34 + G[..., :1] * 9) * np.clip(np.abs(G[..., :1]) / .2, 0, 1) ** 2
hv = np.linspace(0, 1, 38) ** .95; HU = np.linspace(-1, 1, 29); G = slip(hoodpt(HU[:, None], hv[None, :])); K.grid(G, hv, HU, V(0, 1, .1), 'hood', 'head', False, 'hoodin', .011)
E1 = np.vstack([hoodpt(np.linspace(0, 1, 10)[:-1], 0. * np.ones(9)), hoodpt(np.ones(70), 1 - np.linspace(1, 0, 70) ** 1.5)]); E1 = np.vstack([E1, (E1 * V(-1, 1, 1))[::-1][1:]]); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E1, axis=0), axis=1))]; E1 = slip(np.stack([gaussian_filter1d(np.interp(np.linspace(0, q[-1], 130), q, E1[:, k]), .8, mode='nearest') for k in range(3)], 1)); K.tube(E1, .0088, 'rim', 'head', False)
# ================================================================ antennae: one up, one that has not understood yet
def eyelet(AN, sg):
    GH = slip(hoodpt(np.linspace(-1, 1, 141)[:, None], np.linspace(.2, .95, 180)[None, :])); dh = np.linalg.norm(GH[None] - AN[2:40, None, None], axis=-1); ja, iu, iv = np.unravel_index(dh.argmin(), dh.shape); EP = GH[iu, iv]; en = unit(np.cross(GH[min(140, iu + 1), iv] - GH[max(0, iu - 1), iv], GH[iu, min(179, iv + 1)] - GH[iu, max(0, iv - 1)])); en = en if en[1] > 0 else -en; print('eyelet', EP.round(3), 'gap', dh.min().round(4)); e1 = unit(np.cross(en, V(0, 0, 1))); e2 = np.cross(en, e1); a = np.linspace(0, 2 * PI, 29); ci = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]
    [(K.tube(EP + en * o * .0125 + ci * .0250, .0054, 'rim', 'head', False, 8), K.sheet2(EP + en * o * .0128 + ci[None] * np.array([.0243, .014, .004])[:, None, None], .5, .5, en * o, 'hole', 'head', False)) for o in (1, -1)]
ANT = A_([([h(.060, .090, .130), V(.090, .860, .330), V(.150, .990, .350), V(.230, 1.090, .290), V(.300, 1.095, .200), V(.325, 1.045, .160)], 3), ([h(-.060, .090, .130), V(-.075, .840, .330), V(-.110, .945, .400), V(-.190, .985, .480), V(-.270, .915, .540), V(-.290, .815, .550)], 2)],
         [([h(.050, .100, .180), V(.062, 1.625, .400), V(.130, 1.760, .430), V(.270, 1.930, .340), V(.390, 2.030, .190), V(.500, 2.040, .080), V(.560, 1.970, .040)], 4), ([h(-.050, .100, .180), V(-.062, 1.625, .400), V(-.120, 1.760, .450), V(-.230, 1.900, .430), V(-.330, 1.955, .470), V(-.375, 1.850, .560), V(-.345, 1.730, .600)], 3)])
for P, nb in ANT:
    AN = catmull(P, 80); eyelet(AN, 1); K.tube(AN, np.array([.0150, .0115, .0088, .0066, .0050, .0040]) * A_(1., .95), 'ant', 'head', False, 9); [K.globe(AN[int(j)], .0100 + .0025 * i, 'bead', 'head', False, 7, 10) for i, j in enumerate(np.linspace(38, 68, nb))]
    q = AN[-1]; yq = np.linspace(-.014, .056, 15); K.tube(q + V(0, -1, 0) * yq[:, None], pch([-.014, -.004, .010, .026, .038, .048, .054, .056], [.0014, .0050, .0170, .0260, .0258, .0170, .0070, .0004])(yq) * A_(1.05, 1.), 'bead', 'head', False, 16)
# ================================================================ the bells of the body
borrow(G_, P2, 'lamp', 'NT', 'uT', 'TH', 'pet', 'bell', 'stroke')
for i in range(NB):
    s0, s1 = SB[i], SB[i + 1]; w = pet(.5 * (i % 2)); k_ = float(RP(s1)) / .16; endS = s1 + (.034 * k_ + .012) * (w ** .75) * A_(1.5, 1.) - .006; t = np.linspace(0, 1, 9); S = (s0 - .012 * (i > 0)) + (endS[:, None] - s0 + .012 * (i > 0)) * t[None, :]
    r = RP(np.clip(S, 0, 1)) * lerp(.90, 1.02, t)[None, :] + (.030 * k_ + .002) * (t[None, :] ** 3) + .018 * k_ * (t[None, :] ** 5) * w[:, None]; r = np.maximum(r, .0015); G = lamp(S, np.broadcast_to(TH[:, None], S.shape), r); C = lamp(S, np.broadcast_to(TH[:, None], S.shape), 0 * r); bn = f'tail{i}'
    K.sheet2(G, np.clip(S, 0, 1), np.abs(((TH[:, None] + PI) % (2 * PI)) - PI) / PI * np.ones_like(S), G - C, 'plate', bn); Gi = G - (G - C) / np.linalg.norm(G - C, axis=-1, keepdims=True) * .007; K.sheet2(Gi[:, 4:], np.clip(S, 0, 1)[:, 4:], .5, (C - G)[:, 4:], 'platein', bn); lip = lamp(endS, TH, r[:, -1] - .002); K.tube(lip, .0052 * (.5 + .5 * min(1, k_)), 'rim', bn, False, 6)
if AGE == 1:   # a bud that has never opened; between its petals a light no brighter than a match
    D = LT[-1]; e1 = X_; e2 = np.cross(D, X_); O = at(1.) - D * .004
    for i in range(6):
        a = 2 * PI * i / 6 + .3; o = e1 * np.cos(a) + e2 * np.sin(a); s_ = np.cross(D, o); tt = np.linspace(0, 1, 12); C_ = O + D * (tt * .150)[:, None] + o * (.052 * np.sin(PI * tt ** .8) ** .9 + .010 * (1 - tt))[:, None]; wd = .036 * np.sin(PI * np.clip(tt * .92 + .06, 0, 1)) ** .8; xs = np.linspace(-1, 1, 7); G = np.stack([C_ + s_ * (wd * x_)[:, None] - o * (.012 * x_ * x_ * np.sin(PI * tt))[:, None] for x_ in xs]); K.grid(G, tt, xs, o, 'husk', 'orb0', False, 'platein', .003); K.tube(np.vstack([G[0], G[-1][::-1][1:]]), .0026, 'rim', 'orb0', False, 5)
    K.globe(O + D * .078, .036, 'moon', 'orb0', n=14, m=20); FL = catmull([O + D * .108, O + D * .140 + V(.002, .004, 0), O + D * .172 + V(.002, .012, 0), O + D * .204 + V(-.005, .028, 0), O + D * .228 + V(.004, .050, .004)], 22); K.tube(FL, pch([0, .16, .36, .62, .86, 1], [.0090, .0170, .0205, .0130, .0045, .0004])(np.linspace(0, 1, 22)), 'rays', 'orb0', False, 14)
else:   # the glass has closed round a small star, but it is still cloudy
    ST = catmull([at(.96), at(1.), lerp(at(1.), GC + V(0, GR, 0), .5) + V(.012, 0, .010), GC + V(0, GR + .020, 0)], 24); K.tube(ST, [.030, .026, .020, .018, .022], 'husk', 'orb0', False, 10)
    bell(GC, 6, [(.014, GR + .040), (.052, GR + .016), (.104, GR * .920), (.146, GR * .800), (.176, GR * .680)], .5, 'husk', 'platein', 'orb0', tip=.062, rimr=.0042); bell(GC, 6, [(.010, GR + .018), (.036, GR + .006), (.070, GR * .950), (.098, GR * .890)], .5, 'husk', 'platein', 'orb0', up=-1., tip=.034, rimr=.0036)
    K.globe(MC, MR, 'moon', 'orb0', n=18, m=25)
    for i in range(14): y_ = 1 - 2 * (i + .5) / 14; a = 2.39996 * i; d = V(np.sqrt(1 - y_ * y_) * np.cos(a), y_, np.sqrt(1 - y_ * y_) * np.sin(a)); L_ = (.075, .042, .056)[i % 3]; K.tube([MC + d * MR * .86, MC + d * (MR + L_ * .4), MC + d * (MR + L_)], [.0120, .0046, .0005], 'rays', 'orb0', False, 6)
# ================================================================ the question, as far as it goes
ASK = A_([[(.190, .800, .640), (.160, .765, .700), (.120, .715, .735)]], [[(.170, 1.950, .800), (.135, 1.915, .870), (.095, 1.865, .925)], [(.050, 1.775, .980), (.012, 1.715, 1.005), (-.024, 1.650, 1.020)]])
for i, P in enumerate(ASK): B(f'veil{i + 1}', 'root', V(*P[1])); stroke(P, A_(.030, .031), f'veil{i + 1}', 20)
if AGE == 2:   # the long one has fallen to crumbs
    B('veil3', 'root', V(-.120, 1.420, 1.010)); LG = catmull([V(-.055, 1.560, 1.030), V(-.105, 1.440, 1.020), V(-.140, 1.310, .985), V(-.150, 1.190, .930)], 40)
    for j, r_, o in ((2, .0170, 0.), (12, .0125, .012), (21, .0098, -.016), (30, .0072, .010), (38, .0048, -.022)): K.globe(LG[j] + V(o, 0, 0), r_, 'ask', 'veil3', False, 9, 12, S=.5)
# ================================================================ wing cases and wings
for s_ in 'LR': g = -1 if s_ == 'L' else 1; w0 = A_(V(.050, .560, .090), V(.080, 1.480, -.130)); B('wa' + s_, 'chest', w0 * V(g, 1, 1)); B('wb' + s_, 'chest', (w0 + A_(V(.06, -.03, -.05), V(.008, -.050, -.035))) * V(g, 1, 1)); B('wc' + s_, 'chest', (w0 + A_(V(.05, -.05, -.10), V(.008, -.090, -.055))) * V(g, 1, 1))
borrow(G_, P2, 'sheet', 'veins', 'PRISM', 'wingpic', 'clearpart')
if AGE == 1:   # two halves of a bean shell, a little too short, so that he does not close behind
    t = np.linspace(0, 1, 26); Xs = np.linspace(-1, 1, 15); zz = lerp(.66, -1.06, t); fm = pch([0, .06, .25, .60, .85, 1], [.55, 1.05, 1.42, 1.36, .86, .16])(t); G = np.zeros((15, 26, 3))
    for i, x_ in enumerate(Xs):
        ph = .030 + (x_ + 1) * .5 * fm; cr = np.sqrt(np.clip(1 - np.clip(zz * .90, -1, 1) ** 2, .0, 1)); G[i] = c + (np.stack([np.sin(ph) * cr * BR[0], np.cos(ph) * cr * BR[1], zz * BR[2]], 1) * 1.075) @ BRo.T + V(0, .012, 0)
    K.grid(G, t, Xs, V(.4, 1, -.2), 'case', 'waR', True, 'casein', .008); K.tube(np.vstack([G[0], G[-1][::-1][1:]]), .0064, 'rim', 'waR', True, 6)
    crum = lambda G: G + V(0, .014, .006) * np.sin(G[..., 2:3] * 62 + G[..., :1] * 40)
    WINGS = [('wing2', 'wc') + sheet((.090, .500, -.200), (.62, .10, -.78), (-.20, .90, .10), .330, .095, pch([0, .05, .20, .46, .70, .87, .96, 1], [.14, .34, .78, 1., .80, .38, .12, .0]), 22, 11, bend=-.10, side=.10, camber=.30, wave=.16)]
else:
    G, t, Xs, n = sheet((.070, 1.480, -.125), (.56, .74, -.36), (-.30, .38, .87), .52, .092, pch([0, .06, .22, .50, .78, .93, 1], [.42, .70, .96, 1., .60, .24, .0]), 22, 11, bend=-.16, side=.18, camber=.62); K.grid(G, t, Xs, n, 'case', 'waR', True, 'casein', .009); K.tube(np.vstack([G[0], G[-1][::-1][1:]]), .0064, 'rim', 'waR', True, 6)
    crum = lambda G: G + (V(0, .026, .014) * np.sin(G[..., :1] * 26 + G[..., 1:2] * 17) + V(.006, .012, -.014) * np.sin(G[..., :1] * 47 - G[..., 2:3] * 31)) * np.clip((G[..., :1] - .10) / .25, 0, 1)
    WINGS = [('wing', 'wb') + sheet((.078, 1.430, -.160), (.86, .40, -.30), (-.16, .42, .90), .80, .190, pch([0, .05, .18, .42, .66, .85, .95, 1], [.14, .32, .72, 1., .88, .52, .22, .0]), 40, 17, bend=-.20, side=-.18, camber=.34, lead=.70, trail=1.15, wave=.10), ('wing2', 'wc') + sheet((.078, 1.390, -.180), (.92, -.06, -.40), (-.10, .50, .86), .50, .130, pch([0, .05, .20, .46, .70, .87, .96, 1], [.14, .34, .78, 1., .80, .38, .12, .0]), 30, 15, bend=-.18, side=.14, camber=.34, lead=.80, trail=1.10, wave=.12)]
WINGS = [(q[0], q[1], crum(q[2])) + tuple(q[3:]) for q in WINGS]
def cloudpic(S=512):
    """Breath on a cold window: milk at the foot and in swathes, and one place wiped clean where the star looks out."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); lo_, la = x * 2 * PI, y * PI; D = np.stack([np.sin(la) * np.sin(lo_), np.cos(la), np.sin(la) * np.cos(lo_)], -1).reshape(-1, 3); n1 = noise3(D * V(1, 1.7, 1), 2.4, 3).reshape(S, S); m = np.clip(.30 + .55 * smooth(.38, .62, n1) + .35 * smooth(1.5, 2.6, la), 0, 1); wp = smooth(1.15, .75, np.hypot(((lo_ - .75 + PI) % (2 * PI) - PI) / .52, (la - 1.62 - .10 * np.sin(lo_ * 5)) / .40)); m = m * (1 - .85 * wp); rm = np.exp(-((np.hypot(((lo_ - .75 + PI) % (2 * PI) - PI) / .52, (la - 1.62 - .10 * np.sin(lo_ * 5)) / .40) - 1.02) / .10) ** 2)
    C = mix(np.broadcast_to(X('#ffe6a0'), (S, S, 3)), X('#fffbe8'), np.clip(m + .3 * n1, 0, 1)); hi = smooth(.075, .035, np.abs(((lo_ - 1.55 + PI) % (2 * PI) - PI) + .16 * np.cos((la - 1.2) * 1.6))) * smooth(.85, 1.02, la) * smooth(1.50, 1.34, la); C = mix(C, X('#ffffff'), hi); return C, np.clip(.06 + .60 * m + .18 * rm + .6 * hi, 0, .92), C * (.16 + .34 * m * np.exp(-((la - 1.75) / .8) ** 2) + .12 * rm + .4 * hi)[..., None]
def clears(bi, one):
    out = [clearpart(nm, G_, (1 - x_) / 2, t_, n_, bn, wingpic, True, .5, one) for nm, bn, G_, t_, x_, n_ in WINGS]
    if AGE == 2: la, lo = np.linspace(.02, PI - .02, 22), np.linspace(0, 2 * PI, 37); D = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(37)), np.outer(np.sin(la), np.cos(lo))], 2); out = [clearpart('glass', GC + D * GR, la / PI, lo / (2 * PI), D, 'orb0', cloudpic, False, .25, one)] + out
    return out
B('perch', 'root', [0, 0, 0]); K.clears = clears; _wg = kit.write_glb; borrow(G_, P2, 'write_glb'); kit.write_glb = write_glb
# ================================================================ colour: bronze, and the night comes later
BZ = A_([('#0d2846', '#3c2412'), ('#164a64', '#7a4a1e'), ('#3d7f80', '#b8803a'), ('#12304e', '#5a3818'), ('#1d5a70', '#96642c'), ('#154560', '#5a3818'), ('#24707a', '#a87434'), ('#123c58', '#4a2e16'), ('#1d6474', '#8a5c28'), ('#2f8580', '#b88238'), ('#8fae62', '#d8a448'), ('#1a6470', '#3a4a48'), ('#3d8f84', '#b08a44')], [('#0d2846', '#22283c'), ('#164a64', '#4c4a46'), ('#3d7f80', '#92885a'), ('#12304e', '#34343c'), ('#1d5a70', '#6a6450'), ('#154560', '#2c3c4c'), ('#24707a', '#66745c'), ('#123c58', '#2a3a4c'), ('#1d6474', '#566a5e'), ('#2f8580', '#8a8a56'), ('#8fae62', '#c4a650')])
borrow(G_, P2, 'lit', 'leafmark'); borrow(G_, P2, 'BODY', change=dict(BODY=A_([('#0d2846', '#4a2c14'), ('#154560', '#7a4c20'), ('#24707a', '#a87032'), ('#7f9a62', '#cf9840')], [('#0d2846', '#1c2c42'), ('#154560', '#3e4c50'), ('#24707a', '#7a7850'), ('#7f9a62', '#c09848')])))
borrow(G_, P2, '_hard', change=dict(_hard=[("c_ = mix(X('#ffe88a'), X('#ffc232'), smooth(.0, .9, np.abs(t * 2 - 1))); e_ = c_ * .85", "c_ = mix(X('#ffdf7a'), X('#f08a24'), smooth(.0, .95, np.abs(t * 2 - 1))); e_ = c_ * .50"), ("- 1, 0, 7)", f"- 1, 0, {NB - 1})"), ("np.minimum(ix + 1, 8)", f"np.minimum(ix + 1, {NB})"), ("(ix > 0) & (ix < 7)", A_("(ix > 9)", f"(ix > 0) & (ix < {NB - 1})"))] + BZ + A_([("+ c_ * (.55 * smooth(.62, 1., t))", "+ c_ * (.42 * smooth(.70, 1., t))")], [])))
SK = A_([('#1a5670', '#8a5a28'), ('#0f3452', '#4a2c14'), ('#5a8f88', '#c89a50'), ("'#0c3044', '#16505f', '#237078', '#1d5c72', '#17486a', '#12395a'", "'#5a3818', '#8a5a26', '#b07a36', '#9a662c', '#7a4c20', '#4a2c14'"), ('#0d3a4c', '#5a3416'), ('#1f5c78', '#6a4420'), ('#2c7f80', '#a8763a')], [('#1a5670', '#4c5450'), ('#0f3452', '#26303e'), ('#5a8f88', '#a09460'), ("'#0c3044', '#16505f', '#237078', '#1d5c72', '#17486a', '#12395a'", "'#2a3a40', '#4a5a50', '#7a8258', '#5a6a60', '#34506a', '#1c3c5a'"), ('#0d3a4c', '#24384a'), ('#1f5c78', '#3a5a68'), ('#2c7f80', '#6a7a60')])
borrow(G_, P2, '_skin', change=dict(_skin=SK + [('1.765', f'{CY}'), ("smooth(.10, .17, P[:, 2]) * smooth(1.575, 1.62, P[:, 1])", A_("smooth(.06, .16, P[:, 2]) * smooth(.40, .46, P[:, 1])", "smooth(.09, .15, P[:, 2]) * smooth(1.275, 1.32, P[:, 1])"))]))
K._skin, K._hard = _skin, _hard; K.alive = .05; K.lift = 0.
# ================================================================ how he stands
if AGE == 1:   # the sneeze is just over: one foot still in the air, head on one side, the light has only now come back
    K.pose = dict(chest=[-.04, .05, .02], head=[-.02, .20, .16], l0aR=[-.42, .10, .30], l0bR=[.30, 0, 0], l0aL=[.05, .04, 0], tail0=[.05, .10, 0], tail1=[.04, .10, .05], tail2=[0, .08, .05], orb0=[0, 0, .08], waR=[.10, .05, -.10], waL=[.02, 0, .03], wcR=[.05, -.1, -.1])
else:   # he flies as one rides a bicycle for the first time
    K.pose = dict(root=[0, 0, 0], chest=[-.06, .06, .08], head=[.03, .24, -.10], tail0=[.05, .06, 0], tail2=[.0, .06, .04], orb0=[.10, 0, .12], l0aR=[-.16, .06, .10], l0aL=[.18, .04, 0], l1aL=[.16, .10, 0], l1aR=[-.10, .05, .08], l2aR=[.14, 0, 0], l2aL=[-.10, 0, 0], waR=[0, .10, .14], waL=[0, -.02, .10], wbL=[.08, .06, .16], wbR=[0, .04, .06])
from wonder import wonder
wonder(K, shed=['bead'], into='sparks', trace='ripples', power='moon', reach=A_(.14, .28))
from solid import solid; solid(K)   # the skin itself never dissolves
SAVE = dict(res=A_(.0058, .0056), tris=A_(26000, 28000), head_tex=1.8)
