"""MAGIC 2. Saola: SELDIEL, the one nobody saw.

One idea: it is only half here. Its two tall horns are a gate, and in the gate stands another sky, a country at dawn. The fog of that country runs
out of the gate and becomes its mane, its back, its tail. The head is a dark, solid jewel; the further back you look, the less of it there is: the
hind body is nothing but slow tongues of mist with an outline of gold ink, hollow, and small lights drift inside.
Saola: the "Asian unicorn", found by science only in 1992 because it lives where the mist lives. Two long horns side by side, cloven narrow hooves,
white lines on the face. That is all that is left of the real animal.
Ring: the two horns lean together and close a tall pointed ring round the other sky.
Why each part: gate (where it comes from) - fog mane (that country leaks out) - half body of mist and gold ink (it would like to be in the book, but not
yet: only the drawing of it is finished) - hoofprints of light that hang in the air (all that the scholars ever found) - in its eyes the same dawn.
Shape motif: the pointed arch, a drawn-out drop. Big: gate. Medium: tongues of mist, ears. Small: the sign on the forehead, hoofprints.
Colour: 40 amethyst dark, 45 lilac mist, 15 dawn (rose, peach, gold: the only light).
Power: the open gate between the horns; light and fog of the other country stream out, bend round her and write her face marks on the ground as a turning
circle, while gold ink draws the rest of her in the air (Humming Horns: a white note flies out of the gate; Moonlit Mask: the marks copy themselves down).
Pose: one foreleg lifted, it looks at you. The next step is gone."""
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
GLOW = '#ffc98a'; pi = np.pi
K = Beast('magic_02'); b = K.b; B = b.bone; H = K.H = .83
VE = lambda *c, **k: dict(c=list(c), **k)
K.pal('horn', ['#1d0b33', '#4a2288', '#9a6bd6', '#f0c9e6', '#ffe0a6'], rough=.24); K.pal('sky', ['#ffdf9a', '#f07ab0', '#33207a'], glow=.8, rough=.9); K.pal('hill', ['#8a4a9c', '#3a1c66'], glow=.3, rough=.9); K.pal('beam', ['#ffb58a', '#ffe0ae', '#fff6e4'], glow=.9, rough=.7); K.pal('ink', ['#ffcf84', '#ffcf84'], glow=1., rough=.4); K.pal('rune', ['#ffc872', '#ffe2a6'], glow=1., rough=.4); K.pal('spoon', ['#a89cc8', '#e6def4', '#ffffff'], glow=.12, rough=.22); K.pal('stone', ['#3a1a68', '#7d4fc0', '#c79af0'], glow=.18, rough=.35); K.pal('mote', ['#ffe6b0', '#fff8e6'], glow=1., rough=.5); K.pal('print', ['#ffc46a', '#fff0c4'], glow=1., rough=.5)
K.pal('hoof', ['#2a1146', '#7a3f9c', '#ffcf8a'], glow=.15, rough=.28); K.pal('fog', ['#5a2a86', '#b98ad8', '#fff6ff'], rough=.85); K.pal('mane', ['#5a2a86', '#b98ad8', '#fff6ff'], rough=.85); K.pal('lash', ['#12061f'], rough=.5); K.pal('lid', ['#1a0a30', '#3a1a70'], rough=.40); K.pal('erim', ['#9a6bd0', '#e6cdf4'], rough=.6)
VEILS = ('fog', 'mane')
# ------------------------------------------------------------------ skeleton: slim, tall, a neck like a rising line of smoke
CHE, SPI, HIP = V(0, 1.04, .20), V(0, 1.05, -.12), V(0, 1.07, -.42)
NK = [V(0, 1.09, .375), V(0, 1.340, .520), V(0, 1.590, .575)]; K.hc = hc = V(0, 1.750, .655); h = K.h
F = [V(.088, .975, .410), V(.100, .725, .290), V(.094, .405, .335), V(.094, .125, .328)]; R_ = [V(.078, 1.045, -.440), V(.126, .750, -.265), V(.104, .470, -.610), V(.104, .125, -.535)]
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.10, -.11)); B('jaw', 'head', h(0, -.07, .02))
TL = [V(0, 1.130, -.585), V(0, 1.180, -.760), V(0, 1.110, -.960), V(0, .940, -1.130), V(0, .860, -1.340), V(0, .930, -1.560), V(0, 1.100, -1.690), V(0, 1.260, -1.660)]
for i in range(5): B(f'tail{i}', f'tail{i-1}' if i else 'hips', TL[i])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.pair('ear', 'head', h(.092, .082, -.075))
K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, 1.10, .42, NK, NK[0], TL
b.ell('chest', [0, .960, .250], [.120, .205, .235], .08, rot(-10)); b.ell('chest', [0, .985, .405], [.077, .130, .098], .08, rot(-16)); b.ell('chest', [0, 1.120, .200], [.046, .066, .165], .07, rot(6))
b.ell('chest', [.070, 1.015, .300], [.046, .185, .100], .09, rot(-22, 0, 7)); b.cap('chest', [.034, .905, .365], [.078, .790, .285], .064, .048, .14); b.ell('chest', [0, .872, .300], [.064, .060, .110], .10)
for i in range(2): b.slab('neck' if i == 0 else 'neck1', NK[i], NK[i + 1], (.108, .070)[i], (.070, .056)[i], V(1, 0, 0), .76, .17)
b.slab('neck1', NK[2], h(0, -.02, -.07), .058, .070, V(1, 0, 0), .84, .08); b.cap('chest', V(0, 1.01, .32), NK[0] + V(0, .06, .05), .094, .074, .15)
b.cap('neck', V(.050, 1.47, .570), V(.080, 1.06, .390), .020, .034, .075); b.cap('chest', V(.046, 1.150, .165), V(.086, .950, .345), .018, .022, .070)  # one long line of muscle from the ear to the shoulder
# forelegs: long and fine
b.ell('faR', lerp(F[0], F[1], .45) + V(.006, 0, -.004), [.046, .140, .074], .045, rot(-28, 0, 3)); b.cap('faR', F[0], F[1], .052, .042, .05); b.ell('fbR', lerp(F[1], F[2], .20) + V(.004, 0, .004), [.037, .115, .047], .035, rot(-7)); b.cap('fbR', F[1], F[2], .039, .023, .035); b.ell('fbR', F[1] + V(0, .012, -.028), [.022, .036, .026], .03)
b.ell('fcR', F[2] + V(0, .002, .004), [.0270, .040, .0285], .02); b.cap('fcR', F[2], F[3], .0225, .0195, .025)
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
hoof('fdR', F[3], .96)
# the whole animal as it would be: only a guide that the mist flows along; and then the part of it that is really there
front = len(b.p); b.cap('spine', [0, 1.000, .10], [0, 1.050, -.34], .130, .108, .10); b.ell('spine', [0, .950, -.02], [.106, .120, .235], .08, rot(5)); b.ell('hips', [0, 1.080, -.450], [.112, .130, .185], .09); b.ell('hips', [.066, .985, -.470], [.076, .185, .150], .06, rot(-16, 0, 5))
b.ell('baR', lerp(R_[0], R_[1], .50) + V(.004, 0, -.010), [.068, .190, .118], .06, rot(-28, 0, 5)); b.cap('baR', R_[0], R_[1], .072, .052, .06); b.slab('bbR', R_[1], R_[2] + V(0, .010, .004), .070, .036, V(1, 0, 0), .76, .05); b.cap('bcR', R_[2], R_[3], .034, .024, .03); b.cap('bdR', R_[3], R_[3] + V(0, -.07, .03), .024, .012, .02)
b.chain(['hips', 'tail0', 'tail1', 'tail2', 'tail3', 'tail4', 'tail4'], [V(0, 1.08, -.50), *TL[1:]], [.075, .066, .072, .078, .070, .050, .028, .010], .05)
GUIDE = b.arrays(); del b.p[front:]
b.cap('spine', [0, 1.000, .10], [0, 1.045, -.17], .124, .080, .09); b.cap('spine', [0, 1.045, -.17], [0, 1.080, -.40], .080, .010, .05); b.ell('spine', [0, .945, .03], [.094, .110, .170], .08, rot(8))

