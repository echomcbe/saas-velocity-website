"""ELECTRIC 4, stage 1 (and the body plan of stage 2, electric_04_s2.py runs this file with STAGE 2).
ECHIGGLE, the smallest power station.
Power: a sneeze. Its nose tip glows, the six bristles fizz, and for a moment every lamp in the burrow is on.
ONE IDEA: a puggle just out of the pouch, bald and warm, whose first bristles do not know yet that they are going to fly. Five still stand in the skin, the sixth has let go today and hangs in the air above its own little pit of light.
CLEAR MARK of the family: a rod that floats over a glowing pit, and the lit tip of the beak. Here one rod, one stage later all of them and each one crooked, grown up a whole turning wheel.
ECHISPARK (stage 2): grumpy and prickly. Every rod leans its own way, and as soon as it wants to be quiet they spark.
Real animal behind it: the young echidna is born bald and blind, grows its first bristles in the pouch and is put out of it when they begin to prick. Its hind feet point backwards from the first day.
SHAPE MOTIF: one ball with a drop for a beak. COLOUR: plum and warm rose, copper, one cold point of aqua."""
import os; YOUNG = 2 if globals().get('EKI2') else 1; os.environ['STAGE'] = str(YOUNG)
import sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
from fairykit import borrow
from eyes import alive
G_ = globals(); GP = 'electric_04'; GLOW = '#c97a5a'; S2 = YOUNG == 2
borrow(G_, GP, '_ray', 'owner'); _ray = njit(fastmath=True)(_ray); owner = njit(parallel=True, fastmath=True)(owner)
K = Beast(f'electric_04_s{YOUNG}'); b = K.b; B = b.bone; rnd = np.random.default_rng(7); UP = V(0, 1, 0); K.shade = (.78, .62, .80); at2 = lambda a, c_: c_ if S2 else a
K.pal('rod', ['#ffffff'], rough=.45); K.pal('claw4', ['#5a2340', '#c8603a', '#ffbe6a', '#fff0d0'], glow=(.0, .12), rough=.45); K.pal('ruff', ['#3f1750', '#6a2766', '#b5567a'], rough=.7); K.pal('core', ['#f2fffd', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#d6fff8', '#48e6ea', '#1490d0'], glow=.95)
# ------------------------------------------------------------ bones and body: a ball on four stubs, one stage later a ball with shoulders
if S2: K.S, K.L, K.H = .48, .4, .53; K.hc = V(0, .470, .610); NK = V(0, .455, .390); S_, E_, W_ = V(.225, .41, .27), V(.385, .275, .20), V(.340, .115, .375); A_, N_, F_ = V(.205, .35, -.30), V(.370, .245, -.18), V(.345, .085, -.345)
else: K.S, K.L, K.H = .30, .3, .42; K.hc = V(0, .385, .300); NK = V(0, .325, .175); S_, E_, W_ = V(.150, .235, .165), V(.240, .155, .150), V(.225, .070, .245); A_, N_, F_ = V(.140, .205, -.185), V(.245, .145, -.105), V(.235, .058, -.205)
H = K.H; K.nk = [NK, K.hc]; K.nb = NK; q_ = K.S / .62; B('root', None, [0, 0, 0]); B('hips', 'root', [0, .52 * q_, -.46 * q_]); B('spine', 'hips', [0, .60 * q_, -.14 * q_]); B('chest', 'spine', [0, .58 * q_, .24 * q_]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.04, -.10)); B('jaw', 'head', K.hc + V(0, -.12, .12) * H); B('tail0', 'hips', [0, .50 * q_, -.72 * q_])
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('fc', 'fb', W_); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p))); i0 = len(b.p)
if S2: b.ell('spine', [0, .495, -.09], [.335, .315, .425], .10, rot(-3)); b.ell('chest', [0, .455, .225], [.250, .245, .245], .12); b.ell('hips', [0, .425, -.375], [.265, .250, .245], .10); b.ell('tail0', [0, .365, -.600], [.090, .075, .110], .08); b.cap('neck', [0, .46, .34], K.hc + V(0, -.02, -.06), .185, .135, .09)
else: b.ell('spine', [0, .300, -.055], [.232, .222, .270], .08); b.ell('chest', [0, .270, .130], [.178, .168, .160], .09); b.ell('hips', [0, .240, -.210], [.195, .180, .175], .09); b.ell('tail0', [0, .185, -.375], [.050, .042, .060], .06); b.cap('neck', [0, .30, .14], K.hc + V(0, -.02, -.05), .145, .125, .07)
mark('trunk', i0); i0 = len(b.p); w_ = at2(.60, .76)
b.ell('faR', S_ + V(.012, 0, 0), V(.170, .195, .175) * w_, .07); b.cap('faR', S_, E_, .130 * w_, .108 * w_, .05); b.cap('fbR', E_, W_, .104 * w_, .084 * w_, .04); b.ell('fcR', W_ + V(0, -.036, .036) * w_, V(.125, .075, .112) * w_, .035)
b.ell('baR', A_ + V(.020, 0, 0), V(.195, .215, .200) * w_, .08); b.cap('baR', A_, N_, .150 * w_, .110 * w_, .05); b.cap('bbR', N_, F_, .104 * w_, .076 * w_, .04); b.ell('bcR', F_ + V(.018, -.034, -.026) * w_, V(.110, .066, .115) * w_, .035); CL = []
def toes(bn, w, dirs):
    for x, z, dx, dz, l in dirs: a_, d = w + V(x, -.078, z) * w_, unit(V(dx, .02, dz)); a_[1] = max(a_[1], .026); q = a_ + d * .052 * w_; b.cap(bn, a_, q, .042 * w_, .034 * w_, .016); CL.append((bn, q, d, l * at2(.40, .66)))
