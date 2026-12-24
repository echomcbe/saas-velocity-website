"""AEONYX, THE LIVING RING. The last being: he does not carry the ring, he is it. Tail, back, neck and two great horns close one circle,
the 168 rings of the twelve classes hang in it. Night-violet velvet, one long bone mask that runs into the horns, warm seams, four long legs.
Build: aeonyx.py out.glb [texture size]   (DRAFT=1 coarse and quick).  Units while building: 1 = 10 m; the file is written in metres.
The outline is three() of work/aeonyx_god/three.py, the picture the owner loved. Left and right are NOT mirrored."""
import os, sys, time, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from forge import *
import numba as nb
import fast_simplification as fs
from scipy.interpolate import PchipInterpolator as PI

DRAFT = bool(os.environ.get('DRAFT'))
out, TEX = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
T0 = time.time()
def say(*a): print(f'[{time.time() - T0:6.1f}s]', *a, flush=True)
unit = lambda a: np.asarray(a, float) / (np.linalg.norm(a) + 1e-12)
RN = np.random.default_rng(7)

# ================================================================ shape: chains of (flattened) cones
CY, R = 2.42, 1.74
def P(a, r=.1, f=1., q=0., x=0.): return [x, CY + (R + q) * np.cos(np.radians(a)), (R + q) * np.sin(np.radians(a)), r, f]
def X(x, y, z, r, f=1.): return [x, y, z, r, f]
def lifty(y): return y + .50 * np.clip(y / .9, 0, 1)          # he stands higher than first drawn, exactly as in the loved picture
BODY, FACE, BONE, HOOF = 0, 1, 2, 3
CH = []                                                          # chain: group, kind (1 add, -1 cut, 2 plate region), k, flat axis, points, bone, tag
def add(P_, grp=BODY, k=.12, flat=(1, 0, 0), n=None, kind=1, bone='chest', tag=0, lift=True):
    Q = np.array([list(p) + [1.] * (5 - len(p)) for p in P_], float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q[:, :3], axis=0), axis=1))]
    if len(Q) > 2: t = np.linspace(0, d[-1], n or len(Q) * 4); Q = np.stack([PI(d, Q[:, c])(t) for c in range(5)], 1)
    else: t = d
    if lift: Q[:, 1] = lifty(Q[:, 1])
    CH.append(dict(grp=grp, kind=kind, k=k, ax=unit(flat), Q=Q, u=t, bone=bone, tag=tag)); return Q
def jit(pts, s, seed):  # one side is never the copy of the other
    r = np.random.default_rng(seed); o = []
    for p in pts: q = list(p) + [1.] * (5 - len(p)); q[:3] = list(np.array(q[:3]) + r.normal(0, s, 3)); q[3] *= 1 + r.normal(0, s * 1.2); o.append(q)
    return o
def side(pts, sg): return [[p[0] * sg] + list(p[1:]) for p in pts]
def both(pts, s=.012, seed=1, flat=(1, 0, 0), **kw):
    for sg in (1, -1): add(side(jit(pts, s, seed + (sg < 0) * 50) if s else pts, sg), flat=(flat[0] * sg, flat[1], flat[2]), **kw)

# ---- trunk, neck and tail: one half of the great circle (three.py)
add([P(36, .130, q=-.10), P(50, .165, q=-.14), P(66, .235, q=-.10), P(84, .350, q=-.03), P(102, .450), P(120, .430), P(138, .330, q=-.02), P(156, .265), P(172, .275), P(188, .235), P(208, .185), P(232, .145), P(258, .108), P(284, .074), P(304, .042), P(318, .006)], k=.16, n=90, tag=1)
# ---- soft muscle: breast, throat, belly, haunch. Left and right differ a little
for sg, j in ((1, 1.0), (-1, .93)):
    add([P(82, .10, q=.02, x=sg * .17), P(100, .24 * j, q=.04, x=sg * .19), P(114, .12, q=.02, x=sg * .17)], k=.14)          # breast
    add([X(sg * .26, 2.52, 1.30, .14 * j), X(sg * .46, 2.15, 1.48, .235 * j), X(sg * .62, 1.78, 1.58, .13)], k=.16)          # shoulder
    add([X(sg * .50, 2.05, 1.30, .10), X(sg * .60, 1.66, 1.50, .11 * j), X(sg * .68, 1.48, 1.60, .08)], k=.09)               # upper arm behind
    add([X(sg * .12, 1.05, .56, .16), X(sg * .36, .98, .30, .215 * j, .82), X(sg * .52, .90, .12, .13, .85)], k=.13)         # thigh
    add([P(146, .09, q=.08, x=sg * .12), P(162, .15 * j, q=.04, x=sg * .13), P(180, .06, q=.02, x=sg * .10)], k=.13)         # haunch
add([P(112, .16, q=.06), P(128, .22, q=.07), P(144, .10, q=.0)], k=.20)                                                      # a belly that could breathe
# ---- four long legs: shoulder, elbow, wrist, small hoof. The right fore leg takes a little less weight
LEGS = []
for sg, c in ((1, 'L'), (-1, 'R')):
    bend = 1. if sg > 0 else 1.5
    fore = [X(.36, 2.12, 1.52, .31), X(.63, 1.76, 1.62, .235), X(.695, 1.50, 1.64 - .02 * bend, .165, .92), X(.725, 1.27, 1.80, .178, .80), X(.72, .92, 1.975 + .012 * bend, .118, .82), X(.665, .50, 2.09 + .012 * bend, .068, .86), X(.64, .37, 2.12 + .01 * bend, .066, .9), X(.605, .22, 2.145, .052, .9), X(.585, .12, 2.165, .060, .95)]
    hind = [X(.20, .86, .40, .27), X(.45, .98, .24, .215, .85), X(.585, .86, .05, .160, .82), X(.645, .66, -.12, .112, .80), X(.665, .50, -.29, .070, .85), X(.645, .37, -.33, .056, .85), X(.61, .22, -.355, .048, .9), X(.585, .12, -.345, .057, .95)]
    fo = side(jit(fore, .006, 11 + (sg < 0)), sg); hi = side(jit(hind, .006, 21 + (sg < 0)), sg)
    add(fo, k=.14, n=44, bone='f' + c, tag=2, flat=(1, 0, 0)); add(hi, k=.14, n=40, bone='b' + c, tag=2)
    add([X(sg * .705, 1.555, 1.615 - .02 * bend, .085), X(sg * .712, 1.45, 1.575 - .02 * bend, .068)], k=.07, bone='f' + c)     # point of the elbow
    add([X(sg * .66, .43, 2.085, .075, .9), X(sg * .65, .36, 2.10, .070, .9)], k=.045, bone='f' + c)                            # wrist
    add([X(sg * .69, 1.34, 1.74, .10), X(sg * .745, 1.14, 1.875, .082, .7), X(sg * .70, .80, 2.02, .03)], k=.06, bone='f' + c)  # forearm muscle
    add([X(sg * .67, .545, -.325, .052), X(sg * .665, .47, -.34, .060, .8)], k=.05, bone='b' + c)                               # point of the hock
    add([X(sg * .61, .80, -.12, .060), X(sg * .675, .55, -.335, .022)], k=.07, bone='b' + c)                                    # the great sinew
    for Z, z in (('f' + c, 2.165), ('b' + c, -.345)):
        LEGS.append((sg, z))
        add([X(sg * .583, .135, z, .060, 1.), X(sg * .576, .075, z + .012, .074), X(sg * .572, .016, z + .026, .086)], grp=HOOF, k=.015, bone=Z, lift=True)
        add([X(sg * .575, -.085, z - .07, .085), X(sg * .575, -.085, z + .13, .085)], grp=HOOF, kind=-1, k=.008, lift=False)       # flat sole
        add([X(sg * .580, .0, z + .15, .012), X(sg * .580, .10, z + .09, .010)], grp=HOOF, kind=-1, k=.008, lift=False)            # the cleft