# ------------------------------------------------------------------ head: drawn with few lines, wide at the eyes, a small quiet muzzle
c_, e_ = K._c, K._e; K.nz = .46
e_('head', (0, .034, -.035), (.112, .118, .150), .06); e_('head', (0, .064, .070), (.082, .056, .130), .07); c_('head', (0, .022, .10), (0, -.044, .390), .070, .034, .08); e_('head', (.054, -.040, .015), (.050, .088, .118), .05); c_('head', (0, .040, .14), (0, -.022, .375), .026, .016, .03)
e_('head', (0, -.056, .420), (.0285, .024, .026), .030); c_('head', (.052, .082, .170), (.112, .070, .060), .014, .018, .045)
c_('jaw', (0, -.072, .02), (0, -.082, .350), .052, .022, .05); e_('jaw', (0, -.083, .376), (.0215, .016, .028), .024)
b.cut('head', h(.0165, -.050, .443), V(.0052, .0070, .012) * H, .005 * H, rot(0, 30, 30)); K.mouth(-.0760, .25, .47, .0008, .2, -8.); b.p.pop(); K.nos = []
def ear(P, prof, w, n_dir, flat=.38, wall=.0185, seg=36):
    """A long leaf of an ear: a thin hollow shell on its own bone."""
    C = catmull([h(*p) for p in P], seg); s = np.linspace(0, 1, seg); R = PchipInterpolator(*prof)(s) * w * H; f = []
    for i in range(seg): T = unit(C[min(seg - 1, i + 1)] - C[max(0, i - 1)]); f.append(unit(V(*n_dir) - T * np.dot(V(*n_dir), T)))
    for i in range(seg - 1): b.slab('earR' if i > 3 else 'head', C[i], C[i + 1], R[i], R[i + 1], f[i], flat, (.045 if i < 4 else .010) * H)
    for i in range(5, seg - 4):
        o0, o1 = R[i] * flat * .92, R[i + 1] * flat * .92; rm = (R[i] + R[i + 1]) / 2; ti = max(rm * flat * 1.92 - wall, .006); b.slab('earR', C[i] + f[i] * o0, C[i + 1] + f[i] * o1, R[i] * .82, R[i + 1] * .82, f[i], ti / (rm * .82), .014 * H, -1)
    return C, R, np.array(f)
EAR = ear([(.080, .082, -.065), (.140, .125, -.110), (.225, .165, -.190), (.310, .190, -.290), (.385, .195, -.395)], ([0, .12, .42, .72, .90, 1], [.44, .62, 1., .72, .40, .16]), .074, (.55, .10, .80))
# eyes: large, deep, in real sockets
EA, EL, EZ, ET_ = V(.100, .020, .128), (.78, .04, .63), .088, 2.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H; pf = K.drop(b.arrays(), h(*EA)[None], ed)[0] - ed * .014 * H; EO = pf + ed * .002 * H
b.slab('head', pf - ed * .012 * H, pf + ed * .16 * H, 1.26 * ez, 1.26 * ez, ev, .62, .022 * H, -1); b.ell('head', pf - ed * .080 * H, [1.42 * ez, 1.05 * ez, .084 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.12, -.24), (-.74, .20), (-.08, .46), (.56, .42), (1.16, .04), (.88, -.30), (.36, -.50), (-.22, -.54), (-.80, -.42)]
BALL = lambda x, y: (-.074 + .084 * np.sqrt(np.clip(1 - (x / 1.42) ** 2 - (y / 1.05) ** 2, .02, 1))) * H
on_eye = lambda x, y: EO + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .070, [.0026, .0056, .0084, .0098, .0098, .0080, .0040]), ([ALM[4], *ALM[5:], ALM[0]], .080, [.0030, .0048, .0060, .0064, .0058, .0046, .0030])):
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 21)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 21), np.linspace(0, 1, 7), rad) * H
    for i in range(20): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .007 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET_, lid=0, paint=dict(top='#2a1250', low='#1a0a30', pupil='#1a0a33', lash='#12061f', slit=.60, tall=.46, iris=(.02, -.01, .86), edge=.10, glow=.05))