toes('fcR', W_, ((-.070, .100, -.30, 1., .20), (-.020, .122, -.06, 1., .26), (.036, .118, .20, 1., .25), (.082, .088, .55, 1., .19))); toes('bcR', F_, ((.090, -.070, 1.0, -.55, .20), (.062, -.105, .65, -1., .15), (.010, -.120, .15, -1., .12))); mark('limb', i0)
# ------------------------------------------------------------ head
c, e = K._c, K._e; K.nz = at2(.75, 1.05); K.nos = []; h = K.h; i0 = len(b.p)
e('head', (0, .030, -.025), at2((.345, .325, .335), (.295, .275, .295)), .08); e('head', at2((.165, -.070, .090), (.145, -.070, .085)), at2((.175, .165, .190), (.155, .145, .175)), .08); e('head', (0, .035, .165), at2((.190, .150, .170), (.175, .135, .165)), .08)
BK = catmull([V(0, y, z) for y, z in at2(((-.030, .200), (-.060, .370), (-.120, .540), (-.205, .690)), ((-.015, .200), (-.050, .440), (-.130, .690), (-.255, .910), (-.375, 1.050)))], 21); br_ = lambda t: float(np.interp(t, [0, .3, .6, .85, 1.], at2([.165, .122, .092, .076, .064], [.150, .100, .070, .053, .042])))
for i in range(0, 20, 2): c('head', BK[i], BK[i + 2], br_(i / 20), br_((i + 2) / 20), .035)
for i in range(8, 20, 3): c('jaw', BK[i] - UP * br_(i / 20) * .60, BK[min(20, i + 3)] - UP * br_(min(20, i + 3) / 20) * .55 - V(0, 0, .02 * (i > 16)), .030, .024, .015)
if not S2: e('head', tuple(BK[-1] + V(0, .016, .004)), (.072, .060, .056), .020)  # the round nose tip, much too big for the rest
EY, ER, D0 = at2((V(.2150, .0400, .1950), .0980, unit(V(.66, .04, .75))), (V(.1750, .0500, .1650), .0790, unit(V(.66, .03, .75)))); LK = ER / .0585; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0); borrow(G_, GP, 'onball', 'lid')
if S2: c('head', (.040, .130, .260), (.150, .135, .225), .040, .044, .040); c('head', (.150, .135, .225), (.265, .150, .090), .044, .032, .045)  # a straight heavy ledge: nobody shall see that it is not really angry
b.cut('head', h(*(EY + D0 * ER * .95)), V(1.02, at2(.80, .66), .70) * ER * H, .024 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
if S2: lid([(-.0520, .0080), (-.034, .0140), (.000, .0185), (.032, .0240), (.0530, .0180)], .0180, 1.03, .012); lid([(-.0520, -.0060), (-.034, -.0290), (.000, -.0370), (.033, -.0290), (.0530, .0000)], .0140, 1.0, .014)
else: lid([(-.0530, .0010), (-.036, .0170), (-.002, .0230), (.032, .0170), (.0530, -.0010)], .0150, 1.03, .012); lid([(x, y + .017) for x, y in [(-.0500, .0010), (-.034, .0170), (-.002, .0230), (.030, .0170), (.0500, -.0010)]], .0170, 1.015, .016); lid([(-.0530, -.0100), (-.034, -.0310), (.000, -.0385), (.033, -.0310), (.0530, -.0080)], .0125, 1.0, .014)
K.my = lambda P: K.hc[1] + np.interp(K.hp(P)[:, 2], BK[:, 2], BK[:, 1] - np.array([br_(t) for t in np.linspace(0, 1, 21)]) * .38) * H; K.mz = at2((.52, .72), (.75, 1.10)); mark('face', i0); K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=ER * .9 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("RI, PU = 77., 40.", "RI, PU = 77., (38. if S2 else 46.)"), ("top=.22", "top=(.20 if S2 else .26)")]})
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.9: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for i, n in enumerate(('trunk', 'limb', 'face')): LAB[GR[n]] = i
# ------------------------------------------------------------ rods
CY_ = at2(.27, .45); ZA, ZB = at2((.10, -.18), (.19, -.30)); PIT, LIT, RODS = [], [], []
def back_pt(s, f): return K.hit(V(0, CY_, lerp(ZA, ZB, s)), unit(V(np.sin(f), np.cos(f), 0) * (1 - .30 * s) + V(0, 0, lerp(.45, -.85, s))))
def rod(p0, d, L_, r, bn, mirror, bend=V(0, 0, 0)): K.hard2([p0 + d * L_ * t + bend * L_ * t * t for t in (0, .10, .42, .76, 1.)], np.array([.36, 1., .92, .56, .03]) * r, 'rod', bn, mirror, n=12, seg=8)
if S2:  # every rod its own opinion. They hover, but at all heights, and three big ones over the shoulders try to rise
    for i in range(8):
        s = i / 7; bn = f'veil{i}'; p, _ = back_pt(s, 0.); B(bn, 'chest' if s < .28 else 'spine' if s < .7 else 'hips', p)
        for f0 in (0, 24, 47, 70, 92):
            if f0 == 92 and (i % 2 or i > 6): continue
            f = np.radians(f0 + (11 if i % 2 and f0 else 0) + rnd.uniform(-3, 3)); p, n = back_pt(s, f); PIT.append(p)
            for m in ((1, -1) if f0 else (1,)):
                M = V(m, 1, 1); T = unit(V(.1, .1, -1) - n * (V(.1, .1, -1) @ n)); w = rnd.normal(size=3); w = w - n * (w @ n); d = unit(n * .72 + T * .48 + w * .34); L_ = rnd.uniform(.135, .235) * (1.45 if rnd.random() < .22 else 1.); p0 = p + n * rnd.uniform(.022, .075); rod(p0 * M, d * M, L_, .0082 + .020 * L_, bn, False, V(0, -.06, -.04)); RODS.append((bn, p0 * M, (p0 + d * L_) * M, p * M))
    B('ring0', 'spine', V(0, .92, -.02))
    for p0, d, l in ((V(.02, .855, .06), V(.22, 1, .18), .33), (V(-.14, .885, -.10), V(-.55, 1, -.25), .36), (V(.13, .835, -.17), V(.70, .80, -.45), .29)): d = unit(d); rod(p0, d, l, .0165, 'ring0', False); RODS.append(('ring0', p0, p0 + d * l, p0))
