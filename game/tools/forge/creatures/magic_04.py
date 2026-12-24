"""MAGIC 4. Tapir: NAPESTRY, the eater of bad dreams.

One idea: it has blown a dream ring as big as itself and is just stepping through it (its own move: Sleepwalk, "it walks into one dream and comes out of
another"). What is through the ring is awake: a dark, smooth night being with a trunk that opens like a flower. What is still behind the ring is asleep:
real, billowing cloud, with the moonlight inside, legs of cloud, a tail that curls away as cloud.
Power: the flower at the tip of its trunk; it blows dream rings that grow on their way over its head until it can walk through them, and it breathes the
nightmares in the same way (Dream Ring, Eat The Nightmare, Sleepwalk). The moon goes through all its shapes once along the great ring: one dream, one month.
Real tapir: the two halves, dark in front and pale behind, are the coat of the Malayan tapir; heavy smooth drop of a body, higher behind than in front, upright
round ears with pale rims, toes with nails, four in front. The lines of light are the stripes and dots that every tapir child wears. Awake at night.
Why each part: night in front (it is the dark in which you sleep) - cloud behind (the soft side of the night) - glowing calf stripes (its own childhood, that
is where dreams come from) - heavy lids over eyes in which a gold crescent lies - trunk (breathes dreams in and out).
Coat: short dark velvet in front, in which the calf stripes glow as real hairs; at the ring it turns into cloud: great round heads, smaller ones on them, wisps that roll up behind.
Shape motif: the soft round ring. Big: the ring round its body and the cloud. Medium: the rings over its head, ears, flower. Small: dashes and moons.
Colour: 45 indigo, 35 cream and rose cloud, 12 rose, 8 mint and gold light.
Pose: in the middle of a step, head up, very sure of itself, as only somebody can be who is at home in dreams."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
import forge, math
from scipy.ndimage import gaussian_filter1d

# Which muscles matter near a point, judged against the surface as it is at that step (after carving). forge._near compares with the uncarved
# solid, so folds that sit inside a carved bowl vanish in some blocks and leave little square pits (dark specks in the ears).
@njit(fastmath=True)
def _keep(A, x, y, z, rho, out):
    d = 1e9; x = abs(x); m = 0
    for i in range(A.shape[0]):
        e = kit_prim(A, i, x, y, z); k = A[i, 20]
        if A[i, 21] > 0:
            if e < d + k + 2.6 * rho: out[m] = i; m += 1
            if e < d + k: h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
        else:
            e = -e
            if e > d - k - 2.6 * rho: out[m] = i; m += 1
            if e > d - k: h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
    return m
@njit(parallel=True, fastmath=True)
def _cells(A, P, od, st):
    o = np.empty(P.shape[0], np.float32)
    for c in prange(len(st) - 1):
        a0 = a1 = a2 = 1e9; b0 = b1 = b2 = -1e9; L = np.empty(A.shape[0], np.int64)
        for q in range(st[c], st[c + 1]): p = P[od[q]]; x = abs(p[0]); a0 = min(a0, x); b0 = max(b0, x); a1 = min(a1, p[1]); b1 = max(b1, p[1]); a2 = min(a2, p[2]); b2 = max(b2, p[2])
        m = _keep(A, (a0 + b0) / 2, (a1 + b1) / 2, (a2 + b2) / 2, .5 * math.sqrt((b0 - a0) ** 2 + (b1 - a1) ** 2 + (b2 - a2) ** 2) + 1e-4, L)
        for q in range(st[c], st[c + 1]): i = od[q]; o[i] = forge_fieldn(A, L, m, P[i, 0], P[i, 1], P[i, 2])
    return o
@njit(parallel=True, fastmath=True)
def _blocks(A, lo, n, s):
    G = np.full((n[0], n[1], n[2]), 1., np.float32); B = 8; rho = B * s * .5 * 1.7321
    for bi in prange((n[0] + B - 1) // B):
        L = np.empty(A.shape[0], np.int64)
        for bj in range((n[1] + B - 1) // B):
            for bk in range((n[2] + B - 1) // B):
                x, y, z = lo[0] + (bi * B + 3.5) * s, lo[1] + (bj * B + 3.5) * s, lo[2] + (bk * B + 3.5) * s; m = _keep(A, x, y, z, rho, L); d = forge_fieldn(A, L, m, x, y, z); far = abs(d) > B * s * 1.35
                for i in range(bi * B, min(n[0], bi * B + B)):
                    for j in range(bj * B, min(n[1], bj * B + B)):
                        for k in range(bk * B, min(n[2], bk * B + B)): G[i, j, k] = d if far else forge_fieldn(A, L, m, lo[0] + i * s, lo[1] + j * s, lo[2] + k * s)
    return G
forge._field_cells, forge.grid = _cells, _blocks
GLOW = '#c98be0'; pi = np.pi
K = Beast('magic_04'); b = K.b; B = b.bone; H = K.H = .90
K.pal('dream', ['#ff8fc0', '#fff0e2', '#8ff5dc'], glow=.60, rough=.7); K.pal('wisp', ['#fff2ee', '#ffc3dc', '#ff94c6', '#b98be8'], glow=.30, rough=.8)
K.pal('bell', ['#2a2474', '#6a48bc', '#e27cc0', '#ffd6dc', '#fff4e4', '#ff9cc8', '#9af7e0', '#d8fff4'], glow=.30, rough=.5); K.pal('glim', ['#ffe3a0', '#fff6d8'], glow=.95, rough=.5); K.pal('dewl', ['#8ff5dc', '#d8fff4'], glow=.95, rough=.5)
K.pal('nail', ['#8d7fd0', '#d3c2ee', '#fff0e6'], glow=.08, rough=.30); K.pal('lash', ['#0e0d28'], rough=.6); K.pal('lid', ['#0e0c30', '#2a2474'], rough=.5); K.pal('erim', ['#b79ae6', '#fff0dc'], glow=.06, rough=.6); K.pal('thrd', ['#fff0e2', '#8ff5dc'], glow=.9, rough=.6); K.pal('nmoon', ['#241f74', '#3f34a0'], glow=.10, rough=.8)
for q in ('pelt', 'peltb', 'pelts'): K.pal(q, ['#1e1a64', '#4a48b8'], rough=.95)
for q in ('fluf', 'flufe'): K.pal(q, ['#e8a0cc', '#fff6e6'], rough=.95)
VEILS = ()
# ------------------------------------------------------------------ skeleton: a heavy drop, highest at the rump
CHE, SPI, HIP = V(0, 1.00, .34), V(0, 1.02, -.06), V(0, 1.05, -.48)
NK = [V(0, 1.06, .64), V(0, 1.18, .84), V(0, 1.29, .98)]; K.hc = hc = V(0, 1.36, 1.12); h = K.h
F = [V(.190, .88, .46), V(.224, .62, .40), V(.206, .345, .455), V(.206, .115, .455)]; R_ = [V(.170, .96, -.50), V(.262, .66, -.42), V(.235, .38, -.62), V(.225, .100, -.575)]
TK = [V(0, -.015, .44), V(0, -.085, .58), V(0, -.120, .74), V(0, -.065, .895), V(0, .070, .985), V(0, .230, .990), V(0, .365, .930)]
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.06, -.12)); B('jaw', 'head', h(0, -.10, .02))
for i in range(6): B(f'trunk{i}', f'trunk{i-1}' if i else 'head', h(*TK[i]))
TL = [V(0, 1.22, -.90), V(0, 1.34, -1.16), V(0, 1.60, -1.36)]; B('tail0', 'hips', TL[0]); B('tail1', 'tail0', TL[1])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.pair('ear', 'head', h(.120, .130, -.095))
K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, 1.15, .45, NK, NK[0], TL
# the waking half: chest, shoulders, neck
b.ell('chest', [0, .955, .30], [.300, .360, .40], .12, rot(-8)); b.ell('chest', [0, .87, .50], [.215, .27, .22], .10); b.cap('spine', [0, .955, .20], [0, .975, -.20], .345, .350, .14)
b.ell('chest', [.180, .91, .40], [.134, .300, .180], .07, rot(-20, 0, 8)); b.ell('chest', [.085, .765, .56], [.100, .130, .105], .06)
b.slab('neck', NK[0] + V(0, -.03, -.10), NK[1] + V(0, -.03, 0), .285, .232, V(1, 0, 0), .78, .12); b.slab('neck1', NK[1] + V(0, -.03, 0), h(0, -.02, -.06), .232, .195, V(1, 0, 0), .80, .10); b.cap('neck', V(.110, .84, .60), V(.112, 1.18, .95), .064, .054, .06)
# front legs: strong, but with real joints
b.ell('faR', lerp(F[0], F[1], .42) + V(.004, 0, 0), [.112, .215, .140], .06, rot(-14, 0, 6)); b.cap('faR', F[0], F[1], .118, .098, .07); b.ell('fbR', lerp(F[1], F[2], .28), [.090, .150, .102], .05, rot(10)); b.cap('fbR', F[1], F[2], .092, .070, .05); b.ell('fbR', F[1] + V(.004, .01, -.065), [.050, .062, .050], .04)
b.ell('fcR', F[2] + V(0, .0, .010), [.071, .074, .072], .035); b.cap('fcR', F[2], F[3], .066, .064, .04)
# the sleeping half: a real cumulus. Great masses, round heads on their backs, small billows on the heads, a calm foot below
PUFF = []; rc_ = np.random.default_rng(11)
def puff(bone, c, r, k=.03): r = V(*r) if np.ndim(r) else V(r, r * .92, r); PUFF.append((V(*c), r)); b.ell(bone, c, list(r), k)
BIGC = [((0, 1.04, -.54), (.360, .345, .420)), ((0, 1.38, -.50), (.265, .290, .290)), ((.215, 1.20, -.60), (.235, .250, .285)), ((0, 1.24, -.88), (.250, .245, .235)), ((.225, .93, -.60), (.195, .210, .265)), ((.09, 1.55, -.68), (.170, .180, .185))]
for c, q in BIGC: puff('hips', c, q, .075)
for i, a in enumerate((0, 27, 49, 72, 92, 116, 138, 160, 180)): s_, c__ = np.sin(np.radians(a)), np.cos(np.radians(a)); q = (.125, .092, .118, .078, .108, .084, .112, .076, .100)[i]; puff('spine', (.292 * s_, .965 + .322 * c__, -.215 - .050 * (i % 2)), q, .050)
def cumulus(lo, hi, sizes, rmax, bone, inset=lambda P: .12, n0=60000, seed=5, gap=.66):
    """Heads of cloud packed without a gap: the largest first, then smaller and smaller ones into every hollow, so that no bare skin is left between them. rmax(P): the largest head allowed there; inset(P): how deep it sits, in radii."""
    A9 = b.arrays(); g = np.random.default_rng(seed); P = g.uniform(V(*lo), V(*hi), (n0, 3)); P = P[np.abs(field(A9, P)) < .06]
    for _ in range(5): P = P - grads(A9, P) * field(A9, P)[:, None]
    P = P[(np.abs(field(A9, P)) < .004) & (P[:, 0] >= 0) & (P >= V(*lo)).all(1) & (P <= V(*hi)).all(1)]; N = grads(A9, P); rm = rmax(P); ins = np.broadcast_to(inset(P), len(P)); C9, Q9 = np.zeros((0, 3)), np.zeros(0)
    for r0 in sizes:
        for i in g.permutation(len(P))[:6000]:
            if rm[i] < r0: continue
            r = r0 * g.uniform(.90, 1.10); c = P[i] - N[i] * ins[i] * r
            if c[0] < r * .55: c[0] = 0.
            elif c[0] < r * .95: continue
            if len(C9) and (np.linalg.norm(C9 - c, axis=1) < gap * (Q9 + r)).any(): continue
            C9, Q9 = np.vstack([C9, c]), np.r_[Q9, r]; puff(bone(c), c, (r * g.uniform(.96, 1.12), r * g.uniform(.88, 1.), r * g.uniform(.96, 1.12)), r * (.20 + .36 * ins[i]))   # crisp above, soft and calm below
    return len(C9)
TLC = catmull([V(0, 1.20, -.98), V(0, 1.26, -1.16), V(0, 1.38, -1.30), V(0, 1.54, -1.34), V(0, 1.64, -1.26), V(0, 1.625, -1.17)], 26); tr_ = np.interp(np.linspace(0, 1, 26), [0, .3, .6, .85, 1], [.155, .110, .066, .036, .016])
for i in range(25): b.cap('tail0' if i < 12 else 'tail1', TLC[i], TLC[i + 1], tr_[i], tr_[i + 1], .030)
def curl(bone, p, s, x=0.):
    """A small wisp that leaves the cloud, blows back and rolls up, like the tail."""
    C = catmull([V(*p) + V(x * k, u, w) * s for k, u, w in ((0, -.03, .09), (.3, .03, -.06), (.7, .13, -.15), (1., .235, -.125), (1., .240, -.040), (.9, .185, -.035))], 18); r = np.interp(np.linspace(0, 1, 18), [0, .3, .65, .9, 1], [.105, .072, .040, .020, .009]) * s
    for i in range(17): b.cap(bone, C[i], C[i + 1], r[i], r[i + 1], .024)
LGC = catmull([R_[0] + V(.06, -.10, 0), R_[1], lerp(R_[1], R_[2], .55), R_[2], lerp(R_[2], R_[3], .6), R_[3]], 22); lr_ = np.interp(np.linspace(0, 1, 22), [0, .3, .55, .8, 1], [.170, .128, .096, .078, .082]); lb = lambda i: 'baR' if i < 5 else 'bbR' if i < 13 else 'bcR'
for i in range(21): b.cap(lb(i), LGC[i], LGC[i + 1], lr_[i], lr_[i + 1], .030)
_leg = lambda c: lb(int(np.argmin(np.linalg.norm(LGC - c, axis=1)))) if c[1] < .86 and np.linalg.norm(LGC - c, axis=1).min() < .24 else 'tail0' if c[2] < -1.12 else 'hips' if c[2] < -.40 else 'spine'
NHEAD = cumulus((0, .14, -1.08), (.62, 1.95, -.235), (.190, .150, .115, .086, .064), lambda P: np.interp(P[:, 1], [.14, .45, .70, .95, 1.15, 1.35], [.066, .080, .117, .150, .160, .190]) * np.interp(P[:, 2], [-.46, -.26], [1., .48]), _leg, lambda P: np.interp(P[:, 1], [.2, .60, .92, 1.15], [.74, .66, .42, .10]))
print('heads of cloud', NHEAD)
for i9, dx, dy in ((2, .05, .07), (6, .06, -.04), (10, .03, .05)): puff('tail0', TLC[i9] + V(dx, dy, 0), tr_[i9] * .74, .030)   # the tail is one long wisp, with a few heads where it leaves the cloud
curl('hips', (0, 1.66, -.80), .95, 0.); curl('hips', (.140, .92, -1.00), .66, .03)
for x, y, z, q in ((.225, .078, -.565, (.104, .078, .112)), (.170, .060, -.500, .060), (.236, .058, -.478, .062), (.290, .060, -.540, .056), (.262, .066, -.640, .062)): puff('bdR', (x, y, z), q, .022)
def toe(bone, c, yaw, s_=1.):
    """A round toe with a smooth moonstone nail."""
    R = rot(0, yaw); fw = R @ V(0, 0, 1); b.ell(bone, V(*c), V(.036, .040, .052) * s_, .016, R); m = 14; a = np.linspace(0, 2 * pi, m, endpoint=False); v, t = [], []; o = V(*c) + fw * .014 * s_; o[1] = 0.
    for i, (y, k) in enumerate(((.060, .52), (.046, .86), (.022, 1.03), (.0, 1.08))): v.append(o + R @ np.stack([np.sin(a) * .0345 * k * s_, 0 * a + y * s_, np.where(np.cos(a) > 0, .050, .020) * np.cos(a) * k * s_], 0) .T.reshape(m, 3).T if False else o + np.c_[np.sin(a) * .0345 * k * s_, 0 * a + y * s_, np.where(np.cos(a) > 0, .050, .020) * np.cos(a) * k * s_] @ R.T); t.append(np.full(m, i / 3.))
    v += [[o + V(0, .066, 0) * s_ + fw * .004], [o]]; t += [[0.], [1.]]; v = np.vstack(v); f = [[4 * m, q, (q + 1) % m] for q in range(m)] + [[3 * m + q, 4 * m + 1, 3 * m + (q + 1) % m] for q in range(m)]
    for i in range(3):
        for q in range(m): r = (q + 1) % m; f += [[i * m + q, (i + 1) * m + q, i * m + r], [i * m + r, (i + 1) * m + q, (i + 1) * m + r]]
    f = np.array(f); e = v[f[2 * m]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - v.mean(0)) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.concatenate(t) * .98 + 2 * K.T('nail'), np.zeros(len(v))]), 8, bone, True))
x, y, z = F[3]; b.ell('fdR', [x, .062, z + .020], [.076, .062, .088], .03); [toe('fdR', (x + dx, .040, z + dz), yw, s_) for dx, dz, yw, s_ in ((0, .088, 0, 1.08), (-.054, .058, -30, .92), (.056, .056, 32, .92), (.082, -.014, 68, .70))]

# ------------------------------------------------------------------ head: high round forehead that runs down into the trunk in one line
c_, e_ = K._c, K._e; K.nz = .80
e_('head', (0, .030, -.050), (.182, .200, .225), .08); e_('head', (0, .115, .055), (.098, .110, .190), .09); c_('head', (0, .020, .10), (0, -.010, .440), .150, .100, .09); e_('head', (.098, -.065, .010), (.078, .145, .160), .07); c_('head', (.106, -.050, .140), (.060, -.070, .330), .036, .024, .07)
c_('head', (.088, .108, .100), (.146, .092, .020), .028, .030, .05)
NT = 60; RT = [.100, .087, .077, .069, .061, .054, .049]; TP = catmull([h(*q) for q in TK], NT); TR = np.interp(np.linspace(0, 1, NT), np.linspace(0, 1, 7), RT) * H; TT = unit3(np.gradient(TP, axis=0)); tb = lambda i: f'trunk{int(min(5, i / (NT - 1) * 6))}'
for i in range(0, NT - 1, 2): j = min(NT - 1, i + 2); b.cap(tb(i), TP[i], TP[j], TR[i], TR[j], .022)
for i in (6, 9, 13, 16, 21, 25, 31, 36, 42): up_ = np.cross(TT[i], V(1, 0, 0)); b.ell(tb(i), TP[i] - up_ * .003, [TR[i] * 1.012, TR[i] * 1.018, .0105], .020, np.stack([V(1, 0, 0), up_, TT[i]], 1))  # soft folds round the trunk
tx = TT[-1]; tu = np.cross(tx, V(1, 0, 0)); TIP = TP[-1]; Rt = np.stack([V(1, 0, 0), tu, tx], 1)
c_('jaw', (0, -.160, .02), (0, -.158, .290), .098, .050, .08); e_('jaw', (0, -.156, .345), (.044, .025, .050), .035); K.mouth(-.126, .14, .40, .0010, .2, -2.); b.p.pop(); K.nos = []
b.cap('head', h(.106, .120, -.090), h(.124, .165, -.100), .058 * H, .046 * H, .035)
def ear(P, prof, w, n_dir, flat=.36, wall=.010, seg=34):
    """A long leaf of an ear: a thin hollow shell on its own bone."""
    C = catmull([h(*p) for p in P], seg); s = np.linspace(0, 1, seg); R = PchipInterpolator(*prof)(s) * w * H; f = []
    for i in range(seg): T = unit(C[min(seg - 1, i + 1)] - C[max(0, i - 1)]); f.append(unit(V(*n_dir) - T * np.dot(V(*n_dir), T)))
    for i in range(seg - 1): b.slab('earR' if i > 1 else 'head', C[i], C[i + 1], R[i], R[i + 1], f[i], flat, (.045 if i < 2 else .002) * H)
    for i in range(3, seg - 3):
        o0, o1 = R[i] * flat * .92, R[i + 1] * flat * .92; rm = (R[i] + R[i + 1]) / 2; ti = max(rm * flat * 1.92 - wall, .006); b.slab('earR', C[i] + f[i] * o0, C[i + 1] + f[i] * o1, R[i] * .82, R[i + 1] * .82, f[i], ti / (rm * .82), .006 * H, -1)
    return C, R, np.array(f)
EAR = ear([(.108, .125, -.090), (.142, .200, -.100), (.180, .290, -.115), (.206, .372, -.138), (.214, .430, -.170)], ([0, .14, .40, .66, .86, 1], [.55, .74, 1., .96, .62, .10]), .108, (.42, .02, 1.), flat=.40, wall=.018)
# eyes: two low moons under heavy lids
EA, EL, EZ, ET_ = V(.148, .048, .152), (.84, .06, .54), .078, 6.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H; pf = K.drop(b.arrays(), h(*EA)[None], ed)[0] - ed * .012 * H; EO = pf + ed * .002 * H
b.slab('head', pf - ed * .012 * H, pf + ed * .20 * H, 1.36 * ez, 1.36 * ez, ev, .70, .026 * H, -1); b.ell('head', pf - ed * .044 * H, [1.42 * ez, 1.05 * ez, .050 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.10, -.20), (-.72, .15), (-.08, .32), (.56, .25), (1.10, -.08), (.86, -.38), (.36, -.59), (-.22, -.61), (-.80, -.47)]
BALL = lambda x, y: (-.042 + .050 * np.sqrt(np.clip(1 - (x / 1.42) ** 2 - (y / 1.05) ** 2, .02, 1))) * H
on_eye = lambda x, y: EO + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in (([(-1.0, .54), (-.52, .80), (.05, .92), (.60, .80), (1.08, .42)], .10, [.0030, .0080, .0115, .0120, .0110, .0080, .0030]),):  # the soft fold above the lid
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 17)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = K.drop(b.arrays(), on_eye(C[:, 0], C[:, 1]), ed); rr = np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 7), rad) * H
    for i in range(16): b.cap('head', Lp[i] - ed * rr[i] * .35, Lp[i + 1] - ed * rr[i + 1] * .35, rr[i], rr[i + 1], .010 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET_, lid=0, paint=dict(top='#1a1b56', low='#3a2f8a', pupil='#0b0b22', lash='#0c0b24', slit=.60, tall=.46, iris=(.0, -.08, .62), edge=.10, glow=.05))
K.dec[-1]['o'] = EO
import hero
from eyes import alive
def moon_eye(x, y, shape, base=hero.eye_paint, **k):
    """A dark evening sky with a gold crescent lying in it: the lower rim of the iris, all that the heavy lid leaves open."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.10, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']
    r = np.hypot(x - ix, y - iy) / ir; r2 = np.hypot(x - ix, y - iy - .11) / (ir * .66); I = mix(hexc('#4a3fb0'), hexc(k['top']), smooth(-.45, .25, y)); moon = smooth(1.03, .97, r) * smooth(.95, 1.05, r2); an = np.arctan2(y - iy, x - ix); gold = mix(hexc('#ff9f5c'), hexc('#fff0b8'), smooth(.66, 1., r)) * (1 + .12 * np.sin(an * 34))[..., None]
    I = mix(I, hexc(k['pupil']), smooth(1.02, .90, r2)); st = noise3(np.stack([x, y, 0 * x + 3.], -1).reshape(-1, 3), 9., 1).reshape(x.shape); I = mix(I, V(.92, .95, 1.), smooth(.80, .88, st) * smooth(1.0, .9, r2) * .7); I = mix(I, gold, moon); rgb = mix(c[..., :3], I, ins)
    return alive(np.dstack([rgb, c[..., 3:]]), mix(e * 0, gold * .42, moon * ins), x, y, iris=(ix, iy, ir), calm=1, edge=.10, light=(-.28, .10))
