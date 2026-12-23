"""The young ones of CORVELLUM: Corink (stage 1) and Corquill (stage 2). One body plan, AGE says which.

The marks that go through all three: two eyes that do not match, gold writing on the wing, and the silver beard that starts as one single hair.
Corink: a ball of black down with a beak he has just pulled out of the gold ink. He has drawn himself a wing, one wobbly line on each stub, and the little curl at the end
of the line has come loose and is flying away. He is as surprised as you are.
Corquill: too much leg, too much neck, seven hairs of beard. His first pages have come in and he has written half of them upside down. He dips his claw in ink and writes on
the air, and for the first time a sign stays where he put it.
Power: Corink, the small moon that has got away from his wing. Corquill, the wet sign at the tip of his claw."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, hero, forge, math
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
pi = np.pi; AGE = int(os.environ.get('AGE', 1)); ag = lambda a, c: (a, c)[AGE - 1]
G_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'magic_03.py')).read()   # the grown one: his young borrow his tools
def borrow(a, z, *swap):
    i = G_.index(a); s = G_[i:G_.index(z, i)]
    for p, q in swap: assert p in s, p; s = s.replace(p, q)
    exec(compile(s, 'magic_03:' + a[:20], 'exec'), globals())
borrow('# Which muscles matter', "GLOW = '#8f7bff'")
K = Beast(f'magic_03_s{AGE}'); b = K.b; B = b.bone; H = K.H = ag(1.0, .78)
borrow('INK, NIGHT, VIO', '# ------------------------------------------------------------------ skeleton')
for q in ('pelt', 'peltb'): K.pal(q, ['#17142a', '#5a4a9c'], rough=.92)
K.pal('gape', ['#8a5a9a', '#d99ad0', '#8a5a9a'], rough=.62); K.pal('dip', ['#f0bf4e', '#ffe6a0'], glow=.34, rough=.35)
if AGE == 2: K.pal('toe', ['#3b3648', '#2b1c6a', '#4a2ad0'], glow=(0., .22), rough=.26); K.pal('claw', ['#4a2ad0', '#9a7aff'], glow=.35, rough=.22)

# ------------------------------------------------------------------ skeleton
if AGE == 1:
    c0 = V(0, .290, 0); PIT = 12; hc = V(0, .505, .070); LEG = [V(.068, .200, .000), V(.082, .148, .034), V(.078, .098, -.006), V(.078, .044, .010)]; WG = [V(.120, .355, .000), V(.205, .335, -.030), V(.262, .275, -.055), V(.285, .235, -.065)]
else:
    c0 = V(0, .800, 0); PIT = 40; hc = V(0, 1.235, .330); LEG = [V(.080, .690, -.030), V(.122, .560, .085), V(.108, .315, -.050), V(.108, .058, .020)]; WG = [V(.118, .925, .030), V(.262, 1.015, -.105), V(.415, 1.125, -.092), V(.510, 1.222, -.125)]
K.hc = hc; h = K.h; RB = rot(-PIT); fw, up = RB @ V(0, 0, 1), RB @ V(0, 1, 0); K.S, K.L = ag(.30, .85), ag(.16, .34)
N0, N1 = (c0 + V(0, .10, .03), c0 + V(0, .15, .05)) if AGE == 1 else (c0 + fw * .19 + up * .07, V(0, 1.115, .235)); T0 = c0 - fw * ag(.150, .285) + up * ag(.02, .015); K.nk, K.nb, K.tail = [N0, N1], N0, [T0, T0 - fw * .2]
B('root', None, [0, 0, 0]); B('hips', 'root', c0 - fw * ag(.06, .14)); B('spine', 'hips', c0); B('chest', 'spine', c0 + fw * ag(.04, .10)); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.08) * H); B('jaw', 'head', hc + V(0, -.05, .05) * H); B('tail0', 'hips', T0)
for i, n in enumerate(('ba', 'bb', 'bc', 'bd')): K.pair(n, 'hips' if i == 0 else ('ba', 'bb', 'bc')[i - 1], LEG[i])
for i, n in enumerate(('wa', 'wb', 'wc')): K.pair(n, 'chest' if i == 0 else ('wa', 'wb')[i - 1], WG[i])
if AGE == 1:   # one ball for the body, one for the head
    b.ell('chest', c0 + V(0, .005, .020), [.166, .160, .168], .06); b.ell('spine', c0 + V(0, -.030, -.020), [.158, .140, .170], .06); b.cap('hips', c0 - fw * .08, T0, .100, .050, .06); b.cap('neck', N0, hc + V(0, -.04, -.02), .130, .130, .08)
    b.cap('baR', LEG[0], LEG[1], .056, .040, .04); b.cap('bbR', LEG[1], LEG[2], .036, .020, .02); b.ell('bcR', LEG[2], [.022, .022, .024], .012); b.cap('bcR', LEG[2], LEG[3], .0165, .0165, .012); b.ell('bdR', LEG[3], [.021, .019, .023], .012)
    b.slab('waR', WG[0], WG[1], .050, .052, V(.25, .2, .95), .52, .05); b.slab('wbR', WG[1], WG[2], .052, .036, V(.35, .25, .9), .46, .02); b.slab('wcR', WG[2], WG[3], .036, .016, V(.35, .25, .9), .46, .02)
else:
    b.ell('chest', c0 + fw * .09, [.140, .145, .190], .06, RB); b.ell('chest', c0 + fw * .08 - up * .055, [.110, .110, .160], .07, RB); b.ell('spine', c0 - fw * .07, [.122, .124, .190], .07, RB); b.cap('hips', c0 - fw * .15, T0, .092, .040, .07)
    b.chain(['neck', 'neck', 'head'], [N0 - fw * .04 + V(0, .01, 0), N1, hc + V(0, -.03, -.05)], [.112, .078, .074], .07)
    b.cap('baR', LEG[0], LEG[1], .076, .054, .05); b.ell('bbR', lerp(LEG[1], LEG[2], .22), [.046, .084, .056], .035, align(LEG[2] - LEG[1])); b.cap('bbR', LEG[1], LEG[2], .050, .021, .035)
    b.ell('bcR', LEG[2], [.0290, .032, .0320], .012); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .0190, .0150, .014); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .0150, .0185, .014); b.ell('bcR', LEG[3], [.0245, .021, .0260], .014); b.ell('bdR', LEG[3] + V(0, -.010, .003), [.0245, .021, .0265], .014)

# ------------------------------------------------------------------ head
e, cc = K._e, K._c; K.nz = ag(.26, .36)
if AGE == 1:
    e('head', (0, .012, -.012), (.160, .152, .158), .06); e('head', (.070, -.050, .030), (.088, .078, .100), .06); cc('head', (0, -.004, .10), (0, -.008, .150), .076, .056, .05); e('jaw', (0, -.066, .070), (.066, .042, .085), .05)
    EA, EL, EZ, ET_ = V(.100, .022, .112), (.66, .06, .74), .060, 4.; ALM = [(-1.02, -.12), (-.74, .38), (-.08, .64), (.52, .58), (1.00, .18), (.88, -.34), (.44, -.68), (-.16, -.76), (-.74, -.56)]
else:
    e('head', (0, .014, -.035), (.138, .126, .176), .05); e('head', (0, .036, .070), (.094, .080, .115), .06); e('head', (.066, -.050, .010), (.074, .078, .115), .06); cc('head', (0, .008, .10), (0, .002, .175), .076, .058, .05); e('jaw', (0, -.064, .090), (.060, .038, .110), .04)
    EA, EL, EZ, ET_ = V(.100, .020, .116), (.68, .05, .73), .070, 5.; ALM = [(-1.04, -.20), (-.72, .26), (-.10, .48), (.50, .46), (1.04, .18), (.90, -.28), (.44, -.60), (-.16, -.68), (-.74, -.52)]
borrow("ed = unit(V(*EL)); eu = unit(", 'ALM = ['); borrow('BALL = lambda', 'BRW = ['); BRW = [h(.034, .072, .190), h(.082, .084, .156), h(.128, .086, .084), h(.146, .080, -.012)]
if AGE == 2:
    for (p, q), (r0, r1) in zip(zip(BRW, BRW[1:]), ((.009, .017), (.017, .018), (.018, .008))): b.cap('head', p, q, r0 * H, r1 * H, .022 * H)
borrow('K.dec.append(dict(o=EO', '# ------------------------------------------------------------------ soft skin, tools', ('ix, iy, ir = .0, -.12, .60', 'ix, iy, ir = .0, %s' % ag('-.05, .80', '-.11, .66')), ('pu = smooth(.46, .42, r)', 'pu = smooth(.52, .48, r)'), ('pupil=(.44, .44)', 'pupil=(.50, .50)'), ("glow=.75 if k == 0", "glow=.95 if k == 0"))
borrow('# ------------------------------------------------------------------ soft skin, tools', '# ------------------------------------------------------------------ beak', ("'leg', 'beard')", "'leg', 'beard', 'pelt', 'peltb')"))
borrow('def loft(', 'loft([(.064'); borrow('def tube(P, R_', '# the back of each book')
if AGE == 1:
    loft([(.052, .100), (.058, .165), (.052, .235), (.026, .294), (-.018, .322)], [(-.024, .100), (-.027, .165), (-.034, .235), (-.040, .292), (-.034, .320)], [.052, .054, .042, .023, .002], 'beak', 'head', n=20, seg=18)
    loft([(-.032, .095), (-.034, .160), (-.041, .225), (-.047, .272)], [(-.064, .095), (-.072, .160), (-.070, .225), (-.050, .274)], [.042, .046, .033, .002], 'beak', 'jaw', n=14, seg=14, keel=-.30)
    loft([(.0350, .280), (.0200, .303), (-.0170, .327)], [(-.0425, .280), (-.0430, .301), (-.0360, .326)], [.0300, .0215, .0030], 'dip', 'head', n=9, seg=18)   # the tip that has been in the gold ink
    tube(catmull([h(.049, -.026, .098), h(.0525, -.029, .130), h(.0520, -.031, .172), h(.0440, -.036, .222)], 14), np.interp(np.linspace(0, 1, 14), [0, .25, 1], [.0085, .0095, .0020]) * H, V(0, 1, 0), 'gape', 'head', seg=9, mirror=True)
else:
    loft([(.060, .105), (.068, .180), (.066, .265), (.050, .350), (.014, .424), (-.044, .470), (-.068, .476)], [(-.028, .105), (-.033, .180), (-.040, .265), (-.048, .350), (-.058, .415), (-.068, .458), (-.072, .472)], [.048, .056, .048, .038, .026, .013, .002], 'beak', 'head')
    loft([(-.036, .100), (-.043, .180), (-.050, .265), (-.058, .350), (-.066, .415), (-.071, .445)], [(-.070, .100), (-.083, .180), (-.090, .265), (-.088, .350), (-.080, .415), (-.072, .447)], [.034, .047, .040, .031, .019, .002], 'beak', 'jaw', n=20, seg=16, keel=-.30)
    for y, L_, w_, dy in ((.048, .120, .0066, .010), (.034, .145, .0070, .003), (.018, .155, .0072, -.004), (.002, .145, .0070, -.012), (-.016, .120, .0064, -.020)): p = h(.047, y, .165); quill([p, p + V(.016, dy * .4, L_ * .45) * H, p + V(.004, dy, L_) * H], (1, .35, 0), w_ * H, 'brist', 'head', 'lance', m=8, nx=3)

# ------------------------------------------------------------------ coat
if AGE == 2:
    sm = lambda *q: catmull([V(*p) for p in q], 60); NL = [h(0, .02, .16), h(0, .03, .02), h(0, .02, -.12), N1 + V(0, .02, -.03), N0 + V(0, .02, -.04)]; CL = [N0 - V(0, .015, 0), c0 + fw * .03, c0 - fw * .16, T0]; dn_ = lambda p, n, t, a: unit(V(0, -.8, -.25) + (T0 - N0) * .4)
    borrow('rows(NL[:3], np.linspace(.04', 'for i, (t, L_, r_, w_) in enumerate(((.15', ('rows(NL[2:], np.linspace(.0, .92, 8), 1.75, .26, lambda t, a: lerp(.115, .185, t), lambda t, a: lerp(.022, .032, t)', 'rows(NL[2:], np.linspace(.0, .95, 8), pi, .34, lambda t, a: lerp(.080, .125, t), lambda t, a: lerp(.0195, .030, t)'))
    rows(CL, np.linspace(.02, .97, 10), pi, .32, lambda t, a: lerp(.105, .085, smooth(.8, 1., t)), .0265, 'body', lambda p: 'chest' if p[2] > .02 else 'spine' if p[2] > -.10 else 'hips', amin=0., lift=.012)
    borrow('for t, L_ in ((.12, .13)', 'lay()', ('((.12, .13), (.34, .13), (.56, .13), (.78, .13))', '((.06, .085), (.24, .085), (.42, .080), (.60, .075))'), ('.037 * (1.05', '.026 * (1.05'), ('.135, .046,', '.088, .033,')); lay()
    rq = np.random.default_rng(8)
    for i, (x, z, L_, a) in enumerate(((.0, .055, .105, .1), (.022, .020, .125, .5), (-.026, .012, .115, -.5), (.010, -.035, .135, .2), (-.018, -.060, .110, -.3), (.040, -.075, .100, .8))):   # a crown that has not been combed since it hatched
        p, n = K.hit(h(x, 0, z), V(x * 4, 1, 0), .4); d = unit(V(a * .8, 1., -.75 + .5 * rq.random())); quill([p - n * .010, p + d * L_ * .5 * H, p + (d + V(0, -.25, -.55)) * L_ * H], (a, .5, 1), .0098 * H, 'head', 'head', 'lance', m=8, nx=3, mirror=False)
    for i, (x, z, L_) in enumerate(((0, .090, .120), (.014, .070, .155), (-.016, .062, .140), (.030, .045, .125), (-.034, .040, .150), (.006, .035, .185), (-.022, .015, .130))):   # seven hairs of beard; he has counted them
        p, n = K.hit(h(x, .0, z), V(0, -1, 0), .4); quill([p - n * .006, p + V(x * .5, -.45, .10) * L_ * H * 1.2, p + V(x * 1.5, -.85, .02) * L_ * H * 1.2, p + V(x * 2.5, -1.15, .14) * L_ * H * 1.2], (x * 4, .1, 1), .0074 * H, 'beard', 'jaw' if z > .05 else 'head', 'lock', camber=.4, m=9, nx=3, mirror=False)
    for i, (t, L_, w_) in enumerate(((.30, .056, .0086), (.44, .072, .0096), (.58, .082, .0098), (.72, .080, .0092), (.86, .066, .0080))):
        C = sm(*BRW); p = C[int(t * 59)]; d = unit(C[min(59, int(t * 59) + 4)] - C[max(0, int(t * 59) - 4)]); q, n = K.hit(p, V(.45, 1, .3), .2); quill([q - n * .004, q + (d * .45 + V(.05, .16, -.02)) * L_ * H, q + (d * .85 + V(.10, .22, -.12)) * L_ * H, q + (d * 1.15 + V(.14, .12, -.26)) * L_ * H], (.5, .8, .4), w_ * H, 'brow', 'head', 'lance', m=9, nx=3)
else:
    for i, (x, z, L_, k) in enumerate(((.074, .108, .046, -.2), (.092, .092, .058, .2), (.108, .070, .050, .6))):   # two surprised silver tufts: brows, later
        p, n = K.hit(h(x * .5, .02, z * .8), V(x * 6, 1., .30), .4); quill([p - n * .004, p + (n * .55 + V(k * .3, .2, -.1)) * L_, p + (n * .75 + V(k * .8, .25, -.45)) * L_], (.2, .3, 1), .0066, 'brow', 'head', 'lance', m=8, nx=3)
    p = h(0, -.066, .190); quill([p, p + V(.002, -.030, .010), p + V(.007, -.060, .006), p + V(.002, -.084, .026)], (0, .1, 1), .0056, 'beard', 'jaw', 'lock', camber=.4, m=9, nx=3, mirror=False)   # one single hair of beard

# ------------------------------------------------------------------ wings, feet, tail
feet = lambda J, bone, s, yaw=0.: [(lambda d, g: toe([g(.02, .058 * s), g(.30, .050 * s), g(.64, .030 * s), g(1., .0205 * s)], [g(1., .022 * s) + d * .013 * s + V(0, .003, 0), g(1., .020 * s) + d * .031 * s, g(1., .002) + d * .040 * s], (0, 1, 0), r * s, bone))(d, lambda t, y, d=d, l=l: V(J[0], y, J[2]) + d * l * s * t) for a, l, r in ((-36, .150, .0185), (2, .185, .0200), (35, .155, .0185), (178, .100, .0195)) for d in (V(np.sin(np.radians(yaw)) * np.cos(np.radians(a)) - np.cos(np.radians(yaw)) * np.sin(np.radians(a)), 0, np.cos(np.radians(yaw)) * np.cos(np.radians(a)) + np.sin(np.radians(yaw)) * np.sin(np.radians(a))),)]
ARM = catmull([WG[0] + V(-.02, -.02, .01), WG[0], WG[1], WG[2], WG[3]], 160); AT_ = unit3(np.gradient(ARM, axis=0)); arm = lambda t: ARM[int(np.clip(t, 0, 1) * 159)]; WN = unit(np.cross(WG[2] - WG[0], V(1, 0, 0))); WN = WN if WN[2] > 0 else -WN; wb_ = lambda t: 'waR' if t < .34 else 'wbR' if t < .70 else 'wcR'
if AGE == 1:
    feet(LEG[3], 'bdR', .62, 14.); feet(LEG[3] * V(-1, 1, 1), 'bdL', .62, -14.)
    q = np.linspace(0, 1, 9); L1 = np.array([K.hit(arm(t) + V(0, y, 0), V(.30, .30, 1.), .3)[0] for t, y in zip(np.linspace(.30, .97, 9), (.012, .002, .014, .001, .013, .000, .010, .002, .004))]); L1 = catmull([*L1, L1[-1] + V(.030, .010, .004), L1[-1] + V(.036, .034, .004), L1[-1] + V(.014, .036, .010)], 70) + unit(V(.30, .30, 1.)) * .0145
    tube(L1, .0046 * np.interp(np.linspace(0, 1, 70), [0, .08, .5, .9, 1], [.35, 1., .85, 1., .30]) * (1 + .18 * np.sin(np.arange(70) * .55)), V(0, 0, 1), 'dip', 'wbR', seg=7, mirror=True)
else:
    PROF['page'] = pch([0, .04, .56, .70, .84, .94, 1], [.90, 1., 1.04, 1.02, .86, .50, .02]); PROF['leaf'] = pch([0, .04, .92, .97, 1], [.92, 1., 1.02, .98, .92]); rw = np.random.default_rng(4); NP = 7
    def pdir(t): a = np.radians(np.interp(t, [0., .2, .45, .7, 1.], [-96, -86, -70, -50, -14])); return unit(V(np.cos(a), np.sin(a), 0) - WN * (V(np.cos(a), np.sin(a), 0) @ WN) + WN * -.10)
    for i in range(NP):   # the first pages: not all the same length, not all straight
        t = lerp(.08, .985, i / (NP - 1)); p, d = arm(t), pdir(t + rw.normal(0, .035)); L_ = np.interp(t, [0, .4, 1], [.245, .300, .305]) * rw.uniform(.84, 1.12); w = .051; bend_ = lambda q, k=1.: WN * (.040 * np.sin(pi * q ** .8) * k) - WN * .06 * q ** 2.4; o = WN * (.010 - .0026 * i)
        quill([p + o + d * L_ * q + bend_(q) for q in (0, .25, .5, .75, 1.)], (WN, unit(WN + d * .25)), w, f'page{i % 4}', wb_(t), 'page', camber=.12, m=15, nx=7); d2 = unit(d + AT_[int(t * 159)] * .12); quill([p + o - WN * .010 + d2 * L_ * .62 * q + bend_(q * .6, .5) for q in (0, .33, .67, 1.)], (WN, WN), w * .92, 'leaf', wb_(t), 'leaf', camber=.08, m=7, nx=3)
    for i, (x0, L, a) in enumerate(((.030, .36, 8), (.092, .33, 26))):   # two more hang from the shoulders like a school cape
        p, n = K.hit(V(x0, .86, -.02), V(x0 * 2.4, 1., -.7), .5); a = np.radians(a); out = V(np.sin(a), 0, -np.cos(a)); quill([p + n * .004, p + out * .085 + V(0, -.05, 0), p + out * .150 + V(0, -.55 * L, 0), p + out * (.185 + .03 * i) + V(0, -L, 0)], (unit(out + V(0, .5, 0)), unit(out + V(0, .1, 0))), .060, f'page{(i * 3 + 1) % 4}', 'spine', 'page', camber=.16, m=14, nx=7)
    borrow('up_e = lambda t', '# short cape of pointed feathers', ('(.030, .012, .250, .036, .08), (.000, .026, .205, .033, .15), (-.030, .036, .160, .030, .26), (-.056, .030, .120, .027, .50)', '(.016, .008, .112, .0235, .08), (-.004, .017, .092, .0215, .18), (-.026, .017, .070, .019, .45)'), ('n_ = 18 + r_ * 2', 'n_ = 13 + r_ * 2'), ('.085 * np.sin(pi', '.040 * np.sin(pi'), ('/ .74, 0, 1)', '/ .30, 0, 1)'))
    q = np.arange(8, 159, 3); tube(ARM[q] - WN * .010, np.interp(q, [0, 159], [.030, .013]), WN, 'mco', 'waR', seg=10, mirror=True) if 0 else [tube(ARM[q] - WN * .010, np.interp(q, [0, 159], [.030, .013]), WN, 'mco', bn_, seg=10, mirror=True) for i0, i1, bn_ in ((8, 58, 'waR'), (56, 114, 'wbR'), (112, 158, 'wcR')) for q in (np.arange(i0, i1 + 1, 3),)]
    for i in range(3): a = np.radians(7. * i); d = unit(unit(-fw + V(0, -.30, 0)) * np.cos(a) + V(np.sin(a), 0, 0)); L = .36 - .045 * i; p = T0 + fw * .04 + V(.010 * i, .014 - .004 * i, 0); quill([p, p + d * L * .5 + V(0, .008, 0), p + d * L + V(.012 * i, .040 * (1 + i % 2), -.01)], (.1 * i, 1, -.3), .036, f'tail{i % 4}', 'tail0', 'quill', mirror=i > 0, m=12)
    feet(LEG[3] * V(-1, 1, 1), 'bdL', .78, -6.)

# ------------------------------------------------------------------ pose
borrow('BN = lambda: (', "turn('hips', 0, 0, 3)"); CTR = c0; borrow('arc_ = lambda', 'NL_ = '); BW = .088; borrow('SIGNS = [', 'for i in range(NL_): SIGNS['); view = V(np.sin(np.radians(30)), 0, np.cos(np.radians(30)))
if AGE == 1:   # falls over backwards in a moment
    turn('hips', 4, 0, 0); turn('spine', 5, 6, -3); turn('chest', 6, 8, -4); [turn('b' + c + sd, 0) for sd in 'RL' for c in 'abcd']; HY = float(os.environ.get('HY', 16)); turn('neck', 6, HY * .5, -4); turn('head', 13, HY, -9); turn('jaw', 9, HY, -9); turn('waR', 0, 4, 34); turn('wbR', 0, 0, 44); turn('wcR', 0, 0, 50); turn('waL', 0, 0, -22); turn('wbL', 0, 0, -30); turn('wcL', 0, 0, -34); turn('tail0', -14, 0)
    M0 = V(.200, .735, .235); a = 300.; B('orb0', 'root', M0); n_ = unit(view + V(0, .10, 0)); SG[a] = (M0, n_, unit(V(-.25, 1, 0)), np.cross(unit(V(-.25, 1, 0)), n_), .052, lambda q: q); SGB[a] = 'orb0'; q = np.linspace(-1, 1, 33); th = np.radians(150 + 118 * q); tube([at_sign(.10 + .80 * np.cos(t), .80 * np.sin(t), a) for t in th], .0126 * (1 - q ** 2) ** .8 * scl(a) + 1e-4, nrm_(a), 'rune', BONE(a), seg=11); POW = M0
else:          # writes with one claw, and looks at you to see whether you have seen it
    turn('hips', 0, 0, 2); turn('spine', 0, 2, 2); turn('chest', 4, 4, 1); [turn('b' + c + 'L', 0) for c in 'abcd']
    borrow("A0 = where('baR'); FT", 'HY = float(', ('V(.235, .575, .640)', 'V(.200, .470, .420)')); HY = float(os.environ.get('HY', 4)); turn('neck', -2, HY * .4, 3); turn('head', -6, HY, 7); turn('jaw', -9, HY, 7); turn('waL', 0, -6, 13); turn('wbL', 0, -10, 24); turn('wcL', 0, -12, 30); turn('waR', 0, 0, 5); turn('wbR', 0, 0, 4); F_ = where('bdR'); PAR, AT = BN()
    borrow('fr_ = unit(F_ - CTR)', "print('ankle'", ('F_ - oR * o + nF * n + tR * t', 'F_ + (-oR * o + nF * n + tR * t) * .78')); borrow('for k, l in ((-1., .94)', 'circ = lambda', ('.0185', '.0145'), ('.0195', '.0152'))
    M0 = F_ - oR * .165 + nF * .070; a = 300.; n_ = unit(view + V(0, .10, 0)); SG[a] = (M0, n_, V(0, 1, 0), np.cross(V(0, 1, 0), n_), .064, foot_); SGB[a] = 'bdR'; SIGNS[4](a); POW = M0
    for i, (c, k, sz) in enumerate(((M0 + V(.115, .150, .010), 1, .034), (M0 + V(.190, .310, -.040), 2, .042))): a = 301. + i; B(f'orb{i}', 'root', V(*c)); SG[a] = (V(*c), n_, V(0, 1, 0), np.cross(V(0, 1, 0), n_), sz, lambda q: q); SGB[a] = f'orb{i}'; SIGNS[k](a)

# ------------------------------------------------------------------ down of the chick
if AGE == 1:
    from fairykit import pelt
    BEAK = h(0, -.004, .150); INT = cKDTree(L1); top_ = lambda P: smooth(.385, .425, P[:, 1])
    def keep(P, N): q = P - EO; x, y = q @ eu / ez, q @ ev / ez; return ~(((np.hypot(x / 1.30, (y + .05) / 1.06) < 1.) & (np.abs(q @ ed) < .09)) | (np.linalg.norm((P - BEAK) / V(.070, .078, .110), axis=1) < 1.)) & (P[:, 1] > .105)
    def flow(P, N): q = P - h(0, -.01, .16); f = unit3(q) + V(0, -.10, 0); w = top_(P)[:, None]; wing = (smooth(.150, .185, P[:, 0]) * smooth(.20, .24, P[:, 1]) * (1 - top_(P)))[:, None]; return (f * w + V(0, -1., -.22) * (1 - w)) * (1 - wing) + (WG[3] - WG[0]) / .2 * wing
    pelt(K, (0, .09, -.30), (.32, .74, .30), keep, flow, lambda P, N: lerp(.022, .046, smooth(.05, .16, np.linalg.norm(P - EO, axis=1))) * (1 - .35 * smooth(.16, .11, P[:, 1])) * (1 - .40 * smooth(.170, .215, P[:, 0])), lambda P, N: lerp(.0078, .0106, smooth(.05, .15, np.linalg.norm(P - EO, axis=1))), lambda P, N: np.where(P[:, 1] > .42, 'head', 'chest'), lambda P, N: np.where(np.random.default_rng(3).random(len(P)) < .45, 'peltb', 'pelt'), lift=lambda P, N: .40 - .22 * smooth(.170, .215, P[:, 0]), width=.095, sag=.10, sway=.34, n0=170000, m=3)

else:   # the last of the chick: grey-violet down that still sticks out between the first feathers on breast and thighs
    from fairykit import pelt
    def keep(P, N): return (P[:, 1] > .40) & (P[:, 1] < 1.10) & (P[:, 2] > -.16) & ((N[:, 2] > -.10) | (P[:, 1] < .72)) & (np.linalg.norm(P - WG[0], axis=1) > .06)
    pelt(K, (0, .38, -.20), (.24, 1.12, .40), keep, lambda P, N: V(0, -1., -.10) + N * 0, lambda P, N: lerp(.050, .066, smooth(.70, .90, P[:, 1])), .0235, lambda P, N: np.where(P[:, 1] < .66, 'baR', 'chest'), lambda P, N: np.where(np.random.default_rng(3).random(len(P)) < .5, 'peltb', 'pelt'), lift=.40, width=.10, sag=.10, sway=.45, n0=90000, m=3)

# ------------------------------------------------------------------ colour
if AGE == 1: borrow('# ------------------------------------------------------------------ colour', 'def signsdf', ('smooth(.475, .435, A[:, 1]) * (A[:, 0] < .40)', 'smooth(.112, .100, A[:, 1])'))
else: borrow('# ------------------------------------------------------------------ colour', 'def signsdf', ('smooth(.475, .435, A[:, 1]) * (A[:, 0] < .40)', 'smooth(.345, .315, A[:, 1]) * (A[:, 0] < .30)'), ("mix(hexc('#3a3548'), hexc('#1a1724')", "mix(mix(hexc('#3a3548'), hexc('#3a20a8'), smooth(.17, .08, A[:, 1])[:, None]), hexc('#1a1724')"))
borrow('def signsdf', 'def script('); borrow('def script(', 'def hard(', ('ln = .0270', 'ln = .0160'), ('.0030 - 1.) * .30', '.0024 - 1.) * .30'), ('if no % 2 == 0: U, V_ = x / .062, (y - .290) / .062; k = (0, 0, 1, 1)[no]', 'sg9 = 1 - 2 * (no % 2); U, V_ = sg9 * x / .034, sg9 * (y - .122) / .034; k = (4, 4, 6, 6)[no]'))   # the odd pages are upside down
borrow('def hard(k, P, sv, N, ed_)', 'K._hard, K._skin = hard', ('L_, W_ = .80, .084', 'L_, W_ = .30, .051')); hard0 = hard
def hard(k, P, sv, N, ed_):
    c, hm, r, e_ = hard0(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e_
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1)
    for n in ('pelt', 'peltb'):   # down: almost black at the root, a violet and petrol shine on the tips, paler on the belly
        z = i == K.pi[n]
        if z.any(): Pz = P[z]; sh = .5 + .5 * np.sin(Pz[:, 1] * 11. + Pz[:, 2] * 9. + 1.); tip = mix(hexc('#6a50c8'), hexc('#2f7f96'), sh * .75); bl = smooth(.05, .16, Pz[:, 2]) * smooth(.44, .30, Pz[:, 1]); root = mix(hexc('#15122a'), hexc('#3a315e'), bl * .8); c[z] = mix(root, mix(tip, hexc('#9a8cc8'), bl * .55), smooth(.30, 1., t[z]) * (.62 if n == 'pelt' else .82)); e_[z] = c[z] * .05; hm[z] = .0005 * np.cos(x[z] * 9); r[z] = .92
    return c, hm, r, e_
K._hard, K._skin = hard, skin; K.shade = (.44, .42, .68)
from wonder import wonder
wonder(K, colors=['#140b3a', '#6a3fd8', '#ffdf9a'], trace='light', power=tuple(float(q) for q in POW), reach=ag(.075, .11))
