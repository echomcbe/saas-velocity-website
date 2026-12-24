"""ELECTRIC 1. SILVERTHRUM, the drummer under the storm.
Power: his fists. Lightning wakes in the knuckles, leaps from fist to fist and up into the drums, and Six In A Circle strikes it down out of all six.
One idea: he is not an ape under a storm, he IS the storm. A thunderhead that sat down one night, took the shape of an ape and began to beat time.
Impossible body: towers of boiling cloud rise from his back and shoulders, silver where the moon would touch them, violet and indigo below, lit from inside by slow lightning. His legs are cloud that thins into mist before it reaches the ground.
Where the cloud pours down his arms it is pressed together until it is dark and heavy, and the light breaks out through the cracks: the arms are the storm's strength and his strongest shape.
Something that cannot be: six drums made of thunderheads float around him, each skin a storm seen from above, sparks jump from one to the next, and rain falls out of his belly and disappears before it lands.
His story: the ring is open above his peaks. Nobody drums there, only the lightning crosses.
Face: his own, not a copy of an ape: calm, broad, gentle, brows of silver cloud, a cloud beard, and narrow eyes deep under the brow, where lightning glows far inside the cloud.
60 storm indigo and violet, 30 silver, 10 lightning yellow, the only thing that glows."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
@njit(fastmath=True)
def _ray(A, o, d, far):
    """First skin point from o along d, and its normal. One thread: thousands of tiny parallel jobs crawl on a busy machine."""
    t = far
    for i in range(240):
        q = far * i / 239.
        if _field(A, o[0] + d[0] * q, o[1] + d[1] * q, o[2] + d[2] * q) > 0: t = q; break
    p = o + d * t; e = .0015; n = np.array([_field(A, p[0] + e, p[1], p[2]) - _field(A, p[0] - e, p[1], p[2]), _field(A, p[0], p[1] + e, p[2]) - _field(A, p[0], p[1] - e, p[2]), _field(A, p[0], p[1], p[2] + e) - _field(A, p[0], p[1], p[2] - e)]); return p, n / (math.sqrt((n * n).sum()) + 1e-12)
@njit(parallel=True, fastmath=True)
def owner(A, P):  # which billow a point of the skin belongs to, and how much further the next one is
    O = np.zeros((len(P), 3))
    for q in prange(len(P)):
        a, b_, k = 1e3, 1e3, 0
        for i in range(len(A)):
            if A[i, 21] < 0: continue
            if abs(abs(P[q, 0]) - A[i, 2]) > .6 or abs(P[q, 1] - A[i, 3]) > .7 or abs(P[q, 2] - A[i, 4]) > .7: continue
            e = _prim(A, i, abs(P[q, 0]), P[q, 1], P[q, 2])
            if e < a: b_ = a; a = e; k = i
            elif e < b_: b_ = e
        O[q, 0] = k; O[q, 1] = a; O[q, 2] = min(b_, 9.) - a
    return O
@njit(parallel=True, fastmath=True)
def cells(P, s):  # small round puffs that melt into each other: 0 in the valleys, 1 on the domes
    O = np.zeros(len(P))
    for q in prange(len(P)):
        X = P[q] / s; I = np.floor(X); a = 0.
        for i in range(-1, 2):
            for j in range(-1, 2):
                for k in range(-1, 2):
                    c = I + np.array([i, j, k]); h = np.sin(c[0] * 127.1 + c[1] * 311.7 + c[2] * 74.7) * 43758.5453; h2 = np.sin(c[0] * 269.5 + c[1] * 183.3 + c[2] * 246.1) * 43758.5453; h3 = np.sin(c[0] * 113.5 + c[1] * 271.9 + c[2] * 124.6) * 43758.5453
                    e = (c[0] + h - math.floor(h) - X[0]) ** 2 + (c[1] + h2 - math.floor(h2) - X[1]) ** 2 + (c[2] + h3 - math.floor(h3) - X[2]) ** 2; a += math.exp(-7. * e)
        t = max(0., 1 - max(0., -math.log(a + 1e-9) / 7.) / .75); O[q] = t * t * (3 - 2 * t)
    return O
def billow(P, s): return cells(P + (noise3(P, 9., 2) - .5)[:, None] * .05 + np.c_[noise3(P, 2.2 / s, 2) - .5, noise3(P + 7., 2.2 / s, 2) - .5, noise3(P + 13., 2.2 / s, 2) - .5] * s * .9, s)
K = Beast('electric_01'); GLOW = '#6a78d8'; b = K.b; B = b.bone; rnd = np.random.default_rng(11); UP = V(0, 1, 0); K.shade = (.74, .66, .90)
K.pal('arc', ['#ffd84a', '#fff6c4', '#ffd84a'], glow=.9); K.pal('rain', ['#8fa4e8', '#dfe9ff', '#9fb4f0'], glow=.34, rough=.25); K.pal('wait', ['#aebcf4', '#eef3ff'], glow=.50, rough=.3); K.pal('puff', ['#ffffff']);  K.pal('skinD', ['#ffffff']); K.pal('band', ['#ffffff'])
CLOUD = ['#17174a', '#2b2878', '#4d3da6', '#7a63cc', '#a29fe2', '#cfd3f4']
# ------------------------------------------------------------ bones: an ape that rests on its knuckles
K.S, K.L, K.H = 1.5, .4, 1.36; H = K.H; K.hc = V(0, 1.640, .560); NK = V(0, 1.50, .18); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .82, -.44]); B('spine', 'hips', [0, 1.02, -.28]); B('chest', 'spine', [0, 1.22, -.12]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.12, -.16)); B('jaw', 'head', K.hc + V(0, -.14, .02)); B('tail0', 'hips', [0, 1.02, -.80]); B('tail1', 'tail0', [0, 1.12, -1.10])
S_, E_, W_ = V(.56, 1.45, .02), V(.88, .92, -.02), V(.765, .345, .235); A_, N_, F_ = V(.200, .80, -.42), V(.400, .47, -.17), V(.365, .130, -.38)
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
# ------------------------------------------------------------ cumulus: every dome carries smaller domes on its open side, and those carry smaller ones again
def cumulus(bn, parents, out=None, lim=.0, k0=.05, up=.55, mid=V(0, 1.15, -.20), big=.56, small=.17, n=34, sink=.62, melt=.20):
    P_ = [(V(*c), r) for *c, r in parents]; got = []
    for c, r in P_: b.ell(bn, c, V(1, 1, 1) * r, k0)
    for f in big * 1.12 * (small * .62 / (big * 1.12)) ** (np.linspace(0, 1, n) ** 1.25):
        for i, (c, r) in enumerate(P_):
            o = unit((unit(c - mid) if out is None else V(*out)) + UP * up); rr = f * r * rnd.uniform(.72, 1.30)
            for _ in range(14):
                d = unit(rnd.normal(size=3)); q = c + d * (r * 1.05 - rr * sink)
                if d @ o < lim: continue
                if q[0] < rr * .55: q[0] = 0.
                if any(np.linalg.norm(q - c2) < r2 * .96 for j, (c2, r2) in enumerate(P_) if j != i) or any(np.linalg.norm(q - g) < (rr + g2) * .66 for g, g2 in got): continue
                got.append((q, rr)); b.ell(bn, q, V(1, .95, 1) * rr, .010 + melt * min(rr, .085) * rnd.uniform(.7, 1.15)); break
BUN = np.random.default_rng(77)
def bunch(bn, c, r, d0, n=8, wide=.60, top=.54, low=.25, melt=.62):
    """One middle puff, and round it smaller and smaller ones, like the edge of a cumulus."""
    n = max(4, n - 3); c, d0 = V(*c), unit(V(*d0)); e1 = unit(np.cross(d0, V(.3, .2, .9))); e2 = np.cross(d0, e1)
    for i in range(n):
        f = top * (low / top) ** (i / max(1, n - 1)); a = i * 2.4 + BUN.uniform(-.5, .5); w = 0 if i == 0 else wide * (.45 + .55 * i / n) * BUN.uniform(.8, 1.15); d = unit(d0 + (e1 * np.cos(a) + e2 * np.sin(a)) * np.tan(w)); rr = r * f * BUN.uniform(.62, 1.38); q = c + d * (r * 1.02 - rr * .52)
        if abs(q[0]) < rr * .5: q[0] = 0.
        b.ell(bn, q, V(BUN.uniform(1., 1.25), BUN.uniform(.78, 1.), 1.) * rr, .008 + melt * rr)
i0 = len(b.p); b.ell('chest', [0, 1.22, -.02], [.44, .32, .34], .10, rot(20)); b.ell('spine', [0, .98, -.16], [.40, .27, .38], .12, rot(24)); b.ell('hips', [0, .84, -.42], [.33, .22, .28], .10); b.cap('neck', [0, 1.46, .08], K.hc + V(0, -.02, -.12), .27, .20, .10); mark('core', i0); i0 = len(b.p); cumulus('spine', [(.17, .90, .02, .215), (0, .84, -.14, .220), (.26, 1.02, -.18, .215)], out=(.5, -.8, .25), up=0, lim=-.2, n=20, small=.28, melt=.35); cumulus('chest', [(.36, 1.20, .06, .205)], out=(.8, 0, .5), up=0, n=20, small=.28, melt=.35); mark('base', i0)  # drumorb: every drum hangs on its own bone. (Bones called orb0, orb1 ... would circle, and the drums on this arc would pass through his body)
i0 = len(b.p)
cumulus('chest', [(0, 1.62, -.26, .42), (0, 1.98, -.36, .39), (0, 2.30, -.48, .30), (.07, 2.53, -.58, .200), (0, 2.70, -.66, .110), (.38, 2.04, -.32, .29), (.50, 2.27, -.40, .200), (.57, 2.43, -.46, .115)], big=.66, small=.34, sink=.76, melt=.60, n=15)
SOFT = dict(big=.66, small=.36, sink=.78, melt=.62, k0=.12)  # big quiet masses, they flow into each other
cumulus('chest', [(.34, 1.68, -.14, .34), (.60, 1.82, -.12, .285), (.73, 2.03, -.18, .125), (.36, 1.48, .16, .195), (.44, 1.42, -.24, .24)], n=12, **SOFT)
cumulus('neck', [(0, 1.84, .10, .275), (.24, 1.76, .12, .225), (.33, 1.58, .24, .185)], up=.5, n=12, **SOFT)
cumulus('hips', [(0, 1.20, -.64, .350), (.26, 1.08, -.55, .270), (.31, .86, -.50, .200)], up=.35, n=12, **SOFT); cumulus('tail0', [(0, 1.08, -.93, .240), (.14, .95, -.86, .185)], up=.3, n=12, **SOFT); cumulus('tail1', [(0, 1.05, -1.12, .150)], up=.3, n=10, **SOFT)
cumulus('faR', [(*(S_ + V(.05, .05, -.02)), .270), (*lerp(S_, E_, .40), .225), (*lerp(S_, E_, .78), .200)], out=(.9, .1, .10), lim=-.75, up=.15, n=11, **SOFT); cumulus('fbR', [(*(E_ + V(.02, .0, -.02)), .190), (*lerp(E_, W_, .20), .185)], out=(.7, .5, .3), lim=-.55, up=0, n=9, **SOFT)
cumulus('baR', [(*A_, .235), (*lerp(A_, N_, .55), .220), (*N_, .190)], out=(.6, .0, .6), lim=-.8, up=.1, n=11, **SOFT); cumulus('bbR', [(*lerp(N_, F_, .35), .160), (*lerp(N_, F_, .72), .125)], out=(.7, 0, .3), lim=-1.1, up=0, n=10, small=.40, melt=.35)
for bn_, c_, r_, d_, n_ in (('chest', (.60, 1.80, -.12), .275, (.75, .55, .45), 9), ('chest', (.60, 1.80, -.12), .275, (.55, .20, -.85), 7), ('chest', (.72, 1.97, -.18), .165, (.8, .7, .1), 7), ('chest', (.34, 1.68, -.14), .37, (.15, .75, .75), 8), ('chest', (0, 1.98, -.36), .41, (.55, .35, .75), 8), ('chest', (0, 1.62, -.26), .44, (.45, .30, -.85), 8), ('chest', (.50, 2.27, -.40), .215, (.75, .15, .5), 7),
                            ('faR', S_ + V(.05, .05, -.02), .285, (.95, -.05, .25), 9), ('faR', lerp(S_, E_, .40), .240, (.80, .0, -.65), 7), ('faR', lerp(S_, E_, .78), .212, (.90, -.25, .40), 8), ('fbR', E_ + V(.02, 0, -.02), .200, (.75, -.45, -.50), 6), ('hips', (.26, 1.08, -.55), .285, (.80, .30, -.45), 8), ('baR', A_, .250, (.85, .1, .45), 7), ('baR', lerp(A_, N_, .55), .232, (.65, -.1, .70), 7)): bunch(bn_, c_, r_, d_, n_)
FT = V(F_[0], 0, F_[2])
for x, y, z, r in ((0, .080, .0, .130), (.05, .060, .150, .105), (-.12, .050, .070, .090), (.150, .050, .030, .095), (.01, .050, -.150, .090), (.120, .034, .235, .062), (-.080, .034, .225, .056), (.250, .030, .110, .052), (-.205, .028, .120, .046), (.205, .028, -.110, .050), (-.140, .028, -.090, .046)): b.ell('bcR', FT + V(x, y, z), V(1.35, .52, 1.35) * r, .030)  # the leg ends as mist that spreads on the ground
mark('cloud', i0)
# ------------------------------------------------------------ arms: the same cloud, pressed together until it is dark and heavy
def fist(bn, w, d, dors, k=1.):
    d = unit(d); f = unit(dors - d * np.dot(dors, d)); s = np.cross(f, -d) * 1.; s = s if s[0] > 0 else -s; q = lambda x, u, z: w + (s * x + d * u + f * z) * k; b.ell(bn, q(0, .075, .012), V(.128, .098, .082) * k, .04, np.stack([s, d, f], 1))
    for i, (x, r, dn) in enumerate(((-.090, .044, .0), (-.031, .047, .010), (.031, .046, .006), (.088, .040, -.006))):
        a, c, e, g_ = q(x, .125 + dn, .070), q(x * 1.04, .232 + dn, .072), q(x * 1.0, .250 + dn * .6, -.018), q(x * .92, .165, -.060)
        K.fpt += [(c, r * .92 * k), (e, r * .84 * k)]; b.cap(bn, a, c, r * .94 * k, r * .88 * k, .008); b.ell(bn, a + f * .008 * k, V(.050, .046, .046) * k * (r / .045), .014, np.stack([s, d, f], 1)); b.cap(bn, c, e, r * .88 * k, r * .82 * k, .006); b.cap(bn, e, g_, r * .84 * k, r * .72 * k, .008); K.kn.append(a)
    t0, t1, t2 = q(-.095, .040, .0), q(-.158, .110, .040), q(-.140, .185, .062); b.cap(bn, t0, t1, .046 * k, .042 * k, .03); b.cap(bn, t1, t2, .040 * k, .033 * k, .010); K.nail.append((bn, t2 + d * .020 * k - s * .012 * k, unit(d + f * .3), unit(-s + f * .5), .024 * k))
K.kn, K.nail, K.fpt = [], [], []; HD = unit(V(-.02, -1, .10)); i0 = len(b.p)
b.cap('fbR', E_, W_, .150, .122, .05); b.ell('fbR', lerp(E_, W_, .34) + V(.015, 0, .01), [.205, .275, .205], .05, align(W_ - E_)); b.ell('fbR', lerp(E_, W_, .78), [.150, .16, .150], .05, align(W_ - E_)); b.ell('fbR', E_ + V(.02, .0, -.04), [.140, .145, .140], .05); fist('fbR', W_, HD, V(.10, .1, 1.), 1.26); mark('arm', i0)
# the softest masses first: the field looks only at near neighbours, so a hard small dome before a soft big one would leave a seam
od_ = sorted(range(len(b.p)), key=lambda i: -b.p[i][-2]); inv_ = {o: n for n, o in enumerate(od_)}; b.p[:] = [b.p[i] for i in od_]; GR = {n: [inv_[i] for i in v] for n, v in GR.items()}
# ------------------------------------------------------------ head: an old king. A strong muzzle far in front, cheek bones, broad nostrils, a heavy jaw, small eyes deep under the ledge
c, e = K._c, K._e; K.nz = .27; K.nos = []; h = K.h; i0 = len(b.p)
e('head', (0, .06, -.04), (.200, .196, .215), .06); e('head', (.112, -.040, .060), (.092, .125, .125), .07); e('head', (0, -.074, .190), (.120, .074, .150), .060); e('head', (.066, -.094, .222), (.068, .050, .090), .050)
c('head', (.0, .092, .222), (.080, .108, .212), .040, .042, .035); c('head', (.080, .108, .212), (.150, .084, .155), .042, .036, .030); c('head', (.150, .084, .155), (.192, .030, .080), .034, .026, .040)
c('head', (.076, -.026, .205), (.142, -.012, .135), .028, .036, .040); c('head', (.142, -.012, .135), (.190, -.030, .040), .036, .026, .050)  # cheek bone
c('head', (0, .060, .200), (0, -.014, .290), .028, .031, .045)  # the long broad bridge
EY, ER = V(.0870, .0300, .1285), .0515; D0 = unit(V(.18, -.02, .98)); LK = ER / .0585; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .050)), V(.058, .038, .046) * H, .024 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 13)
    for i in range(12): t = np.sin(np.pi * (i + .5) / 12) ** .5; c('head', Q[i], Q[i + 1], rad * (.55 + .45 * t), rad * (.55 + .45 * t), sm)
# U0 points outward: narrow eyes that rise to the outer corner, the upper lid is heavy
UPL, LOL = [(-.0550, -.0130), (-.035, .0050), (-.004, .0175), (.030, .0195), (.0560, .0050)], [(-.0550, -.0170), (-.031, -.0280), (.002, -.0325), (.031, -.0240), (.0555, -.0010)]
lid([(x, y + .030) for x, y in UPL], .0135, 1.02, .012); lid([(x, y + .0145) for x, y in UPL], .0110, 1.05, .008); lid(UPL, .0062, 1.09, .005); lid([(x, y - .022) for x, y in LOL], .0100, 1.0, .012); lid(LOL, .0054, 1.06, .005)
A1 = b.arrays(); fz = lambda x, y: float((_ray(A1, h(x, y, .08), V(0, 0, 1.), .6)[0][2] - K.hc[2]) / H)  # how far the face reaches forward at this place
e('head', (0, -.034, fz(0, -.034) - .004), (.026, .0140, .011), .014); NW = catmull([V(x, y, fz(x, y) + o) for x, y, o in ((.008, -.026, -.004), (.030, -.025, -.003), (.047, -.034, -.005), (.048, -.046, -.007), (.036, -.054, -.007))], 9); NR = np.interp(np.arange(9), [0, 3, 5, 8], [.0070, .0098, .0100, .0062])
for i in range(8): c('head', NW[i], NW[i + 1], NR[i], NR[i + 1], .013)
c('head', (0, -.040, fz(0, -.040)), (0, -.058, fz(0, -.058) - .001), .0072, .0056, .012); b.cut('head', h(.0255, -.0430, fz(.0255, -.0430) + .008), V(.0125, .0068, .022) * H, .006 * H, rot(14, 4, 14))
e('jaw', (0, -.180, .176), (.126, .052, .142), .05); e('jaw', (.092, -.178, .150), (.058, .054, .125), .05); e('jaw', (.080, -.154, .264), (.026, .020, .024), .022)
MY = lambda x: -.1420 + .0040 * np.exp(-(x / .02) ** 2) - .0060 * smooth(.085, .160, x)  # wide, closed, calm
A0 = b.arrays(); UL, LL_ = [], []
for a in np.radians(np.linspace(0, 84, 15)):
    q, n = _ray(A0, h(0, -.142, .16), V(np.sin(a), 0, np.cos(a)), .5); x = q[0] / H; y = float(MY(x)); k = float(smooth(84, 52, np.degrees(a))); z = (q - K.hc) / H; n = unit(V(n[0], 0, n[2])); UL.append((V(z[0], y + .0150, z[2]) - n * .0150, .0148 * (.60 + .40 * k))); LL_.append((V(z[0], y - .0145, z[2]) - n * .0165, .0145 * (.60 + .40 * k)))
K.my = lambda P: K.hc[1] + MY(np.abs(P[:, 0]) / H) * H; K.mz = (.0, .50); mark('face', i0)
# brows, hair and beard are cloud too
i0 = len(b.p); hq_ = lambda *q: (*h(*q[:3]), q[3] * H)
for x, y, z, r in ((0, .166, .186, .0400), (.052, .186, .184, .0400), (.104, .180, .164, .0420), (.152, .150, .128, .0420), (.190, .104, .092, .0400), (.212, .048, .060, .0370)): b.ell('head', h(x, y, z), V(1.05, .92, .95) * r * H, .022)
for bn_, x, y, z, a_, r in (('head', .216, -.030, .050, -8, .054), ('head', .196, -.100, .090, 12, .056), ('head', .168, -.066, .140, 5, .034), ('head', .182, -.020, .112, 0, .032), ('head', .184, -.066, .112, 6, .036), ('head', .158, -.120, .160, 15, .030), ('jaw', .165, -.180, .110, 34, .060), ('jaw', .150, -.196, .200, 46, .044), ('jaw', .118, -.222, .256, 60, .044), ('jaw', .068, -.240, .292, 74, .046), ('jaw', .018, -.246, .304, 84, .046)): b.ell(bn_, h(x, y, z), V(.90, 1.15, .95) * r * H, .040, rot(0, 0, -a_))  # cheeks and chin roll away into cloud, big and soft
cumulus('jaw', [hq_(.075, -.292, .215, .098), hq_(.0, -.325, .255, .098), hq_(.034, -.405, .215, .076), hq_(0, -.480, .185, .054)], out=(0, -.4, .9), up=0, lim=-.5, n=20, small=.32, mid=h(0, -.25, 0), melt=.22)  # the beard is a small rain cloud that hangs lowest in the middle
for x, y, z, r, k in ((0, .140, .236, .0340, .046), (0, .092, .256, .0320, .040), (.046, .138, .236, .0420, .046), (.112, .164, .208, .0540, .046), (.180, .146, .156, .0480, .046), (.034, .074, .262, .0330, .030), (.086, .096, .256, .0440, .026), (.140, .106, .224, .0440, .026), (.188, .088, .168, .0400, .026), (.214, .040, .110, .0350, .026)): b.ell('head', h(x, y, z), V(1.14, .88, 1.14) * r * H, k, rot(0, 0, 10))  # the brow: two rolling ridges of cloud that meet in a dip
BRW = range(len(b.p) - 10, len(b.p))  # only the ledge itself is silver
rnd.uniform(size=5); cumulus('head', [hq_(0, .240, .070, .120), hq_(.110, .220, .040, .115), hq_(0, .270, -.070, .175), hq_(.145, .215, -.085, .155), hq_(.235, .085, -.080, .140), hq_(.250, -.055, -.050, .125), hq_(.210, -.165, .000, .100)], up=.35, mid=h(0, 0, .02), lim=-.15, big=.66, small=.34, sink=.76, melt=.62, n=14); cumulus('jaw', [hq_(.150, -.240, .050, .076)], out=(0, -.5, .8), up=0, lim=-.35, n=14, small=.35, melt=.45, mid=h(0, -.1, 0))
for bn_, (*c_, r_), d_, n_ in (('head', hq_(0, .240, .070, .125), (.35, .85, .45), 8), ('head', hq_(.145, .215, -.085, .165), (.75, .65, .10), 8), ('head', hq_(.235, .085, -.080, .150), (.95, .10, .30), 8), ('head', hq_(.250, -.055, -.050, .133), (.95, -.25, .20), 7), ('head', hq_(0, .270, -.070, .185), (.30, .85, -.45), 7), ('head', hq_(.210, -.165, .0, .108), (.85, -.40, .35), 7), ('jaw', hq_(.075, -.292, .215, .104), (.80, -.30, .50), 7), ('jaw', hq_(.0, -.325, .255, .104), (.25, -.35, .90), 6), ('jaw', hq_(.034, -.405, .215, .082), (.70, -.35, .60), 6)): bunch(bn_, c_, r_, d_, n_)
mark('hair', i0)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.046 * H))
from eyes import alive
def eyeballs(iris, one, S=384):
    """Round eyes behind sculpted lids. The iris ripples outward in rings, like a drum skin that was touched a moment ago."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.12 * m + .05, -.10, 1.)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.
        RI, PU = 78., 15.; ir = smooth(RI + 6., RI - 6., ro); u_ = np.clip(ro / RI, 0, 1); an = np.arctan2(y, x); wb = noise3(np.c_[(np.cos(an) * 1.5).ravel(), (np.sin(an) * 1.5).ravel(), (ro * .13).ravel()], 1., 3).reshape(S, S) - .5; w2 = noise3(np.c_[(np.cos(an) * 3).ravel(), (np.sin(an) * 3).ravel(), (ro * .20 + 9).ravel()], 1., 3).reshape(S, S) - .5
        ln = lambda k_, ph, wd: smooth(wd, wd * .3, np.abs(((an / 6.2832 * k_ + ph + 1.0 * wb + .45 * w2) % 1) - .5) / k_ * ro * 6.2832 / 10.); bl = np.clip(np.maximum(ln(5, .1, .24), .6 * ln(9, .4, .13) * smooth(.3, .6, u_)), 0, 1) * smooth(.95, .55, u_); far = np.exp(-(u_ / .66) ** 2) * (1 + 1.2 * w2)
        I = mix(mix(hexc('#3a1a6a'), hexc('#c05a18'), smooth(.95, .45, u_ + .4 * wb)), hexc('#ffc04a'), np.clip(far * 1.15, 0, 1)); I = mix(I, hexc('#fffbe0'), bl * .85); pu = smooth(PU + 2., PU - 2., np.hypot(x, y / 1.2) * 80.); c_ = mix(np.broadcast_to(hexc('#2a1250'), I.shape), I, ir); c_ = mix(c_, np.broadcast_to(hexc('#07061a'), c_.shape), pu); em = I * (ir * (1 - pu) * np.clip(.20 + .85 * far + .85 * bl, 0, 1))[..., None]
        c_, em = alive(c_, em, x * 1.078, y * 1.078, iris=(0, 0, .80), pupil=(PU / 80 * 1.078 / .80, PU / 80 * 1.078 / .80 * 1.2), calm=.6, fibre=.7, glow=1.25, top=.34); cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.18)
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ torn wisps: at his edge the cloud comes apart and streams away, up and back
WG = np.random.default_rng(31)
from skywind import Air
air = Air(K); WF = unit(V(.42, .10, 1.))
def wisp(o, d, bn, L_, w, wind=(.35, .45, -.75), far=.9, n=3):  # a scrap of cloud that comes loose: three soft puffs, smaller and smaller, gone at their rims
    p, nn = K.hit(V(*o), V(*d), far); t = unit(unit(V(*wind)) * .7 + nn * .75); s_ = unit(np.cross(t, WF)) * WG.uniform(-.25, .25)
    sp = [(p - nn * w * .55, w * 2.3), (p + t * L_ * .34 + s_ * L_ * .25, w * 1.7), (p + (t + UP * .15) * L_ * .74 + s_ * L_ * .8, w * 1.05)][:n]; air.bank([(V(max(c[0], .02), c[1], c[2]), q * WG.uniform(.9, 1.15)) for c, q in sp], WF, bn, seed=int(WG.integers(1, 999)), m=10, e0=.20, own=.12)