hero.eye_paint = moon_eye
def seat_eyes(iris, one, S=512, base=K._eyes):
    d = base(iris, one, S); n = len(d['v']) // 2; X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37)); v = on_eye(X.ravel(), Y.ravel()) + ed * .0022; N = np.cross(np.gradient(v.reshape(37, 49, 3), axis=1), np.gradient(v.reshape(37, 49, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[n // 2] @ ed > 0 else -N
    d['v'], d['n'] = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([N, N * V(-1, 1, 1)]); return d
K._eyes = seat_eyes
K.freeze()
# ------------------------------------------------------------------ softer skin, and tools to walk on it
@njit(parallel=True, fastmath=True)
def _soft(A, P, nb, side):
    W = np.zeros((P.shape[0], nb), np.float32)
    for q in prange(P.shape[0]):
        m = np.full(nb, 1e3)
        for i in range(A.shape[0]):
            if A[i, 21] < 0 or (A[i, 0] > 1.5 and A[i, 14] > .5): continue  # petals borrow the weights of the skin they grow from
            r = side[int(A[i, 1]), 0 if P[q, 0] < 0 else 1]; e = kit_prim(A, i, abs(P[q, 0]), P[q, 1], P[q, 2]); m[r] = min(m[r], e)
        mm = m.min(); t = 0.; wd = .044
        for k in range(nb): w = np.exp(-(m[k] - mm) / wd) if m[k] < 1e2 else 0.; W[q, k] = w; t += w
        for k in range(nb): W[q, k] /= t
    return W
