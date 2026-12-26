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
from scipy.ndimage import gaussian_filter1d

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
    add([X(sg * .22, 2.50, 1.30, .14 * j), X(sg * .36, 2.15, 1.48, .215 * j), X(sg * .56, 1.78, 1.58, .13)], k=.16)          # shoulder
    add([X(sg * .50, 2.05, 1.30, .10), X(sg * .60, 1.66, 1.50, .11 * j), X(sg * .68, 1.48, 1.60, .08)], k=.09)               # upper arm behind
    add([X(sg * .12, 1.05, .56, .16), X(sg * .36, .98, .30, .215 * j, .82), X(sg * .52, .90, .12, .13, .85)], k=.13)         # thigh
    add([P(146, .09, q=.08, x=sg * .12), P(162, .15 * j, q=.04, x=sg * .13), P(180, .06, q=.02, x=sg * .10)], k=.13)         # haunch
add([P(112, .16, q=.06), P(128, .22, q=.07), P(144, .10, q=.0)], k=.20)                                                      # a belly that could breathe
# ---- four long legs: shoulder, elbow, wrist, small hoof. The right fore leg takes a little less weight
LEGS = []
for sg, c in ((1, 'L'), (-1, 'R')):
    bend = 1. if sg > 0 else 1.5
    fore = [X(.36, 2.12, 1.52, .31), X(.63, 1.76, 1.62, .230), X(.695, 1.50, 1.64 - .02 * bend, .165, .92), X(.722, 1.27, 1.80, .150, .80), X(.72, .92, 1.975 + .012 * bend, .094, .82), X(.665, .50, 2.09 + .012 * bend, .050, .9), X(.64, .37, 2.12 + .01 * bend, .043, .95), X(.605, .25, 2.145, .030), X(.590, .17, 2.160, .031)]
    hind = [X(.20, .86, .40, .26), X(.45, .99, .23, .195, .85), X(.585, .89, .03, .140, .82), X(.648, .72, -.16, .095, .82), X(.668, .58, -.36, .060, .9), X(.650, .42, -.41, .042, .95), X(.612, .26, -.435, .030), X(.590, .17, -.420, .031)]
    fo = side(jit(fore, .004, 11 + (sg < 0)), sg); hi = side(jit(hind, .004, 21 + (sg < 0)), sg)
    add(fo, k=.14, n=48, bone='f' + c, tag=2, flat=(1, 0, 0)); add(hi, k=.14, n=44, bone='b' + c, tag=2)
    add([X(sg * .700, 1.55, 1.615 - .02 * bend, .105), X(sg * .715, 1.40, 1.66 - .02 * bend, .085)], k=.12, bone='f' + c)       # elbow, a soft swelling
    add([X(sg * .652, .41, 2.105, .046), X(sg * .646, .36, 2.12, .045)], k=.07, bone='f' + c)                                   # wrist
    add([X(sg * .69, 1.34, 1.74, .085), X(sg * .735, 1.14, 1.875, .075, .75), X(sg * .70, .80, 2.02, .03)], k=.09, bone='f' + c)  # forearm
    add([X(sg * .668, .60, -.37, .050), X(sg * .660, .54, -.385, .052, .9)], k=.08, bone='b' + c)                               # hock
    for Z, x, z in (('f' + c, .590, 2.160), ('b' + c, .590, -.420)):
        LEGS.append((sg, x, z))
        for t in (-1, 1):                                                                                                        # two long narrow toes, pointed
            add([X(sg * (x + t * .012), .180, z, .033), X(sg * (x - .004 + t * .023), .100, z + .022, .034), X(sg * (x - .008 + t * .028), .048, z + .056, .023), X(sg * (x - .010 + t * .024), .006, z + .092, .006)], grp=HOOF, k=.004, bone=Z, lift=True, n=14)
