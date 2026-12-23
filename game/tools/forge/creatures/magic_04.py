"""MAGIC 4. Tapir: NAPESTRY, the eater of bad dreams.

One idea: the blanket tapir, whose real black and white coat becomes the two halves of a night: its front is the starry sky, its back is the moonlit
cloud you sleep on, and with its short trunk it breathes in the bad dreams and blows them out again as rings.
Real tapir: a heavy, smooth drop of an animal, higher at the rump than at the shoulder, low neck, short bending trunk, round ears with white rims,
small deep eyes, a stub of a tail, four toes in front and three behind. Awake at night in the jungle, it walks on the river bed with only the trunk
above the water. Exaggerated: the trunk, twice as long, and the white blanket.
Ring: a blown dream ring. Pink and violet smoke turns round a ring-shaped piece of night sky, and it still hangs on the breath it came from.
Why each part: night coat (it is the dark in which you sleep) - cloud blanket (the soft side of the night) - rows of star stitches on the blanket (the
stripes of its own calf coat, the ones every tapir child wears) - heavy lids over eyes like two low moons (it is always half asleep) - trunk.
Shape motif: the round, soft ring. Big: the smoke ring. Medium: a ring of stars on the shoulder, ears, clouds. Small: stars, toenails.
Colour: 55 night blue, 32 cream, 10 pink and violet, 3 gold (eyes, stars).
Pose: it has stopped in the middle of a step, head up, and lets one go."""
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
GLOW = '#8f7be8'; pi = np.pi
K = Beast('magic_04'); b = K.b; B = b.bone; H = K.H = .90
VE = lambda *c, **k: dict(c=list(c), **k)
K.pal('smoke', ['#6f5bd0', '#c98be0', '#ff9fc4', '#ffc3cf'], glow=.30, rough=.8); K.pal('nightring', ['#1b1d4c', '#2c2f74'], rough=.6); K.pal('gold', ['#ffe9a6', '#fff6d8'], glow=.9, rough=.5); K.pal('nail', ['#8d7fb0', '#cbbcdc', '#f3e6d8'], rough=.34); K.pal('lash', ['#0e0d28'], rough=.6)
VEILS = ()
# ------------------------------------------------------------------ skeleton: a heavy drop, highest at the rump
CHE, SPI, HIP = V(0, .99, .34), V(0, 1.02, -.06), V(0, 1.03, -.48)
NK = [V(0, 1.03, .66), V(0, 1.10, .86), V(0, 1.18, 1.02)]; K.hc = hc = V(0, 1.24, 1.16); h = K.h
F = [V(.195, .86, .46), V(.232, .60, .40), V(.215, .335, .455), V(.215, .115, .455)]; R_ = [V(.165, .96, -.50), V(.246, .66, -.34), V(.215, .40, -.635), V(.215, .115, -.575)]
TK = [V(0, -.015, .44), V(0, -.045, .57), V(0, -.100, .69), V(0, -.175, .79), V(0, -.262, .865)]
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.06, -.12)); B('jaw', 'head', h(0, -.10, .02))
for i in range(4): B(f'trunk{i}', f'trunk{i-1}' if i else 'head', h(*TK[i]))
TL = [V(0, 1.09, -.86), V(0, 1.04, -.93), V(0, .95, -.965)]; B('tail0', 'hips', TL[0]); B('tail1', 'tail0', TL[1])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.pair('ear', 'head', h(.120, .130, -.095)); B('spell', 'trunk3', h(*TK[4]))
K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, 1.15, .45, NK, NK[0], TL
# trunk of the body: one long round volume, belly soft, rump high
b.ell('chest', [0, .935, .30], [.315, .375, .40], .12, rot(-6)); b.ell('chest', [0, .84, .50], [.225, .27, .22], .10); b.cap('spine', [0, .945, .16], [0, .975, -.36], .365, .385, .16); b.ell('spine', [0, .80, -.10], [.335, .300, .46], .12); b.ell('hips', [0, 1.00, -.50], [.335, .385, .385], .12); b.ell('hips', [.120, 1.03, -.62], [.205, .300, .265], .10)
b.ell('chest', [.185, .90, .40], [.140, .300, .185], .07, rot(-20, 0, 8)); b.ell('chest', [.085, .735, .56], [.105, .135, .110], .06); b.ell('hips', [.175, .86, -.50], [.150, .270, .230], .08, rot(-14, 0, 6))
b.slab('neck', NK[0] + V(0, -.03, -.10), NK[1] + V(0, -.03, 0), .300, .250, V(1, 0, 0), .78, .12); b.slab('neck1', NK[1] + V(0, -.03, 0), h(0, -.02, -.06), .250, .205, V(1, 0, 0), .80, .10); b.cap('neck', V(0, 1.31, .42), V(0, 1.375, .92), .075, .060, .12)  # stiff ridge of the nape
b.cap('neck', V(.115, .80, .62), V(.120, 1.10, .98), .070, .060, .06)
b.chain(['hips', 'tail0', 'tail1'], [V(0, 1.10, -.80), TL[1], TL[2]], [.095, .060, .030], .06)
# legs: strong and short, but with real joints
b.ell('faR', lerp(F[0], F[1], .42) + V(.004, 0, 0), [.112, .215, .140], .06, rot(-14, 0, 6)); b.cap('faR', F[0], F[1], .118, .098, .07); b.ell('fbR', lerp(F[1], F[2], .28), [.090, .150, .102], .05, rot(10)); b.cap('fbR', F[1], F[2], .092, .070, .05); b.ell('fbR', F[1] + V(.004, .01, -.065), [.050, .062, .050], .04)
b.ell('fcR', F[2] + V(0, .0, .010), [.071, .074, .072], .035); b.cap('fcR', F[2], F[3], .066, .064, .04)
b.ell('baR', lerp(R_[0], R_[1], .52) + V(.006, 0, -.02), [.140, .290, .205], .09, rot(-24, 0, 7)); b.cap('baR', R_[0], R_[1], .150, .118, .08); b.slab('bbR', R_[1], R_[2] + V(0, .015, .006), .128, .070, V(1, 0, 0), .78, .07); b.ell('bbR', lerp(R_[1], R_[2], .30) + V(.004, -.01, -.02), [.085, .165, .105], .06, rot(46)); b.cap('bbR', lerp(R_[1], R_[2], .5) + V(0, 0, -.075), R_[2] + V(0, .045, -.046), .030, .026, .04)
b.ell('bcR', R_[2] + V(0, .006, -.012), [.066, .082, .080], .035, rot(-16)); b.cap('bcR', R_[2], R_[3], .066, .062, .04)
def toe(bone, c, yaw, s_=1.):
    """A round toe with a smooth moonstone nail."""
    R = rot(0, yaw); fw = R @ V(0, 0, 1); b.ell(bone, V(*c), V(.036, .040, .052) * s_, .016, R); m = 14; a = np.linspace(0, 2 * pi, m, endpoint=False); v, t = [], []; o = V(*c) + fw * .014 * s_; o[1] = 0.
    for i, (y, k) in enumerate(((.060, .52), (.046, .86), (.022, 1.03), (.0, 1.08))): v.append(o + R @ np.stack([np.sin(a) * .0345 * k * s_, 0 * a + y * s_, np.where(np.cos(a) > 0, .050, .020) * np.cos(a) * k * s_], 0) .T.reshape(m, 3).T if False else o + np.c_[np.sin(a) * .0345 * k * s_, 0 * a + y * s_, np.where(np.cos(a) > 0, .050, .020) * np.cos(a) * k * s_] @ R.T); t.append(np.full(m, i / 3.))
    v += [[o + V(0, .066, 0) * s_ + fw * .004], [o]]; t += [[0.], [1.]]; v = np.vstack(v); f = [[4 * m, q, (q + 1) % m] for q in range(m)] + [[3 * m + q, 4 * m + 1, 3 * m + (q + 1) % m] for q in range(m)]
    for i in range(3):
        for q in range(m): r = (q + 1) % m; f += [[i * m + q, (i + 1) * m + q, i * m + r], [i * m + r, (i + 1) * m + q, (i + 1) * m + r]]
    f = np.array(f); e = v[f[2 * m]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - v.mean(0)) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.concatenate(t) * .98 + 2 * K.T('nail'), np.zeros(len(v))]), 8, bone, True))