# (scraps here looked like flakes round the face and arms) for a, z, l, w in ((8, -.02, .20, .034), (30, -.05, .24, .036), (52, -.06, .22, .034), (74, -.05, .25, .036), (97, -.03, .21, .032), (122, .0, .19, .030)): f = np.radians(a); wisp(h(0, .02, z), (np.sin(f), np.cos(f), -.05), 'head', l, w)
for o, d, bn, l, w in (((.60, 1.80, -.12), (.9, .45, .1), 'chest', .30, .046), ((.60, 1.80, -.12), (.35, .9, .2), 'chest', .28, .042), ((.72, 1.97, -.18), (.7, .7, .1), 'chest', .24, .034), ((.50, 2.27, -.40), (.9, .3, .1), 'chest', .24, .034), ((.30, 2.02, -.36), (.8, .5, .3), 'chest', .28, .042), ((0, 2.30, -.48), (.7, .6, .2), 'chest', .24, .036), (S_ + V(.05, 0, -.02), (1, .1, .1), 'faR', .30, .046), (lerp(S_, E_, .5), (1, -.1, -.2), 'faR', .27, .042), (lerp(S_, E_, .85), (1, -.2, -.1), 'faR', .22, .036), ((.26, 1.08, -.55), (.9, .2, -.3), 'hips', .26, .042), ((0, 1.08, -.93), (.4, .6, -.7), 'tail0', .24, .036)): wisp(o, d, bn, l, w)
# (scraps here looked like flakes round the face and arms) for t_, a_ in ((.24, 10), (.34, 62), (.22, 118), (.36, 175), (.26, 236), (.34, 300)): f = np.radians(a_); d_ = unit(W_ - E_); e1_ = unit(V(1, 0, 0) - d_ * d_[0]); wisp(lerp(E_, W_, t_), e1_ * np.cos(f) + np.cross(d_, e1_) * np.sin(f), 'fbR', .17, .040, wind=tuple(d_ * 1.3), far=.5, n=2)  # where the cloud ends at the forearm it frays
# (scraps here looked like flakes round the face and arms) for d, l, w in (((.9, -.1, .3), .16, .024), ((.75, -.6, .35), .18, .026), ((.35, -.9, .3), .17, .024)): wisp(h(0, -.38, .21), d, 'jaw', l, w, wind=(.22, -.80, -.25), far=.5)
# (scraps here looked like flakes round the face and arms) for y_, z_, l_, w_ in ((.075, .02, .10, .026), (.010, .04, .11, .028), (-.060, .05, .11, .028), (-.125, .05, .10, .026)): wisp(h(.09, y_, z_), (.95, .05, .55), 'head', l_, w_, wind=(.55, .30, .30), n=2)  # thin cloud over the rim of the face
# ------------------------------------------------------------ six drums made of thunderheads: big ones behind the shoulders, small ones at the ends of the ring, open above his peaks
SLOT = []; LIT, LARM = [], {'R': [], 'L': []}
for f, r_ in ((-122, .175), (-72, .290), (-27, .245), (27, .245), (72, .290), (122, .175)): f = np.radians(f); SLOT.append((V(1.54 * np.sin(f), 1.66 + 1.40 * np.cos(f * .86), -.30 - .62 * np.cos(f)), unit(V(.42 * np.sin(f), .10 + .10 * np.cos(f), 1.)), r_))
def puffdrum(seed):
    """A small thunderhead with a flat top. Uneven, heavier on its lower side (local +x), so it never looks like a flower."""
    from skimage.measure import marching_cubes; import fast_simplification as fs; g = np.random.default_rng(seed); S_ph = [(.05, -.42, 0, .84, .46), (.34, -.62, .05, .62, .52), (-.25, -.66, -.10, .52, .46)]
    for a, R, y, r in ((-.9, .84, -.36, .30), (-.25, .98, -.40, .36), (.42, .92, -.34, .33), (1.05, .86, -.40, .28), (1.9, .74, -.44, .26), (2.7, .72, -.46, .24), (3.6, .74, -.46, .25), (4.5, .78, -.42, .27), (.05, 1.18, -.62, .26), (.62, 1.06, -.66, .22), (-.62, 1.04, -.70, .22), (0, .70, -.98, .34), (1.5, .45, -1.02, .30), (-1.6, .48, -.98, .28), (3.0, .35, -1.00, .26), (.2, .95, -.98, .20)): a += g.uniform(-.15, .15); r *= g.uniform(.9, 1.1); S_ph.append((R * np.cos(a), y + g.uniform(-.04, .04), R * np.sin(a), r, r))
    s = .055; G_ = np.arange(-1.65, 1.65, s); X, Y, Z = np.meshgrid(G_, G_, G_, indexing='ij'); d = np.full(X.shape, 9.)
    for x, y, z, r, ry in S_ph: e_ = (np.sqrt(((X - x) / r) ** 2 + ((Y - y) / ry) ** 2 + ((Z - z) / r) ** 2) - 1) * min(r, ry); t = np.clip(.5 + .5 * (d - e_) / .16, 0, 1); d = d * (1 - t) + e_ * t - .16 * t * (1 - t)
    v, f, _, _ = marching_cubes(d, 0.); v = v * s - 1.65; v, f = fs.simplify(v.astype(np.float32), f[:, ::-1].astype(np.int32), target_count=1000, agg=3); v = v.astype(float); t0 = v[f]; nn = np.cross(t0[:, 1] - t0[:, 0], t0[:, 2] - t0[:, 0]); f = f if (nn * (t0.mean(1) - V(.1, -.5, 0))).sum() > 0 else f[:, ::-1]; return v, f