# ---- raised skin plates; where their border lies the warm seam glows
def region(pts, bone='chest', k=.04): add(pts, k=k, kind=2, flat=(1, 0, 0), bone=bone)
region([P(134, .02, q=.20), P(148, .09, q=.22), P(166, .08, q=.20), P(186, .02, q=.18)], bone='spine')
for a in (196, 214, 232, 250, 267): region([P(a - 8, .05, q=.16), P(a + 6, .09, q=.14)], bone='tail', k=.03)
# ---- the head: the long closed mask (three.py head(), s = 1.45), then the life under it
HO = np.array(P(33, 0, q=.12)[:3], float); HS = 1.45; _p = np.radians(30)
FW, UP, RT = np.array([0, -np.sin(_p), np.cos(_p)]), np.array([0, np.cos(_p), np.sin(_p)]), np.array([1., 0, 0])
def T(x, y, z): return HO + HS * (RT * x + UP * y + FW * z)
HOL = T(0, 0, 0).copy(); HOL[1] = lifty(HOL[1])
def h(x, y, z, r, f=1.): p = T(x, y, z); return [p[0], p[1], p[2], r * HS, f]
def hboth(pts, flat=(1, 0, 0), s=.002, seed=9, **kw): both(pts, s=s, seed=seed, flat=flat, bone='head', **kw)
add([h(0, -.115, -.16, .132), h(0, -.108, .08, .112), h(0, -.115, .38, .066), h(0, -.100, .58, .034), h(0, -.102, .65, .020)], grp=FACE, k=.06, bone='head')                 # skull and muzzle
add([h(0, -.175, -.05, .070), h(0, -.175, .18, .056), h(0, -.152, .45, .038), h(0, -.130, .58, .024)], grp=FACE, k=.035, bone='head')                                       # closed lower jaw
hboth([h(.075, -.155, -.08, .062, .8), h(.085, -.155, .05, .055, .7), h(.045, -.15, .24, .030)], grp=FACE, k=.05)                                                           # jaw muscle
hboth([h(.080, -.050, -.04, .075), h(.105, -.058, .09, .066), h(.060, -.075, .30, .030)], grp=FACE, k=.05)                                                              # the broad brow under the mask
hboth([h(.040, -.083, .43, .022), h(.038, -.085, .555, .025), h(.020, -.087, .63, .012)], grp=FACE, k=.03)                                                                    # nose flesh
hboth([h(.052, -.084, .535, .004), h(.046, -.068, .582, .011), h(.030, -.064, .615, .006)], grp=FACE, kind=-1, k=.008, s=0)                                                 # nostril, a comma
# the eyes: long almonds lit from inside, deep between the two blades; both look at whoever stands before him
EYES = []
for sg, c in ((1, 'L'), (-1, 'R')):
    n = unit(RT * sg * 1. + UP * -.14 + FW * .95); e1 = unit(FW + UP * .02 - n * np.dot(n, FW + UP * .02)); e2 = unit(np.cross(n, e1)); e2 = e2 if e2 @ UP > 0 else -e2
    o = T(.140 * sg, -.050, .160); o[1] = lifty(o[1]); a = .175 * HS; EYES.append(dict(o=o, n=n, e1=e1, e2=e2, a=a, bone='eye' + c, sg=sg))
    def E(u, v, w, r, f=1.): p = o + e1 * u * a + e2 * v * a + n * w * a; return [p[0], p[1], p[2], r * a, f]
    add([E(-.58, 0, -.40, .28), E(0, 0, -.38, .31), E(.50, 0, -.40, .23)], grp=FACE, k=.05, bone='head', lift=False)
# the mask: a thin central blade, and a thinner one under each eye. The upper line of the face IS the horn (below)
add([h(0, .020, -.14, .060, .40), h(0, .030, .04, .130, .22), h(0, .012, .26, .115, .24), h(0, -.030, .58, .055, .34), h(0, -.108, .98, .005, .6)], grp=BONE, k=.035, flat=UP, bone='head', n=120, tag=3)
hboth([h(.018, -.098, .66, .003, .34), h(.050, -.140, .42, .034, .30), h(.084, -.170, .14, .048, .27), h(.118, -.160, -.14, .040, .29), h(.180, -.100, -.46, .003, .34)], grp=BONE, k=.012, flat=(1, .3, 0), n=140, tag=3, s=0)
hboth([h(.030, .052, .22, .010, .4), h(.092, .074, -.02, .046, .28), h(.146, .098, -.27, .030, .32), h(.196, .122, -.54, .002, .5)], grp=BONE, k=.012, flat=(1, .2, 0), n=90, tag=3, s=0)          # the brow point, swept back
# ---- the two great horns: each is one bow from the beak tip over the brow and round to the tail, thickest at the crown.
# They start together and drift apart while they climb, are widest behind the neck and close again at the tail
HORN = []
for sg in (1, -1):
    end = -117 if sg > 0 else -111; wob = 0. if sg > 0 else .008
    pts = [h(sg * .010, -.106, .96, .004, .5), h(sg * .022, -.046, .66, .044, .5), h(sg * .040, .004, .34, .076, .48), h(sg * .058, .030, .04, .098, .5),
           P(17, .158, .66, q=.10, x=sg * .17), P(1, .196, .58, q=.06 + wob, x=sg * .34), P(-22, .204, .50, x=sg * .52), P(-46, .180, .46, x=sg * .46), P(-68, .140, .52, x=sg * .24), P(-88, .096, .55, x=sg * .10), P(-106, .048, .65, x=sg * .06), P(end, .003 if sg > 0 else .016, .6, x=sg * .06)]
    HORN.append(add(pts, grp=BONE, k=.022, n=120, bone='head', tag=4))
# ---- bone-white blades at shoulder and hip, the breast keel
for i, a in enumerate((92, 106, 120)):
    for sg in (1, -1):
        j = RN.uniform(.94, 1.05); l = (1.0, 1.04, .96)[i] if sg > 0 else (.95, 1.07, .9)[i]
        add(side([[*P(a, 0, q=-.30, x=.15)[:3], .06, .4], [*P(a + 16 * l, 0, q=-.20, x=(.50, .49, .52)[i])[:3], (.122, .092, .086)[i] * j, .24], [*P(a + 42 * l, 0, q=-.075, x=(.53, .53, .57)[i])[:3], (.072, .060, .058)[i] * j, .25], [*P(a + 72 * l, 0, q=.025, x=.46 + .10 * i)[:3], .003, .3]], sg), grp=BONE, k=.035, flat=(sg, 0, .2), n=40, tag=6, bone='chest')

