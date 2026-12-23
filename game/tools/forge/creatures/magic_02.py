"""MAGIC 2. Saola: SELDIEL, the one nobody saw.

One idea: the "Asian unicorn" that science found only in 1992, because it lives where the mist lives. It has stood in the mist so long that it is
turning into it: a dark, exact, listening face in front, and behind it a body that is already half fog.
Real saola: slim antelope, long straight horns side by side, white streaks on the face, white bands above the hooves and over the rump, big dark eyes,
short tail. Exaggerated: the horns, as long as the animal is high.
Ring: seen from the side the two horns become one, and that is how the unicorn story began; seen from the front they lean together and the light
that jumps between their tips closes them into one long ring.
Why each part: horns and light (the ring) - white brush writing on the face (the page about itself that it would like to see in the book) - mane, tail
and ankles of mist (long layered veils, soft as slow water, that hide it) - the coat that pales towards the haunches (it is about to vanish).
Shape motif: one brush stroke, full in the middle and dry at the end. Big: horns. Medium: tongues of the veils, ears. Small: the writing.
Colour: 60 plum-dark brown, 30 white and pale lilac mist, 10 warm gold light between the horns (the only strong glow).
Pose: one foreleg lifted, one ear forward and one back, listening. The next step is gone."""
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
GLOW = '#e9c25c'; pi = np.pi
K = Beast('magic_02'); b = K.b; B = b.bone; H = K.H = .74
VE = lambda *c, **k: dict(c=list(c), **k)
K.pal('horn', ['#38203f', '#5b3f7e', '#8a70ba', '#bba9e4', '#f3e4e8', '#ffd67e'], rough=.34); K.pal('light', ['#ffd277', '#fff0c4', '#ffd277'], glow=1., rough=.5); K.pal('mote', ['#ffdf9a', '#fff3d2'], glow=.75, rough=.5); K.pal('hoof', ['#2c1a2c', '#1d1220', '#3b2a3c'], rough=.42)
K.pal('v1', ['#472a48', '#5a3c62', '#7c6192', '#a792c4'], rough=.72); K.pal('v2', ['#472a48', '#6b5084', '#a18bc3', '#d3c5ea'], rough=.72); K.pal('v3', ['#472a48', '#8468a4', '#c2b0e0', '#eee6fb'], rough=.72); K.pal('lash', ['#160c18'], rough=.6)
VEILS = ('v1', 'v2', 'v3')
# ------------------------------------------------------------------ skeleton: a slim forest antelope, a little higher behind
CHE, SPI, HIP = V(0, .96, .20), V(0, .97, -.12), V(0, .98, -.42)
NK = [V(0, 1.00, .385), V(0, 1.215, .545), V(0, 1.430, .640)]; K.hc = hc = V(0, 1.575, .745); h = K.h
F = [V(.092, .895, .420), V(.104, .665, .298), V(.098, .375, .340), V(.098, .125, .332)]; R_ = [V(.078, .965, -.440), V(.122, .690, -.268), V(.104, .432, -.602), V(.104, .125, -.522)]
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.10, -.13)); B('jaw', 'head', h(0, -.09, .02))
TL = [V(0, 1.030, -.590), V(0, 1.035, -.660), V(0, .985, -.760), V(0, .860, -.830), V(0, .700, -.860), V(0, .540, -.900)]
for i in range(5): B(f'tail{i}', f'tail{i-1}' if i else 'hips', TL[i])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.pair('ear', 'head', h(.112, .078, -.085))
K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, 1.10, .42, NK, NK[0], TL
# trunk: narrow and deep like a leaf on its edge
b.ell('chest', [0, .880, .250], [.128, .215, .245], .08, rot(-8)); b.ell('chest', [0, .865, .415], [.088, .150, .110], .07, rot(-10)); b.ell('chest', [.046, .850, .440], [.052, .105, .066], .035, rot(-14, 10, 0)); b.ell('chest', [0, 1.050, .200], [.050, .070, .170], .07, rot(6))
b.cap('spine', [0, .915, .12], [0, .955, -.34], .138, .112, .10); b.ell('spine', [0, .862, -.02], [.112, .125, .240], .08, rot(5)); b.ell('hips', [0, .985, -.450], [.112, .132, .185], .09); b.ell('hips', [.050, 1.045, -.400], [.040, .035, .070], .05)
b.ell('chest', [.076, .945, .310], [.050, .190, .108], .05, rot(-22, 0, 7)); b.ell('chest', [.082, .890, .385], [.050, .092, .070], .06); b.cap('chest', [.034, .800, .400], [.076, .705, .300], .078, .056, .09); b.ell('chest', [0, .772, .345], [.074, .062, .104], .08)
b.ell('hips', [.066, .900, -.470], [.074, .185, .150], .06, rot(-16, 0, 5))
for i in range(2): b.slab('neck' if i == 0 else 'neck1', NK[i], NK[i + 1], (.120, .085)[i], (.085, .070)[i], V(1, 0, 0), .72, .09)
b.slab('neck1', NK[2], h(0, -.02, -.10), .073, .086, V(1, 0, 0), .80, .08); b.cap('chest', V(0, .93, .33), NK[0] + V(0, .06, .05), .102, .082, .09)
b.cap('neck', V(.034, .98, .45), V(.032, 1.32, .615), .050, .034, .035)  # neck muscle that runs to the jaw
b.chain(['hips', 'tail0', 'tail1'], [V(0, 1.02, -.56), TL[1], TL[2]], [.050, .040, .026], .05)
# forelegs
b.ell('faR', lerp(F[0], F[1], .45) + V(.006, 0, -.004), [.050, .140, .078], .045, rot(-28, 0, 3)); b.cap('faR', F[0], F[1], .056, .046, .05); b.ell('fbR', lerp(F[1], F[2], .20) + V(.004, 0, .006), [.043, .110, .054], .035, rot(-7)); b.cap('fbR', F[1], F[2], .044, .027, .035); b.ell('fbR', F[1] + V(0, .012, -.030), [.026, .040, .030], .03)
b.ell('fcR', F[2] + V(0, .002, .005), [.0315, .042, .033], .02); b.cap('fcR', F[2], F[3], .0265, .0225, .025); b.cap('fcR', F[2] + V(0, -.02, -.020), F[3] + V(0, .02, -.018), .013, .013, .016)
# hind legs: full thigh, sharp hock, straight cannon bone
b.ell('baR', lerp(R_[0], R_[1], .50) + V(.004, 0, -.010), [.066, .190, .118], .06, rot(-28, 0, 5)); b.cap('baR', R_[0], R_[1], .070, .050, .06); b.slab('bbR', R_[1], R_[2] + V(0, .010, .004), .068, .030, V(1, 0, 0), .72, .05); b.ell('bbR', lerp(R_[1], R_[2], .28) + V(.004, 0, -.012), [.041, .110, .056], .04, rot(48)); b.cap('bbR', lerp(R_[1], R_[2], .45) + V(0, -.004, -.046), R_[2] + V(0, .030, -.024), .015, .012, .025)
b.ell('bcR', R_[2] + V(0, .006, -.008), [.028, .042, .036], .02, rot(-20)); b.cap('bcR', R_[2], R_[3], .028, .0235, .025)
def hoof(bone, j, k=1.):
    """Fetlock, sloping pastern and two slim pointed toes of dark horn, standing flat on the ground."""
    x, y, z = j; b.ell(bone, j, [.030 * k, .032, .032 * k], .016); c = V(x, .066, z + .036); b.cap(bone, j, c, .0235 * k, .029 * k, .022); m = 20; a = np.linspace(0, 2 * pi, m, endpoint=False); lat, fw = np.sin(a), np.cos(a)
    for sd in (-1, 1): b.ell(bone, j + V(sd * .016, -.012, -.030), V(.009, .013, .011), .008)
    prof = [(.074, .74, -.014), (.056, .90, -.006), (.030, 1.0, .002), (.006, 1.06, .008), (.0, 1.02, .008)]
    for sd in (-1, 1):
        ox = np.where(lat * sd > 0, lat * .031, lat * .0155) * (1 - .62 * np.clip(fw, 0, 1) ** 2.); oz = np.where(fw > 0, fw * .074, fw * .038); v, t = [], []
        for i, (yy, s_, dz) in enumerate(prof): v.append(np.c_[x + (sd * .0175 + ox * s_) * k, np.full(m, yy), z + .036 + (dz + oz * s_) * k]); t.append(np.full(m, i / 4.))
        v.append([[x + sd * .020 * k, 0, z + .045 * k]]); t.append([1.]); v = np.vstack(v); f = []
        for i in range(4):
            for q in range(m): r = (q + 1) % m; f += [[i * m + q, i * m + r, (i + 1) * m + q], [i * m + r, (i + 1) * m + r, (i + 1) * m + q]]
        f += [[4 * m + q, 4 * m + (q + 1) % m, 5 * m] for q in range(m)]; f = np.array(f); e = v[f[m * 2]]; nn = np.cross(e[1] - e[0], e[2] - e[0]); f = f if nn @ (e.mean(0) - v.mean(0)) > 0 else f[:, ::-1]
        K.parts.append(((v, f, np.c_[np.concatenate(t) * .98 + 2 * K.T('hoof'), np.zeros(len(v))]), 8, bone, True))