else:
    for i, (s, f0, l, lean) in enumerate(((.22, 0, .150, .10), (.30, 38, .125, -.2), (.30, -40, .132, .25), (.66, 18, .140, .1), (.72, -30, .128, -.15), (.50, -4, .155, .0))):
        p, n = back_pt(s, np.radians(abs(f0))); M = V(-1 if f0 < 0 else 1, 1, 1); p, n = p * M, n * M; PIT.append(p); d = unit(n + V(lean, .10, -.42)); up = .070 if i == 5 else -.006; bn = 'veil0' if i == 5 else 'spine' if s < .6 else 'hips'
        if i == 5: B('veil0', 'spine', p)
        rod(p + n * up, d, l, .0098, bn, False, V(lean * .2, -.16, -.12) * (0 if i == 5 else 1)); RODS.append((bn, p + n * up, p + n * up + d * l, p))
for bn, q, d, l in CL: hind = bn[0] == 'b'; K.hard2([q - d * .016, q + d * l * .30 + UP * l * .08, q + d * l * .70 + UP * l * .01, q + d * l * .95 - UP * l * .16], np.array([.030, .032, .021, .0015]) * w_ * (.8 if hind else 1), 'claw4', bn, True, n=11, seg=8)
if S2:
    borrow(G_, GP, 'lock')
    for row, (z, l0) in enumerate(((-.10, .085), (-.18, .100), (-.27, .110))):
        for i in range(12): f = np.radians(6 + i * 14.3 + 7 * (row % 2)); p, n = K.hit(h(0, .0, z), V(np.sin(f), np.cos(f), .0)); lock(p, n, V(.35 * np.sin(f), .35 * np.cos(f) - .15, -1.), l0 * rnd.uniform(.8, 1.2), .017, 'ruff', 'head' if row < 1 else 'neck', True, .22)