# the great shoulder plates, each with its point curving back into the circle
for sg in (1, -1):
    l = 1. if sg > 0 else 1.06
    add([X(sg * .40, 2.58, 1.17, .045, .4), X(sg * .60, 2.31, 1.28, .20 * l, .27), X(sg * .73, 1.95, 1.36, .22 * l, .25), X(sg * .775, 1.66, 1.45, .125, .3), X(sg * .73, 1.40, 1.58, .006, .4)], grp=BONE, k=.015, flat=(1, 0, 0), n=34, tag=6, bone='chest')
add([[-.68, 1.66, 1.34, .098, .38], [-.88, 1.55, 1.17, .076, .42], [-1.02, 1.62, 1.02, .050, .6], [-1.02, 1.87, .93, .003, 1.]], grp=BONE, k=.025, flat=(1, 0, 0), n=40, tag=5, bone='chest')          # one hook, as in the loved picture: up and in

# ================================================================ the field
def pack():
    global S_, C_
    S_, C_ = [], []
    for c in CH:
        Q = c['Q']; i0 = len(S_)
        for i in range(len(Q) - 1): S_.append([*Q[i], *Q[i + 1], c['u'][i], c['u'][i + 1]])
        m = (Q[:, :3].min(0) + Q[:, :3].max(0)) / 2; rr = (np.linalg.norm(Q[:, :3] - m, axis=1) + Q[:, 3]).max()
        C_.append([i0, len(S_), c['kind'], c['k'], *m, rr, *c['ax'], c['grp'], c['tag']])
    S_, C_ = np.array(S_), np.array(C_)
# folds: centre, reach, axis (the creases lie across it), waves per unit, depth
FOLD = []
def fold(c, reach, ax, fq, amp): c = np.array(c, float); c[1] = lifty(c[1]); FOLD.append([*c, reach, *unit(ax), fq * .85, amp * 1.6])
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
    D = np.empty(5); D[:] = 9.; dr = 9.; dq = 9.; q = 0
    while q < m:
        c = L[q, 1]; best = 9.
        i = q
        while i < m and L[i, 1] == c:
            d, t = seg(S, L[i, 0], C[c, 8], C[c, 9], C[c, 10], x, y, z); best = min(best, d); i += 1
        q = i
        kind = C[c, 2]; g = int(C[c, 11]); k = C[c, 3]
        if kind == 1: D[g] = smin(D[g], best, k)
        elif kind == 2: dr = smin(dr, best, k)
        elif kind == 3: dq = smin(dq, best, k)
        else: h_ = max(k - abs(D[g] + best), 0.) / k; D[g] = max(D[g], -best) + h_ * h_ * k * .25
    if dq < 1. and D[0] < .3:
        a = D[0] - .030; kk = .012; h_ = max(kk - abs(a - dq), 0.) / kk; D[2] = smin(D[2], max(a, dq) + h_ * h_ * kk * .25, .012)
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
        if grp >= 0 and C[c, 11] != grp and not (grp == 2 and C[c, 11] == 0): continue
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
    """Along which limb a point lies: arc length, thickness, kind of part, and the direction of the limb there"""
    o = np.zeros((Pn.shape[0], 8), np.float32)
    for p in nb.prange(Pn.shape[0]):
        L = np.empty((S.shape[0], 2), np.int64); x, y, z = Pn[p, 0], Pn[p, 1], Pn[p, 2]; m = near(x, y, z, .06, S, C, grp, L); q = 0; bd = 9.; bu = 0.; br = .1; bt = 0.; tx = 0.; ty = 0.; tz = 0.
        while q < m:
            c = L[q, 1]; best = 9.; bi = -1; tt = 0.; i = q
            while i < m and L[i, 1] == c:
                d, t = seg(S, L[i, 0], C[c, 8], C[c, 9], C[c, 10], x, y, z)
                if d < best: best = d; bi = L[i, 0]; tt = t
                i += 1
            q = i
            if C[c, 2] != 1 or best > .12 or best >= bd: continue
            dx, dy, dz = S[bi, 5] - S[bi, 0], S[bi, 6] - S[bi, 1], S[bi, 7] - S[bi, 2]; ln = np.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9
            bd = best; bu = S[bi, 10] + tt * (S[bi, 11] - S[bi, 10]); br = S[bi, 3] + tt * (S[bi, 8] - S[bi, 3]); bt = C[c, 12]; tx = dx / ln; ty = dy / ln; tz = dz / ln
        o[p, 2] = bu; o[p, 3] = br; o[p, 4] = bt; o[p, 5] = tx; o[p, 6] = ty; o[p, 7] = tz
    return o