hoof('fdR', F[3]); hoof('bdR', R_[3], .96)

# ------------------------------------------------------------------ head: a long fine wedge, wide between the eyes
c_, e_ = K._c, K._e; K.nz = .57
e_('head', (0, .025, -.045), (.140, .140, .190), .06); e_('head', (0, .078, .075), (.108, .068, .140), .07); c_('head', (0, .036, .12), (0, -.030, .470), .088, .052, .08); e_('head', (.074, -.062, .010), (.060, .112, .145), .06)
e_('head', (.028, -.066, .470), (.036, .038, .072), .030); e_('head', (0, -.028, .535), (.046, .036, .032), .020); e_('head', (.031, -.022, .532), (.021, .025, .027), .012)
c_('head', (.050, .104, .200), (.126, .098, .070), .022, .024, .045); c_('head', (.106, -.030, .180), (.052, -.044, .330), .024, .018, .060)
c_('jaw', (0, -.108, .02), (0, -.116, .430), .070, .032, .05); e_('jaw', (0, -.120, .468), (.036, .026, .042), .022)
b.cut('head', h(.036, -.018, .562), V(.0095, .0105, .020) * H, .006 * H, rot(0, 26, 24)); K.mouth(-.1035, .33, .57, .0010, .2, -6.); b.p.pop(); K.nos = []
_a = np.radians(51); _d = V(0, np.sin(_a), -np.cos(_a)); _p = h(.041, .150, -.055); b.cap('head', _p * V(1, 1, 1) - _d * .060, _p - _d * .002 + V(.004, 0, 0), .040, .0315, .030)  # bone pegs under the horns
def ear(P, prof, w, n_dir, flat=.36, wall=.010, seg=22):
    """A long leaf of an ear: a thin hollow shell on its own bone."""
    C = catmull([h(*p) for p in P], seg); s = np.linspace(0, 1, seg); R = PchipInterpolator(*prof)(s) * w * H; f = []
    for i in range(seg): T = unit(C[min(seg - 1, i + 1)] - C[max(0, i - 1)]); f.append(unit(V(*n_dir) - T * np.dot(V(*n_dir), T)))
    for i in range(seg - 1): b.slab('earR' if i > 1 else 'head', C[i], C[i + 1], R[i], R[i + 1], f[i], flat, (.045 if i < 2 else .002) * H)
    for i in range(3, seg - 3):
        o0, o1 = R[i] * flat * .92, R[i + 1] * flat * .92; rm = (R[i] + R[i + 1]) / 2; ti = max(rm * flat * 1.92 - wall, .006); b.slab('earR', C[i] + f[i] * o0, C[i + 1] + f[i] * o1, R[i] * .82, R[i + 1] * .82, f[i], ti / (rm * .82), .006 * H, -1)
    return C, R, np.array(f)
