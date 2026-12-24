"""LEAF 3. FOLIVEER, the leaf that looks back.

One idea: a leaf stole a painter's colours, liked them too much to give them back, and stood up. Nobody is inside. Great leaves curl round a warm light, and that is the whole animal.
Power: the golden light between the leaves of his flank, it lifts a stream of leaf blades off the sail that spirals round him and turns from green to red as it flies, Red Season

What is magic about it (the magic is the body)
  hollow body    no flesh at all: a lantern of a few huge leaves round a golden light that shines out through the gaps and up into every vein.
  the sail       one leaf bigger than the rest of him, the outline nobody else has.
  wet colours    a brush went over him from nose to tail, blossom pink, mint, spring green, gold, orange, crimson, violet. The strokes never dry.
  the eyes       two amber suns with a thin rainbow round them, each deep in a cone of folded leaves. Behind them half a blossom opens.
  the tail       rolls into a spiral, lets its last leaves go, and they stay in the air on the same spiral.
  the blue drop  in its heart, just out of reach: the proper blue he is still looking for (his story).
What is still chameleon: turret eyes, mitten feet, high casque (a hood of leaves), rolled tail, the slow step with one foot in the air.
The ring: the tail spiral, fern tip and floating leaves.
Motif: the leaf vein, big (sail), medium (flanks), small (face). Colour: the year as a rainbow, spring at the nose, deep autumn at the tail. Light: only from inside, in the veins and the core. One accent: the blue."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
K = Beast('leaf_03'); GLOW = '#ffc84a'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(33)
YEAR = ['#ffc2d4', '#a6f0c4', '#3fcf7c', '#84da38', '#ffd630', '#ff9726', '#f4472e', '#b81d55', '#6a1a6e', '#341250']
year = lambda a: ramp(YEAR, np.clip(a, 0, 1))
for n in ('great', 'sail', 'hood', 'mask', 'fern', 'loose', 'petal', 'petal2', 'blade', 'sprig', 'vine'): K.pal(n, ['#8fe03a', '#ffe03c'], rough=.42)
K.pal('lid', ['#3fcf7c'], rough=.45); K.pal('lidleaf', ['#8feab6'], rough=.42); K.pal('drop', ['#0f5cff', '#2f9bff', '#b8f0ff'], glow=(.9, .5), rough=.1); K.pal('thread', ['#ffe08a', '#ffc84a', '#ff9a5a'], glow=.9, rough=.3); K.pal('nail', ['#ffe9a8', '#fff8e0'], glow=.25, rough=.4)
# ------------------------------------------------------------------ the line of light: from the nose over neck and back into the tail spiral
K.S, K.L, K.H = .60, .4, .84; H = K.H; K.hc = V(0, 1.015, .690); NK = V(0, .760, .385); K.nk = [NK, K.hc]; K.nb = NK
LINE = catmull([V(0, .930, .520), V(0, .850, .455), NK, V(0, .670, .225), V(0, .640, .02), V(0, .640, -.19), V(0, .635, -.40), V(0, .690, -.61)], 90)
TC, TR0 = V(0, .620, -1.075), .350; TH1, TH2 = .66 * 2 * pi, 2.45 * 2 * pi; srad = lambda th: TR0 * (1 - th / TH2 * .93) ** 1.05
spir = lambda th: np.stack([0 * th, TC[1] + srad(th) * np.cos(th), TC[2] - srad(th) * np.sin(th)], -1)
TP = np.vstack([catmull([V(0, .635, -.40), V(0, .690, -.61), V(0, .840, -.79), V(0, .945, -.95), spir(np.array([.28]))[0]], 24)[:-1], spir(np.linspace(.28, TH1, 50))]); tl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TP, axis=0), axis=1))]; tl /= tl[-1]; NT = 54; tq = np.linspace(0, 1, NT); TP = np.stack([np.interp(tq, tl, TP[:, i]) for i in range(3)], 1); TRD = np.interp(tq, [0, .12, .3, .7, 1], [.085, .066, .052, .036, .018])
B('root', None, [0, 0, 0]); B('hips', 'root', LINE[70]); B('spine', 'hips', LINE[52]); B('chest', 'spine', LINE[36]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.075, -.115)); B('jaw', 'head', K.hc + V(0, -.06, .02))
NB, p_ = 7, 'hips'
for i in range(NB): p_ = B(f'tail{i}', p_, TP[int(i / NB * (NT - 1))])
K.tail = [TP[int(q)] for q in np.linspace(0, NT - 1, 6)]; tb = lambda q: f'tail{min(NB - 1, int(q * NB))}'
for i in range(89): z = LINE[i][2]; r = np.interp(i, [0, 12, 26, 45, 65, 89], [.078, .070, .082, .100, .095, .080]); b.slab('neck' if i < 22 else 'chest' if i < 44 else 'spine' if i < 62 else 'hips', LINE[i], LINE[i + 1], r, r, V(1, 0, 0), .86, .03) if i % 3 == 0 else None
for i in range(NT - 1): b.slab(tb((i + .5) / (NT - 1)), TP[i], TP[i + 1], TRD[i], TRD[i + 1], V(1, 0, 0), .82, .04 if i < 5 else .006)
# legs: slender leaf stalks, bent like a dancer's
S_, E_, W_ = V(.075, .590, .245), V(.285, .420, .140), V(.205, .100, .285); A_, N_, F_ = V(.080, .580, -.370), V(.305, .420, -.215), V(.220, .100, -.395)
for n, par, (p0, p1, p2), r in (('f', 'chest', (S_, E_, W_), (.056, .030, .021)), ('b', 'hips', (A_, N_, F_), (.062, .033, .022))):
    K.pair(n + 'a', par, p0); K.pair(n + 'b', n + 'a', p1); K.pair(n + 'c', n + 'b', p2); b.cap(n + 'aR', p0, p1, r[0], r[1], .03); b.ell(n + 'aR', lerp(p0, p1, .40), [r[0] * 1.02, np.linalg.norm(p1 - p0) * .42, r[0] * 1.25], .03, align(p1 - p0)); b.cap(n + 'bR', p1, p2, r[1], r[2], .02); b.ell(n + 'bR', lerp(p1, p2, .30), [r[1] * 1.12, np.linalg.norm(p2 - p1) * .30, r[1] * 1.22], .02, align(p2 - p1)); b.ell(n + 'bR', p1, V(1, 1, 1) * r[1] * 1.05, .012)
NAIL = []
for bn, w, f0 in (('fcR', W_, .30), ('bcR', F_, .22)):   # mittens: two soft buds, one outside, one inside
    b.ell(bn, w + V(0, -.040, .012), [.036, .034, .046], .025)
    for a, m in ((f0 + .52, 2), (f0 - .62, 1)):
        d = V(np.sin(a), 0, np.cos(a)); q = V(d[2], 0, -d[0])
        for i in range(m): o = (i - (m - 1) / 2) * .034; p1, p2, p3 = w + V(0, -.050, .010) + d * .025 + q * o * .6, w + V(0, -.066, .010) + d * .078 + q * o, w + V(0, -.083, .010) + d * .122 + q * o * 1.25; b.cap(bn, p1, p2, .026, .0265, .016); b.cap(bn, p2, p3, .0265, .0165, .010); NAIL.append((bn, p3, unit(d + V(0, -.42, 0))))
# ------------------------------------------------------------------ head: slim, folded from three leaves. One runs from the curled tip of the snout over the brow and becomes the crest
h, c, e = K.h, K._c, K._e; K.nz = .42; K.nos = []
e('head', (0, .014, -.055), (.106, .112, .190), .05); b.slab('head', h(0, .010, .04), h(0, -.014, .215), .092 * H, .050 * H, V(0, 1, .1), .92, .045 * H); b.slab('head', h(0, -.014, .215), h(0, -.030, .432), .050 * H, .015 * H, V(0, 1, .1), .90, .030 * H); b.cap('head', h(0, .080, .04), h(0, -.014, .420), .030 * H, .007 * H, .030 * H)   # wedge with a keel like a folded leaf
e('head', (.060, -.050, .020), (.050, .054, .125), .05); b.slab('jaw', h(0, -.080, -.03), h(0, -.066, .215), .080 * H, .042 * H, V(0, 1, 0), .56, .030 * H); b.slab('jaw', h(0, -.066, .215), h(0, -.056, .410), .042 * H, .010 * H, V(0, 1, 0), .60, .024 * H)
K.mouth(-.050, -.03, .43, .0015, .25, 1.); b.p.pop(); del K.mz; K.my = lambda P: K.hc[1] + H * (-.050 - .020 * np.sin(pi * np.clip((.43 - (P[:, 2] - K.hc[2]) / H) / .52, 0, 1)) + .024 * smooth(.19, -.05, (P[:, 2] - K.hc[2]) / H) ** 1.4)   # one long calm line
EA = unit(V(.76, .20, .62)); EC = h(.078, .046, .108); ER = .055 * H; b.ell('head', EC - EA * ER * .30 - V(0, 0, ER * .50), V(1.45, 1.35, 2.0) * ER, .040); b.ell('head', EC - EA * ER * .55 - V(0, ER * 1.05, ER * .2), V(1.25, 1.15, 1.9) * ER, .045)
K.pair('eye', 'head', EC)
K.freeze()
for bn, p, d in NAIL: K.hard2([p - d * .006, p + d * .012, p + d * .026 + V(0, -.003, 0)], [.0125, .010, .002], 'nail', bn, n=6, seg=7)
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.asarray(t) * .98 + 2 * K.T(pal), x]), 8, bone, mir))
def sheet(g, pal, bone, mir=False, thick=.005, t=None):
    """A grid of points (rows root to tip, columns side to side) as a thin leaf with two faces."""
    m, w = g.shape[:2]; du, dv = np.gradient(g, axis=0), np.gradient(g, axis=1); n = unit3(np.cross(du, dv)); n[0], n[-1] = n[1], n[-2]; t = np.linspace(0, 1, m) if t is None else t; tk = thick * np.minimum(1, 4 * (1 - np.linspace(0, 1, m)) + .15)[:, None, None]; v = np.vstack([(g + n * tk / 2).reshape(-1, 3), (g - n * tk / 2).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(m - 1), np.arange(w - 1), indexing='ij'); a = (i * w + j).ravel(); F = np.vstack([np.c_[a, a + w, a + 1], np.c_[a + 1, a + w, a + w + 1]]); z = v[F[len(a) // 2]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n.reshape(-1, 3)[F[len(a) // 2, 0]] > 0 else F[:, ::-1]
    N_ = m * w; rim = np.r_[np.arange(m) * w, (m - 1) * w + np.arange(1, w), (np.arange(m) * w + w - 1)[::-1][1:], np.arange(1, w - 1)[::-1]]; q = np.roll(rim, -1); E_ = np.vstack([np.c_[rim, q, rim + N_], np.c_[q, q + N_, rim + N_]]); z = v[E_[0]]; o = g.reshape(-1, 3).mean(0); E_ = E_ if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - o) > 0 else E_[:, ::-1]
    mesh(v, np.vstack([F, F[:, ::-1] + N_, E_]), np.tile(np.repeat(t, w), 2), np.tile(np.linspace(0, 1, w), 2 * m), pal, bone, mir)
LP = ([0, .07, .20, .38, .58, .78, .92, 1.], [.10, .42, .80, 1., .92, .58, .24, .0])
def leafg(path, nrm, W, pal, bone, mir=False, fold=.22, sweep=.35, wave=.05, veins=6, m=18, w=9, prof=LP, Wl=None, thick=.005, cup=0., post=None):
    """A free leaf along a path. nrm: where its face looks. fold: valley at the midrib. sweep: how far the edges run ahead towards the tip."""
    M = catmull(path, m) if len(path) < m else np.asarray(path, float); m = len(M); t = np.linspace(0, 1, m); T = unit3(np.gradient(M, axis=0)); N = np.broadcast_to(np.asarray(nrm, float), T.shape); N = unit3(N - T * (T * N).sum(1)[:, None]); S = np.cross(T, N); s = np.linspace(-1, 1, w); wd = np.interp(t, *prof); wd = np.where(s[None] > 0, W, Wl or W) * wd[:, None]; a = np.abs(s)[None]; rp = 1 + wave * np.cos(2 * pi * veins * t)[:, None] * a ** 2
    g = (M[:, None] + S[:, None] * (s[None] * wd * rp)[..., None] + T[:, None] * (a ** 1.4 * wd * sweep)[..., None] + N[:, None] * (a * wd * fold - a ** 2 * wd * cup + wave * .55 * W * np.sin(2 * pi * veins * t)[:, None] * a ** 2)[..., None]); return sheet(g if post is None else post(g), pal, bone, mir, thick)
def skin_on(w0, w1, lift=.005, rib=.004):
    """Lays the first part of a leaf on the head (all of it up to w0, nothing after w1), a fine ridge stays along the midrib."""
    def f(g):
        m, w = g.shape[:2]; q = g.reshape(-1, 3).copy(); k = np.repeat(smooth(w1, w0, np.linspace(0, 1, m)), w)[:, None]; li = lift + rib * np.tile(1 - np.abs(np.linspace(-1, 1, w)), m)
        for _ in range(4): n = grads(K.base, q); q = q - n * ((field(K.base, q) - li)[:, None] * k)
        return q.reshape(m, w, 3)
    return f
# ------------------------------------------------------------------ the lantern: great leaves on an unseen hull round the light
LA = np.r_[0, np.cumsum(np.linalg.norm(np.diff(LINE, axis=0), axis=1))]; LEN = LA[-1]; LT = unit3(np.gradient(LINE, axis=0))
def hull(a, th, lift):
    """a: metres along the line of light, th: angle from the back (0) to the belly (pi), lift: distance from the hull."""
    q = np.clip(a, 0, LEN); C = np.stack([np.interp(q, LA, LINE[:, i]) for i in range(3)], -1); T = unit3(np.stack([np.interp(q, LA, LT[:, i]) for i in range(3)], -1)); C = C + T * (a - q)[..., None]; U = np.cross(T, V(1, 0, 0)); U = U * np.sign(U[..., 1:2] + 1e-6); k = q / LEN; wx = np.interp(k, [0, .16, .34, .55, .78, 1], [.092, .092, .140, .172, .145, .095]); hy = np.interp(k, [0, .16, .34, .55, .78, 1], [.095, .100, .170, .205, .165, .095])
    n = unit3(V(1, 0, 0) * (np.sin(th) / wx)[..., None] + U * (np.cos(th) / hy)[..., None]); return C + V(1, 0, 0) * (np.sin(th) * wx)[..., None] + U * (np.cos(th) * hy)[..., None] + n * np.asarray(lift)[..., None]
def onhull(a0, th0, a1, th1, W, bone, l0=.004, l1=.075, bow=0., m=22, w=11, veins=6, mir=True):
    t = np.linspace(0, 1, m)[:, None]; s = np.linspace(-1, 1, w)[None]; th0, th1 = np.radians(th0), np.radians(th1); R = .155; a = lerp(a0, a1, t); th = lerp(th0, th1, t) + bow * np.sin(pi * t); da, db = (a1 - a0), (th1 - th0) * R; L_ = np.hypot(da, db); da, db = da / L_, db / L_; wd = W * np.interp(t, *LP) * (1 + .05 * np.cos(2 * pi * veins * t) * s ** 2); ab = np.abs(s); al = ab ** 1.4 * wd * .35
    aa = a + s * wd * -db + al * da; tt = th + (s * wd * da + al * db) / R; li = l0 + l1 * t ** 2.2 + ab ** 2 * wd * .10 + .006 * np.sin(2 * pi * veins * t) * ab ** 2 - .010 * (1 - ab) * (t < .9); sheet(hull(aa, tt, li), 'great', bone, mir, .0055)
al = lambda k: k * LEN
onhull(al(.64), 82, al(1.20), 66, .100, 'hips', .006, .070, 0.)   # over the haunch
onhull(al(.30), 150, al(1.05), 146, .070, 'spine', .012, .060, .0, 26, 13, 7); onhull(al(.34), 164, al(.84), 162, .050, 'spine', .004, .045, .0, 18, 7, 6)
onhull(al(.14), 42, al(1.02), 40, .104, 'chest', .022, .085, -.16, 34, 15, 8); onhull(al(.13), 116, al(1.02), 118, .092, 'chest', .020, .075, .14, 32, 13, 8)   # two great leaves make the whole flank
for a0, th, a1, W in ((.05, 40, .40, .064), (.04, 88, .40, .070), (.03, 136, .34, .060)): onhull(al(a0), th, al(a1), th + 5, W, 'neck', .008, .115, 0., 16, 9, 5)   # the ruff
for a0, th, a1, W in ((-.10, 16, .24, .050), (.03, 12, .42, .056), (-.085, 60, .20, .050), (-.085, 108, .20, .052), (-.080, 154, .17, .050)): onhull(al(a0), th, al(a1), th + 4, W, 'neck', .012, .095, 0., 13, 9, 5)
for a0, th, a1, W, l1 in ((-.13, 36, .15, .054, .120), (-.12, 84, .16, .056, .125), (-.12, 132, .14, .054, .120), (-.03, 64, .28, .062, .135), (-.02, 112, .28, .062, .130), (-.03, 158, .24, .054, .120), (.08, 24, .44, .058, .100), (.10, 50, .47, .062, .090)): onhull(al(a0), th, al(a1), th + 5, W, 'neck', .020, l1, 0., 12, 7, 5)   # the mane
# ------------------------------------------------------------------ the sail: one leaf, larger than he is
SM = catmull([V(0, .800, .205), V(.004, .990, .185), V(.022, 1.230, .070), V(.050, 1.470, -.140), V(.066, 1.660, -.430), V(.048, 1.750, -.740), V(.010, 1.720, -1.010), V(-.012, 1.630, -1.170)], 104)
def sail(m=104, w=29, nv=7.5):
    t = np.linspace(0, 1, m); T = unit3(np.gradient(SM, axis=0)); S = unit3(np.cross(V(1, 0, 0), T)); s = np.linspace(-1, 1, w); up = np.interp(t, [0, .06, .18, .36, .55, .74, .88, 1.], [.02, .13, .27, .355, .350, .245, .110, .0]); dn = np.interp(t, [0, .06, .18, .36, .55, .74, .88, 1.], [.02, .10, .24, .400, .430, .300, .125, .0]); lob = np.cos(2 * pi * nv * (t - .02)); a = np.abs(s)[None]
    wd = np.where(s[None] < 0, up[:, None], dn[:, None]) * (1 + .085 * lob[:, None] * a ** 3); sg = np.where(s < 0, -1, 1)[None]; g = SM[:, None] + S[:, None] * (sg * a * wd * -1)[..., None] * -1 + T[:, None] * (a ** 1.5 * wd * .42)[..., None]; cx = .055 * a ** 2 * np.minimum(1, wd / .2) - .013 * np.sin(2 * pi * nv * (t - .02))[:, None] * a ** 1.5 * np.minimum(1, wd / .15) + .030 * np.sin(5 * t[:, None] + 2 * s[None]) * a; return g + V(1, 0, 0) * cx[..., None]
SG = sail(); sheet(SG, 'sail', 'chest', False, .007)
K.hard2([LINE[34] + V(0, .06, 0), SM[3], SM[14], SM[35], SM[59], SM[84]], [.034, .028, .021, .015, .010, .004], 'hood', 'chest', False, n=30, seg=8)
# ------------------------------------------------------------------ the hood: leaves that sweep back from the brow, his casque
def hood(x, y, z, pts, W, mir, nrm, m=18, fold=.30, wl=None): p, n = K.hit(h(x * .3, y * .3, z), V(x, y, 0) + V(0, .001, 0), .5); P = [p - n * .012] + [p + V(*q) for q in pts]; leafg(P, nrm, W, 'hood', 'head', mir, fold, .40, .05, 6, m, 9, LP, wl)
def surf(z, x, y, lift=.004): p, n = K.hit(h(0, .0, z), unit(V(x, y, 0) + V(0, .0001, 0)), .5); return p + n * lift, n
BP = [K.hit(h(0, -.030, z), V(0, 1, .0001), .5)[0] * V(0, 1, 1) + V(0, .003, 0) for z in (.434, .37, .28, .18, .08, -.02)]; BP += [BP[-1] + V(0, .055, -.090), BP[-1] + V(0, .150, -.215), BP[-1] + V(0, .235, -.390), BP[-1] + V(0, .235, -.580)]
M = catmull(BP, 42); T = unit3(np.gradient(M, axis=0)); leafg(M, np.stack([0 * T[:, 0], -T[:, 2], T[:, 1]], 1), .100, 'mask', 'head', False, -.34, .30, .02, 7, 42, 11, ([0, .05, .12, .20, .30, .38, .46, .56, .70, .84, .94, 1.], [.0, .10, .17, .22, .26, .30, .46, .80, 1., .70, .30, .0]), None, .0040, 0., skin_on(.36, .47, .0055, .0050))
def cheek(pts, tail, W, prof, m=22, w=9, pal='mask', fold=-.12): P, Q = zip(*[surf(*q) for q in pts]); P = list(P) + [P[-1] + V(*q) for q in tail]; Q = list(Q) + [Q[-1]] * len(tail); C = catmull(P, m); q = np.linspace(0, len(P) - 1, m); N = unit3(np.stack([np.interp(q, np.arange(len(P)), np.array(Q)[:, i]) for i in range(3)], 1)); leafg(C, N, W, pal, 'head', True, fold, .30, .03, 7, m, w, prof, None, .0045, 0., skin_on(.40, .66))
cheek([(.060, 1, -.44, .003), (.000, 1, -.50, .004), (-.070, 1, -.46, .005), (-.130, 1, -.36, .008)], [(.034, -.004, -.075), (.066, .000, -.165), (.074, .016, -.250)], .054, ([0, .1, .28, .48, .68, .86, 1.], [.0, .34, .74, 1., .92, .50, .0]))
hood(.10, .16, -.06, [(.030, .060, -.070), (.075, .125, -.215), (.105, .150, -.385), (.100, .125, -.530)], .058, True, (.45, .80, .45), 20, -.30)
hood(.16, .06, -.13, [(.045, .026, -.070), (.095, .048, -.200), (.125, .040, -.345)], .050, True, (.80, .55, .30), 16, -.30)
hood(.16, -.05, -.10, [(.040, -.012, -.070), (.078, -.034, -.180), (.082, -.040, -.300)], .056, True, (.95, .10, .25), 15, -.30); hood(.12, -.13, -.09, [(.034, -.050, -.060), (.052, -.120, -.150), (.050, -.185, -.225)], .052, True, (.75, -.55, .30), 14, -.30)   # the head runs out into the mane
pj = lambda z: K.hit(h(0, -.075, z), V(0, -1, .0001), .4)[0] * V(0, 1, 1) + V(0, -.004, 0); JP = [pj(.330), pj(.24), pj(.13), pj(.02)]; JP += [JP[-1] + V(0, -.045, -.055), JP[-1] + V(0, -.125, -.085), JP[-1] + V(0, -.200, -.075)]; M = catmull(JP, 20); T = unit3(np.gradient(M, axis=0)); leafg(M, np.stack([0 * T[:, 0], T[:, 2], -T[:, 1]], 1), .046, 'mask', 'jaw', False, -.40, .30, .03, 6, 20, 9, ([0, .1, .3, .55, .78, 1.], [.14, .44, .84, 1., .60, .0]), None, .0045)
# cuffs at elbow and knee, flying back
def sleeve(bn, a, c_, over, L_, W, out, lift=.014, back=0.):   # a leaf wrapped round a limb, its tip flies past the joint
    d = unit(c_ - a); o = unit(V(*out) - d * np.dot(V(*out), d)); l = np.linalg.norm(c_ - a); P = [a - d * .015 + o * .012, lerp(a, c_, .35) + o * (lift + .026), lerp(a, c_, .80) + o * (lift + .022), c_ + d * L_ * .55 + o * (lift + .030) + V(*over) * .4, c_ + d * L_ + o * .030 + V(*over)]; leafg(P, o, W, 'great', bn, True, -.62, .30, .03, 6, 17, 9, ([0, .08, .25, .5, .75, .92, 1.], [.35, .75, 1., .85, .50, .20, .0]))
sleeve('faR', S_ + V(.015, .02, 0), E_, (.05, .0, -.06), .075, .062, (.5, 1., .35)); sleeve('baR', A_ + V(.015, .02, 0), N_, (.05, .0, .05), .085, .072, (.5, 1., .2))
sleeve('fbR', E_, lerp(E_, W_, .72), (.05, .02, -.03), .050, .040, (1., .25, .0), .006); sleeve('bbR', N_, lerp(N_, F_, .72), (.05, .02, -.03), .055, .044, (1., .25, .0), .006)
for bn, w, f0 in (('fcR', W_, .30), ('bcR', F_, .22)):
    for a, W in ((f0 + .52, .044), (f0 - .62, .031)): d = V(np.sin(a), 0, np.cos(a)); leafg([w + d * .004 + V(0, .040, .0), w + d * .034 + V(0, .000, 0), w + d * .075 + V(0, -.028, 0), w + d * .118 + V(0, -.050, 0), w + d * .150 + V(0, -.052, 0)], V(0, 1, 0) + d * .35, W, 'great', bn, True, -.45, .25, .03, 4, 12, 7, ([0, .1, .35, .65, .88, 1.], [.45, .75, 1., .85, .42, .0]), None, .004)
# ------------------------------------------------------------------ the tail: leaves on its back, then only leaves, then a drop of the blue he is looking for
T_ = unit3(np.gradient(TP, axis=0)); nl = 15
for i in range(nl):
    t = .10 + .88 * i / (nl - 1); j = t * (NT - 1); at_ = lambda A: V(*[np.interp(j, np.arange(NT), A[:, q]) for q in range(3)]); tp, tt_, tr_ = at_(TP), unit(at_(T_)), np.interp(j, np.arange(NT), TRD); O = np.cross(tt_, V(1, 0, 0)); O = O if O @ (tp - TC) > 0 else -O; L_ = np.interp(t, [.1, .3, .6, 1], [.200, .215, .190, .150])
    for sg in (-1, 1): d = unit(O * .62 + tt_ * .85 + V(sg * .42, 0, 0)); p0 = tp + O * tr_ * .55 + V(sg * tr_ * .45, 0, 0); leafg([p0, p0 + d * L_ * .35 + O * .004, p0 + d * L_ * .7 + O * .010, p0 + unit(d + tt_ * .35) * L_], V(sg * .8, 0, 0) + O * .75, L_ * .25, 'fern', tb(t), False, .26, .35, .04, 5, 9, 5, LP, None, .004)
for i in range(3): B(f'orb{i}', f'tail{NB - 1}', TC + V(0, np.cos(i * 2 * pi / 3), -np.sin(i * 2 * pi / 3)) * .10)
th, k = TH1 + .16, 0
while th < TH2 - 1.5:
    r = srad(th); L_ = np.interp(th, [TH1, TH1 + 4, TH2 - 1.5], [.150, .100, .040]); p = spir(np.array([th]))[0]; tt_ = unit(spir(np.array([th + .05]))[0] - p); O = unit((p - TC) * V(0, 1, 1)); u_ = rr.uniform(-1, 1); d = unit(tt_ + O * rr.uniform(.0, .5) + V(u_ * .35, 0, 0)); p = p + V(u_ * .030, 0, 0); leafg([p - d * L_ * .5, p - d * L_ * .1 + O * L_ * .06, p + d * L_ * .25 + O * L_ * .05, p + d * L_ * .5], V(rr.uniform(.75, 1.) * (1 if k % 2 else -1), 0, 0) + O * rr.uniform(-.5, .5), L_ * .34, 'loose', 'orb0' if th < (TH1 + TH2 - 1.5) / 2 else 'orb1', False, .30, .30, .05, 4, 8, 5, LP, None, .003); th += (L_ * (1.0 + .02 * k)) / max(r, .03); k += 1
def ball(c_, r_, pal, bone, n=12, m=18): a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(t))], 2).reshape(-1, 3); v[:, 1] += .55 * np.clip(v[:, 1], 0, 1) ** 3; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); mesh(v * r_ + c_, F, np.repeat(np.linspace(0, 1, n), m), np.tile(t / (2 * pi), n), pal, bone, False)
ball(TC, .034, 'drop', 'orb2')
# ------------------------------------------------------------------ Red Season: blades lift off the sail and fly round him, green, gold, red. They turn round him in the game (three bones in a circle)
HK = np.array([(186, 1.00, 1.80), (140, .98, 1.94), (90, .92, 1.98), (45, .98, 1.90), (0, 1.06, 1.70), (-45, 1.04, 1.42), (-90, 1.00, 1.16), (-135, 1.10, .96), (-180, 1.28, .80), (-225, 1.16, .56), (-270, .98, .36), (-315, .94, .24), (-360, .92, .17), (-405, .80, .12), (-440, .66, .10)])
HX = catmull([V(np.sin(np.radians(f)) * r, y, -.15 + np.cos(np.radians(f)) * r) for f, r, y in HK], 1600); hl_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(HX, axis=0), axis=1))]; HX = np.stack([np.interp(np.linspace(0, hl_[-1], 400), hl_, HX[:, z]) for z in range(3)], 1); HT = unit3(np.gradient(HX, axis=0)); HL = np.linalg.norm(np.diff(HX, axis=0), axis=1).sum(); HKD = cKDTree(HX); CAM = unit(V(np.sin(np.radians(71)), .06, np.cos(np.radians(71))))
for i in range(3): f = 2 * pi * i / 3; B(f'orb{i + 3}', 'spine', V(np.sin(-f) * .5, .75, -.15 + np.cos(-f) * .5))
free = lambda p, r: np.linalg.norm((p - K.hc) - CAM * ((p - K.hc) @ CAM)) > r or (p - K.hc) @ CAM < 0
BP_ = ([0, .10, .30, .52, .75, 1.], [.0, .46, .94, 1., .66, .0]); r3 = np.random.default_rng(7); sj, nb = 3., 0
while sj < 396:   # one behind the other on one clear line; the nearer to you, the larger. Where the line turns away from you they keep more distance
    j = int(sj); T_h = HT[j]; o1 = unit(np.cross(T_h, V(0, 1, 0))); o2 = np.cross(o1, T_h); near = np.interp((HX[j] - V(0, .8, -.15)) @ CAM, [-1.1, 0, 1.15], [.52, .92, 1.42]); L_ = .200 * near * r3.choice([.55, .80, 1., 1.25], p=[.22, .28, .30, .20]) * np.interp(sj, [0, 30, 370, 396], [.60, 1., 1., .55]); seen = np.sqrt(max(0, 1 - (T_h @ CAM) ** 2)); sj += L_ * (.62 + .10 * r3.normal()) / max(.42, seen) / (HL / 400); sp = .034 * near; p = HX[j] + o1 * r3.uniform(-1, 1) * sp + o2 * r3.uniform(-1, 1) * sp * 1.4; p[1] = max(p[1], .06)
    if not free(p, .44): continue
    if min(np.linalg.norm((p - f_) - CAM * ((p - f_) @ CAM)) for f_ in (F_ - V(0, .03, 0), W_ - V(0, .03, 0))) < .20: L_ *= .48   # the feet stay in sight
    d = unit(T_h + o1 * r3.uniform(-.42, .42) + o2 * r3.uniform(-.55, .55)); an = r3.uniform(-1.1, 1.1) + (pi if nb % 2 else 0); n_ = unit(o1 * np.cos(an) + o2 * np.sin(an)); bw = unit(np.cross(d, n_)) * L_ * r3.uniform(-.16, .16); nb += 1
    leafg([p - d * L_ * .5 - bw - n_ * L_ * .05, p - d * L_ * .16 + bw * .55, p + d * L_ * .18 + bw * .60 + n_ * L_ * .03, p + d * L_ * .5 - bw + n_ * L_ * r3.uniform(-.10, .16)], n_, L_ * r3.uniform(.15, .21), 'blade', f'orb{3 + nb % 3}', False, .30, .12, .0, 3, 8, 5, BP_, None, .003)
# ------------------------------------------------------------------ the ground answers (only in the picture, in the game the trace does it): fern shoots uncurl under every foot
B('perch0', 'root', V(0, 0, 0))
def shoot(x, z, hh, f, lean, cr, nlv, pal='vine'):
    d = V(np.sin(f), 0, np.cos(f)); g0 = V(x, -.02, z); top = g0 + V(0, hh, 0) + d * lean; C = top + d * cr; a = np.linspace(pi, pi - 2.9 * pi, 16); rr_ = cr * np.linspace(1, .16, 16); P_ = [g0, g0 + V(0, hh * .45, 0) + d * lean * .15, g0 + V(0, hh * .80, 0) + d * lean * .62] + [C + d * np.cos(q) * r + V(0, 1, 0) * np.sin(q) * r for q, r in zip(a, rr_)]
    n_ = len(P_); K.hard2(P_, np.interp(np.arange(n_), [0, 3, n_ - 3, n_ - 1], [.0080, .0060, .0036, .0046]) * (hh / .16) ** .4, pal, 'perch0', False, n=36, seg=5); M_ = catmull(P_[:4], 20)
    for i in range(nlv): j = 5 + int(12 * i / max(1, nlv - 1)); sd = 1 if i % 2 else -1; q = unit(np.cross(d, V(0, 1, 0)) * sd + V(0, .75, 0) + d * r3.uniform(-.4, .4)); l = hh * np.interp(i, [0, nlv], [.62, .40]); leafg([M_[j], M_[j] + q * l * .5 + V(0, l * .08, 0), M_[j] + q * l - V(0, l * .06, 0)], V(0, 1, 0) - q * .3 + d * .3, l * .24, 'sprig', 'perch0', False, .25, .2, .0, 3, 6, 5, LP, None, .003)
for (x, z), hh in (((-.205, .325), .15), ((.220, -.445), .17), ((-.220, -.295), .14)):
    for i in range(3): f = r3.uniform(0, 6.28) + i * 2.1; k = (1.15, .85, .62)[i]; shoot(x + np.sin(f) * .110, z + .05 + np.cos(f) * .110, hh * k, f + r3.uniform(-.4, .4), .050 * k, .024 * k, 3)
shoot(.275, .420, .200, 2.6, .050, .036, 4); shoot(.355, .505, .130, .7, .045, .022, 3); shoot(.195, .510, .095, 5.4, .03, .017, 2)   # they already know where the next step will be
# ------------------------------------------------------------------ eyes: two amber suns, deep in cones of folded leaves
BR = ER * .95; EK = .88; K.dec.append(dict(o=EC + EA * ER * .34, d=EA, z=ER * 1.15))
from eyes import alive
def suns(iris, one, S=512):
    """Round eyes behind lids of leaf: a warm sun with a thin rainbow round it. Two pictures, so that the light comes from the same side in both."""
    from PIL import Image; VV, NN, UU, FF, WW, cols, ems, n = [], [], [], [], [], [], [], 0; na, nr = 48, 15; th = np.linspace(0, 1.22, nr)
    for k_, sd in enumerate('RL'):
        c_, ax, up = EQ[sd]; out = np.cross(up, ax); out = out if out[0] * c_[0] > 0 else -out; T_, A_ = np.meshgrid(th, np.arange(na) / na * 2 * pi, indexing='ij'); T_, A_ = T_.ravel(), A_.ravel(); d = ax * np.cos(T_)[:, None] + (out * np.cos(A_)[:, None] + up * np.sin(A_)[:, None]) * np.sin(T_)[:, None]; f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])]); f = f[np.linalg.norm(np.cross(d[f[:, 1]] - d[f[:, 0]], d[f[:, 2]] - d[f[:, 0]]), axis=1) > 1e-7]; w = f[na * 4]
        f = f if np.cross(d[w[1]] - d[w[0]], d[w[2]] - d[w[0]]) @ d[w[0]] > 0 else f[:, ::-1]; q = T_ * EK; UU.append(np.c_[q * np.cos(A_) / 3 + .5, ((.5 - q * np.sin(A_) / 2.2) + k_) / 2]); VV.append(c_ + d * BR); NN.append(d); FF.append(f + n); WW.append(one(len(d), 'eye' + sd)); n += len(d)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) * 3, (.5 - y) * 2.2; r = np.hypot(x, y); an = np.arctan2(y, x); RI = .64; u = r / RI; fr = noise3(np.c_[(np.cos(an) * 5).ravel(), (np.sin(an) * 5).ravel(), (u * 1.6).ravel()], 1., 3).reshape(S, S); I = np.stack([np.interp(u + .10 * (fr - .5), [.30, .46, .66, .84], [X(z)[i] for z in ('#ffe07a', '#f8b02c', '#d9741a', '#a8420f')]) for i in range(3)], -1); ray = smooth(.50, .72, fr + .16 * np.cos(an * 11 + 2 * fr)); I = mix3(I, X('#ffeeb0'), ray * smooth(.34, .46, u) * smooth(.80, .55, u) * .55)
        rb = np.stack([np.interp(u + .03 * (fr - .5), [.80, .85, .90, .95, 1.], [X(z)[i] for z in ('#e8503a', '#c8418c', '#5a4cc8', '#2f8fc8', '#46b88a')]) for i in range(3)], -1); I = mix3(I, rb, smooth(.79, .83, u)); I = mix3(I, X('#12332f'), smooth(.985, 1.04, u)); pu = smooth(.335, .285, u); I = mix3(I, X('#160a10'), pu); em = I * (smooth(.98, .8, u) * (1 - pu) * .30)[..., None]
        C_, E_ = alive(I, em, x, y, iris=(0, 0, RI), pupil=(.31, .31), light=(-.32 if sd == 'R' else .32, .36), calm=.45, glow=.55, top=.40); cols.append(C_); ems.append(E_)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=np.vstack(WW), color=im(cols).convert('RGBA'), emit=im(ems), rough=.6)
mix3 = lambda a, b_, t: a + (b_ - a) * t[..., None]; K._eyes = suns; EQ = {}
def almond(a, wh=.92, up_=.465, dn=.60, k=1.7): a = a - .17; return (np.abs(np.cos(a) / wh) ** k + np.abs(np.sin(a) / np.where(np.sin(a) > 0, up_, dn)) ** k) ** (-1 / k)
for sd, sx in (('R', 1), ('L', -1)):
    ax = EA * V(sx, 1, 1); c_ = EC * V(sx, 1, 1) + ax * ER * .34; fw = unit(V(0, 0, 1) - ax * ax[2]); bk = -fw; up = unit(V(0, 1, 0) - ax * ax[1]); up = unit(up - bk * (up @ bk)); EQ[sd] = (c_, ax, unit(V(0, 1, 0) - ax * ax[1]))
    m = 56; a = np.arange(m + 1) / m * 2 * pi; O = bk * np.cos(a)[:, None] + up * np.sin(a)[:, None]; th = almond(a); rows = []   # the cone: rim, soft lip, two folds, and out into the cheek
    for r, dt in ((1.005, .0), (1.05, -.015), (1.11, .03), (1.14, .12), (1.13, .22), (1.12, .30), (1.18, .38), (1.21, .50)): q = np.minimum(th + dt, 1.45); rows.append(c_ + (O * np.sin(q)[:, None] + ax * np.cos(q)[:, None]) * BR * r)
    base_ = c_ + O * (ER * (1.55 + .75 * np.maximum(0, np.cos(a)) ** 2 + .25 * np.maximum(0, -np.cos(a)) ** 2))[:, None] - ax * ER * 1.05
    for q in (.33, .66, 1.): rows.append(lerp(rows[7], base_, q) + O * ER * .06 * np.sin(q * pi))
    g = np.array(rows); n_ = len(g); w_ = m + 1; i_, j_ = np.meshgrid(np.arange(n_ - 1), np.arange(m), indexing='ij'); q = (i_ * w_ + j_).ravel(); f = np.vstack([np.c_[q, q + 1, q + w_], np.c_[q + 1, q + w_ + 1, q + w_]]); v = g.reshape(-1, 3); z = v[f[m * 3 + 3]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - c_) > 0 else f[:, ::-1]; mesh(v, f, np.repeat(np.linspace(0, 1, n_), w_), np.tile(a / (2 * pi), n_), 'lid', 'eye' + sd, False)
    rim = lambda a_, r, dt=.22: c_ + ((bk * np.cos(a_) + up * np.sin(a_)) * np.sin(almond(np.array(a_)) + dt) + ax * np.cos(almond(np.array(a_)) + dt)) * BR * r
    P = [rim(q, 1.12, .09 + .08 * np.sin(q)) for q in np.radians([176, 158, 136, 113, 90, 66, 43, 24])]; P += [P[-1] + bk * ER * .70 - ax * ER * .22 + up * ER * .10, P[-1] + bk * ER * 1.50 + up * ER * .34 - ax * ER * .62]; M = catmull(P, 26); leafg(M, unit3(M - c_ + ax * ER * .1 + up * ER * .3), ER * .40, 'lidleaf', 'eye' + sd, False, -.16, .10, .0, 5, 26, 7, ([0, .10, .30, .55, .78, 1.], [.0, .22, .72, 1., .66, .0]), None, .0040)   # the upper lid is a leaf, its tip runs back past the corner
# half a blossom behind the eye; the petals lie on the cheek and take its green
for i, (f0, f1, z0, L_) in enumerate(((56, 74, .015, .15), (38, 48, -.008, .205), (18, 20, -.012, .225), (0, -8, .004, .195), (-17, -36, .032, .14))):
    dr = lambda f: (np.cos(np.radians(f)), np.sin(np.radians(f))); dx, dy = dr(f1); cheek([(z0, *dr(f0), .010 + .003 * (i % 2)), (z0 - .045, *dr(lerp(f0, f1, .35)), .016), (z0 - .085, *dr(lerp(f0, f1, .7)), .024)], [(dx * L_ * .30, dy * L_ * .30, -L_ * .22), (dx * L_ * .66, dy * L_ * .66, -L_ * .50)], 0.037 * H, ([0, .12, .38, .62, .80, .92, 1.], [.34, .66, 1., .98, .70, .34, .0]), 15, 7, 'petal' if i % 2 else 'petal2', .10)

# ------------------------------------------------------------------ paint
AX = np.vstack([catmull([h(0, .0, .46), h(0, .02, .10), h(0, -.04, -.12), LINE[0]], 14), LINE[1:66], TP]); AS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AX, axis=0), axis=1))]; AK = cKDTree(AX); TX = unit3(np.gradient(AX, axis=0)); HE = 13; TE = len(AX) - NT
AV = np.interp(np.arange(len(AX)), [0, 5, HE, HE + 30, TE, TE + 16, TE + 34, len(AX) - 1], [.145, .165, .21, .32, .55, .68, .80, .92])
def along(P, legs=True):
    d, j = AK.query(P * V(0, 1, 1), workers=-1); a = AV[j]
    if not legs: return a, d
    lg = smooth(.10, .16, np.abs(P[:, 0])) * (P[:, 1] < .60) + (P[:, 1] < .30) * (P[:, 2] > -.62); return np.where(np.clip(lg, 0, 1) > .5, np.where(P[:, 2] > -.02, .30 + .13 * smooth(.45, .05, P[:, 1]), .55 + .14 * smooth(.45, .05, P[:, 1])), a), d
hsh = lambda k, j, s=0.: (np.sin(k * 12.9898 + j * 78.233 + s) * 43758.5453) % 1
def brush(u, v, w=.030, l=.26, s=0.):
    """Wet strokes: u metres along, v metres across. Gives tone of the stroke (-.5..5), bristle lines (0..1), wet ridge at its edge."""
    q = v / w + .9 * (noise3(np.c_[u * 4, v * 5, 0 * u + s], 1., 2) - .5) * 2; k = np.floor(q); f = q - k; z = u / l + hsh(k, 0, s); j = np.floor(z); g = z - j; br_ = noise3(np.c_[u * 5, v * 210, 0 * u + s], 1., 3); fade = smooth(.0, .30, g + (br_ - .5) * .5); tone = lerp(hsh(k, j - 1, s), hsh(k, j, s), fade) - .5; return tone, br_, smooth(.36, .5, np.abs(f - .5))
LITE = X('#fff0a0')
def painted(a, u, v, w=.030, l=.26, s=0., amt=.17): tn, br_, ed = brush(u, v, w, l, s); c_ = year(a + amt * tn); return c_ * (.80 + .40 * br_)[:, None] * (1 + .10 * ed)[:, None], .0016 * ed + .0016 * (br_ - .5)
def veined(t, x, n, k=.42):
    """Midrib and side veins of a leaf in its own coordinates, and how bright they are."""
    a = np.abs(x - .5) * 2; mid = smooth(.062, .022, a * (1 + .5 * t)) * smooth(1., .90, t); q = (t - k * .10 * a) * n; f = np.abs((q % 1) - .5); sv = smooth(.052, .014, f * (1 + .9 * a)) * smooth(1., .80, a) * smooth(.03, .10, t); return a, np.clip(mid + sv * .75, 0, 1), mid
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
def wet(P):
    """The same wet strokes on a round body: long soft patches that run from the nose to the back, with fine bristle lines in them."""
    Q = P @ rot(-32).T; t1 = noise3(Q * V(15, 15, 3.4) + 3, 1., 2); st = np.floor(t1 * 9) / 9 - .5; ed = smooth(.34, .5, np.abs((t1 * 9) % 1 - .5)); return st, noise3(Q * V(95, 95, 8), 1., 2), ed
def base(A, N, q, P): a, d = along(P); tn, br_, ed = wet(P); return np.ones(len(P)), year(a + np.where(np.linalg.norm(P - K.hc, axis=1) < .50, .05, .22) * tn) * (.90 + .20 * br_)[:, None] * (1 + .06 * ed)[:, None], 0.
def belly(A, N, q, P): return smooth(-.10, -.75, N[:, 1]) * .55 * (q[:, 2] > -.4), '#a8f7b4', .08
a0_ = lambda q: np.zeros(len(q))
def blush(A, N, q, P): return .75 * np.maximum(0 * a0_(q), smooth(.085, .0, np.linalg.norm(hq(q) - V(.100, -.060, .150), axis=1)) * .9), '#ff9fc0', .06
def core(A, N, q, P):
    d, j = cKDTree(LINE).query(A * V(0, 1, 1), workers=-1); m = smooth(.120, .108, np.hypot(d, A[:, 0] * .55)) * smooth(.34, .30, P[:, 2]) * smooth(-.66, -.56, P[:, 2]) * (np.linalg.norm(P - K.hc, axis=1) > .20); g = noise3(P, 9., 3); return m, ramp(['#ffe27a', '#ffb422', '#f57a0a', '#b83c06'], np.clip(SLIT.query(P, workers=-1)[0] / .15 + 1.1 * (noise3(P * V(1, 1, .25), 26., 3) - .5) + .5 * (g - .5) - .10, 0, 1)), .80
def lips(A, N, q, P): d = (P[:, 1] - K.my(P)) / H; z = q[:, 2]; ok = smooth(.055, .150, z) * (np.abs(q[:, 0]) < .22) * (z < .5); ln = np.where(z < .24, 1., smooth(-.75, -.45, N[:, 1])) * smooth(1.15, .55, np.abs(d) / np.interp(z, [.05, .14, .24, .42], [.0010, .0026, .0030, .0018])); pale = smooth(-.030, -.012, d) * smooth(-.003, -.008, d) * .45; return np.maximum(ln, pale) * ok, mix(X('#fff0d0'), X('#23604a'), ln), 0.
def nostril(A, N, q, P): a = hq(q); return smooth(1.25, .75, np.linalg.norm(((a - V(.026, -.012, .385)) @ rot(28)) / V(.030, .0042, .0125), axis=1)), '#14523f', 0.
def socket(A, N, q, P): d = np.linalg.norm(A - EC, axis=1) / ER; return smooth(2.1, 1.5, d) * .35, '#5fd39a', 0.
LG = [(p0, p1) for a_ in ((S_, E_, W_), (A_, N_, F_)) for p0, p1 in zip(a_[:-1], a_[1:])]
def stalk(A, N, q, P):
    """One vein of light down the outside of every limb: the legs are leaf stalks."""
    Q = A * V(1, 1, 1); Q = np.c_[np.abs(Q[:, 0]), Q[:, 1:]]; m = np.zeros(len(Q))
    for p0, p1 in LG:
        d = p1 - p0; l = np.linalg.norm(d); d = d / l; k = (Q - p0) @ d; r = Q - p0 - k[:, None] * d; o = unit(V(1, .12, 0) - d * (V(1, .12, 0) @ d)); u = np.cross(d, o); an = np.arctan2(r @ u, r @ o); rd = np.linalg.norm(r, axis=1); f = np.abs(((k / .050 - np.abs(an) * .45) % 1) - .5); ln = np.maximum(smooth(.0060, .0025, rd * np.abs(an)), .7 * smooth(.055, .015, f) * smooth(1.25, .7, np.abs(an))); m = np.maximum(m, ln * (rd < .085) * (k > .035 if p1[1] > .3 else k > -.01) * (k < l + .01))
    return m * (P[:, 1] < .62), '#fff3b0', .30
def tailv(A, N, q, P): d, j = AK.query(P * V(0, 1, 1), workers=-1); u = AS[j] + ((P * V(0, 1, 1) - AX[j]) * TX[j]).sum(1); f = np.abs(((u / .062 - np.abs(P[:, 0]) * 9) % 1) - .5); return smooth(.075, .02, f) * (P[:, 2] < -.66) * smooth(.004, .016, np.abs(P[:, 0])) * .8 + smooth(.0045, .0018, np.abs(P[:, 0])) * (P[:, 2] < -.66), '#ffb45c', .35
def sole(A, N, q, P): return smooth(.040, .015, P[:, 1]) * .5, '#fff0c0', 0.
K.coat('#8fe03a', '#8fe03a', '#ffe9a0', 'bare', .04, 1., tone=.06, gap=.1, nose=None, mouthc='#123c2a', rough=.42, marks=[base, belly, sole, socket, stalk, tailv, lips, nostril, core])
skin0, pal0 = K._skin, K._pal
def skin(P, N): c_, hm, ro, em = skin0(P, N); tn, br_, ed = wet(P); return c_, hm + .0010 * (br_ - .5), ro - .06 * ed, em
SLIT = cKDTree(np.vstack([hull(np.linspace(al(.30), al(.88), 40), np.full(40, np.radians(80.)), np.zeros(40)) * V(m_, 1, 1) for m_ in (1, -1)]))
def dew(N):   # one drop of clear water: the sky lies on top of it, a horizon runs round it, light gathers at the bottom
    az = np.arctan2(N[:, 0], N[:, 2]); up_ = N @ unit(V(-.18, .92, .34)) - .05 * np.sin(az * 3 + .6) - .03 * np.sin(az * 7); w = np.maximum(smooth(.945, .975, N @ unit(V(-.42, .52, .74))), smooth(.965, .985, N @ unit(V(.50, .48, -.72)))); lo = smooth(.35, .98, N @ unit(V(.25, -.88, .40)))
    c = ramp(['#1c6cf0', '#0e3fb4', '#123f9e', '#2f86f4'], .5 + .5 * N[:, 1]); c = mix(c, ramp(['#e6fbff', '#9fdcff', '#58aeff'], smooth(.16, 1., up_)), smooth(.13, .19, up_) * .92); c = mix(c, hexc('#86f4ff'), lo * .85); c = mix(c, np.ones(3), w); return c, c * .16 + hexc('#6fe6ff') * (lo * .35)[:, None] + w[:, None] * .7
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p); s = x - .5
    if nm in ('great', 'hood', 'mask', 'fern', 'loose', 'sail'):
        if nm == 'sail': a = np.interp(t, [0, .15, .35, .6, .85, 1.], [.30, .36, .47, .62, .78, .92]); nv, L_, W, sd = 7.5, 1.7, .75, 5.
        else: a0, _ = along(P, False); a = {'great': a0 + .10 * (t - .4), 'hood': .15 + .30 * t, 'mask': .135 + .25 * smooth(.10, 1., t) ** 1.2, 'fern': a0 + .07 * t, 'loose': np.interp(np.linalg.norm(P - TC, axis=1), [.10, .28], [.84, .74])}[nm]; nv, L_, W, sd = (7. if nm == 'great' else 5.), .6 if nm == 'great' else .4, .24, 9.
        a_, vn, mid = veined(t + (.02 if nm != 'sail' else .0), x, nv, 1.3 if nm != 'sail' else .0); a = a + .10 * a_ ** 1.5 * (1 if nm != 'loose' else .3); dr = np.abs(s) * W
        c_, r_ = painted(a, t * L_ + dr * .55 + np.where(s > 0, 3., 0), s * W - np.sign(s) * t * L_ * .10, .024 if nm != 'sail' else .034, .22 if nm != 'sail' else .34, sd, .16 if nm != 'sail' else .20); c_ = c_ * (1 - .42 * smooth(.80, 1., a_))[:, None]; hal = smooth(.55, .0, a_) * smooth(1., .5, t); c_ = mix(c_, c_ * 1.15 + V(.10, .08, .0), hal * .5); br_ = np.interp(t, [0, .5, 1], [1., .75, .30]); vc = mix(LITE, year(a - .10) * 1.2, .25); c_ = mix(c_, vc, vn * .92); g_ = {'great': .55, 'hood': .40, 'mask': .42, 'fern': .50, 'loose': .80, 'sail': .85}[nm]
        em = (X('#ffb02a') * (smooth(.20, .0, t) * .55 * (nm == 'great'))[:, None]) + vc * (vn * br_ * g_)[:, None] + year(a - .06) * (hal * br_ * (.08 if nm != 'loose' else .4) * g_)[:, None]; hm = hm + r_ + .0022 * vn; ro = lerp(ro, .36, .5)
        if nm == 'mask': tp_ = smooth(.24, .06, t); c_ = mix(c_, mix(X('#86e59a'), X('#f2ffd0'), smooth(.26, .06, a_)), tp_); em = em * (1 - tp_)[:, None] + c_ * (tp_ * .10)[:, None]; hm = hm * (1 - tp_)
        if nm == 'great': gl = np.exp(-(SLIT.query(P, workers=-1)[0] / .050) ** 2); c_ = mix(c_, X('#ffd86a'), gl * .55); em = em + X('#ffa628') * (gl * .85)[:, None]
        if nm == 'loose': bl = smooth(.23, .07, np.linalg.norm(P - TC, axis=1)); c_ = mix(c_, ramp(['#3a2ad0', '#2f8bff', '#a8ecff'], np.clip(.35 * (1 - a_) + .6 * vn + .15 * bl, 0, 1)), bl); em = mix(em, c_ * .8, bl) + c_ * .10
    elif nm == 'blade':   # young green where it leaves the sail, red where it has flown round once
        k = HKD.query(P, workers=-1)[1] / 399; a_ = np.abs(s) * 2; g_ = noise3(np.c_[t * 3, s * 60, 0 * t + k * 9], 1., 2); c_ = ramp(['#23b060', '#5fd23c', '#c4e436', '#ffc42a', '#ff7a26', '#f03a30', '#c4183f', '#8a1550'], np.clip(k * 1.02 + .10 * (g_ - .5) + .05 * a_, 0, 1)); c_ = c_ * (.80 + .34 * g_)[:, None]; mid = smooth(.20, .06, a_) * smooth(1., .85, t); ed = smooth(.74, .95, a_); lt = mix(c_, X('#fff2b0'), .72); c_ = mix(c_, lt, np.clip(mid * .85 + ed * .55, 0, 1)); em = c_ * (.16 + .50 * mid + .34 * ed)[:, None]; ro = ro * 0 + .32
    elif nm == 'drop': c_, em = dew(N); hm = hm * 0; ro = ro * 0 + .10
    elif nm == 'sprig': a_, vn, mid = veined(t, x, 4., .8); c_ = mix(ramp(['#1f9a4c', '#59d04a', '#c8ef5a'], np.clip(t * .9 + .2 * a_, 0, 1)), LITE, vn * .8); em = LITE * (vn * .25)[:, None] + c_ * .05
    elif nm == 'vine': c_ = ramp(['#2c9448', '#4fc64c', '#b6ea4e', '#ffe27a'], t); em = X('#ffd04a') * (smooth(.45, 1., t) * .55)[:, None]
    elif nm in ('petal', 'petal2'):   # blossom at the eye, leaf at the tip
        a = np.abs(s) * 2; q = ['#8fe6b4', '#f2609c', '#ff5c9c', '#ff98b4', '#c8ec98', '#5fce7c'] if nm == 'petal' else ['#a6ecbc', '#f884b0', '#ff78ae', '#ffb0c0', '#d2f0a4', '#78d888']; br_ = noise3(np.c_[t * 4, s * 26, 0 * t + P[:, 0]], 1., 2); c_ = ramp(q, np.clip(t * 1.02 + .10 * (br_ - .5) - .05 * a, 0, 1)) * (.88 + .24 * br_)[:, None]; r_ = smooth(.10, .03, a); c_ = mix(c_, X('#fff6dc'), r_ * .55 * smooth(1., .5, t)); em = c_ * (.12 * smooth(.9, .1, t))[:, None]
    elif nm == 'lidleaf': a = np.abs(s) * 2; g_ = noise3(P, 60., 2); vn = np.maximum(smooth(.16, .05, a), .5 * smooth(.12, .03, np.abs(((t * 9 - a * .9) % 1) - .5)) * smooth(1., .7, a)); c_ = mix(ramp(['#8feab6', '#7fe6a6', '#8fe884', '#d2f07a'], np.clip(t + .16 * (g_ - .5), 0, 1)), X('#eaffd8'), vn * .6) * (1 - .18 * smooth(.75, 1., a))[:, None]
    elif nm == 'lid':   # folded leaf round the eye: veins run from the rim into the cheek, a thin dark line holds the eye
        g_ = noise3(P, 40., 2); vn = smooth(.10, .02, np.abs(((x * 16 + .25 * np.sin(t * 5)) % 1) - .5)) * smooth(.20, .34, t) * smooth(.78, .52, t); fo = np.maximum(smooth(.075, .0, np.abs(t - .50)), 0 * t); c_ = ramp(['#d8ffd4', '#a9f3bb', '#74dfa4', '#8fe9b8'], np.clip(t + .16 * (g_ - .5), 0, 1)); c_ = c_ * (1 - .30 * fo)[:, None]; c_ = mix(c_, X('#eaffd8'), vn * .5); c_ = mix(c_, X('#0e3a2a'), smooth(.165, .095, t)); hm = hm + .0010 * vn
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.62, .50, .60); K.alive = .10
# ------------------------------------------------------------------ pose: the slow rocking step of a chameleon, one forefoot in the air, and it looks back at you
PO = {}
def step(side, J, names, d, tilt=(0, 0, 0)):
    """Moves a foot by d; elbow follows by itself, the mitten keeps flat (tilt turns it)."""
    from scipy.optimize import minimize
    m = V(1 if side == 'R' else -1, 1, 1); A, E, W = [q * m for q in J]; T = W + V(*d); ro = lambda a: Rotation.from_euler('xyz', a)
    def f(a): R1, R2 = ro(a[:3]), ro(a[3:]); e_ = A + R1.apply(E - A); w = e_ + (R2 * R1).apply(W - E); return 400 * ((w - T) ** 2).sum() + .02 * (a ** 2).sum() + 6 * max(0, (E - e_)[0] * m[0] - .02) ** 2
    a = minimize(f, np.zeros(6), method='BFGS').x; R3 = ro(tilt) * (ro(a[3:]) * ro(a[:3])).inv(); PO[names[0] + side] = list(a[:3]); PO[names[1] + side] = list(a[3:]); PO[names[2] + side] = list(R3.as_euler('xyz'))
JF, JB = (S_, E_, W_), (A_, N_, F_); FN, BN = ('fa', 'fb', 'fc'), ('ba', 'bb', 'bc')
step('R', JF, FN, (.050, .190, .160), (.55, .1, -.25)); step('L', JF, FN, (0., .0, .040)); step('R', JB, BN, (.0, .0, -.050)); step('L', JB, BN, (.0, .0, .100))
K.pose = dict(neck=[.02, .42, 0], head=[.03, .66, .09], eyeR=[.0, -.05, 0], eyeL=[-.02, .10, 0], **PO, root=[0, -.72, 0])
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
# ------------------------------------------------------------------ alive in the game: the end of the tail comes apart into leaves, the sail ripples, leaves stay where it walked
from wonder import wonder
def tailend(A, N, q, P): d, j = AK.query(P * V(0, 1, 1), workers=-1); r = np.linalg.norm((P - TC) * V(0, 1, 1), axis=1); return smooth(.66, 1., (j - TE) / (NT - 1)) * smooth(.232, .250, r) * (P[:, 2] < -.66), 0, 0.
wonder(K, ends=[tailend], shed=[('sail', .62)], into='leaves', flow=[('sail', .30), ('hood', .45)], trace='leaves', power=(0, .90, -.10), reach=.34)
K.save(res=.0056, tris=34000, head_tex=2.2)