# ------------------------------------------------------------ sparks
borrow(G_, GP, 'strike', 'lightning', 'rm', 'eul', 'Rig')
def arc(a, c_, amp, r_, seed, br, bn, tip=(1., .10)): q = strike(a, c_, (0, 0, 0), amp, r_, seed, br, 0, tip); lightning(q, bn, hw=4.5); LIT.append(np.vstack([w for w, _ in q]))
NT = h(*BK[-1])
if S2:
    T_ = [r for r in RODS if r[0] == 'ring0']; arc(T_[0][2], T_[1][2], .085, .0046, 11, 2, 'ring0', (.6, .6)); arc(T_[0][2], T_[2][2], .085, .0042, 12, 2, 'ring0', (.6, .6))
    for j, k in enumerate((3, 12, 21, 30, 38, 47)): r = RODS[k % (len(RODS) - 3)]; arc(r[3], r[1], .10, .0026, 20 + j, 1, r[0], (1., .7))
    tr = cKDTree(np.array([r[2] for r in RODS[:-3]]))
    for j, k in enumerate((5, 16, 27, 41)): k = k % (len(RODS) - 3); d, i = tr.query(RODS[k][2], k=2); arc(RODS[k][2], RODS[int(i[1])][2], .11, .0030, 40 + j, 1, RODS[k][0], (.7, .5))
    for j, d in enumerate((V(.10, -1, .35), V(-.5, -.8, .5))): arc(NT + V(0, -.018, .012), NT + V(0, -.018, .012) + unit(d) * (.12 if j == 0 else .08), .12, .0030, 60 + j, 1, 'head')
else:
    r = RODS[-1]; arc(r[3], r[1], .11, .0024, 11, 0, 'veil0', (1., .8))
    for j, d in enumerate((V(.35, .5, .9), V(-.55, .25, .9), V(.05, -.75, .8))): d = unit(d); arc(NT + V(0, .006, .002) + d * .034, NT + V(0, .006, .002) + d * .100, .13, .0022, 21 + j, 1, 'head')
    for j, k in enumerate((0, 3)): r = RODS[k]; d = unit(r[2] - r[1]); arc(r[2], r[2] + (d + V(.3 - .6 * j, .2, 0)) * .055, .13, .0018, 31 + j, 1, r[0])
