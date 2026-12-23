"""ELECTRIC 4. ECHIDNAMO, the little power station.
Power: the crown of long rods that turns over its back. It winds up like a dynamo, the current closes the ring from tip to tip, and Runaway Wheel rolls out of exactly that ring.
One idea: a shy animal so full of current that its own spines float. Its back is warm amber with light deep inside, and over every glowing pit hangs the rod that belongs there, a hand's breadth away, held by nothing.
Impossible body: the shell does not touch the body. Short and middle rods roll over the back in a slow wave, the twelve longest have risen higher and turn as a wheel of their own.
Outline: a turning crown of rods over a low round body, a very long fine beak that curves down to the ground, digger claws of amber glass as long as its hand.
Something that cannot be: pebbles and dry grass near its feet lift off and begin to turn too.
Its story: it crept into a dead engine house, was frightened, curled up, and every wheel began to turn. It still hugs the pump.
Face: a plum mask, a long beak that ends in light (it feels the electricity of a heartbeat with it), small deep copper eyes under heavy friendly lids, and two little rods that hover over them as eyebrows.
60 plum and violet, 30 amber and tangerine, 10 aqua, the only cold light."""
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
K = Beast('electric_04'); GLOW = '#ff9a3a'; b = K.b; B = b.bone; rnd = np.random.default_rng(4); UP = V(0, 1, 0); K.shade = (.78, .62, .80)
K.pal('rod', ['#fff'], rough=.16); K.pal('claw4', ['#fff'], rough=.20); K.pal('tuft', ['#5a1f5e', '#a8385a', '#ff8a3a'], rough=.7); K.pal('ruff', ['#3f1750', '#6a2766', '#b5567a'], rough=.7); K.pal('stone', ['#4a3a5c', '#7d6a8c', '#c9a98a'], rough=.8); K.pal('straw', ['#b8742a', '#ffc85a', '#ffe9a8'], rough=.6)
# ------------------------------------------------------------ bones: low and round, elbows out, a digger
K.S, K.L, K.H = .62, .5, .66; H = K.H; K.hc = V(0, .700, .800); NK = V(0, .60, .52); K.nk = [NK, K.hc]; K.nb = NK; K.tail = [V(0, .50, -.74), V(0, .42, -.92)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .52, -.46]); B('spine', 'hips', [0, .60, -.14]); B('chest', 'spine', [0, .58, .24]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.06, -.12)); B('jaw', 'head', K.hc + V(0, -.12, .20)); B('tail0', 'hips', [0, .50, -.72])
S_, E_, W_ = V(.300, .54, .36), V(.500, .36, .27), V(.440, .150, .50); A_, N_, F_ = V(.270, .46, -.40), V(.480, .32, -.24), V(.445, .110, -.46)
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('fc', 'fb', W_); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
i0 = len(b.p); b.ell('spine', [0, .66, -.12], [.430, .400, .560], .12, rot(-4)); b.ell('chest', [0, .60, .30], [.320, .310, .330], .14); b.ell('hips', [0, .56, -.50], [.340, .330, .330], .12); b.ell('tail0', [0, .47, -.80], [.120, .100, .150], .10); b.cap('neck', [0, .60, .46], K.hc + V(0, -.02, -.06), .235, .165, .10); mark('trunk', i0)
i0 = len(b.p)
b.ell('faR', S_ + V(.02, .0, .0), [.170, .200, .180], .10); b.cap('faR', S_, E_, .135, .105, .06); b.ell('faR', lerp(S_, E_, .55) + V(.02, .03, .02), [.120, .135, .120], .06); b.cap('fbR', E_, W_, .098, .074, .05); b.ell('fbR', lerp(E_, W_, .32) + V(.018, .012, .0), [.104, .150, .110], .05, align(W_ - E_)); b.ell('fcR', W_ + V(.0, -.040, .040), [.120, .070, .110], .05)
b.ell('baR', A_ + V(.03, .0, .0), [.190, .220, .200], .10); b.cap('baR', A_, N_, .150, .105, .06); b.cap('bbR', N_, F_, .098, .066, .05); b.ell('bbR', lerp(N_, F_, .30) + V(.015, .0, -.02), [.098, .130, .100], .05, align(F_ - N_)); b.ell('bcR', F_ + V(.02, -.040, -.030), [.105, .062, .115], .05)
CL = []  # digger claws. The hind feet are turned the wrong way, as in every echidna
def toes(bn, w, dirs, k):
    for i, (x, z, dx, dz, l) in enumerate(dirs): a_, d = w + V(x, -.088, z), unit(V(dx, .02, dz)); q = a_ + d * .060 * k; b.cap(bn, a_, q, .042 * k, .034 * k, .020); CL.append((bn, q, d, l))
