"""DARK 1, the young ones of Nocthael. AGE 1: NOCTYN, a round navy cub with paws too big for it. AGE 2: NOCTHARN, all legs, and a mantle that stands up in tufts (dark_01_s2.py runs this file with AGE = 2).
Power: one crescent on its forehead and a shadow that has already learned to howl; later the first thin horns with a new moon no bigger than a plum between them.
The world answers: the shadow behind it is a little larger than it and does not do the same thing. The cub lifts a paw, its shadow howls. The half-grown one looks round, its shadow walks on.
MARK       The crescent goes through all three ages: on the brow and as two silver nubs, as horns like a thin new moon, as a closed eclipse. The moons on its side: none, half of them, all.
SHAPE      A loaf on four pillows with a head as wide as the body. Then a young wolf that has grown too fast: long legs, narrow chest, big ears, big feet.
COLOUR     The night blue of the grown one, softer and nearer to dusk; silver only on brow, muzzle and breast; cyan only in the eyes and on the crescent."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = 1
os.environ['STAGE'] = str(AGE)
from plans import *
import hero, kit
from darkkit import *
import darkkit as dk
from eyes import alive
GLOW = '#6a70c8'; ID = f'dark_01_s{AGE}'; A_ = lambda one, two: one if AGE == 1 else two
K = use(Pawed(ID)); b = K.b; K.alive = .08; K.shade = (.46, .46, .70); K.orn = 1.
S, L, H = A_((.60, .225, .98), (1.06, .40, .82))
if AGE == 1: K.body(S=S, L=L, H=H, limb=1.52, paw=1.92, wide=1.10, deep=.74, waist=1.10, stance=1.06, neck=[(0, .56, .26), (0, .68, .32), (0, .77, .35)], head=(0, .865, .405), nr=(.165, .160, .155), tail=[(0, .56, -.40), (0, .57, -.52), (0, .64, -.64), (0, .76, -.71), (0, .88, -.72), (0, .97, -.68)], tr=(.062, .074, .080, .070, .048, .016))
else: K.body(S=S, L=L, H=H, limb=1.0, paw=1.62, wide=1.0, deep=.92, waist=.94, stance=1.0, neck=[(0, 1.00, .44), (0, 1.17, .58), (0, 1.30, .66)], head=(0, 1.415, .765), nr=(.170, .142, .124), tail=[(0, .99, -.62), (0, .87, -.82), (0, .78, -1.06), (0, .82, -1.30), (0, 1.00, -1.46), (0, 1.22, -1.50)], tr=(.066, .070, .072, .062, .040, .012))
K.nline = catmull([K.nk[0] - V(0, .05, .10)] + K.nk + [K.hc], 80); K.bline = catmull([K.nk[0] - V(0, .02, .05), V(0, S * .93, L * .2), V(0, S * .93, -L * .7), K.tail[0]], 80); NL, BL, TL = K.nline, K.bline, catmull(K.tail, 100)
h = K.h; c, e = K._c, K._e; f0, f1, f2, f3 = K.fr; r0, r1, r2, r3 = K.bk; E_ = lambda bn, q, r, k, R=None: b.ell(bn, q, list(r), k, R); sl = lambda bn, a, q, ra, rb, n, fl, k: b.slab(bn, h(*a), h(*q), ra * H, rb * H, unit(V(*n)), fl, k * H)
if AGE == 1: E_('spine', V(0, .475, -.02), (.175, .170, .25), .10); E_('hips', V(0, .490, -.27), (.170, .165, .150), .08); E_('chest', V(0, .495, .24), (.158, .160, .140), .08)
else:
    E_('chest', V(0, .90, .30), (.150, .205, .22), .08); E_('hips', V(.045, .94, -.28), (.090, .080, .150), .08)
    E_('faR', lerp(f0, f1, .40) + V(.010, 0, .010), (.054, .140, .078), .05, rot(-30, 0, 4)); E_('fbR', lerp(f1, f2, .26) + V(.006, 0, 0), (.046, .110, .056), .04, rot(-10)); E_('fcR', f2 + V(0, -.002, .002), (.036, .036, .038), .018)
    E_('baR', lerp(r0, r1, .46) + V(.010, 0, -.030), (.082, .215, .140), .05, rot(-20, 0, 5)); E_('bbR', lerp(r1, r2, .24) + V(.004, .004, -.016), (.046, .110, .062), .04, rot(47)); b.cap('bbR', lerp(r1, r2, .45) + V(0, .014, -.040), r2 + V(0, .040, -.026), .017, .012, .014)
# ============================================================ head: round skull, short snout, full cheeks; the half-grown one has half of the grown wolf's muzzle already
Z = A_(.375, .470); K.nz = Z
e('head', (0, A_(.050, .040), -.035), A_((.222, .200, .220), (.190, .172, .222)), .06); e('head', (0, A_(.105, .092), .080), A_((.158, .096, .130), (.130, .076, .135)), .07); e('head', (A_(.122, .122), -.062, .045), A_((.100, .104, .120), (.082, .100, .126)), .07)
sl('head', (0, .008, .15), (0, -.040, Z - .055), A_(.082, .084), A_(.052, .047), (0, 1, .16), .92, .06); e('head', (0, -.056, Z - .060), A_((.056, .042, .058), (.048, .040, .054)), .035); e('head', (.034, -.068, Z - A_(.090, .120)), A_((.044, .042, .078), (.042, .042, .110)), .035)
if AGE == 2: c('head', (.030, .076, .262), (.138, .118, .120), .020, .013, .035); c('head', (0, .046, .18), (0, -.006, Z - .040), .038, .028, .035)
e('jaw', (0, -.140, .120), (.074, .048, .120), .05); c('jaw', (0, -.142, .16), (0, -.124, Z - .100), .044, .026, .04)
sl('head', (0, -.004, Z - .008), (0, -.024, Z + .008), A_(.046, .043), A_(.036, .034), (0, .35, 1), .62, .010); e('head', (.024, -.020, Z + .004), (.019, .016, .020), .010)
b.cut('head', h(.027, -.024, Z + .032), V(.0100, .0080, .020) * H, .005 * H, rot(0, 28, 30)); b.cut('head', h(0, -.046, Z + .028), V(.0030, .024, .012) * H, .004 * H); b.cut('head', h(A_(.122, .124), A_(.014, .030), A_(.262, .270)), A_(V(.066, .056, .046), V(.060, .042, .048)) * H, .028 * H)
SLOPE = A_(-9, -13); b.cut('jaw', h(0, -.112, Z - .09), V(.20, .0044, A_(.135, .165)) * H, .008 * H, rot(SLOPE)); K.my = lambda P: K.hc[1] - .112 * H - np.tan(np.radians(SLOPE)) * (P[:, 2] - K.hc[2] - (Z - .09) * H)
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k):
    """the moonlit ice of the grown one, with a wide soft pupil and no hard light in it"""
    q, g = _ep0(x, y, shape, **{**k, 'spark': 0.}); return alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.40, fibre=.85, edge=.075, glint=.7, calm=.6, aspect=1.)
hero.eye_paint = eye_paint
EYES['cub'] = [(-1.00, -.10), (-.80, .42), (-.24, .74), (.38, .72), (.90, .36), (.98, -.10), (.58, -.52), (-.04, -.66), (-.66, -.50)]; EYES['youth'] = [(-1.10, -.30), (-.64, .10), (.0, .36), (.62, .46), (1.14, .42), (.95, .04), (.44, -.28), (-.20, -.42), (-.76, -.40)]
if AGE == 1: K.stage_ = None
s_ = {}; import plans; plans.STAGE = 3   # the shapes above are already those of a child
K.look(A_('cub', 'youth'), at=A_((.118, .010, .215), (.112, .028, .230)), look=A_((.46, .03, .88), (.46, .04, .88)), size=A_(.098, .088), top='#0f97c4', low='#a8f6fa', tilt=A_(1, 6), slit=A_(.56, .50), tall=A_(.60, .54), iris=A_((.06, -.02, .72), (.16, .04, .58)), glow=.8, white='#0a4470', lid=.012, lash='#070816', pupil='#04060f')
K.freeze()
for q in ['m0', 'm1', 'm2', 'm3', 'ruff', 'silver', 'crest', 'back', 'side', 'belly', 'leg', 'tail', 'tip', 'horn', 'earin', 'earout', 'claw', 'earfur']: K.pal(q, ['#2a3270', '#8f86e0'])
# ============================================================ two silver nubs, or horns like a thin new moon
if AGE == 1:
    p, n = K.hit(h(.086, .10, .010), V(.42, 1, .10), .4); K.hard2([p - n * .02, p + n * .012, p + n * .030 + V(.002, 0, 0), p + n * .043 + V(.003, 0, -.002), p + n * .049 + V(.004, 0, -.003)], [.026, .026, .0225, .0135, .002], 'horn', 'head', True, n=18, seg=16); HB = p
else:
    TH = np.radians(np.linspace(-104, 48, 60)); q_ = np.linspace(0, 1, 60); RR = .400; E1 = np.c_[RR * np.cos(TH), .475 + RR * np.sin(TH), -.13 - .12 * (np.sin(TH) + 1) * RR]; base = V(.080, .110, -.075); k_ = smooth(.22, .0, q_)[:, None]; E1 = E1 * (1 - k_) + (base + (E1 - E1[0]) * V(.8, .35, 1)) * k_; E1 = K.hc + E1 * H
    HW = PchipInterpolator([0, .10, .30, .55, .80, .94, 1], [.036, .040, .044, .034, .020, .008, .001])(q_); T_ = unit3(np.gradient(E1, axis=0)); ax = unit(V(0, .16, 1)); O_ = unit3(np.cross(T_, ax)); a = np.arange(14) / 14 * 6.283; x_, y_ = np.cos(a), np.sin(a)
    v = (E1[:, None] + O_[:, None] * (HW[:, None] * x_)[..., None] + ax * (HW[:, None] * y_ * (.52 - .16 * x_))[..., None]).reshape(-1, 3); f = np.array([t for i in range(59) for j in range(14) for t in ([i * 14 + j, (i + 1) * 14 + j, i * 14 + (j + 1) % 14], [i * 14 + (j + 1) % 14, (i + 1) * 14 + j, (i + 1) * 14 + (j + 1) % 14])]); g = v[f[600]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), g.mean(0) - E1[600 // 28]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(q_, 14) + 2 * K.T('horn'), np.tile(x_ * .5 + .5, 60)]), 8, 'head', True)); HB = E1[2]
# ============================================================ fur
R0 = np.random.default_rng(7); J = lambda k=.12: 1 + R0.uniform(-k, k); low = lambda a: float(smooth(1.7, 2.9, a)); sm = lambda a, u, v: float(smooth(u, v, a)); arc = lambda n, o: np.linspace(0, np.pi, n) if not o else np.linspace(0, np.pi, n)[:-1] + np.pi / (n - 1) / 2
if AGE == 1:   # a soft collar of down, short and round, longest on the breast; it has only an idea of a mantle
    for i, (t, L_, w, bn) in enumerate(((.10, .150, .040, 'chest'), (.30, .155, .040, 'chest'), (.50, .150, .038, 'neck'), (.68, .135, .036, 'neck'))):
        for a in arc(11, i % 2): p, T, n = K.aim(NL, t, a, .5); d = -T * (1 - .5 * low(a)) + V(0, -.10 - .75 * low(a), 0); lk(p, n, d, L_ * J() * (1 + .25 * low(a)), w, f'm{3 - i}', bn, .16 + .05 * low(a), d + V(0, .25 * (1 - low(a)), 0), .45, thick=.40)
else:          # the mantle stands up in tufts, each one as it likes
    for i, (t, L_, w, bn) in enumerate(((.04, .30, .046, 'chest'), (.22, .31, .046, 'chest'), (.40, .30, .044, 'chest'), (.58, .27, .040, 'neck'), (.75, .22, .036, 'neck'))):
        for a in arc(11, i % 2):
            if i < 2 and 1.9 < a < 2.7: continue
            p, T, n = K.aim(NL, t, a, .5); up = R0.uniform(.10, .42) * sm(a, 2.0, .6); d = -T * (1 - .45 * low(a)) + V(0, -.05 - .55 * low(a), 0); lk(p, n, d, L_ * J(.20) * (1 + .10 * low(a)), w, f'm{min(3, 4 - i)}', bn, .12 + up, d + n * (.20 + 1.1 * up) + V(R0.uniform(-.25, .25), R0.uniform(0, .5) * sm(a, 2.2, .5), 0), .32, thick=.40)
for r, (z0, k, pal) in enumerate(((-.120, 1.12, 'ruff'), (-.040, .95, 'silver'))):   # cheeks
    for i in range(7 - 2 * r):
        u = (i + .5 * r) / 6.4; y = lerp(.045, -.165, u); dx, dy, L_ = [np.interp(u, [0, .35, .7, 1], q) for q in ((.80, 1.0, .82, .34), (.42, -.05, -.62, -1.0), A_((.13, .19, .18, .13), (.18, .26, .25, .18)))]; p, n = K.hit(h(.02, y, z0 - .04 * u), V(1, 0, -.05), .4); lk(p, unit(n + V(0, 0, .8)), V(dx, dy, -.66), L_ * k * J(.08), A_(.034, .031) * k, pal, 'head', .09, V(dx * .42, dy * .8 + .08, -1.), -1., thick=.34)
for x, z, L_, w in A_(((0, -.02, .15, .030), (.034, -.045, .14, .028), (0, -.10, .16, .032), (.050, -.115, .15, .030), (0, -.17, .16, .032), (.055, -.175, .15, .030)), ((0, -.055, .22, .030), (.042, -.055, .20, .028), (.024, -.110, .25, .032), (.066, -.130, .23, .030), (0, -.165, .27, .034), (.045, -.185, .26, .032))):   # a tuft between the nubs, never over the crescent
    p, n = K.hit(h(x, .05, z), V(x * 1.4, 1, 0), .4); lk(p, n, V(x * 1.0, .10, -1), L_ * J(), w, 'crest', 'head', A_(.20, .16), V(x * 2.4, .45, -1), .45, .008, thick=.32, bare=True)
if AGE == 2:
    for k, a_ in enumerate(np.arange(7) / 7 * 6.283): j = (2, 4)[k % 2]; n = unit(O_[j] * np.cos(a_) + ax * np.sin(a_)); rr = HW[j] * np.hypot(np.cos(a_), .56 * np.sin(a_)); lk(E1[j] + n * (rr - .006), n, T_[j] + n * .12, .10 * J(.2), .020, 'crest', 'head', .06, T_[j + 6] + n * .10, -1., 0., thick=.26, bare=True)
else:
    for a_ in np.arange(7) / 7 * 6.283: d = V(np.cos(a_), 0, np.sin(a_)); p, n = K.hit(HB + d * .030 + V(0, .05, 0), V(0, -1, 0), .3); lk(HB + d * .026 - V(0, .010, 0), unit(d + V(0, .4, 0)), V(0, 1, 0) + d * .55, .050, .016, 'crest', 'head', .05, V(0, .6, 0) + d, -1., 0., thick=.30, bare=True)
nb = A_(7, 9)
for i in range(nb):   # along the back
    t = .06 + i * (.90 / (nb - 1)); bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'
    for a in ((0., .55, 1.1) if i % 2 == 0 else (.28, .82)): p, T, n = K.aim(BL, t, a, .5); lk(p, n, T + V(0, -.05 - .22 * a, 0), A_(.130, .20) * J(.15) * (1 - .14 * a), A_(.036, .038), 'back' if a < .7 else 'side', bn, A_(.10, .12 + .10 * R0.uniform(0, 1) * (a < .3)), T + V(0, .16 - .24 * a, 0), .5, thick=.36, bare=a > .7)
for i in range(A_(5, 7)):
    t = .16 + i * A_(.14, .10); bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'
    for a in (np.pi, 2.68): p, T, n = K.aim(BL, t, a, .5); lk(p, n, T + V(0, -.45, 0), A_(.095, .13), .030, 'belly', bn, .08, T + V(0, -.35, 0), .5, .008, thick=.34, bare=True)
for i in range(A_(8, 11)):   # tail: a round brush that ends in a pale flame of fur, bent like the crescent
    m_ = A_(8, 11) - 1; t = .02 + i * (.90 / m_); g = A_(np.interp(i / m_, [0, .4, .8, 1], [.12, .17, .19, .15]), np.interp(i / m_, [0, .4, .8, 1], [.18, .26, .28, .22])); m = 7 if i < m_ - 1 else 5; j = min(94, int(t * 99) + 14)
    for a in arc(m, i % 2): p, T, n = K.aim(TL, t, a, .3); T2 = unit(TL[min(98, j + 4)] - TL[j - 4]); lk(p, n, T, g * J(.10), A_(.036, .040), 'tip' if i > m_ - 3 else 'tail', 'hips' if t < .03 else f'tail{min(4, int(t * 5))}', A_(.20, .17) * (i < m_ - 1), T2 - n * .10 * i / m_, .30, .008)
for i, (bn, o, L_, w) in enumerate((('faR', lerp(f0, f1, .75), .11, .032), ('fbR', f1 + V(0, -.02, -.01), .10, .030), ('fbR', lerp(f1, f2, .4), .09, .027), ('baR', lerp(r0, r1, .45), .13, .036), ('baR', lerp(r0, r1, .78), .12, .034), ('bbR', lerp(r1, r2, .5), .10, .028), ('bcR', r2 + V(0, .02, 0), .085, .024))):
    for x in (0., .6): p, n = K.hit(o, V(x, 0, -1), .3); lk(p, n, V(.03 + .10 * x, -1, -.42), L_ * A_(1., 1.35) * (1 - .22 * x), w, 'leg', bn, .13, V(.03, -1, -.50), .35, .010, thick=.34, bare=True)
if AGE == 1: C_, W_, f_, s2 = ear((.128, .118, -.050), (.236, .315, -.085), .092, (.34, .02, 1.), droop=.16)
else: C_, W_, f_, s2 = ear((.114, .124, -.050), (.226, .400, -.100), .100, (.32, .06, 1.), droop=.05)
for x, L_, k in ((-.62, .46, .20), (-.22, .58, .06), (.20, .54, -.06), (.60, .40, -.20)): lk(C_[1] + s2 * W_[1] * x - f_ * W_[1] * .42 * (1 - abs(x) ** 2.2) + f_ * W_[1] * .20, f_, C_[-1] - C_[1] + s2 * k * .10, L_ * np.linalg.norm(C_[-1] - C_[0]), .017, 'earfur', 'head', .03, C_[-1] - C_[1] - s2 * k * .22, -1., 0.)
grow(9); K.claw(A_(.60, .75))
# ============================================================ paint
NAVY, DEEP, VIO, SIL, CYAN, INK = X('#232b66'), X('#141736'), X('#6a3fc0'), X('#e6eafc'), X('#8af4ff'), X('#0a0c20')
RAMP = dict(m0=['#1c2358', '#2a3380', '#3f42a4', '#5d52bc'], m1=['#1d255c', '#2d378a', '#4848b0', '#7462cc'], m2=['#1f2862', '#313d92', '#5450ba', '#8b78d8'], m3=['#212b68', '#38469c', '#6660c4', '#aa9ce6'], ruff=['#1c2456', '#34439c', '#7a72cc', '#cfc9fb'], silver=['#2b3478', '#6b76cc', '#c6cdf5', '#f4f6ff'], crest=['#262f6e', '#303c8c', '#4148aa', '#7a6cd0'], back=['#1b2252', '#26307a', '#383f9c', '#5a52b8'], side=['#262e6a', '#2b3478', '#343f8c', '#4650a4'], belly=['#343c80', '#4c55a4', '#7078c4', '#a5aae2'], leg=['#1f2760', '#262f72', '#333c8c', '#4a52a6'], tail=['#1d2559', '#2c3684', '#4648ac', '#7061c8'], tip=['#3a3fa0', '#7a6cd4', '#c4bdf6', '#ffffff'], earfur=['#4a3f9c', '#a99fe8', '#eef0ff'])
MY, MR_, MD = A_((.168, .056, .026), (.166, .044, .020))   # the crescent on the brow: the one light it was born with
def crescent(q): x, y = q[:, 0], q[:, 1] - MY; return np.maximum(np.hypot(x, y) - MR_, (MR_ * .88) - np.hypot(x, y - MD))
facefur(h(0, -.012, Z - .03), lambda P, N, q: ((crescent(q) > .010) | (q[:, 2] < .0)) & (q[:, 2] > -.02) & (q[:, 1] < .215) & (q[:, 1] > -.27) & (np.linalg.norm((q - V(0, -.014, Z + .002)) * V(1, 1.5, 1.1), axis=1) > .052),
    lambda P, N, q: np.where((q[:, 1] < 0)[:, None], V(0, -.10, -.40), V(0, .12, -.45)), h(0, -.28, -.04), h(.36, .24, Z + .08), L=(.011, .028), gap=(.0052, A_(.0080, .0084)), width=.18, lift=.035, reach=(.03, .24))
def hard(k, P, sv, N, ed):
    n = len(P); q0 = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .66); em = np.zeros((n, 3)); names = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; nm = names[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if nm in RAMP:
            st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); q = ramp(RAMP[nm], np.clip(T + .06 * (st_ - .5) + .05 * (ax_ - .4), 0, 1)); q = q * (.66 + .34 * smooth(.02, .40, T)[:, None]) * (1 - .18 * (1 - st_) * smooth(1., .6, T))[:, None]; q = mix(q, ramp(RAMP[nm], np.clip(T + .30, 0, 1)), smooth(.84, .98, ax_) * .30 * smooth(.2, .5, T)); q0[z] = q; hm[z] = .0018 * st_
            if AGE == 2 and nm in ('side', 'back', 'leg', 'belly'): Pz = P[z]; ma, mc, mg = moons(np.c_[np.abs(Pz[:, 0]), Pz[:, 1:]], None, None, Pz); q0[z] = mix(q0[z], mc, ma); em[z] = mc[None] * (ma * mg)[:, None]; hm[z] *= 1 - .6 * ma
        elif nm == 'horn':
            q = mix(X('#aab4e0'), SIL, smooth(.05, .55, T)); q = mix(q, X('#7f8ad0'), smooth(.26, .06, T) * .8)
            if AGE == 2: gl = smooth(-.55, -.72, x1) * smooth(.14, .34, T); q = mix(q, VIO, smooth(-.34, -.50, x1) * .7); q = mix(q, CYAN, gl); em[z] = CYAN * (gl * .55)[:, None]
            q0[z] = q; r[z] = .46; hm[z] = -.0008 * smooth(.6, .95, np.cos(T * 60)) * smooth(.60, .20, T)
        elif nm == 'earin': q = mix(X('#5a3aa8'), X('#23235c'), smooth(.55, .05, 1 - ax_)); q = mix(q, X('#2a1c60'), smooth(.45, .0, T)); q0[z] = mix(q, X('#9a88ea'), smooth(.80, .92, ax_) * .7)
        elif nm == 'earout': q0[z] = mix(NAVY, X('#323d8a'), smooth(.1, .8, T)); q0[z] = mix(q0[z], DEEP, smooth(.74, .95, T) * A_(.6, .9))
        else: q0[z] = mix(X('#5a62a4'), X('#c4cbec'), smooth(.1, .7, T)); r[z] = .5
    return q0, hm, r, em
K._hard = hard; MO = []
if AGE == 2:   # six moons on one fine line: the first three have been lit
    AR = catmull([V(0, S * .845, .06), V(0, S * .875, -.09), V(0, S * .885, -.23), V(0, S * .870, -.37), V(0, S * .830, -.50)], 200); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AR, axis=0), axis=1))]
    for i, (cc, sg) in enumerate(((9., 1), (.55, 1), (.0, 1), (-1., 1), (.0, -1), (.55, -1))): o = AR[int(np.argmin(np.abs(al - (.008 + .086 * i))))]; p, n = K.hit(o, V(1, .0, 0), .4); n = unit(sum(K.hit(o + V(0, y_, z_), V(1, .0, 0), .4)[1] for y_ in (-.03, 0, .03) for z_ in (-.03, 0, .03))); MO.append((p, n, unit(n + .9 * unit(V(.669, .12, .743))), .039 if i == 3 else .033, cc, sg))
def moons(A, N, q, P):
    o, hl = np.zeros(len(A)), np.zeros(len(A))
    for i, (p, n, v_, R, cc, sg) in enumerate(MO):
        u = unit(np.cross(V(0, 1, 0), v_)); w = np.cross(v_, u); d = A - p; a, b_ = d @ u * -sg, d @ w; r = np.hypot(a, b_); near = np.abs(d @ n) < .075; on = i in (1, 2, 3); lit = 0. * r if not on else smooth(-.0018, .0018, a - cc * np.sqrt(np.maximum(R * R - b_ * b_, 0))) * smooth(.0010, -.0010, r - R); o = np.maximum(o, np.maximum(lit, smooth(.0046, .0018, np.abs(r - R)) * (.85 if on else .30)) * near); hl = np.maximum(hl, (.8 if on else .0) * np.exp(-np.maximum(r - R, 0) / .016) * near)
    return np.maximum(o, np.clip(hl, 0, 1) * .34), X('#c9f4ff'), .85
muz = lambda A, N, q, P: (smooth(-.012, .012, (-.066 + .030 * smooth(.20, .40, q[:, 2]) - .05 * smooth(.20, .02, q[:, 2])) - q[:, 1]) * smooth(-.02, .06, q[:, 2]), '#cdd4f6', 0.)
lips = lambda A, N, q, P: (smooth(.0052, .0018, np.abs(P[:, 1] - K.my(P)) / H) * smooth(A_(.170, .200), A_(.215, .245), q[:, 2]) * smooth(Z + .01, Z - .03, q[:, 2]) * .85, '#171a40', 0.)
nose = lambda A, N, q, P: (smooth(.0465, .0435, np.linalg.norm((np.c_[q[:, 0], q[:, 1], q[:, 2]] - V(0, -.014, Z + .002)) * V(1, 1.5, 1.1), axis=1)), INK, 0.)
bridge = lambda A, N, q, P: (smooth(.050, .012, np.abs(q[:, 0])) * smooth(.12, .24, q[:, 2]) * smooth(.0, .5, N[:, 1]) * .5, '#4a57b4', 0.)
fmoon = lambda A, N, q, P: (smooth(.0030, -.0030, crescent(q)) * (q[:, 2] > .02) * (N[:, 2] > -.1), '#eafaff', A_(1.0, .7))
fhalo = lambda A, N, q, P: (np.exp(-np.maximum(crescent(q), 0) / .020) * (q[:, 2] > .02) * .55, '#5f8fe8', A_(.45, .30))
sock = lambda A, N, q, P: (smooth(A_(.105, .13), .020, P[:, 1]) * .60, '#8b97ea', 0.)
bib = lambda A, N, q, P: (smooth(.13, .04, np.abs(P[:, 0])) * smooth(L + .02, L + .10, P[:, 2]) * smooth(S * .5, S * .75, P[:, 1]) * (q[:, 2] < .0) * .55, '#a9aee6', 0.)
K.coat('#222a64', '#2c3678', '#4a50a0', 'fur', .050, .95, tone=.16, gap=.30, legs='#1a2050', nose=None, mouthc='#0b0c20', rough=.72, marks=[sock, bib, bridge, muz, fhalo, fmoon, lips, nose] + ([moons] if AGE == 2 else []), sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H - V(0, 0, .12), axis=1) < .46, .018, np.interp(q[:, 1], [.05, .25, .60], [.024, .032, .042])))
skin0 = K._skin
def skin1(P, N): q0, hm, ro, em = skin0(P, N); q = K.hp(P); a = nose(None, None, q, P)[0]; hm = hm * (1 - a); ro = lerp(ro, .34, a); return q0, hm, ro, em
K._skin = skin1
# ============================================================ the power, still small: a breath of shadow at the tail and the feet; later the back begins to burn and a first new moon hangs between the horns
R1 = np.random.default_rng(23); ups = []
for i, u in enumerate(A_((80, 90, 95), (60, 72, 82, 90, 95))):
    bn = f'tail{min(4, int(u / 99 * (len(K.tail) - 1)))}'; T = unit(TL[min(u + 4, 99)] - TL[u - 4]); a_ = i * 2.4; o = unit(np.cross(T, V(1, 0, 0))); q = V(1, 0, 0) * np.sin(a_) + o * np.cos(a_); flame(TL[u] + q * .03, T + q * .36 + V(0, .12, 0), np.cross(T, q), A_(.20, .30) + .05 * np.sin(i * 2.), A_(.046, .054), bn, .45 * (-1) ** i, i * 1.6, False, .2)
for J2, bn in ((K.fr, 'fcR'), (K.bk, 'bcR')):
    for i, (dx, dy, L_, w_) in enumerate(A_(((.050, .055, .17, .028), (-.030, .050, .16, .026)), ((.050, .10, .26, .034), (-.030, .055, .28, .036), (.045, .040, .24, .036)))): flame(J2[2] + V(dx, dy - J2[2][1] + .015, -.03), V(.24 * np.sign(dx + 1e-3), .14 + .20 * (i % 2), -1), V(.4, .9, 0) if i % 2 else V(1, .3, 0), L_, w_, bn, (.45, -.35, .30)[i], i * 2.3 + J2[2][2], True, .3 * (-1) ** i)
if AGE == 2:   # it breaks out here and there: three places on the back, not a fire yet
    for i, (t, a_, L_) in enumerate(((.12, .0, .40), (.16, .55, .34), (.46, .20, .32), (.50, .0, .38), (.80, .35, .34), (.86, .0, .42))): bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'; p, T, n = K.aim(BL, t, a_, .5); flame(p + n * .012, T * 1. + n * .75 + V(0, .15, 0), np.cross(T, n) + n * .35 * np.sin(i * 2.3), L_, .062, bn, -.5 + .20 * np.sin(i * 1.9), i * .8 + a_, a_ > .05, .25 * np.sin(i * 2.7))
parts = [lambda bn, bi, one, S_: night(bn, bi, one, S_, stars=1, cols=('#070819', '#0c0f30', '#1a1c58', '#3a34a0'))]
if AGE == 2:
    MC = K.hc + V(0, .500, -.185) * H; b.bone('orb', 'head', MC); AXm = unit(V(0, .10, 1))
    def seed(D): k = D @ AXm; mar = noise3(D * 1.6 + 5.3, 1.35, 4); q = ramp(['#04040d', '#0a0a22', '#17153f'], np.clip(.15 + 1.5 * (mar - .38), 0, 1)); rim = smooth(.55, .10, k) * smooth(-.35, .0, k); return mix(q, X('#7f8cf0'), rim * .55), X('#6a78ff') * (rim ** 2 * .5)[:, None] + X('#e8f8ff') * (smooth(.20, .03, np.abs(k - .04)) * .85)[:, None]
    def ringlight(x, y): r = np.hypot(x, y); a = smooth(.36, .40, r) * (np.exp(-np.maximum(r - .40, 0) / .10) * .65 + np.exp(-np.maximum(r - .40, 0) / .03) * .5) * smooth(1., .75, r); q = np.ones(x.shape + (1,)) * X('#9fc8ff'); return q, q * .7, a.clip(0, 1)
    parts = [ball('blackmoon', MC, .070, 'orb', seed), disc('corona', MC - AXm * .02, .175, 'orb', ringlight, AXm)] + parts
b.bone('perch', 'root', V(0, 0, 0)); dk.ready()
# ============================================================ pose and the shadow that has a mind of its own
if AGE == 1:   # one paw up, head on one side; the shadow behind it throws its head back and howls
    SHP = dict(root=[0, -.80, 0], hips=[-.10, 0, 0], chest=[-.16, 0, 0], neck=[-.42, 0, 0], head=[-.62, 0, .05], jaw=[.30, 0, 0], tail0=[.35, 0, 0], tail1=[.25, 0, 0])
    parts = [risen(SHP, size=1.36, right=.42, back=.62, fade=(.02, .22), half=(-1.0, 1.0), stars=10, smoke=.55, strong=.93)] + parts
else:          # it stops and looks at you; the shadow has already gone a step further and looks where they are going
    SHP = dict(root=[0, -.62, 0], chest=[-.04, .0, 0], neck=[.10, .0, 0], head=[.10, -.10, 0], jaw=[.10, 0, 0], tail0=[.15, 0, 0])
    parts = [risen(SHP, size=1.34, right=.62, back=.80, fade=(.08, .46), half=(-1.5, 1.5), stars=22, smoke=.8, strong=.94, eyes=(.110, .030, .240, .040, .020))] + parts
extras(parts)
if AGE == 1:
    K.pose = dict(spine=[0, .04, 0], chest=[.02, .06, .02], neck=[-.02, .22, .04], head=[.04, .26, .20]); plant('f', 'R', .02, .01); plant('f', 'L', .10, -.01, .15, .55); plant('b', 'R', .03, .02); plant('b', 'L', -.05, .03); K.pose.update(tail0=[.0, .14, 0], tail1=[-.05, .16, 0], tail2=[-.05, .12, 0])
else:
    K.pose = dict(hips=[0, .02, 0], chest=[.0, .06, 0], neck=[.02, .26, 0], head=[.10, .34, .08]); plant('f', 'R', -.10, -.01); plant('f', 'L', .20, .02, .07, .45); plant('b', 'R', .06, .01); plant('b', 'L', -.16, .02, .02, .30); K.pose.update(tail0=[.05, -.12, 0], tail1=[0, -.14, 0], tail2=[0, -.12, 0])
from wonder import wonder
wonder(K, shed=[smoke_mask(.4, .8)], into='smoke', flow=[smoke_mask(.1, .9, .7)], trace='shadow', heart=(0, S * .85, L * .6), pulse=A_(1.1, 1.3), power='head', reach=A_(.20, .30))
if __name__ == '__main__': K.save(res=A_(.0062, .0068), tris=A_(34000, 40000))