# ------------------------------------------------------------ paint
SOCK, LTR = cKDTree(np.array(PIT)), cKDTree(np.vstack(LIT)); AQ = hexc('#38f0e6')
K.coat('#5c2a62', '#8a4a7a', '#e8b4a4', 'fur' if S2 else 'slick', .016, under=lambda A, N: smooth(.30 * q_ / .77, .14 * q_ / .77, A[:, 1]) * smooth(.30, .14, A[:, 0]) * .7, nose=None, mouthc='#2a0f2a', rough=.7); skin0 = K._skin
def skin(P, N):
    c0, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2, n3 = noise3(P, 6., 4) - .5, noise3(P, 24., 3) - .5, noise3(P, 13., 4) - .5; up = N[:, 1]; Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; ao = np.clip(field(BASE, A + Nm * .035) / .035, 0, 1)
    if S2:  # fur in plum, and out of it grows the amber back in islands
        tr = np.clip(.10 + .62 * smooth(.20, .56, A[:, 1] + .08 * n1) + .5 * n1, 0, 1); c_ = mix(c0, ramp(['#2a1038', '#4c1d58', '#7d2f6c', '#b8486a'], tr), .62); th = np.degrees(np.arctan2(A[:, 0], A[:, 1] - CY_)); k = smooth(96, 78, th + 46 * n1 + 14 * n2) * smooth(.36, .28, A[:, 2] + .10 * n1) * smooth(-.66, -.56, A[:, 2]) * (lb == 0)
        gc = ramp(['#4a1230', '#a8341c', '#f0761e', '#ffb43c'], np.clip(.40 + .60 * n3 + .30 * up, 0, 1)); vn = smooth(.05, .01, np.abs(n3)) * .5; gc = mix(gc, hexc('#ffd98a'), vn); c_ = mix(c_, gc, k); hm = hm * (1 - k) + k * .004 * n3; ro = ro * (1 - k) + .5 * k; em = hexc('#ff8a26') * (k * (.13 + .22 * vn))[:, None]; pk = k
    else:  # bald: thin warm skin that lies in soft folds, darker on the back, the blood shines through at the edges
        k = np.clip(.52 - .42 * up - .50 * (P[:, 1] - .30) + .55 * n1 + .08 * n2, 0, 1); c_ = ramp(['#4f2560', '#7d3f74', '#b56a82', '#e2a294', '#f8d2ba'], k); fo = np.abs(((A[:, 2] * 1.0 + .35 * np.abs(A[:, 1] - .30) + .040 * n1) / .034 % 1) - .5) * 2; fw = smooth(.30, .0, fo) * np.clip(.35 + 1.4 * n1 + .6 * smooth(.10, .22, A[:, 2]), 0, 1) * (lb != 2); c_ = c_ * (1 - .26 * fw)[:, None]; hm = -.0018 * fw + .0005 * n2; ro = np.full(len(P), .60); em = hexc('#ff7a6a') * (.035 * smooth(.9, .3, ao))[:, None]; pk = np.ones(len(P)) * (lb == 0)
    c_ = c_ * (.66 + .34 * ao)[:, None]; dn = smooth(.10, .03, A[:, 1]) * (lb == 1); c_ = mix(c_, hexc('#c8603a'), dn * .45)
    d = SOCK.query(P if not S2 else A, workers=-1)[0]; R0 = .0135 if S2 else .0125; pit = smooth(R0 * 1.25, R0 * .8, d) * (lb == 0); rg = np.exp(-((d - R0 * 1.6) / (R0 * .42)) ** 2) * (lb == 0); hal = np.exp(-(d / (R0 * 3.4)) ** 2) * (lb == 0); c_ = mix(c_, hexc('#8a3a22'), rg * .75); c_ = mix(c_, hexc('#ff9a5a'), hal * .35); c_ = mix(c_, mix(AQ, hexc('#eafffb'), smooth(R0 * .9, R0 * .2, d)), pit); hm = hm + .0022 * rg - .003 * pit; em = em * (1 - pit)[:, None] + AQ * (pit * .85 + hal * .12)[:, None]
    # face
    z = (lb == 2) * smooth(-.38, -.18, q[:, 2]); bz = q[:, 2]; E1 = BK[-1][2]; fc = ramp(at2(['#5a2a66', '#8a4a7c', '#c27a88', '#f0bca8'], ['#3a1546', '#6a2a68', '#9a4478', '#d06a78']), np.clip(.50 - .9 * q[:, 1] * (bz < .4) + .10 * up + .55 * n1, 0, 1)); g = smooth(E1 * .42, E1 * 1.02, bz + .06 * n1); fc = mix(fc, ramp(at2(['#8a4a7c', '#d0688a', '#ff8f9c', '#ffb49a', '#ffe0b0'], ['#6a2a5e', '#b8402c', '#f4801e', '#ffc048', '#fff0b8']), g), smooth(E1 * .34, E1 * .60, bz)); sd = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; fc = mix(fc, hexc('#2d0f38'), np.exp(-(np.clip(sd, 0, None) / .040) ** 2) * at2(.55, .70)); fc = fc * (1 - .55 * np.exp(-np.clip(sd, 0, None) / .011))[:, None]
    fr = np.abs(((bz * 1. + .10 * n1) / .062 % 1) - .5) * 2; fl = smooth(.26, .0, fr) * smooth(E1 * .40, E1 * .52, bz) * smooth(E1 * .92, E1 * .80, bz) * smooth(-.4, .4, up); fc = fc * (1 - .16 * fl)[:, None]; nst = smooth(.016, .010, np.linalg.norm((np.c_[X, q[:, 1:]] - (BK[-1] + V(.024, .022, at2(.052, .036)))) / V(1, 1, 2.4), axis=1)); fc = fc * (1 - .85 * nst)[:, None]; yy = q[:, 1] - (K.my(P) - K.hc[1]) / H; li = np.exp(-(yy / .0060) ** 2) * smooth(K.mz[0] - .02, K.mz[0] + .06, bz); fc = fc * (1 - .55 * li)[:, None]; tip = smooth(E1 * .72, E1 * 1.03, bz)
    c_ = mix(c_, fc * (.74 + .26 * ao)[:, None], z); em = em * (1 - z)[:, None] + hexc(at2('#ff7a6a', '#ffb04a')) * (z * tip * at2(.42, .62) * (1 - nst))[:, None]; hm = hm * (1 - z) + z * (.0006 * n2 - .0010 * fl - .003 * li); ro = ro * (1 - z) + z * (.62 - .12 * tip)
    d = LTR.query(P, workers=-1)[0]; gl = np.exp(-(d / at2(.055, .11)) ** 1.4); c_ = mix(c_, hexc('#9ff5f0'), gl * .20); em = em + AQ * (gl * .09)[:, None]; return c_, hm, np.clip(ro, .3, .98), em