toes('fcR', W_, ((-.075, .110, -.30, 1., .20), (-.022, .135, -.06, 1., .27), (.038, .130, .20, 1., .26), (.088, .095, .55, 1., .19)), 1.); toes('bcR', F_, ((.095, -.075, 1.0, -.55, .20), (.065, -.115, .65, -1., .15), (.010, -.130, .15, -1., .12)), .9); mark('limb', i0)
# ------------------------------------------------------------ head: a soft round skull, cheeks, and a long fine beak that rises a little at the end
c, e = K._c, K._e; K.nz = 1.5; K.nos = []; h = K.h; i0 = len(b.p)
e('head', (0, .030, -.030), (.270, .250, .270), .08); e('head', (.140, -.070, .080), (.150, .140, .170), .08); e('head', (0, .060, .150), (.170, .130, .160), .08)
BK = catmull([V(*q) for q in ((0, -.010, .200), (0, -.045, .460), (0, -.125, .770), (0, -.270, 1.090), (0, -.455, 1.370), (0, -.625, 1.550))], 25); br_ = lambda t: float(np.interp(t, [0, .2, .45, .7, .90, 1.], [.150, .100, .067, .048, .036, .026]))
for i in range(0, 24, 3): c('head', BK[i], BK[i + 3], br_(i / 24), br_((i + 3) / 24), .035)
for i in range(0, 15, 3): c('head', BK[i] + UP * br_(i / 24) * .72, BK[i + 3] + UP * br_((i + 3) / 24) * .72, .036 - .0018 * i, .036 - .0018 * (i + 3), .030)  # the keel of the beak
for i in range(12, 24, 3): c('jaw', BK[i] - UP * br_(i / 24) * .55, BK[min(24, i + 3)] - UP * br_((i + 3) / 24) * .55 - V(0, 0, .02 * (i == 21)), .024, .020, .015)
c('head', (.060, .150, .235), (.150, .165, .140), .034, .044, .045); c('head', (.150, .165, .140), (.235, .110, .010), .044, .032, .050)  # soft brow
EY, ER = V(.1500, .0480, .1480), .0640; D0 = unit(V(.66, .06, .75)); LK = ER / .0585; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .062)), V(.066, .044, .046) * H, .026 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 13)
    for i in range(12): t = np.sin(np.pi * (i + .5) / 12) ** .5; c('head', Q[i], Q[i + 1], rad * (.55 + .45 * t), rad * (.55 + .45 * t), sm)