# ---- raised skin plates; where their border lies the warm seam glows
def region(pts, bone='chest', k=.04): add(pts, k=k, kind=2, flat=(1, 0, 0), bone=bone)
region([P(58, .03, q=.12), P(76, .14, q=.24), P(98, .22, q=.40), P(120, .20, q=.40), P(140, .04, q=.28)])
both([X(.42, 2.42, 1.34, .10), X(.76, 2.10, 1.52, .21), X(.92, 1.70, 1.62, .15), X(.90, 1.40, 1.70, .02)], s=.02, seed=3, kind=2, k=.04)
both([X(.74, 1.12, 1.82, .04), X(.77, .78, 2.05, .085), X(.62, .16, 2.21, .045)], s=.012, seed=4, kind=2, k=.03, bone='fL')
both([X(.52, 1.10, .42, .05), X(.66, .86, .18, .085), X(.69, .56, -.14, .045), X(.66, .20, -.29, .03)], s=.012, seed=5, kind=2, k=.03, bone='bL')
for a in (196, 214, 232, 250, 267): region([P(a - 8, .05, q=.16), P(a + 6, .09, q=.14)], bone='tail', k=.03)
# ---- the head: the long closed mask (three.py head(), s = 1.45), then the life under it
HO = np.array(P(33, 0, q=.12)[:3], float); HS = 1.45; _p = np.radians(30)
FW, UP, RT = np.array([0, -np.sin(_p), np.cos(_p)]), np.array([0, np.cos(_p), np.sin(_p)]), np.array([1., 0, 0])
def T(x, y, z): return HO + HS * (RT * x + UP * y + FW * z)
HOL = T(0, 0, 0).copy(); HOL[1] = lifty(HOL[1])
def h(x, y, z, r, f=1.): p = T(x, y, z); return [p[0], p[1], p[2], r * HS, f]
def hboth(pts, flat=(1, 0, 0), s=.002, seed=9, **kw): both(pts, s=s, seed=seed, flat=flat, bone='head', **kw)
add([h(0, -.115, -.16, .132), h(0, -.108, .08, .112), h(0, -.115, .38, .066), h(0, -.105, .62, .034), h(0, -.108, .70, .020)], grp=FACE, k=.06, bone='head')                 # skull and muzzle
add([h(0, -.175, -.05, .070), h(0, -.175, .18, .056), h(0, -.152, .45, .038), h(0, -.135, .63, .024)], grp=FACE, k=.035, bone='head')                                       # closed lower jaw
hboth([h(.075, -.155, -.08, .062, .8), h(.085, -.155, .05, .055, .7), h(.045, -.15, .24, .030)], grp=FACE, k=.05)                                                           # jaw muscle
hboth([h(.040, -.085, .46, .022), h(.038, -.088, .60, .025), h(.020, -.09, .68, .012)], grp=FACE, k=.03)                                                                    # nose flesh
hboth([h(.052, -.086, .585, .004), h(.046, -.070, .632, .011), h(.030, -.066, .665, .006)], grp=FACE, kind=-1, k=.008, s=0)                                                 # nostril, a comma
# the eyes: a mound, a dome of glass laid on it (own mesh below), heavy calm lids
EYES = []
for sg, c in ((1, 'L'), (-1, 'R')):
    n = unit(RT * sg * 1. + UP * -.16 + FW * .30); e1 = unit(FW + UP * -.10 - n * np.dot(n, FW + UP * -.10)); e2 = unit(np.cross(n, e1)); e2 = e2 if e2 @ UP > 0 else -e2
    o = T(.128 * sg, -.040, .075); o[1] = lifty(o[1]); a = .098 * HS; EYES.append(dict(o=o, n=n, e1=e1, e2=e2, a=a, bone='eye' + c, sg=sg))
    def E(u, v, w, r, f=1.): p = o + e1 * u * a + e2 * v * a + n * w * a; return [p[0], p[1], p[2], r * a, f]
    add([E(-.45, 0, -.78, .72), E(.35, 0, -.80, .70)], grp=FACE, k=.05, bone='head', lift=False)
    add([E(-1.16, -.02, -.16, .10), E(-.62, .46, .02, .16), E(.02, .62, .05, .185), E(.62, .50, .02, .17), E(1.14, .06, -.14, .11)], grp=FACE, k=.022, bone='head', lift=False, n=28)     # upper lid
    add([E(-1.16, -.02, -.16, .10), E(-.55, -.40, -.03, .115), E(.10, -.50, .0, .12), E(.66, -.34, -.04, .105), E(1.14, .06, -.14, .09)], grp=FACE, k=.02, bone='head', lift=False, n=24)  # lower lid
    add([E(-1.35, .30, -.35, .10), E(-.55, .90, -.20, .15), E(.35, .98, -.22, .14), E(1.25, .46, -.34, .08)], grp=FACE, k=.05, bone='head', lift=False, n=20)                                # fold above
    add([E(-1.30, -.45, -.48, .08), E(-.30, -.86, -.34, .10), E(.80, -.66, -.40, .08), E(1.45, -.16, -.5, .05)], grp=FACE, k=.05, bone='head', lift=False, n=16)                             # fold below
