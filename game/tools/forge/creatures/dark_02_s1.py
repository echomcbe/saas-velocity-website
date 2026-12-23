"""DARK 2, the young ones of Rubistrelle. AGE 1: RUBIP, a furry plum with ears bigger than its head, wrapped in its wings like a baby in a napkin. AGE 2: RUBISTRIN, the cloak drags behind it, the collar will only stand up on one side (dark_02_s2.py runs this file with AGE = 2).
Power: a rough red stone on the breast that is only warm yet; in the half-grown one one side of it is cut already and the first light runs up into the fur.
MARK       The heart goes through all three ages: a rough stone, a half-cut one, the ruby with all its facets.
SHAPE      A plum, two sails of ears, a napkin with a crooked tip, ten toes. Then a thin young host in a cloak that was bought to grow into.
COLOUR     The night violet and wine of the grown one, warmer and dustier; the only light is the stone and what falls on fur and cloth from it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = 1
os.environ['STAGE'] = str(AGE)
from plans import *
import plans, hero, kit
from darkkit import *
import darkkit as dk
from eyes import alive
from fairykit import borrow
GLOW = '#c03050'; ID = f'dark_02_s{AGE}'; A_ = lambda one, two: one if AGE == 1 else two; T1 = AGE == 1
class Bat(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e
_ep = hero.eye_paint; borrow(globals(), 'dark_02', 'eye_paint', 'bigear', 'nleaf'); hero.eye_paint = eye_paint
K = use(Bat(ID)); b = K.b; K.alive = .10; K.shade = (.50, .38, .56); K.orn = 1.; plans.STAGE = 3
# ============================================================ body
H, hc, OC = A_((.88, V(0, .610, .050), V(0, .318, .236)), (.78, V(0, 1.150, .120), V(0, .800, .158))); K.H, K.hc = H, hc; B = b.bone; c, e, h = K._c, K._e, K.h
YH, YS, YCh, YN = A_((.20, .27, .34, .47), (.56, .66, .78, .95)); K.S, K.L = YCh, .25
B('root', None, [0, 0, 0]); B('hips', 'root', [0, YH, -.02]); B('spine', 'hips', [0, YS, -.01]); B('chest', 'spine', [0, YCh, .0]); B('neck', 'chest', [0, YN, .03]); B('head', 'neck', hc + V(0, -.12, -.08) * H); B('jaw', 'head', hc + V(0, -.08, .02) * H); B('orb', 'chest', OC); K.nk = [V(0, YN, .03), hc - V(0, .06, .03)]; K.nb = K.nk[0]
if T1:   # one round plum: belly, breast and head run into each other
    b.ell('spine', [0, .275, -.005], [.218, .205, .205], .10); b.ell('hips', [0, .215, -.030], [.200, .155, .185], .10); b.ell('chest', [0, .360, .015], [.190, .150, .185], .10); b.cap('neck', [0, .40, .02], [0, .52, .035], .150, .140, .12)
    h0, h1, h2, h3 = V(.085, .150, .02), V(.105, .100, .070), V(.105, .046, .060), V(.108, .030, .100)
else:    # a narrow young host on thin legs
    b.ell('chest', [0, .800, .005], [.138, .150, .130], .08); b.ell('spine', [0, .680, -.005], [.118, .130, .112], .08); b.ell('hips', [0, .575, -.020], [.118, .098, .110], .07); b.chain(['neck', 'neck'], [V(0, .90, .02), V(0, 1.00, .055), V(0, 1.07, .08)], [.105, .092, .092], .07); b.ell('chest', [.085, .885, -.010], [.070, .058, .078], .06)
    h0, h1, h2, h3 = V(.070, .555, .0), V(.098, .330, .075), V(.092, .085, .0), V(.096, .040, .055)
K.pair('ba', 'hips', h0); K.pair('bb', 'ba', h1); K.pair('bc', 'bb', h2); fk = A_(1.0, 1.15)
b.cap('baR', h0, h1, A_(.062, .060), A_(.042, .034), .05); b.cap('bbR', h1, h2, A_(.040, .030), A_(.030, .021), .03); b.ell('bcR', lerp(h2, h3, .4), V(.033, .026, .046) * fk, .02)
for i, a in enumerate(np.radians([-34, -12, 10, 33])): d = V(np.sin(a + .12), -.12, np.cos(a + .12)); p = h3 + V(np.sin(a) * .030, -.004, .006) * fk; q = p + unit(d) * (.040, .048, .048, .040)[i] * fk; q[1] = .016; b.cap('bcR', p, q, .0155 * fk, .0125 * fk, .008); K.claws.append(('bcR', q + V(0, .002, .004), unit(d + V(0, -.5, 0)), .55 * fk))
A, E, W = A_((V(.165, .415, -.020), V(.245, .300, -.030), V(.205, .375, .125)), (V(.120, .895, -.015), V(.215, .700, -.045), V(.165, .860, .125))); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W)
if not T1: b.cap('waR', A, E, .040, .025, .05); b.cap('wbR', E, W, .023, .017, .03); b.ell('wcR', W, [.024, .026, .024], .02)
# ============================================================ head: a round skull with the same small pretty snout, only everything round it is bigger
e('head', (0, A_(.060, .048), -.045), A_((.208, .204, .206), (.186, .184, .200)), .06); e('head', (0, .115, .062), A_((.150, .100, .110), (.134, .094, .106)), .06); e('head', (A_(.122, .114), -.050, .050), A_((.092, .092, .112), (.078, .088, .108)), .06); e('head', (0, -.040, .170), (.074, .066, .100), .055); e('head', (.030, -.060, .236), (.036, .036, .044), .022); e('head', (0, -.018, .266), (.031, .030, .028), .018)
e('jaw', (0, -.112, .060), (.088, .050, .110), .05); e('jaw', (0, -.112, .190), (.040, .030, .058), .035)
b.cut('head', h(.114, .030, .222), V(.064, .060, .040) * H, .024 * H); b.cut('head', h(.0165, -.024, .290), V(.0085, .0115, .020) * H, .004 * H, rot(0, 20, 24)); b.cut('head', h(0, -.062, .285), V(.0030, .030, .030) * H, .006 * H)
b.cut('jaw', h(0, -.094, .190), V(.060, .0040, .100) * H, .006 * H, rot(-12)); K.my = lambda P: K.hc[1] - .094 * H - np.tan(np.radians(-12)) * (P[:, 2] - K.hc[2] - .190 * H)
EYES['host'] = [(-1.00, .00), (-.84, .40), (-.32, .70), (.32, .74), (.88, .42), (1.04, -.10), (.70, -.64), (-.02, -.82), (-.70, -.54)]
K.look('host', at=(A_(.112, .108), .012, .165), look=(.48, .02, .87), size=A_(.142, .124), top='#4a0a20', low='#d03450', tilt=0, slit=A_(.56, .52), tall=A_(.64, .60), iris=(.02, -.04, .88), glow=.30, white='#1c1020', lid=.016, lash='#21102a', pupil='#14040c')
K.freeze(); BODY = K.base
# ============================================================ colours
K.pal('claw', ['#4a3444', '#8b7580', '#d9ccd0'], rough=.5); K.pal('fang', ['#d8c6c0', '#fff6ee'], rough=.4); K.pal('leafnose', ['#3c2438', '#6a4664', '#94688a'], rim='#b892aa', rib='#4c2c46', rimw=.10); K.pal('shoe', ['#7c5670', '#a07c96'])
K.pal('earin', ['#3a1020', '#8a344e', '#c0687a', '#a04a64', '#5a2438'], rings=9, rim='#33182a', rib='#5e1c38', rimw=.07); K.pal('earout', ['#21162a', '#2e1e3a', '#3c2548'], rim='#6a2a4c', rimw=.08)
K.pal('fluff', ['#20142a', '#36203f', '#5a3860'], rim='#7a5480', barbs=.45, rimw=.05); K.pal('breast', ['#2a182e', '#4c2e48', '#8a5e7c'], rim='#a87e98', barbs=.45, rimw=.05); K.pal('red', ['#3a1226', '#8a1c3a', '#e0405a'], rim='#ff8a90', barbs=.4, rimw=.05, glow=(0, .22))
K.pal('colO', ['#140d1a', '#251831', '#4a2e52'], rim='#7a5078', rib='#1c1322', barbs=.45, rimw=.06); K.pal('colI', ['#380818', '#6a1028', '#a02e4a'], rim='#d05a70', rib='#460a1c', barbs=.45, rimw=.05); K.pal('brow', ['#241433', '#4e3069', '#8258aa'], rim='#9a78c0', rimw=.07, barbs=.35)
# ============================================================ ears, nose, one small tooth
K.pair('ear', 'head', h(.105, .150, -.030))
if T1: bigear([(.100, .130, -.020), (.225, .350, .005), (.400, .610, -.020), (.560, .860, -.110)], ([0, .10, .36, .62, .86, 1], [.080, .160, .262, .226, .104, .003]), ([0, .25, .6, 1], [2.3, 1.50, 1.15, .8]), (.40, .05, 1), 'earin', 'earout')
else: bigear([(.100, .120, -.020), (.215, .360, -.005), (.370, .670, -.035), (.545, .985, -.140)], ([0, .10, .36, .62, .86, 1], [.078, .148, .244, .206, .092, .002]), ([0, .25, .6, 1], [2.3, 1.55, 1.2, .8]), (.40, .05, 1), 'earin', 'earout')
nleaf(); K.hard2([h(.010, .008, .284), h(.027, .002, .279), h(.034, -.018, .274), h(.024, -.036, .280), h(.005, -.042, .288)], np.array([.003, .0058, .0066, .0056, .003]) * H * 1.2, 'shoe', 'head', n=20, seg=8, up=(0, 0, 1))
p, n = K.hit(h(.023, -.076, .10), V(.05, 0, 1), .4); K.hard2([p + V(0, .008, -.008), p + V(0, -.007, -.001), p + V(-.001, -.021, -.004)], [.0056, .0046, .0004], 'fang', 'head', not T1, n=10, seg=9); K.claw(1.0)
# ============================================================ down
RG = np.random.default_rng(7); J = lambda k=.14: 1 + RG.uniform(-k, k); far = lambda p, r=1.: (p[0] / (.070 * r)) ** 2 + ((p[1] - OC[1]) / (.082 * r)) ** 2 > 1 or p[2] < 0
for i, y in enumerate(A_(np.linspace(.12, .47, 9), np.linspace(.50, .93, 11))):
    n_ = 12
    for j in range(n_ + 1):
        a = np.pi * (j + .5 * (i % 2)) / n_
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y, .0), V(np.sin(a), 0, np.cos(a)), .5)
        if not far(p): continue
        red = AGE == 2 and p[2] > 0 and np.hypot(p[0], p[1] - OC[1]) < .19 and RG.random() < .42; lk(p, n, V(np.sin(a) * .20, -1, .10 * np.cos(a)), A_(.105, .098) * J(), A_(.026, .020), 'red' if red else 'breast' if a < 1.2 else 'fluff', 'chest' if y > YCh - .04 else 'spine' if y > YH else 'hips', A_(.15, .11), V(np.sin(a) * .1, -1, .25 * np.cos(a)), .5, thick=.42)
for i, a in enumerate(np.linspace(0, np.pi, 9)):   # a small wreath round the stone
    d = V(np.sin(a), np.cos(a), 0); p, n = K.hit(OC * V(0, 1, 0) + d * A_(.072, .076), V(0, 0, 1), .5); lk(p, unit(n + d * .3), d + V(0, -.25, 0), A_(.062, .072) * J(), .017, 'red' if AGE == 2 else 'breast', 'chest', .16, d + V(0, -.5, .10), .25, .006)
for i in range(7): u = i / 6; p, n = K.hit(h(.05, lerp(.03, -.12, u), -.01), V(1, 0, -.02), .3); lk(p, n, V(.55, lerp(.30, -.8, u), -.75), A_(.105, .092) * J(), .021, 'fluff', 'head', .14, V(.35, lerp(.35, -.8, u), -1), .4, .006)
for i, (x, z, L_) in enumerate(((0, .10, .085), (.034, .075, .085), (.068, .045, .080), (0, .035, .095), (.038, .005, .095), (0, -.04, .10), (.050, -.07, .10), (0, -.12, .10), (.060, -.15, .10))): p, n = K.hit(h(x, .03, z), V(x, 1, .1), .3); lk(p, n, V(x * 2, .15, -1), L_ * J(), .022, 'fluff', 'head', .16, V(x * 2, .45, -1), .4, .006)
for y, xs in ((.070, (.016,)), (.096, (0, .030)), (.124, (.018, .050)), (.152, (0, .036, .072))):   # violet fur between the eyes
    for x in xs: p, n = K.hit(h(x, y, .05), V(x * .8, .12, 1), .4); lk(p, n, V(x * 5, .9, -.35), .058, .0125, 'brow', 'head', .05, V(x * 5, .7, -1), .5, .005)
for k, u in enumerate(np.linspace(0, 1, 7)): x, y = lerp(.045, .222, u), .016 + .116 * np.sin(np.pi * lerp(.24, .90, u)) + .006; p, n = K.hit(h(x * .55, y, .03), V(x * 2.2, .10, 1), .4); lk(p, n, V(.95, lerp(.75, -.05, u), -.55), .080, .0140, 'brow', 'head', .06, V(.9, lerp(.6, .0, u), -1), .5, .005)
for k, u in enumerate(np.linspace(0, 1, 6)): x, y = lerp(.075, .212, u), lerp(-.118, -.056, u ** 1.6); p, n = K.hit(h(x * .55, y, .03), V(x * 2.2, -.10, 1), .4); lk(p, n, V(.85, lerp(-.75, -.15, u), -.5), .062, .0125, 'brow', 'head', .06, V(.8, -.4, -1), .5, .005)
if T1:           # the down that looks over the edge of the napkin
    for a in np.linspace(.35, np.pi, 9): p, n = K.hit(V(0, .462, .02), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .8, -.2, np.cos(a) * .8), .085 * J(), .024, 'fluff', 'chest', .20, V(np.sin(a), -.6, np.cos(a)), .1)
else:            # the collar: on one side it stands like that of the grown one, on the other it has fallen over again
    CA = [0, .5, 1.0, 1.35, 1.8, 2.3, 2.75]; CL = PchipInterpolator(CA, [.20, .24, .33, .31, .19, .12, .08])
    for r, (pal, t, k) in enumerate((('colI', .960, .90), ('colO', .935, 1.0))):
        for sd in (1, -1):
            for i in range(12):
                a = (i + .5 * r + .25) / 12 * 2.75; back = np.pi - a; p, n = K.hit(V(0, t, .03), V(np.sin(back) * sd, 0, np.cos(back)), .4); o = V(np.sin(back) * sd, 0, np.cos(back)); up = sd > 0 or a < .35; fl = float(smooth(.30, .75, a)) if sd < 0 else 0.
                lk(p, n if r else unit(n + V(0, .4, 0)), V(0, 1, 0) + o * (.55 + .5 * fl), float(CL(a)) * k * J(.10) * (1 - .12 * fl), .040, pal, 'chest', .06 + .05 * r, lerp(V(0, 1, 0) + o * .60, V(0, -.75, 0) + o * .9, fl), .10, .010, thick=.30, solo=True)
grow(9)
# ============================================================ the wings: folded round it like a cloth. Rows along the folded fingers, edge turned over, hem in small points
nb = lambda y, a: K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), .6)
_, _, bi_ = None, None, None; WN = 0
def fold_points(sd):
    """points (n around, m down) of one wing on the side sd, plus (angle, way down, rib, distance to the hem)"""
    n, m = 61, 23; F_ = np.radians(np.linspace(180, A_(-34, 34), n)); V1 = np.linspace(0, 1, m); P = np.zeros((n, m, 3)); U = np.zeros((n, m, 5)); FG = np.radians(A_([150, 112, 78, 46, 14, -34], [152, 122, 96, 72, 50, 34]))
    top = PchipInterpolator(np.radians([-40, -12, 12, 40, 70, 110, 180]), A_([.165, .205, .250, .345, .425, .455, .452], [.80, .80, .81, .86, .905, .925, .925])); bot = PchipInterpolator(np.radians([-40, -12, 12, 40, 70, 110, 180]), A_([.140, .088, .070, .074, .080, .085, .090], [.14, .12, .10, .06, .02, .02, .02]))
    for i, a in enumerate(F_):
        q = np.sort(FG); k = int(np.clip(np.searchsorted(q, a) - 1, 0, len(q) - 2)); x = (a - q[k]) / (q[k + 1] - q[k]); arch = 1 - abs(2 * np.clip(x, 0, 1) - 1) ** 2.2; dr = V(np.sin(a), 0, np.cos(a)); ys = float(top(a)); ye = float(bot(a)) + A_(.030, .035) * arch
        L_tr = 0. if T1 else .62 * float(smooth(np.radians(70), np.radians(165), a)) * (1 - .10 * arch); nd = max(6, m - (0 if T1 else int(9 * (L_tr > .02)))); yy = np.linspace(ys, ye, nd); off = A_(.020, .034) + (.011 if sd > 0 else 0.) * float(smooth(np.radians(60), 0, a)); C = []
        for j, y in enumerate(yy):
            v = j / (nd - 1); rad_ = CL_R(y, a); fl = A_(.012 * np.sin(np.pi * v), .070 * v ** 1.5 + .020 * v); rip = (.0045 + A_(.006, .020) * v) * np.cos(np.pi * 2 * x) * (.4 + .6 * v); C.append(dr * (rad_ + off + fl + rip) + V(0, y, 0) - dr * (.010 * smooth(.10, 0, v)))
        if L_tr > .02:
            o = C[-1]; g = unit(V(dr[0] * .45, 0, -1.)); s_ = np.linspace(0, 1, m - nd + 1)[1:]
            for u in s_: C.append(o + g * L_tr * u + V(.030 * np.sin(u * 5 + a * 3) * sd, .014 * (1 - u) + .020 * abs(np.sin(u * 7 + a * 7)) * (1 - .6 * u), 0))
        elif len(C) < m: C = list(catmull(np.array(C), m))
        C = np.array(C); C[:, 1] = np.maximum(C[:, 1], .012); P[i] = C * V(sd, 1, 1); U[i] = np.c_[np.full(m, a), V1, np.full(m, min(x, 1 - x) * (q[k + 1] - q[k])), np.full(m, x), np.full(m, i / (n - 1.))]
    return P, U
_RAD = {}
def CL_R(y, a):
    """how far the cloth must stay from the middle line: the widest the body is near this height, so that it hangs and does not cling"""
    key = (round(float(y), 2), round(float(a), 2))
    if key not in _RAD:
        ex, ez, cz = A_((.222, .212, -.005), (lerp(.118, .150, smooth(.60, .85, y)), lerp(.105, .135, smooth(.60, .85, y)), -.005)); yc = A_(.290, .78); ry = A_(.235, .55); s_ = np.sqrt(max(.12, 1 - ((y - yc) / ry) ** 2)) if T1 else 1.; ex, ez = ex * s_, ez * s_; d = V(np.sin(a), 0, np.cos(a)); _RAD[key] = 1 / np.sqrt((d[0] / ex) ** 2 + (d[2] / ez) ** 2)
    return _RAD[key]
def wingpaint(side, q, P):
    a, v, rb, x, _ = q.T; d = np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - OC * V(1, 1, 1), axis=1); N3 = lambda *z, o=3: noise3(np.stack(z, 1), 1., o) - .5; nz = N3(a * 2.2, v * 2.4, side); gr = N3(P[:, 0] * 70, P[:, 1] * 70, P[:, 2] * 70, o=2); rib = smooth(.055, .012, rb); soft = np.sin(x * 6.283 * 2 + 3 * nz) * smooth(.03, .12, rb)
    ou = ramp(['#4e2868', '#3a1d56', '#291647', '#1c1038'], np.clip(.15 + .75 * v + .5 * nz, 0, 1)); inn = ramp(['#7a1a38', '#5c1434', '#3c1032'], np.clip(.2 + .7 * v + .4 * nz, 0, 1)); c = np.where((side > 0)[:, None], ou, inn); c = c * (1 + .22 * soft + .20 * gr)[:, None]; c = mix(c, c * .55, rib * .8); c = mix(c, X('#8a62b8'), np.exp(-((rb - .060) / .018) ** 2) * .28 * (side > 0))
    br = np.abs(2 * noise3(np.stack([a * 7 + .6 * v, v * 3.0, 0 * a], 1), 1., 2) - 1); vein = smooth(.10, .02, br) * smooth(.95, .6, v) * A_(.35, .55); warm = np.exp(-d / A_(.20, .30)); c = mix(c, X('#a02048'), vein * (.25 + .75 * warm)); hem = np.maximum(smooth(.955, .985, v), smooth(.045, .015, v)); c = mix(c, X('#8a4a7a'), hem * .55)
    l = np.clip(warm * 1.3 - .12, 0, 1); c = mix(c, X('#c8304e'), l * .45); em = X('#ff2a50') * (l * .16 + vein * warm * .45)[:, None] + c * .05; return c, .0022 * rib + .0012 * soft + .0005 * gr, em
def wings(bn, bi, one, S):
    out = []
    for sd, s_ in ((1, 'R'), (-1, 'L')):
        P, U = fold_points(sd); a, v = U[..., 0], U[..., 1]; f1 = smooth(np.radians(95), np.radians(50), a)[..., None]; f0 = smooth(.0, .35, v)[..., None] * smooth(np.radians(165), np.radians(110), a)[..., None]; g = lambda q: one(1, q)[0][None, None]; w = g('chest') * (1 - f0) + (g('wa' + s_) * (1 - f1) + g('wb' + s_) * f1) * f0
        if AGE == 2: k = smooth(.42, .62, v)[..., None] * smooth(np.radians(70), np.radians(130), a)[..., None]; w = w * (1 - k) + g('veil0') * k
        out.append(cloth('wing' + s_, P, U, wingpaint, w, .0055))
    return out
if AGE == 2: B('veil0', 'hips', V(0, .50, -.10))
# ============================================================ the stone
def rough_stone(bn, bi, one, S):
    """found, not made: a lump with a brown crust, and where it has split the red looks out"""
    r = np.random.default_rng(5); d = unit3(np.array([V(np.cos(i * 2.39996) * np.sqrt(1 - (1 - 2 * (i + .5) / 46) ** 2), 1 - 2 * (i + .5) / 46, np.sin(i * 2.39996) * np.sqrt(1 - (1 - 2 * (i + .5) / 46) ** 2)) for i in range(46)]) + r.normal(0, .12, (46, 3))); from scipy.spatial import ConvexHull; F = ConvexHull(d).simplices; rr = r.uniform(.80, 1.12, 46); v0 = d * rr[:, None] * V(.056, .062, .044); T_ = v0[F]; nn = np.cross(T_[:, 1] - T_[:, 0], T_[:, 2] - T_[:, 0]); fl = (nn * T_.mean(1)).sum(1) < 0; T_[fl] = T_[fl][:, ::-1]; nn[fl] *= -1; nn = unit3(nn); k = len(T_)
    Gn = int(np.ceil(np.sqrt(k))); ce = 24; Zz = Gn * ce; gy, gx = np.mgrid[0:Zz, 0:Zz]; id_ = np.minimum(gy // ce * Gn + gx // ce, k - 1); lx, ly = (gx % ce + .5) / ce, (gy % ce + .5) / ce; n1 = noise3(np.stack([gx * .11, gy * .11, 0. * gx], -1).reshape(-1, 3), 1., 3).reshape(Zz, Zz); op = np.array([.9 if q[2] > .30 and r.random() < .55 else .12 for q in nn])[id_]; crust = ramp(['#2a1018', '#5a2230', '#8a4048'], n1.ravel()).reshape(Zz, Zz, 3); red = ramp(['#7a0a22', '#d02040', '#ff6a78'], np.clip(.5 * lx + .5 * (1 - ly) + .4 * (n1 - .5), 0, 1).ravel()).reshape(Zz, Zz, 3); m_ = smooth(.42, .58, op + .7 * (n1 - .5)); c = mix(crust, red, m_); e_ = red * (m_ * .62)[..., None] + crust * .10
    cen = np.stack([(np.arange(k) % Gn) / Gn, (np.arange(k) // Gn) / Gn], 1); uv = np.repeat(cen, 3, 0) + np.tile(np.array([[.12, .12], [.88, .14], [.5, .88]]) / Gn, (k, 1)); return dict(name='heart', v=T_.reshape(-1, 3) + OC, n=np.repeat(nn, 3, 0), uv=uv, f=np.arange(k * 3).reshape(-1, 3), w=one(k * 3, 'orb'), color=img_(c), emit=img_(e_), rough=.55)
if AGE == 2:
    borrow(globals(), 'dark_02', 'heart', change={'heart': [("G = int(np.ceil(np.sqrt(k)));", "raw = smooth(-.10, .16, T_.mean(1)[:, 0] + .35 * T_.mean(1)[:, 1] + .12 * np.sin(np.arange(k) * 2.4)); cols = mix(X('#4a1c28') * r.uniform(.6, 1.5, (k, 1)), cols, raw); GLW = .10 + .52 * raw; G = int(np.ceil(np.sqrt(k)));"), ("cols[i] * .62", "cols[i] * GLW[i]"), ("rough=.25", "rough=.35")]})
def warmth(x, y): r = np.hypot(x, y); a = (.34 * np.exp(-(r / .34) ** 2) + .10 * np.exp(-(r / .62) ** 2)) * smooth(1., .5, r); q = np.ones(x.shape + (1,)) * X('#ff4a62'); return q, q * .8, a
# ============================================================ paint
def lit(P, N, k=A_(.0042, .0060)): d = OC + V(0, 0, .035) - P; r = np.linalg.norm(d, axis=1); return np.clip((N * d).sum(1) / (r + 1e-9) * .75 + .35, 0, 1) * np.clip(k / (r * r), 0, 1.) * (r < .40)
_hd = K._hard
def hard(k, P, sv, N, ed): q, hm, r, em = _hd(k, P, sv, N, ed); l = lit(P, N) * (P[:, 1] < hc[1] + .02); q = mix(q, X('#d8405a'), np.clip(l, 0, .6) * .6); return q, hm, r, em + X('#ff2a4a') * (np.clip(l, 0, .8) * .22)[:, None]
K._hard = hard
glowf = lambda A9, N, q, P: (np.clip(lit(P, N), 0, .7), '#b83048', .30)
mask = K.m_head('#7a5670', (.090, -.050, .14), (.120, .085, .14), .6); bridge = K.m_head('#5a3c70', (0, .050, .215), (.075, .100, .085), .7); over = K.m_head('#442c58', (.110, .090, .150), (.130, .070, .10), .7); muz = K.m_head('#9a7c94', (0, -.060, .235), (.078, .056, .080), .55)
lipf = lambda A9, N, q, P: (smooth(.0110, .0050, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.085, .065, np.abs(q[:, 0])) * smooth(.12, .16, q[:, 2]), '#1a0a14', 0.)
toes = lambda A9, N, q, P: (smooth(.075, .050, P[:, 1]) * .75, '#8a5a72', 0.)
K.coat('#251730', '#33203e', '#4a3048', 'fur', .030, .8, tone=.18, gap=.32, nose=None, mouthc='#1a0610', rough=.75, marks=[toes, mask, over, bridge, muz, lipf, glowf], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .014, .026))
parts = [wings, rough_stone if T1 else heart, disc('warmth', OC + V(0, 0, .030), A_(.17, .20), 'orb', warmth, V(.12, .05, 1))]
if AGE == 2:   # where the cloak ends the first shadow comes loose
    for i, (x, L_) in enumerate(((.05, .34), (.16, .30), (.27, .26))): flame(V(x, .022, -.60 + .25 * x), V(.25 * x, .10, -1), V(1, .3, 0) if i % 2 else V(.3, 1, 0), L_, .048, 'veil0', .3 * (-1) ** i, i * 1.9, True, .2)
    parts.append(lambda bn, bi, one, S_: night(bn, bi, one, S_, stars=1, cols=('#0a0414', '#16082a', '#2c1048', '#5a1e5c'), edge='#8a2a64', hot='#e07a94'))
B('perch', 'root', V(0, 0, 0)); dk.ready(); extras(parts)
if T1: K.pose = dict(hips=[0, 0, .03], chest=[.0, .05, 0], neck=[-.03, .22, 0], head=[-.02, .30, .17], earR=[.0, .10, -.05], earL=[.10, .0, .42])
else: K.pose = dict(hips=[0, .03, 0], chest=[-.03, .06, 0], neck=[.0, .22, 0], head=[.04, .30, -.08], earR=[0, .06, 0], earL=[.08, 0, .16])
from wonder import wonder
wonder(K, shed=[glowf], into='embers' if False else 'smoke', flow=[glowf], trace='shadow', colors=['#1a0a24', '#8a2048', '#ff8a90'], heart=tuple(OC), pulse=A_(.8, 1.0), power='orb', reach=A_(.16, .22))
if __name__ == '__main__': K.save(res=A_(.0056, .0062), tris=A_(26000, 32000))