def grad(v, grp, e=.0025):
    g = np.stack([at(v + np.eye(3)[i] * e, S_, C_, FOLD, grp)[0] - at(v - np.eye(3)[i] * e, S_, C_, FOLD, grp)[0] for i in range(3)], 1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-12)
pack()
# the one great shield of the breast (a smooth shell that follows the skin) and its three long feathered ends
def breast(a, x=0.):
    rad = np.array([0, np.cos(np.radians(a)), np.sin(np.radians(a))]); qs = np.linspace(.85, -.2, 220); p = np.array([0, CY, 0]) + rad[None] * (R + qs)[:, None]; p[:, 0] = x; p[:, 1] = lifty(p[:, 1])
    d = at(p, S_, C_, FOLD, BODY)[0]; i = np.argmax(d < 0); return p[i], rad
pts = []
for a, w in ((66, .012), (74, .105), (86, .200), (100, .255), (112, .215), (122, .140), (130, .060)):
    q, m = breast(a); pts.append([*(q - m * .02), w, 1.])
add(pts, grp=BONE, kind=3, k=.04, lift=False, bone='chest', n=60)
for x, a0, L, w, up in ((0., 96, 58, .130, .11), (.15, 94, 46, .100, .085), (-.15, 94, 42, .096, .10)):
    Q = []
    for t, wt, lf in ((0., .45, -.012), (.34, 1.0, .004), (.68, .78, .030), (1.0, .03, 1.0)):
        a = a0 + L * t; xx = x * (1 + .5 * t); q, m = breast(min(a, 140), xx); q = q.copy()
        if a > 140: q2, _ = breast(132, xx); q = q + (q - q2) * (a - 140) / 8
        Q.append([*(q + m * (.012 + lf * up if lf == 1. else .012 + lf)), w * wt, .25])
    add(Q, grp=BONE, k=.02, flat=breast(a0 + L * .4)[1], lift=False, n=110, tag=6, bone='chest')
# ---- the holy line: from the throat over the breast down each foreleg to the ground, laid on the skin that is there
def onskin(o, d):
    t = np.linspace(0, .9, 300); p = o + unit(d) * t[:, None]; v = at(p, S_, C_, FOLD, BODY)[0]; i = np.argmax(v > 0); return p[i]
HOLY = []
for sg in (1, -1):
    pts = []
    for a, th in ((56, 50), (64, 42), (73, 37)):
        o = np.array(P(a, 0, x=sg * .03)[:3]); o[1] = lifty(o[1]); rad = np.array([0, np.cos(np.radians(a)), np.sin(np.radians(a))]); pts.append(onskin(o, rad * np.cos(np.radians(th)) + np.array([sg, 0, 0]) * np.sin(np.radians(th))))
    for q, d in (((.42, 2.20, 1.95), (.50, 0, .86)), ((.62, 1.76, 1.86), (.55, 0, .83)), ((.72, 1.38, 1.80), (.55, 0, .83)), ((.72, 1.12, 1.89), (.42, 0, .9)), ((.72, .92, 1.975), (.42, 0, .9)), ((.685, .66, 2.04), (.42, 0, .9)), ((.652, .43, 2.105), (.42, 0, .9)), ((.605, .25, 2.145), (.42, 0, .9)), ((.592, .185, 2.158), (.42, 0, .9))):
        o = np.array([q[0] * sg, lifty(q[1]), q[2]]); pts.append(onskin(o, np.array([d[0] * sg, d[1], d[2]])))
    Q = gaussian_filter1d(catmull(np.array(pts), 700), 80, axis=0, mode='nearest')
    for _ in range(5): Q = Q - at(Q, S_, C_, FOLD, BODY)[0][:, None] * grad(Q, BODY)                     # back onto the skin
    HOLY.append(gaussian_filter1d(Q, 6, axis=0, mode='nearest'))
HTREE = cKDTree(np.vstack(HOLY))
THIN = []
for sg in (1, -1):
    pts = []
    for a in np.linspace(128, 292, 24):
        o = np.array(P(a, 0, x=sg * .02)[:3]); o[1] = lifty(o[1]); rad = np.array([0, np.cos(np.radians(a)), np.sin(np.radians(a))]); th = np.radians(34)
        pts.append(onskin(o, rad * np.cos(th) + np.array([sg, 0, 0]) * np.sin(th)))
    THIN.append(catmull(np.array(pts), 900))
TTREE = cKDTree(np.vstack(THIN))
pack(); say('chains', len(CH), 'segments', len(S_))

def mesh(grp, res, tris, lo=None, hi=None):
    cs = [c for c in CH if c['grp'] == grp and c['kind'] in (1, 3)]; Q = np.vstack([c['Q'] for c in cs]); lo_ = (Q[:, :3] - Q[:, 3:4]).min(0) - .08; hi_ = (Q[:, :3] + Q[:, 3:4]).max(0) + .08
    n = np.ceil((hi_ - lo_) / res).astype(np.int64) + 1; G = grid(lo_, n, res, S_, C_, FOLD, grp)
    from skimage.measure import marching_cubes
    v, f, _, _ = marching_cubes(G, 0.); del G; v = v * res + lo_; f = f[:, ::-1]
    v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=3); v = v.astype(float); f = np.asarray(f)
    vol = np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum()
    if vol < 0: f = f[:, ::-1]
    n_ = grad(v, grp); say('mesh', grp, len(f)); return v, f, n_
