"""LIGHT 11. MIRORYX, the Horns on the Horizon.  Size 3 m
ONE IDEA: an oryx in full gallop that is a mirage from the shoulders down: flank and haunches turn to blue shimmering air and run out behind it in three long low waves that carry it instead of legs.
Power: the small sun hung between two endless horns of light; white fire runs up the horns into it, and its light lies on brow, crest and back; Between the Horns, then Once a Year, the Lake.
STORY: once a year the lake it runs on is real, and nobody has ever caught it on that day.
IMPOSSIBLE: you can see through the half of it that does the running.
MOTIF: the flat lens of shimmering air (coat edge, waves). COLOUR: white and night violet, sky blue, one apricot glow."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
K = Lit('light_11'); G = Glow(K); G.rough = .42; b = K.b; B = b.bone; h = K.h; rg = np.random.default_rng(11)
# ================================================================ the solid half: head, crest, shoulders
H = K.H = 1.0; K.S, K.L = 1.2, .8; K.alive = .05; K.shade = (.80, .84, 1.0); HC = K.hc = V(0, 1.99, .98); K.lift = .16
NK = [V(0, 1.46, .26), V(0, 1.68, .50), V(0, 1.87, .74)]; K.nk = NK; K.nb = NK[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.70]); B('spine', 'hips', [0, 1.18, -.30]); B('chest', 'spine', [0, 1.22, .12]); B('neck', 'chest', NK[0]); B('neck2', 'neck', NK[1]); B('head', 'neck2', h(0, -.04, -.13)); B('jaw', 'head', h(0, -.09, .04))
b.ell('chest', [0, 1.20, .14], [.205, .310, .330], .10, rot(-18)); b.ell('chest', [0, 1.40, .10], [.100, .140, .260], .10, rot(-10)); b.cap('spine', [0, 1.185, .00], [0, 1.185, -.50], .238, .218, .12); b.ell('hips', [0, 1.17, -.74], [.180, .215, .280], .10, rot(12))
b.ell('chest', [.082, 1.150, .400], [.082, .150, .100], .035, rot(-22, 14)); b.ell('chest', [.128, 1.300, .215], [.070, .250, .115], .040, rot(22, 0, 6)); b.ell('chest', [.150, 1.080, .150], [.070, .165, .125], .040, rot(-24))      # breast, shoulder blade, the long muscle above the elbow
b.chain(['chest', 'neck', 'neck2', 'neck2'], [V(0, 1.33, .20), NK[0] + V(0, -.01, .02), NK[1], NK[2], h(0, -.02, -.05)], (.215, .165, .128, .112, .118), .09); b.ell('neck', [0, 1.52, .33], [.105, .290, .200], .09, rot(38)); b.cap('neck', [0, 1.30, .44], [0, 1.62, .60], .095, .075, .08); b.chain(['neck', 'neck', 'neck2'], [V(.100, 1.30, .42), V(.092, 1.50, .52), V(.078, 1.72, .68), h(.070, -.090, .000)], (.062, .050, .044, .040), .035)
FR = [V(.130, 1.14, .30), V(.150, .74, .38), V(.140, .36, .38), V(.140, .17, .44)]; K.fr = FR; p_ = 'chest'
for q, j in zip('abc', FR): K.pair('f' + q, p_, j); p_ = 'f' + q
al = lambda a, c: align(c - a)
b.ell('faR', lerp(FR[0], FR[1], .30), [.090, .235, .125], .06, al(FR[0], FR[1])); b.cap('faR', lerp(FR[0], FR[1], .4), FR[1], .078, .050, .05); b.ell('fbR', FR[1] + V(0, .004, .010), [.050, .066, .056], .03); b.cap('fbR', FR[1], FR[2], .044, .034, .03); b.ell('fbR', lerp(FR[1], FR[2], .45) + V(0, 0, -.016), [.026, .130, .028], .02); b.ell('fcR', FR[2], [.040, .050, .050], .02); b.cap('fcR', FR[2], FR[3], .034, .036, .02)
for x_ in (-.018, .018): b.ell('fcR', FR[3] + V(x_, -.046, .034), [.022, .040, .078], .008, rot(-30, 5 * np.sign(x_)))
BK = [V(.120, 1.12, -.78), V(.170, .86, -.84), V(.160, .70, -1.22), V(.150, .52, -1.52)]; K.bk = BK; p_ = 'hips'
for q, j in zip(('ba', 'bb', 'bc'), BK): K.pair(q, p_, j); p_ = q
b.ell('baR', lerp(BK[0], BK[1], .45) + V(-.012, .01, -.02), [.098, .240, .185], .07, al(BK[0], BK[1])); b.cap('bbR', BK[1], BK[2], .088, .042, .06); b.cap('bcR', BK[2], BK[3], .040, .018, .03); K.claws = []
K.mouth = lambda *a, **k: None      # no lips: the mouth is one short drawn line
K.long(1.0, .74, .88, .9, .86, .84); K.nos = []; K.nz = .66
SHAPE = [(-1.12, -.30), (-.62, .20), (-.04, .42), (.56, .36), (1.10, .08), (.78, -.26), (.24, -.42), (-.34, -.44), (-.84, -.38)]; EA, EL = (.110, .040, .165), (.86, .12, .50)
K.seat_eye(EA, EL, 12, .084, SHAPE); K.eyelid((0, 1, 2, 3, 4), .10, .0150, .0020, .016)
K.pair('ea', 'head', h(.135, .100, -.085))
b.cap('eaR', h(.105, .085, -.075), h(.180, .120, -.100), .048 * H, .034 * H, .03)
LZ = [V(0, .86, -.50), V(0, .68, -.92), V(0, .55, -1.32), V(0, .46, -1.72), V(0, .42, -2.12)]; p_ = 'hips'
for i, q in enumerate(LZ): p_ = B(f'tail{i}', p_, q)
VZ = [V(.20, .74, -1.00), V(.32, .58, -1.42), V(.42, .52, -1.90)]; p_ = 'ba'
for i, q in enumerate(VZ): K.pair(f'veil{i}', p_, q); p_ = f'veil{i}'
K.nline = catmull([V(0, 1.36, .10), *NK, h(0, .02, -.08)], 80); K.bline = catmull([NK[0], V(0, 1.30, -.3), V(0, 1.20, -.8), V(0, 1.05, -1.02)], 60); K.freeze()
# ================================================================ colour
SUN = h(0, .890, -.590); BLUE = ['#ffffff', '#dff4ff', '#a6dcff', '#6cc0fb', '#4ba6f3', '#4798ea']
def melt(P):
    """0 on the solid animal, 1 where it is only air. The border is torn into flat lenses, like the edge of a mirage."""
    y, z = P[:, 1], P[:, 2]; m = np.maximum((1.06 - y) * 1.5 * smooth(.30, -.10, z), (.02 - z) * .92 + (1.24 - y) * .95); lens = np.sin(y * 40 + 3.2 * np.sin(z * 4.1 + 1.) + 2. * np.sin(P[:, 0] * 6)) * (.5 + .5 * np.sin(z * 9 + y * 5)); return smooth(-.05, 1.15, m + .26 * lens), m + .16 * lens
def lost(A, N, q, P):
    """How far the skin itself has gone: hind legs below the knee, the lowest belly."""
    y, z = A[:, 1], A[:, 2]; w = noise3(P * V(1, 3.2, .7), 4.5, 3) - .5; on = np.abs(field(K.base, P)) < .006; return on * smooth(.0, 1., np.maximum((.80 - y) * 2.4, (-1.02 - z) * 1.9) * (z < -.30) + .8 * w * (z < -.5) - .04), '#ffffff', 0.
ML = [cKDTree(catmull([V(*p) for p in q], 160)) for q in (((.128, .118, .020), (.122, .085, .095), (.112, .040, .165), (.096, -.030, .250), (.080, -.080, .310)), ((0, .205, .050), (0, .180, .120), (0, .142, .200), (0, .110, .270)), ((0, .110, .270), (0, .072, .360), (0, .030, .450), (0, -.008, .540), (0, -.030, .590)))]
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 3., 3) - .5; c = ramp(['#dfe6fb', '#fbf7f2', '#ffffff', '#fffdf6'], N[:, 1] * .45 + .55 + .25 * w); e = np.zeros((n, 3)); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hd = (np.linalg.norm((q - V(0, -.03, .25)) * V(1.2, 1.2, .62), axis=1) < .42); Q = np.c_[x, y, z]; ink = hexc('#1d1230'); wob = 1 + .12 * (noise3(P, 40., 2) - .5)
    d, j = ML[0].query(Q); wd = np.interp(j / 159., [0, .25, .45, .8, 1], [.006, .030, .058, .034, .003]); mk = smooth(1.06, .94, d / wd * wob); d, j = ML[1].query(Q); wd = np.interp(j / 159., [0, .30, .55, .85, 1], [.034, .056, .046, .013, .009]); mk = np.maximum(mk, smooth(1.06, .94, d / wd * wob)); d, j = ML[2].query(Q); wd = np.interp(j / 159., [0, .2, .5, .85, 1], [.010, .024, .048, .056, .040]); mk = np.maximum(mk, smooth(1.05, .95, d / wd * wob)); mk = mk * hd; c = mix(c, ink, mk)
    c = mix(c, hexc('#54386a'), smooth(1.25, .7, np.linalg.norm((Q - V(0, -.058, .668)) / V(.040, .024, .040), axis=1)) * hd * .85); nl = np.linalg.norm((Q - V(.030 + .0 * 1, -.066, .664)) / V(.011, .013, .026), axis=1); c = mix(c, ink, smooth(1.15, .8, nl) * hd)
    s = np.abs(y + .112 + .12 * (.66 - z)); c = mix(c, hexc('#5a4068'), np.exp(-(s / .0034) ** 2) * smooth(.545, .575, z) * hd * .7)
    m, md = melt(P); m = m * (1 - hd); wc = ramp(BLUE, np.clip(md * .60, 0, 1)); li = np.exp(-((np.sin(P[:, 1] * 40 + 3.2 * np.sin(P[:, 2] * 4.1 + 1.) + 2. * np.sin(P[:, 0] * 6)) - .8) / .22) ** 2) * m * smooth(1.6, .3, md); wc = mix(wc, hexc('#eaf9ff'), li * .35); wc = mix(wc, hexc('#ffcf9e'), np.exp(-((md - .42) / .13) ** 2) * .62 + .35 * np.exp(-((md - 1.05) / .10) ** 2)); c = mix(c, wc, m); e += wc * (.46 * m * (1 + .5 * li))[:, None]
    gt = smooth(.048, .038, np.abs(A[:, 1] - .825 - .012 * np.sin(A[:, 2] * 60))) * (A[:, 2] > .20) * (A[:, 0] > .05); leg = smooth(.66, .30, A[:, 1]) * (A[:, 2] > .20) * (A[:, 0] > .05); lc = ramp(['#ffffff', '#a9dfff', '#4fb0f8', '#2f86e8', '#8fdcff'], (.70 - A[:, 1]) / .60); c = mix(c, lc, leg); e = mix(e, lc * .42, leg); c = mix(c, ink, gt * .92 * (1 - .0 * leg)); e = e * (1 - gt)[:, None]; hf = smooth(.178, .166, A[:, 1]) * (A[:, 2] > .20) * (A[:, 0] > .05); c = mix(c, hexc('#2c1c4c'), hf); e = mix(e, hexc('#4a3a9a') * .25, hf); rf = ruff(np.c_[A[:, 0], P[:, 1:]]) * (1 - hd); c = mix(c, hexc('#ffffff'), rf * .8); e += hexc('#f4ecff') * (.13 * (1 - np.clip(m, 0, 1)) * (1 - mk) * (1 - hf) * (1 - gt) * (1 - leg))[:, None]
    L = SUN - P; r = np.linalg.norm(L, axis=1); lt = np.clip((L / r[:, None] * N).sum(1) * .8 + .2, 0, 1) * np.exp(-(r / 1.0) ** 2) * (1 - mk); c = mix(c, hexc('#ffe3b4'), lt * .60); e += hexc('#ffb258') * (.42 * lt)[:, None]; return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#ffffff', '#ffffff', '#ffffff', 'fur', .046, .85, tone=.10, gap=.22, flow=lambda P, N: flow(P, N), nose=None, mouthc='#a98ab0', marks=[paint])
K.furpal('fur'); EDX = K.dec[0]; NOSE = h(0, -.050, .665)
def bone_of(P):
    A_ = b.arrays(); ids = [q[0] for q in b.bones]; best = np.full(len(P), 9.); o = np.zeros(len(P), int)
    for i in np.unique(A_[:, 1]).astype(int):
        z = A_[(A_[:, 1] == i) & (A_[:, 21] > 0)]
        if len(z): d = field(z, P); m = d < best; best[m] = d[m]; o[m] = i
    return np.array([ids[i][:-1] + 'R' if ids[i][-1] in 'LR' and ids[i][:-1] + 'R' in ids else ids[i] for i in o])
def headed(P): q = (P - HC) / H; return smooth(.46, .34, np.linalg.norm((q - V(0, -.02, .24)) * V(1, 1, .72), axis=1))
def keep(P, N): d = P - K.ep; ey = np.hypot(d @ EDX['u'], (d @ EDX['v']) * 1.3) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10 * H); return (ey > 1.38) & (np.linalg.norm((P - NOSE) * V(1, 1.2, 1), axis=1) > .058) & (melt(P)[1] + .25 * (noise3(P, 14., 2) - .5) < .80) & (P[:, 1] > .90) & (np.linalg.norm(P - h(.135, .100, -.085), axis=1) > .060)
def ruff(P): return smooth(.30, .10, np.linalg.norm((P - V(0, 1.36, .56)) * V(1.1, .62, 1.), axis=1)) * (P[:, 2] > .25)
def flow(P, N): f = headed(P)[:, None]; dn = unit3(P - NOSE) + V(0, -.12, -.1); nk = smooth(.10, .45, P[:, 2] + .4 * (P[:, 1] - 1.4))[:, None]; bd = V(0, -.35, -1.) * (1 - nk) + V(0, -1., -.45) * nk; return dn * f + bd * (1 - f)
def flen(P, N): f = headed(P); dn = np.linalg.norm(P - NOSE, axis=1); f = headed(P); dn = np.linalg.norm(P - NOSE, axis=1); return np.interp(dn, [.06, .22, .60], [.020, .032, .046]) * f + (.074 + .030 * ruff(P)) * (1 - f)
K.pelt([0, .70, -.75], [.40, 2.35, 1.75], keep, flow, flen, lambda P, N: .0040 + .170 * flen(P, N), lambda P, N: bone_of(P), lambda P, N: np.full(len(P), 'fur'), lift=.022, width=.24, sag=.05, n0=330000, m=2, sway=.16)
# ================================================================ crest, ears
K.pal('crest', ['#1d1230', '#2a1a46', '#45357e', '#6d7fd8'], glow=(0, .18)); K.pal('ear', ['#fdf8f2', '#fff4e4', '#f6e2dc', '#2a1a40'], rib='#f0b8a8'); K.pal('white', ['#ffffff', '#fbf7f2', '#ffffff'], glow=(0, .10))
for i in range(46):
    t = .16 + .83 * i / 45; j = int(t * 79); T = unit(K.nline[min(79, j + 1)] - K.nline[max(0, j - 1)]); u = unit(np.cross(T, X_)); u = u if u[1] > 0 else -u; p, nn = K.hit(K.nline[j], u, .5); L = np.interp(t, [.16, .45, .85, 1], [.13, .26, .25, .15]) * rg.uniform(.8, 1.2)
    for x in (-.018, 0, .018): d = unit(nn * .75 - T * .85 + X_ * x * 9); G.petal([p + X_ * x - nn * .02, p + X_ * x + d * L * .5 + nn * L * .10, p + X_ * x * 1.6 + d * L - T * L * .22], X_ if x == 0 else unit(X_ * np.sign(x) + nn * .4), .024, 'crest', 'neck' if t < .5 else 'neck2' if t < .93 else 'head', 'lock', m=6, q=3)
ea = [h(.150, .105, -.090), h(.270, .165, -.120), h(.390, .200, -.165), h(.480, .200, -.215)]; en = unit(V(.05, .15, 1.)); G.petal(ea, en, .056 * H, 'ear', 'eaR', 'leaf', cup=.75, m=16, q=9, mirror=True, th=.006); G.petal([q - en * .012 for q in ea], en, .060 * H, 'white', 'eaR', 'leaf', cup=.80, m=14, q=7, mirror=True, th=.004)
# ================================================================ two endless horns of light, and the sun they carry
B('orb0', 'head', SUN); K.pal('horn', ['#3a2450', '#a8683c', '#ffc46a', '#ffe9b0', '#fffbe8', '#ffffff', '#ffffff'], glow=(.12, 1.)); HNP = catmull([h(*p) for p in ((.050, .140, .000), (.072, .360, -.170), (.125, .750, -.500), (.190, 1.150, -.850), (.262, 1.560, -1.200))], 90); u = np.linspace(0, 1, 90)
G.tube(HNP, (np.interp(u, [0, .1, .5, .85, 1], [.040, .035, .025, .013, .002]) * (1 + .13 * np.cos(u * TAU * 40) * smooth(.27, .16, u))) * H, 'horn', 'head', seg=12, mirror=True, t=np.clip(u * 1.5, 0, 1))
def sheath(t, x): ax = np.abs(x); a = (.75 * np.exp(-(x / .16) ** 2) + .42 * np.exp(-ax / .30)) * smooth(1., .6, ax) * smooth(0., .22, t) * smooth(1., .93, t) * (.92 + .08 * np.sin(t * 60)); return ramp2(['#fffdf0', '#ffe9b0', '#ffc46a', '#ff9e58'], ax * 1.1), a, ramp2(['#fff6d8', '#ffdc90', '#ffae4c', '#ff8a48'], ax * 1.1)
G.tex('sheath', 96, 1024, sheath)
for a_ in (0, 60, 120): G.band('sheath', HNP, np.interp(np.linspace(0, 1, 9), [0, .2, .7, 1], [.07, .12, .13, .07]), V(np.cos(D(a_)), 0, np.sin(D(a_))), 'head', n=5, m=24, mirror=True)
def corona(t, x):
    r = np.hypot(x, 2 * t - 1); an = np.arctan2(2 * t - 1, x); ry = .5 + .3 * np.sin(an * 9 + .6) + .2 * np.sin(an * 16 + 2.1); a = .95 * smooth(.24, .16, r) + .85 * np.exp(-np.clip(r - .18, 0, 9) / .13) + .34 * ry * np.exp(-np.clip(r - .20, 0, 9) / .26); return ramp2(['#ffffff', '#ffe9a8', '#ffb850', '#ff8a3c', '#ff7450'], r * 1.5), np.clip(a, 0, 1) * smooth(1., .75, r), ramp2(['#fffdf0', '#ffdc80', '#ffa83c', '#ff7c30', '#ff6a48'], r * 1.5)
G.tex('corona', 384, 384, corona); K.pal('sun', ['#ffe08a', '#fff0b8', '#ffe9a0'], glow=1.); G.ball(SUN, .125, 'sun', 'orb0', seg=18, n=11)
for d in (V(.45, .1, .88), V(1, .1, -.2)): G.disc('corona', SUN, d, .62, 'orb0', k=4, seg=28)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffc870', '#fff6d0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 192, 192, star)
# ================================================================ three long low waves of shimmering air: one from the belly, one from each haunch
def heat(t, x):
    """Hot air over sand: long flat lenses, blue inside, apricot where they thin out, no edge anywhere."""
    ax = np.abs(x); wv = x + .10 * np.sin(t * 21 + 2 * x) + .05 * np.sin(t * 47 + 1.); s1 = nz(t, wv, 5., 3.4, 3, 3); s2 = nz(t, wv, 13., 7.5, 8, 3); st = smooth(.40, .66, .62 * s1 + .38 * s2); fine = np.exp(-((((wv * 3.1 + .55 * np.sin(t * 9 + 1.2) + .8 * s1) % 1) - .5) / .10) ** 2)
    body = smooth(1., .30, ax + .28 * (s1 - .5)) ; end = smooth(0., .10, t) * smooth(1., .45, t + .25 * (s2 - .5)); a = body * end * smooth(1., .72, t) * smooth(1., .70, ax) * (.34 + .50 * st + .26 * fine); ed_ = smooth(.30, .80, ax + .30 * (s2 - .5)) + .55 * smooth(.62, .95, t); c = ramp2(['#3f98f0', '#58b2f8', '#8ccffd', '#dcf3ff'], .10 + .70 * st + .35 * fine); c = mix(c, hexc('#ffc48c'), np.clip(ed_, 0, 1) * .85); c = mix(c, hexc('#ffffff'), fine * .35); return c, np.clip(a, 0, .86), c * .62
G.tex('heat', 384, 1536, heat)
def wts(Z_, k):
    o = []
    for i, (n_, z0) in enumerate(k): a = np.ones_like(Z_) if i == 0 else smooth(k[i - 1][1], z0, Z_); c = np.zeros_like(Z_) if i == len(k) - 1 else smooth(z0, k[i + 1][1], Z_); o.append((n_, a * (1 - c)))
    return o
def wave(C, wd, tilt, k, amp, ph, mirror=False, m=60, n=13):
    """A low rolling sheet: it swells along its way and falls off to both sides like a flat hill."""
    C = [V(*q) for q in C]; C = catmull([V(q[0], q[1], q[2] if q[2] > -.7 else -.7 + (q[2] + .7) * .74) for q in C], m); u_ = np.linspace(0, 1, m)[:, None]; x = np.linspace(-1, 1, n)[None]; W = PchipInterpolator(np.linspace(0, 1, len(wd)), wd)(u_) * (1 + .50 * smooth(.12, .45, u_)); T = unit3(np.gradient(C, axis=0)); S = unit3(np.cross(T, Y_)); S = S * np.sign(S[:, :1] + 1e-9); roll = amp * smooth(.08, .45, u_) * np.sin(u_ * 15 + ph + .9 * x); P_ = C[:, None] + S[:, None] * (W * x)[..., None] + Y_ * (roll - W * .38 * np.abs(x) ** 1.8 + W * tilt * x)[..., None]; N_ = unit3(np.cross(np.gradient(P_, axis=0), np.gradient(P_, axis=1))); N_ = N_ * np.sign(N_[..., 1:2] + 1e-9); G.sheet('heat', P_, wts(P_[..., 2], k), unit3(N_ + Y_), mirror=mirror)
KC = [('chest', .20), ('spine', -.25), ('tail0', -.60), ('tail1', -1.05), ('tail2', -1.45), ('tail3', -1.85), ('tail4', -2.25)]; KS = [('baR', -.80), ('veil0R', -1.15), ('veil1R', -1.60), ('veil2R', -2.05)]
for i in range(4): f_ = i / 3; wave([(0, .98 - .05 * i, .30 - .22 * i), (0, .84 - .05 * i, -.25 - .1 * i), (0, .66 - .035 * i, -.95), (0, .52 - .03 * i, -1.70), (0, .43 - .02 * i, -2.45 - .10 * i), (0, .46 + .03 * i, -3.20 + .18 * i)], [.05, .17 + .03 * i, .30 + .05 * i, .42 + .05 * i, .40, .16], 0., KC, .040 + .012 * i, 1.7 * i)
for i in range(4): wave([(.150 + .01 * i, 1.02 - .06 * i, -.74), (.185, .86 - .05 * i, -1.02), (.27, .69 - .04 * i, -1.50), (.40 + .02 * i, .58 - .035 * i, -2.05), (.48 + .03 * i, .55 - .02 * i, -2.65 - .08 * i), (.42 + .05 * i, .66 - .03 * i, -3.25 + .2 * i)], [.07, .13 + .02 * i, .21 + .03 * i, .28 + .04 * i, .25, .08], -.22 + .08 * i, KS, .045 + .010 * i, .8 + 1.9 * i, True)
# the hooves leave the ground as the same hot air
for k in range(3): a_ = (k + .5) / 3 * np.pi; o = V(np.cos(a_), .5 * np.sin(a_), 0); G.band('heat', [lerp(FR[2], FR[3], .3), FR[3] + V(0, .02, -.14), FR[3] + V(0, .07, -.46)], [.035, .055, .03], o, 'fcR', m=10, n=5, mirror=True)
# ================================================================ the eye: dark and deep, one ember of dusk at the bottom
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .0, -.01, .80; r = np.hypot(x - ix, y - iy) / ir; dy = (y - iy) / ir
    c = ramp2(['#e8924a', '#a4542e', '#5c2a34', '#331832', '#1c0e26'], .42 + .55 * dy); c = mix(c, hexc('#160a20'), smooth(.88, 1.02, r) * .95); e = c * (.42 * smooth(.3, -.9, dy) * smooth(1., .85, r))[..., None]; p = smooth(1.10, .88, np.sqrt(((x - ix) / (.60 * ir)) ** 2 + ((y - iy) / (.44 * ir)) ** 2)); c = mix(c, hexc('#0c0516'), p); e = e * (1 - p)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1a0f2c'), c.shape), c, inn); e = e * inn[..., None]; up = .03 + .07 * smooth(-.10, .30, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.60, .44), calm=.6, edge=.08, glow=.8)
hero_.eye_paint = eye
# ================================================================ the pose: neck thrown forward, one water leg folded, one reaching
K.pose = dict(hips=[D(5), 0, 0], spine=[D(-4), 0, 0], chest=[D(-6), 0, 0], neck=[D(5), .06, 0], neck2=[D(3), .10, D(2)], head=[D(18), .12, D(5)], eaR=[0, D(18), D(-8)], eaL=[0, D(-24), D(10)], tail1=[0, D(-7), 0], tail2=[0, D(-9), 0], tail3=[0, D(4), 0], tail4=[0, D(12), 0], baR=[D(-6), D(-5), 0], baL=[D(12), D(-4), 0], veil0R=[0, D(-5), 0], veil0L=[0, D(-8), 0], veil1L=[0, D(-8), 0], veil2R=[0, D(8), 0])
PB = lambda n: (n, b.bones[b.names[n]][2]); _, Gc = world(K, [PB('hips'), PB('spine'), PB('chest')], V(0, 0, 0)); aim(K, 'f', FR, [(.08, -.34, .94), (.02, -.80, -.60), (0, -.10, -.99)], 1, Gc); aim(K, 'f', FR, [(-.10, -.30, .95), (-.03, -.26, .96), (0, -.52, .85)], -1, Gc)      # one folded, one reaching
from wonder import wonder
wonder(K, ends=[lost], into='mist', flow=['crest'], trace='ripples', power='orb0', reach=.30)
G.install(); K.save(res=.0080, tris=36000)