# bone: one plate from brow to nose, crest, cheek blades, brow arches, keel under the jaw
add([h(0, .034, -.26, .110, .55), h(0, .050, -.02, .150, .46), h(0, .012, .26, .098, .50), h(0, -.028, .60, .050, .55), h(0, -.108, .98, .006, .7)], grp=BONE, k=.05, flat=UP, bone='head', n=40, tag=3)
add([h(0, .085, -.24, .030), h(0, .108, .02, .036), h(0, .060, .40, .022), h(0, -.048, .82, .005)], grp=BONE, k=.04, bone='head', tag=3)
hboth([h(.040, .075, .36, .012), h(.108, .052, .19, .026, .7), h(.152, .046, .06, .030, .65), h(.160, .030, -.10, .026, .65), h(.140, .050, -.26, .016, .7)], grp=BONE, k=.035, n=30, flat=UP, tag=3)   # brow arch: calm, high over the eye
hboth([h(.085, -.082, .46, .008, .5), h(.135, -.122, .22, .030, .42), h(.168, -.138, .02, .036, .40), h(.182, -.122, -.22, .036, .40), h(.218, -.062, -.62, .003, .4)], grp=BONE, k=.012, flat=(1, .3, 0), n=30, tag=3)  # cheek blade
add([h(0, -.190, .32, .016, .5), h(0, -.250, .06, .032, .5), h(0, -.39, -.15, .003, .5)], grp=BONE, k=.012, bone='head', tag=3)
# ---- the two great horns, the other half of the circle. Not copies: the left one is longer, the right one once broke at the tip
HORN = []
for sg in (1, -1):
    end = -117 if sg > 0 else -110; wob = 0. if sg > 0 else .012
    pts = [h(sg * .055, .05, -.12, .115), P(16, .150, .9, q=.10, x=sg * .10), P(0, .175, .7, q=.06 + wob, x=sg * .13), P(-22, .180, .55, q=-wob, x=sg * .15), P(-46, .155, .5, q=wob, x=sg * .155), P(-68, .118, .5, x=sg * .15), P(-88, .076, .5, q=-wob, x=sg * .13), P(-106, .036 if sg > 0 else .040, .5, x=sg * .11), P(end, .003 if sg > 0 else .020, .5, x=sg * .10)]
    HORN.append(add(pts, grp=BONE, k=.05, n=70, bone='head', tag=4))
    # worn and chipped: small bites out of the edges, and a few knots where it grew unevenly
    Q = HORN[-1]; r_ = np.random.default_rng(31 + sg)
    for i in r_.choice(np.arange(10, len(Q) - 5), 17, replace=False):
        c, rr = Q[i, :3].copy(), Q[i, 3]; d = unit(Q[i + 1, :3] - Q[i - 1, :3]); o = unit(np.cross(d, RT)) * r_.choice([-1, 1]); p = c + o * rr * 1.04 + RT * r_.uniform(-.4, .4) * rr * Q[i, 4]; sz = rr * r_.uniform(.10, .22)
        add([[*(p - d * sz), sz], [*(p + d * sz * 1.6), sz * .5]], grp=BONE, kind=-1, k=.012, lift=False)
    for i in r_.choice(np.arange(8, len(Q) - 20), 7, replace=False):
        c, rr = Q[i, :3], Q[i, 3]; d = unit(Q[i + 1, :3] - Q[i - 1, :3]); o = unit(np.cross(d, RT)); o = o if o[1] > 0 else -o
        add([[*(c + o * rr * .72 - d * .05), rr * .30], [*(c + o * rr * .90 + d * .04), rr * .20]], grp=BONE, k=.04, bone='head', tag=4, lift=False)
# ---- bone-white blades at shoulder and hip, the breast keel
add([P(74, .03, .3, .25), P(96, .10, .3, .47), P(118, .06, .3, .555), P(135, .003, .3, .62)], grp=BONE, k=.02, tag=5, bone='chest')
for i, a in enumerate((92, 106, 120)):
    for sg in (1, -1):
        j = RN.uniform(.94, 1.05); l = (1.0, 1.04, .96)[i] if sg > 0 else (.95, 1.07, .9)[i]
        add(side([[*P(a, 0, q=-.30, x=.15)[:3], .06, .4], [*P(a + 16 * l, 0, q=-.21, x=.44 + .04 * i)[:3], .112 * j, .28], [*P(a + 42 * l, 0, q=-.075, x=.485 + .07 * i)[:3], .072 * j, .28], [*P(a + 72 * l, 0, q=.025, x=.42 + .10 * i)[:3], .003, .3]], sg), grp=BONE, k=.01, flat=(sg, 0, .2), n=28, tag=6, bone='chest')

# ================================================================ the field
S_, C_ = [], []
for c in CH:
    Q = c['Q']; i0 = len(S_)
    for i in range(len(Q) - 1): S_.append([*Q[i], *Q[i + 1], c['u'][i], c['u'][i + 1]])
    m = (Q[:, :3].min(0) + Q[:, :3].max(0)) / 2; rr = (np.linalg.norm(Q[:, :3] - m, axis=1) + Q[:, 3]).max()
    C_.append([i0, len(S_), c['kind'], c['k'], *m, rr, *c['ax'], c['grp'], c['tag']])
S_, C_ = np.array(S_), np.array(C_)
# folds: centre, reach, axis (the creases lie across it), waves per unit, depth
FOLD = []
def fold(c, reach, ax, fq, amp): c = np.array(c, float); c[1] = lifty(c[1]); FOLD.append([*c, reach, *unit(ax), fq, amp])
for sg in (1, -1):
    fold(P(62, 0, q=-.20, x=sg * .2)[:3], .36, [0, -.6, .8], 62, .0055)                 # throat
    fold([sg * .66, 1.56, 1.52], .24, [sg * .1, 1, .45], 85, .0065)                      # elbow
    fold([sg * .42, 2.0, 1.22], .30, [sg * .2, .5, 1], 55, .0050)                        # armpit
    fold([sg * .50, 1.02, .30], .25, [0, .7, .7], 65, .0045)                             # flank
    fold([sg * .665, .47, -.27], .11, [0, 1, -.3], 150, .003)
    fold([sg * .645, .46, 2.11], .10, [0, 1, .25], 160, .003)
FOLD = np.array(FOLD)

@nb.njit(fastmath=True, inline='always')
def seg(S, i, ax, ay, az, x, y, z):
    px, py, pz, pr, pf = S[i, 0], S[i, 1], S[i, 2], S[i, 3], S[i, 4]; dx, dy, dz = S[i, 5] - px, S[i, 6] - py, S[i, 7] - pz
    t = ((x - px) * dx + (y - py) * dy + (z - pz) * dz) / (dx * dx + dy * dy + dz * dz + 1e-12); t = min(1., max(0., t)); wx, wy, wz = x - px - t * dx, y - py - t * dy, z - pz - t * dz
    r = pr + t * (S[i, 8] - pr); f = pf + t * (S[i, 9] - pf); w2 = wx * wx + wy * wy + wz * wz
    if f < .999:
        wn = wx * ax + wy * ay + wz * az; l = np.sqrt(max(w2 - wn * wn, 0.) + wn * wn / (f * f)) + 1e-9
        return (l - r) * (np.sqrt(w2) / l if l > r else f), t
    return np.sqrt(w2) - r, t
