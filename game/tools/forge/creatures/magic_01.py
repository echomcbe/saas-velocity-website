"""MAGIC 1. Sphinx cat: NEFELYX, keeper of the twelve hours of the night.

One idea: the sacred temple cat of Egypt sat so long among the painted walls that the walls moved into her skin; now the statue breathes,
and the hours of the night stand in a ring behind her, because she guards them (the Great Cat of Ra fights the night serpent until dawn).
Real animal: the hairless sphynx: lean muscle, ribs, shoulder blades and folded skin. Exaggerated: the bat ears (heat leaves a desert body
through them). From life: the tall statue sit with folded haunches, the neck folds (gilded, like the striped cloth of a sphinx), the slit night eyes.
Ring: twelve hours. Eleven float in a halo round head and shoulders, biggest at midnight; the gap below is hers, she is the twelfth.
Shape motif: the lotus petal / almond. Big: ears. Medium: hours, collar petals, painted wing. Small: eyes, spine row, gem setting, claws.
Colour: 60 midnight violet (dark back, warm mauve belly), 30 old gold (gilded skin and horn, never chrome), 10 cyan moonlight, the only glow.
Power: the third eye on her forehead; it opens, the lotus of the twelve hours lights up on the ground under her, and gold dust and small temple things forget their
weight (Third Eye: the gem opens like an eye and draws a thin cyan line)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
import forge, math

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
GLOW = '#7a5ad0'
K = Beast('magic_01'); b = K.b; B = b.bone; H = K.H = 1.06
GOLD = '#e3a23a'
K.pal('petal', ['#8f5419', '#d08f2e', '#efbd55'], rim='#ffe09a', rib='#8a5015', rough=.60); K.pal('lapis', ['#1d1450', '#2b1f6e', '#43339a'], rim='#e6ae48', rimw=.24, rough=.60)
K.pal('seed', ['#9a5c1e', '#dfa038', '#f6cf74'], rough=.60); K.pal('bud', ['#4a3580', '#b57a2a', '#e8ae48', '#ffdc8e'], rough=.58); K.pal('hour', ['#a8661f', '#e2a43a', '#ffdc86', '#e2a43a', '#a8661f'], rough=.50); K.pal('hoop', ['#a8661f', '#ecb046', '#fbd880', '#ecb046', '#a8661f'], rough=.50); K.pal('gem', ['#12a0cc', '#3fe4f4', '#e2ffff'], glow=(.75, 1.), rough=.3); K.pal('lumen', ['#38d8f0', '#a8f8ff'], glow=.95, rough=.4); K.pal('glim', ['#f0b040', '#ffe6a0'], glow=.75, rough=.45); K.pal('star', ['#1897c4', '#4fdcee', '#c4fbff'], glow=(.30, .62), rough=.4); K.pal('claw', ['#8f5419', '#e8ab42', '#ffeab8']); K.pal('whisk', ['#cdb6e6', '#efe4fa'], rough=.6)

# ------------------------------------------------------------------ skeleton (standing) and lean muscles
HIP, SPI, CHE = V(0, 1.02, -.46), V(0, 1.04, -.10), V(0, 1.00, .22)
NK = [V(0, .99, .40), V(0, 1.114, .504), V(0, 1.222, .574)]; K.hc = hc = V(0, 1.366, .686); h = K.h
TL = [V(0, 1.06, -.60), V(0, 1.19, -.84), V(0, 1.27, -1.16), V(0, 1.30, -1.50), V(0, 1.30, -1.86), V(0, 1.32, -2.22), V(0, 1.37, -2.56)]; NT = 11; TC = catmull(TL, NT * 4 + 1); TR = PchipInterpolator([0, .10, .25, .50, .75, 1], [.104, .080, .062, .043, .029, .017])(np.linspace(0, 1, len(TC)))
F = [V(.105, .955, .375), V(.122, .640, .285), V(.112, .265, .365), V(.112, .095, .375)]; R_ = [V(.088, 1.00, -.46), V(.132, .690, -.20), V(.118, .345, -.62), V(.118, .085, -.52)]
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.12, -.12)); B('jaw', 'head', h(0, -.10, .02))
for i in range(NT): B(f'tail{i}', f'tail{i-1}' if i else 'hips', TC[i * 4])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, .98, .42, NK, NK[0], [TC[0], TC[8], TC[16], TC[24], TC[32], TC[-1]]
# trunk: deep keel of a chest, ribs, tucked loin, hip bones that show
b.ell('chest', [0, .890, .19], [.150, .205, .262], .08, rot(-8)); b.ell('chest', [0, .862, .372], [.098, .172, .120], .07); b.ell('chest', [.052, .868, .432], [.056, .108, .060], .035, rot(-14, 12, 0)); b.ell('chest', [0, .858, .438], [.052, .114, .052], .04, rot(-14))
b.cap('spine', [0, .955, .08], [0, .995, -.34], .122, .104, .10); b.ell('spine', [0, .895, -.05], [.106, .120, .20], .07); b.ell('hips', [0, .985, -.48], [.118, .138, .180], .08); b.ell('hips', [.055, .965, -.545], [.080, .122, .118], .06); b.ell('hips', [.066, 1.085, -.375], [.028, .026, .050], .035)
b.ell('chest', [.082, .985, .300], [.038, .150, .066], .030, rot(-24, 0, 12)); b.ell('chest', [.070, 1.085, .235], [.022, .040, .045], .035, rot(-24, 0, 14))
# neck: arched, tapering, with the long strap muscle from jaw to breastbone and a strong nape
b.chain(['chest', 'neck', 'neck1'], [V(0, .93, .30)] + NK, [.150, .118, .094, .088], .08); b.cap('neck1', NK[2], h(0, -.02, -.07), .088, .098, .06); b.cap('neck', V(.072, 1.02, .30), NK[2] + V(.030, .040, -.050), .058, .042, .05)
b.cap('neck', V(.026, .955, .485), lerp(NK[1], NK[2], .3) + V(.056, .0, .054), .033, .031, .016); b.cap('neck1', lerp(NK[1], NK[2], .3) + V(.056, .0, .054), h(.092, -.085, .010), .031, .036, .016)
for i in range(len(TC) - 1): b.cap(f'tail{min(NT - 1, i // 4)}', TC[i], TC[i + 1], TR[i], TR[i + 1], .06 if i < 3 else .003)
# foreleg: shoulder, triceps, elbow point, strong forearm, fine wrist
b.cap('faR', F[0], F[1], .050, .040, .04); b.ell('faR', lerp(F[0], F[1], .20) + V(.014, 0, .022), [.044, .100, .056], .025, align(F[1] - F[0])); b.ell('faR', lerp(F[0], F[1], .55) + V(.008, 0, -.036), [.038, .125, .046], .022, align(F[1] - F[0])); b.ell('fbR', F[1] + V(.002, .014, -.026), [.024, .030, .026], .018)
b.cap('fbR', F[1], F[2], .038, .0275, .03); b.ell('fbR', lerp(F[1], F[2], .22) + V(.010, 0, .010), [.0415, .105, .047], .018, align(F[2] - F[1])); b.ell('fbR', lerp(F[1], F[2], .26) + V(-.008, 0, -.014), [.034, .110, .038], .016, align(F[2] - F[1])); b.ell('fcR', F[2] + V(0, 0, .002), [.0300, .042, .0305], .025); b.ell('fcR', F[2] + V(.004, -.016, -.026), [.012, .018, .012], .014); b.cap('fcR', F[2], F[3], .0280, .0300, .025)
# hind leg: thigh in two muscles, knee cap, calf, heel tendon
FD = align(R_[1] - R_[0]); b.cap('baR', R_[0], R_[1], .080, .056, .05); b.ell('baR', lerp(R_[0], R_[1], .50) + FD @ V(.004, 0, 0) + V(0, .030, .028), [.066, .200, .092], .035, FD); b.ell('baR', lerp(R_[0], R_[1], .38) + V(.002, -.024, -.052), [.068, .195, .110], .045, align(R_[1] + V(0, .0, -.10) - R_[0])); b.ell('bbR', R_[1] + V(.002, .010, .022), [.038, .044, .036], .022)
b.cap('bbR', R_[1], R_[2] + V(0, .010, .006), .046, .025, .03); b.ell('bbR', lerp(R_[1], R_[2], .30) + V(.006, .018, -.028), [.040, .130, .048], .022, align(R_[2] - R_[1])); b.cap('bbR', lerp(R_[1], R_[2], .45) + V(0, .014, -.026), R_[2] + V(0, .016, -.020), .018, .014, .018); b.ell('bcR', R_[2] + V(0, .010, -.020), [.022, .034, .026], .014); b.cap('bcR', R_[2], R_[3], .029, .032, .025)
def paw(bone, j, k):  # long elegant toes, the 'monkey fingers' of the breed
    c = V(j[0], .046 * k, j[2] + .030 * k); b.cap(bone, V(j[0], max(j[1] - .01, .06), j[2]), c, .033 * k, .040 * k, .03); b.ell(bone, c, [.047 * k, .042 * k, .050 * k], .022)
    for i in range(4):
        a = (i - 1.5) / 1.5; p = c + V(a * .0385, .001, .034 - .014 * abs(a) ** 1.6) * k; q = p + V(a * .004, -.021, .029) * k; b.cap(bone, p, q, .0168 * k, .0182 * k, .004); K.claws.append((bone, q + V(a * .001, .003, .015) * k, V(a * .15, -.60, 1.), k))
paw('fdR', F[3], 1.16); paw('bdR', R_[3], 1.18)

# ------------------------------------------------------------------ head: broad cheekbones, short muzzle, whisker pads, strong small chin
c_, e_ = K._c, K._e; K.nz = .33
b.cap('neck1', NK[2] + V(0, .020, -.020), h(0, .015, -.150), .082, .112 * H, .09)
e_('head', (0, .025, -.065), (.168, .152, .200), .06); e_('head', (0, .066, .080), (.128, .086, .138), .06); c_('head', (0, .050, .170), (0, -.018, .282), .046, .029, .05)
e_('head', (0, -.070, .200), (.078, .052, .090), .045); e_('head', (.041, -.068, .262), (.045, .040, .052), .018); e_('head', (.0120, -.0215, .306), (.0150, .0110, .018), .008); e_('head', (0, -.0345, .305), (.0100, .0135, .017), .010)
c_('head', (.132, -.030, .150), (.176, -.012, .000), .034, .046, .045); e_('head', (.118, -.088, .030), (.056, .064, .105), .045)
b.cut('head', h(.118, -.092, .215), np.array([.040, .030, .055]) * H, .035 * H); b.cut('head', h(.160, .028, .262), np.array([.066, .042, .070]) * H, .030 * H); c_('head', (.036, .098, .196), (.138, .092, .092), .020, .013, .065)
e_('jaw', (0, -.124, .075), (.088, .040, .130), .05); c_('jaw', (0, -.128, .13), (0, -.124, .225), .046, .034, .04); e_('jaw', (0, -.126, .247), (.033, .032, .031), .018)
n0 = len(b.p); K.mouth(-.105, .145, .27, .0022, .145, 5., -.030); b.p[n0:] = [(*q[:-2], .0045 * H, q[-1]) for q in b.p[n0:]]; b.cut('head', h(0, -.066, .335), np.array([.0032, .026, .022]) * H, .008 * H)
b.cut('head', h(.0165, -.030, .334), np.array([.0075, .0055, .012]) * H, .005 * H, rot(0, -24, -28))
def ear(P, prof, w, n_dir, flat=.34, wall=.015, seg=43):
    """A huge lotus-petal ear: one thin hollow shell with folds inside."""
    C = catmull([h(*p) for p in P], seg); s = np.linspace(0, 1, seg); R = PchipInterpolator(prof[0], prof[1])(s) * w * H; f = []
    for i in range(seg): T = unit(C[min(seg - 1, i + 1)] - C[max(0, i - 1)]); f.append(unit(V(*n_dir) - T * np.dot(V(*n_dir), T)))
    for i in range(seg - 1): b.slab('head', C[i], C[i + 1], R[i], R[i + 1], f[i], flat, (.075 - .012 * i if i < 6 else .002) * H)
    for i in range(3, seg - 5):
        o0, o1 = R[i] * flat * .92, R[i + 1] * flat * .92; rm = (R[i] + R[i + 1]) / 2; ti = max(rm * flat * 1.92 - wall, .008); b.slab('head', C[i] + f[i] * o0, C[i + 1] + f[i] * o1, R[i] * .84, R[i + 1] * .84, f[i], ti / (rm * .84), .006 * H, -1)
    G = np.array(f); at_ = lambda M_, t: np.array([np.interp(t * (seg - 1), np.arange(seg), M_[:, k]) for k in range(3)])
    for u, t0, t1, r in ((-.36, .06, .56, .011), (.02, .05, .44, .012), (.38, .06, .50, .010)):  # folds that fan out of the ear canal
        L = []
        for t in np.linspace(t0, t1, 13): T = unit(at_(C, t + .02) - at_(C, t - .02)); g = unit(at_(G, t)); sd = np.cross(T, g); q = u * (.55 + .9 * t); rr = np.interp(t, s, R); L.append(at_(C, t) + sd * q * rr + g * (rr * flat * .92 - max(rr * flat * 1.92 - wall, .008) * np.sqrt(max(0, 1 - (q / .84) ** 2)) - .002))
        L = catmull(L, 25)
        q = r * np.sin(np.pi * np.linspace(.06, .97, 25) ** .8) ** .8
        for i in range(24): b.cap('head', L[i], L[i + 1], q[i], q[i + 1], .016)
    return C, R, np.array(f)
EAR = ear([(.132, .070, -.040), (.176, .200, -.055), (.236, .360, -.080), (.288, .505, -.090), (.322, .615, -.075)], ([0, .10, .28, .55, .80, .93, 1], [.80, .97, 1., .74, .40, .17, .02]), .150, (.36, .02, 1.))
# eyes: a cheek that carries the lower lid, a clean socket, and in it one smooth eyeball that the painted eye lies on
EA, EL, EZ, ET = V(.114, .034, .190), (.56, .10, .82), .074, 4.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_)
c_('head', (.062, -.054, .222), (.142, -.042, .148), .038, .036, .035)
ez = EZ * H; pf = h(*EA) - ed * .012 * H; b.slab('head', pf - ed * .016 * H, pf + ed * .22 * H, 1.34 * ez, 1.34 * ez, ev, .57, .026 * H, -1); b.ell('head', pf - ed * .07 * H, [1.5 * ez, .98 * ez, .07 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.08, -.30), (-.66, .12), (-.08, .42), (.48, .50), (1.14, .42), (.92, .02), (.46, -.33), (-.12, -.51), (-.72, -.46)]
BALL = lambda x, y: (-.082 + .07 * np.sqrt(np.clip(1 - (x / 1.5) ** 2 - (y / .98) ** 2, .02, 1))) * H  # depth of the eyeball under the eye plane
on_eye = lambda x, y: h(*EA) + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .085, [.0020, .0065, .0105, .0110, .0095, .0060, .0020]), ([ALM[4], *ALM[5:], ALM[0]], .115, [.0018, .0040, .0055, .0058, .0050, .0035, .0018])):  # lids: thin at the corners, full in the middle
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 17)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 7), rad) * H
    for i in range(16): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .007 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET, lid=0, paint=dict(top='#0a6f9e', low='#74fbef', pupil='#0a0620', lash='#0b0620', slit=.17, tall=.58, iris=(.06, .00, .62), edge=.13, glow=.62))
def ec(x, y): q = EA + (eu * x + ev * y) * EZ; return float(np.degrees(np.arctan2(q[0], q[2] - .05))), float(q[1])  # eye coordinates to head angle and height
def seat_eyes(iris, one, S=512, base=K._eyes):
    """Lay the eye picture on the bare eyeball, so its outline and pupil stay true; the sculpted lids overlap it."""
    d = base(iris, one, S); n = len(d['v']) // 2; X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37)); v = on_eye(X.ravel(), Y.ravel()) + ed * .0026; N = np.cross(np.gradient(v.reshape(37, 49, 3), axis=1), np.gradient(v.reshape(37, 49, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[n // 2] @ ed > 0 else -N
    d['v'], d['n'] = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([N, N * V(-1, 1, 1)]); d['rough'] = .5; return d
K._eyes = seat_eyes
K.nline = catmull([V(0, .93, .30)] + NK + [hc], 80); K.freeze()

# ------------------------------------------------------------------ softer skin over big bends (the sit folds the hind legs a lot)
@njit(parallel=True, fastmath=True)
def _soft(A, P, nb, side):
    W = np.zeros((P.shape[0], nb), np.float32)
    for q in prange(P.shape[0]):
        m = np.full(nb, 1e3)
        for i in range(A.shape[0]):
            if A[i, 21] < 0 or (A[i, 0] > 1.5 and A[i, 14] > .5): continue  # petals borrow the weights of the skin they grow from
            r = side[int(A[i, 1]), 0 if P[q, 0] < 0 else 1]; e = kit_prim(A, i, abs(P[q, 0]), P[q, 1], P[q, 2]); m[r] = min(m[r], e)
        mm = m.min(); t = 0.; wd = .032
        for k in range(nb): w = np.exp(-(m[k] - mm) / wd) if m[k] < 1e2 else 0.; W[q, k] = w; t += w
        for k in range(nb): W[q, k] /= t
    return W
kit.skin = _soft

# ------------------------------------------------------------------ pose: a real cat's sit, solved so that rump, hind feet and both fore paws rest on the floor
BN = lambda: ({n: p for n, p, _ in b.bones}, {n: q for n, _, q in b.bones}); PAR, AT = BN(); Wd = {}
def world(n): return np.eye(3) if n is None else Wd[n] if n in Wd else world(PAR[n])
def where(n): p = PAR[n]; return AT[n] if p is None else where(p) + world(p) @ (AT[n] - AT[p])
def put(n, M): R = M @ world(PAR[n]).T; K.pose[n] = [float(np.arctan2(R[2, 1], R[2, 2])), float(np.arcsin(np.clip(-R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]; Wd[n] = M
def turn(n, up=0., yaw=0., roll=0.): put(n, rot(-up, yaw, roll))  # up: degrees nose-up against the standing pose, in the world
def between(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s = np.linalg.norm(v); d = np.dot(a, c); X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - d) / (s * s)) if s > 1e-6 else np.eye(3)
nm_ = [q[0] for q in b.bones]; ix = {q: i for i, q in enumerate(nm_)}; pr_ = lambda q, c: ix[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in ix else ix[q]; Pv, _ = polygonise(b.arrays(), V(-.5, -.05, -1.), V(.5, 1.3, .6), .020); Pw = _soft(b.arrays(), Pv.astype(float), len(nm_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in nm_]))
def low(*names):
    """Lowest point of these parts in the pose."""
    m = Pw[:, [ix[n] for n in names]].sum(1) > .55; o = np.zeros((m.sum(), 3))
    for i, n in enumerate(nm_):
        w = Pw[m][:, i:i + 1]
        if w.max() > .003: o += w * ((Pv[m] - AT[n]) @ world(n).T + where(n))
    return o[:, 1].min()
trunk, thigh, toe = 56., 74., [16., 22.]
for it in range(14):
    turn('hips', trunk - 5); turn('spine', trunk + 4); turn('chest', trunk - 12, 2)
    for c in 'LR': turn('ba' + c, thigh, 0); turn('bb' + c, -17); turn('bc' + c, 69); turn('bd' + c, 0)
    for c, a in zip('RL', toe): turn('fa' + c, a); turn('fb' + c, -10 if c == 'R' else -5); turn('fc' + c, 0 if c == 'R' else 3); turn('fd' + c, 0)
    gy = low('bdR'); thigh += np.clip((low('hips', 'tail0') - gy) * 130, -6, 6); trunk += np.clip((gy - low('fdR')) * 60, -5, 5); toe[1] += np.clip((low('fdL') - low('fdR')) * -120, -5, 5) if it > 6 else 0
print('sit: trunk %.1f thigh %.1f' % (trunk, thigh), 'floor', *[f'{n} {low(n) - gy:.3f}' for n in ('fdR', 'fdL', 'bdR', 'bcR', 'hips')], 'left arm', round(toe[1], 1))
turn('neck', 31, 5); turn('neck1', 15, 13); turn('head', -3, 27, -4); turn('jaw', -3, 27, -4)
bz = where('tail0'); TG = catmull([bz, bz + V(.03, -.03, -.13), V(.17, gy + .072, bz[2] - .26), V(.42, gy + .056, bz[2] - .27), V(.67, gy + .084, bz[2] - .17), V(.84, gy + .28, bz[2] - .10), V(.82, gy + .54, bz[2] - .10), V(.70, gy + .78, bz[2] - .10), V(.71, gy + 1.02, bz[2] - .08), V(.86, gy + 1.17, bz[2] - .05)], 500); ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TG, axis=0), axis=1))]; lb = [np.linalg.norm(TC[i * 4 + 4] - TC[i * 4]) for i in range(NT)]; s0 = 0; print('tail root', (bz - V(0, gy, 0)).round(3), 'curve', round(ln[-1], 2), 'tail', round(sum(lb), 2)); g_ = ln[-1] / sum(lb)
for i in range(NT): q0, q1 = [V(*[np.interp(s * g_, ln, TG[:, k]) for k in range(3)]) for s in (s0, s0 + lb[i])]; s0 += lb[i]; W0 = world(PAR[f'tail{i}']); put(f'tail{i}', between(W0 @ (TC[i * 4 + 4] - TC[i * 4]), q1 - q0) @ W0)

# ------------------------------------------------------------------ bones and sinews under thin skin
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
def cord(bone, pts, r, up=.45, k=.022):
    """A raised rib, tendon or bone edge that follows the skin."""
    C = catmull(onskin(pts), 11); N = grads(K.base, C); q = np.interp(np.linspace(0, 1, 11), [0, .3, .7, 1], [.45, 1, 1, .35]) * r; C = C - N * (q * (1 - up))[:, None]
    for i in range(10): b.cap(bone, C[i], C[i + 1], q[i], q[i + 1], k)
for i in range(6): z = .225 - .062 * i; cord('chest' if i < 4 else 'spine', [K.hit(V(0, .93, z - .07 * (a - 1.)), V(np.sin(a), np.cos(a), 0))[0] for a in np.linspace(1.05, 2.15 - .05 * i, 6)], .0130, .22)
cord('chest', [(.075, 1.09, .24), (.105, .99, .30), (.125, .90, .36)], .015, .4); cord('fbR', [(.140, .56, .32), (.130, .42, .36), (.118, .30, .39)], .009, .45, .014); cord('bcR', [(.118, .31, -.58), (.118, .20, -.53), (.118, .11, -.49)], .009, .45, .014); cord('hips', [(.05, 1.12, -.36), (.10, 1.05, -.40), (.12, .97, -.46)], .012, .35)
K.freeze()
PW = PchipInterpolator([0, .18, .46, .76, .92, 1], [.66, .90, 1., .68, .30, .02]); PX = np.array([-1.04, -1., -.72, -.36, 0, .36, .72, 1., 1.04])
def hug(p, d, L_, w, bone, pal, h0=.0025, h1=.0120, rib=.0016, lap=1., m=13):
    """One lotus petal grown out of the skin: a thin domed shell that follows every curve below it, tucked in at its edges, free only at the tip."""
    ts = 1 - (1 - np.linspace(0, 1, m)) ** 1.35; mid = abs(p[0]) < 1e-6; y = V(*d); x = np.asarray(p, float); C, D, N = [], [], []; a = 0.
    for t in ts:
        x, y, n = walk(x, y, (t - a) * L_, .008); a = t
        if mid: x, y, n = x * V(0, 1, 1), unit(y * V(0, 1, 1)), unit(n * V(0, 1, 1))
        C.append(x); D.append(y); N.append(n)
    C, D, N = map(np.array, (C, D, N)); S = np.cross(D, N); W = PW(ts) * w; Q = (C[:, None] + S[:, None] * (W[:, None] * PX[None])[..., None]).reshape(-1, 3)
    for _ in range(4): Q = Q - grads(K.base, Q) * field(K.base, Q)[:, None]
    G = grads(K.base, Q); B_ = np.stack([PX * 0 + 1, PX, PX ** 2], 1); B_ = B_ @ np.linalg.pinv(B_)  # iron out creases of the skin below: every petal is one clean curve across
    def iron(q): q = np.einsum('ab,tbk->tak', B_, q.reshape(m, 9, 3)); q[1:-1] = q[1:-1] * .5 + (q[:-2] + q[2:]) * .25; return q.reshape(-1, 3)
    Q, G = iron(Q), unit3(iron(G)); T, X = np.repeat(ts, 9), np.tile(PX, m); ax_ = np.abs(X); lift = lerp(h0, h1, smooth(0, .9, T) ** lap); hh = lift * (1 - .22 * ax_ ** 2) + rib * np.exp(-(X / .16) ** 2) * smooth(1., .8, T); hh = np.where(ax_ > 1.01, -.004, hh); Q = Q + G * hh[:, None]; e = Q[-9:] + D[-1] * .003 - N[-1] * (h1 + .006); Q = np.vstack([Q, e]); T = np.r_[T, np.ones(9)]; ax_ = np.r_[ax_, np.ones(9)]; f = []
    for i in range(m):
        for j in range(8): a, c = i * 9 + j, (i + 1) * 9 + j; f += [[a, a + 1, c], [a + 1, c + 1, c]]
    f = np.array(f); q = Q[f[m * 4]]; f = f if np.dot(np.cross(q[1] - q[0], q[2] - q[0]), N[m // 2]) > 0 else f[:, ::-1]; K.parts.append(((Q, f, np.c_[np.clip(T, 0, 1) + 2 * K.T(pal), np.clip(ax_, 0, 1)]), 8, bone, not mid))
SOFT = ('seed', 'lapis', 'petal')
def softw(v): sd = np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in nm_]); return np.c_[_soft(K.base, np.asarray(v, float), len(nm_), sd), np.zeros((len(v), len(b.bones) - len(nm_)), np.float32)]
K.softw = lambda v, sl: softw(v) if list(K.pi)[int(np.floor(np.asarray(sl).ravel()[0] / 2 + 1e-4))] in SOFT else None
class SoftMesh(kit.Mesh):
    def add(s, v, f, mat, sl=None, w=None): q = K.softw(v, sl) if mat == 8 else None; super().add(v, f, mat, sl, w if q is None else q)
kit.Mesh = SoftMesh
# the broad collar: five rows of lotus petals that lie on neck, chest and shoulders and grow towards the breast
ax = unit(V(0, .78, .62)); ub = V(0, ax[2], -ax[1]); C0 = NK[0] + ax * .100; NC = 12
for s_, L_, fill, h1, pal, off in [(.000, .056, .54, .0150, 'seed', .5), (.036, .090, .57, .0135, 'lapis', 0.), (.096, .100, .57, .0120, 'lapis', .5), (.160, .135, .54, .0105, 'petal', 0.)][::-1]:
    row = []
    for i in range(NC):
        a = np.pi * (i + off) / (NC - 1)
        if a > np.pi + .01: continue
        g = smooth(.3, 2.9, a); k = lerp(.62, 1.12, g); rd = ub * np.cos(a) + V(np.sin(a), 0, 0)
        if np.sin(a) < .03: rd[0] = 0
        p, n = K.hit(C0, rd); p, d, n = walk(p, -ax + rd * .4, s_ * k); mid = walk(p, d, L_ * k * .4)[0]
        if np.sin(a) < .03: p[0] = d[0] = mid[0] = 0
        elif g > .5: d = unit(d + V((.05 if off else .26) * smooth(.5, 1., g), 0, 0)); mid = walk(p, d, L_ * k * .4)[0]  # the breast petals fan out instead of leaning into each other
        row.append((p, d, k, mid))
    X = np.array([q[3] for q in row]); X = np.vstack([X[0] * V(-1, 1, 1) if off else X[1] * V(-1, 1, 1), X, X[-1] * V(-1, 1, 1) if off else X[-2] * V(-1, 1, 1)]); gap = np.linalg.norm(np.diff(X, axis=0), axis=1)
    for i, (p, d, k, _) in enumerate(row): hug(p, d, L_ * k, (gap[i] + gap[i + 1]) / 2 * fill, 'chest', pal, .0025 + .0022 * (i % 2), h1 + .0030 * (i % 2))
# spine: a calm row of small petals from collar to tail
SP = catmull([V(0, .98, .10), SPI, HIP + V(0, 0, -.06), TC[1]], 60)
def posed(v): w = softw(v); return sum(w[:, i:i + 1] * ((v - AT[n]) @ world(n).T + where(n)) for i, n in enumerate(BN()[0]))
SP = catmull([V(0, .98, .10), SPI, HIP + V(0, 0, -.06), TC[1]], 601)
def back(j): T = unit(SP[j + 5] - SP[max(0, j - 5)]); u = unit(np.cross(T, V(1, 0, 0))); p, n = K.hit(SP[j], u if u[1] > 0 else -u, .4); return p * V(0, 1, 1)
RK = np.interp(range(9), [0, 3, 8], [.8, 1.10, .60]); BI = np.arange(0, 471, 5); BK = posed(np.array([back(j) for j in BI])); BL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(BK, axis=0), axis=1))]; RS = np.r_[0, np.cumsum((RK[1:] + RK[:-1]) / 2)]; RS *= BL[-1] / RS[-1]; RJ = np.round(np.interp(RS, BL, BI)).astype(int); print('spine row', RJ, 'steps cm', np.round(np.diff(np.interp(RJ, BI, BL)) * 100, 1))
for i in range(9):
    j = int(RJ[i]); T = unit(SP[j + 5] - SP[max(0, j - 5)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; p, n = K.hit(SP[j], u, .4); p[0] = 0; k = np.interp(i, [0, 3, 8], [.8, 1.10, .60]); z = SP[j][2]; hug(p, T, .105 * k, .028 * k, 'chest' if z > .06 else 'spine' if z > -.28 else 'hips' if z > -.60 else 'tail0' if z > -.70 else 'tail1', 'petal', .003, .018)
# tail tip: the skin opens into a lotus bud, two long petals make the crescent
tp, tt = TC[-1], unit(TC[-1] - TC[-3]); tu = unit(np.cross(tt, V(1, 0, 0))); TB = f'tail{NT-1}'
K.hard2([tp - tt * .050 + V(.002, 0, 0), tp + tt * .012 + V(.026, 0, 0), tp + tt * .090 + V(.070, 0, 0), tp + tt * .180 + V(.074, 0, 0), tp + tt * .262 + V(.036, 0, 0)], [.012, .022, .0255, .0165, .0006], 'bud', TB, True, n=28, seg=14, up=(1, 0, .001), flat=.62)
for sg in (1, -1): K.hard2([tp - tt * .045 + tu * sg * .002, tp + tt * .010 + tu * sg * .022, tp + tt * .060 + tu * sg * .046, tp + tt * .112 + tu * sg * .044], [.012, .021, .018, .0006], 'bud', TB, False, n=20, seg=14, up=(1, 0, .001), flat=1.)
K.ball(tp + tt * .098, .040, 'star', TB, False); K.claw(.26)

# ------------------------------------------------------------------ face jewels
def sk(az, y, zc=.05):
    """Skin point on the head seen from azimuth az (0 front, 90 side) at height y (head units)."""
    a = np.radians(az); d = V(np.sin(a), 0, np.cos(a)); t = np.linspace(.75, 0, 1100) * H; f = field(K.base, h(0, y, zc) + d * t[:, None]); return h(0, y, zc) + d * t[np.argmax(f < 0)]
gp = sk(0, .122); gn = unit(grads(K.base, gp[None])[0] * V(0, 1, 1)); gu = unit(V(0, 1, 0) - gn * gn[1]); GR = np.stack([V(1, 0, 0), gu, gn], 1)
K.ball(gp + gn * .003, 1., 'gem', 'head', False, sq=(.023, .038, .017), R=GR)
for a, L_, w_ in ((0, .120, .0150), (36, .096, .0135), (74, .070, .0115), (118, .050, .0100), (180, .074, .0105)): r = np.radians(a); d = gu * np.cos(r) + V(np.sin(r) if a % 180 else 0, 0, 0); hug(onskin([gp + d * .019 * (1.5 if a % 180 == 0 else 1.1)])[0] * (V(0, 1, 1) if a % 180 == 0 else 1), d, L_, w_, 'head', 'petal', .003, .010, .0012)
for i, (x, y, z, dy, L_) in enumerate(((.058, -.058, .292, .10, .30), (.066, -.070, .284, -.06, .32), (.062, -.082, .284, -.24, .27))): p, n = K.hit(h(x * .6, y, z - .06), V(.8, 0, .6), .3); d = unit(V(1., dy, .18)); K.hard2([p - n * .004, p + d * L_ * .33 * H * .7, p + d * L_ * .7 * H * .7 - V(0, .012, .02), p + d * L_ * H * .7 - V(0, .045, .06)], [.0022, .0020, .0014, .0004], 'whisk', 'head', n=12, seg=5)

# ------------------------------------------------------------------ the ring: eleven hours float in a halo behind head and shoulders
def seg(c, u, w, R0, a0, a1, r, pal, bone, mirror, flat=.40, lean=.72):
    """One hour: a slim gold crescent, thick in the middle, lying on a circle of radius R0 in the plane u, w."""
    t = np.linspace(0, 1, 11); q = lerp(a0, a1, t); rr = r * np.clip(np.sin(np.pi * t), .015, 1) ** .8; P = [c + (u * np.cos(x) + w * np.sin(x)) * (R0 + y * lean) for x, y in zip(q, rr)]; K.hard2(P, rr, pal, bone, mirror, n=26, seg=12, up=u * np.cos((a0 + a1) / 2) + w * np.sin((a0 + a1) / 2), flat=flat)
HZ = float(os.environ.get('HZ', -.095)); RH = .505; tilt = np.radians(10); aim_ = np.radians(16); Wn = world('neck'); want = where('neck') + V(-.012, .395, HZ); HC = NK[0] + Wn.T @ (want - where('neck')); HC[0] = 0; hn = unit(V(0, np.sin(tilt), np.cos(tilt))); hu = unit(V(0, np.cos(tilt), -np.sin(tilt))); B('hours', 'neck', HC); PAR, AT = BN()
for i in range(6):
    a = np.pi * i / 6; k = lerp(1., .56, i / 5); w = .5236 * .435; seg(HC, hu, V(1, 0, 0), RH, a - w, a + w, .041 * k, 'hour', 'hours', i > 0)
    if i < 5: a += .2618; K.ball(HC + (hu * np.cos(a) + V(np.sin(a), 0, 0)) * (RH + .010), (.0205, .0125, .0170, .0285, .0110)[i], 'star', 'hours', True)
put('hours', rot(0, np.degrees(aim_), 0)); q_ = np.linspace(0, 2.62, 80); RP = np.vstack([HC + hu * np.cos(x) * (RH + .02) + V(np.sin(x) * sg, 0, 0) * (RH + .02) for x in q_ for sg in (1, -1)]).reshape(-1, 3); RW = where('hours') + (RP - HC) @ world('hours').T
for n in ('head', 'chest'): d_ = field(K.base, AT[n] + (RW - where(n)) @ world(n)) - .035; d_ = d_ if n == 'chest' else d_[RW[:, 1] > where('head')[1] + .05]; print('halo clears', n, round(float(d_.min()), 3))
for i, (j, r0, r1) in enumerate(((27, .086, .0120), (32, .073, .0106), (37, .061, .0093))): T = unit(TC[j + 1] - TC[j - 1]); B(f'ring{i}', f'tail{j // 4}', TC[j]); K.ringof(TC[j], r0, r1, 'hoop', f'ring{i}', axis=T, a0=-90, a1=270, thick=[.30, 1., .30], n=48)
# ------------------------------------------------------------------ her power: the lotus of the hours lies as light under her; dust and small temple things float
LC = V(0, .006, -.10); B('ring3', 'root', LC); B('veil0', 'root', V(0, .3, -.05)); on_g = lambda a, r_: LC + V(np.sin(a), 0, np.cos(a)) * r_
def strip(P, th, pal, bone, closed=False, seg_=5):
    """A thin line of light, thinner towards its ends."""
    P = np.asarray(P, float); m = len(P); T = unit3(np.roll(P, -1, 0) - np.roll(P, 1, 0)) if closed else unit3(np.gradient(P, axis=0)); U = np.tile(V(0, 1, 0), (m, 1)); W_ = np.cross(T, U); q = np.arange(seg_) / seg_ * 2 * np.pi; k = np.ones(m) if closed else 1 - .75 * np.abs(np.linspace(-1, 1, m)) ** 4
    v = (P[:, None] + (U[:, None] * np.cos(q)[None, :, None] * .6 + W_[:, None] * np.sin(q)[None, :, None]) * (th * k)[:, None, None]).reshape(-1, 3); f = np.array([z for i in range(m if closed else m - 1) for j in range(seg_) for z in ([i * seg_ + j, (i + 1) % m * seg_ + j, i * seg_ + (j + 1) % seg_], [i * seg_ + (j + 1) % seg_, (i + 1) % m * seg_ + j, (i + 1) % m * seg_ + (j + 1) % seg_])]); e = v[f[2]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - P[:2].mean(0)) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T(pal), np.full(len(v), .5)]), 8, bone, False))
def grain(c, r_, pal, bone): n, m = 5, 6; a, q = np.linspace(-np.pi / 2, np.pi / 2, n), np.arange(m) / m * 2 * np.pi; v = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3) * r_ + V(*c); f = [z for i in range(n - 1) for j in range(m) for z in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]; K.parts.append(((v, np.array(f), np.c_[np.full(len(v), .7) + 2 * K.T(pal), np.full(len(v), .5)]), 8, bone, False))
for r_, th, pal, n in ((.690, .0070, 'glim', 84), (.664, .0030, 'lumen', 84), (.405, .0045, 'glim', 60)): strip([on_g(a, r_) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)], th, pal, 'ring3', True)
for i in range(12):
    a0 = 2 * np.pi * i / 12
    for sg in (1, -1): strip([on_g(a0 + sg * da, r_) for da, r_ in zip(np.interp(np.linspace(0, 1, 12), [0, .25, .5, .8, 1], [.05, .175, .20, .085, 0.]), np.linspace(.415, .652, 12))], .0052, 'lumen', 'ring3')
    strip([on_g(a0, r_) for r_ in np.linspace(.45, .585, 5)], .0040, 'glim', 'ring3'); grain(on_g(a0 + np.pi / 12, .628), .0100, 'lumen', 'ring3'); grain(on_g(a0, .375), .0065, 'glim', 'ring3')
rl = np.random.default_rng(12)
for i in range(34): a, k = rl.uniform(0, 2 * np.pi), rl.uniform(0, 1); grain(V(0, .04 + .95 * k ** 1.4, -.08) + V(np.sin(a), 0, np.cos(a)) * rl.uniform(.36, .66) * (1 - .25 * k), rl.uniform(.0038, .0085) * (1 - .35 * k), 'glim' if i % 4 else 'lumen', 'veil0')
O1, O2, O3 = V(-.56, .56, .26), V(-.42, .22, .56), V(.50, .36, .46)
B('orb0', 'root', O1); K.ringof(O1, .058, .0085, 'hoop', 'orb0', axis=unit(V(.45, .75, .5)), a0=-90, a1=270, thick=[.5, 1., .5], n=40); K.ball(O1 + V(.003, .004, .0), .0125, 'star', 'orb0', False)
B('orb1', 'root', O2); du = unit(V(.30, 1., .10)); e1 = unit(np.cross(du, V(0, 0, 1))); e2 = np.cross(du, e1); K.ball(O2 + du * .050, .020, 'star', 'orb1', False)   # a lotus bud that opens in the air
for n_, L_, sp, w_ in ((6, .100, .034, .0150), (6, .078, .052, .0130)):
    for i in range(n_): a = 2 * np.pi * (i + (.5 if L_ < .09 else 0)) / n_; o = e1 * np.cos(a) + e2 * np.sin(a); K.hard2([O2 + o * .006, O2 + du * L_ * .35 + o * sp * .85, O2 + du * L_ * .75 + o * sp, O2 + du * L_ + o * sp * 1.12], [w_ * .5, w_, w_ * .75, .0012], 'petal' if L_ > .09 else 'bud', 'orb1', n=9, seg=6, up=o, flat=.28)
B('orb2', 'root', O3); da = unit(V(-.25, 1., .15)); K.ball(O3, 1., 'gem', 'orb2', False, sq=(.026, .046, .026), R=np.stack([unit(np.cross(da, V(0, 0, 1))), da, np.cross(unit(np.cross(da, V(0, 0, 1))), da)], 1)); K.ringof(O3, .0275, .0045, 'hoop', 'orb2', axis=da, a0=-90, a1=270, thick=[1., 1., 1.], n=26)

# ------------------------------------------------------------------ skin art
def edge(d, w, s=.0018): return smooth(w + s, w - s, d)
TT = np.linspace(0, 1, 200); PRF = (1 - (1 - TT) ** 2.2 * .55) * np.sqrt(np.clip(1 - np.clip((TT - .55) / .45, 0, 1) ** 2, 0, 1)); PRG = np.gradient(PRF) * 199
def petals(z, y, spec):
    """Draw overlapping painted feathers in a flat picture (z, y). Returns gold line, fill 0..1, position along the top feather."""
    line, fill, sh = np.zeros(len(z)), np.zeros(len(z)), np.zeros(len(z))
    for (rz, ry), ang, L_, W, bd, lw in spec:
        r = np.radians(ang); dz, dy = np.cos(r), np.sin(r); X, Y = z - rz, y - ry; s = (X * dz + Y * dy) / L_; u = -X * dy + Y * dz - bd * L_ * s * s; ok = (s > 0) & (s < 1.02); t = np.clip(s, 1e-4, 1); pr = W * np.interp(t, TT, PRF); sl = W / L_ * np.interp(t, TT, PRG); d = (pr - np.abs(u)) / np.sqrt(1 + np.clip(sl, -6, 6) ** 2); ins = ok * smooth(-.0015, .0015, d)
        ln = np.maximum(edge(np.abs(d), lw), edge(np.abs(u), lw * .55) * smooth(.86, .70, t)) * ok * (d > -lw - .002); line = np.maximum(line * (1 - ins), ln); fill = np.maximum(fill * (1 - ins), ins); sh = np.where(ins > .5, t, sh)
    return line, fill, sh
arm = catmull([V(.300, .955, 0), V(.18, 1.045, 0), V(.00, 1.070, 0), V(-.20, 1.075, 0)], 60)
def fan(n, t0, t1, a0, a1, L0, L1, w0, w1, lw): return [((arm[int(np.clip(t, 0, 1) * 59)][0], arm[int(np.clip(t, 0, 1) * 59)][1]), a, l, w, .10, lw) for t, a, l, w in zip(np.linspace(t0, t1, n), np.linspace(a0, a1, n), np.linspace(L0, L1, n), np.linspace(w0, w1, n))][::-1]
WING = fan(6, .18, 1., 250, 188, .27, .40, .038, .044, .0030) + fan(6, .10, .95, 253, 197, .165, .235, .033, .038, .0029) + fan(7, .04, .96, 256, 204, .080, .110, .024, .028, .0027)
def wing(A, N):
    if getattr(K, 'wc', None) is None or len(K.wc[0]) != len(A):
        m = (A[:, 2] < .36) & (A[:, 2] > -.66) & (A[:, 1] > .62) & (N[:, 0] > .12) & (A[:, 0] > .045); o = np.zeros((3, len(A)))
        if m.any(): q = petals(A[m, 2], A[m, 1], WING); fd = smooth(.12, .34, N[m, 0]); o[:, m] = q[0] * fd, q[1] * fd, q[2]
        K.wc = o
    return K.wc
def m_wing(A, N, q, P): l, f, s = wing(A, N); return f * .80, mix(hexc('#22174f'), hexc('#5b4796'), s), 0.
def m_wingline(A, N, q, P): return wing(A, N)[0], GOLD, 0.
NT_ = cKDTree(K.nline); NTAN = unit3(np.gradient(K.nline, axis=0))
def neckpos(A): d, j = NT_.query(A, workers=-1); T = NTAN[j]; X = A - K.nline[j]; X = X - (X * T).sum(1, keepdims=True) * T; U = np.stack([np.zeros(len(T)), T[:, 2], -T[:, 1]], 1); return j / 79., np.arctan2(np.abs(X[:, 0]), (X * U).sum(1)), np.linalg.norm(X, axis=1)
def folds(A, q):
    """Neck folds: number, distance to the fold line in metres, angle from the nape."""
    t, a, r = neckpos(A); s = (t + .050 * np.sin(np.clip(a, 0, 2)) ** 2 - .36) / .066; i = np.floor(s); ok = (i >= 0) & (i < 7) & (r < .19) & (q[:, 2] < -.02) & (q[:, 1] < .10) & (A[:, 1] > .95); return i, np.abs(s - i - .5) * .044, a, ok
def m_nemes(A, N, q, P): i, d, a, ok = folds(A, q); am = 1.95 - .05 * i; w = .0072 * np.sqrt(np.clip(1 - (a / am) ** 2, 0, 1)); return edge(d, w, .0016) * ok * (w > .001), GOLD, 0.
def m_bands(A, N, q, P):
    y = A[:, 1]; o = np.zeros(len(A)); fr = (A[:, 2] > .15) & (y < .62)
    for c, w in ((.545, .0035), (.524, .0105), (.500, .0035), (.236, .0035), (.217, .0100), (.194, .0035)): o = np.maximum(o, edge(np.abs(y - c), w) * fr)
    X = A[:, 0] - .114; Z = A[:, 2] - np.interp(y, [.095, .265, .64], [.375, .365, .285]); an = (np.arctan2(X, Z) / 6.2832 * 8) % 1 - .5; t = np.clip((.494 - y) / .080, 0, 1); hw = .42 * np.sin(np.pi * t ** .7) ** .8; o = np.maximum(o, edge(np.abs(np.abs(an) - hw) * .030, .0026) * fr * (t > 0) * (t < 1))
    hd = (A[:, 2] < -.40) & (y < .36) & (A[:, 2] > -.72)
    for c, w in ((.236, .0035), (.216, .0100), (.194, .0035)): o = np.maximum(o, edge(np.abs(y - c), w) * hd)
    return o, GOLD, 0.
EC, ER, EF = [catmull(q, 421) if np.ndim(q) > 1 else np.interp(np.linspace(0, 1, 421), np.linspace(0, 1, len(q)), q) for q in EAR]; EF = unit3(EF); ET = cKDTree(EC); ETAN = unit3(np.gradient(EC, axis=0)); EL = np.linalg.norm(np.diff(EC, axis=0), axis=1).sum(); EN = len(EC) - 1.
def earpos(A): d, j = ET.query(A, workers=-1); X = A - EC[j]; T = ETAN[j]; s = np.cross(T, EF[j]); l = (X * T).sum(1); t = np.clip(j / EN + l / EL, 0, 1); rr = np.interp(t, np.linspace(0, 1, len(ER)), ER); return t, (X * s).sum(1) / rr, (X * EF[j]).sum(1) / rr, EF[j]
def earinner(u, v, A, t): return smooth(.30, .60, (v + .34 * np.sqrt(np.clip(1 - u * u, 0, 1))) * np.interp(t, np.linspace(0, 1, 421), ER) / .015)  # 0 on the back wall of the ear, 1 inside it
def m_earin(A, N, q, P):
    t, u, v, F_ = earpos(A); on = (q[:, 1] > .06) * smooth(.06, .20, t); ins = on * smooth(.93, .86, np.abs(u)) * earinner(u, v, A, t); col = ramp(['#4a2658', '#9c5a86', '#d49aa6', '#e9bdb4'], np.clip(.05 + .55 * np.abs(u) + .55 * t, 0, 1)); return ins, col, 0.
def m_earveins(A, N, q, P): t, u, v, F_ = earpos(A); on = (q[:, 1] > .1) * smooth(.12, .3, t) * smooth(.92, .7, t) * smooth(.86, .7, np.abs(u)) * ((N * F_).sum(1) > .1); ph = np.abs(np.sin(u * 7.5 + .9 * np.sin(t * 11 + 2 * u))); return on * smooth(.13, .03, ph) * .30, '#8a4470', 0.
def m_earrim(A, N, q, P): t, u, v, F_ = earpos(A); on = (q[:, 1] > .12) * smooth(.14, .24, t); return on * np.maximum(smooth(.915, .945, np.abs(u)), smooth(.955, .97, t)) * smooth(-.16, -.06, v), GOLD, 0.
def m_earback(A, N, q, P):
    t, u, v, F_ = earpos(A); x, y = (t - .50) / .21, u / .52; k = np.sqrt(np.clip(1 - x * x, 0, 1)) ** 1.5; d = np.abs(np.abs(y) - k) * np.interp(t, np.linspace(0, 1, 421), ER) * .52; r_ = np.hypot(x * 1.5, y) ; on = (q[:, 1] > .12) * (1 - earinner(u, v, A, t)); return on * np.maximum(edge(d, .0042) * (np.abs(x) < 1.0), smooth(.36, .32, r_)), GOLD, 0.
def stroke(col, C, w0, prof=None, glow=0.):
    """A brush stroke that lies exactly on the skin. C: points in metres; prof: width factors along it."""
    D = catmull(onskin(catmull(onskin(C), 45)), 600); T_ = cKDTree(D); pr = np.interp(np.linspace(0, 1, 600), np.linspace(0, 1, len(prof)), prof) if prof else np.sin(np.pi * np.linspace(.03, .97, 600)) ** .5
    def fn(A, N, q, P): d, j = T_.query(A, workers=-1, distance_upper_bound=.04); j = np.minimum(j, 599); return edge(np.where(np.isfinite(d), d, 9.), w0 * pr[j], .0013) * (pr[j] > .02), col, glow
    return fn
S_ = lambda pts: [sk(*p) for p in pts]; KOHL = '#0c0722'
def belly(A, N):
    """Warm mauve below: belly, throat and breast, softly on the inner legs."""
    x, y, z = A.T; hind = smooth(.055, .080, x) * smooth(-.04, -.14, z); dn = smooth(.20, .90, -N[:, 1] + .15 * (noise3(A, 5., 2) - .5)) * .92 * (1 - .88 * hind); inn = smooth(.15, .95, -N[:, 0]) * smooth(.045, .07, x) * smooth(.98, .86, y) * .50; fr = smooth(.45, 1., N[:, 2]) * (z > .3) * smooth(1.24, 1.12, y) * .40
    return np.clip(np.maximum.reduce([dn, inn, fr]), 0, 1) * smooth(.16, .44, y)
def m_nose(A, N, q, P): y = q[:, 1]; w = .0262 * np.clip((y + .0510) / .030, 0, 1) ** .62; return smooth(.0016, -.0016, np.abs(q[:, 0]) - w) * smooth(-.0085, -.0125, y) * (q[:, 2] > .285), '#94506f', 0.  # a small flat triangle
def m_socks(A, N, q, P): return smooth(.40, .15, A[:, 1]) * .92, '#1f1540', 0.
MK = [m_socks, K.m_head('#8d6fae', (.040, -.078, .270), (.085, .062, .085), .5), K.m_head('#7a5c9c', (0, -.13, .22), (.09, .05, .10), .5), K.m_head('#20143f', (.105, .030, .215), (.105, .062, .10), .32),
      m_earin, m_earveins, m_earrim, m_earback, m_wing, m_wingline, m_nemes, m_bands, m_nose,
      stroke(KOHL, S_([ec(1.12, .42), ec(1.42, .48), ec(1.75, .52), ec(2.10, .50)]), .0090, [1, .8, .4, .02]), stroke(KOHL, S_([ec(-1.02, -.34), ec(-1.14, -.62), ec(-1.10, -.92)]), .0060, [1, .7, .05]),
      stroke(GOLD, S_([ec(.16, 1.24), ec(.55, 1.30), ec(1.00, 1.20), ec(1.45, .96), ec(1.75, .70)]), .0060, [.05, .9, 1, .6, .02]), stroke(GOLD, S_([(0, .070), (0, .045), (0, .018), (0, .002)]), .0050, [.9, .8, .5, .02]),
      stroke(GOLD, S_([ec(.30, -1.06), ec(.80, -1.20), ec(1.30, -1.32), ec(1.80, -1.34), ec(2.24, -1.18), ec(2.40, -.92), ec(2.20, -.74), ec(1.98, -.84), ec(2.03, -1.00)]), .0060, [.02, .7, 1, 1, .95, .85, .75, .6, .3])]
bl = lambda z0, z1: [K.hit(V(0, .92, lerp(z0, z1, t)), V(0, -1, .55 * smooth(.25, .5, lerp(z0, z1, t))), .5)[0] for t in np.linspace(0, 1, 5)]
MK += [stroke(GOLD, bl(z0, z0 - l_), w_, [.03, .75, 1, .7, .03]) for z0, l_, w_ in ((.262, .125, .0165), (.118, .100, .0135), (.003, .080, .0110), (-.090, .064, .0088), (-.166, .050, .0070))]
MK += [K.m_dots('#1c1138', [(.030 + .015 * i, -.052 - .012 * j - .002 * i, .312 - .010 * i) for j in range(3) for i in range(3)], .0032, head=True)]
K.coat('#241b4c', '#433575', '#ab8ab2', 'soft', .05, .8, under=belly, marks=MK, nose=None, mouthc='#2a0f2c', tone=.26, rough=.62)
# fine folds of bare skin, pressed into the surface
CR = []
def crease(C, w, dp, dark=.22): D = catmull(onskin(catmull(onskin(C), 30)), 300); CR.append((cKDTree(D), np.sin(np.pi * np.linspace(.02, .98, 300)) ** .6, w, dp, dark))
for i in range(4): crease(S_([(8 + 3 * i, .150 + .012 * i), (22 + 2 * i, .132 + .013 * i), (40, .134 + .011 * i)]), .0050, .0024)
crease(S_([ec(-.75, -.80), ec(.0, -.96), ec(.85, -.72)]), .0045, .0016); crease(S_([(24, -.048), (36, -.066), (44, -.090)]), .0050, .0020); crease(S_([(60, -.070), (74, -.092), (90, -.100)]), .0060, .0024); crease(S_([(62, -.094), (76, -.116), (90, -.126)]), .0060, .0022)
for i in range(4): crease([(.135 - .006 * i, .80 - .018 * i, .22 + .02 * i), (.128, .775 - .02 * i, .28 + .02 * i), (.10, .77 - .022 * i, .35 + .015 * i)], .0060, .0030)
for i in range(4): crease([(.105, .88 - .03 * i, -.22 + .012 * i), (.125, .80 - .025 * i, -.20 + .02 * i), (.11, .735 - .02 * i, -.24 + .03 * i)], .0065, .0032)
for i in range(3): crease([(.130, .665 - .018 * i, .23 + .02 * i), (.150, .660 - .018 * i, .28 + .01 * i), (.130, .665 - .018 * i, .33)], .0045, .0020); crease([(.10, .37 - .02 * i, -.56), (.145, .365 - .02 * i, -.60), (.13, .37 - .02 * i, -.66)], .0045, .0020)
base_skin, base_map = K._skin, K.furmap
def furmap(P): K.fm = base_map(P); K.fm['on'] = smooth(.55, .95, K.fm['on']); return K.fm
def skin(P, N):
    N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]  # marks see x made positive, so the normals must be folded to that side as well
    K.wc = None; c, hm, ro, em = base_skin(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); free = 1 - K.fm['on'] if K.locks else np.ones(len(P)); g = np.zeros(len(P))
    for T_, pr, w, dp, dark in CR: d, j = T_.query(A, workers=-1, distance_upper_bound=w * 4); m = np.isfinite(d); x = np.exp(-(d[m] / w) ** 2) * pr[np.minimum(j[m], 299)]; hm[m] -= dp * x * free[m]; g[m] = np.maximum(g[m], dark * x)
    i, d, a, ok = folds(A, q); x = np.exp(-((.022 - d) / .0055) ** 2) * ok * smooth(2.9, 1.8, a); hm -= .0034 * x * free; g = np.maximum(g, .30 * x); s = (TC[0][2] - P[:, 2]) / .030; x = np.exp(-(((s % 1) - .5) / .16) ** 2) * (P[:, 2] < -.68) * (P[:, 2] > -1.05) * smooth(-1.05, -.85, P[:, 2]); hm -= .0022 * x * free; g = np.maximum(g, .2 * x)
    dg = np.linalg.norm(P - gp, axis=1); de = np.linalg.norm(A - h(*EA), axis=1); li = .55 * np.exp(-np.clip(dg - .030, 0, None) / .045) * (N @ gn > -.2) + .22 * np.exp(-np.clip(de - .075, 0, None) / .040) * (P[:, 2] > hc[2]); em = np.clip(np.asarray(em) + hexc('#35c6e6') * (li * free)[:, None], 0, 1)  # the light of the gem and of the eyes on her skin
    return c * (1 - g * free)[:, None], hm, ro, em
K.furmap, K._skin = furmap, skin
from wonder import wonder
wonder(K, colors=['#1c0f45', '#e2a43a', '#7df0ff'], trace='light', power=tuple(float(q) for q in gp + gn * .055), reach=.13)
K.save(tris=74000)