def spin(pf, seg=32):
    v = np.array([V(r * np.cos(t), y, r * np.sin(t)) for r, y in pf for t in np.arange(seg) / seg * 6.2832]); f = np.array([t for i in range(len(pf) - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); t0 = v[f[seg]]; return v, f if np.cross(t0[1] - t0[0], t0[2] - t0[0])[1] > 0 else f[:, ::-1]
DVS = [puffdrum(q) for q in (4, 9, 15)]; DISC, DSF = spin([(.0, .055), (.30, .050), (.60, .030), (.90, .0)]); BAND, BDF = spin([(.86, -.02), (.875, .055), (.93, .095), (1.0, .100), (1.055, .055), (1.075, -.02), (1.05, -.13), (.98, -.20), (.90, -.24)])
def cloudrim(seed, seg=44):
    """The rolled edge of a thunderhead: puffs of every size round the skin."""
    g = np.random.default_rng(seed); v, f = spin([(.875, -.02), (.885, .050), (.925, .092), (.985, .108), (1.045, .085), (1.075, .015), (1.06, -.09), (1.0, -.19), (.90, -.24)], seg); th = np.arctan2(v[:, 2], v[:, 0]); rr = np.hypot(v[:, 0], v[:, 2]); a, h_ = 0., np.zeros(len(v))
    while a < 6.1:
        w = g.choice([.16, .22, .30, .42]) * g.uniform(.9, 1.1); d = np.abs((th - a - w + np.pi) % (2 * np.pi) - np.pi); h_ = np.maximum(h_, np.sqrt(np.clip(1 - (d / (w * 1.12)) ** 2, 0, 1)) * (.45 + 1.7 * w)); a += w * 1.75
    k = .78 + .75 * h_; r2 = np.where(rr > .93, .93 + (rr - .93) * k * 1.25, rr); return np.c_[np.cos(th) * r2, v[:, 1] * k, np.sin(th) * r2], f
for i, (p, ax, r) in enumerate(SLOT):
    BAND, BDF = cloudrim(60 + i)
    B(f'drumorb{i}', 'chest', p); R = align(ax); dn = R.T @ V(.25 * np.sign(p[0]), -1, -.1); TW = rot(0, -np.degrees(np.arctan2(dn[2], dn[0])) + rnd.uniform(-20, 20), 0); DV, DF = DVS[i % 3]
    for v, f, pal in ((DV @ TW.T, DF, 'puff'), (BAND, BDF, 'band'), (DISC, DSF, 'skinD')): K.parts.append(((p + (v * r) @ R.T, f, np.c_[np.full(len(v), 2 * K.T(pal) + .5), np.zeros(len(v))]), 8, f'drumorb{i}', False))
# ------------------------------------------------------------ real lightning: a bright core inside a violet skin of light, jagged, branching, tapering
K.pal('core', ['#fff6d8', '#ffffff', '#ffffff'], glow=1.); K.pal('tusk', ['#4a4192', '#8d82d6', '#d8d0f6'], glow=(.0, .14), rough=.5); K.pal('halo', ['#f0e4ff', '#a97cff', '#6a3cf0'], glow=.95)
def strike(a, c_, bow, amp, r_, seed, br=4, dep=1, tip=(.55, .55)):
    """One stroke from a to c_: [(points, radii)], the first is the stem, then its branches."""
    g = np.random.default_rng(seed); a, c_ = np.asarray(a, float), np.asarray(c_, float); l = np.linalg.norm(c_ - a); n = max(6, int(l / .052)); u = np.linspace(0, 1, n + 1); P = a + (c_ - a) * u[:, None] + np.asarray(bow, float) * (4 * u * (1 - u))[:, None]; D = np.zeros((n + 1, 3))
    for m, k in ((3, 1.), (7, .60), (15, .38), (n, .16)):
        q = np.sort(np.r_[0, np.linspace(0, 1, m + 1)[1:-1] + g.uniform(-.3, .3, max(m - 1, 0)) / m, 1]); d = g.normal(size=(len(q), 3)); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; d[0] = d[-1] = 0; D += k * np.stack([np.interp(u, q, d[:, i]) for i in range(3)], 1)
    P = P + D * amp * l; out = [(P, r_ * np.interp(u, [0, .12, .85, 1], [tip[0], 1, .85, tip[1]]))]
    for j in range(br):
        i = int(n * np.clip((j + .7) / (br + .4) + g.uniform(-.05, .05), .08, .92)); t = unit(P[min(n, i + 2)] - P[max(0, i - 2)]); w = g.normal(size=3); w = unit(w - t * (w @ t)); an = np.radians(g.uniform(28, 55)); e_ = P[i] + (t * np.cos(an) + w * np.sin(an)) * l * g.uniform(.15, .36) * (1.1 - .5 * j / br); out += strike(P[i], e_, (0, 0, 0), amp * 1.15, r_ * .55, seed * 31 + j, 2 if dep and np.linalg.norm(e_ - P[i]) > .16 else 0, 0, (1., .08))
    return out
def lightning(S_, bn, back=None, flat=False, hw=5.):
    """Core: a thin tube. Light: four thin blades round it, so that from every side the core has a violet edge."""
    for P, R_ in S_:
        T = unit3(np.gradient(P, axis=0)); n1 = unit3(np.cross(T, V(0, 1, 0) if flat else V(.43, .15, .89))); n2 = np.cross(T, n1); n1, n2 = (n1, n2) if flat else ((n1 + n2) * .7071, (n2 - n1) * .7071); m = len(P); v, f, t = [], [], []; a = np.arange(5) / 5 * 6.2832; v0 = (P[:, None] + R_[:, None, None] * (np.cos(a)[None, :, None] * n1[:, None] + np.sin(a)[None, :, None] * n2[:, None])).reshape(-1, 3)
        f0 = np.array([q for i in range(m - 1) for k in range(5) for q in ([i * 5 + k, i * 5 + (k + 1) % 5, (i + 1) * 5 + k], [i * 5 + (k + 1) % 5, (i + 1) * 5 + (k + 1) % 5, (i + 1) * 5 + k])]); w = v0[f0[:10]]; f0 = f0 if (np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]) * (w.mean(1) - P[:2].mean(0))).sum() > 0 else f0[:, ::-1]
        put = lambda v, f, pal, t: K.parts.append(((v if back is None else back(v), f, np.c_[2 * K.T(pal) + np.clip(t, .02, .98), np.zeros(len(v))]), 8, bn, False)); put(v0, f0, 'core', np.full(len(v0), .7))
        for d in ((n1, -n1) if flat else (n1, n2, -n1, -n2)):
            v = np.concatenate([P + d * R_[:, None] * .5, P + d * (R_ * hw)[:, None]]); f = np.array([q for i in range(m - 1) for q in ([i, i + 1, m + i], [i + 1, m + i + 1, m + i])]); k = np.r_[np.full(m, .05), np.full(m, .95)]; put(v, f, 'halo', k); put(v + np.cross(d, T)[np.r_[np.arange(m), np.arange(m)]] * 1e-4, f[:, ::-1], 'halo', k)