@nb.njit(fastmath=True)
def smin(a, b, k): h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25
@nb.njit(fastmath=True)
def dist(x, y, z, S, C, F, grp, L, m):
    """grp < 0: everything that is solid (for shade). L, m: the segments worth asking, in chain order (L[:m])"""
    D = np.empty(5); D[:] = 9.; dr = 9.; q = 0
    while q < m:
        c = L[q, 1]; best = 9.
        i = q
        while i < m and L[i, 1] == c:
            d, t = seg(S, L[i, 0], C[c, 8], C[c, 9], C[c, 10], x, y, z); best = min(best, d); i += 1
        q = i
        kind = C[c, 2]; g = int(C[c, 11]); k = C[c, 3]
        if kind == 1: D[g] = smin(D[g], best, k)
        elif kind == 2: dr = smin(dr, best, k)
        else: h_ = max(k - abs(D[g] + best), 0.) / k; D[g] = max(D[g], -best) + h_ * h_ * k * .25
    if grp < 0 or grp == 0:
        d = D[0]
        if d < .2:
            a = d - .022; kk = .016; h_ = max(kk - abs(a - dr), 0.) / kk; d = min(d, max(a, dr) + h_ * h_ * kk * .25)
            if d < .08:
                for j in range(F.shape[0]):
                    ex, ey, ez = x - F[j, 0], y - F[j, 1], z - F[j, 2]; r2 = (ex * ex + ey * ey + ez * ez) / (F[j, 3] * F[j, 3])
                    if r2 < 1.:
                        s = ex * F[j, 4] + ey * F[j, 5] + ez * F[j, 6]; s += .012 * np.sin(ex * 31 + ez * 23) + .009 * np.sin(ey * 43 + ex * 17)
                        w = np.sin(s * F[j, 7] + F[j, 0] * 9); d += F[j, 8] * (1 - r2) ** 2 * (w * w * w * 1.4)
        D[0] = d
    if grp < 0: return min(min(D[0], D[1]), min(D[2], D[3])), dr
    return D[grp], dr
@nb.njit(fastmath=True)
def near(x, y, z, rho, S, C, grp, L):
    m = 0
    for c in range(C.shape[0]):
        if grp >= 0 and C[c, 11] != grp: continue
        reach = C[c, 3] + rho + .05
        if np.sqrt((x - C[c, 4]) ** 2 + (y - C[c, 5]) ** 2 + (z - C[c, 6]) ** 2) - C[c, 7] > reach: continue
        for i in range(int(C[c, 0]), int(C[c, 1])):
            px, py, pz = S[i, 0], S[i, 1], S[i, 2]; dx, dy, dz = S[i, 5] - px, S[i, 6] - py, S[i, 7] - pz
            t = ((x - px) * dx + (y - py) * dy + (z - pz) * dz) / (dx * dx + dy * dy + dz * dz + 1e-12); t = min(1., max(0., t))
            if np.sqrt((x - px - t * dx) ** 2 + (y - py - t * dy) ** 2 + (z - pz - t * dz) ** 2) - max(S[i, 3], S[i, 8]) < reach: L[m, 0] = i; L[m, 1] = c; m += 1
    return m
@nb.njit(fastmath=True, parallel=True)
def grid(lo, n, s, S, C, F, grp):
    G = np.full((n[0], n[1], n[2]), .5, np.float32); B = 8; rho = B * s * .5 * 1.7321
    for bi in nb.prange((n[0] + B - 1) // B):
        L = np.empty((S.shape[0], 2), np.int64)
        for bj in range((n[1] + B - 1) // B):
            for bk in range((n[2] + B - 1) // B):
                m = near(lo[0] + (bi * B + 3.5) * s, lo[1] + (bj * B + 3.5) * s, lo[2] + (bk * B + 3.5) * s, rho, S, C, grp, L)
                if m == 0: continue
                for i in range(bi * B, min(n[0], bi * B + B)):
                    for j in range(bj * B, min(n[1], bj * B + B)):
                        for k in range(bk * B, min(n[2], bk * B + B)):
                            d, dr = dist(lo[0] + i * s, lo[1] + j * s, lo[2] + k * s, S, C, F, grp, L, m); G[i, j, k] = min(d, .5)
    return G
@nb.njit(fastmath=True, parallel=True)
def at(Pn, S, C, F, grp):
    o = np.empty(Pn.shape[0], np.float32); r = np.empty(Pn.shape[0], np.float32)
    for p in nb.prange(Pn.shape[0]):
        L = np.empty((S.shape[0], 2), np.int64); m = near(Pn[p, 0], Pn[p, 1], Pn[p, 2], .02, S, C, grp, L); d, dr = dist(Pn[p, 0], Pn[p, 1], Pn[p, 2], S, C, F, grp, L, m); o[p] = min(d, .5); r[p] = dr
    return o, r
@nb.njit(fastmath=True, parallel=True)
def shade_info(Pn, N, S, C, F, grp):
    """open: how much of the sky a point sees. curv: > 0 on edges and ridges, < 0 in creases"""
    ao = np.empty(Pn.shape[0], np.float32); cv = np.empty(Pn.shape[0], np.float32)
    for p in nb.prange(Pn.shape[0]):
        L = np.empty((S.shape[0], 2), np.int64); x, y, z = Pn[p, 0], Pn[p, 1], Pn[p, 2]; nx, ny, nz = N[p, 0], N[p, 1], N[p, 2]
        m = near(x, y, z, .24, S, C, -1, L); o = 0.; w = 0.
        for h_, k in ((.015, 1.), (.035, .9), (.075, .8), (.14, .7), (.24, .5)):
            d, dr = dist(x + nx * h_, y + ny * h_, z + nz * h_, S, C, F, -1, L, m); o += k * min(1., max(0., d / h_)); w += k
        ao[p] = o / w
        c = 0.; e = .014
        for a in range(6):
            d, dr = dist(x + (e if a == 0 else -e if a == 1 else 0.), y + (e if a == 2 else -e if a == 3 else 0.), z + (e if a == 4 else -e if a == 5 else 0.), S, C, F, grp, L, m); c += d
        d, dr = dist(x, y, z, S, C, F, grp, L, m); cv[p] = (c / 6 - d) / (e * e) * .03
    return ao, cv
@nb.njit(fastmath=True)
def h3(i, j, k): n = ((i * 374761393 + j * 668265263 + k * 2147483647) & 0xffffffff); n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffff) / 65535.
@nb.njit(fastmath=True)
def vn(x, y, z):
    i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); u, v, w = x - i, y - j, z - k; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); w = w * w * (3 - 2 * w)
    a = (h3(i, j, k) * (1 - u) + h3(i + 1, j, k) * u) * (1 - v) + (h3(i, j + 1, k) * (1 - u) + h3(i + 1, j + 1, k) * u) * v; b = (h3(i, j, k + 1) * (1 - u) + h3(i + 1, j, k + 1) * u) * (1 - v) + (h3(i, j + 1, k + 1) * (1 - u) + h3(i + 1, j + 1, k + 1) * u) * v
    return a * (1 - w) + b * w