UPL, LOL = [(-.0550, .0040), (-.034, .0185), (-.004, .0190), (.030, .0085), (.0560, -.0120)], [(-.0550, -.0060), (-.030, -.0240), (.002, -.0305), (.032, -.0280), (.0555, -.0165)]
lid([(x * .97, y + .032) for x, y in UPL], .0180, 1.0, .018); lid([(x * .98, y + .015) for x, y in UPL], .0150, 1.03, .012); lid(UPL, .0085, 1.07, .007); lid([(x * .97, y - .018) for x, y in LOL], .0130, 1.0, .016); lid(LOL, .0070, 1.05, .007)
K.my = lambda P: K.hc[1] + np.interp(K.hp(P)[:, 2], BK[:, 2], BK[:, 1] - np.array([br_(t) for t in np.linspace(0, 1, 25)]) * .38) * H; K.mz = (.95, 1.60); mark('face', i0)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.060 * H)); K.dec.append(dict(o=h(*BK[-1]), d=V(0, 0, 1.), z=.060 * H))
from eyes import alive
def eyeballs(iris, one, S=384):
    """Real eyes behind soft lids: warm copper that fills the whole opening, light deep inside it."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.50 * m + .10, .02, 1.)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.; an = np.arctan2(y, x)
        RI, PU = 79., 24.; ir = smooth(RI + 6., RI - 6., ro); pu = smooth(PU + 1.5, PU - 1.5, ro); u_ = np.clip((ro - PU) / (RI - PU), 0, 1); fl = .5 + .5 * np.sin(an * 3 + 2.2 * np.sin(an * 2 + k)); I = ramp(['#f59a3a', '#cf6420', '#973a1a', '#5a1f1e', '#2c0f22'], np.clip(u_ + .12 * (fl - .5), 0, 1).ravel()).reshape(S, S, 3)
        c_ = mix(np.broadcast_to(hexc('#2a0f28'), I.shape), I, ir); c_ = mix(c_, np.broadcast_to(hexc('#0a0512'), c_.shape), pu); em = I * (ir * (1 - pu) * (.55 * np.exp(-(u_ / .30) ** 2) + .05))[..., None]
        c_, em = alive(c_, em, x * 1.078, y * 1.078, iris=(0, 0, .80), pupil=(PU / 80 * 1.078 / .80, PU / 80 * 1.078 / .80), calm=.30, fibre=1.1, glow=.8, top=.28); cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.18)
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=1.2: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for i, n in enumerate(('trunk', 'limb', 'face')): LAB[GR[n]] = i
# ------------------------------------------------------------ the shell that let go: rows of rods hang over the amber back and roll in a slow wave
ROWS, FI, PIT = 11, (0, 17, 34, 51, 68, 84), []; RODS, CREST = [], []
def back_pt(s, f): d = unit(V(np.sin(f), np.cos(f), 0) * (1 - .35 * s) + V(0, 0, lerp(.55, -.95, s))); return K.hit(V(0, .60, lerp(.26, -.40, s)), d)
def rod(p0, d, L_, r, bn, mirror, bend=0.):
    q = [p0 + d * L_ * t + V(0, -1, -.25) * bend * L_ * t * t for t in (0, .10, .42, .76, 1.)]; K.hard2(q, np.array([.10, .92, 1., .62, .02]) * r, 'rod', bn, mirror, n=13 if L_ > .5 else 8, seg=9 if L_ > .5 else 6)
for i in range(ROWS):
    s = i / (ROWS - 1); par = 'chest' if s < .28 else 'spine' if s < .70 else 'hips'; bn = f'veil{i}'; p, _ = back_pt(s, 0.); B(bn, par, p); env = np.sin(np.pi * np.clip(.15 + .74 * s, 0, 1)) ** .8
    for j, f0 in enumerate(FI):
        f = np.radians(f0 + (8.5 if i % 2 and f0 else 0)); mir = f0 > 0
        if f0 >= 84 and i % 2: continue
        p, n = back_pt(s, f); ph = 2 * np.pi * (1.45 * s + .02) - f * 1.3; w = .5 + .5 * np.sin(ph); T = unit(V(.10 * np.sin(f), .10, -1) - n * (V(.10 * np.sin(f), .10, -1) @ n)); st_ = .34 + .62 * w; d = unit(n * st_ + T * (1.06 - st_)); mid_ = (f0 in (34, 51) or (f0 < 34 and (i < 1 or i > 8))) and w > .30; L_ = (.40 if mid_ else .185) * (.80 + .25 * env) * rnd.uniform(.94, 1.06); gap = .055 + .070 * w; p0 = p + n * gap; rod(p0, d, L_, .0130 + .019 * L_, bn, mir, .05 * (1 - w)); PIT.append(p * V(1, 1, 1)); RODS.append((bn, p0, p0 + d * L_, f0, i))
        if f0 == 0: CREST.append((bn, p0 + d * L_, p0, p))
# the wave breaks behind it: loose rods trail off, each smaller than the one before
for i in range(4): t = i / 3; p0 = V(0, .90 - .12 * t + .05 * np.sin(t * 5.), -.98 - .52 * t); bn = f'veil{ROWS + i}'; B(bn, 'hips', p0); [rod(p0 + V(x * (1 - .5 * t), y, z), unit(V(x * .8, .30 - .4 * t + y, -1)), (.30 - .17 * t) * k, .024 - .010 * t, bn, x > 0, 0.) for x, y, z, k in ((0, .06, 0, 1.), (.17, -.06, .05, .85))]
# the wheel: twelve long rods have risen over the back and turn slowly round an axis of their own
AX = unit(V(0, 1, -.34)); W0 = V(0, 1.215, -.20); WX = V(1, 0, 0); WZ = np.cross(WX, AX); WH = []
for i in range(12): a = np.radians(15 + 30 * i); u = WX * np.cos(a) + WZ * np.sin(a); WH.append((W0 + u * .235, unit(AX * .70 + u * .72), .74 if i % 2 else .60))
WC = np.mean([p + d * l * .5 for p, d, l in WH], 0); B('ring0', 'spine', WC); [rod(p, d, l, .0270, 'ring0', False) for p, d, l in WH]
# two small rods hover over the eyes: its eyebrows
B('veil17', 'head', h(0, .25, .15)); K.pair('orbb', 'head', h(.15, .24, .16))
for (x, y, z), dx, l in (((.085, .222, .235), V(.66, -.02, -.42), .150), ((.200, .205, .110), V(.55, -.14, -.80), .110)): rod(h(x, y, z), unit(dx), l * H, .0135, 'orbbR', True)
# digger claws of amber glass, dark at the root
for bn, q, d, l in CL: hind = bn[0] == 'b'; dn = V(0, -1, 0); K.hard2([q - d * .030, q + d * l * .30 + UP * l * .10, q + d * l * .68 + UP * l * .02, q + d * l * .95 + dn * l * (.10 if hind else .22)], [.030 * (.8 if hind else 1), .033 * (.8 if hind else 1), .022, .0012], 'claw4', bn, True, n=14, seg=10)
# fur flames where the skin ends and the amber begins, and a ruff behind the cheeks
def lock(p, n, d, L_, w, pal, bn, mir=True, lift=.20):
    d = unit(d - n * (d @ n)); q0 = p - n * .012; K.hard2([q0, q0 + d * L_ * .36 + n * L_ * lift * .55, q0 + d * L_ * .72 + n * L_ * lift * .75, q0 + d * L_ + n * L_ * lift * .45], [w * .55, w, w * .62, w * .02], pal, bn, mir, flat=.42, n=7, seg=6)
EDGE = np.radians(99); near = lambda p: 'chest' if p[2] > .12 else 'spine' if p[2] > -.34 else 'hips'
for row, (df, l0, w0) in enumerate(((.02, .115, .026), (.13, .135, .029))):
    for i in range(26): s = (i + .5 * row) / 25.5 * 1.10 - .06; f = EDGE + df - .55 * smooth(.80, 1.05, s) * 0; p, n = back_pt(s, f); lock(p, n, V(.25, -.42, -1.), l0 * rnd.uniform(.85, 1.15), w0, 'tuft', near(p))
for row, (z, l0) in enumerate(((-.10, .115), (-.17, .130), (-.24, .145), (-.32, .150))):
    for i in range(13): f = np.radians(6 + i * 13.2 + 6.6 * (row % 2)); p, n = K.hit(h(0, .0, z), V(np.sin(f), np.cos(f), .0)); lock(p, n, V(.35 * np.sin(f), .35 * np.cos(f) - .15, -1.), l0 * rnd.uniform(.85, 1.15), .021, 'ruff', 'head' if row < 2 else 'neck', True, .20)
# ------------------------------------------------------------ real lightning: a bright core inside a violet skin of light, jagged, branching, tapering
K.pal('core', ['#f2fffd', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#d6fff8', '#48e6ea', '#1490d0'], glow=.95)
def strike(a, c_, bow, amp, r_, seed, br=4, dep=1, tip=(.55, .55)):
    """One stroke from a to c_: [(points, radii)], the first is the stem, then its branches."""
    g = np.random.default_rng(seed); a, c_ = np.asarray(a, float), np.asarray(c_, float); l = np.linalg.norm(c_ - a); n = max(6, int(l / .052)); u = np.linspace(0, 1, n + 1); P = a + (c_ - a) * u[:, None] + np.asarray(bow, float) * (4 * u * (1 - u))[:, None]; D = np.zeros((n + 1, 3))
    for m, k in ((3, 1.), (7, .60), (15, .38), (n, .16)):
        q = np.sort(np.r_[0, np.linspace(0, 1, m + 1)[1:-1] + g.uniform(-.3, .3, max(m - 1, 0)) / m, 1]); d = g.normal(size=(len(q), 3)); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; d[0] = d[-1] = 0; D += k * np.stack([np.interp(u, q, d[:, i]) for i in range(3)], 1)
    P = P + D * amp * l; out = [(P, r_ * np.interp(u, [0, .12, .85, 1], [tip[0], 1, .85, tip[1]]))]
    for j in range(br):
        i = int(n * np.clip((j + .7) / (br + .4) + g.uniform(-.05, .05), .08, .92)); t = unit(P[min(n, i + 2)] - P[max(0, i - 2)]); w = g.normal(size=3); w = unit(w - t * (w @ t)); an = np.radians(g.uniform(28, 55)); e_ = P[i] + (t * np.cos(an) + w * np.sin(an)) * l * g.uniform(.15, .36) * (1.1 - .5 * j / br); out += strike(P[i], e_, (0, 0, 0), amp * 1.15, r_ * .55, seed * 31 + j, 2 if dep and np.linalg.norm(e_ - P[i]) > .16 else 0, 0, (1., .08))
    return out
def lightning(S_, bn, back=None, flat=False, hw=5.0):
    """Core: a thin tube. Light: four thin blades round it, so that from every side the core has a violet edge."""
    for P, R_ in S_:
        T = unit3(np.gradient(P, axis=0)); n1 = unit3(np.cross(T, V(0, 1, 0) if flat else V(.43, .15, .89))); n2 = np.cross(T, n1); n1, n2 = (n1, n2) if flat else ((n1 + n2) * .7071, (n2 - n1) * .7071); m = len(P); v, f, t = [], [], []; a = np.arange(5) / 5 * 6.2832; v0 = (P[:, None] + R_[:, None, None] * (np.cos(a)[None, :, None] * n1[:, None] + np.sin(a)[None, :, None] * n2[:, None])).reshape(-1, 3)
        f0 = np.array([q for i in range(m - 1) for k in range(5) for q in ([i * 5 + k, i * 5 + (k + 1) % 5, (i + 1) * 5 + k], [i * 5 + (k + 1) % 5, (i + 1) * 5 + (k + 1) % 5, (i + 1) * 5 + k])]); w = v0[f0[:10]]; f0 = f0 if (np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]) * (w.mean(1) - P[:2].mean(0))).sum() > 0 else f0[:, ::-1]
        put = lambda v, f, pal, t: K.parts.append(((v if back is None else back(v), f, np.c_[2 * K.T(pal) + np.clip(t, .02, .98), np.zeros(len(v))]), 8, bn, False)); put(v0, f0, 'core', np.full(len(v0), .7))
        for d in ((n1, -n1) if flat else (n1, n2, -n1, -n2)):
            v = np.concatenate([P + d * R_[:, None] * .5, P + d * (R_ * hw)[:, None]]); f = np.array([q for i in range(m - 1) for q in ([i, i + 1, m + i], [i + 1, m + i + 1, m + i])]); k = np.r_[np.full(m, .05), np.full(m, .95)]; put(v, f, 'halo', k); put(v + np.cross(d, T)[np.r_[np.arange(m), np.arange(m)]] * 1e-4, f[:, ::-1], 'halo', k)
LIT = []
for i in range(12):  # the current closes the ring, from tip to tip and once more round the roots
    (p, d, l), (q, e_, m_) = WH[i], WH[(i + 1) % 12]; q_ = strike(p + d * l, q + e_ * m_, AX * .03, .070, .0056, 30 + i, 1, 0, (.7, .7)); lightning(q_, 'ring0', hw=5.); LIT.append(np.vstack([w for w, _ in q_])); lightning(strike(p + d * .02, q + e_ * .02, (0, 0, 0), .10, .0032, 60 + i, 0, 0, (.8, .8)), 'ring0', hw=5.)
for i, (s_, f_) in enumerate(((.18, 0), (.42, 17), (.42, -17), (.70, 0))):  # and rises to it from the back
    p, _ = back_pt(s_, np.radians(abs(f_))); p = p * V(np.sign(f_) or 1, 1, 1); u = p - W0; u = unit(u - AX * (u @ AX)); q_ = strike(p, W0 + u * .22, (0, 0, 0), .085, .0044, 80 + i, 1, 0, (1., .5)); lightning(q_, 'spine', hw=5.); LIT.append(np.vstack([w for w, _ in q_]))
g_ = np.random.default_rng(8)
for bn, p0, tip, f0, i in RODS:  # from the glowing pit up to its rod, only here and there
    if f0 in (17, 51) and i % 3 == (f0 == 51):
        for m in (1, -1): p, _ = back_pt(i / (ROWS - 1), np.radians(f0 + (8.5 if i % 2 else 0))); M = V(m, 1, 1); q_ = strike(p * M, p0 * M, (0, 0, 0), .10, .0026, int(g_.integers(1, 9999)), 1, 0, (1., .7)); lightning(q_, bn, hw=5.)
# ------------------------------------------------------------ paint
SOCK = cKDTree(np.array(PIT)); TIPS = cKDTree(np.vstack(LIT)); AQ, AM, GO, TA, PL = hexc('#38f0e6'), hexc('#ff9a2e'), hexc('#ffe08a'), hexc('#f0602a'), hexc('#5a2360')
XS = [V(.29, .84, .06), V(.32, .70, .22), S_, E_, W_, W_ + V(0, -.06, .16)], [V(.30, .84, -.36), V(.31, .66, -.40), A_, N_, F_, F_ + V(.06, -.06, -.12)]
def limbline(A):  # distance to three thin lines of current that run down each limb into the claws
    o = np.full(len(A), 9.); U_ = np.zeros(len(A))
    for J in XS:
        Q = catmull([V(*q) for q in J], 120); T_ = cKDTree(Q); d, j = T_.query(A, workers=-1); tg = unit3(np.gradient(Q, axis=0))[j]; r = A - Q[j]; e1 = unit3(np.cross(tg, V(0, 0, 1.))); e2 = np.cross(tg, e1); a = np.arctan2((r * e2).sum(1), (r * e1).sum(1)); u = j / 120.
        for a0, am, fr in ((2.75, .30, 5.), (3.55, .24, 6.5), (1.9, .26, 4.2)): da = np.abs((a - a0 - am * np.sin(u * fr + a0) + np.pi) % (2 * np.pi) - np.pi) * np.maximum(d, .03); o = np.minimum(o, np.where((d < .26) & (u > .01) & (u < .97), da, 9.)); U_ = np.where(da <= o, u, U_)
    return o, U_
def dome(A):  # how far the amber back reaches: 1 on the back, 0 on the fur
    q = (A - V(0, .60, -.12)); th = np.degrees(np.arctan2(q[:, 0], q[:, 1])); e_ = 98 + 5 * np.sin(A[:, 2] * 9.); z_ = smooth(.500, .455, A[:, 2] + .35 * np.clip(A[:, 1] - .8, 0, 1)) * smooth(-.88, -.80, A[:, 2]); return smooth(e_ + 2, e_ - 4, th) * z_
K.coat('#4a1c56', '#5c2562', '#d9805a', 'fur', .021, under=lambda A, N: smooth(.42, .22, A[:, 1]) * smooth(.36, .20, A[:, 0]) * .75, nose=None, mouthc='#2a0f2a', legs='#33133f', rough=.74); skin0 = K._skin
FL = [catmull([V(*q) for q in L_], 90) for L_ in (((.150, -.012, .225), (.130, -.045, .420), (.080, -.110, .720), (.050, -.205, 1.000)), ((.235, .030, .080), (.262, -.020, -.030), (.250, -.040, -.170), (.225, -.020, -.300)), ((.205, -.045, .140), (.225, -.100, .020), (.215, -.135, -.120), (.190, -.130, -.260)))]; FT = [cKDTree(q[:, [2, 1]]) for q in FL]  # drawn from the side, so a line never breaks where the cheek bulges
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2, n3 = noise3(P, 4., 4) - .5, noise3(P, 16., 3) - .5, noise3(P, 9., 4) - .5; up = N[:, 1]
    tr = smooth(.30, .72, A[:, 1] + .10 * n1); c_ = mix(c_, ramp(['#2a1038', '#4c1d58', '#7d2f6c', '#b8486a'], np.clip(.10 + .62 * tr + .5 * n1, 0, 1)), .62 * (lb != 2)[:, None] * np.ones((1, 1)) if False else .62 * (lb != 2))
    # the amber back: dark honey at the edge, light deep inside, and a pit of light under every rod
    k = dome(A) * (lb == 0); d, j = SOCK.query(A, workers=-1); d = d * 1.35; dp = np.clip(.42 + .55 * n3 + .35 * up + .20 * n1, 0, 1); gc = ramp(['#4a1230', '#a8341c', '#f0761e', '#ffb43c'], dp); vein = smooth(.045, .010, np.abs(n3)) * .5; gc = mix(gc, hexc('#ffd98a'), vein); rg = np.exp(-((d - .040) / .010) ** 2); pit = smooth(.036, .022, d); hal = np.exp(-(d / .075) ** 2); gc = mix(gc, hexc('#5a1626'), rg * .75); gc = mix(gc, mix(AQ, hexc('#eafffb'), smooth(.024, .006, d)), pit)
    c_ = mix(c_, gc, k); hm = hm * (1 - k) + k * (.0050 * n3 - .010 * pit + .004 * rg); ro = ro * (1 - k) + .30 * k; em = em * (1 - k)[:, None] + (hexc('#ff8a26') * (k * (.10 + .22 * dp + .20 * vein))[:, None]) * (1 - pit)[:, None] + AQ * (k * (pit * .80 + hal * .10))[:, None]
    rim = np.exp(-((dome(A) - .5) / .30) ** 2) * (lb == 0); c_ = mix(c_, hexc('#8f2f3c'), rim * .5)
    # current runs down the limbs into the claws
    z = (lb != 2) * (1 - k); d, u = limbline(A); ln = z * smooth(1.25, .75, d / .0085); ha = z * np.exp(-(d / .026) ** 2); pu = (.5 + .5 * np.sin(u * 26.)) ** 3; co = z * smooth(1.3, .5, d / .0038) * pu; c_ = mix(c_, hexc('#2a0d36'), ha * .55); c_ = mix(c_, mix(hexc('#c8622c'), hexc('#ffc07a'), smooth(.8, .1, d / .0085)), ln); c_ = mix(c_, hexc('#dcfffa'), co); hm = hm * (1 - ln) + .0035 * ln; em = em + hexc('#ff8a3a') * (ln * .26)[:, None] + AQ * (co * .8)[:, None]
    # face: a plum mask, lighter on the cheeks, the beak goes from plum to amber glass and ends in light
    z = (lb == 2) * smooth(-.36, -.16, q[:, 2]); bz = q[:, 2]; fc = ramp(['#3a1546', '#6a2a68', '#9a4478', '#d06a78'], np.clip(.52 - .9 * q[:, 1] * (bz < .4) + .20 * up + .55 * n1 - .15 * smooth(.2, .5, bz), 0, 1)); g = smooth(.42, 1.46, bz + .10 * n1); fc = mix(fc, ramp(['#6a2a5e', '#b8402c', '#f4801e', '#ffc048', '#fff0b8'], g), smooth(.34, .62, bz)); mk = np.exp(-(np.linalg.norm((np.c_[X, q[:, 1:]] - (EY + D0 * ER)) / V(1.2, 1., 1.2), axis=1) / .088) ** 4); fc = mix(fc, hexc('#23092f'), mk * .82); ec = z * 0.
    for i, T_ in enumerate(FT): d, j = T_.query(q[:, [2, 1]], workers=-1); d = np.where((X > .025) & (np.abs(N[:, 0]) > .30), d, 9.); t_ = j / 90.; w = .0100 * np.interp(t_, [0, .15, .6, 1], [.4, 1, .7, .1]); l_ = smooth(1.2, .7, d / w); fc = mix(fc, hexc('#ff9a3a') if i else hexc('#ffd27a'), l_ * .92); ec = ec + l_ * .30
    dt = np.abs(((bz * 13.) % 1) - .5) / 13.; side = np.abs(q[:, 1] - np.interp(bz, BK[:, 2], BK[:, 1])); do = smooth(.0135, .0085, np.hypot(dt, side - .0)) * smooth(.72, .84, bz) * (bz < 1.44) * (X > .012); fc = mix(fc, hexc('#d8fffa'), do)  # the small pits with which it feels a heartbeat
    sd = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; so = np.exp(-np.clip(sd, 0, None) / .012); fc = fc * (1 - .60 * so)[:, None]; nst = smooth(.013, .008, np.linalg.norm((np.c_[X, q[:, 1:]] - V(.013, -.592, 1.540)) / V(1, 1, 1.6), axis=1)); fc = fc * (1 - .85 * nst)[:, None]; yy = q[:, 1] - (K.my(P) - K.hc[1]) / H; li = np.exp(-(yy / .0045) ** 2) * smooth(.95, 1.05, bz); fc = fc * (1 - .60 * li)[:, None]
    c_ = mix(c_, fc, z); em = em * (1 - z)[:, None] + (hexc('#ffb04a') * (ec * z + z * smooth(1.15, 1.52, bz) * .70 * (1 - nst))[:, None] + AQ * (do * z * .8)[:, None]); hm = hm * (1 - .7 * z * smooth(.30, .5, bz)) - .004 * li * z; ro = ro * (1 - z * smooth(.5, .9, bz)) + .28 * z * smooth(.5, .9, bz)
    # the crest lights what lies under it
    d = TIPS.query(P, workers=-1)[0]; gl = np.exp(-(d / .20) ** 1.5) * (1 - .6 * k); c_ = mix(c_, hexc('#9ff5f0'), gl * .22); em = em + AQ * (gl * .10)[:, None]; return c_, hm, np.clip(ro, .16, .95), em
K._skin = skin; _pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['rod']:  # amber glass: honey with a core of light, a cold spark at the root
        n1, n2 = noise3(P, 7., 4) - .5, noise3(P * V(1, .5, 1), 30., 3) - .5; c_ = ramp(['#6a2416', '#b04a1e', '#e8842a', '#ffc04e', '#fff4d6'], np.clip(t * 1.02 + .14 * n1, 0, 1)); li = smooth(.25, .95, N[:, 1] * .7 + N[:, 2] * .4 + .5 * n2); c_ = mix(c_, hexc('#ffe6b0'), li * .28); cw = np.cos((t * 44. + .30 * N[:, 0] + .22 * N[:, 2]) * 2 * np.pi); gr = .62 * smooth(.45, .95, cw) * smooth(.04, .10, t) * smooth(.90, .74, t); c_ = c_ * (1 - .58 * gr)[:, None]; rt = smooth(.12, .02, t)  # a fine coil is wound into every rod
        c_ = mix(c_, hexc('#b8fff4'), rt * .8); return c_, -.0011 * gr, np.full(len(P), .26), hexc('#ff7a22') * (.08 + .22 * smooth(.35, 1., t))[:, None] + hexc('#fff0c4') * (.72 * smooth(.78, 1., t))[:, None] + AQ * (rt * .55)[:, None]
    if p is K.pals['claw4']:
        n1 = noise3(P, 12., 4) - .5; c_ = ramp(['#2a0f30', '#7a2030', '#e8641a', '#ffb648', '#fff2c8'], np.clip(t + .15 * n1, 0, 1)); return c_, .002 * n1, np.full(len(P), .20), hexc('#ff8a22') * (.24 * smooth(.3, 1., t))[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
# ------------------------------------------------------------ pose: it has heard you. One paw up, beak lifted, the wave rises over its shoulders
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
G = Rig()
for n, v in dict(hips=[-.02, .02, .0], spine=[-.02, .03, .02], chest=[-.02, .05, .02], neck=[-.12, .10, .02], head=[.10, .24, -.05], jaw=[.03, 0, 0], tail0=[.1, .1, 0]).items(): G.set(n, v)
LOWC = {}
def limb(c, k, tgt, pole, rest, par, fwd, yaw, pitch=0.):
    m = V(1 if c == 'R' else -1, 1, 1); G.ik(k + 'a', k + 'b', c, rest, par, tgt, pole, (.8, .15, .5 if k == 'b' else -.6)); G.turn(k + 'c' + c, rot(pitch, yaw * m[0]))
limb('R', 'f', (.470, .150, .56), (1, .3, -.7), (S_, E_, W_), 'chest', 1, 8); limb('L', 'f', (-.480, .300, .72), (-1, .2, -.6), (S_, E_, W_), 'chest', 1, 6, 16); limb('R', 'b', (.470, .110, -.52), (1, .25, .7), (A_, N_, F_), 'hips', 1, 0); limb('L', 'b', (-.450, .110, -.36), (-1, .25, .7), (A_, N_, F_), 'hips', 1, 0)
K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
# ------------------------------------------------------------ the ground answers: pebbles and straw lift off and begin to turn, sparks run from the claws
def back(n): R, t = G.g(n); return lambda v: (np.asarray(v) - t) @ R
B('perch', 'root', V(0, 0, 0)); PB = []
for i, (x, y, z, r) in enumerate(((.84, .25, 1.16, .060), (.52, .34, 1.36, .040), (.60, .19, .98, .046))):
    bn = f'orb{i}'; B(bn, 'root', V(x, y, z)); g2 = np.random.default_rng(i + 3); v = np.array([V(np.cos(a) * np.cos(t), np.sin(t), np.sin(a) * np.cos(t)) for t in np.linspace(-1.57, 1.57, 7) for a in np.arange(9) / 9 * 6.2832]); v = v * (1 + .5 * (noise3(v + i * 3., 1.6, 2) - .5))[:, None] * V(1.15, .78, 1.) * r; f = np.array([t for a in range(6) for k in range(9) for t in ([a * 9 + k, (a + 1) * 9 + k, a * 9 + (k + 1) % 9], [a * 9 + (k + 1) % 9, (a + 1) * 9 + k, (a + 1) * 9 + (k + 1) % 9])]); w_ = v[f]; f = f if (np.cross(w_[:, 1] - w_[:, 0], w_[:, 2] - w_[:, 0]) * w_.mean(1)).sum() > 0 else f[:, ::-1]; K.parts.append(((V(x, y, z) + v, f, np.c_[2 * K.T('stone') + np.clip(v[:, 1] / r * .5 + .5, .02, .98), np.zeros(len(v))]), 8, bn, False)); PB.append(V(x, y, z) - UP * r * .7)
    q = V(x, y, z) + V(g2.uniform(-.12, .12), g2.uniform(.05, .14), g2.uniform(-.1, .1)); d = unit(V(g2.uniform(-1, 1), g2.uniform(-.2, .6), g2.uniform(-1, 1))); K.hard2([q, q + d * .055, q + d * .12 + UP * .01, q + d * .17 + UP * .03], [.001, .0085, .0075, .0006], 'straw', bn, False, flat=.4, n=8, seg=6)
HR, HT = G.g('head'); TP = HR @ h(*BK[-1]) + HT + V(0, -.012, .010); q_ = strike(TP, V(TP[0] + .05, .012, TP[2] + .06), (0, 0, 0), .085, .0050, 5, 2, 0, (.9, .5)); lightning(q_, 'perch', None, hw=5.)  # the beak touches the ground with light
for j, an in enumerate(np.radians((-140, -70, -10, 45, 110, 165))): d = V(np.sin(an), 0, np.cos(an)); a = V(TP[0] + .05, .012, TP[2] + .06) + d * .03; q_ = strike(a, a + d * (.30 + .10 * (j % 2)), (0, 0, 0), .085, .0040, 140 + j, 1, 0, (1., .1)); lightning([(np.c_[w[:, 0], np.full(len(w), .012), w[:, 2]], r_) for w, r_ in q_], 'perch', None, True, 4.2)
for j in range(3): d = HR @ unit(V((j - 1) * .9, .25, .5)); q_ = strike(TP, TP + d * .11, (0, 0, 0), .10, .0024, 150 + j, 1, 0, (1., .1)); lightning(q_, 'head', back('head'), hw=5.)
for i, p in enumerate(PB): q_ = strike(p, V(p[0] * .96, .012, p[2]), (0, 0, 0), .09, .0026, 90 + i, 1, 0, (1., .6)); lightning(q_, 'perch', None, hw=5.)
g_ = np.random.default_rng(17)
for c_, bn, wr in (('R', 'fcR', W_), ('R', 'bcR', F_), ('L', 'bcL', F_ * V(-1, 1, 1))):
    o = G.at_(bn, wr + V(0, 0, .16 if bn[0] == 'f' else -.10)) * V(1, 0, 1)
    for j in range(5 if bn[0] == 'f' else 3): an = np.radians(g_.uniform(-80, 80) + (20 if bn[0] == 'f' else 180 * 0 + 90 * (1 if c_ == 'R' else -1))); d = V(np.sin(an), 0, np.cos(an)); a = o + d * .10 + V(0, .012, 0); q_ = strike(a, a + d * g_.uniform(.22, .44), (0, 0, 0), .085, .0040, int(g_.integers(1, 9999)), 2, 0, (1., .1)); lightning([(np.c_[w[:, 0], np.full(len(w), .012), w[:, 2]], r_) for w, r_ in q_], 'perch', None, True, 4.2)
from wonder import wonder
def amber(A, N, q, P):  # the back is one window into amber, only the lit pits stay free
    return dome(A) * (LAB[owner(BASE, P)[:, 0].astype(int)] == 0) * smooth(.040, .056, SOCK.query(A, workers=-1)[0]), 0, 0.
wonder(K, sky='amber', window=[amber], colors=['#5a1430', '#f0761e', '#ffe08a'], heart=(0, .62, -.10), ends=[('halo', -.10, 1.)], into='light', trace='sparks', power='ring0', reach=.42)
K.save(tris=80000)