for i in range(5):  # from drum to drum. In the middle the stroke crosses the open place above his peaks
    (p, _, r0), (q, _, r1) = SLOT[i], SLOT[i + 1]; d = unit(q - p); m_ = i == 2; q_ = strike(p + d * r0 * 1.04 + V(0, 0, .03), q - d * r1 * 1.04 + V(0, 0, .03), (0, .10 if m_ else 0, 0), .075 if m_ else .085, .0085 if m_ else .0070, 40 + i, 2 if m_ else 1, 0, (.7, .7)); lightning(q_, f'drumorb{i}'); LIT.append(np.vstack([w for w, _ in q_]))
p_ = K.hit(h(.082, -.156, .10), V(.02, 0, 1.), .6)[0]; K.hard2([p_ + V(-.001, -.026, -.026) * H, p_ + V(.001, -.003, -.009) * H, p_ + V(.003, .012, -.005) * H, p_ + V(.002, .027, -.008) * H], .76 * np.array([.0110, .0126, .0082, .0007]) * H, 'tusk', 'jaw', True, n=6, seg=7)  # two short strong fangs of pale lightning crystal, the gum swells round their roots
# rain falls out of the flat base of the cloud, thins, and is gone before it reaches the ground
g_ = np.random.default_rng(6); drop = lambda: g_.choice([.28, .45, .70, 1., 1.45], p=[.22, .24, .24, .18, .12]) * g_.uniform(.85, 1.15)  # every drop its own length, else it is a comb
for n, (bn, par, C_, sx, sz, top, cnt) in enumerate((('veil0', 'spine', V(.17, 0, .06), .17, .17, .80, 26), ('veil1', 'hips', V(.20, 0, -.70), .20, .24, .78, 26), ('veil2', 'faR', V(1.02, 0, -.10), .10, .15, 1.02, 14))):
    K.pair(bn, par[:-1] if par.endswith('R') else par, C_ + V(0, top, 0))
    for j in range(cnt): u = ((j * .618) % 1) ** 1.25; x, z = C_[0] + g_.uniform(-1, 1) * sx, C_[2] + g_.uniform(-1, 1) * sz; y = top - .03 - u * (top - .12); l = .205 * (1 - .66 * u) * drop(); r = .0046 * (1 - .55 * u); K.hard2([V(max(x, .02), y, z), V(max(x, .02), y - l * .5, z), V(max(x, .02), y - l, z)], [r * .08, r * .75, r], 'rain', bn + 'R', n=5, seg=4)