@nb.njit(fastmath=True, parallel=True)
def flowinfo(Pn, S, C, grp):
    """Along which limb a point lies: fur noise drawn out along it, arc length, thickness, and which kind of part is nearest"""
    o = np.zeros((Pn.shape[0], 5), np.float32)
    for p in nb.prange(Pn.shape[0]):
        L = np.empty((S.shape[0], 2), np.int64); x, y, z = Pn[p, 0], Pn[p, 1], Pn[p, 2]; m = near(x, y, z, .06, S, C, grp, L); q = 0; W = 0.; fa = 0.; fb = 0.; bd = 9.; bu = 0.; br = .1; bt = 0.
        while q < m:
            c = L[q, 1]; best = 9.; bi = -1; tt = 0.; i = q
            while i < m and L[i, 1] == c:
                d, t = seg(S, L[i, 0], C[c, 8], C[c, 9], C[c, 10], x, y, z)
                if d < best: best = d; bi = L[i, 0]; tt = t
                i += 1
            q = i
            if C[c, 2] != 1 or best > .12: continue
            px, py, pz = S[bi, 0], S[bi, 1], S[bi, 2]; dx, dy, dz = S[bi, 5] - px, S[bi, 6] - py, S[bi, 7] - pz; ln = np.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9; dx /= ln; dy /= ln; dz /= ln
            u = S[bi, 10] + tt * (S[bi, 11] - S[bi, 10]); r = S[bi, 3] + tt * (S[bi, 8] - S[bi, 3])
            wx, wy, wz = x - px - tt * dx * ln, y - py - tt * dy * ln, z - pz - tt * dz * ln
            ex, ey, ez = 1 - dx * dx, -dx * dy, -dx * dz; el = np.sqrt(ex * ex + ey * ey + ez * ez) + 1e-9; ex /= el; ey /= el; ez /= el; gx, gy, gz = dy * ez - dz * ey, dz * ex - dx * ez, dx * ey - dy * ex
            a = wx * ex + wy * ey + wz * ez; b = wx * gx + wy * gy + wz * gz; wl = np.sqrt(a * a + b * b) + 1e-9; rr = max(r, .05); a = a / wl * rr; b = b / wl * rr
            w = np.exp(-max(best, -.02) / .025); W += w
            fa += w * vn(a * 55 + c * 7.3, b * 55, u * 9); fb += w * vn(a * 120 + c * 3.1, b * 120, u * 22)
            if best < bd: bd = best; bu = u; br = r; bt = C[c, 12]
        if W > 0: o[p, 0] = fa / W; o[p, 1] = fb / W
        else: o[p, 0] = .5; o[p, 1] = .5
        o[p, 2] = bu; o[p, 3] = br; o[p, 4] = bt
    return o
say('chains', len(CH), 'segments', len(S_))

def mesh(grp, res, tris, lo=None, hi=None):
    cs = [c for c in CH if c['grp'] == grp and c['kind'] == 1]; Q = np.vstack([c['Q'] for c in cs]); lo_ = (Q[:, :3] - Q[:, 3:4]).min(0) - .08; hi_ = (Q[:, :3] + Q[:, 3:4]).max(0) + .08
    n = np.ceil((hi_ - lo_) / res).astype(np.int64) + 1; G = grid(lo_, n, res, S_, C_, FOLD, grp)
    from skimage.measure import marching_cubes
    v, f, _, _ = marching_cubes(G, 0.); del G; v = v * res + lo_; f = f[:, ::-1]
    v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=3); v = v.astype(float); f = np.asarray(f)
    vol = np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum()
    if vol < 0: f = f[:, ::-1]
    n_ = grad(v, grp); say('mesh', grp, len(f)); return v, f, n_
def grad(v, grp, e=.0025):
    g = np.stack([at(v + np.eye(3)[i] * e, S_, C_, FOLD, grp)[0] - at(v - np.eye(3)[i] * e, S_, C_, FOLD, grp)[0] for i in range(3)], 1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-12)

# ================================================================ bones (sheet stage: rest pose only)
BONES = [('root', None, np.zeros(3)), ('halo', 'root', np.array([0, lifty(CY), 0])), ('head', 'root', HOL)] + [(e['bone'], 'head', e['o']) for e in EYES]
BI = {b[0]: i for i, b in enumerate(BONES)}
def weights(n, b): w = np.zeros((n, len(BONES)), np.float32); w[:, BI[b]] = 1; return w

# ================================================================ paint
hx = hexc
def lerp3(a, b, t): return a + (b - a) * np.asarray(t)[:, None]
def paint_hide(Pn, N, fi, ao, cv, dr, face):
    n1, n2, n3 = noise3(Pn, 2.6, 4) - .5, noise3(Pn + 3, 9., 3) - .5, noise3(Pn + 9, 70., 2) - .5
    f1, f2 = fi[:, 0] - .5, fi[:, 1] - .5; up = N[:, 1]
    night, violet, plum, dusk = hx('#242452'), hx('#3d2f66'), hx('#6c385e'), hx('#151433')
    c = lerp3(np.tile(violet, (len(Pn), 1)), night, smooth(-.15, .75, up + n1 * 1.1))
    c = lerp3(c, plum, smooth(.05, -.8, up + n1 * .9) * .85)                                       # warm plum where the skin is thin, under throat and belly
    c = lerp3(c, plum, smooth(.11, .055, fi[:, 3]) * (fi[:, 4] == 2) * .35)
    c = lerp3(c, dusk, smooth(.75, .05, Pn[:, 1]) * .75)                                           # darker stockings down to the hooves
    c = c * (1 + .34 * f1 + .22 * f2 + .22 * n2 + .30 * n3)[:, None]                                # velvet: fine hairs along the limb
    c = lerp3(c, hx('#8a78b4'), smooth(.55, .85, fi[:, 0] + .4 * f2) * smooth(.1, .9, up) * .20)    # silvery tips catch the sky
    c = lerp3(c, hx('#120e2a'), smooth(.10, .9, -cv) * .55)                                        # folds
    c = lerp3(c, hx('#6b568e'), smooth(.25, 1.2, cv) * .22)
    speck = smooth(.80, .90, noise3(Pn, 42., 2)) * smooth(.45, .75, noise3(Pn + 2, 3.5, 2)) * smooth(-.2, .6, up) * (0 if face else 1)   # a little night sky in the fur
    c = lerp3(c, hx('#aebcff'), speck * .55)
    hm = .0035 * f1 + .0022 * f2 + .0016 * n3 + .0018 * n2
    ro = np.full(len(Pn), .66) - .12 * f1
    # warm seams: where the raised plates end
    em = np.zeros((len(Pn), 3))
    br = .65 + .7 * noise3(Pn + 5, 3.3, 2)
    if not face:
        line = np.exp(-((dr - .004) / .010) ** 2) * br; halo = np.exp(-np.abs(dr) / .050) * br
        inner = smooth(.0, -.03, dr)
        c = lerp3(c, c * 1.22 + hx('#1a1430'), inner * .5)
        c = lerp3(c, hx('#c0603c'), np.clip(halo * .42, 0, 1)); c = lerp3(c, hx('#ffc27a'), np.clip(line, 0, 1))
        em = hx('#ff8a3a') * np.clip(line * .95 + halo * .07, 0, 1)[:, None]
        _, _, ce = cracks_(Pn, .17, 5); vein = smooth(.055, .008, ce) * smooth(.60, .74, noise3(Pn + 8, 1.9, 2)) * smooth(.1, -.6, up) * (dr > .03)   # fine warm veins under the thin skin
        c = lerp3(c, hx('#d0704a'), vein * .55); em = em + hx('#ff6a30') * (vein * .28)[:, None]
    else:
        q = Pn - HOL; x = np.abs(q[:, 0]) / HS; y = q @ UP / HS; z = q @ FW / HS
        # quiet closed mouth: one long line, no lips
        my = np.interp(z, [-.05, .10, .30, .50, .64, .70], [-.168, -.150, -.140, -.132, -.124, -.122])
        mo = np.exp(-((y - my) / .0050) ** 2) * smooth(-.04, .06, z) * smooth(.71, .66, z)
        c = lerp3(c, hx('#09060f'), mo * .9); c = lerp3(c, hx('#9a6684'), np.exp(-((y - my + .012) / .006) ** 2) * smooth(-.04, .1, z) * smooth(.70, .62, z) * .45); hm = hm - .006 * mo
        c = lerp3(c, hx('#53304f'), smooth(.40, .66, z) * .55)                                      # velvet nose, warm
        for e in EYES:
            d = Pn - e['o']; u = d @ e['e1'] / e['a']; v = d @ e['e2'] / e['a']; w = d @ e['n'] / e['a']
            rr = np.hypot(u / 1.12, (v - .05) / .64); near_ = smooth(-.9, -.3, w)
            c = lerp3(c, hx('#0b0716'), smooth(1.45, 1.0, rr) * near_ * .85)                        # dark skin round the eye
            ln = np.exp(-((rr - 1.55) / .14) ** 2) * near_ * smooth(.0, -.5, v)
            c = lerp3(c, hx('#ffb066'), ln * .55); em = em + hx('#ff8a3a') * (ln * .30)[:, None]    # a warm seam runs under each eye
            tl = np.exp(-((v + .02 + .10 * (-u - 1.1)) / .09) ** 2) * smooth(-.9, -1.3, u) * smooth(-3.1, -2.2, u) * near_
            c = lerp3(c, hx('#e58a50'), tl * .8); em = em + hx('#ff8a3a') * (tl * .5)[:, None]
    return c, hm, ro, em