x, y, z = F[3]; b.ell('fdR', [x, .062, z + .020], [.076, .062, .088], .03); [toe('fdR', (x + dx, .040, z + dz), yw, s_) for dx, dz, yw, s_ in ((0, .088, 0, 1.08), (-.054, .058, -30, .92), (.056, .056, 32, .92), (.082, -.014, 68, .70))]
x, y, z = R_[3]; b.ell('bdR', [x, .060, z + .014], [.072, .060, .084], .03); [toe('bdR', (x + dx, .040, z + dz), yw, s_) for dx, dz, yw, s_ in ((0, .086, 0, 1.08), (-.052, .054, -32, .90), (.053, .054, 32, .90))]

# ------------------------------------------------------------------ head: high round forehead that runs down into the trunk in one line
c_, e_ = K._c, K._e; K.nz = .80
e_('head', (0, .030, -.050), (.182, .200, .225), .08); e_('head', (0, .115, .055), (.098, .110, .190), .09); c_('head', (0, .020, .10), (0, -.010, .440), .150, .100, .09); e_('head', (.098, -.065, .010), (.078, .145, .160), .07); c_('head', (.106, -.050, .140), (.060, -.070, .330), .036, .024, .07)
c_('head', (.088, .108, .100), (.146, .092, .020), .028, .030, .05)
RT = [.098, .086, .077, .070, .060]; TP = catmull([h(*q) for q in TK], 40); TR = np.interp(np.linspace(0, 1, 40), np.linspace(0, 1, 5), RT) * H; TT = unit3(np.gradient(TP, axis=0))
for i in range(4): b.cap(f'trunk{i}', h(*TK[i]), h(*TK[i + 1]), RT[i] * H, RT[i + 1] * H, .05)
for i in range(3, 36, 3): q = int(min(3, i / 10)); up_ = np.cross(TT[i], V(1, 0, 0)); b.ell(f'trunk{q}', TP[i] + up_ * .006, [TR[i] * 1.045, TR[i] * 1.03, .0095], .012, np.stack([V(1, 0, 0), up_, TT[i]], 1))  # soft folds round the trunk
tx = TT[-1]; tu = np.cross(tx, V(1, 0, 0)); TIP = h(*TK[4]); Rt = np.stack([V(1, 0, 0), tu, tx], 1)
b.ell('trunk3', TIP + tx * .004, [.064, .056, .036], .022, Rt); b.ell('trunk3', TIP + tu * .036 + tx * .030, [.030, .017, .030], .020, Rt); b.ell('trunk3', TIP + V(.036, 0, 0) - tu * .012 + tx * .014, [.026, .032, .026], .016, Rt)  # rim of the snout and the small finger on top
b.cut('trunk3', TIP + V(.0235, 0, 0) + tu * .002 + tx * .040, [.0125, .0165, .034], .010, Rt)
c_('jaw', (0, -.160, .02), (0, -.158, .290), .098, .050, .08); e_('jaw', (0, -.156, .345), (.044, .025, .050), .035); K.mouth(-.126, .14, .40, .0010, .2, -2.); b.p.pop(); K.nos = []
b.cap('head', h(.106, .120, -.090), h(.124, .165, -.100), .058 * H, .046 * H, .035)
def ear(P, prof, w, n_dir, flat=.36, wall=.010, seg=22):
    """A long leaf of an ear: a thin hollow shell on its own bone."""
    C = catmull([h(*p) for p in P], seg); s = np.linspace(0, 1, seg); R = PchipInterpolator(*prof)(s) * w * H; f = []
    for i in range(seg): T = unit(C[min(seg - 1, i + 1)] - C[max(0, i - 1)]); f.append(unit(V(*n_dir) - T * np.dot(V(*n_dir), T)))
    for i in range(seg - 1): b.slab('earR' if i > 1 else 'head', C[i], C[i + 1], R[i], R[i + 1], f[i], flat, (.045 if i < 2 else .002) * H)
    for i in range(3, seg - 3):
        o0, o1 = R[i] * flat * .92, R[i + 1] * flat * .92; rm = (R[i] + R[i + 1]) / 2; ti = max(rm * flat * 1.92 - wall, .006); b.slab('earR', C[i] + f[i] * o0, C[i + 1] + f[i] * o1, R[i] * .82, R[i + 1] * .82, f[i], ti / (rm * .82), .006 * H, -1)
    return C, R, np.array(f)