kit.skin = _soft
def walk(p, d, dist, step=.010):
    """Crawl over the skin from p in direction d. Returns the path end, its direction and the normal."""
    p = np.asarray(p, float); n = grads(K.base, p[None])[0]; d = unit(V(*d) - n * np.dot(V(*d), n)); m = max(1, int(round(dist / step)))
    for _ in range(m):
        if dist <= 0: break
        p = p + d * dist / m
        for _ in range(3): n = grads(K.base, p[None])[0]; p = p - n * field(K.base, p[None])[0]
        d = unit(d - n * np.dot(d, n))
    return p, d, n
def onskin(pts):
    o = np.array([V(*p) for p in pts])
    for _ in range(6): o = o - grads(K.base, o) * field(K.base, o)[:, None]
    return o
nm_ = [q[0] for q in b.bones]; ix = {q: i for i, q in enumerate(nm_)}; pr_ = lambda q, c: ix[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in ix else ix[q]
def softw(v): sd = np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in nm_]); return np.c_[_soft(K.base, np.asarray(v, float), len(nm_), sd), np.zeros((len(v), len(b.bones) - len(nm_)), np.float32)]
FUR = ('pelt', 'peltb', 'pelts', 'fluf', 'flufe')
def softw_(v, sl): q = list(K.pi)[int(np.floor(np.asarray(sl).ravel()[0] / 2 + 1e-4))]; return softw(v) if q in FUR else None   # fur moves exactly like the skin below it
K.softw = softw_
class SoftMesh(kit.Mesh):
    def add(s, v, f, mat, sl=None, w=None): q = K.softw(v, sl) if mat == 8 else None; super().add(v, f, mat, sl, w if q is None else q)
