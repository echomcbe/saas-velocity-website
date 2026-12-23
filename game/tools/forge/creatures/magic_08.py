"""MAGIC 8. TARSORCER, the Small Hours (tarsier + sorcerer). Size 0.7 m.
ONE IDEA: a shy handful of fur that lives inside its own spell: it clings to a bough of light, and the bough grows out on both sides into two great hands of light that do, larger and braver, what its own small hands do.
BODY: cocoa and plum fur in which moths of light have settled; the hat is no hat but a crest of dark living leaves of fur that hovers a finger's width over its head.
CANNOT BE: the hands have nobody behind them, the hat has nothing under it.
TARSIER: eyes a third of the face, thin ears like petals, very long fingers with round pads, folded hind legs, a long bare tail with a brush. FACE: all eyes, awake at three in the morning, not sure whether you clapped.
Its ring: spectacle rings, the two pale rims round the eyes. Colour: 60 cocoa and plum, 25 amber, 15 magenta; only the spell and the moths glow.
Power: the two hands of light, they gather every light its eyes have collected in the dark, What The Night Saw (and Pointed Finger, Blink)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#ffb52e'
K = Beast('magic_08'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.62, .44, .66); X_ = hexc; UP = V(0, 1, 0); O = .55   # O: height of the bough
K.H = H = .66; K.hc = HC = V(0, O + .775, .10); K.S, K.L = O + .5, .4; h = K.h; e, c = K._e, K._c; Q_ = lambda x, y, z=0.: V(x, O + y, z)
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', Q_(0, .24, -.06)), ('spine', 'hips', Q_(0, .36, -.05)), ('chest', 'spine', Q_(0, .48, -.01)), ('neck', 'chest', Q_(0, .56, .02)), ('head', 'neck', Q_(0, .62, .05)), ('jaw', 'head', Q_(0, .66, .20))): B(n, p, a)
K.nk = [Q_(0, .56, .02), HC]; K.nb = K.nk[0]
# ============================================================ body: a small pear, folded up like a spring
b.slab('hips', Q_(0, .20, -.05), Q_(0, .36, -.05), .172, .160, V(0, 0, 1), .92, .05); b.slab('chest', Q_(0, .36, -.05), Q_(0, .52, .0), .160, .130, V(0, 0, 1), .90, .06); b.cap('neck', Q_(0, .52, .0), Q_(0, .64, .05), .125, .130, .06); b.ell('spine', Q_(0, .27, .05), (.120, .120, .100), .06)
# head: wide, low, all eyes
e('head', (0, .040, -.06), (.330, .285, .300), .06); e('head', (0, .180, -.02), (.230, .150, .240), .08); e('head', (.225, -.110, .02), (.130, .110, .180), .08); e('head', (0, -.150, .230), (.088, .066, .100), .06); e('jaw', (0, -.185, .170), (.100, .050, .110), .05)
ER = .186; EL = unit(V(.26, .03, .965)); EC = V(.180, .022, .112); e('head', tuple(EC), (ER,) * 3, .03)
_cut = b.cut; b.cut = lambda *a, **k: None; K.mouth(-.186, .16, .40, .0040, .10, 0., bow=.02); b.cut = _cut
EYES['tarsier'] = [(-1.0, -.02), (-.88, .44), (-.52, .74), (.0, .80), (.52, .66), (.88, .30), (1.0, -.10), (.88, -.50), (.52, -.86), (.0, -.99), (-.52, -.86), (-.88, -.50)]
K.look('tarsier', at=tuple(EC + EL * ER), look=tuple(EL), size=.168, top='#5a2a10', low='#ffe08a', tilt=0, lid=0, iris=(-.04, -.02, .97), pupil='#170a22', lash='#2a1428')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = 7
eyefold(K, _d, _D, SH[:IO], .05, .019, .005, H, k=.010); eyefold(K, _d, _D, SH[:IO] * V(.97, 1), .13, .017, -.006, H, k=.040); eyefold(K, _d, _D, np.vstack([SH[IO - 1:], SH[:1]]), -.07, .013, .001, H, k=.014)
# arms: thin, fingers very long with round pads
TIPS = []
def hand(q, w, d, up, L, th):
    """w: wrist, d: where the fingers point, up: where the back of the hand looks. Long tarsier fingers in a fan."""
    d, up = unit(V(*d)), unit(V(*up)); sd = np.cross(up, d); pc = w + d * L * .20; b.slab(q, w, pc, .022, .030, up, .62, .02)
    for i, a in enumerate((-62, -26, -4, 18, 42)):
        l = L * (.62, .92, 1.06, .96, .78)[i]; f = unit(d * np.cos(D2R(a)) + sd * np.sin(D2R(a)) * th); m = pc + f * l * .48 + up * .012; t = pc + f * l; b.cap(q, pc + f * .012, m, .0125, .0105, .010); b.cap(q, m, t, .0105, .0085, .006); b.ell(q, t, (.0140,) * 3, .008); TIPS.append(t)
AJ = [Q_(.095, .50, .02), Q_(.205, .345, .07), Q_(.185, .455, .205)]
for n, p, a in (('aa', 'chest', AJ[0]), ('ab', 'aaR', AJ[1]), ('ac', 'abR', AJ[2])): K.pair(n, p, a)
b.cap('aaR', AJ[0], AJ[1], .052, .034, .05); b.cap('abR', AJ[1], AJ[2], .036, .022, .015); hand('acR', AJ[2], (.10, .86, .42), (0, .45, -.9), .150, 1.)
# hind legs: thighs like springs, knees high and wide, long feet that hold on to the bough
LJ = [Q_(.085, .235, -.05), Q_(.255, .300, .10), Q_(.165, .060, -.075), Q_(.155, .030, .06)]
for n, p, a in (('la', 'hips', LJ[0]), ('lb', 'laR', LJ[1]), ('lc', 'lbR', LJ[2])): K.pair(n, p, a)
b.cap('laR', LJ[0], lerp(LJ[0], LJ[1], .5), .100, .088, .05); b.cap('laR', lerp(LJ[0], LJ[1], .5), LJ[1], .088, .050, .03); b.cap('lbR', LJ[1], LJ[2], .048, .026, .018); b.cap('lcR', LJ[2], LJ[3], .026, .024, .012)
for i, a in enumerate((-34, -10, 12, 36, 74)):
    f = V(np.sin(D2R(a)), 0, np.cos(D2R(a))); l = (.10, .125, .12, .10, .075)[i]; m = LJ[3] + f * l * .55 + V(0, .012, 0); t = LJ[3] + f * l + V(0, -.018, 0); b.cap('lcR', LJ[3], m, .017, .013, .010); b.cap('lcR', m, t, .013, .010, .006); b.ell('lcR', t, (.0155,) * 3, .008); TIPS.append(t)
# tail: hangs, then curls up at the side
TL = [Q_(0, .20, -.17), Q_(0, .05, -.28), Q_(0, -.13, -.30), Q_(0, -.28, -.21), Q_(0, -.33, -.05), Q_(0, -.26, .09), Q_(0, -.14, .10)]; TV = catmull(TL, 25)   # in the middle plane (the body is mirrored); the pose swings it to the side
for i in range(6): B(f'tail{i}', f'tail{i - 1}' if i else 'hips', TV[i * 4])
for i in range(24): b.cap(f'tail{i // 4}', TV[i], TV[i + 1], lerp(.030, .013, (i / 24) ** .7), lerp(.030, .013, ((i + 1) / 24) ** .7), .02)
K.tail = TL
# ============================================================ the hat: a crooked cone that hovers
HT = [h(.0, .420, -.10), h(.03, .590, -.13), h(.10, .770, -.20), h(.22, .900, -.24), h(.36, .925, -.20)]; HV = catmull(HT, 25); HT_ = unit3(np.gradient(HV, axis=0)); HR = np.interp(np.linspace(0, 1, 25), [0, .18, .45, .75, 1], [.205, .150, .090, .042, .008]) * H * 1.02
K.freeze(); ARR = b.arrays(); B('orbhat', 'head', HT[0])
# ============================================================ fur that stands out of the skin
K.pal('fluff', ['#4a2c3c', '#7a5044', '#b98a62'], rough=.8); K.pal('cream', ['#8a6250', '#d8b088', '#f6e0ba'], rough=.8); K.pal('brush', ['#4a2c34', '#6d2f6b', '#b85a8a', '#e8a080'], glow=(0, .06), rough=.8)
FL = K.r
K.pal('soft', ['#7a5044', '#96664c', '#b88a62'], rough=.85); K.pal('bib', ['#b88e6e', '#c69c78', '#d2ac86'], rough=.85)
K.pal('back', ['#5c3c2c', '#6b4632', '#78503a'], rough=.85)
def lockrow(o, dirs, flow, L, w, pal, bone, lift=.14, reach=.9):
    for i, d in enumerate(dirs):
        try: p, n = K.hit(o, unit(d), reach)
        except Exception: continue
        g = FL.uniform(.8, 1.2); f = flow(p, n); K.leaf(p - n * .006, unit(f + n * lift + V(*FL.normal(0, .10, 3))), n, L * g, w * FL.uniform(.85, 1.15), pal, bone, 'leaf', .16, FL.uniform(-.1, .1), .35, thick=.004, m=7)
for r, (z, L) in enumerate(((-.02, .075), (-.10, .090), (-.18, .100))):   # cheeks: fine fur that runs back from the face
    A_ = np.linspace(40, 168, 15) + 4 * (r % 2); lockrow(h(.10, -.02, z), [V(np.sin(D2R(a)), np.cos(D2R(a)), -.05) for a in A_], lambda p, n: V(n[0] * .30, n[1] * .30 - .30, -.75), L, .0125, 'soft', 'head', .30)
for r, y in enumerate((.50, .42, .34, .26)): lockrow(Q_(0, y, -.02), [V(np.sin(D2R(a)), 0, np.cos(D2R(a))) for a in np.linspace(95, 176, 6) + 6 * (r % 2)], lambda p, n: V(0, -1, -.2), .062, .0100, 'back', 'chest' if y > .4 else 'spine', .12, .5)
for i in range(46): q = FL.uniform(.70, 1.) ; j = int(q * 24); t = TV[j]; f = unit(TV[min(j + 1, 24)] - TV[max(j - 1, 0)]); a = i * 2.4; e1 = unit(np.cross(f, V(0, 0, 1))); r_ = e1 * np.cos(a) + np.cross(f, e1) * np.sin(a); K.leaf(t, unit(f * 1.1 + r_ * .55), r_, .070 + .03 * q, .0090, 'brush', 'tail5' if j >= 20 else 'tail4', 'leaf', -.12, 0, .3, mirror=False, thick=.003, m=7)
# ears: thin as petals
K.pal('ear', ['#3a2030', '#7a4450', '#b87060', '#d89a70'], rim='#5a3440', rib='#e0a888', veins='#7a3450', glow=(.0, .10), rough=.8, rimw=.10)
K.leaf(h(.255, .150, -.10), (.72, .62, -.18), (-.25, .05, 1), .52 * H, .140 * H, 'ear', 'head', 'round', -.14, .06, .55, thick=.005, m=18)
K.leaf(h(.235, .155, -.075), (.40, .80, -.05), (-.2, 0, 1), .26 * H, .045 * H, 'cream', 'head', 'leaf', -.1, .0, .4, thick=.004, m=9); K.leaf(h(.265, .120, -.075), (.90, .30, -.05), (-.2, 0, 1), .22 * H, .040 * H, 'cream', 'head', 'leaf', -.1, .0, .4, thick=.004, m=9)
# leaves of the hat, from the brim up
K.pal('hat', ['#1e1230', '#35204c', '#5a2f66', '#8a3f7c'], rim='#c0589a', rib='#a8528e', glow=(0, .05), rough=.85); K.pal('brim', ['#24163a', '#4a2a5c', '#7a3a74', '#d87aa8'], rim='#ffb878', rib='#c86a9a', glow=(0, .16), rough=.85); K.pal('core', ['#140c22', '#24163a'], rough=.9)
K.hard2([HT[0] - V(0, .004, 0)] + HT[1:], [HR[0] * .96, HR[6], HR[12], HR[18], .006], 'core', 'orbhat', mirror=False, n=24, seg=14)
def hatrow(t, m, L, w, pal, out, ph):
    j = int(t * 24); T = HT_[j]; e1 = unit(np.cross(T, V(0, 0, 1))); e2 = np.cross(T, e1)
    for i in range(m): a = (i + ph) / m * TAU; r = e1 * np.cos(a) + e2 * np.sin(a); g = FL.uniform(.88, 1.14); K.leaf(HV[j] + r * HR[j] * .93, unit(r * out - T), r, L * g, w, pal, 'orbhat', 'leaf', .10, FL.uniform(-.12, .12), .30, mirror=False, thick=.003, m=7)
hatrow(.0, 17, .175, .036, 'brim', 2.6, 0); hatrow(.05, 16, .150, .036, 'brim', 1.7, .5)
for q, (t, m, L) in enumerate(((.16, 15, .115), (.27, 13, .110), (.38, 11, .105), (.50, 9, .095), (.62, 8, .085), (.74, 6, .075), (.86, 5, .062))): hatrow(t, m, L, .030 - .0022 * q, 'hat', .42, q * .5)
K.leaf(HV[23], HT_[24], V(0, 0, 1), .10, .016, 'brim', 'orbhat', 'leaf', .3, .2, .3, mirror=False, thick=.003, m=8)
# ============================================================ the spell: bough and hands of light
C = Cloth(K); AMB, MAG = X_('#ffb52e'), X_('#d84a9c'); B('bough', 'hips', Q_(0, -.02, .02))
for s_ in 'RL': B('orbhand' + s_, 'bough', V(.50 * (1 if s_ == 'R' else -1), O + .10, .02))
BR = [Q_(0, -.035, .035), Q_(.22, -.020, .045), Q_(.42, .060, .03), Q_(.55, .210, .0), Q_(.60, .360, -.02)]; BV = catmull([V(-p[0], p[1], p[2]) for p in BR[:0:-1]] + BR, 81); WR = BR[-1]
W_ = lambda P: (lambda t: [('bough', 1 - t), ('orbhandR', t * (P[..., 0] > 0)), ('orbhandL', t * (P[..., 0] <= 0))])(smooth(.36, .54, np.abs(P[..., 0])))
K.pal('bough', ['#ff9a3a', '#ffc65a', '#ffe9a8', '#ffc65a', '#ff9a3a'], glow=(.34, .34), rough=.7)
K.hard2(list(BV[8:73:6]), [.006, .012, .018, .022, .024, .024, .024, .022, .018, .012, .006], 'bough', 'bough', mirror=False, n=50, seg=10)
def p_stream(t, x): a = np.abs(2 * x - 1); s1, s2 = nz(t, x, 7, 6, 5), nz(t, x, 16, 3, 6, 3); al = smooth(1., .2, a) * (.22 + .65 * smooth(.45, .70, s1)) + .6 * gauss(a, .80 + .08 * np.sin(t * 25), .035); al = al * smooth(0, .06, t) * smooth(1., .94, t); cc = mix(R3(['#ff9a3a', '#ffd070', '#f27aa8', '#ffd070', '#ff9a3a'], t), X_('#fff2cc'), .6 * smooth(.6, .8, s1)); return cc, np.clip(al, 0, 1), cc * .35
def p_moth(t, x):
    u, v = np.abs(2 * x - 1), 1 - 2 * t; w1 = np.hypot((u - .46) / .46, (v - .26 - .25 * u) / .50); w2 = np.hypot((u - .34) / .32, (v + .42) / .42); m = np.maximum(smooth(1., .93, w1), smooth(1., .93, w2)); cc = R3(['#fffbe0', '#ffdc80', '#ffb040', '#f0789a'], np.minimum(w1, w2 + .1)); ey = gauss(np.hypot(u - .52, v - .36), .13, .035); ve = .4 * smooth(.85, 1., np.abs(((np.arctan2(v, u) * 5) % 1) - .5) * 2); cc = mix(cc, X_('#c04a80'), .75 * ey + .3 * ve); bd = smooth(1.1, .8, np.hypot(u / .075, (v - .0) / .62)); cc = mix(cc, X_('#fff4d0'), bd); return cc, np.clip(np.maximum(m * .96, bd), 0, 1), cc * .38
def p_halo(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); cc = R3(['#fff2c0', '#ffc050', '#e85a9a'], r); return cc, .20 * np.exp(-(r / .42) ** 2) * smooth(1., .8, r), cc * .8
C.atlas('light', 1024, 1024, dict(stream=(0, 0, .25, 1, p_stream), moth=(.25, 0, .5, .25, p_moth), halo=(.5, 0, .75, .25, p_halo)))
for i, (w, tw, ph) in enumerate(((.070, 4.5, 0.), (.052, -5.5, 1.9), (.040, 6.5, 3.6))): P, t, x = ribbon(BV, np.array([.4, .8, 1., 1., 1., .8, .4]) * w, V(0, .35, 1), m=81, nx=7, cup=.4, ruf=.10, waves=5, roll=[ph + np.sin(q * tw) for q in np.linspace(0, 1, 14)]); C.sheet('stream', P, t, x, W_(P))
# the great hand: the same gesture as the small one, drawn in light
HS = 3.05; PALM = WR + V(.020, .155, .015); FA = [(-62, .27, .034), (-25, .385, .034), (-5, .44, .036), (15, .405, .034), (38, .32, .030)]; NRM = unit(V(-.28, .05, 1)); XH = unit(np.cross(UP, NRM)); FT = []
def great(bb):
    bb.slab('x', WR - V(.005, .05, 0), PALM - UP * .05, .036, .074, NRM, .52, .03); bb.slab('x', PALM - UP * .06, PALM + UP * .045, .082, .092, NRM, .44, .03)
    for a, l, r in FA:
        f = -XH * np.sin(D2R(a)) * -1 + UP * np.cos(D2R(a)); f = unit(f); o = PALM + f * .060 + (UP * -.055 if a < -50 else 0); m = o + f * l * .50 + NRM * .030; t = o + f * l + NRM * .055 * (1 if a > -50 else .6); bb.cap('x', o, m, r * .92, r * .74, .022); bb.cap('x', m, t, r * .74, r * .56, .012); bb.ell('x', t, (r * .92,) * 3, .022); FT.append(t)
gv, gf, gF = solid(great, .012, 5200); HB = PALM + UP * .13; HZ = .43
def p_hand(t, x):  # seen flat, as the hand is looked at; how deep inside the hand we are is measured on the shape itself
    u, v = (2 * x - 1) * HZ, (1 - 2 * t) * HZ; P = HB + XH * u.reshape(-1, 1) + UP * v.reshape(-1, 1); dp = np.full(len(P), 9.)
    for z in np.linspace(-.05, .09, 9): dp = np.minimum(dp, gF(P + NRM * z))
    d = np.clip(-dp.reshape(u.shape), 0, .06); rim = smooth(.017, .003, d); n1 = nz(t, x, 7, 5, 8); lv = np.clip((v + HZ) / (2 * HZ), 0, 1); cc = R3(['#ff8a1e', '#ff9e2a', '#ee5a72', '#c23a8c', '#7a34a0'], lv * 1.05 + .15 * (n1 - .5)); tip = np.zeros(u.shape)
    for q in FT: tip = np.maximum(tip, np.exp(-((u - (q - HB) @ XH) ** 2 + (v - (q - HB) @ UP) ** 2) / .042 ** 2))
    th = np.zeros(u.shape)   # threads of light that run from the wrist into every finger
    for (a, l, r), q in zip(FA, FT):
        A0 = np.array([(WR - HB) @ XH, (WR - HB) @ UP]); C1 = np.array([(PALM - HB) @ XH, (PALM - HB) @ UP]); E1 = np.array([(q - HB) @ XH, (q - HB) @ UP]); cv = catmull(np.array([[*A0, 0], [*lerp(A0, C1, .8), 0], [*lerp(C1, E1, .3), 0], [*E1, 0]]), 60)[:, :2]; D, _ = cKDTree(cv).query(np.c_[u.ravel(), v.ravel()]); th = np.maximum(th, np.exp(-(D.reshape(u.shape) / .0055) ** 2))
    cc = mix(cc, X_('#ffcf72'), np.clip(.80 * rim + .75 * tip + .6 * th, 0, 1)); al = .10 + .20 * smooth(.4, .7, n1) + .40 * rim + .34 * tip + .34 * th; al = np.clip(al, 0, .97) * smooth(-HZ + .02, -HZ + .14, v); return cc, al, cc * (.10 + .26 * rim + .32 * tip + .20 * th)[..., None]
C.pic('hand', 768, 768, p_hand, double=False, rough=.6)
rel = gv - HB; C.mesh('hand', gv, gf, .5 - rel @ UP / HZ / 2, .5 + rel @ XH / HZ / 2, 'orbhandR', mirror=True)
P, t, x = disc(HB + NRM * -.12, NRM, .46); C.sheet('halo', P, t, x, 'orbhandR', mirror=True)
P, t, x = disc(HT[0] - UP * .012, UP, .26, u=(0, 0, 1)); C.sheet('halo', P, t, x, 'orbhat')
# moths: most have settled in the fur, three are in the air round the hands
def moth(p, n, up, s_, bone, fold=.5):
    n = unit(V(*n)); up = unit(V(*up) - n * (V(*up) @ n)); sx = np.cross(up, n); X = np.linspace(-1, 1, 5); g = np.array([[V(*p) + sx * q * s_ + up * w * s_ + n * (abs(q) * fold * s_ + .004) for q in X] for w in (1, 0, -1)]); C.sheet('moth', g, np.array([[0.], [.5], [1.]]), (X[None] + 1) / 2, bone)
MS = [((.10, .44, .0), (.9, .15, .8), .034, 'chest', .3), ((-.12, .30, .0), (-1, .1, .9), .040, 'spine', -.4), ((.20, .27, .02), (.7, .6, .6), .036, 'laR', .6), ((-.20, .27, .02), (-.5, .9, .5), .030, 'laL', -.3), ((-.06, .40, -.05), (-.7, .3, -1), .036, 'spine', .4), ((.06, .30, -.05), (.6, .2, -1), .040, 'spine', -.3)]
for (x, y, z), d, s_, bn, rl in MS: p, n = K.hit(Q_(x * .6, y, z), unit(V(*d)), .5); moth(p + n * .005, n, V(rl, 1, 0), s_, bn)
for x, y, z, d, s_, rl in ((.17, .24, -.05, (.5, .8, .3), .038, .5), (-.20, .16, -.10, (-.9, .5, .2), .034, -.5)): p, n = K.hit(h(x * .5, y * .5, z), unit(V(*d)), .8); moth(p + n * .005, n, V(rl, .8, -.4), s_, 'head')
for i, (p, n, s_) in enumerate(((Q_(.36, .92, .10), (-.3, .2, 1), .050), (Q_(-.40, 1.02, .02), (.5, .1, 1), .042), (Q_(-.30, .10, .22), (.2, .5, 1), .038))): B(f'orbm{i}', 'chest', p); moth(p, n, V(.5 - .5 * i, 1, 0), s_, f'orbm{i}', .75)
# ============================================================ pose: shy, a little to one side, one hand higher
K.pose = dict(tail1=[0, .75, 0], tail3=[0, .45, 0], chest=[.05, .06, .03], head=[.05, .16, -.11], aaR=[-.10, 0, .10], aaL=[.12, 0, .06], orbhandR=[-.05, 0, .05], orbhandL=[.10, 0, .10], orbhat=[0, 0, .05]); K.lift = .10
# ============================================================ paint
edge = edge_of_eye(K, _d, ECW, ERW); TT = cKDTree(np.array(TIPS)); MM = [np.array(q) for q in ()]
def m_eyes(A, N, q, P):  # dark well, then the pale rim of the spectacles
    r = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER; f = smooth(-.12, .02, q[:, 2]); return smooth(1.34, 1.24, r) * smooth(1.12, 1.22, r) * f * .85, '#d8a878', 0.
def m_well(A, N, q, P): r = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER; return smooth(1.17, 1.06, r) * smooth(-.12, .02, q[:, 2]), '#3a1c30', 0.
def m_lid(A, N, q, P): d, u = edge(A); w = lerp(.0035, .0080, smooth(-.5, 0, u)) * H; return smooth(1.15, .75, d / w) * lerp(.5, 1., smooth(-.5, 0, u)), '#1c0c1c', 0.
def m_mouth(A, N, q, P): ml = q[:, 1] + .186 + .9 * np.maximum(np.abs(q[:, 0]) - .02, 0) * .35; f = smooth(.20, .24, q[:, 2]); a = np.maximum(smooth(.0060, .0025, np.abs(ml)) * smooth(.085, .06, np.abs(q[:, 0])), smooth(.0050, .002, np.abs(q[:, 0])) * smooth(-.19, -.18, q[:, 1]) * smooth(-.13, -.14, q[:, 1])) * f; return a, '#3a1826', 0.
def m_nose(A, N, q, P): return smooth(1.15, .85, np.linalg.norm((np.c_[np.abs(q[:, 0]) * .8, q[:, 1:]] - NOS) / V(.036, .024, .05), axis=1)), '#a8506a', 0.
NOS = (K.hit(h(0, -.118, .1), V(0, 0, 1), .6)[0] - HC) / H
def m_tips(A, N, q, P): d, _ = TT.query(A); return smooth(.060, .012, d), X_('#d88a50'), .06
def m_pads(A, N, q, P): d, _ = TT.query(A); return smooth(.022, .014, d), X_('#ffc25a'), .42
def m_plum(A, N, q, P): return smooth(.20, .32, A[:, 0]) * (q[:, 1] < -.35) * .0 + smooth(O + .30, O + .04, P[:, 1]) * .55, '#6d2f6b', 0.
def m_muzz(A, N, q, P): return smooth(1.2, .7, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.17, .24)) / V(.12, .075, .12), axis=1)), '#f6dcb4', 0.
def m_crown(A, N, q, P): r = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER; return np.maximum(smooth(.06, .22, q[:, 1]), smooth(1.30, 1.40, r) * smooth(-.08, .06, q[:, 1])) * .92, '#5f3c3e', 0.
def m_limb(A, N, q, P): return smooth(.095, .125, A[:, 0]) * smooth(O + .56, O + .50, P[:, 1]) * .92, '#6b4632', 0.
def m_bib(A, N, q, P): return smooth(1.15, .55, np.linalg.norm((A - Q_(0, .42, .13)) / V(.095, .150, .10), axis=1)) * .85, '#c69c78', 0.
K.coat('#6b4632', '#7a4a48', '#e8c49a', 'fur', .022, 1.0, bellyw=.60, marks=[m_limb, m_plum, m_bib, m_crown, m_eyes, m_well, m_muzz, m_nose, m_mouth, m_tips, m_pads, m_lid], tone=.20, gap=.30, rough=.78)
iris_paint(['#fff6c4', '#ffd964', '#ffb52e', '#ee7a20', '#9a3040', '#3a1436'], pupil=.45, edge=.045, light=(-.32, .30), glint=.65, flecks=40, glow=.34); seated(K, ECW, ERW); stilljaw(K)
_my = K.my; del K.my
from wonder import wonder
wonder(K, power=tuple(PALM), reach=.4, colors=['#2b1a2e', '#d84a9c', '#ffe7b0'])
K.save(res=.0060, tris=56000, head_tex=1.7)