EAR = ear([(.108, .125, -.090), (.136, .185, -.098), (.166, .250, -.108), (.188, .312, -.120), (.200, .352, -.130)], ([0, .14, .40, .66, .86, 1], [.55, .74, 1., .96, .62, .10]), .098, (.42, .02, 1.), flat=.40, wall=.014)
# eyes: two low moons under heavy lids
EA, EL, EZ, ET_ = V(.150, .052, .150), (.86, .08, .50), .064, 7.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H; pf = K.drop(b.arrays(), h(*EA)[None], ed)[0] - ed * .010 * H; EO = pf + ed * .002 * H
b.slab('head', pf - ed * .012 * H, pf + ed * .20 * H, 1.36 * ez, 1.36 * ez, ev, .66, .026 * H, -1); b.ell('head', pf - ed * .044 * H, [1.42 * ez, 1.05 * ez, .050 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.08, -.16), (-.70, .12), (-.06, .27), (.56, .20), (1.08, -.10), (.84, -.38), (.34, -.57), (-.24, -.58), (-.80, -.44)]
BALL = lambda x, y: (-.042 + .050 * np.sqrt(np.clip(1 - (x / 1.42) ** 2 - (y / 1.05) ** 2, .02, 1))) * H
on_eye = lambda x, y: EO + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .16, [.0040, .0110, .0175, .0195, .0175, .0120, .0050]), ([(-1.0, .46), (-.52, .70), (.05, .82), (.60, .70), (1.08, .34)], .10, [.0030, .0080, .0115, .0120, .0110, .0080, .0030]), ([ALM[4], *ALM[5:], ALM[0]], .12, [.0040, .0070, .0092, .0098, .0090, .0066, .0040])):  # heavy lid, the fold above it, the soft bag below
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 17)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 7), rad) * H
    for i in range(16): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .007 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET_, lid=0, paint=dict(top='#1a1b46', low='#262860', pupil='#0b0b22', lash='#0c0b24', slit=.60, tall=.46, iris=(.0, -.06, .56), edge=.10, glow=.05))