# ================================================================ bones (sheet stage: rest pose only)
BONES = [('root', None, np.zeros(3)), ('halo', 'root', np.array([0, lifty(CY), 0])), ('head', 'root', HOL)] + [(e['bone'], 'head', e['o']) for e in EYES]
BI = {b[0]: i for i, b in enumerate(BONES)}
def weights(n, b): w = np.zeros((n, len(BONES)), np.float32); w[:, BI[b]] = 1; return w

# ================================================================ paint
hx = hexc
def lerp3(a, b, t): return a + (b - a) * np.asarray(t)[:, None]
def lic(Pn, T, f, step, n=5):
    o = 0.
    for i in range(-n, n + 1): o = o + noise3(Pn + T * (i * step), f, 2)
    return o / (2 * n + 1) - .5
def holy(Pn):
    d = HTREE.query(Pn, workers=-1)[0]; thin = smooth(.18, .5, Pn[:, 1]) * .55 + .45           # a little finer towards the hoof
    d = d / thin; return d
def paint_hide(Pn, N, fi, ao, cv, dr, face):
    n1, n2, n3 = noise3(Pn, 1.7, 4) - .5, noise3(Pn + 3, 7., 3) - .5, noise3(Pn + 9, 120., 2) - .5
    T = fi[:, 5:8].astype(float); flow = lic(Pn, T, 34., .026) * 3.2                              # long soft lines along the body, no tiles
    up = N[:, 1]
    night, violet, plum, dusk = hx('#1d1f3b'), hx('#322c4c'), hx('#4a3050'), hx('#141328')
    c = lerp3(np.tile(violet, (len(Pn), 1)), night, smooth(-.15, .8, up + n1 * .8))
    c = lerp3(c, plum, smooth(.0, -.85, up + n1 * .6) * .85)
    c = lerp3(c, dusk, smooth(.80, .10, Pn[:, 1]) * .7)
    c = c * (1 + .22 * flow + .10 * n2 + .12 * n3)[:, None]
    c = lerp3(c, hx('#5d5484'), np.clip(flow * 1.6, 0, 1) * smooth(.0, .9, up) * .22)
    c = lerp3(c, hx('#141128'), smooth(.20, 1.0, -cv) * .35)
    speck = smooth(.86, .93, noise3(Pn, 55., 2)) * smooth(.66, .80, noise3(Pn + 2, 2.6, 2)) * smooth(-.1, .6, up) * (0 if face else 1)
    c = lerp3(c, hx('#c8d2ff'), speck * .6)
    hm = .0011 * flow + .0007 * n3
    ro = np.full(len(Pn), .88)
    em = np.zeros((len(Pn), 3))
    if not face:
        td = TTREE.query(Pn, workers=-1)[0]; line = np.exp(-(td / .0085) ** 2) * (.45 + .55 * smooth(.35, .7, noise3(Pn + 5, 2.3, 2)))
        c = lerp3(c, hx('#c57a58'), np.clip(line, 0, 1) * .7); em = hx('#ff8c46') * (line * .30)[:, None]
        # the holy line: white gold within, orange at its edge, its light lies on the fur beside it
        d = holy(Pn); fd = smooth(.30, .95, Pn[:, 1]); core = smooth(.016, .003, d) * fd; rim = smooth(.034, .008, d) * fd; spill = np.exp(-d / .046) * fd
        c = lerp3(c, hx('#9a5248'), np.clip(spill * .5, 0, 1)); c = lerp3(c, hx('#ff9a44'), rim); c = lerp3(c, hx('#fff0c8'), core)
        em = em + hx('#ff7a2a') * (rim * .30 + spill * .05)[:, None] + hx('#ffe2a4') * (core * .26)[:, None]
    else:
        q = Pn - HOL; x = np.abs(q[:, 0]) / HS; y = q @ UP / HS; z = q @ FW / HS
        my = np.interp(z, [-.05, .10, .30, .48, .58, .65], [-.168, -.150, -.140, -.128, -.118, -.116])
        mo = np.exp(-((y - my) / .0050) ** 2) * smooth(-.04, .06, z) * smooth(.66, .61, z)
        c = lerp3(c, hx('#09060f'), mo * .9); hm = hm - .006 * mo
        for e in EYES:
            d = Pn - e['o']; u = d @ e['e1'] / e['a']; v = d @ e['e2'] / e['a']; w = d @ e['n'] / e['a']
            rr = np.hypot(u / 1.25, v / .55); near_ = smooth(-.8, -.3, w)
            c = lerp3(c, hx('#030208'), smooth(2.1, 1.0, rr) * near_ * .95)                               # deep shadow, no ring
            
        d = holy(Pn); spill = np.exp(-d / .04); em = em + hx('#ff7a2a') * (spill * .03)[:, None]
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
    n1, n2, n3 = noise3(Pn, 1.3, 3) - .5, noise3(Pn + 4, 6., 3) - .5, noise3(Pn + 1, 140., 2) - .5
    u, r, tag = fi[:, 2], fi[:, 3], fi[:, 4]
    c = lerp3(np.tile(hx('#dccfbc'), (len(Pn), 1)), hx('#d0bfab'), np.clip(n1 * .9 + .5, 0, 1))
    c = lerp3(c, hx('#f2eadb'), smooth(.0, .4, n2) * .12)
    v = u * 44 + n1 * 3 + n2 * .5; g = np.exp(-(((v - np.floor(v)) - .5) / .09) ** 2) * np.where(tag >= 5, .15, 1.)               # very fine growth lines
    c = c * (1 - np.where(tag == 4, .062, .028) * g + .03 * n3)[:, None]
    edge = smooth(.18, .9, cv) * np.where(tag >= 5, .45, 1.); c = lerp3(c, hx('#fff6e4'), edge * .6)
    c = lerp3(c, hx('#b89a92'), smooth(.15, .9, -cv) * .35)
    em = hx('#ffb270') * (edge * .085 + smooth(.045, .006, r) * .07)[:, None]                        # warm light through the thin edges
    for e in EYES:
        q_ = Pn - e['o']; d = np.sqrt((q_ @ e['e1'] / 1.3) ** 2 + (q_ @ e['e2'] * 2.0) ** 2 + (q_ @ e['n']) ** 2) / e['a']; sh = smooth(1.25, .75, d) * smooth(.45, -.25, N[:, 1]); c = lerp3(c, hx('#1a1220'), sh * .92)
    d = holy(Pn); spill = np.exp(-d / .045); c = lerp3(c, hx('#f4b684'), spill * .35); em = em + hx('#ff8c3a') * (spill * .06)[:, None]
    hm = -.00022 * g
    ro = np.full(len(Pn), .34)
    return c, hm, ro, em