K.dec[-1]['o'] = EO
import hero
HILL = lambda x, a, k: a + .075 * np.sin(x * 5.3 + k * 2.) + .035 * np.sin(x * 11.1 + k * 5.)
from eyes import alive
def dawn_eye(x, y, shape, base=hero.eye_paint, **k):
    """The country behind the gate, small and round: dawn sky, a low sun, a dark range of hills that is also the level pupil, and its lake."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.07, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; X, Y = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X, Y)
    I = ramp(['#ffe9ae', '#ffbf90', '#f58cb0', '#b45cc8', '#5a34a8', '#2c1a6a'], np.clip((Y + .42) / 1.05, 0, 1).ravel()).reshape(x.shape + (3,)); an = np.arctan2(Y, X); I = I * (1 + .07 * np.sin(an * 34) * smooth(.45, .8, r))[..., None]
    pm = smooth(1.10, .90, np.hypot(X / .33, (Y + .02) / .43)); I = mix(I, hexc('#160830'), pm); far_ = HILL(X * .8, -.40, 4.) * 1.; near_ = HILL(X * .8, -.58, 1.) * 1.; I = mix(I, hexc('#8f4aa8'), smooth(.014, -.014, Y - far_) * .92); I = mix(I, hexc('#2a1050'), smooth(.014, -.014, Y - near_))
    I = mix(I, hexc('#2a1250'), smooth(.93, 1.04, r)); rgb = mix(c[..., :3], I, ins)
    return alive(np.dstack([rgb, c[..., 3:]]), mix(e * 0, I * .50, ins), x, y, iris=(ix, iy, ir), light=(-.30, .30), calm=1, edge=.10)
hero.eye_paint = dawn_eye
def seat_eyes(iris, one, S=512, base=K._eyes):
    d = base(iris, one, S); n = len(d['v']) // 2; X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37)); v = on_eye(X.ravel(), Y.ravel()) + ed * .0022; N = np.cross(np.gradient(v.reshape(37, 49, 3), axis=1), np.gradient(v.reshape(37, 49, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[n // 2] @ ed > 0 else -N
    d['v'], d['n'] = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([N, N * V(-1, 1, 1)]); d['rough'] = .42; return d
K._eyes = seat_eyes
_a = np.radians(74); hd = V(0, np.sin(_a), -np.cos(_a)); hb = V(0, np.cos(_a), np.sin(_a)); H0 = h(0, .125, -.040); b.cap('head', H0 + V(.034, -.045, 0), H0 + V(.039, .014, 0), .042, .0355, .034)  # bone pegs under the horns
K.freeze()
_c = catmull(np.c_[np.array(ALM[1:5]), np.zeros(4)], 60)[:, :2]
for t_, l_ in ((.66, .55), (.82, .75), (.97, .95)):  # three long lashes that sweep back from the outer corner
    q_ = _c[int(t_ * 59)] + np.array([0., .085]); p_ = on_eye(q_[0], q_[1]) + ed * .013 * H; L_ = .062 * l_ * H; K.hard2([p_ - ed * .004 - eu * .01, p_ + (ed * .30 + eu * .40 + ev * .10) * L_, p_ + (ed * .26 + eu * .90 + ev * .22) * L_, p_ + (ed * .10 + eu * 1.35 + ev * .44) * L_], [.0044, .0042, .0028, .0004], 'lash', 'head', n=11, seg=6)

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
def softw(v): sd = np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in nm_]); return np.c_[_soft(GUIDE, np.asarray(v, float), len(nm_), sd), np.zeros((len(v), len(b.bones) - len(nm_)), np.float32)]
def skinw(v):
    n = [q[0] for q in b.bones]; j = {q: i for i, q in enumerate(n)}; o = lambda q, c: j[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in j else j[q]; return forge.skin(K.base, np.asarray(v, float), len(n), np.array([[o(q, 'L'), o(q, 'R')] for q in n]))
def beamw(v, sl):
    """The stream: it starts with the gate (head) and is then carried by its own bone."""
    t = np.asarray(sl, float).ravel(); t = np.clip(t - 2 * np.floor(t / 2 + 1e-4), 0, 1); k = smooth(.03, .24, t); n = [q[0] for q in b.bones]; W = np.zeros((len(v), len(n)), np.float32); W[:, n.index('head')] = 1 - k; W[:, n.index('veil0')] = k; return W
def softw_(v, sl): q = list(K.pi)[int(np.floor(np.asarray(sl).ravel()[0] / 2 + 1e-4))]; return softw(v) if q in VEILS else skinw(v) if q == 'ink' else beamw(v, sl) if q == 'beam' else None
K.softw = softw_
class SoftMesh(kit.Mesh):
    def add(s, v, f, mat, sl=None, w=None): q = K.softw(v, sl) if mat == 8 else None; super().add(v, f, mat, sl, w if q is None else q)
kit.Mesh = SoftMesh


# ------------------------------------------------------------------ the gate: two crystal horns, and the other country between them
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
GH = .96; GP = PchipInterpolator([0, .12, .28, .46, .64, .80, .92, 1.], [.036, .100, .168, .200, .182, .122, .054, .004]); lean_ = lambda t: -.060 * np.sin(pi * np.clip(t, 0, 1) ** .9)
gate = lambda x, t, z=0.: H0 + np.multiply.outer(np.asarray(t) * GH, hd) + np.multiply.outer(lean_(np.asarray(t)) + z, hb) + np.multiply.outer(np.asarray(x) * 1., V(1, 0, 0))
crystal_horn([gate(.036, -.05), *[gate(GP(t), t) for t in np.linspace(0, .985, 16)], gate(-.020, 1.060)], [.036, .0350, .0320, .0290, .0265, .0240, .0195, .0130, .0014], 'horn', 'head', n=60)
def pane(top, zoff, pal, n=44, m=13, t0=.0, inner=lambda t: -.013 * smooth(1., .84, np.clip(t, 0, 1)) + .026 * smooth(.17, .07, np.clip(t, 0, 1))):  # narrow at the foot, so that no skin next to it counts as window
    """A flat piece of the picture, cut out along its upper edge and seen from both sides. top(x) gives the height, None: fills the arch."""
    T, X = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m) if top is not None else np.r_[-1., np.linspace(-.955, .955, m - 2), 1.], indexing='ij')
    if top is None: t = t0 + T * (.992 - t0); x = X * np.maximum(GP(t) - inner(t), .0005)
    else: xw = X * .214; tp = top(xw); t = t0 + T * (tp - t0); x = np.clip(xw, -(GP(np.clip(t, 0, 1)) - inner(t)), GP(np.clip(t, 0, 1)) - inner(t))
    for sd in (1, -1):
        v = gate(x.ravel(), t.ravel(), zoff * sd + .0012 * sd); f = []
        for i in range(n - 1):
            for j in range(m - 1): a, c = i * m + j, (i + 1) * m + j; f += [[a, a + 1, c], [a + 1, c + 1, c]]
        f = np.array(f); e = v[f[len(f) // 2]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ hb * sd > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[t.ravel() * .99 + 2 * K.T(pal), (x.ravel() / .42 + .5)]), 8, 'head', False))
hill_ = lambda a, k, s: (lambda x: a + s * (.050 * np.sin(x * 17 + k) + .030 * np.sin(x * 37 + 2.3 * k) + .010 * np.sin(x * 81 + k * 4)))
pane(None, .0, 'sky', t0=.02); pane(hill_(.300, 1.2, .8), .007, 'hill', n=8, m=41, t0=.02); pane(hill_(.205, 3.1, .7), .013, 'hill', n=8, m=41, t0=.02)

# ------------------------------------------------------------------ mist: slow round tongues with an outline of gold ink
def mote(c, r, bone, pal='mote', mirror=False):
    n, m = 7, 8; a, q = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3) * r + V(*c); f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; K.parts.append(((v, np.array(f), np.c_[np.full(len(v), .6 + 2 * K.T(pal)), np.zeros(len(v))]), 8, bone, mirror))
WPF = PchipInterpolator([0, .08, .26, .50, .74, .90, 1], [.25, .62, 1., .92, .60, .28, .02]); NS = 8
def tongue(C, N, w, pal, bone, flat=.36, mirror=True, prof=WPF, wob=0., t0=0., t1=1., ink=True):
    """A tongue of mist along C: lens-shaped across, soft at both ends. The two sharp sides carry the ink line."""
    m = len(C); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N = unit3(N - T * (N * T).sum(1, keepdims=True)); S = np.cross(T, N); W = prof(t) * w * (1 + .10 * np.sin(t * 13 + wob)); a = np.arange(NS) / NS * 2 * pi; ca, sa = np.cos(a), np.sin(a); ca = np.sign(ca) * np.abs(ca) ** .9
    v = (C[:, None] + (S[:, None] * ca[None, :, None] + N[:, None] * (sa * flat)[None, :, None]) * W[:, None, None]).reshape(-1, 3); f = []
    for i in range(m - 1):
        for q in range(NS): p = (q + 1) % NS; f += [[i * NS + q, (i + 1) * NS + q, i * NS + p], [i * NS + p, (i + 1) * NS + q, (i + 1) * NS + p]]
    f = np.array(f); e = v[f[NS]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - C[1]) > 0 else f[:, ::-1]; x = np.abs(np.arange(NS) / NS * 2 - 1) if ink else np.full(NS, .5); K.parts.append(((v, f, np.c_[np.repeat(lerp(t0, t1, t), NS) * .995 + 2 * K.T(pal), np.tile(x, m)]), 8, bone, mirror))
rooted = lambda C: np.vstack([C[:1] - grads(K.base, C[:1]) * (field(K.base, C[:1])[:, None] + .022), C])
def hug(ctrl, lift=.004, m=44, A=GUIDE, it=6):
    """A smooth line through the control points that lies on the guide animal at a given height."""
    q = catmull([V(*p) for p in ctrl], m); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; s_ /= s_[-1]; q = np.stack([np.interp(np.linspace(0, 1, m), s_, q[:, k]) for k in range(3)], 1); L_ = np.broadcast_to(lift, (m,)) if np.ndim(lift) == 0 else np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(lift)), lift)
    for _ in range(it): q = q - grads(A, q) * (field(A, q) - L_)[:, None]; q[1:-1] = q[1:-1] * .4 + (q[:-2] + q[2:]) * .3
    return q, unit3(grads(A, q))
def bp(z, a): c = V(0, 1.01, z); return K_hit(c, V(np.sin(np.radians(a)), np.cos(np.radians(a)), 0))
def K_hit(c, d): t = np.linspace(.42, 0, 900); f = field(GUIDE, c + d * t[:, None]); return c + d * t[np.argmax(f < 0)]
LEG = catmull([R_[0] + V(.0, .02, 0), R_[1], R_[2], R_[3], R_[3] + V(0, -.085, .035)], 200); LT = unit3(np.gradient(LEG, axis=0))
def lp(t, psi, r=.07): i = int(np.clip(t, 0, 1) * 199); o = V(1, 0, 0); bk = unit(np.cross(LT[i], o)); bk = bk if bk[2] < 0 else -bk; q = np.radians(psi); return LEG[i] + (o * np.cos(q) + bk * np.sin(q)) * r
TAIL = catmull([V(0, 1.08, -.50), *TL[1:]], 200); TT_ = unit3(np.gradient(TAIL, axis=0))
def tp(t, psi, r=.06): i = int(np.clip(t, 0, 1) * 199); o = V(1, 0, 0); up = unit(np.cross(o, TT_[i])); up = up if up[1] > 0 or abs(up[1]) < .2 else -up; q = np.radians(psi); return TAIL[i] + (up * np.cos(q) + o * np.sin(q)) * r
FLOW = [  # control points, width, mirrored
    ([bp(.10, 26), bp(-.12, 32), bp(-.34, 40), bp(-.52, 56), lp(.20, 80), lp(.36, 74), lp(.50, 96), lp(.60, 120, .10)], .048, True),
    ([bp(.08, 54), bp(-.14, 60), bp(-.34, 66), lp(.10, 20), lp(.26, 14), lp(.42, 20), lp(.58, 50), lp(.74, 90), lp(.90, 120, .05)], .050, True),
    ([bp(.05, 80), bp(-.12, 86), bp(-.26, 92), lp(.14, -44), lp(.30, -50), lp(.46, -34), lp(.62, 0), lp(.80, 20), lp(.97, 10, .03)], .046, True),
    ([bp(.08, 106), bp(-.08, 112), bp(-.22, 118), lp(.30, -84), lp(.44, -100), lp(.60, -90), lp(.78, -60), lp(.92, -80, .04)], .036, True),
    ([bp(.10, 134), bp(-.06, 140), bp(-.20, 146), bp(-.33, 148) + V(.01, -.05, 0), bp(-.44, 150) + V(.03, -.13, -.02)], .038, True),
    ([lp(.12, 150), lp(.28, 170), lp(.44, 200), lp(.60, 230), lp(.78, 250), lp(.95, 280, .03)], .034, True),
    ([bp(.12, 0), bp(-.12, 0), bp(-.36, 0), tp(.10, 0), tp(.30, 8), tp(.52, -14), tp(.76, 10), tp(.98, 0, .02)], .052, False),
    ([bp(.06, 13), bp(-.18, 16), bp(-.42, 24), tp(.12, 62), tp(.30, 74), tp(.50, 60), tp(.70, 84), tp(.90, 70, .03)], .044, True),
    ([bp(-.16, 46), bp(-.38, 54), bp(-.56, 72), tp(.16, 118), tp(.32, 128), tp(.48, 116), tp(.64, 130), tp(.80, 120, .06)], .040, True),
    ([bp(-.52, 100), tp(.08, 165), tp(.24, 178), tp(.42, 170), tp(.58, 190), tp(.74, 180, .07)], .038, False)]
ENDS = []
for k, (ct, w, mir) in enumerate(FLOW): C, N = hug(ct, [.0, .004, .010, .012, .010, .008, .010], m=42); tongue(*((rooted(C), np.vstack([N[:1], N])) if ct[0][2] > -.1 else (C, N)), w, 'fog', 'hips', mirror=mir, wob=k * 1.7); ENDS.append(C[-1])
# the mane: fog that runs out of the foot of the gate and drifts back from the neck
CR = catmull([h(0, .150, -.075), h(0, .095, -.150), K.hit(NK[2] + V(0, .04, 0), V(0, .30, -1), .4)[0], K.hit(lerp(NK[1], NK[2], .5), V(0, .30, -1), .4)[0], K.hit(NK[1], V(0, .55, -1), .4)[0], K.hit(NK[0], V(0, 1, -.75), .4)[0], K.hit(V(0, 1.03, .16), V(0, 1, 0), .4)[0]], 200) * V(0, 1, 1)
def drift(u, L, side, lift, ph, m=40):
    """From the crest up and back, then level, then slowly down in one long wave; the tip turns up again."""
    p = CR[int(np.clip(u, 0, 1) * 199)]; t = np.linspace(0, 1, m); an = np.radians(np.interp(t, [0, .14, .34, .58, .80, 1.], [38 + lift, 14 + lift * .6, -30, -44 + 10 * np.sin(ph), -16, 46 + 24 * np.sin(ph * 2)])); D = np.c_[side * (.55 * smooth(.0, .16, t) * smooth(.50, .26, t) + .12 * np.sin(5 * t + ph)), np.sin(an), -np.cos(an)]; D = unit3(D); C = p - V(0, 0, -.02) + np.cumsum(D, 0) * L / m
    q = C.copy(); need = np.interp(t, [0, .1, .3, 1], [-.02, .008, .016, .02])
    for _ in range(5): d = field(K.base, q); q = q + grads(K.base, q) * np.clip(need - d, 0, None)[:, None]; q[1:-1] = q[1:-1] * .5 + (q[:-2] + q[2:]) * .25
    N = np.cross(unit3(np.gradient(q, axis=0)), V(0, 0, 0) + np.tile(V(1, 0, 0), (m, 1))); N = unit3(N * .75 + V(side * .9 if side else .3, 0, 0)); return q, N
MA = [(.05, .92, 0, 14, .3, .060), (.10, .84, 1, 6, 1.1, .062), (.10, .80, -1, 4, 1.9, .060), (.24, .86, 0, 10, 2.6, .066), (.30, .74, 1, 2, .7, .062), (.32, .78, -1, 4, 1.5, .062), (.46, .76, 0, 6, 3.3, .066), (.52, .66, 1, 0, 2.1, .060), (.54, .68, -1, 2, 2.9, .060), (.68, .66, 0, 4, .9, .062), (.76, .58, 1, 0, 3.6, .054), (.78, .60, -1, 0, .2, .054), (.90, .60, 0, 6, 1.6, .056)]
for k, (u, L, sd, lf, ph, w) in enumerate(MA):
    G, Ng = drift(u, L * 1.12, sd, lf, ph); tm = np.linspace(0, 1, 40); MA[k] = G
    for j in range(4):  # each lock is four threads that start side by side and run together
        o = (j - 1.5); C, N = drift(min(1., max(0., u + o * .020)), L * (1.12 - .10 * ((j * 3 + k) % 4)), sd + .5 * (o > 0) - .5 * (o < 0), lf + 7 * o, ph + .5 * o); k_ = .72 * smooth(.10, .85, tm); C = C + (np.stack([np.interp(tm * (1 - .06 * ((j * 3 + k) % 4)), tm, G[:, q]) for q in range(3)], 1) + V(.012 * o * (1 if sd >= 0 else -1), .010 * o, 0) - C) * k_[:, None]; i27 = np.linspace(0, 39, 27).round().astype(int); tongue(rooted(C[i27]), np.vstack([N[:1], N[i27]]), w * (.62, .78, .70, .55)[j], 'mane', 'neck', flat=.42, mirror=False, wob=k * 2.3 + j, ink=j == 0)
for sg in (1, -1):  # two small streams fall forward over the temples and round the ears
    C = catmull([h(sg * .100, .050, -.050), h(sg * .128, .018, -.080), h(sg * .134, -.012, -.125), h(sg * .120, -.040, -.190), h(sg * .135, -.130, -.270), h(sg * .165, -.160, -.360)], 40); N = unit3(np.c_[np.full(40, sg * 1.), np.full(40, .4), np.full(40, .2)]); q = C.copy()
    for _ in range(5): d = field(K.base, q); q = q + grads(K.base, q) * np.clip(.006 - d, 0, None)[:, None]; q[1:-1] = q[1:-1] * .5 + (q[:-2] + q[2:]) * .25
    tongue(rooted(q), unit3(grads(K.base, rooted(q))), .020, 'mane', 'neck1', flat=.45, mirror=False, wob=sg)
# ankles of the forelegs: the fog takes them too
for k, (a0, y0, y1, r_, l_) in enumerate(((.6, .36, .12, .030, .15), (2.7, .30, .085, .031, .19), (4.8, .40, .20, .031, .12))):
    t = np.linspace(0, 1, 34); q = a0 + 3.4 * t; cx = np.interp(lerp(y0, y1, t), [.125, .405], [F[3][2], F[2][2]]); pe = smooth(.45, 1., t); C = np.c_[F[3][0] + np.sin(q) * r_ * (1 - pe * .5), lerp(y0, y1, t) + .03 * pe ** 2, cx + np.cos(q) * r_ * (1 - pe) - (l_ + .02) * pe ** 1.3]; tongue(C, C - np.c_[np.full(34, F[3][0]), C[:, 1], cx], .020, 'fog', 'fcR', mirror=True, wob=k)
# small lights that drift in the mist
rng = np.random.default_rng(6)
for i in range(26): C = MA[i % len(MA)]; p = C[int(rng.uniform(.25, .98) * 39)] + rng.normal(0, .022, 3) + V(0, .025, 0); mote(p, rng.uniform(.0055, .0135), 'neck')
for z_, y_, x_, r in ((-.24, 1.02, .02, .013), (-.36, 1.08, -.03, .009), (-.46, .98, .04, .015), (-.33, .95, .05, .008), (-.55, 1.05, .0, .010), (-.44, 1.13, .02, .007), (-.30, .90, .06, .010)): mote((x_, y_, z_), r, 'hips')
for i in range(12): t = rng.uniform(.15, 1.); mote(TAIL[int(t * 199)] + rng.normal(0, .055, 3), rng.uniform(.0045, .0100), f'tail{min(4, int(t * 5))}')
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
# hoofprints of light, still hanging where it stepped
for i, (c, sz, yw, tl) in enumerate(((V(.240, .080, -.760), 1.55, 10, 48), (V(-.060, .190, -1.080), 1.45, -8, 48), (V(.300, .330, -1.180), 1.36, 14, 50), (V(.060, .540, -1.430), 1.24, 0, 50), (V(.340, .720, -1.560), 1.12, 16, 52))):
    B(f'orb{i}', ('hips', 'hips', 'spine', 'spine', 'tail0')[i], c); R = rot(tl, 42 + yw, 0); L2 = [];
    for sd in (-1, 1):  # two halves of a cloven hoof
        a = np.linspace(0, 2 * pi, 22, endpoint=False); px = np.where(np.sin(a) * sd > 0, .0265, .0100) * np.sin(a) * (1 - .30 * np.clip(np.cos(a), 0, 1) ** 2); pz = -.050 * np.cos(a) * np.where(np.cos(a) > 0, 1.1, .8); q = np.c_[sd * .0155 + px, pz * 0, -pz] * sz; v = np.vstack([q, [[sd * .020 * sz, .0075, 0]], [[sd * .020 * sz, -.0075, 0]]]) @ R.T + c; f = np.array([z for j in range(22) for z in ([j, (j + 1) % 22, 22], [(j + 1) % 22, j, 23])]); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (R @ V(0, 1, 0)) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(24, .5) + 2 * K.T('print'), np.zeros(24)]), 8, f'orb{i}', False))

# ------------------------------------------------------------------ her power: the gate is open
CR_, CT_ = V(.67, 0, -.74), V(.74, 0, .67)   # right and near, as the picture sees her
def coil(P_, m=74, ph=0., wr=0., wy=0., f=3.):
    """A line round the body. Points: angle (0 right in the picture, 90 behind, 180 left, 270 in front), height, distance, middle (z)."""
    q = catmull([V(a / 60., y, d) for a, y, d, _ in P_], m); zc = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(P_)), [p[3] for p in P_]); a = np.radians(q[:, 0] * 60.); t = np.linspace(0, 1, m); d = q[:, 2] + wr * np.sin(f * 2 * pi * t + ph) * smooth(0, .2, t); y = q[:, 1] + wy * np.cos(f * 2 * pi * t + ph) * smooth(0, .2, t)
    return np.c_[(CR_[0] * np.cos(a) - CT_[0] * np.sin(a)) * d, y, (CR_[2] * np.cos(a) - CT_[2] * np.sin(a)) * d + zc]
G0 = gate(0., .40, .016); gz = float(G0[2]); gy = float(G0[1]); B('veil0', 'chest', V(0, 1.0, 0.)); BPF = PchipInterpolator([0, .05, .20, .55, .85, 1], [.10, .55, 1., .95, .50, .02])
SP = [(178, gy, .012, gz), (182, gy + .06, .20, gz - .02), (150, gy - .10, .40, gz - .10), (95, gy - .42, .52, gz - .25), (30, 1.34, .60, .02), (-25, 1.06, .62, .02), (-80, .82, .62, .02), (-140, .60, .66, .0), (-200, .42, .69, -.04), (-270, .25, .71, -.08), (-335, .11, .72, -.10), (-395, .035, .71, -.12)]
from scipy.ndimage import gaussian_filter1d
MC = gaussian_filter1d(coil(SP, m=420), 14, axis=0, mode='nearest'); MC = np.vstack([G0, MC[6:]]); MC = gaussian_filter1d(MC, 5, axis=0, mode='nearest'); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(MC, axis=0), axis=1))]; MC = np.stack([np.interp(np.linspace(0, 1, 150), q / q[-1], MC[:, k]) for k in range(3)], 1); MT = unit3(np.gradient(MC, axis=0)); MO = unit3((MC - np.c_[np.zeros(150), MC[:, 1], np.full(150, -.02)]) + 1e-6); MO = unit3(MO - MT * (MO * MT).sum(1, keepdims=True)); MU = np.cross(MT, MO); ST = []
for w, ox, oy, t1 in ((.0056, 0, 0, 1.), (.0040, .5, 1., .91), (.0040, -.4, -1., .82), (.0032, .9, 2., .73), (.0032, -.8, -2., .64)): n_ = int(150 * t1); tt = np.linspace(0, t1, n_); sp = (.004 + .030 * smooth(0, .55, tt))[:, None]; C = MC[:n_] + (MO[:n_] * ox + MU[:n_] * oy) * sp; tube(C, w * (.35 + .65 * smooth(0, .10, tt / t1)) * (1 - .62 * smooth(.45, 1., tt / t1)), V(0, 1, 0), 'beam', 'veil0', seg=6, s1=t1); ST.append((C[-1], w))
rp = np.random.default_rng(21)
for i in range(24): t = rp.uniform(.10, .97); c = MC[int(t * 149)]; mote(c + rp.normal(0, .034, 3) + V(0, .02, 0), rp.uniform(.0045, .0115), 'veil0')
# the circle on the ground: her face marks, copied down and very large, and round them her own signs
RC = V(0, .012, -.12); B('ring0', 'root', RC); R1, R2 = .740, .585; flat_ = lambda a, r_: RC + V(np.sin(a), 0, np.cos(a)) * r_; UP = V(0, 1, 0)
for r_, th in ((R1, .0072), (R1 - .022, .0030), (R2, .0050)): tube([flat_(a, r_) for a in np.linspace(0, 2 * pi, 84, endpoint=False)], th, UP, 'rune', 'ring0', seg=5, closed=True)
def sign(M, k, z_, bone='ring0', n=UP):
    """Her signs, invented for this family: moon, star, sun with a dot, three lights, drop, spiral, gate with a dot."""
    ln = lambda P, r=.13, cl=False: tube([M(x, y) for x, y in P], np.full(len(P), r * z_) if cl else r * z_ * (1 - .75 * np.abs(np.linspace(-1, 1, len(P))) ** 3), n, 'rune', bone, seg=5, closed=cl); dot = lambda x, y, r=.2: mote(M(x, y), r * z_, bone, 'rune'); arc = lambda a0, a1, r=.8, m=11: [(r * np.cos(np.radians(q)), r * np.sin(np.radians(q))) for q in np.linspace(a0, a1, m)]
    if k == 0: q = np.linspace(-1, 1, 12); tube([M(.8 * np.cos(np.radians(180 + 118 * u)) + .1, .8 * np.sin(np.radians(180 + 118 * u))) for u in q], z_ * (.03 + .25 * (1 - q ** 2) ** .8), n, 'rune', bone, seg=5)
    if k == 1:
        P = [((1.06 if j % 2 == 0 else .48) * np.sin(j * pi / 8), (1.06 if j % 2 == 0 else .48) * np.cos(j * pi / 8)) for j in range(16)]; v = np.array([M(*p) for p in P] + [M(0, 0) + V(*n) * .25 * z_, M(0, 0) - V(*n) * .10 * z_]); f = np.array([q for j in range(16) for q in ([j, (j + 1) % 16, 16], [(j + 1) % 16, j, 17])]); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ V(*n) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(18, .5) + 2 * K.T('rune'), np.zeros(18)]), 8, bone, False))
    if k == 2: ln(arc(0, 360, .74, 15)[:-1], .11, True); dot(0, 0, .22)
    if k == 3: [dot(x, y, .20) for x, y in ((-.62, -.38), (0, .55), (.62, -.38))]
    if k == 4: ln([(.56 * np.sin(q) * np.sin(q / 2) ** 1.3, .88 * np.cos(q)) for q in np.linspace(0, 2 * pi, 14)[:-1]], .11, True)
    if k == 5: ln([((.10 + .74 * q) * np.cos(9.6 * q + 1.), (.10 + .74 * q) * np.sin(9.6 * q + 1.)) for q in np.linspace(0, 1, 17)], .11)
    if k == 6: ln([(-.55, -.8), (-.52, -.2), (-.30, .42), (0, .95), (.30, .42), (.52, -.2), (.55, -.8)], .12); dot(0, -.05, .22)
for c, w in ST[1:]: sign(lambda x, y, c=c, w=w: c + (V(.67, 0, -.74) * x + V(0, 1, 0) * y) * w * 7., 1, w * 7., 'veil0', V(.74, 0, .67))
rb = (R1 + R2) / 2 - .010; zs = .044
for i in range(16):
    a = 2 * pi * i / 16 + .13; c = flat_(a, rb); o = V(np.sin(a), 0, np.cos(a)); s_ = V(np.cos(a), 0, -np.sin(a)); sign(lambda x, y, c=c, o=o, s_=s_: c + (s_ * x + o * y) * zs, (6, 3, 1, 5, 0, 3, 4, 2)[i % 8], zs)
gl = lambda P, r=.0060: tube([RC + V(x, 0, y) for x, y in catmull([V(*p, 0) for p in P], 34)[:, :2]], r * (1 - .7 * np.abs(np.linspace(-1, 1, 34)) ** 4), UP, 'rune', 'ring0', seg=5)
for sg in (1, -1): gl([(sg * .055, -.44), (sg * .165, -.24), (sg * .215, .0), (sg * .150, .26), (-sg * .022, .50)], .0105); gl([(sg * .030, -.36), (sg * .125, -.20), (sg * .165, .0), (sg * .110, .20), (0, .37)], .0040)
mote(RC + V(0, .002, .02), .034, 'ring0', 'rune'); tube([RC + V(np.sin(a) * .068, 0, .02 + np.cos(a) * .068) for a in np.linspace(0, 2 * pi, 28, endpoint=False)], .0040, UP, 'rune', 'ring0', seg=5, closed=True)
for sg in (1, -1): gl([(sg * (.330 + .105 * np.cos(q)), .150 * np.sin(q)) for q in np.linspace(-1.5, 1.5, 9)], .0110); gl([(sg * (.318 + .080 * np.cos(q)), .125 * np.sin(q)) for q in np.linspace(-1.3, 1.3, 9)], .0040); [mote(RC + V(sg * .345, .002, y), .012, 'ring0', 'rune') for y in (.21, -.21)]
# gold ink draws what is missing: the far hind leg is finished down to the hoof, on the near one the line is still running
LR_ = lambda t: float(np.interp(t, [0, .2, .35, .5, .65, .8, .93, 1.], [.150, .118, .088, .062, .046, .040, .044, .050]))
def ink(C, r=.0052, tip=False): C = np.asarray(C); m = len(C); t = np.linspace(0, 1, m); tube(C, r * (.25 + .75 * smooth(0, .12, t)) * (1 + .35 * np.sin(t * 9.)) * (1. if tip else .25 + .75 * smooth(1., .9, t)), V(1, .2, .1), 'ink', 'hips', seg=5)
FX = V(-1, 1, 1)
ink([lp(t, 92, LR_(t)) * FX for t in np.linspace(.22, .985, 34)]); ink([lp(t, -92, LR_(t)) * FX for t in np.linspace(.30, .985, 34)])
HF = lp(.99, 0, 0.) * FX; ink([HF + V(0, y, z) for y, z in ((.012, .046), (-.022, .066), (-.052, .080), (-.056, .030), (-.050, -.030), (-.016, -.048), (.012, -.044))], .0046); ink([HF + V(0, y, z) for y, z in ((-.004, .052), (-.028, .034), (-.054, .026))], .0036)
C = [lp(t, 92, LR_(t)) for t in np.linspace(.20, .74, 28)]; ink(C, tip=True); mote(C[-1], .0150, 'hips', 'mote'); ink([lp(t, -92, LR_(t)) for t in np.linspace(.28, .56, 18)])
q = np.linspace(0, 1, 40); ink(catmull([bp(-.06, 0) + V(0, .02, 0), bp(-.24, 0) + V(0, .045, 0), V(.0, 1.300, -.42), V(.02, 1.400, -.60), V(.03, 1.375, -.76), V(.03, 1.285, -.76), V(.02, 1.275, -.665), V(.02, 1.335, -.655)], 44), .0050)
sign(lambda x, y: V(.03, 1.500, -.80) + (V(.67, 0, -.74) * x + V(0, 1, 0) * y) * .034, 1, .034, 'hips', V(.74, 0, .67))
# what lay on the ground has lost its weight: three pebbles and the cook's spoon go slowly round her
def pebble(c, r_, bone, sd):
    g = np.random.default_rng(sd); P = unit3(np.array([[x, y, z] for x, y, z in ((0, 1, .5), (0, 1, -.5), (.5, 0, 1), (-.5, 0, 1), (1, .5, 0), (1, -.5, 0), (-1, .5, 0), (-1, -.5, 0), (.5, 0, -1), (-.5, 0, -1), (0, -1, .5), (0, -1, -.5))])) * g.uniform(.75, 1.15, (12, 1)) * V(1.2, .8, 1.) * r_
    from scipy.spatial import ConvexHull; h_ = ConvexHull(P); v, f = [], []
    for tr, eq in zip(h_.simplices, h_.equations): t_ = P[tr]; t_ = t_ if np.cross(t_[1] - t_[0], t_[2] - t_[0]) @ eq[:3] > 0 else t_[::-1]; f.append([len(v), len(v) + 1, len(v) + 2]); v += list(t_)
    v = np.array(v) + V(*c); K.parts.append(((v, np.array(f), np.c_[np.repeat(g.uniform(.2, .95, len(f)), 3) + 2 * K.T('stone'), np.zeros(len(v))]), 8, bone, False))
OB = [(.62, .34, .50), (-.60, .50, .42), (-.66, .38, -.66), (.70, .46, -.52)]
for i, c in enumerate(OB): B(f'orb{5 + i}', 'root', V(*c))
for i, r_ in ((1, .034), (2, .046), (3, .030)): pebble(OB[i], r_, f'orb{5 + i}', i + 3); pebble(V(*OB[i]) + V(.05, .075, -.02), r_ * .45, f'orb{5 + i}', i + 13)
c = V(*OB[0]); d = unit(V(.35, .80, -.45)); fn = unit(V(.74, .1, .67)); fn = unit(fn - d * (fn @ d)); w_ = np.cross(d, fn); tube([c + d * l + fn * z for l, z in ((-.090, .006), (-.055, .002), (-.015, .0), (.020, .004), (.034, .008))], [.0060, .0048, .0040, .0046, .0060], fn, 'spoon', 'orb5', seg=7)
aa, bb = np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, 2 * pi, 18, endpoint=False), indexing='ij'); v = []
for sd in (1, -1): v.append((c + d * .064 + d[None] * (np.cos(bb) * aa * .036).reshape(-1, 1) + w_[None] * (np.sin(bb) * aa * .024 * (1 - .18 * np.cos(bb))).reshape(-1, 1) + fn[None] * ((aa ** 2 - 1) * .012 + .008 + sd * .0014 * (1 - aa ** 6)).reshape(-1, 1)))
for sd, vv in zip((1, -1), v): f = np.array([z for i in range(5) for j in range(18) for z in ([i * 18 + j, (i + 1) * 18 + j, i * 18 + (j + 1) % 18], [i * 18 + (j + 1) % 18, (i + 1) * 18 + j, (i + 1) * 18 + (j + 1) % 18])]); e = vv[f[60]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ fn * sd > 0 else f[:, ::-1]; K.parts.append(((vv, f, np.c_[(1 - aa).ravel() * .4 + .5 + 2 * K.T('spoon'), np.zeros(len(vv))]), 8, 'orb5', False))
nm_all = [q[0] for q in b.bones]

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
turn('hips', 0); turn('spine', 0, 1.5); turn('chest', 2, 4)
stand('b', 'R', -7, .4); stand('b', 'L', 7, .4); stand('f', 'L', -2, 0)
for c, q in zip('abcd', (14, 74, -26, -70)): turn('f' + c + 'R', q)
HY = float(os.environ.get('HY', 30)); turn('neck', 4, HY * .22, 0); turn('neck1', 8, HY * .55, 0); turn('head', -6, HY, 0); turn('jaw', -6, HY, 0)
put('earR', world('head') @ rot(0, 6, 0)); put('earL', world('head') @ rot(0, 18, -6))
turn('tail0', 0, -4); turn('tail1', 0, -10); turn('tail2', 0, -14)

# ------------------------------------------------------------------ gold inlays, lids and ear rims: real shapes with clean edges
def sk(az, y, zc=.05):
    a = np.radians(az); d = V(np.sin(a), 0, np.cos(a)); t = np.linspace(.85, 0, 1200) * H; f = field(K.base, h(0, y, zc) + d * t[:, None]); return h(0, y, zc) + d * t[np.argmax(f < 0)]
def ec(x, y): q = EA + (eu * x + ev * y) * EZ; return float(np.degrees(np.arctan2(q[0], q[2] - .05))), float(q[1])
def inlay(P, w, m=80, prof=(.15, .8, 1., 1., 1., .8, .15), mirror=True, dive=(1, 1)): C = onskin(catmull([V(*p) for p in P], m)); C[1:-1] = (C[:-2] + C[1:-1] * 2 + C[2:]) / 4; sq_ = np.linspace(0, 1, m); C = onskin(C); C = C + grads(K.base, C) * (w * (.05 - 1.5 * (dive[0] * smooth(.16, .0, sq_) + dive[1] * smooth(.84, 1., sq_))))[:, None]; tube(C, w * np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(prof)), prof), V(1, .2, .1), 'ink', 'head', seg=6, mirror=mirror)
SK = lambda pts: [sk(*p) for p in pts]
inlay(SK([(.4, .138), (4.8, .122), (8.6, .100), (9.4, .084), (7., .064), (.4, .040)]), .0030, 40, (.7, 1., 1., 1., 1., .7), dive=(1, 0)); p = onskin([sk(0, .088)])[0]; mote(p * V(0, 1, 1), .0058, 'head', 'ink')
inlay(SK([ec(1.42, -.02), ec(1.78, -.42), ec(1.72, -1.05), ec(1.15, -1.62)]), .0030, 40)
inlay([sk(*ec(1.62, .16)), *[K.hit(lerp(NK[0], NK[2], t), V(1, .05, z_), .3)[0] for t, z_ in ((.98, .30), (.80, .42), (.55, .36), (.28, .16))], K.hit(V(0, 1.05, .33), V(1, .1, 0), .3)[0]], .0036, 120)
for i, (y_, z_) in enumerate(((1.035, .285), (1.010, .245), (.995, .200), (.990, .155), (.990, .110))): mote(K.hit(V(0, y_, z_), V(1, .1, 0), .3)[0], lerp(.0058, .0028, i / 4), 'chest', 'ink', mirror=True)
# the lids: skin that runs from the edge of the eye out to the face, thick, lying on the ball everywhere
A_ = catmull(np.c_[np.vstack([ALM, ALM[:1]]), np.zeros(len(ALM) + 1)], 65)[:-1, :2]; T_ = np.roll(A_, -1, 0) - np.roll(A_, 1, 0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); No = np.c_[-T_[:, 1], T_[:, 0]]; No = No * np.sign((No * (A_ - A_.mean(0))).sum(1).mean()); upl = smooth(-.10, .15, A_[:, 1]); out_ = []
for x_, y_ in A_:
    an = np.arctan2((y_ + .03) / .50, x_ / 1.14)
    for sc in np.linspace(1., .72, 8):
        q = EO + (eu * 1.66 * np.cos(an) + ev * 1.20 * np.sin(an)) * ez * sc; d = K.drop(K.base, q[None], ed)[0]
        if abs(field(K.base, d[None])[0]) < .004: break
    out_.append(d)
out_ = np.array(out_)
for _ in range(3): out_ = (np.roll(out_, 1, 0) + out_ * 2 + np.roll(out_, -1, 0)) / 4
out_ = out_ - grads(K.base, out_) * (field(K.base, out_)[:, None] + .0035); R0_, R1_ = A_ + No * -.035, A_ + No * .060; ball_ = on_eye(R0_[:, 0], R0_[:, 1]) + ed * .0035; edge_ = on_eye(R1_[:, 0], R1_[:, 1]) + ed * (.0095 + .0050 * upl)[:, None]; ts = np.linspace(0, 1, 8); L_ = [ball_, lerp(ball_, edge_, .6) + ed * .0035] + [lerp(edge_, out_, t) + ed * (np.sin(pi * t) ** .8 * (.0085 + .0075 * upl))[:, None] for t in ts]; n_ = len(A_)
v = np.vstack(L_); f = np.array([q for i in range(len(L_) - 1) for j in range(n_) for q in ([i * n_ + j, (i + 1) * n_ + j, i * n_ + (j + 1) % n_], [i * n_ + (j + 1) % n_, (i + 1) * n_ + j, (i + 1) * n_ + (j + 1) % n_])]); e = v[f[n_ * 10]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ ed > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat([0., .06, *(.12 + .87 * ts)], n_) * .995 + 2 * K.T('lid'), np.full(len(v), .5)]), 8, 'head', True))
# a soft round rim on the ears
EC_, ER_, EF_ = EAR; ET3 = unit3(np.gradient(EC_, axis=0)); ES = unit3(np.cross(ET3, EF_)); k0 = 5; rim_ = lambda sg: EC_[k0:] + (ES * sg * (ER_ * .955)[:, None] + EF_ * (ER_ * .38 * .22)[:, None])[k0:]; C = np.vstack([rim_(1), [EC_[-1] + ET3[-1] * ER_[-1] * .95], rim_(-1)[::-1]]); C = catmull(C[::2] if len(C) % 2 else np.vstack([C[::2], C[-1:]]), 96); tm = np.linspace(-1, 1, 96); tube(C, (.0112 - .0036 * (1 - np.abs(tm))) * smooth(1., .90, np.abs(tm)) + .0008, V(0, 1, 0), 'erim', 'earR', seg=7, mirror=True)

# ------------------------------------------------------------------ colour: from jewel to mist, by the distance from the face
def edge(d, w, s=.0016): return smooth(w + s, w - s, d)
def brush(col, C, w0, prof=(.25, .85, 1., .9, .7, .45, .18), dry=.34, glow=0., seed=0):
    """One stroke of a wet brush that lies on the skin: full at the start, split into dry hairs at the end."""
    D = catmull(onskin(catmull(onskin(C), 45)), 600); T_ = cKDTree(D); tn = unit3(np.gradient(D, axis=0)); nn = grads(K.base, D); sd = np.cross(tn, nn); pr = np.interp(np.linspace(0, 1, 600), np.linspace(0, 1, len(prof)), prof)
    def fn(A, N, q, P):
        d, j = T_.query(A, workers=-1, distance_upper_bound=.05); on = np.isfinite(d); j = np.minimum(j, 599); t = j / 599.; w = w0 * pr[j]; u = np.where(on, ((A - D[j]) * sd[j]).sum(1), 9.) / np.maximum(w, 1e-5); al = np.abs(((A - D[j]) * tn[j]).sum(1)); m = edge(np.where(on, d, 9.), w) * on
        hair = noise3(np.c_[u * 3.2 + seed, t * 2.2, np.full(len(t), seed * 1.7)], 1.6, 2); return m * (1 - smooth(1 - dry, 1., t + .10 * (hair - .5)) * smooth(.40, .56, hair)), col, glow
    return fn
S_ = lambda pts: [sk(*p) for p in pts]; INK = '#ffd58a'
BODY = ['#1a0a2e', '#2a1050', '#45207a', '#6d3da6', '#a274cc', '#d3b0e6', '#f3e2f8', '#fff8ff']
def far(P):
    """0 at the face .. 1 where nothing is left. Runs back along the body and down the legs."""
    y, z = P[:, 1], P[:, 2]; return np.clip(np.interp(z + .10 * smooth(1.35, 1.0, y) - .10 * smooth(1.5, 1.7, y), [-1.5, -.9, -.45, -.10, .20, .50, .80], [1., .93, .78, .55, .36, .20, .02]) + .30 * smooth(.62, .10, y) * smooth(-.3, .1, z), 0, 1)
def m_body(A, N, q, P): lit = .05 * np.clip(N[:, 0] * np.sign(P[:, 0]) * .6 + N[:, 1] * .5, -.3, 1); return np.ones(len(A)), ramp(BODY, np.clip(far(P) + lit * smooth(1.55, 1.35, P[:, 1]), 0, 1)), 0.
def m_deep(A, N, q, P): n1, n2 = noise3(P + 3, 9., 3), noise3(P, 70., 1); g = smooth(.52, .75, n1) * smooth(.50, .20, far(P)); return g * .55, '#6a2fb4', .10
def m_glint(A, N, q, P): return smooth(.86, .90, noise3(P + 9, 130., 1)) * smooth(.30, .44, far(P)) * smooth(.75, .6, far(P)) * .8, '#c9a2f2', .25
ear_C, ear_R, ear_F = [catmull(q, 300) if np.ndim(q) > 1 else np.interp(np.linspace(0, 1, 300), np.linspace(0, 1, len(q)), q) for q in EAR]; ear_F = unit3(ear_F); eT = cKDTree(ear_C); eTn = unit3(np.gradient(ear_C, axis=0))
def earpos(A): d, j = eT.query(A, workers=-1); X = A - ear_C[j]; s = np.cross(eTn[j], ear_F[j]); return j / 299., (X * s).sum(1) / ear_R[j], (X * ear_F[j]).sum(1) / ear_R[j], d / ear_R[j], ear_F[j]
def m_earin(A, N, q, P): t, u, v, d, F_ = earpos(A); on = (d < 1.3) * smooth(.19, .34, t) * smooth(1.02, .90, np.abs(u)) * smooth(-.05, .25, (N * F_).sum(1)); fo = np.exp(-((np.abs(u) - .30) / .07) ** 2) * smooth(.88, .55, t) * smooth(.12, .3, t); return on, mix(ramp(['#4a1f86', '#b45cc0', '#ffb0a8', '#ffe2b4'], np.clip(np.abs(u) * .25 + .85 * t, 0, 1)), hexc('#8a3fae'), fo * .45), .22
def m_eartip(A, N, q, P): t, u, v, d, F_ = earpos(A); return (d * np.interp(t, np.linspace(0, 1, 300), ear_R) < .09) * smooth(.62, .98, t) * .9, '#e6cdf4', .1
def m_earedge(A, N, q, P): t, u, v, d, F_ = earpos(A); return (d < 1.4) * smooth(.80, .92, np.abs(u)) * smooth(.20, .32, t), mix(np.broadcast_to(hexc('#9a6bd0'), (len(t), 3)), hexc('#e0c4f2'), smooth(.2, .9, t)), .06
def dots(pts, r0, r1): pts = onskin(pts); T_ = cKDTree(pts); R_t = np.linspace(r0, r1, len(pts)); return lambda A, N, q, P: ((lambda dj: edge(dj[0], R_t[dj[1]]))(T_.query(A, workers=-1)), INK, .75)
def arch_(w, y0, y1, n=15): return [(np.degrees(np.arcsin(np.clip(w * x / .12, -1, 1))), lerp(y0, y1, 1 - abs(x) ** 1.7)) for x in np.linspace(0, 1, n)]
neckL = lambda ts: [K.hit(lerp(NK[0], NK[2], t) + V(0, 0, .0), V(1, .05, z_), .3)[0] for t, z_ in ts]
MK = [m_body, m_glint, K.m_head('#6a36a4', (0, .02, .30), (.050, .085, .22), .8), K.m_head('#5a2c94', (.075, -.05, .06), (.05, .05, .10), .8), K.m_head('#12061f', (.100, .020, .128), (.092, .060, .09), .5), m_earin, m_earedge, m_eartip,
      K.m_head('#8f62cc', (0, -.030, .435), (.060, .060, .085), .62), brush('#12051f', [K.hit(h(0, y, z), V(1, -.10, k_), .25)[0] for y, z, k_ in ((-.066, .430, .9), (-.069, .400, .35), (-.073, .350, .05), (-.076, .300, .0), (-.072, .250, .0), (-.064, .215, .0))], .0026, (.8, 1., 1., .9, .6, .2), dry=0.)]
K.coat('#2a1050', '#2a1050', '#45207a', 'slick', .05, .5, bellyw=.50, marks=MK, nose=None, mouthc='#12061f', tone=.10, gap=.10, rough=.36)
base_hard = K._hard
CRT = cKDTree(CR)
def hard(k, P, sv, N, ed_):
    """Mist: pale and soft, thinner and lighter to the end, with one line of gold ink. Gate: a country at dawn. Horns: dark glass that takes the light at the tips."""
    c, hm, r, e = base_hard(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1)
    for nm in VEILS:
        z = i == K.pi[nm]
        if z.any():
            tt, xx = t[z], x[z]; Pz = P[z]; f_ = np.clip(far(Pz) * 1.10 + .07, 0, 1) if nm == 'fog' else np.clip(.22 + .84 * np.clip(CRT.query(Pz, workers=-1)[0] / .74, 0, 1) ** .85, 0, 1); n1 = noise3(Pz * V(1, 1, .6), 9., 3) - .5; face = np.abs(xx * 2 - 1); c[z] = ramp(BODY, np.clip(f_ + .07 * n1, 0, 1)); warm = smooth(.55, .95, f_) * smooth(.45, .75, noise3(Pz + 5, 3.2, 2)); c[z] = mix(c[z], hexc('#ffcfc6'), warm * .45)
            c[z] = c[z] * (.90 + .14 * np.clip(N[z][:, 1] * .5 + .5, 0, 1))[:, None]; ink = smooth(.085, .045, np.minimum(xx, 1 - xx)) * smooth(.04, .14, tt) * smooth(.99, .90, tt) * (nm == 'fog'); e[z] = c[z] * (.05 + .24 * smooth(.35, 1., f_))[:, None]; c[z] = mix(c[z], hexc('#ffcf84'), ink); e[z] = mix(e[z], hexc('#ffc873') * .75, ink)
    z = i == K.pi['horn']
    if z.any(): f_ = np.floor(x[z] * 5.999); g = V(.78, 1.12, .90, 1.18, .84, 1.04)[f_.astype(int)]; fr = x[z] * 6 - f_; ed2 = smooth(.10, .02, np.minimum(fr, 1 - fr)); c[z] = c[z] * g[:, None]; c[z] = mix(c[z], hexc('#ffd9c0'), ed2 * .60 * smooth(.05, .25, t[z])); e[z] = c[z] * (.08 * smooth(.2, .6, t[z]) + .90 * smooth(.72, 1., t[z]))[:, None] + hexc('#ff9f9a') * (.16 * smooth(.02, .2, t[z]) * smooth(.95, .6, t[z]) * smooth(.05, -.75, N[z][:, 0] * np.sign(P[z][:, 0])))[:, None]
    z = (i == K.pi['sky']) | (i == K.pi['hill'])
    if z.any():
        v_ = ((P[z] - H0) @ hd) / GH; u_ = P[z][:, 0]; S = ramp(['#ffe7a8', '#ffc48e', '#fb8fa6', '#d765b8', '#8a4fd0', '#4a2fa8', '#2a1c78'], np.clip((v_ - .20) / .74, 0, 1)); sun = np.hypot(u_ + .030, (v_ - .405) * GH); S = mix(S, hexc('#fff0c0'), .80 * smooth(.150, .035, sun)); S = mix(S, hexc('#fffbe8'), smooth(.0400, .0380, sun))
        cl = noise3(np.c_[u_ * 1.1, v_ * GH * 7.5, 0 * u_ + 2.], 7., 3); cl2 = smooth(.56, .66, cl) * smooth(.24, .34, v_) * smooth(.86, .66, v_); S = mix(S, mix(hexc('#fff0d6'), hexc('#e6a2dc'), smooth(.40, .72, v_)), cl2 * .75)
        st = noise3(np.c_[u_, v_ * GH, 0 * u_ + 8.], 120., 1); S = mix(S, V(1, 1, 1), smooth(.80, .85, st) * smooth(.60, .74, v_)); lake = ramp(['#5a2f9c', '#e283b0', '#ffd9a0'], np.clip(v_ / .17, 0, 1)); path = smooth(.030, .006, np.abs(u_ + .030) - .012 * np.sin(v_ * 260)); lake = mix(lake, hexc('#fff3cf'), path * .85); S = mix(S, lake, smooth(.152, .148, v_)); em = np.full(len(S), .72)
        hz = (i[z] == K.pi['hill']); nearer = np.abs((P[z] - H0) @ hb - lean_(np.clip(v_, 0, 1))) > .0105; hc_ = np.where(nearer[:, None], ramp(['#c066b0', '#4a2288', '#2a1258'], np.clip(v_ / .24, 0, 1)), ramp(['#ffc6a8', '#c96fb8', '#7a48b8'], np.clip((v_ - .10) / .26, 0, 1))); S = np.where(hz[:, None], hc_, S); c[z] = S; e[z] = S * np.where(hz, .50, em)[:, None]; r[z] = .9
    z = i == K.pi['lid']
    if z.any(): q_ = skin(P[z], N[z]); c[z] = mix(hexc('#10051c'), q_[0], smooth(.10, .26, t[z])); e[z] = q_[3] * smooth(.1, .3, t[z])[:, None]; r[z] = .40
    z = i == K.pi['print']
    if z.any(): e[z] = c[z] * .95
    z = i == K.pi['beam']
    if z.any(): u_ = np.abs(x[z] * 2 - 1); c[z] = mix(ramp(['#fff4d8', '#ffe0b0', '#ffc6b4', '#f3d2f2'], t[z]), hexc('#fffaf0'), .55 * smooth(.3, .0, np.abs(u_ - .5) * 2)); e[z] = c[z] * lerp(1., .50, smooth(0, .8, t[z]))[:, None]
    for q in ('ink', 'rune'):
        z = i == K.pi[q]
        if z.any(): e[z] = c[z] * 1.
    return c, hm, r, e
K._hard = hard
base_skin = K._skin
def skin(P, N): N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; c, hm, r, e = base_skin(P, N); d = G0 - P; l_ = np.linalg.norm(d, axis=1); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; up = smooth(.055, .13, np.linalg.norm(A - h(*EA), axis=1)) * np.clip((N * d).sum(1) / l_ * .8 + .25, 0, 1) * np.exp(-np.clip(l_ - .22, 0, None) / .20); dn = np.clip(-N[:, 1] * .8 + .15, 0, 1) * smooth(1.0, .35, P[:, 1]); return c, hm, r, np.clip(e + hexc('#ff9d86') * (up * .26)[:, None] + hexc('#ffa860') * (dn * .16)[:, None], 0, 1)
K._skin = skin; K.shade = (.50, .40, .70)
from wonder import wonder
def m_pane(A, N, q, P): X = A - H0; t_ = X @ hd / GH; o = X @ hb - lean_(np.clip(t_, 0, 1)); return ((np.abs(o) < .0042) & (np.abs(N @ hb) > .80) & (t_ > 0) & (A[:, 0] < GP(np.clip(t_, 0, 1)) + .03)).astype(float), 0, 0.  # exactly the pane, not the skin beside it
wonder(K, sky='land', window=[m_pane], colors=['#3a2490', '#ff86c0', '#fff0c4'], heart=tuple(float(q) for q in G0), ends=[('fog', .40, 1.08), ('mane', .70, 1.05), ('beam', -.10, 1.9)], into='mist', power=tuple(float(q) for q in gate(0., .40, .05)), reach=.24, flow=[('fog', .30), 'mane', ('beam', .10)], trace='light')
if __name__ == '__main__': K.save(tris=38000)