kit.Mesh = SoftMesh



# ------------------------------------------------------------------ lids and ear rims: real shapes with clean edges
def mesh(v, f, t, x, pal, bone, mirror=False, out=None):
    v, f = np.asarray(v, float), np.array(f)
    if out is not None: e = v[f[len(f) // 2]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ out(e.mean(0)) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.broadcast_to(t, (len(v),)) * .995 + 2 * K.T(pal), np.broadcast_to(x, (len(v),))]), 8, bone, mirror))
A_ = catmull(np.c_[np.vstack([ALM, ALM[:1]]), np.zeros(len(ALM) + 1)], 65)[:-1, :2]; T_ = np.roll(A_, -1, 0) - np.roll(A_, 1, 0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); No = np.c_[-T_[:, 1], T_[:, 0]]; No = No * np.sign((No * (A_ - A_.mean(0))).sum(1).mean()); upl = smooth(-.10, .15, A_[:, 1]); out_ = []
for x_, y_ in A_:
    an = np.arctan2((y_ + .10) / .52, x_ / 1.14)
    for sc in np.linspace(1., .72, 8):
        q = EO + (eu * 1.62 * np.cos(an) + ev * 1.16 * np.sin(an)) * ez * sc; d = K.drop(K.base, q[None], ed)[0]
        if abs(field(K.base, d[None])[0]) < .004: break
    out_.append(d)
out_ = np.array(out_)
for _ in range(3): out_ = (np.roll(out_, 1, 0) + out_ * 2 + np.roll(out_, -1, 0)) / 4
out_ = out_ - grads(K.base, out_) * (field(K.base, out_)[:, None] + .0035); R0_, R1_ = A_ + No * -.035, A_ + No * .070; ball_ = on_eye(R0_[:, 0], R0_[:, 1]) + ed * .0035; edge_ = on_eye(R1_[:, 0], R1_[:, 1]) + ed * (.0100 + .0085 * upl)[:, None]; ts = np.linspace(0, 1, 8); L_ = [ball_, lerp(ball_, edge_, .6) + ed * .0040] + [lerp(edge_, out_, t) + ed * (np.sin(pi * t) ** .8 * (.0085 + .0110 * upl))[:, None] for t in ts]; n_ = len(A_)
mesh(np.vstack(L_), [q for i in range(len(L_) - 1) for j in range(n_) for q in ([i * n_ + j, (i + 1) * n_ + j, i * n_ + (j + 1) % n_], [i * n_ + (j + 1) % n_, (i + 1) * n_ + j, (i + 1) * n_ + (j + 1) % n_])], np.repeat([0., .06, *(.12 + .87 * ts)], n_), .5, 'lid', 'head', True, lambda m: ed)
_c = catmull(np.c_[np.array(ALM[1:5]), np.zeros(4)], 60)[:, :2]
for t_, l_ in ((.84, .62), (1.0, .85)):  # two fine lashes that sweep back from the outer corner
    q_ = _c[int(t_ * 59)] + np.array([0., .08]); p_ = on_eye(q_[0], q_[1]) + ed * .013 * H; l__ = .066 * l_ * H; K.hard2([p_ - ed * .004 - eu * .01, p_ + (ed * .30 + eu * .40 - ev * .02) * l__, p_ + (ed * .26 + eu * .95 - ev * .02) * l__, p_ + (ed * .10 + eu * 1.35 + ev * .16) * l__], [.0030, .0028, .0019, .0003], 'lash', 'head', n=11, seg=6)
def tube(C, r, up, pal, bone, seg=8, closed=False, s0=0., s1=1., xs=1., mirror=False):
    C = np.asarray(C, float); m = len(C); r = np.broadcast_to(r, (m,)); T = unit3(np.roll(C, -1, 0) - np.roll(C, 1, 0)) if closed else unit3(np.gradient(C, axis=0)); U = [unit(V(*up) - T[0] * np.dot(V(*up), T[0]))]
    for i in range(1, m): U.append(unit(U[-1] - T[i] * np.dot(U[-1], T[i])))
    U = np.array(U)
    if closed:  # close the frame
        W0 = np.cross(T[0], U[0]); ue = unit(U[-1] - T[0] * np.dot(U[-1], T[0])); an = np.arctan2(ue @ W0, ue @ U[0]); k = -an * np.arange(m) / m; W = np.cross(T, U); U = U * np.cos(k)[:, None] + W * np.sin(k)[:, None]
    W = np.cross(T, U); a = np.arange(seg) / seg * 2 * pi; v = (C[:, None] + (U[:, None] * np.cos(a)[None, :, None] + W[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); f = []; M = m if closed else m - 1
    for i in range(M):
        for q in range(seg): j, p = ((i + 1) % m) * seg, (q + 1) % seg; f += [[i * seg + q, j + q, i * seg + p], [i * seg + p, j + q, j + p]]
    f = np.array(f); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - C[0]) > 0 else f[:, ::-1]; t = np.linspace(s0, s1, m); K.parts.append(((v, f, np.c_[np.repeat(t, seg) * .995 + 2 * K.T(pal), np.tile(a / (2 * pi), m) * xs]), 8, bone, mirror))
EC_, ER_, EF_ = EAR; ET3 = unit3(np.gradient(EC_, axis=0)); ES = unit3(np.cross(ET3, EF_)); k0 = 5; I9 = list(range(k0, 33, 2)); fan = np.linspace(0, pi, 11)[1:-1]; k1 = I9[-1]; O9 = np.array([EC_[i] for i in I9] + [EC_[k1]] * 9 + [EC_[i] for i in I9[::-1]]); D9 = np.array([ES[i] for i in I9] + [ES[k1] * np.cos(a) + ET3[k1] * np.sin(a) for a in fan] + [-ES[i] for i in I9[::-1]])
q9 = O9 + D9 * ER_.max() * 1.9   # from outside inwards until the ear is met: the rim sits on the true edge all the way round
for _ in range(60): q9 = q9 - D9 * (field(K.base, q9) * .8)[:, None]
C = catmull(gaussian_filter1d(q9 + D9 * .0010, .7, axis=0, mode='nearest'), 96); tm = np.linspace(-1, 1, 96); tube(C, (.0150 - .0040 * (1 - np.abs(tm))) * smooth(1., .90, np.abs(tm)) + .0008, V(0, 1, 0), 'erim', 'earR', seg=8, mirror=True)
# ------------------------------------------------------------------ the flower at the tip of the trunk: the source
def lathe(prof, c, R3, pal, bone, lobes=0, depth=0., seg=48):
    """prof: rows of (radius, height, t). The lip opens in soft petals."""
    a = np.arange(seg) / seg * 2 * pi; v, t = [], []
    for r, y, k, w in prof: q = 1 + depth * w * np.cos(lobes * a); v.append(c + (np.c_[np.cos(a) * r * q, np.sin(a) * r * q, y + .16 * r * depth * w * np.cos(lobes * a)]) @ R3.T); t.append(np.full(seg, k))
    n = len(prof); f = [q for i in range(n - 1) for j in range(seg) for q in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]; v = np.vstack(v); f = np.array(f); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - c) > 0 else f[:, ::-1]; mesh(v, f, np.concatenate(t), np.tile(a / (2 * pi), n), pal, bone)
s_ = np.linspace(0, 1, 13); r_o = lambda s: .043 + .092 * s ** 2.2; y_o = lambda s: -.035 + .150 * s - .030 * s ** 6
prof = [(r_o(s), y_o(s), .02 + .50 * s, s ** 2) for s in s_] + [(r_o(1.) * .985, y_o(1.) + .010, .56, 1.)] + [(r_o(s) * .93 - .003, y_o(s) + .010, .60 + .36 * (1 - s), s ** 2) for s in s_[::-1][1:-3]] + [(.004, .030, 1., 0.)]
lathe(prof, TIP, Rt, 'bell', 'trunk5', 6, .15); THR = TIP + tx * .085
def ball(c, r, bone, pal, n=9, m=12, sq=1., mirror=False, t=None):
    a, q = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)) * sq, np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3) * r + V(*c); f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; mesh(v, f, np.repeat(np.linspace(0, 1, n), m) if t is None else t, np.tile(q / (2 * pi), n), pal, bone, mirror)