def cracks_(Pn, cell, seed, warp=.45):
    w = np.stack([noise3(Pn + o + seed, 2.2 / cell, 2) for o in (0., 5.1, 11.7)], 1) - .5; Q = Pn / cell + w * warp * 2; return _vor(Q.astype(np.float64), seed)
@nb.njit(fastmath=True, parallel=True)
def _vor(Q, seed):
    n = Q.shape[0]; idn = np.empty(n, np.float32); e = np.empty(n, np.float32); d1_ = np.empty(n, np.float32)
    for p in nb.prange(n):
        bx, by, bz = int(np.floor(Q[p, 0])), int(np.floor(Q[p, 1])), int(np.floor(Q[p, 2])); d1 = 9.; d2 = 9.; i1 = 0.
        for i in range(-1, 2):
            for j in range(-1, 2):
                for l in range(-1, 2):
                    a, b, c = bx + i, by + j, bz + l; rx, ry, rz = h3(a + seed, b, c), h3(a, b + seed + 17, c), h3(a, b, c + seed + 31)
                    d = np.sqrt((a + rx - Q[p, 0]) ** 2 + (b + ry - Q[p, 1]) ** 2 + (c + rz - Q[p, 2]) ** 2)
                    if d < d1: d2 = d1; d1 = d; i1 = rx
                    elif d < d2: d2 = d
        d1_[p] = d1; idn[p] = i1; e[p] = d2 - d1
    return d1_, idn, e

def paint_bone(Pn, N, fi, ao, cv, dr):
    n1, n2, n3 = noise3(Pn, 3.1, 4) - .5, noise3(Pn + 4, 13., 3) - .5, noise3(Pn + 1, 90., 2) - .5
    u, r, tag = fi[:, 2], fi[:, 3], fi[:, 4]; up = N[:, 1]
    c = lerp3(np.tile(hx('#d6cbb2'), (len(Pn), 1)), hx('#bda888'), np.clip(n1 * 2.2 + .35, 0, 1))
    c = lerp3(c, hx('#e9e1cd'), smooth(.0, .35, n2) * .5)
    # growth lines: uneven, some deep, running round the bone; along the blades they follow the length
    v = u * 17 + n1 * 2.4 + n2 * .7; f = v - np.floor(v); amp = h3v(np.floor(v))
    g = smooth(.20, .0, f) * (.25 + .75 * amp) + smooth(.06, .0, np.abs((v * 3.7 % 1) - .5)) * .28
    horn = (tag == 4) * 1. + (tag == 3) * .45 + (tag >= 5) * .35
    c = lerp3(c, hx('#8d775c'), np.clip(g * horn, 0, 1) * .62)
    gr = noise3(Pn * V(9, 1.6, 1.6), 9., 3) - .5
    c = c * (1 + .14 * gr + .16 * n3)[:, None]
    # darker and warmer at the roots, paler at the tips
    root = np.where(tag == 4, smooth(1.15, .05, u), np.where(tag >= 5, smooth(.55, .0, u), 0.))
    c = lerp3(c, hx('#7d5a4a'), root * np.clip(.75 + n1 * 1.5, 0, 1))
    c = lerp3(c, hx('#4a3342'), np.where(tag == 4, smooth(.45, .0, u), 0.) * .55)
    _, _, ce = cracks_(Pn * V(2.6, 1., 1.), .23, 3, .5); cr = smooth(.035, .004, ce) * smooth(.52, .72, noise3(Pn + 6, 2.3, 2))
    c = lerp3(c, hx('#55403a'), cr * .75)
    pit = smooth(.74, .86, noise3(Pn + 11, 38., 2)) * smooth(.42, .7, noise3(Pn + 12, 4., 2))
    c = lerp3(c, hx('#7f6b56'), pit * .7)
    edge = smooth(.22, .9, cv); c = lerp3(c, hx('#fbf6e6'), edge * .75)                              # worn edges
    c = lerp3(c, hx('#5e4a44'), smooth(.12, .9, -cv) * .65); c = lerp3(c, hx('#6c5650'), smooth(.95, .45, ao) * .7)
    # a little moss on what faces the sky, pale mineral crust here and there
    mn = noise3(Pn + 21, 5.5, 4); moss = smooth(.56, .68, mn + .10 * up) * smooth(.15, .75, up) * ((tag == 4) | (tag == 6) | (tag == 3) * (Pn[:, 1] > HOL[1] + .15))
    moss = moss * smooth(.35, .6, noise3(Pn + 25, 34., 2))
    c = lerp3(c, lerp3(np.tile(hx('#58693a'), (len(Pn), 1)), hx('#8e9a58'), smooth(.3, .7, noise3(Pn, 60., 2))), moss)
    mi = smooth(.62, .70, noise3(Pn + 31, 7.5, 3)) * smooth(.45, .65, noise3(Pn + 32, 26., 2)) * (tag == 4)
    c = lerp3(c, hx('#a9bcc4'), mi * .7)
    hm = -.0042 * g * horn - .004 * cr - .0035 * pit + .0022 * gr + .0012 * n3 + .004 * n2 + .0045 * moss + .003 * mi
    ro = np.clip(.46 + .3 * moss + .2 * mi - .12 * edge + .1 * n2, .25, .9)
    em = np.zeros((len(Pn), 3))
    return c, hm, ro, em