EAR = ear([(.092, .080, -.080), (.150, .108, -.092), (.250, .165, -.112), (.345, .235, -.135), (.420, .300, -.160)], ([0, .12, .42, .72, .90, 1], [.46, .60, 1., .74, .34, .03]), .098, (.25, .05, 1.))
# eyes: large, dark and gentle under a heavy lid
EA, EL, EZ, ET_ = V(.116, .030, .178), (.74, .04, .67), .073, -7.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H; pf = h(*EA) + ed * .004 * H
b.slab('head', pf - ed * .012 * H, pf + ed * .20 * H, 1.30 * ez, 1.30 * ez, ev, .66, .022 * H, -1); b.ell('head', pf - ed * .062 * H, [1.42 * ez, 1.05 * ez, .070 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.10, -.30), (-.72, .16), (-.12, .50), (.50, .50), (1.08, .08), (.86, -.26), (.42, -.50), (-.18, -.58), (-.76, -.48)]
BALL = lambda x, y: (-.058 + .070 * np.sqrt(np.clip(1 - (x / 1.42) ** 2 - (y / 1.05) ** 2, .02, 1))) * H
on_eye = lambda x, y: h(*EA) + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .075, [.0030, .0080, .0125, .0130, .0110, .0080, .0040]), ([ALM[4], *ALM[5:], ALM[0]], .105, [.0030, .0050, .0062, .0066, .0060, .0045, .0030])):
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 17)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 7), rad) * H
    for i in range(16): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .007 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET_, lid=0, paint=dict(top='#25142f', low='#6a4a8c', pupil='#0f0714', lash='#120a14', slit=.60, tall=.46, iris=(-.02, -.06, .66), edge=.10, glow=.05))