K.pair('veil3', 'jaw', h(.03, -.44, .17))
for j in range(12): u = ((j * .618) % 1) ** 1.2; x = g_.uniform(.012, .085); q = h(x, -.42 - .30 * u - .5 * max(0, .05 - x), .17 + g_.uniform(-.05, .05)); l = .165 * (1 - .60 * u) * drop(); r = .0044 * (1 - .50 * u); K.hard2([q, q - UP * l * .5, q - UP * l], [r * .08, r * .75, r], 'rain', 'veil3R', n=5, seg=4)
# ------------------------------------------------------------ light: a bolt in the chest, cracks down the arms, slow lightning in the cloud
BOLT = np.array([(-.020, .200), (.085, .200), (.030, .035), (.092, .035), (-.062, -.215), (-.012, -.030), (-.078, -.030)])
def poly(P, Q):  # signed distance to a polygon in 2D, negative inside
    d = np.full(len(P), 9.); ins = np.zeros(len(P), bool)
    for a, c_ in zip(Q, np.roll(Q, -1, 0)): e_ = c_ - a; w = P - a; t = np.clip((w @ e_) / (e_ @ e_), 0, 1); d = np.minimum(d, np.hypot(*(w - t[:, None] * e_).T)); s_ = (a[1] > P[:, 1]) != (c_[1] > P[:, 1]); ins ^= s_ & (P[:, 0] < (c_[0] - a[0]) * (P[:, 1] - a[1]) / (c_[1] - a[1] + 1e-12) + a[0])
    return np.where(ins, -d, d)
AXS = [S_, E_, W_, W_ + HD * .34]; AS = np.r_[0, np.cumsum([np.linalg.norm(q - p) for p, q in zip(AXS[:-1], AXS[1:])])]
def armcoord(A):
    """Along the arm (metres from the shoulder) and round it (metres, 0 = front, + = outside)."""
    best = np.full(len(A), 9.); o = np.zeros((len(A), 2))
    for i, (p, q) in enumerate(zip(AXS[:-1], AXS[1:])):
        d = unit(q - p); L_ = np.linalg.norm(q - p); t = (A - p) @ d; tc = np.clip(t, 0, L_); D = np.linalg.norm(A - p - tc[:, None] * d, axis=1); e1 = unit(V(1, 0, 0) - d * d[0]); e2 = unit(V(0, 0, 1) - d * d[2]); R_ = A - p; z = D < best; best = np.where(z, D, best); o[z] = np.c_[AS[i] + tc[z], np.arctan2(R_[z] @ e1, R_[z] @ e2) * .17]
    return o, best
def crosses(P, out, own, gap):
    a, b_ = P[:-1], P[1:]; cr = lambda u, v: u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]
    for Q, _ in out:
        c_, d = Q[:-1], Q[1:]; r = (b_ - a)[:, None]; q = (d - c_)[None]; w = c_[None] - a[:, None]; k = cr(r, q) + 1e-12; t, u = cr(w, q) / k, cr(w, r) / k; hit = (t > -.02) & (t < 1.02) & (u > -.02) & (u < 1.02)
        if Q is own: hit[0] &= t[0] > .10
        if hit.any() or (Q is not own and np.linalg.norm(P[1:, None] - Q[None], axis=2).min() < gap): return True
    return False
def fork(P0, d, l, r, dep, g, out, own=None, gap=.05, twigs=(2, 4, 5)):
    """A crack that splits like a branch and never crosses another one."""
    turn = lambda d, a: np.array([d[0] * np.cos(a) - d[1] * np.sin(a), d[0] * np.sin(a) + d[1] * np.cos(a)])
    for _ in range(14):
        P = [np.asarray(P0, float)]; k = g.choice([-1, 1]); m = max(4, int(round(l / .075)))
        for i in range(m): P.append(P[-1] + turn(d, k * g.uniform(.20, .55)) * l / m * g.uniform(.8, 1.2)); k = -k
        P = np.array(P)
        if not crosses(P, out, own, gap): break
        l *= .88
    else: return
    out.append((P, np.linspace(r, r * (.72 if own is None else .30), len(P))))
    if dep:
        for n, i in enumerate(range(2, len(P) - 1, 2)): fork(P[i], turn(d, g.uniform(.65, .95) * (1 if (n + dep) % 2 else -1)), min(l * .45, .20) * g.uniform(.7, 1.1), r * .58, dep - 1, g, out, P, gap)
CR = []; g_ = np.random.default_rng(12)
for a0, s0, l in ((.02, .40, 1.34), (.27, .50, .98), (-.25, .52, .92), (.47, .66, .70)): fork(V(s0, a0), V(1., -.02), l, .0125 if a0 == .02 else .0095, 2 if a0 == .02 else 1, g_, CR)
FC = []; gf_ = np.random.default_rng(5)
for a0, d0, l in (((.186, -.010), (-.46, -1.), .15), ((-.180, -.020), (.50, -1.), .17)): fork(V(*a0), unit(np.array(d0)), l, .0036, 1, gf_, FC, gap=.018)
FT_ = cKDTree(np.vstack([np.c_[[np.interp(np.linspace(0, len(P) - 1, 120), np.arange(len(P)), P[:, k]) for k in (0, 1)]].T for P, _ in FC])); FW = np.concatenate([np.interp(np.linspace(0, len(P) - 1, 120), np.arange(len(P)), r_) for P, r_ in FC])
FB = []; gf_ = np.random.default_rng(8)
for a0, d0, l in (((.050, .104), (1., .10), .13), ((-.070, .176), (-1., -.12), .11)): fork(V(*a0), unit(np.array(d0)), l, .0028, 1, gf_, FB, gap=.012)
FBT = cKDTree(np.vstack([np.c_[[np.interp(np.linspace(0, len(P) - 1, 120), np.arange(len(P)), P[:, k]) for k in (0, 1)]].T for P, _ in FB])); FBW = np.concatenate([np.interp(np.linspace(0, len(P) - 1, 120), np.arange(len(P)), r_) for P, r_ in FB])
CP = np.vstack([np.c_[np.interp(np.linspace(0, len(P) - 1, 260), np.arange(len(P)), P[:, 0]), np.interp(np.linspace(0, len(P) - 1, 260), np.arange(len(P)), P[:, 1])] for P, _ in CR]); CW = np.concatenate([np.interp(np.linspace(0, len(P) - 1, 260), np.arange(len(P)), r) for P, r in CR]); CT = cKDTree(CP)
KN = cKDTree(np.vstack([catmull([K.hit(W_ + V(x * 1.26 * k, 0, 0) + HD * u, V(.0, .1, 1.), .4)[0] for u, k in ((.13, .9), (.19, 1.), (.26, 1.03), (.33, 1.03))], 60) for x in (-.0605, .0, .0600)]))
KNK = cKDTree(np.array([q + V(0, .02, .045) for q in K.kn])); BASE = b.arrays()[:NP0]; HAIR = BASE[GR['hair']]; FACE_ = BASE[GR['face']]; CLP_ = BASE[GR['cloud']]; NOTF = BASE[np.setdiff1d(np.arange(NP0), GR['face'])]; LAB = np.zeros(NP0, int); BEL_ = np.isin(np.arange(NP0), GR['core'] + GR['base']) * 1.; ISB = np.isin(np.arange(NP0), list(BRW))
for i, n in enumerate(('core', 'cloud', 'arm', 'face', 'hair', 'base')): LAB[GR[n]] = i if i < 5 else 1
CORE, GOLD, AMB, PINK = hexc('#fff6c0'), hexc('#ffd21f'), hexc('#ffbe8a'), hexc('#b06cff')
def plane(P, az): return np.c_[P[:, 0] * np.cos(np.radians(az)) - P[:, 2] * np.sin(np.radians(az)), P[:, 1]]
INN = []
for sd, az, c_, a, l in ((5, 30, V(.36, 2.30, -.12), -78, .74), (8, -38, V(-.52, 1.98, -.02), -112, .56), (3, 128, V(.24, 1.44, -.80), -60, .52)):
    L_ = []; fork(plane(c_[None], az)[0], V(np.cos(np.radians(a)), np.sin(np.radians(a))), l, .0085, 2, np.random.default_rng(sd), L_, gap=.06); q_ = np.vstack([np.c_[[np.interp(np.linspace(0, len(P_) - 1, 160), np.arange(len(P_)), P_[:, k]) for k in (0, 1)]].T for P_, _ in L_]); w_ = np.concatenate([np.interp(np.linspace(0, len(P_) - 1, 160), np.arange(len(P_)), r_) for P_, r_ in L_]); INN.append((cKDTree(q_), w_, az, V(np.sin(np.radians(az)), 0, np.cos(np.radians(az))), q_.mean(0)))