def paint_hoof(Pn, N, fi, ao, cv, dr):
    n3 = noise3(Pn, 90., 2) - .5; ring = .5 + .5 * np.sin(Pn[:, 1] * 260)
    c = np.tile(hx('#0b0810'), (len(Pn), 1)) * (1 + .12 * ring + .3 * n3)[:, None]; c = lerp3(c, hx('#3a2c38'), smooth(.3, 1., cv) * .5)
    return c, -.0006 * ring, np.full(len(Pn), .24), np.zeros((len(Pn), 3))

def bake(name, v, f, n, grp, paint, tex, bone=None, wfun=None):
    mi, f2, uv = unwrap(v, f, n, tex); v, n = v[mi], n[mi]; say(name, 'unwrapped', len(v))
    O, MK = raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), tex); m = MK.astype(bool); Pn = O[m][:, :3].astype(float); N = O[m][:, 3:6].astype(float); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    Pn = Pn.copy(); d, dr = at(Pn, S_, C_, FOLD, grp)
    ao, cv = shade_info(Pn, N, S_, C_, FOLD, grp); fi = flowinfo(Pn, S_, C_, grp); say(name, 'measured', len(Pn))
    c, hm, ro, em = paint(Pn, N, fi, ao, cv, dr.astype(float))
    c = c * lerp3(np.tile(V(.55, .50, .68), (len(Pn), 1)), V(1, 1, 1), smooth(.05, .95, ao)) if grp != BONE else c * lerp3(np.tile(V(.78, .68, .66), (len(Pn), 1)), V(1, 1, 1), smooth(.05, .8, ao))
    H_ = np.zeros((tex, tex)); H_[m] = hm
    def img(a, lin=False): q = np.zeros((tex, tex, 3)); q[m] = a; q = bleed(q, MK); return Image.fromarray(((q if lin else srgb(q)).clip(0, 1) * 255 + .5).astype(np.uint8))
    nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8))
    w = wfun(v) if wfun else weights(len(v), bone)
    say(name, 'painted')
    return dict(name=name, v=v, n=n, uv=uv, f=f2, w=w, color=img(c), orm=img(np.stack([ao, ro.clip(.05, 1), np.zeros(len(Pn))], 1), True), normal=nm, emit=img(em))