for i in range(6): a = (i + .5) * pi / 3; q = Rt @ V(np.cos(a) * .030, np.sin(a) * .030, .098); p0 = TIP + Rt @ V(np.cos(a) * .008, np.sin(a) * .008, .030); tube(catmull([p0, lerp(p0, TIP + q, .6), TIP + q], 7), .0058, V(1, .1, 0), 'dewl', 'trunk5', seg=5); ball(TIP + q, .0120, 'trunk5', 'glim', 6, 8)
# ------------------------------------------------------------------ dream rings: small at the flower, large enough to walk through at the end
def dreamring(c, n_, R, rc, bone, par_, m=110, seed=0., turns=2, winds=5):
    """A ring of breath: one satin band that turns round itself while it goes round, and two threads of light that wind about it. Nothing open, nothing torn."""
    n_ = unit(V(*n_)); B(bone, par_, V(*c)); u = unit(np.cross(V(0, 1, 0) if abs(n_[1]) < .9 else V(0, 0, 1), n_)); w = np.cross(n_, u); a = np.linspace(0, 2 * pi, m, endpoint=False); rd = np.cos(a)[:, None] * u + np.sin(a)[:, None] * w; M = V(*c) + rd * R
    ps = turns * a + seed; e1 = rd * np.cos(ps)[:, None] + n_ * np.sin(ps)[:, None]; e2 = n_ * np.cos(ps)[:, None] - rd * np.sin(ps)[:, None]; W = rc * (1.10 + .42 * np.sin(2 * a + seed * 1.7)); th = np.arange(10) / 10 * 2 * pi
    v = (M[:, None] + e1[:, None] * (W[:, None] * np.cos(th))[..., None] + e2[:, None] * (rc * .24 * np.sin(th))[None, :, None]).reshape(-1, 3); f = np.array([q for i in range(m) for j in range(10) for q in ([i * 10 + j, (i + 1) % m * 10 + j, i * 10 + (j + 1) % 10], [i * 10 + (j + 1) % 10, (i + 1) % m * 10 + j, (i + 1) % m * 10 + (j + 1) % 10])]); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - M[0]) > 0 else f[:, ::-1]
    mesh(v, f, np.repeat(a / (2 * pi), 10), np.tile(.5 + .5 * np.cos(th), m), 'dream', bone)
    m2 = int(m * 1.25); a = np.linspace(0, 2 * pi, m2, endpoint=False); rd = np.cos(a)[:, None] * u + np.sin(a)[:, None] * w
    for k in range(2): p_ = winds * a + k * pi + seed; o = rc * (1.55 + .30 * np.sin(3 * a + seed + k)); tube(V(*c) + rd * (R + o * np.cos(p_))[:, None] + n_ * (o * np.sin(p_))[:, None], max(rc * .080, .0062) * (1 + .25 * np.sin(2 * a + k * 2.)), n_, 'thrd', bone, seg=4, closed=True)
    return lambda q, r=R: V(*c) + (u * np.cos(q) + w * np.sin(q)) * r, n_