def inner(P, N):
    """How close a point of the cloud is to the sleeping lightning: the thread itself, the light round it, the wide glow in the mist."""
    a, g, w = np.zeros(len(P)), np.zeros(len(P)), np.zeros(len(P))
    for T_, w_, az, d_, _ in INN: q = plane(P, az); d, j = T_.query(q, workers=-1); f = smooth(-.05, .30, N @ d_) * smooth(-.40, -.10, P @ d_ - (.10 if az > 100 else 0) + .0); a = np.maximum(a, f * smooth(1.15, .7, d / w_[j])); g = np.maximum(g, f * np.exp(-d / .035)); w = np.maximum(w, f * np.exp(-(d / .17) ** 2))
    return a, g, w
def cloudpaint(P, N, O, shade=0.):
    """Moonlit tops, violet flanks, indigo base, and light that gathers in the folds where lightning sleeps."""
    n1, n2, n3 = noise3(P, 3.2, 4) - .5, noise3(P, 13., 4) - .5, noise3(P, 60., 2) - .5; bh, bh2, bh3 = billow(P, .105), billow(P, .046), billow(P, .023); m_ = smooth(-.10, .16, noise3(P, 4.5, 3) - .5 + .10 * bh); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; ao = np.clip(field(BASE, A + np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]] * .075) / .075, 0, 1)
    li = np.clip(-.02 + .36 * N[:, 1] + .25 * (P[:, 1] - 1.15) + .06 * N[:, 2] + .34 * ao + .26 * n1 + .05 * n2 + .12 * (bh - .5) + m_ * .05 * (bh2 - .6) - .14 * smooth(.62, .05, P[:, 1]) + shade, 0, 1); c_ = ramp(CLOUD, li); g = np.zeros(len(P))
    a, g, w = inner(P, N); n_ = np.clip(1 + 1.2 * n2, .4, 1.6); f = np.clip(w * .10 * n_ + g * .34 + w * .85 * (1 - ao), 0, 1); hot = mix(PINK, AMB, smooth(.15, .50, f)); hot = mix(hot, CORE, smooth(.50, .95, f)); hot = mix(hot, CORE, a); f = np.maximum(f, a); c_ = mix(c_, hot, np.clip(f * .90, 0, .92)); Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; th = smooth(-.050, -.012, field(BASE, A - Nm * .085)) * smooth(.1, .5, ao); ht = mix(hexc('#8f7cff'), AMB, np.clip(w * 1.4 + g, 0, 1)); c_ = mix(c_, ht, th * (.24 + .30 * w)); return c_, .0070 * bh + m_ * .0020 * bh2 + .0010 * n2, hot * (f * .50 + a * .40)[:, None] + ht * (th * (.15 + .28 * w))[:, None]
def skin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2 = noise3(P, 5., 4) - .5, noise3(P, 24., 3) - .5; up = N[:, 1]; c_, hm, em = cloudpaint(P, N, O); ro = np.ones(len(P))
    z = lb == 4; w = smooth(-.30, .30, q[:, 1]); hl = np.clip(.06 + .36 * up + .20 * w + .22 * n1 + .16 * (billow(P, .090) - .5) + smooth(-.10, .16, n1 + .05) * (.06 * (billow(P, .040) - .6)) + .24 * np.clip(field(BASE, A + np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]] * .05) / .05, 0, 1), 0, 1); hl = np.clip(hl + .05 * ISB[O[:, 0].astype(int)], 0, 1); hl = np.clip(hl - .46 * smooth(-.17, -.30, q[:, 1]) * smooth(-.10, .0, q[:, 2]), .02, 1); hc_ = ramp(CLOUD, hl); c_ = np.where(z[:, None], hc_, c_); em = np.where(z[:, None], 0., em); cl0 = hc_
    # the heavy dark of chest and arms, with the grain of rolling cloud pressed flat
    z = (lb == 0) | (lb == 2); sw = noise3(P * V(1, .55, 1) + (n1 * .5)[:, None], 7., 4) - .5; dk = ramp(['#16163a', '#282a63', '#40419a', '#6f68c8'], np.clip(.26 + .34 * up + .16 * N[:, 2] + .85 * sw, 0, 1)); sa = armcoord(A)[0][:, 0]; cu_ = smooth(.125, .0, owner(CLP_, P)[:, 1] + .10 * n1 + .04 * n2) * (lb == 2) * (P[:, 1] > .30); fade = np.maximum(smooth(1.10, .84, sa + .30 * n1 + .14 * n2), cu_) * (lb == 2); dk = mix(dk, c_, fade); c_ = np.where(z[:, None], dk, c_); hm = np.where(z, (.0075 * sw + .0010 * n2) * (1 - fade) + hm * fade, hm); ro = np.where(z, .84, ro); em = np.where(z[:, None], em * fade[:, None], em)
    k = (lb == 2) * np.exp(-(KN.query(A, workers=-1)[0] / .0120) ** 2); c_ = c_ * (1 - .65 * k)[:, None]; hm = hm - .005 * k; kn = (lb == 2) * np.exp(-(KNK.query(A, workers=-1)[0] / .050) ** 2); c_ = mix(c_, hexc('#a9a6ec'), kn * .62 * (1 - k))
    # cracks
    o, D = armcoord(A); z = ((lb == 2) & (P[:, 1] > .02)) * (1 - smooth(.35, .95, cu_)); d, j = CT.query(o, workers=-1); r = CW[j]; ln = z * smooth(1.12, .78, d / r); ha = z * np.exp(-np.clip(d - r, 0, None) / .022); co = mix(GOLD, CORE, smooth(.95, .30, d / r)); c_ = mix(c_, hexc('#8f86ff'), ha * .50 * (1 - ln)); c_ = mix(c_, co, ln); hm = hm - .0050 * ln; em = em + hexc('#6a5cff') * (ha * .20)[:, None]; em = mix(em, co * .80, ln)
    # chest and belly stay calm and dark: they are the window into the storm
    k = BEL_[O[:, 0].astype(int)] * smooth(.70, .30, np.abs(P[:, 2] - .1)); c_ = mix(c_, hexc('#211f58') * (1 + .6 * sw)[:, None], k * .8); em = em * (1 - k)[:, None]
    # face: dusk violet, lighter where the storm lights it from below, one small bolt on the brow
    z = lb == 3; fc = mix(hexc('#232058'), hexc('#3d388a'), np.clip(.45 + .40 * up + .8 * n1, 0, 1)); mz = smooth(1.3, .70, np.hypot(X / .165, (q[:, 1] + .120) / .095)) * smooth(.10, .24, q[:, 2]); fc = mix(fc, hexc('#625aa8'), mz * .70); ck = np.exp(-(np.hypot((X - .130) / .050, (q[:, 1] + .008) / .026)) ** 2); fc = mix(fc, hexc('#6f63b4'), ck * .55); br = np.exp(-((q[:, 1] - .105) / .030) ** 2) * (q[:, 2] > .1); fc = mix(fc, hexc('#5d56a8'), br * .5)
    sk = np.exp(-(np.linalg.norm(np.c_[X, q[:, 1:]] - (EY + D0 * ER), axis=1) / .068) ** 4); fc = mix(fc, hexc('#0d0b2c'), sk * .92); sd_ = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; so = np.exp(-np.clip(sd_, 0, None) / .011) * (q[:, 2] > .06); fc = mix(fc, hexc('#7d63e0'), so * .22); fc = fc * (1 - .66 * np.exp(-np.clip(sd_, 0, None) / .007) * (q[:, 2] > .04))[:, None]; ns = smooth(1.2, .75, np.hypot(X / .060, (q[:, 1] + .040) / .024)) * (q[:, 2] > .23); fc = mix(fc, hexc('#29265c'), ns * .80); fc = fc * (1 + .30 * n2)[:, None]
    gro = lambda u, w=.34: smooth(w, 0., np.abs((u % 1) - .5) * 2)  # fine folds and pores: round the eyes, over the bridge, round the nose, small creases in the lips
    wx, wy = q[:, 0] + .030 * n1 + .006 * n2, q[:, 1] + .034 * n1 + .007 * n2; rn_ = np.hypot(X, (wy + .044) / .80); fo = np.maximum.reduce([gro(sd_ / .0105 + 1.2 * n1) * smooth(.060, .034, sd_) * smooth(.002, .008, sd_), gro((wy - .40 * X) / .0135) * smooth(.062, .036, X) * smooth(-.012, .004, q[:, 1]) * smooth(.115, .090, q[:, 1]) * (q[:, 2] > .15) * .9, 0. * gro(rn_ / .0140 + .15) * smooth(.064, .076, rn_) * smooth(.126, .098, rn_) * smooth(-.150, -.120, q[:, 1]) * (q[:, 2] > .10)]); po = smooth(.60, .70, noise3(q + 3., 62., 2)) * (1 - fo)
    fc = fc * (1 - .26 * fo - .16 * po)[:, None]; fc = mix(fc, fc * 1.35 + .010, smooth(.25, .5, noise3(q, 34., 2) - .30) * .45 * (1 - fo))
    dy = q[:, 1] - MY(X); mw = smooth(.168, .140, X) * (q[:, 2] > .10); lp = np.exp(-(dy / .014) ** 2) * mw; fc = fc * ((1 - .72 * np.exp(-(dy / .0036) ** 2) * mw) * (1 - .22 * np.exp(-((dy + .012) / .010) ** 2) * mw))[:, None]; fh =   .0014 * n2 - .0021 * fo - .0010 * po - .0016 * gro(X / .0125 + .5 * n1) * np.exp(-(dy / .018) ** 2) * mw - 0.0052 * np.exp(-(dy / .0042) ** 2) * mw
    dh = owner(HAIR, P)[:, 1]; df_, dn_ = owner(FACE_, P)[:, 1], owner(NOTF, P)[:, 1]; nf_ = smooth(.085, .0, df_ + .06 * n1) * (lb == 1) * (q[:, 2] > -.05); c_ = mix(c_, cl0, nf_); em = em * (1 - nf_)[:, None]; bf = billow(P, .060); we_ = smooth(.004, .062, dn_ - df_ + .10 * n1 + .04 * n2 - .020 * bf); wc = np.maximum(smooth(.120, .010, dh + .16 * n1 + .05 * n2 - .030 * bf), 1 - we_) * (1 - .9 * sk); fc = mix(fc, cl0, wc); fh = fh + .0075 * bf * wc * (1 - ns); lw = z * smooth(-.080, -.170, q[:, 1] + .05 * n1) * (1 - ns); fc = mix(fc, mix(cl0, hexc('#a99ae6'), .15), lw * .42); fc = mix(fc, cl0, z * smooth(-.158, -.205, q[:, 1] + .05 * n1 + .03 * n2)); fh = fh + .006 * bf * z * smooth(-.158, -.205, q[:, 1]); c_ = np.where(z[:, None], fc, c_); hm = np.where(z, fh, hm); ro = np.where(z, .74, ro); em = np.where(z[:, None], 0., em)
    # his eyes light their own sockets, and faint lightning runs under the skin
    d, j = FT_.query(q[:, :2], workers=-1); on = 0. * z * (q[:, 2] > .05) * smooth(.004, .020, sd_) * smooth(.004, .016, np.abs(dy)) * (1 - ns * .8); w = FW[j]; ln = on * smooth(1.2, .5, d / w); ha = on * np.exp(-(d / .016) ** 2); c_ = mix(c_, hexc('#8d84ff'), ha * .42); c_ = mix(c_, hexc('#e6dcff'), ln * .26); em = em + hexc('#6a5cff') * (ha * .20)[:, None] + hexc('#cfc4ff') * (ln * .10)[:, None] + hexc('#8a6cff') * (z * so * .22 * (1 - np.exp(-np.clip(sd_, 0, None) / .006)))[:, None]; hm = hm - .0014 * ln
    ed = 0. * (lb == 3) * np.exp(-(np.clip(dh - .016, 0, None) / .014)) * smooth(.004, .014, dh) * smooth(-.02, .05, q[:, 1]); c_ = mix(c_, hexc('#9a8cff'), ed * .40); em = em + hexc('#6a5cff') * (ed * .10)[:, None]
    # small flashes sleep inside the brow
    bw = ISB[O[:, 0].astype(int)] * 1.; d, j = FBT.query(q[:, :2], workers=-1); a = bw * smooth(1.2, .6, d / FBW[j]) * (N[:, 2] > -.2); g_ = bw * np.exp(-d / .020) * (N[:, 2] > -.2); hot = mix(PINK, AMB, smooth(.2, .7, g_)); hot = mix(hot, CORE, a); c_ = mix(c_, hot, np.clip(g_ * .40 + a, 0, .95)); em = em + hot * (g_ * .20 + a * .55)[:, None]
    # the strokes light his fur, and the knuckles are where they wake
    d = LTR.query(P, workers=-1)[0]; arm = lb == 2; da_ = np.where(P[:, 0] > 0, ATR['R'].query(P, workers=-1)[0], ATR['L'].query(P, workers=-1)[0]); gl = np.exp(-(d / .16) ** 1.4); gl = np.where(arm, np.exp(-(da_ / .16) ** 1.4) * (1 - fade) + gl * fade, gl) * (1 - .8 * (lb == 3) * we_) * (1 - .75 * smooth(.09, .0, np.minimum(dh, df_)) * (lb != 2) * smooth(-.12, -.24, q[:, 1])) * (1 - .85 * BEL_[O[:, 0].astype(int)]); c_ = mix(c_, hexc('#b7a6ff'), gl * .42); em = em + hexc('#7a5cff') * (gl * .34)[:, None]
    kg = arm * np.exp(-(KNK.query(A, workers=-1)[0] / .042) ** 2); c_ = mix(c_, hexc('#ffe58a'), kg * .75); em = mix(em, hexc('#ffc23a') * .80, kg); return c_, hm, np.clip(ro, .22, 1.), em
