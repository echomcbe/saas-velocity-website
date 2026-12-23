"""FIRE L1. ASHENARA, the Bird That Begins Again.
ONE IDEA: one bird at every age at once. White fire at the heart, golden prime in the great wings, young red behind it, chick's ash at the last feathers, and out of the ash it begins again.
Impossible body: its feathers are the hours of a fire; the breast stands open and the white heart shines out; seven comets, its seven earlier lives, follow on long threads, each one cooler than the last.
Animal family: phoenix: slender neck, crown of plumes, four vast wings.
FACE: calm, narrow, ancient and kind; magenta eyes with a ring of gold.
ITS RING: the circle of rebirth: wings, train and comets close to one great ring round the heart. MOTIF: the flame feather. Big: wings. Medium: train. Small: breast.
COLOUR: white-gold, orange, magenta, ash lilac.
DIFFERS from the class: the only one with four wings and in free flight; light ordered by age from white to ash; vast and weightless.
Power: the white heart in the breast, White Heart / Begin Again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ffd890'
K = Beast('fire_L1'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.60, .46, .62); K.lift = .30
H = K.H = .70; K.S, K.L = 1.9, .4; HC = K.hc = V(0, 2.690, .440); h = K.h; e, c = K._e, K._c; BC = V(0, 1.900, .0); R0 = rot(-52); FW, UP = R0 @ V(0, 0, 1), R0 @ V(0, 1, 0)
B('root', None, [0, 0, 0]); B('hips', 'root', BC - FW * .16); B('spine', 'hips', BC); B('chest', 'spine', BC + FW * .14)
b.ell('spine', BC, [.150, .150, .300], .08, R0); b.ell('chest', BC + FW * .15 - UP * .035, [.155, .150, .190], .08, R0); b.cap('hips', BC - FW * .16, BC - FW * .46, .105, .030, .10)
NP = [BC + FW * .22, V(0, 2.18, .205), V(0, 2.36, .150), V(0, 2.52, .175), V(0, 2.625, .290), V(0, 2.645, .375)]; NL = K.spine(['neck', 'neck1', 'neck2', 'neck3'], 'chest', NP, [.135, .100, .078, .070, .072, .086], .05); B('head', 'neck3', HC + V(0, -.01, -.06)); B('jaw', 'head', HC + V(0, -.04, .02)); K.nline = NL; K.bline = catmull([BC + FW * .25, BC, BC - FW * .42], 40); K.nk = [NP[0], HC]; K.nb = NP[0]; K.tail = [BC - FW * .4, BC - FW * .6]
e('head', (0, .015, -.02), (.140, .145, .195), .06); e('head', (0, .055, .085), (.095, .080, .125), .05); e('head', (.075, -.04, .04), (.065, .080, .110), .05); c('head', (.040, .092, .180), (.150, .100, .030), .018, .022, .03)
K.pal('nost', ['#5a1e2a', '#3a1020'], rough=.8); K.pal('beak', ['#ffe6b0', '#f2a040', '#a83a3a', '#5a1e3a'], rough=.5); K.beak([(.070, .140), (.066, .240), (.030, .340), (-.040, .410), (-.110, .425)], r=(.140, .140, .190), width=.058, low=[(-.035, .120), (-.050, .230), (-.075, .330)], lowr=.78)
EYES['orb'] = [(np.cos(a), np.sin(a) * .92) for a in np.radians(np.arange(180, -180, -40))]; K.look('orb', at=(.104, .038, .110), look=(.76, .02, .64), size=.058, top='#8a2a14', low='#ffc25a', pupil='#1e0616', lash='#4a1230', slit=.44, tall=.50, iris=(.0, .0, .86), tilt=0, lid=0, glow=1.); K.dec[-1]['paint']['edge'] = .07
K.freeze(); F = FireA(K); F.eyes(glow=.9, calm=0., fibre=1.4, glint=.5, edge=.07); RG = np.random.default_rng(21); HEART = BC + FW * .16 - UP * .19
# ================= the ages: every flame feather takes its colour from its place in the life of the bird
AGES = [['#c8701c', '#f8a82c', '#ffc64a', '#ff8a34', '#e0506a', '#b8a0a8'], ['#ffe48a', '#ff9a2a', '#f8503a', '#dc2a78', '#a0608e', '#aa9cac'], ['#ff9a2a', '#f0403a', '#dc2a78', '#9a4a8a', '#9688a0', '#b4aab8'], ['#f0403a', '#d42a78', '#8e4a88', '#8a7a98', '#a89eb0', '#c4bcc8'], ['#d42a78', '#86548a', '#8c84a0', '#aca4b6', '#c6bec8', '#d8d2d8']]
def agepaint(k):
    def f(p, t, x, P, N): br = .5 + .5 * np.sin((t - .32 * x) * 120); n = noise3(P, 9., 3) - .5; c = ramp(AGES[k], np.clip(t + .12 * x * t + .10 * n, 0, 1)); rib = np.exp(-(x / .09) ** 2) * smooth(1, .5, t); ed = smooth(.78, .97, x + .10 * n) * smooth(.12, .4, t); c = c * (1 - .13 * br * smooth(1, .6, t))[:, None]; c = mix(c, X_('#fff6d8'), rib * .75); c = mix(c, X_(['#fff6d8', '#ffe08a', '#ff9a4a', '#ff7a5a', '#ff8a6a'][k]), ed * .7 * smooth(.95, .6, t)); return c, .001 * rib - .0006 * br, np.full(len(t), .8), c * (lerp((.20, .22, .20, .14, .06)[k], (.30, .24, .14, .08, .02)[k], t) + .25 * rib + .20 * ed)[:, None]
    return f
for k in range(5): F.fn(f'age{k}', agepaint(k))
def goldp(p, t, x, P, N):      # neck, breast and back: old gold with a dark root, every feather throws its shadow on the next
    n = noise3(P, 14., 3) - .5; br = .5 + .5 * np.sin((t - .3 * x) * 70); c = ramp(['#4a1a12', '#a8501a', '#e89428', '#ffc652', '#ffe08a'], np.clip(t * 1.02 + .14 * n, 0, 1)); c = c * (1 - .16 * br * smooth(1, .5, t))[:, None]; rib = np.exp(-(x / .10) ** 2) * smooth(1, .5, t); c = mix(c, X_('#ffe8a8'), rib * .5); return c, .001 * rib, np.full(len(t), .8), c * (.04 + .22 * smooth(.6, 1., t))[:, None]
F.fn('gold', goldp); F.fn('goldm', lambda p, t, x, P, N: goldp(p, .30 + .25 * noise3(P, 9., 2), .5 + 0 * x, P, N)); F.fn('plu', strand(['#6a2814', '#c8741e', '#ffc652'], lines=3)); F.fn('plr', strand(['#4a1420', '#a8301e', '#f07a2a'], lines=3))
EYE = h(.112, .040, .105)
def hk(P, N): q = K.hp(P); return (q[:, 1] > -.22) & (np.linalg.norm((P - EYE) / (V(.085, .070, .085) * H), axis=1) > 1) & ~((q[:, 0] < .050) & (q[:, 2] > .140) & (q[:, 1] > -.10)) 
def ff(P): return np.clip((.20 - K.hp(P)[:, 2]) / .34, 0, 1)
pelt(K, h(0, -.24, -.26), h(.24, .24, .22), hk, lambda P, N: unit3(P - h(0, -.02, .30)) + V(0, -.05, -.4), lambda P, N: lerp(.020, .062, ff(P)), lambda P, N: lerp(.0095, .0190, ff(P)), lambda P, N: np.where((K.hp(P)[:, 1] < -.075) & (K.hp(P)[:, 2] > .02), 'jaw', 'head'), lambda P, N: (lambda q: np.where((np.abs(q[:, 1] - .045) < .035) & (q[:, 2] < .10) | (q[:, 0] < .05) & (q[:, 1] > .06), 'plr', 'plu'))(K.hp(P)), lift=.14, width=.24, sag=.03, m=3, sway=.12, name='head')
# ================= four wings: own bones, three layers of flame feathers, the longest at two thirds
def flamewing(nm, A_, E_, W_, T_, back, out, face, Ls, ages, arm=.050, n=(17, 14, 10), w=.080, side=-.16):
    A_, E_, W_, T_ = [V(*q) for q in (A_, E_, W_, T_)]; a, bb, cc = nm + 'a', nm + 'b', nm + 'c'; K.pair(a, 'chest', A_); K.pair(bb, a, E_); K.pair(cc, bb, W_); fc = unit(V(*face)); C = catmull([A_, E_, W_, T_], 60); u6 = np.linspace(0, 1, 60); tE, tW = u6[np.argmin(np.linalg.norm(C - E_, axis=1))], u6[np.argmin(np.linalg.norm(C - W_, axis=1))]
    bn = lambda t: (a if t < tE else bb if t < tW else cc) + 'R'; bk, ot = unit(V(*back)), unit(V(*out))
    K.hard2([A_ - (E_ - A_) * .15, lerp(A_, E_, .5), E_], np.array([1.5, 1.3, 1.]) * arm, 'goldm', a + 'R', True, n=12, seg=10); K.hard2([E_, lerp(E_, W_, .5), W_], np.array([1., 1.05, .8]) * arm, 'goldm', bb + 'R', True, n=12, seg=10); K.hard2([W_, lerp(W_, T_, .5), T_], np.array([.8, .6, .15]) * arm, 'goldm', cc + 'R', True, n=10, seg=10)
    for r in range(4):      # small gold coverts lie over the arm like tiles, front and back
        for i in range(21):
            t = (i + .5 * (r % 2)) / 21 * .97; p = bez([A_, E_, W_, T_], t); d = unit(bk * (1 - t ** 1.25) + ot * t ** 1.25); rr = arm * np.interp(t, [0, .35, .7, 1], [1.62, 1.18, .95, .32])
            for sg in (1, -1): K.leaf(p + fc * sg * rr * (1.02 - .10 * r) - d * rr * (1.05 - .62 * r), d, unit(fc * sg - d * (.55 - .4 * r)), lerp(.20, .11, t) * (1 + .15 * r), .052, 'gold', bn(t), 'leaf', bend=-.10 * sg, fold=.16, thick=.003, m=6)
    for r, m in enumerate(n):
        for i in range(m):
            t = (i + .35 + .3 * r) / m; t = min(t, 1.); p = bez([A_, E_, W_, T_], t); d = unit(bk * (1 - t ** 1.25) + ot * t ** 1.25); L_ = Ls * (1., .60, .32)[r] * (.50 + .62 * np.sin(PI * np.clip(.12 + .66 * t, 0, 1)) ** 1.2) * RG.uniform(.95, 1.05); q = p + fc * (.012 + .020 * r); K.leaf(q - d * .03, d, fc, L_, w * (1.18, 1.05, .85)[r] * (.85 + .35 * t), ages[min(len(ages) - 1, (2 - r) + (1 if t > .72 and r < 2 else 0))], bn(t), 'leaf', bend=-.10 - .06 * r, side=side * (1 - .3 * t), fold=.16, thick=.004, m=(13, 10, 8)[r])
            if r < 2: K.leaf(q - fc * (.034 + .02 * r) - d * .03, d, -fc, L_ * .82, w * 1.0, ages[min(len(ages) - 1, 2 - r)], bn(t), 'leaf', bend=.10, side=-side, fold=.10, thick=.003, m=8) if i % 2 == 0 else None
flamewing('w', BC + FW * .25 + UP * .03 + V(.09, 0, 0), (.50, 2.26, -.08), (1.08, 2.58, -.02), (1.72, 2.74, -.14), (.30, -.72, -.38), (.90, .10, -.22), (.05, .25, 1.), 1.12, ['age0', 'age1', 'age1', 'age2'], arm=.058)
flamewing('v', BC - FW * .02 + UP * .04 + V(.09, 0, 0), (.46, 1.92, -.20), (.92, 1.86, -.20), (1.34, 1.66, -.30), (.10, -1., -.30), (.86, -.52, -.24), (.05, .20, 1.), .92, ['age1', 'age2', 'age3', 'age4'], arm=.046, n=(14, 11, 8), w=.074, side=-.16)
# ================= the heart: a white star behind an open shutter of feathers
B('orbheart', 'chest', HEART)
def heart(p, t, x, P, N): c = np.ones((len(t), 3)) * X_('#fff0c8'); return c, 0 * t, np.full(len(t), .8), c * .85
F.fn('heart', heart); hN = unit(-UP * .85 + FW * .10 + V(0, 0, .5)); K.ball(HEART + UP * .035, .050, 'heart', 'chest', False, sq=(1., 1.35, .7))
for k in range(12): a = 2 * PI * (k + .5) / 12; A3 = unit(np.cross(V(1, 0, 0), hN)); d = V(1, 0, 0) * np.cos(a) * .75 + A3 * np.sin(a) * 1.15; K.leaf(HEART + UP * .035 + d * .058, unit(d + hN * .75), unit(hN - d * .6), .155 + .05 * abs(np.sin(a)), .036, 'gold', 'chest', 'leaf', bend=-.35, fold=.16, mirror=False, m=8)
# breast, back and neck in rows, from white to red to ash
n9 = len(K.parts)
for r, t0 in enumerate(np.linspace(.0, 1., 9)):
    for a in np.radians((0, 30, 60, 90, 120) if r % 2 == 0 else (15, 45, 75, 105)): p, T, n = K.aim(K.bline, t0, a); K.leaf(p - n * .008, T + n * .14, n, .20 + .10 * t0, .044, ('gold' if t0 < .45 else f'age{int(np.clip(1 + t0 * 3.2, 1, 4))}'), 'chest' if t0 < .35 else 'spine' if t0 < .65 else 'hips', 'leaf', bend=.10, fold=.14, mirror=a > .01, m=7)
for r, t0 in enumerate(np.linspace(.04, .94, 14)):
    for a in np.radians((0, 36, 72, 108, 144) if r % 2 == 0 else (18, 54, 90, 126, 162)): p, T, n = K.aim(NL, t0, a, .3); K.leaf(p - n * .006, -T + n * .16, n, .150 - .07 * t0, .034 - .012 * t0, 'gold', ('neck', 'neck1', 'neck2', 'neck3')[min(3, int(t0 * 4))], 'leaf', bend=.10, fold=.14, mirror=a > .01, m=6)
soften(K, n9)
# crown: seven plumes like a sunrise
B('crest', 'head', h(0, .12, -.05))
for k, (x9, L_, up) in enumerate(((0, .50, .95), (.45, .46, .80), (.95, .38, .55), (1.6, .28, .25))): p, n = K.hit(h(0, .04, -.04), V(x9 * .8, 1, -.2), .3); K.leaf(p - n * .012, V(x9 * .30, up * .75, -1.), V(x9 * .3, .5, .8), L_, .024, 'gold' if k < 2 else 'age1', 'crest', 'leaf', bend=.16, fold=.16, mirror=x9 > 0, m=10)
# ================= the train: seven lives on seven long threads
F.stuff('train', ['#ffc45a', '#f2606a', '#c85a9a', '#a894b8'], glow=(.45, .25), dense=.78, streak=.7, edge='#ffc070', rag=1.1); TA = BC - FW * .42
COL = [('#fffdf0', '#fff0c0'), ('#fff0b0', '#ffce50'), ('#ffc84a', '#ff9420'), ('#ff9a3a', '#f2502a'), ('#ff7a5a', '#dc2f6a'), ('#e07ab0', '#a05a9c'), ('#d8ccd8', '#9c8ea6')]; b0 = TA
TRN = catmull([TA + FW * .06, V(.02, 1.20, -.45), V(.15, .80, -.60), V(.50, .44, -.70), V(1.00, .28, -.75), V(1.55, .40, -.75), V(2.00, .82, -.70), V(2.22, 1.42, -.60)], 80); TTN = unit3(np.gradient(TRN, axis=0)); CU = [.20, .33, .46, .59, .71, .82, .92]; pr = 'hips'
for k in range(7): pr = B(f'veil{k}', pr, TRN[int((0 if k == 0 else CU[k - 1]) * 79)])      # one long curve on a chain of bones; the seven comets follow each other along it, white and big first, small and ash-grey last
for k in range(7):
    j0, j1 = int(max(0, (CU[k] - .20)) * 79), int(min(1, CU[k] + .10) * 79); w = lerp(.20, .10, k / 6); Q = [TRN[int(q)] for q in np.linspace(j0, j1, 5)]
    for tw in (0, 1): F.veil([q + V(0, .03 * tw, .03 * tw) for q in Q], [.05, w * .8, w, w * .7, .02], 'train', f'veil{max(0, k - 1)}', unit(np.cross(TTN[int(CU[k] * 79)], V(0, .25 - .5 * tw, 1.)) + V(0, 0, .35)), f'veil{k}', .18, 1.1, n=12, m=5)
    end = TRN[int(CU[k] * 79)]; T = TTN[int(CU[k] * 79)]; r = lerp(.125, .055, k / 6); n3 = f'orbc{k}'; B(n3, f'veil{k}', end); nm = f'comet{k}'
    F.fn(nm, (lambda c0, c1, g0: lambda p, t, x, P, N: (lambda c: (c, 0 * t, np.full(len(t), .75), c * g0))(ramp([c0, c0, c1, c1], np.clip(noise3(P, 16., 3) * .9 + .1, 0, 1))))(*COL[k], (.95, .85, .75, .65, .5, .3, .10)[k])); K.ball(end, r, nm, n3, False); F.lick(end - T * r * .3, -T + V(0, .10, 0), r * 4.2, r * .85, n3, .10, .4, phase=k * 1.9, more=1, core=k < 4) if k < 6 else None
    for j in range(3 if k < 5 else 0): sd = unit(np.cross(T, V(0, 0, 1.))) * (j - 1); K.leaf(end - T * r * .2 + sd * r * .55, unit(T + sd * .22), V(0, 0, 1), r * (5.6 if j == 1 else 3.8), r * .50, nm, n3, 'leaf', bend=.08, side=.14 * (j - 1), fold=.2, mirror=False, m=8)
# ash tail feathers: the chick
for i, a in enumerate(np.radians([0, 28, 56])): K.leaf(TA + V(np.sin(a) * .03, 0, 0), unit(-FW + V(np.sin(a) * .7, 0, 0)), UP, .62 - .12 * i, .062, 'age4', 'hips', 'leaf', bend=-.05, fold=.14, mirror=a > .01, m=9)
# ================= paint
def ages(A, N, q, P): t = ((BC + FW * .3 - P) @ FW) / .8; c = ramp(['#c87a24', '#c06a20', '#b8481c', '#a82a50', '#8a7090'], np.clip(t, 0, 1)); return np.ones(len(P)), c, .05
def heartlight(A, N, q, P): d = np.linalg.norm(P - HEART, axis=1); return smooth(.17, .05, d), '#ffdc90', .6
K.hard2([h(.040, .062, .205), h(.046, .058, .222), h(.048, .050, .236)], np.array([.012, .014, .006]) * H, 'nost', 'head', True, n=6, seg=8)
K.coat('#c8741e', '#e89a34', '#ffc860', tex='feather', size=.024, relief=.9, rough=.85, tone=.20, gap=.42, mouthc='#6a1c3a', marks=[ages, heartlight, K.m_line('#8a2a30', [(.12, .04, .02), (.14, .05, -.10), (.11, .07, -.22)], .026, head=True)])
K.pose = dict(root=[0, -.05, 0], hips=[0, 0, .40], chest=[0, .06, .04], neck=[0, .06, -.14], neck2=[0, .10, -.14], head=[.06, .52, -.10], waR=[0, -.05, .08], waL=[0, .10, -.02], wbR=[0, 0, .10], vaR=[0, 0, -.05], vaL=[0, .10, .10])
from wonder import wonder
wonder(K, flow=[('age1', .35), ('age2', .35), ('age3', .35)], into='embers', trace='light', power=tuple(HEART), reach=.34)
from solid import solid; solid(K)
F.save(tris=52000)
