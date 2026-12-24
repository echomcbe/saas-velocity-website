"""The young ones of NEFELYX: Nefkit (stage 1) and Nefelle (stage 2). One body plan, AGE says which.

The mark that goes through all three: the gold of the twelve hours, and the third eye on the forehead.
Nefkit: a wrinkled kitten, all ears. The hoop of the twelve hours was made for a queen; it hangs from her nape like a hula hoop. Eleven settings are asleep,
one is awake, the first hour, and she has just found it. The third eye is still shut: a tiny closed lid of gold.
Nefelle: legs first, everything else later. Five hours are awake, the hoops keep slipping down to her knees, the third eye opens a crack, and the first four hours
already try to float behind her head, badly.
Power: Nefkit, the one lit hour under her paw. Nefelle, the third eye that opens a crack."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, hero, forge, math
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
AGE = int(os.environ.get('AGE', 1)); ag = lambda a, c: (a, c)[AGE - 1]; M_AGE = ag(0., .55)
G_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'magic_01.py')).read()   # the grown one: her young borrow her tools
def borrow(a, z, *swap):
    i = G_.index(a); s = G_[i:G_.index(z, i)]
    for p, q in swap: assert p in s, p; s = s.replace(p, q)
    exec(compile(s, 'magic_01', 'exec'), globals())
borrow('# Which muscles matter', "GLOW = '#7a5ad0'")
K = Beast(f'magic_01_s{AGE}'); b = K.b; B = b.bone; H = K.H = ag(1.12, 1.00)
g = lambda a, c: np.asarray(lerp(np.asarray(a, float), np.asarray(c, float), M_AGE))   # kitten to queen
GOLD = '#e3a23a'
K.pal('petal', ['#8f5419', '#d08f2e', '#efbd55'], rim='#ffe09a', rib='#8a5015', rough=.60); K.pal('lapis', ['#1d1450', '#2b1f6e', '#43339a'], rim='#e6ae48', rimw=.24, rough=.60); K.pal('seed', ['#9a5c1e', '#dfa038', '#f6cf74'], rough=.60)
K.pal('bud', ['#4a3580', '#6a4d98', '#b57a2a', '#ffdc8e'], rough=.58); K.pal('hour', ['#a8661f', '#e2a43a', '#ffdc86', '#e2a43a', '#a8661f'], rough=.50); K.pal('hoop', ['#8a5015', '#d8972f', '#ffe39a', '#e2a43a', '#a8661f', '#8a5015'], rough=.50)
K.pal('gem', ['#12a0cc', '#3fe4f4', '#e2ffff'], glow=(.75, 1.), rough=.3); K.pal('lumen', ['#38d8f0', '#a8f8ff'], glow=.95, rough=.4); K.pal('glim', ['#f0b040', '#ffe6a0'], glow=.75, rough=.45); K.pal('star', ['#1897c4', '#4fdcee', '#e2ffff'], glow=(.45, .95), rough=.4); K.pal('sleep', ['#120c38', '#2a1f6a', '#4c3c9a'], rough=.35); K.pal('claw', ['#8f7aa8', '#e6d8ee', '#fff6ff'], rough=.5); K.pal('whisk', ['#cdb6e6', '#efe4fa'], rough=.6)

# ------------------------------------------------------------------ skeleton
low_ = lambda y: np.interp(y, [0, .06, .36, 2.], [0, .06, .280, 1.92]) if AGE == 1 else y; D = lambda x, y, z: V(x, low_(y), z)   # short legs: the whole little body sits lower
if AGE == 1:
    HIP, SPI, CHE = D(0, .42, -.24), D(0, .45, -.06), D(0, .44, .11); NK = [D(0, .485, .205), D(0, .545, .250), D(0, .595, .285)]; K.hc = hc = D(0, .730, .350)
    F = [D(.080, .405, .160), D(.112, .260, .120), D(.104, .125, .158), D(.108, .055, .168)]; R_ = [D(.074, .410, -.235), D(.130, .275, -.115), D(.114, .140, -.300), D(.122, .055, -.245)]
    TL = [D(0, .450, -.315), D(0, .505, -.420), D(0, .620, -.490), D(0, .745, -.490), D(0, .825, -.425), D(0, .820, -.350), D(0, .770, -.330)]; TRD = [.052, .042, .034, .027, .021, .018]; NT = 7
else:
    HIP, SPI, CHE = V(0, .900, -.370), V(0, .910, -.080), V(0, .880, .180); NK = [V(0, .885, .320), V(0, .985, .405), V(0, 1.075, .460)]; K.hc = hc = V(0, 1.200, .560)
    F = [V(.082, .830, .300), V(.104, .550, .225), V(.092, .235, .290), V(.094, .072, .300)]; R_ = [V(.074, .880, -.370), V(.116, .600, -.150), V(.100, .310, -.530), V(.102, .070, -.440)]
    TL = [V(0, .930, -.470), V(0, .930, -.640), V(0, .870, -.860), V(0, .830, -1.100), V(0, .900, -1.320), V(0, 1.050, -1.440), V(0, 1.190, -1.420)]; TRD = [.070, .050, .037, .029, .022, .016]; NT = 9
h = K.h; TC = catmull(TL, NT * 4 + 1); TR = PchipInterpolator(np.linspace(0, 1, 6), TRD)(np.linspace(0, 1, len(TC)))
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.12, -.12)); B('jaw', 'head', h(0, -.10, .02)); K.pair('ear', 'head', h(.140, .085, -.045))
for i in range(NT): B(f'tail{i}', f'tail{i-1}' if i else 'hips', TC[i * 4])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, ag(.42, .87), ag(.22, .34), NK, NK[0], [TC[0], TC[len(TC) // 2], TC[-1]]
# ------------------------------------------------------------------ body: a drum on four stumps, or a coat hanger with legs
if AGE == 1:
    b.ell('chest', D(0, .398, .105), [.112, .112, .130], .07); b.ell('chest', D(0, .388, .185), [.074, .082, .062], .05); b.ell('spine', D(0, .362, -.065), [.130, .128, .160], .07); b.ell('hips', D(0, .408, -.225), [.108, .112, .115], .07); b.ell('hips', D(.055, .395, -.255), [.076, .098, .088], .05)
    lr = dict(fa=(.056, .050), fb=(.047, .040), fc=(.040, .040), ba=(.080, .062), bb=(.054, .040), bc=(.040, .041)); pk = (1.02, 1.05); nr = [.110, .086, .080, .082]
else:
    b.ell('chest', [0, .790, .170], [.108, .162, .205], .07, rot(-8)); b.ell('chest', [0, .770, .310], [.074, .125, .085], .06); b.cap('spine', [0, .850, .06], [0, .880, -.28], .090, .080, .09); b.ell('spine', [0, .800, -.05], [.080, .092, .160], .06); b.ell('hips', [0, .865, -.385], [.092, .108, .140], .07); b.ell('hips', [.056, .955, -.300], [.024, .024, .044], .03); b.ell('chest', [.066, .870, .230], [.032, .125, .055], .028, rot(-24, 0, 12)); b.ell('chest', [.056, .960, .175], [.019, .036, .038], .03, rot(-24, 0, 14))
    lr = dict(fa=(.043, .035), fb=(.033, .025), fc=(.0255, .0275), ba=(.070, .045), bb=(.038, .0225), bc=(.0265, .0290)); pk = (1.10, 1.12); nr = [.125, .092, .074, .070]
b.chain(['chest', 'neck', 'neck1'], [CHE + V(0, -.02, .02)] + NK, nr, .07); b.cap('neck1', NK[2], h(0, -.02, -.07), nr[3], .098 * H, .06)
for i in range(len(TC) - 1): b.cap(f'tail{min(NT - 1, i // 4)}', TC[i], TC[i + 1], TR[i], TR[i + 1], .05 if i < 3 else .004)
for n, P in (('f', F), ('b', R_)):
    for i, c in enumerate('abc'): r0, r1 = lr[n + c]; b.cap(n + c + 'R', P[i], P[i + 1], r0, r1, .035 if i == 0 else .022)
    d = P[1] - P[0]; b.ell(n + 'aR', lerp(P[0], P[1], .40) + V(.004, .01, .01 if n == 'f' else .0), [lr[n + 'a'][0] * 1.02, np.linalg.norm(d) * .55, lr[n + 'a'][0] * 1.30], .035, align(d)); d = P[2] - P[1]; b.ell(n + 'bR', lerp(P[1], P[2], .28) + V(.004, 0, .004 if n == 'f' else -.014), [lr[n + 'b'][0] * .98, np.linalg.norm(d) * .36, lr[n + 'b'][0] * 1.15], .022, align(d))
borrow('def paw(bone, j, k)', "paw('fdR'"); paw('fdR', F[3], pk[0]); paw('bdR', R_[3], pk[1])

# ------------------------------------------------------------------ head: cheeks and forehead first, the long royal face comes later
c_, e_ = K._c, K._e; K.nz = float(g(.27, .33))
E3 = lambda bone, a, c, k: e_(bone, g(a[0], c[0]), g(a[1], c[1]), k)
b.cap('neck1', NK[2] + V(0, .010, -.010), h(0, .010, -.130), nr[3] * .95, .112 * H, .08)
E3('head', ((0, .050, -.045), (.205, .172, .198)), ((0, .025, -.065), (.168, .152, .200)), .06); E3('head', ((0, .080, .060), (.150, .098, .128)), ((0, .066, .080), (.128, .086, .138)), .06); E3('head', ((.108, -.062, .078), (.088, .078, .098)), ((.118, -.088, .030), (.056, .064, .105)), .045)
c_('head', g((0, .020, .135), (0, .050, .170)), g((0, -.028, .222), (0, -.018, .282)), .050, .030, .05); E3('head', ((0, -.076, .165), (.078, .050, .076)), ((0, -.070, .200), (.078, .052, .090)), .040); E3('head', ((.036, -.068, .216), (.040, .034, .042)), ((.041, -.068, .262), (.045, .040, .052)), .016); E3('head', ((.0105, -.0285, .247), (.0135, .0100, .016)), ((.0120, -.0215, .306), (.0150, .0110, .018)), .008); E3('head', ((0, -.0400, .247), (.0090, .0120, .015)), ((0, -.0345, .305), (.0100, .0135, .017)), .010)
E3('jaw', ((0, -.120, .060), (.092, .038, .112)), ((0, -.124, .075), (.088, .040, .130)), .05); E3('jaw', ((0, -.122, .195), (.034, .028, .030)), ((0, -.126, .247), (.033, .032, .031)), .020)
n0 = len(b.p); MW = ag(.066, .092); K.mouth(float(g(-.100, -.105)), .10, float(g(.21, .27)), .0022, MW, 5., ag(-.012, -.018)); my0 = K.my; K.my = lambda P: my0(np.c_[np.clip(P[:, 0], -MW * H, MW * H), P[:, 1:]]) - 4. * np.maximum(np.abs(P[:, 0]) - MW * H, 0); b.p[n0:] = [(*q[:-2], .0045 * H, q[-1]) for q in b.p[n0:]]
b.cut('head', h(*g((.0145, -.036, .268), (.0165, -.030, .334))), np.array([.0050, .0036, .010]) * H, .004 * H, rot(0, -24, -28))
borrow('def ear(P, prof', 'EAR = ear(', ("b.slab('head'", "b.slab('earR'"), ("b.cap('head'", "b.cap('earR'"))
EAR = ear(ag([(.140, .085, -.045), (.196, .210, -.060), (.262, .355, -.080), (.312, .490, -.090), (.338, .595, -.080)], [(.132, .075, -.040), (.182, .215, -.055), (.248, .390, -.080), (.302, .545, -.090), (.334, .665, -.075)]), ag(([0, .10, .28, .55, .80, .93, 1], [.66, .92, 1., .90, .60, .28, .02]), ([0, .10, .28, .55, .80, .93, 1], [.74, .95, 1., .80, .47, .20, .02])), ag(.186, .164), (.34, .02, 1.))
# eyes
EA, EL, EZ, ET = V(*g((.106, .010, .170), (.114, .034, .190))), g((.52, .06, .86), (.56, .10, .82)), float(g(.081, .074)), float(g(1.5, 4.))
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_)
ez = EZ * H; pf = h(*EA) - ed * .010 * H; b.slab('head', pf - ed * .016 * H, pf + ed * .20 * H, 1.20 * ez, 1.20 * ez, ev, ag(.77, .74), ag(.042, .024) * H, -1); b.ell('head', pf - ed * .07 * H, [1.5 * ez, 1.02 * ez, .07 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [tuple(q) for q in ag([(-1.02, -.16), (-.74, .46), (-.10, .86), (.56, .80), (1.04, .26), (.94, -.24), (.48, -.64), (-.14, -.76), (-.76, -.56)], [(-1.10, -.30), (-.72, .30), (-.08, .70), (.54, .70), (1.18, .38), (.96, -.06), (.46, -.48), (-.14, -.64), (-.76, -.52)])]
BALL = lambda x, y: (-.080 + .07 * np.sqrt(np.clip(1 - (x / 1.5) ** 2 - (y / 1.02) ** 2, .02, 1))) * H
on_eye = lambda x, y: h(*EA) + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .085, ag([.0020, .0050, .0070, .0072, .0064, .0046, .0020], [.0020, .0052, .0076, .0080, .0070, .0050, .0020])), ([ALM[4], *ALM[5:], ALM[0]], .110, [.0018, .0042, .0060, .0062, .0054, .0038, .0018])):
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 17)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 7), rad) * H
    for i in range(16): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .007 * H)
IR, PU = ((.02, .03, .84), (.44, .54)) if AGE == 1 else ((.04, .02, .76), (.30, .56))
K.decal(tuple(EA), tuple(EL), EZ, ALM, tilt=ET, lid=0, paint=dict(top='#0a5f96', low='#7dfcf0', pupil='#0a0620', lash='#0b0620', slit=PU[0], tall=PU[1], iris=IR, edge=.10, glow=.50))
from eyes import alive
hero_paint = hero.eye_paint
def eye_paint(x, y, shape, **k): c, e = hero_paint(x, y, shape, **k); return alive(c, e, x, y, iris=IR, pupil=PU, edge=.10)
hero.eye_paint = eye_paint
borrow('def seat_eyes(iris', 'K.nline = catmull(', ('_ = 0', '_ = 0')) if False else borrow('def seat_eyes(iris', 'K.nline = catmull(')
K.nline = catmull([V(*CHE)] + NK + [hc], 80); K.freeze()
borrow('# ------------------------------------------------------------------ softer skin over big bends', '# ------------------------------------------------------------------ pose: a real'); borrow('BN = lambda:', 'nm_ = [q[0]')
nm_ = [q[0] for q in b.bones]; ix = {q: i for i, q in enumerate(nm_)}; pr_ = lambda q, c: ix[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in ix else ix[q]

# ------------------------------------------------------------------ wrinkles: she has more skin than cat
borrow('def walk(p, d, dist', 'for i in range(6): z = .225'); sk_src = 'def sk(az, y'; borrow(sk_src, 'gp = sk(0, .122)')
gp = sk(0, float(g(.128, .122))); fold = lambda bone, pts, r, up=.30, k=.016: cord(bone, [D(*p) for p in pts], r, up, k)
az_ = lambda pts: [sk(*p) for p in pts]
def bow(bone, pts, r, up=.32, k=.014):
    """A fold right across the middle line: laid as one half, its mirror image closes it."""
    C = catmull(onskin(catmull(onskin(pts), 9)), 13); C[0, 0] = 0; N = grads(K.base, C); q = np.interp(np.linspace(0, 1, 13), [0, .7, 1], [1., .8, .30]) * r; C = C - N * (q * (1 - up))[:, None]
    for i in range(12): b.cap(bone, C[i], C[i + 1], q[i], q[i + 1], k)
if AGE == 1:
    for i, (y0, y1, a1) in enumerate(((.172, .150, 30), (.200, .186, 34), (.226, .220, 36))): bow('head', az_([(0, y0), (a1 * .5, y0 + .006), (a1, y1)]), .0125 - .0012 * i)
    for j, (t, r) in enumerate(((.42, .017), (.58, .016), (.73, .014))):   # neck rolls, like a scarf of skin
        o = K.nline[int(t * 79)]; T = unit(K.nline[int(t * 79) + 2] - K.nline[int(t * 79) - 2]); U = unit(np.cross(T, V(1, 0, 0))); U = U if U[1] > 0 else -U; bow('neck' if j else 'chest', [K.hit(o, U * np.cos(a) + V(np.sin(a), 0, 0), .4)[0] for a in np.linspace(0, 2.7, 7)], r, .36, .016)
    for i in range(3): fold('faR', [(.125 - .004 * i, .335 - .034 * i, .215 - .004 * i), (.150, .322 - .034 * i, .165), (.130, .330 - .034 * i, .105)], .0115, .35)
    for i in range(3): fold('baR', [(.10, .375 - .036 * i, -.125 + .006 * i), (.150, .350 - .036 * i, -.170), (.140, .345 - .034 * i, -.250)], .0120, .35)
    for i in range(2): fold('fbR', [(.110, .160 - .026 * i, .200), (.146, .154 - .026 * i, .160), (.110, .158 - .026 * i, .118)], .0090, .35); fold('bcR', [(.110, .150 - .026 * i, -.245), (.150, .144 - .026 * i, -.285), (.112, .150 - .026 * i, -.325)], .0090, .35)
    for i in range(3): fold('spine' if i else 'chest', [(.03, .490 - .004 * i, .045 - .085 * i), (.115, .420, .035 - .085 * i), (.128, .345, .040 - .085 * i)], .0105, .28, .018)
else:
    for i in range(5): z = .200 - .058 * i; fold('chest' if i < 3 else 'spine', [K.hit(V(0, .82, z - .06 * (a - 1.)), V(np.sin(a), np.cos(a), 0))[0] for a in np.linspace(1.05, 2.10 - .05 * i, 6)], .0105, .24, .02)
    for i, (y0, a1) in enumerate(((.176, 26), (.200, 30))): bow('head', az_([(0, y0), (a1 * .5, y0 + .004), (a1, y0 - .012)]), .0085)
    for j, t in enumerate((.50, .63)): o = K.nline[int(t * 79)]; T = unit(K.nline[int(t * 79) + 2] - K.nline[int(t * 79) - 2]); U = unit(np.cross(T, V(1, 0, 0))); U = U if U[1] > 0 else -U; bow('neck', [K.hit(o, U * np.cos(a) + V(np.sin(a), 0, 0), .4)[0] for a in np.linspace(0, 2.6, 7)], .0100, .32, .014)
    for i in range(3): fold('faR', [(.115, .640 - .030 * i, .285), (.146, .628 - .030 * i, .245), (.120, .634 - .030 * i, .200)], .0080, .35)
    fold('chest', [(.062, .955, .205), (.090, .870, .255), (.100, .790, .310)], .012, .4)
K.freeze(); borrow('PW = PchipInterpolator(', '# the broad collar')

# ------------------------------------------------------------------ the gold of the hours
def hoop(c, ax, R, w, th, bone, n=96, lobes=12, lo=.16):
    """A gold band with twelve soft lobes, thick in the middle, thin at its edges. c: centre, w: half width along the axis, th: half thickness."""
    c, ax = V(*c), unit(V(*ax)); u = unit(np.cross(ax, V(1, 0, 0))); u = u if u[1] < 0 else -u; w_ = V(1, 0, 0); a = np.linspace(0, 2 * pi, n, endpoint=False); q = np.linspace(0, 2 * pi, 12, endpoint=False); k = 1 + lo * np.cos(lobes * a)
    v = np.array([c + (u * np.cos(x) + w_ * np.sin(x)) * (R + th * np.cos(q)[:, None]) + ax * (w * k_ * np.sign(np.sin(q)) * np.abs(np.sin(q)) ** .8)[:, None] for x, k_ in zip(a, k)]).reshape(-1, 3); m = 12
    f = np.array([t for i in range(n) for j in range(m) for t in ([i * m + j, (i + 1) % n * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) % n * m + j, (i + 1) % n * m + (j + 1) % m])]); fn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if fn @ (v[f[0]].mean(0) - (c + u * R)) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.tile(.5 + .5 * np.cos(q), n) * .999 + 2 * K.T('hoop'), np.full(len(v), .3)]), 8, bone, False)); return lambda x, out=0.: c + (u * np.cos(x) + w_ * np.sin(x)) * (R + out)
pi = np.pi
def hours(at, th, r, lit, bone, off=0.):
    """The twelve settings of a hoop, asleep (dark lapis) or awake (starlight)."""
    for i in range(12):
        p, o = at(2 * pi * i / 12 + off, th), unit(at(2 * pi * i / 12 + off, 1.) - at(2 * pi * i / 12 + off, 0.)); R9 = align(o); on = i in lit
        K.ball(p, 1., 'star' if on else 'sleep', bone, False, sq=(r * (ag(1.55, 1.2) if on else 1), r * .62, r * (ag(1.55, 1.2) if on else 1)), R=R9)
borrow('def strip(P, th', 'for r_, th, pal, n in ((.690'); rl = np.random.default_rng(5)
def lash_line():   # the third eye
    gn = unit(grads(K.base, gp[None])[0] * V(0, 1, 1)); return gn, unit(V(0, 1, 0) - gn * gn[1])
gn, gu = lash_line(); GR = np.stack([V(1, 0, 0), gu, gn], 1)
if AGE == 1:
    B('hoop', 'neck', D(0, .575, .190)); hd = unit(V(0, -.76, .65)); HR = .218; HC = D(0, .600, .165) + hd * HR; hax = unit(np.cross(hd, V(1, 0, 0))); at = hoop(HC, hax, HR, .0250, .0115, 'hoop'); hours(at, .0100, .0125, (1,), 'hoop'); STAR = at(2 * pi / 12, .014)
    POW, PB = STAR, 'hoop'
    B('veil0', 'hoop', STAR)
    for i in range(9): k = i / 8; grain(STAR + V(rl.normal() * .030 + .02, .03 + .20 * k, .03 + rl.normal() * .025), .0052 * (1 - .55 * k), 'lumen' if i % 3 else 'glim', 'veil0')
else:
    B('hoop', 'neck', NK[0]); hd = unit(V(0, -.72, .69)); HR = .150; HC = V(0, 1.005, .275) + hd * HR; hax = unit(np.cross(hd, V(1, 0, 0))); at = hoop(HC, hax, HR, .0185, .0085, 'hoop'); hours(at, .0075, .0092, (0, 1, 2, 11, 10), 'hoop')
    for bone, par_, c, d, R, lit in (('hoopb', 'fcR', lerp(F[1], F[2], .93), F[2] - F[1], .052, (0, 3)), ('hoopc', 'fbL', lerp(F[1], F[2], .42) * V(-1, 1, 1), (F[2] - F[1]) * V(-1, 1, 1) + V(0, 0, .12), .056, (11,)), ('hoopd', 'fcL', lerp(F[2], F[3], .55) * V(-1, 1, 1), V(0, 1, .22), .054, ())): B(bone, par_, c); d = V(0, *unit(V(*d))[1:]); a2 = hoop(c, d, R, .0125, .0062, bone, 72); hours(a2, .0055, .0062, lit, bone)
    POW, PB = gp + gn * .012, 'head'
if AGE == 1:   # shut: a small swelling with a closed golden lash line
    b.ell('head', gp - gn * .010, [.021 * H, .032 * H, .016], .012, GR)
else:
    K.ball(gp - gn * .001, 1., 'gem', 'head', False, sq=(.0105, .0250, .0110), R=GR)
    for a, L_, w_ in ((0, .058, .0095), (52, .046, .0085), (128, .040, .0080), (180, .050, .0085)): r = np.radians(a); d = gu * np.cos(r) + V(np.sin(r) if a % 180 else 0, 0, 0); hug(onskin([gp + d * .012 * (1.6 if a % 180 == 0 else 1.1)])[0] * (V(0, 1, 1) if a % 180 == 0 else 1), d, L_, w_, 'head', 'petal', .002, .008, .0010)
    ax = unit(NK[1] - NK[0]); ub = V(0, ax[2], -ax[1]); C0 = NK[0] + ax * .055   # the first row of the collar comes through, like milk teeth
    for i in range(11): a = pi * (i + .5) / 11; rd = ub * np.cos(a) + V(np.sin(a), 0, 0); p, n = K.hit(C0, rd, .4); hug(p, -ax + rd * .4, .050 * (.8 + .4 * i / 10), .0125, 'neck', 'seed', .0025, .0120)
    # four hours that try to float
    B('hours', 'neck', NK[0]); hn = unit(V(0, .17, .98)); hu = unit(V(0, .98, -.17)); HCC = V(0, 1.285, .300)
    borrow('def seg(c, u, w, R0', 'HZ = float(')
    for i, (a, dr, tw, sg) in enumerate(((.12, .0, .0, 1), (.70, .02, .35, 1), (-.52, .035, -.25, 1), (1.45, -.04, .9, 1))): B(f'orb{i}', 'hours', HCC + hu * np.cos(a) * .40 + V(np.sin(a), 0, 0) * .40); o = HCC + hu * np.cos(a) * (.40 + dr) + V(np.sin(a), 0, 0) * (.40 + dr); u2 = hu * np.cos(a + tw) + V(np.sin(a + tw), 0, 0); w2 = V(np.cos(a + tw), 0, 0) - hu * np.sin(a + tw); seg(o - u2 * .26, u2, w2, .26, -.30, .30, .030 - .003 * i, 'hour', f'orb{i}', False); K.ball(o + u2 * .016 + hn * .012, .0085, 'star', f'orb{i}', False)
# tail tip: a shut lotus bud
tp, tt = TC[-1], unit(TC[-1] - TC[-3]); TB = f'tail{NT-1}'; k = ag(.80, 1.); K.hard2([tp - tt * .035 * k, tp + tt * .010 * k, tp + tt * .050 * k, tp + tt * .098 * k], np.array([TRD[-1] / k * .92, .0235, .0205, .0008]) * k, 'bud', TB, False, n=18, seg=14, up=(1, 0, .001)); K.claw(ag(.10, .16))
for i, (x, y, z, dy, L_) in enumerate(((.052, -.058, .24, .10, .24), (.060, -.070, .235, -.06, .26), (.056, -.082, .235, -.24, .22))): p, n = K.hit(h(x * .6, y, float(g(z - .05, z))), V(.8, 0, .6), .3); d = unit(V(1., dy, .18)); K.hard2([p - n * .004, p + d * L_ * .33 * H * .7, p + d * L_ * .7 * H * .7 - V(0, .010, .02), p + d * L_ * H * .7 - V(0, .036, .05)], [.0019, .0017, .0012, .0004], 'whisk', 'head', n=12, seg=5)

# ------------------------------------------------------------------ pose
PAR, AT = BN()
def ik(a, b_, c, tgt, pole):
    """Shoulder, elbow, wrist: bring the wrist to a place, the elbow towards the pole."""
    A = where(a); W0 = world(PAR[a]); l1, l2 = np.linalg.norm(AT[b_] - AT[a]), np.linalg.norm(AT[c] - AT[b_]); d = V(*tgt) - A; L_ = min(np.linalg.norm(d), (l1 + l2) * .995); d = unit(d); x = (l1 * l1 - l2 * l2 + L_ * L_) / (2 * L_); e = V(*pole) - d * (V(*pole) @ d); E = A + d * x + unit(e) * np.sqrt(max(0, l1 * l1 - x * x)); put(a, between(W0 @ (AT[b_] - AT[a]), E - A) @ W0); W1 = world(a); put(b_, between(W1 @ (AT[c] - AT[b_]), A + d * L_ - E) @ W1)
if AGE == 1:
    turn('neck', 4, 4); turn('neck1', 2, 8); turn('head', -8, 20, -13); turn('jaw', -10, 20, -13); K.pose['hoop'] = [0, 0, .05]; Wd['hoop'] = world('neck') @ rot(0, 0, 3)
    sp = where('hoop') + world('hoop') @ (STAR - AT['hoop']); print('star', sp.round(3)); ik('faR', 'fbR', 'fcR', sp + V(.026, .074, -.038), (.5, -.3, -.8)); turn('fcR', 62, 0); turn('fdR', 34, 0)
    K.pose['earL'] = [0, -.30, .22]; K.pose['tail2'] = [0, .30, 0]
else:
    turn('neck', -2, 7); turn('neck1', -6, 16); turn('head', -15, 27, -6); turn('jaw', -17, 27, -6)
    ik('faR', 'fbR', 'fcR', where('faR') + V(.020, -.250, .300), (.2, .2, -1.)); turn('fcR', -26, 0); turn('fdR', -50, 0)
    turn('faL', -7); turn('fbL', 1); turn('fcL', 0); turn('fdL', 0); K.pose['earL'] = [0, -.45, .12]; K.pose['tail3'] = [0, .35, 0]; K.pose['tail5'] = [0, .35, 0]

# ------------------------------------------------------------------ skin
borrow('def edge(d, w, s=.0018)', 'TT = np.linspace(0, 1, 200)'); borrow('EC, ER, EF = [catmull', 'def stroke(col'); borrow('def stroke(col', 'def belly(A, N)'); GOLDL = '#e3a23a'; ec = lambda x, y: (lambda q: (float(np.degrees(np.arctan2(q[0], q[2] - .05))), float(q[1])))(EA + (eu * x + ev * y) * EZ)
def belly(A, N): x, y, z = A.T; q = y / K.S; dn = smooth(.10, .85, -N[:, 1] + .12 * (noise3(A, 6., 2) - .5)) * .95; fr = smooth(.40, 1., N[:, 2]) * (z > K.L * .55) * smooth(1.45, 1.10, q) * .55; return np.clip(np.maximum(dn, fr), 0, 1) * smooth(.14, .40, q)
def m_nose(A, N, q, P): y0 = float(g(.0085, 0.)); y, z0 = q[:, 1] + y0, float(g(.232, .285)); w = .0245 * np.clip((y + .0510) / .030, 0, 1) ** .62; return smooth(.0016, -.0016, np.abs(q[:, 0]) - w) * smooth(-.0085, -.0125, y) * (q[:, 2] > z0), '#b0607c', 0.
def m_socks(A, N, q, P): return smooth(.42, .12, A[:, 1] / K.S) * .80, '#21164a', 0.
def m_pink(A, N, q, P): t, u, v, F_ = earpos(A); return (q[:, 1] > .12) * smooth(.30, .95, t) * smooth(.30, -.20, (N * F_).sum(1)) * .30, '#8a5a9c', 0.
def m_earin(A, N, q, P):   # where the shell looks forward it is pink, fading out softly at root and tip
    t, u, v, F_ = earpos(A); ins = (q[:, 1] > .06) * smooth(.02, .36, t) * smooth(1.01, .90, t) * smooth(.95, .84, np.abs(u)) * smooth(-.05, .40, (N * F_).sum(1)); return ins, ramp(['#4a2658', '#9c5a86', '#d49aa6', '#e9bdb4'], np.clip(.05 + .55 * np.abs(u) + .50 * t, 0, 1)), 0.
mz = float(g(.225, .270))
MK = [m_socks, m_pink, K.m_head('#a585c4', (.034, -.078, mz), (.085, .062, .085), .5), K.m_head('#8f70ae', (0, -.13, mz - .05), (.09, .05, .10), .5), K.m_head('#24174a', (.105, .004, .200), (.130, .098, .10), ag(.24, .50)), K.m_head('#c79ac0', (.120, -.075, .155), (.055, .040, .07), .6), m_earin, m_earveins, m_nose]
if AGE == 1:
    L9 = [gp + V(np.sin(a) * .0165 * 1., 0, 0) * H + gu * (-.004 + .0105 * np.cos(a) - .010) * H for a in np.linspace(-1.35, 1.35, 9)]; LL = catmull(onskin([gp + V(.0165 * H * x, 0, 0) - gu * .0075 * H * np.sqrt(max(0, 1 - x * x)) for x in np.linspace(0, 1, 7)]), 60); MK += [stroke(GOLDL, LL, .0032, [1, 1, .8, .3], .10)] + [stroke(GOLDL, [LL[j], LL[j] - gu * .008 * H + V(.0040 * x, 0, 0), LL[j] - gu * .014 * H + V(.0075 * x, 0, 0)], .0021, [1, .7, .1], .10) for j, x in ((0, 0), (28, 1), (50, 2))]
else:
    MK += [m_earrim, stroke('#0c0722', [sk(*ec(*p)) for p in ((1.10, .42), (1.42, .50), (1.78, .54))], .0070, [1, .7, .05]), stroke(GOLDL, [sk(*ec(*p)) for p in ((.55, 1.36), (1.00, 1.26), (1.50, .98))], .0045, [.05, 1, .05]), stroke(GOLDL, [sk(0, y) for y in (.080, .050, .018)], .0038, [.05, 1, .05]), stroke(GOLDL, [sk(*ec(*p)) for p in ((.40, -1.10), (.95, -1.26), (1.45, -1.30))], .0042, [.05, 1, .05])]
K.coat(ag('#4d3b86', '#322560'), ag('#7b62b4', '#574493'), ag('#d3a6c8', '#b990ba'), 'soft', .05, .8, under=belly, marks=MK, nose=None, mouthc='#2a0f2c', tone=.24, rough=.66)
CR = []; borrow('def crease(C, w, dp', 'for i in range(4): crease(S_(')
if AGE == 1:
    for i in range(3): crease(az_([(0, .186 + .026 * i), (16, .190 + .026 * i), (33, .170 + .032 * i)]), .0045, .0030, .30)
    crease(az_([ec(-.75, -.86), ec(.0, -1.05), ec(.85, -.80)]), .0045, .0018); crease(az_([(24, -.050), (36, -.066), (44, -.088)]), .0050, .0022); crease(az_([(58, -.085), (74, -.104), (92, -.110)]), .0060, .0026)
else: crease(az_([(0, .188), (14, .191), (28, .180)]), .0045, .0024); crease(az_([ec(-.75, -.82), ec(.0, -1.00), ec(.85, -.76)]), .0045, .0016); crease(az_([(60, -.080), (74, -.100), (90, -.108)]), .0060, .0024)
base_skin = K._skin; pose_ = {n: (world(n), where(n), AT[n]) for n in nm_}
def lamp(P, N):
    """The light of the awake hour on fur-less skin, where it really falls: measured in the pose."""
    w = _soft(K.base, P.astype(float), len(nm_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in nm_])); Q, M = np.zeros(P.shape), np.zeros(P.shape)
    for i, n in enumerate(nm_): R9, o, a = pose_[n]; Q += w[:, i:i + 1] * ((P - a) @ R9.T + o); M += w[:, i:i + 1] * (N @ R9.T)
    S9 = sp if AGE == 1 else where('head') + world('head') @ (gp + gn * .03 - AT['head']); d = S9 - Q; l = np.linalg.norm(d, axis=1) + 1e-6; return np.clip((M * d).sum(1) / l * .85 + .15, 0, 1) * np.exp(-np.clip(l - .02, 0, None) / ag(.10, .055))
def skin(P, N):
    N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; N0 = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; c, hm, ro, em = base_skin(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); dk = np.zeros(len(P))
    for T_, pr, w, dp, dark in CR: d, j = T_.query(A, workers=-1, distance_upper_bound=w * 4); m = np.isfinite(d); x = np.exp(-(d[m] / w) ** 2) * pr[np.minimum(j[m], 299)]; hm[m] -= dp * x; dk[m] = np.maximum(dk[m], dark * x)
    E9 = 2.2e-3; cav = np.clip((field(K.base, P + N0 * .014) / .014 - .62) * -1.9, 0, 1); dk = np.maximum(dk, cav * .45)   # colour gathers in the folds
    t, u, v, F_ = earpos(A); thr = (q[:, 1] > .12) * smooth(.10, .5, t) * smooth(1.02, .55, np.abs(u)); em = np.clip(np.asarray(em) + hexc('#ff7fa0') * (thr * .13)[:, None] + hexc('#35c6e6') * (lamp(P, N0) * ag(.62, .36))[:, None], 0, 1)
    return c * (1 - dk)[:, None], hm, ro, em
K._skin = skin; K.shade = (.50, .44, .74)
from wonder import wonder
wonder(K, colors=['#1c0f45', '#e2a43a', '#7df0ff'], trace='light', power=tuple(float(q) for q in POW), reach=ag(.085, .075))