K._skin = skin; _pal = K._pal; SC = np.array([p for p, _, _ in SLOT]); SR = np.array([r for *_, r in SLOT]); BEAT = np.array([.40, .90, .62, .55, 1., .45])
def drumpaint(P, N, kind):
    disc = kind == 1
    i = np.argmin(np.linalg.norm(P[:, None] - SC[None], axis=2) / SR[None], 1); c_, em, hm = np.zeros((len(P), 3)), np.zeros((len(P), 3)), np.zeros(len(P))
    for j, (p, ax, r) in enumerate(SLOT):
        z = i == j
        if not z.any(): continue
        Q = (P[z] - p) @ align(ax) / r; ro, an, be = np.hypot(Q[:, 0], Q[:, 2]), np.arctan2(Q[:, 2], Q[:, 0]), BEAT[j]; n2 = noise3(P[z], 22., 3) - .5
        if disc:
            # a storm seen from above: dark cloud that turns slowly round a quiet lit eye. Soft and uneven, no line, no arms
            ox, oy = Q[:, 0] - .06 * np.cos(j * 2.1), Q[:, 2] - .06 * np.sin(j * 2.1); re = np.hypot(ox, oy); tw_ = np.arctan2(oy, ox) + 5.2 * np.log(re + .22); U_ = np.c_[re * np.cos(tw_), re * np.sin(tw_), np.full(len(re), j * 3.)]; d1, d2_ = noise3(U_, 3.0, 4), noise3(U_ + 5., 8., 3); cl = np.clip(.16 + .58 * smooth(.26, .76, .72 * d1 + .28 * d2_) * smooth(.05, .30, re), 0, 1)
            D = ramp(['#0e0c30', '#1f1c5c', '#3a338f', '#6d5cc4'], cl); eye = np.exp(-(re / .135) ** 2); wl = np.exp(-((re - .24 - .10 * (d1 - .5)) / .10) ** 2) * (.35 + .9 * d2_); D = mix(D, hexc('#9a7cf0'), wl * .55 * (.4 + .6 * be)); D = mix(D, hexc('#ffd9a0'), eye * .85); G_ = hexc('#7a5cff') * (wl * .30 * be)[:, None] + hexc('#ffc27a') * (eye * (.30 + .45 * be))[:, None]
            zz = .815 + .034 * (np.abs(((an * 9.5 / 6.2832 + .35 * np.sin(an * 3 + j) + .2 * np.sin(an * 7 + 2 * j)) % 1) - .5) * 4 - 1) + .03 * (d2_ - .5); la = np.abs(ro - zz); li_ = smooth(.020, .007, la) * (.35 + .65 * smooth(-.4, .6, np.sin(an + j * 1.7))); hz = np.exp(-(la / .055) ** 2); D = mix(D, hexc('#8f72ff'), hz * .35); D = mix(D, hexc('#efe2ff'), li_ * .9)  # lightning holds the skin at the rim
            c_[z] = D; em[z] = G_ + hexc('#7a5cff') * (hz * .16)[:, None] + hexc('#d9c8ff') * (li_ * (.25 + .35 * be))[:, None]; hm[z] = .006 * cl
        elif kind == 2: bh = billow(P[z], .040); g2 = np.exp(-((ro - .88) / .05) ** 2) * be; li = np.clip(.50 + .34 * N[z][:, 1] + .20 * (ro - .95) / .1 * .3 + .45 * n2 + .25 * (bh - .5), 0, 1); c_[z] = mix(ramp(CLOUD, li), hexc('#b08cff'), g2 * .5); hm[z] = .006 * bh; em[z] = hexc('#8a6cff') * (g2 * .34)[:, None]
        else: li = np.clip(.46 + .38 * N[z][:, 1] + .30 * Q[:, 1] + .55 * n2, 0, 1); bh = billow(P[z], .055); f = np.exp(-((Q[:, 1] + .22) / .16) ** 2) * (.10 + .55 * be); c_[z] = mix(ramp(CLOUD, li) * (.86 + .2 * bh)[:, None], mix(PINK, AMB, .5), f * .55); em[z] = PINK * (f * .22)[:, None]; hm[z] = .006 * bh
    return c_, hm, np.full(len(P), .6 if disc else 1.), em
def wisppaint(t, P, N):  # the same cloud, thinner and thinner: what burns behind it shines through
    c_, hm, em = cloudpaint(P, N * .3 + V(0, .5, .3), None, .06); a, g, w = inner(P, N * 0 + V(0, 0, 1.)); near = np.clip(w * 1.2 + g, 0, 1); hot = mix(hexc('#9a86ff'), hexc('#ffc79a'), near); c_ = mix(c_, ramp(['#eaf0ff', '#b3b4ec', '#7f68d0', '#46389a'], np.clip(t, 0, 1)), .55); c_ = mix(c_, hot, .10 + .45 * near); return c_, hm * 0, np.ones(len(P)), em * .5 + hot * (.09 + .34 * near)[:, None]