import hero
def soft_eye(x, y, shape, base=hero.eye_paint, **k):
    """A deep dark eye: almost black above, a bowl of violet mist light below, one soft window light and a tiny gold one from the horns."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.10, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir / 1.18, (y - iy) / ir); an = np.arctan2(y - iy, x - ix)
    I = mix(hexc('#54376f'), hexc(k['top']), smooth(-.50, .10, y)); I = I * (1 + .16 * np.sin(an * 30) * smooth(.45, .8, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, hexc('#a98fd0'), smooth(.52, .86, r) * smooth(-.10, -.46, y) * smooth(1.06, .92, r) * .75); I = mix(I, hexc('#0d0712'), smooth(.93, 1.10, r))
    I = mix(I, hexc(k['pupil']), smooth(1.20, .75, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir)))); I = I * (1 - .60 * smooth(.05, .40, y))[..., None]; rgb = mix(c[..., :3], I, ins)
    g = smooth(1.35, .55, np.hypot((x + .20) / .135, (y - .16) / .110)) * .92 * ins; g2 = smooth(1.4, .5, np.hypot((x - .24) / .07, (y + .20) / .055)) * .55 * ins; rgb = mix(mix(rgb, V(.97, .95, 1), g), V(1, .82, .48), g2); return np.dstack([rgb, c[..., 3:]]), mix(mix(e * 0 + (I * ins[..., None] if np.ndim(ins) == 2 else I * ins) * .22, V(.75, .73, .80), g), V(.5, .38, .18), g2)
hero.eye_paint = soft_eye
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

# ------------------------------------------------------------------ the ring: two horns and the light between their tips
def crystal_horn(P, rad, pal, bone, n=44, sides=6):
    """A slim cut crystal: six flat faces that twist a little, so that the light runs along the edges."""
    C = catmull([V(*p) for p in P], n); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = PchipInterpolator(np.linspace(0, 1, len(rad)), rad)(t); A = [unit(np.cross(T[0], V(0, 0, 1)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); Bn = np.cross(A, T); a = np.arange(sides + 1) / sides * 2 * pi; tw = t * .9; ring = lambda j: C + (A * np.cos(a[j] + tw)[:, None] + Bn * np.sin(a[j] + tw)[:, None]) * R[:, None]; v, f, s, x, k = [], [], [], [], 0
    for j in range(sides):
        for q, e in ((ring(j), 0.), (ring(j + 1), 1.)): v.append(q); s.append(t); x.append(np.full(n, (j + e) / sides))
        for i in range(n - 1): f += [[k + i, k + n + i, k + i + 1], [k + n + i, k + n + i + 1, k + i + 1]]
        k += 2 * n
    v = np.vstack(v); f = np.array(f); e = v[f[n]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - C[n // 2]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.concatenate(s) * .995 + 2 * K.T(pal), np.concatenate(x)]), 8, bone, True)); return C
HL, HA = .86, np.radians(51); hd = V(0, np.sin(HA), -np.cos(HA)); hb = V(0, np.cos(HA), np.sin(HA)); H0 = h(.041, .150, -.055); AR = .078
HP = [H0 - hd * .035, *[H0 * V(0, 1, 1) + V(x, 0, 0) + hd * HL * t - hb * .070 * np.sin(pi * t ** .9) for t, x in ((.0, .031), (.16, .070), (.36, .106), (.56, .118), (.76, .107), (.90, .090), (1., AR))]]
HC_ = crystal_horn(HP, [.026, .0275, .0260, .0240, .0205, .0155, .0095, .0012], 'horn', 'head'); tip = HC_[-1]; hu_ = unit(tip - HC_[-4]) * V(0, 1, 1); hu_ = unit(hu_); hf_ = unit(np.cross(V(1, 0, 0), hu_)); LC = tip * V(0, 1, 1) - hu_ * .012
q_ = np.linspace(-1, 1, 21); K.hard2([LC + (hu_ * 1.45 * (1 - abs(x) ** 1.6) + V(x, 0, 0)) * AR for x in q_], .0040 + .0056 * (1 - np.abs(q_) ** 2.5), 'light', 'head', False, n=56, seg=12, up=hf_)  # the light that leaps from tip to tip: the horns' own lines run on into it and meet

# ------------------------------------------------------------------ mist: long layered veils
WP = PchipInterpolator([0, .10, .30, .55, .80, .93, 1], [.70, .90, 1., .80, .42, .17, .01]); XS = np.linspace(-1, 1, 7)
def strip(C, N, w, pal, bone, cup=.22, mirror=True, th=.0028, clear=None, push=1., seed=0.):
    """One silk strip along the line C: full in the middle, a soft point at the end, a little hollow across."""
    m = len(C); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N = unit3(N - T * (N * T).sum(1, keepdims=True)); S = np.cross(T, N); W = WP(t) * w; G = C[:, None] + (S[:, None] * XS[None, :, None] - N[:, None] * (cup * (XS ** 2))[None, :, None]) * W[:, None, None]
    if clear is not None:
        q = G.reshape(-1, 3)
        for _ in range(3): q = q + grads(K.base, q) * np.clip(np.repeat(clear, 7) - field(K.base, q), 0, None)[:, None] * push
        G = q.reshape(m, 7, 3); G[1:-1] = G[1:-1] * .5 + (G[:-2] + G[2:]) * .25
    Ng = unit3(np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0))); k = (th * (1 - t ** 3))[:, None, None] * (1 - .92 * XS ** 4)[None, :, None]; v = np.vstack([(G + Ng * k).reshape(-1, 3), (G - Ng * k).reshape(-1, 3)]); f = []
    for i in range(m - 1):
        for j in range(6): a, c = i * 7 + j, (i + 1) * 7 + j; f += [[a, a + 1, c], [a + 1, c + 1, c]]
    f = np.array(f); q = (G + Ng * k).reshape(-1, 3)[f[len(f) // 2]]; f = f if np.cross(q[1] - q[0], q[2] - q[0]) @ Ng[m // 2, 3] > 0 else f[:, ::-1]; f = np.vstack([f, f[:, ::-1] + m * 7]); Tt, X = np.repeat(t, 7), np.tile((XS + 1) / 2, m); K.parts.append(((v, f, np.c_[np.r_[Tt, Tt] * .995 + 2 * K.T(pal), np.r_[X, X]]), 8, bone, mirror))
CR = catmull([K.hit(NK[2] + V(0, .07, .03), V(0, .55, -1), .4)[0], K.hit(lerp(NK[1], NK[2], .5), V(0, .35, -1), .4)[0], K.hit(NK[1], V(0, .55, -1), .4)[0], K.hit(NK[0], V(0, 1, -.75), .4)[0], K.hit(V(0, .95, .16), V(0, 1, 0), .4)[0], K.hit(V(0, .95, .02), V(0, 1, 0), .4)[0]], 200) * V(0, 1, 1)
def stream(u, L, m, x0, rise, ph, amp=.30):
    """One line of the mane: from the crest it falls down the side of the neck, then the air takes it back over the shoulder."""
    p = CR[int(np.clip(u, 0, 1) * 199)]; n = grads(K.base, p[None])[0]; q = p - n * .008 + V(x0 * .4, 0, 0); C, N = [q], [unit(n + V(.5, 0, 0))]; t = np.linspace(0, 1, m); up = x0 + .016 * (1 - u); w_ = smooth(.50, .85, u)
    for s_ in t[1:]:
        k = smooth(lerp(.10, .0, w_), lerp(.62, .34, w_), s_); f0 = lerp(V(.42, -1., lerp(.10, -.12, u)), V(.75, -.42, -.95), w_); f1 = V(.14, -.36 + rise * s_ + amp * np.sin(6.6 * s_ + ph + 1.2 * u), -1.); d = unit(lerp(V(1., .35, -.15), lerp(f0, f1, k), smooth(0, .20, s_))); q = q + d * L / (m - 1); hh = lerp(.0, up, smooth(0, .16, s_)) + .070 * smooth(.35, 1., s_)
        for _ in range(3): g = grads(K.base, q[None])[0]; q = q + g * max(0., hh - field(K.base, q[None])[0])
        C.append(q); N.append(unit(grads(K.base, q[None])[0] * (1 - .6 * s_) + V(.8, .5, 0) * s_))
    return np.array(C), np.array(N), up
LOCK = [(uc, stream(uc, Lc, 60, .016, rc, pc, .44)[0]) for uc, Lc, rc, pc in ((.10, 1.00, .34, .1), (.36, .96, .50, .5), (.62, .84, .42, -.1), (.90, .74, .10, .3))]  # the four long wisps all strips run together into
def mane(rows, L_, w, pal, x0, rise, ph, m=26, a=0., z=1., reach=1.):
    """Mist runs together as water does: every strip leaves the crest alone and ends in one of four long wisps."""
    t = np.linspace(0, 1, m)
    for i in range(rows):
        u = lerp(a, z, (i + .5) / rows); C, N, up = stream(u, L_(u) * (1 + .09 * np.sin(i * 2.4 + ph * 5)), m, x0, rise, ph); uc, G = min(LOCK, key=lambda q: abs(q[0] - u)); r = reach * (1 - .07 * (i % 3) + .02 * np.sin(i * 5.)); Gt = np.stack([np.interp(t * r, np.linspace(0, 1, 60), G[:, k]) for k in range(3)], 1); sp = V(x0 * .9, -(u - uc) * .16, 0); C = C + (Gt + sp - C) * (.90 * smooth(.12, .80, t))[:, None]
        for _ in range(2): C[1:-1] = C[1:-1] * .5 + (C[:-2] + C[2:]) * .25; N[1:-1] = N[1:-1] * .5 + (N[:-2] + N[2:]) * .25
        strip(C, N, w(u), pal, 'neck', clear=lerp(-.004, up, smooth(0, .16, t)))
mane(12, lambda u: lerp(.80, .84, u), lambda u: lerp(.054, .060, u), 'v1', .006, .30, 0., m=32, a=.035); mane(10, lambda u: lerp(.60, .66, u), lambda u: lerp(.044, .050, u), 'v2', .018, .36, .4, m=30, a=.09, z=.98, reach=.86); mane(8, lambda u: lerp(.40, .46, u), lambda u: lerp(.030, .036, u), 'v3', .030, .36, .8, a=.17, z=.95, reach=.70)
def fall(C, rad, rows, L_, w, pal, bone, ph=0., m=26, back=V(0, .2, -1.)):
    """The tail: strips laid round one line like water round a stone, each ending at its own length."""
    C = catmull([V(*p) for p in C], 200); T = unit3(np.gradient(C, axis=0)); X = V(1, 0, 0); t = np.linspace(0, 1, m)
    for i in range(rows):
        a = pi * (i + .5) / rows; l = L_ * (1 - .16 * (i % 2) - .10 * ((i * 2 + int(ph * 3)) % 3)); k = np.minimum((t * l * 199).astype(int), 199); U = unit3(np.cross(T[k], X)); U = U * np.where((U @ back) > 0, 1, -1)[:, None]; aa = a + .34 * np.sin(4.4 * t + ph + .4 * i) * t; r_ = np.interp(t * l, np.linspace(0, 1, len(rad)), rad) * (1 + .16 * np.sin(5 * t + ph + i) * t); n = U * np.cos(aa)[:, None] + X * np.sin(aa)[:, None]; strip(C[k] + n * r_[:, None], n, w, pal, bone, cup=.45)
TC = [TL[0] + V(0, .01, .03), TL[1] + V(0, .012, 0), TL[2] + V(0, .03, -.02), TL[3] + V(0, .04, -.05), TL[4] + V(0, .01, -.09), TL[5] + V(0, -.02, -.10), V(0, .38, -1.05), V(0, .32, -1.20), V(0, .36, -1.36)]
fall(TC, [.022, .046, .064, .066, .056, .040, .026], 4, 1., .056, 'v1', 'tail1', 0.); fall(TC, [.028, .058, .080, .082, .066, .05], 4, .86, .046, 'v2', 'tail1', 1.); fall(TC, [.034, .068, .094, .092, .08], 3, .66, .036, 'v3', 'tail1', 2.)

# ------------------------------------------------------------------ pose: one foreleg lifted, listening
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
turn('hips', 0); turn('spine', 0, 1.5); turn('chest', 0, 3)
stand('b', 'R', -7, .4); stand('b', 'L', 6, .4); stand('f', 'L', -2, 0)
for c, q in zip('abcd', (11, 70, -30, -74)): turn('f' + c + 'R', q)
HY = float(os.environ.get('HY', 64)); turn('neck', 8, HY * .22, 0); turn('neck1', 10, HY * .55, 0); turn('head', -9, HY, -3); turn('jaw', -9, HY, -3)
put('earR', world('head') @ rot(0, 18, 0)); put('earL', world('head') @ rot(0, 52, -14))
turn('tail0', 0, -4); turn('tail1', 4, -10)

# ------------------------------------------------------------------ colour and brush writing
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
S_ = lambda pts: [sk(*p) for p in pts]; WHITE = '#f4edff'
def ec(x, y): q = EA + (eu * x + ev * y) * EZ; return float(np.degrees(np.arctan2(q[0], q[2] - .05))), float(q[1])
ear_C, ear_R, ear_F = [catmull(q, 300) if np.ndim(q) > 1 else np.interp(np.linspace(0, 1, 300), np.linspace(0, 1, len(q)), q) for q in EAR]; ear_F = unit3(ear_F); eT = cKDTree(ear_C); eTn = unit3(np.gradient(ear_C, axis=0))
def earpos(A): d, j = eT.query(A, workers=-1); X = A - ear_C[j]; s = np.cross(eTn[j], ear_F[j]); return j / 299., (X * s).sum(1) / ear_R[j], (X * ear_F[j]).sum(1) / ear_R[j], d / ear_R[j], (0, ear_F[j])[1]
def m_earin(A, N, q, P): t, u, v, d, F_ = earpos(A); on = (d < 1.3) * smooth(.10, .24, t) * smooth(.88, .78, np.abs(u)) * smooth(-.05, .25, (N * F_).sum(1)); return on, ramp(['#6b3f62', '#b98aa8', '#e6cfe0'], np.clip(np.abs(u) * .7 + .45 * t, 0, 1)), 0.
def m_eartip(A, N, q, P): t, u, v, d, F_ = earpos(A); return (d < 1.3) * smooth(.80, .95, t) * .9, WHITE, 0.
def m_mist(A, N, q, P): w = noise3(np.c_[P[:, 0], P[:, 1] + .55 * np.clip(-.30 - P[:, 2], 0, .3), P[:, 2] * .09 + 3.], 46., 2) - .5; w2 = noise3(P * V(1., 1., .3), 5., 2) - .5; z = A[:, 2]; lo = smooth(.70, .30, A[:, 1]) * (z < -.15); zz = z - .20 * lo; m = smooth(-.16, -.50, zz + .34 * w + .10 * w2); return np.clip(m, 0, .92), mix(hexc('#7d5a86'), hexc('#c5b3df'), smooth(-.34, -.74, zz + .25 * w)), 0.
def m_bandw(A, N, q, P): y = A[:, 1]; w = .008 * (noise3(P, 28., 2) - .5) * 2; return smooth(.092, .098, y) * smooth(.150, .138, y + w), WHITE, 0.
MK = [m_mist, K.m_head('#33182f', (0, .06, .12), (.09, .12, .30), .5), K.m_head('#2a1428', (.110, .030, .180), (.095, .070, .10), .35), m_earin, m_eartip, m_bandw,
      K.m_head('#e9dff2', (0, -.150, .44), (.070, .045, .12), .30), K.m_head('#241222', (0, -.022, .555), (.056, .046, .050), .20),
      brush(WHITE, S_([ec(-1.10, .42), ec(-.55, .98), ec(.35, 1.14), ec(1.25, .92), ec(2.10, .52), ec(2.85, .30)]), .0066, (.10, .55, 1., .95, .7, .45, .15), seed=1),
      brush(WHITE, S_([ec(-1.00, -1.02), ec(-.20, -1.22), ec(.70, -1.20), ec(1.60, -.95), ec(2.30, -.62)]), .0052, seed=2),
      brush(WHITE, S_([(17, -.040), (27, -.058), (40, -.078), (58, -.092), (78, -.090)]), .0060, seed=3), brush(WHITE, S_([(15, -.078), (26, -.094), (40, -.114), (58, -.126)]), .0050, seed=4),
      brush(WHITE, S_([(0, .150), (0, .110), (0, .070), (0, .030), (0, .000)]), .0066, (.12, .7, 1., .78, .55, .34, .16), dry=.12, seed=5)]
K.coat('#2c192b', '#452840', '#74557a', 'fur', .030, .45, bellyw=.62, marks=MK, nose=None, mouthc='#2a1226', tone=.20, gap=.30, rough=.70, legs='#2f192b')
base_hard = K._hard
MIST = ['#46293f', '#573a5c', '#7b5f90', '#a590c6', '#cdbfe8', '#ece4fa']  # one gradient for all layers, by the distance from the crest: plum coat thins out to white mist
def hard(k, P, sv, N, ed_):
    """Veils: silk folds along their length, brighter at the hem. Horns: every facet its own shade, and light that gathers towards the tips."""
    c, hm, r, e = base_hard(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1); nm = list(K.pi)
    for q in VEILS:
        z = i == K.pi[q]
        if z.any(): c[z] = ramp(MIST, t[z] * dict(v1=1., v2=.88, v3=.74)[q] + dict(v1=0., v2=.02, v3=.05)[q]); s = np.sin(x[z] * 2 * pi * 2 + 1.8 * t[z]) * .6 + np.sin(x[z] * 2 * pi * 5 - 2 * t[z]) * .4; ed3 = np.abs(2 * x[z] - 1); c[z] = c[z] * (1 + .10 * s)[:, None]; c[z] = mix(c[z], mix(c[z], V(1, 1, 1), .13), smooth(.70, .98, ed3) * smooth(.12, .5, t[z])); e[z] = c[z] * (.13 + .15 * smooth(.35, 1., t[z]))[:, None]
    z = i == K.pi['horn']
    if z.any(): f_ = np.floor(x[z] * 5.999); g = V(.80, 1.10, .92, 1.16, .86, 1.04)[f_.astype(int)]; fr = x[z] * 6 - f_; ed2 = smooth(.10, .02, np.minimum(fr, 1 - fr)); c[z] = c[z] * g[:, None]; c[z] = mix(c[z], V(1, .98, 1), ed2 * .55 * smooth(.08, .25, t[z])); an = smooth(.55, .95, np.abs(np.sin(t[z] * 70))) * smooth(.24, .02, t[z]); c[z] *= (1 - .45 * an)[:, None]; e[z] = c[z] * (.10 * smooth(.2, .6, t[z]) + .85 * smooth(.74, 1., t[z]))[:, None]
    return c, hm, r, e
K._hard = hard
base_skin = K._skin
def skin(P, N): N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; return base_skin(P, N)
K._skin = skin; K.shade = (.52, .42, .66)
if __name__ == '__main__': K.save(tris=63000)