K._skin = skin; _pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['rod']:
        n1 = noise3(P, 9., 4) - .5; c_ = ramp(at2(['#8a3a22', '#c8642c', '#f0a050', '#ffd890', '#fff6dc'], ['#5a1c18', '#a8401c', '#e07626', '#ffb43e', '#fffbe8']), np.clip(t * 1.02 + .14 * n1, 0, 1)); cw = np.cos(t * at2(20., 30.) * 2 * np.pi); gr = .55 * smooth(.45, .95, cw) * smooth(.04, .12, t) * smooth(.88, .70, t); c_ = c_ * (1 - .5 * gr)[:, None]; rt = smooth(.12, .02, t); c_ = mix(c_, hexc('#b8fff4'), rt * .8); return c_, -.0008 * gr, np.full(len(P), .5), hexc('#ff7a22') * (.08 + .22 * smooth(.35, 1., t))[:, None] + hexc('#fff0c4') * (.65 * smooth(.80, 1., t))[:, None] + AQ * (rt * .55)[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
# ------------------------------------------------------------ pose
G = Rig()
if S2:
    for n, v in dict(hips=[.03, .06, 0], spine=[.02, .05, .03], chest=[.06, .06, -.02], neck=[.02, .10, 0], head=[-.02, .14, -.07], jaw=[0, 0, 0], tail0=[.1, .1, 0]).items(): G.set(n, v)
else:
    for n, v in dict(hips=[-.10, .05, .02], spine=[-.05, .05, .0], chest=[-.10, .06, .02], neck=[-.06, .10, 0], head=[-.10, .14, .15], jaw=[.04, 0, 0], tail0=[.1, .1, 0]).items(): G.set(n, v)
def foot(a, c_, rest, par, tgt, pole, rp, tip, yaw): m = V(1 if c_ == 'R' else -1, 1, 1); G.ik(a + 'a', a + 'b', c_, rest, par, V(*tgt) * m, V(*pole) * m, rp); G.turn(a + 'b' + c_, G.fr(G.end - G.mid, V(*tip) * m) @ G.fr((rest[2] - rest[1]) * m, V(*tip) * m).T); G.turn(a + 'c' + c_, rot(0, yaw * m[0]))
F0, B0 = W_ + V(0, .004, 0), F_ + V(0, .004, 0); foot('f', 'R', (S_, E_, W_), 'chest', F0 + V(.0, 0, at2(.015, .05)), (1, .2, -.4), (1, .1, -.3), (0, .1, 1), 4); foot('f', 'L', (S_, E_, W_), 'chest', F0 + V(0, at2(.075, .0), at2(.045, -.04)), (1, .2, -.4), (1, .1, -.3), (0, .1, 1), 8); foot('b', 'R', (A_, N_, F_), 'hips', B0 + V(0, 0, -.02), (1, .2, .4), (1, .1, .4), (0, .1, -1), 0); foot('b', 'L', (A_, N_, F_), 'hips', B0 + V(.01, 0, .04), (1, .2, .4), (1, .1, .4), (0, .1, -1), 0)
K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
if S2: K.pose['ring0'] = [.05, .3, -.08]
from wonder import wonder
wonder(K, colors=['#4a1c56', '#f0761e', '#38f0e6'], ends=[('halo', -.10, 1.)], into='sparks', trace='sparks', heart=(0, CY_, 0), power=tuple(map(float, NT)), reach=at2(.16, .24))
K.save(res=at2(.0042, .0062), tris=at2(38000, 50000))