K._pal = lambda p, t, x, P, N, wob=0.: wisppaint(t, P, N) if p is K.pals['puff_'] else drumpaint(P, N, 1 if p is K.pals['skinD'] else 2 if p is K.pals['band'] else 0) if any(p is K.pals[q_] for q_ in ('skinD', 'puff', 'band')) else _pal(p, t, x, P, N, wob)
K.coat('#4a4a96', '#303070', '#26265a', 'slick', .05, nose=None, mouthc='#1b1838')
# ------------------------------------------------------------ pose: solved, so both fists stand on the ground
def rm(v): return rot(*[0, 0, np.degrees(v[2])]) @ rot(0, np.degrees(v[1]), 0) @ rot(np.degrees(v[0]), 0, 0)
def eul(R): y = -np.arcsin(np.clip(R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
class Rig:
    def __init__(s): s.D = {}; s.p = {}; s.par = {n: q for n, q, _ in b.bones}; s.at = {n: a for n, _, a in b.bones}
    def g(s, n):
        if n is None: return np.eye(3), V(0, 0, 0)
        if n not in s.D: R, t = s.g(s.par[n]); q = R @ s.at[n] + t; r = rm(s.p.get(n, [0, 0, 0])); s.D[n] = (r @ R, r @ (t - q) + q)
        return s.D[n]
    def set(s, n, v): s.p[n] = v; s.D = {}
    def at_(s, n, x): R, t = s.g(n); return R @ V(*x) + t
    def turn(s, n, G): s.set(n, eul(G @ s.g(s.par[n])[0].T))
    def ik(s, a, bn, c, rest, par, tgt, pole, rp):
        """Two-bone reach: the middle joint bends towards `pole`. rest: the three joints on the right side, rp: where the rest pose bends to."""
        m = V(1 if c == 'R' else -1, 1, 1); J = [q * m for q in rest]; Q = s.at_(par, J[0]); l1, l2 = np.linalg.norm(J[1] - J[0]), np.linalg.norm(J[2] - J[1]); v = V(*tgt) - Q; L_ = min(np.linalg.norm(v), (l1 + l2) * .995); u = unit(v); x = (l1 * l1 - l2 * l2 + L_ * L_) / 2 / L_; pl = V(*pole); pl = unit(pl - u * np.dot(pl, u)); M = Q + u * x + pl * np.sqrt(max(l1 * l1 - x * x, 0)); s.end = Q + u * L_; s.mid = M
        s.turn(a + c, s.fr(M - Q, pl) @ s.fr(J[1] - J[0], V(*rp) * m).T)
    fr = staticmethod(lambda a, n: (lambda a, n: np.stack([a, n, np.cross(a, n)], 1))(unit(a), unit(n - unit(a) * np.dot(n, unit(a)))))
    def arm(s, c, wr, pole, dors):
        m = V(1 if c == 'R' else -1, 1, 1); wr = V(*wr)
        for _ in range(6): s.ik('fa', 'fb', c, (S_, E_, W_), 'chest', wr, pole, (1, 0, -.35)); s.turn('fb' + c, s.fr(s.end - s.mid, V(*dors)) @ s.fr((W_ - E_) * m, V(0, .1, 1.)).T); low = min(s.at_('fb' + c, q * m)[1] - r for q, r in K.fpt); wr[1] -= low + .004
    def leg(s, c, an, pole, yaw):
        m = V(1 if c == 'R' else -1, 1, 1); s.ik('ba', 'bb', c, (A_, N_, F_), 'hips', an, pole, (.4, 0, 1)); s.turn('bb' + c, s.fr(s.end - s.mid, V(0, 0, 1.)) @ s.fr((F_ - N_) * m, V(0, 0, 1.)).T); s.turn('bc' + c, rot(0, yaw))
G = Rig()  # he rests on his fists like a mountain and turns his head to you
for n, v in dict(hips=[.02, -.06, .02], spine=[.03, .03, .0], chest=[.03, .06, -.04], neck=[.06, .08, 0], head=[-.06, .20, .05], jaw=[0, 0, 0], tail0=[0, .10, 0], tail1=[-.1, .12, 0]).items(): G.set(n, v)
G.arm('R', (.74, .345, .56), (1, 0, -.8), (.15, .1, 1.)); G.arm('L', (-.80, .345, .20), (-1, 0, -.6), (-.15, .15, 1.)); G.leg('R', (.40, .130, -.58), (.55, 0, 1.), 0); G.leg('L', (-.38, .130, -.22), (-.55, 0, 1.), 0)
for i in range(6): g_ = np.random.default_rng(i); G.set(f'drumorb{i}', [g_.uniform(-.10, .10), g_.uniform(-.12, .12), g_.uniform(-.12, .12)])
K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
# ------------------------------------------------------------ his power at work: from fist to fist, up into the drums, and out over the ground
def back(n): R, t = G.g(n); return lambda v: (np.asarray(v) - t) @ R
KM = np.mean(K.kn, 0); FS = {c: G.at_('fb' + c, KM * V(1 if c == 'R' else -1, 1, 1)) for c in 'RL'}; b.bone('perch', 'root', V(0, 0, 0))
def lit(S_):
    q = np.vstack([w for w, _ in S_]); LIT.append(back('chest')(q)); [LARM[c].append(back('fb' + c)(q)) for c in 'RL']
A_R, A_L = FS['R'] + V(-.10, .06, .06), FS['L'] + V(.12, .06, .06)
for sd, rad, bow, br in ((61, .0110, V(.0, .34, .30), 1),):  # from fist to fist: each half hangs on its own fist
    q = strike(A_R, A_L, bow, .050, rad, sd, br); P, R_ = q[0]; m = len(P) // 2; tp = np.interp(np.arange(6), [0, 5], [1, .1]); lit(q); lightning([(P[:m + 6], np.r_[R_[:m], R_[m:m + 6] * tp])] + [w for w in q[1:] if np.linalg.norm(w[0][0] - A_R) < np.linalg.norm(w[0][0] - A_L)], 'fbR', back('fbR')); lightning([(P[m - 5:], np.r_[R_[m - 5:m + 1] * tp[::-1], R_[m + 1:]])] + [w for w in q[1:] if np.linalg.norm(w[0][0] - A_R) >= np.linalg.norm(w[0][0] - A_L)], 'fbL', back('fbL'))
for c, i, sg, sd in (('R', 5, 1, 7), ('L', 0, -1, 12)):  # up into the lowest drum on each side
    p, ax, r_ = SLOT[i]; D_ = G.at_('chest', p + ax * .08 + V(.0, -r_ * .95, 0)); q = strike(D_, FS[c] + V(.10 * sg, .06, .02), V(.26 * sg, .05, .20), .050, .0100 if sd in (7, 12) else .0046, sd, 1); lit(q); lightning(q, f'drumorb{i}', back(f'drumorb{i}'))
LTR, ATR = cKDTree(np.vstack(LIT)), {c: cKDTree(np.vstack(LARM[c])) for c in 'RL'}
from wonder import wonder
REST = BASE[~np.isin(np.arange(NP0), GR['core'] + GR['base'])]; CR_ = BASE[np.isin(np.arange(NP0), GR['core'] + GR['base'])]; SLC = cKDTree(np.array([p for p, *_ in SLOT]))
def belly(A, N, q, P):  # one big calm window: chest and belly are the inside of the storm
    return smooth(.018, .040, owner(REST, P)[:, 1] - owner(CR_, P)[:, 1]) * smooth(1.10, .96, np.linalg.norm((A - V(0, 1.02, .10)) / V(.44, .44, .44), axis=1)), 0, 0.
def mist(A, N, q, P):  # the three peaks and the rim of the feet thin out into mist
    pk = np.maximum(smooth(2.52, 2.80, A[:, 1]), smooth(2.36, 2.54, A[:, 1]) * (A[:, 0] > .38)); ft = smooth(.12, .27, np.hypot(A[:, 0] - FT[0], A[:, 2] - FT[2])) * (A[:, 1] < .13) * (A[:, 2] < .10); return np.maximum(pk * (A[:, 2] < -.2), ft) * .92 * (SLC.query(P, workers=-1)[0] > .48), 0, 0.
wonder(K, colors=['#12123f', '#5f55d0', '#cdbcff'], heart=(0, 1.02, .30), ends=[air.fade, ('halo', .1, 2.6)], shed=[('halo', -.10, 1.)], into='mist', trace='sparks', power=tuple(float(q_) for q_ in KM + V(0, 0, .08)), reach=.45)
def relax(g, V, rounds=10, keep=('head', 'jaw')):
    """Soft changes from bone to bone, so the big shoulder rolls and does not fold. Face and loose parts stay as they are."""
    import wonder as W; from scipy.sparse import coo_matrix, diags; from scipy.sparse.csgraph import connected_components
    m=next(q for q in g['nodes'] if 'mesh' in q)['mesh']; p=g['meshes'][m]['primitives'][0]; at=p['attributes']; names=[g['nodes'][j]['name'] for j in g['skins'][0]['joints']]
    v=W.arr(g,V,at['POSITION']).astype(float); f=W.arr(g,V,p['indices']).reshape(-1,3).astype(int); J=W.arr(g,V,at['JOINTS_0']).astype(int); Wt=W.arr(g,V,at['WEIGHTS_0']).astype(float); D=np.zeros((len(v),len(names)))
    for k in range(4): np.add.at(D,(np.arange(len(v)),J[:,k]),Wt[:,k])
    D/=D.sum(1,keepdims=True); u,k=np.unique(np.round(v,5),axis=0,return_inverse=True); k=k.ravel(); F=k[f]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]; E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); n=len(u); A=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1
    _,l=connected_components(A,directed=False); big=np.bincount(l[F[:,0]]).argmax(); on=l==big; c=np.bincount(k,minlength=n); X=np.stack([np.bincount(k,D[:,j],n)/c for j in range(D.shape[1])],1)
    fr=on.copy()
    for q in keep: fr&=~(X[:,[i for i,x in enumerate(names) if x.startswith(q)]].sum(1)>.5)
    M=diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A; j0=(np.abs(X[E[:,0]]-X[E[:,1]]).sum(1)/2)[on[E[:,0]]].max()
    for _ in range(rounds): X=np.where(fr[:,None],.5*X+.5*(M@X),X)
    print('largest jump on one edge',round(j0,2),'->',round(float((np.abs(X[E[:,0]]-X[E[:,1]]).sum(1)/2)[on[E[:,0]]].max()),2)); Y=np.where(on[k][:,None],X[k],D); o=np.argsort(-Y,axis=1)[:,:4]; w=np.take_along_axis(Y,o,1); w/=w.sum(1,keepdims=True)
    for key,val in (('JOINTS_0',o),('WEIGHTS_0',w)):
        a=g['accessors'][at[key]]; dt=W.TY[a['componentType']]; b=bytearray(V[a['bufferView']]); q=val.astype(dt).tobytes(); s=a.get('byteOffset',0); assert len(q)==len(W.arr(g,V,at[key]).tobytes()); b[s:s+len(q)]=q; V[a['bufferView']]=bytes(b)
_dn = K.done
def done_(out, *a, **k):  # the power belongs to the fist, but the nearest bone in the rest pose is a knee: hang it on the forearm
    import wonder as W_n; r = _dn(out, *a, **k); g, V_b = W_n.load(out); w = next(q for q in g['nodes'] if 'mesh' in q)['extras']['wonder']; w['power'] = ['fbR', *[round(float(q), 4) for q in KM + V(0, 0, .08) - E_], w['power'][4]]; relax(g, V_b); W_n.store(out, g, V_b); return r
K.done = done_
from zapkit import firm; firm(K)
K.save(tris=70000)
from dab import dab; dab(sys.argv[1], auto=True)
if os.path.basename(sys.argv[1]) == 'electric_01.glb' and os.path.exists(sys.argv[1]): import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'silverstorm.py'), sys.argv[1], sys.argv[1]], check=True)  # pale face, silver back, light from the chest into the arms, clean gaps in the texture  # tiny black flecks of the shadow pass