RC0 = V(0, 1.00, -.05); RN = unit(V(0, .14, 1)); at0, n0 = dreamring(RC0, RN, .755, .056, 'ring0', 'spine', 150, 0., 3, 7)
for i in range(8):  # eight moons from new to full and back, set into the great ring like beads
    c = at0(i * pi / 4 + pi / 2, .755); ou = unit(c - RC0); si = np.cross(n0, ou); r_ = .076; lim = (0, 1, 1, 1, 1, -1, -1, -1)[(i + 4) % 8]; k = (0, .55, .0, -.55, -1., -.55, .0, .55)[(i + 4) % 8]; f_ = np.linspace(-pi / 2, pi / 2, 15)
    Rm = np.stack([si, n0, ou], 1); a_, q_ = np.linspace(-pi / 2, pi / 2, 9), np.arange(26) / 26 * 2 * pi; v = c + np.stack([np.outer(np.cos(a_), np.cos(q_)), np.outer(np.sin(a_), np.ones(26)) * .30, np.outer(np.cos(a_), np.sin(q_))], 2).reshape(-1, 3) * r_ @ Rm.T
    mesh(v, [q for x in range(8) for j in range(26) for q in ([x * 26 + j, (x + 1) * 26 + j, x * 26 + (j + 1) % 26], [x * 26 + (j + 1) % 26, (x + 1) * 26 + j, (x + 1) * 26 + (j + 1) % 26])], np.repeat((a_ / pi + .5), 26), .5, 'nmoon', 'ring0', out=lambda m_, c=c: m_ - c)
    tube([c + (ou * np.sin(q) + si * np.cos(q)) * r_ for q in np.linspace(0, 2 * pi, 30, endpoint=False)], .0076, n0, 'glim', 'ring0', seg=5, closed=True)
    if lim:
        for sd in (1, -1): g9 = [(np.cos(q) * lim * w_, np.sin(q)) for q in f_ for w_ in np.linspace(1., k, 5)]; v = np.array([c + (si * x + ou * y) * r_ * .97 + n0 * sd * r_ * (.30 * np.sqrt(max(0., 1 - min(1., (x * x + y * y) * .94))) + .035) for x, y in g9]); mesh(v, [q for x in range(14) for j in range(4) for q in ([x * 5 + j, (x + 1) * 5 + j, x * 5 + j + 1], [x * 5 + j + 1, (x + 1) * 5 + j, (x + 1) * 5 + j + 1])], .75, .5, 'glim', 'ring0', out=lambda m_, sd=sd: n0 * sd)
PTH = catmull([THR, THR + tx * .14, V(0, 2.02, 1.70), V(0, 2.15, 1.36), V(0, 2.13, .96)], 60); PTg = unit3(np.gradient(PTH, axis=0))
for i, (t, R, rc, par_) in enumerate(((.24, .092, .0135, 'trunk5'), (.58, .155, .0190, 'chest'), (.95, .250, .0260, 'chest'))): q = int(t * 59); dreamring(PTH[q], PTg[q], R, rc, f'ring{i+1}', par_, (56, 72, 96)[i], 1.3 * i + .7, 2, (3, 4, 5)[i])
# ------------------------------------------------------------------ pose: in the middle of a step, through the ring
BN = lambda: ({n: p for n, p, _ in b.bones}, {n: q for n, _, q in b.bones}); PAR, AT = BN(); Wd = {}
def world(n): return np.eye(3) if n is None else Wd[n] if n in Wd else world(PAR[n])
def where(n): p = PAR[n]; return AT[n] if p is None else where(p) + world(p) @ (AT[n] - AT[p])
def put(n, M): R = M @ world(PAR[n]).T; K.pose[n] = [float(np.arctan2(R[2, 1], R[2, 2])), float(np.arcsin(np.clip(-R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]; Wd[n] = M
def turn(n, up=0., yaw=0., roll=0.): put(n, rot(-up, yaw, roll))  # up: degrees nose-up (a leg swings forward) against the standing pose, in the world
def stand(leg, side_, a, z):
    """Swing the upper leg by a degrees and find the second angle that keeps the foot on the ground; the lower leg follows."""
    P = AT[leg + 'aR'], AT[leg + 'bR'], AT[leg + 'cR'], AT[leg + 'dR']; seg = [P[i + 1] - P[i] for i in range(3)]; y = lambda v, q: v[1] * np.cos(np.radians(q)) - v[2] * -np.sin(np.radians(q)) * -1
    best = min(((abs(sum(((rot(-q) @ s_)[1]) for s_, q in zip(seg, (a, t, t * z))) - sum(s_[1] for s_ in seg)), t) for t in np.linspace(-25, 25, 501)), key=lambda q: q[0] + abs(q[1]) * 1e-4)[1]
    for c, q in zip('abcd', (a, best, best * z, 0)): turn(leg + c + side_, q)
turn('hips', 0); turn('spine', 0, 2); turn('chest', 1, 4)
stand('b', 'R', -9, .4); stand('b', 'L', 8, .4); stand('f', 'L', -10, 0)
for q, a in (('faR', 26), ('fbR', -4), ('fcR', -34), ('fdR', -58)): turn(q, a)
HY = float(os.environ.get('HY', 16)); turn('neck', 3, HY * .35, 0); turn('neck1', 5, HY * .7, 0); turn('head', 4, HY, 0); turn('jaw', 2, HY, 0)
for i in range(6): put(f'trunk{i}', world('head'))
put('earR', world('head') @ rot(0, 10, 0)); put('earL', world('head') @ rot(-4, 16, 4)); turn('tail0', 0, -6); turn('tail1', 0, -12)

# ------------------------------------------------------------------ colour: the night and its cloud
def edge(d, w, s=.0016): return smooth(w + s, w - s, d)
ear_C, ear_R, ear_F = [catmull(q, 300) if np.ndim(q) > 1 else np.interp(np.linspace(0, 1, 300), np.linspace(0, 1, len(q)), q) for q in EAR]; ear_F = unit3(ear_F); eT = cKDTree(ear_C); eTn = unit3(np.gradient(ear_C, axis=0))
def earpos(A): d, j = eT.query(A, workers=-1); X = A - ear_C[j]; s = np.cross(eTn[j], ear_F[j]); return j / 299., (X * s).sum(1) / ear_R[j], (X * ear_F[j]).sum(1) / ear_R[j], d / ear_R[j], ear_F[j]
PC_, PR_ = np.array([q[0] for q in PUFF]), np.array([q[1] for q in PUFF])
@njit(parallel=True, fastmath=True)
def _incloud(A, C, R):
    o = np.empty(len(A), np.float32)
    for i in prange(len(A)):
        m = -9.
        for j in range(len(C)): m = max(m, 1 - math.sqrt(((A[i, 0] - C[j, 0]) / R[j, 0]) ** 2 + ((A[i, 1] - C[j, 1]) / R[j, 1]) ** 2 + ((A[i, 2] - C[j, 2]) / R[j, 2]) ** 2))
        o[i] = m
    return o
incloud = lambda A: np.maximum(smooth(-.085, -.030, _incloud(np.asarray(A, float), PC_, PR_)), smooth(-.255, -.30, A[:, 2]))
# the stripes and dots of the calf coat, in light: rows that run along the body, the neck and the trunk
DP, DR = [], []
def dash(p, d, l, r):
    q = onskin([p + d * l * (k - .5) for k in np.linspace(0, 1, 7)]) if l > 0 else onskin([p]); DP.extend(q); DR.extend(r * np.interp(np.linspace(0, 1, len(q)), [0, .5, 1], [.62, 1., .62]) if l > 0 else [r])
CC = catmull([V(0, .97, -.12), V(0, .97, .12), V(0, .98, .38), V(0, 1.06, .62), V(0, 1.18, .82), V(0, 1.29, .96)], 200); CT = unit3(np.gradient(CC, axis=0)); CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CC, axis=0), axis=1))]
for r_, a in enumerate((20, 45, 70, 95)):
    for i, s in enumerate(np.arange(.10 + .045 * (r_ % 2), CS[-1] - (.02, .05, .16, .34)[r_], .092)):
        j = int(np.searchsorted(CS, s)); j = min(j, 199); up_ = np.cross(CT[j], V(1, 0, 0)); p = K.hit(CC[j], up_ * np.cos(np.radians(a)) + V(1, 0, 0) * np.sin(np.radians(a)), .7)[0]; dash(p, CT[j], .050 if (i + r_) % 3 else 0, .0088 if (i + r_) % 3 else .0105)