def h3v(a): a = a.astype(np.int64); return np.abs(np.sin(a * 12.9898) * 43758.5453) % 1

def paint_hoof(Pn, N, fi, ao, cv, dr):
    n1, n3 = noise3(Pn, 14., 3) - .5, noise3(Pn, 80., 2) - .5; ring = .5 + .5 * np.sin(Pn[:, 1] * 230 + n1 * 9)
    c = lerp3(np.tile(hx('#1c1420'), (len(Pn), 1)), hx('#46323c'), np.clip(n1 * 1.8 + .4, 0, 1)); c = c * (1 + .14 * ring + .3 * n3)[:, None]; c = lerp3(c, hx('#8a7266'), smooth(.3, 1., cv) * .5)
    top = smooth(.105, .14, Pn[:, 1]); c = lerp3(c, hx('#171232'), top)
    return c, -.0015 * ring * (1 - top), np.full(len(Pn), .34) + .3 * top, np.zeros((len(Pn), 3))

def bake(name, v, f, n, grp, paint, tex, bone=None, wfun=None):
    mi, f2, uv = unwrap(v, f, n, tex); v, n = v[mi], n[mi]; say(name, 'unwrapped', len(v))
    O, MK = raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), tex); m = MK.astype(bool); Pn = O[m][:, :3].astype(float); N = O[m][:, 3:6].astype(float); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    Pn = Pn.copy(); d, dr = at(Pn, S_, C_, FOLD, grp)
    ao, cv = shade_info(Pn, N, S_, C_, FOLD, grp); fi = flowinfo(Pn, S_, C_, grp); say(name, 'measured', len(Pn))
    c, hm, ro, em = paint(Pn, N, fi, ao, cv, dr.astype(float))
    c = c * lerp3(np.tile(V(.46, .42, .60), (len(Pn), 1)), V(1, 1, 1), smooth(.05, .95, ao)) if grp != BONE else c * lerp3(np.tile(V(.55, .46, .50), (len(Pn), 1)), V(1, 1, 1), smooth(.05, .9, ao))
    H_ = np.zeros((tex, tex)); H_[m] = hm
    def img(a, lin=False): q = np.zeros((tex, tex, 3)); q[m] = a; q = bleed(q, MK); return Image.fromarray(((q if lin else srgb(q)).clip(0, 1) * 255 + .5).astype(np.uint8))
    nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8))
    w = wfun(v) if wfun else weights(len(v), bone)
    say(name, 'painted')
    return dict(name=name, v=v, n=n, uv=uv, f=f2, w=w, color=img(c), orm=img(np.stack([ao, ro.clip(.05, 1), np.zeros(len(Pn))], 1), True), normal=nm, emit=img(em))

