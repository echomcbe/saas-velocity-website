"""DARK 4, the young ones of Mementoth. AGE 1: MEMENTIP, a velvety brown egg of a moth with crumpled wings and a pale thumbprint on its back that looks a little like a smile. AGE 2: MEMENTUFT, the owl mask on its wings has only one eye finished, the antennae are lopsided plumes, and it sheds dust whenever it is nervous (dark_04_s2.py runs this file with AGE = 2).
Power: a painting that is not there yet. In the small one only the thumb of the painter has left its print, and a first moon stands in each pupil; in the half-grown one the painter has got as far as one eye.
MARK       The pale oval on the back: a thumbprint, a sleeping face in a few strokes, and in the grown one the bright little portrait.
SHAPE      An egg in a fur collar. Then a thin young painter's canvas on two legs, thrown open so that everyone sees what is not finished.
COLOUR     Umber rose and parchment, dusk violet where the paint is wet; moon ivory in the eyes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = 1
os.environ['STAGE'] = str(AGE)
from plans import *
import plans, hero, kit
from darkkit import *
import darkkit as dk
GLOW = '#e08a6a'; ID = f'dark_04_s{AGE}'; A_ = lambda one, two: one if AGE == 1 else two; T1 = AGE == 1
class Mote(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .85; return e
K = use(Mote(ID)); b = K.b; K.alive = .10; K.shade = (.60, .46, .60); K.orn = 1.; plans.STAGE = 3
H, hc = A_((.86, V(0, .505, .055)), (.66, V(0, .975, .070))); K.H, K.hc = H, hc; B = b.bone; c, e, h = K._c, K._e, K.h
YH, YS, YC, YN = A_((.15, .21, .28, .36), (.46, .56, .68, .80)); K.S, K.L = YC, .22; OC = A_(V(0, .265, .215), V(0, .690, .130))
B('root', None, [0, 0, 0]); B('hips', 'root', [0, YH, -.01]); B('spine', 'hips', [0, YS, -.01]); B('chest', 'spine', [0, YC, 0]); B('neck', 'chest', [0, YN, .02]); B('head', 'neck', hc + V(0, -.14, -.06) * H); B('orb', 'chest', OC); K.nk = [V(0, YN, .02), hc - V(0, .08, .02)]; K.nb = K.nk[0]
if T1: b.ell('spine', [0, .230, -.010], [.205, .175, .200], .10); b.ell('hips', [0, .150, -.050], [.175, .120, .175], .10); b.ell('chest', [0, .320, .010], [.170, .120, .160], .10); b.ell('hips', [0, .110, -.215], [.070, .062, .085], .09)
else: b.ell('chest', [0, .690, .0], [.128, .135, .118], .08); b.ell('spine', [0, .560, -.010], [.112, .120, .105], .08); b.ell('hips', [0, .450, -.030], [.108, .100, .105], .08); b.ell('neck', [0, .815, .020], [.090, .080, .085], .07); b.chain(['hips'] * 3, [V(0, .40, -.06), V(0, .30, -.14), V(0, .20, -.20)], [.092, .075, .040], .07)
P_ = A_([V(.085, .110, .06), V(.105, .090, .130), V(.105, .070, .180), V(.108, .062, .215)], [V(.060, .420, .0), V(.082, .245, .050), V(.076, .060, .0), V(.080, .026, .050)])
for n_, q, j in (('ba', 'hips', 0), ('bb', 'ba', 1), ('bc', 'bb', 2)): K.pair(n_, q, P_[j])
b.cap('baR', P_[0], P_[1], A_(.060, .034), A_(.050, .022), .04); b.cap('bbR', P_[1], P_[2], A_(.048, .021), A_(.046, .018), .02)
if T1: b.ell('bcR', P_[3] + V(0, .006, .006), [.044, .052, .036], .02)      # two round soles that look at you
else:
    b.ell('bcR', P_[3] + V(0, .002, -.010), [.030, .024, .046], .015)
    for a in (-.35, .35): b.cap('bcR', P_[3] + V(a * .03, -.004, .02), P_[3] + V(a * .06, -.010, .058), .014, .010, .008); K.claws.append(('bcR', P_[3] + V(a * .06, -.010, .066), unit(V(a * .3, -.3, 1)), .55))
Q_ = A_([V(.120, .300, .100), V(.130, .235, .185), V(.070, .230, .245)], [V(.095, .735, .070), V(.160, .610, .110), V(.085, .565, .215)]); K.pair('fa', 'chest', Q_[0]); K.pair('fb', 'fa', Q_[1]); K.pair('fc', 'fb', Q_[2]); b.cap('faR', Q_[0], Q_[1], A_(.036, .022), A_(.030, .017), .03); b.cap('fbR', Q_[1], Q_[2], A_(.028, .016), A_(.026, .014), .02); b.ell('fcR', Q_[2], A_([.028, .026, .028], [.019, .017, .021]), .015)
if not T1: M_ = [V(.090, .560, .070), V(.165, .440, .085), V(.110, .370, .160)]; K.pair('ga', 'spine', M_[0]); K.pair('gb', 'ga', M_[1]); b.cap('gaR', M_[0], M_[1], .018, .014, .02); b.cap('gbR', M_[1], M_[2], .013, .010, .015)
# ============================================================ head: one ball of velvet with two moons in it
e('head', (0, .030, -.030), A_((.226, .206, .212), (.210, .192, .204)), .07); e('head', (0, .115, .055), (.150, .090, .110), .06); e('head', (.125, -.050, .070), (.090, .088, .105), .06); e('head', (0, -.070, .150), (.078, .064, .085), .055); e('head', (0, -.088, .205), (.036, .030, .036), .03)
EYES['mem'] = [(-1.00, .02), (-.80, .52), (-.30, .82), (.34, .84), (.86, .50), (1.02, -.06), (.76, -.60), (.06, -.84), (-.66, -.58)]
b.cut('head', h(.122, .018, .215), V(.070, .072, .044) * H, .026 * H)
K.look('mem', at=(A_(.124, .120), .008, .160), look=(.50, .02, .86), size=A_(.150, .138), top='#6a1c48', low='#ffa868', tilt=0, slit=A_(.62, .58), tall=A_(.66, .62), iris=(.02, -.02, .90), glow=.42, white='#240c22', lid=.018, lash='#1c0c1c', pupil='#14061a')
K.freeze(); BODY = K.base
# ============================================================ colours
K.pal('fur', ['#4a2234', '#7e3e4e', '#b8706a'], barbs=.5); K.pal('dusk', ['#3a2a58', '#66509a', '#a28fce'], barbs=.5); K.pal('ruff', ['#9a5a62', '#dcae96', '#f6e2c4', '#fff6e2'], rim='#fff8e8', barbs=.35, rimw=.05); K.pal('claw', ['#2a1430', '#8a5a78']); K.pal('shaft', ['#5a2a42', '#b06e66', '#f0d0a4'], rough=.7); K.pal('comb', ['#8a4c6c', '#dca89a', '#fff0d4']); K.pal('tongue', ['#5a1c34', '#a04450', '#e08a68'], rough=.5); K.pal('dust', ['#ffe6c0', '#f0c0d0', '#c8a0ff'], glow=.8, rough=.9)
# ============================================================ fur
RG = np.random.default_rng(11); J = lambda k=.15: 1 + RG.uniform(-k, k); YB = A_(np.linspace(.07, .37, 8), np.linspace(.40, .82, 11)); PC = A_((.245, .062, .078), (.640, .046, .060))   # the oval on the back: middle, half width, half height
for i, y in enumerate(YB):
    n_ = 11
    for j in range(n_ + 1):
        a = np.pi * (j + .5 * (i % 2)) / n_
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), .5)
        if p[2] < 0 and (p[0] / PC[1]) ** 2 + ((p[1] - PC[0]) / PC[2]) ** 2 < 1.05: continue
        belly = a < 1.0; pal = 'ruff' if belly and i > A_(4, 6) else 'dusk' if (i % 3 == 0 and not T1) or (i + j) % 7 == 3 else 'fur'; lk(p, n, V(np.sin(a) * .3, -1, .15 * np.cos(a)), A_(.090, .070) * J(), A_(.025, .018), pal, 'chest' if y > YC - .02 else 'spine' if y > YH + .03 else 'hips', .16, V(np.sin(a) * .2, -1, .3 * np.cos(a)), .3, thick=.45)
for r, (y, L_, w_) in enumerate(((A_(.385, .850), A_(.120, .115), A_(.030, .024)), (A_(.362, .825), A_(.110, .100), A_(.028, .022)))):    # the collar: a big soft wreath, far too grand for it
    for i in range(15): a = np.pi * (i + .5 * r) / 14.; a = min(a, np.pi); p, n = K.hit(V(0, y, .01), V(np.sin(a), 0, np.cos(a)), .5); lk(p, unit(n + V(0, .3, 0)), V(np.sin(a), -.10 - .25 * r, np.cos(a)), L_ * J(), w_, 'ruff', 'chest', .22, V(np.sin(a) * .8, -.75, np.cos(a) * .8), -.5, .008, thick=.5)
for i, y in enumerate(np.linspace(-.13, .20, 7)):    # velvet on the head
    for j in range(10):
        a = np.pi * (j + .5 * (i % 2)) / 9.5; p, n = K.hit(h(0, y, -.02), V(np.sin(a), .10 + .55 * (y > .14), np.cos(a)), .5); q = (p - hc) / H
        if q[2] > .02 and q[1] < .13: continue
        lk(p, n, V(np.sin(a) * .3, .35 if y > 0 else -.3, -1), A_(.072, .056) * J(), A_(.021, .017), 'dusk' if (i * 3 + j) % 8 == 5 else 'fur', 'head', .13, V(np.sin(a) * .1, .1, -1), .3, thick=.45)
for y, xs in ((.085, (.018,)), (.112, (0, .034)), (.140, (.020, .056))):
    for x in xs: p, n = K.hit(h(x, y, .04), V(x * .8, .12, 1), .4); lk(p, n, V(x * 5, .9, -.35), .054, .0135, 'ruff', 'head', .06, V(x * 5, .7, -1), .5, .005)
for k, u in enumerate(np.linspace(0, 1, 7)): x, y = lerp(.050, .232, u), .012 + .130 * np.sin(np.pi * lerp(.26, .88, u)); p, n = K.hit(h(x * .55, y, .03), V(x * 2.2, .10, 1), .4); lk(p, n, V(.9, lerp(.9, -.05, u), -.55), .074, .0150, 'ruff' if k % 2 else 'fur', 'head', .08, V(.9, lerp(.7, .0, u), -1), .4, .005)
for k, u in enumerate(np.linspace(0, 1, 6)): x, y = lerp(.080, .220, u), lerp(-.140, -.070, u ** 1.6); p, n = K.hit(h(x * .55, y, .03), V(x * 2.2, -.10, 1), .4); lk(p, n, V(.85, lerp(-.85, -.2, u), -.4), .060, .0140, 'ruff', 'head', .08, V(.8, -.5, -1), .4, .005)
if T1: [lk(P_[3] + V(np.sin(a) * .036, .006 + np.cos(a) * .044, -.012), V(np.sin(a), np.cos(a), .4), V(np.sin(a), np.cos(a), -.8), .040, .014, 'fur', 'bcR', .1, V(np.sin(a), np.cos(a), -1), -1., 0.) for a in np.arange(9) * .698]
else:
    for i in range(6): u = i / 5; p = lerp(P_[0], P_[1], .15 + .8 * u); lk(p + V(.020, 0, 0), V(1, 0, .2), V(.25, -1, -.2), .060 * J(), .016, 'fur', 'baR', .15, V(.1, -1, -.3), -.5, .004); lk(p + V(0, 0, .022), V(0, 0, 1), V(.05, -1, .25), .056 * J(), .015, 'dusk', 'baR', .15, V(.05, -1, 0), -.5, .004)
# ---- a rolled-up tongue, and the plumes
sp = np.linspace(0, 1, 26); t_ = 5.2 * sp; rr = (.030 * (1 - .80 * sp)) * H; K.hard2([h(0, -.100, .238) + V(0, -np.cos(q) * r - .012 * H, np.sin(q) * r + .004) for q, r in zip(t_[::3], rr[::3])], list(np.interp(np.linspace(0, 1, 9), [0, 1], [.0105, .0045]) * H), 'tongue', 'head', mirror=False, n=30, seg=7)
K.pair('ear', 'head', h(.075, .190, .020))
def plume(P0, L_teeth, bone, side, n_=13, th=.0062):
    """a feather antenna: a shaft with two rows of soft teeth"""
    C = catmull([V(*q) for q in P0], 40); C = C * V(side, 1, 1); T = unit3(np.gradient(C, axis=0)); K.hard2([C[i] for i in (0, 8, 16, 24, 32, 39)], [th * 1.2, th, th * .85, th * .7, th * .5, th * .2], 'shaft', bone, mirror=False, n=20, seg=6); F_ = V(side * .35, .1, 1)
    for i in range(n_):
        u = .10 + .88 * i / (n_ - 1); k = int(u * 39); L_ = L_teeth * np.sin(np.pi * min(.97, .16 + .80 * u)) ** .7 * J(.08); S_ = unit(np.cross(F_, T[k]))
        for sg in (1, -1): d = unit(S_ * sg * 1. + T[k] * .75); p = C[k]; K.hard2([p, p + d * L_ * .55 + V(0, .10 * L_, 0), p + d * L_ + V(0, .02 * L_, .10 * L_)], [th * .75, th * .62, th * .12], 'comb', bone, mirror=False, n=6, seg=4)
AN = [h(.075, .185, .020), h(.105, .275, .035), h(.165, .345, .030), h(.250, .370, .010)]; BN_ = [h(.075, .185, .020), h(.120, .315, .030), h(.190, .450, .010), h(.300, .560, -.050), h(.420, .600, -.120)]; BW = [h(.075, .185, .020), h(.130, .290, .050), h(.215, .330, .090), h(.300, .265, .130)]
if T1: plume(AN, .075, 'earR', 1, 9); plume(AN, .070, 'earL', -1, 9)
else: plume(BN_, .110, 'earR', 1, 16); plume(BW, .078, 'earL', -1, 9)
grow(9); K.claw(.8)
# ============================================================ wings
def N3(*z, o=3): return noise3(np.stack(z, 1), 1., o) - .5
def ell_(P, x0, y0, k=1.): return np.hypot((P[:, 0] - x0), (P[:, 1] - y0) * k)
if T1:    # just out of the egg: damp little rags with folds in them, no two the same
    K.pair('wa', 'chest', V(.120, .330, -.060)); K.pair('wb', 'wa', V(.200, .260, -.100)); FD = [[(.085, .355, -.055), (.150, .385, -.075), (.225, .370, -.095), (.275, .320, -.090), (.262, .250, -.080), (.290, .195, -.095), (.235, .130, -.095), (.170, .170, -.110), (.110, .240, -.100)]]
    def paint1(side, q, P):
        u, v, cr, sg = q.T; n1 = N3(P[:, 0] * 9, P[:, 1] * 9, P[:, 2] * 9 + sg); gr = N3(P[:, 0] * 60, P[:, 1] * 60, P[:, 2] * 60, o=2); c = ramp(['#8a5468', '#b88688', '#e0bca4'], np.clip(.25 + .5 * v + .9 * n1 + .25 * cr, 0, 1)); c = mix(c, X('#7a64ac'), smooth(.35, .95, v + .5 * n1) * .75); vein = smooth(.06, .02, np.abs((u * 7 + .8 * n1) % 1 - .5)) * smooth(.98, .7, v); c = mix(c, X('#5a2a48'), vein * .45); hem = smooth(.90, .97, v); c = mix(c, X('#f2dcc4'), hem * .7); c = c * (1 + .5 * cr + .2 * gr)[:, None]; return c.clip(0, 1), .0016 * cr + .0010 * vein + .0004 * gr, c * .04
    def rags(bn, bi, one, S):
        out = []
        for sg, s_ in ((1, 'R'), (-1, 'L')):
            O = catmull(np.array(FD[0]) * np.array([1 + .05 * sg, 1, 1]), 44); hinge = np.linspace([.085, .350, -.055], [.095, .270, -.085], 44); m = 15; t = np.linspace(0, 1, m); P = hinge[:, None] + (O - hinge)[:, None] * t[None, :, None]; q = P.reshape(-1, 3); w1 = N3(q[:, 0] * 11 + sg * 3, q[:, 1] * 11, q[:, 2] * 0 + 1.3, o=2); w2 = N3(q[:, 0] * 26 + 3, q[:, 1] * 22, q[:, 2] * 0 + sg, o=2); cr = (np.abs(w1 * 4) - .5 + (np.abs(w2 * 4) - .5) * .5).reshape(P.shape[:2]); fr = np.sin(np.pi * t) ** .6 * .5 + .5 * t; P = P + V(.25, .1, -.9) * (cr * .034 * fr)[..., None]; P = P * V(sg, 1, 1); u = np.repeat(np.linspace(0, 1, 44)[:, None], m, 1); U = np.stack([u, np.repeat(t[None], 44, 0), cr, 0 * u + sg], 2)
            k = smooth(.2, .7, t)[None, :, None] * np.ones((44, 1, 1)); w = one(1, 'wa' + s_)[0][None, None] * (1 - k) + one(1, 'wb' + s_)[0][None, None] * k; out.append(cloth('wing' + s_, P, U, paint1, w, .006, Z=384))
        return out
    parts = [rags]
else:     # the canvas. On one side the owl looks at you already, on the other there is only the drawing
    K.pair('wa', 'chest', V(.085, .775, -.060)); K.pair('wb', 'wa', V(.420, .960, -.050)); K.pair('va', 'chest', V(.085, .660, -.070)); K.pair('vb', 'va', V(.380, .500, -.060)); EC, ER = V(.500, .945, 0), .150
    FW = [(.095, .800), (.22, .985), (.42, 1.140), (.64, 1.255), (.835, 1.290), (.865, 1.180), (.835, 1.050), (.860, .920), (.800, .790), (.660, .690), (.480, .650), (.300, .650), (.170, .665), (.100, .690)]; HW = [(.090, .700), (.24, .705), (.46, .665), (.640, .570), (.720, .440), (.690, .310), (.600, .200), (.520, .060), (.440, .170), (.330, .215), (.220, .330), (.150, .480), (.095, .600)]
    def owl(side, q, P):
        u, v, sg, fore, ph = q.T; x, y = np.abs(P[:, 0]), P[:, 1]; dx, dy = x - EC[0], y - EC[1]; r = np.hypot(dx, dy) / ER; th = np.arctan2(dy, dx); n1, n2 = N3(x * 5, y * 5, sg * 2), N3(x * 16, y * 16, sg * 2 + 4); gr = N3(x * 90, y * 90, 0 * x, o=2)
        st = N3(th * 7, r * 3.2, 0 * r + 2) + .7 * N3(th * 19, r * 6, 0 * r + 7, o=2); row = (r * 3.2 + .35 * n1 + .22 * np.abs(np.sin(th * 9 + np.floor(r * 3.2) * 1.3))) % 1    # strokes that run away from the eye, in rows like feathers
        # the finished side
        A = ramp(['#fbe6c4', '#dc9a80', '#a4506a', '#6a3f86', '#4a3478'], np.clip((r - .9) / 3.0 + .55 * st, 0, 1)); A = A * (.78 + .34 * smooth(0, .8, row))[:, None]; A = mix(A, X('#2a1a4c'), smooth(.80, .98, v + .25 * n2) * .85); A = mix(A, X('#f4d8b0'), smooth(.30, .16, np.abs((ph % 1) - .5)) * smooth(.905, .925, v) * smooth(.965, .945, v) * .9)
        brow = np.exp(-((dy - .60 * ER - .50 * np.abs(dx + .4 * ER)) / (.085 * ER * (1.4 + dx / ER))) ** 2 / 2) * smooth(-1.25, -.9, dx / ER) * smooth(2.6, 1.2, dx / ER) * fore; A = mix(A, X('#fff0d0'), np.clip(brow * (1. + 1.2 * st), 0, 1) * .9)
        irs = ramp(['#ffd08a', '#ff9a5c', '#c24a58', '#6a1c48'], np.clip((r - .40) / .55 + .5 * st, 0, 1)); A = mix(A, irs, smooth(1.02, .97, r)); A = mix(A, X('#1c0c26'), np.exp(-((r - 1.03) / .075) ** 2) * .95); A = mix(A, X('#fbe6c4'), np.exp(-((r - 1.19) / .050) ** 2) * .75); pup = smooth(.50, .455, r); A = mix(A, X('#12071c'), pup)
        mx, my = dx / ER, dy / ER; moon = smooth(.335, .305, np.hypot(mx, my)) * smooth(.270, .300, np.hypot(mx - .13, my - .07)); A = mix(A, X('#fff4d8'), moon); eA = X('#ffcf90') * (smooth(1.0, .9, r) * smooth(.45, .55, r) * .20)[:, None] + X('#fff0d0') * (moon * .95)[:, None]
        # the other: bare canvas, chalk circles, the first wash
        wv = .5 + .25 * np.sin(x * 520) + .25 * np.sin(y * 520); W_ = ramp(['#cdb193', '#e2cbaa', '#efe0c4'], np.clip(.5 + n1 + .4 * n2, 0, 1)) * (.90 + .14 * wv)[:, None]; wash = smooth(.10, .34, n1 + .55 * n2 + .55 * smooth(.42, .05, v)); W_ = mix(W_, X('#8a70b4') * (1 + .5 * st)[:, None], wash * .75); j_ = .035 * N3(th * 1.5, sg * 0 + 3, 0 * r)
        ln = lambda d, w: smooth(w, w * .35, np.abs(d)) * smooth(-.30, -.05, n2 * 1.0 + .06); L_ = np.maximum.reduce([ln(r - 1.02 - j_, .030), ln(r - 1.10 + 1.5 * j_, .020), ln(r - .47 + j_, .026), ln(dx / ER, .016) * (r < 1.7), ln(dy / ER, .016) * (r < 1.7), ln(r - 1.9 - 2 * j_, .018) * (np.sin(th * 5) > 0), .8 * ln(brow - .5, .22)]) * fore; W_ = mix(W_, X('#5a2c44'), L_ * .9); W_ = mix(W_, X('#d8806a'), smooth(.42, .30, np.hypot(dx / ER + .35, dy / ER - .30) + .5 * n2) * .8 * fore); W_ = mix(W_, X('#9a6a78'), smooth(.93, .97, v) * .6)
        k = np.where(sg > 0, 1., smooth(.30, .16, v + .5 * n2)); c = mix(W_, A, k); vein = smooth(.055, .015, np.abs((ph + .25 * n1) % 1 - .5) * v) * smooth(1., .8, v) * smooth(1.0, 1.25, r + 9 * (1 - fore)); c = mix(c, X('#3a1c44'), vein * .42); c = c * (1 + .16 * gr)[:, None]; c = np.where((side > 0)[:, None], c * .72, c); return c.clip(0, 1), .0009 * st * k + .0014 * vein + .0004 * gr, eA * k[:, None] + c * .05
    def canvas(bn, bi, one, S):
        out = []
        for sg, s_ in ((1, 'R'), (-1, 'L')):
            for nm, O, hi_, lo_, cols, ns, fore in (('fore', FW, (.095, .795), (.100, .700), 64, 8, 1.), ('hind', HW, (.088, .690), (.095, .610), 58, 8, 0.)):
                O = catmull(np.c_[np.array(O), np.zeros(len(O))], 400)[:, :2]; L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; L_ /= L_[-1]; u = np.linspace(0, 1, cols); Q = np.stack([np.interp(u, L_, O[:, a]) for a in (0, 1)], 1); HN = lerp(np.array(hi_), np.array(lo_), u[:, None]); ph = np.clip((u - .30) / .60, 0, 1) * ns; w0 = smooth(.28, .34, u) * smooth(.95, .88, u); e_ = 1 - .045 * w0 * (1 - np.sin(np.pi * (ph % 1)) ** .7); m = 17; t = np.linspace(0, 1, m) ** .85
                XY = HN[:, None] + (Q - HN)[:, None] * (t[None, :, None] * e_[:, None, None]); x, y = XY[..., 0], XY[..., 1]; z = -.065 - .03 * (fore < .5) + .24 * np.clip(x - .1, 0, 1) ** 1.6 * (1.15 if fore > .5 else .95) + .012 * np.sin(u[:, None] * 34 + 3 * t) * t[None] ** 3; P = np.stack([x * sg, y, z], 2); U = np.stack([np.repeat(u[:, None], m, 1), np.repeat(t[None], cols, 0), 0 * x + sg, 0 * x + fore, np.repeat(ph[:, None], m, 1)], 2)
                a, b2 = ('wa', 'wb') if fore > .5 else ('va', 'vb'); k = smooth(.30, .56, x)[..., None]; w = one(1, a + s_)[0][None, None] * (1 - k) + one(1, b2 + s_)[0][None, None] * k; out.append(cloth(nm + s_, P, U, (lambda side, q, P2, f_=sg: owl(side * f_, q, P2)), w, .0055, Z=512))
        return out
    parts = [canvas]
    r_ = np.random.default_rng(6)      # the dust it sheds when somebody looks
    for k in range(3):
        B(f'orb{k}', 'chest', V(.40 * np.cos(k * 2.094 + .5), .60, .40 * np.sin(k * 2.094 + .5)))
        for i in range(9): a = k * 2.094 + .5 + r_.uniform(-.75, .75); R_ = r_.uniform(.26, .62); p = V(R_ * np.cos(a), r_.uniform(.10, .98), R_ * np.sin(a) + .10); s_ = r_.uniform(.0045, .0105); K.hard2([p - V(0, s_, 0), p - V(0, s_ * .4, 0), p + V(0, s_ * .4, 0), p + V(0, s_, 0)], [s_ * .1, s_ * .85, s_ * .85, s_ * .1], 'dust', f'orb{k}', mirror=False, n=6, seg=6)
# ============================================================ paint
def thumb(A9, N, q, P):
    """the pale oval on the back: ridges of a thumb; three of them are bent like closed eyes and a smile"""
    x, y = P[:, 0] / PC[1], (P[:, 1] - PC[0]) / PC[2]; r = np.hypot(x, y); back = smooth(.0, -.04, P[:, 2]); on = smooth(1.08, .92, r + .10 * N3(P[:, 0] * 30, P[:, 1] * 30, P[:, 2] * 0)) * back; return on, '#f4e2c4', .10
def ridges(A9, N, q, P):
    x, y = P[:, 0] / PC[1], (P[:, 1] - PC[0]) / PC[2]; r = np.hypot(x, y); back = smooth(.0, -.04, P[:, 2]); g = smooth(.30, .10, np.abs(((np.hypot(x, y + .25) + .05 * np.sin(np.arctan2(y, x) * 3)) * 4.2) % 1 - .5)) * smooth(.95, .80, r) * .45; ax = np.abs(x); arc = lambda x0, y0, w, k, t: smooth(t, t * .4, np.abs(y - y0 - k * (ax - x0) ** 2)) * (np.abs(ax - x0) < w); return np.maximum(np.maximum(g * .55, arc(.36, .16, .20, -2.6, .085)), arc(0, -.36, .40, .95, .085)) * back, '#8a4a58', 0.
mask = K.m_head('#f0d4b4', (.120, .010, .14), (.150, .150, .13), .65); muz = K.m_head('#fbe8cc', (0, -.080, .20), (.085, .070, .090), .8)
soles = (lambda A9, N, q, P: (smooth(.215, .228, P[:, 2]) * smooth(.12, .10, P[:, 1]) * (P[:, 1] < .13), '#e0a898', 0.)) if T1 else (lambda A9, N, q, P: (smooth(.30, .10, P[:, 1]) * .7 * (np.abs(P[:, 0]) > .03), '#4a2c5c', 0.))
K.coat('#7a3e4c', '#5c2f50', '#b87a72', 'fur', .028, .9, tone=.18, gap=.32, nose=None, mouthc='#2a0e1e', rough=.86, marks=[soles, thumb, ridges, mask, muz], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .013, .024))
dk.ready(); extras(parts)
if T1: K.pose = dict(hips=[-.05, 0, -.03], chest=[0, .05, 0], neck=[0, .12, 0], head=[-.05, .26, .15], waR=[0, -.10, .12], waL=[0, .05, .10], earL=[0, 0, .25])
else: K.pose = dict(hips=[0, .04, 0], chest=[-.03, .04, 0], neck=[.04, .10, 0], head=[.05, .22, -.09], waR=[0, .10, .05], wbR=[0, .10, 0], waL=[0, -.02, .10], wbL=[0, -.14, .05], vaR=[0, .06, 0], vaL=[0, -.10, .06])
from wonder import wonder
wonder(K, shed=[thumb], into='smoke', flow=[thumb], trace='shadow', colors=['#2a1a4c', '#c07a70', '#ffe6c0'], power='orb', heart=tuple(OC), pulse=A_(.8, 1.0), reach=A_(.14, .20))
if __name__ == '__main__': K.save(res=A_(.0052, .0056), tris=A_(26000, 28000))