for a, st in ((48, 6), (96, 9)):
    for i in range(st, 57, 5): up_ = np.cross(TT[i], V(1, 0, 0)); dash(TP[i] + (up_ * np.cos(np.radians(a)) + V(1, 0, 0) * np.sin(np.radians(a))) * TR[i], TT[i], .020 if a == 48 else 0, .0062 - .0030 * i / 57)
for t, y_ in ((.25, 0), (.55, 30), (.85, 0)):
    c = lerp(F[1], F[2], t)
    for a in range(0, 360, 60): d = V(np.sin(np.radians(a + y_)), 0, np.cos(np.radians(a + y_))); p = K.hit(c, d, .3)[0]; dash(p, V(0, 1, 0), .022, .0058)
DP, DR = np.array(DP), np.array(DR) * 1.20; dT = cKDTree(DP); LITE = lambda z: mix(hexc('#ff9ccb'), hexc('#93f7de'), smooth(.02, .62, z))
# ------------------------------------------------------------------ the coat: velvet in front, loose down of cloud behind
from fairykit import pelt
TPT, EAT = cKDTree(TP), cKDTree(EC_); hq = lambda P: K.hp(P)
def parts_(P):
    """How much a point belongs to the trunk, the head, the legs."""
    d, j = TPT.query(P); tr = (d < TR[j] * 1.5 + .01) * smooth(3., 9., j); q = hq(P); hd_ = np.maximum(smooth(-.22, -.08, q[:, 2] + .35 * q[:, 1]), tr); lg = smooth(.74, .60, P[:, 1]) * (P[:, 2] < .75); return tr, hd_, lg, j
def keep(P, N):
    d_, j = EAT.query(P); ear_ = (d_ < np.maximum(ER_[j], ER_.max() * .62 * (j > 14)) * 1.22 + .012) & (j > 1); q = P - EO; x, y = q @ eu / ez, q @ ev / ez; eye_ = (np.hypot(x / 1.52, (y + .02) / 1.14) < 1.) & (np.abs(q @ ed) < .09); mouth_ = (np.abs(P[:, 1] - K.my(P)) < .0075) & (np.linalg.norm(P - h(0, -.13, .20), axis=1) < .26) & (P[:, 2] > hc[2])
    return ~(ear_ | eye_ | mouth_ | (np.linalg.norm(P - TIP, axis=1) < .062)) & (P[:, 1] > .105) & (incloud(P) < .25)
def flow(P, N):
    tr, hd_, lg, j = parts_(P); tr, hd_, lg = tr[:, None], hd_[:, None], lg[:, None]; back = unit3(P - h(0, -.06, .50) + V(0, .02, 0)) + V(0, -.10, -.15); return (V(0, -.62, -.78) * (1 - lg) + V(0, -1., -.10) * lg) * (1 - hd_) + (back * (1 - tr) - TT[j] * tr) * hd_