parts = []
k = .42 if DRAFT else 1.
res = dict(body=.019, face=.0085, bone=.0125, hoof=.008) if DRAFT else dict(body=.0125, face=.0056, bone=.0082, hoof=.0055)
v, f, n = mesh(BODY, res['body'], int(66000 * (.6 if DRAFT else 1))); parts.append(bake('hide', v, f, n, BODY, lambda *a: paint_hide(*a, face=False), TEX, 'root'))
v, f, n = mesh(FACE, res['face'], int(15000 * (.6 if DRAFT else 1))); parts.append(bake('face', v, f, n, FACE, lambda *a: paint_hide(*a, face=True), TEX // 2, 'head'))
v, f, n = mesh(BONE, res['bone'], int(50000 * (.6 if DRAFT else 1))); parts.append(bake('bone', v, f, n, BONE, paint_bone, TEX, 'head'))
v, f, n = mesh(HOOF, res['hoof'], 3200); parts.append(bake('hoof', v, f, n, HOOF, paint_hoof, 512, 'root'))

# ================================================================ the eyes: a low glass dome under the lids
def eyes():
    nu, nv = 33, 17; V_, N_, U_, F_, W_, off = [], [], [], [], [], 0
    for e in EYES:
        uu = np.linspace(-1, 1, nu); tt = np.linspace(0, 1, nv); U, Tt = np.meshgrid(uu, tt); k = np.clip(1 - U ** 2, 0, 1)
        top = .165 * k ** .80 + .06 * (-U); bot = -.100 * k ** .95 + .06 * (-U); Vv = bot + (top - bot) * Tt
        W = .17 * np.sqrt(np.clip(1 - (U / 1.04) ** 2 - ((Vv + .07 * U) / .42) ** 2, 0, 1)) - .01
        p = e['o'] + e['a'] * (U[..., None] * e['e1'] + Vv[..., None] * e['e2'] + W[..., None] * e['n'])
        nn = np.cross(np.gradient(p, axis=1).reshape(-1, 3), np.gradient(p, axis=0).reshape(-1, 3)) + e['n'] * 1e-7; nn /= np.linalg.norm(nn, axis=1, keepdims=True); nn = -nn if (nn @ e['n']).mean() < 0 else nn; nn = unit3(nn * .6 + e['n'] * .4)
        g = np.array([t for j in range(nv - 1) for i in range(nu - 1) for t in ([j * nu + i, j * nu + i + 1, (j + 1) * nu + i], [j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i])])
        pp = p.reshape(-1, 3); c = np.cross(pp[g][:, 1] - pp[g][:, 0], pp[g][:, 2] - pp[g][:, 0]); g = g if (c @ e['n']).sum() > 0 else g[:, ::-1]
        sgn = 1 if np.cross(e['e1'], e['e2']) @ e['n'] > 0 else -1
        V_.append(pp); N_.append(nn); U_.append(np.c_[.5 + U.ravel() * sgn / 2.2, .5 - (Vv + .07 * U).ravel() / .8]); F_.append(g + off); W_.append(weights(len(pp), e['bone'])); off += len(pp)
    s = 512; yy, xx = np.mgrid[0:s, 0:s] / (s - 1); x = (xx - .5) * 2.2; y = (.5 - yy) * .8
    fib = noise3(np.stack([x * 9, y * 9, x * 0], -1).reshape(-1, 3), 1.6, 4).reshape(s, s)
    r = np.hypot((x + .03) / .85, (y - .015) / .17)
    c = mix(hx('#ffffff'), hx('#fff2c4'), smooth(.15, .65, r)); c = mix(c, hx('#e29a3c'), smooth(.6, 1.05, r)); c = mix(c, hx('#5a2c10'), smooth(.85, 1.3, r)); c = c * (.93 + .14 * fib)[..., None]
    pm = smooth(1.6, .5, (np.abs(x + .04) / .045) ** 2 + (np.abs(y - .02) / .12) ** 2); c = mix(c, hx('#9a6424'), pm * .55)    # the slit: only a softer breath
    f_ = lambda a: Image.fromarray((srgb(a) * 255 + .5).astype(np.uint8))
    return dict(name='eye', v=np.vstack(V_), n=np.vstack(N_), uv=np.vstack(U_), f=np.vstack(F_), w=np.vstack(W_), color=f_(c), emit=f_(c * .95), rough=.07)
def unit3(a): return a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-9)
parts.append(eyes())
def furlocks():
    r_ = np.random.default_rng(41); V_, N_, U_, F_, W_, off = [], [], [], [], [], 0
    spots = []                                                                             # (a point inside, way out, way the hair lies, how many, spread, length, bone)
    def circ(a, x, inward):
        o = np.array(P(a, 0, x=x)[:3]); o[1] = lifty(o[1]); rad = np.array([0, np.cos(np.radians(a)), np.sin(np.radians(a))]) * (-1 if inward else 1); return o, rad, np.array([0, -np.sin(np.radians(a)), np.cos(np.radians(a))])
    for a0, a1, n, inward, wid, L in ((46, 100, 420, True, .10, .100), (52, 67, 90, False, .08, .085), (136, 196, 380, False, .12, .095)):   # nape, throat, belly
        for i in range(n):
            a = r_.uniform(a0, a1); o, rad, fl = circ(a, r_.normal(0, wid * .6), inward); d = rad + np.array([r_.normal(0, .55), 0, 0]); spots.append((o, d, fl, L * np.sin(np.pi * np.clip((a - a0) / (a1 - a0) * .86 + .07, 0, 1)) ** .5))
    for sg in (1, -1):
        for i in range(90):                                                                # elbows
            y = r_.uniform(1.34, 1.72); o = np.array([sg * (.69 + r_.normal(0, .02)), lifty(y), np.interp(y, [1.34, 1.5, 1.72], [1.70, 1.63, 1.61])]); d = np.array([sg * r_.normal(.25, .35), r_.normal(0, .2), -1.]); spots.append((o, d, np.array([0, -1., -.5]), .10 * np.sin(np.pi * (y - 1.34) / .38 * .85 + .2)))
    for sg, x, z in LEGS:
        for i in range(70):
            th = i / 70 * 2 * np.pi + r_.normal(0, .06); o = np.array([sg * x, lifty(.205 + r_.uniform(0, .035)), z - .006]); spots.append((o, np.array([np.cos(th), 0, np.sin(th)]), np.array([0, -1., .12]), r_.uniform(.055, .095)))
    t = np.linspace(0, .8, 200); rays = np.array([o + unit(d) * t[:, None] for o, d, fl, L in spots]); v = at(rays.reshape(-1, 3), S_, C_, FOLD, BODY)[0].reshape(len(spots), -1) > 0
    first = v.argmax(1); roots = rays[np.arange(len(spots)), first]; norms = grad(roots, BODY)
    for (o, d, fl, L), i, p0, n in zip(spots, first, roots, norms):
        if i == 0: continue
        f = unit(fl - n * np.dot(fl, n) + r_.normal(0, .12, 3)); d_ = unit(f + n * r_.uniform(.22, .48)); L_ = L * r_.uniform(.65, 1.25); side_ = unit(np.cross(n, f)); w = .0085 * r_.uniform(.8, 1.3)
        base = p0 - n * .006; mid = base + d_ * L_ * .52 + n * .004; tip = base + d_ * L_ - n * L_ * .06 + f * L_ * .08
        pts = [base + side_ * w, base - side_ * w, base + n * w * .8, mid + side_ * w * .6, mid - side_ * w * .6, mid + n * w * .5, tip]
        col = 0 if n[1] > .35 else 2 if n[1] < -.35 else 1
        tri = [[0, 3, 2], [2, 3, 5], [2, 5, 1], [1, 5, 4], [0, 1, 3], [3, 1, 4], [3, 6, 5], [5, 6, 4], [4, 6, 3]]
        V_ += pts; N_ += [unit(n + side_ * .3), unit(n - side_ * .3), n, unit(n + side_ * .3), unit(n - side_ * .3), n, unit(n + d_ * .3)]; U_ += [[(col + .5) / 3, v_] for v_ in (.02, .02, .02, .5, .5, .5, .98)]; F_ += [[off + q for q in t_] for t_ in tri]; off += 7
    V_, N_, F_ = np.array(V_), np.array(N_), np.array(F_); c = np.cross(V_[F_[:, 1]] - V_[F_[:, 0]], V_[F_[:, 2]] - V_[F_[:, 0]]); bad = (c * N_[F_[:, 0]]).sum(1) < 0; F_[bad] = F_[bad][:, ::-1]
    tex_ = np.zeros((64, 48, 3))
    for k, base_ in enumerate(('#1f2040', '#322c4c', '#48304e')): tex_[:, k * 16:(k + 1) * 16] = lerp3(np.tile(hx(base_), (64, 1)), hx('#8578ac'), np.linspace(0, 1, 64) ** 1.6 * .75)[:, None]
    f_ = lambda a: Image.fromarray((srgb(a) * 255 + .5).astype(np.uint8))
    say('fur', len(F_), 'tris'); return dict(name='fur', v=V_, n=N_, uv=np.array(U_), f=F_, w=weights(len(V_), 'root'), color=f_(tex_), emit=f_(tex_ * 0), rough=.9)
parts.append(furlocks())

# ================================================================ the 168 rings, one dense coil in the circle
CLS = ['fire', 'earth', 'light', 'electric', 'poison', 'leaf', 'water', 'ice', 'sky', 'dark', 'magic', 'fairy']
HEX = dict(fire='#ff4416', earth='#b8692a', light='#ffa51e', electric='#ffe21c', poison='#a6e410', leaf='#2fc232', water='#1668f0', ice='#62dcff', sky='#7aa8ff', dark='#4530c8', magic='#9a3cff', fairy='#ff58b0')
RING_R = 1.22
def cls_at(a): return int(((45 - a) % 360 + 15) // 30) % 12          # fire sits before the throat (angle from the top, towards the front), then round in rainbow order
def rings():
    V_, N_, U_, F_, off = [], [], [], [], 0; ni, mi_ = (14, 6) if not DRAFT else (10, 5); cen = np.array([0, lifty(CY), 0]); r_ = np.random.default_rng(5)
    for j in range(168):
        a = 2 * np.pi * (j + .5) / 168; rad = np.array([0, np.cos(a), np.sin(a)]); tg = np.array([0, -np.sin(a), np.cos(a)]); tl = .42 * np.sin(j * 2.4) * .5 + .30; ax = tg * np.cos(tl) + RT * np.sin(tl); e1 = rad; e2 = unit(np.cross(ax, rad))
        Rr = .079 * r_.uniform(.90, 1.10); rr = .0155; c0 = cen + rad * (RING_R + r_.uniform(-.008, .008))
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