K.dec[-1]['o'] = EO
import hero
def moon_eye(x, y, shape, base=hero.eye_paint, **k):
    """A dark evening sky with a gold crescent lying in it: the lower rim of the iris, all that the heavy lid leaves open."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.10, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']
    r = np.hypot(x - ix, y - iy) / ir; r2 = np.hypot(x - ix, y - iy - .10) / (ir * .66); I = mix(hexc('#2a2c6c'), hexc(k['top']), smooth(-.4, .2, y)); moon = smooth(1.03, .97, r) * smooth(.95, 1.03, r2); an = np.arctan2(y - iy, x - ix); gold = mix(hexc('#ffb65c'), hexc('#fff0b8'), smooth(.70, 1., r)) * (1 + .10 * np.sin(an * 34))[..., None]
    I = mix(I, hexc(k['pupil']), smooth(1.02, .94, r2)); I = mix(I, gold, moon); g = smooth(1.35, .55, np.hypot((x + .20) / .120, (y - .02) / .095)) * .92; I = I * (1 - .55 * smooth(.0, .22, y))[..., None]; rgb = mix(c[..., :3], I, ins); rgb = mix(rgb, V(.97, .95, 1), g * ins)
    return np.dstack([rgb, c[..., 3:]]), mix(mix(e * 0, gold * .62, moon * ins), V(.75, .73, .80), g * ins)
hero.eye_paint = moon_eye
def seat_eyes(iris, one, S=512, base=K._eyes):
    d = base(iris, one, S); n = len(d['v']) // 2; X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37)); v = on_eye(X.ravel(), Y.ravel()) + ed * .0022; N = np.cross(np.gradient(v.reshape(37, 49, 3), axis=1), np.gradient(v.reshape(37, 49, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[n // 2] @ ed > 0 else -N
    d['v'], d['n'] = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([N, N * V(-1, 1, 1)]); d['rough'] = .42; return d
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
K.softw = lambda v, sl: softw(v) if list(K.pi)[int(np.floor(np.asarray(sl).ravel()[0] / 2 + 1e-4))] in VEILS else None
class SoftMesh(kit.Mesh):
    def add(s, v, f, mat, sl=None, w=None): q = K.softw(v, sl) if mat == 8 else None; super().add(v, f, mat, sl, w if q is None else q)
kit.Mesh = SoftMesh


# ------------------------------------------------------------------ the ring: smoke that turns round a piece of night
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
RR, RC = .240, .030; SP = float(os.environ.get('TU', 26)); DIR_REST = tx  # the trunk tip looks along tx in the rest pose; the ring stands across the breath
RCN = TIP + tx * .37 - tu * .02; rn = tx; ru = tu; rs = V(1, 0, 0); circ = lambda a, R=RR: RCN + (rs * np.cos(a) + ru * np.sin(a)) * R
A_ = np.linspace(0, 2 * pi, 90, endpoint=False); tube([circ(a) for a in A_], RC, rn, 'nightring', 'spell', seg=12, closed=True, s1=.98)
rng = np.random.default_rng(5)
def swirl(a0, l, ph, turns, r_, off, flare=.0, m=54, seg=8):
    """One lock of smoke: thin where it begins, full in the middle, its tip curls out of the ring."""
    t = np.linspace(0, 1, m); a = a0 + l * t; p = ph + turns * l * t + flare * 1.6 * smooth(.62, 1., t); d = off * (.72 + .28 * np.sin(pi * t)) + flare * .055 * smooth(.62, 1., t) ** 1.5
    C = np.array([circ(q, RR + d_ * np.cos(p_)) + rn * d_ * np.sin(p_) for q, p_, d_ in zip(a, p, d)]); w = r_ * np.interp(t, [0, .10, .38, .70, .90, 1], [.10, .52, 1., .74, .34, .06]) * (1 + .10 * np.sin(9 * t + ph)); tube(C, w, rn, 'smoke', 'spell', seg=seg, s0=0., s1=1.)
for i in range(8): swirl(i * 2 * pi / 8 + .2 * np.sin(i * 2.3), 2.1 + .25 * np.sin(i * 1.7), i * 2.4, 1.9, (.033, .027, .030)[i % 3], RC * 1.0)
for i in range(9): swirl(i * 2 * pi / 9 + .3, 1.15 + .2 * np.sin(i * 2.9), i * 2.0 + 1., 2.2, (.0155, .0120, .0140)[i % 3], RC + .026, flare=(1., .55, .8)[i % 3], m=44, seg=7)
def star(c, r, n_, pal='gold', bone='spell', a0=0., mirror=False):
    """A small five-pointed star, pillow-shaped."""
    n_ = unit(V(*n_)); u = unit(np.cross(V(0, 1, 0) if abs(n_[1]) < .9 else V(1, 0, 0), n_)); w = np.cross(n_, u); P = [V(*c) + (u * np.sin(a0 + k * pi / 5) + w * np.cos(a0 + k * pi / 5)) * r * (1. if k % 2 == 0 else .46) for k in range(10)]; v = np.array(P + [V(*c) + n_ * r * .34, V(*c) - n_ * r * .34]); f = np.array([q for k in range(10) for q in ([k, (k + 1) % 10, 10], [(k + 1) % 10, k, 11])]); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ n_ > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(12, .5) + 2 * K.T(pal), np.zeros(12)]), 8, bone, mirror))
for a, R, s_ in ((.5, .60, .020), (1.7, .30, .013), (2.6, .66, .015), (3.9, .50, .022), (5.2, .62, .012), (4.7, .20, .010)): star(circ(a, RR * R) + rn * .02 * np.sin(a * 3), s_, rn, a0=a)
# ------------------------------------------------------------------ pose: stopped in the middle of a step, head up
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
turn('hips', 0); turn('spine', 0, 2); turn('chest', 1, 5)
stand('b', 'R', -9, .4); stand('b', 'L', 8, .4); stand('f', 'L', -9, 0); stand('f', 'R', 9, 0)
HY = float(os.environ.get('HY', 20)); turn('neck', 8, HY * .35, 0); turn('neck1', 12, HY * .7, 0); turn('head', 12, HY, 0); turn('jaw', 8, HY, 0)
for i, (u_, y_) in enumerate(((12, 1.05), (33, 1.1), (64, 1.15), (92, 1.2))): turn(f'trunk{i}', u_, HY * y_)
RU = float(os.environ.get('RU', 18)); r0_ = np.degrees(np.arcsin(tx[1])); put('spell', rot(-(RU - r0_), HY * 1.2 + 8, 0))
put('earR', world('head') @ rot(0, 14, 0)); put('earL', world('head') @ rot(-4, 20, 4)); turn('tail0', -4, -8); turn('tail1', -6, -16)

# ------------------------------------------------------------------ colour: the night and its clouds
def sk(az, y, zc=.05):
    a = np.radians(az); d = V(np.sin(a), 0, np.cos(a)); t = np.linspace(.85, 0, 1200) * H; f = field(K.base, h(0, y, zc) + d * t[:, None]); return h(0, y, zc) + d * t[np.argmax(f < 0)]
def edge(d, w, s=.0016): return smooth(w + s, w - s, d)
def brush(col, C, w0, prof=(.25, .85, 1., .9, .7, .45, .18), dry=.34, glow=0., seed=0):
    """One stroke of a wet brush that lies on the skin: full at the start, split into dry hairs at the end."""
    D = catmull(onskin(catmull(onskin(C), 45)), 600); T_ = cKDTree(D); tn = unit3(np.gradient(D, axis=0)); nn = grads(K.base, D); sd = np.cross(tn, nn); pr = np.interp(np.linspace(0, 1, 600), np.linspace(0, 1, len(prof)), prof)
    def fn(A, N, q, P):
        d, j = T_.query(A, workers=-1, distance_upper_bound=.05); on = np.isfinite(d); j = np.minimum(j, 599); t = j / 599.; w = w0 * pr[j]; u = np.where(on, ((A - D[j]) * sd[j]).sum(1), 9.) / np.maximum(w, 1e-5); al = np.abs(((A - D[j]) * tn[j]).sum(1)); m = edge(np.where(on, d, 9.), w) * on
        hair = noise3(np.c_[u * 3.2 + seed, t * 2.2, np.full(len(t), seed * 1.7)], 1.6, 2); return m * (1 - smooth(1 - dry, 1., t + .10 * (hair - .5)) * smooth(.40, .56, hair)), col, glow
    return fn
S_ = lambda pts: [sk(*p) for p in pts]
def ec(x, y): q = EA + (eu * x + ev * y) * EZ; return float(np.degrees(np.arctan2(q[0], q[2] - .05))), float(q[1])
ear_C, ear_R, ear_F = [catmull(q, 300) if np.ndim(q) > 1 else np.interp(np.linspace(0, 1, 300), np.linspace(0, 1, len(q)), q) for q in EAR]; ear_F = unit3(ear_F); eT = cKDTree(ear_C); eTn = unit3(np.gradient(ear_C, axis=0))
def earpos(A): d, j = eT.query(A, workers=-1); X = A - ear_C[j]; s = np.cross(eTn[j], ear_F[j]); return j / 299., (X * s).sum(1) / ear_R[j], (X * ear_F[j]).sum(1) / ear_R[j], d / ear_R[j], ear_F[j]
CREAM = ['#f6ebd6', '#f3e6cf', '#e9d6c4']
bump = lambda u, w, p: np.abs(np.sin(pi * u / w + p + .9 * np.sin(u * 7.3 / (w * 9) + p * 2)))
def blanket(A, k=0):
    """Signed distance to the edge of the cloud blanket (inside > 0). The edge is a bank of round clouds; k: which of its layers."""
    y, z = A[:, 1], A[:, 2]; zf = .215 + .10 * smooth(1.05, 1.36, y) - .13 * smooth(1.0, .60, y); yh = np.interp(z, [-.98, -.86, -.66, -.46, -.28, -.08, .12], [.84, .80, .70, .665, .70, .585, .565]); d1, d2 = (zf - z), (y - yh) * .9
    o1 = .078 * bump(y, .200, k * 1.3) + .022 * bump(y, .080, k * 2.1); o2 = .070 * bump(z, .215, k * 1.7 + 1) + .022 * bump(z, .085, k * 2.6); return np.minimum(d1 + o1, d2 + o2) + .010 * (noise3(A, 9., 2) - .5)
def m_blanket(A, N, q, P):
    c = np.zeros((len(A), 3)); w = np.zeros(len(A))
    for k, (o, col) in enumerate(((.110, '#4d409c'), (.066, '#9a7bd6'), (.024, '#f09cc4'), (-.014, '#fbd5d0'), (-.055, '#f3e6cf'))): d = blanket(A, k) + o; m = smooth(-.004, .004, d); sh = smooth(.075, .0, d) * (d > 0); cc = mix(np.broadcast_to(hexc(col), c.shape), np.broadcast_to(np.clip(hexc(col) * 1.18 + .03, 0, 1), c.shape), sh * .8); c = mix(c, cc, m); w = np.maximum(w, m)
    return w, c, 0.
# star stitches: the rows of the calf coat, still there, big and pale
def surf(z, a, cy=.96): c = V(0, cy, z); return K.hit(c, V(np.sin(np.radians(a)), np.cos(np.radians(a)), 0), .7)[0]
ROWS = []
for r_, (a, n_) in enumerate(((22, 7), (47, 7), (72, 7), (96, 6))):
    for i in range(n_): z = lerp(.10 - .03 * r_, -.80, (i + .5 * (r_ % 2)) / (n_ - .5)); ROWS.append((surf(z, a + 3 * np.sin(z * 6 + r_)), i % 2 == 0, unit(V(0, .05 * np.cos(z * 6), 1.))))
def starfield(p, n_, r, A, N, a0=0., arms=5, inner=.46):
    X = A - p; u = unit(np.cross(V(0, 1, 0), n_)); w = np.cross(n_, u); x, y = X @ u, X @ w; rr = np.hypot(x, y); an = np.arctan2(x, y) + a0; st = np.abs(((an / (2 * pi / arms)) % 1) - .5) * 2; Rs = 1 / lerp(1 / inner, 1., st); return smooth(1.06, .94, rr / (r * Rs)) * (np.abs(X @ n_) < r * 1.5)
def m_stitch(A, N, q, P):
    w = np.zeros(len(A))
    for p, isst, d in ROWS:
        if isst: near = np.linalg.norm(A - p, axis=1) < .06; w[near] = np.maximum(w[near], starfield(p, grads(K.base, p[None])[0], .034, A[near], N[near]))
        else: X = A - p; al = X @ d; r = np.linalg.norm(X - np.outer(al, d), axis=1); w = np.maximum(w, edge(np.hypot(np.maximum(np.abs(al) - .034, 0), r), .0095 * (1 - .35 * np.clip(np.abs(al) / .045, 0, 1))))
    return w * smooth(.045, .075, blanket(A, 4)) * .85, '#dcb98f', 0.
# the sky: a faint river of light, small stars, some large ones, and one ring of stars on the shoulder
rs_ = np.random.default_rng(8); PT = []
for _ in range(9000):
    p = V(rs_.uniform(0, .45), rs_.uniform(.0, 1.75), rs_.uniform(-1., 2.1))
    if abs(field(K.base, p[None])[0]) < .05: PT.append(p)
PT = onskin(PT); keep, dd = [], .046; near_ = cKDTree(catmull([V(0, .80, 1.75), V(.10, 1.0, 1.35), V(.20, .98, .92), V(.27, .93, .60), V(.32, .80, .46), V(.31, .60, .42), V(.27, .36, .46)], 200)).query(PT)[0]; PT = PT[rs_.random(len(PT)) < .10 + .90 * np.exp(-(near_ / .20) ** 2)]
for p in PT:
    if all(np.linalg.norm(p - PT[j]) > dd for j in keep[-400:]): keep.append(len(keep)) if False else keep.append(int(np.nonzero((PT == p).all(1))[0][0]))
ST = PT[keep]; SR = .0024 + .0050 * rs_.random(len(ST)) ** 4; sT = cKDTree(ST)
MW = catmull([h(0, -.10, .70), h(.07, -.02, .44), h(.12, .015, .10), h(.17, -.06, -.10), V(.215, 1.00, .84), V(.27, .93, .60), V(.32, .80, .46), V(.31, .60, .42), V(.27, .36, .46)], 300); mT = cKDTree(MW)
def m_sky(A, N, q, P): d = mT.query(A, workers=-1)[0]; n1, n2 = noise3(A, 5., 3), noise3(A + 7, 16., 3); m = smooth(.17, .02, d + .12 * (n1 - .5) * 2) * (.35 + .9 * n2); return np.clip(m, 0, 1) * .62, mix(hexc('#4a3fa0'), hexc('#8f7be8'), smooth(.45, .8, n2)), .10
def m_stars(A, N, q, P): d, j = sT.query(A, workers=-1); r = SR[j]; w = smooth(1.25, .55, d / r); return w * (blanket(A, 0) < -.12), '#fff3cf', .8
BIG = []
SH = V(.33, .885, .43)
for i in range(9): a = i * 2 * pi / 9; BIG.append((K.hit(V(0, .885 + .128 * np.cos(a), .43 + .128 * np.sin(a)), V(1, 0, 0), .6)[0], .0175 if i % 3 == 0 else .0105))
for z_, y_, r in ((.70, 1.16, .013), (.80, .98, .010), (.62, .70, .012), (.36, .66, .011), (.90, 1.20, .010)): BIG.append((K.hit(V(0, y_, z_), V(1, 0, 0), .6)[0], r))
for az, y_, r in ((78, .150, .0125), (96, .085, .0095), (104, -.020, .0140), (88, -.110, .0095), (66, -.125, .0110)): BIG.append((sk(az, y_), r))
BIG = [(p, grads(K.base, p[None])[0], r) for p, r in BIG]
def m_big(A, N, q, P):
    w = np.zeros(len(A))
    for i, (p, n_, r) in enumerate(BIG): near = np.linalg.norm(A - p, axis=1) < r * 1.6; w[near] = np.maximum(w[near], starfield(p, n_, r, A[near], N[near], a0=i * .7))
    return w, '#ffe9a6', .85
def m_halo(A, N, q, P): X = A - SH; r = np.hypot(X[:, 1], X[:, 2]); return smooth(.030, .0, np.abs(r - .128)) * (N[:, 0] > .3) * .35 * (A[:, 0] > .15), '#8f7be8', .08
def m_earin(A, N, q, P): t, u, v, d, F_ = earpos(A); on = (d < 1.3) * smooth(.10, .24, t) * smooth(.86, .74, np.abs(u)) * smooth(-.05, .25, (N * F_).sum(1)); return on, ramp(['#3a2f78', '#8a6cc4', '#f0a8cc'], np.clip(np.abs(u) * .4 + .7 * t, 0, 1)), 0.
def m_earrim(A, N, q, P): t, u, v, d, F_ = earpos(A); return (d * np.interp(t, np.linspace(0, 1, 300), ear_R) < .105) * np.maximum(smooth(.74, .86, t), smooth(.84, .93, np.abs(u)) * smooth(.30, .52, t)), '#f6ebd6', 0.
def m_snout(A, N, q, P): d = np.linalg.norm(A - TIP - tx * .02, axis=1); return smooth(.085, .035, d) * .85, '#7c66bd', 0.
def m_folds(A, N, q, P): d, j = cKDTree(TP).query(A, workers=-1); return smooth(.55, 1., np.cos(j / 3. * 2 * pi + pi)) * (d < TR[j] * 1.3) * smooth(2, 5, j) * smooth(38, 35, j) * .45, '#12133a', 0.
MK = [m_sky, m_halo, m_folds, m_stars, m_blanket, m_stitch, m_big, m_earin, m_earrim, m_snout, K.m_head('#14153c', (.150, .045, .160), (.080, .065, .090), .4)]
K.coat('#20235a', '#262a5e', '#383a7c', 'fur', .016, .55, bellyw=.40, marks=MK, nose=None, mouthc='#241f4e', tone=.16, gap=.30, rough=.72)
base_hard = K._hard
def hard(k, P, sv, N, ed_):
    """Smoke: soft folds along each lock, pink where it is thick, violet in the hollows. Night ring: a deep sky with stars."""
    c, hm, r, e = base_hard(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1)
    z = i == K.pi['smoke']
    if z.any():
        nn_ = noise3(P[z], 12., 3); tt = t[z]; q_ = np.clip(tt * 1.02 + .55 * (nn_ - .5), 0, 1); c[z] = ramp(['#5b48c0', '#8f6fe0', '#cf82dc', '#ff9fc4', '#ffc3cf'], q_); f_ = .5 + .5 * np.sin(x[z] * 2 * pi * 3 + tt * 7); c[z] = c[z] * (.86 + .18 * f_)[:, None]; e[z] = c[z] * (.20 + .22 * q_)[:, None]
    z = i == K.pi['nightring']
    if z.any(): n1 = noise3(P[z], 24., 3); c[z] = mix(hexc('#15173f'), hexc('#4a3fa0'), smooth(.45, .8, n1)); s = smooth(.80, .86, noise3(P[z] + 3, 95., 1)); c[z] = mix(c[z], hexc('#fff3cf'), s); e[z] = c[z] * (.12 + .8 * s)[:, None]
    return c, hm, r, e
K._hard = hard
base_skin = K._skin
def skin(P, N): N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; return base_skin(P, N)
def skin2(P, N):
    c, hm, ro, em = skin(P, N); w = smooth(.0, .05, blanket(np.c_[np.abs(P[:, 0]), P[:, 1:]], 4)); return c, hm * (1 - .62 * w), ro + .08 * w, em
K._skin = skin2; K.shade = (.44, .42, .74)
if __name__ == '__main__': K.save(tris=70000)