parts = []
k = .42 if DRAFT else 1.
res = dict(body=.019, face=.0085, bone=.0125, hoof=.008) if DRAFT else dict(body=.0125, face=.0056, bone=.0082, hoof=.0055)
v, f, n = mesh(BODY, res['body'], int(72000 * (.6 if DRAFT else 1))); parts.append(bake('hide', v, f, n, BODY, lambda *a: paint_hide(*a, face=False), TEX, 'root'))
v, f, n = mesh(FACE, res['face'], int(17000 * (.6 if DRAFT else 1))); parts.append(bake('face', v, f, n, FACE, lambda *a: paint_hide(*a, face=True), TEX // 2, 'head'))
v, f, n = mesh(BONE, res['bone'], int(52000 * (.6 if DRAFT else 1))); parts.append(bake('bone', v, f, n, BONE, paint_bone, TEX, 'head'))
v, f, n = mesh(HOOF, res['hoof'], 3200); parts.append(bake('hoof', v, f, n, HOOF, paint_hoof, 512, 'root'))

# ================================================================ the eyes: a low glass dome under the lids
def eyes():
    nu, nv = 33, 25; V_, N_, U_, F_, W_, off = [], [], [], [], [], 0
    for e in EYES:
        uu = np.linspace(-1, 1, nu); tt = np.linspace(0, 1, nv); U, Tt = np.meshgrid(uu, tt); top = .66 * np.clip(1 - U ** 2, 0, 1) ** .72 + .05 * (U + 1) * .5; bot = -.47 * np.clip(1 - U ** 2, 0, 1) ** .85 + .05 * (U + 1) * .5; Vv = bot + (top - bot) * Tt
        W = .36 * np.sqrt(np.clip(1 - (U / 1.04) ** 2 - (Vv / .86) ** 2, 0, 1)) - .05
        p = e['o'] + e['a'] * (U[..., None] * e['e1'] + Vv[..., None] * e['e2'] + W[..., None] * e['n'])
        du = np.gradient(p, axis=1); dv = np.gradient(p, axis=0); nn = np.cross(du.reshape(-1, 3), dv.reshape(-1, 3)); nn = nn + e['n'] * 1e-7; nn /= np.linalg.norm(nn, axis=1, keepdims=True); flip = (nn @ e['n']).mean() < 0; nn = -nn if flip else nn
        nn = unit3(nn * .7 + e['n'] * .3)
        g = np.array([t for j in range(nv - 1) for i in range(nu - 1) for t in ([j * nu + i, j * nu + i + 1, (j + 1) * nu + i], [j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i])])
        pp = p.reshape(-1, 3); c = np.cross(pp[g][:, 1] - pp[g][:, 0], pp[g][:, 2] - pp[g][:, 0]); g = g if (c @ e['n']).sum() > 0 else g[:, ::-1]
        # picture coordinates: u to the front, v up; both eyes share one painting, seen so that the catch light sits towards the sky
        sgn = 1 if np.cross(e['e1'], e['e2']) @ e['n'] > 0 else -1
        V_.append(pp); N_.append(nn); U_.append(np.c_[.5 + U.ravel() * sgn / 2.2, .5 - Vv.ravel() / 2.2]); F_.append(g + off); W_.append(weights(len(pp), e['bone'])); off += len(pp)
    s = 512; y, x = np.mgrid[0:s, 0:s] / (s - 1); x = (x - .5) * 2.2; y = (.5 - y) * 2.2
    ang = np.arctan2(y - .05, x); rr = np.hypot(x, y - .05); ir = .66; r = rr / ir
    fib = noise3(np.stack([np.cos(ang) * 9, np.sin(ang) * 9, r * 1.6], -1).reshape(-1, 3), 2.1, 4).reshape(s, s)
    sclera = mix(hx('#06121c'), hx('#1b4a55'), smooth(1.5, .7, rr))
    I = mix(hx('#ffcf5a'), hx('#e06a1c'), smooth(.25, .72, r)); I = mix(I, hx('#4a1c22'), smooth(.74, .97, r)); I = I * (.62 + .76 * fib)[..., None]
    I = mix(I, hx('#4fd6c0'), np.exp(-((r - .86) / .07) ** 2) * .55)                                   # a sea-green thread inside the rim
    I = mix(I, hx('#fff0a8'), smooth(-.05, -.55, (y - .05) / ir) * smooth(.9, .55, r) * .55)
    I = mix(I, hx('#12060c'), smooth(.93, 1.0, r))
    c = mix(sclera, I, smooth(1.02, .98, r))
    pup = (np.abs(x) / .135) ** 2 + (np.abs(y - .05) / .47) ** 2                                        # tall oval pupil
    pm = smooth(1.12, .9, pup); c = mix(c, hx('#05030a'), pm); c = mix(c, hx('#7a2a12'), np.exp(-((pup - 1.3) / .3) ** 2) * .5)
    em = c * (smooth(1.02, .94, r) * (1 - pm) * .62)[..., None] + sclera * (smooth(.98, 1.04, r) * .12)[..., None]
    shade_ = smooth(.05, .62, y + .10 * x * x); c = c * (1 - .55 * shade_)[..., None]; em = em * (1 - .55 * shade_)[..., None]    # the upper lid's shadow
    for X_, Y_, rx_, ry_, k_ in ((-.22, .30, .125, .105, 1.), (.20, -.16, .055, .045, .85), (-.02, .34, .040, .030, .7)):
        q = smooth(1.18, .82, np.hypot((x - X_) / rx_, (y - Y_) / ry_)) * k_; c = mix(c, V(1, 1, 1), q); em = mix(em, V(.95, .97, 1.), q)
    f_ = lambda a: Image.fromarray((srgb(a) * 255 + .5).astype(np.uint8))
    return dict(name='eye', v=np.vstack(V_), n=np.vstack(N_), uv=np.vstack(U_), f=np.vstack(F_), w=np.vstack(W_), color=f_(c), emit=f_(em), rough=.07)
def unit3(a): return a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-9)
parts.append(eyes())

# ================================================================ the 168 rings, one dense coil in the circle
CLS = ['fire', 'earth', 'light', 'electric', 'poison', 'leaf', 'water', 'ice', 'sky', 'dark', 'magic', 'fairy']
HEX = dict(fire='#ff4416', earth='#b8692a', light='#ffa51e', electric='#ffe21c', poison='#a6e410', leaf='#2fc232', water='#1668f0', ice='#62dcff', sky='#7aa8ff', dark='#4530c8', magic='#9a3cff', fairy='#ff58b0')
RING_R = 1.22
def cls_at(a): return int(((75 - a) % 360 + 15) // 30) % 12          # fire sits at the throat (angle from the top, towards the front), then round in rainbow order
def rings():
    V_, N_, U_, F_, off = [], [], [], [], 0; ni, mi_ = (14, 6) if not DRAFT else (10, 5); cen = np.array([0, lifty(CY), 0]); r_ = np.random.default_rng(5)
    for j in range(168):
        a = 2 * np.pi * (j + .5) / 168; rad = np.array([0, np.cos(a), np.sin(a)]); tg = np.array([0, -np.sin(a), np.cos(a)]); tl = .42 * np.sin(j * 2.4) * .5 + .30; ax = tg * np.cos(tl) + RT * np.sin(tl); e1 = rad; e2 = unit(np.cross(ax, rad))
        Rr = .070 * r_.uniform(.90, 1.10); rr = .0125; c0 = cen + rad * (RING_R + r_.uniform(-.008, .008))
        t = np.arange(ni) / ni * 2 * np.pi; s = np.arange(mi_) / mi_ * 2 * np.pi; ringdir = e1[None] * np.cos(t)[:, None] + e2[None] * np.sin(t)[:, None]
        nn = ringdir[:, None] * np.cos(s)[None, :, None] + ax[None, None] * np.sin(s)[None, :, None]; p = c0 + ringdir[:, None] * Rr + nn * rr
        g = np.array([q for i in range(ni) for k_ in range(mi_) for o, u, m, w in [(i * mi_ + k_, i * mi_ + (k_ + 1) % mi_, ((i + 1) % ni) * mi_ + k_, ((i + 1) % ni) * mi_ + (k_ + 1) % mi_)] for q in ([o, m, u], [u, m, w])])
        pp = p.reshape(-1, 3); n_ = nn.reshape(-1, 3); c = np.cross(pp[g][:, 1] - pp[g][:, 0], pp[g][:, 2] - pp[g][:, 0]); g = g if (c * n_[g[:, 0]]).sum() > 0 else g[:, ::-1]
        k = cls_at(360 * (j + .5) / 168); br = ((j * 7919) % 13) / 13
        V_.append(pp); N_.append(n_); U_.append(np.tile([(k + .5) / 12, .1 + .8 * br], (len(pp), 1))); F_.append(g + off); off += len(pp)
    col = np.zeros((64, 384, 3))
    for k, c in enumerate(CLS): col[:, k * 32:(k + 1) * 32] = hx(HEX[c])[None, None] * np.linspace(.75, 1.25, 64)[:, None, None]
    f_ = lambda a: Image.fromarray((srgb(a) * 255 + .5).astype(np.uint8))
    v = np.vstack(V_); return dict(name='halo', v=v, n=np.vstack(N_), uv=np.vstack(U_), f=np.vstack(F_), w=weights(len(v), 'halo'), color=f_(col * .8), emit=f_(col * .60), rough=.3)
parts.append(rings())

# ================================================================ write it, in metres
def dump():   # raw parts for the fast picture maker of the work folder (units)
    d = {}
    for i, p in enumerate(parts): d.update({f'{i}_{q}': np.asarray(p[q]) for q in ('v', 'n', 'uv', 'f')}); d.update({f'{i}_{q}': np.asarray(p[q].convert('RGB')) for q in ('color', 'emit', 'normal', 'orm') if q in p}); d[f'{i}_name'] = p['name']
    d['head'] = HOL; d['eyes'] = [e['o'] for e in EYES]; d['eyen'] = [e['n'] for e in EYES]; np.savez(out + '.npz', **d)
if os.environ.get('DUMP'): dump(); say('dumped', sum(len(p['f']) for p in parts), 'tris', {p['name']: len(p['f']) for p in parts}); sys.exit(0)
for p in parts: p['v'] = p['v'] * 10
write_glb(out, [(a, b, c * 10) for a, b, c in BONES], parts, quality=92)
import json
json.dump(dict(head=[float(q) * 10 for q in HOL], eyes=[[float(q) * 10 for q in e['o']] for e in EYES], eyen=[[float(q) for q in e['n']] for e in EYES], cy=float(lifty(CY)) * 10), open(out + '.json', 'w'))
say('saved', out, os.path.getsize(out) // 1024, 'KB', sum(len(p['f']) for p in parts), 'tris', {p['name']: len(p['f']) for p in parts})