def long_(P, N): tr, hd_, lg, j = parts_(P); return (.066 * (1 - lg) + .037 * lg) * (1 - hd_) + (lerp(.024, .042, smooth(.12, .42, np.linalg.norm(P - h(0, -.06, .36), axis=1))) * (1 - tr) + .025 * tr) * hd_
def gap_(P, N): tr, hd_, lg, j = parts_(P); d, k = dT.query(P); return np.where(d < DR[k] * 1.1, .0105, (.0236 * (1 - lg) + .0188 * lg) * (1 - hd_) + (.0145 * (1 - tr) + .0152 * tr) * hd_)
def tone_(P, N): d, k = dT.query(P); return np.where(d < DR[k] * 1.1, 'pelts', np.where(np.random.default_rng(5).random(len(P)) < .5, 'peltb', 'pelt'))
bn_ = lambda P, N: np.where(P[:, 2] > .95, 'head', 'chest')
PELT = pelt(K, (0, .10, -.32), (.42, 1.95, 2.10), keep, flow, long_, gap_, bn_, tone_, lift=.09, width=.145, sag=.04, sway=.13, n0=520000, m=3)
NODASH = [1.]
def m_dusk(A, N, q, P): return smooth(.42, -.16, A[:, 2] + .06 * (noise3(P, 4., 3) - .5)) * .92, mix(hexc('#5a3ab4'), hexc('#d070c4'), smooth(.12, -.14, A[:, 2])), 0.
def m_night(A, N, q, P): n1 = noise3(P + 3, 3.2, 3); return smooth(.45, .75, n1) * .55, '#3f34a0', 0.
def m_dash(A, N, q, P): d, j = dT.query(A, workers=-1); w = smooth(1.12, .82, d / DR[j]) * NODASH[0]; return w, LITE(A[:, 2]), .85
def m_dashglow(A, N, q, P): d, j = dT.query(A, workers=-1); return smooth(3.2, .8, d / DR[j]) * (.12 + .16 * NODASH[0]), LITE(A[:, 2]), .10
def m_earin(A, N, q, P): t, u, v, d, F_ = earpos(A); on = (d < 1.3) * smooth(.15, .30, t) * smooth(1.02, .90, np.abs(u)) * smooth(-.05, .25, (N * F_).sum(1)); return on, ramp(['#3a2f9a', '#b06cc8', '#ff9fc4', '#ffd6d0'], np.clip(np.abs(u) * .30 + .75 * t, 0, 1)), .16
def m_earedge(A, N, q, P): t, u, v, d, F_ = earpos(A); return (d < 1.4) * smooth(.80, .92, np.abs(u)) * smooth(.18, .30, t), mix(np.broadcast_to(hexc('#b79ae6'), (len(t), 3)), hexc('#fff0dc'), smooth(.2, .8, t)), .05
MK = [m_night, m_dusk, m_dashglow, m_dash, m_earin, m_earedge, K.m_head('#7a4fc8', (.115, -.075, .120), (.07, .06, .10), .45), K.m_head('#100e38', (.150, .040, .160), (.095, .075, .10), .5)]
K.coat('#17124e', '#231c72', '#3a2a90', 'fur', .012, .30, bellyw=.40, marks=MK, nose=None, mouthc='#100e38', tone=.12, gap=.20, rough=.86)
base_hard = K._hard
def hard(k, P, sv, N, ed_):
    """Rings: breath with soft light. Puffs and pillow: matt and round."""
    c, hm, r, e = base_hard(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1)
    z = i == K.pi['dream']
    if z.any(): u_ = .5 + .5 * np.sin(t[z] * 2 * pi * 2 + x[z] * 1.6); c[z] = mix(ramp(['#c07ae0', '#ff86bd', '#ffc4d4', '#fff0dc'], u_), hexc('#fff8ec'), .75 * smooth(.80, 1., np.abs(x[z] * 2 - 1))); e[z] = c[z] * (.42 + .30 * smooth(.6, 1., np.abs(x[z] * 2 - 1)))[:, None]
    z = i == K.pi['bell']
    if z.any(): tt = t[z]; f_ = .5 + .5 * np.cos(x[z] * 2 * pi * 6); c[z] = c[z] * (.88 + .16 * f_ * smooth(.2, .5, tt))[:, None]; e[z] = c[z] * (.04 + .22 * smooth(.35, .55, tt) + .62 * smooth(.62, .92, tt))[:, None]
    for nm in ('pelt', 'peltb'):
        z = i == K.pi[nm]
        if z.any(): NODASH[0] = 0.; tt = t[z]; g, _, _, e0 = skin(P[z] - N[z] * .003, N[z]); NODASH[0] = 1.; g = g * (1 if nm != 'peltb' else 1.16); c[z] = mix(g * (.62 + .55 * smooth(0, .55, tt))[:, None], g * .55 + hexc('#6a66e0') * .45, .62 * smooth(.45, 1., tt)); e[z] = e0 * .8; r[z] = .95
    z = i == K.pi['pelts']
    if z.any(): tt = t[z]; g = LITE(P[z][:, 2]); c[z] = mix(g * .75, mix(g, V(1, 1, 1), .35), smooth(.1, .9, tt)); e[z] = c[z] * (.55 + .35 * tt)[:, None]; r[z] = .95
    for nm in ('fluf', 'flufe'):
        z = i == K.pi[nm]
        if z.any(): tt = t[z]; g, _, _, e0 = skin(P[z] - N[z] * .012, N[z]); c[z] = mix(g * (.90 + .10 * tt)[:, None], ramp(['#c9a0e4', '#ffc9d6', '#fff3e4', '#fffdf6'], np.clip(.15 + .30 * (N[z][:, 1] * .5 + .5) + .55 * smooth(.30, 1.55, P[z][:, 1]), 0, 1)), .62 * smooth(.25, 1., tt)); e[z] = e0 * .7 + c[z] * (.07 * tt)[:, None]; r[z] = .95
    z = i == K.pi['nmoon']
    if z.any(): c[z] = mix(hexc('#1c1760'), hexc('#4a3fb0'), .5 + .5 * np.abs(N[z][:, 2])); e[z] = c[z] * .18
    z = i == K.pi['thrd']
    if z.any(): c[z] = ramp(['#fff0e2', '#9ff7e2', '#fff0e2', '#ffc6dc', '#fff0e2'], (t[z] * 2) % 1.); e[z] = c[z] * .92
    z = i == K.pi['lid']
    if z.any(): q_ = skin(P[z], N[z]); c[z] = mix(hexc('#0e0c30'), q_[0], smooth(.10, .26, t[z])); e[z] = q_[3] * smooth(.1, .3, t[z])[:, None]; r[z] = .50
    for q in ('glim', 'dewl'):
        z = i == K.pi[q]
        if z.any(): e[z] = c[z] * .95
    return c, hm, r, e
K._hard = hard
base_skin = K._skin
def cells(r, n0, seed):
    """Points spread evenly over the cloud, r apart: the middles of the small billows that are too fine for the sculpture."""
    g = np.random.default_rng(seed); lo, hi = PC_.min(0) - .30, PC_.max(0) + .30; lo[0] = 0; P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .05]
    for _ in range(6): P = P - grads(K.base, P) * field(K.base, P)[:, None]
    P = P[(P[:, 0] >= 0) & (np.abs(field(K.base, P)) < .003)]; T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r)] = True
    return cKDTree(np.vstack([P[kp], P[kp] * V(-1, 1, 1)]))
BR = (.062, .027); BC = [cells(r, n0, 21 + i) for i, (r, n0) in enumerate(zip(BR, (120000, 260000)))]
def skin(P, N):
    N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; c, hm, ro, e = base_skin(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; w = incloud(A); on = w > .002
    if on.any():
        ao = np.clip(field(K.base, A[on] + N[on] * .075) / .075, 0, 1); ao2 = np.clip(field(K.base, A[on] + N[on] * .028) / .028, 0, 1); up = np.clip(N[on][:, 1] * .5 + .5, 0, 1); f_ = np.clip(-.10 + .34 * up + .40 * ao + .14 * ao2 + .16 * smooth(.35, 1.55, P[on][:, 1]) + .06 * (noise3(P[on], 6., 3) - .5), 0, 1); cc = ramp(['#8068d0', '#c98be0', '#ff9fc6', '#ffd2cc', '#fff1e0', '#fffaf0'], f_); near = smooth(.30, .0, np.abs(A[on][:, 2] + .12)); cc = mix(cc, hexc('#ffa6cf'), near * .35); b1, b2 = [np.sqrt(np.clip(1 - (T_.query(P[on], workers=-1)[0] / (r * .92)) ** 2, 0, 1)) for T_, r in zip(BC, BR)]; cc = mix(cc, cc * V(.93, .74, .90), ((1 - b1) * .50 + (1 - b2) * .22)[:, None]); bh = BR[0] * .26 * b1 + BR[1] * .30 * b2
        wo = w[on][:, None]; c[on] = c[on] * (1 - wo) + cc * wo; e[on] = e[on] * (1 - wo) + (hexc('#ff8fc4') * (.26 * (1 - ao) ** 1.4 + .10 * near)[:, None] + cc * .05) * wo; hm[on] = hm[on] * (1 - w[on]) + bh * w[on]; ro[on] = ro[on] * (1 - w[on]) + .88 * w[on]
    d = THR0 - P; l_ = np.linalg.norm(d, axis=1); lit = np.clip((N * d).sum(1) / l_ * .7 + .3, 0, 1) * np.exp(-np.clip(l_ - .10, 0, None) / .22); ringl = np.exp(-((A[:, 2] + .05) / .13) ** 2) * (1 - w); return c, hm, ro, np.clip(e + hexc('#a8f5e0') * (lit * .16)[:, None] + hexc('#ff8fc4') * (ringl * .20)[:, None], 0, 1)
THR0 = THR + tx * .05
K._skin = skin; K.shade = (.44, .40, .74)
from wonder import wonder
wonder(K, colors=['#241f74', '#ff9fc4', '#fff0c4'], ends=[lambda A, N, q, P: (smooth(-.95, -1.32, A[:, 2]) * smooth(.9, 1.2, A[:, 1]), '#ffffff', 0.)], into='bubbles', power=tuple(float(q) for q in THR0), reach=.22, flow=['dream'], trace='stars')
if __name__ == '__main__': from fairykit import follow; follow(K); K.save(tris=45000)
